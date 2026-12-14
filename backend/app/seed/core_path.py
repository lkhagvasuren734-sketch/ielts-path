"""A1 core path: hide the units that overlap with others so the level has 30 modules instead of 39.

Nothing is deleted. The units are unpublished once (guarded by an AppSetting), so an admin can republish any of them
and the seed will not hide it again."""
import logging

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import AppSetting, Course
from app.services.settings_store import set_setting

log = logging.getLogger("seed")

MARKER = "a1_core_path_v1"
# slug -> why it is hidden
A1_HIDDEN = {
    "a1-simple-vs-continuous": "contrast of two units that already have their own lessons (present-simple, present-continuous)",
    "a1-object-pronouns": "covered by a1-possessives and the Everyday English units",
    "a1-imperatives": "covered by a1-ee-requests",
    "a1-ee-dates": "merged into a1-ee-time",
    "a1-ee-prices": "merged into a1-ee-requests",
    "vocab-sport_play": "kept at A2",
    "vocab-transport_weather": "kept at A2",
    "vocab-time_routine": "covered by a1-ee-time",
    "vocab-jobs_describing": "kept at A2",
}


def sync_core_path(db: Session) -> int:
    if db.get(AppSetting, MARKER) is not None:
        return 0
    course = db.scalar(select(Course).where(Course.slug == "general-a1"))
    n = 0
    if course is not None:
        for m in course.modules:
            if m.slug in A1_HIDDEN and m.is_published:
                m.is_published = False
                n += 1
        set_setting(db, MARKER, True, description="A1 overlapping units were unpublished once")
    log.info("a1 core path: %d units hidden", n)
    return n
