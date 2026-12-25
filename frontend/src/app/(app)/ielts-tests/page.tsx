"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { ErrorNote, PageHeader, Spinner, SKILL_STYLE } from "@/components/ui";
import { api, ApiError } from "@/lib/api";
import { formatDate } from "@/lib/dates";
import { useI18n } from "@/lib/i18n";
import { IeltsLevelAdvice } from "@/components/IeltsLevelAdvice";

const BUY = "/membership?plan=ielts";

type TestCard = {
  slug: string; skill: string; title: string; title_mn: string | null; description: string | null; description_mn: string | null;
  minutes: number; free?: boolean; locked?: string | null; part_minutes?: number[]; question_count: number; attempts: number; best_band: number | null; last_attempt_id: string | null;
};
type Hist = { id: string; slug: string; skill: string; title: string; title_mn: string | null; band: number | null; raw: number | null; total: number | null; created_at: string };

const SKILLS = ["listening", "reading", "writing", "speaking"] as const;
const SKILL_NAME: Record<string, { en: string; mn: string }> = {
  listening: { en: "Listening", mn: "Сонсох" }, reading: { en: "Reading", mn: "Унших" },
  writing: { en: "Writing", mn: "Бичих" }, speaking: { en: "Speaking", mn: "Ярих" },
};

