// ── Placeholder artwork for the world scenes ─────────────────────────────────
// Flat, warm, hand-drawn-ish shapes. Meant to be swapped for painted artwork
// (Krita / Blender renders) later: each piece is drawn standing on (0,0), so
// a picture can replace it one for one.
import type { ReactNode } from 'react';
import type { PlaceKind } from './worlds';

// ── Palette ──────────────────────────────────────────────────────────────────
export const C = {
  ink: '#3b2416',
  earth: '#c2693b',
  earthDark: '#a6532d',
  dust: '#e0a466',
  mud: '#b8673e',
  mudDark: '#8f4a2b',
  plaster: '#d9b48c',
  thatch: '#c9a35b',
  thatchDark: '#a5813f',
  wood: '#7a5235',
  woodDark: '#5b3b26',
  leaf: '#4c6b35',
  leafDark: '#3c5729',
  leafLight: '#6f8f4a',
  cream: '#f2e3c6',
  red: '#b8322a',
  gold: '#e0a426',
  indigo: '#2c4a6e',
  teal: '#2f7466',
  zinc: '#9a9c97',
};

// ── People ───────────────────────────────────────────────────────────────────
export interface Look {
  skin: string;
  top: string;
  stripe?: string;      // a band across the top (Akwete-style)
  bottom: string;
  wrapper?: boolean;    // wrapper / skirt instead of trousers
  head: 'hair' | 'gele' | 'cap' | 'low';
  headColor?: string;
}

export const PLAYER_LOOK: Look = {
  skin: '#6b4226', top: C.red, stripe: C.gold, bottom: '#2b2b3a', head: 'hair',
};

export function Person({ look, walking = false }: { look: Look; walking?: boolean }) {
  const hc = look.headColor ?? '#1b120c';
  return (
    <g className={walking ? 'ws-person ws-person--walk' : 'ws-person'}>
      <ellipse cx={0} cy={0} rx={13} ry={3.5} fill="#2a160c" opacity={0.25} />
      <g className="ws-bob">
        <line className="ws-leg ws-leg--a" x1={-3} y1={-22} x2={-3} y2={-1.5} stroke={look.skin} strokeWidth={4.5} strokeLinecap="round" />
        <line className="ws-leg ws-leg--b" x1={3} y1={-22} x2={3} y2={-1.5} stroke={look.skin} strokeWidth={4.5} strokeLinecap="round" />
        {look.wrapper ? (
          <path d="M-10,-33 L10,-33 L12.5,-7 L-12.5,-7 Z" fill={look.bottom} stroke={C.ink} strokeWidth={1} />
        ) : (
          <path d="M-9,-33 L9,-33 L9,-18 L-9,-18 Z" fill={look.bottom} />
        )}
        <line className="ws-arm ws-arm--a" x1={-9} y1={-48} x2={-12} y2={-31} stroke={look.skin} strokeWidth={4} strokeLinecap="round" />
        <line className="ws-arm ws-arm--b" x1={9} y1={-48} x2={12} y2={-31} stroke={look.skin} strokeWidth={4} strokeLinecap="round" />
        <rect x={-10.5} y={-53} width={21} height={22} rx={7} fill={look.top} stroke={C.ink} strokeWidth={1} />
        {look.stripe && <rect x={-10.5} y={-44} width={21} height={4} fill={look.stripe} />}
        {look.stripe && <rect x={-10.5} y={-40} width={21} height={1.6} fill={C.ink} opacity={0.7} />}
        <rect x={-2.5} y={-58} width={5} height={6} fill={look.skin} />
        <circle cx={0} cy={-63} r={8.5} fill={look.skin} />
        <circle cx={3.6} cy={-63.5} r={1.1} fill={C.ink} />
        {look.head === 'hair' && <path d="M-8.6,-63 A8.6,8.6 0 0 1 8.6,-64 Q4,-69 -8.6,-63 Z" fill={hc} />}
        {look.head === 'low' && <path d="M-8.7,-62.5 A8.7,9 0 0 1 8.7,-63.5 L8,-66 Q0,-75 -8,-66 Z" fill={hc} />}
        {look.head === 'gele' && (
          <g fill={hc} stroke={C.ink} strokeWidth={0.8}>
            <path d="M-11,-64 Q-12,-76 0,-77 Q12,-76 11,-64 Q0,-69 -11,-64 Z" />
            <path d="M-4,-76 L-13,-83 L-1,-79 Z M3,-77 L12,-84 L5,-75 Z" />
          </g>
        )}
        {look.head === 'cap' && (
          <path d="M-8,-66 L-7,-77 Q0,-81 7,-77 L8,-66 Q0,-69 -8,-66 Z" fill={hc} stroke={C.ink} strokeWidth={0.8} />
        )}
      </g>
    </g>
  );
}

