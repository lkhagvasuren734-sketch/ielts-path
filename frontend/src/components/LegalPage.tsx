"use client";

import Link from "next/link";
import type { ReactNode } from "react";
import { LanguageToggle, Logo } from "./ui";
import { useI18n } from "@/lib/i18n";

export type LegalSection = { h: { en: string; mn: string }; p: { en: string; mn: string }[] };

export function LegalPage({ title, updated, sections, notice }: {
  title: { en: string; mn: string }; updated: string; sections: LegalSection[]; notice?: ReactNode;
}) {
  const { lang } = useI18n();
  return (
    <div className="mx-auto max-w-3xl px-5 py-8">
      <div className="flex items-center justify-between"><Logo /><LanguageToggle /></div>
      <h1 className="mt-10 text-3xl font-bold tracking-tight text-navy-900">{title[lang]}</h1>
      <p className="mt-1 text-sm text-slate-500">{lang === "mn" ? "Сүүлд шинэчилсэн" : "Last updated"}: {updated}</p>
      {notice}
      <div className="mt-8 space-y-8">
        {sections.map((s, i) => (
          <section key={i}>
            <h2 className="text-lg font-semibold text-navy-900">{i + 1}. {s.h[lang]}</h2>
            {s.p.map((p, j) => <p key={j} className="mt-2 text-sm leading-relaxed text-slate-700">{p[lang]}</p>)}
          </section>
        ))}
      </div>
      <p className="mt-12 flex gap-4 border-t border-slate-200 pt-6 text-sm">
        <Link href="/terms" className="text-sage-700 hover:underline">{lang === "mn" ? "Үйлчилгээний нөхцөл" : "Terms of Service"}</Link>
        <Link href="/privacy" className="text-sage-700 hover:underline">{lang === "mn" ? "Нууцлалын бодлого" : "Privacy Policy"}</Link>
        <Link href="/" className="ml-auto text-slate-500 hover:underline">{lang === "mn" ? "Нүүр" : "Home"}</Link>
      </p>
    </div>
  );
}
