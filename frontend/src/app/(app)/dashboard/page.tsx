"use client";

import Link from "next/link";
import { useCallback, useEffect, useState } from "react";
import { DailyPlan } from "@/components/DailyPlan";
import { LevelRoad } from "@/components/LevelRoad";
import { SkillPriorities } from "@/components/SkillPriorities";
import { XpCard, type Gamification } from "@/components/XpCard";
import { LoadError, ProgressBar, Spinner } from "@/components/ui";
import { api } from "@/lib/api";
import { useI18n } from "@/lib/i18n";
import { useMe } from "@/lib/me";
import type { LessonSummary, RepeatedMistake } from "@/lib/types";

type Dashboard = {
  current_level: string | null; target_band: string | null; target_exam_date: string | null; placement_required: boolean;
  daily_goal_minutes: number; today_minutes: number; streak: number; longest_streak: number;
  course: { slug: string; title: string | null; title_mn: string | null };
  completed_lessons: number; remaining_lessons: number; total_lessons: number;
  skill_scores: Record<string, number | null>; weakest_skill: string | null;
  next_lesson: (LessonSummary & { module_title: string; module_title_mn: string | null; reason: string }) | null;
  vocabulary: { learning: number; mastered: number };
  gamification: Gamification;
  also_recommended: (LessonSummary & { reason: string })[];
  repeated_mistakes: RepeatedMistake[];
  reassessment_due: boolean;
  access: { state: string; subscription_expires_at: string | null; trial_ends_at: string | null };
};

