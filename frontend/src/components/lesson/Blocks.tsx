"use client";

import { useId, useState } from "react";
import type { ContentBlock } from "@/lib/types";
import { useI18n } from "@/lib/i18n";
import { BarChart, LineChart, ProcessDiagram } from "./LineChart";

function MnToggle({ en, mn }: { en?: string | null; mn?: string | null }) {
  const { lang } = useI18n();
  const [showMn, setShowMn] = useState(lang === "mn");
  const translationId = useId();
  return (
    <div>
      {en && <p className="whitespace-pre-line leading-relaxed text-slate-800">{en}</p>}
      {mn && (
        <div className="mt-2">
          <button type="button" onClick={() => setShowMn(!showMn)} aria-expanded={showMn} aria-controls={translationId} className="-my-1 py-2 text-xs font-semibold text-sage-700 hover:underline">
            {showMn ? "Монгол тайлбар нуух" : "Монгол тайлбар харах"}
          </button>
          {showMn && <p id={translationId} className="mt-1.5 whitespace-pre-line rounded-lg bg-sage-50 px-3 py-2 text-sm leading-relaxed text-sage-700" lang="mn">{mn}</p>}
        </div>
      )}
    </div>
  );
}

export function BlockView({ b }: { b: ContentBlock }) {
  const items = (b.data?.items ?? []) as Record<string, string>[];
  if (b.data?.collapsed) {
    // a model answer: closed until the student opens it
    return (
      <details className="card p-5">
        <summary className="cursor-pointer text-lg font-semibold text-navy-900">{b.heading}</summary>
        <p className="mt-3 whitespace-pre-line leading-relaxed text-slate-800">{b.body_en}</p>
        {typeof b.data?.v5_review_en === "string" && (
          <div className="mt-4 border-t border-slate-200 pt-4">
            <h4 className="mb-2 font-semibold text-navy-900">Learn from this answer</h4>
            <MnToggle en={b.data.v5_review_en} mn={typeof b.data.v5_review_mn === "string" ? b.data.v5_review_mn : null} />
          </div>
        )}
      </details>
    );
  }
  if (b.heading === "Warm-up" && b.block_type === "task_prompt") {
    return (
      <section className="rounded-2xl border border-navy-100 bg-white p-5 sm:p-6">
        <h3 className="mb-3 text-lg font-semibold text-navy-900">{b.heading}</h3>
        <MnToggle en={b.body_en} mn={b.body_mn} />
      </section>
    );
  }
  switch (b.block_type) {
    case "rule":
    case "text":
      return (
        <section className="card p-5">
          {b.heading && <h3 className="mb-2 text-lg font-semibold text-navy-900">{b.heading}</h3>}
          <MnToggle en={b.body_en} mn={b.body_mn} />
        </section>
      );
    case "example":
      return (
        <section className="card p-5">
          <h3 className="mb-3 text-lg font-semibold text-navy-900">{b.heading ?? "Examples"}</h3>
          {b.body_en && <p className="whitespace-pre-line rounded-xl bg-slate-50 p-4 leading-relaxed text-slate-800">{b.body_en}</p>}
          <ul className="space-y-2">
            {items.map((it, i) => (
              <li key={i} className="rounded-xl bg-navy-50/60 px-4 py-2.5">
                <p className="font-medium text-navy-900">{it.en}</p>
                {it.mn && <p className="text-sm text-slate-500" lang="mn">{it.mn}</p>}
              </li>
            ))}
          </ul>
        </section>
      );
    case "common_mistake":
      return (
        <section className="card p-5">
          <h3 className="mb-3 text-lg font-semibold text-navy-900">{b.heading ?? "Common mistakes"}</h3>
          <ul className="space-y-3">
            {items.map((it, i) => (
              <li key={i} className="rounded-xl border border-slate-100 p-3">
                <p className="text-red-700"><span aria-hidden>✗ </span><s>{it.wrong}</s></p>
                <p className="text-sage-700"><span aria-hidden>✓ </span>{it.right}</p>
                <p className="mt-1 text-sm text-slate-600">{it.why_en}</p>
                {it.why_mn && <p className="text-sm text-slate-500" lang="mn">{it.why_mn}</p>}
              </li>
            ))}
          </ul>
        </section>
      );
    case "tip":
      return (
        <section className="rounded-[var(--radius-card)] border border-amber-200 bg-amber-soft p-5">
          <h3 className="mb-1 text-sm font-semibold uppercase tracking-wide text-amber-800">{b.heading ?? "Tip"}</h3>
          <MnToggle en={b.body_en} mn={b.body_mn} />
        </section>
      );
    case "task_prompt":
    case "cue_card":
      return (
        <section className="card border-l-4 border-l-navy-700 p-5">
          <h3 className="mb-2 text-sm font-semibold uppercase tracking-wide text-navy-700">{b.heading}</h3>
          <p className="whitespace-pre-line leading-relaxed text-slate-800">{b.body_en}</p>
          {b.body_mn && <p className="mt-2 text-sm text-slate-500" lang="mn">{b.body_mn}</p>}
        </section>
      );
    case "vocabulary_list": {
      const words = (b.data?.items ?? []) as string[];
      return (
        <section className="card p-5">
          <h3 className="mb-3 text-lg font-semibold text-navy-900">{b.heading}</h3>
          <div className="flex flex-wrap gap-2">{words.map((w) => <span key={w} className="chip bg-violet-50 text-violet-700">{w}</span>)}</div>
        </section>
      );
    }
    case "image": {
      const chart = b.data?.chart as { type?: string; years?: number[]; categories?: string[]; series: Record<string, number[]> } | undefined;
      const process = b.data?.process as { steps: string[] } | undefined;
      return (
        <section className="card p-5">
          <h3 className="mb-2 text-lg font-semibold text-navy-900">{b.heading}</h3>
          {chart?.type === "bar" && chart.categories ? (
            <BarChart categories={chart.categories} series={chart.series} title={b.body_en ?? ""} />
          ) : chart?.years ? (
            <LineChart years={chart.years} series={chart.series} title={b.body_en ?? ""} />
          ) : process ? (
            <ProcessDiagram steps={process.steps} />
          ) : (
            b.media_url && (
              // eslint-disable-next-line @next/next/no-img-element
              <img src={b.media_url} alt={b.body_en ?? ""} className="rounded-xl" />
            )
          )}
          {b.body_en && <p className="mt-3 text-sm text-slate-600">{b.body_en}</p>}
        </section>
      );
    }
    case "audio":
      return b.media_url ? <audio controls src={b.media_url} className="w-full" /> : null;
    default:
      return null;
  }
}
