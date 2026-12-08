"use client";

import { useEffect, useRef, useState } from "react";
import { useI18n } from "@/lib/i18n";
import { Icon } from "../icons";

type SR = {
  lang: string; continuous: boolean; interimResults: boolean; start: () => void; stop: () => void;
  onresult: ((e: { results: ArrayLike<ArrayLike<{ transcript: string }> & { isFinal: boolean }> }) => void) | null;
  onend: (() => void) | null;
};

/** Speaking answer: browser speech recognition fills the transcript; students can also type. */
export function SpeakingInput({ value, onChange, onDuration, disabled }: {
  value: string; onChange: (v: string) => void; onDuration: (s: number) => void; disabled?: boolean;
}) {
  const { t } = useI18n();
  const [recording, setRecording] = useState(false);
  const [supported, setSupported] = useState(false);
  const rec = useRef<SR | null>(null);
  const started = useRef(0);
  const base = useRef("");

  useEffect(() => {
    const w = window as unknown as { SpeechRecognition?: new () => SR; webkitSpeechRecognition?: new () => SR };
    setSupported(Boolean(w.SpeechRecognition || w.webkitSpeechRecognition));
  }, []);

  function start() {
    const w = window as unknown as { SpeechRecognition?: new () => SR; webkitSpeechRecognition?: new () => SR };
    const Ctor = w.SpeechRecognition ?? w.webkitSpeechRecognition;
    if (!Ctor) return;
    const r = new Ctor();
    r.lang = "en-US";
    r.continuous = true;
    r.interimResults = true;
    base.current = value ? `${value} ` : "";
    r.onresult = (e) => {
      let text = "";
      for (let i = 0; i < e.results.length; i++) text += e.results[i][0].transcript;
      onChange(base.current + text);
    };
    r.onend = () => {
      setRecording(false);
      onDuration(Math.round((Date.now() - started.current) / 1000));
    };
    rec.current = r;
    started.current = Date.now();
    r.start();
    setRecording(true);
  }

  return (
    <div className="space-y-2">
      {supported && (
        <button type="button" disabled={disabled} onClick={() => (recording ? rec.current?.stop() : start())}
          className={`btn rounded-full px-5 ${recording ? "bg-rose-600 text-white" : "bg-rose-50 text-rose-700 hover:bg-rose-100"}`}>
          <Icon name="speaking" className="h-4 w-4" /> {recording ? t("lesson.stop") : t("lesson.record")}
          {recording && <span className="h-2 w-2 animate-pulse rounded-full bg-white" />}
        </button>
      )}
      <textarea className="input min-h-28" value={value} disabled={disabled} placeholder={t("lesson.transcriptPlaceholder")}
        onChange={(e) => onChange(e.target.value)} />
    </div>
  );
}
