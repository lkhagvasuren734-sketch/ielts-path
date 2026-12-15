import httpx
from sqlalchemy import select

from app.models import Exercise, ExerciseAudio
from app.services import tts


def test_lesson_audio_generation_and_serving(seeded, db, monkeypatch):
    ex = db.scalar(select(Exercise).where(Exercise.audio_transcript.is_not(None), Exercise.audio_url.is_(None)))
    assert ex is not None
    calls = []

    def handler(req: httpx.Request) -> httpx.Response:
        calls.append(req)
        return httpx.Response(200, json={"audioContent": "SUQz"})

    from pydantic import SecretStr
    from app.core.config import get_settings
    monkeypatch.setattr(get_settings(), "google_tts_api_key", SecretStr("k"))
    if True:
        client = httpx.Client(transport=httpx.MockTransport(handler))
        r = tts.generate_for_lessons(db, client)
        assert r["made"] >= 1 and r["failed"] == 0
        assert db.scalar(select(ExerciseAudio).where(ExerciseAudio.exercise_id == ex.id)) is not None
        again = tts.generate_for_lessons(db, client)
        assert again["made"] == 0 and again["skipped"] >= 1
        st = tts.lesson_status(db)
        assert st["ready"] == st["total"] and st["stale"] == 0
        assert ex.id in tts.exercise_ids_with_audio(db, [ex.id])
