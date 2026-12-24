"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import { api, ApiError } from "@/lib/api";
import { useI18n } from "@/lib/i18n";

export type BankPayment = {
  id: string; plan: { code: string } | null; status: "pending" | "paid" | "failed" | "expired" | "cancelled" | "refunded"; amount_mnt: number;
  reference: string | null; marked_sent_at: string | null; expires_at: string | null; failure_reason: string | null;
  bank: { bank_name: string; account_number: string; account_holder: string } | null;
};

function CopyRow({ label, value, strong }: { label: string; value: string; strong?: boolean }) {
  const { lang } = useI18n();
  const [done, setDone] = useState(false);
  return (
    <div className="flex items-center justify-between gap-3 rounded-xl bg-white px-4 py-3 ring-1 ring-slate-100">
      <div className="min-w-0">
        <p className="text-xs text-slate-500">{label}</p>
        <p className={`break-all ${strong ? "text-lg font-bold tracking-wide text-navy-900" : "font-semibold text-slate-800"}`}>{value}</p>
      </div>
      <button className="btn-ghost shrink-0 text-sm" onClick={async () => {
        await navigator.clipboard?.writeText(value.replace(/\s/g, ""));
        setDone(true); setTimeout(() => setDone(false), 1500);
      }}>{done ? "✓" : lang === "mn" ? "Хуулах" : "Copy"}</button>
    </div>
  );
}

