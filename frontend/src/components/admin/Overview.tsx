"use client";

import { useEffect, useState } from "react";
import { Spinner } from "@/components/ui";
import { api } from "@/lib/api";
import { mnt, Section, useMn } from "./common";

type Stats = {
  students: { total: number; new_7d: number; new_30d: number; members: number; in_trial: number; no_access: number };
  conversion: { ever_paid: number; rate: number | null };
  revenue: { total_mnt: number; last_30d_mnt: number; sandbox_payments: number };
  pending_bank_transfers: number;
  activity: { active_today: number; active_7d: number; lessons_completed_30d: number; ai_feedback_30d: number };
  levels: Record<string, number>;
  daily: { date: string; signups: number; revenue_mnt: number; active: number }[];
};

function Tile({ label, value, note }: { label: string; value: string | number; note?: string }) {
  return (
    <div className="card p-4">
      <p className="text-xs font-medium uppercase tracking-wide text-slate-500">{label}</p>
      <p className="mt-1 text-2xl font-bold text-navy-900 tabular-nums">{value}</p>
      {note && <p className="mt-0.5 text-xs text-slate-500">{note}</p>}
    </div>
  );
}

/** One series, one hue: daily counts as thin bars with a hover tooltip and an accessible table fallback. */
function DailyBars({ rows, field, label }: { rows: Stats["daily"]; field: "signups" | "active"; label: string }) {
  const { mn } = useMn();
  const [hover, setHover] = useState<number | null>(null);
  const max = Math.max(1, ...rows.map((r) => r[field]));
  const W = 600, H = 140, gap = 2, bw = W / rows.length - gap;
  const h = hover !== null ? rows[hover] : null;
  return (
    <figure>
      <figcaption className="mb-2 flex items-baseline justify-between text-sm">
        <span className="font-medium text-slate-700">{label}</span>
        <span className="tabular-nums text-slate-600">{h ? `${new Date(h.date).toLocaleDateString(mn ? "mn-MN" : "en-GB", { month: "short", day: "numeric" })}: ${h[field]}` : `max ${max}`}</span>
      </figcaption>
      <svg viewBox={`0 0 ${W} ${H + 1}`} className="h-36 w-full" role="img" aria-label={label} onMouseLeave={() => setHover(null)}>
        <line x1={0} x2={W} y1={H} y2={H} className="stroke-slate-200" strokeWidth={1} />
        {rows.map((r, i) => {
          const bh = r[field] ? Math.max(3, (r[field] / max) * (H - 8)) : 0;
          const x = i * (bw + gap);
          return (
            <g key={r.date} onMouseEnter={() => setHover(i)}>
              <rect x={x} y={0} width={bw + gap} height={H} fill="transparent" />
              {bh > 0 && <path d={`M${x},${H} v${-(bh - 4)} q0,-4 4,-4 h${bw - 8} q4,0 4,4 v${bh - 4} z`}
                className={hover === i ? "fill-navy-700" : "fill-navy-500"} />}
            </g>
          );
        })}
      </svg>
      <details className="mt-1 text-xs text-slate-500"><summary className="cursor-pointer">{mn ? "Хүснэгтээр харах" : "View as table"}</summary>
        <table className="mt-2 w-full text-left tabular-nums"><tbody>
          {rows.filter((r) => r[field]).map((r) => <tr key={r.date}><td>{r.date}</td><td>{r[field]}</td></tr>)}
        </tbody></table>
      </details>
    </figure>
  );
}

