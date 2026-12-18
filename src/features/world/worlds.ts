// ── Afroslang worlds ──────────────────────────────────────────────────────────
// Each language gets its own illustrated neighbourhood. A place = one stage of
// the curriculum: walk there, meet the person, do that stage's lessons.
// Data only (no drawing) so new languages, real artwork and, later, synced
// accounts can plug in without touching the scene code.
//
// Coordinates live in the scene's 1000 × 640 viewBox. `road` is the walking
// route in order; each place stands on one road point (`roadIndex`).
//
// Local-language names and lines below still need a native speaker's check.

import igboArt from './art/igbo.json';
import yorubaArt from './art/yoruba.json';
import hausaArt from './art/hausa.json';
import swahiliArt from './art/swahili.json';
import zuluArt from './art/zulu.json';
import twiArt from './art/twi.json';
import lingalaArt from './art/lingala.json';
import shonaArt from './art/shona.json';
import chichewaArt from './art/chichewa.json';
import wolofArt from './art/wolof.json';
import somaliArt from './art/somali.json';
import mooreArt from './art/moore.json';
import amharicArt from './art/amharic.json';

export type PlaceKind = 'square' | 'obi' | 'compound' | 'shop' | 'market' | 'kitchen' | 'festival';

export interface PlaceDef {
  id: string;
  stageIndex: number;          // 0-based stage of the curriculum
  kind: PlaceKind;             // which placeholder building to draw
  roadIndex: number;           // where the character stands
  localName: string;           // name in the language being learnt
  name: string;                // English
  nameFr: string;              // French
  host: string;                // who you meet there
  hostFr: string;
  line: string;                // what they say, in the language being learnt
  lineEn: string;
  lineFr: string;
  sections?: Array<{ title: string; titleFr: string }>;   // the stage's sections, in order (subtitle under the place name)
}

// Rendered artwork (Blender, art/blender/<lang>_village.py). Positions are in
// the 1000 × 640 viewBox; the script writes them together with the pictures.
export interface WorldArt {
  ground: string;
  personScale: number;
  road: number[][];
  places: Record<string, {
    roadIndex: number;
    top: number;
    img: { href: string; x: number; y: number; w: number; h: number };
    hosts: { x: number; y: number; look: string; flip: boolean }[];
  }>;
}

export interface WorldDef {
  languageId: string;
  title: string;
  titleFr: string;
  road: [number, number][];
  places: PlaceDef[];
  art?: WorldArt;
}

/** Use rendered art: its road and stand points replace the hand-placed ones. */
function withArt(world: WorldDef, art: WorldArt): WorldDef {
  return {
    ...world,
    art,
    road: art.road.map(p => [p[0], p[1]] as [number, number]),
    places: world.places.map(p => ({ ...p, roadIndex: art.places[p.id]?.roadIndex ?? p.roadIndex })),
  };
}

const IGBO_WORLD: WorldDef = {
  languageId: 'igbo',
  title: 'Your neighbourhood',
  titleFr: 'Ton quartier',
  road: [
    [70, 610],              // 0 edge of town
    [175, 555],             // 1 village square
    [265, 520],
    [345, 488],             // 3 obi
    [455, 530],
    [565, 540],             // 5 family compound
    [700, 520],
    [815, 475],             // 7 corner shop
    [800, 395],
    [640, 368],             // 9 market
    [500, 352],
    [365, 318],             // 11 kitchen
    [420, 250],
    [600, 232],
    [790, 222],             // 14 festival ground
  ],
  places: [
    {
      id: 'ig-square', stageIndex: 0, kind: 'square', roadIndex: 1,
      localName: 'Ama Obodo', name: 'Village Square', nameFr: 'Place du village',
      host: 'Chidi, by the big tree', hostFr: 'Chidi, sous le grand arbre',
      line: 'Ndewo! Kedụ?', lineEn: 'Hello! How are you?', lineFr: 'Bonjour ! Comment vas-tu ?',
      sections: [{ title: "Greetings & Introductions", titleFr: "Salutations et présentations" }, { title: "Greetings through the day", titleFr: "Les salutations de la journée" }, { title: "Formal and everyday", titleFr: "Poli et familier" }],
    },
    {
      id: 'ig-obi', stageIndex: 1, kind: 'obi', roadIndex: 3,
      localName: 'Obi', name: "The Elder's Obi", nameFr: "L'Obi de l'aîné",
      host: 'Nna Okeke, the elder', hostFr: "Nna Okeke, l'aîné",
      line: 'Nnọọ, nwa m.', lineEn: 'Welcome, my child.', lineFr: 'Bienvenue, mon enfant.',
      sections: [{ title: "Polite & Formal Speech", titleFr: "Politesse et formules" }, { title: "Questions and answers", titleFr: "Questions et réponses" }, { title: "Wise words (proverbs)", titleFr: "Paroles sages (proverbes)" }],
    },
    {
      id: 'ig-compound', stageIndex: 2, kind: 'compound', roadIndex: 5,
      localName: 'Ụlọ akwụkwọ na Ahịa', name: 'School and Market', nameFr: "L'école et le marché",
      host: 'The teacher, the food stall, then the kitchen', hostFr: "L'enseignante, l'étal, puis la cuisine",
      line: 'Bilie! Were akpa gị.', lineEn: 'Get up! Take your bag.', lineFr: 'Lève-toi ! Prends ton sac.',
      sections: [{ title: "School, Food & Family", titleFr: "École, nourriture et famille" }, { title: "In the classroom", titleFr: "En classe" }, { title: "Numbers 11-20 and age", titleFr: "Nombres 11-20 et âge" }],
    },
    {
      id: 'ig-shop', stageIndex: 3, kind: 'shop', roadIndex: 7,
      localName: 'Ụlọ ahịa', name: 'Corner Shop', nameFr: 'La boutique du coin',
      host: 'Emeka, the shopkeeper', hostFr: 'Emeka, le boutiquier',
      line: 'Gịnị ka ị chọrọ?', lineEn: 'What would you like?', lineFr: 'Que veux-tu ?',
      sections: [{ title: "Shopping, Colours & Prices", titleFr: "Achats, couleurs et prix" }, { title: "I want, I have", titleFr: "Je veux, j'ai" }, { title: "Describing things", titleFr: "Décrire les choses" }],
    },
    {
      id: 'ig-market', stageIndex: 4, kind: 'market', roadIndex: 9,
      localName: 'Ahịa Nkwọ', name: 'Nkwọ Market', nameFr: 'Le marché Nkwọ',
      host: 'Mama Ngozi at her stall', hostFr: 'Mama Ngozi à son étal',
      line: 'Ọ bụ ole?', lineEn: 'How much is it?', lineFr: 'Combien ça coûte ?',
      sections: [{ title: "Clothes, Market Days & the Body", titleFr: "Vêtements, jours de marché et corps" }, { title: "Health", titleFr: "La santé" }, { title: "Getting around", titleFr: "Se déplacer" }],
    },
    {
      id: 'ig-kitchen', stageIndex: 5, kind: 'kitchen', roadIndex: 11,
      localName: 'Usekwu', name: "Nne's Kitchen", nameFr: 'La cuisine de Nne',
      host: 'Nne, cooking ofe onugbu', hostFr: "Nne, qui prépare l'ofe onugbu",
      line: 'Bịa rie nri!', lineEn: 'Come and eat!', lineFr: 'Viens manger !',
      sections: [{ title: "Food & Daily Life", titleFr: "Nourriture et vie quotidienne" }, { title: "Daily routine", titleFr: "La routine" }, { title: "Around the house", titleFr: "À la maison" }],
    },
    {
      id: 'ig-festival', stageIndex: 6, kind: 'festival', roadIndex: 14,
      localName: 'Iri Ji', name: 'New Yam Festival', nameFr: "Fête de l'igname",
      host: 'The whole village', hostFr: 'Tout le village',
      line: 'Ndewo nụ! Ka anyị kparịta ụka.', lineEn: "Hello, everyone! Let's talk.", lineFr: 'Bonjour à tous ! Parlons.',
      sections: [{ title: "Music, Masquerades & Wishes", titleFr: "Musique, mascarades et vœux" }, { title: "Igbo names", titleFr: "Les prénoms igbo" }, { title: "Folk tales", titleFr: "Les contes" }],
    },
  ],
};

const WORLDS: Record<string, WorldDef> = {
  igbo: withArt(IGBO_WORLD, igboArt as WorldArt),
};

/** A language whose course is being built to the Igbo blueprint but has no village map yet (12/11): its stages still
 *  take their place names and sections from here. Yoruba: notes/yoruba-plan.md. Names need native review. */
