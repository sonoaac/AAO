// Twi dishes cooked with Maame inside stage 6 lessons (12/14; LiveCook, same engine as Igbo's dishes.ts). Each one in
// its real order, simplified to one pot like the Igbo ones; `tip` = the real cooking tip, `method` = the full recipe.
// Sources: notes/twi-dishes.md. Every Twi line needs native review. Commands are imperatives (same for anyone).
import type { Dish, DishStep, Ingredient, PotLook } from './dishes';

type T = { en: string; fr: string };
const tw = (id: string, name: string, en: string, fr: string, price = 20, words: string[] = []): Ingredient =>
  ({ id, ig: name, en, fr, stall: 'veg', price, words });

/** Maame's basket. Salt (nkyene), pepper (mako) and firewood (nnyina) are in the kitchen. */
export const TW_INGREDIENTS: Record<string, Ingredient> = {
  bayere: tw('bayere', 'bayerɛ', 'yam', 'igname'),
  brodee: tw('brodee', 'brɔdeɛ', 'plantain', 'banane plantain'),
  ngo: tw('ngo', 'ngo', 'cooking oil', 'huile'),
  abengo: tw('abengo', 'abɛ ngo', 'red palm oil', 'huile de palme rouge'),
  kakadoro: tw('kakadoro', 'kakadoro', 'ginger', 'gingembre'),
  nkatee: tw('nkatee', 'nkatee', 'groundnut paste', "pâte d'arachide"),
  nam: tw('nam', 'nam', 'meat', 'viande'),
  gyeene: tw('gyeene', 'gyeene', 'onion', 'oignon'),
  ntoosi: tw('ntoosi', 'ntoosi', 'tomatoes', 'tomates'),
  nkesua: tw('nkesua', 'nkesua', 'eggs', 'œufs'),
};

const fire: DishStep = { goal: 'fire:wood', ig: 'Mepa wo kyɛw, fa nnyina to gya mu.', en: 'Please put firewood on the fire.', fr: "S'il te plaît, mets du bois dans le feu." };
const put = (ing: string, ig: string, en: string, fr: string, look?: PotLook, tip?: T): DishStep => ({ goal: `pot:${ing}`, ig, en, fr, look, tip });
const cover = (tip?: T): DishStep => ({ goal: 'cover', ig: 'Kata kuku no so.', en: 'Cover the pot.', fr: 'Couvre la marmite.', tip });
const wait: DishStep = { goal: 'cooked', ig: 'Twɛn! Aduane no rebene.', en: 'Wait! The food is cooking.', fr: 'Attends ! Le repas cuit.' };
const kee = (tip?: T): DishStep => ({ goal: 'kee', tip, ig: 'Aduane no abene! Fa prɛte, na gu mu.',
  en: 'The food is ready! Take a plate and dish it up.', fr: "C'est prêt ! Prends une assiette et sers." });
const give: DishStep = { goal: 'give', ig: 'Mepa wo kyɛw, fa aduane no ma me.', en: 'Please give me the food.', fr: "Donne-moi le repas, s'il te plaît." };

