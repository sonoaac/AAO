// Mooré dishes cooked with Ma inside stage 6 lessons (12/17; LiveCook, same engine as Igbo's dishes.ts). Each one in
// its real order, simplified to one pot like the Igbo ones; `tip` = the real cooking tip, `method` = the full recipe.
// Words checked in the SIL Mooré dictionary (notes/moore-dishes.md): zom flour, sagbo tô, zẽedo sauce, toe-neega powder of
// dried baobab leaves ("A tɩ fãra toe-buls n na n dʋg zẽedo"), kaam oil / butter, albasle onion, bɛnga beans, samsa bean
// fritters, yamsem salt, rʋko pot ("Pibl rʋkã" = cover the pot), laase plate, raado firewood. Commands follow the stage 6
// kitchen lines (Ning raado bugmã pʋgẽ). Every Mooré line needs native review.
import type { Dish, DishStep, Ingredient, PotLook } from './dishes';

type T = { en: string; fr: string };
const mo = (id: string, name: string, en: string, fr: string, price = 20, words: string[] = []): Ingredient =>
  ({ id, ig: name, en, fr, stall: 'veg', price, words });

/** Ma's basket. Salt (yamsem), pepper (kipare) and firewood (raado) are in the kitchen. */
export const MO_INGREDIENTS: Record<string, Ingredient> = {
  zom: mo('zom', 'zom', 'flour', 'farine'),
  toeneega: mo('toeneega', 'toe-neega', 'dried baobab-leaf powder', 'poudre de feuilles de baobab'),
  kaam: mo('kaam', 'kaam', 'oil', 'huile'),
  albasle: mo('albasle', 'albasle', 'onion', 'oignon'),
  benga: mo('benga', 'bɛnga', 'beans', 'haricots'),
};

const fire: DishStep = { goal: 'fire:wood', ig: 'Ning raado bugmã pʋgẽ.', en: 'Put the firewood in the fire.', fr: 'Mets le bois dans le feu.' };
const put = (ing: string, ig: string, en: string, fr: string, look?: PotLook, tip?: T): DishStep => ({ goal: `pot:${ing}`, ig, en, fr, look, tip });
const cover = (tip?: T): DishStep => ({ goal: 'cover', ig: 'Pibl rʋkã.', en: 'Cover the pot.', fr: 'Couvre la marmite.', tip });
const wait: DishStep = { goal: 'cooked', ig: 'Gũ!', en: 'Wait!', fr: 'Attends !' };
const kee = (tip?: T): DishStep => ({ goal: 'kee', tip, ig: 'Rɩɩbã bɩɩme! Rɩk laasã.', en: 'The food is cooked! Take the plate.', fr: "Le repas est cuit ! Prends l'assiette." });
const give: DishStep = { goal: 'give', ig: 'Kõ-m laasã.', en: 'Give me the plate.', fr: "Donne-moi l'assiette." };
const salt = put('salt', 'Ning yamsem rʋkã pʋgẽ.', 'Put the salt in the pot.', 'Mets le sel dans la marmite.');
const oil = put('kaam', 'Ning kaam rʋkã pʋgẽ.', 'Put the oil in the pot.', "Mets l'huile dans la marmite.", 'fryoil');
const onion = put('albasle', 'Ning albasle rʋkã pʋgẽ.', 'Put the onion in the pot.', "Mets l'oignon dans la marmite.");

