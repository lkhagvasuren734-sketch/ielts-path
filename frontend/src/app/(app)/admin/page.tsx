"use client";

import { useCallback, useEffect, useState } from "react";
import { PageHeader, Spinner } from "@/components/ui";
import { api, ApiError } from "@/lib/api";
import { useI18n } from "@/lib/i18n";

type Transfer = { id: string; status: string; amount_mnt: number; reference: string; marked_sent_at: string | null;
  created_at: string; expires_at: string | null; failure_reason: string | null; user: { name: string; email: string } };
type BankSettings = { enabled: boolean; bank_name: string; account_number: string; account_holder: string };

export default function AdminPage() {
  const { lang } = useI18n();
  const mn = lang === "mn";
  return (
    <div className="space-y-6">
      <PageHeader title={mn ? "Админ" : "Admin"} subtitle={mn ? "Банкны шилжүүлэг баталгаажуулах, төлбөрийн тохиргоо. Бусад хэсэг 6-р үе шатанд нэмэгдэнэ." : "Confirm bank transfers and payment settings. More tools arrive in Phase 6."} />
      <TransferQueue />
      <BankSettingsForm />
    </div>
  );
}

function errText(e: unknown, mn: boolean) {
  return e instanceof ApiError ? (mn && e.messageMn ? e.messageMn : e.message) : String(e);
}

function TransferQueue() {
  const { lang } = useI18n();
  const mn = lang === "mn";
  const [filter, setFilter] = useState("pending");
  const [rows, setRows] = useState<Transfer[] | null>(null);
  const [err, setErr] = useState<string | null>(null);
  const load = useCallback(() => { setRows(null); api.get<Transfer[]>(`/billing/admin/bank-transfers?status=${filter}`).then(setRows); }, [filter]);
  useEffect(load, [load]);

  async function confirm(t: Transfer) {
    const amount = window.prompt(mn ? `Хуулган дээрх дүн (${t.reference}):` : `Amount on the statement (${t.reference}):`, String(t.amount_mnt));
    if (!amount) return;
    try { await api.post(`/billing/admin/bank-transfers/${t.id}/confirm`, { amount_received: Number(amount.replace(/\D/g, "")) }); setErr(null); load(); }
    catch (e) { setErr(errText(e, mn)); }
  }
  async function reject(t: Transfer) {
    const reason = window.prompt(mn ? "Татгалзах шалтгаан (сурагчид харагдана):" : "Reason (the student will see it):",
      mn ? "Хуулган дээр тохирох гүйлгээ олдсонгүй" : "No matching transfer on the statement");
    if (!reason) return;
    try { await api.post(`/billing/admin/bank-transfers/${t.id}/reject`, { reason }); setErr(null); load(); }
    catch (e) { setErr(errText(e, mn)); }
  }
  const fmt = (d: string) => new Date(d).toLocaleString(mn ? "mn-MN" : "en-GB", { dateStyle: "medium", timeStyle: "short" });

  return (
    <section className="card p-5">
      <div className="mb-4 flex flex-wrap items-center justify-between gap-3">
        <h2 className="text-lg font-semibold text-navy-900">{mn ? "Банкны шилжүүлэг" : "Bank transfers"}</h2>
        <select className="input w-auto" value={filter} onChange={(e) => setFilter(e.target.value)}>
          <option value="pending">{mn ? "Хүлээгдэж буй" : "Pending"}</option>
          <option value="paid">{mn ? "Баталгаажсан" : "Confirmed"}</option>
          <option value="failed">{mn ? "Татгалзсан" : "Rejected"}</option>
          <option value="expired">{mn ? "Хугацаа дууссан" : "Expired"}</option>
          <option value="all">{mn ? "Бүгд" : "All"}</option>
        </select>
      </div>
      <p className="mb-3 text-sm text-slate-600">{mn ? "Банкны хуулгаас гүйлгээний утга (IP...) болон дүнг тулгаад баталгаажуулна уу. Баталгаажуулмагц гишүүнчлэл 30 хоногоор идэвхжиж, баримт үүснэ." : "Match the reference (IP...) and amount against your bank statement. Confirming activates 30 days of membership and issues a receipt."}</p>
      {err && <p className="mb-3 rounded-lg bg-red-50 px-3 py-2 text-sm text-red-800">{err}</p>}
      {!rows ? <Spinner /> : rows.length === 0 ? <p className="text-sm text-slate-500">{mn ? "Одоогоор алга." : "Nothing here."}</p> : (
        <ul className="divide-y divide-slate-100">
          {rows.map((t) => (
            <li key={t.id} className="flex flex-col gap-2 py-3 sm:flex-row sm:items-center sm:justify-between">
              <div className="min-w-0 text-sm">
                <p className="font-mono text-base font-bold text-navy-900">{t.reference} <span className="font-sans text-sm font-semibold text-slate-700">· {t.amount_mnt.toLocaleString("en-US")} ₮</span></p>
                <p className="truncate text-slate-700">{t.user.name} · {t.user.email}</p>
                <p className="text-xs text-slate-500">{mn ? "Үүссэн" : "Created"} {fmt(t.created_at)}
                  {t.marked_sent_at ? <span className="ml-2 font-semibold text-amber-700">{mn ? "Сурагч шилжүүлсэн гэж мэдэгдсэн" : "Student says sent"}</span> : null}
                  {t.failure_reason ? <span className="ml-2">· {t.failure_reason}</span> : null}</p>
              </div>
              {(t.status === "pending" || t.status === "expired") && (
                <div className="flex shrink-0 gap-2">
                  <button className="btn-accent text-sm" onClick={() => confirm(t)}>{mn ? "Баталгаажуулах" : "Confirm"}</button>
                  {t.status === "pending" && <button className="btn-outline text-sm" onClick={() => reject(t)}>{mn ? "Татгалзах" : "Reject"}</button>}
                </div>
              )}
            </li>
          ))}
        </ul>
      )}
    </section>
  );
}

