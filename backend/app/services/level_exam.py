"""Level exam results and the study plan built from them.

A level exam has five sections, 20% each: grammar and vocabulary, reading, listening, writing and speaking (an exam version
built before this form existed may have fewer; the weights are then shared equally). An attempt is finished once every section has
been answered since the previous attempt. Then we:
  * score each section (writing and speaking use automatic rubrics, so the result is immediate; AI feedback follows),
  * decide pass/fail: weighted average >= 70, no section below 50 and the productive skills (writing and speaking) averaging >= 55,
  * find the grammar units the student got wrong,
  * build a week-by-week study plan from real lessons: a retake plan after a fail, a next-level plan after a pass.
The daily plan then picks its next exam-plan lesson from the latest result (see study_plan.generate_items).
"""
import uuid
from collections import defaultdict
from datetime import datetime
from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.core.errors import not_found
from app.models import (
    AIFeedback, Answer, Course, SpeakingAttempt, Exercise, Lesson, LessonProgress, LevelExamResult, Module, StudentSkillScore, User, WritingSubmission,
)
from app.models.enums import CEFR_ORDER, LessonType, NotificationType, QuestionType, Skill
from app.services import grading
from app.services.speaking_rubric import score_speaking
from app.services.levels import LEVEL_EXAM_SLUG, exam_variant
from app.services.notifications import notify

PASS_OVERALL = 70
SECTION_MIN = 50
SECTION_ORDER = ("grammar", "reading", "listening", "writing", "speaking")
WEIGHTS = {"grammar": 20, "reading": 20, "listening": 20, "writing": 20, "speaking": 20}  # percent
PRODUCTIVE_MIN = 55  # writing and speaking together must average this
SECTION_EN = {"grammar": "Grammar and vocabulary", "reading": "Reading", "listening": "Listening", "writing": "Writing", "speaking": "Speaking"}
SECTION_MN = {"grammar": "Дүрэм ба үгсийн сан", "reading": "Унших", "listening": "Сонсгол", "writing": "Бичих", "speaking": "Ярих"}
STUDY_DAYS_PER_WEEK = 5
WRITING_RUBRIC_MAX = 90  # the automatic rubric is capped at 90


def _skill(ex: Exercise) -> str:
    return ex.skill.value if hasattr(ex.skill, "value") else str(ex.skill)


def _pct(c: int, t: int) -> float:
    return round(c * 100 / t, 1) if t else 0.0


def _latest(db: Session, user: User, lesson: Lesson) -> LevelExamResult | None:
    return db.scalar(select(LevelExamResult).where(LevelExamResult.user_id == user.id, LevelExamResult.lesson_id == lesson.id)
                     .order_by(LevelExamResult.created_at.desc()).limit(1))


def completed_exam_review(exercises, latest: dict) -> list[dict]:
    """Snapshot only missed grammar/reading items for a finished attempt.

    No lookup of future variants, no live answer endpoint and no listening changes.
    Store the wording and explanation as submitted so later content edits cannot
    misrepresent a student's historical answer.
    """
    review = []
    for ex in sorted(exercises, key=lambda e: e.order_index):
        skill = _skill(ex)
        if skill not in ("grammar", "reading"):
            continue
        for q in sorted(ex.questions, key=lambda item: item.order_index):
            a = latest.get(q.id)
            if not a or a.is_correct is not False or not grading.is_objective(q):
                continue
            correct = grading.display_answer(q)
            explanation = (q.explanation_en or "").strip()
            if not correct or not explanation:
                continue
            response = a.response or {}
            key = str(response.get("key") or "").strip().lower()
            chosen = next((str(o.get("text") or "") for o in (q.options or [])
                           if str(o.get("key") or "").lower() == key), None) if key else None
            given = chosen if chosen is not None else str(response.get("text") or "")
            review.append({"question_id": str(q.id), "skill": skill, "prompt": q.prompt,
                           "given": given[:500], "correct": correct, "explanation_en": explanation,
                           "explanation_mn": q.explanation_mn or None})
    return review


