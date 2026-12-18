import { Exercise, ToneEntry } from '../../types';
import { CulturalFact } from '../../data/culturalFacts';
import { getConversationScript } from './conversationScripts';
import { wordsOf } from '../../data/langWords';
import { VOICE_ON } from '../../utils/voiceSwitch';

// ── Types ─────────────────────────────────────────────────────────────────────

export interface VocabPair {
  id: string;
  question: string;
  questionFr: string;
  answer: string;
  answerFr: string;
}

export interface EnrichedExercise extends Exercise {
  wasWrong?: boolean;
  hasRetried?: boolean;
  isEnriched?: boolean; // true = not counted toward quiz score/total
  live?: import('../live/LiveStep').LiveTask | import('../live/liveWords').DoTask | import('../live/liveWords').CookTask; // type 'live-task'
  /** word-order built from the MEANING: the phrase is shown, the learner taps ~7 tiles to build what it means (12/17) */
  meaningTiles?: { phrase: string };
  /** a plain "What does X mean?" shown as a villager saying X (12/17: more of every lesson is visual); not a story step */
  dressed?: boolean;
  /** an act / room / road step brought back from an earlier lesson as a recap (12/17: 30 %+ tap-it-in-the-scene) */
  recap?: boolean;
  /** a "find it" / "what time is it?" scene (FindScene, sceneFind.ts) */
  find?: import('./sceneFind').FindStep;
}

// ── Constants ─────────────────────────────────────────────────────────────────

export const TONAL_LANGUAGES = new Set([
  'igbo', 'yoruba', 'hausa', 'twi', 'ewe', 'moore', 'lingala',
]);

const TONE_DATA: Record<string, ToneEntry[]> = {
  igbo: [
    { mark: 'á', name: 'High Tone', nameFr: 'Ton Haut', example: 'ákwá', meaning: 'egg / to cry', meaningFr: 'œuf / pleurer', pitch: 'high' },
    { mark: 'à', name: 'Low Tone', nameFr: 'Ton Bas', example: 'àkwà', meaning: 'cloth / bed', meaningFr: 'tissu / lit', pitch: 'low' },
    { mark: 'a', name: 'Mid Tone', nameFr: 'Ton Moyen', example: 'akwa', meaning: 'bridge', meaningFr: 'pont', pitch: 'mid' },
  ],
  yoruba: [
    { mark: 'á', name: 'High Tone', nameFr: 'Ton Haut', example: 'iyá', meaning: 'mother', meaningFr: 'mère', pitch: 'high' },
    { mark: 'à', name: 'Low Tone', nameFr: 'Ton Bas', example: 'ìyà', meaning: 'suffering', meaningFr: 'souffrance', pitch: 'low' },
    { mark: 'a', name: 'Mid Tone', nameFr: 'Ton Moyen', example: 'iya', meaning: 'enlargement', meaningFr: 'élargissement', pitch: 'mid' },
  ],
  hausa: [
    { mark: 'â', name: 'Falling Tone', nameFr: 'Ton Descendant', example: 'gâri', meaning: 'town / flour', meaningFr: 'ville / farine', pitch: 'falling' },
    { mark: 'á', name: 'High Tone', nameFr: 'Ton Haut', example: 'rúwá', meaning: 'water', meaningFr: 'eau', pitch: 'high' },
    { mark: 'à', name: 'Low Tone', nameFr: 'Ton Bas', example: 'gàrì', meaning: 'cassava flour', meaningFr: 'farine de manioc', pitch: 'low' },
  ],
  twi: [
    { mark: 'á', name: 'High Tone', nameFr: 'Ton Haut', example: 'Ɔkyéna', meaning: 'tomorrow', meaningFr: 'demain', pitch: 'high' },
    { mark: 'à', name: 'Low Tone', nameFr: 'Ton Bas', example: 'mma', meaning: 'children', meaningFr: 'enfants', pitch: 'low' },
  ],
  moore: [
    { mark: 'á', name: 'High Tone', nameFr: 'Ton Haut', example: 'yãmba', meaning: 'speak', meaningFr: 'parler', pitch: 'high' },
    { mark: 'à', name: 'Low Tone', nameFr: 'Ton Bas', example: 'na', meaning: 'come', meaningFr: 'venir', pitch: 'low' },
  ],
  lingala: [
    { mark: 'á', name: 'High Tone', nameFr: 'Ton Haut', example: 'ndéle', meaning: 'sky', meaningFr: 'ciel', pitch: 'high' },
    { mark: 'à', name: 'Low Tone', nameFr: 'Ton Bas', example: 'ndèlè', meaning: 'star', meaningFr: 'étoile', pitch: 'low' },
  ],
};


