"use client";

import { useParams, useRouter } from "next/navigation";
import { useCallback, useEffect, useRef, useState } from "react";
import { ErrorNote, Spinner } from "@/components/ui";
import { api, ApiError } from "@/lib/api";
import { useI18n } from "@/lib/i18n";

type Q = { n: number; type: string; prompt: string; group?: string; options?: { key: string; text: string }[] };
type Part = {
  index: number; minutes?: number; title: string; title_mn?: string; instructions?: string; instructions_mn?: string; passage?: string; figure_svg?: string; has_audio: boolean; has_file?: boolean;
  questions: Q[]; task?: number; prompt?: string; data?: string; min_words?: number; hint?: string; hint_mn?: string; part?: number; prompts?: string[]; prompt_topics?: (string | null)[]; prompt_min_words?: number[]; seconds?: number;
};
type Test = { slug: string; skill: string; title: string; title_mn: string | null; minutes: number; parts: Part[]; question_count: number };

type RecEvent = { results: ArrayLike<ArrayLike<{ transcript: string }> & { isFinal: boolean }>; resultIndex: number };
type Recognition = { lang: string; continuous: boolean; interimResults: boolean; start: () => void; stop: () => void; onresult: ((e: RecEvent) => void) | null; onend: (() => void) | null };

const fmt = (s: number) => `${String(Math.floor(Math.abs(s) / 60)).padStart(2, "0")}:${String(Math.abs(s) % 60).padStart(2, "0")}`;
const wc = (t: string) => (t.trim().match(/\S+/g) ?? []).length;

