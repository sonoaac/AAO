// ── Guide feedback lines ─────────────────────────────────────────────────────
// After every answer the region's character speaks a short line that mixes the
// interface language with the language being learnt (user 12/07: "oma oma —
// oma is good, see how I incorporate English and Igbo"). Each phrase carries its
// own gloss so the learner picks up a new word on every answer.
// NOTE: phrases need native review (like the rest of the Igbo world text).
import type { Exercise } from '../../types';
import { wordsOf, type BrokenWord, type LangWords } from '../../data/langWords';

export interface Phrase { say: string; gloss: string; glossFr: string }

// Praise on a correct answer
export const PRAISE: Record<string, Phrase[]> = {
  igbo: [
    { say: 'Ọma ọma!', gloss: '"ọma" = good', glossFr: '« ọma » = bien' },
    { say: 'Ị mere nke ọma!', gloss: 'you did well', glossFr: 'tu as bien fait' },
    { say: 'Ọ dị mma!', gloss: 'it is good', glossFr: "c'est bien" },
  ],
  yoruba: [
    { say: 'Ó dára!', gloss: 'it is good', glossFr: "c'est bien" },
    { say: 'Ó dára púpọ̀!', gloss: 'very good', glossFr: 'très bien' },
    { say: 'Ẹ kú iṣẹ́!', gloss: 'well done (for the work)', glossFr: 'bravo (pour le travail)' },
  ],
  hausa: [
    { say: 'Madalla!', gloss: 'excellent', glossFr: 'excellent' },
    { say: 'Da kyau!', gloss: 'good', glossFr: 'bien' },
  ],
  swahili: [
    { say: 'Hongera!', gloss: 'congratulations', glossFr: 'félicitations' },
    { say: 'Vizuri sana!', gloss: 'very good', glossFr: 'très bien' },
    { say: 'Safi!', gloss: 'nice / clean', glossFr: 'super' },
  ],
  zulu: [
    { say: 'Halala!', gloss: 'hooray', glossFr: 'hourra' },
    { say: 'Wenze kahle!', gloss: 'you did well', glossFr: 'tu as bien fait' },
    { say: 'Kuhle!', gloss: 'good', glossFr: 'bien' },
  ],
  amharic: [
    { say: 'Gobez!', gloss: 'clever one, well done', glossFr: 'bravo, malin' },
    { say: 'Betam tiru!', gloss: 'very good', glossFr: 'très bien' },
  ],
  arabic: [
    { say: 'Mumtaz!', gloss: 'excellent', glossFr: 'excellent' },
    { say: 'Ahsant!', gloss: 'well done', glossFr: 'bravo' },
  ],
  shona: [
    { say: 'Zvakanaka!', gloss: 'it is good', glossFr: "c'est bien" },
    { say: 'Makorokoto!', gloss: 'congratulations', glossFr: 'félicitations' },
  ],
  somali: [
    { say: 'Aad u fiican!', gloss: 'very good', glossFr: 'très bien' },
    { say: 'Waa fiican!', gloss: 'it is good', glossFr: "c'est bien" },
  ],
  berber: [
    { say: 'Ifulki!', gloss: 'good / beautiful', glossFr: 'bien / beau' },
  ],
  moore: [
    { say: 'Yaa sõma!', gloss: 'it is good', glossFr: "c'est bien" },
  ],
  lingala: [
    { say: 'Malamu!', gloss: 'good', glossFr: 'bien' },
    { say: 'Malamu mingi!', gloss: 'very good', glossFr: 'très bien' },
  ],
  twi: [
    { say: 'Ayekoo!', gloss: 'well done', glossFr: 'bravo' },
    { say: 'Ɛyɛ papa!', gloss: 'it is very good', glossFr: "c'est très bien" },
  ],
  chichewa: [
    { say: 'Zabwino!', gloss: 'good', glossFr: 'bien' },
    { say: 'Wachita bwino!', gloss: 'you did well', glossFr: 'tu as bien fait' },
  ],
  wolof: [
    { say: 'Baax na!', gloss: 'it is good', glossFr: "c'est bien" },
    { say: 'Baax na lool!', gloss: 'very good', glossFr: 'très bien' },
  ],
};

// Encouragement on a wrong answer ("try again"); languages without one fall back to English
export const TRY_AGAIN: Record<string, Phrase> = {
  igbo: { say: 'Nwaa ọzọ!', gloss: 'try again', glossFr: 'essaie encore' },
  yoruba: { say: 'Gbìyànjú lẹ́ẹ̀kan sí i!', gloss: 'try once more', glossFr: 'essaie encore une fois' },
  swahili: { say: 'Jaribu tena!', gloss: 'try again', glossFr: 'essaie encore' },
  hausa: { say: 'Sake gwadawa!', gloss: 'try again', glossFr: 'essaie encore' },
  zulu: { say: 'Zama futhi!', gloss: 'try again', glossFr: 'essaie encore' },
  lingala: { say: 'Meka lisusu!', gloss: 'try again', glossFr: 'essaie encore' },
  chichewa: { say: 'Yesaninso!', gloss: 'try again', glossFr: 'essaie encore' },
  shona: { say: 'Edza zvakare!', gloss: 'try again', glossFr: 'essaie encore' },
  arabic: { say: 'Hawil marra ukhra!', gloss: 'try again', glossFr: 'essaie encore' },
  somali: { say: 'Isku day mar kale!', gloss: 'try again', glossFr: 'essaie encore' },
};

