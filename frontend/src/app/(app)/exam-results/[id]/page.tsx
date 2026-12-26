"use client";

import Link from "next/link";
import { useParams } from "next/navigation";
import { useEffect, useState } from "react";
import { ErrorNote, ProgressBar, SKILL_STYLE, Spinner } from "@/components/ui";
import { formatDate } from "@/lib/dates";
import { api, ApiError } from "@/lib/api";
import { useI18n } from "@/lib/i18n";
import type { ExamResult, ExamSection } from "@/lib/types";
import { RUBRIC_FLAGS } from "@/components/FeedbackPanel";

const SECTION_LABEL: Record<string, [string, string]> = {
  grammar: ["Grammar and vocabulary", "Дүрэм ба үгсийн сан"], reading: ["Reading", "Унших"], listening: ["Listening", "Сонсгол"], writing: ["Writing", "Бичих"], speaking: ["Speaking", "Ярих"],
};

function SectionCard({ name, s, min }: { name: string; s: ExamSection; min: number | null }) {
  const { lang } = useI18n();
  const [en, mn] = SECTION_LABEL[name];
  const tone = s.strong ? "text-sage-700" : s.passed ? "text-amber-700" : "text-rose-700";
  const bar = s.strong ? "bg-sage-500" : s.passed ? "bg-amber-400" : "bg-rose-500";
  return (
    <div className="card p-4">
      <div className="flex items-baseline justify-between">
        <p className="font-semibold text-navy-900">{lang === "mn" ? mn : en}</p>
        <p className={`text-2xl font-bold ${tone}`}>{Math.round(s.score)}%</p>
      </div>
      <div className="mt-2"><ProgressBar value={s.score} color={bar} label={en} /></div>
      <p className="mt-2 text-xs text-slate-500">
        {s.total != null && (lang === "mn" ? `${s.total} асуултаас ${s.correct} зөв` : `${s.correct} of ${s.total} correct`)}
        {s.words != null && (name === "speaking"
          ? (lang === "mn" ? `${s.words} үг хэлсэн · автомат тооцоо, дараа нь AI/багшийн үнэлгээ` : `${s.words} words spoken · automatic estimate; AI or teacher feedback follows`)
          : (lang === "mn" ? `${s.words} үг (доод тал нь ${s.min_words}) · автомат үнэлгээ` : `${s.words} words (min ${s.min_words}) · automatic score`))}
        {s.weight != null && (lang === "mn" ? ` · жин ${s.weight}%` : ` · weight ${s.weight}%`)}
      </p>
      {(s.flags || []).filter((f) => RUBRIC_FLAGS[f]).map((f) => (
        <p key={f} className="mt-1 text-xs font-medium text-amber-800">⚠ {lang === "mn" ? RUBRIC_FLAGS[f][1] : RUBRIC_FLAGS[f][0]}</p>
      ))}
      {min != null && !s.passed && (
        <p className="mt-1 text-xs font-medium text-rose-700">{lang === "mn" ? `${min}%-иас доош: энэ хэсгийг сайжруулах шаардлагатай` : `Below ${min}%: this part needs work`}</p>
      )}
    </div>
  );
}

