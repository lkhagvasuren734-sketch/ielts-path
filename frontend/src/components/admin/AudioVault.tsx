"use client";

import { useCallback, useEffect, useState } from "react";
import { api, ApiError } from "@/lib/api";
import { Badge, errText, Notice, useMn } from "./common";

type Vault = { locked: boolean; database_bytes: number; groups: { group: string; count: number; bytes: number }[] };

const mb = (n: number) => `${(n / 1024 / 1024).toFixed(n < 10 * 1024 * 1024 ? 1 : 0)} MB`;

/** A finished zip ends with an "end of central directory" record. A download that was cut off has none. */
async function isComplete(zip: Blob) {
  const end = new DataView(await zip.slice(-22).arrayBuffer());
  return end.byteLength === 22 && end.getUint32(0, true) === 0x06054b50;
}

async function fetchZip(group: string): Promise<Blob> {
  const r = await fetch(`/api/backend/admin/audio-vault/backup/${group}`, { cache: "no-store" });
  if (!r.ok) {
    const e = (await r.json().catch(() => ({})))?.error ?? {};
    throw new ApiError(r.status, e.code ?? "error", e.message ?? `Request failed (${r.status})`, e.message_mn);
  }
  const zip = await r.blob();
  if (!(await isComplete(zip))) throw new ApiError(502, "incomplete", "The download was cut off. Try again.", "Таталт тасарсан байна. Дахин оролдоно уу.");
  return zip;
}

export default function AudioVault({ onChange }: { onChange: (locked: boolean) => void }) {
  const { mn, t } = useMn();
  const [v, setV] = useState<Vault | null>(null);
  const [busy, setBusy] = useState<string | null>(null);
  const [saved, setSaved] = useState<string[]>([]);
  const [msg, setMsg] = useState<{ kind: "ok" | "error"; text: string } | null>(null);
  const show = useCallback((x: Vault) => { setV(x); onChange(x.locked); }, [onChange]);
  useEffect(() => { api.get<Vault>("/admin/audio-vault").then(show).catch((e) => setMsg({ kind: "error", text: errText(e, mn) })); }, [show, mn]);

  const NAMES: Record<string, string> = {
    "ielts-tests": t("IELTS тест", "IELTS tests"), "lessons-other": t("IELTS дасгал, түвшин тогтоох", "IELTS practice and placement"),
    "practical-english": t("Хэрэглээний англи", "Practical English"), "level-test": t("Түвшин тогтоох шалгалт", "Level test"),
  };
  const label = (g: string) => NAMES[g] ?? `${g.replace("lessons-", "").toUpperCase()} ${t("хичээл", "lessons")}`;

  async function download(groups: string[]) {
    setMsg(null);
    try {
      for (const g of groups) {
        setBusy(g);
        const url = URL.createObjectURL(await fetchZip(g));
        const a = document.createElement("a");
        a.href = url;
        a.download = `ielts-path-audio-${g}-${new Date().toISOString().slice(0, 10)}.zip`;
        a.click();
        setTimeout(() => URL.revokeObjectURL(url), 60_000);
        setSaved((s) => [...s.filter((x) => x !== g), g]);
      }
      setMsg({ kind: "ok", text: t("Таталт дууслаа. Файлуудыг хоёр өөр газар хадгална уу.", "Download finished. Keep the files in two different places.") });
    } catch (e) { setMsg({ kind: "error", text: errText(e, mn) }); }
    finally { setBusy(null); }
  }

  async function setLock(locked: boolean) {
    if (!locked && !window.confirm(t("Түгжээг тайлбал бичлэгийг дарж бичих, устгах боломжтой болно. Үргэлжлүүлэх үү?", "Unlocking lets recordings be replaced or deleted. Continue?"))) return;
    try { show(await api.put<Vault>("/admin/audio-vault/lock", { locked })); setMsg(null); }
    catch (e) { setMsg({ kind: "error", text: errText(e, mn) }); }
  }

  if (!v) return msg ? <Notice kind={msg.kind}>{msg.text}</Notice> : null;
  const total = v.groups.reduce((a, g) => ({ count: a.count + g.count, bytes: a.bytes + g.bytes }), { count: 0, bytes: 0 });
  return (
    <div className="mb-3 rounded-lg border border-slate-200 p-3 text-sm">
      <div className="flex flex-wrap items-center gap-2">
        <span className="font-medium">{t("Бичлэгийн хамгаалалт ба нөөц", "Recording protection and backup")}</span>
        <Badge tone={v.locked ? "green" : "amber"}>{v.locked ? t("түгжээтэй", "locked") : t("түгжээгүй", "unlocked")}</Badge>
        <button className="btn-ghost ml-auto" onClick={() => setLock(!v.locked)}>{v.locked ? t("Түгжээг тайлах", "Unlock") : t("Түгжих", "Lock")}</button>
        <button className="btn-primary" disabled={busy !== null || total.count === 0} onClick={() => download(v.groups.map((g) => g.group))}>
          {busy ? `${t("Татаж байна", "Downloading")}: ${label(busy)}…` : t("Бүх нөөцийг татах", "Download full backup")}
        </button>
      </div>
      <p className="mt-1 text-xs text-slate-600">
        {t("Түгжээтэй үед ямар ч бичлэгийг дарж бичих, устгах, шинээр үүсгэх боломжгүй. ", "While locked, no recording can be replaced, deleted or generated. ")}
        {`${total.count} ${t("бичлэг", "recordings")}, ${mb(total.bytes)}. ${t("Өгөгдлийн сан", "Database size")}: ${mb(v.database_bytes)}.`}
      </p>
      <div className="mt-2 flex flex-wrap gap-x-4 gap-y-1 text-xs">
        {v.groups.map((g) => (
          <button key={g.group} className="underline disabled:opacity-50" disabled={busy !== null} onClick={() => download([g.group])}>
            {`${saved.includes(g.group) ? "✓ " : ""}${label(g.group)}: ${g.count}, ${mb(g.bytes)}`}
          </button>
        ))}
      </div>
      {msg && <div className="mt-2"><Notice kind={msg.kind}>{msg.text}</Notice></div>}
    </div>
  );
}
