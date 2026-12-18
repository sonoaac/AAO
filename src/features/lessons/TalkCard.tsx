// A character talks to you (user 12/07: "it feels more interactive if they feel speaking to a Sims character";
// formula image + action + scene + response + interaction + reaction + overview).
//   image / scene  Ugo or Adaeze standing in the village (the lesson backdrop behind)
//   action         they wave and say a line in Igbo (bubble + 🔊)
//   response       the learner answers below (options or typing)
//   reaction       right: they cheer and reply ("Nnọọ, Sam!"), wrong: hand to chin, "Mba…"
//   overview       the guide bubble underneath breaks the line into words
// Sprites: /world/igbo/talk/<who>[_cheer|_oops|_waveA|_waveB].webp (igbo_people.py -- <out> talk)
import { useEffect, useState } from 'react';
import type { Exercise } from '../../types';
import './TalkCard.css';
import { useLangPack } from '../langpack/langPack';
import { speakIgbo } from '../../utils/igboVoice';
import { VOICE_ON } from '../../utils/voiceSwitch';
import { gz } from '@/components/ui/Geez';

const FILE = { ugo: 'ugo', ada: 'woman', elder: 'elder', obinna: '../backdrop/dancer' } as const;
// talk.who -> the pack's role (names + sprite folder come from the language pack)
const ROLE = { ugo: 'ugo', ada: 'woman', elder: 'elder', obinna: 'obinna' } as const;

/** The learner's own name out of "Aha m bụ Sam" (for the reply). */
export function nameFrom(answer: string, prefix?: string): string {
  if (!prefix) return '';
  const words = answer.trim().split(/\s+/);
  const n = prefix.trim().split(/\s+/).length;
  // Zulu "Igama lami nguSipho" / Shona "Zita rangu ndiRufaro": the name is joined to the last prefix word (ngu / ndi)
  const last = prefix.trim().split(/\s+/).pop() ?? '';
  const join = /^(ngu|ndi)$/i.exec(last);
  if (join && words.length === n && new RegExp(`^${join[1]}-?.`, 'i').test(words[n - 1])) return words[n - 1].replace(new RegExp(`^${join[1]}-?`, 'i'), '').replace(/[.!?]+$/, '');
  // Amharic "ስሜ Mark ነው" / typed "sime Mark new": the name sits before ነው (is)
  return words.slice(n).join(' ').replace(/[.!?።]+$/, '').replace(/\s+(ነው|new|newu)$/i, '');
}

interface Props {
  exercise: Exercise;
  english: boolean;
  answered: boolean;
  correct: boolean;
  answer: string;          // what the learner answered (for {name})
}

export function TalkCard({ exercise, english, answered, correct, answer }: Props) {
  const talk = exercise.talk!;
  const pack = useLangPack();
  const BASE = `${pack.art}/talk`;
  const file = FILE[talk.who];
  const [frame, setFrame] = useState(0);

  useEffect(() => {                                    // wave for ~2.5 s when they greet, then stand
    setFrame(0);
    if (!talk.wave) return;
    let k = 0;
    const id = window.setInterval(() => { k++; setFrame(k); if (k >= 8) window.clearInterval(id); }, 320);
    return () => window.clearInterval(id);
  }, [exercise.id, talk.wave]);

  useEffect(() => {
    (pack.noPoses.includes(ROLE[talk.who]) ? ['_a', '_b'] : ['', '_cheer', '_oops', '_waveA', '_waveB']).forEach(sfx => { new Image().src = `${BASE}/${file}${sfx}.webp`; });
  }, [file, talk.who]);

  const pose = pack.noPoses.includes(ROLE[talk.who])
    ? (answered ? (correct ? '_b' : '_a') : talk.wave && frame < 8 && frame % 2 ? '_b' : '_a')
    : answered
      ? (correct ? '_cheer' : '_oops')
      : talk.wave && frame < 8 ? (frame % 2 ? '_waveB' : '_waveA') : '';
  const name = nameFrom(answer, exercise.acceptPrefix);
  const line = answered
    ? (correct ? (talk.reply ?? talk.line).replace('{name}', name || '') : pack.no.replace('!', '…'))
    : talk.line;

  return (
    <div className={`tc tc--${talk.who}`}>
      <div className="tc-row">
        <img className={`tc-who tc-who--${answered ? (correct ? 'yes' : 'no') : 'idle'}`}
          src={`${BASE}/${file}${pose}.webp`} alt={pack.cast[ROLE[talk.who]]} draggable={false} />
        <div className="tc-bubble" key={line}>
          <span className="tc-name">{pack.cast[ROLE[talk.who]]}</span>
          <p className="tc-line">
            {gz(line)}
            {VOICE_ON && !answered && (
              <button type="button" className="tc-hear" onClick={() => speakIgbo(talk.line)} aria-label={english ? 'Hear it' : 'Écouter'}>🔊</button>
            )}
          </p>
          {answered && !correct && <p className="tc-sub">{english ? 'no…' : 'non…'}</p>}
        </div>
      </div>
      <p className="tc-ask">{english ? exercise.question : exercise.questionFr}</p>
    </div>
  );
}
