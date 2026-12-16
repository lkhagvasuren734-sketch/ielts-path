import type { ReactElement, ReactNode } from "react";

/** Coloured-pencil scenes for the Practical English cards. Every scene is a short story of 3-4 pictures that go from the
 * outside to the inside and then to the action (mall outside → shops → paying). All drawings are own simple SVG on a
 * 400×260 canvas and can be replaced by photos later. */
const G = "#7a4a2b"; // warm brown pencil, soft and slightly transparent (no hard black lines)
export const K = { red: "#e4572e", blue: "#5b9bd5", green: "#7cb342", yellow: "#ffc233", brown: "#b5763f", grey: "#c9b8a6", pink: "#f28aa0",
  teal: "#2a9d8f", purple: "#9b6fd0", cream: "#fbe9c6", sky: "#ffe2a8", wall: "#fbe3bd", floor: "#dd9c5c", orange: "#ff8a3d", skin: "#f6c8a0", white: "#fff6e6", dark: "#8a6a58" };
const o = { stroke: G, strokeOpacity: 0.4, strokeWidth: 1.8, strokeLinejoin: "round" as const, strokeLinecap: "round" as const };
const ln = { fill: "none", ...o };

const R = (x: number, y: number, w: number, h: number, c: string, rx = 5) => <rect x={x} y={y} width={w} height={h} rx={rx} fill={c} fillOpacity={0.9} {...o} />;
const C = (x: number, y: number, r: number, c: string) => <circle cx={x} cy={y} r={r} fill={c} fillOpacity={0.9} {...o} />;
const P = (d: string, c: string) => <path d={d} fill={c} fillOpacity={0.9} {...o} />;
const L = (d: string) => <path d={d} {...ln} />;
const T = (x: number, y: number, s: string, size = 14, c = G) => <text x={x} y={y} fontSize={size} fontWeight="700" fill={c} textAnchor="middle" fontFamily="sans-serif">{s}</text>;

const Out = ({ ground = "#b2cf78" }: { ground?: string }) => (<g>
  <rect width="400" height="175" fill={K.sky} />
  <circle cx="340" cy="40" r="20" fill={K.yellow} stroke="none" />
  <ellipse cx="80" cy="42" rx="34" ry="11" fill="#fff" fillOpacity="0.9" stroke="none" /><ellipse cx="104" cy="36" rx="22" ry="10" fill="#fff" fillOpacity="0.9" stroke="none" />
  <rect y="175" width="400" height="85" fill={ground} />
  <path d="M0 215H400" stroke="#8a9a80" strokeWidth="1.5" fill="none" />
</g>);
const In = ({ wall = K.wall, floor = K.floor }: { wall?: string; floor?: string }) => (<g>
  <rect width="400" height="178" fill={wall} /><rect y="178" width="400" height="82" fill={floor} /><path d="M0 178H400" {...ln} />
</g>);
const Street = () => (<g>
  <rect width="400" height="150" fill={K.sky} /><circle cx="60" cy="36" r="18" fill={K.yellow} stroke="none" />
  <rect y="150" width="400" height="110" fill="#b4a090" /><path d="M0 205H400" stroke="#fbf8f1" strokeWidth="3" strokeDasharray="22 14" fill="none" /><rect y="150" width="400" height="14" fill="#e6d3bd" />
</g>);
const Tree = ({ x, y, s = 1 }: { x: number; y: number; s?: number }) => (<g transform={`translate(${x} ${y}) scale(${s})`}>{R(-5, -34, 10, 34, K.brown)}{C(0, -50, 24, K.green)}{C(-14, -38, 15, "#66b57f")}</g>);
const Person = ({ x, y, c = K.blue, hair = "#4b3426", s = 1, flip = false }: { x: number; y: number; c?: string; hair?: string; s?: number; flip?: boolean }) => (
  <g transform={`translate(${x} ${y}) scale(${flip ? -s : s} ${s})`}>
    <ellipse cx="0" cy="1" rx="20" ry="4" fill="#000" opacity=".12" stroke="none" />{R(-9, -24, 7, 24, K.dark)}{R(2, -24, 7, 24, K.dark)}{R(-12, -56, 24, 36, c, 6)}{R(-17, -54, 6, 24, c, 3)}{R(11, -54, 6, 24, c, 3)}
    {C(0, -68, 11, K.skin)}<circle cx="-4" cy="-68" r="1.4" fill={G} stroke="none" /><circle cx="4" cy="-68" r="1.4" fill={G} stroke="none" /><path d="M-3 -63q3 3 6 0" {...ln} strokeWidth={1.2} />{P("M-11 -70c0-14 22-14 22 0c-6-6-16-6-22 0z", hair)}
  </g>);