export function BankTransfer({ planCode, upgrade = false, resumeId, onPaid }: { planCode: string; upgrade?: boolean; resumeId: string | null; onPaid: () => void }) {
  const { lang } = useI18n();
  const mn = lang === "mn";
  const [p, setP] = useState<BankPayment | null>(null);
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState<string | null>(null);
  const key = useRef<string | null>(null);

  const refresh = useCallback(async (id: string) => {
    const next = await api.get<BankPayment>(`/billing/payments/${id}`).catch(() => null);
    if (next) { setP(next); if (next.status === "paid") onPaid(); }
  }, [onPaid]);
  useEffect(() => {
    if (!resumeId) return;
    // The open transfer may be for another plan: its amount and reference must not appear under this plan.
    api.get<BankPayment>(`/billing/payments/${resumeId}`).then((open) => { if (open.plan?.code === planCode) setP(open); }).catch(() => undefined);
  }, [resumeId, planCode]);
  useEffect(() => {
    if (p?.status !== "pending" || !p.marked_sent_at) return;
    const t = setInterval(() => void refresh(p.id), 30000);
    return () => clearInterval(t);
  }, [p?.id, p?.status, p?.marked_sent_at, refresh]);

  async function start() {
    setBusy(true); setErr(null);
    key.current ??= crypto.randomUUID();
    try {
      setP(await api.post<BankPayment>("/billing/checkout", { plan_code: planCode, method: "bank_transfer", upgrade }, { "Idempotency-Key": key.current }));
    } catch (e) {
      setErr(e instanceof ApiError ? (mn && e.messageMn ? e.messageMn : e.message) : String(e)); key.current = null;
    } finally { setBusy(false); }
  }
  async function sent() {
    if (!p) return;
    setBusy(true);
    try { setP(await api.post<BankPayment>(`/billing/payments/${p.id}/sent`)); } finally { setBusy(false); }
  }

  if (!p) {
    return (
      <div>
        <button className="btn-primary w-full sm:w-auto" onClick={start} disabled={busy}>{mn ? "Банкаар шилжүүлэх" : "Pay by bank transfer"}</button>
        <p className="mt-2 text-xs text-slate-500">{mn ? "Шимтгэлгүй. Шилжүүлгийг админ шалгаж баталгаажуулсны дараа гишүүнчлэл идэвхжинэ (ихэвчлэн ажлын цагаар хэдэн цагийн дотор)." : "No fees. Your membership starts once an admin confirms the transfer (usually within a few working hours)."}</p>
        {err && <p className="mt-2 rounded-lg bg-red-50 px-3 py-2 text-sm text-red-800">{err}</p>}
      </div>
    );
  }
  if (p.status === "paid") {
    return <div className="rounded-2xl bg-sage-50 p-5 font-bold text-sage-700">✓ {mn ? "Шилжүүлэг баталгаажлаа. Гишүүнчлэл идэвхжлээ!" : "Transfer confirmed. Your membership is active!"}</div>;
  }
  if (p.status !== "pending") {
    return (
      <div className="rounded-2xl bg-slate-50 p-5">
        <p className="font-semibold text-slate-800">
          {p.status === "failed" ? (mn ? `Шилжүүлэг олдсонгүй: ${p.failure_reason ?? ""}` : `We couldn't find the transfer: ${p.failure_reason ?? ""}`)
            : p.status === "expired" ? (mn ? "Энэ гүйлгээний утгын хугацаа дууссан." : "This reference has expired.")
            : (mn ? "Цуцалсан." : "Cancelled.")}
        </p>
        <p className="mt-1 text-sm text-slate-600">{mn ? "Хэрэв мөнгө шилжүүлсэн бол бидэнтэй холбогдоно уу." : "If you already sent money, please contact us."}</p>
        <button className="btn-primary mt-3" onClick={() => { key.current = null; setP(null); void start(); }}>{mn ? "Шинээр эхлэх" : "Start again"}</button>
      </div>
    );
  }
  const b = p.bank;
  return (
    <div className="space-y-3">
      <div className="rounded-xl bg-navy-50 p-4 text-sm text-navy-800">
        {mn ? "Доорх данс руу яг ийм дүнг шилжүүлж, гүйлгээний утга дээр зөвхөн энэ кодыг бичнэ үү." : "Transfer exactly this amount and write only this code as the payment description."}
      </div>
      <CopyRow label={mn ? "Гүйлгээний утга" : "Payment description"} value={p.reference ?? ""} strong />
      <CopyRow label={mn ? "Дүн (₮)" : "Amount (₮)"} value={String(p.amount_mnt)} />
      {b && <>
        <CopyRow label={mn ? "Дансны дугаар" : "Account number"} value={b.account_number} />
        <div className="grid gap-3 sm:grid-cols-2">
          <div className="rounded-xl bg-white px-4 py-3 ring-1 ring-slate-100"><p className="text-xs text-slate-500">{mn ? "Банк" : "Bank"}</p><p className="font-semibold">{b.bank_name || "—"}</p></div>
          <div className="rounded-xl bg-white px-4 py-3 ring-1 ring-slate-100"><p className="text-xs text-slate-500">{mn ? "Хүлээн авагч" : "Account holder"}</p><p className="font-semibold">{b.account_holder || "—"}</p></div>
        </div>
      </>}
      {p.marked_sent_at ? (
        <div className="flex items-center gap-2 rounded-xl bg-amber-soft px-4 py-3 text-sm text-amber-900">
          <span className="h-3 w-3 animate-spin rounded-full border-2 border-amber-300 border-t-amber-700" aria-hidden />
          {mn ? "Баярлалаа! Админ таны шилжүүлгийг шалгаж байна. Баталгаажмагц мэдэгдэл ирнэ." : "Thanks! An admin is checking your transfer. You'll get a notification once it's confirmed."}
        </div>
      ) : (
        <div className="flex flex-wrap items-center gap-3">
          <button className="btn-accent" onClick={sent} disabled={busy}>{mn ? "Би шилжүүлсэн" : "I've sent the money"}</button>
          {p.expires_at && <span className="text-xs text-slate-500">{mn ? "Хүчинтэй хугацаа" : "Valid until"} {new Date(p.expires_at).toLocaleString(mn ? "mn-MN" : "en-GB", { dateStyle: "medium", timeStyle: "short" })}</span>}
        </div>
      )}
    </div>
  );
}
