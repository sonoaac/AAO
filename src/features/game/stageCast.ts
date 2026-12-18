// Who hosts each lesson on the interactive village path (Igbo stage 1, notes/game-design.md).
// One villager per lesson slot: their pixel sprite, an Igbo line (+ gloss) they say when you tap them,
// and what you are helping them with. Slot 5 is the chest (Revision), slot 7 the village head's test.
import SECTION_CASTS from './sectionCasts.json';   // later sections of stages 2-7 (art/lessons/igbo_section_kit.py)
import LANG_CASTS from './langCasts.json';         // every other language with a world (scripts/build-casts.ts, 12/15)
import { wordsOf } from '../../data/langWords';

export interface CastStop {
  slot: number;
  kind: 'villager' | 'chest';
  friend?: string;                 // friendship id (hearts)
  name: string;
  sprite: string;                  // base path without .webp (cheer pose = `${sprite}_cheer` when `poses`)
  poses?: boolean;
  line: string;                    // Igbo
  gloss: [string, string];         // EN, FR
  help: [string, string];          // what you help with
  title?: string;                  // title earned by finishing this lesson
}

const T = (p: string) => `/world/igbo/${p}`;

export const IGBO_STAGE1: CastStop[] = [
  { slot: 0, kind: 'villager', friend: 'ugo', name: 'Ugo', sprite: T('talk/ugo'), poses: true,
    line: 'Ndewo! Aha m bụ Ugo.', gloss: ['Hello! My name is Ugo.', "Bonjour ! Je m'appelle Ugo."],
    help: ['Say hello and tell Ugo and Adaeze your name', 'Salue Ugo et Adaeze et dis ton prénom'] },
  { slot: 1, kind: 'villager', friend: 'ada', name: 'Adaeze', sprite: T('talk/woman'), poses: true,
    line: 'Nnọọ! Biko, mechie ọnụ ụzọ.', gloss: ['Welcome! Please close the door.', "Bienvenue ! S'il te plaît, ferme la porte."],
    help: ['Help Adaeze in her room: everyday words', "Aide Adaeze dans sa chambre : les mots de tous les jours"] },
  { slot: 2, kind: 'villager', friend: 'obinna', name: 'Obinna', sprite: T('backdrop/dancer_a'),
    line: 'Gee ntị!', gloss: ['Listen!', 'Écoute !'],
    help: ['Learn the sounds of Igbo with the Atilogwu dancer', "Apprends les sons de l'igbo avec le danseur Atilogwu"] },
  { slot: 3, kind: 'villager', friend: 'ada', name: 'Adaeze', sprite: T('talk/woman'), poses: true,
    line: 'Ebee ka ahịa dị?', gloss: ['Where is the market?', 'Où est le marché ?'],
    help: ['Show Ugo the way and tidy the veranda', 'Montre le chemin à Ugo et range la véranda'] },
  { slot: 4, kind: 'chest', name: 'Akpati', sprite: '/world/igbo/items/akpati',
    line: 'Meghee akpati!', gloss: ['Open the chest!', 'Ouvre le coffre !'],
    help: ['Revise everything so far to open the chest', 'Révise tout pour ouvrir le coffre'] },
  { slot: 5, kind: 'villager', friend: 'ugo', name: 'Ugo', sprite: T('talk/ugo'), poses: true,
    line: 'Ụtụtụ ọma!', gloss: ['Good morning!', 'Bonjour !'],
    help: ['Spend a day in Ama Obodo: greet people from morning to night', 'Passe une journée à Ama Obodo : salue du matin au soir'] },
  { slot: 6, kind: 'villager', friend: 'ichie', name: 'Ichie Nnamdi', sprite: T('talk/elder'), poses: true,
    line: 'Nnọọ, nwa m.', gloss: ['Welcome, my child.', 'Bienvenue, mon enfant.'],
    help: ["Pass the village head's test and become Nwa Obodo", "Réussis l'épreuve de l'ancien et deviens Nwa Obodo"], title: 'nwaobodo' },
];

