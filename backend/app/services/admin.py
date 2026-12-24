"""Admin dashboard: statistics, user management, platform settings, announcements, audit log."""
import uuid
from datetime import date, timedelta

from sqlalchemy import Date, and_, cast, exists, func, or_, select
from sqlalchemy.orm import Session

from app.core.errors import AppError, not_found
from app.models import (
    AdminAuditLog, AIFeedback, LearningActivity, LessonProgress, Notification, Payment, RefreshToken, Subscription,
    SubscriptionPlan, User, UserProfile,
)
from app.models.enums import NotificationType, PaymentStatus, ProgressStatus, Role, SubscriptionStatus
from app.services.access import get_access_state, utcnow
from app.services.notifications import notify
from app.services.settings_store import get_setting, set_setting


def audit(db: Session, admin: User, action: str, target_type: str | None = None, target_id=None,
          details: dict | None = None) -> None:
    db.add(AdminAuditLog(admin_id=admin.id, admin_email=admin.email, action=action, target_type=target_type,
                         target_id=str(target_id) if target_id else None, details=details))


# --- statistics ------------------------------------------------------------------------------------
def _active_sub_exists(now):
    return exists().where(Subscription.user_id == User.id, Subscription.status == SubscriptionStatus.active,
                          Subscription.starts_at <= now, Subscription.expires_at > now)


def stats(db: Session) -> dict:
    now = utcnow()
    students = select(User).where(User.role == Role.student)
    total = db.scalar(select(func.count()).select_from(students.subquery())) or 0
    new_7 = db.scalar(select(func.count()).select_from(User).where(User.role == Role.student,
                                                                  User.created_at >= now - timedelta(days=7))) or 0
    new_30 = db.scalar(select(func.count()).select_from(User).where(User.role == Role.student,
                                                                   User.created_at >= now - timedelta(days=30))) or 0
    members = db.scalar(select(func.count()).select_from(User).where(User.role == Role.student, _active_sub_exists(now))) or 0
    trial = db.scalar(select(func.count()).select_from(User).where(
        User.role == Role.student, User.trial_ends_at > now, ~_active_sub_exists(now))) or 0
    ever_paid = db.scalar(select(func.count(func.distinct(Payment.user_id))).where(Payment.status == PaymentStatus.paid)) or 0
    revenue_total = db.scalar(select(func.coalesce(func.sum(Payment.amount_mnt), 0)).where(
        Payment.status == PaymentStatus.paid, Payment.is_sandbox.is_(False))) or 0
    revenue_30 = db.scalar(select(func.coalesce(func.sum(Payment.amount_mnt), 0)).where(
        Payment.status == PaymentStatus.paid, Payment.is_sandbox.is_(False), Payment.paid_at >= now - timedelta(days=30))) or 0
    sandbox_payments = db.scalar(select(func.count()).select_from(Payment).where(
        Payment.status == PaymentStatus.paid, Payment.is_sandbox.is_(True))) or 0
    pending_bank = db.scalar(select(func.count()).select_from(Payment).where(
        Payment.provider == "bank_transfer", Payment.status == PaymentStatus.pending)) or 0
    since = (now - timedelta(days=29)).date()
    active_today = db.scalar(select(func.count()).select_from(LearningActivity).where(
        LearningActivity.activity_date == now.date())) or 0
    active_7 = db.scalar(select(func.count(func.distinct(LearningActivity.user_id))).where(
        LearningActivity.activity_date >= now.date() - timedelta(days=6))) or 0
    lessons_30 = db.scalar(select(func.count()).select_from(LessonProgress).where(
        LessonProgress.status == ProgressStatus.completed, LessonProgress.completed_at >= now - timedelta(days=30))) or 0
    ai_30 = db.scalar(select(func.count()).select_from(AIFeedback).where(
        AIFeedback.provider != "rubric", AIFeedback.created_at >= now - timedelta(days=30))) or 0

    signups = dict(db.execute(select(cast(User.created_at, Date), func.count()).where(
        User.role == Role.student, User.created_at >= now - timedelta(days=30)).group_by(cast(User.created_at, Date))).all())
    revenue = dict(db.execute(select(cast(Payment.paid_at, Date), func.sum(Payment.amount_mnt)).where(
        Payment.status == PaymentStatus.paid, Payment.is_sandbox.is_(False), Payment.paid_at >= now - timedelta(days=30))
        .group_by(cast(Payment.paid_at, Date))).all())
    active = dict(db.execute(select(LearningActivity.activity_date, func.count()).where(
        LearningActivity.activity_date >= since).group_by(LearningActivity.activity_date)).all())
    days = [since + timedelta(days=i) for i in range(30)]
    levels = dict(db.execute(select(func.coalesce(UserProfile.current_level, UserProfile.self_reported_level), func.count())
                             .join(User, User.id == UserProfile.user_id).where(User.role == Role.student)
                             .group_by(func.coalesce(UserProfile.current_level, UserProfile.self_reported_level))).all())
    return {
        "students": {"total": total, "new_7d": new_7, "new_30d": new_30, "members": members, "in_trial": trial,
                     "no_access": max(0, total - members - trial)},
        "conversion": {"ever_paid": ever_paid, "rate": round(100 * ever_paid / total, 1) if total else None},
        "revenue": {"total_mnt": int(revenue_total), "last_30d_mnt": int(revenue_30), "sandbox_payments": sandbox_payments},
        "pending_bank_transfers": pending_bank,
        "activity": {"active_today": active_today, "active_7d": active_7, "lessons_completed_30d": lessons_30,
                     "ai_feedback_30d": ai_30},
        "levels": {(k.value if hasattr(k, "value") else str(k)) if k else "unknown": v for k, v in levels.items()},
        "daily": [{"date": d, "signups": signups.get(d, 0), "revenue_mnt": int(revenue.get(d, 0) or 0),
                   "active": active.get(d, 0)} for d in days],
    }


