"use client";

import { useParams, useRouter } from "next/navigation";
import { useCallback, useEffect, useMemo, useRef, useState, type CSSProperties, type ReactNode } from "react";
import { ErrorNote, Spinner } from "@/components/ui";
import { groupsOf, QuestionGroups, type Q } from "@/components/cd-ielts/questions";
import { HighlightText, type Mark } from "@/components/cd-ielts/highlight";
import { api, ApiError } from "@/lib/api";
import { useI18n } from "@/lib/i18n";
import { useMe } from "@/lib/me";

type Part = {
  index: number; minutes?: number; title: string; title_mn?: string; instructions?: string; instructions_mn?: string; passage?: string; figure_svg?: string; has_audio: boolean; has_file?: boolean;
  questions: Q[]; task?: number; prompt?: string; data?: string; min_words?: number; hint?: string; hint_mn?: string; part?: number; prompts?: string[]; prompt_topics?: (string | null)[]; prompt_min_words?: number[]; seconds?: number;
};
type Test = { slug: string; skill: string; title: string; title_mn: string | null; minutes: number; parts: Part[]; question_count: number };

type RecEvent = { results: ArrayLike<ArrayLike<{ transcript: string }> & { isFinal: boolean }>; resultIndex: number };
type Recognition = { lang: string; continuous: boolean; interimResults: boolean; start: () => void; stop: () => void; onresult: ((e: RecEvent) => void) | null; onend: (() => void) | null };

type Theme = "standard" | "inverse" | "yellow";
type Settings = { size: 0 | 1 | 2; theme: Theme };

// Colour schemes offered by the computer test's settings menu.
const THEMES: Record<Theme, Record<string, string>> = {
  standard: { bg: "#ffffff", fg: "#1d1f21", panel: "#f1f2f4", line: "#d5d9de", "line-strong": "#8d96a0", muted: "#7a838d", accent: "#2f6bb7", "accent-soft": "rgba(47,107,183,.25)", hover: "#f1f5fa", selected: "#e2ecf8", current: "#f3f8fe", bar: "#ffffff", foot: "#eceef1" },
  inverse: { bg: "#000000", fg: "#ffffff", panel: "#161616", line: "#4a4a4a", "line-strong": "#b5b5b5", muted: "#a8a8a8", accent: "#79b0ff", "accent-soft": "rgba(121,176,255,.35)", hover: "#1b1b1b", selected: "#102440", current: "#0c1420", bar: "#0d0d0d", foot: "#141414" },
  yellow: { bg: "#000000", fg: "#ffeb3b", panel: "#161616", line: "#5a5220", "line-strong": "#d9c94a", muted: "#bfb14a", accent: "#ffeb3b", "accent-soft": "rgba(255,235,59,.35)", hover: "#1b1b10", selected: "#2a2700", current: "#14130a", bar: "#0d0d0d", foot: "#141414" },
};
const SIZES = [15, 18, 21];

const wc = (t: string) => (t.trim().match(/\S+/g) ?? []).length;
const SKILL: Record<string, string> = { listening: "Listening", reading: "Reading", writing: "Writing", speaking: "Speaking" };

function clockText(s: number) {
  if (s <= 0) return "0 seconds left";
  if (s < 60) return `${s} seconds left`;
  const m = Math.ceil(s / 60);
  return `${m} minute${m === 1 ? "" : "s"} left`;
}

function load<T>(key: string, fallback: T): T {
  try { const v = localStorage.getItem(key); return v ? (JSON.parse(v) as T) : fallback; } catch { return fallback; }
}
function save(key: string, v: unknown) { try { localStorage.setItem(key, JSON.stringify(v)); } catch { /* ignore */ } }

