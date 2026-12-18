import uuid

from fastapi import APIRouter, BackgroundTasks

from app.api.deps import DB, CurrentUser
from app.schemas.practice import ExerciseResult, ExerciseSubmitIn, QuestionCheckIn
from app.services import ai_feedback
from app.services.practice import submit_exercise
from app.api.english_only import EnglishOnlyRoute

router = APIRouter(route_class=EnglishOnlyRoute, tags=["practice"])


@router.post("/exercises/{exercise_id}/submit", response_model=ExerciseResult)
def submit(exercise_id: uuid.UUID, data: ExerciseSubmitIn, user: CurrentUser, db: DB, background: BackgroundTasks):
    """Grade a lesson exercise and return immediate feedback with explanations for wrong answers.

    Writing and speaking answers also get AI feedback in the background when it is configured."""
    result = submit_exercise(db, user, exercise_id, data)
    for target_type, target_id in result.pop("ai_jobs"):
        background.add_task(ai_feedback.run_job, target_type, target_id)
    return result


@router.get("/exercises/{exercise_id}/audio-file")
def audio_file(exercise_id: uuid.UUID, user: CurrentUser, db: DB):
    from fastapi import Response
    from app.core.errors import not_found
    from app.models import Exercise
    from app.services import curriculum, tts
    ex = db.get(Exercise, exercise_id)
    if ex is None:
        raise not_found("Audio")
    if ex.lesson_id:
        curriculum.open_lesson(db, user, ex.lesson_id)
    else:
        from app.services.placement import ensure_assessment_access
        ensure_assessment_access(db, user, ex)
    return Response(tts.get_exercise_audio(db, exercise_id), media_type="audio/mpeg",
                    headers={"Cache-Control": "private, max-age=3600", "Accept-Ranges": "none"})


@router.get("/exercises/{exercise_id}/audio-script")
def audio_script(exercise_id: uuid.UUID, user: CurrentUser, db: DB) -> dict:
    """Script used for browser text-to-speech while studio recordings are not yet uploaded."""
    from app.core.errors import not_found
    from app.models import Exercise
    from app.services import curriculum
    ex = db.get(Exercise, exercise_id)
    if ex is None or not ex.audio_transcript:
        raise not_found("Audio")
    if ex.lesson_id:
        curriculum.open_lesson(db, user, ex.lesson_id)
    else:
        from app.services.placement import ensure_assessment_access
        ensure_assessment_access(db, user, ex)
    from app.services import tts
    lines = [{"speaker": sp or None, "text": text} for sp, text in tts.parse_script(ex.audio_transcript)]
    return {"exercise_id": ex.id, "lines": lines, "synthetic": ex.audio_url is None}


@router.post("/questions/{question_id}/check")
def check_question(question_id: uuid.UUID, data: QuestionCheckIn, user: CurrentUser, db: DB) -> dict:
    """Check the extra practice question shown with feedback. Nothing is saved; level-exam questions are never offered."""
    from app.core.errors import not_found
    from app.models import Exercise, Question
    from app.services import answer_feedback, curriculum, grading
    from app.services.levels import is_level_exam
    q = db.get(Question, question_id)
    ex = db.get(Exercise, q.exercise_id) if q else None
    if q is None or ex is None or ex.lesson_id is None or not grading.is_objective(q):
        raise not_found("Question")
    lesson, _ = curriculum.open_lesson(db, user, ex.lesson_id)  # same access and lock rules as the lesson
    if is_level_exam(lesson):
        raise not_found("Question")
    return answer_feedback.check(db, q, {k: v for k, v in {"key": data.key, "text": data.text}.items() if v is not None})
