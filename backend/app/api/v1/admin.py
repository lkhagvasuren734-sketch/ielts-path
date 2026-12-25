"""Admin API: statistics, users, platform settings, announcements, audit log and the content editor.

Every route requires an admin account. Every change writes an entry to the admin audit log.
"""
import uuid
from typing import Any, Literal

from fastapi import APIRouter, Depends, Query, Response
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, EmailStr, Field

from app.api.deps import DB, AdminUser
from app.core import config
from app.core.errors import AppError
from app.core.rate_limit import rate_limit
from app.models.enums import CEFRLevel, ContentBlockType, ExerciseType, LessonType, QuestionType, Skill
from app.services import admin as svc
from app.services import ai_voice_phrases, audio_vault, content_copy, content_update, eleven, openai_tts, settings_store, tts
from app.services import admin_content as cms
from app.services import email as mail

router = APIRouter(prefix="/admin", tags=["admin"])

Str = lambda n: Field(default=None, max_length=n)  # noqa: E731


# --- overview / users ------------------------------------------------------------------------------
@router.get("/stats")
def stats(admin: AdminUser, db: DB) -> dict:
    return svc.stats(db)


@router.get("/users")
def users(admin: AdminUser, db: DB, q: str | None = Query(None, max_length=120),
          state: Literal["member", "trial", "no_access", "admin", "blocked"] | None = None,
          page: int = Query(1, ge=1, le=10_000), size: int = Query(25, ge=1, le=100)) -> dict:
    return svc.list_users(db, q, state, page, size)


@router.get("/users/{user_id}")
def user(user_id: uuid.UUID, admin: AdminUser, db: DB) -> dict:
    return svc.user_detail(db, user_id)


class GrantIn(BaseModel):
    days: int = Field(ge=1, le=366)
    note: str = Field(min_length=3, max_length=300)


class NoteIn(BaseModel):
    note: str = Field(min_length=3, max_length=300)


class ActiveIn(NoteIn):
    active: bool


@router.post("/users/{user_id}/membership/grant")
def grant(user_id: uuid.UUID, data: GrantIn, admin: AdminUser, db: DB) -> dict:
    return svc.grant_membership(db, admin, user_id, data.days, data.note)


@router.post("/users/{user_id}/membership/end")
def end(user_id: uuid.UUID, data: NoteIn, admin: AdminUser, db: DB) -> dict:
    return svc.end_membership(db, admin, user_id, data.note)


@router.post("/users/{user_id}/active")
def set_active(user_id: uuid.UUID, data: ActiveIn, admin: AdminUser, db: DB) -> dict:
    return svc.set_active(db, admin, user_id, data.active, data.note)


# --- settings, announcements, audit ----------------------------------------------------------------
class SettingsIn(BaseModel):
    trial_enabled: bool | None = None
    trial_hours: int | None = Field(default=None, ge=1, le=24 * 30)
    price_mnt: int | None = Field(default=None, ge=1000, le=10_000_000)
    duration_days: int | None = Field(default=None, ge=1, le=366)


@router.get("/settings")
def get_settings(admin: AdminUser, db: DB) -> dict:
    return svc.get_platform_settings(db)


@router.put("/settings")
def put_settings(data: SettingsIn, admin: AdminUser, db: DB) -> dict:
    return svc.update_platform_settings(db, admin, data.model_dump())


# --- email check -----------------------------------------------------------------------------------
class EmailTestIn(BaseModel):
    to: EmailStr


@router.get("/email")
def email_status(admin: AdminUser) -> dict:
    """What outgoing email is set up with. Never returns keys or passwords."""
    s = config.get_settings()
    brevo = bool(s.brevo_api_key and s.brevo_sender_email)
    return {"enabled": s.email_enabled, "provider": "brevo" if brevo else "smtp" if s.email_enabled else None,
            "sender": s.brevo_sender_email if brevo else s.smtp_from, "link_base": s.frontend_url,
            "links_ok": "localhost" not in s.frontend_url and "127.0.0.1" not in s.frontend_url}


