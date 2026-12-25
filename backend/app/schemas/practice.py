import uuid
from decimal import Decimal

from pydantic import BaseModel, Field

from app.models.enums import ProgressStatus


class AnswerIn(BaseModel):
    question_id: uuid.UUID
    key: str | None = Field(default=None, max_length=10)
    text: str | None = Field(default=None, max_length=10000)
    transcript: str | None = Field(default=None, max_length=10000)
    duration_seconds: int | None = Field(default=None, ge=0, le=900)


class ExerciseSubmitIn(BaseModel):
    answers: list[AnswerIn] = Field(min_length=1, max_length=100)
    time_spent_seconds: int = Field(default=0, ge=0, le=7200)
    plays_used: int | None = Field(default=None, ge=0, le=10)


class QuestionResult(BaseModel):
    question_id: uuid.UUID
    is_correct: bool | None
    your_answer: str | None
    correct_answer: str | None
    explanation_en: str | None
    explanation_mn: str | None
    submission_id: uuid.UUID | None = None
    feedback_status: str | None = None
    rubric: dict | None = None
    feedback: dict | None = None  # specific feedback for a wrong answer (see services.answer_feedback)


class QuestionCheckIn(BaseModel):
    key: str | None = Field(default=None, max_length=10)
    text: str | None = Field(default=None, max_length=500)


class ExerciseResult(BaseModel):
    exercise_id: uuid.UUID
    correct: int
    total_objective: int
    score: Decimal | None
    results: list[QuestionResult]
    lesson_status: ProgressStatus
    lesson_score: Decimal | None
    lesson_completed_now: bool
    level_up: str | None = None
    exam_result_id: uuid.UUID | None = None
    focus: dict | None = None        # the cause several wrong answers share (see services.answer_diagnosis)
    improvement: dict | None = None  # what the student got right this time after missing it before
    needs_extra_practice: bool
    next_lesson_id: uuid.UUID | None