// ── Deterministic shuffle (no Math.random so useMemo stays stable) ────────────

function seededShuffle<T>(arr: T[], seed: number): T[] {
  const result = [...arr];
  let s = (seed ^ 0xdeadbeef) >>> 0;
  for (let i = result.length - 1; i > 0; i--) {
    s = Math.imul(s ^ (s >>> 15), s | 1);
    s ^= s + Math.imul(s ^ (s >>> 7), s | 61);
    s = ((s ^ (s >>> 14)) >>> 0) % (i + 1);
    const j = s % (i + 1);
    [result[i], result[j]] = [result[j], result[i]];
  }
  return result;
}

// ── Vocab extraction ──────────────────────────────────────────────────────────

export function extractTeachVocab(exercises: Exercise[]): VocabPair[] {
  return exercises
    .filter(ex => ex.type === 'multiple-choice' && ex.correctAnswer.trim())
    .slice(0, 8)
    .map(ex => ({
      id: ex.id,
      question: ex.question,
      questionFr: ex.questionFr || ex.question,
      answer: ex.correctAnswer,
      answerFr: ex.correctAnswerFr || ex.correctAnswer,
    }));
}

// ── Tone trainer exercise ────────────────────────────────────────────────────

function makeToneExercise(languageId: string, seed: number): EnrichedExercise {
  const tones = TONE_DATA[languageId] ?? TONE_DATA.igbo;
  const shuffled = seededShuffle(tones, seed);
  const target = shuffled[0];
  return {
    id: `tone-${languageId}-${seed}`,
    type: 'tone-trainer',
    question: `Which tone mark does "${target.example}" carry?`,
    questionFr: `Quel ton porte "${target.example}" ?`,
    correctAnswer: target.name,
    correctAnswerFr: target.nameFr,
    options: tones.map(t => t.name),
    optionsFr: tones.map(t => t.nameFr),
    toneData: tones,
    isEnriched: true,
  };
}

// ── Conversation builder ──────────────────────────────────────────────────────
// Uses per-language greeting scripts from conversationScripts.ts.
// The user's name (or 'Friend') is injected into the guide's opening line.

// ── Story exercise ────────────────────────────────────────────────────────────

function buildStoryExercise(
  facts: CulturalFact[],
  exercises: Exercise[],
  seed: number,
): EnrichedExercise | null {
  if (facts.length === 0) return null;

  const fact = facts[seed % facts.length];
  const storyWords = exercises
    .filter(ex => ex.correctAnswer.trim().split(' ').length === 1)
    .slice(0, 5)
    .map(ex => ({
      word: ex.correctAnswer,
      meaning: ex.correctAnswer,
      meaningFr: ex.correctAnswerFr ?? ex.correctAnswer,
    }));

  const compQ = exercises.find(ex => ex.type === 'multiple-choice');

  return {
    id: `story-${seed}`,
    type: 'story',
    question: compQ?.question ?? 'What did you learn?',
    questionFr: compQ?.questionFr ?? "Qu'avez-vous appris ?",
    correctAnswer: compQ?.correctAnswer ?? '',
    correctAnswerFr: compQ?.correctAnswerFr,
    options: compQ?.options,
    optionsFr: compQ?.optionsFr,
    storyText: fact.text,
    storyTextFr: fact.textFr,
    storyWords,
    isEnriched: true,
  };
}

// ── Main queue builder ────────────────────────────────────────────────────────

