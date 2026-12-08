"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { PageHeader, ProgressBar, Spinner } from "@/components/ui";
import { api } from "@/lib/api";
import { useI18n } from "@/lib/i18n";
import { useMe } from "@/lib/me";
import type { CourseSummary } from "@/lib/types";
import { studyWeeks as weeks } from "@/lib/levels";

export default function LearningPage() {
  const { t, pick, lang } = useI18n();
  const { me } = useMe();
  const [courses, setCourses] = useState<CourseSummary[] | null>(null);
  useEffect(() => { api.get<CourseSummary[]>("/courses").then(setCourses); }, []);
  if (!courses) return <Spinner />;
  const level = me?.profile?.current_level ?? me?.profile?.self_reported_level;
  const daily = me?.profile?.daily_study_minutes || 30;
  const general = courses.filter((c) => c.track === "general_english");
  const ielts = courses.filter((c) => c.track === "ielts_academic");

  const Card = ({ c }: { c: CourseSummary }) => {
    const mine = c.cefr_level === level && c.track === "general_english";
    return (
      <Link href={`/learning/${c.slug}`} className={`card group flex flex-col p-5 transition hover:shadow-md ${mine ? "ring-2 ring-sage-400" : ""}`}>
        <div className="flex items-center justify-between">
          <span className="chip bg-navy-800 text-white">{c.cefr_level}</span>
          {mine && <span className="chip bg-sage-100 text-sage-700">{lang === "mn" ? "Таны түвшин" : "Your level"}</span>}
          {c.level_locked && <span className="chip bg-slate-100 text-slate-600">🔒 {lang === "mn" ? "Түвшний шалгалтаар нээгдэнэ" : "Opens after the level exam"}</span>}
        </div>
        <h3 className="mt-3 font-semibold text-navy-900 group-hover:text-navy-700">{pick(c.title, c.title_mn)}</h3>
        <p className="mt-1 line-clamp-2 flex-1 text-sm text-slate-600">{pick(c.description, c.description_mn)}</p>
        <div className="mt-4 flex items-center gap-3">
          <ProgressBar value={c.lesson_count ? (c.completed_lessons / c.lesson_count) * 100 : 0} />
          <span className="whitespace-nowrap text-xs text-slate-500">{c.lesson_count} {lang === "mn" ? "хичээл" : "lessons"}{c.track === "general_english" && c.estimated_minutes ? ` · ≈ ${weeks(c.estimated_minutes, daily)} ${lang === "mn" ? "долоо хоног" : "weeks"}` : ""}</span>
        </div>
      </Link>
    );
  };

  return (
    <div>
      <PageHeader title={t("nav.learning")} subtitle={lang === "mn" ? "Ерөнхий англи хэлний суурь → IELTS бэлтгэл" : "General English foundations → IELTS preparation"} />
      <h2 className="mb-3 text-sm font-semibold uppercase tracking-wide text-slate-500">General English</h2>
      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">{general.map((c) => <Card key={c.id} c={c} />)}</div>
      <h2 className="mb-3 mt-10 text-sm font-semibold uppercase tracking-wide text-slate-500">IELTS Academic</h2>
      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">{ielts.map((c) => <Card key={c.id} c={c} />)}</div>
    </div>
  );
}