export default function DashboardPage() {
  const { t, pick, lang } = useI18n();
  const { me } = useMe();
  const [d, setD] = useState<Dashboard | null>(null);
  const [failed, setFailed] = useState(false);
  const load = useCallback(() => { setFailed(false); api.get<Dashboard>("/dashboard").then(setD).catch(() => setFailed(true)); }, []);
  useEffect(load, [load]);
  if (failed) return <LoadError onRetry={load} />;
  if (!d || !me) return <Spinner />;
  const mn = lang === "mn";
  const firstName = me.user.full_name.split(" ")[0];
  const left = Math.max(0, d.daily_goal_minutes - d.today_minutes);
  const next = d.next_lesson;
  const why = next && ({
    extra_practice: mn ? "Энэ хичээлийг дахин давтах шаардлагатай." : "You didn't pass this one yet, so practise it again.",
    weak_skill: mn ? "Таны сул чадварыг хөгжүүлнэ." : "Chosen to strengthen your weakest skill.",
    next_in_course: mn ? "Сургалтын дараагийн алхам." : "The next step in your course.",
    exam_plan: mn ? "Түвшний шалгалтын хариунаас гаргасан төлөвлөгөөний дагуу." : "From the plan built from your level exam.",
  } as Record<string, string>)[next.reason];

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold tracking-tight text-navy-900 sm:text-4xl">{mn ? "Сайн байна уу" : "Welcome back"}, {firstName}</h1>
        <p className="mt-2 text-lg text-ink-soft">
          {left > 0 ? (mn ? `Өнөөдрийн зорилгоос ${left} минут үлдлээ.` : `${left} minutes left of today's goal.`)
            : (mn ? "Өнөөдрийн зорилгоо биелүүллээ." : "You reached today's goal.")}
        </p>
      </div>

      {d.placement_required && (
        <div className="panel flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
          <div>
            <h2 className="text-xl font-bold text-navy-900">{mn ? "Түвшин тогтоох шалгалтаа өгнө үү" : "Take your placement test"}</h2>
            <p className="mt-1 text-ink-soft">{mn ? "Дүрэм, бичих, сонсох. Ойролцоогоор 30 минут. Үр дүнгээр таны хувийн суралцах зам гарна." : "Grammar, writing and listening, about 30 minutes. Your personal learning path is built from the results."}</p>
          </div>
          <Link href="/level-test" className="btn-primary shrink-0 px-6 py-3 text-base">{mn ? "Эхлүүлэх" : "Start"}</Link>
        </div>
      )}

      {next && (
        <section aria-label={mn ? "Дараагийн хичээл" : "Next lesson"} className="relative overflow-hidden rounded-3xl bg-ice-200 lg:min-h-80">
          <div className="relative z-10 max-w-lg p-6 pb-0 sm:p-10 sm:pb-0 lg:pb-10">
            <h2 className="text-balance text-2xl font-bold leading-tight tracking-tight text-navy-900 sm:text-[2rem]">{pick(next.title, next.title_mn)}</h2>
            <p className="mt-3 text-lg leading-normal text-[#1d3d6e]">{pick(next.module_title, next.module_title_mn)}, {next.estimated_minutes} {mn ? "минут" : "minutes"}. {why}</p>
            <Link href={`/lesson/${next.id}`} className="btn-primary mt-6 px-8 py-3.5 text-lg">{t("common.continue")}</Link>
          </div>
          <div className="relative -mt-4 h-56 lg:absolute lg:inset-0 lg:mt-0 lg:h-auto">
            {/* eslint-disable-next-line @next/next/no-img-element */}
            <img src="/brand/steppe-2.webp" alt="" className="h-full w-full object-cover object-[88%_60%] max-lg:fade-top lg:object-[70%_70%]" />
          </div>
        </section>
      )}

      {/* Without a plan (it is for members) the skills take the full width */}
      <div className="flex flex-col gap-6 lg:flex-row lg:*:min-w-0 lg:*:flex-1">
        <DailyPlan />
        <SkillPriorities scores={d.skill_scores} />
      </div>

      <LevelRoad level={d.current_level} band={d.target_band}
        note={d.total_lessons > 0 ? (mn ? `${pick(d.course.title, d.course.title_mn)}: ${d.total_lessons} хичээлээс ${d.completed_lessons}-ыг дуусгасан` : `${pick(d.course.title, d.course.title_mn)}: ${d.completed_lessons} of ${d.total_lessons} lessons done`) : ""} />

      {(d.repeated_mistakes.length > 0 || d.reassessment_due) && (
        <div className={`grid gap-6 ${d.repeated_mistakes.length > 0 && d.reassessment_due ? "lg:grid-cols-2" : ""}`}>
          {d.repeated_mistakes.length > 0 && (
            <section className="panel flex flex-wrap items-center justify-between gap-4">
              <div className="min-w-0 flex-1 basis-56">
                <h2 className="text-xl font-bold text-navy-900">{mn ? "Давтагдсан алдаа" : "Repeated mistakes"}</h2>
                <p className="mt-1 text-ink-soft">{d.repeated_mistakes.map((m) => pick(m.title, m.title_mn)).join(", ")}</p>
              </div>
              <Link href="/review" className="btn bg-coral-100 text-base text-coral-800 hover:bg-[#ffd6cc]">{mn ? "Засах" : "Fix them"}</Link>
            </section>
          )}
          {d.reassessment_due && (
            <section className="panel flex flex-wrap items-center justify-between gap-4">
              <div className="min-w-0 flex-1 basis-56">
                <h2 className="text-xl font-bold text-navy-900">{mn ? "Дахин үнэлгээ өгөх цаг боллоо" : "Time to reassess"}</h2>
                <p className="mt-1 text-ink-soft">{mn ? "Шинэ үр дүнгээр таны зам шинэчлэгдэнэ." : "Your path updates with the new results."}</p>
              </div>
              <Link href="/level-test" className="btn-soft text-base">{mn ? "Эхлүүлэх" : "Start"}</Link>
            </section>
          )}
        </div>
      )}

      <div className="grid gap-6 lg:grid-cols-2">
        <section className="panel">
          <h2 className="text-xl font-bold text-navy-900">
            {d.streak > 0 ? (mn ? `${d.streak} өдөр дараалан суралцлаа` : `${d.streak} ${d.streak === 1 ? "day" : "days"} in a row`) : (mn ? "Өнөөдөр шинэ цуваагаа эхлүүл" : "Start a new streak today")}
          </h2>
          <p className="mb-2 mt-4 flex justify-between text-ink-soft"><span>{mn ? "Өнөөдөр" : "Today"}</span><span>{d.today_minutes} / {d.daily_goal_minutes} {t("common.minutes")}</span></p>
          <ProgressBar value={(d.today_minutes / Math.max(1, d.daily_goal_minutes)) * 100} label={mn ? "Өнөөдрийн ахиц" : "Today's progress"} />
          <p className="mt-6 text-ink-soft"><strong className="font-display text-xl text-navy-900">{d.vocabulary.mastered}</strong> {mn ? "үг эзэмшсэн" : "words mastered"}, <strong className="font-display text-xl text-navy-900">{d.vocabulary.learning}</strong> {mn ? "үг сурч байна" : "in progress"}</p>
        </section>
        {d.gamification && <XpCard g={d.gamification} />}
      </div>
    </div>
  );
}
