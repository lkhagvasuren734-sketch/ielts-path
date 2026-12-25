"""Weekly progress report (last 7 local days, compared with the 7 days before)."""
from datetime import date, datetime, time, timedelta
from zoneinfo import ZoneInfo

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models import (
    Answer, DailyLearningPlan, LearningActivity, SpeakingAttempt, StudentSkillScore, User, WritingSubmission,
)
from app.models.enums import NotificationType
from app.services import learning_engine
from app.services.activity import current_streak, local_today
from app.services.notifications import notify
from app.services.skills import ALL_SKILLS
from app.services.study_plan import SKILL_MN


def _bounds(user: User, start: date, end: date) -> tuple[datetime, datetime]:
    tz = ZoneInfo(user.profile.timezone if user.profile and user.profile.timezone else "Asia/Ulaanbaatar")
    return datetime.combine(start, time.min, tz), datetime.combine(end + timedelta(days=1), time.min, tz)


def _period(db: Session, user: User, start: date, end: date) -> dict:
    acts = {a.activity_date: a for a in db.scalars(select(LearningActivity).where(
        LearningActivity.user_id == user.id, LearningActivity.activity_date.between(start, end)))}
    days = []
    d = start
    while d <= end:
        a = acts.get(d)
        days.append({"date": d, "minutes": a.minutes if a else 0, "lessons": a.lessons_completed if a else 0,
                     "questions": a.questions_answered if a else 0, "words": a.words_reviewed if a else 0})
        d += timedelta(days=1)
    lo, hi = _bounds(user, start, end)
    correct, total = db.execute(select(func.count().filter(Answer.is_correct.is_(True)),
                                       func.count().filter(Answer.is_correct.is_not(None)))
                                .where(Answer.user_id == user.id, Answer.created_at >= lo, Answer.created_at < hi)).one()
    w_count, w_band = db.execute(select(func.count(), func.avg(WritingSubmission.estimated_band)).where(
        WritingSubmission.user_id == user.id, WritingSubmission.created_at >= lo, WritingSubmission.created_at < hi)).one()
    s_count, s_band = db.execute(select(func.count(), func.avg(SpeakingAttempt.estimated_band)).where(
        SpeakingAttempt.user_id == user.id, SpeakingAttempt.created_at >= lo, SpeakingAttempt.created_at < hi)).one()
    plans = db.execute(select(func.count(), func.count(DailyLearningPlan.completed_at)).where(
        DailyLearningPlan.user_id == user.id, DailyLearningPlan.plan_date.between(start, end))).one()
    return {
        "start": start, "end": end, "days": days,
        "minutes": sum(x["minutes"] for x in days), "active_days": sum(1 for x in days if x["minutes"] or x["questions"]),
        "lessons_completed": sum(x["lessons"] for x in days), "questions_answered": sum(x["questions"] for x in days),
        "words_reviewed": sum(x["words"] for x in days),
        "accuracy": round(100 * correct / total, 1) if total else None,
        "writing_tasks": w_count, "writing_avg_band": round(float(w_band), 1) if w_band is not None else None,
        "speaking_tasks": s_count, "speaking_avg_band": round(float(s_band), 1) if s_band is not None else None,
        "plans_made": plans[0], "plans_completed": plans[1],
    }


def _skill_change(db: Session, user: User, start: date, end: date) -> dict[str, dict]:
    lo, hi = _bounds(user, start, end)
    out = {}
    for skill in ALL_SKILLS:
        before = db.scalar(select(StudentSkillScore.score).where(
            StudentSkillScore.user_id == user.id, StudentSkillScore.skill == skill, StudentSkillScore.measured_at < lo)
            .order_by(StudentSkillScore.measured_at.desc()).limit(1))
        after = db.scalar(select(StudentSkillScore.score).where(
            StudentSkillScore.user_id == user.id, StudentSkillScore.skill == skill, StudentSkillScore.measured_at < hi)
            .order_by(StudentSkillScore.measured_at.desc()).limit(1))
        out[skill] = {"start": float(before) if before is not None else None,
                      "end": float(after) if after is not None else None,
                      "change": round(float(after - before), 1) if before is not None and after is not None else None}
    return out


