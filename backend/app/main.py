import logging
import os
import time
import uuid

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.router import api_router
from app.core.config import get_settings
from app.core.errors import register_error_handlers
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

    app = FastAPI(
        title=settings.app_name,
        version="0.1.0",
        description="IELTS Path — adaptive General English and IELTS preparation platform. "
                    "AI band estimates are never official IELTS scores.",
        openapi_url=f"{settings.api_prefix}/openapi.json",
        docs_url=f"{settings.api_prefix}/docs",
        redoc_url=f"{settings.api_prefix}/redoc",
    )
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

    # Explicitly enabled for a one-time, non-destructive preview run. The durable
    # database claim prevents repeats across restarts or multiple instances.
    if os.getenv("GEMINI_PREVIEW_AUTORUN") == "1":
        @app.on_event("startup")
        def start_gemini_previews():
            from app.services import practical_samples
            try:
                practical_samples.start_once()
            except Exception:
                log.error("Gemini preview startup scheduling failed; admin generation remains available")

    register_error_handlers(app)
    app.include_router(api_router, prefix=settings.api_prefix)
    return app


app = create_app()
