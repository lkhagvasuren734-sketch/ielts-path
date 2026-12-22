"""Student dashboard summary."""
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.errors import AppError
from app.models import LearningActivity, StudentVocabulary, User
from app.models.enums import VocabStatus
from app.services import ai_feedback, curriculum, gamification
from app.services.access import get_access_state
from app.services import learning_engine, reports
from app.services.activity import current_streak, local_today



def primary_course_slug(user: User) -> str:
    p = user.profile
    level = (p.current_level or p.self_reported_level) if p else None
    return f"general-{(level or 'A1').lower()}"


def build_dashboard(db: Session, user: User) -> dict:
    slug = primary_course_slug(user)
    tree = None
    try:
        tree = curriculum.course_tree(db, user, curriculum.load_course(db, slug))
    except AppError:
        pass
    completed, total = (tree["completed_lessons"], tree["lesson_count"]) if tree else (0, 0)
    recs = learning_engine.recommend(db, user, limit=3, known=tree)
    next_lesson = recs[0] if recs else None
    streak, longest = current_streak(db, user)
    today = local_today(user)
    today_minutes = db.scalar(select(LearningActivity.minutes).where(
        LearningActivity.user_id == user.id, LearningActivity.activity_date == today)) or 0
    vocab = dict(db.execute(select(StudentVocabulary.status, func.count()).where(StudentVocabulary.user_id == user.id)
                            .group_by(StudentVocabulary.status)).all())
    scores = learning_engine.skill_profile(db, user)
    measured = {k: v for k, v in scores.items() if v is not None}
    weakest = min(measured, key=measured.get) if measured else None
    p = user.profile
    reports.notify_weekly(db, user)
    db.commit()
    return {
        "current_level": (p.current_level or p.self_reported_level) if p else None,
        "target_band": p.target_band if p else None,
        "target_exam_date": p.target_exam_date if p else None,
        "placement_required": bool(p and p.placement_required),
        "daily_goal_minutes": p.daily_study_minutes if p else 60,
        "today_minutes": today_minutes,
        "streak": streak, "longest_streak": longest,
        "course": {"slug": slug, "title": tree["title"] if tree else None, "title_mn": tree["title_mn"] if tree else None},
        "completed_lessons": completed, "remaining_lessons": max(0, total - completed), "total_lessons": total,
        "skill_scores": scores, "weakest_skill": weakest,
        "next_lesson": next_lesson,
        "also_recommended": recs[1:],
        "repeated_mistakes": learning_engine.repeated_mistakes(db, user.id),
        "reassessment_due": learning_engine.reassessment_due(db, user),
        "consistency_14d": learning_engine.consistency(db, user),
        "vocabulary": {"learning": sum(v for k, v in vocab.items() if k != VocabStatus.mastered),
                       "mastered": vocab.get(VocabStatus.mastered, 0)},
        "gamification": gamification.summary(db, user),
        "access": get_access_state(db, user).__dict__,
        "ai_feedback": ai_feedback.status_for_user(db, user),
    }
