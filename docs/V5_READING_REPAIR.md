# V5 reading accuracy batch

- 22 B1–C2 reading passages: remove duplicate and name-variant extensions, preserve their first two paragraphs, clarify inconsistent stories.
- Replace 58 repeated questions with individually reviewed statements; retain numerical grading keys, question IDs, order and points. Four additional prompt/option fixes address inconsistent names, a cake story and a relationship error.
- Four of those 58 were not word-for-word repeats: they still used a character's former name (John, Ben) in the marathon, question-tags and ellipsis lessons. Their order and old wording were worked out from the seed files, not read from the live database, so the dry run must confirm them; it stops with an error if they differ.
- Deploy this branch's code before running the repair. The older reading sync adds the repeated paragraph back if it runs after the repair.
- No listening passages or recordings are touched. Existing learner answer history retains its numerical result, although repaired question wording now differs from what some learners originally saw.
- Use `cd backend && python -m app.seed.v5_apply` against a schema-compatible staging database restored from the current curriculum. Default mode rolls back; `--apply` commits only after pre/post audio checks.
- Do not run the legacy full seeder against the production database for this batch. The old seed also contains broad name/currency replacements and listening sync paths. The V5 release procedure must be tested separately.
- The patch deliberately fails if audited text, question keys, or translations have changed; inspect new content rather than forcing replacement.
- Fresh database seeding is not equivalent to this legacy-data repair. The reading sync now avoids re-extending a lesson when it already has the complete question count.
