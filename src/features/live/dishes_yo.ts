// Yoruba dishes cooked with Màámi inside stage 6 lessons (12/11; LiveCook, same engine as Igbo's dishes.ts). Each one in
// its real order, simplified to one pot like the Igbo ones; `tip` = the real cooking tip, `method` = the full recipe.
// Sources: notes/yoruba-dishes.md. Every Yoruba line needs native review.
import type { Dish, DishStep, Ingredient, PotLook } from './dishes';

type T = { en: string; fr: string };
const yo = (id: string, name: string, en: string, fr: string, price = 20, words: string[] = []): Ingredient =>
  ({ id, ig: name, en, fr, stall: 'veg', price, words });

/** Màámi's basket. Salt (iyọ̀), pepper (ata), firewood (igi) and yam (iṣu) are in the kitchen. */
export const YO_INGREDIENTS: Record<string, Ingredient> = {
  ewedu: yo('ewedu', 'ẹ̀wẹ̀dú', 'jute leaves', 'feuilles de corète'),
  efo: yo('efo', 'ẹ̀fọ́', 'leafy greens (ẹ̀fọ́ tẹ̀tẹ̀ / ṣọkọ)', 'légumes verts'),
  iru: yo('iru', 'ìrú', 'locust beans', 'graines de néré fermentées'),
  crayfish: yo('crayfish', 'edé', 'crayfish', 'écrevisses séchées'),
  ewa: yo('ewa', 'ẹ̀wà lílọ̀', 'ground peeled beans', 'haricots moulus'),
  alubosa: yo('alubosa', 'àlùbọ́sà', 'onions', 'oignons'),
  epo: yo('epo', 'epo pupa', 'palm oil', 'huile de palme'),
  ewe: yo('ewe', 'ewé', 'wrapping leaves (ewé ẹ̀ran)', "feuilles d'emballage"),
  eran: yo('eran', 'ẹran', 'meat', 'viande', 50),
};

const fire: DishStep = { goal: 'fire:wood', ig: 'Jọ̀ọ́, fi igi sínú iná.', en: 'Please put firewood on the fire.', fr: "S'il te plaît, mets du bois dans le feu." };
const put = (ing: string, ig: string, en: string, fr: string, look?: PotLook, tip?: T): DishStep => ({ goal: `pot:${ing}`, ig, en, fr, look, tip });
const cover = (tip?: T): DishStep => ({ goal: 'cover', ig: 'Dé ìkòkò.', en: 'Cover the pot.', fr: 'Couvre la marmite.', tip });
const wait = (what: 'obe' | 'onje'): DishStep => what === 'obe'
  ? { goal: 'cooked', ig: 'Dúró! Ọbẹ̀ ń jinná.', en: 'Wait! The stew is cooking.', fr: 'Attends ! La sauce cuit.' }
  : { goal: 'cooked', ig: 'Dúró! Oúnjẹ ń jinná.', en: 'Wait! The food is cooking.', fr: 'Attends ! Le repas cuit.' };
const kee = (what: 'obe' | 'onje', tip?: T): DishStep => ({ goal: 'kee', tip,
  ig: what === 'obe' ? 'Ọbẹ̀ ti jinná! Mú àwo, kí o bu ọbẹ̀.' : 'Ó ti jinná! Mú àwo, kí o bu oúnjẹ.',
  en: what === 'obe' ? 'The stew is ready! Take a plate and dish it up.' : 'It is ready! Take a plate and dish it up.',
  fr: what === 'obe' ? 'La sauce est prête ! Prends une assiette et sers.' : "C'est prêt ! Prends une assiette et sers." });
const give = (what: 'obe' | 'onje'): DishStep => ({ goal: 'give', ig: `Jọ̀ọ́, fún mi ní ${what === 'obe' ? 'ọbẹ̀' : 'oúnjẹ'}.`,
  en: `Please give me the ${what === 'obe' ? 'stew' : 'food'}.`, fr: `Donne-moi ${what === 'obe' ? 'la sauce' : 'le repas'}, s'il te plaît.` });

