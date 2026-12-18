// Igbo / Nigerian dishes cooked inside stage 6 lessons (LiveCook; the live rooms were removed 12/11) (user 12/09: "research igbo dishes so not only are they learning english
// theyre also learning actual native foods, egusi, jollof rice etc, how to cook it too"). Research + sources in
// notes/igbo-dishes.md. Each dish has:
//   buy     the market food Nne has ready in her basket (LiveCook's tray); salt, pepper, firewood and yam are in the kitchen
//   steps   the cooking, one Igbo command at a time, in the REAL order (simplified to one pot); `look` = what the pot
//           shows after the step (a layer from igbo_kitchen_live.py), `tip` = the real cooking tip behind it
//   method  the real-life recipe with everything a real cook would add (kept for a later recipe card)
// Igbo food words from the ELIAS (Harvard) Igbo food lesson; all lines need native review.

import { YO_DISHES, YO_INGREDIENTS } from './dishes_yo';
import { HA_DISHES, HA_INGREDIENTS } from './dishes_ha';
import { SW_DISHES, SW_INGREDIENTS } from './dishes_sw';
import { ZU_DISHES, ZU_INGREDIENTS } from './dishes_zu';
import { TW_DISHES, TW_INGREDIENTS } from './dishes_tw';
import { LN_DISHES, LN_INGREDIENTS } from './dishes_ln';
import { SN_DISHES, SN_INGREDIENTS } from './dishes_sn';
import { NY_DISHES, NY_INGREDIENTS } from './dishes_ny';
import { WO_DISHES, WO_INGREDIENTS } from './dishes_wo';
import { SO_DISHES, SO_INGREDIENTS } from './dishes_so';
import { MO_DISHES, MO_INGREDIENTS } from './dishes_mo';
import { AM_DISHES, AM_INGREDIENTS } from './dishes_am';

export type Stall = 'veg' | 'grain' | 'oil';
export type PotLook = 'broth' | 'oil' | 'egusi' | 'green' | 'red' | 'jollof' | 'cocoyam' | 'onugbu'
  | 'water' | 'ewedu' | 'efo' | 'beans' | 'moin' | 'wraps'   // Yoruba (yoruba_kitchen_live.py)
  | 'rice' | 'fryoil' | 'kosai' | 'kuka'                      // Hausa (hausa_kitchen_live.py)
  | 'mandazi' | 'maharage'                                     // Swahili (swahili_kitchen_live.py)
  | 'phuthu' | 'jingi' | 'samp'                               // Zulu (zulu_kitchen_live.py)
  | 'kele' | 'nkate' | 'eto'                                  // Twi (twi_kitchen_live.py)
  | 'pondu' | 'madesu' | 'makemba' | 'mwambe'                 // Lingala (lingala_kitchen_live.py)
  | 'sadza' | 'dovi' | 'dovirice'                             // Shona (shona_kitchen_live.py)
  | 'nsima' | 'nsinjiro'                                      // Chichewa (chichewa_kitchen_live.py)
  | 'yassa' | 'maafe' | 'ceere'                               // Wolof (wolof_kitchen_live.py)
  | 'batter' | 'iskukaris' | 'sambuusi' | 'hilib'            // Somali (somali_kitchen_live.py; 'fryoil' as Hausa)
  | 'shiro' | 'misir' | 'firfir' | 'dorowat';                // Amharic (amharic_kitchen_live.py)
type T = { en: string; fr: string };

export interface Ingredient { id: string; ig: string; en: string; fr: string; stall: Stall; price: number; words: string[] }

