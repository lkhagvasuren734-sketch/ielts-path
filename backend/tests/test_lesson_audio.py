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


def test_inline_speakers_are_split_and_gendered():
    t = "Teacher: Good morning! What is your name? Boy: Good morning. I am Temuulen. Teacher: Nice to meet you, Temuulen."
    turns = tts.parse_script(t)
    assert [s for s, _ in turns] == ["Teacher", "Boy", "Teacher"]
    assert all(":" not in b[:12] and "Teacher" not in b and "Boy" not in b for _, b in turns)
    v = tts.voice_map({}, turns)
    assert v["Teacher"] in tts.FEMALE_VOICES and v["Boy"] in tts.MALE_VOICES


def test_script_with_spelled_name_and_monologue():
    turns = tts.parse_script("Woman: What is your name? Man: Tom. T-O-M. Woman: Welcome, Tom.")
    assert [s for s, _ in turns] == ["Woman", "Man", "Woman"] and "T-O-M." in turns[1][1]
    assert tts.parse_script("Hi, I'm Bolor. I am a nurse.") == [("", "Hi, I'm Bolor. I am a nurse.")]
    assert [s for s, _ in tts.parse_script("Recording 1. Woman: Hi.\nMan: Hello.")] == ["Woman", "Man"]



def test_speed_choice_only_a0_to_b1(seeded, db):
    from app.models import Course
    got = {c.slug: tts.speed_choice(c) for c in db.scalars(select(Course)).all()}
    for lvl in ("a0", "a1", "a2", "b1"):
        assert got[f"general-{lvl}"] is True
    for lvl in ("b2", "c1", "c2"):
        assert got[f"general-{lvl}"] is False
    assert got["ielts-academic"] is False


def test_beginner_audio_batch_only_fills_a0_and_a1(seeded, db, monkeypatch):
    from pydantic import SecretStr
    from app.core.config import get_settings

    monkeypatch.setattr(get_settings(), "google_tts_api_key", SecretStr("k"))
    client = httpx.Client(transport=httpx.MockTransport(lambda req: httpx.Response(200, json={"audioContent": "SUQz"})))
    before = tts.lesson_status(db)["by_level"]
    expected = sum(before[level]["total"] for level in tts.BEGINNER_LEVELS)
    assert expected > 0
    result = tts.generate_for_lessons(db, client, levels=tts.BEGINNER_LEVELS)
    assert result == {"made": expected, "skipped": 0, "failed": 0}
    after = tts.lesson_status(db)["by_level"]
    for level, counts in after.items():
        if level in tts.BEGINNER_LEVELS:
            assert counts["ready"] == counts["total"]
        else:
            assert counts == before[level]
    exercise_ids = set(db.scalars(select(ExerciseAudio.exercise_id)).all())
    assert exercise_ids
    assert all(tts.general_lesson_level(ex) in tts.BEGINNER_LEVELS
               for ex in db.scalars(select(Exercise).where(Exercise.id.in_(exercise_ids))).all())
    assert tts.generate_for_lessons(db, client, levels=tts.BEGINNER_LEVELS) == {"made": 0, "skipped": expected, "failed": 0}


def test_intermediate_audio_batch_only_fills_a2_and_b1(seeded, db, monkeypatch):
    from pydantic import SecretStr
    from app.core.config import get_settings

    monkeypatch.setattr(get_settings(), "google_tts_api_key", SecretStr("k"))
    client = httpx.Client(transport=httpx.MockTransport(lambda req: httpx.Response(200, json={"audioContent": "SUQz"})))
    before = tts.lesson_status(db)["by_level"]
    expected = sum(before[level]["total"] for level in tts.INTERMEDIATE_LEVELS)
    assert expected > 0
    result = tts.generate_for_lessons(db, client, levels=tts.INTERMEDIATE_LEVELS)
    assert result == {"made": expected, "skipped": 0, "failed": 0}
    after = tts.lesson_status(db)["by_level"]
    for level, counts in after.items():
        if level in tts.INTERMEDIATE_LEVELS:
            assert counts["ready"] == counts["total"]
        else:
            assert counts == before[level]
    exercise_ids = set(db.scalars(select(ExerciseAudio.exercise_id)).all())
    assert exercise_ids
    assert all(tts.general_lesson_level(ex) in tts.INTERMEDIATE_LEVELS
               for ex in db.scalars(select(Exercise).where(Exercise.id.in_(exercise_ids))).all())
    assert tts.generate_for_lessons(db, client, levels=tts.INTERMEDIATE_LEVELS) == {"made": 0, "skipped": expected, "failed": 0}


def test_upper_audio_batch_only_fills_b2_and_c1(seeded, db, monkeypatch):
    from pydantic import SecretStr
    from app.core.config import get_settings

    monkeypatch.setattr(get_settings(), "google_tts_api_key", SecretStr("k"))
    client = httpx.Client(transport=httpx.MockTransport(lambda req: httpx.Response(200, json={"audioContent": "SUQz"})))
    before = tts.lesson_status(db)["by_level"]
    expected = sum(before[level]["total"] for level in tts.UPPER_LEVELS)
    assert expected > 0
    result = tts.generate_for_lessons(db, client, levels=tts.UPPER_LEVELS)
    assert result == {"made": expected, "skipped": 0, "failed": 0}
    after = tts.lesson_status(db)["by_level"]
    for level, counts in after.items():
        if level in tts.UPPER_LEVELS:
            assert counts["ready"] == counts["total"]
        else:
            assert counts == before[level]
    exercise_ids = set(db.scalars(select(ExerciseAudio.exercise_id)).all())
    assert exercise_ids
    assert all(tts.general_lesson_level(ex) in tts.UPPER_LEVELS
               for ex in db.scalars(select(Exercise).where(Exercise.id.in_(exercise_ids))).all())
    assert tts.generate_for_lessons(db, client, levels=tts.UPPER_LEVELS) == {"made": 0, "skipped": expected, "failed": 0}
