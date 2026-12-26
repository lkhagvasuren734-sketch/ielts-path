"use client";

import { useI18n } from "@/lib/i18n";

const STOPS = ["A1", "A2", "B1", "B2", "C1"];

/** The road from A1 to the student's IELTS goal, with BORO standing at their current level. */
export function LevelRoad({ level, band, note }: { level: string | null; band: string | null; note: string }) {
  const { lang } = useI18n();
  const mn = lang === "mn";
  const levels = [...(level === "A0" ? ["A0"] : []), ...STOPS, ...(level === "C2" ? ["C2"] : [])];
  const here = level ? levels.indexOf(level) : -1;
  const stops = [...levels, "IELTS"];
  return (
    <section className="rounded-3xl bg-[#00245a] p-6 text-white sm:p-9">
      <div className="flex flex-wrap items-baseline justify-between gap-x-8 gap-y-2">
        <h2 className="text-2xl font-bold">{band ? (mn ? `IELTS ${band} хүртэлх зам` : `Your road to IELTS ${band}`) : (mn ? "IELTS хүртэлх зам" : "Your road to IELTS")}</h2>
        {note && <p className="text-ice-300">{note}</p>}
      </div>
      <ol className="relative mt-8 grid" style={{ gridTemplateColumns: `repeat(${stops.length}, minmax(0, 1fr))` }}>
        <li aria-hidden className="absolute inset-x-0 top-4 h-8 rounded-full bg-road" />
        <li aria-hidden className="absolute inset-x-4 top-[1.9rem] border-t-[3px] border-dashed border-white/60" />
        {stops.map((s, i) => (
          <li key={s} aria-current={i === here ? "step" : undefined} className="relative flex flex-col items-center gap-2.5 text-center">
            <span className="grid h-16 w-full place-items-center">
              {i === here ? (
                // eslint-disable-next-line @next/next/no-img-element
                <img src="/brand/boro-stern-1.webp" alt={mn ? "Та энд байна" : "You are here"} className="h-12 w-12 max-w-none rounded-full border-4 border-coral-500 object-cover sm:h-16 sm:w-16" />
              ) : <span className={`h-7 w-7 rounded-full border-4 border-white ${i < here ? "bg-sky-500" : "bg-[#00245a]"}`} />}
            </span>
            <span className="font-display text-sm font-bold sm:text-lg">{s}</span>
          </li>
        ))}
      </ol>
    </section>
  );
}
