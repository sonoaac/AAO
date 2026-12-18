import { useState, useRef } from 'react';
import { InterfaceLanguage } from '../../types';
import { EnrichedExercise } from './lessonUtils';
import { CheckCircle2, XCircle, Volume2 } from 'lucide-react';
import { playRecordedOr } from '../../utils/igboVoice';
import { gz } from '@/components/ui/Geez';

// ── Shared callback type ──────────────────────────────────────────────────────

interface ExerciseCallbacks {
  onCorrect: () => void;  // mark correct, advance
  onWrong: () => void;    // mark wrong (hearts deducted by parent), advance
}

// ─────────────────────────────────────────────────────────────────────────────
// FlashcardExercise
// Front: native word — user mentally recalls meaning — then flips — rates Easy/Hard
// ─────────────────────────────────────────────────────────────────────────────

interface FlashcardProps {
  exercise: EnrichedExercise;
  interfaceLanguage: InterfaceLanguage;
  callbacks: ExerciseCallbacks;
}

export function FlashcardExercise({ exercise, interfaceLanguage, callbacks }: FlashcardProps) {
  const [flipped, setFlipped] = useState(false);
  const isEn = interfaceLanguage === 'en';

  const front = isEn ? exercise.question : (exercise.questionFr || exercise.question);
  const back  = isEn ? exercise.correctAnswer : (exercise.correctAnswerFr || exercise.correctAnswer);

  return (
    <div className="ls-flashcard-wrap">
      <p className="ls-flashcard-instruction">
        {isEn ? 'What does this mean in English?' : 'Que signifie cela en anglais ?'}
      </p>

      <div className={`ls-flashcard${flipped ? ' ls-flashcard--flipped' : ''}`} onClick={() => setFlipped(f => !f)}>
        <div className="ls-flashcard-front">
          <span className="ls-flashcard-face-label">{isEn ? 'Native word' : 'Mot natif'}</span>
          <p className="ls-flashcard-word">{gz(front)}</p>
          <span className="ls-flashcard-tap-hint">{isEn ? 'Tap to flip' : 'Appuyez pour retourner'}</span>
        </div>
        <div className="ls-flashcard-back">
          <span className="ls-flashcard-face-label">{isEn ? 'Meaning' : 'Signification'}</span>
          <p className="ls-flashcard-meaning">{gz(back)}</p>
          <span className="ls-flashcard-tap-hint">{isEn ? 'Tap to flip back' : 'Appuyez pour retourner'}</span>
        </div>
      </div>

      {flipped && (
        <div className="ls-flashcard-rate">
          <p className="ls-flashcard-rate-label">
            {isEn ? 'How well did you know it?' : 'Dans quelle mesure le connaissiez-vous ?'}
          </p>
          <div className="ls-flashcard-rate-btns">
            <button className="ls-flashcard-btn-hard" onClick={callbacks.onWrong}>
              <XCircle style={{ width: 16, height: 16 }} />
              {isEn ? 'Hard — review again' : 'Difficile — revoir'}
            </button>
            <button className="ls-flashcard-btn-easy" onClick={callbacks.onCorrect}>
              <CheckCircle2 style={{ width: 16, height: 16 }} />
              {isEn ? 'Got it!' : 'Compris !'}
            </button>
          </div>
        </div>
      )}
    </div>
  );
}

// ─────────────────────────────────────────────────────────────────────────────
// AudioMatchExercise
// Plays TTS audio of the correct answer — user picks from written options
// ─────────────────────────────────────────────────────────────────────────────

interface AudioMatchProps {
  exercise: EnrichedExercise;
  interfaceLanguage: InterfaceLanguage;
  shuffledOptions: string[];
  userAnswer: string;
  showFeedback: boolean;
  isCorrect: boolean;
  onSelect: (opt: string) => void;
}

