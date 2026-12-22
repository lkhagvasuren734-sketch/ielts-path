"""Manual bank transfer: no gateway, no fees. The student transfers with a unique reference and an admin
confirms it against the bank statement. Only an admin's confirmation can activate a membership."""
import hashlib
import secrets
import uuid
from datetime import timedelta

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.errors import AppError, not_found
from app.models import Payment, SubscriptionPlan, User
from app.models.enums import NotificationType, PaymentStatus, Role
from app.services.access import utcnow
from app.services.notifications import notify
from app.services.settings_store import get_setting

PROVIDER = "bank_transfer"
# Read the row again once we hold its lock: a copy loaded earlier in the request can miss a payment confirmed meanwhile.
FRESH = {"populate_existing": True}
ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"  # no 0/O/1/I to avoid typing mistakes


def bank_details(db: Session) -> dict | None:
    if not get_setting(db, "bank_transfer_enabled"):
        return None
    number = (get_setting(db, "bank_account_number") or "").strip()
    if not number:
        return None
    return {"bank_name": get_setting(db, "bank_name") or "", "account_number": number,
            "account_holder": get_setting(db, "bank_account_holder") or ""}


def _reference(db: Session) -> str:
    for _ in range(10):
        ref = "IP" + "".join(secrets.choice(ALPHABET) for _ in range(6))
        if not db.scalar(select(Payment.id).where(Payment.provider == PROVIDER, Payment.provider_invoice_id == ref)):
            return ref
    raise AppError("reference_failed", "Please try again", 500, "Дахин оролдоно уу")


def start(db: Session, user: User, plan: SubscriptionPlan, idem_hash: str, amount: int | None = None, upgrade_from=None) -> Payment:
    amount = amount or plan.price_mnt
    bank = bank_details(db)
    if bank is None:
        raise AppError("bank_transfer_unavailable", "Bank transfer isn't set up yet", 503,
                       "Банкны шилжүүлэг одоогоор тохируулагдаагүй байна")
    now = utcnow()
    open_payment = db.scalar(select(Payment).where(
        Payment.user_id == user.id, Payment.plan_id == plan.id, Payment.provider == PROVIDER, Payment.amount_mnt == amount,
        Payment.status == PaymentStatus.pending, Payment.expires_at > now).order_by(Payment.created_at.desc()).limit(1))
    if open_payment is not None:
        return open_payment
    from app.services.billing import _event  # local import: billing imports this module
    p = Payment(user_id=user.id, plan_id=plan.id, provider=PROVIDER, is_sandbox=False, amount_mnt=amount, upgrade_from_subscription_id=upgrade_from,
                currency="MNT", status=PaymentStatus.pending, idempotency_key=idem_hash,
                callback_token_hash=hashlib.sha256(secrets.token_bytes(32)).hexdigest(),
                provider_invoice_id=_reference(db), expires_at=now + timedelta(days=get_settings().bank_transfer_days),
                last_provider_response={"bank": bank})
    db.add(p)
    db.flush()
    _event(db, p, "created", None, {"plan": plan.code, "amount": amount, "reference": p.provider_invoice_id})
    db.commit()
    return p


def mark_sent(db: Session, user: User, payment_id: uuid.UUID) -> Payment:
    from app.services.billing import _event
    p = db.scalar(select(Payment).where(Payment.id == payment_id).with_for_update(), execution_options=FRESH)
    if p is None or p.user_id != user.id or p.provider != PROVIDER:
        raise not_found("Payment")
    if p.status != PaymentStatus.pending:
        db.commit()
        return p
    info = dict(p.last_provider_response or {})
    if not info.get("marked_sent_at"):
        info["marked_sent_at"] = utcnow().isoformat()
        p.last_provider_response = info
        _event(db, p, "student_marked_sent", p.status)
        admins = db.scalars(select(User.id).where(User.role == Role.admin, User.is_active.is_(True))).all()
        for admin_id in admins:
            notify(db, admin_id, NotificationType.payment_pending, f"Bank transfer to confirm: {p.provider_invoice_id}",
                   f"Баталгаажуулах шилжүүлэг: {p.provider_invoice_id}",
                   body_en=f"{user.full_name} ({user.email}) says they sent {p.amount_mnt:,}₮.",
                   body_mn=f"{user.full_name} ({user.email}) {p.amount_mnt:,}₮ шилжүүлсэн гэж мэдэгдлээ.",
                   link="/admin", dedupe_key=f"bank-sent:{p.id}")
    db.commit()
    return p


