// A live step from a word the lesson just taught (liveWords.ts, user 12/11): Nne's kitchen in a small window, your own
// character in it, and one command in the learned language ("Were ji, tinye ya n'ọkụ"). Tap the thing to take, your
// character walks over and picks it up; tap where it goes. Or tap the one thing to use (drum, cup, stool, mat).
// A bonus: right first time = +5 XP, a wrong tap says "Mba!" and shows the right thing; Skip is always there.
import { useEffect, useMemo, useReducer, useRef, useState } from 'react';
import ROOM from './art/kitchen_live.json';
import { makeNav, stepWalker, followCam, zOf, zoomFor, AV, type V, type Box, type Walker, type RoomBase } from './liveEngine';
import { layers } from '../avatar/avatarCatalog';
import { useAvatar } from '../avatar/avatarState';
import { sfxRight, sfxWrong, sfxPop } from '../game/sfx';
import type { DoTask, KTake, KAct } from './liveWords';
import './LiveRoom.css';

interface RoomJson extends RoomBase {
  door: V; doorY: number; items: Record<string, { at: V; box: Box; y: number }>;
  seat: V; sleep: V; drops: Record<string, [number, number, number]>;
  props: Record<string, { box: Box; y: number }>; occluders: Record<string, number>;
}
const J = ROOM as unknown as RoomJson;
const { scr, nearestFree, body, walkTo } = makeNav(J);
const BASE = '/world/igbo/live';
const TAKES: KTake[] = ['yam', 'wood', 'salt', 'pepper', 'plate'];
const ACT_AT: Record<KAct, string> = { drum: 'drum', drink: 'cup', sit: 'stool', sleep: 'mat' };
/** Igbo name of each tappable thing (the "Mba!" line names the right one). Native review. */
const NAME: Record<string, string> = { yam: 'ji', wood: 'nkụ', salt: 'nnu', pepper: 'ose', plate: 'efere', pot: 'ite', fire: 'ọkụ',
  table: 'tebụl', drum: 'igba', cup: 'mmiri', stool: 'oche', mat: 'ute', food: 'nri' };
const TAPPABLE = ['yam', 'wood', 'salt', 'pepper', 'plate', 'pot', 'fire', 'table', 'drum', 'cup', 'stool', 'mat'];

type Pose = 'stand' | 'sit' | 'sleep' | 'drum' | 'busy';
type PropAt = 'home' | 'carried' | 'fire' | 'pot' | 'table';

