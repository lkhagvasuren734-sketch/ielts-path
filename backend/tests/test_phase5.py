import json
import uuid
from datetime import timedelta

import httpx
import pytest
from sqlalchemy import func, select

from app.models import Notification, Payment, PaymentEvent, Receipt, Subscription, User
from app.services.access import utcnow
from app.services.payments.gateway import GatewayError, Invoice, PaymentCheck, set_gateway_override
from app.services.payments.qpay import QPayGateway
from tests.conftest import auth_headers, register


class FakeQPay:
    """Provider double: the test decides what the provider reports. The app never decides on its own."""
    name, sandbox = "qpay", True

    def __init__(self):
        self.invoices, self.paid, self.cancelled, self.fail_create, self.checks = {}, {}, [], False, 0

    def create_invoice(self, *, reference, amount_mnt, description, callback_url, customer_code):
        if self.fail_create:
            raise GatewayError("qpay_error_500")
        iid = f"inv-{len(self.invoices) + 1}"
        self.invoices[iid] = {"amount": amount_mnt, "callback": callback_url}
        return Invoice(invoice_id=iid, qr_text="000201...", qr_image="iVBORw0KGgo=", short_url="https://s.qpay.mn/x",
                       deeplinks=[{"name": "Khan bank", "description": "Хаан банк", "logo": "", "link": "khanbank://q?qPay_QRcode=x"}])

    def check_payment(self, invoice_id):
        self.checks += 1
        amt = self.paid.get(invoice_id, 0)
        return PaymentCheck(paid=amt > 0, paid_amount=amt, provider_payment_id=f"pay-{invoice_id}" if amt else None, raw={})

    def cancel_invoice(self, invoice_id):
        self.cancelled.append(invoice_id)


@pytest.fixture
def qpay():
    gw = FakeQPay()
    set_gateway_override(gw)
    yield gw
    set_gateway_override(None)


def _user(client):
    return auth_headers(register(client))


def _checkout(client, h, key=None):
    return client.post("/api/v1/billing/checkout", headers={**h, "Idempotency-Key": key or uuid.uuid4().hex},
                       json={"plan_code": "monthly"})


def _callback(client, qpay, inv="inv-1"):
    return client.post(qpay.invoices[inv]["callback"].replace("http://localhost:8000", ""), json={"payment_id": "forged"})


def test_payments_disabled_is_honest(client, seeded):
    h = _user(client)
    r = _checkout(client, h)
    assert r.status_code == 503 and r.json()["error"]["code"] == "payments_not_configured"
    assert client.get("/api/v1/billing/status", headers=h).json()["payments_enabled"] is False


def test_checkout_is_idempotent_and_reuses_open_invoice(client, db, seeded, qpay):
    h = _user(client)
    a = _checkout(client, h, "key-aaaaaaaa").json()
    assert a["status"] == "pending" and a["amount_mnt"] == 70000 and a["qr_image"] and a["deeplinks"]
    assert _checkout(client, h, "key-aaaaaaaa").json()["id"] == a["id"]   # same key
    assert _checkout(client, h, "key-bbbbbbbb").json()["id"] == a["id"]   # double click / second tab
    assert len(qpay.invoices) == 1
    assert "/api/v1/billing/qpay/callback/" in qpay.invoices["inv-1"]["callback"]


def test_callback_alone_never_activates(client, db, seeded, qpay):
    h = _user(client)
    pid = _checkout(client, h).json()["id"]
    assert _callback(client, qpay).text == "SUCCESS"
    p = db.get(Payment, uuid.UUID(pid))
    assert p.status == "pending" and db.scalar(select(func.count()).select_from(Subscription)) == 0
    assert client.get("/api/v1/billing/status", headers=h).json()["access"]["state"] == "trial"
    assert client.post("/api/v1/billing/qpay/callback/not-a-real-token").status_code == 404


