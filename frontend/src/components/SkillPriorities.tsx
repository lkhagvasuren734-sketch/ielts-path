"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { api, ApiError } from "@/lib/api";
import { useI18n, type DictKey } from "@/lib/i18n";
import { SKILL_STYLE } from "./ui";

type Row = { skill: string; label_mn: string; score: number | null; status: "priority" | "developing" | "strong" | "unmeasured";
  priority: number | null; share: number; minutes: number };
type Profile = { measured: number; total: number; priorities: string[]; skills: Row[]; daily_minutes: number; balanced: boolean };

const BAR: Record<Row["status"], string> = { priority: "bg-rose-500", developing: "bg-amber-500", strong: "bg-sage-500", unmeasured: "bg-slate-300" };

export function SkillPriorities() {
  const { t, lang } = useI18n();
  const mn = lang === "mn";
  const [p, setP] = useState<Profile | null>(null);
  useEffect(() => {
    api.get<Profile>("/plan/profile").then(setP).catch((e) => { if (!(e instanceof ApiError)) throw e; });
  }, []);
  if (!p) return null;
  const name = (s: string) => t(`nav.${s}` as DictKey);
  const word: Record<Row["status"], string> = mn
    ? { priority: "Тэргүүлэх", developing: "Хөгжиж буй", strong: "Сайн", unmeasured: "Хэмжээгүй" }
    : { priority: "Priority", developing: "Developing", strong: "Strong", unmeasured: "Not measured" };

  return (
    <section className="card p-5">
      <h3 className="font-semibold text-navy-900">{mn ? "Таны суралцах тэргүүлэх чиглэл" : "Your learning priorities"}</h3>
      <p className="mt-1 text-sm text-slate-600">
        {p.priorities.length > 0
          ? (mn ? "Өдрийн төлөвлөгөөнд сул чадваруудад илүү их хугацаа, илүү олон даалгавар оноосон: " : "Your daily plan gives these skills more activities and more time: ")
          : (mn ? "Бүх чадвар тэнцвэртэй байна. Төлөвлөгөө бүх чадварыг жигд хөгжүүлнэ." : "Your skills are balanced, so the plan develops them evenly.")}
        {p.priorities.length > 0 && <strong className="text-navy-900">{p.priorities.map(name).join(" → ")}</strong>}
      </p>
      {p.measured < p.total && (
        <p className="mt-2 rounded-lg bg-amber-50 px-3 py-2 text-xs text-amber-800">
          {mn ? "Зарим чадварыг хараахан хэмжээгүй. Дасгал, шалгалт хийх тусам төлөвлөгөө илүү нарийвчлалтай болно. "
              : "Some skills are not measured yet. The plan sharpens as you practise and take tests. "}
          <Link href="/placement" className="font-semibold underline">{mn ? "Түвшин тогтоох" : "Take the placement test"}</Link>
        </p>
      )}
      <ul className="mt-4 space-y-2.5">
        {p.skills.map((r) => (
          <li key={r.skill} className="grid grid-cols-[5.5rem_1fr_auto] items-center gap-2 sm:grid-cols-[6.5rem_1fr_auto] sm:gap-3 text-sm">
            <span className={`font-medium ${SKILL_STYLE[r.skill]?.color ?? ""}`}>{name(r.skill)}</span>
            <div className="h-2.5 overflow-hidden rounded-full bg-slate-100" role="img" aria-label={`${name(r.skill)} ${r.score ?? "?"}%`}>
              <div className={`h-full rounded-full ${BAR[r.status]}`} style={{ width: `${r.score ?? 0}%` }} />
            </div>
            <span className="flex items-center gap-2 text-xs text-slate-600">
              <span className="w-9 text-right font-semibold text-slate-800">{r.score === null ? "–" : `${r.score}%`}</span>
              <span className="w-[5.25rem] whitespace-nowrap sm:w-24">{r.priority ? `#${r.priority} ${word.priority}` : word[r.status]}</span>
              <span className="hidden w-14 text-right sm:inline">~{r.minutes}′</span>
            </span>
          </li>
        ))}
      </ul>
      <p className="mt-3 text-xs text-slate-500">
        {mn ? `′ = өдөрт ойролцоогоор минут (${p.daily_minutes} минутын зорилгоос). Дасгал хийх тусам өөрчлөгдөнө.`
            : `′ = rough minutes a day out of your ${p.daily_minutes}-minute goal. It changes as your scores change.`}
      </p>
    </section>
  );
}