export const HOSTS: Record<string, Look> = {
  chidi:  { skin: '#5a3620', top: C.teal, stripe: C.cream, bottom: '#3a2c22', head: 'low' },
  elder:  { skin: '#4e2f1c', top: C.red, stripe: C.gold, bottom: C.cream, wrapper: true, head: 'cap', headColor: C.red },
  ada:    { skin: '#6b4226', top: '#3b5ba5', bottom: '#d65a31', wrapper: true, head: 'gele', headColor: C.gold },
  child:  { skin: '#7a4c2c', top: C.gold, bottom: '#3a2c22', head: 'hair' },
  emeka:  { skin: '#5a3620', top: C.cream, bottom: '#2b2b3a', head: 'low' },
  ngozi:  { skin: '#6b4226', top: '#8e3b6a', bottom: C.teal, wrapper: true, head: 'gele', headColor: '#8e3b6a' },
  nne:    { skin: '#4e2f1c', top: C.cream, bottom: C.gold, wrapper: true, head: 'gele', headColor: C.red },
  drummer:{ skin: '#5a3620', top: C.cream, stripe: C.red, bottom: '#3a2c22', head: 'cap', headColor: C.red },
};

function At({ x, y, s = 1, flip = false, children }: { x: number; y: number; s?: number; flip?: boolean; children: ReactNode }) {
  return <g transform={`translate(${x},${y}) scale(${flip ? -s : s},${s})`}>{children}</g>;
}

// ── Nature ───────────────────────────────────────────────────────────────────
export function Palm({ lean = 1 }: { lean?: number }) {
  const cx = lean * 12, cy = -96;
  const fronds = [-170, -140, -112, -80, -48, -15, 155, 25];
  return (
    <g>
      <ellipse cx={0} cy={0} rx={14} ry={4} fill="#2a160c" opacity={0.18} />
      <path d={`M-4,0 Q${lean * 18},-45 ${cx - 3},${cy} L${cx + 3},${cy} Q${lean * 18 + 7},-45 4,0 Z`} fill={C.woodDark} />
      {[-18, -36, -54, -72].map(y => (
        <line key={y} x1={lean * (y / -8) - 4} y1={y} x2={lean * (y / -8) + 5} y2={y - 2} stroke="#3f2818" strokeWidth={1.4} />
      ))}
      {fronds.map((a, i) => {
        const r = (a * Math.PI) / 180;
        const len = 46 + (i % 3) * 6;
        const ex = cx + Math.cos(r) * len, ey = cy + Math.sin(r) * len * 0.55 + 22;
        const mx = cx + Math.cos(r) * len * 0.55, my = cy + Math.sin(r) * len * 0.6 - 8;
        return (
          <g key={a}>
            <path d={`M${cx},${cy} Q${mx},${my} ${ex},${ey}`} stroke={i % 2 ? C.leafDark : C.leaf} strokeWidth={7} fill="none" strokeLinecap="round" />
            <path d={`M${cx},${cy} Q${mx},${my - 2} ${ex},${ey}`} stroke={C.leafLight} strokeWidth={1.5} fill="none" opacity={0.7} />
          </g>
        );
      })}
      <circle cx={cx} cy={cy + 4} r={5} fill="#8a3a1f" />
    </g>
  );
}

