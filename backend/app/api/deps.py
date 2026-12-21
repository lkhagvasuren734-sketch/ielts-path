import uuid
from typing import Annotated

import jwt
from fastapi import Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.core.errors import AppError, forbidden, subscription_required
from app.core.security import decode_access_token
from app.db.session import get_db
from app.models import User
from app.models.enums import Role
from app.services.access import get_access_state

bearer = HTTPBearer(auto_error=False)
DB = Annotated[Session, Depends(get_db)]


def _unauthorized(msg: str = "Not authenticated") -> AppError:
    return AppError("unauthorized", msg, 401, "Нэвтрэх шаардлагатай")


def get_current_user(request: Request, db: DB, creds: Annotated[HTTPAuthorizationCredentials | None, Depends(bearer)]) -> User:
    if creds is None or creds.scheme.lower() != "bearer":
        raise _unauthorized()
    try:
        payload = decode_access_token(creds.credentials)
        user_id = uuid.UUID(payload["sub"])
    except (jwt.PyJWTError, ValueError, KeyError):
        raise _unauthorized("Invalid or expired token") from None
    user = db.get(User, user_id)
    if not user or not user.is_active:
        raise _unauthorized("Account not found or disabled")
    sid = payload.get("sid")
    if sid and user.role != Role.admin and not _session_alive(db, sid):
        raise AppError("session_replaced", "This account was signed in on too many devices. Please sign in again.", 401,
                       "Таны хаягаар өөр төхөөрөмж дээр нэвтэрсэн тул энэ холболт хаагдлаа. Дахин нэвтэрнэ үү.")
    from app.services import mn_policy
    request.state.english_only = mn_policy.student_english_only(user)  # read by EnglishOnlyRoute
    return user


def _session_alive(db: Session, sid: str) -> bool:
    from app.services.auth import session_alive
    try:
        return session_alive(db, uuid.UUID(sid))
    except ValueError:
        return False


CurrentUser = Annotated[User, Depends(get_current_user)]


def require_admin(user: CurrentUser) -> User:
    if user.role != Role.admin:
        raise forbidden()
    return user


AdminUser = Annotated[User, Depends(require_admin)]


def require_premium(user: CurrentUser, db: DB) -> User:
    if not get_access_state(db, user).has_premium:
        raise subscription_required()
    return user


PremiumUser = Annotated[User, Depends(require_premium)]