@router.post("/email/test", dependencies=[Depends(rate_limit("email_test", 5))])
def email_test(data: EmailTestIn, admin: AdminUser, db: DB) -> dict:
    """Send one test message now and report the provider's answer."""
    error = mail.deliver(data.to, "IELTS PATH: туршилтын имэйл / Test email",
                         "Энэ бол туршилтын имэйл. Имэйл илгээх тохиргоо ажиллаж байна.\n\n---\n"
                         f"This is a test email. Email sending works.\n\n{config.get_settings().frontend_url}")
    svc.audit(db, admin, "email.test", details={"ok": error is None})
    db.commit()
    return {"ok": error is None, "error": error}


class PlanPriceIn(BaseModel):
    price_mnt: int = Field(ge=1000, le=10_000_000)


@router.get("/plans")
def list_plans(admin: AdminUser, db: DB) -> list[dict]:
    return svc.list_plans(db)


@router.put("/plans/{code}")
def put_plan_price(code: str, data: PlanPriceIn, admin: AdminUser, db: DB) -> list[dict]:
    return svc.set_plan_price(db, admin, code, data.price_mnt)


class AnnouncementIn(BaseModel):
    audience: Literal["all", "members", "trial", "no_access"] = "all"
    title_en: str = Field(min_length=2, max_length=200)
    title_mn: str = Field(min_length=2, max_length=200)
    body_en: str | None = Str(2000)
    body_mn: str | None = Str(2000)
    link: str | None = Field(default=None, max_length=300, pattern=r"^/[A-Za-z0-9/_\-?=&#.]*$")


@router.post("/announcements")
def announce(data: AnnouncementIn, admin: AdminUser, db: DB) -> dict:
    n = svc.broadcast(db, admin, data.audience, data.title_en, data.title_mn, data.body_en, data.body_mn, data.link)
    return {"recipients": n}


@router.get("/audit")
def audit(admin: AdminUser, db: DB, limit: int = Query(100, ge=1, le=500)) -> list[dict]:
    return svc.audit_log(db, limit)


# --- content editor --------------------------------------------------------------------------------
class CourseIn(BaseModel):
    title: str | None = Str(200)
    title_mn: str | None = Str(200)
    description: str | None = Str(4000)
    description_mn: str | None = Str(4000)
    order_index: int | None = Field(default=None, ge=0, le=1000)
    is_published: bool | None = None


class ModuleIn(BaseModel):
    title: str | None = Str(200)
    title_mn: str | None = Str(200)
    description: str | None = Str(4000)
    description_mn: str | None = Str(4000)
    grammar_topic: str | None = Str(200)
    order_index: int | None = Field(default=None, ge=0, le=1000)
    is_published: bool | None = None


class ModuleCreate(ModuleIn):
    title: str = Field(min_length=2, max_length=200)


class LessonIn(BaseModel):
    title: str | None = Str(200)
    title_mn: str | None = Str(200)
    summary: str | None = Str(4000)
    summary_mn: str | None = Str(4000)
    lesson_type: LessonType | None = None
    skill: Skill | None = None
    order_index: int | None = Field(default=None, ge=0, le=1000)
    estimated_minutes: int | None = Field(default=None, ge=1, le=240)
    is_premium: bool | None = None
    is_published: bool | None = None
    pass_score: int | None = Field(default=None, ge=0, le=100)


class LessonCreate(LessonIn):
    title: str = Field(min_length=2, max_length=200)
    lesson_type: LessonType
    skill: Skill


class BlockIn(BaseModel):
    block_type: ContentBlockType
    heading: str | None = Str(300)
    body_en: str | None = Str(20_000)
    body_mn: str | None = Str(20_000)
    media_url: str | None = Field(default=None, max_length=500, pattern=r"^(https://|/)\S*$")
    data: dict[str, Any] | None = None


class BlocksIn(BaseModel):
    blocks: list[BlockIn] = Field(max_length=60)


class ExerciseIn(BaseModel):
    title: str | None = Str(200)
    exercise_type: ExerciseType | None = None
    skill: Skill | None = None
    instructions_en: str | None = Str(4000)
    instructions_mn: str | None = Str(4000)
    passage: str | None = Str(30_000)
    audio_url: str | None = Field(default=None, max_length=500, pattern=r"^(https://|/)\S*$")
    audio_transcript: str | None = Str(30_000)
    max_plays: int | None = Field(default=None, ge=1, le=10)


