from datetime import date
from typing import Literal
from decimal import Decimal
from zoneinfo import ZoneInfo

from pydantic import BaseModel, Field, field_validator

from app.models.enums import CEFRLevel, Language, LearningObjective


def _valid_band(v: Decimal | None) -> Decimal | None:
    if v is None:
        return v
    if v < 1 or v > 9 or (v * 2) % 1 != 0:
        raise ValueError("Target band must be between 1.0 and 9.0 in steps of 0.5")
    return v


class OnboardingIn(BaseModel):
    self_reported_level: CEFRLevel
    target_band: Decimal | None = Field(default=None)
    target_exam_date: date | None = None
    daily_study_minutes: int = Field(ge=10, le=300)
    main_objective: LearningObjective
    full_name: str | None = Field(default=None, min_length=1, max_length=120)
    age: int | None = Field(default=None, ge=5, le=99)
    referral_source: Literal["facebook", "instagram", "internet", "friend", "ads", "other"] | None = None
    target_level: CEFRLevel | None = None  # general English: the level the student wants to reach

    @field_validator("target_band")
    @classmethod
    def band(cls, v: Decimal | None) -> Decimal | None:
        return _valid_band(v)

    @field_validator("target_exam_date")
    @classmethod
    def future_date(cls, v: date | None) -> date | None:
        if v is not None and v < date.today():
            raise ValueError("Exam date cannot be in the past")
        return v


class ProfileUpdateIn(BaseModel):
    full_name: str | None = Field(default=None, min_length=1, max_length=120)
    preferred_language: Language | None = None
    target_band: Decimal | None = None
    target_exam_date: date | None = None
    daily_study_minutes: int | None = Field(default=None, ge=10, le=300)
    main_objective: LearningObjective | None = None
    reminder_time: str | None = Field(default=None, pattern=r"^[0-2][0-9]:[0-5][0-9]$")
    timezone: str | None = Field(default=None, max_length=64)

    @field_validator("timezone")
    @classmethod
    def known_timezone(cls, v: str | None) -> str | None:
        if v is not None:
            try:
                ZoneInfo(v)
            except (KeyError, ValueError, OSError):
                raise ValueError("Unknown timezone") from None
        return v

    @field_validator("target_band")
    @classmethod
    def band(cls, v: Decimal | None) -> Decimal | None:
        return _valid_band(v)


class ChangeLevelIn(BaseModel):
    level: CEFRLevel
