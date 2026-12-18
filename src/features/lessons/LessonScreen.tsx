import { useState, useEffect, useMemo, useRef } from 'react';
import { LangPackProvider, packOf, IGBO_PACK } from '../langpack/langPack';
import { InterfaceLanguage, Lesson } from '../../types';
import { X, CheckCircle2, XCircle, Lightbulb, RotateCcw, Home } from 'lucide-react';
import { checkAnswer, normalizeAnswer } from '../../utils/answerCheck';
import { getLanguageById } from '../../data/languages';
import { culturalFacts } from '../../data/culturalFacts';
import {
  extractTeachVocab,
  buildEnrichedQueue,
  EnrichedExercise,
} from './lessonUtils';
import { TeachMode, PreviewPhase } from './IntroPhases';
import { FlashcardExercise, AudioMatchExercise, WordOrderExercise } from './ExerciseTypes';
import { CulturalCardExercise, ToneTrainerExercise } from './EnrichedExercises';
import { ConversationExercise, StoryExercise } from './AdvancedExercises';
import { GuideFeedback } from './GuideFeedback';
import { RoomScene } from './RoomScene';
import { PlaceScene } from './PlaceScene';
import { ActScene } from './ActScene';
import { ActStage } from './ActStage';
import { LiveStep, liveTaskFor } from '../live/LiveStep';
import { LiveDo } from '../live/LiveDo';
import { taughtLiveWords, LIVE_WORDS, cookFor } from '../live/liveWords';
import { LiveCook } from '../live/LiveCook';
import { getStagesForLanguage } from '../../data/lessons';
import { TalkCard, nameFrom } from './TalkCard';
import { recapTaps, placeRecaps } from './lessonRecap';
import { placeOwnScenes } from './lessonOwnScenes';
import { FindScene } from './FindScene';
import { stepMode, VISUAL_LANGS } from './lessonUtils';
import './LessonPremium.css';
import { recordAnswer, setLearnerName } from '../game/gameState';
import { sfxCombo, sfxRight, sfxWrong } from '../game/sfx';
import { languageSide } from './praise';
import { wordsOf } from '../../data/langWords';
import { Ico } from '@/components/ui/Ico';
import { gz } from '@/components/ui/Geez';
import { hasEthiopic, toLatin } from '@/utils/ethiopic';

// ── Phase type ────────────────────────────────────────────────────────────────

type LessonPhase = 'intro' | 'teach' | 'preview' | 'quiz';

// ── Props ─────────────────────────────────────────────────────────────────────

interface LessonScreenProps {
  interfaceLanguage: InterfaceLanguage;
  lesson: Lesson;
  languageName: string;
  languageId: string;
  userName?: string;
  onComplete: (xpEarned: number, mistakes: number, extra?: { bestCombo: number; newWords: string[]; accuracy?: number }) => void;
  onExit: () => void;
  onBackToLanguageSelect: () => void;
}

// ── Component ─────────────────────────────────────────────────────────────────

