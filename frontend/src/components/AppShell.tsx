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
  { href: "/grammar", key: "nav.grammar", icon: "grammar" },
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
const IELTS_PAGES = ["/ielts", "/ielts-tests"];

export function AppShell({ children }: { children: ReactNode }) {
  const pathname = usePathname();
  const { t } = useI18n();
  const { me, logout } = useMe();
  const [moreOpen, setMoreOpen] = useState(false);
  const isActive = (href: string) => pathname === href || pathname.startsWith(`${href}/`);
  const isAdmin = me?.user.role === "admin";
  const level = me?.profile?.current_level || me?.profile?.self_reported_level || null;
  // IELTS pages are for B2 and above; up to B1 learners (and learners without a level yet) follow the general-English path
  const hideIelts = !isAdmin && (!level || !["B2", "C1", "C2"].includes(level));
  const visible = hideIelts ? NAV.filter((n) => !IELTS_PAGES.includes(n.href)) : NAV;
  const nav = isAdmin ? [...visible, { href: "/admin", key: "nav.admin" as DictKey, icon: "admin" }] : visible;
  const MOBILE_PRIMARY = ["/dashboard", "/learning", "/vocabulary", hideIelts ? "/writing" : "/ielts"];

  return (
    <div className="min-h-dvh lg:flex">
      {/* Desktop sidebar */}
      <aside className="sticky top-0 hidden h-dvh w-64 shrink-0 flex-col border-r border-slate-200 bg-white px-4 py-5 lg:flex">
        <Logo className="px-2" />
        <nav className="mt-8 flex-1 space-y-0.5 overflow-y-auto" aria-label="Main">
          {nav.map((n) => (
            <Link key={n.href} href={n.href} aria-current={isActive(n.href) ? "page" : undefined}
              className={`flex items-center gap-3 rounded-xl px-3 py-2.5 text-sm font-medium transition ${
                isActive(n.href) ? "bg-navy-800 text-white" : "text-slate-600 hover:bg-slate-100 hover:text-navy-900"}`}>
              <Icon name={n.icon} className="h-5 w-5 shrink-0" />
              {t(n.key)}
            </Link>
          ))}
        </nav>
        <div className="mt-4 space-y-3 border-t border-slate-100 pt-4">
          <LanguageToggle />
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
          <Logo />
          <LanguageToggle compact />
        </header>
        <TrialBanner />
        <main className="mx-auto w-full max-w-6xl px-4 pb-28 pt-6 sm:px-6 lg:px-10 lg:pb-12 lg:pt-8">{children}</main>
      </div>

      {/* Mobile bottom nav */}
      <nav className="fixed inset-x-0 bottom-0 z-40 grid grid-cols-5 border-t border-slate-200 bg-white pb-[env(safe-area-inset-bottom)] lg:hidden" aria-label="Main">
        {visible.filter((n) => MOBILE_PRIMARY.includes(n.href)).map((n) => (
          <Link key={n.href} href={n.href} aria-current={isActive(n.href) ? "page" : undefined}
            className={`flex flex-col items-center gap-0.5 py-2 text-[11px] font-medium ${isActive(n.href) ? "text-navy-800" : "text-slate-500"}`}>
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
                  className={`flex flex-col items-center gap-1.5 rounded-2xl p-3 text-xs font-medium ${isActive(n.href) ? "bg-navy-800 text-white" : "bg-slate-50 text-slate-700"}`}>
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