export function buildEnrichedQueue(
  exercises: Exercise[],
  languageId: string,
  facts: CulturalFact[],
  lessonType: string,
  lessonSeed: number,
  userName = 'Friend',
  lessonTitle = '',
  about: { text: string; textFr: string }[] = [],
): EnrichedExercise[] {
  const queue: EnrichedExercise[] = [];

  // Facts about the language (dialects, regions, speakers) are a side intro, not quiz questions
  if (about.length) {
    queue.push({
      id: 'about-language',
      type: 'cultural-card',
      question: '',
      questionFr: '',
      correctAnswer: '',
      culturalEmoji: '🗺️',
      aboutFacts: about,
      isEnriched: true,
    });
  }
  const isTonal = TONAL_LANGUAGES.has(languageId);
  let toneInserted = false;
  let factIndex = 0;

  // ── Preamble enriched items ──────────────────────────────────────────────
  // Conversation intro (first item before any quiz exercises)
  const rawScript = getConversationScript(languageId, userName, lessonTitle);
  // Shuffle options for every user turn so the correct answer isn't always first
  const convoScript = rawScript.map((turn, i) => {
    if (turn.speaker !== 'user' || !turn.options || turn.options.length <= 1) return turn;
    const correctIdx = turn.correctIndex ?? 0;
    const indices = seededShuffle(turn.options.map((_, j) => j), lessonSeed + i + 37);
    return {
      ...turn,
      options:    indices.map(j => turn.options![j]),
      optionsFr:  turn.optionsFr ? indices.map(j => turn.optionsFr![j]) : undefined,
      correctIndex: indices.indexOf(correctIdx),
    };
  });
  // lessons told through talking characters or picture scenes are already a conversation: no generic chat on top
  const hasStory = exercises.some(e => e.talk || e.scene || e.place || e.act);
  const isTalkLesson = exercises.some(e => e.talk);       // a conversation lesson: every step stays as written
  // Igbo: the generic chat's sentences were never checked by a speaker, and stage 1 has real characters now (12/07)
  if (convoScript.length >= 2 && !hasStory && languageId !== 'igbo') {
    queue.push({
      id: 'conversation-intro',
      type: 'conversation',
      question: 'Practice a quick conversation',
      questionFr: 'Pratiquez une courte conversation',
      correctAnswer: '',
      conversationScript: convoScript,
      isEnriched: true,
    });
  }

  // Story for culture-type lessons
  if (lessonType === 'culture' && facts.length > 0) {
    const storyEx = buildStoryExercise(facts, exercises, lessonSeed);
    if (storyEx) queue.push(storyEx);
  }

  // ── Interleave quiz exercises with enriched items ────────────────────────
  exercises.forEach((ex, idx) => {
    // Cultural card every 6 real exercises
    if (!hasStory && idx > 0 && idx % 6 === 0 && factIndex < facts.length) {
      const f = facts[factIndex++];
      queue.push({
        id: `cultural-${idx}`,
        type: 'cultural-card',
        question: '',
        questionFr: '',
        correctAnswer: '',
        culturalText: f.text,
        culturalTextFr: f.textFr,
        culturalEmoji: f.emoji,
        isEnriched: true,
      });
    }

    // Tone trainer for tonal languages at exercise index 3
    if (VOICE_ON && !hasStory && isTonal && idx === 3 && !toneInserted) {
      queue.push(makeToneExercise(languageId, lessonSeed + idx));
      toneInserted = true;
    }

    // Story steps (talking characters, picture scenes) are shown as written, never turned into another type
    if (isTalkLesson || ex.talk || ex.scene || ex.place || ex.act) { queue.push({ ...ex }); return; }

    // Transform exercise types based on deterministic position
    // Igbo: only listen / flash the answer when it really is Igbo (not "Hello" or a say-it spelling like "n-DEH-woh")
    const W = wordsOf(languageId);
    const sayable = !W || !!W.breakdown(ex.correctAnswer, true);
    if (VOICE_ON && ex.type === 'multiple-choice' && idx % 4 === 2 && sayable) {
      // Every 4th multiple-choice (positions 2, 6, 10…) → audio-match
      queue.push({ ...ex, type: 'audio-match' });
    } else if (
      (ex.type === 'translate' || ex.type === 'fill-blank') &&
      ex.correctAnswer.split(' ').length >= 2
    ) {
      // Multi-word translate/fill-blank → word-order
      const words = ex.correctAnswer.split(' ');
      queue.push({ ...ex, type: 'word-order', wordTiles: seededShuffle(words, lessonSeed + idx) });
    } else if (ex.type === 'multiple-choice' && idx % 5 === 0 && idx > 0 && sayable) {
      // Every 5th multiple-choice → preceded by a vocab flashcard
      queue.push({
        id: `flash-${ex.id}`,
        type: 'flashcard',
        question: ex.correctAnswer,        // native word shown on front
        questionFr: ex.correctAnswerFr ?? ex.correctAnswer,
        // back = the meaning: "How do you say "Meat" in …?" -> Meat (12/17: the back showed the whole question)
        correctAnswer: ex.question.match(/^How do you say ["“](.+?)["”] in /)?.[1] ?? ex.question,
        correctAnswerFr: (ex.questionFr ?? ex.question).match(/^Comment dit-on « (.+?) » en /)?.[1] ?? ex.questionFr ?? ex.question,
        isEnriched: true,
      });
      queue.push({ ...ex });
    } else {
      queue.push({ ...ex });
    }
  });

  // 12/17 user: group the questions so they know "I'm replying" or "I'm translating" (story lessons keep their order)
  // (talking characters and the road walk are a story told in order: they keep their places; the rest groups around them)
  const grouped = groupByMode(queue, languageId);
  return withTalkDress(withMeaningTiles(grouped, lessonSeed), lessonSeed, languageId);
}


