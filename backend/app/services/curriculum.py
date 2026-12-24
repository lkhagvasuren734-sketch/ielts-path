"""Course tree, lesson locking and progression rules."""
import uuid

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.core.errors import AppError, not_found, subscription_required
from app.models import Course, Exercise, Lesson, LessonProgress, Module, User
from app.models.enums import ProgressStatus, Role, Track
from app.services.levels import course_level_locked, course_scope, exam_variant, is_level_exam
from app.services.access import AccessState, get_access_state


def progress_map(db: Session, user_id: uuid.UUID, lesson_ids: list[uuid.UUID]) -> dict[uuid.UUID, LessonProgress]:
    if not lesson_ids:
        return {}
    rows = db.scalars(select(LessonProgress).where(LessonProgress.user_id == user_id,
                                                   LessonProgress.lesson_id.in_(lesson_ids)))
    return {r.lesson_id: r for r in rows}


def load_course(db: Session, slug: str, include_unpublished: bool = False) -> Course:
    q = select(Course).where(Course.slug == slug).options(
        selectinload(Course.modules).selectinload(Module.lessons)
    )
    course = db.scalar(q)
    if course is None or (not course.is_published and not include_unpublished):
        raise not_found("Course")
    return course


def ordered_lessons(course: Course, include_unpublished: bool = False) -> list[Lesson]:
    out: list[Lesson] = []
    for m in sorted(course.modules, key=lambda m: m.order_index):
        if not m.is_published and not include_unpublished:
            continue
        out.extend(l for l in sorted(m.lessons, key=lambda l: l.order_index) if l.is_published or include_unpublished)
    return out


PRACTICE_TEST_PREFIX = "practice-test-"  # slug of the full practice test modules in the IELTS course


def required_previous(course: Course, lessons: list[Lesson], idx: int) -> Lesson | None:
    """General English is one sequence. IELTS skills are independent: lessons unlock in order within a module.
    The parts of a full practice test are open from the start, so a low score in one part never blocks the rest."""
    if idx <= 0:
        return None
    if lessons[idx].module.slug.startswith(PRACTICE_TEST_PREFIX):
        return None
    prev = lessons[idx - 1]
    if course.track == Track.ielts_academic and prev.module_id != lessons[idx].module_id:
        return None
    return prev


def needs_placement(user: User, course: Course, access: AccessState) -> bool:
    """The placement test decides the General English level. It never blocks IELTS, which opens as soon as it is paid for,
    or the levels of the B1+ bundle."""
    if access.skips_exams(course_scope(course)):
        return False
    return course.track != Track.ielts_academic and bool(user.profile and user.profile.placement_required)


def lesson_lock(user: User, lesson: Lesson, prev: Lesson | None, progress: dict, has_premium: bool,
                placement_required: bool, level_locked: bool = False) -> str | None:
    """Return a lock reason, or None when the lesson can be opened."""
    if user.role == Role.admin:
        return None
    p = progress.get(lesson.id)
    if lesson.is_premium and not has_premium:
        return "subscription_required"
    if p and p.status != ProgressStatus.not_started:
        return None  # always allow reviewing lessons already started/completed (while access lasts)
    if not lesson.is_premium and prev is None:
        return None  # a free first lesson is open to every signed-in user, whatever their placement or level lock
    if placement_required:
        return "placement_required"
    if level_locked:
        return "level_locked"
    if prev is not None and not is_level_exam(lesson):  # level exams can be taken whenever the student wants
        pp = progress.get(prev.id)
        if not pp or pp.status != ProgressStatus.completed:
            return "complete_previous"
    return None


