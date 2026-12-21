"""Application settings. Every secret comes from the environment, never from code."""
from functools import lru_cache
from typing import Literal

from pydantic import Field, SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    # General
    app_name: str = "IELTS Path API"
    environment: Literal["development", "test", "staging", "production"] = "development"
    debug: bool = False
    api_prefix: str = "/api/v1"
    frontend_url: str = "http://localhost:3000"
    cors_origins: list[str] = Field(default_factory=lambda: ["http://localhost:3000"])

    # Database
    database_url: str = "postgresql+psycopg://ielts:ielts@localhost:5432/ielts_path"

    # Auth / tokens
    jwt_secret: SecretStr = SecretStr("")
    jwt_algorithm: str = "HS256"
    access_token_minutes: int = 15
    refresh_token_days: int = 30
    max_devices: int = 2  # signed-in devices per student (phone + computer); a new sign-in beyond this signs the oldest out

    # Google OAuth (ID-token verification on the backend)
    google_client_id: str | None = None

    # Trial and membership defaults (admin can override in the DB)
    trial_hours: int = 24
    trial_enabled: bool = False  # the free offer is the first lesson of every level; set TRIAL_ENABLED=true for a timed trial
    membership_price_mnt: int = 70000
    membership_days: int = 30

    # Payments
    payment_provider: Literal["qpay", "disabled"] = "disabled"
    payment_sandbox: bool = True
    qpay_base_url: str = "https://merchant-sandbox.qpay.mn"
    qpay_username: str | None = None
    qpay_password: SecretStr | None = None
    qpay_invoice_code: str | None = None
    # Public URL of this API, used in payment callbacks. On Render, RENDER_EXTERNAL_URL is used when unset.
    payment_callback_base_url: str | None = None
    render_external_url: str | None = None
    payment_invoice_minutes: int = 30
    # Manual bank transfer (no gateway fees). Admins can also edit these in the admin dashboard.
    bank_transfer_enabled: bool = True
    bank_name: str | None = None
    bank_account_number: str | None = None
    bank_account_holder: str | None = None
    bank_transfer_days: int = 3  # how long an unpaid transfer reference stays open

    # Email (SMTP). Leave smtp_host empty to disable email features (password reset, verification).
    smtp_host: str | None = None
    smtp_port: int = 587
    smtp_user: str | None = None
    smtp_password: SecretStr | None = None
    smtp_from: str | None = None  # e.g. "IELTS PATH <no-reply@yourdomain.mn>"
    smtp_ssl: bool = False  # True = implicit TLS (port 465); False = STARTTLS
    # Brevo HTTP API (preferred on hosts that block SMTP ports, e.g. Render free plan)
    brevo_api_key: SecretStr | None = None
    google_tts_api_key: SecretStr | None = None
    elevenlabs_api_key: SecretStr | None = None  # ELEVENLABS_API_KEY (Render env only)
    tts_provider: str = "google"  # "google" or "elevenlabs" (TTS_PROVIDER)
    brevo_sender_email: str | None = None
    brevo_sender_name: str = "IELTS PATH"
    reset_token_minutes: int = 60
    verify_token_hours: int = 48

    # Error monitoring (optional): set SENTRY_DSN to turn it on
    sentry_dsn: SecretStr | None = None
    sentry_traces_sample_rate: float = 0.0

    # AI
    ai_provider: Literal["anthropic", "openai", "disabled"] = "disabled"
    ai_fallback_provider: Literal["anthropic", "openai", "none"] = "none"  # tried when the main provider fails (not when it declines)
    openai_api_key: SecretStr | None = None  # OPENAI_API_KEY (Render env only)
    openai_model: str = "gpt-5"  # OPENAI_MODEL
    openai_tts_model: str = "gpt-4o-mini-tts"
    stt_provider: str = "browser"  # "openai" = server-side transcription of speaking answers (STT_PROVIDER)
    openai_stt_model: str = "gpt-4o-mini-transcribe"
    anthropic_api_key: SecretStr | None = None
    anthropic_model: str = "claude-opus-5-5"
    ai_effort: Literal["low", "medium", "high"] = "medium"
    ai_daily_limit_per_user: int = 5  # AI feedback requests per student per day (cost control)
    ai_timeout_seconds: float = 120.0

    # Storage
    storage_dir: str = "./storage"
    max_upload_mb: int = 20

    # Rate limiting (requests per minute per IP for sensitive routes)
    auth_rate_limit_per_minute: int = 10

    @property
    def email_enabled(self) -> bool:
        return bool(self.brevo_api_key and self.brevo_sender_email) or bool(self.smtp_host and self.smtp_from)

    @field_validator("database_url", mode="before")
    @classmethod
    def sqlalchemy_driver(cls, v: str) -> str:
        # Hosting providers give postgres:// or postgresql:// URLs; use the psycopg 3 driver.
        if isinstance(v, str):
            for prefix in ("postgres://", "postgresql://"):
                if v.startswith(prefix):
                    return "postgresql+psycopg://" + v[len(prefix):]
        return v

    @field_validator("cors_origins", mode="before")
    @classmethod
    def split_origins(cls, v):
        if isinstance(v, str):
            return [o.strip() for o in v.split(",") if o.strip()]
        return v

    def validate_for_runtime(self) -> None:
        secret = self.jwt_secret.get_secret_value()
        if len(secret) < 32:
            raise RuntimeError(
                "JWT_SECRET must be set to a random string of at least 32 characters "
                "(generate one with: python -c 'import secrets; print(secrets.token_urlsafe(48))')"
            )


@lru_cache
def get_settings() -> Settings:
    return Settings()


def callback_base_url() -> str:
    s = get_settings()
    return (s.payment_callback_base_url or s.render_external_url or "http://localhost:8000").rstrip("/")
