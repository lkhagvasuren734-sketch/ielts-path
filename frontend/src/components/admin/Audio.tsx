"use client";

import { useCallback, useEffect, useState } from "react";
import { Spinner } from "@/components/ui";
import { api } from "@/lib/api";
import { Badge, errText, Notice, Section, useMn } from "./common";

type St = { configured: boolean; running: boolean; phrases: { total: number; ready: number; none: number; error: string | null }; leveltest: { total: number; ready: number; none: number; error: string | null }; samples: { exercise_id: string; lesson_id: string; title: string; level: string; accent: string; speed: number; state: string }[]; lessons: { total: number; ready: number; stale: number; none: number; chars: number; kb: number; error: string | null }; tests: { slug: string; title: string; error: string | null; parts: { part: number; chars: number; state: string; kb: number }[] }[] };

type Vo = { provider: string; key_set: boolean; voices: { total: number; female: number; male: number; child: number; voices: { name: string; g: string; accent: string; child: boolean }[] } };

type Im = { configured: boolean; running: boolean; total: number; ready: number; error: string | null };

function WordPictures() {
  const { mn, t } = useMn();
  const [st, setSt] = useState<Im | null>(null);
  const [msg, setMsg] = useState<{ kind: "ok" | "error"; text: string } | null>(null);
  const load = useCallback(() => { api.get<Im>("/admin/word-images").then(setSt).catch(() => {}); }, []);
  useEffect(() => { load(); const id = setInterval(load, 15000); return () => clearInterval(id); }, [load]);
  async function run() {
    try { await api.post("/admin/word-images/generate", { limit: 25 }); setMsg({ kind: "ok", text: t("25 зураг үүсгэж эхэллээ.", "Started 25 pictures.") }); load(); }
    catch (e) { setMsg({ kind: "error", text: errText(e, mn) }); }
  }
  if (!st) return null;
  return (
    <div className="mt-3 rounded-lg border border-slate-200 p-3 text-sm">
      <div className="flex flex-wrap items-center gap-2">
        <span className="font-medium">{t("Үгсийн зураг (OpenAI) — A0–A2 нэр үг", "Word pictures (OpenAI): A0–A2 nouns")}</span>
        <Badge tone="green">{`ready ${st.ready}/${st.total}`}</Badge>
        {st.error && <span className="text-red-600">{st.error}</span>}
        <button className="btn-primary ml-auto" disabled={!st.configured || st.running} onClick={run}>{st.running ? t("Үүсгэж байна…", "Generating…") : t("25 зураг үүсгэх", "Generate 25 pictures")}</button>
      </div>
      {!st.configured && <p className="mt-1 text-xs text-red-600">{t("OPENAI_API_KEY Render-д тохируулаагүй байна.", "OPENAI_API_KEY is not set in Render.")}</p>}
      <p className="mt-1 text-xs text-slate-600">{t("Нэг дарахад 25 зураг (бага чанартай, жижиг). Зураг бүр нэг хүүхэд үг дээр харагдана. Хэдэн зураг үүсгээд шалгаад дараа нь үргэлжлүүлээрэй.", "25 low-quality, small pictures per click. They show on the vocabulary flashcards. Generate a first batch, check how they look, then continue.")}</p>
      {msg && <div className="mt-2"><Notice kind={msg.kind}>{msg.text}</Notice></div>}
    </div>
  );
}