function Uli({ x, y, w }: { x: number; y: number; w: number }) {
  // A band of Uli-inspired line work: a wave, dots and little spirals.
  const n = Math.max(2, Math.floor(w / 18));
  let d = `M${x},${y}`;
  for (let i = 0; i < n; i++) {
    const x0 = x + (i * w) / n, x1 = x + ((i + 1) * w) / n;
    d += ` Q${(x0 + x1) / 2},${y + (i % 2 ? 5 : -5)} ${x1},${y}`;
  }
  return (
    <g stroke={C.cream} fill="none" strokeWidth={1.6} strokeLinecap="round" opacity={0.9}>
      <path d={d} />
      {Array.from({ length: n }).map((_, i) => {
        const sx = x + ((i + 0.5) * w) / n;
        return i % 2 === 0
          ? <path key={i} d={`M${sx},${y + 9} a2.5,2.5 0 1 1 2.5,2.5 a4,4 0 1 1 -4,-4`} />
          : <circle key={i} cx={sx} cy={y + 10} r={0.8} fill={C.cream} />;
      })}
    </g>
  );
}

// ── Buildings (each stands on 0,0; hosts included) ───────────────────────────
// Height of each piece above its standing point, for markers.
export const PLACE_HEIGHT: Record<PlaceKind, number> = {
  square: 185, obi: 135, compound: 140, shop: 125, market: 85, kitchen: 120, festival: 125,
};

function Square() {
  return (
    <g>
      <ellipse cx={-10} cy={-30} rx={95} ry={22} fill={C.dust} opacity={0.55} />
      <path d="M-44,-26 Q-40,-70 -34,-112 L-22,-112 Q-20,-70 -12,-26 Z" fill={C.woodDark} />
      <path d="M-44,-26 Q-56,-24 -60,-20 L-30,-24 Z M-12,-26 Q0,-24 6,-20 L-22,-24 Z" fill={C.woodDark} />
      {[[-72, -122, 40], [-28, -140, 48], [18, -120, 38], [-46, -160, 32], [-2, -165, 28]].map(([x, y, r], i) => (
        <circle key={`d${i}`} cx={x} cy={y + 8} r={r} fill={C.leafDark} />
      ))}
      {[[-72, -126, 36], [-28, -146, 44], [18, -124, 34], [-46, -164, 28], [-2, -168, 24]].map(([x, y, r], i) => (
        <circle key={`l${i}`} cx={x} cy={y} r={r} fill={C.leaf} />
      ))}
      {[[-60, -150], [-20, -170], [10, -140], [-80, -120], [-35, -128]].map(([x, y], i) => (
        <circle key={`h${i}`} cx={x} cy={y} r={5} fill={C.leafLight} opacity={0.8} />
      ))}
      <rect x={4} y={-42} width={58} height={10} rx={5} fill={C.wood} stroke={C.ink} strokeWidth={1} />
      <At x={66} y={-20} flip><Person look={HOSTS.chidi} /></At>
    </g>
  );
}

function Obi() {
  return (
    <g>
      <rect x={-56} y={-82} width={112} height={64} fill={C.mud} stroke={C.ink} strokeWidth={1.2} />
      <rect x={-56} y={-40} width={112} height={22} fill={C.mudDark} />
      <Uli x={-52} y={-68} w={36} />
      <Uli x={16} y={-68} w={36} />
      <path d="M-13,-18 L-13,-58 Q0,-66 13,-58 L13,-18 Z" fill="#2a1a12" />
      <path d="M-78,-78 L0,-128 L78,-78 Z" fill={C.thatch} stroke={C.ink} strokeWidth={1.2} />
      {[-50, -30, -10, 10, 30, 50].map(x => (
        <line key={x} x1={x * 0.3} y1={-118} x2={x} y2={-80} stroke={C.thatchDark} strokeWidth={1.3} />
      ))}
      <path d="M-78,-78 l8,6 l8,-6 l8,6 l8,-6 l8,6 l8,-6 l8,6 l8,-6 l8,6 l8,-6 l8,6 l8,-6 l8,6 l8,-6 l8,6 l8,-6 l8,6 l8,-6 l8,6" fill="none" stroke={C.thatchDark} strokeWidth={2} />
      <At x={38} y={-12}><Person look={HOSTS.elder} /></At>
    </g>
  );
}

