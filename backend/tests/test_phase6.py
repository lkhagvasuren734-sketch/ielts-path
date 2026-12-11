"""Phase 6: admin dashboard, user management, settings, announcements, audit log and content editor."""
import uuid

from sqlalchemy import select

from app.models import AdminAuditLog, Answer, Lesson, Notification, Question, RefreshToken, User
from app.models.enums import Role
from tests.conftest import auth_headers, register

A = "/api/v1/admin"


def _admin(client, db):
    h = auth_headers(register(client, email="admin@example.com", name="Admin"))
    u = db.scalar(select(User).where(User.email == "admin@example.com"))
    u.role = Role.admin
    db.commit()
    return h


def _actions(db):
    db.expire_all()
    return [r.action for r in db.scalars(select(AdminAuditLog).order_by(AdminAuditLog.created_at))]


def test_admin_routes_require_admin(client, seeded):
    h = auth_headers(register(client))
    for path in ("/stats", "/users", "/settings", "/audit", "/content/tree", "/vocabulary"):
        assert client.get(A + path, headers=h).status_code == 403, path
        assert client.get(A + path).status_code == 401, path


def test_stats_and_user_list(client, db, seeded):
    admin = _admin(client, db)
    register(client, email="s1@example.com")
    register(client, email="s2@example.com")
    s = client.get(A + "/stats", headers=admin).json()
    assert s["students"]["total"] == 2 and s["students"]["in_trial"] == 2
    assert s["revenue"]["total_mnt"] == 0 and len(s["daily"]) == 30
    r = client.get(A + "/users", headers=admin, params={"q": "s1@"}).json()
    assert r["total"] == 1 and r["items"][0]["email"] == "s1@example.com"
    assert client.get(A + "/users", headers=admin, params={"state": "admin"}).json()["total"] == 1
    assert client.get(A + "/users", headers=admin, params={"state": "bogus"}).status_code == 422


def test_grant_end_membership_and_block(client, db, seeded):
    admin = _admin(client, db)
    student = register(client, email="s1@example.com")
    uid = db.scalar(select(User.id).where(User.email == "s1@example.com"))

    assert client.post(f"{A}/users/{uid}/membership/grant", headers=admin, json={"days": 0, "note": "x"}).status_code == 422
    d = client.post(f"{A}/users/{uid}/membership/grant", headers=admin, json={"days": 30, "note": "scholarship"}).json()
    assert d["access"]["state"] == "subscribed" and d["subscriptions"][0]["price_paid_mnt"] == 0
    # Complimentary days don't count as revenue.
    assert client.get(A + "/stats", headers=admin).json()["revenue"]["total_mnt"] == 0
    assert db.scalar(select(Notification).where(Notification.user_id == uid, Notification.type == "payment_success"))

    d = client.post(f"{A}/users/{uid}/membership/end", headers=admin, json={"note": "refund requested"}).json()
    assert d["access"]["state"] != "subscribed"

    d = client.post(f"{A}/users/{uid}/active", headers=admin, json={"active": False, "note": "abuse report"}).json()
    assert d["is_active"] is False
    assert client.get("/api/v1/auth/me", headers=auth_headers(student)).status_code == 401
    db.expire_all()
    assert all(t.revoked_at for t in db.scalars(select(RefreshToken).where(RefreshToken.user_id == uid)))
    r = client.post("/api/v1/auth/refresh", json={"refresh_token": student["refresh_token"]})
    assert r.status_code == 401

    me = db.scalar(select(User.id).where(User.email == "admin@example.com"))
    r = client.post(f"{A}/users/{me}/active", headers=admin, json={"active": False, "note": "oops"})
    assert r.status_code == 409 and r.json()["error"]["code"] == "self_block"
    assert _actions(db) == ["membership.grant", "membership.end", "user.block"]


