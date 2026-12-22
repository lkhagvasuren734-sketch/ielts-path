"""Lesson prices are in dollars, not tugrik."""
import re

from sqlalchemy import select, text

from app.db.session import SessionLocal
from app.models import Question

PRICE = re.compile(r"tugrik|төгрөг", re.I)


def test_seeded_questions_have_no_tugrik(seeded):
    with SessionLocal() as db:
        bad = [q.prompt[:60] for q in db.scalars(select(Question))
               if PRICE.search(q.prompt + str(q.options) + str(q.correct_answer) + (q.explanation_en or ""))
               and "Practical" not in q.prompt]
    assert not bad, bad[:10]


def test_fixer_converts_stored_prices(seeded):
    from app.seed.run import apply_currency_fix
    with SessionLocal() as db:
        q = db.scalars(select(Question).where(Question.options.is_not(None))).first()
        q.prompt = "How much is the hat?"
        q.options = [{"key": "a", "text": "10,000"}, {"key": "b", "text": "5,000"}, {"key": "c", "text": "8,000"}]
        q.correct_answer = {"key": "a"}
        q.explanation_en = "The scarf is ___ thousand tugrik."
        db.execute(text("DELETE FROM app_settings WHERE key = 'currency_fix'"))
        db.commit()
        assert apply_currency_fix(db) >= 2
        db.expire_all()
        q = db.get(Question, q.id)
        assert [o["text"] for o in q.options] == ["$10", "$5", "$8"]
        assert q.explanation_en == "The scarf is ___ dollars."


def test_listening_questions_follow_the_recording():
    from app.seed.listen_apply import _sources
    from app.seed.q_order import recording_order
    src = _sources()
    for slug, (_t, script, qs) in src.items():
        assert sorted(recording_order(script, qs)) == list(range(len(qs)))
    t, script, qs = src["be-and-basic-sentences"]
    prompts = [q["prompt"] for q in qs]
    assert prompts.index("The teacher is kind.") < prompts.index("Where is the library?")
    t, script, qs = src["a2-should"]
    assert recording_order(script, qs) == list(range(len(qs)))  # already in recording order after the reorder


def test_stored_questions_are_reordered(seeded):
    from app.models import Exercise, Module
    from app.seed.listen_apply import add_listening_lessons
    from app.seed.run import fix_question_order
    with SessionLocal() as db:
        add_listening_lessons(db)
        db.commit()
        from app.seed.listen_apply import _sources
        scripts = {sc for _t, sc, _q in _sources().values()}
        ex = next(e for e in db.scalars(select(Exercise)) if e.audio_transcript in scripts and len(e.questions) >= 4)
        want = {q.prompt: q.order_index for q in ex.questions}
        for q in ex.questions:
            q.order_index = 100 - q.order_index
        db.commit()
        fix_question_order(db)
        db.commit()
        db.expire_all()
        assert {q.prompt: q.order_index for q in db.get(Exercise, ex.id).questions} == want


def test_speaking_lessons_are_added_once(seeded):
    from app.models import Lesson
    from app.seed.listen_apply import add_speaking_lessons
    from app.seed.speaking_units import SPEAK
    from app.seed.speaking_units_b1 import SPEAK_B1
    from app.seed.speaking_units_b2 import SPEAK_B2
    from app.seed.speaking_units_c import SPEAK_C
    allp = {**SPEAK, **SPEAK_B1, **SPEAK_B2, **SPEAK_C}
    assert len(allp) == len(SPEAK) + len(SPEAK_B1) + len(SPEAK_B2) + len(SPEAK_C)  # no slug twice
    assert all(len(p) == 3 and all(en and mn for en, mn in p) for _t, _m, p in allp.values())
    with SessionLocal() as db:
        first = add_speaking_lessons(db)
        db.commit()
        assert first > 0
        assert add_speaking_lessons(db) == 0
        n = db.scalar(select(Lesson).where(Lesson.slug == "speaking-practice", Lesson.title.like("Speaking: %")).limit(1))
        assert n is not None
