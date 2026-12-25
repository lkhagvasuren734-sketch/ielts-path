"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import { useI18n } from "@/lib/i18n";
import { PhraseScene } from "./PhraseScene";

export type Phrase = { en: string; mn: string; voice: string; audio: string; has_audio: boolean; pic?: number };

/** One sentence at a time. Tap the middle to hear it again, the right side for the next card, the left side for the
 * previous one (arrow keys and swiping work too). A question and its answer are read by two different voices. */
export function PhraseCards({ scene, phrases, pictures, mn = true, slug }: { slug?: string; scene: string; phrases: Phrase[]; pictures?: number; mn?: boolean }) {
  const { pick } = useI18n();
  const [i, setI] = useState(0);
  const [started, setStarted] = useState(false);
  const audio = useRef<HTMLAudioElement | null>(null);
  const cache = useRef<Map<string, string>>(new Map());
  const touch = useRef<number | null>(null);
  const turn = useRef(0);  // the newest request wins: an older one that is still loading must not start playing too
  const p = phrases[i];

  const stop = () => {
    audio.current?.pause();
    if (typeof window !== "undefined") window.speechSynthesis?.cancel();
  };
  const speak = useCallback(async (ph: Phrase, index: number) => {
    stop();
    const mine = ++turn.current;
    if (slug) {  // recorded human/studio voice files, when added: /practical/audio/<topic>-<NN>.mp3
      try {
        const a = new Audio(`/practical/audio/${slug}-${String(index + 1).padStart(2, "0")}.mp3`);
        audio.current = a;
        await a.play();
        if (mine !== turn.current) a.pause();
        return;
      } catch { /* no recording for this sentence: use the generated voice */ }
    }
    try {
      if (ph.has_audio) {
        let url = cache.current.get(ph.audio);
        if (!url) {
          const r = await fetch(`/api/backend/phrases/audio/${ph.audio}`, { credentials: "include" });
          if (!r.ok) throw new Error("audio");
          url = URL.createObjectURL(await r.blob());
          cache.current.set(ph.audio, url);
        }
        if (mine !== turn.current) return;
        const a = new Audio(url);
        audio.current = a;
        await a.play();
        if (mine !== turn.current) a.pause();
        return;
      }
    } catch { /* fall back to the browser voice below */ }
    const synth = window.speechSynthesis;
    if (!synth || mine !== turn.current) return;
    const u = new SpeechSynthesisUtterance(ph.en);
    u.lang = "en-GB";
    u.rate = 0.9;
    u.pitch = ph.voice === "b" ? 0.8 : 1.15;
    synth.speak(u);
  }, [slug]);

  useEffect(() => { if (started && p) void speak(p, i); }, [i, started, p, speak]);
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
    const k = (e: KeyboardEvent) => { if (e.key === "ArrowRight") go(1); else if (e.key === "ArrowLeft") go(-1); else if (e.key === " ") { e.preventDefault(); if (started) void speak(phrases[i], i); else setStarted(true); } };
    window.addEventListener("keydown", k);
    return () => window.removeEventListener("keydown", k);
  }, [go, i, phrases, speak, started]);

  const onTap = (e: React.MouseEvent<HTMLDivElement>) => {
    const r = e.currentTarget.getBoundingClientRect();
    const x = (e.clientX - r.left) / r.width;
    if (x > 0.7) go(1);
    else if (x < 0.3) go(-1);
    else if (started) void speak(p, i);
    else setStarted(true);
  };
  if (!p) return null;
  const isQuestion = p.en.trim().endsWith("?");
  return (
    // The picture keeps its 4:3 shape; the card is only as wide as the screen height allows, so picture, text and buttons fit one screen.
    <div className="mx-auto select-none" style={{ width: "min(100%, max(20rem, calc((100dvh - 25rem) * 1.3333)))" }}>
      <div className="overflow-hidden rounded-3xl border border-amber-900/10 bg-[#fbe9c6] shadow-lg"
        onClick={onTap} onTouchStart={(e) => { touch.current = e.touches[0].clientX; }}
        onTouchEnd={(e) => { if (touch.current == null) return; const dx = e.changedTouches[0].clientX - touch.current; touch.current = null; if (Math.abs(dx) > 50) { go(dx < 0 ? 1 : -1); e.preventDefault(); } }}
        role="button" tabIndex={0} aria-label="Sentence card">
        <div className="relative aspect-[4/3] w-full">
          <PhraseScene scene={scene} progress={phrases.length > 1 ? i / phrases.length : 0} pic={p.pic} pictures={pictures} className="absolute inset-0 h-full w-full" />
          {!started && <div className="absolute inset-0 flex items-center justify-center"><span className="rounded-full bg-black/55 px-5 py-2 text-base font-semibold text-white">▶ {pick("Tap to start", "Дарж эхлүүлэх")}</span></div>}
          <span className="absolute left-3 top-3 rounded-full bg-white/85 px-2 py-0.5 text-xs font-medium text-slate-700">{i + 1} / {phrases.length}</span>
          {i > 0 && <span className="absolute left-2 top-1/2 -translate-y-1/2 rounded-full bg-white/60 px-2 text-2xl leading-8 text-slate-600">‹</span>}
          {i < phrases.length - 1 && <span className="absolute right-2 top-1/2 -translate-y-1/2 rounded-full bg-white/60 px-2 text-2xl leading-8 text-slate-600">›</span>}
        </div>
        <div className="flex min-h-[9.5rem] flex-col items-center justify-center gap-2 border-t border-amber-900/10 bg-[#fdf3dc] px-4 py-3 text-center sm:px-5">
          <span className={`rounded-full px-3 py-0.5 text-xs font-semibold ${p.voice === "b" ? "bg-sky-100 text-sky-800" : "bg-rose-100 text-rose-800"}`}>
            {isQuestion ? "?" : "•"} {p.voice === "b" ? "B" : "A"}
          </span>
          <p className="text-lg font-semibold leading-snug text-slate-900 sm:text-2xl">{p.en}</p>
          {mn && <p className="text-sm leading-snug text-slate-600 sm:text-base">{p.mn}</p>}
        </div>
      </div>
      <div className="mt-3 flex items-center justify-between gap-3">
        <button className="btn-outline px-3 sm:px-4" disabled={i === 0} onClick={() => go(-1)}>← {pick("Back", "Өмнөх")}</button>
        <button className="btn-primary" onClick={() => { if (started) void speak(p, i); else setStarted(true); }}>🔊 {started ? pick("Hear again", "Дахин сонсох") : pick("Listen", "Сонсох")}</button>
        <button className="btn-outline px-3 sm:px-4" disabled={i === phrases.length - 1} onClick={() => go(1)}>{pick("Next", "Дараах")} →</button>
      </div>
    </div>
  );
}
