"use client";

import { useI18n } from "@/lib/i18n";
import { ProgressBar } from "./ui";

export type Gamification = {
  xp: number; level: number; level_start_xp: number; next_level_xp: number; level_progress: number;
  badges: { key: string; title_en: string; title_mn: string; earned: boolean; progress: number; target: number }[];
  badges_earned: number;
};

export function XpCard({ g }: { g: Gamification }) {
  const { lang } = useI18n();
  const mn = lang === "mn";
  return (
    <section className="card p-5" aria-label={mn ? "Түвшин ба тэмдэг" : "Level and badges"}>
      <div className="flex items-baseline justify-between">
        <h3 className="font-semibold text-navy-900">{mn ? `Түвшин ${g.level}` : `Level ${g.level}`}</h3>
        <span className="text-sm text-slate-600">{g.xp} XP</span>
      </div>
      <div className="mt-3">
        <ProgressBar value={g.level_progress * 100} label="XP" />
        <p className="mt-1 text-xs text-slate-500">
          {mn ? `Дараагийн түвшинд ${g.next_level_xp - g.xp} XP` : `${g.next_level_xp - g.xp} XP to level ${g.level + 1}`}
        </p>
      </div>
      <p className="mt-4 text-sm font-medium text-navy-900">
        {mn ? "Тэмдэг" : "Badges"} · {g.badges_earned}/{g.badges.length}
      </p>
      <ul className="mt-2 flex flex-wrap gap-2">
        {g.badges.map((b) => (
          <li key={b.key}
            title={`${mn ? b.title_mn : b.title_en} (${b.progress}/${b.target})`}
            className={`rounded-full px-3 py-1 text-xs font-medium ${b.earned ? "bg-sage-100 text-sage-700" : "bg-slate-100 text-slate-500"}`}>
            {b.earned ? "★ " : ""}{mn ? b.title_mn : b.title_en}
          </li>
        ))}
      </ul>
    </section>
  );
}