def evaluate(db: Session, user: User, lesson: Lesson) -> LevelExamResult | None:
    """Record a result if this submission finished an attempt (every section answered since the last result)."""
    lesson = db.scalar(select(Lesson).where(Lesson.id == lesson.id).options(
        selectinload(Lesson.exercises).selectinload(Exercise.questions), selectinload(Lesson.module)))
    last = _latest(db, user, lesson)
    since = last.created_at if last else None
    q = select(Answer).where(Answer.user_id == user.id, Answer.lesson_id == lesson.id, Answer.attempt_id.is_(None))
    if since is not None:
        q = q.where(Answer.created_at > since)
    latest: dict[uuid.UUID, Answer] = {}
    for a in db.scalars(q.order_by(Answer.created_at)):
        latest[a.question_id] = a
    variant = exam_variant(db, user, lesson)
    exercises = [e for e in lesson.exercises if (e.variant or 1) == variant]
    questions = [q for e in exercises for q in e.questions]
    if not questions or any(q.id not in latest for q in questions):
        return None

    sections: dict[str, dict] = {}
    by_tag: dict[str, list[int]] = defaultdict(lambda: [0, 0])  # tag -> [missed, total]
    for ex in sorted(exercises, key=lambda e: e.order_index):
        skill = _skill(ex)
        if skill == "writing":
            wq = next((q for q in ex.questions if q.question_type == QuestionType.open_writing), None)
            ws = wq and db.scalar(select(WritingSubmission).where(
                WritingSubmission.user_id == user.id, WritingSubmission.question_id == wq.id)
                .order_by(WritingSubmission.created_at.desc()).limit(1))
            raw = float(ws.score or 0) if ws else 0.0
            rub = ws and db.scalar(select(AIFeedback.feedback).where(AIFeedback.target_id == ws.id, AIFeedback.provider == "rubric").limit(1))
            sections["writing"] = {"score": round(min(100.0, raw * 100 / WRITING_RUBRIC_MAX), 1), "words": ws.word_count if ws else 0,
                                   "min_words": wq.min_words if wq else None, "submission_id": str(ws.id) if ws else None,
                                   "flags": (rub or {}).get("flags", [])}
            continue
        if skill == "speaking":
            scores, words = [], 0
            for sq in (q for q in ex.questions if q.question_type == QuestionType.open_speaking):
                sa = db.scalar(select(SpeakingAttempt).where(SpeakingAttempt.user_id == user.id, SpeakingAttempt.question_id == sq.id,
                                                                  *([SpeakingAttempt.created_at > since] if since else []))
                               .order_by(SpeakingAttempt.created_at.desc()).limit(1))
                rub = score_speaking(sa.transcript if sa else None, sq.min_words, sa.duration_seconds if sa else None)
                if sa is not None and sa.score is None:
                    sa.score = Decimal(str(rub["score"]))
                scores.append(rub["score"])
                words += rub["words"]
            sections["speaking"] = {"score": round(sum(scores) / len(scores), 1) if scores else 0.0, "words": words, "answers": len(scores),
                                    "estimate": True}
            continue
        objective = [q for q in ex.questions if grading.is_objective(q)]
        correct = sum(1 for q in objective if latest[q.id].is_correct)
        key = skill if skill in ("listening", "reading") else "grammar"
        s = sections.setdefault(key, {"correct": 0, "total": 0})
        s["correct"] += correct
        s["total"] += len(objective)
        s["score"] = _pct(s["correct"], s["total"])
        if key == "grammar":
            for q in objective:
                if q.grammar_tag:
                    by_tag[q.grammar_tag][1] += 1
                    by_tag[q.grammar_tag][0] += int(not latest[q.id].is_correct)

    present = [k for k in SECTION_ORDER if k in sections]
    scores = [sections[k]["score"] for k in present]
    total_w = sum(WEIGHTS[k] for k in present)
    overall = round(sum(sections[k]["score"] * WEIGHTS[k] for k in present) / total_w, 1)
    for k in present:
        sections[k]["weight"] = round(WEIGHTS[k] * 100 / total_w, 1)
    productive = [sections[k]["score"] for k in ("writing", "speaking") if k in sections]
    productive_ok = not productive or len(productive) < 2 or sum(productive) / len(productive) >= PRODUCTIVE_MIN
    if len(sections) > 1:
        passed = overall >= PASS_OVERALL and min(scores) >= SECTION_MIN and productive_ok
    else:
        passed = overall >= float(lesson.pass_score or PASS_OVERALL)
    for k, s in sections.items():
        s["passed"] = s["score"] >= (SECTION_MIN if len(sections) > 1 else PASS_OVERALL)
        s["strong"] = s["score"] >= PASS_OVERALL

    course = db.scalar(select(Course).where(Course.id == lesson.module.course_id).options(
        selectinload(Course.modules).selectinload(Module.lessons)))
    weak = _weak_topics(course, by_tag)
    level = course.cefr_level.value if course.cefr_level else "A1"
    result = LevelExamResult(user_id=user.id, course_id=course.id, lesson_id=lesson.id, level=level, sections=sections,
                             overall=Decimal(str(overall)), passed=passed, weak_topics=weak, plan={})
    result.plan = build_plan(db, user, course, lesson, sections, weak, passed)
    result.plan["advice"] = _advice(sections, weak)
    result.plan["variant"] = variant
    result.plan["review"] = completed_exam_review(exercises, latest)
    db.add(result)
    for k, s in sections.items():
        db.add(StudentSkillScore(user_id=user.id, skill=Skill(k), score=Decimal(str(s["score"])), source="level_exam",
                                 source_id=lesson.id))
    db.flush()
    if passed:
        title_en, title_mn = f"{level} exam passed: {overall:.0f}%", f"{level} шалгалтад тэнцлээ: {overall:.0f}%"
        body_en, body_mn = "Your plan for the next level is ready.", "Дараагийн түвшний суралцах төлөвлөгөө бэлэн боллоо."
    else:
        title_en, title_mn = f"{level} exam result: {overall:.0f}%", f"{level} шалгалтын дүн: {overall:.0f}%"
        body_en, body_mn = "We made a revision plan from your answers. Follow it, then retake the exam.", \
            "Таны хариултаар давтлагын төлөвлөгөө гаргалаа. Түүнийг дагаад шалгалтаа дахин өгөөрэй."
    notify(db, user.id, NotificationType.assessment_ready, title_en, title_mn, body_en=body_en, body_mn=body_mn,
           link=f"/exam-results/{result.id}", dedupe_key=f"level-exam:{result.id}")
    return result


