"use client";

import Link from "next/link";
import { useState } from "react";
import { ErrorNote, PageHeader, Spinner } from "@/components/ui";
import { api, ApiError } from "@/lib/api";
import { useI18n } from "@/lib/i18n";
import { LEVELS, OBJECTIVES } from "@/lib/levels";
import { useMe } from "@/lib/me";
import type { Me } from "@/lib/types";

export default function ProfilePage() {
  const { me, reload } = useMe();
  const { t, lang, setLang, locked } = useI18n();
  const mn = lang === "mn";
  const [form, setForm] = useState(() => ({
    full_name: me?.user.full_name ?? "", target_band: me?.profile?.target_band ?? "6.5",
    target_exam_date: me?.profile?.target_exam_date ?? "", daily_study_minutes: me?.profile?.daily_study_minutes ?? 60,
    main_objective: me?.profile?.main_objective ?? "ielts_academic", reminder_time: me?.profile?.reminder_time ?? "",
  }));
  const [msg, setMsg] = useState<string | null>(null);
  const [err, setErr] = useState<string | null>(null);
  if (!me) return <Spinner />;
  const level = me.profile?.current_level ?? me.profile?.self_reported_level;

  async function save(e: React.FormEvent) {
    e.preventDefault();
    setMsg(null); setErr(null);
    try {
      await api.patch<Me>("/profile", { ...form, target_exam_date: form.target_exam_date || null, reminder_time: form.reminder_time || null,
        preferred_language: lang });
      await reload();
      setMsg(t("common.saved"));
    } catch (e) { setErr(e instanceof ApiError ? (mn && e.messageMn) || e.message : t("common.error")); }
  }

  async function changeLevel(code: string) {
    setMsg(null); setErr(null);
    try {
      const r = await api.post<Me>("/profile/level", { level: code });
      await reload();
      setMsg(r.profile?.placement_required ? (mn ? "B1+ түвшинд түвшин тогтоох шалгалт шаардлагатай." : "B1+ requires the placement test.") : t("common.saved"));
    } catch (e) { setErr(e instanceof ApiError ? (mn && e.messageMn) || e.message : t("common.error")); }
  }

  return (
    <div className="mx-auto max-w-2xl space-y-6">
      <PageHeader title={t("nav.profile")} subtitle={me.user.email} />
      {msg && <div className="rounded-xl bg-sage-50 px-4 py-3 text-sm text-sage-700" role="status">{msg}</div>}
      {err && <ErrorNote message={err} />}

      <section className="card p-5">
        <h2 className="mb-1 font-semibold text-navy-900">{mn ? "Суралцах түвшин" : "Learning level"}</h2>
        <p className="mb-4 text-sm text-slate-600">
          {mn ? "Pre-A1, A1, A2 түвшинг чөлөөтэй сольж болно. B1 болон түүнээс дээш түвшинд түвшин тогтоох шалгалтаар тогтооно." : "You can switch between Pre-A1, A1 and A2 freely. B1 and above is set by the placement test."}
        </p>
        <div className="grid grid-cols-3 gap-2 sm:grid-cols-7">
          {LEVELS.map((l) => (
            <button key={l.code} type="button" onClick={() => changeLevel(l.code)} aria-pressed={level === l.code}
              className={`rounded-xl border py-2.5 text-sm font-semibold ${level === l.code ? "border-navy-800 bg-navy-800 text-white" : "border-slate-200 bg-white text-slate-700 hover:border-navy-300"}`}>
              {l.label}
            </button>
          ))}
        </div>
        <Link href="/level-test" className="mt-4 inline-block text-sm font-semibold text-sage-700 hover:underline">
          {mn ? "Түвшин тогтоох шалгалт өгөх →" : "Take the placement test →"}
        </Link>
      </section>

      <form onSubmit={save} className="card space-y-4 p-5">
        <div>
          <label className="label" htmlFor="n">{t("auth.name")}</label>
          <input id="n" className="input" value={form.full_name} onChange={(e) => setForm({ ...form, full_name: e.target.value })} />
        </div>
        {!locked && <div>
          <span className="label">{mn ? "Интерфейсийн хэл" : "Interface language"}</span>
          <div className="flex gap-2">
            {(["mn", "en"] as const).map((l) => (
              <button key={l} type="button" onClick={() => setLang(l)} aria-pressed={lang === l}
                className={`rounded-xl border px-4 py-2 text-sm font-medium ${lang === l ? "border-navy-800 bg-navy-50 text-navy-900" : "border-slate-200"}`}>
                {l === "mn" ? "Монгол" : "English"}
              </button>
            ))}
          </div>
        </div>}
        <div className="grid gap-4 sm:grid-cols-2">
          <div>
            <label className="label" htmlFor="b">{mn ? "Зорилтот IELTS оноо" : "Target IELTS band"}</label>
            <select id="b" className="input" value={form.target_band} onChange={(e) => setForm({ ...form, target_band: e.target.value })}>
              {["4.0", "4.5", "5.0", "5.5", "6.0", "6.5", "7.0", "7.5", "8.0", "8.5", "9.0"].map((b) => <option key={b}>{b}</option>)}
            </select>
          </div>
          <div>
            <label className="label" htmlFor="d">{mn ? "Шалгалтын огноо" : "Exam date"}</label>
            <input id="d" type="date" className="input" value={form.target_exam_date} onChange={(e) => setForm({ ...form, target_exam_date: e.target.value })} />
          </div>
          <div>
            <label className="label" htmlFor="m">{mn ? "Өдөрт суралцах минут" : "Daily study minutes"}</label>
            <input id="m" type="number" min={10} max={300} step={5} className="input" value={form.daily_study_minutes}
              onChange={(e) => setForm({ ...form, daily_study_minutes: Number(e.target.value) })} />
          </div>
          <div>
            <label className="label" htmlFor="r">{mn ? "Сануулах цаг" : "Daily reminder time"}</label>
            <input id="r" type="time" className="input" value={form.reminder_time} onChange={(e) => setForm({ ...form, reminder_time: e.target.value })} />
          </div>
        </div>
        <div>
          <label className="label" htmlFor="o">{mn ? "Гол зорилго" : "Main objective"}</label>
          <select id="o" className="input" value={form.main_objective} onChange={(e) => setForm({ ...form, main_objective: e.target.value })}>
            {OBJECTIVES.map((o) => <option key={o.code} value={o.code}>{mn ? o.mn : o.en}</option>)}
          </select>
        </div>
        <button className="btn-primary">{t("common.save")}</button>
      </form>
    </div>
  );
}
