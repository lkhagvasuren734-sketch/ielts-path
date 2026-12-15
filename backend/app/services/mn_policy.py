"""From B2 up the general-English lessons are English only: no Mongolian translations, headings or explanations."""
from typing import Any

HIDE_FROM = ("B2", "C1", "C2")


def hides_mn(course) -> bool:
    return course.track.value == "general_english" and course.cefr_level.value in HIDE_FROM


def scrub(obj: Any) -> Any:
    """Copy of `obj` (dicts, lists, pydantic models, ORM-free) with every Mongolian field emptied."""
    if hasattr(obj, "model_dump"):
        obj = obj.model_dump(mode="json")
    if isinstance(obj, dict):
        return {k: (None if (k == "mn" or k.endswith("_mn")) and isinstance(v, (str, type(None))) else scrub(v)) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [scrub(v) for v in obj]
    return obj
