// Shona dishes cooked with Amai inside stage 6 lessons (12/14; LiveCook, same engine as Igbo's dishes.ts). Each one in
// its real order, simplified to one pot like the Igbo ones; `tip` = the real cooking tip, `method` = the full recipe.
// Sources: notes/shona-dishes.md. Every Shona line needs native review. Commands are imperatives (same for anyone).
import type { Dish, DishStep, Ingredient, PotLook } from './dishes';

type T = { en: string; fr: string };
const sn = (id: string, name: string, en: string, fr: string, price = 20, words: string[] = []): Ingredient =>
  ({ id, ig: name, en, fr, stall: 'veg', price, words });

/** Amai's basket. Salt (munyu), pepper (mhiripiri) and firewood (huni) are in the kitchen. */
export const SN_INGREDIENTS: Record<string, Ingredient> = {
  upfu: sn('upfu', 'upfu', 'white maize meal', 'farine de maïs blanc'),
  muriwo: sn('muriwo', 'muriwo', 'leafy greens', 'légumes verts'),
  dovi: sn('dovi', 'dovi', 'peanut butter', "beurre d'arachide"),
  mupunga: sn('mupunga', 'mupunga', 'rice', 'riz'),
  hanyanisi: sn('hanyanisi', 'hanyanisi', 'onion', 'oignon'),
  madomasi: sn('madomasi', 'madomasi', 'tomatoes', 'tomates'),
  mafuta: sn('mafuta', 'mafuta', 'cooking oil', 'huile'),
  huku: sn('huku', 'huku', 'chicken', 'poulet'),
};

const fire: DishStep = { goal: 'fire:wood', ig: 'Ndapota, isa huni mumoto.', en: 'Please put firewood on the fire.', fr: "S'il te plaît, mets du bois dans le feu." };
const put = (ing: string, ig: string, en: string, fr: string, look?: PotLook, tip?: T): DishStep => ({ goal: `pot:${ing}`, ig, en, fr, look, tip });
const cover = (tip?: T): DishStep => ({ goal: 'cover', ig: 'Vhara hari.', en: 'Cover the pot.', fr: 'Couvre la marmite.', tip });
const wait: DishStep = { goal: 'cooked', ig: 'Mira! Chikafu chiri kubikwa.', en: 'Wait! The food is cooking.', fr: 'Attends ! Le repas cuit.' };
const kee = (tip?: T): DishStep => ({ goal: 'kee', tip, ig: 'Chikafu chaibva! Tora ndiro, isa chikafu.',
  en: 'The food is ready! Take a plate and dish it up.', fr: "C'est prêt ! Prends une assiette et sers." });
const give: DishStep = { goal: 'give', ig: 'Ndapota, ndipe chikafu.', en: 'Please give me the food.', fr: "Donne-moi le repas, s'il te plaît." };
const salt = put('salt', 'Isa munyu mushoma.', 'Put in a little salt.', 'Mets un peu de sel.');