/** Stage 2: the Obi (the elder's meeting house): polite speech, sorry, commands, the kola nut. */
export const IGBO_STAGE2: CastStop[] = [
  { slot: 0, kind: 'villager', friend: 'ada', name: 'Adaeze', sprite: T('talk/woman'), poses: true,
    line: "Nnọọ n'Obi!", gloss: ['Welcome to the Obi!', "Bienvenue à l'Obi !"],
    help: ["Visit the elder's house: welcome, sit down, greet with respect", "Visite la maison de l'ancien : bienvenue, assieds-toi, salue avec respect"] },
  { slot: 1, kind: 'villager', friend: 'ugo', name: 'Ugo', sprite: T('talk/ugo'), poses: true,
    line: 'Biko, nye m mmiri.', gloss: ['Please give me water.', "S'il te plaît, donne-moi de l'eau."],
    help: ['Share food and water with Ugo: please, thank you, yes, no', "Partage à manger et à boire avec Ugo : s'il te plaît, merci, oui, non"] },
  { slot: 2, kind: 'villager', friend: 'ada', name: 'Adaeze', sprite: T('talk/woman'), poses: true,
    line: 'Biko, nyere m aka!', gloss: ['Please help me!', "S'il te plaît, aide-moi !"],
    help: ['Adaeze dropped her pot: say sorry and help her', "Adaeze a fait tomber son pot : excuse-toi et aide-la"] },
  { slot: 3, kind: 'villager', friend: 'obinna', name: 'Obinna', sprite: T('backdrop/dancer_a'),
    line: 'Bịa! Gbaa egwu!', gloss: ['Come! Dance!', 'Viens ! Danse !'],
    help: ['Follow the dancer: come, go, get up, look, dance', 'Suis le danseur : viens, va, lève-toi, regarde, danse'] },
  { slot: 4, kind: 'chest', name: 'Akpati', sprite: '/world/igbo/items/akpati',
    line: 'Meghee akpati!', gloss: ['Open the chest!', 'Ouvre le coffre !'],
    help: ['Revise the Obi lessons to open the chest', "Révise les leçons de l'Obi pour ouvrir le coffre"] },
  { slot: 5, kind: 'villager', friend: 'ichie', name: 'Ichie Nnamdi', sprite: T('talk/elder'), poses: true,
    line: 'Onye wetara ọjị, wetara ndụ.', gloss: ['Who brings kola brings life.', 'Qui apporte la kola apporte la vie.'],
    help: ['Share the kola nut with the elder: blessings and thanks', "Partage la noix de kola avec l'ancien : bénédictions et remerciements"] },
  { slot: 6, kind: 'villager', friend: 'ichie', name: 'Ichie Nnamdi', sprite: T('talk/elder'), poses: true,
    line: 'Nnọọ, nwa m.', gloss: ['Welcome, my child.', 'Bienvenue, mon enfant.'],
    help: ["Speak well before the elders' council and become Ezigbo Nwa", "Parle bien devant le conseil des anciens et deviens Ezigbo Nwa"], title: 'ezigbonwa' },
];

