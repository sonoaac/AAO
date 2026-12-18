// Language checks for the talking-guide lessons (user 12/07, Igbo first):
//   1 error check        duplicate / look-alike options, answer missing from options, spelling consistency,
//                        a word's OTHER meaning offered as a wrong option (IGBO_ALSO: ndewo = hello, also thanks)
//   2 repeat check       the same question twice in a lesson, whole lessons copied, one answer reused for different prompts
//   3 interactive check  every wrong option can be explained ("you picked X: X means …")
//   4 singularity check  every Igbo answer / option breaks down word by word (each word in src/data/igboWords.ts)
//   5 vocal check        every word has a say-it guide for the 🔊 button
// Run: npm run check:language      (exit code 1 on errors; warnings are listed but don't fail)
// Skill: ClaudeShared/skills/afroslang-language-checks/SKILL.md
import { igboLessons } from '../src/data/lessons/igbo';
import { yorubaLessons } from '../src/data/lessons/yoruba';
import { hausaLessons } from '../src/data/lessons/hausa';
import { swahiliLessons } from '../src/data/lessons/swahili';
import { zuluLessons } from '../src/data/lessons/zulu';
import { twiLessons } from '../src/data/lessons/twi';
import { lingalaLessons } from '../src/data/lessons/lingala';
import { shonaLessons } from '../src/data/lessons/shona';
import { chichewaLessons } from '../src/data/lessons/chichewa';
import { wolofLessons } from '../src/data/lessons/wolof';
import { somaliLessons } from '../src/data/lessons/somali';
import { mooreLessons } from '../src/data/lessons/moore';
import { amharicLessons } from '../src/data/lessons/amharic';
import { wordsOf, type LangWords } from '../src/data/langWords';
import { normalizeAnswer } from '../src/utils/answerCheck';
import type { Exercise } from '../src/types';

// languages with a full course + word list (12/11: Yoruba joins; only its NEW course lessons are checked)
const COURSES: [string, { id: string; exercises: Exercise[] }[]][] = [
  ['igbo', igboLessons],
  ['yoruba', (yorubaLessons as { id: string; exercises: Exercise[] }[]).filter(l => /^yo-(lesson-\d|s1[bc]-|k\d)/.test(l.id))],
  ['hausa', (hausaLessons as { id: string; exercises: Exercise[] }[]).filter(l => /^ha-(lesson-\d|s1[bc]-|k\d)/.test(l.id))],
  ['swahili', (swahiliLessons as { id: string; exercises: Exercise[] }[]).filter(l => /^sw-(lesson-\d|s1[bc]-|k\d)/.test(l.id))],
  ['zulu', (zuluLessons as { id: string; exercises: Exercise[] }[]).filter(l => /^zu-(lesson-\d|s1[bc]-|k\d)/.test(l.id))],
  ['twi', (twiLessons as { id: string; exercises: Exercise[] }[]).filter(l => /^tw-(lesson-\d|s1[bc]-|k\d)/.test(l.id))],
  ['lingala', (lingalaLessons as { id: string; exercises: Exercise[] }[]).filter(l => /^ln-(lesson-\d|s1[bc]-|k\d)/.test(l.id))],
  ['shona', (shonaLessons as { id: string; exercises: Exercise[] }[]).filter(l => /^sn-(lesson-\d|s1[bc]-|k\d)/.test(l.id))],
  ['chichewa', (chichewaLessons as { id: string; exercises: Exercise[] }[]).filter(l => /^ny-(lesson-\d|s1[bc]-|k\d)/.test(l.id))],
  ['wolof', (wolofLessons as { id: string; exercises: Exercise[] }[]).filter(l => /^wo-(lesson-\d|s1[bc]-|k\d)/.test(l.id))],
  ['somali', (somaliLessons as { id: string; exercises: Exercise[] }[]).filter(l => /^so-(lesson-\d|s1[bc]-|k\d)/.test(l.id))],
  ['moore', (mooreLessons as { id: string; exercises: Exercise[] }[]).filter(l => /^mo-(lesson-\d|s1[bc]-|k\d)/.test(l.id))],
  ['amharic', (amharicLessons as { id: string; exercises: Exercise[] }[]).filter(l => /^am-(lesson-\d|s1[bc]-|k\d)/.test(l.id))],
];
type Level = 'ERROR' | 'WARN';
const found: { level: Level; check: string; where: string; msg: string }[] = [];
const add = (level: Level, check: string, where: string, msg: string) => found.push({ level, check, where, msg });

