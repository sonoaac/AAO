// Servers (step 5, user 12/10): "servers/main world are the same: servers are just private ones, or when the main
// world is full players go into random servers in the main world, but can later switch to a server for a specific
// region or country versus at random". Every server is a COPY of the same Africa City with its own people.
// Offline for now: the list, the player counts and the people are simulated (seeded, so they stay the same); when
// accounts + a backend exist the list comes from the server and the shape stays.
import { languages } from '../../data/languages';
import type { AfricanLanguage } from '../../types';

export type ServerKind = 'public' | 'region' | 'country' | 'private';
export type Region = 'west' | 'east' | 'north' | 'central' | 'southern';
export interface ServerDef {
  id: string; kind: ServerKind; name: [string, string]; flag: string;
  langs: AfricanLanguage[] | null;          // null = everyone mixed
  region?: Region; players: number; code?: string;
}
export const CAP = 30;

const REGION_NAME: Record<Region, [string, string]> = {
  west: ['West Africa', "Afrique de l'Ouest"], east: ['East Africa', "Afrique de l'Est"], north: ['North Africa', 'Afrique du Nord'],
  central: ['Central Africa', 'Afrique centrale'], southern: ['Southern Africa', 'Afrique australe'],
};
const REGION_FLAG: Record<Region, string> = { west: '🌍', east: '🌍', north: '🌍', central: '🌍', southern: '🌍' };

function hash(s: string) { let h = 2166136261; for (const c of s) h = Math.imul(h ^ c.charCodeAt(0), 16777619); return h >>> 0; }
/** a believable, stable player count for a server (changes slowly through the day) */
function fill(id: string, lo: number) {
  const hour = Math.floor(Date.now() / 3.6e6);
  const r = (hash(id + ':' + hour) % 1000) / 1000;
  return Math.min(CAP, lo + Math.round(r * (CAP - lo + 4)));          // a few land on CAP = full
}

/** the language list per country, from languages.ts (country -> languages + its flag) */
export const COUNTRIES = (() => {
  const m = new Map<string, { langs: AfricanLanguage[]; flag: string; region: Region }>();
  for (const l of languages) l.countries.forEach((c, i) => {
    const e = m.get(c) ?? { langs: [], flag: l.flags?.[i] ?? '🌍', region: l.region as Region };
    e.langs.push(l.id as AfricanLanguage); m.set(c, e);
  });
  return [...m.entries()].sort((a, b) => b[1].langs.length - a[1].langs.length || a[0].localeCompare(b[0]));
})();

export const MAIN: ServerDef = { id: 'pub-1', kind: 'public', name: ['Africa #1', 'Afrique n°1'], flag: '🌍', langs: null, players: 0 };

export function publicServers(): ServerDef[] {
  return Array.from({ length: 8 }, (_, i) => {
    const id = `pub-${i + 1}`;
    return { id, kind: 'public' as const, name: [`Africa #${i + 1}`, `Afrique n°${i + 1}`] as [string, string], flag: '🌍', langs: null,
      players: fill(id, i === 0 ? 26 : i < 3 ? 18 : 6) };   // the first copies are the busiest, often full
  });
}
export function regionServers(): ServerDef[] {
  return (Object.keys(REGION_NAME) as Region[]).map(r => ({
    id: `reg-${r}-1`, kind: 'region' as const, name: [`${REGION_NAME[r][0]} #1`, `${REGION_NAME[r][1]} n°1`] as [string, string], flag: REGION_FLAG[r],
    langs: languages.filter(l => l.region === r).map(l => l.id as AfricanLanguage), region: r, players: fill(`reg-${r}`, 4),
  }));
}
export function countryServers(): ServerDef[] {
  return COUNTRIES.map(([c, e]) => {
    const slug = c.toLowerCase().replace(/[^a-z]+/g, '-');
    return { id: `cty-${slug}-1`, kind: 'country' as const, name: [`${c} #1`, `${c} n°1`] as [string, string], flag: e.flag,
      langs: e.langs, region: e.region, players: fill(`cty-${slug}`, 2) };
  });
}

// ── private servers: made here, joined by code (offline: only the ones made on this device) ──
const PKEY = 'afroslang_world_private';
export function privateServers(): ServerDef[] {
  try { return (JSON.parse(localStorage.getItem(PKEY) || '[]') as ServerDef[]); } catch { return []; }
}
export function makePrivate(en: boolean): ServerDef {
  const A = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
  const code = Array.from({ length: 6 }, () => A[Math.floor(Math.random() * A.length)]).join('');
  const s: ServerDef = { id: `prv-${code}`, kind: 'private', name: [en ? `My server ${code}` : `Mon serveur ${code}`, `Mon serveur ${code}`], flag: '🔒', langs: null, players: 1, code };
  localStorage.setItem(PKEY, JSON.stringify([...privateServers(), s]));
  return s;
}
export function findByCode(code: string): ServerDef | null {
  const c = code.trim().toUpperCase();
  return privateServers().find(s => s.code === c) ?? null;
}

export function allServers(): ServerDef[] { return [...publicServers(), ...regionServers(), ...countryServers(), ...privateServers()]; }
export function serverById(id: string | null): ServerDef {
  return (id && allServers().find(s => s.id === id)) || publicServers()[0];
}
/** "when the main world is full, players go into random servers": a random public copy that has room */
export function quickJoin(exclude?: string): ServerDef {
  const open = publicServers().filter(s => s.players < CAP && s.id !== exclude);
  return open[Math.floor(Math.random() * open.length)] ?? publicServers()[1];
}

const SKEY = 'afroslang_world_server';
/** where you were last (null on the first visit: then you go into a random public copy with room) */
export function lastServer(): string | null { return localStorage.getItem(SKEY); }
export function rememberServer(id: string) { localStorage.setItem(SKEY, id); }
/** which server a resident id belongs to ("s1-4" = Africa #1, else "<serverId>:<n>") */
export function serverOfResident(rid: string): string { return rid.startsWith('s1-') ? 'pub-1' : rid.split(':')[0]; }
