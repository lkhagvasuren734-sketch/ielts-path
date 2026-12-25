"""Adaptive learning engine.

Inputs it uses (as the spec requires): placement results, current level, lesson performance, repeated mistakes,
vocabulary retention, exercise completion and learning consistency.

- After every graded lesson exercise, the skill estimate moves towards the new result (exponential moving average).
- The next lesson is chosen from unlocked, unfinished lessons, ranked by the student's skill focus weights, with
  extra-practice lessons (failed earlier) first.
- Reassessment is recommended every 30 days or after 12 completed lessons.
"""
from datetime import timedelta
from decimal import Decimal

from sqlalchemy import func, select
from sqlalchemy.dialects.postgresql import distinct_on
from sqlalchemy.orm import Session

from app.core.errors import AppError
from app.models import (
    Answer, LearningActivity, Lesson, LessonProgress, Module, Question, StudentSkillScore, StudentVocabulary, User,
)
from app.models.enums import ProgressStatus, VocabStatus
from app.services import adaptive, curriculum, level_exam
from app.services.access import utcnow
from app.services.skills import latest_skill_scores

ALPHA = 0.25  # weight of the newest result
REASSESS_DAYS = 30
REASSESS_LESSONS = 12
MISTAKE_DAYS = 30
TAG_MN = {"vocabulary": "Үгсийн сан"}  # tags that belong to no single unit


def on_exercise_graded(db: Session, user: User, lesson: Lesson, exercise, results: list[dict]) -> None:
    objective = [r for r in results if r["is_correct"] is not None]
    if not objective:
        return
    pct = 100 * sum(1 for r in objective if r["is_correct"]) / len(objective)
    skill = exercise.skill.value
    current = latest_skill_scores(db, user.id).get(skill)
    new = pct if current is None else (1 - ALPHA) * current + ALPHA * pct
    db.add(StudentSkillScore(user_id=user.id, skill=exercise.skill, score=Decimal(str(round(new, 2))),
                             source="lesson", source_id=lesson.id))


def vocabulary_score(db: Session, user_id) -> float | None:
    rows = dict(db.execute(select(StudentVocabulary.status, func.count()).where(StudentVocabulary.user_id == user_id)
                           .group_by(StudentVocabulary.status)).all())
    total = sum(rows.values())
    if not total:
        return None
    retained = rows.get(VocabStatus.mastered, 0) + 0.6 * rows.get(VocabStatus.review, 0) + 0.25 * rows.get(VocabStatus.learning, 0)
    return round(100 * retained / total, 1)


def consistency(db: Session, user: User, days: int = 14) -> float:
    since = utcnow().date() - timedelta(days=days)
    active = db.scalar(select(func.count()).select_from(LearningActivity).where(
        LearningActivity.user_id == user.id, LearningActivity.activity_date > since)) or 0
    return round(active / days, 2)


def repeated_mistakes(db: Session, user_id, limit: int = 5) -> list[dict]:
    """Grammar points the student got wrong at least twice in the last 30 days, with the unit that teaches each one."""
    since = utcnow() - timedelta(days=MISTAKE_DAYS)
    rows = db.execute(
        select(Answer.grammar_tag, func.count()).where(Answer.user_id == user_id, Answer.is_correct.is_(False),
                                                       Answer.grammar_tag.is_not(None), Answer.reviewed.is_(False), Answer.created_at >= since)
        .group_by(Answer.grammar_tag).having(func.count() >= 2).order_by(func.count().desc()).limit(limit)).all()
    units = _units_for(db, user_id, [t for t, _ in rows], since)
    return [{"tag": t, "count": c, **units.get(t, {"title": t.replace("_", " ").capitalize(), "title_mn": TAG_MN.get(t), "lesson_id": None})}
            for t, c in rows]


def _units_for(db: Session, user_id, tags: list[str], since) -> dict[str, dict]:
    """tag -> title and first lesson of the unit that teaches it, in the course where the student last got it wrong."""
    if not tags:
        return {}
    course_of = dict(db.execute(
        select(Answer.grammar_tag, Module.course_id).join(Lesson, Lesson.id == Answer.lesson_id).join(Module, Module.id == Lesson.module_id)
        .where(Answer.user_id == user_id, Answer.is_correct.is_(False), Answer.grammar_tag.in_(tags), Answer.created_at >= since)
        .ext(distinct_on(Answer.grammar_tag)).order_by(Answer.grammar_tag, Answer.created_at.desc())).all())
    out = {}
    for tag, course_id, title, title_mn, lesson_id in db.execute(
            select(Module.grammar_topic, Module.course_id, Module.title, Module.title_mn, Lesson.id).join(Lesson, Lesson.module_id == Module.id)
            .where(Module.grammar_topic.in_(tags), Module.course_id.in_(set(course_of.values())), Module.is_published.is_(True), Lesson.is_published.is_(True))
            .order_by(Module.order_index, Lesson.order_index)):
        if course_of.get(tag) == course_id and tag not in out:
            out[tag] = {"title": title, "title_mn": title_mn, "lesson_id": str(lesson_id)}
    return out


