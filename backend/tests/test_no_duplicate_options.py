"""No multiple-choice question may show the same answer twice."""
from sqlalchemy import select

from app.db.session import SessionLocal
from app.models import Question


def test_no_question_repeats_an_option(seeded):
    bad = []
    with SessionLocal() as db:
        for q in db.scalars(select(Question)):
            texts = [str(o.get("text", "")).strip().lower() for o in (q.options or []) if isinstance(o, dict)]
            if len(texts) != len(set(texts)):
                bad.append((q.prompt[:70], texts))
    assert not bad, bad[:10]


def test_fixer_replaces_a_repeated_wrong_option(seeded):
    from app.seed.run import fix_duplicate_options
    with SessionLocal() as db:
        q = db.scalars(select(Question).where(Question.options.is_not(None))).first()
        q.options = [{"key": "a", "text": "same"}, {"key": "b", "text": "Same"}, {"key": "c", "text": "other"}]
        q.correct_answer = {"key": "a"}
        db.commit()
        assert fix_duplicate_options(db) >= 1
        db.commit()
        texts = [o["text"].lower() for o in db.get(Question, q.id).options]
        assert len(texts) == len(set(texts)) and db.get(Question, q.id).options[0]["text"] == "same"


def test_paris_question_is_repaired_in_the_database(seeded):
    from app.seed.run import rename_names_in_database
    with SessionLocal() as db:
        q = db.scalars(select(Question).where(Question.options.is_not(None))).first()
        q.prompt = "Where is Paris from?"
        q.options = [{"key": "a", "text": "London"}, {"key": "b", "text": "Paris city"}, {"key": "c", "text": "London"}]
        q.correct_answer = {"key": "a"}
        db.commit()
        rename_names_in_database(db)
        db.commit()
        db.expire_all()
        q = db.get(Question, q.id)
        assert q.prompt == "Where is Emma from?" and [o["text"] for o in q.options] == ["London", "Brighton", "Manchester"]
