"""Outgoing email over plain SMTP (works with any provider). Disabled unless SMTP_HOST and SMTP_FROM are set."""
import json
import logging
import smtplib
import ssl
import urllib.error
import urllib.request
from email.message import EmailMessage

from app.core.config import get_settings

log = logging.getLogger("app.email")


def send_email(to: str, subject: str, text: str) -> bool:
    """Send one message. Never raises: a mail outage must not break sign-up. Returns True on success."""
    return deliver(to, subject, text) is None


def deliver(to: str, subject: str, text: str) -> str | None:
    """Send one message. Never raises. Returns None on success, otherwise the reason it failed."""
    s = get_settings()
    if not s.email_enabled:
        return "Email is not configured"
    if s.brevo_api_key and s.brevo_sender_email:
        return _send_brevo(s, to, subject, text)
    msg = EmailMessage()
    msg["From"] = s.smtp_from
    msg["To"] = to
    msg["Subject"] = subject
    msg.set_content(text)
    try:
        ctx = ssl.create_default_context()
        if s.smtp_ssl:
            with smtplib.SMTP_SSL(s.smtp_host, s.smtp_port, timeout=15, context=ctx) as srv:
                _login_and_send(srv, s, msg)
        else:
            with smtplib.SMTP(s.smtp_host, s.smtp_port, timeout=15) as srv:
                srv.starttls(context=ctx)
                _login_and_send(srv, s, msg)
        return None
    except Exception as e:  # noqa: BLE001 - log and carry on
        log.exception("email send failed")
        return f"{type(e).__name__}: {e}"[:300]


def _login_and_send(srv, s, msg) -> None:
    if s.smtp_user and s.smtp_password:
        srv.login(s.smtp_user, s.smtp_password.get_secret_value())
    srv.send_message(msg)


def _send_brevo(s, to: str, subject: str, text: str) -> str | None:
    body = json.dumps({"sender": {"name": s.brevo_sender_name, "email": s.brevo_sender_email},
                       "to": [{"email": to}], "subject": subject, "textContent": text}).encode()
    req = urllib.request.Request("https://api.brevo.com/v3/smtp/email", data=body, method="POST", headers={
        "api-key": s.brevo_api_key.get_secret_value(), "content-type": "application/json", "accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:  # noqa: S310 - fixed https URL
            return None if 200 <= r.status < 300 else f"Brevo HTTP {r.status}"
    except urllib.error.HTTPError as e:
        # Brevo explains the refusal (bad key, unknown IP, unverified sender) in the body
        reason = f"Brevo HTTP {e.code}: {_brevo_message(e)}"
        log.error("brevo send failed: %s", reason)
        return reason
    except Exception as e:  # noqa: BLE001 - log and carry on (never log the key)
        log.exception("brevo send failed")
        return f"{type(e).__name__}: {e}"[:300]


def _brevo_message(e: urllib.error.HTTPError) -> str:
    try:
        raw = e.read(2000).decode("utf-8", "replace")
    except Exception:  # noqa: BLE001 - the status code alone is still useful
        return ""
    try:
        return str(json.loads(raw)["message"])[:300]
    except (ValueError, KeyError, TypeError):
        return raw[:300]
