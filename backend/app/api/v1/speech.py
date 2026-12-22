"""Server-side speech recognition for speaking answers (OpenAI)."""
from fastapi import APIRouter, UploadFile
from fastapi.concurrency import run_in_threadpool

from app.api.deps import DB, CurrentUser
from app.core.rate_limit import limiter, rate_limited
from app.services import stt

PER_MINUTE, PER_DAY = 10, 150  # recordings per student: every one costs money

router = APIRouter(prefix="/speech", tags=["speech"])


@router.get("/config")
def config(user: CurrentUser) -> dict:
    return {"server": stt.enabled()}


@router.post("/transcribe")
async def transcribe(file: UploadFile, user: CurrentUser, db: DB) -> dict:
    if stt.enabled() and not (limiter.hit(f"stt-minute:{user.id}", PER_MINUTE, 60)
                              and limiter.hit(f"stt-day:{user.id}", PER_DAY, 86400)):
        raise rate_limited()
    data = await file.read(stt.MAX_BYTES + 1)
    db.commit()  # give the database connection back: the call below can take a minute
    # In a worker thread: called directly it would stop the whole API for everybody until OpenAI answers.
    text = await run_in_threadpool(stt.transcribe, data, file.filename or "answer.webm", file.content_type or "audio/webm")
    return {"text": text}
