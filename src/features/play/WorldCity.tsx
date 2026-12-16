// The GAMING world (user 12/10): a separate tab from the lessons ("in world it's not learning ... worlds/servers is
// basically interaction"). One big African city; every server is a copy of it. A district per region around the Africa
// Plaza; you first appear in the district of the language you are learning. English / French only.
// Art: art/blender/world_city.py (city.webp + one cropped layer per thing you walk behind, city.json).
// Still to come (agreed order): zoom out to the Africa map + teleport by tapping it, stand-in residents and
// person-to-person interactions, the server picker. Notes: CLAUDE.md "The gaming world".
import { useEffect, useMemo, useReducer, useRef, useState } from 'react';
import CITY from './city.json';
import AFRICA from '../world/art/africa.json';
import { layers } from '../avatar/avatarCatalog';
import { useAvatar } from '../avatar/avatarState';
import { Cowrie } from '../avatar/Avatar';
import { greetingNow } from '../game/stageCast';
import { sfxPop } from '../game/sfx';
import { makeNav, stepWalker, keyMove, followCam, zoomFor, AV, type V, type Box, type Walker, type RoomBase } from '../live/liveEngine';
import { moneyWord } from '../live/oneWorld';
import { JOBS, jobStatus, mmss, updateJobs, draw, shiftPay, TEST_N, TEST_PASS, SHIFT_N, type Job, type Q } from '../live/jobs';
import { JobQuiz } from '../live/JobQuiz';
import { earnEgo } from '../avatar/avatarState';
import type { StageState } from '../live/oneWorld';
import { getLanguageById } from '../../data/languages';
import { residentsOf, loadFriends, toggleFriend, HELLO, type Resident } from './residents';
import { CAP, publicServers, regionServers, countryServers, privateServers, makePrivate, findByCode, serverById, quickJoin,
  lastServer, rememberServer, serverOfResident, type ServerDef } from './servers';
import type { AfricanLanguage } from '../../types';
import '../live/LiveRoom.css';
import './WorldCity.css';

export type District = 'plaza' | 'north' | 'west' | 'east' | 'central' | 'south';
interface CityJson extends RoomBase {
  k: number; spawn: Record<District, V>;
  districts: Record<District, { at: V; tag: V; area: [number, number, number, number] }>;
  places: Record<string, { at: V; box: Box; y: number }>; seats: Record<string, V>;
  occluders: Record<string, { y: number; box: Box }>;
}
const J = CITY as unknown as CityJson;
const { scr, floorAt, nearestFree, blocked, body, walkTo } = makeNav(J);
const BASE = '/world/city';
const zC = (y: number) => Math.round((30 - y) * 100) + 10;
const kOf = (w: number) => J.k * (zoomFor(w) > 1 ? 1.25 / zoomFor(w) : 0.65);

export const DISTRICT_NAME: Record<District, [string, string]> = {
  plaza: ['Africa Plaza', "Place de l'Afrique"], north: ['North Africa', 'Afrique du Nord'], west: ['West Africa', "Afrique de l'Ouest"],
  east: ['East Africa', "Afrique de l'Est"], central: ['Central Africa', 'Afrique centrale'], south: ['Southern Africa', 'Afrique australe'],
};
/** the district of a language's region (languages.ts region) */
export function districtOf(lang?: string | null): District {
  const r = lang ? getLanguageById(lang)?.region : undefined;
  return r === 'west' ? 'west' : r === 'east' ? 'east' : r === 'north' ? 'north' : r === 'central' ? 'central' : r === 'southern' ? 'south' : 'plaza';
}
/** which district a floor point is in: the streets between belong to the nearest one */
const inDistrict = ([x, y]: V): District =>
  y > 9 ? 'north' : y < -9 ? (x < 0 ? 'central' : 'south') : Math.abs(x) <= 8.5 ? 'plaza' : x < 0 ? 'west' : 'east';
// ── the zoom-out overview (step 3): the Africa map; tap a spot = teleport to that region's district ──
const VILL = (AFRICA as unknown as { villages: Record<string, { x: number; y: number }> }).villages;
/** the district a map spot belongs to: the region of the nearest language village */
function districtAt(x: number, y: number): District {
  let best = '', bd = 1e9;
  for (const [lang, v] of Object.entries(VILL)) { const d = Math.hypot(v.x - x, (v.y - y) * 0.85); if (d < bd) { bd = d; best = lang; } }
  return districtOf(best);
}
/** where each district's name sits on the map: the middle of its region's villages */
const REGION_AT = (() => {
  const acc: Partial<Record<District, [number, number, number]>> = {};
  for (const [lang, v] of Object.entries(VILL)) { const d = districtOf(lang); const a = acc[d] ?? [0, 0, 0]; acc[d] = [a[0] + v.x, a[1] + v.y, a[2] + 1]; }
  return Object.fromEntries(Object.entries(acc).map(([d, [x, y, n]]) => [d, [x / n, y / n]])) as Record<District, [number, number]>;
})();

const dayPart = () => { const dev = localStorage.getItem('afroslang_dev_hour'); const d = new Date(); if (dev) d.setHours(+dev); return greetingNow(d).part; };

