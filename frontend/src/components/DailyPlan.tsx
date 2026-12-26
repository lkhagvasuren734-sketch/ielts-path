"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { api, ApiError } from "@/lib/api";
import { useI18n, type DictKey } from "@/lib/i18n";
import { ProgressBar } from "./ui";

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
    <section className="panel">
      <div className="flex flex-wrap items-start justify-between gap-3">
        <div>
          <h2 className="text-2xl font-bold text-navy-900">{mn ? "Өнөөдрийн зам" : "Today's road"}</h2>
          <p className="mt-1 text-ink-soft">
            {plan.completed_minutes} / {plan.total_minutes} {t("common.minutes")}
            {plan.focus_skills.length > 0 && <>. {mn ? "Онцлох" : "Focus"}: {plan.focus_skills.map((s) => t(`nav.${s}` as DictKey)).join(", ")}</>}
          </p>
        </div>
        <button type="button" className="btn-ghost -ml-5 text-sm sm:ml-0" aria-expanded={editing} onClick={() => setEditing(!editing)}>{mn ? "Хугацаа өөрчлөх" : "Change time"}</button>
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
        <p className="mt-4 rounded-2xl bg-ice-200 px-5 py-3 font-semibold text-navy-900">{mn ? "Өнөөдрийн төлөвлөгөөгөө биелүүллээ!" : "You finished today's plan!"}</p>
      )}
      <ol className="mt-5">
        {plan.items.map((i, n) => {
          const next = i === plan.items.find((x) => !x.completed);
          const title = mn ? i.title_mn : i.title;
          return (
            <li key={i.key} className="relative flex min-h-16 items-center gap-4 py-2">
              <span aria-hidden className={`absolute left-[15px] w-1.5 ${i.completed ? "bg-navy-800" : "bg-ice-100"} ${n === 0 ? "top-1/2" : "top-0"} ${n === plan.items.length - 1 ? "bottom-1/2" : "bottom-0"}`} />
              <button type="button" onClick={() => toggle(i)} disabled={i.auto} aria-pressed={i.completed} aria-label={mn ? `${title}: дууссан гэж тэмдэглэх` : `Mark ${title} as done`}
                title={i.auto ? (mn ? "Ахицаас автоматаар тэмдэглэгдэнэ" : "Ticks off automatically from your progress") : undefined}
                className={`relative grid h-9 w-9 shrink-0 place-items-center rounded-full font-display font-bold ${i.completed ? "bg-navy-800 text-white" : next ? "bg-coral-500 text-[#00245a]" : "bg-ice-100 text-navy-900"} ${i.auto ? "cursor-default" : "hover:ring-4 hover:ring-ice-200"}`}>
                {i.completed ? "✓" : n + 1}
              </button>
              <Link href={i.link} className="group min-w-0 flex-1">
                <span className={`block leading-snug group-hover:underline ${next ? "font-semibold text-navy-900" : i.completed ? "text-ink-soft" : "text-navy-900"}`}>{title}</span>
                <span className="block text-sm leading-snug text-ink-soft">{mn ? i.reason_mn : i.reason_en}</span>
              </Link>
              <span className="shrink-0 whitespace-nowrap text-ink-soft">{i.completed ? (mn ? "Дууссан" : "Done") : `${i.minutes} ${t("common.minutes")}`}</span>
            </li>
          );
        })}
      </ol>
    </section>
  );
}
