// Amharic dishes cooked with Emama inside stage 6 lessons (12/18; LiveCook, same engine as Igbo's dishes.ts). Each one in
// its real order, simplified to one pot like the Igbo ones; `tip` = the real cooking tip, `method` = the full recipe.
// Words checked with amdict.py (notes/amharic-dishes.md): ሽሮ shiro, ምስር lentils, ፍርፍር firfir, ዶሮ ወጥ doro wat,
// ሽንኩርት onion, ዘይት oil, ቅቤ butter, እንጀራ injera, ዶሮ chicken, እንቁላል egg, ጨው salt, በርበሬ berbere, ድስት pot,
// ክዳን lid, ይጠብቁ wait, በሰለ is cooked, ሳህን plate. Commands follow the stage 6 kitchen lines (እንጨቱን እሳቱ ውስጥ ያድርጉ).
// Every Amharic line needs native review.
import type { Dish, DishStep, Ingredient, PotLook } from './dishes';

type T = { en: string; fr: string };
const am = (id: string, name: string, en: string, fr: string, price = 20, words: string[] = []): Ingredient =>
  ({ id, ig: name, en, fr, stall: 'veg', price, words });

/** Emama's basket. Salt (ጨው), berbere (በርበሬ) and firewood (እንጨት) are in the kitchen. */
export const AM_INGREDIENTS: Record<string, Ingredient> = {
  shiro: am('shiro', 'ሽሮ', 'shiro (chickpea powder)', 'shiro (poudre de pois chiches)'),
  misir: am('misir', 'ምስር', 'red lentils', 'lentilles corail'),
  shinkurt: am('shinkurt', 'ሽንኩርት', 'onion', 'oignon'),
  zeyit: am('zeyit', 'ዘይት', 'oil', 'huile'),
  kibe: am('kibe', 'ቅቤ', 'spiced butter', 'beurre épicé'),
  injera: am('injera', 'እንጀራ', 'injera', 'injera'),
  doro: am('doro', 'ዶሮ', 'chicken', 'poulet', 40),
  inkulal: am('inkulal', 'እንቁላል', 'eggs', 'œufs'),
};

const fire: DishStep = { goal: 'fire:wood', ig: 'እንጨቱን እሳቱ ውስጥ ያድርጉ።', en: 'Put the firewood in the fire.', fr: 'Mets le bois dans le feu.' };
const put = (ing: string, ig: string, en: string, fr: string, look?: PotLook, tip?: T): DishStep => ({ goal: `pot:${ing}`, ig, en, fr, look, tip });
const cover = (tip?: T): DishStep => ({ goal: 'cover', ig: 'ድስቱ ላይ ክዳን ያድርጉ።', en: 'Put the lid on the pot.', fr: 'Mets le couvercle sur la marmite.', tip });
const wait: DishStep = { goal: 'cooked', ig: 'ይጠብቁ!', en: 'Wait!', fr: 'Attends !' };
const kee = (tip?: T): DishStep => ({ goal: 'kee', tip, ig: 'ምግቡ በሰለ! ሳህን ይውሰዱ።', en: 'The food is cooked! Take a plate.', fr: 'Le repas est cuit ! Prends une assiette.' });
const give: DishStep = { goal: 'give', ig: 'ሳህኑን ይስጡኝ።', en: 'Give me the plate.', fr: "Donne-moi l'assiette." };
const salt = put('salt', 'ጨው ድስቱ ውስጥ ያድርጉ።', 'Put the salt in the pot.', 'Mets le sel dans la marmite.');
const berbere = (tip?: T) => put('pepper', 'በርበሬ ድስቱ ውስጥ ያድርጉ።', 'Put the berbere in the pot.', 'Mets le berbéré dans la marmite.', 'red', tip);
const onion = (tip?: T) => put('shinkurt', 'ሽንኩርት ድስቱ ውስጥ ያድርጉ።', 'Put the onion in the pot.', "Mets l'oignon dans la marmite.", undefined, tip);
const ONION_TIP: T = { en: 'Ethiopian cooks start almost every wat by cooking chopped onion slowly in a dry pot until soft and brown.',
  fr: "Les cuisinières éthiopiennes commencent presque chaque wat en faisant cuire l'oignon haché lentement dans une marmite sèche jusqu'à ce qu'il soit tendre et doré." };
