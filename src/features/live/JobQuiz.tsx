// The timed job test / job shift (jobs.ts), in the World city (English / French). 8 s a question; running out of time or leaving the tab = wrong.
import { useEffect, useRef, useState } from 'react';
import { SECONDS, TEST_PASS, shiftPay, type Job, type Q } from './jobs';
import { moneyWord } from './oneWorld';
import { sfxRight, sfxWrong, sfxPop } from '../game/sfx';

interface Props { job: Job; mode: 'test' | 'shift'; qs: Q[]; en: boolean; onDone: (right: number) => void; onClose: () => void }

export function JobQuiz({ job, mode, qs, en, onDone, onClose }: Props) {
  const [ix, setIx] = useState(-1);                       // -1 = the start card
  const [right, setRight] = useState(0);
  const [picked, setPicked] = useState<string | null>(null);
  const [left, setLeft] = useState(SECONDS);
  const startAt = useRef(0);
  const done = ix >= qs.length;
  const cur = ix >= 0 && !done ? qs[ix] : null;

  const answer = (opt: string | null) => {
    if (!cur || picked !== null) return;
    const ok = opt === cur.right;
    setPicked(opt ?? '');
    if (ok) { sfxRight(); setRight(r => r + 1); } else sfxWrong();
    window.setTimeout(() => { setPicked(null); setIx(i => i + 1); }, ok ? 550 : 1300);
  };
  // the clock
  useEffect(() => {
    if (!cur || picked !== null) return;
    startAt.current = Date.now(); setLeft(cur.secs);
    const t = window.setInterval(() => {
      const l = cur.secs - (Date.now() - startAt.current) / 1000;
      setLeft(Math.max(0, l));
      if (l <= 0) { window.clearInterval(t); answer(null); }
    }, 100);
    const away = () => { if (document.hidden) { window.clearInterval(t); answer(null); } };   // leaving the tab = out of time
    document.addEventListener('visibilitychange', away);
    return () => { window.clearInterval(t); document.removeEventListener('visibilitychange', away); };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [ix, picked === null]);
  // report once at the end
  const reported = useRef(false);
  useEffect(() => { if (done && !reported.current) { reported.current = true; onDone(right); } }, [done]); // eslint-disable-line react-hooks/exhaustive-deps

  const money = moneyWord();
  const passed = right >= TEST_PASS;
  return (
    <div className="lr-card-wrap jq">
      <div className="lr-card jq-card" role="dialog" aria-label={en ? job.en : job.fr}>
        <p className="jq-kind">{mode === 'test' ? (en ? 'Job test' : "Test d'embauche") : (en ? 'Shift' : 'Service')} · <b>{en ? job.en : job.fr}</b></p>
        {ix < 0 && (
          <>
            <h3>{mode === 'test' ? (en ? 'Job test' : "Test d'embauche") : (en ? 'Work a shift' : 'Faire un service')}</h3>
            <p>{mode === 'test'
              ? (en ? `${qs.length} questions, about ${SECONDS} seconds each. Get ${TEST_PASS} right to get the job. Leaving the page counts as running out of time.`
                : `${qs.length} questions, environ ${SECONDS} secondes chacune. ${TEST_PASS} bonnes réponses pour avoir le poste. Quitter la page compte comme temps écoulé.`)
              : (en ? `${qs.length} quick questions, about ${SECONDS} seconds each. Pay: up to ${Math.round(job.pay * 1.25)} ${money} (all right = +25%).`
                : `${qs.length} questions rapides, environ ${SECONDS} secondes chacune. Paie : jusqu'à ${Math.round(job.pay * 1.25)} ${money} (tout juste = +25 %).`)}</p>
            <button type="button" className="lr-card-go" onClick={() => { sfxPop(); setIx(0); }}>{en ? "Let's start" : 'Commençons'}</button>
            <button type="button" className="jq-later" onClick={onClose}>{en ? 'Not now' : 'Pas maintenant'}</button>
          </>
        )}
        {cur && (
          <>
            <div className="jq-top"><span>{ix + 1} / {qs.length}</span><span>✓ {right}</span></div>
            <div className="jq-time" aria-hidden="true"><i style={{ width: `${(left / cur.secs) * 100}%` }} className={left < 3 ? 'is-low' : ''} /></div>
            <p className="jq-q">{cur.q}</p>
            <div className="jq-opts">
              {cur.options.map(o => (
                <button key={o} type="button" onClick={() => answer(o)} disabled={picked !== null}
                  className={picked !== null ? (o === cur.right ? 'is-right' : o === picked ? 'is-wrong' : '') : ''}>{o}</button>
              ))}
            </div>
            {picked === '' && <p className="jq-out">{en ? "Time's up!" : 'Temps écoulé !'}</p>}
          </>
        )}
        {done && (
          <>
            <h3>{mode === 'test' ? (passed ? (en ? 'You got the job! 🎉' : 'Poste obtenu ! 🎉') : (en ? 'Not this time' : 'Pas cette fois')) : (en ? 'Good work!' : 'Beau travail !')}</h3>
            <p>{mode === 'test'
              ? (passed ? (en ? `${right}/${qs.length}: the job is yours! Come back to work shifts and earn ${money}.` : `${right}/${qs.length} : le poste est à toi ! Reviens faire des services et gagner des ${money}.`)
                : (en ? `${right}/${qs.length}. You need ${TEST_PASS}. Practise that stage's lessons and try again in 2 minutes.` : `${right}/${qs.length}. Il en faut ${TEST_PASS}. Révise les leçons de cette étape et réessaie dans 2 minutes.`))
              : (en ? `${right}/${qs.length} right: +${shiftPay(job, right)} ${money}. Next shift in 10 minutes.` : `${right}/${qs.length} justes : +${shiftPay(job, right)} ${money}. Prochain service dans 10 minutes.`)}</p>
            <button type="button" className="lr-card-go" onClick={onClose}>{en ? 'Back to the city' : 'Retour à la ville'}</button>
          </>
        )}
      </div>
    </div>
  );
}
