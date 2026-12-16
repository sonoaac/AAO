// Shared by every live room (kitchen, market): floor <-> screen maths for an orthographic Blender render, grid A*
// walking with string pulling, walkers, the follow camera, and the small UI pieces (needs bar, speech bubbles).

export type V = [number, number];
export type Box = { x0: number; y0: number; x1: number; y1: number };
export interface RoomBase {
  w: number; h: number; proj: { o: V; ex: V; ey: V }; upPct: number;
  bounds: [number, number, number, number]; blocks: [number, number, number, number][];
}
export interface Walker { p: V; path: V[]; face: 1 | -1; walking: boolean; then?: () => void }
export interface Line { ig: string; en: string; fr: string }
export type Said = (Line & { until: number }) | null;

/** nearer the camera (smaller floor y) = drawn on top */
export const zOf = (y: number) => Math.round((6 - y) * 100) + 10;
/** phones: the room is zoomed in and the camera follows you */
export const zoomFor = (w: number) => (w && w < 640 ? 1.8 : 1);
/** sprite metrics: feet at `bottom` of the picture, the body spans `span` of it, `tall` metres */
export interface SpriteFit { bottom: number; span: number; aspect: number; tall: number }
export const AV: SpriteFit = { bottom: 0.9125, span: 0.744, aspect: 133 / 160, tall: 1.45 };      // the learner's avatar
export const NPC: Record<string, SpriteFit> = {
  woman: { bottom: 0.967, span: 0.883, aspect: 300 / 360, tall: 1.62 },
  ugo: { bottom: 0.961, span: 0.836, aspect: 300 / 360, tall: 1.55 },
  elder: { bottom: 0.961, span: 0.85, aspect: 300 / 360, tall: 1.68 },
};

export function makeNav(J: RoomBase) {
  const scr = (p: V): V => [J.proj.o[0] + p[0] * J.proj.ex[0] + p[1] * J.proj.ey[0], J.proj.o[1] + p[0] * J.proj.ex[1] + p[1] * J.proj.ey[1]];
  const floorAt = (sx: number, sy: number): V => {        // inverse of scr (2x2 solve)
    const { o, ex, ey } = J.proj; const a = sx - o[0], b = sy - o[1]; const det = ex[0] * ey[1] - ey[0] * ex[1];
    return [(a * ey[1] - ey[0] * b) / det, (ex[0] * b - a * ex[1]) / det];
  };
  const CELL = 0.2, R = 0.2;
  const [BX0, BX1, BY0, BY1] = J.bounds;
  const GW = Math.floor((BX1 - BX0) / CELL) + 1, GH = Math.floor((BY1 - BY0) / CELL) + 1;
  const blocked = (x: number, y: number) =>
    x < BX0 || x > BX1 || y < BY0 || y > BY1 || J.blocks.some(([a, b, c, d]) => x > a - R && x < b + R && y > c - R && y < d + R);
  const FREE: boolean[] = Array.from({ length: GW * GH }, (_, i) => !blocked(BX0 + (i % GW) * CELL, BY0 + Math.floor(i / GW) * CELL));
  const cellOf = (p: V) => [Math.round((p[0] - BX0) / CELL), Math.round((p[1] - BY0) / CELL)] as const;
  const ptOf = (cx: number, cy: number): V => [BX0 + cx * CELL, BY0 + cy * CELL];
  const nearestFree = (p: V): V => {
    if (!blocked(p[0], p[1])) return p;
    let best: V = p, bd = 1e9;
    FREE.forEach((f, i) => { if (!f) return; const q = ptOf(i % GW, Math.floor(i / GW)); const d = Math.hypot(q[0] - p[0], q[1] - p[1]); if (d < bd) { bd = d; best = q; } });
    return best;
  };
  const clear = (a: V, b: V) => {
    const n = Math.ceil(Math.hypot(b[0] - a[0], b[1] - a[1]) / 0.08);
    for (let k = 1; k <= n; k++) { const t = k / n; if (blocked(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)) return false; }
    return true;
  };
  const findPath = (from: V, to: V): V[] => {
    const goal = nearestFree(to);
    if (clear(from, goal)) return [goal];
    const [sx, sy] = cellOf(nearestFree(from)), [gx, gy] = cellOf(goal);
    const idx = (x: number, y: number) => y * GW + x;
    const g = new Map<number, number>([[idx(sx, sy), 0]]), came = new Map<number, number>();
    const open: number[] = [idx(sx, sy)];
    const h = (i: number) => Math.hypot((i % GW) - gx, Math.floor(i / GW) - gy);
    while (open.length) {
      open.sort((a, b) => (g.get(a)! + h(a)) - (g.get(b)! + h(b)));
      const cur = open.shift()!;
      if (cur === idx(gx, gy)) break;
      const cx = cur % GW, cy = Math.floor(cur / GW);
      for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1], [1, 1], [1, -1], [-1, 1], [-1, -1]]) {
        const nx = cx + dx, ny = cy + dy;
        if (nx < 0 || ny < 0 || nx >= GW || ny >= GH || !FREE[idx(nx, ny)]) continue;
        if (dx && dy && (!FREE[idx(cx + dx, cy)] || !FREE[idx(cx, cy + dy)])) continue;
        const ng = g.get(cur)! + Math.hypot(dx, dy);
        const ni = idx(nx, ny);
        if (ng < (g.get(ni) ?? 1e9)) { g.set(ni, ng); came.set(ni, cur); if (!open.includes(ni)) open.push(ni); }
      }
    }
    const cells: V[] = [];
    for (let c: number | undefined = idx(gx, gy); c !== undefined && c !== idx(sx, sy); c = came.get(c)) cells.unshift(ptOf(c % GW, Math.floor(c / GW)));
    if (!cells.length) return [goal];
    cells[cells.length - 1] = goal;
    const out: V[] = [];                                   // string pulling: skip points you can see past
    let at = from;
    for (let i = 0; i < cells.length;) {
      let j = cells.length - 1;
      while (j > i && !clear(at, cells[j])) j--;
      out.push(cells[j]); at = cells[j]; i = j + 1;
    }
    return out;
  };
  /** where a sprite sits on screen (% of the frame) */
  const body = (p: V, s: SpriteFit) => {
    const [x, y] = scr(p);
    const h = (s.tall * J.upPct) / s.span;
    const wd = h * (J.h / J.w) * s.aspect;
    return { x, y, h, wd, left: x - wd / 2, top: y - h * s.bottom };
  };
  const walkTo = (w: Walker, to: V, then?: () => void) => {
    w.path = findPath(w.p, to); w.then = then; w.walking = w.path.length > 0;
    if (!w.walking) then?.();
  };
  return { scr, floorAt, blocked, nearestFree, findPath, body, walkTo };
}

