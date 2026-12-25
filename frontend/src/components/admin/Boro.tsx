"use client";

import { useEffect, useState } from "react";
import { api } from "@/lib/api";
import { errText, Notice, Section, useMn } from "./common";

type Boro = { mode: "off" | "admin" | "members"; model: string; daily_limit: number; monthly_budget_usd: number;
  key_set: boolean; spent_usd: number; questions: number; students: number };

/** BORO, the paid AI chat helper: who sees it, how much it may cost and what it has cost this month. */
export function BoroSettings() {
  const { mn, t } = useMn();
  const [s, setS] = useState<Boro | null>(null);
  const [msg, setMsg] = useState<{ kind: "ok" | "error"; text: string } | null>(null);
  const [busy, setBusy] = useState(false);
  useEffect(() => { api.get<Boro>("/admin/boro").then(setS).catch((err) => setMsg({ kind: "error", text: errText(err, mn) })); }, [mn]);

  async function save(e: React.FormEvent) {
    e.preventDefault();
    if (!s) return;
    setBusy(true);
    try {
      setS(await api.put<Boro>("/admin/boro", { mode: s.mode, model: s.model, daily_limit: s.daily_limit, monthly_budget_usd: s.monthly_budget_usd }));
      setMsg({ kind: "ok", text: t("Хадгаллаа. Хуудсаа дахин ачаалбал харагдана.", "Saved. Reload the page to see the change.") });
    } catch (err) { setMsg({ kind: "error", text: errText(err, mn) }); }
    finally { setBusy(false); }
  }
  return (
    <div className="mt-6"><Section title={t("BORO AI туслах", "BORO AI helper")}>
      {s && (
        <form onSubmit={save} className="space-y-4 text-sm">
          {!s.key_set && <Notice kind="error">{t("AI түлхүүр оруулаагүй тул BORO ажиллахгүй. Render дээр ielts-path-api → Environment хэсэгт ANTHROPIC_API_KEY-г оруулна уу.", "BORO can't answer yet because there is no AI key. In Render, open ielts-path-api → Environment and add ANTHROPIC_API_KEY.")}</Notice>}
          <p className="text-slate-700">{t(`Энэ сард: $${s.spent_usd.toFixed(2)} / $${s.monthly_budget_usd}, ${s.questions} асуулт, ${s.students} хэрэглэгч.`, `This month: $${s.spent_usd.toFixed(2)} of $${s.monthly_budget_usd}, ${s.questions} questions from ${s.students} people.`)}</p>
          <div className="grid gap-4 sm:grid-cols-2">
            <div><label className="label" htmlFor="bo-mode">{t("Хэнд харагдах", "Who can use it")}</label>
              <select id="bo-mode" className="input" value={s.mode} onChange={(e) => setS({ ...s, mode: e.target.value as Boro["mode"] })}>
                <option value="off">{t("Унтраалттай", "Off")}</option>
                <option value="admin">{t("Зөвхөн админ (турших)", "Only admins (to try it)")}</option>
                <option value="members">{t("Гишүүд", "Members")}</option>
              </select></div>
            <div><label className="label" htmlFor="bo-model">{t("AI загвар", "AI model")}</label>
              <select id="bo-model" className="input" value={s.model} onChange={(e) => setS({ ...s, model: e.target.value })}>
                <option value="claude-sonnet-5-6">Claude Sonnet 5.6 ({t("илүү чадвартай", "more capable")})</option>
                <option value="claude-haiku-5-5">Claude Haiku 5.5 ({t("хамгийн хямд", "cheapest")})</option>
              </select></div>
            <div><label className="label" htmlFor="bo-day">{t("Нэг сурагчийн өдрийн асуулт", "Questions per student per day")}</label>
              <input id="bo-day" type="number" required min={1} max={100} className="input" value={s.daily_limit || ""} onChange={(e) => setS({ ...s, daily_limit: Number(e.target.value) })} /></div>
            <div><label className="label" htmlFor="bo-usd">{t("Сарын төсөв (ам.доллар)", "Monthly budget (US dollars)")}</label>
              <input id="bo-usd" type="number" required min={1} max={1000} className="input" value={s.monthly_budget_usd || ""} onChange={(e) => setS({ ...s, monthly_budget_usd: Number(e.target.value) })} /></div>
          </div>
          <p className="text-xs text-slate-600">{t("Төсөв дуусвал BORO дараагийн сар хүртэл амарна.", "When the budget is used up, BORO rests until next month.")}</p>
          <button className="btn-primary" disabled={busy}>{t("Хадгалах", "Save")}</button>
        </form>
      )}
      {msg && <div className="mt-3"><Notice kind={msg.kind}>{msg.text}</Notice></div>}
    </Section></div>
  );
}
