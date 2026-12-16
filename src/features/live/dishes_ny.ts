// Chichewa dishes cooked with Amayi inside stage 6 lessons (12/15; LiveCook, same engine as Igbo's dishes.ts). Each one in
// its real order, simplified to one pot like the Igbo ones; `tip` = the real cooking tip, `method` = the full recipe.
// Sources: notes/chichewa-dishes.md. Every Chichewa line needs native review. Commands are singular imperatives, like the
// stage 6 kitchen lines (Ika nkhuni pamoto), so they fit anyone.
import type { Dish, DishStep, Ingredient, PotLook } from './dishes';

type T = { en: string; fr: string };
const ny = (id: string, name: string, en: string, fr: string, price = 20, words: string[] = []): Ingredient =>
  ({ id, ig: name, en, fr, stall: 'veg', price, words });

/** Amayi's basket. Salt (mchere), pepper (tsabola) and firewood (nkhuni) are in the kitchen. */
export const NY_INGREDIENTS: Record<string, Ingredient> = {
  ufa: ny('ufa', 'ufa', 'white maize flour', 'farine de maïs blanc'),
  mpiru: ny('mpiru', 'mpiru', 'mustard greens', 'feuilles de moutarde'),
  nsinjiro: ny('nsinjiro', 'nsinjiro', 'groundnut flour', "farine d'arachide"),
  anyezi: ny('anyezi', 'anyezi', 'onion', 'oignon'),
  phwetekere: ny('phwetekere', 'phwetekere', 'tomatoes', 'tomates'),
  mafuta: ny('mafuta', 'mafuta', 'cooking oil', 'huile'),
  chambo: ny('chambo', 'chambo', 'chambo fish', 'poisson chambo'),
  nkhuku: ny('nkhuku', 'nkhuku', 'chicken', 'poulet'),
};

const fire: DishStep = { goal: 'fire:wood', ig: 'Chonde, ika nkhuni pamoto.', en: 'Please put firewood on the fire.', fr: "S'il te plaît, mets du bois dans le feu." };
const put = (ing: string, ig: string, en: string, fr: string, look?: PotLook, tip?: T): DishStep => ({ goal: `pot:${ing}`, ig, en, fr, look, tip });
const cover = (tip?: T): DishStep => ({ goal: 'cover', ig: 'Phimba mphika.', en: 'Cover the pot.', fr: 'Couvre la marmite.', tip });
const wait: DishStep = { goal: 'cooked', ig: 'Dikira! Chakudya chikupsa.', en: 'Wait! The food is cooking.', fr: 'Attends ! Le repas cuit.' };
const kee = (tip?: T): DishStep => ({ goal: 'kee', tip, ig: 'Chakudya chapsa! Tenga mbale, ika chakudya.',
  en: 'The food is ready! Take a plate and dish it up.', fr: "C'est prêt ! Prends une assiette et sers." });
const give: DishStep = { goal: 'give', ig: 'Chonde, ndipatseni chakudya.', en: 'Please give me the food.', fr: "Donne-moi le repas, s'il te plaît." };
const salt = put('salt', "Thira mchere pang'ono.", 'Put in a little salt.', 'Mets un peu de sel.');

