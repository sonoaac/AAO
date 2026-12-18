import { useState, useEffect } from 'react';
import { ensureExerciseCount } from './features/lessons/lessonPrep';
import { Routes, Route, Navigate, useNavigate, useParams, useLocation } from 'react-router-dom';
import { InterfaceLanguage, AfricanLanguage, UserProgress, Lesson } from './types';
import { LandingPage } from './components/landing/LandingPage';

import { LearningPath } from './features/lessons/LearningPath';
import { LessonScreen } from './features/lessons/LessonScreen';
import { LessonBackdrop } from './features/lessons/LessonBackdrop';
import { LessonComplete } from './features/lessons/LessonComplete';
import { LatestNews } from './components/layout/LatestNews';
import { ProfileScreen } from './components/profile/ProfileScreen';
import { PrivacyPage } from './components/legal/PrivacyPage';

import { getLanguageById } from './data/languages';
import { getStagesForLanguage, loadLanguage } from './data/lessons';
import { useLessons } from './data/lessons/useLessons';
import type { LessonRecap } from './features/lessons/LessonComplete';
import { recordLesson, lessonTitle } from './features/game/gameState';
import { hostOf } from './features/game/stageCast';
import { earnEgo, EGO } from './features/avatar/avatarState';
import { CharacterCreator } from './features/avatar/CharacterCreator';
import type { StageState } from './features/live/oneWorld';
import { WorldLocked } from './features/live/WorldLocked';
import { WorldGame } from './features/play/WorldCity';
import { enterArea, worldUnlocked } from './features/live/oneWorld';
import { poolFor } from './features/live/jobs';

// No accounts and no payments: everything a learner does is saved in this
// browser's localStorage (keys: afroslang_progress, afroslang_interface).

// ── Shared types ─────────────────────────────────────────────────────────────
const VALID_LANGS: AfricanLanguage[] = [
  'swahili','hausa','yoruba','igbo','zulu','amharic','arabic','shona',
  'somali','berber','moore','lingala','twi','chichewa','wolof'
];

// Primary country slug for each language — used to build the URL
const LANG_COUNTRY: Record<AfricanLanguage, string> = {
  igbo:     'nigeria',
  yoruba:   'nigeria',
  hausa:    'nigeria',
  amharic:  'ethiopia',
  somali:   'somalia',
  arabic:   'egypt',
  swahili:  'tanzania',
  zulu:     'south-africa',
  twi:      'ghana',
  wolof:    'senegal',
  moore:    'burkina-faso',
  lingala:  'dr-congo',
  shona:    'zimbabwe',
  chichewa: 'malawi',
  berber:   'morocco',
};

const langUrl = (lang: AfricanLanguage) => `/${LANG_COUNTRY[lang]}/${lang}`;

const APP_BG = 'linear-gradient(135deg, #000000 0%, #0a0005 50%, #000000 100%)';
// Learning + lessons use the pink AfroSlang look (12/07); other pages are still dark.
const LEARN_BG = 'linear-gradient(160deg, #fde4f1 0%, #fbd3ea 55%, #f8c4e2 100%)';

function createDefaultProgress(lang: AfricanLanguage): UserProgress {
  return {
    languageId: lang, xp: 0, level: 1, hearts: 5, heartsResetTime: null,
    streak: 0, lastPracticeDate: null, streakDays: [], lessonsCompleted: 0,
    wordsLearned: 0, mistakeCount: 0, completedLessons: [], currentStage: 1
  };
}

// ── LearnView — manages path / lesson / complete sub-screens ─────────────────
interface LearnViewProps {
  interfaceLanguage: InterfaceLanguage;
  userProgressMap: Record<string, UserProgress>;
  setUserProgressMap: React.Dispatch<React.SetStateAction<Record<string, UserProgress>>>;
  onBackToLanding: () => void;
  onNavigate: (screen: string) => void;
  onSetCurrentLanguage: (lang: AfricanLanguage) => void;
}

