// One LANGUAGE PACK per language with a built world (12/11, user: "lessons for other languages, Igbo as the
// blueprint"; Yoruba next, its own setting). Everything a scene, a guide or the village needs that is not lesson data:
// the art folder, the cast's names, number words, scene layouts (from each language's Blender scripts), body words.
// Lesson data (src/data/lessons/<lang>.ts) keeps the SAME shape for every language: act / talk / scene / place steps
// name roles (woman = the girl guide, ugo = the boy guide, elder, obinna = the dancer / drummer), not people, so a
// generator writes one format and the pack decides who that is. A component asks with useLangPack() (LessonScreen
// provides it) or packOf(lang).
import { createContext, useContext } from 'react';
import OBI from '../lessons/art/act_obi.json';
import FOOD from '../lessons/art/act_food.json';
import KITCHEN from '../lessons/art/act_kitchen.json';
import CLOTH from '../lessons/art/act_cloth.json';
import SHOP from '../lessons/art/act_shop.json';
import SCHOOL from '../lessons/art/act_school.json';
import ROAD from '../lessons/art/place_road.json';
import BALL from '../lessons/art/place_ball.json';
import YO_OBI from './art/yo_act_obi.json';
import YO_SCHOOL from './art/yo_act_school.json';
import YO_FOOD from './art/yo_act_food.json';
import YO_KITCHEN from './art/yo_act_kitchen.json';
import YO_SHOP from './art/yo_act_shop.json';
import YO_CLOTH from './art/yo_act_cloth.json';
import HA_OBI from './art/ha_act_obi.json';
import HA_SCHOOL from './art/ha_act_school.json';
import HA_FOOD from './art/ha_act_food.json';
import HA_KITCHEN from './art/ha_act_kitchen.json';
import HA_SHOP from './art/ha_act_shop.json';
import HA_CLOTH from './art/ha_act_cloth.json';
import SW_OBI from './art/sw_act_obi.json';
import SW_SCHOOL from './art/sw_act_school.json';
import SW_FOOD from './art/sw_act_food.json';
import SW_KITCHEN from './art/sw_act_kitchen.json';
import SW_SHOP from './art/sw_act_shop.json';
import SW_CLOTH from './art/sw_act_cloth.json';
import ZU_OBI from './art/zu_act_obi.json';
import ZU_SCHOOL from './art/zu_act_school.json';
import ZU_FOOD from './art/zu_act_food.json';
import ZU_KITCHEN from './art/zu_act_kitchen.json';
import ZU_SHOP from './art/zu_act_shop.json';
import ZU_CLOTH from './art/zu_act_cloth.json';
import TW_OBI from './art/tw_act_obi.json';
import TW_SCHOOL from './art/tw_act_school.json';
import TW_FOOD from './art/tw_act_food.json';
import TW_KITCHEN from './art/tw_act_kitchen.json';
import TW_SHOP from './art/tw_act_shop.json';
import TW_CLOTH from './art/tw_act_cloth.json';
import LN_OBI from './art/ln_act_obi.json';
import LN_SCHOOL from './art/ln_act_school.json';
import LN_FOOD from './art/ln_act_food.json';
import LN_KITCHEN from './art/ln_act_kitchen.json';
import LN_SHOP from './art/ln_act_shop.json';
import LN_CLOTH from './art/ln_act_cloth.json';
import SN_OBI from './art/sn_act_obi.json';
import SN_SCHOOL from './art/sn_act_school.json';
import SN_FOOD from './art/sn_act_food.json';
import SN_KITCHEN from './art/sn_act_kitchen.json';
import SN_SHOP from './art/sn_act_shop.json';
import SN_CLOTH from './art/sn_act_cloth.json';
import NY_OBI from './art/ny_act_obi.json';
import NY_SCHOOL from './art/ny_act_school.json';
import NY_FOOD from './art/ny_act_food.json';
import NY_KITCHEN from './art/ny_act_kitchen.json';
import NY_SHOP from './art/ny_act_shop.json';
import NY_CLOTH from './art/ny_act_cloth.json';
import WO_OBI from './art/wo_act_obi.json';
import WO_SCHOOL from './art/wo_act_school.json';
import WO_FOOD from './art/wo_act_food.json';
import WO_KITCHEN from './art/wo_act_kitchen.json';
import WO_SHOP from './art/wo_act_shop.json';
import WO_CLOTH from './art/wo_act_cloth.json';
import SO_OBI from './art/so_act_obi.json';
import SO_SCHOOL from './art/so_act_school.json';
import SO_FOOD from './art/so_act_food.json';
import SO_KITCHEN from './art/so_act_kitchen.json';
import SO_SHOP from './art/so_act_shop.json';
import SO_CLOTH from './art/so_act_cloth.json';
import MO_OBI from './art/mo_act_obi.json';
import MO_SCHOOL from './art/mo_act_school.json';
import MO_FOOD from './art/mo_act_food.json';
import MO_KITCHEN from './art/mo_act_kitchen.json';
import MO_SHOP from './art/mo_act_shop.json';
import MO_CLOTH from './art/mo_act_cloth.json';
import AM_OBI from './art/am_act_obi.json';
import AM_SCHOOL from './art/am_act_school.json';
import AM_FOOD from './art/am_act_food.json';
import AM_KITCHEN from './art/am_act_kitchen.json';
import AM_SHOP from './art/am_act_shop.json';
import AM_CLOTH from './art/am_act_cloth.json';

export type Role = 'woman' | 'ugo' | 'elder' | 'obinna';
export type SceneKey = 'obi' | 'food' | 'kitchen' | 'cloth' | 'shop' | 'school' | 'road' | 'ball';
type Two = [string, string];   // English, French

