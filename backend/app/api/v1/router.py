from fastapi import APIRouter

from app.api.v1 import assessments, auth, billing, courses, dashboard, health, notifications, practice, profile, review, vocabulary

api_router = APIRouter()
for r in (health.router, auth.router, profile.router, courses.router, notifications.router, practice.router, dashboard.router, billing.router, assessments.router, review.router, vocabulary.router):
    api_router.include_router(r)
