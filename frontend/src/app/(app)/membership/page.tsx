"use client";

import Link from "next/link";
import { useCallback, useEffect, useRef, useState } from "react";
import { BankTransfer } from "@/components/BankTransfer";
import { Checkout } from "@/components/Checkout";
import { LoadError, PageHeader, Spinner } from "@/components/ui";
import { formatDuration } from "@/components/TrialBanner";
import { api } from "@/lib/api";
import { formatDate } from "@/lib/dates";
import { useI18n } from "@/lib/i18n";
import { useMe } from "@/lib/me";

type Upgrade = { plan_code: string; from_plan_code: string; price_mnt: number; full_price_mnt: number; days_left: number };
type Plan = { months?: number; list_price_mnt?: number | null; discount_percent?: number; scopes?: string[]; info_en?: string | null; info_mn?: string | null; id: string; code: string; name_en: string; name_mn: string; price_mnt: number; duration_days: number; trial_hours: number };
type Pay = { id: string; status: string; amount_mnt: number; created_at: string; paid_at: string | null; sandbox: boolean; receipt_id: string | null };
type Status = {
  access: { state: string; trial_seconds_left: number; subscription_expires_at: string | null; trial_ends_at: string | null };
  payments_enabled: boolean; sandbox: boolean; pending_payment_id: string | null; pending_payment_method: string | null;
  methods: { qpay: boolean; bank_transfer: boolean };
  subscriptions: { id: string; plan_code: string; plan_name_en: string; plan_name_mn: string; status: string; starts_at: string | null; expires_at: string | null; price_paid_mnt: number | null }[];
};