export interface LangPack {
  id: string;
  /** the language's own name, e.g. "Igbo" */
  name: string;
  /** art root: <art>/talk, /obi, /food, /kitchen, /cloth, /shop, /school, /place, /room, /backdrop, /items, /live, /village */
  art: string;
  /** who plays each role */
  cast: Record<Role, string>;
  /** the role that has no talk poses (its two backdrop dance frames stand in) */
  noPoses: Role[];
  /** a number in the language (counting steps, prices) */
  number: (n: number) => string;
  /** scene layouts written by the language's Blender scripts */
  scenes: Record<SceneKey, unknown>;
  /** scene picture alt texts */
  alt: Partial<Record<SceneKey, Two>>;
  /** body words (BodyScene): head, eye, nose, mouth, ear, hand, belly, leg */
  body: Record<string, string>;
  /** landmarks on the crossroads (PlaceScene road): name in the language + English + French */
  roadTags: Record<'ahead' | 'left' | 'right', [string, string, string]>;
  /** "Mba!" = no / wrong, said in live steps */
  no: string;
  /** "Ọ dị mma!" = well done */
  good: string;
  /** the classroom board: [the vowels, a greeting] */
  chalk: [string, string];
  /** "Daalụ!" = thank you (a host after you helped) */
  thanks: string;
  /** "Ee! Ọ dị mma!" = yes, that's right */
  yesGood: string;
  /** "Aha m bụ" = my name is (the profile card) */
  myName: string;
  /** money sign for the ₦10-note pay steps (default ₦) */
  cur?: string;
}

// ── Igbo (the blueprint) ─────────────────────────────────────────────────────────────────────────────────────────
/** Igbo numbers 1-10, for the counting steps. */
export const IGBO_NUM = ['otu', 'abụọ', 'atọ', 'anọ', 'ise', 'isii', 'asaa', 'asatọ', 'itoolu', 'iri'];
/** A number in Igbo: 1-10, then tens up to 100 (iri abụọ = 20, narị = 100). Other numbers: the digits. */
export function igboNumber(n: number): string {
  if (n >= 1 && n <= 10) return IGBO_NUM[n - 1];
  if (n === 100) return 'narị';
  if (n > 10 && n < 100 && n % 10 === 0) return `iri ${IGBO_NUM[n / 10 - 1]}`;
  if (n > 10 && n < 20) return `iri na ${IGBO_NUM[n - 11]}`;
  return String(n);
}

export const IGBO_PACK: LangPack = {
  id: 'igbo', name: 'Igbo', art: '/world/igbo',
  cast: { woman: 'Adaeze', ugo: 'Ugo', elder: 'Ichie Nnamdi', obinna: 'Obinna' },
  noPoses: ['obinna'],
  number: igboNumber,
  scenes: { obi: OBI, food: FOOD, kitchen: KITCHEN, cloth: CLOTH, shop: SHOP, school: SCHOOL, road: ROAD, ball: BALL },
  alt: {
    obi: ["The yard in front of the elder's Obi", "La cour devant l'Obi de l'ancien"],
    food: ['A food stall at the market', 'Un étal de nourriture au marché'],
    kitchen: ["Nne's kitchen (usekwu) with the fire", 'La cuisine de Nne (usekwu) avec le feu'],
    cloth: ['A cloth stall at Nkwọ market', 'Un étal de tissus au marché Nkwọ'],
    shop: ["Emeka's corner shop", "La boutique d'Emeka"],
  },
  body: { head: 'isi', eye: 'anya', nose: 'imi', mouth: 'ọnụ', ear: 'ntị', hand: 'aka', belly: 'afọ', leg: 'ụkwụ' },
  roadTags: { ahead: ['Ahịa', 'market', 'marché'], left: ['Ụlọ', 'home', 'maison'], right: ['Ụlọ akwụkwọ', 'school', 'école'] },
  chalk: ['a e i ị o ọ u ụ', 'Ndewo!'],
  no: 'Mba!', good: 'Ọ dị mma!', thanks: 'Daalụ!', yesGood: 'Ee! Ọ dị mma!', myName: 'Aha m bụ',
};

// ── Yoruba (12/11, notes/yoruba-plan.md; art/blender/yoruba_people.py + yoruba_scene.py) ─────────────────────────
// Numbers (art/YORUBA_RESEARCH.md): the forms used WITH things (iṣu méjì = two yams, náírà mẹ́wàá = ten naira), which
// is what the counting and price steps show. Counting aloud uses other forms (ọ̀kan, èjì, ẹ̀ta ...; stage 3).
// 11-14 add to ten (-lá), 15-19 take away from twenty (... dín lógún). NEEDS native review.
const YO_NUM: Record<number, string> = {
  1: 'kan', 2: 'méjì', 3: 'mẹ́ta', 4: 'mẹ́rin', 5: 'márùn-ún', 6: 'mẹ́fà', 7: 'méje', 8: 'mẹ́jọ', 9: 'mẹ́sàn-án', 10: 'mẹ́wàá',
  11: 'mọ́kànlá', 12: 'méjìlá', 13: 'mẹ́tàlá', 14: 'mẹ́rìnlá', 15: 'mẹ́ẹ̀ẹ́dógún', 16: 'mẹ́rìndínlógún', 17: 'mẹ́tàdínlógún',
  18: 'méjìdínlógún', 19: 'mọ́kàndínlógún', 20: 'ogún', 30: 'ọgbọ̀n', 40: 'ogójì', 50: 'àádọ́ta',
  60: 'ọgọ́ta', 70: 'àádọ́rin', 80: 'ọgọ́rin', 90: 'àádọ́rùn-ún', 100: 'ọgọ́rùn-ún',
};
export const yorubaNumber = (n: number) => YO_NUM[n] ?? String(n);

