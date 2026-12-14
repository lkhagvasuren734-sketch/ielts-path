import uuid
from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import (
    Boolean, CheckConstraint, Date, DateTime, Float, ForeignKey, Index, Integer, Numeric, String, Text,
    UniqueConstraint, func,
)
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, Timestamps, UUIDPk
from app.models.enums import (
    AIFeedbackTarget, AttemptStatus, CEFRLevel, FeedbackStatus, MediaKind, NotificationType, ProgressStatus,
    Skill, VocabStatus, str_enum,
)

PCT = "BETWEEN 0 AND 100"


def _user_fk() -> Mapped[uuid.UUID]:
    return mapped_column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False)


class AssessmentAttempt(UUIDPk, Timestamps, Base):
    __tablename__ = "assessment_attempts"

    user_id: Mapped[uuid.UUID] = _user_fk()
    assessment_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("assessments.id", ondelete="RESTRICT"), nullable=False
    )
    status: Mapped[AttemptStatus] = mapped_column(
        str_enum(AttemptStatus, "attempt_status"), nullable=False, default=AttemptStatus.in_progress
    )
    started_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    submitted_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    graded_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    result: Mapped["AssessmentResult | None"] = relationship(back_populates="attempt", uselist=False)

    __table_args__ = (Index("ix_assessment_attempts_user", "user_id", "assessment_id", "status"),)


class AssessmentResult(UUIDPk, Base):
    __tablename__ = "assessment_results"

    attempt_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("assessment_attempts.id", ondelete="CASCADE"), nullable=False, unique=True
    )
    user_id: Mapped[uuid.UUID] = _user_fk()
    grammar_score: Mapped[Decimal | None] = mapped_column(Numeric(5, 2))
    writing_score: Mapped[Decimal | None] = mapped_column(Numeric(5, 2))
    listening_score: Mapped[Decimal | None] = mapped_column(Numeric(5, 2))
    reading_score: Mapped[Decimal | None] = mapped_column(Numeric(5, 2))
    speaking_score: Mapped[Decimal | None] = mapped_column(Numeric(5, 2))
    vocabulary_score: Mapped[Decimal | None] = mapped_column(Numeric(5, 2))
    overall_score: Mapped[Decimal] = mapped_column(Numeric(5, 2), nullable=False)
    estimated_cefr: Mapped[CEFRLevel | None] = mapped_column(str_enum(CEFRLevel, "result_cefr"))
    weakest_skill: Mapped[Skill | None] = mapped_column(str_enum(Skill, "result_weakest_skill"))
    report: Mapped[dict] = mapped_column(JSONB, nullable=False, default=dict)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    attempt: Mapped[AssessmentAttempt] = relationship(back_populates="result")

    __table_args__ = (
        Index("ix_assessment_results_user", "user_id", "created_at"),
        CheckConstraint(f"overall_score {PCT}", name="overall_pct"),
    )


class Answer(UUIDPk, Base):
    """Every answer a student submits (lesson exercises and assessments). Drives mistake revision."""

    __tablename__ = "answers"

    user_id: Mapped[uuid.UUID] = _user_fk()
    question_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("questions.id", ondelete="CASCADE"), nullable=False
    )
    attempt_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True), ForeignKey("assessment_attempts.id", ondelete="CASCADE")
    )
    lesson_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True), ForeignKey("lessons.id", ondelete="SET NULL")
    )
    response: Mapped[dict] = mapped_column(JSONB, nullable=False)
    is_correct: Mapped[bool | None] = mapped_column(Boolean)
    score: Mapped[float | None] = mapped_column(Float)
    grammar_tag: Mapped[str | None] = mapped_column(String(80))
    reviewed: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)  # mistake revisited
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    __table_args__ = (
        Index("ix_answers_user_question", "user_id", "question_id"),
        Index("ix_answers_user_mistakes", "user_id", "is_correct", "reviewed"),
        Index("ix_answers_attempt", "attempt_id"),
        UniqueConstraint("attempt_id", "question_id", name="uq_answers_attempt_question"),
    )


