// ── First view: the Blender Africa map you drag around ───────────────────────
// One big rendered picture (art/blender/africa_map.py) with a little village per
// language. It opens zoomed out (the whole continent on desktop); drag / swipe to
// pan (with a glide), zoom with + / −, the mouse wheel or a two-finger pinch.
// Zoomed out it is a map of COUNTRIES (names, tap one); tapping a country flies in to
// it and shows the LANGUAGES there (village tags + a card listing them). Tap a village
// to open its card; "Start learning" picks that language. Pins and country outlines
// come from africa.json (art/blender/africa_map.py + africa_outlines.py).
import { useEffect, useRef, useState } from 'react';
import mapLayout from '@/features/world/art/africa.json';
import { languages } from '@/data/languages';
import { flagShapes } from './africaFlags';
import './AfricaDragMap.css';

interface Props {
  onSelectLanguage?: (languageId: string) => void;
  userProgressMap?: Record<string, { completedLessons: string[] }>;
}

type Village = { x: number; y: number; top: number };
type Country = { name: string; x: number; y: number; size: number; path: string; box: number[] };
const LAYOUT = mapLayout as unknown as {
  image: string; width: number; height: number;
  villages: Record<string, Village>; countries: Record<string, Country>;
};
const ASPECT = LAYOUT.height / LAYOUT.width;
const START_ON = 'igbo';                    // the village whose tag gets the "world" marker
const VILLAGE_R = 0.019;                    // village disc radius as a share of the map width: tags stand just behind it
const MAX_W = LAYOUT.width;                 // never zoom past the render's own pixels

const FAR_W = 1500;                         // below this width the tags get smaller
const LANG_W = 1700;                        // narrower than this = the countries view; wider = languages

// Shorter names for the labels (the outline data uses long official ones)
const SHORT_NAME: Record<string, string> = {
  COD: 'DR Congo', COG: 'Congo', TZA: 'Tanzania', CAF: 'Central African Rep.', CIV: "Côte d'Ivoire",
  SWZ: 'Eswatini', GNB: 'Guinea-Bissau', ESH: 'Western Sahara', GNQ: 'Eq. Guinea',
};
const countryName = (iso: string) => SHORT_NAME[iso] ?? LAYOUT.countries[iso]?.name ?? iso;

// Which languages are spoken in which country (languages.ts names -> outline ISO codes)
const NAME_TO_ISO: Record<string, string> = { Tanzania: 'TZA', DRC: 'COD', 'Republic of Congo': 'COG', Gambia: 'GMB' };
for (const [iso, c] of Object.entries(LAYOUT.countries)) { NAME_TO_ISO[c.name] = iso; NAME_TO_ISO[countryName(iso)] = iso; }
const LANGS_IN: Record<string, string[]> = {};
for (const l of languages) {
  for (const name of l.countries) {
    const iso = NAME_TO_ISO[name];
    if (iso) (LANGS_IN[iso] ??= []).push(l.id);
  }
}
LANGS_IN.ABV = LANGS_IN.SOM ?? [];          // Somaliland: Somali

/** Smallest shown width: the whole continent fits, on phones too (12/08, user: "on mobile it should
 *  be zoomed out, I can see the whole map more vs swiping"). Pinch or + to go closer. */
function minWidth(vw: number, vh: number) {
  return Math.min(vw, vh / ASPECT);
}

/** A phone or tablet: one finger scrolls the page, two fingers move the map. */
const COARSE = typeof window !== 'undefined' && window.matchMedia('(pointer: coarse)').matches;