type StagePlace = Pick<PlaceDef, 'stageIndex' | 'localName' | 'name' | 'nameFr' | 'sections'>;
const S = (title: string, titleFr: string) => ({ title, titleFr });
const STAGE_PLANS: Record<string, StagePlace[]> = {
  yoruba: [
    { stageIndex: 0, localName: 'Gbàgede ìlú', name: 'Town Square', nameFr: 'Place de la ville',
      sections: [S('Greetings & Introductions', 'Salutations et présentations'), S('Greetings through the day', 'Les salutations de la journée'), S('Respect: ẹ and ìwọ', 'Le respect : ẹ et ìwọ')] },
    { stageIndex: 1, localName: 'Ààfin Ọba', name: "The King's Palace", nameFr: 'Le palais du roi',
      sections: [S('At the palace', 'Au palais'), S('Questions and answers', 'Questions et réponses'), S('Òwe: proverbs', 'Òwe : les proverbes')] },
    { stageIndex: 2, localName: 'Ilé-ìwé àti ìsọ̀ oúnjẹ', name: 'School and Food Stall', nameFr: 'École et étal de nourriture',
      sections: [S('School, food and counting', 'École, nourriture et nombres'), S('In the classroom', 'En classe'), S('Numbers 11-20 and age', 'Les nombres de 11 à 20 et l\'âge')] },
    { stageIndex: 3, localName: 'Ṣọ́ọ̀bù', name: 'Corner Shop', nameFr: 'La boutique',
      sections: [S('Buying, colours and prices', 'Acheter, couleurs et prix'), S('I want, I have', 'Je veux, j\'ai'), S('Describing things', 'Décrire les choses')] },
    { stageIndex: 4, localName: 'Ọjà', name: 'The Market', nameFr: 'Le marché',
      sections: [S('Cloth, market days and the body', 'Tissus, jours de marché et le corps'), S('Health', 'La santé'), S('Getting around', 'Se déplacer')] },
    { stageIndex: 5, localName: 'Ilé ìdáná Màámi', name: "Màámi's Kitchen", nameFr: 'La cuisine de Màámi',
      sections: [S('Cooking and Yoruba food', 'Cuisine et plats yoruba'), S('Daily routine', 'La routine'), S('Around the house', 'Dans la maison')] },
    { stageIndex: 6, localName: 'Ọdún Egúngún', name: 'The Egúngún Festival', nameFr: 'La fête Egúngún',
      sections: [S('Drums, masquerades and wishes', 'Tambours, mascarades et vœux'), S('Yoruba names and oríkì', 'Prénoms yoruba et oríkì'), S('Àlọ́: folk tales', 'Àlọ́ : les contes')] },
  ],
  // Hausa (12/11, notes/hausa-plan.md): a walled Kano-style city
  hausa: [
    { stageIndex: 0, localName: 'Ƙofar gari', name: 'The City Gate', nameFr: 'La porte de la ville',
      sections: [S('Greetings & Introductions', 'Salutations et présentations'), S('Greetings through the day', 'Les salutations de la journée'), S('Respect: kai, ke and ku', 'Le respect : kai, ke et ku')] },
    { stageIndex: 1, localName: 'Gidan Sarki', name: "The Emir's Palace", nameFr: "Le palais de l'émir",
      sections: [S('At the palace', 'Au palais'), S('Questions and answers', 'Questions et réponses'), S('Karin magana: proverbs', 'Karin magana : les proverbes')] },
    { stageIndex: 2, localName: 'Makaranta da rumfar abinci', name: 'School and Food Stall', nameFr: 'École et étal de nourriture',
      sections: [S('School, food and counting', 'École, nourriture et nombres'), S('In the classroom', 'En classe'), S('Numbers 11-20 and age', "Les nombres de 11 à 20 et l'âge")] },
    { stageIndex: 3, localName: 'Shago', name: 'Corner Shop', nameFr: 'La boutique',
      sections: [S('Buying, colours and prices', 'Acheter, couleurs et prix'), S('I want, I have', "Je veux, j'ai"), S('Describing things', 'Décrire les choses')] },
    { stageIndex: 4, localName: 'Kasuwa', name: 'The Market', nameFr: 'Le marché',
      sections: [S('Cloth, market days and the body', 'Tissus, jours de marché et le corps'), S('Health', 'La santé'), S('Getting around', 'Se déplacer')] },
    { stageIndex: 5, localName: 'Ɗakin girki na Inna', name: "Inna's Kitchen", nameFr: "La cuisine d'Inna",
      sections: [S('Cooking and Hausa food', 'Cuisine et plats haoussa'), S('Daily routine', 'La routine'), S('Around the house', 'Dans la maison')] },
    { stageIndex: 6, localName: 'Hawan Sallah', name: 'The Durbar Festival', nameFr: 'La fête du Durbar',
      sections: [S('Horsemen, drums and wishes', 'Cavaliers, tambours et vœux'), S('Hausa names', 'Les prénoms haoussa'), S('Tatsuniya: folk tales', 'Tatsuniya : les contes')] },
  ],
  // Swahili (12/13, notes/swahili-plan.md): a Lamu-style coast town
  swahili: [
    { stageIndex: 0, localName: 'Barazani', name: 'The Baraza Benches', nameFr: 'Les bancs du baraza',
      sections: [S('Greetings & Introductions', 'Salutations et présentations'), S('Greetings through the day', 'Les salutations de la journée'), S('Respect: Shikamoo and Marahaba', 'Le respect : Shikamoo et Marahaba')] },
    { stageIndex: 1, localName: 'Nyumba ya Mzee', name: "The Elder's House", nameFr: "La maison de l'ancien",
      sections: [S("At the elder's house", "Chez l'ancien"), S('Questions and answers', 'Questions et réponses'), S('Methali: proverbs', 'Methali : les proverbes')] },
    { stageIndex: 2, localName: 'Shule na kibanda cha chakula', name: 'School and Food Stall', nameFr: 'École et étal de nourriture',
      sections: [S('School, food and counting', 'École, nourriture et nombres'), S('In the classroom', 'En classe'), S('Numbers 11-20 and age', "Les nombres de 11 à 20 et l'âge")] },
    { stageIndex: 3, localName: 'Duka la Mama Rehema', name: "Mama Rehema's Shop", nameFr: 'La boutique de Mama Rehema',
      sections: [S('Buying, colours and prices', 'Acheter, couleurs et prix'), S('I want, I have', "Je veux, j'ai"), S('Describing things', 'Décrire les choses')] },
    { stageIndex: 4, localName: 'Sokoni', name: 'The Market', nameFr: 'Le marché',
      sections: [S('Cloth, days of the week and the body', 'Tissus, jours de la semaine et le corps'), S('Health', 'La santé'), S('Getting around', 'Se déplacer')] },
    { stageIndex: 5, localName: 'Jikoni kwa Mama', name: "Mama's Kitchen", nameFr: 'La cuisine de Maman',
      sections: [S('Cooking and coast food', 'Cuisine et plats de la côte'), S('Daily routine', 'La routine'), S('Around the house', 'Dans la maison')] },
    { stageIndex: 6, localName: 'Sikukuu ya Lamu', name: 'The Lamu Festival', nameFr: 'Le festival de Lamu',
      sections: [S('Races, drums and wishes', 'Courses, tambours et vœux'), S('Swahili names', 'Les prénoms swahili'), S('Hadithi: folk tales', 'Hadithi : les contes')] },
  ],
  // Zulu (12/13, notes/zulu-plan.md): a KwaZulu-Natal homestead town
  zulu: [
    { stageIndex: 0, localName: 'Esigcawini', name: 'The Village Square', nameFr: 'La place du village',
      sections: [S('Greetings & Introductions', 'Salutations et présentations'), S('Greetings through the day', 'Les salutations de la journée'), S('Respect: Sanibonani and both hands', 'Le respect : Sanibonani et les deux mains')] },
    { stageIndex: 1, localName: 'Endlunkulu', name: 'The Great House', nameFr: 'La grande maison',
      sections: [S('At the great house', 'À la grande maison'), S('Questions and answers', 'Questions et réponses'), S('Izaga: proverbs', 'Izaga : les proverbes')] },
    { stageIndex: 2, localName: 'Isikole nesitolo sokudla', name: 'School and Food Stall', nameFr: 'École et étal de nourriture',
      sections: [S('School, food and counting', 'École, nourriture et nombres'), S('In the classroom', 'En classe'), S('Numbers 11-20 and age', "Les nombres de 11 à 20 et l'âge")] },
    { stageIndex: 3, localName: 'Isitolo sikaBaba Dube', name: "Baba Dube's Spaza", nameFr: 'Le spaza de Baba Dube',
      sections: [S('Buying, colours and prices', 'Acheter, couleurs et prix'), S('I want, I have', "Je veux, j'ai"), S('Describing things', 'Décrire les choses')] },
    { stageIndex: 4, localName: 'Emakethe', name: 'The Market', nameFr: 'Le marché',
      sections: [S('Cloth, days of the week and the body', 'Tissus, jours de la semaine et le corps'), S('Health', 'La santé'), S('Getting around', 'Se déplacer')] },
    { stageIndex: 5, localName: 'Ekhishini likaMama', name: "Mama's Kitchen", nameFr: 'La cuisine de Maman',
      sections: [S('Cooking and Zulu food', 'Cuisine et plats zoulous'), S('Daily routine', 'La routine'), S('Around the house', 'Dans la maison')] },
    { stageIndex: 6, localName: 'Umkhosi', name: 'Heritage Day', nameFr: 'La Journée du patrimoine',
      sections: [S('Drums, dance and wishes', 'Tambours, danse et vœux'), S('Zulu names', 'Les prénoms zoulous'), S('Izinganekwane: folk tales', 'Izinganekwane : les contes')] },
  ],  twi: [
    { stageIndex: 0, localName: 'Abɔnten', name: 'The Street', nameFr: 'La rue',
      sections: [S('Greetings & Introductions', 'Salutations et présentations'), S('Greetings through the day', 'Les salutations de la journée'), S('Respect: the right hand and elders', "Le respect : la main droite et les aînés")] },
    { stageIndex: 1, localName: 'Ahemfie', name: "The Chief's Palace", nameFr: 'Le palais du chef',
      sections: [S('At the palace', 'Au palais'), S('Questions and answers', 'Questions et réponses'), S('Mmebusɛm: proverbs', 'Mmebusɛm : les proverbes')] },
    { stageIndex: 2, localName: 'Sukuu ne aduane dwa', name: 'School and Food Stall', nameFr: 'École et étal de nourriture',
      sections: [S('School, food and counting', 'École, nourriture et nombres'), S('In the classroom', 'En classe'), S('Numbers 11-20 and age', "Les nombres de 11 à 20 et l'âge")] },
    { stageIndex: 3, localName: 'Maame Esi kiosk', name: "Maame Esi's Kiosk", nameFr: 'Le kiosque de Maame Esi',
      sections: [S('Buying, colours and prices', 'Acheter, couleurs et prix'), S('I want, I have', "Je veux, j'ai"), S('Describing things', 'Décrire les choses')] },
    { stageIndex: 4, localName: 'Kejetia', name: 'Kejetia Market', nameFr: 'Le marché de Kejetia',
      sections: [S('Cloth, day names and the body', 'Tissus, noms des jours et le corps'), S('Health', 'La santé'), S('Getting around', 'Se déplacer')] },
    { stageIndex: 5, localName: 'Gyaade', name: "Maame's Kitchen", nameFr: 'La cuisine de Maame',
      sections: [S('Cooking and Akan food', 'Cuisine et plats akan'), S('Daily routine', 'La routine'), S('Around the house', 'Dans la maison')] },
    { stageIndex: 6, localName: 'Akwasidae', name: 'Akwasidae Festival', nameFr: 'La fête Akwasidae',
      sections: [S('Drums, dance and wishes', 'Tambours, danse et vœux'), S('Akan names', 'Les noms akan'), S('Anansesɛm: Ananse stories', "Anansesɛm : les contes d'Ananse")] },
  ],  lingala: [
    { stageIndex: 0, localName: 'Balabala', name: 'The Street', nameFr: 'La rue',
      sections: [S('Greetings & Introductions', 'Salutations et présentations'), S('Greetings through the day', 'Les salutations de la journée'), S('Formal and everyday', 'Formel et familier')] },
    { stageIndex: 1, localName: 'Lopango ya Koko', name: "Koko's Compound", nameFr: 'La parcelle de Koko',
      sections: [S("At Koko's compound", 'Chez Koko'), S('Questions and answers', 'Questions et réponses'), S('Masese: sayings', 'Masese : les proverbes')] },
    { stageIndex: 2, localName: 'Eteyelo na wenze', name: 'School and Food Stall', nameFr: 'École et étal de nourriture',
      sections: [S('School, food and counting', 'École, nourriture et nombres'), S('In the classroom', 'En classe'), S('Numbers 11-20 and age', "Les nombres de 11 à 20 et l'âge")] },
    { stageIndex: 3, localName: 'Magazini ya Mama Nsimba', name: "Mama Nsimba's Shop", nameFr: 'La boutique de Mama Nsimba',
      sections: [S('Buying, colours and prices', 'Acheter, couleurs et prix'), S('I want, I have', "Je veux, j'ai"), S('Describing things', 'Décrire les choses')] },
    { stageIndex: 4, localName: 'Zando monene', name: 'The Big Market', nameFr: 'Le grand marché',
      sections: [S('Cloth, days of the week and the body', 'Tissus, jours de la semaine et le corps'), S('Health', 'La santé'), S('Getting around', 'Se déplacer')] },
    { stageIndex: 5, localName: 'Kuku ya Mama', name: "Mama's Kitchen", nameFr: 'La cuisine de Maman',
      sections: [S('Cooking and Congolese food', 'Cuisine et plats congolais'), S('Daily routine', 'La routine'), S('Around the house', 'Dans la maison')] },
    { stageIndex: 6, localName: 'Lipanda', name: 'Independence Day', nameFr: "La fête de l'Indépendance",
      sections: [S('Music, dance and wishes', 'Musique, danse et vœux'), S('Congolese names', 'Les prénoms congolais'), S('Masapo: folk tales', 'Masapo : les contes')] },
  ],  shona: [
    { stageIndex: 0, localName: 'Mumusha', name: 'The Village', nameFr: 'Le village',
      sections: [S('Greetings & Introductions', 'Salutations et présentations'), S('Greetings through the day', 'Les salutations de la journée'), S('Formal and everyday', 'Formel et familier')] },
    { stageIndex: 1, localName: 'Padare paSekuru', name: "Sekuru's Dare", nameFr: 'Le dare de Sekuru',
      sections: [S("At Sekuru's dare", 'Chez Sekuru'), S('Questions and answers', 'Questions et réponses'), S('Tsumo: proverbs', 'Tsumo : les proverbes')] },
    { stageIndex: 2, localName: 'Chikoro nechitoro', name: 'School and Food Stall', nameFr: 'École et étal de nourriture',
      sections: [S('School, food and counting', 'École, nourriture et nombres'), S('In the classroom', 'En classe'), S('Numbers 11-20 and age', "Les nombres de 11 à 20 et l'âge")] },
    { stageIndex: 3, localName: 'Chitoro chaMai Moyo', name: "Mai Moyo's Shop", nameFr: 'La boutique de Mai Moyo',
      sections: [S('Buying, colours and prices', 'Acheter, couleurs et prix'), S('I want, I have', "Je veux, j'ai"), S('Describing things', 'Décrire les choses')] },
    { stageIndex: 4, localName: 'Musika mukuru', name: 'The Big Market', nameFr: 'Le grand marché',
      sections: [S('Cloth, days of the week and the body', 'Tissus, jours de la semaine et le corps'), S('Health', 'La santé'), S('Getting around', 'Se déplacer')] },
    { stageIndex: 5, localName: 'Imba yekubikira yaAmai', name: "Amai's Kitchen Hut", nameFr: 'La cuisine de Amai',
      sections: [S('Cooking and Zimbabwean food', 'Cuisine et plats zimbabwéens'), S('Daily routine', 'La routine'), S('Around the house', 'Dans la maison')] },
    { stageIndex: 6, localName: 'Rusununguko', name: 'Independence Day', nameFr: "La fête de l'Indépendance",
      sections: [S('Music, dance and wishes', 'Musique, danse et vœux'), S('Shona names', 'Les prénoms shona'), S('Ngano: folk tales', 'Ngano : les contes')] },
  ],  chichewa: [
    { stageIndex: 0, localName: 'Pamudzi', name: 'The Village', nameFr: 'Le village',
      sections: [S('Greetings & Introductions', 'Salutations et présentations'), S('Greetings through the day', 'Les salutations de la journée'), S('Formal and everyday', 'Formel et familier')] },
    { stageIndex: 1, localName: 'Pabwalo pa Agogo', name: "Agogo's Bwalo", nameFr: "Le bwalo d'Agogo",
      sections: [S("At Agogo's bwalo", 'Chez Agogo'), S('Questions and answers', 'Questions et réponses'), S('Miyambi: proverbs', 'Miyambi : les proverbes')] },
    { stageIndex: 2, localName: 'Sukulu ndi msika', name: 'School and Food Stall', nameFr: 'École et étal de nourriture',
      sections: [S('School, food and counting', 'École, nourriture et nombres'), S('In the classroom', 'En classe'), S('Numbers 11-20 and age', "Les nombres de 11 à 20 et l'âge")] },
    { stageIndex: 3, localName: 'Sitolo ya Mayi Phiri', name: "Mayi Phiri's Shop", nameFr: 'La boutique de Mayi Phiri',
      sections: [S('Buying, colours and prices', 'Acheter, couleurs et prix'), S('I want, I have', "Je veux, j'ai"), S('Describing things', 'Décrire les choses')] },
    { stageIndex: 4, localName: 'Msika waukulu', name: 'The Big Market', nameFr: 'Le grand marché',
      sections: [S('Cloth, days of the week and the body', 'Tissus, jours de la semaine et le corps'), S('Health', 'La santé'), S('Getting around', 'Se déplacer')] },
    { stageIndex: 5, localName: 'Khitchini ya Amayi', name: "Amayi's Kitchen", nameFr: "La cuisine d'Amayi",
      sections: [S('Cooking and Malawian food', 'Cuisine et plats malawites'), S('Daily routine', 'La routine'), S('Around the house', 'Dans la maison')] },
    { stageIndex: 6, localName: 'Tsiku la Ufulu', name: 'Independence Day', nameFr: "La fête de l'Indépendance",
      sections: [S('Music, dance and wishes', 'Musique, danse et vœux'), S('Chichewa names', 'Les prénoms chichewa'), S('Nthano: folk tales', 'Nthano : les contes')] },
  ],
  somali: [
    { stageIndex: 0, localName: 'Fagaaraha', name: 'The Town Square', nameFr: 'La place de la ville',
      sections: [S('Greetings & Introductions', 'Salutations et présentations'), S('Greetings through the day', 'Les salutations de la journée'), S('Formal and everyday', 'Formel et familier')] },
    { stageIndex: 1, localName: 'Aqalka Awoowe Nuur', name: "Awoowe Nuur's House", nameFr: "La maison d'Awoowe Nuur",
      sections: [S("At Awoowe Nuur's", "Chez Awoowe Nuur"), S('Questions and answers', 'Questions et réponses'), S('Maahmaahyo: proverbs', 'Maahmaahyo : les proverbes')] },
    { stageIndex: 2, localName: 'Dugsiga iyo makhaayadda', name: 'School and Food Stall', nameFr: 'École et étal de nourriture',
      sections: [S('School, food and counting', 'École, nourriture et nombres'), S('In the classroom', 'En classe'), S('Numbers 11-20 and age', "Les nombres de 11 à 20 et l'âge")] },
    { stageIndex: 3, localName: 'Dukaanka Eedo Sahra', name: "Eedo Sahra's Shop", nameFr: "La boutique d'Eedo Sahra",
      sections: [S('Buying, colours and prices', 'Acheter, couleurs et prix'), S('I want, I have', "Je veux, j'ai"), S('Describing things', 'Décrire les choses')] },
    { stageIndex: 4, localName: 'Suuqa weyn', name: 'The Big Market', nameFr: 'Le grand marché',
      sections: [S('Cloth, days of the week and the body', 'Tissus, jours de la semaine et le corps'), S('Health', 'La santé'), S('Getting around', 'Se déplacer')] },
    { stageIndex: 5, localName: 'Jikada Hooyo', name: "Hooyo's Kitchen", nameFr: 'La cuisine de Hooyo',
      sections: [S('Cooking and Somali food', 'Cuisine et plats somaliens'), S('Daily routine', 'La routine'), S('Around the house', 'Dans la maison')] },
    { stageIndex: 6, localName: 'Xuska Xorriyadda', name: 'Independence Day', nameFr: "La fête de l'indépendance",
      sections: [S('The flag, dhaanto and wishes', 'Le drapeau, la dhaanto et les vœux'), S('Somali names', 'Les prénoms somaliens'), S('Sheeko: folk tales', 'Sheeko : les contes')] },
  ],
  amharic: [
    { stageIndex: 0, localName: 'አደባባይ', name: 'The Town Square', nameFr: 'La place de la ville',
      sections: [S('Greetings & Introductions', 'Salutations et présentations'), S('Greetings through the day', 'Les salutations de la journée'), S('Formal and everyday', 'Formel et familier')] },
    { stageIndex: 1, localName: 'የጋሽ ተስፋዬ ቤት', name: "Gash Tesfaye's House", nameFr: 'La maison de Gash Tesfaye',
      sections: [S('Welcome and the coffee ceremony', 'Bienvenue et la cérémonie du café'), S('Questions and answers', 'Questions et réponses'), S('Proverbs', 'Les proverbes')] },
    { stageIndex: 2, localName: 'ትምህርት ቤት', name: 'School and Food Stall', nameFr: 'École et étal de nourriture',
      sections: [S('School, food and counting', 'École, nourriture et nombres'), S('In the classroom', 'En classe'), S('Numbers 11-20 and age', "Les nombres de 11 à 20 et l'âge")] },
    { stageIndex: 3, localName: 'ሱቅ', name: "Weyzero Almaz's Shop", nameFr: 'La boutique de Weyzero Almaz',
      sections: [S('Buying, colours and prices', 'Acheter, couleurs et prix'), S('I want, I have', "Je veux, j'ai"), S('Describing things', 'Décrire les choses')] },
    { stageIndex: 4, localName: 'መርካቶ', name: 'Merkato Market', nameFr: 'Le marché de Merkato',
      sections: [S('Cloth, days of the week and the body', 'Tissus, jours de la semaine et le corps'), S('Health', 'La santé'), S('Getting around', 'Se déplacer')] },
    { stageIndex: 5, localName: 'ማድቤት', name: "Emama's Kitchen", nameFr: "La cuisine d'Emama",
      sections: [S('Cooking and Ethiopian food', 'Cuisine et plats éthiopiens'), S('Daily routine', 'La routine'), S('Around the house', 'Dans la maison')] },
    { stageIndex: 6, localName: 'መስቀል', name: 'The Meskel Feast', nameFr: 'La fête de Meskel',
      sections: [S('Demera, kebero and wishes', 'Demera, kebero et vœux'), S('Ethiopian names', 'Les prénoms éthiopiens'), S('ተረት: folk tales', 'ተረት : les contes')] },
  ],
  moore: [
    { stageIndex: 0, localName: 'Tẽn-sʋka', name: 'The Middle of Town', nameFr: 'Le centre de la ville',
      sections: [S('Greetings & Introductions', 'Salutations et présentations'), S('Greetings through the day', 'Les salutations de la journée'), S('Formal and everyday', 'Formel et familier')] },
    { stageIndex: 1, localName: 'Na-yiri', name: "The Chief's Courtyard", nameFr: 'La cour du chef',
      sections: [S("At the chief's courtyard", 'À la cour du chef'), S('Questions and answers', 'Questions et réponses'), S('Proverbs', 'Les proverbes')] },
    { stageIndex: 2, localName: 'Lekolle ne raaga', name: 'School and Food Stall', nameFr: 'École et étal de nourriture',
      sections: [S('School, food and counting', 'École, nourriture et nombres'), S('In the classroom', 'En classe'), S('Numbers 11-20 and age', "Les nombres de 11 à 20 et l'âge")] },
    { stageIndex: 3, localName: 'Salif bitga', name: "Salif's Shop", nameFr: 'La boutique de Salif',
      sections: [S('Buying, colours and prices', 'Acheter, couleurs et prix'), S('I want, I have', "Je veux, j'ai"), S('Describing things', 'Décrire les choses')] },
    { stageIndex: 4, localName: 'Raag-kãsenga', name: 'The Big Market', nameFr: 'Le grand marché',
      sections: [S('Cloth, days of the week and the body', 'Tissus, jours de la semaine et le corps'), S('Health', 'La santé'), S('Getting around', 'Se déplacer')] },
    { stageIndex: 5, localName: 'Ma sɛgl roogo', name: "Ma's Kitchen", nameFr: 'La cuisine de Ma',
      sections: [S('Cooking and Mossi food', 'Cuisine et plats mossi'), S('Daily routine', 'La routine'), S('Around the house', 'Dans la maison')] },
    { stageIndex: 6, localName: 'Kibsa', name: 'The Harvest Feast', nameFr: 'La fête des récoltes',
      sections: [S('Bendre, warba and wishes', 'Bendre, warba et vœux'), S('Mossi names', 'Les prénoms mossi'), S('Soalma: folk tales', 'Soalma : les contes')] },
  ],
  wolof: [
    { stageIndex: 0, localName: 'Sunu gox', name: 'Our Neighbourhood', nameFr: 'Notre quartier',
      sections: [S('Greetings & Introductions', 'Salutations et présentations'), S('Greetings through the day', 'Les salutations de la journée'), S('Formal and everyday', 'Formel et familier')] },
    { stageIndex: 1, localName: 'Kër Maam Ndiaye', name: "Maam Ndiaye's House", nameFr: 'La maison de Maam Ndiaye',
      sections: [S("At Maam Ndiaye's", 'Chez Maam Ndiaye'), S('Questions and answers', 'Questions et réponses'), S('Léebu: proverbs', 'Léebu : les proverbes')] },
    { stageIndex: 2, localName: 'Lekkool ak marse', name: 'School and Food Stall', nameFr: 'École et étal de nourriture',
      sections: [S('School, food and counting', 'École, nourriture et nombres'), S('In the classroom', 'En classe'), S('Numbers 11-20 and age', "Les nombres de 11 à 20 et l'âge")] },
    { stageIndex: 3, localName: 'Bitigu Baay Samba', name: "Baay Samba's Shop", nameFr: 'La boutique de Baay Samba',
      sections: [S('Buying, colours and prices', 'Acheter, couleurs et prix'), S('I want, I have', "Je veux, j'ai"), S('Describing things', 'Décrire les choses')] },
    { stageIndex: 4, localName: 'Marse Sàndaga', name: 'Sandaga Market', nameFr: 'Le marché Sandaga',
      sections: [S('Cloth, days of the week and the body', 'Tissus, jours de la semaine et le corps'), S('Health', 'La santé'), S('Getting around', 'Se déplacer')] },
    { stageIndex: 5, localName: 'Waañu Yaay', name: "Yaay's Kitchen", nameFr: 'La cuisine de Yaay',
      sections: [S('Cooking and Senegalese food', 'Cuisine et plats sénégalais'), S('Daily routine', 'La routine'), S('Around the house', 'Dans la maison')] },
    { stageIndex: 6, localName: 'Tabaski', name: 'Tabaski', nameFr: 'La Tabaski',
      sections: [S('The feast, sabar and wishes', 'La fête, le sabar et les vœux'), S('Wolof names', 'Les prénoms wolof'), S('Léeb: folk tales', 'Léeb : les contes')] },
  ],
};

