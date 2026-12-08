"use client";

import Link from "next/link";
import { useParams, useRouter } from "next/navigation";
import { useEffect, useState } from "react";
import { ErrorNote, ProgressBar, Spinner } from "@/components/ui";
import { api, ApiError } from "@/lib/api";
import { useI18n, type DictKey } from "@/lib/i18n";
import { levelName } from "@/lib/levels";

type Result = {
  attempt_id: string; created_at: string; overall_score: string; estimated_cefr: string; weakest_skill: string | null;
  report: {
    sections: Record<string, { score: number; answered: number; total: number }>;
    grammar_topics_to_review: string[]; focus_weights: Record<string, number>;
    recommendations: { en: string; mn: string }[]; disclaimer_en: string; disclaimer_mn: string; writing_method: string;
    entry?: { target_level: string; passed: boolean; placed_level: string; recommended_levels: string[] };
  };
};

export default function PlacementResult() {
  const { id } = useParams<{ id: string }>();
  const { t, pick, lang } = useI18n();
  const mn = lang === "mn";
  const router = useRouter();
  const [r, setR] = useState<Result | null>(null);
  async function studyAt(lv: string) {
    // The placed level is already open; choosing the other foundation level (A1/A2) switches the learning level first.
    if (r && lv !== r.report.entry?.placed_level) {
      try { await api.post("/profile/level", { level: lv }); } catch { /* the course page explains any lock */ }
    }
    router.push(`/learning/general-${lv.toLowerCase()}`);
  }
  const [error, setError] = useState<string | null>(null);
  useEffect(() => {
    api.get<Result>(`/placement/results/${id}`).then(setR).catch((e) => setError(e instanceof ApiError ? e.message : "Error"));
  }, [id]);
  if (error) return <ErrorNote message={error} />;
  if (!r) return <Spinner />;
  const weights = Object.entries(r.report.focus_weights).sort((a, b) => b[1] - a[1]);

  return (
    <div className="mx-auto max-w-3xl space-y-5">
      <section className="card overflow-hidden">
        <div className="bg-gradient-to-br from-navy-800 to-navy-950 p-6 text-white">
          <p className="text-xs font-semibold uppercase tracking-wider text-sage-300">{mn ? "Үнэлгээний тайлан" : "Assessment report"}</p>
          <p className="mt-2 text-sm text-navy-200">{mn ? "Тооцоолсон CEFR түвшин" : "Estimated CEFR level"}</p>
          <p className="text-4xl font-bold">{levelName(r.estimated_cefr, lang)}</p>
          <p className="mt-1 text-sm text-navy-200">{mn ? "Нийт" : "Overall"}: {Math.round(Number(r.overall_score))}%</p>
        </div>
        <div className="space-y-4 p-6">
          {Object.entries(r.report.sections).map(([s, v]) => (
            <div key={s}>
              <div className="mb-1 flex justify-between text-sm">
                <span className="font-medium text-slate-800">{t(`nav.${s}` as DictKey)}{r.weakest_skill === s && <span className="chip ml-2 bg-amber-soft text-amber-800">{mn ? "Хамгийн сул" : "Weakest"}</span>}</span>
                <span className="font-semibold">{Math.round(v.score)}%</span>
              </div>
              <ProgressBar value={v.score} color={r.weakest_skill === s ? "bg-amber-500" : "bg-sage-500"} />
            </div>
          ))}
          {r.report.writing_method === "automatic_rubric" && (
            <p className="text-xs text-slate-500">{mn ? "Бичих хэсгийг автомат шалгуураар (урт, өгүүлбэрийн бүтэц, үгсийн баялаг, холбоос үг) тооцоолсон." : "Writing was scored with an automatic rubric (length, sentence control, vocabulary range, linking words)."}</p>
          )}
        </div>
      </section>

      {r.report.entry && !r.report.entry.passed && (
        <section className="rounded-2xl border border-amber-300 bg-amber-50 p-6" role="status">
          <h2 className="text-lg font-semibold text-amber-900">
            {mn ? "Та B1 түвшинд нэвтрэх шалгалтад тэнцсэнгүй" : "You did not pass the B1 entry test"}
          </h2>
          <p className="mt-1 text-sm text-amber-900">
            {mn ? "A2 эсвэл A1 түвшинд суралцана уу. Суурь мэдлэгээ бэхжүүлээд A2 түвшний шалгалтад тэнцэх эсвэл энэ шалгалтыг дахин өгснөөр B1 түвшинд нэвтэрнэ."
                : "Please study at A2 or A1. Build your foundation, then pass the A2 level exam or retake this test to enter B1."}
          </p>
          <div className="mt-4 flex flex-wrap gap-2">
            {r.report.entry.recommended_levels.map((lv, i) => (
              <button key={lv} type="button" onClick={() => studyAt(lv)} className={i === 0 ? "btn-primary" : "btn-ghost"}>
                {mn ? `${lv} түвшинд суралцах` : `Study ${lv}`}{i === 0 ? (mn ? " (санал болгож буй)" : " (recommended)") : ""} →
              </button>
            ))}
          </div>
        </section>
      )}

      <section className="card p-6">
        <h2 className="font-semibold text-navy-900">{mn ? "Таны суралцах зам" : "Your learning path"}</h2>
        <ul className="mt-3 space-y-2">
          {r.report.recommendations.map((x, i) => <li key={i} className="rounded-xl bg-slate-50 px-4 py-3 text-sm text-slate-700">{pick(x.en, x.mn)}</li>)}
        </ul>
        <h3 className="mt-5 text-sm font-semibold text-slate-700">{mn ? "Өдөр тутмын цагийн хуваарилалт" : "How your study time is shared"}</h3>
        <div className="mt-2 flex h-4 overflow-hidden rounded-full">
          {weights.map(([s, w], i) => (
            <div key={s} title={`${s} ${Math.round(w * 100)}%`} style={{ width: `${w * 100}%` }}
              className={["bg-amber-500", "bg-navy-700", "bg-sage-500", "bg-sky-500", "bg-violet-500", "bg-rose-400"][i % 6]} />
          ))}
        </div>
        <div className="mt-2 flex flex-wrap gap-x-4 gap-y-1 text-xs text-slate-600">
          {weights.map(([s, w]) => <span key={s}>{t(`nav.${s}` as DictKey)} {Math.round(w * 100)}%</span>)}
        </div>
        {r.report.grammar_topics_to_review.length > 0 && (
          <div className="mt-5">
            <h3 className="text-sm font-semibold text-slate-700">{mn ? "Давтах дүрмийн сэдвүүд" : "Grammar topics to review"}</h3>
            <div className="mt-2 flex flex-wrap gap-2">
              {r.report.grammar_topics_to_review.map((g) => <span key={g} className="chip bg-navy-50 text-navy-700">{g.replace(/_/g, " ")}</span>)}
            </div>
          </div>
        )}
      </section>

      <p className="rounded-xl border border-slate-200 bg-white px-4 py-3 text-xs text-slate-500">{pick(r.report.disclaimer_en, r.report.disclaimer_mn)}</p>
      <div className="flex flex-wrap gap-3">
        <Link href="/dashboard" className="btn-primary">{mn ? "Суралцаж эхлэх" : "Start learning"} →</Link>
        <Link href="/placement" className="btn-outline">{mn ? "Шалгалт дахин өгөх" : "Retake later"}</Link>
      </div>
    </div>
  );
}
