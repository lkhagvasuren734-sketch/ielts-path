# V5 release gate

**Do not deploy this branch to production until all release checks pass.**
- This branch retains the pre-V5 audio lock and guards the legacy seed runner: if a database already has audio, transcripts or media, the broad seed pass is skipped. An explicitly requested admin bootstrap may still run, without touching curriculum.
- The audited V5 updater is separate: `cd backend && python -m app.seed.v5_apply` is a dry run and rolls back, `--apply` commits after comparing protected audio fingerprints.
- First restore the private backup to an isolated staging environment with existing curriculum records. The exact original audited text is required; a fresh seed database is not a substitute for that data. Never provide paid AI or TTS keys to tests.
- Run `python scripts/v5_validate_offline.py` and `python scripts/v5_audio_guard.py verify-source`. Run backend regression tests with an isolated PostgreSQL instance and frontend lint/build.
- Review the updated texts and all course flows on desktop/mobile. Confirm question keys, existing learner progress, membership, checkout, exam navigation and protected audio are unchanged. Verify post-update fingerprints against the private baseline.
- No production reseeding, merge or deployment has happened as part of this batch. The app's Render database access here is read-only, so the staging/production update must not be claimed as complete.

## Updating the live lesson texts

V5's code went live with PR 32. Deploying it does not change the stored lessons. Admin → Lessons (Админ → Хичээл) has the rest, in this order:

1. The audio backup: Admin → IELTS audio → "Download full backup".
2. "Download copy": the lesson texts as they are now. This is the way back if an updated text is not wanted.
3. "Check" runs the whole update and rolls it back. On a rebuilt copy of the live database it skips 3 corrections that are not needed there, and no lesson text.
4. "Update" opens after a check that ended well.

The rebuilt copy came from running the seed of every past release in order, without 77dfdf4, which the live site never ran. All 22 passages and 286 blocks that were reviewed on the live site matched it word for word. The live site names some characters differently from the seed files (Jake for Ben, Megan for Sarah, Ruby for Anna, Owen for John, Grace for Jane); `v5_names.py` aligns them, except in the recordings and the 22 repaired passages.
