"use client";

import Link from "next/link";
import { useEffect, useState, type ReactNode } from "react";
import { useI18n } from "@/lib/i18n";
import { Icon } from "./icons";

export function Logo({ className = "", href = "/" }: { className?: string; href?: string }) {
  return (
    <Link href={href} className={`flex items-center ${className}`} aria-label="IELTS Path home">
      {/* eslint-disable-next-line @next/next/no-img-element */}
      <img src="/logo.png" alt="IELTS Path" className="h-7 w-auto max-w-full object-contain object-left" />
    </Link>
  );
}

export function LanguageToggle({ compact = false }: { compact?: boolean }) {
  const { lang, setLang, locked } = useI18n();
  if (locked) return null; // B2+ students: English only
  return (
    <div className="inline-flex rounded-lg border border-slate-200 bg-white p-0.5 text-xs font-semibold" role="group" aria-label="Language">
      {(["mn", "en"] as const).map((l) => (
        <button key={l} type="button" onClick={() => setLang(l)} aria-pressed={lang === l}
          className={`min-h-8 rounded-md px-3 py-1 transition ${lang === l ? "bg-navy-800 text-white" : "text-slate-600 hover:bg-slate-100"}`}>
          {compact ? l.toUpperCase() : l === "mn" ? "Монгол" : "English"}
        </button>
      ))}
    </div>
  );
}

export function Spinner({ label }: { label?: string }) {
  const { t } = useI18n();
  const [slow, setSlow] = useState(false);
  useEffect(() => { const id = window.setTimeout(() => setSlow(true), 7000); return () => window.clearTimeout(id); }, []);
  return (
    <div className="px-4 py-16 text-center text-slate-500" role="status">
      <div className="flex items-center justify-center gap-3">
        <span className="h-5 w-5 animate-spin rounded-full border-2 border-navy-200 border-t-navy-700" />
        <span className="text-sm">{label ?? t("common.loading")}</span>
      </div>
      {slow && <p className="mt-3 text-sm">{t("load.slow")}</p>}
    </div>
  );
}

export function ProgressBar({ value, color = "bg-sky-500", label }: { value: number; color?: string; label?: string }) {
  const v = Math.max(0, Math.min(100, value));
  return (
    <div className="h-2 w-full overflow-hidden rounded-full bg-slate-100" role="progressbar" aria-valuenow={Math.round(v)}
      aria-valuemin={0} aria-valuemax={100} aria-label={label}>
      <div className={`h-full rounded-full ${color} transition-all`} style={{ width: `${v}%` }} />
    </div>
  );
}

export function PageHeader({ title, subtitle, action }: { title: string; subtitle?: string; action?: ReactNode }) {
  return (
    <div className="mb-6 flex flex-col gap-3 sm:flex-row sm:items-end sm:justify-between">
      <div>
        <h1 className="text-2xl font-bold tracking-tight text-navy-900 sm:text-3xl">{title}</h1>
        {subtitle && <p className="mt-1 text-sm text-slate-600">{subtitle}</p>}
      </div>
      {action}
    </div>
  );
}

export function ErrorNote({ message }: { message: string }) {
  return <div className="rounded-xl border border-red-200 bg-red-50 px-4 py-3 text-sm text-red-800" role="alert">{message}</div>;
}

/** Shown when a page's data did not arrive, so the student is not left looking at a spinner. */
export function LoadError({ onRetry }: { onRetry: () => void }) {
  const { t } = useI18n();
  return (
    <div className="mx-auto max-w-md px-4 py-14 text-center" role="alert">
      <p className="font-semibold text-navy-900">{t("load.failed")}</p>
      <p className="mt-1 text-sm text-slate-600">{t("load.failedHint")}</p>
      <button type="button" className="btn-primary mt-4" onClick={onRetry}>{t("load.retry")}</button>
    </div>
  );
}

/** A page or section that needs a membership: what it is for and where to get it, not an error. */
export function MemberGate({ text }: { text: string }) {
  const { t } = useI18n();
  return (
    <div className="card mx-auto max-w-lg p-6 text-center sm:p-8">
      <span className="mx-auto flex h-12 w-12 items-center justify-center rounded-full bg-sky-50 text-sky-700"><Icon name="lock" className="h-6 w-6" /></span>
      <p className="mt-3 text-lg font-semibold text-navy-900">{t("gate.title")}</p>
      <p className="mt-2 text-sm text-slate-600">{text}</p>
      <div className="mt-5 flex flex-wrap justify-center gap-2">
        <Link href="/membership" className="btn-primary">{t("gate.plans")}</Link>
        <Link href="/learning" className="btn-outline">{t("gate.free")}</Link>
      </div>
    </div>
  );
}

export const SKILL_STYLE: Record<string, { color: string; bg: string; icon: string }> = {
  grammar: { color: "text-navy-700", bg: "bg-navy-50", icon: "Aa" },
  vocabulary: { color: "text-violet-700", bg: "bg-violet-50", icon: "Ww" },
  reading: { color: "text-sky-700", bg: "bg-sky-50", icon: "📖" },
  writing: { color: "text-amber-700", bg: "bg-amber-50", icon: "✎" },
  listening: { color: "text-sage-700", bg: "bg-sage-50", icon: "🎧" },
  speaking: { color: "text-rose-700", bg: "bg-rose-50", icon: "🎙" },
};
