// Live INSIDE the lesson (user 12/10: "live, put it in the lesson itself"; "inside the lesson"; "optional bonus").
// The last step of an Igbo lesson happens in the village: your own character is there, at that stage's place, and
// you do one thing in Igbo: answer a villager's greeting, go where you are told ("Gaa n'Obi"), or name an animal.
// It is a bonus: it never changes the score; right = +5 XP; it can be skipped.
import { useEffect, useMemo, useReducer, useRef, useState } from 'react';
import ROOM from './art/village_live.json';
import { makeNav, stepWalker, followCam, zoomFor, AV, NPC, type V, type Box, type Walker, type RoomBase, type SpriteFit } from './liveEngine';
import { layers } from '../avatar/avatarCatalog';
import { useAvatar } from '../avatar/avatarState';
import { greetingNow } from '../game/stageCast';
import { sfxRight, sfxWrong } from '../game/sfx';
import './LiveRoom.css';

interface Place { at: V; box: Box; y: number; tag?: V; stage?: number; animal?: string }
interface VJ extends RoomBase { places: Record<string, Place>; occluders: Record<string, { y: number; box: Box }> }
const J = ROOM as unknown as VJ;
const { scr, nearestFree, body, walkTo } = makeNav(J);
const BASE = '/world/igbo/village';
const zV = (y: number) => Math.round((14 - y) * 100) + 10;
/** world width as a multiple of the window width when the window shows `m` metres across
 *  (going somewhere needs the wide view, talking / naming a close one so people read well) */
const kFor = (m: number) => 100 / J.proj.ex[0] / m;

/** place -> Igbo name on its tag, and "go to" line. ALL need native review. */
export const GO: Record<string, { tag: string; go: string; en: string; fr: string }> = {
  home: { tag: 'Ụlọ Nne', go: "Gaa n'ụlọ Nne", en: "Go to Nne's house", fr: 'Va chez Nne' },
  square: { tag: 'Ama Obodo', go: "Gaa n'ama obodo", en: 'Go to the village square', fr: 'Va sur la place du village' },
  shop: { tag: 'Ụlọ ahịa', go: "Gaa n'ụlọ ahịa", en: 'Go to the shop', fr: 'Va à la boutique' },
  obi: { tag: 'Obi', go: "Gaa n'Obi", en: "Go to the elder's Obi", fr: "Va à l'Obi" },
  school: { tag: 'Ụlọ akwụkwọ', go: "Gaa n'ụlọ akwụkwọ", en: 'Go to the school', fr: "Va à l'école" },
  festival: { tag: 'Ebe Iri Ji', go: "Gaa n'ebe iri ji", en: 'Go to the New Yam ground', fr: "Va au lieu de la fête de l'igname" },
  market: { tag: 'Ahịa Nkwọ', go: "Gaa n'Ahịa Nkwọ", en: 'Go to Nkwọ market', fr: 'Va au marché Nkwọ' },
  well: { tag: 'Olulu mmiri', go: "Gaa n'olulu mmiri", en: 'Go to the well', fr: 'Va au puits' },
};
const STAGE_PLACE = ['square', 'obi', 'school', 'shop', 'market', 'home', 'festival'];
const WHO_NAME: Record<string, string> = { ugo: 'Ugo', woman: 'Adaeze', elder: 'Ichie Nnamdi' };
const STAGE_WHO = ['ugo', 'elder', 'ugo', 'woman', 'woman', 'woman', 'elder'];
const GREETS = [
  { line: 'Ụtụtụ ọma!', en: 'Good morning!', fr: 'Bonjour !' }, { line: 'Ehihie ọma!', en: 'Good afternoon!', fr: 'Bon après-midi !' },
  { line: 'Mgbede ọma!', en: 'Good evening!', fr: 'Bonsoir !' }, { line: 'Ka chi foo!', en: 'Good night!', fr: 'Bonne nuit !' },
];
const ANIMALS = [{ key: 'hen3', word: 'ọkụkọ', en: 'a chicken', fr: 'une poule' }, { key: 'goat1', word: 'ewu', en: 'a goat', fr: 'une chèvre' }];

