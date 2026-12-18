// 12/18 (user: "why is the tab so big"): every language's lessons used to be in the first download (25 MB of
// lesson data, 89 MB on the dev server). Now each language's file is fetched only when it is opened:
// loadLanguage(lang) (or the useLessons(lang) hook) first, then getStagesForLanguage(lang) as before; until it is
// loaded that returns []. Node scripts: `await loadAllLanguages()` first.
const LOADERS: Record<AfricanLanguage, () => Promise<any[]>> = {
  swahili: () => import('./swahili').then(m => m.swahiliLessons as any[]),
  igbo: () => import('./igbo').then(m => m.igboLessons as any[]),
  hausa: () => import('./hausa').then(m => m.hausaLessons as any[]),
  yoruba: () => import('./yoruba').then(m => m.yorubaLessons as any[]),
  zulu: () => import('./zulu').then(m => m.zuluLessons as any[]),
  moore: () => import('./moore').then(m => m.mooreLessons as any[]),
  lingala: () => import('./lingala').then(m => m.lingalaLessons as any[]),
  somali: () => import('./somali').then(m => m.somaliLessons as any[]),
  arabic: () => import('./arabic').then(m => m.arabicLessons as any[]),
  berber: () => import('./berber').then(m => m.berberLessons as any[]),
  shona: () => import('./shona').then(m => m.shonaLessons as any[]),
  chichewa: () => import('./chichewa').then(m => m.chichewaLessons as any[]),
  wolof: () => import('./wolof').then(m => m.wolofLessons as any[]),
  twi: () => import('./twi').then(m => m.twiLessons as any[]),
  amharic: () => import('./amharic').then(m => m.amharicLessons as any[]),
};
const RAW = new Map<AfricanLanguage, any[]>();
const LOADING = new Map<AfricanLanguage, Promise<void>>();
export const LESSONS_EVENT = 'afro-lessons';

export function isLanguageLoaded(languageId: AfricanLanguage): boolean {
  return RAW.has(languageId) || !LOADERS[languageId];
}

export function loadLanguage(languageId: AfricanLanguage): Promise<void> {
  if (isLanguageLoaded(languageId)) return Promise.resolve();
  let p = LOADING.get(languageId);
  if (!p) {
    p = LOADERS[languageId]().then(raw => {
      RAW.set(languageId, raw);
      if (typeof window !== 'undefined') window.dispatchEvent(new Event(LESSONS_EVENT));
    }, err => { LOADING.delete(languageId); throw err; });
    LOADING.set(languageId, p);
  }
  return p;
}

export function loadAllLanguages(): Promise<void> {
  return Promise.all((Object.keys(LOADERS) as AfricanLanguage[]).map(loadLanguage)).then(() => undefined);
}

import { stagePlace } from '../../features/world/worlds';
import type { AfricanLanguage, Exercise, Lesson, Section, Stage } from '../../types';

const STAGE_TEMPLATES: Array<Pick<Stage, 'title' | 'titleFr' | 'color'>> = [
  {
    title: 'Greetings & Introductions',
    titleFr: 'Salutations et présentations',
    color: 'from-[#F4A300] to-[#FF9500]'
  },
  {
    title: 'Polite & Formal Speech',
    titleFr: 'Politesse et formules',
    color: 'from-[#B11226] to-[#E11D48]'
  },
  {
    title: 'People & Family',
    titleFr: 'Personnes et famille',
    color: 'from-[#006D48] to-[#00A86B]'
  },
  {
    title: 'Everyday Nouns',
    titleFr: 'Noms du quotidien',
    color: 'from-[#0B0710] to-[#12050A]'
  },
  {
    title: 'Numbers & Time',
    titleFr: 'Nombres et temps',
    color: 'from-[#4169E1] to-[#6495ED]'
  },
  {
    title: 'Food & Daily Life',
    titleFr: 'Nourriture et vie quotidienne',
    color: 'from-[#8B4513] to-[#D2691E]'
  },
  {
    title: 'Conversation & Review',
    titleFr: 'Conversation et révision',
    color: 'from-[#228B22] to-[#32CD32]'
  },
];

function hashString(input: string): number {
  let h = 2166136261;
  for (let i = 0; i < input.length; i++) {
    h ^= input.charCodeAt(i);
    h = Math.imul(h, 16777619);
  }
  return h >>> 0;
}

