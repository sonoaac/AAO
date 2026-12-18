// Live steps built from the words a lesson teaches (user 12/11: "mix live with regular lessons at random ... say I
// taught how to say yam, now I tell them: walk to the yam, put it in the fire, in Igbo or whatever language the user is
// learning"). Each entry = a word (as it is written in the lesson) and the live task it unlocks. A lesson that teaches
// one of these words gets 1-2 live steps at random points AFTER the word first shows up (LessonScreen).
// Only Igbo has live art (Nne's kitchen + the village) so far; another language joins by adding its own table here
// plus its rooms. Every Igbo command needs native review.
import type { LiveTask } from './LiveStep';

/** kitchen things you can take (have a layer in /world/igbo/live) and where they can go */
export type KTake = 'yam' | 'wood' | 'salt' | 'pepper' | 'plate';
export type KTo = 'fire' | 'pot' | 'table';
/** single taps: walk there and do it */
export type KAct = 'drum' | 'drink' | 'sit' | 'sleep';

export interface DoTask {
  kind: 'do';
  line: string;                 // the command in the learned language
  en: string; fr: string;       // shown only after the answer (the lesson taught it; now they use it)
  take?: KTake; to?: KTo;       // take X, put it in / on Y
  act?: KAct;                   // or one action at a thing
}

interface Entry { word: string; tasks: (DoTask | LiveTask)[] }

const IGBO: Entry[] = [
  { word: 'ji', tasks: [
    { kind: 'do', line: "Were ji, tinye ya n'ọkụ", en: 'Take the yam, put it in the fire', fr: "Prends l'igname, mets-la dans le feu", take: 'yam', to: 'fire' },
    { kind: 'do', line: "Tinye ji n'ite", en: 'Put the yam in the pot', fr: "Mets l'igname dans la marmite", take: 'yam', to: 'pot' },
  ] },
  { word: 'nkụ', tasks: [{ kind: 'do', line: "Were nkụ, tinye ya n'ọkụ", en: 'Take the firewood, put it in the fire', fr: 'Prends le bois, mets-le dans le feu', take: 'wood', to: 'fire' }] },
  { word: 'ọkụ', tasks: [{ kind: 'do', line: "Tinye nkụ n'ọkụ", en: 'Put firewood on the fire', fr: 'Mets du bois dans le feu', take: 'wood', to: 'fire' }] },
  { word: 'nnu', tasks: [{ kind: 'do', line: "Tinye nnu n'ite", en: 'Put the salt in the pot', fr: 'Mets le sel dans la marmite', take: 'salt', to: 'pot' }] },
  { word: 'ose', tasks: [{ kind: 'do', line: "Tinye ose n'ite", en: 'Put the pepper in the pot', fr: 'Mets le piment dans la marmite', take: 'pepper', to: 'pot' }] },
  { word: 'ite', tasks: [{ kind: 'do', line: "Tinye ose n'ite", en: 'Put the pepper in the pot', fr: 'Mets le piment dans la marmite', take: 'pepper', to: 'pot' }] },
  { word: 'efere', tasks: [{ kind: 'do', line: "Were efere, dọba ya n'elu tebụl", en: 'Take a plate, put it on the table', fr: 'Prends une assiette, pose-la sur la table', take: 'plate', to: 'table' }] },
  { word: 'tebụl', tasks: [{ kind: 'do', line: "Dọba efere n'elu tebụl", en: 'Put the plate on the table', fr: "Pose l'assiette sur la table", take: 'plate', to: 'table' }] },
  { word: 'igba', tasks: [{ kind: 'do', line: 'Kụọ igba', en: 'Beat the drum', fr: 'Joue du tambour', act: 'drum' }] },
  { word: 'mmiri', tasks: [{ kind: 'do', line: 'Ṅụọ mmiri', en: 'Drink some water', fr: "Bois de l'eau", act: 'drink' }] },
  { word: 'nọdụ', tasks: [{ kind: 'do', line: 'Nọdụ ala', en: 'Sit down', fr: 'Assieds-toi', act: 'sit' }] },
  { word: 'ụra', tasks: [{ kind: 'do', line: 'Rahụ ụra', en: 'Go to sleep', fr: 'Va dormir', act: 'sleep' }] },
  // the village (LiveStep): places, animals, greetings
  { word: 'ewu', tasks: [{ kind: 'name', stage: 0, animal: 'goat1' }] },
  { word: 'ọkụkọ', tasks: [{ kind: 'name', stage: 0, animal: 'hen3' }] },
  { word: 'obi', tasks: [{ kind: 'goto', stage: 0, target: 'obi' }] },
  { word: 'ahịa', tasks: [{ kind: 'goto', stage: 1, target: 'market' }, { kind: 'goto', stage: 2, target: 'shop' }] },
  { word: 'akwụkwọ', tasks: [{ kind: 'goto', stage: 0, target: 'school' }] },
  { word: 'olulu', tasks: [{ kind: 'goto', stage: 0, target: 'well' }] },
  { word: 'kedụ', tasks: [{ kind: 'greet', stage: 0, who: 'ugo', ask: 'kedu' }] },
  { word: 'ọma', tasks: [{ kind: 'greet', stage: 0, who: 'woman', ask: 'greet' }] },
];