export const NY_DISHES: Dish[] = [
  {
    id: 'nsima', ig: 'Nsima', en: 'Maize-flour porridge', fr: 'Nsima (pâte de maïs)', icon: 'dish_nsima',
    from: { en: 'Every home in Malawi, every day: the staple food', fr: 'Tous les foyers du Malawi, chaque jour : le plat de base' },
    about: { en: 'White maize flour (ufa) is stirred into boiling water, first a little for a thin porridge, then more and more with a flat wooden spoon (mthiko) until it is stiff. People say: if you have not eaten nsima today, you have not eaten.',
      fr: "La farine de maïs blanc (ufa) est versée dans l'eau bouillante, d'abord un peu pour une bouillie claire, puis de plus en plus avec une spatule en bois plate (mthiko) jusqu'à ce qu'elle soit ferme. On dit : si tu n'as pas mangé de nsima aujourd'hui, tu n'as pas mangé." },
    served: { en: 'with ndiwo: greens, beans, chambo or chicken', fr: 'avec du ndiwo : légumes verts, haricots, chambo ou poulet' },
    buy: ['ufa'],
    steps: [
      fire,
      put('ufa', 'Thira ufa mu madzi. Takasa!', 'Put the flour in the water. Stir!', "Mets la farine dans l'eau. Remue !", 'nsima',
        { en: 'A little flour first for a thin porridge, then more, a handful at a time, stirring hard with the mthiko.', fr: "Un peu de farine d'abord pour une bouillie claire, puis davantage, poignée par poignée, en remuant fort avec le mthiko." }),
      cover({ en: 'Let it steam on low heat for a few minutes.', fr: 'Laisse cuire à la vapeur à feu doux quelques minutes.' }),
      wait,
      kee({ en: 'Shape it into smooth lumps (ntanda) with a wet wooden spoon.', fr: 'Façonne-la en boules lisses (ntanda) avec une cuillère en bois mouillée.' }),
      give,
    ],
    method: [
      { en: 'Bring water to the boil. Stir in a little flour mixed with cold water: a thin porridge (phala).', fr: "Porte l'eau à ébullition. Incorpore un peu de farine délayée à l'eau froide : une bouillie claire (phala)." },
      { en: 'Let it bubble for about 10 minutes.', fr: 'Laisse bouillonner environ 10 minutes.' },
      { en: 'Add more flour bit by bit, stirring hard, until stiff; steam a few minutes, then shape it into lumps.', fr: "Ajoute la farine petit à petit en remuant fort jusqu'à ce que ce soit ferme ; laisse cuire à la vapeur, puis forme des boules." },
    ],
    extra: { en: 'The same food is called sadza in Zimbabwe and ugali in East Africa. You eat it with your right hand, dipping it in the ndiwo.', fr: "Le même plat s'appelle sadza au Zimbabwe et ugali en Afrique de l'Est. On la mange de la main droite, trempée dans le ndiwo." },
  },
  {
    id: 'mpiru', ig: 'Mpiru wotendera', en: 'Mustard greens in groundnut flour', fr: "Feuilles de moutarde à la farine d'arachide", icon: 'dish_mpiru',
    from: { en: 'Homes all over Malawi: the everyday ndiwo next to nsima', fr: "Les foyers de tout le Malawi : le ndiwo de tous les jours avec la nsima" },
    about: { en: 'Mustard greens (mpiru) are boiled with tomato and onion, then pounded groundnut flour (nsinjiro) is stirred in, making a thick, nutty sauce. "Otendera" means cooked with nsinjiro.',
      fr: "Les feuilles de moutarde (mpiru) sont bouillies avec tomate et oignon, puis on ajoute de la farine d'arachide pilée (nsinjiro) : une sauce épaisse au goût de noisette. « Otendera » veut dire cuit au nsinjiro." },
    served: { en: 'with nsima', fr: 'avec de la nsima' },
    buy: ['mpiru', 'phwetekere', 'anyezi', 'nsinjiro'],
    steps: [
      fire,
      put('mpiru', 'Ika mpiru mu mphika.', 'Put the mustard greens in the pot.', 'Mets les feuilles de moutarde dans la marmite.', 'green',
        { en: 'Wash the leaves and cut them thin; boil them in a little water.', fr: "Lave les feuilles et coupe-les finement ; fais-les bouillir dans un peu d'eau." }),
      put('phwetekere', 'Ika phwetekere.', 'Put the tomatoes in.', 'Mets les tomates.', 'red'),
      put('anyezi', 'Ika anyezi.', 'Put the onion in.', "Mets l'oignon."),
      put('nsinjiro', 'Thira nsinjiro. Takasa!', 'Pour in the groundnut flour. Stir!', "Verse la farine d'arachide. Remue !", 'nsinjiro',
        { en: 'Stir as you pour so it does not form lumps; add a little water if it gets too thick.', fr: "Remue en versant pour éviter les grumeaux ; ajoute un peu d'eau si ça devient trop épais." }),
      salt,
      cover({ en: 'Simmer on low heat for about 5 minutes.', fr: 'Laisse mijoter à feu doux environ 5 minutes.' }),
      kee({ en: 'It is ready when the sauce is thick and smells of roasted groundnuts.', fr: "C'est prêt quand la sauce est épaisse et sent l'arachide grillée." }),
      give,
    ],
    method: [
      { en: 'Wash and cut the mustard greens; boil them in a little salted water.', fr: "Lave et coupe les feuilles de moutarde ; fais-les bouillir dans un peu d'eau salée." },
      { en: 'Add chopped tomatoes and onion and cook until soft.', fr: "Ajoute les tomates et l'oignon hachés et cuis jusqu'à ce qu'ils soient tendres." },
      { en: 'Stir in the nsinjiro, add water if too thick, and simmer about 5 minutes.', fr: "Incorpore le nsinjiro, ajoute de l'eau si c'est trop épais, et laisse mijoter environ 5 minutes." },
    ],
    extra: { en: 'Pumpkin leaves (nkhwani) and bean leaves are cooked the same way.', fr: 'Les feuilles de courge (nkhwani) et de haricot se cuisinent de la même façon.' },
  },
  {
    id: 'chambo', ig: 'Chambo', en: 'Lake Malawi tilapia stew', fr: 'Ragoût de chambo', icon: 'dish_chambo',
    from: { en: 'The lakeshore: chambo is the famous tilapia of Lake Malawi', fr: 'Le bord du lac : le chambo est le célèbre tilapia du lac Malawi' },
    about: { en: 'The cleaned chambo is cooked in a sauce of onion and tomato fried in oil, then simmered until the fish is soft and white inside.',
      fr: "Le chambo nettoyé est cuit dans une sauce d'oignon et de tomate revenus dans l'huile, puis mijoté jusqu'à ce que la chair soit tendre et blanche." },
    served: { en: 'with nsima and boiled pumpkin leaves', fr: 'avec de la nsima et des feuilles de courge bouillies' },
    buy: ['chambo', 'anyezi', 'phwetekere', 'mafuta'],
    steps: [
      fire,
      put('mafuta', 'Thira mafuta mu mphika.', 'Pour the oil into the pot.', "Verse l'huile dans la marmite.", 'oil'),
      put('anyezi', 'Ika anyezi.', 'Put the onion in.', "Mets l'oignon."),
      put('phwetekere', 'Ika phwetekere.', 'Put the tomatoes in.', 'Mets les tomates.', 'red'),
      put('chambo', 'Ika chambo mu mphika.', 'Put the chambo in the pot.', 'Mets le chambo dans la marmite.', 'red',
        { en: 'Scale and wash the fish well first; cut a whole chambo in half so it fits the pot.', fr: "Écaille et lave bien le poisson d'abord ; coupe un chambo entier en deux pour qu'il tienne dans la marmite." }),
      salt,
      cover({ en: 'Simmer for about 10 minutes; do not stir hard or the fish breaks.', fr: "Laisse mijoter environ 10 minutes ; ne remue pas fort sinon le poisson se casse." }),
      wait,
      kee({ en: 'It is ready when the flesh is white and comes off the bone.', fr: "C'est prêt quand la chair est blanche et se détache de l'arête." }),
      give,
    ],
    method: [
      { en: 'Scale, clean and wash the chambo; cut it in half.', fr: 'Écaille, vide et lave le chambo ; coupe-le en deux.' },
      { en: 'Fry onion and tomato in oil until soft.', fr: "Fais revenir l'oignon et la tomate dans l'huile jusqu'à ce qu'ils soient tendres." },
      { en: 'Add the fish and a pinch of salt and simmer about 10 minutes.', fr: 'Ajoute le poisson et une pincée de sel et laisse mijoter environ 10 minutes.' },
    ],
    extra: { en: 'On the lakeshore chambo is also fried whole or grilled. Small usipa fish are dried in the sun on racks.', fr: 'Au bord du lac, le chambo est aussi frit entier ou grillé. Les petits poissons usipa sèchent au soleil sur des claies.' },
  },
  {
    id: 'nkhuku', ig: 'Nkhuku', en: 'Chicken stew', fr: 'Ragoût de poulet', icon: 'dish_nkhuku',
    from: { en: 'Malawi: the dish for guests and Sunday dinner (often a village chicken, nkhuku ya kumudzi)', fr: 'Le Malawi : le plat des invités et du dîner du dimanche (souvent un poulet du village, nkhuku ya kumudzi)' },
    about: { en: 'Chicken pieces are boiled, then simmered with onion and tomato until the meat is tender and the sauce is thick and red.',
      fr: "Les morceaux de poulet sont bouillis, puis mijotés avec oignon et tomate jusqu'à ce que la viande soit tendre et la sauce épaisse et rouge." },
    served: { en: 'with nsima and greens', fr: 'avec de la nsima et des légumes verts' },
    buy: ['nkhuku', 'anyezi', 'phwetekere', 'mafuta'],
    steps: [
      fire,
      put('nkhuku', 'Ika nkhuku mu mphika.', 'Put the chicken in the pot.', 'Mets le poulet dans la marmite.', 'broth',
        { en: 'A village chicken is tougher: boil it longer before the sauce goes in.', fr: 'Un poulet du village est plus ferme : fais-le bouillir plus longtemps avant la sauce.' }),
      put('anyezi', 'Ika anyezi.', 'Put the onion in.', "Mets l'oignon."),
      put('phwetekere', 'Ika phwetekere. Takasa!', 'Put the tomatoes in. Stir!', 'Mets les tomates. Remue !', 'red'),
      salt,
      cover({ en: 'Simmer slowly for 30-45 minutes and stir now and then.', fr: 'Laisse mijoter doucement 30 à 45 minutes et remue de temps en temps.' }),
      wait,
      kee({ en: 'It is ready when the meat comes off the bone and the sauce is thick.', fr: "C'est prêt quand la viande se détache de l'os et que la sauce est épaisse." }),
      give,
    ],
    method: [
      { en: 'Boil the chicken pieces with salt until nearly tender; keep the stock.', fr: "Fais bouillir les morceaux de poulet avec du sel jusqu'à ce qu'ils soient presque tendres ; garde le bouillon." },
      { en: 'Brown them in oil, add onion, then tomatoes and a little stock.', fr: "Fais-les dorer dans l'huile, ajoute l'oignon, puis les tomates et un peu de bouillon." },
      { en: 'Simmer until the sauce is thick; serve with nsima.', fr: "Laisse mijoter jusqu'à ce que la sauce soit épaisse ; sers avec de la nsima." },
    ],
    extra: { en: 'Some families add a spoon of nsinjiro or curry powder to the sauce.', fr: "Certaines familles ajoutent une cuillère de nsinjiro ou du curry à la sauce." },
  },
];
