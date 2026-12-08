"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import { Spinner } from "@/components/ui";
import { api } from "@/lib/api";
import { ACCESS_LABEL, Badge, errText, fmtDate, mnt, Notice, Section, useMn } from "./common";

type Row = { id: string; email: string; full_name: string; role: string; is_active: boolean; created_at: string;
  last_login_at: string | null; access: string; subscription_expires_at: string | null; trial_ends_at: string | null; level: string | null };
type Detail = Row & {
  access: { state: string; has_premium: boolean; subscription_expires_at: string | null; trial_ends_at: string | null };
  profile: { level: string | null; target_band: number | null; target_exam_date: string | null; daily_study_minutes: number | null; main_objective: string | null } | null;
  progress: { lessons_completed: number; minutes_total: number };
  subscriptions: { id: string; status: string; starts_at: string; expires_at: string; price_paid_mnt: number }[];
  payments: { id: string; status: string; provider: string; amount_mnt: number; created_at: string; sandbox: boolean }[];
};

function AccessBadge({ state, active }: { state: string; active: boolean }) {
  const { mn } = useMn();
  if (!active) return <Badge tone="red">{mn ? "Хаагдсан" : "Blocked"}</Badge>;
  const [m, e, tone] = ACCESS_LABEL[state] ?? [state, state, "slate"];
  return <Badge tone={tone}>{mn ? m : e}</Badge>;
}

export default function Users() {
  const { mn, t } = useMn();
  const [q, setQ] = useState("");
  const [state, setState] = useState("");
  const [page, setPage] = useState(1);
  const [data, setData] = useState<{ items: Row[]; total: number; size: number } | null>(null);
  const [open, setOpen] = useState<string | null>(null);
  const load = useCallback(() => {
    const p = new URLSearchParams({ page: String(page) });
    if (q.trim()) p.set("q", q.trim());
    if (state) p.set("state", state);
    api.get<{ items: Row[]; total: number; size: number }>(`/admin/users?${p}`).then(setData);
  }, [q, state, page]);
  useEffect(() => { const id = setTimeout(load, 250); return () => clearTimeout(id); }, [load]);

  const pages = data ? Math.max(1, Math.ceil(data.total / data.size)) : 1;
  return (
    <div className="grid gap-6 lg:grid-cols-[minmax(0,1fr)_minmax(0,420px)]">
      <Section title={t("Хэрэглэгчид", "Users") + (data ? ` (${data.total})` : "")}>
        <div className="mb-4 flex flex-col gap-2 sm:flex-row">
          <input className="input" placeholder={t("Нэр эсвэл имэйлээр хайх", "Search name or email")} value={q}
            onChange={(e) => { setQ(e.target.value); setPage(1); }} aria-label={t("Хайх", "Search")} />
          <select className="input sm:w-48" value={state} onChange={(e) => { setState(e.target.value); setPage(1); }} aria-label={t("Төлөв", "Status")}>
            <option value="">{t("Бүгд", "All")}</option>
            <option value="member">{t("Гишүүн", "Members")}</option>
            <option value="trial">{t("Туршилт", "Trial")}</option>
            <option value="no_access">{t("Эрхгүй", "No access")}</option>
            <option value="blocked">{t("Хаагдсан", "Blocked")}</option>
            <option value="admin">{t("Админ", "Admins")}</option>
          </select>
        </div>
        {!data ? <Spinner /> : data.items.length === 0 ? <p className="text-sm text-slate-500">{t("Олдсонгүй.", "No users found.")}</p> : (
          <ul className="divide-y divide-slate-100">
            {data.items.map((u) => (
              <li key={u.id}>
                <button onClick={() => setOpen(u.id)} className={`flex w-full items-center justify-between gap-3 rounded-lg px-2 py-3 text-left hover:bg-slate-50 ${open === u.id ? "bg-navy-50" : ""}`}>
                  <span className="min-w-0">
                    <span className="block truncate font-medium text-navy-900">{u.full_name}</span>
                    <span className="block truncate text-xs text-slate-500">{u.email} · {t("Бүртгүүлсэн", "Joined")} {fmtDate(u.created_at, mn)}</span>
                  </span>
                  <span className="flex shrink-0 items-center gap-2">
                    {u.level && <Badge tone="slate">{u.level}</Badge>}
                    <AccessBadge state={u.role === "admin" ? "admin" : u.access} active={u.is_active} />
                  </span>
                </button>
              </li>
            ))}
          </ul>
        )}
        {pages > 1 && (
          <div className="mt-4 flex items-center justify-between text-sm">
            <button className="btn-outline text-sm" disabled={page <= 1} onClick={() => setPage(page - 1)}>{t("Өмнөх", "Previous")}</button>
            <span className="text-slate-600">{page} / {pages}</span>
            <button className="btn-outline text-sm" disabled={page >= pages} onClick={() => setPage(page + 1)}>{t("Дараах", "Next")}</button>
          </div>
        )}
      </Section>
      {open ? <UserPanel id={open} onChanged={load} /> : (
        <div className="card hidden p-5 text-sm text-slate-500 lg:block">{t("Дэлгэрэнгүйг харахын тулд хэрэглэгч сонгоно уу.", "Select a user to see details.")}</div>
      )}
    </div>
  );
}