def test_verified_payment_activates_once(client, db, seeded, qpay):
    h = _user(client)
    pid = _checkout(client, h).json()["id"]
    qpay.paid["inv-1"] = 70000
    _callback(client, qpay)
    _callback(client, qpay)                     # duplicate callback
    r = client.get(f"/api/v1/billing/payments/{pid}", headers=h).json()
    assert r["status"] == "paid" and r["qr_image"] is None
    assert db.scalar(select(func.count()).select_from(Subscription)) == 1
    assert db.scalar(select(func.count()).select_from(Receipt)) == 1
    st = client.get("/api/v1/billing/status", headers=h).json()
    assert st["access"]["state"] == "subscribed"
    sub = db.scalar(select(Subscription))
    assert sub.auto_renew is False and (sub.expires_at - sub.starts_at) == timedelta(days=30)
    hist = client.get("/api/v1/billing/payments", headers=h).json()
    rec = client.get(f"/api/v1/billing/receipts/{hist[0]['receipt_id']}", headers=h).json()
    assert rec["amount_mnt"] == 70000 and rec["receipt_number"].startswith("IP-") and rec["sandbox"] is True
    assert db.scalar(select(Notification).where(Notification.type == "payment_success"))
    # another user can't see it
    other = auth_headers(register(client, email="other@example.com"))
    assert client.get(f"/api/v1/billing/payments/{pid}", headers=other).status_code == 404


def test_early_renewal_extends_from_current_end(client, db, seeded, qpay):
    h = _user(client)
    _checkout(client, h)
    qpay.paid["inv-1"] = 70000
    _callback(client, qpay)
    first = db.scalar(select(Subscription))
    _checkout(client, h)
    qpay.paid["inv-2"] = 70000
    _callback(client, qpay, "inv-2")
    second = db.scalar(select(Subscription).order_by(Subscription.created_at.desc()))
    assert second.starts_at == first.expires_at and second.expires_at == first.expires_at + timedelta(days=30)


def test_underpayment_is_not_activated(client, db, seeded, qpay):
    h = _user(client)
    pid = _checkout(client, h).json()["id"]
    qpay.paid["inv-1"] = 7000
    _callback(client, qpay)
    r = client.get(f"/api/v1/billing/payments/{pid}", headers=h).json()
    assert r["status"] == "failed" and r["failure_reason"] == "amount_mismatch"
    assert db.scalar(select(func.count()).select_from(Subscription)) == 0


def test_expiry_cancel_and_provider_failure(client, db, seeded, qpay):
    h = _user(client)
    pid = _checkout(client, h).json()["id"]
    p = db.get(Payment, uuid.UUID(pid))
    p.expires_at = utcnow() - timedelta(minutes=1)
    db.commit()
    from app.services.billing import expire_stale
    db.expire_all()
    assert expire_stale(db) == 1
    db.expire_all()
    assert db.get(Payment, uuid.UUID(pid)).status == "expired" and qpay.cancelled == ["inv-1"]
    # a late payment on an expired invoice is still honoured when the provider confirms it
    qpay.paid["inv-1"] = 70000
    _callback(client, qpay)
    db.expire_all()
    assert db.get(Payment, uuid.UUID(pid)).status == "paid"
    # user cancels a new pending invoice
    pid2 = _checkout(client, h).json()["id"]
    assert client.post(f"/api/v1/billing/payments/{pid2}/cancel", headers={**h}).json()["status"] == "cancelled"
    # provider down during checkout -> clear error, payment recorded as failed
    qpay.fail_create = True
    r = _checkout(client, h)
    assert r.status_code == 502 and r.json()["error"]["code"] == "payment_provider_error"
    assert db.scalar(select(func.count()).select_from(PaymentEvent).where(PaymentEvent.event_type == "invoice_failed")) == 1


def test_polling_is_throttled(client, db, seeded, qpay):
    h = _user(client)
    pid = _checkout(client, h).json()["id"]
    for _ in range(5):
        client.get(f"/api/v1/billing/payments/{pid}", headers=h)
    assert qpay.checks <= 1


def test_membership_notices(client, db, seeded):
    from app.services.billing import membership_notices
    h = _user(client)
    u = db.scalar(select(User))
    u.trial_ends_at = utcnow() - timedelta(minutes=5)
    db.commit()
    membership_notices(db, u)
    membership_notices(db, u)
    db.commit()
    assert db.scalar(select(func.count()).select_from(Notification).where(Notification.type == "trial_expired")) == 1


