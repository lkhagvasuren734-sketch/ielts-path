"use client";

import { useEffect, useState } from "react";
import { PageHeader, Spinner } from "@/components/ui";
import { formatDuration } from "@/components/TrialBanner";
import { api } from "@/lib/api";
import { useI18n } from "@/lib/i18n";

type Plan = { id: string; code: string; name_en: string; name_mn: string; price_mnt: number; duration_days: number; trial_hours: number };
type Status = {
  access: { state: string; trial_seconds_left: number; subscription_expires_at: string | null; trial_ends_at: string | null };
  payments_enabled: boolean; sandbox: boolean;
  subscriptions: { id: string; status: string; starts_at: string | null; expires_at: string | null; price_paid_mnt: number | null }[];
};

export default function MembershipPage() {
  const { t, lang, pick } = useI18n();
  const mn = lang === "mn";
  const [plans, setPlans] = useState<Plan[] | null>(null);
  const [status, setStatus] = useState<Status | null>(null);
  useEffect(() => {
    api.get<Plan[]>("/billing/plans").then(setPlans);
    api.get<Status>("/billing/status").then(setStatus);
  }, []);
  if (!plans || !status) return <Spinner />;
  const fmt = (d: string | null) => (d ? new Date(d).toLocaleDateString(mn ? "mn-MN" : "en-GB", { dateStyle: "medium" }) : "—");
  const a = status.access;

  return (
    <div className="mx-auto max-w-3xl">
      <PageHeader title={t("nav.membership")} />
      <section className="card mb-6 p-5">
        <p className="text-sm text-slate-500">{mn ? "Одоогийн төлөв" : "Current status"}</p>
        <p className="mt-1 text-xl font-bold text-navy-900">
          {a.state === "subscribed" && (mn ? `Идэвхтэй · ${fmt(a.subscription_expires_at)} хүртэл` : `Active until ${fmt(a.subscription_expires_at)}`)}
          {a.state === "trial" && (mn ? `Үнэгүй туршилт · ${formatDuration(a.trial_seconds_left, lang)} үлдсэн` : `Free trial · ${formatDuration(a.trial_seconds_left, lang)} left`)}
          {a.state === "expired" && (mn ? "Гишүүнчлэлгүй" : "No active membership")}
          {a.state === "admin" && "Administrator"}
        </p>
        {a.state === "expired" && <p className="mt-1 text-sm text-slate-600">{t("trial.expired")}</p>}
      </section>

      {plans.map((p) => (
        <section key={p.id} className="card overflow-hidden">
          <div className="bg-navy-900 p-6 text-white">
            <h2 className="text-lg font-semibold">{pick(p.name_en, p.name_mn)}</h2>
            <p className="mt-2 text-4xl font-bold">{p.price_mnt.toLocaleString("en-US")} <span className="text-lg font-medium text-navy-200">MNT</span></p>
          </div>
          <dl className="grid grid-cols-2 gap-4 p-6 sm:grid-cols-4">
            {[[mn ? "Үнэ" : "Price", `${p.price_mnt.toLocaleString("en-US")} ₮`], [mn ? "Хугацаа" : "Duration", mn ? `${p.duration_days} хоног` : `${p.duration_days} days`],
              [mn ? "Сунгалт" : "Renewal", mn ? "Сар бүр (гараар)" : "Monthly (manual)"], [mn ? "Туршилт" : "Trial", mn ? `${p.trial_hours} цаг` : `${p.trial_hours} hours`]].map(([k, v]) => (
              <div key={k}><dt className="text-xs text-slate-500">{k}</dt><dd className="font-semibold text-navy-900">{v}</dd></div>
            ))}
          </dl>
          <div className="border-t border-slate-100 p-6">
            {status.payments_enabled ? (
              <p className="text-sm text-slate-600">{mn ? "Төлбөрийн хэсэг удахгүй нээгдэнэ." : "Checkout is coming in the next release."}</p>
            ) : (
              <div className="rounded-xl bg-amber-soft px-4 py-3 text-sm text-amber-900">
                {mn ? "Онлайн төлбөр (QPay) нь худалдаачийн гэрээ баталгаажсаны дараа нээгдэнэ. Таны данснаас хэзээ ч автоматаар төлбөр хасагдахгүй."
                    : "Online payment (QPay) opens once the merchant account is approved. You will never be charged automatically."}
              </div>
            )}
          </div>
        </section>
      ))}

      {status.subscriptions.length > 0 && (
        <section className="card mt-6 p-5">
          <h3 className="mb-3 font-semibold text-navy-900">{mn ? "Гишүүнчлэлийн түүх" : "Membership history"}</h3>
          <ul className="divide-y divide-slate-100 text-sm">
            {status.subscriptions.map((s) => (
              <li key={s.id} className="flex justify-between py-2"><span>{fmt(s.starts_at)} – {fmt(s.expires_at)}</span><span className="capitalize">{s.status}</span></li>
            ))}
          </ul>
        </section>
      )}
    </div>
  );
}
