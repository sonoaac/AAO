// Recap taps (12/17 user: "30 %+ tap it in the scene", "starting as early as section 1 lesson 1"; then "more scenes,
// not the repeating door / lamp only").
// The second half of a lesson gets "do it in the scene" steps until the lesson is at least 30 % taps:
//   - an act / room / road step the learner already did in an EARLIER lesson, copied as it was (spaced review), and
//   - "find it" / "what time is it?" scenes (sceneFind.ts) built from words an earlier lesson (or this lesson's first
//     half) already taught. Nothing new is written in the language.
// Variety first: at most two steps of one scene kind per lesson (counting the lesson's own), the kinds the lesson has
// least of come first, and a lesson whose taps are all one kind gets one step of another kind even when it has enough.
// They replace "(Review)" filler repeats first, so a lesson only grows when it has none. Unscored (isEnriched).
import type { Exercise, Lesson } from '../../types';
import type { EnrichedExercise } from './lessonUtils';
import { VISUAL_LANGS } from './lessonUtils';
import { FIND_THINGS, TIMES, findLabel, thingWords, timeWords, type FindStep } from './sceneFind';

export const isTap = (e: EnrichedExercise) => !!(e.act || e.scene || e.place || e.find || e.type === 'live-task');
const TARGET = 0.3;
const PER_KIND = 2;

/** the scene a tap step happens in: room, road, ball, obi, food, kitchen, shop, cloth, school, body, find, time, live */
export const sceneKind = (e: EnrichedExercise) =>
  e.find ? e.find.kind : e.scene ? 'room' : e.place ? e.place.kind : e.act ? e.act.scene : e.type === 'live-task' ? 'live' : '';

const WHO: FindStep['who'][] = ['woman', 'ugo', 'elder'];
const has = (text: string, word: string) =>
  new RegExp(`(^|[^\\p{L}\\p{M}])${word.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}($|[^\\p{L}\\p{M}])`, 'iu').test(text);

function findSteps(lang: string, taught: string, seed: number): EnrichedExercise[] {
  const out: EnrichedExercise[] = [];
  const words = thingWords(lang);
  const known = Object.entries(FIND_THINGS).filter(([k]) => words[k] && has(taught, words[k])).map(([k, t]) => [k, { ...t, word: words[k] }] as const);
  known.forEach(([key, t], n) => {
    const group = Object.keys(FIND_THINGS).filter(k => k !== key && words[k] && FIND_THINGS[k].group === t.group);
    if (group.length < 3) group.push(...Object.keys(words).filter(k => k !== key && !group.includes(k)));
    const others = group.sort((a, b) => ((seed + a.length * 7 + n) % 5) - ((seed + b.length * 7 + n) % 5)).slice(0, 3);
    const choices = [key, ...others].sort((a, b) => ((seed + a.charCodeAt(0) * 3) % 11) - ((seed + b.charCodeAt(0) * 3) % 11));
    out.push(mk(`find-${key}`, { kind: 'find', line: cap(t.word), who: WHO[(seed + n) % 3], choices, bg: t.group }, findLabel('find', key, true), findLabel('find', key, false),
      'Someone names a thing. Tap it.', 'Quelqu’un nomme une chose. Touche-la.', `"${t.word}" = ${t.en.toLowerCase()}.`, `« ${t.word} » = ${t.fr.toLowerCase()}.`));
  });
  return out;
}

function timeSteps(lang: string, taught: string, seed: number): EnrichedExercise[] {
  const words = timeWords(lang);
  return Object.entries(TIMES).filter(([key]) => words[key] && has(taught, words[key])).map(([key, t], n) =>
    mk(`time-${key}`, { kind: 'time', line: words[key], who: WHO[(seed + n + 1) % 3], choices: ['morning', 'afternoon', 'evening', 'night'], words },
      t.en, t.fr, 'Someone greets you. What time of day is it? Tap it.', 'On te salue. Quel moment de la journée ? Touche-le.',
      `"${words[key]}" is said in the ${t.en.toLowerCase()}.`, `« ${words[key]} » se dit le ${t.fr.toLowerCase()}.`));
}