def test_qpay_client_against_mock_transport():
    calls = []

    def handler(req: httpx.Request) -> httpx.Response:
        calls.append((req.method, req.url.path))
        if req.url.path == "/v2/auth/token":
            assert req.headers["authorization"].startswith("Basic ")
            return httpx.Response(200, json={"access_token": "AT", "refresh_token": "RT", "expires_in": 3600,
                                             "refresh_expires_in": 7200, "token_type": "bearer"})
        assert req.headers["authorization"] == "Bearer AT"
        if req.url.path == "/v2/invoice":
            body = json.loads(req.content)
            assert body["invoice_code"] == "TEST_INVOICE" and body["amount"] == 70000
            return httpx.Response(200, json={"invoice_id": "abc", "qr_text": "q", "qr_image": "img",
                                             "qPay_shortUrl": "https://s.qpay.mn/abc", "urls": [{"name": "Khan", "link": "khan://"}]})
        if req.url.path == "/v2/payment/check":
            return httpx.Response(200, json={"count": 1, "paid_amount": 70000, "rows": [
                {"payment_id": 991, "payment_status": "PAID", "payment_amount": "70000.00", "payment_currency": "MNT"}]})
        if req.method == "DELETE":
            return httpx.Response(500, text="boom")
        return httpx.Response(404)

    gw = QPayGateway("https://merchant-sandbox.qpay.mn", "u", "p", "TEST_INVOICE", True,
                     client=httpx.Client(transport=httpx.MockTransport(handler)))
    inv = gw.create_invoice(reference="IP1", amount_mnt=70000, description="d", callback_url="https://x/cb", customer_code="c")
    assert inv.invoice_id == "abc" and inv.deeplinks[0]["name"] == "Khan" and inv.short_url
    chk = gw.check_payment("abc")
    assert chk.paid and chk.paid_amount == 70000 and chk.provider_payment_id == "991"
    with pytest.raises(GatewayError, match="qpay_error_500"):
        gw.cancel_invoice("abc")
    assert calls.count(("POST", "/v2/auth/token")) == 1  # token cached


# --- manual bank transfer ----------------------------------------------------------------------
def _admin(client, db):
    from app.models.enums import Role
    h = auth_headers(register(client, email="admin@example.com"))
    u = db.scalar(select(User).where(User.email == "admin@example.com"))
    u.role = Role.admin
    db.commit()
    return h


def _setup_bank(client, admin_h, enabled=True):
    return client.put("/api/v1/billing/admin/bank-settings", headers=admin_h,
                      json={"enabled": enabled, "bank_name": "Хаан банк", "account_number": "5000 1234 5678",
                            "account_holder": "IELTS Path ХХК"})


def _bank_checkout(client, h, key=None):
    return client.post("/api/v1/billing/checkout", headers={**h, "Idempotency-Key": key or uuid.uuid4().hex},
                       json={"plan_code": "monthly", "method": "bank_transfer"})


def test_bank_transfer_needs_account_details(client, db, seeded):
    h = _user(client)
    assert _bank_checkout(client, h).status_code == 503
    assert client.get("/api/v1/billing/status", headers=h).json()["methods"] == {"qpay": False, "bank_transfer": False}


