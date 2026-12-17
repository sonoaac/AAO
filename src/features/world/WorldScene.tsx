// ── The neighbourhood scene ──────────────────────────────────────────────────
// Destination-based movement: tap an unlocked place, your character walks the
// road to it, and that place's lessons open. No free movement.
import { memo, useCallback, useEffect, useMemo, useRef, useState } from 'react';
import type { Lesson, Stage } from '../../types';
import type { PlaceDef, WorldDef } from './worlds';
import { Backdrop, Building, GrainOverlay, HOSTS, Palm, Person, PLACE_HEIGHT, PLAYER_LOOK, C } from './SceneArt';
import './WorldScene.css';

interface WorldSceneProps {
  world: WorldDef;
  stages: Stage[];
  isEnglish: boolean;
  isLessonCompleted: (lessonId: string) => boolean;
  isLessonUnlocked: (lesson: Lesson) => boolean;
  onStartLesson: (lesson: Lesson) => void;
  /** A stage with its own interactive view (Igbo stage 1: the village path) shows it instead of the panel. */
  renderStage?: (stageIndex: number, start: (lesson: Lesson) => void, close: () => void) => React.ReactNode | null;
}

type PlaceState = 'locked' | 'open' | 'next' | 'done';

const SPEED = 240;                                   // viewBox units per second
const depth = (y: number) => 0.6 + 0.4 * Math.min(1, Math.max(0, (y - 200) / 420));
// Rendered (orthographic) worlds have no perspective: one size everywhere.
const sizeAt = (world: WorldDef, y: number) => world.art ? world.art.personScale : depth(y) * 1.05;
const posKey = (lang: string) => `afroslang_world_place_${lang}`;

const PALMS: [number, number, number, number][] = [   // x, y, size, lean
  [60, 470, 0.95, 1], [255, 625, 1.05, -1], [470, 628, 1.1, 1], [925, 575, 1.0, -1],
  [945, 345, 0.8, -1], [205, 335, 0.78, 1], [110, 262, 0.7, -1], [705, 282, 0.72, 1],
  [960, 215, 0.62, -1], [262, 212, 0.6, 1], [930, 445, 0.86, 1], [420, 430, 0.74, -1],
];

