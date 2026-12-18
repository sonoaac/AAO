import { getStagesForLanguage, loadAllLanguages } from '../src/data/lessons/index';
import { buildEnrichedQueue } from '../src/features/lessons/lessonUtils';
import { recapTaps, placeRecaps, isTap } from '../src/features/lessons/lessonRecap';
await loadAllLanguages();                 // lessons load per language since 12/18
const course = getStagesForLanguage('igbo' as any).flatMap(s => s.lessons);
const rows: string[] = []; let L30 = 0, L50 = 0, sT = 0, sV = 0, sN = 0, grew = 0; const low: string[] = [];
for (const l of course as any[]) {
  const seed = [...l.id].reduce((h: number, c: string) => (Math.imul(31, h) + c.charCodeAt(0)) | 0, 0);
  const q = buildEnrichedQueue(l.exercises, 'igbo', [], l.type, Math.abs(seed), 'Friend', l.title, l.about ?? []).filter(e => e.type !== 'cultural-card');
  const before = q.length;
  const live = 1;                                  // every Igbo lesson gets at least one live bonus step (LessonScreen)
  placeRecaps(q, recapTaps('igbo', l.id, course, q, live, Math.abs(seed)), Math.abs(seed));
  const n = q.length + live, tap = q.filter(isTap).length + live, vis = tap + q.filter(e => e.talk).length;
  sT += tap; sV += vis; sN += n; if (q.length > before) grew += q.length - before;
  if (tap / n >= 0.3) L30++; else low.push(`${l.id} tap ${Math.round(tap / n * 100)}%`);
  if (vis / n >= 0.5) L50++; else low.push(`${l.id} visual ${Math.round(vis / n * 100)}%`);
  rows.push(`${l.id.padEnd(12)} tap ${String(Math.round(tap / n * 100)).padStart(3)}%  visual ${String(Math.round(vis / n * 100)).padStart(3)}%  (${n} steps, was ${before + live})`);
}
console.log(rows.slice(0, 9).join('\n'));
console.log(`ALL ${course.length}: tap ${Math.round(sT / sN * 100)}%, visual ${Math.round(sV / sN * 100)}% | tap>=30%: ${L30}, visual>=50%: ${L50} | steps added in all: ${grew}`);
console.log('BELOW:', low.join(' · '));
