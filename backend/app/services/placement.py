"""Placement assessment: start, submit, grade, report, and update the student's learning profile."""
import re
import uuid
from datetime import timedelta
from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.core.errors import AppError, not_found
from app.models import (
    Answer, Assessment, AssessmentAttempt, AssessmentResult, Exercise, ListeningAttempt, StudentSkillScore, User,
    WritingSubmission,
)
from app.models.enums import CEFR_ORDER, AssessmentKind, AttemptStatus, FeedbackStatus, NotificationType, QuestionType, Skill
from app.services import adaptive, grading
from app.services.access import utcnow
from app.services.notifications import notify
from app.services.profile import get_or_create_profile
from app.services.writing_rubric import score_writing

B1_PLUS = ("B1", "B2", "C1", "C2")
SECTION_WEIGHTS = {"grammar": 0.4, "writing": 0.3, "listening": 0.3}
GRACE_MINUTES = 5
DISCLAIMER_EN = ("This short placement test estimates your CEFR level to build your learning path. "
                 "It is not an official IELTS score and does not predict an exact IELTS band.")
DISCLAIMER_MN = ("Энэхүү богино шалгалт нь таны суралцах замыг гаргахын тулд CEFR түвшинг тооцоолно. "
                 "Энэ нь албан ёсны IELTS оноо биш бөгөөд IELTS-ийн яг оноог таамаглахгүй.")
SKILL_MN = {"grammar": "Дүрэм", "writing": "Бичих", "listening": "Сонсох", "reading": "Унших",
            "speaking": "Ярих", "vocabulary": "Үгсийн сан"}


def ensure_assessment_access(db: Session, user: User, ex: Exercise) -> None:
    if ex.assessment is None or not ex.assessment.is_published:
        raise not_found("Assessment")
    open_attempt = db.scalar(select(AssessmentAttempt.id).where(
        AssessmentAttempt.user_id == user.id, AssessmentAttempt.assessment_id == ex.assessment_id,
        AssessmentAttempt.status == AttemptStatus.in_progress))
    if open_attempt is None:
        raise AppError("attempt_required", "Start the assessment first", 409, "Эхлээд шалгалтаа эхлүүлнэ үү")


def get_placement(db: Session) -> Assessment:
    a = db.scalar(select(Assessment).where(Assessment.kind == AssessmentKind.placement, Assessment.is_published.is_(True))
                  .options(selectinload(Assessment.exercises).selectinload(Exercise.questions))
                  .order_by(Assessment.created_at.desc()).limit(1))
    if a is None:
        raise not_found("Placement assessment")
    return a


def public_assessment(a: Assessment) -> dict:
    return {
        "id": a.id, "slug": a.slug, "title": a.title, "title_mn": a.title_mn, "description": a.description,
        "description_mn": a.description_mn, "time_limit_minutes": a.time_limit_minutes,
        "sections": [{
            "id": e.id, "title": e.title, "section": (e.data or {}).get("section", e.skill.value), "skill": e.skill,
            "instructions_en": e.instructions_en, "instructions_mn": e.instructions_mn, "exercise_type": e.exercise_type,
            "audio_url": e.audio_url, "has_audio_transcript": bool(e.audio_transcript), "max_plays": e.max_plays,
            "passage": e.passage, "data": e.data, "order_index": e.order_index, "title_mn": None,
            "questions": [{"id": q.id, "order_index": q.order_index, "question_type": q.question_type, "prompt": q.prompt,
                           "prompt_mn": q.prompt_mn, "options": q.options, "points": q.points, "min_words": q.min_words}
                          for q in e.questions],
        } for e in a.exercises],
    }


def start_attempt(db: Session, user: User) -> AssessmentAttempt:
    a = get_placement(db)
    existing = db.scalar(select(AssessmentAttempt).where(
        AssessmentAttempt.user_id == user.id, AssessmentAttempt.assessment_id == a.id,
        AssessmentAttempt.status == AttemptStatus.in_progress))
    if existing:
        limit = timedelta(minutes=(a.time_limit_minutes or 60) + GRACE_MINUTES)
        if utcnow() - existing.started_at <= limit * 2:
            return existing  # resume
        existing.status = AttemptStatus.abandoned
    attempt = AssessmentAttempt(user_id=user.id, assessment_id=a.id, status=AttemptStatus.in_progress, started_at=utcnow())
    db.add(attempt)
    db.commit()
    return attempt


def _required_word(prompt: str) -> str | None:
    m = re.search(r"using '([A-Za-z ]+)'", prompt)
    return m.group(1) if m else None


