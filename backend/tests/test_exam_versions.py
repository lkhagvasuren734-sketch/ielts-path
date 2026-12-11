"""Level exams: ten versions picked at random, available at any time, with advice for weak sections."""
from sqlalchemy import select

from app.models import Course, LevelExamResult, User
from app.models.enums import CEFRLevel
from tests.conftest import auth_headers, register

ONB = {"self_reported_level": "B1", "target_band": "6.5", "daily_study_minutes": 30, "main_objective": "general_english"}


def _exam(db, slug):
    c = db.scalar(select(Course).where(Course.slug == slug))
    return next(l for m in c.modules for l in m.lessons if l.slug == "level-exam")


def _student(client, db):
    h = auth_headers(register(client))
    client.post("/api/v1/profile/onboarding", headers=h, json=ONB)
    u = db.scalar(select(User).where(User.email == "student@example.com"))
    u.profile.placement_required, u.profile.current_level = False, CEFRLevel.B1
    db.commit()
    return h, u


def test_every_level_has_ten_versions(client, seeded, db):
    for slug, parts in (("general-a1", 1), ("general-b1", 3), ("general-c2", 3)):
        ex = _exam(db, slug)
        by = {}
        for e in ex.exercises:
            by.setdefault(e.variant, []).append(e)
        assert sorted(by) == list(range(1, 11)) and all(len(v) == parts for v in by.values()), slug


def test_exam_opens_any_time_and_version_is_stable_then_rotates(client, seeded, db):
    h, user = _student(client, db)
    exam = _exam(db, "general-b1")
    first = client.get(f"/api/v1/lessons/{exam.id}", headers=h)
    assert first.status_code == 200  # no need to finish the unit lessons first
    ids = {e["id"] for e in first.json()["exercises"]}
    assert len(first.json()["exercises"]) == 3
    assert {e["id"] for e in client.get(f"/api/v1/lessons/{exam.id}", headers=h).json()["exercises"]} == ids  # reload keeps the version
    seen = []
    for n in range(10):  # after each finished attempt the next version comes up; all ten are used before any repeats
        got = {e["id"] for e in client.get(f"/api/v1/lessons/{exam.id}", headers=h).json()["exercises"]}
        seen.append(frozenset(got))
        db.add(LevelExamResult(user_id=user.id, course_id=exam.module.course_id, lesson_id=exam.id, level="B1", sections={},
                               overall=50, passed=False, weak_topics=[], plan={}))
        db.commit()
    assert len(set(seen)) == 10


def test_failed_attempt_gets_advice_for_weak_sections(client, seeded, db):
    from tests.test_level_exam import ESSAY  # noqa: F401
    h, user = _student(client, db)
    exam = _exam(db, "general-b1")
    ex = client.get(f"/api/v1/lessons/{exam.id}", headers=h).json()["exercises"]
    for e in ex:
        qs = e["questions"]
        if e["skill"] == "writing":
            r = client.post(f"/api/v1/exercises/{e['id']}/submit", headers=h, json={"answers": [{"question_id": qs[0]["id"], "text": "I like it."}]})
        else:
            r = client.post(f"/api/v1/exercises/{e['id']}/submit", headers=h, json={"answers": [{"question_id": q["id"], "key": "zz", "text": "zz"} for q in qs]})
        assert r.status_code == 200, r.text
    res = client.get("/api/v1/level-exams/results", headers=h).json()
    assert res and res[0]["passed"] is False
    detail = client.get(f"/api/v1/level-exams/results/{res[0]['id']}", headers=h).json()
    advice = detail["plan"]["advice"]
    assert {a["section"] for a in advice} >= {"grammar", "listening"} and all(a["tips"] for a in advice)
