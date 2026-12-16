// Swahili dishes cooked with Mama inside stage 6 lessons (12/13; LiveCook, same engine as Igbo's dishes.ts). Each one in
// its real order, simplified to one pot like the Igbo ones; `tip` = the real cooking tip, `method` = the full recipe.
// Sources: notes/swahili-dishes.md. Every Swahili line needs native review. Commands are imperatives (same for anyone).
import type { Dish, DishStep, Ingredient, PotLook } from './dishes';

type T = { en: string; fr: string };
const sw = (id: string, name: string, en: string, fr: string, price = 20, words: string[] = []): Ingredient =>
  ({ id, ig: name, en, fr, stall: 'veg', price, words });

/** Mama's basket. Salt (chumvi), pepper (pilipili) and firewood (kuni) are in the kitchen. */
export const SW_INGREDIENTS: Record<string, Ingredient> = {
  muhogo: sw('muhogo', 'muhogo', 'cassava', 'manioc'),
  mchele: sw('mchele', 'mchele', 'rice', 'riz'),
  tui: sw('tui', 'tui la nazi', 'coconut milk', 'lait de coco'),
  unga: sw('unga', 'unga wa maandazi', 'mandazi dough', 'pâte à mandazi'),
  mafuta: sw('mafuta', 'mafuta', 'cooking oil', 'huile'),
  maharage: sw('maharage', 'maharage', 'red beans', 'haricots rouges'),
  kitunguu: sw('kitunguu', 'kitunguu', 'onion', 'oignon'),
};

const fire: DishStep = { goal: 'fire:wood', ig: 'Tafadhali, weka kuni motoni.', en: 'Please put firewood on the fire.', fr: "S'il te plaît, mets du bois dans le feu." };
const put = (ing: string, ig: string, en: string, fr: string, look?: PotLook, tip?: T): DishStep => ({ goal: `pot:${ing}`, ig, en, fr, look, tip });
const cover = (tip?: T): DishStep => ({ goal: 'cover', ig: 'Funika sufuria.', en: 'Cover the pot.', fr: 'Couvre la marmite.', tip });
const wait = (what: 'mchuzi' | 'chakula'): DishStep => what === 'mchuzi'
  ? { goal: 'cooked', ig: 'Subiri! Mchuzi unapikwa.', en: 'Wait! The stew is cooking.', fr: 'Attends ! La sauce cuit.' }
  : { goal: 'cooked', ig: 'Subiri! Chakula kinapikwa.', en: 'Wait! The food is cooking.', fr: 'Attends ! Le repas cuit.' };
const kee = (what: 'mchuzi' | 'chakula', tip?: T): DishStep => ({ goal: 'kee', tip,
  ig: what === 'mchuzi' ? 'Mchuzi umeiva! Chukua sahani, pakua.' : 'Chakula kimeiva! Chukua sahani, pakua.',
  en: what === 'mchuzi' ? 'The stew is ready! Take a plate and dish it up.' : 'The food is ready! Take a plate and dish it up.',
  fr: what === 'mchuzi' ? 'La sauce est prête ! Prends une assiette et sers.' : "C'est prêt ! Prends une assiette et sers." });
const give = (what: 'mchuzi' | 'chakula'): DishStep => ({ goal: 'give', ig: `Tafadhali, nipe ${what}.`,
  en: `Please give me the ${what === 'mchuzi' ? 'stew' : 'food'}.`, fr: `Donne-moi ${what === 'mchuzi' ? 'la sauce' : 'le repas'}, s'il te plaît.` });

