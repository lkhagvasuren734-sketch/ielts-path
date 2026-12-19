import uuid

from fastapi import APIRouter, Response
from pydantic import BaseModel, Field

from app.api.deps import DB, PremiumUser
from app.models.enums import VocabStatus
from app.services import vocabulary, word_images
from app.api.english_only import EnglishOnlyRoute

router = APIRouter(route_class=EnglishOnlyRoute, prefix="/vocabulary", tags=["vocabulary"])


class ReviewIn(BaseModel):
    quality: int = Field(ge=0, le=5)


@router.get("/today")
def today(user: PremiumUser, db: DB) -> dict:
    """Words due for review (spaced repetition) plus today's new words for the student's level."""
    return vocabulary.daily_set(db, user)


@router.post("/{vocabulary_id}/review")
def review(vocabulary_id: uuid.UUID, data: ReviewIn, user: PremiumUser, db: DB) -> dict:
    return vocabulary.review(db, user, vocabulary_id, data.quality)


@router.get("/mine")
def mine(user: PremiumUser, db: DB, status: VocabStatus | None = None) -> list[dict]:
    return vocabulary.word_list(db, user, status.value if status else None)


@router.get("/{vocabulary_id}/image")
def image(vocabulary_id: uuid.UUID, user: PremiumUser, db: DB) -> Response:
    return Response(content=word_images.get_image(db, vocabulary_id), media_type="image/webp", headers={"Cache-Control": "private, max-age=86400"})
