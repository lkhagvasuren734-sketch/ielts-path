"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { LoadError, MemberGate, PageHeader, Spinner } from "@/components/ui";
import { api, ApiError } from "@/lib/api";
import { useI18n } from "@/lib/i18n";
import type { Bilingual, RepeatedMistake } from "@/lib/types";

type Item = { answer_id: string; question_id: string; question_type: string; prompt: string; prompt_mn: string | null;
  options: { key: string; text: string }[] | null; grammar_tag: string | null; your_answer: string | null };
type Res = { is_correct: boolean; correct_answer: string | null; explanation_en: string | null; explanation_mn: string | null; diagnosis?: Bilingual | null };

function MistakeCard({ item, onDone }: { item: Item; onDone: () => void }) {
  const { lang } = useI18n();
  const mn = lang === "mn";
  const [key, setKey] = useState<string>();
  const [text, setText] = useState("");
  const [res, setRes] = useState<Res | null>(null);
  async function check() {
    setRes(await api.post<Res>(`/review/mistakes/${item.answer_id}`, { key, text: text || null }));
  }
  return (
    <li className="card p-5">
      {item.grammar_tag && <span className="chip mb-2 bg-navy-50 text-navy-700">{item.grammar_tag.replace(/_/g, " ")}</span>}
      <p className="font-medium text-slate-900">{item.prompt}</p>
      <p className="mt-1 text-sm text-red-700">{mn ? "Өмнөх хариулт" : "Your earlier answer"}: <s>{item.your_answer ?? "—"}</s></p>
      <div className="mt-3">
        {item.options ? (
          <div className="grid gap-2 sm:grid-cols-2">
            {item.options.map((o) => (
              <button key={o.key} disabled={!!res} onClick={() => setKey(o.key)} aria-pressed={key === o.key}
                className={`rounded-xl border px-4 py-2.5 text-left text-sm ${key === o.key ? "border-navy-700 bg-navy-50" : "border-slate-200 bg-white"}`}>{o.text}</button>
            ))}
          </div>
        ) : (
          <input className="input" value={text} disabled={!!res} onChange={(e) => setText(e.target.value)} />
        )}
      </div>
      {res ? (
        <div className={`mt-3 rounded-xl px-4 py-3 text-sm ${res.is_correct ? "bg-sage-50 text-sage-700" : "bg-red-50 text-red-800"}`}>
          <p className="font-semibold">{res.is_correct ? (mn ? "✓ Зөв! Энэ алдаа засагдлаа." : "✓ Correct! Mistake cleared.") : `✗ ${mn ? "Зөв хариулт" : "Correct answer"}: ${res.correct_answer}`}</p>
          {res.diagnosis && <p className="mt-1 font-medium text-navy-900">{(mn && res.diagnosis.mn) || res.diagnosis.en}</p>}
          {res.explanation_en && <p className="mt-1 text-slate-700">{res.explanation_en}</p>}
          {res.explanation_mn && <p className="text-slate-500" lang="mn">{res.explanation_mn}</p>}
          <button className="btn-outline mt-2" onClick={onDone}>{mn ? "Дараах" : "Next"}</button>
        </div>
      ) : (
        <button className="btn-primary mt-3" disabled={!key && !text.trim()} onClick={check}>{mn ? "Шалгах" : "Check"}</button>
      )}
    </li>
  );
}

export default function ReviewPage() {
  const { lang } = useI18n();
  const mn = lang === "mn";
  const [data, setData] = useState<{ items: Item[]; repeated: RepeatedMistake[] } | null>(null);
  const [error, setError] = useState<ApiError | null>(null);
  const load = () => { api.get<typeof data>("/review/mistakes").then(setData).catch(setError); };
  useEffect(load, []);
  if (error?.code === "subscription_required") {
    return (
      <div>
        <PageHeader title={mn ? "Алдаагаа засах" : "Mistake review"} />
        <MemberGate text={mn ? "Алдсан асуултуудаа цуглуулж, бүрэн ойлготлоо дахин хариулна. Гишүүн болмогц нээгдэнэ." : "The questions you got wrong are collected here so you can answer them again until they stick. It opens with a membership."} />
      </div>
    );
  }
  if (error) return <LoadError onRetry={() => { setError(null); load(); }} />;
  if (!data) return <Spinner />;
  return (
    <div className="mx-auto max-w-2xl">
      <PageHeader title={mn ? "Алдаагаа засах" : "Mistake review"} subtitle={mn ? "Өмнө нь алдсан асуултуудаа дахин хариулж бэхжүүлээрэй." : "Answer the questions you got wrong before, until they stick."} />
      {data.repeated.length > 0 && (
        <div className="mb-4 rounded-xl bg-amber-soft px-4 py-3 text-sm text-amber-900">
          <p className="font-semibold">{mn ? "Сүүлийн 30 хоногт хамгийн их алдсан сэдвүүд" : "Where most of your mistakes were in the last 30 days"}</p>
          <ul className="mt-1 space-y-1">
            {data.repeated.map((r) => (
              <li key={r.tag}>{(mn && r.title_mn) || r.title}: {r.count}
                {r.lesson_id && <> · <Link href={`/lesson/${r.lesson_id}`} className="font-semibold underline">{mn ? "Хичээлийг нь дахин үзэх" : "Go back to the lesson"}</Link></>}</li>
            ))}
          </ul>
        </div>
      )}
      {data.items.length ? (
        <ul className="space-y-4">{data.items.map((i) => <MistakeCard key={i.answer_id} item={i} onDone={load} />)}</ul>
      ) : (
        <div className="card p-8 text-center"><p className="font-semibold text-navy-900">{mn ? "Засах алдаа алга. Сайн байна!" : "No mistakes to review. Well done!"}</p></div>
      )}
    </div>
  );
}
