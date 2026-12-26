"use client";

import Link from "next/link";
import { useParams, useRouter } from "next/navigation";
import { useEffect, useState, type ReactNode } from "react";
import { BoroCoach } from "@/components/lesson/BoroCoach";
import { BlockView } from "@/components/lesson/Blocks";
import { ExerciseView } from "@/components/lesson/ExerciseView";
import { Icon } from "@/components/icons";
import { ErrorNote, LanguageToggle, LoadError, MemberGate, Spinner } from "@/components/ui";
import { api, ApiError } from "@/lib/api";
import { ENGLISH_ONLY_COURSES, EnglishOnly, englishView, useI18n, type DictKey } from "@/lib/i18n";
import { usePageTitle } from "@/lib/title";
import type { ExamResultSummary, ExerciseResult, LessonDetail } from "@/lib/types";

/** The lesson screen: a bar with the way out and how many exercises are done, then the lesson itself. */
function LessonScreen({ href, label, done = 0, total = 0, wide = false, children }: { href: string; label?: string; done?: number; total?: number; wide?: boolean; children: ReactNode }) {
  const { lang } = useI18n();
  const mn = lang === "mn";
  return (
    <>
      <header className="sticky top-0 z-30 flex items-center gap-3 bg-white px-4 py-3 sm:gap-5 sm:px-8 sm:py-4">
        <Link href={href} aria-label={mn ? "Хичээлээс гарах" : "Leave the lesson"} className="grid h-11 w-11 shrink-0 place-items-center rounded-full bg-ice-100 text-navy-800 hover:bg-ice-200"><Icon name="close" className="h-6 w-6" /></Link>
        <div className="mx-auto flex max-w-4xl flex-1 gap-1.5" {...(total > 0 ? { role: "img", "aria-label": mn ? `${total} дасгалаас ${done} дууссан` : `${done} of ${total} exercises done` } : {})}>
          {Array.from({ length: total }, (_, i) => <span key={i} className={`h-3 flex-1 rounded-full ${i < done ? "bg-navy-800" : i === done ? "bg-coral-500" : "bg-[#e1e8f1]"}`} />)}
        </div>
        {label && <span className="hidden shrink-0 font-semibold text-navy-900 sm:inline">{label}</span>}
        <LanguageToggle compact />
      </header>
      <main className={`mx-auto w-full px-4 pb-16 pt-8 sm:px-8 sm:pt-12 ${wide ? "max-w-6xl" : "max-w-4xl"}`}>{children}</main>
    </>
  );
}

