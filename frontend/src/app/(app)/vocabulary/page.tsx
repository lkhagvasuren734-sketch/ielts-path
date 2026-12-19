"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { ErrorNote, PageHeader, ProgressBar, Spinner } from "@/components/ui";
import { api, ApiError } from "@/lib/api";
import { useI18n } from "@/lib/i18n";

type Card = {
  id: string; word: string; part_of_speech: string; cefr_level: string; definition_en: string; definition_mn: string | null;
  example_sentence: string | null; pronunciation_ipa: string | null; audio_url: string | null; has_image?: boolean; status: string; repetitions: number;
  lesson_id?: string | null; lesson_title?: string | null; lesson_title_mn?: string | null;
};

function speak(text: string) {
  if (typeof window === "undefined" || !window.speechSynthesis) return;
  const u = new SpeechSynthesisUtterance(text);
  u.lang = "en-GB";
  window.speechSynthesis.cancel();
  window.speechSynthesis.speak(u);
}

export default function VocabularyPage() {
  const { t, lang } = useI18n();
  const mn = lang === "mn";
  const [queue, setQueue] = useState<Card[] | null>(null);
  const [total, setTotal] = useState(0);
  const [flipped, setFlipped] = useState(false);
  const [mine, setMine] = useState<Card[]>([]);
  const [error, setError] = useState<ApiError | null>(null);
  // Free practice: go through the words you already have as often as you like. It does not change your review schedule.
  const [practice, setPractice] = useState<Card[] | null>(null);
  const [pTotal, setPTotal] = useState(0);
  const [pFlipped, setPFlipped] = useState(false);

  const load = () => {
    api.get<{ due: Card[]; new: Card[] }>("/vocabulary/today").then((d) => {
      const q = [...d.due, ...d.new];
      setQueue(q);
      setTotal(q.length);
    }).catch(setError);
    api.get<Card[]>("/vocabulary/mine").then(setMine).catch(() => undefined);
  };
  useEffect(load, []);

  if (error) {
    return (
      <div className="mx-auto max-w-lg space-y-4 text-center">
        <ErrorNote message={(mn && error.messageMn) || error.message} />
        {error.code === "subscription_required" && <Link href="/membership" className="btn-accent">{t("trial.subscribe")}</Link>}
      </div>
    );
  }
  if (!queue) return <Spinner />;
  const card = queue[0];

  async function grade(quality: number) {
    if (!card) return;
    await api.post(`/vocabulary/${card.id}/review`, { quality });
    setFlipped(false);
    // Forgotten words come back at the end of today's queue.
    setQueue((q) => (q ? [...q.slice(1), ...(quality < 3 ? [{ ...q[0], status: "learning" }] : [])] : q));
    api.get<Card[]>("/vocabulary/mine").then(setMine);
  }

  function startPractice(words: Card[]) {
    const q = [...words].sort(() => Math.random() - 0.5);
    setPractice(q); setPTotal(q.length); setPFlipped(false);
  }
  function practiceNext(again: boolean) {
    setPFlipped(false);
    setPractice((q) => (q ? [...q.slice(1), ...(again ? [q[0]] : [])] : q));
  }

  const mastered = mine.filter((w) => w.status === "mastered").length;
  return (
    <div className="mx-auto max-w-2xl">
      <PageHeader title={t("nav.vocabulary")}
        subtitle={mn ? "Өнөөдрийн шинэ үгс ба давтах үгс. Мартсан үгс дахин гарч ирнэ." : "Today's new words and reviews. Words you forget come back sooner."} />
      <div className="mb-4 flex items-center gap-3">
        <ProgressBar value={total ? ((total - queue.length) / total) * 100 : 100} />
        <span className="whitespace-nowrap text-sm text-slate-600">{total - Math.min(queue.length, total)}/{total}</span>
      </div>

      {practice ? (
        <div>
          <div className="mb-3 flex items-center justify-between text-sm text-slate-600">
            <span>{mn ? "Чөлөөт дасгал: хэдэн ч удаа давтаж болно" : "Free practice: repeat as often as you like"}</span>
            <button type="button" className="btn-ghost text-sm" onClick={() => setPractice(null)}>{mn ? "Гарах" : "Close"}</button>
          </div>
          {practice[0] ? (
            <>
              <div className="mb-3 flex items-center gap-3">
                <ProgressBar value={pTotal ? ((pTotal - practice.length) / pTotal) * 100 : 100} />
                <span className="whitespace-nowrap text-sm text-slate-600">{practice.length} {mn ? "үлдсэн" : "left"}</span>
              </div>
              <button type="button" onClick={() => setPFlipped(!pFlipped)} aria-label={mn ? "Карт эргүүлэх" : "Flip card"}
                className="card block min-h-64 w-full p-8 text-center transition hover:shadow-md">
                <span className="chip bg-violet-50 text-violet-700">{practice[0].cefr_level} · {practice[0].part_of_speech}</span>
                {practice[0].has_image && <img src={`/api/backend/vocabulary/${practice[0].id}/image`} alt={practice[0].word} loading="lazy" className="mx-auto mt-4 h-40 w-40 rounded-lg object-cover" />}
                <p className="mt-6 text-4xl font-bold text-navy-900">{practice[0].word}</p>
                {practice[0].pronunciation_ipa && <p className="mt-1 text-slate-500">{practice[0].pronunciation_ipa}</p>}
                {pFlipped ? (
                  <div className="mt-6 space-y-2 text-left">
                    <p className="text-slate-800">{practice[0].definition_en}</p>
                    {practice[0].definition_mn && <p className="text-sage-700" lang="mn">{practice[0].definition_mn}</p>}
                    {practice[0].example_sentence && <p className="rounded-xl bg-slate-50 px-4 py-2 italic text-slate-700">“{practice[0].example_sentence}”</p>}
                  </div>
                ) : (
                  <p className="mt-8 text-sm text-slate-400">{mn ? "Утгыг санаад, карт дээр дарж шалгаарай" : "Recall the meaning, then tap to check"}</p>
                )}
              </button>
              <div className="mt-3 flex justify-center">
                <button type="button" className="btn-ghost text-sm" onClick={() => speak(practice[0].word + ". " + (practice[0].example_sentence ?? ""))}>🔊 {mn ? "Дуудлага сонсох" : "Hear it"}</button>
              </div>
              {pFlipped && (
                <div className="mt-4 grid grid-cols-2 gap-2">
                  <button className="btn bg-amber-soft text-amber-800 hover:bg-amber-100" onClick={() => practiceNext(true)}>{mn ? "Дахин үзэх" : "Again"}</button>
                  <button className="btn bg-sage-50 text-sage-700 hover:bg-sage-100" onClick={() => practiceNext(false)}>{mn ? "Мэдэж байна" : "Knew it"}</button>
                </div>
              )}
            </>
          ) : (
            <div className="card p-8 text-center">
              <p className="text-3xl" aria-hidden>👏</p>
              <p className="mt-2 font-semibold text-navy-900">{mn ? "Дасгал дууслаа!" : "Practice finished!"}</p>
              <button type="button" className="btn-accent mt-4" onClick={() => startPractice(mine)}>{mn ? "Дахин давтах" : "Practise again"}</button>
            </div>
          )}
        </div>
      ) : card ? (
        <div>
          <button type="button" onClick={() => setFlipped(!flipped)} aria-label={mn ? "Карт эргүүлэх" : "Flip card"}
            className="card block min-h-64 w-full p-8 text-center transition hover:shadow-md">
            <span className="chip bg-violet-50 text-violet-700">{card.cefr_level} · {card.part_of_speech}{card.status === "new" ? (mn ? " · шинэ" : " · new") : ""}</span>
            {card.has_image && <img src={`/api/backend/vocabulary/${card.id}/image`} alt={card.word} loading="lazy" className="mx-auto mt-4 h-40 w-40 rounded-lg object-cover" />}
            <p className="mt-6 text-4xl font-bold text-navy-900">{card.word}</p>
            {card.pronunciation_ipa && <p className="mt-1 text-slate-500">{card.pronunciation_ipa}</p>}
            {flipped ? (
              <div className="mt-6 space-y-2 text-left">
                <p className="text-slate-800">{card.definition_en}</p>
                {card.definition_mn && <p className="text-sage-700" lang="mn">{card.definition_mn}</p>}
                {card.example_sentence && <p className="rounded-xl bg-slate-50 px-4 py-2 italic text-slate-700">“{card.example_sentence}”</p>}
              </div>
            ) : (
              <p className="mt-8 text-sm text-slate-400">{mn ? "Утгыг санаад, карт дээр дарж шалгаарай" : "Recall the meaning, then tap to check"}</p>
            )}
          </button>
          <div className="mt-3 flex flex-wrap justify-center gap-2">
            {card.lesson_id && (
              <Link href={`/lesson/${card.lesson_id}`} className="btn-ghost text-sm">📘 {mn ? card.lesson_title_mn ?? card.lesson_title : card.lesson_title}</Link>
            )}
            <button type="button" className="btn-ghost text-sm" onClick={() => speak(card.word + ". " + (card.example_sentence ?? ""))}>🔊 {mn ? "Дуудлага сонсох" : "Hear it"}</button>
          </div>
          {flipped && (
            <div className="mt-4 grid grid-cols-3 gap-2">
              <button className="btn bg-red-50 text-red-700 hover:bg-red-100" onClick={() => grade(1)}>{mn ? "Мартсан" : "Forgot"}</button>
              <button className="btn bg-amber-soft text-amber-800 hover:bg-amber-100" onClick={() => grade(3)}>{mn ? "Хэцүү" : "Hard"}</button>
              <button className="btn bg-sage-50 text-sage-700 hover:bg-sage-100" onClick={() => grade(5)}>{mn ? "Мэдэж байна" : "Knew it"}</button>
            </div>
          )}
        </div>
      ) : (
        <div className="card p-8 text-center">
          <p className="text-3xl" aria-hidden>🎉</p>
          <p className="mt-2 font-semibold text-navy-900">{mn ? "Өнөөдрийн үгс дууслаа!" : "You're done for today!"}</p>
          <p className="text-sm text-slate-600">{mn ? "Маргааш шинэ үгс болон давтах үгс гарна. Одоо хүсвэл өөрийн үгсээ дахин давтаж болно." : "New words and reviews will be ready tomorrow. You can practise your words again right now."}</p>
          {mine.length > 0 && <button type="button" className="btn-accent mt-4" onClick={() => startPractice(mine)}>🔁 {mn ? "Миний үгсийг дахин давтах" : "Practise my words again"}</button>}
        </div>
      )}

      <section className="card mt-8 p-5">
        <div className="mb-3 flex justify-between">
          <h2 className="font-semibold text-navy-900">{mn ? "Миний үгс" : "My words"}</h2>
          <span className="text-sm text-slate-500">{mastered}/{mine.length} {mn ? "эзэмшсэн" : "mastered"}</span>
        </div>
        {mine.length > 0 && (
          <div className="mb-3 flex flex-wrap gap-2">
            <button type="button" className="btn-ghost text-sm" onClick={() => startPractice(mine)}>🔁 {mn ? "Бүх үгээ давтах" : "Practise all my words"}</button>
            {mine.some((w) => w.status !== "mastered") && (
              <button type="button" className="btn-ghost text-sm" onClick={() => startPractice(mine.filter((w) => w.status !== "mastered"))}>{mn ? "Эзэмшээгүй үгс" : "Only words I haven't mastered"}</button>
            )}
          </div>
        )}
        <div className="flex flex-wrap gap-2">
          {mine.map((w) => (
            <button type="button" key={w.id} title={w.definition_en} onClick={() => startPractice([w])}
              className={`chip cursor-pointer ${w.status === "mastered" ? "bg-sage-100 text-sage-700" : w.status === "review" ? "bg-navy-50 text-navy-700" : "bg-amber-soft text-amber-800"}`}>
              {w.word}
            </button>
          ))}
          {!mine.length && <p className="text-sm text-slate-500">{mn ? "Одоогоор үг алга." : "No words yet."}</p>}
        </div>
      </section>
    </div>
  );
}
