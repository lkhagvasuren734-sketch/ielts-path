# V5 humanisation standard and pilot

## Non-negotiable
- Existing listening recordings, transcripts, practical-English speech, voice mappings and audio IDs are immutable. No voice generation. Questions can be corrected only against existing recordings.
- Preserve content IDs, scoring keys, subscriptions and learner data. Use narrow, audited, idempotent updates. Stop on incompatible text rather than overwrite.
- A0: simple steps, model language, short practical exchanges and clear Mongolian support.
- A1: everyday situations, short personal sentences and basic word choice.
- A2: short connected descriptions, past events, questions and scaffolded interaction.
- B1: personal experiences, reasons, explanations and meaningful grammar contrasts.
- B2: realistic decisions and trade-offs, nuanced questions and justification.
- C1: register, implicit meaning, discourse, inference and precise language.
- C2: complex reasoning and pragmatic distinction, not merely longer or rarer words.
- IELTS: respond to the exact question, show evidence, avoid fixed templates or invented exam rules. Natural speaking rather than mandatory sentence counts. Practice with realistic examples and clear feedback.

## First tested content batch
- 21 general-English units (3 per level, A0–C2): 42 individually written objectives and contextual warm-ups, bilingual.
- 11 IELTS Academic coaching blocks: reading question type strategies, writing Task 1 and Task 2, speaking Parts 1 and 3.
- 2 A0/A1 rule blocks: correct the inaccurate claim about the verb be.
- IELTS Set 1 listening Q1: remove answer embedded in the question in both test and standalone part, with no transcript or answer-key changes.
- 22 separate reading passages and 58 question corrections from the P0 repair.

## Expanded A0–C2 warm-ups
All 238 existing general-English warm-ups have been individually rewritten: A0 24, A1 38, A2 34, B1 35, B2 45, C1 34, C2 28. This includes 217 additions beyond the original 21 pilots. Advanced levels now use more demanding tasks, including ambiguity, evidential strength, register, argumentation, inference and pragmatic nuance. Each warm-up is bilingual.

This is coverage of existing warm-up blocks, not a claim that every lesson or exercise has now been editorially reviewed. Modules without a warm-up and non-warm-up grammar explanations, vocabulary examples and practice exercises require separate review.

## Release gate
1. Apply unit tests for repair functions; run the guarded dry-run on a compatible isolated database snapshot.
2. Check protected fingerprints before and after; confirm no question duplicates, no changed grading keys, and no audio generation.
3. Read pilot lessons on mobile and desktop, checking Mongolian wording and exercise alignment.
4. Roll out remaining units in batches with the same standard; review every lesson rather than mechanically rewriting.
5. Run backend and frontend regression suites. Confirm the approved source snapshot and backup can be restored. Do not merge/deploy until the gate passes.

These changes are pilot content, not a completed full curriculum review.
