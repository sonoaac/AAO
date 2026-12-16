// Every piece of the character kit (art: art/blender/avatar_kit.py -> art/avatar_hd.py -> public/world/avatar).
// Rule (notes/avatar-creator.md): identity is free, flair is earned. Every skin tone, both builds, every hair
// texture in black / brown and the basic clothes are free; the rest costs ego or comes from titles and friends.
// Igbo names only where we are sure; the item list still needs a native speaker's review.
import { loadGame } from '../game/gameState';
import type { AvatarState, Build, Look, Slot } from './avatarState';

export type Unlock =
  | { kind: 'free' }
  | { kind: 'ego'; price: number }
  | { kind: 'title'; title: string }            // gameState TITLES id
  | { kind: 'friend'; friend: string; name: string };  // 3 hearts with this villager

export interface Item {
  id: string;
  slot: Slot;
  name: [string, string];                       // EN, FR
  ig?: string;                                  // Igbo / Nigerian name when there is one
  unlock: Unlock;
  perBuild?: boolean;                           // a sprite for each build
  hidesHair?: boolean;
}

const free: Unlock = { kind: 'free' };
const ego = (price: number): Unlock => ({ kind: 'ego', price });

// skin: deep end first, t1 blue-black .. t12 fair (art/blender/avatar_kit.py TONES)
export const TONES = ['#2a1d18', '#33221a', '#3e2a1f', '#4a3021', '#5a3524', '#6b4329',
  '#7d4f31', '#95633d', '#a97a4c', '#b9895a', '#c99f74', '#dbb48c'];
export const TONE_NAMES: [string, string][] = [
  ['Blue-black', 'Noir bleuté'], ['Ebony', 'Ébène'], ['Deep cocoa', 'Cacao profond'], ['Dark chocolate', 'Chocolat noir'],
  ['Mahogany', 'Acajou'], ['Cocoa', 'Cacao'], ['Chestnut', 'Châtaigne'], ['Caramel', 'Caramel'],
  ['Honey', 'Miel'], ['Sand', 'Sable'], ['Light', 'Clair'], ['Fair', 'Très clair']];

export const HAIR_COLS: Record<string, { hex: string; name: [string, string]; unlock: Unlock }> = {
  black: { hex: '#120a06', name: ['Black', 'Noir'], unlock: free },
  brown: { hex: '#3a2214', name: ['Dark brown', 'Brun foncé'], unlock: free },
  burgundy: { hex: '#5c1a26', name: ['Burgundy', 'Bordeaux'], unlock: ego(40) },
  honey: { hex: '#a36a33', name: ['Honey blonde', 'Blond miel'], unlock: ego(40) },
  grey: { hex: '#bdb6ab', name: ['Silver grey', 'Gris argent'], unlock: ego(30) },
};

const H = (id: string, en: string, fr: string, ig?: string): Item => ({ id, slot: 'hair', name: [en, fr], ig, unlock: free });