/** The Yoruba town map (12/11, art/blender/yoruba_village.py): one place per stage, names + sections from STAGE_PLANS.
 *  Hosts and lines need native review. */
const YO_HOSTS: Array<Pick<PlaceDef, 'id' | 'kind' | 'host' | 'hostFr' | 'line' | 'lineEn' | 'lineFr'>> = [
  { id: 'yo-square', kind: 'square', host: 'Bísí, by the big tree', hostFr: 'Bísí, sous le grand arbre',
    line: 'Ẹ káàárọ̀! Báwo ni?', lineEn: 'Good morning! How are you?', lineFr: 'Bonjour ! Comment ça va ?' },
  { id: 'yo-palace', kind: 'obi', host: 'Olóyè Àjàyí at the palace', hostFr: 'Olóyè Àjàyí au palais',
    line: 'Ẹ káàbọ̀ sí Ààfin.', lineEn: 'Welcome to the palace.', lineFr: 'Bienvenue au palais.' },
  { id: 'yo-school', kind: 'compound', host: 'The teacher, the food stall, then the kitchen', hostFr: "L'enseignante, l'étal, puis la cuisine",
    line: 'Dìde! Gbé àpò rẹ.', lineEn: 'Get up! Take your bag.', lineFr: 'Lève-toi ! Prends ton sac.' },
  { id: 'yo-shop', kind: 'shop', host: 'Ìyá Ṣọ́ọ̀bù, the shopkeeper', hostFr: 'Ìyá Ṣọ́ọ̀bù, la boutiquière',
    line: 'Kí lo fẹ́ rà?', lineEn: 'What would you like to buy?', lineFr: 'Que veux-tu acheter ?' },
  { id: 'yo-market', kind: 'market', host: 'The sellers at the Ọjà', hostFr: "Les vendeuses de l'Ọjà",
    line: 'Èló ni?', lineEn: 'How much is it?', lineFr: 'Combien ça coûte ?' },
  { id: 'yo-kitchen', kind: 'kitchen', host: 'Màámi, cooking ẹ̀fọ́ rírò', hostFr: "Màámi, qui prépare l'ẹ̀fọ́ rírò",
    line: 'Wá jẹun!', lineEn: 'Come and eat!', lineFr: 'Viens manger !' },
  { id: 'yo-festival', kind: 'festival', host: 'The whole town', hostFr: 'Toute la ville',
    line: 'Ẹ kú ọdún o!', lineEn: 'Happy festival!', lineFr: 'Bonne fête !' },
];
WORLDS.yoruba = withArt({
  languageId: 'yoruba', title: 'Your town', titleFr: 'Ta ville',
  road: IGBO_WORLD.road,
  places: STAGE_PLANS.yoruba.map((st, i) => ({ ...st, ...YO_HOSTS[i], roadIndex: 0 })),
}, yorubaArt as WorldArt);