export const YORUBA_PACK: LangPack = {
  id: 'yoruba', name: 'Yorùbá', art: '/world/yoruba',
  cast: { woman: 'Bísí', ugo: 'Túndé', elder: 'Olóyè Àjàyí', obinna: 'Kúnlé' },
  noPoses: ['obinna'],
  number: yorubaNumber,
  // every scene is a Yoruba render of the Igbo layout (art/blender/yoruba_scene.py); the palace veranda plays the Obi
  scenes: { ...IGBO_PACK.scenes, obi: YO_OBI, school: YO_SCHOOL, food: YO_FOOD, kitchen: YO_KITCHEN, shop: YO_SHOP, cloth: YO_CLOTH },
  alt: {
    obi: ['The veranda of the Ààfin (the king\'s palace)', 'La véranda de l\'Ààfin (le palais du roi)'],
    food: ['A food stall (ìsọ̀ oúnjẹ) after school', 'Un étal de nourriture (ìsọ̀ oúnjẹ) après l\'école'],
    kitchen: ["Màámi's kitchen (ilé ìdáná) with the fire", 'La cuisine de Màámi (ilé ìdáná) avec le feu'],
    cloth: ['A cloth stall at the Ọjà market', 'Un étal de tissus au marché Ọjà'],
    shop: ["Ìyá Ṣọ́ọ̀bù's corner shop", "La boutique d'Ìyá Ṣọ́ọ̀bù"],
  },
  body: { head: 'orí', eye: 'ojú', nose: 'imú', mouth: 'ẹnu', ear: 'etí', hand: 'ọwọ́', belly: 'ikùn', leg: 'ẹsẹ̀' },
  roadTags: { ahead: ['Ọjà', 'market', 'marché'], left: ['Ilé', 'home', 'maison'], right: ['Ilé-ìwé', 'school', 'école'] },
  chalk: ['a e ẹ i o ọ u', 'Ẹ káàárọ̀!'],
  no: 'Rárá!', good: 'Ó dáa!', thanks: 'Ẹ ṣé!', yesGood: 'Bẹ́ẹ̀ ni! Ó dáa!', myName: 'Orúkọ mi ni',
};

// ── Hausa (12/11, notes/hausa-plan.md; art/blender/hausa_people.py + hausa_scene.py) ────────────────────────────
// Numbers (art/HAUSA_RESEARCH.md): 11-19 = goma sha ..., tens from Arabic (ashirin, talatin ...). NEEDS native review.
const HA_NUM = ['ɗaya', 'biyu', 'uku', 'huɗu', 'biyar', 'shida', 'bakwai', 'takwas', 'tara', 'goma'];
const HA_TENS: Record<number, string> = { 20: 'ashirin', 30: 'talatin', 40: "arba'in", 50: 'hamsin', 60: 'sittin', 70: "saba'in", 80: 'tamanin', 90: "casa'in", 100: 'ɗari' };
export function hausaNumber(n: number): string {
  if (n >= 1 && n <= 10) return HA_NUM[n - 1];
  if (n > 10 && n < 20) return `goma sha ${HA_NUM[n - 11]}`;
  return HA_TENS[n] ?? String(n);
}

export const HAUSA_PACK: LangPack = {
  id: 'hausa', name: 'Hausa', art: '/world/hausa',
  cast: { woman: 'Amina', ugo: 'Musa', elder: 'Malam Garba', obinna: 'Sani' },
  noPoses: ['obinna'],
  number: hausaNumber,
  // every scene is a Hausa render of the Igbo layout (art/blender/hausa_scene.py); the palace front plays the Obi
  scenes: { ...IGBO_PACK.scenes, obi: HA_OBI, school: HA_SCHOOL, food: HA_FOOD, kitchen: HA_KITCHEN, shop: HA_SHOP, cloth: HA_CLOTH },
  alt: {
    obi: ["The front of Gidan Sarki (the Emir's palace)", "Le devant du Gidan Sarki (le palais de l'émir)"],
    food: ['A food stall (rumfar abinci) after school', "Un étal de nourriture (rumfar abinci) après l'école"],
    kitchen: ["Inna's kitchen with the fire", "La cuisine d'Inna avec le feu"],
    cloth: ['A cloth stall at the Kasuwa', 'Un étal de tissus au Kasuwa'],
    shop: ["Mai Shago's corner shop", 'La boutique de Mai Shago'],
  },
  body: { head: 'kai', eye: 'ido', nose: 'hanci', mouth: 'baki', ear: 'kunne', hand: 'hannu', belly: 'ciki', leg: 'ƙafa' },
  roadTags: { ahead: ['Kasuwa', 'market', 'marché'], left: ['Gida', 'home', 'maison'], right: ['Makaranta', 'school', 'école'] },
  chalk: ['a e i o u', 'Sannu!'],
  no: "A'a!", good: 'Da kyau!', thanks: 'Na gode!', yesGood: 'Ee! Da kyau!', myName: 'Sunana',
};

const SW_NUM = ['moja', 'mbili', 'tatu', 'nne', 'tano', 'sita', 'saba', 'nane', 'tisa', 'kumi'];
const SW_TENS: Record<number, string> = { 20: 'ishirini', 30: 'thelathini', 40: 'arobaini', 50: 'hamsini', 60: 'sitini', 70: 'sabini', 80: 'themanini', 90: 'tisini', 100: 'mia moja' };
/** Swahili numbers in the form used with class 9/10 nouns (ndizi tatu, shilingi kumi, sahani mbili) */
export function swahiliNumber(n: number): string {
  if (n >= 1 && n <= 10) return SW_NUM[n - 1];
  if (n > 10 && n < 20) return `kumi na ${SW_NUM[n - 11]}`;
  return SW_TENS[n] ?? String(n);
}

