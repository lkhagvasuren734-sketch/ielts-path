import uuid

from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.api.deps import DB, CurrentUser
from app.services import ielts_tests

router = APIRouter(prefix="/ielts-tests", tags=["ielts-tests"])


class SubmitIn(BaseModel):
    answers: dict[str, str] = Field(default_factory=dict, max_length=400)
    seconds_used: int | None = Field(default=None, ge=0, le=14400)


@router.get("")
def list_tests(user: CurrentUser, db: DB) -> list[dict]:
    return ielts_tests.list_tests(db, user)


@router.get("/history")
def history(user: CurrentUser, db: DB) -> list[dict]:
    return ielts_tests.history(db, user)


@router.get("/attempts/{attempt_id}")
def attempt(attempt_id: uuid.UUID, user: CurrentUser, db: DB) -> dict:
    return ielts_tests.get_attempt(db, user, attempt_id)


@router.get("/{slug}")
def get_test(slug: str, user: CurrentUser, db: DB) -> dict:
    return ielts_tests.get_test(db, slug)


@router.get("/{slug}/audio/{part}")
def audio(slug: str, part: int, user: CurrentUser, db: DB) -> dict:
    return ielts_tests.audio_script(db, slug, part)


@router.post("/{slug}/submit")
def submit(slug: str, data: SubmitIn, user: CurrentUser, db: DB) -> dict:
    return ielts_tests.submit(db, user, slug, data.answers, data.seconds_used)