export default function IeltsTestRunner() {
  const { slug } = useParams<{ slug: string }>();
  const router = useRouter();
  const { lang } = useI18n();
  const { me } = useMe();
  const mn = lang === "mn";
  const [test, setTest] = useState<Test | null>(null);
  const [answers, setAnswers] = useState<Record<string, string>>({});
  const [flags, setFlags] = useState<Record<string, boolean>>({});
  const [marks, setMarks] = useState<Record<string, Mark[]>>({});
  const [phase, setPhase] = useState<"intro" | "test">("intro");
  const [partI, setPartI] = useState(0);
  const [current, setCurrent] = useState(0);
  const [left, setLeft] = useState(0);
  const [notice, setNotice] = useState<string | null>(null);
  const [error, setError] = useState<ApiError | null>(null);
  const [busy, setBusy] = useState(false);
  const [confirm, setConfirm] = useState(false);
  const [hidden, setHidden] = useState(false);
  const [help, setHelp] = useState(false);
  const [menu, setMenu] = useState(false);
  const [settings, setSettings] = useState<Settings>({ size: 0, theme: "standard" });
  const [split, setSplit] = useState(50);
  const [volume, setVolume] = useState(0.8);
  const [playing, setPlaying] = useState<number | null>(null);
  const [audioDone, setAudioDone] = useState(false);
  const [rec, setRec] = useState<string | null>(null);
  const player = useRef<HTMLAudioElement | null>(null);
  const alive = useRef(true);
  const started = useRef(Date.now());
  const recog = useRef<Recognition | null>(null);
  const body = useRef<HTMLDivElement>(null);
  const jump = useRef<number | null>(null);
  const volRef = useRef(volume);

  useEffect(() => {
    alive.current = true;
    api.get<Test>(`/ielts-tests/${slug}`).then((t) => {
      setTest(t);
      // one clock for the whole section, as in the real test (Listening ~30, Reading 60, Writing 60 minutes)
      const sum = t.parts.reduce((a, p) => a + (p.minutes ?? 0), 0);
      setLeft((sum || t.minutes) * 60);
      setCurrent(t.parts[0]?.questions[0]?.n ?? 0);
    }).catch(setError);
    setAnswers(load(`ielts-test-${slug}`, {}));
    setFlags(load(`ielts-test-${slug}-flags`, {}));
    setMarks(load(`ielts-test-${slug}-marks`, {}));
    setSettings(load("cd-ielts-settings", { size: 0, theme: "standard" } as Settings));
    return () => { alive.current = false; window.speechSynthesis?.cancel(); player.current?.pause(); recog.current?.stop(); };
  }, [slug]);

  const set = useCallback((k: string, v: string) => setAnswers((a) => { const n = { ...a, [k]: v }; save(`ielts-test-${slug}`, n); return n; }), [slug]);
  const setPartMarks = (key: string, m: Mark[]) => setMarks((all) => { const n = { ...all, [key]: m }; save(`ielts-test-${slug}-marks`, n); return n; });
  const changeSettings = (s: Partial<Settings>) => setSettings((o) => { const n = { ...o, ...s }; save("cd-ielts-settings", n); return n; });

  const submit = useCallback(async () => {
    if (!test || busy) return;
    setBusy(true);
    window.speechSynthesis?.cancel(); player.current?.pause();
    try {
      const r = await api.post<{ id: string }>(`/ielts-tests/${slug}/submit`, { answers, seconds_used: Math.round((Date.now() - started.current) / 1000) });
      for (const k of ["", "-flags", "-marks"]) { try { localStorage.removeItem(`ielts-test-${slug}${k}`); } catch { /* ignore */ } }
      router.push(`/ielts-tests/result/${r.id}`);
    } catch (e) { setError(e as ApiError); setBusy(false); setConfirm(false); }
  }, [answers, busy, router, slug, test]);

  // The section clock. It keeps running while the screen is hidden, as it does in the test centre.
  useEffect(() => {
    if (phase !== "test" || busy) return;
    const id = setInterval(() => setLeft((l) => Math.max(0, l - 1)), 1000);
    return () => clearInterval(id);
  }, [phase, busy]);

  useEffect(() => {
    if (phase === "test" && test && left === 0 && !busy) {
      setNotice(mn ? "Хугацаа дууслаа. Хариултыг илгээж байна…" : "Time is up. Your answers are being submitted…");
      void submit();
    }
  }, [left, phase, test, busy, mn, submit]);

  useEffect(() => { volRef.current = volume; if (player.current) player.current.volume = volume; }, [volume]);

  // ---------- Listening: the recording plays once, straight through all parts, with no pause or replay ----------
  const playPart = useCallback(async (t: Test, i: number) => {
    if (!alive.current) return;
    const part = t.parts[i];
    const next = () => {
      if (!alive.current) return;
      const j = t.parts.findIndex((p, k) => k > i && p.has_audio);
      if (j >= 0) { setPartI(j); setCurrent(t.parts[j].questions[0]?.n ?? 0); body.current?.scrollTo(0, 0); void playPart(t, j); }
      else {
        setPlaying(null); setAudioDone(true);
        setLeft((l) => Math.min(l, 120));
        setNotice(mn ? "Бичлэг дууслаа. Хариултаа шалгах 2 минут байна." : "That is the end of the recording. You now have 2 minutes to check your answers.");
      }
    };
    setPlaying(i);
    if (part.has_file) {
      try {
        const res = await fetch(`/api/backend/ielts-tests/${slug}/audio/${part.index}/file`, { cache: "force-cache" });
        if (res.ok && alive.current) {
          const url = URL.createObjectURL(await res.blob());
          const a = new Audio(url);
          a.volume = volRef.current;
          player.current = a;
          a.onended = () => { URL.revokeObjectURL(url); next(); };
          a.onerror = () => next();
          await a.play().catch(() => next());
          return;
        }
      } catch { /* fall back to the browser voice */ }
    }
    try {
      const r = await api.get<{ lines: { speaker: string | null; text: string }[] }>(`/ielts-tests/${slug}/audio/${part.index}`);
      if (!alive.current) return;
      const speakers = [...new Set(r.lines.map((l) => l.speaker ?? ""))];
      if (!r.lines.length || !window.speechSynthesis) { next(); return; }
      r.lines.forEach((l, k) => {
        const u = new SpeechSynthesisUtterance(l.text);
        u.lang = "en-GB"; u.volume = volRef.current;
        u.pitch = 1 + (speakers.indexOf(l.speaker ?? "") % 2) * 0.25;
        if (k === r.lines.length - 1) u.onend = () => next();
        window.speechSynthesis.speak(u);
      });
    } catch { next(); }
  }, [mn, slug]);

  function begin() {
    if (!test) return;
    started.current = Date.now();
    setPhase("test");
    if (test.skill === "listening") {
      const i = test.parts.findIndex((p) => p.has_audio);
      if (i >= 0) void playPart(test, i);
    }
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
      if (t) setAnswers((a) => { const n = { ...a, [key]: ((a[key] ?? "") + " " + t).trim() }; save(`ielts-test-${slug}`, n); return n; });
    };
    r.onend = () => setRec(null);
    recog.current = r; setRec(key); r.start();
  }

  const objective = test?.skill === "listening" || test?.skill === "reading";
  const allQ = useMemo(() => (objective && test ? test.parts.flatMap((p) => p.questions.map((q) => q.n)) : []), [objective, test]);
  const groups = useMemo(() => test?.parts.map((p) => groupsOf(p.questions, p.instructions, p.instructions_mn)) ?? [], [test]);

  // after a jump from the navigation bar: bring the question into view and put the cursor in its answer box
  useEffect(() => {
    const n = jump.current;
    if (n === null) return;
    jump.current = null;
    requestAnimationFrame(() => {
      document.getElementById(`q-${n}`)?.scrollIntoView({ block: "center", behavior: "smooth" });
      (document.getElementById(`qi-${n}`) as HTMLElement | null)?.focus({ preventScroll: true });
    });
  }, [partI, current]);

  if (error) return <div className="mx-auto max-w-lg"><ErrorNote message={(mn && error.messageMn) || error.message} /></div>;
  if (!test) return <Spinner />;

  const part = test.parts[partI];
  const theme = THEMES[settings.theme];
  const vars = Object.fromEntries(Object.entries(theme).map(([k, v]) => [`--cd-${k}`, v])) as CSSProperties;
  const isAnswered = (n: number) => !!(answers[String(n)] ?? "").trim();
  const partAnswered = (p: Part) => objective ? p.questions.filter((q) => isAnswered(q.n)).length
    : test.skill === "writing" ? (wc(answers[String(p.index)] ?? "") > 0 ? 1 : 0) : (p.prompts ?? []).filter((_, qi) => (answers[`${p.index}-${qi}`] ?? "").trim()).length;
  const partTotal = (p: Part) => objective ? p.questions.length : test.skill === "writing" ? 1 : p.prompts?.length ?? 0;
  const answered = test.parts.reduce((a, p) => a + partAnswered(p), 0);
  const total = test.parts.reduce((a, p) => a + partTotal(p), 0);
  const canMic = typeof window !== "undefined" && !!((window as unknown as { SpeechRecognition?: unknown; webkitSpeechRecognition?: unknown }).SpeechRecognition || (window as unknown as { webkitSpeechRecognition?: unknown }).webkitSpeechRecognition);

  const goTo = (n: number) => {
    const i = test.parts.findIndex((p) => p.questions.some((q) => q.n === n));
    if (i < 0) return;
    jump.current = n;
    setPartI(i); setCurrent(n);
  };
  const goPart = (i: number) => { setPartI(i); setCurrent(test.parts[i].questions[0]?.n ?? 0); body.current?.scrollTo(0, 0); };
  const step = (d: 1 | -1) => {
    if (objective) {
      const k = allQ.indexOf(current) + d;
      if (k >= 0 && k < allQ.length) goTo(allQ[k]);
    } else if (partI + d >= 0 && partI + d < test.parts.length) goPart(partI + d);
  };
  const range = (p: Part) => p.questions.length ? [p.questions[0].n, p.questions[p.questions.length - 1].n] : null;
  const r = range(part);
  const banner = test.skill === "listening" ? `Listen and answer questions ${r?.[0]}–${r?.[1]}.`
    : test.skill === "reading" ? `Read the text and answer questions ${r?.[0]}–${r?.[1]}.`
    : test.skill === "writing" ? `You should spend about ${part.minutes ?? 20} minutes on this task. Write at least ${part.min_words ?? 150} words.`
    : (mn && part.hint_mn) || part.hint || part.title;
  const timeWarn = left <= 300;
  const flash = (left <= 600 && left > 590) || (left <= 300 && left > 290);
  const passageKey = `p${part.index}`;

  // ---------------------------------------------------------------- intro screen ----------------------------------------------------------
  const introLines: Record<string, ReactNode> = {
    listening: <>
      <p>You will be listening to an audio clip during this test. You will not be permitted to pause or rewind the audio while answering the questions.</p>
      <p>The recording plays once only. It moves through all the parts by itself; the screen moves to the next part when its recording begins.</p>
    </>,
    reading: <p>The test clock will show you when there are 10 minutes and 5 minutes remaining.</p>,
    writing: <p>Part 2 contributes twice as much as Part 1 to the Writing score. The test clock will show you when there are 10 minutes and 5 minutes remaining.</p>,
    speaking: <p>In the test centre the Speaking test is face to face with an examiner. Here you answer out loud (or type), and your answers are assessed from the text.</p>,
  };

  const shell: CSSProperties = { ...vars, fontSize: SIZES[settings.size] };

  return (
    <div className="fixed inset-0 z-[70] flex flex-col bg-[var(--cd-bg)] text-[var(--cd-fg)]" style={shell}>
      {/* ------------------------------------------------------------- header -------------------------------------------------------------- */}
      <header className="flex h-14 shrink-0 items-center justify-between gap-3 border-b border-[var(--cd-line)] bg-[var(--cd-bar)] px-4 text-[14px]">
        <div className="flex min-w-0 items-center gap-3">
          <span className="rounded-[3px] bg-[#00367f] px-2 py-0.5 text-[14px] font-black tracking-wide text-white">IELTS Path</span>
          <div className="min-w-0 leading-tight">
            <div className="truncate font-semibold">{me?.user.full_name || "Test taker"}</div>
            <div className="truncate text-[12px] text-[var(--cd-muted)]">{SKILL[test.skill]} · {(mn && test.title_mn) || test.title}</div>
          </div>
        </div>
        {phase === "test" && (
          <div className={`flex items-center gap-2 font-semibold ${timeWarn ? "text-[#d0021b]" : ""} ${flash ? "cd-flash" : ""}`} role="timer" aria-live="off">
            <svg viewBox="0 0 24 24" className="h-5 w-5" fill="none" stroke="currentColor" strokeWidth="2" aria-hidden><circle cx="12" cy="13" r="8" /><path d="M12 9v4l2.5 2.5M9 2h6" /></svg>
            <span className="text-[16px]">{clockText(left)}</span>
          </div>
        )}
        <div className="flex items-center gap-1">
          {test.skill === "listening" && (
            <label className="mr-2 hidden items-center gap-2 sm:flex" title="Volume">
              <svg viewBox="0 0 24 24" className="h-5 w-5" fill="currentColor" aria-hidden><path d="M4 9v6h4l5 4V5L8 9H4zm12.5 3a4.5 4.5 0 00-2.5-4v8a4.5 4.5 0 002.5-4z" /></svg>
              <input type="range" min={0} max={1} step={0.05} value={volume} onChange={(e) => setVolume(Number(e.target.value))} className="w-24 accent-[var(--cd-accent)]" aria-label="Volume" />
            </label>
          )}
          <HeadBtn onClick={() => setHelp(true)} label="Help">?</HeadBtn>
          {phase === "test" && <HeadBtn onClick={() => setHidden(true)} label="Hide"><svg viewBox="0 0 24 24" className="h-4 w-4" fill="none" stroke="currentColor" strokeWidth="2"><path d="M3 3l18 18M10.6 10.6a2 2 0 002.8 2.8M9.9 5.2A9.8 9.8 0 0112 5c5 0 9 5 9 7a9.6 9.6 0 01-2.5 3.6M6.1 6.1C4.2 7.4 3 9.3 3 12c0 2 4 7 9 7a9.5 9.5 0 004.2-1" /></svg></HeadBtn>}
          <div className="relative">
            <HeadBtn onClick={() => setMenu((m) => !m)} label="Settings">☰</HeadBtn>
            {menu && (
              <div className="absolute right-0 top-10 z-[80] w-64 rounded-[4px] border border-[var(--cd-line-strong)] bg-[var(--cd-bg)] p-3 text-[14px] shadow-xl">
                <p className="mb-1 font-semibold">Text size</p>
                <div className="mb-3 flex gap-1">
                  {(["Standard", "Large", "Extra large"] as const).map((l, i) => (
                    <button key={l} type="button" onClick={() => changeSettings({ size: i as 0 | 1 | 2 })}
                      className={`flex-1 rounded-[3px] border px-1 py-1 text-[12px] ${settings.size === i ? "border-[var(--cd-accent)] bg-[var(--cd-selected)] font-semibold" : "border-[var(--cd-line)]"}`}>{l}</button>
                  ))}
                </div>
                <p className="mb-1 font-semibold">Colours</p>
                <div className="mb-3 flex flex-col gap-1">
                  {([["standard", "Black on white"], ["inverse", "White on black"], ["yellow", "Yellow on black"]] as const).map(([k, l]) => (
                    <button key={k} type="button" onClick={() => changeSettings({ theme: k })}
                      className={`rounded-[3px] border px-2 py-1 text-left ${settings.theme === k ? "border-[var(--cd-accent)] font-semibold" : "border-[var(--cd-line)]"}`}
                      style={{ background: THEMES[k].bg, color: THEMES[k].fg }}>{l}</button>
                  ))}
                </div>
                <button type="button" className="w-full rounded-[3px] border border-[var(--cd-line)] px-2 py-1 text-left hover:bg-[var(--cd-hover)]"
                  onClick={() => router.push("/ielts-tests")}>{mn ? "Тестээс гарах (хариулт хадгалагдана)" : "Exit test (answers are kept)"}</button>
              </div>
            )}
          </div>
        </div>
      </header>

      {phase === "intro" ? (
        <main className="flex-1 overflow-y-auto bg-[var(--cd-panel)] p-6">
          <div className="mx-auto max-w-3xl space-y-4 rounded-[4px] border border-[var(--cd-line)] bg-[var(--cd-bg)] p-8">
            <h1 className="text-[1.6em] font-bold">IELTS {test.skill === "reading" || test.skill === "writing" ? "Academic " : ""}{SKILL[test.skill]}</h1>
            <p className="font-semibold">Time: {test.skill === "listening" ? "approximately " : ""}{Math.round(left / 60)} minutes</p>
            <h2 className="pt-2 font-bold">INSTRUCTIONS TO CANDIDATES</h2>
            <ul className="list-disc space-y-1 pl-6">
              <li>Answer {test.skill === "writing" ? "both parts" : "all the questions"}.</li>
              <li>You can change your answers at any time during the test.</li>
            </ul>
            <h2 className="pt-2 font-bold">INFORMATION FOR CANDIDATES</h2>
            <ul className="list-disc space-y-1 pl-6">
              {objective && <li>There are {allQ.length} questions in this test. Each question carries one mark.</li>}
              <li>There {test.parts.length === 1 ? "is 1 part" : `are ${test.parts.length} parts`} to the test.</li>
              <li>To highlight or add a note, select the words, then right-click.</li>
            </ul>
            <div className="space-y-2">{introLines[test.skill]}</div>
            {mn && <p className="rounded-[3px] bg-[var(--cd-panel)] p-3 text-[0.9em] text-[var(--cd-muted)]">Энэ нь компьютер дээрх жинхэнэ IELTS-ийн дэлгэцтэй адил. Үгийг сонгоод баруун товч дарж тодруулна, тэмдэглэл нэмнэ. Доод мөрөнд асуулт хооронд шилжинэ.{test.skill === "listening" ? " Бичлэг нэг л удаа, зогсоохгүйгээр тоглоно." : ""}</p>}
            <div className="flex justify-end pt-2">
              <button type="button" onClick={begin} className="rounded-[3px] bg-[var(--cd-accent)] px-6 py-2.5 font-semibold text-[var(--cd-bg)]">
                {test.skill === "listening" ? "▶ Play" : "Start test"}
              </button>
            </div>
          </div>
        </main>
      ) : (
        <>
          {/* --------------------------------------------------------- part banner ----------------------------------------------------------- */}
          <div className="shrink-0 px-4 pt-3">
            <div className="rounded-[3px] border border-[var(--cd-line)] bg-[var(--cd-panel)] px-4 py-2.5">
              <p className="font-bold">Part {partI + 1}</p>
              <p className="text-[0.93em]">{banner}</p>
            </div>
            {notice && <p className="mt-2 rounded-[3px] border border-[#e0b000] bg-[#fff8db] px-4 py-2 text-[0.93em] text-[#5c4500]" role="status">{notice}</p>}
          </div>

          {/* ------------------------------------------------------------ body ------------------------------------------------------------- */}
          {test.skill === "reading" || test.skill === "writing" ? (
            <SplitPanes split={split} setSplit={setSplit}
              left={test.skill === "reading" ? (
                <Passage text={part.passage ?? ""} marks={marks[passageKey] ?? []} onMarks={(m) => setPartMarks(passageKey, m)} />
              ) : (
                <div className="space-y-4">
                  <h2 className="font-bold">Writing Task {part.task ?? partI + 1}</h2>
                  <HighlightText text={part.prompt ?? ""} marks={marks[passageKey] ?? []} onChange={(m) => setPartMarks(passageKey, m)} className="whitespace-pre-wrap" />
                  {part.figure_svg && (
                    // eslint-disable-next-line @next/next/no-img-element
                    <img alt="The chart, plan or diagram for this task" className="mx-auto max-h-[30rem] w-full border border-[var(--cd-line)] bg-white p-2"
                      src={`data:image/svg+xml;utf8,${encodeURIComponent(part.figure_svg)}`} />
                  )}
                  {part.data && <pre className="overflow-x-auto whitespace-pre-wrap border border-[var(--cd-line)] p-3 text-[0.9em]">{part.data}</pre>}
                </div>
              )}
              right={test.skill === "reading" ? (
                <QuestionGroups groups={groups[partI]} mn={mn} answers={answers} set={set} focusQ={setCurrent} current={current} listening={false} />
              ) : (
                <div className="flex h-full min-h-[20rem] flex-col">
                  <textarea key={part.index} className="w-full flex-1 resize-none rounded-[3px] border border-[var(--cd-line-strong)] bg-[var(--cd-bg)] p-3 leading-relaxed text-[var(--cd-fg)] focus:border-[var(--cd-accent)] focus:outline-none"
                    value={answers[String(part.index)] ?? ""} onChange={(e) => set(String(part.index), e.target.value)}
                    spellCheck={false} autoCorrect="off" autoCapitalize="off" aria-label={`Writing Part ${partI + 1} answer`} />
                  <p className="mt-2 text-[0.9em]">Word count: <b>{wc(answers[String(part.index)] ?? "")}</b></p>
                </div>
              )} bodyRef={body} />
          ) : (
            <main ref={body} className="flex-1 overflow-y-auto px-4 py-4">
              <div className="mx-auto max-w-5xl">
                {test.skill === "listening" ? (
                  <div className="space-y-5">
                    {playing !== null && <p className="flex items-center gap-2 text-[0.85em] text-[var(--cd-muted)]"><span className="inline-block h-2 w-2 animate-pulse rounded-full bg-[#d0021b]" />Audio is playing (Part {playing + 1})</p>}
                    {audioDone && <p className="text-[0.85em] text-[var(--cd-muted)]">The recording has finished.</p>}
                    {part.figure_svg && (
                      // eslint-disable-next-line @next/next/no-img-element
                      <img alt="Map or diagram for the questions" className="mx-auto max-h-[28rem] border border-[var(--cd-line)] bg-white p-2"
                        src={`data:image/svg+xml;utf8,${encodeURIComponent(part.figure_svg)}`} />
                    )}
                    <QuestionGroups groups={groups[partI]} mn={mn} answers={answers} set={set} focusQ={setCurrent} current={current} listening />
                  </div>
                ) : (
                  <div className="space-y-6">
                    {part.prompts?.map((p, qi) => {
                      const key = `${part.index}-${qi}`;
                      const need = part.prompt_min_words?.[qi] ?? part.min_words;
                      const topic = part.prompt_topics?.[qi];
                      const cue = /You should say/i.test(p);
                      return (
                        <div key={key} className="space-y-2">
                          {topic && <p className="mt-2 text-[0.8em] font-bold uppercase tracking-wide text-[var(--cd-muted)]">Topic: {topic}</p>}
                          <p className={`whitespace-pre-wrap ${cue ? "rounded-[3px] border-2 border-[var(--cd-fg)] p-4" : "font-semibold"}`}><b className="mr-2">{qi + 1}</b>{p}</p>
                          <textarea className="min-h-[110px] w-full rounded-[3px] border border-[var(--cd-line-strong)] bg-[var(--cd-bg)] p-3 text-[var(--cd-fg)] focus:border-[var(--cd-accent)] focus:outline-none" value={answers[key] ?? ""} onChange={(e) => set(key, e.target.value)}
                            placeholder={mn ? "Чангаар хариулж, бичвэр энд гарна. Эсвэл гараар бичнэ." : "Answer out loud and the text appears here, or type it."} />
                          <div className="flex items-center gap-3 text-[0.85em] text-[var(--cd-muted)]">
                            {canMic && <button type="button" className={`rounded-[3px] border px-3 py-1.5 font-semibold ${rec === key ? "border-[#d0021b] bg-[#d0021b] text-white" : "border-[var(--cd-line-strong)]"}`} onClick={() => toggleMic(key)}>{rec === key ? (mn ? "■ Зогсоох" : "■ Stop") : (mn ? "🎙 Ярих" : "🎙 Speak")}</button>}
                            <span>{wc(answers[key] ?? "")} / {need}+ words</span>
                          </div>
                        </div>
                      );
                    })}
                  </div>
                )}
              </div>
            </main>
          )}

          {/* ----------------------------------------------------- navigation bar ---------------------------------------------------------- */}
          <footer className="flex shrink-0 items-stretch gap-2 border-t border-[var(--cd-line-strong)] bg-[var(--cd-foot)] px-3 py-2 text-[13px]">
            {objective && (
              <label className="flex shrink-0 cursor-pointer items-center gap-1.5 self-center pr-2" title="Mark this question to come back to it">
                <input type="checkbox" checked={!!flags[current]} className="h-4 w-4 accent-[var(--cd-accent)]"
                  onChange={(e) => setFlags((f) => { const n = { ...f, [current]: e.target.checked }; save(`ielts-test-${slug}-flags`, n); return n; })} />
                Review
              </label>
            )}
            <nav className="flex min-w-0 flex-1 flex-wrap items-center gap-x-4 gap-y-1 overflow-x-auto" aria-label="Questions">
              {test.parts.map((p, i) => i === partI && objective ? (
                <div key={i} className="flex flex-wrap items-center gap-1">
                  <span className="mr-1 font-bold">Part {i + 1}</span>
                  {p.questions.map((q) => {
                    const on = q.n === current, done = isAnswered(q.n), fl = !!flags[q.n];
                    return (
                      <button key={q.n} type="button" onClick={() => goTo(q.n)} aria-current={on ? "true" : undefined}
                        aria-label={`Question ${q.n}${done ? ", answered" : ""}${fl ? ", marked for review" : ""}`}
                        className={`h-7 min-w-7 border px-1 text-[12px] font-semibold ${fl ? "rounded-full" : "rounded-[2px]"} ${on ? "border-[var(--cd-accent)] bg-[var(--cd-accent)] text-[var(--cd-bg)] ring-2 ring-[var(--cd-accent-soft)]" : done ? "border-[var(--cd-fg)] bg-[var(--cd-fg)] text-[var(--cd-bg)]" : "border-[var(--cd-line-strong)] bg-[var(--cd-bg)]"}`}>
                        {q.n}
                      </button>
                    );
                  })}
                </div>
              ) : (
                <button key={i} type="button" onClick={() => goPart(i)} aria-current={i === partI ? "true" : undefined}
                  className={`flex items-center gap-2 rounded-[3px] px-2 py-1 ${i === partI ? "bg-[var(--cd-bg)] ring-1 ring-[var(--cd-accent)]" : "hover:bg-[var(--cd-hover)]"}`}>
                  <span className="font-bold">Part {i + 1}</span>
                  <span className="text-[var(--cd-muted)]">{partAnswered(p)} of {partTotal(p)}</span>
                </button>
              ))}
            </nav>
            <div className="flex shrink-0 items-center gap-1.5">
              <NavArrow dir={-1} onClick={() => step(-1)} />
              <NavArrow dir={1} onClick={() => step(1)} />
              <button type="button" onClick={() => setConfirm(true)} disabled={busy} title="Submit"
                className="ml-1 flex h-9 items-center gap-1.5 rounded-[3px] bg-[var(--cd-fg)] px-3 font-semibold text-[var(--cd-bg)] disabled:opacity-50">
                <svg viewBox="0 0 24 24" className="h-4 w-4" fill="none" stroke="currentColor" strokeWidth="3" aria-hidden><path d="M5 12.5l4.5 4.5L19 7" /></svg>
                <span className="hidden sm:inline">Submit</span>
              </button>
            </div>
          </footer>
        </>
      )}

      {/* ---------------------------------------------------------- overlays ------------------------------------------------------------- */}
      {hidden && (
        <div className="fixed inset-0 z-[95] flex flex-col items-center justify-center gap-4 bg-[var(--cd-panel)] text-center text-[var(--cd-fg)]" style={vars}>
          <p className="text-[20px] font-bold">Your screen is hidden</p>
          <p className="max-w-md text-[15px] text-[var(--cd-muted)]">Your answers have been saved. The test clock is still running: {clockText(left)}.</p>
          <button type="button" onClick={() => setHidden(false)} className="rounded-[3px] bg-[var(--cd-accent)] px-6 py-2.5 font-semibold text-[var(--cd-bg)]">Resume test</button>
        </div>
      )}
      {help && (
        <Dialog onClose={() => setHelp(false)} title="Help">
          <ul className="list-disc space-y-1.5 pl-5">
            <li>Click a question number at the bottom of the screen to go to it, or use the arrows to move to the previous or next question.</li>
            <li>Numbers in dark boxes are answered. Tick <b>Review</b> to mark a question you want to check again; its number turns round.</li>
            <li>To highlight text, select it and right-click, then choose <b>Highlight</b>. Choose <b>Notes</b> to add a note. Right-click a highlight to clear it.</li>
            {test.skill === "reading" && <li>Drag the bar between the text and the questions to make either side wider.</li>}
            {test.skill === "listening" && <li>The recording plays once. You can look at and answer questions in any part while it plays.</li>}
            <li>For matching questions with a box of options, drag an option onto the numbered space (or click the option, then the space).</li>
            <li>Use the menu (☰) to change the text size or colours. <b>Hide</b> covers the screen; the clock keeps running.</li>
          </ul>
        </Dialog>
      )}
      {confirm && (
        <Dialog onClose={() => setConfirm(false)} title="Submit and end the test?">
          <p>{answered} of {total} {objective ? "questions answered" : "responses written"}.{total - answered > 0 ? ` ${total - answered} still unanswered.` : ""}</p>
          {mn && <p className="mt-1 text-[0.9em] text-[var(--cd-muted)]">Илгээсний дараа хариултаа өөрчлөх боломжгүй.</p>}
          <div className="mt-4 flex justify-end gap-2">
            <button type="button" className="rounded-[3px] border border-[var(--cd-line-strong)] px-4 py-2" onClick={() => setConfirm(false)}>Continue test</button>
            <button type="button" className="rounded-[3px] bg-[var(--cd-accent)] px-4 py-2 font-semibold text-[var(--cd-bg)]" onClick={submit} disabled={busy}>{busy ? "…" : "Submit"}</button>
          </div>
        </Dialog>
      )}
    </div>
  );
}

