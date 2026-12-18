import uuid

from fastapi import APIRouter
from pydantic import BaseModel, Field
from sqlalchemy import select

from app.api.deps import DB, CurrentUser
from app.core.errors import not_found
from app.models import AssessmentAttempt, AssessmentResult
from app.models.enums import AttemptStatus
from app.services import placement
from app.api.english_only import EnglishOnlyRoute

router = APIRouter(route_class=EnglishOnlyRoute, prefix="/placement", tags=["placement"])


class PlacementAnswer(BaseModel):
    question_id: uuid.UUID
    key: str | None = Field(default=None, max_length=10)
    text: str | None = Field(default=None, max_length=6000)


class PlacementSubmit(BaseModel):
    answers: list[PlacementAnswer] = Field(max_length=200)


@router.get("")
def get_placement(user: CurrentUser, db: DB) -> dict:
    """The placement test (questions without answer keys), any attempt in progress, and the latest result."""
    a = placement.get_placement(db)
    current = db.scalar(select(AssessmentAttempt).where(
        AssessmentAttempt.user_id == user.id, AssessmentAttempt.assessment_id == a.id,
        AssessmentAttempt.status == AttemptStatus.in_progress))
    last = db.scalar(select(AssessmentResult).where(AssessmentResult.user_id == user.id)
                     .order_by(AssessmentResult.created_at.desc()).limit(1))
    pub = placement.public_assessment(a)
    from app.services import tts
    with_file = tts.exercise_ids_with_audio(db, [x["id"] for x in pub["sections"] if x["has_audio_transcript"]])
    for x in pub["sections"]:
        x["has_audio_file"] = x["id"] in with_file
    return {
        "assessment": pub,
        "attempt": {"id": current.id, "started_at": current.started_at} if current else None,
        "last_result": placement.result_payload(last) if last else None,
    }


@router.post("/start")
def start(user: CurrentUser, db: DB) -> dict:
    att = placement.start_attempt(db, user)
    return {"id": att.id, "started_at": att.started_at}


@router.post("/attempts/{attempt_id}/submit")
def submit(attempt_id: uuid.UUID, data: PlacementSubmit, user: CurrentUser, db: DB) -> dict:
    return placement.result_payload(placement.submit_attempt(db, user, attempt_id, data.answers))


@router.get("/results/{attempt_id}")
def result(attempt_id: uuid.UUID, user: CurrentUser, db: DB) -> dict:
    r = db.scalar(select(AssessmentResult).where(AssessmentResult.attempt_id == attempt_id))
    if r is None or r.user_id != user.id:
        raise not_found("Result")
    return placement.result_payload(r)
