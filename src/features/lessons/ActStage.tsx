// Act scenes, general engine (user 12/08: "ok now start the stage 2 act scenes"). Like the classroom (ActScene.tsx),
// the PLAYER'S OWN CHARACTER does what the host says when the learner taps the right thing, but every action here is
// DATA: a tap spot + a list of steps (rise, walk, sit, pick up, give, dance). A new scene = a Blender script that
// renders the layers + JSON, and a SceneDef below. Wrong taps still play, then the host says "Mba!" and the goal glows.
//
// Scenes: 'obi' = the yard in front of the elder's Obi (art/blender/igbo_obi.py): Stage 2 (welcome, please / thank
// you, sorry, Obinna's dance, the kola nut).
//
// PUTTING AWAY (12/09, the shop): `act.put` = tap a thing to pick it up, then tap where it goes (on the shelf / in
// the basket / under the bench; 'shelf' is the low table). The answer is the put action's label ("Put the soap on the shelf").
// COUNTING (12/09, numbers lesson): `act.count = <prop>` turns a step into "give me N": every tap on that prop hands
// one more copy to the host (the counter says the number in Igbo), then "Give" answers with the count ("3").
import { fingerBoxes, grow, useClearBubble } from './tapBoxes';
import { useEffect, useMemo, useRef, useState } from 'react';
import type { Exercise } from '../../types';
import { useLangPack, igboNumber, type LangPack, type SceneKey } from '../langpack/langPack';
import { layers } from '../avatar/avatarCatalog';
import { useAvatar } from '../avatar/avatarState';
import { BodyScene } from './BodyScene';
import './ActScene.css';
import { gz } from '@/components/ui/Geez';

type Foot = { x: number; y: number; h: number };
type Box = { x0: number; y0: number; x1: number; y1: number };
type Step =
  | { t: 'rise' } | { t: 'sit' } | { t: 'walk'; to: string } | { t: 'pick'; prop: string } | { t: 'give'; prop: string }
  | { t: 'dance'; ms: number } | { t: 'put'; prop: string; at: string };
interface Action { label: [string, string]; spot: string; steps: Step[]; when?: [string, 'home' | 'held'] }   // when: only while that prop is at home / in the host's hands
interface SceneJson {
  w: number; h: number; npc: Foot; stand: Record<string, Foot>; spots: Record<string, Box>; props: Record<string, Box>;
  depth: Record<string, number>; seatDrop: number;
  places?: Record<string, { x: number; y: number; depth: number }>;   // where put-away things land (bottom centre)
}
interface SceneDef {
  json: SceneJson; base: string; file: string; alt: [string, string];
  props: string[];                 // movable prop layers (file_<prop>.webp)
  front: string;                   // the layer drawn in front of you (your table / the stall table) (file_<front>.webp)
  onFront?: boolean | string[];    // props at home sit ON that layer (food on the stall table): drawn above it (all, or these)
  seat?: string;                   // the stand where you sit (if the scene has one)
  start: string;                   // where you stand when the step begins
  arrows: string[];                // ground spots shown as ⬅ / ➡ chips (only when they are among the answers)
  actions: Record<string, Action>;
}

export { igboNumber };

const go = (to: string): Step => ({ t: 'walk', to });
const RISE: Step = { t: 'rise' };