def test_settings_change_price_and_trial(client, db, seeded):
    admin = _admin(client, db)
    s = client.get(A + "/settings", headers=admin).json()
    assert s["price_mnt"] == 70000 and s["trial_hours"] == 24
    assert client.put(A + "/settings", headers=admin, json={"price_mnt": 10}).status_code == 422
    s = client.put(A + "/settings", headers=admin, json={"price_mnt": 65000, "trial_hours": 48}).json()
    assert s["price_mnt"] == 65000 and s["trial_hours"] == 48
    plans = client.put(A + "/plans/b1", headers=admin, json={"price_mnt": 31900}).json()
    assert next(p for p in plans if p["code"] == "b1")["price_mnt"] == 31900
    assert next(p for p in client.get("/api/v1/billing/plans").json() if p["code"] == "b1")["price_mnt"] == 31900
    assert client.put(A + "/plans/monthly", headers=admin, json={"price_mnt": 5000}).status_code == 404
    log = client.get(A + "/audit", headers=admin).json()
    st = next(x for x in log if x["action"] == "settings.update")
    assert st["details"]["before"]["price_mnt"] == 70000 and log[0]["action"] == "plan.price"


def test_announcement_targets_audience(client, db, seeded):
    admin = _admin(client, db)
    register(client, email="s1@example.com")
    register(client, email="s2@example.com")
    uid = db.scalar(select(User.id).where(User.email == "s2@example.com"))
    client.post(f"{A}/users/{uid}/membership/grant", headers=admin, json={"days": 7, "note": "test"})
    body = {"title_en": "New lessons", "title_mn": "Шинэ хичээл", "link": "/learn"}
    assert client.post(A + "/announcements", headers=admin, json={**body, "audience": "members"}).json()["recipients"] == 1
    assert client.post(A + "/announcements", headers=admin, json={**body, "audience": "all"}).json()["recipients"] == 2
    bad = client.post(A + "/announcements", headers=admin, json={**body, "link": "https://evil.example"})
    assert bad.status_code == 422
    assert db.scalar(select(Notification).where(Notification.user_id == uid, Notification.type == "system"))


def test_content_editor_flow(client, db, seeded):
    admin = _admin(client, db)
    tree = client.get(A + "/content/tree", headers=admin).json()
    course = tree[0]
    m = client.post(f"{A}/content/courses/{course['id']}/modules", headers=admin,
                    json={"title": "Phrasal verbs", "title_mn": "Өргөтгөсөн үйл үг"}).json()
    l = client.post(f"{A}/content/modules/{m['id']}/lessons", headers=admin,
                    json={"title": "Get up, look after", "lesson_type": "grammar_explanation", "skill": "grammar"}).json()
    lesson = client.get(f"{A}/content/lessons/{l['id']}", headers=admin).json()
    assert lesson["is_published"] is False and lesson["blocks"] == []

    blocks = [{"block_type": "rule", "heading": "Form", "body_en": "verb + particle", "body_mn": "үйл үг + сул үг"},
              {"block_type": "example", "body_en": "I get up at 7."}]
    lesson = client.put(f"{A}/content/lessons/{l['id']}/blocks", headers=admin, json={"blocks": blocks}).json()
    assert [b["block_type"] for b in lesson["blocks"]] == ["rule", "example"]
    bad = client.put(f"{A}/content/lessons/{l['id']}/blocks", headers=admin,
                     json={"blocks": [{"block_type": "image", "media_url": "javascript:alert(1)"}]})
    assert bad.status_code == 422

    e = client.post(f"{A}/content/lessons/{l['id']}/exercises", headers=admin,
                    json={"title": "Practice", "exercise_type": "multiple_choice", "skill": "grammar"}).json()
    q_url = f"{A}/content/exercises/{e['id']}/questions"
    # Validation: options need distinct keys and a correct key; gap fill needs accepted answers.
    r = client.post(q_url, headers=admin, json={"question_type": "mcq", "prompt": "I ___ up early.",
                                                 "options": [{"key": "a", "text": "get"}], "correct_answer": {"key": "a"}})
    assert r.status_code == 422 and r.json()["error"]["code"] == "invalid_options"
    r = client.post(q_url, headers=admin, json={"question_type": "mcq", "prompt": "I ___ up early.",
                                                 "options": [{"key": "a", "text": "get"}, {"key": "b", "text": "gets"}],
                                                 "correct_answer": {"key": "c"}})
    assert r.json()["error"]["code"] == "invalid_answer"
    r = client.post(q_url, headers=admin, json={"question_type": "gap_fill", "prompt": "She looks ___ her brother.",
                                                 "correct_answer": {"accepted": ["  ", ""]}})
    assert r.status_code == 422
    q1 = client.post(q_url, headers=admin, json={"question_type": "mcq", "prompt": "I ___ up early.",
                                                  "options": [{"key": "a", "text": "get"}, {"key": "b", "text": "gets"}],
                                                  "correct_answer": {"key": "a"}}).json()
    q2 = client.post(q_url, headers=admin, json={"question_type": "gap_fill", "prompt": "She looks ___ her brother.",
                                                  "correct_answer": {"accepted": [" after "]}}).json()
    assert db.get(Question, q2["id"]).correct_answer == {"accepted": ["after"]}

    assert client.patch(f"{A}/content/lessons/{l['id']}", headers=admin, json={"is_published": True}).json()["is_published"]
    assert client.patch(f"{A}/content/questions/{q1['id']}", headers=admin, json={"prompt": "We ___ up early."}).status_code == 204

    # Once a student has answered, deleting is refused (their history stays intact); unpublishing still works.
    uid = db.scalar(select(User.id).where(User.email == "admin@example.com"))
    db.add(Answer(user_id=uid, question_id=q1["id"], lesson_id=l["id"], response={"key": "a"}, is_correct=True, score=1))
    db.commit()
    for url in (f"{A}/content/questions/{q1['id']}", f"{A}/content/exercises/{e['id']}", f"{A}/content/lessons/{l['id']}"):
        r = client.delete(url, headers=admin)
        assert r.status_code == 409 and r.json()["error"]["code"] == "in_use", url
    assert client.delete(f"{A}/content/questions/{q2['id']}", headers=admin).status_code == 204
    assert client.patch(f"{A}/content/lessons/{l['id']}", headers=admin, json={"is_published": False}).status_code == 200

    acts = _actions(db)
    for a in ("module.create", "lesson.create", "lesson.blocks", "exercise.create", "question.create", "question.update",
              "question.delete", "lesson.update"):
        assert a in acts, a


