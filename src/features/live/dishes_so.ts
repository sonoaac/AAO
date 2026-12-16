// Somali dishes cooked with Hooyo inside stage 6 lessons (12/16; LiveCook, same engine as Igbo's dishes.ts). Each one in
// its real order, simplified to one pot like the Igbo ones; `tip` = the real cooking tip, `method` = the full recipe.
// Sources: notes/somali-dishes.md. Every Somali line needs native review. Commands follow the stage 6 kitchen lines
// (Xaabada dabka geli, Cusbada dheriga ku shub, Saliidda i sii); words checked in notes/somali-dishes.md.
import type { Dish, DishStep, Ingredient, PotLook } from './dishes';

type T = { en: string; fr: string };
const so = (id: string, name: string, en: string, fr: string, price = 20, words: string[] = []): Ingredient =>
  ({ id, ig: name, en, fr, stall: 'veg', price, words });

/** Hooyo's basket. Salt (cusbo), hot pepper (basbaas) and firewood (xaabo) are in the kitchen. */
export const SO_INGREDIENTS: Record<string, Ingredient> = {
  bur: so('bur', 'bur', 'flour', 'farine'),
  bariis: so('bariis', 'bariis', 'rice', 'riz'),
  hilib: so('hilib', 'hilib ari', 'goat meat', 'viande de chèvre'),
  basal: so('basal', 'basal', 'onions', 'oignons'),
  yaanyo: so('yaanyo', 'yaanyo', 'tomatoes', 'tomates'),
  saliid: so('saliid', 'saliid', 'cooking oil', 'huile'),
  xawaash: so('xawaash', 'xawaash', 'xawaash spice mix', 'mélange d’épices xawaash'),
  sambuusi: so('sambuusi', 'sambuusi', 'folded sambuusi', 'sambuusi pliés'),
};

const fire: DishStep = { goal: 'fire:wood', ig: 'Xaabada dabka geli.', en: 'Put the firewood in the fire.', fr: 'Mets le bois dans le feu.' };
const put = (ing: string, ig: string, en: string, fr: string, look?: PotLook, tip?: T): DishStep => ({ goal: `pot:${ing}`, ig, en, fr, look, tip });
const cover = (tip?: T): DishStep => ({ goal: 'cover', ig: 'Dheriga dabool.', en: 'Cover the pot.', fr: 'Couvre la marmite.', tip });
const wait: DishStep = { goal: 'cooked', ig: 'Sug!', en: 'Wait!', fr: 'Attends !' };
const kee = (tip?: T): DishStep => ({ goal: 'kee', tip, ig: 'Waa bisil! Saxan qaado.', en: 'It is cooked! Take a plate.', fr: "C'est cuit ! Prends une assiette." });
const give: DishStep = { goal: 'give', ig: 'Fadlan, saxanka i sii.', en: 'Please give me the plate.', fr: "S'il te plaît, donne-moi l'assiette." };
const salt = put('salt', 'Cusbada dheriga ku shub.', 'Put the salt in the pot.', 'Mets le sel dans la marmite.');
const oil = put('saliid', 'Saliidda dheriga ku shub.', 'Pour the oil into the pot.', "Verse l'huile dans la marmite.", 'oil');
const onion = put('basal', 'Basasha dheriga geli.', 'Put the onions in the pot.', 'Mets les oignons dans la marmite.');
const spice = (look: PotLook) => put('xawaash', 'Xawaash ku dar.', 'Add the xawaash.', 'Ajoute le xawaash.', look,
  { en: 'Xawaash is the Somali spice mix; rice dishes are spiced with cumin, cardamom and cloves.', fr: 'Le xawaash est le mélange d’épices somalien ; les plats de riz sont parfumés au cumin, à la cardamome et au clou de girofle.' });