export const SWAHILI_PACK: LangPack = {
  id: 'swahili', name: 'Swahili', art: '/world/swahili',
  cast: { woman: 'Zawadi', ugo: 'Juma', elder: 'Mzee Bakari', obinna: 'Hamisi' },
  noPoses: ['obinna'],
  number: swahiliNumber,
  // every scene is a Swahili render of the Igbo layout (art/blender/swahili_scene.py); the elder's house plays the Obi
  scenes: { ...IGBO_PACK.scenes, obi: SW_OBI, school: SW_SCHOOL, food: SW_FOOD, kitchen: SW_KITCHEN, shop: SW_SHOP, cloth: SW_CLOTH },
  alt: {
    obi: ["Mzee Bakari's house with the carved door", 'La maison de Mzee Bakari avec la porte sculptée'],
    food: ['A food stall (kibanda cha chakula) after school', "Un étal de nourriture (kibanda cha chakula) après l'école"],
    kitchen: ["Mama's kitchen with the fire", 'La cuisine de Mama avec le feu'],
    cloth: ['A kanga stall at the Sokoni', 'Un étal de kangas au Sokoni'],
    shop: ["Mama Rehema's duka", 'La boutique de Mama Rehema'],
  },
  body: { head: 'kichwa', eye: 'jicho', nose: 'pua', mouth: 'mdomo', ear: 'sikio', hand: 'mkono', belly: 'tumbo', leg: 'mguu' },
  roadTags: { ahead: ['Sokoni', 'market', 'marché'], left: ['Nyumbani', 'home', 'maison'], right: ['Shuleni', 'school', 'école'] },
  chalk: ['a e i o u', 'Jambo!'],
  no: 'Hapana!', good: 'Vizuri!', thanks: 'Asante!', yesGood: 'Ndiyo! Vizuri!', myName: 'Jina langu ni', cur: 'Sh ',
};

const ZU_NUM = ['kunye', 'kubili', 'kuthathu', 'kune', 'kuhlanu', 'isithupha', 'isikhombisa', 'isishiyagalombili', 'isishiyagalolunye', 'ishumi'];
const ZU_TEEN = ['nanye', 'nambili', 'nantathu', 'nane', 'nanhlanu', 'nesithupha', 'nesikhombisa', 'nesishiyagalombili', 'nesishiyagalolunye'];
const ZU_TENS: Record<number, string> = { 20: 'amashumi amabili', 30: 'amashumi amathathu', 40: 'amashumi amane', 50: 'amashumi amahlanu',
  60: 'amashumi ayisithupha', 70: 'amashumi ayisikhombisa', 80: 'amashumi ayisishiyagalombili', 90: 'amashumi ayisishiyagalolunye', 100: 'ikhulu' };
/** Zulu counting words (kunye, kubili ...; 11-19 = ishumi nanye ...). Numbers with nouns agree, and prices are often
 *  said in English: the lessons teach the counting forms (native review). */
export function zuluNumber(n: number): string {
  if (n >= 1 && n <= 10) return ZU_NUM[n - 1];
  if (n > 10 && n < 20) return `ishumi ${ZU_TEEN[n - 11]}`;
  return ZU_TENS[n] ?? String(n);
}

export const ZULU_PACK: LangPack = {
  id: 'zulu', name: 'Zulu', art: '/world/zulu',
  cast: { woman: 'Nomsa', ugo: 'Sipho', elder: 'Mkhulu Ndlovu', obinna: 'Themba' },
  noPoses: ['obinna'],
  number: zuluNumber,
  // every scene is a Zulu render of the Igbo layout (art/blender/zulu_scene.py); Mkhulu's rondavel plays the Obi
  scenes: { ...IGBO_PACK.scenes, obi: ZU_OBI, school: ZU_SCHOOL, food: ZU_FOOD, kitchen: ZU_KITCHEN, shop: ZU_SHOP, cloth: ZU_CLOTH },
  alt: {
    obi: ["Mkhulu Ndlovu's rondavel", 'La case ronde de Mkhulu Ndlovu'],
    food: ['A food stall after school', "Un étal de nourriture après l'école"],
    kitchen: ["Mama's kitchen hut with the fire", 'La case-cuisine de Mama avec le feu'],
    cloth: ['An isishweshwe cloth stall at the market', "Un étal de tissu isishweshwe au marché"],
    shop: ["Baba Dube's spaza shop", 'La boutique spaza de Baba Dube'],
  },
  body: { head: 'ikhanda', eye: 'iso', nose: 'ikhala', mouth: 'umlomo', ear: 'indlebe', hand: 'isandla', belly: 'isisu', leg: 'umlenze' },
  roadTags: { ahead: ['Emakethe', 'market', 'marché'], left: ['Ekhaya', 'home', 'maison'], right: ['Esikoleni', 'school', 'école'] },
  chalk: ['a e i o u', 'Sawubona!'],
  no: 'Cha!', good: 'Kuhle!', thanks: 'Ngiyabonga!', yesGood: 'Yebo! Kuhle!', myName: 'Igama lami ngu', cur: 'R ',
};

const TW_NUM = ['baako', 'mmienu', 'mmiɛnsa', 'ɛnan', 'enum', 'nsia', 'nson', 'nwɔtwe', 'nkron', 'du'];
const TW_TEEN = ['dubaako', 'dummienu', 'dummiɛnsa', 'dunan', 'dunum', 'dunsia', 'dunson', 'dunwɔtwe', 'dunkron'];
const TW_TENS: Record<number, string> = { 20: 'aduonu', 30: 'aduasa', 40: 'aduanan', 50: 'aduonum', 60: 'aduosia', 70: 'aduoson',
  80: 'aduowɔtwe', 90: 'aduokron', 100: 'ɔha' };
