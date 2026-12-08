from fastapi import APIRouter

from app.api.v1 import auth, billing, courses, dashboard, health, notifications, practice, profile

api_router = APIRouter()
for r in (health.router, auth.router, profile.router, courses.router, notifications.router, practice.router, dashboard.router, billing.router):
    api_router.include_router(r)