/** The Obi yard. Keys are what the lesson generator writes (art/lessons/igbo_stage2.py ACT_OBI). */
export const OBI_ACTIONS: Record<string, Action> = {
  sit: { label: ['Sit down', 'Assieds-toi'], spot: 'stool', steps: [go('seat'), { t: 'sit' }] },
  stand: { label: ['Stand up', 'Lève-toi'], spot: 'me', steps: [RISE] },
  come: { label: ['Come here', 'Viens ici'], spot: 'npc', steps: [RISE, go('host')] },
  water: { label: ['Bring water', "Apporte de l'eau"], spot: 'pot', steps: [RISE, go('pot'), { t: 'pick', prop: 'cup' }, go('host'), { t: 'give', prop: 'cup' }] },
  kola: { label: ['Bring the kola', 'Apporte la kola'], spot: 'kola', steps: [RISE, go('kola'), { t: 'pick', prop: 'kola' }, go('host'), { t: 'give', prop: 'kola' }] },
  yam: { label: ['Take the yam', "Prends l'igname"], spot: 'yam', when: ['yam', 'held'], steps: [RISE, go('host'), { t: 'pick', prop: 'yam' }] },
  giveyam: { label: ['Bring the yam', "Apporte l'igname"], spot: 'yam', when: ['yam', 'home'], steps: [RISE, go('yam'), { t: 'pick', prop: 'yam' }, go('host'), { t: 'give', prop: 'yam' }] },
  basket: { label: ['Pick up the basket', 'Ramasse le panier'], spot: 'basket', steps: [RISE, go('basket'), { t: 'pick', prop: 'basket' }, go('host'), { t: 'give', prop: 'basket' }] },
  dance: { label: ['Dance', 'Danse'], spot: 'mat', steps: [RISE, go('mat'), { t: 'dance', ms: 1700 }] },
  left: { label: ['Go left', 'Va à gauche'], spot: 'left', steps: [RISE, go('left')] },
  right: { label: ['Go right', 'Va à droite'], spot: 'right', steps: [RISE, go('right')] },
};

const give = (prop: string, en: string, fr: string): Action =>
  ({ label: [en, fr], spot: prop, when: [prop, 'home'], steps: [go(prop), { t: 'pick', prop }, go('host'), { t: 'give', prop }] });

/** The food stall (art/blender/igbo_foodstall.py): you help at the stall; the customer asks, you hand it over. */
export const FOOD_ACTIONS: Record<string, Action> = {
  corn: give('corn', 'Give the corn', 'Donne le maïs'),
  pepper: give('pepper', 'Give the pepper', 'Donne le piment'),
  plantain: give('plantain', 'Give the plantain', 'Donne la banane plantain'),
  pear: give('pear', 'Give the ube', "Donne l'ube"),
  yam: give('yam', 'Give the yam', "Donne l'igname"),
  money: { label: ['Take the money', "Prends l'argent"], spot: 'money', when: ['money', 'held'], steps: [go('host'), { t: 'pick', prop: 'money' }] },
};

/** Nne's kitchen (art/blender/igbo_kitchen.py): you help the cook; bring things to her, take the food and sit to eat. */
export const KITCHEN_ACTIONS: Record<string, Action> = {
  wood: give('wood', 'Bring the firewood', 'Apporte le bois'),
  salt: give('salt', 'Bring the salt', 'Apporte le sel'),
  pepper: give('pepper', 'Bring the pepper', 'Apporte le piment'),
  water: { label: ['Bring water', "Apporte de l'eau"], spot: 'cup', when: ['cup', 'home'], steps: [go('cup'), { t: 'pick', prop: 'cup' }, go('host'), { t: 'give', prop: 'cup' }] },
  plate: give('plate', 'Bring the plates', 'Apporte les assiettes'),
  food: give('food', 'Bring the food', 'Apporte la nourriture'),
  eat: { label: ['Take the food and sit', 'Prends la nourriture et assieds-toi'], spot: 'food', when: ['food', 'held'],
    steps: [go('host'), { t: 'pick', prop: 'food' }, go('seat'), { t: 'sit' }] },
  sit: { label: ['Sit down', 'Assieds-toi'], spot: 'stool', steps: [go('seat'), { t: 'sit' }] },
  stand: { label: ['Stand up', 'Lève-toi'], spot: 'me', steps: [RISE] },
};

/** Emeka's corner shop (art/blender/igbo_shop.py): you mind the counter. Give things, the coloured cups, put things
 * away (PUT_*), pay with ₦10 notes (a counting step with unit 10). */
