"""Email verification and password reset flows."""
import logging
import uuid
from datetime import timedelta

from fastapi import BackgroundTasks
from sqlalchemy import select, update
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.errors import AppError
from app.core.rate_limit import limiter
from app.core.security import hash_password, new_opaque_token, sha256_hex
from app.models import EmailToken, RefreshToken, User
from app.services import auth as auth_service
from app.services.access import utcnow
from app.services.email import send_email
from app.services.settings_store import get_setting

log = logging.getLogger("app.email_tokens")

MAILS_PER_HOUR = 5  # per account and purpose, so nobody can use the site to flood an inbox

BAD_TOKEN = AppError("invalid_token", "This link is invalid or has expired", 400,
                     "Холбоос буруу эсвэл хугацаа нь дууссан байна")


def _issue(db: Session, user: User, purpose: str, ttl: timedelta) -> str:
    # one live token per purpose: older unused ones are voided
    db.execute(update(EmailToken).where(EmailToken.user_id == user.id, EmailToken.purpose == purpose,
                                        EmailToken.used_at.is_(None)).values(used_at=utcnow()))
    raw = new_opaque_token()
    db.add(EmailToken(id=uuid.uuid4(), user_id=user.id, purpose=purpose, token_hash=sha256_hex(raw),
                      expires_at=utcnow() + ttl))
    db.commit()
    return raw


def _consume(db: Session, raw: str, purpose: str) -> User:
    tok = db.scalar(select(EmailToken).where(EmailToken.token_hash == sha256_hex(raw), EmailToken.purpose == purpose))
    if tok is None or tok.used_at is not None or tok.expires_at <= utcnow():
        raise BAD_TOKEN
    user = db.get(User, tok.user_id)
    if user is None or not user.is_active:
        raise BAD_TOKEN
    tok.used_at = utcnow()
    return user


def send_verification(db: Session, user: User, tasks: BackgroundTasks) -> None:
    s = get_settings()
    if not s.email_enabled or user.email_verified:
        return
    if not limiter.hit(f"mail-verify:{user.id}", MAILS_PER_HOUR, 3600):
        log.warning("verification email limit reached")
        return
    raw = _issue(db, user, "verify", timedelta(hours=s.verify_token_hours))
    link = f"{s.frontend_url.rstrip('/')}/verify-email?token={raw}"
    trial = bool(get_setting(db, "trial_enabled")) and user.trial_started_at is None
    mn = "Имэйлээ баталгаажуулж, үнэгүй туршилтаа эхлүүлэх бол" if trial else "Имэйлээ баталгаажуулах бол"
    en = "verify your email and start your free trial" if trial else "verify your email"
    tasks.add_task(send_email, user.email, "IELTS PATH: имэйлээ баталгаажуулна уу / Verify your email",
                   f"Сайн байна уу, {user.full_name}!\n\n{mn} энэ холбоосоор орно уу:\n{link}\n\n"
                   f"Холбоос {s.verify_token_hours} цагийн дотор хүчинтэй.\n\n---\n"
                   f"Hello {user.full_name}! Open this link to {en}:\n{link}\n\n"
                   "If you did not create this account, ignore this message.")


def verify_email(db: Session, raw: str) -> User:
    user = _consume(db, raw, "verify")
    user.email_verified = True
    auth_service.start_trial_if_needed(db, user)
    db.commit()
    return user


def request_reset(db: Session, email: str, tasks: BackgroundTasks) -> None:
    """Always looks the same from outside, whether or not the account exists."""
    s = get_settings()
    if not s.email_enabled:
        return
    user = auth_service.find_user_by_email(db, email)
    if user is None or not user.is_active or user.password_hash is None and user.google_sub is None:
        return
    if not limiter.hit(f"mail-reset:{user.id}", MAILS_PER_HOUR, 3600):
        log.warning("password reset email limit reached")
        return
    raw = _issue(db, user, "reset", timedelta(minutes=s.reset_token_minutes))
    link = f"{s.frontend_url.rstrip('/')}/reset-password?token={raw}"
    tasks.add_task(send_email, user.email, "IELTS PATH: нууц үг сэргээх / Password reset",
                   f"Нууц үгээ сэргээх хүсэлт ирлээ. Шинэ нууц үг тохируулах холбоос ({s.reset_token_minutes} минутын дотор хүчинтэй):\n{link}\n\n"
                   "Хэрэв та хүсэлт илгээгээгүй бол энэ захидлыг үл тоомсорлоно уу, нууц үг тань өөрчлөгдөхгүй.\n\n---\n"
                   f"A password reset was requested. Set a new password here (valid {s.reset_token_minutes} minutes):\n{link}\n\n"
                   "If you did not ask for this, ignore this message; your password stays the same.")


def reset_password(db: Session, raw: str, new_password: str) -> None:
    user = _consume(db, raw, "reset")
    user.password_hash = hash_password(new_password)
    user.email_verified = True  # they received mail at this address
    auth_service.start_trial_if_needed(db, user)
    # sign out everywhere
    db.execute(update(RefreshToken).where(RefreshToken.user_id == user.id, RefreshToken.revoked_at.is_(None))
               .values(revoked_at=utcnow()))
    user.active_session_id = None
    db.commit()
