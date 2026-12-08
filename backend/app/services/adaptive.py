"""Adaptive learning core: CEFR estimation and skill focus weights.

Weights decide how much study time each skill gets. Weaker skills get more time, but every skill keeps
a minimum share so all four skills keep developing.
"""
from app.models.enums import CEFRLevel

CEFR_THRESHOLDS = [(20, CEFRLevel.A1), (35, CEFRLevel.A2), (55, CEFRLevel.B1), (72, CEFRLevel.B2), (88, CEFRLevel.C1)]
MIN_SHARE = 0.10  # every skill gets at least 10% of study time


def estimate_cefr(overall: float) -> CEFRLevel:
    for limit, level in CEFR_THRESHOLDS:
        if overall < limit:
            return level
    return CEFRLevel.C2


def focus_weights(scores: dict[str, float | None], skills: list[str] | None = None) -> dict[str, float]:
    """Return a share of study time per skill (sums to 1). Unknown scores count as average (60)."""
    skills = skills or ["grammar", "vocabulary", "writing", "listening", "speaking", "reading"]
    need = {s: max(5.0, 100.0 - (scores.get(s) if scores.get(s) is not None else 60.0)) for s in skills}
    total = sum(need.values())
    raw = {s: v / total for s, v in need.items()}
    free = 1 - MIN_SHARE * len(skills)
    weights = {s: MIN_SHARE + free * raw[s] for s in skills}
    return {s: round(w, 3) for s, w in weights.items()}


def weakest(scores: dict[str, float | None]) -> str | None:
    known = {k: v for k, v in scores.items() if v is not None}
    return min(known, key=known.get) if known else None
