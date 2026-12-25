"use client";

import Link from "next/link";
import { useCallback, useEffect, useState } from "react";
import { Icon } from "./icons";
import { SubmissionHistory } from "./SubmissionHistory";
import { LoadError, PageHeader, SKILL_STYLE, Spinner } from "./ui";
import { useMe } from "@/lib/me";
import { api } from "@/lib/api";
import { useI18n, type DictKey } from "@/lib/i18n";
import type { LessonSummary, Skill } from "@/lib/types";

type Item = LessonSummary & { course_slug: string; course_title: string; course_title_mn: string | null; track: string;
  module_title: string; module_title_mn: string | null };

const FIRST = 8; // lessons shown per level before "Show all"

export function SkillLessons({ skill, intro, introBasic, allLevels }: { skill: Skill; allLevels?: boolean; intro: { en: string; mn: string }; introBasic?: { en: string; mn: string } }) {
  const { t, pick } = useI18n();
  const { me } = useMe();
  const level = me ? (me.profile?.current_level || me.profile?.self_reported_level || "A1") : null;  // A1 is the default level when none is set
  // Up to B1 the pages talk about general English only; IELTS is mentioned from B2
  const text = introBasic && (!level || !["B2", "C1", "C2"].includes(level)) ? introBasic : intro;
  const [items, setItems] = useState<Item[] | null>(null);
  const [failed, setFailed] = useState(false);
  const [open, setOpen] = useState<Record<string, boolean>>({}); // levels the student opened or closed
  const [all, setAll] = useState<Record<string, boolean>>({}); // levels shown in full
  const load = useCallback(() => {
    setFailed(false);
    api.get<{ lessons: Item[] }>(`/skills/${skill}/lessons${allLevels ? "?all_levels=true" : ""}`).then((r) => setItems(r.lessons)).catch(() => setFailed(true));
  }, [skill, allLevels]);
  useEffect(load, [load]);
  const [examId, setExamId] = useState<string | null>(null);
  useEffect(() => {
    if (!level) return;
    api.get<{ modules: { slug: string; lessons: { id: string }[] }[] }>(`/courses/general-${level.toLowerCase()}`)
      .then((c) => setExamId(c.modules.find((m) => m.slug === "level-exam")?.lessons[0]?.id ?? null)).catch(() => setExamId(null));
  }, [level]);
  const s = SKILL_STYLE[skill];
  const groups: { slug: string; lessons: Item[] }[] = [];
  for (const l of items ?? []) {
    const g = groups.find((x) => x.slug === l.course_slug);
    if (g) g.lessons.push(l); else groups.push({ slug: l.course_slug, lessons: [l] });
  }
  const mine = `general-${(level ?? "").toLowerCase()}`;
  const openFirst = groups.some((g) => g.slug === mine) ? mine : groups[0]?.slug;

  const row = (l: Item) => {
    const title = pick(l.title, l.title_mn), unit = pick(l.module_title, l.module_title_mn);
    const pay = l.locked && l.lock_reason === "subscription_required";
    const body = (
      <>
        <span className={`flex h-9 w-9 shrink-0 items-center justify-center rounded-xl ${l.status === "completed" ? "bg-sage-500 text-white" : l.locked ? "bg-slate-100 text-slate-500" : `${s.bg} ${s.color}`}`}>
          <Icon name={l.status === "completed" ? "check" : l.locked ? "lock" : skill} className="h-5 w-5" />
        </span>
        <span className="min-w-0 flex-1">
          <span className="line-clamp-2 text-sm font-semibold text-slate-800">{title}</span>
          {!title.includes(unit) && <span className="block truncate text-xs text-slate-500">{unit}</span>}
          <span className="block text-xs text-slate-500">
            {l.locked && l.lock_reason ? t(`lesson.locked.${l.lock_reason}` as DictKey) : `${l.estimated_minutes} ${t("common.minutes")}${l.best_score ? ` · ${Math.round(Number(l.best_score))}%` : ""}`}
          </span>
        </span>
      </>
    );
    const box = "flex h-full items-center gap-3 rounded-xl border p-3";
    return (
      <li key={l.id} className="min-w-0">
        {l.locked && !pay ? <div className={`${box} border-slate-100 bg-slate-50/50 opacity-80`}>{body}</div>
          : <Link href={pay ? "/membership" : `/lesson/${l.id}`} className={`${box} transition ${pay ? "border-slate-100 bg-slate-50/50 opacity-80 hover:opacity-100" : "border-slate-200 hover:border-navy-300 hover:shadow-sm"}`}>{body}</Link>}
      </li>
    );
  };
  return (
    <div>
      <PageHeader title={t(`nav.${skill}` as DictKey)} subtitle={pick(text.en, text.mn)} />
      {level && (
        <p className="mb-4 rounded-xl bg-sage-50 px-4 py-3 text-sm text-sage-700">
          {allLevels
            ? pick("Listening lessons for every level are listed below. Higher levels unlock when you pass the level-up exam.",
                   "Түвшин бүрийн сонсох хичээлүүд доор жагсаалтаар харагдана. Түвшин ахих шалгалт өгснөөр дараагийн түвшин нээгдэнэ.")
            : pick("These lessons are for your current level and the levels before it. To move up a level, take the level-up exam.",
                "Энд таны одоогийн болон өмнөх түвшний хичээлүүд харагдаж байна. Түвшин ахих шалгалт өгснөөр түвшнөө ахиулах боломжтой.")}
        </p>
      )}
      {level && (
        <Link href={examId ? `/lesson/${examId}` : `/learning/general-${level.toLowerCase()}`} className="card mb-5 flex items-center gap-4 p-5 ring-2 ring-sage-400 transition hover:shadow-md">
          <span className="flex h-11 w-11 shrink-0 items-center justify-center rounded-2xl bg-sage-500 text-white"><Icon name="check" className="h-5 w-5" /></span>
          <span className="min-w-0 flex-1">
            <span className="block font-semibold text-slate-800">{pick("Level-up exam", "Түвшин ахих шалгалт")}</span>
            <span className="block text-sm text-slate-500">{pick("Pass it to open the next level.", "Тэнцвэл дараагийн түвшин нээгдэнэ.")} {level} →</span>
          </span>
        </Link>
      )}
      {failed ? <LoadError onRetry={load} /> : !items ? <Spinner /> : (
        <div className="space-y-3">
          {groups.map((g) => {
            const done = g.lessons.filter((l) => l.status === "completed").length;
            const isOpen = open[g.slug] ?? g.slug === openFirst;
            // Long lists start with the lessons up to and just after the student's next one.
            const next = g.lessons.findIndex((l) => l.status !== "completed" && !l.locked);
            const first = Math.max(FIRST, next + 4);
            const shown = all[g.slug] || g.lessons.length <= first + 2 ? g.lessons : g.lessons.slice(0, first);
            return (
              <section key={g.slug} className="card">
                <h2>
                  <button type="button" aria-expanded={isOpen} aria-controls={`${g.slug}-list`} onClick={() => setOpen({ ...open, [g.slug]: !isOpen })}
                    className="flex w-full items-center justify-between gap-3 p-4 text-left hover:bg-slate-50 sm:px-5">
                    <span className="min-w-0 font-semibold text-navy-900">{pick(g.lessons[0].course_title, g.lessons[0].course_title_mn)}</span>
                    <span className="flex shrink-0 items-center gap-2">
                      <span className="chip bg-slate-100 text-slate-600">{done}/{g.lessons.length}</span>
                      <Icon name="chevron" className={`h-5 w-5 text-slate-500 transition-transform ${isOpen ? "rotate-180" : ""}`} />
                    </span>
                  </button>
                </h2>
                <div id={`${g.slug}-list`} hidden={!isOpen} className="px-4 pb-4 sm:px-5 sm:pb-5">
                  <ul className="grid gap-2 sm:grid-cols-2">{shown.map(row)}</ul>
                  {shown.length < g.lessons.length && (
                    <button type="button" className="btn-outline mt-3 w-full sm:w-auto" onClick={() => setAll({ ...all, [g.slug]: true })}>
                      {pick(`Show all ${g.lessons.length} lessons`, `Бүх ${g.lessons.length} хичээлийг харах`)}
                    </button>
                  )}
                </div>
              </section>
            );
          })}
        </div>
      )}
      {(skill === "writing" || skill === "speaking") && <SubmissionHistory kind={skill} />}
    </div>
  );
}
