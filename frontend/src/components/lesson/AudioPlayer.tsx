"use client";

import { useEffect, useRef, useState } from "react";
import { api } from "@/lib/api";
import { useI18n } from "@/lib/i18n";
import { LEAD_IN_SECONDS, playLeadIn } from "@/lib/leadIn";
import { Icon } from "../icons";

type Line = { speaker: string | null; text: string };

/**
 * Plays the studio recording when one exists. Until recordings are uploaded, it falls back to the
 * browser's speech synthesis, with a different voice per speaker. Play count is limited (IELTS-style).
 * With `leadIn` (IELTS lessons), every play starts with a few seconds of silence.
 */
export function AudioPlayer({ exerciseId, audioUrl, hasScript, hasFile, speedChoice, maxPlays, leadIn, onPlay }: {
  exerciseId: string; audioUrl: string | null; hasScript: boolean; hasFile?: boolean; speedChoice?: boolean; maxPlays: number | null; leadIn?: boolean; onPlay?: (n: number) => void;
}) {
  const { t } = useI18n();
  const [plays, setPlays] = useState(0);
  const [playing, setPlaying] = useState(false);
  const [leading, setLeading] = useState(false);
  const alive = useRef(true);
  const lines = useRef<Line[] | null>(null);
  const audio = useRef<HTMLAudioElement | null>(null);
  const [speed, setSpeed] = useState(1);
  const blobUrl = useRef<string | null>(null);
  const clip = useRef<HTMLAudioElement | null>(null);
  const left = maxPlays ? maxPlays - plays : null;

  useEffect(() => {
    alive.current = true;
    return () => {
      alive.current = false;
      if (typeof window !== "undefined") window.speechSynthesis?.cancel();
      audio.current?.pause();  // leaving the page must stop the recording
      clip.current?.pause();
      if (blobUrl.current) URL.revokeObjectURL(blobUrl.current);
    };
  }, []);

  /** The lesson's recording as a local URL, downloaded once. */
  async function loadFile() {
    if (!blobUrl.current) {
      const r = await fetch(`/api/backend/exercises/${exerciseId}/audio-file`, { credentials: "include" });
      if (!r.ok) throw new Error("audio");
      blobUrl.current = URL.createObjectURL(await r.blob());
    }
    return blobUrl.current;
  }

  async function play() {
    if (playing || (left !== null && left <= 0)) return;
    const n = plays + 1;
    setPlays(n);
    onPlay?.(n);
    if (leadIn) {
      const a = new Audio();
      clip.current = a;
      setPlaying(true);
      setLeading(true);
      const silent = playLeadIn(a);
      const file = audioUrl ? Promise.resolve(audioUrl) : hasFile ? loadFile().catch(() => null) : null;  // downloads during the silence
      await silent;
      const src = await file;
      if (!alive.current) return;
      setLeading(false);
      if (src) {
        try {
          a.onended = a.onerror = () => setPlaying(false);
          a.src = src;
          a.playbackRate = speed;  // after src: a new source resets the speed
          await a.play();
          return;
        } catch {
          a.onended = a.onerror = null;
          if (!alive.current) return;
          /* fall back to the browser voice below */
        }
      }
    } else if (audioUrl) {
      if (audio.current) audio.current.playbackRate = speed;
      audio.current?.play();
      return;
    } else if (hasFile) {
      try {
        const a = new Audio(await loadFile());
        clip.current = a;
        a.playbackRate = speed;
        a.onended = () => setPlaying(false);
        a.onerror = () => setPlaying(false);
        setPlaying(true);
        await a.play();
        return;
      } catch { setPlaying(false); /* fall back to the browser voice below */ }
    }
    if (!lines.current) {
      try {
        const r = await api.get<{ lines: Line[] }>(`/exercises/${exerciseId}/audio-script`);
        lines.current = r.lines;
      } catch (e) { setPlaying(false); throw e; }
    }
    if (!alive.current) return;
    const synth = window.speechSynthesis;
    const voices = synth.getVoices().filter((v) => v.lang.startsWith("en"));
    const speakers = Array.from(new Set(lines.current.map((l) => l.speaker ?? "")));
    setPlaying(true);
    synth.cancel();
    lines.current.forEach((l, i) => {
      const u = new SpeechSynthesisUtterance(l.text);
      u.lang = "en-GB";
      u.rate = 0.95 * speed;
      const idx = speakers.indexOf(l.speaker ?? "");
      if (voices.length) u.voice = voices[(idx * 3) % voices.length];
      u.pitch = idx % 2 ? 0.9 : 1.1;
      if (i === lines.current!.length - 1) u.onend = () => setPlaying(false);
      synth.speak(u);
    });
  }

  if (!audioUrl && !hasScript) return null;
  return (
    <div className="flex flex-wrap items-center gap-3 rounded-2xl bg-sage-50 p-4">
      {audioUrl && <audio ref={audio} src={audioUrl} onPlay={() => setPlaying(true)} onEnded={() => setPlaying(false)} preload="auto" />}
      <button type="button" onClick={play} disabled={playing || (left !== null && left <= 0)}
        className="btn-accent rounded-full px-5">
        <Icon name="play" className="h-4 w-4" /> {playing ? "…" : t("lesson.listen")}
      </button>
      {leading && <span className="text-sm text-slate-600" role="status">{t("lesson.leadIn", { n: LEAD_IN_SECONDS })}</span>}
      {speedChoice && (
        <div className="flex items-center gap-1" role="group" aria-label="Speed">
          {[0.5, 0.75, 1].map((v) => (
            <button key={v} type="button" disabled={playing} onClick={() => setSpeed(v)}
              className={`rounded-full border px-3 py-1 text-sm ${speed === v ? "border-navy-800 bg-navy-800 text-white" : "border-slate-300 bg-white text-slate-700"}`}>{v}x</button>
          ))}
        </div>
      )}
      {left !== null && <span className="text-sm text-sage-700">{t("lesson.playsLeft", { n: Math.max(0, left) })}</span>}
      {!audioUrl && !hasFile && <span className="w-full text-xs text-slate-500">{t("lesson.ttsNote")}</span>}
    </div>
  );
}