export const ITEMS: Item[] = [
  // hair: every texture free
  H('shaved', 'Shaved', 'Rasé'), H('waves', 'Low cut + waves', 'Coupe courte ondulée'), H('hightop', 'High-top fade', 'High-top'),
  H('twa', 'Short coils', 'Boucles courtes'), H('afro_m', 'Afro', 'Afro'), H('afro_l', 'Big afro', 'Grand afro'),
  H('puffs', 'Puffs', 'Puffs'), H('bantu', 'Bantu knots', 'Nœuds bantous'), H('cornrows', 'Cornrows', 'Tresses collées'),
  H('braids', 'Box braids', 'Box braids'), H('fulani', 'Fulani braids', 'Tresses peules'),
  H('locs_s', 'Short locs', 'Locks courtes'), H('locs_l', 'Long locs', 'Locks longues'),
  H('isiowu', 'Threaded hair', 'Cheveux filés', 'Isi owu'), H('bun', 'Bun', 'Chignon'),
  H('bob', 'Bob', 'Carré'), H('press', 'Silk press', 'Lissage'),

  // head
  { id: 'fila', slot: 'head', name: ['Soft cap', 'Bonnet souple'], ig: 'Fila', unlock: ego(50) },
  { id: 'okpu_agu', slot: 'head', name: ['Striped leopard cap', 'Bonnet rayé du léopard'], ig: 'Okpu agu', unlock: ego(180) },
  { id: 'sapone', slot: 'head', name: ['Saponé hat (Burkina Faso)', 'Chapeau de Saponé'], unlock: ego(120) },
  { id: 'straw', slot: 'head', name: ['Farm hat', 'Chapeau de paille'], unlock: ego(60) },
  { id: 'okpu', slot: 'head', name: ['Red cap', 'Bonnet rouge'], ig: 'Okpu mme', unlock: { kind: 'title', title: 'nwaobodo' } },
  { id: 'ichafu', slot: 'head', name: ['Head scarf', 'Foulard'], ig: 'Ichafu', unlock: { kind: 'friend', friend: 'ada', name: 'Adaeze' }, hidesHair: true },
  { id: 'feather', slot: 'head', name: ['Dancer feathers', 'Plumes de danseur'], unlock: { kind: 'friend', friend: 'obinna', name: 'Obinna' } },
  { id: 'gele_gold', slot: 'head', name: ['Gold head-tie', 'Foulard doré'], ig: 'Gele', unlock: ego(200), hidesHair: true },
  { id: 'gele_purple', slot: 'head', name: ['Purple head-tie', 'Foulard violet'], ig: 'Gele', unlock: ego(200), hidesHair: true },

  // tops
  { id: 'tee_green', slot: 'top', name: ['Green T-shirt', 'T-shirt vert'], unlock: free, perBuild: true },
  { id: 'tee_white', slot: 'top', name: ['White T-shirt', 'T-shirt blanc'], unlock: free, perBuild: true },
  { id: 'tee_red', slot: 'top', name: ['Red T-shirt', 'T-shirt rouge'], unlock: free, perBuild: true },
  { id: 'polo', slot: 'top', name: ['Polo shirt', 'Polo'], unlock: free, perBuild: true },
  { id: 'ankara_green', slot: 'top', name: ['Green print shirt', 'Chemise wax verte'], ig: 'Ankara', unlock: ego(60), perBuild: true },
  { id: 'ankara_blue', slot: 'top', name: ['Blue print shirt', 'Chemise wax bleue'], ig: 'Ankara', unlock: ego(60), perBuild: true },
  { id: 'koko', slot: 'top', name: ['Kôkô Dunda tie-dye shirt', 'Chemise kôkô dunda'], unlock: ego(100), perBuild: true },
  { id: 'fdf_smock', slot: 'top', name: ['Faso Dan Fani smock', 'Tunique Faso Dan Fani'], unlock: ego(150), perBuild: true },
  { id: 'jersey_bf', slot: 'top', name: ['Burkina colours jersey', 'Maillot couleurs du Burkina'], unlock: ego(80), perBuild: true },
  { id: 'jersey', slot: 'top', name: ['Nigeria colours jersey', 'Maillot couleurs du Nigeria'], unlock: ego(80), perBuild: true },
  { id: 'hoodie', slot: 'top', name: ['Hoodie', 'Sweat à capuche'], unlock: ego(90), perBuild: true },
  { id: 'dashiki', slot: 'top', name: ['Dashiki', 'Dashiki'], unlock: ego(120), perBuild: true },
  { id: 'puff', slot: 'top', name: ['Puff-sleeve blouse', 'Blouse manches bouffantes'], ig: 'Ankara', unlock: ego(120), perBuild: true },
  { id: 'buba', slot: 'top', name: ['Lace blouse', 'Blouse en dentelle'], ig: 'Buba', unlock: ego(150), perBuild: true },
  { id: 'kaftan', slot: 'top', name: ['Kaftan', 'Caftan'], unlock: ego(200), perBuild: true },
  { id: 'isiagu', slot: 'top', name: ['Lion-head top', 'Haut tête de lion'], ig: 'Isiagu', unlock: ego(250), perBuild: true },
  { id: 'agbada', slot: 'top', name: ['Grand robe', 'Grand boubou'], ig: 'Agbada', unlock: ego(400), perBuild: true },

  // bottoms
  { id: 'trousers', slot: 'bottom', name: ['Trousers', 'Pantalon'], unlock: free, perBuild: true },
  { id: 'jeans', slot: 'bottom', name: ['Jeans', 'Jean'], unlock: free, perBuild: true },
  { id: 'shorts', slot: 'bottom', name: ['Shorts', 'Short'], unlock: free, perBuild: true },
  { id: 'skirt_ankara', slot: 'bottom', name: ['Print skirt', 'Jupe wax'], unlock: free, perBuild: true },
  { id: 'sokoto', slot: 'bottom', name: ['Loose trousers', 'Pantalon ample'], ig: 'Sokoto', unlock: ego(80), perBuild: true },
  { id: 'adire', slot: 'bottom', name: ['Indigo skirt', 'Jupe indigo'], ig: 'Adire', unlock: ego(120), perBuild: true },
  { id: 'fdf_wrapper', slot: 'bottom', name: ['Faso Dan Fani wrapper', 'Pagne Faso Dan Fani'], unlock: ego(120), perBuild: true },
  { id: 'george', slot: 'bottom', name: ['George wrapper', 'Pagne george'], unlock: ego(150), perBuild: true },
  { id: 'akwete', slot: 'bottom', name: ['Akwete wrapper', 'Pagne akwete'], ig: 'Akwete', unlock: ego(180), perBuild: true },

  // feet
  { id: 'sandals', slot: 'feet', name: ['Sandals', 'Sandales'], unlock: free },
  { id: 'sneakers', slot: 'feet', name: ['Sneakers', 'Baskets'], unlock: free },
  { id: 'canvas', slot: 'feet', name: ['Black canvas shoes', 'Toiles noires'], unlock: ego(40) },
  { id: 'beaded', slot: 'feet', name: ['Beaded slippers', 'Mules perlées'], unlock: ego(90) },

  // neck
  { id: 'beads_ng', slot: 'neck', name: ['Nigeria colour beads', 'Perles aux couleurs du Nigeria'], unlock: ego(40) },
  { id: 'beads_bf', slot: 'neck', name: ['Burkina colour beads', 'Perles aux couleurs du Burkina'], unlock: ego(40) },
  { id: 'choker', slot: 'neck', name: ['Bead choker', 'Collier ras du cou'], unlock: ego(50) },
  { id: 'cowrie', slot: 'neck', name: ['Cowrie necklace', 'Collier de cauris'], unlock: ego(60) },
  { id: 'coral', slot: 'neck', name: ['Coral beads', 'Perles de corail'], unlock: ego(120) },
  { id: 'oku', slot: 'neck', name: ["Elder's coral strands", "Rangs de corail de l'ancien"], unlock: { kind: 'title', title: 'ezigbonwa' } },

  // face
  { id: 'glasses', slot: 'face', name: ['Glasses', 'Lunettes'], unlock: ego(40) },
  { id: 'shades', slot: 'face', name: ['Sunglasses', 'Lunettes de soleil'], unlock: ego(60) },
  { id: 'uli', slot: 'face', name: ['Uli body art', 'Art corporel uli'], ig: 'Uli', unlock: ego(80) },

  // held
  { id: 'book', slot: 'held', name: ['Book', 'Livre'], unlock: ego(30), perBuild: true },
  { id: 'fan', slot: 'held', name: ['Hand fan', 'Éventail'], unlock: ego(70), perBuild: true },
  { id: 'football', slot: 'held', name: ['Football', 'Ballon'], unlock: { kind: 'friend', friend: 'ugo', name: 'Ugo' }, perBuild: true },
  { id: 'stick', slot: 'held', name: ["Elder's walking stick", "Canne de l'ancien"], unlock: { kind: 'friend', friend: 'ichie', name: 'Ichie Nnamdi' }, perBuild: true },
];

