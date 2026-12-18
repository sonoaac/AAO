import { useEffect, useState } from 'react';
import { VOICE_ON } from '../../utils/voiceSwitch';
import { earnEgo, EGO } from '../avatar/avatarState';
// Ndụ Obodo game layer (user 12/07: "addicting gaming language learning … all including the path interactive";
// research in notes/game-design.md: Lagos Life + our Roblox game My 9ja Life).
// Everything is local (localStorage `afroslang_game_<lang>`), no money, no hearts, no accounts.
//   words      the word album: every Igbo word answered right becomes a card (stars by how often it was right)
//   quests     3 daily quests, re-rolled each day, each with an XP chest
//   friends    villager friendship (0-3 hearts): +1 for finishing their lesson, all 3 at once for 90 %+ right first time
//   encounters the little things lying around the village (3 a day)
//   titles     Ọbịa → Nwa Obodo (after the village head's test)
// UI listens for `afro-game` window events to refresh.

export interface WordStat { right: number; seen: number; first: string }
export type QuestKind = 'lessons' | 'combo' | 'words' | 'listen' | 'encounter' | 'perfect' | 'correct';
export interface Quest { id: string; kind: QuestKind; target: number; progress: number; claimed: boolean; xp: number }
export interface GameState {
  words: Record<string, WordStat>;
  questDay: string;
  quests: Quest[];
  friends: Record<string, number>;
  encounterDay: string;
  encounters: string[];
  titles: string[];
  bestCombo: number;
  chests: string[];                // opened chest lessons
  name: string;                    // the learner's own name (from "Aha m bụ …" in lesson 1)
}

const KEY = (lang: string) => `afroslang_game_${lang}`;
const today = () => new Date().toDateString();

function fresh(): GameState {
  return { words: {}, questDay: '', quests: [], friends: {}, encounterDay: '', encounters: [], titles: [],
    bestCombo: 0, chests: [], name: '' };
}

export function loadGame(lang: string): GameState {
  let g: GameState;
  try { g = { ...fresh(), ...JSON.parse(localStorage.getItem(KEY(lang)) || '{}') }; } catch { g = fresh(); }
  if (g.questDay !== today() || (!VOICE_ON && g.quests.some(q => q.kind === 'listen'))) { g.questDay = today(); g.quests = rollQuests(today()); }
  if (g.encounterDay !== today()) { g.encounterDay = today(); g.encounters = []; }
  return g;
}

function save(lang: string, g: GameState) {
  localStorage.setItem(KEY(lang), JSON.stringify(g));
  window.dispatchEvent(new CustomEvent('afro-game', { detail: { lang } }));
}

export function updateGame(lang: string, fn: (g: GameState) => void): GameState {
  const g = loadGame(lang);
  fn(g);
  save(lang, g);
  return g;
}

// ── Daily quests ─────────────────────────────────────────────────────────────
const POOL: Omit<Quest, 'id' | 'progress' | 'claimed'>[] = [
  { kind: 'lessons', target: 1, xp: 10 }, { kind: 'lessons', target: 2, xp: 20 },
  { kind: 'combo', target: 5, xp: 10 }, { kind: 'combo', target: 10, xp: 20 },
  { kind: 'words', target: 5, xp: 10 }, { kind: 'listen', target: 5, xp: 10 },
  { kind: 'encounter', target: 2, xp: 10 }, { kind: 'perfect', target: 1, xp: 15 },
  { kind: 'correct', target: 20, xp: 15 },
];

function rollQuests(day: string): Quest[] {
  let h = 2166136261;
  for (const c of day) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619); }
  const pick: Quest[] = [];
  const kinds = new Set<QuestKind>();
  for (let i = 0; pick.length < 3 && i < 40; i++) {
    h = Math.imul(h ^ (h >>> 13), 1274126177);
    const q = POOL[(h >>> 0) % POOL.length];
    if (kinds.has(q.kind) || (!VOICE_ON && q.kind === 'listen')) continue;
    kinds.add(q.kind);
    pick.push({ ...q, id: `${day}:${q.kind}`, progress: 0, claimed: false });
  }
  return pick;
}

function bump(g: GameState, kind: QuestKind, by = 1, absolute = false) {
  for (const q of g.quests) {
    if (q.kind !== kind || q.claimed) continue;
    q.progress = Math.min(q.target, absolute ? Math.max(q.progress, by) : q.progress + by);
  }
}

export const QUEST_TEXT: Record<QuestKind, [string, string]> = {
  lessons: ['Finish {n} lesson(s)', 'Termine {n} leçon(s)'],
  combo: ['Get {n} right in a row', 'Réussis {n} à la suite'],
  words: ['Collect {n} new words', 'Collectionne {n} nouveaux mots'],
  listen: ['Tap 🔊 to hear Igbo {n} times', 'Écoute l\'igbo {n} fois (🔊)'],
  encounter: ['Find {n} things in the village', 'Trouve {n} choses au village'],
  perfect: ['Finish a lesson with no mistakes', 'Termine une leçon sans faute'],
  correct: ['Answer {n} questions right', 'Réponds juste à {n} questions'],
};

