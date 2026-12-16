// Every lesson is played with exactly 20 steps (the learning path). Story lessons keep their order; others are
// shuffled with a seed from the lesson id.
import type { Exercise } from '../../types';

export function ensureExerciseCount(source: Exercise[], desiredCount: number, idPrefix: string): Exercise[] {
  // story lessons (talking characters, picture scenes) keep their order
  if (source.length >= desiredCount && source.some(e => e.talk || e.scene || e.place || e.act)) return source.slice(0, desiredCount);
  if (source.length >= desiredCount) {
    let h = 2166136261;
    for (let i = 0; i < idPrefix.length; i++) {
      h ^= idPrefix.charCodeAt(i);
      h = Math.imul(h, 16777619);
    }
    let s = h >>> 0;
    const rand = () => {
      s += 0x6d2b79f5;
      let t = s;
      t = Math.imul(t ^ (t >>> 15), t | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
    const shuffled = [...source];
    for (let i = shuffled.length - 1; i > 0; i--) {
      const j = Math.floor(rand() * (i + 1));
      [shuffled[i], shuffled[j]] = [shuffled[j], shuffled[i]];
    }
    return shuffled.slice(0, desiredCount);
  }
  const base = source.length > 0 ? source : [{
    id: `${idPrefix}-fallback-1`, type: 'multiple-choice' as const,
    question: 'Select the correct answer', questionFr: 'Sélectionnez la bonne réponse',
    correctAnswer: 'A', options: ['A', 'B', 'C', 'D']
  }];
  const out: Exercise[] = [...source];
  let i = 0;
  while (out.length < desiredCount) {
    const template = base[i % base.length];
    out.push({
      ...template, id: `${idPrefix}-p${out.length + 1}`,
      question: template.question ? `${template.question} (Review)` : template.question,
      questionFr: template.questionFr ? `${template.questionFr} (Révision)` : template.questionFr,
    });
    i++;
  }
  return out;
}