def test_bank_transfer_flow_admin_confirms(client, db, seeded):
    admin = _admin(client, db)
    assert _setup_bank(client, admin).json()["account_number"] == "5000 1234 5678"
    h = _user(client)
    st = client.get("/api/v1/billing/status", headers=h).json()
    assert st["payments_enabled"] and st["methods"]["bank_transfer"]
    p = _bank_checkout(client, h).json()
    assert p["method"] == "bank_transfer" and p["reference"].startswith("IP") and len(p["reference"]) == 8
    assert p["bank"]["account_holder"] == "IELTS Path ХХК" and p["amount_mnt"] == 70000
    assert _bank_checkout(client, h).json()["id"] == p["id"]      # reused
    # Student saying "sent" does not activate anything
    sent = client.post(f"/api/v1/billing/payments/{p['id']}/sent", headers=h).json()
    assert sent["status"] == "pending" and sent["marked_sent_at"]
    assert client.get("/api/v1/billing/status", headers=h).json()["access"]["state"] == "trial"
    assert db.scalar(select(Notification).where(Notification.type == "payment_pending", Notification.link == "/admin"))
    # Students can't use admin endpoints
    assert client.post(f"/api/v1/billing/admin/bank-transfers/{p['id']}/confirm", headers=h,
                       json={"amount_received": 70000}).status_code == 403
    queue = client.get("/api/v1/billing/admin/bank-transfers", headers=admin).json()
    assert queue[0]["reference"] == p["reference"] and queue[0]["user"]["email"] == "student@example.com"
    assert client.post(f"/api/v1/billing/admin/bank-transfers/{p['id']}/confirm", headers=admin,
                       json={"amount_received": 50000}).status_code == 422
    ok = client.post(f"/api/v1/billing/admin/bank-transfers/{p['id']}/confirm", headers=admin,
                     json={"amount_received": 70000, "note": "Statement 12/08"}).json()
    assert ok["status"] == "paid"
    client.post(f"/api/v1/billing/admin/bank-transfers/{p['id']}/confirm", headers=admin, json={"amount_received": 70000})
    assert db.scalar(select(func.count()).select_from(Subscription)) == 1
    assert client.get("/api/v1/billing/status", headers=h).json()["access"]["state"] == "subscribed"
    ev = db.scalar(select(PaymentEvent).where(PaymentEvent.event_type == "admin_confirmed"))
    assert ev.payload["admin_email"] == "admin@example.com"


def test_bank_transfer_reject_and_expiry(client, db, seeded):
    admin = _admin(client, db)
    _setup_bank(client, admin)
    h = _user(client)
    p = _bank_checkout(client, h).json()
    r = client.post(f"/api/v1/billing/admin/bank-transfers/{p['id']}/reject", headers=admin,
                    json={"reason": "No matching transfer on the statement"}).json()
    assert r["status"] == "failed"
    assert db.scalar(select(Notification).where(Notification.type == "payment_failed"))
    # unpaid reference expires after its deadline unless the student said they sent it
    p2 = _bank_checkout(client, h).json()
    p3_user = auth_headers(register(client, email="third@example.com"))
    p3 = _bank_checkout(client, p3_user).json()
    client.post(f"/api/v1/billing/payments/{p3['id']}/sent", headers=p3_user)
    for pid in (p2["id"], p3["id"]):
        db.get(Payment, uuid.UUID(pid)).expires_at = utcnow() - timedelta(minutes=1)
    db.commit()
    from app.services.billing import expire_stale
    expire_stale(db)
    db.expire_all()
    assert db.get(Payment, uuid.UUID(p2["id"])).status == "expired"
    assert db.get(Payment, uuid.UUID(p3["id"])).status == "pending"   # waiting for admin
    # a late transfer can still be confirmed on an expired reference
    assert client.post(f"/api/v1/billing/admin/bank-transfers/{p2['id']}/confirm", headers=admin,
                       json={"amount_received": 70000}).json()["status"] == "paid"


def test_bank_and_qpay_side_by_side(client, db, seeded, qpay):
    admin = _admin(client, db)
    _setup_bank(client, admin)
    h = _user(client)
    assert client.get("/api/v1/billing/status", headers=h).json()["methods"] == {"qpay": True, "bank_transfer": True}
    b = _bank_checkout(client, h).json()
    client.post(f"/api/v1/billing/payments/{b['id']}/cancel", headers=h)
    assert qpay.cancelled == []  # never asks QPay to cancel a bank reference


def test_qpay_after_bank_transfer_gets_its_own_qr(client, db, seeded, qpay):
    admin_h = _admin(client, db)
    _setup_bank(client, admin_h)
    h = _user(client)
    bank = _bank_checkout(client, h).json()
    p = _checkout(client, h).json()
    assert p["id"] != bank["id"] and p["method"] == "qpay" and p["qr_image"]
    assert _checkout(client, h).json()["id"] == p["id"]          # the open QPay invoice is still reused
    assert _bank_checkout(client, h).json()["id"] == bank["id"]  # and so is the open transfer