/** Claim a finished quest: returns the XP to add (0 if not claimable). */
export function claimQuest(lang: string, id: string): number {
  let xp = 0;
  updateGame(lang, g => {
    const q = g.quests.find(x => x.id === id);
    if (q && !q.claimed && q.progress >= q.target) { q.claimed = true; xp = q.xp; }
  });
  if (xp) earnEgo(xp * EGO.questPerXp, 'quest');
  return xp;
}

// ── Events from the lessons ──────────────────────────────────────────────────
/** A question answered. `words` = the Igbo words in the answer (word album keys). Returns the new words. */
export function recordAnswer(lang: string, correct: boolean, words: string[], combo: number): string[] {
  const added: string[] = [];
  updateGame(lang, g => {
    for (const w of words) {
      const s = g.words[w] ?? { right: 0, seen: 0, first: today() };
      if (!g.words[w] && correct) added.push(w);
      s.seen++;
      if (correct) s.right++;
      if (correct || g.words[w]) g.words[w] = s;
    }
    if (correct) bump(g, 'correct');
    if (added.length) bump(g, 'words', added.length);
    bump(g, 'combo', combo, true);
    g.bestCombo = Math.max(g.bestCombo, combo);
  });
  return added;
}

export function recordListen(lang: string) { updateGame(lang, g => bump(g, 'listen')); }

export interface LessonResult { newWords: string[]; bestCombo: number; mistakes: number; friend?: string; hearts?: number; title?: string }

export function recordLesson(lang: string, lessonId: string, mistakes: number, bestCombo: number, friend?: string, title?: string, accuracy = 0): Partial<LessonResult> {
  const out: Partial<LessonResult> = {};
  updateGame(lang, g => {
    bump(g, 'lessons');
    if (mistakes === 0) bump(g, 'perfect');
    bump(g, 'combo', bestCombo, true);
    // 12/17 user: 90 %+ right the first time = all three hearts at once; otherwise one more heart (max 3)
    if (friend) { g.friends[friend] = accuracy >= 0.9 ? 3 : Math.min(3, (g.friends[friend] ?? 0) + 1); out.friend = friend; out.hearts = g.friends[friend]; }
    if (title && !g.titles.includes(title)) { g.titles.push(title); out.title = title; }
  });
  void lessonId;
  return out;
}

export function recordEncounter(lang: string, id: string, correct: boolean, word: string): boolean {
  let isNew = false;
  updateGame(lang, g => {
    if (!g.encounters.includes(id)) g.encounters.push(id);
    bump(g, 'encounter');
    if (correct) {
      isNew = !g.words[word];
      const s = g.words[word] ?? { right: 0, seen: 0, first: today() };
      s.seen++; s.right++; g.words[word] = s;
      if (isNew) bump(g, 'words');
    }
  });
  return isNew;
}

/** Mastery stars for a word card: 1 = got it right, 2 = 3 times, 3 = 7 times. */
export const stars = (s?: WordStat) => (!s || s.right < 1 ? 0 : s.right >= 7 ? 3 : s.right >= 3 ? 2 : 1);

