"use client";

import Link from "next/link";
import { useParams } from "next/navigation";
import { useEffect, useState } from "react";
import { IeltsLevelAdvice } from "@/components/IeltsLevelAdvice";
import { Icon } from "@/components/icons";
import { ErrorNote, ProgressBar, SKILL_STYLE, Spinner } from "@/components/ui";
import { api, ApiError } from "@/lib/api";
import { ENGLISH_ONLY_COURSES, EnglishOnly, englishView, useI18n, type DictKey } from "@/lib/i18n";
import type { CourseDetail, ExamResultSummary } from "@/lib/types";
import { studyWeeks } from "@/lib/levels";
import { useMe } from "@/lib/me";

export default function CoursePage() {
  const { slug } = useParams<{ slug: string }>();
  const base = useI18n();
  const englishOnly = ENGLISH_ONLY_COURSES.has(slug);
  const { t, pick, lang } = englishOnly ? englishView(base) : base;
  const [course, setCourse] = useState<CourseDetail | null>(null);
  const [error, setError] = useState<string | null>(null);
  const { me } = useMe();
  const daily = me?.profile?.daily_study_minutes || 30;
  const [exam, setExam] = useState<ExamResultSummary | null>(null);
  useEffect(() => {
    api.get<CourseDetail>(`/courses/${slug}`).then(setCourse).catch((e) => setError(e instanceof ApiError ? e.message : "Error"));
  }, [slug]);
  useEffect(() => {
    if (!course?.cefr_level || course.track !== "general_english") return;
    api.get<ExamResultSummary[]>(`/level-exams/results?level=${course.cefr_level}`).then((rs) => setExam(rs[0] || null)).catch(() => {});
  }, [course?.cefr_level, course?.track]);
  // The unit to open first: the one the student came back from (…#unit), otherwise the one with their next lesson.
  const [open, setOpen] = useState<Record<string, boolean>>({});
  useEffect(() => {
    if (!course) return;
    const from = window.location.hash.slice(1);
    const next = course.modules.find((m) => m.id === from) ?? course.modules.find((m) => m.lessons.some((l) => l.status !== "completed" && !l.locked)) ?? course.modules[0];
    if (!next) return;
    setOpen({ [next.id]: true });
    if (next.id === from) requestAnimationFrame(() => document.getElementById(from)?.scrollIntoView({ block: "start" }));
  }, [course]);
  if (error) return <ErrorNote message={error} />;
  if (!course) return <Spinner />;
  const plansHref = course.track === "ielts_academic" ? "/membership?plan=ielts" : "/membership";
  const allOpen = course.modules.every((m) => open[m.id]);
  const pct = course.lesson_count ? (course.completed_lessons / course.lesson_count) * 100 : 0;

  const body = (
    <div>
      <Link href="/learning" className="text-sm font-medium text-slate-500 hover:text-navy-800">← {t("nav.learning")}</Link>
      <div className="card mt-3 overflow-hidden">
        <div className="bg-navy-900 p-6 text-white">
          <span className="chip bg-navy-800 text-white">{course.cefr_level}</span>
          <h1 className="mt-2 text-2xl font-bold">{pick(course.title, course.title_mn)}</h1>
          <p className="mt-1 max-w-2xl text-sm text-navy-200">{pick(course.description, course.description_mn)}</p>
        </div>
        <div className="flex items-center gap-4 p-5">
          <ProgressBar value={pct} />
          <span className="whitespace-nowrap text-sm font-semibold text-navy-900">{course.completed_lessons}/{course.lesson_count}</span>
        </div>
        {course.track === "general_english" && (
          <p className="border-t border-slate-100 px-5 py-3 text-sm text-slate-600">
            {lang === "mn"
              ? `Цаг, дүрэм бүр тусдаа Unit: дүрэм → дасгал → хэрэглээ → унших → сонсох → Unit шалгалт. Өдөрт ${daily} минут суралцвал ≈ ${studyWeeks(course.estimated_minutes, daily)} долоо хоног. Төгсгөлд нь түвшний шалгалт өгч${["B1", "B2", "C1", "C2"].includes(course.cefr_level || "") ? " (дүрэм, сонсгол, бичих)" : ""}, тэнцвэл дараагийн түвшин нээгдэж, хариултаас тань суралцах төлөвлөгөө гарна.`
              : `Every tense and grammar point is its own unit: rule → practice → use it → reading → listening → unit check. At ${daily} minutes a day ≈ ${studyWeeks(course.estimated_minutes, daily)} weeks. Finish with the level exam${["B1", "B2", "C1", "C2"].includes(course.cefr_level || "") ? " (grammar, listening, writing)" : ""}; passing opens the next level, and your answers build a study plan.`}
          </p>
        )}
      </div>
      {course.track === "ielts_academic" && <div className="mt-4"><IeltsLevelAdvice /></div>}
      {course.subscription_locked && (
        <div className="mt-4 rounded-xl border border-slate-200 bg-slate-50 px-4 py-3 text-sm text-slate-700" role="status">
          {lang === "mn" ? (course.track === "ielts_academic" ? "🔒 Чадвар бүрийн эхний хичээл үнэгүй. Бусад хичээл төлбөр төлж нээгдэнэ. " : "🔒 Эхний хичээл үнэгүй. Бусад хичээл төлбөр төлж нээгдэнэ. ")
            : (course.track === "ielts_academic" ? "🔒 The first lesson of each skill is free. The other lessons open after payment. " : "🔒 The first lesson is free. The other lessons open after payment. ")}
          <Link href={plansHref} className="font-semibold text-sage-700 hover:underline">{lang === "mn" ? "Багц сонгох →" : "Choose a plan →"}</Link>
        </div>
      )}
      {course.level_locked && (
        <div className="mt-4 rounded-xl border border-amber-200 bg-amber-50 px-4 py-3 text-sm text-amber-900" role="status">
          {lang === "mn" ? "🔒 Энэ түвшин одоогоор хаалттай. Өмнөх түвшний шалгалтад тэнцэх эсвэл түвшин тогтоох шалгалт өгснөөр нээгдэнэ." : "🔒 This level is locked. It opens when you pass the previous level exam or the placement test."}
        </div>
      )}

      <div className="mt-6 flex items-center justify-between gap-3">
        <p className="text-sm font-semibold text-slate-600">{course.modules.length} {lang === "mn" ? "хэсэг" : "units"}</p>
        <button type="button" className="btn-ghost -mr-2 px-2" onClick={() => setOpen(allOpen ? {} : Object.fromEntries(course.modules.map((m) => [m.id, true])))}>
          {allOpen ? (lang === "mn" ? "Бүгдийг хураах" : "Close all") : (lang === "mn" ? "Бүгдийг дэлгэх" : "Open all")}
        </button>
      </div>
      <div className="mt-2 space-y-3">
        {course.modules.map((m, mi) => (
          <section key={m.id} id={m.id} className={`card scroll-mt-20 ${m.slug === "level-exam" ? "ring-2 ring-sage-400" : ""}`}>
            <h2>
            <button type="button" aria-expanded={!!open[m.id]} aria-controls={`${m.id}-lessons`} onClick={() => setOpen({ ...open, [m.id]: !open[m.id] })}
              className="flex w-full items-center justify-between gap-3 p-4 text-left hover:bg-slate-50 sm:px-5">
              <span className="min-w-0">
                <span className="block text-xs font-semibold uppercase tracking-wide text-sky-700">{m.slug === "level-exam" ? (lang === "mn" ? "Түвшин ахих шалгалт" : "Level-up exam") : `Unit ${mi + 1}`}</span>
                <span className="block font-semibold text-navy-900 sm:text-lg">{pick(m.title, m.title_mn)}</span>
              </span>
              <span className="flex shrink-0 items-center gap-2">
                <span className={`chip ${m.lessons.length > 0 && m.completed_lessons === m.lessons.length ? "bg-sage-100 text-sage-700" : "bg-slate-100 text-slate-600"}`}>{m.completed_lessons}/{m.lessons.length}</span>
                <Icon name="chevron" className={`h-5 w-5 text-slate-500 transition-transform ${open[m.id] ? "rotate-180" : ""}`} />
              </span>
            </button>
            </h2>
            <div id={`${m.id}-lessons`} hidden={!open[m.id]} className="px-4 pb-4 sm:px-5 sm:pb-5">
            {(m.description || m.description_mn) && <p className="mb-4 text-sm text-slate-600">{pick(m.description, m.description_mn)}</p>}
            {m.slug === "level-exam" && exam && (
              <Link href={`/exam-results/${exam.id}`} className={`mb-3 flex items-center justify-between rounded-xl px-4 py-2.5 text-sm font-medium ${exam.passed ? "bg-sage-50 text-sage-800" : "bg-amber-50 text-amber-900"}`}>
                <span>{lang === "mn" ? `Сүүлийн дүн: ${Math.round(exam.overall)}% · ${exam.passed ? "тэнцсэн" : "тэнцээгүй"}` : `Last result: ${Math.round(exam.overall)}% · ${exam.passed ? "passed" : "not passed"}`}</span>
                <span>{lang === "mn" ? "Төлөвлөгөө →" : "Plan →"}</span>
              </Link>
            )}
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
                      <span className="line-clamp-2 text-sm font-semibold text-slate-800">{pick(l.title, l.title_mn)}</span>
                      <span className="block text-xs text-slate-500">
                        {l.locked && l.lock_reason ? t(`lesson.locked.${l.lock_reason}` as DictKey) : `${l.estimated_minutes} ${t("common.minutes")}${l.best_score ? ` · ${Math.round(Number(l.best_score))}%` : ""}`}
                      </span>
                    </span>
                  </>
                );
                return (
                  <li key={l.id} className="min-w-0">
                    {l.locked && l.lock_reason === "subscription_required" ? (
                      <Link href={plansHref} title={t("lesson.locked.subscription_required")} className="flex items-center gap-3 rounded-xl border border-slate-100 bg-slate-50/50 p-3 opacity-80 transition hover:opacity-100">{inner}</Link>
                    ) : l.locked ? (
                      <div className="flex items-center gap-3 rounded-xl border border-slate-100 bg-slate-50/50 p-3 opacity-80" aria-disabled>{inner}</div>
                    ) : (
                      <Link href={`/lesson/${l.id}`} className="flex items-center gap-3 rounded-xl border border-slate-200 p-3 transition hover:border-navy-300 hover:shadow-sm">{inner}</Link>
                    )}
                  </li>
                );
              })}
            </ol>
            </div>
          </section>
        ))}
      </div>
    </div>
  );
  return englishOnly ? <EnglishOnly>{body}</EnglishOnly> : body;
}
