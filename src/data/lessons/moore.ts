import { Lesson } from '../../types';

export const mooreLessons: Lesson[] = [
  // Stage 1, Mission 1: Basic Greetings
  {
    id: 'mo-vocab-1-1',
    stageId: 'moore-stage-1',
    lessonNumber: 1,
    type: 'vocabulary',
    title: 'Basic Greetings',
    titleFr: 'Salutations de base',
    xpReward: 10,
    exercises: [
      {
        id: 'mo-v1-1-1',
        type: 'multiple-choice',
        question: 'How do you say "Hello" in Moore?',
        questionFr: 'Comment dit-on "Bonjour" en Moore?',
        correctAnswer: 'Ne y yibeoogo',
        correctAnswerFr: 'Ne y yibeoogo',
        acceptedAnswers: ['Ne y yibeogo'],
        options: ['Ne y yibeoogo', 'Barka', 'Ẽye', 'Laafi bala']
      },
      {
        id: 'mo-v1-1-2',
        type: 'multiple-choice',
        question: 'What does "Ne y yibeoogo" mean?',
        questionFr: 'Que signifie "Ne y yibeoogo"?',
        correctAnswer: 'Hello',
        correctAnswerFr: 'Bonjour',
        options: ['Hello', 'Goodbye', 'Thank you', 'Please'],
        optionsFr: ['Bonjour', 'Au revoir', 'Merci', 'S\'il vous plaît']
      },
      {
        id: 'mo-v1-1-4',
        type: 'multiple-choice',
        question: 'What is "Good morning" in Moore?',
        questionFr: 'Comment dit-on "Bonjour" (matin) en Moore?',
        correctAnswer: 'Ne y yibeoogo',
        correctAnswerFr: 'Ne y yibeoogo',
        acceptedAnswers: ['Ne y yibeogo'],
        options: ['Ne y yibeoogo', 'Ne y zaabre', 'M pa mi ye', 'Wẽnd na kõ yibeoogo']
      },
      {
        id: 'mo-v1-1-5',
        type: 'multiple-choice',
        question: '"Laafi bɛɛmé?" means:',
        questionFr: '"Laafi bɛɛmé?" signifie:',
        correctAnswer: 'How are you?',
        correctAnswerFr: 'Comment allez-vous?',
        options: ['Hello', 'How are you?', 'Thank you', 'Goodbye'],
        optionsFr: ['Bonjour', 'Comment allez-vous?', 'Merci', 'Au revoir']
      },
      {
        id: 'mo-v1-1-6',
        type: 'type-answer',
        question: 'Type "Thank you" in Moore',
        questionFr: 'Tapez "Merci" en Moore',
        correctAnswer: 'Barka',
        correctAnswerFr: 'Barka'
      },
      {
        id: 'mo-v1-1-8',
        type: 'multiple-choice',
        question: 'How do you respond to "Laafi bɛɛmé?"?',
        questionFr: 'Comment répondez-vous à "Laafi bɛɛmé?"?',
        correctAnswer: 'Laafi bala',
        correctAnswerFr: 'Laafi bala',
        options: ['Laafi bala', 'Wẽnd na kõ yibeoogo', 'Ne y yibeoogo', 'Ẽye']
      },
      {
        id: 'mo-v1-1-10',
        type: 'multiple-choice',
        question: 'What is "Sorry" in Moore?',
        questionFr: 'Comment dit-on "Désolé" en Moore?',
        correctAnswer: 'Sugri',
        correctAnswerFr: 'Sugri',
        options: ['Sugri', 'Ne y yibeoogo', 'Ẽye', 'Barka']
      },
      {
        id: 'mo-v1-1-14',
        type: 'multiple-choice',
        question: 'How do you say "Good evening" in Moore?',
        questionFr: 'Comment dit-on "Bonsoir" en Moore?',
        correctAnswer: 'Ne y zaabre',
        correctAnswerFr: 'Ne y zaabre',
        options: ['Ne y zaabre', 'Barka', 'Ayo', 'Laafi bala']
      },
      {
        id: 'mo-v1-1-15',
        type: 'type-answer',
        question: 'Type "Good night" in Moore',
        questionFr: 'Tapez "Bonne nuit" en Moore',
        correctAnswer: 'Wẽnd na kõ yibeoogo',
        correctAnswerFr: 'Wẽnd na kõ yibeoogo'
      },
      {
        id: 'mo-v1-1-16',
        type: 'multiple-choice',
        question: 'What is "Yes" in Moore?',
        questionFr: 'Comment dit-on "Oui" en Moore?',
        correctAnswer: 'Ẽye',
        correctAnswerFr: 'Ẽye',
        options: ['Ẽye', 'Ayo', 'Laafi bala', 'M pa wʋmd ye']
      },
      {
        id: 'mo-v1-1-17',
        type: 'multiple-choice',
        question: 'How do you say "No" in Moore?',
        questionFr: 'Comment dit-on "Non" en Moore?',
        correctAnswer: 'Ayo',
        correctAnswerFr: 'Ayo',
        options: ['Ayo', 'Ne y zaabre', 'Ne y yibeoogo', 'Wẽnd na kõ yibeoogo']
      },
      {
        id: 'mo-v1-1-19',
        type: 'multiple-choice',
        question: 'What is "I don\'t understand" in Moore?',
        questionFr: 'Comment dit-on "Je ne comprends pas" en Moore?',
        correctAnswer: 'M pa wʋmd ye',
        correctAnswerFr: 'M pa wʋmd ye',
        options: ['M pa wʋmd ye', 'Ne y yibeoogo', 'Wẽnd na kõ yibeoogo', 'Barka']
      },
      {
        id: 'mo-v1-1-20',
        type: 'multiple-choice',
        question: 'How do you say "I don\'t know" in Moore?',
        questionFr: 'Comment dit-on "Je ne sais pas" en Moore?',
        correctAnswer: 'M pa mi ye',
        correctAnswerFr: 'M pa mi ye',
        options: ['M pa mi ye', 'Ayo', 'Sugri', 'M pa wʋmd ye']
      }
    ]
  },
  // Stage 1, Mission 2: Common Phrases
  {
    id: 'mo-vocab-1-2',
    stageId: 'moore-stage-1',
    lessonNumber: 2,
    type: 'vocabulary',
    title: 'Common Phrases',
    titleFr: 'Phrases courantes',
    xpReward: 10,
    exercises: [
      {
        id: 'mo-v1-2-1',
        type: 'multiple-choice',
        question: 'How do you say "What is your name?" in Moore?',
        questionFr: 'Comment dit-on "Comment vous appelez-vous?" en Moore?',
        correctAnswer: 'Fo yʋʋr la boe?',
        correctAnswerFr: 'Fo yʋʋr la boe?',
        options: ['Fo yʋʋr la boe?', 'M yʋʋr la...']
      },
      {
        id: 'mo-v1-2-2',
        type: 'type-answer',
        question: 'Type "My name is..." in Moore',
        questionFr: 'Tapez "Je m\'appelle..." en Moore',
        correctAnswer: 'M yʋʋr la...',
        correctAnswerFr: 'M yʋʋr la...'
      }
    ]
  }
];
