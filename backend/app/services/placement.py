"""Placement assessment (Phase 2). Access helper used by other modules."""
from sqlalchemy.orm import Session

from app.core.errors import not_found
from app.models import Exercise, User


def ensure_assessment_access(db: Session, user: User, ex: Exercise) -> None:
    if ex.assessment is None or not ex.assessment.is_published:
        raise not_found("Assessment")