/** The Hausa city map (12/13, art/blender/hausa_village.py): Kano-style, one place per stage. Lines need native review. */
const HA_HOSTS: Array<Pick<PlaceDef, 'id' | 'kind' | 'host' | 'hostFr' | 'line' | 'lineEn' | 'lineFr'>> = [
  { id: 'ha-gate', kind: 'square', host: 'Amina, at the city gate', hostFr: 'Amina, à la porte de la ville',
    line: 'Ina kwana! Ina gajiya?', lineEn: 'Good morning! How is the tiredness?', lineFr: 'Bonjour ! Et la fatigue ?' },
  { id: 'ha-palace', kind: 'obi', host: 'Malam Garba at Gidan Sarki', hostFr: 'Malam Garba au Gidan Sarki',
    line: 'Barka da zuwa Gidan Sarki.', lineEn: "Welcome to the Emir's palace.", lineFr: "Bienvenue au palais de l'émir." },
  { id: 'ha-school', kind: 'compound', host: 'Malama, the food stall, then the kitchen', hostFr: "Malama, l'étal, puis la cuisine",
    line: 'Ku tashi! Ɗauki jaka.', lineEn: 'Stand up! Take your bag.', lineFr: 'Levez-vous ! Prends ton sac.' },
  { id: 'ha-shop', kind: 'shop', host: 'Mai Shago, the shopkeeper', hostFr: 'Mai Shago, le boutiquier',
    line: 'Me kuke so?', lineEn: 'What do you want?', lineFr: 'Que voulez-vous ?' },
  { id: 'ha-market', kind: 'market', host: 'The sellers at the Kasuwa', hostFr: 'Les vendeurs du Kasuwa',
    line: 'Nawa ne?', lineEn: 'How much is it?', lineFr: 'Combien ça coûte ?' },
  { id: 'ha-kitchen', kind: 'kitchen', host: 'Inna, cooking tuwo', hostFr: 'Inna, qui prépare le tuwo',
    line: 'Zo ka ci abinci!', lineEn: 'Come and eat!', lineFr: 'Viens manger !' },
  { id: 'ha-durbar', kind: 'festival', host: 'The whole city', hostFr: 'Toute la ville',
    line: 'Barka da Sallah!', lineEn: 'Happy Sallah!', lineFr: 'Bonne fête !' },
];
WORLDS.hausa = withArt({
  languageId: 'hausa', title: 'Your city', titleFr: 'Ta ville',
  road: IGBO_WORLD.road,
  places: STAGE_PLANS.hausa.map((st, i) => ({ ...st, ...HA_HOSTS[i], roadIndex: 0 })),
}, hausaArt as WorldArt);

