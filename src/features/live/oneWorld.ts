// One Africa world (user 12/10: "all world is one ... if i switch to learning moore now im in moore vicinity but its all
// same big world"; "africa as one"). Every language is an AREA of the same world; you appear in the area of the language
// you are learning, by default the one with your best streak. Each area has its own money (ego is the Igbo money,
// a Mooré learner sees ligdi). The online part (servers per country, other players, friends, jobs, tourneys) is a plan
// only: notes/online-plan.md. Money words need native review.
import { languages } from '../../data/languages';
import type { UserProgress } from '../../types';

export interface Area {
  lang: string;
  /** the area's name in the world (only languages with a village have a real one yet) */
  name: string;
  /** the money there: the word for money in that language */
  money: string;
  /** a village you can walk around in (Live) */
  playable: boolean;
}

const MONEY: Record<string, string> = {
  igbo: 'ego', moore: 'ligdi', hausa: 'kuɗi', yoruba: 'owó', twi: 'sika', wolof: 'xaalis',
  swahili: 'pesa', somali: 'lacag', amharic: 'genzeb', lingala: 'mbongo', arabic: 'fulus', berber: 'idrimen',
  zulu: 'imali', shona: 'mari', chichewa: 'ndalama',
};
const NAME: Record<string, string> = { igbo: 'Ama Obodo' };

export const AREAS: Area[] = languages.map(l => ({
  lang: l.id, name: NAME[l.id] ?? l.name, money: MONEY[l.id] ?? 'ego', playable: l.id === 'igbo',
}));
export const areaOf = (lang?: string | null): Area => AREAS.find(a => a.lang === lang) ?? AREAS.find(a => a.lang === 'igbo')!;
export const hasArea = (lang?: string | null) => !!lang && AREAS.some(a => a.lang === lang);

const KEY = 'afroslang_area';

/** you are now learning this language: you are in its area of the world */
export function enterArea(lang: string) { if (hasArea(lang)) localStorage.setItem(KEY, lang); }

/** where you appear: the language you are learning, else the one with your best streak, else Igbo */
export function homeArea(progress?: Record<string, UserProgress>): Area {
  const cur = localStorage.getItem(KEY);
  if (hasArea(cur)) return areaOf(cur);
  const best = Object.values(progress ?? {}).filter(p => hasArea(p.languageId))
    .sort((a, b) => (b.streak || 0) - (a.streak || 0) || (b.xp || 0) - (a.xp || 0))[0];
  return areaOf(best?.languageId);
}

/** the money word for the area you are in (one wallet for all of Africa, named in your language) */
export function moneyWord(): string {
  const cur = localStorage.getItem(KEY);
  return areaOf(hasArea(cur) ? cur : 'igbo').money;
}

// ── the unlock (user 12/10: "pass a section ... then they can access social interaction"; 12/11: "make it one lesson
// to unlock AAO"): the gaming world opens once ANY one lesson of ANY language is done. Lessons are never gated.
// 12/15 (user: "lock the AAO for now"): AAO is closed for everyone until AAO_OPEN is set back to true.
export const AAO_OPEN = false;
export const worldUnlocked = (progress: Record<string, UserProgress>) =>
  AAO_OPEN && Object.values(progress).some(p => (p?.completedLessons?.length ?? 0) > 0);

/** a course stage for the AAO jobs: done, holds your next lesson, open, or still locked */
export type StageState = 'done' | 'next' | 'open' | 'locked';
