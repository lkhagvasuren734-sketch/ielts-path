"use client";

import { Fragment, useState, type ReactNode } from "react";

export type Q = { n: number; type: string; prompt: string; group?: string; options?: { key: string; text: string }[] };
export type Group = { from: number; to: number; text: string | null; textMn: string | null; questions: Q[] };

/** Split "Questions 1-6: ...  Questions 7-13: ..." into one instruction per range, as the real test shows them. */
function segments(text: string | undefined): { from: number; to: number; text: string }[] {
  if (!text) return [];
  return text.split(/\s*(?=\bQuestions? \d)/).map((s) => s.trim()).filter(Boolean).flatMap((s) => {
    const m = s.match(/^Questions? ([^:]+):\s*([\s\S]*)$/);
    if (!m) return [];
    const nums = (m[1].match(/\d+/g) ?? []).map(Number);
    if (!nums.length) return [];
    return [{ from: Math.min(...nums), to: Math.max(...nums), text: m[2].trim() }];
  });
}

/** Mongolian instructions are written "1-6: ...  7-13: ..."; matched to the English ranges by their first number. */
function segmentsMn(text: string | undefined): Map<number, string> {
  const out = new Map<number, string>();
  if (!text) return out;
  for (const s of text.split(/\s{2,}(?=\d)/)) {
    const m = s.trim().match(/^(\d+)[^:]*:\s*([\s\S]*)$/);
    if (m) out.set(Number(m[1]), m[2].trim());
  }
  return out;
}

export function groupsOf(questions: Q[], instructions?: string, instructionsMn?: string): Group[] {
  const segs = segments(instructions);
  const mn = segmentsMn(instructionsMn);
  const groups: Group[] = [];
  let cur: Group | null = null;
  let curSeg: (typeof segs)[number] | undefined;
  for (const q of questions) {
    const seg = segs.find((s) => q.n >= s.from && q.n <= s.to);
    if (!cur || seg !== curSeg || (!seg && cur.text)) {
      cur = { from: q.n, to: q.n, text: seg?.text ?? null, textMn: seg ? mn.get(seg.from) ?? null : null, questions: [] };
      curSeg = seg;
      groups.push(cur);
    }
    cur.questions.push(q);
    cur.to = q.n;
  }
  if (groups.length === 1 && !groups[0].text && instructions && !segs.length) groups[0].text = instructions;
  return groups;
}

/** Bold the CAPITALISED words of an instruction (ONE WORD ONLY, TRUE, NOT GIVEN...), like the printed and on-screen test. */
export function Emph({ text }: { text: string }) {
  const parts = text.split(/(\b[A-Z]{2,}(?:[\s/]+(?:[A-Z]{2,}|A))*\b)/g);
  return <>{parts.map((p, i) => (i % 2 ? <b key={i}>{p}</b> : <Fragment key={i}>{p}</Fragment>))}</>;
}

type Common = {
  answers: Record<string, string>;
  set: (k: string, v: string) => void;
  focusQ: (n: number) => void;
  current: number;
  listening: boolean;
};

const gapCls = "max-sm:text-[16px] mx-1 inline-block h-[1.9em] w-[9.5em] max-w-full rounded-[3px] border border-[var(--cd-line-strong)] bg-[var(--cd-bg)] px-2 text-center align-middle font-semibold text-[var(--cd-fg)] placeholder:font-bold placeholder:text-[var(--cd-muted)] focus:border-[var(--cd-accent)] focus:outline-none focus:ring-2 focus:ring-[var(--cd-accent-soft)]";

function GapInput({ q, answers, set, focusQ }: Common & { q: Q }) {
  return (
    <input id={`qi-${q.n}`} className={gapCls} value={answers[String(q.n)] ?? ""} placeholder={String(q.n)} aria-label={`Question ${q.n}`}
      onChange={(e) => set(String(q.n), e.target.value)} onFocus={() => focusQ(q.n)}
      autoComplete="off" autoCorrect="off" autoCapitalize="off" spellCheck={false} />
  );
}

/** "Address: 14 ______ Road" with the box drawn where the gap is. */
function GapLine({ q, ...c }: Common & { q: Q }) {
  const bits = q.prompt.split(/_{3,}/);
  if (bits.length === 1) {
    return <span>{q.prompt} <GapInput q={q} {...c} /></span>;
  }
  return <span>{bits.map((b, i) => <Fragment key={i}>{b}{i < bits.length - 1 && (i === 0 ? <GapInput q={q} {...c} /> : null)}</Fragment>)}</span>;
}