function UserPanel({ id, onChanged }: { id: string; onChanged: () => void }) {
  const { mn, t } = useMn();
  const [u, setU] = useState<Detail | null>(null);
  const [action, setAction] = useState<"grant" | "end" | "block" | "unblock" | null>(null);
  const [days, setDays] = useState(30);
  const [note, setNote] = useState("");
  const [msg, setMsg] = useState<{ kind: "ok" | "error"; text: string } | null>(null);
  const [busy, setBusy] = useState(false);
  const ref = useRef<HTMLElement>(null);
  useEffect(() => { if (u && window.innerWidth < 1024) ref.current?.scrollIntoView({ behavior: "smooth", block: "start" }); }, [u?.id]); // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => { setU(null); setAction(null); setMsg(null); api.get<Detail>(`/admin/users/${id}`).then(setU); }, [id]);
  if (!u) return <div className="card p-5"><Spinner /></div>;

  async function run(e: React.FormEvent) {
    e.preventDefault();
    if (!action) return;
    setBusy(true);
    try {
      const path = action === "grant" ? "membership/grant" : action === "end" ? "membership/end" : "active";
      const body = action === "grant" ? { days, note } : action === "end" ? { note } : { active: action === "unblock", note };
      setU(await api.post<Detail>(`/admin/users/${id}/${path}`, body));
      setMsg({ kind: "ok", text: t("Хадгаллаа. Админ үйлдлийн бүртгэлд тэмдэглэгдлээ.", "Done. Recorded in the admin log.") });
      setAction(null); setNote(""); onChanged();
    } catch (err) { setMsg({ kind: "error", text: errText(err, mn) }); }
    finally { setBusy(false); }
  }

  const isMember = u.access.state === "subscribed";
  return (
    <section ref={ref} className="card scroll-mt-4 space-y-4 p-5" aria-label={t("Хэрэглэгчийн дэлгэрэнгүй", "User details")}>
      <div>
        <div className="flex items-start justify-between gap-2">
          <h2 className="text-lg font-semibold text-navy-900">{u.full_name}</h2>
          <AccessBadge state={u.role === "admin" ? "admin" : u.access.state} active={u.is_active} />
        </div>
        <p className="text-sm text-slate-600">{u.email}</p>
      </div>
      <dl className="grid grid-cols-2 gap-x-4 gap-y-2 text-sm">
        <dt className="text-slate-500">{t("Түвшин", "Level")}</dt><dd className="font-medium">{u.profile?.level ?? "—"}</dd>
        <dt className="text-slate-500">{t("Зорилтот оноо", "Target band")}</dt><dd className="font-medium">{u.profile?.target_band ?? "—"}</dd>
        <dt className="text-slate-500">{t("Дууссан хичээл", "Lessons done")}</dt><dd className="font-medium">{u.progress.lessons_completed}</dd>
        <dt className="text-slate-500">{t("Нийт минут", "Minutes studied")}</dt><dd className="font-medium">{u.progress.minutes_total}</dd>
        <dt className="text-slate-500">{t("Сүүлд нэвтэрсэн", "Last login")}</dt><dd className="font-medium">{fmtDate(u.last_login_at, mn, true)}</dd>
        <dt className="text-slate-500">{isMember ? t("Гишүүнчлэл дуусах", "Membership ends") : t("Туршилт дуусах", "Trial ends")}</dt>
        <dd className="font-medium">{fmtDate(isMember ? u.access.subscription_expires_at : u.access.trial_ends_at, mn, true)}</dd>
      </dl>

      {u.role !== "admin" && (
        <div className="flex flex-wrap gap-2">
          <button className="btn-accent text-sm" onClick={() => setAction("grant")}>{t("Гишүүнчлэл олгох", "Grant membership")}</button>
          {isMember && <button className="btn-outline text-sm" onClick={() => setAction("end")}>{t("Гишүүнчлэл зогсоох", "End membership")}</button>}
          {u.is_active ? <button className="btn-outline text-sm text-red-700" onClick={() => setAction("block")}>{t("Бүртгэл хаах", "Block account")}</button>
            : <button className="btn-outline text-sm" onClick={() => setAction("unblock")}>{t("Хаалт нээх", "Unblock")}</button>}
        </div>
      )}
      {action && (
        <form onSubmit={run} className="space-y-3 rounded-xl border border-slate-200 bg-slate-50 p-3">
          <p className="text-sm font-medium text-navy-900">{{
            grant: t("Үнэгүй гишүүнчлэл нэмэх (орлогод тооцогдохгүй)", "Add complimentary days (not counted as revenue)"),
            end: t("Идэвхтэй гишүүнчлэлийг одоо зогсооно", "End the active membership now"),
            block: t("Хэрэглэгчийг бүх төхөөрөмжөөс гаргаж, нэвтрэхийг хаана", "Sign the user out everywhere and block sign-in"),
            unblock: t("Хэрэглэгч дахин нэвтрэх боломжтой болно", "The user will be able to sign in again"),
          }[action]}</p>
          {action === "grant" && (
            <div><label className="label" htmlFor="gd">{t("Хоног", "Days")}</label>
              <input id="gd" type="number" min={1} max={366} className="input w-32" value={days} onChange={(e) => setDays(Number(e.target.value))} /></div>
          )}
          <div><label className="label" htmlFor="gn">{t("Шалтгаан (бүртгэлд хадгалагдана)", "Reason (kept in the admin log)")}</label>
            <input id="gn" required minLength={3} maxLength={300} className="input" value={note} onChange={(e) => setNote(e.target.value)} /></div>
          <div className="flex gap-2">
            <button className="btn-primary text-sm" disabled={busy}>{t("Батлах", "Confirm")}</button>
            <button type="button" className="btn-outline text-sm" onClick={() => setAction(null)}>{t("Болих", "Cancel")}</button>
          </div>
        </form>
      )}
      {msg && <Notice kind={msg.kind}>{msg.text}</Notice>}

      <div>
        <h3 className="mb-2 text-sm font-semibold text-navy-900">{t("Гишүүнчлэл", "Memberships")}</h3>
        {u.subscriptions.length === 0 ? <p className="text-sm text-slate-500">—</p> : (
          <ul className="space-y-1 text-sm">{u.subscriptions.map((s) => (
            <li key={s.id} className="flex justify-between gap-2"><span>{fmtDate(s.starts_at, mn)} → {fmtDate(s.expires_at, mn)}</span>
              <span className="text-slate-600">{s.price_paid_mnt ? mnt(s.price_paid_mnt) : t("Үнэгүй", "Free")} · {s.status}</span></li>))}</ul>
        )}
      </div>
      <div>
        <h3 className="mb-2 text-sm font-semibold text-navy-900">{t("Төлбөрүүд", "Payments")}</h3>
        {u.payments.length === 0 ? <p className="text-sm text-slate-500">—</p> : (
          <ul className="space-y-1 text-sm">{u.payments.map((p) => (
            <li key={p.id} className="flex justify-between gap-2"><span>{fmtDate(p.created_at, mn)} · {p.provider === "bank_transfer" ? t("Банк", "Bank") : "QPay"}{p.sandbox ? " (sandbox)" : ""}</span>
              <span className="text-slate-600">{mnt(p.amount_mnt)} · {p.status}</span></li>))}</ul>
        )}
      </div>
    </section>
  );
}