/** Everything sold at the market. Prices in ₦, always tens (paid in ₦10 notes, like the stage 4 shop lessons). */
export const INGREDIENTS: Record<string, Ingredient> = {
  ugu:         { id: 'ugu', ig: 'ụgụ', en: 'ugu (pumpkin leaves)', fr: 'ugu (feuilles de citrouille)', stall: 'veg', price: 20, words: ['ụgụ'] },
  onugbu:      { id: 'onugbu', ig: 'onugbu', en: 'bitter leaves', fr: 'feuilles amères', stall: 'veg', price: 20, words: ['onugbu'] },
  tomato:      { id: 'tomato', ig: 'tomato', en: 'tomatoes', fr: 'tomates', stall: 'veg', price: 20, words: ['tomato'] },
  ose:         { id: 'ose', ig: 'ose', en: 'pepper', fr: 'piment', stall: 'veg', price: 10, words: ['ose'] },
  yabasi:      { id: 'yabasi', ig: 'yabasi', en: 'onions', fr: 'oignons', stall: 'veg', price: 10, words: ['yabasi'] },
  osikapa:     { id: 'osikapa', ig: 'osikapa', en: 'rice', fr: 'riz', stall: 'grain', price: 40, words: ['osikapa'] },
  egwusi:      { id: 'egwusi', ig: 'egwusi', en: 'ground egusi', fr: 'égousi moulu', stall: 'grain', price: 40, words: ['egwusi'] },
  ede:         { id: 'ede', ig: 'ede', en: 'cocoyam', fr: 'macabo', stall: 'grain', price: 20, words: ['ede'] },
  agwa:        { id: 'agwa', ig: 'agwa', en: 'beans', fr: 'haricots', stall: 'grain', price: 30, words: ['agwa'] },
  mmanu:       { id: 'mmanu', ig: 'mmanụ', en: 'palm oil', fr: 'huile de palme', stall: 'oil', price: 30, words: ['mmanụ'] },
  mmanu_opapa: { id: 'mmanu_opapa', ig: 'mmanụ ọpapa', en: 'groundnut oil', fr: "huile d'arachide", stall: 'oil', price: 30, words: ['mmanụ', 'ọpapa'] },
  ayiya:       { id: 'ayiya', ig: 'ayịya', en: 'crayfish', fr: 'écrevisses séchées', stall: 'oil', price: 20, words: ['ayịya'] },
  okporoko:    { id: 'okporoko', ig: 'okporoko', en: 'stockfish', fr: 'stockfisch', stall: 'oil', price: 50, words: ['okporoko'] },
  anu:         { id: 'anu', ig: 'anụ', en: 'meat', fr: 'viande', stall: 'oil', price: 50, words: ['anụ'] },
  okuko:       { id: 'okuko', ig: 'anụ ọkụkọ', en: 'chicken', fr: 'poulet', stall: 'oil', price: 60, words: ['anụ', 'ọkụkọ'] },
};

export interface DishStep { goal: string; ig: string; en: string; fr: string; look?: PotLook; tip?: T }
export interface Dish {
  id: string; ig: string; en: string; fr: string; icon: string;
  from: T; about: T; served: T;
  buy: string[];
  steps: DishStep[];
  method: T[];
  extra: T;                              // what real cooks also add (not in the game's one-pot version)
}

const fire: DishStep = { goal: 'fire:wood', ig: "Biko, tinye nkụ n'ọkụ.", en: 'Please put firewood on the fire.', fr: "S'il te plaît, mets du bois dans le feu." };
const put = (ing: string, ig: string, en: string, fr: string, look?: PotLook, tip?: T): DishStep => ({ goal: `pot:${ing}`, ig, en, fr, look, tip });
const cover: DishStep = { goal: 'cover', ig: 'Kpuchie ite.', en: 'Cover the pot.', fr: 'Couvre la marmite.' };
const wait = (what: 'ofe' | 'nri'): DishStep => what === 'ofe'
  ? { goal: 'cooked', ig: 'Chere! Ofe na-esi.', en: 'Wait! The soup is cooking.', fr: 'Attends ! La soupe cuit.' }
  : { goal: 'cooked', ig: 'Chere! Nri na-esi.', en: 'Wait! The food is cooking.', fr: 'Attends ! Le repas cuit.' };
const kee = (what: 'ofe' | 'nri'): DishStep => what === 'ofe'
  ? { goal: 'kee', ig: 'Ofe esiela! Were efere, kee ofe.', en: 'The soup is ready! Take a plate and dish it up.', fr: "La soupe est prête ! Prends une assiette et sers." }
  : { goal: 'kee', ig: 'Nri esiela! Were efere, kee nri.', en: 'The food is ready! Take a plate and dish it up.', fr: "C'est prêt ! Prends une assiette et sers." };
