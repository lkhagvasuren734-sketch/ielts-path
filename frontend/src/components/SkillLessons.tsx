"use client";

import Link from "next/link";
import { Fragment, useEffect, useState } from "react";
import { Icon } from "./icons";
import { SubmissionHistory } from "./SubmissionHistory";
import { PageHeader, SKILL_STYLE, Spinner } from "./ui";
import { useMe } from "@/lib/me";
import { api } from "@/lib/api";
import { useI18n, type DictKey } from "@/lib/i18n";
import type { LessonSummary, Skill } from "@/lib/types";

type Item = LessonSummary & { course_slug: string; course_title: string; course_title_mn: string | null; track: string;
  module_title: string; module_title_mn: string | null };

export function SkillLessons({ skill, intro, introBasic, allLevels }: { skill: Skill; allLevels?: boolean; intro: { en: string; mn: string }; introBasic?: { en: string; mn: string } }) {
  const { t, pick } = useI18n();
  const { me } = useMe();
  const level = me ? (me.profile?.current_level || me.profile?.self_reported_level || "A1") : null;  // A1 is the default level when none is set
  // Up to B1 the pages talk about general English only; IELTS is mentioned from B2
  const text = introBasic && (!level || !["B2", "C1", "C2"].includes(level)) ? introBasic : intro;
  const [items, setItems] = useState<Item[] | null>(null);
  useEffect(() => { api.get<{ lessons: Item[] }>(`/skills/${skill}/lessons${allLevels ? "?all_levels=true" : ""}`).then((r) => setItems(r.lessons)); }, [skill, allLevels]);
  const [examId, setExamId] = useState<string | null>(null);
  useEffect(() => {
    if (!level) return;
    api.get<{ modules: { slug: string; lessons: { id: string }[] }[] }>(`/courses/general-${level.toLowerCase()}`)
      .then((c) => setExamId(c.modules.find((m) => m.slug === "level-exam")?.lessons[0]?.id ?? null)).catch(() => setExamId(null));
  }, [level]);
  const s = SKILL_STYLE[skill];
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
      {!items ? <Spinner /> : (
        <ul className="grid gap-3 sm:grid-cols-2">
          {items.map((l, i) => {
            const body = (
              <>
                <span className={`flex h-11 w-11 shrink-0 items-center justify-center rounded-2xl ${l.status === "completed" ? "bg-sage-500 text-white" : `${s.bg} ${s.color}`}`}>
                  <Icon name={l.status === "completed" ? "check" : l.locked ? "lock" : skill} className="h-5 w-5" />
                </span>
                <span className="min-w-0 flex-1">
                  <span className="block text-xs text-slate-500">{pick(l.course_title, l.course_title_mn)} · {pick(l.module_title, l.module_title_mn)}</span>
                  <span className="block font-semibold text-slate-800">{pick(l.title, l.title_mn)}</span>
                  <span className="block text-xs text-slate-500">
                    {l.locked && l.lock_reason ? t(`lesson.locked.${l.lock_reason}` as DictKey) : `${l.estimated_minutes} ${t("common.minutes")}${l.best_score ? ` · ${Math.round(Number(l.best_score))}%` : ""}`}
                  </span>
                </span>
              </>
            );
            return (
              <Fragment key={l.id}>
              {allLevels && (i === 0 || items[i - 1].course_slug !== l.course_slug) && (
                <li className="col-span-full mt-3 text-sm font-bold uppercase tracking-wide text-slate-600">{pick(l.course_title, l.course_title_mn)}</li>
              )}
              <li className="min-w-0">
                {l.locked
                  ? <div className="card flex items-center gap-4 p-4 opacity-70">{body}</div>
                  : <Link href={`/lesson/${l.id}`} className="card flex items-center gap-4 p-4 transition hover:shadow-md">{body}</Link>}
              </li>
              </Fragment>
            );
          })}
        </ul>
      )}
      {(skill === "writing" || skill === "speaking") && <SubmissionHistory kind={skill} />}
    </div>
  );
}