/** Stage 3: school and market: the classroom, the food stall, the kitchen, counting, the family, test day. */
export const IGBO_STAGE3: CastStop[] = [
  { slot: 0, kind: 'villager', friend: 'ada', name: 'Adaeze', sprite: T('talk/woman'), poses: true,
    line: 'Bilie! Were akpa gị.', gloss: ['Get up! Take your bag.', 'Lève-toi ! Prends ton sac.'],
    help: ['Go to school: sit, stand, the board, your bag', "Va à l'école : assieds-toi, lève-toi, le tableau, ton sac"] },
  { slot: 1, kind: 'villager', friend: 'ugo', name: 'Ugo', sprite: T('talk/ugo'), poses: true,
    line: 'Biko, nye m ọka.', gloss: ['Please give me corn.', "S'il te plaît, donne-moi du maïs."],
    help: ['Help at the food stall: corn, pepper, plantain, money', "Aide à l'étal : maïs, piment, plantain, argent"] },
  { slot: 2, kind: 'villager', friend: 'ada', name: 'Adaeze', sprite: T('talk/woman'), poses: true,
    line: 'Weta nkụ!', gloss: ['Bring the firewood!', 'Apporte le bois !'],
    help: ['Cook with Adaeze in the usekwu: firewood, salt, plates', "Cuisine avec Adaeze dans l'usekwu : bois, sel, assiettes"] },
  { slot: 3, kind: 'villager', friend: 'ugo', name: 'Ugo', sprite: T('talk/ugo'), poses: true,
    line: 'Otu, abụọ, atọ!', gloss: ['One, two, three!', 'Un, deux, trois !'],
    help: ['Count from 1 to 10 at the stall', "Compte de 1 à 10 à l'étal"] },
  { slot: 4, kind: 'chest', name: 'Akpati', sprite: '/world/igbo/items/akpati',
    line: 'Meghee akpati!', gloss: ['Open the chest!', 'Ouvre le coffre !'],
    help: ['Revise school, the stall, the kitchen and numbers to open the chest', "Révise l'école, l'étal, la cuisine et les nombres pour ouvrir le coffre"] },
  { slot: 5, kind: 'villager', friend: 'ada', name: 'Adaeze', sprite: T('talk/woman'), poses: true,
    line: 'Nke a bụ ezinụlọ m.', gloss: ['This is my family.', 'Voici ma famille.'],
    help: ["Meet Adaeze's family and set the table for everyone", "Rencontre la famille d'Adaeze et mets la table pour tous"] },
  { slot: 6, kind: 'villager', friend: 'ada', name: 'Adaeze', sprite: T('talk/woman'), poses: true,
    line: 'Ụbọchị ule!', gloss: ['Test day!', "Jour d'examen !"],
    help: ['Pass the school test and become Nwa Akwụkwọ', "Réussis l'examen et deviens Nwa Akwụkwọ"], title: 'nwaakwukwo' },
];

/** Stage 4: Emeka's corner shop: things, colours, prices, where things go, saying no, the shop test. */
export const IGBO_STAGE4: CastStop[] = [
  { slot: 0, kind: 'villager', friend: 'ugo', name: 'Ugo', sprite: T('talk/ugo'), poses: true,
    line: 'Nye m ncha.', gloss: ['Give me soap.', 'Donne-moi du savon.'],
    help: ["Mind Emeka's shop: soap, bread, eggs, oil, rice, sugar", "Garde la boutique d'Emeka : savon, pain, œufs, huile, riz, sucre"] },
  { slot: 1, kind: 'villager', friend: 'ada', name: 'Adaeze', sprite: T('talk/woman'), poses: true,
    line: 'Nye m iko uhie.', gloss: ['Give me the red cup.', 'Donne-moi la tasse rouge.'],
    help: ['Learn the colours with the four cups', 'Apprends les couleurs avec les quatre tasses'] },
  { slot: 2, kind: 'villager', friend: 'ugo', name: 'Ugo', sprite: T('talk/ugo'), poses: true,
    line: 'Ọ bụ naịra iri atọ.', gloss: ["It's 30 naira.", "C'est 30 nairas."],
    help: ['Pay the deliveries: count in tens up to a hundred', "Paie les livraisons : compte par dizaines jusqu'à cent"] },
  { slot: 3, kind: 'villager', friend: 'ada', name: 'Adaeze', sprite: T('talk/woman'), poses: true,
    line: "Tinye ncha n'elu tebụl.", gloss: ['Put the soap on the table.', 'Mets le savon sur la table.'],
    help: ['Tidy the shop: on, in, under', 'Range la boutique : sur, dans, sous'] },
  { slot: 4, kind: 'chest', name: 'Akpati', sprite: '/world/igbo/items/akpati',
    line: 'Meghee akpati!', gloss: ['Open the chest!', 'Ouvre le coffre !'],
    help: ['Revise the shop lessons to open the chest', 'Révise les leçons de la boutique pour ouvrir le coffre'] },
  { slot: 5, kind: 'villager', friend: 'ichie', name: 'Ichie Nnamdi', sprite: T('talk/elder'), poses: true,
    line: 'Achọghị m osikapa.', gloss: ["I don't want rice.", 'Je ne veux pas de riz.'],
    help: ["Listen well: customers who say what they DON'T want", "Écoute bien : les clients qui disent ce qu'ils ne veulent PAS"] },
  { slot: 6, kind: 'villager', friend: 'ada', name: 'Adaeze', sprite: T('talk/woman'), poses: true,
    line: 'Ụbọchị ule ahịa!', gloss: ['Market test day!', "Jour d'examen du marché !"],
    help: ['Pass the shop test and become Onye Ahịa', "Réussis l'examen de la boutique et deviens Onye Ahịa"], title: 'onyeahia' },
];

