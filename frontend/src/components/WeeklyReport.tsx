"use client";

import { useCallback, useEffect, useState } from "react";
import { api } from "@/lib/api";
import { formatDate, weekdayShort } from "@/lib/dates";
import { useI18n, type DictKey } from "@/lib/i18n";
import { LoadError, SKILL_STYLE, Spinner } from "./ui";

type Day = { date: string; minutes: number; lessons: number; questions: number; words: number };
type Report = {
  period: { start: string; end: string };
  current: { days: Day[]; minutes: number; active_days: number; lessons_completed: number; questions_answered: number;
    words_reviewed: number; accuracy: number | null; writing_tasks: number; writing_avg_band: number | null;
    speaking_tasks: number; speaking_avg_band: number | null; plans_made: number; plans_completed: number };
  previous: { minutes: number; active_days: number; lessons_completed: number; questions_answered: number; words_reviewed: number; accuracy: number | null };
  skills: Record<string, { start: number | null; end: number | null; change: number | null }>;
  daily_goal_minutes: number; streak: number; advice: { en: string; mn: string }[];
};

function Delta({ now, before, suffix = "" }: { now: number | null; before: number | null; suffix?: string }) {
  if (now === null || before === null || now === before) return null;
  const up = now > before;
  return <span className={`ml-1 text-xs font-semibold ${up ? "text-sage-600" : "text-red-600"}`}>{up ? "▲" : "▼"} {Math.abs(Math.round((now - before) * 10) / 10)}{suffix}</span>;
}

