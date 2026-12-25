"use client";

import Link from "next/link";
import { useParams } from "next/navigation";
import { useEffect, useState } from "react";
import { ExerciseSummary } from "@/components/lesson/ExerciseSummary";
import { TextNotes } from "@/components/TextNotes";
import { ErrorNote, ProgressBar, Spinner } from "@/components/ui";
import { api, ApiError } from "@/lib/api";
import { useI18n } from "@/lib/i18n";
import { useMe } from "@/lib/me";
import type { Bilingual, TextNote } from "@/lib/types";

type QR = { n: number; part: number; type: string; prompt: string; your_answer: string | null; correct_answer: string | null; is_correct: boolean; explanation: string | null; explanation_mn: string | null; diagnosis?: Bilingual | null };
type Task = { title: string; prompt: string; part?: number; text: string; words: number; min_words: number; band: number; bands: Record<string, number>; flags: string[]; tips: { en: string; mn: string }[]; notes?: TextNote[]; model_answer?: string | null;
  structure?: { checks: { key: string; ok: boolean; en: string; mn: string }[]; ok: number; total: number; profile_en: string; profile_mn: string };
  data?: { coverage: number; covered: { en: string; mn: string }[]; missed: { en: string; mn: string }[]; wrong_numbers: string[]; overview: boolean } };
type Attempt = {
  id: string; band: number; seconds_used: number | null; test: { slug: string; skill: string; title: string; title_mn: string | null };
  result: { skill: string; raw?: number; total?: number; percent?: number; parts?: { title: string; correct: number; total: number }[];
    types?: { type: string; label: string; label_mn: string | null; correct: number; total: number; advice?: string | null }[]; questions?: QR[]; focus?: Bilingual | null; tasks?: Task[] };
};

const CRIT: Record<string, { en: string; mn: string }> = {
  task: { en: "Task achievement / response", mn: "Даалгаврын биелэлт" }, coherence: { en: "Coherence & cohesion", mn: "Уялдаа, холбоо" },
  lexical: { en: "Lexical resource", mn: "Үгсийн сан" }, grammar: { en: "Grammar range & accuracy", mn: "Дүрмийн хүрээ, нарийвчлал" },
  fluency: { en: "Fluency & coherence (estimated from text)", mn: "Урсгал, уялдаа (бичвэрээс тооцсон)" },
};

