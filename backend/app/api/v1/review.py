"""Mistake revision and writing/speaking history."""
import uuid

from fastapi import APIRouter, BackgroundTasks, Query
from pydantic import BaseModel, Field
from sqlalchemy import select

from app.api.deps import DB, CurrentUser, PremiumUser
from app.core.errors import AppError, not_found
from app.models import AIFeedback, Answer, Question, SpeakingAttempt, WritingSubmission
from app.models.enums import AIFeedbackTarget
from app.services import ai_feedback, answer_diagnosis, grading, learning_engine
from app.services.activity import record_activity
from app.api.english_only import EnglishOnlyRoute

router = APIRouter(route_class=EnglishOnlyRoute, tags=["review"])


class RetryIn(BaseModel):
    key: str | None = Field(default=None, max_length=10)
    text: str | None = Field(default=None, max_length=2000)


@router.get("/review/mistakes")
def mistakes(user: PremiumUser, db: DB, limit: int = Query(10, ge=1, le=30)) -> dict:
    items = []
    for a, q in learning_engine.mistakes_for_review(db, user.id, limit):
        items.append({"answer_id": a.id, "question_id": q.id, "question_type": q.question_type, "prompt": q.prompt,
                      "prompt_mn": q.prompt_mn, "options": q.options, "grammar_tag": q.grammar_tag,
                      "your_answer": a.response.get("text") or next((o["text"] for o in (q.options or []) if o["key"] == a.response.get("key")), None),
                      "answered_at": a.created_at})
    return {"items": items, "repeated": learning_engine.repeated_mistakes(db, user.id)}


@router.post("/review/mistakes/{answer_id}")
def retry_mistake(answer_id: uuid.UUID, data: RetryIn, user: PremiumUser, db: DB) -> dict:
    a = db.get(Answer, answer_id)
    if a is None or a.user_id != user.id:
        raise not_found("Mistake")
    q = db.get(Question, a.question_id)
    if not grading.is_objective(q):
        raise AppError("not_reviewable", "This question can't be reviewed here", 422)
    ok = bool(grading.grade(q, {"key": data.key, "text": data.text}))
    if ok:
        for old in db.scalars(select(Answer).where(Answer.user_id == user.id, Answer.question_id == q.id,
                                                   Answer.is_correct.is_(False))):
            old.reviewed = True
    diagnosis = None
    if not ok and q.question_type in grading.OBJECTIVE_TEXT:
        diagnosis = answer_diagnosis.diagnose(data.text, (q.correct_answer or {}).get("accepted", []), q.prompt)
    record_activity(db, user, questions_answered=1)
    db.commit()
    return {"is_correct": ok, "correct_answer": grading.display_answer(q), "explanation_en": q.explanation_en,
            "explanation_mn": q.explanation_mn, "diagnosis": diagnosis}


def _feedback(db, target_type, ids):
    rows = db.scalars(select(AIFeedback).where(AIFeedback.target_type == target_type, AIFeedback.target_id.in_(ids))
                      .order_by(AIFeedback.created_at))
    out: dict = {}
    for r in rows:  # oldest first: the latest AI result wins, the rubric is kept alongside it
        entry = out.setdefault(r.target_id, {"provider": None, "status": None, "feedback": None,
                                             "estimated_band": None, "rubric": None, "ai": None, "ai_error": None})
        if r.provider == "rubric":
            entry["rubric"] = r.feedback
        elif r.status == "ready":
            entry["ai"], entry["ai_error"] = r.feedback, None
        else:
            entry["ai_error"] = r.error
        entry.update(provider=r.provider, status=r.status, feedback=r.feedback, estimated_band=r.estimated_band)
    for e in out.values():  # prefer showing the AI result if there is one
        if e["ai"]:
            e.update(provider="ai", status="ready", feedback=e["ai"])
        elif e["rubric"]:
            e.update(provider="rubric", status="ready", feedback=e["rubric"])
    return out


def _writing_out(s: WritingSubmission, fb: dict) -> dict:
    return {"id": s.id, "task_type": s.task_type, "prompt": s.prompt, "text": s.text, "word_count": s.word_count,
            "score": s.score, "estimated_band": s.estimated_band, "feedback_status": s.feedback_status,
            "created_at": s.created_at, "lesson_id": s.lesson_id, "feedback": fb.get(s.id)}


def _speaking_out(s: SpeakingAttempt, fb: dict) -> dict:
    return {"id": s.id, "part": s.part, "prompt": s.prompt, "transcript": s.transcript,
            "duration_seconds": s.duration_seconds, "feedback_status": s.feedback_status, "score": s.score,
            "estimated_band": s.estimated_band, "created_at": s.created_at, "lesson_id": s.lesson_id,
            "feedback": fb.get(s.id)}


@router.get("/writing/submissions")
def writing_history(user: CurrentUser, db: DB, limit: int = Query(30, le=100)) -> list[dict]:
    """Writing history stays visible even after access ends (it's the student's own work)."""
    subs = db.scalars(select(WritingSubmission).where(WritingSubmission.user_id == user.id)
                      .order_by(WritingSubmission.created_at.desc()).limit(limit)).all()
    fb = _feedback(db, AIFeedbackTarget.writing_submission, [s.id for s in subs])
    return [_writing_out(s, fb) for s in subs]


@router.get("/writing/submissions/{submission_id}")
def writing_submission(submission_id: uuid.UUID, user: CurrentUser, db: DB) -> dict:
    s = db.get(WritingSubmission, submission_id)
    if s is None or s.user_id != user.id:
        raise not_found("Submission")
    return _writing_out(s, _feedback(db, AIFeedbackTarget.writing_submission, [s.id]))


@router.get("/speaking/attempts")
def speaking_history(user: CurrentUser, db: DB, limit: int = Query(30, le=100)) -> list[dict]:
    rows = db.scalars(select(SpeakingAttempt).where(SpeakingAttempt.user_id == user.id)
                      .order_by(SpeakingAttempt.created_at.desc()).limit(limit)).all()
    fb = _feedback(db, AIFeedbackTarget.speaking_attempt, [s.id for s in rows])
    return [_speaking_out(s, fb) for s in rows]


@router.get("/speaking/attempts/{attempt_id}")
def speaking_attempt(attempt_id: uuid.UUID, user: CurrentUser, db: DB) -> dict:
    s = db.get(SpeakingAttempt, attempt_id)
    if s is None or s.user_id != user.id:
        raise not_found("Attempt")
    return _speaking_out(s, _feedback(db, AIFeedbackTarget.speaking_attempt, [s.id]))


@router.get("/ai/status")
def ai_status(user: CurrentUser, db: DB) -> dict:
    """Whether AI feedback is switched on and how many requests the student has left today."""
    return ai_feedback.status_for_user(db, user)


@router.post("/writing/submissions/{submission_id}/ai-feedback", status_code=202)
def request_writing_feedback(submission_id: uuid.UUID, user: PremiumUser, db: DB, background: BackgroundTasks) -> dict:
    job = ai_feedback.request_again(db, user, AIFeedbackTarget.writing_submission, submission_id)
    background.add_task(ai_feedback.run_job, *job)
    return {"status": "pending"}


@router.post("/speaking/attempts/{attempt_id}/ai-feedback", status_code=202)
def request_speaking_feedback(attempt_id: uuid.UUID, user: PremiumUser, db: DB, background: BackgroundTasks) -> dict:
    job = ai_feedback.request_again(db, user, AIFeedbackTarget.speaking_attempt, attempt_id)
    background.add_task(ai_feedback.run_job, *job)
    return {"status": "pending"}
