"use client";

import Link from "next/link";
import { useCallback, useEffect, useState } from "react";
import { Spinner } from "@/components/ui";
import { api } from "@/lib/api";
import ContentUpdate from "./ContentUpdate";
import { Badge, errText, Notice, Section, useMn } from "./common";

type LessonRow = { id: string; title: string; title_mn: string | null; lesson_type: string; skill: string; order_index: number;
  is_published: boolean; is_premium: boolean; estimated_minutes: number; question_count: number };
type ModuleRow = { id: string; title: string; title_mn: string | null; order_index: number; is_published: boolean; lessons: LessonRow[] };
type CourseRow = { id: string; title: string; title_mn: string | null; track: string; cefr_level: string | null; is_published: boolean; modules: ModuleRow[] };

export const LESSON_TYPES = ["grammar_explanation", "grammar_exercises", "reading", "writing", "listening", "speaking", "vocabulary", "revision"];
export const SKILLS = ["grammar", "vocabulary", "reading", "writing", "listening", "speaking"];

function Published({ on }: { on: boolean }) {
  const { t } = useMn();
  return on ? <Badge tone="green">{t("Нийтлэгдсэн", "Published")}</Badge> : <Badge tone="slate">{t("Ноорог", "Draft")}</Badge>;
}

/** A finished gzip file ends with an "end" line. A download that was cut off has none. */
async function isComplete(file: Blob) {
  try { return (await new Response(file.stream().pipeThrough(new DecompressionStream("gzip"))).text()).trimEnd().endsWith('{"end": true}'); }
  catch { return false; }
}

function LessonCopy() {
  const { mn, t } = useMn();
  const [busy, setBusy] = useState(false);
  const [msg, setMsg] = useState<{ kind: "ok" | "error"; text: string } | null>(null);
  async function download() {
    setBusy(true); setMsg(null);
    try {
      const r = await fetch("/api/backend/admin/content/copy", { cache: "no-store" });
      const file = await r.blob();
      if (!r.ok || !(await isComplete(file))) throw new Error();
      const a = document.createElement("a");
      a.href = URL.createObjectURL(file);
      a.download = `ielts-path-lessons-${new Date().toISOString().slice(0, 10)}.jsonl.gz`;
      a.click();
      setTimeout(() => URL.revokeObjectURL(a.href), 60_000);
      setMsg({ kind: "ok", text: t("Хуулбар татагдлаа.", "The copy has been downloaded.") });
    } catch { setMsg({ kind: "error", text: t("Таталт амжилтгүй боллоо. Дахин оролдоно уу.", "The download did not finish. Try again.") }); }
    finally { setBusy(false); }
  }
  return (
    <div className="rounded-lg border border-slate-200 p-3 text-sm">
      <div className="flex flex-wrap items-center gap-2">
        <span className="font-medium">{t("Хичээлийн хуулбар", "Copy of the lessons")}</span>
        <button className="btn-primary ml-auto" disabled={busy} onClick={download}>{busy ? t("Татаж байна…", "Downloading…") : t("Хуулбар татах", "Download copy")}</button>
      </div>
      <p className="mt-1 text-xs text-slate-600">{t("Шинэчлэхийн өмнө татаж хадгална: одоогийн текст рүү буцаах боломж үлдэнэ. Сурагчийн мэдээлэл, төлбөр, дуу бичлэг орохгүй. Сайтад юу ч өөрчлөгдөхгүй.",
        "Download it before an update: it keeps the way back to the current texts. It has no student data, payments or recordings, and nothing on the site changes.")}</p>
      {msg && <div className="mt-2"><Notice kind={msg.kind}>{msg.text}</Notice></div>}
    </div>
  );
}

