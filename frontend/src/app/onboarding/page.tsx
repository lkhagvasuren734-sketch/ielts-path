"use client";

import { useRouter } from "next/navigation";
import { useState } from "react";
import { ErrorNote, LanguageToggle, Logo, Spinner } from "@/components/ui";
import { api, ApiError } from "@/lib/api";
import { useI18n } from "@/lib/i18n";
import { LEVELS, OBJECTIVES } from "@/lib/levels";
import { MeProvider, useMe } from "@/lib/me";
import type { CEFR, Me } from "@/lib/types";

const BANDS = ["4.0", "4.5", "5.0", "5.5", "6.0", "6.5", "7.0", "7.5", "8.0", "8.5", "9.0"];
const MINUTES = [20, 30, 45, 60, 90, 120];

function Onboarding() {
  const { me, loading } = useMe();
  const { lang } = useI18n();
  const mn = lang === "mn";
  const router = useRouter();
  const [step, setStep] = useState(0);
  const [level, setLevel] = useState<CEFR | null>(me?.profile?.self_reported_level ?? null);
  const [band, setBand] = useState("6.5");
  const [examDate, setExamDate] = useState("");
  const [minutes, setMinutes] = useState(60);
  const [objective, setObjective] = useState("ielts_academic");
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  if (loading || !me) return <Spinner />;

  async function finish() {
    setBusy(true);
    setError(null);
    try {
      const r = await api.post<Me>("/profile/onboarding", {
        self_reported_level: level, target_band: band, target_exam_date: examDate || null,
        daily_study_minutes: minutes, main_objective: objective,
      });
      router.replace(r.profile?.placement_required ? "/placement" : "/dashboard");
    } catch (e) {
      setError(e instanceof ApiError ? (mn && e.messageMn) || e.message : "Error");
      setBusy(false);
    }
  }

  const steps = [mn ? "Түвшин" : "Level", mn ? "Зорилго" : "Goal", mn ? "Цаг" : "Time"];
  const isFoundation = level === "A1" || level === "A2";
  return (
    <div className="mx-auto max-w-2xl px-5 py-6">
      <div className="flex items-center justify-between"><Logo /><LanguageToggle /></div>
      <ol className="mt-8 flex gap-2" aria-label="Steps">
        {steps.map((s, i) => (
          <li key={s} className="flex-1">
            <div className={`h-1.5 rounded-full ${i <= step ? "bg-sage-500" : "bg-slate-200"}`} />
            <span className={`mt-1.5 block text-xs font-medium ${i === step ? "text-navy-800" : "text-slate-400"}`}>{s}</span>
          </li>
        ))}
      </ol>

      <div className="mt-8">
        {error && <div className="mb-4"><ErrorNote message={error} /></div>}
        {step === 0 && (
          <section>
            <h1 className="text-2xl font-bold text-navy-900">{mn ? "Таны англи хэлний одоогийн түвшин?" : "What is your current English level?"}</h1>
            <p className="mt-1 text-sm text-slate-600">{mn ? "Эргэлзэж байвал доод түвшинг сонгоорой. Дараа нь өөрчилж болно." : "Not sure? Choose the lower level. You can change it later."}</p>
            <div className="mt-6 grid gap-3 sm:grid-cols-2">
              {LEVELS.map((l) => (
                <button key={l.code} type="button" onClick={() => setLevel(l.code)} aria-pressed={level === l.code}
                  className={`card p-4 text-left transition ${level === l.code ? "border-navy-700 ring-2 ring-navy-200" : "hover:border-navy-300"}`}>
                  <div className="flex items-center gap-2">
                    <span className="chip bg-navy-800 text-white">{l.code}</span>
                    <span className="font-semibold text-navy-900">{mn ? l.mn : l.en}</span>
                  </div>
                  <p className="mt-2 text-sm text-slate-600">{mn ? l.descMn : l.descEn}</p>
                </button>
              ))}
            </div>
            {level && (
              <div className={`mt-5 rounded-xl px-4 py-3 text-sm ${isFoundation ? "bg-sage-50 text-sage-700" : "bg-navy-50 text-navy-800"}`}>
                {isFoundation
                  ? mn ? "Та шууд суралцаж эхэлнэ. Суурь дүрэм, үгсийн сан, өгүүлбэр зүйгээс эхэлнэ. Хүссэн үедээ түвшин тогтоох шалгалт өгч болно."
                       : "You can start learning right away with foundation grammar, vocabulary and sentence building. Take the placement test whenever you like."
                  : mn ? "Таны суралцах замыг тодорхойлохын тулд богино түвшин тогтоох шалгалт (Дүрэм, Бичих, Сонсох, ~30 мин) өгнө."
                       : "You'll take a short placement test (Grammar, Writing, Listening, ~30 min) so we can build your personal learning path."}
              </div>
            )}
          </section>
        )}
        {step === 1 && (
          <section className="space-y-6">
            <h1 className="text-2xl font-bold text-navy-900">{mn ? "Таны зорилго" : "Your goal"}</h1>
            <div>
              <span className="label">{mn ? "Гол зорилго" : "Main objective"}</span>
              <div className="grid gap-2 sm:grid-cols-2">
                {OBJECTIVES.map((o) => (
                  <button key={o.code} type="button" onClick={() => setObjective(o.code)} aria-pressed={objective === o.code}
                    className={`rounded-xl border px-4 py-3 text-left text-sm font-medium ${objective === o.code ? "border-navy-700 bg-navy-50 text-navy-900" : "border-slate-200 bg-white text-slate-700"}`}>
                    {mn ? o.mn : o.en}
                  </button>
                ))}
              </div>
            </div>
            <div>
              <label className="label" htmlFor="band">{mn ? "Зорилтот IELTS оноо" : "Target IELTS band"}</label>
              <select id="band" className="input" value={band} onChange={(e) => setBand(e.target.value)}>
                {BANDS.map((b) => <option key={b}>{b}</option>)}
              </select>
            </div>
            <div>
              <label className="label" htmlFor="date">{mn ? "Шалгалт өгөх огноо (заавал биш)" : "Exam date (optional)"}</label>
              <input id="date" type="date" className="input" value={examDate} min={new Date().toISOString().slice(0, 10)}
                onChange={(e) => setExamDate(e.target.value)} />
            </div>
          </section>
        )}
        {step === 2 && (
          <section>
            <h1 className="text-2xl font-bold text-navy-900">{mn ? "Өдөрт хэдэн минут суралцах вэ?" : "How much time can you study each day?"}</h1>
            <p className="mt-1 text-sm text-slate-600">{mn ? "Бид таны өдөр тутмын төлөвлөгөөг үүнд тохируулна." : "We'll fit your daily plan to this."}</p>
            <div className="mt-6 grid grid-cols-3 gap-3">
              {MINUTES.map((m) => (
                <button key={m} type="button" onClick={() => setMinutes(m)} aria-pressed={minutes === m}
                  className={`card py-5 text-center ${minutes === m ? "border-navy-700 ring-2 ring-navy-200" : ""}`}>
                  <span className="block text-2xl font-bold text-navy-900">{m}</span>
                  <span className="text-xs text-slate-500">{mn ? "минут" : "minutes"}</span>
                </button>
              ))}
            </div>
          </section>
        )}
      </div>

      <div className="mt-10 flex justify-between">
        <button className="btn-ghost" onClick={() => setStep(step - 1)} disabled={step === 0}>{mn ? "Буцах" : "Back"}</button>
        {step < 2 ? (
          <button className="btn-primary" onClick={() => setStep(step + 1)} disabled={!level}>{mn ? "Үргэлжлүүлэх" : "Continue"}</button>
        ) : (
          <button className="btn-accent" onClick={finish} disabled={busy || !level}>{busy ? "…" : mn ? "Эхлэх" : "Start learning"}</button>
        )}
      </div>
    </div>
  );
}

export default function OnboardingPage() {
  return <MeProvider><Onboarding /></MeProvider>;
}
