import uuid

from fastapi import APIRouter, Query
from sqlalchemy import func, select, update

from app.api.deps import DB, CurrentUser
from app.core.errors import not_found
from app.models import Notification
from app.schemas.common import Message
from app.schemas.content import NotificationOut
from app.services.access import utcnow

router = APIRouter(prefix="/notifications", tags=["notifications"])


@router.get("", response_model=list[NotificationOut])
def list_notifications(user: CurrentUser, db: DB, unread_only: bool = False, limit: int = Query(30, le=100)):
    q = select(Notification).where(Notification.user_id == user.id)
    if unread_only:
        q = q.where(Notification.read_at.is_(None))
    return db.scalars(q.order_by(Notification.created_at.desc()).limit(limit)).all()


@router.get("/unread-count")
def unread_count(user: CurrentUser, db: DB) -> dict:
    n = db.scalar(select(func.count()).select_from(Notification).where(
        Notification.user_id == user.id, Notification.read_at.is_(None)))
    return {"count": n or 0}


@router.post("/{notification_id}/read", response_model=Message)
def mark_read(notification_id: uuid.UUID, user: CurrentUser, db: DB):
    n = db.get(Notification, notification_id)
    if not n or n.user_id != user.id:
        raise not_found("Notification")
    n.read_at = n.read_at or utcnow()
    db.commit()
    return Message(message="ok")


@router.post("/read-all", response_model=Message)
def mark_all_read(user: CurrentUser, db: DB):
    db.execute(update(Notification).where(Notification.user_id == user.id, Notification.read_at.is_(None))
               .values(read_at=utcnow()))
    db.commit()
    return Message(message="ok")
