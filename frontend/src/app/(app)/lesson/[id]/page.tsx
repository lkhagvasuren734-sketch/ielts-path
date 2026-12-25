"use client";

import Link from "next/link";
import { useParams, useRouter } from "next/navigation";
import { useEffect, useState } from "react";
import { BoroCoach } from "@/components/lesson/BoroCoach";
import { BlockView } from "@/components/lesson/Blocks";
import { ExerciseView } from "@/components/lesson/ExerciseView";
import { useBoroPlace } from "@/components/boro/BoroChat";
import { ErrorNote, LoadError, MemberGate, SKILL_STYLE, Spinner } from "@/components/ui";
import { api, ApiError } from "@/lib/api";
import { ENGLISH_ONLY_COURSES, EnglishOnly, englishView, useI18n, type DictKey } from "@/lib/i18n";
import { usePageTitle } from "@/lib/title";
import type { ExamResultSummary, ExerciseResult, LessonDetail } from "@/lib/types";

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
  const [prevExam, setPrevExam] = useState<ExamResultSummary | null>(null);

  usePageTitle(lesson?.title);

  useEffect(() => {
    let active = true;
    setError(null);
    setLesson(null);
    setLast(null);
    setPrevExam(null);
    api.get<LessonDetail>(`/lessons/${id}`).then((value) => {
      if (active) setLesson(value);
    }).catch((e) => {
      if (active) setError(e);
    });
    return () => { active = false; };
  }, [id, tries]);
  const isExam = lesson?.slug === "level-exam";
  useBoroPlace(lesson && lesson.id === id ? (isExam ? "exam" : { lessonId: lesson.id, title: lesson.title, raised: !!last }) : null);
  useEffect(() => {
    if (!isExam || !lesson) return;
    api.get<ExamResultSummary[]>("/level-exams/results").then((rs) => setPrevExam(rs.find((r) => r.lesson_id === lesson.id) || null)).catch(() => {});
  }, [isExam, lesson, last?.exam_result_id]);

  if (error) {
    if (error.code === "subscription_required") return <div className="py-6"><MemberGate text={(lang === "mn" && error.messageMn) || error.message} /></div>;
    if (!(error instanceof ApiError) || error.status >= 500) return <LoadError onRetry={() => setTries(tries + 1)} />;
    const msg = (lang === "mn" && error.messageMn) || error.message;
    return (
      <div className="mx-auto max-w-xl space-y-4 py-10 text-center">
        <ErrorNote message={msg} />
        {error.code === "level_locked" && <Link href="/learning" className="btn-primary">{lang === "mn" ? "Сургалт руу буцах" : "Back to courses"}</Link>}
        {error.code === "placement_required" && <Link href="/level-test" className="btn-primary">{lang === "mn" ? "Шалгалт эхлүүлэх" : "Start placement test"}</Link>}
        <button className="btn-ghost" onClick={() => router.back()}>{t("common.back")}</button>
      </div>
    );
  }
  if (!lesson || lesson.id !== id) return <Spinner />;
  const style = SKILL_STYLE[lesson.skill];
  const completed = lesson.status === "completed" || last?.lesson_status === "completed";

  const ielts = lesson.course_slug === "ielts-academic";
  const body = (
    <div className={`mx-auto ${ielts ? "max-w-6xl" : "max-w-3xl"}`}>
      <Link href={`/learning/${lesson.course_slug}#${lesson.module_id}`} className="inline-block py-1 text-sm font-medium text-slate-600 hover:text-navy-800">← {pick(lesson.module_title, lesson.module_title_mn)}</Link>
      <header className="mt-3 mb-6">
        <div className="flex flex-wrap items-center gap-2">
          <span className={`chip ${style.bg} ${style.color}`}>{t(`nav.${lesson.skill}` as DictKey)}</span>
          <span className="text-xs text-slate-500">{lesson.estimated_minutes} {t("common.minutes")}</span>
          {completed && <span className="chip bg-sage-100 text-sage-700">✓ {lang === "mn" ? "Дууссан" : "Completed"}</span>}
        </div>
        <h1 className="mt-2 text-2xl font-bold tracking-tight text-navy-900 sm:text-3xl">{lesson.title}</h1>
        {lang === "mn" && lesson.title_mn && <p className="text-slate-500">{lesson.title_mn}</p>}
        {(lesson.summary || lesson.summary_mn) && <p className="mt-2 text-slate-600">{pick(lesson.summary, lesson.summary_mn)}</p>}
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

      {!isExam && !ielts && lesson.skill !== "listening" && (
        <BoroCoach key={lesson.id} skill={lesson.skill} result={last} lang={lang} />
      )}
      <div className="space-y-4">
        {lesson.content_blocks.filter((b) => !b.data?.collapsed).map((b) => <BlockView key={b.id} b={b} />)}
        {lesson.exercises.map((ex) => <ExerciseView key={ex.id} ex={ex} onResult={setLast} bilingual={lesson.course_slug === "general-a0" || lesson.course_slug === "general-a1"} cd={ielts} />)}
        {lesson.content_blocks.filter((b) => b.data?.collapsed).map((b) => <BlockView key={b.id} b={b} />)}
      </div>

      {last && (last.exam_result_id || last.lesson_status === "completed" || isExam || last.needs_extra_practice) && (
        <div className={`sticky bottom-20 mt-6 rounded-2xl p-4 shadow-lg lg:bottom-4 ${last.lesson_status === "completed" ? "bg-sage-600 text-white" : "bg-white border border-amber-200"}`}>
          {last.exam_result_id && (
            <div className={`mb-3 flex flex-wrap items-center justify-between gap-3 ${last.lesson_status === "completed" ? "" : "text-navy-900"}`}>
              <p className="font-semibold">{lang === "mn" ? "Шалгалтын дүн, суралцах төлөвлөгөө бэлэн боллоо." : "Your exam result and study plan are ready."}</p>
              <Link href={`/exam-results/${last.exam_result_id}`} className={last.lesson_status === "completed" ? "btn bg-white text-sage-700" : "btn-primary"}>
                {lang === "mn" ? "Дүн ба төлөвлөгөө" : "Result and plan"} →
              </Link>
            </div>
          )}
          {last.lesson_status === "completed" ? (
            <div className="flex flex-wrap items-center justify-between gap-3">
              <p className="font-semibold">🎉 {t("lesson.completed")} {last.lesson_score && `${Math.round(Number(last.lesson_score))}%`}</p>
              {last.next_lesson_id && <Link href={`/lesson/${last.next_lesson_id}`} className="btn bg-white text-sage-700">{t("lesson.nextLesson")} →</Link>}
              {last.level_up && (
                <div className="flex w-full flex-wrap items-center justify-between gap-3 border-t border-white/30 pt-3">
                  <p className="font-semibold">{lang === "mn" ? `Түвшин ахилаа! Та одоо ${last.level_up} түвшинд.` : `Level up! You are now ${last.level_up}.`}</p>
                  <Link href={`/learning/general-${last.level_up.toLowerCase()}`} className="btn bg-white text-sage-700">{lang === "mn" ? `${last.level_up} эхлэх` : `Start ${last.level_up}`} →</Link>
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
    </div>
  );
  return englishOnly ? <EnglishOnly>{body}</EnglishOnly> : body;
}