export function AudioMatchExercise({
  exercise,
  interfaceLanguage,
  shuffledOptions,
  userAnswer,
  showFeedback,
  isCorrect,
  onSelect,
}: AudioMatchProps) {
  const isEn = interfaceLanguage === 'en';
  const [played, setPlayed] = useState(false);
  const utterRef = useRef<SpeechSynthesisUtterance | null>(null);

  const getCorrectAnswer = () =>
    !isEn && exercise.correctAnswerFr ? exercise.correctAnswerFr : exercise.correctAnswer;

  const playAudio = () => {
    setPlayed(true);
    playRecordedOr(exercise.correctAnswer, () => {              // a real recorded voice when there is one (Igbo)
      if (!('speechSynthesis' in window)) return;
      window.speechSynthesis.cancel();
      const utter = new SpeechSynthesisUtterance(exercise.correctAnswer);
      utter.rate = 0.85;
      utter.pitch = 1;
      utterRef.current = utter;
      window.speechSynthesis.speak(utter);
    });
  };

  const correctAnswer = getCorrectAnswer();

  return (
    <div className="ls-audio-wrap">
      {/* Play button */}
      <button
        className={`ls-audio-play-btn${played ? ' ls-audio-play-btn--played' : ''}`}
        onClick={playAudio}
        aria-label="Play audio"
      >
        <Volume2 style={{ width: 32, height: 32 }} />
        <span>{played ? (isEn ? 'Play again' : 'Rejouer') : (isEn ? 'Play audio' : 'Écouter')}</span>
      </button>

      <p className="ls-audio-instruction">
        {isEn ? 'Which option matches what you heard?' : 'Quelle option correspond à ce que vous avez entendu ?'}
      </p>

      {/* Options — same grid as multiple-choice */}
      <div className="ls-options-grid">
        {shuffledOptions.map((option, i) => {
          const isSelected     = userAnswer === option;
          const isCorrectOpt   = option === correctAnswer;
          const showCorrect    = showFeedback && isCorrectOpt;
          const showIncorrect  = showFeedback && isSelected && !isCorrect;
          return (
            <button
              key={i}
              disabled={showFeedback || !played}
              onClick={() => onSelect(option)}
              className={`ls-option-btn${showCorrect ? ' ls-option-btn--correct' : showIncorrect ? ' ls-option-btn--wrong' : isSelected ? ' ls-option-btn--selected' : ''}`}
            >
              <span>{gz(option)}</span>
              {showCorrect   && <CheckCircle2 style={{ width: 18, height: 18, flexShrink: 0 }} />}
              {showIncorrect && <XCircle      style={{ width: 18, height: 18, flexShrink: 0 }} />}
            </button>
          );
        })}
      </div>

      {!played && (
        <p className="ls-audio-must-play">
          {isEn ? '⬆ You must play the audio before answering.' : '⬆ Vous devez écouter l\'audio avant de répondre.'}
        </p>
      )}
    </div>
  );
}

// ─────────────────────────────────────────────────────────────────────────────
// WordOrderExercise
// Given English sentence + shuffled native-word tiles — tap tiles to assemble
// ─────────────────────────────────────────────────────────────────────────────

interface WordOrderProps {
  exercise: EnrichedExercise;
  interfaceLanguage: InterfaceLanguage;
  showFeedback: boolean;
  isCorrect: boolean;
  /** the right answer in the interface language (meaning tiles) or the target language */
  answer: string;
  /** the question's other options (meaning tiles take their wrong words from them) */
  options?: string[];
  /** called as soon as every slot is filled; returns false = wrong first try, the learner gets one more go */
  onAnswer: (assembled: string) => boolean;
}