export default function Content() {
  const { mn, t } = useMn();
  const [tree, setTree] = useState<CourseRow[] | null>(null);
  const [openCourse, setOpenCourse] = useState<string | null>(null);
  const [err, setErr] = useState<string | null>(null);
  const load = useCallback(() => api.get<CourseRow[]>("/admin/content/tree").then(setTree), []);
  useEffect(() => { load(); }, [load]);

  async function act(fn: () => Promise<unknown>) {
    try { await fn(); setErr(null); await load(); } catch (e) { setErr(errText(e, mn)); }
  }
  if (!tree) return <Spinner />;
  return (
    <div className="space-y-4">
      <p className="text-sm text-slate-600">{t("Ноорог хичээл сурагчдад харагдахгүй. Сурагч ашигласан хичээл, асуултыг устгах боломжгүй, харин нийтлэлээс хасаж болно.",
        "Drafts are hidden from students. Anything students have already used can't be deleted, only unpublished.")}</p>
      <LessonCopy />
      <ContentUpdate />
      {err && <Notice kind="error">{err}</Notice>}
      {tree.map((c) => (
        <section key={c.id} className="card">
          <div className="flex flex-wrap items-center justify-between gap-3 p-4">
            <button className="min-w-0 text-left" onClick={() => setOpenCourse(openCourse === c.id ? null : c.id)} aria-expanded={openCourse === c.id}>
              <span className="block font-semibold text-navy-900">{openCourse === c.id ? "▾" : "▸"} {mn && c.title_mn ? c.title_mn : c.title}</span>
              <span className="text-xs text-slate-500">{c.track === "ielts_academic" ? "IELTS Academic" : "General English"}{c.cefr_level ? ` · ${c.cefr_level}` : ""} · {c.modules.length} {t("модуль", "modules")}</span>
            </button>
            <div className="flex items-center gap-2"><Published on={c.is_published} />
              <button className="btn-outline text-xs" onClick={() => act(() => api.patch(`/admin/content/courses/${c.id}`, { is_published: !c.is_published }))}>
                {c.is_published ? t("Нуух", "Unpublish") : t("Нийтлэх", "Publish")}</button></div>
          </div>
          {openCourse === c.id && (
            <div className="space-y-3 border-t border-slate-100 p-4">
              {c.modules.map((m) => <ModuleBlock key={m.id} m={m} act={act} />)}
              <AddForm label={t("Модуль нэмэх", "Add module")} onAdd={(title) => act(() => api.post(`/admin/content/courses/${c.id}/modules`, { title }))} />
            </div>
          )}
        </section>
      ))}
    </div>
  );
}

function ModuleBlock({ m, act }: { m: ModuleRow; act: (fn: () => Promise<unknown>) => Promise<void> }) {
  const { mn, t } = useMn();
  const [adding, setAdding] = useState(false);
  const [f, setF] = useState({ title: "", lesson_type: "grammar_explanation", skill: "grammar" });
  return (
    <div className="rounded-xl border border-slate-200">
      <div className="flex flex-wrap items-center justify-between gap-2 bg-slate-50 px-3 py-2">
        <span className="font-medium text-navy-900">{mn && m.title_mn ? m.title_mn : m.title}</span>
        <span className="flex items-center gap-2"><Published on={m.is_published} />
          <button className="btn-outline text-xs" onClick={() => act(() => api.patch(`/admin/content/modules/${m.id}`, { is_published: !m.is_published }))}>
            {m.is_published ? t("Нуух", "Unpublish") : t("Нийтлэх", "Publish")}</button></span>
      </div>
      <ul className="divide-y divide-slate-100">
        {m.lessons.map((l) => (
          <li key={l.id}>
            <Link href={`/admin/lessons/${l.id}`} className="flex items-center justify-between gap-3 px-3 py-2 text-sm hover:bg-navy-50">
              <span className="min-w-0 truncate">{mn && l.title_mn ? l.title_mn : l.title}
                <span className="ml-2 text-xs text-slate-500">{l.skill} · {l.question_count} {t("асуулт", "questions")}</span></span>
              <Published on={l.is_published} />
            </Link>
          </li>
        ))}
      </ul>
      <div className="px-3 py-2">
        {adding ? (
          <form className="flex flex-col gap-2 sm:flex-row" onSubmit={(e) => { e.preventDefault(); act(() => api.post(`/admin/content/modules/${m.id}/lessons`, f)).then(() => { setAdding(false); setF({ ...f, title: "" }); }); }}>
            <input className="input" required minLength={2} placeholder={t("Хичээлийн нэр (англи)", "Lesson title")} value={f.title} onChange={(e) => setF({ ...f, title: e.target.value })} aria-label={t("Хичээлийн нэр", "Lesson title")} />
            <select className="input sm:w-48" value={f.lesson_type} onChange={(e) => setF({ ...f, lesson_type: e.target.value })} aria-label={t("Төрөл", "Type")}>{LESSON_TYPES.map((x) => <option key={x}>{x}</option>)}</select>
            <select className="input sm:w-36" value={f.skill} onChange={(e) => setF({ ...f, skill: e.target.value })} aria-label={t("Ур чадвар", "Skill")}>{SKILLS.map((x) => <option key={x}>{x}</option>)}</select>
            <button className="btn-primary text-sm">{t("Нэмэх", "Add")}</button>
          </form>
        ) : <button className="text-sm font-medium text-navy-600 hover:underline" onClick={() => setAdding(true)}>+ {t("Хичээл нэмэх", "Add lesson")}</button>}
      </div>
    </div>
  );
}

