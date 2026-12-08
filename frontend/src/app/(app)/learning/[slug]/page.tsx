"use client";

import Link from "next/link";
import { useParams } from "next/navigation";
import { useEffect, useState } from "react";
import { Icon } from "@/components/icons";
import { ErrorNote, ProgressBar, SKILL_STYLE, Spinner } from "@/components/ui";
import { api, ApiError } from "@/lib/api";
import { useI18n, type DictKey } from "@/lib/i18n";
import type { CourseDetail } from "@/lib/types";

export default function CoursePage() {
  const { slug } = useParams<{ slug: string }>();
  const { t, pick, lang } = useI18n();
  const [course, setCourse] = useState<CourseDetail | null>(null);
  const [error, setError] = useState<string | null>(null);
  useEffect(() => {
    api.get<CourseDetail>(`/courses/${slug}`).then(setCourse).catch((e) => setError(e instanceof ApiError ? e.message : "Error"));
  }, [slug]);
  if (error) return <ErrorNote message={error} />;
  if (!course) return <Spinner />;
  const pct = course.lesson_count ? (course.completed_lessons / course.lesson_count) * 100 : 0;

  return (
    <div>
      <Link href="/learning" className="text-sm font-medium text-slate-500 hover:text-navy-800">← {t("nav.learning")}</Link>
      <div className="card mt-3 overflow-hidden">
        <div className="bg-navy-900 p-6 text-white">
          <span className="chip bg-sage-500 text-white">{course.cefr_level}</span>
          <h1 className="mt-2 text-2xl font-bold">{pick(course.title, course.title_mn)}</h1>
          <p className="mt-1 max-w-2xl text-sm text-navy-200">{pick(course.description, course.description_mn)}</p>
        </div>
        <div className="flex items-center gap-4 p-5">
          <ProgressBar value={pct} />
          <span className="whitespace-nowrap text-sm font-semibold text-navy-900">{course.completed_lessons}/{course.lesson_count}</span>
        </div>
      </div>

      <div className="mt-6 space-y-5">
        {course.modules.map((m, mi) => (
          <section key={m.id} className="card p-5">
            <div className="mb-4 flex items-start justify-between gap-3">
              <div>
                <p className="text-xs font-semibold uppercase tracking-wide text-sage-600">{lang === "mn" ? "Модуль" : "Module"} {mi + 1}</p>
                <h2 className="text-lg font-semibold text-navy-900">{pick(m.title, m.title_mn)}</h2>
                <p className="mt-0.5 text-sm text-slate-600">{pick(m.description, m.description_mn)}</p>
              </div>
              <span className="chip shrink-0 bg-slate-100 text-slate-600">{m.completed_lessons}/{m.lessons.length}</span>
            </div>
            <ol className="grid gap-2 sm:grid-cols-2 lg:grid-cols-3">
              {m.lessons.map((l, li) => {
                const s = SKILL_STYLE[l.skill];
                const inner = (
                  <>
                    <span className={`flex h-9 w-9 shrink-0 items-center justify-center rounded-xl text-sm font-bold ${
                      l.status === "completed" ? "bg-sage-500 text-white" : l.locked ? "bg-slate-100 text-slate-400" : `${s.bg} ${s.color}`}`}>
                      {l.status === "completed" ? <Icon name="check" className="h-5 w-5" /> : l.locked ? <Icon name="lock" className="h-4 w-4" /> : li + 1}
                    </span>
                    <span className="min-w-0">
                      <span className="block truncate text-sm font-semibold text-slate-800">{pick(l.title, l.title_mn)}</span>
                      <span className="block text-xs text-slate-500">
                        {l.locked && l.lock_reason ? t(`lesson.locked.${l.lock_reason}` as DictKey) : `${l.estimated_minutes} ${t("common.minutes")}${l.best_score ? ` · ${Math.round(Number(l.best_score))}%` : ""}`}
                      </span>
                    </span>
                  </>
                );
                return (
                  <li key={l.id} className="min-w-0">
                    {l.locked ? (
                      <div className="flex items-center gap-3 rounded-xl border border-slate-100 bg-slate-50/50 p-3 opacity-80" aria-disabled>{inner}</div>
                    ) : (
                      <Link href={`/lesson/${l.id}`} className="flex items-center gap-3 rounded-xl border border-slate-200 p-3 transition hover:border-navy-300 hover:shadow-sm">{inner}</Link>
                    )}
                  </li>
                );
              })}
            </ol>
          </section>
        ))}
      </div>
    </div>
  );
}
