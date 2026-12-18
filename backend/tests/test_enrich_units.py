"""Every original General English unit opens with learning objectives and a warm-up built from its own content, and ends with a graded review."""
from sqlalchemy import select

from app.models import Course, Exercise, Lesson, Module, User
from app.models.enums import LessonType, Role
from app.seed.enrich_units import enrich_units
from tests.conftest import auth_headers, register


def test_units_have_objectives_warmup_and_review(seeded, db, client):
    assert enrich_units(db) >= 230
    assert enrich_units(db) == 0  # running again adds nothing
    course = db.scalar(select(Course).where(Course.slug == "general-a2"))
    unit = next(m for m in course.modules if m.title == "Past Simple")
    first = sorted(unit.lessons, key=lambda l: l.order_index)[0]
    blocks = sorted(first.content_blocks, key=lambda b: b.order_index)
    assert [b.heading for b in blocks[:2]] == ["Learning objectives", "Warm-up"]
    assert "I didn't went to school" in blocks[0].body_en and "I visited Kharkhorin last summer." in blocks[1].body_en
    assert len({b.order_index for b in blocks}) == len(blocks)
    review = next(l for l in unit.lessons if l.lesson_type == LessonType.revision)
    fix = next(e for e in review.exercises if e.title == "Find and fix")
    assert len(fix.questions) == 3

    vocab = next(m for c in db.scalars(select(Course).where(Course.slug == "general-c1")) for m in c.modules if m.title.startswith("Vocabulary:"))
    v_first = sorted(vocab.lessons, key=lambda l: l.order_index)[0]
    assert "key words for" in sorted(v_first.content_blocks, key=lambda b: b.order_index)[0].body_en

    h = auth_headers(register(client, email="admin@example.com", name="Admin"))
    db.scalar(select(User).where(User.email == "admin@example.com")).role = Role.admin
    db.commit()
    r = client.get(f"/api/v1/lessons/{review.id}", headers=h)
    assert r.status_code == 200
    qs = [q for e in r.json()["exercises"] if e["title"] == "Find and fix" for q in e["questions"]]
    assert len(qs) == 3 and all("correct_answer" not in q for q in qs)
