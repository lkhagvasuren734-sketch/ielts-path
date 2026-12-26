"""Entitlements: who can open premium content right now."""
from dataclasses import dataclass
from datetime import UTC, datetime

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Subscription, User
from app.models.enums import Role, SubscriptionStatus


# Which parts of the platform each paid plan opens. "monthly" is the legacy all-access plan (also used for admin grants).
PLAN_SCOPES: dict[str, tuple[str, ...]] = {
    "a1a2": ("A0", "A1", "A2"), "b1": ("B1",), "b2": ("B2",), "c1": ("C1",), "c2": ("C2",), "ielts": ("IELTS",),
    # The B1+ bundle. It keeps its first code (it was sold as B2+) so that existing subscriptions and payments stay linked.
    "b2plus": ("B1", "B2", "C1", "C2", "IELTS"), "monthly": ("*",),
    # 6-month plans: pay for six months at a discount. They open nothing early: higher levels still open only by passing the exams.
    "a1a2_6m": ("A0", "A1", "A2"), "b2c2_6m": ("B1", "B2", "C1", "C2"),  # sold as B1-C2; it keeps its first code
    # No longer sold (see RETIRED_PLANS). Students who bought it keep B1 until it ends.
    "a1b1_6m": ("A0", "A1", "A2", "B1"),
}
# Plans whose lessons all open at once: no placement test, no level exams in between, and lessons in any order.
PLANS_WITHOUT_EXAM_LOCK = ("b2plus",)
# Taken off sale, but kept in the database because running subscriptions and payments point to them.
RETIRED_PLANS = ("a1b1_6m",)
SIX_MONTH_DISCOUNT_PERCENT = 20
# code -> (months, monthly list price). The plan price is list price * months, minus the discount.
SIX_MONTH_PLANS: dict[str, tuple[int, int]] = {"a1a2_6m": (6, 19900), "b2c2_6m": (6, 39900)}
# One line on the payment page: what the plan includes and which level it suits.
PLAN_INFO: dict[str, tuple[str, str]] = {
    "a1a2": ("All A0, A1 and A2 lessons and level exams. Best for beginners.",
             "A0, A1, A2 түвшний бүх хичээл, түвшний шалгалт. Анхан шатны сурагчдад тохиромжтой."),
    "b1": ("All B1 lessons and the B1 exam. For students at B1: it opens after the A2 exam or the placement test.",
           "B1 түвшний бүх хичээл, шалгалт. B1 түвшний сурагчдад: A2 шалгалт эсвэл түвшин тогтоох шалгалтаар нээгдэнэ."),
    "b2": ("All B2 lessons and the B2 exam. For students at B2: it opens after the B1 exam or the placement test.",
           "B2 түвшний бүх хичээл, шалгалт. B2 түвшний сурагчдад: B1 шалгалт эсвэл түвшин тогтоох шалгалтаар нээгдэнэ."),
    "c1": ("All C1 lessons and the C1 exam. For students at C1: it opens after the B2 exam or the placement test.",
           "C1 түвшний бүх хичээл, шалгалт. C1 түвшний сурагчдад: B2 шалгалт эсвэл түвшин тогтоох шалгалтаар нээгдэнэ."),
    "c2": ("All C2 lessons and the C2 exam. For students at C2: it opens after the C1 exam or the placement test.",
           "C2 түвшний бүх хичээл, шалгалт. C2 түвшний сурагчдад: C1 шалгалт эсвэл түвшин тогтоох шалгалтаар нээгдэнэ."),
    "ielts": ("All IELTS Practice lessons and all timed IELTS Tests. Opens right away; best after B1.",
              "IELTS дасгалын бүх хичээл, хугацаатай бүх IELTS тест. Төлмөгц нээгдэнэ; B1 түвшнээ дуусгасан сурагчдад тохиромжтой."),
    "b2plus": ("All B1, B2, C1 and C2 lessons, IELTS Practice and IELTS Tests. Every lesson opens right away, in any order and with no exam needed in between.",
               "B1, B2, C1, C2 түвшний бүх хичээл, IELTS дасгал, IELTS тест. Төлмөгц бүх хичээл шууд нээгдэнэ: дараалал, дундын шалгалт шаардахгүй."),
    "a1a2_6m": ("All A0, A1 and A2 lessons and level exams for 6 months. Best for beginners.",
                "A0, A1, A2 түвшний бүх хичээл, түвшний шалгалт 6 сар. Анхан шатны сурагчдад тохиромжтой."),
    "b2c2_6m": ("All B1, B2, C1 and C2 lessons for 6 months. Best from B1; each level opens when you reach it.",
                "B1, B2, C1, C2 түвшний бүх хичээл 6 сар. B1-ээс дээш түвшинд тохиромжтой; түвшин бүр тухайн түвшинд хүрэхэд нээгдэнэ."),
}
# The level ladder for upgrades inside a running 30-day plan (pay only the price difference, keep the days left).
LEVEL_LADDER = ["a1a2", "b1", "b2", "c1", "c2"]


def six_month_price(code: str) -> int:
    months, monthly = SIX_MONTH_PLANS[code]
    return round(months * monthly * (100 - SIX_MONTH_DISCOUNT_PERCENT) / 100)


@dataclass
class AccessState:
    state: str  # "admin" | "subscribed" | "trial" | "expired"
    has_premium: bool
    trial_ends_at: datetime | None
    trial_seconds_left: int
    subscription_expires_at: datetime | None
    scopes: tuple[str, ...] = ()  # ("*",) = everything; otherwise level codes ("A1".."C2", "IELTS")
    open_scopes: tuple[str, ...] = ()  # levels a bundle opens in full: no placement test, level exam or lesson order

    def covers(self, scope: str | None) -> bool:
        return self.has_premium and (not scope or "*" in self.scopes or scope in self.scopes)

    def skips_exams(self, scope: str | None) -> bool:
        return self.has_premium and scope in self.open_scopes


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


def active_scopes(db: Session, user_id, now: datetime) -> tuple[tuple[str, ...], tuple[str, ...]]:
    """(everything the running plans pay for, the part of it that needs no exams)"""
    rows = db.scalars(
        select(Subscription).where(Subscription.user_id == user_id, Subscription.status == SubscriptionStatus.active,
                                   Subscription.starts_at <= now, Subscription.expires_at > now))
    out: set[str] = set()
    no_exams: set[str] = set()
    for sub in rows:
        scopes = PLAN_SCOPES.get(sub.plan.code, ("*",))
        out.update(scopes)
        if sub.plan.code in PLANS_WITHOUT_EXAM_LOCK:
            no_exams.update(scopes)
    return tuple(sorted(out)), tuple(sorted(no_exams))


def get_access_state(db: Session, user: User, now: datetime | None = None) -> AccessState:
    now = now or utcnow()
    trial_left = 0
    if user.trial_ends_at and user.trial_ends_at > now:
        trial_left = int((user.trial_ends_at - now).total_seconds())
    sub = active_subscription(db, user.id, now)
    if user.role == Role.admin:
        return AccessState("admin", True, user.trial_ends_at, trial_left, sub.expires_at if sub else None, ("*",))
    if sub:
        return AccessState("subscribed", True, user.trial_ends_at, trial_left, sub.expires_at, *active_scopes(db, user.id, now))
    if trial_left > 0:
        return AccessState("trial", True, user.trial_ends_at, trial_left, None, ("*",))
    return AccessState("expired", False, user.trial_ends_at, 0, None)
