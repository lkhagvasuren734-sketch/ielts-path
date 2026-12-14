from datetime import UTC, datetime, timedelta

from sqlalchemy import select

from app.models import Course, LessonProgress, User
from app.models.enums import ProgressStatus
from tests.conftest import auth_headers, register

ONBOARD = {"target_band": "6.5", "daily_study_minutes": 60, "main_objective": "ielts_academic"}


def onboard(client, h, level):
    r = client.post("/api/v1/profile/onboarding", headers=h, json={**ONBOARD, "self_reported_level": level})
    assert r.status_code == 200, r.text
    return r.json()


def test_path_a_starts_immediately(client, seeded):
    h = auth_headers(register(client))
    me = onboard(client, h, "A1")
    assert me["profile"]["entry_path"] == "foundation" and me["profile"]["placement_required"] is False
    course = client.get("/api/v1/courses/general-a1", headers=h).json()
    first = course["modules"][0]["lessons"][0]
    assert first["locked"] is False
    second = course["modules"][0]["lessons"][1]
    assert second["locked"] and second["lock_reason"] == "complete_previous"
    lesson = client.get(f"/api/v1/lessons/{first['id']}", headers=h).json()
    assert lesson["content_blocks"] and lesson["exercises"]
    # answer keys never leak to students
    q = lesson["exercises"][0]["questions"][0]
    assert "correct_answer" not in q and "explanation_en" not in q


def test_path_b_requires_placement(client, seeded):
    h = auth_headers(register(client))
    me = onboard(client, h, "B2")
    assert me["profile"]["entry_path"] == "assessment" and me["profile"]["placement_required"] is True
    course = client.get("/api/v1/courses/general-b2", headers=h).json()
    lesson = course["modules"][0]["lessons"][0]
    assert lesson["lock_reason"] == "placement_required"
    r = client.get(f"/api/v1/lessons/{lesson['id']}", headers=h)
    assert r.status_code == 409 and r.json()["error"]["code"] == "placement_required"


def test_path_a_can_change_level(client, seeded):
    h = auth_headers(register(client))
    onboard(client, h, "A1")
    me = client.post("/api/v1/profile/level", headers=h, json={"level": "A2"}).json()
    assert me["profile"]["current_level"] == "A2" and me["profile"]["placement_required"] is False
    me = client.post("/api/v1/profile/level", headers=h, json={"level": "B1"}).json()
    assert me["profile"]["placement_required"] is True


def test_invalid_band_rejected(client):
    h = auth_headers(register(client))
    r = client.post("/api/v1/profile/onboarding", headers=h,
                    json={**ONBOARD, "target_band": "6.3", "self_reported_level": "B1"})
    assert r.status_code == 422


def test_expired_trial_locks_premium_but_keeps_progress(client, db, seeded):
    tokens = register(client)
    h = auth_headers(tokens)
    onboard(client, h, "A1")
    course = client.get("/api/v1/courses/general-a1", headers=h).json()
    lessons = course["modules"][0]["lessons"]
    user = db.scalar(select(User))
    db.add(LessonProgress(user_id=user.id, lesson_id=lessons[0]["id"], status=ProgressStatus.completed, best_score=90))
    user.trial_ends_at = datetime.now(UTC) - timedelta(seconds=1)
    db.commit()
    course = client.get("/api/v1/courses/general-a1", headers=h).json()
    lessons = course["modules"][0]["lessons"]
    assert lessons[0]["locked"] is False  # free taster lesson stays open
    assert lessons[0]["status"] == "completed"  # progress preserved
    assert lessons[1]["lock_reason"] == "subscription_required"
    r = client.get(f"/api/v1/lessons/{lessons[1]['id']}", headers=h)
    assert r.status_code == 402 and r.json()["error"]["code"] == "subscription_required"


def test_course_catalog(client, seeded):
    h = auth_headers(register(client))
    courses = client.get("/api/v1/courses", headers=h).json()
    assert {c["cefr_level"] for c in courses} >= {"A1", "A2", "B1", "B2", "C1", "C2"}
    assert any(c["track"] == "ielts_academic" for c in courses)
    a1 = next(c for c in courses if c["slug"] == "general-a1")
    assert a1["module_count"] == 27 + 12 and a1["lesson_count"] == 11 * 6 + 15 * 4 + 12 * 3 + 1


def test_health(client):
    r = client.get("/api/v1/health")
    assert r.status_code == 200
    assert r.json()["integrations"]["payments"] == "not_configured"


def test_exercise_submission_feedback_and_progression(client, db, seeded):
    from app.models import Question
    h = auth_headers(register(client))
    onboard(client, h, "A1")
    course = client.get("/api/v1/courses/general-a1", headers=h).json()
    first_id = course["modules"][0]["lessons"][0]["id"]
    lesson = client.get(f"/api/v1/lessons/{first_id}", headers=h).json()
    ex = lesson["exercises"][0]
    # one wrong answer first -> feedback with explanation, not completed
    q0 = db.get(Question, ex["questions"][0]["id"])
    wrong_key = next(o["key"] for o in q0.options if o["key"] != q0.correct_answer["key"])
    answers = [{"question_id": q["id"], "key": db.get(Question, q["id"]).correct_answer["key"]} for q in ex["questions"]]
    answers[0]["key"] = wrong_key
    r = client.post(f"/api/v1/exercises/{ex['id']}/submit", headers=h, json={"answers": answers, "time_spent_seconds": 120})
    assert r.status_code == 200, r.text
    body = r.json()
    assert body["results"][0]["is_correct"] is False and body["results"][0]["correct_answer"]
    assert body["lesson_status"] != "completed" and body["needs_extra_practice"] is True
    # all correct -> lesson completed, next lesson unlocked, streak = 1
    answers[0]["key"] = q0.correct_answer["key"]
    body = client.post(f"/api/v1/exercises/{ex['id']}/submit", headers=h, json={"answers": answers}).json()
    assert body["lesson_completed_now"] is True and body["lesson_status"] == "completed"
    course = client.get("/api/v1/courses/general-a1", headers=h).json()
    assert course["modules"][0]["lessons"][1]["locked"] is False


def test_text_answers_are_normalised(client, db, seeded):
    from app.models import Question
    from app.services.grading import grade
    q = db.scalar(select(Question).where(Question.question_type == "error_correction").limit(1))
    accepted = q.correct_answer["accepted"][0]
    assert grade(q, {"text": "  " + accepted.upper().rstrip(".") + "  "}) is True
    assert grade(q, {"text": "nonsense"}) is False


def test_dashboard_summary(client, seeded):
    h = auth_headers(register(client))
    onboard(client, h, "A2")
    d = client.get("/api/v1/dashboard", headers=h).json()
    assert d["current_level"] == "A2" and d["course"]["slug"] == "general-a2"
    assert d["next_lesson"]["order_index"] == 0 and d["total_lessons"] == 6 * 6 + 16 * 4 + 12 * 3 + 1
    assert d["streak"] == 0 and set(d["skill_scores"]) >= {"grammar", "writing", "listening"}
    r = client.get("/api/v1/skills/grammar/lessons", headers=h).json()
    assert r["lessons"] and all(l["skill"] == "grammar" for l in r["lessons"])