export default function IeltsTestsPage() {
  const { lang } = useI18n();
  const mn = lang === "mn";
  const [tests, setTests] = useState<TestCard[] | null>(null);
  const [hist, setHist] = useState<Hist[]>([]);
  const [skill, setSkill] = useState<string>("listening");
  const [error, setError] = useState<ApiError | null>(null);

  useEffect(() => {
    api.get<TestCard[]>("/ielts-tests").then(setTests).catch(setError);
    api.get<Hist[]>("/ielts-tests/history").then(setHist).catch(() => undefined);
  }, []);

  if (error) return <ErrorNote message={(mn && error.messageMn) || error.message} />;
  if (!tests) return <Spinner />;
  const isPart = (t: TestCard) => /-part-\d+$/.test(t.slug);
  const shown = tests.filter((t) => t.skill === skill && !isPart(t));
  const partsOf = (t: TestCard) => tests.filter((x) => isPart(x) && x.slug.startsWith(`${t.slug}-part-`)).sort((a, b) => a.slug.localeCompare(b.slug));
  const free = tests.find((t) => t.free);
  const bestBySkill = (s: string) => Math.max(0, ...tests.filter((t) => t.skill === s).map((t) => t.best_band ?? 0));

  return (
    <div className="mx-auto max-w-4xl space-y-6">
      <PageHeader title={mn ? "IELTS тест" : "IELTS Practice Tests"}
        subtitle={mn ? "4 чадвар тус бүрээр жинхэнэ IELTS хэлбэртэй тест өгч, оноо болон алдаагаа харна." : "Take full-format practice tests for each skill, then see your estimated band and every answer."} />
      <p className="rounded-xl border border-amber-200 bg-amber-50 px-4 py-3 text-sm text-amber-900">
        {mn ? "Эдгээр тестийг энэ платформд зориулан бичсэн (Cambridge-ийн жинхэнэ тест биш). Band оноо нь тооцоолсон дүн бөгөөд албан ёсны IELTS үр дүн биш."
          : "These tests were written for this platform (they are not Cambridge test papers). Band scores are estimates, not official IELTS results."}
      </p>
      <IeltsLevelAdvice />
      {tests.some((t) => t.locked) && (
        <div role="status" className="rounded-xl border border-navy-200 bg-navy-50 px-4 py-3 text-sm text-navy-900">
          {mn ? "Нэг хэсгийг үнэгүй өгч үзээрэй. Бусад тест төлбөр төлмөгц нээгдэнэ." : "Try one section for free. The other tests open as soon as you pay."}
          <span className="mt-2 flex flex-wrap gap-2">
            {free && <Link href={`/ielts-tests/${free.slug}`} className="btn-accent">{mn ? "Үнэгүй хэсгийг эхлэх (Сонсох, 1-р хэсэг)" : "Start the free section (Listening Part 1)"}</Link>}
            <Link href={BUY} className="btn-outline">{mn ? "Багц сонгох" : "Choose a plan"}</Link>
          </span>
        </div>
      )}
      <div className="grid grid-cols-2 gap-3 sm:grid-cols-4">
        {SKILLS.map((s) => (
          <button key={s} onClick={() => setSkill(s)} aria-pressed={skill === s}
            className={`rounded-2xl border p-4 text-left transition ${skill === s ? "border-navy-800 bg-navy-800 text-white" : "border-slate-200 bg-white hover:border-navy-300"}`}>
            <div className="text-2xl">{SKILL_STYLE[s].icon}</div>
            <div className="mt-1 font-semibold">{mn ? SKILL_NAME[s].mn : SKILL_NAME[s].en}</div>
            <div className={`text-xs ${skill === s ? "text-navy-100" : "text-slate-500"}`}>
              {bestBySkill(s) ? `${mn ? "Шилдэг band" : "Best band"} ${bestBySkill(s).toFixed(1)}` : mn ? "Эхлээгүй" : "Not started"}
            </div>
          </button>
        ))}
      </div>
      <div className="space-y-3">
        {shown.map((t) => (
          <div key={t.slug} className="rounded-2xl border border-slate-200 bg-white p-5">
          <div className="flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
            <div>
              <h2 className="font-semibold text-navy-900">{(mn && t.title_mn) || t.title}</h2>
              <p className="text-sm text-slate-600">{(mn && t.description_mn) || t.description}</p>
              <p className="mt-1 text-xs text-slate-500">
                {t.part_minutes?.length ? `${t.part_minutes.length} ${mn ? "хэсэг" : "parts"} (${t.part_minutes.join(" + ")} ${mn ? "мин" : "min"})` : `${t.minutes} ${mn ? "мин" : "min"}`} · {t.question_count} {t.skill === "writing" || t.skill === "speaking" ? (mn ? "даалгавар" : "tasks") : (mn ? "асуулт" : "questions")}
                {t.attempts > 0 && ` · ${t.attempts} ${mn ? "оролдлого" : "attempts"} · ${mn ? "шилдэг" : "best"} ${t.best_band?.toFixed(1)}`}
              </p>
            </div>
            <div className="flex flex-wrap gap-2 sm:justify-end">
              {t.last_attempt_id && <Link href={`/ielts-tests/result/${t.last_attempt_id}`} className="btn-outline">{mn ? "Сүүлийн үр дүн" : "Last result"}</Link>}
              <Link href={t.locked ? BUY : `/ielts-tests/${t.slug}`} className={t.locked ? "btn-outline" : "btn-accent"}>{t.locked && "🔒 "}{t.attempts ? (mn ? "Дахин өгөх" : "Retake") : (mn ? "Бүтнээр нь эхлэх" : "Full test")}</Link>
            </div>
          </div>
          <div className="mt-3 flex flex-wrap gap-2 border-t border-slate-100 pt-3">
            {partsOf(t).map((p, i) => (
              <Link key={p.slug} href={p.locked ? BUY : `/ielts-tests/${p.slug}`}
                className="rounded-xl border border-slate-200 px-3 py-2 text-sm hover:border-navy-300">
                {p.locked && "🔒 "}{p.free && tests.some((x) => x.locked) && <span className="chip mr-2 bg-sage-100 text-sage-700">{mn ? "Үнэгүй" : "Free"}</span>}
                <span className="font-semibold text-navy-900">{SKILL_NAME[t.skill][mn ? "mn" : "en"]} Part {i + 1}</span>
                <span className="ml-2 text-xs text-slate-500">{p.minutes} {mn ? "мин" : "min"} · {p.question_count} {t.skill === "writing" || t.skill === "speaking" ? (mn ? "даалгавар" : "tasks") : (mn ? "асуулт" : "q")}{p.best_band ? ` · ${p.best_band.toFixed(1)}` : ""}</span>
              </Link>
            ))}
          </div>
          </div>
        ))}
      </div>
      <section className="rounded-2xl border border-slate-200 bg-white p-5">
        <h2 className="font-semibold text-navy-900">{mn ? "Миний түүх" : "My history"}</h2>
        {hist.length === 0 ? <p className="mt-2 text-sm text-slate-500">{mn ? "Одоогоор тест өгөөгүй байна." : "No tests taken yet."}</p> : (
          <table className="mt-3 w-full text-sm">
            <thead><tr className="text-left text-xs uppercase text-slate-500"><th className="py-1">{mn ? "Огноо" : "Date"}</th><th>{mn ? "Тест" : "Test"}</th><th>{mn ? "Оноо" : "Score"}</th><th className="text-right">Band</th></tr></thead>
            <tbody>
              {hist.map((h) => (
                <tr key={h.id} className="border-t border-slate-100">
                  <td className="py-2">{formatDate(h.created_at, lang)}</td>
                  <td><Link href={`/ielts-tests/result/${h.id}`} className="text-navy-700 underline">{(mn && h.title_mn) || h.title}</Link></td>
                  <td>{h.total ? `${h.raw}/${h.total}` : "—"}</td>
                  <td className="text-right font-semibold">{h.band?.toFixed(1) ?? "—"}</td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </section>
    </div>
  );
}