export const LIVE_WORDS: Record<string, Entry[]> = { igbo: IGBO };

/** a real dish cooked with Nne (LiveCook, dishes.ts), the recipe book's idea inside the lessons (user 12/11) */
export interface CookTask { kind: 'cook'; dish: string }
/** stage 6 (Nne's Kitchen) lessons that each cook one real dish */
export const COOK_LESSONS: Record<string, string> = { 'ig-s6-1': 'ji', 'ig-s6-3': 'egwusi', 'ig-s6-4': 'jollof', 'ig-s6-6': 'onugbu',
  // Yoruba, Màámi's kitchen (12/11, dishes_yo.ts)
  'yo-k6a-1': 'iyan', 'yo-k6a-3': 'ewedu', 'yo-k6a-4': 'moinmoin', 'yo-k6a-6': 'eforiro',
  // Hausa, Inna's kitchen (12/13, dishes_ha.ts)
  'ha-k6a-1': 'doya', 'ha-k6a-3': 'tuwo', 'ha-k6a-4': 'kosai', 'ha-k6a-6': 'kuka',
  // Swahili, Mama's kitchen (12/13, dishes_sw.ts)
  'sw-k6a-1': 'muhogo', 'sw-k6a-3': 'wali', 'sw-k6a-4': 'mandazi', 'sw-k6a-6': 'maharage',
  // Zulu, Mama's kitchen (12/14, dishes_zu.ts)
  'zu-k6a-1': 'amadumbe', 'zu-k6a-3': 'uphuthu', 'zu-k6a-4': 'isijingi', 'zu-k6a-6': 'umngqusho',
  'tw-k6a-1': 'ampesi', 'tw-k6a-3': 'nkatenkwan', 'tw-k6a-4': 'kelewele', 'tw-k6a-6': 'eto',
  'ln-k6a-1': 'pondu', 'ln-k6a-3': 'madesu', 'ln-k6a-4': 'makemba', 'ln-k6a-6': 'mwambe',
  'sn-k6a-1': 'sadza', 'sn-k6a-3': 'muriwo', 'sn-k6a-4': 'mupunga', 'sn-k6a-6': 'huku',
  'ny-k6a-1': 'nsima', 'ny-k6a-3': 'mpiru', 'ny-k6a-4': 'chambo', 'ny-k6a-6': 'nkhuku',
  'wo-k6a-1': 'ceebujen', 'wo-k6a-3': 'yassa', 'wo-k6a-4': 'maafe', 'wo-k6a-6': 'ceere',
  'so-k6a-1': 'canjeero', 'so-k6a-3': 'iskukaris', 'so-k6a-4': 'sambuusi', 'so-k6a-6': 'hilibari',
  'mo-k6a-1': 'sagbo', 'mo-k6a-3': 'benga', 'mo-k6a-4': 'samsa', 'mo-k6a-6': 'zeedo',
  'am-k6a-1': 'shiro', 'am-k6a-3': 'misir', 'am-k6a-4': 'firfir', 'am-k6a-6': 'dorowat' };
export const cookFor = (lessonId: string): CookTask | null => {
  const id = Object.keys(COOK_LESSONS).find(k => lessonId === k || lessonId.startsWith(k + '-'));
  return id ? { kind: 'cook', dish: COOK_LESSONS[id] } : null;
};

const norm = (s: string) => s.toLowerCase().normalize('NFC');
const hasWord = (text: string, w: string) => new RegExp(`(^|[^\\p{L}'’])${w}($|[^\\p{L}])`, 'u').test(text);

interface ExLike { question?: string; correctAnswer?: string; options?: string[]; talk?: unknown; scene?: unknown; place?: unknown; act?: unknown }
/** the words this lesson teaches that have a live task, with the index of the exercise where each first shows up */
export function taughtLiveWords(lang: string, exercises: ExLike[]): { word: string; at: number; tasks: (DoTask | LiveTask)[] }[] {
  const table = LIVE_WORDS[lang]; if (!table) return [];
  const texts = exercises.map(ex => norm([ex.question, ex.correctAnswer, ...(ex.options ?? [])].filter(Boolean).join(' · ')));
  const out: { word: string; at: number; tasks: (DoTask | LiveTask)[] }[] = [];
  for (const e of table) {
    const at = texts.findIndex(t => hasWord(t, norm(e.word)));
    if (at >= 0) out.push({ word: e.word, at, tasks: e.tasks });
  }
  return out;
}