const OPENERS_EN = ["That's correct", 'Spot on', 'Exactly', 'Yes', 'Nailed it'];
const OPENERS_FR = "C'est juste|Parfait|Exactement|Oui|Bien joué".split('|');

const QUOTE = /["“«]\s*([^"”»]+?)\s*["”»]/;

/** "X" means "Y" for the answer just given, or null when the question has no quoted word to pair it with. */
export function meaningLine(ex: Exercise, answer: string, en: boolean): string | null {
  const own = en ? ex.explain : (ex.explainFr || ex.explain);
  if (own) return own;
  const q = en ? ex.question : (ex.questionFr || ex.question);
  const m = q.match(QUOTE);
  if (!m || !answer || /_/.test(m[1]) || m[1] === answer) return null;
  if (/\btones?\b|\bton\b/i.test(q)) return null;   // tone drills: the answer names a tone, not a meaning
  const quoted = m[1].replace(/[?.!]+$/, '');
  const ans = answer.replace(/[?.!]+$/, '');
  // "What does X mean?" → X is the language word; otherwise the answer is the language word
  const askedMeaning = /what does|que (veut dire|signifie)|meaning of|sens de/i.test(q);
  const [word, meaning] = askedMeaning ? [quoted, ans] : [ans, quoted];
  return en ? `"${word}" means "${meaning}".` : `« ${word} » veut dire « ${meaning} ».`;
}

function pick<T>(list: T[], seed: number): T {
  return list[Math.abs(seed) % list.length];
}

export interface GuideLine {
  shout: string; gloss: string; body: string;
  picked?: string;                 // wrong answers: what the option they chose really means
  words?: BrokenWord[];            // the language answer broken word by word (+ say-it guide)
  wordsOf?: string;                // the phrase those words come from
  lit?: string;                    // word-for-word sense of the whole phrase
}

const q2 = (s: string, en: boolean) => (en ? `"${s}"` : `« ${s} »`);

/** The phrase in the language that this exercise is about (languages with a word list: Igbo, Yoruba). */
export function languageSide(ex: Exercise, answer: string, en: boolean, W: LangWords | null): string | null {
  if (!W) return null;
  const breakdown = W.breakdown;
  if (ex.scene && breakdown(ex.scene.line, en)) return ex.scene.line;
  if (ex.place && breakdown(ex.place.line, en)) return ex.place.line;
  if (ex.act && breakdown(ex.act.line, en)) return ex.act.line;
  if (breakdown(answer, en)) return answer;
  if (ex.talk && breakdown(ex.talk.line, en)) return ex.talk.line;     // talking characters: break down their line
  const m = (en ? ex.question : (ex.questionFr || ex.question)).match(QUOTE);
  if (m && breakdown(m[1], en)) return m[1];
  return null;
}

/** "You picked X: X means Y" for a wrong choice, or null when we can't say for sure. */
function pickedLine(picked: string, answer: string, en: boolean, W: LangWords): string | undefined {
  const breakdown = W.breakdown;
  const p = picked.trim();
  if (!p || p.toLowerCase() === answer.trim().toLowerCase()) return undefined;
  const ph = W.phrase(p);
  if (ph) return en ? `You picked ${q2(p, en)}: that means ${q2(ph.mean, en)}.` : `Tu as choisi ${q2(p, en)} : ça veut dire ${q2(ph.meanFr, en)}.`;
  const bw = breakdown(p, en);
  if (bw) {
    const parts = bw.map(w => `${w.word} = ${w.mean}`).join(', ');
    return en ? `You picked ${q2(p, en)}: ${parts}.` : `Tu as choisi ${q2(p, en)} : ${parts}.`;
  }
  const ig = en ? W.forEnglish(p) : undefined;
  if (ig) return `${q2(p, en)} would be ${q2((ig.charAt(0).toUpperCase() + ig.slice(1)).replace(/\bigbo\b/g, 'Igbo'), en)} in ${W.name}.`;
  return undefined;
}

/** What the guide says after an answer. picked = the learner's own answer. */
export function guideLine(languageId: string, ex: Exercise, correct: boolean, answer: string, en: boolean, seed: number, picked = ''): GuideLine {
  const meaning = meaningLine(ex, answer, en);
  const extra: Partial<GuideLine> = {};
  const W = wordsOf(languageId);
  if (W) {
    const side = languageSide(ex, answer, en, W);
    if (side) {
      extra.words = W.breakdown(side, en) ?? undefined;
      extra.wordsOf = side;
      const ph = W.phrase(side);
      if (ph?.lit && (extra.words?.length ?? 0) > 1) extra.lit = en ? ph.lit : (ph.litFr ?? ph.lit);
    }
    if (!correct) extra.picked = pickedLine(picked, answer, en, W);
  }
  if (correct) {
    const p = pick(PRAISE[languageId] ?? [{ say: en ? 'Great job!' : 'Bravo !', gloss: '', glossFr: '' }], seed);
    const opener = pick(en ? OPENERS_EN : OPENERS_FR, seed >> 2);
    return {
      shout: p.say,
      gloss: en ? p.gloss : p.glossFr,
      body: meaning ? `${opener}! ${meaning}` : `${opener}!`,
      ...extra,
    };
  }
  const t = TRY_AGAIN[languageId];
  const ansLine = en ? `The answer is "${answer}".` : `La réponse est « ${answer} ».`;
  return {
    shout: t ? t.say : (en ? 'Almost!' : 'Presque !'),
    gloss: t ? (en ? t.gloss : t.glossFr) : '',
    body: meaning ? `${ansLine} ${meaning}` : ansLine,
    ...extra,
  };
}
