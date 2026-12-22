"use client";

import { useState, type ReactNode } from "react";
import type { ExercisePublic, ExerciseResult, QuestionPublic } from "@/lib/types";
import { ErrorNote } from "../ui";
import { HighlightText, type Mark } from "./highlight";
import { groupsOf, QuestionGroups, type Q } from "./questions";
import { cdVars } from "./theme";

type Ans = { key?: string; text?: string; transcript?: string; duration_seconds?: number };

// lesson question types -> the computer-test question widgets
const TYPE: Record<string, string> = { mcq: "mcq", true_false_not_given: "tfng", yes_no_not_given: "ynng", matching: "matching" };
const KEYED = new Set(Object.keys(TYPE));

// a, b, c -> A, B, C; the numbers of a list of headings (i, ii, iii...) stay small, as on the test
const shown = (q: QuestionPublic, key: string) => (q.options?.some((o) => o.key === "ii") ? key : key.toUpperCase());

const wc = (t: string) => (t.trim().match(/\S+/g) ?? []).length;

/**
 * An IELTS-course exercise drawn like the computer-delivered test: a "Questions 1–N" block with its instruction,
 * gaps as numbered boxes, radio lists, the passage beside the questions (highlight and notes by right-click), and
 * a navigation bar with the question numbers. Checking and feedback work as in every other lesson.
 */