// ── Meaning tiles (12/17 user) ───────────────────────────────────────────────
// "Kedu ka ị mere?" + about 7 tiles ("why how is are you it on"): tap the tiles to build what it means. Only in the
// SECOND half of a lesson, and only for a phrase the lesson already showed earlier, so it is never the first time.
const MEANS_RE = /^What does ["“](.+?)["”] mean\??$/;
function withMeaningTiles(queue: EnrichedExercise[], seed: number): EnrichedExercise[] {
  const half = Math.floor(queue.length / 2);
  const seenBefore = (phrase: string, upTo: number) => {
    const p = phrase.toLowerCase();
    for (let i = 0; i < upTo; i++) {
      const e = queue[i];
      const text = [e.question, e.correctAnswer, ...(e.options ?? []), e.talk ? JSON.stringify(e.talk) : '', e.act?.line ?? '', e.scene ? JSON.stringify(e.scene) : '']
        .join(' ').toLowerCase();
      if (text.includes(p)) return true;
    }
    return false;
  };
  let made = 0;
  const out: EnrichedExercise[] = queue.map((e, i): EnrichedExercise => {
    if (made >= 3 || i < half || e.type !== 'multiple-choice' || e.isEnriched || e.talk || e.scene || e.act || e.place) return e;
    const m = MEANS_RE.exec(e.question ?? '');
    const words = (e.correctAnswer ?? '').replace(/\(.*?\)/g, '').replace(/[?!.,]/g, ' ').trim().split(/\s+/).filter(Boolean);
    if (!m || words.length < 2 || words.length > 6 || !(e.options?.length) || !seenBefore(m[1], i)) return e;
    if (((seed + i) % 2) === 1 && made > 0) return e;   // not every one: keep some plain picks
    made++;
    return { ...e, type: 'word-order' as const, meaningTiles: { phrase: m[1] } };
  });
  // Too few? A phrase whose meaning was asked in the FIRST half comes back in the second half as tiles (a recap, unscored)
  const firstHalf = out.slice(0, half).filter(e => e.type === 'multiple-choice' && !e.talk && !e.scene && !e.act && !e.place && !e.isEnriched
    && MEANS_RE.test(e.question ?? '') && (e.options?.length ?? 0) > 1);
  const wordy = (e: EnrichedExercise) => { const n = (e.correctAnswer ?? '').replace(/\(.*?\)/g, '').trim().split(/\s+/).length; return n >= 2 && n <= 6; };
  const picks = firstHalf.filter(wordy).sort((a, b) => ((seed * 31 + a.id.length) % 7) - ((seed * 31 + b.id.length) % 7));
  for (const e of picks) {
    if (made >= 2) break;
    const at = half + 1 + ((seed + made * 5) % Math.max(1, out.length - half - 1));
    out.splice(Math.min(at, out.length), 0, { ...e, id: `tiles-${e.id}`, type: 'word-order', isEnriched: true, meaningTiles: { phrase: MEANS_RE.exec(e.question)![1] } });
    made++;
  }
  return out;
}