def admin_list(db: Session, status: str | None) -> list[tuple[Payment, User]]:
    q = select(Payment, User).join(User, User.id == Payment.user_id).where(Payment.provider == PROVIDER)
    if status:
        q = q.where(Payment.status == status)
    return list(db.execute(q.order_by(Payment.created_at.desc()).limit(200)).all())


def confirm(db: Session, admin: User, payment_id: uuid.UUID, amount_received: int, note: str | None) -> Payment:
    from app.services.billing import _activate, _event
    p = db.scalar(select(Payment).where(Payment.id == payment_id, Payment.provider == PROVIDER).with_for_update(), execution_options=FRESH)
    if p is None:
        raise not_found("Payment")
    if p.status == PaymentStatus.paid:
        db.commit()
        return p  # idempotent
    if p.status not in (PaymentStatus.pending, PaymentStatus.expired):
        raise AppError("not_confirmable", "Only pending or expired transfers can be confirmed", 409,
                       "Зөвхөн хүлээгдэж буй эсвэл хугацаа дууссан шилжүүлгийг баталгаажуулна")
    if amount_received < p.amount_mnt:
        raise AppError("amount_too_low", f"The received amount is less than {p.amount_mnt:,}₮", 422,
                       f"Хүлээн авсан дүн {p.amount_mnt:,}₮-с бага байна")
    now = utcnow()
    before = p.status
    p.status, p.paid_at, p.verified_at = PaymentStatus.paid, now, now
    p.provider_payment_id = f"{p.provider_invoice_id}"
    _activate(db, p, now)
    _event(db, p, "admin_confirmed", before, {"admin_id": str(admin.id), "admin_email": admin.email,
                                              "amount_received": amount_received, "note": (note or "")[:300]})
    from app.services.admin import audit
    audit(db, admin, "bank_transfer.confirm", "payment", p.id,
          {"reference": p.provider_invoice_id, "amount_received": amount_received, "note": (note or "")[:300]})
    db.commit()
    return p


def reject(db: Session, admin: User, payment_id: uuid.UUID, reason: str) -> Payment:
    from app.services.billing import _event
    p = db.scalar(select(Payment).where(Payment.id == payment_id, Payment.provider == PROVIDER).with_for_update(), execution_options=FRESH)
    if p is None:
        raise not_found("Payment")
    if p.status != PaymentStatus.pending:
        raise AppError("not_rejectable", "Only pending transfers can be rejected", 409,
                       "Зөвхөн хүлээгдэж буй шилжүүлгийг татгалзана")
    before = p.status
    p.status, p.failure_reason = PaymentStatus.failed, reason[:255]
    _event(db, p, "admin_rejected", before, {"admin_id": str(admin.id), "admin_email": admin.email, "reason": reason[:300]})
    notify(db, p.user_id, NotificationType.payment_failed, "We couldn't find your transfer", "Таны шилжүүлэг олдсонгүй",
           body_en=f"Reference {p.provider_invoice_id}: {reason}", body_mn=f"Гүйлгээний утга {p.provider_invoice_id}: {reason}",
           link="/membership", dedupe_key=f"bank-rejected:{p.id}")
    from app.services.admin import audit
    audit(db, admin, "bank_transfer.reject", "payment", p.id, {"reference": p.provider_invoice_id, "reason": reason[:300]})
    db.commit()
    return p


def expire_unsent(db: Session) -> int:
    """Close references that passed their deadline without the student saying they paid."""
    rows = db.scalars(select(Payment).where(Payment.provider == PROVIDER, Payment.status == PaymentStatus.pending,
                                            Payment.expires_at < utcnow())).all()
    n = 0
    for p in rows:
        if not (p.last_provider_response or {}).get("marked_sent_at"):
            p.status = PaymentStatus.expired
            n += 1
    db.commit()
    return n
