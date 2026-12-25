"use client";

import Link from "next/link";
import { useCallback, useEffect, useState } from "react";
import { DailyPlan } from "@/components/DailyPlan";
import { SkillPriorities } from "@/components/SkillPriorities";
import { XpCard, type Gamification } from "@/components/XpCard";
import { Icon } from "@/components/icons";
import { LoadError, ProgressBar, SKILL_STYLE, Spinner } from "@/components/ui";
import { api } from "@/lib/api";
import { useI18n, type DictKey } from "@/lib/i18n";
import { levelName } from "@/lib/levels";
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

const SKILLS = ["grammar", "writing", "listening", "speaking", "reading", "vocabulary"] as const;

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
  const goalPct = (d.today_minutes / d.daily_goal_minutes) * 100;
  const accessLabel = { subscribed: mn ? "Идэвхтэй гишүүн" : "Active member", trial: mn ? "Үнэгүй туршилт" : "Free trial",
    expired: mn ? "Байхгүй" : "None", admin: "Admin" }[d.access.state];

  return (
    <div className="space-y-6">
      <div>
        <p className="text-sm text-slate-500">{mn ? "Сайн байна уу" : "Welcome back"},</p>
        <h1 className="text-2xl font-bold tracking-tight text-navy-900 sm:text-3xl">{firstName} 👋</h1>
      </div>

      {d.placement_required && (
        <div className="card flex flex-col gap-3 border-navy-200 bg-navy-50 p-5 sm:flex-row sm:items-center sm:justify-between">
          <div>
            <p className="font-semibold text-navy-900">{mn ? "Түвшин тогтоох шалгалтаа өгнө үү" : "Take your placement test"}</p>
            <p className="text-sm text-navy-700">{mn ? "Дүрэм, бичих, сонсох — ~30 минут. Үр дүнгээр таны хувийн суралцах зам гарна." : "Grammar, writing, listening — about 30 minutes. Your personal learning path is built from the results."}</p>
          </div>
          <Link href="/level-test" className="btn-primary shrink-0">{mn ? "Эхлүүлэх" : "Start"}</Link>
        </div>
      )}

      <div className="grid gap-6 lg:grid-cols-[minmax(0,1fr)_20rem]">
        <div className="min-w-0 space-y-6">
      {/* Next recommended lesson */}
      {d.next_lesson && (
        <section className="card overflow-hidden">
          <div className="flex flex-col gap-4 bg-navy-800 p-6 text-white sm:flex-row sm:items-center sm:justify-between">
            <div>
              <p className="text-xs font-semibold uppercase tracking-wider text-sky-100">{mn ? "Таны дараагийн санал болгож буй хичээл" : "Your next recommended lesson"}</p>
              <h2 className="mt-1 text-xl font-bold">{pick(d.next_lesson.title, d.next_lesson.title_mn)}</h2>
              <p className="text-sm text-navy-200">{pick(d.next_lesson.module_title, d.next_lesson.module_title_mn)} · {d.next_lesson.estimated_minutes} {t("common.minutes")}</p>
              <p className="mt-2 text-xs text-sky-100">{{
                extra_practice: mn ? "Энэ хичээлийг дахин давтах шаардлагатай" : "Extra practice: you didn't pass this one yet",
                weak_skill: mn ? "Таны сул чадварыг хөгжүүлнэ" : "Chosen to strengthen your weakest skill",
                next_in_course: mn ? "Сургалтын дараагийн алхам" : "Next step in your course",
                exam_plan: mn ? "Түвшний шалгалтын хариунаас гаргасан төлөвлөгөөний дагуу" : "From the plan built from your level exam",
              }[d.next_lesson.reason] ?? ""}</p>
            </div>
            <Link href={`/lesson/${d.next_lesson.id}`} className="btn shrink-0 bg-white text-navy-800 hover:bg-sky-50">{t("common.continue")} →</Link>
          </div>
        </section>
      )}

      <SkillPriorities />
      <DailyPlan />

      {(d.repeated_mistakes.length > 0 || d.reassessment_due) && (
        <div className="grid gap-4 sm:grid-cols-2">
          {d.repeated_mistakes.length > 0 && (
            <Link href="/review" className="card flex items-center justify-between gap-3 border-amber-200 bg-amber-soft p-4">
              <span><span className="block font-semibold text-amber-900">{mn ? "Давтагдсан алдаагаа засах" : "Fix your repeated mistakes"}</span>
                <span className="text-sm text-amber-800">{d.repeated_mistakes.map((m) => pick(m.title, m.title_mn)).join(", ")}</span></span>
              <span className="text-amber-900">→</span>
            </Link>
          )}
          {d.reassessment_due && (
            <Link href="/level-test" className="card flex items-center justify-between gap-3 p-4">
              <span><span className="block font-semibold text-navy-900">{mn ? "Дахин үнэлгээ өгөх цаг боллоо" : "Time to reassess"}</span>
                <span className="text-sm text-slate-600">{mn ? "Шинэ үр дүнгээр таны зам шинэчлэгдэнэ." : "Your path updates with the new results."}</span></span>
              <span>→</span>
            </Link>
          )}
        </div>
      )}

      {/* With no scores yet, the priorities card above already says so */}
      {Object.values(d.skill_scores).some((v) => v !== null) && <section className="card p-5">
        <div className="mb-4 flex items-center justify-between">
          <h3 className="font-semibold text-navy-900">{mn ? "Чадварын түвшин" : "Skill profile"}</h3>
          {d.weakest_skill && <span className="chip bg-coral-100 text-coral-500">{mn ? "Сул тал" : "Focus"}: {t(`nav.${d.weakest_skill}` as DictKey)}</span>}
        </div>
        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {SKILLS.map((s) => {
            const v = d.skill_scores[s];
            return (
              <div key={s} className={`rounded-xl p-3 ${d.weakest_skill === s ? "bg-coral-100" : "bg-slate-50"}`}>
                <div className="mb-2 flex items-center justify-between text-sm">
                  <span className={`font-medium ${SKILL_STYLE[s].color}`}>{t(`nav.${s}` as DictKey)}</span>
                  <span className="font-semibold text-slate-700">{v === null ? "—" : `${Math.round(v)}%`}</span>
                </div>
                <ProgressBar value={v ?? 0} color={d.weakest_skill === s ? "bg-coral-500" : "bg-sky-500"} />
              </div>
            );
          })}
        </div>
      </section>}
        </div>
        <aside className="space-y-4">
          <section className="card p-5">
            <div className="flex items-center justify-between"><h3 className="font-bold text-navy-900">{mn ? "Өнөөдрийн ахиц" : "Today's progress"}</h3></div>
            <div className="mt-4 flex items-center gap-5">
              <svg viewBox="0 0 36 36" className="h-24 w-24 shrink-0 -rotate-90" aria-hidden>
                <circle cx="18" cy="18" r="15.5" fill="none" stroke="#e2e8f0" strokeWidth="3.5" />
                <circle cx="18" cy="18" r="15.5" fill="none" stroke="#1ea1ed" strokeWidth="3.5" strokeLinecap="round" strokeDasharray={`${Math.min(100, goalPct) * 0.974} 97.4`} />
              </svg>
              <div>
                <p className="text-3xl font-bold text-navy-900">{Math.min(100, Math.round(goalPct))}%</p>
                <p className="text-sm text-slate-500">{d.today_minutes} / {d.daily_goal_minutes} {t("common.minutes")}</p>
              </div>
            </div>
          </section>
      <div className="grid grid-cols-2 gap-3">
        <Stat label={mn ? "Одоогийн түвшин" : "Current level"} value={levelName(d.current_level, lang)} />
        <Stat label={mn ? "Зорилтот IELTS" : "Target IELTS band"} value={d.target_band ?? "—"} />
        <Stat label={mn ? "Суралцсан өдөр дараалан" : "Learning streak"} value={`${d.streak} ${mn ? "өдөр" : d.streak === 1 ? "day" : "days"}`} icon="flame" />
        <Stat label={mn ? "Гишүүнчлэл" : "Membership"} value={accessLabel ?? ""} href="/membership" />
      </div>

      {d.gamification && <XpCard g={d.gamification} />}

      <div className="space-y-4">
        <section className="card p-5">
          <h3 className="font-semibold text-navy-900">{pick(d.course.title, d.course.title_mn)}</h3>
          <p className="mt-3 text-3xl font-bold text-navy-900">{d.completed_lessons}<span className="text-base font-medium text-slate-500"> / {d.total_lessons} {mn ? "хичээл" : "lessons"}</span></p>
          <div className="mt-3"><ProgressBar value={d.total_lessons ? (d.completed_lessons / d.total_lessons) * 100 : 0} color="bg-sky-500" /></div>
          <p className="mt-2 text-xs text-slate-500">{d.remaining_lessons} {mn ? "хичээл үлдсэн" : "lessons remaining"}</p>
        </section>
        <section className="card p-5">
          <h3 className="font-semibold text-navy-900">{t("nav.vocabulary")}</h3>
          <p className="mt-3 text-3xl font-bold text-navy-900">{d.vocabulary.mastered}<span className="text-base font-medium text-slate-500"> {mn ? "эзэмшсэн" : "mastered"}</span></p>
          <p className="mt-2 text-xs text-slate-500">{d.vocabulary.learning} {mn ? "үг сурч байна" : "words in progress"}</p>
        </section>
      </div>

        </aside>
      </div>
    </div>
  );
}

function Stat({ label, value, icon, href }: { label: string; value: string; icon?: string; href?: string }) {
  const body = (
    <>
      <p className="text-xs font-medium text-slate-500">{label}</p>
      <p className="mt-1 flex items-center gap-1.5 break-words text-base font-bold leading-snug text-navy-900 sm:text-lg lg:text-base">
        {icon && <Icon name={icon} className="h-5 w-5 text-orange-500" />}{value}
      </p>
    </>
  );
  return href ? <Link href={href} className="card p-4 hover:shadow-md">{body}</Link> : <div className="card p-4">{body}</div>;
}