def skill_profile(db: Session, user: User) -> dict[str, float | None]:
    scores = latest_skill_scores(db, user.id)
    v = vocabulary_score(db, user.id)
    if v is not None:
        scores["vocabulary"] = v
    return scores


def course_slugs(user: User) -> list[str]:
    p = user.profile
    level = (p.current_level or p.self_reported_level) if p else None
    slugs = [f"general-{(level or 'A1').lower()}"]
    if level in ("B1", "B2", "C1", "C2"):
        slugs.append("ielts-academic")
    return slugs


def candidate_lessons(db: Session, user: User, known: dict | None = None) -> list[dict]:
    out = []
    for slug in course_slugs(user):
        try:
            tree = known if known and known["slug"] == slug else curriculum.course_tree(db, user, curriculum.load_course(db, slug))
        except AppError:
            continue
        for m in tree["modules"]:
            for l in m["lessons"]:
                out.append({**l, "course_slug": slug, "track": tree["track"], "module_title": m["title"],
                            "module_title_mn": m["title_mn"]})
    return out


def recommend(db: Session, user: User, limit: int = 3, known: dict | None = None) -> list[dict]:
    """Rank unlocked, unfinished lessons: extra practice first, then by skill need, then curriculum order.
    `known` is a course tree the caller has already built, so it isn't built twice."""
    scores = skill_profile(db, user)
    weights = adaptive.focus_weights(scores)
    extra = set(db.scalars(select(LessonProgress.lesson_id).where(
        LessonProgress.user_id == user.id, LessonProgress.needs_extra_practice.is_(True))))
    # After a failed level exam, its revision plan comes first and the retake waits until the plan is done.
    plan = level_exam.next_plan_item(db, user)
    plan_id = plan_hold = None
    if plan:
        plan_id = plan[1]["lesson_id"]
        if not plan[0].passed and not plan[1].get("retake"):
            plan_hold = plan[0].lesson_id
    ranked = []
    for i, l in enumerate(candidate_lessons(db, user, known)):
        if plan_id and str(l["id"]) == plan_id and not l["locked"]:
            ranked.append(((-1, 0, i), {**l, "reason": "exam_plan"}))
            continue
        if l["locked"] or not l["in_order"] or l["status"] == ProgressStatus.completed:
            continue
        if plan_hold and l["id"] == plan_hold:
            ranked.append(((2, 0, i), {**l, "reason": "extra_practice"}))
            continue
        skill = l["skill"].value if hasattr(l["skill"], "value") else l["skill"]
        # General English foundations come before IELTS for students below B2.
        g = scores.get("grammar")
        track_penalty = 0.15 if l["track"] == "ielts_academic" and (g is None or g < 60) else 0
        rank = (0 if l["id"] in extra else 1, -(weights.get(skill, 0.1)) + track_penalty, i)
        reason = "extra_practice" if l["id"] in extra else "weak_skill" if weights.get(skill, 0) >= max(weights.values()) - 0.02 else "next_in_course"
        ranked.append((rank, {**l, "reason": reason}))
    ranked.sort(key=lambda x: x[0])
    return [r for _, r in ranked[:limit]]


def reassessment_due(db: Session, user: User) -> bool:
    p = user.profile
    if not p or not p.placement_completed_at:
        return False
    if utcnow() - p.placement_completed_at > timedelta(days=REASSESS_DAYS):
        return True
    done = db.scalar(select(func.count()).select_from(LessonProgress).where(
        LessonProgress.user_id == user.id, LessonProgress.status == ProgressStatus.completed,
        LessonProgress.completed_at > p.placement_completed_at)) or 0
    return done >= REASSESS_LESSONS


def mistakes_for_review(db: Session, user_id, limit: int = 10) -> list[tuple[Answer, Question]]:
    """Latest unreviewed wrong answer per question (objective questions only)."""
    sub = (select(Answer.id, func.row_number().over(partition_by=Answer.question_id, order_by=Answer.created_at.desc()).label("rn"))
           .where(Answer.user_id == user_id).subquery())
    latest_ids = select(sub.c.id).where(sub.c.rn == 1)
    rows = db.execute(select(Answer, Question).join(Question, Question.id == Answer.question_id)
                      .where(Answer.id.in_(latest_ids), Answer.is_correct.is_(False), Answer.reviewed.is_(False))
                      .order_by(Answer.created_at.desc()).limit(limit)).all()
    return [(a, q) for a, q in rows]
