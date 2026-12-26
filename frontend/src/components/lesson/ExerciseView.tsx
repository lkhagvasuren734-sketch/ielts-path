"use client";

import { useEffect, useRef, useState } from "react";
import { api, ApiError } from "@/lib/api";
import { useI18n } from "@/lib/i18n";
import type { ExercisePublic, ExerciseResult, QuestionPublic, QuestionResult } from "@/lib/types";
import { ErrorNote } from "../ui";
import { WrongAnswerFeedback } from "./WrongAnswerFeedback";
import { ExerciseSummary } from "./ExerciseSummary";
import { AudioPlayer } from "./AudioPlayer";
import { SpeakingInput } from "./SpeakingInput";
import { FeedbackPanel } from "../FeedbackPanel";
import { CdExercise } from "../cd-ielts/exercise";
import { BoroReaction } from "./BoroCoach";

type Ans = { key?: string; text?: string; transcript?: string; duration_seconds?: number };
const KEYED = new Set(["mcq", "true_false_not_given", "yes_no_not_given", "matching"]);

function wordCount(s: string) {
  return s.trim() ? s.trim().split(/\s+/).length : 0;
}

export function QuestionInput({ q, a, set, result, disabled }: {
  q: QuestionPublic; a: Ans; set: (a: Ans) => void; result?: QuestionResult; disabled: boolean;
}) {
  const { t, lang } = useI18n();
  if (KEYED.has(q.question_type) && q.options) {
    return (
      <div className="grid gap-2 sm:grid-cols-2">
        {q.options.map((o) => {
          const chosen = a.key === o.key;
          const state = result
            ? chosen ? (result.is_correct ? "border-navy-800 bg-ice-200" : "border-coral-500 bg-coral-100")
              : result.correct_answer === o.text && !result.is_correct ? "border-dashed border-navy-800 bg-white" : "border-ice-200 bg-white"
            : chosen ? "border-navy-800 bg-ice-200" : "border-ice-200 bg-white hover:border-ice-300";
          return (
            <button key={o.key} type="button" disabled={disabled} onClick={() => set({ key: o.key })} aria-pressed={chosen}
              className={`flex min-h-14 items-center justify-between gap-3 rounded-2xl border-[3px] px-5 py-3 text-left text-base font-semibold text-navy-900 transition ${state}`}>
              <span>{o.text}</span>
              {result && chosen && <span className="shrink-0 text-sm">{result.is_correct ? t("lesson.correct") : t("lesson.incorrect")}</span>}
            </button>
          );
        })}
      </div>
    );
  }
  if (q.question_type === "open_writing") {
    const wc = wordCount(a.text ?? "");
    return (
      <div>
        <textarea aria-labelledby={`${q.id}-p`} className="input min-h-44 leading-relaxed" value={a.text ?? ""} disabled={disabled}
          onChange={(e) => set({ text: e.target.value })} spellCheck={false} />
        <div className="mt-1 flex justify-between text-xs text-slate-500">
          <span>{q.min_words ? t("lesson.minWords", { n: q.min_words }) : ""}</span>
          <span className={q.min_words && wc < q.min_words ? "text-amber-700" : "text-sage-700"}>{wc} {t("lesson.words")}</span>
        </div>
      </div>
    );
  }
  if (q.question_type === "open_speaking") {
    return <SpeakingInput value={a.transcript ?? ""} disabled={disabled} onChange={(v) => set({ ...a, transcript: v })}
      onDuration={(s) => set({ ...a, duration_seconds: (a.duration_seconds ?? 0) + s })} />;
  }
  return (
    <input aria-labelledby={`${q.id}-p`} className={`input ${result ? (result.is_correct ? "border-navy-800 bg-ice-200" : "border-coral-500 bg-coral-100") : ""}`} value={a.text ?? ""}
      disabled={disabled} onChange={(e) => set({ text: e.target.value })} autoCapitalize="off" autoComplete="off"
      placeholder={lang === "mn" ? "Хариултаа бичнэ үү" : "Type your answer"} />
  );
}