/** The Swahili town map (12/13, art/blender/swahili_village.py): a Lamu-style coast town, one place per stage. Lines need native review. */
const SW_HOSTS: Array<Pick<PlaceDef, 'id' | 'kind' | 'host' | 'hostFr' | 'line' | 'lineEn' | 'lineFr'>> = [
  { id: 'sw-baraza', kind: 'square', host: 'Zawadi, on the baraza', hostFr: 'Zawadi, sur le baraza',
    line: 'Habari za asubuhi? Karibu!', lineEn: 'Good morning! Welcome!', lineFr: 'Bonjour ! Bienvenue !' },
  { id: 'sw-elder', kind: 'obi', host: 'Mzee Bakari at his door', hostFr: 'Mzee Bakari à sa porte',
    line: 'Karibu ndani, mwanangu.', lineEn: 'Come inside, my child.', lineFr: 'Entre, mon enfant.' },
  { id: 'sw-school', kind: 'compound', host: 'The school, the food stall, then the kitchen', hostFr: "L'école, l'étal, puis la cuisine",
    line: 'Simameni! Chukua mfuko.', lineEn: 'Stand up! Take your bag.', lineFr: 'Levez-vous ! Prends ton sac.' },
  { id: 'sw-shop', kind: 'shop', host: 'Mama Rehema, at her duka', hostFr: 'Mama Rehema, à sa boutique',
    line: 'Unataka nini?', lineEn: 'What do you want?', lineFr: 'Que veux-tu ?' },
  { id: 'sw-market', kind: 'market', host: 'The sellers at the soko', hostFr: 'Les vendeurs du marché',
    line: 'Bei gani?', lineEn: 'How much is it?', lineFr: 'Combien ça coûte ?' },
  { id: 'sw-kitchen', kind: 'kitchen', host: 'Mama, cooking pilau', hostFr: 'Maman, qui prépare le pilau',
    line: 'Karibu chakula!', lineEn: 'Come and eat!', lineFr: 'Viens manger !' },
  { id: 'sw-festival', kind: 'festival', host: 'The whole town', hostFr: 'Toute la ville',
    line: 'Sikukuu njema!', lineEn: 'Happy holiday!', lineFr: 'Bonne fête !' },
];
WORLDS.swahili = withArt({
  languageId: 'swahili', title: 'Your town', titleFr: 'Ta ville',
  road: IGBO_WORLD.road,
  places: STAGE_PLANS.swahili.map((st, i) => ({ ...st, ...SW_HOSTS[i], roadIndex: 0 })),
}, swahiliArt as WorldArt);

