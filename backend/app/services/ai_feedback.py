"""AI writing & speaking feedback lifecycle.

1. On submission the automatic rubric runs immediately (writing). If an AI provider is configured and the
   student has quota left, the submission is marked `pending` and a background job is scheduled.
2. The job calls the provider in its own DB session and stores an AIFeedback row (ready or failed).
3. The student sees the result in their history; failed or stuck jobs can be retried.

AI bands are always labelled as estimates. Nothing here ever claims an official IELTS score.
"""
import logging
import uuid
from datetime import timedelta
from decimal import Decimal

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.errors import AppError, not_found
from app.core.logging import log_extra
from app.models import AIFeedback, Question, SpeakingAttempt, User, UserProfile, WritingSubmission
from app.models.enums import AIFeedbackTarget, FeedbackStatus, NotificationType
from app.services.access import get_access_state, utcnow
from app.services.ai.provider import AIFailed, AIRefused, SpeakingTask, WritingTask, get_provider
from app.services.ai.schemas import round_band
from app.services.notifications import notify

log = logging.getLogger("app.ai")

DISCLAIMER_EN = "Estimated band for practice only. This is not an official IELTS score."
DISCLAIMER_MN = "Зөвхөн дадлагад зориулсан ойролцоо оноо. Албан ёсны IELTS оноо биш."
STUCK_AFTER = timedelta(minutes=10)
MIN_SPEAKING_WORDS = 5
FREE_AI_TOTAL = 5  # AI feedback costs money: students who have not paid get this many in total, on the free IELTS lessons

Job = tuple[AIFeedbackTarget, uuid.UUID]


def quota_used_today(db: Session, user_id: uuid.UUID) -> int:
    since = utcnow() - timedelta(hours=24)
    return db.scalar(select(func.count()).select_from(AIFeedback).where(
        AIFeedback.user_id == user_id, AIFeedback.provider != "rubric", AIFeedback.created_at >= since)) or 0


def status_for_user(db: Session, user: User) -> dict:
    s = get_settings()
    enabled = get_provider() is not None
    used = quota_used_today(db, user.id) if enabled else 0
    return {"enabled": enabled, "daily_limit": s.ai_daily_limit_per_user, "used_last_24h": used,
            "remaining": max(0, s.ai_daily_limit_per_user - used) if enabled else 0}


def _can_queue(db: Session, user: User) -> bool:
    if get_provider() is None or quota_used_today(db, user.id) >= get_settings().ai_daily_limit_per_user:
        return False
    if get_access_state(db, user).has_premium:
        return True
    used = db.scalar(select(func.count()).select_from(AIFeedback).where(AIFeedback.user_id == user.id, AIFeedback.provider != "rubric")) or 0
    return used < FREE_AI_TOTAL


def queue_writing(db: Session, user: User, ws: WritingSubmission) -> Job | None:
    """Called after the rubric is stored. Leaves the rubric result in place if AI isn't available."""
    if not _can_queue(db, user):
        return None
    ws.feedback_status = FeedbackStatus.pending
    return (AIFeedbackTarget.writing_submission, ws.id)


def queue_speaking(db: Session, user: User, sa: SpeakingAttempt) -> Job | None:
    words = len((sa.transcript or "").split())
    if words < MIN_SPEAKING_WORDS:
        sa.feedback_status = FeedbackStatus.unavailable
        return None
    if not _can_queue(db, user):
        sa.feedback_status = FeedbackStatus.unavailable
        return None
    sa.feedback_status = FeedbackStatus.pending
    return (AIFeedbackTarget.speaking_attempt, sa.id)


def _profile(db: Session, user_id) -> tuple[str | None, float | None]:
    p = db.scalar(select(UserProfile).where(UserProfile.user_id == user_id))
    if p is None:
        return None, None
    level = (p.current_level or p.self_reported_level)
    return (level.value if level else None), (float(p.target_band) if p.target_band else None)


def _payload(data, kind: str) -> dict:
    out = data.model_dump()
    out["estimated_band"] = round_band(out["estimated_band"])
    for c in out["criteria"]:
        c["band"] = round_band(c["band"])
    if kind == "speaking":
        # The provider receives a transcript, not a recording; no acoustic pronunciation rating.
        out["criteria"] = [c for c in out["criteria"] if c.get("name") != "pronunciation"]
        en = "Provisional transcript-based estimate for practice only. Pronunciation and acoustic fluency cannot be assessed from text. Not an official IELTS score."
        mn = "Зөвхөн бичвэрт тулгуурласан дадлагын урьдчилсан үнэлгээ. Дуудлага, ярианы бодит хэмнэлийг бичвэрээс үнэлэх боломжгүй. Албан ёсны IELTS оноо биш."
    else:
        en, mn = DISCLAIMER_EN, DISCLAIMER_MN
    out.update(method="ai", kind=kind, disclaimer_en=en, disclaimer_mn=mn)
    return out


