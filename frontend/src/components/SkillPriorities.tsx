"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { api, ApiError } from "@/lib/api";
import { useI18n, type DictKey } from "@/lib/i18n";

type Row = { skill: string; label_mn: string; score: number | null; status: "priority" | "developing" | "strong" | "unmeasured";
  priority: number | null; share: number; minutes: number };
type Profile = { measured: number; total: number; priorities: string[]; skills: Row[]; daily_minutes: number; balanced: boolean };

// Skills with a page of their own to practise on. Reading is practised inside the lessons.
const PRACTICE: Record<string, string> = { grammar: "/grammar", vocabulary: "/vocabulary", writing: "/writing", listening: "/listening", speaking: "/speaking" };

/** The student's skills, weakest first. Study minutes come from the plan; without one, the dashboard's own scores are shown. */
export function SkillPriorities({ scores }: { scores: Record<string, number | null> }) {
  const { t, lang } = useI18n();
  const mn = lang === "mn";
  const [p, setP] = useState<Profile | null>(null);
  useEffect(() => {
    api.get<Profile>("/plan/profile").then(setP).catch((e) => { if (!(e instanceof ApiError)) throw e; });
  }, []);
  const rows: { skill: string; score: number | null; minutes?: number }[] = p ? p.skills : Object.entries(scores).map(([skill, score]) => ({ skill, score }));
  const sorted = [...rows].sort((a, b) => (a.score ?? 101) - (b.score ?? 101));
  const name = (s: string) => t(`nav.${s}` as DictKey);
  // With every skill level there is no weak one to point at.
  const weakest = p?.balanced ? undefined : sorted.find((r) => r.score !== null)?.skill;
  const unmeasured = rows.some((r) => r.score === null);
  if (!rows.length) return null;

  return (
    <section className="panel flex flex-col">
      <h2 className="text-2xl font-bold text-navy-900">{mn ? "Таны чадвар" : "Your skills"}</h2>
      <ul className="mt-5 space-y-4">
        {sorted.map((r) => {
          const weak = r.skill === weakest;
          return (
            <li key={r.skill}>
              <div className={`flex items-baseline justify-between gap-3 text-navy-900 ${weak ? "font-semibold" : ""}`}>
                <span>{name(r.skill)}</span>
                <span className="flex items-baseline gap-3">
                  {!!r.minutes && <span className="text-sm font-normal text-ink-soft">{mn ? `өдөрт ~${r.minutes} мин` : `~${r.minutes} min a day`}</span>}
                  {r.score === null ? <span className="text-sm text-ink-soft">{mn ? "Хэмжээгүй" : "Not measured"}</span> : `${Math.round(r.score)}%`}
                </span>
              </div>
              <div className="mt-1.5 h-2 overflow-hidden rounded-full bg-[#e1e8f1]" aria-hidden>
                <div className={`h-full rounded-full ${weak ? "bg-coral-500" : "bg-sky-500"}`} style={{ width: `${r.score ?? 0}%` }} />
              </div>
            </li>
          );
        })}
      </ul>
      {unmeasured && (
        <p className="mt-5 text-sm text-ink-soft">
          {mn ? "Дасгал, шалгалт хийх тусам төлөвлөгөө илүү нарийвчлалтай болно. " : "The plan sharpens as you practise and take tests. "}
          <Link href="/placement" className="font-semibold text-sky-700 underline underline-offset-2">{mn ? "Түвшин тогтоох" : "Take the placement test"}</Link>
        </p>
      )}
      {weakest && PRACTICE[weakest] && (
        <Link href={PRACTICE[weakest]} className="btn mt-6 self-start bg-coral-100 text-base text-coral-800 hover:bg-[#ffd6cc]">{mn ? `${name(weakest)} чадвараа ахиулах` : `Improve your ${name(weakest).toLowerCase()}`}</Link>
      )}
    </section>
  );
}
