"""Adds the extra listening lessons (listen_a2_b1, listen_b2_c2, listen_ielts) to units that already exist.
Seeding is additive and never rewrites seeded units, so this runs after the seed. It is idempotent."""
import logging

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Course, Lesson, Module
from app.models.enums import ExerciseType as E
from app.models.enums import LessonType as LT
from app.models.enums import Skill as S
from app.seed.builder import _exercise

log = logging.getLogger("seed")
COURSE_OF_PREFIX = {"a2": "general-a2", "b1": "general-b1", "b2": "general-b2", "c1": "general-c1", "c2": "general-c2"}


def _sources() -> dict[str, tuple]:
    from app.seed.listen_a2_b1 import LISTEN as A
    from app.seed.listen_b2_c2 import LISTEN as B
    from app.seed.listen_tails import TAIL
    out = {**A, **B}
    return {k: (t, sc + TAIL.get(k, ""), q) for k, (t, sc, q) in out.items()}


def add_listening_lessons(db: Session) -> int:
    added = 0
    for slug, (title, script, qs) in _sources().items():
        m = db.scalars(select(Module).where(Module.slug == slug)).first()
        if m is None:
            continue
        if any(l.slug == "listen-it" for l in m.lessons):
            continue
        tag = m.grammar_topic
        qs = [{**q, "grammar_tag": q.get("grammar_tag") or tag} for q in qs]
        last = max(m.lessons, key=lambda l: l.order_index)
        check = last if last.slug == "unit-check" else None
        pos = check.order_index if check else last.order_index + 1
        if check:
            check.order_index = pos + 1
        ll = Lesson(slug="listen-it", title=f"Listening: {title}", title_mn=f"Сонсох: {m.title_mn or m.title}", lesson_type=LT.listening,
                    skill=S.listening, order_index=pos, estimated_minutes=10, is_published=True)
        ll.exercises.append(_exercise(title, E.listening_comprehension, S.listening, qs,
                                      "Listen to the recording, then answer the questions.", "Бичлэгийг сонсоод асуултуудад хариулна уу.",
                                      audio_transcript=script, max_plays=3))
        m.lessons.append(ll)
        added += 1
    db.flush()
    log.info("seed: added %d listening lessons", added)
    return added


def add_ielts_listening(db: Session) -> int:
    from app.models.enums import ContentBlockType as B
    from app.seed.listen_ielts import LESSONS
    m = db.scalars(select(Module).where(Module.slug == "ielts-listening")).first()
    if m is None:
        return 0
    have = {l.slug for l in m.lessons}
    added = 0
    for slug, title, title_mn, instr, script, qs in LESSONS:
        if slug in have:
            continue
        pos = max((l.order_index for l in m.lessons), default=-1) + 1
        ll = Lesson(slug=slug, title=title, title_mn=title_mn, lesson_type=LT.listening, skill=S.listening,
                    order_index=pos, estimated_minutes=15, is_published=True)
        ll.exercises.append(_exercise(title.split(": ", 1)[-1], E.listening_comprehension, S.listening, qs, instr, None,
                                      audio_transcript=script, max_plays=1))
        m.lessons.append(ll)
        added += 1
    db.flush()
    log.info("seed: added %d IELTS listening lessons", added)
    return added