export function WeeklyReport() {
  const { t, lang } = useI18n();
  const mn = lang === "mn";
  const [weeksAgo, setWeeksAgo] = useState(0);
  const [r, setR] = useState<Report | null>(null);
  const [failed, setFailed] = useState(false);
  const load = useCallback(() => {
    setR(null); setFailed(false);
    api.get<Report>(`/reports/weekly?weeks_ago=${weeksAgo}`).then(setR).catch(() => setFailed(true));
  }, [weeksAgo]);
  useEffect(load, [load]);

  return (
    <section className="card p-5">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div>
          <h2 className="text-lg font-semibold text-navy-900">{mn ? "Долоо хоногийн тайлан" : "Weekly report"}</h2>
          {r && <p className="text-sm text-slate-500">{formatDate(r.period.start, lang, { year: false })} – {formatDate(r.period.end, lang, { year: false })}</p>}
        </div>
        <div className="flex gap-2">
          <button className="btn-ghost text-sm" onClick={() => setWeeksAgo(weeksAgo + 1)} disabled={weeksAgo >= 12}>← {mn ? "Өмнөх" : "Earlier"}</button>
          <button className="btn-ghost text-sm" onClick={() => setWeeksAgo(weeksAgo - 1)} disabled={weeksAgo === 0}>{mn ? "Дараах" : "Later"} →</button>
        </div>
      </div>
      {failed ? <LoadError onRetry={load} /> : !r ? <Spinner /> : (
        <>
          <div className="mt-4 grid grid-cols-2 gap-3 sm:grid-cols-4">
            <Stat label={mn ? "Суралцсан минут" : "Minutes studied"} value={`${r.current.minutes}`} extra={<Delta now={r.current.minutes} before={r.previous.minutes} />} />
            <Stat label={mn ? "Идэвхтэй өдөр" : "Active days"} value={`${r.current.active_days}/7`} extra={<Delta now={r.current.active_days} before={r.previous.active_days} />} />
            <Stat label={mn ? "Дууссан хичээл" : "Lessons completed"} value={`${r.current.lessons_completed}`} extra={<Delta now={r.current.lessons_completed} before={r.previous.lessons_completed} />} />
            <Stat label={mn ? "Зөв хариулт" : "Accuracy"} value={r.current.accuracy === null ? "—" : `${r.current.accuracy}%`} extra={<Delta now={r.current.accuracy} before={r.previous.accuracy} suffix="%" />} />
          </div>
          {/* minutes per day */}
          <div className="mt-5 flex h-36 items-end gap-2" role="img" aria-label={mn ? "Өдөр бүрийн минут" : "Minutes per day"}>
            {r.current.days.map((d) => {
              const max = Math.max(r.daily_goal_minutes, ...r.current.days.map((x) => x.minutes), 1);
              const reached = d.minutes >= r.daily_goal_minutes;
              return (
                <div key={d.date} className="flex h-full flex-1 flex-col items-center justify-end gap-1">
                  <span className="text-[11px] text-slate-500">{d.minutes || ""}</span>
                  <div className={`w-full rounded-t-md ${reached ? "bg-sky-500" : d.minutes ? "bg-navy-400" : "bg-slate-100"}`}
                    style={{ height: `${Math.max(4, (d.minutes / max) * 100)}%` }} title={`${d.minutes} min`} />
                  <span className="text-[11px] text-slate-500">{weekdayShort(d.date, lang)}</span>
                </div>
              );
            })}
          </div>
          <p className="mt-1 text-xs text-slate-500">{mn ? `Цэнхэр: өдрийн зорилго (${r.daily_goal_minutes} мин) биелсэн` : `Blue: daily goal (${r.daily_goal_minutes} min) reached`}</p>

          <div className="mt-5 grid gap-4 lg:grid-cols-2">
            <div>
              <h3 className="mb-2 text-sm font-semibold text-navy-900">{mn ? "Чадварын өөрчлөлт" : "Skill changes"}</h3>
              <ul className="space-y-1.5 text-sm">
                {Object.entries(r.skills).map(([s, v]) => (
                  <li key={s} className="flex justify-between rounded-lg bg-slate-50 px-3 py-2">
                    <span className={`font-medium ${SKILL_STYLE[s]?.color ?? ""}`}>{t(`nav.${s}` as DictKey)}</span>
                    <span>{v.end === null ? "—" : `${Math.round(v.end)}%`}<Delta now={v.end} before={v.start} /></span>
                  </li>
                ))}
              </ul>
            </div>
            <div className="space-y-3">
              <div className="grid grid-cols-2 gap-3 text-sm">
                <Mini label={mn ? "Бичгийн даалгавар" : "Writing tasks"} value={`${r.current.writing_tasks}`} sub={r.current.writing_avg_band ? `band ≈ ${r.current.writing_avg_band}` : undefined} />
                <Mini label={mn ? "Ярианы дасгал" : "Speaking answers"} value={`${r.current.speaking_tasks}`} sub={r.current.speaking_avg_band ? `band ≈ ${r.current.speaking_avg_band}` : undefined} />
                <Mini label={mn ? "Давтсан үг" : "Words reviewed"} value={`${r.current.words_reviewed}`} />
                <Mini label={mn ? "Биелсэн төлөвлөгөө" : "Plans completed"} value={`${r.current.plans_completed}/${r.current.plans_made}`} />
              </div>
              <div className="rounded-xl bg-navy-50 p-4">
                <h3 className="mb-2 text-sm font-semibold text-navy-900">{mn ? "Зөвлөгөө" : "Advice for next week"}</h3>
                <ul className="list-disc space-y-1 pl-5 text-sm text-navy-800">{r.advice.map((a, i) => <li key={i}>{mn ? a.mn : a.en}</li>)}</ul>
              </div>
            </div>
          </div>
        </>
      )}
    </section>
  );
}

function Stat({ label, value, extra }: { label: string; value: string; extra?: React.ReactNode }) {
  return (
    <div className="rounded-xl bg-slate-50 p-3">
      <p className="text-xs text-slate-500">{label}</p>
      <p className="text-xl font-bold text-navy-900">{value}{extra}</p>
    </div>
  );
}

function Mini({ label, value, sub }: { label: string; value: string; sub?: string }) {
  return (
    <div className="rounded-xl bg-white p-3 ring-1 ring-slate-100">
      <p className="text-xs text-slate-500">{label}</p>
      <p className="font-bold text-navy-900">{value}</p>
      {sub && <p className="text-xs text-slate-500">{sub}</p>}
    </div>
  );
}
