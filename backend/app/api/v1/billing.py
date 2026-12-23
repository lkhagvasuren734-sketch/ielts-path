import uuid
from typing import Literal

from fastapi import APIRouter, Depends, Header, Query
from fastapi.responses import PlainTextResponse
from pydantic import BaseModel, Field
from sqlalchemy import select

from app.api.deps import DB, AdminUser, CurrentUser
from app.core.config import get_settings
from app.core.rate_limit import rate_limit
from app.models import Payment, Receipt, Subscription, SubscriptionPlan
from app.services import bank_transfer, billing
from app.services.access import PLAN_INFO, PLAN_SCOPES, SIX_MONTH_DISCOUNT_PERCENT, SIX_MONTH_PLANS, get_access_state
from app.services.payments.gateway import get_gateway
from app.services.settings_store import get_setting, set_setting

router = APIRouter(prefix="/billing", tags=["billing"])


class CheckoutIn(BaseModel):
    plan_code: str = Field(max_length=40)
    method: Literal["qpay", "bank_transfer"] = "qpay"
    upgrade: bool = False  # pay only the difference to move up from a running lower level, keeping the days left


class ConfirmIn(BaseModel):
    amount_received: int = Field(gt=0, le=100_000_000)
    note: str | None = Field(default=None, max_length=300)


class RejectIn(BaseModel):
    reason: str = Field(min_length=3, max_length=255)


def _six(p: SubscriptionPlan) -> dict:
    if p.code not in SIX_MONTH_PLANS:
        return {"months": 1, "list_price_mnt": None, "discount_percent": 0}
    months, monthly = SIX_MONTH_PLANS[p.code]
    return {"months": months, "list_price_mnt": months * monthly, "discount_percent": SIX_MONTH_DISCOUNT_PERCENT}


@router.get("/plans")
def plans(db: DB) -> list[dict]:
    rows = db.scalars(select(SubscriptionPlan).where(SubscriptionPlan.is_active.is_(True),
                                                 SubscriptionPlan.code != "monthly").order_by(SubscriptionPlan.price_mnt, SubscriptionPlan.code))
    trial = get_setting(db, "trial_hours")
    return [{"id": p.id, "code": p.code, "name_en": p.name_en, "name_mn": p.name_mn, "price_mnt": p.price_mnt,
             "duration_days": p.duration_days, "scopes": list(PLAN_SCOPES.get(p.code, ())),
             "info_en": PLAN_INFO.get(p.code, (None, None))[0], "info_mn": PLAN_INFO.get(p.code, (None, None))[1], **_six(p), "renewal": "manual", "trial_hours": trial} for p in rows]


@router.get("/upgrades")
def upgrades(user: CurrentUser, db: DB) -> list[dict]:
    """Levels the student can move up to inside a running plan, with the price difference."""
    return billing.upgrade_options(db, user)


@router.post("/upgrades/{plan_code}/free")
def free_upgrade(plan_code: str, user: CurrentUser, db: DB) -> dict:
    """Same-price level change inside a running plan: no payment, the days left carry over."""
    sub = billing.apply_free_upgrade(db, user, plan_code)
    return {"subscription_id": sub.id, "plan_code": plan_code, "expires_at": sub.expires_at}


@router.get("/status")
def status(user: CurrentUser, db: DB) -> dict:
    s = get_settings()
    gw = get_gateway()
    subs = db.scalars(select(Subscription).where(Subscription.user_id == user.id)
                      .order_by(Subscription.created_at.desc()).limit(12)).all()
    pending = db.scalar(select(Payment).where(Payment.user_id == user.id, Payment.status == "pending")
                        .order_by(Payment.created_at.desc()).limit(1))
    return {
        "access": get_access_state(db, user).__dict__,
        "payments_enabled": gw is not None or bank_transfer.bank_details(db) is not None,
        "methods": {"qpay": gw is not None, "bank_transfer": bank_transfer.bank_details(db) is not None},
        "payment_provider": gw.name if gw else s.payment_provider,
        "sandbox": gw.sandbox if gw else s.payment_sandbox,
        "pending_payment_id": pending.id if pending else None,
        "pending_payment_method": pending.provider if pending else None,
        "subscriptions": [{"id": x.id, "plan_code": x.plan.code, "plan_name_en": x.plan.name_en, "plan_name_mn": x.plan.name_mn, "status": x.status, "starts_at": x.starts_at, "expires_at": x.expires_at,
                           "price_paid_mnt": x.price_paid_mnt} for x in subs],
    }


@router.post("/checkout", dependencies=[Depends(rate_limit("checkout", 10))])
def checkout(data: CheckoutIn, user: CurrentUser, db: DB,
             idempotency_key: str = Header(..., alias="Idempotency-Key", min_length=8, max_length=80)) -> dict:
    """Create (or reuse) a QPay invoice for the plan. Send a fresh Idempotency-Key per purchase attempt."""
    p = billing.start_checkout(db, user, data.plan_code, idempotency_key, data.method, data.upgrade)
    return billing.payment_out(p, db.get(SubscriptionPlan, p.plan_id))