def test_unused_lesson_can_be_deleted(client, db, seeded):
    admin = _admin(client, db)
    module = client.get(A + "/content/tree", headers=admin).json()[0]["modules"][0]
    l = client.post(f"{A}/content/modules/{module['id']}/lessons", headers=admin,
                    json={"title": "Draft", "lesson_type": "reading", "skill": "reading"}).json()
    assert client.delete(f"{A}/content/lessons/{l['id']}", headers=admin).status_code == 204
    db.expire_all()
    assert db.get(Lesson, l["id"]) is None


def test_vocabulary_crud(client, db, seeded):
    admin = _admin(client, db)
    total = client.get(A + "/vocabulary", headers=admin).json()["total"]
    v = client.post(A + "/vocabulary", headers=admin,
                    json={"word": "meticulous", "part_of_speech": "adjective", "definition_en": "very careful",
                          "definition_mn": "нямбай", "cefr_level": "C1", "pronunciation_ipa": "/məˈtɪk.jə.ləs/"}).json()
    assert client.get(A + "/vocabulary", headers=admin, params={"q": "meticul"}).json()["items"][0]["id"] == v["id"]
    v2 = client.patch(f"{A}/vocabulary/{v['id']}", headers=admin, json={"topic": "work"}).json()
    assert v2["topic"] == "work"
    assert client.delete(f"{A}/vocabulary/{v['id']}", headers=admin).status_code == 204
    assert client.get(A + "/vocabulary", headers=admin).json()["total"] == total


def test_bank_actions_are_audited(client, db, seeded):
    admin = _admin(client, db)
    client.put("/api/v1/billing/admin/bank-settings", headers=admin,
               json={"enabled": True, "bank_name": "Khan Bank", "account_number": "5000 1234 5678",
                     "account_holder": "IELTS PATH LLC"})
    h = auth_headers(register(client, email="s1@example.com"))
    p = client.post("/api/v1/billing/checkout", headers={**h, "Idempotency-Key": uuid.uuid4().hex},
                    json={"plan_code": "monthly", "method": "bank_transfer"}).json()
    client.post(f"/api/v1/billing/payments/{p['id']}/sent", headers=h)
    client.post(f"/api/v1/billing/admin/bank-transfers/{p['id']}/confirm", headers=admin, json={"amount_received": 70000})
    assert _actions(db) == ["bank_settings.update", "bank_transfer.confirm"]
