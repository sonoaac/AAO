// The region's character reacts to every answer: cheers (arms up) when right, thinks (hand to chin)
// when wrong, and says a line that mixes the interface language with the language being learnt.
// Pictures: /world/characters/guide_<region>[_cheer|_oops].webp (a few KB each, Blender renders).
import { useEffect, useRef } from 'react';
import type { Exercise } from '../../types';
import { guideLine } from './praise';
import { speakIgbo } from '../../utils/igboVoice';
import { VOICE_ON } from '../../utils/voiceSwitch';

interface Props {
  guideBase: string;              // e.g. /world/characters/guide_west
  languageId: string;
  exercise: Exercise;
  correct: boolean;
  answer: string;                 // the correct answer
  english: boolean;
  note?: string;                  // small line under the bubble (e.g. "You'll get another try later.")
  picked?: string;                // what the learner answered (to explain a wrong pick)
  noFigure?: boolean;             // picture scenes: the woman in the scene reacts instead
}

function seedOf(s: string) {
  let h = 7;
  for (let i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) | 0;
  return h;
}

export function GuideFeedback({ guideBase, languageId, exercise, correct, answer, english, note, picked, noFigure }: Props) {
  const line = guideLine(languageId, exercise, correct, answer, english, seedOf(exercise.id), picked);
  const ref = useRef<HTMLDivElement>(null);
  // the bubble can be taller than the space above the bottom bar on phones: bring it into view
  useEffect(() => {
    const t = window.setTimeout(() => ref.current?.scrollIntoView({ behavior: 'smooth', block: 'nearest' }), exercise.talk || exercise.place ? 1400 : 120);   // talking characters: let the learner see them react first
    return () => window.clearTimeout(t);
  }, [exercise.id]);
  const words = line.words?.filter(w => w.word.toLowerCase() !== w.mean.toLowerCase());
  return (
    <div ref={ref} className={`ls-gfb ${correct ? 'ls-gfb--yes' : 'ls-gfb--no'}${noFigure ? ' ls-gfb--solo' : ''}`} role="status">
      {!noFigure && <div className="ls-gfb-figure">
        <img className="ls-gfb-guide" src={`${guideBase}_${correct ? 'cheer' : 'oops'}.webp`} alt="" draggable={false} />
        {correct && (<><i className="ls-gfb-spark" /><i className="ls-gfb-spark" /><i className="ls-gfb-spark" /></>)}
      </div>}
      <div className="ls-gfb-bubble">
        <p className="ls-gfb-shout">
          {line.shout}
          {line.gloss && <span className="ls-gfb-gloss"> {line.gloss}</span>}
        </p>
        {line.picked && <p className="ls-gfb-picked">{line.picked}</p>}
        <p className="ls-gfb-body">{line.body}</p>
        {words && words.length > 0 && (
          <div className="ls-gfb-words" aria-label={english ? 'Word by word' : 'Mot à mot'}>
            {words.map((w, i) => (
              <button key={i} type="button" className="ls-gfb-word" onClick={() => speakIgbo(w.word, w.say)}
                title={VOICE_ON ? (english ? 'Hear it' : 'Écouter') : undefined}>
                <b>{w.word}</b>
                <span className="ls-gfb-word-mean">{w.mean}</span>
                <span className="ls-gfb-word-say">{VOICE_ON ? '🔊 ' : ''}{w.say}</span>
              </button>
            ))}
          </div>
        )}
        {line.lit && <p className="ls-gfb-lit">{english ? 'Word for word: ' : 'Mot à mot : '}<i>{line.lit}</i></p>}
        {note && <p className="ls-gfb-note">{note}</p>}
      </div>
    </div>
  );
}
