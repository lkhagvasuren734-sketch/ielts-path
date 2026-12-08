"""Current skill estimates (latest measurement per skill)."""
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models import StudentSkillScore
from app.models.enums import Skill

ALL_SKILLS = [s.value for s in Skill]


def latest_skill_scores(db: Session, user_id) -> dict[str, float | None]:
    sub = (select(StudentSkillScore.skill, StudentSkillScore.score,
                  func.row_number().over(partition_by=StudentSkillScore.skill,
                                         order_by=StudentSkillScore.measured_at.desc()).label("rn"))
           .where(StudentSkillScore.user_id == user_id).subquery())
    rows = db.execute(select(sub.c.skill, sub.c.score).where(sub.c.rn == 1)).all()
    out: dict[str, float | None] = {s: None for s in ALL_SKILLS}
    for skill, score in rows:
        out[skill.value if hasattr(skill, "value") else skill] = float(score)
    return out
