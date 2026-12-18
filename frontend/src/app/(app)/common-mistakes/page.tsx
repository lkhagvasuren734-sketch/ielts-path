"use client";

import { PageHeader } from "@/components/ui";
import { useI18n } from "@/lib/i18n";
import { MISTAKE_GROUPS } from "@/lib/commonMistakes";

export default function CommonMistakesPage() {
  const { lang } = useI18n();
  const mn = lang === "mn";
  return (
    <div className="space-y-8">
      <PageHeader
        title={mn ? "Монгол хэлтэнд түгээмэл алдаа" : "Common mistakes for Mongolian speakers"}
        subtitle={mn ? "Яагаад ийм алдаа гардгийг Монгол тайлбартай нь харна уу." : "Why these mistakes happen, explained in Mongolian."}
      />
      {MISTAKE_GROUPS.map((g) => (
        <section key={g.id} className="card overflow-hidden">
          <h2 className="border-b border-[#e0e7f0] bg-navy-50/60 px-5 py-3 text-lg font-bold text-navy-900">{mn ? g.mn : g.en}</h2>
          <div className="hidden grid-cols-[1fr_1fr_1.6fr] gap-4 px-5 py-2 text-xs font-bold uppercase tracking-wide text-slate-500 md:grid">
            <span>{mn ? "Буруу" : "Incorrect"}</span>
            <span>{mn ? "Зөв" : "Correct"}</span>
            <span>{mn ? "Монгол тайлбар" : "Explanation (Mongolian)"}</span>
          </div>
          <ul className="divide-y divide-slate-100">
            {g.items.map((m) => (
              <li key={m.wrong} className="grid gap-1 px-5 py-3.5 text-sm md:grid-cols-[1fr_1fr_1.6fr] md:gap-4">
                <p className="font-medium text-coral-500 line-through decoration-coral-500/40">{m.wrong}</p>
                <p className="font-semibold text-sage-700">{m.right}</p>
                <p className="leading-relaxed text-slate-700">{m.mn}</p>
              </li>
            ))}
          </ul>
        </section>
      ))}
    </div>
  );
}