export const ITEM = Object.fromEntries(ITEMS.map(i => [i.id, i])) as Record<string, Item>;
// where to crop the try-on picture for each tab (top and height, as a share of the sprite)
export const CROP: Record<Slot, [number, number]> = {
  hair: [0.02, 0.38], head: [0.0, 0.38], face: [0.1, 0.25], neck: [0.2, 0.32], top: [0.2, 0.55],
  bottom: [0.4, 0.6], feet: [0.78, 0.22], held: [0.3, 0.6],
};

export const OPTIONAL: Slot[] = ['head', 'neck', 'face', 'held'];

/** Where each layer's sprite lives (public/world/avatar). */
export function layerSrc(slot: Slot | 'body', id: string, look: Look): string | null {
  if (slot === 'body') return `/world/avatar/body/${look.build}_t${look.tone}.webp`;
  if (slot === 'hair') return id === 'shaved' ? null : `/world/avatar/hair/${id}_${look.hairCol}.webp`;
  const it = ITEM[id];
  if (!it) return null;
  return `/world/avatar/${slot}/${id}${it.perBuild ? '_' + look.build : ''}.webp`;
}

/** Bottom to top. */
export function layers(look: Look): string[] {
  const hide = look.head && ITEM[look.head]?.hidesHair;
  const order: [Slot | 'body', string | undefined][] = [
    ['body', 'body'], ['feet', look.feet], ['bottom', look.bottom], ['top', look.top], ['neck', look.neck],
    ['face', look.face], ['hair', hide ? undefined : look.hair], ['head', look.head], ['held', look.held],
  ];
  return order.flatMap(([slot, id]) => (id ? [layerSrc(slot, id, look)] : [])).filter((s): s is string => !!s);
}

