import uuid
from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import (
    Boolean, CheckConstraint, Date, DateTime, ForeignKey, Index, Integer, Numeric, String, Text, func,
)
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, Timestamps, UUIDPk
from app.models.enums import (
    CEFRLevel, EntryPath, Language, LearningObjective, Role, str_enum,
)


class User(UUIDPk, Timestamps, Base):
    __tablename__ = "users"

    email: Mapped[str] = mapped_column(String(320), nullable=False)
    password_hash: Mapped[str | None] = mapped_column(String(255))
    google_sub: Mapped[str | None] = mapped_column(String(255), unique=True)
    full_name: Mapped[str] = mapped_column(String(120), nullable=False, default="")
    role: Mapped[Role] = mapped_column(str_enum(Role, "user_role"), nullable=False, default=Role.student)
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    email_verified: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    preferred_language: Mapped[Language] = mapped_column(
        str_enum(Language, "ui_language"), nullable=False, default=Language.mn
    )
    trial_started_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    trial_ends_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    last_login_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    # One device at a time: the refresh-token family of the newest sign-in. Older sessions are signed out.
    active_session_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True))

    profile: Mapped["UserProfile | None"] = relationship(back_populates="user", uselist=False)

    __table_args__ = (
        # Case-insensitive unique email
        Index("uq_users_email_lower", func.lower(email), unique=True),
        Index("ix_users_role", "role"),
        CheckConstraint("password_hash IS NOT NULL OR google_sub IS NOT NULL", name="has_login_method"),
    )


class RefreshToken(UUIDPk, Base):
    __tablename__ = "refresh_tokens"

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True
    )
    token_hash: Mapped[str] = mapped_column(String(64), nullable=False, unique=True)
    family_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), nullable=False, index=True)
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    revoked_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    user_agent: Mapped[str | None] = mapped_column(String(255))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)


class UserProfile(UUIDPk, Timestamps, Base):
    __tablename__ = "user_profiles"

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, unique=True
    )
    self_reported_level: Mapped[CEFRLevel | None] = mapped_column(str_enum(CEFRLevel, "cefr_self"))
    current_level: Mapped[CEFRLevel | None] = mapped_column(str_enum(CEFRLevel, "cefr_current"))
    target_band: Mapped[Decimal | None] = mapped_column(Numeric(2, 1))
    target_exam_date: Mapped[date | None] = mapped_column(Date)
    daily_study_minutes: Mapped[int] = mapped_column(Integer, nullable=False, default=60)
    main_objective: Mapped[LearningObjective | None] = mapped_column(
        str_enum(LearningObjective, "learning_objective")
    )
    entry_path: Mapped[EntryPath | None] = mapped_column(str_enum(EntryPath, "entry_path"))
    placement_required: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    placement_completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    onboarding_completed: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    timezone: Mapped[str] = mapped_column(String(64), nullable=False, default="Asia/Ulaanbaatar")
    reminder_time: Mapped[str | None] = mapped_column(String(5))  # "HH:MM" local time
    bio: Mapped[str | None] = mapped_column(Text)
    age: Mapped[int | None] = mapped_column(Integer)
    referral_source: Mapped[str | None] = mapped_column(String(20))  # facebook, instagram, internet, friend, ads, other
    target_level: Mapped[str | None] = mapped_column(String(2))  # CEFR level the student wants to reach (general English)

    user: Mapped[User] = relationship(back_populates="profile")

    __table_args__ = (
        CheckConstraint("target_band IS NULL OR (target_band >= 1 AND target_band <= 9)", name="target_band_range"),
        CheckConstraint("daily_study_minutes BETWEEN 10 AND 300", name="daily_minutes_range"),
        CheckConstraint("age IS NULL OR age BETWEEN 5 AND 99", name="age_range"),
        CheckConstraint("reminder_time IS NULL OR reminder_time ~ '^[0-2][0-9]:[0-5][0-9]$'", name="reminder_time_fmt"),
    )


class AppSetting(Base):
    """Admin-editable runtime settings (trial length, feature flags, ...)."""

    __tablename__ = "app_settings"

    key: Mapped[str] = mapped_column(String(80), primary_key=True)
    value: Mapped[dict] = mapped_column(  # stored as JSONB {"value": ...}
        JSONB, nullable=False
    )
    description: Mapped[str | None] = mapped_column(String(255))
    updated_by: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="SET NULL")
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False
    )
