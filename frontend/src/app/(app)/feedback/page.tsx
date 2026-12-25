"use client";

import { useCallback, useEffect, useState } from "react";
import { ErrorNote, LoadError, PageHeader, Spinner } from "@/components/ui";
import { api, ApiError } from "@/lib/api";
import { formatDate } from "@/lib/dates";
import { useI18n } from "@/lib/i18n";

type Item = { id: string; category: string; message: string; reply: string | null; replied_at: string | null; created_at: string };
const CATS = [["suggestion", "Санал", "Suggestion"], ["problem", "Асуудал", "Problem"], ["question", "Асуулт", "Question"], ["other", "Бусад", "Other"]] as const;

export default function FeedbackPage() {
  const { lang } = useI18n();
  const mn = lang === "mn";
  const [items, setItems] = useState<Item[] | null>(null);
  const [category, setCategory] = useState("suggestion");
  const [message, setMessage] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [sent, setSent] = useState(false);
  const [busy, setBusy] = useState(false);
  const [failed, setFailed] = useState(false);
  const load = useCallback(() => { setFailed(false); api.get<Item[]>("/feedback").then(setItems).catch(() => setFailed(true)); }, []);
  useEffect(load, [load]);
  async function send(e: React.FormEvent) {
    e.preventDefault();
    setBusy(true); setError(null); setSent(false);
    try { await api.post("/feedback", { category, message }); setMessage(""); setSent(true); load(); }
    catch (err) { setError(err instanceof ApiError ? (mn && err.messageMn) || err.message : "Error"); }
    setBusy(false);
  }
  if (!items && failed) return <LoadError onRetry={load} />;
  if (!items) return <Spinner />;
  return (
    <div className="mx-auto max-w-2xl space-y-6">
      <PageHeader title={mn ? "Санал хүсэлт" : "Feedback"} subtitle={mn ? "Таны санал зөвхөн сайтын эзэнд харагдана. Хариуг энд болон мэдэгдлээр авна." : "Only the site owner sees your message. Replies appear here and in your notifications."} />
      <form onSubmit={send} className="card space-y-4 p-5">
        {error && <ErrorNote message={error} />}
        <div className="flex flex-wrap gap-2">
          {CATS.map(([k, m, e]) => (
            <button key={k} type="button" onClick={() => setCategory(k)} aria-pressed={category === k}
              className={`rounded-full border px-3 py-1 text-sm ${category === k ? "border-navy-800 bg-navy-800 text-white" : "border-slate-200"}`}>{mn ? m : e}</button>
          ))}
        </div>
        <div>
          <label className="label" htmlFor="fb">{mn ? "Таны санал, хүсэлт" : "Your message"}</label>
          <textarea id="fb" className="input min-h-32" maxLength={2000} value={message} onChange={(e) => setMessage(e.target.value)} required minLength={3} />
        </div>
        <div className="flex items-center gap-3">
          <button className="btn-accent" disabled={busy || message.trim().length < 3}>{busy ? "…" : mn ? "Илгээх" : "Send"}</button>
          {sent && <span role="status" className="text-sm text-sage-700">{mn ? "Илгээлээ. Баярлалаа!" : "Sent. Thank you!"}</span>}
        </div>
      </form>
      <section className="space-y-3">
        <h2 className="font-semibold text-navy-900">{mn ? "Миний илгээсэн" : "My messages"}</h2>
        {items.length === 0 && <p className="text-sm text-slate-500">{mn ? "Одоогоор илгээгээгүй байна." : "Nothing sent yet."}</p>}
        {items.map((f) => (
          <article key={f.id} className="card p-4">
            <p className="text-xs text-slate-500">{formatDate(f.created_at, lang, { time: true })} · {CATS.find((c) => c[0] === f.category)?.[mn ? 1 : 2]}</p>
            <p className="mt-1 whitespace-pre-wrap text-sm text-slate-800">{f.message}</p>
            {f.reply ? (
              <div className="mt-3 rounded-xl bg-sage-50 p-3 text-sm text-sage-800"><b>{mn ? "Хариу:" : "Reply:"}</b> <span className="whitespace-pre-wrap">{f.reply}</span></div>
            ) : <p className="mt-2 text-xs text-amber-700">{mn ? "Хариу хүлээгдэж байна" : "Waiting for a reply"}</p>}
          </article>
        ))}
      </section>
    </div>
  );
}