export const IGBO_STAGE5: CastStop[] = [
  { slot: 0, kind: 'villager', friend: 'ada', name: 'Adaeze', sprite: T('talk/woman'), poses: true,
    line: "Nyere m aka n'ahịa!", gloss: ['Help me at the market!', 'Aide-moi au marché !'],
    help: ['Mind the cloth stall: cloth, shirt, cap, sandals, head-tie, bag', "Tiens l'étal de tissus : tissu, chemise, bonnet, sandales, foulard, sac"] },
  { slot: 1, kind: 'villager', friend: 'ugo', name: 'Ugo', sprite: T('talk/ugo'), poses: true,
    line: 'Taa bụ Nkwọ!', gloss: ['Today is Nkwọ!', "Aujourd'hui c'est Nkwọ !"],
    help: ['Learn the four market days: Eke, Orie, Afọ, Nkwọ', 'Apprends les quatre jours de marché : Eke, Orie, Afọ, Nkwọ'] },
  { slot: 2, kind: 'villager', friend: 'ugo', name: 'Ugo', sprite: T('talk/ugo'), poses: true,
    line: 'Ọ dị oke ọnụ!', gloss: ["It's too expensive!", "C'est trop cher !"],
    help: ['Bargain like a real trader', 'Marchande comme un vrai commerçant'] },
  { slot: 3, kind: 'villager', friend: 'ada', name: 'Adaeze', sprite: T('talk/woman'), poses: true,
    line: 'Metụ isi gị aka.', gloss: ['Touch your head.', 'Touche ta tête.'],
    help: ['Name the parts of your body: touch them on your own character', 'Nomme les parties du corps : touche-les sur ton personnage'] },
  { slot: 4, kind: 'chest', name: 'Akpati', sprite: '/world/igbo/items/akpati',
    line: 'Meghee akpati!', gloss: ['Open the chest!', 'Ouvre le coffre !'],
    help: ['Revise the market lessons to open the chest', 'Révise les leçons du marché pour ouvrir le coffre'] },
  { slot: 5, kind: 'villager', friend: 'ugo', name: 'Ugo', sprite: T('talk/ugo'), poses: true,
    line: 'Ka anyị gaa ahịa!', gloss: ["Let's go to the market!", 'Allons au marché !'],
    help: ['A whole day at Nkwọ market: cloth, food, money', 'Une journée entière au marché Nkwọ : tissus, nourriture, argent'] },
  { slot: 6, kind: 'villager', friend: 'ada', name: 'Mama Ngozi', sprite: T('talk/woman'), poses: true,
    line: 'Taa bụ ụbọchị ule gị!', gloss: ['Today is your test day!', "Aujourd'hui c'est ton jour d'examen !"],
    help: ['Pass the market test and become Ọkachamara Ahịa', "Réussis l'examen du marché et deviens Ọkachamara Ahịa"], title: 'okachamara' },
];

