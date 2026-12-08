from fastapi import APIRouter
from sqlalchemy import select

from app.api.deps import DB, CurrentUser
from app.core.config import get_settings
from app.models import Subscription, SubscriptionPlan
from app.services.access import get_access_state
from app.services.settings_store import get_setting

router = APIRouter(prefix="/billing", tags=["billing"])


@router.get("/plans")
def plans(db: DB) -> list[dict]:
    rows = db.scalars(select(SubscriptionPlan).where(SubscriptionPlan.is_active.is_(True)).order_by(SubscriptionPlan.price_mnt))
    trial = get_setting(db, "trial_hours")
    return [{"id": p.id, "code": p.code, "name_en": p.name_en, "name_mn": p.name_mn, "price_mnt": p.price_mnt,
             "duration_days": p.duration_days, "renewal": "monthly", "trial_hours": trial} for p in rows]


@router.get("/status")
def status(user: CurrentUser, db: DB) -> dict:
    s = get_settings()
    subs = db.scalars(select(Subscription).where(Subscription.user_id == user.id)
                      .order_by(Subscription.created_at.desc()).limit(12)).all()
    return {
        "access": get_access_state(db, user).__dict__,
        "payments_enabled": s.payment_provider != "disabled",
        "payment_provider": s.payment_provider,
        "sandbox": s.payment_sandbox,
        "subscriptions": [{"id": x.id, "status": x.status, "starts_at": x.starts_at, "expires_at": x.expires_at,
                           "price_paid_mnt": x.price_paid_mnt} for x in subs],
    }
