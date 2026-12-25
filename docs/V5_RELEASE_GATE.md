# V5 release gate

**Do not deploy this branch to production until all release checks pass.**
- This branch retains the pre-V5 audio lock and guards the legacy seed runner: if a database already has audio, transcripts or media, the broad seed pass is skipped. An explicitly requested admin bootstrap may still run, without touching curriculum.
- The audited V5 updater is separate: `cd backend && python -m app.seed.v5_apply` is a dry run and rolls back, `--apply` commits after comparing protected audio fingerprints.
- First restore the private backup to an isolated staging environment with existing curriculum records. The exact original audited text is required; a fresh seed database is not a substitute for that data. Never provide paid AI or TTS keys to tests.
- Run `python scripts/v5_validate_offline.py` and `python scripts/v5_audio_guard.py verify-source`. Run backend regression tests with an isolated PostgreSQL instance and frontend lint/build.
- Review the updated texts and all course flows on desktop/mobile. Confirm question keys, existing learner progress, membership, checkout, exam navigation and protected audio are unchanged. Verify post-update fingerprints against the private baseline.
- No production reseeding, merge or deployment has happened as part of this batch. The app's Render database access here is read-only, so the staging/production update must not be claimed as complete.