const Win = ({ x, y, w = 36, h = 30, c = K.sky }: { x: number; y: number; w?: number; h?: number; c?: string }) => (<g>{R(x, y, w, h, c)}{L(`M${x + w / 2} ${y}v${h}M${x} ${y + h / 2}h${w}`)}</g>);
const Door = ({ x, y, w = 40, h = 60, c = K.brown }: { x: number; y: number; w?: number; h?: number; c?: string }) => (<g>{R(x, y, w, h, c)}{C(x + w - 8, y + h / 2, 2.5, K.yellow)}</g>);
const Shelf = ({ x, y, w, h = 70, rows = 3 }: { x: number; y: number; w: number; h?: number; rows?: number }) => (<g>
  {R(x, y, w, h, K.brown)}
  {Array.from({ length: rows }, (_, r) => (<g key={r}>{L(`M${x} ${y + ((r + 1) * h) / rows}h${w}`)}
    {Array.from({ length: Math.floor(w / 18) }, (_, i) => <g key={i}>{R(x + 4 + i * 18, y + (r * h) / rows + 6, 12, h / rows - 8, [K.red, K.blue, K.yellow, K.green, K.pink][(i + r) % 5], 2)}</g>)}</g>))}
</g>);
const Table = ({ x, y, w = 120, c = K.brown }: { x: number; y: number; w?: number; c?: string }) => (<g>{R(x, y, w, 10, c, 3)}{L(`M${x + 8} ${y + 10}v38M${x + w - 8} ${y + 10}v38`)}</g>);
const Chair = ({ x, y, c = K.red }: { x: number; y: number; c?: string }) => (<g>{R(x, y - 34, 6, 34, c)}{R(x, y - 4, 28, 6, c, 2)}{L(`M${x + 4} ${y + 2}v20M${x + 24} ${y + 2}v20`)}</g>);
const Counter = ({ x, y, w, h = 50, c = K.brown }: { x: number; y: number; w: number; h?: number; c?: string }) => (<g>{R(x, y, w, h, c)}{R(x - 4, y - 8, w + 8, 10, K.cream, 2)}</g>);
const Laptop = ({ x, y }: { x: number; y: number }) => (<g>{R(x, y - 24, 36, 24, K.dark, 2)}{R(x + 3, y - 21, 30, 17, K.sky)}{R(x - 6, y, 48, 5, K.grey, 2)}</g>);
const Car = ({ x, y, c = K.yellow, s = 1 }: { x: number; y: number; c?: string; s?: number }) => (<g transform={`translate(${x} ${y}) scale(${s})`}>
  {P("M0 0c0-16 8-22 24-24l20-22h56l22 22c18 2 26 8 26 24z", c)}{P("M34-24l14-18h22v18z M78-24v-18h22l16 18z", K.sky)}{C(28, 2, 14, K.dark)}{C(112, 2, 14, K.dark)}{C(28, 2, 5, K.grey)}{C(112, 2, 5, K.grey)}
</g>);
const Cross = ({ x, y, s = 1, c = K.red }: { x: number; y: number; s?: number; c?: string }) => (<g transform={`translate(${x} ${y}) scale(${s})`}>{P("M-6-20h12v14h14v12h-14v14h-12v-14h-14v-12h14z", c)}</g>);
const Sign = ({ x, y, w, text, c = K.red }: { x: number; y: number; w: number; text: string; c?: string }) => (<g>{R(x, y, w, 24, c, 4)}{T(x + w / 2, y + 17, text, 13, "#fff")}</g>);
const Box = ({ x, y, w = 40, h = 30, c = K.brown }: { x: number; y: number; w?: number; h?: number; c?: string }) => (<g>{R(x, y, w, h, c, 2)}{L(`M${x + w / 2} ${y}v${h}`)}{R(x + w / 2 - 6, y + h / 2 - 3, 12, 6, K.cream)}</g>);
const Bubble = ({ x, y, w = 70, text }: { x: number; y: number; w?: number; text: string }) => (<g>{R(x, y, w, 28, K.white, 10)}{T(x + w / 2, y + 19, text, 12)}</g>);
const Lamp = ({ x, y }: { x: number; y: number }) => (<g>{L(`M${x} ${y}v-40`)}{P(`M${x - 16} ${y - 40}l8-20h16l8 20z`, K.yellow)}</g>);
const Bed = ({ x, y }: { x: number; y: number }) => (<g>{R(x, y - 30, 150, 38, K.brown, 3)}{R(x + 6, y - 40, 138, 26, K.white, 4)}{R(x + 8, y - 48, 40, 18, K.pink, 6)}{R(x + 56, y - 38, 86, 24, K.blue, 4)}</g>);
const Cloud = ({ x, y }: { x: number; y: number }) => (<g><ellipse cx={x} cy={y} rx="34" ry="12" fill="#fff" stroke="none" /><ellipse cx={x + 22} cy={y - 7} rx="22" ry="10" fill="#fff" stroke="none" /></g>);
const Plane = ({ x, y, s = 1 }: { x: number; y: number; s?: number }) => (<g transform={`translate(${x} ${y}) scale(${s})`}>
  {P("M0 0c40-24 160-24 200 0l30 8-30 8H14z", K.white)}{P("M96 2l-36-50h20l46 50z M100 14l-40 38h20l46-38z", K.blue)}{P("M200 2l24-24 8 3-14 24z", K.red)}
  {[50, 80, 110, 140, 170].map((a) => <circle key={a} cx={a} cy="2" r="3.5" fill={K.sky} {...o} />)}</g>);

const stage = (...kids: ReactNode[]) => <g>{kids.map((k, i) => <g key={i}>{k}</g>)}</g>;

