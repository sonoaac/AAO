// Stand-in residents (step 4, user 12/10: "until accounts exist, other people are stand-in residents"). Computer-run
// learners who look and act like players: a name, the language they learn, a level and a streak, an avatar from the
// same catalogue as yours. The same server always holds the same people (seeded). When accounts arrive, real players
// replace this list one for one (same Resident shape); friends are kept by id.
import { ITEMS, HAIR_COLS } from '../avatar/avatarCatalog';
import type { Look, Slot, Build } from '../avatar/avatarState';
import type { AfricanLanguage } from '../../types';

export interface Resident {
  id: string; name: string; lang: AfricanLanguage; level: number; streak: number; look: Look;
  bio: [string, string];
}

/** Hello in each language (what a resident says first). ALL need native review. */
export const HELLO: Record<AfricanLanguage, string> = {
  igbo: 'Ndewo!', yoruba: 'Ẹ n lẹ!', hausa: 'Sannu!', twi: 'Ɛte sɛn?', wolof: 'Na nga def?', moore: 'Ne y yibeoogo!',
  swahili: 'Habari!', somali: 'Iska warran!', amharic: 'Selam!', lingala: 'Mbote!', arabic: 'Marhaba!', berber: 'Azul!',
  zulu: 'Sawubona!', shona: 'Mhoro!', chichewa: 'Moni!',
} as Record<AfricanLanguage, string>;

const NAMES = ['Amara', 'Kofi', 'Zainab', 'Tendai', 'Yusuf', 'Nia', 'Chidi', 'Fatou', 'Kwame', 'Leila', 'Thabo', 'Aisha',
  'Sipho', 'Halima', 'Jabari', 'Imani', 'Moussa', 'Ayo', 'Nadia', 'Kamau', 'Zola', 'Omar', 'Abena', 'Tariq'];
const LANGS = Object.keys(HELLO) as AfricanLanguage[];
const BIOS: [string, string][] = [
  ['Learning for my grandma', 'J’apprends pour ma grand-mère'], ['Here for the food', 'Ici pour la cuisine'],
  ['Moving there next year', 'Je déménage là-bas l’an prochain'], ['Music brought me here', 'La musique m’a amené ici'],
  ['Day by day!', 'Jour après jour !'], ['Ask me about proverbs', 'Demande-moi des proverbes'],
  ['Teaching my kids too', 'J’apprends aussi à mes enfants'], ['Want to talk to my in-laws', 'Pour parler avec ma belle-famille'],
];

function rng(seed: number) {
  return () => { seed |= 0; seed = (seed + 0x6d2b79f5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
}

function hashId(s: string) { let h = 2166136261; for (const c of s) h = Math.imul(h ^ c.charCodeAt(0), 16777619); return h >>> 0; }
/** the people on a server: n of them, learning only `langs` on a region / country server (null = everyone mixed).
 *  Africa #1 keeps its first seed and ids ("s1-<n>") so friends made there stay the same people. */
export function residentsOf(serverId: string, n = 18, langs: AfricanLanguage[] | null = null): Resident[] {
  const main = serverId === 'pub-1';
  const r = rng(main ? 1000 + 7919 : hashId(serverId));
  const pool = langs?.length ? langs : LANGS;
  const pick = <T,>(a: T[]) => a[Math.floor(r() * a.length)];
  const of = (slot: Slot) => ITEMS.filter(i => i.slot === slot).map(i => i.id);
  const names = [...NAMES].sort(() => r() - 0.5);
  return Array.from({ length: n }, (_, i) => {
    const maybe = (slot: Slot) => (r() < 0.3 ? pick(of(slot)) : undefined);
    const look: Look = {
      build: pick<Build>(['a', 'b']), tone: 1 + Math.floor(r() * 12), hair: pick(of('hair')), hairCol: pick(Object.keys(HAIR_COLS)),
      top: pick(of('top')), bottom: pick(of('bottom')), feet: pick(of('feet')), head: maybe('head'), face: maybe('face'),
    };
    return { id: main ? `s1-${i}` : `${serverId}:${i}`, name: names[i % names.length] + (i >= names.length ? ` ${String.fromCharCode(65 + (i % 26))}.` : ''), lang: pick(pool), level: 1 + Math.floor(r() * 14),
      streak: Math.floor(r() * r() * 60), look, bio: pick(BIOS) };
  });
}

// ── friends (kept on this device until accounts exist) ─────────────────────
const FKEY = 'afroslang_world_friends';
export function loadFriends(): string[] { try { return JSON.parse(localStorage.getItem(FKEY) || '[]'); } catch { return []; } }
export function toggleFriend(id: string): string[] {
  const f = loadFriends(); const next = f.includes(id) ? f.filter(x => x !== id) : [...f, id];
  localStorage.setItem(FKEY, JSON.stringify(next)); return next;
}
