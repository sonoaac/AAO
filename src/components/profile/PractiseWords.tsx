// "Words to practise" on the profile (user 12/08: merge the old analytics page into the profile).
// Replaces the old generic "Areas for improvement" tip with the learner's REAL weakest words
// (from the word album stats: right / seen), and a quick 4-choice check on each one.
// Answers go through recordAnswer, the same as lesson answers, so stars go up as you practise.
import { useMemo, useState } from 'react';
import { IGBO_WORDS } from '../../data/igboWords';
import { wordsOf } from '../../data/langWords';

const listOf = (lang?: string) => wordsOf(lang)?.words ?? IGBO_WORDS;
import { recordAnswer, stars, type GameState } from '../../features/game/gameState';

const short = (m: string) => m.split(/[,(;]/)[0].trim();

/** The weakest words: lowest share right first, then fewest right. Only words not yet at 3 stars. */
export function weakWords(game: GameState, n = 4, lang?: string): string[] {
  const IGBO_WORDS = listOf(lang);
  return Object.entries(game.words)
    .filter(([w, s]) => IGBO_WORDS[w] && s.seen > 0 && stars(s) < 3)
    .sort(([, a], [, b]) => a.right / a.seen - b.right / b.seen || a.right - b.right)
    .slice(0, n)
    .map(([w]) => w);
}

function options(word: string, en: boolean, lang?: string): string[] {
  const IGBO_WORDS = listOf(lang);
  const right = short(en ? IGBO_WORDS[word].mean : IGBO_WORDS[word].meanFr);
  const pool = Object.entries(IGBO_WORDS)
    .map(([, v]) => short(en ? v.mean : v.meanFr))
    .filter((m, i, a) => m && m !== right && a.indexOf(m) === i);
  const pick: string[] = [];
  while (pick.length < 3 && pool.length) pick.push(pool.splice(Math.floor(Math.random() * pool.length), 1)[0]);
  return [right, ...pick].sort(() => Math.random() - 0.5);
}

export function PractiseWords({ languageId, game, en }: { languageId: string; game: GameState; en: boolean }) {
  const IGBO_WORDS = listOf(languageId);
  const weak = useMemo(() => weakWords(game, 4, languageId), [game.words]);   // eslint-disable-line react-hooks/exhaustive-deps
  const [word, setWord] = useState<string | null>(null);
  const [opts, setOpts] = useState<string[]>([]);
  const [picked, setPicked] = useState<string | null>(null);

  const start = (w: string) => { setWord(w); setOpts(options(w, en, languageId)); setPicked(null); };
  const right = word ? short(en ? IGBO_WORDS[word].mean : IGBO_WORDS[word].meanFr) : '';
  const answer = (o: string) => {
    if (picked || !word) return;
    setPicked(o);
    recordAnswer(languageId, o === right, [word], 0);
  };

  return (
    <section className="pp-card">
      <h3 className="pp-h">{en ? 'Words to practise' : 'Mots à réviser'}</h3>
      {weak.length === 0 && !word ? (
        <p className="pp-note">{Object.keys(game.words).length
          ? (en ? 'No weak words right now. Ọ dị mma! 🎉' : 'Aucun mot faible pour l\'instant. Ọ dị mma ! 🎉')
          : (en ? 'Play a lesson: the words you miss will show up here.' : 'Joue une leçon : les mots ratés s\'afficheront ici.')}</p>
      ) : word ? (
        <div className="pp-quiz">
          <p className="pp-quiz-q">{en ? 'What does' : 'Que veut dire'} <b>{word}</b> {en ? 'mean?' : '?'}</p>
          <div className="pp-quiz-opts">
            {opts.map(o => (
              <button key={o} disabled={!!picked} onClick={() => answer(o)}
                className={picked ? (o === right ? 'is-right' : o === picked ? 'is-wrong' : '') : ''}>{o}</button>
            ))}
          </div>
          {picked && (
            <div className="pp-quiz-end">
              <span>{picked === right ? (en ? '✓ Correct! ' : '✓ Juste ! ') : (en ? '✗ ' : '✗ ')}<i>{IGBO_WORDS[word].say}</i></span>
              <button onClick={() => { const next = weakWords(game).find(w => w !== word); if (next) start(next); else setWord(null); }}>
                {en ? 'Next →' : 'Suivant →'}
              </button>
            </div>
          )}
          {!picked && <button className="pp-quiz-x" onClick={() => setWord(null)}>{en ? 'Back' : 'Retour'}</button>}
        </div>
      ) : (
        <div className="pp-weak">
          {weak.map(w => {
            const s = game.words[w];
            return (
              <button key={w} className="pp-weak-w" onClick={() => start(w)}>
                <b>{w}</b>
                <small>{s.right}/{s.seen} {en ? 'right' : 'justes'}</small>
                <span>{en ? 'Practise' : 'Réviser'} ›</span>
              </button>
            );
          })}
        </div>
      )}
    </section>
  );
}
