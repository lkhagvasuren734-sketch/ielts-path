from fastapi import APIRouter
from sqlalchemy import text

from app.api.deps import DB
from app.core.config import get_settings

router = APIRouter(tags=["health"])


@router.get("/health")
def health(db: DB) -> dict:
    db.execute(text("SELECT 1"))
    s = get_settings()
    return {
        "status": "ok",
        "environment": s.environment,
        "integrations": {
            "google_sign_in": bool(s.google_client_id),
            "payments": s.payment_provider if s.payment_provider != "disabled" else "not_configured",
            "payment_sandbox": s.payment_sandbox,
            "ai": s.ai_provider if s.ai_provider != "disabled" and s.anthropic_api_key else "not_configured",
        },
    }
