import { Lesson } from '../../types';

export const wolofLessons: Lesson[] = [
  // Stage 1, Mission 1: Basic Greetings
  {
    id: 'wo-vocab-1-1',
    stageId: 'wolof-stage-1',
    lessonNumber: 1,
    type: 'vocabulary',
    title: 'Basic Greetings',
    titleFr: 'Salutations de base',
    xpReward: 10,
    exercises: [
      {
        id: 'wo-v1-1-1',
        type: 'multiple-choice',
        question: 'How do you say "Hello" in Wolof?',
        questionFr: 'Comment dit-on "Bonjour" en Wolof?',
        correctAnswer: 'Salaam aleekum',
        correctAnswerFr: 'Salaam aleekum',
        options: ['Salaam aleekum', 'Ba beneen yoon', 'Baal ma', 'Fanaanal ak jàmm']
      },
      {
        id: 'wo-v1-1-2',
        type: 'multiple-choice',
        question: 'What does "Salaam aleekum" mean?',
        questionFr: 'Que signifie "Salaam aleekum"?',
        correctAnswer: 'Hello',
        correctAnswerFr: 'Bonjour',
        options: ['Hello', 'Goodbye', 'Thank you', 'Please'],
        optionsFr: ['Bonjour', 'Au revoir', 'Merci', 'S\'il vous plaît']
      },
      {
        id: 'wo-v1-1-3',
        type: 'type-answer',
        question: 'Type the Wolof word for "Goodbye"',
        questionFr: 'Tapez le mot Wolof pour "Au revoir"',
        correctAnswer: 'Ba beneen yoon',
        correctAnswerFr: 'Ba beneen yoon',
        acceptedAnswers: ['Mangi dem']
      },
      {
        id: 'wo-v1-1-4',
        type: 'multiple-choice',
        question: 'What is "Good morning" in Wolof?',
        questionFr: 'Comment dit-on "Bonjour" (matin) en Wolof?',
        correctAnswer: 'Jàmm nga fanaane?',
        correctAnswerFr: 'Jàmm nga fanaane?',
        options: ['Jàmm nga fanaane?', 'Baal ma', 'Fanaanal ak jàmm', 'Xawma']
      },
      {
        id: 'wo-v1-1-5',
        type: 'multiple-choice',
        question: '"Nanga def?" means:',
        questionFr: '"Nanga def?" signifie:',
        correctAnswer: 'How are you?',
        correctAnswerFr: 'Comment allez-vous?',
        options: ['Hello', 'How are you?', 'Thank you', 'Goodbye'],
        optionsFr: ['Bonjour', 'Comment allez-vous?', 'Merci', 'Au revoir']
      },
      {
        id: 'wo-v1-1-6',
        type: 'type-answer',
        question: 'Type "Thank you" in Wolof',
        questionFr: 'Tapez "Merci" en Wolof',
        correctAnswer: 'Jërëjëf',
        correctAnswerFr: 'Jërëjëf',
        acceptedAnswers: ['Jërejëf', 'Jerejef']
      },
      {
        id: 'wo-v1-1-7',
        type: 'multiple-choice',
        question: 'What is "Please" in Wolof?',
        questionFr: 'Comment dit-on "S\'il vous plaît" en Wolof?',
        correctAnswer: 'Bu la neexee',
        correctAnswerFr: 'Bu la neexee',
        options: ['Bu la neexee', 'Fanaanal ak jàmm', 'Xawma', 'Maa ngi fi']
      },
      {
        id: 'wo-v1-1-8',
        type: 'multiple-choice',
        question: 'How do you respond to "Nanga def?"?',
        questionFr: 'Comment répondez-vous à "Nanga def?"?',
        correctAnswer: 'Maa ngi fi',
        correctAnswerFr: 'Maa ngi fi',
        acceptedAnswers: ['Mangi fi'],
        options: ['Maa ngi fi', 'Ba beneen yoon', 'Bég naa ci la xam', 'Waaw']
      },
      {
        id: 'wo-v1-1-9',
        type: 'type-answer',
        question: 'Type "Excuse me" in Wolof',
        questionFr: 'Tapez "Excusez-moi" en Wolof',
        correctAnswer: 'Baal ma',
        correctAnswerFr: 'Baal ma'
      },
      {
        id: 'wo-v1-1-10',
        type: 'multiple-choice',
        question: 'What is "Sorry" in Wolof?',
        questionFr: 'Comment dit-on "Désolé" en Wolof?',
        correctAnswer: 'Baal ma',
        correctAnswerFr: 'Baal ma',
        options: ['Baal ma', 'Xawma', 'Bu la neexee', 'Naka ngoon si?']
      },
      {
        id: 'wo-v1-1-11',
        type: 'multiple-choice',
        question: 'How do you say "Nice to meet you" in Wolof?',
        questionFr: 'Comment dit-on "Ravi de vous rencontrer" en Wolof?',
        correctAnswer: 'Bég naa ci la xam',
        correctAnswerFr: 'Bég naa ci la xam',
        options: ['Bég naa ci la xam', 'Baal ma', 'Waaw', 'Salaam aleekum']
      },
      {
        id: 'wo-v1-1-12',
        type: 'type-answer',
        question: 'Type "See you later" in Wolof',
        questionFr: 'Tapez "À bientôt" en Wolof',
        correctAnswer: 'Ba ci kanam',
        correctAnswerFr: 'Ba ci kanam'
      },
      {
        id: 'wo-v1-1-13',
        type: 'multiple-choice',
        question: 'What is "You\'re welcome" in Wolof?',
        questionFr: 'Comment dit-on "De rien" en Wolof?',
        correctAnswer: 'Ñoo ko bokk',
        correctAnswerFr: 'Ñoo ko bokk',
        options: ['Ñoo ko bokk', 'Bu la neexee', 'Naka ngoon si?', 'Dégguma']
      },
      {
        id: 'wo-v1-1-14',
        type: 'multiple-choice',
        question: 'How do you say "Good evening" in Wolof?',
        questionFr: 'Comment dit-on "Bonsoir" en Wolof?',
        correctAnswer: 'Naka ngoon si?',
        correctAnswerFr: 'Naka ngoon si?',
        options: ['Naka ngoon si?', 'Waaw', 'Salaam aleekum', 'Maa ngi fi']
      },
      {
        id: 'wo-v1-1-15',
        type: 'type-answer',
        question: 'Type "Good night" in Wolof',
        questionFr: 'Tapez "Bonne nuit" en Wolof',
        correctAnswer: 'Fanaanal ak jàmm',
        correctAnswerFr: 'Fanaanal ak jàmm'
      },
      {
        id: 'wo-v1-1-16',
        type: 'multiple-choice',
        question: 'What is "Yes" in Wolof?',
        questionFr: 'Comment dit-on "Oui" en Wolof?',
        correctAnswer: 'Waaw',
        correctAnswerFr: 'Waaw',
        options: ['Waaw', 'Ñoo ko bokk', 'Dégguma', 'Jërëjëf']
      },
      {
        id: 'wo-v1-1-17',
        type: 'multiple-choice',
        question: 'How do you say "No" in Wolof?',
        questionFr: 'Comment dit-on "Non" en Wolof?',
        correctAnswer: 'Déedéet',
        correctAnswerFr: 'Déedéet',
        options: ['Déedéet', 'Salaam aleekum', 'Maa ngi fi', 'Naka ngoon si?']
      },
      {
        id: 'wo-v1-1-18',
        type: 'type-answer',
        question: 'Type "Maybe" in Wolof',
        questionFr: 'Tapez "Peut-être" en Wolof',
        correctAnswer: 'Xéy na',
        correctAnswerFr: 'Xéy na'
      },
      {
        id: 'wo-v1-1-19',
        type: 'multiple-choice',
        question: 'What is "I don\'t understand" in Wolof?',
        questionFr: 'Comment dit-on "Je ne comprends pas" en Wolof?',
        correctAnswer: 'Dégguma',
        correctAnswerFr: 'Dégguma',
        options: ['Dégguma', 'Xéy na', 'Jërëjëf', 'Ba ci kanam']
      },
      {
        id: 'wo-v1-1-20',
        type: 'multiple-choice',
        question: 'How do you say "I don\'t know" in Wolof?',
        questionFr: 'Comment dit-on "Je ne sais pas" en Wolof?',
        correctAnswer: 'Xawma',
        correctAnswerFr: 'Xawma',
        options: ['Xawma', 'Maa ngi fi', 'Naka ngoon si?', 'Dégguma']
      }
    ]
  },
  // Stage 1, Mission 2: Common Phrases
  {
    id: 'wo-vocab-1-2',
    stageId: 'wolof-stage-1',
    lessonNumber: 2,
    type: 'vocabulary',
    title: 'Common Phrases',
    titleFr: 'Phrases courantes',
    xpReward: 10,
    exercises: [
      {
        id: 'wo-v1-2-1',
        type: 'multiple-choice',
        question: 'How do you say "What is your name?" in Wolof?',
        questionFr: 'Comment dit-on "Comment vous appelez-vous?" en Wolof?',
        correctAnswer: 'Naka nga tudd?',
        correctAnswerFr: 'Naka nga tudd?',
        options: ['Naka nga tudd?', 'Ban liggéey ngay def?', 'Ndax mën nga ma dimbali?', 'Dégg naa']
      },
      {
        id: 'wo-v1-2-2',
        type: 'type-answer',
        question: 'Type "My name is..." in Wolof',
        questionFr: 'Tapez "Je m\'appelle..." en Wolof',
        correctAnswer: 'Maa ngi tudd...',
        correctAnswerFr: 'Maa ngi tudd...'
      },
      {
        id: 'wo-v1-2-3',
        type: 'multiple-choice',
        question: 'What is "Where are you from?" in Wolof?',
        questionFr: 'Comment dit-on "D\'où venez-vous?" en Wolof?',
        correctAnswer: 'Fan nga jóge?',
        correctAnswerFr: 'Fan nga jóge?',
        options: ['Fan nga jóge?', 'Maa ngi jóge...', 'Ban liggéey ngay def?', 'Ndax mën nga ma dimbali?']
      },
      {
        id: 'wo-v1-2-4',
        type: 'type-answer',
        question: 'Type "I am from..." in Wolof',
        questionFr: 'Tapez "Je viens de..." en Wolof',
        correctAnswer: 'Maa ngi jóge...',
        correctAnswerFr: 'Maa ngi jóge...'
      },
      {
        id: 'wo-v1-2-5',
        type: 'multiple-choice',
        question: 'How do you say "How old are you?" in Wolof?',
        questionFr: 'Comment dit-on "Quel âge avez-vous?" en Wolof?',
        correctAnswer: 'Ñaata at nga am?',
        correctAnswerFr: 'Ñaata at nga am?',
        options: ['Ñaata at nga am?', 'Waxal ndànk', 'Fan nga jóge?', 'Ban liggéey ngay def?']
      },
      {
        id: 'wo-v1-2-6',
        type: 'type-answer',
        question: 'Type "I am ... years old" in Wolof',
        questionFr: 'Tapez "J\'ai ... ans" en Wolof',
        correctAnswer: 'Am naa ... at',
        correctAnswerFr: 'Am naa ... at'
      },
      {
        id: 'wo-v1-2-7',
        type: 'multiple-choice',
        question: 'What is "Where do you live?" in Wolof?',
        questionFr: 'Comment dit-on "Où habitez-vous?" en Wolof?',
        correctAnswer: 'Fan nga dëkk?',
        correctAnswerFr: 'Fan nga dëkk?',
        options: ['Fan nga dëkk?', 'Waxuma Wolof bu baax', 'Waxal ndànk', 'Fan nga jóge?']
      },
      {
        id: 'wo-v1-2-8',
        type: 'type-answer',
        question: 'Type "I live in..." in Wolof',
        questionFr: 'Tapez "J\'habite à..." en Wolof',
        correctAnswer: 'Maa ngi dëkk...',
        correctAnswerFr: 'Maa ngi dëkk...'
      },
      {
        id: 'wo-v1-2-9',
        type: 'multiple-choice',
        question: 'How do you say "What do you do?" in Wolof?',
        questionFr: 'Comment dit-on "Que faites-vous?" en Wolof?',
        correctAnswer: 'Ban liggéey ngay def?',
        correctAnswerFr: 'Ban liggéey ngay def?',
        options: ['Ban liggéey ngay def?', 'Fan nga dëkk?', 'Waxuma Wolof bu baax', 'Waxal ndànk']
      },
      {
        id: 'wo-v1-2-10',
        type: 'type-answer',
        question: 'Type "I am a student" in Wolof',
        questionFr: 'Tapez "Je suis étudiant" en Wolof',
        correctAnswer: 'Ndongo laa',
        correctAnswerFr: 'Ndongo laa'
      },
      {
        id: 'wo-v1-2-11',
        type: 'multiple-choice',
        question: 'What is "I am learning Wolof" in Wolof?',
        questionFr: 'Comment dit-on "J\'apprends le Wolof" en Wolof?',
        correctAnswer: 'Maa ngi jàng Wolof',
        correctAnswerFr: 'Maa ngi jàng Wolof',
        options: ['Maa ngi jàng Wolof', 'Maa ngi tudd...', 'Fan nga dëkk?', 'Waxuma Wolof bu baax']
      },
      {
        id: 'wo-v1-2-12',
        type: 'type-answer',
        question: 'Type "I speak a little Wolof" in Wolof',
        questionFr: 'Tapez "Je parle un peu Wolof" en Wolof',
        correctAnswer: 'Damay wax Wolof tuuti',
        correctAnswerFr: 'Damay wax Wolof tuuti'
      },
      {
        id: 'wo-v1-2-13',
        type: 'multiple-choice',
        question: 'How do you say "I don\'t speak Wolof well" in Wolof?',
        questionFr: 'Comment dit-on "Je ne parle pas bien Wolof" en Wolof?',
        correctAnswer: 'Waxuma Wolof bu baax',
        correctAnswerFr: 'Waxuma Wolof bu baax',
        options: ['Waxuma Wolof bu baax', 'Ndax mën nga ko waxaat?', 'Maa ngi tudd...', 'Fan nga dëkk?']
      },
      {
        id: 'wo-v1-2-14',
        type: 'type-answer',
        question: 'Type "Can you help me?" in Wolof',
        questionFr: 'Tapez "Pouvez-vous m\'aider?" en Wolof',
        correctAnswer: 'Ndax mën nga ma dimbali?',
        correctAnswerFr: 'Ndax mën nga ma dimbali?'
      },
      {
        id: 'wo-v1-2-15',
        type: 'multiple-choice',
        question: 'What is "Of course" in Wolof?',
        questionFr: 'Comment dit-on "Bien sûr" en Wolof?',
        correctAnswer: 'Waaw kay',
        correctAnswerFr: 'Waaw kay',
        options: ['Waaw kay', 'Maa ngi jàng Wolof', 'Ndax mën nga ko waxaat?', 'Maa ngi tudd...']
      },
      {
        id: 'wo-v1-2-16',
        type: 'multiple-choice',
        question: 'How do you say "I need help" in Wolof?',
        questionFr: 'Comment dit-on "J\'ai besoin d\'aide" en Wolof?',
        correctAnswer: 'Soxla naa ndimbal',
        correctAnswerFr: 'Soxla naa ndimbal',
        options: ['Soxla naa ndimbal', 'Dégg naa', 'Maa ngi jóge...', 'Ban liggéey ngay def?']
      },
      {
        id: 'wo-v1-2-17',
        type: 'type-answer',
        question: 'Type "Can you repeat that?" in Wolof',
        questionFr: 'Tapez "Pouvez-vous répéter?" en Wolof',
        correctAnswer: 'Ndax mën nga ko waxaat?',
        correctAnswerFr: 'Ndax mën nga ko waxaat?'
      },
      {
        id: 'wo-v1-2-18',
        type: 'multiple-choice',
        question: 'What is "Speak slowly" in Wolof?',
        questionFr: 'Comment dit-on "Parlez lentement" en Wolof?',
        correctAnswer: 'Waxal ndànk',
        correctAnswerFr: 'Waxal ndànk',
        options: ['Waxal ndànk', 'Waxuma Wolof bu baax', 'Dégg naa', 'Maa ngi jóge...']
      },
      {
        id: 'wo-v1-2-19',
        type: 'type-answer',
        question: 'Type "I understand" in Wolof',
        questionFr: 'Tapez "Je comprends" en Wolof',
        correctAnswer: 'Dégg naa',
        correctAnswerFr: 'Dégg naa'
      },
      {
        id: 'wo-v1-2-20',
        type: 'multiple-choice',
        question: 'How do you say "That\'s correct" in Wolof?',
        questionFr: 'Comment dit-on "C\'est correct" en Wolof?',
        correctAnswer: 'Dëgg la',
        correctAnswerFr: 'Dëgg la',
        options: ['Dëgg la', 'Maa ngi dëkk...', 'Waxuma Wolof bu baax', 'Waxal ndànk']
      }
    ]
  }
];
