"use client";

import Link from "next/link";
import type { ReactNode } from "react";
import { Logo } from "./ui";
import { useI18n } from "@/lib/i18n";

/** A full page for a wrong address or a crash, with a way back. */
export function Oops({ title, text, action }: { title: { en: string; mn: string }; text: { en: string; mn: string }; action?: ReactNode }) {
  const { pick } = useI18n();
  return (
    <main className="flex min-h-dvh flex-col items-center justify-center px-5 py-10 text-center">
      <Logo />
      <h1 className="mt-10 text-2xl font-bold text-navy-900 sm:text-3xl">{pick(title.en, title.mn)}</h1>
      <p className="mt-2 max-w-md text-slate-600">{pick(text.en, text.mn)}</p>
      <div className="mt-6 flex flex-wrap justify-center gap-3">
        {action}
        <Link href="/dashboard" className={action ? "btn-outline" : "btn-primary"}>{pick("Go to my lessons", "Хичээл рүүгээ очих")}</Link>
        <Link href="/" className="btn-ghost">{pick("Home page", "Нүүр хуудас")}</Link>
      </div>
    </main>
  );
}
