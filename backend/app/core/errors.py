import logging

from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.core.logging import request_id_ctx

log = logging.getLogger("app.errors")


class AppError(Exception):
    """Domain error with a stable machine-readable code and bilingual message."""

    def __init__(self, code: str, message: str, status_code: int = 400, message_mn: str | None = None,
                 details: dict | None = None):
        self.code = code
        self.message = message
        self.message_mn = message_mn
        self.status_code = status_code
        self.details = details or {}


def error_body(code: str, message: str, message_mn: str | None = None, details=None) -> dict:
    return {"error": {"code": code, "message": message, "message_mn": message_mn, "details": details,
                      "request_id": request_id_ctx.get()}}


def register_error_handlers(app: FastAPI) -> None:
    @app.exception_handler(AppError)
    async def app_error(_: Request, exc: AppError):
        return JSONResponse(status_code=exc.status_code, content=error_body(exc.code, exc.message, exc.message_mn, exc.details))

    @app.exception_handler(StarletteHTTPException)
    async def http_error(_: Request, exc: StarletteHTTPException):
        return JSONResponse(status_code=exc.status_code, content=error_body("http_error", str(exc.detail)),
                            headers=getattr(exc, "headers", None))

    @app.exception_handler(RequestValidationError)
    async def validation_error(_: Request, exc: RequestValidationError):
        errors = [{"loc": e.get("loc"), "msg": e.get("msg"), "type": e.get("type")} for e in exc.errors()]
        return JSONResponse(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                            content=error_body("validation_error", "Invalid request data",
                                          "Оруулсан мэдээлэл буруу байна", errors))

    @app.exception_handler(Exception)
    async def unhandled(_: Request, exc: Exception):
        log.exception("unhandled error")
        return JSONResponse(status_code=500, content=error_body("internal_error", "Something went wrong",
                                                           "Алдаа гарлаа. Дахин оролдоно уу."))


# Common errors
def not_found(what: str = "Resource") -> AppError:
    return AppError("not_found", f"{what} not found", 404, "Олдсонгүй")


def forbidden(msg: str = "You do not have permission to do this") -> AppError:
    return AppError("forbidden", msg, 403, "Танд энэ үйлдлийг хийх эрх байхгүй")


def subscription_required() -> AppError:
    return AppError(
        "subscription_required",
        "This lesson opens after payment. The first lesson of every level is free. Your progress is saved.",
        402,
        "Төлбөр төлж хичээл нээгдэнэ. Түвшин бүрийн эхний хичээл үнэгүй. Таны ахиц хадгалагдсан.",
    )