for (const [lang, LESSONS] of COURSES) {
  const W = wordsOf(lang) as LangWords;
  const breakdown = W.breakdown;
  const isIgbo = (t: string) => !!breakdown(t, true) || W.letters.test(t);
  const quizzed = (ex: Exercise) => !ex.about;

  // 1 error check
  for (const lesson of LESSONS) {
    for (const ex of lesson.exercises.filter(quizzed)) {
      const where = `${lesson.id} / ${ex.id}`;
      const opts = ex.options ?? [];
      if (opts.length) {
        const norm = opts.map(o => normalizeAnswer(o));
        norm.forEach((n, i) => {
          const j = norm.indexOf(n);
          if (j !== i && !/dotted/i.test(ex.question) && !(W.words[W.key(opts[i])] && W.words[W.key(opts[j])])) add('ERROR', 'error', where, `options "${opts[j]}" and "${opts[i]}" look the same once dots/tones are removed`);
        });
        if (!opts.includes(ex.correctAnswer)) add('ERROR', 'error', where, `answer "${ex.correctAnswer}" is not one of the options`);
        if (ex.optionsFr && ex.correctAnswerFr && !ex.optionsFr.includes(ex.correctAnswerFr)) add('ERROR', 'error', where, 'French answer is not one of the French options');
      }
      if (lang === 'igbo' && /\bkedu\b/i.test(`${ex.question} ${ex.correctAnswer} ${opts.join(' ')}`)) add('ERROR', 'error', where, 'write "Kedụ" (dictionary spelling), not "Kedu"');
      if (lang === 'igbo' && /\bAna m\b/.test(`${ex.correctAnswer} ${opts.join(' ')}`)) add('WARN', 'error', where, 'standard spelling is "A na m"');
    }
  }

  // 1b words with more than one meaning: the other meaning must never be a WRONG option
  const en = (t: string) => t.toLowerCase().replace(/[’`]/g, "'").replace(/[?!.,…"“”«»]/g, '').replace(/\s+/g, ' ').trim();
  const ig = (t: string) => normalizeAnswer(t);
  const alsoKeys = Object.keys(W.also);
  for (const lesson of LESSONS) {
    for (const ex of lesson.exercises.filter(quizzed)) {
      if (!ex.options?.length) continue;
      const where = `${lesson.id} / ${ex.id}`;
      const said = ig([ex.question, ex.talk?.line, ex.scene?.line, ex.place?.line, ex.act?.line].filter(Boolean).join(' '));
      const pairs: [string[], string | undefined][] = [[ex.options, ex.correctAnswer], [ex.optionsFr ?? [], ex.correctAnswerFr]];
      // A: an Igbo word is asked about, the answers are meanings
      if (/tones?|tonal|ton/i.test(ex.question)) continue;   // tone drills: the tone marks pick the meaning
      if (!isIgbo(ex.correctAnswer)) {
        for (const k of alsoKeys.filter(k => ` ${said} `.includes(` ${ig(k)} `))) {
          for (const [opts, right] of pairs) for (const o of opts) {
            if (o !== right && W.also[k].also.includes(en(o))) add('ERROR', 'error', where, `"${o}" is a wrong option, but ${k} also means that (${W.also[k].note})`);
          }
        }
      } else {
        // B: a meaning is asked for, the answers are Igbo words
        const prompt = en(ex.question.match(/["“«]\s*([^"”»]+?)\s*["”»]/)?.[1] ?? '');
        for (const o of ex.options) {
          const k = alsoKeys.find(k => ig(k) === ig(o));
          if (!k || o === ex.correctAnswer || !prompt) continue;
          if ([W.also[k].main, ...W.also[k].also].includes(prompt)) add('ERROR', 'error', where, `"${o}" is a wrong option for "${prompt}", but ${k} can mean that too (${W.also[k].note})`);
        }
      }
    }
  }

  // 2 repeat check
  const lessonKeys = new Map<string, string>();
  for (const lesson of LESSONS) {
    const ex = lesson.exercises.filter(quizzed);
    const key = ex.map(e => `${e.type}|${e.question}`).join('\n');
    if (lessonKeys.has(key)) add('ERROR', 'repeat', lesson.id, `same questions as ${lessonKeys.get(key)}`);
    lessonKeys.set(key, lesson.id);
    const seen = new Map<string, string>();
    for (const e of ex) {
      const k = `${e.type}|${lang !== 'igbo' ? W.key(e.question) : normalizeAnswer(e.question)}|${e.scene?.line ?? ""}${e.place?.line ?? ""}`;
      if (seen.has(k)) add('ERROR', 'repeat', `${lesson.id} / ${e.id}`, `asks the same as ${seen.get(k)}`);
      seen.set(k, e.id);
    }
  }
  const byAnswer = new Map<string, Set<string>>();
  for (const lesson of LESSONS) for (const e of lesson.exercises.filter(quizzed)) {
    if (!isIgbo(e.correctAnswer)) continue;
    const prompt = (e.question.match(/["“]([^"”]+)["”]/)?.[1] ?? e.question).toLowerCase();
    const k = normalizeAnswer(e.correctAnswer);
    byAnswer.set(k, (byAnswer.get(k) ?? new Set()).add(prompt));
  }
  for (const [ans, prompts] of byAnswer) {
    if (prompts.size > 1) add('WARN', 'repeat', ans, `one answer for different prompts: ${[...prompts].join(' | ')} (fine only if the word really covers both)`);
  }

  // 3 interactive check + 4 singularity check
  // act-scene lines (12/14): checked for these languages so far; the others still miss ~100 words (notes/act-line-words.md)
  const ACT_LINE_LANGS = new Set<string>(['lingala', 'somali', 'moore', 'amharic']);
  const missing = new Map<string, string>();
  for (const lesson of LESSONS) for (const e of lesson.exercises.filter(quizzed)) {
    const where = `${lesson.id} / ${e.id}`;
    for (const o of e.options ?? []) {
      if (o === e.correctAnswer) continue;
      const ok = isIgbo(o) ? !!breakdown(o, true) || !!W.phrases[o.toLowerCase()] : !!W.forEnglish(o) || !!e.explain;
      if (!ok) add('WARN', 'interactive', where, `the guide can't explain a pick of "${o}"`);
    }
    // what the characters say in a story step / picture scene must break down too (the 🔊 and word cards use it)
    const lines = [e.scene?.line, e.talk?.line, e.place?.line, ACT_LINE_LANGS.has(lang) ? (e as { act?: { line?: string } }).act?.line : undefined].filter((l): l is string => !!l);
    for (const t of [e.correctAnswer, ...(e.options ?? []), ...lines]) {
      if (!(isIgbo(t) || lines.includes(t)) || breakdown(t, true)) continue;
      for (const w of t.toLowerCase().replace(/[?!.…,"።፣፤፧]/g, '').split(/\s+/).filter(Boolean)) {
        if (!W.words[w]) missing.set(w, where);
      }
    }
  }
  for (const [w, where] of missing) add('ERROR', 'singularity', `${lang}: ${where}`, `"${w}" is not in the word list (no word-by-word breakdown)`);

  // 5 vocal check
  for (const [w, e] of Object.entries(W.words)) {
    if (!e.say.trim()) add('ERROR', 'vocal', w, 'no say-it guide');
    if (!e.mean.trim() || !e.meanFr.trim()) add('ERROR', 'vocal', w, 'meaning missing (EN or FR)');
  }

}

const order = ['error', 'repeat', 'interactive', 'singularity', 'vocal'];
for (const c of order) {
  const list = found.filter(f => f.check === c);
  console.log(`\n${c.toUpperCase()} CHECK: ${list.length ? `${list.length} finding(s)` : 'OK'}`);
  for (const f of list) console.log(`  ${f.level === 'ERROR' ? '✗' : '!'} ${f.where}: ${f.msg}`);
}
const errors = found.filter(f => f.level === 'ERROR').length;
console.log(`\n${errors} error(s), ${found.length - errors} warning(s). Native review still needed for meanings and tones.`);
process.exit(errors ? 1 : 0);
