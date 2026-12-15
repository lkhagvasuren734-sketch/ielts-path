"use client";

import { useCallback, useEffect, useState } from "react";
import { Spinner } from "@/components/ui";
import { api } from "@/lib/api";
import { Badge, errText, Notice, Section, useMn } from "./common";

type St = { configured: boolean; running: boolean; tests: { slug: string; title: string; error: string | null; parts: { part: number; chars: number; state: string; kb: number }[] }[] };

export default function IeltsAudio() {
  const { mn, t } = useMn();
  const [st, setSt] = useState<St | null>(null);
  const [msg, setMsg] = useState<{ kind: "ok" | "error"; text: string } | null>(null);
  const load = useCallback(() => { api.get<St>("/admin/ielts-audio").then(setSt); }, []);
  useEffect(() => { load(); const id = setInterval(load, 15000); return () => clearInterval(id); }, [load]);
  async function run(slug: string | null, force: boolean) {
    try { await api.post("/admin/ielts-audio/generate", { slug, force }); setMsg({ kind: "ok", text: t("Үүсгэж эхэллээ. Хэдэн минут болно.", "Started. This takes a few minutes.") }); load(); }
    catch (e) { setMsg({ kind: "error", text: errText(e, mn) }); }
  }
  if (!st) return <Spinner />;
  return (
    <Section title={t("IELTS Listening аудио (Google TTS)", "IELTS Listening audio (Google TTS)")}
      action={<button className="btn-primary" disabled={!st.configured || st.running} onClick={() => run(null, false)}>{st.running ? t("Үүсгэж байна…", "Generating…") : t("Дутууг үүсгэх", "Generate missing")}</button>}>
      {!st.configured && <Notice kind="error">{t("GOOGLE_TTS_API_KEY Render-д тохируулаагүй байна.", "GOOGLE_TTS_API_KEY is not set in Render.")}</Notice>}
      {msg && <div className="my-3"><Notice kind={msg.kind}>{msg.text}</Notice></div>}
      <ul className="mt-3 space-y-2 text-sm">
        {st.tests.map((x) => (
          <li key={x.slug} className="flex flex-wrap items-center gap-2 rounded-lg border border-slate-200 p-2">
            <span className="font-medium">{x.title}</span>
            {x.parts.map((p) => <Badge key={p.part} tone={p.state === "ready" ? "green" : p.state === "stale" ? "amber" : "slate"}>{`${p.part + 1}: ${p.state}${p.kb ? ` ${p.kb}KB` : ""}`}</Badge>)}
            {x.error && <span className="text-red-600">{x.error}</span>}
            <button className="ml-auto text-xs underline" disabled={!st.configured || st.running} onClick={() => run(x.slug, true)}>{t("Дахин үүсгэх", "Regenerate")}</button>
          </li>
        ))}
      </ul>
    </Section>
  );
}