/** Twi (Asante) counting words: baako, mmienu ...; 11-19 = du + the unit (dubaako); 20 aduonu (native review) */
export function twiNumber(n: number): string {
  if (n >= 1 && n <= 10) return TW_NUM[n - 1];
  if (n > 10 && n < 20) return TW_TEEN[n - 11];
  return TW_TENS[n] ?? String(n);
}

export const TWI_PACK: LangPack = {
  id: 'twi', name: 'Twi', art: '/world/twi',
  cast: { woman: 'Ama', ugo: 'Kwabena', elder: 'Nana Owusu', obinna: 'Kofi' },
  noPoses: ['obinna'],
  number: twiNumber,
  // every scene is an Asante render of the Igbo layout (art/blender/twi_scene.py); Nana Owusu's palace veranda plays the Obi
  scenes: { ...IGBO_PACK.scenes, obi: TW_OBI, school: TW_SCHOOL, food: TW_FOOD, kitchen: TW_KITCHEN, shop: TW_SHOP, cloth: TW_CLOTH },
  alt: {
    obi: ["Nana Owusu's palace veranda with adinkra reliefs", 'La véranda du palais de Nana Owusu avec ses reliefs adinkra'],
    food: ['A food stall after school', "Un étal de nourriture après l'école"],
    kitchen: ["Maame's kitchen with the fire", 'La cuisine de Maame avec le feu'],
    cloth: ['A kente cloth stall at Kejetia market', 'Un étal de kente au marché de Kejetia'],
    shop: ["Maame Esi's kiosk", 'Le kiosque de Maame Esi'],
  },
  body: { head: 'ti', eye: 'ani', nose: 'hwene', mouth: 'ano', ear: 'aso', hand: 'nsa', belly: 'yafunu', leg: 'nan' },
  roadTags: { ahead: ['Dwam', 'market', 'marché'], left: ['Fie', 'home', 'maison'], right: ['Sukuu', 'school', 'école'] },
  chalk: ['a e ɛ i o ɔ u', 'Maakye!'],
  no: 'Daabi!', good: 'Ɛyɛ!', thanks: 'Medaase!', yesGood: 'Aane! Ɛyɛ!', myName: 'Me din de', cur: 'GH₵ ',
};

const LN_NUM = ['moko', 'mibale', 'misato', 'minei', 'mitano', 'motoba', 'nsambo', 'mwambe', 'libwa', 'zomi'];
const LN_TENS: Record<number, string> = { 20: 'ntuku mibale', 30: 'ntuku misato', 40: 'ntuku minei', 50: 'ntuku mitano', 60: 'ntuku motoba',
  70: 'ntuku nsambo', 80: 'ntuku mwambe', 90: 'ntuku libwa', 100: 'nkama' };
/** Lingala counting words: moko, mibale ...; 11-19 = zomi na + the unit (zomi na moko); 20 ntuku mibale (native review) */
export function lingalaNumber(n: number): string {
  if (n >= 1 && n <= 10) return LN_NUM[n - 1];
  if (n > 10 && n < 20) return `zomi na ${LN_NUM[n - 11]}`;
  return LN_TENS[n] ?? String(n);
}

export const LINGALA_PACK: LangPack = {
  id: 'lingala', name: 'Lingala', art: '/world/lingala',
  cast: { woman: 'Esengo', ugo: 'Kiese', elder: 'Koko Ndombe', obinna: 'Fiston' },
  noPoses: ['obinna'],
  number: lingalaNumber,
  // every scene is a Kinshasa render of the Igbo layout (art/blender/lingala_scene.py); Koko Ndombe's veranda plays the Obi
  scenes: { ...IGBO_PACK.scenes, obi: LN_OBI, school: LN_SCHOOL, food: LN_FOOD, kitchen: LN_KITCHEN, shop: LN_SHOP, cloth: LN_CLOTH },
  alt: {
    obi: ["Koko Ndombe's veranda in the compound", 'La véranda de Koko Ndombe dans la parcelle'],
    food: ['A food stall after school', "Un étal de nourriture après l'école"],
    kitchen: ["Mama's kitchen with the fire", 'La cuisine de Mama avec le feu'],
    cloth: ['A liputa cloth stall at the big market', 'Un étal de pagnes au grand marché'],
    shop: ["Mama Nsimba's shop", 'La boutique de Mama Nsimba'],
  },
  body: { head: 'moto', eye: 'liso', nose: 'zolo', mouth: 'monoko', ear: 'litoi', hand: 'loboko', belly: 'libumu', leg: 'lokolo' },
  roadTags: { ahead: ['Zando', 'market', 'marché'], left: ['Ndako', 'home', 'maison'], right: ['Eteyelo', 'school', 'école'] },
  chalk: ['a e i o u', 'Mbote!'],
  no: 'Te!', good: 'Malamu!', thanks: 'Matondi!', yesGood: 'Iyo! Malamu!', myName: 'Kombo na ngai', cur: 'FC ',
};

const SN_NUM = ['potsi', 'piri', 'tatu', 'ina', 'shanu', 'tanhatu', 'nomwe', 'sere', 'pfumbamwe', 'gumi'];
const SN_TEENS = ['nerimwe', 'nembiri', 'nenhatu', 'nemana', 'neshanu', 'nenhanhatu', 'nenomwe', 'nesere', 'nepfumbamwe'];
const SN_TENS: Record<number, string> = { 20: 'makumi maviri', 30: 'makumi matatu', 40: 'makumi mana', 50: 'makumi mashanu',
  60: 'makumi matanhatu', 70: 'makumi manomwe', 80: 'makumi masere', 90: 'makumi mapfumbamwe', 100: 'zana' };
