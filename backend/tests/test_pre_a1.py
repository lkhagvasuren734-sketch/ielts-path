"""The Pre-A1 (A0) beginner level: content shape, openness, plan scope and promotion to A1."""
from sqlalchemy import delete, select

from app.models import Course, Exercise, Lesson, LessonProgress, User, Vocabulary
from app.models.enums import ProgressStatus
from app.services.access import PLAN_SCOPES, utcnow
from tests.conftest import auth_headers, register
from tests.test_levels import _correct


def _course(db):
    return db.scalar(select(Course).where(Course.slug == "general-a0"))


def test_pre_a1_has_12_units_each_with_all_skills_and_an_exam(db, seeded):
    c = _course(db)
    mods = sorted(c.modules, key=lambda m: m.order_index)
    units = [m for m in mods if m.slug.startswith("a0-")]
    assert len(units) == 12 and mods[-1].slug == "level-exam" and c.order_index < 0
    for u in units:
        assert [l.slug for l in sorted(u.lessons, key=lambda l: l.order_index)] == [
            "rule", "practice", "use-it", "read-it", "listen-it", "unit-check"]
        skills = {e.skill.value for l in u.lessons for e in l.exercises}
        assert {"grammar", "writing", "speaking", "reading", "listening"} <= skills
    vocab_modules = [m for m in mods if m.slug.startswith("vocab-")]
    assert len(vocab_modules) == 12
    assert db.query(Vocabulary).filter(Vocabulary.cefr_level == "A0").count() == 144


def test_exam_has_ten_versions_and_reading_texts_have_passages(db, seeded):
    exam = next(m for m in _course(db).modules if m.slug == "level-exam").lessons[0]
    assert {e.variant for e in exam.exercises} == set(range(1, 11))
    reading = [e for m in _course(db).modules if m.slug != "level-exam" for l in m.lessons for e in l.exercises if e.skill.value == "reading"]
    assert len(reading) == 12 and all(e.passage and len(e.questions) == 4 for e in reading)


def test_pre_a1_is_open_and_covered_by_the_a1_a2_plans(client, db, seeded):
    assert "A0" in PLAN_SCOPES["a1a2"] and "A0" in PLAN_SCOPES["a1a2_6m"]
    h = auth_headers(register(client))
    client.post("/api/v1/profile/onboarding", headers=h, json={"self_reported_level": "A0", "daily_study_minutes": 30,
                                                              "main_objective": "general_english"})
    me = client.get("/api/v1/auth/me", headers=h).json()
    assert me["profile"]["self_reported_level"] == "A0" and me["profile"]["placement_required"] is False
    c = client.get("/api/v1/courses/general-a0", headers=h).json()
    assert c["level_locked"] is False and 1000 <= c["estimated_minutes"] <= 1800
    listed = [x["slug"] for x in client.get("/api/v1/courses", headers=h).json()]
    assert listed.index("general-a0") < listed.index("general-a1")


def test_passing_the_pre_a1_exam_opens_a1(client, db, seeded):
    h = auth_headers(register(client))
    client.post("/api/v1/profile/onboarding", headers=h, json={"self_reported_level": "A0", "daily_study_minutes": 30,
                                                              "main_objective": "general_english"})
    user = db.scalar(select(User).where(User.email == "student@example.com"))
    exam = None
    for m in _course(db).modules:
        for l in m.lessons:
            if l.slug == "level-exam":
                exam = l
                db.execute(delete(Exercise).where(Exercise.lesson_id == l.id, Exercise.variant > 1))
                continue
            db.add(LessonProgress(user_id=user.id, lesson_id=l.id, status=ProgressStatus.completed, attempts=1,
                                  time_spent_seconds=60, started_at=utcnow(), completed_at=utcnow()))
    db.commit()
    from tests.test_level_exam import _answer_all, _parts
    p = _parts(client, h, exam)
    assert list(p) == ["grammar", "reading", "listening", "writing", "speaking"]
    essay = ("My name is Ali and I am twelve years old. I live in Ulaanbaatar with my mother, my father and my sister. "
             "My father is a driver and my mother is a teacher. I like football and I can play the guitar. "
             "I go to school every day.")
    speech = ("My name is Ali and I live in Ulaanbaatar. I have a mother, a father and a sister, and we live in a flat. In the morning I get up "
              "and I go to school, and after school I play football with my friends. In the evening I do my homework and I watch TV. "
              "I like my day because I can see my friends, and at the weekend I visit my grandmother.")
    r = _answer_all(client, db, h, p, writing=essay, speech=speech)
    assert r["lesson_completed_now"] is True and r["level_up"] == "A1"
    db.expire_all()
    assert db.get(User, user.id).profile.current_level == "A1"
