"""Three-part level exams (B1 and up) and the study plan built from the result."""
from sqlalchemy import delete, select

from app.models import Course, Exercise, LessonProgress, LevelExamResult, User
from app.models.enums import ProgressStatus
from app.services.access import utcnow
from tests.conftest import auth_headers, register
from tests.test_levels import _correct

ESSAY = ("Dear Tom, I want to tell you about the State Department Store area in Ulaanbaatar, a place where many people go in their "
         "free time at the weekend. There are shops, cafes and a small cinema, so you can spend the whole day there. Last Saturday I "
         "went there with my cousin because she wanted to buy a winter coat. We looked in many shops, but the coats were very "
         "expensive. After that we had lunch in a Korean cafe and watched a funny film. Although it was crowded, we had a great "
         "time. I think you would enjoy it because you love films and trying new food. Moreover, it is easy to get there by bus "
         "from the city centre. When you visit Mongolia next summer, we can go together. Write back soon and tell me about your "
         "plans. Best wishes, Saraa")
OFF_TOPIC = ("Many people believe that working from home is better than going to an office, and I partly agree with this view. "
             "Firstly, employees save a great deal of time because they do not need to commute. Moreover, many workers find that "
             "they can concentrate better in a quiet room. However, technology cannot completely replace the informal "
             "conversations which happen in an office, and young workers learn a lot from experienced colleagues. In addition, "
             "some employees feel lonely when they work alone for a long time. In conclusion, I believe that a mixture of home "
             "and office work is the best solution, since it combines flexibility with real contact between colleagues.")


def _setup(client, db, level="B1"):
    h = auth_headers(register(client))
    client.post("/api/v1/profile/onboarding", headers=h, json={"self_reported_level": level, "target_band": "6.5",
                                                              "daily_study_minutes": 30, "main_objective": "general_english"})
    user = db.scalar(select(User).where(User.email == "student@example.com"))
    user.profile.placement_required, user.profile.current_level = False, level  # as if placed by the placement test
    course = db.scalar(select(Course).where(Course.slug == f"general-{level.lower()}"))
    exam = None
    for m in course.modules:  # these tests are written for exam version 1 (versions are tested in test_exam_versions.py)
        for l in m.lessons:
            if l.slug == "level-exam":
                db.execute(delete(Exercise).where(Exercise.lesson_id == l.id, Exercise.variant > 1))
    db.flush()
    for m in course.modules:
        for l in m.lessons:
            if l.slug == "level-exam":
                exam = l
                continue
            db.add(LessonProgress(user_id=user.id, lesson_id=l.id, status=ProgressStatus.completed, attempts=1,
                                  time_spent_seconds=60, started_at=utcnow(), completed_at=utcnow()))
    db.commit()
    return h, user, exam


def _submit(client, h, ex, answers):
    r = client.post(f"/api/v1/exercises/{ex['id']}/submit", headers=h, json={"answers": answers})
    assert r.status_code == 200, r.text
    return r.json()


def test_b1_exam_has_grammar_listening_and_writing(client, db, seeded):
    h, user, exam = _setup(client, db)
    lesson = client.get(f"/api/v1/lessons/{exam.id}", headers=h).json()
    skills = [e["skill"] for e in lesson["exercises"]]
    assert skills == ["grammar", "listening", "writing"]
    assert lesson["exercises"][1]["has_audio_transcript"] and lesson["exercises"][1]["max_plays"] == 2
    a1 = db.scalar(select(Course).where(Course.slug == "general-a1"))
    a1_exam = next(l for m in a1.modules for l in m.lessons if l.slug == "level-exam")
    assert [e.skill for e in a1_exam.exercises if e.variant == 1] == ["grammar"]


def test_passing_all_three_parts_moves_up_and_plans_next_level(client, db, seeded):
    h, user, exam = _setup(client, db)
    g, li, w = client.get(f"/api/v1/lessons/{exam.id}", headers=h).json()["exercises"]
    r = _submit(client, h, g, [_correct(db, q) for q in g["questions"]])
    assert r["exam_result_id"] is None and r["lesson_completed_now"] is False  # two parts still to go
    _submit(client, h, li, [_correct(db, q) for q in li["questions"]])
    r = _submit(client, h, w, [{"question_id": w["questions"][0]["id"], "text": ESSAY}])
    assert r["exam_result_id"] and r["lesson_completed_now"] is True and r["level_up"] == "B2"
    res = client.get(f"/api/v1/level-exams/results/{r['exam_result_id']}", headers=h).json()
    assert res["passed"] is True and set(res["sections"]) == {"grammar", "listening", "writing"}
    assert res["sections"]["grammar"]["score"] == 100 and res["sections"]["writing"]["score"] >= 50
    assert res["plan"]["kind"] == "next_level" and res["plan"]["next_level"] == "B2"
    assert res["plan"]["items"] and all(i["completed"] is False for i in res["plan"]["items"])
    assert client.get("/api/v1/courses/general-b2", headers=h).json()["level_locked"] is False