export function WorldScene({ world, stages, isEnglish, isLessonCompleted, isLessonUnlocked, onStartLesson, renderStage }: WorldSceneProps) {
  // ── Place states ──────────────────────────────────────────────────────────
  const states = useMemo(() => {
    const out: Record<string, PlaceState> = {};
    let nextGiven = false;
    for (const p of world.places) {
      const lessons = stages[p.stageIndex]?.lessons ?? [];
      const unlocked = lessons.length > 0 && isLessonUnlocked(lessons[0]);
      const done = lessons.length > 0 && lessons.every(l => isLessonCompleted(l.id));
      let st: PlaceState = !unlocked ? 'locked' : done ? 'done' : 'open';
      if (st === 'open' && !nextGiven) { st = 'next'; nextGiven = true; }
      out[p.id] = st;
    }
    return out;
  }, [world, stages, isLessonCompleted, isLessonUnlocked]);

  // ── Character position ────────────────────────────────────────────────────
  const startRoad = useMemo(() => {
    const saved = localStorage.getItem(posKey(world.languageId));
    const place = world.places.find(p => p.id === saved);
    if (place) return place.roadIndex;
    const firstOnScreen = world.road.findIndex(p => p[0] >= 24 && p[0] <= 976);
    return Math.max(0, firstOnScreen);
  }, [world]);

  const [roadAt, setRoadAt] = useState(startRoad);
  const [walking, setWalking] = useState(false);
  const [openPlace, setOpenPlace] = useState<PlaceDef | null>(null);
  const [toast, setToast] = useState<string | null>(null);

  const charRef = useRef<SVGGElement>(null);
  const scrollRef = useRef<HTMLDivElement>(null);
  const rafRef = useRef<number>(0);
  const flipRef = useRef(false);

  const placeCharacter = useCallback((x: number, y: number) => {
    const s = sizeAt(world, y);
    charRef.current?.setAttribute('transform', `translate(${x},${y}) scale(${flipRef.current ? -s : s},${s})`);
  }, [world]);

  const centreOn = useCallback((x: number, smooth: boolean) => {
    const el = scrollRef.current;
    if (!el) return;
    // the map covers the screen, so it can be bigger both ways: centre on the spot across, and in the middle top-down
    const left = el.scrollWidth > el.clientWidth ? (x / 1000) * el.scrollWidth - el.clientWidth / 2 : 0;
    const top = el.scrollHeight > el.clientHeight ? (el.scrollHeight - el.clientHeight) / 2 : 0;
    el.scrollTo({ left, top, behavior: smooth ? 'smooth' : 'auto' });
  }, []);

  useEffect(() => {
    const [x, y] = world.road[startRoad];
    placeCharacter(x, y);
    centreOn(x, false);
    return () => cancelAnimationFrame(rafRef.current);
  }, [world, startRoad, placeCharacter, centreOn]);

  useEffect(() => {
    if (!toast) return;
    const t = setTimeout(() => setToast(null), 2200);
    return () => clearTimeout(t);
  }, [toast]);

  const walkTo = (place: PlaceDef) => {
    if (walking) return;
    if (states[place.id] === 'locked') {
      // Always point at the place to finish now, not just the one before.
      const now = world.places.find(p => states[p.id] === 'next');
      setToast(isEnglish
        ? `Finish ${now ? now.localName : 'the place before'} first`
        : `Termine d'abord ${now ? now.localName : "l'étape d'avant"}`);
      return;
    }
    setOpenPlace(null);
    const from = roadAt, to = place.roadIndex;
    if (from === to) { setOpenPlace(place); return; }

    const step = from < to ? 1 : -1;
    const pts: [number, number][] = [];
    for (let i = from; i !== to + step; i += step) pts.push(world.road[i]);
    const lens = pts.slice(1).map((p, i) => Math.hypot(p[0] - pts[i][0], p[1] - pts[i][1]));
    const total = lens.reduce((a, b) => a + b, 0);
    const dur = Math.max(500, (total / SPEED) * 1000);

    setWalking(true);
    let t0 = 0;
    const tick = (now: number) => {
      if (!t0) t0 = now;
      const k = Math.min(1, (now - t0) / dur);
      let d = k * total, i = 0;
      while (i < lens.length - 1 && d > lens[i]) { d -= lens[i]; i++; }
      const a = pts[i], b = pts[i + 1];
      const f = lens[i] ? d / lens[i] : 1;
      if (b[0] !== a[0]) flipRef.current = b[0] < a[0];
      const x = a[0] + (b[0] - a[0]) * f, y = a[1] + (b[1] - a[1]) * f;
      placeCharacter(x, y);
      if (k < 1) {
        rafRef.current = requestAnimationFrame(tick);
      } else {
        setRoadAt(to);
        setWalking(false);
        setOpenPlace(place);
        localStorage.setItem(posKey(world.languageId), place.id);
        centreOn(x, true);
      }
    };
    rafRef.current = requestAnimationFrame(tick);
    centreOn(world.road[to][0], true);
  };

  // Stable handler so the memoised scene doesn't redraw on every render.
  const walkRef = useRef(walkTo);
  walkRef.current = walkTo;
  const pick = useCallback((p: PlaceDef) => walkRef.current(p), []);

  const nextPlace = world.places.find(p => states[p.id] === 'next');
  const placesDone = world.places.filter(p => states[p.id] === 'done').length;

  const startHere = (lesson: Lesson) => {
    if (openPlace) localStorage.setItem(posKey(world.languageId), openPlace.id);
    onStartLesson(lesson);
  };
  const ownView = openPlace ? renderStage?.(openPlace.stageIndex, startHere, () => setOpenPlace(null)) ?? null : null;

  return (
    <div className="ws-root">
      <div className="ws-hint">
        <strong>{isEnglish ? world.title : world.titleFr}</strong>
        <span>
          {walking
            ? (isEnglish ? 'Walking…' : 'En route…')
            : nextPlace
              ? (isEnglish ? `Next: ${nextPlace.localName} · tap a place to walk there` : `Prochain : ${nextPlace.localName} · touche un lieu pour y aller`)
              : (isEnglish ? 'Every place visited. Ọ dị mma!' : 'Tous les lieux visités. Ọ dị mma !')}
        </span>
        <span className="ws-hint-count">{placesDone}/{world.places.length}</span>
      </div>

      <div className="ws-scroll" ref={scrollRef}>
        <div className="ws-stage">
          <svg className="ws-svg" viewBox="0 0 1000 640" preserveAspectRatio="xMidYMid meet" role="img"
            aria-label={isEnglish ? world.title : world.titleFr}>
            <SceneStatic world={world} states={states} isEnglish={isEnglish} onPick={pick} />
            <g ref={charRef} className="ws-player" pointerEvents="none">
              <Person look={PLAYER_LOOK} walking={walking} />
            </g>
          </svg>
          <GrainOverlay />
        </div>
      </div>

      {toast && <div className="ws-toast" role="status">{toast}</div>}

      {ownView && openPlace && (
        <div className="ws-stage-view" role="dialog" aria-label={openPlace.localName}
          style={{ backgroundImage: `linear-gradient(rgba(40, 20, 10, 0.18), rgba(40, 20, 10, 0.18)), url('/world/${world.languageId}/ground.webp')` }}>
          <div className="ws-stage-head">
            <button className="ws-stage-back" onClick={() => setOpenPlace(null)}>← {isEnglish ? 'Village map' : 'Carte du village'}</button>
            <b>{openPlace.localName}</b>
          </div>
          {ownView}
        </div>
      )}
      {openPlace && !ownView && (
        <PlacePanel
          place={openPlace}
          lessons={stages[openPlace.stageIndex]?.lessons ?? []}
          stageTitle={stages[openPlace.stageIndex] ? (isEnglish ? stages[openPlace.stageIndex].title : (stages[openPlace.stageIndex].titleFr || stages[openPlace.stageIndex].title)) : ''}
          isEnglish={isEnglish}
          isLessonCompleted={isLessonCompleted}
          isLessonUnlocked={isLessonUnlocked}
          onClose={() => setOpenPlace(null)}
          onStart={lesson => {
            localStorage.setItem(posKey(world.languageId), openPlace.id);
            onStartLesson(lesson);
          }}
        />
      )}
    </div>
  );
}

