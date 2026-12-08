"""AI feedback provider abstraction.

`get_provider()` returns the configured provider or None when AI is disabled / not configured, in which
case callers keep the automatic rubric. Only the backend ever sees the API key.
"""
from dataclasses import dataclass
from functools import lru_cache
from typing import Protocol

from pydantic import BaseModel

from app.core.config import get_settings


class AIRefused(Exception):
    """The model declined to answer (after server-side fallbacks)."""


class AIFailed(Exception):
    """Transport/API/parsing failure. The message is safe to store (no secrets)."""


@dataclass
class AIResult:
    data: BaseModel
    model: str
    input_tokens: int | None
    output_tokens: int | None


@dataclass
class WritingTask:
    task_type: str           # sentence, paragraph, ielts_task1, ielts_task2, placement
    prompt: str
    text: str
    word_count: int
    min_words: int | None
    learner_level: str | None
    target_band: float | None


@dataclass
class SpeakingTask:
    part: str                # lesson, part1, part2, part3
    prompt: str
    transcript: str
    duration_seconds: int | None
    learner_level: str | None
    target_band: float | None


class FeedbackProvider(Protocol):
    name: str

    def writing_feedback(self, task: WritingTask) -> AIResult: ...

    def speaking_feedback(self, task: SpeakingTask) -> AIResult: ...


@lru_cache
def _anthropic_provider():
    from app.services.ai.anthropic_provider import AnthropicProvider
    s = get_settings()
    return AnthropicProvider(api_key=s.anthropic_api_key.get_secret_value(), model=s.anthropic_model,
                             effort=s.ai_effort, timeout=s.ai_timeout_seconds)


_override: FeedbackProvider | None = None


def set_provider_override(provider: FeedbackProvider | None) -> None:
    """Used by tests to plug in a fake provider."""
    global _override
    _override = provider


def get_provider() -> FeedbackProvider | None:
    if _override is not None:
        return _override
    s = get_settings()
    if s.ai_provider == "anthropic" and s.anthropic_api_key and s.anthropic_api_key.get_secret_value().strip():
        return _anthropic_provider()
    return None


def ai_enabled() -> bool:
    return get_provider() is not None
