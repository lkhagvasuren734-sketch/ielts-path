"""QPay merchant API v2 client (https://merchant.qpay.mn, sandbox: https://merchant-sandbox.qpay.mn).

Endpoints used:
  POST   /v2/auth/token       Basic auth -> access_token, refresh_token, expires_in
  POST   /v2/auth/refresh     Bearer refresh_token
  POST   /v2/invoice          create invoice -> invoice_id, qr_text, qr_image, qPay_shortUrl, urls[]
  POST   /v2/payment/check    {object_type: "INVOICE", object_id} -> count, paid_amount, rows[]
  DELETE /v2/invoice/{id}     cancel an unpaid invoice
Credentials come only from environment variables and never leave the server.
"""
import logging
import threading
import time
from functools import lru_cache

import httpx

from app.core.config import get_settings
from app.core.logging import log_extra
from app.services.payments.gateway import GatewayError, Invoice, PaymentCheck

log = logging.getLogger("app.payments.qpay")


class QPayGateway:
    name = "qpay"

    def __init__(self, base_url: str, username: str, password: str, invoice_code: str, sandbox: bool,
                 client: httpx.Client | None = None):
        self.base_url = base_url.rstrip("/")
        self._auth = (username, password)
        self.invoice_code = invoice_code
        self.sandbox = sandbox
        self.client = client or httpx.Client(timeout=httpx.Timeout(20.0, connect=5.0))
        self._lock = threading.Lock()
        self._access: str | None = None
        self._access_exp = 0.0
        self._refresh: str | None = None
        self._refresh_exp = 0.0

    # --- auth -------------------------------------------------------------------------------------
    def _store_tokens(self, data: dict) -> None:
        now = time.time()
        self._access = data["access_token"]
        # QPay returns absolute epoch seconds in expires_in on some versions and a duration on others.
        exp = float(data.get("expires_in") or 0)
        self._access_exp = exp if exp > 1e9 else now + (exp or 3600)
        self._refresh = data.get("refresh_token")
        rexp = float(data.get("refresh_expires_in") or 0)
        self._refresh_exp = rexp if rexp > 1e9 else now + (rexp or 0)

    def _token(self) -> str:
        with self._lock:
            now = time.time()
            if self._access and now < self._access_exp - 60:
                return self._access
            try:
                if self._refresh and now < self._refresh_exp - 60:
                    r = self.client.post(f"{self.base_url}/v2/auth/refresh",
                                         headers={"Authorization": f"Bearer {self._refresh}"})
                    if r.status_code == 200:
                        self._store_tokens(r.json())
                        return self._access
                r = self.client.post(f"{self.base_url}/v2/auth/token", auth=self._auth)
            except httpx.HTTPError as e:
                raise GatewayError("qpay_unreachable") from e
            if r.status_code != 200:
                log.warning("QPay auth failed", extra=log_extra(status=r.status_code))
                raise GatewayError(f"qpay_auth_{r.status_code}")
            self._store_tokens(r.json())
            return self._access

    def _request(self, method: str, path: str, json: dict | None = None) -> dict:
        for attempt in (1, 2):
            try:
                r = self.client.request(method, f"{self.base_url}{path}", json=json,
                                        headers={"Authorization": f"Bearer {self._token()}"})
            except httpx.HTTPError as e:
                raise GatewayError("qpay_unreachable") from e
            if r.status_code == 401 and attempt == 1:
                with self._lock:
                    self._access = None
                continue
            if r.status_code >= 400:
                body = r.text[:300]
                log.warning("QPay request failed", extra=log_extra(path=path.split("/")[2], status=r.status_code, body=body))
                raise GatewayError(f"qpay_error_{r.status_code}")
            return r.json() if r.content else {}
        raise GatewayError("qpay_auth_failed")

    # --- PaymentGateway ---------------------------------------------------------------------------
    def create_invoice(self, *, reference: str, amount_mnt: int, description: str, callback_url: str,
                       customer_code: str) -> Invoice:
        data = self._request("POST", "/v2/invoice", {
            "invoice_code": self.invoice_code,
            "sender_invoice_no": reference,
            "invoice_receiver_code": customer_code,
            "invoice_description": description,
            "amount": amount_mnt,
            "callback_url": callback_url,
        })
        if not data.get("invoice_id"):
            raise GatewayError("qpay_invalid_invoice")
        return Invoice(invoice_id=str(data["invoice_id"]), qr_text=data.get("qr_text"), qr_image=data.get("qr_image"),
                       short_url=data.get("qPay_shortUrl"), deeplinks=data.get("urls") or [],
                       raw={k: v for k, v in data.items() if k not in ("qr_image",)})

    def check_payment(self, invoice_id: str) -> PaymentCheck:
        data = self._request("POST", "/v2/payment/check", {
            "object_type": "INVOICE", "object_id": invoice_id, "offset": {"page_number": 1, "page_limit": 100}})
        rows = [r for r in data.get("rows") or [] if str(r.get("payment_status", "")).upper() == "PAID"]
        paid_amount = int(round(sum(float(r.get("payment_amount") or 0) for r in rows)))
        if rows and str(rows[0].get("payment_currency", "MNT")).upper() != "MNT":
            raise GatewayError("qpay_unexpected_currency")
        return PaymentCheck(paid=bool(rows), paid_amount=paid_amount,
                            provider_payment_id=str(rows[0]["payment_id"]) if rows else None, raw=data)

    def cancel_invoice(self, invoice_id: str) -> None:
        self._request("DELETE", f"/v2/invoice/{invoice_id}")


@lru_cache
def qpay_gateway() -> QPayGateway:
    s = get_settings()
    return QPayGateway(base_url=s.qpay_base_url, username=s.qpay_username, password=s.qpay_password.get_secret_value(),
                       invoice_code=s.qpay_invoice_code, sandbox=s.payment_sandbox)