export default function MembershipPage() {
  const { t, lang, pick } = useI18n();
  const mn = lang === "mn";
  const [plans, setPlans] = useState<Plan[] | null>(null);
  const [selected, setSelected] = useState<string | null>(null);
  const [upgrades, setUpgrades] = useState<Upgrade[]>([]);
  const [useUpgrade, setUseUpgrade] = useState(false);
  async function freeUpgrade(code: string) {
    await api.post(`/billing/upgrades/${code}/free`, {});
    setUpgrades(await api.get<Upgrade[]>("/billing/upgrades"));
    load();
  }
  const [status, setStatus] = useState<Status | null>(null);
  const [history, setHistory] = useState<Pay[]>([]);
  const { reload } = useMe();
  const [method, setMethod] = useState<"qpay" | "bank_transfer" | null>(null);
  const [autoPay, setAutoPay] = useState(false); // show the QR code without pressing the pay button
  const invoices = useRef(new Map<string, string>()); // QPay invoices opened on this page, by plan
  const [failed, setFailed] = useState(false);
  const load = useCallback(() => {
    api.get<Status>("/billing/status").then(setStatus).catch(() => setFailed(true));
    api.get<Pay[]>("/billing/payments").then(setHistory).catch(() => undefined);
  }, []);
  useEffect(() => {
    Promise.all([api.get<Plan[]>("/billing/plans"), api.get<Upgrade[]>("/billing/upgrades").catch(() => [] as Upgrade[])]).then(([ps, ups]) => {
      // Links from the home page and the IELTS pages open this page with a plan already chosen.
      const params = new URLSearchParams(window.location.search);
      const want = params.get("plan");
      if (want && ps.some((p) => p.code === want)) {
        setSelected(want);
        // Someone who can move up to this plan for less picks that offer first, instead of a full-price invoice.
        if (params.get("pay") && !ups.some((u) => u.plan_code === want)) { setAutoPay(true); setMethod("qpay"); }
        // Reloading the page after paying must not open a new invoice.
        if (params.get("pay")) window.history.replaceState(null, "", `/membership?plan=${encodeURIComponent(want)}`);
      }
      setUpgrades(ups);
      setPlans(ps);
    }).catch(() => setFailed(true));
    load();
  }, [load]);
  const onPaid = useCallback(() => {
    load();
    api.get<Upgrade[]>("/billing/upgrades").then(setUpgrades).catch(() => undefined);
    void reload();
  }, [load, reload]);
  if (failed && (!plans || !status)) return <LoadError onRetry={() => window.location.reload()} />;
  if (!plans || !status) return <Spinner />;
  const fmt = (d: string | null) => (d ? formatDate(d, lang) : "—");
  const a = status.access;
  const available = (["qpay", "bank_transfer"] as const).filter((m) => status.methods[m]);
  const chosen = method && available.includes(method) ? method : (status.pending_payment_method && available.includes(status.pending_payment_method as "qpay")
    ? (status.pending_payment_method as "qpay" | "bank_transfer") : available[0]);
  const activeUntil = (code: string) => status.subscriptions.filter((s) => s.plan_code === code && s.status === "active" && s.expires_at && new Date(s.expires_at) > new Date())
    .map((s) => s.expires_at as string).sort((x, y) => Date.parse(y) - Date.parse(x))[0];
  // Choosing a plan or the QPay tab shows the QR code, except where it could make someone pay too much:
  // a plan they already have, or one they can move up to for less.
  const showsQr = (code: string) => !activeUntil(code) && !upgrades.some((u) => u.plan_code === code);
  const resume = (m: string) => (status.pending_payment_method === m ? status.pending_payment_id : null);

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

      {upgrades.length > 0 && (
        <section className="mb-6 rounded-2xl border border-sage-200 bg-sage-50 p-5">
          <h2 className="font-semibold text-sage-800">{mn ? "Түвшин ахиулах" : "Move up a level"}</h2>
          <p className="mt-1 text-sm text-sage-800">{mn ? "Идэвхтэй багцаа дараагийн түвшин рүү ахиулахдаа зөвхөн үнийн зөрүүг төлнө. Үлдсэн хоног шинэ түвшин дээр хэвээр үргэлжилнэ." : "Pay only the price difference. The days you have left carry over to the new level."}</p>
          <div className="mt-3 flex flex-wrap gap-2">
            {upgrades.map((u) => (
              <button key={u.plan_code} onClick={() => (u.price_mnt === 0 ? freeUpgrade(u.plan_code) : (setSelected(u.plan_code), setUseUpgrade(true), setAutoPay(true)))}
                className="rounded-xl border border-sage-300 bg-white px-4 py-2 text-left text-sm">
                <b>{u.from_plan_code.toUpperCase()} → {u.plan_code.toUpperCase()}</b> · {u.price_mnt === 0 ? (mn ? "Үнэгүй шилжих" : "Free switch") : `${u.price_mnt.toLocaleString("en-US")} ₮`}
                <span className="ml-2 text-xs text-slate-500">{mn ? `${u.days_left} хоног үлдсэн` : `${u.days_left} days left`}</span>
              </button>
            ))}
          </div>
        </section>
      )}
      <h2 className="mb-3 text-lg font-semibold text-navy-900">{mn ? "Багцаа сонгох" : "Choose a plan"}</h2>
      <div className="mb-6 grid grid-cols-2 gap-3 sm:grid-cols-4">
        {plans.map((p) => (
          <button key={p.id} onClick={() => { setSelected(p.code); setUseUpgrade(false); setAutoPay(showsQr(p.code)); }} aria-pressed={(selected ?? plans[0].code) === p.code}
            className={`rounded-2xl border p-4 text-left transition ${(selected ?? plans[0].code) === p.code ? "border-navy-800 bg-navy-800 text-white" : "border-slate-200 bg-white hover:border-navy-300"}`}>
            <div className="font-semibold">{pick(p.name_en, p.name_mn)}</div>
            {p.list_price_mnt && <div className="text-xs line-through opacity-70">{p.list_price_mnt.toLocaleString("en-US")} ₮ · −{p.discount_percent}%</div>}
            <div className="mt-1 text-lg font-bold">{p.price_mnt.toLocaleString("en-US")} ₮</div>
            <div className="text-xs opacity-70">{p.months && p.months > 1 ? (mn ? `${p.months} сар` : `${p.months} months`) : mn ? `${p.duration_days} хоног` : `${p.duration_days} days`}</div>
          </button>
        ))}
      </div>
      {plans.filter((p) => p.code === (selected ?? plans[0].code)).map((p) => (
        <section key={p.id} className="card overflow-hidden">
          <div className="bg-navy-900 p-6 text-white">
            <h2 className="text-lg font-semibold">{pick(p.name_en, p.name_mn)}</h2>
            {(() => { const up = useUpgrade ? upgrades.find((u) => u.plan_code === p.code) : null; return (<>
              {up && <p className="mt-1 text-sm text-navy-200">{mn ? `Ахиулалт: ${up.from_plan_code.toUpperCase()} → ${p.code.toUpperCase()} · ${up.days_left} хоног үлдсэн` : `Upgrade ${up.from_plan_code.toUpperCase()} → ${p.code.toUpperCase()} · ${up.days_left} days left`}</p>}
              {p.list_price_mnt && <p className="mt-1 text-sm text-navy-200">{mn ? `${p.months} сар × үнэ = ${p.list_price_mnt.toLocaleString("en-US")} ₮, ${p.discount_percent}% хөнгөлөлт` : `${p.months} months = ${p.list_price_mnt.toLocaleString("en-US")} MNT, ${p.discount_percent}% off`}</p>}
              <p className="mt-2 text-4xl font-bold">{(up ? up.price_mnt : p.price_mnt).toLocaleString("en-US")} <span className="text-lg font-medium text-navy-200">MNT</span></p></>); })()}
          </div>
          {p.months && p.months > 1 && p.scopes?.some((x) => !["A0", "A1", "A2"].includes(x)) && (
            <p className="mx-6 mt-5 rounded-xl bg-amber-50 px-4 py-3 text-sm text-amber-900">{mn ? "6 сараар төлсөн ч бүх түвшин нэг дор нээгдэхгүй. Түвшин бүрийн шалгалтад тэнцсэнээр дараагийн түвшин нээгдэнэ." : "Paying for 6 months does not open every level at once. Each next level opens when you pass the previous level's exam."}</p>
          )}
          {(p.info_en || p.info_mn) && <p className="px-6 pt-5 text-navy-900">{pick(p.info_en ?? "", p.info_mn ?? null)}</p>}
          <dl className="grid grid-cols-2 gap-4 p-6 sm:grid-cols-4">
            {[[mn ? "Үнэ" : "Price", `${p.price_mnt.toLocaleString("en-US")} ₮`], [mn ? "Хугацаа" : "Duration", mn ? `${p.duration_days} хоног` : `${p.duration_days} days`],
              [mn ? "Сунгалт" : "Renewal", mn ? "Сар бүр (гараар)" : "Monthly (manual)"], [mn ? "Үнэгүй" : "Free", mn ? "Түвшин болон IELTS чадвар бүрийн 1-р хичээл, IELTS сонсох тестийн 1 хэсэг" : "First lesson of every level and IELTS skill, and one IELTS Listening section"]].map(([k, v]) => (
              <div key={k}><dt className="text-xs text-slate-500">{k}</dt><dd className="font-semibold text-navy-900">{v}</dd></div>
            ))}
          </dl>
          <div className="border-t border-slate-100 p-6">
            {status.payments_enabled ? (
              <>
                {activeUntil(p.code) && (
                  <p className="mb-3 text-sm text-slate-600">{mn ? `Одоо сунгавал ${fmt(activeUntil(p.code))}-с хойш ${p.duration_days} хоног нэмэгдэнэ.` : `Renewing now adds ${p.duration_days} days after ${fmt(activeUntil(p.code))}.`}</p>
                )}
                {available.length > 1 && (
                  <div className="mb-4 inline-flex rounded-xl bg-slate-100 p-1 text-sm">
                    {available.map((m) => (
                      <button key={m} onClick={() => { setMethod(m); setAutoPay(m === "qpay" && (useUpgrade || showsQr(p.code))); }}
                        className={`rounded-lg px-4 py-1.5 font-medium ${chosen === m ? "bg-white text-navy-900 shadow-sm" : "text-slate-600"}`}>
                        {m === "qpay" ? "QPay" : mn ? "Банкны шилжүүлэг" : "Bank transfer"}
                      </button>
                    ))}
                  </div>
                )}
                {chosen === "qpay" && <Checkout key={useUpgrade ? "upgrade" : "full"} invoices={invoices.current} planCode={p.code} upgrade={useUpgrade} autoStart={autoPay} resumeId={resume("qpay")} onPaid={onPaid} />}
                {chosen === "bank_transfer" && <BankTransfer key={useUpgrade ? "upgrade" : "full"} planCode={p.code} upgrade={useUpgrade} resumeId={resume("bank_transfer")} onPaid={onPaid} />}
              </>
            ) : (
              <div className="rounded-xl bg-amber-soft px-4 py-3 text-sm text-amber-900">
                {mn ? "Төлбөр төлөх боломж удахгүй нээгдэнэ. Таны данснаас хэзээ ч автоматаар төлбөр хасагдахгүй."
                    : "Payment opens soon. You will never be charged automatically."}
              </div>
            )}
          </div>
        </section>
      ))}

      {history.length > 0 && (
        <section className="card mt-6 p-5">
          <h3 className="mb-3 font-semibold text-navy-900">{mn ? "Төлбөрийн түүх" : "Payment history"}</h3>
          <ul className="divide-y divide-slate-100 text-sm">
            {history.map((h) => (
              <li key={h.id} className="flex flex-wrap items-center justify-between gap-2 py-2">
                <span>{fmt(h.created_at)} · {h.amount_mnt.toLocaleString("en-US")} ₮{h.sandbox && <span className="ml-2 text-xs text-amber-700">sandbox</span>}</span>
                <span className="flex items-center gap-3">
                  <span className={h.status === "paid" ? "font-semibold text-sage-700" : "text-slate-500"}>{({ paid: mn ? "Төлсөн" : "Paid", pending: mn ? "Хүлээгдэж буй" : "Pending",
                    failed: mn ? "Амжилтгүй" : "Failed", expired: mn ? "Хугацаа дууссан" : "Expired", cancelled: mn ? "Цуцалсан" : "Cancelled",
                    refunded: mn ? "Буцаасан" : "Refunded" } as Record<string, string>)[h.status] ?? h.status}</span>
                  {h.receipt_id && <Link href={`/membership/receipt/${h.receipt_id}`} className="text-navy-700 underline">{mn ? "Баримт" : "Receipt"}</Link>}
                </span>
              </li>
            ))}
          </ul>
        </section>
      )}

      {status.subscriptions.length > 0 && (
        <section className="card mt-6 p-5">
          <h3 className="mb-3 font-semibold text-navy-900">{mn ? "Гишүүнчлэлийн түүх" : "Membership history"}</h3>
          <ul className="divide-y divide-slate-100 text-sm">
            {status.subscriptions.map((s) => (
              <li key={s.id} className="flex justify-between py-2"><span>{pick(s.plan_name_en, s.plan_name_mn)} · {fmt(s.starts_at)} – {fmt(s.expires_at)}</span><span>{({ active: mn ? "Идэвхтэй" : "Active", expired: mn ? "Дууссан" : "Expired", pending: mn ? "Хүлээгдэж буй" : "Pending",
                  cancelled: mn ? "Цуцалсан" : "Cancelled" } as Record<string, string>)[s.status] ?? s.status}</span></li>
            ))}
          </ul>
        </section>
      )}
    </div>
  );
}
