from datetime import UTC, datetime, timedelta

from sqlalchemy import select

from app.models import Notification, User
from tests.conftest import auth_headers, register


def test_register_starts_24h_trial(client, db):
    tokens = register(client)
    me = client.get("/api/v1/auth/me", headers=auth_headers(tokens)).json()
    assert me["access"]["state"] == "trial"
    assert me["access"]["has_premium"] is True
    assert 23 * 3600 < me["access"]["trial_seconds_left"] <= 24 * 3600
    assert me["user"]["role"] == "student"
    user = db.scalar(select(User))
    assert user.password_hash.startswith("$argon2")
    assert db.scalar(select(Notification).where(Notification.user_id == user.id)).type == "trial_started"


def test_duplicate_email_case_insensitive(client):
    register(client, email="A@Example.com")
    r = client.post("/api/v1/auth/register", json={"email": "a@example.com", "password": "Passw0rd!x", "full_name": "X"})
    assert r.status_code == 409
    assert r.json()["error"]["code"] == "email_taken"


def test_weak_password_rejected(client):
    r = client.post("/api/v1/auth/register", json={"email": "x@example.com", "password": "password", "full_name": "X"})
    assert r.status_code == 422


def test_login_and_wrong_password(client):
    register(client)
    assert client.post("/api/v1/auth/login", json={"email": "student@example.com", "password": "nope12345"}).status_code == 401
    r = client.post("/api/v1/auth/login", json={"email": "STUDENT@example.com", "password": "Passw0rd!x"})
    assert r.status_code == 200 and r.json()["access_token"]


def test_refresh_rotation_and_reuse_detection(client):
    tokens = register(client)
    r1 = client.post("/api/v1/auth/refresh", json={"refresh_token": tokens["refresh_token"]})
    assert r1.status_code == 200
    new = r1.json()
    # Reusing the old (rotated) token is rejected and revokes the whole family
    assert client.post("/api/v1/auth/refresh", json={"refresh_token": tokens["refresh_token"]}).status_code == 401
    assert client.post("/api/v1/auth/refresh", json={"refresh_token": new["refresh_token"]}).status_code == 401


def test_logout_revokes_refresh(client):
    tokens = register(client)
    assert client.post("/api/v1/auth/logout", json={"refresh_token": tokens["refresh_token"]}).status_code == 200
    assert client.post("/api/v1/auth/refresh", json={"refresh_token": tokens["refresh_token"]}).status_code == 401


def test_protected_route_requires_token(client):
    assert client.get("/api/v1/auth/me").status_code == 401
    assert client.get("/api/v1/auth/me", headers={"Authorization": "Bearer garbage"}).status_code == 401


def test_trial_expiry_preserves_account(client, db):
    tokens = register(client)
    user = db.scalar(select(User))
    user.trial_ends_at = datetime.now(UTC) - timedelta(minutes=1)
    db.commit()
    me = client.get("/api/v1/auth/me", headers=auth_headers(tokens)).json()
    assert me["access"]["state"] == "expired" and me["access"]["has_premium"] is False


def test_google_not_configured(client):
    r = client.post("/api/v1/auth/google", json={"id_token": "x" * 40})
    assert r.status_code == 503 and r.json()["error"]["code"] == "google_not_configured"


def test_rate_limit(client, monkeypatch):
    from app.core import rate_limit
    for _ in range(3):
        assert rate_limit.limiter.hit("t:1", 3, 60)
    assert not rate_limit.limiter.hit("t:1", 3, 60)
