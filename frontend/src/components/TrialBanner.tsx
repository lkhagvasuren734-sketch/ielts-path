"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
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

  useEffect(() => {
    if (!me?.access.trial_ends_at) return;
    const end = new Date(me.access.trial_ends_at).getTime();
    const tick = () => setLeft(Math.max(0, Math.floor((end - Date.now()) / 1000)));
    tick();
    const id = window.setInterval(tick, 30_000);
    return () => window.clearInterval(id);
  }, [me?.access.trial_ends_at]);

  if (!me || me.access.state === "subscribed" || me.access.state === "admin") return null;
  const expired = me.access.state === "expired" || left === 0;
  return (
    <div className={`flex flex-wrap items-center justify-center gap-x-4 gap-y-1 px-4 py-2 text-center text-sm ${
      expired ? "bg-amber-soft text-amber-900" : "bg-sage-50 text-sage-700"}`}>
      <span className="font-medium">{expired ? t("trial.expired") : t("trial.left", { t: formatDuration(left, lang) })}</span>
      <Link href="/membership" className="font-semibold underline underline-offset-2">{t("trial.subscribe")}</Link>
    </div>
  );
}