ADVICE = {  # how to improve a weak section (our own study tips)
    "grammar": [
        ("Re-read the rule of each unit you missed, then do its exercises again without looking at the answers.",
         "Алдсан нэгж бүрийнхээ дүрмийг дахин уншаад, дасгалыг хариуг харахгүйгээр дахин хийнэ."),
        ("Keep a mistake notebook: write the wrong sentence, the correct one and the rule in one line. Review it twice a week.",
         "Алдааны дэвтэр хөтөл: буруу өгүүлбэр, зөв өгүүлбэр, дүрмийг нэг мөрөнд бич. Долоо хоногт хоёр удаа давт."),
        ("Write five new sentences of your own with each weak structure; real use fixes habits faster than reading.",
         "Сул бүтэц бүрээр өөрийн 5 шинэ өгүүлбэр бич. Бодитоор хэрэглэх нь уншихаас хурдан зуршил засна."),
    ],
    "reading": [
        ("Read the text twice: first quickly for the main idea, then slowly to find the answer to each question.",
         "Бичвэрийг хоёр уншаарай: эхлээд хурдан гол санааг, дараа нь асуулт бүрийн хариултыг олохоор удаан."),
        ("Underline the key words in the question, then find the same or similar words in the text.",
         "Асуултын түлхүүр үгийг зураад, бичвэрээс ижил эсвэл төстэй үгийг ол."),
        ("Read a little every day: short texts at your level, and write down five new words with their meaning.",
         "Өдөр бүр бага багаар унш: өөрийн түвшний богино бичвэр, 5 шинэ үг утгатай нь тэмдэглэ."),
    ],
    "listening": [
        ("Listen to the same short recording three times: first for the general idea, then for details, then with the transcript.",
         "Нэг богино бичлэгийг гурвантаа сонс: эхлээд ерөнхий санаа, дараа нь нарийн мэдээлэл, эцэст нь бичвэрийг харж."),
        ("Before the recording starts, read the questions and underline what kind of answer is needed (a number, a place, a reason).",
         "Бичлэг эхлэхээс өмнө асуултыг уншаад ямар хариулт (тоо, газар, шалтгаан) хэрэгтэйг тэмдэглэ."),
        ("Practise a little every day: 10 minutes of listening is worth more than one long session a week.",
         "Өдөр бүр бага багаар сонс: өдөрт 10 минут нь долоо хоногт нэг удаагийн урт хичээлээс илүү үр дүнтэй."),
    ],
    "speaking": [
        ("Answer in full sentences and add a reason or a short example to every answer; aim to speak for the whole time.",
         "Бүтэн өгүүлбэрээр хариулж, хариулт болгонд шалтгаан эсвэл богино жишээ нэм; хугацааг дүүргэж ярихыг зорь."),
        ("Record yourself answering one question, listen back and write down three mistakes. Say the answer again without them.",
         "Нэг асуултад хариулахаа бичлэг хийж, сонсоод 3 алдаагаа тэмдэглэ. Дараа нь алдаагүй дахин хэл."),
        ("Practise linking ideas aloud with because, but, so, however and for example, and slow down so that each sentence is clear.",
         "because, but, so, however, for example зэрэг холбоосоор санаагаа холбож, өгүүлбэр бүрийг тод байлгахаар удаан ярьж дадал."),
    ],
    "writing": [
        ("Plan before you write: two minutes to list your main points, then an introduction, two body paragraphs and a conclusion.",
         "Бичихийн өмнө 2 минут төлөвлө: гол санаагаа жагсааж, оршил, 2 үндсэн догол мөр, дүгнэлттэй бич."),
        ("Reach the minimum word count and answer every part of the task; then check spelling, verb endings and linking words.",
         "Доод хэмжээний үгийн тоонд хүрч, даалгаврын бүх хэсэгт хариулсны дараа үсэг, үйл үгийн төгсгөл, холбоос үгээ шалга."),
        ("Use a wider range of linkers (however, therefore, for example) and replace repeated words with synonyms.",
         "Холбоос үгийг (however, therefore, for example) илүү олон төрлөөр хэрэглэж, давтагдсан үгийг ойролцоо утгатайгаар соль."),
    ],
}


