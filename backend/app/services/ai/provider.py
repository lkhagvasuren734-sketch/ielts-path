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


@lru_cache
def _openai_provider():
    from app.services.ai.openai_provider import OpenAIProvider
    s = get_settings()
    return OpenAIProvider(api_key=s.openai_api_key.get_secret_value(), model=s.openai_model, timeout=s.ai_timeout_seconds)


def _build(name: str):
    s = get_settings()
    if name == "anthropic" and s.anthropic_api_key and s.anthropic_api_key.get_secret_value().strip():
        return _anthropic_provider()
    if name == "openai" and s.openai_api_key and s.openai_api_key.get_secret_value().strip():
        return _openai_provider()
    return None


class WithFallback:
    """Main provider first; if it fails (network, API error, bad output) the second one answers. A refusal is not retried."""

    def __init__(self, main, other):
        self.main, self.other = main, other
        self.name = main.name

    def _run(self, fn: str, task):
        try:
            return getattr(self.main, fn)(task)
        except AIFailed:
            return getattr(self.other, fn)(task)

    def writing_feedback(self, task: WritingTask) -> AIResult:
        return self._run("writing_feedback", task)

    def speaking_feedback(self, task: SpeakingTask) -> AIResult:
        return self._run("speaking_feedback", task)


_override: FeedbackProvider | None = None


def set_provider_override(provider: FeedbackProvider | None) -> None:
    """Used by tests to plug in a fake provider."""
    global _override
    _override = provider


def get_provider() -> FeedbackProvider | None:
    if _override is not None:
        return _override
    s = get_settings()
    main = _build(s.ai_provider) if s.ai_provider != "disabled" else None
    if main is None:
        return None
    other = _build(s.ai_fallback_provider) if s.ai_fallback_provider not in ("none", s.ai_provider) else None
    return WithFallback(main, other) if other else main


def ai_enabled() -> bool:
    return get_provider() is not None