export function AfricaDragMap({ onSelectLanguage, userProgressMap = {} }: Props) {
  const viewRef = useRef<HTMLDivElement>(null);
  const layerRef = useRef<HTMLDivElement>(null);
  const [mapW, setMapW] = useState(() => minWidth(window.innerWidth, window.innerHeight - 70));
  const wRef = useRef(mapW);                // live width for handlers (state lags a render)
  const [picked, setPicked] = useState<string | null>(null);
  const [country, setCountry] = useState<string | null>(null);
  const [hint, setHint] = useState(true);
  // Names / Flags switch (12/15): the countries view shows each country's flag instead of its name
  const [flags, setFlags] = useState(() => localStorage.getItem('afroslang_map_flags') !== '0');   // flags by default (user 12/15)
  // "Click a flag to learn" typed out above the map until the first country tap (12/15, user)
  const [tapped, setTapped] = useState(false);
  const flipFlags = (on: boolean) => { setFlags(on); localStorage.setItem('afroslang_map_flags', on ? '1' : '0'); };
  const pos = useRef({ x: 0, y: 0 });
  const vel = useRef({ x: 0, y: 0 });
  const tapTimer = useRef(0);
  const drag = useRef<{ id: number; sx: number; sy: number; px: number; py: number; t: number; moved: boolean } | null>(null);
  const pointers = useRef(new Map<number, { x: number; y: number }>());
  const pinch = useRef<{ d: number; w: number; mx: number; my: number } | null>(null);
  const glide = useRef(0);
  const wasDrag = useRef(false);

  const mapH = mapW * ASPECT;
  // Country names shrink with the map (12/08, user: "the names are too big on my phone"); when the whole
  // continent is small, the small countries drop their names (tap or zoom in to see them).
  const labelK = Math.max(0.55, Math.min(1, mapW / 1100));
  const labelMin = mapW < 600 ? 14 : mapW < 1000 ? 6 : 2.5;

  const viewSize = () => {
    const v = viewRef.current;
    return v ? { vw: v.clientWidth, vh: v.clientHeight } : { vw: window.innerWidth, vh: window.innerHeight };
  };
  /** Keep the map covering the view; when it is smaller than the view, centre it. */
  const clampPos = (x: number, y: number, w = wRef.current) => {
    const { vw, vh } = viewSize();
    const h = w * ASPECT;
    const cx = w <= vw ? (vw - w) / 2 : Math.max(vw - w, Math.min(0, x));
    const cy = h <= vh ? (vh - h) / 2 : Math.max(vh - h, Math.min(0, y));
    return { x: cx, y: cy };
  };
  const apply = () => {
    const l = layerRef.current;
    if (!l) return;
    l.style.transform = `translate3d(${pos.current.x}px, ${pos.current.y}px, 0)`;
  };
  const moveTo = (x: number, y: number) => { pos.current = clampPos(x, y); apply(); };

  /** Zoom to width w, keeping the screen point (fx, fy) over the same spot of the map. */
  const zoomTo = (w: number, fx: number, fy: number) => {
    const { vw, vh } = viewSize();
    const nw = Math.max(minWidth(vw, vh), Math.min(MAX_W, w));
    const k = nw / wRef.current;
    if (Math.abs(k - 1) < 1e-4) return;
    const p = { x: fx - (fx - pos.current.x) * k, y: fy - (fy - pos.current.y) * k };
    wRef.current = nw;
    pos.current = clampPos(p.x, p.y, nw);
    // size + position change together, so the layer never jumps for a frame
    const l = layerRef.current;
    if (l) { l.style.width = `${nw}px`; l.style.height = `${nw * ASPECT}px`; }
    apply();
    setMapW(nw);
    setHint(false);
  };
  /** Animate to width w with the map point (sx, sy) (shares of the picture) at view spot (ax, ay). */
  const flyTo = (w: number, sx: number, sy: number, ax = 0.5, ay = 0.5, ms = 650) => {
    const { vw, vh } = viewSize();
    stopGlide();
    const w0 = wRef.current;
    // the map point currently at the anchor spot, so the move starts from where we are
    const s0 = { x: (vw * ax - pos.current.x) / w0, y: (vh * ay - pos.current.y) / (w0 * ASPECT) };
    const w1 = Math.max(minWidth(vw, vh), Math.min(MAX_W, w));
    const t0 = performance.now();
    const step = (now: number) => {
      const k = Math.min(1, (now - t0) / ms), e = k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2;
      const cw = w0 * Math.pow(w1 / w0, e);
      const cx = s0.x + (sx - s0.x) * e, cy = s0.y + (sy - s0.y) * e;
      wRef.current = cw;
      const l = layerRef.current;
      if (l) { l.style.width = `${cw}px`; l.style.height = `${cw * ASPECT}px`; }
      pos.current = clampPos(vw * ax - cx * cw, vh * ay - cy * cw * ASPECT, cw);
      apply();
      setMapW(cw);
      glide.current = k < 1 ? requestAnimationFrame(step) : 0;
    };
    glide.current = requestAnimationFrame(step);
  };

  /** Tap a country: fly in so it fills most of the view, then list its languages. */
  const pickCountry = (iso: string) => {
    const c = LAYOUT.countries[iso];
    if (!c) return;
    setCountry(iso); setPicked(null); setHint(false); setTapped(true);
    const { vw, vh } = viewSize();
    const [x0, y0, x1, y1] = c.box;
    const fit = Math.min((vw * 0.7) / Math.max(0.01, x1 - x0), (vh * 0.6) / (Math.max(0.01, y1 - y0) * ASPECT));
    // phones stop a step back so the neighbours (and their villages) stay in view
    const target = vw < 700 ? Math.min(fit, 2400) : fit;
    flyTo(Math.max(LANG_W * 1.1, target), (x0 + x1) / 2, (y0 + y1) / 2, 0.5, vw < 700 ? 0.35 : 0.45);
  };

  /** Back out to the whole continent (countries view). */
  const showAll = () => {
    const { vw, vh } = viewSize();
    setPicked(null); setCountry(null);
    flyTo(minWidth(vw, vh), 0.5, 0.5);
  };

  const zoomBy = (factor: number) => {
    const { vw, vh } = viewSize();
    stopGlide();
    zoomTo(wRef.current * factor, vw / 2, vh / 2);
  };

  // Start zoomed out and centred; keep it valid when the window changes size.
  useEffect(() => {
    const { vw, vh } = viewSize();
    const w = minWidth(vw, vh);
    wRef.current = w; setMapW(w);
    // every screen opens on the whole continent, centred
    pos.current = clampPos(0, 0, w);
    apply();
    const onResize = () => {
      const { vw: nvw, vh: nvh } = viewSize();
      const nw = Math.max(minWidth(nvw, nvh), Math.min(MAX_W, wRef.current));
      wRef.current = nw; setMapW(nw);
      pos.current = clampPos(pos.current.x, pos.current.y, nw); apply();
    };
    window.addEventListener('resize', onResize);
    return () => window.removeEventListener('resize', onResize);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  // Mouse wheel / trackpad zoom around the cursor (needs a non-passive listener).
  useEffect(() => {
    const v = viewRef.current;
    if (!v) return;
    const onWheel = (e: WheelEvent) => {
      // the landing page scrolls (12/16): a plain wheel scrolls the page; ctrl + wheel (and a trackpad pinch,
      // which the browser sends as ctrl + wheel) zooms the map
      if (!e.ctrlKey) return;
      e.preventDefault();
      stopGlide();
      const r = v.getBoundingClientRect();
      zoomTo(wRef.current * Math.pow(1.0015, -e.deltaY), e.clientX - r.left, e.clientY - r.top);
    };
    v.addEventListener('wheel', onWheel, { passive: false });
    return () => v.removeEventListener('wheel', onWheel);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const stopGlide = () => { cancelAnimationFrame(glide.current); glide.current = 0; };

  const pinchInfo = () => {
    const [a, b] = [...pointers.current.values()];
    const r = viewRef.current!.getBoundingClientRect();
    return { d: Math.hypot(a.x - b.x, a.y - b.y), mx: (a.x + b.x) / 2 - r.left, my: (a.y + b.y) / 2 - r.top };
  };

  const onPointerDown = (e: React.PointerEvent) => {
    if ((e.target as HTMLElement).closest('.adm-card, .adm-zoom')) return;
    stopGlide();
    pointers.current.set(e.pointerId, { x: e.clientX, y: e.clientY });
    if (pointers.current.size === 2) {
      // second finger: switch from dragging to pinching
      const pi = pinchInfo();
      pinch.current = { d: pi.d, w: wRef.current, mx: pi.mx, my: pi.my };
      wasDrag.current = true;
      drag.current = null;
      viewRef.current?.setPointerCapture(e.pointerId);
      return;
    }
    // a new one-finger gesture: forget the last drag. A touch drag fires no click, so the flag used to stay set
    // and swallowed the NEXT tap (drag, tap = nothing, tap again = works; 12/15)
    wasDrag.current = false;
    drag.current = { id: e.pointerId, sx: e.clientX, sy: e.clientY, px: pos.current.x, py: pos.current.y, t: performance.now(), moved: false };
    vel.current = { x: 0, y: 0 };
  };
  const onPointerMove = (e: React.PointerEvent) => {
    if (pointers.current.has(e.pointerId)) pointers.current.set(e.pointerId, { x: e.clientX, y: e.clientY });
    if (pinch.current && pointers.current.size >= 2) {
      const { d, mx, my } = pinchInfo();
      zoomTo(pinch.current.w * (d / Math.max(1, pinch.current.d)), mx, my);
      // two fingers also MOVE the map (one finger scrolls the page on phones, 12/16)
      moveTo(pos.current.x + mx - pinch.current.mx, pos.current.y + my - pinch.current.my);
      pinch.current.mx = mx; pinch.current.my = my;
      return;
    }
    const d = drag.current;
    if (!d || d.id !== e.pointerId) return;
    const dx = e.clientX - d.sx, dy = e.clientY - d.sy;
    // a finger wobbles a few px even on a tap: count it as a drag only past 16 px (a mouse: 6 px), or one tap on
    // a country was taken for a drag and swallowed, so phones needed a second tap (12/15)
    if (!d.moved && Math.hypot(dx, dy) > (e.pointerType === 'mouse' ? 6 : 16)) {
      d.moved = true;
      if (e.pointerType === 'mouse') viewRef.current?.setPointerCapture(e.pointerId);
      if (e.pointerType !== 'mouse') return;     // a finger: the page scrolls (touch-action pan-y), the map stays
      setHint(false);
    }
    if (!d.moved || e.pointerType !== 'mouse') return;
    const now = performance.now(), dt = Math.max(1, now - d.t);
    const prev = pos.current;
    moveTo(d.px + dx, d.py + dy);
    vel.current = { x: (pos.current.x - prev.x) / dt, y: (pos.current.y - prev.y) / dt };
    d.t = now;
  };
  const onPointerUp = (e: React.PointerEvent) => {
    pointers.current.delete(e.pointerId);
    if (pinch.current) {
      if (pointers.current.size < 2) pinch.current = null;
      return;
    }
    const d = drag.current;
    if (!d || d.id !== e.pointerId) return;
    drag.current = null;
    if (d.moved && e.pointerType !== 'mouse') return;   // a one-finger swipe scrolled the page: no tap, no glide
    if (!d.moved) {
      // A finger tap that wobbled past the browser's own tap slop gets no click event: give it one ourselves,
      // on what was under the finger at touch-down, unless the browser's click arrives first (onClickCapture).
      if (e.pointerType !== 'mouse') {
        const x = d.sx, y = d.sy;
        window.clearTimeout(tapTimer.current);
        tapTimer.current = window.setTimeout(() => {
          const el = document.elementFromPoint(x, y);
          if (el && viewRef.current?.contains(el)) el.dispatchEvent(new MouseEvent('click', { bubbles: true, cancelable: true, clientX: x, clientY: y }));
        }, 80);
      }
      return;
    }
    // Glide out with the release speed.
    let last = performance.now();
    const step = (now: number) => {
      const dt = now - last; last = now;
      vel.current.x *= Math.pow(0.94, dt / 16); vel.current.y *= Math.pow(0.94, dt / 16);
      moveTo(pos.current.x + vel.current.x * dt, pos.current.y + vel.current.y * dt);
      glide.current = Math.hypot(vel.current.x, vel.current.y) > 0.02 ? requestAnimationFrame(step) : 0;
    };
    glide.current = requestAnimationFrame(step);
  };
  // The browser took the touch to scroll the page: forget it (it is not a tap, 12/16).
  const onPointerCancel = (e: React.PointerEvent) => {
    pointers.current.delete(e.pointerId);
    if (pointers.current.size < 2) pinch.current = null;
    if (drag.current?.id === e.pointerId) drag.current = null;
  };
  useEffect(() => stopGlide, []);

  // Swallow the click that ends a drag or pinch so a pin under the finger doesn't open.
  const onPointerUpCapture = () => { if (drag.current?.moved) wasDrag.current = true; };
  const onClickCapture = (e: React.MouseEvent) => {
    if (e.isTrusted) window.clearTimeout(tapTimer.current);   // the browser's own click came: no stand-in click
    if (wasDrag.current && !(e.target as HTMLElement).closest('.adm-zoom')) { e.stopPropagation(); e.preventDefault(); }
    wasDrag.current = false;
  };

  const pickVillage = (id: string) => {
    setPicked(id); setCountry(null); setHint(false);
    const v = viewRef.current, s = LAYOUT.villages[id];
    if (!v || !s) return;
    // Glide the village into view, a little above centre so the card fits below.
    const w = wRef.current, h = w * ASPECT;
    const from = { ...pos.current };
    const to = clampPos(v.clientWidth / 2 - s.x * w, v.clientHeight * 0.4 - s.y * h);
    const t0 = performance.now();
    stopGlide();
    const step = (now: number) => {
      const k = Math.min(1, (now - t0) / 450), e = 1 - Math.pow(1 - k, 3);
      moveTo(from.x + (to.x - from.x) * e, from.y + (to.y - from.y) * e);
      glide.current = k < 1 ? requestAnimationFrame(step) : 0;
    };
    glide.current = requestAnimationFrame(step);
  };

  const lang = picked ? languages.find(l => l.id === picked) : null;
  const done = (id: string) => userProgressMap[id]?.completedLessons.length ?? 0;
  const { vw: curVw, vh: curVh } = viewSize();
  const atMin = mapW <= minWidth(curVw, curVh) + 1;
  const atMax = mapW >= MAX_W - 1;
  const far = mapW < LANG_W;                // countries view

  return (
    <section className={`adm${lang || country ? ' adm--card' : ''}${mapW < FAR_W ? ' adm--far' : ''}${far ? ' adm--countries' : ' adm--languages'}`} aria-label="Map of Africa: pick a language">
      <div
        ref={viewRef}
        className="adm-view"
        onPointerDown={onPointerDown}
        onPointerMove={onPointerMove}
        onPointerUpCapture={onPointerUpCapture}
        onPointerUp={onPointerUp}
        onPointerCancel={onPointerCancel}
        onClickCapture={onClickCapture}
      >
        <div ref={layerRef} className="adm-layer" style={{ width: mapW, height: mapH }}>
          <img className="adm-img" src={LAYOUT.image} alt="" draggable={false} />
          {flags && (
            <svg className={`adm-flags${far ? '' : ' adm-flags--off'}`} viewBox="0 0 1000 1000" preserveAspectRatio="none" aria-hidden="true">
              <defs>
                {Object.entries(LAYOUT.countries).map(([iso, c]) => <clipPath key={iso} id={`adm-cf-${iso}`}><path d={c.path} /></clipPath>)}
              </defs>
              {Object.entries(LAYOUT.countries).map(([iso, c]) => {
                const [x0, y0, x1, y1] = c.box;
                const k = Math.max((x1 - x0) / 30, ((y1 - y0) * ASPECT) / 20);          // cover the country's box, flag kept 3:2
                const sx = k * 1000, sy = (k * 1000) / ASPECT;
                const tx = ((x0 + x1) / 2) * 1000 - 15 * sx, ty = ((y0 + y1) / 2) * 1000 - 10 * sy;
                return (
                  <g key={iso} clipPath={`url(#adm-cf-${iso})`}>
                    <g transform={`translate(${tx} ${ty}) scale(${sx} ${sy})`}>{flagShapes(iso)}</g>
                  </g>
                );
              })}
              {Object.entries(LAYOUT.countries).map(([iso, c]) => <path key={`b-${iso}`} d={c.path} className="adm-flag-edge" vectorEffect="non-scaling-stroke" />)}
            </svg>
          )}
          <svg className="adm-countries" viewBox="0 0 1000 1000" preserveAspectRatio="none" aria-hidden="true">
            {Object.entries(LAYOUT.countries).map(([iso, c]) => (
              <path
                key={iso}
                d={c.path}
                className={`adm-country${country === iso ? ' adm-country--on' : ''}${LANGS_IN[iso]?.length ? ' adm-country--has' : ''}`}
                vectorEffect="non-scaling-stroke"
                onClick={() => pickCountry(iso)}
              />
            ))}
          </svg>
          {far && !flags && Object.entries(LAYOUT.countries).map(([iso, c]) => (
            c.size < labelMin || iso === 'ABV' ? null : (
              <span
                key={`n-${iso}`}
                className="adm-cname"
                style={{ left: `${c.x * 100}%`, top: `${c.y * 100}%`, fontSize: Math.max(7, Math.min(19, 8.5 + Math.sqrt(c.size) * 0.75) * labelK) }}
              >
                {countryName(iso)}
              </span>
            )
          ))}
          {Object.entries(LAYOUT.villages).map(([id, v]) => {
            const meta = languages.find(l => l.id === id);
            if (!meta) return null;
            const n = done(id);
            return (
              <button
                key={id}
                className={`adm-pin${picked === id ? ' adm-pin--on' : ''}${id === START_ON ? ' adm-pin--world' : ''}`}
                style={{ left: `${v.x * 100}%`, top: `${(v.y - VILLAGE_R / ASPECT) * 100}%` }}
                onClick={() => pickVillage(id)}
              >
                <span className="adm-pin-tag">
                  {meta.name}
                  {n > 0 && <span className="adm-pin-done">{n}</span>}
                </span>
                <span className="adm-pin-stem" />
              </button>
            );
          })}
        </div>
      </div>

      {/* 12/16 user: the tagline moved under the logo animation (LandingPage), as plain text */}

      {!far && (
        <button className="adm-back" onClick={showAll}>← All of Africa</button>
      )}

      {far && !country && !lang && !tapped && <TypeCue key={flags ? 'f' : 'n'} words={flags ? 'flag' : 'country'} />}
      <div className="adm-flip" role="group" aria-label="Map look">
        <button className={flags ? '' : 'on'} aria-pressed={!flags} onClick={() => flipFlags(false)}>Names</button>
        <button className={flags ? 'on' : ''} aria-pressed={flags} onClick={() => flipFlags(true)}>Flags</button>
      </div>
      <div className="adm-zoom" role="group" aria-label="Zoom">
        <button onClick={() => zoomBy(1.5)} disabled={atMax} aria-label="Zoom in">+</button>
        <button onClick={() => zoomBy(1 / 1.5)} disabled={atMin} aria-label="Zoom out">−</button>
      </div>

      {hint && <div className="adm-hint">{COARSE ? (far ? 'Tap a country · two fingers move the map' : 'Two fingers move the map · tap a village') : (far ? 'Tap a country · drag the map' : 'Drag the map · tap a village')}</div>}

      {country && !lang && (
        <div className="adm-card" role="dialog" aria-label={countryName(country)}>
          <button className="adm-card-x" onClick={() => setCountry(null)} aria-label="Close">×</button>
          <h3>{countryName(country)}</h3>
          {(LANGS_IN[country] ?? []).length > 0 ? (
            <>
              <p>Languages you can learn here:</p>
              <div className="adm-card-langs">
                {(LANGS_IN[country] ?? []).map(id => {
                  const meta = languages.find(l => l.id === id);
                  return meta ? (
                    <button key={id} className="adm-card-lang" onClick={() => pickVillage(id)}>
                      {meta.name}
                      {done(id) > 0 && <span className="adm-pin-done">{done(id)}</span>}
                    </button>
                  ) : null;
                })}
              </div>
            </>
          ) : (
            <p>No course here yet. More languages are coming!</p>
          )}
        </div>
      )}

      {lang && (
        <div className="adm-card" role="dialog" aria-label={lang.name}>
          <button className="adm-card-x" onClick={() => setPicked(null)} aria-label="Close">×</button>
          <h3>{lang.name}</h3>
          <p>Spoken in {lang.countries.join(', ')}</p>
          {done(lang.id) > 0 && <p className="adm-card-progress">{done(lang.id)} lessons done</p>}
          <button className="adm-card-go" onClick={() => onSelectLanguage?.(lang.id)}>
            {done(lang.id) > 0 ? 'Keep learning' : 'Start learning'}
          </button>
        </div>
      )}
    </section>
  );
}

/** "Click a flag to learn", typed letter by letter in chunky 3D letters, one bright colour per word (black outline + depth). */
const CUE_COLS = ['#ffd21f', '#ffffff', '#ff2d55', '#2ee06b', '#ff5fb8'];
function TypeCue({ words }: { words: string }) {
  const touch = typeof window !== 'undefined' && window.matchMedia('(pointer: coarse)').matches;
  const full = `${touch ? 'Tap' : 'Click'} a ${words} to learn`;
  const [n, setN] = useState(0);
  // type it out, keep it ~10 s, backspace it away, then it is gone (12/16, user)
  const [gone, setGone] = useState(false);
  useEffect(() => {
    const still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    let k = still ? full.length : 0, dir = 1, t = 0;
    setN(k);
    const tick = () => {
      if (still) { setGone(true); return; }
      k += dir; setN(k);
      if (k <= 0 && dir < 0) { setGone(true); return; }
      let wait = dir > 0 ? 75 : 35;
      if (k >= full.length) { dir = -1; wait = 10000; }
      t = window.setTimeout(tick, wait);
    };
    t = window.setTimeout(tick, still ? 10000 : 75);
    return () => window.clearTimeout(t);
  }, [full]);
  if (gone) return null;
  let w = 0;
  const chars = [...full.slice(0, n)].map((ch, i) => {
    if (ch === ' ') { w++; return ' '; }
    return <span key={i} style={{ color: CUE_COLS[w % CUE_COLS.length] }}>{ch}</span>;
  });
  return (
    <div className="adm-cue" role="status" aria-label={full}>
      <span aria-hidden="true">{chars}<i className="adm-cue-caret" /></span>
    </div>
  );
}
