"""Student dashboard summary."""
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.errors import AppError
from app.models import LearningActivity, StudentSkillScore, StudentVocabulary, User
from app.models.enums import ProgressStatus, Skill, VocabStatus
from app.services import curriculum
from app.services.access import get_access_state
from app.services.activity import current_streak, local_today

ALL_SKILLS = [s.value for s in Skill]


def latest_skill_scores(db: Session, user_id) -> dict[str, float | None]:
    sub = (select(StudentSkillScore.skill, StudentSkillScore.score,
                  func.row_number().over(partition_by=StudentSkillScore.skill,
                                         order_by=StudentSkillScore.measured_at.desc()).label("rn"))
           .where(StudentSkillScore.user_id == user_id).subquery())
    rows = db.execute(select(sub.c.skill, sub.c.score).where(sub.c.rn == 1)).all()
    out: dict[str, float | None] = {s: None for s in ALL_SKILLS}
    for skill, score in rows:
        out[skill.value if hasattr(skill, "value") else skill] = float(score)
    return out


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
    next_lesson, completed, total = None, 0, 0
    if tree:
        completed, total = tree["completed_lessons"], tree["lesson_count"]
        for m in tree["modules"]:
            for l in m["lessons"]:
                if l["status"] != ProgressStatus.completed and next_lesson is None and not l["locked"]:
                    next_lesson = {**l, "module_title": m["title"], "module_title_mn": m["title_mn"], "course_slug": slug}
    streak, longest = current_streak(db, user)
    today = local_today(user)
    today_minutes = db.scalar(select(LearningActivity.minutes).where(
        LearningActivity.user_id == user.id, LearningActivity.activity_date == today)) or 0
    vocab = dict(db.execute(select(StudentVocabulary.status, func.count()).where(StudentVocabulary.user_id == user.id)
                            .group_by(StudentVocabulary.status)).all())
    scores = latest_skill_scores(db, user.id)
    measured = {k: v for k, v in scores.items() if v is not None}
    weakest = min(measured, key=measured.get) if measured else None
    p = user.profile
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
        "vocabulary": {"learning": sum(v for k, v in vocab.items() if k != VocabStatus.mastered),
                       "mastered": vocab.get(VocabStatus.mastered, 0)},
        "access": get_access_state(db, user).__dict__,
    }