function HeadBtn({ onClick, label, children }: { onClick: () => void; label: string; children: ReactNode }) {
  return (
    <button type="button" onClick={onClick} title={label} aria-label={label}
      className="flex h-9 items-center gap-1.5 rounded-[3px] px-2.5 font-semibold hover:bg-[var(--cd-hover)]">
      <span aria-hidden className="text-[16px] leading-none">{children}</span><span className="hidden text-[13px] md:inline">{label}</span>
    </button>
  );
}

function NavArrow({ dir, onClick }: { dir: 1 | -1; onClick: () => void }) {
  return (
    <button type="button" onClick={onClick} aria-label={dir > 0 ? "Next" : "Previous"}
      className="flex h-9 w-9 items-center justify-center rounded-[3px] bg-[#3a3f45] text-white hover:bg-[#23272b]">
      <svg viewBox="0 0 24 24" className="h-5 w-5" fill="currentColor" aria-hidden>{dir > 0 ? <path d="M8 5l9 7-9 7z" /> : <path d="M16 5l-9 7 9 7z" />}</svg>
    </button>
  );
}

function Dialog({ title, onClose, children }: { title: string; onClose: () => void; children: ReactNode }) {
  return (
    <div className="fixed inset-0 z-[96] flex items-center justify-center bg-black/50 p-4" role="dialog" aria-modal="true" aria-label={title} onClick={onClose}>
      <div className="w-full max-w-lg rounded-[4px] border border-[var(--cd-line-strong)] bg-[var(--cd-bg)] p-5 text-[15px] text-[var(--cd-fg)] shadow-2xl" onClick={(e) => e.stopPropagation()}>
        <div className="mb-3 flex items-center justify-between">
          <h2 className="text-[17px] font-bold">{title}</h2>
          <button type="button" onClick={onClose} aria-label="Close" className="h-7 w-7 rounded-[3px] hover:bg-[var(--cd-hover)]">✕</button>
        </div>
        {children}
      </div>
    </div>
  );
}

