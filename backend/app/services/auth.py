import logging
import uuid
from datetime import timedelta

import jwt
from sqlalchemy import func, select, update
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.errors import AppError
from app.core.logging import log_extra
from app.core.rate_limit import limiter, rate_limited
from app.core.security import (
    create_access_token, hash_password, needs_rehash, new_opaque_token, sha256_hex, verify_password,
)
from app.models import LearningStreak, RefreshToken, User, UserProfile
from app.models.enums import Language, NotificationType, Role
from app.services.access import utcnow
from app.services.notifications import notify
from app.services.settings_store import get_setting

log = logging.getLogger("app.auth")

# Wrong passwords allowed per account. The per-address limit alone can be dodged by faking or changing the address.
LOGIN_FAILURES, LOGIN_FAILURE_WINDOW = 20, 15 * 60

INVALID_LOGIN = AppError("invalid_credentials", "Email or password is incorrect", 401,
                         "Имэйл эсвэл нууц үг буруу байна")


def find_user_by_email(db: Session, email: str) -> User | None:
    return db.scalar(select(User).where(func.lower(User.email) == email.lower()))


def _start_trial(db: Session, user: User) -> None:
    if not get_setting(db, "trial_enabled"):
        return
    hours = int(get_setting(db, "trial_hours") or 24)
    now = utcnow()
    user.trial_started_at = now
    user.trial_ends_at = now + timedelta(hours=hours)
    notify(db, user.id, NotificationType.trial_started,
           f"Your {hours}-hour free trial has started",
           f"Таны {hours} цагийн үнэгүй туршилт эхэллээ",
           "Complete your learning profile and start learning. You will never be charged automatically.",
           "Суралцах профайлаа бөглөөд хичээлээ эхлүүлээрэй. Таны данснаас автоматаар төлбөр хасагдахгүй.",
           link="/onboarding", dedupe_key="trial_started")


def start_trial_if_needed(db: Session, user: User) -> None:
    if user.trial_started_at is None:
        _start_trial(db, user)


def _bootstrap_user(db: Session, user: User, defer_trial: bool = False) -> None:
    db.add(UserProfile(user_id=user.id))
    db.add(LearningStreak(user_id=user.id))
    if not defer_trial:
        _start_trial(db, user)


def register(db: Session, email: str, password: str, full_name: str, language: Language) -> User:
    if find_user_by_email(db, email):
        raise AppError("email_taken", "An account with this email already exists", 409,
                       "Энэ имэйлээр бүртгэл үүссэн байна")
    user = User(id=uuid.uuid4(), email=email.lower(), password_hash=hash_password(password),
                full_name=full_name, preferred_language=language)
    db.add(user)
    db.flush()
    # With email enabled, the free trial starts once the address is verified (stops trial farming).
    _bootstrap_user(db, user, defer_trial=get_settings().email_enabled)
    db.commit()
    log.info("user registered", extra=log_extra(user_id=str(user.id)))
    return user


def authenticate(db: Session, email: str, password: str) -> User:
    key = f"login-failed:{email.lower()}"
    if limiter.reached(key, LOGIN_FAILURES, LOGIN_FAILURE_WINDOW):
        raise rate_limited()
    user = find_user_by_email(db, email)
    if not verify_password(password, user.password_hash if user else None) or user is None:
        limiter.hit(key, LOGIN_FAILURES, LOGIN_FAILURE_WINDOW)
        raise INVALID_LOGIN
    if not user.is_active:
        raise AppError("account_disabled", "This account is disabled", 403, "Энэ бүртгэл идэвхгүй болсон")
    if needs_rehash(user.password_hash):
        user.password_hash = hash_password(password)
    return user


SESSION_REPLACED = AppError("session_replaced", "This account was signed in on another device. Please sign in again.", 401,
                           "Таны хаягаар өөр төхөөрөмж дээр нэвтэрсэн тул энэ холболт хаагдлаа. Дахин нэвтэрнэ үү.")


def session_alive(db: Session, family_id: uuid.UUID) -> bool:
    """A sign-in (token family) stays valid while one of its refresh tokens is unused and unrevoked."""
    return db.scalar(select(RefreshToken.id).where(RefreshToken.family_id == family_id, RefreshToken.revoked_at.is_(None)).limit(1)) is not None