def course_tree(db: Session, user: User, course: Course) -> dict:
    lessons = ordered_lessons(course)
    progress = progress_map(db, user.id, [l.id for l in lessons])
    access = get_access_state(db, user)
    placement_required = needs_placement(user, course, access)
    prev_of = {l.id: required_previous(course, lessons, i) for i, l in enumerate(lessons)}
    level_locked = course_level_locked(user, course, access)
    any_order = access.skips_exams(course_scope(course))
    modules = []
    total_done = 0
    for m in sorted(course.modules, key=lambda m: m.order_index):
        if not m.is_published:
            continue
        items, done = [], 0
        for l in sorted(m.lessons, key=lambda l: l.order_index):
            if not l.is_published:
                continue
            p = progress.get(l.id)
            covered = access.covers(course_scope(course))
            in_order = lesson_lock(user, l, prev_of[l.id], progress, covered, placement_required, level_locked)
            reason = lesson_lock(user, l, None, progress, covered, placement_required, level_locked) if any_order else in_order
            status = p.status if p else ProgressStatus.not_started
            done += status == ProgressStatus.completed
            items.append({
                "id": l.id, "slug": l.slug, "title": l.title, "title_mn": l.title_mn, "lesson_type": l.lesson_type,
                "skill": l.skill, "order_index": l.order_index, "estimated_minutes": l.estimated_minutes,
                "is_premium": l.is_premium, "status": status, "best_score": p.best_score if p else None,
                "locked": reason is not None, "lock_reason": reason,
                "in_order": in_order is None,  # what to suggest next still follows the course order when every lesson is open
            })
        total_done += done
        modules.append({
            "id": m.id, "slug": m.slug, "title": m.title, "title_mn": m.title_mn, "description": m.description,
            "description_mn": m.description_mn, "grammar_topic": m.grammar_topic, "order_index": m.order_index,
            "lessons": items, "completed_lessons": done,
        })
    return {
        "id": course.id, "slug": course.slug, "title": course.title, "title_mn": course.title_mn,
        "description": course.description, "description_mn": course.description_mn, "track": course.track,
        "cefr_level": course.cefr_level, "order_index": course.order_index, "module_count": len(modules),
        "lesson_count": len(lessons), "completed_lessons": total_done, "modules": modules,
        "level_locked": level_locked, "subscription_locked": user.role != Role.admin and not access.covers(course_scope(course)), "estimated_minutes": sum(l.estimated_minutes or 0 for l in lessons),
    }


LOCK_ERRORS = {
    "placement_required": AppError("placement_required", "Please complete the placement assessment first", 409,
                                   "Эхлээд түвшин тогтоох шалгалтаа өгнө үү"),
    "level_locked": AppError("level_locked", "Pass the previous level exam to open this level", 409,
                             "Энэ түвшинг нээхийн тулд өмнөх түвшний шалгалтад тэнцэнэ үү"),
    "complete_previous": AppError("lesson_locked", "Complete the previous lesson first", 409,
                                  "Өмнөх хичээлээ эхлээд дуусгана уу"),
}


def open_lesson(db: Session, user: User, lesson_id: uuid.UUID) -> tuple[Lesson, dict]:
    lesson = db.scalar(
        select(Lesson).where(Lesson.id == lesson_id).options(
            selectinload(Lesson.content_blocks),
            selectinload(Lesson.exercises).selectinload(Exercise.questions),
            selectinload(Lesson.module).selectinload(Module.course).selectinload(Course.modules)
            .selectinload(Module.lessons),
        )
    )
    is_admin = user.role == Role.admin
    if lesson is None or (not is_admin and not (lesson.is_published and lesson.module.is_published
                                                 and lesson.module.course.is_published)):
        raise not_found("Lesson")
    lessons = ordered_lessons(lesson.module.course)
    idx = next((i for i, l in enumerate(lessons) if l.id == lesson.id), None)
    prev = required_previous(lesson.module.course, lessons, idx) if idx is not None else None
    nav_prev = lessons[idx - 1] if idx else None
    nxt = lessons[idx + 1] if idx is not None and idx + 1 < len(lessons) else None
    progress = progress_map(db, user.id, [lesson.id] + ([prev.id] if prev else []))
    access = get_access_state(db, user)
    if access.skips_exams(course_scope(lesson.module.course)):
        prev = None  # the bundle opens lessons in any order
    reason = lesson_lock(user, lesson, prev, progress, access.covers(course_scope(lesson.module.course)),
                         needs_placement(user, lesson.module.course, access),
                         course_level_locked(user, lesson.module.course, access))
    if reason == "subscription_required":
        raise subscription_required()
    if reason:
        raise LOCK_ERRORS[reason]
    p = progress.get(lesson.id)
    variant = exam_variant(db, user, lesson) if is_level_exam(lesson) else None
    return lesson, {"variant": variant, "prev": nav_prev.id if nav_prev else None, "next": nxt.id if nxt else None,
                    "status": p.status if p else ProgressStatus.not_started,
                    "best_score": p.best_score if p else None}