/** Reading passage: the title on its own line, then the text, which can be highlighted and annotated. */
function Passage({ text, marks, onMarks }: { text: string; marks: Mark[]; onMarks: (m: Mark[]) => void }) {
  const nl = text.indexOf("\n");
  const first = nl > 0 ? text.slice(0, nl).trim() : "";
  const hasTitle = first.length > 0 && first.length < 90 && !/[.?!]$/.test(first);
  const bodyText = hasTitle ? text.slice(nl).replace(/^\s+/, "") : text;
  return (
    <article>
      {hasTitle && <h2 className="mb-3 text-[1.25em] font-bold">{first}</h2>}
      <HighlightText text={bodyText} marks={marks} onChange={onMarks} className="whitespace-pre-wrap leading-[1.65]" />
    </article>
  );
}

/** Two panes side by side, each scrolling on its own, with a bar between them that can be dragged. */
function SplitPanes({ left, right, split, setSplit, bodyRef }: { left: ReactNode; right: ReactNode; split: number; setSplit: (n: number) => void; bodyRef: React.RefObject<HTMLDivElement | null> }) {
  const box = useRef<HTMLDivElement>(null);
  const drag = (e: React.PointerEvent) => {
    e.preventDefault();
    const el = box.current;
    if (!el) return;
    const move = (ev: PointerEvent) => {
      const r = el.getBoundingClientRect();
      setSplit(Math.min(80, Math.max(20, ((ev.clientX - r.left) / r.width) * 100)));
    };
    const up = () => { window.removeEventListener("pointermove", move); window.removeEventListener("pointerup", up); };
    window.addEventListener("pointermove", move);
    window.addEventListener("pointerup", up);
  };
  return (
    <div ref={box} className="flex min-h-0 flex-1 flex-col px-4 py-3 md:flex-row">
      <section className="min-h-0 overflow-y-auto border border-[var(--cd-line)] p-5 max-md:max-h-[45%]" style={{ flexBasis: `${split}%` }}>{left}</section>
      <div role="separator" aria-orientation="vertical" aria-valuenow={Math.round(split)} tabIndex={0} onPointerDown={drag}
        onKeyDown={(e) => { if (e.key === "ArrowLeft") setSplit(Math.max(20, split - 5)); if (e.key === "ArrowRight") setSplit(Math.min(80, split + 5)); }}
        className="group hidden w-3 shrink-0 cursor-col-resize items-center justify-center md:flex" title="Drag to resize">
        <span className="flex h-10 w-2 flex-col items-center justify-center gap-0.5 rounded-[2px] bg-[var(--cd-line)] group-hover:bg-[var(--cd-line-strong)]">
          <span className="h-0.5 w-1 bg-[var(--cd-muted)]" /><span className="h-0.5 w-1 bg-[var(--cd-muted)]" /><span className="h-0.5 w-1 bg-[var(--cd-muted)]" />
        </span>
      </div>
      <section ref={bodyRef} className="min-h-0 flex-1 overflow-y-auto border border-[var(--cd-line)] p-5" style={{ flexBasis: `${100 - split}%` }}>{right}</section>
    </div>
  );
}
