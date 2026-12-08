"""Level progression for General English: each CEFR level ends with a level exam; passing it opens the next level."""
from sqlalchemy.orm import Session

from app.models import Course, Lesson, StudentSkillScore, User
from app.models.enums import CEFR_ORDER, CEFRLevel, NotificationType, Role, Skill, Track
from app.services.notifications import notify

LEVEL_EXAM_SLUG = "level-exam"


def user_level(user: User) -> str:
    p = user.profile
    lvl = (p.current_level or p.self_reported_level) if p else None
    return (lvl.value if hasattr(lvl, "value") else lvl) or "A1"


def course_level_locked(user: User, course: Course) -> bool:
    """A General English level opens once the student has reached it (placement test or the previous level exam)."""
    if user.role == Role.admin or course.track != Track.general_english or not course.cefr_level:
        return False
    return CEFR_ORDER.index(course.cefr_level.value) > CEFR_ORDER.index(user_level(user))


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
    db.add(StudentSkillScore(user_id=user.id, skill=Skill.grammar, score=score, source="level_exam", source_id=lesson.id))
    notify(db, user.id, NotificationType.assessment_ready, f"Level up: you are now {new}", f"Түвшин ахилаа: та одоо {new} түвшинд",
           body_en=f"You passed the {course.cefr_level.value} level exam. The {new} lessons are now open.",
           body_mn=f"Та {course.cefr_level.value} түвшний шалгалтад тэнцлээ. {new} түвшний хичээлүүд нээгдлээ.",
           link="/learn", dedupe_key=f"level-up:{user.id}:{new}")
    return new
