"""Personalised daily study plan.

The plan is built once per local day from the adaptive engine (recommended lessons, weakest skill, due
vocabulary, open mistakes) and the student's daily minutes. Lesson and vocabulary items tick themselves
off from real progress; practice items can also be ticked off by the student.
"""
import uuid
from datetime import datetime

from sqlalchemy.exc import IntegrityError
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.errors import AppError, not_found
from app.models import DailyLearningPlan, LearningActivity, LessonProgress, StudentVocabulary, User
from app.models.enums import ProgressStatus
from app.services import adaptive, learning_engine, level_exam, personalisation
from app.services.access import utcnow
from app.services.activity import local_today

MIN_MINUTES, MAX_MINUTES = 10, 300
SKILL_PAGES = {"grammar": "/grammar", "vocabulary": "/vocabulary", "reading": "/learning", "writing": "/writing",
               "listening": "/listening", "speaking": "/speaking"}
SKILL_MN = {"grammar": "Дүрэм", "vocabulary": "Үгсийн сан", "reading": "Унших", "writing": "Бичих",
            "listening": "Сонсох", "speaking": "Ярих"}


def _skill(lesson: dict) -> str:
    s = lesson["skill"]
    return s.value if hasattr(s, "value") else s


def _lesson_item(key: str, l: dict, minutes: int, why_en: str, why_mn: str) -> dict:
    return {"key": key, "type": "lesson", "skill": _skill(l), "lesson_id": str(l["id"]), "minutes": minutes,
            "title": l["title"], "title_mn": l.get("title_mn") or l["title"], "reason_en": why_en, "reason_mn": why_mn,
            "link": f"/lesson/{l['id']}", "auto": True, "completed": False}


def _practice_item(key: str, skill: str, minutes: int, title: str, title_mn: str, why_en: str, why_mn: str,
                   link: str | None = None, auto: bool = False, target: int | None = None) -> dict:
    return {"key": key, "type": "practice", "skill": skill, "lesson_id": None, "minutes": minutes, "title": title,
            "title_mn": title_mn, "reason_en": why_en, "reason_mn": why_mn, "link": link or SKILL_PAGES[skill],
            "auto": auto, "target": target, "completed": False}