export const IGBO_STAGE6: CastStop[] = [
  { slot: 0, kind: 'villager', friend: 'ada', name: 'Adaeze', sprite: T('talk/woman'), poses: true,
    line: 'Bịa, ka anyị sie ofe!', gloss: ["Come, let's cook soup!", 'Viens, faisons la soupe !'],
    help: ['Cook in the usekwu: salt in the soup, wood in the fire', "Cuisine dans l'usekwu : le sel dans la soupe, le bois dans le feu"] },
  { slot: 1, kind: 'villager', friend: 'ugo', name: 'Ugo', sprite: T('talk/ugo'), poses: true,
    line: 'Agụụ na-agụ m!', gloss: ["I'm hungry!", "J'ai faim !"],
    help: ['Say you are hungry, thirsty, tired or full', 'Dis que tu as faim, soif, que tu es fatigué ou rassasié'] },
  { slot: 2, kind: 'villager', friend: 'ichie', name: 'Ichie Nnamdi', sprite: T('talk/elder'), poses: true,
    line: 'Ofe onugbu bụ nri ndị Igbo!', gloss: ['Bitterleaf soup is Igbo food!', "La soupe aux feuilles amères, c'est la cuisine igbo !"],
    help: ['Igbo food: ofe onugbu, akpụ, akara, abacha', 'La cuisine igbo : ofe onugbu, akpụ, akara, abacha'] },
  { slot: 3, kind: 'villager', friend: 'ada', name: 'Adaeze', sprite: T('talk/woman'), poses: true,
    line: 'Bịa rie nri!', gloss: ['Come and eat!', 'Viens manger !'],
    help: ['Breakfast, lunch and dinner', 'Petit-déjeuner, déjeuner et dîner'] },
  { slot: 4, kind: 'chest', name: 'Akpati', sprite: '/world/igbo/items/akpati',
    line: 'Meghee akpati!', gloss: ['Open the chest!', 'Ouvre le coffre !'],
    help: ['Revise the kitchen lessons to open the chest', 'Révise les leçons de la cuisine pour ouvrir le coffre'] },
  { slot: 5, kind: 'villager', friend: 'ugo', name: 'Ugo', sprite: T('talk/ugo'), poses: true,
    line: 'Nri abalị a dị ụtọ!', gloss: ['This dinner is tasty!', 'Ce dîner est bon !'],
    help: ['Cook dinner for the whole family', 'Prépare le dîner pour toute la famille'] },
  { slot: 6, kind: 'villager', friend: 'ada', name: 'Nne Ụzọ', sprite: T('talk/woman'), poses: true,
    line: 'Sie nri nye m taa!', gloss: ['Cook for me today!', "Cuisine pour moi aujourd'hui !"],
    help: ["Pass the cook's test and become Osi Nri", "Réussis l'examen du cuisinier et deviens Osi Nri"], title: 'osinri' },
];

export const IGBO_STAGE7: CastStop[] = [
  { slot: 0, kind: 'villager', friend: 'ichie', name: 'Ichie Nnamdi', sprite: T('talk/elder'), poses: true,
    line: 'Taa bụ Iri Ji ọhụrụ!', gloss: ['Today is the New Yam Festival!', "Aujourd'hui c'est la fête de l'igname !"],
    help: ['Bring the new yam and the kola to the elder', "Apporte l'igname nouvelle et la kola à l'ancien"] },
  { slot: 1, kind: 'villager', friend: 'obinna', name: 'Obinna', sprite: T('backdrop/dancer_a'),
    line: 'Bịa gbaa egwu!', gloss: ['Come and dance!', 'Viens danser !'],
    help: ['Drums, flutes and dancing', 'Tambours, flûtes et danse'] },
  { slot: 2, kind: 'villager', friend: 'ugo', name: 'Ugo', sprite: T('talk/ugo'), poses: true,
    line: 'Lee! Mmanwụ na-abịa!', gloss: ['Look! The masquerade is coming!', 'Regarde ! La mascarade arrive !'],
    help: ['Meet the masquerades, and respect them', 'Rencontre les mascarades, avec respect'] },
  { slot: 3, kind: 'villager', friend: 'ichie', name: 'Ichie Nnamdi', sprite: T('talk/elder'), poses: true,
    line: 'Chukwu gọzie unu!', gloss: ['God bless you all!', 'Que Dieu vous bénisse !'],
    help: ['Festival wishes and blessings', 'Les vœux et bénédictions de la fête'] },
  { slot: 4, kind: 'chest', name: 'Akpati', sprite: '/world/igbo/items/akpati',
    line: 'Meghee akpati!', gloss: ['Open the chest!', 'Ouvre le coffre !'],
    help: ['Revise the festival lessons to open the chest', 'Révise les leçons de la fête pour ouvrir le coffre'] },
  { slot: 5, kind: 'villager', friend: 'ada', name: 'Adaeze', sprite: T('talk/woman'), poses: true,
    line: 'Ezi ememe!', gloss: ['Happy festival!', 'Bonne fête !'],
    help: ['Festival day: the stalls, the kitchen, the Obi, the dance', "Le jour de la fête : les étals, la cuisine, l'Obi, la danse"] },
  { slot: 6, kind: 'villager', friend: 'ichie', name: 'Igwe', sprite: T('talk/elder'), poses: true,
    line: 'Sụọ Igbo nye anyị taa!', gloss: ['Speak Igbo for us today!', "Parle igbo pour nous aujourd'hui !"],
    help: ['Pass the final test and become Ọkà Okwu', "Réussis le dernier examen et deviens Ọkà Okwu"], title: 'okaokwu' },
];

