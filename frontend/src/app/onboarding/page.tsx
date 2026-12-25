"use client";

import { useRouter } from "next/navigation";
import { useState } from "react";
import { ErrorNote, LanguageToggle, LoadError, Logo, Spinner } from "@/components/ui";
import { api, ApiError } from "@/lib/api";
import { useI18n } from "@/lib/i18n";
import GoalPlanView from "@/components/GoalPlanView";
import { LEVELS } from "@/lib/levels";
import { MeProvider, useMe } from "@/lib/me";
import { safeNext, withNext } from "@/lib/next";
import type { CEFR, Me } from "@/lib/types";

const SOURCES = [["facebook", "Facebook", "Facebook"], ["instagram", "Instagram", "Instagram"], ["internet", "Интернэт", "Internet"],
  ["friend", "Танил", "A friend"], ["ads", "Зарын самбар", "Notice board"], ["other", "Бусад", "Other"]] as const;
const MINUTES = [20, 30, 45, 60, 90, 120];

function Onboarding() {
  const { me, loading, failed, reload, logout } = useMe();
  const { lang } = useI18n();
  const mn = lang === "mn";
  const router = useRouter();
  const [step, setStep] = useState(0);
  const [level, setLevel] = useState<CEFR | null>(me?.profile?.self_reported_level ?? null);
  const [band, setBand] = useState("6.5");
  const [typedName, setName] = useState<string | null>(null);
  const name = typedName ?? me?.user.full_name ?? ""; // the account loads after the first render
  const [age, setAge] = useState("");
  const [source, setSource] = useState("");
  const [goal, setGoal] = useState<"ielts" | "general">("ielts");
  const [targetLevel, setTargetLevel] = useState<CEFR>("B2");
  const [done, setDone] = useState<Me | null>(null);
  const [examDate, setExamDate] = useState("");
  const [minutes, setMinutes] = useState(60);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  if (!me && failed) return <LoadError onRetry={() => void reload()} />;
  if (loading || !me) return <Spinner />;
  // Set when the student came here on the way to a page, e.g. paying for the plan picked on the home page.
  const nextPage = () => new URLSearchParams(window.location.search).get("next");

  async function finish() {
    setBusy(true);
    setError(null);
    try {
      const r = await api.post<Me>("/profile/onboarding", {
        self_reported_level: level, target_band: goal === "ielts" ? band : null, target_exam_date: goal === "ielts" ? examDate || null : null,
        daily_study_minutes: minutes, main_objective: goal === "ielts" ? "ielts_academic" : "general_english",
        full_name: name.trim(), age: Number(age), referral_source: source,
        target_level: goal === "general" ? targetLevel : null,
      });
      setDone(r);
    } catch (e) {
      setError(e instanceof ApiError ? (mn && e.messageMn) || e.message : "Error");
      setBusy(false);
    }
  }

  // Back on the first step: the account was just created, so the way back is to sign out and register again (e.g. a mistyped email).
  async function wrongEmail() {
    const to = withNext("/register", nextPage());
    await logout();
    router.replace(to);
  }

  const bandNum = Number(band);
  const bandOk = bandNum >= 4 && bandNum <= 9 && (bandNum * 2) % 1 === 0;
  const aboutOk = name.trim().length > 0 && Number(age) >= 5 && Number(age) <= 99 && source !== "";
  const stepOk = [aboutOk, goal === "general" || bandOk, !!level, true];
  const steps = [mn ? "Тухай" : "About you", mn ? "Зорилго" : "Goal", mn ? "Түвшин" : "Level", mn ? "Цаг" : "Time"];
  if (done) {
    return (
      <div className="mx-auto max-w-2xl px-5 py-6">
        <div className="flex items-center justify-between"><Logo /><LanguageToggle /></div>
        <h1 className="mt-8 mb-4 text-2xl font-bold text-navy-900">{mn ? "Таны суралцах төлөвлөгөө" : "Your learning plan"}</h1>
        <GoalPlanView />
        <div className="mt-8 flex justify-end">
          <button className="btn-accent" onClick={() => router.replace(safeNext(nextPage(), done.profile?.placement_required ? "/level-test" : "/dashboard"))}>{mn ? "Эхлэх" : "Start learning"}</button>
        </div>
      </div>
    );
  }
  const isFoundation = level === "A0" || level === "A1" || level === "A2";
  return (
    <div className="mx-auto max-w-2xl px-5 py-6">
      <div className="flex items-center justify-between"><Logo /><LanguageToggle /></div>
      <ol className="mt-8 flex gap-2" aria-label="Steps">
        {steps.map((s, i) => (
          <li key={s} className="flex-1">
            <div className={`h-1.5 rounded-full ${i <= step ? "bg-sky-500" : "bg-slate-200"}`} />
            <span className={`mt-1.5 block text-xs font-medium ${i === step ? "text-navy-800" : "text-slate-400"}`}>{s}</span>
          </li>
        ))}
      </ol>

      <div className="mt-8">
        {error && <div className="mb-4"><ErrorNote message={error} /></div>}
        {step === 0 && (
          <section className="space-y-5">
            <h1 className="text-2xl font-bold text-navy-900">{mn ? "Тантай танилцъя" : "Tell us about you"}</h1>
            <p className="rounded-xl bg-slate-50 px-4 py-3 text-sm text-slate-600">
              {mn ? "Бүртгүүлсэн имэйл: " : "Signed up with: "}<strong className="text-slate-900">{me.user.email}</strong>.{" "}
              {mn ? "Буруу имэйл бичсэн бол " : "Typed the wrong email? "}
              <button type="button" onClick={wrongEmail} className="font-semibold text-sage-700 underline">{mn ? "дахин бүртгүүлэх" : "Go back and register again"}</button>
            </p>
            <div><label className="label" htmlFor="nm">{mn ? "Нэр" : "Name"}</label>
              <input id="nm" className="input" maxLength={120} value={name} onChange={(e) => setName(e.target.value)} /></div>
            <div><label className="label" htmlFor="ag">{mn ? "Нас" : "Age"}</label>
              <input id="ag" type="number" inputMode="numeric" min={5} max={99} className="input" value={age} onChange={(e) => setAge(e.target.value)} /></div>
            <div>
              <span className="label">{mn ? "Манай сайтыг хаанаас олж мэдсэн бэ?" : "How did you find our site?"}</span>
              <div className="grid grid-cols-2 gap-2 sm:grid-cols-3">
                {SOURCES.map(([k, m, e]) => (
                  <button key={k} type="button" onClick={() => setSource(k)} aria-pressed={source === k}
                    className={`rounded-xl border px-4 py-3 text-sm font-medium ${source === k ? "border-navy-700 bg-navy-50 text-navy-900" : "border-slate-200 bg-white text-slate-700"}`}>{mn ? m : e}</button>
                ))}
              </div>
            </div>
          </section>
        )}
        {step === 2 && (
          <section>
            <h1 className="text-2xl font-bold text-navy-900">{mn ? "Таны англи хэлний одоогийн түвшин?" : "What is your current English level?"}</h1>
            <p className="mt-1 text-sm text-slate-600">{mn ? "Эргэлзэж байвал доод түвшинг сонгоорой. Дараа нь өөрчилж болно." : "Not sure? Choose the lower level. You can change it later."}</p>
            <div className="mt-6 grid gap-3 sm:grid-cols-2">
              {LEVELS.map((l) => (
                <button key={l.code} type="button" onClick={() => setLevel(l.code)} aria-pressed={level === l.code}
                  className={`card p-4 text-left transition ${level === l.code ? "border-navy-700 ring-2 ring-navy-200" : "hover:border-navy-300"}`}>
                  <div className="flex items-center gap-2">
                    <span className="chip bg-navy-800 text-white">{l.label}</span>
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
            <h1 className="text-2xl font-bold text-navy-900">{mn ? "Англи хэлийг яагаад сурч байна вэ?" : "Why are you learning English?"}</h1>
            <div className="grid gap-3 sm:grid-cols-2">
              {([["ielts", "IELTS оноотой болох", "Get an IELTS score"], ["general", "Англи хэлний ерөнхий мэдлэгээ сайжруулах", "Improve my general English"]] as const).map(([k, m, e]) => (
                <button key={k} type="button" onClick={() => setGoal(k)} aria-pressed={goal === k}
                  className={`card p-4 text-left font-medium ${goal === k ? "border-navy-700 ring-2 ring-navy-200" : "hover:border-navy-300"}`}>{mn ? m : e}</button>
              ))}
            </div>
            {goal === "ielts" ? (
              <>
                <div>
                  <label className="label" htmlFor="band">{mn ? "Зорьж буй IELTS оноо (4.0 - 9.0)" : "Target IELTS score (4.0 - 9.0)"}</label>
                  <input id="band" type="number" inputMode="decimal" min={4} max={9} step={0.5} className="input max-w-40" value={band} onChange={(e) => setBand(e.target.value)} />
                  {!bandOk && <p className="mt-1 text-xs text-red-700">{mn ? "4.0-9.0 хооронд, 0.5-аар бич." : "Enter a score from 4.0 to 9.0 in steps of 0.5."}</p>}
                </div>
                <div>
                  <label className="label" htmlFor="date">{mn ? "Шалгалт өгөх огноо (заавал биш)" : "Exam date (optional)"}</label>
                  <input id="date" type="date" className="input" value={examDate} min={new Date().toISOString().slice(0, 10)} onChange={(e) => setExamDate(e.target.value)} />
                </div>
              </>
            ) : (
              <div>
                <span className="label">{mn ? "Хүрэхийг хүсэж буй түвшин" : "The level you want to reach"}</span>
                <div className="grid grid-cols-2 gap-2 sm:grid-cols-3">
                  {LEVELS.filter((l) => l.code !== "A0").map((l) => (
                    <button key={l.code} type="button" onClick={() => setTargetLevel(l.code)} aria-pressed={targetLevel === l.code}
                      className={`rounded-xl border px-4 py-3 text-left ${targetLevel === l.code ? "border-navy-700 bg-navy-50" : "border-slate-200 bg-white"}`}>
                      <span className="font-bold text-navy-900">{l.code}</span> <span className="text-sm text-slate-600">{mn ? l.mn : l.en}</span>
                    </button>
                  ))}
                </div>
              </div>
            )}
          </section>
        )}
        {step === 3 && (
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
        <button className="btn-ghost" onClick={() => (step === 0 ? wrongEmail() : setStep(step - 1))}>{mn ? "Буцах" : "Back"}</button>
        {step < 3 ? (
          <button className="btn-primary" onClick={() => { setStep(step + 1); window.scrollTo(0, 0); }} disabled={!stepOk[step]}>{mn ? "Үргэлжлүүлэх" : "Continue"}</button>
        ) : (
          <button className="btn-accent" onClick={finish} disabled={busy || !level}>{busy ? "…" : mn ? "Төлөвлөгөө харах" : "See my plan"}</button>
        )}
      </div>
    </div>
  );
}

export default function OnboardingPage() {
  return <MeProvider><Onboarding /></MeProvider>;
}
