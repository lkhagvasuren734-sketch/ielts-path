import re
import uuid
from datetime import date, datetime
from decimal import Decimal

from pydantic import BaseModel, EmailStr, Field, field_validator

from app.models.enums import CEFRLevel, EntryPath, Language, LearningObjective, Role
from app.schemas.common import ORMModel


class RegisterIn(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)
    full_name: str = Field(min_length=1, max_length=120)
    preferred_language: Language = Language.mn

    @field_validator("password")
    @classmethod
    def strong_enough(cls, v: str) -> str:
        if not re.search(r"[A-Za-z]", v) or not re.search(r"\d", v):
            raise ValueError("Password must contain at least one letter and one number")
        return v

    @field_validator("full_name")
    @classmethod
    def strip_name(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("Name is required")
        return v


class ForgotIn(BaseModel):
    email: EmailStr


class ResetIn(BaseModel):
    token: str = Field(min_length=20, max_length=200)
    password: str = Field(min_length=8, max_length=128)

    @field_validator("password")
    @classmethod
    def strong_enough(cls, v: str) -> str:
        if not re.search(r"[A-Za-z]", v) or not re.search(r"\d", v):
            raise ValueError("Password must contain at least one letter and one number")
        return v


class TokenIn(BaseModel):
    token: str = Field(min_length=20, max_length=200)


class LoginIn(BaseModel):
    email: EmailStr
    password: str = Field(min_length=1, max_length=128)


class GoogleLoginIn(BaseModel):
    id_token: str = Field(min_length=20, max_length=4096)


class RefreshIn(BaseModel):
    refresh_token: str = Field(min_length=20, max_length=200)


class TokenOut(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int


class ProfileOut(ORMModel):
    self_reported_level: CEFRLevel | None
    current_level: CEFRLevel | None
    target_band: Decimal | None
    target_exam_date: date | None
    daily_study_minutes: int
    main_objective: LearningObjective | None
    entry_path: EntryPath | None
    placement_required: bool
    placement_completed_at: datetime | None
    onboarding_completed: bool
    timezone: str
    reminder_time: str | None
    age: int | None = None
    referral_source: str | None = None
    target_level: str | None = None


class AccessOut(BaseModel):
    state: str
    has_premium: bool
    trial_ends_at: datetime | None
    trial_seconds_left: int
    subscription_expires_at: datetime | None
    scopes: list[str] = []


class UserOut(ORMModel):
    id: uuid.UUID
    email: str
    full_name: str
    role: Role
    preferred_language: Language
    email_verified: bool
    trial_started_at: datetime | None
    trial_ends_at: datetime | None
    created_at: datetime


class MeOut(BaseModel):
    user: UserOut
    profile: ProfileOut | None
    access: AccessOut
    has_password: bool
    has_google: bool
    email_enabled: bool = False
    english_only: bool = False
