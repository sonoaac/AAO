// Zulu dishes cooked with Mama inside stage 6 lessons (12/14; LiveCook, same engine as Igbo's dishes.ts). Each one in
// its real order, simplified to one pot like the Igbo ones; `tip` = the real cooking tip, `method` = the full recipe.
// Sources: notes/zulu-dishes.md. Every Zulu line needs native review. Commands are imperatives (same for anyone).
import type { Dish, DishStep, Ingredient, PotLook } from './dishes';

type T = { en: string; fr: string };
const zu = (id: string, name: string, en: string, fr: string, price = 20, words: string[] = []): Ingredient =>
  ({ id, ig: name, en, fr, stall: 'veg', price, words });

/** Mama's basket. Salt (usawoti), pepper (upelepele) and firewood (izinkuni) are in the kitchen. */
export const ZU_INGREDIENTS: Record<string, Ingredient> = {
  amadumbe: zu('amadumbe', 'amadumbe', 'amadumbe (taro)', 'amadumbe (taro)'),
  impuphu: zu('impuphu', 'impuphu', 'maize meal', 'farine de maïs'),
  ithanga: zu('ithanga', 'ithanga', 'pumpkin', 'courge'),
  isitambu: zu('isitambu', 'isitambu', 'samp (crushed maize)', 'maïs concassé'),
  ubhontshisi: zu('ubhontshisi', 'ubhontshisi', 'sugar beans', 'haricots'),
  anyanisi: zu('anyanisi', 'anyanisi', 'onion', 'oignon'),
};

const fire: DishStep = { goal: 'fire:wood', ig: 'Ngicela ufake izinkuni emlilweni.', en: 'Please put firewood on the fire.', fr: "S'il te plaît, mets du bois dans le feu." };
const put = (ing: string, ig: string, en: string, fr: string, look?: PotLook, tip?: T): DishStep => ({ goal: `pot:${ing}`, ig, en, fr, look, tip });
const cover = (tip?: T): DishStep => ({ goal: 'cover', ig: 'Vala ibhodwe.', en: 'Cover the pot.', fr: 'Couvre la marmite.', tip });
const wait: DishStep = { goal: 'cooked', ig: 'Linda! Ukudla kuyavuthwa.', en: 'Wait! The food is cooking.', fr: 'Attends ! Le repas cuit.' };
const kee = (tip?: T): DishStep => ({ goal: 'kee', tip, ig: 'Ukudla kuvuthiwe! Thatha ipuleti, uphake.',
  en: 'The food is ready! Take a plate and dish it up.', fr: "C'est prêt ! Prends une assiette et sers." });
const give: DishStep = { goal: 'give', ig: 'Ngicela unginike ukudla.', en: 'Please give me the food.', fr: "Donne-moi le repas, s'il te plaît." };

