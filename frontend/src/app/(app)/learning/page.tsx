"use client";

import Link from "next/link";
import { useCallback, useEffect, useState } from "react";
import { Icon } from "@/components/icons";
import { LoadError, PageHeader, ProgressBar, Spinner } from "@/components/ui";
import { api } from "@/lib/api";
import { useI18n } from "@/lib/i18n";
import { useMe } from "@/lib/me";
import type { CourseSummary } from "@/lib/types";
import { studyWeeks as weeks } from "@/lib/levels";

export default function LearningPage() {
  const { t, pick, lang } = useI18n();
  const { me } = useMe();
  const [courses, setCourses] = useState<CourseSummary[] | null>(null);
  const [failed, setFailed] = useState(false);
  const load = useCallback(() => { setFailed(false); api.get<CourseSummary[]>("/courses").then(setCourses).catch(() => setFailed(true)); }, []);
  useEffect(load, [load]);
  if (failed) return <LoadError onRetry={load} />;
  if (!courses) return <Spinner />;
  const level = me?.profile?.current_level ?? me?.profile?.self_reported_level;
  const daily = me?.profile?.daily_study_minutes || 30;
  const general = courses.filter((c) => c.track === "general_english");
  const ielts = courses.filter((c) => c.track === "ielts_academic");

  const Card = ({ c }: { c: CourseSummary }) => {
    const mine = c.cefr_level === level && c.track === "general_english";
    const noPlan = !!c.subscription_locked;
    const locked = c.level_locked;
    const inner = (
      <>
        <div className="flex items-center justify-between">
          <span className={`chip ${locked ? "bg-slate-300 text-slate-600" : "bg-navy-800 text-white"}`}>{c.cefr_level}</span>
          {mine && !locked && <span className="chip bg-sage-100 text-sage-700">{lang === "mn" ? "Таны түвшин" : "Your level"}</span>}
          {locked && <span className="chip bg-slate-200 text-slate-600"><Icon name="lock" className="mr-1 inline h-3.5 w-3.5" />{lang === "mn" ? "Түвшин ахих шалгалтаар нээгдэнэ" : "Opens after the level-up exam"}</span>}
          {!locked && noPlan && <span className="chip bg-sage-100 text-sage-700">{lang === "mn" ? "1-р хичээл үнэгүй" : "First lesson free"}</span>}
        </div>
        <h3 className={`mt-3 font-semibold ${locked ? "text-slate-500" : "text-navy-900 group-hover:text-navy-700"}`}>{pick(c.title, c.title_mn)}</h3>
        <p className="mt-1 line-clamp-2 flex-1 text-sm text-slate-600">{pick(c.description, c.description_mn)}</p>
        <div className="mt-4 flex items-center gap-3">
          <ProgressBar value={c.lesson_count ? (c.completed_lessons / c.lesson_count) * 100 : 0} />
          <span className="whitespace-nowrap text-xs text-slate-500">{c.lesson_count} {lang === "mn" ? "хичээл" : "lessons"}{c.track === "general_english" && c.estimated_minutes ? ` · ≈ ${weeks(c.estimated_minutes, daily)} ${lang === "mn" ? "долоо хоног" : "weeks"}` : ""}</span>
        </div>
      </>
    );
    if (locked) {
      return <div aria-disabled="true" className="card flex cursor-not-allowed select-none flex-col bg-slate-100 p-5 opacity-60 grayscale">{inner}</div>;
    }
    return <Link href={`/learning/${c.slug}`} className={`card group flex flex-col p-5 transition hover:shadow-md ${mine ? "ring-2 ring-sage-400" : ""}`}>{inner}</Link>;
  };

  return (
    <div>
      <PageHeader title={t("nav.learning")} subtitle={lang === "mn" ? "Ерөнхий англи хэлний суурь → IELTS бэлтгэл" : "General English foundations → IELTS preparation"} />
      {courses.some((c) => c.subscription_locked) && (
        <p className="mb-4 rounded-xl border border-slate-200 bg-white px-4 py-3 text-sm text-slate-600">
          <Icon name="lock" className="mr-1 inline h-4 w-4" />
          {lang === "mn" ? "Түвшин бүрийн эхний хичээл үнэгүй. Бусад хичээл цоожтой, төлбөр төлснөөр нээгдэнэ. " : "The first lesson of every level is free. The other lessons are locked and open after payment. "}
          <Link href="/membership" className="font-semibold text-sage-700 hover:underline">{lang === "mn" ? "Багц сонгох →" : "Choose a plan →"}</Link>
        </p>
      )}
      <h2 className="mb-3 text-sm font-semibold uppercase tracking-wide text-slate-500">General English</h2>
      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">{general.map((c) => <Card key={c.id} c={c} />)}</div>
      <h2 className="mb-3 mt-10 text-sm font-semibold uppercase tracking-wide text-slate-500">IELTS Academic</h2>
      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">{ielts.map((c) => <Card key={c.id} c={c} />)}</div>
    </div>
  );
}