/** move a walker along its path; runs its `then` on arrival */
export function stepWalker(w: Walker, dt: number, speed: number) {
  if (!w.path.length) return;
  const target = w.path[0];
  const dx = target[0] - w.p[0], dy = target[1] - w.p[1], d = Math.hypot(dx, dy);
  const mv = speed * dt;
  if (Math.abs(dx) > 0.02) w.face = dx < 0 ? -1 : 1;
  if (d <= mv) {
    w.p = target; w.path.shift();
    if (!w.path.length) { w.walking = false; const f = w.then; w.then = undefined; f?.(); }
  } else w.p = [w.p[0] + (dx / d) * mv, w.p[1] + (dy / d) * mv];
}

/** arrow keys / WASD with wall sliding; returns true while a key is held */
export function keyMove(keys: Set<string>, w: Walker, speed: number, dt: number, blocked: (x: number, y: number) => boolean) {
  let kx = 0, ky = 0;
  if (keys.has('arrowleft') || keys.has('a')) kx -= 1;
  if (keys.has('arrowright') || keys.has('d')) kx += 1;
  if (keys.has('arrowup') || keys.has('w')) ky += 1;
  if (keys.has('arrowdown') || keys.has('s')) ky -= 1;
  if (!kx && !ky) return false;
  const n = Math.hypot(kx, ky), mv = speed * dt;
  const nx = w.p[0] + (kx / n) * mv, ny = w.p[1] + (ky / n) * mv;
  if (!blocked(nx, ny)) w.p = [nx, ny];
  else if (!blocked(nx, w.p[1])) w.p = [nx, w.p[1]];
  else if (!blocked(w.p[0], ny)) w.p = [w.p[0], ny];
  if (kx) w.face = kx < 0 ? -1 : 1;
  w.walking = true;
  return true;
}

/** the Sims-style follow camera on small screens: eases the world so `at` (% of the frame) stays centred */
export function followCam(cam: { w: number; h: number; x: number; y: number }, stage: HTMLElement | null, world: HTMLElement | null,
  at: V, ratio: number, dt: number, k = 1) {
  if (stage) { cam.w = stage.clientWidth; cam.h = stage.clientHeight; }
  // k = how many kitchen frames wide the picture is (the open-world village is 3.2): same metres per pixel everywhere
  const z = zoomFor(cam.w) * k, ww = cam.w * z, wh = ww * ratio;
  const wantX = Math.min(0, Math.max(cam.w - ww, cam.w / 2 - (at[0] / 100) * ww));
  const wantY = Math.min(0, Math.max(cam.h - wh, cam.h / 2 - ((at[1] - 8 / k) / 100) * wh));
  cam.x += (wantX - cam.x) * Math.min(1, dt * 6); cam.y += (wantY - cam.y) * Math.min(1, dt * 6);
  if (world) world.style.transform = `translate(${cam.x}px, ${cam.y}px)`;
}

export function Bubble({ line, who, hint, en, b, x0 = 26 }: {
  line: Line; who: 'nne' | 'me'; hint: boolean; en: boolean; b: { x: number; y: number; top: number }; x0?: number;
}) {
  return (
    <div className={`lr-say lr-say--${who}`} key={who + line.ig} style={{ left: `${Math.min(70, Math.max(2, b.x - x0))}%`,
      ...(b.top < 16 ? { top: `${b.y + 1}%` } : { bottom: `${100 - b.top + 1}%` }) }}>
      <b>{line.ig}</b>{hint && <span>{en ? line.en : line.fr}</span>}
    </div>
  );
}

// ── the live intro (user 12/09: "turn play to live version ... the cooking in language is intro ... if no chars prompt to
// create"): the first time a learner opens a language with a world they cook their first meal with Nne, guided.
