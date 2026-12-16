"""Admin-editable runtime settings stored in app_settings, with env-based defaults."""
from typing import Any

from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.models import AppSetting


def _defaults() -> dict[str, Any]:
    s = get_settings()
    return {
        "trial_hours": s.trial_hours,
        "trial_enabled": s.trial_enabled,
        "bank_transfer_enabled": s.bank_transfer_enabled,
        "bank_name": s.bank_name,
        "bank_account_number": s.bank_account_number,
        "bank_account_holder": s.bank_account_holder,
    }


def get_setting(db: Session, key: str) -> Any:
    row = db.get(AppSetting, key)
    if row is not None:
        return row.value.get("value")
    return _defaults().get(key)


def set_setting(db: Session, key: str, value: Any, updated_by=None, description: str | None = None) -> None:
    row = db.get(AppSetting, key)
    if row is None:
        row = AppSetting(key=key, value={"value": value}, description=description, updated_by=updated_by)
        db.add(row)
    else:
        row.value = {"value": value}
        row.updated_by = updated_by
        if description:
            row.description = description
