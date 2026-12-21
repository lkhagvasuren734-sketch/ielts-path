"use client";

import { useEffect, useRef, useState } from "react";

export type Mark = { s: number; e: number; note?: string };

function offsetIn(root: HTMLElement, node: Node, off: number) {
  const r = document.createRange();
  r.selectNodeContents(root);
  r.setEnd(node, off);
  return r.toString().length;
}

type Menu = { x: number; y: number; sel?: { s: number; e: number }; mark?: number };

/**
 * Text the candidate can highlight and annotate, as in the computer test: select words, right-click, then
 * choose Highlight or Notes. Right-click a highlight to add a note or clear it.
 */
export function HighlightText({ text, marks, onChange, className }: { text: string; marks: Mark[]; onChange: (m: Mark[]) => void; className?: string }) {
  const root = useRef<HTMLDivElement>(null);
  const [menu, setMenu] = useState<Menu | null>(null);
  const [noteOpen, setNoteOpen] = useState<{ i: number; x: number; y: number } | null>(null);

  useEffect(() => {
    if (!menu) return;
    const close = () => setMenu(null);
    window.addEventListener("pointerdown", close);
    window.addEventListener("scroll", close, true);
    window.addEventListener("keydown", close);
    return () => { window.removeEventListener("pointerdown", close); window.removeEventListener("scroll", close, true); window.removeEventListener("keydown", close); };
  }, [menu]);

  function selection(): { s: number; e: number } | undefined {
    const sel = window.getSelection();
    const el = root.current;
    if (!sel || sel.isCollapsed || !el || sel.rangeCount === 0) return;
    const r = sel.getRangeAt(0);
    if (!el.contains(r.startContainer) || !el.contains(r.endContainer)) return;
    const s = offsetIn(el, r.startContainer, r.startOffset), e = offsetIn(el, r.endContainer, r.endOffset);
    return e > s ? { s, e } : undefined;
  }

  function onContext(ev: React.MouseEvent) {
    const sel = selection();
    const markEl = (ev.target as HTMLElement).closest("[data-mark]");
    if (!sel && !markEl) return;
    ev.preventDefault();
    setMenu({ x: ev.clientX, y: ev.clientY, sel, mark: markEl ? Number(markEl.getAttribute("data-mark")) : undefined });
  }

  function add(sel: { s: number; e: number }, withNote: boolean, x: number, y: number) {
    let s = sel.s, e = sel.e, note: string | undefined;
    const keep: Mark[] = [];
    for (const m of marks) {
      if (m.e < s || m.s > e) keep.push(m);
      else { s = Math.min(s, m.s); e = Math.max(e, m.e); note = [note, m.note].filter(Boolean).join("\n") || undefined; }
    }
    const next = [...keep, { s, e, note: withNote ? note ?? "" : note }].sort((a, b) => a.s - b.s);
    onChange(next);
    window.getSelection()?.removeAllRanges();
    if (withNote) setNoteOpen({ i: next.findIndex((m) => m.s === s), x, y });
  }

  // cut the text at every highlight boundary
  const pieces: { t: string; i: number | null }[] = [];
  let at = 0;
  marks.forEach((m, i) => {
    if (m.s > at) pieces.push({ t: text.slice(at, m.s), i: null });
    pieces.push({ t: text.slice(Math.max(m.s, at), m.e), i });
    at = Math.max(at, m.e);
  });
  if (at < text.length) pieces.push({ t: text.slice(at), i: null });

  const note = noteOpen ? marks[noteOpen.i] : null;
  return (
    <>
      <div ref={root} className={className} onContextMenu={onContext}>
        {pieces.map((p, k) => p.i === null ? <span key={k}>{p.t}</span> : (
          <mark key={k} data-mark={p.i} className={`cd-mark ${marks[p.i].note !== undefined ? "cd-mark-note" : ""}`}
            onClick={(e) => marks[p.i!].note !== undefined && setNoteOpen({ i: p.i!, x: e.clientX, y: e.clientY })}>{p.t}</mark>
        ))}
      </div>
      {menu && (
        <div role="menu" className="fixed z-[90] min-w-[9rem] overflow-hidden rounded-[3px] border border-[#9aa3ad] bg-[#eef0f3] py-1 text-[14px] text-[#1a1a1a] shadow-lg"
          style={{ left: menu.x, top: menu.y }} onPointerDown={(e) => e.stopPropagation()}>
          {menu.sel && <>
            <MenuItem icon="🖍" label="Highlight" onClick={() => { add(menu.sel!, false, menu.x, menu.y); setMenu(null); }} />
            <MenuItem icon="🗒" label="Notes" onClick={() => { add(menu.sel!, true, menu.x, menu.y); setMenu(null); }} />
          </>}
          {!menu.sel && menu.mark !== undefined && <>
            <MenuItem icon="🗒" label="Notes" onClick={() => {
              const i = menu.mark!;
              if (marks[i].note === undefined) onChange(marks.map((m, j) => (j === i ? { ...m, note: "" } : m)));
              setNoteOpen({ i, x: menu.x, y: menu.y }); setMenu(null);
            }} />
            <MenuItem icon="✕" label="Clear" onClick={() => { onChange(marks.filter((_, j) => j !== menu.mark)); setMenu(null); }} />
            <MenuItem icon="✕" label="Clear all" onClick={() => { onChange([]); setMenu(null); }} />
          </>}
        </div>
      )}
      {noteOpen && note && (
        <div className="fixed z-[85] flex w-[17rem] flex-col border border-[#c9a800] bg-[#fff59d] text-[14px] text-[#1a1a1a] shadow-xl"
          style={{ left: Math.min(noteOpen.x, (typeof window !== "undefined" ? window.innerWidth : 1200) - 290), top: Math.min(noteOpen.y + 12, (typeof window !== "undefined" ? window.innerHeight : 800) - 230) }}>
          <div className="flex items-center justify-between bg-[#e6c200] px-2 py-1">
            <span className="truncate text-[12px] font-semibold">“{text.slice(note.s, Math.min(note.e, note.s + 28))}{note.e - note.s > 28 ? "…" : ""}”</span>
            <button type="button" aria-label="Close note" className="ml-2 h-5 w-5 rounded-[2px] border border-[#a33] bg-[#fbe9e9] text-[12px] leading-none text-[#a33]" onClick={() => setNoteOpen(null)}>✕</button>
          </div>
          <textarea autoFocus className="h-40 resize-none bg-transparent p-2 outline-none" value={note.note ?? ""} placeholder="Type your note"
            onChange={(e) => onChange(marks.map((m, j) => (j === noteOpen.i ? { ...m, note: e.target.value } : m)))} />
        </div>
      )}
    </>
  );
}

function MenuItem({ icon, label, onClick }: { icon: string; label: string; onClick: () => void }) {
  return (
    <button type="button" role="menuitem" onClick={onClick} className="flex w-full items-center gap-2 px-3 py-1.5 text-left hover:bg-[#d4dbe4]">
      <span aria-hidden className="w-4 text-center">{icon}</span>{label}
    </button>
  );
}