const cap = (w: string) => w[0].toUpperCase() + w.slice(1);
function mk(id: string, find: FindStep, en: string, fr: string, q: string, qFr: string, explain: string, explainFr: string): EnrichedExercise {
  return { id: `recap-${id}`, type: 'multiple-choice', question: q, questionFr: qFr, correctAnswer: en, correctAnswerFr: fr, explain, explainFr, find, isEnriched: true, recap: true } as EnrichedExercise;
}

export function recapTaps(languageId: string, lessonId: string, allLessons: Lesson[], queue: EnrichedExercise[], extraTaps: number, seed: number): EnrichedExercise[] {
  if (!VISUAL_LANGS.has(languageId)) return [];
  const at = allLessons.findIndex(l => l.id === lessonId);
  if (at < 0) return [];
  const steps = queue.filter(e => e.type !== 'cultural-card');
  const n = steps.length + extraTaps;
  const tap = steps.filter(isTap).length + extraTaps;
  let need = Math.min(8, Math.max(0, Math.ceil((TARGET * n - tap) / (1 - TARGET))));
  const count: Record<string, number> = {};
  steps.filter(isTap).forEach(e => { const k = sceneKind(e); count[k] = (count[k] ?? 0) + 1; });
  const oneKind = Object.keys(count).filter(k => k !== 'live').length <= 1;
  if (!need && oneKind) need = 1;                    // enough taps but all in one scene: add one of another kind
  if (!need) return [];

  // candidates by kind: copies from earlier lessons (nearest first), find + time scenes from taught words
  const seen = new Set(steps.map(e => e.act?.line ?? e.scene?.line ?? e.place?.line).filter(Boolean));
  const byKind: Record<string, EnrichedExercise[]> = {};
  const add = (e: EnrichedExercise) => { const k = sceneKind(e); (byKind[k] ??= []).push(e); };
  for (let i = at - 1; i >= 0; i--) {
    const taps = allLessons[i].exercises.filter((e: Exercise) => (e.act || e.scene || e.place) && !e.about);
    taps.map((e, k) => ({ e, r: (seed * 7 + k * 13 + i) % 17 })).sort((a, b) => a.r - b.r).forEach(({ e }) => {
      const line = e.act?.line ?? e.scene?.line ?? e.place?.line;
      if (!line || seen.has(line)) return;
      seen.add(line);
      add({ ...e, id: `recap-${e.id}`, isEnriched: true, recap: true });
    });
  }
  const taught = [...allLessons.slice(0, at).flatMap(l => l.exercises), ...steps.slice(0, Math.floor(steps.length / 2))]
    .map(e => [e.question, e.correctAnswer, ...(e.options ?? []), e.talk?.line, e.act?.line, e.scene?.line, e.place?.line].join(' ')).join('\n');
  [...findSteps(languageId, taught, seed), ...timeSteps(languageId, taught, seed)].forEach(add);

  // pick round-robin: the kind with the fewest steps in this lesson first (new kinds before the ones it already has)
  const out: EnrichedExercise[] = [];
  const cap = (k: string) => (count[k] ?? 0) < PER_KIND;
  for (let round = 0; out.length < need && round < 2; round++) {
    let progress = true;
    while (out.length < need && progress) {
      progress = false;
      const kinds = Object.keys(byKind).filter(k => byKind[k].length && (round > 0 || cap(k)))
        .sort((a, b) => (count[a] ?? 0) - (count[b] ?? 0) || ((seed + a.length) % 3) - ((seed + b.length) % 3));
      for (const k of kinds) {
        if (out.length >= need) break;
        if (round === 0 && !cap(k)) continue;
        out.push(byKind[k].shift()!);
        count[k] = (count[k] ?? 0) + 1;
        progress = true;
      }
    }
  }
  return out;
}

/** Put the recaps into the second half: over "(Review)" fillers first, then spread over the second half. */
export function placeRecaps(q: EnrichedExercise[], recaps: EnrichedExercise[], seed: number) {
  const half = Math.floor(q.length / 2);
  recaps.forEach((r, n) => {
    const filler = q.findIndex((e, i) => i >= half && /\(Review\)\s*$/.test(e.question ?? '') && !isTap(e));
    if (filler >= 0) { q[filler] = r; return; }
    const span = Math.max(1, q.length - half);
    q.splice(half + 1 + ((seed + n * Math.ceil(span / Math.max(1, recaps.length))) % span), 0, r);
  });
}
