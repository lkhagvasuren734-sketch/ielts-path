from fastapi import APIRouter, BackgroundTasks, Depends, Request, status

from app.api.deps import DB, CurrentUser
from app.core.config import get_settings
from app.core.rate_limit import rate_limit
from app.schemas.auth import ForgotIn, GoogleLoginIn, ResetIn, TokenIn, LoginIn, MeOut, RefreshIn, RegisterIn, TokenOut
from app.schemas.common import Message
from app.services import auth as auth_service
from app.services import email_tokens
from app.services.me import build_me

router = APIRouter(prefix="/auth", tags=["auth"])
_limit = rate_limit("auth", get_settings().auth_rate_limit_per_minute)


@router.post("/register", response_model=TokenOut, status_code=status.HTTP_201_CREATED,
             dependencies=[Depends(_limit)])
def register(data: RegisterIn, db: DB, request: Request, tasks: BackgroundTasks):
    """Create an account with email + password. Starts the free trial automatically."""
    user = auth_service.register(db, data.email, data.password, data.full_name, data.preferred_language)
    email_tokens.send_verification(db, user, tasks)
    return auth_service.issue_tokens(db, user, request.headers.get("user-agent"))


@router.post("/login", response_model=TokenOut, dependencies=[Depends(_limit)])
def login(data: LoginIn, db: DB, request: Request):
    user = auth_service.authenticate(db, data.email, data.password)
    return auth_service.issue_tokens(db, user, request.headers.get("user-agent"))


@router.post("/google", response_model=TokenOut, dependencies=[Depends(_limit)])
def google_login(data: GoogleLoginIn, db: DB, request: Request):
    """Sign in or register with a Google ID token (from Google Identity Services on the frontend)."""
    claims = auth_service.verify_google_id_token(data.id_token)
    user = auth_service.login_with_google(db, claims)
    return auth_service.issue_tokens(db, user, request.headers.get("user-agent"))


@router.post("/refresh", response_model=TokenOut, dependencies=[Depends(rate_limit("refresh", 30))])
def refresh(data: RefreshIn, db: DB, request: Request):
    return auth_service.rotate_refresh(db, data.refresh_token, request.headers.get("user-agent"))


@router.post("/logout", response_model=Message)
def logout(data: RefreshIn, db: DB):
    auth_service.revoke_refresh(db, data.refresh_token)
    return Message(message="Signed out", message_mn="Гарлаа")


@router.get("/me", response_model=MeOut)
def me(user: CurrentUser, db: DB):
    return build_me(db, user)


@router.post("/forgot-password", response_model=Message, status_code=status.HTTP_202_ACCEPTED,
             dependencies=[Depends(_limit)])
def forgot_password(data: ForgotIn, db: DB, tasks: BackgroundTasks):
    """Same answer whether or not the email has an account."""
    email_tokens.request_reset(db, data.email, tasks)
    return Message(message="If this email has an account, a reset link has been sent",
                   message_mn="Хэрэв энэ имэйл бүртгэлтэй бол сэргээх холбоос илгээгдлээ")


@router.post("/reset-password", response_model=Message, dependencies=[Depends(_limit)])
def reset_password(data: ResetIn, db: DB):
    email_tokens.reset_password(db, data.token, data.password)
    return Message(message="Password updated. Please sign in.", message_mn="Нууц үг шинэчлэгдлээ. Нэвтэрнэ үү.")


@router.post("/verify-email", response_model=Message, dependencies=[Depends(_limit)])
def verify_email(data: TokenIn, db: DB):
    email_tokens.verify_email(db, data.token)
    return Message(message="Email verified", message_mn="Имэйл баталгаажлаа")


@router.post("/resend-verification", response_model=Message, dependencies=[Depends(rate_limit("resend", 3))])
def resend_verification(user: CurrentUser, db: DB, tasks: BackgroundTasks):
    email_tokens.send_verification(db, user, tasks)
    return Message(message="Verification email sent", message_mn="Баталгаажуулах имэйл илгээгдлээ")
