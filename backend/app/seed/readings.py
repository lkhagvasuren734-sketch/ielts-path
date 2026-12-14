"""Reading lessons for the general-English track.

Every unit gets one reading lesson ("read-it") placed just before the unit's final check. Texts are our own and sit in
readings_<level>.py as {unit slug: (title, passage, questions)}. The sync is additive: a unit that already has a reading
lesson is left alone, and the final lesson keeps the highest order number (level exams draw from it)."""
import logging

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Course, Lesson
from app.models.enums import ExerciseType as E
from app.models.enums import LessonType as LT
from app.models.enums import Skill as S
from app.seed.builder import _exercise

log = logging.getLogger("seed")


def _all_readings() -> dict[str, dict]:
    out: dict[str, dict] = {}
    from app.seed import readings_a1
    out["general-a1"] = readings_a1.READINGS
    for name, slug in (("readings_a2", "general-a2"), ("readings_b1", "general-b1"), ("readings_b2", "general-b2"),
                       ("readings_c1", "general-c1"), ("readings_c2", "general-c2")):
        try:
            mod = __import__(f"app.seed.{name}", fromlist=["READINGS"])
        except ModuleNotFoundError:
            continue
        out[slug] = mod.READINGS
    return out


def sync_readings(db: Session) -> int:
    added = 0
    for course_slug, readings in _all_readings().items():
        course = db.scalar(select(Course).where(Course.slug == course_slug))
        if course is None:
            continue
        for m in course.modules:
            data = readings.get(m.slug)
            if data is None or any(l.slug == "read-it" for l in m.lessons):
                continue
            title, passage, questions = data
            last = max(m.lessons, key=lambda l: l.order_index)
            tag = m.grammar_topic
            qs = [{**q, "grammar_tag": q.get("grammar_tag") or tag} for q in questions]
            lr = Lesson(slug="read-it", title=f"Reading: {title}", title_mn=f"Унших: {m.title_mn}", lesson_type=LT.reading,
                        skill=S.reading, order_index=last.order_index, estimated_minutes=10, is_published=True)
            lr.exercises.append(_exercise(title, E.reading_comprehension, S.reading, qs,
                                          "Read the text, then answer the questions.", "Бичвэрийг уншаад асуултуудад хариулна уу.",
                                          passage=passage))
            last.order_index += 1
            m.lessons.append(lr)
            db.flush()
            added += 1
    log.info("reading lessons added: %d", added)
    return added
