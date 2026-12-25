"""The V5 update button: admins only, a check before the update, one run at a time, and a failure is shown."""
import sys

import pytest
from sqlalchemy import select

from app.models import AdminAuditLog, User
from app.models.enums import Role
from app.services import content_update
from tests.conftest import auth_headers, register

URL = "/api/v1/admin/content/update"
OK = "print('Names: 1'); print('Correction not matched: text x')"


@pytest.fixture
def admin(client, db):
    h = auth_headers(register(client, email="admin@example.com"))
    assert client.get(URL, headers=h).status_code == client.post(URL, headers=h, json={"apply": True}).status_code == 403
    db.scalar(select(User)).role = Role.admin
    db.commit()
    return h


@pytest.fixture
def run_now(monkeypatch):
    """Runs the work inside the request, with a small script instead of the real update."""
    class Now:
        def __init__(self, target, args, daemon):
            self.start = lambda: target(*args)
    monkeypatch.setattr(content_update.threading, "Thread", Now)
    return lambda code: monkeypatch.setattr(content_update, "_command", lambda apply: [sys.executable, "-c", f"{code}; print('apply={apply}')"])


def test_check_comes_first_and_the_result_is_kept(client, db, admin, run_now):
    run_now(OK)
    assert client.post(URL, headers=admin, json={"apply": True}).json()["error"]["code"] == "check_first"
    r = client.post(URL, headers=admin, json={})
    assert r.status_code == 202 and r.json()["running"] is None
    last = client.get(URL, headers=admin).json()["last"]
    assert (last["mode"], last["ok"], last["skipped"], last["report"][-1]) == ("check", True, 1, "apply=False")
    last = client.post(URL, headers=admin, json={"apply": True}).json()["last"]
    assert (last["mode"], last["ok"], last["report"][-1]) == ("apply", True, "apply=True")
    assert client.post(URL, headers=admin, json={"apply": True}).status_code == 409  # a new check is needed again
    assert set(db.scalars(select(AdminAuditLog.action))) >= {"content.v5_check", "content.v5_update"}


def test_a_failed_check_blocks_the_update(client, admin, run_now):
    run_now("raise ValueError('Passage changed since audit: x')")
    last = client.post(URL, headers=admin, json={}).json()["last"]
    assert last["ok"] is False and last["report"] == ["ValueError: Passage changed since audit: x"]
    assert client.post(URL, headers=admin, json={"apply": True}).status_code == 409


def test_one_run_at_a_time(client, admin, run_now):
    run_now(OK)
    with content_update._running:
        assert client.post(URL, headers=admin, json={}).json()["error"]["code"] == "already_running"


def test_a0_exam_results_can_be_listed(client):
    h = auth_headers(register(client))
    assert client.get("/api/v1/level-exams/results?level=A0", headers=h).json() == []
