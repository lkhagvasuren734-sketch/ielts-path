"""Structured feedback shapes returned by the AI provider.

These are the exact JSON shapes the model is asked to produce (via structured outputs) and that the
frontend renders. Values are clamped/rounded after parsing because schema-level numeric bounds are
not enforced by every structured-output backend.
"""
from typing import Literal

from pydantic import BaseModel

WritingCriterionName = Literal["task_response", "coherence_cohesion", "lexical_resource", "grammatical_range_accuracy"]
SpeakingCriterionName = Literal["fluency_coherence", "lexical_resource", "grammatical_range_accuracy", "pronunciation"]


class Criterion(BaseModel):
    name: str
    band: float
    comment_en: str
    comment_mn: str


class Correction(BaseModel):
    original: str  # an exact excerpt from the learner's own text
    corrected: str
    explanation_en: str
    explanation_mn: str
    kind: Literal["error", "improvement", "uncertain"] = "error"  # a real error, a stylistic improvement, or a doubtful judgement
    why_mn: str = ""  # Mongolian: why Mongolian speakers typically make this mistake (empty when it is not a typical one)
    practice_en: str = ""  # one short new practice task on the same point, in a different context


class WritingCriterion(Criterion):
    name: WritingCriterionName


class SpeakingCriterion(Criterion):
    name: SpeakingCriterionName


class WritingFeedback(BaseModel):
    estimated_band: float
    cefr_estimate: Literal["A1", "A2", "B1", "B2", "C1", "C2"]
    summary_en: str
    summary_mn: str
    criteria: list[WritingCriterion]
    strengths_en: list[str]
    strengths_mn: list[str]
    corrections: list[Correction]
    next_steps_en: list[str]
    next_steps_mn: list[str]
    improved_version: str


class SpeakingFeedback(BaseModel):
    estimated_band: float
    cefr_estimate: Literal["A1", "A2", "B1", "B2", "C1", "C2"]
    summary_en: str
    summary_mn: str
    criteria: list[SpeakingCriterion]
    strengths_en: list[str]
    strengths_mn: list[str]
    corrections: list[Correction]
    useful_phrases: list[str]
    next_steps_en: list[str]
    next_steps_mn: list[str]


def round_band(value: float) -> float:
    """IELTS bands go in half steps from 0 to 9."""
    return max(0.0, min(9.0, round(float(value) * 2) / 2))
