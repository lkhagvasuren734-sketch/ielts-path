"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { api, ApiError } from "@/lib/api";
import { useI18n, type DictKey } from "@/lib/i18n";
import { ProgressBar, SKILL_STYLE } from "./ui";

type Item = { key: string; type: "lesson" | "practice"; skill: string; lesson_id: string | null; minutes: number; title: string;
  title_mn: string; reason_en: string; reason_mn: string; link: string; auto: boolean; completed: boolean };
type Plan = { id: string; date: string; total_minutes: number; items: Item[]; focus_skills: string[]; completed_minutes: number;
  completed_items: number; item_count: number; completed: boolean };

const CHOICES = [15, 30, 45, 60, 90, 120];

export function DailyPlan() {
  const { t, lang } = useI18n();
  const mn = lang === "mn";
  const [plan, setPlan] = useState<Plan | null>(null);
  const [hidden, setHidden] = useState(false);
  const [editing, setEditing] = useState(false);
  const [minutes, setMinutes] = useState(60);
  const [saveDefault, setSaveDefault] = useState(true);
  const [busy, setBusy] = useState(false);

  useEffect(() => {
    api.get<Plan>("/plan/today").then((p) => { setPlan(p); setMinutes(p.total_minutes); })
      .catch((e) => { if (e instanceof ApiError && e.status === 402) setHidden(true); });
  }, []);
  if (hidden || !plan) return null;

  async function toggle(i: Item) {
    if (i.auto) return;
    setPlan(await api.post<Plan>(`/plan/today/items/${i.key}`, { completed: !i.completed }));
  }
  async function rebuild() {
    setBusy(true);
    try {
      setPlan(await api.put<Plan>("/plan/today", { minutes, save_as_default: saveDefault }));
      setEditing(false);
    } finally { setBusy(false); }
  }

  return (
    <section className="card p-5">
      <div className="flex flex-wrap items-start justify-between gap-3">
        <div>
          <h3 className="font-semibold text-navy-900">{mn ? "Өнөөдрийн суралцах төлөвлөгөө" : "Today's study plan"}</h3>
          <p className="text-sm text-slate-500">
            {plan.completed_minutes} / {plan.total_minutes} {t("common.minutes")} · {plan.completed_items}/{plan.item_count} {mn ? "даалгавар" : "tasks"}
            {plan.focus_skills.length > 0 && <> · {mn ? "Онцлох" : "Focus"}: {plan.focus_skills.map((s) => t(`nav.${s}` as DictKey)).join(", ")}</>}
          </p>
        </div>
        <button className="btn-ghost text-sm" onClick={() => setEditing(!editing)}>{mn ? "Хугацаа өөрчлөх" : "Change time"}</button>
      </div>
      {editing && (
        <div className="mt-3 rounded-xl bg-slate-50 p-3">
          <div className="flex flex-wrap gap-2">
            {CHOICES.map((m) => (
              <button key={m} onClick={() => setMinutes(m)}
                className={`chip px-3 py-1.5 ${minutes === m ? "bg-navy-800 text-white" : "bg-white text-slate-700 ring-1 ring-slate-200"}`}>{m} {t("common.minutes")}</button>
            ))}
          </div>
          <label className="mt-3 flex items-center gap-2 text-sm text-slate-700">
            <input type="checkbox" checked={saveDefault} onChange={(e) => setSaveDefault(e.target.checked)} />
            {mn ? "Өдөр бүрийн зорилгоо болгох" : "Make this my daily goal"}
          </label>
          <button className="btn-primary mt-3" onClick={rebuild} disabled={busy}>{busy ? t("common.loading") : (mn ? "Төлөвлөгөө шинэчлэх" : "Update plan")}</button>
        </div>
      )}
      <div className="mt-3"><ProgressBar value={(plan.completed_minutes / Math.max(1, plan.total_minutes)) * 100} /></div>
      {plan.completed && (
        <p className="mt-3 rounded-xl bg-sage-50 px-4 py-2 text-sm font-medium text-sage-700">{mn ? "🎉 Өнөөдрийн төлөвлөгөөгөө биелүүллээ!" : "🎉 You finished today's plan!"}</p>
      )}
      <ol className="mt-4 space-y-2">
        {plan.items.map((i) => (
          <li key={i.key} className={`flex items-center gap-3 rounded-xl p-3 ring-1 ${i.completed ? "bg-sage-50 ring-sage-100" : "bg-white ring-slate-100"}`}>
            <button onClick={() => toggle(i)} disabled={i.auto} aria-label={i.completed ? "done" : "mark done"}
              title={i.auto ? (mn ? "Ахицаас автоматаар тэмдэглэгдэнэ" : "Ticks off automatically from your progress") : undefined}
              className={`flex h-6 w-6 shrink-0 items-center justify-center rounded-full border-2 text-xs ${i.completed ? "border-sage-500 bg-sage-500 text-white" : "border-slate-300"} ${i.auto ? "cursor-default" : ""}`}>
              {i.completed ? "✓" : ""}
            </button>
            <Link href={i.link} className="min-w-0 flex-1">
              <span className={`block truncate font-medium ${i.completed ? "text-slate-500 line-through" : "text-slate-900"}`}>{mn ? i.title_mn : i.title}</span>
              <span className="block truncate text-xs text-slate-500">{mn ? i.reason_mn : i.reason_en}</span>
            </Link>
            <span className={`hidden text-xs font-medium sm:inline ${SKILL_STYLE[i.skill]?.color ?? ""}`}>{t(`nav.${i.skill}` as DictKey)}</span>
            <span className="shrink-0 text-sm font-semibold text-slate-700">{i.minutes}′</span>
          </li>
        ))}
      </ol>
    </section>
  );
}
