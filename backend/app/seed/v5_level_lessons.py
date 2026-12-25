"""A0 to B2 lessons in the approved teacher voice (docs/V5_HUMANISATION_STANDARD.md).

Each file lists the reviewed old and new wording in the format of v5_pilot_lessons.json, and the same guarded updater writes
it. The entries were reviewed against the corrected text, so they run after v5_corrections.
"""
import json
from pathlib import Path

from app.seed.v5_pilot_lessons import apply_pilot_lessons

FILES = ("v5_lessons_a0.json", "v5_lessons_a1.json", "v5_lessons_a2.json", "v5_lessons_words.json",
         "v5_lessons_b1.json", "v5_lessons_b2.json")


def entries() -> list[dict]:
    return [e for name in FILES for e in json.loads(Path(__file__).with_name(name).read_text(encoding="utf-8"))]


def apply_level_lessons(db) -> tuple[int, list[str]]:
    """Returns (rows changed, labels of entries whose wording was not found)."""
    return apply_pilot_lessons(db, entries())