function Compound() {
  return (
    <g>
      <rect x={-52} y={-104} width={104} height={54} fill={C.plaster} stroke={C.ink} strokeWidth={1.2} />
      <rect x={-40} y={-92} width={16} height={18} fill={C.indigo} />
      <rect x={24} y={-92} width={16} height={18} fill={C.indigo} />
      <path d="M-64,-102 L-42,-132 L42,-132 L64,-102 Z" fill={C.zinc} stroke={C.ink} strokeWidth={1.2} />
      {Array.from({ length: 12 }).map((_, i) => (
        <line key={i} x1={-56 + i * 10.5} y1={-103} x2={-38 + i * 7} y2={-131} stroke="#7c7e7a" strokeWidth={1} />
      ))}
      <path d="M10,-131 L30,-131 L40,-112 L22,-108 Z" fill="#9c5b3b" opacity={0.55} />
      <rect x={-84} y={-54} width={168} height={36} fill="#c27a4b" stroke={C.ink} strokeWidth={1.2} />
      <rect x={-86} y={-58} width={172} height={6} fill="#a4633a" stroke={C.ink} strokeWidth={1} />
      <rect x={-20} y={-64} width={40} height={46} fill={C.indigo} stroke={C.ink} strokeWidth={1.2} />
      <line x1={0} y1={-64} x2={0} y2={-18} stroke={C.ink} strokeWidth={1.2} />
      {[-14, -7, 7, 14].map(x => <line key={x} x1={x} y1={-60} x2={x} y2={-22} stroke="#1f3550" strokeWidth={1} />)}
      <rect x={-26} y={-70} width={6} height={52} fill="#a4633a" stroke={C.ink} strokeWidth={1} />
      <rect x={20} y={-70} width={6} height={52} fill="#a4633a" stroke={C.ink} strokeWidth={1} />
      <At x={-42} y={-12}><Person look={HOSTS.ada} /></At>
      <At x={-62} y={-10} s={0.72}><Person look={HOSTS.child} /></At>
    </g>
  );
}

function Shop() {
  const stripes = Array.from({ length: 8 });
  return (
    <g>
      <rect x={-50} y={-94} width={100} height={76} fill={C.teal} stroke={C.ink} strokeWidth={1.2} />
      <rect x={-40} y={-76} width={80} height={38} fill="#1d2a26" />
      {[-70, -56].map(y => <line key={y} x1={-40} y1={y + 10} x2={40} y2={y + 10} stroke={C.wood} strokeWidth={2} />)}
      {[[-34, -66, C.gold], [-24, -66, C.red], [-14, -66, C.cream], [0, -66, '#3d6fb5'], [12, -66, C.gold], [24, -66, C.red],
        [-30, -52, C.cream], [-18, -52, '#3d6fb5'], [-4, -52, C.red], [10, -52, C.cream], [22, -52, C.gold]].map(([x, y, c], i) => (
        <rect key={i} x={x as number} y={y as number} width={8} height={10} rx={1.5} fill={c as string} />
      ))}
      <rect x={-46} y={-40} width={92} height={10} fill={C.wood} stroke={C.ink} strokeWidth={1} />
      {stripes.map((_, i) => (
        <path key={i} d={`M${-58 + i * 14.5},-96 L${-43.5 + i * 14.5},-96 L${-43.5 + i * 14.5},-82 Q${-50.75 + i * 14.5},-76 ${-58 + i * 14.5},-82 Z`}
          fill={i % 2 ? C.cream : C.red} stroke={C.ink} strokeWidth={0.8} />
      ))}
      <rect x={-46} y={-120} width={92} height={20} rx={3} fill={C.cream} stroke={C.ink} strokeWidth={1.2} />
      <text x={0} y={-105} textAnchor="middle" fontSize={11} fontWeight="bold" fill={C.ink}>ỤLỌ AHỊA</text>
      <At x={64} y={-12} flip><Person look={HOSTS.emeka} /></At>
    </g>
  );
}