export type LiveTask =
  | { kind: 'greet'; stage: number; who: string; ask: 'greet' | 'kedu' }
  | { kind: 'goto'; stage: number; target: string }
  | { kind: 'name'; stage: number; animal: string };

/** one task per lesson: greet / go / name in turn, chosen by where the lesson sits in the course */
export function liveTaskFor(stage: number, lessonIndex: number): LiveTask {
  const kind = (['greet', 'goto', 'name'] as const)[lessonIndex % 3];
  const from = J.places[STAGE_PLACE[stage] ?? 'square'].at;
  if (kind === 'greet') return { kind, stage, who: STAGE_WHO[stage] ?? 'ugo', ask: Math.floor(lessonIndex / 3) % 2 ? 'kedu' : 'greet' };
  if (kind === 'name') return { kind, stage, animal: ANIMALS[Math.floor(lessonIndex / 3) % ANIMALS.length].key };
  const near = Object.keys(GO).filter(k => k !== STAGE_PLACE[stage])
    .map(k => ({ k, d: Math.hypot(J.places[k].at[0] - from[0], J.places[k].at[1] - from[1]) }))
    .filter(x => x.d > 3 && x.d < 10).sort((a, b) => a.d - b.d);
  return { kind, stage, target: (near[Math.floor(lessonIndex / 3) % Math.max(1, near.length)] ?? { k: 'well' }).k };
}

function shuffle<T>(a: T[], seed: number) { const r = [...a]; for (let i = r.length - 1; i > 0; i--) { const j = (seed * (i + 7)) % (i + 1); [r[i], r[j]] = [r[j], r[i]]; } return r; }

