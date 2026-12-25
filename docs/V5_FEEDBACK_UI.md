# V5 feedback and lesson UX pilot

- Objective mistakes now prioritise question-specific explanations; comprehension hints distinguish contradiction from absent information. Grammar examples complete the actual sentence when possible. Related follow-up practice excludes exercises requiring a passage or audio.
- Speaking feedback from a text transcript is explicitly provisional; neither voice nor pronunciation is scored in the displayed report. Existing scores are not rewritten. Corrections and stylistic alternatives are visually distinct. No new AI provider request was made for this development work.
- A warm-up has a clear reading layout and a keyboard-accessible Mongolian explanation toggle. Practice result explanations are visible and live regions announce results.
- Lesson navigation clears stale responses and prevents an outdated network response from replacing the current lesson.
- The BORO study tip (`BoroCoach`) is an optional bilingual, text-only companion that adapts to the lesson skill and recent submission. It is not an AI chatbot and is not enabled on level exams, IELTS simulations or listening lessons. No audio, paid API, mascot artwork, or new student-data storage is required.
- UI and backend regression tests are required on an isolated environment before release.

## BORO chat helper
The chat (`backend/app/services/boro.py`, `BoroChat.tsx`) is separate from the study tip and does call a paid AI service (Anthropic). It is off until `ANTHROPIC_API_KEY` is set in Render **and** an admin switches it on under Admin > Settings: Off, Only admins (to try it), or Members.

- Limits: members only, 15 questions per student per 24 hours, and a monthly budget for the whole site ($20). All can be changed on the same page. The highest possible cost of a question is booked in `boro_messages` before it is sent, so the budget holds when many students ask at once.
- One request per question, with no automatic retry and no server-side fallback model, because each could be billed on top of the booked cost.
- It does not depend on `AI_PROVIDER`: writing and speaking feedback stay off.
- BORO is hidden and refused on level exams, placement, the level test and IELTS tests. It gets the lesson text and the exercise questions, never answer keys or listening transcripts, and no name or email.
- Prices in `PRICES` are copied from Anthropic's price list. Update them if the model or its price changes.

## Personal feedback on the student's own answer
No AI provider is called for any of this, so it adds no running cost. It follows the "Teacher voice" section of `V5_HUMANISATION_STANDARD.md`.

- **The exact difference** (`services/answer_diagnosis.py`): a wrong answer is compared with the closest accepted answer and one cause is named: a missing ending, a missing or extra word, the word order, a spelling slip, an apostrophe, True or False chosen where the text gives nothing. If the cause isn't certain, nothing is said and the question's own explanation stands alone.
- **The shared cause**: when two or more mistakes in one exercise or IELTS test have the same cause, a box under the answers says so and gives one thing to check next time. A second try also says how many of the earlier mistakes are now right.
- **Notes on writing and speaking** (`services/text_notes.py`): shown when there is no AI feedback. They quote the student's own sentence with the change to make, one thing that works and one next step. A mistake that was also in the previous text is marked. The checks are narrow on purpose; add one only if it leaves correct texts alone (see `tests/test_personal_feedback.py`).
- **Repeated mistakes** cover the last 30 days, use the unit's title and link to its first lesson.
- **Off-topic check**: a lesson writing prompt with fewer than six topic words no longer decides that an answer is off topic. Prompts such as "Write to a friend about your last holiday" marked good answers as off topic and lowered the score. Level exams and IELTS tests keep the old rule.
- Level exams still give no feedback on single answers. Answer keys, accepted answers and pass rules are unchanged. There is no database migration.