const SHOP_ITEMS: Record<string, [string, string]> = {
  soap: ['the soap', 'le savon'], bread: ['the bread', 'le pain'], eggs: ['the eggs', 'les œufs'], oil: ['the oil', "l'huile"],
  rice: ['the rice', 'le riz'], sugar: ['the sugar', 'le sucre'],
};
const SHOP_CUPS: Record<string, [string, string]> = {
  cup_red: ['the red cup', 'la tasse rouge'], cup_white: ['the white cup', 'la tasse blanche'],
  cup_black: ['the black cup', 'la tasse noire'], cup_yellow: ['the yellow cup', 'la tasse jaune'],
};
export const SHOP_PLACES: Record<string, [string, string]> = {
  shelf: ['on the table', 'sur la table'], basket: ['in the basket', 'dans le panier'], bench: ['under the bench', 'sous le banc'],
};
const cap = (t: string) => t[0].toUpperCase() + t.slice(1);
export const SHOP_ACTIONS: Record<string, Action> = {
  ...Object.fromEntries(Object.entries({ ...SHOP_ITEMS, ...SHOP_CUPS }).map(([k, [en, fr]]) =>
    [k, give(k, `Give ${en}`, cap(`donne ${fr}`))])),
  ...putActions(SHOP_ITEMS, SHOP_PLACES),
};

/** `put:<thing>:<place>` actions for every thing × place (labels "Put the salt in the soup"). */
function putActions(items: Record<string, [string, string]>, places: Record<string, [string, string]>): Record<string, Action> {
  return Object.fromEntries(Object.entries(items).flatMap(([k, [en, fr]]) => Object.entries(places).map(([pl, [pen, pfr]]) =>
    [`put:${k}:${pl}`, { label: [`Put ${en} ${pen}`, `Mets ${fr} ${pfr}`], spot: pl, steps: [go(k), { t: 'pick', prop: k }, go(pl), { t: 'put', prop: k, at: pl }] } as Action])));
}

/** Kitchen put mode (12/09, stage 6): salt / pepper into the soup, wood into the fire, plates on the table. */
export const KITCHEN_PLACES: Record<string, [string, string]> = {
  pot: ['in the soup', 'dans la soupe'], fire: ['in the fire', 'dans le feu'], table: ['on the table', 'sur la table'],
};
Object.assign(KITCHEN_ACTIONS, putActions({ wood: ['the firewood', 'le bois'], salt: ['the salt', 'le sel'], pepper: ['the pepper', 'le piment'],
  plate: ['the plates', 'les assiettes'] }, KITCHEN_PLACES));

/** The cloth stall at Ahịa Nkwọ (art/blender/igbo_clothstall.py): same as the food stall, with clothes. */
export const CLOTH_ACTIONS: Record<string, Action> = {
  akwa: give('akwa', 'Give the cloth', 'Donne le tissu'),
  uwe: give('uwe', 'Give the shirt', 'Donne la chemise'),
  okpu: give('okpu', 'Give the cap', 'Donne le bonnet'),
  shoes: give('shoes', 'Give the sandals', 'Donne les sandales'),
  ichafu: give('ichafu', 'Give the head-tie', 'Donne le foulard'),
  bag: give('bag', 'Give the bag', 'Donne le sac'),
  money: { label: ['Take the money', "Prends l'argent"], spot: 'money', when: ['money', 'held'], steps: [go('host'), { t: 'pick', prop: 'money' }] },
};

/** scene shapes; the art folder, layout JSON and alt text come from the language pack (scenesOf) */
const SHAPES: Record<string, Omit<SceneDef, 'json' | 'base' | 'alt'>> = {
  obi: {
    file: 'obi',
    props: ['cup', 'kola', 'yam', 'basket'], front: 'table', seat: 'seat', start: 'start', arrows: ['left', 'right'], actions: OBI_ACTIONS,
  },
  food: {
    file: 'food',
    props: ['corn', 'pepper', 'plantain', 'pear', 'yam', 'money'], front: 'table', onFront: true, start: 'start', arrows: [], actions: FOOD_ACTIONS,
  },
  kitchen: {
    file: 'kitchen',
    props: ['wood', 'salt', 'pepper', 'cup', 'plate', 'food'], front: 'table', seat: 'seat', start: 'start', arrows: [], actions: KITCHEN_ACTIONS,
  },
  cloth: {
    file: 'cloth',
    props: ['akwa', 'uwe', 'okpu', 'shoes', 'ichafu', 'bag', 'money'], front: 'table', onFront: true, start: 'start', arrows: [], actions: CLOTH_ACTIONS,
  },
  shop: {
    file: 'shop',
    props: [...Object.keys(SHOP_ITEMS), ...Object.keys(SHOP_CUPS), 'money'], front: 'counter', onFront: [...Object.keys(SHOP_ITEMS), 'money'],
    start: 'start', arrows: [], actions: SHOP_ACTIONS,
  },
};

