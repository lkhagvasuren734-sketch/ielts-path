"""Lesson exercise submission: grade, save answers, update progress, activity and streak."""
import uuid
from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.dialects.postgresql import distinct_on
from sqlalchemy.orm import Session, selectinload

from app.core.errors import AppError, not_found
from app.models import (
    AIFeedback, Answer, Exercise, Lesson, LessonProgress, ListeningAttempt, SpeakingAttempt, User, WritingSubmission,
)
from app.models.enums import AIFeedbackTarget, FeedbackStatus, ProgressStatus, QuestionType, Track
from app.schemas.practice import ExerciseSubmitIn
from app.services.levels import is_level_exam, promote_after_exam
from app.services import ai_feedback, answer_diagnosis, answer_feedback, curriculum, grading, level_exam, mn_policy, text_notes
from app.services.access import utcnow
from app.services.activity import record_activity
from app.services.writing_rubric import score_writing

from app.services.learning_engine import on_exercise_graded

# "Write to a friend about your last holiday. What went wrong?" has too few topic words to call an answer off topic. Exams keep the stricter rule.
LESSON_TOPIC_WORDS = 6
HOOKS: list = [on_exercise_graded]  # post-submission hooks (adaptive engine)


def _pct(correct: int, total: int) -> Decimal | None:
    return (Decimal(correct) * 100 / Decimal(total)).quantize(Decimal("0.01")) if total else None


