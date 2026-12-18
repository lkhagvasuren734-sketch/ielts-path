"""Personalised learning priorities.

Turns a student's skill scores (grammar, vocabulary, reading, listening, writing, speaking) into a ranked
list of priorities. The same ranking drives the daily plan, so the weakest skills get more activities and
more minutes and strong skills only a maintenance share.
"""
from sqlalchemy.orm import Session

from app.models import User
from app.services import adaptive, learning_engine

SKILLS = ["grammar", "vocabulary", "reading", "listening", "writing", "speaking"]
PRIORITY_BELOW = 70      # a skill under this score can be a priority
STRONG_FROM = 75         # at or above: "strong", kept ticking over only
MAX_PRIORITIES = 3
LABEL_MN = {"grammar": "Дүрэм", "vocabulary": "Үгсийн сан", "reading": "Унших", "writing": "Бичих",
            "listening": "Сонсох", "speaking": "Ярих"}


def status(score: float | None) -> str:
    if score is None:
        return "unmeasured"
    if score < 60:
        return "priority"
    if score < STRONG_FROM:
        return "developing"
    return "strong"


def priorities(scores: dict[str, float | None], limit: int = MAX_PRIORITIES) -> list[str]:
    """The weakest skills, weakest first. A skill never measured counts as a candidate (we assume 60) but
    ranks behind measured weak skills; skills at or above PRIORITY_BELOW are not priorities."""
    cands = []
    for s in SKILLS:
        v = scores.get(s)
        if v is None:
            cands.append((60.0 + 0.5, s))      # just behind a measured 60
        elif v < PRIORITY_BELOW:
            cands.append((v, s))
    cands.sort()
    return [s for _, s in cands[:limit]]


def summary(db: Session, user: User) -> dict:
    scores = learning_engine.skill_profile(db, user)
    weights = adaptive.focus_weights(scores, SKILLS)
    prio = priorities(scores)
    minutes = user.profile.daily_study_minutes if user.profile else 60
    rows = []
    for s in SKILLS:
        v = scores.get(s)
        rows.append({"skill": s, "label_mn": LABEL_MN[s], "score": None if v is None else round(v),
                     "status": status(v), "priority": prio.index(s) + 1 if s in prio else None,
                     "share": weights[s], "minutes": round(minutes * weights[s])})
    rows.sort(key=lambda r: (r["priority"] is None, r["priority"] or 0, r["score"] if r["score"] is not None else 101))
    measured = sum(1 for s in SKILLS if scores.get(s) is not None)
    return {"measured": measured, "total": len(SKILLS), "priorities": prio, "skills": rows,
            "daily_minutes": minutes, "balanced": not prio}