# --- users -----------------------------------------------------------------------------------------
def list_users(db: Session, q: str | None, state: str | None, page: int, size: int) -> dict:
    now = utcnow()
    query = select(User, UserProfile).outerjoin(UserProfile, UserProfile.user_id == User.id)
    if q:
        like = f"%{q.strip().lower()}%"
        query = query.where(or_(func.lower(User.email).like(like), func.lower(User.full_name).like(like)))
    if state == "member":
        query = query.where(_active_sub_exists(now))
    elif state == "trial":
        query = query.where(User.trial_ends_at > now, ~_active_sub_exists(now))
    elif state == "no_access":
        query = query.where(User.role == Role.student, ~_active_sub_exists(now),
                            or_(User.trial_ends_at.is_(None), User.trial_ends_at <= now))
    elif state == "admin":
        query = query.where(User.role == Role.admin)
    elif state == "blocked":
        query = query.where(User.is_active.is_(False))
    total = db.scalar(select(func.count()).select_from(query.subquery())) or 0
    rows = db.execute(query.order_by(User.created_at.desc()).offset((page - 1) * size).limit(size)).all()
    items = []
    for u, p in rows:
        acc = get_access_state(db, u, now)
        items.append({"id": u.id, "email": u.email, "full_name": u.full_name, "role": u.role, "is_active": u.is_active,
                      "created_at": u.created_at, "last_login_at": u.last_login_at, "access": acc.state,
                      "subscription_expires_at": acc.subscription_expires_at, "trial_ends_at": u.trial_ends_at,
                      "level": (p.current_level or p.self_reported_level) if p else None})
    return {"items": items, "total": total, "page": page, "size": size}