def submit_exercise(db: Session, user: User, exercise_id: uuid.UUID, data: ExerciseSubmitIn) -> dict:
    ex = db.scalar(select(Exercise).where(Exercise.id == exercise_id).options(selectinload(Exercise.questions)))
    if ex is None or ex.lesson_id is None:
        raise not_found("Exercise")
    lesson, nav = curriculum.open_lesson(db, user, ex.lesson_id)  # enforces access + locks
    questions = {q.id: q for q in ex.questions}
    results, correct, objective_total = [], 0, 0
    fb_cache: dict = {}
    ai_jobs: list[ai_feedback.Job] = []
    seen: set[uuid.UUID] = set()
    exam, english_only = is_level_exam(lesson), mn_policy.hides_mn(lesson.module.course)
    missed_before = set() if exam else _missed_before(db, user, questions)
    for a in data.answers:
        q = questions.get(a.question_id)
        if q is None or a.question_id in seen:
            raise AppError("invalid_question", "Answer does not belong to this exercise", 422,
                           "Хариулт энэ дасгалд хамаарахгүй байна")
        seen.add(a.question_id)
        response = {k: v for k, v in {"key": a.key, "text": a.text, "transcript": a.transcript}.items() if v is not None}
        is_correct = grading.grade(q, response)
        item = {"question_id": q.id, "is_correct": is_correct, "your_answer": a.text or a.transcript or a.key,
                "correct_answer": None, "explanation_en": None, "explanation_mn": None}
        if is_correct is not None:
            objective_total += 1
            correct += int(is_correct)
            item.update(correct_answer=grading.display_answer(q), explanation_en=q.explanation_en,
                        explanation_mn=None if english_only else q.explanation_mn)
            if q.options and a.key:
                item["your_answer"] = next((o["text"] for o in q.options if o["key"] == a.key), a.key)
            if not is_correct and not exam:
                item["feedback"] = answer_feedback.build(db, q, lesson, item["your_answer"], item["correct_answer"], fb_cache)
                if english_only:  # else a general Mongolian hint hides the English explanation of this answer
                    item["feedback"] = mn_policy.scrub(item["feedback"])
        elif q.question_type == QuestionType.open_writing:
            text = (a.text or "").strip()
            words = len(text.split())
            if words == 0:
                raise AppError("empty_writing", "Please write your answer first", 422, "Эхлээд хариултаа бичнэ үү")
            rub = score_writing(text, q.min_words, prompt=q.prompt, min_topic_words=3 if exam else LESSON_TOPIC_WORDS)
            rub["notes"] = text_notes.notes(text, prompt=q.prompt, min_words=q.min_words,
                                            earlier=_earlier_notes(db, user, AIFeedbackTarget.writing_submission))
            ws = WritingSubmission(user_id=user.id, lesson_id=lesson.id, question_id=q.id, task_type=_writing_task_type(lesson, q),
                                   prompt=q.prompt, text=text, word_count=words, feedback_status=FeedbackStatus.ready,
                                   score=Decimal(str(rub["score"])))
            db.add(ws)
            db.flush()
            db.add(AIFeedback(user_id=user.id, target_type=AIFeedbackTarget.writing_submission, target_id=ws.id,
                              status=FeedbackStatus.ready, provider="rubric", feedback=rub))
            item["rubric"] = rub
            if job := ai_feedback.queue_writing(db, user, ws):
                ai_jobs.append(job)
            item.update(submission_id=ws.id, feedback_status=ws.feedback_status.value)
        elif q.question_type == QuestionType.open_speaking:
            sa = SpeakingAttempt(user_id=user.id, lesson_id=lesson.id, question_id=q.id, part=_speaking_part(lesson), prompt=q.prompt,
                                 transcript=(a.transcript or "").strip() or None, duration_seconds=a.duration_seconds,
                                 feedback_status=FeedbackStatus.pending)
            db.add(sa)
            db.flush()
            if own := text_notes.notes(sa.transcript, prompt=q.prompt, min_words=q.min_words, speaking=True, duration=sa.duration_seconds,
                                       earlier=_earlier_notes(db, user, AIFeedbackTarget.speaking_attempt)):
                db.add(AIFeedback(user_id=user.id, target_type=AIFeedbackTarget.speaking_attempt, target_id=sa.id,
                                  status=FeedbackStatus.ready, provider="rubric", feedback={"notes": own, "method": "transcript_notes"}))
            if job := ai_feedback.queue_speaking(db, user, sa):
                ai_jobs.append(job)
            item.update(submission_id=sa.id, feedback_status=sa.feedback_status.value)
        db.add(Answer(user_id=user.id, question_id=q.id, lesson_id=lesson.id, response=response, is_correct=is_correct,
                      score=None if is_correct is None else float(is_correct), grammar_tag=q.grammar_tag))
        results.append(item)

    if ex.audio_transcript or ex.audio_url:
        db.add(ListeningAttempt(user_id=user.id, exercise_id=ex.id, lesson_id=lesson.id, correct_count=correct,
                                total_count=objective_total, score=_pct(correct, objective_total) or 0,
                                plays_used=data.plays_used or 0, duration_seconds=data.time_spent_seconds))
    db.flush()
    progress, completed_now, exam_result = _update_lesson_progress(db, user, lesson, data.time_spent_seconds)
    record_activity(db, user, minutes=max(1, round(data.time_spent_seconds / 60)) if data.time_spent_seconds else 0,
                    lessons_completed=int(completed_now), questions_answered=len(results))
    for hook in HOOKS:
        hook(db, user, lesson, ex, results)
    if level_exam.is_form_b(lesson):
        level_exam.record_form_b(db, user, lesson)
    db.commit()
    wrong = [r for r in results if r["is_correct"] is False]
    focus = None if exam else answer_diagnosis.focus([((r.get("feedback") or {}).get("diagnosis") or {}).get("kind") for r in wrong])
    improved = answer_diagnosis.improvement(len(missed_before), sum(1 for r in results if r["is_correct"] and r["question_id"] in missed_before))
    if english_only:
        focus, improved = mn_policy.scrub(focus), mn_policy.scrub(improved)
    return {
        "exercise_id": ex.id, "correct": correct, "total_objective": objective_total,
        "score": _pct(correct, objective_total), "results": results, "lesson_status": progress.status,
        "lesson_score": progress.last_score, "lesson_completed_now": completed_now,
        "needs_extra_practice": progress.needs_extra_practice, "next_lesson_id": nav["next"],
        "level_up": (user.profile.current_level if completed_now and is_level_exam(lesson) and user.profile else None),
        "exam_result_id": exam_result.id if exam_result else None,
        "ai_jobs": ai_jobs, "focus": focus, "improvement": improved,
    }


