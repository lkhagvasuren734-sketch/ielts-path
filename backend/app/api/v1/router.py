from fastapi import APIRouter

from app.api.v1 import admin, assessments, auth, billing, boro, courses, dashboard, feedback, health, ielts_tests, level_exams, level_test, notifications, phrases, plan, practice, profile, review, speech, vocabulary

api_router = APIRouter()
for r in (health.router, auth.router, profile.router, courses.router, notifications.router, practice.router, dashboard.router, billing.router, assessments.router, review.router, vocabulary.router, plan.router, admin.router, level_exams.router, ielts_tests.router, feedback.router, phrases.router, level_test.router, speech.router, boro.router):
    api_router.include_router(r)