const give = (what: 'ofe' | 'nri'): DishStep => ({ goal: 'give', ig: `Biko, nye m ${what}.`, en: `Please give me the ${what === 'ofe' ? 'soup' : 'food'}.`,
  fr: `Donne-moi ${what === 'ofe' ? 'la soupe' : 'le repas'}, s'il te plaît.` });

export const DISHES: Dish[] = [
  {
    id: 'ji', ig: 'Ji na ose', en: 'Boiled yam with pepper', fr: 'Igname bouillie au piment', icon: 'dish_ji',
    from: { en: 'Everyday food all over Igboland', fr: "Plat de tous les jours dans tout le pays igbo" },
    about: { en: 'Ji (yam) is the king of crops in Igboland: the New Yam Festival (Iri Ji) celebrates it every year. Boiled yam is the simplest meal: peeled, cut, boiled with a little salt, eaten with pepper sauce or palm oil.',
      fr: "Le ji (igname) est le roi des cultures en pays igbo : la fête de la nouvelle igname (Iri Ji) le célèbre chaque année. L'igname bouillie est le repas le plus simple : épluchée, coupée, bouillie avec un peu de sel, mangée avec une sauce pimentée ou de l'huile de palme." },
    served: { en: 'with pepper sauce, palm oil or egg stew', fr: "avec une sauce pimentée, de l'huile de palme ou une sauce aux œufs" },
    buy: [],
    steps: [
      fire,
      put('yam', "Tinye ji n'ite.", 'Put the yam in the pot.', "Mets l'igname dans la marmite.", 'broth', { en: 'Peel the yam, cut it in rounds and cover it with water.', fr: "Épluche l'igname, coupe-la en rondelles et couvre-la d'eau." }),
      put('salt', "Tinye nnu n'ite.", 'Put salt in the pot.', 'Mets du sel dans la marmite.', undefined, { en: 'A little salt in the water seasons the yam.', fr: "Un peu de sel dans l'eau assaisonne l'igname." }),
      put('pepper', "Tinye ose n'ite.", 'Put pepper in the pot.', 'Mets du piment dans la marmite.'),
      wait('nri'), kee('nri'), give('nri'),
    ],
    method: [
      { en: 'Peel the yam with a knife and cut it into rounds; rinse them.', fr: "Épluche l'igname au couteau et coupe-la en rondelles ; rince-les." },
      { en: 'Cover with water, add a little salt and boil until a fork goes in easily (15-20 min).', fr: "Couvre d'eau, ajoute un peu de sel et fais bouillir jusqu'à ce qu'une fourchette entre facilement (15-20 min)." },
      { en: 'Meanwhile blend fresh pepper, onion and tomato and fry them in a little oil: the pepper sauce.', fr: "Pendant ce temps, mixe piment, oignon et tomate et fais-les revenir dans un peu d'huile : la sauce pimentée." },
      { en: 'Drain the yam and serve it hot with the sauce.', fr: "Égoutte l'igname et sers-la chaude avec la sauce." },
    ],
    extra: { en: 'Real cooks also add: tomato + onion for the sauce, or eggs.', fr: "Les vrais cuisiniers ajoutent aussi : tomate + oignon pour la sauce, ou des œufs." },
  },
  {
    id: 'egwusi', ig: 'Ofe egwusi', en: 'Egusi soup', fr: "Soupe d'égousi", icon: 'dish_egwusi',
    from: { en: 'Eaten all over Nigeria; the Igbo way finishes it with ugu leaves', fr: "Mangée dans tout le Nigeria ; à la manière igbo, on la finit avec des feuilles d'ugu" },
    about: { en: 'Egusi are the seeds of a melon, dried and ground. Fried in palm oil they make little soft lumps, and the soup turns a light yellow when the oil and the egusi blend. Ugu leaves go in at the very end: they cook in two or three minutes.',
      fr: "L'égousi, ce sont des graines de melon séchées et moulues. Frites dans l'huile de palme, elles forment de petits grumeaux, et la soupe devient jaune clair quand l'huile et l'égousi se mélangent. Les feuilles d'ugu vont à la toute fin : elles cuisent en deux ou trois minutes." },
    served: { en: 'with fufu (akpụ), pounded yam (nri ji) or eba (garri)', fr: "avec du foufou (akpụ), de l'igname pilée ou de l'eba (garri)" },
    buy: ['anu', 'mmanu', 'egwusi', 'ayiya', 'ugu'],
    steps: [
      fire,
      put('anu', "Tinye anụ n'ite.", 'Put the meat in the pot.', 'Mets la viande dans la marmite.', 'broth',
        { en: 'Boil the meat (and stockfish) with onion and salt first: that water becomes the stock.', fr: "Fais d'abord bouillir la viande (et le stockfisch) avec oignon et sel : cette eau devient le bouillon." }),
      put('mmanu', "Tinye mmanụ n'ite.", 'Put the palm oil in the pot.', "Mets l'huile de palme dans la marmite.", 'oil',
        { en: "Heat the palm oil until just warm. Don't let it bleach (turn pale).", fr: "Chauffe l'huile de palme juste un peu. Ne la laisse pas blanchir." }),
      put('egwusi', "Tinye egwusi n'ite.", 'Put the egusi in the pot.', "Mets l'égousi dans la marmite.", 'egusi',
        { en: 'Drop the egusi paste in small scoops and let it fry without stirring much: that makes the lumps.', fr: "Mets la pâte d'égousi par petites cuillerées et laisse frire sans trop remuer : ça fait les grumeaux." }),
      put('ayiya', "Tinye ayịya n'ite.", 'Put the crayfish in the pot.', 'Mets les écrevisses dans la marmite.', undefined,
        { en: 'Ground crayfish gives the soup its deep, smoky taste.', fr: 'Les écrevisses moulues donnent le goût fumé de la soupe.' }),
      put('pepper', "Tinye ose n'ite.", 'Put pepper in the pot.', 'Mets du piment dans la marmite.'),
      cover, wait('ofe'),
      put('ugu', "Tinye ụgụ n'ofe.", 'Put the ugu leaves in the soup.', "Mets les feuilles d'ugu dans la soupe.", 'green',
        { en: 'Ugu goes in last: two or three minutes, then take the pot off the fire.', fr: "L'ugu va en dernier : deux ou trois minutes, puis retire la marmite du feu." }),
      kee('ofe'), give('ofe'),
    ],
    method: [
      { en: 'Wash the meat; boil it with chopped onion, salt and seasoning. Add soaked stockfish and dried fish. Keep the stock.', fr: "Lave la viande ; fais-la bouillir avec oignon haché, sel et assaisonnement. Ajoute le stockfisch trempé et le poisson séché. Garde le bouillon." },
      { en: 'Mix the ground egusi with a little water (and some onion) into a thick paste.', fr: "Mélange l'égousi moulu avec un peu d'eau (et de l'oignon) en une pâte épaisse." },
      { en: "Warm the palm oil (don't bleach it), drop the paste in small scoops and fry, stirring little, until it forms lumps.", fr: "Chauffe l'huile de palme (sans la blanchir), mets la pâte par petites cuillerées et fais frire en remuant peu, jusqu'aux grumeaux." },
      { en: 'Pour in the stock with the meat and fish, add ground crayfish and pepper; season and simmer about 10 minutes.', fr: "Verse le bouillon avec la viande et le poisson, ajoute écrevisses moulues et piment ; assaisonne et laisse mijoter environ 10 minutes." },
      { en: 'Add the washed, sliced ugu leaves, cover for 2-3 minutes and take it off the fire. It is ready when the oil and egusi blend light yellow.', fr: "Ajoute les feuilles d'ugu lavées et coupées, couvre 2-3 minutes et retire du feu. C'est prêt quand l'huile et l'égousi se mélangent en jaune clair." },
    ],
    extra: { en: 'Real cooks also add: stockfish, dried fish, onion, seasoning cubes; some use bitter leaf instead of ugu.', fr: "Les vrais cuisiniers ajoutent aussi : stockfisch, poisson séché, oignon, cubes d'assaisonnement ; certains mettent des feuilles amères au lieu de l'ugu." },
  },
  {
    id: 'jollof', ig: 'Osikapa jollof', en: 'Jollof rice', fr: 'Riz jollof', icon: 'dish_jollof',
    from: { en: 'All of West Africa; Nigerian "party jollof" is famous for its smoky bottom', fr: "Toute l'Afrique de l'Ouest ; le « party jollof » nigérian est célèbre pour son fond fumé" },
    about: { en: 'Rice cooked IN a tomato-and-pepper stew so every grain turns orange-red. Nigerians use long-grain parboiled rice. At parties it is cooked over firewood, and the slightly burnt crust at the bottom of the pot ("bottom pot") is everyone\'s favourite part.',
      fr: "Du riz cuit DANS une sauce tomate-piment pour que chaque grain devienne rouge orangé. Les Nigérians utilisent du riz étuvé à grains longs. Pour les fêtes, on le cuit au feu de bois, et la croûte un peu brûlée au fond de la marmite (« bottom pot ») est la partie préférée de tous." },
    served: { en: 'with fried chicken, fried plantain (dodo) and salad', fr: 'avec du poulet frit, des bananes plantains frites (dodo) et de la salade' },
    buy: ['okuko', 'mmanu_opapa', 'yabasi', 'tomato', 'osikapa'],
    steps: [
      fire,
      put('okuko', "Tinye anụ ọkụkọ n'ite.", 'Put the chicken in the pot.', 'Mets le poulet dans la marmite.', 'broth',
        { en: 'Boil the chicken with onion, thyme and curry: the stock will cook the rice.', fr: 'Fais bouillir le poulet avec oignon, thym et curry : le bouillon cuira le riz.' }),
      put('mmanu_opapa', "Tinye mmanụ ọpapa n'ite.", 'Put the groundnut oil in the pot.', "Mets l'huile d'arachide dans la marmite.", 'oil'),
      put('yabasi', "Tinye yabasi n'ite.", 'Put the onions in the pot.', 'Mets les oignons dans la marmite.', undefined,
        { en: 'Fry the sliced onions in the oil until soft.', fr: "Fais revenir les oignons émincés dans l'huile jusqu'à ce qu'ils soient tendres." }),
      put('tomato', "Tinye tomato n'ite.", 'Put the tomatoes in the pot.', 'Mets les tomates dans la marmite.', 'red',
        { en: 'Blend tomatoes and red peppers and fry the paste until the raw taste is gone.', fr: "Mixe tomates et poivrons rouges et fais frire la pâte jusqu'à ce que le goût cru disparaisse." }),
      put('pepper', "Tinye ose n'ite.", 'Put pepper in the pot.', 'Mets du piment dans la marmite.'),
      put('osikapa', "Tinye osikapa n'ite.", 'Put the rice in the pot.', 'Mets le riz dans la marmite.', 'jollof',
        { en: 'Washed parboiled rice goes into the stew with the stock; stir so every grain turns red.', fr: 'Le riz étuvé lavé va dans la sauce avec le bouillon ; remue pour que chaque grain devienne rouge.' }),
      { ...cover, tip: { en: 'Cover tightly (cooks put foil under the lid) and cook on low heat: the rice steams.', fr: "Couvre bien (on met du papier alu sous le couvercle) et cuis à feu doux : le riz cuit à la vapeur." } },
      wait('nri'), kee('nri'), give('nri'),
    ],
    method: [
      { en: 'Season and boil the chicken with onion, thyme, curry and bay leaves; keep the stock. Fry or grill the chicken.', fr: "Assaisonne et fais bouillir le poulet avec oignon, thym, curry et laurier ; garde le bouillon. Fais frire ou griller le poulet." },
      { en: 'Blend tomatoes, red bell peppers (tatashe), scotch bonnet and onion.', fr: 'Mixe tomates, poivrons rouges (tatashe), piment scotch bonnet et oignon.' },
      { en: 'Fry sliced onion in oil, add tomato paste, then the blend; cook it down until the raw taste is gone.', fr: "Fais revenir l'oignon dans l'huile, ajoute le concentré de tomate puis le mélange ; laisse réduire jusqu'à ce que le goût cru disparaisse." },
      { en: 'Add stock, seasoning and the washed parboiled rice; stir well so the rice takes the colour.', fr: 'Ajoute le bouillon, l\'assaisonnement et le riz étuvé lavé ; remue bien pour que le riz prenne la couleur.' },
      { en: 'Cover tightly and cook on low heat until soft. Let the bottom brown a little at the end for the smoky "party" taste.', fr: 'Couvre bien et cuis à feu doux. Laisse le fond dorer un peu à la fin pour le goût fumé « party ».' },
    ],
    extra: { en: 'Real cooks also add: red bell peppers, tomato paste, thyme, curry, bay leaves, stock cubes.', fr: 'Les vrais cuisiniers ajoutent aussi : poivrons rouges, concentré de tomate, thym, curry, laurier, cubes de bouillon.' },
  },
  {
    id: 'onugbu', ig: 'Ofe onugbu', en: 'Bitterleaf soup', fr: 'Soupe aux feuilles amères', icon: 'dish_onugbu',
    from: { en: 'An Igbo classic, best known from Anambra', fr: "Un classique igbo, surtout connu de l'Anambra" },
    about: { en: 'A soup of bitter leaves, thickened with cocoyam (ede) that is boiled, pounded and melted into the pot. The leaves are washed and squeezed many times until only a gentle bitterness is left. Ogiri (fermented seeds) gives the old village taste.',
      fr: "Une soupe de feuilles amères, épaissie au macabo (ede) bouilli, pilé et fondu dans la marmite. On lave et presse les feuilles plusieurs fois jusqu'à ce qu'il ne reste qu'une légère amertume. L'ogiri (graines fermentées) donne le goût du village." },
    served: { en: 'with fufu (akpụ), pounded yam or eba', fr: "avec du foufou (akpụ), de l'igname pilée ou de l'eba" },
    buy: ['anu', 'okporoko', 'ede', 'mmanu', 'ayiya', 'onugbu'],
    steps: [
      fire,
      put('anu', "Tinye anụ n'ite.", 'Put the meat in the pot.', 'Mets la viande dans la marmite.', 'broth',
        { en: 'Boil the meat with onion and salt: the stock.', fr: "Fais bouillir la viande avec oignon et sel : le bouillon." }),
      put('okporoko', "Tinye okporoko n'ite.", 'Put the stockfish in the pot.', 'Mets le stockfisch dans la marmite.', undefined,
        { en: 'Stockfish is soaked first, then cooked with the meat until soft.', fr: "Le stockfisch est d'abord trempé, puis cuit avec la viande jusqu'à ce qu'il soit tendre." }),
      put('ede', "Tinye ede n'ite.", 'Put the cocoyam in the pot.', 'Mets le macabo dans la marmite.', 'cocoyam',
        { en: 'Boiled, pounded cocoyam goes in small lumps and melts: it thickens the soup.', fr: 'Le macabo bouilli et pilé va par petits morceaux et fond : il épaissit la soupe.' }),
      put('mmanu', "Tinye mmanụ n'ite.", 'Put the palm oil in the pot.', "Mets l'huile de palme dans la marmite.", 'oil'),
      put('ayiya', "Tinye ayịya n'ite.", 'Put the crayfish in the pot.', 'Mets les écrevisses dans la marmite.'),
      cover, wait('ofe'),
      put('onugbu', "Tinye onugbu n'ofe.", 'Put the bitter leaves in the soup.', 'Mets les feuilles amères dans la soupe.', 'onugbu',
        { en: 'The washed, squeezed bitter leaves go in last and boil about five minutes.', fr: 'Les feuilles amères lavées et pressées vont en dernier et bouillent environ cinq minutes.' }),
      kee('ofe'), give('ofe'),
    ],
    method: [
      { en: 'Wash the bitter leaves, squeezing them in water again and again (or parboil them) until only a little bitterness is left.', fr: "Lave les feuilles amères en les pressant dans l'eau encore et encore (ou blanchis-les) jusqu'à ce qu'il ne reste qu'un peu d'amertume." },
      { en: 'Boil the meat and soaked stockfish with onion, salt and seasoning until tender.', fr: "Fais bouillir la viande et le stockfisch trempé avec oignon, sel et assaisonnement jusqu'à ce qu'ils soient tendres." },
      { en: 'Boil the cocoyam, peel it and pound it to a smooth paste.', fr: 'Fais bouillir le macabo, épluche-le et pile-le en pâte lisse.' },
      { en: 'Add palm oil, crayfish, pepper and ogiri to the stock, then the cocoyam in small lumps; cover and let them melt.', fr: "Ajoute huile de palme, écrevisses, piment et ogiri au bouillon, puis le macabo par petits morceaux ; couvre et laisse fondre." },
      { en: 'Add the bitter leaves, boil about 5 minutes, add salt to taste.', fr: 'Ajoute les feuilles amères, fais bouillir environ 5 minutes, sale à ton goût.' },
    ],
    extra: { en: 'Real cooks also add: ogiri, pepper, dried fish, seasoning cubes; some thicken with achi instead of cocoyam.', fr: "Les vrais cuisiniers ajoutent aussi : ogiri, piment, poisson séché, cubes d'assaisonnement ; certains épaississent à l'achi au lieu du macabo." },
  },
];

