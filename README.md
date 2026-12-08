# IELTS Path

Adaptive General English and IELTS Academic preparation platform (English + Mongolian UI).

- **backend/**: Python 3.13, FastAPI, SQLAlchemy 2, Alembic, PostgreSQL 16
- **frontend/**: Next.js 16 (App Router), TypeScript, Tailwind CSS 4
- **docs/ARCHITECTURE.md**: design, security model, roadmap status

## Run locally

```bash
# 1. Database
docker compose up -d db            # or any PostgreSQL 16 with user/db "ielts"

# 2. Backend
cd backend
python -m venv .venv && . .venv/bin/activate
pip install -r requirements-dev.txt
cp .env.example .env               # set JWT_SECRET (see comment in the file)
alembic upgrade head
python -m app.seed.run             # sample curriculum, placement test, plan, settings
ADMIN_EMAIL=you@example.com ADMIN_PASSWORD='a-long-password' python -m app.seed.run --admin
uvicorn app.main:app --reload      # API docs: http://localhost:8000/api/v1/docs

# 3. Frontend
cd ../frontend
npm install
cp .env.example .env.local
npm run dev                        # http://localhost:3000
```

Tests: `cd backend && pytest` (uses database `ielts_path_test`).

All secrets come from environment variables. Never commit `.env` files.
