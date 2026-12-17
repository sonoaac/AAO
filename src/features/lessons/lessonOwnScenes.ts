// Lesson 1's own "do it in the scene" steps (12/17 user: "lesson 1 still has no tap scenes, create one, be creative,
// other scenes: the bed, the school chalkboards"). Lesson 1 is the first meeting with Ugo and Adaeze, so every scene
// uses ONLY lesson 1 words (Ndewo, Nnọọ, Kedụ aha gị?, Aha m bụ …, nwanyị ike) and goes right after the step that
// teaches them. Unscored (isEnriched), like the recaps. Culture behind them (art/IGBO_RESEARCH.md, notes in CLAUDE.md):
//   - stand up to greet: Igbo children rise to greet an elder or the teacher who comes in (respect for age, ịkwanyere
//     ndị okenye ugwu), so "Ndewo!" from the teacher in class = stand up;
//   - a guest who is welcomed with "Nnọọ!" is offered a seat first (then kola), so "Nnọọ!" at the Obi = sit down;
//   - meeting someone new: "Aha m bụ …" tells you who is who, in Adaeze's room, in class and at the Obi.
import type { EnrichedExercise } from './lessonUtils';
import type { FindStep } from './sceneFind';

interface Own { after: RegExp; step: Partial<EnrichedExercise> }
const who = (id: string, find: FindStep, en: string, q: string, qFr: string, explain: string, explainFr: string): Partial<EnrichedExercise> =>
  ({ id: `own-${id}`, type: 'multiple-choice', question: q, questionFr: qFr, correctAnswer: en, correctAnswerFr: en, explain, explainFr, find });
const act = (id: string, a: NonNullable<EnrichedExercise['act']>, en: string, fr: string, explain: string, explainFr: string): Partial<EnrichedExercise> =>
  ({ id: `own-${id}`, type: 'multiple-choice', question: 'Do what you hear.', questionFr: 'Fais ce que tu entends.', correctAnswer: en, correctAnswerFr: fr, explain, explainFr, act: a });

const OWN: Record<string, Own[]> = {
  'ig-lesson-1': [
    { after: /Greet Ugo back/, step: act('stand', { scene: 'school', line: 'Ndewo!', start: { seated: true } }, 'Stand up', 'Lève-toi',
      'The teacher greets the class: "Ndewo!" In Igbo schools and homes you stand up to greet the teacher or an elder.',
      'La maîtresse salue la classe : « Ndewo ! » Chez les Igbo, on se lève pour saluer la maîtresse ou un aîné.') },
    { after: /What is Ugo telling you/, step: who('room', { kind: 'who', mode: 'said', line: 'Aha m bụ Ugochukwu.', who: 'ugo', choices: ['woman', 'ugo', 'elder'], bg: 'room' }, 'Ugo',
      'Friends are in Adaeze\'s room. Who says "Aha m bụ Ugochukwu"?', 'Des amis sont dans la chambre d\'Adaeze. Qui dit « Aha m bụ Ugochukwu » ?',
      '"Aha m bụ Ugochukwu" = my name is Ugochukwu: that is Ugo.', '« Aha m bụ Ugochukwu » = je m\'appelle Ugochukwu : c\'est Ugo.') },
    { after: /Which words mean "My name is"/, step: who('new', { kind: 'who', mode: 'said', line: 'Aha m bụ Ichie Nnamdi.', who: 'elder', choices: ['ugo', 'elder', 'woman'], bg: 'yard' }, 'Ichie Nnamdi',
      'Someone you have not met says this at the Obi. Who is it?', 'Quelqu\'un que tu ne connais pas encore le dit à l\'Obi. Qui est-ce ?',
      'You know Ugo and Adaeze, so "Aha m bụ Ichie Nnamdi" (my name is Ichie Nnamdi) is the elder. Ichie = a titled elder.',
      'Tu connais Ugo et Adaeze, donc « Aha m bụ Ichie Nnamdi » (je m\'appelle Ichie Nnamdi) est l\'aîné. Ichie = un aîné titré.') },
    { after: /Answer Ugo with YOUR name/, step: act('write', { scene: 'school', line: 'Kedụ aha gị?', start: { seated: false, board: 'clean' } }, 'Write your name on the board', 'Écris ton nom au tableau',
      '"Kedụ aha gị?" = what is your name? On the first day of school you write it on the chalkboard.',
      '« Kedụ aha gị ? » = comment tu t\'appelles ? Le premier jour d\'école, on l\'écrit au tableau.') },
    { after: /He says "Nnọọ"/, step: act('sit', { scene: 'obi', line: 'Nnọọ!', npc: 'ugo' }, 'Sit down', 'Assieds-toi',
      '"Nnọọ!" = welcome! A welcomed guest is offered a seat first, so you sit down.',
      '« Nnọọ ! » = bienvenue ! On offre d\'abord un siège à l\'invité, alors tu t\'assieds.') },
    { after: /Someone new waves at you/, step: who('class', { kind: 'who', mode: 'said', line: 'Ndewo! Aha m bụ Adaeze.', who: 'woman', choices: ['elder', 'woman', 'ugo'], bg: 'class' }, 'Adaeze',
      'In class, someone says this. Who is it?', 'En classe, quelqu\'un le dit. Qui est-ce ?',
      '"Ndewo! Aha m bụ Adaeze." = hello! My name is Adaeze.', '« Ndewo ! Aha m bụ Adaeze. » = bonjour ! Je m\'appelle Adaeze.') },
    { after: /strong woman/, step: who('to', { kind: 'who', mode: 'to', line: 'Ị bụ nwanyị ike!', who: 'woman', choices: ['ugo', 'elder', 'woman'], bg: 'yard' }, 'Adaeze',
      'Someone says "Ị bụ nwanyị ike!" Who are they talking to?', 'Quelqu\'un dit « Ị bụ nwanyị ike ! » À qui parle-t-on ?',
      '"Ị bụ nwanyị ike" = you are a strong woman (nwanyị = woman), so it is said to Adaeze.',
      '« Ị bụ nwanyị ike » = tu es une femme forte (nwanyị = femme), donc on le dit à Adaeze.') },
  ],
};

/** Put a lesson's own scenes right after the step that teaches their words (last match wins, so the answer step). */
export function placeOwnScenes(q: EnrichedExercise[], lessonId: string) {
  for (const o of OWN[lessonId] ?? []) {
    let at = -1;
    q.forEach((e, i) => { if (o.after.test(`${e.question ?? ''} ${e.talk?.line ?? ''}`) && !e.isEnriched) at = i; });
    if (at < 0) continue;
    q.splice(at + 1, 0, { ...o.step, isEnriched: true } as EnrichedExercise);
  }
}