export default function ResultPage() {
  const { id } = useParams<{ id: string }>();
  const { lang } = useI18n();
  const mn = lang === "mn";
  const [a, setA] = useState<Attempt | null>(null);
  const [error, setError] = useState<ApiError | null>(null);
  const [filter, setFilter] = useState<"all" | "wrong" | "right">("all");

  useEffect(() => { api.get<Attempt>(`/ielts-tests/attempts/${id}`).then(setA).catch(setError); }, [id]);
  if (error) return <ErrorNote message={(mn && error.messageMn) || error.message} />;
  if (!a) return <Spinner />;
  const r = a.result;
  const objective = r.skill === "listening" || r.skill === "reading";
  const qs = (r.questions ?? []).filter((q) => filter === "all" || (filter === "wrong" ? !q.is_correct : q.is_correct));
  const weakest = [...(r.types ?? [])].filter((t) => t.correct < t.total).sort((x, y) => x.correct / x.total - y.correct / y.total)[0];

  return (
    <div className="mx-auto max-w-4xl space-y-6">
      <div className="rounded-2xl bg-navy-900 p-6 text-white">
        <p className="text-sm text-navy-200">{(mn && a.test.title_mn) || a.test.title}</p>
        <div className="mt-2 flex flex-wrap items-end gap-6">
          <div><div className="text-5xl font-extrabold">{a.band.toFixed(1)}</div><div className="text-xs text-navy-200">{mn ? "Тооцоолсон band" : "Estimated band"}</div></div>
          {objective && <div><div className="text-3xl font-bold">{r.raw} / {r.total}</div><div className="text-xs text-navy-200">{mn ? "Зөв хариулт" : "Correct answers"} · {r.percent}%</div></div>}
          {a.seconds_used != null && <div><div className="text-3xl font-bold">{Math.round(a.seconds_used / 60)}′</div><div className="text-xs text-navy-200">{mn ? "Зарцуулсан хугацаа" : "Time used"}</div></div>}
        </div>
        <p className="mt-3 text-xs text-navy-200">{mn ? "Энэ нь тооцоолсон дүн бөгөөд албан ёсны IELTS band биш." : "This is an estimate, not an official IELTS band."}</p>
      </div>

      <FullPlanOffer mn={mn} />
      {objective && (
        <>
          <section className="grid gap-4 sm:grid-cols-2">
            <div className="rounded-2xl border border-slate-200 bg-white p-5">
              <h2 className="mb-3 font-semibold text-navy-900">{mn ? "Хэсэг тус бүр" : "By section"}</h2>
              {r.parts?.map((p, i) => (
                <div key={i} className="mb-3"><div className="flex justify-between text-sm"><span>{p.title}</span><b>{p.correct}/{p.total}</b></div><ProgressBar value={(100 * p.correct) / p.total} /></div>
              ))}
            </div>
            <div className="rounded-2xl border border-slate-200 bg-white p-5">
              <h2 className="mb-3 font-semibold text-navy-900">{mn ? "Асуултын төрлөөр" : "By question type"}</h2>
              {r.types?.map((t) => (
                <div key={t.type} className="mb-3"><div className="flex justify-between text-sm"><span>{(mn && t.label_mn) || t.label}</span><b>{t.correct}/{t.total}</b></div>
                  <ProgressBar value={(100 * t.correct) / t.total} color={t.correct === t.total ? "bg-sage-500" : t.correct / t.total >= 0.5 ? "bg-amber-500" : "bg-red-500"} /></div>
              ))}
            </div>
          </section>
          {weakest && <p className="rounded-xl border border-amber-200 bg-amber-50 px-4 py-3 text-sm text-amber-900">
            {mn ? `Хамгийн их алдсан төрөл: ${weakest.label_mn || weakest.label} (${weakest.correct}/${weakest.total}). Энэ төрлийн дасгалыг давтаарай.` : `Weakest question type: ${weakest.label} (${weakest.correct}/${weakest.total}). ${weakest.advice ?? "Practise this type next."}`}</p>}

          <ExerciseSummary focus={r.focus} />

          <section className="space-y-3">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <h2 className="font-semibold text-navy-900">{mn ? "Хариултаа эргэж харах" : "Review your answers"}</h2>
              <div className="flex gap-2">
                {(["all", "wrong", "right"] as const).map((f) => (
                  <button key={f} onClick={() => setFilter(f)} aria-pressed={filter === f}
                    className={`rounded-full border px-3 py-1 text-sm ${filter === f ? "border-navy-800 bg-navy-800 text-white" : "border-slate-300 bg-white"}`}>
                    {f === "all" ? (mn ? "Бүгд" : "All") : f === "wrong" ? (mn ? "Буруу" : "Wrong") : (mn ? "Зөв" : "Correct")}
                  </button>
                ))}
              </div>
            </div>
            {qs.map((q) => (
              <div key={q.n} className={`rounded-xl border p-4 ${q.is_correct ? "border-sage-200 bg-sage-50" : "border-red-200 bg-red-50"}`}>
                <p className="font-medium"><span className="mr-2">{q.is_correct ? "✓" : "✗"}</span>{q.n}. {q.prompt}</p>
                <p className="mt-1 text-sm">{mn ? "Таны хариулт" : "Your answer"}: <b>{q.your_answer ?? (mn ? "(хариулаагүй)" : "(no answer)")}</b></p>
                {!q.is_correct && <p className="text-sm">{mn ? "Зөв хариулт" : "Correct answer"}: <b className="text-sage-700">{q.correct_answer}</b></p>}
                {!q.is_correct && q.your_answer && q.diagnosis && <p className="mt-1 text-sm font-medium text-navy-900">{(mn && q.diagnosis.mn) || q.diagnosis.en}</p>}
                {((mn && q.explanation_mn) || q.explanation) && <p className="mt-1 text-sm text-slate-600">{(mn && q.explanation_mn) || q.explanation}</p>}
              </div>
            ))}
            {qs.length === 0 && <p className="text-sm text-slate-500">{mn ? "Энэ шүүлтүүрт асуулт алга." : "No questions in this filter."}</p>}
          </section>
        </>
      )}

      {!objective && r.tasks?.map((t, i) => (
        <section key={i} className="space-y-3 rounded-2xl border border-slate-200 bg-white p-5">
          <div className="flex items-center justify-between"><h2 className="font-semibold text-navy-900">{t.title}</h2><span className="text-2xl font-extrabold text-navy-800">{t.band.toFixed(1)}</span></div>
          <p className="whitespace-pre-wrap text-sm text-slate-600">{t.prompt}</p>
          <p className="text-sm">{t.words} {mn ? "үг" : "words"} ({mn ? "доод хэмжээ" : "minimum"} {t.min_words})</p>
          <div className="grid gap-2 sm:grid-cols-2">
            {Object.entries(t.bands).map(([k, v]) => (
              <div key={k}><div className="flex justify-between text-sm"><span>{mn ? CRIT[k]?.mn : CRIT[k]?.en}</span><b>{v.toFixed(1)}</b></div><ProgressBar value={(v / 9) * 100} /></div>
            ))}
          </div>
          {t.tips.length > 0 && <ul className="list-disc space-y-1 pl-5 text-sm text-slate-700">{t.tips.map((x, j) => <li key={j}>{mn ? x.mn : x.en}</li>)}</ul>}
          {t.notes && t.notes.length > 0 && <TextNotes notes={t.notes} />}
          {t.data && (
            <div className="rounded-xl border border-slate-200 p-3 text-sm">
              <p className="font-medium text-navy-900">{mn ? "Зургийн өгөгдлийг зөв дүрсэлсэн эсэх" : "Did you report the figure correctly?"} ({Math.round(t.data.coverage * 100)}%)</p>
              <ul className="mt-1 space-y-0.5">
                {t.data.covered.map((c, j) => <li key={`c${j}`} className="text-sage-700">✓ {mn ? c.mn : c.en}</li>)}
                {t.data.missed.map((c, j) => <li key={`m${j}`} className="text-amber-700">✗ {mn ? c.mn : c.en}</li>)}
              </ul>
              {t.data.wrong_numbers.length > 0 && <p className="mt-1 text-red-600">{mn ? "Зурагт байхгүй тоо: " : "Numbers not found in the figure: "}{t.data.wrong_numbers.join(", ")}</p>}
            </div>
          )}
          {t.structure && (
            <div className="rounded-xl border border-slate-200 p-3 text-sm">
              <p className="font-medium text-navy-900">{mn ? "7–8 оноотой хариулттай харьцуулалт" : "Compared with a Band 7–8 answer"} ({t.structure.ok}/{t.structure.total})</p>
              <ul className="mt-1 space-y-0.5">{t.structure.checks.map((c) => <li key={c.key} className={c.ok ? "text-sage-700" : "text-amber-700"}>{c.ok ? "✓" : "✗"} {mn ? c.mn : c.en}</li>)}</ul>
              <p className="mt-2 text-xs text-slate-500">{mn ? t.structure.profile_mn : t.structure.profile_en}</p>
            </div>
          )}
          {t.model_answer && <details><summary className="cursor-pointer text-sm font-medium text-navy-700">{mn ? "Загвар хариулт (7–8 оноо)" : "Model answer (Band 7–8)"}</summary><p className="mt-2 whitespace-pre-wrap rounded-xl bg-sage-50 p-3 text-sm">{t.model_answer}</p></details>}
          {t.text && <details><summary className="cursor-pointer text-sm font-medium text-navy-700">{mn ? "Миний бичсэн хариулт" : "My answer"}</summary><p className="mt-2 whitespace-pre-wrap rounded-xl bg-slate-50 p-3 text-sm">{t.text}</p></details>}
        </section>
      ))}
      {!objective && <p className="text-sm text-slate-500">{mn ? "Бичих, ярих хэсгийн оноо нь бичвэрийн хэмжигдэхүйц шинж чанараас (урт, үгсийн сан, холбоос үг, сэдэвтэй уялдах байдал) тооцсон автомат үнэлгээ юм. Дуудлагыг үнэлээгүй." : "Writing and speaking scores are automatic estimates from measurable features of the text (length, vocabulary, linking words, relevance). Pronunciation is not assessed."}</p>}

      <div className="flex gap-3">
        <Link href="/ielts-tests" className="btn-outline">{mn ? "← Бүх тест" : "← All tests"}</Link>
        <Link href={`/ielts-tests/${a.test.slug}`} className="btn-accent">{mn ? "Дахин өгөх" : "Retake"}</Link>
      </div>
    </div>
  );
}

