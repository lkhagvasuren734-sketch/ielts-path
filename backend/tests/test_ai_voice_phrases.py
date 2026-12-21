from app.api.v1.phrases import _topic
from app.seed.phrases_data import TOPICS
from app.services import ai_voice_phrases, tts


def test_original_voice_is_preferred_and_imported_ai_voice_is_fallback():
    topic = next(t for t in TOPICS if t["slug"] == "shop")
    en, _, who = topic["sentences"][0]
    old = tts.phrase_key(en, tts.phrase_voice("shop", 0, who))
    new = ai_voice_phrases.entries()[("shop", 0)]["key"]
    assert old != new
    assert _topic(topic, {old}, set())["sentences"][0]["audio"] == old
    student_card = _topic(topic, {old}, {new})["sentences"][0]
    assert student_card["audio"] == old and student_card["has_audio"]
    fallback = _topic(topic, set(), {new})["sentences"][0]
    assert fallback["audio"] == new and fallback["has_audio"]
    missing = _topic(topic, set(), set())["sentences"][0]
    assert missing["audio"] == old and not missing["has_audio"]


def test_ai_voice_manifest_matches_course_text_and_uses_unique_keys():
    rows = ai_voice_phrases.entries()
    assert len(rows) >= 110
    assert len({s["key"] for s in rows.values()}) == len(rows)
    for (slug, i), s in rows.items():
        topic = next(t for t in TOPICS if t["slug"] == slug)
        assert s["text"] == topic["sentences"][i][0]
        assert ai_voice_phrases.URL.fullmatch(s["url"])
