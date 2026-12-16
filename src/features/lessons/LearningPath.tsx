import { useState, useEffect, useCallback, useRef } from 'react';
import { DonateButton, DonateStrip } from '../../components/support/DonateDrink';
import { ensureExerciseCount } from './lessonPrep';
import { InterfaceLanguage, Stage, Lesson, UserProgress } from '../../types';
import { Settings } from 'lucide-react';
import { getLanguageById } from '../../data/languages';
import { FlagIcon } from '../language-select/FlagIcon';
import { WorldScene } from '../world/WorldScene';
import { getWorld } from '../world/worlds';
import './HomeFeed.css';
import { VillageStreet } from '../game/VillageStreet';
import { QuestsSheet, AlbumSheet } from '../game/GameSheets';
import { castFor } from '../game/stageCast';
import { Ico } from '@/components/ui/Ico';

interface LearningPathProps {
  interfaceLanguage: InterfaceLanguage;
  stages: Stage[];
  progress: UserProgress;
  onStartLesson: (lesson: Lesson) => void;
  onBackToLanguageSelect: () => void;
  onNavigate?: (screen: 'feedback' | 'profile' | 'settings' | 'quests' | 'latest-news' | 'world') => void;
  currentLanguageId?: string;
  onBonusXp?: (xp: number) => void;       // game layer: chests, quests, village encounters
}

// Zigzag offsets for 7 nodes per stage: center, right, left, right, left, center, left
const NODE_OFFSETS = ['none', 'right', 'left', 'right', 'left', 'none', 'left'] as const;

// Which slot indices get a special node type within a stage
const CHEST_SLOT = 4;   // 5th lesson → chest reward
const TROPHY_SLOT = 6;  // 7th lesson → trophy milestone

