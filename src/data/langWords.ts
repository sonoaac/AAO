// One word list per language with a full course (12/11): the word cards, "you picked X", the album and
// `npm run check:language` ask here instead of importing igboWords / yorubaWords directly.
import { IGBO_WORDS, IGBO_PHRASES, IGBO_ALSO, breakdown as igboBreakdown, igboPhrase, igboFor, igboKey } from './igboWords';
import { HAUSA_WORDS, HAUSA_PHRASES, HAUSA_ALSO, hausaBreakdown, hausaPhrase, hausaFor, hausaKey } from './hausaWords';
import { SWAHILI_WORDS, SWAHILI_PHRASES, SWAHILI_ALSO, swahiliBreakdown, swahiliPhrase, swahiliFor, swahiliKey } from './swahiliWords';
import { ZULU_WORDS, ZULU_PHRASES, ZULU_ALSO, zuluBreakdown, zuluPhrase, zuluFor, zuluKey } from './zuluWords';
import { TWI_WORDS, TWI_PHRASES, TWI_ALSO, twiBreakdown, twiPhrase, twiFor, twiKey } from './twiWords';
import { WOLOF_WORDS, WOLOF_PHRASES, WOLOF_ALSO, wolofBreakdown, wolofPhrase, wolofFor, wolofKey } from './wolofWords';
import { AMHARIC_WORDS, AMHARIC_PHRASES, AMHARIC_ALSO, amharicBreakdown, amharicPhrase, amharicFor, amharicKey } from './amharicWords';
import { MOORE_WORDS, MOORE_PHRASES, MOORE_ALSO, mooreBreakdown, moorePhrase, mooreFor, mooreKey } from './mooreWords';
import { SOMALI_WORDS, SOMALI_PHRASES, SOMALI_ALSO, somaliBreakdown, somaliPhrase, somaliFor, somaliKey } from './somaliWords';
import { CHICHEWA_WORDS, CHICHEWA_PHRASES, CHICHEWA_ALSO, chichewaBreakdown, chichewaPhrase, chichewaFor, chichewaKey } from './chichewaWords';
import { SHONA_WORDS, SHONA_PHRASES, SHONA_ALSO, shonaBreakdown, shonaPhrase, shonaFor, shonaKey } from './shonaWords';
import { LINGALA_WORDS, LINGALA_PHRASES, LINGALA_ALSO, lingalaBreakdown, lingalaPhrase, lingalaFor, lingalaKey } from './lingalaWords';
import { YORUBA_WORDS, YORUBA_PHRASES, YORUBA_ALSO, yorubaBreakdown, yorubaPhrase, yorubaFor, yorubaKey } from './yorubaWords';

export interface Word { mean: string; meanFr: string; say: string }
export interface Phrase { mean: string; meanFr: string; lit?: string; litFr?: string }
export interface Also { main: string; also: string[]; note: string; noteFr: string }
export interface BrokenWord { word: string; mean: string; say: string }

export interface LangWords {
  id: string;
  name: string;
  words: Record<string, Word>;
  phrases: Record<string, Phrase>;
  also: Record<string, Also>;
  breakdown: (text: string, en: boolean) => BrokenWord[] | null;
  phrase: (text: string) => Phrase | undefined;
  forEnglish: (english: string) => string | undefined;
  key: (text: string) => string;
  /** letters only this language uses (to tell its text from English in the checker) */
  letters: RegExp;
}

