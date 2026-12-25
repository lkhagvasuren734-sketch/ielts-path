"""Content management for admins: courses, modules, lessons, content blocks, exercises, questions, vocabulary.

Student history is protected: anything students have already answered or started can be unpublished but not
deleted, so their progress, mistakes and scores never silently disappear.
"""
import re
import uuid

from sqlalchemy import func, select
from sqlalchemy.orm import Session, selectinload

from app.core.errors import AppError, not_found
from app.models import (
    Answer, Course, Exercise, Lesson, LessonContent, LessonProgress, Module, Question, StudentVocabulary, User, Vocabulary,
)
from app.models.enums import QuestionType
from app.services import audio_vault
from app.services.admin import audit
from app.services.grading import OBJECTIVE_KEYED

OBJECTIVE = OBJECTIVE_KEYED


def slugify(text: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return (s or "item")[:60]


def _unique_slug(db: Session, model, parent_col, parent_id, base: str) -> str:
    slug, n = base, 2
    while db.scalar(select(model.id).where(parent_col == parent_id, model.slug == slug)):
        slug, n = f"{base}-{n}", n + 1
    return slug


def _apply(obj, data: dict, fields: tuple[str, ...]) -> dict:
    changed = {}
    for f in fields:
        if f in data and data[f] is not None and getattr(obj, f) != data[f]:
            changed[f] = data[f] if not hasattr(data[f], "value") else data[f].value
            setattr(obj, f, data[f])
    return changed


# --- tree ------------------------------------------------------------------------------------------
def tree(db: Session) -> list[dict]:
    courses = db.scalars(select(Course).order_by(Course.track, Course.order_index)
                         .options(selectinload(Course.modules).selectinload(Module.lessons))).all()
    q_counts = dict(db.execute(select(Exercise.lesson_id, func.count(Question.id)).join(Question)
                               .where(Exercise.lesson_id.is_not(None)).group_by(Exercise.lesson_id)).all())
    out = []
    for c in courses:
        out.append({"id": c.id, "slug": c.slug, "title": c.title, "title_mn": c.title_mn, "track": c.track,
                    "cefr_level": c.cefr_level, "is_published": c.is_published, "modules": [
                        {"id": m.id, "slug": m.slug, "title": m.title, "title_mn": m.title_mn, "order_index": m.order_index,
                         "is_published": m.is_published, "grammar_topic": m.grammar_topic, "lessons": [
                             {"id": l.id, "title": l.title, "title_mn": l.title_mn, "lesson_type": l.lesson_type,
                              "skill": l.skill, "order_index": l.order_index, "is_published": l.is_published,
                              "is_premium": l.is_premium, "estimated_minutes": l.estimated_minutes,
                              "question_count": q_counts.get(l.id, 0)} for l in m.lessons]}
                        for m in c.modules]})
    return out


# --- courses / modules / lessons ---------------------------------------------------------------------
COURSE_FIELDS = ("title", "title_mn", "description", "description_mn", "order_index", "is_published")
MODULE_FIELDS = ("title", "title_mn", "description", "description_mn", "grammar_topic", "order_index", "is_published")
LESSON_FIELDS = ("title", "title_mn", "summary", "summary_mn", "lesson_type", "skill", "order_index",
                 "estimated_minutes", "is_premium", "is_published", "pass_score")


def update_course(db: Session, admin: User, course_id: uuid.UUID, data: dict) -> None:
    c = db.get(Course, course_id) or _raise("Course")
    changed = _apply(c, data, COURSE_FIELDS)
    audit(db, admin, "course.update", "course", c.id, changed)
    db.commit()


def create_module(db: Session, admin: User, course_id: uuid.UUID, data: dict) -> Module:
    c = db.get(Course, course_id) or _raise("Course")
    order = db.scalar(select(func.coalesce(func.max(Module.order_index), -1) + 1).where(Module.course_id == c.id))
    m = Module(course_id=c.id, slug=_unique_slug(db, Module, Module.course_id, c.id, slugify(data["title"])),
               order_index=order, is_published=False)
    _apply(m, data, MODULE_FIELDS)
    db.add(m)
    db.flush()
    audit(db, admin, "module.create", "module", m.id, {"title": m.title, "course": c.slug})
    db.commit()
    return m


def update_module(db: Session, admin: User, module_id: uuid.UUID, data: dict) -> None:
    m = db.get(Module, module_id) or _raise("Module")
    audit(db, admin, "module.update", "module", m.id, _apply(m, data, MODULE_FIELDS))
    db.commit()


def create_lesson(db: Session, admin: User, module_id: uuid.UUID, data: dict) -> Lesson:
    m = db.get(Module, module_id) or _raise("Module")
    order = db.scalar(select(func.coalesce(func.max(Lesson.order_index), -1) + 1).where(Lesson.module_id == m.id))
    l = Lesson(module_id=m.id, slug=_unique_slug(db, Lesson, Lesson.module_id, m.id, slugify(data["title"])),
               order_index=order, is_published=False, is_premium=True, estimated_minutes=15, pass_score=70)
    _apply(l, data, LESSON_FIELDS)
    db.add(l)
    db.flush()
    audit(db, admin, "lesson.create", "lesson", l.id, {"title": l.title, "module": m.slug})
    db.commit()
    return l


def update_lesson(db: Session, admin: User, lesson_id: uuid.UUID, data: dict) -> None:
    l = db.get(Lesson, lesson_id) or _raise("Lesson")
    audit(db, admin, "lesson.update", "lesson", l.id, _apply(l, data, LESSON_FIELDS))
    db.commit()


def _lesson_has_history(db: Session, lesson_id) -> bool:
    return bool(db.scalar(select(LessonProgress.id).where(LessonProgress.lesson_id == lesson_id).limit(1))
                or db.scalar(select(Answer.id).where(Answer.lesson_id == lesson_id).limit(1)))


def delete_lesson(db: Session, admin: User, lesson_id: uuid.UUID) -> None:
    l = db.get(Lesson, lesson_id) or _raise("Lesson")
    if _lesson_has_history(db, l.id):
        raise _in_use()
    audio_vault.require_editable(db, [e.id for e in l.exercises])
    audit(db, admin, "lesson.delete", "lesson", l.id, {"title": l.title})
    db.delete(l)
    db.commit()


# --- lesson detail, blocks, exercises, questions -----------------------------------------------------
def lesson_detail(db: Session, lesson_id: uuid.UUID) -> dict:
    l = db.scalar(select(Lesson).where(Lesson.id == lesson_id).options(
        selectinload(Lesson.content_blocks), selectinload(Lesson.exercises).selectinload(Exercise.questions),
        selectinload(Lesson.module).selectinload(Module.course)))
    if l is None:
        raise not_found("Lesson")
    answered = set(db.scalars(select(Answer.question_id).where(
        Answer.question_id.in_([q.id for e in l.exercises for q in e.questions])).distinct()))
    return {
        "id": l.id, "title": l.title, "title_mn": l.title_mn, "summary": l.summary, "summary_mn": l.summary_mn,
        "lesson_type": l.lesson_type, "skill": l.skill, "estimated_minutes": l.estimated_minutes, "pass_score": l.pass_score,
        "is_premium": l.is_premium, "is_published": l.is_published, "has_history": _lesson_has_history(db, l.id),
        "module": {"id": l.module.id, "title": l.module.title}, "course": {"id": l.module.course.id, "title": l.module.course.title},
        "blocks": [{"id": b.id, "block_type": b.block_type, "heading": b.heading, "body_en": b.body_en, "body_mn": b.body_mn,
                    "media_url": b.media_url, "data": b.data} for b in l.content_blocks],
        "exercises": [{"id": e.id, "title": e.title, "exercise_type": e.exercise_type, "skill": e.skill,
                       "instructions_en": e.instructions_en, "instructions_mn": e.instructions_mn, "passage": e.passage,
                       "audio_url": e.audio_url, "audio_transcript": e.audio_transcript, "max_plays": e.max_plays,
                       "questions": [{"id": q.id, "question_type": q.question_type, "prompt": q.prompt, "prompt_mn": q.prompt_mn,
                                      "options": q.options, "correct_answer": q.correct_answer, "explanation_en": q.explanation_en,
                                      "explanation_mn": q.explanation_mn, "grammar_tag": q.grammar_tag, "difficulty": q.difficulty,
                                      "min_words": q.min_words, "answered": q.id in answered} for q in e.questions]}
                      for e in l.exercises],
    }


def replace_blocks(db: Session, admin: User, lesson_id: uuid.UUID, blocks: list[dict]) -> None:
    l = db.scalar(select(Lesson).where(Lesson.id == lesson_id).options(selectinload(Lesson.content_blocks))) or _raise("Lesson")
    l.content_blocks.clear()
    db.flush()
    for i, b in enumerate(blocks):
        l.content_blocks.append(LessonContent(block_type=b["block_type"], order_index=i, heading=b.get("heading"),
                                              body_en=b.get("body_en"), body_mn=b.get("body_mn"),
                                              media_url=b.get("media_url"), data=b.get("data")))
    audit(db, admin, "lesson.blocks", "lesson", l.id, {"count": len(blocks)})
    db.commit()


EXERCISE_FIELDS = ("title", "exercise_type", "skill", "instructions_en", "instructions_mn", "passage", "audio_url",
                   "audio_transcript", "max_plays")


def create_exercise(db: Session, admin: User, lesson_id: uuid.UUID, data: dict) -> Exercise:
    l = db.get(Lesson, lesson_id) or _raise("Lesson")
    order = db.scalar(select(func.coalesce(func.max(Exercise.order_index), -1) + 1).where(Exercise.lesson_id == l.id))
    e = Exercise(lesson_id=l.id, order_index=order)
    _apply(e, data, EXERCISE_FIELDS)
    db.add(e)
    db.flush()
    audit(db, admin, "exercise.create", "exercise", e.id, {"lesson": str(l.id), "title": e.title})
    db.commit()
    return e


def update_exercise(db: Session, admin: User, exercise_id: uuid.UUID, data: dict) -> None:
    e = db.get(Exercise, exercise_id) or _raise("Exercise")
    if any(data.get(f) is not None and data[f] != getattr(e, f) for f in ("audio_transcript", "audio_url")):
        audio_vault.require_editable(db, [e.id])
    audit(db, admin, "exercise.update", "exercise", e.id, _apply(e, data, EXERCISE_FIELDS))
    db.commit()


def delete_exercise(db: Session, admin: User, exercise_id: uuid.UUID) -> None:
    e = db.scalar(select(Exercise).where(Exercise.id == exercise_id).options(selectinload(Exercise.questions))) or _raise("Exercise")
    if db.scalar(select(Answer.id).where(Answer.question_id.in_([q.id for q in e.questions])).limit(1)):
        raise _in_use()
    audio_vault.require_editable(db, [e.id])
    audit(db, admin, "exercise.delete", "exercise", e.id, {"title": e.title})
    db.delete(e)
    db.commit()


QUESTION_FIELDS = ("question_type", "prompt", "prompt_mn", "options", "correct_answer", "explanation_en", "explanation_mn",
                   "grammar_tag", "difficulty", "min_words")


def _validate_question(q: Question) -> None:
    qt = q.question_type
    if qt in OBJECTIVE:
        keys = [o.get("key") for o in (q.options or [])]
        if len(keys) < 2 or len(set(keys)) != len(keys):
            raise AppError("invalid_options", "Add at least two options with different keys", 422,
                           "Дор хаяж хоёр өөр сонголт оруулна уу")
        if not q.correct_answer or q.correct_answer.get("key") not in keys:
            raise AppError("invalid_answer", "Choose which option is correct", 422, "Зөв хариултыг сонгоно уу")
    elif qt in (QuestionType.open_writing, QuestionType.open_speaking):
        q.correct_answer = None
    else:  # gap fill, error correction, transformation...
        accepted = [a.strip() for a in ((q.correct_answer or {}).get("accepted") or []) if a and a.strip()]
        if not accepted:
            raise AppError("invalid_answer", "Add at least one accepted answer", 422, "Дор хаяж нэг зөв хариулт оруулна уу")
        q.correct_answer = {"accepted": accepted}


def create_question(db: Session, admin: User, exercise_id: uuid.UUID, data: dict) -> Question:
    e = db.get(Exercise, exercise_id) or _raise("Exercise")
    order = db.scalar(select(func.coalesce(func.max(Question.order_index), -1) + 1).where(Question.exercise_id == e.id))
    q = Question(exercise_id=e.id, order_index=order, points=1, difficulty=2)
    _apply(q, data, QUESTION_FIELDS)
    _validate_question(q)
    db.add(q)
    db.flush()
    audit(db, admin, "question.create", "question", q.id, {"exercise": str(e.id), "prompt": q.prompt[:120]})
    db.commit()
    return q


def update_question(db: Session, admin: User, question_id: uuid.UUID, data: dict) -> None:
    q = db.get(Question, question_id) or _raise("Question")
    changed = _apply(q, data, QUESTION_FIELDS)
    _validate_question(q)
    audit(db, admin, "question.update", "question", q.id, changed)
    db.commit()


def delete_question(db: Session, admin: User, question_id: uuid.UUID) -> None:
    q = db.get(Question, question_id) or _raise("Question")
    if db.scalar(select(Answer.id).where(Answer.question_id == q.id).limit(1)):
        raise _in_use()
    audit(db, admin, "question.delete", "question", q.id, {"prompt": q.prompt[:120]})
    db.delete(q)
    db.commit()


# --- vocabulary ------------------------------------------------------------------------------------
VOCAB_FIELDS = ("word", "part_of_speech", "definition_en", "definition_mn", "example_sentence", "example_mn", "pronunciation_ipa", "cefr_level",
                "topic", "is_academic")


def list_vocab(db: Session, q: str | None, level: str | None, page: int, size: int) -> dict:
    query = select(Vocabulary)
    if q:
        query = query.where(func.lower(Vocabulary.word).like(f"%{q.lower().strip()}%"))
    if level:
        query = query.where(Vocabulary.cefr_level == level)
    total = db.scalar(select(func.count()).select_from(query.subquery())) or 0
    rows = db.scalars(query.order_by(Vocabulary.cefr_level, Vocabulary.word).offset((page - 1) * size).limit(size))
    return {"total": total, "items": [{f: getattr(v, f) for f in ("id",) + VOCAB_FIELDS} for v in rows]}


def save_vocab(db: Session, admin: User, vocab_id: uuid.UUID | None, data: dict) -> dict:
    v = db.get(Vocabulary, vocab_id) if vocab_id else Vocabulary()
    if v is None:
        raise not_found("Word")
    changed = _apply(v, data, VOCAB_FIELDS)
    if vocab_id is None:
        db.add(v)
    db.flush()
    audit(db, admin, "vocabulary.update" if vocab_id else "vocabulary.create", "vocabulary", v.id, changed)
    db.commit()
    return {f: getattr(v, f) for f in ("id",) + VOCAB_FIELDS}


def delete_vocab(db: Session, admin: User, vocab_id: uuid.UUID) -> None:
    v = db.get(Vocabulary, vocab_id) or _raise("Word")
    if db.scalar(select(StudentVocabulary.id).where(StudentVocabulary.vocabulary_id == v.id).limit(1)):
        raise _in_use()
    audit(db, admin, "vocabulary.delete", "vocabulary", v.id, {"word": v.word})
    db.delete(v)
    db.commit()


def _raise(what: str):
    raise not_found(what)


def _in_use() -> AppError:
    return AppError("in_use", "Students have already used this. Unpublish it instead of deleting.", 409,
                    "Сурагчид үүнийг аль хэдийн ашигласан байна. Устгахын оронд нийтлэлээс хасна уу.")
