"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useState, type ReactNode } from "react";
import { Icon } from "./icons";
import { LanguageToggle, Logo } from "./ui";
import { TrialBanner } from "./TrialBanner";
import { useI18n, type DictKey } from "@/lib/i18n";
import { useMe } from "@/lib/me";

const NAV: { href: string; key: DictKey; icon: string }[] = [
  { href: "/dashboard", key: "nav.dashboard", icon: "dashboard" },
  { href: "/learning", key: "nav.learning", icon: "learning" },
  { href: "/practical", key: "nav.practical", icon: "speaking" },
  { href: "/level-test", key: "nav.leveltest", icon: "progress" },
  { href: "/grammar", key: "nav.grammar", icon: "grammar" },
  { href: "/common-mistakes", key: "nav.mistakes", icon: "grammar" },
  { href: "/vocabulary", key: "nav.vocabulary", icon: "vocabulary" },
  { href: "/writing", key: "nav.writing", icon: "writing" },
  { href: "/listening", key: "nav.listening", icon: "listening" },
  { href: "/speaking", key: "nav.speaking", icon: "speaking" },
  { href: "/ielts", key: "nav.ielts", icon: "ielts" },
  { href: "/ielts-tests", key: "nav.ieltsTests", icon: "ielts" },
  { href: "/progress", key: "nav.progress", icon: "progress" },
  { href: "/goal-plan", key: "nav.goalPlan", icon: "dashboard" },
  { href: "/levels", key: "nav.levels", icon: "learning" },
  { href: "/feedback", key: "nav.feedback", icon: "bell" },
  { href: "/membership", key: "nav.membership", icon: "membership" },
  { href: "/profile", key: "nav.profile", icon: "profile" },
];

// Sidebar sections, as in the redesign: Learn / Skills / IELTS / My progress / Account.
const GROUPS: { en: string; mn: string; hrefs: string[] }[] = [
  { en: "Learn", mn: "Суралцах", hrefs: ["/dashboard", "/learning", "/practical", "/level-test"] },
  { en: "Skills", mn: "Чадвар", hrefs: ["/grammar", "/common-mistakes", "/vocabulary", "/writing", "/listening", "/speaking"] },
  { en: "IELTS preparation", mn: "IELTS бэлтгэл", hrefs: ["/ielts", "/ielts-tests"] },
  { en: "My progress", mn: "Миний ахиц", hrefs: ["/progress", "/goal-plan", "/levels"] },
  { en: "Account", mn: "Бүртгэл", hrefs: ["/feedback", "/membership", "/profile", "/admin"] },
];
const MOBILE_PRIMARY = ["/dashboard", "/learning", "/vocabulary", "/ielts"];

