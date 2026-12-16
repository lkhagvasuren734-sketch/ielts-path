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
        <filter id={id} x="-5%" y="-5%" width="110%" height="110%">
          <feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="3" seed="4" result="n" />
          <feDisplacementMap in="SourceGraphic" in2="n" scale="2.6" />
        </filter>
        <filter id={`${id}-grain`}>
          <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="7" />
          <feColorMatrix values="0 0 0 0 0.3  0 0 0 0 0.28  0 0 0 0 0.25  0 0 0 0.2 0" />
        </filter>
      </defs>
      <rect width="400" height="260" fill="#f6f0e4" />
      <g filter={`url(#${id})`}>
        {stages.map((s, i) => (
          <g key={i} style={{ opacity: i === active ? 1 : 0, transformOrigin: "200px 130px", transform: i === active ? "scale(1)" : i < active ? "scale(1.12)" : "scale(0.94)", transition: "opacity 900ms ease, transform 1400ms ease" }}>{s}</g>
        ))}
      </g>
      <rect width="400" height="260" filter={`url(#${id}-grain)`} opacity="0.5" />
    </svg>
  );
}
