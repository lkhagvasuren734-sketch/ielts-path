# Recordings: lock, backup, restore

All recordings (lessons, IELTS tests, Practical English, level test) are stored only in the database, not in this repository.

**Lock.** Database triggers refuse to change or delete a recording while the `audio_lock` setting is on. This covers the admin pages, the
generators, seed scripts, manual SQL and the deletion of a lesson or test. Generating is refused before any credits are spent. New rows can still be
added, so a restore works while locked. The migration turns the lock on when the database already holds recordings. An admin switches it on the
admin audio page, and every switch is written to the audit log. The lock does not protect against the loss of the whole database.

**Backup.** Admin → IELTS audio → *Download full backup*. One zip per group, with the MP3 files and a `manifest.json` that lists where each one belongs
and its SHA-256. Keep the files privately in two places. This repository is public: never commit them.

**Restore.** Migrate and seed the target database first, use the same TTS settings, then:

```bash
cd backend
python -m app.jobs.audio_restore ielts-path-audio-*.zip           # checks the files, changes nothing
python -m app.jobs.audio_restore ielts-path-audio-*.zip --apply   # adds the missing recordings
```

An existing recording is never replaced. Recordings whose lesson is gone or has a different script are listed and skipped.
