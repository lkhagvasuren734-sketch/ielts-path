from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Notification
from app.models.enums import NotificationType


def notify(db: Session, user_id, type_: NotificationType, title_en: str, title_mn: str,
           body_en: str | None = None, body_mn: str | None = None, link: str | None = None,
           data: dict | None = None, dedupe_key: str | None = None) -> Notification | None:
    """Create an in-app notification. With dedupe_key, the same notice is never created twice."""
    if dedupe_key and db.scalar(
        select(Notification.id).where(Notification.user_id == user_id, Notification.dedupe_key == dedupe_key)
    ):
        return None
    n = Notification(user_id=user_id, type=type_, title_en=title_en, title_mn=title_mn, body_en=body_en,
                     body_mn=body_mn, link=link, data=data, dedupe_key=dedupe_key)
    db.add(n)
    if dedupe_key:
        db.flush()  # sessions don't autoflush: make the row visible to the next dedupe check
    return n