/** where each job is worked in Africa City (floor metres; world_city.py: shops round the plaza face south) */
const JOB_SPOT: Record<string, { at: V; en: string; fr: string }> = {
  guide: { at: [0, -5.2], en: 'the fountain', fr: 'la fontaine' },
  messenger: { at: [-8.2, 10.2], en: 'the post shop', fr: 'la poste' },
  school: { at: [-2, 16.8], en: 'the domed library', fr: 'la bibliothèque' },
  shop: { at: [8.2, 10.2], en: 'the corner shop', fr: "l'épicerie" },
  trader: { at: [-16.5, -6.4], en: 'the West market', fr: "le marché de l'Ouest" },
  cook: { at: [-8, -15.2], en: 'the café', fr: 'le café' },
  drummer: { at: [8, -15.2], en: 'the music shop', fr: 'le magasin de musique' },
};
interface JobProps { jobStages: StageState[]; questionsFor: (stage: number) => Q[]; onBonusXp: (xp: number) => void }
interface Props extends JobProps { en: boolean; lang: string | null; myLangs: string[]; onExit: () => void;
  server: ServerDef; onServer: (s: ServerDef, meet?: string) => void; meet?: string | null; note?: string | null }
const REGION_DISTRICT: Record<string, District> = { west: 'west', east: 'east', north: 'north', central: 'central', southern: 'south' };

/** step 5: which server you're on. You go back to your last server if it has room, else a random public copy
 *  ("when the main world is full players go into random servers"). Joining shows a short loader first. */
export function WorldGame(props: JobProps & { en: boolean; lang: string | null; myLangs: string[]; onExit: () => void }) {
  const { en } = props;
  const [st, setSt] = useState(() => {
    const last = lastServer(); const want = serverById(last);
    if (want.kind !== 'private' && want.players >= CAP) {
      const s = quickJoin(want.id);
      return { server: s, meet: null as string | null, note: en ? `${want.name[0]} is full, so you joined ${s.name[0]}.` : `${want.name[1]} est plein : tu as rejoint ${s.name[1]}.` };
    }
    return { server: want, meet: null as string | null, note: null as string | null };
  });
  const [joining, setJoining] = useState<ServerDef | null>(null);
  useEffect(() => { rememberServer(st.server.id); }, [st.server.id]);
  const onServer = (s: ServerDef, meet?: string) => {
    if (s.id === st.server.id) { setSt({ ...st, meet: meet ?? null, note: null }); return; }
    setJoining(s);
    window.setTimeout(() => { setSt({ server: s, meet: meet ?? null, note: null }); setJoining(null); }, 750);
  };
  return (
    <>
      <WorldCity key={st.server.id + (st.meet ?? '')} {...props} server={st.server} meet={st.meet} note={st.note} onServer={onServer} />
      {joining && (
        <div className="wc-joining" role="status">
          <b>{joining.flag} {en ? joining.name[0] : joining.name[1]}</b>
          <span>{en ? 'Joining server…' : 'Connexion au serveur…'}</span><i />
        </div>
      )}
    </>
  );
}
interface Person { r: Resident; w: Walker; home: V; next: number; say: { text: string; sub?: string; until: number } | null; layers: string[] }
const langName = (l: string, en: boolean) => { const L = getLanguageById(l); return L ? (en ? L.name : L.nameFr ?? L.name) : l; };
const flagOf = (l: string) => getLanguageById(l)?.flags?.[0] ?? '🌍';
/** a free floor point near p (inside the city) */
function freeNear(p: V, rad: number, rand = Math.random): V {
  for (let k = 0; k < 30; k++) {
    const q: V = [p[0] + (rand() * 2 - 1) * rad, p[1] + (rand() * 2 - 1) * rad];
    if (!blocked(q[0], q[1])) return q;
  }
  return nearestFree(p);
}

