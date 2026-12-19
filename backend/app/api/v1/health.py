from fastapi import APIRouter
from sqlalchemy import text

from app.api.deps import DB
from app.core.config import get_settings
from app.services.payments.gateway import get_gateway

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
            "payments": gw.name if (gw := get_gateway()) else "not_configured",
            "payment_sandbox": s.payment_sandbox,
            "ai": s.ai_provider if s.ai_provider != "disabled" and (s.anthropic_api_key if s.ai_provider == "anthropic" else s.openai_api_key) else "not_configured",
        },
    }
