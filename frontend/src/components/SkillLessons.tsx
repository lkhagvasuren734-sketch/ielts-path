"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { Icon } from "./icons";
import { SubmissionHistory } from "./SubmissionHistory";
import { PageHeader, SKILL_STYLE, Spinner } from "./ui";
import { useMe } from "@/lib/me";
import { api } from "@/lib/api";
import { useI18n, type DictKey } from "@/lib/i18n";
import type { LessonSummary, Skill } from "@/lib/types";

type Item = LessonSummary & { course_slug: string; course_title: string; course_title_mn: string | null; track: string;
  module_title: string; module_title_mn: string | null };

export function SkillLessons({ skill, intro, introBasic }: { skill: Skill; intro: { en: string; mn: string }; introBasic?: { en: string; mn: string } }) {
  const { t, pick } = useI18n();
  const { me } = useMe();
  const level = me?.profile?.current_level || me?.profile?.self_reported_level || null;
  // Up to B1 the pages talk about general English only; IELTS is mentioned from B2
  const text = introBasic && (!level || !["B2", "C1", "C2"].includes(level)) ? introBasic : intro;
  const [items, setItems] = useState<Item[] | null>(null);
  useEffect(() => { api.get<{ lessons: Item[] }>(`/skills/${skill}/lessons`).then((r) => setItems(r.lessons)); }, [skill]);
  const s = SKILL_STYLE[skill];
  return (
    <div>
      <PageHeader title={t(`nav.${skill}` as DictKey)} subtitle={pick(text.en, text.mn)} />
      {!items ? <Spinner /> : (
        <ul className="grid gap-3 sm:grid-cols-2">
          {items.map((l) => {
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
              <li key={l.id} className="min-w-0">
                {l.locked
                  ? <div className="card flex items-center gap-4 p-4 opacity-70">{body}</div>
                  : <Link href={`/lesson/${l.id}`} className="card flex items-center gap-4 p-4 transition hover:shadow-md">{body}</Link>}
              </li>
            );
          })}
        </ul>
      )}
      {(skill === "writing" || skill === "speaking") && <SubmissionHistory kind={skill} />}
    </div>
  );
}
