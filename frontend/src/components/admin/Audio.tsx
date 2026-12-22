"use client";

import { useCallback, useEffect, useState } from "react";
import { Spinner } from "@/components/ui";
import { api } from "@/lib/api";
import { Badge, errText, Notice, Section, useMn } from "./common";

type LessonCounts = { total: number; ready: number; stale: number; none: number; chars: number; kb: number };

type St = { configured: boolean; running: boolean; ielts_eleven?: { configured: boolean; total: number; ready: number; error: string | null }; ielts_openai?: { configured: boolean; total: number; ready: number; error: string | null }; phrases: { total: number; ready: number; none: number; error: string | null }; leveltest: { total: number; ready: number; none: number; error: string | null }; samples: { exercise_id: string; lesson_id: string; title: string; level: string; accent: string; speed: number; state: string }[]; lessons: LessonCounts & { by_level?: Record<string, LessonCounts>; error: string | null }; tests: { slug: string; title: string; error: string | null; parts: { part: number; chars: number; state: string; kb: number; google_compatible?: boolean }[] }[] };

type Vo = { provider: string; key_set: boolean; voices: { total: number; female: number; male: number; child: number; voices: { name: string; g: string; accent: string; child: boolean }[] } };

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
    try { const result = await api.post<{ started: boolean }>("/admin/ielts-audio/generate", { slug, force }); setMsg({ kind: "ok", text: result.started ? t("Үүсгэж эхэллээ. Хэдэн минут болно.", "Started. This takes a few minutes.") : t("Өөр бичлэг үүсгэж байна.", "Another audio batch is already running.") }); load(); }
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
          <p className="mt-1 text-xs text-slate-600">{t("ElevenLabs-ийн «My Voices» хоосон бол үндсэн англи аялгатай дууг ашиглана. Хүйс, аялгыг шошгоноос авна.", "Uses My Voices first, or default English-accent voices if empty. Gender and accent come from their labels.")}</p>
          {vo.voices.voices.length > 0 && <p className="mt-1 text-xs text-slate-500">{vo.voices.voices.map((v) => `${v.name} (${v.g}${v.accent ? " " + v.accent : ""}${v.child ? " child" : ""})`).join(", ")}</p>}
        </div>
      )}
      {msg && <div className="my-3"><Notice kind={msg.kind}>{msg.text}</Notice></div>}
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
      {st.lessons.by_level && (
        <div className="mt-3 rounded-lg border border-slate-200 p-3 text-sm">
          <div className="flex flex-wrap items-center gap-2">
            <span className="font-medium">{t("A0 + A1 анхан шатны хичээл", "A0 + A1 beginner lessons")}</span>
            {(["A0", "A1"] as const).map((level) => {
              const counts = st.lessons.by_level?.[level];
              return counts ? <Badge key={level} tone={counts.ready === counts.total ? "green" : "amber"}>{`${level}: ${counts.ready}/${counts.total} ready`}</Badge> : null;
            })}
            <button className="btn-primary ml-auto" disabled={!st.configured || st.running || ["A0", "A1"].every(level => { const c = st.lessons.by_level?.[level]; return c && c.ready === c.total; })} onClick={() => run("lessons-a0-a1", false)}>{t("A0 + A1 дутууг үүсгэх", "Generate A0 + A1")}</button>
          </div>
          <p className="mt-1 text-xs text-slate-600">{t("Зөвхөн A0, A1 хичээлийн дутуу эсвэл хуучирсан аудиог үүсгэнэ. Бусад түвшин ба шалгалтыг өөрчлөхгүй.", "Only fills missing or stale A0 and A1 lesson recordings. Other levels and tests stay unchanged.")}</p>
        </div>
      )}
      {st.lessons.by_level && (
        <div className="mt-3 rounded-lg border border-slate-200 p-3 text-sm">
          <div className="flex flex-wrap items-center gap-2">
            <span className="font-medium">{t("A2 + B1 дунд шатны хичээл", "A2 + B1 pre-intermediate lessons")}</span>
            {(["A2", "B1"] as const).map((level) => {
              const counts = st.lessons.by_level?.[level];
              return counts ? <Badge key={level} tone={counts.ready === counts.total ? "green" : "amber"}>{`${level}: ${counts.ready}/${counts.total} ready`}</Badge> : null;
            })}
            <button className="btn-primary ml-auto" disabled={!st.configured || st.running || ["A2", "B1"].every(level => { const c = st.lessons.by_level?.[level]; return c && c.ready === c.total; })} onClick={() => run("lessons-a2-b1", false)}>{t("A2 + B1 дутууг үүсгэх", "Generate A2 + B1")}</button>
          </div>
          <p className="mt-1 text-xs text-slate-600">{t("Зөвхөн A2, B1 хичээлийн дутуу эсвэл хуучирсан аудиог үүсгэнэ. Бусад түвшин ба шалгалтыг өөрчлөхгүй.", "Only fills missing or stale A2 and B1 lesson recordings. Other levels and tests stay unchanged.")}</p>
        </div>
      )}
      {st.lessons.by_level && (
        <div className="mt-3 rounded-lg border border-slate-200 p-3 text-sm">
          <div className="flex flex-wrap items-center gap-2">
            <span className="font-medium">{t("B2 + C1 ахисан шатны хичээл", "B2 + C1 upper-intermediate and advanced lessons")}</span>
            {(["B2", "C1"] as const).map((level) => {
              const counts = st.lessons.by_level?.[level];
              return counts ? <Badge key={level} tone={counts.ready === counts.total ? "green" : "amber"}>{`${level}: ${counts.ready}/${counts.total} ready`}</Badge> : null;
            })}
            <button className="btn-primary ml-auto" disabled={!st.configured || st.running || ["B2", "C1"].every(level => { const c = st.lessons.by_level?.[level]; return c && c.ready === c.total; })} onClick={() => run("lessons-b2-c1", false)}>{t("B2 + C1 дутууг үүсгэх", "Generate B2 + C1")}</button>
          </div>
          <p className="mt-1 text-xs text-slate-600">{t("Зөвхөн B2, C1 хичээлийн дутуу эсвэл хуучирсан аудиог үүсгэнэ. Бусад түвшин ба шалгалтыг өөрчлөхгүй.", "Only fills missing or stale B2 and C1 lesson recordings. Other levels and tests stay unchanged.")}</p>
        </div>
      )}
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
      {st.ielts_eleven?.configured && (
        <div className="mt-3 rounded-lg border border-slate-200 p-3 text-sm">
          <div className="flex flex-wrap items-center gap-2">
            <span className="font-medium">{t("IELTS тест, 1–12-р сет: ElevenLabs дуу", "IELTS tests, Sets 1–12: ElevenLabs voices")}</span>
            <Badge tone={st.ielts_eleven.ready === st.ielts_eleven.total ? "green" : "amber"}>{`ElevenLabs ${st.ielts_eleven.ready}/${st.ielts_eleven.total}`}</Badge>
            {st.ielts_eleven.error && <span className="text-red-600">{st.ielts_eleven.error}</span>}
            <button className="btn-ghost ml-auto" disabled={st.running || st.ielts_eleven.ready === st.ielts_eleven.total} onClick={() => run("ielts-eleven", false)}>{t("Үлдсэн кредитэд багтааж бичих", "Record within credits left")}</button>
            <button className="btn-primary" disabled={st.running || st.ielts_eleven.ready === st.ielts_eleven.total} onClick={() => run("ielts-eleven-paid", false)}>{t("Бүгдийг бичих (нэмэлт төлбөртэй)", "Record all (uses paid credits)")}</button>
          </div>
          <p className="mt-1 text-xs text-slate-600">{t("Эхний товч зөвхөн үлдсэн кредитэд бүтнээрээ багтах сетийг бичнэ. Хоёр дахь товч бүх сетийг бичих бөгөөд кредит дуусвал нэмж цэнэглэсэн мөнгөнөөс хасна. Хэсэг бүрийг нэг удаа бичнэ. Алдаа гарвал зогсоод, хуучин бичлэг хэвээр үлдэнэ.", "The first button records only the sets that fit completely in the credits left. The second records every set and, when the credits run out, uses your prepaid top-up. Each section is recorded once. If there is an error it stops, and old recordings stay in place.")}</p>
        </div>
      )}
      {st.ielts_openai && (
        <div className="mt-3 rounded-lg border border-slate-200 p-3 text-sm">
          <div className="flex flex-wrap items-center gap-2">
            <span className="font-medium">{t("IELTS тест, 1–12-р сет: ChatGPT (OpenAI) дуу", "IELTS tests, Sets 1–12: ChatGPT (OpenAI) voices")}</span>
            <Badge tone={st.ielts_openai.ready === st.ielts_openai.total ? "green" : "amber"}>{`OpenAI ${st.ielts_openai.ready}/${st.ielts_openai.total}`}</Badge>
            {!st.ielts_openai.configured && <Badge tone="amber">{t("Render-д OPENAI_API_KEY тавина уу", "set OPENAI_API_KEY in Render")}</Badge>}
            {st.ielts_openai.error && <span className="text-red-600">{st.ielts_openai.error}</span>}
            <button className="btn-primary ml-auto" disabled={!st.ielts_openai.configured || st.running || st.ielts_openai.ready === st.ielts_openai.total} onClick={() => run("ielts-openai", false)}>{t("OpenAI дуугаар бичих", "Record with OpenAI")}</button>
          </div>
          <p className="mt-1 text-xs text-slate-600">{t("Хэсэг бүрийг нэг удаа бичээд ганц хэсгийн тестэд хуулна. Кредит дуусвал зогсоно, хуучин бичлэг хэвээр үлдэнэ. Хичээлийн ElevenLabs бичлэгийг өөрчлөхгүй.", "Records each section once and copies it to the single-part test. Stops if credits run out; old recordings stay in place. ElevenLabs lesson recordings are not changed.")}</p>
        </div>
      )}
      <ul className="mt-3 space-y-2 text-sm">
        {st.tests.map((x) => (
          <li key={x.slug} className="flex flex-wrap items-center gap-2 rounded-lg border border-slate-200 p-2">
            <span className="font-medium">{x.title}</span>
            {x.parts.map((p) => <Badge key={p.part} tone={p.state === "ready" ? "green" : p.state === "stale" ? "amber" : "slate"}>{`${p.part + 1}: ${p.state}${p.google_compatible ? " · Google" : ""}${p.kb ? ` ${p.kb}KB` : ""}`}</Badge>)}
            {x.error && <span className="text-red-600">{x.error}</span>}
            <button className="ml-auto text-xs underline" disabled={!st.configured || st.running} onClick={() => run(x.slug, true)}>{t("Дахин үүсгэх", "Regenerate")}</button>
          </li>
        ))}
      </ul>
    </Section>
  );
}
