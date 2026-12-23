from datetime import UTC, datetime

import anthropic
import httpx
import pytest
from sqlalchemy import select

from app.models import AIFeedback, LessonProgress, Notification, User, UserProfile, WritingSubmission
from app.services.ai.provider import AIFailed, AIResult, set_provider_override
from app.services.ai.schemas import SpeakingFeedback, WritingFeedback
from tests.conftest import auth_headers, register

CRIT = "Clear and mostly accurate."
CRIT_MN = "Ойлгомжтой, ихэнхдээ зөв."


def _wfb(band=5.5):
    return WritingFeedback(
        estimated_band=band, cefr_estimate="B1", summary_en="Good start.", summary_mn="Сайн эхлэл.",
        criteria=[{"name": n, "band": band + 0.2, "comment_en": CRIT, "comment_mn": CRIT_MN}
                  for n in ("task_response", "coherence_cohesion", "lexical_resource", "grammatical_range_accuracy")],
        strengths_en=["Clear ideas"], strengths_mn=["Санаа тодорхой"],
        corrections=[{"original": "he like", "corrected": "he likes", "explanation_en": "3rd person -s",
                      "explanation_mn": "3-р бие ганц тоонд -s нэмнэ"}],
        next_steps_en=["Use more linkers"], next_steps_mn=["Холбоос үг ашигла"], improved_version="Improved text.")


def _sfb():
    return SpeakingFeedback(
        estimated_band=6.0, cefr_estimate="B2", summary_en="Fluent.", summary_mn="Чөлөөтэй.",
        criteria=[{"name": n, "band": 6, "comment_en": CRIT, "comment_mn": CRIT_MN}
                  for n in ("fluency_coherence", "lexical_resource", "grammatical_range_accuracy", "pronunciation")],
        strengths_en=["a"], strengths_mn=["б"], corrections=[], useful_phrases=["To be honest,"],
        next_steps_en=["x"], next_steps_mn=["у"])


class FakeProvider:
    name = "anthropic"

    def __init__(self, fail=False):
        self.fail, self.calls = fail, []

    def writing_feedback(self, task):
        self.calls.append(task)
        if self.fail:
            raise AIFailed("provider_error_529")
        return AIResult(data=_wfb(), model="claude-opus-5-5", input_tokens=900, output_tokens=1200)

    def speaking_feedback(self, task):
        self.calls.append(task)
        return AIResult(data=_sfb(), model="claude-opus-5-5", input_tokens=500, output_tokens=800)


@pytest.fixture
def fake_ai():
    p = FakeProvider()
    set_provider_override(p)
    yield p
    set_provider_override(None)


def _onboard(client, level="A1", minutes=60):
    h = auth_headers(register(client))
    client.post("/api/v1/profile/onboarding", headers=h, json={"self_reported_level": level, "target_band": "6.5",
                                                              "daily_study_minutes": minutes, "main_objective": "ielts_academic"})
    return h


def _writing_exercise(client, db, h):
    course = client.get("/api/v1/courses/general-a1", headers=h).json()
    u = db.scalar(select(User))
    for l in course["modules"][0]["lessons"][:2]:
        db.add(LessonProgress(user_id=u.id, lesson_id=l["id"], status="completed"))
    db.commit()
    lesson = client.get(f"/api/v1/lessons/{course['modules'][0]['lessons'][2]['id']}", headers=h).json()
    return lesson["exercises"][0]


TEXT = "My name is Saraa. I am from Darkhan, and I am a student. My father is a driver because he like cars."


