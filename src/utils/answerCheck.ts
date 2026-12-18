// Answer matching for typed answers, shared by every language.
//
// A typed answer counts as correct when, after normalising both sides, it equals
// the exercise's correct answer or one of its accepted alternatives. Normalising
// is forgiving about things a learner can't easily type or doesn't matter:
//   - case, extra spaces, punctuation (? ! . , " … ' ’ ʼ -)
//   - accents and tone marks (á à â ã ā, ẹ ọ ṣ, ụ ị, ë …)
//   - special letters: ɛ→e, ɔ→o, ƙ→k, ɗ→d, ɓ→b, ʋ→u, ŋ→ng, ƴ→y
//   - trailing "..." in sentence frames like "My name is..."
// It never accepts a different word, unlike the old Igbo lookup table.

import { hasEthiopic, latinSkeleton, toLatin } from './ethiopic';

const SPECIAL_LETTERS: Record<string, string> = {
  'ɛ': 'e', 'ɔ': 'o', 'ƙ': 'k', 'ɗ': 'd', 'ɓ': 'b', 'ʋ': 'u', 'ŋ': 'ng', 'ƴ': 'y',
  'ı': 'i', 'ø': 'o', 'æ': 'ae', 'ß': 'ss',
};

export function normalizeAnswer(text: string): string {
  return (text ?? '')
    .toLowerCase()
    .normalize('NFD')
    .replace(/\p{M}/gu, '')                       // accents, tone marks, dots below
    .replace(/[ɛɔƙɗɓʋŋƴıøæß]/g, ch => SPECIAL_LETTERS[ch] ?? ch)
    .replace(/[‘’ʼ'`´]/g, '')                     // apostrophes / glottal marks
    .replace(/[-–—_/]/g, ' ')                      // hyphens and slashes → space
    .replace(/[.,!?¿¡;:"“”«»…()[\]።፣፤፧፡]/g, ' ') // punctuation (also Ge'ez ። ፣ ፤ ፧ ፡)
    .replace(/\s+/g, ' ')
    .trim();
}

export function checkAnswer(
  userAnswer: string,
  correctAnswer: string,
  acceptedAnswers: string[] = [],
): boolean {
  const user = normalizeAnswer(userAnswer);
  if (!user) return false;
  const squash = (t: string) => t.replace(/ /g, '');   // "ma a salama" = "Ma'a salama"
  return [correctAnswer, ...acceptedAnswers].some(ans => {
    const a = normalizeAnswer(ans);
    if (a === user || squash(a) === squash(user)) return true;
    // Amharic (12/17): the answer is Ge'ez, the learner may type Latin (selam, amesegnalehu): compare the consonants
    // of both in Latin, so spelling variants of the vowels (ameseginalehu, amesegenalew) count too
    if (hasEthiopic(ans)) {
      const sk = (t: string) => latinSkeleton(toLatin(t));
      const target = sk(ans);
      return target.length > 0 && sk(userAnswer) === target;
    }
    return false;
  });
}