/** Igbo game progress is what unlocks title / friend items (the village is Igbo for now). */
export function isUnlocked(u: Unlock, owned: boolean): boolean {
  if (u.kind === 'free' || owned) return true;
  if (u.kind === 'ego') return false;
  const g = loadGame('igbo');
  if (u.kind === 'title') return g.titles.includes(u.title);
  return (g.friends[u.friend] ?? 0) >= 3;
}

export function owns(s: AvatarState, item: Item): boolean {
  return isUnlocked(item.unlock, s.owned.includes(item.id));
}

export function ownsHairCol(s: AvatarState, col: string): boolean {
  const c = HAIR_COLS[col];
  return !!c && isUnlocked(c.unlock, s.owned.includes('dye_' + col));
}

/** Is every piece of this look owned (so it can be saved)? */
export function lookOwned(s: AvatarState, look: Look): boolean {
  const ids = [look.hair, look.top, look.bottom, look.feet, look.head, look.neck, look.face, look.held].filter(Boolean) as string[];
  return ids.every(id => ITEM[id] && owns(s, ITEM[id])) && ownsHairCol(s, look.hairCol);
}

/** Starting looks (Create-a-Sim style): pick one, then change anything. Deep and varied skin. */
export const PRESETS: Look[] = [
  { build: 'a', tone: 4, hair: 'twa', hairCol: 'black', top: 'tee_green', bottom: 'trousers', feet: 'sandals' },
  { build: 'b', tone: 2, hair: 'puffs', hairCol: 'black', top: 'tee_white', bottom: 'skirt_ankara', feet: 'sandals' },
  { build: 'a', tone: 6, hair: 'hightop', hairCol: 'black', top: 'polo', bottom: 'jeans', feet: 'sneakers' },
  { build: 'b', tone: 5, hair: 'braids', hairCol: 'black', top: 'tee_red', bottom: 'jeans', feet: 'sneakers' },
  { build: 'a', tone: 1, hair: 'waves', hairCol: 'black', top: 'tee_white', bottom: 'shorts', feet: 'sneakers' },
  { build: 'b', tone: 3, hair: 'afro_m', hairCol: 'brown', top: 'tee_green', bottom: 'skirt_ankara', feet: 'sandals' },
  { build: 'a', tone: 8, hair: 'locs_s', hairCol: 'black', top: 'polo', bottom: 'trousers', feet: 'sandals' },
  { build: 'b', tone: 10, hair: 'bantu', hairCol: 'black', top: 'tee_red', bottom: 'shorts', feet: 'sneakers' },
];

/** A random look from what the player owns. */
export function randomLook(s: AvatarState): Look {
  const pick = <T,>(a: T[]) => a[Math.floor(Math.random() * a.length)];
  const mine = (slot: Slot) => ITEMS.filter(i => i.slot === slot && owns(s, i)).map(i => i.id);
  const maybe = (slot: Slot) => (Math.random() < 0.35 ? pick(mine(slot)) : undefined);
  return {
    build: pick<Build>(['a', 'b']), tone: 1 + Math.floor(Math.random() * 12), hair: pick(mine('hair')),
    hairCol: pick(Object.keys(HAIR_COLS).filter(c => ownsHairCol(s, c))),
    top: pick(mine('top')), bottom: pick(mine('bottom')), feet: pick(mine('feet')),
    head: maybe('head'), neck: maybe('neck'), face: maybe('face'), held: maybe('held'),
  };
}