def submit_attempt(db: Session, user: User, attempt_id: uuid.UUID, answers: list) -> AssessmentResult:
    attempt = db.scalar(select(AssessmentAttempt).where(AssessmentAttempt.id == attempt_id).with_for_update())
    if attempt is None or attempt.user_id != user.id:
        raise not_found("Attempt")
    if attempt.status != AttemptStatus.in_progress:
        raise AppError("attempt_closed", "This attempt has already been submitted", 409, "Энэ оролдлого аль хэдийн илгээгдсэн")
    a = db.scalar(select(Assessment).where(Assessment.id == attempt.assessment_id)
                  .options(selectinload(Assessment.exercises).selectinload(Exercise.questions)))
    now = utcnow()
    overtime = bool(a.time_limit_minutes) and now - attempt.started_at > timedelta(minutes=a.time_limit_minutes + GRACE_MINUTES)
    given = {x.question_id: x for x in answers}
    q_index = {q.id: (e, q) for e in a.exercises for q in e.questions}
    if any(qid not in q_index for qid in given):
        raise AppError("invalid_question", "Answer does not belong to this assessment", 422, "Хариулт энэ шалгалтад хамаарахгүй")

    sections: dict[str, dict] = {}
    mistakes: dict[str, int] = {}
    for e in a.exercises:
        sec = (e.data or {}).get("section", e.skill.value)
        st = sections.setdefault(sec, {"earned": 0.0, "possible": 0.0, "answered": 0, "total": 0, "details": []})
        for q in e.questions:
            st["total"] += 1
            x = given.get(q.id)
            response = {k: v for k, v in {"key": getattr(x, "key", None), "text": getattr(x, "text", None)}.items() if v}
            if q.question_type == QuestionType.open_writing:
                text = (response.get("text") or "").strip()
                rub = score_writing(text, q.min_words, _required_word(q.prompt), prompt=q.prompt)
                st["earned"] += rub["score"] / 100 * q.points
                st["possible"] += q.points
                st["answered"] += int(bool(text))
                st["details"].append({"question_id": str(q.id), "rubric": rub})
                if text:
                    db.add(WritingSubmission(user_id=user.id, question_id=q.id, attempt_id=attempt.id, task_type="placement",
                                             prompt=q.prompt, text=text, word_count=rub["word_count"],
                                             feedback_status=FeedbackStatus.pending, score=Decimal(str(rub["score"]))))
                db.add(Answer(user_id=user.id, question_id=q.id, attempt_id=attempt.id, response=response,
                              is_correct=None, score=rub["score"] / 100))
                continue
            ok = grading.grade(q, response) if response else False
            # Harder questions count more, so the estimate reflects level, not just accuracy.
            weight = q.points * (0.75 + 0.25 * q.difficulty)
            st["possible"] += weight
            st["earned"] += weight if ok else 0
            st["answered"] += int(bool(response))
            if not ok and q.grammar_tag:
                mistakes[q.grammar_tag] = mistakes.get(q.grammar_tag, 0) + 1
            db.add(Answer(user_id=user.id, question_id=q.id, attempt_id=attempt.id, response=response or {"skipped": True},
                          is_correct=bool(ok), score=float(bool(ok)), grammar_tag=q.grammar_tag))
        if e.audio_transcript or e.audio_url:
            obj = [q for q in e.questions if grading.is_objective(q)]
            correct = sum(1 for q in obj if given.get(q.id) and grading.grade(q, {"key": given[q.id].key, "text": given[q.id].text}))
            db.add(ListeningAttempt(user_id=user.id, exercise_id=e.id, attempt_id=attempt.id, correct_count=correct,
                                    total_count=len(obj), score=Decimal(correct * 100 / len(obj)).quantize(Decimal("0.01")) if obj else 0))

    pct = {s: round(v["earned"] / v["possible"] * 100, 1) if v["possible"] else 0.0 for s, v in sections.items()}
    overall = round(sum(pct.get(s, 0) * w for s, w in SECTION_WEIGHTS.items()) / sum(SECTION_WEIGHTS[s] for s in SECTION_WEIGHTS if s in pct), 1)
    cefr = adaptive.estimate_cefr(overall)
    weakest_skill = adaptive.weakest(pct)
    weights = adaptive.focus_weights({**pct})
    top_mistakes = sorted(mistakes.items(), key=lambda kv: -kv[1])[:5]

    report = {
        "sections": {s: {"score": pct[s], "answered": v["answered"], "total": v["total"]} for s, v in sections.items()},
        "writing_rubric": [d["rubric"] for d in sections.get("writing", {}).get("details", [])],
        "grammar_topics_to_review": [t for t, _ in top_mistakes],
        "focus_weights": weights,
        "overtime": overtime,
        "writing_method": "automatic_rubric",
        "recommendations": _recommendations(pct, weakest_skill, cefr.value, top_mistakes),
        "disclaimer_en": DISCLAIMER_EN, "disclaimer_mn": DISCLAIMER_MN,
    }
    # Entry to B1 and above goes through this test: below B1, the student studies A2 or A1 first.
    prof = get_or_create_profile(db, user)
    wanted = prof.self_reported_level.value if prof.self_reported_level else None
    reached_b1 = CEFR_ORDER.index(cefr.value) >= CEFR_ORDER.index("B1")
    report["entry"] = {
        "target_level": wanted if wanted in B1_PLUS else "B1",
        "passed": reached_b1,
        "placed_level": cefr.value,
        "recommended_levels": [] if reached_b1 else (["A2", "A1"] if cefr.value == "A2" else ["A1", "A2"]),
    }
    if not reached_b1:
        report["recommendations"].insert(0, {
            "en": f"You did not reach B1 this time. Please study at A2 or A1 first (we recommend {cefr.value}). "
                  "Pass the A2 level exam, or retake this test later, to enter B1.",
            "mn": f"Та энэ удаа B1 түвшинд нэвтэрч чадсангүй. A2 эсвэл A1 түвшинд суралцана уу (танд {cefr.value} түвшинг санал болгож байна). "
                  "A2 түвшний шалгалтад тэнцэх эсвэл энэ шалгалтыг дахин өгч B1 түвшинд нэвтэрнэ."})
    result = AssessmentResult(
        attempt_id=attempt.id, user_id=user.id, overall_score=Decimal(str(overall)),
        grammar_score=Decimal(str(pct.get("grammar", 0))), writing_score=Decimal(str(pct.get("writing", 0))),
        listening_score=Decimal(str(pct.get("listening", 0))), estimated_cefr=cefr,
        weakest_skill=Skill(weakest_skill) if weakest_skill else None, report=report)
    db.add(result)
    attempt.status, attempt.submitted_at, attempt.graded_at = AttemptStatus.graded, now, now
    for skill in ("grammar", "writing", "listening"):
        if skill in pct:
            db.add(StudentSkillScore(user_id=user.id, skill=Skill(skill), score=Decimal(str(pct[skill])),
                                     source="placement", source_id=attempt.id))

    p = get_or_create_profile(db, user)
    p.current_level = cefr
    p.placement_required = False
    p.placement_completed_at = now
    notify(db, user.id, NotificationType.assessment_ready, "Your placement report is ready",
           "Түвшин тогтоох шалгалтын тайлан бэлэн боллоо",
           f"Estimated level: {cefr.value}. Your learning path has been updated." if reached_b1 else
           f"Estimated level: {cefr.value}. You did not reach B1 this time: please study at A2 or A1.",
           f"Тооцоолсон түвшин: {cefr.value}. Таны суралцах зам шинэчлэгдлээ." if reached_b1 else
           f"Тооцоолсон түвшин: {cefr.value}. Та B1 түвшинд нэвтэрч чадсангүй: A2 эсвэл A1 түвшинд суралцана уу.",
           link=f"/placement/result/{attempt.id}")
    db.commit()
    db.refresh(result)
    return result


