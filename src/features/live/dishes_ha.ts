// Hausa dishes cooked with Inna inside stage 6 lessons (12/13; LiveCook, same engine as Igbo's dishes.ts). Each one in
// its real order, simplified to one pot like the Igbo ones; `tip` = the real cooking tip, `method` = the full recipe.
// Sources: notes/hausa-dishes.md. Every Hausa line needs native review. Commands are imperatives (same for anyone).
import type { Dish, DishStep, Ingredient, PotLook } from './dishes';

type T = { en: string; fr: string };
const ha = (id: string, name: string, en: string, fr: string, price = 20, words: string[] = []): Ingredient =>
  ({ id, ig: name, en, fr, stall: 'veg', price, words });

/** Inna's basket. Salt (gishiri), pepper (barkono), firewood (itace) and yam (doya) are in the kitchen. */
export const HA_INGREDIENTS: Record<string, Ingredient> = {
  shinkafa: ha('shinkafa', 'shinkafa', 'rice', 'riz'),
  wake: ha('wake', 'wake (niƙaƙƙe)', 'ground peeled beans', 'haricots moulus'),
  mangyada: ha('mangyada', 'man gyaɗa', 'groundnut oil', "huile d'arachide"),
  kuka: ha('kuka', 'kuka', 'ground baobab leaves', 'feuilles de baobab en poudre'),
  daddawa: ha('daddawa', 'daddawa', 'locust bean cakes', 'soumbala (graines de néré)'),
  albasa: ha('albasa', 'albasa', 'onions', 'oignons'),
  nama: ha('nama', 'nama', 'meat', 'viande', 50),
};

const fire: DishStep = { goal: 'fire:wood', ig: 'Don Allah, sa itace cikin wuta.', en: 'Please put firewood on the fire.', fr: "S'il te plaît, mets du bois dans le feu." };
const put = (ing: string, ig: string, en: string, fr: string, look?: PotLook, tip?: T): DishStep => ({ goal: `pot:${ing}`, ig, en, fr, look, tip });
const cover = (tip?: T): DishStep => ({ goal: 'cover', ig: 'Rufe tukunya.', en: 'Cover the pot.', fr: 'Couvre la marmite.', tip });
const wait = (what: 'miya' | 'abinci'): DishStep => what === 'miya'
  ? { goal: 'cooked', ig: 'Jira! Miya tana dahuwa.', en: 'Wait! The soup is cooking.', fr: 'Attends ! La sauce cuit.' }
  : { goal: 'cooked', ig: 'Jira! Abinci yana dahuwa.', en: 'Wait! The food is cooking.', fr: 'Attends ! Le repas cuit.' };
const kee = (what: 'miya' | 'abinci', tip?: T): DishStep => ({ goal: 'kee', tip,
  ig: what === 'miya' ? 'Miya ta nuna! Ɗauki faranti, zuba miya.' : 'Abinci ya nuna! Ɗauki faranti, zuba abinci.',
  en: what === 'miya' ? 'The soup is ready! Take a plate and dish it up.' : 'The food is ready! Take a plate and dish it up.',
  fr: what === 'miya' ? 'La sauce est prête ! Prends une assiette et sers.' : "C'est prêt ! Prends une assiette et sers." });
const give = (what: 'miya' | 'abinci'): DishStep => ({ goal: 'give', ig: `Don Allah, ba ni ${what}.`,
  en: `Please give me the ${what === 'miya' ? 'soup' : 'food'}.`, fr: `Donne-moi ${what === 'miya' ? 'la sauce' : 'le repas'}, s'il te plaît.` });

