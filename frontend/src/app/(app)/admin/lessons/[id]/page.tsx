"use client";

import Link from "next/link";
import { use, useCallback, useEffect, useState } from "react";
import { PageHeader, Spinner } from "@/components/ui";
import { api } from "@/lib/api";
import { Badge, errText, Notice, Section, useMn } from "@/components/admin/common";
import { LESSON_TYPES, SKILLS } from "@/components/admin/Content";

type Opt = { key: string; text: string };
type Q = { id?: string; question_type: string; prompt: string; prompt_mn: string | null; options: Opt[] | null;
  correct_answer: { key?: string; accepted?: string[] } | null; explanation_en: string | null; explanation_mn: string | null;
  grammar_tag: string | null; difficulty: number; min_words: number | null; answered?: boolean };
type Ex = { id: string; title: string; exercise_type: string; skill: string; instructions_en: string | null; instructions_mn: string | null;
  passage: string | null; audio_url: string | null; audio_transcript: string | null; max_plays: number | null; questions: Q[] };
type Block = { block_type: string; heading: string | null; body_en: string | null; body_mn: string | null; media_url: string | null; data: Record<string, unknown> | null };
type Lesson = { id: string; title: string; title_mn: string | null; summary: string | null; summary_mn: string | null; lesson_type: string;
  skill: string; estimated_minutes: number; pass_score: number; is_premium: boolean; is_published: boolean; has_history: boolean;
  module: { id: string; title: string }; course: { id: string; title: string }; blocks: Block[]; exercises: Ex[] };
type Msg = { kind: "ok" | "error"; text: string } | null;

const BLOCK_TYPES = ["text", "rule", "example", "common_mistake", "tip", "passage", "task_prompt", "cue_card", "vocabulary_list", "audio", "image", "video"];
const EX_TYPES = ["multiple_choice", "fill_blank", "sentence_completion", "error_correction", "sentence_transformation", "reading_comprehension",
  "listening_comprehension", "writing_task", "speaking_task", "vocabulary_practice", "mixed_review"];
const Q_TYPES = ["mcq", "true_false_not_given", "yes_no_not_given", "matching", "gap_fill", "short_answer", "error_correction", "transformation", "open_writing", "open_speaking"];
const KEYED = ["mcq", "true_false_not_given", "yes_no_not_given", "matching"];
const OPEN = ["open_writing", "open_speaking"];

export default function LessonEditor({ params }: { params: Promise<{ id: string }> }) {
  const { id } = use(params);
  const { mn, t } = useMn();
  const [l, setL] = useState<Lesson | null>(null);
  const [err, setErr] = useState<string | null>(null);
  const load = useCallback(() => api.get<Lesson>(`/admin/content/lessons/${id}`).then(setL).catch((e) => setErr(errText(e, mn))), [id, mn]);
  useEffect(() => { load(); }, [load]);
  if (err) return <Notice kind="error">{err}</Notice>;
  if (!l) return <Spinner />;
  return (
    <div className="space-y-6">
      <Link href="/admin#content" className="text-sm font-medium text-navy-600 hover:underline">← {t("Хичээлүүд", "Lessons")}</Link>
      <PageHeader title={l.title} subtitle={`${l.course.title} · ${l.module.title}`}
        action={<span className="flex gap-2">{l.is_published ? <Badge tone="green">{t("Нийтлэгдсэн", "Published")}</Badge> : <Badge tone="slate">{t("Ноорог", "Draft")}</Badge>}
          {l.has_history && <Badge tone="amber">{t("Сурагч ашигласан", "Used by students")}</Badge>}</span>} />
      <LessonMeta l={l} onSaved={setL} />
      <BlocksEditor l={l} onSaved={setL} />
      {l.exercises.map((e) => <ExerciseEditor key={e.id} e={e} reload={load} />)}
      <AddExercise lessonId={l.id} reload={load} />
    </div>
  );
}