export const SN_DISHES: Dish[] = [
  {
    id: 'sadza', ig: 'Sadza', en: 'Maize-meal porridge', fr: 'Sadza (bouillie de maïs)', icon: 'dish_sadza',
    from: { en: 'Every home in Zimbabwe, every day: the staple food', fr: 'Tous les foyers du Zimbabwe, chaque jour : le plat de base' },
    about: { en: 'White maize meal (upfu) is stirred into boiling water, first a little to make a thin porridge, then more and more with the wooden mugoti until it is stiff. You eat it with your right hand, rolled into a ball and dipped in the relish.',
      fr: "La farine de maïs blanc (upfu) est versée dans l'eau bouillante, d'abord un peu pour une bouillie claire, puis de plus en plus avec la spatule en bois (mugoti) jusqu'à ce qu'elle soit ferme. On la mange de la main droite, roulée en boule et trempée dans la sauce." },
    served: { en: 'with muriwo (greens) and meat or beans', fr: 'avec du muriwo (légumes verts) et de la viande ou des haricots' },
    buy: ['upfu'],
    steps: [
      fire,
      put('upfu', 'Isa upfu mumvura, uye runga.', 'Put the maize meal in the water and stir.', "Mets la farine de maïs dans l'eau et remue.", 'sadza',
        { en: 'A little meal first for a thin porridge, then more, a handful at a time, stirring hard with the wooden mugoti.', fr: "Un peu de farine d'abord pour une bouillie claire, puis davantage, poignée par poignée, en remuant fort avec le mugoti en bois." }),
      cover({ en: 'Let it steam on low heat for a few minutes.', fr: 'Laisse cuire à la vapeur à feu doux quelques minutes.' }),
      wait,
      kee({ en: 'It is ready when it is stiff and smooth and comes away from the pot.', fr: "C'est prêt quand c'est ferme et lisse et que ça se détache de la marmite." }),
      give,
    ],
    method: [
      { en: 'Bring water to the boil. Mix a cup of maize meal with cold water and stir it in: a thin porridge (bota).', fr: "Porte l'eau à ébullition. Mélange une tasse de farine à l'eau froide et incorpore-la : une bouillie claire (bota)." },
      { en: 'Cover and let it bubble for about 10 minutes.', fr: 'Couvre et laisse bouillonner environ 10 minutes.' },
      { en: 'Add more meal bit by bit, stirring hard, until stiff; let it steam a few minutes, then shape it with a wet spoon.', fr: "Ajoute la farine petit à petit en remuant fort jusqu'à ce que ce soit ferme ; laisse cuire à la vapeur quelques minutes, puis façonne avec une cuillère mouillée." },
    ],
    extra: { en: 'The same food is called pap in South Africa and nsima in Malawi. Sadza made from rapoko (finger millet) is darker.', fr: "Le même plat s'appelle pap en Afrique du Sud et nsima au Malawi. Le sadza de rapoko (éleusine) est plus foncé." },
  },
  {
    id: 'muriwo', ig: 'Muriwo une dovi', en: 'Greens in peanut butter', fr: "Légumes verts au beurre d'arachide", icon: 'dish_muriwo',
    from: { en: 'Homes all over Zimbabwe: the everyday relish next to sadza', fr: "Les foyers de tout le Zimbabwe : l'accompagnement de tous les jours avec le sadza" },
    about: { en: 'Leafy greens (covo, rape or pumpkin leaves) are cooked with onion and tomato, then peanut butter (dovi) is stirred in to make a creamy sauce.',
      fr: "Des légumes verts (chou covo, colza ou feuilles de courge) sont cuits avec oignon et tomate, puis on y ajoute du beurre d'arachide (dovi) pour une sauce crémeuse." },
    served: { en: 'with sadza', fr: 'avec du sadza' },
    buy: ['muriwo', 'hanyanisi', 'madomasi', 'dovi', 'mafuta'],
    steps: [
      fire,
      put('mafuta', 'Dira mafuta muhari.', 'Pour the oil into the pot.', "Verse l'huile dans la marmite.", 'oil'),
      put('hanyanisi', 'Isa hanyanisi.', 'Put the onion in.', "Mets l'oignon."),
      put('madomasi', 'Isa madomasi.', 'Put in the tomatoes.', 'Mets les tomates.', 'red'),
      put('muriwo', 'Isa muriwo muhari.', 'Put the greens in the pot.', 'Mets les légumes verts dans la marmite.', 'green',
        { en: 'Cut the leaves thin, like ribbons; they cook in a few minutes and stay green.', fr: 'Coupe les feuilles en fines lanières ; elles cuisent en quelques minutes et restent vertes.' }),
      put('dovi', 'Isa dovi, uye runga.', 'Put in the peanut butter and stir.', "Mets le beurre d'arachide et remue.", 'dovi',
        { en: "Loosen the peanut butter with a little hot water first so it melts into the greens.", fr: "Délaye d'abord le beurre d'arachide dans un peu d'eau chaude pour qu'il fonde dans les légumes." }),
      salt,
      kee({ en: 'It is ready when the sauce is smooth and creamy.', fr: "C'est prêt quand la sauce est lisse et crémeuse." }),
      give,
    ],
    method: [
      { en: 'Fry onion in oil, add chopped tomatoes and cook until soft.', fr: "Fais revenir l'oignon dans l'huile, ajoute les tomates hachées et cuis jusqu'à ce qu'elles soient tendres." },
      { en: 'Add the thinly cut greens and a splash of water; cook 5-10 minutes.', fr: "Ajoute les légumes coupés finement et un peu d'eau ; cuis 5 à 10 minutes." },
      { en: 'Stir in peanut butter loosened with hot water; season with salt and simmer 5 minutes.', fr: "Incorpore le beurre d'arachide délayé à l'eau chaude ; sale et laisse mijoter 5 minutes." },
    ],
    extra: { en: 'Without dovi it is just muriwo; dried greens (mufushwa) are cooked the same way in the dry season.', fr: "Sans dovi, c'est simplement du muriwo ; en saison sèche on cuisine de la même façon des légumes séchés (mufushwa)." },
  },
  {
    id: 'mupunga', ig: 'Mupunga une dovi', en: 'Rice with peanut butter', fr: "Riz au beurre d'arachide", icon: 'dish_mupunga',
    from: { en: 'Zimbabwe, often for Sunday lunch and special days', fr: 'Le Zimbabwe, souvent pour le déjeuner du dimanche et les jours de fête' },
    about: { en: 'Rice is boiled until soft, then peanut butter is stirred through it so every grain is creamy and nutty.',
      fr: "Le riz est bouilli jusqu'à être tendre, puis on y mélange du beurre d'arachide : chaque grain devient crémeux et parfumé." },
    served: { en: 'with chicken or beef stew and greens', fr: 'avec un ragoût de poulet ou de bœuf et des légumes verts' },
    buy: ['mupunga', 'dovi'],
    steps: [
      fire,
      put('mupunga', 'Isa mupunga mumvura.', 'Put the rice in the water.', "Mets le riz dans l'eau.", 'water',
        { en: 'Rinse the rice first; use about two cups of water for one cup of rice.', fr: "Rince d'abord le riz ; compte environ deux tasses d'eau pour une tasse de riz." }),
      cover(), wait,
      put('dovi', 'Isa dovi, uye runga.', 'Put in the peanut butter and stir.', "Mets le beurre d'arachide et remue.", 'dovirice',
        { en: 'Stir the peanut butter in while the rice is still hot and a little wet.', fr: "Mélange le beurre d'arachide pendant que le riz est encore chaud et un peu humide." }),
      salt,
      kee({ en: 'It is ready when every grain is coated and pale brown.', fr: "C'est prêt quand chaque grain est enrobé et brun clair." }),
      give,
    ],
    method: [
      { en: 'Boil rinsed rice in salted water until soft and almost dry.', fr: "Fais bouillir le riz rincé dans l'eau salée jusqu'à ce qu'il soit tendre et presque sec." },
      { en: 'Stir in 2-3 spoons of peanut butter with a little hot water.', fr: "Incorpore 2 à 3 cuillères de beurre d'arachide avec un peu d'eau chaude." },
      { en: 'Cover on low heat for 5 minutes, then fluff and serve.', fr: 'Couvre à feu doux 5 minutes, puis égrène et sers.' },
    ],
    extra: { en: 'Some cooks use pounded roasted peanuts instead of peanut butter from a jar.', fr: "Certains utilisent des arachides grillées pilées au lieu du beurre d'arachide en pot." },
  },
  {
    id: 'huku', ig: 'Huku', en: 'Chicken stew', fr: 'Ragoût de poulet', icon: 'dish_huku',
    from: { en: 'Zimbabwe: the dish for guests, Sundays and festivals (often a free-range road-runner chicken)', fr: 'Le Zimbabwe : le plat des invités, du dimanche et des fêtes (souvent un poulet fermier)' },
    about: { en: 'Chicken pieces are browned and simmered with onion and tomato until the meat is tender and the sauce is thick and red.',
      fr: "Les morceaux de poulet sont dorés puis mijotés avec oignon et tomate jusqu'à ce que la viande soit tendre et la sauce épaisse et rouge." },
    served: { en: 'with sadza or rice and muriwo', fr: 'avec du sadza ou du riz et du muriwo' },
    buy: ['huku', 'hanyanisi', 'madomasi', 'mafuta'],
    steps: [
      fire,
      put('huku', 'Isa huku muhari.', 'Put the chicken in the pot.', 'Mets le poulet dans la marmite.', 'broth',
        { en: 'A free-range chicken (huku yechivanhu) is tougher: boil it longer before the sauce goes in.', fr: "Un poulet fermier (huku yechivanhu) est plus ferme : fais-le bouillir plus longtemps avant la sauce." }),
      put('hanyanisi', 'Isa hanyanisi.', 'Put the onion in.', "Mets l'oignon."),
      put('madomasi', 'Isa madomasi, uye runga.', 'Put in the tomatoes and stir.', 'Mets les tomates et remue.', 'red'),
      salt,
      cover({ en: 'Simmer slowly for 30-45 minutes and stir now and then.', fr: 'Laisse mijoter doucement 30 à 45 minutes et remue de temps en temps.' }),
      wait,
      kee({ en: 'It is ready when the meat comes off the bone and the sauce is thick.', fr: "C'est prêt quand la viande se détache de l'os et que la sauce est épaisse." }),
      give,
    ],
    method: [
      { en: 'Boil the chicken pieces with salt until nearly tender; keep the stock.', fr: "Fais bouillir les morceaux de poulet avec du sel jusqu'à ce qu'ils soient presque tendres ; garde le bouillon." },
      { en: 'Brown them in oil, add onion, then tomatoes and a little stock.', fr: "Fais-les dorer dans l'huile, ajoute l'oignon, puis les tomates et un peu de bouillon." },
      { en: 'Simmer until the sauce is thick; serve with sadza.', fr: "Laisse mijoter jusqu'à ce que la sauce soit épaisse ; sers avec du sadza." },
    ],
    extra: { en: 'Some families add curry powder or a spoon of peanut butter to the sauce.', fr: "Certaines familles ajoutent du curry ou une cuillère de beurre d'arachide à la sauce." },
  },
];
