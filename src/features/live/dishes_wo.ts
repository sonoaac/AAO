// Wolof dishes cooked with Yaay inside stage 6 lessons (12/16; LiveCook, same engine as Igbo's dishes.ts). Each one in
// its real order, simplified to one pot like the Igbo ones; `tip` = the real cooking tip, `method` = the full recipe.
// Sources: notes/wolof-dishes.md. Every Wolof line needs native review. Commands are the stage 6 kitchen lines
// (Tegal matt ci safara si, Sottil xorom ci cin li), singular imperatives, so they fit anyone.
import type { Dish, DishStep, Ingredient, PotLook } from './dishes';

type T = { en: string; fr: string };
const wo = (id: string, name: string, en: string, fr: string, price = 20, words: string[] = []): Ingredient =>
  ({ id, ig: name, en, fr, stall: 'veg', price, words });

/** Yaay's basket. Salt (xorom), hot pepper (kaani) and firewood (matt) are in the kitchen. */
export const WO_INGREDIENTS: Record<string, Ingredient> = {
  ceeb: wo('ceeb', 'ceeb', 'broken rice', 'riz brisé'),
  jen: wo('jen', 'jën', 'fish', 'poisson'),
  soble: wo('soble', 'soble', 'onions', 'oignons'),
  tamaate: wo('tamaate', 'tamaate', 'tomatoes', 'tomates'),
  diw: wo('diw', 'diw', 'cooking oil', 'huile'),
  ginaar: wo('ginaar', 'ginaar', 'chicken', 'poulet'),
  limon: wo('limon', 'limon', 'limes', 'citrons verts'),
  yapp: wo('yapp', 'yàpp', 'meat', 'viande'),
  gerte: wo('gerte', 'gerte', 'groundnut paste', "pâte d'arachide"),
  dugub: wo('dugub', 'dugub', 'millet flour', 'farine de mil'),
};

const fire: DishStep = { goal: 'fire:wood', ig: 'Tegal matt ci safara si.', en: 'Put firewood on the fire.', fr: 'Mets du bois dans le feu.' };
const put = (ing: string, ig: string, en: string, fr: string, look?: PotLook, tip?: T): DishStep => ({ goal: `pot:${ing}`, ig, en, fr, look, tip });
const cover = (tip?: T): DishStep => ({ goal: 'cover', ig: 'Muural cin li.', en: 'Cover the pot.', fr: 'Couvre la marmite.', tip });
const wait: DishStep = { goal: 'cooked', ig: 'Xaar tuuti!', en: 'Wait a little!', fr: 'Attends un peu !' };
const kee = (tip?: T): DishStep => ({ goal: 'kee', tip, ig: 'Ñor na! Jëlal ndab.', en: 'It is cooked! Take a plate.', fr: "C'est cuit ! Prends une assiette." });
const give: DishStep = { goal: 'give', ig: 'Jox ma ndab li, su la neexee.', en: 'Give me the plate, please.', fr: "Donne-moi l'assiette, s'il te plaît." };
const salt = put('salt', 'Sottil xorom ci cin li.', 'Put salt in the pot.', 'Mets du sel dans la marmite.');
const oil = put('diw', 'Sottil diw ci cin li.', 'Pour the oil into the pot.', "Verse l'huile dans la marmite.", 'oil');
const onion = put('soble', 'Tegal soble yi ci cin li.', 'Put the onions in the pot.', 'Mets les oignons dans la marmite.');
const tomato = put('tamaate', 'Tegal tamaate yi.', 'Put the tomatoes in.', 'Mets les tomates.', 'red');