export function LearningPath({
  interfaceLanguage,
  stages,
  progress,
  onStartLesson,
  onBackToLanguageSelect,
  onNavigate,
  currentLanguageId,
  onBonusXp,
}: LearningPathProps) {
  const isEnglish = interfaceLanguage === 'en';
  const [logoError, setLogoError] = useState(false);
  const [activeSidebarItem, setActiveSidebarItem] = useState<
    'learn' | 'feedback' | 'quests' | 'profile' | 'settings' | 'latest-news' | 'world'
  >('learn');
  const [guidebookStage, setGuidebookStage] = useState<number | null>(null);
  const mainRef = useRef<HTMLElement>(null);

  // Illustrated neighbourhood (where a language has one) or the classic path.
  const world = getWorld(currentLanguageId);
  const [view, setView] = useState<'world' | 'path'>(
    () => (localStorage.getItem('afroslang_view') === 'path' ? 'path' : 'world'),
  );
  const chooseView = (v: 'world' | 'path') => { setView(v); localStorage.setItem('afroslang_view', v); };
  const showWorld = !!world && view === 'world';

  // Scroll to top on mount
  useEffect(() => {
    mainRef.current?.scrollTo({ top: 0, behavior: 'instant' });
    window.scrollTo({ top: 0, behavior: 'instant' });
  }, []);

  const currentLanguage = currentLanguageId ? getLanguageById(currentLanguageId) : null;
  const langName = currentLanguage?.name ?? currentLanguageId ?? '';

  // Split "Arabic (North African)" → base "Arabic", qualifier "(North African)"
  const langNameMatch = langName.match(/^([^(]+?)(\s*\(.*\))?$/);
  const langNameBase = langNameMatch?.[1]?.trim() ?? langName;
  const langNameQualifier = langNameMatch?.[2]?.trim() ?? '';

  // Set document title: "LearnIgbo | 54ling"
  useEffect(() => {
    if (langName) {
      document.title = `Learn${langName} | 54ling`;
    }
    return () => { document.title = '54ling'; };
  }, [langName]);

  const isLessonCompleted = (lessonId: string): boolean =>
    (progress.completedLessons || []).includes(lessonId);

  const flattenedLessons = stages.flatMap(s => s.lessons || []);
  const lessonIndexById = new Map(flattenedLessons.map((l, i) => [l.id, i] as const));

  const isLessonUnlocked = (lesson: Lesson): boolean => {
    const idx = lessonIndexById.get(lesson.id);
    if (idx === undefined) return false;
    if (idx === 0) return true;
    return (progress.completedLessons || []).length >= idx;
  };

  const startLessonWithTwentyQuestions = useCallback((lesson: Lesson) => {
    const patchedLesson: Lesson = {
      ...lesson,
      exercises: ensureExerciseCount(lesson.exercises || [], 20, lesson.id)
    };
    onStartLesson(patchedLesson);
  }, [onStartLesson]);

  const [sheet, setSheet] = useState<'quests' | 'album' | null>(null);
  const handleSidebarClick = (item: typeof activeSidebarItem) => {
    if (item === 'quests') { setSheet('quests'); return; }          // daily quests sheet (game layer)
    setActiveSidebarItem(item);
    if (item !== 'learn' && onNavigate) onNavigate(item as any);
  };


  // Find the first active (unlocked, incomplete) lesson globally for the floating mascot
  const getFirstActiveLessonId = (): string | null => {
    for (const stage of stages) {
      for (const lesson of (stage.lessons || [])) {
        if (isLessonUnlocked(lesson) && !isLessonCompleted(lesson.id)) return lesson.id;
      }
    }
    return null;
  };
  const firstActiveLessonId = getFirstActiveLessonId();


  const getStageForIndex = (stageIndex: number): Stage => {
    const real = stages[stageIndex];
    if (real) return real;
    return {
      id: `${currentLanguageId || 'lang'}-stage-${stageIndex + 1}`,
      stageNumber: stageIndex + 1,
      title: isEnglish ? 'Coming soon' : 'Bientôt',
      titleFr: 'Bientôt',
      color: 'from-[#F4A300] to-[#FF9500]',
      lessons: []
    } as Stage;
  };

  const STAGE_COLORS = ['#f4a300','#b00020','#2dc653','#5bc8ff','#9b59b6','#e67e22','#35b729'];

  // a stage is split into sections (Village Square: greetings & introductions, greetings through the day, ...);
  // each section is a village street (when it has a cast) or the plain path of nodes
  const sectionsOf = (stage: Stage) => stage.sections?.length
    ? stage.sections
    : [{ id: `${stage.id}-section-1`, sectionNumber: 1, title: stage.title, titleFr: stage.titleFr, lessons: stage.lessons || [] }];

  const plainPath = (lessons: Lesson[], accent: string, isRealStage: boolean) => (
      <div className="lp-path">
        {Array.from({ length: 7 }).map((_, slotIndex) => {
          const lesson = lessons[slotIndex];
          const isReal = !!lesson && isRealStage;
          const completed = isReal && isLessonCompleted(lesson.id);
          const unlocked = isReal && isLessonUnlocked(lesson);
          const isFirstActive = isReal && lesson.id === firstActiveLessonId;

          const isSpecialChest = slotIndex === CHEST_SLOT;
          const isSpecialTrophy = slotIndex === TROPHY_SLOT;

          let nodeState: 'active' | 'done' | 'locked' | 'soon' = 'soon';
          if (!isReal) nodeState = 'soon';
          else if (completed) nodeState = 'done';
          else if (unlocked) nodeState = 'active';
          else nodeState = 'locked';

          let nodeIcon = '⭐';
          if (isSpecialChest) nodeIcon = nodeState === 'done' ? '🎁' : '🎁';
          else if (isSpecialTrophy) nodeIcon = nodeState === 'done' ? '🏆' : '🏆';
          else if (nodeState === 'done') nodeIcon = '✅';
          else if (nodeState === 'locked') nodeIcon = '🔒';
          else if (nodeState === 'soon') nodeIcon = '⏳';

          const offset = NODE_OFFSETS[slotIndex] ?? 'none';
          const title = isReal
            ? (isEnglish ? lesson.title : (lesson.titleFr || lesson.title))
            : (isEnglish ? `Lesson ${slotIndex + 1}` : `Leçon ${slotIndex + 1}`);

          return (
            <div key={slotIndex} className="lp-node-row">
              {/* Connector from previous node */}
              {slotIndex > 0 && (
                <div className={`lp-connector lp-connector--${offset === 'none' ? 'straight' : offset}`} />
              )}

              <div className={`lp-node-wrap lp-node-offset--${offset}`}>
                {/* START badge on first active node */}
                {isFirstActive && (
                  <div className="lp-start-badge">
                    {isEnglish ? 'START' : 'DÉBUT'}
                  </div>
                )}

                <button
                  className={`lp-node lp-node--${nodeState}${isSpecialChest || isSpecialTrophy ? ' lp-node--special' : ''}`}
                  style={{ '--node-accent': accent } as React.CSSProperties}
                  disabled={nodeState === 'locked' || nodeState === 'soon'}
                  onClick={() => {
                    if (isReal && unlocked) {
                      startLessonWithTwentyQuestions(lesson);
                    }
                  }}
                  title={title}
                  aria-label={`${title} — ${nodeState}`}
                >
                  <span className="lp-node-icon">{nodeIcon}</span>
                </button>

                {/* Tooltip label below node */}
                <div className="lp-node-label">{title}</div>
              </div>
            </div>
          );
        })}
      </div>
  );

  // which section each stage shows (tabs); default = the section you are up to
  const [secPick, setSecPick] = useState<Record<number, number>>({});
  const sectionView = (stageIndex: number, start: (l: Lesson) => void) => {
    const stage = getStageForIndex(stageIndex);
    const accent = STAGE_COLORS[stageIndex] ?? '#2dc653';
    const isRealStage = stageIndex < stages.length;
    const secs = sectionsOf(stage);
    const head = secs.length > 1;
    const openOf = (k: number) => secs[k].lessons.length > 0 && isLessonUnlocked(secs[k].lessons[0]);
    const current = secs.findIndex(sec => sec.lessons.some(l => isLessonUnlocked(l) && !isLessonCompleted(l.id)));
    const lastOpen = secs.reduce((acc, _sec, k) => (openOf(k) ? k : acc), 0);
    const secIndex = Math.min(secPick[stageIndex] ?? (current >= 0 ? current : lastOpen), secs.length - 1);
    const sec = secs[secIndex];
    const cast = castFor(currentLanguageId, stageIndex, secIndex);
    return (
      <div className="lp-section">
        {head && (
          <div className="lp-sec-tabs" role="tablist" style={{ '--accent': accent } as React.CSSProperties}>
            {secs.map((t, k) => {
              const done = t.lessons.filter(l => isLessonCompleted(l.id)).length;
              const state = !t.lessons.length ? 'soon' : done === t.lessons.length ? 'done' : openOf(k) ? 'open' : 'locked';
              return (
                <button key={t.id} role="tab" aria-selected={k === secIndex} disabled={state === 'soon'}
                  className={`lp-sec-tab lp-sec-tab--${state}${k === secIndex ? ' lp-sec-tab--on' : ''}`}
                  onClick={() => setSecPick(p => ({ ...p, [stageIndex]: k }))}>
                  <small>{isEnglish ? `Section ${k + 1}` : `Section ${k + 1}`}</small>
                  <b>{isEnglish ? t.title : (t.titleFr || t.title)}</b>
                  <span>{state === 'soon' ? (isEnglish ? 'Coming soon' : 'Bientôt') : state === 'locked' ? <Ico name="lock" /> : state === 'done' ? `✓ ${done}/${t.lessons.length}` : `${done}/${t.lessons.length}`}</span>
                </button>
              );
            })}
          </div>
        )}
        {cast && currentLanguageId && sec.lessons.length ? (
          <VillageStreet key={sec.id} languageId={currentLanguageId} cast={cast} lessons={sec.lessons} isEnglish={isEnglish}
            isLessonCompleted={isLessonCompleted} isLessonUnlocked={isLessonUnlocked} onStart={start} onBonusXp={onBonusXp}
            onOpenAlbum={() => setSheet('album')} onOpenQuests={() => setSheet('quests')} stageIndex={(stageIndex + secIndex * 3) % 7} />
        ) : plainPath(sec.lessons, accent, isRealStage)}
      </div>
    );
  };

  const NAV_ITEMS = [
    { key: 'learn',       icon: <Ico name="hut" size="26px" />,        label: isEnglish ? 'Learn'        : 'Apprendre'   },
    { key: 'quests',      icon: <Ico name="star" size="26px" />,        label: isEnglish ? 'Quests'       : 'Quêtes'       },
    { key: 'world',       icon: <Ico name="africa" size="26px" />, label: 'AAO', title: isEnglish ? 'Africa as One' : "L'Afrique unie" },
    { key: 'profile',     icon: <Ico name="person" size="26px" />,        label: isEnglish ? 'Profile'  : 'Profil'       },
  ];

  if (!stages || stages.length === 0) {
    return (
      <div style={{ minHeight:'100svh', display:'flex', alignItems:'center', justifyContent:'center', background:'#111' }}>
        <div style={{ textAlign:'center' }}>
          <div style={{ fontSize:'4rem' }}>📚</div>
          <p style={{ color:'#2dc653', fontFamily: 'inherit', fontSize:'1.2rem', marginTop:16 }}>
            {isEnglish ? 'Lessons Coming Soon!' : 'Leçons à venir!'}
          </p>
        </div>
      </div>
    );
  }

  return (
    <div className="lp-shell">

      {/* ═══════════════════════════════════
          LEFT SIDEBAR
      ═══════════════════════════════════ */}
      <nav className="lp-sidebar">
        {/* Logo + brand */}
        <div className="lp-logo-wrap">
          <div className="lp-mascot-anim" title="54ling">
            {logoError ? (
              <span style={{ fontSize: 32 }}>🐦</span>
            ) : (
              <img
                src="/Afroslang.png"
                alt="54ling"
                onError={() => setLogoError(true)}
              />
            )}
          </div>
          <div className="lp-logo-text">
            <span className="lp-logo-title">54ling</span>
            <span className="lp-logo-sub">
              Learn{langNameBase}
              {langNameQualifier && (
                <span className="lp-logo-sub-qualifier">{langNameQualifier}</span>
              )}
            </span>
          </div>
        </div>

        {/* Nav items */}
        {NAV_ITEMS.map(item => (
          <button
            key={item.key}
            className={`lp-nav-item${activeSidebarItem === item.key ? ' lp-nav-item--active' : ''}`}
            title={'title' in item ? item.title : item.label} aria-label={'title' in item ? `AAO, ${item.title}` : item.label}
            onClick={() => handleSidebarClick(item.key as any)}
          >
            <span className="lp-nav-icon">{item.icon}</span>
            <span className="lp-nav-label">{item.label}</span>
          </button>
        ))}

        <button
          className={`lp-nav-item lp-nav-item--bottom${activeSidebarItem === 'settings' ? ' lp-nav-item--active' : ''}`}
          onClick={() => handleSidebarClick('settings')}
        >
          <span className="lp-nav-icon"><Settings className="w-5 h-5" /></span>
          <span className="lp-nav-label">{isEnglish ? 'More' : 'Plus'}</span>
        </button>
      </nav>

      {/* ═══════════════════════════════════
          CENTER COLUMN
      ═══════════════════════════════════ */}
      <div className="lp-center">

        {/* Top bar */}
        <header className="lp-topbar">
          {/* Brand (mobile) */}
          <div className="lp-topbar-brand" onClick={onBackToLanguageSelect}>
            {logoError ? (
              <span style={{ fontSize:'1.2rem' }}>🐦</span>
            ) : (
              <img className="lp-topbar-logo" src="/logo_glass.webp" alt="" onError={() => setLogoError(true)} />
            )}
            <div className="lp-topbar-lang">
              {currentLanguage?.flags?.[0] && <FlagIcon country={currentLanguage.flags[0]} size="sm" />}
              <span className="lp-topbar-langname">{langName}</span>
            </div>
          </div>

          {world && (
            <div className="lp-view-toggle" role="tablist">
              <button role="tab" aria-selected={view === 'world'} className={view === 'world' ? 'is-on' : ''} onClick={() => chooseView('world')}>
                🏘️ {isEnglish ? 'World' : 'Monde'}
              </button>
              <button role="tab" aria-selected={view === 'path'} className={view === 'path' ? 'is-on' : ''} onClick={() => chooseView('path')}>
                ☰ {isEnglish ? 'Path' : 'Parcours'}
              </button>
            </div>
          )}


          {/* Stats */}
          <div className="lp-topbar-stats">
            <DonateButton fr={!isEnglish} />
            <div className="lp-stat lp-stat--fire">
              <span className="lp-flame"><Ico name="flame" size="1.5em" /></span>
              <span>{progress.streak ?? 0}</span>
            </div>
            <div className="lp-stat lp-stat--xp">
              <Ico name="star" />
              <span>{progress.xp ?? 0}</span>
            </div>
          </div>
        </header>

        {/* Lesson path */}
        <main className="lp-main" ref={mainRef}>
          {showWorld && world ? (
            <WorldScene
              world={world}
              stages={stages}
              isEnglish={isEnglish}
              isLessonCompleted={isLessonCompleted}
              isLessonUnlocked={isLessonUnlocked}
              onStartLesson={startLessonWithTwentyQuestions}
              renderStage={(i, start) => (castFor(currentLanguageId, i) ? <div className="lp-sections-world">{sectionView(i, start)}</div> : null)}
            />
          ) : (
          <div className="lp-path-col">

            {Array.from({ length: 7 }).map((_, stageIndex) => {
              const stage = getStageForIndex(stageIndex);
              const stageTitle = isEnglish ? stage.title : (stage.titleFr || stage.title);
              const accent = STAGE_COLORS[stageIndex] ?? '#2dc653';
              const lessons = stage.lessons || [];

              return (
                <div key={stage.id} className="lp-stage-block">

                  {/* Section banner */}
                  <div className="lp-section-banner" style={{ '--accent': accent } as React.CSSProperties}>
                    <div className="lp-banner-left">
                      <small>
                        {isEnglish
                          ? `STAGE ${stageIndex + 1}`
                          : `ÉTAPE ${stageIndex + 1}`}
                      </small>
                      <h2>{stageTitle}</h2>
                    </div>
                    <button
                      className="lp-guidebook-btn"
                      onClick={() => setGuidebookStage(guidebookStage === stageIndex ? null : stageIndex)}
                      title={isEnglish ? 'Guidebook' : 'Guide'}
                    >
                      <Ico name="book" /> {isEnglish ? 'GUIDEBOOK' : 'GUIDE'}
                    </button>
                  </div>

                  {/* Guidebook — lesson insights */}
                  {guidebookStage === stageIndex && (
                    <div className="lp-guidebook-panel">
                      <GuidebookInsight
                        stage={stage}
                        stageIndex={stageIndex}
                        lessons={lessons}
                        isEnglish={isEnglish}
                        accent={accent}
                      />
                    </div>
                  )}

                  {sectionView(stageIndex, startLessonWithTwentyQuestions)}
                </div>
              );
            })}
            <DonateStrip fr={!isEnglish} />
          </div>
          )}
        </main>
      </div>


      {sheet === 'quests' && currentLanguageId && (
        <QuestsSheet languageId={currentLanguageId} en={isEnglish} streak={progress.streak ?? 0} onClose={() => setSheet(null)} onBonusXp={onBonusXp} />
      )}
      {sheet === 'album' && currentLanguageId && (
        <AlbumSheet languageId={currentLanguageId} en={isEnglish} onClose={() => setSheet(null)} />
      )}

      {/* ═══════════════════════════════════
          MOBILE BOTTOM NAV
      ═══════════════════════════════════ */}
      <DonateButton fr={!isEnglish} className="dd-btn--float" />
      <nav className="lp-bottom-nav">
        {NAV_ITEMS.map(item => (
          <button
            key={item.key}
            className={`lp-bnav-btn${activeSidebarItem === item.key ? ' lp-bnav-btn--active' : ''}`}
            title={'title' in item ? item.title : item.label} aria-label={'title' in item ? `AAO, ${item.title}` : item.label}
            onClick={() => handleSidebarClick(item.key as any)}
          >
            {item.icon}
            <span className="lp-bnav-label">{item.label}</span>
          </button>
        ))}
      </nav>
    </div>
  );
}

// ── Guidebook insight panel ───────────────────────────────────────────────────
interface GuidebookInsightProps {
  stage: Stage;
  stageIndex: number;
  lessons: Lesson[];
  isEnglish: boolean;
  accent: string;
}

const STUDY_TIPS_EN = [
  'Repeat each phrase out loud — speaking is the fastest path to fluency.',
  'Try to use new words in a sentence of your own before moving on.',
  'Review yesterday\'s lessons before starting today\'s to reinforce memory.',
  'Focus on rhythm and tone — African languages are music to the ear.',
  'Don\'t fear mistakes — every error is a step closer to mastery.',
  'Pair new vocabulary with a vivid image or memory to make it stick.',
  'Short daily sessions beat long infrequent ones every time.',
];

const STUDY_TIPS_FR = [
  'Répétez chaque phrase à voix haute — parler est le chemin le plus rapide vers la fluidité.',
  'Essayez d\'utiliser les nouveaux mots dans une phrase avant de continuer.',
  'Révisez les leçons d\'hier avant de commencer celles d\'aujourd\'hui.',
  'Concentrez-vous sur le rythme et le ton — les langues africaines sont musicales.',
  'N\'ayez pas peur des erreurs — chaque erreur vous rapproche de la maîtrise.',
  'Associez le vocabulaire à une image vivante pour mieux le retenir.',
  'Des sessions courtes quotidiennes valent mieux que de longues sessions espacées.',
];

function GuidebookInsight({ stage, stageIndex, lessons, isEnglish, accent }: GuidebookInsightProps) {
  const lessonTitles = lessons.slice(0, 5).map(l => isEnglish ? l.title : (l.titleFr || l.title));
  const tip = isEnglish ? STUDY_TIPS_EN[stageIndex % STUDY_TIPS_EN.length] : STUDY_TIPS_FR[stageIndex % STUDY_TIPS_FR.length];
  const stageTitle = isEnglish ? stage.title : (stage.titleFr || stage.title);

  return (
    <div className="gb-panel">
      {/* Decorative lines */}
      <div className="gb-line gb-line--yellow" />
      <div className="gb-line gb-line--green" />

      {/* Title */}
      <div className="gb-header">
        <span className="gb-icon">📖</span>
        <div>
          <p className="gb-label">{isEnglish ? 'Unit Guide' : 'Guide de l\'unité'}</p>
          <p className="gb-title">{stageTitle}</p>
        </div>
      </div>

      {/* What you'll learn */}
      {lessonTitles.length > 0 && (
        <div className="gb-section">
          <p className="gb-section-head" style={{ color: accent }}>
            {isEnglish ? 'What you\'ll learn' : 'Ce que vous apprendrez'}
          </p>
          <ul className="gb-list">
            {lessonTitles.map((t, i) => (
              <li key={i} className="gb-list-item">
                <span className="gb-dot" style={{ background: accent }} />
                {t}
              </li>
            ))}
          </ul>
        </div>
      )}

      {/* Study tip */}
      <div className="gb-tip">
        <span className="gb-tip-icon">💡</span>
        <p className="gb-tip-text">{tip}</p>
      </div>
    </div>
  );
}
