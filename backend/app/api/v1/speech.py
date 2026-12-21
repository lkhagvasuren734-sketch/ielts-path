"""Server-side speech recognition for speaking answers (OpenAI)."""
from fastapi import APIRouter, UploadFile

from app.api.deps import CurrentUser
from app.services import stt

router = APIRouter(prefix="/speech", tags=["speech"])


@router.get("/config")
def config(user: CurrentUser) -> dict:
    return {"server": stt.enabled()}


@router.post("/transcribe")
async def transcribe(file: UploadFile, user: CurrentUser) -> dict:
    data = await file.read(stt.MAX_BYTES + 1)
    return {"text": stt.transcribe(data, file.filename or "answer.webm", file.content_type or "audio/webm")}