const DISHES_OF: Record<string, Dish[]> = { igbo: DISHES, yoruba: YO_DISHES, hausa: HA_DISHES, swahili: SW_DISHES, zulu: ZU_DISHES, twi: TW_DISHES, lingala: LN_DISHES, shona: SN_DISHES, chichewa: NY_DISHES, wolof: WO_DISHES, somali: SO_DISHES, moore: MO_DISHES, amharic: AM_DISHES };
const INGREDIENTS_OF: Record<string, Record<string, Ingredient>> = { igbo: INGREDIENTS, yoruba: YO_INGREDIENTS, hausa: HA_INGREDIENTS, swahili: SW_INGREDIENTS, zulu: ZU_INGREDIENTS, twi: TW_INGREDIENTS, lingala: LN_INGREDIENTS, shona: SN_INGREDIENTS, chichewa: NY_INGREDIENTS, wolof: WO_INGREDIENTS, somali: SO_INGREDIENTS, moore: MO_INGREDIENTS, amharic: AM_INGREDIENTS };
export const dishById = (id: string, lang = 'igbo') => { const l = DISHES_OF[lang] ?? DISHES; return l.find(d => d.id === id) ?? l[0]; };
export const ingredientsOf = (lang = 'igbo') => INGREDIENTS_OF[lang] ?? INGREDIENTS;
export const iconOf = (id: string, lang = 'igbo') => `/world/${DISHES_OF[lang] ? lang : 'igbo'}/food/${id}.webp`;
/** whose kitchen: art, the cook, and the few words LiveCook says (native review) */
export interface CookKit { base: string; cook: string; who: string; no: string; go: string; thanks: string; names: Record<string, string> }
export const COOK_KIT: Record<string, CookKit> = {
  igbo: { base: '/world/igbo/live', cook: '/world/igbo/talk/woman', who: 'Nne', no: 'Mba!', go: 'Ka anyị sie ya!', thanks: 'Daalụ!',
    names: { yam: 'ji', wood: 'nkụ', salt: 'nnu', pepper: 'ose', plate: 'efere', pot: 'ite', fire: 'ọkụ', table: 'tebụl', nne: 'Nne' } },
  yoruba: { base: '/world/yoruba/live', cook: '/world/yoruba/talk/maami', who: 'Màámi', no: 'Rárá!', go: 'Ẹ jẹ́ ká se é!', thanks: 'Ẹ ṣé!',
    names: { yam: 'iṣu', wood: 'igi', salt: 'iyọ̀', pepper: 'ata', plate: 'àwo', pot: 'ìkòkò', fire: 'iná', table: 'tábìlì', nne: 'Màámi' } },
  hausa: { base: '/world/hausa/live', cook: '/world/hausa/talk/inna', who: 'Inna', no: "A'a!", go: 'Mu dafa!', thanks: 'Na gode!',
    names: { yam: 'doya', wood: 'itace', salt: 'gishiri', pepper: 'barkono', plate: 'faranti', pot: 'tukunya', fire: 'wuta', table: 'tebur', nne: 'Inna' } },
  swahili: { base: '/world/swahili/live', cook: '/world/swahili/talk/mama', who: 'Mama', no: 'Hapana!', go: 'Tupike!', thanks: 'Asante!',
    names: { yam: 'kiazi kikuu', wood: 'kuni', salt: 'chumvi', pepper: 'pilipili', plate: 'sahani', pot: 'sufuria', fire: 'moto', table: 'meza', nne: 'Mama' } },
  zulu: { base: '/world/zulu/live', cook: '/world/zulu/talk/mama', who: 'Mama', no: 'Cha!', go: 'Sipheke!', thanks: 'Ngiyabonga!',
    names: { yam: 'idumbe', wood: 'izinkuni', salt: 'usawoti', pepper: 'upelepele', plate: 'ipuleti', pot: 'ibhodwe', fire: 'umlilo', table: 'itafula', nne: 'Mama' } },
};
COOK_KIT.twi = { base: '/world/twi/live', cook: '/world/twi/talk/mama', who: 'Maame', no: 'Daabi!', go: 'Yɛnnoa!', thanks: 'Medaase!',
  names: { yam: 'bayerɛ', wood: 'nnyina', salt: 'nkyene', pepper: 'mako', plate: 'prɛte', pot: 'kuku', fire: 'gya', table: 'ɛpono', nne: 'Maame' } };
