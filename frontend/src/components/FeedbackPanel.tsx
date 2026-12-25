"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import { api, ApiError } from "@/lib/api";
import { useI18n } from "@/lib/i18n";
import type { TextNote } from "@/lib/types";
import { TextNotes } from "./TextNotes";

type Criterion = { name: string; band: number; comment_en: string; comment_mn: string };
type Correction = { original: string; corrected: string; explanation_en: string; explanation_mn: string; kind?: "error" | "improvement" | "uncertain"; why_mn?: string; practice_en?: string };
export type AIFeedbackData = {
  estimated_band: number; cefr_estimate: string; summary_en: string; summary_mn: string; criteria: Criterion[];
  strengths_en: string[]; strengths_mn: string[]; corrections: Correction[]; next_steps_en: string[]; next_steps_mn: string[];
  improved_version?: string; useful_phrases?: string[]; disclaimer_en: string; disclaimer_mn: string;
};
type Rubric = { score?: number; criteria?: Record<string, number>; notes?: TextNote[]; linkers_used?: string[]; flags?: string[] };

export const RUBRIC_FLAGS: Record<string, [string, string]> = {
  off_topic: ["Your answer doesn't seem to address the task topic, so the score was lowered.", "Хариулт даалгаврын сэдэвтэй холбоо багатай байгаа тул оноог бууруулсан."],
  repetitive: ["The same sentences or phrases are repeated a lot, so the score was lowered.", "Ижил өгүүлбэр, хэллэг олон давтагдсан тул оноог бууруулсан."],
  copied_prompt: ["Text copied from the task doesn't count towards your word count.", "Даалгавраас хуулсан хэсэг үгийн тоонд орохгүй."],
};
export type Submission = {
  id: string; prompt: string; text?: string; transcript?: string | null; task_type?: string; part?: string;
  score: string | null; estimated_band: string | null; feedback_status: "pending" | "ready" | "failed" | "unavailable";
  created_at: string;
  feedback: { provider: string; rubric: Rubric | null; ai: AIFeedbackData | null; ai_error: string | null } | null;
};

const CRIT: Record<string, [string, string]> = {
  task: ["Task completion", "Даалгаврын гүйцэтгэл"], grammar: ["Sentence control", "Өгүүлбэрийн бүтэц"],
  vocabulary: ["Vocabulary range", "Үгсийн баялаг"], cohesion: ["Linking & cohesion", "Уялдаа холбоо"],
  relevance: ["Relevance to the task", "Сэдэвт хамаарах байдал"],
  task_response: ["Task response", "Даалгаврын хариулт"], coherence_cohesion: ["Coherence & cohesion", "Уялдаа холбоо"],
  lexical_resource: ["Lexical resource", "Үгсийн баялаг"], grammatical_range_accuracy: ["Grammar range & accuracy", "Дүрмийн хүрээ ба нарийвчлал"],
  fluency_coherence: ["Fluency & coherence", "Чөлөөтэй байдал ба уялдаа"], pronunciation: ["Pronunciation", "Дуудлага"],
};

const POLL_MS = 4000;
const POLL_LIMIT = 45; // ~3 minutes

