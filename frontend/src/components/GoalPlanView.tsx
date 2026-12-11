"use client";

import { useEffect, useState } from "react";
import { ErrorNote, Spinner } from "@/components/ui";
import { api, ApiError } from "@/lib/api";
import { useI18n } from "@/lib/i18n";

type LevelStep = { level: string; minutes: number; lessons: number; units: number; topics: string[]; unit_titles: [string, string | null][] };
export type GoalPlan = {
  objective: "ielts" | "general_english"; start_level: string; target_level: string; target_band: number | null; daily_minutes: number;
  study_days_per_week: number; weeks: number; duration: { days: number; weeks: number; months: number } | null;
  levels: LevelStep[]; ielts: { minutes: number; split_percent: Record<string, number> } | null;
  summary_en: string; summary_mn: string; outcome_en: string; outcome_mn: string; grammar_topics: string[];
};

const SKILL_MN: Record<string, string> = { listening: "Сонсох", reading: "Унших", writing: "Бичих", speaking: "Ярих" };
const hours = (m: number) => `${Math.round(m / 60)}`;

export default function GoalPlanView() {
  const { lang } = useI18n();
  const mn = lang === "mn";
  const [plan, setPlan] = useState<GoalPlan | null>(null);
  const [error, setError] = useState<string | null>(null);
  useEffect(() => { api.get<GoalPlan>("/plan/goal").then(setPlan).catch((e) => setError(e instanceof ApiError ? e.message : "Error")); }, []);
  if (error) return <ErrorNote message={error} />;
  if (!plan) return <Spinner />;
  return (
    <div className="space-y-5">
      <section className="rounded-2xl bg-navy-900 p-6 text-white">
        <p className="text-sm text-navy-200">{plan.start_level} → {plan.target_level}{plan.target_band ? ` · IELTS ${plan.target_band}` : ""}</p>
        <p className="mt-2 text-lg font-semibold leading-snug">{mn ? plan.summary_mn : plan.summary_en}</p>
        {plan.duration && (
          <div className="mt-4 grid grid-cols-3 gap-3 text-center">
            {[[plan.daily_minutes, mn ? "мин / өдөр" : "min / day"], [plan.weeks, mn ? "долоо хоног" : "weeks"], [plan.duration.months, mn ? "сар" : "months"]].map(([v, k]) => (
              <div key={String(k)} className="rounded-xl bg-white/10 py-3"><div className="text-2xl font-bold">{v}</div><div className="text-xs text-navy-200">{k}</div></div>
            ))}
          </div>
        )}
      </section>
      {plan.levels.length > 0 && (
        <section className="card p-5">
          <h2 className="font-semibold text-navy-900">{mn ? "Яваа зам" : "Your route"}</h2>
          <ol className="mt-3 space-y-3">
            {plan.levels.map((l) => (
              <li key={l.level} className="flex gap-3">
                <span className="chip h-fit bg-navy-800 text-white">{l.level}</span>
                <div className="text-sm text-slate-700">
                  <div className="font-medium text-navy-900">{l.units} Unit · {l.lessons} {mn ? "хичээл" : "lessons"} · ~{hours(l.minutes)} {mn ? "цаг" : "hours"}</div>
                  {l.unit_titles.length > 0 && <div className="text-slate-500">{l.unit_titles.slice(0, 5).map(([en, m]) => (mn && m) || en).join(" · ")}</div>}
                </div>
              </li>
            ))}
          </ol>
        </section>
      )}
      {plan.grammar_topics.length > 0 && (
        <section className="card p-5">
          <h2 className="font-semibold text-navy-900">{mn ? `${plan.target_level} түвшинд сурах дүрмийн сэдвүүд` : `Grammar topics you will learn at ${plan.target_level}`}</h2>
          <p className="mt-2 text-sm text-slate-700">{plan.grammar_topics.join(" · ")}</p>
          <p className="mt-3 text-sm text-slate-600">{mn ? `Энэ түвшинд та: ${plan.outcome_mn}.` : `At this level you can: ${plan.outcome_en}.`}</p>
        </section>
      )}
      {plan.ielts && (
        <section className="card p-5">
          <h2 className="font-semibold text-navy-900">{mn ? "IELTS бэлтгэлийн цагийн хуваарилалт" : "IELTS preparation: where to spend the time"}</h2>
          <p className="mt-1 text-sm text-slate-600">{mn ? `Нийт ~${hours(plan.ielts.minutes)} цаг. Долоо хоног бүр 4 чадварын тест өгч, алдаа бүрээ хянана.` : `About ${hours(plan.ielts.minutes)} hours in total. Take a practice test for each skill every week and review every mistake.`}</p>
          <div className="mt-3 space-y-2">
            {Object.entries(plan.ielts.split_percent).map(([k, v]) => (
              <div key={k}>
                <div className="flex justify-between text-sm"><span>{mn ? SKILL_MN[k] : k[0].toUpperCase() + k.slice(1)}</span><span>{v}% · ~{hours(plan.ielts!.minutes * v / 100)} {mn ? "цаг" : "h"}</span></div>
                <div className="h-2 rounded-full bg-slate-100"><div className="h-2 rounded-full bg-sage-500" style={{ width: `${v * 2.5}%` }} /></div>
              </div>
            ))}
          </div>
        </section>
      )}
      <p className="text-xs text-slate-500">{mn ? "Энэ нь таны оруулсан мэдээлэл дээр суурилсан ойролцоо тооцоо. Бодит хугацаа таны ахицаас хамаарна." : "This is an estimate based on what you entered. The real time depends on your progress."}</p>
    </div>
  );
}
