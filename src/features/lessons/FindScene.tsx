// "Find it" and "What time is it?" scenes (12/17, see sceneFind.ts). A villager says a word you already learned; you tap
// the thing in the yard / at the stall, or the village at the right time of day. A wrong tap turns red and the right one
// green; every picture gets its name once you have answered (user: clear pictures, labels help).
import { useEffect, useState } from 'react';
import type { EnrichedExercise } from './lessonUtils';
import { useLangPack } from '../langpack/langPack';
import { findLabel } from './sceneFind';
import './FindScene.css';
import { gz } from '@/components/ui/Geez';

interface Props { exercise: EnrichedExercise; english: boolean; answered: boolean; correct: boolean; onPick: (label: string) => void }

export function FindScene({ exercise, english, answered, correct, onPick }: Props) {
  const f = exercise.find!;
  const pack = useLangPack();
  const [tapped, setTapped] = useState<string | null>(null);
  useEffect(() => { setTapped(null); }, [exercise.id]);
  const cast = pack.cast as Record<string, string>;
  const goal = f.choices.find(k => findLabel(f.kind, k, true, cast) === exercise.correctAnswer) ?? f.choices[0];
  const name = pack.cast[f.who];
  const pose = answered ? (correct ? '_cheer' : '_oops') : '';
  const tap = (k: string) => { if (answered) return; setTapped(k); onPick(findLabel(f.kind, k, english, cast)); };
  const state = (k: string) => !answered ? '' : k === goal ? ' fs-pick--right' : k === tapped ? ' fs-pick--wrong' : ' fs-pick--other';
  const say = <div className="fs-say"><b>{name}</b><span>{gz(answered && correct ? `${f.line}! 😊` : `${f.line}!`)}</span></div>;
  const ask = <p className="fs-ask">{f.kind === 'time'
    ? (english ? `${name} greets you. What time of day is it?` : `${name} te salue. Quel moment de la journée ?`)
    : (english ? `${name} names a thing. Tap it.` : `${name} nomme une chose. Touche-la.`)}</p>;

  if (f.kind === 'who') {
    // three people in a place (Adaeze's bedroom, the classroom, the Obi yard); the line floats above them
    const BG = { room: `${pack.art}/room/room_open_on.webp`, class: `${pack.art}/school/school.webp`, yard: `${pack.art}/obi/obi.webp`, stall: `${pack.art}/food/food.webp` };
    const where = BG[f.bg ?? 'yard'];
    const askWho = f.mode === 'to'
      ? (english ? 'Who is this said to? Tap them.' : 'À qui le dit-on ? Touche la personne.')
      : (english ? 'Who says this? Tap them.' : 'Qui dit cela ? Touche la personne.');
    return (
      <div className="fs fs--who">
        <p className="fs-ask">{askWho}</p>
        <div className={`fs-stage fs-stage--${f.bg ?? 'yard'}`} style={{ backgroundImage: `url('${where}')` }}>
          <div className="fs-heard"><span>🗣</span>{gz(f.line)}</div>
          <div className="fs-people">
            {f.choices.map(k => {
              const me = answered && k === goal;
              return (
                <button key={k} type="button" className={`fs-person${state(k)}`} onClick={() => tap(k)} disabled={answered}
                  aria-label={answered || k !== 'elder' ? cast[k] : (english ? 'a new person' : 'une nouvelle personne')}>
                  <img src={`${pack.art}/talk/${k}${me ? (correct ? '_cheer' : '') : ''}.webp`} alt="" draggable={false} />
                  {answered && <span className="fs-tag fs-tag--in">{cast[k]}</span>}
                </button>
              );
            })}
          </div>
        </div>
      </div>
    );
  }
  if (f.kind === 'time') {
    return (
      <div className="fs fs--time">
        <div className="fs-who-row">
          <img className="fs-who-head" src={`${pack.art}/talk/${f.who}${pose}.webp`} alt={name} draggable={false} />
          {say}
        </div>
        {ask}
        <div className="fs-times">
          {f.choices.map(k => (
            <button key={k} type="button" className={`fs-time${state(k)}`} onClick={() => tap(k)} disabled={answered}
              aria-label={answered ? findLabel('time', k, english) : (english ? 'a time of day' : 'un moment de la journée')}>
              <img src={`${pack.art}/time/${k}.webp`} alt="" draggable={false} />
              {answered && <span className="fs-tag">{findLabel('time', k, english)}{f.words?.[k] ? ` · ${f.words[k]}` : ''}</span>}
            </button>
          ))}
        </div>
      </div>
    );
  }
  const bg = f.bg === 'stall' ? `${pack.art}/food/food.webp` : `${pack.art}/obi/obi.webp`;
  return (
    <div className="fs fs--find">
      {ask}
      <div className="fs-stage" style={{ backgroundImage: `url('${bg}')` }}>
        <img className="fs-who" src={`${pack.art}/talk/${f.who}${pose}.webp`} alt={name} draggable={false} />
        {say}
        <div className="fs-things">
          {f.choices.map(k => (
            <button key={k} type="button" className={`fs-thing${state(k)}`} onClick={() => tap(k)} disabled={answered}
              aria-label={answered ? findLabel('find', k, english) : (english ? 'a thing' : 'une chose')}>
              <img src={`${pack.art}/find/${k}.webp`} alt="" draggable={false} />
              {answered && <span className="fs-tag fs-tag--in">{findLabel('find', k, english)}</span>}
            </button>
          ))}
        </div>
      </div>
    </div>
  );
}