class StudentSkillScore(UUIDPk, Base):
    """History of skill measurements. Latest row per (user, skill) = current estimate."""

    __tablename__ = "student_skill_scores"

    user_id: Mapped[uuid.UUID] = _user_fk()
    skill: Mapped[Skill] = mapped_column(str_enum(Skill, "skill_score_skill"), nullable=False)
    score: Mapped[Decimal] = mapped_column(Numeric(5, 2), nullable=False)
    source: Mapped[str] = mapped_column(String(30), nullable=False)  # placement, lesson, reassessment, ai
    source_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True))
    measured_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    __table_args__ = (
        Index("ix_skill_scores_user_skill_time", "user_id", "skill", "measured_at"),
        CheckConstraint(f"score {PCT}", name="score_pct"),
    )


class WritingSubmission(UUIDPk, Timestamps, Base):
    __tablename__ = "writing_submissions"

    user_id: Mapped[uuid.UUID] = _user_fk()
    lesson_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True), ForeignKey("lessons.id", ondelete="SET NULL"))
    question_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True), ForeignKey("questions.id", ondelete="SET NULL"))
    attempt_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True), ForeignKey("assessment_attempts.id", ondelete="CASCADE")
    )
    task_type: Mapped[str] = mapped_column(String(40), nullable=False)  # sentence, paragraph, ielts_task1, ielts_task2, placement
    prompt: Mapped[str] = mapped_column(Text, nullable=False)
    text: Mapped[str] = mapped_column(Text, nullable=False)
    word_count: Mapped[int] = mapped_column(Integer, nullable=False)
    feedback_status: Mapped[FeedbackStatus] = mapped_column(
        str_enum(FeedbackStatus, "writing_feedback_status"), nullable=False, default=FeedbackStatus.pending
    )
    score: Mapped[Decimal | None] = mapped_column(Numeric(5, 2))
    estimated_band: Mapped[Decimal | None] = mapped_column(Numeric(2, 1))

    __table_args__ = (
        Index("ix_writing_user_created", "user_id", "created_at"),
        CheckConstraint("word_count >= 0", name="word_count_nonneg"),
        CheckConstraint(f"score IS NULL OR score {PCT}", name="score_pct"),
    )


class ListeningAttempt(UUIDPk, Base):
    __tablename__ = "listening_attempts"

    user_id: Mapped[uuid.UUID] = _user_fk()
    exercise_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("exercises.id", ondelete="CASCADE"), nullable=False
    )
    lesson_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True), ForeignKey("lessons.id", ondelete="SET NULL"))
    attempt_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True), ForeignKey("assessment_attempts.id", ondelete="CASCADE")
    )
    correct_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    total_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    score: Mapped[Decimal] = mapped_column(Numeric(5, 2), nullable=False, default=0)
    plays_used: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    duration_seconds: Mapped[int | None] = mapped_column(Integer)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    __table_args__ = (
        Index("ix_listening_user_created", "user_id", "created_at"),
        CheckConstraint("correct_count <= total_count", name="correct_le_total"),
    )


class SpeakingAttempt(UUIDPk, Timestamps, Base):
    __tablename__ = "speaking_attempts"

    user_id: Mapped[uuid.UUID] = _user_fk()
    lesson_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True), ForeignKey("lessons.id", ondelete="SET NULL"))
    question_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True), ForeignKey("questions.id", ondelete="SET NULL"))
    part: Mapped[str] = mapped_column(String(30), nullable=False)  # pronunciation, conversation, part1, part2, part3
    prompt: Mapped[str] = mapped_column(Text, nullable=False)
    audio_file_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True), ForeignKey("media_files.id", ondelete="SET NULL")
    )
    transcript: Mapped[str | None] = mapped_column(Text)
    duration_seconds: Mapped[int | None] = mapped_column(Integer)
    feedback_status: Mapped[FeedbackStatus] = mapped_column(
        str_enum(FeedbackStatus, "speaking_feedback_status"), nullable=False, default=FeedbackStatus.pending
    )
    score: Mapped[Decimal | None] = mapped_column(Numeric(5, 2))
    estimated_band: Mapped[Decimal | None] = mapped_column(Numeric(2, 1))

    __table_args__ = (Index("ix_speaking_user_created", "user_id", "created_at"),)


