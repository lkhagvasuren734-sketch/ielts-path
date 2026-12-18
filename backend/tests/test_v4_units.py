"""V4 units (speaking labs, Form B transfer checks, B2-C2 workshops) are added once, in the right place, and can be studied."""
from sqlalchemy import select

from app.models import Course, Lesson, Module, User
from app.models.enums import Role
from app.seed.v4_units import import_v4_units
from tests.conftest import auth_headers, register


def test_v4_units_are_added_once_before_and_after_the_level_exam(seeded, db, client):
    added = import_v4_units(db)
    assert added == 23
    assert import_v4_units(db) == 0
    course = db.scalar(select(Course).where(Course.slug == "general-b2"))
    titles = [m.title for m in sorted(course.modules, key=lambda m: m.order_index)]
    exam = next(i for i, t in enumerate(titles) if "level-up exam" in t)
    assert titles[exam - 1] == "Evaluating everyday claims" and titles[-1] == "Independent transfer check — Form B"
    assert "The hidden cost of convenience" in titles[:exam] and "Speaking and pronunciation lab" in titles[:exam]
    assert [m.order_index for m in course.modules] and len({m.order_index for m in course.modules}) == len(course.modules)

    # an admin can open and answer one of the new lessons
    h = auth_headers(register(client, email="admin@example.com", name="Admin"))
    db.scalar(select(User).where(User.email == "admin@example.com")).role = Role.admin
    db.commit()
    lesson = db.scalar(select(Lesson).join(Module).where(Module.course_id == course.id, Lesson.title == "Reading: The hidden cost of convenience"))
    r = client.get(f"/api/v1/lessons/{lesson.id}", headers=h)
    assert r.status_code == 200
    ex = r.json()["exercises"][0]
    assert ex["passage"] and len(ex["questions"]) == 4
    assert all("correct_answer" not in q for q in ex["questions"])

    # the Form B check (multiple choice + gap fill) is graded
    form_b = db.scalar(select(Lesson).join(Module).where(Module.course_id == course.id, Lesson.title == "Independent use"))
    ex = client.get(f"/api/v1/lessons/{form_b.id}", headers=h).json()["exercises"][0]
    answers = [{"question_id": q["id"], "key": "a"} if q["options"] else {"question_id": q["id"], "text": "x"} for q in ex["questions"]]
    res = client.post(f"/api/v1/exercises/{ex['id']}/submit", headers=h, json={"answers": answers, "time_spent_seconds": 60})
    assert res.status_code == 200 and res.json()["total_objective"] == 4