def issue_tokens(db: Session, user: User, user_agent: str | None = None,
                 family_id: uuid.UUID | None = None) -> dict:
    s = get_settings()
    new_login = family_id is None
    family_id = family_id or uuid.uuid4()
    if new_login and user.role != Role.admin:
        # A few devices at a time (MAX_DEVICES, default 2: phone + computer): a sign-in beyond that signs the oldest session out.
        live = db.execute(select(RefreshToken.family_id, func.max(RefreshToken.created_at).label("last"))
                          .where(RefreshToken.user_id == user.id, RefreshToken.revoked_at.is_(None), RefreshToken.expires_at > utcnow())
                          .group_by(RefreshToken.family_id).order_by(func.max(RefreshToken.created_at))).all()
        extra = len(live) - (max(1, s.max_devices) - 1)
        if extra > 0:
            old = [row.family_id for row in live[:extra]]
            db.execute(update(RefreshToken).where(RefreshToken.family_id.in_(old), RefreshToken.revoked_at.is_(None)).values(revoked_at=utcnow()))
        user.active_session_id = family_id
    access, expires_in = create_access_token(user.id, user.role.value, family_id)
    raw_refresh = new_opaque_token()
    db.add(RefreshToken(user_id=user.id, token_hash=sha256_hex(raw_refresh), family_id=family_id,
                        expires_at=utcnow() + timedelta(days=s.refresh_token_days),
                        user_agent=(user_agent or "")[:255]))
    user.last_login_at = utcnow()
    db.commit()
    return {"access_token": access, "refresh_token": raw_refresh, "expires_in": expires_in}


def rotate_refresh(db: Session, raw_refresh: str, user_agent: str | None) -> dict:
    """Refresh-token rotation with reuse detection: reusing a revoked token revokes the whole family."""
    token = db.scalar(select(RefreshToken).where(RefreshToken.token_hash == sha256_hex(raw_refresh)).with_for_update())
    invalid = AppError("invalid_refresh", "Session expired. Please sign in again.", 401,
                       "Холболтын хугацаа дууссан. Дахин нэвтэрнэ үү.")
    if token is None:
        raise invalid
    now = utcnow()
    if token.revoked_at is not None:
        if not session_alive(db, token.family_id):
            raise SESSION_REPLACED  # signed out because the account signed in on too many devices (or signed out everywhere)
        db.execute(update(RefreshToken).where(RefreshToken.family_id == token.family_id,
                                              RefreshToken.revoked_at.is_(None)).values(revoked_at=now))
        db.commit()
        log.warning("refresh token reuse detected", extra=log_extra(user_id=str(token.user_id)))
        raise invalid
    if token.expires_at <= now:
        raise invalid
    user = db.get(User, token.user_id)
    if not user or not user.is_active:
        raise invalid
    token.revoked_at = now
    return issue_tokens(db, user, user_agent, family_id=token.family_id)


def revoke_refresh(db: Session, raw_refresh: str) -> None:
    db.execute(update(RefreshToken).where(RefreshToken.token_hash == sha256_hex(raw_refresh),
                                          RefreshToken.revoked_at.is_(None)).values(revoked_at=utcnow()))
    db.commit()


def revoke_all_sessions(db: Session, user_id: uuid.UUID) -> None:
    db.execute(update(RefreshToken).where(RefreshToken.user_id == user_id, RefreshToken.revoked_at.is_(None))
               .values(revoked_at=utcnow()))


_jwk_client: jwt.PyJWKClient | None = None


def verify_google_id_token(id_token: str) -> dict:
    """Verify a Google Sign-In ID token server-side (signature, audience, issuer, expiry)."""
    global _jwk_client
    client_id = get_settings().google_client_id
    if not client_id:
        raise AppError("google_not_configured", "Google sign-in is not configured on this server", 503,
                       "Google-ээр нэвтрэх тохиргоо хийгдээгүй байна")
    if _jwk_client is None:
        _jwk_client = jwt.PyJWKClient("https://www.googleapis.com/oauth2/v3/certs", cache_keys=True)
    try:
        key = _jwk_client.get_signing_key_from_jwt(id_token)
        claims = jwt.decode(id_token, key.key, algorithms=["RS256"], audience=client_id,
                            issuer=["https://accounts.google.com", "accounts.google.com"])
    except jwt.PyJWTError:
        raise AppError("invalid_google_token", "Google sign-in failed", 401, "Google-ээр нэвтрэхэд алдаа гарлаа") from None
    if not claims.get("email") or not claims.get("email_verified"):
        raise AppError("google_email_unverified", "Your Google email is not verified", 401,
                       "Таны Google имэйл баталгаажаагүй байна")
    return claims


def login_with_google(db: Session, claims: dict) -> User:
    sub, email = claims["sub"], claims["email"].lower()
    user = db.scalar(select(User).where(User.google_sub == sub))
    if user is None:
        user = find_user_by_email(db, email)
        if user is not None:
            if not user.email_verified:
                # Nobody proved this address before, so whoever chose the password may not own it. Google has now
                # proved the owner: drop that password and its sign-ins, or a stranger could keep a way in.
                user.password_hash = None
                revoke_all_sessions(db, user.id)
            user.google_sub = sub  # link Google to an existing account with the same verified email
            user.email_verified = True
        else:
            user = User(id=uuid.uuid4(), email=email, google_sub=sub, email_verified=True,
                        full_name=(claims.get("name") or email.split("@")[0])[:120])
            db.add(user)
            db.flush()
            _bootstrap_user(db, user)
    if not user.is_active:
        raise AppError("account_disabled", "This account is disabled", 403, "Энэ бүртгэл идэвхгүй болсон")
    db.commit()
    return user
