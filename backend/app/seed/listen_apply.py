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
    from app.seed.listen_a0 import LISTEN as A0
    from app.seed.listen_a1 import LISTEN as A1
    from app.seed.listen_a2 import LISTEN as A2
    from app.seed.listen_b1 import LISTEN as B1
    from app.seed.listen_b2 import LISTEN as B2
    from app.seed.listen_c1 import LISTEN as C1
    from app.seed.listen_c2 import LISTEN as C2
    from app.seed.listen_a2_b1 import LISTEN as AB
    from app.seed.listen_b2_c2 import LISTEN as B
    from app.seed.listen_tails import TAIL
    out = {**AB, **B}
    out = {k: (t, sc + TAIL.get(k, ""), q) for k, (t, sc, q) in out.items()}
    out.update(C2)
    out.update(C1)
    out.update(B2)
    out.update(B1)
    out.update(A1)
    out.update(A0)
    out.update(A2)
    from app.seed.listen_ext import EXT
    from app.seed.q_order import recording_order
    done = {}
    for k, (t, sc, q) in out.items():
        sc = sc + (EXT.get(k, "") if EXT.get(k, "")[:30] not in sc else "")
        done[k] = (t, sc, [q[i] for i in recording_order(sc, q)])
    return done


def add_listening_lessons(db: Session) -> int:
    """Add a listening lesson to every unit in the list; units that already have one get the new recording and
    questions (unless a student has already answered its questions)."""
    from app.models import Answer, Question
    from app.seed.builder import _add_questions
    added = 0
    for slug, (title, script, qs) in _sources().items():
        m = db.scalars(select(Module).where(Module.slug == slug)).first()
        if m is None:
            continue
        tag = m.grammar_topic
        qs = [{**q, "grammar_tag": q.get("grammar_tag") or tag} for q in qs]
        old = next((l for l in m.lessons if l.skill == S.listening and l.slug in ("listen-it", "listening-practice")), None)
        if old is not None:
            ex = old.exercises[0] if old.exercises else None
            if ex is None or ex.audio_transcript == script:
                continue
            ids = [q.id for q in ex.questions]
            if ids and db.scalar(select(Answer.id).where(Answer.question_id.in_(ids)).limit(1)) is not None:
                log.info("seed: %s listening already answered by students, kept", slug)
                continue
            ex.title, ex.audio_transcript = title, script
            ex.questions.clear()
            db.flush()
            _add_questions(ex, qs)
            old.title = f"Listening: {title}"
            added += 1
            continue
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
    log.info("seed: added or refreshed %d listening lessons", added)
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


def add_speaking_lessons(db: Session) -> int:
    """A "Speaking: ..." lesson (record your answer) for the grammar units that had none, placed before the unit check."""
    from app.seed.speaking_units import SPEAK
    from app.seed.speaking_units_b1 import SPEAK_B1
    from app.seed.speaking_units_b2 import SPEAK_B2
    from app.seed.speaking_units_c import SPEAK_C
    from app.seed.builder import speaking
    added = 0
    for slug, (title, title_mn, prompts) in {**SPEAK, **SPEAK_B1, **SPEAK_B2, **SPEAK_C}.items():
        m = db.scalars(select(Module).where(Module.slug == slug)).first()
        if m is None or any(l.skill == S.speaking for l in m.lessons):
            continue
        last = max(m.lessons, key=lambda l: l.order_index)
        check = last if last.slug == "unit-check" else None
        pos = check.order_index if check else last.order_index + 1
        if check:
            check.order_index = pos + 1
        ll = Lesson(slug="speaking-practice", title=f"Speaking: {title}", title_mn=f"Ярих: {title_mn}", lesson_type=LT.speaking,
                    skill=S.speaking, order_index=pos, estimated_minutes=10, is_published=True)
        ll.exercises.append(_exercise("Speak", E.speaking_task, S.speaking, [speaking(en, mn) for en, mn in prompts],
                                      "Record your answer. Speak for 30–60 seconds.", "Хариултаа бичүүлнэ үү. 30–60 секунд ярина уу."))
        m.lessons.append(ll)
        added += 1
    db.flush()
    log.info("seed: added %d speaking lessons", added)
    return added