const scenesCache = new Map<string, Record<string, SceneDef>>();
function scenesOf(pack: LangPack): Record<string, SceneDef> {
  let c = scenesCache.get(pack.id);
  if (!c) {
    c = Object.fromEntries(Object.entries(SHAPES).map(([k, d]) => [k, {
      ...d, json: pack.scenes[k as SceneKey] as SceneJson, base: `${pack.art}/${d.file}`, alt: pack.alt[k as SceneKey] ?? ['', ''],
    }]));
    scenesCache.set(pack.id, c);
  }
  return c;
}

/** The hosts: where each role's feet are / how much of the picture the body fills (measured from the alpha). The
 *  people (names, sprites) come from the language pack. */
const HOST_FIT: Record<string, { feet: number; span: number }> = {
  woman: { feet: 0.967, span: 0.883 }, ugo: { feet: 0.967, span: 0.85 }, elder: { feet: 0.967, span: 0.858 }, obinna: { feet: 0.917, span: 0.867 },
};
function hostOf(pack: LangPack, role: string) {
  const r = (role in HOST_FIT ? role : 'woman') as keyof typeof pack.cast;
  const poses = !pack.noPoses.includes(r);
  return { ...HOST_FIT[r], poses, name: pack.cast[r], sprite: poses ? `${pack.art}/talk/${r}` : `${pack.art}/backdrop/dancer_a` };
}

// the avatar sprite (133 x 160): feet at 91 % of its height, the body spans 74 %
const AV = { bottom: 0.9125, span: 0.744, aspect: 133 / 160 };

export function actLabel(scene: string, key: string, english: boolean) {
  const a = SHAPES[scene]?.actions[key];
  return a ? a.label[english ? 0 : 1] : key;
}

interface Props { exercise: Exercise; english: boolean; answered: boolean; correct: boolean; onPick: (action: string) => void }

export function ActStage(props: Props) {
  return props.exercise.act?.scene === 'body' ? <BodyScene {...props} /> : <ActStageInner {...props} />;
}