export default function IeltsAudio() {
  const { mn, t } = useMn();
  const [st, setSt] = useState<St | null>(null);
  const [msg, setMsg] = useState<{ kind: "ok" | "error"; text: string } | null>(null);
  const [vo, setVo] = useState<Vo | null>(null);
  const load = useCallback(() => { api.get<St>("/admin/ielts-audio").then(setSt); api.get<Vo>("/admin/ielts-audio/voices").then(setVo).catch(() => {}); }, []);
  async function refreshVoices() {
    try { setVo(await api.post<Vo>("/admin/ielts-audio/voices/refresh", {})); setMsg({ kind: "ok", text: t("ElevenLabs дууны жагсаалтыг шинэчиллээ.", "ElevenLabs voice list refreshed.") }); }
    catch (e) { setMsg({ kind: "error", text: errText(e, mn) }); }
  }
  useEffect(() => { load(); const id = setInterval(load, 15000); return () => clearInterval(id); }, [load]);
  async function run(slug: string | null, force: boolean) {
    try { await api.post("/admin/ielts-audio/generate", { slug, force }); setMsg({ kind: "ok", text: t("Үүсгэж эхэллээ. Хэдэн минут болно.", "Started. This takes a few minutes.") }); load(); }
    catch (e) { setMsg({ kind: "error", text: errText(e, mn) }); }
  }
  if (!st) return <Spinner />;
  return (
    <Section title={t(`IELTS Listening аудио (${vo?.provider === "elevenlabs" ? "ElevenLabs" : vo?.provider === "openai" ? "OpenAI" : "Google TTS"})`, `IELTS Listening audio (${vo?.provider === "elevenlabs" ? "ElevenLabs" : vo?.provider === "openai" ? "OpenAI" : "Google TTS"})`)}
      action={<button className="btn-primary" disabled={!st.configured || st.running} onClick={() => run(null, false)}>{st.running ? t("Үүсгэж байна…", "Generating…") : t("Дутууг үүсгэх", "Generate missing")}</button>}>
      {!st.configured && <Notice kind="error">{t("GOOGLE_TTS_API_KEY Render-д тохируулаагүй байна.", "GOOGLE_TTS_API_KEY is not set in Render.")}</Notice>}
      {vo?.key_set && (
        <div className="mt-3 rounded-lg border border-slate-200 p-3 text-sm">
          <div className="flex flex-wrap items-center gap-2">
            <span className="font-medium">ElevenLabs</span>
            <Badge tone={vo.provider === "elevenlabs" ? "green" : "amber"}>{vo.provider === "elevenlabs" ? t("идэвхтэй", "active") : t("TTS_PROVIDER=elevenlabs тавина уу", "set TTS_PROVIDER=elevenlabs to use it")}</Badge>
            <span className="text-xs text-slate-500">{`${vo.voices.total} ${t("дуу", "voices")}: ${vo.voices.female} F, ${vo.voices.male} M, ${vo.voices.child} ${t("хүүхэд", "child")}`}</span>
            <button className="btn-ghost ml-auto" onClick={refreshVoices}>{t("Дуу шинэчлэх", "Refresh voices")}</button>
          </div>
          <p className="mt-1 text-xs text-slate-600">{t("ElevenLabs дахь «My Voices»-д нэмсэн дуунуудыг ашиглана. Хүйс, аксентыг тэдний шошгоноос авна.", "Uses the voices you added to My Voices in ElevenLabs. Gender and accent come from their labels.")}</p>
          {vo.voices.voices.length > 0 && <p className="mt-1 text-xs text-slate-500">{vo.voices.voices.map((v) => `${v.name} (${v.g}${v.accent ? " " + v.accent : ""}${v.child ? " child" : ""})`).join(", ")}</p>}
        </div>
      )}
      {msg && <div className="my-3"><Notice kind={msg.kind}>{msg.text}</Notice></div>}
      <WordPictures />
      <div className="mt-3 rounded-lg border border-amber-200 bg-amber-50 p-3 text-sm">
        <div className="flex flex-wrap items-center gap-2">
          <span className="font-medium">{t("1-р алхам: жишээ бичлэгээ сонсоод шалга", "Step 1: listen to sample recordings first")}</span>
          <button className="btn-primary ml-auto" disabled={!st.configured || st.running} onClick={() => run("samples", true)}>{t("Жишээ үүсгэх", "Generate samples")}</button>
        </div>
        <p className="mt-1 text-xs text-slate-600">{t("Түвшин бүрээс төлөөлөх бичлэгүүд. Нэр, тоо, огноо, холбоотой яриаг чихээрээ шалгаад дараа нь доорх 2-р алхмыг ажиллуул.", "Representative recordings from every level. Check names, numbers, dates and connected speech by ear, then run step 2 below.")}</p>
        <ul className="mt-2 grid gap-1 sm:grid-cols-2">
          {st.samples.map((x) => (
            <li key={x.exercise_id} className="flex items-center gap-2 text-xs">
              <Badge tone={x.state === "ready" ? "green" : x.state === "stale" ? "amber" : "slate"}>{x.state}</Badge>
              <span>{`${x.level} · ${x.accent} · ${x.speed}×`}</span>
              {x.state !== "none" && <a className="underline" href={`/lesson/${x.lesson_id}`} target="_blank" rel="noreferrer">{x.title}</a>}
            </li>
          ))}
        </ul>
      </div>
      <div className="mt-3 flex flex-wrap items-center gap-2 rounded-lg border border-slate-200 p-2 text-sm">
        <span className="font-medium">{t("2-р алхам: A0–C2 хичээл ба түвшний шалгалтын сонсгол", "Step 2: A0–C2 lesson and level-test listening")}</span>
        <Badge tone="green">{`ready ${st.lessons.ready}/${st.lessons.total}`}</Badge>
        {st.lessons.stale > 0 && <Badge tone="amber">{`stale ${st.lessons.stale}`}</Badge>}
        {st.lessons.none > 0 && <Badge tone="slate">{`none ${st.lessons.none}`}</Badge>}
        <span className="text-xs text-slate-500">{`${st.lessons.chars} ${t("тэмдэгт", "chars")}, ${st.lessons.kb} KB`}</span>
        {st.lessons.error && <span className="text-red-600">{st.lessons.error}</span>}
        <button className="btn-primary ml-auto" disabled={!st.configured || st.running} onClick={() => run("lessons", false)}>{t("Дутууг үүсгэх", "Generate missing")}</button>
      </div>
      <div className="mt-3 flex flex-wrap items-center gap-2 rounded-lg border border-slate-200 p-2 text-sm">
        <span className="font-medium">{t("Хэрэглээний англи: өгүүлбэрийн карт", "Practical English: sentence cards")}</span>
        <Badge tone="green">{`ready ${st.phrases.ready}/${st.phrases.total}`}</Badge>
        {st.phrases.none > 0 && <Badge tone="slate">{`none ${st.phrases.none}`}</Badge>}
        {st.phrases.error && <span className="text-red-600">{st.phrases.error}</span>}
        <button className="btn-primary ml-auto" disabled={!st.configured || st.running} onClick={() => run("phrases", false)}>{t("Дутууг үүсгэх", "Generate missing")}</button>
      </div>
      <div className="mt-3 flex flex-wrap items-center gap-2 rounded-lg border border-slate-200 p-2 text-sm">
        <span className="font-medium">{t("Түвшин тогтоох шалгалтын аудио", "Level test audio")}</span>
        <Badge tone="green">{`ready ${st.leveltest.ready}/${st.leveltest.total}`}</Badge>
        {st.leveltest.none > 0 && <Badge tone="slate">{`none ${st.leveltest.none}`}</Badge>}
        {st.leveltest.error && <span className="text-red-600">{st.leveltest.error}</span>}
        <button className="btn-primary ml-auto" disabled={!st.configured || st.running} onClick={() => run("leveltest", false)}>{t("Дутууг үүсгэх", "Generate missing")}</button>
      </div>
      <ul className="mt-3 space-y-2 text-sm">
        {st.tests.map((x) => (
          <li key={x.slug} className="flex flex-wrap items-center gap-2 rounded-lg border border-slate-200 p-2">
            <span className="font-medium">{x.title}</span>
            {x.parts.map((p) => <Badge key={p.part} tone={p.state === "ready" ? "green" : p.state === "stale" ? "amber" : "slate"}>{`${p.part + 1}: ${p.state}${p.kb ? ` ${p.kb}KB` : ""}`}</Badge>)}
            {x.error && <span className="text-red-600">{x.error}</span>}
            <button className="ml-auto text-xs underline" disabled={!st.configured || st.running} onClick={() => run(x.slug, true)}>{t("Дахин үүсгэх", "Regenerate")}</button>
          </li>
        ))}
      </ul>
    </Section>
  );
}
