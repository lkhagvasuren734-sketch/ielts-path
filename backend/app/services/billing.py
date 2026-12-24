"""Membership checkout, payment verification and subscription activation.

Rules (from the product spec):
- 70,000 MNT for 30 days, no automatic charges: every renewal is a new, explicit payment.
- A payment is only marked paid after the server itself asks the provider (`check_payment`) and the paid
  amount covers the invoice. Callbacks only *trigger* that check; their payload is never trusted.
- Everything is idempotent: repeated checkouts reuse the open invoice, repeated callbacks/polls after
  success change nothing, and one payment can activate at most one subscription period.
- No card data ever touches this system (QPay handles payment in the bank app).
"""
import hashlib
import logging
import secrets
import uuid
from datetime import datetime, timedelta

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import callback_base_url, get_settings
from app.core.errors import AppError, not_found
from app.core.logging import log_extra
from app.models import Payment, PaymentEvent, Receipt, Subscription, SubscriptionPlan, User
from app.models.enums import NotificationType, PaymentStatus, SubscriptionStatus
from app.services.access import LEVEL_LADDER, active_subscription, utcnow
from app.services.notifications import notify
from app.services import bank_transfer
from app.services.payments.gateway import GatewayError, get_gateway

log = logging.getLogger("app.billing")

MIN_CHECK_INTERVAL = timedelta(seconds=3)   # polling guard: at most one provider check per payment per 3 s
FRESH = bank_transfer.FRESH
FINAL = {PaymentStatus.paid, PaymentStatus.failed, PaymentStatus.cancelled, PaymentStatus.refunded}


