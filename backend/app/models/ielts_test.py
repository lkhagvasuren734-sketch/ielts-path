"""Practice IELTS tests (own-written content in the official format) and the attempts students make on them."""
import uuid
from datetime import datetime

from sqlalchemy import Boolean, DateTime, ForeignKey, Index, Integer, LargeBinary, String, Text, UniqueConstraint, func
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base, Timestamps, UUIDPk


class IeltsTest(UUIDPk, Timestamps, Base):
    """One practice test for a single skill. `content` holds the parts and questions, including answer keys,
    so the keys never leave the server until an attempt has been submitted."""
    __tablename__ = "ielts_tests"

    slug: Mapped[str] = mapped_column(String(80), unique=True, nullable=False)
    skill: Mapped[str] = mapped_column(String(20), nullable=False)  # listening, reading, writing, speaking
    title: Mapped[str] = mapped_column(String(160), nullable=False)
    title_mn: Mapped[str | None] = mapped_column(String(160))
    description: Mapped[str | None] = mapped_column(Text)
    description_mn: Mapped[str | None] = mapped_column(Text)
    minutes: Mapped[int] = mapped_column(Integer, nullable=False)
    order_index: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    is_published: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    content: Mapped[dict] = mapped_column(JSONB, nullable=False)

    __table_args__ = (Index("ix_ielts_tests_skill_order", "skill", "order_index"),)


class IeltsTestAttempt(UUIDPk, Base):
    __tablename__ = "ielts_test_attempts"

    user_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    test_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("ielts_tests.id", ondelete="CASCADE"), nullable=False)
    answers: Mapped[dict] = mapped_column(JSONB, nullable=False, default=dict)
    result: Mapped[dict] = mapped_column(JSONB, nullable=False, default=dict)
    band: Mapped[float | None] = mapped_column()  # estimated overall band, 0-9
    seconds_used: Mapped[int | None] = mapped_column(Integer)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    __table_args__ = (Index("ix_ielts_attempts_user_time", "user_id", "created_at"),)


class IeltsAudio(UUIDPk, Base):
    """Synthesised recording (MP3) of one listening part. `script_hash` ties it to the transcript and voices it was made from."""
    __tablename__ = "ielts_audio"

    test_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("ielts_tests.id", ondelete="CASCADE"), nullable=False)
    part_index: Mapped[int] = mapped_column(Integer, nullable=False)
    script_hash: Mapped[str] = mapped_column(String(64), nullable=False)
    data: Mapped[bytes] = mapped_column(LargeBinary, nullable=False)
    voices: Mapped[dict] = mapped_column(JSONB, nullable=False, default=dict)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    __table_args__ = (UniqueConstraint("test_id", "part_index", name="uq_ielts_audio_part"),)


class ExerciseAudio(UUIDPk, Base):
    """Synthesised recording (MP3) of a lesson or level-test listening exercise, made from its `audio_transcript`."""
    __tablename__ = "exercise_audio"

    exercise_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("exercises.id", ondelete="CASCADE"), nullable=False, unique=True)
    script_hash: Mapped[str] = mapped_column(String(64), nullable=False)
    data: Mapped[bytes] = mapped_column(LargeBinary, nullable=False)
    voices: Mapped[dict] = mapped_column(JSONB, nullable=False, default=dict)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
