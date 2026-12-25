"use client";

import { useI18n } from "@/lib/i18n";
import type { Bilingual } from "@/lib/types";

/** What the wrong answers have in common, and what got better since last time. Shows nothing when there is nothing certain to say. */
export function ExerciseSummary({ focus, improvement }: { focus?: Bilingual | null; improvement?: Bilingual | null }) {
  const { pick, lang } = useI18n();
  if (!focus && !improvement) return null;
  return (
    <div role="status" className="mt-4 space-y-2 text-sm">
      {improvement && <p className="rounded-xl bg-sage-50 px-4 py-3 font-medium text-sage-700">{pick(improvement.en, improvement.mn)}</p>}
      {focus && (
        <div className="rounded-xl bg-navy-50 px-4 py-3 text-navy-900">
          <p className="font-semibold">{lang === "mn" ? "Дараагийн удаа юуг шалгах вэ" : "What to check next time"}</p>
          <p className="mt-1 text-slate-700">{pick(focus.en, focus.mn)}</p>
        </div>
      )}
    </div>
  );
}
