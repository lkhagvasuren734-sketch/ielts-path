"use client";

import Link from "next/link";
import { useCallback, useEffect, useRef, useState } from "react";
import { SpeakingInput } from "@/components/lesson/SpeakingInput";
import { LoadError, PageHeader, Spinner } from "@/components/ui";
import { api, ApiError } from "@/lib/api";
import { useI18n } from "@/lib/i18n";

type Opt = { key: string; text: string };
type Q = { id: string; prompt: string; options: Opt[] };
type Reading = { id: string; text: string; questions: Q[] };
type Listening = { id: string; audio: string; has_audio: boolean; turns?: { speaker: string; text: string }[]; questions: Q[] };
type Content = { variant: number; section_minutes: number; reading: Reading[]; listening: Listening[]; writing: { prompt: string; prompt_mn: string; min_words: number };
  speaking: { prompt: string; prompt_mn: string }[] };
type Para = { en: string; mn: string };
type Result = { id: string; overall: string; overall_index: number; english_only: boolean; locked?: boolean;
  skills: Record<string, { level: string; index: number; borderline?: boolean }>; feedback: Record<string, Para[]>; summary: Para[]; disclaimer_en: string; disclaimer_mn: string };
type Status = { available: boolean; in_progress: string | null; next_available_at: string | null; last_result_id: string | null; section_minutes: number };

const SECTIONS = ["reading", "listening", "writing", "speaking"] as const;
type Section = (typeof SECTIONS)[number];
const LEVELS = ["A1", "A2", "B1", "B2", "C1", "C2"];
const NAME: Record<Section, [string, string]> = { reading: ["Reading", "Унших"], listening: ["Listening", "Сонсох"], writing: ["Writing", "Бичих"], speaking: ["Speaking", "Ярих"] };

function Timer({ minutes, onEnd }: { minutes: number; onEnd: () => void }) {
  const [left, setLeft] = useState(minutes * 60);
  const end = useRef(onEnd);
  end.current = onEnd;
  useEffect(() => {
    const t = setInterval(() => setLeft((x) => { if (x <= 1) { clearInterval(t); setTimeout(() => end.current(), 0); return 0; } return x - 1; }), 1000);
    return () => clearInterval(t);
  }, []);
  return <span className={`rounded-full px-3 py-1 text-sm font-semibold tabular-nums ${left < 60 ? "bg-red-100 text-red-700" : "bg-slate-100 text-slate-700"}`}>⏱ {Math.floor(left / 60)}:{String(left % 60).padStart(2, "0")}</span>;
}

function Choice({ q, value, onChange }: { q: Q; value?: string; onChange: (v: string) => void }) {
  return (
    <div className="mt-3">
      <p className="font-medium text-slate-900">{q.prompt}</p>
      <div className="mt-2 grid gap-2 sm:grid-cols-3">
        {q.options.map((o) => (
          <button key={o.key} type="button" onClick={() => onChange(o.key)}
            className={`rounded-xl border px-3 py-2 text-left text-sm font-medium transition ${value === o.key ? "border-sage-500 bg-sage-50 text-sage-800" : "border-slate-200 bg-white hover:border-slate-300"}`}>{o.text}</button>
        ))}
      </div>
    </div>
  );
}

function Clip({ item, plays, onPlay }: { item: Listening; plays: number; onPlay: () => void }) {
  const { pick } = useI18n();
  const url = useRef<string | null>(null);
  const player = useRef<HTMLAudioElement | null>(null);
  const [busy, setBusy] = useState(false);
  const left = 2 - plays;
  useEffect(() => () => { player.current?.pause(); window.speechSynthesis?.cancel(); }, []);
  async function play() {
    if (left <= 0 || busy) return;
    setBusy(true);
    onPlay();
    try {
      if (item.has_audio) {
        if (!url.current) {
          const r = await fetch(`/api/backend/level-test/audio/${item.audio}`, { credentials: "include" });
          if (!r.ok) throw new Error("x");
          url.current = URL.createObjectURL(await r.blob());
        }
        const a = new Audio(url.current);
        player.current?.pause();
        player.current = a;
        a.onended = () => setBusy(false);
        await a.play();
        return;
      }
    } catch { /* browser voice below */ }
    const synth = window.speechSynthesis;
    const turns = item.turns ?? [];
    let i = 0;
    const next = () => {
      if (i >= turns.length) { setBusy(false); return; }
      const t = turns[i++];
      const u = new SpeechSynthesisUtterance(t.text);
      u.lang = "en-GB"; u.rate = 0.9; u.pitch = i % 2 ? 1.15 : 0.8;
      u.onend = next;
      synth.speak(u);
    };
    synth.cancel();
    next();
  }
  return (
    <button type="button" className="btn-primary" disabled={left <= 0 || busy} onClick={play}>
      🔊 {busy ? pick("Playing…", "Тоглож байна…") : pick("Play recording", "Бичлэг тоглуулах")} ({left} {pick("left", "удаа үлдсэн")})
    </button>
  );
}