/** The cast for a language's stage, or null (Igbo: all 7 stages). */
/** Casts of a stage's later sections, keyed "<stageIndex>-<sectionIndex>" (section 0 = the IGBO_STAGEn lists). */
export const IGBO_SECTIONS: Record<string, CastStop[]> = {
  // Village Square, section 2: greetings through the day (art/lessons/igbo_stage1_sections.py)
  '0-1': [
    { slot: 0, kind: 'villager', friend: 'ugo', name: 'Ugo', sprite: T('talk/ugo'), poses: true,
      line: 'Ụtụtụ ọma! Ị bọọla chi?', gloss: ['Good morning! Did you wake up well?', "Bonjour ! Tu t'es bien réveillé ?"],
      help: ['Greet the morning with Ugo', 'Salue le matin avec Ugo'] },
    { slot: 1, kind: 'villager', friend: 'ada', name: 'Adaeze', sprite: T('talk/woman'), poses: true,
      line: 'Ehihie ọma! Ị lọtala?', gloss: ['Good afternoon! Are you back?', 'Bon après-midi ! Tu es rentré ?'],
      help: ['Help Adaeze in the hot afternoon', "Aide Adaeze dans l'après-midi chaud"] },
    { slot: 2, kind: 'villager', friend: 'ichie', name: 'Ichie Nnamdi', sprite: T('talk/elder'), poses: true,
      line: 'Mgbede ọma, nwa m.', gloss: ['Good evening, my child.', 'Bonsoir, mon enfant.'],
      help: ['Evening and night greetings with Ichie', 'Les salutations du soir et de la nuit avec Ichie'] },
    { slot: 3, kind: 'villager', friend: 'obinna', name: 'Obinna', sprite: T('backdrop/dancer_a'),
      line: 'Taa, anyị ga-agba egwu!', gloss: ['Today we dance!', "Aujourd'hui on danse !"],
      help: ['Today, tomorrow, yesterday with Obinna', "Aujourd'hui, demain, hier avec Obinna"] },
    { slot: 4, kind: 'chest', name: 'Akpati', sprite: '/world/igbo/items/akpati',
      line: 'Meghee akpati!', gloss: ['Open the chest!', 'Ouvre le coffre !'],
      help: ['Revise the greetings of the day to open the chest', 'Révise les salutations du jour pour ouvrir le coffre'] },
    { slot: 5, kind: 'villager', friend: 'ugo', name: 'Ugo', sprite: T('talk/ugo'), poses: true,
      line: 'Chi abọọla! Ka anyị gaa!', gloss: ["It's morning! Let's go!", "C'est le matin ! Allons-y !"],
      help: ['Greet the whole village from dawn to night', "Salue tout le village de l'aube à la nuit"] },
    { slot: 6, kind: 'villager', friend: 'ichie', name: 'Ichie Nnamdi', sprite: T('talk/elder'), poses: true,
      line: 'Ị maara ekele?', gloss: ['Do you know how to greet?', 'Sais-tu saluer ?'],
      help: ["Pass Ichie's greetings test", "Réussis le test des salutations d'Ichie"] },
  ],
  // Village Square, section 3: formal and everyday
  '0-2': [
    { slot: 0, kind: 'villager', friend: 'ugo', name: 'Ugo', sprite: T('talk/ugo'), poses: true,
      line: 'Kedụ!', gloss: ['Hey, how are you?', 'Salut, ça va ?'],
      help: ['Friendly or polite: Kedụ and Ndewo', 'Familier ou poli : Kedụ et Ndewo'] },
    { slot: 1, kind: 'villager', friend: 'ichie', name: 'Ichie Nnamdi', sprite: T('talk/elder'), poses: true,
      line: 'Ndewo, nwa m.', gloss: ['Hello, my child.', 'Bonjour, mon enfant.'],
      help: ['Greet the elders the right way', 'Salue les aînés comme il faut'] },
    { slot: 2, kind: 'villager', friend: 'obinna', name: 'Obinna', sprite: T('backdrop/dancer_a'),
      line: 'Ndewo nụ!', gloss: ['Hello, everyone!', 'Bonjour à tous !'],
      help: ['Greet a whole group with Obinna', 'Salue tout un groupe avec Obinna'] },
    { slot: 3, kind: 'villager', friend: 'ada', name: 'Adaeze', sprite: T('talk/woman'), poses: true,
      line: 'Kedụ maka ezinụlọ gị?', gloss: ['How is your family?', 'Comment va ta famille ?'],
      help: ['Ask after the family with Adaeze', 'Prends des nouvelles de la famille avec Adaeze'] },
    { slot: 4, kind: 'chest', name: 'Akpati', sprite: '/world/igbo/items/akpati',
      line: 'Meghee akpati!', gloss: ['Open the chest!', 'Ouvre le coffre !'],
      help: ['Revise friendly and polite greetings to open the chest', 'Révise les salutations amicales et polies pour ouvrir le coffre'] },
    { slot: 5, kind: 'villager', friend: 'ugo', name: 'Ugo', sprite: T('talk/ugo'), poses: true,
      line: 'Ka anyị gaa leta Ichie.', gloss: ["Let's go and visit Ichie.", 'Allons rendre visite à Ichie.'],
      help: ["Visit Ichie's compound with Ugo", "Rends visite à Ichie avec Ugo"] },
    { slot: 6, kind: 'villager', friend: 'ichie', name: 'Ichie Nnamdi', sprite: T('talk/elder'), poses: true,
      line: 'Kelee ndị okenye.', gloss: ['Greet the elders.', 'Salue les aînés.'],
      help: ["Pass Ichie's respect test", "Réussis l'épreuve du respect d'Ichie"] },
  ],
};