def user_detail(db: Session, user_id: uuid.UUID) -> dict:
    u = db.get(User, user_id)
    if u is None:
        raise not_found("User")
    p = u.profile
    subs = db.scalars(select(Subscription).where(Subscription.user_id == u.id).order_by(Subscription.created_at.desc())).all()
    pays = db.scalars(select(Payment).where(Payment.user_id == u.id).order_by(Payment.created_at.desc()).limit(20)).all()
    done = db.scalar(select(func.count()).select_from(LessonProgress).where(
        LessonProgress.user_id == u.id, LessonProgress.status == ProgressStatus.completed)) or 0
    minutes = db.scalar(select(func.coalesce(func.sum(LearningActivity.minutes), 0)).where(LearningActivity.user_id == u.id)) or 0
    from app.services.learning_engine import skill_profile
    return {
        "id": u.id, "email": u.email, "full_name": u.full_name, "role": u.role, "is_active": u.is_active,
        "created_at": u.created_at, "last_login_at": u.last_login_at, "trial_ends_at": u.trial_ends_at,
        "access": get_access_state(db, u).__dict__,
        "profile": None if p is None else {
            "level": p.current_level or p.self_reported_level, "target_band": p.target_band,
            "target_exam_date": p.target_exam_date, "daily_study_minutes": p.daily_study_minutes,
            "main_objective": p.main_objective, "placement_completed_at": p.placement_completed_at},
        "progress": {"lessons_completed": done, "minutes_total": int(minutes), "skills": skill_profile(db, u)},
        "subscriptions": [{"id": s.id, "status": s.status, "starts_at": s.starts_at, "expires_at": s.expires_at,
                           "price_paid_mnt": s.price_paid_mnt} for s in subs],
        "payments": [{"id": x.id, "status": x.status, "provider": x.provider, "amount_mnt": x.amount_mnt,
                      "created_at": x.created_at, "paid_at": x.paid_at, "sandbox": x.is_sandbox} for x in pays],
    }


def grant_membership(db: Session, admin: User, user_id: uuid.UUID, days: int, note: str) -> dict:
    """Complimentary days (support cases, scholarships). Recorded with price 0 and an audit entry."""
    u = db.get(User, user_id)
    if u is None:
        raise not_found("User")
    from app.services.access import active_subscription
    now = utcnow()
    plan = db.scalar(select(SubscriptionPlan).where(SubscriptionPlan.code == "monthly"))
    current = active_subscription(db, u.id, now)
    start = current.expires_at if current else now
    sub = Subscription(user_id=u.id, plan_id=plan.id, status=SubscriptionStatus.active, starts_at=start,
                       expires_at=start + timedelta(days=days), auto_renew=False, price_paid_mnt=0)
    db.add(sub)
    db.flush()
    audit(db, admin, "membership.grant", "user", u.id, {"days": days, "note": note, "subscription_id": str(sub.id),
                                                         "expires_at": sub.expires_at.isoformat()})
    notify(db, u.id, NotificationType.payment_success, f"{days} days of membership added",
           f"{days} хоногийн гишүүнчлэл нэмэгдлээ", body_en=f"Active until {sub.expires_at:%Y-%m-%d}.",
           body_mn=f"{sub.expires_at:%Y-%m-%d} хүртэл идэвхтэй.", link="/membership", dedupe_key=f"grant:{sub.id}")
    db.commit()
    return user_detail(db, u.id)


def end_membership(db: Session, admin: User, user_id: uuid.UUID, note: str) -> dict:
    u = db.get(User, user_id)
    if u is None:
        raise not_found("User")
    now = utcnow()
    subs = db.scalars(select(Subscription).where(Subscription.user_id == u.id, Subscription.status == SubscriptionStatus.active,
                                                 Subscription.expires_at > now)).all()
    for s in subs:
        s.status, s.cancelled_at = SubscriptionStatus.cancelled, now
    audit(db, admin, "membership.end", "user", u.id, {"note": note, "subscriptions": [str(s.id) for s in subs]})
    db.commit()
    return user_detail(db, u.id)


def set_active(db: Session, admin: User, user_id: uuid.UUID, active: bool, note: str) -> dict:
    u = db.get(User, user_id)
    if u is None:
        raise not_found("User")
    if u.id == admin.id:
        raise AppError("self_block", "You can't block your own account", 409, "Өөрийн бүртгэлийг хаах боломжгүй")
    u.is_active = active
    if not active:  # sign them out everywhere
        for t in db.scalars(select(RefreshToken).where(RefreshToken.user_id == u.id, RefreshToken.revoked_at.is_(None))):
            t.revoked_at = utcnow()
    audit(db, admin, "user.unblock" if active else "user.block", "user", u.id, {"note": note})
    db.commit()
    return user_detail(db, u.id)