def run_job(target_type: AIFeedbackTarget, target_id: uuid.UUID) -> None:
    """Background entry point: opens its own session so it can run after the HTTP response."""
    from app.db.session import SessionLocal
    with SessionLocal() as db:
        try:
            _run(db, target_type, target_id)
        except Exception:
            db.rollback()
            log.exception("AI job crashed", extra=log_extra(target=str(target_id)))
            target = db.get(WritingSubmission if target_type == AIFeedbackTarget.writing_submission else SpeakingAttempt,
                            target_id)
            if target is not None and target.feedback_status == FeedbackStatus.pending:
                target.feedback_status = FeedbackStatus.failed
                db.commit()


def _run(db: Session, target_type: AIFeedbackTarget, target_id: uuid.UUID) -> None:
    provider = get_provider()
    is_writing = target_type == AIFeedbackTarget.writing_submission
    target = db.get(WritingSubmission if is_writing else SpeakingAttempt, target_id)
    if target is None or target.feedback_status != FeedbackStatus.pending:
        return
    if provider is None:
        target.feedback_status = FeedbackStatus.ready if is_writing else FeedbackStatus.unavailable
        db.commit()
        return
    level, band = _profile(db, target.user_id)
    q = db.get(Question, target.question_id) if is_writing and target.question_id else None
    db.commit()  # give the database connection back while the AI works (up to two minutes)
    try:
        if is_writing:
            result = provider.writing_feedback(WritingTask(
                task_type=target.task_type, prompt=target.prompt, text=target.text, word_count=target.word_count,
                min_words=q.min_words if q else None, learner_level=level, target_band=band))
        else:
            result = provider.speaking_feedback(SpeakingTask(
                part=target.part, prompt=target.prompt, transcript=target.transcript or "",
                duration_seconds=target.duration_seconds, learner_level=level, target_band=band))
    except (AIRefused, AIFailed) as e:
        code = "declined" if isinstance(e, AIRefused) else str(e)
        db.add(AIFeedback(user_id=target.user_id, target_type=target_type, target_id=target.id,
                          status=FeedbackStatus.failed, provider=provider.name, error=code))
        target.feedback_status = FeedbackStatus.failed
        db.commit()
        return

    payload = _payload(result.data, "writing" if is_writing else "speaking")
    est = Decimal(str(payload["estimated_band"]))
    db.add(AIFeedback(user_id=target.user_id, target_type=target_type, target_id=target.id,
                      status=FeedbackStatus.ready, provider=provider.name, model=result.model, feedback=payload,
                      estimated_band=est, input_tokens=result.input_tokens, output_tokens=result.output_tokens))
    target.estimated_band = est
    target.score = (est * 100 / 9).quantize(Decimal("0.01"))
    target.feedback_status = FeedbackStatus.ready
    what_en, what_mn = ("writing", "бичгийн") if is_writing else ("speaking", "ярианы")
    notify(db, target.user_id, NotificationType.feedback_ready,
           f"Your {what_en} feedback is ready", f"Таны {what_mn} дасгалын үнэлгээ бэлэн боллоо",
           body_en=f"Estimated band {est}. {DISCLAIMER_EN}", body_mn=f"Ойролцоо оноо {est}. {DISCLAIMER_MN}",
           link="/writing" if is_writing else "/speaking", dedupe_key=f"feedback:{target.id}:{utcnow():%Y%m%d%H%M}")
    db.commit()


def request_again(db: Session, user: User, target_type: AIFeedbackTarget, target_id: uuid.UUID) -> Job:
    """Student-initiated retry for a failed, stuck or rubric-only submission."""
    model = WritingSubmission if target_type == AIFeedbackTarget.writing_submission else SpeakingAttempt
    target = db.get(model, target_id)
    if target is None or target.user_id != user.id:
        raise not_found("Submission")
    if get_provider() is None:
        raise AppError("ai_unavailable", "AI feedback is not available yet", 503, "AI үнэлгээ одоогоор идэвхгүй байна")
    stuck = target.feedback_status == FeedbackStatus.pending and target.updated_at < utcnow() - STUCK_AFTER
    has_ai = db.scalar(select(AIFeedback.id).where(AIFeedback.target_id == target.id, AIFeedback.provider != "rubric",
                                                   AIFeedback.status == FeedbackStatus.ready))
    if has_ai or (target.feedback_status == FeedbackStatus.pending and not stuck):
        raise AppError("feedback_in_progress", "Feedback is already ready or in progress", 409,
                       "Үнэлгээ аль хэдийн бэлэн эсвэл хийгдэж байна")
    if target_type == AIFeedbackTarget.speaking_attempt and len((target.transcript or "").split()) < MIN_SPEAKING_WORDS:
        raise AppError("too_short", "This answer is too short to assess", 422, "Хариулт үнэлэхэд хэт богино байна")
    if quota_used_today(db, user.id) >= get_settings().ai_daily_limit_per_user:
        raise AppError("ai_quota", "You've reached today's AI feedback limit", 429,
                       "Өнөөдрийн AI үнэлгээний хязгаарт хүрлээ")
    target.feedback_status = FeedbackStatus.pending
    db.commit()
    return (target_type, target.id)
