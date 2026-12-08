from datetime import timedelta

from sqlalchemy import select

from app.models import Question, StudentVocabulary
from tests.conftest import auth_headers, register


def _onboard(client, level="A1"):
    h = auth_headers(register(client))
    client.post("/api/v1/profile/onboarding", headers=h, json={"self_reported_level": level, "target_band": "6.5",
                                                              "daily_study_minutes": 60, "main_objective": "ielts_academic"})
    return h


def _first_exercise(client, h):
    lid = client.get("/api/v1/dashboard", headers=h).json()["next_lesson"]["id"]
    return client.get(f"/api/v1/lessons/{lid}", headers=h).json()["exercises"][0]


def test_wrong_answers_update_skill_and_feed_mistake_review(client, db, seeded):
    h = _onboard(client)
    ex = _first_exercise(client, h)
    wrong = []
    for q in ex["questions"]:
        dq = db.get(Question, q["id"])
        wrong.append({"question_id": q["id"], "key": next(o["key"] for o in dq.options if o["key"] != dq.correct_answer["key"])})
    client.post(f"/api/v1/exercises/{ex['id']}/submit", headers=h, json={"answers": wrong})
    d = client.get("/api/v1/dashboard", headers=h).json()
    assert d["skill_scores"]["grammar"] == 0 and d["weakest_skill"] == "grammar"
    assert d["next_lesson"]["reason"] == "extra_practice"
    m = client.get("/api/v1/review/mistakes", headers=h).json()
    assert len(m["items"]) == len(ex["questions"])
    item = m["items"][0]
    dq = db.get(Question, item["question_id"])
    r = client.post(f"/api/v1/review/mistakes/{item['answer_id']}", headers=h, json={"key": dq.correct_answer["key"]}).json()
    assert r["is_correct"] is True
    assert len(client.get("/api/v1/review/mistakes", headers=h).json()["items"]) == len(ex["questions"]) - 1


def test_vocabulary_spaced_repetition(client, db, seeded):
    h = _onboard(client, "A1")
    today = client.get("/api/v1/vocabulary/today", headers=h).json()
    assert today["new"] and not today["due"]
    w = today["new"][0]["id"]
    c = client.post(f"/api/v1/vocabulary/{w}/review", headers=h, json={"quality": 4}).json()
    assert c["status"] == "review" and c["repetitions"] == 1
    c = client.post(f"/api/v1/vocabulary/{w}/review", headers=h, json={"quality": 1}).json()
    assert c["status"] == "learning" and c["repetitions"] == 0
    sv = db.scalar(select(StudentVocabulary))
    sv.due_at = sv.due_at - timedelta(hours=1)
    db.commit()
    assert any(x["id"] == w for x in client.get("/api/v1/vocabulary/today", headers=h).json()["due"])
    assert client.post(f"/api/v1/vocabulary/{w}/review", headers=h, json={"quality": 9}).status_code == 422


def test_lesson_writing_gets_rubric_feedback(client, db, seeded):
    h = _onboard(client, "A1")
    course = client.get("/api/v1/courses/general-a1", headers=h).json()
    writing_lesson = course["modules"][0]["lessons"][2]
    # unlock by marking previous lessons complete directly
    from app.models import LessonProgress, User
    u = db.scalar(select(User))
    for l in course["modules"][0]["lessons"][:2]:
        db.add(LessonProgress(user_id=u.id, lesson_id=l["id"], status="completed"))
    db.commit()
    lesson = client.get(f"/api/v1/lessons/{writing_lesson['id']}", headers=h).json()
    ex = lesson["exercises"][0]
    text = "My name is Saraa. I am from Darkhan, and I am a student. My father is a driver because he likes cars. My mother is a nurse."
    r = client.post(f"/api/v1/exercises/{ex['id']}/submit", headers=h,
                    json={"answers": [{"question_id": q["id"], "text": text} for q in ex["questions"]]}).json()
    assert r["results"][0]["rubric"]["score"] > 0 and r["lesson_status"] == "completed"
    hist = client.get("/api/v1/writing/submissions", headers=h).json()
    assert hist[0]["feedback"]["provider"] == "rubric"


def test_vocabulary_requires_access(client, db, seeded):
    from datetime import UTC, datetime
    from app.models import User
    h = _onboard(client)
    u = db.scalar(select(User))
    u.trial_ends_at = datetime.now(UTC) - timedelta(seconds=1)
    db.commit()
    assert client.get("/api/v1/vocabulary/today", headers=h).status_code == 402
