# IELTS Path – Architecture

## Overview
```
Browser ──► Next.js (pages + BFF proxy, httpOnly cookies) ──► FastAPI /api/v1 ──► PostgreSQL
                                                              ├─► AI provider (feedback)      [needs API key]
                                                              └─► Payment gateway (QPay)      [needs merchant approval]
```

### Security model
- Passwords hashed with Argon2id. Email uniqueness is case-insensitive.
- Short-lived JWT access tokens (15 min) + opaque refresh tokens stored hashed, rotated on every use, with reuse detection
  (reusing a rotated token revokes the whole token family).
- The browser never sees tokens: Next.js route handlers keep them in `httpOnly`, `SameSite=Lax` cookies and proxy API calls.
  Mutating requests require a same-origin custom header (CSRF protection).
- Role-based access (`student`, `admin`), entitlement checks (`trial` / `subscribed` / `expired`) enforced on the server.
- Answer keys are never sent to students before they answer.
- Rate limiting on auth endpoints per address, plus per account for wrong passwords, emails and speech recognition (in-process; swap the store for Redis when running several API instances).
- Security headers (including a content security policy in `frontend/next.config.ts`) on API and web responses, structured JSON logs with request IDs and secret redaction.
- Google sign-in verifies the ID token signature, audience, issuer and verified email on the server.

### Payments (Phase 5 design, schema already in place)
- `payments` has unique idempotency key, unique provider invoice/payment IDs, a hashed callback token, and a DB
  constraint that a payment can only be `paid` once `verified_at` is set.
- Membership is activated only after the server re-checks payment status with the provider API. Callbacks are treated
  as a hint, never as proof. `subscriptions.auto_renew` is constrained to `false`: no automatic charges.
- No card data is ever stored.

### Learning model
- Every module follows 6 lessons: grammar explanation → grammar exercises → writing → listening → speaking → revision.
- Path A (A1/A2): start immediately, change level freely, optional placement test.
  Path B (B1+): placement test required before lessons open.
- Lessons unlock in order; completed lessons stay open for review while access lasts.
- `answers` stores every response with a grammar tag (mistake revision), `student_skill_scores` stores skill history
  (adaptive engine input), `learning_activity` + `learning_streaks` drive streaks and weekly reports.

## Database (32 tables)
users, refresh_tokens, user_profiles, app_settings, subscription_plans, subscriptions, payments, payment_events, receipts,
courses, modules, lessons, lesson_content, assessments, exercises, questions, answers, assessment_attempts,
assessment_results, student_skill_scores, writing_submissions, listening_attempts, speaking_attempts, vocabulary,
student_vocabulary, daily_learning_plans, lesson_progress, learning_streaks, learning_activity, notifications,
ai_feedback, media_files.

## Status by phase
See the project thread for the latest report. External dependencies:
- **Needs API credentials:** Google sign-in (`GOOGLE_CLIENT_ID`), AI feedback (`ANTHROPIC_API_KEY`).
- **Needs payment provider approval:** QPay merchant account (username, password, invoice code).
- **Needs more content:** studio audio recordings (browser text-to-speech is used meanwhile), more modules per level.
