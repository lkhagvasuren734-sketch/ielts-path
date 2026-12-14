import re

import pytest

from app.core.config import get_settings
from tests.conftest import auth_headers, register

API = "/api/v1/auth"


@pytest.fixture
def mailbox(monkeypatch):
    monkeypatch.setenv("SMTP_HOST", "smtp.example.test")
    monkeypatch.setenv("SMTP_FROM", "IELTS PATH <no-reply@example.test>")
    get_settings.cache_clear()
    sent = []
    monkeypatch.setattr("app.services.email_tokens.send_email", lambda to, subj, text: sent.append((to, text)) or True)
    yield sent
    monkeypatch.delenv("SMTP_HOST")
    monkeypatch.delenv("SMTP_FROM")
    get_settings.cache_clear()


def _token(text: str) -> str:
    return re.search(r"token=([\w-]+)", text).group(1)


def test_without_email_config_trial_starts_at_register_and_forgot_is_silent(client, seeded):
    t = register(client)
    me = client.get(f"{API}/me", headers=auth_headers(t)).json()
    assert me["email_enabled"] is False
    assert me["user"]["trial_started_at"] is not None
    r = client.post(f"{API}/forgot-password", json={"email": "student@example.com"})
    assert r.status_code == 202


def test_verification_starts_trial_and_token_is_single_use(client, seeded, mailbox):
    t = register(client)
    me = client.get(f"{API}/me", headers=auth_headers(t)).json()
    assert me["email_enabled"] is True
    assert me["user"]["email_verified"] is False and me["user"]["trial_started_at"] is None
    assert len(mailbox) == 1
    tok = _token(mailbox[0][1])
    assert client.post(f"{API}/verify-email", json={"token": tok}).status_code == 200
    me = client.get(f"{API}/me", headers=auth_headers(t)).json()
    assert me["user"]["email_verified"] is True and me["user"]["trial_started_at"] is not None
    assert client.post(f"{API}/verify-email", json={"token": tok}).status_code == 400
    assert client.post(f"{API}/verify-email", json={"token": "x" * 40}).status_code == 400


def test_resend_voids_the_older_link(client, seeded, mailbox):
    t = register(client)
    client.post(f"{API}/resend-verification", headers=auth_headers(t))
    assert len(mailbox) == 2
    assert client.post(f"{API}/verify-email", json={"token": _token(mailbox[0][1])}).status_code == 400
    assert client.post(f"{API}/verify-email", json={"token": _token(mailbox[1][1])}).status_code == 200


def test_reset_password_flow(client, seeded, mailbox):
    t = register(client)
    mailbox.clear()
    assert client.post(f"{API}/forgot-password", json={"email": "Student@Example.com"}).status_code == 202
    assert len(mailbox) == 1
    tok = _token(mailbox[0][1])
    # weak password rejected, token still usable
    assert client.post(f"{API}/reset-password", json={"token": tok, "password": "onlyletters"}).status_code == 422
    assert client.post(f"{API}/reset-password", json={"token": tok, "password": "NewPassw0rd"}).status_code == 200
    assert client.post(f"{API}/reset-password", json={"token": tok, "password": "Another1234"}).status_code == 400
    # old password and old session are dead, the new password works
    assert client.post(f"{API}/login", json={"email": "student@example.com", "password": "Passw0rd!x"}).status_code == 401
    assert client.post(f"{API}/refresh", json={"refresh_token": t["refresh_token"]}).status_code == 401
    assert client.post(f"{API}/login", json={"email": "student@example.com", "password": "NewPassw0rd"}).status_code == 200


def test_forgot_password_does_not_reveal_accounts(client, seeded, mailbox):
    a = client.post(f"{API}/forgot-password", json={"email": "nobody@example.com"})
    register(client)
    mailbox.clear()
    b = client.post(f"{API}/forgot-password", json={"email": "student@example.com"})
    assert a.status_code == b.status_code == 202 and a.json() == b.json()
    assert len(mailbox) == 1


def test_expired_reset_token_is_rejected(client, seeded, mailbox, db):
    from datetime import timedelta

    from app.models import EmailToken
    from app.services.access import utcnow
    register(client)
    mailbox.clear()
    client.post(f"{API}/forgot-password", json={"email": "student@example.com"})
    for row in db.query(EmailToken).all():
        row.expires_at = utcnow() - timedelta(minutes=1)
    db.commit()
    assert client.post(f"{API}/reset-password", json={"token": _token(mailbox[0][1]), "password": "NewPassw0rd"}).status_code == 400


def test_brevo_api_payload(monkeypatch):
    import json

    from app.services import email as mail
    monkeypatch.setenv("BREVO_API_KEY", "k" * 20)
    monkeypatch.setenv("BREVO_SENDER_EMAIL", "no-reply@example.test")
    get_settings.cache_clear()
    seen = {}

    class R:
        status = 201
        def __enter__(self): return self
        def __exit__(self, *a): return False

    def fake(req, timeout):
        seen["url"], seen["key"], seen["body"] = req.full_url, req.get_header("Api-key"), json.loads(req.data)
        return R()
    monkeypatch.setattr(mail.urllib.request, "urlopen", fake)
    try:
        assert get_settings().email_enabled
        assert mail.send_email("a@b.co", "Hi", "Body") is True
    finally:
        monkeypatch.delenv("BREVO_API_KEY"); monkeypatch.delenv("BREVO_SENDER_EMAIL")
        get_settings.cache_clear()
    assert seen["url"] == "https://api.brevo.com/v3/smtp/email" and seen["key"] == "k" * 20
    assert seen["body"]["to"] == [{"email": "a@b.co"}] and seen["body"]["sender"]["email"] == "no-reply@example.test"
