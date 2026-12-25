"use client";

import { useRef, useState } from "react";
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
            ? chosen ? (result.is_correct ? "border-sage-500 bg-sage-50 text-sage-700" : "border-red-400 bg-red-50 text-red-800")
              : result.correct_answer === o.text && !result.is_correct ? "border-sage-400 border-dashed" : "border-slate-200"
            : chosen ? "border-navy-700 bg-navy-50 text-navy-900 ring-2 ring-navy-100" : "border-slate-200 hover:border-navy-300";
          return (
            <button key={o.key} type="button" disabled={disabled} onClick={() => set({ key: o.key })} aria-pressed={chosen}
              className={`rounded-xl border bg-white px-4 py-3 text-left text-sm font-medium transition ${state}`}>
              {o.text}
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
    <input aria-labelledby={`${q.id}-p`} className={`input ${result ? (result.is_correct ? "border-sage-500" : "border-red-400") : ""}`} value={a.text ?? ""}
      disabled={disabled} onChange={(e) => set({ text: e.target.value })} autoCapitalize="off" autoComplete="off"
      placeholder={lang === "mn" ? "Хариултаа бичнэ үү" : "Type your answer"} />
  );
}

export function ExerciseView({ ex, onResult, bilingual = false, cd = false }: { ex: ExercisePublic; onResult: (r: ExerciseResult) => void; bilingual?: boolean; cd?: boolean }) {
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
    <section className="card p-5 sm:p-6">
      <div className="mb-4">
        <h3 className="text-lg font-semibold text-navy-900">{ex.title}</h3>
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
      <ol className="space-y-6">
        {ex.questions.map((q, i) => {
          const r = byId[q.id];
          return (
            <li key={q.id}>
              <p id={`${q.id}-p`} className="mb-2 font-medium text-slate-900">
                <span className="mr-2 text-slate-400">{i + 1}.</span>{q.prompt}
              </p>
              <QuestionInput q={q} a={answers[q.id] ?? {}} set={(a) => setAnswers({ ...answers, [q.id]: a })} result={r}
                disabled={Boolean(result) || busy} />
              {r && r.is_correct !== null && (
                <div className={`mt-2 rounded-xl px-4 py-3 text-sm ${r.is_correct ? "bg-sage-50 text-sage-700" : "bg-red-50 text-red-800"}`}>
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
      <ExerciseSummary focus={result?.focus} improvement={result?.improvement} />
      {error && <div className="mt-4"><ErrorNote message={error} /></div>}
      <div className="mt-6 flex flex-wrap items-center gap-3">
        {!result ? (
          <>
            <button className="btn-primary" onClick={submit} disabled={!ready || busy}>{busy ? t("common.loading") : t("lesson.check")}</button>
            {!ready && <span className="text-sm text-slate-600">{t("lesson.unanswered", { n: missing })}</span>}
          </>
        ) : (
          <>
            {result.total_objective > 0 && (
              <span className="text-sm font-semibold text-navy-900">{result.correct} / {result.total_objective}</span>
            )}
            {result.results.some((r) => r.is_correct === false) && (
              <button className="btn-outline" onClick={retry}>{t("lesson.tryAgain")}</button>
            )}
          </>
        )}
      </div>
    </section>
  );
}
