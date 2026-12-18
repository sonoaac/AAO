// The interactive village path for a stage (Igbo stage 1 = Ama Obodo), notes/game-design.md.
// Each lesson is a villager standing on the path: tap them and they talk to you in Igbo (🔊), tell you what
// they need, and "Help" starts their lesson. The next one has a "!" over their head (RPG quest-giver),
// finished ones cheer and show friendship hearts. Slot 5 is a chest (open it once for XP). Things lie
// around the path (goat, yam, pot…): tap one and name it in Igbo, 3 a day. The banner greets you for
// the real time of day.
import { useMemo, useState } from 'react';
import { createPortal } from 'react-dom';
import type { Lesson } from '../../types';
import { speakIgbo, speakIgboIfRecorded } from '../../utils/igboVoice';
import { VOICE_ON } from '../../utils/voiceSwitch';
import { CastStop, encountersFor, greetingFor, helloIn } from './stageCast';
import { packOf } from '../langpack/langPack';
import { openChest, recordEncounter, useGame, currentTitle, TITLES, stars } from './gameState';
import { sfxChest, sfxPop, sfxRight, sfxWrong } from './sfx';
import { MarketStall } from '../avatar/MarketStall';
import './VillageStreet.css';
import { Ico } from '@/components/ui/Ico';

interface Props {
  languageId: string;
  cast: CastStop[];
  lessons: Lesson[];
  isEnglish: boolean;
  isLessonCompleted: (id: string) => boolean;
  isLessonUnlocked: (l: Lesson) => boolean;
  onStart: (l: Lesson) => void;
  onBonusXp?: (xp: number) => void;
  onOpenAlbum?: () => void;
  onOpenQuests?: () => void;
  stageIndex?: number;            // each stage shows its own part of the village ground
}

const XS = [50, 24, 74, 30, 70, 26, 52];          // zigzag: x % of each stop
const ROW = 168;                                     // px between stops
const TOP = 40;
// languages whose town map render wrote /world/<lang>/ground.webp (Chichewa: not yet, it keeps the Igbo ground)
const HAS_GROUND = new Set(['yoruba', 'hausa', 'swahili', 'zulu', 'twi', 'lingala', 'shona', 'chichewa', 'wolof', 'somali', 'moore', 'amharic']);
const GROUND = ['30% 40%', '78% 85%', '10% 90%', '90% 15%', '55% 5%', '5% 10%', '60% 60%'];   // ground.webp crop per stage

type Talk = { stop: CastStop; lesson?: Lesson };
type Quiz = { id: string; word: string; en: string; fr: string; options: string[]; picked?: string };

