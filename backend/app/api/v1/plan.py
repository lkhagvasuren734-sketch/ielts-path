"""Daily study plan and weekly progress report."""
from fastapi import APIRouter, Query
from pydantic import BaseModel, Field

from app.api.deps import DB, CurrentUser, PremiumUser
from app.services import goal_plan, personalisation, reports, study_plan
from app.api.english_only import EnglishOnlyRoute

router = APIRouter(route_class=EnglishOnlyRoute, tags=["plan"])


class PlanIn(BaseModel):
    minutes: int | None = Field(default=None, ge=study_plan.MIN_MINUTES, le=study_plan.MAX_MINUTES)
    save_as_default: bool = False


class ItemIn(BaseModel):
    completed: bool = True


@router.get("/plan/today")
def plan_today(user: PremiumUser, db: DB) -> dict:
    """Today's personalised plan. Created on first request of the (local) day."""
    return study_plan.today(db, user)


@router.put("/plan/today")
def plan_rebuild(data: PlanIn, user: PremiumUser, db: DB) -> dict:
    """Rebuild today's plan for a different number of minutes (optionally saving it as the daily goal)."""
    return study_plan.rebuild(db, user, data.minutes, data.save_as_default)


@router.post("/plan/today/items/{key}")
def plan_item(key: str, data: ItemIn, user: PremiumUser, db: DB) -> dict:
    return study_plan.set_item(db, user, key, data.completed)


@router.get("/reports/weekly")
def weekly_report(user: CurrentUser, db: DB, weeks_ago: int = Query(0, ge=0, le=12)) -> dict:
    return reports.weekly(db, user, weeks_ago)


@router.get("/plan/goal")
def goal(user: CurrentUser, db: DB) -> dict:
    """The level-up plan: how long it takes to reach the student's goal, and what to focus on."""
    return goal_plan.build(db, user)


@router.get("/plan/profile")
def skill_profile(user: CurrentUser, db: DB) -> dict:
    """Skill scores, ranked learning priorities and each skill's share of the daily plan."""
    return personalisation.summary(db, user)