def _advice(sections: dict, weak: list[dict]) -> list[dict]:
    out = []
    for key in SECTION_ORDER:
        s = sections.get(key)
        if not s or s["strong"]:
            continue
        out.append({"section": key, "score": s["score"], "tips": [{"en": en, "mn": mn} for en, mn in ADVICE[key]]})
    return out


def _weak_topics(course: Course, by_tag: dict[str, list[int]]) -> list[dict]:
    modules = {m.grammar_topic: m for m in course.modules if m.grammar_topic and m.slug != LEVEL_EXAM_SLUG}
    out = []
    for tag, (missed, total) in by_tag.items():
        if not missed:
            continue
        m = modules.get(tag)
        out.append({"tag": tag, "missed": missed, "total": total, "module_id": str(m.id) if m else None,
                    "title": m.title if m else tag.replace("_", " "), "title_mn": (m.title_mn if m else None) or tag.replace("_", " ")})
    out.sort(key=lambda w: (-w["missed"] / w["total"], -w["missed"]))
    return out


def _lesson_item(l: Lesson, skill: str, why_en: str, why_mn: str, minutes: int | None = None) -> dict:
    return {"lesson_id": str(l.id), "title": l.title, "title_mn": l.title_mn or l.title, "skill": skill,
            "minutes": minutes or l.estimated_minutes or 10, "reason_en": why_en, "reason_mn": why_mn, "link": f"/lesson/{l.id}"}


def _published(m: Module) -> list[Lesson]:
    return sorted((l for l in m.lessons if l.is_published), key=lambda l: l.order_index)


