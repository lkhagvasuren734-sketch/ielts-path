"""BORO, the AI study helper. No test calls the real service."""
from decimal import Decimal
from types import SimpleNamespace as NS

import anthropic
import httpx2
import pytest
from pydantic import SecretStr
from sqlalchemy import select

from app.core.config import get_settings
from app.models import AdminAuditLog, BoroMessage, Lesson, User, UserProfile
from app.services import boro
from tests.conftest import auth_headers, register

B, ADM = "/api/v1/boro", "/api/v1/admin/boro"


class FakeClient:
    def __init__(self):
        self.calls, self.error, self.stop, self.text = [], None, "end_turn", "Use **a** before a consonant sound."
        self.messages = self

    def create(self, **kw):
        self.calls.append(kw)
        if self.error:
            raise self.error
        return NS(content=[NS(type="thinking", thinking=""), NS(type="text", text=self.text)] if self.text else [], model=kw["model"],
                  stop_reason=self.stop, _request_id="req_1",
                  usage=NS(input_tokens=1000, output_tokens=500, cache_creation_input_tokens=None, cache_read_input_tokens=0))


@pytest.fixture
def ai(monkeypatch):
    c = FakeClient()
    boro.set_client_override(c)
    monkeypatch.setattr(get_settings(), "anthropic_api_key", SecretStr("test-key"))
    yield c
    boro.set_client_override(None)


def _student(client, email="student@example.com"):
    return auth_headers(register(client, email))  # TRIAL_ENABLED: counts as a member


def _admin(client, db):
    h = auth_headers(register(client, "admin@example.com"))
    db.scalar(select(User).where(User.email == "admin@example.com")).role = "admin"
    db.commit()
    return h


def _on(client, db, **kw):
    h = _admin(client, db)
    assert client.put(ADM, headers=h, json={"mode": "members", **kw}).status_code == 200
    return h


def ask(client, h, q="When do I use a and an?", **kw):
    return client.post(B + "/ask", headers=h, json={"question": q, **kw})


def test_off_by_default_even_with_a_key(client, db, ai):
    h = _student(client)
    assert client.get(B, headers=h).json()["enabled"] is False
    assert ask(client, h).status_code == 404 and ai.calls == []


def test_no_key_means_off(client, db, monkeypatch):
    monkeypatch.setattr(get_settings(), "anthropic_api_key", None)
    _on(client, db)
    h = _student(client)
    assert client.get(B, headers=h).json()["enabled"] is False and ask(client, h).status_code == 404


def test_admin_mode_hides_boro_from_students(client, db, ai):
    a = _admin(client, db)
    client.put(ADM, headers=a, json={"mode": "admin"})
    h = _student(client)
    assert client.get(B, headers=h).json()["enabled"] is False and ask(client, h).status_code == 404
    assert ask(client, a).status_code == 200


def test_answer_history_cost_and_clear(client, db, ai):
    a = _on(client, db)
    h = _student(client)
    r = ask(client, h).json()
    assert r["answer"].startswith("Use") and r["remaining"] == 14
    row = db.scalar(select(BoroMessage))
    assert row.status == "ready" and row.cost_usd == Decimal("0.007")  # 1000 x $2 + 500 x $10 per million
    ask(client, h, "Another example?")
    assert [m["role"] for m in ai.calls[1]["messages"]] == ["user", "assistant", "user"]
    assert len(client.get(B, headers=h).json()["messages"]) == 2
    assert client.delete(B + "/messages", headers=h).status_code == 200
    s = client.get(B, headers=h).json()
    assert s["messages"] == [] and s["remaining"] == 13  # clearing the chat gives no questions back
    o = client.get(ADM, headers=a).json()
    assert o["questions"] == 2 and o["students"] == 1 and o["spent_usd"] == 0.01


def test_no_personal_details_are_sent(client, db, ai):
    _on(client, db)
    ask(client, _student(client))
    sent = str(ai.calls[0])
    assert "student@example.com" not in sent and "Test Student" not in sent


def test_daily_limit(client, db, ai):
    _on(client, db, daily_limit=1)
    h = _student(client)
    assert ask(client, h).status_code == 200
    r = ask(client, h)
    assert r.status_code == 429 and r.json()["error"]["code"] == "boro_daily_limit" and len(ai.calls) == 1


def test_monthly_budget_stops_before_it_is_passed(client, db, ai):
    _on(client, db, monthly_budget_usd=1)
    h = _student(client)
    u = db.scalar(select(User).where(User.email == "student@example.com"))
    db.add(BoroMessage(user_id=u.id, status="ready", model="claude-sonnet-5-6", cost_usd=Decimal("0.99")))
    db.commit()
    r = ask(client, h)
    assert r.status_code == 503 and r.json()["error"]["code"] == "boro_resting" and ai.calls == []