export const WO_DISHES: Dish[] = [
  {
    id: 'ceebujen', ig: 'Ceebu jën', en: 'Rice with fish', fr: 'Riz au poisson (thiéboudienne)', icon: 'dish_ceebujen',
    from: { en: 'Saint-Louis and all of Senegal: the national dish (UNESCO heritage since 2021)', fr: "Saint-Louis et tout le Sénégal : le plat national (patrimoine de l'UNESCO depuis 2021)" },
    about: { en: 'Fish is cooked in a red tomato sauce with vegetables (carrot, cabbage, cassava, aubergine); then the fish and vegetables come out and the broken rice cooks in that broth, so it turns red and full of taste.',
      fr: "Le poisson cuit dans une sauce tomate rouge avec des légumes (carotte, chou, manioc, aubergine) ; puis on retire poisson et légumes et le riz brisé cuit dans ce bouillon, qui le rend rouge et plein de goût." },
    served: { en: 'on one big shared plate, the fish and vegetables on top of the rice', fr: 'dans un grand plat partagé, poisson et légumes sur le riz' },
    buy: ['jen', 'soble', 'tamaate', 'diw', 'ceeb'],
    steps: [
      fire,
      oil,
      onion,
      tomato,
      put('jen', 'Tegal jën wi ci cin li.', 'Put the fish in the pot.', 'Mets le poisson dans la marmite.', 'red',
        { en: 'The fish is stuffed with rof: parsley, garlic, chilli and onion pounded together.', fr: "Le poisson est farci de rof : persil, ail, piment et oignon pilés ensemble." }),
      salt,
      cover({ en: 'Let the fish and vegetables simmer, then lift them out and keep them warm.', fr: 'Laisse mijoter le poisson et les légumes, puis retire-les et garde-les au chaud.' }),
      put('ceeb', 'Tegal ceeb bi ci cin li.', 'Put the rice in the pot.', 'Mets le riz dans la marmite.', 'rice',
        { en: 'Wash the broken rice first; it cooks in the red broth until it has drunk it all.', fr: "Lave d'abord le riz brisé ; il cuit dans le bouillon rouge jusqu'à l'avoir tout bu." }),
      wait,
      kee({ en: 'Spread the rice on the plate, put the fish and vegetables on top. The crust at the bottom of the pot (xoon) is the best part.', fr: 'Étale le riz dans le plat, pose le poisson et les légumes dessus. La croûte au fond de la marmite (xoon) est le meilleur morceau.' }),
      give,
    ],
    method: [
      { en: 'Stuff the fish with rof (parsley, garlic, chilli, onion). Fry onion in oil, add tomato paste and water.', fr: "Farcis le poisson de rof (persil, ail, piment, oignon). Fais revenir l'oignon dans l'huile, ajoute le concentré de tomate et l'eau." },
      { en: 'Cook the fish and vegetables in that sauce, then take them out.', fr: 'Cuis le poisson et les légumes dans cette sauce, puis retire-les.' },
      { en: 'Steam or cook the washed broken rice in the broth until soft; serve with the fish and vegetables on top.', fr: 'Cuis le riz brisé lavé dans le bouillon (ou à la vapeur au-dessus) ; sers avec le poisson et les légumes dessus.' },
    ],
    extra: { en: 'Ceebu jën is eaten together from one plate, each person from the part in front of them, with the right hand or a spoon.', fr: 'Le ceebu jën se mange ensemble dans un seul plat, chacun devant soi, de la main droite ou à la cuillère.' },
  },
  {
    id: 'yassa', ig: 'Yàssa ginaar', en: 'Chicken yassa', fr: 'Yassa au poulet', icon: 'dish_yassa',
    from: { en: 'Casamance in the south, now loved all over Senegal', fr: 'La Casamance au sud, aujourd’hui aimé dans tout le Sénégal' },
    about: { en: 'Chicken is left in lime juice, mustard and lots of sliced onions, browned, then cooked slowly in the onions until they are soft, golden and a little sour.',
      fr: "Le poulet marine dans le jus de citron vert, la moutarde et beaucoup d'oignons émincés, il est doré puis cuit doucement dans les oignons jusqu'à ce qu'ils soient fondants, dorés et un peu acides." },
    served: { en: 'with white rice', fr: 'avec du riz blanc' },
    buy: ['ginaar', 'soble', 'limon', 'diw'],
    steps: [
      fire,
      oil,
      put('ginaar', 'Tegal ginaar gi ci cin li.', 'Put the chicken in the pot.', 'Mets le poulet dans la marmite.', 'broth',
        { en: 'The chicken sat for hours (or all night) in lime juice and onions; brown it first.', fr: "Le poulet a mariné des heures (ou toute la nuit) dans le citron et les oignons ; fais-le dorer d'abord." }),
      put('soble', 'Tegal soble yi ci cin li.', 'Put the onions in the pot.', 'Mets les oignons dans la marmite.', 'yassa'),
      put('limon', 'Tegal limon bi.', 'Put the lime in.', 'Mets le citron vert.', 'yassa'),
      salt,
      cover({ en: 'Cook slowly for about 30 minutes, until the onions melt.', fr: "Cuis doucement environ 30 minutes, jusqu'à ce que les oignons fondent." }),
      wait,
      kee({ en: 'Rice on the plate, the chicken on top, then the onions over everything.', fr: 'Le riz dans le plat, le poulet dessus, puis les oignons sur le tout.' }),
      give,
    ],
    method: [
      { en: 'Marinate the chicken with lime juice, mustard, salt, pepper and many sliced onions.', fr: "Fais mariner le poulet avec le jus de citron vert, la moutarde, du sel, du poivre et beaucoup d'oignons émincés." },
      { en: 'Brown (or grill) the chicken; fry the onions from the marinade until golden.', fr: "Fais dorer (ou griller) le poulet ; fais revenir les oignons de la marinade jusqu'à ce qu'ils soient dorés." },
      { en: 'Put the chicken back with the marinade and a little water; simmer until tender.', fr: "Remets le poulet avec la marinade et un peu d'eau ; laisse mijoter jusqu'à ce qu'il soit tendre." },
    ],
    extra: { en: 'Yassa is also made with fish (yàssa jën) or meat (yàssa yàpp).', fr: 'Le yassa se fait aussi avec du poisson (yàssa jën) ou de la viande (yàssa yàpp).' },
  },
  {
    id: 'maafe', ig: 'Maafe', en: 'Groundnut stew', fr: "Mafé (sauce d'arachide)", icon: 'dish_maafe',
    from: { en: 'Senegal and its neighbours: groundnuts are the big crop of the Wolof heartland', fr: "Le Sénégal et ses voisins : l'arachide est la grande culture du pays wolof" },
    about: { en: 'Meat is browned with onion, then cooked in a sauce of tomato and groundnut paste (gerte) until the sauce is thick, orange-brown and the oil rises to the top.',
      fr: "La viande est dorée avec l'oignon, puis cuite dans une sauce de tomate et de pâte d'arachide (gerte) jusqu'à ce que la sauce soit épaisse, brun-orangé, et que l'huile remonte." },
    served: { en: 'with white rice', fr: 'avec du riz blanc' },
    buy: ['yapp', 'soble', 'tamaate', 'gerte', 'diw'],
    steps: [
      fire,
      oil,
      put('yapp', 'Tegal yàpp wi ci cin li.', 'Put the meat in the pot.', 'Mets la viande dans la marmite.', 'broth',
        { en: 'Brown the meat on every side first.', fr: "Fais d'abord dorer la viande de tous les côtés." }),
      onion,
      tomato,
      put('gerte', 'Tegal gerte gi. Yëngal ko!', 'Put the groundnut paste in. Stir it!', "Mets la pâte d'arachide. Remue-la !", 'maafe',
        { en: 'Melt the paste in a little warm water first so it does not burn at the bottom.', fr: "Délaie d'abord la pâte dans un peu d'eau tiède pour qu'elle n'attache pas au fond." }),
      salt,
      cover({ en: 'Simmer about 45 minutes, stirring now and then.', fr: 'Laisse mijoter environ 45 minutes en remuant de temps en temps.' }),
      wait,
      kee({ en: 'It is ready when the oil comes up on top of the sauce.', fr: "C'est prêt quand l'huile remonte à la surface de la sauce." }),
      give,
    ],
    method: [
      { en: 'Brown the meat in oil with onion; add tomato paste and water.', fr: "Fais dorer la viande dans l'huile avec l'oignon ; ajoute le concentré de tomate et l'eau." },
      { en: 'Stir in the groundnut paste, melted in warm water, and vegetables (cabbage, carrot, sweet potato).', fr: "Ajoute la pâte d'arachide délayée dans l'eau tiède et des légumes (chou, carotte, patate douce)." },
      { en: 'Simmer until thick and the oil rises; serve with rice.', fr: "Laisse mijoter jusqu'à ce que ce soit épais et que l'huile remonte ; sers avec du riz." },
    ],
    extra: { en: 'In Mali the same stew is called tigadegena. A spoon of hot pepper (kaani) on the side is common.', fr: 'Au Mali, ce plat s’appelle tigadegena. Une cuillère de piment (kaani) à côté est courante.' },
  },
  {
    id: 'ceere', ig: 'Ceere', en: 'Millet couscous', fr: 'Thiéré (couscous de mil)', icon: 'dish_ceere',
    from: { en: 'Wolof homes, especially for the evening meal and for Tamxarit and Tabaski', fr: 'Les foyers wolofs, surtout le soir et pour la Tamxarit et la Tabaski' },
    about: { en: 'Millet flour (dugub) is rolled by hand into small grains, then steamed in a pot with holes (the couscoussier) above boiling water, two or three times, until light.',
      fr: "La farine de mil (dugub) est roulée à la main en petits grains, puis cuite à la vapeur dans un couscoussier au-dessus de l'eau bouillante, deux ou trois fois, jusqu'à ce qu'elle soit légère." },
    served: { en: 'with a meat-and-bean sauce, or sweet with soow (curdled milk)', fr: 'avec une sauce viande-haricots, ou sucré avec du soow (lait caillé)' },
    buy: ['dugub'],
    steps: [
      fire,
      put('dugub', 'Tegal dugub bi ci cin li.', 'Put the millet in the pot.', 'Mets le mil dans la marmite.', 'ceere',
        { en: 'The pot holds boiling water; the millet sits in the steamer above it, never in the water.', fr: "La marmite contient l'eau bouillante ; le mil est dans le couscoussier au-dessus, jamais dans l'eau." }),
      cover({ en: 'Steam about 20 minutes, loosen the grains with your hands, then steam again.', fr: 'Cuis à la vapeur environ 20 minutes, aère les grains à la main, puis recommence.' }),
      wait,
      kee({ en: 'Fluff it up in a big bowl; for the sweet way, pour soow over it.', fr: 'Aère-le dans un grand bol ; pour la version sucrée, verse du soow dessus.' }),
      give,
    ],
    method: [
      { en: 'Roll the millet flour with a little water into small grains; sieve them.', fr: "Roule la farine de mil avec un peu d'eau en petits grains ; tamise-les." },
      { en: 'Steam above boiling water, loosen, steam again (two or three times).', fr: "Cuis à la vapeur au-dessus de l'eau bouillante, aère, recommence (deux ou trois fois)." },
      { en: 'Serve with a sauce, or with soow and sugar.', fr: 'Sers avec une sauce, ou avec du soow et du sucre.' },
    ],
    extra: { en: 'Laax is the same millet cooked as a thick porridge, also eaten with soow.', fr: 'Le laax est le même mil cuit en bouillie épaisse, lui aussi mangé avec du soow.' },
  },
];