def test_ai_writing_feedback_stored_with_disclaimer(client, db, seeded, fake_ai):
    h = _onboard(client)
    ex = _writing_exercise(client, db, h)
    r = client.post(f"/api/v1/exercises/{ex['id']}/submit", headers=h,
                    json={"answers": [{"question_id": q["id"], "text": TEXT} for q in ex["questions"]]}).json()
    assert r["results"][0]["feedback_status"] == "pending" and r["results"][0]["rubric"]["score"] > 0
    assert "ai_jobs" not in r
    # background task has run by now (TestClient runs them after the response)
    assert fake_ai.calls[0].learner_level == "A1" and fake_ai.calls[0].target_band == 6.5
    hist = client.get("/api/v1/writing/submissions", headers=h).json()[0]
    assert hist["feedback_status"] == "ready" and float(hist["estimated_band"]) == 5.5
    fb = hist["feedback"]
    assert fb["provider"] == "ai" and fb["rubric"]["method"] == "automatic_rubric"
    assert "not an official IELTS score" in fb["feedback"]["disclaimer_en"]
    assert all(c["band"] in (5.5, 6.0) for c in fb["feedback"]["criteria"])  # rounded to half bands
    assert db.scalar(select(Notification).where(Notification.type == "feedback_ready"))
    # Can't request again once AI feedback exists
    assert client.post(f"/api/v1/writing/submissions/{hist['id']}/ai-feedback", headers=h).status_code == 409


def test_ai_failure_keeps_rubric_and_can_retry(client, db, seeded, fake_ai):
    fake_ai.fail = True
    h = _onboard(client)
    ex = _writing_exercise(client, db, h)
    client.post(f"/api/v1/exercises/{ex['id']}/submit", headers=h,
                json={"answers": [{"question_id": q["id"], "text": TEXT} for q in ex["questions"]]})
    hist = client.get("/api/v1/writing/submissions", headers=h).json()[0]
    assert hist["feedback_status"] == "failed"
    assert hist["feedback"]["provider"] == "rubric" and hist["feedback"]["ai_error"] == "provider_error_529"
    fake_ai.fail = False
    assert client.post(f"/api/v1/writing/submissions/{hist['id']}/ai-feedback", headers=h).status_code == 202
    hist = client.get("/api/v1/writing/submissions", headers=h).json()[0]
    assert hist["feedback_status"] == "ready" and hist["feedback"]["provider"] == "ai"


def test_ai_daily_quota(client, db, seeded, fake_ai, monkeypatch):
    from app.core.config import get_settings
    monkeypatch.setattr(get_settings(), "ai_daily_limit_per_user", 1)
    h = _onboard(client)
    ex = _writing_exercise(client, db, h)
    for _ in range(2):
        client.post(f"/api/v1/exercises/{ex['id']}/submit", headers=h,
                    json={"answers": [{"question_id": q["id"], "text": TEXT} for q in ex["questions"]]})
    statuses = [s["feedback_status"] for s in client.get("/api/v1/writing/submissions", headers=h).json()]
    assert sorted(statuses) == ["ready", "ready"] and len(fake_ai.calls) == 1  # second one: rubric only
    assert client.get("/api/v1/ai/status", headers=h).json()["remaining"] == 0


def test_ai_disabled_means_rubric_only(client, db, seeded):
    h = _onboard(client)
    assert client.get("/api/v1/ai/status", headers=h).json()["enabled"] is False
    ex = _writing_exercise(client, db, h)
    client.post(f"/api/v1/exercises/{ex['id']}/submit", headers=h,
                json={"answers": [{"question_id": q["id"], "text": TEXT} for q in ex["questions"]]})
    s = client.get("/api/v1/writing/submissions", headers=h).json()[0]
    assert s["feedback_status"] == "ready" and s["feedback"]["provider"] == "rubric"
    assert client.post(f"/api/v1/writing/submissions/{s['id']}/ai-feedback", headers=h).status_code == 503


def test_anthropic_provider_handles_refusal_and_errors(monkeypatch):
    from app.services.ai.anthropic_provider import AnthropicProvider
    from app.services.ai.provider import AIRefused, WritingTask
    p = AnthropicProvider(api_key="test-key", model="claude-opus-5-5", effort="medium", timeout=5)
    task = WritingTask("paragraph", "Describe your family", TEXT, 20, 40, "A1", 6.5)
    seen = {}

    class Resp:
        stop_reason, parsed_output, model, _request_id = "refusal", None, "claude-opus-5-5", "req_1"

    def fake_parse(**kw):
        seen.update(kw)
        return Resp()
    monkeypatch.setattr(p.client.beta.messages, "parse", fake_parse)
    with pytest.raises(AIRefused):
        p.writing_feedback(task)
    assert seen["model"] == "claude-opus-5-5" and seen["fallbacks"] == "default"
    assert seen["thinking"] == {"type": "adaptive"} and seen["output_config"] == {"effort": "medium"}
    assert seen["output_format"] is WritingFeedback and "<learner_text>" in seen["messages"][0]["content"]

    def boom(**kw):
        req = httpx.Request("POST", "https://api.anthropic.com/v1/messages")
        raise anthropic.InternalServerError("overloaded", response=httpx.Response(529, request=req), body=None)
    monkeypatch.setattr(p.client.beta.messages, "parse", boom)
    with pytest.raises(AIFailed, match="provider_error_529"):
        p.writing_feedback(task)


