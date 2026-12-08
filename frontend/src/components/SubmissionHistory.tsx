"use client";

import { useEffect, useState } from "react";
import { api } from "@/lib/api";
import { useI18n } from "@/lib/i18n";

type Sub = { id: string; prompt: string; text?: string; transcript?: string | null; word_count?: number; duration_seconds?: number | null;
  score: string | null; estimated_band: string | null; feedback_status: string; created_at: string;
  feedback: { provider: string; feedback: Record<string, unknown> | null } | null };

const CRIT: Record<string, [string, string]> = {
  task: ["Task completion", "Даалгаврын гүйцэтгэл"], grammar: ["Sentence control", "Өгүүлбэрийн бүтэц"],
  vocabulary: ["Vocabulary range", "Үгсийн баялаг"], cohesion: ["Linking & cohesion", "Уялдаа холбоо"],
};

export function SubmissionHistory({ kind }: { kind: "writing" | "speaking" }) {
  const { lang } = useI18n();
  const mn = lang === "mn";
  const [items, setItems] = useState<Sub[] | null>(null);
  const [open, setOpen] = useState<string | null>(null);
  useEffect(() => {
    api.get<Sub[]>(kind === "writing" ? "/writing/submissions" : "/speaking/attempts").then(setItems).catch(() => setItems([]));
  }, [kind]);
  if (!items) return null;
  return (
    <section className="mt-10">
      <h2 className="mb-3 text-lg font-semibold text-navy-900">{mn ? "Миний илгээсэн хариултууд" : "My submissions"}</h2>
      {!items.length && <p className="text-sm text-slate-500">{mn ? "Одоогоор хариулт илгээгээгүй байна." : "Nothing submitted yet."}</p>}
      <ul className="space-y-3">
        {items.map((s) => {
          const fb = s.feedback?.feedback as { criteria?: Record<string, number>; linkers_used?: string[] } | null | undefined;
          return (
            <li key={s.id} className="card p-4">
              <button className="flex w-full items-start justify-between gap-3 text-left" onClick={() => setOpen(open === s.id ? null : s.id)}>
                <span className="min-w-0">
                  <span className="block text-xs text-slate-500">{new Date(s.created_at).toLocaleString(mn ? "mn-MN" : "en-GB", { dateStyle: "medium", timeStyle: "short" })}</span>
                  <span className="line-clamp-1 block font-medium text-slate-800">{s.prompt}</span>
                </span>
                <span className="shrink-0 text-right">
                  {s.score !== null ? <span className="chip bg-sage-100 text-sage-700">{Math.round(Number(s.score))}%</span>
                    : <span className="chip bg-slate-100 text-slate-600">{mn ? "Үнэлгээ хүлээгдэж буй" : "Feedback pending"}</span>}
                </span>
              </button>
              {open === s.id && (
                <div className="mt-3 space-y-3 border-t border-slate-100 pt-3 text-sm">
                  <p className="whitespace-pre-line rounded-xl bg-slate-50 p-3 text-slate-800">{s.text ?? s.transcript ?? "—"}</p>
                  {fb?.criteria && (
                    <div className="grid gap-2 sm:grid-cols-2">
                      {Object.entries(fb.criteria).map(([k, v]) => (
                        <div key={k} className="flex justify-between rounded-lg bg-white px-3 py-2 ring-1 ring-slate-100">
                          <span>{CRIT[k] ? (mn ? CRIT[k][1] : CRIT[k][0]) : k}</span><span className="font-semibold">{v}%</span>
                        </div>
                      ))}
                    </div>
                  )}
                  {s.feedback?.provider === "rubric" && (
                    <p className="text-xs text-slate-500">{mn ? "Автомат шалгуураар үнэлсэн. AI-ийн дэлгэрэнгүй санал AI идэвхжсэний дараа гарна." : "Scored by the automatic rubric. Detailed AI feedback appears once AI is enabled."}</p>
                  )}
                  {kind === "speaking" && !s.feedback && (
                    <p className="text-xs text-slate-500">{mn ? "Ярианы AI үнэлгээ AI идэвхжсэний дараа гарна." : "AI speaking feedback appears once AI is enabled."}</p>
                  )}
                </div>
              )}
            </li>
          );
        })}
      </ul>
    </section>
  );
}
