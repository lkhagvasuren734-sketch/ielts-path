"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useRef, useState } from "react";
import { api, ApiError } from "@/lib/api";
import { useI18n } from "@/lib/i18n";

type Msg = { id: string; question: string; answer: string };
type Status = { enabled: boolean; member: boolean; daily_limit: number; remaining: number; messages: Msg[] };
/** The lesson the student has open, "exam" while one is being taken, null while it is not known yet. */
type Place = { lessonId: string; title: string; raised?: boolean } | "exam" | null; // raised: the result bar is at the bottom of the page

const MAX = 1000;
const EVENT = "boro-place";
let place: Place = null;

/** A lesson page tells BORO which lesson is open. */
export function useBoroPlace(p: Place) {
  const key = p === null || p === "exam" ? p : `${p.lessonId}\n${p.title}\n${p.raised ? 1 : ""}`;
  useEffect(() => {
    place = key === null || key === "exam" ? key : { lessonId: key.split("\n")[0], title: key.split("\n")[1], raised: !!key.split("\n")[2] };
    window.dispatchEvent(new Event(EVENT));
    return () => { place = null; window.dispatchEvent(new Event(EVENT)); };
  }, [key]);
}

/** Tests: BORO stays away. The list of IELTS tests and the results are fine. */
const isTest = (path: string) => /^\/(placement|level-test)(\/?$)/.test(path) || /^\/ielts-tests\/(?!result\/)[^/]+/.test(path);

/** BORO writes plain text with **bold** words. */
function Answer({ text }: { text: string }) {
  return <>{text.split(/\*\*(.+?)\*\*/g).map((s, i) => (i % 2 ? <strong key={i}>{s}</strong> : s))}</>;
}