def _hash(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()


def _event(db: Session, p: Payment, event_type: str, before, payload: dict | None = None) -> None:
    db.add(PaymentEvent(payment_id=p.id, event_type=event_type, status_before=str(before) if before else None,
                        status_after=str(p.status), payload=payload))


def payments_available() -> bool:
    return get_gateway() is not None


def _plan(db: Session, code: str) -> SubscriptionPlan:
    plan = db.scalar(select(SubscriptionPlan).where(SubscriptionPlan.code == code, SubscriptionPlan.is_active.is_(True)))
    if plan is None:
        raise not_found("Plan")
    return plan


def upgrade_offer(db: Session, user: User, target_code: str, now: datetime | None = None) -> tuple[Subscription, SubscriptionPlan, int] | None:
    """If the student has a running single-level plan below `target_code`, return (that subscription, the target plan,
    the price to pay = the price difference). The days left on the running plan carry over to the new level."""
    now = now or utcnow()
    if target_code not in LEVEL_LADDER:
        return None
    target = db.scalar(select(SubscriptionPlan).where(SubscriptionPlan.code == target_code, SubscriptionPlan.is_active.is_(True)))
    if target is None:
        return None
    best = None
    for sub in db.scalars(select(Subscription).where(Subscription.user_id == user.id, Subscription.status == SubscriptionStatus.active,
                                                    Subscription.starts_at <= now, Subscription.expires_at > now)):
        code = sub.plan.code
        if code in LEVEL_LADDER and LEVEL_LADDER.index(code) < LEVEL_LADDER.index(target_code) and (sub.price_paid_mnt or 0) > 0:
            if target.price_mnt < sub.plan.price_mnt:
                continue
            # A student who paid more than today's price (before a price cut) gets credit for what they paid.
            diff = max(0, target.price_mnt - max(sub.plan.price_mnt, sub.price_paid_mnt or 0))
            if best is None or diff < best[2]:
                best = (sub, target, diff)
    return best


def apply_free_upgrade(db: Session, user: User, target_code: str) -> Subscription:
    """Moving up to a level that costs the same as the running one: nothing to pay, so no payment is made. The new level takes
    over the days left, and the old plan ends. Never used when there is a price difference."""
    offer = upgrade_offer(db, user, target_code)
    if offer is None or offer[2] != 0:
        raise AppError("upgrade_not_free", "This upgrade needs a payment", 409, "Энэ ахиулалт төлбөр шаардана")
    old, plan, _ = offer
    now = utcnow()
    old.status, old.cancelled_at = SubscriptionStatus.cancelled, now
    sub = Subscription(user_id=user.id, plan_id=plan.id, status=SubscriptionStatus.active, starts_at=now, expires_at=old.expires_at,
                       auto_renew=False, price_paid_mnt=old.price_paid_mnt)
    db.add(sub)
    db.flush()
    notify(db, user.id, NotificationType.payment_success, f"You moved up to {plan.name_en}", f"Та {plan.name_mn} рүү шилжлээ",
           body_en=f"Active until {sub.expires_at:%Y-%m-%d}. Nothing to pay: the price is the same.",
           body_mn=f"{sub.expires_at:%Y-%m-%d} хүртэл идэвхтэй. Үнэ ижил тул төлбөр шаардлагагүй.", link="/membership",
           dedupe_key=f"free-upgrade:{sub.id}")
    db.commit()
    return sub


def upgrade_options(db: Session, user: User) -> list[dict]:
    now = utcnow()
    out = []
    for code in LEVEL_LADDER:
        o = upgrade_offer(db, user, code, now)
        if o:
            sub, plan, diff = o
            out.append({"plan_code": plan.code, "from_plan_code": sub.plan.code, "price_mnt": diff, "full_price_mnt": plan.price_mnt,
                        "days_left": max(0, (sub.expires_at - now).days), "expires_at": sub.expires_at})
    return out


def payment_out(p: Payment, plan: SubscriptionPlan | None = None) -> dict:
    info = p.last_provider_response or {}
    is_bank = p.provider == bank_transfer.PROVIDER
    return {
        "method": p.provider,
        "reference": p.provider_invoice_id if is_bank else None,
        "bank": info.get("bank") if is_bank and p.status in (PaymentStatus.pending, PaymentStatus.expired) else None,
        "marked_sent_at": info.get("marked_sent_at") if is_bank else None,
        "id": p.id, "status": p.status, "amount_mnt": p.amount_mnt, "currency": p.currency, "provider": p.provider,
        "sandbox": p.is_sandbox, "qr_text": p.qr_text if p.status == PaymentStatus.pending else None,
        "qr_image": p.qr_image if p.status == PaymentStatus.pending else None,
        "deeplinks": (p.deeplinks or []) if p.status == PaymentStatus.pending else [],
        "short_url": (p.last_provider_response or {}).get("qPay_shortUrl") if p.status == PaymentStatus.pending else None,
        "expires_at": p.expires_at, "paid_at": p.paid_at, "failure_reason": p.failure_reason,
        "created_at": p.created_at, "subscription_id": p.subscription_id,
        "plan": {"code": plan.code, "name_en": plan.name_en, "name_mn": plan.name_mn} if plan else None,
    }


def start_checkout(db: Session, user: User, plan_code: str, idempotency_key: str, method: str = "qpay", upgrade: bool = False) -> Payment:
    plan = _plan(db, plan_code)
    amount, up_sub = plan.price_mnt, None
    if upgrade:
        offer = upgrade_offer(db, user, plan_code)
        if offer is None:
            raise AppError("upgrade_not_available", "There is no running plan to upgrade to this level", 409,
                           "Энэ түвшин рүү ахиулах идэвхтэй багц алга")
        up_sub, _, amount = offer
        if amount == 0:
            raise AppError("upgrade_is_free", "This upgrade is free. Use the free upgrade.", 409, "Энэ ахиулалт үнэгүй. Үнэгүй шилжих товчийг ашиглана уу.")
    key = _hash(f"{user.id}:{idempotency_key}")
    existing = db.scalar(select(Payment).where(Payment.idempotency_key == key))
    if existing is not None:
        return existing
    if method == bank_transfer.PROVIDER:
        return bank_transfer.start(db, user, plan, key, amount, up_sub.id if up_sub else None)
    gw = get_gateway()
    if gw is None:
        raise AppError("payments_not_configured", "Online payment isn't switched on yet", 503,
                       "Онлайн төлбөр одоогоор идэвхжээгүй байна")
    now = utcnow()
    # Reuse an open invoice for the same plan instead of creating duplicates (double clicks, two tabs).
    # Only one from this provider: an open bank transfer for the plan has no QR code.
    open_payment = db.scalar(select(Payment).where(
        Payment.user_id == user.id, Payment.plan_id == plan.id, Payment.provider == gw.name, Payment.status == PaymentStatus.pending,
        Payment.amount_mnt == amount, Payment.expires_at > now + timedelta(minutes=2)).order_by(Payment.created_at.desc()).limit(1))
    if open_payment is not None:
        return open_payment

    token = secrets.token_urlsafe(32)
    p = Payment(user_id=user.id, plan_id=plan.id, provider=gw.name, is_sandbox=gw.sandbox, amount_mnt=amount,
                upgrade_from_subscription_id=up_sub.id if up_sub else None,
                currency="MNT", status=PaymentStatus.pending, idempotency_key=key, callback_token_hash=_hash(token),
                expires_at=now + timedelta(minutes=get_settings().payment_invoice_minutes))
    db.add(p)
    db.flush()
    _event(db, p, "created", None, {"plan": plan.code, "amount": amount, "upgrade": bool(up_sub)})
    reference = f"IP{p.id.hex[:16].upper()}"
    try:
        inv = gw.create_invoice(reference=reference, amount_mnt=amount,
                                description=f"IELTS PATH {plan.duration_days} days membership",
                                callback_url=f"{callback_base_url()}/api/v1/billing/{gw.name}/callback/{token}",
                                customer_code=str(user.id))
    except GatewayError as e:
        before = p.status
        p.status, p.failure_reason = PaymentStatus.failed, str(e)
        _event(db, p, "invoice_failed", before, {"error": str(e)})
        db.commit()
        log.warning("Invoice creation failed", extra=log_extra(payment_id=str(p.id), error=str(e)))
        raise AppError("payment_provider_error", "The payment provider didn't respond. Please try again.", 502,
                       "Төлбөрийн үйлчилгээ хариу өгсөнгүй. Дахин оролдоно уу.") from e
    p.provider_invoice_id, p.qr_text, p.qr_image = inv.invoice_id, inv.qr_text, inv.qr_image
    p.deeplinks = inv.deeplinks
    p.last_provider_response = {**(inv.raw or {}), "qPay_shortUrl": inv.short_url}
    _event(db, p, "invoice_created", PaymentStatus.pending, {"invoice_id": inv.invoice_id})
    notify(db, user.id, NotificationType.payment_pending, "Payment waiting", "Төлбөр хүлээгдэж байна",
           body_en="Scan the QR code or open your bank app to pay.",
           body_mn="QR кодыг уншуулах эсвэл банкны аппаар төлнө үү.", link="/membership", dedupe_key=f"pay-pending:{p.id}")
    db.commit()
    log.info("Checkout started", extra=log_extra(payment_id=str(p.id), sandbox=gw.sandbox))
    return p


def _activate(db: Session, p: Payment, now: datetime) -> Subscription:
    """Extend from the end of the current membership (early renewal never loses days)."""
    plan = db.get(SubscriptionPlan, p.plan_id)
    old = db.get(Subscription, p.upgrade_from_subscription_id) if p.upgrade_from_subscription_id else None
    if old is not None:
        # Upgrade: the new level takes over the days left on the old plan (at least one day), the old plan ends.
        start, end = now, max(old.expires_at, now + timedelta(days=1))
        if old.status == SubscriptionStatus.active:
            old.status, old.cancelled_at = SubscriptionStatus.cancelled, now
    else:
        # Renewal: extend from the end of the current membership of the SAME plan (early renewal never loses days).
        current = db.scalar(select(Subscription).where(
            Subscription.user_id == p.user_id, Subscription.plan_id == plan.id, Subscription.status == SubscriptionStatus.active,
            Subscription.expires_at > now).order_by(Subscription.expires_at.desc()).limit(1))
        start = current.expires_at if current else now
        end = start + timedelta(days=plan.duration_days)
    sub = Subscription(user_id=p.user_id, plan_id=plan.id, status=SubscriptionStatus.active, starts_at=start,
                       expires_at=end, auto_renew=False, price_paid_mnt=p.amount_mnt)
    db.add(sub)
    db.flush()
    p.subscription_id = sub.id
    db.add(Receipt(payment_id=p.id, user_id=p.user_id, amount_mnt=p.amount_mnt,
                   receipt_number=f"IP-{now:%Y%m%d}-{p.id.hex[:8].upper()}",
                   description=(f"Upgrade to {plan.name_en}" if old is not None else f"{plan.name_en} ({plan.duration_days} days)"), period_start=sub.starts_at,
                   period_end=sub.expires_at))
    notify(db, p.user_id, NotificationType.payment_success, "Payment received. Membership active",
           "Төлбөр амжилттай. Гишүүнчлэл идэвхжлээ",
           body_en=f"Your membership is active until {sub.expires_at:%Y-%m-%d}.",
           body_mn=f"Таны гишүүнчлэл {sub.expires_at:%Y-%m-%d} хүртэл идэвхтэй.", link="/membership",
           dedupe_key=f"pay-success:{p.id}")
    return sub


def verify_payment(db: Session, payment_id: uuid.UUID, source: str, force: bool = False) -> Payment:
    """Ask the provider about this payment and apply the result. Safe to call any number of times."""
    p = db.scalar(select(Payment).where(Payment.id == payment_id).with_for_update(), execution_options=FRESH)
    if p is None:
        raise not_found("Payment")
    if p.status in FINAL:
        db.commit()
        return p
    now = utcnow()
    last = p.verified_at or p.updated_at
    if not force and p.status == PaymentStatus.pending and source == "poll" and last and now - last < MIN_CHECK_INTERVAL:
        db.commit()
        return p
    gw = get_gateway()
    if gw is None or gw.name != p.provider or not p.provider_invoice_id:
        db.commit()
        return p
    before = p.status
    try:
        check = gw.check_payment(p.provider_invoice_id)
    except GatewayError as e:
        _event(db, p, f"{source}_check_failed", before, {"error": str(e)})
        db.commit()
        return p
    p.last_provider_response = {**(p.last_provider_response or {}), "last_check": check.raw}
    if check.paid and check.paid_amount >= p.amount_mnt:
        p.status, p.paid_at, p.verified_at = PaymentStatus.paid, now, now
        p.provider_payment_id = check.provider_payment_id
        _activate(db, p, now)
        log.info("Payment verified", extra=log_extra(payment_id=str(p.id), source=source))
    elif check.paid:  # paid, but less than the invoice amount: never activate, flag for manual review
        p.status, p.failure_reason, p.verified_at = PaymentStatus.failed, "amount_mismatch", now
        notify(db, p.user_id, NotificationType.payment_failed, "Payment needs review", "Төлбөр шалгах шаардлагатай",
               body_en="The amount received doesn't match the invoice. Our team will contact you.",
               body_mn="Төлсөн дүн нэхэмжлэхтэй таарахгүй байна. Манай баг тантай холбогдоно.",
               link="/membership", dedupe_key=f"pay-mismatch:{p.id}")
        log.warning("Payment amount mismatch", extra=log_extra(payment_id=str(p.id), paid=check.paid_amount,
                                                                expected=p.amount_mnt))
    elif p.expires_at and now >= p.expires_at:
        p.status = PaymentStatus.expired
        try:
            gw.cancel_invoice(p.provider_invoice_id)
        except GatewayError:
            pass
    p.updated_at = now
    _event(db, p, f"{source}_check", before, {"paid": check.paid, "paid_amount": check.paid_amount})
    db.commit()
    return p


def handle_callback(db: Session, provider: str, token: str) -> None:
    p = db.scalar(select(Payment).where(Payment.callback_token_hash == _hash(token), Payment.provider == provider))
    if p is None:
        log.warning("Callback for unknown payment", extra=log_extra(provider=provider))
        raise not_found("Payment")
    verify_payment(db, p.id, "callback", force=True)


def get_user_payment(db: Session, user: User, payment_id: uuid.UUID, refresh: bool) -> Payment:
    p = db.get(Payment, payment_id)
    if p is None or p.user_id != user.id:
        raise not_found("Payment")
    if refresh and p.status == PaymentStatus.pending:
        p = verify_payment(db, p.id, "poll")
    return p


def cancel_payment(db: Session, user: User, payment_id: uuid.UUID) -> Payment:
    p = get_user_payment(db, user, payment_id, refresh=True)  # it may have been paid a moment ago
    if p.status != PaymentStatus.pending:
        return p
    p = db.scalar(select(Payment).where(Payment.id == payment_id).with_for_update(), execution_options=FRESH)
    if p.status != PaymentStatus.pending:  # paid while we were asking: keep it
        db.commit()
        return p
    before = p.status
    p.status = PaymentStatus.cancelled
    _event(db, p, "cancelled_by_user", before)
    gw = get_gateway()
    if gw and gw.name == p.provider and p.provider_invoice_id:
        try:
            gw.cancel_invoice(p.provider_invoice_id)
        except GatewayError:
            pass
    db.commit()
    return p


def expire_stale(db: Session) -> int:
    """Background sweep: re-check pending invoices past their expiry so late payments still activate."""
    ids = db.scalars(select(Payment.id).where(Payment.status == PaymentStatus.pending, Payment.expires_at < utcnow(),
                                              Payment.provider != bank_transfer.PROVIDER)).all()
    for pid in ids:
        verify_payment(db, pid, "sweep", force=True)
    return len(ids) + bank_transfer.expire_unsent(db)


def membership_notices(db: Session, user: User) -> None:
    """Trial/membership ending notices (idempotent; called from the reminder job)."""
    now = utcnow()
    sub = active_subscription(db, user.id, now)
    if sub:
        left = sub.expires_at - now
        if left <= timedelta(days=3):
            notify(db, user.id, NotificationType.subscription_expiring, "Your membership ends soon",
                   "Таны гишүүнчлэл удахгүй дуусна",
                   body_en=f"It ends on {sub.expires_at:%Y-%m-%d}. Renew to keep your progress moving. Nothing is charged automatically.",
                   body_mn=f"{sub.expires_at:%Y-%m-%d}-нд дуусна. Ахицаа үргэлжлүүлэхийн тулд сунгана уу. Автоматаар төлбөр татахгүй.",
                   link="/membership", dedupe_key=f"sub-expiring:{sub.id}")
        return
    last = db.scalar(select(Subscription).where(Subscription.user_id == user.id, Subscription.status == SubscriptionStatus.active,
                                                Subscription.expires_at <= now).order_by(Subscription.expires_at.desc()).limit(1))
    if last:
        last.status = SubscriptionStatus.expired
        notify(db, user.id, NotificationType.subscription_expired, "Your membership has ended", "Таны гишүүнчлэл дууслаа",
               body_en="Your progress is saved. Renew any time to continue.",
               body_mn="Таны ахиц хадгалагдсан. Хүссэн үедээ сунгаж үргэлжлүүлээрэй.", link="/membership",
               dedupe_key=f"sub-expired:{last.id}")
    elif user.trial_ends_at and now < user.trial_ends_at <= now + timedelta(hours=3):
        notify(db, user.id, NotificationType.trial_expiring, "Your free trial ends soon", "Үнэгүй туршилт удахгүй дуусна",
               body_en="Become a member to keep learning. Your progress is saved either way.",
               body_mn="Үргэлжлүүлэн суралцахын тулд гишүүн болоорой. Таны ахиц ямар ч тохиолдолд хадгалагдана.",
               link="/membership", dedupe_key=f"trial-expiring:{user.id}")
    elif user.trial_ends_at and user.trial_ends_at <= now:
        notify(db, user.id, NotificationType.trial_expired, "Your free trial has ended", "Үнэгүй туршилт дууслаа",
               body_en="Your progress is saved. Become a member for 70,000₮ / 30 days to continue.",
               body_mn="Таны ахиц хадгалагдсан. 30 хоногийн 70,000₮ гишүүнчлэлээр үргэлжлүүлээрэй.", link="/membership",
               dedupe_key=f"trial-expired:{user.id}")
