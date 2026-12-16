"use client";

import { SCENES } from "./PhraseArt";

/** One topic = a short story of 3-4 pencil pictures. `progress` (0..1) says how far through the sentences we are, so the
 * picture changes from the outside to the inside and then to the action while the cards move on. The pictures dissolve
 * into each other and slowly zoom in. */
export function PhraseScene({ scene, progress = 0, className = "" }: { scene: string; progress?: number; className?: string }) {
  const stages = SCENES[scene] ?? SCENES.shop;
  const active = Math.min(stages.length - 1, Math.floor(progress * stages.length));
  const id = `pc-${scene}`;
  return (
    <svg viewBox="0 0 400 260" preserveAspectRatio="xMidYMid slice" className={className} aria-hidden="true">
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
          <g key={i} style={{ opacity: i === active ? 1 : 0, transformOrigin: "200px 130px", transform: i === active ? "scale(1)" : i < active ? "scale(1.12)" : "scale(0.94)", transition: "opacity 900ms ease, transform 1400ms ease" }}>{s}</g>
        ))}
      </g>
      <rect width="400" height="260" fill={`url(#${id}-weave)`} />
      <rect width="400" height="260" fill="#ffb347" opacity="0.10" style={{ mixBlendMode: "multiply" }} />
    </svg>
  );
}