export function WorldCity({ en, lang, myLangs, onExit, server, onServer, meet, note, jobStages, questionsFor, onBonusXp }: Props) {
  const me0 = useAvatar(); const look = me0.look;
  const meLayers = useMemo(() => layers(look), [look]);
  const [, redraw] = useReducer((x: number) => x + 1, 0);
  const [menu, setMenu] = useState<{ title: string; acts: { label: string; run: () => void }[] } | null>(null);
  /** 'city' | 'out' (zooming out, the city shrinks) | 'map' (the Africa overview) | 'in' (zooming back into the city) */
  const [zoom, setZoom] = useState<'city' | 'out' | 'map' | 'in'>('city');
  const stage = useRef<HTMLDivElement>(null);
  const world = useRef<HTMLDivElement>(null);
  const cam = useRef({ w: 0, h: 0, x: 0, y: 0 });
  const camReady = useRef(false);
  const keys = useRef(new Set<string>());
  const run = useRef(0);
  const mine = districtOf(lang);
  /** you start in your language's district; on a region / country server that isn't yours, in that server's district */
  const home: District = server.region && REGION_DISTRICT[server.region] !== mine && !(server.langs ?? []).includes(lang as AfricanLanguage)
    ? REGION_DISTRICT[server.region] : mine;
  const G = useRef<{ me: Walker; pose: 'stand' | 'sit'; blinkUntil: number; marker: V | null } | null>(null);
  if (!G.current) { const s = J.spawn[home]; G.current = { me: { p: [s[0], s[1]], path: [], face: 1, walking: false }, pose: 'stand', blinkUntil: 0, marker: null }; }
  const g = G.current;
  const T = (x: [string, string]) => (en ? x[0] : x[1]);

  // ── stand-in residents (step 4): everyone mixed in every district; a few start near you ──
  const people = useRef<Person[] | null>(null);
  if (!people.current) {
    const dists = Object.keys(J.districts) as District[];
    const focused = !!server.langs;
    // your friends on this server are always online in it (their slot is kept even when the count drops)
    const friendSlots = loadFriends().filter(id => serverOfResident(id) === server.id).map(id => +id.split(/[-:]/).pop()! + 1);
    const n = server.kind === 'private' ? 0 : Math.min(CAP - 1, Math.max(server.players - 1, ...friendSlots, 0));
    people.current = residentsOf(server.id, n, server.langs).map((r, i) => {
      const d = i < 4 ? home : focused && i % 3 ? districtOf(r.lang) : dists[i % dists.length];
      const at = freeNear(J.districts[d].at, i < 4 ? 3 : 6);
      return { r, w: { p: at, path: [], face: i % 2 ? 1 : -1, walking: false }, home: at, next: Date.now() + 2000 + i * 900, say: null, layers: layers(r.look) };
    });
  }
  const P = people.current;
  const [friends, setFriends] = useState<string[]>(loadFriends);
  const [profile, setProfile] = useState<Resident | null>(null);
  const [sheet, setSheet] = useState(false);
  const shared = (l: string) => myLangs.includes(l);
  const mySay = useRef<{ text: string; until: number } | null>(null);
  const greet = (p: Person) => {
    setMenu(null);
    const go = () => {
      p.w.path = []; p.w.walking = false; p.w.face = g.me.p[0] < p.w.p[0] ? -1 : 1; g.me.face = p.w.p[0] < g.me.p[0] ? -1 : 1;
      p.next = Date.now() + 6000;
      mySay.current = { text: `${en ? 'Hi' : 'Salut'} ${p.r.name}!`, until: Date.now() + 2200 };
      window.setTimeout(() => {
        p.say = shared(p.r.lang)
          ? { text: HELLO[p.r.lang as AfricanLanguage], sub: en ? `${langName(p.r.lang, en)} for hello · you both learn it!` : `bonjour en ${langName(p.r.lang, en)} · vous l'apprenez tous les deux !`, until: Date.now() + 4200 }
          : { text: `${HELLO[p.r.lang as AfricanLanguage]} …`, sub: en ? `(${langName(p.r.lang, en)})` : `(${langName(p.r.lang, en)})`, until: Date.now() + 4200 };
        sfxPop();
      }, 900);
    };
    goTo(freeNear([p.w.p[0] + (g.me.p[0] < p.w.p[0] ? -0.9 : 0.9), p.w.p[1]], 0.3), go);
  };
  const tapPerson = (p: Person) => setMenu({ title: `${flagOf(p.r.lang)} ${p.r.name}`, acts: [
    { label: en ? 'Say hello' : 'Dire bonjour', run: () => greet(p) },
    { label: en ? 'See profile' : 'Voir le profil', run: () => { setMenu(null); setProfile(p.r); } },
    { label: friends.includes(p.r.id) ? (en ? 'Remove friend' : 'Retirer des amis') : (en ? 'Add friend' : 'Ajouter en ami'),
      run: () => { setFriends(toggleFriend(p.r.id)); setMenu(null); sfxPop(); } },
  ] });
  const [picker, setPicker] = useState(false);
  const [toast, setToast] = useState<string | null>(note ?? null);
  useEffect(() => { if (!toast) return; const t = window.setTimeout(() => setToast(null), 4200); return () => window.clearTimeout(t); }, [toast]);
  useEffect(() => { if (meet) window.setTimeout(() => teleportTo(meet), 300);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);
  const teleportTo = (id: string) => {
    const p = P.find(x => x.r.id === id); if (!p) return;
    setSheet(false); setProfile(null); p.next = Date.now() + 8000; p.w.path = [];
    teleport(freeNear([p.w.p[0] + 0.9, p.w.p[1]], 0.4), () => { g.me.face = -1; p.w.face = 1; });
  };

  /** teleport (Lagos Life style): a short fade, then you are there */
  const teleport = (to: V, then?: () => void) => {
    const token = ++run.current; setMenu(null); g.pose = 'stand'; g.me.path = []; g.me.walking = false; g.marker = null;
    g.blinkUntil = Date.now() + 520; sfxPop();
    window.setTimeout(() => { if (token !== run.current) return; g.me.p = nearestFree([to[0], to[1]]); camReady.current = false; then?.(); redraw(); }, 260);
  };
  const zoomOut = () => { if (zoom !== 'city') return; setMenu(null); sfxPop(); setZoom('out'); window.setTimeout(() => setZoom('map'), 380); };
  const zoomIn = (d?: District) => {
    if (d) { g.me.p = nearestFree([...J.districts[d].at] as V); g.me.path = []; g.me.walking = false; g.pose = 'stand'; g.marker = null; camReady.current = false; }
    sfxPop(); setZoom('in'); window.setTimeout(() => setZoom('city'), 380);
  };
  const tapMap = (e: React.MouseEvent<HTMLDivElement>) => {
    const r = e.currentTarget.getBoundingClientRect();
    zoomIn(districtAt((e.clientX - r.left) / r.width, (e.clientY - r.top) / r.height));
  };
  // pinch in / mouse wheel down = zoom out to the map (step 3, "zooming out i can see ...")
  const pinch = useRef(0);
  const onTouchMove = (e: React.TouchEvent) => {
    if (e.touches.length !== 2) { pinch.current = 0; return; }
    const d = Math.hypot(e.touches[0].clientX - e.touches[1].clientX, e.touches[0].clientY - e.touches[1].clientY);
    if (!pinch.current) pinch.current = d; else if (d < pinch.current * 0.7) { pinch.current = 0; zoomOut(); }
  };
  const goTo = (to: V, then?: () => void) => {
    if (Math.hypot(to[0] - g.me.p[0], to[1] - g.me.p[1]) > 4.5) { teleport(to, then); return; }
    const token = ++run.current; setMenu(null); g.pose = 'stand';
    walkTo(g.me, to, () => { if (token === run.current) { then?.(); redraw(); } });
  };
  const districtMenu = () => setMenu({ title: en ? 'Teleport to a district' : 'Se téléporter vers un quartier', acts: (Object.keys(DISTRICT_NAME) as District[]).map(d => ({
    label: `${T(DISTRICT_NAME[d])}${d === home ? (en ? ' · your language' : ' · ta langue') : ''}`, run: () => teleport(J.districts[d].at),
  })) });
  const tapPlace = (k: string) => {
    if (k.startsWith('bench')) setMenu({ title: en ? 'Bench' : 'Banc', acts: [{ label: en ? 'Sit down' : "S'asseoir", run: () => goTo(J.places[k].at, () => { g.me.p = [...J.seats[k]] as V; g.pose = 'sit'; }) }] });
    else if (k === 'fountain') setMenu({ title: en ? 'The fountain' : 'La fontaine', acts: [{ label: en ? 'Walk to the fountain' : 'Aller à la fontaine', run: () => goTo(J.places[k].at) }] });
  };

  // ── jobs (moved here from the village 12/11): a timed test unlocks a job, timed shifts pay the area's money ──
  const money = moneyWord();
  const jobKey = lang ?? 'none';
  const [quiz, setQuiz] = useState<{ job: Job; mode: 'test' | 'shift'; qs: Q[] } | null>(null);
  const statusOf = (job: Job) => jobStatus(jobKey, job, !!jobStages[job.stage] && jobStages[job.stage] !== 'locked');
  const openQuiz = (job: Job, mode: 'test' | 'shift') => {
    const qs = draw(questionsFor(job.stage), mode === 'test' ? TEST_N : SHIFT_N);
    if (qs.length < (mode === 'test' ? TEST_PASS : 3)) { setToast(en ? 'No work here today.' : "Pas de travail ici aujourd'hui."); return; }
    setQuiz({ job, mode, qs });
  };
  const quizDone = (right: number) => {
    if (!quiz) return;
    const { job, mode, qs } = quiz; const now0 = Date.now();
    if (mode === 'test') {
      const ok = right >= Math.min(TEST_PASS, qs.length);
      updateJobs(jobKey, s => { s.tried[job.id] = now0; if (ok) s.passed[job.id] = now0; });
      if (ok) onBonusXp(15);
    } else {
      const pay = shiftPay(job, right);
      updateJobs(jobKey, s => { s.worked[job.id] = now0; s.shifts += 1; s.earned += pay; });
      if (pay) earnEgo(pay, 'job:' + job.id);
    }
  };
  const jobLine = (job: Job) => {
    const st = statusOf(job);
    return st.kind === 'locked' ? (en ? '🔒 learn more first' : "🔒 apprends d'abord")
      : st.kind === 'test' ? (en ? 'take the job test' : "passe le test d'embauche")
      : st.kind === 'work' ? (en ? `work now, up to ${Math.round(job.pay * 1.25)} ${money}` : `travaille, jusqu'à ${Math.round(job.pay * 1.25)} ${money}`)
      : `${en ? 'wait' : 'attends'} ${mmss(st.ms)}`;
  };
  const jobRun = (job: Job) => {
    const st = statusOf(job);
    if (st.kind === 'locked') { setMenu(null); setToast(en ? `Finish more of stage ${job.stage + 1} first.` : `Termine d'abord plus de l'étape ${job.stage + 1}.`); return; }
    if (st.kind === 'retry' || st.kind === 'rest') { setMenu(null); setToast(st.kind === 'rest' ? (en ? `Rest first: next shift in ${mmss(st.ms)}.` : `Repose-toi : prochain service dans ${mmss(st.ms)}.`) : (en ? `Practise, then retry in ${mmss(st.ms)}.` : `Révise, puis réessaie dans ${mmss(st.ms)}.`)); return; }
    goTo(JOB_SPOT[job.id].at, () => openQuiz(job, st.kind === 'test' ? 'test' : 'shift'));
  };
  const jobMenu = (job: Job) => setMenu({ title: `💼 ${en ? job.en : job.fr} · ${T([JOB_SPOT[job.id].en, JOB_SPOT[job.id].fr])}`, acts: [{ label: jobLine(job), run: () => jobRun(job) }] });
  const jobBoard = () => {
    setProfile(null); setSheet(false);
    if (!lang) { setToast(en ? 'Pick a language to learn first.' : "Choisis d'abord une langue."); return; }
    setMenu({ title: en ? `Jobs: earn ${money}` : `Métiers : gagne des ${money}`, acts: JOBS.map(job => ({
      label: `${en ? job.en : job.fr} (${T([JOB_SPOT[job.id].en, JOB_SPOT[job.id].fr])}): ${jobLine(job)}`, run: () => jobRun(job) })) });
  };

  const tapFloor = (e: React.PointerEvent) => {
    if (menu) { setMenu(null); return; }
    const r = world.current!.getBoundingClientRect();
    const target = nearestFree(floorAt(((e.clientX - r.left) / r.width) * 100, ((e.clientY - r.top) / r.height) * 100));
    ++run.current; g.pose = 'stand'; g.marker = target; walkTo(g.me, target, () => { g.marker = null; }); redraw();
  };
  useEffect(() => {
    const down = (e: KeyboardEvent) => { const k = e.key.toLowerCase();
      if (['arrowup', 'arrowdown', 'arrowleft', 'arrowright', 'w', 'a', 's', 'd'].includes(k)) { keys.current.add(k); e.preventDefault(); ++run.current; g.me.path = []; g.marker = null; g.pose = 'stand'; }
      if (k === 'escape') setMenu(null); };
    const up = (e: KeyboardEvent) => keys.current.delete(e.key.toLowerCase());
    window.addEventListener('keydown', down); window.addEventListener('keyup', up);
    return () => { window.removeEventListener('keydown', down); window.removeEventListener('keyup', up); };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);
  useEffect(() => {
    let last = performance.now(), raf = 0;
    const loop = (now: number) => {
      const dt = Math.min(0.05, (now - last) / 1000); last = now;
      if (!keyMove(keys.current, g.me, 2.6, dt, blocked) && !g.me.path.length) g.me.walking = false;
      stepWalker(g.me, dt, 2.6);
      const t = Date.now();
      for (const p of P) {
        if (!p.w.path.length && t > p.next) { walkTo(p.w, freeNear(p.home, 4)); p.next = t + 7000 + Math.random() * 9000; }
        stepWalker(p.w, dt, 1.4);
        if (p.say && t > p.say.until) p.say = null;
      }
      if (mySay.current && t > mySay.current.until) mySay.current = null;
      if (!camReady.current && stage.current) { camReady.current = true; cam.current.x = -1e5; cam.current.y = -1e5;
        followCam(cam.current, stage.current, world.current, scr(g.me.p), J.h / J.w, 1, kOf(stage.current.clientWidth)); }
      followCam(cam.current, stage.current, world.current, scr(g.me.p), J.h / J.w, dt, kOf(cam.current.w));
      redraw(); raf = requestAnimationFrame(loop);
    };
    raf = requestAnimationFrame(loop);
    return () => cancelAnimationFrame(raf);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const now = Date.now();
  const me = body(g.me.p, AV);
  const seatDrop = g.pose === 'sit' ? 0.28 * AV.tall * J.upPct : 0;
  const here = inDistrict(g.me.p);
  return (
    <div className="lr vr wc">
      <header className="lr-top">
        <button type="button" className="lr-back" onClick={onExit} aria-label={en ? 'Leave the world' : 'Quitter le monde'}>←</button>
        <div className="lr-title"><b>{T(DISTRICT_NAME[here])}</b><button type="button" className="wc-server" onClick={() => { setMenu(null); setProfile(null); setSheet(false); setPicker(true); }}>
          {server.flag} {T(server.name)} · {P.length + 1}/{CAP} ▾</button></div>
        <span className="wc-money"><Cowrie /> {me0.ego} <small>{moneyWord()}</small></span>
      </header>
      <div ref={stage} className={`lr-stage vr-stage wc-stage is-${zoom}${g.blinkUntil > now ? ' is-blink' : ''}`}
        onWheel={e => { if (e.deltaY > 30) zoomOut(); }} onTouchMove={onTouchMove} onTouchEnd={() => { pinch.current = 0; }}>
        <div ref={world} className="lr-world" style={{ width: `${zoomFor(cam.current.w) * kOf(cam.current.w) * 100}%`, aspectRatio: `${J.w} / ${J.h}` }}>
          <img className="lr-layer" src={`${BASE}/city.webp`} alt={en ? 'The city seen from above' : "La ville vue d'en haut"} draggable={false} />
          <div className="lr-floor" onPointerDown={tapFloor} />
          {Object.entries(J.occluders).map(([k, o]) => (
            <img key={k} className="vr-occ" src={`${BASE}/wc_${k}.webp`} alt="" draggable={false}
              style={{ left: `${o.box.x0}%`, top: `${o.box.y0}%`, width: `${o.box.x1 - o.box.x0}%`, height: `${o.box.y1 - o.box.y0}%`, zIndex: zC(o.y) }} />
          ))}
          <div className={`lr-me is-${g.pose}${g.me.walking ? ' is-walking' : ''}`}
            style={{ left: `${me.left}%`, top: `${me.top + seatDrop}%`, height: `${me.h}%`, width: `${me.wd}%`, zIndex: zC(g.me.p[1]),
              clipPath: g.pose === 'sit' ? `inset(0 0 ${((1 - AV.bottom) * 100 + 28 * AV.span)}% 0)` : undefined }}>
            <div className="lr-me-in" style={{ transform: g.me.face < 0 ? 'scaleX(-1)' : undefined }}>
              {meLayers.map(src => <img key={src} src={src} alt="" draggable={false} />)}
            </div>
          </div>
          {P.map(p => { const b = body(p.w.p, AV); const sh = shared(p.r.lang); const fr = friends.includes(p.r.id);
            return (
              <div key={p.r.id}>
                <button type="button" className={`lr-me wc-person${p.w.walking ? ' is-walking' : ''}`} aria-label={p.r.name} onClick={() => tapPerson(p)}
                  style={{ left: `${b.left}%`, top: `${b.top}%`, height: `${b.h}%`, width: `${b.wd}%`, zIndex: zC(p.w.p[1]) }}>
                  <div className="lr-me-in" style={{ transform: p.w.face < 0 ? 'scaleX(-1)' : undefined }}>
                    {p.layers.map(src => <img key={src} src={src} alt="" draggable={false} />)}
                  </div>
                </button>
                <span className={`wc-name${sh ? ' is-shared' : ''}${fr ? ' is-friend' : ''}`} style={{ left: `${b.x}%`, top: `${b.top}%` }}>
                  {fr && '★ '}{p.r.name} <i>{flagOf(p.r.lang)}</i>
                </span>
                {p.say && <span className={`wc-say${sh ? ' is-shared' : ''}`} style={{ left: `${b.x}%`, top: `${b.top}%` }}><b>{p.say.text}</b>{p.say.sub && <small>{p.say.sub}</small>}</span>}
              </div>
            ); })}
          {mySay.current && <span className="wc-say is-me" style={{ left: `${me.x}%`, top: `${me.top}%` }}><b>{mySay.current.text}</b></span>}
          <div className={`vr-tint is-${dayPart()}`} aria-hidden="true" />
          {(Object.keys(J.districts) as District[]).map(d => (
            <span key={d} className={`vr-tag wc-tag${d === home ? ' is-next' : ''}`} style={{ left: `${J.districts[d].tag[0]}%`, top: `${J.districts[d].tag[1]}%` }}
              onClick={() => teleport(J.districts[d].at)}>{T(DISTRICT_NAME[d])}</span>
          ))}
          {lang && JOBS.map(job => { const [x, y] = scr(JOB_SPOT[job.id].at); const st = statusOf(job); return (
            <span key={job.id} className={`vr-tag wc-job is-${st.kind}`} style={{ left: `${x}%`, top: `${y}%` }} onClick={() => jobMenu(job)}>💼 {en ? job.en : job.fr}</span>
          ); })}
          {g.marker && (() => { const [x, y] = scr(g.marker); return <span className="lr-marker vr-marker" style={{ left: `${x}%`, top: `${y}%` }} />; })()}
          {Object.entries(J.places).map(([k, p]) => (
            <button key={k} type="button" className="lr-spot" onClick={() => tapPlace(k)} aria-label={k}
              style={{ left: `${p.box.x0}%`, top: `${p.box.y0}%`, width: `${p.box.x1 - p.box.x0}%`, height: `${p.box.y1 - p.box.y0}%` }} />
          ))}
        </div>
        {(zoom === 'map' || zoom === 'in') && (
          <div className="wc-map" role="dialog" aria-label={en ? 'Map of Africa: tap to teleport' : "Carte de l'Afrique : touche pour te téléporter"}>
            <p className="wc-map-top"><b>{en ? 'Tap anywhere to teleport' : 'Touche un endroit pour te téléporter'}</b>
              <button type="button" className={`wc-plaza${here === 'plaza' ? ' is-me' : ''}`} onClick={() => zoomIn('plaza')}>⛲ {T(DISTRICT_NAME.plaza)}</button></p>
            <div className="wc-map-pic" onClick={tapMap}>
              <img src="/world/africa/map.webp" alt="" draggable={false} />
              {(Object.keys(REGION_AT) as District[]).map(d => (
                <span key={d} className={`wc-region${d === here ? ' is-me' : ''}${d === home ? ' is-home' : ''}`}
                  style={{ left: `${REGION_AT[d][0] * 100}%`, top: `${REGION_AT[d][1] * 100}%` }}>
                  {d === here && <i>{en ? 'You' : 'Toi'}</i>}{T(DISTRICT_NAME[d])}
                </span>
              ))}
            </div>
            <button type="button" className="wc-back" onClick={() => zoomIn()}>＋ {en ? `Back to ${T(DISTRICT_NAME[here])}` : `Retour : ${T(DISTRICT_NAME[here])}`}</button>
          </div>
        )}
        {profile && (() => { const fr = friends.includes(profile.id); const pp = P.find(x => x.r.id === profile.id)!; return (
          <div className="lr-card wc-card" role="dialog" aria-label={profile.name}>
            <div className="wc-prof">
              <div className="wc-prof-av">{pp.layers.map(src => <img key={src} src={src} alt="" draggable={false} />)}</div>
              <div>
                <h3>{profile.name}{fr && ' ★'}</h3>
                <p className={shared(profile.lang) ? 'is-shared' : ''}>{flagOf(profile.lang)} {en ? 'Learning' : 'Apprend'} <b>{langName(profile.lang, en)}</b>
                  {shared(profile.lang) && <em>{en ? ' · like you!' : ' · comme toi !'}</em>}</p>
                <p>⭐ {en ? 'Level' : 'Niveau'} {profile.level} · 🔥 {profile.streak} {en ? 'day streak' : 'jours de suite'}</p>
                <p>📍 {T(DISTRICT_NAME[inDistrict(pp.w.p)])}</p>
                <p className="wc-bio">“{T(profile.bio)}”</p>
              </div>
            </div>
            <div className="wc-row">
              <button type="button" className="lr-go" onClick={() => setFriends(toggleFriend(profile.id))}>{fr ? (en ? '✓ Friends' : '✓ Amis') : (en ? '+ Add friend' : '+ Ajouter en ami')}</button>
              <button type="button" className="lr-go" onClick={() => teleportTo(profile.id)}>{en ? 'Teleport to them' : 'Se téléporter'}</button>
              <button type="button" className="lr-go is-ghost" onClick={() => setProfile(null)}>{en ? 'Close' : 'Fermer'}</button>
            </div>
          </div>
        ); })()}
        {sheet && (
          <div className="lr-card wc-card wc-people" role="dialog" aria-label={en ? 'People' : 'Les gens'}>
            <h3>{en ? 'People on this server' : 'Les gens sur ce serveur'} <small>{P.length + 1}/{CAP}</small></h3>
            <ul>
              {[...P].sort((a, b) => +friends.includes(b.r.id) - +friends.includes(a.r.id) || +shared(b.r.lang) - +shared(a.r.lang)).map(p => (
                <li key={p.r.id} className={shared(p.r.lang) ? 'is-shared' : ''}>
                  <button type="button" className="wc-who" onClick={() => { setSheet(false); setProfile(p.r); }}>
                    <b>{friends.includes(p.r.id) && '★ '}{p.r.name}</b>
                    <span>{flagOf(p.r.lang)} {langName(p.r.lang, en)} · 🔥 {p.r.streak} · {T(DISTRICT_NAME[inDistrict(p.w.p)])}</span>
                  </button>
                  <button type="button" className="wc-tp" onClick={() => teleportTo(p.r.id)} aria-label={en ? `Teleport to ${p.r.name}` : `Se téléporter vers ${p.r.name}`}>➜</button>
                </li>
              ))}
            </ul>
            <button type="button" className="lr-go is-ghost" onClick={() => setSheet(false)}>{en ? 'Close' : 'Fermer'}</button>
          </div>
        )}
        {picker && <ServerPicker en={en} server={server} friends={friends} onClose={() => setPicker(false)}
          onJoin={(s, meetId) => { setPicker(false); onServer(s, meetId); }} />}
        {toast && <p className="wc-toast" role="status">{toast}</p>}
        {server.kind === 'private' && !P.length && !picker && (
          <p className="wc-toast is-soft">{en ? `Private server · code ${server.code}. Friends join with the code once accounts are on.` : `Serveur privé · code ${server.code}. Tes amis le rejoindront avec ce code quand les comptes seront actifs.`}</p>
        )}
        {quiz && <JobQuiz key={quiz.job.id + quiz.mode} job={quiz.job} mode={quiz.mode} qs={quiz.qs} en={en} onDone={quizDone} onClose={() => setQuiz(null)} />}
        {menu && (
          <div className="lr-menu" role="menu">
            <p className="lr-menu-title">{menu.title}</p>
            {menu.acts.map(a => <button key={a.label} type="button" onClick={a.run}><b>{a.label}</b></button>)}
          </div>
        )}
      </div>
      <div className="lr-bar">
        <button type="button" onClick={zoomOut}><b><i>🗺</i> {en ? 'Map' : 'Carte'}</b><span>{en ? 'zoom out' : 'dézoomer'}</span></button>
        <button type="button" onClick={() => { setMenu(null); setProfile(null); setSheet(true); }}><b><i>👥</i> {en ? 'People' : 'Gens'}</b><span>{friends.length} {en ? 'friends' : 'amis'}</span></button>
        <button type="button" onClick={jobBoard}><b><i>💼</i> {en ? 'Jobs' : 'Métiers'}</b><span>{money}</span></button>
        <button type="button" onClick={districtMenu}><b><i>🌍</i> {en ? 'Teleport' : 'Téléport'}</b><span>{en ? 'districts' : 'quartiers'}</span></button>
        <button type="button" onClick={() => teleport(J.districts[home].at)}><b><i>🏠</i> {en ? "Home" : "Chez moi"}</b><span>{T(DISTRICT_NAME[home])}</span></button>
      </div>
      <p className="lr-help">{en ? 'Tap the ground to walk (or arrow keys / WASD). Tap a district name to teleport there. 🗺 Map (or pinch / scroll) zooms out to all of Africa.'
        : 'Touche le sol pour marcher (ou les flèches / WASD). Touche le nom d’un quartier pour t’y téléporter. 🗺 Carte (ou pincer / molette) montre toute l’Afrique.'}</p>
    </div>
  );
}

// ── the server picker (step 5) ──────────────────────────────────────────────────────────────────────────────
type Tab = 'public' | 'region' | 'country' | 'friends' | 'private';
function ServerPicker({ en, server, friends, onClose, onJoin }: {
  en: boolean; server: ServerDef; friends: string[]; onClose: () => void; onJoin: (s: ServerDef, meet?: string) => void;
}) {
  const [tab, setTab] = useState<Tab>(server.kind === 'private' ? 'private' : server.kind);
  const [code, setCode] = useState(''); const [err, setErr] = useState('');
  const [, bump] = useReducer((x: number) => x + 1, 0);
  const T = (x: [string, string]) => (en ? x[0] : x[1]);
  const list = tab === 'public' ? publicServers() : tab === 'region' ? regionServers() : tab === 'country' ? countryServers() : tab === 'private' ? privateServers() : [];
  const friendRows = friends.map(id => {
    const sv = serverById(serverOfResident(id));
    const people = residentsOf(sv.id, Math.max(0, Math.min(sv.players, CAP) - 1), sv.langs);
    const r = people.find(p => p.id === id) ?? residentsOf(sv.id, 40, sv.langs).find(p => p.id === id);
    return r ? { r, sv } : null;
  }).filter((x): x is { r: Resident; sv: ServerDef } => !!x);
  const row = (s: ServerDef) => {
    const here = s.id === server.id, full = s.kind !== 'private' && s.players >= CAP && !here;
    return (
      <li key={s.id} className={here ? 'is-here' : full ? 'is-full' : ''}>
        <span className="wc-who"><b>{s.flag} {T(s.name)}</b>
          <span>{s.langs ? s.langs.map(l => langName(l, en)).join(', ') : (en ? 'everyone mixed' : 'tout le monde')}{s.code ? ` · ${en ? 'code' : 'code'} ${s.code}` : ''}</span></span>
        <span className="wc-count"><i style={{ width: `${(Math.min(s.kind === 'private' ? 1 : s.players, CAP) / CAP) * 100}%` }} />{s.kind === 'private' ? 1 : s.players}/{CAP}</span>
        <button type="button" className="wc-join" disabled={here || full} onClick={() => onJoin(s)}>
          {here ? (en ? 'Here' : 'Ici') : full ? (en ? 'Full' : 'Plein') : (en ? 'Join' : 'Rejoindre')}</button>
      </li>
    );
  };
  const TABS: [Tab, string, string][] = [['public', 'Random', 'Au hasard'], ['region', 'Regions', 'Régions'], ['country', 'Countries', 'Pays'],
    ['friends', 'Friends', 'Amis'], ['private', 'Private', 'Privé']];
  return (
    <div className="lr-card wc-card wc-people wc-servers" role="dialog" aria-label={en ? 'Servers' : 'Serveurs'}>
      <h3>{en ? 'Servers' : 'Serveurs'} <small>{en ? 'every server is a copy of Africa City' : "chaque serveur est une copie de Ville Afrique"}</small></h3>
      <button type="button" className="lr-go" onClick={() => onJoin(quickJoin(server.id))}>🎲 {en ? 'Quick join' : 'Rejoindre au hasard'}</button>
      <div className="wc-tabs" role="tablist">
        {TABS.map(([k, e, f]) => <button key={k} type="button" role="tab" aria-selected={tab === k} className={tab === k ? 'is-on' : ''} onClick={() => setTab(k)}>{en ? e : f}</button>)}
      </div>
      {tab === 'friends' ? (
        <ul>
          {!friendRows.length && <li className="wc-empty">{en ? 'No friends yet. Tap a person, then Add friend.' : "Pas encore d'amis. Touche une personne, puis Ajouter en ami."}</li>}
          {friendRows.map(({ r, sv }) => (
            <li key={r.id}>
              <span className="wc-who"><b>★ {r.name}</b><span>{flagOf(r.lang)} {langName(r.lang, en)} · {sv.flag} {T(sv.name)}{sv.id === server.id ? (en ? ' · here' : ' · ici') : ''}</span></span>
              <button type="button" className="wc-join" onClick={() => onJoin(sv, r.id)}>{sv.id === server.id ? (en ? 'Go to' : 'Aller') : (en ? 'Join them' : 'Les rejoindre')}</button>
            </li>
          ))}
        </ul>
      ) : (
        <ul>
          {tab === 'private' && (
            <li className="wc-private">
              <button type="button" className="lr-go" onClick={() => { makePrivate(en); bump(); }}>＋ {en ? 'Make a private server' : 'Créer un serveur privé'}</button>
              <form onSubmit={e => { e.preventDefault(); const s = findByCode(code); if (s) onJoin(s); else setErr(en ? 'No server with that code.' : 'Aucun serveur avec ce code.'); }}>
                <input value={code} onChange={e => { setCode(e.target.value.toUpperCase()); setErr(''); }} maxLength={6} placeholder={en ? 'Code' : 'Code'} aria-label={en ? 'Server code' : 'Code du serveur'} />
                <button type="submit" className="wc-join" disabled={code.length < 6}>{en ? 'Join' : 'Rejoindre'}</button>
              </form>
              {err && <small className="wc-err">{err}</small>}
            </li>
          )}
          {list.map(row)}
        </ul>
      )}
      <button type="button" className="lr-go is-ghost" onClick={onClose}>{en ? 'Close' : 'Fermer'}</button>
    </div>
  );
}