class ExerciseCreate(ExerciseIn):
    title: str = Field(min_length=2, max_length=200)
    exercise_type: ExerciseType
    skill: Skill


class OptionIn(BaseModel):
    key: str = Field(min_length=1, max_length=20)
    text: str = Field(min_length=1, max_length=500)


class QuestionIn(BaseModel):
    question_type: QuestionType | None = None
    prompt: str | None = Field(default=None, min_length=1, max_length=4000)
    prompt_mn: str | None = Str(4000)
    options: list[OptionIn] | None = Field(default=None, max_length=10)
    correct_answer: dict[str, Any] | None = None
    explanation_en: str | None = Str(4000)
    explanation_mn: str | None = Str(4000)
    grammar_tag: str | None = Str(80)
    difficulty: int | None = Field(default=None, ge=1, le=5)
    min_words: int | None = Field(default=None, ge=0, le=1000)

    def payload(self) -> dict:
        d = self.model_dump(exclude_unset=True)
        if self.options is not None:
            d["options"] = [o.model_dump() for o in self.options]
        return d


class QuestionCreate(QuestionIn):
    question_type: QuestionType
    prompt: str = Field(min_length=1, max_length=4000)


class VocabIn(BaseModel):
    word: str | None = Field(default=None, min_length=1, max_length=120)
    part_of_speech: str | None = Field(default=None, min_length=1, max_length=30)
    definition_en: str | None = Field(default=None, min_length=1, max_length=2000)
    definition_mn: str | None = Str(2000)
    example_sentence: str | None = Str(1000)
    example_mn: str | None = Str(1000)
    pronunciation_ipa: str | None = Str(120)
    cefr_level: CEFRLevel | None = None
    topic: str | None = Str(60)
    is_academic: bool | None = None


class VocabCreate(VocabIn):
    word: str = Field(min_length=1, max_length=120)
    part_of_speech: str = Field(min_length=1, max_length=30)
    definition_en: str = Field(min_length=1, max_length=2000)
    cefr_level: CEFRLevel


@router.get("/content/tree")
def content_tree(admin: AdminUser, db: DB) -> list[dict]:
    return cms.tree(db)


@router.get("/content/copy")
def content_copy_download(admin: AdminUser, db: DB) -> StreamingResponse:
    return StreamingResponse(content_copy.stream(db), media_type="application/gzip",
                             headers={"Content-Disposition": 'attachment; filename="ielts-path-lessons.jsonl.gz"', "Cache-Control": "private, no-store"})


class ContentUpdateIn(BaseModel):
    apply: bool = False


@router.get("/content/update")
def content_update_status(admin: AdminUser, db: DB) -> dict:
    return content_update.status(db)


@router.post("/content/update", status_code=202)
def content_update_start(data: ContentUpdateIn, admin: AdminUser, db: DB) -> dict:
    content_update.start(db, data.apply)
    svc.audit(db, admin, "content.v5_update" if data.apply else "content.v5_check")
    db.commit()
    return content_update.status(db)


@router.patch("/content/courses/{course_id}", status_code=204)
def patch_course(course_id: uuid.UUID, data: CourseIn, admin: AdminUser, db: DB) -> Response:
    cms.update_course(db, admin, course_id, data.model_dump(exclude_unset=True))
    return Response(status_code=204)


@router.post("/content/courses/{course_id}/modules", status_code=201)
def add_module(course_id: uuid.UUID, data: ModuleCreate, admin: AdminUser, db: DB) -> dict:
    return {"id": cms.create_module(db, admin, course_id, data.model_dump(exclude_unset=True)).id}


@router.patch("/content/modules/{module_id}", status_code=204)
def patch_module(module_id: uuid.UUID, data: ModuleIn, admin: AdminUser, db: DB) -> Response:
    cms.update_module(db, admin, module_id, data.model_dump(exclude_unset=True))
    return Response(status_code=204)


@router.post("/content/modules/{module_id}/lessons", status_code=201)
def add_lesson(module_id: uuid.UUID, data: LessonCreate, admin: AdminUser, db: DB) -> dict:
    return {"id": cms.create_lesson(db, admin, module_id, data.model_dump(exclude_unset=True)).id}


