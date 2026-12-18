"""A wrong answer gets the five parts: the mistake, the correct answer, a specific explanation, an example and a new practice question."""
from sqlalchemy import select

from app.models import Course, Lesson, Module, User
from app.models.enums import LessonType, Role
from tests.conftest import auth_headers, register


def _admin(client, db):
    h = auth_headers(register(client, email="admin@example.com", name="Admin"))
    db.scalar(select(User).where(User.email == "admin@example.com")).role = Role.admin
    db.commit()
    return h


def test_wrong_answer_feedback_has_five_parts_and_a_checkable_practice_question(client, seeded, db):
    h = _admin(client, db)
    course = db.scalar(select(Course).where(Course.slug == "general-a2"))
    unit = next(m for m in course.modules if m.title == "Past Simple")
    lesson = next(l for l in unit.lessons if l.lesson_type == LessonType.grammar_exercises)
    ex = client.get(f"/api/v1/lessons/{lesson.id}", headers=h).json()["exercises"]
    gap = next(e for e in ex if e["title"] == "Sentence completion")
    r = client.post(f"/api/v1/exercises/{gap['id']}/submit", headers=h,
                    json={"answers": [{"question_id": q["id"], "text": "zzz"} for q in gap["questions"]]})
    assert r.status_code == 200, r.text
    res = r.json()["results"][0]
    fb = res["feedback"]
    assert res["correct_answer"] and "zzz" in fb["mistake_en"]            # 1 the mistake, 2 the correct answer
    assert fb["explanation_en"] and fb["rule_heading"]                      # 3 a specific explanation from the unit
    assert fb["example"]["en"]                                              # 4 an example
    pq = fb["practice"]                                                     # 5 a new practice question
    assert pq and pq["question_id"] not in {q["id"] for q in gap["questions"]}
    chk = client.post(f"/api/v1/questions/{pq['question_id']}/check", headers=h, json={"key": "zz", "text": "zz"})
    assert chk.status_code == 200 and chk.json()["is_correct"] is False and chk.json()["correct_answer"]


def test_correct_answers_and_exams_get_no_feedback_block(client, seeded, db):
    h = _admin(client, db)
    course = db.scalar(select(Course).where(Course.slug == "general-b1"))
    exam = next(l for m in course.modules for l in m.lessons if l.slug == "level-exam")
    parts = client.get(f"/api/v1/lessons/{exam.id}", headers=h).json()["exercises"]
    g = next(e for e in parts if e["skill"] == "grammar")
    r = client.post(f"/api/v1/exercises/{g['id']}/submit", headers=h,
                    json={"answers": [{"question_id": q["id"], "key": "zz", "text": "zz"} for q in g["questions"]]}).json()
    assert all(x.get("feedback") is None for x in r["results"])  # an exam stays independent: no rule, example or practice question
