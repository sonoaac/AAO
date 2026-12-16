// Direction scenes (user 12/07: "do the directions scene next"; words from the @welcometoearfigbo
// "Directions in Igbo" cards), built on the user's formula image + action + scene + response + interaction +
// reaction + overview:
//   road  Ugo is lost at a village crossroads (Blender: art/blender/igbo_places.py road). Adaeze tells him the
//         way ("Gaa n'aka nri!"), the learner taps a road, Ugo walks it (back / side / front sprites), Adaeze
//         cheers or says "Mba!", and the overview draws the right route on the picture.
//   ball  On the veranda Ugo asks for the ball ("Tinye bọọlụ n'okpuru oche!"); the learner taps a spot
//         (on / under / beside the chair, in the chest) and the ball lands there (ball_<spot>.webp renders).
// Tap boxes, walk paths and where people stand come from the render's own projection (art/place_*.json).
import { useEffect, useRef, useState } from 'react';
import type { Exercise } from '../../types';
import ROAD_IG from './art/place_road.json';
import BALL_IG from './art/place_ball.json';
import { useLangPack } from '../langpack/langPack';
import './PlaceScene.css';
import { speakIgbo } from '../../utils/igboVoice';
import { VOICE_ON } from '../../utils/voiceSwitch';


type Box = { x0: number; y0: number; x1: number; y1: number };
type Foot = { x: number; y: number; h: number };

/** The action each spot stands for: the exercise's correctAnswer / options use the English label. */
export const PLACE_ACTIONS = {
  road: {
    right: ['Go right', 'Va à droite'],
    left: ['Go left', 'Va à gauche'],
    ahead: ['Go straight on', 'Va tout droit'],
    back: ['Turn back', 'Fais demi-tour'],
  },
  ball: {
    elu: ['Put the ball on the chair', 'Mets le ballon sur la chaise'],
    okpuru: ['Put the ball under the chair', 'Mets le ballon sous la chaise'],
    akuku: ['Put the ball beside the chair', 'Mets le ballon à côté de la chaise'],
    ime: ['Put the ball in the chest', 'Mets le ballon dans le coffre'],
  },
} as const;

// sprite framing (measured from the alpha of each sprite): feet at `bottom`, a 1.75 m person spans `span`
const WALKER = { bottom: 0.93, span: 0.78 };
const SPEAKER = { bottom: 0.958, span: 0.833 };

// people on the wide crossroads are drawn 1.5x life size so they read on a phone (feet stay on the projected point)
const ROAD_SCALE = 1.5;

function spriteStyle(f: Foot, frame: { bottom: number; span: number }, scale = 1) {
  const h = f.h * scale / frame.span;
  return { left: `${f.x}%`, top: `${f.y - h * frame.bottom}%`, height: `${h}%` };
}

interface Props {
  exercise: Exercise;
  english: boolean;
  answered: boolean;
  correct: boolean;
  onPick: (action: string) => void;
}