/** The Zulu town map (12/14, art/blender/zulu_village.py): a KwaZulu-Natal homestead town, one place per stage. Lines need native review. */
const ZU_HOSTS: Array<Pick<PlaceDef, 'id' | 'kind' | 'host' | 'hostFr' | 'line' | 'lineEn' | 'lineFr'>> = [
  { id: 'zu-square', kind: 'square', host: 'Nomsa, under the big tree', hostFr: 'Nomsa, sous le grand arbre',
    line: 'Sawubona! Unjani?', lineEn: 'Hello! How are you?', lineFr: 'Bonjour ! Comment vas-tu ?' },
  { id: 'zu-great', kind: 'obi', host: 'Mkhulu Ndlovu at the great house', hostFr: 'Mkhulu Ndlovu à la grande maison',
    line: 'Ngena, mntanami.', lineEn: 'Come in, my child.', lineFr: 'Entre, mon enfant.' },
  { id: 'zu-school', kind: 'compound', host: 'The school, the food stall, then the kitchen', hostFr: "L'école, l'étal, puis la cuisine",
    line: 'Sukumani! Thatha isikhwama sakho.', lineEn: 'Stand up! Take your bag.', lineFr: 'Levez-vous ! Prends ton sac.' },
  { id: 'zu-spaza', kind: 'shop', host: 'Baba Dube, at his spaza', hostFr: 'Baba Dube, à son spaza',
    line: 'Ufunani?', lineEn: 'What do you want?', lineFr: 'Que veux-tu ?' },
  { id: 'zu-market', kind: 'market', host: 'The sellers at the market', hostFr: 'Les vendeurs du marché',
    line: 'Malini?', lineEn: 'How much is it?', lineFr: 'Combien ça coûte ?' },
  { id: 'zu-kitchen', kind: 'kitchen', host: 'Mama, cooking uphuthu', hostFr: "Maman, qui prépare l'uphuthu",
    line: 'Woza udle!', lineEn: 'Come and eat!', lineFr: 'Viens manger !' },
  { id: 'zu-festival', kind: 'festival', host: 'The whole village', hostFr: 'Tout le village',
    line: 'Usuku olumnandi!', lineEn: 'Have a happy day!', lineFr: 'Bonne fête !' },
];
WORLDS.zulu = withArt({
  languageId: 'zulu', title: 'Your town', titleFr: 'Ta ville',
  road: IGBO_WORLD.road,
  places: STAGE_PLANS.zulu.map((st, i) => ({ ...st, ...ZU_HOSTS[i], roadIndex: 0 })),
}, zuluArt as WorldArt);

/** The Twi town map (12/14, art/blender/twi_village.py): an Asante town near Kumasi, one place per stage. Lines need native review. */
const TW_HOSTS: Array<Pick<PlaceDef, 'id' | 'kind' | 'host' | 'hostFr' | 'line' | 'lineEn' | 'lineFr'>> = [
  { id: 'tw-street', kind: 'square', host: 'Ama, under the odum tree', hostFr: "Ama, sous l'odum",
    line: 'Maakye! Wo ho te sɛn?', lineEn: 'Good morning! How are you?', lineFr: 'Bonjour ! Comment vas-tu ?' },
  { id: 'tw-palace', kind: 'obi', host: 'Nana Owusu at the palace', hostFr: 'Nana Owusu au palais',
    line: 'Akwaaba, me ba.', lineEn: 'Welcome, my child.', lineFr: 'Bienvenue, mon enfant.' },
  { id: 'tw-school', kind: 'compound', host: 'The school, the food stall, then the kitchen', hostFr: "L'école, l'étal, puis la cuisine",
    line: 'Mo nsɔre! Fa wo kotokuo.', lineEn: 'Stand up! Take your bag.', lineFr: 'Levez-vous ! Prends ton sac.' },
  { id: 'tw-kiosk', kind: 'shop', host: 'Maame Esi, at her kiosk', hostFr: 'Maame Esi, à son kiosque',
    line: 'Wopɛ dɛn?', lineEn: 'What do you want?', lineFr: 'Que veux-tu ?' },
  { id: 'tw-kejetia', kind: 'market', host: 'The sellers at Kejetia', hostFr: 'Les vendeurs de Kejetia',
    line: 'Ɛyɛ sɛn?', lineEn: 'How much is it?', lineFr: 'Combien ça coûte ?' },
  { id: 'tw-kitchen', kind: 'kitchen', host: 'Maame, pounding fufu', hostFr: 'Maame, qui pile le foufou',
    line: 'Bra bɛdidi!', lineEn: 'Come and eat!', lineFr: 'Viens manger !' },
  { id: 'tw-festival', kind: 'festival', host: 'The whole town', hostFr: 'Toute la ville',
    line: 'Afehyia pa!', lineEn: 'Happy festival!', lineFr: 'Bonne fête !' },
];
WORLDS.twi = withArt({
  languageId: 'twi', title: 'Your town', titleFr: 'Ta ville',
  road: IGBO_WORLD.road,
  places: STAGE_PLANS.twi.map((st, i) => ({ ...st, ...TW_HOSTS[i], roadIndex: 0 })),
}, twiArt as WorldArt);

/** The place (name + sections) of a stage: from the village map, or from the stage plan. */
export function stagePlace(languageId: string | undefined, stageIndex: number): StagePlace | null {
  return getWorld(languageId)?.places.find(p => p.stageIndex === stageIndex)
    ?? (languageId ? STAGE_PLANS[languageId]?.find(p => p.stageIndex === stageIndex) : undefined) ?? null;
}

export function getWorld(languageId?: string): WorldDef | null {
  return (languageId && WORLDS[languageId]) || null;
}

