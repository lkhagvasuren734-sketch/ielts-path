"""Entitlements: who can open premium content right now."""
from dataclasses import dataclass
from datetime import UTC, datetime

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Subscription, User
from app.models.enums import Role, SubscriptionStatus


# Which parts of the platform each paid plan opens. "monthly" is the legacy all-access plan (also used for admin grants).
PLAN_SCOPES: dict[str, tuple[str, ...]] = {
    "a1a2": ("A1", "A2"), "b1": ("B1",), "b2": ("B2",), "c1": ("C1",), "c2": ("C2",), "ielts": ("IELTS",),
    "b2plus": ("B2", "C1", "C2", "IELTS"), "monthly": ("*",),
}


@dataclass
class AccessState:
    state: str  # "admin" | "subscribed" | "trial" | "expired"
    has_premium: bool
    trial_ends_at: datetime | None
    trial_seconds_left: int
    subscription_expires_at: datetime | None
    scopes: tuple[str, ...] = ()  # ("*",) = everything; otherwise level codes ("A1".."C2", "IELTS")

    def covers(self, scope: str | None) -> bool:
        return self.has_premium and (not scope or "*" in self.scopes or scope in self.scopes)


def utcnow() -> datetime:
    return datetime.now(UTC)


def active_subscription(db: Session, user_id, now: datetime | None = None) -> Subscription | None:
    now = now or utcnow()
    return db.scalar(
        select(Subscription)
        .where(Subscription.user_id == user_id, Subscription.status == SubscriptionStatus.active,
               Subscription.starts_at <= now, Subscription.expires_at > now)
        .order_by(Subscription.expires_at.desc())
        .limit(1)
    )


def active_scopes(db: Session, user_id, now: datetime) -> tuple[str, ...]:
    rows = db.scalars(
        select(Subscription).where(Subscription.user_id == user_id, Subscription.status == SubscriptionStatus.active,
                                   Subscription.starts_at <= now, Subscription.expires_at > now))
    out: set[str] = set()
    for sub in rows:
        out.update(PLAN_SCOPES.get(sub.plan.code, ("*",)))
    return tuple(sorted(out))


def get_access_state(db: Session, user: User, now: datetime | None = None) -> AccessState:
    now = now or utcnow()
    trial_left = 0
    if user.trial_ends_at and user.trial_ends_at > now:
        trial_left = int((user.trial_ends_at - now).total_seconds())
    sub = active_subscription(db, user.id, now)
    if user.role == Role.admin:
        return AccessState("admin", True, user.trial_ends_at, trial_left, sub.expires_at if sub else None, ("*",))
    if sub:
        return AccessState("subscribed", True, user.trial_ends_at, trial_left, sub.expires_at, active_scopes(db, user.id, now))
    if trial_left > 0:
        return AccessState("trial", True, user.trial_ends_at, trial_left, None, ("*",))
    return AccessState("expired", False, user.trial_ends_at, 0, None)
