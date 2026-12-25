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

## Teacher voice
The level list above says what to teach. This section says how a lesson should sound: like a teacher who knows this student, not like a reference book. The four pilot lessons below are the worked examples.

1. **Start from a situation, then name the grammar.** "Your friend is standing outside her flat. She says: I've lost my keys" comes before "present perfect".
2. **Talk to one student.** Use "you". Say what to do next, not what "learners should" do.
3. **Say why the mistake happens.** Mongolian has no word for "am" in «Би оюутан». A student who knows that can catch the mistake alone.
4. **One idea in each card.** If two cards say the same thing, rewrite one of them to do a different job.
5. **Use people and details that could be real.** Nomin from Erdenet, a tyre changed in the rain. Avoid lists of unrelated sentences.
6. **Give every task a reader and a reason.** "Write to your new classmates", not "Write 4–5 sentences about yourself".
7. **Make feedback answer the mistake.** Point to the word in the question that decides the answer and say what to do with it. "We + are." is not feedback. Every question a student can get wrong needs its own explanation.
8. **Never ask for an answer the student cannot guess.** If only one rewrite is accepted, the question must show which words to use.
9. **A model answer must follow its own task** (length, topic, level) and sound like a good student, not a brochure.
10. **Write the Mongolian as Mongolian.** Give the same help in natural sentences; do not translate line by line. A0 to B1 need it. B2 to C2 and IELTS are shown in English only.

Keep out: stock phrases ("let's dive in", "it is important to note"), praise with no reason, long dashes, exam claims we cannot support, and slang a student could not repeat to an examiner.

Sentence length: A0 and A1 use short sentences and words the student has met, with at most one new word in a card. From B1, vary the length. At C1 and C2 the difficulty comes from the thinking, not from rare words.

### Before and after
| | Before | After |
|---|---|---|
| Rule, A1 | We use be to say who we are, what we are like and where we are. | In Mongolian, 'I student' is a full sentence. English needs one more small word: I am a student. |
| Feedback, A1 | We + are. | We means two or more people, so use are. |
| Rule, B1 | The Present Perfect connects the past with the present. | Your friend is standing outside her flat. She calls you and says: I've lost my keys. |
| Task, C1 | Write an IELTS-style paragraph using at least five hedging devices. | Someone in a parents' group writes: 'Social media is destroying our children.' Write a reply. Claim only what you could defend. |
| Feedback, IELTS | It began in 1985. | False. Rangers have provided food 'since 1985', so it can't have begun in the 1990s. The other date, the 2010s, belongs to the genetic studies. |

## Pilot lessons
Four units are rewritten from the first card to the last check, except their listening lessons:

- A1 `be-and-basic-sentences`
- B1 `present-perfect`
- C1 `c1-hedging`
- IELTS Reading `tfng` (one lesson; its passage is unchanged)

The changes are in `v5_pilot_lessons.json` (147 entries), with the objectives and first cards in `v5_pilot_blocks.json` and the B1 and C1 reading passages in `v5_reading_repairs.json`. `python -m app.seed.v5_apply` applies them with the other V5 updates and prints any text it could not match. IDs, question order, answer keys, accepted answers, audio and transcripts stay the same. The owner approved the pilots on 25 December 2026.

## A0, A1 and A2 lessons
After the owner approved the pilots, all 59 A0 to A2 grammar units follow the same voice: 12 A0, 25 A1 (including the pilot) and 22 A2. That covers objectives, rule cards, examples, the reasons under common mistakes, tips, task instructions, open tasks and the explanation of every answer. Some unclear questions were given a cue so that only one answer fits. The speaking labs and the independent checks at these levels are rewritten too.

The 36 word units have new objectives, study advice and review cards. Their word lists, definitions, example sentences and word-meaning answers are unchanged.

Left alone: listening lessons and every exercise with a recording, level exams, warm-ups (already reviewed), exercise titles, answer keys and accepted answers.

- The reviewed old and new wording is in `v5_lessons_a0.json`, `v5_lessons_a1.json`, `v5_lessons_a2.json` and `v5_lessons_words.json` (3,176 entries). `v5_level_lessons.py` applies them inside `v5_apply`, after the corrections, with the same guards as the pilots.
- The old wording comes from a full local seed, not from production. Read every "Lesson text not matched" line in the staging dry run: that text differs there, was not changed, and needs its own entry. Expect some where production uses another first name (Jake for Ben) or an earlier Mongolian wording.
- Objectives were generated, and their later lines differ between databases, so they are matched by their first line.
- On a second run some corrections print "Correction not matched" because the rewrite replaced the sentence they corrected. Nothing is changed by that run.

## B1 and B2 lessons
The remaining 21 B1 grammar units (Present Perfect was the pilot) and all 22 B2 grammar units follow the same voice, with the same scope as A0 to A2. B1 starts from everyday experience and asks for reasons. B2 starts from a decision and asks for a trade-off or a careful claim. The 36 word units at these levels have new objectives, study advice and review cards. The speaking labs, the independent checks and the three B2 skills modules have new guidance, tasks and feedback.

- The wording is in `v5_lessons_b1.json` and `v5_lessons_b2.json` (2,475 entries) and goes through the same updater, limits and tests.
- B1 is in English and Mongolian. B2 is in English only, because the app hides Mongolian from B2 upwards. The old Mongolian text stays in the database there and is not shown.
- Six objectives that were written by hand for the first V5 pilot are unchanged.
- The right option stood first in about six of ten questions. `v5_option_order.py` runs after the wording and spreads it over the positions. Keys, texts and answer keys stay. The order comes from the question's place in the course, so a second run changes nothing. Numbers, "all of these", Yes / No, word lists that an exercise repeats, listening and level exams keep their order.

## C1 and C2 lessons
- `v5_lessons_c1.json` and `v5_lessons_c2.json` (2,660 entries) rewrite the 32 grammar units, the 29 word units, the long readings, the speaking labs and the transfer checks. `v5_advanced_lessons.py` applies them inside `v5_apply`, after the A0 to B2 step.
- What makes a question C1 or C2 here: the sentence needs its context, two answers look possible at first, or the student has to say what a form implies. Rare words are not the difficulty. Reading questions ask for inference, tone and the writer's attitude.
- `v5_challenges.json` adds one exercise of five harder questions, called Challenge, to each grammar unit.
- Every question keeps its ID, its answer key and its accepted answers. The right option used to stand first in about nine of ten grammar questions, and the app shows options in the stored order, so the options were moved and their keys moved with them.
- Where an exercise mixes question types, a sentence with a mistake now ends with "(Correct the mistake.)". Before, nothing told the student what to do with it.
- In the word units, a gap sentence now gives enough context and a first letter. The old ones could only be answered from a Mongolian gloss, although these levels are shown in English only.
- The entries hold no Mongolian. When an English text is replaced, the hidden translation of the old text is emptied. Differences in hidden Mongolian never block an entry.
- `previous_passages`, `previous_prompts` and `previous_en` in the two older files hold wording that an earlier V5 run may already have applied, so a second release run does not stop.
- Left as they were: listening lessons, level exams, warm-ups and the c1-hedging pilot.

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
