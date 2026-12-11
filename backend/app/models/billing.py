import uuid
from datetime import datetime

from sqlalchemy import (
    Boolean, CheckConstraint, DateTime, ForeignKey, Index, Integer, String, Text, UniqueConstraint, func, text,
)
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, Timestamps, UUIDPk
from app.models.enums import PaymentStatus, SubscriptionStatus, str_enum


class SubscriptionPlan(UUIDPk, Timestamps, Base):
    __tablename__ = "subscription_plans"

    code: Mapped[str] = mapped_column(String(40), nullable=False, unique=True)
    name_en: Mapped[str] = mapped_column(String(120), nullable=False)
    name_mn: Mapped[str] = mapped_column(String(120), nullable=False)
    price_mnt: Mapped[int] = mapped_column(Integer, nullable=False)
    duration_days: Mapped[int] = mapped_column(Integer, nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)

    __table_args__ = (
        CheckConstraint("price_mnt > 0", name="price_positive"),
        CheckConstraint("duration_days > 0", name="duration_positive"),
    )


class Subscription(UUIDPk, Timestamps, Base):
    __tablename__ = "subscriptions"

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False
    )
    plan_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("subscription_plans.id", ondelete="RESTRICT"), nullable=False
    )
    status: Mapped[SubscriptionStatus] = mapped_column(
        str_enum(SubscriptionStatus, "subscription_status"), nullable=False, default=SubscriptionStatus.pending
    )
    starts_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    expires_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    # Never auto-charge: renewal always requires a new explicit payment.
    auto_renew: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    cancelled_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    price_paid_mnt: Mapped[int | None] = mapped_column(Integer)

    plan: Mapped[SubscriptionPlan] = relationship()

    __table_args__ = (
        Index("ix_subscriptions_user_status", "user_id", "status"),
        Index("ix_subscriptions_expires_at", "expires_at"),
        CheckConstraint("auto_renew = false", name="no_auto_renew"),
        CheckConstraint("expires_at IS NULL OR starts_at IS NULL OR expires_at > starts_at", name="valid_period"),
    )


class Payment(UUIDPk, Timestamps, Base):
    __tablename__ = "payments"

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="RESTRICT"), nullable=False
    )
    plan_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("subscription_plans.id", ondelete="RESTRICT"), nullable=False
    )
    subscription_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True), ForeignKey("subscriptions.id", ondelete="SET NULL")
    )
    provider: Mapped[str] = mapped_column(String(30), nullable=False)
    is_sandbox: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    provider_invoice_id: Mapped[str | None] = mapped_column(String(128))
    provider_payment_id: Mapped[str | None] = mapped_column(String(128))
    amount_mnt: Mapped[int] = mapped_column(Integer, nullable=False)
    currency: Mapped[str] = mapped_column(String(3), nullable=False, default="MNT")
    status: Mapped[PaymentStatus] = mapped_column(
        str_enum(PaymentStatus, "payment_status"), nullable=False, default=PaymentStatus.pending
    )
    idempotency_key: Mapped[str] = mapped_column(String(64), nullable=False, unique=True)
    # Secret token embedded in the callback URL so we can match the callback to this payment.
    callback_token_hash: Mapped[str] = mapped_column(String(64), nullable=False, unique=True)
    qr_text: Mapped[str | None] = mapped_column(Text)
    qr_image: Mapped[str | None] = mapped_column(Text)  # base64 PNG from provider
    deeplinks: Mapped[list | None] = mapped_column(JSONB)  # bank app links
    expires_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    paid_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    verified_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    failure_reason: Mapped[str | None] = mapped_column(String(255))
    # Set when this payment upgrades a running plan: only the price difference is paid and the days left are kept.
    upgrade_from_subscription_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True), ForeignKey("subscriptions.id", ondelete="SET NULL"))
    last_provider_response: Mapped[dict | None] = mapped_column(JSONB)

    __table_args__ = (
        UniqueConstraint("provider", "provider_invoice_id", name="uq_payments_provider_invoice"),
        UniqueConstraint("provider", "provider_payment_id", name="uq_payments_provider_payment"),
        Index("ix_payments_user_created", "user_id", "created_at"),
        Index("ix_payments_status", "status"),
        CheckConstraint("amount_mnt > 0", name="amount_positive"),
        CheckConstraint("status <> 'paid' OR verified_at IS NOT NULL", name="paid_requires_verification"),
        # At most one subscription activation per payment: a paid payment links one subscription.
        Index(
            "uq_payments_subscription_paid", "subscription_id", unique=True,
            postgresql_where=text("status = 'paid' AND subscription_id IS NOT NULL"),
        ),
    )


class PaymentEvent(UUIDPk, Base):
    """Audit trail of every callback / status check, used for idempotency and debugging."""

    __tablename__ = "payment_events"

    payment_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("payments.id", ondelete="CASCADE"), nullable=False, index=True
    )
    event_type: Mapped[str] = mapped_column(String(40), nullable=False)  # callback, status_check, created...
    status_before: Mapped[str | None] = mapped_column(String(20))
    status_after: Mapped[str | None] = mapped_column(String(20))
    payload: Mapped[dict | None] = mapped_column(JSONB)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)


class Receipt(UUIDPk, Base):
    __tablename__ = "receipts"

    payment_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("payments.id", ondelete="RESTRICT"), nullable=False, unique=True
    )
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="RESTRICT"), nullable=False, index=True
    )
    receipt_number: Mapped[str] = mapped_column(String(40), nullable=False, unique=True)
    amount_mnt: Mapped[int] = mapped_column(Integer, nullable=False)
    description: Mapped[str] = mapped_column(String(255), nullable=False)
    period_start: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    period_end: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    issued_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
