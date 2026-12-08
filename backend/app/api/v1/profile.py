from fastapi import APIRouter

from app.api.deps import DB, CurrentUser
from app.schemas.auth import MeOut
from app.schemas.profile import ChangeLevelIn, OnboardingIn, ProfileUpdateIn
from app.services import profile as profile_service
from app.services.me import build_me

router = APIRouter(prefix="/profile", tags=["profile"])


@router.post("/onboarding", response_model=MeOut)
def onboarding(data: OnboardingIn, user: CurrentUser, db: DB):
    """Save the initial learning profile and choose Path A (A1/A2) or Path B (B1+, placement required)."""
    profile_service.complete_onboarding(db, user, data)
    db.refresh(user)
    return build_me(db, user)


@router.patch("", response_model=MeOut)
def update_profile(data: ProfileUpdateIn, user: CurrentUser, db: DB):
    p = profile_service.get_or_create_profile(db, user)
    fields = data.model_dump(exclude_unset=True)
    for key in ("full_name", "preferred_language"):
        if key in fields and fields[key] is not None:
            setattr(user, key, fields.pop(key))
        fields.pop(key, None)
    for key, value in fields.items():
        if key == "daily_study_minutes" and value is None:
            continue
        setattr(p, key, value)
    db.commit()
    db.refresh(user)
    return build_me(db, user)


@router.post("/level", response_model=MeOut)
def change_level(data: ChangeLevelIn, user: CurrentUser, db: DB):
    """Change the selected learning level (B1+ requires the placement assessment)."""
    profile_service.change_level(db, user, data.level)
    db.refresh(user)
    return build_me(db, user)