export default function ExamResultPage() {
  const { id } = useParams<{ id: string }>();
  const { lang, pick } = useI18n();
  const [r, setR] = useState<ExamResult | null>(null);
  const [error, setError] = useState<string | null>(null);
  useEffect(() => {
    api.get<ExamResult>(`/level-exams/results/${id}`).then(setR).catch((e) => setError(e instanceof ApiError ? e.message : "Error"));
  }, [id]);
  if (error) return <ErrorNote message={error} />;
  if (!r) return <Spinner />;
  const mn = lang === "mn";
  const weeks = Array.from(new Set(r.plan.items.map((i) => i.week))).sort((a, b) => a - b);
  const sections = (["grammar", "reading", "listening", "writing", "speaking"] as const).filter((k) => r.sections[k]);
  const date = formatDate(r.created_at, lang);

  return (
    <div className="mx-auto max-w-3xl space-y-6">
      <Link href={`/learning/general-${r.level.toLowerCase()}`} className="text-sm font-medium text-slate-500 hover:text-navy-800">
        ← {mn ? `${r.level} түвшин` : `${r.level} course`}
      </Link>

      <div className={`card overflow-hidden`}>
        <div className={`p-6 text-white ${r.passed ? "bg-sage-600" : "bg-navy-900"}`}>
          <p className="text-sm opacity-80">{mn ? `${r.level} түвшний шалгалт · ${date}` : `${r.level} level exam · ${date}`}</p>
          <h1 className="mt-1 text-3xl font-bold">{Math.round(r.overall)}%</h1>
          <p className="mt-1 font-semibold">
            {r.passed
              ? (mn ? `Тэнцлээ!${r.plan.next_level ? ` ${r.plan.next_level} түвшин нээгдлээ.` : ""}` : `Passed!${r.plan.next_level ? ` ${r.plan.next_level} is now open.` : ""}`)
              : (mn ? "Энэ удаа тэнцсэнгүй. Доорх төлөвлөгөөг дагаад дахин өгөөрэй." : "Not passed this time. Follow the plan below, then retake the exam.")}
          </p>
          <p className="mt-2 text-xs opacity-80">
            {r.pass_rule.section_min != null
              ? (mn ? `Тэнцэх шалгуур: жигнэсэн дундаж ${r.pass_rule.overall}%, хэсэг бүрт ${r.pass_rule.section_min}%-иас доошгүй${r.pass_rule.productive_min ? `, бичих ба ярих хоёрын дундаж ${r.pass_rule.productive_min}%-иас доошгүй` : ""}.`
                    : `To pass: a weighted average of ${r.pass_rule.overall}%, at least ${r.pass_rule.section_min}% in every part${r.pass_rule.productive_min ? `, and writing and speaking averaging ${r.pass_rule.productive_min}% or more` : ""}.`)
              : (mn ? `Тэнцэх шалгуур: ${r.pass_rule.overall}%.` : `To pass: ${r.pass_rule.overall}%.`)}
          </p>
        </div>
      </div>

      <div className={`grid gap-3 ${sections.length > 1 ? "sm:grid-cols-3" : ""}`}>
        {sections.map((k) => <SectionCard key={k} name={k} s={r.sections[k]!} min={r.pass_rule.section_min} />)}
      </div>

      {r.passed && (
        <section className={`card p-5 ${r.plan.form_b?.status === "needs_review" ? "border-amber-200" : ""}`}>
          <h2 className="font-semibold text-navy-900">{mn ? "Бие даасан шилжүүлэх шалгалт (Form B)" : "Independent transfer check (Form B)"}</h2>
          {r.plan.form_b ? (
            <p className="mt-2 text-sm text-slate-700">
              {mn ? `Дүн ${Math.round(r.plan.form_b.score)}%. ` : `Score ${Math.round(r.plan.form_b.score)}%. `}
              {r.plan.form_b.status === "confirmed"
                ? (mn ? "Шалгалтын дүн бие даасан гүйцэтгэлээр батлагдлаа." : "Your exam result is confirmed by independent performance.")
                : (mn ? "Зорилтоос доогуур байсан тул сул талаар нэмэлт давтлага төлөвлөгөөнд орлоо." : "It was below the target, so extra revision on your weak skill was added to the plan.")}
            </p>
          ) : (
            <p className="mt-2 text-sm text-slate-600">
              {mn ? "Өөр өдөр, тэмдэглэлгүйгээр хийнэ үү. Энэ нь шинэ түвшин олгохгүй, шалгалтын дүнг бие даасан гүйцэтгэлээр батална." : "Take it on another day, without notes. It never awards a level by itself; it confirms the exam result with independent performance."}
            </p>
          )}
        </section>
      )}

      {((r.plan as unknown as { advice?: { section: string; score: number; tips: { en: string; mn: string }[] }[] }).advice ?? []).map((a) => (
        <section key={a.section} className="card border-amber-200 p-5">
          <h2 className="font-semibold text-navy-900">
            {mn ? `${SECTION_LABEL[a.section][1]} хэсгийг хөгжүүлэх зөвлөмж (${Math.round(a.score)}%)` : `How to improve ${SECTION_LABEL[a.section][0].toLowerCase()} (${Math.round(a.score)}%)`}
          </h2>
          <ul className="mt-3 list-disc space-y-2 pl-5 text-sm text-slate-700">{a.tips.map((t) => <li key={t.en}>{mn ? t.mn : t.en}</li>)}</ul>
        </section>
      ))}

      {(r.plan.review?.length ?? 0) > 0 && (
        <section className="card p-5">
          <h2 className="font-semibold text-navy-900">{mn ? "Алдаагаа ойлгоод засъя" : "Learn from your mistakes"}</h2>
          <p className="mt-1 text-sm text-slate-600">{mn ? "Энэ удаагийн дүрэм, унших хэсгийн алдсан асуултуудаа шалга. Яагаад зөв болохыг ойлгоод дараагийн удаа өөр жишээнд хэрэглээрэй." : "Review the grammar and reading questions you missed on this attempt. Understand the reason, then apply it to a new example."}</p>
          <details className="mt-3">
            <summary className="cursor-pointer text-sm font-semibold text-navy-900">{mn ? "Тайлбаруудыг харах" : "Review answers"} ({r.plan.review!.length})</summary>
            <div className="mt-3 divide-y divide-slate-100">
              {r.plan.review!.map((item, index) => (
                <div key={item.question_id} className="space-y-2 py-4">
                  <p className="text-xs font-medium text-slate-500">{index + 1}. {mn ? SECTION_LABEL[item.skill][1] : SECTION_LABEL[item.skill][0]}</p>
                  <p className="font-medium text-navy-900">{item.prompt}</p>
                  <p className="text-sm text-rose-700">{mn ? "Таны хариулт: " : "Your answer: "}{item.given || (mn ? "Хариулаагүй" : "No answer")}</p>
                  <p className="text-sm font-semibold text-sage-700">{mn ? "Зөв хариулт: " : "Correct answer: "}{item.correct}</p>
                  <p className="text-sm leading-relaxed text-slate-700">{mn && item.explanation_mn ? item.explanation_mn : item.explanation_en}</p>
                  {mn && item.explanation_mn && <p className="text-xs leading-relaxed text-slate-500">{item.explanation_en}</p>}
                </div>
              ))}
            </div>
          </details>
        </section>
      )}

      {r.weak_topics.length > 0 && (
        <section className="card p-5">
          <h2 className="font-semibold text-navy-900">{mn ? "Алдаа гаргасан дүрмүүд" : "Grammar you missed"}</h2>
          <ul className="mt-3 space-y-2">
            {r.weak_topics.slice(0, 8).map((w) => (
              <li key={w.tag} className="flex items-center justify-between gap-3 text-sm">
                <span className="text-slate-700">{pick(w.title, w.title_mn)}</span>
                <span className="chip bg-rose-50 text-rose-700">{mn ? `${w.total}-с ${w.missed} алдсан` : `${w.missed} of ${w.total} wrong`}</span>
              </li>
            ))}
          </ul>
        </section>
      )}

      <section className="card p-5">
        <div className="flex flex-wrap items-baseline justify-between gap-2">
          <h2 className="font-semibold text-navy-900">
            {r.plan.kind === "retake" ? (mn ? "Давтлагын төлөвлөгөө" : "Your revision plan") : (mn ? "Дараагийн түвшний төлөвлөгөө" : "Your plan for the next level")}
          </h2>
          <span className="text-sm text-slate-500">{r.plan.completed_items}/{r.plan.item_count} {mn ? "дууссан" : "done"}</span>
        </div>
        <p className="mt-1 text-sm text-slate-600">{pick(r.plan.summary_en, r.plan.summary_mn)}</p>
        <p className="mt-1 text-xs text-slate-500">
          {mn ? `Өдөрт ${r.plan.daily_minutes} минут, 7 хоногт 5 өдөр хичээллэвэл ≈ ${r.plan.weeks} долоо хоног. Өдрийн төлөвлөгөөнд автоматаар орно.`
              : `At ${r.plan.daily_minutes} min a day, 5 days a week: about ${r.plan.weeks} week(s). Items also appear in your daily plan.`}
        </p>
        <div className="mt-3"><ProgressBar value={r.plan.item_count ? (r.plan.completed_items / r.plan.item_count) * 100 : 0} /></div>

        {weeks.map((w) => (
          <div key={w} className="mt-5">
            <p className="text-xs font-semibold uppercase tracking-wide text-sky-600">{mn ? `${w}-р долоо хоног` : `Week ${w}`}</p>
            <ul className="mt-2 divide-y divide-slate-100">
              {r.plan.items.filter((i) => i.week === w).map((i) => {
                const st = SKILL_STYLE[i.skill] || SKILL_STYLE.grammar;
                return (
                  <li key={i.key} className="flex items-center gap-3 py-2.5">
                    <span className={`flex h-7 w-7 shrink-0 items-center justify-center rounded-md text-xs font-bold ${i.completed ? "bg-sage-500 text-white" : `${st.bg} ${st.color}`}`}>
                      {i.completed ? "✓" : st.icon}
                    </span>
                    <div className="min-w-0 flex-1">
                      <Link href={i.link} className={`text-sm font-medium hover:underline ${i.completed ? "text-slate-400 line-through" : "text-navy-900"}`}>
                        {i.retake ? (mn ? "Шалгалтаа дахин өгөх" : "Retake the exam") : pick(i.title, i.title_mn)}
                      </Link>
                      <p className="text-xs text-slate-500">{pick(i.reason_en, i.reason_mn)}</p>
                    </div>
                    <span className="whitespace-nowrap text-xs text-slate-500">{i.minutes} {mn ? "мин" : "min"}</span>
                  </li>
                );
              })}
            </ul>
          </div>
        ))}
      </section>
    </div>
  );
}