@router.get("/content/lessons/{lesson_id}")
def get_lesson(lesson_id: uuid.UUID, admin: AdminUser, db: DB) -> dict:
    return cms.lesson_detail(db, lesson_id)


@router.patch("/content/lessons/{lesson_id}")
def patch_lesson(lesson_id: uuid.UUID, data: LessonIn, admin: AdminUser, db: DB) -> dict:
    cms.update_lesson(db, admin, lesson_id, data.model_dump(exclude_unset=True))
    return cms.lesson_detail(db, lesson_id)


@router.delete("/content/lessons/{lesson_id}", status_code=204)
def remove_lesson(lesson_id: uuid.UUID, admin: AdminUser, db: DB) -> Response:
    cms.delete_lesson(db, admin, lesson_id)
    return Response(status_code=204)


@router.put("/content/lessons/{lesson_id}/blocks")
def put_blocks(lesson_id: uuid.UUID, data: BlocksIn, admin: AdminUser, db: DB) -> dict:
    cms.replace_blocks(db, admin, lesson_id, [b.model_dump() for b in data.blocks])
    return cms.lesson_detail(db, lesson_id)


@router.post("/content/lessons/{lesson_id}/exercises", status_code=201)
def add_exercise(lesson_id: uuid.UUID, data: ExerciseCreate, admin: AdminUser, db: DB) -> dict:
    return {"id": cms.create_exercise(db, admin, lesson_id, data.model_dump(exclude_unset=True)).id}


@router.patch("/content/exercises/{exercise_id}", status_code=204)
def patch_exercise(exercise_id: uuid.UUID, data: ExerciseIn, admin: AdminUser, db: DB) -> Response:
    cms.update_exercise(db, admin, exercise_id, data.model_dump(exclude_unset=True))
    return Response(status_code=204)


@router.delete("/content/exercises/{exercise_id}", status_code=204)
def remove_exercise(exercise_id: uuid.UUID, admin: AdminUser, db: DB) -> Response:
    cms.delete_exercise(db, admin, exercise_id)
    return Response(status_code=204)


@router.post("/content/exercises/{exercise_id}/questions", status_code=201)
def add_question(exercise_id: uuid.UUID, data: QuestionCreate, admin: AdminUser, db: DB) -> dict:
    return {"id": cms.create_question(db, admin, exercise_id, data.payload()).id}


@router.patch("/content/questions/{question_id}", status_code=204)
def patch_question(question_id: uuid.UUID, data: QuestionIn, admin: AdminUser, db: DB) -> Response:
    cms.update_question(db, admin, question_id, data.payload())
    return Response(status_code=204)


@router.delete("/content/questions/{question_id}", status_code=204)
def remove_question(question_id: uuid.UUID, admin: AdminUser, db: DB) -> Response:
    cms.delete_question(db, admin, question_id)
    return Response(status_code=204)


@router.get("/vocabulary")
def vocab(admin: AdminUser, db: DB, q: str | None = Query(None, max_length=120), level: CEFRLevel | None = None,
          page: int = Query(1, ge=1), size: int = Query(50, ge=1, le=200)) -> dict:
    return cms.list_vocab(db, q, level, page, size)


@router.post("/vocabulary", status_code=201)
def add_vocab(data: VocabCreate, admin: AdminUser, db: DB) -> dict:
    return cms.save_vocab(db, admin, None, data.model_dump(exclude_unset=True))


@router.patch("/vocabulary/{vocab_id}")
def patch_vocab(vocab_id: uuid.UUID, data: VocabIn, admin: AdminUser, db: DB) -> dict:
    return cms.save_vocab(db, admin, vocab_id, data.model_dump(exclude_unset=True))


@router.delete("/vocabulary/{vocab_id}", status_code=204)
def remove_vocab(vocab_id: uuid.UUID, admin: AdminUser, db: DB) -> Response:
    cms.delete_vocab(db, admin, vocab_id)
    return Response(status_code=204)