# --- settings --------------------------------------------------------------------------------------
def get_platform_settings(db: Session) -> dict:
    plan = db.scalar(select(SubscriptionPlan).where(SubscriptionPlan.code == "monthly"))
    return {"trial_enabled": bool(get_setting(db, "trial_enabled")), "trial_hours": int(get_setting(db, "trial_hours") or 24),
            "price_mnt": plan.price_mnt if plan else None, "duration_days": plan.duration_days if plan else None}


def update_platform_settings(db: Session, admin: User, data: dict) -> dict:
    before = get_platform_settings(db)
    plan = db.scalar(select(SubscriptionPlan).where(SubscriptionPlan.code == "monthly"))
    if data.get("trial_enabled") is not None:
        set_setting(db, "trial_enabled", data["trial_enabled"], admin.id)
    if data.get("trial_hours") is not None:
        set_setting(db, "trial_hours", data["trial_hours"], admin.id)
    # Price changes apply to new checkouts; open invoices keep the amount they were issued with.
    if data.get("price_mnt") is not None:
        plan.price_mnt = data["price_mnt"]
    if data.get("duration_days") is not None:
        for p in db.scalars(select(SubscriptionPlan).where(SubscriptionPlan.code.not_like("%_6m"))):
            p.duration_days = data["duration_days"]
    after = get_platform_settings(db)
    audit(db, admin, "settings.update", "settings", None, {"before": before, "after": after})
    db.commit()
    return after


def list_plans(db: Session) -> list[dict]:
    rows = db.scalars(select(SubscriptionPlan).where(SubscriptionPlan.code != "monthly", SubscriptionPlan.is_active.is_(True)).order_by(SubscriptionPlan.price_mnt, SubscriptionPlan.code))
    return [{"code": p.code, "name_mn": p.name_mn, "name_en": p.name_en, "price_mnt": p.price_mnt, "duration_days": p.duration_days} for p in rows]


def set_plan_price(db: Session, admin: User, code: str, price_mnt: int) -> list[dict]:
    plan = db.scalar(select(SubscriptionPlan).where(SubscriptionPlan.code == code, SubscriptionPlan.code != "monthly"))
    if plan is None:
        raise not_found("Plan")
    before = plan.price_mnt
    plan.price_mnt = price_mnt  # applies to new checkouts only; open invoices keep their amount
    audit(db, admin, "plan.price", "plan", None, {"code": code, "before": before, "after": price_mnt})
    db.commit()
    return list_plans(db)


# --- announcements ---------------------------------------------------------------------------------
def broadcast(db: Session, admin: User, audience: str, title_en: str, title_mn: str, body_en: str | None,
              body_mn: str | None, link: str | None) -> int:
    now = utcnow()
    q = select(User.id).where(User.is_active.is_(True), User.role == Role.student)
    if audience == "members":
        q = q.where(_active_sub_exists(now))
    elif audience == "trial":
        q = q.where(User.trial_ends_at > now, ~_active_sub_exists(now))
    elif audience == "no_access":
        q = q.where(~_active_sub_exists(now), or_(User.trial_ends_at.is_(None), User.trial_ends_at <= now))
    ids = db.scalars(q).all()
    key = f"announce:{uuid.uuid4().hex[:12]}"
    for uid in ids:
        db.add(Notification(user_id=uid, type=NotificationType.system, title_en=title_en, title_mn=title_mn,
                            body_en=body_en, body_mn=body_mn, link=link, dedupe_key=key))
    audit(db, admin, "announcement.send", "audience", audience, {"title_en": title_en, "recipients": len(ids)})
    db.commit()
    return len(ids)


def audit_log(db: Session, limit: int) -> list[dict]:
    rows = db.scalars(select(AdminAuditLog).order_by(AdminAuditLog.created_at.desc()).limit(limit))
    return [{"id": r.id, "admin_email": r.admin_email, "action": r.action, "target_type": r.target_type,
             "target_id": r.target_id, "details": r.details, "created_at": r.created_at} for r in rows]
