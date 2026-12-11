"use client";

import { useCallback, useEffect, useState } from "react";
import { Spinner } from "@/components/ui";
import { api } from "@/lib/api";
import { Badge, errText, fmtDate, Notice, Section, useMn } from "./common";

type Item = { id: string; category: string; message: string; reply: string | null; replied_at: string | null; created_at: string; user_name: string; user_email: string };

export default function Feedback() {
  const { mn, t } = useMn();
  const [data, setData] = useState<{ open_count: number; items: Item[] } | null>(null);
  const [filter, setFilter] = useState<"open" | "answered" | "all">("open");
  const [drafts, setDrafts] = useState<Record<string, string>>({});
  const [msg, setMsg] = useState<{ kind: "ok" | "error"; text: string } | null>(null);
  const load = useCallback(() => { api.get<{ open_count: number; items: Item[] }>(`/admin/feedback?status=${filter}`).then(setData); }, [filter]);
  useEffect(load, [load]);
  async function reply(id: string) {
    try { await api.post(`/admin/feedback/${id}/reply`, { reply: drafts[id] }); setDrafts({ ...drafts, [id]: "" }); setMsg({ kind: "ok", text: t("Хариу илгээлээ", "Reply sent") }); load(); }
    catch (e) { setMsg({ kind: "error", text: errText(e, mn) }); }
  }
  if (!data) return <Spinner />;
  return (
    <Section title={t(`Санал хүсэлт (${data.open_count} хариугүй)`, `Feedback (${data.open_count} unanswered)`)}
      action={<div className="flex gap-1">{(["open", "answered", "all"] as const).map((k) => (
        <button key={k} onClick={() => setFilter(k)} className={`rounded-lg px-3 py-1 text-sm ${filter === k ? "bg-navy-900 text-white" : "bg-slate-100"}`}>
          {({ open: t("Хариугүй", "Open"), answered: t("Хариулсан", "Answered"), all: t("Бүгд", "All") })[k]}</button>))}</div>}>
      {msg && <div className="mb-3"><Notice kind={msg.kind}>{msg.text}</Notice></div>}
      {data.items.length === 0 && <p className="text-sm text-slate-500">{t("Санал хүсэлт алга.", "No messages.")}</p>}
      <div className="space-y-4">
        {data.items.map((f) => (
          <article key={f.id} className="rounded-xl border border-slate-200 p-4">
            <div className="flex flex-wrap items-center gap-2 text-xs text-slate-500">
              <b className="text-sm text-navy-900">{f.user_name || f.user_email}</b><span>{f.user_email}</span><span>{fmtDate(f.created_at, mn, true)}</span>
              <Badge tone="slate">{f.category}</Badge>{f.replied_at ? <Badge tone="green">{t("Хариулсан", "Answered")}</Badge> : <Badge tone="amber">{t("Хариугүй", "Open")}</Badge>}
            </div>
            <p className="mt-2 whitespace-pre-wrap text-sm">{f.message}</p>
            {f.reply && <p className="mt-2 rounded-lg bg-sage-50 p-2 text-sm text-sage-800"><b>{t("Таны хариу:", "Your reply:")}</b> {f.reply}</p>}
            <div className="mt-3 flex gap-2">
              <textarea aria-label={t("Хариу", "Reply")} className="input min-h-16 flex-1" maxLength={2000} value={drafts[f.id] ?? ""} placeholder={f.reply ? t("Хариуг шинэчлэх…", "Update the reply…") : t("Хариу бичих…", "Write a reply…")}
                onChange={(e) => setDrafts({ ...drafts, [f.id]: e.target.value })} />
              <button className="btn-primary self-start" disabled={!(drafts[f.id] ?? "").trim()} onClick={() => reply(f.id)}>{t("Илгээх", "Send")}</button>
            </div>
          </article>
        ))}
      </div>
    </Section>
  );
}