export function LessonScreen({
  interfaceLanguage,
  lesson,
  languageName,
  languageId,
  userName = 'Friend',
  onComplete,
  onExit,
  onBackToLanguageSelect,
}: LessonScreenProps) {
  const isEnglish = interfaceLanguage === 'en';

  // The region's character (Blender, art/blender/region_characters.py) stands beside each question
  const guideRegion = getLanguageById(languageId)?.region === 'southern' ? 'south' : (getLanguageById(languageId)?.region ?? 'west');
  const guideBase = languageId === 'igbo' ? `/world/characters/guide_${guideRegion}` : `/world/characters/guide_${guideRegion}`;
  const guideSrc = `${guideBase}.webp`;
  // standing guide beside the question; it steps away while it talks in the feedback below
  // 12/17 user: "so they know I'm replying or I'm translating": one clear chip per step, its own colour
  const langName = getLanguageById(languageId)?.name ?? 'the language';
  const renderMode = () => {
    const m = currentExercise ? stepMode(currentExercise, languageId) : null;
    if (!m) return null;
    const ui = isEnglish ? 'English' : 'français';
    const t = {
      reply: ['💬', isEnglish ? `Reply in ${langName}` : `Réponds en ${langName}`],
      meaning: ['🔤', isEnglish ? 'Translate' : 'Traduis', `${langName} → ${ui}`],
      say: ['🔤', isEnglish ? 'Translate' : 'Traduis', `${ui} → ${langName}`],
      do: ['👆', isEnglish ? 'Do it in the scene' : 'Fais-le dans la scène'],
    }[m];
    return <div className={`ls-mode ls-mode--${m}`}><span aria-hidden>{t[0]}</span><b>{t[1]}</b>{t[2] && <small>{t[2]}</small>}</div>;
  };
  const modeClass = () => { const m = currentExercise ? stepMode(currentExercise, languageId) : null; return m ? ` ls-body--${m}` : ''; };
  const renderGuide = () => <img className={`ls-guide${showFeedback ? ' ls-guide--away' : ''}`} src={guideSrc} alt="" draggable={false} />;

  // ── Lesson phase ───────────────────────────────────────────────────────────
  const [lessonPhase, setLessonPhase] = useState<LessonPhase>('intro');

  // ── Vocab for teach/preview phases ────────────────────────────────────────
  const teachVocab = useMemo(() => extractTeachVocab(lesson.exercises), [lesson.exercises]);

  // ── Enriched exercise queue ───────────────────────────────────────────────
  const facts = culturalFacts[languageId] ?? [];

  // Stable seed derived from lesson id
  const lessonSeed = useMemo(() => {
    let h = 0;
    for (let i = 0; i < lesson.id.length; i++) {
      h = (Math.imul(31, h) + lesson.id.charCodeAt(i)) | 0;
    }
    return Math.abs(h);
  }, [lesson.id]);

  const enrichedQueue = useMemo(
    () => buildEnrichedQueue(lesson.exercises, languageId, facts, lesson.type, lessonSeed, userName, lesson.title, lesson.about),
    // eslint-disable-next-line react-hooks/exhaustive-deps
    [lesson.id, userName],
  );

  // ── Quiz state ────────────────────────────────────────────────────────────
  // Live inside the lesson (user 12/10, reworked 12/11: "mix live with regular lessons at random ... I taught how to
  // say yam, now I tell them walk to the yam, put it in the fire"): 1-2 bonus live steps built from words THIS lesson
  // teaches (liveWords.ts), each dropped at a random point after the word first shows up. No taught word with a task:
  // one village task (greet / go / name) somewhere in the second half. Story lessons (talk / scene / place / act)
  // keep their order, so there the live step waits at the end.
  const liveSteps = useMemo<{ ex: EnrichedExercise; after: number }[]>(() => {
    const words = taughtLiveWords(languageId, enrichedQueue);
    const mk = (live: EnrichedExercise['live'], n: number): EnrichedExercise =>
      ({ id: `live-${lesson.id}-${n}`, type: 'live-task', question: '', questionFr: '', correctAnswer: '', isEnriched: true, live });
    const dev = localStorage.getItem('afroslang_dev_live') ?? '';
    const pick = <T,>(a: T[]) => a[Math.floor(Math.random() * a.length)];
    const out: { ex: EnrichedExercise; after: number }[] = [];
    if (words.length) {
      const pool = [...words].sort(() => Math.random() - 0.5).slice(0, words.length > 2 && Math.random() < 0.5 ? 2 : 1);
      pool.forEach((w, n) => out.push({ ex: mk(pick(w.tasks), n), after: w.at }));
    } else if (languageId === 'igbo') {
      const stages = getStagesForLanguage('igbo');
      const all = stages.flatMap((st, si) => st.lessons.map(l => ({ id: l.id, si })));
      const at = all.findIndex(x => x.id === lesson.id || lesson.id.startsWith(x.id + '-'));
      if (at >= 0) out.push({ ex: mk(liveTaskFor(all[at].si, Math.floor(Math.random() * 6)), 0), after: Math.floor(enrichedQueue.length / 2) });
    }
    // stage 6 cooks a real dish with Nne / Màámi somewhere in the second half (story lessons: at the end)
    const cook = cookFor(lesson.id);
    if (cook) out.push({ ex: mk(cook, 5), after: Math.floor(enrichedQueue.length / 2) });
    if (dev.startsWith('cook:')) return [{ ex: mk({ kind: 'cook', dish: dev.slice(5) }, 9), after: -1 }];
    // dev: afroslang_dev_live = do (first kitchen task of the lesson, else "Were ji, tinye ya n'ọkụ") | greet | goto | name, put first
    if (dev.startsWith('do:')) {                       // do:<word> = that word's first task from the table
      const t = LIVE_WORDS[languageId]?.find(e => e.word === dev.slice(3))?.tasks[0];
      if (t) return [{ ex: mk(t, 9), after: -1 }];
    }
    if (dev === 'do') {
      const d = words.flatMap(w => w.tasks).find(t => t.kind === 'do')
        ?? { kind: 'do' as const, line: "Were ji, tinye ya n'ọkụ", en: 'Take the yam, put it in the fire', fr: "Prends l'igname, mets-la dans le feu", take: 'yam' as const, to: 'fire' as const };
      return [{ ex: mk(d, 9), after: -1 }];
    }
    const devKind = ['greet', 'goto', 'name'].indexOf(dev);
    if (devKind >= 0) return [{ ex: mk(liveTaskFor(0, devKind), 9), after: -1 }];
    return out;
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [lesson.id, languageId]);
  const liveXp = useRef(0);
  const [exerciseQueue, setExerciseQueue] = useState<EnrichedExercise[]>(() => {
    if (lesson.exercises.length === 0) return [];
    const q = enrichedQueue.map(ex => ({ ...ex }));
    const story = q.some(ex => (ex.talk && !ex.dressed) || ex.scene || ex.place || ex.act);
    // 12/17: bring back earlier tap steps until the lesson is 30 %+ tap-it-in-the-scene (lessonRecap.ts)
    const course = getStagesForLanguage(languageId as Parameters<typeof getStagesForLanguage>[0]).flatMap(st => st.lessons);
    if (VISUAL_LANGS.has(languageId)) placeOwnScenes(q, lesson.id, (packOf(languageId) ?? IGBO_PACK).cast);
    placeRecaps(q, recapTaps(languageId, lesson.id, course, q, liveSteps.length, lessonSeed), lessonSeed);
    // insert from the back so earlier positions stay right; each goes somewhere after its word (dev: after = -1 = first)
    [...liveSteps].sort((a, b) => b.after - a.after).forEach(({ ex, after }) => {
      const from = Math.min(q.length, after + 1);
      const pos = after < 0 ? 0 : story ? q.length : from + Math.floor(Math.random() * (q.length - from + 1));
      q.splice(pos, 0, ex);
    });
    // dev / tap-accuracy bot: localStorage afroslang_dev_step = a step id (from any lesson of this language) opens first
    const devStep = localStorage.getItem('afroslang_dev_step');
    if (devStep) {
      const hit = q.find(ex => ex.id === devStep) ?? course.flatMap(l => l.exercises).find(ex => ex.id === devStep);
      if (hit) q.unshift({ ...hit, id: `dev-${hit.id}` });
    }
    return q;
  });

  const [currentExercise, setCurrentExercise] = useState<EnrichedExercise | null>(
    exerciseQueue.length > 0 ? exerciseQueue[0] : null,
  );

  // Only count non-enriched exercises toward the score
  const totalQuestions = useMemo(
    () => enrichedQueue.filter(ex => !ex.isEnriched).length,
    [enrichedQueue],
  );

  const [correctAnswers,    setCorrectAnswers]    = useState(0);
  const [userAnswer,        setUserAnswer]        = useState('');
  const [showFeedback,      setShowFeedback]      = useState(false);
  const [isCorrect,         setIsCorrect]         = useState(false);
  // 12/17 user: words they build or type get ONE more try before the answer shows (a wrong tap shows it at once)
  const [tries,             setTries]             = useState(0);
  const [typeShake,         setTypeShake]         = useState(false);
  const [mistakes,          setMistakes]          = useState(0);
  // Game layer (notes/game-design.md): combo, combo XP, words collected this lesson
  const [combo,             setCombo]             = useState(0);
  const [bestCombo,         setBestCombo]         = useState(0);
  const [comboXp,           setComboXp]           = useState(0);
  const [comboPop,          setComboPop]          = useState(0);
  const newWordsRef = useRef<string[]>([]);

  /** After every scored answer: combo, sounds, word album. */
  const afterAnswer = (correct: boolean, ex: EnrichedExercise | null | undefined, answerText: string) => {
    if (!ex || ex.isEnriched) return;
    const next = correct ? combo + 1 : 0;
    setCombo(next);
    setBestCombo(b => Math.max(b, next));
    if (correct && next > 0 && next % 5 === 0) { setComboXp(x => x + 3); setComboPop(next); sfxCombo(); }
    else if (correct) sfxRight(next); else sfxWrong();
    const W = wordsOf(languageId);
    const side = W ? languageSide(ex, answerText, true, W) : null;
    const words = side && W ? (W.breakdown(side, true) ?? []).map(w => W.key(w.word)) : [];
    const added = recordAnswer(languageId, correct, words, next);
    newWordsRef.current.push(...added.filter(w => !newWordsRef.current.includes(w)));
  };
  useEffect(() => {
    if (!comboPop) return;
    const t = window.setTimeout(() => setComboPop(0), 1400);
    return () => window.clearTimeout(t);
  }, [comboPop]);

  // Stage number for intro eyebrow
  const stageNumber = useMemo(() => {
    const m = lesson.stageId.match(/stage-(\d+)/);
    return m ? parseInt(m[1], 10) : 1;
  }, [lesson.stageId]);

  // Reset answer when exercise changes
  useEffect(() => {
    setUserAnswer('');
    setShowFeedback(false);
    setTries(0);
  }, [currentExercise?.id]);

  // Shuffle options deterministically per exercise
  const shuffledOptions = useMemo(() => {
    if (!currentExercise) return [];
    const opts =
      !isEnglish && currentExercise.optionsFr
        ? currentExercise.optionsFr
        : currentExercise.options ?? [];
    const arr = [...opts];
    for (let i = arr.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [arr[i], arr[j]] = [arr[j], arr[i]];
    }
    return arr;
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [currentExercise?.id, isEnglish]);

  // ── Helpers ───────────────────────────────────────────────────────────────

  const getCorrectAnswer = () =>
    !isEnglish && currentExercise?.correctAnswerFr
      ? currentExercise.correctAnswerFr
      : currentExercise?.correctAnswer ?? '';

  const getLessonIcon = () =>
    lesson.type === 'vocabulary' || !lesson.type ? <Ico name="book" size="1.2em" />
      : ({ grammar: '📝', writing: '✍️', culture: '🎭' } as Record<string, string>)[lesson.type] ?? <Ico name="book" size="1.2em" />;

  const progress = totalQuestions > 0 ? (correctAnswers / totalQuestions) * 100 : 0;

  const isRedemption =
    (currentExercise?.wasWrong ?? false) && !(currentExercise?.hasRetried ?? false);

  // ── Scoring helper ────────────────────────────────────────────────────────
  // No hearts: a wrong answer is just counted, and the question comes back later.
  const recordMistake = () => setMistakes(prev => prev + 1);

  // ── Submit / Next ─────────────────────────────────────────────────────────

  const handleSubmit = (override?: unknown) => {
    const answer = typeof override === 'string' ? override : userAnswer;
    const correctAnswer = getCorrectAnswer();
    // Picked from a list → must be that exact option. Typed → forgiving match
    // (accents, case, punctuation) against the answer and its accepted variants.
    const picked = (currentExercise?.options?.length ?? 0) > 0;
    const prefix = currentExercise?.acceptPrefix ? normalizeAnswer(currentExercise.acceptPrefix) : '';
    // Amharic (12/17): the prefix is Ge'ez (ስሜ), the learner types Latin (sime Mark new)
    const latinPrefix = prefix && hasEthiopic(prefix) ? normalizeAnswer(toLatin(prefix)) : '';
    const correct = prefix                                   // "Aha m bụ" + the learner's own name
      ? (normalizeAnswer(answer).startsWith(prefix + ' ') && normalizeAnswer(answer).length > prefix.length + 1)
        || (!!latinPrefix && normalizeAnswer(answer).startsWith(latinPrefix + ' ') && normalizeAnswer(answer).length > latinPrefix.length + 1)
        // Zulu / Shona write the name joined on: Igama lami nguSipho, Zita rangu ndiRufaro (also with a space or a hyphen)
        || (/(ngu|ndi)$/.test(prefix) && normalizeAnswer(answer).replace(/-/g, '').startsWith(prefix) && normalizeAnswer(answer).replace(/-/g, '').length > prefix.length + 1)
      : picked
      ? answer === correctAnswer
      : checkAnswer(answer, correctAnswer, isEnglish || !currentExercise?.correctAnswerFr ? currentExercise?.acceptedAnswers : []);
    if (!correct && !picked && tries === 0 && typeof override !== 'string') {   // typed: one more try
      setTries(1); setTypeShake(true); window.setTimeout(() => setTypeShake(false), 600);
      return;
    }
    setIsCorrect(correct);
    setShowFeedback(true);
    afterAnswer(correct, currentExercise, getCorrectAnswer());
    if (correct && currentExercise?.acceptPrefix) setLearnerName(languageId, nameFrom(answer, currentExercise.acceptPrefix));

    if (correct) {
      if (!currentExercise?.isEnriched) setCorrectAnswers(prev => prev + 1);
    } else {
      if (!currentExercise?.wasWrong) recordMistake();
      const wrongExercise: EnrichedExercise = {
        ...currentExercise!,
        wasWrong: true,
        hasRetried: false,
      };
      setExerciseQueue(prev => {
        const q = [...prev];
        const pos = q.length > 2 ? Math.floor(Math.random() * (q.length - 2)) + 2 : q.length;
        q.splice(pos, 0, wrongExercise);
        return q;
      });
    }
  };

  const advanceQueue = () => {
    const newQueue = exerciseQueue.slice(1);
    setExerciseQueue(newQueue);
    if (newQueue.length > 0) {
      setCurrentExercise(newQueue[0]);
      setUserAnswer('');
      setShowFeedback(false);
      setTries(0);
    } else {
      const xpPerCorrect = Math.floor(lesson.xpReward / Math.max(totalQuestions, 1));
      const baseXp       = Math.max(correctAnswers * xpPerCorrect, 5);
      const perfectBonus = mistakes === 0 ? 5 : 0;
      const accuracy = Math.max(0, Math.min(1, (totalQuestions - mistakes) / Math.max(totalQuestions, 1)));   // right the first time
      onComplete(baseXp + perfectBonus + comboXp + liveXp.current, mistakes, { bestCombo, newWords: newWordsRef.current, accuracy });
    }
  };

  const handleNext = () => advanceQueue();

  // ── Word-order answer ─────────────────────────────────────────────────────
  const handleWordOrderAnswer = (assembled: string): boolean => {
    const correctAnswer = getCorrectAnswer();
    const flat = (t: string) => normalizeAnswer(t.replace(/\(.*?\)/g, ' '));
    const correct = currentExercise?.meaningTiles ? flat(assembled) === flat(correctAnswer) : checkAnswer(assembled, correctAnswer);
    if (!correct && tries === 0) { setTries(1); return false; }   // one more try
    setUserAnswer(assembled);
    setIsCorrect(correct);
    setShowFeedback(true);
    afterAnswer(correct, currentExercise, correctAnswer);
    if (correct) {
      if (!currentExercise?.isEnriched) setCorrectAnswers(prev => prev + 1);
    } else {
      if (!currentExercise?.wasWrong) recordMistake();
      const wrongExercise: EnrichedExercise = { ...currentExercise!, wasWrong: true, hasRetried: false };
      setExerciseQueue(prev => {
        const q = [...prev];
        const pos = q.length > 2 ? Math.floor(Math.random() * (q.length - 2)) + 2 : q.length;
        q.splice(pos, 0, wrongExercise);
        return q;
      });
    }
    return true;
  };

  // ══════════════════════════════════════════════════════════════════════════
  // PHASE RENDERING
  // ══════════════════════════════════════════════════════════════════════════

  // ── Phase 1: Intro card ───────────────────────────────────────────────────
  if (lessonPhase === 'intro') {
    return (
      <div className="ls-intro-overlay">
        <div className="ls-intro-card">
          <div className="ls-intro-eyebrow">
            {isEnglish
              ? `Stage ${stageNumber}${lesson.sectionIndex !== undefined ? ` · Section ${lesson.sectionIndex + 1}` : ''} · Lesson ${lesson.lessonNumber}`
              : `Étape ${stageNumber}${lesson.sectionIndex !== undefined ? ` · Section ${lesson.sectionIndex + 1}` : ''} · Leçon ${lesson.lessonNumber}`}
          </div>

          <h1 className="ls-intro-title">
            {isEnglish ? lesson.title : lesson.titleFr}
          </h1>

          <span className="ls-intro-icon">{getLessonIcon()}</span>

          <p className="ls-intro-desc">
            {isEnglish
              ? `Learn essential ${lesson.type} in ${languageName}`
              : `Apprenez ${lesson.type === 'vocabulary' ? 'le vocabulaire' : lesson.type === 'grammar' ? 'la grammaire' : lesson.type === 'writing' ? "l'écriture" : 'la culture'} en ${languageName}`}
          </p>
          <p className="ls-intro-count">
            {lesson.exercises.length} {isEnglish ? 'exercises' : 'exercices'}
          </p>

          {/* Step indicator — all 3 steps shown, step 1 active */}
          <div className="ls-intro-progress">
            <div className="ls-intro-prog-bar ls-intro-prog-bar--active" />
            <div className="ls-intro-prog-bar" />
            <div className="ls-intro-prog-bar" />
          </div>
          <p className="ls-intro-step-label">
            {isEnglish ? 'Step 1 of 3 — Overview' : 'Étape 1 sur 3 — Aperçu'}
          </p>

          <div className="ls-intro-actions">
            <button className="ls-intro-skip" onClick={() => setLessonPhase('quiz')}>
              {isEnglish ? 'Skip intro' : 'Passer l\'intro'}
            </button>
            <button
              className="ls-btn-check"
              style={{ flex: 1 }}
              onClick={() => setLessonPhase(teachVocab.length > 0 ? 'teach' : 'quiz')}
            >
              {isEnglish ? 'NEXT →' : 'SUIVANT →'}
            </button>
          </div>
        </div>
      </div>
    );
  }

  // ── Phase 2: Teach mode ───────────────────────────────────────────────────
  if (lessonPhase === 'teach') {
    return (
      <TeachMode
        vocab={teachVocab}
        interfaceLanguage={interfaceLanguage}
        languageName={languageName}
        onComplete={() => setLessonPhase('preview')}
        onSkip={() => setLessonPhase('quiz')}
      />
    );
  }

  // ── Phase 3: Preview flash ────────────────────────────────────────────────
  if (lessonPhase === 'preview') {
    return (
      <PreviewPhase
        vocab={teachVocab}
        interfaceLanguage={interfaceLanguage}
        languageName={languageName}
        onComplete={() => setLessonPhase('quiz')}
      />
    );
  }

  // ── No exercises guard ────────────────────────────────────────────────────
  if (!currentExercise) {
    return (
      <div className="ls-root" style={{ alignItems: 'center', justifyContent: 'center' }}>
        <div style={{ textAlign: 'center', padding: '2rem', maxWidth: 400 }}>
          <div style={{ fontSize: '3rem', marginBottom: '1rem' }}>📚</div>
          <h2 style={{ fontFamily: 'inherit', color: '#4a1233', marginBottom: '0.75rem' }}>
            {isEnglish ? 'No lessons available yet' : 'Aucune leçon disponible'}
          </h2>
          <button onClick={onExit} className="ls-btn-check">
            {isEnglish ? '← Go Back' : '← Retour'}
          </button>
        </div>
      </div>
    );
  }

  // ══════════════════════════════════════════════════════════════════════════
  // QUIZ PHASE
  // ══════════════════════════════════════════════════════════════════════════

  const renderHeader = () => (
    <>
      <div className="ls-header">
        <div className="ls-header-inner">
          <button onClick={onExit} className="ls-exit-btn" aria-label="Exit">
            <X style={{ width: 18, height: 18 }} strokeWidth={2.5} />
          </button>
          <div className="ls-progress-track">
            <div className="ls-progress-fill" style={{ transform: `scaleX(${(progress) / 100})` }} />
          </div>
          {combo >= 2 && <div className="ls-combo" key={combo} title={isEnglish ? 'Right in a row' : 'À la suite'}><Ico name="flame" /> {combo}</div>}
          <div className="ls-counter">{correctAnswers}/{totalQuestions}</div>
          <button onClick={onBackToLanguageSelect} className="ls-home-btn" aria-label="Home">
            <Home style={{ width: 18, height: 18 }} strokeWidth={2} />
          </button>
        </div>
      </div>
      {comboPop > 0 && (
        <div className="ls-combo-pop" role="status">
          <Ico name="flame" /> {comboPop} {isEnglish ? 'in a row!' : 'à la suite !'} <b>+3 XP</b>
        </div>
      )}
    </>
  );

  // ── Enriched non-quiz exercises bypass normal submit/next flow ─────────────

  // Live in the village or Nne's kitchen: a bonus step somewhere in the lesson
  if (currentExercise.type === 'live-task' && currentExercise.live) {
    return (
      <div className="ls-root">
        <div className="ls-header">
          <div className="ls-header-inner">
            <button onClick={onExit} className="ls-exit-btn"><X style={{ width: 18, height: 18 }} strokeWidth={2.5} /></button>
            <div className="ls-progress-track"><div className="ls-progress-fill" style={{ transform: `scaleX(${(progress) / 100})` }} /></div>
            <div className="ls-counter">{correctAnswers}/{totalQuestions}</div>
            <button onClick={onBackToLanguageSelect} className="ls-home-btn"><Home style={{ width: 18, height: 18 }} /></button>
          </div>
        </div>
        <div className="ls-body">
          {currentExercise.live.kind === 'cook'
            ? <LiveCook key={currentExercise.id} dishId={currentExercise.live.dish} lang={languageId} en={isEnglish} onDone={xp => { liveXp.current += xp; advanceQueue(); }} />
            : currentExercise.live.kind === 'do'
            ? <LiveDo key={currentExercise.id} task={currentExercise.live} en={isEnglish} onDone={xp => { liveXp.current += xp; advanceQueue(); }} />
            : <LiveStep key={currentExercise.id} task={currentExercise.live} en={isEnglish} onDone={xp => { liveXp.current += xp; advanceQueue(); }} />}
        </div>
      </div>
    );
  }

  // Cultural card — just show, then advance
  if (currentExercise.type === 'cultural-card') {
    return (
      <div className="ls-root">
        <div className="ls-header">
          <div className="ls-header-inner">
            <button onClick={onExit} className="ls-exit-btn"><X style={{ width: 18, height: 18 }} strokeWidth={2.5} /></button>
            <div className="ls-progress-track"><div className="ls-progress-fill" style={{ transform: `scaleX(${(progress) / 100})` }} /></div>
            <div className="ls-counter">{correctAnswers}/{totalQuestions}</div>
            <button onClick={onBackToLanguageSelect} className="ls-home-btn"><Home style={{ width: 18, height: 18 }} /></button>
          </div>
        </div>
        <div className="ls-body">
          <CulturalCardExercise
            exercise={currentExercise}
            interfaceLanguage={interfaceLanguage}
            onContinue={advanceQueue}
          />
        </div>
      </div>
    );
  }

  // Conversation — manages its own turn state, calls back when done
  if (currentExercise.type === 'conversation') {
    return (
      <div className="ls-root">
        {renderHeader()}
        <div className="ls-body">
          <ConversationExercise
            exercise={currentExercise}
            guideSrc={guideSrc}
            interfaceLanguage={interfaceLanguage}
            onComplete={(allCorrect) => {
              if (!allCorrect) recordMistake();
              advanceQueue();
            }}
          />
        </div>
      </div>
    );
  }

  // Flashcard (enriched) — manages its own flip/rate
  if (currentExercise.type === 'flashcard') {
    return (
      <div className="ls-root">
        <div className="ls-header">
          <div className="ls-header-inner">
            <button onClick={onExit} className="ls-exit-btn"><X style={{ width: 18, height: 18 }} strokeWidth={2.5} /></button>
            <div className="ls-progress-track"><div className="ls-progress-fill" style={{ transform: `scaleX(${(progress) / 100})` }} /></div>
            <div className="ls-counter">{correctAnswers}/{totalQuestions}</div>
            <button onClick={onBackToLanguageSelect} className="ls-home-btn"><Home style={{ width: 18, height: 18 }} /></button>
          </div>
        </div>
        <div className="ls-body">
          <FlashcardExercise
            exercise={currentExercise}
            interfaceLanguage={interfaceLanguage}
            callbacks={{
              onCorrect: advanceQueue,
              onWrong: () => {
                recordMistake();
                advanceQueue();
              },
            }}
          />
        </div>
      </div>
    );
  }

  // ── Story exercise ─────────────────────────────────────────────────────────
  if (currentExercise.type === 'story') {
    return (
      <div className="ls-root">
        {renderHeader()}
        <div className="ls-body">
          <StoryExercise
            exercise={currentExercise}
            interfaceLanguage={interfaceLanguage}
            userAnswer={userAnswer}
            showFeedback={showFeedback}
            isCorrect={isCorrect}
            onSelect={(opt) => {
              setUserAnswer(opt);
              const correct = opt === getCorrectAnswer();
              setIsCorrect(correct);
              setShowFeedback(true);
              afterAnswer(correct, currentExercise, getCorrectAnswer());
              if (correct) {
                if (!currentExercise.isEnriched) setCorrectAnswers(p => p + 1);
              } else {
                recordMistake();
              }
            }}
          />
          {showFeedback && (
            <GuideFeedback guideBase={guideBase} languageId={languageId} exercise={currentExercise} correct={isCorrect} answer={getCorrectAnswer()} english={isEnglish} picked={userAnswer} note={undefined} />
          )}
        </div>
        {showFeedback && (
          <div className="ls-bottom"><div className="ls-bottom-inner">
            <button onClick={handleNext} className="ls-btn-next">
              {exerciseQueue.length > 1 ? (isEnglish ? 'NEXT →' : 'SUIVANT →') : (isEnglish ? 'FINISH' : 'TERMINER')}
            </button>
          </div></div>
        )}
      </div>
    );
  }

  // ── Tone trainer ───────────────────────────────────────────────────────────
  if (currentExercise.type === 'tone-trainer') {
    return (
      <div className="ls-root">
        {renderHeader()}
        <div className="ls-body">
          <div className="ls-meta-row">
            <div className="ls-type-badge"><span>🎵</span><span>Tone Trainer</span></div>
          </div>
          <ToneTrainerExercise
            exercise={currentExercise}
            interfaceLanguage={interfaceLanguage}
            userAnswer={userAnswer}
            showFeedback={showFeedback}
            isCorrect={isCorrect}
            onSelect={(opt) => { if (showFeedback) return; setUserAnswer(opt); handleSubmit(opt); }}
          />
          {showFeedback && (
            <GuideFeedback guideBase={guideBase} languageId={languageId} exercise={currentExercise} correct={isCorrect} answer={getCorrectAnswer()} english={isEnglish} picked={userAnswer} note={undefined} />
          )}
        </div>
        <div className="ls-bottom"><div className="ls-bottom-inner">
          {showFeedback && (
            <button onClick={handleNext} className="ls-btn-next">{exerciseQueue.length > 1 ? (isEnglish ? 'NEXT →' : 'SUIVANT →') : (isEnglish ? 'FINISH' : 'TERMINER')}</button>
          )}
        </div></div>
      </div>
    );
  }

  // ── Audio match ────────────────────────────────────────────────────────────
  if (currentExercise.type === 'audio-match') {
    return (
      <div className="ls-root">
        {renderHeader()}
        <div className="ls-body">
          <div className="ls-meta-row">
            <div className="ls-type-badge"><span>🔊</span><span>{isEnglish ? 'Listen & Match' : 'Écouter et Associer'}</span></div>
            {isRedemption && !showFeedback && <div className="ls-redemption-badge"><RotateCcw style={{ width: 12, height: 12, display: 'inline', marginRight: 4 }} />{isEnglish ? 'SECOND TRY' : 'DEUXIÈME ESSAI'}</div>}
          </div>
          <AudioMatchExercise
            exercise={currentExercise}
            interfaceLanguage={interfaceLanguage}
            shuffledOptions={shuffledOptions}
            userAnswer={userAnswer}
            showFeedback={showFeedback}
            isCorrect={isCorrect}
            onSelect={(opt) => { if (showFeedback) return; setUserAnswer(opt); handleSubmit(opt); }}
          />
          {showFeedback && (
            <GuideFeedback guideBase={guideBase} languageId={languageId} exercise={currentExercise} correct={isCorrect} answer={getCorrectAnswer()} english={isEnglish} picked={userAnswer} note={!isCorrect && !isRedemption ? (isEnglish ? "You'll get another try later." : 'Vous aurez un autre essai plus tard.') : undefined} />
          )}
        </div>
        <div className="ls-bottom"><div className="ls-bottom-inner">
          {showFeedback && (
            <button onClick={handleNext} className="ls-btn-next">{exerciseQueue.length > 1 ? (isEnglish ? 'NEXT →' : 'SUIVANT →') : (isEnglish ? 'FINISH' : 'TERMINER')}</button>
          )}
        </div></div>
      </div>
    );
  }

  // ── Word order ─────────────────────────────────────────────────────────────
  if (currentExercise.type === 'word-order') {
    return (
      <div className="ls-root">
        {renderHeader()}
        <div className={`ls-body${modeClass()}`}>
          <div className="ls-meta-row">
            {renderMode()}
            {isRedemption && !showFeedback && <div className="ls-redemption-badge"><RotateCcw style={{ width: 12, height: 12, display: 'inline', marginRight: 4 }} />{isEnglish ? 'SECOND TRY' : 'DEUXIÈME ESSAI'}</div>}
          </div>
          <div className="ls-question-box ls-question-box--guide">
          {renderGuide()}
            <p className="ls-question-text">{gz(isEnglish ? currentExercise.question : currentExercise.questionFr)}</p>
          </div>
          <WordOrderExercise
            key={currentExercise.id + (currentExercise.wasWrong ? ':again' : '')}
            exercise={currentExercise}
            interfaceLanguage={interfaceLanguage}
            showFeedback={showFeedback}
            isCorrect={isCorrect}
            answer={getCorrectAnswer()}
            options={isEnglish ? currentExercise.options : (currentExercise.optionsFr ?? currentExercise.options)}
            onAnswer={handleWordOrderAnswer}
          />
          {showFeedback && (
            <GuideFeedback guideBase={guideBase} languageId={languageId} exercise={currentExercise} correct={isCorrect} answer={getCorrectAnswer()} english={isEnglish} picked={userAnswer} note={undefined} />
          )}
        </div>
        {showFeedback && (
          <div className="ls-bottom"><div className="ls-bottom-inner">
            <button onClick={handleNext} className="ls-btn-next">{exerciseQueue.length > 1 ? (isEnglish ? 'NEXT →' : 'SUIVANT →') : (isEnglish ? 'FINISH' : 'TERMINER')}</button>
          </div></div>
        )}
      </div>
    );
  }

  // ── Standard exercises (multiple-choice, type-answer, translate, fill-blank) ──

  return (
    <LangPackProvider value={packOf(languageId) ?? IGBO_PACK}>
    <div className="ls-root">
      {renderHeader()}

      <div className={`ls-body${modeClass()}`}>

        <div className="ls-meta-row">
          {renderMode() ?? (
          <div className="ls-type-badge">
            <span>{getLessonIcon()}</span>
            <span style={{ textTransform: 'capitalize' }}>{lesson.type}</span>
          </div>
          )}
          {isRedemption && !showFeedback && (
            <div className="ls-redemption-badge">
              <RotateCcw style={{ width: 12, height: 12, display: 'inline', marginRight: 4 }} />
              {isEnglish ? 'SECOND TRY' : 'DEUXIÈME ESSAI'}
            </div>
          )}
        </div>

        {currentExercise.find ? (
          <FindScene exercise={currentExercise} english={isEnglish} answered={showFeedback} correct={isCorrect}
            onPick={action => { setUserAnswer(action); handleSubmit(action); }} />
        ) : currentExercise.scene ? (
          <RoomScene exercise={currentExercise} english={isEnglish} answered={showFeedback} correct={isCorrect}
            onPick={action => { setUserAnswer(action); handleSubmit(action); }} />
        ) : currentExercise.place ? (
          <PlaceScene exercise={currentExercise} english={isEnglish} answered={showFeedback} correct={isCorrect}
            onPick={action => { setUserAnswer(action); handleSubmit(action); }} />
        ) : currentExercise.act ? (
          currentExercise.act.scene === 'school' ? (
            <ActScene exercise={currentExercise} english={isEnglish} answered={showFeedback} correct={isCorrect}
            onPick={action => { setUserAnswer(action); handleSubmit(action); }} />
          ) : (
            <ActStage exercise={currentExercise} english={isEnglish} answered={showFeedback} correct={isCorrect}
            onPick={action => { setUserAnswer(action); handleSubmit(action); }} />
          )
        ) : currentExercise.talk ? (
          <TalkCard exercise={currentExercise} english={isEnglish} answered={showFeedback} correct={isCorrect} answer={userAnswer} />
        ) : (
        <div className="ls-question-box ls-question-box--guide">
          {renderGuide()}
          <p className="ls-question-text">
            {gz(isEnglish ? currentExercise.question : currentExercise.questionFr)}
          </p>
        </div>
        )}

        {/* Multiple choice */}
        {currentExercise.type === 'multiple-choice' && currentExercise.options && !currentExercise.scene && !currentExercise.place && !currentExercise.act && (
          <div className="ls-options-grid">
            {shuffledOptions.map((option, i) => {
              const isSelected    = userAnswer === option;
              const isCorrectOpt  = option === getCorrectAnswer();
              const showCorr      = showFeedback && isCorrectOpt;
              const showInco      = showFeedback && isSelected && !isCorrect;
              return (
                <button
                  key={i}
                  onClick={() => { if (showFeedback) return; setUserAnswer(option); handleSubmit(option); }}   // 12/17 user: a tap answers, no Check
                  disabled={showFeedback}
                  className={`ls-option-btn${showCorr ? ' ls-option-btn--correct' : showInco ? ' ls-option-btn--wrong' : isSelected ? ' ls-option-btn--selected' : ''}`}
                >
                  <span>{gz(option)}</span>
                  {showCorr && <CheckCircle2 style={{ width: 18, height: 18, flexShrink: 0 }} />}
                  {showInco && <XCircle      style={{ width: 18, height: 18, flexShrink: 0 }} />}
                </button>
              );
            })}
          </div>
        )}

        {/* Text input */}
        {(currentExercise.type === 'type-answer' ||
          currentExercise.type === 'translate' ||
          currentExercise.type === 'fill-blank') && (
          <input
            type="text"
            value={userAnswer}
            onChange={e => setUserAnswer(e.target.value)}
            onKeyDown={e => { if (e.key === 'Enter' && userAnswer && !showFeedback) handleSubmit(); }}
            disabled={showFeedback}
            placeholder={isEnglish ? 'Type your answer…' : 'Tapez votre réponse…'}
            className={`ls-type-input${showFeedback ? (isCorrect ? ' ls-type-input--correct' : ' ls-type-input--wrong') : typeShake ? ' ls-type-input--shake' : ''}`}
            autoFocus
          />
        )}
        {tries > 0 && !showFeedback && currentExercise.type !== 'multiple-choice' && (
          <p className="ls-retry-note">{isEnglish ? 'Not quite. One more try!' : 'Presque. Encore un essai !'}</p>
        )}

        {/* Hint */}
        {currentExercise.hint && !showFeedback && (
          <div className="ls-hint">
            <div className="ls-hint-icon"><Lightbulb style={{ width: 14, height: 14, color: '#e53935' }} /></div>
            <p className="ls-hint-text">{isEnglish ? currentExercise.hint : currentExercise.hintFr}</p>
          </div>
        )}

        {/* Feedback */}
        {showFeedback && (
          <GuideFeedback guideBase={guideBase} languageId={languageId} exercise={currentExercise} correct={isCorrect} answer={getCorrectAnswer()} english={isEnglish} picked={userAnswer} noFigure={!!(currentExercise.scene || currentExercise.talk || currentExercise.place || currentExercise.act || currentExercise.find)} note={!isCorrect && !isRedemption ? (isEnglish ? "You'll get another try later." : 'Vous aurez un autre essai plus tard.') : undefined} />
        )}
      </div>

      {/* Bottom bar */}
      <div className="ls-bottom">
        <div className="ls-bottom-inner">
          {!showFeedback && (currentExercise.scene || currentExercise.place || currentExercise.act || currentExercise.find) ? (
            <p className="ls-scene-tip">{isEnglish ? '👆 Tap it in the picture' : '👆 Touchez-le dans l’image'}</p>
          ) : !showFeedback && currentExercise.type === 'multiple-choice' ? (
            <p className="ls-scene-tip">{isEnglish ? '👆 Tap your answer' : '👆 Touchez votre réponse'}</p>
          ) : !showFeedback ? (
            <button onClick={handleSubmit} disabled={!userAnswer} className="ls-btn-check">
              {isEnglish ? '✓ CHECK' : '✓ VÉRIFIER'}
            </button>
          ) : (
            <button onClick={handleNext} className="ls-btn-next">
              {exerciseQueue.length > 1
                ? (isEnglish ? 'NEXT →' : 'SUIVANT →')
                : (isEnglish ? 'FINISH' : 'TERMINER')}
            </button>
          )}
        </div>
      </div>

    </div>
    </LangPackProvider>
  );
}
