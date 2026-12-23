import uuid

from fastapi import APIRouter, Response
from pydantic import BaseModel, Field

from app.api.deps import DB, CurrentUser
from app.core.errors import AppError
from app.services import ielts_tests, tts
from app.services.access import get_access_state
from app.api.english_only import EnglishOnlyRoute

router = APIRouter(route_class=EnglishOnlyRoute, prefix="/ielts-tests", tags=["ielts-tests"])


FREE_TEST = "set-01-listening-part-1"  # one section every signed-in student can take, at any level, before paying


class SubmitIn(BaseModel):
    answers: dict[str, str] = Field(default_factory=dict, max_length=400)
    seconds_used: int | None = Field(default=None, ge=0, le=14400)


def _gate(user, db, slug: str) -> None:
    """The tests need a plan that includes IELTS (or the trial). There is no level lock."""
    if slug != FREE_TEST and not get_access_state(db, user).covers("IELTS"):
        raise AppError("subscription_required", "An IELTS plan is required", 402, "IELTS багц шаардлагатай")


@router.get("")
def list_tests(user: CurrentUser, db: DB) -> list[dict]:
    paid = get_access_state(db, user).covers("IELTS")
    return [{**t, "free": t["slug"] == FREE_TEST, "locked": None if paid or t["slug"] == FREE_TEST else "subscription_required"}
            for t in ielts_tests.list_tests(db, user)]


@router.get("/history")
def history(user: CurrentUser, db: DB) -> list[dict]:
    return ielts_tests.history(db, user)


@router.get("/attempts/{attempt_id}")
def attempt(attempt_id: uuid.UUID, user: CurrentUser, db: DB) -> dict:
    return ielts_tests.get_attempt(db, user, attempt_id)


@router.get("/{slug}")
def get_test(slug: str, user: CurrentUser, db: DB) -> dict:
    _gate(user, db, slug)
    return ielts_tests.get_test(db, slug)


@router.get("/{slug}/audio/{part}")
def audio(slug: str, part: int, user: CurrentUser, db: DB) -> dict:
    _gate(user, db, slug)
    return ielts_tests.audio_script(db, slug, part)


@router.get("/{slug}/audio/{part}/file")
def audio_file(slug: str, part: int, user: CurrentUser, db: DB) -> Response:
    _gate(user, db, slug)
    return Response(tts.get_audio(db, slug, part), media_type="audio/mpeg",
                    headers={"Cache-Control": "private, max-age=3600", "Accept-Ranges": "none"})


@router.post("/{slug}/submit")
def submit(slug: str, data: SubmitIn, user: CurrentUser, db: DB) -> dict:
    _gate(user, db, slug)
    return ielts_tests.submit(db, user, slug, data.answers, data.seconds_used)