// the generated casts store sprite paths relative to /world/igbo (villagers) or 'items/akpati' (the chest)
for (const [key, stops] of Object.entries(SECTION_CASTS as unknown as Record<string, CastStop[]>)) {
  IGBO_SECTIONS[key] = stops.map(c => ({ ...c, sprite: c.kind === 'chest' ? '/world/igbo/items/akpati' : T(c.sprite) }));
}

/** Village-path casts of the other languages (12/15): built from each lesson's own lines by scripts/build-casts.ts.
 *  Sprites are relative to /world/<lang>/; the chest uses the shared chest render. */
const OTHER = LANG_CASTS as unknown as Record<string, Record<string, CastStop[]>>;
const otherCast = (lang: string, key: string): CastStop[] | null => {
  const stops = OTHER[lang]?.[key];
  return stops ? stops.map(c => ({ ...c, sprite: c.kind === 'chest' ? '/world/igbo/items/akpati' : `/world/${lang}/${c.sprite}` })) : null;
};

export function castFor(languageId: string | undefined, stageIndex: number, sectionIndex = 0): CastStop[] | null {
  if (languageId && languageId !== 'igbo') return otherCast(languageId, `${stageIndex}-${sectionIndex}`);
  if (languageId !== 'igbo') return null;
  if (sectionIndex > 0) return IGBO_SECTIONS[`${stageIndex}-${sectionIndex}`] ?? null;
  return [IGBO_STAGE1, IGBO_STAGE2, IGBO_STAGE3, IGBO_STAGE4, IGBO_STAGE5, IGBO_STAGE6, IGBO_STAGE7][stageIndex] ?? null;
}

/** The villager hosting a lesson (for friendship + titles when it is finished); slot = place within its section. */
export function hostOf(languageId: string, stageIndex: number, sectionIndex: number, slot: number): CastStop | undefined {
  return castFor(languageId, stageIndex, sectionIndex)?.find(c => c.slot === slot);
}

/** Things lying around the village: tap one, name it in Igbo (3 a day). */
export const ENCOUNTERS = [
  { id: 'ewu', word: 'ewu', en: 'goat', fr: 'chèvre' },
  { id: 'okuko', word: 'ọkụkọ', en: 'chicken', fr: 'poulet' },
  { id: 'ji', word: 'ji', en: 'yam', fr: 'igname' },
  { id: 'ite', word: 'ite', en: 'pot', fr: 'pot' },
  { id: 'nkita', word: 'nkịta', en: 'dog', fr: 'chien' },
];

