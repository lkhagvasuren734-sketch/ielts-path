"""English-only rule, enforced on the server (the Mongolian text is never sent, so it cannot be un-hidden in the browser).

  A0-A2   bilingual instructions, explanations, feedback; translation available
  B1      English instructions with bilingual support for explanations and feedback; translation available
  B2-C2   English only: no Mongolian instructions, explanations, feedback or translations
  IELTS   English only for everybody

The student's level decides, so a B2+ student also gets the English-only version of the A0-B1 lessons they revise. A lesson of a B2+
course is English-only for every student. Admins always see both languages (they edit the content). Billing, account, notification and
admin endpoints are not touched: payment and account instructions stay in Mongolian."""
from typing import Any

HIDE_FROM = ("B2", "C1", "C2")
ENGLISH_ONLY_PATHS = ("/ielts-tests",)


def hides_mn(course) -> bool:
    if course.track.value == "ielts_academic" or course.track.value.startswith("ielts"):
        return True
    return course.track.value == "general_english" and course.cefr_level.value in HIDE_FROM


def student_english_only(user) -> bool:
    """True for a student whose current level is B2 or higher (never for an admin)."""
    if user is None or getattr(user.role, "value", user.role) == "admin":
        return False
    profile = user.profile
    level = getattr(profile.current_level, "value", profile.current_level) if profile else None
    return level in HIDE_FROM


def path_english_only(path: str, api_prefix: str = "/api/v1") -> bool:
    rest = path[len(api_prefix):] if path.startswith(api_prefix) else path
    return any(rest.startswith(p) for p in ENGLISH_ONLY_PATHS)


def scrub(obj: Any) -> Any:
    """Copy of `obj` (dicts, lists, pydantic models, ORM-free) with every Mongolian field emptied."""
    if hasattr(obj, "model_dump"):
        obj = obj.model_dump(mode="json")
    if isinstance(obj, dict):
        return {k: (None if (k == "mn" or k.endswith("_mn")) and isinstance(v, (str, type(None))) else scrub(v)) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [scrub(v) for v in obj]
    return obj