export function FeedbackPanel({ kind, id, initial }: { kind: "writing" | "speaking"; id: string; initial?: Submission }) {
  const { lang } = useI18n();
  const mn = lang === "mn";
  const [s, setS] = useState<Submission | null>(initial ?? null);
  const [err, setErr] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const polls = useRef(0);
  const base = kind === "writing" ? `/writing/submissions/${id}` : `/speaking/attempts/${id}`;

  const load = useCallback(() => api.get<Submission>(base).then(setS).catch(() => undefined), [base]);
  useEffect(() => { if (!initial) load(); }, [initial, load]);
  useEffect(() => {
    if (s?.feedback_status !== "pending" || polls.current >= POLL_LIMIT) return;
    const t = setTimeout(() => { polls.current += 1; load(); }, POLL_MS);
    return () => clearTimeout(t);
  }, [s, load]);

  async function retry() {
    setBusy(true); setErr(null);
    try {
      await api.post(`${base}/ai-feedback`);
      polls.current = 0;
      await load();
    } catch (e) {
      setErr(e instanceof ApiError ? (mn && e.messageMn ? e.messageMn : e.message) : String(e));
    } finally { setBusy(false); }
  }

  if (!s) return null;
  const ai = s.feedback?.ai;
  const rubric = s.feedback?.rubric;
  const ielts = (s.task_type ?? "").startsWith("ielts") || (s.part ?? "").startsWith("part") || kind === "speaking";
  return (
    <div className="space-y-4 text-sm">
      {s.feedback_status === "pending" && (
        <div className="flex items-center gap-3 rounded-xl bg-navy-50 px-4 py-3 text-navy-800">
          <span className="h-4 w-4 animate-spin rounded-full border-2 border-navy-300 border-t-navy-700" aria-hidden />
          {mn ? "AI таны хариултыг шалгаж байна. Ихэвчлэн 1 минут хүрэхгүй хугацаа шаардана." : "AI is reviewing your answer. This usually takes under a minute."}
        </div>
      )}
      {ai ? (
        <>
          <div className="flex flex-wrap items-center gap-3">
            {ielts ? (
              <div className="rounded-2xl bg-navy-900 px-4 py-3 text-white">
                <p className="text-[11px] uppercase tracking-wide text-navy-200">{kind === "speaking" ? (mn ? "Бичвэрийн урьдчилсан үнэлгээ" : "Transcript-based estimate") : (mn ? "Ойролцоо band" : "Estimated band")}</p>
                <p className="text-2xl font-bold">{ai.estimated_band.toFixed(1)}</p>
              </div>
            ) : null}
            <div className="rounded-2xl bg-sage-50 px-4 py-3 text-sage-700">
              <p className="text-[11px] uppercase tracking-wide">{mn ? "Түвшин (ойролцоо)" : "Level (estimate)"}</p>
              <p className="text-2xl font-bold">{ai.cefr_estimate}</p>
            </div>
            <p className="w-full text-slate-700 sm:w-auto sm:min-w-0 sm:flex-1">{mn ? ai.summary_mn : ai.summary_en}</p>
          </div>
          <div className="grid gap-2 sm:grid-cols-2">
            {ai.criteria.filter(c => kind !== "speaking" || c.name !== "pronunciation").map((c) => (
              <div key={c.name} className="rounded-xl bg-white p-3 ring-1 ring-slate-100">
                <div className="flex justify-between gap-2 font-medium text-slate-800">
                  <span>{CRIT[c.name] ? (mn ? CRIT[c.name][1] : CRIT[c.name][0]) : c.name}</span>
                  {ielts && <span className="font-semibold text-navy-800">{c.band.toFixed(1)}</span>}
                </div>
                <p className="mt-1 text-slate-600">{mn ? c.comment_mn : c.comment_en}</p>
              </div>
            ))}
          </div>
          {(mn ? ai.strengths_mn : ai.strengths_en).length > 0 && (
            <div>
              <h4 className="mb-1 font-semibold text-sage-700">{mn ? "Сайн тал" : "What went well"}</h4>
              <ul className="list-disc space-y-0.5 pl-5 text-slate-700">{(mn ? ai.strengths_mn : ai.strengths_en).map((x, i) => <li key={i}>{x}</li>)}</ul>
            </div>
          )}
          {ai.corrections.length > 0 && (
            <div>
              <h4 className="mb-2 font-semibold text-navy-900">{mn ? "Засах зүйлс" : "Corrections"}</h4>
              <ul className="space-y-2">
                {ai.corrections.map((c, i) => (
                  <li key={i} className="rounded-xl bg-slate-50 p-3">
                    <p><span className={c.kind && c.kind !== "error" ? "text-slate-700" : "text-red-700 line-through decoration-red-300"}>{c.original}</span> <span className="text-slate-400">→</span> <strong className="text-sage-700">{c.corrected}</strong></p>
                    <p className="mt-1 text-slate-600">{mn ? c.explanation_mn : c.explanation_en}</p>
                    {c.kind && c.kind !== "error" && (
                      <p className="mt-1 text-xs font-semibold text-slate-500">{c.kind === "improvement" ? (mn ? "Алдаа биш, сайжруулах санал" : "Not an error: a stylistic improvement") : (mn ? "Эргэлзээтэй: багшаас асуугаарай" : "Uncertain: ask a teacher")}</p>
                    )}
                    {mn && c.why_mn && (
                      <p className="mt-2 rounded-lg bg-sky-50 px-3 py-2 text-slate-700"><span className="font-semibold text-sky-700">Яагаад ийм алдаа гардаг вэ? </span>{c.why_mn}</p>
                    )}
                    {c.practice_en && (
                      <p className="mt-2 text-slate-700"><span className="font-semibold text-navy-900">{mn ? "Дадлага: " : "Try it: "}</span>{c.practice_en}</p>
                    )}
                  </li>
                ))}
              </ul>
            </div>
          )}
          {ai.useful_phrases && ai.useful_phrases.length > 0 && (
            <div>
              <h4 className="mb-1 font-semibold text-navy-900">{mn ? "Хэрэгтэй хэллэгүүд" : "Useful phrases"}</h4>
              <div className="flex flex-wrap gap-2">{ai.useful_phrases.map((p, i) => <span key={i} className="chip bg-navy-50 text-navy-800">{p}</span>)}</div>
            </div>
          )}
          {ai.improved_version && (
            <details className="rounded-xl bg-sage-50 p-3">
              <summary className="cursor-pointer font-semibold text-sage-700">{mn ? "Сайжруулсан хувилбар" : "Improved version"}</summary>
              <p className="mt-2 text-xs text-slate-500">{mn ? "Эхлээд алдаагаа өөрөө засаж бичээд, дараа нь үзээрэй." : "Try rewriting your text yourself first, then compare."}</p>
              <p className="mt-2 whitespace-pre-line text-slate-800">{ai.improved_version}</p>
            </details>
          )}
          <div>
            <h4 className="mb-1 font-semibold text-navy-900">{mn ? "Дараагийн алхам" : "Next steps"}</h4>
            <ul className="list-disc space-y-0.5 pl-5 text-slate-700">{(mn ? ai.next_steps_mn : ai.next_steps_en).map((x, i) => <li key={i}>{x}</li>)}</ul>
          </div>
          <p className="rounded-lg bg-amber-50 px-3 py-2 text-xs text-amber-800">{kind === "speaking" ? (mn ? "Зөвхөн бичвэрт тулгуурласан урьдчилсан үнэлгээ. Дуудлага, ярианы бодит хэмнэлийг үнэлэхгүй. Албан ёсны IELTS оноо биш." : "Provisional transcript-based estimate. Pronunciation and acoustic fluency are not assessed. Not an official IELTS score.") : (mn ? ai.disclaimer_mn : ai.disclaimer_en)}</p>
        </>
      ) : rubric ? (
        <>
          {rubric.notes && rubric.notes.length > 0 && <TextNotes notes={rubric.notes} />}
          <div className="grid gap-2 sm:grid-cols-2">
            {Object.entries(rubric.criteria ?? {}).map(([k, v]) => (
              <div key={k} className="flex justify-between rounded-lg bg-white px-3 py-2 ring-1 ring-slate-100">
                <span>{CRIT[k] ? (mn ? CRIT[k][1] : CRIT[k][0]) : k}</span><span className="font-semibold">{v}%</span>
              </div>
            ))}
          </div>
          {(rubric.flags || []).filter((f) => RUBRIC_FLAGS[f]).map((f) => (
            <p key={f} className="rounded-lg bg-amber-50 px-3 py-2 text-sm text-amber-900">⚠ {mn ? RUBRIC_FLAGS[f][1] : RUBRIC_FLAGS[f][0]}</p>
          ))}
          <p className="text-xs text-slate-500">{rubric.criteria ? (mn ? "Автомат шалгуураар үнэлсэн ойролцоо дүн." : "Automatic rubric estimate.") : (mn ? "Автомат шалгалт. Дуудлагыг үнэлээгүй." : "Automatic check of the words only. Pronunciation is not assessed.")}</p>
        </>
      ) : null}
      {s.feedback_status === "failed" && (
        <div className="rounded-xl bg-red-50 px-4 py-3 text-red-800">
          {mn ? "AI үнэлгээ амжилтгүй боллоо." : "AI feedback didn't come through."}{" "}
          <button className="font-semibold underline" onClick={retry} disabled={busy}>{mn ? "Дахин оролдох" : "Try again"}</button>
        </div>
      )}
      {s.feedback_status === "unavailable" && kind === "speaking" && (
        <p className="text-xs text-slate-500">{mn ? "Ярианы AI үнэлгээ одоогоор боломжгүй (AI идэвхгүй, хариулт хэт богино эсвэл өдрийн хязгаар дууссан)." : "AI speaking feedback isn't available for this answer (AI off, answer too short, or daily limit reached)."}</p>
      )}
      {err && <p className="text-xs text-red-700">{err}</p>}
    </div>
  );
}
