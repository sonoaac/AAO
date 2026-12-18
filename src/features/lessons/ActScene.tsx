// Act scenes (user 12/08: "if school: point at the chalk board, erase the chalk board, stand up, sit, take your
// bag; animate the user's char walking to the bag"). The PLAYER'S OWN CHARACTER (the one made in /character)
// stands in a Blender room and does what the teacher says, when the learner taps the right thing:
//   bench → walk to your desk and sit · you (while seated) → stand up · bag → walk over and pick it up
//   board → walk up and point · duster → fetch it from the table, wipe the board · chalk → fetch it, write your name
//   book → sit down and open it
// Wrong taps still play (you see what you did), then the teacher says "Mba!" and the goal glows.
// Art: art/blender/igbo_school.py (room / desk / prop layers + act_school.json).
import { useEffect, useMemo, useRef, useState } from 'react';
import type { Exercise } from '../../types';
import SCHOOL_IG from './art/act_school.json';
import { useLangPack } from '../langpack/langPack';
type SchoolJson = typeof SCHOOL_IG;
import { layers } from '../avatar/avatarCatalog';
import { useAvatar } from '../avatar/avatarState';
import { useGame } from '../game/gameState';
import { speakIgbo } from '../../utils/igboVoice';
import { VOICE_ON } from '../../utils/voiceSwitch';
import './ActScene.css';

type Foot = { x: number; y: number; h: number };
type Box = { x0: number; y0: number; x1: number; y1: number };

/** Every action of the classroom: tap target + English / French label (the exercise's correctAnswer). */
export const SCHOOL_ACTIONS = {
  sit: ['Sit down', 'Assieds-toi'],
  stand: ['Stand up', 'Lève-toi'],
  bag: ['Take your bag', 'Prends ton sac'],
  point: ['Point at the board', 'Montre le tableau'],
  erase: ['Wipe the board', 'Efface le tableau'],
  write: ['Write your name on the board', 'Écris ton nom au tableau'],
  book: ['Open your book', 'Ouvre ton livre'],
} as const;
type Act = keyof typeof SCHOOL_ACTIONS;
const SPOT_OF: Record<Exclude<Act, 'stand'>, keyof SchoolJson['spots']> = {
  sit: 'bench', bag: 'bag', point: 'board', erase: 'duster', write: 'chalk', book: 'book',
};

// the avatar sprite (133 x 160): feet at 91 % of its height, the body spans 74 %
const AV = { bottom: 0.9125, span: 0.744, aspect: 133 / 160 };

function avatarBox(f: Foot, RATIO: number) {   // RATIO: % of height → % of width
  const h = f.h / AV.span;
  return { left: f.x - (h * RATIO * AV.aspect) / 2, top: f.y - h * AV.bottom, height: h, width: h * RATIO * AV.aspect };
}
const centre = (b: Box) => ({ x: (b.x0 + b.x1) / 2, y: (b.y0 + b.y1) / 2 });
const dist = (a: Foot, b: Foot) => Math.hypot(a.x - b.x, (a.y - b.y) * 1.6);

type Carry = 'bag' | 'duster' | 'chalk' | null;
interface Props { exercise: Exercise; english: boolean; answered: boolean; correct: boolean; onPick: (action: string) => void }