/** The Lingala town map (12/14, art/blender/lingala_village.py): a Kinshasa quarter, one place per stage. Lines need native review. */
const LN_HOSTS: Array<Pick<PlaceDef, 'id' | 'kind' | 'host' | 'hostFr' | 'line' | 'lineEn' | 'lineFr'>> = [
  { id: 'ln-street', kind: 'square', host: 'Esengo, under the mango tree', hostFr: 'Esengo, sous le manguier',
    line: 'Mbote! Sango nini?', lineEn: 'Hello! What news?', lineFr: 'Bonjour ! Quoi de neuf ?' },
  { id: 'ln-lopango', kind: 'obi', host: 'Koko Ndombe at his compound', hostFr: 'Koko Ndombe dans sa parcelle',
    line: 'Boyei malamu, mwana na ngai.', lineEn: 'Welcome, my child.', lineFr: 'Bienvenue, mon enfant.' },
  { id: 'ln-school', kind: 'compound', host: 'The school, the food stall, then the kitchen', hostFr: "L'école, l'étal, puis la cuisine",
    line: 'Botelema! Zwa saki na yo.', lineEn: 'Stand up! Take your bag.', lineFr: 'Levez-vous ! Prends ton sac.' },
  { id: 'ln-magazini', kind: 'shop', host: 'Mama Nsimba, at her shop', hostFr: 'Mama Nsimba, à sa boutique',
    line: 'Olingi nini?', lineEn: 'What do you want?', lineFr: 'Que veux-tu ?' },
  { id: 'ln-zando', kind: 'market', host: 'The sellers at the big market', hostFr: 'Les vendeuses du grand marché',
    line: 'Ntalo boni?', lineEn: 'How much is it?', lineFr: 'Combien ça coûte ?' },
  { id: 'ln-kitchen', kind: 'kitchen', host: 'Mama, pounding pondu', hostFr: 'Maman, qui pile le pondu',
    line: 'Yaka kolia!', lineEn: 'Come and eat!', lineFr: 'Viens manger !' },
  { id: 'ln-festival', kind: 'festival', host: 'The whole quarter', hostFr: 'Tout le quartier',
    line: 'Feti malamu!', lineEn: 'Happy festival!', lineFr: 'Bonne fête !' },
];
WORLDS.lingala = withArt({
  languageId: 'lingala', title: 'Your town', titleFr: 'Ta ville',
  road: IGBO_WORLD.road,
  places: STAGE_PLANS.lingala.map((st, i) => ({ ...st, ...LN_HOSTS[i], roadIndex: 0 })),
}, lingalaArt as WorldArt);

/** The Shona town map (12/14, art/blender/shona_village.py): a village near Masvingo, one place per stage. Lines need native review. */
const SN_HOSTS: Array<Pick<PlaceDef, 'id' | 'kind' | 'host' | 'hostFr' | 'line' | 'lineEn' | 'lineFr'>> = [
  { id: 'sn-musha', kind: 'square', host: 'Rufaro, under the big tree', hostFr: 'Rufaro, sous le grand arbre',
    line: 'Mhoro! Makadii?', lineEn: 'Hello! How are you?', lineFr: 'Bonjour ! Comment allez-vous ?' },
  { id: 'sn-dare', kind: 'obi', host: 'Sekuru Shumba at his dare', hostFr: 'Sekuru Shumba à son dare',
    line: 'Mauya, mwana wangu.', lineEn: 'Welcome, my child.', lineFr: 'Bienvenue, mon enfant.' },
  { id: 'sn-school', kind: 'compound', host: 'The school, the food stall, then the kitchen', hostFr: "L'école, l'étal, puis la cuisine",
    line: 'Simukai!', lineEn: 'Stand up!', lineFr: 'Levez-vous !' },
  { id: 'sn-chitoro', kind: 'shop', host: 'Mai Moyo, at her shop', hostFr: 'Mai Moyo, à sa boutique',
    line: 'Unoda chii?', lineEn: 'What do you want?', lineFr: 'Que veux-tu ?' },
  { id: 'sn-musika', kind: 'market', host: 'The sellers at the big market', hostFr: 'Les vendeuses du grand marché',
    line: 'Imarii?', lineEn: 'How much is it?', lineFr: 'Combien ça coûte ?' },
  { id: 'sn-kitchen', kind: 'kitchen', host: 'Amai, cooking sadza', hostFr: 'Amai, qui prépare le sadza',
    line: 'Huyai mudye!', lineEn: 'Come and eat!', lineFr: 'Venez manger !' },
  { id: 'sn-festival', kind: 'festival', host: 'The whole village', hostFr: 'Tout le village',
    line: 'Mutambo wakanaka!', lineEn: 'Happy festival!', lineFr: 'Bonne fête !' },
];
WORLDS.shona = withArt({
  languageId: 'shona', title: 'Your village', titleFr: 'Ton village',
  road: IGBO_WORLD.road,
  places: STAGE_PLANS.shona.map((st, i) => ({ ...st, ...SN_HOSTS[i], roadIndex: 0 })),
}, shonaArt as WorldArt);

/** The Chichewa town map (12/15, art/blender/chichewa_village.py): a lakeshore village near Salima, one place per stage. Lines need native review. */
const NY_HOSTS: Array<Pick<PlaceDef, 'id' | 'kind' | 'host' | 'hostFr' | 'line' | 'lineEn' | 'lineFr'>> = [
  { id: 'ny-mudzi', kind: 'square', host: 'Chikondi, under the baobab', hostFr: 'Chikondi, sous le baobab',
    line: 'Moni! Muli bwanji?', lineEn: 'Hello! How are you?', lineFr: 'Bonjour ! Comment allez-vous ?' },
  { id: 'ny-bwalo', kind: 'obi', host: 'Agogo Banda at his bwalo', hostFr: 'Agogo Banda à son bwalo',
    line: 'Takulandirani, mwana wanga.', lineEn: 'Welcome, my child.', lineFr: 'Bienvenue, mon enfant.' },
  { id: 'ny-school', kind: 'compound', host: 'The school, the food stall, then the kitchen', hostFr: "L'école, l'étal, puis la cuisine",
    line: 'Imirirani!', lineEn: 'Stand up!', lineFr: 'Levez-vous !' },
  { id: 'ny-sitolo', kind: 'shop', host: 'Mayi Phiri, at her shop', hostFr: 'Mayi Phiri, à sa boutique',
    line: 'Mukufuna chiyani?', lineEn: 'What do you want?', lineFr: 'Que voulez-vous ?' },
  { id: 'ny-msika', kind: 'market', host: 'The sellers at the big market', hostFr: 'Les vendeuses du grand marché',
    line: 'Ndi zingati?', lineEn: 'How much is it?', lineFr: 'Combien ça coûte ?' },
  { id: 'ny-kitchen', kind: 'kitchen', host: 'Amayi, cooking nsima', hostFr: 'Amayi, qui prépare la nsima',
    line: 'Bwerani tidye!', lineEn: 'Come and eat!', lineFr: 'Venez manger !' },
  { id: 'ny-festival', kind: 'festival', host: 'The whole village', hostFr: 'Tout le village',
    line: 'Phwando labwino!', lineEn: 'Happy festival!', lineFr: 'Bonne fête !' },
];
WORLDS.chichewa = withArt({
  languageId: 'chichewa', title: 'Your village', titleFr: 'Ton village',
  road: IGBO_WORLD.road,
  places: STAGE_PLANS.chichewa.map((st, i) => ({ ...st, ...NY_HOSTS[i], roadIndex: 0 })),
}, chichewaArt as WorldArt);

