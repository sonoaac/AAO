// ── The logo scroll section under the map (12/16, user) ─────────────────────────────────────────────────────
// Scrolling plays it: "54" drops onto the carton (squash + bounce, 12/16), the glass carton pours its bissap up the straw into "ling" (frames 1-68), the empty carton
// spins round to its back (69-96), then the INGREDIENTS label grows out of the carton into a real-text card next to
// the logo (the picture slides aside, never zoomed, so 54LING is never cut off). Frames: art/blender/logo_carton_anim.py (pour + spin) ->
// public/logo_scroll/NN.webp; the label's box in the last frame: logoScroll.json. Frames load only when the section
// comes near, and people who turn motion off get the last frame + the text, no scroll play.
// LINES are PLACEHOLDERS (the user sends the real text later); keep them in step with art/blender/carton_label.py.
import { useEffect, useRef, useState } from 'react';
import info from './logoScroll.json';
import './LogoScroll.css';

const TITLE = 'INGREDIENTS';
const LINES = ['54 countries', '15 languages', 'real home cooking', 'no sign-in, free'];

const TOTAL = info.pour + info.spin;
const src = (n: number) => `/logo_scroll/${String(n).padStart(3, '0')}.webp`;
const clamp = (v: number, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const ease = (t: number) => t * t * (3 - 2 * t);
// share of the scroll for each part
const POUR_END = 0.56, SPIN_END = 0.76, ZOOM_END = 0.91;   // the pour part starts with "54" dropping in (frames 1-20)

export function LogoScroll() {
  const sec = useRef<HTMLElement>(null);
  const cv = useRef<HTMLCanvasElement>(null);
  const zoomer = useRef<HTMLDivElement>(null);
  const card = useRef<HTMLDivElement>(null);
  const frames = useRef<HTMLImageElement[]>([]);
  const drawn = useRef(-1);
  const [still] = useState(() => window.matchMedia('(prefers-reduced-motion: reduce)').matches);

  useEffect(() => {
    const el = sec.current, c = cv.current;
    if (!el || !c) return;
    const ctx = c.getContext('2d');
    let raf = 0, started = false;

    const draw = (n: number) => {
      // the nearest frame that has loaded (they arrive in order, so early scrolling never shows a blank)
      let k = n;
      while (k > 0 && !frames.current[k - 1]?.complete) k--;
      const im = frames.current[k - 1];
      if (!ctx || !im || !im.complete || k === drawn.current) return;
      drawn.current = k;
      ctx.clearRect(0, 0, c.width, c.height);
      ctx.drawImage(im, 0, 0, c.width, c.height);
    };

    const update = () => {
      raf = 0;
      const r = el.getBoundingClientRect(), vh = window.innerHeight;
      const p = still ? 1 : clamp(-r.top / Math.max(1, r.height - vh));
      const n = p < POUR_END ? 1 + Math.round((p / POUR_END) * (info.pour - 1))
        : p < SPIN_END ? info.pour + Math.round(((p - POUR_END) / (SPIN_END - POUR_END)) * info.spin)
        : TOTAL;
      draw(clamp(n, 1, TOTAL));
      // 12/16 user: "on zoom in try not to cut out 54ling texts": the picture is never blown up. It slides aside
      // (up on a tall screen, left on a wide one) and the label grows out of the carton into a real-text card beside
      // it (below / to the right), so 54 + LING stay whole on every screen.
      const z = ease(clamp((p - SPIN_END) / (ZOOM_END - SPIN_END)));
      const box = zoomer.current, cd = card.current, lb = info.label;
      if (box && cd) {
        const vw = window.innerWidth, w = box.offsetWidth, h = box.offsetHeight, gap = 18;
        const tall = vh > vw * 1.1;
        const cw = tall ? Math.min(vw * 0.86, 400) : Math.min(380, (vw - w) * 0.9, vw * 0.42);
        cd.style.width = `${cw}px`;
        const ch = cd.offsetHeight;
        // where the picture ends up (its own size may shrink a little if the screen is short) and where the card goes
        let k = 1, dx = 0, dy = 0, cx: number, cy: number;
        if (tall) {
          k = Math.min(1, (vh - ch - gap - 24) / h);
          const top = (vh - (h * k + gap + ch)) / 2;
          dy = top - (vh - h * k) / 2;
          cx = (vw - cw) / 2; cy = top + h * k + gap;
        } else {
          k = Math.min(1, (vw - cw - gap - 24) / w);
          const left = (vw - (w * k + gap + cw)) / 2;
          dx = left - (vw - w * k) / 2;
          cx = left + w * k + gap; cy = (vh - ch) / 2;
        }
        const kk = 1 + (k - 1) * z;
        box.style.transform = `translate(${dx * z}px, ${dy * z}px) scale(${kk})`;
        // the label's spot on screen now: the card starts there, at the label's size, and grows to its place
        const r = box.getBoundingClientRect(), st = box.parentElement!.getBoundingClientRect();
        const lx = r.left - st.left + lb.x * r.width, ly = r.top - st.top + lb.y * r.height, lw = lb.w * r.width;
        const t = ease(clamp((p - SPIN_END - 0.02) / (ZOOM_END - SPIN_END - 0.02)));
        const sc = (lw / cw) + (1 - lw / cw) * t;
        cd.style.transform = `translate(${lx + (cx - lx) * t}px, ${ly + (cy - ly) * t}px) scale(${sc})`;
        cd.style.opacity = String(clamp((p - SPIN_END - 0.01) / 0.03));
      }
    };
    const onScroll = () => { if (!raf) raf = requestAnimationFrame(update); };

    const start = () => {
      if (started) return;
      started = true;
      const first = still ? [TOTAL] : Array.from({ length: TOTAL }, (_, i) => i + 1);
      frames.current = [];
      first.forEach((n, i) => {
        const im = new Image();
        im.decoding = 'async';
        im.onload = () => { drawn.current = -1; onScroll(); };
        im.src = src(n);
        frames.current[(still ? TOTAL : n) - 1] = im;
        if (still && i === 0) for (let j = 0; j < TOTAL - 1; j++) frames.current[j] = im;
      });
      window.addEventListener('scroll', onScroll, { passive: true });
      window.addEventListener('resize', onScroll);
      onScroll();
    };
    // load the frames only when the section is near (they are not part of the first page load)
    const io = new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)) { start(); io.disconnect(); } }, { rootMargin: '600px 0px' });
    io.observe(el);
    return () => { io.disconnect(); cancelAnimationFrame(raf); window.removeEventListener('scroll', onScroll); window.removeEventListener('resize', onScroll); };
  }, [still]);

  return (
    <section ref={sec} className={`lsx${still ? ' lsx--still' : ''}`} aria-label="54ling: what's inside">
      <div className="lsx-stage">
        <div ref={zoomer} className="lsx-zoom">
          <canvas ref={cv} className="lsx-canvas" width={400} height={400} aria-hidden="true" />
        </div>
        <div ref={card} className="lsx-label">
          <h2 className="lsx-title">{TITLE}</h2>
          <ul className="lsx-lines">{LINES.map(t => <li key={t}>{t}</li>)}</ul>
        </div>
      </div>
    </section>
  );
}
