"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { useCallback, useEffect, useState } from "react";
import { AudioPlayer } from "@/components/lesson/AudioPlayer";
import { QuestionInput } from "@/components/lesson/ExerciseView";
import { ErrorNote, LoadError, PageHeader, Spinner } from "@/components/ui";
import { api, ApiError } from "@/lib/api";
import { useI18n } from "@/lib/i18n";
import { useMe } from "@/lib/me";
import type { ExercisePublic } from "@/lib/types";

type Section = ExercisePublic & { section: string };
type Data = {
  assessment: { id: string; title: string; title_mn: string | null; description: string | null; description_mn: string | null;
                time_limit_minutes: number | null; sections: Section[] };
  attempt: { id: string; started_at: string } | null;
  last_result: { attempt_id: string; estimated_cefr: string; created_at: string } | null;
};
type Ans = { key?: string; text?: string };

const SECTION_MN: Record<string, string> = { grammar: "Дүрэм", writing: "Бичих", listening: "Сонсох" };

export default function PlacementPage() {
  const { t, pick, lang } = useI18n();
  const mn = lang === "mn";
  const router = useRouter();
  const { reload } = useMe();
  const [data, setData] = useState<Data | null>(null);
  const [attempt, setAttempt] = useState<{ id: string; started_at: string } | null>(null);
  const [step, setStep] = useState(0);
  const [answers, setAnswers] = useState<Record<string, Ans>>({});
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const [now, setNow] = useState(Date.now());

  const [failed, setFailed] = useState(false);
  const load = useCallback(() => {
    setFailed(false);
    api.get<Data>("/placement").then((d) => { setData(d); if (d.attempt) setAttempt(d.attempt); }).catch(() => setFailed(true));
  }, []);
  useEffect(load, [load]);
  useEffect(() => {
    if (!attempt) return;
    const saved = window.localStorage.getItem(`ip_place_${attempt.id}`);
    if (saved) setAnswers(JSON.parse(saved));
    const id = window.setInterval(() => setNow(Date.now()), 1000);
    return () => window.clearInterval(id);
  }, [attempt]);
  useEffect(() => {
    if (attempt) window.localStorage.setItem(`ip_place_${attempt.id}`, JSON.stringify(answers));
  }, [answers, attempt]);

  if (failed) return <LoadError onRetry={load} />;
  if (!data) return <Spinner />;
  const a = data.assessment;
  const err = (e: unknown) => setError(e instanceof ApiError ? (mn && e.messageMn) || e.message : t("common.error"));

  async function start() {
    setBusy(true);
    try { setAttempt(await api.post<{ id: string; started_at: string }>("/placement/start")); } catch (e) { err(e); }
    setBusy(false);
  }

  async function submit() {
    if (!attempt) return;
    setBusy(true);
    setError(null);
    try {
      await api.post(`/placement/attempts/${attempt.id}/submit`, {
        answers: Object.entries(answers).map(([question_id, v]) => ({ question_id, ...v })),
      });
      window.localStorage.removeItem(`ip_place_${attempt.id}`);
      await reload();
      router.replace(`/placement/result/${attempt.id}`);
    } catch (e) { err(e); setBusy(false); }
  }

  if (!attempt) {
    return (
      <div className="mx-auto max-w-2xl">
        <PageHeader title={pick(a.title, a.title_mn)} />
        <section className="card p-6">
          <p className="text-slate-700">{pick(a.description, a.description_mn)}</p>
          <p className="mt-2 rounded-xl bg-sage-50 px-4 py-2.5 text-sm text-sage-900">
            {mn ? "Энэ бол B1 болон түүнээс дээш түвшинд нэвтрэх шалгалт. B1-д хүрэхгүй бол A2, A1 эсвэл Pre-A1 (A0) түвшнээс суралцаж эхэлнэ."
                : "This is the entry test for B1 and above. If you don't reach B1, you start at A2, A1 or Pre-A1 (A0)."}
          </p>
          <ol className="mt-5 grid gap-3 sm:grid-cols-3">
            {a.sections.map((s, i) => (
              <li key={s.id} className="rounded-2xl bg-slate-50 p-4">
                <span className="text-xs font-bold text-sky-600">{i + 1}</span>
                <p className="font-semibold text-navy-900">{mn ? SECTION_MN[s.section] ?? s.title : s.title}</p>
                <p className="text-xs text-slate-500">{s.questions.length} {mn ? "асуулт" : "questions"}</p>
              </li>
            ))}
          </ol>
          <p className="mt-5 text-sm text-slate-600">⏱ {a.time_limit_minutes} {mn ? "минут. Хариултууд тань автоматаар хадгалагдана." : "minutes. Your answers are saved as you go."}</p>
          {error && <div className="mt-4"><ErrorNote message={error} /></div>}
          <button className="btn-primary mt-6 w-full py-3 sm:w-auto" onClick={start} disabled={busy}>{mn ? "Шалгалт эхлүүлэх" : "Start the test"}</button>
        </section>
        {data.last_result && (
          <p className="mt-4 text-center text-sm text-slate-600">
            {mn ? "Сүүлийн үр дүн" : "Last result"}: <strong>{data.last_result.estimated_cefr}</strong> ·{" "}
            <Link className="font-semibold text-sage-700 hover:underline" href={`/placement/result/${data.last_result.attempt_id}`}>{mn ? "Тайлан харах" : "View report"}</Link>
          </p>
        )}
      </div>
    );
  }

  const section = a.sections[step];
  const left = a.time_limit_minutes ? Math.max(0, a.time_limit_minutes * 60 - Math.floor((now - new Date(attempt.started_at).getTime()) / 1000)) : null;
  const answered = section.questions.filter((q) => answers[q.id]?.key || answers[q.id]?.text?.trim()).length;
  const last = step === a.sections.length - 1;

  return (
    <div className="mx-auto max-w-3xl">
      <div className="sticky top-[3.6rem] z-10 -mx-4 mb-5 flex items-center justify-between gap-2 border-b border-slate-200 bg-slate-50/95 px-4 py-3 backdrop-blur lg:top-[3.3rem]">
        <div className="flex gap-1.5">
          {a.sections.map((s, i) => (
            <button key={s.id} onClick={() => setStep(i)} className={`chip ${i === step ? "bg-navy-800 text-white" : "bg-white text-slate-600 border border-slate-200"}`}>
              {i + 1}. {mn ? SECTION_MN[s.section] ?? s.title : s.title}
            </button>
          ))}
        </div>
        {left !== null && (
          <span className={`text-sm font-semibold tabular-nums ${left < 300 ? "text-red-700" : "text-navy-900"}`}>
            {String(Math.floor(left / 60)).padStart(2, "0")}:{String(left % 60).padStart(2, "0")}
          </span>
        )}
      </div>

      <section className="card p-5 sm:p-6">
        <h2 className="text-xl font-semibold text-navy-900">{mn ? SECTION_MN[section.section] ?? section.title : section.title}</h2>
        <p className="mt-1 text-sm text-slate-600">{pick(section.instructions_en, section.instructions_mn)}</p>
        {section.has_audio_transcript && (
          <div className="mt-4"><AudioPlayer exerciseId={section.id} audioUrl={section.audio_url} hasScript hasFile={section.has_audio_file} maxPlays={section.max_plays} /></div>
        )}
        <ol className="mt-6 space-y-6">
          {section.questions.map((q, i) => (
            <li key={q.id}>
              <p id={`${q.id}-p`} className="mb-2 font-medium text-slate-900"><span className="mr-2 text-slate-400">{i + 1}.</span>{q.prompt}</p>
              {q.prompt_mn && <p className="-mt-1 mb-2 text-sm text-slate-500" lang="mn">{q.prompt_mn}</p>}
              <QuestionInput q={q} a={answers[q.id] ?? {}} set={(v) => setAnswers({ ...answers, [q.id]: v })} disabled={busy} />
            </li>
          ))}
        </ol>
      </section>

      {error && <div className="mt-4"><ErrorNote message={error} /></div>}
      <div className="mt-6 flex items-center justify-between gap-3">
        <button className="btn-ghost" disabled={step === 0} onClick={() => setStep(step - 1)}>← {t("common.back")}</button>
        <span className="text-sm text-slate-500">{answered}/{section.questions.length}</span>
        {last ? (
          <button className="btn-accent" onClick={submit} disabled={busy}>{busy ? t("common.loading") : mn ? "Дуусгаж илгээх" : "Finish and submit"}</button>
        ) : (
          <button className="btn-primary" onClick={() => { setStep(step + 1); window.scrollTo(0, 0); }}>{t("common.next")} →</button>
        )}
      </div>
    </div>
  );
}