def _missed_before(db: Session, user: User, question_ids) -> set[uuid.UUID]:
    """Questions of this exercise whose latest answer so far was wrong."""
    latest = db.execute(select(Answer.question_id, Answer.is_correct).where(Answer.user_id == user.id, Answer.question_id.in_(list(question_ids)))
                        .ext(distinct_on(Answer.question_id)).order_by(Answer.question_id, Answer.created_at.desc()))
    return {qid for qid, ok in latest if ok is False}


def _earlier_notes(db: Session, user: User, kind: AIFeedbackTarget) -> list[dict]:
    """The notes on the student's previous text, to see which mistakes come back."""
    fb = db.scalar(select(AIFeedback.feedback).where(AIFeedback.user_id == user.id, AIFeedback.target_type == kind, AIFeedback.provider == "rubric")
                   .order_by(AIFeedback.created_at.desc()).limit(1))
    return (fb or {}).get("notes") or []


def _is_ielts(lesson: Lesson) -> bool:
    return lesson.module is not None and lesson.module.course.track == Track.ielts_academic


def _writing_task_type(lesson: Lesson, q) -> str:
    if _is_ielts(lesson):
        return "ielts_task2" if (q.min_words or 0) >= 250 else "ielts_task1"
    return lesson.lesson_type.value


def _speaking_part(lesson: Lesson) -> str:
    if _is_ielts(lesson):
        for part in ("part-1", "part-2", "part-3"):
            if lesson.slug.startswith(part):
                return part.replace("-", "")
    return "lesson"


def _update_lesson_progress(db: Session, user: User, lesson: Lesson, seconds: int):
    lesson = db.scalar(select(Lesson).where(Lesson.id == lesson.id).options(
        selectinload(Lesson.exercises).selectinload(Exercise.questions)))
    qs = [q for e in lesson.exercises for q in e.questions]
    objective_ids = [q.id for q in qs if grading.is_objective(q)]
    open_ids = [q.id for q in qs if not grading.is_objective(q)]
    latest: dict[uuid.UUID, Answer] = {}
    for ans in db.scalars(select(Answer).where(Answer.user_id == user.id, Answer.lesson_id == lesson.id,
                                               Answer.attempt_id.is_(None)).order_by(Answer.created_at)):
        latest[ans.question_id] = ans
    answered_obj = [latest[i] for i in objective_ids if i in latest]
    open_done = all(i in latest for i in open_ids)
    score = _pct(sum(1 for a in answered_obj if a.is_correct), len(objective_ids)) if objective_ids else None

    p = db.scalar(select(LessonProgress).where(LessonProgress.user_id == user.id, LessonProgress.lesson_id == lesson.id)
                  .with_for_update())
    now = utcnow()
    if p is None:
        p = LessonProgress(user_id=user.id, lesson_id=lesson.id, status=ProgressStatus.in_progress, attempts=0,
                           time_spent_seconds=0, started_at=now)
        db.add(p)
    p.attempts += 1
    p.time_spent_seconds += seconds
    if score is not None:
        p.last_score = score
        p.best_score = max(p.best_score or Decimal(0), score)
    all_obj_answered = len(answered_obj) == len(objective_ids)
    passed = score is None or score >= lesson.pass_score
    completed_now = False
    exam_result = None
    if is_level_exam(lesson):
        # A level exam is scored per attempt (all sections answered since the last result), not per question.
        exam_result = level_exam.evaluate(db, user, lesson)
        if exam_result is None:
            if p.status == ProgressStatus.not_started:
                p.status = ProgressStatus.in_progress
            db.flush()
            return p, False, None
        p.last_score = exam_result.overall
        p.best_score = max(p.best_score or Decimal(0), exam_result.overall)
        passed, all_obj_answered, open_done = exam_result.passed, True, True
    if all_obj_answered and open_done:
        if passed and p.status != ProgressStatus.completed:
            p.status, p.completed_at, completed_now = ProgressStatus.completed, now, True
            if is_level_exam(lesson):
                promote_after_exam(db, user, lesson, p.last_score)
        p.needs_extra_practice = not passed
    elif p.status == ProgressStatus.not_started:
        p.status = ProgressStatus.in_progress
    db.flush()
    return p, completed_now, exam_result