export default function IeltsTestRunner() {
  const { slug } = useParams<{ slug: string }>();
  const router = useRouter();
  const { lang } = useI18n();
  const mn = lang === "mn";
  const [test, setTest] = useState<Test | null>(null);
  const [answers, setAnswers] = useState<Record<string, string>>({});
  const [partI, setPartI] = useState(0);
  const [left, setLeft] = useState<number[]>([]);
  const [expired, setExpired] = useState<boolean[]>([]);
  const [notice, setNotice] = useState<string | null>(null);
  const [error, setError] = useState<ApiError | null>(null);
  const [busy, setBusy] = useState(false);
  const [confirm, setConfirm] = useState(false);
  const [plays, setPlays] = useState<Record<number, number>>({});
  const [speakingNow, setSpeakingNow] = useState(false);
  const player = useRef<HTMLAudioElement | null>(null);
  const [rec, setRec] = useState<string | null>(null);
  const started = useRef(Date.now());
  const recog = useRef<Recognition | null>(null);

  useEffect(() => {
    api.get<Test>(`/ielts-tests/${slug}`).then((t) => { setTest(t); setLeft(t.parts.map((p) => (p.minutes ?? t.minutes) * 60)); setExpired(t.parts.map(() => false)); started.current = Date.now(); }).catch(setError);
    try { const d = localStorage.getItem(`ielts-test-${slug}`); if (d) setAnswers(JSON.parse(d)); } catch { /* ignore */ }
    return () => { window.speechSynthesis?.cancel(); player.current?.pause(); recog.current?.stop(); };
  }, [slug]);

  const set = (k: string, v: string) => setAnswers((a) => {
    const n = { ...a, [k]: v };
    try { localStorage.setItem(`ielts-test-${slug}`, JSON.stringify(n)); } catch { /* ignore */ }
    return n;
  });

  const submit = useCallback(async () => {
    if (!test || busy) return;
    setBusy(true);
    try {
      const r = await api.post<{ id: string }>(`/ielts-tests/${slug}/submit`, { answers, seconds_used: Math.round((Date.now() - started.current) / 1000) });
      try { localStorage.removeItem(`ielts-test-${slug}`); } catch { /* ignore */ }
      router.push(`/ielts-tests/result/${r.id}`);
    } catch (e) { setError(e as ApiError); setBusy(false); setConfirm(false); }
  }, [answers, busy, router, slug, test]);

  // Each part has its own clock (as in the real test). Only the part you are working on counts down.
  useEffect(() => {
    if (!test) return;
    // Listening: a part's clock starts when its recording is first played, not when the page opens.
    if (test.skill === "listening" && test.parts[partI]?.has_audio && !(plays[partI] > 0)) return;
    const id = setInterval(() => setLeft((l) => l.map((v, i) => (i === partI && !expired[i] ? v - 1 : v))), 1000);
    return () => clearInterval(id);
  }, [test, partI, expired, plays]);

  useEffect(() => {
    if (!test || left.length === 0 || expired[partI] || left[partI] > 0) return;
    window.speechSynthesis?.cancel(); player.current?.pause(); recog.current?.stop();
    setExpired((e) => e.map((v, i) => (i === partI ? true : v)));
    if (partI < test.parts.length - 1) {
      setNotice(mn ? `Хэсэг ${partI + 1}-ийн хугацаа дууслаа. Дараагийн хэсэг рүү шилжлээ.` : `Time is up for part ${partI + 1}. Moving to the next part.`);
      setPartI(partI + 1); window.scrollTo(0, 0);
    } else {
      setNotice(mn ? "Хугацаа дууслаа. Хариултыг илгээж байна…" : "Time is up. Submitting your answers…");
      void submit();
    }
  }, [left, partI, test, expired, mn, submit]);

  async function playAudio(part: Part) {
    if (speakingNow) { window.speechSynthesis?.cancel(); player.current?.pause(); setSpeakingNow(false); return; }
    if (part.has_file) {
      // Recorded voices (female/male, British/Australian) generated on the server; same-origin request carries the session cookie.
      const res = await fetch(`/api/backend/ielts-tests/${slug}/audio/${part.index}/file`, { cache: "force-cache" });
      if (res.ok) {
        const url = URL.createObjectURL(await res.blob());
        const a = new Audio(url);
        player.current = a;
        a.onended = () => { setSpeakingNow(false); URL.revokeObjectURL(url); };
        a.onerror = () => setSpeakingNow(false);
        setPlays((p) => ({ ...p, [part.index]: (p[part.index] ?? 0) + 1 }));
        setSpeakingNow(true);
        await a.play().catch(() => setSpeakingNow(false));
        return;
      }
    }
    const r = await api.get<{ lines: { speaker: string | null; text: string }[] }>(`/ielts-tests/${slug}/audio/${part.index}`);
    setPlays((p) => ({ ...p, [part.index]: (p[part.index] ?? 0) + 1 }));
    setSpeakingNow(true);
    const speakers = [...new Set(r.lines.map((l) => l.speaker ?? ""))];
    r.lines.forEach((l, i) => {
      const u = new SpeechSynthesisUtterance(l.text);
      u.lang = "en-GB";
      u.pitch = 1 + (speakers.indexOf(l.speaker ?? "") % 2) * 0.25;
      if (i === r.lines.length - 1) u.onend = () => setSpeakingNow(false);
      window.speechSynthesis.speak(u);
    });
  }

  function toggleMic(key: string) {
    if (rec === key) { recog.current?.stop(); return; }
    const W = window as unknown as { SpeechRecognition?: new () => Recognition; webkitSpeechRecognition?: new () => Recognition };
    const C = W.SpeechRecognition ?? W.webkitSpeechRecognition;
    if (!C) return;
    recog.current?.stop();
    const r = new C();
    r.lang = "en-GB"; r.continuous = true; r.interimResults = false;
    r.onresult = (e) => {
      let t = "";
      for (let i = e.resultIndex; i < e.results.length; i++) if (e.results[i].isFinal) t += e.results[i][0].transcript + " ";
      if (t) setAnswers((a) => { const n = { ...a, [key]: ((a[key] ?? "") + " " + t).trim() }; try { localStorage.setItem(`ielts-test-${slug}`, JSON.stringify(n)); } catch { /* ignore */ } return n; });
    };
    r.onend = () => setRec(null);
    recog.current = r; setRec(key); r.start();
  }

  if (error) return <div className="mx-auto max-w-lg"><ErrorNote message={(mn && error.messageMn) || error.message} /></div>;
  if (!test) return <Spinner />;
  const part = test.parts[partI];
  const objective = test.skill === "listening" || test.skill === "reading";
  const allQ = objective ? test.parts.flatMap((p) => p.questions) : [];
  const answered = objective ? allQ.filter((q) => (answers[String(q.n)] ?? "").trim()).length : Object.values(answers).filter((v) => v.trim()).length;
  const canMic = typeof window !== "undefined" && !!((window as unknown as { SpeechRecognition?: unknown; webkitSpeechRecognition?: unknown }).SpeechRecognition || (window as unknown as { webkitSpeechRecognition?: unknown }).webkitSpeechRecognition);

  return (
    <div className="mx-auto max-w-5xl space-y-4">
      <div className="sticky top-0 z-20 -mx-2 flex flex-wrap items-center justify-between gap-3 rounded-2xl border border-slate-200 bg-white/95 px-4 py-3 backdrop-blur">
        <div>
          <h1 className="font-bold text-navy-900">{(mn && test.title_mn) || test.title}</h1>
          <p className="text-xs text-slate-500">{mn ? "Хариулсан" : "Answered"}: {answered}{objective ? ` / ${allQ.length}` : ""}</p>
        </div>
        <div className="flex items-center gap-3">
          <div className="text-right leading-tight">
            <span className={`font-mono text-2xl font-bold ${(left[partI] ?? 0) <= 60 ? "text-red-600" : "text-navy-800"}`} aria-label={mn ? "Энэ хэсгийн үлдсэн хугацаа" : "Time left in this part"}>{fmt(left[partI] ?? 0)}</span>
            <div className="text-[11px] text-slate-500">{test.skill === "listening" && part.has_audio && !(plays[partI] > 0) ? (mn ? "▶ Сонсох дарахад цаг эхэлнэ" : "Clock starts when you press Play") : <>{mn ? "Энэ хэсэг" : "This part"}</>} · {mn ? "нийт" : "total"} {fmt(left.reduce((a, b) => a + b, 0))}</div>
          </div>
          <button className="btn-accent" onClick={() => setConfirm(true)} disabled={busy}>{mn ? "Дуусгах" : "Finish"}</button>
        </div>
      </div>

      {test.parts.length > 1 && (
        <div className="flex flex-wrap gap-2">
          {test.parts.map((p, i) => (
            <button key={i} onClick={() => setPartI(i)} aria-pressed={i === partI}
              className={`rounded-full border px-4 py-1.5 text-sm font-medium ${i === partI ? "border-navy-800 bg-navy-800 text-white" : "border-slate-300 bg-white text-slate-700"}`}>
              {(mn && p.title_mn) || p.title}<span className="ml-2 text-xs opacity-70">{expired[i] ? (mn ? "дууссан" : "closed") : `${fmt(left[i] ?? 0)}`}</span>
            </button>
          ))}
        </div>
      )}

      {notice && <p className="rounded-xl border border-amber-300 bg-amber-50 px-4 py-3 text-sm text-amber-900" role="status">{notice}</p>}

      <div className={`rounded-2xl border border-slate-200 bg-white p-5 ${expired[partI] ? "pointer-events-none opacity-60" : ""}`}>
        {(part.instructions || part.prompt) && (
          <p className="mb-4 rounded-xl bg-navy-50 px-4 py-3 text-sm text-navy-900">{objective ? ((mn && part.instructions_mn) || part.instructions) : (mn && part.hint_mn) || part.hint}</p>
        )}

        {test.skill === "listening" && part.has_audio && (
          <div className="mb-5 flex items-center gap-3">
            <button className="btn-primary" onClick={() => playAudio(part)}>{speakingNow ? (mn ? "■ Зогсоох" : "■ Stop") : (mn ? "▶ Сонсох" : "▶ Play")}</button>
            <span className="text-xs text-slate-500">{mn ? "Бодит шалгалтад дууг нэг л удаа тоглуулдаг. Одоо " : "In the real test you hear the recording once. Plays so far: "}{plays[part.index] ?? 0}</span>
          </div>
        )}

        {test.skill === "reading" ? (
          <div className="grid gap-6 lg:grid-cols-2">
            <article className="max-h-[70vh] overflow-y-auto whitespace-pre-wrap rounded-xl bg-slate-50 p-4 text-[15px] leading-relaxed">{part.passage}</article>
            <Questions part={part} answers={answers} set={set} />
          </div>
        ) : test.skill === "listening" ? (
          <div className="space-y-4">
            {part.figure_svg && (
              // eslint-disable-next-line @next/next/no-img-element
              <img alt={mn ? "Газрын зураг, дүрслэл" : "Map or diagram for the questions"} className="mx-auto max-h-[28rem] rounded-xl border border-slate-200 bg-white p-2"
                src={`data:image/svg+xml;utf8,${encodeURIComponent(part.figure_svg)}`} />
            )}
            <Questions part={part} answers={answers} set={set} />
          </div>
        ) : test.skill === "writing" ? (
          <div className="space-y-3">
            <p className="whitespace-pre-wrap text-lg font-semibold text-navy-900">{part.prompt}</p>
            {part.figure_svg && (
              // eslint-disable-next-line @next/next/no-img-element
              <img alt={mn ? "Даалгаварт өгөгдсөн график, зураг" : "The chart, plan or diagram for this task"} className="mx-auto max-h-[30rem] w-full rounded-xl border border-slate-200 bg-white p-2"
                src={`data:image/svg+xml;utf8,${encodeURIComponent(part.figure_svg)}`} />
            )}
            {part.data && <pre className="overflow-x-auto rounded-xl bg-slate-50 p-4 text-sm">{part.data}</pre>}
            <textarea className="input min-h-[320px]" value={answers[String(part.index)] ?? ""} onChange={(e) => set(String(part.index), e.target.value)}
              placeholder={mn ? "Эндээс бичиж эхэлнэ үү…" : "Start writing here…"} />
            <p className={`text-sm ${wc(answers[String(part.index)] ?? "") >= (part.min_words ?? 0) ? "text-sage-700" : "text-slate-500"}`}>
              {wc(answers[String(part.index)] ?? "")} / {part.min_words}+ {mn ? "үг" : "words"}
            </p>
          </div>
        ) : (
          <div className="space-y-6">
            {part.prompts?.map((p, qi) => {
              const key = `${part.index}-${qi}`;
              const need = part.prompt_min_words?.[qi] ?? part.min_words;
              const topic = part.prompt_topics?.[qi];
              return (
                <div key={key} className="space-y-2">
                  {topic && <p className="mt-2 text-xs font-bold uppercase tracking-wide text-sage-700">{mn ? "Сэдэв" : "Topic"}: {topic}</p>}
                  <p className="whitespace-pre-wrap font-semibold text-navy-900">{qi + 1}. {p}</p>
                  <textarea className="input min-h-[110px]" value={answers[key] ?? ""} onChange={(e) => set(key, e.target.value)}
                    placeholder={mn ? "Чангаар хариулж, бичвэр энд гарна. Эсвэл гараар бичнэ." : "Answer out loud and the text appears here, or type it."} />
                  <div className="flex items-center gap-3 text-sm text-slate-500">
                    {canMic && <button type="button" className={rec === key ? "btn-accent" : "btn-outline"} onClick={() => toggleMic(key)}>{rec === key ? (mn ? "■ Зогсоох" : "■ Stop") : (mn ? "🎙 Ярих" : "🎙 Speak")}</button>}
                    <span>{wc(answers[key] ?? "")} / {need}+ {mn ? "үг" : "words"}</span>
                  </div>
                </div>
              );
            })}
          </div>
        )}
      </div>

      <div className="flex justify-between">
        <button className="btn-outline" disabled={partI === 0} onClick={() => { setPartI(partI - 1); window.scrollTo(0, 0); }}>{mn ? "← Өмнөх" : "← Previous"}</button>
        {partI < test.parts.length - 1
          ? <button className="btn-primary" onClick={() => { setPartI(partI + 1); window.scrollTo(0, 0); }}>{mn ? "Дараах →" : "Next →"}</button>
          : <button className="btn-accent" onClick={() => setConfirm(true)}>{mn ? "Дуусгах" : "Finish"}</button>}
      </div>

      {confirm && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/40 p-4" role="dialog" aria-modal="true">
          <div className="w-full max-w-sm space-y-4 rounded-2xl bg-white p-6">
            <h2 className="text-lg font-bold text-navy-900">{mn ? "Тестээ дуусгах уу?" : "Finish the test?"}</h2>
            <p className="text-sm text-slate-600">{objective ? `${answered} / ${allQ.length} ${mn ? "асуултад хариулсан байна." : "questions answered."}` : `${answered} ${mn ? "хариулт бичсэн байна." : "responses written."}`}</p>
            <div className="flex justify-end gap-2">
              <button className="btn-outline" onClick={() => setConfirm(false)}>{mn ? "Үргэлжлүүлэх" : "Keep going"}</button>
              <button className="btn-accent" onClick={submit} disabled={busy}>{busy ? "…" : mn ? "Дуусгах" : "Finish"}</button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

function Questions({ part, answers, set }: { part: Part; answers: Record<string, string>; set: (k: string, v: string) => void }) {
  return (
    <div className="space-y-5">
      {part.questions.map((q) => {
        const k = String(q.n); const v = answers[k] ?? "";
        if (q.type === "multi") {
          const mates = part.questions.filter((x) => x.group === q.group);
          if (mates[0].n !== q.n) return null;            // the whole "choose two" group is drawn once
          const picked = mates.map((m) => answers[String(m.n)] ?? "").filter(Boolean);
          const toggle = (key: string) => {
            if (picked.includes(key)) {
              const rest = picked.filter((x) => x !== key);
              mates.forEach((m, i) => set(String(m.n), rest[i] ?? ""));
            } else if (picked.length < mates.length) {
              const next = [...picked, key];
              mates.forEach((m, i) => set(String(m.n), next[i] ?? ""));
            }
          };
          return (
            <div key={q.n} className="space-y-2">
              <p className="font-medium text-slate-900"><span className="mr-2 inline-flex h-6 min-w-6 items-center justify-center rounded-full bg-navy-100 px-1 text-xs font-bold text-navy-800">{mates[0].n}–{mates[mates.length - 1].n}</span>{q.prompt}</p>
              <div className="flex flex-col gap-2">
                {q.options?.map((o) => (
                  <label key={o.key} className={`flex cursor-pointer items-start gap-3 rounded-xl border px-3 py-2 text-sm ${picked.includes(o.key) ? "border-navy-800 bg-navy-50" : "border-slate-300 bg-white hover:border-navy-300"}`}>
                    <input type="checkbox" checked={picked.includes(o.key)} onChange={() => toggle(o.key)} className="mt-1" />
                    <span><b>{o.key}.</b> {o.text}</span>
                  </label>
                ))}
              </div>
            </div>
          );
        }
        return (
          <div key={q.n} className="space-y-2">
            <p className="font-medium text-slate-900"><span className="mr-2 inline-flex h-6 w-6 items-center justify-center rounded-full bg-navy-100 text-xs font-bold text-navy-800">{q.n}</span>{q.prompt}</p>
            {q.options ? (
              <div className="flex flex-wrap gap-2">
                {q.options.map((o) => (
                  <button key={o.key} type="button" aria-pressed={v === o.key} onClick={() => set(k, v === o.key ? "" : o.key)}
                    className={`rounded-xl border px-3 py-2 text-sm ${v === o.key ? "border-navy-800 bg-navy-800 text-white" : "border-slate-300 bg-white text-slate-700 hover:border-navy-300"}`}>
                    {q.type === "mcq" || q.type === "matching" ? (o.text ? `${o.key}. ` : o.key) : ""}{o.text}
                  </button>
                ))}
              </div>
            ) : (
              <input className="input max-w-sm" value={v} onChange={(e) => set(k, e.target.value)} autoComplete="off" aria-label={`${q.n}`} />
            )}
          </div>
        );
      })}
    </div>
  );
}
