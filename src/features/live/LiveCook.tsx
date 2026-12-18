// Cook a REAL dish with Nne, inside a lesson (user 12/11: the recipe book's idea goes into the lessons; it "doesn't have
// to be exactly it but the idea itself"). Stage 6 lessons each cook one dish from dishes.ts in its real order, one Igbo
// command at a time: tap the thing (kitchen things in the room, market food in Nne's basket tray), then where it goes.
// After every step the translation and the real cooking tip show. Bonus: never scored; +10 XP with no wrong taps.
import { useEffect, useMemo, useReducer, useRef, useState } from 'react';
import ROOM from './art/kitchen_live.json';
import { makeNav, stepWalker, followCam, zOf, zoomFor, AV, NPC, type V, type Box, type Walker, type RoomBase } from './liveEngine';
import { layers } from '../avatar/avatarCatalog';
import { useAvatar } from '../avatar/avatarState';
import { sfxRight, sfxWrong, sfxPop } from '../game/sfx';
import { dishById, ingredientsOf, iconOf as iconIn, cookKit, type PotLook } from './dishes';
import './LiveRoom.css';
import { gz } from '@/components/ui/Geez';

interface RoomJson extends RoomBase {
  doorY: number; items: Record<string, { at: V; box: Box; y: number }>; npc: V;
  drops: Record<string, [number, number, number]>; props: Record<string, { box: Box; y: number }>; occluders: Record<string, number>;
}
const J = ROOM as unknown as RoomJson;
const { scr, nearestFree, body, walkTo } = makeNav(J);
type KProp = 'wood' | 'salt' | 'pepper' | 'yam' | 'plate';
const KPROPS: KProp[] = ['wood', 'salt', 'pepper', 'yam', 'plate'];
const SPOTS = ['yam', 'wood', 'salt', 'pepper', 'plate', 'pot', 'fire', 'table'];

/** which tap the step needs now: a kitchen thing, a basket food ('ing:<id>'), the pot / fire, or Nne */
function want(goal: string, carry: string | null): string | null {
  const [k, what] = goal.split(':');
  if (k === 'fire') return carry === 'wood' ? 'fire' : 'wood';
  if (k === 'pot') { const take = (KPROPS as string[]).includes(what) ? what : `ing:${what}`; return carry === what ? 'pot' : take; }
  if (k === 'cover') return 'pot';
  if (k === 'kee') return carry === 'plate' ? 'pot' : 'plate';
  if (k === 'give') return 'nne';
  return null;                                                    // 'cooked': just wait
}

