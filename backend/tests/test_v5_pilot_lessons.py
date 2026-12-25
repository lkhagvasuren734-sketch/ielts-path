"""The four pilot lessons keep the V5 rules: nothing recorded is touched, keys stay, and the wording follows the teacher-voice standard."""
import json
import re

import pytest
from sqlalchemy import select

from app.models import Course, Exercise, Lesson, Module
from app.seed.v5_apply import records
from app.seed.v5_pilot_lessons import apply_pilot_lessons, entries, matches

BILINGUAL = {"general-a1", "general-b1"}  # B2 to C2 and IELTS are shown in English only
STOCK = re.compile(r"let's dive|unlock|delve|embark|seamless|game.changer|in today's world|it is important to note|—", re.I)


def new_texts(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for v in value.values():
            yield from new_texts(v)
    elif isinstance(value, list):
        for v in value:
            yield from new_texts(v)


def test_entries_only_change_wording():
    keys = set()
    for e in entries():
        assert "listen" not in e["lesson"]
        assert e["changes"]
        for change in e["changes"].values():
            assert change["old"] != change["new"]
            for text in new_texts(change["new"]):
                assert text.strip() and not STOCK.search(text), text
        key = (e["unit"], e["lesson"], e["kind"], e.get("type"), e.get("heading"), e.get("exercise"), e.get("prompt"))
        assert key not in keys
        keys.add(key)


def test_bilingual_levels_get_mongolian_for_every_new_explanation():
    for e in entries():
        if e["course"] in BILINGUAL:
            for en, mn in (("explanation_en", "explanation_mn"),):
                assert (en in e["changes"]) == (mn in e["changes"]), e
            if e["kind"] == "block" and "body_en" in e["changes"] and e.get("heading") != "Model answer":
                assert "body_mn" in e["changes"], e


def test_unknown_fields_and_changed_option_keys_are_refused():
    base = {"kind": "question", "course": "general-a1", "unit": "u", "lesson": "l", "exercise": "x", "prompt": "p"}
    with pytest.raises(ValueError):
        apply_pilot_lessons(None, [{**base, "changes": {"correct_answer": {"old": None, "new": {}}}}])
    with pytest.raises(ValueError):
        apply_pilot_lessons(None, [{**base, "changes": {"options": {"old": [{"key": "a", "text": "1"}], "new": [{"key": "b", "text": "1"}]}}}])


def snapshot(db):
    """Everything a pilot rewrite must leave alone."""
    out = {}
    for ex in db.scalars(select(Exercise).join(Lesson).join(Module).join(Course).where(
            Module.slug.in_({e["unit"] for e in entries()}))):
        out[ex.id] = (ex.title, ex.audio_transcript, ex.audio_url, ex.data, ex.order_index,
                      ex.passage if ex.audio_transcript else None,
                      [(q.id, q.order_index, q.correct_answer, [o["key"] for o in q.options or []], q.points,
                        q.prompt if ex.audio_transcript else None) for q in ex.questions])
    return out


def test_applies_once_to_the_seeded_lessons(db):
    from app.seed import run as seed_run
    seed_run.run()  # the full seed: the pilots were written against its final text
    before = snapshot(db)
    changed, not_found = apply_pilot_lessons(db)
    db.flush()
    db.expire_all()
    assert not_found == [] and changed == len(entries())
    assert snapshot(db) == before
    assert apply_pilot_lessons(db) == (0, [])


def test_reading_answers_are_still_in_the_rewritten_passages():
    passages = {r["unit"]: r["passage"] for r in records()}
    for entry in entries():
        if "passage" in entry["changes"]:
            passages[entry["unit"]] = entry["changes"]["passage"]["new"]
    assert "called her every Sunday since she left" in passages["present-perfect"]
    assert "bought a monthly pass" in passages["present-perfect"]
    assert "This may suggest that coastal cities are at risk" in passages["c1-hedging"]
    assert "Waiting is itself a decision" in passages["c1-hedging"]
    assert "We are students at an international school" in passages["be-and-basic-sentences"]
    assert "fourteen years old" in passages["be-and-basic-sentences"]


def test_a_text_that_changed_since_the_review_is_left_alone():
    entry = next(e for e in entries() if e["kind"] == "exercise")

    class Row:
        pass

    row = Row()
    for name in entry["changes"]:
        setattr(row, name, "edited by the owner")
    assert not matches(row, entry)
    assert json.dumps(entry)  # entries stay plain JSON