const oil = put('zeyit', 'ዘይት ድስቱ ውስጥ ያድርጉ።', 'Put the oil in the pot.', "Mets l'huile dans la marmite.", 'fryoil');

export const AM_DISHES: Dish[] = [
  {
    id: 'shiro', ig: 'ሽሮ ወጥ', en: 'Shiro wat (chickpea stew)', fr: 'Shiro wat (ragoût de pois chiches)', icon: 'dish_shiro',
    from: { en: 'All of Ethiopia: the everyday stew of almost every home, and the main dish on fasting days', fr: "Toute l'Éthiopie : le ragoût de tous les jours de presque chaque foyer, et le plat principal les jours de jeûne" },
    about: { en: 'Shiro is a powder of roasted chickpeas (or beans) ground with garlic, ginger and spices; stirred into simmering onion, oil and water it turns into a smooth, thick orange stew in minutes.',
      fr: "Le shiro est une poudre de pois chiches (ou de fèves) grillés, moulus avec de l'ail, du gingembre et des épices ; versé dans l'oignon, l'huile et l'eau qui mijotent, il devient en quelques minutes un ragoût orange, lisse et épais." },
    served: { en: 'in the middle of a round of injera; everyone tears a piece of injera and scoops it up with the right hand', fr: "au milieu d'une injera ; chacun déchire un morceau d'injera et prend le ragoût de la main droite" },
    buy: ['shinkurt', 'zeyit', 'shiro'],
    steps: [
      fire,
      onion(ONION_TIP),
      oil,
      put('shiro', 'ሽሮ ድስቱ ውስጥ ያድርጉ።', 'Put the shiro in the pot.', 'Mets le shiro dans la marmite.', 'shiro',
        { en: 'With hot water in the pot, the powder goes in a spoon at a time while you stir, so it never makes lumps.', fr: "Avec de l'eau chaude dans la marmite, on ajoute la poudre cuillère par cuillère en remuant, pour éviter les grumeaux." }),
      salt,
      cover({ en: 'Shiro spits as it bubbles: keep the lid half on and the fire low.', fr: 'Le shiro gicle en bouillant : garde le couvercle à moitié et le feu doux.' }),
      wait,
      kee({ en: 'Pour it in the middle of the injera while it is hot.', fr: "Verse-le au milieu de l'injera pendant qu'il est chaud." }),
      give,
    ],
    method: [
      { en: 'Cook finely chopped onion in a dry pot until soft, then add oil and a little berbere.', fr: "Fais cuire l'oignon finement haché dans une marmite sèche jusqu'à ce qu'il soit tendre, puis ajoute l'huile et un peu de berbéré." },
      { en: 'Add water and bring it to a simmer.', fr: "Ajoute de l'eau et porte à frémissement." },
      { en: 'Whisk in the shiro powder little by little; simmer 10-15 minutes, stirring, until thick and smooth; salt.', fr: "Ajoute la poudre de shiro petit à petit en fouettant ; laisse mijoter 10 à 15 minutes en remuant jusqu'à ce que ce soit épais et lisse ; sale." },
    ],
    extra: { en: 'Served bubbling in a small clay pot it is called shiro tegabino.', fr: "Servi bouillant dans un petit pot en terre, on l'appelle shiro tegabino." },
  },
  {
    id: 'misir', ig: 'ምስር ወጥ', en: 'Misir wat (red lentil stew)', fr: 'Misir wat (ragoût de lentilles)', icon: 'dish_misir',
    from: { en: 'All of Ethiopia: a red, spicy lentil stew made in every home and every fasting-day platter', fr: "Toute l'Éthiopie : un ragoût de lentilles rouge et épicé, fait dans chaque foyer et sur chaque plateau de jeûne" },
    about: { en: 'Red split lentils cook down with onion, oil and plenty of berbere, the red spice mix of chilli, garlic, ginger and many spices, until they melt into a thick stew.',
      fr: "Les lentilles corail cuisent avec l'oignon, l'huile et beaucoup de berbéré, le mélange rouge de piment, ail, gingembre et nombreuses épices, jusqu'à fondre en un ragoût épais." },
    served: { en: 'on injera next to other stews and vegetables (a beyaynetu platter)', fr: "sur l'injera à côté d'autres ragoûts et légumes (un plateau beyaynetu)" },
    buy: ['shinkurt', 'zeyit', 'misir'],
    steps: [
      fire,
      onion(ONION_TIP),
      oil,
      berbere({ en: 'The berbere cooks in the oil for a minute before the lentils, so its colour and smell come out.', fr: "Le berbéré cuit une minute dans l'huile avant les lentilles, pour faire ressortir sa couleur et son parfum." }),
      put('misir', 'ምስር ድስቱ ውስጥ ያድርጉ።', 'Put the lentils in the pot.', 'Mets les lentilles dans la marmite.', 'misir',
        { en: 'The lentils are washed first and go in with water; they soften in about 20 minutes.', fr: "Les lentilles sont lavées d'abord et ajoutées avec de l'eau ; elles ramollissent en 20 minutes environ." }),
      salt,
      cover(),
      wait,
      kee(),
      give,
    ],
    method: [
      { en: 'Cook chopped onion slowly in a dry pot, then add oil, garlic and a good spoon of berbere.', fr: "Fais cuire lentement l'oignon haché dans une marmite sèche, puis ajoute l'huile, l'ail et une bonne cuillère de berbéré." },
      { en: 'Add the washed lentils and water; simmer until soft, adding water if it gets dry.', fr: "Ajoute les lentilles lavées et l'eau ; laisse mijoter jusqu'à ce qu'elles soient tendres, en rajoutant de l'eau si besoin." },
      { en: 'Salt and simmer until thick.', fr: "Sale et laisse épaissir." },
    ],
    extra: { en: 'A milder yellow version with turmeric and no berbere is called kik alicha.', fr: 'Une version jaune et douce, au curcuma et sans berbéré, s’appelle kik alicha.' },
  },
  {
    id: 'firfir', ig: 'ፍርፍር', en: 'Firfir (injera in sauce)', fr: 'Firfir (injera en sauce)', icon: 'dish_firfir',
    from: { en: 'All of Ethiopia: the breakfast that turns yesterday\'s injera into something new', fr: "Toute l'Éthiopie : le petit déjeuner qui transforme l'injera de la veille en un nouveau plat" },
    about: { en: 'Leftover injera is torn into small pieces and stirred into a hot sauce of onion, butter or oil and berbere until every piece soaks it up.',
      fr: "L'injera de la veille est déchirée en petits morceaux et mélangée à une sauce chaude d'oignon, de beurre ou d'huile et de berbéré jusqu'à ce que chaque morceau s'en imprègne." },
    served: { en: 'hot in a bowl in the morning, often with coffee, eaten with a spoon or more injera', fr: "chaud dans un bol le matin, souvent avec du café, mangé à la cuillère ou avec encore de l'injera" },
    buy: ['shinkurt', 'kibe', 'injera'],
    steps: [
      fire,
      onion(ONION_TIP),
      put('kibe', 'ቅቤ ድስቱ ውስጥ ያድርጉ።', 'Put the butter in the pot.', 'Mets le beurre dans la marmite.', 'fryoil',
        { en: 'Niter kibbeh is butter cooked slowly with spices; a spoon of it gives firfir its smell.', fr: "Le niter kibbeh est un beurre cuit lentement avec des épices ; une cuillère donne son parfum au firfir." }),
      berbere(),
      put('injera', 'እንጀራ ድስቱ ውስጥ ያድርጉ።', 'Put the injera in the pot.', "Mets l'injera dans la marmite.", 'firfir',
        { en: 'Tear the injera into pieces the size of a coin and turn them in the sauce until soft.', fr: "Déchire l'injera en morceaux de la taille d'une pièce et remue-les dans la sauce jusqu'à ce qu'ils ramollissent." }),
      wait,
      kee(),
      give,
    ],
    method: [
      { en: 'Cook chopped onion until soft; add spiced butter (or oil), berbere and a little water to make a sauce.', fr: "Fais cuire l'oignon haché ; ajoute le beurre épicé (ou l'huile), le berbéré et un peu d'eau pour faire une sauce." },
      { en: 'Tear yesterday\'s injera into small pieces.', fr: "Déchire l'injera de la veille en petits morceaux." },
      { en: 'Stir the pieces into the sauce over low heat until they soak it all up.', fr: "Mélange les morceaux à la sauce sur feu doux jusqu'à ce qu'ils l'absorbent." },
    ],
    extra: { en: 'Made with dried meat (quanta) it is called quanta firfir.', fr: 'Avec de la viande séchée (quanta), on l’appelle quanta firfir.' },
  },
  {
    id: 'dorowat', ig: 'ዶሮ ወጥ', en: 'Doro wat (chicken stew)', fr: 'Doro wat (ragoût de poulet)', icon: 'dish_dorowat',
    from: { en: 'All of Ethiopia: the feast dish of Meskel, Christmas (Genna) and Easter (Fasika), cooked for hours', fr: "Toute l'Éthiopie : le plat de fête de Meskel, de Noël (Genna) et de Pâques (Fasika), qui cuit pendant des heures" },
    about: { en: 'Mountains of onion cook down slowly into a dark sauce with spiced butter and berbere; chicken pieces simmer in it, and peeled hard-boiled eggs go in at the end.',
      fr: "Des montagnes d'oignon cuisent lentement en une sauce sombre avec le beurre épicé et le berbéré ; les morceaux de poulet y mijotent, et les œufs durs écalés s'ajoutent à la fin." },
    served: { en: 'on injera with a chicken leg and a whole egg for each guest, and ayib (fresh cheese) to cool the spice', fr: "sur l'injera avec une cuisse de poulet et un œuf entier pour chaque invité, et de l'ayib (fromage frais) pour adoucir le piment" },
    buy: ['shinkurt', 'kibe', 'doro', 'inkulal'],
    steps: [
      fire,
      onion({ en: 'For doro wat the onion cooks for almost an hour with no oil, until it is a dark, sweet paste.', fr: "Pour le doro wat l'oignon cuit presque une heure sans huile, jusqu'à devenir une pâte sombre et sucrée." }),
      put('kibe', 'ቅቤ ድስቱ ውስጥ ያድርጉ።', 'Put the butter in the pot.', 'Mets le beurre dans la marmite.', 'fryoil'),
      berbere(),
      put('doro', 'ዶሮ ድስቱ ውስጥ ያድርጉ።', 'Put the chicken in the pot.', 'Mets le poulet dans la marmite.', 'dorowat',
        { en: 'The chicken is cut into the traditional 12 pieces and washed with lemon water before it goes in.', fr: "Le poulet est coupé en 12 morceaux, comme le veut la tradition, et lavé à l'eau citronnée avant d'être ajouté." }),
      cover(),
      wait,
      put('inkulal', 'እንቁላል ድስቱ ውስጥ ያድርጉ።', 'Put the eggs in the pot.', 'Mets les œufs dans la marmite.', 'dorowat',
        { en: 'The boiled eggs are peeled and scored with a knife so the sauce gets inside.', fr: "Les œufs durs sont écalés et entaillés au couteau pour que la sauce pénètre." }),
      salt,
      kee({ en: 'Each guest gets a piece of chicken and an egg on the injera.', fr: "Chaque invité reçoit un morceau de poulet et un œuf sur l'injera." }),
      give,
    ],
    method: [
      { en: 'Cook a lot of finely chopped red onion in a dry pot, slowly, until dark and soft.', fr: "Fais cuire beaucoup d'oignon rouge finement haché dans une marmite sèche, lentement, jusqu'à ce qu'il soit sombre et tendre." },
      { en: 'Add spiced butter and plenty of berbere, then water to make a sauce.', fr: "Ajoute le beurre épicé et beaucoup de berbéré, puis de l'eau pour faire une sauce." },
      { en: 'Add the chicken pieces and simmer until tender.', fr: "Ajoute les morceaux de poulet et laisse mijoter jusqu'à ce qu'ils soient tendres." },
      { en: 'Add the peeled, scored hard-boiled eggs; salt and simmer a few minutes more.', fr: "Ajoute les œufs durs écalés et entaillés ; sale et laisse mijoter encore quelques minutes." },
    ],
    extra: { en: 'On Meskel and Fasika the whole family waits for this dish after the fast ends.', fr: 'À Meskel et à Fasika, toute la famille attend ce plat à la fin du jeûne.' },
  },
];