/** Shona counting words: potsi, piri ...; 11-19 = gumi ne + the unit (gumi nerimwe); 20 makumi maviri (native review) */
export function shonaNumber(n: number): string {
  if (n >= 1 && n <= 10) return SN_NUM[n - 1];
  if (n > 10 && n < 20) return `gumi ${SN_TEENS[n - 11]}`;
  return SN_TENS[n] ?? String(n);
}

export const SHONA_PACK: LangPack = {
  id: 'shona', name: 'Shona', art: '/world/shona',
  cast: { woman: 'Rufaro', ugo: 'Tinashe', elder: 'Sekuru Shumba', obinna: 'Farai' },
  noPoses: ['obinna'],
  number: shonaNumber,
  // every scene is a Zimbabwe render of the Igbo layout (art/blender/shona_scene.py); Sekuru Shumba's hut at the dare plays the Obi
  scenes: { ...IGBO_PACK.scenes, obi: SN_OBI, school: SN_SCHOOL, food: SN_FOOD, kitchen: SN_KITCHEN, shop: SN_SHOP, cloth: SN_CLOTH },
  alt: {
    obi: ["Sekuru Shumba's hut at the dare", 'La case de Sekuru Shumba au dare'],
    food: ['A food stall after school', "Un étal de nourriture après l'école"],
    kitchen: ["Amai's round kitchen hut with the fire", "La case-cuisine d'Amai avec le feu"],
    cloth: ['A zambia cloth stall at the big market', 'Un étal de pagnes zambia au grand marché'],
    shop: ["Mai Moyo's shop", 'La boutique de Mai Moyo'],
  },
  body: { head: 'musoro', eye: 'ziso', nose: 'mhino', mouth: 'muromo', ear: 'nzeve', hand: 'ruoko', belly: 'dumbu', leg: 'gumbo' },
  roadTags: { ahead: ['Musika', 'market', 'marché'], left: ['Kumba', 'home', 'maison'], right: ['Chikoro', 'school', 'école'] },
  chalk: ['a e i o u', 'Mhoro!'],
  no: 'Kwete!', good: 'Zvakanaka!', thanks: 'Tatenda!', yesGood: 'Hongu! Zvakanaka!', myName: 'Zita rangu ndi', cur: '$ ',
};

const NY_NUM = ['imodzi', 'ziwiri', 'zitatu', 'zinayi', 'zisanu', 'zisanu ndi imodzi', 'zisanu ndi ziwiri', 'zisanu ndi zitatu', 'zisanu ndi zinayi', 'khumi'];
const NY_TENS: Record<number, string> = { 20: 'makumi awiri', 30: 'makumi atatu', 40: 'makumi anayi', 50: 'makumi asanu', 100: 'zana' };
/** Chichewa counting words in the forms for things like mbatata / nthochi / mbale / ndalama: imodzi, ziwiri ...; 11-19 = khumi ndi + the unit; 20 makumi awiri (native review) */
export function chichewaNumber(n: number): string {
  if (n >= 1 && n <= 10) return NY_NUM[n - 1];
  if (n > 10 && n < 20) return `khumi ndi ${NY_NUM[n - 11]}`;
  return NY_TENS[n] ?? String(n);
}

export const CHICHEWA_PACK: LangPack = {
  id: 'chichewa', name: 'Chichewa', art: '/world/chichewa',
  cast: { woman: 'Chikondi', ugo: 'Kondwani', elder: 'Agogo Banda', obinna: 'Mphatso' },
  noPoses: ['obinna'],
  number: chichewaNumber,
  // every scene is a Malawi render of the Igbo layout (art/blender/chichewa_scene.py); Agogo Banda's house at the bwalo plays the Obi
  scenes: { ...IGBO_PACK.scenes, obi: NY_OBI, school: NY_SCHOOL, food: NY_FOOD, kitchen: NY_KITCHEN, shop: NY_SHOP, cloth: NY_CLOTH },
  alt: {
    obi: ["Agogo Banda's house at the bwalo", 'La maison d\'Agogo Banda au bwalo'],
    food: ['A food stall after school', "Un étal de nourriture après l'école"],
    kitchen: ["Mayi's kitchen with the fire", 'La cuisine de Mayi avec le feu'],
    cloth: ['A chitenje cloth stall at the big market', 'Un étal de pagnes chitenje au grand marché'],
    shop: ["Mayi Phiri's shop", 'La boutique de Mayi Phiri'],
  },
  body: { head: 'mutu', eye: 'diso', nose: 'mphuno', mouth: 'pakamwa', ear: 'khutu', hand: 'dzanja', belly: 'mimba', leg: 'mwendo' },
  roadTags: { ahead: ['Msika', 'market', 'marché'], left: ['Kunyumba', 'home', 'maison'], right: ['Sukulu', 'school', 'école'] },
  chalk: ['a e i o u', 'Moni!'],
  no: 'Ayi!', good: 'Zabwino!', thanks: 'Zikomo!', yesGood: 'Inde! Zabwino!', myName: 'Dzina langa ndi', cur: 'K ',
};

