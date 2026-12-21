from app.api.v1.phrases import _topic
from app.seed.phrases_data import TOPICS
from app.services import ai_voice_phrases, tts


def test_original_practical_voice_is_served_when_available():
    topic = next(t for t in TOPICS if t["slug"] == "shop")
    en, _, who = topic["sentences"][0]
    old = tts.phrase_key(en, tts.phrase_voice("shop", 0, who))
    card = _topic(topic, {old})["sentences"][0]
    assert card["audio"] == old and card["has_audio"]
    missing = _topic(topic, set())["sentences"][0]
    assert missing["audio"] == old and not missing["has_audio"]


def test_alternate_manifest_is_empty():
    assert not ai_voice_phrases.entries()