COOK_KIT.lingala = { base: '/world/lingala/live', cook: '/world/lingala/talk/mama', who: 'Mama', no: 'Te!', go: 'Tolamba!', thanks: 'Matondi!',
  names: { yam: 'mbala', wood: 'nkoni', salt: 'mungwa', pepper: 'pilipili', plate: 'sani', pot: 'nzungu', fire: 'moto', table: 'mesa', nne: 'Mama' } };
COOK_KIT.shona = { base: '/world/shona/live', cook: '/world/shona/talk/mama', who: 'Amai', no: 'Kwete!', go: 'Ngatibike!', thanks: 'Tatenda!',
  names: { yam: 'dhumbe', wood: 'huni', salt: 'munyu', pepper: 'mhiripiri', plate: 'ndiro', pot: 'hari', fire: 'moto', table: 'tafura', nne: 'Amai' } };
COOK_KIT.chichewa = { base: '/world/chichewa/live', cook: '/world/chichewa/talk/mama', who: 'Amayi', no: 'Ayi!', go: 'Tiphike!', thanks: 'Zikomo!',
  names: { yam: 'mbatata', wood: 'nkhuni', salt: 'mchere', pepper: 'tsabola', plate: 'mbale', pot: 'mphika', fire: 'moto', table: 'tebulo', nne: 'Amayi' } };
