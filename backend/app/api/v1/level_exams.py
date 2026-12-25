"""Level exam results and the study plan built from each one."""
import uuid

from fastapi import APIRouter, Query

from app.api.deps import DB, CurrentUser
from app.services import level_exam
from app.api.english_only import EnglishOnlyRoute

router = APIRouter(route_class=EnglishOnlyRoute, tags=["level-exams"])


@router.get("/level-exams/results")
def results(user: CurrentUser, db: DB, level: str | None = Query(None, pattern="^([ABCabc][12]|[Aa]0)$")) -> list[dict]:
    """The student's level exam attempts, newest first."""
    return level_exam.list_results(db, user, level)


@router.get("/level-exams/results/{result_id}")
def result(result_id: uuid.UUID, user: CurrentUser, db: DB) -> dict:
    """One attempt: section scores, weak grammar units and the study plan with live progress."""
    return level_exam.get_result(db, user, result_id)
