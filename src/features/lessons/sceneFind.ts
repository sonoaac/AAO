// Two more "do it in the scene" kinds (12/17 user: "more scenes, not the repeating door / lamp only").
// Both use only words the course has ALREADY taught (checked by the recap, lessonRecap.ts) and clear pictures:
//   find  a villager names a thing (ewu, ọka, …) in the yard or at the stall; tap it among four big pictures
//   time  a villager greets you (Ụtụtụ ọma / Ehihie ọma / Mgbede ọma / Ka chi foo); tap the village at that time
// Pictures: /world/igbo/find/<key>.webp (cut out of the item renders; only the ones that read clearly, see CLAUDE.md
// "Clear pictures only"), /world/igbo/time/<time>.webp (art/blender/igbo_times.py). Labels show after the answer.
// Igbo only for now (VISUAL_LANGS); another language needs its words here + its own renders.

export type FindKind = 'find' | 'time' | 'who';
export interface FindStep {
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
