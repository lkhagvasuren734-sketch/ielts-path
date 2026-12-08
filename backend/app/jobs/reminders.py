"""Study reminders, weekly report notices, membership/trial notices and stale payment checks.

Run every 15 minutes from a scheduler (Render Cron Job, systemd timer, Kubernetes CronJob):

    python -m app.jobs.reminders

A student with a reminder time gets one in-app reminder per day, once their local time has passed it,
unless they have already studied today. Email/SMS/push delivery needs a provider and is not wired yet:
the notification rows are the single source those channels would read from.
"""
import logging
from datetime import datetime
from zoneinfo import ZoneInfo

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.core.logging import configure_logging, log_extra
from app.models import LearningActivity, User, UserProfile
from app.models.enums import NotificationType
from app.services.access import get_access_state, utcnow
from app.services.notifications import notify
from app.services.billing import expire_stale, membership_notices
from app.services.reports import notify_weekly

log = logging.getLogger("app.jobs.reminders")


def run(db: Session, now: datetime | None = None) -> dict:
    now = now or utcnow()
    sent = weekly = 0
    stale = expire_stale(db)
    users = db.scalars(select(User).join(UserProfile).where(User.is_active.is_(True))
                       .options(selectinload(User.profile))).all()
    for user in users:
        p = user.profile
        membership_notices(db, user)
        if not get_access_state(db, user).has_premium:
            continue
        local = now.astimezone(ZoneInfo(p.timezone or "Asia/Ulaanbaatar"))
        if local.weekday() == 0 and local.hour >= 9:  # Monday morning: weekly report notice
            before = len(db.new)
            notify_weekly(db, user)
            weekly += len(db.new) - before
        if not p.reminder_time or local.strftime("%H:%M") < p.reminder_time:
            continue
        studied = db.scalar(select(LearningActivity.minutes).where(
            LearningActivity.user_id == user.id, LearningActivity.activity_date == local.date()))
        if studied:
            continue
        if notify(db, user.id, NotificationType.daily_reminder, "Time for today's study plan",
                  "Өнөөдрийн хичээлээ хийх цаг боллоо",
                  body_en=f"{p.daily_study_minutes} minutes are waiting for you on your dashboard.",
                  body_mn=f"Таны самбар дээр {p.daily_study_minutes} минутын төлөвлөгөө хүлээж байна.",
                  link="/dashboard", dedupe_key=f"reminder:{local.date().isoformat()}"):
            sent += 1
    db.commit()
    return {"reminders": sent, "weekly_notices": weekly, "users_checked": len(users), "stale_payments_checked": stale}


def main() -> None:
    from app.db.session import SessionLocal
    configure_logging()
    with SessionLocal() as db:
        result = run(db)
    log.info("Reminder run finished", extra=log_extra(**result))


if __name__ == "__main__":
    main()