function mulberry32(seed: number): () => number {
  return function () {
    let t = (seed += 0x6d2b79f5);
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function shuffled<T>(items: T[], seed: string): T[] {
  const rng = mulberry32(hashString(seed));
  const out = [...items];
  for (let i = out.length - 1; i > 0; i--) {
    const j = Math.floor(rng() * (i + 1));
    [out[i], out[j]] = [out[j], out[i]];
  }
  return out;
}

// 12/18 (user: "remove point at board, not clear enough"): the classroom no longer has a "point" action, so every
// step whose answer is "Point at the board" goes (the act step and its "What does … mean?" questions), and the
// phrase is taken out of other steps' options (with the French option at the same place).
const DROPPED_ANSWERS = new Set(['Point at the board']);
function withoutDropped(list: Exercise[]): Exercise[] {
  return list.filter(e => !DROPPED_ANSWERS.has(e.correctAnswer)).map(e => {
    const at = e.options?.findIndex(o => DROPPED_ANSWERS.has(o)) ?? -1;
    if (at < 0) return e;
    return { ...e, options: e.options!.filter((_, i) => i !== at), ...(e.optionsFr ? { optionsFr: e.optionsFr.filter((_, i) => i !== at) } : {}) };
  });
}

function normalizeToTwenty(exercises: Exercise[] | undefined, seed: string): Exercise[] {
  const source = withoutDropped((Array.isArray(exercises) ? exercises : []).filter(e => !e?.about));

  const fallback: Exercise = {
    id: `${seed}-fallback-1`,
    type: 'multiple-choice',
    question: 'Select the correct answer',
    questionFr: 'Sélectionnez la bonne réponse',
    correctAnswer: 'A',
    options: ['A', 'B', 'C', 'D']
  };

  const base = source.length > 0 ? source : [fallback];
  // a lesson told as a story (talking characters, picture scenes) keeps its order; others are shuffled
  const story = base.some(e => e.talk || e.scene || e.place || e.act);
  const chosen = base.length >= 20 ? (story ? base.slice(0, 20) : shuffled(base, seed).slice(0, 20)) : [...base];

  while (chosen.length < 20) {
    const template = base[chosen.length % base.length];
    chosen.push({
      ...template,
      id: `${seed}-p${chosen.length + 1}`,
      question: template.question ? `${template.question} (Review)` : template.question,
      questionFr: template.questionFr ? `${template.questionFr} (Révision)` : template.questionFr,
    });
  }

  return chosen;
}

function toLesson(raw: any, stageId: string, slotIndex: number, seed: string, defaultTitle: string, defaultTitleFr: string): Lesson {
  const id = typeof raw?.id === 'string' && raw.id.trim() ? raw.id : `${stageId}-lesson-${slotIndex + 1}`;
  const type = raw?.type ?? 'vocabulary';
  const title = typeof raw?.title === 'string' && raw.title.trim() ? raw.title : defaultTitle;
  const titleFr = typeof raw?.titleFr === 'string' && raw.titleFr.trim() ? raw.titleFr : defaultTitleFr;
  const xpReward = typeof raw?.xpReward === 'number' ? raw.xpReward : 10;
  const exercises = normalizeToTwenty(raw?.exercises, `${id}:${seed}`);
  const about = (Array.isArray(raw?.exercises) ? raw.exercises : [])
    .filter((e: Exercise) => e?.about && e.fact)
    .map((e: Exercise) => ({ text: e.fact as string, textFr: e.factFr ?? (e.fact as string) }));

  return {
    ...(about.length ? { about } : {}),
    id,
    stageId,
    lessonNumber: slotIndex + 1,
    type,
    title,
    titleFr,
    xpReward,
    exercises,
  };
}

function createReviewLesson(languageId: AfricanLanguage, stageId: string, stageIndex: number, slotIndex: number, pool: Exercise[]): Lesson {
  const stageTemplate = STAGE_TEMPLATES[stageIndex] ?? STAGE_TEMPLATES[0];
  const id = `${languageId}-review-${stageIndex + 1}-${slotIndex + 1}`;
  const seed = `${languageId}:${stageIndex}:${slotIndex}`;
  // Story steps (talking characters, picture scenes, directions, "type YOUR name") only make sense in their
  // own lesson; a review copied from a story lesson kept its order and was just lesson 1 again (12/07).
  const plain = pool.filter(e => !e.talk && !e.scene && !e.place && !e.act && !e.acceptPrefix);
  const exercises = normalizeToTwenty(plain.length >= 8 ? plain : pool, `${id}:${seed}`);

  return {
    id,
    stageId,
    lessonNumber: slotIndex + 1,
    type: 'vocabulary',
    title: `Review: ${stageTemplate.title}`,
    titleFr: `Révision : ${stageTemplate.titleFr}`,
    xpReward: 10,
    exercises,
  };
}

function rawLessonsForLanguage(languageId: AfricanLanguage): any[] {
  return RAW.get(languageId) ?? [];
}

// The same English phrase is sometimes taught with two valid spellings/variants
// (e.g. Yoruba "Jowo" / "E jọwọ"). When the learner TYPES the answer, accept every
// variant this language teaches for that phrase, not only this exercise's one.
const PROMPT_RE = /^(?:How do you say|Type(?: the \w+ word for)?|What is(?: the \w+ word for)?)\s+"([^"]+)"/i;