def build_plan(db: Session, user: User, course: Course, exam: Lesson, sections: dict, weak: list[dict], passed: bool) -> dict:
    daily = (user.profile.daily_study_minutes if user.profile else None) or 30
    level = course.cefr_level.value if course.cefr_level else "A1"
    nxt = CEFR_ORDER[CEFR_ORDER.index(level) + 1] if level in CEFR_ORDER[:-1] else None
    content = [m for m in sorted(course.modules, key=lambda m: m.order_index) if m.slug != LEVEL_EXAM_SLUG and m.is_published]
    by_id = {str(m.id): m for m in content}
    items: list[dict] = []
    seen: set[str] = set()

    def add(item: dict):
        if item["lesson_id"] not in seen:
            seen.add(item["lesson_id"])
            items.append(item)

    # 1. Grammar units missed in the exam: re-read the rule, practise, redo the check.
    units = weak[:6] if not passed else weak[:3]
    for w in units:
        m = by_id.get(w["module_id"] or "")
        if m is None:
            continue
        why_en = f"You missed {w['missed']} of {w['total']} exam questions on this."
        why_mn = f"Шалгалтад энэ сэдвээр {w['total']} асуултаас {w['missed']}-д алдсан."
        for l in _published(m):
            if l.lesson_type in (LessonType.grammar_explanation, LessonType.revision) or \
                    (not passed and l.lesson_type == LessonType.grammar_exercises):
                add(_lesson_item(l, "grammar", why_en, why_mn))

    # 2. Weak sections: listening and writing lessons from this level.
    for key, ltype, limit in (("reading", LessonType.reading, 3), ("listening", LessonType.listening, 3), ("writing", LessonType.writing, 3),
                              ("speaking", LessonType.speaking, 3)):
        s = sections.get(key)
        if not s or s["strong"]:
            continue
        why_en = f"Your {key} score was {s['score']:.0f}%. Aim for 70% or more."
        why_mn = f"{SECTION_MN[key]} хэсгийн оноо {s['score']:.0f}%. 70%-иас дээш авахыг зорино."
        weak_ids = {w["module_id"] for w in units}
        pool = [l for m in content for l in _published(m) if l.lesson_type == ltype]
        pool.sort(key=lambda l: (str(l.module_id) not in weak_ids, -l.module.order_index))  # weak units first, then the latest
        for l in pool[:limit]:
            add(_lesson_item(l, key, why_en, why_mn))

    kind = "next_level" if passed else "retake"
    if passed and nxt:
        nc = db.scalar(select(Course).where(Course.slug == f"general-{nxt.lower()}").options(
            selectinload(Course.modules).selectinload(Module.lessons)))
        if nc:
            first = [l for m in sorted(nc.modules, key=lambda m: m.order_index) if m.slug != LEVEL_EXAM_SLUG for l in _published(m)]
            for l in first[:8]:
                add(_lesson_item(l, l.skill.value if hasattr(l.skill, "value") else str(l.skill),
                                 f"Start {nxt}: lessons open in order.", f"{nxt} түвшнээ эхлүүлэх: хичээлүүд дарааллаараа нээгдэнэ."))
    elif not passed:
        items.append(_lesson_item(exam, "grammar", "Retake the exam when you have finished the plan.",
                                  "Төлөвлөгөөгөө дуусгаад шалгалтаа дахин өгнө.", minutes=exam.estimated_minutes or 30))
        items[-1]["retake"] = True

    # Spread the items over study weeks (5 days a week at the student's daily minutes).
    budget = max(30, daily * STUDY_DAYS_PER_WEEK)
    used = 0
    for i, it in enumerate(items):
        it["key"] = f"p{i}"
        it["week"] = used // budget + 1
        used += it["minutes"]
    weeks = max([it["week"] for it in items] or [1])
    weak_sections = [k for k in SECTION_ORDER if k in sections and not sections[k]["strong"]]
    if passed:
        s_en = f"You passed {level}." + (f" Start {nxt} and keep working on: {', '.join(weak_sections)}." if weak_sections and nxt
                                          else f" Start {nxt}." if nxt else " You have finished the General English path.")
        s_mn = f"Та {level} түвшинд тэнцлээ." + (f" {nxt} түвшнээ эхлүүлж, дараах хэсгээ сайжруулна: {', '.join(SECTION_MN[k] for k in weak_sections)}."
                                                 if weak_sections and nxt else f" {nxt} түвшнээ эхлүүлээрэй." if nxt else " Ерөнхий англи хэлний бүх түвшнийг дүүргэлээ.")
    else:
        others = [k for k in weak_sections if k != "grammar"]
        parts_en = ([f"revise {len(units)} grammar unit(s)"] if units else []) + ([f"practise {', '.join(others)}"] if others else [])
        parts_mn = ([f"{len(units)} дүрмийн нэгжээ давтаж"] if units else []) + ([f"{', '.join(SECTION_MN[k] for k in others)} хэсгээ сайжруулаад"] if others else [])
        s_en = (" and ".join(parts_en).capitalize() + ", then retake" if parts_en else "Retake") + f" the {level} exam."
        s_mn = (", ".join(parts_mn) + " " if parts_mn else "") + f"{level} шалгалтаа дахин өгнө."
    return {"kind": kind, "level": level, "next_level": nxt if passed else None, "daily_minutes": daily, "weeks": weeks,
            "total_minutes": used, "summary_en": s_en, "summary_mn": s_mn, "items": items}