// ── Talk dressing (12/17 user: "make it 50 % visual") ────────────────────────
// A plain "What does X mean?" becomes a villager saying X to you in the village (TalkCard), the same question below.
// Nothing new is written: the line is X itself. Only for languages with a pack of talking characters.
const TALK_LANGS = new Set(['igbo', 'yoruba', 'hausa', 'swahili', 'zulu', 'twi', 'lingala', 'shona', 'chichewa', 'wolof', 'somali', 'moore', 'amharic']);
function withTalkDress(queue: EnrichedExercise[], seed: number, languageId: string): EnrichedExercise[] {
  if (!VISUAL_LANGS.has(languageId)) return queue;
  const who = ['ada', 'ugo', 'elder'] as const;
  const plain = (e: EnrichedExercise) => e.type === 'multiple-choice' && !e.talk && !e.scene && !e.act && !e.place && !e.meaningTiles;
  const out = queue.map((e, i): EnrichedExercise => {
    if (!plain(e)) return e;
    const m = MEANS_RE.exec(e.question ?? '');
    if (!m || /\d/.test(m[1])) return e;
    return { ...e, dressed: true, talk: { who: who[(seed + i) % who.length], line: m[1] } };
  });
  // still under 55 % visual? "How do you say "thank you"?" becomes a villager asking you that, until it is
  const steps = out.filter(e => e.type !== 'cultural-card');
  const visual = () => steps.filter(e => e.talk || e.scene || e.act || e.place).length / Math.max(1, steps.length);
  for (let i = 0; i < out.length && visual() < 0.55; i++) {
    const e = out[i];
    const m = SAY_RE.exec(e.question ?? '');
    if (!plain(e) || !m) continue;
    out[i] = { ...e, dressed: true, talk: { who: who[(seed + i) % who.length], line: `“${m[1]}”?` } };
    steps[steps.indexOf(e)] = out[i];
  }
  return out;
}
const SAY_RE = /^How do you say ["“](.+?)["”]/;
export const talkLangs = TALK_LANGS;
/** 12/17 user: Igbo first, then "same scenes for all languages": every language with a world + pack (talk dressing,
 *  recap taps, find / time / who scenes, lesson 1's own scenes). Mooré, Amharic, Arabic, Berber have no world yet. */
export const VISUAL_LANGS = TALK_LANGS;

// ── Step modes (12/17 user: "grouping questions so they know I'm replying or I'm translating") ────────────────
// reply   = someone talks to you and you answer them in the language
// meaning = translate the language into English / French ("What does X mean?", meaning tiles, flash cards)
// say     = translate English / French into the language ("How do you say …?", type it, build the sentence)
// do      = tap it in the scene (act / room / road / live bonus)
export type StepMode = 'reply' | 'meaning' | 'say' | 'do';
const REPLY_RE = /\b(answer|reply|respond|say (it )?back|greet .{0,20}back|say goodbye back|tell (him|her|them)|what do you (say|answer)|how do you answer)\b/i;
const MODE_ORDER: StepMode[] = ['meaning', 'say', 'reply', 'do'];

export function stepMode(e: EnrichedExercise, languageId: string): StepMode | null {
  if (e.act || e.scene || e.place || e.find || e.type === 'live-task') return 'do';
  if (e.type === 'conversation') return 'reply';
  if (e.type === 'flashcard' || e.meaningTiles) return 'meaning';
  if (e.type === 'word-order') return 'say';
  if (e.type === 'cultural-card' || e.type === 'story' || e.type === 'tone-trainer') return null;
  if (e.acceptPrefix) return 'reply';
  const q = e.question ?? '';
  // a talking character's step is a REPLY only when it asks you to answer them; otherwise you are working out what they said
  if (e.talk && !e.dressed && REPLY_RE.test(q)) return 'reply';
  if (e.talk && !e.dressed && !SAY_RE.test(q)) return 'meaning';
  if (MEANS_RE.test(q) || /what does .+ mean|in english|what is .+ (asking|saying|telling)/i.test(q)) return 'meaning';
  const W = wordsOf(languageId);
  const inLanguage = W ? !!W.breakdown(e.correctAnswer ?? '', true) : /in (igbo|the language)/i.test(q);
  if (!inLanguage) return 'meaning';
  const talking = !!e.talk && !e.dressed;
  return talking && !SAY_RE.test(q) ? 'reply' : 'say';
}

/** Within each half of a plain lesson, the questions run in blocks: meaning, then say, then reply, then do. Steps with
 *  no mode (cards, tones) keep their place; the order inside a block stays as written. */
function groupByMode(queue: EnrichedExercise[], languageId: string): EnrichedExercise[] {
  const out = [...queue];
  const half = Math.floor(out.length / 2);
  for (const [from, to] of [[0, half], [half, out.length]] as const) {
    const slots: number[] = []; const items: EnrichedExercise[] = [];
    for (let i = from; i < to; i++) if (stepMode(out[i], languageId) && !out[i].talk && !out[i].place) { slots.push(i); items.push(out[i]); }
    const rank = (e: EnrichedExercise) => MODE_ORDER.indexOf(stepMode(e, languageId)!);
    items.map((e, k) => ({ e, k })).sort((a, b) => rank(a.e) - rank(b.e) || a.k - b.k).forEach(({ e }, j) => { out[slots[j]] = e; });
  }
  return out;
}
