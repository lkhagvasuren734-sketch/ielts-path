from sqlalchemy.orm import Session

from app.models import User
from app.core.config import get_settings
from app.services import mn_policy
from app.services.access import get_access_state


def build_me(db: Session, user: User) -> dict:
    a = get_access_state(db, user)
    return {
        "user": user,
        "profile": user.profile,
        "access": a.__dict__,
        "has_password": user.password_hash is not None,
        "email_enabled": get_settings().email_enabled,
        "english_only": mn_policy.student_english_only(user),
        "has_google": user.google_sub is not None,
    }