export const MO_DISHES: Dish[] = [
  {
    id: 'sagbo', ig: 'Sagbo', en: 'Tô (stiff millet porridge)', fr: 'Tô (pâte de mil)', icon: 'dish_sagbo',
    from: { en: 'All of Burkina Faso: the everyday meal of almost every Mossi home', fr: 'Tout le Burkina Faso : le repas de tous les jours de presque chaque foyer mossi' },
    about: { en: 'Millet, sorghum or maize flour is stirred into boiling water with a flat wooden spoon until it turns into a thick, smooth paste that holds its shape.',
      fr: "La farine de mil, de sorgho ou de maïs est remuée dans l'eau bouillante avec une spatule en bois jusqu'à devenir une pâte épaisse et lisse qui tient sa forme." },
    served: { en: 'in a bowl, eaten with the right hand and dipped in a sauce (zẽedo)', fr: 'dans un plat, mangé de la main droite et trempé dans une sauce (zẽedo)' },
    buy: ['zom'],
    steps: [
      fire,
      put('zom', 'Ning zom rʋkã pʋgẽ.', 'Put the flour in the pot.', 'Mets la farine dans la marmite.', 'sadza',
        { en: 'The water boils first; a little flour makes a thin porridge, then more flour is stirred in hard until it is thick.', fr: "L'eau bout d'abord ; un peu de farine fait une bouillie claire, puis on ajoute la farine en remuant fort jusqu'à ce que ce soit épais." }),
      cover({ en: 'The pot is covered for a few minutes so the tô cooks through.', fr: 'On couvre la marmite quelques minutes pour que le tô cuise bien.' }),
      wait,
      kee({ en: 'Scoop it out with a wet calabash so it comes out in smooth round mounds.', fr: "On le sert avec une calebasse mouillée pour faire de belles boules lisses." }),
      give,
    ],
    method: [
      { en: 'Bring water to the boil in a big pot.', fr: "Porte l'eau à ébullition dans une grande marmite." },
      { en: 'Stir in a little flour mixed with cold water to make a thin porridge; let it cook.', fr: "Ajoute un peu de farine délayée dans l'eau froide pour faire une bouillie claire ; laisse cuire." },
      { en: 'Add the rest of the flour bit by bit, turning hard with the spoon until the paste is thick and smooth.', fr: "Ajoute le reste de la farine petit à petit, en tournant fort jusqu'à ce que la pâte soit épaisse et lisse." },
    ],
    extra: { en: 'Some cooks add a little tamarind or lemon water so the tô stays firm.', fr: "Certaines cuisinières ajoutent un peu d'eau de tamarin ou de citron pour que le tô reste ferme." },
  },
  {
    id: 'benga', ig: 'Bɛnga', en: 'Beans', fr: 'Haricots (benga)', icon: 'dish_benga',
    from: { en: 'All of Burkina Faso: cheap, filling and sold at the roadside in the morning', fr: 'Tout le Burkina Faso : pas cher, nourrissant, vendu au bord de la route le matin' },
    about: { en: 'Black-eyed beans are boiled until soft, then a little oil or shea butter, onion and salt go in.',
      fr: "Les haricots (niébé) cuisent jusqu'à être tendres, puis on ajoute un peu d'huile ou de beurre de karité, d'oignon et de sel." },
    served: { en: 'in a bowl with oil and hot pepper on top, sometimes with rice', fr: "dans un bol avec de l'huile et du piment dessus, parfois avec du riz" },
    buy: ['benga', 'kaam', 'albasle'],
    steps: [
      fire,
      put('benga', 'Ning bɛnga rʋkã pʋgẽ.', 'Put the beans in the pot.', 'Mets les haricots dans la marmite.', 'madesu',
        { en: 'Pick out the little stones first and wash the beans; they boil a long time until soft.', fr: "Enlève d'abord les petits cailloux et lave les haricots ; ils cuisent longtemps jusqu'à être tendres." }),
      cover(),
      wait,
      put('kaam', 'Ning kaam rʋkã pʋgẽ.', 'Put the oil in the pot.', "Mets l'huile dans la marmite.", 'madesu',
        { en: 'Shea butter (kaam) gives the beans their taste.', fr: 'Le beurre de karité (kaam) donne leur goût aux haricots.' }),
      onion,
      salt,
      kee({ en: 'A spoon of hot pepper on top for those who like it.', fr: 'Une cuillère de piment dessus pour ceux qui aiment.' }),
      give,
    ],
    method: [
      { en: 'Sort and wash the black-eyed beans.', fr: 'Trie et lave les haricots (niébé).' },
      { en: 'Boil them in plenty of water (some add a pinch of potash) until soft.', fr: "Fais-les bouillir dans beaucoup d'eau (certains ajoutent une pincée de potasse) jusqu'à ce qu'ils soient tendres." },
      { en: 'Add oil or shea butter, sliced onion and salt; cook a few minutes more.', fr: "Ajoute l'huile ou le beurre de karité, l'oignon émincé et le sel ; cuis encore quelques minutes." },
    ],
    extra: { en: 'Benga is often eaten with attiéké or rice from street sellers.', fr: "Le benga se mange souvent avec de l'attiéké ou du riz chez les vendeuses de rue." },
  },
  {
    id: 'samsa', ig: 'Samsa', en: 'Bean fritters', fr: 'Beignets de haricot (samsa)', icon: 'dish_samsa',
    from: { en: 'All of Burkina Faso: a breakfast and evening snack sold hot from big pans', fr: 'Tout le Burkina Faso : un en-cas du matin et du soir vendu chaud dans de grandes poêles' },
    about: { en: 'Soaked black-eyed beans are skinned and ground into a paste with onion and salt, then spoonfuls are fried in hot oil until golden.',
      fr: "Les haricots trempés sont dépelliculés et écrasés en pâte avec oignon et sel, puis on fait frire des cuillerées dans l'huile chaude jusqu'à ce qu'elles soient dorées." },
    served: { en: 'hot, with a little hot-pepper powder, often with porridge (koko)', fr: 'chauds, avec un peu de poudre de piment, souvent avec de la bouillie' },
    buy: ['kaam', 'benga', 'albasle'],
    steps: [
      fire,
      oil,
      put('benga', 'Ning bɛnga rʋkã pʋgẽ.', 'Put the beans in the pot.', 'Mets les haricots dans la marmite.', 'kosai',
        { en: 'The beans were soaked, skinned and ground with onion into a paste; spoonfuls go into the hot oil.', fr: "Les haricots ont été trempés, dépelliculés et écrasés avec l'oignon en pâte ; on en met des cuillerées dans l'huile chaude." }),
      wait,
      kee({ en: 'Turn them once; take them out when golden and let the oil drip off.', fr: "Retourne-les une fois ; sors-les quand ils sont dorés et laisse l'huile s'égoutter." }),
      give,
    ],
    method: [
      { en: 'Soak the beans, rub off the skins and grind them with onion and salt.', fr: "Fais tremper les haricots, frotte pour enlever la peau et écrase-les avec l'oignon et le sel." },
      { en: 'Beat the paste until it is light and full of air.', fr: "Bats la pâte jusqu'à ce qu'elle soit légère et pleine d'air." },
      { en: 'Fry spoonfuls in hot oil, turning once, until golden.', fr: "Fais frire des cuillerées dans l'huile chaude, en retournant une fois, jusqu'à ce qu'elles soient dorées." },
    ],
    extra: { en: 'The same fritter is called kosai in Hausa and akara in Yoruba.', fr: "Le même beignet s'appelle kosai en haoussa et akara en yoruba." },
  },
  {
    id: 'zeedo', ig: 'Zẽedo', en: 'Baobab-leaf sauce', fr: 'Sauce aux feuilles de baobab', icon: 'dish_zeedo',
    from: { en: 'All of Burkina Faso: the sauce that goes with the tô in the evening', fr: 'Tout le Burkina Faso : la sauce qui accompagne le tô le soir' },
    about: { en: 'Young baobab leaves are dried and pounded into a green powder (toe-neega) that thickens the sauce and makes it a little slimy, with soumbala, onion, oil and salt.',
      fr: "Les jeunes feuilles de baobab sont séchées et pilées en poudre verte (toe-neega) qui épaissit la sauce et la rend un peu gluante, avec du soumbala, de l'oignon, de l'huile et du sel." },
    served: { en: 'beside a bowl of hot tô (sagbo); you dip each piece of tô in it', fr: 'à côté d’un plat de tô (sagbo) chaud ; on trempe chaque morceau de tô dedans' },
    buy: ['kaam', 'albasle', 'toeneega'],
    steps: [
      fire,
      oil,
      onion,
      put('toeneega', 'Ning toe-neega rʋkã pʋgẽ.', 'Put the baobab-leaf powder in the pot.', 'Mets la poudre de feuilles de baobab dans la marmite.', 'kuka',
        { en: 'The powder is whisked in a little at a time so it does not make lumps.', fr: "On ajoute la poudre petit à petit en fouettant pour éviter les grumeaux." }),
      salt,
      cover(),
      wait,
      kee({ en: 'Sauce in a small bowl, tô in the big one.', fr: 'La sauce dans un petit bol, le tô dans le grand.' }),
      give,
    ],
    method: [
      { en: 'Heat oil, fry the onion; add water, soumbala and a little dried fish or meat if you have it.', fr: "Chauffe l'huile, fais revenir l'oignon ; ajoute de l'eau, du soumbala et un peu de poisson séché ou de viande si tu en as." },
      { en: 'When it boils, whisk in the baobab-leaf powder little by little.', fr: "Quand ça bout, ajoute la poudre de feuilles de baobab petit à petit en fouettant." },
      { en: 'Salt, simmer a few minutes and serve with tô.', fr: 'Sale, laisse mijoter quelques minutes et sers avec le tô.' },
    ],
    extra: { en: 'The Hausa make the same sauce and call it miyan kuka.', fr: 'Les Haoussa font la même sauce et l’appellent miyan kuka.' },
  },
];