export function AppShell({ children }: { children: ReactNode }) {
  const pathname = usePathname();
  const { t, lang } = useI18n();
  const { me, logout } = useMe();
  const [moreOpen, setMoreOpen] = useState(false);
  const isActive = (href: string) => pathname === href || pathname.startsWith(`${href}/`);
  const nav = me?.user.role === "admin" ? [...NAV, { href: "/admin", key: "nav.admin" as DictKey, icon: "admin" }] : NAV;

  return (
    <div className="min-h-dvh lg:flex">
      {/* Desktop sidebar */}
      <aside className="sticky top-0 hidden h-dvh w-64 shrink-0 flex-col border-r border-slate-200 bg-white px-4 py-4 lg:flex">
        <Logo className="px-2 pb-1" href="/dashboard" />
        <nav className="mt-6 flex-1 space-y-4 overflow-y-auto pr-1" aria-label="Main">
          {GROUPS.map((g) => {
            const items = nav.filter((n) => g.hrefs.includes(n.href));
            if (!items.length) return null;
            return (
              <div key={g.en}>
                <p className="px-3 pb-1 text-[11px] font-bold uppercase tracking-wider text-slate-400">{lang === "mn" ? g.mn : g.en}</p>
                <div className="space-y-0.5">
                  {items.map((n) => (
                    <Link key={n.href} href={n.href} aria-current={isActive(n.href) ? "page" : undefined}
                      className={`relative flex items-center gap-3 rounded-lg px-3 py-2 text-sm font-medium transition ${
                        isActive(n.href) ? "bg-sky-50 text-navy-800 before:absolute before:inset-y-1.5 before:-left-1 before:w-1 before:rounded-full before:bg-sky-500" : "text-slate-600 hover:bg-slate-100 hover:text-navy-900"}`}>
                      <Icon name={n.icon} className={`h-5 w-5 shrink-0 ${isActive(n.href) ? "text-sky-600" : ""}`} />
                      {t(n.key)}
                    </Link>
                  ))}
                </div>
              </div>
            );
          })}
        </nav>
        <div className="mt-4 space-y-3 border-t border-slate-100 pt-4">
          {me && (
            <div className="flex items-center justify-between gap-2 px-1">
              <div className="min-w-0">
                <p className="truncate text-sm font-semibold text-slate-800">{me.user.full_name}</p>
                <p className="truncate text-xs text-slate-500">{me.user.email}</p>
              </div>
              <button onClick={logout} className="text-xs font-semibold text-slate-500 hover:text-navy-800">{t("auth.logout")}</button>
            </div>
          )}
        </div>
      </aside>

      <div className="min-w-0 flex-1">
        {/* Mobile top bar */}
        <header className="sticky top-0 z-30 flex items-center justify-between border-b border-slate-200 bg-white/90 px-4 py-3 backdrop-blur lg:hidden">
          <Logo href="/dashboard" />
          <LanguageToggle compact />
        </header>
        <header className="sticky top-0 z-20 hidden items-center justify-end gap-4 border-b border-slate-200 bg-white/90 px-10 py-2.5 backdrop-blur lg:flex">
          <span className="text-xs text-slate-500">{new Date().toLocaleDateString(lang === "mn" ? "mn-MN" : "en-GB", { weekday: "short", day: "numeric", month: "short" })}</span>
          <LanguageToggle compact />
          <Link href="/profile" aria-label="Profile" className="flex h-8 w-8 items-center justify-center rounded-full bg-sky-50 text-sm font-bold text-navy-800">{(me?.user.full_name || "A").trim().charAt(0).toUpperCase()}</Link>
        </header>
        <TrialBanner />
        <main className="mx-auto w-full max-w-6xl px-4 pb-28 pt-6 sm:px-6 lg:px-10 lg:pb-12 lg:pt-8">{children}</main>
      </div>

      {/* Mobile bottom nav */}
      <nav className="fixed inset-x-0 bottom-0 z-40 grid grid-cols-5 border-t border-slate-200 bg-white pb-[env(safe-area-inset-bottom)] lg:hidden" aria-label="Main">
        {NAV.filter((n) => MOBILE_PRIMARY.includes(n.href)).map((n) => (
          <Link key={n.href} href={n.href} aria-current={isActive(n.href) ? "page" : undefined}
            className={`flex flex-col items-center gap-0.5 py-2 text-[11px] font-medium ${isActive(n.href) ? "text-sky-600" : "text-slate-500"}`}>
            <Icon name={n.icon} className="h-6 w-6" />
            <span className="truncate">{t(n.key)}</span>
          </Link>
        ))}
        <button onClick={() => setMoreOpen(true)} className="flex flex-col items-center gap-0.5 py-2 text-[11px] font-medium text-slate-500">
          <Icon name="more" className="h-6 w-6" />
          {t("nav.more")}
        </button>
      </nav>

      {moreOpen && (
        <div className="fixed inset-0 z-50 bg-navy-950/40 lg:hidden" onClick={() => setMoreOpen(false)}>
          <div className="absolute inset-x-0 bottom-0 rounded-t-3xl bg-white p-5 pb-[calc(1.25rem+env(safe-area-inset-bottom))]"
            onClick={(e) => e.stopPropagation()} role="dialog" aria-label={t("nav.more")}>
            <div className="mx-auto mb-4 h-1.5 w-10 rounded-full bg-slate-200" />
            <div className="grid grid-cols-3 gap-2">
              {nav.filter((n) => !MOBILE_PRIMARY.includes(n.href)).map((n) => (
                <Link key={n.href} href={n.href} onClick={() => setMoreOpen(false)}
                  className={`flex flex-col items-center gap-1.5 rounded-2xl p-3 text-xs font-medium ${isActive(n.href) ? "bg-sky-50 text-navy-800 ring-1 ring-sky-400" : "bg-slate-50 text-slate-700"}`}>
                  <Icon name={n.icon} className="h-6 w-6" />
                  {t(n.key)}
                </Link>
              ))}
            </div>
            <button onClick={logout} className="btn-outline mt-4 w-full">{t("auth.logout")}</button>
          </div>
        </div>
      )}
    </div>
  );
}