function AddForm({ label, onAdd }: { label: string; onAdd: (title: string) => Promise<void> }) {
  const { t } = useMn();
  const [v, setV] = useState<string | null>(null);
  if (v === null) return <button className="text-sm font-medium text-navy-600 hover:underline" onClick={() => setV("")}>+ {label}</button>;
  return (
    <form className="flex gap-2" onSubmit={(e) => { e.preventDefault(); onAdd(v).then(() => setV(null)); }}>
      <input className="input" required minLength={2} autoFocus value={v} onChange={(e) => setV(e.target.value)} aria-label={label} />
      <button className="btn-primary text-sm">{t("Нэмэх", "Add")}</button>
      <button type="button" className="btn-outline text-sm" onClick={() => setV(null)}>{t("Болих", "Cancel")}</button>
    </form>
  );
}

type Word = { id: string; word: string; part_of_speech: string; definition_en: string; definition_mn: string | null; example_sentence: string | null;
  example_mn: string | null; pronunciation_ipa: string | null; cefr_level: string; topic: string | null; is_academic: boolean };

export function Vocabulary() {
  const { mn, t } = useMn();
  const [q, setQ] = useState("");
  const [level, setLevel] = useState("");
  const [data, setData] = useState<{ items: Word[]; total: number } | null>(null);
  const [edit, setEdit] = useState<Partial<Word> | null>(null);
  const [msg, setMsg] = useState<{ kind: "ok" | "error"; text: string } | null>(null);
  const load = useCallback(() => {
    const p = new URLSearchParams({ size: "50" });
    if (q.trim()) p.set("q", q.trim());
    if (level) p.set("level", level);
    api.get<{ items: Word[]; total: number }>(`/admin/vocabulary?${p}`).then(setData);
  }, [q, level]);
  useEffect(() => { const id = setTimeout(load, 250); return () => clearTimeout(id); }, [load]);

  async function save(e: React.FormEvent) {
    e.preventDefault();
    if (!edit) return;
    const body = { ...edit }; delete body.id;
    try {
      if (edit.id) await api.patch(`/admin/vocabulary/${edit.id}`, body); else await api.post("/admin/vocabulary", body);
      setEdit(null); setMsg({ kind: "ok", text: t("Хадгаллаа", "Saved") }); load();
    } catch (err) { setMsg({ kind: "error", text: errText(err, mn) }); }
  }
  async function remove(w: Word) {
    try { await api.del(`/admin/vocabulary/${w.id}`); setMsg({ kind: "ok", text: t("Устгалаа", "Deleted") }); load(); }
    catch (err) { setMsg({ kind: "error", text: errText(err, mn) }); }
  }
  const f = (k: keyof Word) => ({ value: (edit?.[k] as string) ?? "", onChange: (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>) => setEdit({ ...edit, [k]: e.target.value }) });

  return (
    <Section title={t("Үгсийн сан", "Vocabulary") + (data ? ` (${data.total})` : "")}
      action={<button className="btn-accent text-sm" onClick={() => setEdit({ cefr_level: "B1", part_of_speech: "noun" })}>+ {t("Үг нэмэх", "Add word")}</button>}>
      {edit && (
        <form onSubmit={save} className="mb-4 grid gap-3 rounded-xl border border-slate-200 bg-slate-50 p-3 sm:grid-cols-2">
          <div><label className="label" htmlFor="vw">{t("Үг", "Word")}</label><input id="vw" required className="input" {...f("word")} /></div>
          <div className="grid grid-cols-2 gap-2">
            <div><label className="label" htmlFor="vp">{t("Үгсийн аймаг", "Part of speech")}</label><input id="vp" required className="input" {...f("part_of_speech")} /></div>
            <div><label className="label" htmlFor="vl">CEFR</label><select id="vl" className="input" {...f("cefr_level")}>{["A0", "A1", "A2", "B1", "B2", "C1", "C2"].map((x) => <option key={x}>{x}</option>)}</select></div>
          </div>
          <div><label className="label" htmlFor="vde">{t("Тайлбар (англи)", "Definition (English)")}</label><input id="vde" required className="input" {...f("definition_en")} /></div>
          <div><label className="label" htmlFor="vdm">{t("Орчуулга", "Mongolian")}</label><input id="vdm" className="input" {...f("definition_mn")} /></div>
          <div><label className="label" htmlFor="vex">{t("Жишээ өгүүлбэр", "Example sentence")}</label><input id="vex" className="input" {...f("example_sentence")} /></div>
          <div className="grid grid-cols-2 gap-2">
            <div><label className="label" htmlFor="vip">IPA</label><input id="vip" className="input" {...f("pronunciation_ipa")} /></div>
            <div><label className="label" htmlFor="vt">{t("Сэдэв", "Topic")}</label><input id="vt" className="input" {...f("topic")} /></div>
          </div>
          <div className="flex gap-2 sm:col-span-2"><button className="btn-primary text-sm">{t("Хадгалах", "Save")}</button>
            <button type="button" className="btn-outline text-sm" onClick={() => setEdit(null)}>{t("Болих", "Cancel")}</button></div>
        </form>
      )}
      {msg && <div className="mb-3"><Notice kind={msg.kind}>{msg.text}</Notice></div>}
      <div className="mb-3 flex gap-2">
        <input className="input" placeholder={t("Үг хайх", "Search words")} value={q} onChange={(e) => setQ(e.target.value)} aria-label={t("Үг хайх", "Search words")} />
        <select className="input w-28" value={level} onChange={(e) => setLevel(e.target.value)} aria-label="CEFR"><option value="">{t("Бүгд", "All")}</option>{["A0", "A1", "A2", "B1", "B2", "C1", "C2"].map((x) => <option key={x}>{x}</option>)}</select>
      </div>
      {!data ? <Spinner /> : (
        <ul className="divide-y divide-slate-100 text-sm">
          {data.items.map((w) => (
            <li key={w.id} className="flex items-center justify-between gap-3 py-2">
              <span className="min-w-0"><span className="font-semibold text-navy-900">{w.word}</span> <span className="text-xs text-slate-500">{w.part_of_speech} · {w.cefr_level}</span>
                <span className="block truncate text-slate-600">{mn && w.definition_mn ? w.definition_mn : w.definition_en}</span></span>
              <span className="flex shrink-0 gap-2">
                <button className="btn-outline text-xs" onClick={() => setEdit(w)}>{t("Засах", "Edit")}</button>
                <button className="btn-outline text-xs text-red-700" onClick={() => remove(w)}>{t("Устгах", "Delete")}</button>
              </span>
            </li>
          ))}
        </ul>
      )}
    </Section>
  );
}