export function LiveCook({ dishId, lang = 'igbo', en, onDone }: { dishId: string; lang?: string; en: boolean; onDone: (bonusXp: number) => void }) {
  const dish = dishById(dishId, lang);
  const kit = cookKit(lang), BASE = kit.base, NNE = kit.cook, NAME = kit.names, INGREDIENTS = ingredientsOf(lang);
  const iconOf = (id: string) => iconIn(id, lang);
  const look = useAvatar().look;
  const meLayers = useMemo(() => layers(look), [look]);
  const [, redraw] = useReducer((x: number) => x + 1, 0);
  const stage = useRef<HTMLDivElement>(null);
  const world = useRef<HTMLDivElement>(null);
  const cam = useRef({ w: 0, h: 0, x: 0, y: 0 });
  const ready = useRef(false);
  const [started, setStarted] = useState(false);
  const [say, setSay] = useState<string | null>(null);
  const [glow, setGlow] = useState<string | null>(null);
  const [lastTip, setLastTip] = useState<{ line: string; t: string; tip?: string } | null>(null);
  const S = useRef<{ me: Walker; step: number; carry: string | null; props: Record<KProp, 'home' | 'carried' | 'gone'>; used: string[];
    fire: boolean; pot: PotLook | null; potYam: boolean; lid: boolean; cooking: boolean; nneHas: boolean; busy: boolean; missed: number } | null>(null);
  if (!S.current) {
    const mid = J.items.table.at;
    S.current = { me: { p: nearestFree([mid[0] + 0.6, mid[1] - 0.9]), path: [], face: 1, walking: false }, step: 0, carry: null,
      props: { wood: 'home', salt: 'home', pepper: 'home', yam: 'home', plate: 'home' }, used: [], fire: false, pot: null, potYam: false,
      lid: false, cooking: false, nneHas: false, busy: false, missed: 0 };
  }
  const s = S.current;
  const steps = dish.steps;
  const done = s.step >= steps.length;
  const cur = done ? null : steps[s.step];
  const need = cur ? want(cur.goal, s.carry) : null;
  const T = (x: { en: string; fr: string }) => (en ? x.en : x.fr);

  const stepDone = () => {
    const st = steps[s.step];
    setLastTip({ line: st.ig, t: T(st), tip: st.tip ? T(st.tip) : undefined });
    s.step += 1; sfxPop();
    if (s.step >= steps.length) { if (s.missed === 0) sfxRight(1); setSay(`${kit.thanks} 😊`); }
    redraw();
  };
  // the waiting step cooks by itself (a few seconds of steam)
  useEffect(() => {
    if (!started || !cur || cur.goal !== 'cooked') return;
    s.cooking = true;
    const t = window.setTimeout(() => { s.cooking = false; s.lid = false; stepDone(); }, 3200);
    return () => window.clearTimeout(t);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [started, s.step]);

  const where = (k: string): V => k === 'nne' ? [J.npc[0] - 0.9, J.npc[1]] : k.startsWith('ing:') ? J.items.yam.at : J.items[k].at;
  const tap = (k: string) => {
    if (!started || !cur || s.busy || !need) return;
    if (k !== need) {
      s.missed += 1; sfxWrong(); setGlow(need);
      setSay(kit.no); return;
    }
    setGlow(null); setSay(null); s.busy = true;
    walkTo(s.me, where(k), () => {
      s.busy = false;
      const goal = cur.goal.split(':')[0];
      if (k === 'nne') { s.carry = null; s.nneHas = true; stepDone(); return; }
      if (k === 'pot' || k === 'fire') {
        if (goal === 'cover') { s.lid = true; stepDone(); return; }
        if (goal === 'kee') { s.carry = 'dish'; s.props.plate = 'gone'; s.pot = null; s.potYam = false; stepDone(); return; }
        const c = s.carry; s.carry = null;
        if (goal === 'fire') { s.fire = true; s.props.wood = 'gone'; stepDone(); return; }
        if (c === 'yam') { s.potYam = true; s.props.yam = 'gone'; }
        else if (c && (KPROPS as string[]).includes(c)) s.props[c as KProp] = 'home';
        else if (c) s.used.push(c);
        s.lid = false; if (cur.look) s.pot = cur.look;
        stepDone(); return;
      }
      // picked something up
      const thing = k.startsWith('ing:') ? k.slice(4) : k;
      s.carry = thing; if ((KPROPS as string[]).includes(thing)) s.props[thing as KProp] = 'carried';
      sfxPop(); redraw();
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
  const me = body(s.me.p, AV), nne = body(J.npc, NPC.woman);
  const meZ = zOf(s.me.p[1]), nneZ = zOf(J.npc[1]);
  const hand: V = [me.x + me.wd * 0.22 * s.me.face, me.y - 0.62 * AV.tall * J.upPct];
  const nneHand: V = [nne.x - nne.wd * 0.22, nne.y - 0.6 * NPC.woman.tall * J.upPct];
  const propStyle = (p: KProp): React.CSSProperties | null => {
    const st = s.props[p]; const home = J.props[p]?.box; if (!home || st === 'gone') return null;
    if (st === 'home') return { zIndex: zOf(J.props[p].y) };
    const c: V = [(home.x0 + home.x1) / 2, (home.y0 + home.y1) / 2];
    return { zIndex: meZ + 1, transform: `translate(${hand[0] - c[0]}%, ${hand[1] - c[1]}%)` };
  };
  const potZ = zOf(J.occluders.hearth);
  const held = s.carry === 'dish' ? iconOf(dish.icon) : s.carry && INGREDIENTS[s.carry] ? iconOf(s.carry) : null;
  const tray = dish.buy.filter(id => !s.used.includes(id) && s.carry !== id);

  return (
    <div className="lst lck">
      <p className="lst-kicker">🍲 {en ? `Cook with ${kit.who} · bonus` : `Cuisine avec ${kit.who} · bonus`}</p>
      <h2 className="lst-line">{started ? (cur ? cur.ig : dish.ig) : `${dish.ig}`}</h2>
      <p className="lst-gloss">{!started ? T(dish) : cur ? `${s.step + 1} / ${steps.length} · ${cur.goal === 'cooked' ? (en ? 'Wait…' : 'Attends…') : (en ? 'Tap the thing, then where it goes.' : 'Touche la chose, puis où elle va.')}`
        : `${T(dish)} · ${en ? 'served' : 'servi'} ${T(dish.served)}`}</p>
      {lastTip && started && (
        <p className="lck-tip"><b>{gz(lastTip.line)}</b> = {lastTip.t}{lastTip.tip && <><br /><span>👩🏾‍🍳 {lastTip.tip}</span></>}</p>
      )}
      <div ref={stage} className="lr-stage lst-stage">
        <div ref={world} className="lr-world" style={{ width: `${zoomFor(cam.current.w) * 100}%`, aspectRatio: `${J.w} / ${J.h}` }}>
          <img className="lr-layer" src={`${BASE}/live.webp`} alt={en ? `${kit.who}'s kitchen seen from above` : `La cuisine de ${kit.who} vue d'en haut`} draggable={false} />
          {s.fire && <><img className="lr-layer lr-fire" src={`${BASE}/live_fire.webp`} alt="" draggable={false} style={{ zIndex: zOf(2.05) }} />
            <span className="lr-glow" style={{ left: `${J.drops.fire[0]}%`, top: `${J.drops.fire[1]}%`, zIndex: zOf(2.06) }} /></>}
          {s.pot && <img className="lr-layer" src={`${BASE}/live_pot_${s.pot}.webp`} alt="" draggable={false} style={{ zIndex: potZ + 1 }} />}
          {s.potYam && <img className="lr-layer" src={`${BASE}/live_potyam.webp`} alt="" draggable={false} style={{ zIndex: potZ + 2 }} />}
          {s.lid && <img className="lr-layer" src={`${BASE}/live_potlid.webp`} alt="" draggable={false} style={{ zIndex: potZ + 3 }} />}
          {s.cooking && <span className="lr-steam" style={{ left: `${J.drops.pot[0]}%`, top: `${J.drops.pot[1]}%`, zIndex: potZ + 4 }}><i /><i /><i /></span>}
          {Object.keys(J.occluders).map(o => (
            <img key={o} className="lr-layer" src={`${BASE}/live_${o}.webp`} alt="" draggable={false} style={{ zIndex: zOf(J.occluders[o]) }} />
          ))}
          <img className="lr-layer" src={`${BASE}/live_doorshut.webp`} alt="" draggable={false} style={{ zIndex: zOf(J.doorY) }} />
          {KPROPS.map(p => { const st = propStyle(p); return st && <img key={p} className="lr-layer lr-prop" src={`${BASE}/live_${p}.webp`} alt="" draggable={false} style={st} />; })}
          {held && <img className="lr-held" src={held} alt="" draggable={false} style={{ left: `${hand[0]}%`, top: `${hand[1]}%`, zIndex: meZ + 1, width: s.carry === 'dish' ? '7%' : '5.5%' }} />}
          {s.nneHas && <img className="lr-held" src={iconOf(dish.icon)} alt="" draggable={false} style={{ left: `${nneHand[0]}%`, top: `${nneHand[1]}%`, zIndex: nneZ + 1, width: '7%' }} />}
          <img className="lr-person" src={`${NNE}${done ? '_cheer' : ''}.webp`} alt={kit.who} draggable={false}
            style={{ left: `${nne.left}%`, top: `${nne.top}%`, height: `${nne.h}%`, zIndex: nneZ, transform: 'scaleX(-1)' }} />
          <div className={`lr-me${s.me.walking ? ' is-walking' : ''}`} style={{ left: `${me.left}%`, top: `${me.top}%`, height: `${me.h}%`, width: `${me.wd}%`, zIndex: meZ }}>
            <div className="lr-me-in" style={{ transform: s.me.face < 0 ? 'scaleX(-1)' : undefined }}>{meLayers.map(src => <img key={src} src={src} alt="" draggable={false} />)}</div>
          </div>
          {started && SPOTS.map(k => { const b = J.items[k]?.box; if (!b) return null;
            return <button key={k} type="button" className={`lr-spot${glow === k ? ' is-glow' : ''}`} aria-label={NAME[k] ?? k} onClick={() => tap(k)}
              style={{ left: `${b.x0}%`, top: `${b.y0}%`, width: `${b.x1 - b.x0}%`, height: `${b.y1 - b.y0}%`, zIndex: 8000 }} />; })}
          {started && <button type="button" className={`lr-spot${glow === 'nne' ? ' is-glow' : ''}`} aria-label={kit.who} onClick={() => tap('nne')}
            style={{ left: `${nne.left}%`, top: `${nne.top}%`, width: `${nne.wd}%`, height: `${nne.h}%`, zIndex: 8001 }} />}
          {glow && !glow.startsWith('ing:') && (() => { const b = glow === 'nne' ? null : J.items[glow]?.box;
            const at = b ? { left: `${(b.x0 + b.x1) / 2}%`, top: `${b.y0}%` } : { left: `${nne.x}%`, top: `${nne.top}%` };
            return <span className="lst-what" style={at}>!</span>; })()}
          {say && <span className="lst-say" style={{ left: `${me.x}%`, top: `${me.top}%`, zIndex: 9000 }}>{say}</span>}
        </div>
      </div>
      {started && tray.length > 0 && !done && (
        <div className="lck-tray" aria-label={en ? `${kit.who}'s basket` : `Le panier de ${kit.who}`}>
          <span>🧺</span>
          {tray.map(id => (
            <button key={id} type="button" className={glow === `ing:${id}` ? 'is-glow' : ''} onClick={() => tap(`ing:${id}`)}>
              <img src={iconOf(id)} alt="" /><b>{INGREDIENTS[id].ig}</b>
            </button>
          ))}
        </div>
      )}
      {!started ? (
        <div className="lck-intro">
          <img src={iconOf(dish.icon)} alt="" />
          <p><b>{T(dish.from)}.</b> {T(dish.about)}</p>
          <button type="button" className="lst-go" onClick={() => { setStarted(true); sfxPop(); }}>{kit.go} <small>{en ? "(let's cook it)" : '(cuisinons-le)'}</small></button>
          <button type="button" className="lst-skip" onClick={() => onDone(0)}>{en ? 'Skip' : 'Passer'}</button>
        </div>
      ) : done ? (
        <div className={`lst-end is-${s.missed === 0 ? 'right' : 'wrong'}`}>
          <b>{s.missed === 0 ? (en ? `✓ ${dish.en} cooked! +10 XP` : `✓ ${dish.fr} cuisiné(e) ! +10 XP`) : (en ? `${dish.en} cooked!` : `${dish.fr} cuisiné(e) !`)}</b>
          <button type="button" className="lst-go" onClick={() => onDone(s.missed === 0 ? 10 : 0)}>{en ? 'Continue' : 'Continuer'}</button>
        </div>
      ) : (
        <button type="button" className="lst-skip" onClick={() => onDone(0)}>{en ? 'Skip' : 'Passer'}</button>
      )}
    </div>
  );
}