export const HA_DISHES: Dish[] = [
  {
    id: 'doya', ig: 'Dafaffiyar doya', en: 'Boiled yam', fr: 'Igname bouillie', icon: 'dish_doya',
    from: { en: 'Every Hausa home, from Kano to Sokoto', fr: 'Tous les foyers haoussa, de Kano à Sokoto' },
    about: { en: 'The simplest meal in the kitchen: yam peeled, cut and boiled with a little salt until soft. It is eaten with a pepper and oil sauce, with egg, or with any miya.',
      fr: "Le repas le plus simple de la cuisine : l'igname épluchée, coupée et bouillie avec un peu de sel jusqu'à ce qu'elle soit tendre. On la mange avec une sauce piment-huile, avec un œuf ou avec n'importe quelle miya." },
    served: { en: 'with a pepper and oil sauce, or with egg', fr: 'avec une sauce piment et huile, ou avec un œuf' },
    buy: [],
    steps: [
      fire,
      put('yam', 'Sa doya cikin tukunya.', 'Put the yam in the pot.', "Mets l'igname dans la marmite.", 'water',
        { en: 'Peel the yam, cut it in thick rounds, rinse and cover with water.', fr: "Épluche l'igname, coupe-la en grosses rondelles, rince et couvre d'eau." }),
      put('salt', 'Sa gishiri kaɗan.', 'Put in a little salt.', 'Mets un peu de sel.', undefined,
        { en: 'Only a pinch: the sauce brings the taste.', fr: 'Juste une pincée : la sauce apporte le goût.' }),
      cover(), wait('abinci'),
      kee('abinci', { en: 'It is ready when a knife goes in easily. Drain the water before serving.', fr: "C'est prêt quand un couteau entre facilement. Égoutte avant de servir." }),
      give('abinci'),
    ],
    method: [
      { en: 'Peel the yam, cut it into thick rounds and rinse them.', fr: "Épluche l'igname, coupe-la en grosses rondelles et rince-les." },
      { en: 'Cover with water, add a pinch of salt and boil until soft (15-20 minutes).', fr: "Couvre d'eau, ajoute une pincée de sel et fais bouillir jusqu'à ce qu'elle soit tendre (15-20 minutes)." },
      { en: 'Fry pepper and onion in a little oil for the sauce.', fr: "Fais revenir piment et oignon dans un peu d'huile pour la sauce." },
      { en: 'Drain the yam and serve it with the sauce.', fr: "Égoutte l'igname et sers-la avec la sauce." },
    ],
    extra: { en: 'Many cooks fry eggs into the pepper sauce, or serve the yam with miyan alayyafo (spinach stew).', fr: "Beaucoup ajoutent des œufs à la sauce, ou servent l'igname avec du miyan alayyafo (ragoût d'épinards)." },
  },
  {
    id: 'tuwo', ig: 'Tuwon shinkafa', en: 'Rice tuwo', fr: 'Tuwo de riz', icon: 'dish_tuwo',
    from: { en: 'The everyday swallow of northern Nigeria and Niger', fr: 'La pâte de tous les jours du nord du Nigeria et du Niger' },
    about: { en: 'Soft rice is boiled with plenty of water until it breaks down, then mashed and stirred hard with a wooden stick (muciya) into a smooth, sticky dough. It is shaped into balls with a small calabash and eaten by hand with a miya.',
      fr: "Le riz tendre est bouilli dans beaucoup d'eau jusqu'à ce qu'il se défasse, puis écrasé et remué fort avec un bâton en bois (muciya) en une pâte lisse et collante. On la façonne en boules avec une petite calebasse et on la mange à la main avec une miya." },
    served: { en: 'with miyan kuka, miyan taushe or miyan agushi', fr: 'avec du miyan kuka, du miyan taushe ou du miyan agushi' },
    buy: ['shinkafa'],
    steps: [
      fire,
      put('shinkafa', 'Sa shinkafa cikin tukunya.', 'Put the rice in the pot.', 'Mets le riz dans la marmite.', 'rice',
        { en: 'Use soft, short-grain rice and more water than for plain rice: it has to break down.', fr: "Prends un riz tendre à grain court et plus d'eau que pour du riz nature : il doit se défaire." }),
      cover({ en: 'Cook on low heat with the lid on until the water is gone and the grains are very soft.', fr: "Cuis à feu doux avec le couvercle jusqu'à ce que l'eau soit partie et le grain très tendre." }),
      wait('abinci'),
      kee('abinci', { en: 'Mash and stir it hard with the muciya until smooth, then shape it into balls in a wet calabash.', fr: 'Écrase et remue fort avec la muciya jusqu\'à ce que ce soit lisse, puis façonne des boules dans une calebasse mouillée.' }),
      give('abinci'),
    ],
    method: [
      { en: 'Wash soft rice and boil it in plenty of water.', fr: "Lave le riz tendre et fais-le bouillir dans beaucoup d'eau." },
      { en: 'Cook on low heat until the grains are very soft and the water is absorbed (add a little water if needed).', fr: "Cuis à feu doux jusqu'à ce que le grain soit très tendre et l'eau absorbée (ajoute un peu d'eau si besoin)." },
      { en: 'Mash and turn it with a wooden stick (muciya) until it is a smooth, stretchy dough.', fr: 'Écrase et tourne avec un bâton en bois (muciya) jusqu\'à obtenir une pâte lisse et élastique.' },
      { en: 'Shape into balls in a wet calabash or bowl and wrap to keep warm.', fr: 'Façonne des boules dans une calebasse ou un bol mouillé et emballe-les pour les garder au chaud.' },
    ],
    extra: { en: 'Tuwon masara (maize) and tuwon dawa (sorghum) are made the same way with flour stirred into boiling water.', fr: "Le tuwon masara (maïs) et le tuwon dawa (sorgho) se font de la même façon avec de la farine remuée dans l'eau bouillante." },
  },
  {
    id: 'kosai', ig: 'Ƙosai', en: 'Bean fritters', fr: 'Beignets de haricots', icon: 'dish_kosai',
    from: { en: 'Breakfast at every roadside in the north, fried by women in big pans', fr: 'Le petit-déjeuner au bord de chaque route du nord, frit par les femmes dans de grandes poêles' },
    about: { en: 'Black-eyed beans are soaked, their skins rubbed off, and ground with pepper and onion. The paste is beaten until light, salted, and fried by the spoonful in hot oil until golden. Eaten in the morning with koko (millet pap) or kunu.',
      fr: "Les haricots à œil noir sont trempés, dépelliculés et moulus avec piment et oignon. La pâte est battue jusqu'à devenir légère, salée, puis frite à la cuillère dans l'huile chaude jusqu'à ce qu'elle soit dorée. On la mange le matin avec du koko (bouillie de mil) ou du kunu." },
    served: { en: 'with koko or kunu for karin kumallo (breakfast)', fr: 'avec du koko ou du kunu au karin kumallo (petit-déjeuner)' },
    buy: ['wake', 'mangyada'],
    steps: [
      fire,
      put('mangyada', 'Sa man gyaɗa cikin tukunya.', 'Put the groundnut oil in the pot.', "Mets l'huile d'arachide dans la marmite.", 'fryoil',
        { en: 'Plenty of oil, and let it get hot first: a drop of paste should sizzle at once.', fr: "Beaucoup d'huile, bien chaude d'abord : une goutte de pâte doit grésiller tout de suite." }),
      put('wake', 'Sa wake cikin mai.', 'Put the bean paste in the oil.', "Mets la pâte de haricots dans l'huile.", 'kosai',
        { en: 'The paste was ground with pepper and onion, salted and beaten until fluffy. Drop it in one spoonful at a time.', fr: "La pâte a été moulue avec piment et oignon, salée et battue jusqu'à être mousseuse. Verse-la une cuillerée à la fois." }),
      wait('abinci'),
      kee('abinci', { en: 'Turn them once; take them out when golden brown on both sides and drain the oil.', fr: "Retourne-les une fois ; sors-les quand ils sont bien dorés des deux côtés et égoutte l'huile." }),
      give('abinci'),
    ],
    method: [
      { en: 'Soak black-eyed beans, rub off the skins and wash them away.', fr: 'Fais tremper les haricots à œil noir, frotte pour enlever la peau et rince.' },
      { en: 'Grind the beans with fresh pepper and onion, adding very little water.', fr: "Mouds les haricots avec piment frais et oignon, avec très peu d'eau." },
      { en: 'Add salt and beat the paste hard for a few minutes so it is light and airy.', fr: 'Ajoute le sel et bats fort la pâte quelques minutes pour qu\'elle soit légère.' },
      { en: 'Fry spoonfuls in hot groundnut oil, turning once, until golden; drain.', fr: "Fais frire des cuillerées dans l'huile d'arachide chaude, en retournant une fois, jusqu'à ce qu'elles soient dorées ; égoutte." },
    ],
    extra: { en: 'In the south the same fritter is akara (Yoruba) or akara (Igbo); some cooks add chopped scotch bonnet or a little ginger.', fr: "Au sud, le même beignet s'appelle akara (yoruba) ou akara (igbo) ; certains ajoutent du piment haché ou un peu de gingembre." },
  },
  {
    id: 'kuka', ig: 'Miyan kuka', en: 'Baobab leaf soup', fr: 'Sauce aux feuilles de baobab', icon: 'dish_kuka',
    from: { en: 'The best-known soup of Kano and the Hausa north', fr: 'La sauce la plus connue de Kano et du nord haoussa' },
    about: { en: 'Kuka is dried baobab leaf, ground to a green powder. A stock of meat, onion, pepper and daddawa is made first; the kuka is whisked in at the end so it turns thick and slippery. Eaten with tuwo.',
      fr: "Le kuka, ce sont des feuilles de baobab séchées et moulues en poudre verte. On fait d'abord un bouillon avec viande, oignon, piment et daddawa ; le kuka est ajouté à la fin en fouettant pour que la sauce devienne épaisse et gluante. On la mange avec le tuwo." },
    served: { en: 'with tuwon shinkafa or tuwon masara', fr: 'avec du tuwon shinkafa ou du tuwon masara' },
    buy: ['nama', 'albasa', 'daddawa', 'kuka'],
    steps: [
      fire,
      put('nama', 'Sa nama cikin tukunya.', 'Put the meat in the pot.', 'Mets la viande dans la marmite.', 'broth',
        { en: 'Boil the meat in water with seasoning first: this stock is the base of the soup.', fr: "Fais d'abord bouillir la viande dans l'eau avec l'assaisonnement : ce bouillon est la base de la sauce." }),
      put('albasa', 'Sa albasa cikin tukunya.', 'Put the onions in the pot.', 'Mets les oignons dans la marmite.'),
      cover(), wait('miya'),
      put('daddawa', 'Sa daddawa cikin miya.', 'Put the daddawa in the soup.', 'Mets le daddawa dans la sauce.', undefined,
        { en: 'Crush the daddawa first: it gives the deep smell of the north.', fr: "Écrase d'abord le daddawa : il donne l'odeur profonde du nord." }),
      put('pepper', 'Sa barkono cikin miya.', 'Put pepper in the soup.', 'Mets du piment dans la sauce.'),
      put('kuka', 'Sa kuka a hankali, juya miya.', 'Add the kuka slowly and stir.', 'Ajoute le kuka doucement et remue.', 'kuka',
        { en: 'Sprinkle the powder in while stirring, so it does not form lumps. Do not cook it long after.', fr: "Saupoudre en remuant pour éviter les grumeaux. Ne cuis pas longtemps après." }),
      put('salt', 'Sa gishiri.', 'Put in the salt.', 'Mets le sel.'),
      kee('miya'), give('miya'),
    ],
    method: [
      { en: 'Boil meat (or dried fish) with onion and seasoning to make a stock.', fr: "Fais bouillir la viande (ou du poisson séché) avec oignon et assaisonnement pour faire un bouillon." },
      { en: 'Add crushed daddawa, ground pepper and a little oil; simmer a few minutes.', fr: "Ajoute le daddawa écrasé, le piment moulu et un peu d'huile ; laisse mijoter quelques minutes." },
      { en: 'Sprinkle in the kuka powder while whisking until the soup is thick and smooth.', fr: 'Saupoudre le kuka en fouettant jusqu\'à ce que la sauce soit épaisse et lisse.' },
      { en: 'Add salt, take it off the fire after a minute or two, and serve with tuwo.', fr: 'Sale, retire du feu après une ou deux minutes et sers avec le tuwo.' },
    ],
    extra: { en: 'Some cooks stir in a spoon of dried okra (busasshiyar kubewa) or a little palm oil; others add no oil at all.', fr: "Certains ajoutent une cuillerée de gombo séché (busasshiyar kubewa) ou un peu d'huile de palme ; d'autres pas d'huile du tout." },
  },
];