COOK_KIT.wolof = { base: '/world/wolof/live', cook: '/world/wolof/talk/mama', who: 'Yaay', no: 'Déedéet!', go: 'Nanu togg!', thanks: 'Jërëjëf!',
  names: { yam: 'pombiteer', wood: 'matt', salt: 'xorom', pepper: 'kaani', plate: 'ndab', pot: 'cin', fire: 'safara', table: 'taabal', nne: 'Yaay' } };
COOK_KIT.somali = { base: '/world/somali/live', cook: '/world/somali/talk/mama', who: 'Hooyo', no: 'Maya!', go: 'Aan karinno!', thanks: 'Mahadsanid!',
  names: { yam: 'baradho', wood: 'xaabo', salt: 'cusbo', pepper: 'basbaas', plate: 'saxan', pot: 'dheri', fire: 'dab', table: 'miis', nne: 'Hooyo' } };
COOK_KIT.moore = { base: '/world/moore/live', cook: '/world/moore/talk/mama', who: 'Ma', no: 'Ayo!', go: 'Wa tɩ d dʋg!', thanks: 'Barka!',
  names: { yam: 'ku', wood: 'raado', salt: 'yamsem', pepper: 'kipare', plate: 'laase', pot: 'rʋko', fire: 'bugum', table: 'taable', nne: 'Ma' } };
COOK_KIT.amharic = { base: '/world/amharic/live', cook: '/world/amharic/talk/mama', who: 'Emama', no: 'አይ!', go: 'እናብስል!', thanks: 'አመሰግናለሁ!',
  names: { yam: 'ድንች', wood: 'እንጨት', salt: 'ጨው', pepper: 'በርበሬ', plate: 'ሳህን', pot: 'ድስት', fire: 'እሳት', table: 'ጠረጴዛ', nne: 'እማማ' } };
export const cookKit = (lang = 'igbo') => COOK_KIT[lang] ?? COOK_KIT.igbo;
