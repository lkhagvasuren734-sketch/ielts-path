from sqlalchemy.orm import Session

from app.models import User
from app.services.access import get_access_state


def build_me(db: Session, user: User) -> dict:
    a = get_access_state(db, user)
    return {
        "user": user,
        "profile": user.profile,
        "access": a.__dict__,
        "has_password": user.password_hash is not None,
        "has_google": user.google_sub is not None,
    }
