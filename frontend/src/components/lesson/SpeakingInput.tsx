"use client";

import { useEffect, useRef, useState } from "react";
import { api } from "@/lib/api";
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
  // When the server can transcribe (OpenAI), record the audio and send it; otherwise use the browser's speech recognition.
  const [server, setServer] = useState(false);
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState("");
  const mr = useRef<MediaRecorder | null>(null);
  const chunks = useRef<Blob[]>([]);
  const valueRef = useRef(value);
  valueRef.current = value;

  useEffect(() => {
    if (typeof MediaRecorder === "undefined" || !navigator.mediaDevices?.getUserMedia) return;
    api.get<{ server: boolean }>("/speech/config").then((c) => setServer(c.server)).catch(() => {});
  }, []);

  async function startServer() {
    setErr("");
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      const r = new MediaRecorder(stream);
      chunks.current = [];
      r.ondataavailable = (e) => { if (e.data.size) chunks.current.push(e.data); };
      r.onstop = async () => {
        stream.getTracks().forEach((x) => x.stop());
        setRecording(false);
        onDuration(Math.round((Date.now() - started.current) / 1000));
        const blob = new Blob(chunks.current, { type: r.mimeType || "audio/webm" });
        if (!blob.size) return;
        setBusy(true);
        try {
          const form = new FormData();
          form.append("file", blob, "answer.webm");
          const res = await api.upload<{ text: string }>("/speech/transcribe", form);
          const cur = valueRef.current;
          onChange(cur ? `${cur} ${res.text}` : res.text);
        } catch {
          setErr(t("lesson.transcribeFailed"));
        } finally {
          setBusy(false);
        }
      };
      mr.current = r;
      started.current = Date.now();
      r.start();
      setRecording(true);
    } catch {
      setErr(t("lesson.micDenied"));
    }
  }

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
      {(supported || server) && (
        <button type="button" disabled={disabled || busy} onClick={() => (server ? (recording ? mr.current?.stop() : startServer()) : recording ? rec.current?.stop() : start())}
          className={`btn rounded-full px-5 ${recording ? "bg-rose-600 text-white" : "bg-rose-50 text-rose-700 hover:bg-rose-100"}`}>
          <Icon name="speaking" className="h-4 w-4" /> {recording ? t("lesson.stop") : t("lesson.record")}
          {recording && <span className="h-2 w-2 animate-pulse rounded-full bg-white" />}
        </button>
      )}
      {busy && <p className="text-sm text-slate-500">{t("lesson.transcribing")}</p>}
      {err && <p className="text-sm text-rose-600">{err}</p>}
      <textarea className="input min-h-28" value={value} disabled={disabled} placeholder={t("lesson.transcriptPlaceholder")}
        onChange={(e) => onChange(e.target.value)} />
    </div>
  );
}
