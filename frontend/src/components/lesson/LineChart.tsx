const COLORS = ["#1b2d54", "#2a9866", "#c2410c", "#7c3aed"];

/** Minimal accessible SVG line chart for IELTS Task 1 prompts. */
export function LineChart({ years, series, title }: { years: number[]; series: Record<string, number[]>; title: string }) {
  const W = 560, H = 280, pad = { l: 40, r: 16, t: 16, b: 36 };
  const max = 100;
  const x = (i: number) => pad.l + (i * (W - pad.l - pad.r)) / (years.length - 1);
  const y = (v: number) => pad.t + (1 - v / max) * (H - pad.t - pad.b);
  return (
    <figure>
      <svg viewBox={`0 0 ${W} ${H}`} className="w-full" role="img" aria-label={title}>
        {[0, 25, 50, 75, 100].map((v) => (
          <g key={v}>
            <line x1={pad.l} x2={W - pad.r} y1={y(v)} y2={y(v)} stroke="#e2e8f0" />
            <text x={pad.l - 8} y={y(v) + 4} textAnchor="end" fontSize="11" fill="#64748b">{v}%</text>
          </g>
        ))}
        {years.map((yr, i) => <text key={yr} x={x(i)} y={H - 12} textAnchor="middle" fontSize="11" fill="#64748b">{yr}</text>)}
        {Object.entries(series).map(([name, vals], si) => (
          <g key={name}>
            <polyline fill="none" stroke={COLORS[si % COLORS.length]} strokeWidth="2.5" points={vals.map((v, i) => `${x(i)},${y(v)}`).join(" ")} />
            {vals.map((v, i) => <circle key={i} cx={x(i)} cy={y(v)} r="3.5" fill={COLORS[si % COLORS.length]} />)}
          </g>
        ))}
      </svg>
      <figcaption className="mt-2 flex flex-wrap gap-4 text-xs text-slate-600">
        {Object.keys(series).map((n, i) => (
          <span key={n} className="flex items-center gap-1.5"><span className="h-2.5 w-2.5 rounded-full" style={{ background: COLORS[i % COLORS.length] }} />{n}</span>
        ))}
      </figcaption>
    </figure>
  );
}

/** Grouped bar chart (percentages) for IELTS Task 1 prompts. */
export function BarChart({ categories, series, title }: { categories: string[]; series: Record<string, number[]>; title: string }) {
  const W = 560, H = 280, pad = { l: 40, r: 16, t: 16, b: 36 };
  const names = Object.keys(series);
  const max = Math.max(50, Math.ceil(Math.max(...names.flatMap((n) => series[n])) / 10) * 10);
  const groupW = (W - pad.l - pad.r) / categories.length;
  const barW = Math.min(36, (groupW * 0.7) / names.length);
  const y = (v: number) => pad.t + (1 - v / max) * (H - pad.t - pad.b);
  const ticks = [0, 0.25, 0.5, 0.75, 1].map((f) => Math.round(f * max));
  return (
    <figure>
      <svg viewBox={`0 0 ${W} ${H}`} className="w-full" role="img" aria-label={title}>
        {ticks.map((v) => (
          <g key={v}>
            <line x1={pad.l} x2={W - pad.r} y1={y(v)} y2={y(v)} stroke="#e2e8f0" />
            <text x={pad.l - 8} y={y(v) + 4} textAnchor="end" fontSize="11" fill="#64748b">{v}%</text>
          </g>
        ))}
        {categories.map((c, ci) => {
          const gx = pad.l + ci * groupW + (groupW - barW * names.length) / 2;
          return (
            <g key={c}>
              {names.map((n, si) => (
                <rect key={n} x={gx + si * barW} y={y(series[n][ci])} width={barW - 2} height={y(0) - y(series[n][ci])}
                  rx="3" fill={COLORS[si % COLORS.length]}><title>{`${n}, ${c}: ${series[n][ci]}%`}</title></rect>
              ))}
              <text x={pad.l + ci * groupW + groupW / 2} y={H - 12} textAnchor="middle" fontSize="11" fill="#64748b">{c}</text>
            </g>
          );
        })}
      </svg>
      <figcaption className="mt-2 flex flex-wrap gap-4 text-xs text-slate-600">
        {names.map((n, i) => (
          <span key={n} className="flex items-center gap-1.5"><span className="h-2.5 w-2.5 rounded-sm" style={{ background: COLORS[i % COLORS.length] }} />{n}</span>
        ))}
      </figcaption>
    </figure>
  );
}

/** Numbered process diagram for IELTS Task 1 process questions. */
export function ProcessDiagram({ steps }: { steps: string[] }) {
  return (
    <ol className="grid gap-2 sm:grid-cols-2 lg:grid-cols-3">
      {steps.map((s, i) => (
        <li key={i} className="flex items-start gap-3 rounded-xl bg-navy-50 p-3 text-sm text-navy-900">
          <span className="flex h-7 w-7 shrink-0 items-center justify-center rounded-full bg-navy-800 text-xs font-bold text-white">{i + 1}</span>
          <span>{s}</span>
        </li>
      ))}
    </ol>
  );
}
