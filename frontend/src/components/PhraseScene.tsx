"use client";

/** Pencil-style scenes for the Practical English cards. Everything is drawn with soft graphite and coloured-pencil
 * strokes (rough edges from an SVG turbulence filter) on a warm paper tone, so a photo can replace any scene later
 * by putting /practical/<scene>.jpg in the public folder. */
const G = "#4a4f57";   // graphite
const C = { red: "#c2564b", blue: "#4f7fb0", green: "#5b8f6a", yellow: "#d9a93f", brown: "#8a6a4f", grey: "#9aa3ad" };
const line = { fill: "none", stroke: G, strokeWidth: 2.2, strokeLinecap: "round" as const, strokeLinejoin: "round" as const };
const wash = (c: string) => ({ fill: c, fillOpacity: 0.28, stroke: G, strokeWidth: 2, strokeLinejoin: "round" as const });

const SCENES: Record<string, React.ReactElement> = {
  shop: (<g>
    <rect x="40" y="70" width="320" height="150" {...wash(C.yellow)} />
    {[110, 160].map((y) => <path key={y} d={`M50 ${y}H350`} {...line} />)}
    {[60, 120, 180, 240, 300].map((x, i) => <rect key={x} x={x} y="82" width="34" height="26" {...wash([C.red, C.blue, C.green, C.yellow, C.brown][i])} />)}
    {[70, 130, 190, 250, 310].map((x, i) => <rect key={x} x={x} y="126" width="30" height="30" {...wash([C.green, C.red, C.blue, C.brown, C.yellow][i])} />)}
    <path d="M70 170 h260 l-20 40 h-220 z" {...wash(C.brown)} /><path d="M120 170 v40 M180 170 v40 M240 170 v40 M290 170 v40" {...line} />
  </g>),
  office: (<g>
    <rect x="90" y="70" width="170" height="105" rx="6" {...wash(C.blue)} /><path d="M175 175v28M140 205h70" {...line} />
    <path d="M40 215h320" {...line} /><rect x="60" y="190" width="110" height="24" {...wash(C.brown)} />
    <path d="M290 215v-45l-14-16M290 215v-60l16-18M290 215v-35" {...line} /><ellipse cx="290" cy="150" rx="26" ry="14" {...wash(C.green)} />
    <path d="M110 95h110M110 115h80M110 135h95" {...line} />
  </g>),
  hotel: (<g>
    <rect x="110" y="40" width="180" height="180" {...wash(C.brown)} />
    {[0, 1, 2, 3].map((r) => [0, 1, 2].map((c) => <rect key={`${r}${c}`} x={128 + c * 52} y={55 + r * 38} width="30" height="24" {...wash(C.yellow)} />))}
    <rect x="175" y="165" width="50" height="55" {...wash(C.red)} /><path d="M200 165v55" {...line} />
    <circle cx="60" cy="190" r="10" {...line} /><path d="M70 190h50M105 190v10M115 190v8" {...line} />
  </g>),
  embassy: (<g>
    <path d="M60 210h280M80 210v-90M120 210v-90M160 210v-90M200 210v-90M240 210v-90M280 210v-90M320 210v-90" {...line} />
    <path d="M60 120h280L200 55z" {...wash(C.grey)} /><path d="M200 55V25" {...line} /><path d="M200 25h46v26h-46z" {...wash(C.red)} />
    <rect x="130" y="228" width="140" height="22" rx="3" {...wash(C.blue)} />
  </g>),
  airport: (<g>
    <path d="M40 170h320" {...line} />
    <path d="M110 120c40-22 150-22 190 0l40 12-40 6H120l-24-10z" {...wash(C.grey)} />
    <path d="M200 125l-40-50h22l50 50z M205 140l-45 40h22l50-40z" {...wash(C.blue)} />
    {[150, 180, 210, 240, 270].map((x) => <circle key={x} cx={x} cy="128" r="4" {...line} />)}
    <path d="M300 130l30-22 6 4-20 22z" {...wash(C.red)} />
  </g>),
  taxi: (<g>
    <path d="M40 190h320" {...line} />
    <path d="M70 170c0-26 20-34 40-36l30-34h110l32 34c24 4 38 12 38 36z" {...wash(C.yellow)} />
    <path d="M150 105h48v30h-70zM208 105h46l24 30h-70z" {...wash(C.blue)} />
    <rect x="170" y="84" width="60" height="16" rx="3" {...wash(C.red)} />
    <circle cx="120" cy="178" r="20" {...wash(C.grey)} /><circle cx="290" cy="178" r="20" {...wash(C.grey)} />
  </g>),
  station: (<g>
    <path d="M30 200h340" {...line} /><path d="M50 205v20M350 205v20" {...line} />
    <path d="M60 80h280v110H60z" {...wash(C.green)} />
    {[80, 150, 220, 290].map((x) => <rect key={x} x={x} y="96" width="46" height="40" {...wash(C.blue)} />)}
    <path d="M60 160h280" {...line} /><circle cx="110" cy="198" r="10" {...wash(C.grey)} /><circle cx="290" cy="198" r="10" {...wash(C.grey)} />
    <path d="M30 64h70v10H30z" {...wash(C.red)} />
  </g>),
  plane: (<g>
    <rect x="130" y="50" width="140" height="170" rx="66" {...wash(C.blue)} /><rect x="160" y="80" width="80" height="110" rx="40" {...wash(C.yellow)} />
    <path d="M200 100c-12 20-12 52 0 80c12-28 12-60 0-80z" {...line} /><path d="M150 230h100" {...line} />
    <path d="M60 220c60-10 80-18 90-40" {...line} />
  </g>),
  restaurant: (<g>
    <path d="M50 190h300" {...line} /><path d="M80 190l12 40M320 190l-12 40" {...line} />
    <ellipse cx="200" cy="150" rx="80" ry="22" {...wash(C.grey)} /><ellipse cx="200" cy="146" rx="55" ry="13" {...wash(C.yellow)} />
    <path d="M100 160c0-24 8-46 10-70M300 160c0-24-8-46-10-70" {...line} />
    <path d="M115 100l30 20 30-20" {...line} /><circle cx="300" cy="95" r="16" {...wash(C.red)} />
    <path d="M300 111v40M288 151h24" {...line} />
  </g>),
  school: (<g>
    <rect x="70" y="50" width="260" height="130" rx="4" {...wash(C.green)} /><path d="M90 80h120M90 105h80M90 130h140" stroke="#f3efe6" strokeWidth="2.4" strokeLinecap="round" />
    <path d="M50 190h300" {...line} /><rect x="90" y="196" width="80" height="22" {...wash(C.brown)} /><path d="M100 218v22M160 218v22" {...line} />
    <rect x="240" y="150" width="40" height="30" {...wash(C.red)} /><rect x="244" y="134" width="40" height="16" {...wash(C.blue)} />
  </g>),
};

export function PhraseScene({ scene, className = "" }: { scene: string; className?: string }) {
  const id = `pc-${scene}`;
  return (
    <svg viewBox="0 0 400 260" preserveAspectRatio="xMidYMid slice" className={className} aria-hidden="true">
      <defs>
        <filter id={id} x="-5%" y="-5%" width="110%" height="110%">
          <feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="3" seed="4" result="n" />
          <feDisplacementMap in="SourceGraphic" in2="n" scale="3.2" />
        </filter>
        <filter id={`${id}-grain`}>
          <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="7" />
          <feColorMatrix values="0 0 0 0 0.3  0 0 0 0 0.28  0 0 0 0 0.25  0 0 0 0.22 0" />
        </filter>
      </defs>
      <rect width="400" height="260" fill="#f6f0e4" />
      <g filter={`url(#${id})`}>{SCENES[scene] ?? SCENES.shop}</g>
      <rect width="400" height="260" filter={`url(#${id}-grain)`} opacity="0.55" />
    </svg>
  );
}
