// Village-path casts for every language with a world (12/15, user: the other languages miss Igbo's village path,
// "Ugo in section 1 ... unique names, style to each language"; "dictionaries ... relying on AI only is forbidden").
// Run: npx tsx scripts/build-casts.ts  -> src/features/game/langCasts.json
//
// Nothing new is written in the target language here. Every stop takes what its own lesson already teaches:
//   host  = the character who speaks most in that lesson (talk.who / act.npc); slot 5 = the chest (revision),
//           slot 7 = the elder (the section test), like Igbo.
//   line  = a line that host says in the lesson whose meaning is in the word list, else the lesson's headline
//           word / phrase from its "What does "X" mean?" question (English + French straight from that question).
//   help  = a plain English / French sentence; the lesson title shows under it in the sheet.
// Names come from the language pack, the chest word from the language's lesson kit. The lines and names are then
// looked up in a dictionary: scripts/check-casts-dictionary.py.
import { writeFileSync, readFileSync } from 'node:fs';
import { getStagesForLanguage, loadAllLanguages } from '../src/data/lessons';
import { wordsOf } from '../src/data/langWords';
import { packOf } from '../src/features/langpack/langPack';
await loadAllLanguages();                 // lessons load per language since 12/18

const LANGS = ['yoruba', 'hausa', 'swahili', 'zulu', 'twi', 'lingala', 'shona', 'chichewa', 'wolof', 'somali', 'moore', 'amharic'];
type Role = 'woman' | 'ugo' | 'elder' | 'obinna';
const SPRITE: Record<Role, string> = { ugo: 'talk/ugo', woman: 'talk/woman', elder: 'talk/elder', obinna: 'backdrop/dancer_a' };
const ROTATE: Role[] = ['ugo', 'woman', 'obinna', 'woman', 'woman', 'ugo', 'elder'];   // Igbo stage 1's order, when a lesson names nobody
const role = (w?: string): Role | null => (w === 'ada' || w === 'woman' ? 'woman' : w === 'ugo' || w === 'elder' || w === 'obinna' ? w : null);

function chestName(lang: string): string {
  const kit = readFileSync(`art/lessons/${lang}_kit.py`, 'utf-8');
  const m = [...kit.matchAll(/'kind': 'chest', 'name': '([^']+)'/g)].map(x => x[1]);
  return m[m.length - 1] ?? 'Àpótí';   // the kit's patch (Yoruba keeps the original)
}

const out: Record<string, Record<string, unknown[]>> = {};
for (const lang of LANGS) {
  const W = wordsOf(lang)!, pack = packOf(lang)!, chest = chestName(lang);
  out[lang] = {};
  // every line the course translates anywhere ("What does X mean?" / "How do you say X?"), so a spoken talk line
  // gets its meaning even when the word list has no phrase entry for it
  const known = new Map<string, [string, string]>();
  const k = (t: string) => W.key(t.replace(/[.!?…,]+$/g, ''));
  for (const st of getStagesForLanguage(lang as never)) for (const l of st.lessons) for (const e of ((l as any).exercises ?? []) as any[]) {
    const m = (e.question ?? '').match(/^What does "(.+)" mean\?/);
    if (m && e.correctAnswer && e.options && !known.has(k(m[1]))) known.set(k(m[1]), [e.correctAnswer, e.optionsFr?.[e.options.indexOf(e.correctAnswer)] ?? e.correctAnswer]);
    const s2 = (e.question ?? '').match(/^How do you say "(.+)" in /), f2 = (e.questionFr ?? '').match(/« (.+) »/);
    if (s2 && e.correctAnswer && !known.has(k(e.correctAnswer))) known.set(k(e.correctAnswer), [s2[1], f2?.[1] ?? s2[1]]);
  }
  const glossOf = (line: string): [string, string] | undefined => {
    const p = W.phrase(line); return p ? [p.mean, p.meanFr] : known.get(k(line));
  };
  getStagesForLanguage(lang as never).forEach((st, si) => (st.sections ?? []).forEach((sec, ki) => {
    if (sec.lessons.length < 7 || !sec.lessons.every(l => /-(lesson-\d+|s1[bc]-\d+|k\d[abc]-\d+)$/.test(l.id))) return;   // new course only
    const stops = sec.lessons.slice(0, 7).map((l, slot) => {
      const ex: any[] = (l as any).exercises ?? [];
      const count: Partial<Record<Role, number>> = {};
      for (const e of ex) { const r = role(e.talk?.who) ?? role(e.act?.npc); if (r) count[r] = (count[r] ?? 0) + 1; }
      const ranked = (Object.keys(count) as Role[]).sort((a, b) => count[b]! - count[a]!);
      const host: Role = slot === 6 ? 'elder' : ranked[0] ?? ROTATE[slot];
      const said = (r: Role | null) => ex.find(e => e.talk?.line && !e.talk.line.includes('{') && (!r || role(e.talk.who) === r) && glossOf(e.talk.line));
      const t = said(host) ?? (slot === 4 ? null : said(null));
      let line: string, gen: string, gfr: string;
      if (t) { line = t.talk.line; [gen, gfr] = glossOf(line)!; }
      else {
        const q = ex.find(e => /^What does "/.test(e.question ?? '') && e.correctAnswer);
        if (!q) return null;   // old filler lessons (a language still being built): no village path there yet
        line = q.question.match(/^What does "(.+)" mean\?/)![1];
        gen = q.correctAnswer; gfr = q.optionsFr?.[q.options.indexOf(q.correctAnswer)] ?? q.correctAnswer;
      }
      if (slot === 4) return { slot, kind: 'chest', name: chest, sprite: 'items/akpati', line, gloss: [gen, gfr],
        help: ['Revise this section to open the chest', 'Révise cette section pour ouvrir le coffre'] };
      const name = pack.cast[host];
      return { slot, kind: 'villager', friend: host, name, sprite: SPRITE[host], poses: host !== 'obinna', line, gloss: [gen, gfr],
        help: slot === 6 ? [`Pass ${name}'s test`, `Réussis l'épreuve de ${name}`] : [`${name} needs your help`, `${name} a besoin de ton aide`] };
    });
    if (stops.every(Boolean)) out[lang][`${si}-${ki}`] = stops;
  }));
  console.log(lang.padEnd(9), Object.keys(out[lang]).length, 'sections');
}
writeFileSync('src/features/game/langCasts.json', JSON.stringify(out, null, 1) + '\n');