def done_ids(db: Session, user: User, lesson_ids: list[str], after: datetime) -> set[str]:
    """Plan lessons the student has worked on since the result (answers or completion after it)."""
    ids = [uuid.UUID(i) for i in lesson_ids]
    if not ids:
        return set()
    done = {str(x) for x in db.scalars(select(Answer.lesson_id).where(
        Answer.user_id == user.id, Answer.lesson_id.in_(ids), Answer.created_at > after).distinct())}
    done |= {str(x) for x in db.scalars(select(LessonProgress.lesson_id).where(
        LessonProgress.user_id == user.id, LessonProgress.lesson_id.in_(ids), LessonProgress.completed_at > after))}
    return done


def plan_progress(db: Session, user: User, r: LevelExamResult) -> list[dict]:
    items = [dict(i) for i in (r.plan or {}).get("items", [])]
    done = done_ids(db, user, [i["lesson_id"] for i in items], r.created_at)
    for i in items:
        i["completed"] = i["lesson_id"] in done
    return items


def next_plan_item(db: Session, user: User) -> tuple[LevelExamResult, dict] | None:
    """The first unfinished item of the student's latest exam plan (used by the daily plan)."""
    r = db.scalar(select(LevelExamResult).where(LevelExamResult.user_id == user.id)
                  .order_by(LevelExamResult.created_at.desc()).limit(1))
    if r is None:
        return None
    item = next((i for i in plan_progress(db, user, r) if not i["completed"]), None)
    return (r, item) if item else None


def _summary(r: LevelExamResult) -> dict:
    return {"id": r.id, "level": r.level, "overall": float(r.overall), "passed": r.passed, "sections": r.sections,
            "created_at": r.created_at, "lesson_id": r.lesson_id}


def list_results(db: Session, user: User, level: str | None = None) -> list[dict]:
    q = select(LevelExamResult).where(LevelExamResult.user_id == user.id)
    if level:
        q = q.where(LevelExamResult.level == level.upper())
    return [_summary(r) for r in db.scalars(q.order_by(LevelExamResult.created_at.desc()).limit(50))]


def get_result(db: Session, user: User, result_id: uuid.UUID) -> dict:
    r = db.get(LevelExamResult, result_id)
    if r is None or r.user_id != user.id:
        raise not_found("Exam result")
    items = plan_progress(db, user, r)
    plan = {k: v for k, v in (r.plan or {}).items() if k != "items"}
    done = sum(1 for i in items if i["completed"])
    return {**_summary(r), "weak_topics": r.weak_topics, "plan": {**plan, "items": items, "completed_items": done,
                                                                  "item_count": len(items)},
            "pass_rule": {"overall": PASS_OVERALL, "section_min": SECTION_MIN if len(r.sections) > 1 else None,
                          "productive_min": PRODUCTIVE_MIN if {"writing", "speaking"} <= set(r.sections) else None,
                          "weights": {k: r.sections[k].get("weight") for k in SECTION_ORDER if k in r.sections}}}



# ---- Independent transfer check (Form B): independent evidence recorded next to the exam result, never a level by itself ----
FORM_B_TITLE = "Independent transfer check"
FORM_B_OK = 60  # objective items and the spoken answer together


