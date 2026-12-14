"""The "how do I get there" plan shown after sign-up.

General English: from the level the student says they are at to the level they want. The time is computed from the real
lessons of the levels in between (their estimated minutes), the student's daily minutes and five study days a week,
plus about 20% for revision and level exams.
IELTS: the target band is mapped to the English level it normally needs; the same calculation gives the time for the
levels that are still missing, then the IELTS course itself is added, split over the four skills.
"""
import math
from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.models import Course, Lesson, Module, User
from app.models.enums import CEFR_ORDER, Track

STUDY_DAYS = 5
BUFFER = 1.2
# The English level a band usually needs before IELTS practice pays off (our own rule of thumb, not an official table).
BAND_TO_LEVEL = [(5.0, "B1"), (6.0, "B2"), (7.0, "B2"), (8.0, "C1"), (9.0, "C2")]
# Share of IELTS preparation time per skill, by target band (listening, reading, writing, speaking).
IELTS_SPLIT = {"low": (25, 25, 30, 20), "mid": (22, 24, 32, 22), "high": (20, 22, 34, 24)}
LEVEL_FOCUS = {  # what a learner can do at the end of each level (own wording, based on the CEFR descriptors)
    "A0": ("greeting people, giving personal details, and understanding very short, slow, simple sentences",
           "мэндчилгээ, хувийн мэдээлэл хэлэх, маш богино, удаан, энгийн өгүүлбэр ойлгох"),
    "A1": ("simple everyday sentences, introducing yourself, asking and answering basic questions",
           "энгийн өдөр тутмын өгүүлбэр, өөрийгөө танилцуулах, энгийн асуулт асууж хариулах"),
    "A2": ("routine tasks, describing your background, talking about the past and future in simple terms",
           "өдөр тутмын энгийн харилцаа, өөрийн тухай тайлбарлах, өнгөрсөн ба ирээдүйн тухай энгийнээр ярих"),
    "B1": ("the main points of familiar topics, describing experiences and giving short reasons",
           "танил сэдвийн гол санааг ойлгох, туршлага тайлбарлах, шалтгаанаа товч тайлбарлах"),
    "B2": ("complex texts, fluent conversation with native speakers and clear detailed writing",
           "нарийн төвөгтэй текст ойлгох, чөлөөтэй ярилцах, дэлгэрэнгүй бичих"),
    "C1": ("demanding texts, implicit meaning and flexible academic and professional language",
           "хүнд текст, далд утга ойлгох, академик болон мэргэжлийн хэлийг уян хатан хэрэглэх"),
    "C2": ("virtually everything heard or read, with precise and nuanced expression",
           "сонссон, уншсан бараг бүхнийг ойлгож, нарийн утгатайгаар илэрхийлэх"),
}


def _required_level(band: float) -> str:
    for limit, lvl in BAND_TO_LEVEL:
        if band <= limit:
            return lvl
    return "C2"


def _course_stats(db: Session, level: str) -> dict:
    course = db.scalar(select(Course).where(Course.track == Track.general_english, Course.cefr_level == level)
                       .options(selectinload(Course.modules).selectinload(Module.lessons)))
    if course is None:
        return {"level": level, "minutes": 0, "lessons": 0, "units": 0, "topics": [], "unit_titles": []}
    mods = [m for m in sorted(course.modules, key=lambda m: m.order_index) if m.is_published]
    lessons = [l for m in mods for l in m.lessons if l.is_published]
    topics = []
    for m in mods:
        if m.grammar_topic and m.title not in topics:
            topics.append(m.title)
    return {"level": level, "minutes": sum(l.estimated_minutes or 0 for l in lessons), "lessons": len(lessons), "units": len(mods),
            "topics": topics[:8], "unit_titles": [(m.title, m.title_mn) for m in mods[:8]]}


def _duration(days: int) -> dict:
    return {"days": days, "weeks": math.ceil(days / 7), "months": round(days / 30, 1)}


def build(db: Session, user: User) -> dict:
    p = user.profile
    objective = (p.main_objective.value if p and p.main_objective else "general_english")
    daily = p.daily_study_minutes if p else 60
    start = (p.self_reported_level.value if p and p.self_reported_level else "A1")
    is_ielts = objective.startswith("ielts")
    band = float(p.target_band) if is_ielts and p and p.target_band else None
    target = (_required_level(band) if band else None) if is_ielts else ((p.target_level if p else None) or "B2")
    if target is None:
        target = "B2"
    s_i, t_i = CEFR_ORDER.index(start), CEFR_ORDER.index(target)
    levels = CEFR_ORDER[s_i:t_i + 1] if t_i >= s_i else []
    steps = [_course_stats(db, lv) for lv in levels]
    study_minutes = sum(x["minutes"] for x in steps)
    ielts_part = None
    if is_ielts:
        steps_up = max(1, int(round(((band or 6.0) - 4.5) * 2)))
        total_ielts = 12 * 60 + steps_up * 4 * 60
        tier = "low" if (band or 6) < 6 else "mid" if (band or 6) < 7.5 else "high"
        split = dict(zip(("listening", "reading", "writing", "speaking"), IELTS_SPLIT[tier]))
        ielts_part = {"minutes": total_ielts, "split_percent": split,
                      "tests": "IELTS practice tests (all 4 skills) every week, reviewing every mistake"}
        study_minutes += total_ielts
    per_week = max(1, daily * STUDY_DAYS)
    weeks = max(1, math.ceil(study_minutes * BUFFER / per_week)) if study_minutes else 0
    days = weeks * 7
    goal_level = target
    en = (f"Studying {daily} minutes a day, {STUDY_DAYS} days a week, you can reach {goal_level} in about {weeks} weeks "
          f"({round(days / 30, 1)} months). At {goal_level} you can: {LEVEL_FOCUS[goal_level][0]}.") if weeks else \
         f"You are already at {goal_level}. Keep practising and take the level exam to confirm it."
    mn = (f"Та өдөрт {daily} минут, долоо хоногт {STUDY_DAYS} өдөр суралцвал ойролцоогоор {weeks} долоо хоногийн "
          f"({round(days / 30, 1)} сар) дараа {goal_level} түвшинд хүрнэ. {goal_level} түвшинд та: {LEVEL_FOCUS[goal_level][1]}.") if weeks else \
         f"Та аль хэдийн {goal_level} түвшинд байна. Түвшний шалгалт өгч баталгаажуулаарай."
    if is_ielts and band:
        en += f" Then IELTS preparation toward band {band:g}."
        mn += f" Дараа нь IELTS {band:g} оноонд чиглэсэн бэлтгэл."
    return {
        "objective": "ielts" if is_ielts else "general_english", "start_level": start, "target_level": goal_level, "target_band": band,
        "daily_minutes": daily, "study_days_per_week": STUDY_DAYS, "weeks": weeks, "duration": _duration(days) if weeks else None,
        "levels": steps, "ielts": ielts_part, "summary_en": en, "summary_mn": mn,
        "outcome_en": LEVEL_FOCUS[goal_level][0], "outcome_mn": LEVEL_FOCUS[goal_level][1],
        "grammar_topics": steps[-1]["topics"] if steps else [],
    }
