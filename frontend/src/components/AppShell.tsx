"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useState, type ReactNode } from "react";
import { BoroChat } from "./boro/BoroChat";
import { Icon } from "./icons";
import { LanguageToggle, Logo } from "./ui";
import { TrialBanner } from "./TrialBanner";
import { formatDate } from "@/lib/dates";
import { useI18n, type DictKey } from "@/lib/i18n";
import { useMe } from "@/lib/me";
import { usePageTitle } from "@/lib/title";

const NAV: { href: string; key: DictKey; icon: string }[] = [
  { href: "/dashboard", key: "nav.dashboard", icon: "dashboard" },
  { href: "/learning", key: "nav.learning", icon: "learning" },
  { href: "/practical", key: "nav.practical", icon: "speaking" },
  { href: "/level-test", key: "nav.leveltest", icon: "progress" },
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

// Sidebar sections, as in the redesign: Learn / Skills / IELTS / My progress / Account.
const GROUPS: { en: string; mn: string; hrefs: string[] }[] = [
  { en: "Learn", mn: "Суралцах", hrefs: ["/dashboard", "/learning", "/practical", "/level-test"] },
  { en: "Skills", mn: "Чадвар", hrefs: ["/grammar", "/vocabulary", "/writing", "/listening", "/speaking"] },
  { en: "IELTS preparation", mn: "IELTS бэлтгэл", hrefs: ["/ielts", "/ielts-tests"] },
  { en: "My progress", mn: "Миний ахиц", hrefs: ["/progress", "/goal-plan", "/levels"] },
  { en: "Account", mn: "Бүртгэл", hrefs: ["/feedback", "/membership", "/profile", "/admin"] },
];
// Five tabs share a phone's width, so they use short names; the full names stay in the More menu and the sidebar.
const TABS: { href: string; key: DictKey; icon: string }[] = [
  { href: "/dashboard", key: "tab.dashboard", icon: "dashboard" },
  { href: "/learning", key: "tab.learning", icon: "learning" },
  { href: "/vocabulary", key: "tab.vocabulary", icon: "vocabulary" },
  { href: "/ielts", key: "tab.ielts", icon: "ielts" },
];
const MOBILE_PRIMARY = TABS.map((x) => x.href);
/** The menu item a page belongs to: a lesson or an exam result is part of My Learning, the IELTS course is IELTS Practice, and so on. */
function menuPath(pathname: string) {
  if (pathname === "/learning/ielts-academic") return "/ielts";
  if (/^\/(lesson|exam-results)\//.test(pathname)) return "/learning";
  if (pathname.startsWith("/placement")) return "/level-test";
  if (pathname === "/review") return "/progress";
  return pathname;
}
// The More menu covers the bottom bar, so it lists IELTS Practice again beside IELTS Tests: with only one of the two there, the other looks missing.
const inMoreMenu = (href: string) => !MOBILE_PRIMARY.includes(href) || href === "/ielts";

/** IELTS Path › section › page, like the path bar at the top of Render. Sub-pages (a lesson, a result) show their parent page. */
function Breadcrumb({ pathname }: { pathname: string }) {
  const { t, lang } = useI18n();
  const page = [...NAV, { href: "/admin", key: "nav.admin" as DictKey, icon: "admin" }]
    .filter((n) => pathname === n.href || pathname.startsWith(`${n.href}/`)).sort((a, b) => b.href.length - a.href.length)[0];
  const group = page ? GROUPS.find((g) => g.hrefs.includes(page.href)) : undefined;
  const parts = ["IELTS Path", group ? (lang === "mn" ? group.mn : group.en) : null, page ? t(page.key) : null].filter(Boolean) as string[];
  return (
    <nav aria-label="Breadcrumb" className="flex min-w-0 items-center gap-2 text-sm text-slate-500">
      {parts.map((p, i) => (
        <span key={p + i} className="flex items-center gap-2">
          {i > 0 && <span aria-hidden className="text-slate-300">›</span>}
          <span className={i === parts.length - 1 ? "truncate font-medium text-slate-800" : "truncate"}>{p}</span>
        </span>
      ))}
    </nav>
  );
}

export function AppShell({ children }: { children: ReactNode }) {
  const pathname = menuPath(usePathname());
  const { t, lang } = useI18n();
  const { me, logout } = useMe();
  const [moreOpen, setMoreOpen] = useState(false);
  useEffect(() => {
    if (!moreOpen) return;
    const k = (e: KeyboardEvent) => { if (e.key === "Escape") setMoreOpen(false); };
    window.addEventListener("keydown", k);
    return () => window.removeEventListener("keydown", k);
  }, [moreOpen]);
  const current = [...NAV].sort((a, b) => b.href.length - a.href.length).find((n) => pathname === n.href || pathname.startsWith(`${n.href}/`));
  usePageTitle(current ? t(current.key) : null);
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
                <p className="px-3 pb-1 font-mono text-[11px] font-medium uppercase tracking-[0.14em] text-slate-400">{lang === "mn" ? g.mn : g.en}</p>
                <div className="space-y-0.5">
                  {items.map((n) => (
                    <Link key={n.href} href={n.href} aria-current={isActive(n.href) ? "page" : undefined}
                      className={`relative flex items-center gap-3 rounded-lg px-3 py-2 text-sm font-medium transition ${
                        isActive(n.href) ? "bg-sky-50 text-navy-800 before:absolute before:inset-y-0 before:left-0 before:w-0.5 before:bg-sky-500" : "text-slate-600 hover:bg-slate-100 hover:text-navy-900"}`}>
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
              <button onClick={logout} className="shrink-0 rounded-lg px-2 py-2 text-xs font-semibold text-slate-500 hover:bg-slate-100 hover:text-navy-800">{t("auth.logout")}</button>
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
        <header className="sticky top-0 z-20 hidden items-center gap-4 border-b border-slate-200 bg-white/90 px-10 py-2.5 backdrop-blur lg:flex">
          <Breadcrumb pathname={pathname} />
          <span className="flex-1" />
          <span className="text-xs text-slate-500">{formatDate(new Date(), lang, { year: false, weekday: true })}</span>
          <LanguageToggle compact />
          <Link href="/profile" aria-label={t("nav.profile")} className="flex h-9 w-9 items-center justify-center rounded-full bg-sky-50 text-sm font-bold text-navy-800">{(me?.user.full_name || "A").trim().charAt(0).toUpperCase()}</Link>
        </header>
        <TrialBanner />
        <main className="mx-auto w-full max-w-7xl px-4 pb-28 pt-6 sm:px-6 lg:px-10 lg:pb-12 lg:pt-8">{children}</main>
      </div>

      {/* Mobile bottom nav */}
      <nav className="fixed inset-x-0 bottom-0 z-40 grid grid-cols-5 border-t border-slate-200 bg-white pb-[env(safe-area-inset-bottom)] lg:hidden" aria-label="Main">
        {TABS.map((n) => (
          <Link key={n.href} href={n.href} aria-current={isActive(n.href) ? "page" : undefined}
            className={`flex flex-col items-center gap-0.5 py-2 text-xs font-medium ${isActive(n.href) ? "text-sky-700" : "text-slate-600"}`}>
            <Icon name={n.icon} className="h-6 w-6" />
            <span className="truncate">{t(n.key)}</span>
          </Link>
        ))}
        <button onClick={() => setMoreOpen(true)} aria-expanded={moreOpen}
          className={`flex flex-col items-center gap-0.5 py-2 text-xs font-medium ${current && !MOBILE_PRIMARY.includes(current.href) ? "text-sky-700" : "text-slate-600"}`}>
          <Icon name="more" className="h-6 w-6" />
          {t("nav.more")}
        </button>
      </nav>

      <BoroChat />

      {moreOpen && (
        <div className="fixed inset-0 z-50 bg-navy-950/40 lg:hidden" onClick={() => setMoreOpen(false)}>
          <div className="absolute inset-x-0 bottom-0 max-h-[85dvh] overflow-y-auto rounded-t-3xl bg-white p-5 pb-[calc(1.25rem+env(safe-area-inset-bottom))]"
            onClick={(e) => e.stopPropagation()} role="dialog" aria-modal="true" aria-label={t("nav.more")}>
            <div className="relative mb-4 flex h-8 items-center justify-center">
              <button onClick={() => setMoreOpen(false)} aria-label={lang === "mn" ? "Хаах" : "Close"} className="absolute inset-x-0 inset-y-0 mx-auto flex w-24 items-center justify-center">
                <span className="h-1.5 w-10 rounded-full bg-slate-300" />
              </button>
              <button onClick={() => setMoreOpen(false)} aria-label={lang === "mn" ? "Хаах" : "Close"} className="absolute -top-1 right-0 flex h-10 w-10 items-center justify-center rounded-full bg-slate-100 text-lg leading-none text-slate-600">×</button>
            </div>
            <div className="grid grid-cols-3 gap-2">
              {nav.filter((n) => inMoreMenu(n.href)).map((n) => (
                <Link key={n.href} href={n.href} onClick={() => setMoreOpen(false)}
                  className={`flex flex-col items-center gap-1.5 rounded-2xl p-3 text-center text-xs font-medium ${isActive(n.href) ? "bg-sky-50 text-navy-800 ring-1 ring-sky-400" : "bg-slate-50 text-slate-700"}`}>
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
