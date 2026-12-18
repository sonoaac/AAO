// Two more "do it in the scene" kinds (12/17 user: "more scenes, not the repeating door / lamp only").
// Both use only words the course has ALREADY taught (checked by the recap, lessonRecap.ts) and clear pictures:
//   find  a villager names a thing (ewu, ọka, …) in the yard or at the stall; tap it among four big pictures
//   time  a villager greets you (Ụtụtụ ọma / Ehihie ọma / Mgbede ọma / Ka chi foo); tap the village at that time
// Pictures: /world/igbo/find/<key>.webp (cut out of the item renders; only the ones that read clearly, see CLAUDE.md
// "Clear pictures only"), /world/igbo/time/<time>.webp (art/blender/igbo_times.py). Labels show after the answer.
// Every language with a world (12/17 user: "same scenes for all languages"): a thing is named with the language's own
// word from its dictionary-checked word list (`forEnglish`, as the village path names its items); things the list
// lacks are left out. Time greetings = the ones the language's stage 1 teaches (`TIMES` in stageCast.ts), each
// language's own village rendered at four times (art/blender/igbo_times.py ... <lang>). A greeting that isn't tied to
// one time of day (Zulu Sawubona, Ube nosuku oluhle) never becomes a time step.

export type FindKind = 'find' | 'time' | 'who';
export interface FindStep {
  /** time: the greeting of every picture (shown on the tags after the answer) */
  words?: Record<string, string>;
  kind: FindKind; line: string; who: 'woman' | 'ugo' | 'elder'; choices: string[];
  bg?: 'yard' | 'stall' | 'room' | 'class';
  /** who: 'said' = tap the person who says the line, 'to' = tap the person it is said to (choices = cast roles) */
  mode?: 'said' | 'to';
}

interface Thing { word: string; en: string; fr: string; group: 'yard' | 'stall' }
export const FIND_THINGS: Record<string, Thing> = {
  goat: { word: 'ewu', en: 'Goat', fr: 'Chèvre', group: 'yard' },
  hen: { word: 'ọkụkọ', en: 'Chicken', fr: 'Poulet', group: 'yard' },
  pot: { word: 'ite', en: 'Pot', fr: 'Marmite', group: 'yard' },
  chest: { word: 'akpati', en: 'Box', fr: 'Coffre', group: 'yard' },
  cup: { word: 'iko', en: 'Cup', fr: 'Tasse', group: 'yard' },
  plate: { word: 'efere', en: 'Plate', fr: 'Assiette', group: 'yard' },
  yam: { word: 'ji', en: 'Yam', fr: 'Igname', group: 'stall' },
  corn: { word: 'ọka', en: 'Corn', fr: 'Maïs', group: 'stall' },
  pepper: { word: 'ose', en: 'Pepper', fr: 'Piment', group: 'stall' },
  plantain: { word: 'ọgede', en: 'Plantain', fr: 'Banane plantain', group: 'stall' },
  ube: { word: 'ube', en: 'African pear (ube)', fr: 'Safou (ube)', group: 'stall' },
  bread: { word: 'achịcha', en: 'Bread', fr: 'Pain', group: 'stall' },
  oil: { word: 'mmanụ', en: 'Oil', fr: 'Huile', group: 'stall' },
};

export const TIMES: Record<string, { word: string; en: string; fr: string }> = {
  morning: { word: 'Ụtụtụ ọma', en: 'Morning', fr: 'Matin' },
  afternoon: { word: 'Ehihie ọma', en: 'Afternoon', fr: 'Après-midi' },
  evening: { word: 'Mgbede ọma', en: 'Evening', fr: 'Soir' },
  night: { word: 'Ka chi foo', en: 'Night', fr: 'Nuit' },
};

export const findLabel = (kind: FindKind, key: string, en: boolean, cast?: Record<string, string>) => {
  if (kind === 'who') return cast?.[key] ?? key;
  const t = kind === 'time' ? TIMES[key] : FIND_THINGS[key];
  return t ? (en ? t.en : t.fr) : key;
};

import { wordsOf } from '../../data/langWords';
import { TIMES as GREETINGS } from '../game/stageCast';

/** English names to look a thing up by in a word list (first one found wins) */
const LOOKUP: Record<string, string[]> = {
  goat: ['goat'], hen: ['chicken', 'hen'], pot: ['pot', 'cooking pot'], chest: ['box', 'chest'], cup: ['cup'], plate: ['plate'],
  yam: ['yam'], corn: ['corn', 'maize'], pepper: ['pepper'], plantain: ['plantain', 'banana'], bread: ['bread'], oil: ['oil', 'palm oil'],
};
/** the language's word for each thing it has (Igbo: the table above) */
export function thingWords(lang: string): Record<string, string> {
  if (lang === 'igbo') return Object.fromEntries(Object.entries(FIND_THINGS).map(([k, t]) => [k, t.word]));
  const W = wordsOf(lang);
  if (!W) return {};
  const out: Record<string, string> = {};
  for (const [k, names] of Object.entries(LOOKUP)) {
    const w = names.map(n => W.forEnglish(n)).find(Boolean);
    if (w) out[k] = w;
  }
  return out;
}
const NOT_TIMED: Record<string, string[]> = { zulu: ['afternoon', 'evening'] };
/** the language's greeting for each time of day that has one of its own */
export function timeWords(lang: string): Record<string, string> {
  const parts = ['morning', 'afternoon', 'evening', 'night'];
  const list = lang === 'igbo' ? parts.map(k => TIMES[k].word) : GREETINGS[lang];
  if (!list) return {};
  return Object.fromEntries(parts.map((k, i) => [k, list[i]]).filter(([k]) => !(NOT_TIMED[lang] ?? []).includes(k)));
}