export function ActScene({ exercise, english, answered, correct, onPick }: Props) {
  const act = exercise.act!;
  const pack = useLangPack();
  const SCHOOL = pack.scenes.school as SchoolJson;
  const RATIO = SCHOOL.h / SCHOOL.w;
  const BASE = `${pack.art}/school`, TALK = `${pack.art}/talk`;
  const start = act.start ?? {};
  const look = useAvatar().look;
  const name = useGame(pack.id).name;
  const S = SCHOOL.stand as Record<string, Foot>;

  const [pos, setPos] = useState<Foot>(S.seat);
  const [at, setAt] = useState('seat');                    // which stand you are at (for what is drawn in front of you)
  const [seated, setSeated] = useState(start.seated !== false);
  const [walking, setWalking] = useState(false);
  const [walkMs, setWalkMs] = useState(0);
  const [carry, setCarry] = useState<Carry>(null);
  const [board, setBoard] = useState<'writing' | 'wiping' | 'clean' | 'name'>(start.board ?? 'writing');
  const [book, setBook] = useState<'open' | 'closed'>(start.book ?? 'closed');
  const [pointing, setPointing] = useState(false);
  const [busy, setBusy] = useState(false);
  const [did, setDid] = useState<Act | null>(null);
  const [wipeX, setWipeX] = useState(0);
  const run = useRef(0);

  const goal = (Object.keys(SCHOOL_ACTIONS) as Act[]).find(k => SCHOOL_ACTIONS[k][0] === exercise.correctAnswer) ?? 'sit';

  useEffect(() => {                                       // new exercise: reset the room
    run.current++;
    setPos(S.seat); setAt('seat');
    setSeated(start.seated !== false); setWalking(false); setCarry(null); setPointing(false);
    setBoard(start.board ?? 'writing'); setBook(start.book ?? 'closed'); setBusy(false); setDid(null); setWipeX(0);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [exercise.id]);

  useEffect(() => {                                       // preload the room so nothing pops in
    ['school', 'school_desk', 'school_bag', 'school_duster', 'school_chalk', 'school_bookc', 'school_booko'].forEach(n => { new Image().src = `${BASE}/${n}.webp`; });
  }, []);

  const sleep = (ms: number, token: number) => new Promise<boolean>(res => window.setTimeout(() => res(token === run.current), ms));

  async function walkTo(name: string, from: Foot, token: number) {
    const to = S[name];
    const ms = Math.max(350, Math.min(1500, dist(from, to) * 28));
    setWalkMs(ms); setWalking(true); setPos(to); setAt(name);
    const ok = await sleep(ms, token);
    setWalking(false);
    return ok;
  }

  async function perform(a: Act) {
    if (busy || answered) return;
    const token = ++run.current;
    setBusy(true); setDid(a);
    let here = pos;
    const go = async (name: string) => { const ok = await walkTo(name, here, token); here = S[name]; return ok; };
    const rise = async () => { if (seated) { setSeated(false); return sleep(320, token); } return true; };

    if (a === 'stand') {
      if (seated) { setSeated(false); await sleep(450, token); }
      else { setSeated(false); await sleep(200, token); }                 // already standing: a little hop
    } else if (a === 'sit' || a === 'book') {
      if (!seated) {
        if (here !== S.seat) { if (!(await go('seat'))) return; }
        setSeated(true); if (!(await sleep(380, token))) return;
      }
      if (a === 'book') { setBook('open'); await sleep(500, token); }
    } else {
      if (!(await rise())) return;
      if (a === 'bag') {
        if (!(await go('bag'))) return;
        setCarry('bag'); await sleep(450, token);
      } else if (a === 'point') {
        if (!(await go('board'))) return;
        setPointing(true); await sleep(900, token);
      } else {
        if (!(await go('table'))) return;
        setCarry(a === 'erase' ? 'duster' : 'chalk'); if (!(await sleep(300, token))) return;
        if (!(await go('board'))) return;
        if (a === 'erase') {
          setBoard('wiping');
          for (let i = 1; i <= 6; i++) { setWipeX(i % 2 ? 1 : 0); if (!(await sleep(170, token))) return; }
          setBoard('clean');
        } else {
          setBoard('name'); await sleep(900, token);
        }
      }
    }
    if (token !== run.current) return;
    onPick(english ? SCHOOL_ACTIONS[a][0] : SCHOOL_ACTIONS[a][1]);
  }

  // ── drawing ────────────────────────────────────────────────────────────────
  const me = avatarBox(pos, RATIO);
  const drop = seated ? SCHOOL.seatDrop * me.height * AV.span : 0;
  const hand = { x: me.left + me.width * 0.68, y: pos.y - pos.h * 0.42 - drop };
  const carryStyle = (k: 'bag' | 'duster' | 'chalk') => {
    if (carry !== k) return undefined;
    const home = centre(SCHOOL.props[k]);
    const w = SCHOOL.writing;
    let at = hand;
    if (k !== 'bag' && (board === 'wiping')) at = { x: w.x0 + 4 + wipeX * (w.x1 - w.x0 - 8), y: (w.y0 + w.y1) / 2 };
    return { transform: `translate(${at.x - home.x}%, ${at.y - home.y}%)`, transitionDuration: `${walking ? walkMs : 220}ms` };
  };
  const teacher = SCHOOL.teacher as Foot;
  const tH = teacher.h / 0.833;
  const pose = !answered ? 'woman' : correct ? 'woman_cheer' : 'woman_oops';
  const bubble = !answered ? act.line : correct ? pack.good : pack.no;
  const gloss = !answered ? '' : correct ? (english ? 'well done' : 'bravo') : (english ? 'no' : 'non');
  const goalBox: Box | null = answered && !correct ? (goal === 'stand' ? null : SCHOOL.spots[SPOT_OF[goal]]) : null;
  const meLayers = useMemo(() => layers(look), [look]);
  const W = SCHOOL.writing;
  const myName = name || (english ? 'My name' : 'Mon nom');
  // the stick points at the left part of the writing, so it angles out from your hand and is easy to see
  // (you stand almost under the middle of the board, so it points LEFT from your left hand: a clear diagonal)
  const tipAt = { x: W.x0 + (W.x1 - W.x0) * 0.2, y: W.y0 + (W.y1 - W.y0) * 0.3 };
  const lHand = { x: me.left + me.width * 0.32, y: hand.y };

  return (
    <div className="as">
      <p className="as-ask">{english ? exercise.question : exercise.questionFr}</p>
      <div className={`as-stage${answered ? (correct ? ' as-stage--yes' : ' as-stage--no') : ''}`}>
        <img className="as-layer" src={`${BASE}/school.webp`} alt={english ? 'A classroom' : 'Une salle de classe'} draggable={false} />

        {/* chalk on the board */}
        <div className={`as-board as-board--${board}${pointing ? ' is-pointed' : ''}`} style={{ left: `${W.x0}%`, top: `${W.y0}%`, width: `${W.x1 - W.x0}%`, height: `${W.y1 - W.y0}%` }} aria-hidden="true">
          {board === 'name' ? <span className="as-chalk as-chalk--name">{myName}</span>
            : board !== 'clean' && <span className="as-chalk" style={board === 'wiping' ? { clipPath: `inset(0 0 0 ${wipeX ? 55 : 20}%)` } : undefined}>{pack.chalk[0]}<br />{pack.chalk[1]}</span>}
          {pointing && board !== 'name' && board !== 'clean' && (
            <svg className="as-circle" viewBox="0 0 100 60" preserveAspectRatio="none" aria-hidden="true">
              <ellipse cx="50" cy="30" rx="46" ry="26" pathLength={1} />
            </svg>
          )}
        </div>

        {/* the back-row desks: in front of the teacher, and in front of you when you are behind them */}
        <img className="as-layer" src={`${BASE}/school_back.webp`} alt="" draggable={false} style={{ zIndex: (SCHOOL.behindBack as string[]).includes(at) ? 6 : 3 }} />

        {/* the teacher */}
        <img className="as-teacher" src={`${TALK}/${pose}.webp`} alt="" draggable={false}
          style={{ left: `${teacher.x - (tH * RATIO * 0.75) / 2}%`, top: `${teacher.y - tH * 0.958}%`, height: `${tH}%` }} />

        {/* props that stay put, or ride along in your hand */}
        {(['duster', 'chalk', 'bag'] as const).map(k => (
          <img key={k} className={`as-layer as-prop${carry === k ? ' is-carried' : ''}`} src={`${BASE}/school_${k}.webp`} alt="" draggable={false} style={carryStyle(k)} />
        ))}

        {/* YOU */}
        <div className={`as-me${walking ? ' is-walking' : ''}${seated ? ' is-seated' : ''}${did === 'stand' && !answered ? ' is-hop' : ''}`}
          style={{ left: `${me.left}%`, top: `${me.top + drop}%`, height: `${me.height}%`, width: `${me.width}%`, transitionDuration: walking ? `${walkMs}ms` : '320ms',
            clipPath: seated ? `inset(0 0 ${((1 - AV.bottom) + SCHOOL.seatDrop * AV.span) * 100}% 0)` : undefined }}>
          {meLayers.map(src => <img key={src} src={src} alt="" draggable={false} />)}
        </div>

        {/* pointing (12/17 user: "make it clearer, like the lamp or the door"): a wooden pointer stick reaches from your
            hand to the words, which get a chalk circle and lift; it stays that way, like an opened door */}
        {pointing && (
          <svg className="as-stick" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">
            <g className="as-stick-grow" style={{ transformOrigin: `${lHand.x}px ${lHand.y}px` }}>
              <line x1={lHand.x} y1={lHand.y} x2={tipAt.x} y2={tipAt.y} className="as-stick-wood" />
              <line x1={lHand.x + (tipAt.x - lHand.x) * 0.88} y1={lHand.y + (tipAt.y - lHand.y) * 0.88} x2={tipAt.x} y2={tipAt.y} className="as-stick-tip" />
            </g>
          </svg>
        )}

        {/* your desk in front of you, then your book on it */}
        <img className="as-layer as-front" src={`${BASE}/school_desk.webp`} alt="" draggable={false} />
        <img className="as-layer as-front" src={`${BASE}/school_${book === 'open' ? 'booko' : 'bookc'}.webp`} alt="" draggable={false} />

        <div className="as-bubble" key={bubble} style={{ left: `${Math.max(2, teacher.x - 4)}%`, top: `${Math.max(2, teacher.y - tH * 0.958 - 15)}%` }}>
          <b>{bubble}</b>{gloss && <span> {gloss}</span>}
          {VOICE_ON && !answered && <button type="button" className="as-hear" onClick={() => speakIgbo(act.line)} aria-label={english ? 'Hear it' : 'Écouter'}>🔊</button>}
        </div>

        {/* tap targets */}
        {(Object.entries(SPOT_OF) as [Exclude<Act, 'stand'>, keyof typeof SCHOOL.spots][]).map(([a, spot]) => {
          const b = SCHOOL.spots[spot];
          return (
            <button key={a} type="button" className="as-spot" disabled={busy || answered} onClick={() => perform(a)}
              style={{ left: `${b.x0}%`, top: `${b.y0}%`, width: `${b.x1 - b.x0}%`, height: `${b.y1 - b.y0}%` }}
              aria-label={english ? SCHOOL_ACTIONS[a][0] : SCHOOL_ACTIONS[a][1]} />
          );
        })}
        <button type="button" className="as-spot as-spot--me" disabled={busy || answered} onClick={() => perform('stand')}
          style={{ left: `${me.left + me.width * 0.25}%`, top: `${me.top + drop}%`, width: `${me.width * 0.5}%`, height: `${me.height * 0.5}%` }}
          aria-label={english ? 'You (stand up)' : 'Toi (te lever)'} />
        {goalBox && <span className="as-goal" style={{ left: `${goalBox.x0}%`, top: `${goalBox.y0}%`, width: `${goalBox.x1 - goalBox.x0}%`, height: `${goalBox.y1 - goalBox.y0}%` }} />}
        {answered && !correct && goal === 'stand' && <span className="as-goal" style={{ left: `${me.left + me.width * 0.2}%`, top: `${me.top + drop}%`, width: `${me.width * 0.6}%`, height: `${me.height * 0.55}%` }} />}
      </div>
      {answered && (
        <p className="as-overview"><b>{act.line}</b> = {english ? SCHOOL_ACTIONS[goal][0] : SCHOOL_ACTIONS[goal][1]}</p>
      )}
    </div>
  );
}
