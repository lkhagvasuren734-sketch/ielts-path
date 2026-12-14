from enum import StrEnum

from sqlalchemy import Enum as SAEnum


def str_enum(enum_cls: type[StrEnum], name: str) -> SAEnum:
    """Store enums as VARCHAR + CHECK constraint (easier to evolve than native PG enums)."""
    return SAEnum(
        enum_cls,
        name=name,
        native_enum=False,
        create_constraint=True,
        length=40,
        values_callable=lambda e: [m.value for m in e],
        validate_strings=True,
    )


class Role(StrEnum):
    student = "student"
    admin = "admin"


class Language(StrEnum):
    mn = "mn"
    en = "en"


class CEFRLevel(StrEnum):
    A0 = "A0"  # shown to students as "Pre-A1 Beginner"
    A1 = "A1"
    A2 = "A2"
    B1 = "B1"
    B2 = "B2"
    C1 = "C1"
    C2 = "C2"


CEFR_ORDER = [lvl.value for lvl in CEFRLevel]


class LearningObjective(StrEnum):
    ielts_academic = "ielts_academic"
    ielts_general = "ielts_general"
    general_english = "general_english"
    study_abroad = "study_abroad"
    work = "work"
    travel = "travel"


class EntryPath(StrEnum):
    foundation = "foundation"  # Path A: A1/A2, start immediately
    assessment = "assessment"  # Path B: B1+, placement test required


class Skill(StrEnum):
    grammar = "grammar"
    vocabulary = "vocabulary"
    reading = "reading"
    writing = "writing"
    listening = "listening"
    speaking = "speaking"


class Track(StrEnum):
    general_english = "general_english"
    ielts_academic = "ielts_academic"


class LessonType(StrEnum):
    grammar_explanation = "grammar_explanation"
    grammar_exercises = "grammar_exercises"
    writing = "writing"
    listening = "listening"
    speaking = "speaking"
    revision = "revision"
    reading = "reading"
    vocabulary = "vocabulary"


class ContentBlockType(StrEnum):
    text = "text"
    rule = "rule"
    example = "example"
    common_mistake = "common_mistake"
    tip = "tip"
    audio = "audio"
    image = "image"
    video = "video"
    passage = "passage"
    task_prompt = "task_prompt"
    cue_card = "cue_card"
    vocabulary_list = "vocabulary_list"


class ExerciseType(StrEnum):
    multiple_choice = "multiple_choice"
    sentence_completion = "sentence_completion"
    error_correction = "error_correction"
    sentence_transformation = "sentence_transformation"
    fill_blank = "fill_blank"
    listening_comprehension = "listening_comprehension"
    reading_comprehension = "reading_comprehension"
    writing_task = "writing_task"
    speaking_task = "speaking_task"
    vocabulary_practice = "vocabulary_practice"
    mixed_review = "mixed_review"


class QuestionType(StrEnum):
    mcq = "mcq"
    gap_fill = "gap_fill"
    error_correction = "error_correction"
    transformation = "transformation"
    true_false_not_given = "true_false_not_given"
    yes_no_not_given = "yes_no_not_given"
    matching = "matching"
    short_answer = "short_answer"
    open_writing = "open_writing"
    open_speaking = "open_speaking"


class AssessmentKind(StrEnum):
    placement = "placement"
    module_revision = "module_revision"
    reassessment = "reassessment"
    ielts_practice = "ielts_practice"


class AttemptStatus(StrEnum):
    in_progress = "in_progress"
    submitted = "submitted"
    graded = "graded"
    abandoned = "abandoned"


class ProgressStatus(StrEnum):
    not_started = "not_started"
    in_progress = "in_progress"
    completed = "completed"


class SubscriptionStatus(StrEnum):
    pending = "pending"
    active = "active"
    expired = "expired"
    cancelled = "cancelled"


class PaymentStatus(StrEnum):
    pending = "pending"
    paid = "paid"
    failed = "failed"
    expired = "expired"
    cancelled = "cancelled"
    refunded = "refunded"


class FeedbackStatus(StrEnum):
    pending = "pending"
    ready = "ready"
    failed = "failed"
    unavailable = "unavailable"  # AI provider not configured


class VocabStatus(StrEnum):
    new = "new"
    learning = "learning"
    review = "review"
    mastered = "mastered"


class NotificationType(StrEnum):
    trial_started = "trial_started"
    trial_expiring = "trial_expiring"
    trial_expired = "trial_expired"
    payment_pending = "payment_pending"
    payment_success = "payment_success"
    payment_failed = "payment_failed"
    subscription_expiring = "subscription_expiring"
    subscription_expired = "subscription_expired"
    daily_reminder = "daily_reminder"
    weekly_report = "weekly_report"
    assessment_ready = "assessment_ready"
    feedback_ready = "feedback_ready"
    system = "system"


class AIFeedbackTarget(StrEnum):
    writing_submission = "writing_submission"
    speaking_attempt = "speaking_attempt"
    answer = "answer"
    recommendation = "recommendation"


class MediaKind(StrEnum):
    audio = "audio"
    image = "image"
    document = "document"
    speaking_submission = "speaking_submission"
