"""Level progression for General English: each CEFR level ends with a level exam; passing it opens the next level."""
from sqlalchemy.orm import Session

from app.models import Course, Lesson, User
from app.models.enums import CEFR_ORDER, CEFRLevel, NotificationType, Role, Track
from app.services.notifications import notify

LEVEL_EXAM_SLUG = "level-exam"


def user_level(user: User) -> str:
    p = user.profile
    lvl = (p.current_level or p.self_reported_level) if p else None
    return (lvl.value if hasattr(lvl, "value") else lvl) or "A1"


IELTS_MIN_LEVEL = "B2"  # passing the B1 level exam promotes a student to B2, which opens IELTS


def course_scope(course: Course) -> str | None:
    """The plan scope that pays for a course: its CEFR level, or "IELTS" for the IELTS track."""
    if course.track == Track.ielts_academic:
        return "IELTS"
    return course.cefr_level.value if course.cefr_level else None


def ielts_level_locked(user: User) -> bool:
    return user.role != Role.admin and CEFR_ORDER.index(user_level(user)) < CEFR_ORDER.index(IELTS_MIN_LEVEL)


def course_level_locked(user: User, course: Course) -> bool:
    """A1 and A2 are open to everyone. B1 and above open once the student has reached the level (placement or the
    previous level exam). IELTS opens after the B1 exam is passed."""
    if user.role == Role.admin:
        return False
    if course.track == Track.ielts_academic:
        return ielts_level_locked(user)
    if course.track != Track.general_english or not course.cefr_level:
        return False
    if CEFR_ORDER.index(course.cefr_level.value) <= CEFR_ORDER.index("A2"):  # Pre-A1, A1 and A2 are always open
        return False
    return CEFR_ORDER.index(course.cefr_level.value) > CEFR_ORDER.index(user_level(user))


def exam_variants(lesson: Lesson) -> list[int]:
    return sorted({e.variant or 1 for e in lesson.exercises}) or [1]


def exam_variant(db: Session, user: User, lesson: Lesson) -> int:
    """Which version of the level exam this student gets now. It looks random, but stays the same until the attempt is
    finished (so a reload never changes the questions) and every version is used once before any repeats."""
    import random
    from sqlalchemy import func, select
    from app.models import LevelExamResult
    variants = exam_variants(lesson)
    if len(variants) == 1:
        return variants[0]
    taken = db.scalar(select(func.count()).select_from(LevelExamResult).where(LevelExamResult.user_id == user.id,
                                                                                 LevelExamResult.lesson_id == lesson.id)) or 0
    order = random.Random(f"{user.id}:{lesson.id}").sample(variants, len(variants))
    return order[taken % len(order)]


def is_level_exam(lesson: Lesson) -> bool:
    return lesson.slug == LEVEL_EXAM_SLUG


def promote_after_exam(db: Session, user: User, lesson: Lesson, score) -> str | None:
    """Called once when a student passes a level exam. Returns the new level, or None if nothing changed."""
    course = lesson.module.course
    if course.track != Track.general_english or not course.cefr_level:
        return None
    idx = CEFR_ORDER.index(course.cefr_level.value)
    if idx + 1 >= len(CEFR_ORDER):
        notify(db, user.id, NotificationType.assessment_ready, "You completed C2!", "Та C2 түвшинг дүүргэлээ!",
               body_en="Congratulations on finishing the whole General English course.",
               body_mn="Ерөнхий англи хэлний бүх түвшинг дуусгасанд баяр хүргэе.", link="/learn",
               dedupe_key=f"level-done:{user.id}:C2")
        return None
    new = CEFR_ORDER[idx + 1]
    if CEFR_ORDER.index(user_level(user)) >= idx + 1:
        return None  # already at or above the next level
    user.profile.current_level = CEFRLevel(new)
    notify(db, user.id, NotificationType.assessment_ready, f"Level up: you are now {new}", f"Түвшин ахилаа: та одоо {new} түвшинд",
           body_en=f"You passed the {course.cefr_level.value} level exam. The {new} lessons are now open.",
           body_mn=f"Та {course.cefr_level.value} түвшний шалгалтад тэнцлээ. {new} түвшний хичээлүүд нээгдлээ.",
           link="/learn", dedupe_key=f"level-up:{user.id}:{new}")
    return new