function Stall({ x, color, goods }: { x: number; color: string; goods: 'tomato' | 'yam' | 'pepper' }) {
  return (
    <g transform={`translate(${x},0)`}>
      <line x1={0} y1={-66} x2={0} y2={-20} stroke={C.woodDark} strokeWidth={2.5} />
      <rect x={-26} y={-34} width={52} height={10} fill={C.wood} stroke={C.ink} strokeWidth={1} />
      <line x1={-22} y1={-24} x2={-22} y2={-14} stroke={C.woodDark} strokeWidth={2.5} />
      <line x1={22} y1={-24} x2={22} y2={-14} stroke={C.woodDark} strokeWidth={2.5} />
      {goods === 'tomato' && [[-14, -38], [-6, -38], [2, -38], [-10, -44], [-2, -44], [12, -38], [18, -38], [15, -44]].map(([gx, gy], i) => (
        <circle key={i} cx={gx} cy={gy} r={4} fill={C.red} stroke={C.ink} strokeWidth={0.6} />
      ))}
      {goods === 'yam' && [[-12, -39, -20], [2, -39, 15], [14, -39, -10], [-5, -45, 5]].map(([gx, gy, r], i) => (
        <ellipse key={i} cx={gx} cy={gy} rx={9} ry={4.5} transform={`rotate(${r} ${gx} ${gy})`} fill="#7a5236" stroke={C.ink} strokeWidth={0.6} />
      ))}
      {goods === 'pepper' && [-16, -9, -2, 5, 12, 18].map((gx, i) => (
        <path key={i} d={`M${gx},-36 q3,-9 0,-10 q-3,1 0,10 Z`} fill={i % 2 ? '#d8692b' : C.red} stroke={C.ink} strokeWidth={0.5} />
      ))}
      <path d="M-34,-64 A34,20 0 0 1 34,-64 Z" fill={color} stroke={C.ink} strokeWidth={1.2} />
      {[-17, 0, 17].map(ux => <line key={ux} x1={0} y1={-84} x2={ux * 1.6} y2={-64} stroke={C.ink} strokeWidth={0.8} opacity={0.6} />)}
    </g>
  );
}

function Market() {
  return (
    <g>
      <ellipse cx={0} cy={-18} rx={110} ry={16} fill={C.dust} opacity={0.5} />
      <Stall x={-72} color={C.gold} goods="yam" />
      <Stall x={0} color={C.red} goods="tomato" />
      <Stall x={72} color={C.teal} goods="pepper" />
      <ellipse cx={-36} cy={-12} rx={10} ry={5} fill="#b68a4a" stroke={C.ink} strokeWidth={0.8} />
      <ellipse cx={38} cy={-10} rx={10} ry={5} fill="#b68a4a" stroke={C.ink} strokeWidth={0.8} />
      <At x={-36} y={-6}><Person look={HOSTS.ngozi} /></At>
    </g>
  );
}