function withVariantAnswers(rawLessons: any[]): any[] {
  const byPrompt = new Map<string, Set<string>>();
  for (const l of rawLessons) for (const ex of l?.exercises ?? []) {
    const m = typeof ex?.question === 'string' && ex.question.match(PROMPT_RE);
    if (!m) continue;
    const key = m[1].trim().toLowerCase();
    if (!byPrompt.has(key)) byPrompt.set(key, new Set());
    byPrompt.get(key)!.add(ex.correctAnswer);
    for (const a of ex.acceptedAnswers ?? []) byPrompt.get(key)!.add(a);
  }
  return rawLessons.map(l => ({
    ...l,
    exercises: (l?.exercises ?? []).map((ex: Exercise) => {
      const m = ex.type !== 'multiple-choice' && ex.question?.match(PROMPT_RE);
      if (!m) return ex;
      const variants = [...(byPrompt.get(m[1].trim().toLowerCase()) ?? [])].filter(a => a !== ex.correctAnswer);
      return variants.length ? { ...ex, acceptedAnswers: [...new Set([...(ex.acceptedAnswers ?? []), ...variants])] } : ex;
    }),
  }));
}

function createSevenStageCurriculum(languageId: AfricanLanguage): Stage[] {
  const allRaw = withVariantAnswers(rawLessonsForLanguage(languageId));
  // lessons tagged { stage, section } (1-based) belong to a later section of that stage;
  // the untagged ones fill section 1 of each stage, 7 at a time, as before
  const rawLessons = allRaw.filter((l: any) => !(l?.stage && l?.section > 1));
  const sectionRaw = allRaw.filter((l: any) => l?.stage && l?.section > 1);
  const allExercises: Exercise[] = rawLessons.flatMap(l => (Array.isArray(l?.exercises) ? (l.exercises as Exercise[]) : []));

  const stages: Stage[] = [];
  for (let stageIndex = 0; stageIndex < 7; stageIndex++) {
    const template = STAGE_TEMPLATES[stageIndex] ?? STAGE_TEMPLATES[0];
    const stageId = `${languageId}-stage-${stageIndex + 1}`;
    const lessons: Lesson[] = [];

    const poolCutoff = Math.max(1, Math.min(rawLessons.length, (stageIndex + 1) * 7));
    const poolExercises: Exercise[] = rawLessons
      .slice(0, poolCutoff)
      .flatMap(l => (Array.isArray(l?.exercises) ? (l.exercises as Exercise[]) : []));

    const pool = poolExercises.length > 0 ? poolExercises : allExercises;

    for (let slotIndex = 0; slotIndex < 7; slotIndex++) {
      const globalIndex = stageIndex * 7 + slotIndex;
      const raw = rawLessons[globalIndex];

      if (raw) {
        lessons.push(
          toLesson(
            raw,
            stageId,
            slotIndex,
            `${languageId}:${globalIndex}`,
            `Lesson ${slotIndex + 1}`,
            `Leçon ${slotIndex + 1}`
          )
        );
      } else {
        lessons.push(createReviewLesson(languageId, stageId, stageIndex, slotIndex, pool));
      }
    }

    // a language with a village names each stage after its place (Igbo: Ama Obodo, Obi, ... Iri Ji)
    // and splits it into sections (Village Square: greetings & introductions, greetings through the day, ...)
    const place = stagePlace(languageId, stageIndex);
    const names = place?.sections?.length ? place.sections : [{ title: template.title, titleFr: template.titleFr }];
    const tagged = sectionRaw.filter((l: any) => l.stage === stageIndex + 1);
    const count = Math.max(names.length, ...tagged.map((l: any) => l.section as number));
    const sections: Section[] = [];
    for (let s = 0; s < count; s++) {
      const own = s === 0
        ? lessons
        : tagged.filter((l: any) => l.section === s + 1).map((raw: any, slot: number) =>
            toLesson(raw, stageId, slot, `${languageId}:${stageIndex}:${s}:${slot}`, `Lesson ${slot + 1}`, `Leçon ${slot + 1}`));
      sections.push({
        id: `${stageId}-section-${s + 1}`,
        sectionNumber: s + 1,
        title: names[s]?.title ?? `Section ${s + 1}`,
        titleFr: names[s]?.titleFr ?? `Section ${s + 1}`,
        lessons: own.map(l => ({ ...l, sectionIndex: s })),
      });
    }
    stages.push({
      id: stageId,
      stageNumber: stageIndex + 1,
      title: place ? place.name : template.title,
      titleFr: place ? place.nameFr : template.titleFr,
      color: template.color,
      lessons: sections.flatMap(sec => sec.lessons),
      sections,
    });
  }

  return stages;
}

const BUILT = new Map<AfricanLanguage, Stage[]>();

export function getStagesForLanguage(languageId: AfricanLanguage): Stage[] {
  let st = BUILT.get(languageId);
  if (!st) {
    if (!RAW.has(languageId)) return [];               // not loaded yet: loadLanguage / useLessons first
    st = createSevenStageCurriculum(languageId);
    BUILT.set(languageId, st);
  }
  return st;
}

export function getLessonById(languageId: AfricanLanguage, lessonId: string): Lesson | undefined {
  const stages = getStagesForLanguage(languageId);
  for (const stage of stages) {
    const lesson = stage.lessons.find(l => l.id === lessonId);
    if (lesson) return lesson;
  }
  return undefined;
}