@router.get("/payments")
def payments(user: CurrentUser, db: DB, limit: int = Query(20, le=100)) -> list[dict]:
    rows = db.scalars(select(Payment).where(Payment.user_id == user.id).order_by(Payment.created_at.desc()).limit(limit)).all()
    receipts = {r.payment_id: r for r in db.scalars(select(Receipt).where(Receipt.payment_id.in_([p.id for p in rows])))}
    return [{**billing.payment_out(p), "qr_image": None, "receipt_id": receipts[p.id].id if p.id in receipts else None}
            for p in rows]


@router.get("/payments/{payment_id}")
def payment(payment_id: uuid.UUID, user: CurrentUser, db: DB,
            refresh: bool = Query(True, description="Ask the provider for the latest status")) -> dict:
    p = billing.get_user_payment(db, user, payment_id, refresh)
    return billing.payment_out(p, db.get(SubscriptionPlan, p.plan_id))


@router.post("/payments/{payment_id}/cancel")
def cancel(payment_id: uuid.UUID, user: CurrentUser, db: DB) -> dict:
    return billing.payment_out(billing.cancel_payment(db, user, payment_id))


@router.post("/payments/{payment_id}/sent")
def mark_sent(payment_id: uuid.UUID, user: CurrentUser, db: DB) -> dict:
    """Bank transfer: the student says they've sent the money. An admin still has to confirm it."""
    return billing.payment_out(bank_transfer.mark_sent(db, user, payment_id))


# --- admin: manual bank transfers ------------------------------------------------------------------
@router.get("/admin/bank-transfers")
def admin_transfers(admin: AdminUser, db: DB, status: str | None = Query("pending", max_length=20)) -> list[dict]:
    return [{**billing.payment_out(p), "user": {"id": u.id, "name": u.full_name, "email": u.email}}
            for p, u in bank_transfer.admin_list(db, None if status in (None, "", "all") else status)]


class BankSettingsIn(BaseModel):
    enabled: bool
    bank_name: str = Field(default="", max_length=80)
    account_number: str = Field(default="", max_length=40, pattern=r"^[0-9A-Za-z \-]*$")
    account_holder: str = Field(default="", max_length=120)


@router.get("/admin/bank-settings")
def get_bank_settings(admin: AdminUser, db: DB) -> dict:
    return {"enabled": bool(get_setting(db, "bank_transfer_enabled")), "bank_name": get_setting(db, "bank_name") or "",
            "account_number": get_setting(db, "bank_account_number") or "",
            "account_holder": get_setting(db, "bank_account_holder") or ""}


@router.put("/admin/bank-settings")
def put_bank_settings(data: BankSettingsIn, admin: AdminUser, db: DB) -> dict:
    set_setting(db, "bank_transfer_enabled", data.enabled, admin.id)
    set_setting(db, "bank_name", data.bank_name.strip(), admin.id)
    set_setting(db, "bank_account_number", data.account_number.strip(), admin.id)
    set_setting(db, "bank_account_holder", data.account_holder.strip(), admin.id)
    from app.services.admin import audit
    audit(db, admin, "bank_settings.update", "settings", None,
          {"enabled": data.enabled, "bank_name": data.bank_name.strip(), "account_holder": data.account_holder.strip()})
    db.commit()
    return get_bank_settings(admin, db)


@router.post("/admin/bank-transfers/{payment_id}/confirm")
def admin_confirm(payment_id: uuid.UUID, data: ConfirmIn, admin: AdminUser, db: DB) -> dict:
    return billing.payment_out(bank_transfer.confirm(db, admin, payment_id, data.amount_received, data.note))


@router.post("/admin/bank-transfers/{payment_id}/reject")
def admin_reject(payment_id: uuid.UUID, data: RejectIn, admin: AdminUser, db: DB) -> dict:
    return billing.payment_out(bank_transfer.reject(db, admin, payment_id, data.reason))


@router.get("/receipts/{receipt_id}")
def receipt(receipt_id: uuid.UUID, user: CurrentUser, db: DB) -> dict:
    r = db.get(Receipt, receipt_id)
    if r is None or r.user_id != user.id:
        from app.core.errors import not_found
        raise not_found("Receipt")
    p = db.get(Payment, r.payment_id)
    return {"id": r.id, "receipt_number": r.receipt_number, "amount_mnt": r.amount_mnt, "currency": "MNT",
            "description": r.description, "period_start": r.period_start, "period_end": r.period_end,
            "issued_at": r.issued_at, "provider": p.provider, "provider_payment_id": p.provider_payment_id,
            "sandbox": p.is_sandbox, "customer": {"name": user.full_name, "email": user.email}}


@router.api_route("/{provider}/callback/{token}", methods=["GET", "POST"], include_in_schema=False,
                  dependencies=[Depends(rate_limit("payment_callback", 120))])
def provider_callback(provider: str, token: str, db: DB) -> PlainTextResponse:
    """Provider notification. The body is ignored: we verify the payment with the provider ourselves."""
    billing.handle_callback(db, provider, token[:100])
    return PlainTextResponse("SUCCESS")