function SkillBar({ level, idx }: { level: string; idx: number }) {
  return (
    <div className="mt-2 flex gap-1">
      {LEVELS.map((l, i) => <span key={l} className={`h-2 flex-1 rounded-full ${i < idx ? "bg-sky-500" : "bg-slate-200"}`} title={l} />)}
      <span className="sr-only">{level}</span>
    </div>
  );
}

function ResultView({ r }: { r: Result }) {
  const { pick, lang } = useI18n();
  const showMn = !r.english_only;
  const P = ({ list }: { list: Para[] }) => (
    <div className="mt-2 space-y-2 text-sm leading-relaxed text-slate-700">
      {list.map((p, i) => <div key={i}><p>{p.en}</p>{showMn && <p className="text-slate-500">{p.mn}</p>}</div>)}
    </div>
  );
  return (
    <div className="space-y-5">
      <div className="card bg-gradient-to-br from-navy-800 to-navy-950 p-6 text-white">
        <p className="text-xs font-semibold uppercase tracking-wider text-sage-300">{pick("Your overall level", "Таны ерөнхий түвшин")}</p>
        <p className="mt-1 text-5xl font-bold">{r.overall}</p>
        <p className="mt-1 text-sm text-navy-200">{pick("An estimate from this short test.", "Энэ богино шалгалтаас гарсан тооцоолол.")}</p>
      </div>
      {r.locked && (
        <div className="card p-5 text-center">
          <p className="font-semibold text-navy-900">🔒 {pick("The detailed breakdown is for members", "Дэлгэрэнгүй задаргаа гишүүдэд нээлттэй")}</p>
          <p className="mt-1 text-sm text-slate-600">{pick("Members see the level of each skill (Listening, Reading, Writing, Speaking) and written feedback on strong and weak parts.", "Гишүүд чадвар бүрийн (сонсох, унших, бичих, ярих) түвшин болон хүчтэй, сул талын тайлбарыг харна.")}</p>
          <Link href="/membership" className="btn-accent mt-3 inline-block">{pick("Choose a plan", "Багц сонгох")}</Link>
        </div>
      )}
      {!r.locked && <div className="grid gap-4 sm:grid-cols-2">
        {SECTIONS.map((s) => (
          <div key={s} className="card p-5">
            <div className="flex items-baseline justify-between">
              <h3 className="font-semibold text-navy-900">{pick(NAME[s][0], NAME[s][1])}</h3>
              <span className="text-2xl font-bold text-navy-800">{r.skills[s].level}{r.skills[s].borderline ? "+" : ""}</span>
            </div>
            <SkillBar level={r.skills[s].level} idx={r.skills[s].index} />
            <P list={r.feedback[s] ?? []} />
          </div>
        ))}
      </div>}
      {!r.locked && <div className="card p-5">
        <h3 className="font-semibold text-navy-900">{pick("What to do next", "Дараа нь юу хийх вэ")}</h3>
        <P list={r.summary} />
      </div>}
      <p className="rounded-xl bg-amber-50 p-4 text-sm text-amber-900">{lang === "mn" && showMn ? r.disclaimer_mn : r.disclaimer_en}{showMn && lang !== "mn" ? ` ${r.disclaimer_mn}` : ""}</p>
    </div>
  );
}

