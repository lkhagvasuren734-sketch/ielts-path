"""BORO, the AI study helper, and its admin settings."""
import uuid
from typing import Annotated, Literal

from fastapi import APIRouter
from pydantic import BaseModel, Field, StringConstraints

from app.api.deps import DB, AdminUser, CurrentUser
from app.core.rate_limit import limiter, rate_limited
from app.services import admin as admin_svc
from app.services import boro

router = APIRouter(tags=["boro"])

PER_MINUTE = 6


class AskIn(BaseModel):
    question: Annotated[str, StringConstraints(strip_whitespace=True, min_length=2, max_length=boro.MAX_QUESTION)]
    lesson_id: uuid.UUID | None = None
    lang: Literal["mn", "en"] = "mn"


class SettingsIn(BaseModel):
    mode: Literal["off", "admin", "members"] | None = None
    model: Literal["claude-sonnet-5-6", "claude-haiku-5-5"] | None = None
    daily_limit: int | None = Field(default=None, ge=1, le=100)
    monthly_budget_usd: int | None = Field(default=None, ge=1, le=1000)


@router.get("/boro")
def boro_status(user: CurrentUser, db: DB) -> dict:
    return boro.status(db, user)


@router.post("/boro/ask")
def ask(data: AskIn, user: CurrentUser, db: DB) -> dict:
    if not limiter.hit(f"boro-minute:{user.id}", PER_MINUTE, 60):
        raise rate_limited()
    return boro.ask(db, user, data.question, data.lesson_id, data.lang)


@router.delete("/boro/messages")
def clear(user: CurrentUser, db: DB) -> dict:
    boro.clear(db, user)
    return {"ok": True}


@router.get("/admin/boro")
def admin_get(admin: AdminUser, db: DB) -> dict:
    return boro.admin_overview(db)


@router.put("/admin/boro")
def admin_put(data: SettingsIn, admin: AdminUser, db: DB) -> dict:
    before, after = boro.save_config(db, admin, data.model_dump())
    admin_svc.audit(db, admin, "boro.update", "settings", None, {"before": before, "after": after})
    db.commit()
    return boro.admin_overview(db)
