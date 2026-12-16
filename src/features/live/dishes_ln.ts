// Lingala dishes cooked with Mama inside stage 6 lessons (12/14; LiveCook, same engine as Igbo's dishes.ts). Each one in
// its real order, simplified to one pot like the Igbo ones; `tip` = the real cooking tip, `method` = the full recipe.
// Sources: notes/lingala-dishes.md. Every Lingala line needs native review. Commands are imperatives (same for anyone).
import type { Dish, DishStep, Ingredient, PotLook } from './dishes';

type T = { en: string; fr: string };
const ln = (id: string, name: string, en: string, fr: string, price = 20, words: string[] = []): Ingredient =>
  ({ id, ig: name, en, fr, stall: 'veg', price, words });

/** Mama's basket. Salt (mungwa), pepper (pilipili) and firewood (nkoni) are in the kitchen. */
export const LN_INGREDIENTS: Record<string, Ingredient> = {
  pondu: ln('pondu', 'pondu', 'pounded cassava leaves', 'feuilles de manioc pilées'),
  mbila: ln('mbila', 'mafuta ya mbila', 'red palm oil', 'huile de palme rouge'),
  mafuta: ln('mafuta', 'mafuta', 'cooking oil', 'huile'),
  litungulu: ln('litungulu', 'litungulu', 'onion', 'oignon'),
  tomati: ln('tomati', 'tomati', 'tomatoes', 'tomates'),
  mbisi: ln('mbisi', 'mbisi', 'smoked fish', 'poisson fumé'),
  madesu: ln('madesu', 'madesu', 'beans', 'haricots'),
  makemba: ln('makemba', 'makemba', 'plantain', 'banane plantain'),
  nsoso: ln('nsoso', 'nsoso', 'chicken', 'poulet'),
  mwambe: ln('mwambe', 'mwambe', 'palm-nut paste', 'pâte de noix de palme'),
};

const fire: DishStep = { goal: 'fire:wood', ig: 'Palado, tia nkoni na moto.', en: 'Please put firewood on the fire.', fr: "S'il te plaît, mets du bois dans le feu." };
const put = (ing: string, ig: string, en: string, fr: string, look?: PotLook, tip?: T): DishStep => ({ goal: `pot:${ing}`, ig, en, fr, look, tip });
const cover = (tip?: T): DishStep => ({ goal: 'cover', ig: 'Zipa nzungu.', en: 'Cover the pot.', fr: 'Couvre la marmite.', tip });
const wait: DishStep = { goal: 'cooked', ig: 'Zela! Bilei ezali kobela.', en: 'Wait! The food is cooking.', fr: 'Attends ! Le repas cuit.' };
const kee = (tip?: T): DishStep => ({ goal: 'kee', tip, ig: 'Bilei ebeli! Zwa sani, tia bilei.',
  en: 'The food is ready! Take a plate and dish it up.', fr: "C'est prêt ! Prends une assiette et sers." });
const give: DishStep = { goal: 'give', ig: 'Palado, pesa ngai bilei.', en: 'Please give me the food.', fr: "Donne-moi le repas, s'il te plaît." };

