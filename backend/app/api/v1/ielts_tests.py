import uuid

from fastapi import APIRouter, Response
from pydantic import BaseModel, Field

from app.api.deps import DB, CurrentUser
from app.core.errors import AppError
from app.services import ielts_tests, tts
from app.services.access import get_access_state
from app.services.levels import ielts_level_locked
from app.api.english_only import EnglishOnlyRoute

router = APIRouter(route_class=EnglishOnlyRoute, prefix="/ielts-tests", tags=["ielts-tests"])


class SubmitIn(BaseModel):
    answers: dict[str, str] = Field(default_factory=dict, max_length=400)
    seconds_used: int | None = Field(default=None, ge=0, le=14400)


def _lock(user, db) -> str | None:
    """IELTS needs the B1 exam passed (level B2 or above) and an IELTS plan (or the B2+ bundle, or the trial)."""
    if ielts_level_locked(user):
        return "level_locked"
    if not get_access_state(db, user).covers("IELTS"):
        return "subscription_required"
    return None


_LOCK_ERR = {
    "level_locked": AppError("level_locked", "Pass the B1 level exam to open IELTS", 409, "IELTS нээгдэхийн тулд B1 түвшний шалгалтад тэнцэнэ үү"),
    "subscription_required": AppError("subscription_required", "An IELTS plan is required", 402, "IELTS багц шаардлагатай"),
}


def _gate(user, db) -> None:
    reason = _lock(user, db)
    if reason:
        raise _LOCK_ERR[reason]


@router.get("")
def list_tests(user: CurrentUser, db: DB) -> list[dict]:
    reason = _lock(user, db)
    return [{**t, "locked": reason} for t in ielts_tests.list_tests(db, user)]


@router.get("/history")
def history(user: CurrentUser, db: DB) -> list[dict]:
    return ielts_tests.history(db, user)


@router.get("/attempts/{attempt_id}")
def attempt(attempt_id: uuid.UUID, user: CurrentUser, db: DB) -> dict:
    return ielts_tests.get_attempt(db, user, attempt_id)


@router.get("/{slug}")
def get_test(slug: str, user: CurrentUser, db: DB) -> dict:
    _gate(user, db)
    return ielts_tests.get_test(db, slug)


@router.get("/{slug}/audio/{part}")
def audio(slug: str, part: int, user: CurrentUser, db: DB) -> dict:
    _gate(user, db)
    return ielts_tests.audio_script(db, slug, part)


@router.get("/{slug}/audio/{part}/file")
def audio_file(slug: str, part: int, user: CurrentUser, db: DB) -> Response:
    _gate(user, db)
    return Response(tts.get_audio(db, slug, part), media_type="audio/mpeg",
                    headers={"Cache-Control": "private, max-age=3600", "Accept-Ranges": "none"})


@router.post("/{slug}/submit")
def submit(slug: str, data: SubmitIn, user: CurrentUser, db: DB) -> dict:
    _gate(user, db)
    return ielts_tests.submit(db, user, slug, data.answers, data.seconds_used)