export const ZU_DISHES: Dish[] = [
  {
    id: 'amadumbe', ig: 'Amadumbe abilisiwe', en: 'Boiled amadumbe', fr: 'Amadumbe bouillis', icon: 'dish_amadumbe',
    from: { en: 'Gardens and homes all over KwaZulu-Natal, where amadumbe grow along the streams', fr: 'Les jardins et les maisons de tout le KwaZulu-Natal, où les amadumbe poussent le long des ruisseaux' },
    about: { en: 'Amadumbe (a kind of taro) are boiled in their brown skins with a little salt until soft, then peeled. They taste nutty, a bit like potato, and are eaten warm with tea or with stew.',
      fr: "Les amadumbe (une sorte de taro) sont bouillis dans leur peau brune avec un peu de sel jusqu'à être tendres, puis épluchés. Ils ont un goût de noisette, un peu comme la pomme de terre, et se mangent chauds avec le thé ou une sauce." },
    served: { en: 'warm, with tea, or with a meat stew', fr: 'chauds, avec le thé, ou avec un ragoût de viande' },
    buy: ['amadumbe'],
    steps: [
      fire,
      put('amadumbe', 'Faka amadumbe ebhodweni.', 'Put the amadumbe in the pot.', 'Mets les amadumbe dans la marmite.', 'water',
        { en: 'Scrub off the soil, leave the skins on and cover them with water.', fr: "Frotte la terre, laisse la peau et couvre-les d'eau." }),
      put('salt', 'Faka usawoti kancane.', 'Put in a little salt.', 'Mets un peu de sel.'),
      cover(), wait,
      kee({ en: 'They are ready when a fork goes in easily; peel them while warm (the raw skin can itch your hands).', fr: "C'est prêt quand la fourchette entre facilement ; épluche-les tièdes (la peau crue peut piquer les mains)." }),
      give,
    ],
    method: [
      { en: 'Wash the amadumbe well and put them, skins on, in a pot of water.', fr: "Lave bien les amadumbe et mets-les, avec la peau, dans une marmite d'eau." },
      { en: 'Add a pinch of salt and boil 30-40 minutes until soft.', fr: "Ajoute une pincée de sel et fais bouillir 30-40 minutes jusqu'à ce qu'ils soient tendres." },
      { en: 'Drain, peel and serve warm.', fr: 'Égoutte, épluche et sers chaud.' },
    ],
    extra: { en: 'Some cooks mash them with a little butter, or roast them in the coals of the fire.', fr: "Certains les écrasent avec un peu de beurre, ou les font rôtir dans les braises." },
  },
  {
    id: 'uphuthu', ig: 'Uphuthu namasi', en: 'Crumbly porridge with amasi', fr: 'Bouillie émiettée et amasi', icon: 'dish_uphuthu',
    from: { en: 'Zulu homes everywhere: the everyday meal, at home and at every gathering', fr: 'Les foyers zoulous partout : le repas de tous les jours, à la maison et à chaque rassemblement' },
    about: { en: 'Maize meal is poured into boiling salted water and steamed without stirring, then broken up with a fork into dry crumbs. Mixed with cold amasi (soured milk) it is a classic Zulu meal.',
      fr: "La farine de maïs est versée dans l'eau salée bouillante et cuite à l'étouffée sans remuer, puis émiettée à la fourchette. Mélangée à l'amasi froid (lait caillé), c'est un plat zoulou classique." },
    served: { en: 'with amasi, or with a meat or bean stew', fr: "avec de l'amasi, ou avec un ragoût de viande ou de haricots" },
    buy: ['impuphu'],
    steps: [
      fire,
      put('salt', 'Faka usawoti emanzini.', 'Put the salt in the water.', "Mets le sel dans l'eau.", 'water',
        { en: 'Bring a little water to the boil: much less than for soft porridge.', fr: "Porte un peu d'eau à ébullition : bien moins que pour une bouillie molle." }),
      put('impuphu', 'Thela impuphu, ungagovuzi.', 'Pour in the maize meal, do not stir.', 'Verse la farine de maïs, ne remue pas.', 'phuthu',
        { en: 'Pour the meal in a heap in the middle and leave it: the steam cooks it from below.', fr: "Verse la farine en tas au milieu et laisse : la vapeur la cuit par en dessous." }),
      cover({ en: 'Lid on, low fire, about 10 minutes; then break it up with a fork, cover again and steam 20 minutes more.', fr: 'Couvercle, feu doux, environ 10 minutes ; puis émiette à la fourchette, recouvre et laisse 20 minutes de plus.' }),
      wait,
      kee({ en: 'Good uphuthu is dry and crumbly, not sticky.', fr: "Un bon uphuthu est sec et émietté, pas collant." }),
      give,
    ],
    method: [
      { en: 'Boil about 2 cups of water with salt.', fr: "Fais bouillir environ 2 tasses d'eau salée." },
      { en: 'Pour in about 3 cups of maize meal in a heap; do not stir. Cover and cook on low heat for 10 minutes.', fr: 'Verse environ 3 tasses de farine de maïs en tas ; ne remue pas. Couvre et cuis à feu doux 10 minutes.' },
      { en: 'Break it into crumbs with a fork, cover and steam another 20-30 minutes, stirring now and then.', fr: "Émiette à la fourchette, couvre et laisse cuire à la vapeur encore 20-30 minutes en remuant de temps en temps." },
      { en: 'Serve with cold amasi, or with stew.', fr: "Sers avec de l'amasi froid, ou avec un ragoût." },
    ],
    extra: { en: 'The same maize meal with more water and stirring makes soft porridge (iphalishi) or stiff pap (isishwala).', fr: "La même farine avec plus d'eau et en remuant donne une bouillie molle (iphalishi) ou une pâte ferme (isishwala)." },
  },
  {
    id: 'isijingi', ig: 'Isijingi', en: 'Pumpkin and maize porridge', fr: 'Bouillie de courge et maïs', icon: 'dish_isijingi',
    from: { en: 'Family kitchens in KwaZulu-Natal, especially when the pumpkins are ripe', fr: 'Les cuisines familiales du KwaZulu-Natal, surtout quand les courges sont mûres' },
    about: { en: 'Pumpkin is boiled soft, then maize meal is stirred in until it thickens into a sweet, smooth, orange porridge. Children love it; it is eaten as a meal or beside meat.',
      fr: "La courge est bouillie jusqu'à être tendre, puis on y incorpore la farine de maïs jusqu'à obtenir une bouillie orange, douce et lisse. Les enfants l'adorent ; on la mange seule ou avec de la viande." },
    served: { en: 'on its own, or next to meat', fr: 'seule, ou à côté de la viande' },
    buy: ['ithanga', 'impuphu'],
    steps: [
      fire,
      put('ithanga', 'Faka ithanga ebhodweni.', 'Put the pumpkin in the pot.', 'Mets la courge dans la marmite.', 'water',
        { en: 'Peel the pumpkin, cut it in cubes and boil in a little water.', fr: "Épluche la courge, coupe-la en cubes et fais-la bouillir dans un peu d'eau." }),
      cover(), wait,
      put('impuphu', 'Faka impuphu, ugovuze.', 'Add the maize meal and stir.', 'Ajoute la farine de maïs et remue.', 'jingi',
        { en: 'Mash the soft pumpkin first, then add the meal a little at a time, stirring so no lumps form.', fr: "Écrase d'abord la courge tendre, puis ajoute la farine petit à petit en remuant pour éviter les grumeaux." }),
      put('salt', 'Faka usawoti kancane.', 'Put in a little salt.', 'Mets un peu de sel.'),
      kee({ en: 'Let it cook slowly 15 minutes more until thick and smooth.', fr: "Laisse cuire doucement encore 15 minutes jusqu'à ce qu'elle soit épaisse et lisse." }),
      give,
    ],
    method: [
      { en: 'Peel and cube the pumpkin; boil in a little water until soft (about 20 minutes).', fr: "Épluche et coupe la courge en cubes ; fais-la bouillir dans un peu d'eau jusqu'à ce qu'elle soit tendre (environ 20 minutes)." },
      { en: 'Mash it, then stir in maize meal bit by bit until thick.', fr: "Écrase-la, puis incorpore la farine de maïs petit à petit jusqu'à épaississement." },
      { en: 'Add salt (and a little sugar or butter if you like); cook gently 15 minutes, stirring.', fr: "Ajoute le sel (et un peu de sucre ou de beurre si tu veux) ; cuis doucement 15 minutes en remuant." },
    ],
    extra: { en: 'Some cooks use butternut instead of pumpkin; it is also made with sweet potato.', fr: 'Certains utilisent la courge butternut ; on le fait aussi avec de la patate douce.' },
  },
  {
    id: 'umngqusho', ig: 'Umngqusho', en: 'Samp and beans', fr: 'Maïs concassé et haricots', icon: 'dish_umngqusho',
    from: { en: 'Homes across South Africa, Zulu and Xhosa alike: the slow pot for a big family day', fr: "Les foyers de toute l'Afrique du Sud, zoulous comme xhosas : la marmite lente des grands jours de famille" },
    about: { en: 'Samp (dried maize kernels, crushed) and sugar beans are soaked overnight, then cooked together for hours until soft and creamy, with onion and salt. It is eaten with a meat stew.',
      fr: "Le samp (grains de maïs séchés concassés) et les haricots trempent toute la nuit, puis cuisent ensemble pendant des heures jusqu'à être tendres et crémeux, avec oignon et sel. On le mange avec un ragoût de viande." },
    served: { en: 'with a meat stew or chakalaka', fr: 'avec un ragoût de viande ou du chakalaka' },
    buy: ['isitambu', 'ubhontshisi', 'anyanisi'],
    steps: [
      fire,
      put('isitambu', 'Faka isitambu ebhodweni.', 'Put the samp in the pot.', 'Mets le maïs concassé dans la marmite.', 'water',
        { en: 'The samp and beans were soaked in water overnight; cover them with fresh water.', fr: "Le samp et les haricots ont trempé toute la nuit ; couvre-les d'eau fraîche." }),
      put('ubhontshisi', 'Faka ubhontshisi.', 'Put in the beans.', 'Mets les haricots.', 'samp'),
      cover({ en: 'It cooks slowly for 2-3 hours; add water when it gets low.', fr: "Ça cuit doucement 2-3 heures ; ajoute de l'eau quand il en manque." }),
      wait,
      put('anyanisi', 'Faka u-anyanisi.', 'Put in the onion.', "Mets l'oignon."),
      put('salt', 'Faka usawoti.', 'Put in the salt.', 'Mets le sel.'),
      kee({ en: 'Salt at the end: salt at the start keeps the beans hard.', fr: 'Sale à la fin : le sel au début garde les haricots durs.' }),
      give,
    ],
    method: [
      { en: 'Soak samp and sugar beans overnight; rinse.', fr: 'Fais tremper le samp et les haricots la nuit ; rince.' },
      { en: 'Cover with fresh water and simmer 2-3 hours until soft, adding water as needed.', fr: "Couvre d'eau fraîche et laisse mijoter 2-3 heures jusqu'à ce que ce soit tendre, en rajoutant de l'eau." },
      { en: 'Fry an onion in a little oil and stir it in; add salt and simmer until creamy.', fr: "Fais revenir un oignon dans un peu d'huile et incorpore-le ; sale et laisse mijoter jusqu'à ce que ce soit crémeux." },
    ],
    extra: { en: 'Nelson Mandela named umngqusho as his favourite food. Many cooks add potatoes, curry powder or a meat bone to the pot.', fr: "Nelson Mandela disait que l'umngqusho était son plat préféré. Beaucoup ajoutent des pommes de terre, du curry ou un os de viande." },
  },
];