export function CdExercise({ ex, answers, setAnswer, result, busy, ready, error, onSubmit, onRetry, feedback, labels, audio, speaking }: {
  ex: ExercisePublic; answers: Record<string, Ans>; setAnswer: (id: string, a: Ans) => void; result: ExerciseResult | null; busy: boolean; ready: boolean;
  error: string | null; onSubmit: () => void; onRetry: () => void; feedback: (q: QuestionPublic) => ReactNode; labels: { check: string; retry: string };
  audio: ReactNode; speaking: (q: QuestionPublic, a: Ans, set: (a: Ans) => void, disabled: boolean) => ReactNode;
}) {
  const [current, setCurrent] = useState(1);
  const [marks, setMarks] = useState<Mark[]>([]);
  const locked = Boolean(result) || busy;
  const n = ex.questions.length;
  const open = ex.questions.filter((q) => q.question_type === "open_writing" || q.question_type === "open_speaking");
  const objective = ex.questions.filter((q) => !open.includes(q));

  // objective questions numbered 1..N for the shared widgets; letters shown in capitals as on the test
  const num = new Map(objective.map((q, i) => [i + 1, q]));
  const qs: Q[] = objective.map((q, i) => ({
    n: i + 1, type: TYPE[q.question_type] ?? "gap_fill", prompt: q.prompt,
    options: q.options?.map((o) => ({ key: shown(q, o.key), text: o.text })),
  }));
  const flat: Record<string, string> = {};
  objective.forEach((q, i) => {
    const a = answers[q.id];
    flat[String(i + 1)] = (KEYED.has(q.question_type) ? a?.key && shown(q, a.key) : a?.text) ?? "";
  });
  const set = (k: string, v: string) => {
    const q = num.get(Number(k));
    if (!q || locked) return;
    if (KEYED.has(q.question_type)) {
      const key = q.options?.find((o) => shown(q, o.key) === v)?.key;
      setAnswer(q.id, key ? { key } : {});
    } else setAnswer(q.id, { text: v });
  };
  const instr = ex.instructions_en ?? ex.instructions_mn ?? "";
  // a full practice test part already says which questions each instruction covers ("Questions 1-6: ...  Questions 7-13: ...")
  const ranged = /^Questions? \d/.test(instr);
  const groups = qs.length ? groupsOf(qs, ranged ? instr : qs.length > 1 ? `Questions 1-${qs.length}: ${instr}` : `Question 1: ${instr}`) : [];
  const answered = qs.filter((q) => flat[String(q.n)].trim()).length;
  const right = result?.results.filter((r) => r.is_correct).length;
  const go = (k: number) => {
    setCurrent(k);
    document.getElementById(`cdx-${ex.id}`)?.querySelector(`#q-${k}`)?.scrollIntoView({ block: "center", behavior: "smooth" });
  };

  const questions = (
    <fieldset disabled={locked} className="min-w-0">
      {qs.length > 0 && <QuestionGroups groups={groups} mn={false} answers={flat} set={set} focusQ={setCurrent} current={current} listening={Boolean(audio)} />}
      {result && objective.length > 0 && (
        <div className="mt-6 space-y-2 border-t border-[var(--cd-line)] pt-4">
          {objective.map((q, i) => <div key={q.id}><b className="mr-2">{i + 1}</b><span className="text-[0.9em]">{q.prompt}</span>{feedback(q)}</div>)}
        </div>
      )}
    </fieldset>
  );

  const openTasks = open.map((q) => {
    const a = answers[q.id] ?? {};
    const setA = (v: Ans) => !locked && setAnswer(q.id, v);
    if (q.question_type === "open_writing") {
      return (
        <div key={q.id} className="grid gap-4 lg:grid-cols-2">
          <div className="min-w-0 border border-[var(--cd-line)] p-5">
            <HighlightText text={q.prompt} marks={marks} onChange={setMarks} className="whitespace-pre-wrap" />
            {q.min_words && <p className="mt-3 text-[0.9em]">Write at least <b>{q.min_words}</b> words.</p>}
          </div>
          <div className="flex min-h-[18rem] flex-col border border-[var(--cd-line)] p-5">
            <textarea className="w-full flex-1 resize-none rounded-[3px] border border-[var(--cd-line-strong)] bg-[var(--cd-bg)] p-3 leading-relaxed focus:border-[var(--cd-accent)] focus:outline-none disabled:opacity-70"
              value={a.text ?? ""} onChange={(e) => setA({ text: e.target.value })} disabled={locked} spellCheck={false} autoCorrect="off" autoCapitalize="off" aria-label="Your answer" />
            <p className="mt-2 text-[0.9em]">Word count: <b>{wc(a.text ?? "")}</b></p>
            {feedback(q)}
          </div>
        </div>
      );
    }
    return (
      <div key={q.id} className="space-y-2">
        <p className={/You should say/i.test(q.prompt) ? "whitespace-pre-wrap rounded-[3px] border-2 border-[var(--cd-fg)] p-4" : "font-semibold"}>
          {n > 1 && <b className="mr-2">{ex.questions.indexOf(q) + 1}</b>}{q.prompt}
        </p>
        {speaking(q, a, setA, locked)}
        {feedback(q)}
      </div>
    );
  });

  return (
    <section id={`cdx-${ex.id}`} className="overflow-hidden rounded-[4px] border border-[var(--cd-line-strong)] bg-[var(--cd-bg)] text-[15px] text-[var(--cd-fg)]" style={cdVars()}>
      <div className="border-b border-[var(--cd-line)] bg-[var(--cd-panel)] px-5 py-3">
        <p className="font-bold">{ex.title}</p>
        {open.length > 0 && instr && <p className="text-[0.93em]">{instr}</p>}
        {qs.length > 0 && <p className="text-[0.93em]">{audio ? "Listen and answer" : ex.passage ? "Read the text and answer" : "Answer"} {qs.length > 1 ? `questions 1–${qs.length}` : "question 1"}.</p>}
      </div>

      <div className="space-y-5 p-4 sm:p-5">
        {audio}
        {typeof ex.data?.figure_svg === "string" && (
          // a map, plan or diagram the questions refer to (e.g. map labelling)
          // eslint-disable-next-line @next/next/no-img-element
          <img alt={typeof ex.data.figure_alt === "string" ? ex.data.figure_alt : "Map or diagram for the questions"} className="mx-auto block max-h-[28rem] w-full max-w-2xl border border-[var(--cd-line)] bg-white p-2"
            src={`data:image/svg+xml;utf8,${encodeURIComponent(ex.data.figure_svg)}`} />
        )}
        {ex.passage ? (
          <div className="grid gap-4 lg:grid-cols-2">
            <article className="max-h-[70vh] min-w-0 overflow-y-auto border border-[var(--cd-line)] p-5">
              <HighlightText text={ex.passage} marks={marks} onChange={setMarks} className="whitespace-pre-line leading-[1.65]" />
            </article>
            <div className="max-h-[70vh] min-w-0 overflow-y-auto border border-[var(--cd-line)] p-5">{questions}</div>
          </div>
        ) : qs.length > 0 && questions}
        {openTasks}
        {error && <ErrorNote message={error} />}
      </div>

      <footer className="flex flex-wrap items-center gap-2 border-t border-[var(--cd-line-strong)] bg-[var(--cd-foot)] px-3 py-2 text-[13px]">
        <nav className="flex flex-1 flex-wrap items-center gap-1" aria-label="Questions">
          {qs.length > 0 && <span className="mr-1 font-bold">Questions</span>}
          {qs.map((q) => {
            const r = result?.results.find((x) => x.question_id === num.get(q.n)?.id);
            const done = !!flat[String(q.n)].trim();
            const tone = r ? (r.is_correct ? "border-sage-600 bg-sage-600 text-white" : "border-red-600 bg-red-600 text-white")
              : q.n === current ? "border-[var(--cd-accent)] bg-[var(--cd-accent)] text-white ring-2 ring-[var(--cd-accent-soft)]"
              : done ? "border-[var(--cd-fg)] bg-[var(--cd-fg)] text-[var(--cd-bg)]" : "border-[var(--cd-line-strong)] bg-[var(--cd-bg)]";
            return <button key={q.n} type="button" onClick={() => go(q.n)} aria-label={`Question ${q.n}${done ? ", answered" : ""}`}
              className={`h-7 min-w-7 rounded-[2px] border px-1 text-[12px] font-semibold ${tone}`}>{q.n}</button>;
          })}
          {qs.length > 0 && <span className="ml-2 text-[var(--cd-muted)]">{result ? `${right} of ${result.total_objective} correct` : `${answered} of ${qs.length} answered`}</span>}
        </nav>
        {!result ? (
          <button type="button" onClick={onSubmit} disabled={!ready || busy}
            className="flex h-9 items-center gap-1.5 rounded-[3px] bg-[var(--cd-fg)] px-4 font-semibold text-[var(--cd-bg)] disabled:opacity-40">
            <svg viewBox="0 0 24 24" className="h-4 w-4" fill="none" stroke="currentColor" strokeWidth="3" aria-hidden><path d="M5 12.5l4.5 4.5L19 7" /></svg>{labels.check}
          </button>
        ) : result.results.some((r) => r.is_correct === false) && (
          <button type="button" onClick={onRetry} className="h-9 rounded-[3px] border border-[var(--cd-line-strong)] bg-[var(--cd-bg)] px-4 font-semibold">{labels.retry}</button>
        )}
      </footer>
    </section>
  );
}
