// Picture scenes (user 12/07): "girl in her room, door open, girl says close door, next scene door closes".
// image + action + scene + response + interaction + reaction + overview:
//   image     her bedroom at dusk (Blender: art/blender/igbo_room.py), the woman standing in it
//   action    she says a command in Igbo (speech bubble + 🔊)
//   scene     the room's state: door open / closed, lantern lit / out
//   response  the learner decides what she wants…
//   interact  …and taps it in the picture (the door or the lantern)
//   reaction  the room changes (door swings, lantern goes out) and she cheers "Daalụ!" or says "Mba!"
//   overview  before → after strip with the phrase, then the guide's word-by-word breakdown
import { useEffect, useRef, useState } from 'react';
import type { Exercise, SceneState } from '../../types';
import './RoomScene.css';
import { useLangPack } from '../langpack/langPack';
import { speakIgbo } from '../../utils/igboVoice';
import { VOICE_ON } from '../../utils/voiceSwitch';

// tap targets in % of the image (from art/blender/igbo_room.py → hotspots.json)
const SPOTS = {
  door: { x0: 57.5, y0: 24, x1: 70.5, y1: 59 },
  lamp: { x0: 70.8, y0: 42, x1: 78.8, y1: 63 },
};
type Thing = keyof typeof SPOTS;
type Door = 'open' | 'half' | 'closed';

const ACTION = {
  door: { open: ['Close the door', 'Fermer la porte'], closed: ['Open the door', 'Ouvrir la porte'] },
  lamp: { on: ['Put out the lantern', 'Éteindre la lanterne'], off: ['Light the lantern', 'Allumer la lanterne'] },
} as const;

export function sceneAction(thing: Thing, s: SceneState, en: boolean): string {
  const pair = thing === 'door' ? ACTION.door[s.door] : ACTION.lamp[s.lamp];
  return en ? pair[0] : pair[1];
}

/** The room after doing an action (used for the overview and for what a correct answer looks like). */
function after(thing: Thing, s: SceneState): SceneState {
  return thing === 'door' ? { ...s, door: s.door === 'open' ? 'closed' : 'open' } : { ...s, lamp: s.lamp === 'on' ? 'off' : 'on' };
}

const img = (BASE: string, door: Door, lamp: 'on' | 'off') => `${BASE}/room_${door}_${lamp}.webp`;

interface Props {
  exercise: Exercise;
  english: boolean;
  answered: boolean;          // feedback is showing
  correct: boolean;
  onPick: (action: string) => void;
}

export function RoomScene({ exercise, english, answered, correct, onPick }: Props) {
  const scene = exercise.scene!;
  const pack = useLangPack();
  const BASE = `${pack.art}/room`;
  const [door, setDoor] = useState<Door>(scene.start.door);
  const [lamp, setLamp] = useState(scene.start.lamp);
  const [busy, setBusy] = useState(false);
  const [tapped, setTapped] = useState<Thing | null>(null);
  const timers = useRef<number[]>([]);

  useEffect(() => {                                    // new exercise: reset the room
    setDoor(scene.start.door); setLamp(scene.start.lamp); setBusy(false); setTapped(null);
    return () => { timers.current.forEach(clearTimeout); timers.current = []; };
  }, [exercise.id, scene.start.door, scene.start.lamp]);

  useEffect(() => {                                    // preload every state so the reaction never flashes
    (['open', 'half', 'closed'] as Door[]).forEach(d => (['on', 'off'] as const).forEach(l => { new Image().src = img(BASE, d, l); }));
    ['woman', 'woman_cheer', 'woman_oops'].forEach(n => { new Image().src = `${BASE}/${n}.webp`; });
  }, []);

  const wait = (ms: number, fn: () => void) => { timers.current.push(window.setTimeout(fn, ms)); };

  const tap = (thing: Thing) => {
    if (busy || answered) return;
    const action = sceneAction(thing, { door: scene.start.door, lamp: scene.start.lamp }, english);
    setBusy(true); setTapped(thing);
    if (thing === 'door') {                            // the door swings through a half-open frame
      setDoor('half');
      wait(170, () => setDoor(scene.start.door === 'open' ? 'closed' : 'open'));
    } else {                                           // the lantern flickers, then changes
      const end = scene.start.lamp === 'on' ? 'off' : 'on';
      const other = end === 'on' ? 'off' : 'on';
      setLamp(end); wait(110, () => setLamp(other)); wait(220, () => setLamp(end));
    }
    wait(650, () => onPick(action));
  };

  const pose = !answered ? 'woman' : correct ? 'woman_cheer' : 'woman_oops';
  const target: Thing = sceneAction('door', scene.start, english) === (english ? exercise.correctAnswer : (exercise.correctAnswerFr ?? exercise.correctAnswer)) ? 'door' : 'lamp';
  const goal = after(target, scene.start);
  const bubble = !answered ? scene.line : correct ? pack.thanks : pack.no;
  const bubbleGloss = !answered ? '' : correct ? (english ? 'thank you' : 'merci') : (english ? 'no' : 'non');

  return (
    <div className="rs">
      <p className="rs-ask">{english ? exercise.question : exercise.questionFr}</p>
      <div className={`rs-stage${answered ? (correct ? ' rs-stage--yes' : ' rs-stage--no') : ''}`}>
        <img className="rs-room" src={img(BASE, door, lamp)} alt={english ? 'Her bedroom' : 'Sa chambre'} draggable={false} />
        <img className={`rs-woman rs-woman--${pose}`} src={`${BASE}/${pose}.webp`} alt="" draggable={false} />
        <div className="rs-bubble" key={bubble}>
          <b>{bubble}</b>{bubbleGloss && <span> {bubbleGloss}</span>}
          {VOICE_ON && !answered && (
            <button type="button" className="rs-hear" onClick={() => speakIgbo(scene.line)} aria-label={english ? 'Hear it' : 'Écouter'}>🔊</button>
          )}
        </div>
        {(Object.keys(SPOTS) as Thing[]).map(t => {
          const s = SPOTS[t];
          const mark = answered && (t === target ? 'rs-spot--goal' : t === tapped && !correct ? 'rs-spot--wrong' : '');
          return (
            <button key={t} type="button"
              className={`rs-spot${mark ? ` ${mark}` : ''}`}
              style={{ left: `${s.x0}%`, top: `${s.y0}%`, width: `${s.x1 - s.x0}%`, height: `${s.y1 - s.y0}%` }}
              onClick={() => tap(t)} disabled={busy || answered}
              aria-label={t === 'door' ? (english ? 'the door' : 'la porte') : (english ? 'the lantern' : 'la lanterne')} />
          );
        })}
      </div>
      {answered && (
        <div className="rs-overview">
          <img src={img(BASE, scene.start.door, scene.start.lamp)} alt="" />
          <span className="rs-arrow">→</span>
          <img src={img(BASE, goal.door as Door, goal.lamp)} alt="" />
          <p><b>{scene.line.replace(/!$/, '')}</b><br />{english ? exercise.correctAnswer : (exercise.correctAnswerFr ?? exercise.correctAnswer)}</p>
        </div>
      )}
    </div>
  );
}