function LessonMeta({ l, onSaved }: { l: Lesson; onSaved: (l: Lesson) => void }) {
  const { mn, t } = useMn();
  const [f, setF] = useState(l);
  const [msg, setMsg] = useState<Msg>(null);
  async function save(e: React.FormEvent) {
    e.preventDefault();
    const { title, title_mn, summary, summary_mn, lesson_type, skill, estimated_minutes, pass_score, is_premium, is_published } = f;
    try { onSaved(await api.patch<Lesson>(`/admin/content/lessons/${l.id}`, { title, title_mn, summary, summary_mn, lesson_type, skill, estimated_minutes, pass_score, is_premium, is_published })); setMsg({ kind: "ok", text: t("Хадгаллаа", "Saved") }); }
    catch (err) { setMsg({ kind: "error", text: errText(err, mn) }); }
  }
  const s = (k: keyof Lesson) => ({ value: (f[k] as string | number | null) ?? "", onChange: (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement | HTMLSelectElement>) => setF({ ...f, [k]: e.target.type === "number" ? Number(e.target.value) : e.target.value }) });
  return (
    <form onSubmit={save}>
      <Section title={t("Ерөнхий мэдээлэл", "Lesson details")}>
        <div className="grid gap-4 sm:grid-cols-2">
          <div><label className="label" htmlFor="lt">{t("Нэр (англи)", "Title")}</label><input id="lt" required className="input" {...s("title")} /></div>
          <div><label className="label" htmlFor="ltm">{t("Нэр (монгол)", "Title (Mongolian)")}</label><input id="ltm" className="input" {...s("title_mn")} /></div>
          <div><label className="label" htmlFor="ls">{t("Товч (англи)", "Summary")}</label><textarea id="ls" rows={2} className="input" {...s("summary")} /></div>
          <div><label className="label" htmlFor="lsm">{t("Товч (монгол)", "Summary (Mongolian)")}</label><textarea id="lsm" rows={2} className="input" {...s("summary_mn")} /></div>
          <div className="grid grid-cols-2 gap-2">
            <div><label className="label" htmlFor="ly">{t("Төрөл", "Type")}</label><select id="ly" className="input" {...s("lesson_type")}>{LESSON_TYPES.map((x) => <option key={x}>{x}</option>)}</select></div>
            <div><label className="label" htmlFor="lk">{t("Ур чадвар", "Skill")}</label><select id="lk" className="input" {...s("skill")}>{SKILLS.map((x) => <option key={x}>{x}</option>)}</select></div>
          </div>
          <div className="grid grid-cols-2 gap-2">
            <div><label className="label" htmlFor="lm">{t("Минут", "Minutes")}</label><input id="lm" type="number" min={1} max={240} className="input" {...s("estimated_minutes")} /></div>
            <div><label className="label" htmlFor="lp">{t("Тэнцэх оноо %", "Pass score %")}</label><input id="lp" type="number" min={0} max={100} className="input" {...s("pass_score")} /></div>
          </div>
        </div>
        <div className="mt-4 flex flex-wrap items-center gap-5 text-sm">
          <label className="flex items-center gap-2"><input type="checkbox" checked={f.is_published} onChange={(e) => setF({ ...f, is_published: e.target.checked })} />{t("Сурагчдад нийтлэх", "Published to students")}</label>
          <label className="flex items-center gap-2"><input type="checkbox" checked={f.is_premium} onChange={(e) => setF({ ...f, is_premium: e.target.checked })} />{t("Зөвхөн гишүүдэд", "Members only")}</label>
          <button className="btn-primary text-sm">{t("Хадгалах", "Save")}</button>{msg && <Notice kind={msg.kind}>{msg.text}</Notice>}
        </div>
      </Section>
    </form>
  );
}