export function LiveStep({ task, en, onDone }: { task: LiveTask; en: boolean; onDone: (bonusXp: number) => void }) {
  const look = useAvatar().look;
  const meLayers = useMemo(() => layers(look), [look]);
  const [, redraw] = useReducer((x: number) => x + 1, 0);
  const stage = useRef<HTMLDivElement>(null);
  const world = useRef<HTMLDivElement>(null);
  const cam = useRef({ w: 0, h: 0, x: 0, y: 0 });
  const ready = useRef(false);
  const [result, setResult] = useState<null | 'right' | 'wrong'>(null);
  const [say, setSay] = useState<string | null>(null);
  const [asking, setAsking] = useState(false);
  const K = kFor(task.kind === 'goto' ? 10 : 5);

  const S = useRef<{ me: Walker; npc: (Walker & { who: string }) | null } | null>(null);
  if (!S.current) {
    let at: V = J.places[STAGE_PLACE[task.stage] ?? 'square'].at;
    if (task.kind === 'name') { const a = J.places[task.animal].at; at = [a[0] - 2.6, a[1] - 0.4]; }
    S.current = { me: { p: nearestFree([at[0], at[1] - 0.6]), path: [], face: 1, walking: false }, npc: null };
    if (task.kind === 'greet') S.current.npc = { who: task.who, p: nearestFree([at[0] + 3.2, at[1] + 0.4]), path: [], face: -1, walking: false };
  }
  const s = S.current;
  const now = greetingNow();
  const kedu = task.kind === 'greet' && task.ask === 'kedu';
  const asked = kedu ? 'Kedụ?' : now.line;
  const right = task.kind === 'greet' ? (kedu ? 'Adị m mma' : now.line) : task.kind === 'name' ? `Ọ bụ ${ANIMALS.find(a => a.key === task.animal)!.word}` : task.target;
  const options = useMemo(() => {
    if (kedu) return shuffle(['Adị m mma', now.line, 'Ọ bụ ewu'], task.stage + 5);
    if (task.kind === 'greet') return shuffle([now.line, ...GREETS.filter(g => g.line !== now.line).slice(0, 2).map(g => g.line)], task.stage + 3);
    if (task.kind === 'name') return shuffle(['Ọ bụ ewu', 'Ọ bụ ọkụkọ', 'Ọ bụ nkịta'], task.stage + 1);
    return [];
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  // the opening beat: the villager walks up and greets you; or you walk up to the animal
  useEffect(() => {
    if (task.kind === 'greet' && s.npc) {
      const n = s.npc;
      window.setTimeout(() => walkTo(n, [s.me.p[0] + 1.0, s.me.p[1]], () => { n.face = -1; setSay(asked); setAsking(true); }), 500);
    } else if (task.kind === 'name') {
      const a = J.places[task.animal].at;
      window.setTimeout(() => walkTo(s.me, [a[0] - 1.2, a[1] + 0.15], () => { s.me.face = 1; setSay('Gịnị bụ nke a?'); setAsking(true); }), 400);
    } else setAsking(true);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);
  useEffect(() => {
    let last = performance.now(), raf = 0;
    const loop = (t: number) => {
      const dt = Math.min(0.05, (t - last) / 1000); last = t;
      stepWalker(s.me, dt, 2.6); if (s.npc) stepWalker(s.npc, dt, 1.8);
      if (stage.current) {
        const focus = task.kind === 'goto' ? scr([s.me.p[0] + (J.places[task.target].at[0] - s.me.p[0]) * 0.45, s.me.p[1] + (J.places[task.target].at[1] - s.me.p[1]) * 0.45]) : scr(s.me.p);
        const kk = K / zoomFor(stage.current.clientWidth);        // followCam zooms phones itself; this window is always VIEW_M wide
        if (!ready.current) { ready.current = true; cam.current.x = -1e5; followCam(cam.current, stage.current, world.current, focus, J.h / J.w, 1, kk); }
        followCam(cam.current, stage.current, world.current, focus, J.h / J.w, dt, kk);
      }
      redraw(); raf = requestAnimationFrame(loop);
    };
    raf = requestAnimationFrame(loop);
    return () => cancelAnimationFrame(raf);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const answer = (pick: string) => {
    if (result) return;
    const ok = pick === right;
    setResult(ok ? 'right' : 'wrong'); if (ok) sfxRight(1); else sfxWrong();
    if (task.kind === 'greet') { setSay(null); window.setTimeout(() => setSay(ok ? (kedu ? 'Ọ dị mma! 😊' : 'Daalụ! 😊') : right), 150); }
    if (task.kind === 'name') setSay(ok ? 'Ọ dị mma!' : right);
  };
  const tapPlace = (k: string) => {
    if (result || task.kind !== 'goto' || !GO[k]) return;
    walkTo(s.me, J.places[k].at, () => answer(k));
  };
  // after a wrong place, walk on to the right one so they see it
  useEffect(() => {
    if (task.kind === 'goto' && result === 'wrong') window.setTimeout(() => walkTo(s.me, J.places[task.target].at), 600);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [result]);

  const head = task.kind === 'greet' ? (kedu ? { ig: `${WHO_NAME[task.who]}: Kedụ?`, en: `${WHO_NAME[task.who]} asks: How are you? Answer: I'm fine.`, fr: `${WHO_NAME[task.who]} demande : Comment vas-tu ? Réponse : Je vais bien.` }
      : { ig: `${en ? 'Answer' : 'Réponds à'} ${WHO_NAME[task.who]}`, en: `${now.line} = ${now.en} Greet back the same way.`, fr: `${now.line} = ${now.fr} Réponds de la même façon.` })
    : task.kind === 'goto' ? { ig: GO[task.target].go, en: GO[task.target].en, fr: GO[task.target].fr }
    : { ig: 'Gịnị bụ nke a?', en: 'What is this?', fr: "Qu'est-ce que c'est ?" };
  const me = body(s.me.p, AV);
  const nb = s.npc ? body(s.npc.p, NPC[s.npc.who] as SpriteFit) : null;
  const speaker = task.kind === 'greet' ? nb : me;
  return (
    <div className="lst">
      <p className="lst-kicker">🌍 {en ? 'Live in the village · bonus' : 'En direct au village · bonus'}</p>
      <h2 className="lst-line">{head.ig}</h2>
      <p className="lst-gloss">{result ? (en ? head.en : head.fr) : (task.kind === 'goto' ? (en ? 'Tap the place on the map.' : "Touche l'endroit sur la carte.") : (en ? 'Pick the right answer in Igbo.' : 'Choisis la bonne réponse en igbo.'))}</p>
      <div ref={stage} className="lr-stage lst-stage">
        <div ref={world} className="lr-world" style={{ width: `${K * 100}%`, aspectRatio: `${J.w} / ${J.h}` }}>
          <img className="lr-layer" src={`${BASE}/village.webp`} alt="" draggable={false} />
          {Object.entries(J.occluders).map(([k, o]) => (
            <img key={k} className="vr-occ" src={`${BASE}/vl_${k}.webp`} alt="" draggable={false}
              style={{ left: `${o.box.x0}%`, top: `${o.box.y0}%`, width: `${o.box.x1 - o.box.x0}%`, height: `${o.box.y1 - o.box.y0}%`, zIndex: zV(o.y) }} />
          ))}
          {s.npc && nb && <img className={`lr-person${s.npc.walking ? ' is-walking' : ''}`} src={`/world/igbo/talk/${s.npc.who}${result === 'right' ? '_cheer' : ''}.webp`} alt={WHO_NAME[s.npc.who]} draggable={false}
            style={{ left: `${nb.left}%`, top: `${nb.top}%`, height: `${nb.h}%`, zIndex: zV(s.npc.p[1]), transform: s.npc.face > 0 ? 'scaleX(-1)' : undefined }} />}
          <div className={`lr-me${s.me.walking ? ' is-walking' : ''}`} style={{ left: `${me.left}%`, top: `${me.top}%`, height: `${me.h}%`, width: `${me.wd}%`, zIndex: zV(s.me.p[1]) }}>
            <div className="lr-me-in" style={{ transform: s.me.face < 0 ? 'scaleX(-1)' : undefined }}>{meLayers.map(src => <img key={src} src={src} alt="" draggable={false} />)}</div>
          </div>
          {Object.entries(GO).map(([k, g]) => { const t = J.places[k].tag; if (!t) return null;
            const mark = task.kind === 'goto' && result ? (k === task.target ? ' is-next' : '') : '';
            return <span key={k} className={`vr-tag lst-tag${mark}`} style={{ left: `${t[0]}%`, top: `${t[1]}%` }} onClick={() => tapPlace(k)}>{g.tag}</span>; })}
          {task.kind === 'goto' && Object.entries(GO).map(([k]) => { const p = J.places[k];
            return <button key={k} type="button" className="lr-spot" aria-label={GO[k].tag} onClick={() => tapPlace(k)}
              style={{ left: `${p.box.x0}%`, top: `${p.box.y0}%`, width: `${p.box.x1 - p.box.x0}%`, height: `${p.box.y1 - p.box.y0}%` }} />; })}
          {task.kind === 'name' && !result && (() => { const b = J.places[task.animal].box; return <span className="lst-what" style={{ left: `${(b.x0 + b.x1) / 2}%`, top: `${b.y0}%` }}>?</span>; })()}
          {say && speaker && <span className="lst-say" style={{ left: `${speaker.x}%`, top: `${speaker.top}%`, zIndex: 9000 }}>{say}</span>}
        </div>
      </div>
      {asking && options.length > 0 && (
        <div className="lst-opts">
          {options.map(o => <button key={o} type="button" disabled={!!result}
            className={result ? (o === right ? 'is-right' : '') : ''} onClick={() => answer(o)}>{o}</button>)}
        </div>
      )}
      {result ? (
        <div className={`lst-end is-${result}`}>
          <b>{result === 'right' ? (en ? '✓ Well done! +5 XP' : '✓ Bravo ! +5 XP') : (en ? `The answer: ${task.kind === 'goto' ? GO[task.target].tag : right}` : `La réponse : ${task.kind === 'goto' ? GO[task.target].tag : right}`)}</b>
          <button type="button" className="lst-go" onClick={() => onDone(result === 'right' ? 5 : 0)}>{en ? 'Continue' : 'Continuer'}</button>
        </div>
      ) : (
        <button type="button" className="lst-skip" onClick={() => onDone(0)}>{en ? 'Skip' : 'Passer'}</button>
      )}
    </div>
  );
}
