import os
import secrets

os.environ.setdefault("DATABASE_URL", "postgresql+psycopg://ielts:ielts@localhost:5432/ielts_path_test")
os.environ.setdefault("JWT_SECRET", secrets.token_urlsafe(48))
os.environ["ENVIRONMENT"] = "test"
os.environ["TRIAL_ENABLED"] = "true"  # most tests expect the timed trial; the free-first-lesson model has its own test
os.environ["AUTH_RATE_LIMIT_PER_MINUTE"] = "1000"

import pytest  # noqa: E402
from alembic import command  # noqa: E402
from alembic.config import Config  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402
from sqlalchemy import text  # noqa: E402

from app.core.rate_limit import limiter  # noqa: E402
from app.db.base import Base  # noqa: E402
from app.db.session import SessionLocal, engine  # noqa: E402
from app.main import app  # noqa: E402


@pytest.fixture(scope="session", autouse=True)
def migrated_db():
    cfg = Config(os.path.join(os.path.dirname(__file__), "..", "alembic.ini"))
    cfg.set_main_option("script_location", os.path.join(os.path.dirname(__file__), "..", "alembic"))
    command.downgrade(cfg, "base")
    command.upgrade(cfg, "head")
    yield


@pytest.fixture(autouse=True)
def clean_db():
    tables = ", ".join(t.name for t in Base.metadata.sorted_tables)
    with engine.begin() as conn:
        conn.execute(text(f"TRUNCATE {tables} RESTART IDENTITY CASCADE"))
    limiter.reset()
    yield


@pytest.fixture
def seeded():
    from app.seed import run as seed_run
    with SessionLocal() as db:
        seed_run.seed_plans_and_settings(db)
        seed_run.seed_general(db)
        db.flush()
        seed_run.seed_levels(db)
        seed_run.seed_ielts(db)
        seed_run.seed_placement(db)
        seed_run.seed_vocab(db)
        db.flush()
        seed_run.seed_vocab_modules(db)
        seed_run.seed_ielts_tests(db)
        db.commit()


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def db():
    with SessionLocal() as s:
        yield s


def register(client, email="student@example.com", password="Passw0rd!x", name="Test Student"):
    r = client.post("/api/v1/auth/register", json={"email": email, "password": password, "full_name": name})
    assert r.status_code == 201, r.text
    return r.json()


def auth_headers(tokens) -> dict:
    return {"Authorization": f"Bearer {tokens['access_token']}"}
