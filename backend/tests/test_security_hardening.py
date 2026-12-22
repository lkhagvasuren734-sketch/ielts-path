"""Pre-launch security and speed check: each test covers a weak spot that was found and closed."""
import threading
import time
import uuid

from sqlalchemy import event, select

from app.core import rate_limit as rl
from app.core.config import get_settings
from app.db.session import SessionLocal, engine
from app.jobs import reminders
from app.models import IeltsTest, SubscriptionPlan, User
from app.models.enums import Role
from app.services import auth, bank_transfer, billing, ielts_tests, stt
from tests.conftest import auth_headers, register

A = "/api/v1"
EMAIL, PW = "student@example.com", "Passw0rd!x"


def _login(client, password=PW, ip=None):
    return client.post(f"{A}/auth/login", json={"email": EMAIL, "password": password},
                       headers={"X-Forwarded-For": ip} if ip else {})


def test_guessing_one_password_stops_whatever_the_address(client):
    register(client)
    codes = [_login(client, f"wrong{i}", ip=f"9.9.9.{i}").status_code for i in range(auth.LOGIN_FAILURES + 1)]
    assert codes == [401] * auth.LOGIN_FAILURES + [429]
    assert _login(client).status_code == 429  # even the right password has to wait now
    other = client.post(f"{A}/auth/login", json={"email": "someone@example.com", "password": "x"})
    assert other.status_code == 401  # other accounts are not affected


def test_signing_in_correctly_is_never_counted(client):
    register(client)
    assert all(_login(client).status_code == 200 for _ in range(auth.LOGIN_FAILURES + 5))


def test_rate_limiter_memory_stays_bounded(monkeypatch):
    monkeypatch.setattr(rl, "MAX_KEYS", 100)
    lim = rl.SlidingWindowLimiter()
    for i in range(1000):
        assert lim.hit(f"k{i}", 5, 60)
    assert len(lim._hits) <= 100


def test_google_sign_in_locks_out_whoever_registered_the_address_first(client, db):
    stranger = register(client)
    user = auth.login_with_google(db, {"sub": "g-1", "email": EMAIL, "email_verified": True, "name": "Owner"})
    assert user.email_verified and user.password_hash is None
    assert _login(client).status_code == 401
    assert client.get(f"{A}/auth/me", headers=auth_headers(stranger)).status_code == 401


def test_google_sign_in_keeps_the_password_of_a_verified_account(client, db):
    register(client)
    db.scalar(select(User)).email_verified = True
    db.commit()
    auth.login_with_google(db, {"sub": "g-1", "email": EMAIL, "email_verified": True})
    assert _login(client).status_code == 200


def test_becoming_admin_replaces_an_unproven_password(client, db, monkeypatch):
    from app.seed.run import ensure_admin
    old = register(client)
    monkeypatch.setenv("ADMIN_EMAIL", EMAIL)
    monkeypatch.setenv("ADMIN_PASSWORD", "the-real-admin-1")
    ensure_admin(db)
    db.commit()
    assert db.scalar(select(User)).role == Role.admin
    assert _login(client).status_code == 401 and _login(client, "the-real-admin-1").status_code == 200
    assert client.post(f"{A}/auth/refresh", json={"refresh_token": old["refresh_token"]}).status_code == 401


def test_unknown_timezone_is_refused_and_an_old_bad_one_breaks_nothing(client, db):
    h = auth_headers(register(client))
    assert client.patch(f"{A}/profile", json={"timezone": "Mars/Base"}, headers=h).status_code == 422
    assert client.patch(f"{A}/profile", json={"timezone": "Asia/Tokyo"}, headers=h).status_code == 200
    db.scalar(select(User)).profile.timezone = "Mars/Base"  # saved before this check existed
    db.commit()
    assert client.get(f"{A}/dashboard", headers=h).status_code == 200
    assert reminders.run(db)["users_checked"] == 1


def test_transcription_is_limited_and_does_not_stop_other_requests(client, monkeypatch):
    h = auth_headers(register(client))
    monkeypatch.setattr(stt, "enabled", lambda: True)
    threads = []
    monkeypatch.setattr(stt, "transcribe", lambda *a: threads.append(threading.current_thread().name) or "hello")
    send = lambda: client.post(f"{A}/speech/transcribe", files={"file": ("a.webm", b"x", "audio/webm")}, headers=h)  # noqa: E731
    codes = [send().status_code for _ in range(11)]
    assert codes == [200] * 10 + [429]
    assert all("worker" in t.lower() for t in threads)  # a worker thread, not the one that serves everybody


