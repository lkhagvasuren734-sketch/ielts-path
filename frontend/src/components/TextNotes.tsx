"use client";

import { useI18n } from "@/lib/i18n";
import type { TextNote } from "@/lib/types";

/** Notes on the student's own sentences. Used when there is no AI feedback for the text. */
export function TextNotes({ notes }: { notes: TextNote[] }) {
  const { lang, pick } = useI18n();
  const mn = lang === "mn";
  const back = notes.find((n) => n.again); // said once, next to the first one: it is the most useful thing to check
  const groups = [
    { tone: "good", title: mn ? "Сайн болсон" : "What works", box: "bg-sage-50" },
    { tone: "fix", title: mn ? "Засах зүйлс" : "Change these", box: "bg-slate-50" },
    { tone: "tip", title: mn ? "Дараагийн алхам" : "Next step", box: "bg-navy-50" },
  ] as const;
  return (
    <div className="space-y-3 text-sm">
      {groups.map((g) => {
        const rows = notes.filter((n) => n.tone === g.tone);
        if (!rows.length) return null;
        return (
          <section key={g.tone}>
            <h4 className="mb-1.5 font-semibold text-navy-900">{g.title}</h4>
            <ul className="space-y-2">
              {rows.map((n) => (
                <li key={n.kind} className={`rounded-xl p-3 ${g.box}`}>
                  {n.quote && <p className="break-words text-slate-800" lang="en">“{n.quote}”{n.better && <> <span aria-hidden className="text-slate-400">→</span> <strong className="text-sage-700">{n.better}</strong></>}</p>}
                  <p className={n.quote ? "mt-1 text-slate-600" : "text-slate-700"}>{pick(n.en, n.mn)}
                    {n.count > 1 && ` ${mn ? `Энэ бичвэрт ${n.count} удаа гарсан.` : `It happens ${n.count} times in this text.`}`}</p>
                  {n === back && <p className="mt-1 font-medium text-amber-800">{mn ? "Өмнөх хариултад чинь ч ийм алдаа байсан. Илгээхийн өмнө үүнийг эхэлж шалгаарай." : "This was in your previous answer too. Check it first, before you send the next one."}</p>}
                </li>
              ))}
            </ul>
          </section>
        );
      })}
    </div>
  );
}