export const LN_DISHES: Dish[] = [
  {
    id: 'pondu', ig: 'Pondu', en: 'Cassava-leaf stew', fr: 'Pondu (feuilles de manioc)', icon: 'dish_pondu',
    from: { en: 'Homes all over DR Congo, most of all Kinshasa: the everyday green stew', fr: 'Les foyers de toute la RD Congo, surtout Kinshasa : la sauce verte de tous les jours' },
    about: { en: 'Young cassava leaves are pounded in the mortar (eboko) and cooked for a long time with onion, then red palm oil and smoked fish go in. It is dark green, rich and slow-cooked.',
      fr: "Les jeunes feuilles de manioc sont pilées au mortier (eboko) et cuites longtemps avec l'oignon, puis on ajoute l'huile de palme rouge et le poisson fumé. C'est vert foncé, riche et longuement mijoté." },
    served: { en: 'with fufu or kwanga', fr: 'avec du foufou ou de la chikwangue' },
    buy: ['pondu', 'litungulu', 'mbila', 'mbisi'],
    steps: [
      fire,
      put('pondu', 'Tia pondu na kati ya nzungu.', 'Put the cassava leaves in the pot.', 'Mets les feuilles de manioc dans la marmite.', 'pondu',
        { en: 'Cover the pounded leaves with water: they must boil at least an hour, or they stay bitter.', fr: "Couvre les feuilles pilées d'eau : elles doivent bouillir au moins une heure, sinon elles restent amères." }),
      put('litungulu', 'Tia litungulu.', 'Put the onion in.', "Mets l'oignon."),
      cover(), wait,
      put('mbila', 'Sopa mafuta ya mbila.', 'Pour in the palm oil.', "Verse l'huile de palme.", 'pondu',
        { en: 'The palm oil goes in once the leaves are soft and most of the water has cooked away.', fr: "L'huile de palme s'ajoute quand les feuilles sont tendres et que presque toute l'eau s'est évaporée." }),
      put('mbisi', 'Tia mbisi na kati ya nzungu.', 'Put the smoked fish in the pot.', 'Mets le poisson fumé dans la marmite.'),
      put('salt', 'Tia mungwa moke.', 'Put in a little salt.', 'Mets un peu de sel.'),
      kee({ en: 'It is ready when it is thick and dark green and the oil shines on top.', fr: "C'est prêt quand c'est épais et vert foncé et que l'huile brille dessus." }),
      give,
    ],
    method: [
      { en: 'Pound young cassava leaves in the mortar (or buy them ready-pounded).', fr: "Pile les jeunes feuilles de manioc au mortier (ou achète-les déjà pilées)." },
      { en: 'Boil them in plenty of water with onion, garlic and green pepper for 1-2 hours.', fr: "Fais-les bouillir dans beaucoup d'eau avec oignon, ail et poivron vert pendant 1 à 2 heures." },
      { en: 'Add red palm oil, smoked fish and salt; simmer until thick.', fr: "Ajoute l'huile de palme rouge, le poisson fumé et le sel ; laisse mijoter jusqu'à ce que ce soit épais." },
    ],
    extra: { en: 'Some cooks add aubergine, leek or a spoon of peanut paste; in the east it is called sombe or sakasaka.', fr: "Certains ajoutent aubergine, poireau ou une cuillère de pâte d'arachide ; à l'est on l'appelle sombe ou saka-saka." },
  },
  {
    id: 'madesu', ig: 'Madesu', en: 'Bean stew', fr: 'Haricots en sauce', icon: 'dish_madesu',
    from: { en: 'Kinshasa homes and the street restaurants (malewa) at lunchtime', fr: 'Les foyers de Kinshasa et les restaurants de rue (malewa) à midi' },
    about: { en: 'Dried beans are soaked, boiled soft, then cooked in a sauce of onion, tomatoes and oil until creamy. Cheap, filling and eaten almost every week.',
      fr: "Les haricots secs sont trempés, bouillis jusqu'à être tendres, puis cuits dans une sauce d'oignon, de tomates et d'huile jusqu'à être crémeux. Pas cher, nourrissant, mangé presque chaque semaine." },
    served: { en: 'with rice, fufu or plantain', fr: 'avec du riz, du foufou ou du plantain' },
    buy: ['madesu', 'litungulu', 'tomati', 'mafuta'],
    steps: [
      fire,
      put('madesu', 'Tia madesu na kati ya nzungu.', 'Put the beans in the pot.', 'Mets les haricots dans la marmite.', 'water',
        { en: 'Soak the beans overnight; they cook much faster and are easier to digest.', fr: 'Fais tremper les haricots la veille ; ils cuisent plus vite et se digèrent mieux.' }),
      cover(), wait,
      put('mafuta', 'Sopa mafuta.', 'Pour in the oil.', "Verse l'huile."),
      put('litungulu', 'Tia litungulu.', 'Put the onion in.', "Mets l'oignon."),
      put('tomati', 'Tia tomati, mpe ningisa.', 'Put in the tomatoes and stir.', 'Mets les tomates et remue.', 'madesu',
        { en: 'Mash a few beans against the side of the pot to thicken the sauce.', fr: 'Écrase quelques haricots contre la marmite pour épaissir la sauce.' }),
      put('salt', 'Tia mungwa moke.', 'Put in a little salt.', 'Mets un peu de sel.'),
      kee({ en: 'It is ready when the sauce is thick and creamy.', fr: "C'est prêt quand la sauce est épaisse et crémeuse." }),
      give,
    ],
    method: [
      { en: 'Soak the beans overnight, then boil them until soft (about an hour).', fr: "Fais tremper les haricots la veille, puis fais-les bouillir jusqu'à ce qu'ils soient tendres (environ une heure)." },
      { en: 'Fry onion and tomatoes in oil, add the beans with a little of their water.', fr: "Fais revenir oignon et tomates dans l'huile, ajoute les haricots avec un peu de leur eau." },
      { en: 'Simmer 15 minutes with salt and pepper until creamy.', fr: "Laisse mijoter 15 minutes avec sel et piment jusqu'à ce que ce soit crémeux." },
    ],
    extra: { en: 'Some cooks use red palm oil instead of vegetable oil, which turns the beans orange.', fr: "Certains utilisent de l'huile de palme rouge au lieu de l'huile, ce qui rend les haricots orange." },
  },
  {
    id: 'makemba', ig: 'Makemba', en: 'Fried plantain', fr: 'Bananes plantains frites', icon: 'dish_makemba',
    from: { en: 'Street corners of Kinshasa, fried in big pans all day', fr: 'Les coins de rue de Kinshasa, frites dans de grandes poêles toute la journée' },
    about: { en: 'Ripe plantain is peeled, cut into slices or long pieces and fried in hot oil until golden. Sweet outside, soft inside.',
      fr: "Le plantain mûr est épluché, coupé en rondelles ou en longs morceaux et frit dans l'huile chaude jusqu'à être doré. Sucré dehors, tendre dedans." },
    served: { en: 'on its own, with beans (madesu) or with grilled fish', fr: 'seul, avec des haricots (madesu) ou du poisson grillé' },
    buy: ['makemba', 'mafuta'],
    steps: [
      fire,
      put('mafuta', 'Sopa mafuta na kati ya nzungu.', 'Pour the oil into the pot.', "Verse l'huile dans la marmite.", 'fryoil',
        { en: 'Let the oil get hot first: a slice should sizzle at once.', fr: "Laisse d'abord chauffer l'huile : une rondelle doit grésiller tout de suite." }),
      put('makemba', 'Tia makemba na kati ya mafuta.', 'Put the plantain in the oil.', "Mets le plantain dans l'huile.", 'makemba',
        { en: 'Use ripe plantain with yellow and black skin: the riper, the sweeter.', fr: 'Prends du plantain mûr à peau jaune et noire : plus il est mûr, plus il est sucré.' }),
      put('salt', 'Tia mungwa moke.', 'Put in a little salt.', 'Mets un peu de sel.'),
      wait,
      kee({ en: 'Turn them once; take them out when both sides are golden and drain the oil.', fr: "Retourne-les une fois ; sors-les quand les deux côtés sont dorés et égoutte l'huile." }),
      give,
    ],
    method: [
      { en: 'Peel ripe plantains and cut them into slices or on the slant.', fr: 'Épluche des plantains mûrs et coupe-les en rondelles ou en biais.' },
      { en: 'Fry in hot oil 3-4 minutes a side until golden.', fr: "Fais frire dans l'huile chaude 3-4 minutes de chaque côté jusqu'à ce qu'ils soient dorés." },
      { en: 'Drain, salt lightly and serve hot.', fr: 'Égoutte, sale légèrement et sers chaud.' },
    ],
    extra: { en: 'Green (unripe) plantain is boiled instead and eaten with pondu or fish.', fr: 'Le plantain vert (pas mûr) se mange plutôt bouilli, avec du pondu ou du poisson.' },
  },
  {
    id: 'mwambe', ig: 'Nsoso na mwambe', en: 'Chicken in palm-nut sauce', fr: 'Poulet à la moambe', icon: 'dish_mwambe',
    from: { en: 'All of DR Congo: the national dish, cooked for Sundays, feasts and guests', fr: 'Toute la RD Congo : le plat national, pour le dimanche, les fêtes et les invités' },
    about: { en: 'Chicken is browned, then simmered in mwambe, the thick red-orange sauce made from palm-nut pulp, with onion, tomato and pepper, until the sauce is rich and the meat falls off the bone.',
      fr: "Le poulet est doré, puis mijoté dans la moambe, la sauce épaisse rouge-orange faite de pulpe de noix de palme, avec oignon, tomate et piment, jusqu'à ce que la sauce soit riche et la viande fondante." },
    served: { en: 'with rice, fufu or kwanga', fr: 'avec du riz, du foufou ou de la chikwangue' },
    buy: ['nsoso', 'litungulu', 'tomati', 'mwambe'],
    steps: [
      fire,
      put('nsoso', 'Tia nsoso na kati ya nzungu.', 'Put the chicken in the pot.', 'Mets le poulet dans la marmite.', 'broth',
        { en: 'Brown the seasoned chicken pieces in a little oil before anything else.', fr: "Fais d'abord dorer les morceaux de poulet assaisonnés dans un peu d'huile." }),
      put('litungulu', 'Tia litungulu.', 'Put the onion in.', "Mets l'oignon."),
      put('tomati', 'Tia tomati.', 'Put in the tomatoes.', 'Mets les tomates.', 'red'),
      put('mwambe', 'Tia mwambe, mpe ningisa.', 'Put in the palm-nut paste and stir.', 'Mets la pâte de noix de palme et remue.', 'mwambe',
        { en: 'Loosen the palm-nut paste with warm water so the sauce is smooth.', fr: "Délaye la pâte de noix de palme à l'eau tiède pour une sauce lisse." }),
      put('pepper', 'Tia pilipili.', 'Put in the pepper.', 'Mets le piment.'),
      cover({ en: 'Simmer slowly for about 45 minutes; stir now and then so it does not stick.', fr: "Laisse mijoter doucement environ 45 minutes ; remue de temps en temps pour que ça n'attache pas." }),
      wait,
      kee({ en: 'It is ready when the red palm oil rises to the top.', fr: "C'est prêt quand l'huile de palme rouge remonte à la surface." }),
      give,
    ],
    method: [
      { en: 'Season chicken pieces with salt, garlic and onion; brown them in a little oil.', fr: "Assaisonne les morceaux de poulet avec sel, ail et oignon ; fais-les dorer dans un peu d'huile." },
      { en: 'Add onion, tomatoes and the palm-nut sauce (mwambe) loosened with water.', fr: "Ajoute oignon, tomates et la sauce de noix de palme (moambe) délayée à l'eau." },
      { en: 'Simmer 45 minutes with pepper until thick and the oil rises.', fr: "Laisse mijoter 45 minutes avec le piment jusqu'à ce que ce soit épais et que l'huile remonte." },
    ],
    extra: { en: 'Fresh palm nuts are boiled and pounded to make the paste; in cities most cooks buy it in a tin. Some add peanut paste too.', fr: "On fait bouillir et piler les noix de palme fraîches pour la pâte ; en ville on l'achète souvent en boîte. Certains ajoutent aussi de la pâte d'arachide." },
  },
];