export default function LevelTestPage() {
  const { pick, lang } = useI18n();
  const [status, setStatus] = useState<Status | null>(null);
  const [attempt, setAttempt] = useState<{ id: string; content: Content } | null>(null);
  const [result, setResult] = useState<Result | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [section, setSection] = useState(0);
  const [reading, setReading] = useState<Record<string, string>>({});
  const [listening, setListening] = useState<Record<string, string>>({});
  const [plays, setPlays] = useState<Record<string, number>>({});
  const [writing, setWriting] = useState("");
  const [speaking, setSpeaking] = useState<string[]>(["", "", ""]);
  const [busy, setBusy] = useState(false);

  const [failed, setFailed] = useState(false);
  const load = useCallback(() => { setFailed(false); return api.get<Status>("/level-test").then(setStatus).catch(() => setFailed(true)); }, []);
  useEffect(() => { void load(); }, [load]);

  async function begin() {
    setError(null); setBusy(true);
    try {
      const r = await api.post<{ id: string; content: Content }>("/level-test/start");
      setAttempt(r); setSection(0); setReading({}); setListening({}); setPlays({}); setWriting(""); setSpeaking(["", "", ""]);
    } catch (e) { setError(e instanceof ApiError ? (lang === "mn" && e.messageMn) || e.message : pick("Something went wrong. Please try again.", "Алдаа гарлаа. Дахин оролдоно уу.")); void load(); }
    setBusy(false);
  }
  async function showLast() {
    if (!status?.last_result_id) return;
    setResult(await api.get<Result>(`/level-test/results/${status.last_result_id}`));
  }
  const submit = useCallback(async () => {
    if (!attempt || busy) return;
    setBusy(true);
    try {
      const r = await api.post<Result>(`/level-test/attempts/${attempt.id}/submit`, { reading, listening, writing, speaking });
      setResult(r); setAttempt(null); void load();
    } catch (e) { setError(e instanceof ApiError ? (lang === "mn" && e.messageMn) || e.message : pick("Something went wrong. Please try again.", "Алдаа гарлаа. Дахин оролдоно уу.")); }
    setBusy(false);
  }, [attempt, busy, reading, listening, writing, speaking, load, lang, pick]);
  const advance = useCallback(() => {
    if (section >= SECTIONS.length - 1) void submit(); else { setSection((s) => s + 1); window.scrollTo(0, 0); }
  }, [section, submit]);

  if (!status && failed) return <LoadError onRetry={() => void load()} />;
  if (!status) return <Spinner />;
  if (result) return <div><PageHeader title={pick("Level test result", "Түвшин тогтоох шалгалтын дүн")} /><ResultView r={result} /></div>;

  if (!attempt) {
    return (
      <div className="space-y-5">
        <PageHeader title={pick("Level test", "Түвшин тогтоох шалгалт")}
          subtitle={pick("A short test of reading, listening, writing and speaking. It shows your level in each skill and what to improve.", "Унших, сонсох, бичих, ярих гэсэн богино шалгалт. Чадвар тус бүрийн түвшин, сайжруулах зүйлийг харуулна.")} />
        <div className="card space-y-3 p-6 text-sm text-slate-700">
          <p className="rounded-xl bg-sage-50 px-4 py-2.5 text-sm text-sage-900">
            {pick("This test covers every level from A1 to C2. If you do not reach A1, you start at Pre-A1 (A0). To enter B1 and above, use the placement test.",
              "Энэ шалгалт A1-аас C2 хүртэлх бүх түвшинг хамарна. A1-д хүрэхгүй бол Pre-A1 (A0) түвшнээс суралцаж эхэлнэ. B1 болон түүнээс дээш түвшинд нэвтрэхийг түвшин тогтоох (placement) шалгалтаар тогтооно.")}{" "}
            <Link href="/placement" className="font-semibold underline">{pick("Open the placement test", "Placement шалгалт нээх")}</Link>
          </p>
          <p>• {pick(`Four parts, up to ${status.section_minutes} minutes each.`, `Дөрвөн хэсэг, хэсэг бүр ${status.section_minutes} минут хүртэл.`)}</p>
          <p>• {pick("Questions get harder from A1 to C2. Do not worry if the last ones are too hard.", "Асуултууд A1-аас C2 хүртэл хүндэрнэ. Сүүлийн асуултууд хэцүү байвал санаа зовох хэрэггүй.")}</p>
          <p>• {pick("You can take the test once a day.", "Шалгалтыг өдөрт нэг удаа өгнө.")}</p>
          <p>• {pick("For the speaking part, allow the microphone or type your answers.", "Ярих хэсэгт микрофоныг зөвшөөрөх эсвэл хариултаа бичнэ үү.")}</p>
          {error && <p className="rounded-lg bg-red-50 p-3 text-red-700">{error}</p>}
          <div className="flex flex-wrap gap-3 pt-2">
            {status.available
              ? <button className="btn-primary" disabled={busy} onClick={begin}>{status.in_progress ? pick("Continue the test", "Шалгалтыг үргэлжлүүлэх") : pick("Start the test", "Шалгалт эхлүүлэх")}</button>
              : <p className="rounded-lg bg-slate-100 px-4 py-2 font-medium text-slate-700">{pick("You have already taken the test today. Come back tomorrow.", "Та өнөөдөр шалгалт өгсөн байна. Маргааш дахин өгнө үү.")}</p>}
            {status.last_result_id && <button className="btn-outline" onClick={showLast}>{pick("See my last result", "Сүүлийн дүнгээ харах")}</button>}
          </div>
        </div>
        <p className="text-xs text-slate-500">{pick("This placement test does not measure your level with 100% reliability. It is short and checks your general knowledge.", "Энэхүү түвшин тогтоох шалгалт нь таны түвшинг 100% найдвартай үнэлэхгүй бөгөөд таны ерөнхий мэдлэгийг шалгах зорилготой болно.")}</p>
      </div>
    );
  }

  const c = attempt.content;
  const name = SECTIONS[section];
  return (
    <div className="space-y-5">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div>
          <p className="text-xs font-semibold uppercase tracking-wide text-slate-500">{pick("Part", "Хэсэг")} {section + 1} / 4</p>
          <h1 className="text-2xl font-bold text-navy-900">{pick(NAME[name][0], NAME[name][1])}</h1>
        </div>
        <Timer key={name} minutes={c.section_minutes} onEnd={advance} />
      </div>

      {name === "reading" && c.reading.map((it, i) => (
        <div key={it.id} className="card p-5">
          <p className="text-xs font-semibold text-slate-400">{i + 1} / {c.reading.length}</p>
          <p className="mt-1 whitespace-pre-line leading-relaxed text-slate-800">{it.text}</p>
          {it.questions.map((q) => <Choice key={q.id} q={q} value={reading[q.id]} onChange={(v) => setReading({ ...reading, [q.id]: v })} />)}
        </div>
      ))}

      {name === "listening" && c.listening.map((it, i) => (
        <div key={it.id} className="card p-5">
          <p className="mb-2 text-xs font-semibold text-slate-400">{i + 1} / {c.listening.length}</p>
          <Clip item={it} plays={plays[it.id] ?? 0} onPlay={() => setPlays((p) => ({ ...p, [it.id]: (p[it.id] ?? 0) + 1 }))} />
          {it.questions.map((q) => <Choice key={q.id} q={q} value={listening[q.id]} onChange={(v) => setListening({ ...listening, [q.id]: v })} />)}
        </div>
      ))}

      {name === "writing" && (
        <div className="card p-5">
          <p className="font-medium text-slate-900">{c.writing.prompt}</p>
          <p className="text-sm text-slate-500">{c.writing.prompt_mn}</p>
          <textarea className="input mt-3 min-h-56 w-full" value={writing} onChange={(e) => setWriting(e.target.value)} placeholder={pick("Write here…", "Энд бичнэ үү…")} />
          <p className="mt-1 text-xs text-slate-500">{writing.trim() ? writing.trim().split(/\s+/).length : 0} / {c.writing.min_words}+ {pick("words", "үг")}</p>
        </div>
      )}

      {name === "speaking" && c.speaking.map((s, i) => (
        <div key={i} className="card p-5">
          <p className="font-medium text-slate-900">{i + 1}. {s.prompt}</p>
          <p className="mb-3 text-sm text-slate-500">{s.prompt_mn}</p>
          <SpeakingInput value={speaking[i]} onChange={(v) => setSpeaking((a) => a.map((x, j) => (j === i ? v : x)))} onDuration={() => {}} />
        </div>
      ))}

      {error && <p className="rounded-lg bg-red-50 p-3 text-sm text-red-700">{error}</p>}
      <div className="flex justify-end">
        <button className="btn-primary" disabled={busy} onClick={advance}>
          {section >= SECTIONS.length - 1 ? (busy ? pick("Marking…", "Шалгаж байна…") : pick("Finish and see my result", "Дуусгаад дүнгээ харах")) : pick("Next part →", "Дараагийн хэсэг →")}
        </button>
      </div>
    </div>
  );
}
