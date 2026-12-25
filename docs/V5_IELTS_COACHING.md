# IELTS Academic V5 coaching review

- 13 core strategy blocks (reading, Task 1/2 writing, Speaking Parts 1/2/3) revised with examples, evidence-based advice and more natural response guidance.
- All 12 model writing/speaking answers in the four course practice tests reviewed against available prompts, and Task 1 models checked against the supplied chart/diagram labels.
- Five model answers corrected: commuting arithmetic clarified as a five-day week, process overview comma splice and unsupported detail fixed, conservation claim qualified, journey geography corrected, unsupported budget statistics removed.
- Each model answer now has a separate bilingual study note which appears only inside its existing collapsed model answer card. The note is not part of the model text or model word count.
- Existing model cards, question prompts, answer keys, and all audio sources remain intact, except the already-audited IELTS Set 1 listening prompt correction (answer disclosed in original question).
- Wider standalone IELTS tests, reading and listening question-level review, and productive exercises remain separate QA tasks. No listening scripts changed.

## IELTS Practice lessons in the teacher voice
Every IELTS Practice lesson except True/False/Not Given, which was already a pilot, now follows the "Teacher voice" section of `V5_HUMANISATION_STANDARD.md`.

- **Strategy cards:** 16 rewritten and 6 added, so every lesson has one that belongs to its own task. The 12 that already had V5 wording were changed in `v5_pilot_blocks.json`.
- **Answers:** all 49 listening and reading questions explain why the answer is right, with the words from the recording or passage. Before, none of them had an explanation.
- **Matching headings:** two wrong headings were added, so the last paragraph can no longer be answered by elimination. The right answers and their keys are the same.
- **Writing and speaking:** each of the 12 lessons has a model or sample answer to its own question, closed until the student opens it, with a note on what to learn from it.

`v5_ielts_lessons.json` holds the texts and `v5_ielts_lessons.py` applies them inside `python -m app.seed.v5_apply`. Listening lessons get explanations and tip cards only: recordings, transcripts, voices, prompts and answer keys are not written, and the code refuses any other field. The full practice tests and the standalone IELTS tests are not part of this batch.

Wrong answers in the IELTS course no longer show the general Mongolian hint to students below B2. It replaced the English explanation of the answer, and IELTS is English only for everyone.
