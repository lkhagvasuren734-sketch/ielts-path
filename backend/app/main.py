import logging
import os
import time
import uuid

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.responses import JSONResponse

from app.api.v1.router import api_router
from app.core.config import get_settings
from app.core.errors import error_body, register_error_handlers
from app.core.logging import configure_logging, request_id_ctx

log = logging.getLogger("app.request")


def create_app() -> FastAPI:
    settings = get_settings()
    settings.validate_for_runtime()
    configure_logging(settings.debug)
    if settings.sentry_dsn:
        import sentry_sdk
        sentry_sdk.init(dsn=settings.sentry_dsn.get_secret_value(), environment=settings.environment,
                        traces_sample_rate=settings.sentry_traces_sample_rate,
                        send_default_pii=False)  # never send emails, tokens or request bodies

    # The API reference lists every admin endpoint, so it is only served on a developer's machine.
    docs = settings.environment in ("development", "test")
    app = FastAPI(
        title=settings.app_name,
        version="0.1.0",
        description="IELTS Path — adaptive General English and IELTS preparation platform. "
                    "AI band estimates are never official IELTS scores.",
        openapi_url=f"{settings.api_prefix}/openapi.json" if docs else None,
        docs_url=f"{settings.api_prefix}/docs" if docs else None,
        redoc_url=f"{settings.api_prefix}/redoc" if docs else None,
    )
    app.add_middleware(GZipMiddleware, minimum_size=1000, compresslevel=5)  # recordings are left as they are
    max_body = settings.max_upload_mb * 1024 * 1024
    app.add_middleware(
        CORSMiddleware, allow_origins=settings.cors_origins, allow_credentials=True,
        allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE"], allow_headers=["Authorization", "Content-Type"],
    )

    @app.middleware("http")
    async def request_context(request: Request, call_next):
        rid = request.headers.get("x-request-id") or uuid.uuid4().hex[:16]
        token = request_id_ctx.set(rid)
        start = time.perf_counter()
        try:
            size = request.headers.get("content-length", "")
            if size.isdigit() and int(size) > max_body:
                response = JSONResponse(status_code=413, content=error_body(
                    "too_large", "This request is too large", "Илгээсэн мэдээлэл хэт том байна"))
            else:
                response = await call_next(request)
            ms = round((time.perf_counter() - start) * 1000, 1)
            response.headers["X-Request-ID"] = rid
            response.headers["X-Content-Type-Options"] = "nosniff"
            response.headers["X-Frame-Options"] = "DENY"
            response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
            log.info("%s %s %s %sms", request.method, request.url.path, response.status_code, ms)
            return response
        finally:
            request_id_ctx.reset(token)

    # One-time, opt-in cleanup of alternate Practical English audio only.
    if os.getenv("DELETE_PRACTICAL_AI_VOICES_ON_STARTUP") == "1":
        @app.on_event("startup")
        def delete_practical_ai_voices():
            from sqlalchemy import delete, func, select
            from app.db.session import SessionLocal
            from app.models import SpeechClip
            from app.services import audio_vault
            with SessionLocal() as db:
                if audio_vault.locked(db):
                    log.warning("Practical English alternate cleanup skipped: the recordings are locked")
                    return
                originals = db.scalar(select(func.count()).select_from(SpeechClip).where(SpeechClip.kind == "phrase"))
                alternates = db.scalar(select(func.count()).select_from(SpeechClip).where(SpeechClip.kind == "phrase-ai-voice"))
                if originals < 559 or alternates > 560:
                    log.error("Practical English alternate cleanup skipped: unexpected clip counts")
                    return
                removed = db.execute(delete(SpeechClip).where(SpeechClip.kind == "phrase-ai-voice")).rowcount
                db.commit()
                log.info("Removed alternate Practical English recordings: %s; original recordings preserved: %s", removed, originals)

    register_error_handlers(app)
    app.include_router(api_router, prefix=settings.api_prefix)
    return app


app = create_app()