/** The Wolof town map (12/16, art/blender/wolof_village.py): a Dakar neighbourhood, one place per stage. Lines need native review. */
const WO_HOSTS: Array<Pick<PlaceDef, 'id' | 'kind' | 'host' | 'hostFr' | 'line' | 'lineEn' | 'lineFr'>> = [
  { id: 'wo-gox', kind: 'square', host: 'Awa, under the neem tree', hostFr: 'Awa, sous le neem',
    line: 'Salaam aleekum! Na nga def?', lineEn: 'Peace be with you! How are you?', lineFr: 'La paix soit sur toi ! Comment vas-tu ?' },
  { id: 'wo-ker', kind: 'obi', host: 'Maam Ndiaye at his house', hostFr: 'Maam Ndiaye chez lui',
    line: 'Dalal ak jàmm, sama doom.', lineEn: 'Welcome, my child.', lineFr: 'Bienvenue, mon enfant.' },
  { id: 'wo-school', kind: 'compound', host: 'The school, the food stall, then the kitchen', hostFr: "L'école, l'étal, puis la cuisine",
    line: 'Jógal!', lineEn: 'Stand up!', lineFr: 'Lève-toi !' },
  { id: 'wo-bitig', kind: 'shop', host: 'Baay Samba, at his shop', hostFr: 'Baay Samba, à sa boutique',
    line: 'Lan nga bëgg?', lineEn: 'What do you want?', lineFr: 'Que veux-tu ?' },
  { id: 'wo-sandaga', kind: 'market', host: 'The sellers at Sàndaga', hostFr: 'Les vendeuses de Sàndaga',
    line: 'Ñaata la?', lineEn: 'How much is it?', lineFr: 'Combien ça coûte ?' },
  { id: 'wo-kitchen', kind: 'kitchen', host: 'Yaay, cooking ceebu jën', hostFr: 'Yaay, qui prépare le ceebu jën',
    line: 'Kaay lekk!', lineEn: 'Come and eat!', lineFr: 'Viens manger !' },
  { id: 'wo-tabaski', kind: 'festival', host: 'The whole neighbourhood', hostFr: 'Tout le quartier',
    line: 'Dewenati!', lineEn: 'Happy feast!', lineFr: 'Bonne fête !' },
];
WORLDS.wolof = withArt({
  languageId: 'wolof', title: 'Your neighbourhood', titleFr: 'Ton quartier',
  road: IGBO_WORLD.road,
  places: STAGE_PLANS.wolof.map((st, i) => ({ ...st, ...WO_HOSTS[i], roadIndex: 0 })),
}, wolofArt as WorldArt);
/** The Somali town map (12/16, art/blender/somali_village.py): a Marka-style coast town, one place per stage. Lines need native review. */
const SO_HOSTS: Array<Pick<PlaceDef, 'id' | 'kind' | 'host' | 'hostFr' | 'line' | 'lineEn' | 'lineFr'>> = [
  { id: 'so-fagaare', kind: 'square', host: 'Hodan, under the acacia', hostFr: "Hodan, sous l'acacia",
    line: 'Assalaamu calaykum! Is ka warran?', lineEn: 'Peace be with you! How are you?', lineFr: 'La paix soit sur toi ! Comment vas-tu ?' },
  { id: 'so-aqal', kind: 'obi', host: 'Awoowe Nuur at his house', hostFr: 'Awoowe Nuur chez lui',
    line: 'Soo dhawoow!', lineEn: 'Welcome!', lineFr: 'Bienvenue !' },
  { id: 'so-dugsi', kind: 'compound', host: 'The school, the food stall, then the kitchen', hostFr: "L'école, l'étal, puis la cuisine",
    line: 'Kaalay wax cun!', lineEn: 'Come and eat!', lineFr: 'Viens manger !' },
  { id: 'so-dukaan', kind: 'shop', host: 'Eedo Sahra, at her shop', hostFr: 'Eedo Sahra, à sa boutique',
    line: 'Maxaad rabtaa?', lineEn: 'What do you want?', lineFr: 'Que veux-tu ?' },
  { id: 'so-suuq', kind: 'market', host: 'The sellers at Suuqa weyn', hostFr: 'Les vendeuses du grand marché',
    line: 'Waa imisa?', lineEn: 'How much is it?', lineFr: 'Combien ça coûte ?' },
  { id: 'so-jikada', kind: 'kitchen', host: 'Hooyo, making canjeero', hostFr: 'Hooyo, qui prépare le canjeero',
    line: 'Wax ma cuntay?', lineEn: 'Have you eaten?', lineFr: 'As-tu mangé ?' },
  { id: 'so-xorriyad', kind: 'festival', host: 'The whole town', hostFr: 'Toute la ville',
    line: 'Hambalyo!', lineEn: 'Congratulations!', lineFr: 'Félicitations !' },
];
WORLDS.somali = withArt({
  languageId: 'somali', title: 'Your town', titleFr: 'Ta ville',
  road: IGBO_WORLD.road,
  places: STAGE_PLANS.somali.map((st, i) => ({ ...st, ...SO_HOSTS[i], roadIndex: 0 })),
}, somaliArt as WorldArt);

/** The Mooré town map (12/17, art/blender/moore_village.py): a Mossi town near Ouagadougou, one place per stage. Lines need native review. */
const MO_HOSTS: Array<Pick<PlaceDef, 'id' | 'kind' | 'host' | 'hostFr' | 'line' | 'lineEn' | 'lineFr'>> = [
  { id: 'mo-tensuka', kind: 'square', host: 'Rasmata, under the baobab', hostFr: 'Rasmata, sous le baobab',
    line: 'Ne y yibeoogo! Laafɩ bee?', lineEn: 'Good morning! How are you?', lineFr: 'Bonjour ! Ça va ?' },
  { id: 'mo-nayiri', kind: 'obi', host: "Yaaba Kulga at the chief's courtyard", hostFr: 'Yaaba Kulga à la cour du chef',
    line: 'Ne y waoongo!', lineEn: 'Welcome!', lineFr: 'Bienvenue !' },
  { id: 'mo-lekolle', kind: 'compound', host: 'The school, the food stall, then the kitchen', hostFr: "L'école, l'étal, puis la cuisine",
    line: 'Wa tɩ d rɩ!', lineEn: "Let's eat!", lineFr: 'Mangeons !' },
  { id: 'mo-bitga', kind: 'shop', host: 'Salif, at his shop', hostFr: 'Salif, à sa boutique',
    line: 'Fo data bõe?', lineEn: 'What do you want?', lineFr: 'Que veux-tu ?' },
  { id: 'mo-raaga', kind: 'market', host: 'The sellers at the big market', hostFr: 'Les vendeuses du grand marché',
    line: 'Yaa wãna?', lineEn: 'How much is it?', lineFr: 'Combien ça coûte ?' },
  { id: 'mo-segl', kind: 'kitchen', host: 'Ma, cooking sagbo', hostFr: 'Ma, qui prépare le sagbo',
    line: 'Fo rɩɩme?', lineEn: 'Have you eaten?', lineFr: 'As-tu mangé ?' },
  { id: 'mo-kibsa', kind: 'festival', host: 'The whole town', hostFr: 'Toute la ville',
    line: 'Wẽnd na kõ-d vẽer ne laafɩ!', lineEn: 'May God bring us to next year in health!', lineFr: "Que Dieu nous mène à l'an prochain en bonne santé !" },
];
WORLDS.moore = withArt({
  languageId: 'moore', title: 'Your town', titleFr: 'Ta ville',
  road: IGBO_WORLD.road,
  places: STAGE_PLANS.moore.map((st, i) => ({ ...st, ...MO_HOSTS[i], roadIndex: 0 })),
}, mooreArt as WorldArt);

/** The Amharic town map (12/18, art/blender/amharic_village.py): an Ethiopian highland town, one place per stage. Lines need native review. */
const AM_HOSTS: Array<Pick<PlaceDef, 'id' | 'kind' | 'host' | 'hostFr' | 'line' | 'lineEn' | 'lineFr'>> = [
  { id: 'am-adebabay', kind: 'square', host: 'Meron, under the warka tree', hostFr: 'Meron, sous le warka',
    line: 'እንደምን አደሩ?', lineEn: 'Good morning! (How did you spend the night?)', lineFr: 'Bonjour ! (Comment avez-vous passé la nuit ?)' },
  { id: 'am-gash', kind: 'obi', host: "Gash Tesfaye at his house", hostFr: 'Gash Tesfaye chez lui',
    line: 'እንኳን ደህና መጡ!', lineEn: 'Welcome!', lineFr: 'Bienvenue !' },
  { id: 'am-school', kind: 'compound', host: 'The school, the food stall, then the kitchen', hostFr: "L'école, l'étal, puis la cuisine",
    line: 'እንብላ!', lineEn: "Let's eat!", lineFr: 'Mangeons !' },
  { id: 'am-suk', kind: 'shop', host: 'Weyzero Almaz, at her shop', hostFr: 'Weyzero Almaz, à sa boutique',
    line: 'ምን ይፈልጋሉ?', lineEn: 'What do you want?', lineFr: 'Que voulez-vous ?' },
  { id: 'am-merkato', kind: 'market', host: 'The sellers at Merkato', hostFr: 'Les vendeurs de Merkato',
    line: 'ስንት ነው?', lineEn: 'How much is it?', lineFr: 'Combien ça coûte ?' },
  { id: 'am-madbet', kind: 'kitchen', host: 'Emama, making injera', hostFr: "Emama, qui fait de l'injera",
    line: 'በላህ?', lineEn: 'Have you eaten?', lineFr: 'As-tu mangé ?' },
  { id: 'am-meskel', kind: 'festival', host: 'The whole town', hostFr: 'Toute la ville',
    line: 'እንኳን አደረሳችሁ!', lineEn: 'Happy holiday!', lineFr: 'Bonne fête !' },
];
WORLDS.amharic = withArt({
  languageId: 'amharic', title: 'Your town', titleFr: 'Ta ville',
  road: IGBO_WORLD.road,
  places: STAGE_PLANS.amharic.map((st, i) => ({ ...st, ...AM_HOSTS[i], roadIndex: 0 })),
}, amharicArt as WorldArt);