export const SO_DISHES: Dish[] = [
  {
    id: 'canjeero', ig: 'Canjeero', en: 'Sour flatbread', fr: 'Galette aigre (canjeero)', icon: 'dish_canjeero',
    from: { en: 'All of Somalia (also called laxoox): the breakfast (quraac) of almost every home', fr: 'Toute la Somalie (aussi appelé laxoox) : le petit-déjeuner (quraac) de presque chaque foyer' },
    about: { en: 'A batter of sorghum and white maize flour with warm water sits overnight and turns a little sour; it is poured thin on a round hot pan (daawo) and cooks into a soft, spongy pancake full of little holes.',
      fr: "Une pâte de farine de sorgho et de maïs blanc avec de l'eau tiède repose toute la nuit et devient un peu aigre ; on la verse en couche fine sur une plaque ronde (daawo) et elle cuit en une crêpe souple pleine de petits trous." },
    served: { en: 'for breakfast with shaah (tea), with honey, ghee, or sesame or olive oil', fr: 'au petit-déjeuner avec du shaah (thé), avec du miel, du beurre clarifié, ou de l’huile de sésame ou d’olive' },
    buy: ['bur'],
    steps: [
      fire,
      put('bur', 'Burka dheriga geli.', 'Put the flour in the pot.', 'Mets la farine dans la marmite.', 'batter',
        { en: 'The flour was mixed with warm water last night (some cooks add a little old batter) and left to turn sour.', fr: "La farine a été mélangée à l'eau tiède hier soir (certaines cuisinières ajoutent un peu de vieille pâte) et laissée aigrir." }),
      cover({ en: 'In a real kitchen the batter goes on the flat daawo pan, one canjeero at a time, spread thin in a circle.', fr: 'Dans une vraie cuisine, la pâte va sur la plaque daawo, un canjeero à la fois, étalée finement en cercle.' }),
      wait,
      kee({ en: 'It cooks on one side only, until the top is dry and full of holes. Stack them on the plate.', fr: "Il cuit d'un seul côté, jusqu'à ce que le dessus soit sec et plein de trous. Empile-les dans l'assiette." }),
      give,
    ],
    method: [
      { en: 'Mix sorghum flour, white maize flour, warm water, yeast and salt into a thin batter.', fr: "Mélange farine de sorgho, farine de maïs blanc, eau tiède, levure et sel en une pâte fluide." },
      { en: 'Leave it overnight to ferment and turn a little sour.', fr: "Laisse-la fermenter toute la nuit pour qu'elle devienne un peu aigre." },
      { en: 'Pour a ladle on a hot round pan, spread it in a spiral, and cook on one side until full of holes.', fr: "Verse une louche sur une plaque ronde chaude, étale en spirale et cuis d'un côté jusqu'à ce qu'elle soit pleine de trous." },
    ],
    extra: { en: 'Canjeero is smaller, thinner and sweeter than the Ethiopian injera.', fr: "Le canjeero est plus petit, plus fin et plus doux que l'injera éthiopienne." },
  },
  {
    id: 'iskukaris', ig: 'Bariis iskukaris', en: 'Spiced rice with meat', fr: 'Riz épicé à la viande', icon: 'dish_iskukaris',
    from: { en: 'All of Somalia: the big lunch (qado) dish, a national staple', fr: 'Toute la Somalie : le grand plat du déjeuner (qado), un plat national' },
    about: { en: 'Rice is cooked in one pot with meat, onion, tomato and spices (cumin, cardamom, cloves) until it has drunk all the broth and is golden-brown.',
      fr: "Le riz cuit dans une seule marmite avec la viande, l'oignon, la tomate et les épices (cumin, cardamome, clou de girofle) jusqu'à boire tout le bouillon et devenir doré." },
    served: { en: 'on a big plate with a banana (moos) on the side', fr: 'dans un grand plat avec une banane (moos) à côté' },
    buy: ['saliid', 'basal', 'hilib', 'yaanyo', 'xawaash', 'bariis'],
    steps: [
      fire,
      oil,
      onion,
      put('hilib', 'Hilibka dheriga geli.', 'Put the meat in the pot.', 'Mets la viande dans la marmite.', 'broth',
        { en: 'Brown the meat with the onion, then add water and let it cook until soft.', fr: "Fais dorer la viande avec l'oignon, puis ajoute de l'eau et laisse-la cuire jusqu'à ce qu'elle soit tendre." }),
      put('yaanyo', 'Yaanyo dheriga geli.', 'Put the tomatoes in the pot.', 'Mets les tomates dans la marmite.', 'red'),
      spice('red'),
      put('bariis', 'Bariiska dheriga geli.', 'Put the rice in the pot.', 'Mets le riz dans la marmite.', 'iskukaris',
        { en: 'Wash the rice first; it cooks in the meat broth with the spices.', fr: "Lave d'abord le riz ; il cuit dans le bouillon de viande avec les épices." }),
      salt,
      cover({ en: 'Cook on a low fire until the rice has drunk all the broth.', fr: "Cuis à feu doux jusqu'à ce que le riz ait bu tout le bouillon." }),
      wait,
      kee({ en: 'Rice on the plate, the meat on top, and a banana beside it.', fr: 'Le riz dans le plat, la viande dessus, et une banane à côté.' }),
      give,
    ],
    method: [
      { en: 'Fry onion in oil, brown the meat, add tomato and water and cook until the meat is soft.', fr: "Fais revenir l'oignon dans l'huile, dore la viande, ajoute la tomate et l'eau et cuis jusqu'à ce qu'elle soit tendre." },
      { en: 'Stir in the spices (cumin, cardamom, cloves), then the washed rice.', fr: 'Ajoute les épices (cumin, cardamome, clou de girofle), puis le riz lavé.' },
      { en: 'Cover and cook on a low fire until the rice is soft and dry; serve with a banana.', fr: 'Couvre et cuis à feu doux jusqu’à ce que le riz soit tendre et sec ; sers avec une banane.' },
    ],
    extra: { en: 'Iskukaris is a hot pot of rice, vegetables and meat: everything cooks in one pot.', fr: "L'iskukaris est une marmite de riz, de légumes et de viande : tout cuit dans une seule marmite." },
  },
  {
    id: 'sambuusi', ig: 'Sambuusi', en: 'Fried meat pastries', fr: 'Chaussons frits à la viande', icon: 'dish_sambuusi',
    from: { en: 'All of Somalia, above all at afur (breaking the fast) in Ramadan', fr: 'Toute la Somalie, surtout à l’afur (la rupture du jeûne) pendant le Ramadan' },
    about: { en: 'Thin dough is folded into triangles around a filling of minced meat, onion, green pepper and xawaash, then fried in hot oil until golden and crisp.',
      fr: "Une pâte fine est pliée en triangles autour d'une farce de viande hachée, d'oignon, de piment vert et de xawaash, puis frite dans l'huile chaude jusqu'à être dorée et croustillante." },
    served: { en: 'hot, with shaah, at afur and for guests', fr: 'chauds, avec du shaah, à l’afur et pour les invités' },
    buy: ['saliid', 'sambuusi'],
    steps: [
      fire,
      put('saliid', 'Saliidda dheriga ku shub.', 'Pour the oil into the pot.', "Verse l'huile dans la marmite.", 'fryoil',
        { en: 'Lots of oil: the sambuusi must swim in it.', fr: "Beaucoup d'huile : les sambuusi doivent y nager." }),
      put('sambuusi', 'Sambuusi dheriga geli.', 'Put the sambuusi in the pot.', 'Mets les sambuusi dans la marmite.', 'sambuusi',
        { en: 'They were folded this morning around minced meat, onion and xawaash; close the edges well so no oil gets in.', fr: "Ils ont été pliés ce matin autour de viande hachée, d'oignon et de xawaash ; ferme bien les bords pour que l'huile n'entre pas." }),
      wait,
      kee({ en: 'Lift them out when golden and let the oil drip off.', fr: "Sors-les quand ils sont dorés et laisse l'huile s'égoutter." }),
      give,
    ],
    method: [
      { en: 'Cook minced meat with onion, green pepper, garlic and xawaash; let it cool.', fr: "Cuis la viande hachée avec l'oignon, le piment vert, l'ail et le xawaash ; laisse refroidir." },
      { en: 'Fold thin dough strips into cones, fill them, and close them into triangles with a flour paste.', fr: 'Plie des bandes de pâte fine en cornets, remplis-les et ferme-les en triangles avec une colle de farine.' },
      { en: 'Fry in hot oil until golden.', fr: "Fais frire dans l'huile chaude jusqu'à ce qu'ils soient dorés." },
    ],
    extra: { en: 'Sambuusi is the Somali cousin of the samosa.', fr: 'Le sambuusi est le cousin somalien du samosa.' },
  },
  {
    id: 'hilibari', ig: 'Hilib ari', en: 'Goat meat', fr: 'Viande de chèvre', icon: 'dish_hilibari',
    from: { en: 'All of Somalia: goats (ari) are kept by herding families everywhere', fr: 'Toute la Somalie : les familles d’éleveurs gardent des chèvres (ari) partout' },
    about: { en: 'Pieces of goat meat are browned in oil with onion and xawaash, then cooked slowly with a little water until soft.',
      fr: "Des morceaux de viande de chèvre sont dorés dans l'huile avec l'oignon et le xawaash, puis cuits doucement avec un peu d'eau jusqu'à être tendres." },
    served: { en: 'with rice or canjeero, often for guests and feast days', fr: 'avec du riz ou du canjeero, souvent pour les invités et les jours de fête' },
    buy: ['saliid', 'hilib', 'basal', 'xawaash'],
    steps: [
      fire,
      oil,
      put('hilib', 'Hilibka dheriga geli.', 'Put the meat in the pot.', 'Mets la viande dans la marmite.', 'hilib',
        { en: 'Brown the meat on every side first.', fr: "Fais d'abord dorer la viande de tous les côtés." }),
      onion,
      spice('hilib'),
      salt,
      cover({ en: 'Add a little water and let it cook slowly until the meat is soft.', fr: "Ajoute un peu d'eau et laisse cuire doucement jusqu'à ce que la viande soit tendre." }),
      wait,
      kee({ en: 'Serve the meat on rice or beside canjeero.', fr: 'Sers la viande sur du riz ou à côté du canjeero.' }),
      give,
    ],
    method: [
      { en: 'Cut the goat meat into pieces; brown them in oil.', fr: "Coupe la viande de chèvre en morceaux ; dore-les dans l'huile." },
      { en: 'Add onion, garlic, xawaash and salt; stir.', fr: "Ajoute l'oignon, l'ail, le xawaash et le sel ; remue." },
      { en: 'Add a little water, cover and cook slowly until soft.', fr: "Ajoute un peu d'eau, couvre et cuis doucement jusqu'à ce que ce soit tendre." },
    ],
    extra: { en: 'Goat meat and liver are also eaten at breakfast, beside canjeero.', fr: 'La viande et le foie de chèvre se mangent aussi au petit-déjeuner, avec le canjeero.' },
  },
];