def test_verification_mail_cannot_flood_an_inbox(client, db, monkeypatch):
    from app.services import email_tokens
    monkeypatch.setattr(type(get_settings()), "email_enabled", property(lambda s: True))
    sent = []
    monkeypatch.setattr(email_tokens, "send_email", lambda *a: sent.append(a))
    register(client)
    for i in range(12):
        client.post(f"{A}/auth/forgot-password", json={"email": EMAIL}, headers={"X-Forwarded-For": f"9.9.9.{i}"})
    assert len(sent) == 1 + email_tokens.MAILS_PER_HOUR  # one to verify, then the hourly limit of resets


def _bank_payment(db, user):
    plan = SubscriptionPlan(code="b1", name_en="B1", name_mn="B1", price_mnt=29900, duration_days=30, is_active=True)
    db.add(plan)
    db.commit()
    monkey = {"bank_name": "Khan", "account_number": "1", "account_holder": "x"}
    original, bank_transfer.bank_details = bank_transfer.bank_details, lambda _: monkey
    try:
        return bank_transfer.start(db, user, plan, "idem-1")
    finally:
        bank_transfer.bank_details = original


def test_a_payment_confirmed_during_a_cancel_stays_paid(client, db, monkeypatch):
    register(client)
    user = db.scalar(select(User))
    p = _bank_payment(db, user)
    real = billing.get_user_payment

    def confirmed_meanwhile(db_, user_, pid, refresh):
        loaded = real(db_, user_, pid, refresh)
        with SessionLocal() as other:
            bank_transfer.confirm(other, other.get(User, user.id), pid, 29900, None)
        return loaded

    monkeypatch.setattr(billing, "get_user_payment", confirmed_meanwhile)
    assert billing.cancel_payment(db, user, p.id).status == "paid"


def test_oversized_requests_are_refused(client):
    r = client.post(f"{A}/auth/login", content=b"{}", headers={"content-type": "application/json", "content-length": str(10**9)})
    assert r.status_code == 413


def test_api_reference_is_hidden_in_production(monkeypatch):
    from app.main import create_app
    monkeypatch.setattr(get_settings(), "environment", "staging")
    app = create_app()
    assert app.openapi_url is None and app.docs_url is None and app.redoc_url is None


def test_long_answers_are_compressed_and_recordings_are_not(client, db, monkeypatch):
    from app.services import tts
    h = auth_headers(register(client))
    assert client.get(f"{A}/phrases", headers=h).headers.get("content-encoding") == "gzip"
    monkeypatch.setattr(tts, "get_clip", lambda *_: b"0" * 5000)
    r = client.get(f"{A}/phrases/audio/{'a' * 64}", headers=h)
    assert r.status_code == 200 and "content-encoding" not in r.headers


def _add_test(db, questions):
    t = IeltsTest(slug=f"t-{uuid.uuid4().hex[:6]}", skill="reading", title="T", minutes=20, order_index=0, is_published=True,
                  content={"parts": [{"minutes": 20, "questions": [{"n": i} for i in range(questions)]}]})
    db.add(t)
    db.commit()
    return t


def test_test_list_reads_full_tests_only_when_they_change(client, db):
    register(client)
    user, t = db.scalar(select(User)), _add_test(db, 3)
    assert ielts_tests.list_tests(db, user)[0]["question_count"] == 3
    seen = []
    listen = lambda c, cur, sql, *a: seen.append(sql)  # noqa: E731
    event.listen(engine, "before_cursor_execute", listen)
    try:
        with SessionLocal() as s:
            assert ielts_tests.list_tests(s, user)[0]["part_minutes"] == [20]
    finally:
        event.remove(engine, "before_cursor_execute", listen)
    assert seen and not any("ielts_tests.content" in q for q in seen)
    time.sleep(0.01)
    with SessionLocal() as s:
        s.get(IeltsTest, t.id).content = {"parts": [{"questions": [{"n": 1}]}]}
        s.commit()
        assert ielts_tests.list_tests(s, user)[0]["question_count"] == 1
