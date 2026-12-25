"""Runs the reviewed V5 text update (app.seed.v5_apply) from the admin page, because the hosted site has no command line.

"check" does the whole update and rolls it back. "apply" keeps it. Both compare the fingerprints of all recordings before and after,
and everything happens in one transaction, so a stopped run leaves the lessons as they were. The update runs in its own process:
its memory is returned afterwards, and the website keeps answering meanwhile."""
import subprocess
import sys
import threading
from datetime import datetime, timezone
from pathlib import Path

from app.core.errors import AppError
from app.db.session import SessionLocal
from app.services.settings_store import get_setting, set_setting

KEY = "v5_update"
TIMEOUT = 30 * 60
BACKEND = Path(__file__).resolve().parents[2]
_running = threading.Lock()
_mode: str | None = None


def _command(apply: bool) -> list[str]:
    return [sys.executable, "-m", "app.seed.v5_apply", *(["--apply"] if apply else [])]


def status(db) -> dict:
    return {"running": _mode if _running.locked() else None, "last": get_setting(db, KEY)}


def _run(apply: bool) -> dict:
    try:
        r = subprocess.run(_command(apply), cwd=BACKEND, capture_output=True, text=True, timeout=TIMEOUT)
        ok, lines = r.returncode == 0, r.stdout.splitlines()
        if not ok:  # the last line of a Python error says what stopped it
            lines += (r.stderr.strip().splitlines() or ["The update stopped without a message"])[-1:]
    except subprocess.TimeoutExpired:
        ok, lines = False, [f"Stopped after {TIMEOUT // 60} minutes"]
    return {"mode": "apply" if apply else "check", "ok": ok, "finished_at": datetime.now(timezone.utc).isoformat(),
            "skipped": sum("not matched:" in x for x in lines), "report": [x[:300] for x in lines][:400]}


def _work(apply: bool) -> None:
    try:
        result = _run(apply)
        with SessionLocal() as db:
            set_setting(db, KEY, result, description="Result of the last V5 content check or update")
            db.commit()
    finally:
        _running.release()


def start(db, apply: bool) -> None:
    """An update is only possible after a check that ended well, so nobody can apply it unseen."""
    global _mode
    last = get_setting(db, KEY) or {}
    if apply and not (last.get("ok") and last.get("mode") == "check"):
        raise AppError("check_first", "Run the check first, and look at its result.", 409, "Эхлээд шалгалтыг ажиллуулж, үр дүнг нь харна уу.")
    if not _running.acquire(blocking=False):
        raise AppError("already_running", "A check or an update is already running.", 409, "Шалгалт эсвэл шинэчлэл аль хэдийн явж байна.")
    _mode = "apply" if apply else "check"
    threading.Thread(target=_work, args=(apply,), daemon=True).start()
