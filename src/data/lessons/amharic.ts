import { Lesson } from '../../types';

export const amharicLessons: Lesson[] = [
  // Stage 1, Mission 1: Basic Greetings
  {
    id: 'am-vocab-1-1',
    stageId: 'amharic-stage-1',
    lessonNumber: 1,
    type: 'vocabulary',
    title: 'Basic Greetings',
    titleFr: 'Salutations de base',
    xpReward: 10,
    exercises: [
      {
        id: 'am-v1-1-1',
        type: 'multiple-choice',
        question: 'How do you say "Hello" in Amharic?',
        questionFr: 'Comment dit-on "Bonjour" en Amharique?',
        correctAnswer: 'Selam',
        correctAnswerFr: 'Selam',
        options: ['Selam', 'Dehna hun', 'Yikirta', 'Endemin ameshih?']
      },
      {
        id: 'am-v1-1-2',
        type: 'multiple-choice',
        question: 'What does "Selam" mean?',
        questionFr: 'Que signifie "Selam"?',
        correctAnswer: 'Hello',
        correctAnswerFr: 'Bonjour',
        options: ['Hello', 'Goodbye', 'Thank you', 'Please'],
        optionsFr: ['Bonjour', 'Au revoir', 'Merci', 'S\'il vous plaît']
      },
      {
        id: 'am-v1-1-3',
        type: 'type-answer',
        question: 'Type the Amharic word for "Goodbye"',
        questionFr: 'Tapez le mot Amharique pour "Au revoir"',
        correctAnswer: 'Dehna hun',
        correctAnswerFr: 'Dehna hun'
      },
      {
        id: 'am-v1-1-4',
        type: 'multiple-choice',
        question: 'What is "Good morning" in Amharic?',
        questionFr: 'Comment dit-on "Bonjour" (matin) en Amharique?',
        correctAnswer: 'Endemin aderu',
        correctAnswerFr: 'Endemin aderu',
        options: ['Endemin aderu', 'Dehna negn', 'Minim aydelem', 'Mnalbat']
      },
      {
        id: 'am-v1-1-5',
        type: 'multiple-choice',
        question: '"Endemin neh?" means:',
        questionFr: '"Endemin neh?" signifie:',
        correctAnswer: 'How are you?',
        correctAnswerFr: 'Comment allez-vous?',
        options: ['Hello', 'How are you?', 'Thank you', 'Goodbye'],
        optionsFr: ['Bonjour', 'Comment allez-vous?', 'Merci', 'Au revoir']
      },
      {
        id: 'am-v1-1-6',
        type: 'type-answer',
        question: 'Type "Thank you" in Amharic',
        questionFr: 'Tapez "Merci" en Amharique',
        correctAnswer: 'Ameseginalehu',
        correctAnswerFr: 'Ameseginalehu'
      },
      {
        id: 'am-v1-1-7',
        type: 'multiple-choice',
        question: 'What is "Please" in Amharic?',
        questionFr: 'Comment dit-on "S\'il vous plaît" en Amharique?',
        correctAnswer: 'Ebakeh',
        correctAnswerFr: 'Ebakeh',
        options: ['Ebakeh', 'Behuala enegenagnalen', 'Ay', 'Dehna hun']
      },
      {
        id: 'am-v1-1-8',
        type: 'multiple-choice',
        question: 'How do you respond to "Endemin neh?"?',
        questionFr: 'Comment répondez-vous à "Endemin neh?"?',
        correctAnswer: 'Dehna negn',
        correctAnswerFr: 'Dehna negn',
        options: ['Dehna negn', 'Algebagnim', 'Ameseginalehu', 'Behuala enegenagnalen']
      },
      {
        id: 'am-v1-1-9',
        type: 'type-answer',
        question: 'Type "Excuse me" in Amharic',
        questionFr: 'Tapez "Excusez-moi" en Amharique',
        correctAnswer: 'Yikirta',
        correctAnswerFr: 'Yikirta'
      },
      {
        id: 'am-v1-1-10',
        type: 'multiple-choice',
        question: 'What is "Sorry" in Amharic?',
        questionFr: 'Comment dit-on "Désolé" en Amharique?',
        correctAnswer: 'Aznalehu',
        correctAnswerFr: 'Aznalehu',
        options: ['Aznalehu', 'Awo', 'Selam', 'Dehna negn']
      },
      {
        id: 'am-v1-1-11',
        type: 'multiple-choice',
        question: 'How do you say "Nice to meet you" in Amharic?',
        questionFr: 'Comment dit-on "Ravi de vous rencontrer" en Amharique?',
        correctAnswer: 'Tewawekin dess bilognal',
        correctAnswerFr: 'Tewawekin dess bilognal',
        options: ['Tewawekin dess bilognal', 'Endemin aderu', 'Aznalehu', 'Awo']
      },
      {
        id: 'am-v1-1-12',
        type: 'type-answer',
        question: 'Type "See you later" in Amharic',
        questionFr: 'Tapez "À bientôt" en Amharique',
        correctAnswer: 'Behuala enegenagnalen',
        correctAnswerFr: 'Behuala enegenagnalen'
      },
      {
        id: 'am-v1-1-13',
        type: 'multiple-choice',
        question: 'What is "You\'re welcome" in Amharic?',
        questionFr: 'Comment dit-on "De rien" en Amharique?',
        correctAnswer: 'Minim aydelem',
        correctAnswerFr: 'Minim aydelem',
        options: ['Minim aydelem', 'Alawkim', 'Ebakeh', 'Behuala enegenagnalen']
      },
      {
        id: 'am-v1-1-14',
        type: 'multiple-choice',
        question: 'How do you say "Good evening" in Amharic?',
        questionFr: 'Comment dit-on "Bonsoir" en Amharique?',
        correctAnswer: 'Endemin ameshih?',
        correctAnswerFr: 'Endemin ameshih?',
        acceptedAnswers: ['Endemin amesh'],
        options: ['Endemin ameshih?', 'Yikirta', 'Dehna eder', 'Alawkim']
      },
      {
        id: 'am-v1-1-15',
        type: 'type-answer',
        question: 'Type "Good night" in Amharic',
        questionFr: 'Tapez "Bonne nuit" en Amharique',
        correctAnswer: 'Dehna eder',
        correctAnswerFr: 'Dehna eder'
      },
      {
        id: 'am-v1-1-16',
        type: 'multiple-choice',
        question: 'What is "Yes" in Amharic?',
        questionFr: 'Comment dit-on "Oui" en Amharique?',
        correctAnswer: 'Awo',
        correctAnswerFr: 'Awo',
        options: ['Awo', 'Ameseginalehu', 'Tewawekin dess bilognal', 'Ay']
      },
      {
        id: 'am-v1-1-17',
        type: 'multiple-choice',
        question: 'How do you say "No" in Amharic?',
        questionFr: 'Comment dit-on "Non" en Amharique?',
        correctAnswer: 'Ay',
        correctAnswerFr: 'Ay',
        options: ['Ay', 'Minim aydelem', 'Algebagnim', 'Ameseginalehu']
      },
      {
        id: 'am-v1-1-18',
        type: 'type-answer',
        question: 'Type "Maybe" in Amharic',
        questionFr: 'Tapez "Peut-être" en Amharique',
        correctAnswer: 'Mnalbat',
        correctAnswerFr: 'Mnalbat'
      },
      {
        id: 'am-v1-1-19',
        type: 'multiple-choice',
        question: 'What is "I don\'t understand" in Amharic?',
        questionFr: 'Comment dit-on "Je ne comprends pas" en Amharique?',
        correctAnswer: 'Algebagnim',
        correctAnswerFr: 'Algebagnim',
        options: ['Algebagnim', 'Aznalehu', 'Dehna eder', 'Selam']
      },
      {
        id: 'am-v1-1-20',
        type: 'multiple-choice',
        question: 'How do you say "I don\'t know" in Amharic?',
        questionFr: 'Comment dit-on "Je ne sais pas" en Amharique?',
        correctAnswer: 'Alawkim',
        correctAnswerFr: 'Alawkim',
        options: ['Alawkim', 'Ay', 'Endemin aderu', 'Aznalehu']
      }
    ]
  },
  // Stage 1, Mission 2: Common Phrases
  {
    id: 'am-vocab-1-2',
    stageId: 'amharic-stage-1',
    lessonNumber: 2,
    type: 'vocabulary',
    title: 'Common Phrases',
    titleFr: 'Phrases courantes',
    xpReward: 10,
    exercises: [
      {
        id: 'am-v1-2-1',
        type: 'multiple-choice',
        question: 'How do you say "What is your name?" in Amharic?',
        questionFr: 'Comment dit-on "Comment vous appelez-vous?" en Amharique?',
        correctAnswer: 'Simih man new?',
        correctAnswerFr: 'Simih man new?',
        acceptedAnswers: ['Simeh man naw?'],
        options: ['Simih man new?', 'Sirah min dinew?', 'Lirdagn tichilaleh?', 'Gebagn']
      },
      {
        id: 'am-v1-2-2',
        type: 'type-answer',
        question: 'Type "My name is..." in Amharic',
        questionFr: 'Tapez "Je m\'appelle..." en Amharique',
        correctAnswer: 'Sime ... new',
        correctAnswerFr: 'Sime ... new',
        acceptedAnswers: ['Sime... naw']
      },
      {
        id: 'am-v1-2-3',
        type: 'multiple-choice',
        question: 'What is "Where are you from?" in Amharic?',
        questionFr: 'Comment dit-on "D\'où venez-vous?" en Amharique?',
        correctAnswer: 'Ke yet neh?',
        correctAnswerFr: 'Ke yet neh?',
        options: ['Ke yet neh?', 'Ke ... negn', 'Sirah min dinew?', 'Lirdagn tichilaleh?']
      },
      {
        id: 'am-v1-2-4',
        type: 'type-answer',
        question: 'Type "I am from..." in Amharic',
        questionFr: 'Tapez "Je viens de..." en Amharique',
        correctAnswer: 'Ke ... negn',
        correctAnswerFr: 'Ke ... negn'
      },
      {
        id: 'am-v1-2-5',
        type: 'multiple-choice',
        question: 'How do you say "How old are you?" in Amharic?',
        questionFr: 'Comment dit-on "Quel âge avez-vous?" en Amharique?',
        correctAnswer: 'Edmeh sint new?',
        correctAnswerFr: 'Edmeh sint new?',
        options: ['Edmeh sint new?', 'Kes bileh tenager', 'Ke yet neh?', 'Sirah min dinew?']
      },
      {
        id: 'am-v1-2-6',
        type: 'type-answer',
        question: 'Type "I am ... years old" in Amharic',
        questionFr: 'Tapez "J\'ai ... ans" en Amharique',
        correctAnswer: 'Edme ... new',
        correctAnswerFr: 'Edme ... new'
      },
      {
        id: 'am-v1-2-7',
        type: 'multiple-choice',
        question: 'What is "Where do you live?" in Amharic?',
        questionFr: 'Comment dit-on "Où habitez-vous?" en Amharique?',
        correctAnswer: 'Yet tinoraleh?',
        correctAnswerFr: 'Yet tinoraleh?',
        options: ['Yet tinoraleh?', 'Amarigna bedenb alchilim', 'Kes bileh tenager', 'Ke yet neh?']
      },
      {
        id: 'am-v1-2-8',
        type: 'type-answer',
        question: 'Type "I live in..." in Amharic',
        questionFr: 'Tapez "J\'habite à..." en Amharique',
        correctAnswer: '... enoralehu',
        correctAnswerFr: '... enoralehu'
      },
      {
        id: 'am-v1-2-9',
        type: 'multiple-choice',
        question: 'How do you say "What do you do?" in Amharic?',
        questionFr: 'Comment dit-on "Que faites-vous?" en Amharique?',
        correctAnswer: 'Sirah min dinew?',
        correctAnswerFr: 'Sirah min dinew?',
        options: ['Sirah min dinew?', 'Yet tinoraleh?', 'Amarigna bedenb alchilim', 'Kes bileh tenager']
      },
      {
        id: 'am-v1-2-10',
        type: 'type-answer',
        question: 'Type "I am a student" in Amharic',
        questionFr: 'Tapez "Je suis étudiant" en Amharique',
        correctAnswer: 'Temari negn',
        correctAnswerFr: 'Temari negn'
      },
      {
        id: 'am-v1-2-11',
        type: 'multiple-choice',
        question: 'What is "I am learning Amharic" in Amharic?',
        questionFr: 'Comment dit-on "J\'apprends l\'Amharique" en Amharique?',
        correctAnswer: 'Amarigna eyetemarku new',
        correctAnswerFr: 'Amarigna eyetemarku new',
        options: ['Amarigna eyetemarku new', 'Sime ... new', 'Yet tinoraleh?', 'Amarigna bedenb alchilim']
      },
      {
        id: 'am-v1-2-12',
        type: 'type-answer',
        question: 'Type "I speak a little Amharic" in Amharic',
        questionFr: 'Tapez "Je parle un peu Amharique" en Amharique',
        correctAnswer: 'Tinish Amarigna echilalehu',
        correctAnswerFr: 'Tinish Amarigna echilalehu'
      },
      {
        id: 'am-v1-2-13',
        type: 'multiple-choice',
        question: 'How do you say "I don\'t speak Amharic well" in Amharic?',
        questionFr: 'Comment dit-on "Je ne parle pas bien Amharique" en Amharique?',
        correctAnswer: 'Amarigna bedenb alchilim',
        correctAnswerFr: 'Amarigna bedenb alchilim',
        options: ['Amarigna bedenb alchilim', 'Indegena tinagraleh?', 'Sime ... new', 'Yet tinoraleh?']
      },
      {
        id: 'am-v1-2-14',
        type: 'type-answer',
        question: 'Type "Can you help me?" in Amharic',
        questionFr: 'Tapez "Pouvez-vous m\'aider?" en Amharique',
        correctAnswer: 'Lirdagn tichilaleh?',
        correctAnswerFr: 'Lirdagn tichilaleh?'
      },
      {
        id: 'am-v1-2-15',
        type: 'multiple-choice',
        question: 'What is "Of course" in Amharic?',
        questionFr: 'Comment dit-on "Bien sûr" en Amharique?',
        correctAnswer: 'Bergit',
        correctAnswerFr: 'Bergit',
        options: ['Bergit', 'Amarigna eyetemarku new', 'Indegena tinagraleh?', 'Sime ... new']
      },
      {
        id: 'am-v1-2-16',
        type: 'multiple-choice',
        question: 'How do you say "I need help" in Amharic?',
        questionFr: 'Comment dit-on "J\'ai besoin d\'aide" en Amharique?',
        correctAnswer: 'Irdata yasfeligegnal',
        correctAnswerFr: 'Irdata yasfeligegnal',
        options: ['Irdata yasfeligegnal', 'Gebagn', 'Ke ... negn', 'Sirah min dinew?']
      },
      {
        id: 'am-v1-2-17',
        type: 'type-answer',
        question: 'Type "Can you repeat that?" in Amharic',
        questionFr: 'Tapez "Pouvez-vous répéter?" en Amharique',
        correctAnswer: 'Indegena tinagraleh?',
        correctAnswerFr: 'Indegena tinagraleh?'
      },
      {
        id: 'am-v1-2-18',
        type: 'multiple-choice',
        question: 'What is "Speak slowly" in Amharic?',
        questionFr: 'Comment dit-on "Parlez lentement" en Amharique?',
        correctAnswer: 'Kes bileh tenager',
        correctAnswerFr: 'Kes bileh tenager',
        options: ['Kes bileh tenager', 'Amarigna bedenb alchilim', 'Gebagn', 'Ke ... negn']
      },
      {
        id: 'am-v1-2-19',
        type: 'type-answer',
        question: 'Type "I understand" in Amharic',
        questionFr: 'Tapez "Je comprends" en Amharique',
        correctAnswer: 'Gebagn',
        correctAnswerFr: 'Gebagn'
      },
      {
        id: 'am-v1-2-20',
        type: 'multiple-choice',
        question: 'How do you say "That\'s correct" in Amharic?',
        questionFr: 'Comment dit-on "C\'est correct" en Amharique?',
        correctAnswer: 'Lik new',
        correctAnswerFr: 'Lik new',
        options: ['Lik new', '... enoralehu', 'Amarigna bedenb alchilim', 'Kes bileh tenager']
      }
    ]
  }
];