class Vocabulary(UUIDPk, Timestamps, Base):
    __tablename__ = "vocabulary"

    word: Mapped[str] = mapped_column(String(120), nullable=False)
    part_of_speech: Mapped[str] = mapped_column(String(30), nullable=False)
    cefr_level: Mapped[CEFRLevel] = mapped_column(str_enum(CEFRLevel, "vocab_level"), nullable=False)
    definition_en: Mapped[str] = mapped_column(Text, nullable=False)
    definition_mn: Mapped[str | None] = mapped_column(Text)
    example_sentence: Mapped[str | None] = mapped_column(Text)
    example_mn: Mapped[str | None] = mapped_column(Text)
    pronunciation_ipa: Mapped[str | None] = mapped_column(String(120))
    audio_url: Mapped[str | None] = mapped_column(String(500))
    topic: Mapped[str | None] = mapped_column(String(60))
    is_academic: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    module_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True), ForeignKey("modules.id", ondelete="SET NULL"))

    module = relationship("Module")

    __table_args__ = (
        UniqueConstraint("word", "part_of_speech", "cefr_level", name="uq_vocabulary_word_pos"),
        Index("ix_vocabulary_level_topic", "cefr_level", "topic"),
    )


class StudentVocabulary(UUIDPk, Timestamps, Base):
    """Spaced-repetition state (SM-2 style) per student and word."""

    __tablename__ = "student_vocabulary"

    user_id: Mapped[uuid.UUID] = _user_fk()
    vocabulary_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("vocabulary.id", ondelete="CASCADE"), nullable=False
    )
    status: Mapped[VocabStatus] = mapped_column(str_enum(VocabStatus, "vocab_status"), nullable=False, default=VocabStatus.new)
    ease_factor: Mapped[float] = mapped_column(Float, nullable=False, default=2.5)
    interval_days: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    repetitions: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    due_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    last_reviewed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    correct_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    incorrect_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)

    vocabulary: Mapped[Vocabulary] = relationship()

    __table_args__ = (
        UniqueConstraint("user_id", "vocabulary_id", name="uq_student_vocab"),
        Index("ix_student_vocab_due", "user_id", "due_at"),
        CheckConstraint("ease_factor >= 1.3", name="ease_min"),
    )


class DailyLearningPlan(UUIDPk, Timestamps, Base):
    __tablename__ = "daily_learning_plans"

    user_id: Mapped[uuid.UUID] = _user_fk()
    plan_date: Mapped[date] = mapped_column(Date, nullable=False)
    total_minutes: Mapped[int] = mapped_column(Integer, nullable=False)
    # [{"key": "grammar_lesson", "type": "lesson", "lesson_id": "...", "minutes": 15, "title": "...", "completed": false}]
    items: Mapped[list] = mapped_column(JSONB, nullable=False, default=list)
    focus_skills: Mapped[list | None] = mapped_column(JSONB)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    __table_args__ = (UniqueConstraint("user_id", "plan_date", name="uq_daily_plan_user_date"),)


class LessonProgress(UUIDPk, Timestamps, Base):
    __tablename__ = "lesson_progress"

    user_id: Mapped[uuid.UUID] = _user_fk()
    lesson_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("lessons.id", ondelete="CASCADE"), nullable=False
    )
    status: Mapped[ProgressStatus] = mapped_column(
        str_enum(ProgressStatus, "progress_status"), nullable=False, default=ProgressStatus.not_started
    )
    last_score: Mapped[Decimal | None] = mapped_column(Numeric(5, 2))
    best_score: Mapped[Decimal | None] = mapped_column(Numeric(5, 2))
    attempts: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    time_spent_seconds: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    started_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    needs_extra_practice: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)

    __table_args__ = (
        UniqueConstraint("user_id", "lesson_id", name="uq_lesson_progress_user_lesson"),
        Index("ix_lesson_progress_user_status", "user_id", "status"),
    )


class LearningStreak(UUIDPk, Timestamps, Base):
    __tablename__ = "learning_streaks"

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, unique=True
    )
    current_streak: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    longest_streak: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    last_activity_date: Mapped[date | None] = mapped_column(Date)


class LearningActivity(UUIDPk, Base):
    """One row per student per day: minutes studied, items done. Feeds streaks, consistency, weekly reports."""

    __tablename__ = "learning_activity"

    user_id: Mapped[uuid.UUID] = _user_fk()
    activity_date: Mapped[date] = mapped_column(Date, nullable=False)
    minutes: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    lessons_completed: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    questions_answered: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    words_reviewed: Mapped[int] = mapped_column(Integer, nullable=False, default=0)

    __table_args__ = (UniqueConstraint("user_id", "activity_date", name="uq_activity_user_date"),)


