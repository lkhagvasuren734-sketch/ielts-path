import uuid

from fastapi import APIRouter
from sqlalchemy import func, select

from app.api.deps import DB, CurrentUser
from app.core.errors import AppError
from app.models import Course, Lesson, LessonProgress, Module
from app.models.enums import CEFRLevel, ProgressStatus, Role, Skill, Track
from app.schemas.content import CourseDetail, CourseSummary, LessonDetail
from app.services.access import get_access_state
from app.services.levels import course_level_locked, course_scope
from app.services import curriculum, mn_policy
from app.api.english_only import EnglishOnlyRoute

router = APIRouter(route_class=EnglishOnlyRoute, tags=["courses"])


@router.get("/courses", response_model=list[CourseSummary])
def list_courses(user: CurrentUser, db: DB, track: Track | None = None, level: CEFRLevel | None = None):
    q = select(Course).where(Course.is_published.is_(True))
    if track:
        q = q.where(Course.track == track)
    if level:
        q = q.where(Course.cefr_level == level)
    courses = db.scalars(q.order_by(Course.track, Course.order_index)).all()
    access = get_access_state(db, user)
    ids = [c.id for c in courses]
    counts = dict(db.execute(
        select(Module.course_id, func.count(Lesson.id)).join(Lesson, Lesson.module_id == Module.id)
        .where(Module.course_id.in_(ids), Module.is_published.is_(True), Lesson.is_published.is_(True))
        .group_by(Module.course_id)).all()) if ids else {}
    mods = dict(db.execute(select(Module.course_id, func.count(Module.id)).where(
        Module.course_id.in_(ids), Module.is_published.is_(True)).group_by(Module.course_id)).all()) if ids else {}
    done = dict(db.execute(
        select(Module.course_id, func.count(LessonProgress.id))
        .join(Lesson, Lesson.module_id == Module.id).join(LessonProgress, LessonProgress.lesson_id == Lesson.id)
        .where(LessonProgress.user_id == user.id, LessonProgress.status == ProgressStatus.completed,
               Module.course_id.in_(ids)).group_by(Module.course_id)).all()) if ids else {}
    minutes = dict(db.execute(
        select(Module.course_id, func.sum(Lesson.estimated_minutes)).join(Lesson, Lesson.module_id == Module.id)
        .where(Module.course_id.in_(ids), Module.is_published.is_(True), Lesson.is_published.is_(True))
        .group_by(Module.course_id)).all()) if ids else {}
    out = []
    for c in courses:
        item = CourseSummary.model_validate(c)
        item.level_locked, item.estimated_minutes = course_level_locked(user, c, access), int(minutes.get(c.id) or 0)
        item.subscription_locked = user.role != Role.admin and not access.covers(course_scope(c))
        item.lesson_count, item.module_count, item.completed_lessons = counts.get(c.id, 0), mods.get(c.id, 0), done.get(c.id, 0)
        out.append(item)
    return out


@router.get("/courses/{slug}", response_model=CourseDetail)
def course_detail(slug: str, user: CurrentUser, db: DB):
    course = curriculum.load_course(db, slug)
    tree = curriculum.course_tree(db, user, course)
    return mn_policy.scrub(tree) if mn_policy.hides_mn(course) else tree


@router.get("/lessons/{lesson_id}", response_model=LessonDetail)
def lesson_detail(lesson_id: uuid.UUID, user: CurrentUser, db: DB):
    lesson, nav = curriculum.open_lesson(db, user, lesson_id)
    exercises = []
    from app.services import tts
    with_file = tts.exercise_ids_with_audio(db, [e.id for e in lesson.exercises if e.audio_transcript])
    slow_ok = tts.speed_choice(lesson.module.course)
    for e in lesson.exercises:
        if nav.get("variant") is not None and (e.variant or 1) != nav["variant"]:
            continue  # level exam: show only this student's version
        exercises.append({
            "id": e.id, "title": e.title, "instructions_en": e.instructions_en, "instructions_mn": e.instructions_mn,
            "exercise_type": e.exercise_type, "skill": e.skill, "order_index": e.order_index,
            "audio_url": e.audio_url, "passage": e.passage, "max_plays": e.max_plays,
            "has_audio_transcript": bool(e.audio_transcript), "has_audio_file": e.id in with_file, "speed_choice": slow_ok, "data": e.data, "questions": e.questions,
        })
    out = {
        "id": lesson.id, "slug": lesson.slug, "title": lesson.title, "title_mn": lesson.title_mn,
        "summary": lesson.summary, "summary_mn": lesson.summary_mn, "lesson_type": lesson.lesson_type,
        "skill": lesson.skill, "estimated_minutes": lesson.estimated_minutes, "pass_score": lesson.pass_score,
        "module_id": lesson.module_id, "module_title": lesson.module.title, "module_title_mn": lesson.module.title_mn,
        "course_slug": lesson.module.course.slug, "content_blocks": lesson.content_blocks, "exercises": exercises,
        "status": nav["status"], "best_score": nav["best_score"], "previous_lesson_id": nav["prev"],
        "next_lesson_id": nav["next"],
    }
    if mn_policy.hides_mn(lesson.module.course):
        return mn_policy.scrub(LessonDetail.model_validate(out, from_attributes=True))
    return out


LEVEL_ORDER = ["A0", "A1", "A2", "B1", "B2", "C1", "C2"]


def _student_course_slugs(user) -> list[str]:
    """Current level first, then every earlier level (for revision), then the IELTS course where it applies."""
    p = user.profile
    raw = (p.current_level or p.self_reported_level) if p else None
    level = getattr(raw, "value", raw) or "A1"
    upto = LEVEL_ORDER[: LEVEL_ORDER.index(level) + 1] if level in LEVEL_ORDER else ["A1"]
    slugs = [f"general-{lv.lower()}" for lv in reversed(upto)]
    if level in ("B1", "B2", "C1", "C2") or (p and p.main_objective and str(p.main_objective).startswith("ielts")):
        slugs.append("ielts-academic")
    return slugs


@router.get("/skills/{skill}/lessons")
def lessons_by_skill(skill: Skill, user: CurrentUser, db: DB, all_levels: bool = False) -> dict:
    """All lessons for one skill in the student's current level course (and IELTS course where relevant)."""
    items = []
    slugs = [f"general-{lv.lower()}" for lv in LEVEL_ORDER] + ["ielts-academic"] if all_levels else _student_course_slugs(user)
    for slug in slugs:
        try:
            tree = curriculum.course_tree(db, user, curriculum.load_course(db, slug))
        except AppError:  # course not published yet
            continue
        for m in tree["modules"]:
            for l in m["lessons"]:
                if l["skill"] == skill:
                    item = {**l, "course_slug": tree["slug"], "course_title": tree["title"],
                            "course_title_mn": tree["title_mn"], "track": tree["track"],
                            "module_title": m["title"], "module_title_mn": m["title_mn"]}
                    items.append(mn_policy.scrub(item) if slug in ("general-b2", "general-c1", "general-c2") else item)
    return {"skill": skill, "courses": slugs, "lessons": items}