function BlocksEditor({ l, onSaved }: { l: Lesson; onSaved: (l: Lesson) => void }) {
  const { mn, t } = useMn();
  const [blocks, setBlocks] = useState<(Block & { dataText: string })[]>(l.blocks.map((b) => ({ ...b, dataText: b.data ? JSON.stringify(b.data, null, 2) : "" })));
  const [msg, setMsg] = useState<Msg>(null);
  const upd = (i: number, patch: Partial<Block & { dataText: string }>) => setBlocks(blocks.map((b, j) => (j === i ? { ...b, ...patch } : b)));
  const move = (i: number, d: number) => { const n = [...blocks]; const [x] = n.splice(i, 1); n.splice(i + d, 0, x); setBlocks(n); };
  async function save() {
    try {
      const out = blocks.map(({ dataText, ...b }, i) => {
        let data: Record<string, unknown> | null = null;
        if (dataText.trim()) { try { data = JSON.parse(dataText); } catch { throw new Error(t(`${i + 1}-р блокийн нэмэлт өгөгдөл JSON биш байна`, `Block ${i + 1}: extra data is not valid JSON`)); } }
        return { ...b, heading: b.heading || null, body_en: b.body_en || null, body_mn: b.body_mn || null, media_url: b.media_url || null, data };
      });
      const r = await api.put<Lesson>(`/admin/content/lessons/${l.id}/blocks`, { blocks: out });
      onSaved(r); setMsg({ kind: "ok", text: t("Агуулга хадгалагдлаа", "Content saved") });
    } catch (e) { setMsg({ kind: "error", text: e instanceof Error && !("status" in e) ? e.message : errText(e, mn) }); }
  }
  return (
    <Section title={t("Хичээлийн агуулга", "Lesson content")} action={<button className="btn-primary text-sm" onClick={save}>{t("Агуулга хадгалах", "Save content")}</button>}>
      <ol className="space-y-3">
        {blocks.map((b, i) => (
          <li key={i} className="rounded-xl border border-slate-200 p-3">
            <div className="mb-2 flex flex-wrap items-center gap-2">
              <span className="text-xs font-semibold text-slate-500">#{i + 1}</span>
              <select className="input w-auto text-sm" value={b.block_type} onChange={(e) => upd(i, { block_type: e.target.value })} aria-label={t("Блокийн төрөл", "Block type")}>{BLOCK_TYPES.map((x) => <option key={x}>{x}</option>)}</select>
              <input className="input flex-1 text-sm" placeholder={t("Гарчиг", "Heading")} value={b.heading ?? ""} onChange={(e) => upd(i, { heading: e.target.value })} aria-label={t("Гарчиг", "Heading")} />
              <button className="btn-outline text-xs" disabled={i === 0} onClick={() => move(i, -1)} aria-label={t("Дээш", "Move up")}>↑</button>
              <button className="btn-outline text-xs" disabled={i === blocks.length - 1} onClick={() => move(i, 1)} aria-label={t("Доош", "Move down")}>↓</button>
              <button className="btn-outline text-xs text-red-700" onClick={() => setBlocks(blocks.filter((_, j) => j !== i))}>{t("Хасах", "Remove")}</button>
            </div>
            <div className="grid gap-2 sm:grid-cols-2">
              <textarea rows={3} className="input text-sm" placeholder={t("Англи текст", "English text")} value={b.body_en ?? ""} onChange={(e) => upd(i, { body_en: e.target.value })} aria-label={t("Англи текст", "English text")} />
              <textarea rows={3} className="input text-sm" placeholder={t("Монгол тайлбар", "Mongolian text")} value={b.body_mn ?? ""} onChange={(e) => upd(i, { body_mn: e.target.value })} aria-label={t("Монгол текст", "Mongolian text")} />
            </div>
            {["audio", "image", "video"].includes(b.block_type) && (
              <input className="input mt-2 text-sm" placeholder="https://…" value={b.media_url ?? ""} onChange={(e) => upd(i, { media_url: e.target.value })} aria-label={t("Медиа холбоос", "Media URL")} />
            )}
            <details className="mt-2 text-sm" open={!!b.dataText}>
              <summary className="cursor-pointer text-xs text-slate-500">{t("Нэмэлт өгөгдөл (график, үгсийн жагсаалт г.м. JSON)", "Extra data (charts, word lists, etc. as JSON)")}</summary>
              <textarea rows={4} className="input mt-1 font-mono text-xs" value={b.dataText} onChange={(e) => upd(i, { dataText: e.target.value })} aria-label="JSON" />
            </details>
          </li>
        ))}
      </ol>
      <button className="mt-3 text-sm font-medium text-navy-600 hover:underline" onClick={() => setBlocks([...blocks, { block_type: "text", heading: "", body_en: "", body_mn: "", media_url: null, data: null, dataText: "" }])}>+ {t("Блок нэмэх", "Add block")}</button>
      {msg && <div className="mt-3"><Notice kind={msg.kind}>{msg.text}</Notice></div>}
    </Section>
  );
}

