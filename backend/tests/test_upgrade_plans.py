"""Level upgrade inside a running plan (pay the price difference, keep the days left) and the 6-month plans."""
import uuid
from datetime import timedelta

from sqlalchemy import select

from app.models import Subscription, SubscriptionPlan, User
from app.models.enums import SubscriptionStatus
from app.services.access import get_access_state, utcnow
from tests.conftest import auth_headers, register
from tests.test_phase5 import _admin, _setup_bank

BILL = "/api/v1/billing"


def _checkout(client, h, code, upgrade=False):
    return client.post(f"{BILL}/checkout", headers={**h, "Idempotency-Key": uuid.uuid4().hex},
                       json={"plan_code": code, "method": "bank_transfer", "upgrade": upgrade})


def _grant(db, user, code, days_left, paid=29900):
    plan = db.scalar(select(SubscriptionPlan).where(SubscriptionPlan.code == code))
    now = utcnow()
    sub = Subscription(user_id=user.id, plan_id=plan.id, status=SubscriptionStatus.active, starts_at=now - timedelta(days=max(1, 30 - days_left)),
                       expires_at=now + timedelta(days=days_left), price_paid_mnt=paid)
    user.trial_ends_at = now - timedelta(days=1)
    db.add(sub)
    db.commit()
    return sub


def test_six_month_plans_show_list_price_and_discount(client, seeded):
    plans = {p["code"]: p for p in client.get(f"{BILL}/plans").json()}
    a, b = plans["a1a2_6m"], plans["b2c2_6m"]
    assert a["scopes"] == ["A0", "A1", "A2"] and a["price_mnt"] == 91200 and a["list_price_mnt"] == 114000 and a["discount_percent"] == 20 and a["duration_days"] == 180
    assert b["price_mnt"] == 191520 and b["list_price_mnt"] == 239400 and b["scopes"] == ["B1", "B2", "C1", "C2"] and b["name_en"] == "B1-C2 · 6 months"
    assert plans["b1"]["months"] == 1 and plans["b1"]["list_price_mnt"] is None


def test_retired_six_month_plan_is_not_sold_but_buyers_keep_b1(client, seeded, db):
    from app.seed.run import seed_plans_and_settings
    db.add(SubscriptionPlan(code="a1b1_6m", name_en="Pre-A1 to B1 · 6 months", name_mn="Pre-A1-B1 · 6 сар", price_mnt=143520,
                            duration_days=180, is_active=True))
    db.commit()
    seed_plans_and_settings(db)  # what the next deploy runs
    db.commit()
    assert "a1b1_6m" not in {p["code"] for p in client.get(f"{BILL}/plans").json()}
    admin = _admin(client, db)
    _setup_bank(client, admin)
    assert "a1b1_6m" not in {p["code"] for p in client.get("/api/v1/admin/plans", headers=admin).json()}
    h = auth_headers(register(client))
    assert _checkout(client, h, "a1b1_6m").status_code == 404
    assert _checkout(client, h, "a1a2_6m").json()["amount_mnt"] == 91200
    user = db.scalar(select(User).where(User.email == "student@example.com"))
    _grant(db, user, "a1b1_6m", 170, paid=143520)
    assert get_access_state(db, user).covers("B1")


def test_six_month_plan_does_not_open_levels_early(client, seeded, db):
    h = auth_headers(register(client))
    user = db.scalar(select(User).where(User.email == "student@example.com"))
    _grant(db, user, "b2c2_6m", 170, paid=191520)
    a = get_access_state(db, user)
    assert a.covers("B1") and a.covers("B2") and not a.covers("IELTS")
    # Paid for B1, but the student is still level A1: B1 stays locked until the A2 exam is passed.
    assert client.get("/api/v1/courses/general-b1", headers=h).json()["level_locked"] is True