export const SCENES: Record<string, ReactElement[]> = {
  shop: [ // the mall
    stage(<Out ground="#d9bf9c" />, R(50, 50, 300, 125, K.cream), R(50, 40, 300, 18, K.red), T(200, 54, "MALL", 14, "#fff"),
      [0, 1, 2, 3].map((i) => <Win key={i} x={66 + i * 70} y={76} w={50} h={34} c={K.sky} />), Door({ x: 170, y: 125, w: 60, h: 50, c: K.teal }) as never, <Tree key="t1" x={26} y={190} />, <Tree key="t2" x={376} y={190} />, Person({ x: 130, y: 220, c: K.red }) as never),
    stage(<In wall="#f7ecd7" floor="#e3cfa8" />,
      [0, 1, 2].map((i) => (<g key={i}>{R(24 + i * 124, 50, 112, 112, [K.cream, "#e9f0f6", "#f6e0e4"][i])}{R(24 + i * 124, 46, 112, 16, [K.red, K.blue, K.green][i], 3)}{R(40 + i * 124, 84, 38, 78, K.sky)}{R(84 + i * 124, 110, 36, 52, K.yellow)}</g>)),
      Person({ x: 100, y: 235, c: K.green }) as never, Person({ x: 220, y: 235, c: K.purple, hair: "#222" }) as never, Person({ x: 310, y: 235, c: K.orange }) as never),
    stage(<In wall="#f3e8d6" />, R(30, 52, 120, 110, K.white), P("M30 52h120l-12 20H42z", K.red), Counter({ x: 120, y: 150, w: 240, h: 48, c: K.blue }) as never, R(250, 118, 46, 32, K.dark, 3), R(256, 124, 34, 18, K.sky),
      Person({ x: 160, y: 235, c: K.green }) as never, Person({ x: 330, y: 150, c: K.pink, hair: "#222" }) as never, Box({ x: 168, y: 130, w: 34, h: 20, c: K.yellow }) as never, Bubble({ x: 60, y: 175, w: 60, text: "$$$" }) as never),
  ],
  office: [
    stage(<Out ground="#d9bf9c" />, R(90, 20, 220, 155, K.blue), [0, 1, 2, 3, 4].map((r) => [0, 1, 2].map((c) => <rect key={`${r}${c}`} x={104 + c * 68} y={32 + r * 28} width="52" height="20" fill={K.sky} {...o} />)), Door({ x: 184, y: 135, w: 32, h: 40, c: K.dark }) as never, Tree({ x: 50, y: 195 }) as never),
    stage(<In />, Table({ x: 40, y: 150, w: 130 }) as never, Table({ x: 230, y: 150, w: 130 }) as never, Laptop({ x: 70, y: 150 }) as never, Laptop({ x: 260, y: 150 }) as never, Person({ x: 130, y: 205, c: K.blue }) as never, Person({ x: 320, y: 205, c: K.red, hair: "#222" }) as never, Win({ x: 170, y: 28, w: 70, h: 56 }) as never),
    stage(<In wall="#fbe3bd" />, R(110, 32, 180, 76, K.white), L("M126 56h90M126 76h120"), C(262, 54, 10, K.red), Table({ x: 90, y: 150, w: 220, c: K.dark }) as never, Person({ x: 120, y: 200, c: K.green }) as never, Person({ x: 200, y: 200, c: K.blue }) as never, Person({ x: 280, y: 200, c: K.orange, hair: "#222" }) as never),
  ],
  hotel: [
    stage(<Out />, R(40, 70, 320, 105, K.cream), R(40, 58, 320, 16, K.brown), R(150, 30, 100, 30, K.brown), Sign({ x: 160, y: 34, w: 80, text: "HOTEL", c: K.teal }) as never,
      [0, 1].map((r) => [0, 1, 2, 3, 4, 5, 6].map((c) => (c === 3 ? null : <rect key={`${r}${c}`} x={54 + c * 44} y={84 + r * 38} width="30" height="24" fill={K.yellow} {...o} />))),
      P("M150 128h100v12H150z", K.red), R(160, 140, 80, 35, K.sky), L("M200 140v35"), R(136, 128, 6, 47, K.grey), R(258, 128, 6, 47, K.grey),
      Tree({ x: 20, y: 195, s: 0.9 }) as never, Tree({ x: 380, y: 195, s: 0.9 }) as never, Car({ x: 40, y: 226, c: K.blue, s: 0.5 }) as never, Person({ x: 300, y: 232, c: K.purple }) as never, Box({ x: 322, y: 212, w: 26, h: 22 }) as never),
    stage(<In />, Counter({ x: 120, y: 140, w: 170, h: 60, c: K.brown }) as never, R(150, 50, 110, 56, K.cream), [0, 1, 2, 3].map((i) => <circle key={i} cx={170 + i * 24} cy={78} r="5" fill={K.yellow} {...o} />), C(200, 130, 7, K.yellow), Person({ x: 205, y: 140, c: K.teal, hair: "#222" }) as never, Person({ x: 60, y: 235, c: K.blue }) as never, Box({ x: 90, y: 215, w: 40, h: 28, c: K.orange }) as never),
    stage(<In wall="#f4e4e0" floor="#c9a98a" />, Bed({ x: 120, y: 190 }) as never, Win({ x: 290, y: 40, w: 70, h: 80 }) as never, Lamp({ x: 90, y: 160 }) as never, Lamp({ x: 300, y: 190 }) as never, R(30, 60, 50, 70, K.cream), C(55, 95, 12, K.sky)),
  ],
  embassy: [
    stage(<Out ground="#dfc7a4" />, L("M60 175h280"), P("M60 80h280L200 30z", K.grey), [0, 1, 2, 3, 4, 5].map((i) => <rect key={i} x={74 + i * 44} y={80} width="14" height="95" fill={K.cream} {...o} />), L("M200 30V6"), R(200, 6, 46, 24, K.red), Person({ x: 120, y: 235, c: K.blue }) as never, Person({ x: 160, y: 235, c: K.green }) as never),
    stage(<In wall="#fbe3bd" />, R(40, 60, 320, 100, K.sky), L("M200 60v100"), Person({ x: 110, y: 160, c: K.dark }) as never, R(30, 150, 340, 20, K.cream, 3), Person({ x: 300, y: 235, c: K.red }) as never, Person({ x: 250, y: 235, c: K.purple }) as never, Sign({ x: 130, y: 20, w: 140, text: "VISA", c: K.blue }) as never),
    stage(<In wall="#fbe3bd" />, Table({ x: 80, y: 140, w: 240, c: K.dark }) as never, Person({ x: 160, y: 140, c: K.dark }) as never, Person({ x: 250, y: 200, c: K.red }) as never, R(190, 128, 26, 16, K.blue, 2), R(222, 130, 30, 12, K.white, 2), C(120, 135, 6, K.red)),
  ],
  airport: [
    stage(<Out ground="#d9bf9c" />, R(30, 80, 340, 95, K.cream), R(30, 70, 340, 14, K.blue), [0, 1, 2, 3, 4, 5].map((i) => <rect key={i} x={46 + i * 54} y={96} width="40" height="34" fill={K.sky} {...o} />), Plane({ x: 130, y: 36, s: 0.6 }) as never, Door({ x: 176, y: 135, w: 48, h: 40, c: K.teal }) as never, Sign({ x: 150, y: 52, w: 100, text: "AIRPORT", c: K.red }) as never),
    stage(<In wall="#fbe3bd" />, Counter({ x: 40, y: 140, w: 140, h: 60, c: K.blue }) as never, Counter({ x: 220, y: 140, w: 140, h: 60, c: K.blue }) as never, R(80, 40, 240, 40, K.dark), T(200, 66, "CHECK-IN   BAGGAGE", 15, K.yellow), Person({ x: 110, y: 140, c: K.orange }) as never, Person({ x: 290, y: 140, c: K.green }) as never, Box({ x: 60, y: 215, w: 40, h: 30, c: K.purple }) as never, Box({ x: 330, y: 215, w: 36, h: 28, c: K.red }) as never),
    stage(<In wall="#fbe3bd" />, R(130, 50, 22, 130, K.dark), R(250, 50, 22, 130, K.dark), R(130, 44, 142, 14, K.dark), T(200, 40, "SECURITY CHECK", 12, K.red), R(40, 150, 70, 24, K.grey, 3), Box({ x: 52, y: 130, w: 44, h: 20, c: K.red }) as never, Person({ x: 200, y: 180, c: K.dark }) as never, Person({ x: 60, y: 235, c: K.purple }) as never, C(330, 150, 5, K.red)),
  ],
  taxi: [
    stage(<Street />, Car({ x: 70, y: 214, s: 1.3 }) as never, R(125, 140, 62, 16, K.red, 3), T(156, 153, "TAXI", 11, "#fff"), Person({ x: 330, y: 236, c: K.blue }) as never, Box({ x: 296, y: 216, w: 28, h: 22 }) as never, Tree({ x: 372, y: 160, s: 0.8 }) as never),
    stage(<g><rect width="400" height="260" fill={K.dark} /><rect x="30" y="20" width="340" height="120" rx="14" fill={K.sky} {...o} /><rect x="30" y="96" width="340" height="44" fill="#b4a090" /><path d="M30 118H370" stroke="#fff" strokeWidth="3" strokeDasharray="16 12" fill="none" /><rect x="260" y="56" width="50" height="40" fill={K.cream} {...o} /></g>, R(0, 150, 400, 110, "#3f464f"), C(300, 196, 44, "none"), <circle key="w" cx="300" cy="196" r="40" fill="none" stroke={G} strokeWidth="9" />, L("M300 196v40M264 196h72"), R(70, 160, 70, 100, K.brown, 10), Person({ x: 105, y: 250, c: K.orange, s: 1.2 }) as never, R(160, 150, 80, 12, K.yellow, 3), T(200, 160, "TAXI", 10, G)),
    stage(<Street />, Car({ x: 40, y: 214, s: 1.2 }) as never, R(250, 40, 110, 110, K.cream), [0, 1].map((r) => [0, 1].map((c) => <rect key={`${r}${c}`} x={262 + c * 46} y={54 + r * 36} width="34" height="26" fill={K.sky} {...o} />)), Person({ x: 220, y: 236, c: K.green }) as never, Bubble({ x: 160, y: 118, w: 64, text: "THANKS" }) as never, R(236, 226, 28, 14, K.green, 2)),
  ],
  station: [
    stage(<Street />, R(260, 64, 8, 100, K.grey), R(240, 44, 60, 22, K.blue), T(270, 60, "BUS", 12, "#fff"), P("M20 180c0-30 4-60 10-62h150c10 0 14 30 14 62z", K.orange), [0, 1, 2, 3].map((i) => <rect key={i} x={36 + i * 36} y={126} width="28" height="24" fill={K.sky} {...o} />), C(60, 184, 14, K.dark), C(150, 184, 14, K.dark), Person({ x: 300, y: 236, c: K.purple }) as never),
    stage(<In wall="#fbe3bd" floor="#d9a066" />, R(0, 100, 400, 14, K.yellow), P("M20 178V120c0-14 6-20 24-20h330v78z", K.blue), [0, 1, 2, 3].map((i) => <rect key={i} x={50 + i * 80} y={124} width="56" height="34" fill={K.sky} {...o} />), T(200, 40, "METRO", 22, K.blue), Person({ x: 90, y: 255, c: K.red }) as never, Person({ x: 300, y: 255, c: K.green }) as never),
    stage(<In wall="#fbe3bd" floor="#d9a066" />, Win({ x: 30, y: 30, w: 90, h: 70 }) as never, Win({ x: 150, y: 30, w: 90, h: 70 }) as never, Win({ x: 270, y: 30, w: 90, h: 70 }) as never, R(30, 150, 100, 30, K.orange, 6), R(150, 150, 100, 30, K.orange, 6), R(270, 150, 100, 30, K.orange, 6), Person({ x: 80, y: 190, c: K.purple, s: 1.1 }) as never, Person({ x: 320, y: 190, c: K.green, s: 1.1 }) as never, L("M200 0v70")),
  ],
  plane: [
    stage(<g><rect width="400" height="175" fill={K.sky} /><rect y="175" width="400" height="85" fill="#8e98a2" /></g>, Plane({ x: 90, y: 160, s: 1.0 }) as never, Cloud({ x: 70, y: 44 }) as never, Cloud({ x: 320, y: 70 }) as never, R(20, 140, 50, 36, K.cream), Person({ x: 340, y: 236, c: K.teal }) as never),
    stage(<g><rect width="400" height="260" fill="#e7ecf1" /><rect y="190" width="400" height="70" fill={K.blue} /></g>, [0, 1, 2].map((i) => <g key={i}>{R(40 + i * 120, 110, 70, 60, K.blue, 10)}{R(46 + i * 120, 72, 58, 50, K.blue, 10)}</g>), R(0, 168, 400, 12, K.grey), L("M0 40h400"), Person({ x: 200, y: 236, c: K.red, s: 1.1 }) as never),
    stage(<g><rect width="400" height="260" fill="#dfe6ec" /></g>, R(120, 20, 160, 140, K.white, 40), R(140, 38, 120, 104, K.sky, 30), Cloud({ x: 190, y: 90 }) as never, Cloud({ x: 230, y: 60 }) as never, R(60, 170, 280, 14, K.grey), R(130, 184, 140, 8, K.dark), Person({ x: 330, y: 250, c: K.pink }) as never),
  ],
  restaurant: [
    stage(<Out />, R(70, 50, 260, 125, K.wall), P("M60 62h280l-10 26H70z", K.red), P("M60 62h56l-6 26H70z M172 62h56l-6 26h-44z M284 62h56l-10 26h-44z", K.white), Sign({ x: 140, y: 100, w: 120, text: "RESTAURANT", c: K.green }) as never, Door({ x: 176, y: 125, w: 48, h: 50, c: K.brown }) as never, Table({ x: 40, y: 190, w: 40, c: K.yellow }) as never, Table({ x: 320, y: 190, w: 40, c: K.yellow }) as never),
    stage(<In />, Table({ x: 80, y: 150, w: 230 }) as never, R(170, 134, 60, 16, K.white, 4), C(110, 138, 10, K.red), C(285, 138, 10, K.yellow), Person({ x: 90, y: 200, c: K.blue }) as never, Person({ x: 300, y: 200, c: K.pink }) as never, Person({ x: 200, y: 140, c: K.dark, s: 0.9 }) as never, R(200, 90, 38, 28, K.cream, 3), L("M206 98h26M206 106h20")),
    stage(<In wall="#f0e0c8" />, Table({ x: 60, y: 140, w: 280 }) as never, [0, 1, 2].map((i) => <g key={i}>{C(110 + i * 90, 138, 26, K.white)}{C(110 + i * 90, 138, 16, [K.orange, K.green, K.red][i])}</g>), Lamp({ x: 200, y: 70 }) as never, R(300, 90, 60, 30, K.white, 3), T(330, 110, "BILL", 14, K.red), Person({ x: 70, y: 210, c: K.purple }) as never),
  ],
  school: [
    stage(<Out />, R(60, 56, 280, 120, K.orange), P("M50 56h300l-150-34z", K.red), [0, 1, 2, 3, 4].map((i) => <rect key={i} x={80 + i * 52} y={82} width="34" height="28" fill={K.sky} {...o} />), Door({ x: 176, y: 126, w: 48, h: 50, c: K.brown }) as never, L("M200 22V0"), R(200, 0, 40, 20, K.blue), Person({ x: 110, y: 230, c: K.blue, s: 0.8 }) as never, Person({ x: 280, y: 230, c: K.green, s: 0.8 }) as never),
    stage(<In wall="#fbe3bd" floor="#c6b59a" />, [0, 1, 2, 3, 4, 5].map((i) => <g key={i}>{R(20 + i * 62, 30, 52, 120, K.blue)}{L(`M${20 + i * 62} 90h52`)}{C(66 + i * 62 - 8, 70, 2.5, K.yellow)}</g>), Person({ x: 120, y: 240, c: K.red }) as never, Person({ x: 250, y: 240, c: K.teal }) as never),
    stage(<In wall="#fbe3bd" />, R(60, 26, 280, 92, K.green), L("M80 56h110M80 80h80"), R(220, 50, 90, 40, K.white, 2), Table({ x: 50, y: 160, w: 90, c: K.yellow }) as never, Table({ x: 250, y: 160, w: 90, c: K.yellow }) as never, Person({ x: 90, y: 160, c: K.red }) as never, Person({ x: 290, y: 160, c: K.blue }) as never, Person({ x: 200, y: 200, c: K.dark }) as never),
  ],
  kids: [
    stage(<In wall="#fbe9d8" floor="#d9b98d" />, Bed({ x: 80, y: 190 }) as never, Win({ x: 270, y: 34, w: 90, h: 80, c: "#ffe9a8" }) as never, C(315, 70, 14, K.yellow), Person({ x: 330, y: 240, c: K.pink, s: 0.7 }) as never, Bubble({ x: 40, y: 40, w: 100, text: "Good morning!" }) as never),
    stage(<In wall="#f9f0dc" />, Table({ x: 100, y: 150, w: 200 }) as never, C(150, 142, 16, K.white), C(150, 142, 9, K.yellow), R(220, 118, 20, 32, K.white, 3), Person({ x: 130, y: 205, c: K.blue, s: 0.8 }) as never, Person({ x: 300, y: 205, c: K.red }) as never, Win({ x: 30, y: 30, w: 70, h: 60 }) as never),
    stage(<Out />, R(40, 40, 120, 135, K.cream), Door({ x: 80, y: 110, w: 40, h: 65, c: K.brown }) as never, Person({ x: 250, y: 232, c: K.orange, s: 0.8 }) as never, R(236, 190, 26, 30, K.red, 5), Person({ x: 300, y: 236, c: K.green }) as never, P("M330 200h60v-30h-60z", K.yellow)),
    stage(<In wall="#2f3a5c" floor="#6d5a4a" />, C(330, 54, 22, "#f7e8a4"), C(344, 48, 22, "#2f3a5c"), [0, 1, 2, 3, 4].map((i) => <circle key={i} cx={60 + i * 55} cy={40 + (i % 2) * 20} r="2.5" fill="#fff" stroke="none" />), Bed({ x: 100, y: 205 }) as never, Person({ x: 70, y: 205, c: K.green }) as never, R(250, 150, 36, 26, K.red, 3), Lamp({ x: 320, y: 200 }) as never),
  ],
  doctor: [
    stage(<Out />, R(80, 50, 240, 125, K.white), R(80, 40, 240, 14, K.teal), Cross({ x: 200, y: 108, s: 1.6 }) as never, Door({ x: 176, y: 130, w: 48, h: 45, c: K.teal }) as never, [0, 1].map((i) => <rect key={i} x={100 + i * 190} y={78} width="40" height="30" fill={K.sky} {...o} />), Tree({ x: 40, y: 195 }) as never, Tree({ x: 360, y: 195 }) as never),
    stage(<In wall="#fbe3bd" />, Counter({ x: 220, y: 140, w: 150, h: 60, c: K.teal }) as never, Person({ x: 300, y: 140, c: K.white }) as never, Chair({ x: 40, y: 200, c: K.blue }) as never, Chair({ x: 90, y: 200, c: K.blue }) as never, Person({ x: 120, y: 200, c: K.orange, s: 0.95 }) as never, Cross({ x: 80, y: 60, s: 1.3 }) as never),
    stage(<In wall="#fbe3bd" />, R(40, 140, 150, 16, K.white, 4), L("M60 156v40M170 156v40"), Person({ x: 110, y: 140, c: K.orange }) as never, Person({ x: 260, y: 240, c: K.white, s: 1.1 }) as never, R(300, 60, 60, 80, K.white), Cross({ x: 330, y: 100, s: 1 }) as never, L("M246 190c10 14 30 14 40 0")),
  ],
  pharmacy: [
    stage(<Out />, R(80, 50, 240, 125, K.cream), R(80, 40, 240, 14, K.green), Cross({ x: 200, y: 104, s: 1.7, c: K.green }) as never, Sign({ x: 150, y: 124, w: 100, text: "PHARMACY", c: K.green }) as never, Door({ x: 176, y: 148, w: 48, h: 27, c: K.green }) as never, [0, 1].map((i) => <rect key={i} x={100 + i * 190} y={74} width="40" height="32" fill={K.sky} {...o} />)),
    stage(<In wall="#fbe3bd" />, Shelf({ x: 30, y: 30, w: 340, h: 80, rows: 3 }) as never, Counter({ x: 70, y: 150, w: 260, h: 60, c: K.green }) as never, Person({ x: 270, y: 150, c: K.white }) as never, Person({ x: 130, y: 240, c: K.purple }) as never),
    stage(<In wall="#fbe3bd" />, Counter({ x: 40, y: 150, w: 320, h: 60, c: K.green }) as never, R(130, 112, 24, 40, K.orange, 4), R(134, 104, 16, 8, K.white), R(180, 126, 50, 26, K.white, 3), L("M188 134h34M188 142h24"), Box({ x: 260, y: 128, w: 44, h: 24, c: K.blue }) as never, Person({ x: 330, y: 150, c: K.white }) as never, Person({ x: 70, y: 240, c: K.red }) as never),
  ],
  bank: [
    stage(<Out ground="#dfc7a4" />, P("M60 80h280L200 34z", K.grey), [0, 1, 2, 3, 4, 5].map((i) => <rect key={i} x={74 + i * 44} y={80} width="14" height="95" fill={K.cream} {...o} />), Sign({ x: 160, y: 56, w: 80, text: "BANK", c: K.blue }) as never, R(150, 140, 100, 35, K.blue), Person({ x: 330, y: 235, c: K.green }) as never),
    stage(<In wall="#fbe3bd" floor="#c9c1b0" />, R(40, 70, 320, 90, K.sky), [0, 1, 2].map((i) => <g key={i}>{L(`M${120 + i * 100} 70v90`)}{Person({ x: 80 + i * 100, y: 160, c: K.dark }) as never}</g>), R(30, 150, 340, 20, K.cream, 3), Person({ x: 180, y: 240, c: K.red }) as never, Person({ x: 300, y: 240, c: K.purple }) as never),
    stage(<Out ground="#dfc7a4" />, R(150, 40, 100, 135, K.dark, 8), R(166, 60, 68, 40, K.sky), R(176, 114, 48, 10, K.grey), R(190, 132, 20, 14, K.yellow), Person({ x: 90, y: 235, c: K.orange }) as never, R(54, 176, 34, 22, K.blue, 3), T(71, 192, "💳", 14)),
  ],
  directions: [
    stage(<Street />, R(30, 50, 80, 70, K.cream), R(290, 40, 90, 90, K.wall), Person({ x: 200, y: 238, c: K.orange, s: 1.1 }) as never, R(168, 160, 64, 44, K.white, 3), L("M176 170l16 14 16-14 16 14"), T(200, 150, "?", 30, K.red)),
    stage(<g><rect width="400" height="260" fill={K.sky} /><path d="M0 150h400M200 0v260" stroke="#8f98a2" strokeWidth="46" fill="none" /><path d="M0 150h400M200 0v260" stroke="#fff" strokeWidth="2" strokeDasharray="10 10" fill="none" /></g>, R(300, 36, 8, 70, K.grey), P("M308 42h60l14 12-14 12h-60z", K.green), T(334, 59, "STATION", 9, "#fff"), P("M92 70h-50l-12 12 12 12h50z", K.blue), T(66, 86, "PARK", 9, "#fff"), Person({ x: 140, y: 225, c: K.red }) as never, L("M180 220v-60M180 160l-8 12M180 160l8 12")),
    stage(<Out ground="#dfc7a4" />, R(240, 60, 130, 115, K.cream), R(240, 50, 130, 14, K.red), [0, 1].map((r) => [0, 1, 2].map((c) => <rect key={`${r}${c}`} x={252 + c * 38} y={80 + r * 34} width="26" height="22" fill={K.sky} {...o} />)), P("M180 66c-16 0-24 12-24 22 0 18 24 40 24 40s24-22 24-40c0-10-8-22-24-22z", K.red), C(180, 88, 8, K.white), Person({ x: 90, y: 232, c: K.blue }) as never, Person({ x: 130, y: 232, c: K.green }) as never),
  ],
  phone: [
    stage(<In wall="#f3e5d3" />, R(150, 60, 100, 150, K.dark, 16), R(160, 76, 80, 110, K.sky, 6), C(200, 198, 6, K.grey), L("M120 90c-14 14-14 36 0 50M280 90c14 14 14 36 0 50M100 76c-22 24-22 64 0 88M300 76c22 24 22 64 0 88"), T(200, 136, "☎", 36, K.red)),
    stage(<In wall="#fbe3bd" />, Table({ x: 70, y: 150, w: 260, c: K.dark }) as never, Laptop({ x: 90, y: 150 }) as never, Person({ x: 240, y: 200, c: K.blue, s: 1.2 }) as never, R(262, 128, 12, 26, K.dark, 3), Bubble({ x: 280, y: 60, w: 90, text: "Hello?" }) as never, Bubble({ x: 40, y: 50, w: 90, text: "Hold on…" }) as never),
    stage(<In wall="#f4ecd9" />, R(110, 30, 180, 160, K.white, 6), R(110, 30, 180, 32, K.red, 6), T(200, 54, "THURSDAY", 16, "#fff"), [0, 1, 2, 3, 4].map((r) => [0, 1, 2, 3, 4, 5, 6].map((c) => <circle key={`${r}${c}`} cx={128 + c * 24} cy={80 + r * 22} r="2.4" fill={G} stroke="none" />)), <circle key="ring" cx="224" cy="124" r="13" fill="none" stroke={K.red} strokeWidth="3" />, T(224, 129, "15:00", 9, K.red)),
  ],
  interview: [
    stage(<Out ground="#d9bf9c" />, R(90, 20, 220, 155, K.teal), [0, 1, 2, 3, 4].map((r) => [0, 1, 2].map((c) => <rect key={`${r}${c}`} x={104 + c * 68} y={32 + r * 28} width="52" height="20" fill={K.sky} {...o} />)), Door({ x: 184, y: 135, w: 32, h: 40, c: K.dark }) as never, Person({ x: 330, y: 232, c: K.dark }) as never, R(310, 196, 28, 20, K.yellow, 2)),
    stage(<In wall="#fbe3bd" />, Chair({ x: 50, y: 200, c: K.grey }) as never, Chair({ x: 100, y: 200, c: K.grey }) as never, Person({ x: 82, y: 200, c: K.dark }) as never, R(64, 160, 26, 20, K.yellow, 2), Door({ x: 290, y: 60, w: 60, h: 118, c: K.brown }) as never, R(300, 90, 30, 20, K.cream), T(315, 105, "HR", 10, K.red)),
    stage(<In wall="#fbe3bd" />, Table({ x: 100, y: 150, w: 200, c: K.brown }) as never, Person({ x: 100, y: 205, c: K.dark }) as never, Person({ x: 300, y: 205, c: K.blue }) as never, R(160, 134, 40, 16, K.white, 2), L("M166 140h28"), R(210, 128, 20, 22, K.yellow, 3), Win({ x: 160, y: 24, w: 80, h: 60 }) as never),
  ],
  supermarket: [
    stage(<Out ground="#d9bf9c" />, R(60, 50, 280, 125, K.cream), R(60, 40, 280, 16, K.red), Sign({ x: 130, y: 62, w: 140, text: "SUPERMARKET", c: K.green }) as never, R(90, 100, 220, 75, K.sky), L("M200 100v75"), P("M30 200h40l-6 26H40z", K.grey), C(46, 232, 4, G), Person({ x: 350, y: 232, c: K.orange }) as never),
    stage(<In wall="#f5efdf" floor="#dad3c2" />, Shelf({ x: 30, y: 40, w: 160, h: 110, rows: 4 }) as never, Shelf({ x: 210, y: 40, w: 160, h: 110, rows: 4 }) as never, P("M165 205h70l-10 28h-50z", K.grey), L("M165 205l-10-14h-10"), C(180, 240, 5, G), C(222, 240, 5, G), Person({ x: 120, y: 240, c: K.green }) as never),
    stage(<In wall="#f3ecd9" />, R(100, 140, 200, 18, K.dark, 4), R(110, 120, 28, 20, K.orange, 2), R(150, 122, 24, 18, K.green, 2), R(190, 118, 24, 22, K.red, 2), R(300, 106, 50, 74, K.blue, 4), R(308, 114, 34, 20, K.sky), Person({ x: 330, y: 240, c: K.white, s: 1.1 }) as never, Person({ x: 70, y: 235, c: K.pink }) as never),
  ],
  smalltalk: [
    stage(<Out />, Tree({ x: 60, y: 195, s: 1.3 }) as never, Tree({ x: 350, y: 195, s: 1.2 }) as never, Person({ x: 150, y: 232, c: K.pink, s: 1.2 }) as never, Person({ x: 250, y: 232, c: K.blue, hair: "#222", s: 1.2 }) as never, Bubble({ x: 120, y: 80, w: 60, text: "Hi!" }) as never, Bubble({ x: 220, y: 60, w: 70, text: "Hello!" }) as never),
    stage(<In wall="#f3e4d0" />, Table({ x: 130, y: 150, w: 140, c: K.brown }) as never, R(160, 124, 22, 26, K.white, 4), R(220, 124, 22, 26, K.white, 4), Person({ x: 110, y: 215, c: K.pink, s: 1.1 }) as never, Person({ x: 290, y: 215, c: K.blue, hair: "#222", s: 1.1 }) as never, Win({ x: 30, y: 30, w: 80, h: 70 }) as never, Win({ x: 290, y: 30, w: 80, h: 70 }) as never),
    stage(<In wall="#f6e3d9" />, [K.pink, K.blue, K.green, K.orange].map((c, i) => <g key={i}>{Person({ x: 70 + i * 86, y: 220, c, s: 1.2 }) as never}</g>), [0, 1, 2, 3, 4, 5].map((i) => <rect key={i} x={30 + i * 58} y={30 + (i % 2) * 14} width="14" height="26" fill={[K.red, K.yellow, K.blue][i % 3]} {...o} />)),
  ],
  apartment: [
    stage(<Out ground="#d9bf9c" />, R(120, 10, 160, 165, K.orange), [0, 1, 2, 3].map((r) => [0, 1].map((c) => (<g key={`${r}${c}`}>{R(134 + c * 74, 24 + r * 38, 52, 30, K.sky)}{R(130 + c * 74, 54 + r * 38, 60, 6, K.grey)}</g>))),
      R(184, 140, 32, 35, K.dark), R(20, 90, 80, 85, K.cream), [0, 1].map((r) => <rect key={r} x={30} y={102 + r * 34} width="22" height="20" fill={K.sky} {...o} />), R(300, 60, 80, 115, K.pink), [0, 1, 2].map((r) => <rect key={r} x={312} y={72 + r * 32} width="22" height="20" fill={K.yellow} {...o} />),
      R(215, 118, 62, 18, K.red, 3), T(246, 131, "FOR RENT", 9, "#fff"), L("M246 118v-14"), C(60, 226, 9, K.yellow), L("M69 226h28M90 226v8M97 226v6"), Tree({ x: 350, y: 232, s: 0.8 }) as never, Person({ x: 150, y: 236, c: K.green }) as never),
    stage(<In wall="#f3e8d9" />, R(60, 120, 180, 56, K.teal, 8), R(60, 100, 180, 28, K.teal, 8), Win({ x: 270, y: 30, w: 90, h: 80 }) as never, R(260, 140, 20, 36, K.brown), Person({ x: 320, y: 240, c: K.dark }) as never, Person({ x: 110, y: 240, c: K.red }) as never, R(80, 40, 60, 40, K.yellow, 3)),
    stage(<In wall="#f4eadb" />, Table({ x: 90, y: 150, w: 220 }) as never, R(120, 134, 50, 16, K.white, 2), L("M126 142h36"), C(250, 146, 8, K.yellow), L("M250 146h22M268 146v8M262 146v6"), Person({ x: 90, y: 205, c: K.red }) as never, Person({ x: 320, y: 205, c: K.dark }) as never),
  ],
  post: [
    stage(<Out ground="#dfc7a4" />, R(80, 60, 240, 115, K.cream), R(80, 50, 240, 14, K.red), Sign({ x: 150, y: 76, w: 100, text: "POST", c: K.red }) as never, Door({ x: 176, y: 125, w: 48, h: 50, c: K.brown }) as never, R(340, 130, 30, 46, K.red, 6), R(346, 142, 18, 4, G), Person({ x: 40, y: 232, c: K.green }) as never),
    stage(<In wall="#f1e9d9" />, Counter({ x: 120, y: 140, w: 250, h: 60, c: K.red }) as never, R(160, 126, 46, 14, K.grey, 2), Box({ x: 170, y: 100, w: 46, h: 30 }) as never, Person({ x: 320, y: 140, c: K.blue }) as never, Person({ x: 70, y: 240, c: K.green }) as never, [0, 1, 2].map((i) => <rect key={i} x={40 + i * 36} y={40} width="30" height="30" fill={K.cream} {...o} />)),
    stage(<In wall="#f1e9d9" />, R(110, 80, 180, 110, K.white, 4), L("M110 80l90 66 90-66"), R(250, 100, 30, 30, K.red, 2), T(265, 122, "★", 16, "#fff"), L("M130 160h70M130 172h50"), Box({ x: 40, y: 190, w: 50, h: 36 }) as never),
  ],
  gym: [
    stage(<Out ground="#d9bf9c" />, R(70, 50, 260, 125, K.dark), Sign({ x: 140, y: 66, w: 120, text: "GYM", c: K.orange }) as never, [0, 1, 2].map((i) => <rect key={i} x={90 + i * 80} y={104} width="56" height="40" fill={K.sky} {...o} />), Door({ x: 176, y: 132, w: 48, h: 43, c: K.orange }) as never, Person({ x: 350, y: 232, c: K.red }) as never),
    stage(<In wall="#fbe3bd" floor="#d9a066" />, R(30, 130, 120, 14, K.dark, 4), [0, 1, 2].map((i) => <g key={i}>{R(50 + i * 36, 134, 8, 44, K.grey)}{C(54 + i * 36, 126, 10, K.dark)}</g>), P("M230 180l60-60h40l-50 60z", K.dark), R(300, 112, 50, 12, K.red, 3), L("M290 120l-20 56"), Person({ x: 220, y: 240, c: K.green }) as never, [0, 1, 2].map((i) => <rect key={i} x={60 + i * 50} y={44} width="40" height="14" fill={[K.red, K.blue, K.yellow][i]} {...o} />)),
    stage(<In wall="#fbe3bd" floor="#d9a066" />, R(60, 120, 150, 10, K.dark, 4), C(52, 125, 18, K.dark), C(218, 125, 18, K.dark), Person({ x: 135, y: 196, c: K.orange }) as never, L("M120 140v-50M150 140v-50"), Person({ x: 300, y: 240, c: K.blue }) as never, Bubble({ x: 250, y: 100, w: 110, text: "One more!" }) as never),
  ],
  emergency: [
    stage(<Street />, P("M30 200c0-30 4-60 12-62h120c16 0 28 30 28 62z", K.white), R(60, 118, 56, 20, K.red, 3), [0, 1].map((i) => <rect key={i} x={50 + i * 56} y={146} width="40" height="22" fill={K.sky} {...o} />), Cross({ x: 130, y: 172, s: 0.6 }) as never, C(60, 202, 14, K.dark), C(150, 202, 14, K.dark), C(100, 114, 6, K.red), Person({ x: 300, y: 236, c: K.orange }) as never, Person({ x: 340, y: 236, c: K.blue }) as never),
    stage(<In wall="#fbe3bd" />, R(130, 40, 140, 190, K.dark, 18), R(144, 60, 112, 130, K.sky, 8), T(200, 120, "112", 40, K.red), C(200, 212, 8, K.grey), L("M110 100c-14 14-14 36 0 50M290 100c14 14 14 36 0 50")),
    stage(<Street />, R(60, 80, 130, 75, K.cream), Door({ x: 100, y: 110, w: 40, h: 45, c: K.blue }) as never, Person({ x: 250, y: 236, c: K.blue, hair: "#222" }) as never, R(234, 170, 32, 10, K.dark), Person({ x: 320, y: 236, c: K.orange }) as never, Cross({ x: 130, y: 95, s: 0.9 }) as never),
  ],
  salon: [
    stage(<Out />, R(90, 56, 220, 119, K.pink), R(90, 46, 220, 14, K.purple), Sign({ x: 150, y: 70, w: 100, text: "HAIR", c: K.purple }) as never, R(104, 100, 90, 75, K.sky), Door({ x: 214, y: 112, w: 44, h: 63, c: K.purple }) as never, R(330, 100, 12, 72, K.white), L("M330 112l12-6M330 130l12-6M330 148l12-6"), Tree({ x: 56, y: 195 }) as never),
    stage(<In wall="#f6e1e7" />, R(110, 30, 180, 110, K.sky, 6), L("M120 130l30-30M250 40l30 30"), R(140, 160, 70, 40, K.red, 10), R(145, 144, 60, 20, K.red, 8), Person({ x: 175, y: 190, c: K.white, s: 0.9 }) as never, Person({ x: 300, y: 240, c: K.dark, s: 1.1 }) as never),
    stage(<In wall="#f6e1e7" />, Person({ x: 160, y: 240, c: K.purple, s: 1.4 }) as never, P("M120 160h80l12 50h-104z", K.white), Person({ x: 280, y: 240, c: K.dark, s: 1.4 }) as never, L("M248 170l30 16M262 164l22 20"), R(300, 100, 60, 70, K.sky), Lamp({ x: 60, y: 220 }) as never),
  ],
  online: [
    stage(<In wall="#fbe3bd" />, Table({ x: 70, y: 160, w: 260, c: K.brown }) as never, R(140, 80, 120, 80, K.dark, 4), R(148, 88, 104, 62, K.white), R(156, 96, 40, 30, K.sky), R(204, 96, 40, 8, K.red), R(204, 110, 30, 8, K.grey), R(156, 132, 90, 10, K.green, 4), R(120, 160, 160, 8, K.grey, 3), Person({ x: 90, y: 215, c: K.blue }) as never),
    stage(<Out ground="#d9bf9c" />, R(80, 50, 120, 125, K.cream), Door({ x: 110, y: 100, w: 50, h: 75, c: K.red }) as never, P("M220 200l30-26h60l-6 26z", K.yellow), C(240, 204, 10, K.dark), C(300, 204, 10, K.dark), Person({ x: 330, y: 236, c: K.orange }) as never, Box({ x: 228, y: 170, w: 40, h: 30 }) as never, Box({ x: 130, y: 200, w: 36, h: 26 }) as never),
    stage(<In wall="#fbe3bd" />, Table({ x: 70, y: 160, w: 260, c: K.brown }) as never, Box({ x: 120, y: 120, w: 70, h: 40 }) as never, R(220, 128, 60, 32, K.white, 3), L("M228 138h44M228 148h30"), L("M300 90l-14 14M300 90l14 8M300 90l-6 16"), Person({ x: 330, y: 215, c: K.green }) as never),
  ],
};