export function VillageStreet({ languageId, cast, lessons, isEnglish, isLessonCompleted, isLessonUnlocked, onStart, onBonusXp, onOpenAlbum, onOpenQuests, stageIndex = 0 }: Props) {
  const game = useGame(languageId);
  const [talk, setTalk] = useState<Talk | null>(null);
  const [quiz, setQuiz] = useState<Quiz | null>(null);
  const [opening, setOpening] = useState(false);
  const greet = greetingFor(languageId);
  const pack = packOf(languageId);
  const igbo = languageId === 'igbo';
  const ENCOUNTERS = useMemo(() => encountersFor(languageId), [languageId]);
  const langName = pack?.name ?? 'Igbo';
  const en = isEnglish;

  const nextSlot = lessons.findIndex(l => isLessonUnlocked(l) && !isLessonCompleted(l.id));
  const height = TOP + ROW * cast.length + 20;

  // today's things to find: 3 of the five, placed between stops, gone once tried
  const items = useMemo(() => {
    let h = 0;
    for (const c of new Date().toDateString()) h = (h * 31 + c.charCodeAt(0)) >>> 0;
    const pool = [...ENCOUNTERS];
    const out: typeof ENCOUNTERS = [];
    while (out.length < 3 && pool.length) { h = (h * 1103515245 + 12345) >>> 0; out.push(pool.splice(h % pool.length, 1)[0]); }
    return out.map((e, i) => ({ ...e, row: 0.5 + i * 2, x: (XS[i * 2] + XS[i * 2 + 1]) / 2 > 50 ? 13 : 87 }));   // the side the road isn't on
  }, [ENCOUNTERS]);
  const claimable = game.quests.filter(q => q.progress >= q.target && !q.claimed).length;
  const wordCount = Object.values(game.words).filter(w => stars(w) > 0).length;
  const title = TITLES[currentTitle(game, languageId)] ?? TITLES[currentTitle(game, 'igbo')];

  const tapStop = (stop: CastStop) => {
    sfxPop();
    setTalk({ stop, lesson: lessons[stop.slot] });
    void speakIgboIfRecorded(lineFor(stop));
  };

  const lineFor = (stop: CastStop) => {
    const hearts = stop.friend ? game.friends[stop.friend] ?? 0 : 0;
    return hearts > 0 && game.name && stop.kind === 'villager' ? `${helloIn(languageId)}, ${game.name}!` : stop.line;
  };
  const glossFor = (stop: CastStop) => {
    const hearts = stop.friend ? game.friends[stop.friend] ?? 0 : 0;
    return hearts > 0 && game.name && stop.kind === 'villager'
      ? (en ? `Hello, ${game.name}!` : `Bonjour, ${game.name} !`)
      : (en ? stop.gloss[0] : stop.gloss[1]);
  };

  const openItem = (e: typeof items[number]) => {
    sfxPop();
    const others = ENCOUNTERS.filter(x => x.id !== e.id).map(x => x.word).sort(() => Math.random() - 0.5).slice(0, 2);
    setQuiz({ ...e, options: [e.word, ...others].sort(() => Math.random() - 0.5) });
  };
  const answerItem = (w: string) => {
    if (!quiz || quiz.picked) return;
    const ok = w === quiz.word;
    setQuiz({ ...quiz, picked: w });
    if (ok) { sfxRight(); onBonusXp?.(5); } else sfxWrong();
    void speakIgbo(quiz.word);
    recordEncounter(languageId, quiz.id, ok, quiz.word);
  };

  const chestReady = (stop: CastStop) => {
    const l = lessons[stop.slot];
    return !!l && isLessonCompleted(l.id) && !game.chests.includes(l.id);
  };
  const open = (l: Lesson) => {
    setOpening(true); sfxChest();
    window.setTimeout(() => { const xp = openChest(languageId, l.id); if (xp) onBonusXp?.(xp); setOpening(false); }, 700);
  };

  return (
    <div className="vs">
      <div className="vs-top">
        <button className="vs-greet" onClick={() => speakIgbo(greet.line)} title={VOICE_ON ? (en ? 'Hear it' : 'Écouter') : undefined}>
          <span className="vs-greet-icon">{greet.icon}</span>
          <span><b>{game.name ? `${greet.line.replace(/!$/, '')}, ${game.name}!` : greet.line}</b><small>{en ? greet.en : greet.fr}{VOICE_ON && ' 🔊'}</small></span>
        </button>
        <div className="vs-chips">
          <span className="vs-chip vs-chip--title" title={en ? 'Your title' : 'Ton titre'}>🏷️ {title[0]}<small>{en ? title[1] : title[2]}</small></span>
          <button className="vs-chip" onClick={onOpenAlbum}><Ico name="book" /> {wordCount}<small>{en ? 'words' : 'mots'}</small></button>
          <button className={`vs-chip${claimable ? ' vs-chip--hot' : ''}`} onClick={onOpenQuests}><Ico name="star" /> {claimable || game.quests.filter(q => q.claimed).length + '/' + game.quests.length}<small>{en ? 'quests' : 'quêtes'}</small></button>
        </div>
      </div>

      <div className="vs-street" style={{ height, backgroundPosition: GROUND[stageIndex % GROUND.length], ...(!igbo && pack && HAS_GROUND.has(languageId) ? { backgroundImage: `url('${pack.art}/ground.webp')` } : {}) }}>
        <svg className="vs-road" viewBox={`0 0 100 ${height}`} preserveAspectRatio="none" aria-hidden="true">
          <polyline points={cast.map((_, i) => `${XS[i % XS.length]},${TOP + ROW * i + 70}`).join(' ')} />
        </svg>

        {/* the market stall (Ahịa): beside the 3rd stop, on the side the road isn't on */}
        {igbo && cast.length > 2 && <MarketStall en={en} style={{ left: '1%', top: TOP + ROW * 2 - 36 }} />}

        {items.filter(e => !game.encounters.includes(e.id)).map(e => (
          <button key={e.id} className="vs-item" style={{ left: `${e.x}%`, top: TOP + ROW * e.row + 60 }} onClick={() => openItem(e)}
            aria-label={en ? `Something here: ${e.en}` : `Quelque chose ici : ${e.fr}`}>
            <img src={`/world/igbo/items/${e.id}.webp`} alt="" draggable={false} />
            <span className="vs-item-spark">?</span>
          </button>
        ))}

        {cast.map((stop, i) => {
          const l = lessons[stop.slot];
          const done = !!l && isLessonCompleted(l.id);
          const unlocked = !!l && isLessonUnlocked(l);
          const isNext = stop.slot === nextSlot;
          const hearts = stop.friend ? game.friends[stop.friend] ?? 0 : 0;
          const state = done ? 'done' : isNext ? 'next' : unlocked ? 'open' : 'locked';
          const src = stop.kind === 'chest'
            ? `${stop.sprite}${done && !chestReady(stop) ? '_open' : ''}.webp`
            : `${stop.sprite}${done && stop.poses ? '_cheer' : ''}.webp`;
          return (
            <button key={stop.slot} className={`vs-stop vs-stop--${state} vs-stop--${stop.kind}`}
              style={{ left: `${XS[i % XS.length]}%`, top: TOP + ROW * i }} onClick={() => tapStop(stop)}
              aria-label={`${stop.name}: ${en ? stop.help[0] : stop.help[1]}`}>
              {isNext && <span className="vs-bang">!</span>}
              {stop.kind === 'chest' && chestReady(stop) && <span className="vs-bang vs-bang--gold">★</span>}
              <span className="vs-patch" />
              <img className="vs-sprite" src={src} alt="" draggable={false} />
              <span className="vs-name">
                {state === 'locked' && <><Ico name="lock" size="1.05em" /> </>}{stop.name}
                {stop.friend && <span className="vs-hearts">{'♥'.repeat(hearts)}{'♡'.repeat(3 - hearts)}</span>}
              </span>
              <span className="vs-num">{i + 1}</span>
            </button>
          );
        })}
      </div>

      {talk && createPortal((() => {
        const { stop, lesson } = talk;
        const done = !!lesson && isLessonCompleted(lesson.id);
        const unlocked = !!lesson && isLessonUnlocked(lesson);
        const hearts = stop.friend ? game.friends[stop.friend] ?? 0 : 0;
        const before = lessons.find(x => isLessonUnlocked(x) && !isLessonCompleted(x.id));
        const beforeStop = cast.find(c => lessons[c.slot]?.id === before?.id);
        return (
          <div className="vs-sheet-back" onClick={() => setTalk(null)}>
            <div className="vs-sheet" role="dialog" aria-label={stop.name} onClick={e => e.stopPropagation()}>
              <button className="vs-x" onClick={() => setTalk(null)} aria-label={en ? 'Close' : 'Fermer'}>×</button>
              <div className="vs-sheet-who">
                <img src={stop.kind === 'chest'
                  ? `${stop.sprite}${(done && !chestReady(stop)) || opening ? '_open' : ''}.webp`
                  : `${stop.sprite}${done && stop.poses ? '_cheer' : ''}.webp`}
                  className={opening ? 'vs-shake' : ''} alt="" draggable={false} />
                <div>
                  <h3>{stop.name}</h3>
                  {stop.friend && <p className="vs-sheet-hearts">{'♥'.repeat(hearts)}{'♡'.repeat(3 - hearts)} <small>{en ? 'friendship' : 'amitié'}</small></p>}
                </div>
              </div>
              <button className="vs-say" onClick={() => speakIgbo(lineFor(stop))}>
                <b>{lineFor(stop)}</b>{VOICE_ON && <span aria-hidden="true"> 🔊</span>}
                <small>{glossFor(stop)}</small>
              </button>
              <p className="vs-help">{en ? stop.help[0] : stop.help[1]}</p>
              {lesson && <p className="vs-lesson">{en ? lesson.title : (lesson.titleFr || lesson.title)}</p>}
              {stop.kind === 'chest' && done && chestReady(stop) ? (
                <button className="vs-go vs-go--gold" onClick={() => open(lesson!)} disabled={opening}>🎁 {en ? 'Open the chest (+20 XP)' : 'Ouvre le coffre (+20 XP)'}</button>
              ) : unlocked && lesson ? (
                <button className="vs-go" onClick={() => { setTalk(null); onStart(lesson); }}>
                  {done ? (en ? 'Play again' : 'Rejouer') : stop.kind === 'chest' ? (en ? 'Start the revision' : 'Commencer la révision') : (en ? `Help ${stop.name}` : `Aider ${stop.name}`)} →
                </button>
              ) : (
                <p className="vs-locked"><Ico name="lock" /> {en ? `First help ${beforeStop?.name ?? 'the one before'}.` : `Aide d'abord ${beforeStop?.name ?? "la personne d'avant"}.`}</p>
              )}
            </div>
          </div>
        );
      })(), document.body)}

      {quiz && createPortal(
        <div className="vs-sheet-back" onClick={() => quiz.picked && setQuiz(null)}>
          <div className="vs-sheet vs-quiz" role="dialog" onClick={e => e.stopPropagation()}>
            <button className="vs-x" onClick={() => setQuiz(null)} aria-label={en ? 'Close' : 'Fermer'}>×</button>
            <img className="vs-quiz-pic" src={`/world/igbo/items/${quiz.id}.webp`} alt="" draggable={false} />
            <h3>{en ? `What is this in ${langName}?` : `Comment dit-on ça en ${langName.toLowerCase()} ?`}</h3>
            <div className="vs-quiz-opts">
              {quiz.options.map(o => (
                <button key={o} onClick={() => answerItem(o)} disabled={!!quiz.picked}
                  className={quiz.picked ? (o === quiz.word ? 'is-right' : o === quiz.picked ? 'is-wrong' : '') : ''}>{o}</button>
              ))}
            </div>
            {quiz.picked && (
              <p className="vs-quiz-out">
                {quiz.picked === quiz.word ? `${igbo ? 'Ọ dị mma!' : pack?.good ?? 'Ọ dị mma!'} +5 XP · ${en ? 'new word card' : 'nouvelle carte'}` : (igbo ? 'Mba…' : pack?.no ?? 'Mba…')}
                <br /><b>{quiz.word}</b> = {en ? quiz.en : quiz.fr} {VOICE_ON && <button className="vs-mini" onClick={() => speakIgbo(quiz.word)}>🔊</button>}
              </p>
            )}
            {quiz.picked && <button className="vs-go" onClick={() => setQuiz(null)}>{en ? 'Continue' : 'Continuer'}</button>}
          </div>
        </div>
      , document.body)}
    </div>
  );
}