export default function LessonPage() {
  const { id } = useParams<{ id: string }>();
  const router = useRouter();
  const base = useI18n();
  const [lesson, setLesson] = useState<LessonDetail | null>(null);
  const englishOnly = !!lesson && ENGLISH_ONLY_COURSES.has(lesson.course_slug);
  const { t, pick, lang } = englishOnly ? englishView(base) : base;
  const [error, setError] = useState<ApiError | null>(null);
  const [tries, setTries] = useState(0);
  const [last, setLast] = useState<ExerciseResult | null>(null);
  const [doneIds, setDoneIds] = useState<string[]>([]);
  const [prevExam, setPrevExam] = useState<ExamResultSummary | null>(null);

  usePageTitle(lesson?.title);

  useEffect(() => {
    let active = true;
    setError(null);
    setLesson(null);
    setLast(null);
    setDoneIds([]);
    setPrevExam(null);
    api.get<LessonDetail>(`/lessons/${id}`).then((value) => {
      if (active) setLesson(value);
    }).catch((e) => {
      if (active) setError(e);
    });
    return () => { active = false; };
  }, [id, tries]);
  const isExam = lesson?.slug === "level-exam";
  useEffect(() => {
    if (!isExam || !lesson) return;
    api.get<ExamResultSummary[]>("/level-exams/results").then((rs) => setPrevExam(rs.find((r) => r.lesson_id === lesson.id) || null)).catch(() => {});
  }, [isExam, lesson, last?.exam_result_id]);

  if (error) {
    if (error.code === "subscription_required") return <LessonScreen href="/learning"><MemberGate text={(lang === "mn" && error.messageMn) || error.message} /></LessonScreen>;
    if (!(error instanceof ApiError) || error.status >= 500) return <LessonScreen href="/learning"><LoadError onRetry={() => setTries(tries + 1)} /></LessonScreen>;
    const msg = (lang === "mn" && error.messageMn) || error.message;
    return (
      <LessonScreen href="/learning"><div className="mx-auto max-w-xl space-y-4 py-10 text-center">
        <ErrorNote message={msg} />
        {error.code === "level_locked" && <Link href="/learning" className="btn-primary">{lang === "mn" ? "Сургалт руу буцах" : "Back to courses"}</Link>}
        {error.code === "placement_required" && <Link href="/level-test" className="btn-primary">{lang === "mn" ? "Шалгалт эхлүүлэх" : "Start placement test"}</Link>}
        <button className="btn-ghost" onClick={() => router.back()}>{t("common.back")}</button>
      </div></LessonScreen>
    );
  }
  if (!lesson || lesson.id !== id) return <LessonScreen href="/learning"><Spinner /></LessonScreen>;
  const completed = lesson.status === "completed" || last?.lesson_status === "completed";

  const ielts = lesson.course_slug === "ielts-academic";
  // The IELTS course and level exams copy an exam, so BORO stays out of them.
  const coached = !isExam && !ielts && lesson.skill !== "listening";
  const onResult = (r: ExerciseResult) => { setLast(r); setDoneIds((ids) => (ids.includes(r.exercise_id) ? ids : [...ids, r.exercise_id])); };
  const total = lesson.exercises.length;
  const body = (
    <LessonScreen href={`/learning/${lesson.course_slug}#${lesson.module_id}`} label={t(`nav.${lesson.skill}` as DictKey)} total={total} done={completed ? total : doneIds.length} wide={ielts}>
      <header className="mb-8">
        <p className="text-ink-soft">{pick(lesson.module_title, lesson.module_title_mn)}, {lesson.estimated_minutes} {t("common.minutes")}{completed && <strong className="font-semibold text-navy-800"> ✓ {lang === "mn" ? "Дууссан" : "Completed"}</strong>}</p>
        <h1 className="mt-2 text-balance text-3xl font-bold leading-tight tracking-tight text-navy-900 sm:text-[2.75rem]">{lesson.title}</h1>
        {lang === "mn" && lesson.title_mn && <p className="mt-2 text-lg text-ink-soft">{lesson.title_mn}</p>}
        {(lesson.summary || lesson.summary_mn) && <p className="mt-3 text-lg text-ink-soft">{pick(lesson.summary, lesson.summary_mn)}</p>}
      </header>

      {isExam && (
        <div className="mb-4 rounded-2xl border border-sage-200 bg-sage-50 p-4 text-sm text-sage-900">
          {lesson.exercises.length > 1
            ? (lang === "mn" ? "Гурван хэсгийг бүгдийг нь илгээсний дараа дүн гарч, хариултаас тань хувийн суралцах төлөвлөгөө гарна."
                             : "Your result appears after you submit all three parts. Your answers then build a personal study plan.")
            : (lang === "mn" ? "Илгээсний дараа дүн гарч, хариултаас тань хувийн суралцах төлөвлөгөө гарна."
                             : "After you submit, you get your result and a personal study plan built from your answers.")}
          {prevExam && (
            <Link href={`/exam-results/${prevExam.id}`} className="mt-2 block font-semibold text-sage-700 hover:underline">
              {lang === "mn" ? `Сүүлийн дүн: ${Math.round(prevExam.overall)}% · төлөвлөгөөгөө харах →` : `Last result: ${Math.round(prevExam.overall)}% · see your plan →`}
            </Link>
          )}
        </div>
      )}

      {coached && <div className="mb-6"><BoroCoach skill={lesson.skill} lang={lang} /></div>}
      <div className="space-y-6">
        {lesson.content_blocks.filter((b) => !b.data?.collapsed).map((b) => <BlockView key={b.id} b={b} />)}
        {lesson.exercises.map((ex) => <ExerciseView key={ex.id} ex={ex} onResult={onResult} oneByOne={!isExam} boro={coached} bilingual={lesson.course_slug === "general-a0" || lesson.course_slug === "general-a1"} cd={ielts} />)}
        {lesson.content_blocks.filter((b) => b.data?.collapsed).map((b) => <BlockView key={b.id} b={b} />)}
      </div>

      {last && (last.exam_result_id || last.lesson_status === "completed" || isExam || last.needs_extra_practice) && (
        <div className={`sticky bottom-4 mt-6 rounded-3xl p-5 shadow-lg ${last.lesson_status === "completed" ? "bg-navy-800 text-white" : "bg-white border border-amber-200"}`}>
          {last.exam_result_id && (
            <div className={`mb-3 flex flex-wrap items-center justify-between gap-3 ${last.lesson_status === "completed" ? "" : "text-navy-900"}`}>
              <p className="font-semibold">{lang === "mn" ? "Шалгалтын дүн, суралцах төлөвлөгөө бэлэн боллоо." : "Your exam result and study plan are ready."}</p>
              <Link href={`/exam-results/${last.exam_result_id}`} className={last.lesson_status === "completed" ? "btn bg-white text-navy-800" : "btn-primary"}>
                {lang === "mn" ? "Дүн ба төлөвлөгөө" : "Result and plan"} →
              </Link>
            </div>
          )}
          {last.lesson_status === "completed" ? (
            <div className="flex flex-wrap items-center justify-between gap-3">
              <p className="font-display text-lg font-bold">{t("lesson.completed")} {last.lesson_score && `${Math.round(Number(last.lesson_score))}%`}</p>
              {last.next_lesson_id && <Link href={`/lesson/${last.next_lesson_id}`} className="btn bg-white text-navy-800">{t("lesson.nextLesson")} →</Link>}
              {last.level_up && (
                <div className="flex w-full flex-wrap items-center justify-between gap-3 border-t border-white/30 pt-3">
                  <p className="font-semibold">{lang === "mn" ? `Түвшин ахилаа! Та одоо ${last.level_up} түвшинд.` : `Level up! You are now ${last.level_up}.`}</p>
                  <Link href={`/learning/general-${last.level_up.toLowerCase()}`} className="btn bg-white text-navy-800">{lang === "mn" ? `${last.level_up} эхлэх` : `Start ${last.level_up}`} →</Link>
                </div>
              )}
            </div>
          ) : isExam && !last.exam_result_id ? (
            <p className="text-sm text-navy-900">{lang === "mn" ? "Хэсэг хадгалагдлаа. Үлдсэн хэсгүүдээ илгээнэ үү." : "Part saved. Submit the remaining parts to get your result."}</p>
          ) : last.needs_extra_practice && !last.exam_result_id ? (
            <p className="text-sm text-amber-900">{t("lesson.extraPractice", { p: lesson.pass_score })}</p>
          ) : null}
        </div>
      )}

      <nav className="mt-10 flex justify-between border-t border-slate-200 pt-5">
        {lesson.previous_lesson_id ? <Link href={`/lesson/${lesson.previous_lesson_id}`} className="btn-ghost">← {t("common.back")}</Link> : <span />}
        {lesson.next_lesson_id && completed && <Link href={`/lesson/${lesson.next_lesson_id}`} className="btn-primary">{t("lesson.nextLesson")} →</Link>}
      </nav>
    </LessonScreen>
  );
  return englishOnly ? <EnglishOnly>{body}</EnglishOnly> : body;
}
