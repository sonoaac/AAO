// The player's character + ego (in-game money) — notes/avatar-creator.md.
// One character for the whole app (localStorage `afroslang_avatar`), earned ego only: no real money, no packs,
// no random boxes. UI listens for the `afro-avatar` window event.
import { useEffect, useState } from 'react';

export type Build = 'a' | 'b';
export type Slot = 'hair' | 'head' | 'top' | 'bottom' | 'feet' | 'neck' | 'face' | 'held';

export interface Look {
  build: Build;
  tone: number;                    // 1 (deepest) .. 12
  hair: string;                    // hair style id, 'shaved' = none
  hairCol: string;
  top: string;
  bottom: string;
  feet: string;
  head?: string;
  neck?: string;
  face?: string;
  held?: string;
}

export interface AvatarState {
  look: Look;
  made: boolean;                   // has the player made their character yet
  ego: number;
  earned: number;                  // all ego ever earned
  owned: string[];                 // bought / unlocked item ids (free items are never listed)
  outfits: (Look | null)[];        // 3 saved outfits
  last?: { amount: number; why: string; at: number };
}

const KEY = 'afroslang_avatar';
export const START_EGO = 20;

export const DEFAULT_LOOK: Look = {
  build: 'a', tone: 4, hair: 'twa', hairCol: 'black', top: 'tee_green', bottom: 'trousers', feet: 'sandals',
};

function fresh(): AvatarState {
  return { look: { ...DEFAULT_LOOK }, made: false, ego: START_EGO, earned: 0, owned: [], outfits: [null, null, null] };
}

export function loadAvatar(): AvatarState {
  try {
    const s = { ...fresh(), ...JSON.parse(localStorage.getItem(KEY) || '{}') } as AvatarState;
    s.look = { ...DEFAULT_LOOK, ...s.look };
    s.ego = Math.max(0, Math.floor(Number(s.ego) || 0));
    return s;
  } catch {
    return fresh();
  }
}

function save(s: AvatarState) {
  localStorage.setItem(KEY, JSON.stringify(s));
  window.dispatchEvent(new CustomEvent('afro-avatar'));
}

export function updateAvatar(fn: (s: AvatarState) => void): AvatarState {
  const s = loadAvatar();
  fn(s);
  save(s);
  return s;
}

/** Ego rewards (only from learning): lesson, perfect lesson, quest chest, village chest, title. */
export const EGO = { lesson: 10, replay: 5, perfect: 5, chest: 20, title: 50, questPerXp: 0.5 };

export function earnEgo(amount: number, why: string): number {
  const n = Math.max(0, Math.round(amount));
  if (!n) return 0;
  updateAvatar(s => { s.ego += n; s.earned += n; s.last = { amount: n, why, at: Date.now() }; });
  return n;
}

/** Buy an item: false if it costs more ego than the player has (nothing changes then). */
export function buyItem(id: string, price: number): boolean {
  let ok = false;
  updateAvatar(s => {
    if (s.owned.includes(id)) { ok = true; return; }
    if (s.ego < price) return;
    s.ego -= price; s.owned.push(id); ok = true;
  });
  return ok;
}

export function grantItem(id: string) {
  updateAvatar(s => { if (!s.owned.includes(id)) s.owned.push(id); });
}

export function saveLook(look: Look) {
  updateAvatar(s => { s.look = { ...look }; s.made = true; });
}

export function useAvatar(): AvatarState {
  const [s, setS] = useState(loadAvatar);
  useEffect(() => {
    const on = () => setS(loadAvatar());
    window.addEventListener('afro-avatar', on);
    window.addEventListener('storage', on);
    return () => { window.removeEventListener('afro-avatar', on); window.removeEventListener('storage', on); };
  }, []);
  return s;
}
