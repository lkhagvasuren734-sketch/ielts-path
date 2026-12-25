# V5 grammar, translation and answer corrections

`backend/app/seed/v5_corrections.json` lists the corrections and `v5_corrections.py` applies them. They fix mistakes only; they do not restyle lessons.

- **Questions:** two correct options, a missing correct answer, a prompt with a mistake in it, or two alternatives stored as one answer ("I'll call. / I'm going to call."), which nobody could type.
- **Word meanings:** lesson word lists and explanations now show the same reviewed Mongolian meaning as the vocabulary table, and meanings that were wrong in both places are corrected.
- **Wording:** English and Mongolian mistakes in rules, examples, reading passages and prompts, and names that did not match the passage.
- **Marking:** in error-correction and rewrite questions, short and long forms ("isn't" and "is not") count as the same answer. Gap-fill and IELTS marking is unchanged.

## How it is applied

- `python -m app.seed.v5_apply` applies the list after the reading repairs, inside the same transaction and audio fingerprint check. The default is a dry run. A fresh seed applies it too.
- Each correction matches the exact wording that was reviewed. Wording that is not in the database is printed as `Correction not matched` and nothing is changed for it, so read that list in the dry run.
- IDs, question order, points, multiple-choice answer keys, recorded transcripts, voices, audio links and IELTS tests are not changed. A repeat run changes nothing.
- On a fresh seed, five name corrections stay unmatched. The live site renamed those characters in the passage but not in its questions; a fresh seed still has the former name in both, so nothing is wrong there.

## Coverage

Read in full: grammar rules, grammar questions, unit and level-exam reading and listening with their questions, examples, common mistakes and vocabulary lists, A0 to C2. Checked by program only: A2 to C2 Mongolian writing and speaking prompts, warm-ups and tips, most IELTS test sets, and part of the vocabulary explanations.

## Left for the owner

- Some recorded texts contain odd wording ("In Brooklyn district", "a boat for the lake", a "ger camp" on a cycling weekend). Changing them would need new audio.
- Some pronunciations in the vocabulary lists lost their last sound (bear, ear, hair, near, square, theory) or have a misplaced stress mark. The V5 rules protect pronunciation, so these were not edited.