def test_one_question_at_a_time(client, db, ai):
    _on(client, db)
    h = _student(client)
    u = db.scalar(select(User).where(User.email == "student@example.com"))
    db.add(BoroMessage(user_id=u.id, status="pending", model="claude-sonnet-5-6", cost_usd=Decimal("0.03")))
    db.commit()
    assert ask(client, h).status_code == 409 and ai.calls == []


def test_members_only(client, db, ai):
    _on(client, db)
    h = _student(client)
    db.scalar(select(User).where(User.email == "student@example.com")).trial_ends_at = None
    db.commit()
    s = client.get(B, headers=h).json()
    assert s["enabled"] is True and s["member"] is False
    assert ask(client, h).status_code == 402 and ai.calls == []


def test_service_errors(client, db, ai):
    _on(client, db)
    h = _student(client)
    req = httpx2.Request("POST", "https://api.anthropic.com/v1/messages")
    ai.error = anthropic.BadRequestError("credit balance is too low", response=httpx2.Response(400, request=req), body=None)
    assert ask(client, h).status_code == 503
    assert db.scalar(select(BoroMessage)).cost_usd == 0  # not billed
    ai.error = anthropic.APITimeoutError(request=req)
    assert ask(client, h).status_code == 503
    db.expire_all()
    assert max(db.scalars(select(BoroMessage.cost_usd))) > Decimal("0.03")  # may be billed: the highest cost stays booked
    assert client.get(B, headers=h).json()["remaining"] == 15  # failures don't use up the student's questions


def test_refusal_and_empty_answer(client, db, ai):
    _on(client, db)
    h = _student(client)
    ai.stop = "refusal"
    assert ask(client, h).json()["error"]["code"] == "boro_declined"
    ai.stop, ai.text = "max_tokens", ""
    assert ask(client, h).status_code == 503


def test_lesson_context_and_exam_block(client, db, seeded, ai):
    a = _on(client, db)
    lessons = db.scalars(select(Lesson)).all()
    exam = next(l for l in lessons if l.slug == "level-exam")
    lesson = next(l for l in lessons if l.exercises and l.content_blocks and l.module.course.slug == "general-a1")
    assert ask(client, a, lesson_id=str(exam.id)).json()["error"]["code"] == "boro_exam"
    assert ask(client, a, lesson_id=str(lesson.id)).status_code == 200
    system = ai.calls[0]["system"]
    assert lesson.title in system and "Explain in Mongolian" in system
    # a locked lesson cannot be read through BORO
    h = _student(client)
    locked = next(l for l in lessons if l.module.course.slug == "general-c2" and l.slug != "level-exam")
    assert ask(client, h, lesson_id=str(locked.id)).json()["error"]["code"] in ("level_locked", "placement_required") and len(ai.calls) == 1


def test_no_transcript_or_answer_key_in_the_lesson_text(db, seeded):
    for lesson in db.scalars(select(Lesson)).all()[:150]:
        out = boro.lesson_text(lesson)
        for e in lesson.exercises:
            if e.audio_transcript and len(e.audio_transcript) > 60:
                assert e.audio_transcript[:60] not in out


def test_b2_students_get_english_only(client, db, ai):
    _on(client, db)
    h = _student(client)
    u = db.scalar(select(User).where(User.email == "student@example.com"))
    p = db.scalar(select(UserProfile).where(UserProfile.user_id == u.id))
    if p is None:
        p = UserProfile(user_id=u.id)
        db.add(p)
    p.current_level = "B2"
    db.commit()
    ask(client, h, lang="mn")
    assert "Answer in English only" in ai.calls[0]["system"] and "Student's level: B2" in ai.calls[0]["system"]


def test_admin_settings_are_guarded_and_logged(client, db, ai):
    a = _on(client, db)
    h = _student(client)
    assert client.get(ADM, headers=h).status_code == 403 and client.put(ADM, headers=h, json={"mode": "off"}).status_code == 403
    assert client.put(ADM, headers=a, json={"model": "claude-opus-5-6"}).status_code == 422
    assert client.put(ADM, headers=a, json={"model": "claude-haiku-5-5"}).json()["mode"] == "members"
    assert "boro.update" in db.scalars(select(AdminAuditLog.action)).all()
    ask(client, h)
    assert ai.calls[0]["model"] == "claude-haiku-5-5"


def test_highest_cost_is_above_the_real_cost():
    req = {"system": boro.SYSTEM, "messages": [{"role": "user", "content": "я" * 1000}]}
    usage = NS(input_tokens=0, cache_creation_input_tokens=3000, cache_read_input_tokens=0, output_tokens=boro.MAX_TOKENS)
    for m in boro.PRICES:
        assert boro.highest_cost(m, req) > boro.real_cost(m, usage)