const WO_NUM = ['benn', 'ñaar', 'ñett', 'ñeent', 'juróom', 'juróom benn', 'juróom ñaar', 'juróom ñett', 'juróom ñeent', 'fukk'];
const WO_TENS: Record<number, string> = { 20: 'ñaar fukk', 30: 'fanweer', 40: 'ñeent fukk', 50: 'juróom fukk', 100: 'téeméer' };
/** Wolof counting words: benn, ñaar ...; 11-19 = fukk ak + the unit; 20 ñaar fukk, 30 fanweer (native review) */
export function wolofNumber(n: number): string {
  if (n >= 1 && n <= 10) return WO_NUM[n - 1];
  if (n > 10 && n < 20) return `fukk ak ${WO_NUM[n - 11]}`;
  return WO_TENS[n] ?? String(n);
}

export const WOLOF_PACK: LangPack = {
  id: 'wolof', name: 'Wolof', art: '/world/wolof',
  cast: { woman: 'Awa', ugo: 'Moodu', elder: 'Maam Ndiaye', obinna: 'Mbaye' },
  noPoses: ['obinna'],
  number: wolofNumber,
  // every scene is a Senegal render of the Igbo layout (art/blender/wolof_scene.py); Maam Ndiaye's house front plays the Obi
  scenes: { ...IGBO_PACK.scenes, obi: WO_OBI, school: WO_SCHOOL, food: WO_FOOD, kitchen: WO_KITCHEN, shop: WO_SHOP, cloth: WO_CLOTH },
  alt: {
    obi: ["Maam Ndiaye's house", 'La maison de Maam Ndiaye'],
    food: ['A food stall after school', "Un étal de nourriture après l'école"],
    kitchen: ["Yaay's kitchen with the fire", 'La cuisine de Yaay avec le feu'],
    cloth: ['A wax-print stall at Sandaga market', 'Un étal de wax au marché Sandaga'],
    shop: ["Baay Samba's shop", 'La boutique de Baay Samba'],
  },
  body: { head: 'bopp', eye: 'bët', nose: 'bakkan', mouth: 'gémmiñ', ear: 'nopp', hand: 'loxo', belly: 'biir', leg: 'tànk' },
  roadTags: { ahead: ['Marse', 'market', 'marché'], left: ['Kër', 'home', 'maison'], right: ['Lekkool', 'school', 'école'] },
  chalk: ['a e ë i o u', 'Salaam aleekum!'],
  no: 'Déedéet!', good: 'Baax na!', thanks: 'Jërëjëf!', yesGood: 'Waaw! Baax na!', myName: 'Maa ngi tudd', cur: 'F ',
};

const SO_NUM = ['kow', 'laba', 'saddex', 'afar', 'shan', 'lix', 'toddoba', 'siddeed', 'sagaal', 'toban'];
const SO_TENS: Record<number, string> = { 20: 'labaatan', 30: 'soddon', 40: 'afartan', 50: 'konton', 100: 'boqol' };
/** Somali counting words: kow, laba ...; 11-19 = the unit + iyo toban (and ten); 20 labaatan, 30 soddon (native review) */
export function somaliNumber(n: number): string {
  if (n >= 1 && n <= 10) return SO_NUM[n - 1];
  if (n > 10 && n < 20) return `${SO_NUM[n - 11]} iyo toban`;
  return SO_TENS[n] ?? String(n);
}

export const SOMALI_PACK: LangPack = {
  id: 'somali', name: 'Somali', art: '/world/somali',
  cast: { woman: 'Hodan', ugo: 'Cabdi', elder: 'Awoowe Nuur', obinna: 'Xasan' },
  noPoses: ['obinna'],
  number: somaliNumber,
  // every scene is a Somali coast-town render of the Igbo layout (art/blender/somali_scene.py); Awoowe Nuur's house front plays the Obi
  scenes: { ...IGBO_PACK.scenes, obi: SO_OBI, school: SO_SCHOOL, food: SO_FOOD, kitchen: SO_KITCHEN, shop: SO_SHOP, cloth: SO_CLOTH },
  alt: {
    obi: ["Awoowe Nuur's house", "La maison d'Awoowe Nuur"],
    food: ['A food stall after school', "Un étal de nourriture après l'école"],
    kitchen: ["Hooyo's kitchen with the fire", 'La cuisine de Hooyo avec le feu'],
    cloth: ['A cloth stall at the big market', 'Un étal de tissus au grand marché'],
    shop: ["Eedo Sahra's shop", "La boutique d'Eedo Sahra"],
  },
  body: { head: 'madax', eye: 'il', nose: 'san', mouth: 'af', ear: 'dheg', hand: 'gacan', belly: 'calool', leg: 'lug' },
  roadTags: { ahead: ['Suuq', 'market', 'marché'], left: ['Guri', 'home', 'maison'], right: ['Dugsi', 'school', 'école'] },
  chalk: ['a e i o u', 'Assalaamu calaykum!'],
  no: 'Maya!', good: 'Waa fiican!', thanks: 'Mahadsanid!', yesGood: 'Haa! Waa fiican!', myName: 'Magacaygu waa', cur: 'Sh. ',
};

const MO_NUM = ['yembre', 'yiibu', 'tãabo', 'naase', 'nu', 'yoobe', 'yopoe', 'nii', 'wae', 'piiga'];
const MO_MONEY: Record<number, string> = { 50: 'piiga', 100: 'pisi', 150: 'pis-tã', 200: 'pis-naase', 250: 'pis-nu' };
/** Mooré counting words: yembre, yiibu ...; 11-19 = piig la a + the unit; 20 pisi. Money is counted in 5-franc pieces,
 *  so 50 F = piiga (ten pieces), 100 F = pisi, 150 F = pis-tã ... (SIL dictionary; native review) */
export function mooreNumber(n: number): string {
  if (n >= 1 && n <= 10) return MO_NUM[n - 1];
  if (n > 10 && n < 20) return `piig la a ${MO_NUM[n - 11]}`;
  if (n === 20) return 'pisi';
  return MO_MONEY[n] ?? String(n);
}