// ── Everything that doesn't move (memoised so walking doesn't redraw it) ─────
const SceneStatic = memo(function SceneStatic({ world, states, isEnglish, onPick }: {
  world: WorldDef; states: Record<string, PlaceState>; isEnglish: boolean; onPick: (p: PlaceDef) => void;
}) {
  if (world.art) return <ArtScene world={world} states={states} isEnglish={isEnglish} onPick={onPick} />;
  // Things further up the screen are further away: draw them first.
  const items = [
    ...PALMS.map(([x, y, s, lean], i) => ({ y, key: `palm${i}`, el: (
      <g key={`palm${i}`} transform={`translate(${x},${y}) scale(${s})`}><Palm lean={lean} /></g>
    ) })),
    ...world.places.map(p => {
      const [x, y] = world.road[p.roadIndex];
      const s = depth(y);
      const st = states[p.id];
      return { y: y - 1, key: p.id, el: (
        <g key={p.id} className={`ws-place ws-place--${st}`} transform={`translate(${x},${y})`}
          onClick={() => onPick(p)} role="button" tabIndex={0}
          aria-label={`${p.localName} — ${isEnglish ? p.name : p.nameFr}${st === 'locked' ? (isEnglish ? ' (locked)' : ' (verrouillé)') : ''}`}
          onKeyDown={e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); onPick(p); } }}>
          <rect x={-100 * s} y={-PLACE_HEIGHT[p.kind] * s - 10} width={200 * s} height={PLACE_HEIGHT[p.kind] * s + 50} fill="transparent" />
          <g transform={`scale(${s})`} className="ws-building" filter={st === 'locked' ? 'url(#ws-locked)' : undefined}>
            <Building kind={p.kind} />
          </g>
          {st === 'next' && (
            <g className="ws-pin" transform={`translate(0,${-PLACE_HEIGHT[p.kind] * s - 18})`}>
              <path d="M0,0 C-11,-14 -12,-26 0,-30 C12,-26 11,-14 0,0 Z" fill={C.red} stroke={C.ink} strokeWidth={1.5} />
              <circle cx={0} cy={-19} r={4.5} fill={C.cream} />
            </g>
          )}
        </g>
      ) };
    }),
  ].sort((a, b) => a.y - b.y);

  return (
    <g>
      <defs>
        <filter id="ws-locked"><feColorMatrix type="saturate" values="0.5" /></filter>
      </defs>
      <Backdrop road={world.road} />
      {items.map(i => i.el)}
      <NameTags world={world} states={states} isEnglish={isEnglish} onPick={onPick} />
    </g>
  );
});