export const SW_DISHES: Dish[] = [
  {
    id: 'muhogo', ig: 'Muhogo wa kuchemsha', en: 'Boiled cassava', fr: 'Manioc bouilli', icon: 'dish_muhogo',
    from: { en: 'Homes and street corners all along the coast, from Lamu to Dar es Salaam', fr: 'Les maisons et les coins de rue de toute la côte, de Lamu à Dar es Salaam' },
    about: { en: 'Sweet cassava is peeled, cut into pieces and boiled with a little salt until soft. It is eaten with tea in the morning, with pilipili (chilli) and lime, or with a fish or bean stew.',
      fr: "Le manioc doux est épluché, coupé en morceaux et bouilli avec un peu de sel jusqu'à ce qu'il soit tendre. On le mange avec le thé le matin, avec du pilipili (piment) et du citron vert, ou avec une sauce de poisson ou de haricots." },
    served: { en: 'with chai, or with pilipili and lime', fr: 'avec du chai, ou avec du pilipili et du citron vert' },
    buy: ['muhogo'],
    steps: [
      fire,
      put('muhogo', 'Weka muhogo kwenye sufuria.', 'Put the cassava in the pot.', 'Mets le manioc dans la marmite.', 'water',
        { en: 'Peel off the brown bark and the pink skin under it, cut it in pieces, rinse and cover with water.', fr: "Enlève l'écorce brune et la peau rose dessous, coupe en morceaux, rince et couvre d'eau." }),
      put('salt', 'Weka chumvi kidogo.', 'Put in a little salt.', 'Mets un peu de sel.'),
      cover(), wait('chakula'),
      kee('chakula', { en: 'It is ready when it turns soft and a little see-through; take out the hard string in the middle.', fr: "C'est prêt quand il devient tendre et un peu translucide ; enlève le fil dur du milieu." }),
      give('chakula'),
    ],
    method: [
      { en: 'Peel the cassava (bark and the pink inner skin) and cut it into short pieces.', fr: "Épluche le manioc (écorce et peau rose) et coupe-le en petits morceaux." },
      { en: 'Rinse, cover with water, add a pinch of salt and boil 20-30 minutes until soft.', fr: "Rince, couvre d'eau, ajoute une pincée de sel et fais bouillir 20-30 minutes jusqu'à ce qu'il soit tendre." },
      { en: 'Drain, pull out the woody core, and serve hot.', fr: 'Égoutte, retire le cœur fibreux et sers chaud.' },
    ],
    extra: { en: 'Muhogo wa nazi is the same cassava finished in coconut milk; at night street sellers fry or grill it and sprinkle chilli on top.', fr: "Le muhogo wa nazi, c'est le même manioc fini dans le lait de coco ; le soir, les vendeurs de rue le font frire ou griller avec du piment dessus." },
  },
  {
    id: 'wali', ig: 'Wali wa nazi', en: 'Coconut rice', fr: 'Riz au coco', icon: 'dish_wali',
    from: { en: 'The Swahili coast and Zanzibar: the rice of every family meal', fr: 'La côte swahili et Zanzibar : le riz de chaque repas de famille' },
    about: { en: 'Rice cooked in coconut milk with a little salt until the milk is absorbed and the grains are soft and fragrant. It is eaten with fish, bean or chicken stew.',
      fr: "Du riz cuit dans le lait de coco avec un peu de sel jusqu'à ce que le lait soit absorbé et le grain tendre et parfumé. On le mange avec une sauce de poisson, de haricots ou de poulet." },
    served: { en: 'with samaki (fish) or maharage ya nazi', fr: 'avec du samaki (poisson) ou du maharage ya nazi' },
    buy: ['mchele', 'tui'],
    steps: [
      fire,
      put('tui', 'Weka tui la nazi kwenye sufuria.', 'Put the coconut milk in the pot.', 'Mets le lait de coco dans la marmite.', undefined,
        { en: 'Grate a fresh coconut on the mbuzi, add warm water and squeeze: that is tui. Bring it to the boil.', fr: "Râpe une noix de coco fraîche sur le mbuzi, ajoute de l'eau tiède et presse : c'est le tui. Porte à ébullition." }),
      put('salt', 'Weka chumvi.', 'Put in the salt.', 'Mets le sel.'),
      put('mchele', 'Weka mchele.', 'Put in the rice.', 'Mets le riz.', 'rice',
        { en: 'Wash the rice well first so it does not stick.', fr: "Lave bien le riz d'abord pour qu'il ne colle pas." }),
      cover({ en: 'Cook on a low fire with the lid on; some cooks put hot charcoal on the lid too.', fr: 'Cuis à feu doux avec le couvercle ; certains mettent aussi des braises sur le couvercle.' }),
      wait('chakula'),
      kee('chakula', { en: 'Fluff it with a spoon: every grain should be soft and separate.', fr: 'Aère avec une cuillère : chaque grain doit être tendre et séparé.' }),
      give('chakula'),
    ],
    method: [
      { en: 'Make coconut milk: grate a coconut, mix with warm water and squeeze through a cloth.', fr: "Fais le lait de coco : râpe une noix de coco, mélange avec de l'eau tiède et presse dans un tissu." },
      { en: 'Bring the coconut milk to the boil with salt.', fr: 'Porte le lait de coco à ébullition avec le sel.' },
      { en: 'Add the washed rice, stir once, and cook on low heat with the lid on until the milk is absorbed (about 20 minutes).', fr: "Ajoute le riz lavé, remue une fois et cuis à feu doux couvert jusqu'à absorption du lait (environ 20 minutes)." },
      { en: 'Fluff with a spoon and serve.', fr: 'Aère avec une cuillère et sers.' },
    ],
    extra: { en: 'For pilau the rice is cooked in meat stock with cumin, cardamom, cinnamon and cloves instead of coconut milk.', fr: "Pour le pilau, le riz cuit dans un bouillon de viande avec cumin, cardamome, cannelle et clous de girofle au lieu du lait de coco." },
  },
  {
    id: 'mandazi', ig: 'Maandazi', en: 'Mandazi (fried dough)', fr: 'Mandazi (beignets)', icon: 'dish_mandazi',
    from: { en: 'Breakfast all over East Africa, sold in the morning with chai', fr: "Le petit-déjeuner de toute l'Afrique de l'Est, vendu le matin avec le chai" },
    about: { en: 'A soft, slightly sweet dough of flour, sugar, coconut milk and cardamom is rolled out, cut into triangles and fried in hot oil until it puffs up and turns golden.',
      fr: "Une pâte tendre et un peu sucrée de farine, sucre, lait de coco et cardamome est étalée, coupée en triangles et frite dans l'huile chaude jusqu'à ce qu'elle gonfle et dore." },
    served: { en: 'with chai for kifungua kinywa (breakfast)', fr: 'avec le chai au kifungua kinywa (petit-déjeuner)' },
    buy: ['mafuta', 'unga'],
    steps: [
      fire,
      put('mafuta', 'Weka mafuta kwenye sufuria.', 'Put the oil in the pot.', "Mets l'huile dans la marmite.", 'fryoil',
        { en: 'Plenty of oil, hot but not smoking: a small piece of dough should rise at once.', fr: "Beaucoup d'huile, chaude mais sans fumer : un petit bout de pâte doit remonter tout de suite." }),
      put('unga', 'Weka maandazi kwenye mafuta.', 'Put the mandazi in the oil.', "Mets les mandazi dans l'huile.", 'mandazi',
        { en: 'The dough was kneaded with sugar, cardamom and coconut milk, left to rest, rolled and cut in triangles.', fr: 'La pâte a été pétrie avec sucre, cardamome et lait de coco, laissée reposer, étalée et coupée en triangles.' }),
      wait('chakula'),
      kee('chakula', { en: 'Turn them once; take them out when puffed and golden on both sides.', fr: "Retourne-les une fois ; sors-les quand ils sont gonflés et dorés des deux côtés." }),
      give('chakula'),
    ],
    method: [
      { en: 'Mix flour, sugar, ground cardamom and a little baking powder or yeast.', fr: 'Mélange farine, sucre, cardamome moulue et un peu de levure.' },
      { en: 'Knead with coconut milk into a soft dough and let it rest 30 minutes.', fr: 'Pétris avec le lait de coco en une pâte souple et laisse reposer 30 minutes.' },
      { en: 'Roll it out, cut circles into quarters (triangles).', fr: 'Étale-la, coupe des cercles en quatre (triangles).' },
      { en: 'Fry in hot oil, turning once, until puffed and golden; drain.', fr: "Fais frire dans l'huile chaude en retournant une fois, jusqu'à ce qu'ils soient gonflés et dorés ; égoutte." },
    ],
    extra: { en: 'On the coast many cooks use only coconut milk and no egg; in Uganda and inland Kenya some add milk instead.', fr: "Sur la côte, beaucoup n'utilisent que du lait de coco, sans œuf ; en Ouganda et à l'intérieur du Kenya, certains mettent du lait." },
  },
  {
    id: 'maharage', ig: 'Maharage ya nazi', en: 'Beans in coconut sauce', fr: 'Haricots au lait de coco', icon: 'dish_maharage',
    from: { en: 'Family dinners on the coast and in Zanzibar', fr: 'Les dîners de famille sur la côte et à Zanzibar' },
    about: { en: 'Red beans are boiled soft, then simmered with onion, tomato and turmeric and finished in coconut milk into a creamy stew. Eaten with wali, chapati or ugali.',
      fr: "Des haricots rouges bouillis jusqu'à être tendres, puis mijotés avec oignon, tomate et curcuma et finis au lait de coco en une sauce crémeuse. On les mange avec du wali, des chapati ou de l'ugali." },
    served: { en: 'with wali wa nazi or chapati', fr: 'avec du wali wa nazi ou des chapati' },
    buy: ['maharage', 'kitunguu', 'tui'],
    steps: [
      fire,
      put('maharage', 'Weka maharage kwenye sufuria.', 'Put the beans in the pot.', 'Mets les haricots dans la marmite.', 'water',
        { en: 'Soak the beans overnight; boil them in plenty of water until soft.', fr: "Fais tremper les haricots la nuit ; fais-les bouillir dans beaucoup d'eau jusqu'à ce qu'ils soient tendres." }),
      cover(), wait('mchuzi'),
      put('kitunguu', 'Weka kitunguu.', 'Put in the onion.', "Mets l'oignon."),
      put('tui', 'Weka tui la nazi, koroga.', 'Add the coconut milk and stir.', 'Ajoute le lait de coco et remue.', 'maharage',
        { en: 'Add the coconut milk last and keep the fire low, so it does not split.', fr: 'Ajoute le lait de coco en dernier et garde le feu doux pour qu\'il ne tranche pas.' }),
      put('salt', 'Weka chumvi.', 'Put in the salt.', 'Mets le sel.'),
      kee('mchuzi'), give('mchuzi'),
    ],
    method: [
      { en: 'Soak red beans overnight and boil until soft (about 1 hour).', fr: "Fais tremper les haricots rouges la nuit et fais-les bouillir jusqu'à ce qu'ils soient tendres (environ 1 heure)." },
      { en: 'Fry onion, tomato, garlic and a little turmeric or curry powder in oil.', fr: "Fais revenir oignon, tomate, ail et un peu de curcuma ou de curry dans l'huile." },
      { en: 'Add the beans, then the coconut milk; simmer gently 10 minutes and salt.', fr: 'Ajoute les haricots, puis le lait de coco ; laisse mijoter doucement 10 minutes et sale.' },
    ],
    extra: { en: 'Some cooks add a green chilli or a squeeze of lime at the end; on Fridays it often comes with mkate wa sinia (rice bread).', fr: "Certains ajoutent un piment vert ou un filet de citron vert à la fin ; le vendredi, on le sert souvent avec du mkate wa sinia (pain de riz)." },
  },
];
