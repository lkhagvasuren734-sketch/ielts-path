"""XP, levels and badges, derived from the activity log (no extra tables, so it can never drift out of sync).

XP = 20 per completed lesson + 2 per answered question + 3 per reviewed word + 1 per studied minute.
Level n needs 100 * (n-1)^2 XP in total (level 2 = 100, level 3 = 400, level 4 = 900, ...)."""
import math

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models import LearningActivity, User
from app.services.activity import current_streak

BADGES = [  # key, metric, threshold, title_en, title_mn
    ("first_lesson", "lessons", 1, "First lesson", "Анхны хичээл"),
    ("ten_lessons", "lessons", 10, "10 lessons", "10 хичээл"),
    ("fifty_lessons", "lessons", 50, "50 lessons", "50 хичээл"),
    ("hundred_answers", "questions", 100, "100 answers", "100 хариулт"),
    ("thousand_answers", "questions", 1000, "1,000 answers", "1,000 хариулт"),
    ("word_collector", "words", 50, "50 words reviewed", "50 үг давтсан"),
    ("word_master", "words", 500, "500 words reviewed", "500 үг давтсан"),
    ("streak_3", "longest_streak", 3, "3-day streak", "3 өдөр дараалан"),
    ("streak_7", "longest_streak", 7, "7-day streak", "7 өдөр дараалан"),
    ("streak_30", "longest_streak", 30, "30-day streak", "30 өдөр дараалан"),
    ("hours_10", "hours", 10, "10 hours of study", "10 цаг суралцсан"),
]


def level_for_xp(xp: int) -> tuple[int, int, int]:
    """(level, xp at the start of this level, xp needed for the next level)."""
    level = int(math.sqrt(xp / 100)) + 1
    return level, 100 * (level - 1) ** 2, 100 * level ** 2


def summary(db: Session, user: User) -> dict:
    row = db.execute(select(
        func.coalesce(func.sum(LearningActivity.minutes), 0), func.coalesce(func.sum(LearningActivity.lessons_completed), 0),
        func.coalesce(func.sum(LearningActivity.questions_answered), 0), func.coalesce(func.sum(LearningActivity.words_reviewed), 0),
    ).where(LearningActivity.user_id == user.id)).one()
    minutes, lessons, questions, words = (int(x) for x in row)
    _, longest = current_streak(db, user)
    xp = 20 * lessons + 2 * questions + 3 * words + minutes
    level, start, nxt = level_for_xp(xp)
    metrics = {"lessons": lessons, "questions": questions, "words": words, "longest_streak": longest, "hours": minutes // 60}
    badges = [{"key": k, "title_en": en, "title_mn": mn, "earned": metrics[m] >= n,
               "progress": min(metrics[m], n), "target": n} for k, m, n, en, mn in BADGES]
    return {"xp": xp, "level": level, "level_start_xp": start, "next_level_xp": nxt,
            "level_progress": round((xp - start) / (nxt - start), 3), "badges": badges,
            "badges_earned": sum(b["earned"] for b in badges)}