const LABEL = /^([^:_]{1,42}):\s+([\s\S]*)$/;

function GapRun({ qs, title, ...c }: Common & { qs: Q[]; title?: string | null }) {
  // Listening forms ("Surname: ____") are drawn as a form with a label column, the way the test shows a booking form.
  const form = c.listening && qs.filter((q) => LABEL.test(q.prompt)).length >= Math.ceil(qs.length * 0.6);
  if (form) {
    return (
      <div className="mx-auto my-3 max-w-[46em] rounded-[10px] border-2 border-[var(--cd-fg)] px-4 py-4 sm:px-6">
        {title && <p className="mb-3 text-center font-bold">{title}</p>}
        <div className="grid gap-x-6 gap-y-0.5 sm:grid-cols-[minmax(8em,auto)_1fr] sm:gap-y-2.5">
          {qs.map((q) => {
            const m = q.prompt.match(LABEL);
            return (
              <div key={q.n} id={`q-${q.n}`} className={`contents ${c.current === q.n ? "[&>*]:bg-[var(--cd-current)]" : ""}`}>
                <span className="pt-2 sm:py-0.5">{m ? m[1] + ":" : ""}</span>
                <span className="py-0.5"><GapLine q={{ ...q, prompt: m ? m[2] : q.prompt }} {...c} /></span>
              </div>
            );
          })}
        </div>
      </div>
    );
  }
  return (
    <div className="my-2 space-y-3">
      {qs.map((q) => (
        <p key={q.n} id={`q-${q.n}`} className={`leading-[2.1] ${c.current === q.n ? "bg-[var(--cd-current)]" : ""}`}>
          {!/_{3,}/.test(q.prompt) && <b className="mr-2">{q.n}</b>}<GapLine q={q} {...c} />
        </p>
      ))}
    </div>
  );
}

function Radio({ checked, onChange, name, label, letter, onFocus }: { checked: boolean; onChange: () => void; name: string; label: ReactNode; letter?: string; onFocus: () => void }) {
  return (
    <label className={`flex cursor-pointer items-start gap-3 rounded-[3px] px-2 py-1.5 hover:bg-[var(--cd-hover)] ${checked ? "bg-[var(--cd-selected)]" : ""}`}>
      <input type="radio" name={name} checked={checked} onChange={onChange} onFocus={onFocus} onClick={() => checked && onChange()}
        className="mt-[0.3em] h-[1em] w-[1em] shrink-0 accent-[var(--cd-accent)]" />
      <span>{letter && <b className="mr-2">{letter}</b>}{label}</span>
    </label>
  );
}

function Choice({ q, answers, set, focusQ, current }: Common & { q: Q }) {
  const v = answers[String(q.n)] ?? "";
  const tf = q.type === "tfng" || q.type === "ynng";
  // bare letters (map or plan labelling): one row of letters, as on the test, not "A  A"
  const bare = !tf && !!q.options?.length && q.options.every((o) => o.text.trim().toUpperCase() === o.key.toUpperCase());
  if (bare) {
    return (
      <div id={`q-${q.n}`} className={`flex flex-wrap items-center gap-x-4 gap-y-1 rounded-[3px] py-1 ${current === q.n ? "bg-[var(--cd-current)]" : ""}`}>
        <p className="min-w-[10em]"><b className="mr-2">{q.n}</b>{q.prompt}</p>
        <div id={`qi-${q.n}`} tabIndex={-1} className="flex flex-wrap gap-1" role="radiogroup" aria-label={`Question ${q.n}`}>
          {q.options!.map((o) => (
            <label key={o.key} className={`flex cursor-pointer items-center gap-1.5 rounded-[3px] px-2 py-1 hover:bg-[var(--cd-hover)] ${v === o.key ? "bg-[var(--cd-selected)]" : ""}`}>
              <input type="radio" name={`q${q.n}`} checked={v === o.key} onFocus={() => focusQ(q.n)}
                onChange={() => { focusQ(q.n); set(String(q.n), o.key); }} onClick={() => v === o.key && set(String(q.n), "")}
                className="h-[1em] w-[1em] accent-[var(--cd-accent)]" />
              <b>{o.key}</b>
            </label>
          ))}
        </div>
      </div>
    );
  }
  return (
    <div id={`q-${q.n}`} className={`space-y-1 rounded-[3px] py-1 ${current === q.n ? "bg-[var(--cd-current)]" : ""}`}>
      <p><b className="mr-2">{q.n}</b>{q.prompt}</p>
      <div id={`qi-${q.n}`} tabIndex={-1} className="ml-6 flex flex-col">
        {q.options?.map((o) => (
          <Radio key={o.key} name={`q${q.n}`} checked={v === o.key} onFocus={() => focusQ(q.n)}
            onChange={() => { focusQ(q.n); set(String(q.n), v === o.key ? "" : o.key); }}
            letter={tf ? undefined : o.key} label={tf ? o.text.toUpperCase() : o.text} />
        ))}
      </div>
    </div>
  );
}

