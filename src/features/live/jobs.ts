// Jobs in the gaming WORLD (user 12/10: "get rich because a certain job only allows you passing tests, theres timer so
// cheating is not possible"; 12/11: jobs live in the World city only, not in the learning village). Seven jobs, one per
// course stage of the language you learn; each has a workplace in Africa City (WorldCity JOB_SPOT). You unlock a job by
// passing a TIMED test drawn from that stage; then you work timed shifts that pay in the area's money (one wallet,
// moneyWord()). The timer is the anti-cheat: 8 s a question, and leaving the tab counts as running out of time.
// Offline for now: the online version moves the questions + scoring to the server (notes/online-plan.md §5).
import type { Exercise, Stage } from '../../types';

export interface Job {
  id: string;
  stage: number;            // the course stage its test comes from
  en: string; fr: string;
  pay: number;              // money for a perfect shift
}

export const JOBS: Job[] = [
  { id: 'guide', stage: 0, en: 'Plaza guide', fr: 'Guide de la place', pay: 12 },
  { id: 'messenger', stage: 1, en: 'Messenger', fr: 'Coursier(ère)', pay: 16 },
  { id: 'school', stage: 2, en: "Library helper", fr: 'Aide à la bibliothèque', pay: 20 },
  { id: 'shop', stage: 3, en: 'Shop hand', fr: 'Vendeur(se)', pay: 25 },
  { id: 'trader', stage: 4, en: 'Market trader', fr: 'Marchand(e)', pay: 32 },
  { id: 'cook', stage: 5, en: 'Café cook', fr: 'Cuisinier(ère) du café', pay: 38 },
  { id: 'drummer', stage: 6, en: 'Music-shop drummer', fr: 'Batteur du magasin de musique', pay: 45 },
];

export const TEST_N = 10, TEST_PASS = 8, SHIFT_N = 6, SECONDS = 8;
export const RETRY_MS = 2 * 60_000;          // after a failed test
export const SHIFT_MS = 10 * 60_000;         // between two shifts of the same job

export interface Q { q: string; options: string[]; right: string; secs: number }
/** 8 s for a short question, a little more for long ones (reading time, not lookup time), at most 14 s */
export const secsFor = (q: string, opts: string[]) => Math.min(14, SECONDS + Math.max(0, Math.ceil((q.length + opts.join('').length - 90) / 35)));

/** timed questions from a stage: plain multiple-choice steps of its lessons (no story / scene steps), no repeats */
export function poolFor(stage: Stage | undefined, en: boolean): Q[] {
  if (!stage) return [];
  const seen = new Set<string>(); const out: Q[] = [];
  for (const ex of stage.lessons.flatMap(l => l.exercises as Exercise[])) {
    if (ex.type !== 'multiple-choice' || ex.talk || ex.scene || ex.place || ex.act || ex.about || !ex.options || ex.options.length < 3) continue;
    const ix = ex.options.indexOf(ex.correctAnswer); if (ix < 0) continue;
    const frOk = !en && ex.optionsFr && ex.optionsFr.length === ex.options.length;
    const q = (en ? ex.question : ex.questionFr || ex.question).replace(/\s*\(Review\)\s*$/i, '');
    const key = q + '|' + ex.correctAnswer; if (seen.has(key)) continue; seen.add(key);
    const options = frOk ? ex.optionsFr! : ex.options;
    out.push({ q, options, right: frOk ? ex.optionsFr![ix] : ex.correctAnswer, secs: secsFor(q, options) });
  }
  return out;
}
export function draw(pool: Q[], n: number): Q[] {
  const a = [...pool].sort(() => Math.random() - 0.5).slice(0, n);
  return a.map(x => ({ ...x, options: [...x.options].sort(() => Math.random() - 0.5) }));
}

// ── saved: which tests you passed, when you last tried / worked ───────────────
export interface JobSave { passed: Record<string, number>; tried: Record<string, number>; worked: Record<string, number>; shifts: number; earned: number }
const KEY = (lang: string) => `afroslang_jobs_${lang}`;
export function loadJobs(lang: string): JobSave {
  try { return { passed: {}, tried: {}, worked: {}, shifts: 0, earned: 0, ...JSON.parse(localStorage.getItem(KEY(lang)) || '{}') }; }
  catch { return { passed: {}, tried: {}, worked: {}, shifts: 0, earned: 0 }; }
}
export function updateJobs(lang: string, fn: (s: JobSave) => void) { const s = loadJobs(lang); fn(s); localStorage.setItem(KEY(lang), JSON.stringify(s)); return s; }

export type JobStatus = { kind: 'locked' } | { kind: 'test' } | { kind: 'retry'; ms: number } | { kind: 'work' } | { kind: 'rest'; ms: number };
export function jobStatus(lang: string, job: Job, stageOpen: boolean, now = Date.now()): JobStatus {
  const s = loadJobs(lang);
  if (!stageOpen) return { kind: 'locked' };
  if (!s.passed[job.id]) {
    const left = (s.tried[job.id] ?? 0) + RETRY_MS - now;
    return left > 0 ? { kind: 'retry', ms: left } : { kind: 'test' };
  }
  const left = (s.worked[job.id] ?? 0) + SHIFT_MS - now;
  return left > 0 ? { kind: 'rest', ms: left } : { kind: 'work' };
}
export const mmss = (ms: number) => { const t = Math.ceil(ms / 1000); return `${Math.floor(t / 60)}:${String(t % 60).padStart(2, '0')}`; };
/** shift pay: share of right answers, +25% for a perfect shift */
export const shiftPay = (job: Job, right: number) => Math.round(job.pay * (right / SHIFT_N) * (right === SHIFT_N ? 1.25 : 1));
