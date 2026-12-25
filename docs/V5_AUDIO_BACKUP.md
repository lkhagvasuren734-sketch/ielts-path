# IELTS PATH V5: audio/curriculum backup and verification

GitHub contains the application code, not the database audio. Save the archive privately on your computer. Do **not** commit it to GitHub or send credentials over chat.

1. Open Render Dashboard → IELTS PATH database → Connect → External Database URL. Keep this URL private.
2. Install PostgreSQL client tools (server version 18 at the time of preparation), ensure `psql`, `pg_dump`, and `pg_restore` are in PATH, and install Python 3.9 or newer.
3. Put the private baseline JSON beside the script (or specify its location using `--baseline`).
4. Run `python scripts/v5_audio_guard.py backup` from the repository, or `python v5_audio_guard.py backup` from the standalone kit. Paste the URL into the hidden prompt. It is used only in process memory/environment; no provider calls are made. A read-only PostgreSQL connection is used.
5. The script exports only curriculum tables and audio, not user accounts, payment tables or learner attempt tables. It verifies all selected table-data entries in the archive, computes its SHA-256 and compares actual audio/voice/transcript fingerprints before and after. A mismatch still preserves the archive and blocks the verification.
6. Keep the .dump and .manifest.json privately in two independent locations. Check the report for `verified_against_baseline: true`. The archive does not contain a complete production database, and the procedure has not yet been restore-tested; test it on an isolated schema-compatible database prior to a release. Never run a restore directly on production.
7. For later checks run `python scripts/v5_audio_guard.py verify` with the private baseline on the intended database, and `python scripts/v5_audio_guard.py verify-source` in a full repository clone.

The code branch is a source snapshot only. The audio is not backed up until a local export has succeeded. No automatic backup is provisioned by this script. The baseline hashes cannot recover audio; the archive can.