export const YO_DISHES: Dish[] = [
  {
    id: 'iyan', ig: 'Ìyán', en: 'Pounded yam', fr: 'Igname pilée', icon: 'dish_iyan',
    from: { en: 'The feast food of Yorubaland, above all around Èkìtì and Ọ̀yọ́', fr: 'Le plat de fête du pays yoruba, surtout vers Èkìtì et Ọ̀yọ́' },
    about: { en: 'Yam is boiled until soft, then pounded in a tall wooden mortar (odó) with a long pestle (ọmọ odó) until it is smooth and stretchy. It is eaten by hand with a stew: pinch a little, roll it, dip it.',
      fr: "L'igname est bouillie jusqu'à ce qu'elle soit tendre, puis pilée dans un grand mortier (odó) avec un long pilon (ọmọ odó) jusqu'à devenir lisse et élastique. On la mange à la main avec une sauce : on en pince un peu, on roule, on trempe." },
    served: { en: 'with ẹ̀fọ́ rírò, ẹ̀gúsí or ọbẹ̀ ata', fr: "avec de l'ẹ̀fọ́ rírò, de l'ẹ̀gúsí ou de l'ọbẹ̀ ata" },
    buy: [],
    steps: [
      fire,
      put('yam', 'Fi iṣu sínú ìkòkò.', 'Put the yam in the pot.', "Mets l'igname dans la marmite.", 'water',
        { en: 'Peel the yam, cut it in pieces, rinse and cover with water. No salt for ìyán.', fr: "Épluche l'igname, coupe-la en morceaux, rince et couvre d'eau. Pas de sel pour l'ìyán." }),
      cover(), wait('onje'),
      kee('onje', { en: 'Pound the soft yam in the odó, adding a little hot water, until smooth with no lumps.', fr: "Pile l'igname tendre dans l'odó, avec un peu d'eau chaude, jusqu'à ce qu'elle soit lisse, sans grumeaux." }),
      give('onje'),
    ],
    method: [
      { en: 'Peel the yam, cut it into chunks and rinse them.', fr: "Épluche l'igname, coupe-la en morceaux et rince-les." },
      { en: 'Boil in water until a fork goes in easily (about 20 minutes).', fr: "Fais bouillir jusqu'à ce qu'une fourchette entre facilement (environ 20 minutes)." },
      { en: 'Drain, put the hot yam in the odó and pound with the ọmọ odó, turning and adding drops of hot water.', fr: "Égoutte, mets l'igname chaude dans l'odó et pile avec l'ọmọ odó, en retournant et en ajoutant quelques gouttes d'eau chaude." },
      { en: 'Pound until smooth and stretchy, then shape into balls and wrap to keep warm.', fr: 'Pile jusqu\'à ce que ce soit lisse et élastique, puis forme des boules et emballe-les pour les garder au chaud.' },
    ],
    extra: { en: 'Today many cooks use a yam pounder machine or pounded-yam flour (poundo).', fr: "Aujourd'hui, beaucoup utilisent une machine ou de la farine d'igname pilée (poundo)." },
  },
  {
    id: 'ewedu', ig: 'Àmàlà àti ẹ̀wẹ̀dú', en: 'Àmàlà with ẹ̀wẹ̀dú', fr: "Àmàlà à l'ẹ̀wẹ̀dú", icon: 'dish_amala',
    from: { en: 'The pride of Ìbàdàn and Ọ̀yọ́', fr: "La fierté d'Ìbàdàn et d'Ọ̀yọ́" },
    about: { en: 'Ẹ̀wẹ̀dú is a soup of jute leaves, cooked soft and whisked with a little broom (ìjábẹ̀) until it is smooth and slippery. Àmàlà is made by stirring èlùbọ́ (dried yam flour) into boiling water: it turns brown. Together, often with gbẹ̀gìrì bean soup and ọbẹ̀ ata, they are the famous Ìbàdàn plate.',
      fr: "L'ẹ̀wẹ̀dú est une soupe de feuilles de corète, cuites puis fouettées avec un petit balai (ìjábẹ̀) jusqu'à devenir lisses et gluantes. L'àmàlà se fait en remuant de l'èlùbọ́ (farine d'igname séchée) dans l'eau bouillante : elle devient brune. Ensemble, souvent avec la soupe gbẹ̀gìrì et l'ọbẹ̀ ata, c'est l'assiette célèbre d'Ìbàdàn." },
    served: { en: 'with gbẹ̀gìrì bean soup and ọbẹ̀ ata stew on the side', fr: "avec la soupe gbẹ̀gìrì et la sauce ọbẹ̀ ata à côté" },
    buy: ['ewedu', 'iru', 'crayfish'],
    steps: [
      fire,
      put('ewedu', 'Fi ẹ̀wẹ̀dú sínú ìkòkò.', 'Put the ẹ̀wẹ̀dú leaves in the pot.', "Mets les feuilles d'ẹ̀wẹ̀dú dans la marmite.", 'ewedu',
        { en: 'Pluck the leaves off the stems and wash them. Cook in a little water (some add a pinch of kán ún, potash, to keep them green).', fr: 'Détache les feuilles des tiges et lave-les. Cuis-les dans un peu d\'eau (certains ajoutent une pincée de kán ún, la potasse, pour garder la couleur).' }),
      wait('obe'),
      put('iru', 'Fi ìrú sínú ìkòkò.', 'Put the locust beans in the pot.', 'Mets les graines de néré dans la marmite.', undefined,
        { en: 'Whisk the soft leaves with the ìjábẹ̀, then add ìrú: the soft kind (ìrú pẹ̀tẹ̀) is best for ẹ̀wẹ̀dú.', fr: "Fouette les feuilles tendres avec l'ìjábẹ̀, puis ajoute l'ìrú : la sorte molle (ìrú pẹ̀tẹ̀) est la meilleure." }),
      put('crayfish', 'Fi edé sínú ìkòkò.', 'Put the crayfish in the pot.', 'Mets les écrevisses dans la marmite.'),
      put('salt', 'Fi iyọ̀ sínú ìkòkò.', 'Put salt in the pot.', 'Mets du sel dans la marmite.', undefined,
        { en: 'Salt goes in at the end. Cook a few minutes more, uncovered, so it stays green.', fr: 'Le sel va à la fin. Laisse cuire encore quelques minutes, sans couvercle, pour qu\'il reste vert.' }),
      kee('obe'), give('obe'),
    ],
    method: [
      { en: 'Pluck the ẹ̀wẹ̀dú leaves, wash them well; chop or blend on the lowest setting (not too smooth).', fr: "Détache les feuilles d'ẹ̀wẹ̀dú, lave-les bien ; hache-les ou mixe-les à faible vitesse (pas trop lisse)." },
      { en: 'Boil a little water, add the leaves (and a pinch of potash if you like) and cook until soft.', fr: "Fais bouillir un peu d'eau, ajoute les feuilles (et une pincée de potasse si tu veux) et cuis jusqu'à ce qu'elles soient tendres." },
      { en: 'Whisk with the ìjábẹ̀ until slippery, add ìrú and ground crayfish, then salt; about 10 minutes in all, uncovered.', fr: "Fouette avec l'ìjábẹ̀ jusqu'à ce que ce soit gluant, ajoute l'ìrú et les écrevisses moulues, puis le sel ; environ 10 minutes en tout, sans couvercle." },
      { en: 'Àmàlà: bring water to a rolling boil, stir in the èlùbọ́ quickly with a wooden spatula until smooth, add a little hot water, cover a few minutes and stir again.', fr: "Àmàlà : porte l'eau à gros bouillons, verse l'èlùbọ́ en remuant vite avec une spatule en bois jusqu'à ce que ce soit lisse, ajoute un peu d'eau chaude, couvre quelques minutes et remue encore." },
    ],
    extra: { en: 'Real cooks also serve gbẹ̀gìrì (bean soup) and ọbẹ̀ ata on the side: together it is called àbùlà.', fr: "Les vrais cuisiniers servent aussi le gbẹ̀gìrì (soupe de haricots) et l'ọbẹ̀ ata : ensemble, on appelle ça àbùlà." },
  },
  {
    id: 'moinmoin', ig: 'Mọ́ín-mọ́ín', en: 'Steamed bean pudding', fr: 'Pudding de haricots vapeur', icon: 'dish_moinmoin',
    from: { en: 'All over Yorubaland: breakfast with ẹ̀kọ, lunch with rice', fr: 'Dans tout le pays yoruba : au petit-déjeuner avec ẹ̀kọ, au déjeuner avec du riz' },
    about: { en: 'Beans are soaked, their skins rubbed off, and ground with pepper and onion. Palm oil and crayfish go in, then the mix is spooned into folded ewé ẹ̀ran leaves and steamed until it sets. The leaves give it its special smell.',
      fr: "Les haricots sont trempés, épluchés à la main, puis moulus avec piment et oignon. On ajoute huile de palme et écrevisses, puis on verse le mélange dans des feuilles d'ewé ẹ̀ran pliées et on cuit à la vapeur jusqu'à ce que ça prenne. Les feuilles lui donnent son parfum." },
    served: { en: 'with ẹ̀kọ (corn pap), or with jollof rice', fr: 'avec de l\'ẹ̀kọ (bouillie de maïs), ou avec du riz jollof' },
    buy: ['ewa', 'alubosa', 'epo', 'crayfish', 'ewe'],
    steps: [
      fire,
      put('ewa', 'Fi ẹ̀wà lílọ̀ sínú ìkòkò.', 'Put the ground beans in the pot.', 'Mets les haricots moulus dans la marmite.', 'beans',
        { en: 'Soak the beans, rub off every skin, and grind them smooth with a little water.', fr: "Fais tremper les haricots, enlève toutes les peaux, et mouds-les finement avec un peu d'eau." }),
      put('pepper', 'Fi ata sínú ìkòkò.', 'Put pepper in the pot.', 'Mets du piment dans la marmite.'),
      put('alubosa', 'Fi àlùbọ́sà sínú ìkòkò.', 'Put the onions in the pot.', 'Mets les oignons dans la marmite.'),
      put('epo', 'Fi epo pupa sínú ìkòkò.', 'Put the palm oil in the pot.', "Mets l'huile de palme dans la marmite.", 'moin',
        { en: 'Palm oil gives mọ́ín-mọ́ín its orange colour; mix it in well.', fr: "L'huile de palme donne au mọ́ín-mọ́ín sa couleur orange ; mélange bien." }),
      put('crayfish', 'Fi edé sínú ìkòkò.', 'Put the crayfish in the pot.', 'Mets les écrevisses dans la marmite.'),
      put('ewe', 'Fi ewé sínú ìkòkò.', 'Put the leaves in the pot.', 'Mets les feuilles dans la marmite.', 'wraps',
        { en: 'Spoon the mix into ewé ẹ̀ran leaves folded into cones, tie them, and stand them in the pot over a little water.', fr: "Verse le mélange dans des feuilles d'ewé ẹ̀ran pliées en cônes, ferme-les, et pose-les dans la marmite au-dessus d'un peu d'eau." }),
      cover({ en: 'Cover well: mọ́ín-mọ́ín steams for about 45 minutes to an hour.', fr: "Couvre bien : le mọ́ín-mọ́ín cuit à la vapeur 45 minutes à une heure." }),
      wait('onje'), kee('onje'), give('onje'),
    ],
    method: [
      { en: 'Soak black-eyed or brown beans, rub off the skins and rinse until white.', fr: 'Fais tremper les haricots, frotte pour enlever les peaux et rince jusqu\'à ce qu\'ils soient blancs.' },
      { en: 'Blend with red bell pepper (tàtàṣé), scotch bonnet (ata rodo) and onion, adding a little water.', fr: 'Mixe avec du poivron rouge (tàtàṣé), du piment (ata rodo) et de l\'oignon, avec un peu d\'eau.' },
      { en: 'Stir in palm oil (or vegetable oil), ground crayfish, salt and seasoning; add warm water until it pours.', fr: "Ajoute l'huile de palme (ou végétale), les écrevisses moulues, le sel et l'assaisonnement ; ajoute de l'eau tiède jusqu'à ce que ça coule." },
      { en: 'Spoon into folded ewé ẹ̀ran leaves (or foil / tins), steam 45-60 minutes until firm.', fr: "Verse dans des feuilles d'ewé ẹ̀ran pliées (ou papier alu / moules), cuis à la vapeur 45 à 60 minutes jusqu'à ce que ce soit ferme." },
    ],
    extra: { en: 'Real cooks also add: boiled egg, flaked fish or corned beef inside.', fr: 'Les vrais cuisiniers ajoutent aussi : œuf dur, poisson émietté ou corned-beef à l\'intérieur.' },
  },
  {
    id: 'eforiro', ig: 'Ẹ̀fọ́ rírò', en: 'Rich vegetable stew', fr: 'Ragoût de légumes', icon: 'dish_eforiro',
    from: { en: 'Yoruba homes everywhere: the Sunday family stew', fr: 'Dans tous les foyers yoruba : le ragoût familial du dimanche' },
    about: { en: '"Ẹ̀fọ́ rírò" means "stirred greens". Leafy greens are cooked in a pepper stew fried in palm oil, with meat, fish, ìrú and crayfish. The greens go in last and cook only two or three minutes, so they stay bright.',
      fr: "« Ẹ̀fọ́ rírò » veut dire « légumes remués ». Des légumes verts cuits dans une sauce pimentée frite à l'huile de palme, avec viande, poisson, ìrú et écrevisses. Les feuilles vont en dernier et cuisent deux ou trois minutes, pour rester vertes." },
    served: { en: 'with ìyán, àmàlà, ẹ̀bà or rice', fr: "avec de l'ìyán, de l'àmàlà, de l'ẹ̀bà ou du riz" },
    buy: ['eran', 'epo', 'alubosa', 'iru', 'crayfish', 'efo'],
    steps: [
      fire,
      put('eran', 'Fi ẹran sínú ìkòkò.', 'Put the meat in the pot.', 'Mets la viande dans la marmite.', 'broth',
        { en: 'Boil the meat (and stockfish or ponmo) with onion and salt first: keep the stock.', fr: "Fais d'abord bouillir la viande (et le stockfisch ou le ponmo) avec oignon et sel : garde le bouillon." }),
      put('epo', 'Fi epo pupa sínú ìkòkò.', 'Put the palm oil in the pot.', "Mets l'huile de palme dans la marmite.", 'oil'),
      put('alubosa', 'Fi àlùbọ́sà sínú ìkòkò.', 'Put the onions in the pot.', 'Mets les oignons dans la marmite.'),
      put('iru', 'Fi ìrú sínú ìkòkò.', 'Put the locust beans in the pot.', 'Mets les graines de néré dans la marmite.', undefined,
        { en: 'Fry the onions and ìrú in the oil for a minute: that is the smell of a Yoruba kitchen.', fr: "Fais revenir les oignons et l'ìrú dans l'huile une minute : c'est l'odeur d'une cuisine yoruba." }),
      put('pepper', 'Fi ata sínú ìkòkò.', 'Put the pepper in the pot.', 'Mets le piment dans la marmite.', 'red',
        { en: 'Coarsely blended tàtàṣé, ata rodo and onion, boiled until dry, then fried in the oil.', fr: "Tàtàṣé, ata rodo et oignon mixés grossièrement, réduits jusqu'à sécher, puis frits dans l'huile." }),
      put('crayfish', 'Fi edé sínú ìkòkò.', 'Put the crayfish in the pot.', 'Mets les écrevisses dans la marmite.'),
      cover(), wait('obe'),
      put('efo', 'Fi ẹ̀fọ́ sínú ọbẹ̀.', 'Put the greens in the stew.', 'Mets les légumes verts dans la sauce.', 'efo',
        { en: 'The washed, chopped greens go in last: stir, two or three minutes, then off the fire.', fr: 'Les feuilles lavées et coupées vont en dernier : remue, deux ou trois minutes, puis retire du feu.' }),
      kee('obe'), give('obe'),
    ],
    method: [
      { en: 'Coarsely blend red bell peppers (tàtàṣé), scotch bonnets (ata rodo) and onion; boil until the water is gone.', fr: "Mixe grossièrement poivrons rouges (tàtàṣé), piments (ata rodo) et oignon ; fais bouillir jusqu'à ce que l'eau parte." },
      { en: 'Season and boil the meats (beef, shaki, ponmo) and stockfish; keep the stock.', fr: 'Assaisonne et fais bouillir les viandes (bœuf, shaki, ponmo) et le stockfisch ; garde le bouillon.' },
      { en: 'Heat palm oil, fry sliced onion and ìrú, add the pepper mix and fry 10 minutes.', fr: "Chauffe l'huile de palme, fais revenir oignon émincé et ìrú, ajoute le mélange pimenté et fais frire 10 minutes." },
      { en: 'Add the meats, a little stock, ground crayfish and seasoning; simmer.', fr: 'Ajoute les viandes, un peu de bouillon, les écrevisses moulues et l\'assaisonnement ; laisse mijoter.' },
      { en: 'Stir in the washed, chopped greens (ẹ̀fọ́ tẹ̀tẹ̀, ṣọkọ or spinach), cook 2-3 minutes and serve.', fr: 'Ajoute les feuilles lavées et coupées (ẹ̀fọ́ tẹ̀tẹ̀, ṣọkọ ou épinards), cuis 2-3 minutes et sers.' },
    ],
    extra: { en: 'Real cooks also add: shaki (tripe), ponmo (cow skin), dried fish, seasoning cubes.', fr: 'Les vrais cuisiniers ajoutent aussi : shaki (tripes), ponmo (peau de bœuf), poisson séché, cubes d\'assaisonnement.' },
  },
];