function Multi({ qs, answers, set, focusQ, current }: Common & { qs: Q[] }) {
  const q = qs[0];
  const picked = qs.map((m) => answers[String(m.n)] ?? "").filter(Boolean);
  const toggle = (key: string) => {
    focusQ(q.n);
    const next = picked.includes(key) ? picked.filter((x) => x !== key) : picked.length < qs.length ? [...picked, key] : picked;
    qs.forEach((m, i) => set(String(m.n), next[i] ?? ""));
  };
  return (
    <div id={`q-${q.n}`} className={`space-y-1 rounded-[3px] py-1 ${qs.some((m) => m.n === current) ? "bg-[var(--cd-current)]" : ""}`}>
      {qs.slice(1).map((m) => <span key={m.n} id={`q-${m.n}`} />)}
      <p><b className="mr-2">{q.n}–{qs[qs.length - 1].n}</b>{q.prompt}</p>
      <div id={`qi-${q.n}`} tabIndex={-1} className="ml-6 flex flex-col">
        {q.options?.map((o) => (
          <label key={o.key} className={`flex cursor-pointer items-start gap-3 rounded-[3px] px-2 py-1.5 hover:bg-[var(--cd-hover)] ${picked.includes(o.key) ? "bg-[var(--cd-selected)]" : ""}`}>
            <input type="checkbox" checked={picked.includes(o.key)} onChange={() => toggle(o.key)} className="mt-[0.3em] h-[1em] w-[1em] shrink-0 accent-[var(--cd-accent)]" />
            <span><b className="mr-2">{o.key}</b>{o.text}</span>
          </label>
        ))}
      </div>
    </div>
  );
}

/** Matching with a box of worded options: drag an option onto the numbered slot (or click an option, then a slot). */
function DragMatch({ qs, answers, set, focusQ, current }: Common & { qs: Q[] }) {
  const options = qs[0].options ?? [];
  const [held, setHeld] = useState<string | null>(null);
  const text = (k: string) => options.find((o) => o.key === k)?.text ?? k;
  const drop = (n: number, key: string) => { set(String(n), key); focusQ(n); setHeld(null); };
  const longest = Math.max(...options.map((o) => o.text.length));
  return (
    <div className="my-2 space-y-4">
      <div className="inline-block min-w-[18em] rounded-[3px] border border-[var(--cd-line-strong)] p-3">
        <div className="flex flex-col gap-1.5">
          {options.map((o) => (
            <button key={o.key} type="button" draggable onDragStart={(e) => { e.dataTransfer.setData("text/plain", o.key); setHeld(o.key); }}
              onDragEnd={() => setHeld(null)} onClick={() => setHeld(held === o.key ? null : o.key)}
              className={`flex cursor-grab items-start gap-2 rounded-[3px] border px-2 py-1 text-left active:cursor-grabbing ${held === o.key ? "border-[var(--cd-accent)] bg-[var(--cd-selected)]" : "border-[var(--cd-line)] bg-[var(--cd-bg)] hover:border-[var(--cd-accent)]"}`}>
              <b>{o.key}</b><span>{o.text}</span>
            </button>
          ))}
        </div>
      </div>
      <div className="space-y-2.5">
        {qs.map((q) => {
          const v = answers[String(q.n)] ?? "";
          return (
            <div key={q.n} id={`q-${q.n}`} className={`flex flex-wrap items-center gap-x-3 gap-y-1 rounded-[3px] py-0.5 ${current === q.n ? "bg-[var(--cd-current)]" : ""}`}>
              <span><b className="mr-2">{q.n}</b>{q.prompt}</span>
              <button id={`qi-${q.n}`} type="button" aria-label={`Question ${q.n}${v ? `: ${v}` : ""}`}
                onDragOver={(e) => e.preventDefault()} onDrop={(e) => { e.preventDefault(); drop(q.n, e.dataTransfer.getData("text/plain")); }}
                onClick={() => (held ? drop(q.n, held) : (focusQ(q.n), v && set(String(q.n), "")))}
                title={v ? "Click to remove" : "Drag an answer here"}
                style={{ minWidth: `${Math.min(26, Math.max(9, longest * 0.55))}em` }}
                className={`min-h-[1.9em] rounded-[3px] border px-2 text-left ${v ? "border-[var(--cd-line-strong)] bg-[var(--cd-bg)]" : "border-dashed border-[var(--cd-line-strong)] text-center font-bold text-[var(--cd-muted)]"} ${held ? "ring-2 ring-[var(--cd-accent-soft)]" : ""}`}>
                {v ? <><b className="mr-2">{v}</b>{text(v) !== v ? text(v) : ""}</> : q.n}
              </button>
            </div>
          );
        })}
      </div>
    </div>
  );
}