function ExerciseEditor({ e, reload }: { e: Ex; reload: () => void }) {
  const { mn, t } = useMn();
  const [f, setF] = useState(e);
  const [msg, setMsg] = useState<Msg>(null);
  const [adding, setAdding] = useState(false);
  async function save(ev: React.FormEvent) {
    ev.preventDefault();
    const { title, exercise_type, skill, instructions_en, instructions_mn, passage, audio_url, audio_transcript } = f;
    try { await api.patch(`/admin/content/exercises/${e.id}`, { title, exercise_type, skill, instructions_en, instructions_mn, passage, audio_url: audio_url || undefined, audio_transcript }); setMsg({ kind: "ok", text: t("Хадгаллаа", "Saved") }); }
    catch (err) { setMsg({ kind: "error", text: errText(err, mn) }); }
  }
  async function remove() {
    try { await api.del(`/admin/content/exercises/${e.id}`); reload(); } catch (err) { setMsg({ kind: "error", text: errText(err, mn) }); }
  }
  const s = (k: keyof Ex) => ({ value: (f[k] as string | null) ?? "", onChange: (ev: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement | HTMLSelectElement>) => setF({ ...f, [k]: ev.target.value }) });
  return (
    <Section title={`${t("Дасгал", "Exercise")}: ${e.title}`} action={<button className="btn-outline text-xs text-red-700" onClick={remove}>{t("Дасгал устгах", "Delete exercise")}</button>}>
      <form onSubmit={save} className="grid gap-3 sm:grid-cols-2">
        <div><label className="label" htmlFor={`et-${e.id}`}>{t("Нэр", "Title")}</label><input id={`et-${e.id}`} required className="input" {...s("title")} /></div>
        <div className="grid grid-cols-2 gap-2">
          <div><label className="label" htmlFor={`ey-${e.id}`}>{t("Төрөл", "Type")}</label><select id={`ey-${e.id}`} className="input" {...s("exercise_type")}>{EX_TYPES.map((x) => <option key={x}>{x}</option>)}</select></div>
          <div><label className="label" htmlFor={`ek-${e.id}`}>{t("Ур чадвар", "Skill")}</label><select id={`ek-${e.id}`} className="input" {...s("skill")}>{SKILLS.map((x) => <option key={x}>{x}</option>)}</select></div>
        </div>
        <div><label className="label" htmlFor={`ei-${e.id}`}>{t("Заавар (англи)", "Instructions")}</label><textarea id={`ei-${e.id}`} rows={2} className="input" {...s("instructions_en")} /></div>
        <div><label className="label" htmlFor={`em-${e.id}`}>{t("Заавар (монгол)", "Instructions (Mongolian)")}</label><textarea id={`em-${e.id}`} rows={2} className="input" {...s("instructions_mn")} /></div>
        {(f.skill === "reading" || f.passage) && <div className="sm:col-span-2"><label className="label" htmlFor={`ep-${e.id}`}>{t("Унших эх", "Reading passage")}</label><textarea id={`ep-${e.id}`} rows={5} className="input" {...s("passage")} /></div>}
        {(f.skill === "listening" || f.audio_transcript) && <>
          <div><label className="label" htmlFor={`ea-${e.id}`}>{t("Аудио холбоос", "Audio URL")}</label><input id={`ea-${e.id}`} className="input" placeholder="https://…" {...s("audio_url")} /></div>
          <div><label className="label" htmlFor={`es-${e.id}`}>{t("Аудионы текст", "Transcript")}</label><textarea id={`es-${e.id}`} rows={3} className="input" {...s("audio_transcript")} /></div>
        </>}
        <div className="flex items-center gap-3 sm:col-span-2"><button className="btn-primary text-sm">{t("Дасгал хадгалах", "Save exercise")}</button>{msg && <Notice kind={msg.kind}>{msg.text}</Notice>}</div>
      </form>
      <h3 className="mb-2 mt-6 text-sm font-semibold text-navy-900">{t("Асуултууд", "Questions")} ({e.questions.length})</h3>
      <ol className="space-y-3">
        {e.questions.map((q, i) => <li key={q.id}><QuestionEditor n={i + 1} q={q} exerciseId={e.id} reload={reload} /></li>)}
      </ol>
      {adding ? <div className="mt-3"><QuestionEditor n={e.questions.length + 1} exerciseId={e.id} reload={() => { setAdding(false); reload(); }} onCancel={() => setAdding(false)}
        q={{ question_type: "mcq", prompt: "", prompt_mn: null, options: [{ key: "a", text: "" }, { key: "b", text: "" }], correct_answer: { key: "a" }, explanation_en: null, explanation_mn: null, grammar_tag: null, difficulty: 2, min_words: null }} /></div>
        : <button className="mt-3 text-sm font-medium text-navy-600 hover:underline" onClick={() => setAdding(true)}>+ {t("Асуулт нэмэх", "Add question")}</button>}
    </Section>
  );
}

