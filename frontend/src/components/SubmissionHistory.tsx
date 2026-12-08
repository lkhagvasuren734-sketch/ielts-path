"use client";

import { useEffect, useState } from "react";
import { api } from "@/lib/api";
import { useI18n } from "@/lib/i18n";
import { FeedbackPanel, type Submission } from "./FeedbackPanel";

export function SubmissionHistory({ kind }: { kind: "writing" | "speaking" }) {
  const { lang } = useI18n();
  const mn = lang === "mn";
  const [items, setItems] = useState<Submission[] | null>(null);
  const [open, setOpen] = useState<string | null>(null);
  useEffect(() => {
    api.get<Submission[]>(kind === "writing" ? "/writing/submissions" : "/speaking/attempts").then(setItems).catch(() => setItems([]));
  }, [kind]);
  if (!items) return null;
  return (
    <section className="mt-10">
      <h2 className="mb-3 text-lg font-semibold text-navy-900">{mn ? "Миний илгээсэн хариултууд" : "My submissions"}</h2>
      {!items.length && <p className="text-sm text-slate-500">{mn ? "Одоогоор хариулт илгээгээгүй байна." : "Nothing submitted yet."}</p>}
      <ul className="space-y-3">
        {items.map((s) => (
          <li key={s.id} className="card p-4">
            <button className="flex w-full items-start justify-between gap-3 text-left" onClick={() => setOpen(open === s.id ? null : s.id)}>
              <span className="min-w-0">
                <span className="block text-xs text-slate-500">{new Date(s.created_at).toLocaleString(mn ? "mn-MN" : "en-GB", { dateStyle: "medium", timeStyle: "short" })}</span>
                <span className="line-clamp-1 block font-medium text-slate-800">{s.prompt}</span>
              </span>
              <span className="shrink-0 text-right">
                {s.feedback?.ai && s.estimated_band !== null ? (
                  <span className="chip bg-navy-100 text-navy-800">{mn ? "Band ≈ " : "Band ≈ "}{Number(s.estimated_band).toFixed(1)}</span>
                ) : s.feedback_status === "pending" ? (
                  <span className="chip bg-slate-100 text-slate-600">{mn ? "Шалгаж байна" : "Reviewing"}</span>
                ) : s.score !== null ? (
                  <span className="chip bg-sage-100 text-sage-700">{Math.round(Number(s.score))}%</span>
                ) : (
                  <span className="chip bg-slate-100 text-slate-600">{mn ? "Үнэлгээгүй" : "Not scored"}</span>
                )}
              </span>
            </button>
            {open === s.id && (
              <div className="mt-3 space-y-3 border-t border-slate-100 pt-3 text-sm">
                <p className="whitespace-pre-line rounded-xl bg-slate-50 p-3 text-slate-800">{s.text ?? s.transcript ?? "—"}</p>
                <FeedbackPanel kind={kind} id={s.id} initial={s} />
              </div>
            )}
          </li>
        ))}
      </ul>
    </section>
  );
}