function ActStageInner({ exercise, english, answered, correct, onPick }: Props) {
  const act = exercise.act!;
  const pack = useLangPack();
  const def = scenesOf(pack)[act.scene];
  const J = def.json;
  const RATIO = J.h / J.w;
  const start = act.start ?? {};
  const startAt = start.at ?? (start.seated && def.seat ? def.seat : def.start);
  const look = useAvatar().look;
  const host = hostOf(pack, act.npc ?? 'woman');

  const [pos, setPos] = useState<Foot>(J.stand[startAt]);
  const [seated, setSeated] = useState(!!start.seated);
  const [walking, setWalking] = useState(false);
  const [walkMs, setWalkMs] = useState(0);
  const [carry, setCarry] = useState<string | null>(null);
  const goal = Object.keys(def.actions).find(k => def.actions[k].label[0] === exercise.correctAnswer) ?? Object.keys(def.actions)[0];
  // 12/18 tap audit: 111 / 119 "Take the food and sit" steps started with the food NOT in the cook's hands, so there was
  // nothing to tap. The asked action is always possible now: its thing starts in the host's hands / at home as needed.
  const startHeld = () => {
    const w = def.actions[goal]?.when, h = (start.held ?? []).filter(x => !(w && w[1] === 'home' && x === w[0]));
    return w && w[1] === 'held' && !h.includes(w[0]) ? [...h, w[0]] : h;
  };
  const [given, setGiven] = useState<string[]>(startHeld);
  const [dancing, setDancing] = useState(false);
  const [busy, setBusy] = useState(false);
  const [did, setDid] = useState<string | null>(null);
  const [count, setCount] = useState(0);
  const [placed, setPlaced] = useState<Record<string, string>>({});   // put-away things: prop -> place            // counting steps: how many you have handed over
  const run = useRef(0);

  // 12/18 tap audit: the four colour cups in the shop are drawn ~5 % wide side by side (18 px on a phone). At home
  // they are shown 1.5x bigger, grown up from their base, and spread apart, so each is a clear finger-sized cup.
  const homeFit = useMemo(() => {
    const cups = Object.keys(J.props).filter(p => p.startsWith('cup_')).sort((a, b) => J.props[a].x0 - J.props[b].x0);
    if (cups.length < 2) return {} as Record<string, { s: number; dx: number; ox: number; oy: number }>;
    const S = 1.5, w = Math.max(...cups.map(c => J.props[c].x1 - J.props[c].x0)) * S, gap = w * 1.3;
    const mean = cups.reduce((t, c) => t + (J.props[c].x0 + J.props[c].x1) / 2, 0) / cups.length;
    return Object.fromEntries(cups.map((c, i) => {
      const b = J.props[c], cx = (b.x0 + b.x1) / 2;
      return [c, { s: S, dx: mean + (i - (cups.length - 1) / 2) * gap - cx, ox: cx, oy: b.y1 }];
    }));
  }, [J]);
  const fitBox = (k: string, b: Box): Box => {
    const f = homeFit[k]; if (!f) return b;
    return { x0: f.ox + (b.x0 - f.ox) * f.s + f.dx, x1: f.ox + (b.x1 - f.ox) * f.s + f.dx, y0: f.oy + (b.y0 - f.oy) * f.s, y1: f.oy + (b.y1 - f.oy) * f.s };
  };
  const offered = useMemo(() => new Set(Object.keys(def.actions).filter(k => exercise.options?.includes(def.actions[k].label[0]))), [exercise, def]);

  useEffect(() => {                                       // new exercise: reset the scene
    run.current++;
    setPos(J.stand[startAt]); setSeated(!!start.seated); setWalking(false); setCarry(null); setGiven(startHeld());
    setDancing(false); setBusy(false); setDid(null); setCount(0); setPlaced({});
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [exercise.id]);

  useEffect(() => {                                       // preload so nothing pops in
    [def.file, `${def.file}_${def.front}`, ...def.props.map(p => `${def.file}_${p}`)].forEach(n => { new Image().src = `${def.base}/${n}.webp`; });
  }, [def]);

  const sleep = (ms: number, token: number) => new Promise<boolean>(res => window.setTimeout(() => res(token === run.current), ms));

  async function perform(key: string) {
    if (busy || answered) return;
    return run_(def.actions[key].steps, key);
  }
  /** Put mode, first tap: walk to the thing and pick it up (no answer yet). */
  function fetchProp(prop: string) {
    if (busy || answered || carry) return;
    void run_([go(prop), { t: 'pick', prop }], null);
  }
  /** Put mode, second tap: carry it to the place and put it down: that answers. */
  function putAt(place: string) {
    if (busy || answered || !carry) return;
    void run_([go(place), { t: 'put', prop: carry, at: place }], `put:${carry}:${place}`);
  }

  async function run_(steps: Step[], key: string | null) {
    const token = ++run.current;
    setBusy(true); if (key) setDid(key);
    let here = pos, sit = seated;
    for (const s of steps) {
      let ok = true;
      if (s.t === 'rise') {
        if (sit) { sit = false; setSeated(false); ok = await sleep(380, token); }
        else if (key === 'stand') ok = await sleep(320, token);       // already standing: a little hop (CSS)
      } else if (s.t === 'walk') {
        const to = J.stand[s.to];
        if (sit) { sit = false; setSeated(false); if (!(await sleep(320, token))) return; }
        if (Math.abs(to.x - here.x) + Math.abs(to.y - here.y) > 0.5) {
          const ms = Math.max(350, Math.min(1700, Math.hypot(to.x - here.x, (to.y - here.y) * 1.6) * 28));
          setWalkMs(ms); setWalking(true); setPos(to); here = to;
          ok = await sleep(ms, token);
          setWalking(false);
        }
      } else if (s.t === 'sit') {
        sit = true; setSeated(true); ok = await sleep(420, token);
      } else if (s.t === 'pick') {
        setGiven(g => g.filter(x => x !== s.prop)); setCarry(s.prop); ok = await sleep(380, token);
      } else if (s.t === 'give') {
        setCarry(null); setGiven(g => [...g, s.prop]); ok = await sleep(500, token);
      } else if (s.t === 'dance') {
        setDancing(true); ok = await sleep(s.ms, token); setDancing(false);
      } else if (s.t === 'put') {
        setCarry(null); setPlaced(p => ({ ...p, [s.prop]: s.at })); ok = await sleep(450, token);
      }
      if (!ok) return;
    }
    if (token !== run.current) return;
    if (!key) { setBusy(false); return; }
    onPick(def.actions[key].label[english ? 0 : 1]);
  }

  function countOne() {
    if (answered || count >= 10) return;
    setCount(c => c + 1);
  }
  function giveCount() {
    if (answered || !count) return;
    ++run.current;
    onPick(String(count * (act.unit ?? 1)));
  }

  // ── drawing ────────────────────────────────────────────────────────────────
  const box = (f: Foot) => {
    const h = f.h / AV.span;
    return { left: f.x - (h * RATIO * AV.aspect) / 2, top: f.y - h * AV.bottom, height: h, width: h * RATIO * AV.aspect };
  };
  const me = box(pos);
  const drop = seated ? J.seatDrop * me.height * AV.span : 0;
  const hand = { x: me.left + me.width * 0.68, y: pos.y - pos.h * 0.42 - drop };
  const meZ = Math.round(pos.y * 10);

  const npc = J.npc;
  const nH = npc.h / host.span;
  const nW = nH * RATIO * (300 / 360);
  const npcHand = { x: npc.x - nW * 0.28, y: npc.y - npc.h * 0.45 };
  const pose = !host.poses || !answered ? host.sprite : `${host.sprite}${correct ? '_cheer' : '_oops'}`;

  const propStyle = (p: string) => {
    const home = J.props[p];
    const fit = homeFit[p];
    const c = { x: (home.x0 + home.x1) / 2, y: (home.y0 + home.y1) / 2 };
    const place = placed[p] && J.places?.[placed[p]];
    const at = carry === p ? hand : given.includes(p) ? npcHand : place ? { x: place.x, y: place.y - (home.y1 - home.y0) / 2 } : null;
    const frontZ = Math.round(J.depth[def.front] * 10);
    const onFront = def.onFront === true || (Array.isArray(def.onFront) && def.onFront.includes(p));
    const z = carry === p ? (onFront ? Math.max(meZ, frontZ) + 2 : meZ + 1)
      : given.includes(p) ? Math.round(npc.y * 10) + 1
      : place ? (placed[p] === def.front ? frontZ + 1 : Math.round(place.depth * 10) + 1)
      : onFront ? frontZ + 1 : Math.round(J.depth[p] * 10);
    return {
      zIndex: z,
      transform: at ? `translate(${at.x - c.x}%, ${at.y - c.y}%)` : fit ? `translate(${fit.dx}%, 0) scale(${fit.s})` : undefined,
      transformOrigin: !at && fit ? `${fit.ox}% ${fit.oy}%` : undefined,
      transitionDuration: `${carry === p && walking ? walkMs : 320}ms`,
    };
  };
  const bubble = !answered ? act.line : correct ? pack.good : pack.no;
  const gloss = !answered ? '' : correct ? (english ? 'well done' : 'bravo') : (english ? 'no' : 'non');
  const meLayers = useMemo(() => layers(look), [look]);
  const goalSpot = def.actions[goal].spot;
  // finger-sized tap areas (12/18, tapBoxes.ts) over the spots shown right now: small things grow, neighbours split
  const shown = act.count ? [act.count]
    : act.put ? (carry ? Object.keys(J.places ?? {}) : [...new Set(Object.keys(def.actions).filter(k => k.startsWith('put:')).map(k => k.split(':')[1]))].filter(p => !placed[p]))
    : Object.entries(def.actions).filter(([k, a]) => !k.startsWith('put:') && !(a.when && (a.when[1] === 'held') !== given.includes(a.when[0]))
      && !(def.arrows.includes(a.spot) && !offered.has(k)) && !given.includes(a.spot)).map(([, a]) => a.spot);
  const shownKey = shown.filter(k => J.spots[k]).sort().join(',');
  const taps = useMemo(() => fingerBoxes(Object.fromEntries(shownKey.split(',').filter(Boolean).map(k => [k, fitBox(k, J.spots[k])])) as Record<string, Box>, J.w / J.h),
    // eslint-disable-next-line react-hooks/exhaustive-deps
    [J, shownKey]);
  // the speech bubble moves to a corner when it would hide a thing to tap (useClearBubble)
  const stageRef = useRef<HTMLDivElement>(null), bubbleRef = useRef<HTMLDivElement>(null);
  const bubbleAt = useClearBubble(stageRef, bubbleRef,
    { right: `${Math.max(2, 100 - npc.x - 8)}%`, bottom: `${100 - (npc.y - npc.h) + 2}%` },
    Object.values(taps) as Box[], `${exercise.id}|${shownKey}|${answered}`);
  const spotBox = (spot: string): Box | null =>
    spot === 'me' ? { x0: me.left + me.width * 0.2, y0: me.top + drop, x1: me.left + me.width * 0.8, y1: me.top + drop + me.height * 0.55 }
      : spot === 'npc' ? { x0: npc.x - nW * 0.3, y0: npc.y - npc.h, x1: npc.x + nW * 0.3, y1: npc.y }
      : given.includes(spot) && J.props[spot] ? (() => {               // a prop in the host's hands: tap it there
        const p = J.props[spot]; const w = p.x1 - p.x0, h = p.y1 - p.y0;
        return grow({ x0: npcHand.x - w / 2, y0: npcHand.y - h / 2, x1: npcHand.x + w / 2, y1: npcHand.y + h / 2 }, J.w / J.h);
      })()
      : taps[spot] ?? (J.spots[spot] ? fitBox(spot, J.spots[spot]) : null);
  const goalBox = answered && !correct ? spotBox(goalSpot) : null;
  const pct = (b: Box) => ({ left: `${b.x0}%`, top: `${b.y0}%`, width: `${b.x1 - b.x0}%`, height: `${b.y1 - b.y0}%` });

  return (
    <div className="as">
      <p className="as-ask">{english ? exercise.question : exercise.questionFr}</p>
      <div ref={stageRef} className={`as-stage${answered ? (correct ? ' as-stage--yes' : ' as-stage--no') : ''}`} style={{ aspectRatio: `${J.w} / ${J.h}` }}
        data-goal={act.count ? `count:${act.unit ?? 1}` : goal}>
        <img className="as-layer" src={`${def.base}/${def.file}.webp`} alt={def.alt[english ? 0 : 1]} draggable={false} />

        {/* the host */}
        <img className="as-teacher" src={`${pose}.webp`} alt={host.name} draggable={false}
          style={{ left: `${npc.x - nW / 2}%`, top: `${npc.y - nH * host.feet}%`, height: `${nH}%`, zIndex: Math.round(npc.y * 10) }} />

        {/* props: at home, in your hand, or handed to the host */}
        {def.props.map(p => (
          <img key={p} className={`as-layer as-prop${carry === p ? ' is-carried' : ''}`} src={`${def.base}/${def.file}_${p}.webp`} alt="" draggable={false} style={propStyle(p)} />
        ))}

        {/* counting: the copies you have handed over, stacked in the host's hands */}
        {act.count && Array.from({ length: count }, (_, k) => {
          const home = J.props[act.count!];
          const c = { x: (home.x0 + home.x1) / 2, y: (home.y0 + home.y1) / 2 };
          return <img key={k} className="as-layer as-prop" src={`${def.base}/${def.file}_${act.count}.webp`} alt="" draggable={false}
            style={{ zIndex: Math.round(npc.y * 10) + 1 + k, transform: `translate(${npcHand.x - c.x + (k % 3) * 2.2 - 2.2}%, ${npcHand.y - c.y - Math.floor(k / 3) * 3}%)` }} />;
        })}

        {/* YOU */}
        <div className={`as-me${walking ? ' is-walking' : ''}${seated ? ' is-seated' : ''}${dancing ? ' is-dance' : ''}${did === 'stand' && !answered && !walking ? ' is-hop' : ''}`}
          style={{ left: `${me.left}%`, top: `${me.top + drop}%`, height: `${me.height}%`, width: `${me.width}%`, zIndex: meZ,
            transitionDuration: walking ? `${walkMs}ms` : '320ms',
            clipPath: seated ? `inset(0 0 ${((1 - AV.bottom) + J.seatDrop * AV.span) * 100}% 0)` : undefined }}>
          {meLayers.map(src => <img key={src} src={src} alt="" draggable={false} />)}
          {dancing && <span className="as-notes" aria-hidden="true">🎶</span>}
        </div>

        {/* the table in front of you (your low table / the stall table) */}
        <img className="as-layer" src={`${def.base}/${def.file}_${def.front}.webp`} alt="" draggable={false} style={{ zIndex: Math.round(J.depth[def.front] * 10) }} />

        <div className="as-bubble" key={bubble} ref={bubbleRef} style={{ ...bubbleAt, zIndex: 2000 }}>
          <b>{gz(bubble)}</b>{gloss && <span> {gloss}</span>}
        </div>

        {/* tap targets */}
        {act.count && (() => {
          const b = taps[act.count!] ?? grow(J.props[act.count!], J.w / J.h);
          return (
            <button type="button" className="as-spot" disabled={answered || count >= 10} onClick={countOne} style={{ ...pct(b), zIndex: 2100 }}
              aria-label={english ? 'Give one more' : 'Donne-en un de plus'} />
          );
        })()}
        {act.count && count > 0 && (
          <span className="as-count" key={count} style={{ left: `${npc.x - nW * 0.45}%`, top: `${npc.y - npc.h * 0.55}%`, zIndex: 2150 }}>
            {act.unit ? `${pack.cur ?? '₦'}${count * act.unit}` : count} · <b>{pack.number(count * (act.unit ?? 1))}</b>
          </span>
        )}
        {act.put && !carry && [...new Set(Object.keys(def.actions).filter(k => k.startsWith('put:')).map(k => k.split(':')[1]))]
          .filter(p => !placed[p] && J.spots[p]).map(p => (
            <button key={p} type="button" className="as-spot" disabled={busy || answered} onClick={() => fetchProp(p)}
              style={{ ...pct(taps[p]!), zIndex: 2100 }} aria-label={english ? `Pick up: ${p}` : `Prends : ${p}`} />
          ))}
        {act.put && carry && Object.keys(J.places ?? {}).filter(pl => J.spots[pl]).map(pl => (
          <button key={pl} type="button" className="as-spot as-spot--place" disabled={busy || answered} onClick={() => putAt(pl)}
            style={{ ...pct(taps[pl]!), zIndex: 2100 }} aria-label={pl} />
        ))}
        {!act.count && !act.put && Object.entries(def.actions).map(([k, a]) => {
          if (k.startsWith('put:')) return null;
          if (def.arrows.includes(a.spot) && !offered.has(k)) return null;
          if (a.when && (a.when[1] === 'held') !== given.includes(a.when[0])) return null;
          const b = spotBox(a.spot);
          if (!b) return null;
          const arrow = def.arrows.includes(a.spot);
          return (
            <button key={k} type="button" className={`as-spot${arrow ? ' as-spot--arrow' : ''}`} disabled={busy || answered} onClick={() => perform(k)}
              style={{ ...pct(b), zIndex: a.spot === 'me' || a.spot === 'npc' ? 2080 : 2100 }} aria-label={a.label[english ? 0 : 1]}>
              {arrow && <span aria-hidden="true">{a.spot === 'left' ? '⬅' : '➡'}</span>}
            </button>
          );
        })}
        {goalBox && <span className="as-goal" style={{ ...pct(goalBox), zIndex: 2200 }} />}
      </div>
      {act.count && !answered && (
        <div className="as-countbar">
          <button type="button" className="as-countbtn as-countbtn--undo" disabled={!count} onClick={() => setCount(c => Math.max(0, c - 1))}>↩</button>
          <button type="button" className="as-countbtn" disabled={!count} onClick={giveCount}>
            {count ? (english ? `Give ${act.unit ? (pack.cur ?? '₦') : ''}${count * (act.unit ?? 1)}` : `Donner ${act.unit ? (pack.cur ?? '₦') : ''}${count * (act.unit ?? 1)}`) : (english ? 'Tap to count' : 'Touche pour compter')}
          </button>
        </div>
      )}
      {answered && (
        <p className="as-overview"><b>{gz(act.line)}</b> = {act.count
          ? `${act.unit ? (pack.cur ?? '₦') : ''}${exercise.correctAnswer} (${pack.number(Number(exercise.correctAnswer))})`
          : def.actions[goal].label[english ? 0 : 1]}</p>
      )}
    </div>
  );
}