export default function Overview({ onOpenPayments }: { onOpenPayments: () => void }) {
  const { t } = useMn();
  const [s, setS] = useState<Stats | null>(null);
  useEffect(() => { api.get<Stats>("/admin/stats").then(setS); }, []);
  if (!s) return <Spinner />;
  const levels = Object.entries(s.levels).sort(([a], [b]) => a.localeCompare(b));
  return (
    <div className="space-y-6">
      {s.pending_bank_transfers > 0 && (
        <button onClick={onOpenPayments} className="w-full rounded-xl border border-amber-200 bg-amber-50 px-4 py-3 text-left text-sm font-medium text-amber-900">
          {t(`${s.pending_bank_transfers} банкны шилжүүлэг баталгаажуулалт хүлээж байна →`, `${s.pending_bank_transfers} bank transfer(s) waiting for confirmation →`)}
        </button>
      )}
      <div className="grid grid-cols-2 gap-4 lg:grid-cols-4">
        <Tile label={t("Нийт сурагч", "Students")} value={s.students.total} note={t(`Сүүлийн 7 хоногт +${s.students.new_7d}`, `+${s.students.new_7d} in the last 7 days`)} />
        <Tile label={t("Идэвхтэй гишүүн", "Active members")} value={s.students.members} note={t(`Туршилтад ${s.students.in_trial} · эрхгүй ${s.students.no_access}`, `${s.students.in_trial} in trial · ${s.students.no_access} without access`)} />
        <Tile label={t("Орлого (30 хоног)", "Revenue (30 days)")} value={mnt(s.revenue.last_30d_mnt)} note={t(`Нийт ${mnt(s.revenue.total_mnt)}`, `${mnt(s.revenue.total_mnt)} all time`)} />
        <Tile label={t("Төлбөр төлсөн", "Paid at least once")} value={s.conversion.ever_paid} note={s.conversion.rate !== null ? t(`Хөрвөлт ${s.conversion.rate}%`, `${s.conversion.rate}% conversion`) : undefined} />
        <Tile label={t("Өнөөдөр суралцсан", "Studied today")} value={s.activity.active_today} note={t(`7 хоногт ${s.activity.active_7d}`, `${s.activity.active_7d} in 7 days`)} />
        <Tile label={t("Дууссан хичээл (30 хоног)", "Lessons completed (30d)")} value={s.activity.lessons_completed_30d} />
        <Tile label={t("AI үнэлгээ (30 хоног)", "AI feedback (30d)")} value={s.activity.ai_feedback_30d} />
        <Tile label={t("Шинэ бүртгэл (30 хоног)", "Sign-ups (30d)")} value={s.students.new_30d} />
      </div>
      {s.revenue.sandbox_payments > 0 && <p className="text-xs text-slate-500">{t(`Туршилтын (sandbox) ${s.revenue.sandbox_payments} төлбөрийг орлогод тооцоогүй.`, `${s.revenue.sandbox_payments} sandbox payment(s) are excluded from revenue.`)}</p>}
      <div className="grid gap-6 lg:grid-cols-2">
        <Section title={t("Өдөр тутмын идэвхтэй сурагч", "Daily active students")}><DailyBars rows={s.daily} field="active" label={t("Сүүлийн 30 хоног", "Last 30 days")} /></Section>
        <Section title={t("Өдөр тутмын шинэ бүртгэл", "Daily sign-ups")}><DailyBars rows={s.daily} field="signups" label={t("Сүүлийн 30 хоног", "Last 30 days")} /></Section>
      </div>
      <Section title={t("Түвшний тархалт", "Students by level")}>
        {levels.length === 0 ? <p className="text-sm text-slate-500">{t("Одоогоор өгөгдөл алга.", "No data yet.")}</p> : (
          <ul className="space-y-2">
            {levels.map(([lvl, n]) => (
              <li key={lvl} className="flex items-center gap-3 text-sm">
                <span className="w-16 font-semibold text-navy-900">{lvl === "unknown" ? t("Тодорхойгүй", "Unknown") : lvl}</span>
                <span className="h-2 rounded-r bg-sage-500" style={{ width: `${(n / Math.max(...levels.map(([, v]) => v))) * 70}%` }} />
                <span className="tabular-nums text-slate-700">{n}</span>
              </li>
            ))}
          </ul>
        )}
      </Section>
    </div>
  );
}