function defaultOptions(type: string): Opt[] {
  if (type === "true_false_not_given") return [{ key: "a", text: "True" }, { key: "b", text: "False" }, { key: "c", text: "Not Given" }];
  if (type === "yes_no_not_given") return [{ key: "a", text: "Yes" }, { key: "b", text: "No" }, { key: "c", text: "Not Given" }];
  return [{ key: "a", text: "" }, { key: "b", text: "" }];
}

function QuestionEditor({ n, q, exerciseId, reload, onCancel }: { n: number; q: Q; exerciseId: string; reload: () => void; onCancel?: () => void }) {
  const { mn, t } = useMn();
  const [f, setF] = useState(q);
  const [accepted, setAccepted] = useState((q.correct_answer?.accepted ?? []).join("\n"));
  const [open, setOpen] = useState(!q.id);
  const [msg, setMsg] = useState<Msg>(null);
  const keyed = KEYED.includes(f.question_type), isOpen = OPEN.includes(f.question_type);
  const opts = f.options ?? [];
  const setType = (type: string) => setF({ ...f, question_type: type, ...(KEYED.includes(type) && !KEYED.includes(f.question_type) || type.endsWith("not_given") ? { options: defaultOptions(type), correct_answer: { key: "a" } } : {}) });

  async function save(ev: React.FormEvent) {
    ev.preventDefault();
    const body = {
      question_type: f.question_type, prompt: f.prompt, prompt_mn: f.prompt_mn || null, explanation_en: f.explanation_en || null,
      explanation_mn: f.explanation_mn || null, grammar_tag: f.grammar_tag || null, difficulty: f.difficulty,
      ...(keyed ? { options: opts, correct_answer: f.correct_answer } : {}),
      ...(!keyed && !isOpen ? { correct_answer: { accepted: accepted.split("\n").map((x) => x.trim()).filter(Boolean) } } : {}),
      ...(isOpen ? { min_words: f.min_words ?? 0 } : {}),
    };
    try {
      if (q.id) await api.patch(`/admin/content/questions/${q.id}`, body); else await api.post(`/admin/content/exercises/${exerciseId}/questions`, body);
      setMsg({ kind: "ok", text: t("Хадгаллаа", "Saved") }); if (!q.id) reload(); else setOpen(false);
    } catch (err) { setMsg({ kind: "error", text: errText(err, mn) }); }
  }
  async function remove() {
    try { await api.del(`/admin/content/questions/${q.id}`); reload(); } catch (err) { setMsg({ kind: "error", text: errText(err, mn) }); }
  }
  if (!open) return (
    <div className="flex items-center justify-between gap-3 rounded-xl border border-slate-200 px-3 py-2 text-sm">
      <span className="min-w-0 truncate"><span className="mr-2 text-xs font-semibold text-slate-500">{n}.</span>{f.prompt}
        <span className="ml-2 text-xs text-slate-500">{f.question_type}</span>{q.answered && <span className="ml-2"><Badge tone="amber">{t("Хариулсан", "Answered")}</Badge></span>}</span>
      <button className="btn-outline shrink-0 text-xs" onClick={() => setOpen(true)}>{t("Засах", "Edit")}</button>
    </div>
  );
  return (
    <form onSubmit={save} className="space-y-3 rounded-xl border border-navy-200 bg-navy-50/40 p-3 text-sm">
      <div className="flex flex-wrap items-center gap-2">
        <span className="text-xs font-semibold text-slate-500">{n}.</span>
        <select className="input w-auto text-sm" value={f.question_type} onChange={(e) => setType(e.target.value)} aria-label={t("Асуултын төрөл", "Question type")}>{Q_TYPES.map((x) => <option key={x}>{x}</option>)}</select>
        <label className="flex items-center gap-1 text-xs text-slate-600">{t("Хүндрэл", "Difficulty")}
          <input type="number" min={1} max={5} className="input w-16 text-sm" value={f.difficulty} onChange={(e) => setF({ ...f, difficulty: Number(e.target.value) })} /></label>
        <input className="input w-36 text-sm" placeholder={t("Дүрмийн шошго", "Grammar tag")} value={f.grammar_tag ?? ""} onChange={(e) => setF({ ...f, grammar_tag: e.target.value })} aria-label={t("Дүрмийн шошго", "Grammar tag")} />
      </div>
      <div className="grid gap-2 sm:grid-cols-2">
        <textarea required rows={2} className="input" placeholder={t("Асуулт (англи)", "Question")} value={f.prompt} onChange={(e) => setF({ ...f, prompt: e.target.value })} aria-label={t("Асуулт", "Question")} />
        <textarea rows={2} className="input" placeholder={t("Монгол тайлбар (заавал биш)", "Mongolian hint (optional)")} value={f.prompt_mn ?? ""} onChange={(e) => setF({ ...f, prompt_mn: e.target.value })} aria-label={t("Монгол тайлбар", "Mongolian hint")} />
      </div>
      {keyed && (
        <fieldset className="space-y-2">
          <legend className="mb-1 text-xs font-semibold text-slate-600">{t("Сонголтууд — зөв хариултыг тэмдэглэнэ үү", "Options — mark the correct one")}</legend>
          {opts.map((o, i) => (
            <div key={i} className="flex items-center gap-2">
              <input type="radio" name={`c-${q.id ?? "new"}`} checked={f.correct_answer?.key === o.key} onChange={() => setF({ ...f, correct_answer: { key: o.key } })} aria-label={t(`${o.key} зөв`, `${o.key} is correct`)} />
              <span className="w-5 font-mono text-xs">{o.key}</span>
              <input required className="input text-sm" value={o.text} onChange={(e) => setF({ ...f, options: opts.map((x, j) => (j === i ? { ...x, text: e.target.value } : x)) })} aria-label={t(`Сонголт ${o.key}`, `Option ${o.key}`)} />
              {opts.length > 2 && <button type="button" className="btn-outline text-xs" onClick={() => setF({ ...f, options: opts.filter((_, j) => j !== i) })} aria-label={t("Хасах", "Remove")}>×</button>}
            </div>
          ))}
          {opts.length < 8 && <button type="button" className="text-xs font-medium text-navy-600 hover:underline"
            onClick={() => setF({ ...f, options: [...opts, { key: "abcdefgh".split("").find((k) => !opts.some((o) => o.key === k)) ?? "x", text: "" }] })}>+ {t("Сонголт", "Option")}</button>}
        </fieldset>
      )}
      {!keyed && !isOpen && (
        <div><label className="label" htmlFor={`acc-${q.id ?? "new"}`}>{t("Зөв хариултууд (мөр бүрт нэг)", "Accepted answers (one per line)")}</label>
          <textarea id={`acc-${q.id ?? "new"}`} rows={2} className="input" value={accepted} onChange={(e) => setAccepted(e.target.value)} /></div>
      )}
      {isOpen && (
        <div><label className="label" htmlFor={`mw-${q.id ?? "new"}`}>{t("Хамгийн бага үгийн тоо", "Minimum words")}</label>
          <input id={`mw-${q.id ?? "new"}`} type="number" min={0} max={1000} className="input w-32" value={f.min_words ?? 0} onChange={(e) => setF({ ...f, min_words: Number(e.target.value) })} /></div>
      )}
      <div className="grid gap-2 sm:grid-cols-2">
        <textarea rows={2} className="input" placeholder={t("Тайлбар (англи)", "Explanation")} value={f.explanation_en ?? ""} onChange={(e) => setF({ ...f, explanation_en: e.target.value })} aria-label={t("Тайлбар", "Explanation")} />
        <textarea rows={2} className="input" placeholder={t("Тайлбар (монгол)", "Explanation (Mongolian)")} value={f.explanation_mn ?? ""} onChange={(e) => setF({ ...f, explanation_mn: e.target.value })} aria-label={t("Монгол тайлбар", "Mongolian explanation")} />
      </div>
      <div className="flex flex-wrap items-center gap-2">
        <button className="btn-primary text-sm">{t("Асуулт хадгалах", "Save question")}</button>
        <button type="button" className="btn-outline text-sm" onClick={() => (onCancel ? onCancel() : setOpen(false))}>{t("Болих", "Cancel")}</button>
        {q.id && <button type="button" className="btn-outline text-sm text-red-700" onClick={remove}>{t("Устгах", "Delete")}</button>}
        {msg && <Notice kind={msg.kind}>{msg.text}</Notice>}
      </div>
    </form>
  );
}