function Kitchen() {
  return (
    <g>
      <rect x={-48} y={-72} width={96} height={54} fill={C.mud} stroke={C.ink} strokeWidth={1.2} />
      <rect x={-48} y={-36} width={96} height={18} fill={C.mudDark} />
      <Uli x={-42} y={-58} w={84} />
      <path d="M-62,-70 L0,-112 L62,-70 Z" fill={C.thatch} stroke={C.ink} strokeWidth={1.2} />
      {[-40, -20, 0, 20, 40].map(x => <line key={x} x1={x * 0.25} y1={-104} x2={x} y2={-72} stroke={C.thatchDark} strokeWidth={1.3} />)}
      <g className="ws-smoke" opacity={0.4}>
        <path d="M58,-40 q-8,-12 2,-22 q10,-10 0,-24" stroke="#efe6d8" strokeWidth={6} fill="none" strokeLinecap="round" />
      </g>
      {[[44, -14], [56, -20], [70, -14]].map(([x, y], i) => <ellipse key={i} cx={x} cy={y} rx={7} ry={5} fill="#6e6259" stroke={C.ink} strokeWidth={0.8} />)}
      <path d="M50,-26 q4,-10 8,-2 q3,-9 7,1 Z" fill="#d9822b" opacity={0.9} />
      <ellipse cx={57} cy={-30} rx={15} ry={11} fill="#2a2522" stroke={C.ink} strokeWidth={0.8} />
      <ellipse cx={57} cy={-39} rx={12} ry={3} fill="#4a3f38" />
      <At x={18} y={-10}><Person look={HOSTS.nne} /></At>
    </g>
  );
}

function Festival() {
  return (
    <g>
      <ellipse cx={0} cy={-20} rx={110} ry={18} fill={C.dust} opacity={0.5} />
      {[-92, -76, -60, -44, -28].map(x => <line key={x} x1={x} y1={-96} x2={x} y2={-18} stroke={C.woodDark} strokeWidth={3.5} />)}
      {[-88, -66, -44].map(y => <line key={y} x1={-96} y1={y} x2={-24} y2={y} stroke={C.wood} strokeWidth={2.5} />)}
      {[-84, -68, -52, -36].map(x => [-80, -58, -36].map(y => (
        <ellipse key={`${x}${y}`} cx={x} cy={y} rx={4.5} ry={9} fill="#8b5e3c" stroke={C.ink} strokeWidth={0.6} />
      )))}
      <line x1={-100} y1={-120} x2={-100} y2={-18} stroke={C.woodDark} strokeWidth={3} />
      <line x1={100} y1={-122} x2={100} y2={-18} stroke={C.woodDark} strokeWidth={3} />
      <path d="M-100,-116 Q0,-92 100,-118" stroke={C.ink} strokeWidth={1.2} fill="none" />
      {Array.from({ length: 11 }).map((_, i) => {
        const t = (i + 0.5) / 11, x = -100 + t * 200;
        const y = (1 - t) * (1 - t) * -116 + 2 * (1 - t) * t * -92 + t * t * -118;
        return <path key={i} d={`M${x - 6},${y} L${x + 6},${y} L${x},${y + 12} Z`} fill={[C.red, C.gold, C.leaf][i % 3]} stroke={C.ink} strokeWidth={0.6} />;
      })}
      <rect x={30} y={-52} width={22} height={30} rx={3} fill="#7a4a2a" stroke={C.ink} strokeWidth={1} />
      <ellipse cx={41} cy={-52} rx={11} ry={3.5} fill="#e9d6b0" stroke={C.ink} strokeWidth={0.8} />
      <rect x={56} y={-44} width={16} height={22} rx={3} fill="#8a5a35" stroke={C.ink} strokeWidth={1} />
      <ellipse cx={64} cy={-44} rx={8} ry={2.6} fill="#e9d6b0" stroke={C.ink} strokeWidth={0.8} />
      <At x={10} y={-12}><Person look={HOSTS.drummer} /></At>
      <At x={84} y={-10} flip><Person look={HOSTS.ada} /></At>
    </g>
  );
}

export function Building({ kind }: { kind: PlaceKind }) {
  switch (kind) {
    case 'square': return <Square />;
    case 'obi': return <Obi />;
    case 'compound': return <Compound />;
    case 'shop': return <Shop />;
    case 'market': return <Market />;
    case 'kitchen': return <Kitchen />;
    case 'festival': return <Festival />;
  }
}