def test_daily_plan_fits_minutes_and_ticks_off(client, db, seeded):
    h = _onboard(client, "A1", minutes=60)
    plan = client.get("/api/v1/plan/today", headers=h).json()
    assert plan["total_minutes"] == 60 and sum(i["minutes"] for i in plan["items"]) == 60
    keys = [i["key"] for i in plan["items"]]
    assert keys[0] == "vocab" and "main_lesson" in keys and len(plan["items"]) >= 5
    # same plan on second request
    assert client.get("/api/v1/plan/today", headers=h).json()["id"] == plan["id"]
    # completing the main lesson ticks the item automatically
    main = next(i for i in plan["items"] if i["key"] == "main_lesson")
    u = db.scalar(select(User))
    db.add(LessonProgress(user_id=u.id, lesson_id=main["lesson_id"], status="completed"))
    db.commit()
    plan = client.get("/api/v1/plan/today", headers=h).json()
    assert next(i for i in plan["items"] if i["key"] == "main_lesson")["completed"]
    # manual practice items
    practice = next(i for i in plan["items"] if not i["auto"])
    plan = client.post(f"/api/v1/plan/today/items/{practice['key']}", headers=h, json={"completed": True}).json()
    assert next(i for i in plan["items"] if i["key"] == practice["key"])["completed"]
    # shorter plan, saved as default; finished lesson stays finished
    short = client.put("/api/v1/plan/today", headers=h, json={"minutes": 20, "save_as_default": True}).json()
    assert short["total_minutes"] == 20 and sum(i["minutes"] for i in short["items"]) == 20 and len(short["items"]) == 2
    db.expire_all()
    assert db.scalar(select(UserProfile)).daily_study_minutes == 20
    assert client.put("/api/v1/plan/today", headers=h, json={"minutes": 5}).status_code == 422


def test_daily_plan_requires_access(client, db, seeded):
    h = _onboard(client)
    u = db.scalar(select(User))
    u.trial_ends_at = datetime(2020, 1, 1, tzinfo=UTC)
    db.commit()
    assert client.get("/api/v1/plan/today", headers=h).status_code == 402
    assert client.get("/api/v1/reports/weekly", headers=h).status_code == 200  # own history stays visible


def test_weekly_report(client, db, seeded):
    h = _onboard(client)
    lid = client.get("/api/v1/dashboard", headers=h).json()["next_lesson"]["id"]
    ex = client.get(f"/api/v1/lessons/{lid}", headers=h).json()["exercises"][0]
    from app.models import Question
    ans = [{"question_id": q["id"], "key": db.get(Question, q["id"]).correct_answer["key"]} for q in ex["questions"]]
    client.post(f"/api/v1/exercises/{ex['id']}/submit", headers=h, json={"answers": ans, "time_spent_seconds": 600})
    rep = client.get("/api/v1/reports/weekly", headers=h).json()
    cur = rep["current"]
    assert len(cur["days"]) == 7 and cur["minutes"] == 10 and cur["active_days"] == 1 and cur["accuracy"] == 100.0
    assert rep["skills"]["grammar"]["end"] is not None and rep["advice"]
    assert any("5 days" in a["en"] for a in rep["advice"])


def test_reminder_job(client, db, seeded):
    from app.jobs.reminders import run
    h = _onboard(client)
    client.patch("/api/v1/profile", headers=h, json={"reminder_time": "00:00"})
    db.expire_all()
    assert run(db)["reminders"] == 1
    assert run(db)["reminders"] == 0  # once per day
    assert db.scalar(select(Notification).where(Notification.type == "daily_reminder")).link == "/dashboard"


