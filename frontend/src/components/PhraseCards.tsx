"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import { PhraseScene } from "./PhraseScene";

export type Phrase = { en: string; mn: string; voice: string; audio: string; has_audio: boolean; pic?: number };

/** One sentence at a time. Tap the middle to hear it again, the right side for the next card, the left side for the
 * previous one (arrow keys and swiping work too). A question and its answer are read by two different voices. */
export function PhraseCards({ scene, phrases, pictures, mn = true }: { scene: string; phrases: Phrase[]; pictures?: number; mn?: boolean }) {
  const [i, setI] = useState(0);
  const [started, setStarted] = useState(false);
  const audio = useRef<HTMLAudioElement | null>(null);
  const cache = useRef<Map<string, string>>(new Map());
  const touch = useRef<number | null>(null);
  const p = phrases[i];

  const stop = () => {
    audio.current?.pause();
    if (typeof window !== "undefined") window.speechSynthesis?.cancel();
  };
  const speak = useCallback(async (ph: Phrase) => {
    stop();
    try {
      if (ph.has_audio) {
        let url = cache.current.get(ph.audio);
        if (!url) {
          const r = await fetch(`/api/backend/phrases/audio/${ph.audio}`, { credentials: "include" });
          if (!r.ok) throw new Error("audio");
          url = URL.createObjectURL(await r.blob());
          cache.current.set(ph.audio, url);
        }
        const a = new Audio(url);
        audio.current = a;
        await a.play();
        return;
      }
    } catch { /* fall back to the browser voice below */ }
    const synth = window.speechSynthesis;
    if (!synth) return;
    const u = new SpeechSynthesisUtterance(ph.en);
    u.lang = "en-GB";
    u.rate = 0.9;
    u.pitch = ph.voice === "b" ? 0.8 : 1.15;
    synth.speak(u);
  }, []);

  useEffect(() => { if (started && p) void speak(p); }, [i, started, p, speak]);
  useEffect(() => () => { stop(); cache.current.forEach((u) => URL.revokeObjectURL(u)); }, []);
  // Warm the next card so the voice starts at once.
  useEffect(() => {
    const n = phrases[i + 1];
    if (n?.has_audio && !cache.current.has(n.audio)) {
      fetch(`/api/backend/phrases/audio/${n.audio}`, { credentials: "include" }).then((r) => r.ok ? r.blob() : null)
        .then((b) => { if (b) cache.current.set(n.audio, URL.createObjectURL(b)); }).catch(() => {});
    }
  }, [i, phrases]);

  const go = useCallback((d: number) => { setStarted(true); setI((x) => Math.min(phrases.length - 1, Math.max(0, x + d))); }, [phrases.length]);
  useEffect(() => {
    const k = (e: KeyboardEvent) => { if (e.key === "ArrowRight") go(1); else if (e.key === "ArrowLeft") go(-1); else if (e.key === " ") { e.preventDefault(); setStarted(true); void speak(phrases[i]); } };
    window.addEventListener("keydown", k);
    return () => window.removeEventListener("keydown", k);
  }, [go, i, phrases, speak]);

  const onTap = (e: React.MouseEvent<HTMLDivElement>) => {
    const r = e.currentTarget.getBoundingClientRect();
    const x = (e.clientX - r.left) / r.width;
    if (x > 0.7) go(1);
    else if (x < 0.3) go(-1);
    else { setStarted(true); void speak(p); }
  };
  if (!p) return null;
  const isQuestion = p.en.trim().endsWith("?");
  return (
    <div className="mx-auto flex w-full max-w-xl select-none flex-col" style={{ height: "max(26rem, calc(100dvh - 13rem))" }}>
      <div className="relative min-h-0 w-full flex-1 overflow-hidden rounded-3xl border border-amber-900/10 bg-[#fbe9c6] shadow-lg"
        onClick={onTap} onTouchStart={(e) => { touch.current = e.touches[0].clientX; }}
        onTouchEnd={(e) => { if (touch.current == null) return; const dx = e.changedTouches[0].clientX - touch.current; touch.current = null; if (Math.abs(dx) > 50) { go(dx < 0 ? 1 : -1); e.preventDefault(); } }}
        role="button" tabIndex={0} aria-label="Sentence card">
        <PhraseScene scene={scene} progress={phrases.length > 1 ? i / phrases.length : 0} pic={p.pic} pictures={pictures} className="absolute inset-0 h-[62%] w-full" />
        {/* the picture dissolves into the text area: a blur that grows towards the bottom plus a paper-coloured fade */}
        <div className="pointer-events-none absolute inset-x-0 top-[28%] h-[36%] backdrop-blur-md [mask-image:linear-gradient(to_bottom,transparent,black_70%)]" />
        <div className="pointer-events-none absolute inset-x-0 top-[34%] h-[34%] bg-gradient-to-b from-transparent to-[#fbe9c6]" />
        <div className="absolute inset-x-0 bottom-0 top-[56%] flex flex-col items-center justify-start gap-3 bg-[#fbe9c6] px-6 pt-4 text-center">
          <span className={`rounded-full px-3 py-0.5 text-xs font-semibold ${p.voice === "b" ? "bg-sky-100 text-sky-800" : "bg-rose-100 text-rose-800"}`}>
            {isQuestion ? "?" : "•"} {p.voice === "b" ? "B" : "A"}
          </span>
          <p className="text-2xl font-semibold leading-snug text-slate-900 sm:text-3xl">{p.en}</p>
          {mn && <p className="text-base leading-snug text-slate-600 sm:text-lg">{p.mn}</p>}
        </div>
        {!started && <div className="absolute inset-0 flex items-center justify-center bg-black/35 text-lg font-semibold text-white">▶ Дарж эхлүүлэх</div>}
        <span className="absolute left-3 top-3 rounded-full bg-white/80 px-2 py-0.5 text-xs font-medium text-slate-700">{i + 1} / {phrases.length}</span>
        {i > 0 && <span className="absolute left-2 top-1/2 text-2xl text-slate-400/70">‹</span>}
        {i < phrases.length - 1 && <span className="absolute right-2 top-1/2 text-2xl text-slate-400/70">›</span>}
      </div>
      <div className="mt-3 flex shrink-0 items-center justify-between gap-3">
        <button className="btn-secondary" disabled={i === 0} onClick={() => go(-1)}>← Өмнөх</button>
        <button className="btn-primary" onClick={() => { setStarted(true); void speak(p); }}>🔊 Дахин сонсох</button>
        <button className="btn-secondary" disabled={i === phrases.length - 1} onClick={() => go(1)}>Дараах →</button>
      </div>
    </div>
  );
}