export const MOORE_PACK: LangPack = {
  id: 'moore', name: 'Mooré', art: '/world/moore',
  cast: { woman: 'Rasmata', ugo: 'Noaga', elder: 'Yaaba Kulga', obinna: 'Tibo' },
  noPoses: ['obinna'],
  number: mooreNumber,
  // every scene is a Mossi-town render of the Igbo layout (art/blender/moore_scene.py); Yaaba Kulga's courtyard plays the Obi
  scenes: { ...IGBO_PACK.scenes, obi: MO_OBI, school: MO_SCHOOL, food: MO_FOOD, kitchen: MO_KITCHEN, shop: MO_SHOP, cloth: MO_CLOTH },
  alt: {
    obi: ["Yaaba Kulga's courtyard", 'La cour de Yaaba Kulga'],
    food: ['A food stall after school', "Un étal de nourriture après l'école"],
    kitchen: ["Ma's kitchen with the fire", 'La cuisine de Ma avec le feu'],
    cloth: ['A cloth stall at the big market', 'Un étal de tissus au grand marché'],
    shop: ["Salif's shop", 'La boutique de Salif'],
  },
  body: { head: 'zugu', eye: 'nifu', nose: 'yõore', mouth: 'noore', ear: 'tʋbre', hand: 'nugu', belly: 'pʋga', leg: 'naoore' },
  roadTags: { ahead: ['Raaga', 'market', 'marché'], left: ['Yiri', 'home', 'maison'], right: ['Lekolle', 'school', 'école'] },
  chalk: ['a e ɛ i ɩ o u ʋ', 'Ne y yibeoogo!'],
  no: 'Ayo!', good: 'Yaa sõama!', thanks: 'Barka!', yesGood: 'N-ye! Yaa sõama!', myName: 'Mam yʋʋr la a', cur: 'CFA ',
};

const AM_NUM = ['አንድ', 'ሁለት', 'ሦስት', 'አራት', 'አምስት', 'ስድስት', 'ሰባት', 'ስምንት', 'ዘጠኝ', 'አስር'];
const AM_TENS: Record<number, string> = { 20: 'ሃያ', 30: 'ሰላሳ', 40: 'አርባ', 50: 'ሃምሳ' };
/** Amharic counting words: አንድ, ሁለት ...; 11-19 = አስራ + the unit; 20 ሃያ, 30 ሰላሳ ... (prices in birr by tens; native review) */
export function amharicNumber(n: number): string {
  if (n >= 1 && n <= 10) return AM_NUM[n - 1];
  if (n > 10 && n < 20) return `አስራ ${AM_NUM[n - 11]}`;
  return AM_TENS[n] ?? String(n);
}

export const AMHARIC_PACK: LangPack = {
  id: 'amharic', name: 'Amharic', art: '/world/amharic',
  cast: { woman: 'Meron', ugo: 'Dawit', elder: 'Gash Tesfaye', obinna: 'Yonas' },
  noPoses: ['obinna'],
  number: amharicNumber,
  // every scene is an Ethiopian highland-town render of the Igbo layout (art/blender/amharic_scene.py); Gash Tesfaye's compound plays the Obi
  scenes: { ...IGBO_PACK.scenes, obi: AM_OBI, school: AM_SCHOOL, food: AM_FOOD, kitchen: AM_KITCHEN, shop: AM_SHOP, cloth: AM_CLOTH },
  alt: {
    obi: ["Gash Tesfaye's compound", 'La cour de Gash Tesfaye'],
    food: ['A food stall after school', "Un étal de nourriture après l'école"],
    kitchen: ["Emama's kitchen with the fire", "La cuisine d'Emama avec le feu"],
    cloth: ['A cloth stall at Merkato', 'Un étal de tissus à Merkato'],
    shop: ["Weyzero Almaz's shop", 'La boutique de Weyzero Almaz'],
  },
  body: { head: 'ራስ', eye: 'ዓይን', nose: 'አፍንጫ', mouth: 'አፍ', ear: 'ጆሮ', hand: 'እጅ', belly: 'ሆድ', leg: 'እግር' },
  roadTags: { ahead: ['ገበያ', 'market', 'marché'], left: ['ቤት', 'home', 'maison'], right: ['ትምህርት ቤት', 'school', 'école'] },
  chalk: ['ሀ ለ ሐ መ ሠ ረ ሰ', 'እንደምን አደሩ!'],
  no: 'አይ!', good: 'ጎበዝ!', thanks: 'አመሰግናለሁ!', yesGood: 'አዎ! ጎበዝ!', myName: 'ስሜ', cur: 'ብር ',
};

const PACKS: Record<string, LangPack> = { igbo: IGBO_PACK, yoruba: YORUBA_PACK, hausa: HAUSA_PACK, swahili: SWAHILI_PACK, zulu: ZULU_PACK, twi: TWI_PACK, lingala: LINGALA_PACK, shona: SHONA_PACK, chichewa: CHICHEWA_PACK, wolof: WOLOF_PACK, somali: SOMALI_PACK, moore: MOORE_PACK, amharic: AMHARIC_PACK };

/** the pack of a language, or null when it has no world yet (plain lessons only) */
export const packOf = (lang?: string | null): LangPack | null => (lang ? PACKS[lang] ?? null : null);
export const hasPack = (lang?: string | null) => !!packOf(lang);

const Ctx = createContext<LangPack>(IGBO_PACK);
export const LangPackProvider = Ctx.Provider;
/** the pack of the lesson being played (Igbo when nothing provides one, as before) */
export const useLangPack = () => useContext(Ctx);