// ── Land, sky, road ──────────────────────────────────────────────────────────
export function Backdrop({ road }: { road: [number, number][] }) {
  const pts = road.map(p => p.join(',')).join(' ');
  return (
    <g>
      <defs>
        <linearGradient id="ws-sky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#eaa45a" />
          <stop offset="1" stopColor="#f6d59a" />
        </linearGradient>
        <linearGradient id="ws-ground" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#c97a46" />
          <stop offset="1" stopColor="#b2552f" />
        </linearGradient>
      </defs>
      <rect x={0} y={0} width={1000} height={200} fill="url(#ws-sky)" />
      <circle cx={845} cy={88} r={42} fill="#fbe3a6" opacity={0.85} />
      <path d="M0,150 Q120,108 240,140 T520,128 T800,132 T1000,120 L1000,200 L0,200 Z" fill="#b9784a" opacity={0.6} />
      <path d="M0,176 Q160,140 330,170 T690,160 T1000,158 L1000,210 L0,210 Z" fill="#a35f3a" />
      {[[150, 70], [176, 82], [610, 60]].map(([x, y], i) => (
        <path key={i} d={`M${x},${y} q6,-6 12,0 q6,-6 12,0`} stroke={C.ink} strokeWidth={1.6} fill="none" opacity={0.55} />
      ))}
      <rect x={0} y={190} width={1000} height={450} fill="url(#ws-ground)" />
      {[[120, 300, 70], [480, 440, 90], [880, 300, 80], [700, 600, 110], [260, 410, 60], [930, 480, 60]].map(([x, y, r], i) => (
        <ellipse key={i} cx={x} cy={y} rx={r} ry={r * 0.22} fill="#8e8a3c" opacity={0.28} />
      ))}
      <polyline points={pts} fill="none" stroke={C.earthDark} strokeWidth={46} strokeLinecap="round" strokeLinejoin="round" />
      <polyline points={pts} fill="none" stroke={C.dust} strokeWidth={36} strokeLinecap="round" strokeLinejoin="round" />
      <polyline points={pts} fill="none" stroke="#edbd86" strokeWidth={3} strokeDasharray="2 22" strokeLinecap="round" opacity={0.8} />
    </g>
  );
}

// Grain + soft paper blotches + vignette, laid over the whole scene.
export function GrainOverlay() {
  return (
    <svg className="ws-grain" viewBox="0 0 1000 640" preserveAspectRatio="none" aria-hidden="true">
      <defs>
        <filter id="ws-grain-f" x="0" y="0" width="100%" height="100%">
          <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" stitchTiles="stitch" result="n" />
          <feColorMatrix in="n" type="matrix" values="0 0 0 0 0.23  0 0 0 0 0.14  0 0 0 0 0.08  0 0 0 1.6 -0.62" />
        </filter>
        <filter id="ws-blotch-f" x="0" y="0" width="100%" height="100%">
          <feTurbulence type="fractalNoise" baseFrequency="0.011" numOctaves="3" seed="7" result="n" />
          <feColorMatrix in="n" type="matrix" values="0 0 0 0 0.35  0 0 0 0 0.2  0 0 0 0 0.1  0 0 0 0.9 -0.32" />
        </filter>
        <radialGradient id="ws-vig" cx="0.5" cy="0.45" r="0.75">
          <stop offset="0.6" stopColor="#2a160c" stopOpacity="0" />
          <stop offset="1" stopColor="#2a160c" stopOpacity="0.38" />
        </radialGradient>
      </defs>
      <rect width="1000" height="640" filter="url(#ws-blotch-f)" opacity="0.22" />
      <rect width="1000" height="640" filter="url(#ws-grain-f)" opacity="0.6" />
      <rect width="1000" height="640" fill="url(#ws-vig)" />
    </svg>
  );
}
