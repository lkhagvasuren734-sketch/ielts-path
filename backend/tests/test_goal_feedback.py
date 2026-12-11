"""Sign-up questions, the level-up plan and the feedback box."""
from sqlalchemy import select

from app.models import User
from app.models.enums import Role
from tests.conftest import auth_headers, register

BASE = {"self_reported_level": "A1", "daily_study_minutes": 60, "main_objective": "general_english", "target_level": "B2",
        "full_name": "Bat Bold", "age": 21, "referral_source": "facebook"}


def test_onboarding_saves_answers_and_builds_general_plan(client, seeded, db):
    h = auth_headers(register(client))
    r = client.post("/api/v1/profile/onboarding", headers=h, json=BASE)
    assert r.status_code == 200
    me = r.json()
    assert me["profile"]["age"] == 21 and me["profile"]["referral_source"] == "facebook" and me["profile"]["target_level"] == "B2"
    assert db.scalar(select(User).where(User.email == "student@example.com")).full_name == "Bat Bold"
    plan = client.get("/api/v1/plan/goal", headers=h).json()
    assert plan["objective"] == "general_english" and [x["level"] for x in plan["levels"]] == ["A1", "A2", "B1", "B2"]
    assert plan["weeks"] > 4 and "B2" in plan["summary_mn"] and plan["ielts"] is None
    bad = client.post("/api/v1/profile/onboarding", headers=h, json={**BASE, "referral_source": "radio"})
    assert bad.status_code == 422


def test_ielts_plan_adds_skill_split(client, seeded):
    h = auth_headers(register(client))
    client.post("/api/v1/profile/onboarding", headers=h, json={**BASE, "self_reported_level": "B1", "main_objective": "ielts_academic",
                                                              "target_band": "7.0", "target_level": None})
    plan = client.get("/api/v1/plan/goal", headers=h).json()
    assert plan["objective"] == "ielts" and plan["target_band"] == 7.0 and plan["ielts"]["minutes"] > 0
    assert sum(plan["ielts"]["split_percent"].values()) == 100


def test_feedback_is_private_and_admin_replies(client, seeded, db):
    h = auth_headers(register(client))
    other = auth_headers(register(client, email="b@example.com"))
    r = client.post("/api/v1/feedback", headers=h, json={"category": "problem", "message": "The audio did not play"})
    assert r.status_code == 201
    assert client.get("/api/v1/feedback", headers=other).json() == []
    assert client.get("/api/v1/admin/feedback", headers=h).status_code == 403
    a = auth_headers(register(client, email="admin@example.com"))
    u = db.scalar(select(User).where(User.email == "admin@example.com"))
    u.role = Role.admin
    db.commit()
    items = client.get("/api/v1/admin/feedback", headers=a).json()
    assert items["open_count"] == 1 and items["items"][0]["user_email"] == "student@example.com"
    fid = items["items"][0]["id"]
    assert client.post(f"/api/v1/admin/feedback/{fid}/reply", headers=a, json={"reply": "Thanks, fixed"}).status_code == 200
    mine = client.get("/api/v1/feedback", headers=h).json()
    assert mine[0]["reply"] == "Thanks, fixed"
