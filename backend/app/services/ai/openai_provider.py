"""OpenAI-based writing and speaking feedback (plain HTTPS, JSON mode, parsed into the same pydantic schemas).

The key comes from OPENAI_API_KEY (Render env only). The prompt is the same one the Claude provider uses."""
import json
import logging

import httpx

from app.core.logging import log_extra
from app.services.ai.anthropic_provider import SYSTEM, _level_line, keep_real_quotes
from app.services.ai.provider import AIFailed, AIRefused, AIResult, SpeakingTask, WritingTask
from app.services.ai.schemas import SpeakingFeedback, WritingFeedback

log = logging.getLogger("app.ai")

URL = "https://api.openai.com/v1/chat/completions"
MAX_TOKENS = 12000


class OpenAIProvider:
    name = "openai"

    def __init__(self, api_key: str, model: str, timeout: float, client: httpx.Client | None = None):
        self.key = api_key
        self.model = model
        self.client = client or httpx.Client(timeout=timeout)

    def _call(self, kind: str, user_content: str, schema):
        spec = json.dumps(schema.model_json_schema())
        messages = [{"role": "system", "content": SYSTEM + "\n\nReply with one JSON object only, valid for this JSON Schema:\n" + spec},
                    {"role": "user", "content": user_content}]
        body = {"model": self.model, "messages": messages, "response_format": {"type": "json_object"}, "max_completion_tokens": MAX_TOKENS}
        try:
            r = self.client.post(URL, json=body, headers={"Authorization": f"Bearer {self.key}"})
        except httpx.HTTPError as e:
            log.warning("OpenAI connection failed", extra=log_extra(kind=kind))
            raise AIFailed("provider_unreachable") from e
        if r.status_code != 200:
            log.warning("OpenAI request failed", extra=log_extra(kind=kind, status=r.status_code))
            raise AIFailed(f"provider_error_{r.status_code}")
        try:
            data = r.json()
            choice = data["choices"][0]
            if choice["message"].get("refusal"):
                raise AIRefused("declined")
            if choice.get("finish_reason") == "length":
                raise AIFailed("incomplete_response")
            parsed = schema.model_validate_json(choice["message"]["content"])
        except (AIRefused, AIFailed):
            raise
        except Exception as e:
            log.exception("OpenAI response could not be parsed", extra=log_extra(kind=kind))
            raise AIFailed("invalid_response") from e
        usage = data.get("usage") or {}
        return AIResult(data=parsed, model=data.get("model", self.model), input_tokens=usage.get("prompt_tokens"), output_tokens=usage.get("completion_tokens"))

    def writing_feedback(self, task: WritingTask) -> AIResult:
        ielts = task.task_type.startswith("ielts")
        content = f"""Give feedback on this writing.

Task type: {task.task_type}{' (IELTS Writing)' if ielts else ' (course practice task, still use IELTS criteria)'}
{_level_line(task.learner_level, task.target_band)}
Required length: {task.min_words or 'not specified'} words. Actual length: {task.word_count} words.

<task_prompt>
{task.prompt}
</task_prompt>

<learner_text>
{task.text}
</learner_text>

For `improved_version`, rewrite the learner's text at about half a band to one band higher than their
current level, keeping their ideas, so they can see a realistic next step."""
        result = self._call("writing", content, WritingFeedback)
        keep_real_quotes(result.data, task.text)
        return result

    def speaking_feedback(self, task: SpeakingTask) -> AIResult:
        content = f"""Give feedback on this spoken answer.

Speaking part: {task.part}
{_level_line(task.learner_level, task.target_band)}
Speaking time: {task.duration_seconds or 'unknown'} seconds.

The answer was captured by the browser's speech recognition, so you only see a transcript. Missing
punctuation and odd words may be recognition errors rather than the learner's. Do not judge pronunciation from the transcript alone: omit the pronunciation criterion and explain in the summary that acoustic pronunciation and fluency cannot be assessed. The estimate is provisional and text-based; do not penalise recogniser errors.

<question>
{task.prompt}
</question>

<transcript>
{task.transcript}
</transcript>

For `useful_phrases`, give 4 to 6 natural phrases the learner could use in a better answer to this question."""
        result = self._call("speaking", content, SpeakingFeedback)
        keep_real_quotes(result.data, task.transcript)
        return result
