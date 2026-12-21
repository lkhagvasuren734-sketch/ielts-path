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


def test_classmate_questions_follow_the_recording(seeded):
    from app.seed.run import fix_question_order
    with SessionLocal() as db:
        base = db.scalars(select(Question)).first()
        made = []
        for i, p in enumerate(["Where is the library?", "The teacher is kind.", "The teacher's name is Mr ___."]):
            q = Question(exercise_id=base.exercise_id, order_index=900 + i, question_type=base.question_type, prompt=p,
                         correct_answer={"accepted": ["x"]})
            db.add(q)
            made.append(q)
        db.commit()
        assert fix_question_order(db) == 1
        db.commit()
        db.expire_all()
        lib, kind, name = (db.get(Question, q.id).order_index for q in made)
        assert kind < name < lib