def _scale(items: list[dict], total: int) -> list[dict]:
    """Split the student's minutes by weight in 5-minute units (largest remainder, at least one unit each)."""
    weights = [i.pop("_w") for i in items]
    units = max(len(items), total // 5)
    weight_sum = sum(weights) or 1
    exact = [units * w / weight_sum for w in weights]
    alloc = [max(1, int(e)) for e in exact]
    by_remainder = sorted(range(len(items)), key=lambda k: exact[k] - alloc[k], reverse=True)
    k = 0
    while sum(alloc) < units:
        alloc[by_remainder[k % len(items)]] += 1
        k += 1
    by_weight = sorted(range(len(items)), key=lambda k: weights[k])
    k = 0
    while sum(alloc) > units:  # only when the minimum of one unit each pushed us over
        j = by_weight[k % len(items)]
        if alloc[j] > 1:
            alloc[j] -= 1
        k += 1
    for i, a in zip(items, alloc):
        i["minutes"] = a * 5
    extra = total - sum(i["minutes"] for i in items)  # totals that aren't a multiple of 5
    if items and extra:
        items[max(range(len(items)), key=lambda k: weights[k])]["minutes"] += extra
    return items


def generate_items(db: Session, user: User, total: int) -> tuple[list[dict], list[str]]:
    scores = learning_engine.skill_profile(db, user)
    shares = adaptive.focus_weights(scores, personalisation.SKILLS)
    focus = personalisation.priorities(scores)      # weakest first, at most three
    recs = learning_engine.recommend(db, user, limit=12)
    due = db.scalar(select(func.count()).select_from(StudentVocabulary).where(
        StudentVocabulary.user_id == user.id, StudentVocabulary.due_at <= utcnow())) or 0
    mistakes = len(learning_engine.mistakes_for_review(db, user.id, limit=30))

    def score_text(skill: str, rank: int | None) -> tuple[str, str]:
        v = scores.get(skill)
        if v is None:
            return (f"{skill.capitalize()} has not been measured yet: this practice also finds your level.",
                    f"{SKILL_MN[skill]}-ийн түвшинг хараахан хэмжээгүй: энэ дасгал түвшинг тань тодорхойлно.")
        tag_en = f"priority {rank + 1}" if rank is not None else "keeping it strong"
        tag_mn = f"тэргүүлэх {rank + 1}" if rank is not None else "түвшнээ хадгалах"
        return (f"{skill.capitalize()} is at {v:.0f}%: {tag_en}.", f"{SKILL_MN[skill]} {v:.0f}%: {tag_mn}.")

    def weight(skill: str, scale: float) -> int:  # time follows need: weaker skill, bigger share
        return max(3, round(shares[skill] * scale))

    items: list[dict] = []
    vocab_prio = "vocabulary" in focus
    vocab_target = min(30 if vocab_prio else 20, max(8, due))
    v_en, v_mn = ("Spaced repetition keeps new words in long-term memory.", "Давтлага шинэ үгсийг удаан хугацаанд санахад тусална.")
    if vocab_prio:
        a_en, a_mn = score_text("vocabulary", focus.index("vocabulary"))
        v_en, v_mn = f"{a_en} {v_en}", f"{a_mn} {v_mn}"
    items.append({**_practice_item("vocab", "vocabulary", 0, f"Vocabulary review ({vocab_target} cards)",
                                   f"Үгсийн давтлага ({vocab_target} карт)", v_en, v_mn,
                                   auto=True, target=vocab_target), "_w": weight("vocabulary", 70) + (6 if vocab_prio else 0)})
    used: set[str] = set()
    if recs:
        main = recs[0]
        used.add(str(main["id"]))
        why = {"extra_practice": ("You need more practice on this lesson.", "Энэ хичээлийг дахин давтах хэрэгтэй."),
               "exam_plan": ("From your level exam plan.", "Түвшний шалгалтын төлөвлөгөөнөөс.")}.get(
            main["reason"], ("Next step in your course.", "Таны хөтөлбөрийн дараагийн алхам."))
        items.append({**_lesson_item("main_lesson", main, 0, *why), "_w": 15})
        if main["reason"] == "exam_plan" and (nxt0 := level_exam.next_plan_item(db, user)):
            items[-1]["after"] = nxt0[0].created_at.isoformat()
    # The next lesson of the plan built from the student's latest level exam.
    if (nxt := level_exam.next_plan_item(db, user)) and nxt[1]["lesson_id"] not in used:
        r, it = nxt
        used.add(it["lesson_id"])
        label_en = "retake plan" if not r.passed else "next-level plan"
        label_mn = "давтлагын төлөвлөгөө" if not r.passed else "дараагийн түвшний төлөвлөгөө"
        items.append({"key": "exam_plan", "type": "lesson", "skill": it["skill"], "lesson_id": it["lesson_id"], "minutes": 0,
                      "title": it["title"], "title_mn": it["title_mn"],
                      "reason_en": f"{r.level} exam {label_en}: {it['reason_en']}", "reason_mn": f"{r.level} шалгалтын {label_mn}: {it['reason_mn']}",
                      "link": it["link"], "auto": True, "completed": False, "after": r.created_at.isoformat(), "_w": 15})

    def pick(skill: str) -> dict | None:
        l = next((r for r in recs if _skill(r) == skill and str(r["id"]) not in used), None)
        if l:
            used.add(str(l["id"]))
        return l

    # Priority skills (the weakest up to three): a lesson each, and the top ones also an extra practice block.
    # Time is split by need, so a student weak in writing and listening gets a different day from one weak in grammar.
    for n, skill in enumerate(focus):
        if skill == "vocabulary":  # the vocabulary review already covers it (and is longer)
            continue
        why_en, why_mn = score_text(skill, n)
        l = pick(skill)
        if l:
            items.append({**_lesson_item(f"focus_{n}", l, 0, why_en, why_mn), "_w": weight(skill, 70)})
        else:
            items.append({**_practice_item(f"focus_{n}", skill, 0, f"{skill.capitalize()} practice",
                                           f"{SKILL_MN[skill]} дасгал", why_en, why_mn), "_w": weight(skill, 70)})
        if n < 2:
            items.append({**_practice_item(f"boost_{n}", skill, 0, f"Extra {skill} practice",
                                           f"Нэмэлт {SKILL_MN[skill].lower()} дасгал", why_en, why_mn), "_w": weight(skill, 40)})
    # Every other skill still ticks over each day, with a smaller share.
    covered = {i["skill"] for i in items}
    for skill in ("listening", "reading", "writing", "speaking", "grammar"):
        if skill in covered:
            continue
        why_en, why_mn = score_text(skill, None)
        l = pick(skill)
        if l:
            items.append({**_lesson_item(f"skill_{skill}", l, 0, why_en, why_mn), "_w": weight(skill, 40)})
        else:
            items.append({**_practice_item(f"skill_{skill}", skill, 0, f"{skill.capitalize()} practice",
                                           f"{SKILL_MN[skill]} дасгал", why_en, why_mn), "_w": weight(skill, 40)})
        covered.add(skill)
    if mistakes:
        items.append({**_practice_item("mistakes", "grammar", 0, f"Review {min(mistakes, 10)} past mistakes",
                                       f"Өмнөх {min(mistakes, 10)} алдаагаа засах",
                                       "Fixing old mistakes stops them repeating.",
                                       "Хуучин алдаагаа засах нь давтагдахаас сэргийлнэ.", link="/review"), "_w": 5})

    # Short sessions keep only the highest-value items (5 min each at minimum).
    max_items = max(2, min(len(items), total // 8))
    if len(items) > max_items:
        keep = [i for i in items if i["key"] in ("main_lesson", "exam_plan", "vocab", "focus_0", "boost_0", "focus_1")]
        rest = [i for i in items if i not in keep]
        items = (keep + rest)[:max_items]
    return _scale(items, total), focus


def _get(db: Session, user: User) -> DailyLearningPlan | None:
    return db.scalar(select(DailyLearningPlan).where(DailyLearningPlan.user_id == user.id,
                                                     DailyLearningPlan.plan_date == local_today(user)))


def _refresh_completion(db: Session, user: User, plan: DailyLearningPlan) -> bool:
    lesson_ids = [uuid.UUID(i["lesson_id"]) for i in plan.items if i.get("lesson_id") and not i.get("after")]
    done = set()
    if lesson_ids:
        done = {str(x) for x in db.scalars(select(LessonProgress.lesson_id).where(
            LessonProgress.user_id == user.id, LessonProgress.lesson_id.in_(lesson_ids),
            LessonProgress.status == ProgressStatus.completed))}
    reviewed = db.scalar(select(LearningActivity.words_reviewed).where(
        LearningActivity.user_id == user.id, LearningActivity.activity_date == plan.plan_date)) or 0
    open_mistakes = None
    changed = False
    items = [dict(i) for i in plan.items]
    for i in items:
        if i["completed"]:
            continue
        if i.get("after"):  # exam-plan item: counts once the student works on it after the exam
            if i["lesson_id"] in level_exam.done_ids(db, user, [i["lesson_id"]], datetime.fromisoformat(i["after"])):
                i["completed"] = changed = True
        elif i["type"] == "lesson" and i["lesson_id"] in done:
            i["completed"] = changed = True
        elif i["key"] == "vocab" and reviewed >= (i.get("target") or 1):
            i["completed"] = changed = True
        elif i["key"] == "mistakes":
            if open_mistakes is None:
                open_mistakes = len(learning_engine.mistakes_for_review(db, user.id, limit=1))
            if open_mistakes == 0:
                i["completed"] = changed = True
    if changed:
        plan.items = items
    if plan.completed_at is None and items and all(i["completed"] for i in items):
        plan.completed_at, changed = utcnow(), True
    return changed


def _out(plan: DailyLearningPlan) -> dict:
    done_min = sum(i["minutes"] for i in plan.items if i["completed"])
    return {"id": plan.id, "date": plan.plan_date, "total_minutes": plan.total_minutes, "items": plan.items,
            "focus_skills": plan.focus_skills or [], "completed_minutes": done_min,
            "completed_items": sum(1 for i in plan.items if i["completed"]), "item_count": len(plan.items),
            "completed": plan.completed_at is not None, "completed_at": plan.completed_at}


def today(db: Session, user: User) -> dict:
    plan = _get(db, user)
    if plan is None:
        minutes = user.profile.daily_study_minutes if user.profile else 60
        items, focus = generate_items(db, user, minutes)
        plan = DailyLearningPlan(user_id=user.id, plan_date=local_today(user), total_minutes=minutes, items=items,
                                 focus_skills=focus)
        db.add(plan)
        try:
            db.commit()
        except IntegrityError:  # two tabs/requests created today's plan at the same moment: use the one that won
            db.rollback()
            plan = _get(db, user)
    elif _refresh_completion(db, user, plan):
        db.commit()
    return _out(plan)


def rebuild(db: Session, user: User, minutes: int | None, save_default: bool) -> dict:
    """Change today's length (and optionally the daily goal). Finished items stay finished."""
    if minutes is not None and not (MIN_MINUTES <= minutes <= MAX_MINUTES):
        raise AppError("invalid_minutes", f"Choose between {MIN_MINUTES} and {MAX_MINUTES} minutes", 422,
                       f"{MIN_MINUTES}-{MAX_MINUTES} минутын хооронд сонгоно уу")
    plan = _get(db, user)
    total = minutes or (plan.total_minutes if plan else (user.profile.daily_study_minutes if user.profile else 60))
    if save_default and user.profile is not None:
        user.profile.daily_study_minutes = total
    items, focus = generate_items(db, user, total)
    if plan is None:
        plan = DailyLearningPlan(user_id=user.id, plan_date=local_today(user), total_minutes=total, items=items,
                                 focus_skills=focus)
        db.add(plan)
    else:
        finished = {i["key"]: i for i in plan.items if i["completed"]}
        for i in items:
            if i["key"] in finished and finished[i["key"]].get("lesson_id") == i.get("lesson_id"):
                i["completed"] = True
        plan.items, plan.total_minutes, plan.focus_skills, plan.completed_at = items, total, focus, None
    db.flush()
    _refresh_completion(db, user, plan)
    db.commit()
    return _out(plan)


def set_item(db: Session, user: User, key: str, completed: bool) -> dict:
    plan = _get(db, user)
    if plan is None:
        raise not_found("Plan")
    items = [dict(i) for i in plan.items]
    item = next((i for i in items if i["key"] == key), None)
    if item is None:
        raise not_found("Plan item")
    if item["auto"] and not completed and item["completed"]:
        raise AppError("auto_item", "This item is ticked off from your progress", 409,
                       "Энэ даалгавар таны ахицаар автоматаар тэмдэглэгддэг")
    item["completed"] = completed
    plan.items = items
    plan.completed_at = utcnow() if all(i["completed"] for i in items) else None
    db.commit()
    return _out(plan)
