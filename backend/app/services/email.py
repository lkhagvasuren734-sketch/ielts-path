"""Outgoing email over plain SMTP (works with any provider). Disabled unless SMTP_HOST and SMTP_FROM are set."""
import logging
import smtplib
import ssl
from email.message import EmailMessage

from app.core.config import get_settings

log = logging.getLogger("app.email")


def send_email(to: str, subject: str, text: str) -> bool:
    """Send one message. Never raises: a mail outage must not break sign-up. Returns True on success."""
    s = get_settings()
    if not s.email_enabled:
        return False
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
