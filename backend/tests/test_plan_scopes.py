"""Per-level plans: each plan opens only its own levels for 30 days; B2+ bundle opens B2, C1, C2 and IELTS."""
from datetime import timedelta

from sqlalchemy import select

from app.models import Subscription, SubscriptionPlan, User
from app.models.enums import SubscriptionStatus
from app.services.access import get_access_state, utcnow
from tests.conftest import auth_headers, register


def _grant(db, user, code):
    plan = db.scalar(select(SubscriptionPlan).where(SubscriptionPlan.code == code))
    now = utcnow()
    db.add(Subscription(user_id=user.id, plan_id=plan.id, status=SubscriptionStatus.active, starts_at=now - timedelta(minutes=1),
                        expires_at=now + timedelta(days=30), price_paid_mnt=plan.price_mnt))
    user.trial_ends_at = now - timedelta(days=1)
    db.commit()


def test_public_plans_and_prices(client, seeded):
    plans = {p["code"]: p for p in client.get("/api/v1/billing/plans").json()}
    assert {c: p["price_mnt"] for c, p in plans.items()} == {"a1a2": 29900, "b1": 29900, "b2": 39900, "c1": 39900, "c2": 39900,
                                                              "ielts": 49900, "b2plus": 69900, "a1b1_6m": 143520, "b2c2_6m": 191520}
    assert plans["b2plus"]["scopes"] == ["B2", "C1", "C2", "IELTS"]


def test_each_plan_opens_only_its_levels(client, seeded, db):
    register(client)
    user = db.scalar(select(User).where(User.email == "student@example.com"))
    _grant(db, user, "b1")
    a = get_access_state(db, user)
    assert a.covers("B1") and not a.covers("B2") and not a.covers("IELTS")
    _grant(db, user, "b2plus")
    a = get_access_state(db, user)
    assert all(a.covers(x) for x in ("B1", "B2", "C1", "C2", "IELTS")) and not a.covers("A1")