class Notification(UUIDPk, Base):
    __tablename__ = "notifications"

    user_id: Mapped[uuid.UUID] = _user_fk()
    type: Mapped[NotificationType] = mapped_column(str_enum(NotificationType, "notification_type"), nullable=False)
    title_en: Mapped[str] = mapped_column(String(200), nullable=False)
    title_mn: Mapped[str] = mapped_column(String(200), nullable=False)
    body_en: Mapped[str | None] = mapped_column(Text)
    body_mn: Mapped[str | None] = mapped_column(Text)
    link: Mapped[str | None] = mapped_column(String(300))
    data: Mapped[dict | None] = mapped_column(JSONB)
    dedupe_key: Mapped[str | None] = mapped_column(String(120))
    read_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    __table_args__ = (
        Index("ix_notifications_user_unread", "user_id", "read_at", "created_at"),
        UniqueConstraint("user_id", "dedupe_key", name="uq_notifications_dedupe"),
    )


class AIFeedback(UUIDPk, Base):
    __tablename__ = "ai_feedback"

    user_id: Mapped[uuid.UUID] = _user_fk()
    target_type: Mapped[AIFeedbackTarget] = mapped_column(str_enum(AIFeedbackTarget, "ai_target"), nullable=False)
    target_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True))
    status: Mapped[FeedbackStatus] = mapped_column(str_enum(FeedbackStatus, "ai_status"), nullable=False)
    provider: Mapped[str] = mapped_column(String(30), nullable=False)
    model: Mapped[str | None] = mapped_column(String(80))
    feedback: Mapped[dict | None] = mapped_column(JSONB)
    estimated_band: Mapped[Decimal | None] = mapped_column(Numeric(2, 1))
    error: Mapped[str | None] = mapped_column(Text)
    input_tokens: Mapped[int | None] = mapped_column(Integer)
    output_tokens: Mapped[int | None] = mapped_column(Integer)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    __table_args__ = (
        Index("ix_ai_feedback_target", "target_type", "target_id"),
        Index("ix_ai_feedback_user", "user_id", "created_at"),
        CheckConstraint("estimated_band IS NULL OR (estimated_band BETWEEN 0 AND 9)", name="band_range"),
    )


class MediaFile(UUIDPk, Base):
    __tablename__ = "media_files"

    owner_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="SET NULL"))
    kind: Mapped[MediaKind] = mapped_column(str_enum(MediaKind, "media_kind"), nullable=False)
    storage_key: Mapped[str] = mapped_column(String(300), nullable=False, unique=True)
    original_name: Mapped[str | None] = mapped_column(String(255))
    content_type: Mapped[str] = mapped_column(String(100), nullable=False)
    size_bytes: Mapped[int] = mapped_column(Integer, nullable=False)
    sha256: Mapped[str] = mapped_column(String(64), nullable=False)
    is_public: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    __table_args__ = (Index("ix_media_owner_kind", "owner_id", "kind"),)


class LevelExamResult(UUIDPk, Base):
    """One finished attempt at a General English level exam: section scores, weak points and the study plan built from them."""

    __tablename__ = "level_exam_results"

    user_id: Mapped[uuid.UUID] = _user_fk()
    course_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("courses.id", ondelete="CASCADE"), nullable=False)
    lesson_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("lessons.id", ondelete="CASCADE"), nullable=False)
    level: Mapped[str] = mapped_column(String(2), nullable=False)
    sections: Mapped[dict] = mapped_column(JSONB, nullable=False)  # {grammar: {score, correct, total}, listening: …, writing: …}
    overall: Mapped[Decimal] = mapped_column(Numeric(5, 2), nullable=False)
    passed: Mapped[bool] = mapped_column(Boolean, nullable=False)
    weak_topics: Mapped[list] = mapped_column(JSONB, nullable=False, default=list)
    plan: Mapped[dict] = mapped_column(JSONB, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    __table_args__ = (
        Index("ix_level_exam_results_user_time", "user_id", "created_at"),
        CheckConstraint(f"overall {PCT}", name="overall_pct"),
    )