function BankSettingsForm() {
  const { lang } = useI18n();
  const mn = lang === "mn";
  const [s, setS] = useState<BankSettings | null>(null);
  const [msg, setMsg] = useState<string | null>(null);
  useEffect(() => { api.get<BankSettings>("/billing/admin/bank-settings").then(setS); }, []);
  if (!s) return null;
  async function save(e: React.FormEvent) {
    e.preventDefault();
    try { setS(await api.put<BankSettings>("/billing/admin/bank-settings", s)); setMsg(mn ? "Хадгаллаа" : "Saved"); }
    catch (err) { setMsg(errText(err, mn)); }
  }
  return (
    <form onSubmit={save} className="card space-y-4 p-5">
      <h2 className="text-lg font-semibold text-navy-900">{mn ? "Хүлээн авах данс" : "Receiving bank account"}</h2>
      <label className="flex items-center gap-2 text-sm"><input type="checkbox" checked={s.enabled} onChange={(e) => setS({ ...s, enabled: e.target.checked })} />
        {mn ? "Банкны шилжүүлгээр төлөхийг идэвхжүүлэх" : "Accept bank transfers"}</label>
      <div className="grid gap-4 sm:grid-cols-3">
        <div><label className="label" htmlFor="bn">{mn ? "Банк" : "Bank"}</label><input id="bn" className="input" value={s.bank_name} onChange={(e) => setS({ ...s, bank_name: e.target.value })} placeholder="Хаан банк" /></div>
        <div><label className="label" htmlFor="an">{mn ? "Дансны дугаар" : "Account number"}</label><input id="an" className="input" value={s.account_number} onChange={(e) => setS({ ...s, account_number: e.target.value })} /></div>
        <div><label className="label" htmlFor="ah">{mn ? "Данс эзэмшигч" : "Account holder"}</label><input id="ah" className="input" value={s.account_holder} onChange={(e) => setS({ ...s, account_holder: e.target.value })} /></div>
      </div>
      <div className="flex items-center gap-3"><button className="btn-primary">{mn ? "Хадгалах" : "Save"}</button>{msg && <span className="text-sm text-slate-600">{msg}</span>}</div>
    </form>
  );
}
