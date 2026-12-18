"""Student feedback box. Students write and read their own messages; only admins see everything and reply."""
import uuid
from typing import Literal

from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from sqlalchemy import func, select

from app.api.deps import DB, AdminUser, CurrentUser
from app.core.errors import not_found
from app.core.rate_limit import rate_limit
from app.models import FeedbackMessage, User
from app.models.enums import NotificationType
from app.services.access import utcnow
from app.services.notifications import notify
from app.api.english_only import EnglishOnlyRoute

router = APIRouter(route_class=EnglishOnlyRoute, tags=["feedback"])


class FeedbackIn(BaseModel):
    category: Literal["suggestion", "problem", "question", "other"] = "suggestion"
    message: str = Field(min_length=3, max_length=2000)


class ReplyIn(BaseModel):
    reply: str = Field(min_length=1, max_length=2000)


def _mine(f: FeedbackMessage) -> dict:
    return {"id": f.id, "category": f.category, "message": f.message, "reply": f.reply, "replied_at": f.replied_at, "created_at": f.created_at}


@router.post("/feedback", status_code=201, dependencies=[Depends(rate_limit("feedback", 10, 3600))])
def send_feedback(data: FeedbackIn, user: CurrentUser, db: DB) -> dict:
    f = FeedbackMessage(user_id=user.id, category=data.category, message=data.message.strip())
    db.add(f)
    db.commit()
    return _mine(f)


@router.get("/feedback")
def my_feedback(user: CurrentUser, db: DB) -> list[dict]:
    rows = db.scalars(select(FeedbackMessage).where(FeedbackMessage.user_id == user.id).order_by(FeedbackMessage.created_at.desc()).limit(50))
    return [_mine(f) for f in rows]


@router.get("/admin/feedback")
def admin_list(admin: AdminUser, db: DB, status: Literal["all", "open", "answered"] = "all") -> dict:
    q = select(FeedbackMessage, User).join(User, User.id == FeedbackMessage.user_id)
    if status == "open":
        q = q.where(FeedbackMessage.replied_at.is_(None))
    elif status == "answered":
        q = q.where(FeedbackMessage.replied_at.is_not(None))
    rows = db.execute(q.order_by(FeedbackMessage.created_at.desc()).limit(200)).all()
    open_count = db.scalar(select(func.count()).select_from(FeedbackMessage).where(FeedbackMessage.replied_at.is_(None))) or 0
    return {"open_count": open_count, "items": [{**_mine(f), "user_id": u.id, "user_name": u.full_name, "user_email": u.email} for f, u in rows]}


@router.post("/admin/feedback/{feedback_id}/reply")
def admin_reply(feedback_id: uuid.UUID, data: ReplyIn, admin: AdminUser, db: DB) -> dict:
    f = db.get(FeedbackMessage, feedback_id)
    if f is None:
        raise not_found("Feedback")
    f.reply, f.replied_at, f.replied_by = data.reply.strip(), utcnow(), admin.id
    notify(db, f.user_id, NotificationType.system, "We replied to your feedback", "Таны санал хүсэлтэд хариу ирлээ",
           body_en=data.reply.strip()[:200], body_mn=data.reply.strip()[:200], link="/feedback")
    db.commit()
    return _mine(f)