def _recommendations(pct: dict, weakest_skill: str | None, cefr: str, mistakes: list) -> list[dict]:
    recs = []
    if weakest_skill:
        recs.append({"en": f"Your weakest skill is {weakest_skill}. Your daily plan will give it extra time, while you keep practising all skills.",
                     "mn": f"Таны хамгийн сул чадвар: {SKILL_MN.get(weakest_skill, weakest_skill)}. Өдөр тутмын төлөвлөгөөнд үүнд илүү цаг өгөх ч бусад чадвараа ч мөн хөгжүүлнэ."})
    if mistakes:
        topics = ", ".join(t.replace("_", " ") for t, _ in mistakes[:3])
        recs.append({"en": f"Review these grammar topics first: {topics}.",
                     "mn": f"Эдгээр дүрмийн сэдвийг эхэлж давтаарай: {topics}."})
    if cefr in ("A1", "A2", "B1"):
        recs.append({"en": f"Start with the {cefr} General English course to build your foundation before IELTS practice.",
                     "mn": f"IELTS дасгалаас өмнө суурь чадвараа {cefr} ерөнхий англи хэлний сургалтаар бэхжүүлээрэй."})
    else:
        recs.append({"en": f"Continue with the {cefr} course and start IELTS Academic practice alongside it.",
                     "mn": f"{cefr} сургалтаа үргэлжлүүлэхийн зэрэгцээ IELTS Академик дасгалыг эхлүүлээрэй."})
    return recs


def result_payload(r: AssessmentResult) -> dict:
    return {
        "attempt_id": r.attempt_id, "created_at": r.created_at, "overall_score": r.overall_score,
        "grammar_score": r.grammar_score, "writing_score": r.writing_score, "listening_score": r.listening_score,
        "estimated_cefr": r.estimated_cefr, "weakest_skill": r.weakest_skill, "report": r.report,
    }
