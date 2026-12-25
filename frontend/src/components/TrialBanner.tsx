"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useState } from "react";
import { api } from "@/lib/api";
import { useI18n } from "@/lib/i18n";
import { useMe } from "@/lib/me";

export function formatDuration(seconds: number, lang: "mn" | "en") {
  const h = Math.floor(seconds / 3600);
  const m = Math.floor((seconds % 3600) / 60);
  return lang === "mn" ? `${h} цаг ${m} мин` : `${h}h ${m}m`;
}

export function TrialBanner() {
  const { me } = useMe();
  const { t, lang } = useI18n();
  const [left, setLeft] = useState(0);
  const pathname = usePathname();

  useEffect(() => {
    if (!me?.access.trial_ends_at) return;
    const end = new Date(me.access.trial_ends_at).getTime();
    const tick = () => setLeft(Math.max(0, Math.floor((end - Date.now()) / 1000)));
    tick();
    const id = window.setInterval(tick, 30_000);
    return () => window.clearInterval(id);
  }, [me?.access.trial_ends_at]);

  const [sent, setSent] = useState(false);
  if (me && me.email_enabled && !me.user.email_verified && me.access.state !== "admin" && me.access.state !== "subscribed") {
    const mn = lang === "mn";
    return (
      <div className="flex flex-wrap items-center justify-center gap-x-4 gap-y-1 bg-amber-soft px-4 py-2 text-center text-sm text-amber-900">
        <span className="font-medium">{mn ? `${me.user.email} хаяг руу баталгаажуулах холбоос илгээсэн. Имэйлээ баталгаажуулна уу. Үнэгүй хичээлээ баталгаажуулахгүйгээр ч үргэлжлүүлж болно.` : `We sent a verification link to ${me.user.email}. Please confirm your email. You can still open your free lessons meanwhile.`}</span>
        <button className="font-semibold underline underline-offset-2 disabled:opacity-60" disabled={sent}
          onClick={() => { api.post("/auth/resend-verification").then(() => setSent(true)).catch(() => setSent(false)); }}>
          {sent ? (mn ? "Илгээгдлээ" : "Sent") : mn ? "Дахин илгээх" : "Resend"}
        </button>
      </div>
    );
  }
  if (!me || me.access.state === "subscribed" || me.access.state === "admin") return null;
  if (pathname === "/membership") return null; // that page already says the same thing
  const expired = me.access.state === "expired" || left === 0;
  return (
    <div className={`flex flex-wrap items-center justify-center gap-x-4 gap-y-1 px-4 py-2 text-center text-sm ${
      expired ? "bg-amber-soft text-amber-900" : "bg-sage-50 text-sage-700"}`}>
      <span className="font-medium">{expired ? <><span className="sm:hidden">{t("trial.expiredShort")}</span><span className="hidden sm:inline">{t("trial.expired")}</span></> : t("trial.left", { t: formatDuration(left, lang) })}</span>
      <Link href="/membership" className="font-semibold underline underline-offset-2">{t("trial.subscribe")}</Link>
    </div>
  );
}
