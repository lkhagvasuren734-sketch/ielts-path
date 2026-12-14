from sqlalchemy.orm import Session

from app.core.errors import AppError
from app.models import User, UserProfile
from app.models.enums import CEFRLevel, EntryPath
from app.schemas.profile import OnboardingIn

FOUNDATION_LEVELS = {CEFRLevel.A0, CEFRLevel.A1, CEFRLevel.A2}


def get_or_create_profile(db: Session, user: User) -> UserProfile:
    if user.profile is None:
        p = UserProfile(user_id=user.id)
        db.add(p)
        db.flush()
        db.refresh(user)
    return user.profile


def complete_onboarding(db: Session, user: User, data: OnboardingIn) -> UserProfile:
    p = get_or_create_profile(db, user)
    p.self_reported_level = data.self_reported_level
    p.target_band = data.target_band
    p.target_exam_date = data.target_exam_date
    p.daily_study_minutes = data.daily_study_minutes
    p.main_objective = data.main_objective
    p.age, p.referral_source = data.age, data.referral_source
    p.target_level = data.target_level.value if data.target_level else None
    if data.full_name:
        user.full_name = data.full_name.strip()
    if data.self_reported_level in FOUNDATION_LEVELS:
        # Path A: start learning immediately, placement test optional.
        p.entry_path = EntryPath.foundation
        p.placement_required = False
        p.current_level = data.self_reported_level
    else:
        # Path B: B1+ must take the short placement assessment first.
        p.entry_path = EntryPath.assessment
        p.placement_required = p.placement_completed_at is None
        if p.placement_completed_at is None:
            p.current_level = None
    p.onboarding_completed = True
    db.commit()
    return p


def change_level(db: Session, user: User, level: CEFRLevel) -> UserProfile:
    """Path A students may change their level freely within Pre-A1, A1 and A2.
    Moving up to B1+ requires the placement assessment (the level is then set by the result)."""
    p = get_or_create_profile(db, user)
    if not p.onboarding_completed:
        raise AppError("onboarding_required", "Complete your learning profile first", 409,
                       "Эхлээд суралцах профайлаа бөглөнө үү")
    p.self_reported_level = level
    if level in FOUNDATION_LEVELS:
        p.entry_path = EntryPath.foundation
        p.current_level = level
        p.placement_required = False
    else:
        p.entry_path = EntryPath.assessment
        if p.placement_completed_at is None:
            p.placement_required = True
            p.current_level = None
    db.commit()
    return p
