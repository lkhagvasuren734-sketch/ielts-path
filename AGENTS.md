# IELTS PATH V5 — mandatory audio preservation

The owner has instructed us not to rewrite existing listening scripts, alter existing audio, change voices or speed, or spend new ElevenLabs credits during V5.

- Develop only on the `v5-humanisation` branch. The source snapshot is `backup/pre-v5-2026-12-24` (c9cc14959eecbdfaa08d22558cea51f4ceee651b).
- Never invoke audio generation, regeneration, force refresh, cache removal, or any provider API for V5. Never delete audio rows or reseed production destructively.
- Preserve exercise IDs, IELTS test IDs/part indices, audio URLs, script hashes, voice mappings, engine and audio settings, pronunciation, all original listening text, practical-English spoken phrases and placement listening scripts.
- Questions may be fixed against existing recordings, not by editing the recording/transcript. Mixed seed files may contain editable reading, grammar or question content; review their diffs carefully.
- Do not change the locked audio-generation source files listed in `scripts/v5_audio_guard.py` without separate owner approval.
- The private baseline and the independently verified backup must be obtained before any V5 production deployment. Never commit credentials, database dumps, private manifests or exported user data to this public repository.
- Use the guard's `verify-source` command before merging. Use `verify --baseline <private manifest>` against a schema-compatible, isolated staging copy after seeding; review changed scopes and block production deployment if it differs. Repeat the check on production before and after deployment. The check is read-only; it does not itself prevent manual writes or automatically run CI.
- If a backup or verification is unavailable, stop and report the blocker rather than assuming recordings are safe.
- Do not merge or deploy V5 without the owner's approval.

See `docs/V5_AUDIO_BACKUP.md` for the local backup process.