def test_weak_parts_fail_the_exam_and_build_a_retake_plan(client, db, seeded):
    h, user, exam = _setup(client, db)
    g, li, w = client.get(f"/api/v1/lessons/{exam.id}", headers=h).json()["exercises"]
    # Grammar 100%, listening 0%, short writing: the average may be close, but a part under 50% fails the exam.
    _submit(client, h, g, [_correct(db, q) if i > 5 else {"question_id": q["id"], "key": "zz", "text": "zz"}
                           for i, q in enumerate(g["questions"])])
    _submit(client, h, li, [{"question_id": q["id"], "key": "zz", "text": "zz"} for q in li["questions"]])
    r = _submit(client, h, w, [{"question_id": w["questions"][0]["id"], "text": "I like the park. It is nice."}])
    assert r["exam_result_id"] and r["lesson_completed_now"] is False and r["level_up"] is None
    res = client.get(f"/api/v1/level-exams/results/{r['exam_result_id']}", headers=h).json()
    assert res["passed"] is False and res["sections"]["listening"]["score"] == 0
    assert res["weak_topics"] and res["weak_topics"][0]["module_id"]
    plan = res["plan"]
    assert plan["kind"] == "retake" and plan["weeks"] >= 1
    skills = {i["skill"] for i in plan["items"]}
    assert {"grammar", "listening", "writing"} <= skills
    assert plan["items"][-1].get("retake") is True and plan["items"][-1]["lesson_id"] == str(exam.id)
    # The daily plan picks up the first exam-plan lesson, and it ticks off once the student works on it.
    today = client.get("/api/v1/plan/today", headers=h).json()
    item = next(i for i in today["items"] if i.get("lesson_id") == plan["items"][0]["lesson_id"])
    assert item["completed"] is False and item.get("after")
    # The dashboard recommends the revision plan, not an immediate retake.
    dash = client.get("/api/v1/dashboard", headers=h).json()
    assert dash["next_lesson"]["id"] == plan["items"][0]["lesson_id"] and dash["next_lesson"]["reason"] == "exam_plan"
    lesson = client.get(f"/api/v1/lessons/{item['lesson_id']}", headers=h).json()
    ex = lesson["exercises"][0]
    _submit(client, h, ex, [_correct(db, q) for q in ex["questions"]])
    today = client.get("/api/v1/plan/today", headers=h).json()
    assert next(i for i in today["items"] if i["key"] == item["key"])["completed"] is True
    res = client.get(f"/api/v1/level-exams/results/{r['exam_result_id']}", headers=h).json()
    assert res["plan"]["completed_items"] == 1
    # Still B1, and the next level stays locked.
    assert client.get("/api/v1/courses/general-b2", headers=h).json()["level_locked"] is True
    assert len(client.get("/api/v1/level-exams/results?level=B1", headers=h).json()) == 1


def test_a_new_attempt_needs_every_part_again(client, db, seeded):
    h, user, exam = _setup(client, db)
    g, li, w = client.get(f"/api/v1/lessons/{exam.id}", headers=h).json()["exercises"]
    wrong = lambda qs: [{"question_id": q["id"], "key": "zz", "text": "zz"} for q in qs]  # noqa: E731
    _submit(client, h, g, wrong(g["questions"]))
    _submit(client, h, li, wrong(li["questions"]))
    assert _submit(client, h, w, [{"question_id": w["questions"][0]["id"], "text": "Short answer here."}])["exam_result_id"]
    # Re-submitting one part alone does not create a new attempt.
    assert _submit(client, h, g, [_correct(db, q) for q in g["questions"]])["exam_result_id"] is None
    _submit(client, h, li, [_correct(db, q) for q in li["questions"]])
    r = _submit(client, h, w, [{"question_id": w["questions"][0]["id"], "text": ESSAY}])
    assert r["exam_result_id"] and r["level_up"] == "B2"
    assert db.scalar(select(LevelExamResult.id).where(LevelExamResult.user_id == user.id).limit(1))
    assert len(client.get("/api/v1/level-exams/results", headers=h).json()) == 2


def test_off_topic_writing_fails_the_writing_part(client, db, seeded):
    h, user, exam = _setup(client, db)
    g, li, w = client.get(f"/api/v1/lessons/{exam.id}", headers=h).json()["exercises"]
    _submit(client, h, g, [_correct(db, q) for q in g["questions"]])
    _submit(client, h, li, [_correct(db, q) for q in li["questions"]])
    r = _submit(client, h, w, [{"question_id": w["questions"][0]["id"], "text": OFF_TOPIC}])
    res = client.get(f"/api/v1/level-exams/results/{r['exam_result_id']}", headers=h).json()
    # A well-written essay on the wrong topic: grammar and listening are perfect, but the exam is not passed.
    assert res["sections"]["writing"]["score"] < 50 and "off_topic" in res["sections"]["writing"]["flags"]
    assert res["passed"] is False and r["level_up"] is None
