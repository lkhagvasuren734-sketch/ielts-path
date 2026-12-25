"use client";

import Link from "next/link";
import { useCallback, useEffect, useState } from "react";
import { PageHeader, LoadError, ProgressBar, SKILL_STYLE, Spinner } from "@/components/ui";
import { api } from "@/lib/api";
import { useI18n, type DictKey } from "@/lib/i18n";
import { WeeklyReport } from "@/components/WeeklyReport";

type D = { skill_scores: Record<string, number | null>; weakest_skill: string | null; streak: number; longest_streak: number;
           completed_lessons: number; total_lessons: number };

export default function ProgressPage() {
  const { t, lang } = useI18n();
  const mn = lang === "mn";
  const [d, setD] = useState<D | null>(null);
  const [failed, setFailed] = useState(false);
  const load = useCallback(() => { setFailed(false); api.get<D>("/dashboard").then(setD).catch(() => setFailed(true)); }, []);
  useEffect(load, [load]);
  if (failed) return <LoadError onRetry={load} />;
  if (!d) return <Spinner />;
  return (
    <div className="space-y-6">
      <PageHeader title={t("nav.progress")} subtitle={mn ? "Чадвар тус бүрийн ахиц" : "Your progress in each skill"} />
      <div className="grid grid-cols-3 gap-2 sm:gap-4">
        <div className="card flex flex-col justify-between gap-1 p-3 sm:p-5"><p className="text-xs text-slate-500">{mn ? "Дууссан хичээл" : "Lessons completed"}</p><p className="text-xl font-bold text-navy-900 sm:text-2xl">{d.completed_lessons}/{d.total_lessons}</p></div>
        <div className="card flex flex-col justify-between gap-1 p-3 sm:p-5"><p className="text-xs text-slate-500">{mn ? "Дараалсан өдөр" : "Current streak"}</p><p className="text-xl font-bold text-navy-900 sm:text-2xl">{d.streak}</p></div>
        <div className="card flex flex-col justify-between gap-1 p-3 sm:p-5"><p className="text-xs text-slate-500">{mn ? "Хамгийн урт" : "Longest streak"}</p><p className="text-xl font-bold text-navy-900 sm:text-2xl">{d.longest_streak}</p></div>
      </div>
      <div className="flex flex-wrap gap-3">
        <Link href="/review" className="btn-outline">{mn ? "Алдаагаа засах" : "Review my mistakes"}</Link>
        <Link href="/level-test" className="btn-outline">{mn ? "Дахин үнэлгээ өгөх" : "Retake assessment"}</Link>
      </div>
      <WeeklyReport />
      <section className="card space-y-4 p-5">
        <h2 className="text-lg font-semibold text-navy-900">{mn ? "Одоогийн чадварууд" : "Current skill levels"}</h2>
        {Object.entries(d.skill_scores).map(([s, v]) => (
          <div key={s}>
            <div className="mb-1 flex justify-between text-sm"><span className={`font-medium ${SKILL_STYLE[s]?.color}`}>{t(`nav.${s}` as DictKey)}</span><span>{v === null ? "—" : `${Math.round(v)}%`}</span></div>
            <ProgressBar value={v ?? 0} color={d.weakest_skill === s ? "bg-coral-500" : "bg-sky-500"} />
          </div>
        ))}
      </section>
    </div>
  );
}