def _advice(user: User, cur: dict, prev: dict, skills: dict, goal: int, mistakes: list[dict]) -> list[dict]:
    tips = []
    if cur["active_days"] < 4:
        tips.append({"en": f"You studied on {cur['active_days']} of 7 days. Short daily sessions beat long weekly ones: aim for at least 5 days.",
                     "mn": f"Та 7 хоногийн {cur['active_days']} өдөр суралцсан. Долоо хоногт нэг удаа удаан суухаас өдөр бүр бага багаар суралцах нь илүү үр дүнтэй: дор хаяж 5 өдөр зорь."})
    if goal and cur["minutes"] < goal * 7 * 0.6:
        tips.append({"en": f"You reached {cur['minutes']} of your {goal * 7} planned minutes. Try a shorter daily plan you can keep.",
                     "mn": f"Төлөвлөсөн {goal * 7} минутаас {cur['minutes']} минут суралцсан. Хэрэгжүүлж чадах богино төлөвлөгөө сонгоод үзээрэй."})
    measured = {k: v["end"] for k, v in skills.items() if v["end"] is not None}
    if measured:
        weakest = min(measured, key=measured.get)
        tips.append({"en": f"Your weakest skill is {weakest} ({measured[weakest]:.0f}%). Your daily plan gives it extra time.",
                     "mn": f"Таны хамгийн сул чадвар: {SKILL_MN[weakest].lower()} ({measured[weakest]:.0f}%). Өдрийн төлөвлөгөөнд үүнд илүү цаг өгсөн."})
    if mistakes:
        top = mistakes[0]
        tips.append({"en": f"{top['title']}: {top['count']} wrong answers in the last 30 days, more than any other topic. Read its first lesson again, then answer those questions in Mistake review.",
                     "mn": f"{top['title_mn'] or top['title']}: сүүлийн 30 хоногт {top['count']} буруу хариулт, бусад сэдвээс илүү. Эхний хичээлийг нь дахин уншаад, алдсан асуултуудаа «Алдаагаа засах» хэсэгт хариулаарай."})
    if cur["accuracy"] is not None and prev["accuracy"] is not None and cur["accuracy"] > prev["accuracy"] + 3:
        tips.append({"en": f"Accuracy is up from {prev['accuracy']}% to {cur['accuracy']}%. Keep going!",
                     "mn": f"Зөв хариултын хувь {prev['accuracy']}%-иас {cur['accuracy']}% болж өслөө. Ингээд үргэлжлүүлээрэй!"})
    if not tips:
        tips.append({"en": "A solid week. Keep following your daily plan.",
                     "mn": "Сайн долоо хоног байлаа. Өдрийн төлөвлөгөөгөө үргэлжлүүлээрэй."})
    return tips


def weekly(db: Session, user: User, weeks_ago: int = 0) -> dict:
    end = local_today(user) - timedelta(days=7 * weeks_ago)
    start = end - timedelta(days=6)
    cur = _period(db, user, start, end)
    prev = _period(db, user, start - timedelta(days=7), start - timedelta(days=1))
    skills = _skill_change(db, user, start, end)
    goal = user.profile.daily_study_minutes if user.profile else 60
    mistakes = learning_engine.repeated_mistakes(db, user.id)
    streak, longest = current_streak(db, user)
    return {"period": {"start": start, "end": end}, "current": cur,
            "previous": {k: prev[k] for k in ("minutes", "active_days", "lessons_completed", "questions_answered",
                                               "words_reviewed", "accuracy")},
            "skills": skills, "daily_goal_minutes": goal, "streak": streak, "longest_streak": longest,
            "repeated_mistakes": mistakes, "advice": _advice(user, cur, prev, skills, goal, mistakes)}


def notify_weekly(db: Session, user: User) -> None:
    """Once a week, a notice that the report is ready (called from the dashboard and the reminder job)."""
    today = local_today(user)
    iso = today.isocalendar()
    if user.created_at and (today - user.created_at.date()).days < 6:
        return
    notify(db, user.id, NotificationType.weekly_report, "Your weekly progress report is ready",
           "Таны долоо хоногийн ахицын тайлан бэлэн боллоо", link="/progress",
           dedupe_key=f"weekly:{iso.year}-{iso.week}")