const LISTS: Record<string, LangWords> = {
  igbo: { id: 'igbo', name: 'Igbo', words: IGBO_WORDS, phrases: IGBO_PHRASES, also: IGBO_ALSO, breakdown: igboBreakdown,
          phrase: igboPhrase, forEnglish: igboFor, key: igboKey, letters: /[ịọụṅ]/i },
  yoruba: { id: 'yoruba', name: 'Yoruba', words: YORUBA_WORDS, phrases: YORUBA_PHRASES, also: YORUBA_ALSO, breakdown: yorubaBreakdown,
            phrase: yorubaPhrase, forEnglish: yorubaFor, key: yorubaKey, letters: /[ẹọṣàáèéìíòóùúńǹ̀́]/i },
  hausa: { id: 'hausa', name: 'Hausa', words: HAUSA_WORDS, phrases: HAUSA_PHRASES, also: HAUSA_ALSO, breakdown: hausaBreakdown,
           phrase: hausaPhrase, forEnglish: hausaFor, key: hausaKey, letters: /[ɓɗƙƴ]/i },
  // Swahili has no letters of its own: only a full word-by-word match marks text as Swahili
  swahili: { id: 'swahili', name: 'Swahili', words: SWAHILI_WORDS, phrases: SWAHILI_PHRASES, also: SWAHILI_ALSO, breakdown: swahiliBreakdown,
             phrase: swahiliPhrase, forEnglish: swahiliFor, key: swahiliKey, letters: /(?!)/ },
  // Zulu: no letters of its own either (clicks are plain c q x)
  zulu: { id: 'zulu', name: 'Zulu', words: ZULU_WORDS, phrases: ZULU_PHRASES, also: ZULU_ALSO, breakdown: zuluBreakdown,
          phrase: zuluPhrase, forEnglish: zuluFor, key: zuluKey, letters: /(?!)/ },
  // Twi: the open vowels ɛ ɔ mark Twi text
  twi: { id: 'twi', name: 'Twi', words: TWI_WORDS, phrases: TWI_PHRASES, also: TWI_ALSO, breakdown: twiBreakdown,
         phrase: twiPhrase, forEnglish: twiFor, key: twiKey, letters: /[ɛɔ]/i },
  // Lingala: everyday spelling has no letters of its own (plain a e i o u)
  lingala: { id: 'lingala', name: 'Lingala', words: LINGALA_WORDS, phrases: LINGALA_PHRASES, also: LINGALA_ALSO, breakdown: lingalaBreakdown,
             phrase: lingalaPhrase, forEnglish: lingalaFor, key: lingalaKey, letters: /(?!)/ },
  // Shona: official spelling has no letters of its own either
  shona: { id: 'shona', name: 'Shona', words: SHONA_WORDS, phrases: SHONA_PHRASES, also: SHONA_ALSO, breakdown: shonaBreakdown,
           phrase: shonaPhrase, forEnglish: shonaFor, key: shonaKey, letters: /(?!)/ },
  chichewa: { id: 'chichewa', name: 'Chichewa', words: CHICHEWA_WORDS, phrases: CHICHEWA_PHRASES, also: CHICHEWA_ALSO, breakdown: chichewaBreakdown,
           phrase: chichewaPhrase, forEnglish: chichewaFor, key: chichewaKey, letters: /(?!)/ },
  // Wolof (CLAD spelling): ë ñ ŋ mark Wolof text
  wolof: { id: 'wolof', name: 'Wolof', words: WOLOF_WORDS, phrases: WOLOF_PHRASES, also: WOLOF_ALSO, breakdown: wolofBreakdown,
           phrase: wolofPhrase, forEnglish: wolofFor, key: wolofKey, letters: /[ëñŋ]/i },
  // Somali (1972 Latin spelling): no letters of its own, only the word list marks text as Somali
  somali: { id: 'somali', name: 'Somali', words: SOMALI_WORDS, phrases: SOMALI_PHRASES, also: SOMALI_ALSO, breakdown: somaliBreakdown,
            phrase: somaliPhrase, forEnglish: somaliFor, key: somaliKey, letters: /(?!)/ },
  // Mooré (official Latin spelling): ɛ ɩ ʋ and the nasal vowels mark Mooré text
  moore: { id: 'moore', name: 'Mooré', words: MOORE_WORDS, phrases: MOORE_PHRASES, also: MOORE_ALSO, breakdown: mooreBreakdown,
           phrase: moorePhrase, forEnglish: mooreFor, key: mooreKey, letters: /[ɛɩʋãẽĩõũ]/i },
  // Amharic (Ge'ez script, Latin shown under it): any Ethiopic letter marks Amharic text
  amharic: { id: 'amharic', name: 'Amharic', words: AMHARIC_WORDS, phrases: AMHARIC_PHRASES, also: AMHARIC_ALSO, breakdown: amharicBreakdown,
             phrase: amharicPhrase, forEnglish: amharicFor, key: amharicKey, letters: /[\u1200-\u137F]/ },
};

export const wordsOf = (lang?: string | null): LangWords | null => (lang ? LISTS[lang] ?? null : null);
export const WORD_LANGS = Object.keys(LISTS);
