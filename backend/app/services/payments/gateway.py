"""Payment gateway abstraction.

The app talks to providers only through this interface, so QPay can be joined later by MonPay or a card
processor without touching billing logic. A gateway never decides that a payment succeeded on the strength
of a callback alone: billing always asks the provider (`check_payment`) before activating anything.
There is deliberately no "fake success" gateway in the application code.
"""
from dataclasses import dataclass, field
from typing import Protocol

from app.core.config import get_settings


class GatewayError(Exception):
    """Provider unreachable, rejected the request, or returned something unexpected. Message is safe to store."""


@dataclass
class Invoice:
    invoice_id: str
    qr_text: str | None
    qr_image: str | None          # base64 PNG
    short_url: str | None
    deeplinks: list[dict] = field(default_factory=list)  # [{"name", "description", "logo", "link"}]
    raw: dict | None = None


@dataclass
class PaymentCheck:
    paid: bool
    paid_amount: int
    provider_payment_id: str | None
    raw: dict | None = None


class PaymentGateway(Protocol):
    name: str
    sandbox: bool

    def create_invoice(self, *, reference: str, amount_mnt: int, description: str, callback_url: str,
                       customer_code: str) -> Invoice: ...

    def check_payment(self, invoice_id: str) -> PaymentCheck: ...

    def cancel_invoice(self, invoice_id: str) -> None: ...


_override: PaymentGateway | None = None


def set_gateway_override(gw: PaymentGateway | None) -> None:
    """Tests only: plug in a provider double that the test controls."""
    global _override
    _override = gw


def get_gateway() -> PaymentGateway | None:
    if _override is not None:
        return _override
    s = get_settings()
    if s.payment_provider == "qpay" and s.qpay_username and s.qpay_password and s.qpay_invoice_code:
        from app.services.payments.qpay import qpay_gateway
        return qpay_gateway()
    return None