/** Matching to bare letters (e.g. "Which paragraph contains..."): a drop-down list per question. */
function SelectMatch({ qs, answers, set, focusQ, current }: Common & { qs: Q[] }) {
  return (
    <div className="my-2 space-y-2.5">
      {qs.map((q) => (
        <div key={q.n} id={`q-${q.n}`} className={`flex flex-wrap items-center gap-x-3 gap-y-1 rounded-[3px] py-0.5 ${current === q.n ? "bg-[var(--cd-current)]" : ""}`}>
          <b>{q.n}</b>
          <select id={`qi-${q.n}`} aria-label={`Question ${q.n}`} value={answers[String(q.n)] ?? ""} onFocus={() => focusQ(q.n)}
            onChange={(e) => set(String(q.n), e.target.value)}
            className="h-[1.9em] min-w-[4.5em] rounded-[3px] border border-[var(--cd-line-strong)] bg-[var(--cd-bg)] px-1 font-semibold text-[var(--cd-fg)] focus:border-[var(--cd-accent)] focus:outline-none">
            <option value=""></option>
            {q.options?.map((o) => <option key={o.key} value={o.key}>{o.key}</option>)}
          </select>
          <span className="flex-1">{q.prompt}</span>
        </div>
      ))}
    </div>
  );
}

export function QuestionGroups({ groups, mn, ...c }: Common & { groups: Group[]; mn: boolean }) {
  return (
    <div className="space-y-8">
      {groups.map((g) => {
        // consecutive questions of one type are drawn together (a form, a box of options, a "choose TWO" pair)
        const runs: Q[][] = [];
        for (const q of g.questions) {
          const last = runs[runs.length - 1];
          const same = last && last[0].type === q.type && (q.type !== "multi" || last[0].group === q.group);
          if (same) last.push(q); else runs.push([q]);
        }
        const title = g.text?.match(/Complete the ([a-z -]+?)(?: below)?\./i)?.[1];
        return (
          <section key={`${g.from}-${g.to}`} aria-label={`Questions ${g.from} to ${g.to}`}>
            <h3 className="font-bold">{g.from === g.to ? `Question ${g.from}` : `Questions ${g.from}–${g.to}`}</h3>
            {g.text && <p className="mt-1"><Emph text={g.text} /></p>}
            {mn && g.textMn && <p className="mt-1 text-[0.85em] text-[var(--cd-muted)]">{g.textMn}</p>}
            <div className="mt-3">
              {runs.map((r) => {
                const t = r[0].type;
                const key = r[0].n;
                if (t === "gap_fill" || t === "short") return <GapRun key={key} qs={r} title={title ? title.replace(/^\w/, (x) => x.toUpperCase()) : null} {...c} />;
                if (t === "multi") return <Multi key={key} qs={r} {...c} />;
                if (t === "matching") {
                  const worded = (r[0].options ?? []).some((o) => o.text && o.text.toUpperCase() !== o.key.toUpperCase());
                  return worded ? <DragMatch key={key} qs={r} {...c} /> : <SelectMatch key={key} qs={r} {...c} />;
                }
                return <div key={key} className="space-y-4">{r.map((q) => <Choice key={q.n} q={q} {...c} />)}</div>;
              })}
            </div>
          </section>
        );
      })}
    </div>
  );
}