def test_upgrade_b1_to_c1_pays_difference_and_keeps_days(client, seeded, db):
    admin = _admin(client, db)
    _setup_bank(client, admin)
    h = auth_headers(register(client))
    user = db.scalar(select(User).where(User.email == "student@example.com"))
    old = _grant(db, user, "b1", 20)
    ups = client.get(f"{BILL}/upgrades", headers=h).json()
    assert {u["plan_code"]: u["price_mnt"] for u in ups}["c1"] == 10000
    assert _checkout(client, h, "c1").json()["amount_mnt"] == 39900          # a normal purchase costs the full price
    p = _checkout(client, h, "c1", upgrade=True).json()
    assert p["amount_mnt"] == 10000
    assert client.post(f"{BILL}/admin/bank-transfers/{p['id']}/confirm", headers=admin, json={"amount_received": 10000}).status_code == 200
    db.expire_all()
    a = get_access_state(db, user)
    assert a.covers("C1") and not a.covers("B1")
    new = db.scalar(select(Subscription).where(Subscription.user_id == user.id, Subscription.status == SubscriptionStatus.active))
    assert abs((new.expires_at - old.expires_at).total_seconds()) < 5
    assert db.get(Subscription, old.id).status == SubscriptionStatus.cancelled
    assert {u["plan_code"]: u["price_mnt"] for u in client.get(f"{BILL}/upgrades", headers=h).json()} == {"c2": 0}


def test_upgrade_needs_a_running_lower_plan(client, seeded, db):
    admin = _admin(client, db)
    _setup_bank(client, admin)
    h = auth_headers(register(client))
    assert _checkout(client, h, "b2", upgrade=True).status_code == 409


def test_same_price_upgrade_is_free_and_keeps_days(client, seeded, db):
    h = auth_headers(register(client))
    user = db.scalar(select(User).where(User.email == "student@example.com"))
    old = _grant(db, user, "b1", 12)
    ups = {u["plan_code"]: u for u in client.get(f"{BILL}/upgrades", headers=h).json()}
    assert ups["b2"]["price_mnt"] == 0 and ups["c1"]["price_mnt"] == 10000
    assert _checkout(client, h, "b2", upgrade=True).status_code == 409           # a free move never creates a payment
    assert client.post(f"{BILL}/upgrades/b1/free", headers=h).status_code == 409   # not an upgrade target
    assert client.post(f"{BILL}/upgrades/b2/free", headers=h).status_code == 200
    db.expire_all()
    a = get_access_state(db, user)
    assert a.covers("B2") and not a.covers("B1")
    new = db.scalar(select(Subscription).where(Subscription.user_id == user.id, Subscription.status == SubscriptionStatus.active))
    assert abs((new.expires_at - old.expires_at).total_seconds()) < 5
    from app.models import Payment
    assert db.scalar(select(Payment.id).where(Payment.user_id == user.id).limit(1)) is None


def test_b1_to_c1_still_costs_the_difference(client, seeded, db):
    h = auth_headers(register(client))
    user = db.scalar(select(User).where(User.email == "student@example.com"))
    _grant(db, user, "b1", 20)
    ups = {u["plan_code"]: u["price_mnt"] for u in client.get(f"{BILL}/upgrades", headers=h).json()}
    assert ups["c1"] == 10000 and ups["c2"] == 10000
    assert client.post(f"{BILL}/upgrades/c1/free", headers=h).status_code == 409


def test_upgrade_credits_what_was_paid_before_a_price_cut(client, seeded, db):
    h = auth_headers(register(client))
    user = db.scalar(select(User).where(User.email == "student@example.com"))
    sub = _grant(db, user, "a1a2", 20, paid=19000)

    def upgrades():
        return {u["plan_code"]: u["price_mnt"] for u in client.get(f"{BILL}/upgrades", headers=h).json()}

    assert upgrades() == {"b1": 10900, "b2": 10900, "c1": 20900, "c2": 20900}
    sub.price_paid_mnt = 29900  # bought when Pre-A1-A2 cost 29,900
    db.commit()
    assert upgrades() == {"b1": 0, "b2": 0, "c1": 10000, "c2": 10000}
    sub.plan_id = db.scalar(select(SubscriptionPlan.id).where(SubscriptionPlan.code == "b2"))
    sub.price_paid_mnt = 39900  # bought when B2 cost 39,900
    db.commit()
    assert upgrades() == {"c1": 0, "c2": 0}
