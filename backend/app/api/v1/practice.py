import uuid

from fastapi import APIRouter, BackgroundTasks

from app.api.deps import DB, CurrentUser
from app.schemas.practice import ExerciseResult, ExerciseSubmitIn
from app.services import ai_feedback
from app.services.practice import submit_exercise

router = APIRouter(tags=["practice"])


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
    lines = []
    for raw in ex.audio_transcript.splitlines():
        raw = raw.strip()
        if not raw:
            continue
        speaker, _, text = raw.partition(":") if ":" in raw[:30] else ("", "", raw)
        lines.append({"speaker": speaker.strip() or None, "text": (text or raw).strip()})
    return {"exercise_id": ex.id, "lines": lines, "synthetic": ex.audio_url is None}
