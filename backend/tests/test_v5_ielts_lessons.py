"""The IELTS Practice lessons keep the V5 rules: recordings, prompts and answer keys stay, and the study texts are correct."""
import json
import re
from pathlib import Path

import pytest
from sqlalchemy import select

from app.models import Course, Exercise, Lesson, LessonContent, Module
from app.seed import v5_apply
from app.seed.v5_apply import fingerprints, repair_block
from app.seed.v5_ielts_lessons import add_options, apply_ielts_lessons, check_listening, content
from tests.test_v5_pilot_lessons import STOCK, new_texts

UNITS = ("ielts-listening", "ielts-reading", "ielts-writing", "ielts-speaking")


def test_wording_follows_the_standard():
    data = content()
    texts = [t for e in data["texts"] for c in e["changes"].values() for t in new_texts(c["new"])]
    texts += [t for b in data["new_blocks"] for t in [b["body_en"], *new_texts((b["data"] or {}).get("v5_review_en", ""))] if t]
    assert len(texts) > 80
    for text in texts:
        assert text.strip() and not STOCK.search(text), text


def test_model_essays_meet_the_word_limit():
    models = {b["lesson"]: b["body_en"] for b in content()["new_blocks"] if b["unit"] == "ielts-writing"}
    assert len(models) == 6
    for lesson, text in models.items():
        assert len(text.split()) >= (150 if lesson.startswith("task-1") else 250), lesson


def test_listening_lessons_refuse_everything_but_explanations_and_tips():
    q = {"kind": "question", "unit": "ielts-listening", "lesson": "l", "exercise": "x", "prompt": "p"}
    for field in ("prompt", "options", "correct_answer"):
        with pytest.raises(ValueError):
            check_listening({**q, "changes": {field: {"old": "a", "new": "b"}}})
    with pytest.raises(ValueError):
        check_listening({**q, "kind": "exercise", "changes": {"audio_transcript": {"old": "a", "new": "b"}}})
    with pytest.raises(ValueError):
        check_listening({**q, "kind": "block", "type": "audio", "heading": "h", "changes": {"body_en": {"old": "a", "new": "b"}}})
    with pytest.raises(ValueError):
        add_options([{"key": "a", "text": "1"}], [{"key": "a", "text": "2"}])


def _exercises(db):
    return db.scalars(select(Exercise).join(Lesson).join(Module).join(Course).where(
        Course.slug == "ielts-academic", Module.slug.in_(UNITS))).all()


def strategy_cards(db):
    """The IELTS part of v5_pilot_blocks.json. A fresh seed has other wording than the live site in some general-English units."""
    specs = json.loads(Path(v5_apply.__file__).with_name("v5_pilot_blocks.json").read_text(encoding="utf-8"))
    specs = [s for s in specs if s["unit"] in UNITS]
    assert len(specs) == 13
    for spec in specs:
        block = db.scalars(select(LessonContent).join(Lesson).join(Module).where(
            Module.slug == spec["unit"], Lesson.slug == spec["lesson"], LessonContent.heading == spec["heading"])).one()
        repair_block(block, spec)


def snapshot(db):
    """Everything this batch must leave alone."""
    out = {}
    for ex in _exercises(db):
        out[ex.id] = (ex.title, ex.audio_transcript, ex.audio_url, ex.data, ex.order_index, ex.passage, ex.max_plays,
                      [(q.id, q.order_index, q.prompt, q.correct_answer, q.points,
                        next((o["text"] for o in q.options or [] if o["key"] == (q.correct_answer or {}).get("key")), None)) for q in ex.questions])
        for b in ex.lesson.content_blocks:
            if not (b.data or {}).get("v5_review_en"):
                out[b.id] = (b.block_type, b.heading, b.order_index, b.data, b.media_url, b.transcript)
    return out


def test_applies_once_and_every_answer_is_explained_from_the_source(db):
    from app.models import ExerciseAudio, IeltsAudio, IeltsTest, SpeechClip
    from app.seed import run as seed_run
    seed_run.run()  # the full seed: the texts were written against its final wording
    recorded = next(e for e in _exercises(db) if e.audio_transcript)
    test = db.scalar(select(IeltsTest).where(IeltsTest.skill == "listening").limit(1))
    db.add_all([ExerciseAudio(exercise_id=recorded.id, script_hash="a" * 64, data=b"sentinel", voices={}),
                IeltsAudio(test_id=test.id, part_index=0, script_hash="b" * 64, data=b"sentinel", voices={}),
                SpeechClip(key="c" * 64, kind="phrase", data=b"sentinel")])
    db.flush()
    strategy_cards(db)
    before, audio = snapshot(db), fingerprints(db)

    data = content()
    changed, added, not_found = apply_ielts_lessons(db)
    db.flush()
    db.expire_all()
    assert not_found == []
    assert changed == len(data["texts"]) + len(data["extra_options"]) and added == len(data["new_blocks"])
    after = snapshot(db)
    assert {k: after[k] for k in before} == before
    assert fingerprints(db) == audio
    assert apply_ielts_lessons(db) == (0, 0, [])

    for ex in _exercises(db):
        source = (ex.audio_transcript or ex.passage or "").lower()
        teaching = [b for b in ex.lesson.content_blocks if b.block_type.value in ("tip", "rule")]
        assert teaching, ex.lesson.slug
        for q in ex.questions:
            if q.correct_answer is None:
                assert any((b.data or {}).get("v5_review_en") for b in ex.lesson.content_blocks), ex.lesson.slug
            elif ex.lesson.slug != "tfng":  # the pilot has its own list
                assert q.explanation_en, q.prompt
                for quote in re.findall(r"(?<![A-Za-z])'(.+?)'(?![A-Za-z])", q.explanation_en):
                    assert quote.lower() in source, (q.prompt, quote)


def test_a_card_edited_by_the_owner_is_left_alone(db):
    from app.seed import run as seed_run
    seed_run.run()
    strategy_cards(db)
    apply_ielts_lessons(db)
    db.flush()
    spec = content()["new_blocks"][0]
    lesson = db.scalar(select(Lesson).join(Module).where(Module.slug == spec["unit"], Lesson.slug == spec["lesson"]))
    card = next(b for b in lesson.content_blocks if b.heading == spec["heading"])
    card.body_en = "edited by the owner"
    db.flush()
    changed, added, not_found = apply_ielts_lessons(db)
    assert (changed, added) == (0, 0) and len(not_found) == 1 and card.body_en == "edited by the owner"
