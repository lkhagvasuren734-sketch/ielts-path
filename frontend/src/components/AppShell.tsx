"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useRef, useState, type ReactNode } from "react";
import { Icon } from "./icons";
import { LanguageToggle, Logo } from "./ui";
import { TrialBanner } from "./TrialBanner";
import { useI18n, type DictKey } from "@/lib/i18n";
import { useMe } from "@/lib/me";
import { usePageTitle } from "@/lib/title";

type Page = { href: string; key: DictKey };
type Section = { en: string; mn: string; icon: string; pages: Page[] };

// Five things to choose from. Each opens its first page; the section's other pages are listed under it (sidebar) or above the page (phone).
const SECTIONS: Section[] = [
  { en: "Today", mn: "Өнөөдөр", icon: "dashboard", pages: [{ href: "/dashboard", key: "nav.dashboard" }] },
  { en: "Lessons", mn: "Хичээл", icon: "learning", pages: [
    { href: "/learning", key: "nav.learning" }, { href: "/practical", key: "nav.practical" }, { href: "/level-test", key: "nav.leveltest" }] },
  { en: "Skills", mn: "Чадвар", icon: "skills", pages: [
    { href: "/grammar", key: "nav.grammar" }, { href: "/vocabulary", key: "nav.vocabulary" }, { href: "/writing", key: "nav.writing" },
    { href: "/listening", key: "nav.listening" }, { href: "/speaking", key: "nav.speaking" }] },
  { en: "IELTS", mn: "IELTS", icon: "ielts", pages: [{ href: "/ielts", key: "nav.ielts" }, { href: "/ielts-tests", key: "nav.ieltsTests" }] },
  { en: "Progress", mn: "Ахиц", icon: "flag", pages: [
    { href: "/progress", key: "nav.progress" }, { href: "/goal-plan", key: "nav.goalPlan" }, { href: "/levels", key: "nav.levels" }] },
];
const ACCOUNT: Page[] = [{ href: "/membership", key: "nav.membership" }, { href: "/profile", key: "nav.profile" }, { href: "/feedback", key: "nav.feedback" }];
const ADMIN: Page = { href: "/admin", key: "nav.admin" };