/** every stage of a language: done, the one with the next lesson, open, or still locked */
function stageStatesOf(lang: AfricanLanguage, map: Record<string, UserProgress>): StageState[] {
  const stages = getStagesForLanguage(lang);
  const done = new Set((map[lang] ?? createDefaultProgress(lang)).completedLessons || []);
  const flat = stages.flatMap(st => st.lessons);
  const nextIx = flat.findIndex((l, i) => !done.has(l.id) && done.size >= i);
  return stages.map(st => {
    if (st.lessons.length && st.lessons.every(l => done.has(l.id))) return 'done';
    if (nextIx >= 0 && st.lessons.some(l => l.id === flat[nextIx].id)) return 'next';
    const first = flat.indexOf(st.lessons[0]);
    return first >= 0 && done.size >= first ? 'open' : 'locked';
  });
}

/** while a language's lessons are on their way (only the first time it is opened) */
function LessonsLoading() {
  return (
    <div style={{ minHeight: '100dvh', display: 'grid', placeItems: 'center' }} role="status" aria-live="polite">
      <img src="/logo_loader_still.webp" alt="Loading" style={{ width: 'min(46vw, 220px)', height: 'auto', animation: 'pulse 1.2s ease-in-out infinite' }} />
    </div>
  );
}

function LearnView({
  interfaceLanguage, userProgressMap, setUserProgressMap,
  onBackToLanding, onNavigate, onSetCurrentLanguage,
}: LearnViewProps) {
  const { lang } = useParams<{ country: string; lang: string }>();
  const language = lang as AfricanLanguage;
  const ready = useLessons(language);       // 12/18: this language's lessons are fetched when it is opened

  const [subScreen, setSubScreen] = useState<'path' | 'lesson' | 'complete'>('path');
  const [activeLesson, setActiveLesson]   = useState<Lesson | null>(null);
  const [lastCompletedXP, setLastCompletedXP] = useState(0);
  const [recap, setRecap] = useState<LessonRecap | null>(null);

  // XP from the game layer (chests, quests, village encounters), outside lessons
  const addBonusXp = (xp: number) => {
    if (!xp) return;
    setUserProgressMap(prev => {
      const current = prev[language] || createDefaultProgress(language);
      const newXp = current.xp + xp;
      return { ...prev, [language]: { ...current, xp: newXp, level: Math.floor(newXp / 100) + 1 } };
    });
  };

  useEffect(() => {
    onSetCurrentLanguage(language);
    enterArea(language);                 // one Africa world (12/10): learning a language = being in its area
    // Ensure progress entry exists
    setUserProgressMap(prev =>
      prev[language] ? prev : { ...prev, [language]: createDefaultProgress(language) }
    );
    // the first-visit cooking intro was removed 12/10 (user): a language always opens on its lessons
    setSubScreen('path');
  }, [language]); // eslint-disable-line react-hooks/exhaustive-deps

  useEffect(() => {
    if (!ready) return;
    // dev / test bots: localStorage afroslang_dev_lesson = a lesson id opens that lesson straight away
    const devId = localStorage.getItem('afroslang_dev_lesson');
    const dev = devId ? getStagesForLanguage(language).flatMap(st => st.lessons).find(l => l.id === devId) : undefined;
    if (dev) handleStartLesson({ ...dev, exercises: ensureExerciseCount(dev.exercises || [], 20, dev.id) });
  }, [language, ready]); // eslint-disable-line react-hooks/exhaustive-deps

  const getCurrentProgress = (): UserProgress =>
    userProgressMap[language] ?? createDefaultProgress(language);

  const handleStartLesson = (lesson: Lesson) => {
    if (!lesson?.exercises?.length) return;
    setActiveLesson(lesson);
    setSubScreen('lesson');
  };

  const handleLessonComplete = (xpEarned: number, mistakes: number, extra?: { bestCombo: number; newWords: string[]; accuracy?: number }) => {
    if (!language || !activeLesson) return;
    setLastCompletedXP(xpEarned);

    // game layer: the villager who hosts this lesson gets a friendship heart; the village head's test gives a title
    const stages = getStagesForLanguage(language);
    const si = stages.findIndex(st => st.lessons.some(l => l.id === activeLesson.id));
    const sec = si >= 0 ? (stages[si].sections ?? []).findIndex(s => s.lessons.some(l => l.id === activeLesson.id)) : -1;
    const secLessons = sec >= 0 ? stages[si].sections![sec].lessons : si >= 0 ? stages[si].lessons : [];
    const slot = secLessons.findIndex(l => l.id === activeLesson.id);
    const host = si >= 0 ? hostOf(language, si, Math.max(0, sec), slot) : undefined;
    const res = recordLesson(language, activeLesson.id, mistakes, extra?.bestCombo ?? 0, host?.friend, host?.title ?? lessonTitle(language, activeLesson.id), extra?.accuracy);
    // ego (in-game money for the character, notes/avatar-creator.md): only from learning
    const firstTime = !(getCurrentProgress().completedLessons || []).includes(activeLesson.id);
    const ego = earnEgo((firstTime ? EGO.lesson : EGO.replay) + (mistakes === 0 ? EGO.perfect : 0) + (res.title ? EGO.title : 0), 'lesson');
    setRecap({
      mistakes, bestCombo: extra?.bestCombo ?? 0, newWords: extra?.newWords ?? [],
      questions: activeLesson.exercises.filter(e => !e.about).length, host, hearts: res.hearts, title: res.title, ego,
    });

    setUserProgressMap(prev => {
      const current  = prev[language] || createDefaultProgress(language);
      const newXp    = current.xp + xpEarned;
      const newLevel = Math.floor(newXp / 100) + 1;

      // Daily streak
      const today      = new Date();
      const todayStr   = today.toDateString();
      const todayDay   = today.getDate();
      const lastDate   = current.lastPracticeDate;
      let newStreak    = current.streak;
      let streakDays   = current.streakDays || [];

      if (lastDate !== todayStr) {
        const yesterday = new Date(today);
        yesterday.setDate(yesterday.getDate() - 1);
        if (lastDate === yesterday.toDateString()) {
          newStreak += 1;
        } else {
          newStreak = 1;
          if (lastDate) {
            const lastDateObj = new Date(lastDate);
            if (lastDateObj.getMonth() !== today.getMonth() || lastDateObj.getFullYear() !== today.getFullYear()) {
              streakDays = [];
            }
          }
        }
        if (!streakDays.includes(todayDay)) {
          streakDays = [...streakDays, todayDay].sort((a, b) => a - b);
        }
      }

      const completedLessons = (current.completedLessons || []).includes(activeLesson.id)
        ? current.completedLessons
        : [...(current.completedLessons || []), activeLesson.id];

      return {
        ...prev,
        [language]: {
          ...current, xp: newXp, level: newLevel, streak: newStreak,
          lastPracticeDate: todayStr, streakDays,
          lessonsCompleted: current.lessonsCompleted + 1,
          wordsLearned: current.wordsLearned + 3,
          mistakeCount: current.mistakeCount + mistakes,
          completedLessons
        }
      };
    });

    setSubScreen('complete');
  };

  const afterLesson = () => setSubScreen('path');

  if (!ready) return <LessonsLoading />;

  if (subScreen === 'lesson' && activeLesson) {
    return (
      <>
      <LessonBackdrop languageId={language} stageId={activeLesson.stageId} />
      <LessonScreen
        interfaceLanguage={interfaceLanguage}
        lesson={activeLesson}
        languageId={language}
        languageName={getLanguageById(language)?.name || ''}
        onComplete={handleLessonComplete}
        onExit={afterLesson}
        onBackToLanguageSelect={onBackToLanding}
      />
      </>
    );
  }

  if (subScreen === 'complete') {
    return (
      <LessonComplete
        interfaceLanguage={interfaceLanguage}
        xpEarned={lastCompletedXP}
        languageId={language}
        recap={recap}
        onContinue={afterLesson}
        onBackToLanguageSelect={onBackToLanding}
      />
    );
  }

  return (
    <LearningPath
      interfaceLanguage={interfaceLanguage}
      stages={getStagesForLanguage(language)}
      progress={getCurrentProgress()}
      onStartLesson={handleStartLesson}
      onBackToLanguageSelect={onBackToLanding}
      onNavigate={onNavigate}
      currentLanguageId={language}
      onBonusXp={addBonusXp}
    />
  );
}

