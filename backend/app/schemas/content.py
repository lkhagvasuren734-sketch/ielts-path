import uuid
from datetime import datetime
from decimal import Decimal

from app.models.enums import (
    CEFRLevel, ContentBlockType, ExerciseType, LessonType, ProgressStatus, QuestionType, Skill, Track,
)
from app.schemas.common import ORMModel


class LessonSummary(ORMModel):
    id: uuid.UUID
    slug: str
    title: str
    title_mn: str | None
    lesson_type: LessonType
    skill: Skill
    order_index: int
    estimated_minutes: int
    is_premium: bool
    # per-student state
    status: ProgressStatus = ProgressStatus.not_started
    best_score: Decimal | None = None
    locked: bool = False
    lock_reason: str | None = None


class ModuleOut(ORMModel):
    id: uuid.UUID
    slug: str
    title: str
    title_mn: str | None
    description: str | None
    description_mn: str | None
    grammar_topic: str | None
    order_index: int
    lessons: list[LessonSummary] = []
    completed_lessons: int = 0


class CourseSummary(ORMModel):
    id: uuid.UUID
    slug: str
    title: str
    title_mn: str | None
    description: str | None
    description_mn: str | None
    track: Track
    cefr_level: CEFRLevel
    order_index: int
    module_count: int = 0
    lesson_count: int = 0
    completed_lessons: int = 0
    level_locked: bool = False
    subscription_locked: bool = False
    estimated_minutes: int = 0


class CourseDetail(CourseSummary):
    modules: list[ModuleOut] = []


class ContentBlockOut(ORMModel):
    id: uuid.UUID
    block_type: ContentBlockType
    order_index: int
    heading: str | None
    body_en: str | None
    body_mn: str | None
    media_url: str | None
    transcript: str | None
    data: dict | None


class QuestionPublic(ORMModel):
    """A question as shown to students: never includes the answer key."""

    id: uuid.UUID
    order_index: int
    question_type: QuestionType
    prompt: str
    prompt_mn: str | None
    options: list | None
    points: int
    min_words: int | None


class ExercisePublic(ORMModel):
    id: uuid.UUID
    title: str
    instructions_en: str | None
    instructions_mn: str | None
    exercise_type: ExerciseType
    skill: Skill
    order_index: int
    audio_url: str | None
    passage: str | None
    max_plays: int | None
    has_audio_transcript: bool = False
    has_audio_file: bool = False
    speed_choice: bool = False
    data: dict | None
    questions: list[QuestionPublic]


class LessonDetail(ORMModel):
    id: uuid.UUID
    slug: str
    title: str
    title_mn: str | None
    summary: str | None
    summary_mn: str | None
    lesson_type: LessonType
    skill: Skill
    estimated_minutes: int
    pass_score: int
    module_id: uuid.UUID
    module_title: str
    module_title_mn: str | None = None
    course_slug: str
    content_blocks: list[ContentBlockOut]
    exercises: list[ExercisePublic]
    status: ProgressStatus
    best_score: Decimal | None
    previous_lesson_id: uuid.UUID | None
    next_lesson_id: uuid.UUID | None


class NotificationOut(ORMModel):
    id: uuid.UUID
    type: str
    title_en: str
    title_mn: str
    body_en: str | None
    body_mn: str | None
    link: str | None
    read_at: datetime | None
    created_at: datetime