export function BoroChat() {
  const path = usePathname();
  const { lang } = useI18n();
  const t = (mn: string, en: string) => (lang === "mn" ? mn : en);
  const [status, setStatus] = useState<Status | null>(null);
  const [here, setHere] = useState<Place>(null);
  const [open, setOpen] = useState(false);
  const [text, setText] = useState("");
  const [asking, setAsking] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const end = useRef<HTMLDivElement>(null);
  const box = useRef<HTMLTextAreaElement>(null);
  const button = useRef<HTMLButtonElement>(null);

  useEffect(() => { api.get<Status>("/boro").then(setStatus).catch(() => {}); }, []);
  useEffect(() => {
    const read = () => setHere(place);
    read();
    window.addEventListener(EVENT, read);
    return () => window.removeEventListener(EVENT, read);
  }, []);
  const hidden = !status?.enabled || isTest(path) || (path.startsWith("/lesson/") && (here === null || here === "exam"));
  useEffect(() => { if (hidden) setOpen(false); }, [hidden]);
  useEffect(() => { if (open) box.current?.focus(); }, [open]);
  useEffect(() => { if (open) end.current?.scrollIntoView({ block: "end" }); }, [open, asking, error, status?.messages.length]);

  if (hidden || !status) return null;
  const lesson = here !== "exam" ? here : null;

  function close() { setOpen(false); button.current?.focus(); }

  async function send(question: string) {
    const q = question.trim();
    if (q.length < 2 || asking) return;
    setAsking(q); setText(""); setError(null);
    try {
      const r = await api.post<Msg & { remaining: number }>("/boro/ask", { question: q, lesson_id: lesson?.lessonId ?? null, lang });
      setStatus((s) => s && { ...s, remaining: r.remaining, messages: [...s.messages, r] });
    } catch (e) {
      setError(e instanceof ApiError ? (lang === "mn" && e.messageMn) || e.message : t("Холболт тасарлаа. Дахин оролдоно уу.", "Connection lost. Please try again."));
      setText(q);
      if (e instanceof ApiError && e.code === "boro_daily_limit") setStatus((s) => s && { ...s, remaining: 0 });
    } finally { setAsking(null); box.current?.focus(); }
  }

  async function clear() {
    try { await api.del("/boro/messages"); setStatus((s) => s && { ...s, messages: [] }); setError(null); }
    catch { setError(t("Чат цэвэрлэж чадсангүй.", "The chat could not be cleared.")); }
  }

  const ideas = lesson
    ? [t("Энэ хичээлийг энгийнээр тайлбарлаж өгөөч", "Explain this lesson simply"), t("Өөр жишээ өгүүлбэр хэлээч", "Give me more example sentences")]
    : [t("a, an, the-г хэзээ хэрэглэх вэ?", "When do I use a, an and the?"), t("Шинэ үг яаж цээжлэх вэ?", "How can I remember new words?")];

  return (
    <>
      <button ref={button} type="button" onClick={() => setOpen(true)} aria-expanded={open}
        className={`fixed right-4 z-30 h-12 items-center gap-2 rounded-full bg-navy-800 px-5 text-sm font-semibold text-white shadow-lg hover:bg-navy-700 lg:right-6 ${lesson?.raised ? "bottom-[calc(13.5rem+env(safe-area-inset-bottom))] lg:bottom-32" : "bottom-[calc(5rem+env(safe-area-inset-bottom))] lg:bottom-6"} ${open ? "hidden" : "flex"}`}>
        {t("BORO-гоос асуух", "Ask BORO")}
      </button>
      {open && (
        <section role="dialog" aria-label="BORO" onKeyDown={(e) => { if (e.key === "Escape") close(); }}
          className="fixed inset-x-0 bottom-0 z-50 flex h-[85dvh] flex-col rounded-t-2xl border border-slate-200 bg-white shadow-2xl sm:inset-x-auto sm:bottom-6 sm:right-6 sm:h-[min(620px,85dvh)] sm:w-96 sm:rounded-2xl">
          <header className="flex items-start justify-between gap-3 border-b border-slate-200 px-4 py-3">
            <div className="min-w-0">
              <h2 className="font-semibold text-navy-900">BORO</h2>
              <p className="truncate text-xs text-slate-600">{lesson ? `${t("Хичээл", "Lesson")}: ${lesson.title}` : t("Англи хэлний AI туслах", "AI helper for English")}</p>
            </div>
            <div className="flex shrink-0 items-center gap-1">
              {status.messages.length > 0 && !asking && <button type="button" onClick={clear} className="rounded-lg px-2 py-2 text-xs font-semibold text-slate-600 hover:bg-slate-100">{t("Чат цэвэрлэх", "Clear chat")}</button>}
              <button type="button" onClick={close} aria-label={t("Хаах", "Close")} className="flex h-10 w-10 items-center justify-center rounded-full text-xl leading-none text-slate-600 hover:bg-slate-100">×</button>
            </div>
          </header>

          {!status.member ? (
            <div className="flex flex-1 flex-col items-center justify-center gap-4 p-6 text-center">
              <p className="text-sm text-slate-700">{t("BORO гишүүдийн англи хэлний асуултад хариулдаг.", "BORO answers members' questions about English.")}</p>
              <Link href="/membership" onClick={() => setOpen(false)} className="btn-primary">{t("Багцуудыг харах", "See the plans")}</Link>
            </div>
          ) : (
            <>
              <div className="flex-1 space-y-3 overflow-y-auto px-4 py-4 text-sm leading-relaxed" aria-live="polite">
                <p className="text-slate-700">{t("Сайн уу! Би BORO, хүн биш AI туслах. Англи хэлний талаар монгол эсвэл англиар асуугаарай.", "Hi! I'm BORO, an AI helper, not a person. Ask me about English, in English or Mongolian.")}</p>
                {status.messages.length === 0 && !asking && (
                  <div className="flex flex-col items-start gap-2">
                    {ideas.map((x) => <button key={x} type="button" disabled={status.remaining === 0} onClick={() => send(x)} className="rounded-xl border border-slate-300 px-3 py-2 text-left text-navy-800 hover:bg-navy-50 disabled:opacity-50">{x}</button>)}
                  </div>
                )}
                {status.messages.map((m) => (
                  <div key={m.id} className="space-y-3">
                    <p className="ml-8 whitespace-pre-wrap break-words rounded-xl bg-navy-50 px-3 py-2 text-navy-900">{m.question}</p>
                    <div className="mr-4 whitespace-pre-wrap break-words text-slate-800"><Answer text={m.answer} /></div>
                  </div>
                ))}
                {asking && (
                  <>
                    <p className="ml-8 whitespace-pre-wrap break-words rounded-xl bg-navy-50 px-3 py-2 text-navy-900">{asking}</p>
                    <p className="text-slate-600">{t("BORO бичиж байна…", "BORO is writing…")}</p>
                  </>
                )}
                {error && <p role="alert" className="rounded-xl border border-red-200 bg-red-50 px-3 py-2 text-red-800">{error}</p>}
                <div ref={end} />
              </div>
              <form className="border-t border-slate-200 px-4 pb-[calc(0.75rem+env(safe-area-inset-bottom))] pt-3" onSubmit={(e) => { e.preventDefault(); void send(text); }}>
                <div className="flex items-end gap-2">
                  <textarea ref={box} rows={2} maxLength={MAX} value={text} onChange={(e) => setText(e.target.value)} disabled={status.remaining === 0}
                    onKeyDown={(e) => { if (e.key === "Enter" && !e.shiftKey && !e.nativeEvent.isComposing) { e.preventDefault(); void send(text); } }}
                    aria-label={t("BORO-д бичих асуулт", "Your question for BORO")} placeholder={t("Асуултаа бичээрэй", "Type your question")} className="input resize-none" />
                  <button className="btn-primary" disabled={!!asking || text.trim().length < 2 || status.remaining === 0}>{t("Илгээх", "Send")}</button>
                </div>
                <p className="mt-2 text-xs text-slate-600">
                  {status.remaining === 0 ? t("Өнөөдрийн асуулт дууслаа. Маргааш дахин асуугаарай.", "No questions left today. Come back tomorrow.")
                    : t(`Өнөөдөр ${status.remaining} асуулт үлдсэн.`, `${status.remaining} questions left today.`)}{" "}
                  {t("BORO алдаж болно. Хувийн мэдээллээ бүү бичээрэй.", "BORO can make mistakes. Don't share personal details.")}{" "}
                  <Link href="/feedback" onClick={() => setOpen(false)} className="font-medium text-sky-700 underline">{t("Буруу хариулт мэдэгдэх", "Report a wrong answer")}</Link>
                </p>
              </form>
            </>
          )}
        </section>
      )}
    </>
  );
}