/** Each language's greetings for morning / afternoon / evening / night: the ones its stage 1 section 2 teaches
 *  (YO_TIMES in art/lessons/<lang>_kit.py). Their meanings come from the language's word list. */
export const TIMES: Record<string, [string, string, string, string]> = {
  yoruba: ['Ẹ káàárọ̀', 'Ẹ káàsán', 'Ẹ kúùrọ̀lẹ́', 'Ó dàárọ̀'],
  hausa: ['Ina kwana', 'Ina wuni', 'Barka da yamma', 'Sai da safe'],
  swahili: ['Habari za asubuhi', 'Habari za mchana', 'Habari za jioni', 'Usiku mwema'],
  zulu: ['Ulale kahle', 'Sawubona', 'Ube nosuku oluhle', 'Lala kahle'],
  twi: ['Maakye', 'Maaha', 'Maadwo', 'Da yie'],
  lingala: ['Ntongo malamu', 'Moi malamu', 'Mpokwa malamu', 'Butu malamu'],
  shona: ['Mangwanani', 'Masikati', 'Manheru', 'Murare zvakanaka'],
  chichewa: ['Mwadzuka bwanji', 'Mwaswera bwanji', 'Madzulo abwino', 'Gonani bwino'],
  wolof: ['Jàmm nga fanaane', 'Jàmm nga yendoo', 'Naka ngoon si', 'Fanaanal jàmm'],
  somali: ['Subax wanaagsan', 'Galab wanaagsan', 'Fiid wanaagsan', 'Habeen wanaagsan'],
  amharic: ['እንደምን አደሩ', 'እንደምን ዋሉ', 'እንደምን አመሹ', 'ደህና እደሩ'],
  moore: ['Ne y yibeoogo', 'Ne y wĩndga', 'Ne y zaabre', 'Wẽnd na kõ-d yʋ-sõngo'],
};

/** The greeting for the real time of day in a language (Igbo when it has none). */
export function greetingFor(lang: string, d = new Date()) {
  const g = greetingNow(d);
  const t = TIMES[lang];
  if (!t) return g;
  const W = wordsOf(lang);
  const line = t[['morning', 'afternoon', 'evening', 'night'].indexOf(g.part)];
  const p = W?.phrase(line) ?? W?.words[W.key(line)];
  const m = p ? { en: p.mean.replace(/^./, c => c.toUpperCase()), fr: p.meanFr.replace(/^./, c => c.toUpperCase()) } : { en: g.en, fr: g.fr };
  return { ...g, line: line + (line.endsWith('?') ? '' : '!'), en: m.en, fr: m.fr };
}

/** The things to name on a language's path: the shared item renders, named with the language's own words
 *  (only those its word list has). */
export function encountersFor(lang: string) {
  if (lang === 'igbo') return ENCOUNTERS;
  const W = wordsOf(lang);
  return ENCOUNTERS.map(e => ({ ...e, word: W?.forEnglish(e.en) ?? '' })).filter(e => e.word);
}

/** "Hello" in the language, for villagers who already know your name. */
export const helloIn = (lang: string) => (lang === 'igbo' ? 'Ndewo' : wordsOf(lang)?.forEnglish('hello')?.replace(/[!.]$/, '') ?? 'Ndewo');

/** The greeting for the real time of day (taught by the clock). */
export function greetingNow(d = new Date()): { line: string; en: string; fr: string; icon: string; part: 'morning' | 'afternoon' | 'evening' | 'night' } {
  const h = d.getHours();
  if (h >= 5 && h < 12) return { line: 'Ụtụtụ ọma!', en: 'Good morning!', fr: 'Bonjour !', icon: '🌅', part: 'morning' };
  if (h >= 12 && h < 16) return { line: 'Ehihie ọma!', en: 'Good afternoon!', fr: 'Bon après-midi !', icon: '☀️', part: 'afternoon' };
  if (h >= 16 && h < 20) return { line: 'Mgbede ọma!', en: 'Good evening!', fr: 'Bonsoir !', icon: '🌇', part: 'evening' };
  return { line: 'Ka chi foo!', en: 'Good night!', fr: 'Bonne nuit !', icon: '🌙', part: 'night' };
}
