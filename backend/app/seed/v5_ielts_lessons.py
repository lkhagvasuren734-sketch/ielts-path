"""V5 IELTS Practice lessons in the teacher voice described in docs/V5_HUMANISATION_STANDARD.md.

v5_ielts_lessons.json holds three lists:
  texts       rewrites in the v5_pilot_lessons.json format (exact old wording -> new wording)
  extra_options  wrong options added after the existing ones (keys and the right answer stay the same)
  new_blocks  study cards added after a lesson's existing cards; nothing existing is moved
The strategy cards that already had V5 wording are in v5_pilot_blocks.json, which v5_apply runs first.

Listening lessons are allowed here, but only for the explanation of an answer and for a tip card without media. The recording,
its transcript and voices, the prompts and the answer keys are never written.
"""
import json
from collections import defaultdict
from pathlib import Path

from app.seed.v5_pilot_lessons import _check, apply_pilot_lessons, label, matches, rewrite

COURSE = "ielts-academic"
LISTENING_FIELDS = {"question": {"explanation_en"}, "block": {"body_en", "body_mn"}}


def content() -> dict:
    return json.loads(Path(__file__).with_name("v5_ielts_lessons.json").read_text(encoding="utf-8"))


def _find_lesson(db, unit: str, slug: str):
    from sqlalchemy import select

    from app.models import Course, Lesson, Module
    return db.scalar(select(Lesson).join(Module).join(Course).where(
        Course.slug == COURSE, Module.slug == unit, Lesson.slug == slug))


def check_listening(entry: dict) -> None:
    extra = set(entry["changes"]) - LISTENING_FIELDS.get(entry["kind"], set())
    if extra or (entry["kind"] == "block" and entry["type"] != "tip"):
        raise ValueError(f"Not allowed in a listening lesson: {sorted(extra) or entry['type']} in {label(entry)}")


def _listening_rows(lesson, entry: dict) -> list:
    if entry["kind"] == "block":
        return [b for b in lesson.content_blocks if b.block_type.value == "tip" and b.heading == entry["heading"]
                and b.transcript is None and b.media_url is None]
    return [q for e in lesson.exercises if e.title == entry["exercise"] for q in e.questions if q.prompt == entry["prompt"]]


def _apply_listening(db, specs: list[dict]) -> tuple[int, list[str]]:
    by_lesson = defaultdict(list)
    for entry in specs:
        check_listening(entry)
        by_lesson[entry["unit"], entry["lesson"]].append(entry)
    changed, unmatched = 0, []
    for (unit, slug), group in by_lesson.items():
        lesson = _find_lesson(db, unit, slug)
        for entry in group:
            rows = [r for r in _listening_rows(lesson, entry) if matches(r, entry)] if lesson is not None else []
            if len(rows) == 1:
                changed += rewrite(rows[0], entry)
            else:
                unmatched.append(label(entry))
    return changed, unmatched


def add_options(old: list[dict], extra: list[dict]) -> list[dict]:
    """The same options with extra wrong ones at the end, so the key of the right answer still points at the same text."""
    if {o["key"] for o in old} & {o["key"] for o in extra}:
        raise ValueError("An extra option may not reuse a key")
    return [*old, *extra]


def _apply_extra_options(db, specs: list[dict]) -> tuple[int, list[str]]:
    changed, unmatched = 0, []
    for spec in specs:
        lesson = _find_lesson(db, spec["unit"], spec["lesson"])
        questions = [q for e in lesson.exercises if e.title == spec["exercise"] and e.audio_transcript is None and e.audio_url is None
                     for q in e.questions if q.prompt == spec["prompt"]] if lesson is not None else []
        new = add_options(spec["old"], spec["extra"])
        if len(questions) != 1 or questions[0].options not in (spec["old"], new):
            unmatched.append(f"{spec['unit']}/{spec['lesson']}: options of {spec['prompt']}")
        elif questions[0].options != new:
            questions[0].options = new
            changed += 1
    return changed, unmatched


def _add_blocks(db, specs: list[dict]) -> tuple[int, list[str]]:
    from app.models import LessonContent
    from app.models.enums import ContentBlockType

    added, unmatched = 0, []
    for spec in specs:
        name = f"{spec['unit']}/{spec['lesson']}: {spec['heading']}"
        lesson = _find_lesson(db, spec["unit"], spec["lesson"])
        if lesson is None:
            unmatched.append(name)
            continue
        same = [b for b in lesson.content_blocks if b.heading == spec["heading"]]
        if same:
            if len(same) > 1 or same[0].body_en != spec["body_en"] or same[0].data != spec["data"]:
                unmatched.append(name)  # edited after it was added: leave it alone
            continue
        order = max((b.order_index for b in lesson.content_blocks), default=-1) + 1
        lesson.content_blocks.append(LessonContent(block_type=ContentBlockType(spec["type"]), order_index=order, heading=spec["heading"],
                                                   body_en=spec["body_en"], data=spec["data"]))
        added += 1
    return added, unmatched


def apply_ielts_lessons(db) -> tuple[int, int, list[str]]:
    """Returns (texts changed, cards added, labels of entries whose wording was not found)."""
    data = content()
    for entry in data["texts"]:
        _check(entry)
    listening = [e for e in data["texts"] if e["unit"] == "ielts-listening"]
    changed, unmatched = apply_pilot_lessons(db, [e for e in data["texts"] if e["unit"] != "ielts-listening"])
    for count, missing in (_apply_listening(db, listening), _apply_extra_options(db, data["extra_options"])):
        changed += count
        unmatched += missing
    added, missing = _add_blocks(db, data["new_blocks"])
    return changed, added, unmatched + missing
