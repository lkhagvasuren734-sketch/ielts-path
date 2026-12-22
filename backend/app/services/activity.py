"""Daily activity log + learning streaks (in the student's local timezone)."""
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

from sqlalchemy import select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.orm import Session

from app.models import LearningActivity, LearningStreak, User
from app.services.access import utcnow


DEFAULT_TZ = "Asia/Ulaanbaatar"


def user_tz(name: str | None) -> ZoneInfo:
    """The student's timezone, or the default when the stored name isn't a real one."""
    try:
        return ZoneInfo(name or DEFAULT_TZ)
    except (KeyError, ValueError, OSError):
        return ZoneInfo(DEFAULT_TZ)


def local_today(user: User, now: datetime | None = None) -> date:
    return (now or utcnow()).astimezone(user_tz(user.profile.timezone if user.profile else None)).date()


def record_activity(db: Session, user: User, minutes: int = 0, lessons_completed: int = 0,
                    questions_answered: int = 0, words_reviewed: int = 0) -> None:
    today = local_today(user)
    stmt = insert(LearningActivity).values(
        user_id=user.id, activity_date=today, minutes=minutes, lessons_completed=lessons_completed,
        questions_answered=questions_answered, words_reviewed=words_reviewed,
    ).on_conflict_do_update(
        constraint="uq_activity_user_date",
        set_={
            "minutes": LearningActivity.minutes + minutes,
            "lessons_completed": LearningActivity.lessons_completed + lessons_completed,
            "questions_answered": LearningActivity.questions_answered + questions_answered,
            "words_reviewed": LearningActivity.words_reviewed + words_reviewed,
        },
    )
    db.execute(stmt)
    _touch_streak(db, user, today)


def _touch_streak(db: Session, user: User, today: date) -> None:
    s = db.scalar(select(LearningStreak).where(LearningStreak.user_id == user.id).with_for_update())
    if s is None:
        s = LearningStreak(user_id=user.id, current_streak=0, longest_streak=0)
        db.add(s)
    if s.last_activity_date == today:
        return
    if s.last_activity_date == today - timedelta(days=1):
        s.current_streak += 1
    else:
        s.current_streak = 1
    s.longest_streak = max(s.longest_streak, s.current_streak)
    s.last_activity_date = today


def current_streak(db: Session, user: User) -> tuple[int, int]:
    s = db.scalar(select(LearningStreak).where(LearningStreak.user_id == user.id))
    if not s or not s.last_activity_date:
        return 0, 0
    # A streak is broken if the last activity was before yesterday.
    if s.last_activity_date < local_today(user) - timedelta(days=1):
        return 0, s.longest_streak
    return s.current_streak, s.longest_streak