export const TITLES: Record<string, [string, string, string]> = {   // id: Igbo, English, French
  obia: ['Ọbịa', 'Visitor', 'Visiteur'],
  nwaobodo: ['Nwa Obodo', 'Child of the village', 'Enfant du village'],
  ezigbonwa: ['Ezigbo Nwa', 'Well-raised child', 'Enfant bien élevé'],
  nwaakwukwo: ['Nwa Akwụkwọ', 'Good student', 'Bon élève'],
  onyeahia: ['Onye Ahịa', 'Trader', 'Commerçant'],
  okachamara: ['Ọkachamara Ahịa', 'Market expert', 'Expert du marché'],
  osinri: ['Osi Nri', 'Cook', 'Cuisinier'],
  okaokwu: ['Ọkà Okwu', 'Master speaker', 'Maître de la parole'],
  // Yoruba (12/11): the test of section 1 of each stage gives the title named in its last question (native review)
  yo_alejo: ['Àlejò', 'Visitor', 'Visiteur'],
  yo_omoilu: ['Ọmọ Ìlú', 'Child of the town', 'Enfant de la ville'],
  yo_omoatata: ['Ọmọ Àtàtà', 'Fine, well-raised child', 'Enfant bien élevé'],
  yo_akekoo: ['Akẹ́kọ̀ọ́ Rere', 'Good student', 'Bon élève'],
  yo_onisowo: ['Oníṣòwò', 'Trader', 'Commerçant'],
  yo_omooja: ['Ọmọ Ọjà', 'Child of the market', 'Enfant du marché'],
  yo_alase: ['Alásè', 'Cook', 'Cuisinier'],
  yo_omooodua: ['Ọmọ Oòduà', 'Child of Odùduwà', "Enfant d'Odùduwà"],
  // Hausa (notes/hausa-plan.md; native review). Stage 1 is built; the others are planned with their stages.
  ha_bako: ['Baƙo', 'Guest', 'Invité'],
  ha_dangari: ['Ɗan Gari', 'Child of the town', 'Enfant de la ville'],
  ha_maiyadabi: ['Mai Ladabi', 'Polite one', 'Personne polie'],
  ha_dalibi: ['Ɗalibi', 'Student', 'Élève'],
  ha_maiciniki: ['Mai Ciniki', 'Trader', 'Commerçant'],
  ha_dankasuwa: ['Ɗan Kasuwa', 'Child of the market', 'Enfant du marché'],
  ha_maigirki: ['Mai Girki', 'Cook', 'Cuisinier'],
  ha_sarkinmagana: ['Sarkin Magana', 'Master of words', 'Maître des mots'],
  // Swahili (notes/swahili-plan.md; native review)
  sw_mgeni: ['Mgeni', 'Guest', 'Invité'],
  sw_mwenyeji: ['Mwenyeji', 'Local', 'Enfant du pays'],
  sw_mwenyeadabu: ['Mwenye Adabu', 'Polite one', 'Personne polie'],
  sw_mwanafunzi: ['Mwanafunzi', 'Student', 'Élève'],
  sw_mfanyabiashara: ['Mfanyabiashara', 'Trader', 'Commerçant'],
  sw_mwenyejisoko: ['Mwenyeji wa Soko', 'Market local', 'Habitué du marché'],
  sw_mpishi: ['Mpishi', 'Cook', 'Cuisinier'],
  sw_bingwa: ['Bingwa wa Kiswahili', 'Swahili champion', 'Champion du swahili'],
  // Zulu (notes/zulu-plan.md; native review)
  zu_isivakashi: ['Isivakashi', 'Visitor', 'Visiteur'],
  zu_ilungu: ['Ilungu Lomuzi', 'Member of the homestead', 'Membre du foyer'],
  zu_onenhlonipho: ['Onenhlonipho', 'Respectful one', 'Personne respectueuse'],
  zu_umfundi: ['Umfundi', 'Student', 'Élève'],
  zu_umthengisi: ['Umthengisi', 'Trader', 'Commerçant'],
  zu_umthengi: ['Umthengi Ohlakaniphile', 'Clever shopper', 'Acheteur malin'],
  zu_umpheki: ['Umpheki', 'Cook', 'Cuisinier'],
  zu_ingcweti: ['Ingcweti YesiZulu', 'Zulu expert', 'Expert du zoulou'],
  // Twi (notes/twi-plan.md; native review)
  tw_ohoho: ['Ɔhɔhoɔ', 'Visitor', 'Visiteur'],
  tw_kuromba: ['Kurom Ba', 'Child of the town', 'Enfant de la ville'],
  tw_onipapa: ['Onipa Pa', 'Good person', 'Personne de bien'],
  tw_sukuuni: ['Sukuuni', 'Student', 'Élève'],
  tw_odwadini: ['Odwadini', 'Trader', 'Commerçant'],
  tw_kejetiaba: ['Kejetia Ba', 'Child of Kejetia market', 'Enfant du marché de Kejetia'],
  tw_aduannoafo: ['Aduannoafoɔ', 'Cook', 'Cuisinier'],
  tw_nimdefo: ['Twi Kasa Nimdefoɔ', 'Twi expert', 'Expert du twi'],
  // Lingala (notes/lingala-plan.md; native review)
  ln_mopaya: ['Mopaya', 'Guest', 'Invité'],
  ln_mwanamboka: ['Mwana Mboka', 'Child of the town', 'Enfant de la ville'],
  ln_mwanamalamu: ['Mwana Malamu', 'Good child', 'Bon enfant'],
  ln_moyekoli: ['Moyekoli', 'Student', 'Élève'],
  ln_moteki: ['Moteki', 'Seller', 'Vendeur'],
  ln_mwanazando: ['Mwana Zando', 'Child of the market', 'Enfant du marché'],
  ln_molambi: ['Molambi', 'Cook', 'Cuisinier'],
  ln_nkolo: ['Nkolo ya Lingala', 'Master of Lingala', 'Maître du lingala'],
  // Shona (notes/shona-plan.md; native review)
  sn_muenzi: ['Muenzi', 'Guest', 'Invité'],
  sn_mwanawemusha: ['Mwana wemusha', 'Child of the village', 'Enfant du village'],
  sn_mwanaakanaka: ['Mwana akanaka', 'Good child', 'Bon enfant'],
  sn_mudzidzi: ['Mudzidzi', 'Student', 'Élève'],
  sn_mutengesi: ['Mutengesi', 'Seller', 'Vendeur'],
  sn_mwanawemusika: ['Mwana wemusika', 'Child of the market', 'Enfant du marché'],
  sn_mubiki: ['Mubiki', 'Cook', 'Cuisinier'],
  sn_nyanzvi: ['Nyanzvi yeChiShona', 'Shona expert', 'Expert du shona'],
  // Chichewa (notes/chichewa-plan.md; native review)
  ny_mlendo: ['Mlendo', 'Guest', 'Invité'],
  ny_mwanawamudzi: ['Mwana wa mudzi', 'Child of the village', 'Enfant du village'],
  ny_mwanawabwino: ['Mwana wabwino', 'Good child', 'Bon enfant'],
  ny_wophunzira: ['Wophunzira', 'Student', 'Élève'],
  ny_wogulitsa: ['Wogulitsa', 'Seller', 'Vendeur'],
  ny_mwanawamsika: ['Mwana wa msika', 'Child of the market', 'Enfant du marché'],
  ny_wophika: ['Wophika', 'Cook', 'Cuisinier'],
  ny_katswiri: ['Katswiri wa Chichewa', 'Chichewa expert', 'Expert du chichewa'],
  // Wolof (notes/wolof-plan.md; native review)
  wo_gan: ['Gan', 'Guest', 'Invité'],
  wo_doomugox: ['Doomu gox', 'Child of the neighbourhood', 'Enfant du quartier'],
  wo_doomjubaax: ['Doom ju baax', 'Good child', 'Bon enfant'],
  wo_ndongo: ['Ndongo', 'Pupil', 'Élève'],
  wo_jaaykat: ['Jaaykat', 'Seller', 'Vendeur'],
  wo_doomumarse: ['Doomu marse', 'Child of the market', 'Enfant du marché'],
  wo_toggkat: ['Toggkat', 'Cook', 'Cuisinier'],
  wo_xaran: ['Xarañ ci Wolof', 'Wolof expert', 'Expert du wolof'],
  // Somali (notes/somali-plan.md; native review)
  so_marti: ['Marti', 'Guest', 'Invité'],
  so_ilmahamagaalada: ['Ilmaha Magaalada', 'Child of the town', 'Enfant de la ville'],
  so_ilmoedebleh: ['Ilmo edeb leh', 'Polite child', 'Enfant poli'],
  so_arday: ['Arday wanaagsan', 'Good student', 'Bon élève'],
  so_ganacsi: ['Ganacsi', 'Trader', 'Commerçant'],
  so_ilmahasuuqa: ['Ilmaha suuqa', 'Child of the market', 'Enfant du marché'],
  so_cuntokaris: ['Cunto karis', 'Cook', 'Cuisinier'],
  so_aqoonyahan: ['Aqoonyahan Af Soomaali', 'Somali scholar', 'Savant du somali'],
  // Mooré (notes/moore-plan.md; the boss lines of each stage; native review)
  mo_saana: ['Sãana', 'Guest', 'Invité'],
  mo_tengbiiga: ['Tẽng biiga', 'Child of the town', 'Enfant de la ville'],
  mo_biigsongo: ['Biig sõngo', 'Good child', 'Bon enfant'],
  mo_karenbisongo: ['Karen-bi-sõngo', 'Good student', 'Bon élève'],
  mo_leebsongo: ['Lɛɛb sõngo', 'Good trader', 'Bon commerçant'],
  mo_raagbiiga: ['Raag biiga', 'Child of the market', 'Enfant du marché'],
  mo_dugda: ['Dʋgre mita', 'Cook', 'Cuisinier'],
  mo_moorbangda: ['Moor bãngda', 'Scholar of Mooré', 'Savant du mooré'],
  // Amharic (notes/amharic-plan.md; the boss lines of each stage; native review)
  am_engida: ['እንግዳ', 'Guest', 'Invité'],
  am_sefer: ['የሰፈር ልጅ', 'Child of the neighbourhood', 'Enfant du quartier'],
  am_chewa: ['ጨዋ ልጅ', 'Well-mannered child', 'Enfant bien élevé'],
  am_temari: ['ጎበዝ ተማሪ', 'Clever student', 'Élève doué'],
  am_negade: ['ጎበዝ ነጋዴ', 'Clever trader', 'Commerçant doué'],
  am_gebeya: ['የገበያ ልጅ', 'Child of the market', 'Enfant du marché'],
  am_absay: ['አብሳይ', 'Cook', 'Cuisinier'],
  am_lik: ['የአማርኛ ሊቅ', 'Master of Amharic', "Maître de l'amharique"],
};
/** What the elder says when giving the title (shown on the lesson-complete screen). */
export const TITLE_LINE: Record<string, [string, string, string]> = {
  nwaobodo: ['Ị bụ nwa obodo!', 'You are a child of the village!', 'Tu es un enfant du village !'],
  ezigbonwa: ['Ị bụ ezigbo nwa!', 'You are a good child!', 'Tu es un bon enfant !'],
  nwaakwukwo: ['Ị bụ ezigbo nwa akwụkwọ!', 'You are a good student!', 'Tu es un bon élève !'],
  onyeahia: ['Ị bụ ezigbo onye ahịa!', 'You are a good trader!', 'Tu es un bon commerçant !'],
  okachamara: ['Ị bụ ọkachamara ahịa!', 'You are a market expert!', 'Tu es un expert du marché !'],
  osinri: ['Ị bụ ezigbo osi nri!', 'You are a real cook!', 'Tu es un vrai cuisinier !'],
  okaokwu: ['Ị bụ ọkà okwu Igbo!', 'You are a master of Igbo words!', 'Tu es un maître de la parole igbo !'],
  yo_omoilu: ['Ọmọ Ìlú ni ọ́!', 'You are a child of the town!', 'Tu es un enfant de la ville !'],
  yo_omoatata: ['Ọmọ àtàtà ni ọ́!', 'You are a fine child!', 'Tu es un enfant bien élevé !'],
  yo_akekoo: ['Akẹ́kọ̀ọ́ rere ni ọ́!', 'You are a good student!', 'Tu es un bon élève !'],
  yo_onisowo: ['Oníṣòwò ni ọ́!', 'You are a trader!', 'Tu es un commerçant !'],
  yo_omooja: ['Ọmọ ọjà gidi ni ọ́!', 'You are a real child of the market!', 'Tu es un vrai enfant du marché !'],
  yo_alase: ['Alásè ni ọ́!', 'You are a cook!', 'Tu es un cuisinier !'],
  yo_omooodua: ['Ọmọ Oòduà ni ọ́!', 'You are a true child of the Yoruba!', 'Tu es un vrai enfant des Yoruba !'],
  ha_dangari: ['Yanzu kai ɗan gari ne!', 'Now you are a child of the town!', 'Te voilà enfant de la ville !'],
  ha_maiyadabi: ['Kai mai ladabi ne!', 'You have good manners!', 'Tu es bien élevé !'],
  ha_dalibi: ['Kai ɗalibi nagari ne!', 'You are a good student!', 'Tu es un bon élève !'],
  ha_maiciniki: ['Kai mai ciniki ne!', 'You are a trader!', 'Tu es un commerçant !'],
  ha_dankasuwa: ['Kai ɗan kasuwa ne!', 'You are a child of the market!', 'Tu es un enfant du marché !'],
  ha_maigirki: ['Kai mai girki ne!', 'You are a cook!', 'Tu es un cuisinier !'],
  ha_sarkinmagana: ['Kai sarkin magana ne!', 'You are a master of words!', 'Tu es un maître de la parole !'],
  sw_mwenyeji: ['Sasa wewe ni mwenyeji!', 'Now you are a local!', "Te voilà enfant du pays !"],
  sw_mwenyeadabu: ['Wewe ni mwenye adabu!', 'You are polite!', 'Tu es poli !'],
  sw_mwanafunzi: ['Wewe ni mwanafunzi hodari!', 'You are a clever student!', 'Tu es un élève doué !'],
  sw_mfanyabiashara: ['Wewe ni mfanyabiashara!', 'You are a trader!', 'Tu es commerçant !'],
  sw_mwenyejisoko: ['Wewe ni mwenyeji wa soko!', 'You are a market local!', 'Tu es un habitué du marché !'],
  sw_mpishi: ['Wewe ni mpishi!', 'You are a cook!', 'Tu es cuisinier !'],
  sw_bingwa: ['Sasa wewe ni bingwa wa Kiswahili!', 'Now you are a Swahili champion!', 'Te voilà champion du swahili !'],
  zu_ilungu: ['Manje ungowomuzi!', 'Now you belong to the homestead!', 'Te voilà du foyer !'],
  zu_onenhlonipho: ['Unenhlonipho!', 'You are respectful!', 'Tu es respectueux !'],
  zu_umfundi: ['Ungumfundi ohlakaniphile!', 'You are a clever student!', 'Tu es un élève doué !'],
  zu_umthengisi: ['Ungumthengisi!', 'You are a trader!', 'Tu es commerçant !'],
  zu_umthengi: ['Ungumthengi ohlakaniphile!', 'You are a clever shopper!', 'Tu es un acheteur malin !'],
  zu_umpheki: ['Ungumpheki!', 'You are a cook!', 'Tu es cuisinier !'],
  zu_ingcweti: ['Manje uyingcweti yesiZulu!', 'Now you are a Zulu expert!', 'Te voilà expert du zoulou !'],
  tw_kuromba: ['Seesei woyɛ kurom ba!', 'Now you are a child of the town!', 'Te voilà enfant de la ville !'],
  tw_onipapa: ['Woyɛ onipa pa!', 'You are a good person!', 'Tu es une personne de bien !'],
  tw_sukuuni: ['Woyɛ sukuuni pa!', 'You are a good student!', 'Tu es un bon élève !'],
  tw_odwadini: ['Woyɛ odwadini!', 'You are a trader!', 'Tu es commerçant !'],
  tw_kejetiaba: ['Woyɛ Kejetia ba!', 'You are a child of Kejetia market!', 'Tu es un enfant du marché de Kejetia !'],
  tw_aduannoafo: ['Woyɛ aduannoafoɔ!', 'You are a cook!', 'Tu es cuisinier !'],
  tw_nimdefo: ['Seesei woyɛ Twi kasa nimdefoɔ!', 'Now you are a Twi expert!', 'Te voilà expert du twi !'],
  ln_mwanamboka: ['Sikoyo ozali mwana mboka!', 'Now you are a child of the town!', 'Te voilà enfant de la ville !'],
  ln_mwanamalamu: ['Ozali mwana malamu!', 'You are a good child!', 'Tu es un bon enfant !'],
  ln_moyekoli: ['Ozali moyekoli malamu!', 'You are a good student!', 'Tu es un bon élève !'],
  ln_moteki: ['Ozali moteki!', 'You are a seller!', 'Tu es vendeur !'],
  ln_mwanazando: ['Ozali mwana zando!', 'You are a child of the market!', 'Tu es un enfant du marché !'],
  ln_molambi: ['Ozali molambi!', 'You are a cook!', 'Tu es cuisinier !'],
  ln_nkolo: ['Sikoyo ozali nkolo ya Lingala!', 'Now you are a master of Lingala!', 'Te voilà maître du lingala !'],
  sn_mwanawemusha: ['Zvino wava mwana wemusha!', 'Now you are a child of the village!', 'Te voilà enfant du village !'],
  sn_mwanaakanaka: ['Uri mwana akanaka!', 'You are a good child!', 'Tu es un bon enfant !'],
  sn_mudzidzi: ['Uri mudzidzi akanaka!', 'You are a good student!', 'Tu es un bon élève !'],
  sn_mutengesi: ['Uri mutengesi!', 'You are a seller!', 'Tu es vendeur !'],
  sn_mwanawemusika: ['Uri mwana wemusika!', 'You are a child of the market!', 'Tu es un enfant du marché !'],
  sn_mubiki: ['Uri mubiki!', 'You are a cook!', 'Tu es cuisinier !'],
  sn_nyanzvi: ['Zvino wava nyanzvi yeChiShona!', 'Now you are a Shona expert!', 'Te voilà expert du shona !'],
  ny_mwanawamudzi: ['Tsopano ndinu mwana wa mudzi!', 'Now you are a child of the village!', 'Te voilà enfant du village !'],
  ny_mwanawabwino: ['Ndinu mwana wabwino!', 'You are a good child!', 'Tu es un bon enfant !'],
  ny_wophunzira: ['Ndinu wophunzira wabwino!', 'You are a good student!', 'Tu es un bon élève !'],
  ny_wogulitsa: ['Ndinu wogulitsa!', 'You are a seller!', 'Tu es vendeur !'],
  ny_mwanawamsika: ['Ndinu mwana wa msika!', 'You are a child of the market!', 'Tu es un enfant du marché !'],
  ny_wophika: ['Ndinu wophika!', 'You are a cook!', 'Tu es cuisinier !'],
  ny_katswiri: ['Tsopano ndinu katswiri wa Chichewa!', 'Now you are a Chichewa expert!', 'Te voilà expert du chichewa !'],
  wo_doomugox: ['Léegi doomu gox nga!', 'Now you are a child of the neighbourhood!', 'Te voilà enfant du quartier !'],
  wo_doomjubaax: ['Doom ju baax nga!', 'You are a good child!', 'Tu es un bon enfant !'],
  wo_ndongo: ['Ndongo ju baax nga!', 'You are a good pupil!', 'Tu es un bon élève !'],
  wo_jaaykat: ['Jaaykat nga!', 'You are a seller!', 'Tu es vendeur !'],
  wo_doomumarse: ['Doomu marse nga!', 'You are a child of the market!', 'Tu es un enfant du marché !'],
  wo_toggkat: ['Toggkat nga!', 'You are a cook!', 'Tu es cuisinier !'],
  wo_xaran: ['Léegi xarañ nga ci wolof!', 'Now you are a Wolof expert!', 'Te voilà expert du wolof !'],
  so_ilmahamagaalada: ['Aad u fiican! Ilmaha Magaalada baad tahay!', 'Very good! You are a child of the town!', 'Très bien ! Tu es un enfant de la ville !'],
  so_ilmoedebleh: ['Ilmo edeb leh baad tahay!', 'You are a polite child!', 'Tu es un enfant poli !'],
  so_arday: ['Arday wanaagsan baad tahay!', 'You are a good student!', 'Tu es un bon élève !'],
  so_ganacsi: ['Ganacsiga waad taqaannaa!', 'You know trade!', 'Tu connais le commerce !'],
  so_ilmahasuuqa: ['Ilmaha suuqa baad tahay!', 'You are a child of the market!', 'Tu es un enfant du marché !'],
  so_cuntokaris: ['Cunto karinta waad taqaannaa!', 'You know how to cook!', 'Tu sais cuisiner !'],
  so_aqoonyahan: ['Aqoonyahan Af Soomaali baad tahay!', 'You are a Somali scholar!', 'Tu es un savant du somali !'],
  mo_tengbiiga: ['Yaa sõama wʋsgo!', 'You are a child of the town!', 'Tu es un enfant de la ville !'],
  mo_biigsongo: ['Fo yaa biig sõngo!', 'You are a good child!', 'Tu es un bon enfant !'],
  mo_karenbisongo: ['Fo yaa karen-bi-sõngo!', 'You are a good student!', 'Tu es un bon élève !'],
  mo_leebsongo: ['Fo yaa lɛɛb sõngo!', 'You are a good trader!', 'Tu es un bon commerçant !'],
  mo_raagbiiga: ['Fo yaa raag biiga!', 'You are a child of the market!', 'Tu es un enfant du marché !'],
  mo_dugda: ['Fo mii dʋgre!', 'You know how to cook!', 'Tu sais cuisiner !'],
  mo_moorbangda: ['Masã fo yaa moor bãngda!', 'Now you are a scholar of Mooré!', 'Maintenant tu es un savant du mooré !'],
  am_sefer: ['ጎበዝ!', 'Well done, clever one!', 'Bravo, malin !'],
  am_chewa: ['ጨዋ ልጅ ነዎት!', 'You are a well-mannered child!', 'Tu es un enfant bien élevé !'],
  am_temari: ['ጎበዝ ተማሪ ነዎት!', 'You are a clever student!', 'Tu es un élève doué !'],
  am_negade: ['መሸጥ ያውቃሉ!', 'You know how to sell!', 'Tu sais vendre !'],
  am_gebeya: ['መንገዱን ያውቃሉ!', 'You know the way!', 'Tu connais le chemin !'],
  am_absay: ['ማብሰል ያውቃሉ!', 'You know how to cook!', 'Tu sais cuisiner !'],
  am_lik: ['አሁን የአማርኛ ሊቅ ነዎት!', 'Now you are a master of Amharic!', "Maintenant tu es un maître de l'amharique !"],
};
/** Each language's titles, lowest first (index 0 = the title everyone starts with). */
const LADDERS: Record<string, string[]> = {
  igbo: ['obia', 'nwaobodo', 'ezigbonwa', 'nwaakwukwo', 'onyeahia', 'okachamara', 'osinri', 'okaokwu'],
  yoruba: ['yo_alejo', 'yo_omoilu', 'yo_omoatata', 'yo_akekoo', 'yo_onisowo', 'yo_omooja', 'yo_alase', 'yo_omooodua'],
  hausa: ['ha_bako', 'ha_dangari', 'ha_maiyadabi', 'ha_dalibi', 'ha_maiciniki', 'ha_dankasuwa', 'ha_maigirki', 'ha_sarkinmagana'],
  zulu: ['zu_isivakashi', 'zu_ilungu', 'zu_onenhlonipho', 'zu_umfundi', 'zu_umthengisi', 'zu_umthengi', 'zu_umpheki', 'zu_ingcweti'],
  twi: ['tw_ohoho', 'tw_kuromba', 'tw_onipapa', 'tw_sukuuni', 'tw_odwadini', 'tw_kejetiaba', 'tw_aduannoafo', 'tw_nimdefo'],
  chichewa: ['ny_mlendo', 'ny_mwanawamudzi', 'ny_mwanawabwino', 'ny_wophunzira', 'ny_wogulitsa', 'ny_mwanawamsika', 'ny_wophika', 'ny_katswiri'],
  somali: ['so_marti', 'so_ilmahamagaalada', 'so_ilmoedebleh', 'so_arday', 'so_ganacsi', 'so_ilmahasuuqa', 'so_cuntokaris', 'so_aqoonyahan'],
  amharic: ['am_engida', 'am_sefer', 'am_chewa', 'am_temari', 'am_negade', 'am_gebeya', 'am_absay', 'am_lik'],
  moore: ['mo_saana', 'mo_tengbiiga', 'mo_biigsongo', 'mo_karenbisongo', 'mo_leebsongo', 'mo_raagbiiga', 'mo_dugda', 'mo_moorbangda'],
  wolof: ['wo_gan', 'wo_doomugox', 'wo_doomjubaax', 'wo_ndongo', 'wo_jaaykat', 'wo_doomumarse', 'wo_toggkat', 'wo_xaran'],
  shona: ['sn_muenzi', 'sn_mwanawemusha', 'sn_mwanaakanaka', 'sn_mudzidzi', 'sn_mutengesi', 'sn_mwanawemusika', 'sn_mubiki', 'sn_nyanzvi'],
  lingala: ['ln_mopaya', 'ln_mwanamboka', 'ln_mwanamalamu', 'ln_moyekoli', 'ln_moteki', 'ln_mwanazando', 'ln_molambi', 'ln_nkolo'],
  swahili: ['sw_mgeni', 'sw_mwenyeji', 'sw_mwenyeadabu', 'sw_mwanafunzi', 'sw_mfanyabiashara', 'sw_mwenyejisoko', 'sw_mpishi', 'sw_bingwa'],
};
export const titleLadder = (lang?: string) => LADDERS[lang ?? ''] ?? LADDERS.igbo;
export const currentTitle = (g: GameState, lang?: string) => {
  const l = titleLadder(lang);
  return [...l].reverse().find(t => g.titles.includes(t)) ?? l[0];
};
/** Titles given by a lesson itself (languages without a village cast): the test lesson of section 1 of each stage. */
const LESSON_TITLES: Record<string, Record<string, string>> = {
  yoruba: { 'yo-lesson-7': 'yo_omoilu', 'yo-k2a-7': 'yo_omoatata', 'yo-k3a-7': 'yo_akekoo', 'yo-k4a-7': 'yo_onisowo',
            'yo-k5a-7': 'yo_omooja', 'yo-k6a-7': 'yo_alase', 'yo-k7a-7': 'yo_omooodua' },
  hausa: { 'ha-lesson-7': 'ha_dangari', 'ha-k2a-7': 'ha_maiyadabi', 'ha-k3a-7': 'ha_dalibi', 'ha-k4a-7': 'ha_maiciniki', 'ha-k5a-7': 'ha_dankasuwa', 'ha-k6a-7': 'ha_maigirki', 'ha-k7a-7': 'ha_sarkinmagana' },
  zulu: { 'zu-lesson-7': 'zu_ilungu', 'zu-k2a-7': 'zu_onenhlonipho', 'zu-k3a-7': 'zu_umfundi', 'zu-k4a-7': 'zu_umthengisi', 'zu-k5a-7': 'zu_umthengi', 'zu-k6a-7': 'zu_umpheki', 'zu-k7a-7': 'zu_ingcweti' },
  twi: { 'tw-lesson-7': 'tw_kuromba', 'tw-k2a-7': 'tw_onipapa', 'tw-k3a-7': 'tw_sukuuni', 'tw-k4a-7': 'tw_odwadini', 'tw-k5a-7': 'tw_kejetiaba', 'tw-k6a-7': 'tw_aduannoafo', 'tw-k7a-7': 'tw_nimdefo' },
  chichewa: { 'ny-lesson-7': 'ny_mwanawamudzi', 'ny-k2a-7': 'ny_mwanawabwino', 'ny-k3a-7': 'ny_wophunzira', 'ny-k4a-7': 'ny_wogulitsa', 'ny-k5a-7': 'ny_mwanawamsika', 'ny-k6a-7': 'ny_wophika', 'ny-k7a-7': 'ny_katswiri' },
  somali: { 'so-lesson-7': 'so_ilmahamagaalada', 'so-k2a-7': 'so_ilmoedebleh', 'so-k3a-7': 'so_arday', 'so-k4a-7': 'so_ganacsi', 'so-k5a-7': 'so_ilmahasuuqa', 'so-k6a-7': 'so_cuntokaris', 'so-k7a-7': 'so_aqoonyahan' },
  amharic: { 'am-lesson-7': 'am_sefer', 'am-k2a-7': 'am_chewa', 'am-k3a-7': 'am_temari', 'am-k4a-7': 'am_negade', 'am-k5a-7': 'am_gebeya', 'am-k6a-7': 'am_absay', 'am-k7a-7': 'am_lik' },
  moore: { 'mo-lesson-7': 'mo_tengbiiga', 'mo-k2a-7': 'mo_biigsongo', 'mo-k3a-7': 'mo_karenbisongo', 'mo-k4a-7': 'mo_leebsongo', 'mo-k5a-7': 'mo_raagbiiga', 'mo-k6a-7': 'mo_dugda', 'mo-k7a-7': 'mo_moorbangda' },
  wolof: { 'wo-lesson-7': 'wo_doomugox', 'wo-k2a-7': 'wo_doomjubaax', 'wo-k3a-7': 'wo_ndongo', 'wo-k4a-7': 'wo_jaaykat', 'wo-k5a-7': 'wo_doomumarse', 'wo-k6a-7': 'wo_toggkat', 'wo-k7a-7': 'wo_xaran' },
  shona: { 'sn-lesson-7': 'sn_mwanawemusha', 'sn-k2a-7': 'sn_mwanaakanaka', 'sn-k3a-7': 'sn_mudzidzi', 'sn-k4a-7': 'sn_mutengesi', 'sn-k5a-7': 'sn_mwanawemusika', 'sn-k6a-7': 'sn_mubiki', 'sn-k7a-7': 'sn_nyanzvi' },
  lingala: { 'ln-lesson-7': 'ln_mwanamboka', 'ln-k2a-7': 'ln_mwanamalamu', 'ln-k3a-7': 'ln_moyekoli', 'ln-k4a-7': 'ln_moteki', 'ln-k5a-7': 'ln_mwanazando', 'ln-k6a-7': 'ln_molambi', 'ln-k7a-7': 'ln_nkolo' },
  swahili: { 'sw-lesson-7': 'sw_mwenyeji', 'sw-k2a-7': 'sw_mwenyeadabu', 'sw-k3a-7': 'sw_mwanafunzi', 'sw-k4a-7': 'sw_mfanyabiashara', 'sw-k5a-7': 'sw_mwenyejisoko', 'sw-k6a-7': 'sw_mpishi', 'sw-k7a-7': 'sw_bingwa' },
};
export const lessonTitle = (lang: string, lessonId: string): string | undefined => LESSON_TITLES[lang]?.[lessonId];

/** Open a finished lesson's chest once: returns the XP inside (0 if already opened). */
export function openChest(lang: string, lessonId: string): number {
  let xp = 0;
  updateGame(lang, g => { if (!g.chests.includes(lessonId)) { g.chests.push(lessonId); xp = 20; } });
  if (xp) earnEgo(EGO.chest, 'chest');
  return xp;
}

export function setLearnerName(lang: string, name: string) {
  const n = name.trim().slice(0, 24);
  if (n) updateGame(lang, g => { g.name = n; });
}

/** React hook: the game state, refreshed whenever it changes. */
export function useGame(lang: string | undefined): GameState {
  const [g, setG] = useState(() => loadGame(lang ?? 'none'));
  useEffect(() => {
    const on = () => setG(loadGame(lang ?? 'none'));
    on();
    window.addEventListener('afro-game', on);
    return () => window.removeEventListener('afro-game', on);
  }, [lang]);
  return g;
}
