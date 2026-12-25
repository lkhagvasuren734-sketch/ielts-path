"use client";

import { useCallback, useEffect, useState } from "react";
import { api } from "@/lib/api";
import { Badge, errText, fmtDate, Notice, useMn } from "./common";

type Mode = "check" | "apply";
type Status = { running: Mode | null; last: { mode: Mode; ok: boolean; finished_at: string; skipped: number; report: string[] } | null };

/** The V5 lesson texts: a check that changes nothing, then the real update. */
export default function ContentUpdate() {
  const { mn, t } = useMn();
  const [s, setS] = useState<Status | null>(null);
  const [err, setErr] = useState<string | null>(null);
  // A started run ends when a newer result arrives: another server process may answer a poll without knowing about it.
  const [started, setStarted] = useState<{ mode: Mode; before?: string } | null>(null);
  const running = s?.running ?? (started && s?.last?.finished_at === started.before ? started.mode : null);
  const load = useCallback(() => api.get<Status>("/admin/content/update").then(setS).catch((e) => setErr(errText(e, mn))), [mn]);
  useEffect(() => { load(); }, [load]);
  useEffect(() => {
    if (!running) return;
    const id = setInterval(load, 4000);
    return () => clearInterval(id);
  }, [running, load]);

  async function start(apply: boolean) {
    if (apply && !window.confirm(t("Сайтын хичээлийн текст V5 болж солигдоно. Үргэлжлүүлэх үү?", "The lesson texts on the site will change to V5. Continue?"))) return;
    setErr(null);
    try {
      const now = await api.post<Status>("/admin/content/update", { apply });
      setStarted({ mode: apply ? "apply" : "check", before: s?.last?.finished_at });
      setS(now);
    } catch (e) { setErr(errText(e, mn)); }
  }

  if (!s) return err ? <Notice kind="error">{err}</Notice> : null;
  const { last } = s;
  const done = last?.mode === "apply" && last.ok;
  return (
    <div className="rounded-lg border border-slate-200 p-3 text-sm">
      <div className="flex flex-wrap items-center gap-2">
        <span className="font-medium">{t("V5 хичээлийн шинэчлэл", "V5 lesson update")}</span>
        {done && <Badge tone="green">{t("шинэчлэгдсэн", "updated")}</Badge>}
        <button className="btn-ghost ml-auto" disabled={!!running} onClick={() => start(false)}>{t("Шалгах", "Check")}</button>
        <button className="btn-primary" disabled={!!running || last?.mode !== "check" || !last.ok} onClick={() => start(true)}>{t("Шинэчлэх", "Update")}</button>
      </div>
      <p className="mt-1 text-xs text-slate-600">{t("«Шалгах» нь юу ч өөрчлөхгүй. «Шинэчлэх» нь шалгалт амжилттай болсны дараа нээгдэнэ. Дуу бичлэг өөрчлөгдөхгүй.",
        "\"Check\" changes nothing. \"Update\" opens after a successful check. Recordings do not change.")}</p>
      <div className="mt-2 space-y-2">
        {err && <Notice kind="error">{err}</Notice>}
        {running && <Notice kind="ok">{running === "check" ? t("Шалгаж байна…", "Checking…") : t("Шинэчилж байна…", "Updating…")}</Notice>}
        {last && !running && (
          <>
            <Notice kind={last.ok ? "ok" : "error"}>
              {!last.ok ? t("Зогссон, юу ч өөрчлөгдөөгүй.", "Stopped. Nothing was changed.")
                : last.mode === "check" ? t("Шалгалт дууслаа, юу ч өөрчлөгдөөгүй.", "The check is finished. Nothing was changed.")
                : t("Хичээлүүд шинэчлэгдлээ.", "The lessons are updated.")}{" "}
              {t(`Алгассан текст: ${last.skipped}.`, `Texts skipped: ${last.skipped}.`)} {fmtDate(last.finished_at, mn, true)}
            </Notice>
            <details><summary className="cursor-pointer text-xs">{t("Дэлгэрэнгүй", "Details")}</summary>
              <pre className="mt-1 max-h-72 overflow-auto whitespace-pre-wrap text-xs text-slate-700">{last.report.join("\n")}</pre></details>
          </>
        )}
      </div>
    </div>
  );
}