/** Shown after the free section to students whose plan does not include IELTS. */
function FullPlanOffer({ mn }: { mn: boolean }) {
  const { me } = useMe();
  const [price, setPrice] = useState<number | null>(null);
  const has = !me || me.access.state === "admin" || (me.access.has_premium && ["*", "IELTS"].some((s) => me.access.scopes?.includes(s)));
  useEffect(() => {
    if (!has) api.get<{ code: string; price_mnt: number }[]>("/billing/plans").then((ps) => setPrice(ps.find((p) => p.code === "ielts")?.price_mnt ?? null)).catch(() => undefined);
  }, [has]);
  if (has) return null;
  return (
    <section className="rounded-2xl border border-sage-200 bg-sage-50 p-5">
      <h2 className="font-semibold text-sage-800">{mn ? "IELTS-ийн бүх дасгал, тестийг нээх үү?" : "Ready for the full IELTS plan?"}</h2>
      <p className="mt-1 text-sm text-sage-800">{mn ? "IELTS дасгалын бүх хичээл, 4 чадварын бүх тест төлбөр төлмөгц нээгдэнэ." : "Every IELTS Practice lesson and every test for the four skills opens as soon as you pay."}</p>
      <Link href="/membership?plan=ielts" className="btn-accent mt-3 inline-flex">{mn ? "IELTS багц авах" : "Get the IELTS plan"}{price ? ` · ${price.toLocaleString("en-US")} ₮` : ""}</Link>
    </section>
  );
}