def test_ielts_seed_is_additive_and_idempotent(db, seeded):
    from sqlalchemy import func
    from app.models import Course, Lesson, Module
    from app.seed import run as seed_run
    from app.seed.content_ielts import IELTS_MODULES
    from app.seed.content_ielts_extra import EXTRA_LESSONS
    from app.seed.practice_tests import COUNT
    expected = sum(len(m["lessons"]) for m in IELTS_MODULES) + sum(len(v) for v in EXTRA_LESSONS.values()) + 12 * COUNT  # + the full practice tests
    count = lambda: db.scalar(select(func.count()).select_from(Lesson).join(Module).join(Course)
                              .where(Course.slug == "ielts-academic"))
    assert count() == expected
    # Delete one new lesson and re-run: only that one comes back.
    l = db.scalar(select(Lesson).where(Lesson.slug == "task-1-process"))
    db.delete(l)
    db.commit()
    seed_run.seed_ielts(db)
    db.commit()
    assert count() == expected


def test_ielts_writing_is_tagged_as_ielts_task(client, db, seeded, fake_ai):
    from app.models import Lesson
    h = _onboard(client, "B2")
    l = db.scalar(select(Lesson).where(Lesson.slug == "task-2-opinion"))
    u = db.scalar(select(User))
    db.scalar(select(UserProfile)).placement_required = False
    for other in l.module.lessons:  # IELTS modules unlock independently: only this module's earlier lessons
        if other.order_index < l.order_index:
            db.add(LessonProgress(user_id=u.id, lesson_id=other.id, status="completed"))
    db.commit()
    ex = client.get(f"/api/v1/lessons/{l.id}", headers=h).json()["exercises"][0]
    essay = " ".join(["Children who start early often find pronunciation easier, and this matters."] * 30)
    client.post(f"/api/v1/exercises/{ex['id']}/submit", headers=h,
                json={"answers": [{"question_id": q["id"], "text": essay} for q in ex["questions"]]})
    assert fake_ai.calls[-1].task_type == "ielts_task2" and fake_ai.calls[-1].min_words == 250


def test_corrections_must_quote_the_learners_own_words():
    from app.services.ai.anthropic_provider import keep_real_quotes
    fb = _wfb()
    fb.corrections = [
        {"original": "he like", "corrected": "he likes", "explanation_en": "a", "explanation_mn": "а"},
        {"original": "she were happy", "corrected": "she was happy", "explanation_en": "b", "explanation_mn": "б"},
    ]
    fb = WritingFeedback.model_validate(fb.model_dump())
    assert keep_real_quotes(fb, "My brother he like football.") == 1  # the second quote was never written
    assert [c.original for c in fb.corrections] == ["he like"]
    assert fb.corrections[0].kind == "error" and fb.corrections[0].why_mn == "" and fb.corrections[0].practice_en == ""


def test_students_who_have_not_paid_get_a_few_ai_checks_in_total(client, db, seeded, fake_ai, monkeypatch):
    """The free IELTS writing and speaking lessons use AI feedback, so an unpaid account has a fixed total, not a daily one."""
    from datetime import timedelta
    from app.models import User
    from app.seed.run import apply_free_model
    from app.services import ai_feedback
    from app.services.access import utcnow
    monkeypatch.setattr(ai_feedback, "FREE_AI_TOTAL", 1)
    apply_free_model(db)
    h = _onboard(client)
    db.scalar(select(User).where(User.email == "student@example.com")).trial_ends_at = utcnow() - timedelta(days=1)
    db.commit()
    course = client.get("/api/v1/courses/ielts-academic", headers=h).json()
    lesson = next(m for m in course["modules"] if m["slug"] == "ielts-writing")["lessons"][0]
    ex = next(e for e in client.get(f"/api/v1/lessons/{lesson['id']}", headers=h).json()["exercises"]
              if any(q["question_type"] == "open_writing" for q in e["questions"]))
    for _ in range(2):
        r = client.post(f"/api/v1/exercises/{ex['id']}/submit", headers=h,
                        json={"answers": [{"question_id": q["id"], "text": TEXT} for q in ex["questions"]]})
        assert r.status_code == 200 and r.json()["results"][0]["rubric"]["score"] > 0
    assert len(fake_ai.calls) == 1