export function LiveDo({ task, en, onDone }: { task: DoTask; en: boolean; onDone: (bonusXp: number) => void }) {
  const look = useAvatar().look;
  const meLayers = useMemo(() => layers(look), [look]);
  const [, redraw] = useReducer((x: number) => x + 1, 0);
  const stage = useRef<HTMLDivElement>(null);
  const world = useRef<HTMLDivElement>(null);
  const cam = useRef({ w: 0, h: 0, x: 0, y: 0 });
  const ready = useRef(false);
  const [result, setResult] = useState<null | 'right' | 'wrong'>(null);
  const [say, setSay] = useState<string | null>(null);
  const [glow, setGlow] = useState<string | null>(null);
  const S = useRef<{ me: Walker; pose: Pose; carry: KTake | null; props: Record<KTake, PropAt>; fire: boolean; busy: boolean; missed: number } | null>(null);
  if (!S.current) {
    const mid = J.items.table.at;
    S.current = { me: { p: nearestFree([mid[0] + 0.6, mid[1] - 0.9]), path: [], face: 1, walking: false }, pose: 'stand', carry: null,
      props: { yam: 'home', wood: 'home', salt: 'home', pepper: 'home', plate: 'home' }, fire: task.to !== 'fire' || task.take !== 'wood', busy: false, missed: 0 };
  }
  const s = S.current;
  const want = task.act ? ACT_AT[task.act] : s.carry ? task.to! : task.take!;

  const finish = () => {
    const ok = s.missed === 0;
    setResult(ok ? 'right' : 'wrong'); if (ok) sfxRight(1);
    setSay(ok ? 'Ọ dị mma! 😊' : null);
  };
  const miss = (k: string) => {
    s.missed += 1; sfxWrong();
    setSay(`Mba! ${NAME[k] ? `Nke a bụ ${NAME[k]}.` : ''}`.trim()); setGlow(want);
  };
  const tap = (k: string) => {
    if (result || s.busy) return;
    if (k !== want) { miss(k); return; }
    setGlow(null); setSay(null); s.busy = true; s.pose = 'stand';
    walkTo(s.me, J.items[k].at, () => {
      s.busy = false;
      if (task.act) {
        if (task.act === 'sit') { s.me.p = [...J.seat] as V; s.pose = 'sit'; }
        else if (task.act === 'sleep') { s.me.p = [...J.sleep] as V; s.pose = 'sleep'; }
        else s.pose = task.act === 'drum' ? 'drum' : 'busy';
        sfxPop(); finish(); return;
      }
      if (!s.carry) { s.carry = task.take!; s.props[task.take!] = 'carried'; sfxPop(); return; }
      const c = s.carry; s.carry = null; s.props[c] = task.to!;
      if (task.to === 'fire') s.fire = true;
      sfxPop(); finish();
    });
  };

  useEffect(() => {
    let last = performance.now(), raf = 0;
    const loop = (t: number) => {
      const dt = Math.min(0.05, (t - last) / 1000); last = t;
      stepWalker(s.me, dt, 2.4);
      if (stage.current) {
        if (!ready.current) { ready.current = true; cam.current.x = -1e5; followCam(cam.current, stage.current, world.current, scr(s.me.p), J.h / J.w, 1); }
        followCam(cam.current, stage.current, world.current, scr(s.me.p), J.h / J.w, dt);
      }
      redraw(); raf = requestAnimationFrame(loop);
    };
    raf = requestAnimationFrame(loop);
    return () => cancelAnimationFrame(raf);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  // ── drawing ──
  const me = body(s.me.p, AV);
  const meZ = zOf(s.me.p[1]);
  const seatDrop = s.pose === 'sit' ? 0.28 * AV.tall * J.upPct : 0;
  const hand: V = [me.x + me.wd * 0.22 * s.me.face, me.y - 0.62 * AV.tall * J.upPct + seatDrop];
  const propStyle = (p: KTake): React.CSSProperties | null => {
    const st = s.props[p]; const home = J.props[p]?.box; if (!home) return null;
    if (st === 'home') return { zIndex: zOf(J.props[p].y) };
    if (st === 'pot' && p !== 'yam') return null;                   // salt / pepper go into the soup
    if (st === 'pot') return null;                                   // the yam shows as live_potyam
    if (st === 'fire' && p === 'wood') return null;                  // the wood becomes the fire
    const c: V = [(home.x0 + home.x1) / 2, (home.y0 + home.y1) / 2];
    const at: V = st === 'carried' ? hand : [J.drops[st][0], J.drops[st][1]];
    return { zIndex: st === 'carried' ? meZ + 1 : zOf(J.drops[st][2] ?? J.items[st].y) + 2, transform: `translate(${at[0] - c[0]}%, ${at[1] - c[1]}%)` };
  };
  const label = (k: string) => { const b = J.items[k].box; return { left: `${(b.x0 + b.x1) / 2}%`, top: `${b.y0}%` }; };
  const step = task.act ? null : s.carry ? (en ? 'Now tap where it goes.' : 'Touche maintenant où le mettre.') : (en ? 'Tap the thing to take.' : 'Touche la chose à prendre.');

  return (
    <div className="lst">
      <p className="lst-kicker">🏠 {en ? "Live in Nne's kitchen · bonus" : 'En direct dans la cuisine de Nne · bonus'}</p>
      <h2 className="lst-line">{task.line}</h2>
      <p className="lst-gloss">{result ? (en ? task.en : task.fr) : (step ?? (en ? 'Tap where to do it.' : 'Touche où le faire.'))}</p>
      <div ref={stage} className="lr-stage lst-stage">
        <div ref={world} className="lr-world" style={{ width: `${zoomFor(cam.current.w) * 100}%`, aspectRatio: `${J.w} / ${J.h}` }}>
          <img className="lr-layer" src={`${BASE}/live.webp`} alt={en ? "Nne's kitchen seen from above" : "La cuisine de Nne vue d'en haut"} draggable={false} />
          {s.fire && <><img className="lr-layer lr-fire" src={`${BASE}/live_fire.webp`} alt="" draggable={false} style={{ zIndex: zOf(2.05) }} />
            <span className="lr-glow" style={{ left: `${J.drops.fire[0]}%`, top: `${J.drops.fire[1]}%`, zIndex: zOf(2.06) }} /></>}
          {s.props.yam === 'pot' && <img className="lr-layer" src={`${BASE}/live_potyam.webp`} alt="" draggable={false} style={{ zIndex: zOf(J.occluders.hearth) + 2 }} />}
          {Object.keys(J.occluders).map(o => (
            <img key={o} className="lr-layer" src={`${BASE}/live_${o}.webp`} alt="" draggable={false} style={{ zIndex: zOf(J.occluders[o]) }} />
          ))}
          <img className="lr-layer" src={`${BASE}/live_doorshut.webp`} alt="" draggable={false} style={{ zIndex: zOf(J.doorY) }} />
          {TAKES.map(p => { const st = propStyle(p); return st && <img key={p} className="lr-layer lr-prop" src={`${BASE}/live_${p}.webp`} alt="" draggable={false} style={st} />; })}
          <div className={`lr-me is-${s.pose}${s.me.walking ? ' is-walking' : ''}`}
            style={{ left: `${me.left}%`, top: `${me.top + seatDrop}%`, height: `${me.h}%`, width: `${me.wd}%`, zIndex: meZ,
              clipPath: s.pose === 'sit' ? `inset(0 0 ${((1 - AV.bottom) * 100 + 28 * AV.span)}% 0)` : undefined }}>
            <div className="lr-me-in" style={{ transform: s.me.face < 0 ? 'scaleX(-1)' : undefined }}>{meLayers.map(src => <img key={src} src={src} alt="" draggable={false} />)}</div>
            {s.pose === 'drum' && <span className="lr-notes" aria-hidden="true">🥁</span>}
          </div>
          {TAPPABLE.map(k => { const b = J.items[k]?.box; if (!b) return null;
            return <button key={k} type="button" className={`lr-spot${glow === k ? ' is-glow' : ''}`} aria-label={NAME[k] ?? k} onClick={() => tap(k)}
              style={{ left: `${b.x0}%`, top: `${b.y0}%`, width: `${b.x1 - b.x0}%`, height: `${b.y1 - b.y0}%`, zIndex: 8000 }} />; })}
          {glow && J.items[glow] && <span className="lst-what" style={label(glow)}>!</span>}
          {say && <span className="lst-say" style={{ left: `${me.x}%`, top: `${me.top}%`, zIndex: 9000 }}>{say}</span>}
        </div>
      </div>
      {result ? (
        <div className={`lst-end is-${result}`}>
          <b>{result === 'right' ? (en ? '✓ Well done! +5 XP' : '✓ Bravo ! +5 XP') : (en ? `Done. "${task.line}" = ${task.en}` : `Fait. « ${task.line} » = ${task.fr}`)}</b>
          <button type="button" className="lst-go" onClick={() => onDone(result === 'right' ? 5 : 0)}>{en ? 'Continue' : 'Continuer'}</button>
        </div>
      ) : (
        <button type="button" className="lst-skip" onClick={() => onDone(0)}>{en ? 'Skip' : 'Passer'}</button>
      )}
    </div>
  );
}
