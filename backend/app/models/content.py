import uuid

from sqlalchemy import (
    Boolean, CheckConstraint, ForeignKey, Index, Integer, String, Text, UniqueConstraint,
)
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, Timestamps, UUIDPk
from app.models.enums import (
    AssessmentKind, CEFRLevel, ContentBlockType, ExerciseType, LessonType, QuestionType, Skill, Track, str_enum,
)


class Course(UUIDPk, Timestamps, Base):
    __tablename__ = "courses"

    slug: Mapped[str] = mapped_column(String(80), nullable=False, unique=True)
    title: Mapped[str] = mapped_column(String(160), nullable=False)
    title_mn: Mapped[str | None] = mapped_column(String(160))
    description: Mapped[str | None] = mapped_column(Text)
    description_mn: Mapped[str | None] = mapped_column(Text)
    track: Mapped[Track] = mapped_column(str_enum(Track, "course_track"), nullable=False)
    cefr_level: Mapped[CEFRLevel] = mapped_column(str_enum(CEFRLevel, "course_level"), nullable=False)
    order_index: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    is_published: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)

    modules: Mapped[list["Module"]] = relationship(
        back_populates="course", order_by="Module.order_index", cascade="all, delete-orphan"
    )

    __table_args__ = (Index("ix_courses_track_level", "track", "cefr_level", "order_index"),)


class Module(UUIDPk, Timestamps, Base):
    __tablename__ = "modules"

    course_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("courses.id", ondelete="CASCADE"), nullable=False
    )
    slug: Mapped[str] = mapped_column(String(80), nullable=False)
    title: Mapped[str] = mapped_column(String(160), nullable=False)
    title_mn: Mapped[str | None] = mapped_column(String(160))
    description: Mapped[str | None] = mapped_column(Text)
    description_mn: Mapped[str | None] = mapped_column(Text)
    grammar_topic: Mapped[str | None] = mapped_column(String(80))  # tag used by adaptive engine
    order_index: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    is_published: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)

    course: Mapped[Course] = relationship(back_populates="modules")
    lessons: Mapped[list["Lesson"]] = relationship(
        back_populates="module", order_by="Lesson.order_index", cascade="all, delete-orphan"
    )

    __table_args__ = (
        UniqueConstraint("course_id", "slug", name="uq_modules_course_slug"),
        Index("ix_modules_course_order", "course_id", "order_index"),
    )


class Lesson(UUIDPk, Timestamps, Base):
    __tablename__ = "lessons"

    module_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("modules.id", ondelete="CASCADE"), nullable=False
    )
    slug: Mapped[str] = mapped_column(String(80), nullable=False)
    title: Mapped[str] = mapped_column(String(160), nullable=False)
    title_mn: Mapped[str | None] = mapped_column(String(160))
    summary: Mapped[str | None] = mapped_column(Text)
    summary_mn: Mapped[str | None] = mapped_column(Text)
    lesson_type: Mapped[LessonType] = mapped_column(str_enum(LessonType, "lesson_type"), nullable=False)
    skill: Mapped[Skill] = mapped_column(str_enum(Skill, "lesson_skill"), nullable=False)
    order_index: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    estimated_minutes: Mapped[int] = mapped_column(Integer, nullable=False, default=15)
    is_premium: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    is_published: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    pass_score: Mapped[int] = mapped_column(Integer, nullable=False, default=70)

    module: Mapped[Module] = relationship(back_populates="lessons")
    content_blocks: Mapped[list["LessonContent"]] = relationship(
        back_populates="lesson", order_by="LessonContent.order_index", cascade="all, delete-orphan"
    )
    exercises: Mapped[list["Exercise"]] = relationship(
        back_populates="lesson", order_by="Exercise.order_index", cascade="all, delete-orphan"
    )

    __table_args__ = (
        UniqueConstraint("module_id", "slug", name="uq_lessons_module_slug"),
        Index("ix_lessons_module_order", "module_id", "order_index"),
        Index("ix_lessons_skill", "skill"),
        CheckConstraint("estimated_minutes BETWEEN 1 AND 180", name="minutes_range"),
        CheckConstraint("pass_score BETWEEN 0 AND 100", name="pass_score_range"),
    )


class LessonContent(UUIDPk, Timestamps, Base):
    __tablename__ = "lesson_content"

    lesson_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("lessons.id", ondelete="CASCADE"), nullable=False
    )
    block_type: Mapped[ContentBlockType] = mapped_column(
        str_enum(ContentBlockType, "content_block_type"), nullable=False
    )
    order_index: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    heading: Mapped[str | None] = mapped_column(String(200))
    body_en: Mapped[str | None] = mapped_column(Text)
    body_mn: Mapped[str | None] = mapped_column(Text)
    media_url: Mapped[str | None] = mapped_column(String(500))
    transcript: Mapped[str | None] = mapped_column(Text)
    data: Mapped[dict | None] = mapped_column(JSONB)

    lesson: Mapped[Lesson] = relationship(back_populates="content_blocks")

    __table_args__ = (Index("ix_lesson_content_lesson_order", "lesson_id", "order_index"),)


