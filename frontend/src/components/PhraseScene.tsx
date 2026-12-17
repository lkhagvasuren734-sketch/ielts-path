"use client";

import { useState } from "react";
import { SCENES } from "./PhraseArt";

/** One topic = a short story of 3-4 pencil pictures. `progress` (0..1) says how far through the sentences we are, so the
 * picture changes from the outside to the inside and then to the action while the cards move on. The pictures dissolve
 * into each other and slowly zoom in. */
export function PhraseScene({ scene, progress = 0, pic, pictures, className = "" }: { scene: string; progress?: number; pic?: number; pictures?: number; className?: string }) {
  const stages = SCENES[scene] ?? SCENES.shop;
  // Each sentence has its own picture (pic of pictures): /practical/v2/<scene>-<n>.webp. Until that picture exists we show the
  // older 3-picture set (/practical/<scene>-<n>.webp) and finally the drawings.
  const old = scene === "kids" ? 4 : 3;
  const n = pictures && pictures > 0 ? pictures : old;
  const active = pic != null ? Math.min(n - 1, Math.max(0, pic)) : Math.min(n - 1, Math.floor(progress * n));
  const oldActive = Math.min(old - 1, Math.floor((active / n) * old));
  const svgActive = Math.min(stages.length - 1, Math.floor((active / n) * stages.length));
  const id = `pc-${scene}`;
  // Real pictures win over the drawings: put /practical/<scene>-<n>.webp in the public folder (n = 1, 2, 3 ...).
  const [loaded, setLoaded] = useState<Record<string, boolean>>({});
  const urls = [`/practical/v2/${scene}-${active + 1}.webp`, `/practical/${scene}-${oldActive + 1}.webp`];
  const next = active + 1 < n ? `/practical/v2/${scene}-${active + 2}.webp` : null;
  // The drawings only appear when no picture exists, so the page never flashes a different picture first.
  const noPicture = urls.every((u) => loaded[u] === false);
  const shown = loaded[urls[0]] ? urls[0] : loaded[urls[1]] ? urls[1] : null;
  return (
    <div className={`overflow-hidden bg-[#fbe9c6] ${className}`} aria-hidden="true">
    <svg viewBox="0 0 400 260" preserveAspectRatio="xMidYMid slice" className="absolute inset-0 h-full w-full transition-opacity duration-500" style={{ opacity: noPicture ? 1 : 0 }}>
      <defs>
        <filter id={id} x="-5%" y="-5%" width="110%" height="110%" colorInterpolationFilters="sRGB">
          <feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="3" result="w" />
          <feDisplacementMap in="SourceGraphic" in2="w" scale="6" result="d" />
          <feGaussianBlur in="d" stdDeviation="0.7" result="b" />
          <feTurbulence type="fractalNoise" baseFrequency="0.06 0.12" numOctaves="3" seed="8" result="bt" />
          <feDiffuseLighting in="bt" lightingColor="#ffffff" surfaceScale="2" diffuseConstant="1" result="lit"><feDistantLight azimuth="235" elevation="60" /></feDiffuseLighting>
          <feComposite in="b" in2="lit" operator="arithmetic" k1="1" k2="0" k3="0" k4="0" result="rel" />
          <feComposite in="rel" in2="b" operator="in" />
        </filter>
        <pattern id={`${id}-weave`} width="3" height="3" patternUnits="userSpaceOnUse">
          <path d="M0 .5H3M.5 0V3" stroke="#6b4a1a" strokeOpacity=".07" strokeWidth=".7" />
        </pattern>
      </defs>
      <rect width="400" height="260" fill="#fbe9c6" />
      <g filter={`url(#${id})`}>
        {stages.map((s, i) => (
          <g key={i} style={{ opacity: i === svgActive ? 1 : 0, transformOrigin: "200px 130px", transform: i === svgActive ? "scale(1)" : i < svgActive ? "scale(1.12)" : "scale(0.94)", transition: "opacity 900ms ease, transform 1400ms ease" }}>{s}</g>
        ))}
      </g>
      <rect width="400" height="260" fill={`url(#${id}-weave)`} />
      <rect width="400" height="260" fill="#ffb347" opacity="0.10" style={{ mixBlendMode: "multiply" }} />
    </svg>
    {[...urls, ...(next ? [next] : [])].map((u) => (
      // eslint-disable-next-line @next/next/no-img-element
      <img key={u} src={u} alt="" onLoad={() => setLoaded((l) => ({ ...l, [u]: true }))} onError={() => setLoaded((l) => ({ ...l, [u]: false }))}
        className="absolute inset-0 h-full w-full object-cover transition-opacity duration-700" style={{ opacity: u === shown ? 1 : 0 }} />
    ))}
    </div>
  );
}
