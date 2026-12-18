from fastapi import APIRouter

from app.api.deps import DB, CurrentUser
from app.services.dashboard import build_dashboard
from app.api.english_only import EnglishOnlyRoute

router = APIRouter(route_class=EnglishOnlyRoute, tags=["dashboard"])


@router.get("/dashboard")
def dashboard(user: CurrentUser, db: DB) -> dict:
    return build_dashboard(db, user)