type SceneProps = { world: WorldDef; states: Record<string, PlaceState>; isEnglish: boolean; onPick: (p: PlaceDef) => void };

// ── Rendered-art version: ground picture + one cut-out picture per place ─────
function ArtScene({ world, states, isEnglish, onPick }: SceneProps) {
  const art = world.art!;
  const ordered = [...world.places].sort((a, b) => {
    const A = art.places[a.id].img, B = art.places[b.id].img;
    return (A.y + A.h) - (B.y + B.h);
  });
  return (
    <g>
      <defs>
        <filter id="ws-locked"><feColorMatrix type="saturate" values="0.6" /></filter>
      </defs>
      <image href={art.ground} x={0} y={0} width={1000} height={640} preserveAspectRatio="none" />
      {ordered.map(p => {
        const a = art.places[p.id];
        const st = states[p.id];
        const [sx] = world.road[p.roadIndex];
        return (
          <g key={p.id} className={`ws-place ws-place--${st}`} onClick={() => onPick(p)} role="button" tabIndex={0}
            aria-label={`${p.localName} — ${isEnglish ? p.name : p.nameFr}${st === 'locked' ? (isEnglish ? ' (locked)' : ' (verrouillé)') : ''}`}
            onKeyDown={e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); onPick(p); } }}>
            <g className="ws-building" filter={st === 'locked' ? 'url(#ws-locked)' : undefined}>
              <image href={a.img.href} x={a.img.x} y={a.img.y} width={a.img.w} height={a.img.h} preserveAspectRatio="none" />
              {a.hosts.map((h, i) => (
                <g key={i} transform={`translate(${h.x},${h.y}) scale(${h.flip ? -art.personScale : art.personScale},${art.personScale})`}>
                  <Person look={HOSTS[h.look] ?? HOSTS.chidi} />
                </g>
              ))}
            </g>
            <rect x={a.img.x} y={a.img.y} width={a.img.w} height={a.img.h} fill="transparent" />
            {st === 'next' && (
              <g className="ws-pin" transform={`translate(${sx},${a.top - 24})`}>
                <path d="M0,0 C-11,-14 -12,-26 0,-30 C12,-26 11,-14 0,0 Z" fill={C.red} stroke={C.ink} strokeWidth={1.5} />
                <circle cx={0} cy={-19} r={4.5} fill={C.cream} />
              </g>
            )}
          </g>
        );
      })}
      <NameTags world={world} states={states} isEnglish={isEnglish} onPick={onPick} />
    </g>
  );
}