const tidy = (w: string) => w.toLowerCase().replace(/[?!.,;:“”"'’()…]/g, '');
const wordsOf = (t: string) => t.replace(/\(.*?\)/g, '').replace(/[?!.,;:…]/g, ' ').trim().split(/\s+/).filter(Boolean);
const FILL_EN = ['is', 'the', 'it', 'you', 'on', 'why', 'my', 'a', 'to', 'what', 'he', 'are'];
const FILL_FR = ['est', 'le', 'la', 'tu', 'sur', 'pourquoi', 'mon', 'un', 'à', 'que', 'il', 'es'];
function seeded(str: string) { let h = 2166136261; for (const c of str) h = Math.imul(h ^ c.charCodeAt(0), 16777619); return () => ((h = Math.imul(h ^ (h >>> 15), 2246822507) >>> 0) / 4294967296); }

/** The tile bank: meaning tiles = the answer's words + about 7 in all, wrong ones taken from the other options, then little words */
function tilesFor(exercise: EnrichedExercise, answer: string, options: string[] | undefined, en: boolean): string[] {
  if (!exercise.meaningTiles) return exercise.wordTiles ?? answer.split(' ');
  const right = wordsOf(answer);
  const have = new Set(right.map(tidy));
  const rnd = seeded(exercise.id);
  const extra: string[] = [];
  const pool = (options ?? []).filter(o => o !== answer).flatMap(wordsOf);
  for (const w of [...pool.sort(() => rnd() - 0.5), ...(en ? FILL_EN : FILL_FR).slice().sort(() => rnd() - 0.5)]) {
    if (right.length + extra.length >= Math.max(7, right.length + 3)) break;
    if (!have.has(tidy(w))) { have.add(tidy(w)); extra.push(w.replace(/[?!.,;:]/g, '')); }
  }
  return [...right, ...extra].sort(() => rnd() - 0.5);
}

export function WordOrderExercise({
  exercise,
  interfaceLanguage,
  showFeedback,
  isCorrect,
  answer,
  options,
  onAnswer,
}: WordOrderProps) {
  const isEn = interfaceLanguage === 'en';
  const [tiles] = useState(() => tilesFor(exercise, answer, options, isEn).map((w, i) => ({ w, i })));
  const need = exercise.meaningTiles ? wordsOf(answer).length : (exercise.wordTiles ?? answer.split(' ')).length;
  const [picked, setPicked] = useState<number[]>([]);   // tile ids in the answer row, in order
  const [grey, setGrey] = useState<Set<number>>(new Set());
  const [locked, setLocked] = useState(0);              // tiles at the start that were right on the first try stay put
  const [shake, setShake] = useState(false);
  const [tried, setTried] = useState(false);

  const submit = (ids: number[]) => {
    const assembled = ids.map(id => tiles[id].w).join(' ');
    if (onAnswer(assembled)) return;
    // wrong first try: shake, keep the right start, send the rest back and grey out the words that aren't in the answer
    const right = wordsOf(answer).map(tidy);
    let keep = 0;
    while (keep < ids.length && tidy(tiles[ids[keep]].w) === right[keep]) keep++;
    setShake(true);
    setTried(true);
    window.setTimeout(() => {
      setShake(false);
      setPicked(ids.slice(0, keep));
      setLocked(keep);
      setGrey(g => { const n = new Set(g); ids.slice(keep).forEach(id => { if (!right.includes(tidy(tiles[id].w))) n.add(id); }); return n; });
    }, 600);
  };

  const add = (id: number) => {
    if (showFeedback || shake || picked.includes(id) || grey.has(id)) return;
    const next = [...picked, id];
    setPicked(next);
    if (next.length >= need) submit(next);
  };
  const remove = (pos: number) => {
    if (showFeedback || shake || pos < locked) return;
    setPicked(p => p.filter((_, i) => i !== pos));
  };

  const rowClass = showFeedback ? (isCorrect ? ' ls-word-order-assembled--correct' : ' ls-word-order-assembled--wrong') : shake ? ' ls-word-order-assembled--shake' : '';

  return (
    <div className="ls-word-order-wrap">
      {!showFeedback && (
        <p className="ls-word-order-hint">
          {exercise.meaningTiles
            ? (isEn ? 'Tap the words to say what it means' : 'Touchez les mots pour dire ce que ça veut dire')
            : (isEn ? 'Tap the words to build the sentence' : 'Touchez les mots pour faire la phrase')}
        </p>
      )}
      <div className={`ls-word-order-assembled${rowClass}`}>
        {picked.map((id, pos) => (
          <button key={id} className={`ls-word-tile ls-word-tile--selected${pos < locked ? ' ls-word-tile--locked' : ''}`} onClick={() => remove(pos)}>{gz(tiles[id].w)}</button>
        ))}
        {!showFeedback && Array.from({ length: Math.max(0, need - picked.length) }, (_, k) => <span key={'s' + k} className="ls-word-slot" />)}
      </div>
      <div className="ls-word-tile-bank">
        {tiles.map(({ w, i }) => (
          <button key={i} className={`ls-word-tile${picked.includes(i) ? ' ls-word-tile--used' : ''}${grey.has(i) ? ' ls-word-tile--grey' : ''}`}
            onClick={() => add(i)} disabled={showFeedback || picked.includes(i) || grey.has(i)}>{gz(w)}</button>
        ))}
      </div>
      {tried && !showFeedback && (
        <p className="ls-retry-note">{isEn ? 'Not quite. One more try!' : 'Presque. Encore un essai !'}</p>
      )}
    </div>
  );
}