function AddExercise({ lessonId, reload }: { lessonId: string; reload: () => void }) {
  const { mn, t } = useMn();
  const [f, setF] = useState<{ title: string; exercise_type: string; skill: string } | null>(null);
  const [err, setErr] = useState<string | null>(null);
  if (!f) return <button className="btn-outline" onClick={() => setF({ title: "", exercise_type: "multiple_choice", skill: "grammar" })}>+ {t("Дасгал нэмэх", "Add exercise")}</button>;
  return (
    <form className="card flex flex-col gap-2 p-4 sm:flex-row" onSubmit={async (e) => {
      e.preventDefault();
      try { await api.post(`/admin/content/lessons/${lessonId}/exercises`, f); setF(null); reload(); } catch (x) { setErr(errText(x, mn)); }
    }}>
      <input className="input" required minLength={2} placeholder={t("Дасгалын нэр", "Exercise title")} value={f.title} onChange={(e) => setF({ ...f, title: e.target.value })} aria-label={t("Дасгалын нэр", "Exercise title")} />
      <select className="input sm:w-52" value={f.exercise_type} onChange={(e) => setF({ ...f, exercise_type: e.target.value })} aria-label={t("Төрөл", "Type")}>{EX_TYPES.map((x) => <option key={x}>{x}</option>)}</select>
      <select className="input sm:w-36" value={f.skill} onChange={(e) => setF({ ...f, skill: e.target.value })} aria-label={t("Ур чадвар", "Skill")}>{SKILLS.map((x) => <option key={x}>{x}</option>)}</select>
      <button className="btn-primary text-sm">{t("Нэмэх", "Add")}</button>
      {err && <Notice kind="error">{err}</Notice>}
    </form>
  );
}
