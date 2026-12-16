export type InterfaceLanguage = 'en' | 'fr';

export type AfricanLanguage =
  | 'swahili'
  | 'hausa'
  | 'yoruba'
  | 'zulu'
  | 'amharic'
  | 'igbo'
  | 'arabic'
  | 'shona'
  | 'somali'
  | 'berber'
  | 'moore'
  | 'lingala'
  | 'twi'
  | 'chichewa'
  | 'wolof';

export interface Language {
  id: AfricanLanguage;
  name: string;
  nameFr: string;
  countries: string[];
  flags: string[];
  region: 'west' | 'east' | 'central' | 'north' | 'southern';
  speakers: string;
}

export interface UserProgress {
  languageId: AfricanLanguage;
  xp: number;
  level: number;
  hearts: number; // Supports decimals (e.g., 4.5 for half hearts)
  heartsResetTime: number | null;
  streak: number;
  lastPracticeDate: string | null;
  streakDays?: number[]; // Array of day numbers in current month that have streaks (1-31)
  lessonsCompleted: number;
  wordsLearned: number;
  mistakeCount: number;
  completedLessons: string[]; // Array of completed lesson IDs
  currentStage: number; // Current stage the user is on
}

/** A stage (a place, e.g. Village Square) is split into sections (e.g. Greetings & Introductions), each with its own lessons. */
export interface Section {
  id: string;
  sectionNumber: number;
  title: string;
  titleFr: string;
  lessons: Lesson[];
}

export interface Stage {
  id: string;
  stageNumber: number;
  title: string;
  titleFr: string;
  color: string;
  lessons: Lesson[];        // every lesson of the stage, section after section (unlocking + progress use this)
  sections?: Section[];
}

export interface Lesson {
  id: string;
  stageId: string;
  lessonNumber: number; // 1-7 within its section
  sectionIndex?: number; // 0-based section of its stage
  stage?: number;        // raw lesson data only: 1-based stage + section it belongs to (sections after the first)
  section?: number;
  type: 'vocabulary' | 'grammar' | 'writing' | 'culture';
  title: string;
  titleFr: string;
  xpReward: number;
  exercises: Exercise[];
  about?: { text: string; textFr: string }[];   // facts about the language, shown as a side intro card
}

// ── Supporting interfaces for enriched exercise types ────────────────────────

export interface ConversationTurn {
  speaker: 'guide' | 'user';
  text: string;                  // native language phrase shown
  textTranslation: string;       // English gloss shown below
  textTranslationFr?: string;
  options?: string[];            // choices for user turns
  optionsFr?: string[];
  correctIndex?: number;         // index into options[] that is correct
  wrongExplanation?: string;     // shown when user picks wrong answer (EN)
  wrongExplanationFr?: string;
}

export interface StoryWord {
  word: string;       // native-language word as it appears in the story text
  meaning: string;    // English meaning shown on tap
  meaningFr?: string;
}

export interface ToneEntry {
  mark: string;          // diacritic symbol shown e.g. "á"
  name: string;          // English label e.g. "High Tone"
  nameFr: string;
  example: string;       // native word using that tone
  meaning: string;       // English meaning of the example word
  meaningFr: string;
  pitch: 'high' | 'low' | 'mid' | 'rising' | 'falling';
}

// ── Exercise ─────────────────────────────────────────────────────────────────

export interface Exercise {
  id: string;
  type:
    | 'multiple-choice'
    | 'fill-blank'
    | 'match'
    | 'translate'
    | 'type-answer'
    // ── Enriched types (injected at runtime, not in lesson data files) ──
    | 'flashcard'       // flip card: native word → English meaning
    | 'audio-match'     // TTS audio plays, user picks written option
    | 'word-order'      // tap word tiles to assemble a sentence
    | 'cultural-card'   // non-quiz cultural insight slide
    | 'conversation'    // scripted dialogue with option choices
    | 'story'           // story paragraph with tappable vocab
    | 'tone-trainer'    // tone identification for tonal languages
    | 'live-task';      // Igbo: the lesson's last step, done live in the village (LiveStep, bonus, no score)
  question: string;
  questionFr: string;
  correctAnswer: string;
  correctAnswerFr?: string;
  scene?: { start: SceneState; line: string };   // picture scene: she says `line` in her room, the learner taps the door or lantern (RoomScene)
  talk?: { who: 'ugo' | 'ada' | 'elder' | 'obinna'; line: string; wave?: boolean; reply?: string };   // a character says `line` to you (TalkCard); reply after a right answer, {name} = the learner's name
  acceptPrefix?: string;     // type-answer: right when the answer is this prefix + anything (e.g. "Aha m bụ" + your own name)
  place?: { kind: 'road' | 'ball'; line: string };
  act?: { scene: 'school' | 'obi' | 'food' | 'kitchen' | 'shop' | 'cloth' | 'body'; line: string; npc?: 'woman' | 'ugo' | 'elder' | 'obinna'; count?: string; unit?: number; put?: boolean; start?: { seated?: boolean; at?: string; held?: string[]; board?: 'writing' | 'clean'; book?: 'open' | 'closed' } };   // the learner's OWN character acts it out (ActScene); correctAnswer = the action label   // direction scene (PlaceScene): road = Adaeze at the crossroads says where to go, ball = Ugo asks where to put the ball; correctAnswer = the spot's action label
  explain?: string;          // what the guide says about the answer (overrides the automatic "X means Y")
  explainFr?: string;
  about?: boolean;            // a fact ABOUT the language (dialects, regions, speakers): shown on the lesson's
  fact?: string;              //   "About the language" intro card as `fact`, never asked as a quiz question
  factFr?: string;
  aboutFacts?: { text: string; textFr: string }[];   // runtime: the intro card's list
  acceptedAnswers?: string[]; // other spellings/phrasings that also count as correct when typed
  options?: string[];
  optionsFr?: string[];
  hint?: string;
  hintFr?: string;
  // word-order
  wordTiles?: string[];
  // cultural-card
  culturalText?: string;
  culturalTextFr?: string;
  culturalEmoji?: string;
  // conversation
  conversationScript?: ConversationTurn[];
  // story
  storyText?: string;
  storyTextFr?: string;
  storyWords?: StoryWord[];
  // tone-trainer
  toneData?: ToneEntry[];
}

export interface CulturalCapsule {
  id: string;
  languageId: AfricanLanguage;
  type: 'proverb' | 'dialogue' | 'trivia';
  content: string;
  contentFr: string;
  translation: string;
  translationFr: string;
  explanation: string;
  explanationFr: string;
}

/** Picture-scene room state (RoomScene.tsx): which door frame and whether the lantern is lit. */
export interface SceneState { door: 'open' | 'closed'; lamp: 'on' | 'off' }
