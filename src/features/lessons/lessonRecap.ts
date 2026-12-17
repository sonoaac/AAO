// Recap taps (12/17 user: "30 %+ tap it in the scene", "starting as early as section 1 lesson 1").
// An act / room / road step the learner already did in an EARLIER lesson comes back in the second half of this one, until
// the lesson is at least 30 % tap-it-in-the-scene. Nothing new is written in the language: the step is copied as it was
// (spaced review). Recent lessons first. They replace the "(Review)" filler repeats first, so the lesson only grows
// when it has none. Unscored (isEnriched), like the live bonus steps.
import type { Lesson } from '../../types';
import type { EnrichedExercise } from './lessonUtils';
import { VISUAL_LANGS } from './lessonUtils';

export const isTap = (e: EnrichedExercise) => !!(e.act || e.scene || e.place || e.type === 'live-task');
const TARGET = 0.3;

export function recapTaps(languageId: string, lessonId: string, allLessons: Lesson[], queue: EnrichedExercise[], extraTaps: number, seed: number): EnrichedExercise[] {
  if (!VISUAL_LANGS.has(languageId)) return [];
  const at = allLessons.findIndex(l => l.id === lessonId);
  if (at <= 0) return [];
  const steps = queue.filter(e => e.type !== 'cultural-card');
  const n = steps.length + extraTaps;
  const tap = steps.filter(isTap).length + extraTaps;
  const need = Math.min(8, Math.max(0, Math.ceil((TARGET * n - tap) / (1 - TARGET))));
  if (!need) return [];
  const seen = new Set(steps.map(e => e.act?.line ?? e.scene?.line ?? e.place?.line).filter(Boolean));
  const out: EnrichedExercise[] = [];
  // walk back through the earlier lessons, nearest first; within a lesson take its tap steps in a seeded order
  for (let i = at - 1; i >= 0 && out.length < need; i--) {
    const taps = allLessons[i].exercises.filter(e => (e.act || e.scene || e.place) && !e.about);
    const order = taps.map((e, k) => ({ e, r: (seed * 7 + k * 13 + i) % 17 })).sort((a, b) => a.r - b.r).map(x => x.e);
    for (const e of order) {
      const line = e.act?.line ?? e.scene?.line ?? e.place?.line;
      if (!line || seen.has(line)) continue;
      seen.add(line);
      out.push({ ...e, id: `recap-${e.id}`, isEnriched: true, recap: true });
      // at most 2 from one lesson, so the recap mixes; the first lessons have so few taps that they give all they have
      if (out.length >= need || (at > 6 && out.filter(x => x.id.includes(allLessons[i].id)).length >= 2)) break;
    }
  }
  return out;
}

/** Put the recaps into the second half: over "(Review)" fillers first, then at seeded spots after the middle. */
export function placeRecaps(q: EnrichedExercise[], recaps: EnrichedExercise[], seed: number) {
  const half = Math.floor(q.length / 2);
  for (const r of recaps) {
    const filler = q.findIndex((e, i) => i >= half && /\(Review\)\s*$/.test(e.question ?? '') && !isTap(e));
    if (filler >= 0) { q[filler] = r; continue; }
    const span = Math.max(1, q.length - half);
    q.splice(half + 1 + ((seed + q.length * 3) % span), 0, r);
  }
}