class Assessment(UUIDPk, Timestamps, Base):
    __tablename__ = "assessments"

    slug: Mapped[str] = mapped_column(String(80), nullable=False, unique=True)
    title: Mapped[str] = mapped_column(String(160), nullable=False)
    title_mn: Mapped[str | None] = mapped_column(String(160))
    description: Mapped[str | None] = mapped_column(Text)
    description_mn: Mapped[str | None] = mapped_column(Text)
    kind: Mapped[AssessmentKind] = mapped_column(str_enum(AssessmentKind, "assessment_kind"), nullable=False)
    module_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True), ForeignKey("modules.id", ondelete="SET NULL")
    )
    time_limit_minutes: Mapped[int | None] = mapped_column(Integer)
    is_published: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)

    exercises: Mapped[list["Exercise"]] = relationship(
        back_populates="assessment", order_by="Exercise.order_index", cascade="all, delete-orphan"
    )


class Exercise(UUIDPk, Timestamps, Base):
    __tablename__ = "exercises"

    lesson_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True), ForeignKey("lessons.id", ondelete="CASCADE")
    )
    assessment_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True), ForeignKey("assessments.id", ondelete="CASCADE")
    )
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    instructions_en: Mapped[str | None] = mapped_column(Text)
    instructions_mn: Mapped[str | None] = mapped_column(Text)
    exercise_type: Mapped[ExerciseType] = mapped_column(str_enum(ExerciseType, "exercise_type"), nullable=False)
    skill: Mapped[Skill] = mapped_column(str_enum(Skill, "exercise_skill"), nullable=False)
    order_index: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    audio_url: Mapped[str | None] = mapped_column(String(500))
    audio_transcript: Mapped[str | None] = mapped_column(Text)  # also used for TTS fallback
    passage: Mapped[str | None] = mapped_column(Text)
    max_plays: Mapped[int | None] = mapped_column(Integer)
    data: Mapped[dict | None] = mapped_column(JSONB)
    # Level exams come in several versions; each exercise belongs to one version (None = not versioned).
    variant: Mapped[int | None] = mapped_column(Integer)

    lesson: Mapped[Lesson | None] = relationship(back_populates="exercises")
    assessment: Mapped[Assessment | None] = relationship(back_populates="exercises")
    questions: Mapped[list["Question"]] = relationship(
        back_populates="exercise", order_by="Question.order_index", cascade="all, delete-orphan"
    )

    __table_args__ = (
        CheckConstraint(
            "(lesson_id IS NOT NULL)::int + (assessment_id IS NOT NULL)::int = 1", name="one_parent"
        ),
        Index("ix_exercises_lesson", "lesson_id", "order_index"),
        Index("ix_exercises_assessment", "assessment_id", "order_index"),
    )


class Question(UUIDPk, Timestamps, Base):
    __tablename__ = "questions"

    exercise_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("exercises.id", ondelete="CASCADE"), nullable=False
    )
    order_index: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    question_type: Mapped[QuestionType] = mapped_column(str_enum(QuestionType, "question_type"), nullable=False)
    prompt: Mapped[str] = mapped_column(Text, nullable=False)
    prompt_mn: Mapped[str | None] = mapped_column(Text)
    options: Mapped[list | None] = mapped_column(JSONB)  # [{"key": "a", "text": "..."}]
    # Never sent to students before they answer.
    correct_answer: Mapped[dict | None] = mapped_column(JSONB)  # {"key": "b"} or {"accepted": ["went", ...]}
    explanation_en: Mapped[str | None] = mapped_column(Text)
    explanation_mn: Mapped[str | None] = mapped_column(Text)
    grammar_tag: Mapped[str | None] = mapped_column(String(80), index=True)
    difficulty: Mapped[int] = mapped_column(Integer, nullable=False, default=2)
    points: Mapped[int] = mapped_column(Integer, nullable=False, default=1)
    min_words: Mapped[int | None] = mapped_column(Integer)

    exercise: Mapped[Exercise] = relationship(back_populates="questions")

    __table_args__ = (
        Index("ix_questions_exercise_order", "exercise_id", "order_index"),
        CheckConstraint("difficulty BETWEEN 1 AND 5", name="difficulty_range"),
        CheckConstraint("points > 0", name="points_positive"),
    )
