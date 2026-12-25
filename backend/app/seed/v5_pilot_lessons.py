"""V5 pilot lessons: four units rewritten in the teacher voice described in docs/V5_HUMANISATION_STANDARD.md.

v5_pilot_lessons.json lists every change with the exact old and new wording. An entry is applied only when the row still
holds the old wording (or already holds the new one); anything else is reported and left alone. Listening lessons, exercises
with a recording, media blocks and answer keys are never written.
"""
import json
from collections import defaultdict
from pathlib import Path

from app.seed.v5_names import aligned

ALLOWED = {
    "block": {"heading", "body_en", "body_mn", "data"},
    "exercise": {"instructions_en", "instructions_mn", "passage"},
    "question": {"prompt", "prompt_mn", "options", "explanation_en", "explanation_mn"},
}


def entries() -> list[dict]:
    return json.loads(Path(__file__).with_name("v5_pilot_lessons.json").read_text(encoding="utf-8"))


def label(entry: dict) -> str:
    name = entry.get("heading") or entry.get("type")
    if entry["kind"] != "block":
        name = entry["exercise"] + (f" / {entry['prompt'][:60]}" if "prompt" in entry else "")
    return f"{entry['unit']}/{entry['lesson']}: {name}"


def _check(entry: dict) -> None:
    extra = set(entry["changes"]) - ALLOWED[entry["kind"]]
    if extra:
        raise ValueError(f"Field not allowed in a pilot rewrite: {sorted(extra)} in {label(entry)}")
    options = entry["changes"].get("options")
    if options and [o["key"] for o in options["old"]] != [o["key"] for o in options["new"]]:
        raise ValueError("Option keys must stay the same: " + label(entry))


def by_key(value):
    """Options in the order of their keys, because v5_option_order.py may have moved them. Any other value as it is."""
    if isinstance(value, list) and value and all(isinstance(o, dict) and "key" in o for o in value):
        return sorted(value, key=lambda o: o["key"])
    return value


def is_known(value, change: dict) -> bool:
    """The reviewed old wording, the new one, or the old one as the live site stores it: another character name (v5_names.py)
    or an earlier translation, listed under "also". The order of options does not matter."""
    value, old = by_key(value), by_key(change["old"])
    return value in (old, by_key(change["new"]), *map(by_key, change.get("also", []))) or aligned(value) == old


def matches(row, entry: dict) -> bool:
    """True when every field still has its reviewed old wording or already has the new one.

    A unit's objectives were generated from its headings, so their later lines differ between databases. Such an entry
    names the first generated line, and that line is enough to know nobody has edited the block by hand.
    """
    if "generated" in entry and (row.body_en or "").split("\n")[0] == entry["generated"]:
        return True
    return all(is_known(getattr(row, name), change) for name, change in entry["changes"].items())


def rewrite(row, entry: dict) -> bool:
    changed = False
    for name, change in entry["changes"].items():
        if by_key(getattr(row, name)) != by_key(change["new"]):
            setattr(row, name, change["new"])
            changed = True
    return changed


def _candidates(lesson, entry: dict) -> list:
    if entry["kind"] == "block":
        headings = {entry["heading"], entry["changes"].get("heading", {}).get("new", entry["heading"])}
        return [b for b in lesson.content_blocks if b.block_type.value == entry["type"] and b.heading in headings
                and b.transcript is None and b.media_url is None]
    silent = [e for e in lesson.exercises if e.title == entry["exercise"] and e.audio_transcript is None and e.audio_url is None]
    if entry["kind"] == "exercise":
        return silent
    prompts = {entry["prompt"], entry["changes"].get("prompt", {}).get("new", entry["prompt"])}
    return [q for e in silent for q in e.questions if q.prompt in prompts or aligned(q.prompt) == entry["prompt"]]


def apply_pilot_lessons(db, specs: list[dict] | None = None) -> tuple[int, list[str]]:
    """Returns (rows changed, labels of entries whose wording was not found)."""
    from sqlalchemy import select

    from app.models import Course, Lesson, Module

    by_lesson = defaultdict(list)
    for entry in entries() if specs is None else specs:
        _check(entry)
        by_lesson[entry["course"], entry["unit"], entry["lesson"]].append(entry)
    changed, unmatched = 0, []
    for (course, unit, slug), group in by_lesson.items():
        lesson = db.scalar(select(Lesson).join(Module).join(Course).where(
            Course.slug == course, Module.slug == unit, Lesson.slug == slug))
        if lesson is not None and lesson.skill.value == "listening":
            raise ValueError(f"Listening lessons are locked: {unit}/{slug}")
        for entry in group:
            rows = [r for r in _candidates(lesson, entry) if matches(r, entry)] if lesson is not None else []
            if len(rows) == 1:
                changed += rewrite(rows[0], entry)
            else:
                unmatched.append(label(entry))
    return changed, unmatched
