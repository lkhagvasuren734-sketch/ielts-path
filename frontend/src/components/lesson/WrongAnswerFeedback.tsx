"use client";

import { useState } from "react";
import { api, ApiError } from "@/lib/api";
import { useI18n } from "@/lib/i18n";
import type { AnswerFeedback } from "@/lib/types";

/** What went wrong, why, an example from the unit, and one new question to try (checked on the server, nothing is saved). */
export function WrongAnswerFeedback({ f }: { f: AnswerFeedback }) {
  const { lang, pick } = useI18n();
  const mn = lang === "mn";
  const [val, setVal] = useState("");
  const [res, setRes] = useState<{ is_correct: boolean; correct_answer: string | null; explanation_en?: string | null; explanation_mn?: string | null } | null>(null);
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState<string | null>(null);
  const p = f.practice;
  const check = async (body: { key?: string; text?: string }) => {
    if (!p) return;
    setBusy(true); setErr(null);
    try { setRes(await api.post(`/questions/${p.question_id}/check`, body)); }
    catch (e) { setErr(e instanceof ApiError ? e.message : "Error"); }
    finally { setBusy(false); }
  };
  return (
    <div className="mt-2 space-y-2 text-slate-700">
      <p>{pick(f.mistake_en, f.mistake_mn)}</p>
      {f.diagnosis && <p className="font-medium text-navy-900">{pick(f.diagnosis.en, f.diagnosis.mn)}</p>}
      {(f.explanation_en || f.explanation_mn) && (
        <p><span className="font-semibold text-navy-900">{mn ? "Тайлбар" : "Why"}{f.rule_heading ? ` · ${f.rule_heading}` : ""}: </span>{pick(f.explanation_en, f.explanation_mn)}</p>
      )}
      {f.example && (
        <p><span className="font-semibold text-navy-900">{mn ? "Жишээ" : "Example"}: </span>{f.example.en}
          {mn && f.example.mn && <span className="block text-slate-500" lang="mn">{f.example.mn}</span>}</p>
      )}
      {p && (
        <div className="rounded-lg bg-white/70 p-3">
          <p className="font-semibold text-navy-900">{mn ? "Бататгах дасгал" : "Quick practice"}: <span className="font-normal text-slate-800">{p.prompt}</span></p>
          {!res && (p.options ? (
            <div className="mt-2 flex flex-wrap gap-2">
              {p.options.map((o) => (
                <button key={o.key} type="button" disabled={busy} onClick={() => check({ key: o.key, text: o.text })}
                  className="rounded-lg border border-slate-300 bg-white px-3 py-1 text-sm hover:bg-slate-50">{o.text}</button>
              ))}
            </div>
          ) : (
            <form className="mt-2 flex gap-2" onSubmit={(e) => { e.preventDefault(); if (val.trim()) void check({ text: val }); }}>
              <input className="input flex-1" value={val} onChange={(e) => setVal(e.target.value)} aria-label={mn ? "Таны хариулт" : "Your answer"} />
              <button className="btn-primary" disabled={busy || !val.trim()}>{mn ? "Шалгах" : "Check"}</button>
            </form>
          ))}
          {res && (
            <div role="status" className="mt-2"><p className={`font-semibold ${res.is_correct ? "text-sage-700" : "text-red-700"}`}>
              {res.is_correct ? (mn ? "✓ Зөв!" : "✓ Correct!") : `${mn ? "✗ Зөв хариулт" : "✗ The answer is"}: ${res.correct_answer ?? ""}`}
            </p>{(res.explanation_en || res.explanation_mn) && <p className="mt-1 text-sm text-slate-700">{pick(res.explanation_en ?? "", res.explanation_mn ?? "")}</p>}</div>
          )}
          {err && <p className="mt-1 text-xs text-red-700">{err}</p>}
        </div>
      )}
    </div>
  );
}
