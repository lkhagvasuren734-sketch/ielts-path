"""Outgoing email over plain SMTP (works with any provider). Disabled unless SMTP_HOST and SMTP_FROM are set."""
import json
import logging
import smtplib
import ssl
import urllib.request
from email.message import EmailMessage

from app.core.config import get_settings

log = logging.getLogger("app.email")


def send_email(to: str, subject: str, text: str) -> bool:
    """Send one message. Never raises: a mail outage must not break sign-up. Returns True on success."""
    s = get_settings()
    if not s.email_enabled:
        return False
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
        return True
    except Exception:  # noqa: BLE001 - log and carry on
        log.exception("email send failed")
        return False


def _login_and_send(srv, s, msg) -> None:
    if s.smtp_user and s.smtp_password:
        srv.login(s.smtp_user, s.smtp_password.get_secret_value())
    srv.send_message(msg)


def _send_brevo(s, to: str, subject: str, text: str) -> bool:
    body = json.dumps({"sender": {"name": s.brevo_sender_name, "email": s.brevo_sender_email},
                       "to": [{"email": to}], "subject": subject, "textContent": text}).encode()
    req = urllib.request.Request("https://api.brevo.com/v3/smtp/email", data=body, method="POST", headers={
        "api-key": s.brevo_api_key.get_secret_value(), "content-type": "application/json", "accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:  # noqa: S310 - fixed https URL
            return 200 <= r.status < 300
    except Exception:  # noqa: BLE001 - log and carry on (never log the key)
        log.exception("brevo send failed")
        return False