export function PlaceScene({ exercise, english, answered, correct, onPick }: Props) {
  const place = exercise.place!;
  const kind = place.kind;
  const pack = useLangPack();
  const ROAD = pack.scenes.road as typeof ROAD_IG, BALL = pack.scenes.ball as typeof BALL_IG;
  const BASE = `${pack.art}/place`, TALK = `${pack.art}/talk`, TAGS = pack.roadTags;
  const data = kind === 'road' ? ROAD : BALL;
  const spots = data.spots as Record<string, Box>;
  const actions = PLACE_ACTIONS[kind] as Record<string, readonly [string, string]>;
  const goal = Object.keys(actions).find(k => actions[k][0] === exercise.correctAnswer) ?? Object.keys(actions)[0];

  const [tapped, setTapped] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const [ballAt, setBallAt] = useState('start');
  const [walkView, setWalkView] = useState<'back' | 'side' | 'front'>('back');
  const [mirror, setMirror] = useState(false);
  const [walking, setWalking] = useState(false);
  const walker = useRef<HTMLDivElement>(null);
  const timers = useRef<number[]>([]);
  const wait = (ms: number, fn: () => void) => { timers.current.push(window.setTimeout(fn, ms)); };

  useEffect(() => {                                    // new exercise: put everything back
    setTapped(null); setBusy(false); setBallAt('start'); setWalkView('back'); setMirror(false); setWalking(false);
    walker.current?.getAnimations().forEach(a => a.cancel());
    return () => { timers.current.forEach(clearTimeout); timers.current = []; };
  }, [exercise.id]);

  useEffect(() => {                                    // preload so nothing flashes
    const imgs = kind === 'road'
      ? ['road', 'ugo_back', 'ugo_side', 'ugo_front'].map(n => `${BASE}/${n}.webp`).concat(['woman', 'woman_cheer', 'woman_oops'].map(n => `${TALK}/${n}.webp`))
      : ['start', 'elu', 'okpuru', 'akuku', 'ime'].map(n => `${BASE}/ball_${n}.webp`).concat(['ugo', 'ugo_cheer', 'ugo_oops'].map(n => `${TALK}/${n}.webp`));
    imgs.forEach(src => { new Image().src = src; });
  }, [kind]);

  const tap = (spot: string) => {
    if (busy || answered) return;
    setBusy(true); setTapped(spot);
    const action = english ? actions[spot][0] : actions[spot][1];   // same language as the exercise's answer
    if (kind === 'road') {
      const path = (ROAD.walk as Record<string, Foot[]>)[spot];
      setWalkView(spot === 'ahead' ? 'back' : spot === 'back' ? 'front' : 'side');
      setMirror(spot === 'left');
      setWalking(true);
      const frames = path.map(f => spriteStyle(f, WALKER, ROAD_SCALE));
      walker.current?.animate(frames, { duration: 1500, easing: 'linear', fill: 'forwards' });
      wait(1500, () => setWalking(false));
      wait(1650, () => onPick(action));
    } else {
      setBallAt(spot);
      wait(700, () => onPick(action));
    }
  };

  const who = kind === 'road' ? 'woman' : 'ugo';
  const pose = !answered ? who : correct ? `${who}_cheer` : `${who}_oops`;
  const bubble = !answered ? place.line : correct ? (kind === 'road' ? pack.yesGood : pack.thanks) : pack.no;
  const gloss = !answered ? '' : correct
    ? (kind === 'road' ? (english ? 'yes! good' : 'oui ! bien') : (english ? 'thank you' : 'merci'))
    : (english ? 'no' : 'non');
  const speaker = data.speaker as Foot;
  const walkStart = (ROAD.walk as Record<string, Foot[]>).ahead[0];
  const label = (k: string) => (english ? actions[k][0] : actions[k][1]);
  const ballSrc = (k: string) => `${BASE}/ball_${k}.webp`;

  return (
    <div className="ps">
      <p className="ps-ask">{english ? exercise.question : exercise.questionFr}</p>
      <div className={`ps-stage ps-stage--${kind}`}>
        <img className="ps-bg" src={kind === 'road' ? `${BASE}/road.webp` : ballSrc(ballAt)} alt="" draggable={false} />
        {kind === 'road' && Object.entries(TAGS).map(([k, [ig, en, fr]]) => {
          const [x, y] = (ROAD.tags as Record<string, number[]>)[k];
          return (
            <span key={k} className={`ps-tag ps-tag--${x < 25 ? 'l' : x > 75 ? 'r' : 'c'}`}
              style={x < 25 ? { left: '2%', top: `${Math.max(9, y)}%` } : x > 75 ? { right: '2%', top: `${Math.max(9, y)}%` } : { left: `${x}%`, top: `${Math.max(9, y)}%` }}>
              <b>{ig}</b> {english ? en : fr}
            </span>
          );
        })}
        {Object.entries(spots).map(([k, s]) => {
          const mark = answered && (k === goal ? ' ps-spot--goal' : k === tapped && !correct ? ' ps-spot--wrong' : '');
          return (
            <button key={k} type="button" className={`ps-spot${mark || ''}`}
              style={{ left: `${s.x0}%`, top: `${s.y0}%`, width: `${s.x1 - s.x0}%`, height: `${s.y1 - s.y0}%`,
                       zIndex: k === 'ahead' || k === 'elu' ? 3 : 2 }}
              onClick={() => tap(k)} disabled={busy || answered} aria-label={label(k)} />
          );
        })}
        <img className={`ps-person ps-person--${pose.includes('cheer') ? 'yes' : pose.includes('oops') ? 'no' : 'idle'}`}
          src={`${TALK}/${pose}.webp`} alt={kind === 'road' ? pack.cast.woman : pack.cast.ugo} draggable={false} style={spriteStyle(speaker, SPEAKER, kind === 'road' ? ROAD_SCALE : 1)} />
        {kind === 'road' && (
          <div className="ps-walker" ref={walker} style={spriteStyle(walkStart, WALKER, ROAD_SCALE)}>
            <img className={`${walking ? 'ps-walking' : ''}${mirror ? ' ps-mirror' : ''}`}
              src={`${BASE}/ugo_${walkView}.webp`} alt={pack.cast.ugo} draggable={false} />
          </div>
        )}
        <div className={`ps-bubble ps-bubble--${kind}`} key={bubble}
          style={kind === 'ball' ? { left: `${speaker.x + 7}%`, top: `${Math.max(3, speaker.y - speaker.h * 0.95)}%` } : undefined}>
          <b>{bubble}</b>{gloss && <span> {gloss}</span>}
          {VOICE_ON && !answered && (
            <button type="button" className="ps-hear" onClick={() => speakIgbo(place.line)} aria-label={english ? 'Hear it' : 'Écouter'}>🔊</button>
          )}
        </div>
      </div>
      {answered && (
        <div className={`ps-overview ps-overview--${kind}`}>
          {kind === 'road' ? (
            <div className="ps-route">
              <img src={`${BASE}/road.webp`} alt="" />
              <svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">
                <polyline points={(ROAD.walk as Record<string, Foot[]>)[goal].map(f => `${f.x},${f.y}`).join(' ')} />
                {(() => { const p = (ROAD.walk as Record<string, Foot[]>)[goal].slice(-1)[0]; return <circle cx={p.x} cy={p.y} r="2.2" />; })()}
              </svg>
            </div>
          ) : (
            <>
              <img src={ballSrc('start')} alt="" />
              <span className="ps-arrow">→</span>
              <img src={ballSrc(goal)} alt="" />
            </>
          )}
          <p><b>{place.line.replace(/!$/, '')}</b><br />{label(goal)}</p>
        </div>
      )}
    </div>
  );
}