// ── App ───────────────────────────────────────────────────────────────────────
function loadSavedProgress(): Record<string, UserProgress> {
  try {
    const saved = JSON.parse(localStorage.getItem('afroslang_progress') || '{}');
    Object.values(saved).forEach((p: any) => { if (!p.completedLessons) p.completedLessons = []; });
    return saved;
  } catch {
    return {};
  }
}

function App() {
  const navigate = useNavigate();
  const location = useLocation();
  // /character?then=<learn url>: made from the live intro prompt -> back to Nne's kitchen once saved (own paths only)
  const thenRaw = new URLSearchParams(location.search).get('then');
  const charThen = thenRaw && thenRaw.startsWith('/') && !thenRaw.startsWith('//') ? thenRaw : null;

  const [interfaceLanguage, setInterfaceLanguage] = useState<InterfaceLanguage>(
    () => (localStorage.getItem('afroslang_interface') as InterfaceLanguage) || 'en'
  );
  const [userProgressMap, setUserProgressMap] = useState<Record<string, UserProgress>>(loadSavedProgress);
  const [currentLanguage, setCurrentLanguage] = useState<AfricanLanguage | null>(() => {
    const langs = Object.keys(loadSavedProgress()) as AfricanLanguage[];
    return langs.find(l => VALID_LANGS.includes(l)) ?? null;
  });

  // ── Persist to localStorage ───────────────────────────────────────────────
  useEffect(() => {
    if (Object.keys(userProgressMap).length > 0)
      localStorage.setItem('afroslang_progress', JSON.stringify(userProgressMap));
  }, [userProgressMap]);

  useEffect(() => {
    localStorage.setItem('afroslang_interface', interfaceLanguage);
  }, [interfaceLanguage]);

  // ── Placement score: pre-unlock lessons based on test result ──────────────
  const handleSetPlacementScore = (languageId: string, scoreFrac: number) => {
    if (scoreFrac < 0.70) return; // below 70% → start from the beginning
    loadLanguage(languageId as AfricanLanguage).then(() => placeAfterLoad(languageId, scoreFrac));
  };
  const placeAfterLoad = (languageId: string, scoreFrac: number) => {
    const lang   = languageId as AfricanLanguage;
    const stages = getStagesForLanguage(lang);
    // Determine how many whole stages to skip (1 stage per 10% above 70%, max 4)
    const stagesToSkip = scoreFrac >= 1.0 ? 4 : scoreFrac >= 0.90 ? 3 : scoreFrac >= 0.80 ? 2 : 1;
    const preCompleted = stages
      .slice(0, stagesToSkip)
      .flatMap(s => s.lessons ?? [])
      .map(l => l.id);
    if (!preCompleted.length) return;
    setUserProgressMap(prev => ({
      ...prev,
      [lang]: {
        ...(prev[lang] ?? createDefaultProgress(lang)),
        completedLessons: preCompleted,
      },
    }));
  };

  // ── Helpers ───────────────────────────────────────────────────────────────
  const handleLanguageSelect = (languageId: string) => {
    const lang = languageId as AfricanLanguage;
    setCurrentLanguage(lang);
    setUserProgressMap(prev => (prev[lang] ? prev : { ...prev, [lang]: createDefaultProgress(lang) }));
    navigate(langUrl(lang));
  };

  const goToLanding = () => navigate('/');
  /** the language the World is about (your area): jobs test it and pay XP to it */
  const worldLang = (localStorage.getItem('afroslang_area') ?? currentLanguage) as string | null;
  useLessons(worldLang);                    // the AAO jobs ask questions from that language's lessons
  const worldXp = (xp: number) => {
    if (!xp || !worldLang) return;
    const l = worldLang as AfricanLanguage;
    setUserProgressMap(prev => { const c = prev[l] || createDefaultProgress(l); const x = c.xp + xp; return { ...prev, [l]: { ...c, xp: x, level: Math.floor(x / 100) + 1 } }; });
  };
  const backToLearning = () => (currentLanguage ? navigate(langUrl(currentLanguage)) : goToLanding());

  const appShell = (children: React.ReactNode, bg: string = APP_BG) => (
    <div style={{ minHeight: '100dvh', background: bg }}>{children}</div>
  );

  return (
    <Routes>
      {/* Landing */}
      <Route path="/" element={
        <LandingPage
          hasStarted={!!currentLanguage}
          onContinue={backToLearning}
          onSelectLanguage={handleLanguageSelect}
          onSetPlacementScore={handleSetPlacementScore}
          userProgressMap={userProgressMap}
        />
      } />

      {/* Learning path + lesson + complete — /:country/:lang */}
      <Route path="/:country/:lang" element={
        appShell(
          <LearnView
            interfaceLanguage={interfaceLanguage}
            userProgressMap={userProgressMap}
            setUserProgressMap={setUserProgressMap}
            onBackToLanding={goToLanding}
            onNavigate={(screen) => {
              if (screen === 'latest-news') navigate('/news');
              else if (screen === 'feedback') navigate('/profile');
              else if (screen === 'profile' || screen === 'settings') navigate('/profile');
              else if (screen === 'world') navigate('/world');
            }}
            onSetCurrentLanguage={setCurrentLanguage}
          />,
          LEARN_BG,
        )
      } />

      {/* Legacy /learn/:lang → /:country/:lang */}
      {VALID_LANGS.map(lang => (
        <Route key={`learn-${lang}`} path={`/learn/${lang}`} element={<Navigate to={langUrl(lang)} replace />} />
      ))}

      {/* Legacy /:lang → /:country/:lang */}
      {VALID_LANGS.map(lang => (
        <Route key={lang} path={`/${lang}`} element={<Navigate to={langUrl(lang)} replace />} />
      ))}

      {/* Character creator / wardrobe (notes/avatar-creator.md) */}
      <Route path="/character" element={appShell(
        <CharacterCreator en={interfaceLanguage === 'en'} onDone={() => navigate(-1)}
          onSaved={charThen ? () => window.setTimeout(() => navigate(charThen, { replace: true }), 900) : undefined} />,
        LEARN_BG,
      )} />

      {/* Profile */}
      <Route path="/profile" element={appShell(
        <ProfileScreen
          userProgressMap={userProgressMap}
          currentLanguage={currentLanguage}
          interfaceLanguage={interfaceLanguage}
          onBack={backToLearning}
          onContinueLearning={handleLanguageSelect}
          onChangeInterfaceLanguage={setInterfaceLanguage}
          onGoToLegal={() => navigate('/privacy')}
        />
      , LEARN_BG)} />

      {/* Privacy Policy & Terms */}
      <Route path="/privacy" element={appShell(
        <PrivacyPage onBack={() => navigate(-1)} />
      )} />

      {/* Latest news */}
      <Route path="/news" element={appShell(
        <LatestNews interfaceLanguage={interfaceLanguage} onBack={backToLearning} />
      )} />

      {/* The old analytics page was merged into the profile (12/08): old links land there */}
      <Route path="/feedback" element={<Navigate to="/profile" replace />} />

      {/* The gaming world AAO (12/10): a separate tab, not learning; opens after any one lesson is done (12/11) */}
      <Route path="/world" element={appShell(
        worldUnlocked(userProgressMap)
          ? <WorldGame en={interfaceLanguage === 'en'} lang={worldLang}
            jobStages={worldLang ? stageStatesOf(worldLang as AfricanLanguage, userProgressMap) : []} onBonusXp={worldXp}
            questionsFor={st => (worldLang ? poolFor(getStagesForLanguage(worldLang as AfricanLanguage)[st], interfaceLanguage === 'en') : [])}
            myLangs={Object.entries(userProgressMap).filter(([, p]) => p && ((p.xp ?? 0) > 0 || (p.completedLessons?.length ?? 0) > 0)).map(([l]) => l)} onExit={backToLearning} />
          : <WorldLocked en={interfaceLanguage === 'en'} onExit={backToLearning} />,
        LEARN_BG,
      )} />

      {/* Fallback (also catches old /shop, /leaderboard, /subscription, /payment-success links) */}
      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  );
}

export default App;