/** The sentence with the chosen answer written into its gap. */
function Prompt({ text, answer }: { text: string; answer?: string }) {
  const parts = text.split(/_{2,}/);
  if (parts.length !== 2) return <>{text}</>;
  return <>{parts[0]}<span className="inline-block min-w-24 border-b-4 border-sky-500 text-center text-navy-800">{answer && answer.length <= 40 ? answer : "\u00a0"}</span>{parts[1]}</>;
}

export function ExerciseView({ ex, onResult, bilingual = false, cd = false, oneByOne = false, boro = false }: { ex: ExercisePublic; onResult: (r: ExerciseResult) => void; bilingual?: boolean; cd?: boolean; oneByOne?: boolean; boro?: boolean }) {
  const { t, pick, lang } = useI18n();
  const [answers, setAnswers] = useState<Record<string, Ans>>({});
  const [result, setResult] = useState<ExerciseResult | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const started = useRef(Date.now());
  const plays = useRef(0);

  const isOpen = (q: QuestionPublic) => q.question_type === "open_writing" || q.question_type === "open_speaking";
  const missing = ex.questions.filter((q) => {
    const a = answers[q.id];
    if (!a) return true;
    if (q.question_type === "open_speaking") return !a.transcript?.trim();
    return !(a.key || a.text?.trim());
  }).length;
  const ready = missing === 0;

  // Short exercises show one question at a time. Anything with a text, recording or picture to look back at keeps all its questions in view.
  // The answers are still sent together, so marking and scores work exactly as before.
  const [at, setAt] = useState(0);
  const promptRef = useRef<HTMLParagraphElement>(null);
  const moved = useRef(false);
  const stepped = oneByOne && !result && ex.questions.length > 1 && !ex.passage && !ex.audio_url && !ex.has_audio_transcript
    && typeof ex.data?.figure_svg !== "string" && !ex.questions.some(isOpen);
  const go = (i: number) => { moved.current = true; setAt(i); };
  useEffect(() => { if (moved.current) { moved.current = false; promptRef.current?.focus({ preventScroll: true }); } }, [at]);
  const answered = (q: QuestionPublic) => Boolean(answers[q.id]?.key || answers[q.id]?.text?.trim());

  async function submit() {
    setBusy(true);
    setError(null);
    try {
      const r = await api.post<ExerciseResult>(`/exercises/${ex.id}/submit`, {
        answers: ex.questions.map((q) => ({ question_id: q.id, ...answers[q.id] })),
        time_spent_seconds: Math.min(7200, Math.round((Date.now() - started.current) / 1000)),
        plays_used: plays.current || null,
      });
      setResult(r);
      onResult(r);
    } catch (e) {
      setError(e instanceof ApiError ? (lang === "mn" && e.messageMn) || e.message : t("common.error"));
    } finally {
      setBusy(false);
    }
  }

  function retry() {
    setResult(null);
    setAt(Math.max(0, ex.questions.findIndex((q) => result?.results.find((r) => r.question_id === q.id)?.is_correct === false)));
    setAnswers((prev) => Object.fromEntries(Object.entries(prev).filter(([id]) => {
      const r = result?.results.find((x) => x.question_id === id);
      return r?.is_correct; // keep correct answers, clear the wrong ones
    })));
    started.current = Date.now();
  }

  const byId = Object.fromEntries((result?.results ?? []).map((r) => [r.question_id, r]));

  // IELTS course: the same screen as computer-delivered IELTS (see components/cd-ielts)
  if (cd) {
    const feedback = (q: QuestionPublic) => {
      const r = byId[q.id];
      if (!r) return null;
      return (
        <>
          {r.is_correct !== null && (
            <div className={`mt-2 rounded-[3px] border px-3 py-2 text-[0.9em] ${r.is_correct ? "border-sage-300 bg-sage-50 text-sage-700" : "border-red-200 bg-red-50 text-red-800"}`}>
              <p className="font-semibold">{r.is_correct ? `✓ ${t("lesson.correct")}` : `✗ ${t("lesson.incorrect")}`}{!r.is_correct && r.correct_answer && <> · {t("lesson.answer")}: <strong>{r.correct_answer}</strong></>}</p>
              {!r.is_correct && (r.feedback ? <WrongAnswerFeedback f={r.feedback} /> : (r.explanation_en || r.explanation_mn) && (
                <p className="mt-1 text-slate-700">{r.explanation_en}{r.explanation_mn && <span className="block text-slate-500" lang="mn">{r.explanation_mn}</span>}</p>
              ))}
            </div>
          )}
          {isOpen(q) && (
            <div className="mt-3">
              <p className="mb-3 rounded-[3px] bg-navy-50 px-4 py-3 text-sm text-navy-800">{t("lesson.submitted")}</p>
              {r.submission_id && <FeedbackPanel kind={q.question_type === "open_writing" ? "writing" : "speaking"} id={r.submission_id} />}
            </div>
          )}
        </>
      );
    };
    return (
      <>
      <CdExercise ex={ex} answers={answers} setAnswer={(id, a) => setAnswers((prev) => ({ ...prev, [id]: a }))} result={result} busy={busy}
        ready={ready} error={error} onSubmit={submit} onRetry={retry} feedback={feedback} labels={{ check: busy ? t("common.loading") : t("lesson.check"), retry: t("lesson.tryAgain") }}
        audio={(ex.audio_url || ex.has_audio_transcript) ? (
          <AudioPlayer exerciseId={ex.id} audioUrl={ex.audio_url} hasScript={ex.has_audio_transcript} hasFile={ex.has_audio_file} speedChoice={ex.speed_choice} maxPlays={ex.max_plays} leadIn
            onPlay={(n) => { plays.current = n; }} />
        ) : null}
        speaking={(q, a, set, disabled) => <SpeakingInput value={a.transcript ?? ""} disabled={disabled} onChange={(v) => set({ ...a, transcript: v })}
          onDuration={(s) => set({ ...a, duration_seconds: (a.duration_seconds ?? 0) + s })} />} />
      <ExerciseSummary focus={result?.focus} improvement={result?.improvement} />
      </>
    );
  }

  return (
    <section className="panel">
      <div className="mb-5">
        <h2 className="text-xl font-bold text-navy-900">{ex.title}</h2>
        {/* Exercise content stays English. Instructions are shown in both languages at A1 only. */}
        {(ex.instructions_en || ex.instructions_mn) && (
          <>
            <p className="mt-1 text-sm text-slate-600">{ex.instructions_en ?? ex.instructions_mn}</p>
            {bilingual && ex.instructions_en && ex.instructions_mn && (
              <p lang="mn" className="mt-0.5 text-sm text-slate-500">{ex.instructions_mn}</p>
            )}
          </>
        )}
      </div>
      {(ex.audio_url || ex.has_audio_transcript) && (
        <div className="mb-5">
          <AudioPlayer exerciseId={ex.id} audioUrl={ex.audio_url} hasScript={ex.has_audio_transcript} hasFile={ex.has_audio_file} speedChoice={ex.speed_choice} maxPlays={ex.max_plays}
            onPlay={(n) => { plays.current = n; }} />
        </div>
      )}
      {typeof ex.data?.figure_svg === "string" && (
        // eslint-disable-next-line @next/next/no-img-element
        <img alt="Map or diagram for the questions" className="mx-auto mb-6 block max-h-[28rem] w-full max-w-2xl rounded-xl border border-slate-200 bg-white p-2"
          src={`data:image/svg+xml;utf8,${encodeURIComponent(ex.data.figure_svg)}`} />
      )}
      {ex.passage && (
        <article className="mb-6 max-h-[28rem] overflow-y-auto whitespace-pre-line rounded-2xl bg-slate-50 p-5 text-[15px] leading-7 text-slate-800">
          {ex.passage}
        </article>
      )}
      {stepped && (
        <div className="mb-6 flex gap-1.5" role="group" aria-label={lang === "mn" ? "Асуултууд" : "Questions"}>
          {ex.questions.map((q, i) => (
            <button key={q.id} type="button" onClick={() => go(i)} aria-current={i === at ? "step" : undefined}
              aria-label={`${lang === "mn" ? "Асуулт" : "Question"} ${i + 1} / ${ex.questions.length}`} className="flex h-8 flex-1 items-center">
              <span className={`h-2.5 w-full rounded-full ${i === at ? "bg-coral-500" : answered(q) ? "bg-navy-800" : "bg-[#e1e8f1]"}`} />
            </button>
          ))}
        </div>
      )}
      <ol className="space-y-8">
        {ex.questions.map((q, i) => {
          if (stepped && i !== at) return null;
          const r = byId[q.id];
          return (
            <li key={q.id}>
              <p id={`${q.id}-p`} ref={stepped ? promptRef : undefined} tabIndex={stepped ? -1 : undefined}
                className={stepped ? "mb-6 text-balance font-display text-2xl font-bold leading-snug text-navy-900 outline-none sm:text-3xl sm:leading-snug" : "mb-3 text-lg font-semibold leading-snug text-navy-900"}>
                {!stepped && <span className="mr-2 text-ink-soft">{i + 1}.</span>}
                {stepped && q.options ? <Prompt text={q.prompt} answer={q.options.find((o) => o.key === answers[q.id]?.key)?.text} /> : q.prompt}
              </p>
              <QuestionInput q={q} a={answers[q.id] ?? {}} set={(a) => setAnswers({ ...answers, [q.id]: a })} result={r}
                disabled={Boolean(result) || busy} />
              {r && r.is_correct !== null && (
                <div className={`mt-3 rounded-2xl px-5 py-4 ${r.is_correct ? "bg-ice-100 text-navy-800" : "bg-coral-100 text-coral-800"}`}>
                  <p className="font-semibold">{r.is_correct ? `✓ ${t("lesson.correct")}` : `✗ ${t("lesson.incorrect")}`}</p>
                  {!r.is_correct && r.correct_answer && <p className="mt-0.5">{t("lesson.answer")}: <strong>{r.correct_answer}</strong></p>}
                  {r.feedback && !r.is_correct ? <WrongAnswerFeedback f={r.feedback} /> : (
                    (r.explanation_en || r.explanation_mn) && !r.is_correct && (
                      <p className="mt-1 text-slate-700">{r.explanation_en}{r.explanation_mn && <span className="block text-slate-500" lang="mn">{r.explanation_mn}</span>}</p>
                    )
                  )}
                </div>
              )}
              {r && isOpen(q) && (
                <div className="mt-3">
                  <p className="mb-3 rounded-xl bg-navy-50 px-4 py-3 text-sm text-navy-800">{t("lesson.submitted")}</p>
                  {r.submission_id && (
                    <FeedbackPanel kind={q.question_type === "open_writing" ? "writing" : "speaking"} id={r.submission_id} />
                  )}
                </div>
              )}
            </li>
          );
        })}
      </ol>
      {boro && result && <div className="mt-8"><BoroReaction result={result} lang={lang} /></div>}
      <ExerciseSummary focus={result?.focus} improvement={result?.improvement} />
      {error && <div className="mt-4"><ErrorNote message={error} /></div>}
      <div className="mt-6 flex flex-wrap items-center gap-3">
        {!result ? (
          <>
            {stepped && at > 0 && <button type="button" className="btn-soft px-6 py-3.5 text-base" onClick={() => go(at - 1)}>{t("common.back")}</button>}
            {stepped && at < ex.questions.length - 1 && !ready
              ? <button type="button" className="btn-primary min-w-36 px-6 py-3.5 text-base" onClick={() => go(at + 1)}>{t("common.next")}</button>
              : <button type="button" className="btn-primary min-w-36 px-6 py-3.5 text-base" onClick={submit} disabled={!ready || busy}>{busy ? t("common.loading") : t("lesson.check")}</button>}
            {!ready && (!stepped || at === ex.questions.length - 1) && <span className="text-ink-soft">{t("lesson.unanswered", { n: missing })}</span>}
          </>
        ) : (
          <>
            {result.total_objective > 0 && (
              <span className="font-display text-xl font-bold text-navy-900">{result.correct} / {result.total_objective}</span>
            )}
            {result.results.some((r) => r.is_correct === false) && (
              <button type="button" className="btn-primary px-6 py-3.5 text-base" onClick={retry}>{t("lesson.tryAgain")}</button>
            )}
          </>
        )}
      </div>
    </section>
  );
}