class AudioGenIn(BaseModel):
    slug: str | None = Field(default=None, max_length=80)  # "lessons" = A1–C2 lesson exercises; one test slug, or all listening tests when empty
    force: bool = False


@router.get("/ielts-audio")
def ielts_audio_status(admin: AdminUser, db: DB) -> dict:
    return tts.status(db)


def _tts_name() -> str:
    return "openai" if openai_tts.active() else "elevenlabs" if eleven.active() else "google"


@router.get("/audio-vault")
def audio_vault_status(admin: AdminUser, db: DB) -> dict:
    return audio_vault.status(db)


class AudioLockIn(BaseModel):
    locked: bool


@router.put("/audio-vault/lock")
def audio_vault_lock(data: AudioLockIn, admin: AdminUser, db: DB) -> dict:
    audio_vault.set_lock(db, data.locked, admin.id)
    svc.audit(db, admin, "audio.lock" if data.locked else "audio.unlock")
    db.commit()
    return audio_vault.status(db)


@router.get("/audio-vault/backup/{group}")
def audio_vault_backup(group: str, admin: AdminUser, db: DB) -> StreamingResponse:
    return StreamingResponse(audio_vault.stream_group(db, group), media_type="application/zip",
                             headers={"Content-Disposition": f'attachment; filename="ielts-path-audio-{group}.zip"', "Cache-Control": "private, no-store"})


@router.get("/ielts-audio/voices")
def eleven_voices(admin: AdminUser, db: DB) -> dict:
    return {"provider": _tts_name(), "key_set": eleven.configured(), "voices": eleven.roster_summary(settings_store.get_setting(db, eleven.ROSTER_KEY) or [])}


@router.post("/ielts-audio/voices/refresh")
def eleven_voices_refresh(admin: AdminUser, db: DB) -> dict:
    if not eleven.configured():
        raise AppError("tts_not_configured", "ELEVENLABS_API_KEY is not set", 503, "ELEVENLABS_API_KEY тохируулаагүй байна")
    return {"provider": _tts_name(), "key_set": True, "voices": eleven.roster_summary(eleven.refresh_roster(db))}


@router.get("/ielts-audio/practical-previews/{sample_id}")
def practical_preview_audio(sample_id: str, admin: AdminUser, db: DB) -> Response:
    return Response(content=ai_voice_phrases.get_audio(db, sample_id), media_type="audio/mpeg", headers={"Cache-Control": "private, no-store"})


@router.post("/ielts-audio/generate", status_code=202)
def ielts_audio_generate(data: AudioGenIn, admin: AdminUser, db: DB) -> dict:
    audio_vault.require_unlocked(db)  # before any credits are spent
    if data.slug == ai_voice_phrases.SLUG:
        if not ai_voice_phrases.configured():
            raise AppError("tts_not_configured", "No prepared AI recordings", 503, "Бэлтгэсэн дуу алга")
        return {"started": tts.run_in_background(data.slug, False)}
    if data.slug == tts.IELTS_OPENAI_SLUG:
        if not openai_tts.configured():
            raise AppError("tts_not_configured", "OPENAI_API_KEY is not set", 503, "OPENAI_API_KEY тохируулаагүй байна")
        return {"started": tts.run_in_background(data.slug, False)}
    if data.slug in (tts.IELTS_ELEVEN_SLUG, tts.IELTS_ELEVEN_PAID_SLUG):
        if not eleven.configured():
            raise AppError("tts_not_configured", "ELEVENLABS_API_KEY is not set", 503, "ELEVENLABS_API_KEY тохируулаагүй байна")
        if not eleven.roster():
            raise AppError("eleven_no_voices", "Press Refresh voices first", 409, "Эхлээд «Дуу шинэчлэх» дарна уу")
        return {"started": tts.run_in_background(data.slug, False)}
    if not tts.configured():
        raise AppError("tts_not_configured", "GOOGLE_TTS_API_KEY is not set", 503, "GOOGLE_TTS_API_KEY тохируулаагүй байна")
    if eleven.active() and not eleven.roster():
        raise AppError("eleven_no_voices", "Press Refresh voices first", 409, "Эхлээд «Дуу шинэчлэх» дарна уу")
    started = tts.run_in_background(data.slug, data.force)
    return {"started": started}
