"use client";

import Link from "next/link";
import { useI18n } from "@/lib/i18n";

export function InDevelopment({ en, mn }: { en: string; mn: string }) {
  const { pick, lang } = useI18n();
  return (
    <div className="card mx-auto max-w-lg p-8 text-center">
      <p className="text-4xl" aria-hidden>🛠</p>
      <p className="mt-3 font-semibold text-navy-900">{pick(en, mn)}</p>
      <Link href="/dashboard" className="btn-outline mt-5">{lang === "mn" ? "Хянах самбар руу" : "Back to dashboard"}</Link>
    </div>
  );
}
