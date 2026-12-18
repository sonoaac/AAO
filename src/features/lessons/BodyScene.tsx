// Body scene (12/09, Igbo stage 5 "Ahụ: the body"): the learner's OWN character, big. A villager says "Metụ isi gị
// aka" (touch your head) and the learner taps that part: on the face close-up (head, eyes, nose, mouth, ears) or on
// the whole body (hands, belly, legs and feet). Exercise: act { scene: 'body', line, npc }, correctAnswer = a part
// label from BODY_PARTS ("Head"). Wrong taps show where it was. Mounted through ActStage (act.scene === 'body').
import { useLangPack } from '../langpack/langPack';
import { useEffect, useMemo, useState } from 'react';
import type { Exercise } from '../../types';
import { layers } from '../avatar/avatarCatalog';
import { useAvatar } from '../avatar/avatarState';
import './ActScene.css';
import { gz } from '@/components/ui/Geez';

type Zone = { u0: number; v0: number; u1: number; v1: number };   // fractions of the 133×160 avatar picture
export const BODY_PARTS: Record<string, { label: [string, string]; igbo: string; face: boolean; zones: Zone[] }> = {
  head: { label: ['Head', 'Tête'], igbo: 'isi', face: true, zones: [{ u0: 0.4, v0: 0.15, u1: 0.6, v1: 0.226 }] },
  // 12/18 tap audit: the nose was a 14 px strip. Eyes / nose / mouth are now three equal bands across the face
  // (from the brow to the chin), so each is as tall as the face allows
  eye: { label: ['Eyes', 'Yeux'], igbo: 'anya', face: true, zones: [{ u0: 0.415, v0: 0.226, u1: 0.585, v1: 0.262 }] },
  nose: { label: ['Nose', 'Nez'], igbo: 'imi', face: true, zones: [{ u0: 0.415, v0: 0.262, u1: 0.585, v1: 0.298 }] },
  mouth: { label: ['Mouth', 'Bouche'], igbo: 'ọnụ', face: true, zones: [{ u0: 0.415, v0: 0.298, u1: 0.585, v1: 0.338 }] },
  ear: { label: ['Ear', 'Oreille'], igbo: 'ntị', face: true, zones: [{ u0: 0.35, v0: 0.232, u1: 0.415, v1: 0.31 }, { u0: 0.585, v0: 0.232, u1: 0.65, v1: 0.31 }] },
  hand: { label: ['Hand', 'Main'], igbo: 'aka', face: false, zones: [{ u0: 0.3, v0: 0.5, u1: 0.42, v1: 0.64 }, { u0: 0.58, v0: 0.5, u1: 0.7, v1: 0.64 }] },
  belly: { label: ['Belly', 'Ventre'], igbo: 'afọ', face: false, zones: [{ u0: 0.42, v0: 0.43, u1: 0.58, v1: 0.58 }] },
  leg: { label: ['Leg and foot', 'Jambe et pied'], igbo: 'ụkwụ', face: false, zones: [{ u0: 0.39, v0: 0.64, u1: 0.61, v1: 0.94 }] },
};

const FACE = { u0: 0.335, u1: 0.665, v0: 0.135, v1: 0.35 };       // the close-up crop (12/18: tighter, so the face is bigger)
const BODY = { u0: 0.22, u1: 0.78, v0: 0.12, v1: 0.96 };          // the whole-body crop
const PIC = 133 / 160;                                              // avatar picture aspect (w / h)

interface Props { exercise: Exercise; english: boolean; answered: boolean; correct: boolean; onPick: (label: string) => void }

export function BodyScene({ exercise, english, answered, correct, onPick }: Props) {
  const act = exercise.act!;
  const look = useAvatar().look;
  const srcs = useMemo(() => layers(look), [look]);
  const [tapped, setTapped] = useState<string | null>(null);
  useEffect(() => { setTapped(null); }, [exercise.id]);

  const goal = Object.keys(BODY_PARTS).find(k => BODY_PARTS[k].label[0] === exercise.correctAnswer) ?? 'head';
  const L = (k: string) => BODY_PARTS[k].label[english ? 0 : 1];

  function tap(k: string) {
    if (answered || tapped) return;
    setTapped(k);
    window.setTimeout(() => onPick(L(k)), 450);
  }

  const panel = (crop: typeof FACE, face: boolean) => {
    const w = crop.u1 - crop.u0, h = crop.v1 - crop.v0;
    const img = { position: 'absolute' as const, width: `${100 / w}%`, height: `${100 / h}%`, left: `${(-crop.u0 / w) * 100}%`, top: `${(-crop.v0 / h) * 100}%` };
    const pct = (z: Zone) => ({ left: `${((z.u0 - crop.u0) / w) * 100}%`, top: `${((z.v0 - crop.v0) / h) * 100}%`,
      width: `${((z.u1 - z.u0) / w) * 100}%`, height: `${((z.v1 - z.v0) / h) * 100}%` });
    return (
      <div className={`bs-panel${face ? ' bs-panel--face' : ''}`} style={{ aspectRatio: `${w * PIC} / ${h}` }}>
        {srcs.map(s => <img key={s} src={s} alt="" draggable={false} style={img} />)}
        {Object.entries(BODY_PARTS).filter(([, p]) => p.face === face).flatMap(([k, p]) => p.zones.map((z, i) => (
          <button key={`${k}${i}`} type="button" className={`bs-zone${tapped === k ? ' is-tapped' : ''}${answered && !correct && k === goal ? ' is-goal' : ''}`}
            style={pct(z)} disabled={answered || !!tapped} onClick={() => tap(k)} aria-label={L(k)} />
        )))}
      </div>
    );
  };

  const pack = useLangPack();
  const who = pack.cast[(act.npc ?? 'woman') as keyof typeof pack.cast];
  return (
    <div className="as">
      <p className="as-ask">{english ? exercise.question : exercise.questionFr}</p>
      <div className={`bs-stage${answered ? (correct ? ' as-stage--yes' : ' as-stage--no') : ''}`} data-goal={goal}>
        <div className="bs-bubble"><small>{who}:</small> <b>{gz(act.line)}</b></div>
        <div className="bs-panels">
          {panel(FACE, true)}
          {panel(BODY, false)}
        </div>
      </div>
      {answered && (
        <p className="as-overview"><b>{gz(act.line)}</b> = {L(goal)} (<b>{pack.body[goal] ?? BODY_PARTS[goal].igbo}</b>)</p>
      )}
    </div>
  );
}
