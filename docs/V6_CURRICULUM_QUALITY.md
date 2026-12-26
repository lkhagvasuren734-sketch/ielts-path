# V6 curriculum quality upgrade

This is an incremental editorial update, not a reseed or a voice-generation run.

- 48 new original reading passages for A1–C2 level-exam forms 3–10; five questions per passage with evidence-based explanations. Forms 1–2 and A0's ten existing passages remain in place, with explanations and a reviewed A0 currency repair. There are 70 distinct exam forms in the reviewed content data.
- Explanations for 260 distinct grammar/vocabulary prompts (including alternate source-bank wording); bilingual support for A0–B1 per the platform's existing language policy. Reviewed ambiguous items are corrected when unanswered. All existing answer keys are retained for grammar; new comprehension questions have explicitly keyed answers.
- 12 guided pre-A1 writing tasks, 33 specific study cards, corrections to reported speech and a reading dialogue. C1–C2 cards teach inference, argument, nuance and register. IELTS model comparisons are illustrative; short examples are not independently assessed bands.
- An optional post-exam review of missed grammar and reading answers, visible only after completing the exam. No change to pass rules, variant count, payment, account, listening or audio content.

## Safety
No listening lesson, question, recording, transcript, voice configuration, media, student answer or existing question ID is rewritten. Exact old-prompt and answer guards prevent overriding newer edits. A form with prior answers retains its original content. A DB-only snapshot records changed fields and inserted rows. The V5 audio fingerprint SQL is checked before/after the update; any mismatch aborts the transaction. The database audio lock stays enabled.

The Alembic migration adds the backup table and applies the reviewed content atomically. An empty database is supported; new installations also apply the update after seeding. Never force legacy reseeding on the live audio-bearing database.

Offline: `cd backend && python -m app.seed.v6_quality --validate`
Dry run on a staging copy: `cd backend && python -m app.seed.v6_quality` (rolls back).
After verification, check the deployment log, compare audio fingerprints and re-audit actual counts. The acceptance target is a qualitative 9+/10 curriculum, not a claim of certified CEFR or IELTS scores. A full human editorial review of every existing lesson remains separate.