export const TW_DISHES: Dish[] = [
  {
    id: 'ampesi', ig: 'Ampesi', en: 'Boiled yam and plantain', fr: 'Igname et plantain bouillis', icon: 'dish_ampesi',
    from: { en: 'Akan homes all over the forest belt of Ghana: the everyday lunch', fr: "Les foyers akan de toute la zone forestière du Ghana : le déjeuner de tous les jours" },
    about: { en: 'Yam and plantain (sometimes cocoyam or cassava) are peeled and boiled together until soft. Ampesi is eaten with a red stew: kontomire (cocoyam leaves) or garden egg stew, often with fish.',
      fr: "L'igname et le plantain (parfois du taro ou du manioc) sont épluchés et bouillis ensemble jusqu'à être tendres. On mange l'ampesi avec une sauce rouge : kontomire (feuilles de taro) ou aubergines, souvent avec du poisson." },
    served: { en: 'with kontomire stew or garden egg stew', fr: "avec une sauce kontomire ou d'aubergines" },
    buy: ['bayere', 'brodee'],
    steps: [
      fire,
      put('bayere', 'Fa bayerɛ no gu kuku no mu.', 'Put the yam in the pot.', "Mets l'igname dans la marmite.", 'water',
        { en: 'Peel the yam, cut it in thick slices and cover with water.', fr: "Épluche l'igname, coupe-la en grosses tranches et couvre d'eau." }),
      put('brodee', 'Fa brɔdeɛ no gu mu.', 'Put the plantain in.', 'Mets le plantain.', undefined,
        { en: 'Use green, unripe plantain: cut each one in two or three pieces.', fr: 'Prends du plantain vert, pas mûr : coupe-le en deux ou trois morceaux.' }),
      put('salt', 'Fa nkyene kakra gu mu.', 'Put in a little salt.', 'Mets un peu de sel.'),
      cover(), wait,
      kee({ en: 'It is ready when a knife goes in easily, about 20-25 minutes.', fr: "C'est prêt quand le couteau entre facilement, environ 20-25 minutes." }),
      give,
    ],
    method: [
      { en: 'Peel the yam and green plantains; cut into large pieces.', fr: "Épluche l'igname et les plantains verts ; coupe en gros morceaux." },
      { en: 'Cover with water, add salt and boil 20-25 minutes until soft.', fr: "Couvre d'eau, sale et fais bouillir 20-25 minutes jusqu'à ce que ce soit tendre." },
      { en: 'Drain and serve hot with stew.', fr: 'Égoutte et sers chaud avec la sauce.' },
    ],
    extra: { en: 'The same boiled yam or plantain, pounded together in the mortar, becomes fufu.', fr: "La même igname ou le même plantain bouillis, pilés au mortier, deviennent du foufou." },
  },
  {
    id: 'nkatenkwan', ig: 'Nkatenkwan', en: 'Groundnut soup', fr: "Soupe d'arachide", icon: 'dish_nkatenkwan',
    from: { en: 'Kitchens across Ghana, most of all on Sundays: Asante homes eat it with fufu', fr: "Les cuisines de tout le Ghana, surtout le dimanche : chez les Ashanti on la mange avec du foufou" },
    about: { en: 'Meat (chicken or goat) is boiled with onion, then tomatoes and groundnut paste go in and the soup simmers slowly until the oil rises to the top. It is creamy, orange-brown and spicy.',
      fr: "La viande (poulet ou chèvre) bout avec l'oignon, puis on ajoute les tomates et la pâte d'arachide et la soupe mijote doucement jusqu'à ce que l'huile remonte. Elle est crémeuse, orange-brun et épicée." },
    served: { en: 'with fufu, or with omo tuo (rice balls)', fr: 'avec du foufou, ou avec des omo tuo (boulettes de riz)' },
    buy: ['nam', 'gyeene', 'ntoosi', 'nkatee'],
    steps: [
      fire,
      put('nam', 'Fa nam no gu kuku no mu.', 'Put the meat in the pot.', 'Mets la viande dans la marmite.', 'broth',
        { en: 'Season the meat and let it steam in its own juice for a few minutes before adding water.', fr: "Assaisonne la viande et laisse-la cuire dans son jus quelques minutes avant d'ajouter l'eau." }),
      put('gyeene', 'Fa gyeene no gu mu.', 'Put the onion in.', "Mets l'oignon."),
      put('ntoosi', 'Fa ntoosi no gu mu.', 'Put the tomatoes in.', 'Mets les tomates.', 'red'),
      put('nkatee', 'Fa nkatee no gu mu, na kyinkyim.', 'Put in the groundnut paste and stir.', "Mets la pâte d'arachide et remue.", 'nkate',
        { en: 'Loosen the paste with a little hot water first so it mixes in without lumps.', fr: "Délaye d'abord la pâte avec un peu d'eau chaude pour éviter les grumeaux." }),
      put('pepper', 'Fa mako gu mu.', 'Put in the pepper.', 'Mets le piment.'),
      cover({ en: 'Simmer slowly for about 40 minutes, stirring now and then so it does not burn.', fr: "Laisse mijoter environ 40 minutes en remuant de temps en temps pour que ça n'attache pas." }),
      wait,
      kee({ en: 'It is ready when the groundnut oil floats on top.', fr: "C'est prêt quand l'huile d'arachide remonte à la surface." }),
      give,
    ],
    method: [
      { en: 'Season the meat with onion, ginger and salt; steam it 10 minutes, then add water.', fr: "Assaisonne la viande avec oignon, gingembre et sel ; laisse cuire 10 minutes, puis ajoute de l'eau." },
      { en: 'Blend tomatoes, onion and pepper and add them.', fr: "Mixe tomates, oignon et piment et ajoute-les." },
      { en: 'Mix the groundnut paste with hot water, stir it in and simmer 40 minutes until the oil rises.', fr: "Délaye la pâte d'arachide à l'eau chaude, incorpore-la et laisse mijoter 40 minutes jusqu'à ce que l'huile remonte." },
    ],
    extra: { en: 'Many cooks add smoked fish or garden eggs to the soup.', fr: "Beaucoup ajoutent du poisson fumé ou des aubergines à la soupe." },
  },
  {
    id: 'kelewele', ig: 'Kelewele', en: 'Spicy fried plantain', fr: 'Plantain frit épicé', icon: 'dish_kelewele',
    from: { en: 'The street corners of Kumasi and Accra at night, sold hot from roadside pans', fr: "Les coins de rue de Kumasi et d'Accra le soir, vendu chaud au bord de la route" },
    about: { en: 'Very ripe plantain is cut into cubes, mixed with ginger, pepper and salt, then fried until dark golden. It is sweet, hot and spicy all at once.',
      fr: "Du plantain bien mûr est coupé en cubes, mélangé à du gingembre, du piment et du sel, puis frit jusqu'à être bien doré. C'est sucré, chaud et épicé à la fois." },
    served: { en: 'on its own as a snack, or with roasted groundnuts', fr: "seul en en-cas, ou avec des arachides grillées" },
    buy: ['brodee', 'kakadoro', 'ngo'],
    steps: [
      fire,
      put('ngo', 'Fa ngo no gu kuku no mu.', 'Put the oil in the pot.', "Mets l'huile dans la marmite.", 'fryoil',
        { en: 'Let the oil get hot first: a piece of plantain should sizzle at once.', fr: "Laisse d'abord chauffer l'huile : un morceau de plantain doit grésiller tout de suite." }),
      put('kakadoro', 'Fa kakadoro no fra brɔdeɛ no.', 'Mix the ginger into the plantain.', 'Mélange le gingembre au plantain.', undefined,
        { en: 'Grind ginger, pepper and a little salt and rub them into the plantain cubes.', fr: "Écrase gingembre, piment et un peu de sel et frotte-les sur les cubes de plantain." }),
      put('pepper', 'Fa mako fra mu.', 'Mix in the pepper.', 'Mélange le piment.'),
      put('brodee', 'Fa brɔdeɛ no gu ngo no mu.', 'Put the plantain in the oil.', "Mets le plantain dans l'huile.", 'kele',
        { en: 'Use plantain with black spots on the skin: the riper, the sweeter.', fr: 'Prends du plantain à peau tachée de noir : plus il est mûr, plus il est sucré.' }),
      wait,
      kee({ en: 'Take them out when dark golden and drain the oil.', fr: "Sors-les quand ils sont bien dorés et égoutte l'huile." }),
      give,
    ],
    method: [
      { en: 'Peel ripe plantains and cut them into small cubes.', fr: 'Épluche des plantains mûrs et coupe-les en petits cubes.' },
      { en: 'Grind ginger, chilli, a little onion and salt; mix with the plantain and leave 10 minutes.', fr: "Écrase gingembre, piment, un peu d'oignon et sel ; mélange au plantain et laisse 10 minutes." },
      { en: 'Fry in hot oil until dark golden; drain and serve hot.', fr: "Fais frire dans l'huile chaude jusqu'à ce que ce soit bien doré ; égoutte et sers chaud." },
    ],
    extra: { en: 'Some cooks add cloves or anise seed to the spice mix.', fr: "Certains ajoutent des clous de girofle ou de l'anis au mélange." },
  },
  {
    id: 'eto', ig: 'Ɛtɔ', en: 'Mashed yam with palm oil', fr: "Igname écrasée à l'huile de palme", icon: 'dish_eto',
    from: { en: 'Asante homes on festival days, birthdays and Akwasidae, and for a child\'s naming day', fr: "Les foyers ashanti les jours de fête, d'anniversaire et d'Akwasidae, et pour le baptême d'un enfant" },
    about: { en: 'Boiled yam (or plantain) is mashed in the asanka bowl with red palm oil and onion until it turns orange, then served with boiled eggs and often avocado. It is the dish of celebration.',
      fr: "L'igname (ou le plantain) bouillie est écrasée dans le bol asanka avec de l'huile de palme rouge et de l'oignon jusqu'à devenir orange, puis servie avec des œufs durs et souvent de l'avocat. C'est le plat des fêtes." },
    served: { en: 'with boiled eggs and avocado', fr: 'avec des œufs durs et de l\'avocat' },
    buy: ['bayere', 'abengo', 'gyeene', 'nkesua'],
    steps: [
      fire,
      put('bayere', 'Fa bayerɛ no gu kuku no mu.', 'Put the yam in the pot.', "Mets l'igname dans la marmite.", 'water',
        { en: 'Boil the peeled yam (white yam) until very soft.', fr: "Fais bouillir l'igname épluchée jusqu'à ce qu'elle soit très tendre." }),
      put('nkesua', 'Fa nkesua no gu mu.', 'Put the eggs in.', 'Mets les œufs.', undefined,
        { en: 'The eggs boil in the same pot; peel them when the yam is done.', fr: "Les œufs cuisent dans la même marmite ; écale-les quand l'igname est prête." }),
      cover(), wait,
      put('abengo', 'Fa abɛ ngo no gu mu, na tia.', 'Put in the palm oil and mash.', "Mets l'huile de palme et écrase.", 'eto',
        { en: 'Drain the yam first, then mash it with the palm oil until it is evenly orange.', fr: "Égoutte d'abord l'igname, puis écrase-la avec l'huile de palme jusqu'à ce qu'elle soit bien orange." }),
      put('gyeene', 'Fa gyeene no fra mu.', 'Mix in the onion.', "Mélange l'oignon."),
      put('salt', 'Fa nkyene kakra gu mu.', 'Put in a little salt.', 'Mets un peu de sel.'),
      kee({ en: 'Put the halved eggs on top of the orange mash.', fr: "Pose les œufs coupés en deux sur la purée orange." }),
      give,
    ],
    method: [
      { en: 'Boil peeled yam with eggs until the yam is very soft; peel the eggs.', fr: "Fais bouillir l'igname épluchée avec les œufs jusqu'à ce qu'elle soit très tendre ; écale les œufs." },
      { en: 'Mash the drained yam with red palm oil, chopped onion and salt.', fr: "Écrase l'igname égouttée avec l'huile de palme rouge, l'oignon haché et le sel." },
      { en: 'Serve with the eggs (and avocado) on top.', fr: "Sers avec les œufs (et l'avocat) dessus." },
    ],
    extra: { en: 'Ɛtɔ made with plantain is called "oto" in some towns; it is also sprinkled on the ground as an offering at festivals.', fr: "L'ɛtɔ au plantain s'appelle « oto » dans certaines villes ; on en répand aussi au sol en offrande lors des fêtes." },
  },
];