// Name tags go last so they stay readable.
function NameTags({ world, states, isEnglish, onPick }: SceneProps) {
  return (
    <g>
      {world.places.map(p => {
        const [x, y] = world.road[p.roadIndex];
        const st = states[p.id];
        const sub = isEnglish ? p.name : p.nameFr;
        const w = Math.max(p.localName.length * 8.2, sub.length * 6) + (st === 'locked' || st === 'done' ? 44 : 28);
        // Rendered worlds: tag sits above the building; drawn worlds: under the feet.
        const ty = world.art ? world.art.places[p.id].top - 4 : y + 30;
        return (
          <g key={`tag-${p.id}`} className={`ws-tag ws-tag--${st}`} transform={`translate(${x},${ty})`} onClick={() => onPick(p)}>
            <rect x={-w / 2} y={-15} width={w} height={34} rx={12} />
            <text x={st === 'locked' || st === 'done' ? -8 : 0} y={0} textAnchor="middle" className="ws-tag-local">{p.localName}</text>
            <text x={st === 'locked' || st === 'done' ? -8 : 0} y={13} textAnchor="middle" className="ws-tag-sub">{sub}</text>
            {st === 'locked' && <text x={w / 2 - 16} y={7} textAnchor="middle" fontSize={14}>🔒</text>}
            {st === 'done' && (
              <g transform={`translate(${w / 2 - 16},2)`}>
                <circle r={9} fill="#3f8f3a" stroke={C.ink} strokeWidth={1.2} />
                <path d="M-4,0 L-1,3.5 L4.5,-3" stroke="#fff" strokeWidth={2} fill="none" strokeLinecap="round" />
              </g>
            )}
          </g>
        );
      })}
    </g>
  );
}

// ── Place panel ──────────────────────────────────────────────────────────────
function PlacePanel({ place, lessons, stageTitle, isEnglish, isLessonCompleted, isLessonUnlocked, onClose, onStart }: {
  place: PlaceDef; lessons: Lesson[]; stageTitle: string; isEnglish: boolean;
  isLessonCompleted: (id: string) => boolean; isLessonUnlocked: (l: Lesson) => boolean;
  onClose: () => void; onStart: (l: Lesson) => void;
}) {
  const next = lessons.find(l => isLessonUnlocked(l) && !isLessonCompleted(l.id));
  const doneCount = lessons.filter(l => isLessonCompleted(l.id)).length;
  const cta = next ?? lessons[0];

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => { if (e.key === 'Escape') onClose(); };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [onClose]);

  return (
    <div className="ws-panel" role="dialog" aria-label={place.localName}>
      <div className="ws-panel-band" />
      <button className="ws-panel-close" onClick={onClose} aria-label={isEnglish ? 'Close' : 'Fermer'}>×</button>
      <div className="ws-panel-head">
        <h3>{place.localName}</h3>
        <p>{isEnglish ? place.name : place.nameFr}{stageTitle && stageTitle !== (isEnglish ? place.name : place.nameFr) ? ` · ${stageTitle}` : ''}</p>
      </div>
      <div className="ws-bubble">
        <span className="ws-bubble-who">{isEnglish ? place.host : place.hostFr}</span>
        <span className="ws-bubble-line">“{place.line}”</span>
        <span className="ws-bubble-tr">{isEnglish ? place.lineEn : place.lineFr}</span>
      </div>
      <div className="ws-lessons">
        {lessons.map((l, i) => {
          const done = isLessonCompleted(l.id);
          const open = isLessonUnlocked(l);
          const isNext = next?.id === l.id;
          return (
            <button key={l.id} disabled={!open}
              className={`ws-lesson${done ? ' ws-lesson--done' : ''}${isNext ? ' ws-lesson--next' : ''}${!open ? ' ws-lesson--locked' : ''}`}
              onClick={() => onStart(l)}
              title={`${isEnglish ? 'Lesson' : 'Leçon'} ${i + 1}`}>
              {done ? '✓' : !open ? '🔒' : i + 1}
            </button>
          );
        })}
      </div>
      <p className="ws-panel-progress">
        {doneCount}/{lessons.length} {isEnglish ? 'lessons done here' : 'leçons faites ici'}
      </p>
      {cta && (
        <button className="ws-cta" onClick={() => onStart(cta)}>
          {next
            ? (isEnglish ? `Start lesson ${lessons.indexOf(next) + 1}` : `Commencer la leçon ${lessons.indexOf(next) + 1}`)
            : (isEnglish ? 'Practise again' : "S'entraîner encore")}
        </button>
      )}
    </div>
  );
}