def is_form_b(lesson: Lesson) -> bool:
    return lesson.module is not None and lesson.module.title.startswith(FORM_B_TITLE)


def record_form_b(db: Session, user: User, lesson: Lesson) -> dict | None:
    """Called after a Form B answer. Once every question of the Form B unit has an answer, the result is stored on the student's latest
    passed exam of the same level: score, status ('confirmed' or 'needs_review') and, when weak, targeted revision. The check never
    awards a level on its own (the full exam does), and the exam is never changed by it."""
    module = lesson.module
    course = module.course
    exam = db.scalar(select(LevelExamResult).where(LevelExamResult.user_id == user.id, LevelExamResult.course_id == course.id,
                                                   LevelExamResult.passed.is_(True)).order_by(LevelExamResult.created_at.desc()).limit(1))
    if exam is None:
        return None
    qs = [q for l in module.lessons for e in l.exercises for q in e.questions]
    if not qs:
        return None
    latest: dict[uuid.UUID, Answer] = {}
    for a in db.scalars(select(Answer).where(Answer.user_id == user.id, Answer.question_id.in_([q.id for q in qs]),
                                             Answer.created_at > exam.created_at).order_by(Answer.created_at)):
        latest[a.question_id] = a
    if any(q.id not in latest for q in qs):
        return None
    objective = [q for q in qs if grading.is_objective(q)]
    obj_pct = _pct(sum(1 for q in objective if latest[q.id].is_correct), len(objective)) if objective else None
    speak = [q for q in qs if q.question_type == QuestionType.open_speaking]
    sp_scores = []
    for q in speak:
        sa = db.scalar(select(SpeakingAttempt).where(SpeakingAttempt.user_id == user.id, SpeakingAttempt.question_id == q.id)
                       .order_by(SpeakingAttempt.created_at.desc()).limit(1))
        sp_scores.append(score_speaking(sa.transcript if sa else None, q.min_words, sa.duration_seconds if sa else None)["score"])
    sp = round(sum(sp_scores) / len(sp_scores), 1) if sp_scores else None
    parts = [x for x in (obj_pct, sp) if x is not None]
    score = round(sum(parts) / len(parts), 1) if parts else 0.0
    status = "confirmed" if score >= FORM_B_OK else "needs_review"
    plan = dict(exam.plan or {})
    plan["form_b"] = {"score": score, "objective": obj_pct, "speaking": sp, "status": status, "min": FORM_B_OK}
    if status == "needs_review":
        weak_skill = "speaking" if sp is not None and sp < FORM_B_OK and (obj_pct is None or sp <= obj_pct) else "grammar"
        ltype = LessonType.speaking if weak_skill == "speaking" else LessonType.revision
        content = [m for m in sorted(course.modules, key=lambda m: m.order_index) if m.slug != LEVEL_EXAM_SLUG and m.is_published
                   and not m.title.startswith(FORM_B_TITLE)]
        have = {i["lesson_id"] for i in plan.get("items", [])}
        extra = [l for m in content for l in _published(m) if l.lesson_type == ltype and str(l.id) not in have][:3]
        items = list(plan.get("items", []))
        week = max([i.get("week", 1) for i in items] or [0]) + 1
        for k, l in enumerate(extra):
            it = _lesson_item(l, weak_skill, "Your independent transfer check was below the target; practise this again.",
                              "Бие даасан шалгалтын дүн зорилтоос доогуур байсан тул үүнийг дахин давт.")
            it.update(key=f"fb{k}", week=week)
            items.append(it)
        plan["items"] = items
        plan["form_b"]["revision_skill"] = weak_skill
    exam.plan = plan
    if status == "needs_review":
        notify(db, user.id, NotificationType.assessment_ready, "Independent check: some revision is needed",
               "Бие даасан шалгалт: давтлага шаардлагатай",
               body_en="Your transfer check was below the target. Your plan now includes extra revision on your weak skills.",
               body_mn="Бие даасан шалгалтын дүн зорилтоос доогуур байна. Сул талуудаар давтлага төлөвлөгөөнд нэмэгдлээ.",
               link=f"/exam-results/{exam.id}", dedupe_key=f"form-b:{exam.id}")
    db.flush()
    return plan["form_b"]