/** The menu item a page belongs to: a lesson or an exam result is part of My Learning, the IELTS course is IELTS Practice, and so on. */
function menuPath(pathname: string) {
  if (pathname === "/learning/ielts-academic") return "/ielts";
  if (/^\/(lesson|exam-results)\//.test(pathname)) return "/learning";
  if (pathname.startsWith("/placement")) return "/level-test";
  if (pathname === "/review") return "/progress";
  return pathname;
}

export function AppShell({ children }: { children: ReactNode }) {
  const rawPath = usePathname();
  const pathname = menuPath(rawPath);
  const { t, lang } = useI18n();
  const { me, logout } = useMe();
  const [menuOpen, setMenuOpen] = useState(false);
  // On phones the row of section pages scrolls sideways: keep the current page's button in view
  const pills = useRef<HTMLElement>(null);
  useEffect(() => {
    const row = pills.current;
    const here = row?.querySelector<HTMLElement>("[aria-current]");
    if (row && here) row.scrollLeft += here.getBoundingClientRect().left - row.getBoundingClientRect().left - 16;
  }, [pathname, lang]);
  useEffect(() => {
    if (!menuOpen) return;
    const k = (e: KeyboardEvent) => { if (e.key === "Escape") setMenuOpen(false); };
    window.addEventListener("keydown", k);
    return () => window.removeEventListener("keydown", k);
  }, [menuOpen]);
  const isActive = (href: string) => pathname === href || pathname.startsWith(`${href}/`);
  const account = me?.user.role === "admin" ? [...ACCOUNT, ADMIN] : ACCOUNT;
  const current = [...SECTIONS.flatMap((s) => s.pages), ...account].find((p) => isActive(p.href));
  usePageTitle(current ? t(current.key) : null);
  const section = SECTIONS.find((s) => s.pages.some((p) => p === current));
  const name = (s: Section) => (lang === "mn" ? s.mn : s.en);
  const initial = (me?.user.full_name || "A").trim().charAt(0).toUpperCase();

  // A lesson fills the screen, with its own bar and a way out (see the lesson page).
  if (rawPath.startsWith("/lesson/")) return <div className="min-h-dvh"><TrialBanner />{children}</div>;

  return (
    <div className="min-h-dvh lg:flex">
      {/* Desktop sidebar */}
      <aside className="sticky top-0 hidden h-dvh w-60 shrink-0 flex-col overflow-y-auto bg-white px-4 py-7 lg:flex">
        <Logo className="px-3" href="/dashboard" />
        <nav className="mt-9 space-y-1" aria-label={lang === "mn" ? "Үндсэн цэс" : "Main"}>
          {SECTIONS.map((s) => {
            const open = s === section;
            return (
              <div key={s.en}>
                <Link href={s.pages[0].href} aria-current={open && s.pages.length === 1 ? "page" : undefined}
                  className={`flex items-center gap-3 rounded-xl px-3 py-3 transition ${open ? "bg-ice-100 font-semibold text-navy-800" : "font-medium text-ink-soft hover:bg-ice-50 hover:text-navy-900"}`}>
                  <Icon name={s.icon} className="h-6 w-6 shrink-0" />{name(s)}
                </Link>
                {open && s.pages.length > 1 && (
                  <div className="mb-2 mt-1 space-y-0.5 pl-12">
                    {s.pages.map((p) => (
                      <Link key={p.href} href={p.href} aria-current={p === current ? "page" : undefined}
                        className={`block rounded-lg px-3 py-2 text-[15px] ${p === current ? "font-semibold text-navy-800" : "text-ink-soft hover:bg-ice-50 hover:text-navy-900"}`}>{t(p.key)}</Link>
                    ))}
                  </div>
                )}
              </div>
            );
          })}
        </nav>
        <div className="mt-auto pt-8">
          {account.map((p) => (
            <Link key={p.href} href={p.href} aria-current={p === current ? "page" : undefined}
              className={`block rounded-lg px-3 py-2 text-[15px] ${p === current ? "bg-ice-100 font-semibold text-navy-800" : "text-ink-soft hover:bg-ice-50 hover:text-navy-900"}`}>{t(p.key)}</Link>
          ))}
          {me && <p className="mt-4 truncate px-3 text-sm font-semibold text-navy-900" title={me.user.email}>{me.user.full_name}</p>}
          <div className="mt-2 flex items-center justify-between gap-2 pl-3">
            <LanguageToggle compact />
            <button type="button" onClick={logout} className="rounded-lg px-2 py-2 text-sm font-medium text-ink-soft hover:bg-ice-50 hover:text-navy-900">{t("auth.logout")}</button>
          </div>
        </div>
      </aside>

      <div className="min-w-0 flex-1">
        <header className="sticky top-0 z-30 flex items-center justify-between gap-3 bg-white px-4 py-2.5 lg:hidden">
          <Logo href="/dashboard" className="min-w-0" />
          <div className="flex shrink-0 items-center gap-2">
            <LanguageToggle compact />
            <button type="button" onClick={() => setMenuOpen(true)} aria-expanded={menuOpen} aria-label={lang === "mn" ? "Бүртгэл ба бүх хуудас" : "Account and all pages"}
              className="grid h-11 w-11 place-items-center rounded-full bg-ice-100 font-display font-bold text-navy-800">{initial}</button>
          </div>
        </header>
        <TrialBanner />
        {section && section.pages.length > 1 && (
          <nav ref={pills} aria-label={name(section)} className="flex gap-2 overflow-x-auto px-4 pt-4 [scrollbar-width:none] sm:px-6 lg:hidden">
            {section.pages.map((p) => (
              <Link key={p.href} href={p.href} aria-current={p === current ? "page" : undefined}
                className={`shrink-0 whitespace-nowrap rounded-full px-4 py-2.5 text-sm font-semibold ${p === current ? "bg-navy-800 text-white" : "bg-white text-navy-800"}`}>{t(p.key)}</Link>
            ))}
          </nav>
        )}
        <main className="mx-auto w-full max-w-6xl px-4 pb-28 pt-6 sm:px-6 lg:px-10 lg:pb-14 lg:pt-10">{children}</main>
      </div>

      {/* Phone tab bar */}
      <nav className="fixed inset-x-0 bottom-0 z-40 grid grid-cols-5 border-t border-[#dce6f2] bg-white pb-[env(safe-area-inset-bottom)] lg:hidden" aria-label={lang === "mn" ? "Үндсэн цэс" : "Main"}>
        {SECTIONS.map((s) => (
          <Link key={s.en} href={s.pages[0].href} aria-current={s === section ? "page" : undefined}
            className={`flex flex-col items-center gap-0.5 py-2 text-[13px] ${s === section ? "font-semibold text-navy-800" : "font-medium text-ink-soft"}`}>
            <span className={`rounded-full px-3 py-0.5 ${s === section ? "bg-ice-100" : ""}`}><Icon name={s.icon} className="h-6 w-6" /></span>
            {name(s)}
          </Link>
        ))}
      </nav>

      {menuOpen && (
        <div className="fixed inset-0 z-50 bg-navy-950/40 lg:hidden" onClick={() => setMenuOpen(false)}>
          <div className="absolute inset-x-0 bottom-0 max-h-[85dvh] overflow-y-auto rounded-t-3xl bg-white p-5 pb-[calc(1.25rem+env(safe-area-inset-bottom))]"
            onClick={(e) => e.stopPropagation()} role="dialog" aria-modal="true" aria-label={lang === "mn" ? "Бүртгэл ба бүх хуудас" : "Account and all pages"}>
            <div className="flex items-start justify-between gap-3">
              <div className="min-w-0"><p className="truncate font-display text-lg font-bold text-navy-900">{me?.user.full_name}</p><p className="truncate text-sm text-ink-soft">{me?.user.email}</p></div>
              <button type="button" autoFocus onClick={() => setMenuOpen(false)} aria-label={lang === "mn" ? "Хаах" : "Close"} className="grid h-11 w-11 shrink-0 place-items-center rounded-full bg-ice-100 text-navy-800"><Icon name="close" /></button>
            </div>
            <div className="mt-4 grid gap-2">
              {account.map((p) => (
                <Link key={p.href} href={p.href} onClick={() => setMenuOpen(false)} aria-current={p === current ? "page" : undefined}
                  className="rounded-xl bg-ice-50 px-4 py-3 font-semibold text-navy-900">{t(p.key)}</Link>
              ))}
            </div>
            {SECTIONS.filter((s) => s.pages.length > 1).map((s) => (
              <div key={s.en} className="mt-5">
                <p className="font-display font-bold text-navy-900">{name(s)}</p>
                <div className="mt-2 flex flex-wrap gap-2">
                  {s.pages.map((p) => (
                    <Link key={p.href} href={p.href} onClick={() => setMenuOpen(false)} aria-current={p === current ? "page" : undefined}
                      className={`rounded-full px-4 py-2.5 text-sm font-medium ${p === current ? "bg-navy-800 text-white" : "bg-ice-100 text-navy-800"}`}>{t(p.key)}</Link>
                  ))}
                </div>
              </div>
            ))}
            <button type="button" onClick={logout} className="btn-outline mt-6 w-full">{t("auth.logout")}</button>
          </div>
        </div>
      )}
    </div>
  );
}
