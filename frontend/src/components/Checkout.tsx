"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import { api, ApiError } from "@/lib/api";
import { useI18n } from "@/lib/i18n";

export type PaymentView = {
  id: string; plan: { code: string } | null; status: "pending" | "paid" | "failed" | "expired" | "cancelled" | "refunded"; amount_mnt: number;
  sandbox: boolean; qr_image: string | null; qr_text: string | null; short_url: string | null;
  deeplinks: { name: string; description?: string; logo?: string; link: string }[];
  expires_at: string | null; paid_at: string | null; failure_reason: string | null;
};

const POLL_MS = 4000;

function useCountdown(until: string | null) {
  const [left, setLeft] = useState(0);
  useEffect(() => {
    if (!until) return;
    const tick = () => setLeft(Math.max(0, Math.floor((new Date(until).getTime() - Date.now()) / 1000)));
    tick();
    const t = setInterval(tick, 1000);
    return () => clearInterval(t);
  }, [until]);
  return left;
}

export function Checkout({ planCode, upgrade = false, autoStart = false, invoices, resumeId, onPaid }: { planCode: string; upgrade?: boolean; autoStart?: boolean; invoices: Map<string, string>; resumeId: string | null; onPaid: () => void }) {
  const { lang } = useI18n();
  const mn = lang === "mn";
  const [p, setP] = useState<PaymentView | null>(null);
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState<string | null>(null);
  const attemptKey = useRef<string | null>(null);
  const autoStarted = useRef(false);
  const qrRef = useRef<HTMLDivElement>(null);
  const left = useCountdown(p?.status === "pending" ? p.expires_at : null);

  const refresh = useCallback(async (id: string) => {
    try {
      const next = await api.get<PaymentView>(`/billing/payments/${id}`);
      setP(next);
      if (next.status === "paid") onPaid();
    } catch { /* keep the last known state; next poll retries */ }
  }, [onPaid]);

  useEffect(() => {
    if (!resumeId || autoStart) return;
    // The open invoice may be for another plan: its QR code must not appear under this plan's price.
    api.get<PaymentView>(`/billing/payments/${resumeId}`).then((open) => { if (open.plan?.code === planCode) setP(open); }).catch(() => undefined);
  }, [resumeId, autoStart, planCode]);
  useEffect(() => {
    if (p?.status !== "pending") return;
    const t = setInterval(() => void refresh(p.id), POLL_MS);
    const onFocus = () => void refresh(p.id); // back from the bank app
    window.addEventListener("focus", onFocus);
    return () => { clearInterval(t); window.removeEventListener("focus", onFocus); };
  }, [p?.id, p?.status, refresh]);

  async function start() {
    setBusy(true); setErr(null);
    attemptKey.current ??= crypto.randomUUID();
    try {
      setP(await api.post<PaymentView>("/billing/checkout", { plan_code: planCode, upgrade }, { "Idempotency-Key": attemptKey.current }));
    } catch (e) {
      setErr(e instanceof ApiError ? (mn && e.messageMn ? e.messageMn : e.message) : String(e));
      attemptKey.current = null;
    } finally { setBusy(false); }
  }

  // Show the QR code without another click. Going back to a plan shows the invoice already opened for it on this page.
  const invoiceKey = `${planCode}:${upgrade}`;
  async function show() {
    const known = invoices.get(invoiceKey);
    if (known) {
      setBusy(true);
      const open = await api.get<PaymentView>(`/billing/payments/${known}`).catch(() => null);
      // Not one about to run out: the server would replace it with a new invoice too.
      if (open?.status === "pending" && open.expires_at && new Date(open.expires_at).getTime() - Date.now() > 120_000) { setP(open); setBusy(false); return; }
      if (open?.status === "paid") { setP(open); setBusy(false); onPaid(); return; }
    }
    await start();
  }
  useEffect(() => {
    if (!autoStart || autoStarted.current) return;
    autoStarted.current = true;
    if (!p) void show();
  });
  useEffect(() => { if (p?.status === "pending") invoices.set(invoiceKey, p.id); }, [p?.id, p?.status, invoices, invoiceKey]);
  const scrollToQr = autoStart && p?.status === "pending";
  useEffect(() => { if (scrollToQr) qrRef.current?.scrollIntoView({ block: "center" }); }, [scrollToQr]);

  async function cancel() {
    if (!p) return;
    setBusy(true);
    try { setP(await api.post<PaymentView>(`/billing/payments/${p.id}/cancel`)); } finally { setBusy(false); attemptKey.current = null; }
  }

  function again() { attemptKey.current = null; setP(null); void start(); }

  if (!p) {
    return (
      <div>
        <button className="btn-accent w-full sm:w-auto" onClick={start} disabled={busy}>
          {busy ? (mn ? "Нэхэмжлэх үүсгэж байна…" : "Creating invoice…") : (mn ? "QPay-ээр төлөх" : "Pay with QPay")}
        </button>
        <p className="mt-2 text-xs text-slate-500">{mn ? "Банкны аппаараа QR уншуулж төлнө. Картын мэдээлэл манай системд хадгалагдахгүй. Автоматаар дахин төлбөр татахгүй." : "Pay by scanning a QR code in your bank app. We never see or store card details, and nothing is charged automatically."}</p>
        {err && <p className="mt-2 rounded-lg bg-red-50 px-3 py-2 text-sm text-red-800">{err}</p>}
      </div>
    );
  }

  if (p.status === "paid") {
    return (
      <div className="rounded-2xl bg-sage-50 p-5 text-sage-700">
        <p className="text-lg font-bold">✓ {mn ? "Төлбөр амжилттай. Гишүүнчлэл идэвхжлээ!" : "Payment received. Your membership is active!"}</p>
        <p className="mt-1 text-sm">{mn ? "Баримт доорх төлбөрийн түүхэнд байна." : "Your receipt is in the payment history below."}</p>
      </div>
    );
  }

  if (p.status !== "pending") {
    const msg = {
      expired: mn ? "Нэхэмжлэхийн хугацаа дууслаа." : "This invoice expired.",
      cancelled: mn ? "Төлбөрийг цуцаллаа." : "Payment cancelled.",
      failed: p.failure_reason === "amount_mismatch"
        ? (mn ? "Төлсөн дүн таарсангүй. Манай баг тантай холбогдоно." : "The amount paid didn't match. Our team will contact you.")
        : (mn ? "Төлбөр амжилтгүй боллоо." : "The payment didn't go through."),
      refunded: mn ? "Төлбөрийг буцаасан." : "This payment was refunded.",
    }[p.status];
    return (
      <div className="rounded-2xl bg-slate-50 p-5">
        <p className="font-semibold text-slate-800">{msg}</p>
        <button className="btn-primary mt-3" onClick={again} disabled={busy}>{mn ? "Шинээр төлөх" : "Start a new payment"}</button>
      </div>
    );
  }

  const mm = String(Math.floor(left / 60)).padStart(2, "0"), ss = String(left % 60).padStart(2, "0");
  return (
    <div ref={qrRef} className="grid gap-5 sm:grid-cols-[220px_1fr]">
      <div className="flex flex-col items-center">
        {p.qr_image ? (
          // eslint-disable-next-line @next/next/no-img-element
          <img src={`data:image/png;base64,${p.qr_image}`} alt="QPay QR" className="h-52 w-52 rounded-xl ring-1 ring-slate-200" />
        ) : <div className="h-52 w-52 rounded-xl bg-slate-100" />}
        <p className="mt-2 text-sm text-slate-600">{mn ? "Хугацаа" : "Expires in"} <strong className="tabular-nums">{mm}:{ss}</strong></p>
      </div>
      <div className="min-w-0">
        <p className="text-2xl font-bold text-navy-900">{p.amount_mnt.toLocaleString("en-US")} ₮</p>
        {p.sandbox && <p className="mt-1 inline-block rounded-md bg-amber-soft px-2 py-0.5 text-xs font-semibold text-amber-800">{mn ? "Туршилтын (sandbox) орчин: бодит мөнгө шилжихгүй" : "Sandbox: no real money moves"}</p>}
        <ol className="mt-3 list-decimal space-y-1 pl-5 text-sm text-slate-700">
          <li>{mn ? "Банкны аппаа нээгээд QR уншуулна уу (компьютер дээр)." : "Open your bank app and scan the QR code (on a computer)."}</li>
          <li>{mn ? "Утсан дээр бол доорх банкаа сонгоно уу." : "On a phone, tap your bank below."}</li>
          <li>{mn ? "Төлбөр баталгаажмагц энэ хуудас автоматаар шинэчлэгдэнэ." : "This page updates by itself once the payment is confirmed."}</li>
        </ol>
        {p.deeplinks.length > 0 && (
          <div className="mt-3 flex flex-wrap gap-2">
            {p.deeplinks.map((d) => (
              <a key={d.link} href={d.link} className="chip bg-white px-3 py-1.5 text-slate-700 ring-1 ring-slate-200 hover:bg-slate-50">
                {/* eslint-disable-next-line @next/next/no-img-element */}
                {d.logo && <img src={d.logo} alt="" className="mr-1.5 h-4 w-4 rounded" />}{mn && d.description ? d.description : d.name}
              </a>
            ))}
          </div>
        )}
        <div className="mt-4 flex flex-wrap items-center gap-3">
          <span className="flex items-center gap-2 text-sm text-navy-700">
            <span className="h-3 w-3 animate-spin rounded-full border-2 border-navy-200 border-t-navy-700" aria-hidden />
            {mn ? "Төлбөр хүлээж байна…" : "Waiting for payment…"}
          </span>
          <button className="btn-ghost text-sm" onClick={() => void refresh(p.id)}>{mn ? "Шалгах" : "Check now"}</button>
          <button className="btn-ghost text-sm text-slate-500" onClick={cancel} disabled={busy}>{mn ? "Цуцлах" : "Cancel"}</button>
        </div>
      </div>
    </div>
  );
}
