import uuid

from fastapi import APIRouter, Response
from pydantic import BaseModel, Field

from app.api.deps import DB, CurrentUser
from app.core.errors import not_found
from app.services import level_test, tts
from app.services.access import get_access_state
from app.api.english_only import EnglishOnlyRoute

router = APIRouter(route_class=EnglishOnlyRoute, prefix="/level-test", tags=["level-test"])


class SubmitIn(BaseModel):
    reading: dict[str, str] = Field(default_factory=dict, max_length=40)
    listening: dict[str, str] = Field(default_factory=dict, max_length=40)
    writing: str = Field(default="", max_length=6000)
    speaking: list[str] = Field(default_factory=list, max_length=3)


@router.get("")
def status(user: CurrentUser, db: DB) -> dict:
    return level_test.status(db, user)


@router.post("/start")
def start(user: CurrentUser, db: DB) -> dict:
    a = level_test.start(db, user)
    return {"id": a.id, "started_at": a.started_at, "content": level_test.public_content(db, a.variant)}


@router.get("/attempts/{attempt_id}")
def attempt(attempt_id: uuid.UUID, user: CurrentUser, db: DB) -> dict:
    a = level_test.get_attempt(db, user, attempt_id)
    if a.status != "in_progress":
        return {"id": a.id, "status": a.status}
    return {"id": a.id, "started_at": a.started_at, "content": level_test.public_content(db, a.variant)}


@router.post("/attempts/{attempt_id}/submit")
def submit(attempt_id: uuid.UUID, data: SubmitIn, user: CurrentUser, db: DB) -> dict:
    a = level_test.submit(db, user, attempt_id, data.model_dump())
    return level_test.result_payload(a, get_access_state(db, user).has_premium)


@router.get("/results/{attempt_id}")
def result(attempt_id: uuid.UUID, user: CurrentUser, db: DB) -> dict:
    a = level_test.get_attempt(db, user, attempt_id)
    if a.status != "submitted":
        raise not_found("Result")
    return level_test.result_payload(a, get_access_state(db, user).has_premium)


@router.get("/audio/{key}")
def audio(key: str, user: CurrentUser, db: DB) -> Response:
    if len(key) != 64 or any(c not in "0123456789abcdef" for c in key):
        raise not_found("Audio")
    return Response(content=tts.get_clip(db, key), media_type="audio/mpeg", headers={"Cache-Control": "private, max-age=3600"})
