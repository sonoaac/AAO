import { useLayoutEffect, useState, type CSSProperties, type RefObject } from 'react';
// Finger-sized tap areas (12/18, user: "I want it more simple, click accurate"). Some scene things are drawn tiny
// (the duster was 25 x 12 px on a phone), so a finger misses them. Each tap box grows around its centre to at least
// MIN_W % of the scene wide (~44 px on a 390 px phone) and the same in px tall; where growing makes two boxes overlap
// that did not overlap in the art, the overlap is split at the middle of the gap between them, so a tap always goes
// to the NEAREST thing (things drawn overlapping split at the middle between their centres). Boxes are in % of the scene.
export type Box = { x0: number; y0: number; x1: number; y1: number };

export const MIN_W = 12;

/** aspect = scene width / height (so MIN_W % wide and the min height are the same size on screen) */
export function grow(b: Box, aspect: number): Box {
  const minH = MIN_W * aspect;
  const cx = (b.x0 + b.x1) / 2, cy = (b.y0 + b.y1) / 2;
  const w = Math.max(b.x1 - b.x0, MIN_W), h = Math.max(b.y1 - b.y0, minH);
  const c = (v: number) => Math.min(100, Math.max(0, v));
  return { x0: c(cx - w / 2), y0: c(cy - h / 2), x1: c(cx + w / 2), y1: c(cy + h / 2) };
}

const centre = (b: Box) => ({ x: (b.x0 + b.x1) / 2, y: (b.y0 + b.y1) / 2 });
const inside = (p: { x: number; y: number }, b: Box) => p.x > b.x0 && p.x < b.x1 && p.y > b.y0 && p.y < b.y1;
const overlaps = (a: Box, b: Box) => a.x0 < b.x1 && b.x0 < a.x1 && a.y0 < b.y1 && b.y0 < a.y1;

/** Grow every box, then split every overlap so a tap goes to the nearest thing. Pass only the boxes shown together. */
export function fingerBoxes<K extends string>(boxes: Partial<Record<K, Box>>, aspect: number): Partial<Record<K, Box>> {
  const keys = (Object.keys(boxes) as K[]).filter(k => boxes[k]);
  const out = Object.fromEntries(keys.map(k => [k, grow(boxes[k]!, aspect)])) as Record<K, Box>;
  for (let i = 0; i < keys.length; i++) for (let j = i + 1; j < keys.length; j++) {
    const [a, b] = [keys[i], keys[j]], oa = boxes[a]!, ob = boxes[b]!, ga = out[a], gb = out[b];
    if (!overlaps(ga, gb)) continue;
    if (overlaps(oa, ob)) {
      // drawn overlapping (things side by side on a counter): split at the middle between their centres, so a tap
      // goes to the nearest one; not when one sits inside the other (then the later one stays on top)
      const ca = centre(oa), cb = centre(ob);
      if (inside(ca, ob) || inside(cb, oa)) continue;
      if (Math.abs(ca.x - cb.x) >= Math.abs(ca.y - cb.y)) {
        const [l, r] = ca.x <= cb.x ? [a, b] : [b, a], mid = (ca.x + cb.x) / 2;
        out[l] = { ...out[l], x1: Math.min(out[l].x1, mid) }; out[r] = { ...out[r], x0: Math.max(out[r].x0, mid) };
      } else {
        const [t, d] = ca.y <= cb.y ? [a, b] : [b, a], mid = (ca.y + cb.y) / 2;
        out[t] = { ...out[t], y1: Math.min(out[t].y1, mid) }; out[d] = { ...out[d], y0: Math.max(out[d].y0, mid) };
      }
      continue;
    }
    // split along the axis where the drawn things are apart (the wider gap)
    const gapX = Math.max(ob.x0 - oa.x1, oa.x0 - ob.x1), gapY = Math.max(ob.y0 - oa.y1, oa.y0 - ob.y1);
    if (gapX >= gapY) {
      const [l, r] = oa.x1 <= ob.x0 ? [a, b] : [b, a];
      const mid = (boxes[l]!.x1 + boxes[r]!.x0) / 2;
      out[l] = { ...out[l], x1: Math.min(out[l].x1, mid) }; out[r] = { ...out[r], x0: Math.max(out[r].x0, mid) };
    } else {
      const [t, d] = oa.y1 <= ob.y0 ? [a, b] : [b, a];
      const mid = (boxes[t]!.y1 + boxes[d]!.y0) / 2;
      out[t] = { ...out[t], y1: Math.min(out[t].y1, mid) }; out[d] = { ...out[d], y0: Math.max(out[d].y0, mid) };
    }
  }
  return out;
}

// ── The speech bubble never covers a thing to tap (12/18: "Nye m iko uhie." hid the black + yellow cups) ──────────

const CORNERS: CSSProperties[] = [
  { left: '2%', top: '2%', right: 'auto', bottom: 'auto' },
  { right: '2%', top: '2%', left: 'auto', bottom: 'auto' },
  { left: '2%', bottom: '2%', right: 'auto', top: 'auto' },
  { right: '2%', bottom: '2%', left: 'auto', top: 'auto' },
];
const AUTO: CSSProperties = { left: 'auto', right: 'auto', top: 'auto', bottom: 'auto' };

/** Measures the bubble at its own place and at the four corners of the scene, and returns the style of the first place
 *  that covers no tap box (else the one that covers least). `boxes` in % of the stage; `key` = when to look again. */
export function useClearBubble(stage: RefObject<HTMLElement | null>, bubble: RefObject<HTMLElement | null>, home: CSSProperties,
  boxes: Box[], key: string): CSSProperties {
  const spots = [{ ...AUTO, ...home }, ...CORNERS];
  const [best, setBest] = useState(0);
  useLayoutEffect(() => {
    const st = stage.current, el = bubble.current;
    if (!st || !el) return;
    const S = st.getBoundingClientRect();
    if (!S.width || !S.height) return;
    const saved = el.getAttribute('style') ?? '';
    let pick = 0, least = Infinity;
    spots.forEach((pos, i) => {
      if (least === 0) return;
      Object.assign(el.style, AUTO, pos);
      const r = el.getBoundingClientRect();
      const b = { x0: (r.left - S.left) / S.width * 100 - 1, x1: (r.right - S.left) / S.width * 100 + 1, y0: (r.top - S.top) / S.height * 100 - 1, y1: (r.bottom - S.top) / S.height * 100 + 1 };
      const cover = boxes.reduce((t, q) => t + Math.max(0, Math.min(b.x1, q.x1) - Math.max(b.x0, q.x0)) * Math.max(0, Math.min(b.y1, q.y1) - Math.max(b.y0, q.y0)), 0);
      if (cover < least - 0.01) { least = cover; pick = i; }
    });
    el.setAttribute('style', saved);
    setBest(pick);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [key]);
  return spots[best] ?? spots[0];
}
