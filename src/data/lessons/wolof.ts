import { Lesson } from '../../types';

export const wolofLessons: Lesson[] = [
  // >>> new course (art/lessons/wolof_*.py): stage blocks in order
  // >>> stage-1 (art/lessons/wolof_stage1.py)
  {
    "id": "wo-lesson-1",
    "stageId": "wolof-stage-1",
    "lessonNumber": 1,
    "type": "vocabulary",
    "title": "Salaam aleekum! Meet Moodu and Awa",
    "titleFr": "Salaam aleekum ! Rencontre Moodu et Awa",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-l1-q1",
        "type": "multiple-choice",
        "question": "Moodu waves at you across the street. What is he saying?",
        "questionFr": "Moodu te fait signe de l'autre côté de la rue. Que dit-il ?",
        "correctAnswer": "Hello",
        "options": [
          "Hello",
          "Goodbye",
          "Thank you",
          "Please"
        ],
        "correctAnswerFr": "Bonjour",
        "optionsFr": [
          "Bonjour",
          "Au revoir",
          "Merci",
          "S'il te plaît"
        ],
        "explain": "\"Salaam aleekum!\" = hello. You answer \"Maalekum salaam!\"",
        "explainFr": "« Salaam aleekum ! » = bonjour. Tu réponds « Maalekum salaam ! »",
        "talk": {
          "who": "ugo",
          "line": "Salaam aleekum!",
          "wave": true,
          "reply": "Maalekum salaam!"
        }
      },
      {
        "id": "wo-l1-q2",
        "type": "multiple-choice",
        "question": "What does \"Salaam aleekum\" mean?",
        "questionFr": "Que veut dire « Salaam aleekum » ?",
        "correctAnswer": "Hello",
        "options": [
          "What is your name?",
          "And you?",
          "Thank you",
          "Hello"
        ],
        "correctAnswerFr": "Bonjour",
        "optionsFr": [
          "Comment tu t'appelles ?",
          "Et toi ?",
          "Merci",
          "Bonjour"
        ],
        "explain": "\"Salaam aleekum\" = peace be with you: hello, to anyone. The answer is \"Maalekum salaam\".",
        "explainFr": "« Salaam aleekum » = la paix soit avec vous : bonjour, à tout le monde. On répond « Maalekum salaam »."
      },
      {
        "id": "wo-l1-q3",
        "type": "multiple-choice",
        "question": "What does \"Na nga def?\" mean?",
        "questionFr": "Que veut dire « Na nga def? » ?",
        "correctAnswer": "How are you?",
        "options": [
          "I am fine",
          "How are you?",
          "What is your name?",
          "Name"
        ],
        "correctAnswerFr": "Comment ça va ?",
        "optionsFr": [
          "Je vais bien",
          "Comment ça va ?",
          "Comment tu t'appelles ?",
          "Nom"
        ],
        "explain": "\"Na nga def?\" = how are you? Wolof \"you\" (nga) is the same for anyone.",
        "explainFr": "« Na nga def ? » = comment ça va ? Le « tu » wolof (nga) est le même pour tout le monde."
      },
      {
        "id": "wo-l1-q4",
        "type": "multiple-choice",
        "question": "Awa asks you something. What does she want to know?",
        "questionFr": "Awa te demande quelque chose. Que veut-elle savoir ?",
        "correctAnswer": "How you are",
        "options": [
          "How you are",
          "Your name",
          "Where you live",
          "Your age"
        ],
        "correctAnswerFr": "Comment tu vas",
        "optionsFr": [
          "Comment tu vas",
          "Ton nom",
          "Où tu habites",
          "Ton âge"
        ],
        "explain": "\"Na nga def?\" = how are you?",
        "explainFr": "« Na nga def ? » = comment ça va ?",
        "talk": {
          "who": "ada",
          "line": "Salaam aleekum! Na nga def?",
          "reply": "Maa ngi fi rekk!"
        }
      },
      {
        "id": "wo-l1-q5",
        "type": "multiple-choice",
        "question": "What does \"Maa ngi fi rekk\" mean?",
        "questionFr": "Que veut dire « Maa ngi fi rekk » ?",
        "correctAnswer": "I am fine",
        "options": [
          "And you?",
          "What is your name?",
          "I am fine",
          "Name"
        ],
        "correctAnswerFr": "Je vais bien",
        "optionsFr": [
          "Et toi ?",
          "Comment tu t'appelles ?",
          "Je vais bien",
          "Nom"
        ],
        "explain": "\"Maa ngi fi rekk\" = I am just here: the usual \"I am fine\".",
        "explainFr": "« Maa ngi fi rekk » = je suis juste là : le « je vais bien » de tous les jours."
      },
      {
        "id": "wo-l1-q6",
        "type": "multiple-choice",
        "question": "What does \"Yow nag?\" mean?",
        "questionFr": "Que veut dire « Yow nag? » ?",
        "correctAnswer": "And you?",
        "options": [
          "Name",
          "Thank you",
          "I am fine",
          "And you?"
        ],
        "correctAnswerFr": "Et toi ?",
        "optionsFr": [
          "Nom",
          "Merci",
          "Je vais bien",
          "Et toi ?"
        ],
        "explain": "\"Maa ngi fi rekk, yow nag?\" = I am fine, and you?",
        "explainFr": "« Maa ngi fi rekk, yow nag ? » = je vais bien, et toi ?"
      },
      {
        "id": "wo-l1-q7",
        "type": "type-answer",
        "question": "Answer Awa: tell her you are fine.",
        "questionFr": "Réponds à Awa : dis-lui que tu vas bien.",
        "correctAnswer": "Maa ngi fi rekk",
        "explain": "\"Maa ngi fi rekk\" = I am fine. You can add \"yow nag?\" = and you?",
        "explainFr": "« Maa ngi fi rekk » = je vais bien. Tu peux ajouter « yow nag ? » = et toi ?"
      },
      {
        "id": "wo-l1-q8",
        "type": "multiple-choice",
        "question": "What does \"Tur\" mean?",
        "questionFr": "Que veut dire « Tur » ?",
        "correctAnswer": "Name",
        "options": [
          "Hello",
          "How are you?",
          "Thank you",
          "Name"
        ],
        "correctAnswerFr": "Nom",
        "optionsFr": [
          "Bonjour",
          "Comment ça va ?",
          "Merci",
          "Nom"
        ],
        "explain": "\"Tur\" = Name.",
        "explainFr": "« Tur » = Nom."
      },
      {
        "id": "wo-l1-q9",
        "type": "multiple-choice",
        "question": "What does \"Naka nga tudd?\" mean?",
        "questionFr": "Que veut dire « Naka nga tudd? » ?",
        "correctAnswer": "What is your name?",
        "options": [
          "And you?",
          "How are you?",
          "What is your name?",
          "I am fine"
        ],
        "correctAnswerFr": "Comment tu t'appelles ?",
        "optionsFr": [
          "Et toi ?",
          "Comment ça va ?",
          "Comment tu t'appelles ?",
          "Je vais bien"
        ],
        "explain": "\"Naka nga tudd?\" = how are you called? (tudd = be called)",
        "explainFr": "« Naka nga tudd ? » = comment es-tu appelé ? (tudd = s'appeler)"
      },
      {
        "id": "wo-l1-q10",
        "type": "multiple-choice",
        "question": "What does Moodu ask you?",
        "questionFr": "Que te demande Moodu ?",
        "correctAnswer": "What is your name?",
        "options": [
          "What is your name?",
          "How are you?",
          "Where are you going?",
          "How old are you?"
        ],
        "correctAnswerFr": "Comment tu t'appelles ?",
        "optionsFr": [
          "Comment tu t'appelles ?",
          "Comment ça va ?",
          "Où vas-tu ?",
          "Quel âge as-tu ?"
        ],
        "talk": {
          "who": "ugo",
          "line": "Naka nga tudd?"
        }
      },
      {
        "id": "wo-l1-q11",
        "type": "type-answer",
        "question": "Answer Moodu with YOUR name: \"Maa ngi tudd…\"",
        "questionFr": "Réponds à Moodu avec TON prénom : « Maa ngi tudd… »",
        "correctAnswer": "Maa ngi tudd …",
        "explain": "Maa ngi tudd… = My name is … (maa ngi = I am, tudd = called).",
        "explainFr": "Maa ngi tudd… = Je m'appelle … (maa ngi = je suis, tudd = appelé).",
        "acceptPrefix": "Maa ngi tudd",
        "talk": {
          "who": "ugo",
          "line": "Naka nga tudd?",
          "reply": "Dalal ak jàmm, {name}!"
        }
      },
      {
        "id": "wo-l1-q12",
        "type": "multiple-choice",
        "question": "What does \"Jërëjëf\" mean?",
        "questionFr": "Que veut dire « Jërëjëf » ?",
        "correctAnswer": "Thank you",
        "options": [
          "Thank you",
          "And you?",
          "How are you?",
          "Hello"
        ],
        "correctAnswerFr": "Merci",
        "optionsFr": [
          "Merci",
          "Et toi ?",
          "Comment ça va ?",
          "Bonjour"
        ],
        "explain": "\"Jërëjëf\" = thank you. The answer is \"Ñoo ko bokk\" = we share it.",
        "explainFr": "« Jërëjëf » = merci. On répond « Ñoo ko bokk » = nous le partageons."
      },
      {
        "id": "wo-l1-q13",
        "type": "multiple-choice",
        "question": "How do you say \"I am fine\" in Wolof?",
        "questionFr": "Comment dit-on « Je vais bien » en wolof ?",
        "correctAnswer": "Maa ngi fi rekk",
        "options": [
          "Salaam aleekum",
          "Tur",
          "Maa ngi fi rekk",
          "Na nga def?"
        ],
        "explain": "\"Maa ngi fi rekk\" = I am just here: the usual \"I am fine\".",
        "explainFr": "« Maa ngi fi rekk » = je suis juste là : le « je vais bien » de tous les jours."
      },
      {
        "id": "wo-l1-q14",
        "type": "multiple-choice",
        "question": "What is Awa telling you?",
        "questionFr": "Que te dit Awa ?",
        "correctAnswer": "Her name",
        "options": [
          "Her name",
          "Her age",
          "Her town",
          "Her job"
        ],
        "correctAnswerFr": "Son prénom",
        "optionsFr": [
          "Son prénom",
          "Son âge",
          "Sa ville",
          "Son métier"
        ],
        "explain": "\"Maa ngi tudd Awa\" = my name is Awa.",
        "explainFr": "« Maa ngi tudd Awa » = je m'appelle Awa.",
        "talk": {
          "who": "ada",
          "line": "Maa ngi tudd Awa."
        }
      },
      {
        "id": "wo-l1-q15",
        "type": "multiple-choice",
        "question": "How do you say \"And you?\" in Wolof?",
        "questionFr": "Comment dit-on « Et toi ? » en wolof ?",
        "correctAnswer": "Yow nag?",
        "options": [
          "Tur",
          "Yow nag?",
          "Jërëjëf",
          "Naka nga tudd?"
        ],
        "explain": "\"Maa ngi fi rekk, yow nag?\" = I am fine, and you?",
        "explainFr": "« Maa ngi fi rekk, yow nag ? » = je vais bien, et toi ?"
      },
      {
        "id": "wo-l1-q16",
        "type": "multiple-choice",
        "question": "How do you say \"Name\" in Wolof?",
        "questionFr": "Comment dit-on « Nom » en wolof ?",
        "correctAnswer": "Tur",
        "options": [
          "Naka nga tudd?",
          "Yow nag?",
          "Tur",
          "Jërëjëf"
        ],
        "explain": "\"Tur\" = Name.",
        "explainFr": "« Tur » = Nom."
      },
      {
        "id": "wo-l1-q17",
        "type": "multiple-choice",
        "question": "In \"sama tur\", which word means \"my\"?",
        "questionFr": "Dans « sama tur », quel mot veut dire « mon » ?",
        "correctAnswer": "sama",
        "options": [
          "sama",
          "tur",
          "sa",
          "naka"
        ],
        "explain": "\"Sama\" = my, \"sa\" = your. In Wolof \"my\" comes BEFORE the thing: sama tur = my name (Igbo puts it after: aha m).",
        "explainFr": "« Sama » = mon, « sa » = ton. En wolof, « mon » vient AVANT la chose : sama tur = mon nom."
      },
      {
        "id": "wo-l1-q18",
        "type": "multiple-choice",
        "question": "How do you say \"Hello\" in Wolof?",
        "questionFr": "Comment dit-on « Bonjour » en wolof ?",
        "correctAnswer": "Salaam aleekum",
        "options": [
          "Salaam aleekum",
          "Maa ngi fi rekk",
          "Na nga def?",
          "Yow nag?"
        ],
        "explain": "\"Salaam aleekum\" = peace be with you: hello, to anyone. The answer is \"Maalekum salaam\".",
        "explainFr": "« Salaam aleekum » = la paix soit avec vous : bonjour, à tout le monde. On répond « Maalekum salaam »."
      },
      {
        "id": "wo-l1-q19",
        "type": "multiple-choice",
        "question": "How do you say \"How are you?\" in Wolof?",
        "questionFr": "Comment dit-on « Comment ça va ? » en wolof ?",
        "correctAnswer": "Na nga def?",
        "options": [
          "Na nga def?",
          "Jërëjëf",
          "Naka nga tudd?",
          "Maa ngi fi rekk"
        ],
        "explain": "\"Na nga def?\" = how are you? Wolof \"you\" (nga) is the same for anyone.",
        "explainFr": "« Na nga def ? » = comment ça va ? Le « tu » wolof (nga) est le même pour tout le monde."
      },
      {
        "id": "wo-l1-q20",
        "type": "multiple-choice",
        "question": "Awa gives you an orange. What do you say?",
        "questionFr": "Awa te donne une orange. Que dis-tu ?",
        "correctAnswer": "Jërëjëf",
        "options": [
          "Jërëjëf",
          "Salaam aleekum",
          "Maa ngi fi rekk",
          "Na nga def"
        ],
        "talk": {
          "who": "ada",
          "line": "Jëlal!",
          "reply": "Jërëjëf!"
        }
      }
    ]
  },
  {
    "id": "wo-lesson-2",
    "stageId": "wolof-stage-1",
    "lessonNumber": 2,
    "type": "vocabulary",
    "title": "In Awa's room: open, close, light",
    "titleFr": "Dans la chambre d'Awa : ouvrir, fermer, allumer",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-l2-q1",
        "type": "multiple-choice",
        "question": "What does \"Bunt\" mean?",
        "questionFr": "Que veut dire « Bunt » ?",
        "correctAnswer": "Door",
        "options": [
          "Close the door",
          "Put out the lamp",
          "Light (a lamp, a fire)",
          "Door"
        ],
        "correctAnswerFr": "Porte",
        "optionsFr": [
          "Ferme la porte",
          "Éteins la lampe",
          "Allume",
          "Porte"
        ],
        "explain": "\"Bunt\" = Door.",
        "explainFr": "« Bunt » = Porte."
      },
      {
        "id": "wo-l2-q2",
        "type": "multiple-choice",
        "question": "Awa asks you to do something. Tap it in her room.",
        "questionFr": "Awa te demande quelque chose. Touche-le dans sa chambre.",
        "correctAnswer": "Close the door",
        "options": [
          "Close the door",
          "Put out the lantern"
        ],
        "correctAnswerFr": "Fermer la porte",
        "optionsFr": [
          "Fermer la porte",
          "Éteindre la lanterne"
        ],
        "explain": "\"Su la neexee, tëjal bunt bi\" = please, close the door.",
        "explainFr": "« Su la neexee, tëjal bunt bi » = ferme la porte, s'il te plaît.",
        "scene": {
          "start": {
            "door": "open",
            "lamp": "on"
          },
          "line": "Su la neexee, tëjal bunt bi."
        }
      },
      {
        "id": "wo-l2-q3",
        "type": "multiple-choice",
        "question": "What does \"Lampa\" mean?",
        "questionFr": "Que veut dire « Lampa » ?",
        "correctAnswer": "Lamp",
        "options": [
          "Close the door",
          "Lamp",
          "House, home",
          "Light (a lamp, a fire)"
        ],
        "correctAnswerFr": "Lampe",
        "optionsFr": [
          "Ferme la porte",
          "Lampe",
          "Maison",
          "Allume"
        ],
        "explain": "\"Lampa\" = Lamp.",
        "explainFr": "« Lampa » = Lampe."
      },
      {
        "id": "wo-l2-q4",
        "type": "multiple-choice",
        "question": "What does \"Kër\" mean?",
        "questionFr": "Que veut dire « Kër » ?",
        "correctAnswer": "House, home",
        "options": [
          "Put out the lamp",
          "Lamp",
          "Close the door",
          "House, home"
        ],
        "correctAnswerFr": "Maison",
        "optionsFr": [
          "Éteins la lampe",
          "Lampe",
          "Ferme la porte",
          "Maison"
        ],
        "explain": "\"ë\" is a short \"uh\": KUHR.",
        "explainFr": "« ë » est un « e » court, comme dans « le » : KEUR."
      },
      {
        "id": "wo-l2-q5",
        "type": "multiple-choice",
        "question": "What does \"Ubbil\" mean?",
        "questionFr": "Que veut dire « Ubbil » ?",
        "correctAnswer": "Open",
        "options": [
          "Door",
          "Lamp",
          "Please",
          "Open"
        ],
        "correctAnswerFr": "Ouvre",
        "optionsFr": [
          "Porte",
          "Lampe",
          "S'il te plaît",
          "Ouvre"
        ],
        "explain": "\"Ubbi\" = open; \"-l\" makes it a command: ubbil!",
        "explainFr": "« Ubbi » = ouvrir ; « -l » en fait un ordre : ubbil !"
      },
      {
        "id": "wo-l2-q6",
        "type": "multiple-choice",
        "question": "Awa asks you to do something. Tap it in her room.",
        "questionFr": "Awa te demande quelque chose. Touche-le dans sa chambre.",
        "correctAnswer": "Put out the lantern",
        "options": [
          "Open the door",
          "Put out the lantern"
        ],
        "correctAnswerFr": "Éteindre la lanterne",
        "optionsFr": [
          "Ouvrir la porte",
          "Éteindre la lanterne"
        ],
        "explain": "\"Feyal lampa bi\" = put out the lamp.",
        "explainFr": "« Feyal lampa bi » = éteins la lampe.",
        "scene": {
          "start": {
            "door": "closed",
            "lamp": "on"
          },
          "line": "Feyal lampa bi."
        }
      },
      {
        "id": "wo-l2-q7",
        "type": "multiple-choice",
        "question": "What does \"Tëjal bunt bi\" mean?",
        "questionFr": "Que veut dire « Tëjal bunt bi » ?",
        "correctAnswer": "Close the door",
        "options": [
          "Close the door",
          "Door",
          "Put out the lamp",
          "Light (a lamp, a fire)"
        ],
        "correctAnswerFr": "Ferme la porte",
        "optionsFr": [
          "Ferme la porte",
          "Porte",
          "Éteins la lampe",
          "Allume"
        ],
        "explain": "\"Tëjal\" = close (tëj + -al); \"bunt bi\" = the door. \"Bi\" = the, after the word.",
        "explainFr": "« Tëjal » = ferme (tëj + -al) ; « bunt bi » = la porte. « Bi » = le, la, après le mot."
      },
      {
        "id": "wo-l2-q8",
        "type": "multiple-choice",
        "question": "What does \"Taalal\" mean?",
        "questionFr": "Que veut dire « Taalal » ?",
        "correctAnswer": "Light (a lamp, a fire)",
        "options": [
          "Close the door",
          "Open",
          "Light (a lamp, a fire)",
          "Door"
        ],
        "correctAnswerFr": "Allume",
        "optionsFr": [
          "Ferme la porte",
          "Ouvre",
          "Allume",
          "Porte"
        ],
        "explain": "\"Taalal\" = Light (a lamp, a fire).",
        "explainFr": "« Taalal » = Allume."
      },
      {
        "id": "wo-l2-q9",
        "type": "multiple-choice",
        "question": "What does \"Feyal lampa bi\" mean?",
        "questionFr": "Que veut dire « Feyal lampa bi » ?",
        "correctAnswer": "Put out the lamp",
        "options": [
          "House, home",
          "Put out the lamp",
          "Open",
          "Light (a lamp, a fire)"
        ],
        "correctAnswerFr": "Éteins la lampe",
        "optionsFr": [
          "Maison",
          "Éteins la lampe",
          "Ouvre",
          "Allume"
        ],
        "explain": "\"Fey\" = put out, switch off.",
        "explainFr": "« Fey » = éteindre."
      },
      {
        "id": "wo-l2-q10",
        "type": "multiple-choice",
        "question": "Awa asks you to do something. Tap it in her room.",
        "questionFr": "Awa te demande quelque chose. Touche-le dans sa chambre.",
        "correctAnswer": "Open the door",
        "options": [
          "Open the door",
          "Light the lantern"
        ],
        "correctAnswerFr": "Ouvrir la porte",
        "optionsFr": [
          "Ouvrir la porte",
          "Allumer la lanterne"
        ],
        "explain": "\"Ubbil bunt bi\" = open the door.",
        "explainFr": "« Ubbil bunt bi » = ouvre la porte.",
        "scene": {
          "start": {
            "door": "closed",
            "lamp": "off"
          },
          "line": "Su la neexee, ubbil bunt bi."
        }
      },
      {
        "id": "wo-l2-q11",
        "type": "multiple-choice",
        "question": "What does \"Su la neexee\" mean?",
        "questionFr": "Que veut dire « Su la neexee » ?",
        "correctAnswer": "Please",
        "options": [
          "Please",
          "Put out the lamp",
          "Open",
          "House, home"
        ],
        "correctAnswerFr": "S'il te plaît",
        "optionsFr": [
          "S'il te plaît",
          "Éteins la lampe",
          "Ouvre",
          "Maison"
        ],
        "explain": "\"Su la neexee\" = if it pleases you: please.",
        "explainFr": "« Su la neexee » = si cela te plaît : s'il te plaît."
      },
      {
        "id": "wo-l2-q12",
        "type": "multiple-choice",
        "question": "How do you say \"Light (a lamp, a fire)\" in Wolof?",
        "questionFr": "Comment dit-on « Allume » en wolof ?",
        "correctAnswer": "Taalal",
        "options": [
          "Su la neexee",
          "Ubbil",
          "Taalal",
          "Kër"
        ],
        "explain": "\"Taalal\" = Light (a lamp, a fire).",
        "explainFr": "« Taalal » = Allume."
      },
      {
        "id": "wo-l2-q13",
        "type": "multiple-choice",
        "question": "How do you say \"Open\" in Wolof?",
        "questionFr": "Comment dit-on « Ouvre » en wolof ?",
        "correctAnswer": "Ubbil",
        "options": [
          "Su la neexee",
          "Lampa",
          "Kër",
          "Ubbil"
        ],
        "explain": "\"Ubbi\" = open; \"-l\" makes it a command: ubbil!",
        "explainFr": "« Ubbi » = ouvrir ; « -l » en fait un ordre : ubbil !"
      },
      {
        "id": "wo-l2-q14",
        "type": "multiple-choice",
        "question": "Awa asks you to do something. Tap it in her room.",
        "questionFr": "Awa te demande quelque chose. Touche-le dans sa chambre.",
        "correctAnswer": "Light the lantern",
        "options": [
          "Close the door",
          "Light the lantern"
        ],
        "correctAnswerFr": "Allumer la lanterne",
        "optionsFr": [
          "Fermer la porte",
          "Allumer la lanterne"
        ],
        "explain": "\"Taalal lampa bi\" = light the lamp.",
        "explainFr": "« Taalal lampa bi » = allume la lampe.",
        "scene": {
          "start": {
            "door": "open",
            "lamp": "off"
          },
          "line": "Taalal lampa bi."
        }
      },
      {
        "id": "wo-l2-q15",
        "type": "multiple-choice",
        "question": "How do you say \"Door\" in Wolof?",
        "questionFr": "Comment dit-on « Porte » en wolof ?",
        "correctAnswer": "Bunt",
        "options": [
          "Kër",
          "Tëjal bunt bi",
          "Bunt",
          "Feyal lampa bi"
        ],
        "explain": "\"Bunt\" = Door.",
        "explainFr": "« Bunt » = Porte."
      },
      {
        "id": "wo-l2-q16",
        "type": "multiple-choice",
        "question": "How do you say \"House, home\" in Wolof?",
        "questionFr": "Comment dit-on « Maison » en wolof ?",
        "correctAnswer": "Kër",
        "options": [
          "Ubbil",
          "Tëjal bunt bi",
          "Bunt",
          "Kër"
        ],
        "explain": "\"ë\" is a short \"uh\": KUHR.",
        "explainFr": "« ë » est un « e » court, comme dans « le » : KEUR."
      },
      {
        "id": "wo-l2-q17",
        "type": "multiple-choice",
        "question": "Awa asks you to do something. Tap it in her room.",
        "questionFr": "Awa te demande quelque chose. Touche-le dans sa chambre.",
        "correctAnswer": "Close the door",
        "options": [
          "Close the door",
          "Light the lantern"
        ],
        "correctAnswerFr": "Fermer la porte",
        "optionsFr": [
          "Fermer la porte",
          "Allumer la lanterne"
        ],
        "explain": "The plain command: \"Tëjal bunt bi!\" = close the door! \"Su la neexee\" makes it polite.",
        "explainFr": "L'ordre simple : « Tëjal bunt bi ! » = ferme la porte ! « Su la neexee » le rend poli.",
        "scene": {
          "start": {
            "door": "open",
            "lamp": "off"
          },
          "line": "Tëjal bunt bi."
        }
      },
      {
        "id": "wo-l2-q18",
        "type": "multiple-choice",
        "question": "How do you say \"Lamp\" in Wolof?",
        "questionFr": "Comment dit-on « Lampe » en wolof ?",
        "correctAnswer": "Lampa",
        "options": [
          "Taalal",
          "Lampa",
          "Su la neexee",
          "Ubbil"
        ],
        "explain": "\"Lampa\" = Lamp.",
        "explainFr": "« Lampa » = Lampe."
      },
      {
        "id": "wo-l2-q19",
        "type": "multiple-choice",
        "question": "Awa says \"Jërëjëf!\" after you help her. What do you answer?",
        "questionFr": "Awa dit « Jërëjëf ! » après ton aide. Que réponds-tu ?",
        "correctAnswer": "Ñoo ko bokk",
        "options": [
          "Ñoo ko bokk",
          "Salaam aleekum",
          "Na nga def",
          "Feyal lampa bi"
        ],
        "explain": "\"Ñoo ko bokk\" = we share it: the usual answer to thank you.",
        "explainFr": "« Ñoo ko bokk » = nous le partageons : la réponse habituelle à merci.",
        "talk": {
          "who": "ada",
          "line": "Jërëjëf!",
          "reply": "Ñoo ko bokk!"
        }
      },
      {
        "id": "wo-l2-q20",
        "type": "multiple-choice",
        "question": "How do you say \"Close the door\" in Wolof?",
        "questionFr": "Comment dit-on « Ferme la porte » en wolof ?",
        "correctAnswer": "Tëjal bunt bi",
        "options": [
          "Feyal lampa bi",
          "Ubbil",
          "Taalal",
          "Tëjal bunt bi"
        ],
        "explain": "\"Tëjal\" = close (tëj + -al); \"bunt bi\" = the door. \"Bi\" = the, after the word.",
        "explainFr": "« Tëjal » = ferme (tëj + -al) ; « bunt bi » = la porte. « Bi » = le, la, après le mot."
      }
    ]
  },
  {
    "id": "wo-lesson-3",
    "stageId": "wolof-stage-1",
    "lessonNumber": 3,
    "type": "vocabulary",
    "title": "Baax na, dégg naa: the sounds of Wolof",
    "titleFr": "Baax na, dégg naa : les sons du wolof",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-l3-q1",
        "type": "multiple-choice",
        "question": "How is \"ñ\" said, as in \"ñaar\" (two)?",
        "questionFr": "Comment se dit « ñ », comme dans « ñaar » (deux) ?",
        "correctAnswer": "Like the ny in canyon",
        "options": [
          "Like the ny in canyon",
          "As \"n\" then \"g\"",
          "Like \"w\"",
          "It is silent"
        ],
        "correctAnswerFr": "Comme le gn de « montagne »",
        "optionsFr": [
          "Comme le gn de « montagne »",
          "« n » puis « g »",
          "Comme « w »",
          "Il est muet"
        ],
        "explain": "ñ = the ny of canyon: ÑAAR (two). And ŋ = the ng of sing, even at the start of a word.",
        "explainFr": "ñ = le gn de « montagne » : ÑAAR (deux). Et ŋ = le ng de « parking », même en début de mot."
      },
      {
        "id": "wo-l3-q2",
        "type": "multiple-choice",
        "question": "What does \"Baax na\" mean?",
        "questionFr": "Que veut dire « Baax na » ?",
        "correctAnswer": "It is good",
        "options": [
          "Stand up",
          "Say it again",
          "It is good",
          "I understand"
        ],
        "correctAnswerFr": "C'est bien",
        "optionsFr": [
          "Lève-toi",
          "Répète",
          "C'est bien",
          "Je comprends"
        ],
        "explain": "\"Baax\" = good, \"na\" = it is: baax na. The \"aa\" is long.",
        "explainFr": "« Baax » = bon, « na » = c'est : baax na. Le « aa » est long."
      },
      {
        "id": "wo-l3-q3",
        "type": "multiple-choice",
        "question": "What does \"Ndox\" mean?",
        "questionFr": "Que veut dire « Ndox » ?",
        "correctAnswer": "Water",
        "options": [
          "Say it again",
          "It is good",
          "I am hungry",
          "Water"
        ],
        "correctAnswerFr": "Eau",
        "optionsFr": [
          "Répète",
          "C'est bien",
          "J'ai faim",
          "Eau"
        ],
        "explain": "\"nd\" is one sound at the start: n-DOKH.",
        "explainFr": "« nd » est un seul son au début : n-DOKH."
      },
      {
        "id": "wo-l3-q4",
        "type": "multiple-choice",
        "question": "What does \"Dama xiif\" mean?",
        "questionFr": "Que veut dire « Dama xiif » ?",
        "correctAnswer": "I am hungry",
        "options": [
          "Say it again",
          "Stand up",
          "It is good",
          "I am hungry"
        ],
        "correctAnswerFr": "J'ai faim",
        "optionsFr": [
          "Répète",
          "Lève-toi",
          "C'est bien",
          "J'ai faim"
        ],
        "explain": "\"x\" is the rough \"kh\" of loch: dama KHEEF.",
        "explainFr": "« x » est le « kh » rauque de la jota espagnole : dama KHIIF."
      },
      {
        "id": "wo-l3-q5",
        "type": "multiple-choice",
        "question": "What do double letters mean in Wolof, as in \"baax\" or \"Jërëjëf\"?",
        "questionFr": "Que veulent dire les lettres doubles en wolof, comme dans « baax » ?",
        "correctAnswer": "The sound is held longer",
        "options": [
          "The sound is held longer",
          "The word is shouted",
          "The letter is silent",
          "Nothing"
        ],
        "correctAnswerFr": "Le son est tenu plus longtemps",
        "optionsFr": [
          "Le son est tenu plus longtemps",
          "Le mot est crié",
          "La lettre est muette",
          "Rien"
        ],
        "explain": "\"baax\" (good): the aa is long. Wolof has no tones, but long and short sounds matter.",
        "explainFr": "« baax » (bon) : le aa est long. Le wolof n'a pas de tons, mais les sons longs et courts comptent."
      },
      {
        "id": "wo-l3-q6",
        "type": "multiple-choice",
        "question": "What does \"Jógal\" mean?",
        "questionFr": "Que veut dire « Jógal » ?",
        "correctAnswer": "Stand up",
        "options": [
          "Stand up",
          "Slowly, little by little",
          "I am hungry",
          "It is good"
        ],
        "correctAnswerFr": "Lève-toi",
        "optionsFr": [
          "Lève-toi",
          "Doucement, petit à petit",
          "J'ai faim",
          "C'est bien"
        ],
        "explain": "\"Jógal\" = Stand up.",
        "explainFr": "« Jógal » = Lève-toi."
      },
      {
        "id": "wo-l3-q7",
        "type": "multiple-choice",
        "question": "What does \"Dégg naa\" mean?",
        "questionFr": "Que veut dire « Dégg naa » ?",
        "correctAnswer": "I understand",
        "options": [
          "Water",
          "I do not understand",
          "I understand",
          "It is good"
        ],
        "correctAnswerFr": "Je comprends",
        "optionsFr": [
          "Eau",
          "Je ne comprends pas",
          "Je comprends",
          "C'est bien"
        ],
        "explain": "\"Dégg\" = hear, understand; \"naa\" = I.",
        "explainFr": "« Dégg » = entendre, comprendre ; « naa » = je."
      },
      {
        "id": "wo-l3-q8",
        "type": "multiple-choice",
        "question": "How do you say \"I ... not\" with a Wolof verb?",
        "questionFr": "Comment dit-on « je ne ... pas » avec un verbe wolof ?",
        "correctAnswer": "Add -uma to the verb",
        "options": [
          "Add -uma to the verb",
          "Put -uma before the verb",
          "Say it louder",
          "Change nothing"
        ],
        "correctAnswerFr": "Ajouter -uma au verbe",
        "optionsFr": [
          "Ajouter -uma au verbe",
          "Mettre -uma avant le verbe",
          "Le dire plus fort",
          "Ne rien changer"
        ],
        "explain": "\"Dégg naa\" = I understand, \"Dégguma\" = I do not understand.",
        "explainFr": "« Dégg naa » = je comprends, « Dégguma » = je ne comprends pas."
      },
      {
        "id": "wo-l3-q9",
        "type": "multiple-choice",
        "question": "What does \"Dégguma\" mean?",
        "questionFr": "Que veut dire « Dégguma » ?",
        "correctAnswer": "I do not understand",
        "options": [
          "Stand up",
          "Say it again",
          "I do not understand",
          "It is good"
        ],
        "correctAnswerFr": "Je ne comprends pas",
        "optionsFr": [
          "Lève-toi",
          "Répète",
          "Je ne comprends pas",
          "C'est bien"
        ],
        "explain": "\"-uma\" at the END makes it \"I ... not\": dégguma.",
        "explainFr": "« -uma » à la FIN donne « je ne ... pas » : dégguma."
      },
      {
        "id": "wo-l3-q10",
        "type": "multiple-choice",
        "question": "What does \"Waxaatal\" mean?",
        "questionFr": "Que veut dire « Waxaatal » ?",
        "correctAnswer": "Say it again",
        "options": [
          "Say it again",
          "Water",
          "I understand",
          "It is good"
        ],
        "correctAnswerFr": "Répète",
        "optionsFr": [
          "Répète",
          "Eau",
          "Je comprends",
          "C'est bien"
        ],
        "explain": "\"Wax\" = speak, \"-aat\" = again: waxaatal = say it again.",
        "explainFr": "« Wax » = parler, « -aat » = encore : waxaatal = répète."
      },
      {
        "id": "wo-l3-q11",
        "type": "multiple-choice",
        "question": "In \"Dégg naa\", what does \"naa\" mean?",
        "questionFr": "Dans « Dégg naa », que veut dire « naa » ?",
        "correctAnswer": "I",
        "options": [
          "I",
          "You",
          "We",
          "They"
        ],
        "correctAnswerFr": "Je",
        "optionsFr": [
          "Je",
          "Tu",
          "Nous",
          "Ils"
        ],
        "explain": "\"Naa\" = I, after the verb: dégg naa = I understand. \"Nga\" = you: dégg nga = you understand.",
        "explainFr": "« Naa » = je, après le verbe : dégg naa = je comprends. « Nga » = tu : dégg nga = tu comprends."
      },
      {
        "id": "wo-l3-q12",
        "type": "multiple-choice",
        "question": "What does \"Ndànk ndànk\" mean?",
        "questionFr": "Que veut dire « Ndànk ndànk » ?",
        "correctAnswer": "Slowly, little by little",
        "options": [
          "Say it again",
          "Water",
          "Slowly, little by little",
          "I do not understand"
        ],
        "correctAnswerFr": "Doucement, petit à petit",
        "optionsFr": [
          "Répète",
          "Eau",
          "Doucement, petit à petit",
          "Je ne comprends pas"
        ],
        "explain": "\"Ndànk ndànk\" = Slowly, little by little.",
        "explainFr": "« Ndànk ndànk » = Doucement, petit à petit."
      },
      {
        "id": "wo-l3-q13",
        "type": "multiple-choice",
        "question": "How do you say \"I understand\" in Wolof?",
        "questionFr": "Comment dit-on « Je comprends » en wolof ?",
        "correctAnswer": "Dégg naa",
        "options": [
          "Ndànk ndànk",
          "Dégguma",
          "Waxaatal",
          "Dégg naa"
        ],
        "explain": "\"Dégg\" = hear, understand; \"naa\" = I.",
        "explainFr": "« Dégg » = entendre, comprendre ; « naa » = je."
      },
      {
        "id": "wo-l3-q14",
        "type": "multiple-choice",
        "question": "Which word means \"stand up\"?",
        "questionFr": "Quel mot veut dire « lève-toi » ?",
        "correctAnswer": "Jógal",
        "options": [
          "Jógal",
          "Ubbil",
          "Tëjal",
          "Taalal"
        ]
      },
      {
        "id": "wo-l3-q15",
        "type": "multiple-choice",
        "question": "How do you say \"Stand up\" in Wolof?",
        "questionFr": "Comment dit-on « Lève-toi » en wolof ?",
        "correctAnswer": "Jógal",
        "options": [
          "Dama xiif",
          "Jógal",
          "Ndox",
          "Waxaatal"
        ],
        "explain": "\"Jógal\" = Stand up.",
        "explainFr": "« Jógal » = Lève-toi."
      },
      {
        "id": "wo-l3-q16",
        "type": "multiple-choice",
        "question": "How do you say \"It is good\" in Wolof?",
        "questionFr": "Comment dit-on « C'est bien » en wolof ?",
        "correctAnswer": "Baax na",
        "options": [
          "Baax na",
          "Dégg naa",
          "Waxaatal",
          "Jógal"
        ],
        "explain": "\"Baax\" = good, \"na\" = it is: baax na. The \"aa\" is long.",
        "explainFr": "« Baax » = bon, « na » = c'est : baax na. Le « aa » est long."
      },
      {
        "id": "wo-l3-q17",
        "type": "multiple-choice",
        "question": "Awa speaks too fast. What do you say?",
        "questionFr": "Awa parle trop vite. Que dis-tu ?",
        "correctAnswer": "Su la neexee, waxaatal",
        "options": [
          "Su la neexee, waxaatal",
          "Dégg naa",
          "Salaam aleekum",
          "Jërëjëf"
        ],
        "explain": "\"Su la neexee, waxaatal\" = please say it again. Add \"ndànk ndànk\" = slowly.",
        "explainFr": "« Su la neexee, waxaatal » = répète, s'il te plaît. Ajoute « ndànk ndànk » = doucement.",
        "talk": {
          "who": "ada",
          "line": "Salaam aleekum! Na nga def? Naka nga tudd?"
        }
      },
      {
        "id": "wo-l3-q18",
        "type": "multiple-choice",
        "question": "How do you say \"I am hungry\" in Wolof?",
        "questionFr": "Comment dit-on « J'ai faim » en wolof ?",
        "correctAnswer": "Dama xiif",
        "options": [
          "Waxaatal",
          "Dégguma",
          "Dama xiif",
          "Jógal"
        ],
        "explain": "\"x\" is the rough \"kh\" of loch: dama KHEEF.",
        "explainFr": "« x » est le « kh » rauque de la jota espagnole : dama KHIIF."
      },
      {
        "id": "wo-l3-q19",
        "type": "multiple-choice",
        "question": "How do you say \"Water\" in Wolof?",
        "questionFr": "Comment dit-on « Eau » en wolof ?",
        "correctAnswer": "Ndox",
        "options": [
          "Dégg naa",
          "Ndànk ndànk",
          "Dama xiif",
          "Ndox"
        ],
        "explain": "\"nd\" is one sound at the start: n-DOKH.",
        "explainFr": "« nd » est un seul son au début : n-DOKH."
      },
      {
        "id": "wo-l3-q20",
        "type": "multiple-choice",
        "question": "Moodu explains, and now you understand. What do you say?",
        "questionFr": "Moodu explique, et maintenant tu comprends. Que dis-tu ?",
        "correctAnswer": "Dégg naa",
        "options": [
          "Dégg naa",
          "Dégguma",
          "Waxaatal",
          "Salaam aleekum"
        ]
      }
    ]
  },
  {
    "id": "wo-lesson-4",
    "stageId": "wolof-stage-1",
    "lessonNumber": 4,
    "type": "vocabulary",
    "title": "Ana marse bi? Finding the way",
    "titleFr": "Ana marse bi ? Trouver le chemin",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-l4-q1",
        "type": "multiple-choice",
        "question": "Moodu is lost. What is he asking?",
        "questionFr": "Moodu est perdu. Que demande-t-il ?",
        "correctAnswer": "Where is the market?",
        "options": [
          "Where is the market?",
          "Where is the school?",
          "What is your name?",
          "How are you?"
        ],
        "correctAnswerFr": "Où est le marché ?",
        "optionsFr": [
          "Où est le marché ?",
          "Où est l'école ?",
          "Comment tu t'appelles ?",
          "Comment ça va ?"
        ],
        "explain": "\"Ana marse bi?\" = where is the market? (ana = where is, bi = the)",
        "explainFr": "« Ana marse bi ? » = où est le marché ? (ana = où est, bi = le)",
        "talk": {
          "who": "ugo",
          "line": "Ana marse bi?"
        }
      },
      {
        "id": "wo-l4-q2",
        "type": "multiple-choice",
        "question": "What does \"Marse\" mean?",
        "questionFr": "Que veut dire « Marse » ?",
        "correctAnswer": "Market",
        "options": [
          "Market",
          "Right",
          "Go straight",
          "Chair"
        ],
        "correctAnswerFr": "Marché",
        "optionsFr": [
          "Marché",
          "Droite",
          "Va tout droit",
          "Chaise"
        ],
        "explain": "\"Marse\" = Market.",
        "explainFr": "« Marse » = Marché."
      },
      {
        "id": "wo-l4-q3",
        "type": "multiple-choice",
        "question": "Show Moodu the way. Tap the road.",
        "questionFr": "Montre le chemin à Moodu. Touche la route.",
        "correctAnswer": "Go straight on",
        "options": [
          "Go right",
          "Go left",
          "Go straight on",
          "Turn back"
        ],
        "correctAnswerFr": "Va tout droit",
        "optionsFr": [
          "Va à droite",
          "Va à gauche",
          "Va tout droit",
          "Fais demi-tour"
        ],
        "explain": "\"Jubal\" = go straight: the market is ahead.",
        "explainFr": "« Jubal » = va tout droit : le marché est devant.",
        "place": {
          "kind": "road",
          "line": "Jubal!"
        }
      },
      {
        "id": "wo-l4-q4",
        "type": "multiple-choice",
        "question": "What does \"Lekkool\" mean?",
        "questionFr": "Que veut dire « Lekkool » ?",
        "correctAnswer": "School",
        "options": [
          "School",
          "Left",
          "Chair",
          "Right"
        ],
        "correctAnswerFr": "École",
        "optionsFr": [
          "École",
          "Gauche",
          "Chaise",
          "Droite"
        ],
        "explain": "\"Lekkool\" = School.",
        "explainFr": "« Lekkool » = École."
      },
      {
        "id": "wo-l4-q5",
        "type": "multiple-choice",
        "question": "What does \"Ndeyjoor\" mean?",
        "questionFr": "Que veut dire « Ndeyjoor » ?",
        "correctAnswer": "Right",
        "options": [
          "Left",
          "Go straight",
          "Right",
          "Box, chest"
        ],
        "correctAnswerFr": "Droite",
        "optionsFr": [
          "Gauche",
          "Va tout droit",
          "Droite",
          "Coffre"
        ],
        "explain": "\"Ci ndeyjoor\" = on the right.",
        "explainFr": "« Ci ndeyjoor » = à droite."
      },
      {
        "id": "wo-l4-q6",
        "type": "multiple-choice",
        "question": "Show Moodu the way. Tap the road.",
        "questionFr": "Montre le chemin à Moodu. Touche la route.",
        "correctAnswer": "Go right",
        "options": [
          "Go right",
          "Go left",
          "Go straight on",
          "Turn back"
        ],
        "correctAnswerFr": "Va à droite",
        "optionsFr": [
          "Va à droite",
          "Va à gauche",
          "Va tout droit",
          "Fais demi-tour"
        ],
        "explain": "\"Ci ndeyjoor\" = to the right: the school. (demal = go)",
        "explainFr": "« Ci ndeyjoor » = à droite : l'école. (demal = va)",
        "place": {
          "kind": "road",
          "line": "Demal ci ndeyjoor!"
        }
      },
      {
        "id": "wo-l4-q7",
        "type": "multiple-choice",
        "question": "What does \"Càmmooñ\" mean?",
        "questionFr": "Que veut dire « Càmmooñ » ?",
        "correctAnswer": "Left",
        "options": [
          "Market",
          "Left",
          "Chair",
          "Go straight"
        ],
        "correctAnswerFr": "Gauche",
        "optionsFr": [
          "Marché",
          "Gauche",
          "Chaise",
          "Va tout droit"
        ],
        "explain": "\"Ci càmmooñ\" = on the left.",
        "explainFr": "« Ci càmmooñ » = à gauche."
      },
      {
        "id": "wo-l4-q8",
        "type": "multiple-choice",
        "question": "What does \"Jubal\" mean?",
        "questionFr": "Que veut dire « Jubal » ?",
        "correctAnswer": "Go straight",
        "options": [
          "Left",
          "Go straight",
          "Box, chest",
          "School"
        ],
        "correctAnswerFr": "Va tout droit",
        "optionsFr": [
          "Gauche",
          "Va tout droit",
          "Coffre",
          "École"
        ],
        "explain": "\"Jubal\" = go straight on.",
        "explainFr": "« Jubal » = va tout droit."
      },
      {
        "id": "wo-l4-q9",
        "type": "multiple-choice",
        "question": "Show Moodu the way. Tap the road.",
        "questionFr": "Montre le chemin à Moodu. Touche la route.",
        "correctAnswer": "Go left",
        "options": [
          "Go right",
          "Go left",
          "Go straight on",
          "Turn back"
        ],
        "correctAnswerFr": "Va à gauche",
        "optionsFr": [
          "Va à droite",
          "Va à gauche",
          "Va tout droit",
          "Fais demi-tour"
        ],
        "explain": "\"Ci càmmooñ\" = to the left: home.",
        "explainFr": "« Ci càmmooñ » = à gauche : la maison.",
        "place": {
          "kind": "road",
          "line": "Demal ci càmmooñ!"
        }
      },
      {
        "id": "wo-l4-q10",
        "type": "multiple-choice",
        "question": "What does \"Siis\" mean?",
        "questionFr": "Que veut dire « Siis » ?",
        "correctAnswer": "Chair",
        "options": [
          "Go straight",
          "School",
          "Chair",
          "Left"
        ],
        "correctAnswerFr": "Chaise",
        "optionsFr": [
          "Va tout droit",
          "École",
          "Chaise",
          "Gauche"
        ],
        "explain": "\"Siis\" = Chair.",
        "explainFr": "« Siis » = Chaise."
      },
      {
        "id": "wo-l4-q11",
        "type": "multiple-choice",
        "question": "What does \"Kees\" mean?",
        "questionFr": "Que veut dire « Kees » ?",
        "correctAnswer": "Box, chest",
        "options": [
          "Right",
          "Market",
          "Go straight",
          "Box, chest"
        ],
        "correctAnswerFr": "Coffre",
        "optionsFr": [
          "Droite",
          "Marché",
          "Va tout droit",
          "Coffre"
        ],
        "explain": "\"Kees\" = Box, chest.",
        "explainFr": "« Kees » = Coffre."
      },
      {
        "id": "wo-l4-q12",
        "type": "multiple-choice",
        "question": "Show Moodu the way. Tap the road.",
        "questionFr": "Montre le chemin à Moodu. Touche la route.",
        "correctAnswer": "Turn back",
        "options": [
          "Go right",
          "Go left",
          "Go straight on",
          "Turn back"
        ],
        "correctAnswerFr": "Fais demi-tour",
        "optionsFr": [
          "Va à droite",
          "Va à gauche",
          "Va tout droit",
          "Fais demi-tour"
        ],
        "explain": "\"Dellul\" = go back, return.",
        "explainFr": "« Dellul » = fais demi-tour, reviens.",
        "place": {
          "kind": "road",
          "line": "Dellul!"
        }
      },
      {
        "id": "wo-l4-q13",
        "type": "multiple-choice",
        "question": "How do you say \"Market\" in Wolof?",
        "questionFr": "Comment dit-on « Marché » en wolof ?",
        "correctAnswer": "Marse",
        "options": [
          "Jubal",
          "Ndeyjoor",
          "Marse",
          "Siis"
        ],
        "explain": "\"Marse\" = Market.",
        "explainFr": "« Marse » = Marché."
      },
      {
        "id": "wo-l4-q14",
        "type": "multiple-choice",
        "question": "How do you say \"Left\" in Wolof?",
        "questionFr": "Comment dit-on « Gauche » en wolof ?",
        "correctAnswer": "Càmmooñ",
        "options": [
          "Kees",
          "Càmmooñ",
          "Marse",
          "Jubal"
        ],
        "explain": "\"Ci càmmooñ\" = on the left.",
        "explainFr": "« Ci càmmooñ » = à gauche."
      },
      {
        "id": "wo-l4-q15",
        "type": "multiple-choice",
        "question": "Do what Moodu says. Tap where the ball goes.",
        "questionFr": "Fais ce que dit Moodu. Touche où va le ballon.",
        "correctAnswer": "Put the ball on the chair",
        "options": [
          "Put the ball on the chair",
          "Put the ball under the chair",
          "Put the ball beside the chair",
          "Put the ball in the chest"
        ],
        "correctAnswerFr": "Mets le ballon sur la chaise",
        "optionsFr": [
          "Mets le ballon sur la chaise",
          "Mets le ballon sous la chaise",
          "Mets le ballon à côté de la chaise",
          "Mets le ballon dans le coffre"
        ],
        "explain": "\"Ci kow\" = on top of: ci kow siis bi = on the chair. (tegal = put, bal = ball)",
        "explainFr": "« Ci kow » = sur : ci kow siis bi = sur la chaise. (tegal = mets, bal = ballon)",
        "place": {
          "kind": "ball",
          "line": "Tegal bal bi ci kow siis bi!"
        }
      },
      {
        "id": "wo-l4-q16",
        "type": "multiple-choice",
        "question": "How do you say \"School\" in Wolof?",
        "questionFr": "Comment dit-on « École » en wolof ?",
        "correctAnswer": "Lekkool",
        "options": [
          "Jubal",
          "Kees",
          "Lekkool",
          "Siis"
        ],
        "explain": "\"Lekkool\" = School.",
        "explainFr": "« Lekkool » = École."
      },
      {
        "id": "wo-l4-q17",
        "type": "multiple-choice",
        "question": "Do what Moodu says. Tap where the ball goes.",
        "questionFr": "Fais ce que dit Moodu. Touche où va le ballon.",
        "correctAnswer": "Put the ball under the chair",
        "options": [
          "Put the ball on the chair",
          "Put the ball under the chair",
          "Put the ball beside the chair",
          "Put the ball in the chest"
        ],
        "correctAnswerFr": "Mets le ballon sous la chaise",
        "optionsFr": [
          "Mets le ballon sur la chaise",
          "Mets le ballon sous la chaise",
          "Mets le ballon à côté de la chaise",
          "Mets le ballon dans le coffre"
        ],
        "explain": "\"Ci suufu\" = under (suuf = the ground).",
        "explainFr": "« Ci suufu » = sous (suuf = le sol).",
        "place": {
          "kind": "ball",
          "line": "Tegal bal bi ci suufu siis bi!"
        }
      },
      {
        "id": "wo-l4-q18",
        "type": "multiple-choice",
        "question": "How do you say \"Right\" in Wolof?",
        "questionFr": "Comment dit-on « Droite » en wolof ?",
        "correctAnswer": "Ndeyjoor",
        "options": [
          "Siis",
          "Jubal",
          "Ndeyjoor",
          "Càmmooñ"
        ],
        "explain": "\"Ci ndeyjoor\" = on the right.",
        "explainFr": "« Ci ndeyjoor » = à droite."
      },
      {
        "id": "wo-l4-q19",
        "type": "multiple-choice",
        "question": "Do what Moodu says. Tap where the ball goes.",
        "questionFr": "Fais ce que dit Moodu. Touche où va le ballon.",
        "correctAnswer": "Put the ball in the chest",
        "options": [
          "Put the ball on the chair",
          "Put the ball under the chair",
          "Put the ball beside the chair",
          "Put the ball in the chest"
        ],
        "correctAnswerFr": "Mets le ballon dans le coffre",
        "optionsFr": [
          "Mets le ballon sur la chaise",
          "Mets le ballon sous la chaise",
          "Mets le ballon à côté de la chaise",
          "Mets le ballon dans le coffre"
        ],
        "explain": "\"Ci biir\" = in: ci biir kees bi = in the box.",
        "explainFr": "« Ci biir » = dans : ci biir kees bi = dans le coffre.",
        "place": {
          "kind": "ball",
          "line": "Tegal bal bi ci biir kees bi!"
        }
      },
      {
        "id": "wo-l4-q20",
        "type": "multiple-choice",
        "question": "Do what Moodu says. Tap where the ball goes.",
        "questionFr": "Fais ce que dit Moodu. Touche où va le ballon.",
        "correctAnswer": "Put the ball beside the chair",
        "options": [
          "Put the ball on the chair",
          "Put the ball under the chair",
          "Put the ball beside the chair",
          "Put the ball in the chest"
        ],
        "correctAnswerFr": "Mets le ballon à côté de la chaise",
        "optionsFr": [
          "Mets le ballon sur la chaise",
          "Mets le ballon sous la chaise",
          "Mets le ballon à côté de la chaise",
          "Mets le ballon dans le coffre"
        ],
        "explain": "\"Ci wetu\" = beside (wet = side).",
        "explainFr": "« Ci wetu » = à côté de (wet = côté).",
        "place": {
          "kind": "ball",
          "line": "Tegal bal bi ci wetu siis bi!"
        }
      }
    ]
  },
  {
    "id": "wo-lesson-5",
    "stageId": "wolof-stage-1",
    "lessonNumber": 5,
    "type": "vocabulary",
    "title": "Revision: the greetings chest",
    "titleFr": "Révision : le coffre des salutations",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-l5-q1",
        "type": "multiple-choice",
        "question": "How do you say \"House, home\" in Wolof?",
        "questionFr": "Comment dit-on « Maison » en wolof ?",
        "correctAnswer": "Kër",
        "options": [
          "Ubbil",
          "Tëjal bunt bi",
          "Bunt",
          "Kër"
        ],
        "explain": "\"ë\" is a short \"uh\": KUHR.",
        "explainFr": "« ë » est un « e » court, comme dans « le » : KEUR."
      },
      {
        "id": "wo-l5-q2",
        "type": "multiple-choice",
        "question": "What does \"Ubbil\" mean?",
        "questionFr": "Que veut dire « Ubbil » ?",
        "correctAnswer": "Open",
        "options": [
          "Door",
          "Lamp",
          "Please",
          "Open"
        ],
        "correctAnswerFr": "Ouvre",
        "optionsFr": [
          "Porte",
          "Lampe",
          "S'il te plaît",
          "Ouvre"
        ],
        "explain": "\"Ubbi\" = open; \"-l\" makes it a command: ubbil!",
        "explainFr": "« Ubbi » = ouvrir ; « -l » en fait un ordre : ubbil !"
      },
      {
        "id": "wo-l5-q3",
        "type": "multiple-choice",
        "question": "What does \"Ndox\" mean?",
        "questionFr": "Que veut dire « Ndox » ?",
        "correctAnswer": "Water",
        "options": [
          "Say it again",
          "It is good",
          "I am hungry",
          "Water"
        ],
        "correctAnswerFr": "Eau",
        "optionsFr": [
          "Répète",
          "C'est bien",
          "J'ai faim",
          "Eau"
        ],
        "explain": "\"nd\" is one sound at the start: n-DOKH.",
        "explainFr": "« nd » est un seul son au début : n-DOKH."
      },
      {
        "id": "wo-l5-q4",
        "type": "multiple-choice",
        "question": "How do you say \"I ... not\" with a Wolof verb?",
        "questionFr": "Comment dit-on « je ne ... pas » avec un verbe wolof ?",
        "correctAnswer": "Add -uma to the verb",
        "options": [
          "Add -uma to the verb",
          "Put -uma before the verb",
          "Say it louder",
          "Change nothing"
        ],
        "correctAnswerFr": "Ajouter -uma au verbe",
        "optionsFr": [
          "Ajouter -uma au verbe",
          "Mettre -uma avant le verbe",
          "Le dire plus fort",
          "Ne rien changer"
        ],
        "explain": "\"Dégg naa\" = I understand, \"Dégguma\" = I do not understand.",
        "explainFr": "« Dégg naa » = je comprends, « Dégguma » = je ne comprends pas."
      },
      {
        "id": "wo-l5-q5",
        "type": "multiple-choice",
        "question": "What do double letters mean in Wolof, as in \"baax\" or \"Jërëjëf\"?",
        "questionFr": "Que veulent dire les lettres doubles en wolof, comme dans « baax » ?",
        "correctAnswer": "The sound is held longer",
        "options": [
          "The sound is held longer",
          "The word is shouted",
          "The letter is silent",
          "Nothing"
        ],
        "correctAnswerFr": "Le son est tenu plus longtemps",
        "optionsFr": [
          "Le son est tenu plus longtemps",
          "Le mot est crié",
          "La lettre est muette",
          "Rien"
        ],
        "explain": "\"baax\" (good): the aa is long. Wolof has no tones, but long and short sounds matter.",
        "explainFr": "« baax » (bon) : le aa est long. Le wolof n'a pas de tons, mais les sons longs et courts comptent."
      },
      {
        "id": "wo-l5-q6",
        "type": "multiple-choice",
        "question": "What does \"Tur\" mean?",
        "questionFr": "Que veut dire « Tur » ?",
        "correctAnswer": "Name",
        "options": [
          "Hello",
          "How are you?",
          "Thank you",
          "Name"
        ],
        "correctAnswerFr": "Nom",
        "optionsFr": [
          "Bonjour",
          "Comment ça va ?",
          "Merci",
          "Nom"
        ],
        "explain": "\"Tur\" = Name.",
        "explainFr": "« Tur » = Nom."
      },
      {
        "id": "wo-l5-q7",
        "type": "multiple-choice",
        "question": "What does \"Jërëjëf\" mean?",
        "questionFr": "Que veut dire « Jërëjëf » ?",
        "correctAnswer": "Thank you",
        "options": [
          "Thank you",
          "And you?",
          "How are you?",
          "Hello"
        ],
        "correctAnswerFr": "Merci",
        "optionsFr": [
          "Merci",
          "Et toi ?",
          "Comment ça va ?",
          "Bonjour"
        ],
        "explain": "\"Jërëjëf\" = thank you. The answer is \"Ñoo ko bokk\" = we share it.",
        "explainFr": "« Jërëjëf » = merci. On répond « Ñoo ko bokk » = nous le partageons."
      },
      {
        "id": "wo-l5-q8",
        "type": "multiple-choice",
        "question": "Show Moodu the way. Tap the road.",
        "questionFr": "Montre le chemin à Moodu. Touche la route.",
        "correctAnswer": "Go left",
        "options": [
          "Go right",
          "Go left",
          "Go straight on",
          "Turn back"
        ],
        "correctAnswerFr": "Va à gauche",
        "optionsFr": [
          "Va à droite",
          "Va à gauche",
          "Va tout droit",
          "Fais demi-tour"
        ],
        "explain": "\"Ci càmmooñ\" = to the left: home.",
        "explainFr": "« Ci càmmooñ » = à gauche : la maison.",
        "place": {
          "kind": "road",
          "line": "Demal ci càmmooñ!"
        }
      },
      {
        "id": "wo-l5-q9",
        "type": "type-answer",
        "question": "Answer Awa: tell her you are fine.",
        "questionFr": "Réponds à Awa : dis-lui que tu vas bien.",
        "correctAnswer": "Maa ngi fi rekk",
        "explain": "\"Maa ngi fi rekk\" = I am fine. You can add \"yow nag?\" = and you?",
        "explainFr": "« Maa ngi fi rekk » = je vais bien. Tu peux ajouter « yow nag ? » = et toi ?"
      },
      {
        "id": "wo-l5-q10",
        "type": "multiple-choice",
        "question": "What does \"Na nga def?\" mean?",
        "questionFr": "Que veut dire « Na nga def? » ?",
        "correctAnswer": "How are you?",
        "options": [
          "I am fine",
          "How are you?",
          "What is your name?",
          "Name"
        ],
        "correctAnswerFr": "Comment ça va ?",
        "optionsFr": [
          "Je vais bien",
          "Comment ça va ?",
          "Comment tu t'appelles ?",
          "Nom"
        ],
        "explain": "\"Na nga def?\" = how are you? Wolof \"you\" (nga) is the same for anyone.",
        "explainFr": "« Na nga def ? » = comment ça va ? Le « tu » wolof (nga) est le même pour tout le monde."
      },
      {
        "id": "wo-l5-q11",
        "type": "multiple-choice",
        "question": "Which word means \"stand up\"?",
        "questionFr": "Quel mot veut dire « lève-toi » ?",
        "correctAnswer": "Jógal",
        "options": [
          "Jógal",
          "Ubbil",
          "Tëjal",
          "Taalal"
        ]
      },
      {
        "id": "wo-l5-q12",
        "type": "multiple-choice",
        "question": "How do you say \"Lamp\" in Wolof?",
        "questionFr": "Comment dit-on « Lampe » en wolof ?",
        "correctAnswer": "Lampa",
        "options": [
          "Taalal",
          "Lampa",
          "Su la neexee",
          "Ubbil"
        ],
        "explain": "\"Lampa\" = Lamp.",
        "explainFr": "« Lampa » = Lampe."
      },
      {
        "id": "wo-l5-q13",
        "type": "multiple-choice",
        "question": "What does \"Siis\" mean?",
        "questionFr": "Que veut dire « Siis » ?",
        "correctAnswer": "Chair",
        "options": [
          "Go straight",
          "School",
          "Chair",
          "Left"
        ],
        "correctAnswerFr": "Chaise",
        "optionsFr": [
          "Va tout droit",
          "École",
          "Chaise",
          "Gauche"
        ],
        "explain": "\"Siis\" = Chair.",
        "explainFr": "« Siis » = Chaise."
      },
      {
        "id": "wo-l5-q14",
        "type": "multiple-choice",
        "question": "Awa asks you to do something. Tap it in her room.",
        "questionFr": "Awa te demande quelque chose. Touche-le dans sa chambre.",
        "correctAnswer": "Light the lantern",
        "options": [
          "Close the door",
          "Light the lantern"
        ],
        "correctAnswerFr": "Allumer la lanterne",
        "optionsFr": [
          "Fermer la porte",
          "Allumer la lanterne"
        ],
        "explain": "\"Taalal lampa bi\" = light the lamp.",
        "explainFr": "« Taalal lampa bi » = allume la lampe.",
        "scene": {
          "start": {
            "door": "open",
            "lamp": "off"
          },
          "line": "Taalal lampa bi."
        }
      },
      {
        "id": "wo-l5-q15",
        "type": "multiple-choice",
        "question": "How do you say \"School\" in Wolof?",
        "questionFr": "Comment dit-on « École » en wolof ?",
        "correctAnswer": "Lekkool",
        "options": [
          "Jubal",
          "Kees",
          "Lekkool",
          "Siis"
        ],
        "explain": "\"Lekkool\" = School.",
        "explainFr": "« Lekkool » = École."
      },
      {
        "id": "wo-l5-q16",
        "type": "multiple-choice",
        "question": "What does \"Bunt\" mean?",
        "questionFr": "Que veut dire « Bunt » ?",
        "correctAnswer": "Door",
        "options": [
          "Close the door",
          "Put out the lamp",
          "Light (a lamp, a fire)",
          "Door"
        ],
        "correctAnswerFr": "Porte",
        "optionsFr": [
          "Ferme la porte",
          "Éteins la lampe",
          "Allume",
          "Porte"
        ],
        "explain": "\"Bunt\" = Door.",
        "explainFr": "« Bunt » = Porte."
      },
      {
        "id": "wo-l5-q17",
        "type": "multiple-choice",
        "question": "How do you say \"Left\" in Wolof?",
        "questionFr": "Comment dit-on « Gauche » en wolof ?",
        "correctAnswer": "Càmmooñ",
        "options": [
          "Kees",
          "Càmmooñ",
          "Marse",
          "Jubal"
        ],
        "explain": "\"Ci càmmooñ\" = on the left.",
        "explainFr": "« Ci càmmooñ » = à gauche."
      },
      {
        "id": "wo-l5-q18",
        "type": "multiple-choice",
        "question": "What does \"Ndànk ndànk\" mean?",
        "questionFr": "Que veut dire « Ndànk ndànk » ?",
        "correctAnswer": "Slowly, little by little",
        "options": [
          "Say it again",
          "Water",
          "Slowly, little by little",
          "I do not understand"
        ],
        "correctAnswerFr": "Doucement, petit à petit",
        "optionsFr": [
          "Répète",
          "Eau",
          "Doucement, petit à petit",
          "Je ne comprends pas"
        ],
        "explain": "\"Ndànk ndànk\" = Slowly, little by little.",
        "explainFr": "« Ndànk ndànk » = Doucement, petit à petit."
      },
      {
        "id": "wo-l5-q19",
        "type": "multiple-choice",
        "question": "How do you say \"Hello\" in Wolof?",
        "questionFr": "Comment dit-on « Bonjour » en wolof ?",
        "correctAnswer": "Salaam aleekum",
        "options": [
          "Salaam aleekum",
          "Maa ngi fi rekk",
          "Na nga def?",
          "Yow nag?"
        ],
        "explain": "\"Salaam aleekum\" = peace be with you: hello, to anyone. The answer is \"Maalekum salaam\".",
        "explainFr": "« Salaam aleekum » = la paix soit avec vous : bonjour, à tout le monde. On répond « Maalekum salaam »."
      },
      {
        "id": "wo-l5-q20",
        "type": "multiple-choice",
        "question": "How do you say \"Market\" in Wolof?",
        "questionFr": "Comment dit-on « Marché » en wolof ?",
        "correctAnswer": "Marse",
        "options": [
          "Jubal",
          "Ndeyjoor",
          "Marse",
          "Siis"
        ],
        "explain": "\"Marse\" = Market.",
        "explainFr": "« Marse » = Marché."
      }
    ]
  },
  {
    "id": "wo-lesson-6",
    "stageId": "wolof-stage-1",
    "lessonNumber": 6,
    "type": "vocabulary",
    "title": "Jàmm nga fanaane! A day in the neighbourhood",
    "titleFr": "Jàmm nga fanaane ! Une journée au quartier",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-l6-q1",
        "type": "multiple-choice",
        "question": "7 in the morning. Moodu greets you. What does he say?",
        "questionFr": "7 h du matin. Moodu te salue. Que dit-il ?",
        "correctAnswer": "Good morning",
        "options": [
          "Good morning",
          "Good afternoon",
          "Good evening",
          "Good night"
        ],
        "correctAnswerFr": "Bonjour (le matin)",
        "optionsFr": [
          "Bonjour (le matin)",
          "Bon après-midi",
          "Bonsoir",
          "Bonne nuit"
        ],
        "explain": "\"Jàmm nga fanaane?\" = did you spend the night in peace? It IS the morning greeting. You answer \"Jàmm rekk\" = peace only.",
        "explainFr": "« Jàmm nga fanaane ? » = as-tu passé la nuit en paix ? C'EST le bonjour du matin. Tu réponds « Jàmm rekk » = la paix seulement.",
        "talk": {
          "who": "ugo",
          "line": "Jàmm nga fanaane?",
          "wave": true,
          "reply": "Jàmm rekk!"
        }
      },
      {
        "id": "wo-l6-q2",
        "type": "multiple-choice",
        "question": "What does \"Ubbil\" mean?",
        "questionFr": "Que veut dire « Ubbil » ?",
        "correctAnswer": "Open",
        "options": [
          "Door",
          "Lamp",
          "Please",
          "Open"
        ],
        "correctAnswerFr": "Ouvre",
        "optionsFr": [
          "Porte",
          "Lampe",
          "S'il te plaît",
          "Ouvre"
        ],
        "explain": "\"Ubbi\" = open; \"-l\" makes it a command: ubbil!",
        "explainFr": "« Ubbi » = ouvrir ; « -l » en fait un ordre : ubbil !"
      },
      {
        "id": "wo-l6-q3",
        "type": "type-answer",
        "question": "Greet Moodu in the morning: ask if he spent the night in peace.",
        "questionFr": "Salue Moodu le matin : demande-lui s'il a passé la nuit en paix.",
        "correctAnswer": "Jàmm nga fanaane?",
        "explain": "\"Jàmm nga fanaane?\" = did you spend the night in peace? (jàmm = peace, fanaan = spend the night)",
        "explainFr": "« Jàmm nga fanaane ? » = as-tu passé la nuit en paix ?"
      },
      {
        "id": "wo-l6-q4",
        "type": "multiple-choice",
        "question": "How do you say \"Lamp\" in Wolof?",
        "questionFr": "Comment dit-on « Lampe » en wolof ?",
        "correctAnswer": "Lampa",
        "options": [
          "Taalal",
          "Lampa",
          "Su la neexee",
          "Ubbil"
        ],
        "explain": "\"Lampa\" = Lamp.",
        "explainFr": "« Lampa » = Lampe."
      },
      {
        "id": "wo-l6-q5",
        "type": "multiple-choice",
        "question": "1 pm. Awa is back from the market. What does she say?",
        "questionFr": "13 h. Awa revient du marché. Que dit-elle ?",
        "correctAnswer": "Good afternoon",
        "options": [
          "Good morning",
          "Good afternoon",
          "Good evening",
          "Good night"
        ],
        "correctAnswerFr": "Bon après-midi",
        "optionsFr": [
          "Bonjour (le matin)",
          "Bon après-midi",
          "Bonsoir",
          "Bonne nuit"
        ],
        "explain": "\"Jàmm nga yendoo?\" = did you spend the day in peace? The afternoon greeting.",
        "explainFr": "« Jàmm nga yendoo ? » = as-tu passé la journée en paix ? Le bonjour de l'après-midi.",
        "talk": {
          "who": "ada",
          "line": "Jàmm nga yendoo?",
          "wave": true,
          "reply": "Jàmm rekk!"
        }
      },
      {
        "id": "wo-l6-q6",
        "type": "multiple-choice",
        "question": "What does \"Jërëjëf\" mean?",
        "questionFr": "Que veut dire « Jërëjëf » ?",
        "correctAnswer": "Thank you",
        "options": [
          "Thank you",
          "And you?",
          "How are you?",
          "Hello"
        ],
        "correctAnswerFr": "Merci",
        "optionsFr": [
          "Merci",
          "Et toi ?",
          "Comment ça va ?",
          "Bonjour"
        ],
        "explain": "\"Jërëjëf\" = thank you. The answer is \"Ñoo ko bokk\" = we share it.",
        "explainFr": "« Jërëjëf » = merci. On répond « Ñoo ko bokk » = nous le partageons."
      },
      {
        "id": "wo-l6-q7",
        "type": "multiple-choice",
        "question": "You bump into Moodu at the tap. What do you say?",
        "questionFr": "Tu bouscules Moodu au robinet. Que dis-tu ?",
        "correctAnswer": "Baal ma",
        "options": [
          "Baal ma",
          "Salaam aleekum",
          "Waaw",
          "Nanu dem"
        ],
        "explain": "\"Baal ma\" = forgive me, sorry.",
        "explainFr": "« Baal ma » = pardonne-moi, pardon."
      },
      {
        "id": "wo-l6-q8",
        "type": "multiple-choice",
        "question": "What does \"Siis\" mean?",
        "questionFr": "Que veut dire « Siis » ?",
        "correctAnswer": "Chair",
        "options": [
          "Go straight",
          "School",
          "Chair",
          "Left"
        ],
        "correctAnswerFr": "Chaise",
        "optionsFr": [
          "Va tout droit",
          "École",
          "Chaise",
          "Gauche"
        ],
        "explain": "\"Siis\" = Chair.",
        "explainFr": "« Siis » = Chaise."
      },
      {
        "id": "wo-l6-q9",
        "type": "multiple-choice",
        "question": "Awa is thirsty. What does she ask?",
        "questionFr": "Awa a soif. Que demande-t-elle ?",
        "correctAnswer": "Please give me water",
        "options": [
          "Please give me water",
          "Where is the water?",
          "Thank you for the water",
          "I am going home"
        ],
        "correctAnswerFr": "S'il te plaît, donne-moi de l'eau",
        "optionsFr": [
          "S'il te plaît, donne-moi de l'eau",
          "Où est l'eau ?",
          "Merci pour l'eau",
          "Je rentre à la maison"
        ],
        "explain": "\"Su la neexee, may ma ndox\": may ma = give me, ndox = water.",
        "explainFr": "« Su la neexee, may ma ndox » : may ma = donne-moi, ndox = eau.",
        "talk": {
          "who": "ada",
          "line": "Su la neexee, may ma ndox.",
          "reply": "Jërëjëf!"
        }
      },
      {
        "id": "wo-l6-q10",
        "type": "multiple-choice",
        "question": "How do you say \"School\" in Wolof?",
        "questionFr": "Comment dit-on « École » en wolof ?",
        "correctAnswer": "Lekkool",
        "options": [
          "Jubal",
          "Kees",
          "Lekkool",
          "Siis"
        ],
        "explain": "\"Lekkool\" = School.",
        "explainFr": "« Lekkool » = École."
      },
      {
        "id": "wo-l6-q11",
        "type": "type-answer",
        "question": "Awa shares her groundnuts with you. Type thank you.",
        "questionFr": "Awa partage ses arachides avec toi. Écris merci.",
        "correctAnswer": "Jërëjëf",
        "explain": "\"Jërëjëf\" = thank you; \"Jërëjëf lool\" = thank you very much.",
        "explainFr": "« Jërëjëf » = merci ; « Jërëjëf lool » = merci beaucoup."
      },
      {
        "id": "wo-l6-q12",
        "type": "multiple-choice",
        "question": "What does \"Naka nga tudd?\" mean?",
        "questionFr": "Que veut dire « Naka nga tudd? » ?",
        "correctAnswer": "What is your name?",
        "options": [
          "And you?",
          "How are you?",
          "What is your name?",
          "I am fine"
        ],
        "correctAnswerFr": "Comment tu t'appelles ?",
        "optionsFr": [
          "Et toi ?",
          "Comment ça va ?",
          "Comment tu t'appelles ?",
          "Je vais bien"
        ],
        "explain": "\"Naka nga tudd?\" = how are you called? (tudd = be called)",
        "explainFr": "« Naka nga tudd ? » = comment es-tu appelé ? (tudd = s'appeler)"
      },
      {
        "id": "wo-l6-q13",
        "type": "multiple-choice",
        "question": "6 pm. Maam Ndiaye, the elder, greets you. What does he say?",
        "questionFr": "18 h. Maam Ndiaye, l'ancien, te salue. Que dit-il ?",
        "correctAnswer": "How is the evening, my child?",
        "options": [
          "How is the evening, my child?",
          "Good night, my friend",
          "Thank you, my father",
          "Welcome to my house"
        ],
        "correctAnswerFr": "Comment va la soirée, mon enfant ?",
        "optionsFr": [
          "Comment va la soirée, mon enfant ?",
          "Bonne nuit, mon ami",
          "Merci, mon père",
          "Bienvenue chez moi"
        ],
        "explain": "\"Naka ngoon si, sama doom?\" = how is the evening, my child? You answer \"Jàmm rekk, Maam!\"",
        "explainFr": "« Naka ngoon si, sama doom ? » = comment va la soirée, mon enfant ? Tu réponds « Jàmm rekk, Maam ! »",
        "talk": {
          "who": "elder",
          "line": "Naka ngoon si, sama doom?",
          "wave": true,
          "reply": "Jàmm rekk, Maam!"
        }
      },
      {
        "id": "wo-l6-q14",
        "type": "multiple-choice",
        "question": "How do you say \"Market\" in Wolof?",
        "questionFr": "Comment dit-on « Marché » en wolof ?",
        "correctAnswer": "Marse",
        "options": [
          "Jubal",
          "Ndeyjoor",
          "Marse",
          "Siis"
        ],
        "explain": "\"Marse\" = Market.",
        "explainFr": "« Marse » = Marché."
      },
      {
        "id": "wo-l6-q15",
        "type": "multiple-choice",
        "question": "Moodu is going to bed. What do you wish him?",
        "questionFr": "Moodu va se coucher. Que lui souhaites-tu ?",
        "correctAnswer": "Fanaanal jàmm",
        "options": [
          "Jàmm nga fanaane",
          "Jàmm nga yendoo",
          "Naka ngoon si",
          "Fanaanal jàmm"
        ],
        "explain": "Jàmm nga fanaane = morning, Jàmm nga yendoo = afternoon, Naka ngoon si = evening, Fanaanal jàmm = good night.",
        "explainFr": "Jàmm nga fanaane = le matin, Jàmm nga yendoo = l'après-midi, Naka ngoon si = le soir, Fanaanal jàmm = bonne nuit."
      },
      {
        "id": "wo-l6-q16",
        "type": "multiple-choice",
        "question": "What does \"Kër\" mean?",
        "questionFr": "Que veut dire « Kër » ?",
        "correctAnswer": "House, home",
        "options": [
          "Put out the lamp",
          "Lamp",
          "Close the door",
          "House, home"
        ],
        "correctAnswerFr": "Maison",
        "optionsFr": [
          "Éteins la lampe",
          "Lampe",
          "Ferme la porte",
          "Maison"
        ],
        "explain": "\"ë\" is a short \"uh\": KUHR.",
        "explainFr": "« ë » est un « e » court, comme dans « le » : KEUR."
      },
      {
        "id": "wo-l6-q17",
        "type": "multiple-choice",
        "question": "How do you say \"Hello\" in Wolof?",
        "questionFr": "Comment dit-on « Bonjour » en wolof ?",
        "correctAnswer": "Salaam aleekum",
        "options": [
          "Salaam aleekum",
          "Maa ngi fi rekk",
          "Na nga def?",
          "Yow nag?"
        ],
        "explain": "\"Salaam aleekum\" = peace be with you: hello, to anyone. The answer is \"Maalekum salaam\".",
        "explainFr": "« Salaam aleekum » = la paix soit avec vous : bonjour, à tout le monde. On répond « Maalekum salaam »."
      },
      {
        "id": "wo-l6-q18",
        "type": "multiple-choice",
        "question": "9 pm. Awa goes home to sleep. What does she say?",
        "questionFr": "21 h. Awa rentre dormir. Que dit-elle ?",
        "correctAnswer": "Good night",
        "options": [
          "Good morning",
          "Good afternoon",
          "Good evening",
          "Good night"
        ],
        "correctAnswerFr": "Bonne nuit",
        "optionsFr": [
          "Bonjour (le matin)",
          "Bon après-midi",
          "Bonsoir",
          "Bonne nuit"
        ],
        "explain": "\"Fanaanal jàmm\" = spend the night in peace: good night. You answer \"Yow itam!\" = you too.",
        "explainFr": "« Fanaanal jàmm » = passe la nuit en paix : bonne nuit. Tu réponds « Yow itam ! » = toi aussi.",
        "talk": {
          "who": "ada",
          "line": "Fanaanal jàmm!",
          "wave": true,
          "reply": "Yow itam!"
        }
      },
      {
        "id": "wo-l6-q19",
        "type": "multiple-choice",
        "question": "What does \"Ndeyjoor\" mean?",
        "questionFr": "Que veut dire « Ndeyjoor » ?",
        "correctAnswer": "Right",
        "options": [
          "Left",
          "Go straight",
          "Right",
          "Box, chest"
        ],
        "correctAnswerFr": "Droite",
        "optionsFr": [
          "Gauche",
          "Va tout droit",
          "Droite",
          "Coffre"
        ],
        "explain": "\"Ci ndeyjoor\" = on the right.",
        "explainFr": "« Ci ndeyjoor » = à droite."
      },
      {
        "id": "wo-l6-q20",
        "type": "multiple-choice",
        "question": "Awa says \"Ba suba.\" What does it mean?",
        "questionFr": "Awa dit « Ba suba. » Qu'est-ce que ça veut dire ?",
        "correctAnswer": "See you tomorrow",
        "options": [
          "See you tomorrow",
          "Good morning",
          "Come here",
          "Sit down"
        ],
        "correctAnswerFr": "À demain",
        "optionsFr": [
          "À demain",
          "Bonjour",
          "Viens ici",
          "Assieds-toi"
        ],
        "explain": "\"Ba\" = until, \"suba\" = the morning, tomorrow: until tomorrow.",
        "explainFr": "« Ba » = jusqu'à, « suba » = le matin, demain : à demain.",
        "talk": {
          "who": "ada",
          "line": "Ba suba!",
          "wave": true,
          "reply": "Waaw!"
        }
      }
    ]
  },
  {
    "id": "wo-lesson-7",
    "stageId": "wolof-stage-1",
    "lessonNumber": 7,
    "type": "vocabulary",
    "title": "Maam Ndiaye's test",
    "titleFr": "L'épreuve de Maam Ndiaye",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-l7-q1",
        "type": "type-answer",
        "question": "The elder tests you. Tell him YOUR name: \"Maa ngi tudd…\"",
        "questionFr": "L'ancien te met à l'épreuve. Dis-lui TON prénom : « Maa ngi tudd… »",
        "correctAnswer": "Maa ngi tudd …",
        "explain": "Maa ngi tudd… = My name is …",
        "explainFr": "Maa ngi tudd… = Je m'appelle …",
        "acceptPrefix": "Maa ngi tudd",
        "talk": {
          "who": "elder",
          "line": "Salaam aleekum, sama doom! Naka nga tudd?",
          "wave": true,
          "reply": "Baax na, {name}!"
        }
      },
      {
        "id": "wo-l7-m1",
        "type": "multiple-choice",
        "question": "What does \"Bunt\" mean?",
        "questionFr": "Que veut dire « Bunt » ?",
        "correctAnswer": "Door",
        "options": [
          "Close the door",
          "Put out the lamp",
          "Light (a lamp, a fire)",
          "Door"
        ],
        "correctAnswerFr": "Porte",
        "optionsFr": [
          "Ferme la porte",
          "Éteins la lampe",
          "Allume",
          "Porte"
        ],
        "explain": "\"Bunt\" = Door.",
        "explainFr": "« Bunt » = Porte."
      },
      {
        "id": "wo-l7-m2",
        "type": "multiple-choice",
        "question": "What does \"Tëjal bunt bi\" mean?",
        "questionFr": "Que veut dire « Tëjal bunt bi » ?",
        "correctAnswer": "Close the door",
        "options": [
          "Close the door",
          "Door",
          "Put out the lamp",
          "Light (a lamp, a fire)"
        ],
        "correctAnswerFr": "Ferme la porte",
        "optionsFr": [
          "Ferme la porte",
          "Porte",
          "Éteins la lampe",
          "Allume"
        ],
        "explain": "\"Tëjal\" = close (tëj + -al); \"bunt bi\" = the door. \"Bi\" = the, after the word.",
        "explainFr": "« Tëjal » = ferme (tëj + -al) ; « bunt bi » = la porte. « Bi » = le, la, après le mot."
      },
      {
        "id": "wo-l7-m3",
        "type": "multiple-choice",
        "question": "How do you say \"Left\" in Wolof?",
        "questionFr": "Comment dit-on « Gauche » en wolof ?",
        "correctAnswer": "Càmmooñ",
        "options": [
          "Kees",
          "Càmmooñ",
          "Marse",
          "Jubal"
        ],
        "explain": "\"Ci càmmooñ\" = on the left.",
        "explainFr": "« Ci càmmooñ » = à gauche."
      },
      {
        "id": "wo-l7-m4",
        "type": "multiple-choice",
        "question": "What does \"Ndànk ndànk\" mean?",
        "questionFr": "Que veut dire « Ndànk ndànk » ?",
        "correctAnswer": "Slowly, little by little",
        "options": [
          "Say it again",
          "Water",
          "Slowly, little by little",
          "I do not understand"
        ],
        "correctAnswerFr": "Doucement, petit à petit",
        "optionsFr": [
          "Répète",
          "Eau",
          "Doucement, petit à petit",
          "Je ne comprends pas"
        ],
        "explain": "\"Ndànk ndànk\" = Slowly, little by little.",
        "explainFr": "« Ndànk ndànk » = Doucement, petit à petit."
      },
      {
        "id": "wo-l7-m5",
        "type": "multiple-choice",
        "question": "How do you say \"Right\" in Wolof?",
        "questionFr": "Comment dit-on « Droite » en wolof ?",
        "correctAnswer": "Ndeyjoor",
        "options": [
          "Siis",
          "Jubal",
          "Ndeyjoor",
          "Càmmooñ"
        ],
        "explain": "\"Ci ndeyjoor\" = on the right.",
        "explainFr": "« Ci ndeyjoor » = à droite."
      },
      {
        "id": "wo-l7-m6",
        "type": "multiple-choice",
        "question": "What does \"Feyal lampa bi\" mean?",
        "questionFr": "Que veut dire « Feyal lampa bi » ?",
        "correctAnswer": "Put out the lamp",
        "options": [
          "House, home",
          "Put out the lamp",
          "Open",
          "Light (a lamp, a fire)"
        ],
        "correctAnswerFr": "Éteins la lampe",
        "optionsFr": [
          "Maison",
          "Éteins la lampe",
          "Ouvre",
          "Allume"
        ],
        "explain": "\"Fey\" = put out, switch off.",
        "explainFr": "« Fey » = éteindre."
      },
      {
        "id": "wo-l7-m7",
        "type": "multiple-choice",
        "question": "Which word means \"stand up\"?",
        "questionFr": "Quel mot veut dire « lève-toi » ?",
        "correctAnswer": "Jógal",
        "options": [
          "Jógal",
          "Ubbil",
          "Tëjal",
          "Taalal"
        ]
      },
      {
        "id": "wo-l7-m8",
        "type": "multiple-choice",
        "question": "What does \"Naka nga tudd?\" mean?",
        "questionFr": "Que veut dire « Naka nga tudd? » ?",
        "correctAnswer": "What is your name?",
        "options": [
          "And you?",
          "How are you?",
          "What is your name?",
          "I am fine"
        ],
        "correctAnswerFr": "Comment tu t'appelles ?",
        "optionsFr": [
          "Et toi ?",
          "Comment ça va ?",
          "Comment tu t'appelles ?",
          "Je vais bien"
        ],
        "explain": "\"Naka nga tudd?\" = how are you called? (tudd = be called)",
        "explainFr": "« Naka nga tudd ? » = comment es-tu appelé ? (tudd = s'appeler)"
      },
      {
        "id": "wo-l7-m9",
        "type": "multiple-choice",
        "question": "What does \"Yow nag?\" mean?",
        "questionFr": "Que veut dire « Yow nag? » ?",
        "correctAnswer": "And you?",
        "options": [
          "Name",
          "Thank you",
          "I am fine",
          "And you?"
        ],
        "correctAnswerFr": "Et toi ?",
        "optionsFr": [
          "Nom",
          "Merci",
          "Je vais bien",
          "Et toi ?"
        ],
        "explain": "\"Maa ngi fi rekk, yow nag?\" = I am fine, and you?",
        "explainFr": "« Maa ngi fi rekk, yow nag ? » = je vais bien, et toi ?"
      },
      {
        "id": "wo-l7-m10",
        "type": "multiple-choice",
        "question": "How is \"ñ\" said, as in \"ñaar\" (two)?",
        "questionFr": "Comment se dit « ñ », comme dans « ñaar » (deux) ?",
        "correctAnswer": "Like the ny in canyon",
        "options": [
          "Like the ny in canyon",
          "As \"n\" then \"g\"",
          "Like \"w\"",
          "It is silent"
        ],
        "correctAnswerFr": "Comme le gn de « montagne »",
        "optionsFr": [
          "Comme le gn de « montagne »",
          "« n » puis « g »",
          "Comme « w »",
          "Il est muet"
        ],
        "explain": "ñ = the ny of canyon: ÑAAR (two). And ŋ = the ng of sing, even at the start of a word.",
        "explainFr": "ñ = le gn de « montagne » : ÑAAR (deux). Et ŋ = le ng de « parking », même en début de mot."
      },
      {
        "id": "wo-l7-m11",
        "type": "multiple-choice",
        "question": "What does \"Tur\" mean?",
        "questionFr": "Que veut dire « Tur » ?",
        "correctAnswer": "Name",
        "options": [
          "Hello",
          "How are you?",
          "Thank you",
          "Name"
        ],
        "correctAnswerFr": "Nom",
        "optionsFr": [
          "Bonjour",
          "Comment ça va ?",
          "Merci",
          "Nom"
        ],
        "explain": "\"Tur\" = Name.",
        "explainFr": "« Tur » = Nom."
      },
      {
        "id": "wo-l7-m12",
        "type": "multiple-choice",
        "question": "How do you say \"I am fine\" in Wolof?",
        "questionFr": "Comment dit-on « Je vais bien » en wolof ?",
        "correctAnswer": "Maa ngi fi rekk",
        "options": [
          "Salaam aleekum",
          "Tur",
          "Maa ngi fi rekk",
          "Na nga def?"
        ],
        "explain": "\"Maa ngi fi rekk\" = I am just here: the usual \"I am fine\".",
        "explainFr": "« Maa ngi fi rekk » = je suis juste là : le « je vais bien » de tous les jours."
      },
      {
        "id": "wo-l7-m13",
        "type": "multiple-choice",
        "question": "How do you say \"I am hungry\" in Wolof?",
        "questionFr": "Comment dit-on « J'ai faim » en wolof ?",
        "correctAnswer": "Dama xiif",
        "options": [
          "Waxaatal",
          "Dégguma",
          "Dama xiif",
          "Jógal"
        ],
        "explain": "\"x\" is the rough \"kh\" of loch: dama KHEEF.",
        "explainFr": "« x » est le « kh » rauque de la jota espagnole : dama KHIIF."
      },
      {
        "id": "wo-l7-m14",
        "type": "multiple-choice",
        "question": "What does \"Su la neexee\" mean?",
        "questionFr": "Que veut dire « Su la neexee » ?",
        "correctAnswer": "Please",
        "options": [
          "Please",
          "Put out the lamp",
          "Open",
          "House, home"
        ],
        "correctAnswerFr": "S'il te plaît",
        "optionsFr": [
          "S'il te plaît",
          "Éteins la lampe",
          "Ouvre",
          "Maison"
        ],
        "explain": "\"Su la neexee\" = if it pleases you: please.",
        "explainFr": "« Su la neexee » = si cela te plaît : s'il te plaît."
      },
      {
        "id": "wo-l7-m15",
        "type": "multiple-choice",
        "question": "What does \"Jubal\" mean?",
        "questionFr": "Que veut dire « Jubal » ?",
        "correctAnswer": "Go straight",
        "options": [
          "Left",
          "Go straight",
          "Box, chest",
          "School"
        ],
        "correctAnswerFr": "Va tout droit",
        "optionsFr": [
          "Gauche",
          "Va tout droit",
          "Coffre",
          "École"
        ],
        "explain": "\"Jubal\" = go straight on.",
        "explainFr": "« Jubal » = va tout droit."
      },
      {
        "id": "wo-l7-m16",
        "type": "multiple-choice",
        "question": "What does \"Ndeyjoor\" mean?",
        "questionFr": "Que veut dire « Ndeyjoor » ?",
        "correctAnswer": "Right",
        "options": [
          "Left",
          "Go straight",
          "Right",
          "Box, chest"
        ],
        "correctAnswerFr": "Droite",
        "optionsFr": [
          "Gauche",
          "Va tout droit",
          "Droite",
          "Coffre"
        ],
        "explain": "\"Ci ndeyjoor\" = on the right.",
        "explainFr": "« Ci ndeyjoor » = à droite."
      },
      {
        "id": "wo-l7-m17",
        "type": "multiple-choice",
        "question": "What does \"Lekkool\" mean?",
        "questionFr": "Que veut dire « Lekkool » ?",
        "correctAnswer": "School",
        "options": [
          "School",
          "Left",
          "Chair",
          "Right"
        ],
        "correctAnswerFr": "École",
        "optionsFr": [
          "École",
          "Gauche",
          "Chaise",
          "Droite"
        ],
        "explain": "\"Lekkool\" = School.",
        "explainFr": "« Lekkool » = École."
      },
      {
        "id": "wo-l7-m18",
        "type": "multiple-choice",
        "question": "How do you say \"And you?\" in Wolof?",
        "questionFr": "Comment dit-on « Et toi ? » en wolof ?",
        "correctAnswer": "Yow nag?",
        "options": [
          "Tur",
          "Yow nag?",
          "Jërëjëf",
          "Naka nga tudd?"
        ],
        "explain": "\"Maa ngi fi rekk, yow nag?\" = I am fine, and you?",
        "explainFr": "« Maa ngi fi rekk, yow nag ? » = je vais bien, et toi ?"
      },
      {
        "id": "wo-l7-q20",
        "type": "multiple-choice",
        "question": "The elder is happy with you. What does \"Baax na lool\" mean?",
        "questionFr": "L'ancien est content. Que veut dire « Baax na lool » ?",
        "correctAnswer": "Very good",
        "options": [
          "Very good",
          "Go home",
          "Sit down",
          "Come back tomorrow"
        ],
        "correctAnswerFr": "Très bien",
        "optionsFr": [
          "Très bien",
          "Rentre chez toi",
          "Assieds-toi",
          "Reviens demain"
        ],
        "explain": "\"Baax na\" = it is good, \"lool\" = very. Now you are a child of the neighbourhood: Doomu gox!",
        "explainFr": "« Baax na » = c'est bien, « lool » = très. Te voilà enfant du quartier : Doomu gox !",
        "talk": {
          "who": "elder",
          "line": "Baax na lool, sama doom!",
          "wave": true
        }
      }
    ]
  },
  {
    "id": "wo-s1b-1",
    "stageId": "wolof-stage-1",
    "stage": 1,
    "section": 2,
    "lessonNumber": 1,
    "type": "vocabulary",
    "title": "Suba: the morning",
    "titleFr": "Suba : le matin",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-s1b1-q1",
        "type": "multiple-choice",
        "question": "Dawn in the neighbourhood. Moodu comes out of his house. What does he ask?",
        "questionFr": "L'aube au quartier. Moodu sort de chez lui. Que demande-t-il ?",
        "correctAnswer": "Did you sleep in peace?",
        "options": [
          "Did you sleep in peace?",
          "Are you hungry?",
          "Where are you going?",
          "Who are you?"
        ],
        "correctAnswerFr": "As-tu passé la nuit en paix ?",
        "optionsFr": [
          "As-tu passé la nuit en paix ?",
          "Tu as faim ?",
          "Où vas-tu ?",
          "Qui es-tu ?"
        ],
        "talk": {
          "who": "ugo",
          "line": "Jàmm nga fanaane?",
          "wave": true,
          "reply": "Jàmm rekk!"
        }
      },
      {
        "id": "wo-s1b1-q2",
        "type": "multiple-choice",
        "question": "What does \"Suba\" mean?",
        "questionFr": "Que veut dire « Suba » ?",
        "correctAnswer": "Morning",
        "options": [
          "No",
          "Did you sleep in peace? (good morning)",
          "Morning",
          "Very good"
        ],
        "correctAnswerFr": "Le matin",
        "optionsFr": [
          "Non",
          "As-tu passé la nuit en paix ? (bonjour)",
          "Le matin",
          "Très bien"
        ],
        "explain": "\"Suba\" = the morning, and also tomorrow.",
        "explainFr": "« Suba » = le matin, et aussi demain."
      },
      {
        "id": "wo-s1b1-q3",
        "type": "multiple-choice",
        "question": "What does \"Jàmm nga fanaane?\" mean?",
        "questionFr": "Que veut dire « Jàmm nga fanaane? » ?",
        "correctAnswer": "Did you sleep in peace? (good morning)",
        "options": [
          "Morning",
          "Did you sleep in peace? (good morning)",
          "No",
          "Very good"
        ],
        "correctAnswerFr": "As-tu passé la nuit en paix ? (bonjour)",
        "optionsFr": [
          "Le matin",
          "As-tu passé la nuit en paix ? (bonjour)",
          "Non",
          "Très bien"
        ],
        "explain": "\"Jàmm\" = peace, \"fanaan\" = spend the night: the morning greeting.",
        "explainFr": "« Jàmm » = paix, « fanaan » = passer la nuit : le bonjour du matin."
      },
      {
        "id": "wo-s1b1-q4",
        "type": "multiple-choice",
        "question": "Awa asks you to do something. Tap it in her room.",
        "questionFr": "Awa te demande quelque chose. Touche-le dans sa chambre.",
        "correctAnswer": "Put out the lantern",
        "options": [
          "Open the door",
          "Put out the lantern"
        ],
        "correctAnswerFr": "Éteindre la lanterne",
        "optionsFr": [
          "Ouvrir la porte",
          "Éteindre la lanterne"
        ],
        "explain": "\"Jant bi fenk na\" = the sun is up. Feyal lampa bi = put out the lamp.",
        "explainFr": "« Jant bi fenk na » = le soleil est levé. Feyal lampa bi = éteins la lampe.",
        "scene": {
          "start": {
            "door": "closed",
            "lamp": "on"
          },
          "line": "Jant bi fenk na. Feyal lampa bi."
        }
      },
      {
        "id": "wo-s1b1-q5",
        "type": "multiple-choice",
        "question": "What does \"Jàmm rekk\" mean?",
        "questionFr": "Que veut dire « Jàmm rekk » ?",
        "correctAnswer": "Peace only (I am fine)",
        "options": [
          "Very good",
          "No",
          "Peace only (I am fine)",
          "Yes"
        ],
        "correctAnswerFr": "La paix seulement (ça va)",
        "optionsFr": [
          "Très bien",
          "Non",
          "La paix seulement (ça va)",
          "Oui"
        ],
        "explain": "\"Jàmm rekk\" = Peace only (I am fine).",
        "explainFr": "« Jàmm rekk » = La paix seulement (ça va)."
      },
      {
        "id": "wo-s1b1-q6",
        "type": "multiple-choice",
        "question": "What does \"Baax na lool\" mean?",
        "questionFr": "Que veut dire « Baax na lool » ?",
        "correctAnswer": "Very good",
        "options": [
          "Morning",
          "Very good",
          "No",
          "Peace only (I am fine)"
        ],
        "correctAnswerFr": "Très bien",
        "optionsFr": [
          "Le matin",
          "Très bien",
          "Non",
          "La paix seulement (ça va)"
        ],
        "explain": "\"Lool\" = very, a lot.",
        "explainFr": "« Lool » = très, beaucoup."
      },
      {
        "id": "wo-s1b1-q7",
        "type": "multiple-choice",
        "question": "Awa asks you to do something. Tap it in her room.",
        "questionFr": "Awa te demande quelque chose. Touche-le dans sa chambre.",
        "correctAnswer": "Open the door",
        "options": [
          "Open the door",
          "Light the lantern"
        ],
        "correctAnswerFr": "Ouvrir la porte",
        "optionsFr": [
          "Ouvrir la porte",
          "Allumer la lanterne"
        ],
        "explain": "Morning air: open the door.",
        "explainFr": "L'air du matin : ouvre la porte.",
        "scene": {
          "start": {
            "door": "closed",
            "lamp": "off"
          },
          "line": "Su la neexee, ubbil bunt bi."
        }
      },
      {
        "id": "wo-s1b1-q8",
        "type": "multiple-choice",
        "question": "What does \"Déedéet\" mean?",
        "questionFr": "Que veut dire « Déedéet » ?",
        "correctAnswer": "No",
        "options": [
          "Very good",
          "Yes",
          "Peace only (I am fine)",
          "No"
        ],
        "correctAnswerFr": "Non",
        "optionsFr": [
          "Très bien",
          "Oui",
          "La paix seulement (ça va)",
          "Non"
        ],
        "explain": "\"Déedéet\" = No.",
        "explainFr": "« Déedéet » = Non."
      },
      {
        "id": "wo-s1b1-q9",
        "type": "multiple-choice",
        "question": "What does \"Waaw\" mean?",
        "questionFr": "Que veut dire « Waaw » ?",
        "correctAnswer": "Yes",
        "options": [
          "No",
          "Yes",
          "Peace only (I am fine)",
          "Very good"
        ],
        "correctAnswerFr": "Oui",
        "optionsFr": [
          "Non",
          "Oui",
          "La paix seulement (ça va)",
          "Très bien"
        ],
        "explain": "\"Waaw\" = Yes.",
        "explainFr": "« Waaw » = Oui."
      },
      {
        "id": "wo-s1b1-q10",
        "type": "multiple-choice",
        "question": "You did NOT sleep well. What can you answer?",
        "questionFr": "Tu n'as PAS bien dormi. Que peux-tu répondre ?",
        "correctAnswer": "Déedéet, fanaanuma bu baax",
        "options": [
          "Déedéet, fanaanuma bu baax",
          "Waaw, jàmm rekk",
          "Jërëjëf",
          "Fanaanal jàmm"
        ],
        "explain": "\"Déedéet\" = no, and \"-uma\" makes it NOT: fanaanuma bu baax = I did not spend the night well.",
        "explainFr": "« Déedéet » = non, et « -uma » rend la phrase négative : fanaanuma bu baax = je n'ai pas bien passé la nuit."
      },
      {
        "id": "wo-s1b1-q11",
        "type": "multiple-choice",
        "question": "How do you say \"Peace only (I am fine)\" in Wolof?",
        "questionFr": "Comment dit-on « La paix seulement (ça va) » en wolof ?",
        "correctAnswer": "Jàmm rekk",
        "options": [
          "Déedéet",
          "Suba",
          "Jàmm rekk",
          "Waaw"
        ],
        "explain": "\"Jàmm rekk\" = Peace only (I am fine).",
        "explainFr": "« Jàmm rekk » = La paix seulement (ça va)."
      },
      {
        "id": "wo-s1b1-q12",
        "type": "type-answer",
        "question": "Type \"Morning\" in Wolof",
        "questionFr": "Écris « Le matin » en wolof",
        "correctAnswer": "Suba",
        "explain": "\"Suba\" = the morning, and also tomorrow.",
        "explainFr": "« Suba » = le matin, et aussi demain."
      },
      {
        "id": "wo-s1b1-q13",
        "type": "multiple-choice",
        "question": "Do what Maam Ndiaye says: \"Jàmm nga fanaane, sama doom? Toogal.\"",
        "questionFr": "Fais ce que dit Maam Ndiaye : « Jàmm nga fanaane, sama doom? Toogal. »",
        "correctAnswer": "Sit down",
        "options": [
          "Sit down",
          "Stand up",
          "Come here",
          "Bring water"
        ],
        "correctAnswerFr": "Assieds-toi",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Viens ici",
          "Apporte de l'eau"
        ],
        "explain": "The elder greets you and says \"Toogal\" = sit down.",
        "explainFr": "L'ancien te salue et dit « Toogal » = assieds-toi.",
        "act": {
          "scene": "obi",
          "line": "Jàmm nga fanaane, sama doom? Toogal.",
          "npc": "elder"
        }
      },
      {
        "id": "wo-s1b1-q14",
        "type": "type-answer",
        "question": "Type \"Did you sleep in peace? (good morning)\" in Wolof",
        "questionFr": "Écris « As-tu passé la nuit en paix ? (bonjour) » en wolof",
        "correctAnswer": "Jàmm nga fanaane",
        "explain": "\"Jàmm\" = peace, \"fanaan\" = spend the night: the morning greeting.",
        "explainFr": "« Jàmm » = paix, « fanaan » = passer la nuit : le bonjour du matin."
      },
      {
        "id": "wo-s1b1-q15",
        "type": "multiple-choice",
        "question": "How do you say \"Morning\" in Wolof?",
        "questionFr": "Comment dit-on « Le matin » en wolof ?",
        "correctAnswer": "Suba",
        "options": [
          "Jàmm nga fanaane?",
          "Baax na lool",
          "Suba",
          "Jàmm rekk"
        ],
        "explain": "\"Suba\" = the morning, and also tomorrow.",
        "explainFr": "« Suba » = le matin, et aussi demain."
      },
      {
        "id": "wo-s1b1-q16",
        "type": "type-answer",
        "question": "Answer the elder: very good.",
        "questionFr": "Réponds à l'ancien : très bien.",
        "correctAnswer": "Baax na lool",
        "talk": {
          "who": "elder",
          "line": "Na nga def tey?",
          "reply": "Baax na!"
        }
      },
      {
        "id": "wo-s1b1-q17",
        "type": "multiple-choice",
        "question": "How do you say \"Very good\" in Wolof?",
        "questionFr": "Comment dit-on « Très bien » en wolof ?",
        "correctAnswer": "Baax na lool",
        "options": [
          "Waaw",
          "Suba",
          "Baax na lool",
          "Déedéet"
        ],
        "explain": "\"Lool\" = very, a lot.",
        "explainFr": "« Lool » = très, beaucoup."
      },
      {
        "id": "wo-s1b1-q18",
        "type": "multiple-choice",
        "question": "How do you say \"Did you sleep in peace? (good morning)\" in Wolof?",
        "questionFr": "Comment dit-on « As-tu passé la nuit en paix ? (bonjour) » en wolof ?",
        "correctAnswer": "Jàmm nga fanaane?",
        "options": [
          "Jàmm nga fanaane?",
          "Suba",
          "Déedéet",
          "Baax na lool"
        ],
        "explain": "\"Jàmm\" = peace, \"fanaan\" = spend the night: the morning greeting.",
        "explainFr": "« Jàmm » = paix, « fanaan » = passer la nuit : le bonjour du matin."
      },
      {
        "id": "wo-s1b1-q19",
        "type": "multiple-choice",
        "question": "How do you say \"Yes\" in Wolof?",
        "questionFr": "Comment dit-on « Oui » en wolof ?",
        "correctAnswer": "Waaw",
        "options": [
          "Waaw",
          "Déedéet",
          "Suba",
          "Jàmm rekk"
        ],
        "explain": "\"Waaw\" = Yes.",
        "explainFr": "« Waaw » = Oui."
      },
      {
        "id": "wo-s1b1-q20",
        "type": "multiple-choice",
        "question": "How do you say \"No\" in Wolof?",
        "questionFr": "Comment dit-on « Non » en wolof ?",
        "correctAnswer": "Déedéet",
        "options": [
          "Jàmm rekk",
          "Déedéet",
          "Baax na lool",
          "Waaw"
        ],
        "explain": "\"Déedéet\" = No.",
        "explainFr": "« Déedéet » = Non."
      }
    ]
  },
  {
    "id": "wo-s1b-2",
    "stageId": "wolof-stage-1",
    "stage": 1,
    "section": 2,
    "lessonNumber": 2,
    "type": "vocabulary",
    "title": "Bëccëg: midday and afternoon",
    "titleFr": "Bëccëg : midi et l'après-midi",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-s1b2-q1",
        "type": "multiple-choice",
        "question": "Midday heat. Awa comes in from the sun. What does she say?",
        "questionFr": "La chaleur de midi. Awa rentre du soleil. Que dit-elle ?",
        "correctAnswer": "How was your day? It is hot!",
        "options": [
          "How was your day? It is hot!",
          "Good morning! It is cold!",
          "Good night! It is late!",
          "Goodbye! It is raining!"
        ],
        "correctAnswerFr": "Comment va la journée ? Il fait chaud !",
        "optionsFr": [
          "Comment va la journée ? Il fait chaud !",
          "Bonjour ! Il fait froid !",
          "Bonne nuit ! Il est tard !",
          "Au revoir ! Il pleut !"
        ],
        "talk": {
          "who": "ada",
          "line": "Jàmm nga yendoo? Tàng na!",
          "wave": true,
          "reply": "Jàmm rekk!"
        }
      },
      {
        "id": "wo-s1b2-q2",
        "type": "multiple-choice",
        "question": "What does \"Bëccëg\" mean?",
        "questionFr": "Que veut dire « Bëccëg » ?",
        "correctAnswer": "Midday",
        "options": [
          "Rest",
          "Midday",
          "Come here",
          "It is hot"
        ],
        "correctAnswerFr": "Midi",
        "optionsFr": [
          "Repose-toi",
          "Midi",
          "Viens ici",
          "Il fait chaud"
        ],
        "explain": "\"Bëccëg\" = Midday.",
        "explainFr": "« Bëccëg » = Midi."
      },
      {
        "id": "wo-s1b2-q3",
        "type": "multiple-choice",
        "question": "What does \"Jàmm nga yendoo?\" mean?",
        "questionFr": "Que veut dire « Jàmm nga yendoo? » ?",
        "correctAnswer": "Did you spend the day in peace?",
        "options": [
          "Did you spend the day in peace?",
          "It is hot",
          "Midday",
          "Bring water"
        ],
        "correctAnswerFr": "As-tu passé la journée en paix ?",
        "optionsFr": [
          "As-tu passé la journée en paix ?",
          "Il fait chaud",
          "Midi",
          "Apporte de l'eau"
        ],
        "explain": "\"Yendu\" = spend the day: the afternoon greeting.",
        "explainFr": "« Yendu » = passer la journée : le bonjour de l'après-midi."
      },
      {
        "id": "wo-s1b2-q4",
        "type": "multiple-choice",
        "question": "What does \"Tàng na\" mean?",
        "questionFr": "Que veut dire « Tàng na » ?",
        "correctAnswer": "It is hot",
        "options": [
          "Rest",
          "It is hot",
          "Bring water",
          "Did you spend the day in peace?"
        ],
        "correctAnswerFr": "Il fait chaud",
        "optionsFr": [
          "Repose-toi",
          "Il fait chaud",
          "Apporte de l'eau",
          "As-tu passé la journée en paix ?"
        ],
        "explain": "\"Tàng na\" = It is hot.",
        "explainFr": "« Tàng na » = Il fait chaud."
      },
      {
        "id": "wo-s1b2-q5",
        "type": "multiple-choice",
        "question": "Maam Ndiaye sits in the shade. Moodu says \"Maam, noppalul.\" What does it mean?",
        "questionFr": "Maam Ndiaye est à l'ombre. Moodu dit « Maam, noppalul. » Qu'est-ce que ça veut dire ?",
        "correctAnswer": "Rest, grandparent",
        "options": [
          "Rest, grandparent",
          "Get up, grandparent",
          "Eat, grandparent",
          "Go home, grandparent"
        ],
        "correctAnswerFr": "Repose-toi, grand-parent",
        "optionsFr": [
          "Repose-toi, grand-parent",
          "Lève-toi, grand-parent",
          "Mange, grand-parent",
          "Rentre, grand-parent"
        ],
        "explain": "\"Noppalul\" = rest; \"Maam\" = grandparent, the respect word for an old person.",
        "explainFr": "« Noppalul » = repose-toi ; « Maam » = grand-parent."
      },
      {
        "id": "wo-s1b2-q6",
        "type": "multiple-choice",
        "question": "What does \"Kaay fii\" mean?",
        "questionFr": "Que veut dire « Kaay fii » ?",
        "correctAnswer": "Come here",
        "options": [
          "Come here",
          "It is hot",
          "Rest",
          "Midday"
        ],
        "correctAnswerFr": "Viens ici",
        "optionsFr": [
          "Viens ici",
          "Il fait chaud",
          "Repose-toi",
          "Midi"
        ],
        "explain": "\"Kaay\" = come (a command), \"fii\" = here.",
        "explainFr": "« Kaay » = viens, « fii » = ici."
      },
      {
        "id": "wo-s1b2-q7",
        "type": "multiple-choice",
        "question": "What does \"Indil ndox\" mean?",
        "questionFr": "Que veut dire « Indil ndox » ?",
        "correctAnswer": "Bring water",
        "options": [
          "Come here",
          "Did you spend the day in peace?",
          "Midday",
          "Bring water"
        ],
        "correctAnswerFr": "Apporte de l'eau",
        "optionsFr": [
          "Viens ici",
          "As-tu passé la journée en paix ?",
          "Midi",
          "Apporte de l'eau"
        ],
        "explain": "\"Indil\" = bring (indi + -l).",
        "explainFr": "« Indil » = apporte."
      },
      {
        "id": "wo-s1b2-q8",
        "type": "multiple-choice",
        "question": "What does \"Noppalul\" mean?",
        "questionFr": "Que veut dire « Noppalul » ?",
        "correctAnswer": "Rest",
        "options": [
          "Midday",
          "Come here",
          "Rest",
          "It is hot"
        ],
        "correctAnswerFr": "Repose-toi",
        "optionsFr": [
          "Midi",
          "Viens ici",
          "Repose-toi",
          "Il fait chaud"
        ],
        "explain": "\"Noppalul\" = Rest.",
        "explainFr": "« Noppalul » = Repose-toi."
      },
      {
        "id": "wo-s1b2-q9",
        "type": "multiple-choice",
        "question": "How do you say \"It is hot\" in Wolof?",
        "questionFr": "Comment dit-on « Il fait chaud » en wolof ?",
        "correctAnswer": "Tàng na",
        "options": [
          "Tàng na",
          "Bëccëg",
          "Kaay fii",
          "Jàmm nga yendoo?"
        ],
        "explain": "\"Tàng na\" = It is hot.",
        "explainFr": "« Tàng na » = Il fait chaud."
      },
      {
        "id": "wo-s1b2-q10",
        "type": "multiple-choice",
        "question": "How do you say \"Bring water\" in Wolof?",
        "questionFr": "Comment dit-on « Apporte de l'eau » en wolof ?",
        "correctAnswer": "Indil ndox",
        "options": [
          "Bëccëg",
          "Indil ndox",
          "Noppalul",
          "Jàmm nga yendoo?"
        ],
        "explain": "\"Indil\" = bring (indi + -l).",
        "explainFr": "« Indil » = apporte."
      },
      {
        "id": "wo-s1b2-q11",
        "type": "multiple-choice",
        "question": "Do what Awa says: \"Kaay fii!\"",
        "questionFr": "Fais ce que dit Awa : « Kaay fii! »",
        "correctAnswer": "Come here",
        "options": [
          "Sit down",
          "Stand up",
          "Come here",
          "Pick up the basket"
        ],
        "correctAnswerFr": "Viens ici",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Viens ici",
          "Ramasse le panier"
        ],
        "explain": "\"Kaay fii\" = come here.",
        "explainFr": "« Kaay fii » = viens ici.",
        "act": {
          "scene": "obi",
          "line": "Kaay fii!",
          "npc": "woman"
        }
      },
      {
        "id": "wo-s1b2-q12",
        "type": "type-answer",
        "question": "Type \"It is hot\" in Wolof",
        "questionFr": "Écris « Il fait chaud » en wolof",
        "correctAnswer": "Tàng na",
        "explain": "\"Tàng na\" = It is hot.",
        "explainFr": "« Tàng na » = Il fait chaud."
      },
      {
        "id": "wo-s1b2-q13",
        "type": "multiple-choice",
        "question": "How do you say \"Midday\" in Wolof?",
        "questionFr": "Comment dit-on « Midi » en wolof ?",
        "correctAnswer": "Bëccëg",
        "options": [
          "Tàng na",
          "Indil ndox",
          "Bëccëg",
          "Kaay fii"
        ],
        "explain": "\"Bëccëg\" = Midday.",
        "explainFr": "« Bëccëg » = Midi."
      },
      {
        "id": "wo-s1b2-q14",
        "type": "multiple-choice",
        "question": "Do what Awa says: \"Su la neexee, indil ndox.\"",
        "questionFr": "Fais ce que dit Awa : « Su la neexee, indil ndox. »",
        "correctAnswer": "Bring water",
        "options": [
          "Sit down",
          "Come here",
          "Bring water",
          "Pick up the basket"
        ],
        "correctAnswerFr": "Apporte de l'eau",
        "optionsFr": [
          "Assieds-toi",
          "Viens ici",
          "Apporte de l'eau",
          "Ramasse le panier"
        ],
        "explain": "\"Indil ndox\" = bring water.",
        "explainFr": "« Indil ndox » = apporte de l'eau.",
        "act": {
          "scene": "obi",
          "line": "Su la neexee, indil ndox.",
          "npc": "woman"
        }
      },
      {
        "id": "wo-s1b2-q15",
        "type": "multiple-choice",
        "question": "How do you say \"Rest\" in Wolof?",
        "questionFr": "Comment dit-on « Repose-toi » en wolof ?",
        "correctAnswer": "Noppalul",
        "options": [
          "Kaay fii",
          "Jàmm nga yendoo?",
          "Bëccëg",
          "Noppalul"
        ],
        "explain": "\"Noppalul\" = Rest.",
        "explainFr": "« Noppalul » = Repose-toi."
      },
      {
        "id": "wo-s1b2-q16",
        "type": "multiple-choice",
        "question": "How do you say \"Come here\" in Wolof?",
        "questionFr": "Comment dit-on « Viens ici » en wolof ?",
        "correctAnswer": "Kaay fii",
        "options": [
          "Tàng na",
          "Bëccëg",
          "Kaay fii",
          "Noppalul"
        ],
        "explain": "\"Kaay\" = come (a command), \"fii\" = here.",
        "explainFr": "« Kaay » = viens, « fii » = ici."
      },
      {
        "id": "wo-s1b2-q17",
        "type": "multiple-choice",
        "question": "2 pm. You meet Moodu in the street. Which greeting fits?",
        "questionFr": "14 h. Tu croises Moodu dans la rue. Quelle salutation convient ?",
        "correctAnswer": "Jàmm nga yendoo",
        "options": [
          "Jàmm nga yendoo",
          "Jàmm nga fanaane",
          "Fanaanal jàmm",
          "Ba suba"
        ]
      },
      {
        "id": "wo-s1b2-q18",
        "type": "type-answer",
        "question": "Type \"Midday\" in Wolof",
        "questionFr": "Écris « Midi » en wolof",
        "correctAnswer": "Bëccëg",
        "explain": "\"Bëccëg\" = Midday.",
        "explainFr": "« Bëccëg » = Midi."
      },
      {
        "id": "wo-s1b2-q19",
        "type": "type-answer",
        "question": "Type \"Did you spend the day in peace?\" in Wolof",
        "questionFr": "Écris « As-tu passé la journée en paix ? » en wolof",
        "correctAnswer": "Jàmm nga yendoo",
        "explain": "\"Yendu\" = spend the day: the afternoon greeting.",
        "explainFr": "« Yendu » = passer la journée : le bonjour de l'après-midi."
      },
      {
        "id": "wo-s1b2-q20",
        "type": "multiple-choice",
        "question": "How do you say \"Did you spend the day in peace?\" in Wolof?",
        "questionFr": "Comment dit-on « As-tu passé la journée en paix ? » en wolof ?",
        "correctAnswer": "Jàmm nga yendoo?",
        "options": [
          "Tàng na",
          "Jàmm nga yendoo?",
          "Noppalul",
          "Bëccëg"
        ],
        "explain": "\"Yendu\" = spend the day: the afternoon greeting.",
        "explainFr": "« Yendu » = passer la journée : le bonjour de l'après-midi."
      }
    ]
  },
  {
    "id": "wo-s1b-3",
    "stageId": "wolof-stage-1",
    "stage": 1,
    "section": 2,
    "lessonNumber": 3,
    "type": "vocabulary",
    "title": "Ngoon, guddi: evening and night",
    "titleFr": "Ngoon, guddi : le soir et la nuit",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-s1b3-q1",
        "type": "multiple-choice",
        "question": "What does \"Ngoon\" mean?",
        "questionFr": "Que veut dire « Ngoon » ?",
        "correctAnswer": "Evening",
        "options": [
          "Evening",
          "You too",
          "Night",
          "Good night"
        ],
        "correctAnswerFr": "Le soir",
        "optionsFr": [
          "Le soir",
          "Toi aussi",
          "La nuit",
          "Bonne nuit"
        ],
        "explain": "\"Ngoon\" = Evening.",
        "explainFr": "« Ngoon » = Le soir."
      },
      {
        "id": "wo-s1b3-q2",
        "type": "multiple-choice",
        "question": "Awa asks you to do something. Tap it in her room.",
        "questionFr": "Awa te demande quelque chose. Touche-le dans sa chambre.",
        "correctAnswer": "Light the lantern",
        "options": [
          "Close the door",
          "Light the lantern"
        ],
        "correctAnswerFr": "Allumer la lanterne",
        "optionsFr": [
          "Fermer la porte",
          "Allumer la lanterne"
        ],
        "explain": "\"Lëndëm na\" = it is dark. Taalal lampa bi = light the lamp.",
        "explainFr": "« Lëndëm na » = il fait sombre. Taalal lampa bi = allume la lampe.",
        "scene": {
          "start": {
            "door": "open",
            "lamp": "off"
          },
          "line": "Lëndëm na. Taalal lampa bi."
        }
      },
      {
        "id": "wo-s1b3-q3",
        "type": "multiple-choice",
        "question": "What does \"Guddi\" mean?",
        "questionFr": "Que veut dire « Guddi » ?",
        "correctAnswer": "Night",
        "options": [
          "Good night",
          "You too",
          "Night",
          "Evening"
        ],
        "correctAnswerFr": "La nuit",
        "optionsFr": [
          "Bonne nuit",
          "Toi aussi",
          "La nuit",
          "Le soir"
        ],
        "explain": "\"Guddi\" = Night.",
        "explainFr": "« Guddi » = La nuit."
      },
      {
        "id": "wo-s1b3-q4",
        "type": "multiple-choice",
        "question": "What does \"Fanaanal jàmm\" mean?",
        "questionFr": "Que veut dire « Fanaanal jàmm » ?",
        "correctAnswer": "Good night",
        "options": [
          "Night",
          "Evening",
          "I am tired",
          "Good night"
        ],
        "correctAnswerFr": "Bonne nuit",
        "optionsFr": [
          "La nuit",
          "Le soir",
          "Je suis fatigué",
          "Bonne nuit"
        ],
        "explain": "\"Fanaanal jàmm\" = spend the night in peace: good night.",
        "explainFr": "« Fanaanal jàmm » = passe la nuit en paix : bonne nuit."
      },
      {
        "id": "wo-s1b3-q5",
        "type": "multiple-choice",
        "question": "What does \"Lëndëm na\" mean?",
        "questionFr": "Que veut dire « Lëndëm na » ?",
        "correctAnswer": "It is dark",
        "options": [
          "You too",
          "I am tired",
          "Evening",
          "It is dark"
        ],
        "correctAnswerFr": "Il fait sombre",
        "optionsFr": [
          "Toi aussi",
          "Je suis fatigué",
          "Le soir",
          "Il fait sombre"
        ],
        "explain": "\"Lëndëm na\" = It is dark.",
        "explainFr": "« Lëndëm na » = Il fait sombre."
      },
      {
        "id": "wo-s1b3-q6",
        "type": "multiple-choice",
        "question": "Moodu yawns: \"Dama sonn.\" How is he?",
        "questionFr": "Moodu bâille : « Dama sonn. » Comment va-t-il ?",
        "correctAnswer": "He is tired",
        "options": [
          "He is tired",
          "He is hungry",
          "He is happy",
          "He is lost"
        ],
        "correctAnswerFr": "Il est fatigué",
        "optionsFr": [
          "Il est fatigué",
          "Il a faim",
          "Il est content",
          "Il est perdu"
        ],
        "talk": {
          "who": "ugo",
          "line": "Dama sonn."
        }
      },
      {
        "id": "wo-s1b3-q7",
        "type": "multiple-choice",
        "question": "What does \"Dama sonn\" mean?",
        "questionFr": "Que veut dire « Dama sonn » ?",
        "correctAnswer": "I am tired",
        "options": [
          "You too",
          "Evening",
          "I am tired",
          "It is dark"
        ],
        "correctAnswerFr": "Je suis fatigué",
        "optionsFr": [
          "Toi aussi",
          "Le soir",
          "Je suis fatigué",
          "Il fait sombre"
        ],
        "explain": "\"Dama sonn\" = I am tired.",
        "explainFr": "« Dama sonn » = Je suis fatigué."
      },
      {
        "id": "wo-s1b3-q8",
        "type": "multiple-choice",
        "question": "What does \"Yow itam\" mean?",
        "questionFr": "Que veut dire « Yow itam » ?",
        "correctAnswer": "You too",
        "options": [
          "You too",
          "I am tired",
          "Night",
          "Evening"
        ],
        "correctAnswerFr": "Toi aussi",
        "optionsFr": [
          "Toi aussi",
          "Je suis fatigué",
          "La nuit",
          "Le soir"
        ],
        "explain": "\"Itam\" = too, also.",
        "explainFr": "« Itam » = aussi."
      },
      {
        "id": "wo-s1b3-q9",
        "type": "multiple-choice",
        "question": "Awa asks you to do something. Tap it in her room.",
        "questionFr": "Awa te demande quelque chose. Touche-le dans sa chambre.",
        "correctAnswer": "Close the door",
        "options": [
          "Close the door",
          "Put out the lantern"
        ],
        "correctAnswerFr": "Fermer la porte",
        "optionsFr": [
          "Fermer la porte",
          "Éteindre la lanterne"
        ],
        "explain": "Night: close the door, then \"Fanaanal jàmm\" = good night.",
        "explainFr": "La nuit : ferme la porte, puis « Fanaanal jàmm » = bonne nuit.",
        "scene": {
          "start": {
            "door": "open",
            "lamp": "on"
          },
          "line": "Tëjal bunt bi. Fanaanal jàmm!"
        }
      },
      {
        "id": "wo-s1b3-q10",
        "type": "type-answer",
        "question": "Type \"Night\" in Wolof",
        "questionFr": "Écris « La nuit » en wolof",
        "correctAnswer": "Guddi",
        "explain": "\"Guddi\" = Night.",
        "explainFr": "« Guddi » = La nuit."
      },
      {
        "id": "wo-s1b3-q11",
        "type": "multiple-choice",
        "question": "How do you say \"It is dark\" in Wolof?",
        "questionFr": "Comment dit-on « Il fait sombre » en wolof ?",
        "correctAnswer": "Lëndëm na",
        "options": [
          "Dama sonn",
          "Yow itam",
          "Lëndëm na",
          "Guddi"
        ],
        "explain": "\"Lëndëm na\" = It is dark.",
        "explainFr": "« Lëndëm na » = Il fait sombre."
      },
      {
        "id": "wo-s1b3-q12",
        "type": "multiple-choice",
        "question": "Awa says \"Fanaanal jàmm!\" What do you answer?",
        "questionFr": "Awa dit « Fanaanal jàmm ! » Que réponds-tu ?",
        "correctAnswer": "Yow itam",
        "options": [
          "Yow itam",
          "Jàmm nga fanaane",
          "Jàmm nga yendoo",
          "Baal ma"
        ],
        "talk": {
          "who": "ada",
          "line": "Fanaanal jàmm!",
          "wave": true,
          "reply": "Yow itam!"
        }
      },
      {
        "id": "wo-s1b3-q13",
        "type": "type-answer",
        "question": "Type \"Good night\" in Wolof",
        "questionFr": "Écris « Bonne nuit » en wolof",
        "correctAnswer": "Fanaanal jàmm",
        "explain": "\"Fanaanal jàmm\" = spend the night in peace: good night.",
        "explainFr": "« Fanaanal jàmm » = passe la nuit en paix : bonne nuit."
      },
      {
        "id": "wo-s1b3-q14",
        "type": "multiple-choice",
        "question": "How do you say \"You too\" in Wolof?",
        "questionFr": "Comment dit-on « Toi aussi » en wolof ?",
        "correctAnswer": "Yow itam",
        "options": [
          "Dama sonn",
          "Ngoon",
          "Lëndëm na",
          "Yow itam"
        ],
        "explain": "\"Itam\" = too, also.",
        "explainFr": "« Itam » = aussi."
      },
      {
        "id": "wo-s1b3-q15",
        "type": "multiple-choice",
        "question": "How do you say \"Night\" in Wolof?",
        "questionFr": "Comment dit-on « La nuit » en wolof ?",
        "correctAnswer": "Guddi",
        "options": [
          "Dama sonn",
          "Lëndëm na",
          "Guddi",
          "Yow itam"
        ],
        "explain": "\"Guddi\" = Night.",
        "explainFr": "« Guddi » = La nuit."
      },
      {
        "id": "wo-s1b3-q16",
        "type": "multiple-choice",
        "question": "6 pm. You meet Awa at the tap. What do you say?",
        "questionFr": "18 h. Tu croises Awa au robinet. Que dis-tu ?",
        "correctAnswer": "Naka ngoon si",
        "options": [
          "Jàmm nga fanaane",
          "Jàmm nga yendoo",
          "Naka ngoon si",
          "Fanaanal jàmm"
        ],
        "explain": "Evening: Naka ngoon si (how is the evening?). Going to bed: Fanaanal jàmm.",
        "explainFr": "Le soir : Naka ngoon si (comment va la soirée ?). Au coucher : Fanaanal jàmm."
      },
      {
        "id": "wo-s1b3-q17",
        "type": "multiple-choice",
        "question": "How do you say \"Evening\" in Wolof?",
        "questionFr": "Comment dit-on « Le soir » en wolof ?",
        "correctAnswer": "Ngoon",
        "options": [
          "Lëndëm na",
          "Fanaanal jàmm",
          "Dama sonn",
          "Ngoon"
        ],
        "explain": "\"Ngoon\" = Evening.",
        "explainFr": "« Ngoon » = Le soir."
      },
      {
        "id": "wo-s1b3-q18",
        "type": "multiple-choice",
        "question": "How do you say \"Good night\" in Wolof?",
        "questionFr": "Comment dit-on « Bonne nuit » en wolof ?",
        "correctAnswer": "Fanaanal jàmm",
        "options": [
          "Yow itam",
          "Lëndëm na",
          "Guddi",
          "Fanaanal jàmm"
        ],
        "explain": "\"Fanaanal jàmm\" = spend the night in peace: good night.",
        "explainFr": "« Fanaanal jàmm » = passe la nuit en paix : bonne nuit."
      },
      {
        "id": "wo-s1b3-q19",
        "type": "multiple-choice",
        "question": "How do you say \"I am tired\" in Wolof?",
        "questionFr": "Comment dit-on « Je suis fatigué » en wolof ?",
        "correctAnswer": "Dama sonn",
        "options": [
          "Guddi",
          "Ngoon",
          "Dama sonn",
          "Fanaanal jàmm"
        ],
        "explain": "\"Dama sonn\" = I am tired.",
        "explainFr": "« Dama sonn » = Je suis fatigué."
      },
      {
        "id": "wo-s1b3-q20",
        "type": "type-answer",
        "question": "Type \"Evening\" in Wolof",
        "questionFr": "Écris « Le soir » en wolof",
        "correctAnswer": "Ngoon",
        "explain": "\"Ngoon\" = Evening.",
        "explainFr": "« Ngoon » = Le soir."
      }
    ]
  },
  {
    "id": "wo-s1b-4",
    "stageId": "wolof-stage-1",
    "stage": 1,
    "section": 2,
    "lessonNumber": 4,
    "type": "vocabulary",
    "title": "Tey, ëllëg, démb: today, tomorrow, yesterday",
    "titleFr": "Tey, ëllëg, démb : aujourd'hui, demain, hier",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-s1b4-q1",
        "type": "multiple-choice",
        "question": "Moodu says \"Ba ëllëg!\" When will you meet?",
        "questionFr": "Moodu dit « Ba ëllëg ! » Quand vous verrez-vous ?",
        "correctAnswer": "Tomorrow",
        "options": [
          "Tomorrow",
          "Today",
          "Tonight",
          "Never"
        ],
        "correctAnswerFr": "Demain",
        "optionsFr": [
          "Demain",
          "Aujourd'hui",
          "Ce soir",
          "Jamais"
        ],
        "explain": "\"Ëllëg\" = tomorrow; \"ba\" = until.",
        "explainFr": "« Ëllëg » = demain ; « ba » = jusqu'à.",
        "talk": {
          "who": "ugo",
          "line": "Ba ëllëg!",
          "wave": true,
          "reply": "Waaw!"
        }
      },
      {
        "id": "wo-s1b4-q2",
        "type": "multiple-choice",
        "question": "What does \"Tey\" mean?",
        "questionFr": "Que veut dire « Tey » ?",
        "correctAnswer": "Today",
        "options": [
          "See you another time",
          "Tomorrow",
          "Today",
          "Basket"
        ],
        "correctAnswerFr": "Aujourd'hui",
        "optionsFr": [
          "À une prochaine fois",
          "Demain",
          "Aujourd'hui",
          "Panier"
        ],
        "explain": "\"Tey\" = Today.",
        "explainFr": "« Tey » = Aujourd'hui."
      },
      {
        "id": "wo-s1b4-q3",
        "type": "multiple-choice",
        "question": "What does \"Ëllëg\" mean?",
        "questionFr": "Que veut dire « Ëllëg » ?",
        "correctAnswer": "Tomorrow",
        "options": [
          "Basket",
          "Let's go",
          "See you another time",
          "Tomorrow"
        ],
        "correctAnswerFr": "Demain",
        "optionsFr": [
          "Panier",
          "Allons-y",
          "À une prochaine fois",
          "Demain"
        ],
        "explain": "\"Ëllëg\" = Tomorrow.",
        "explainFr": "« Ëllëg » = Demain."
      },
      {
        "id": "wo-s1b4-q4",
        "type": "multiple-choice",
        "question": "What does \"Démb\" mean?",
        "questionFr": "Que veut dire « Démb » ?",
        "correctAnswer": "Yesterday",
        "options": [
          "See you another time",
          "Tomorrow",
          "Let's go",
          "Yesterday"
        ],
        "correctAnswerFr": "Hier",
        "optionsFr": [
          "À une prochaine fois",
          "Demain",
          "Allons-y",
          "Hier"
        ],
        "explain": "\"Démb\" = Yesterday.",
        "explainFr": "« Démb » = Hier."
      },
      {
        "id": "wo-s1b4-q5",
        "type": "multiple-choice",
        "question": "\"Démb dem naa marse.\" When did it happen?",
        "questionFr": "« Démb dem naa marse. » Quand est-ce arrivé ?",
        "correctAnswer": "Yesterday",
        "options": [
          "Yesterday",
          "Today",
          "Tonight",
          "Every day"
        ],
        "correctAnswerFr": "Hier",
        "optionsFr": [
          "Hier",
          "Aujourd'hui",
          "Ce soir",
          "Chaque jour"
        ],
        "explain": "\"Démb\" = yesterday; \"dem naa\" = I went; \"marse\" = the market.",
        "explainFr": "« Démb » = hier ; « dem naa » = je suis allé ; « marse » = le marché."
      },
      {
        "id": "wo-s1b4-q6",
        "type": "multiple-choice",
        "question": "What does \"Ba beneen yoon\" mean?",
        "questionFr": "Que veut dire « Ba beneen yoon » ?",
        "correctAnswer": "See you another time",
        "options": [
          "See you another time",
          "Tomorrow",
          "Yesterday",
          "Today"
        ],
        "correctAnswerFr": "À une prochaine fois",
        "optionsFr": [
          "À une prochaine fois",
          "Demain",
          "Hier",
          "Aujourd'hui"
        ],
        "explain": "\"Beneen yoon\" = another time.",
        "explainFr": "« Beneen yoon » = une autre fois."
      },
      {
        "id": "wo-s1b4-q7",
        "type": "multiple-choice",
        "question": "What does \"Nanu dem\" mean?",
        "questionFr": "Que veut dire « Nanu dem » ?",
        "correctAnswer": "Let's go",
        "options": [
          "Let's go",
          "See you another time",
          "Today",
          "Tomorrow"
        ],
        "correctAnswerFr": "Allons-y",
        "optionsFr": [
          "Allons-y",
          "À une prochaine fois",
          "Aujourd'hui",
          "Demain"
        ],
        "explain": "\"Nanu dem\" = Let's go.",
        "explainFr": "« Nanu dem » = Allons-y."
      },
      {
        "id": "wo-s1b4-q8",
        "type": "multiple-choice",
        "question": "What does \"Pañe\" mean?",
        "questionFr": "Que veut dire « Pañe » ?",
        "correctAnswer": "Basket",
        "options": [
          "See you another time",
          "Yesterday",
          "Today",
          "Basket"
        ],
        "correctAnswerFr": "Panier",
        "optionsFr": [
          "À une prochaine fois",
          "Hier",
          "Aujourd'hui",
          "Panier"
        ],
        "explain": "\"Pañe\" = Basket.",
        "explainFr": "« Pañe » = Panier."
      },
      {
        "id": "wo-s1b4-q9",
        "type": "multiple-choice",
        "question": "How do you say \"Basket\" in Wolof?",
        "questionFr": "Comment dit-on « Panier » en wolof ?",
        "correctAnswer": "Pañe",
        "options": [
          "Démb",
          "Pañe",
          "Nanu dem",
          "Ëllëg"
        ],
        "explain": "\"Pañe\" = Basket.",
        "explainFr": "« Pañe » = Panier."
      },
      {
        "id": "wo-s1b4-q10",
        "type": "multiple-choice",
        "question": "Do what Awa says: \"Su la neexee, jëlal pañe bi.\"",
        "questionFr": "Fais ce que dit Awa : « Su la neexee, jëlal pañe bi. »",
        "correctAnswer": "Pick up the basket",
        "options": [
          "Sit down",
          "Come here",
          "Bring water",
          "Pick up the basket"
        ],
        "correctAnswerFr": "Ramasse le panier",
        "optionsFr": [
          "Assieds-toi",
          "Viens ici",
          "Apporte de l'eau",
          "Ramasse le panier"
        ],
        "explain": "\"Jëlal\" = take, \"pañe bi\" = the basket.",
        "explainFr": "« Jëlal » = prends, « pañe bi » = le panier.",
        "act": {
          "scene": "obi",
          "line": "Su la neexee, jëlal pañe bi.",
          "npc": "woman"
        }
      },
      {
        "id": "wo-s1b4-q11",
        "type": "multiple-choice",
        "question": "How do you say \"Tomorrow\" in Wolof?",
        "questionFr": "Comment dit-on « Demain » en wolof ?",
        "correctAnswer": "Ëllëg",
        "options": [
          "Nanu dem",
          "Ba beneen yoon",
          "Pañe",
          "Ëllëg"
        ],
        "explain": "\"Ëllëg\" = Tomorrow.",
        "explainFr": "« Ëllëg » = Demain."
      },
      {
        "id": "wo-s1b4-q12",
        "type": "multiple-choice",
        "question": "How do you say \"Let's go\" in Wolof?",
        "questionFr": "Comment dit-on « Allons-y » en wolof ?",
        "correctAnswer": "Nanu dem",
        "options": [
          "Démb",
          "Ëllëg",
          "Nanu dem",
          "Tey"
        ],
        "explain": "\"Nanu dem\" = Let's go.",
        "explainFr": "« Nanu dem » = Allons-y."
      },
      {
        "id": "wo-s1b4-q13",
        "type": "multiple-choice",
        "question": "How do you say \"Yesterday\" in Wolof?",
        "questionFr": "Comment dit-on « Hier » en wolof ?",
        "correctAnswer": "Démb",
        "options": [
          "Nanu dem",
          "Ëllëg",
          "Ba beneen yoon",
          "Démb"
        ],
        "explain": "\"Démb\" = Yesterday.",
        "explainFr": "« Démb » = Hier."
      },
      {
        "id": "wo-s1b4-q14",
        "type": "multiple-choice",
        "question": "Which word means \"today\"?",
        "questionFr": "Quel mot veut dire « aujourd'hui » ?",
        "correctAnswer": "Tey",
        "options": [
          "Tey",
          "Ëllëg",
          "Démb",
          "Guddi"
        ]
      },
      {
        "id": "wo-s1b4-q15",
        "type": "multiple-choice",
        "question": "How do you say \"See you another time\" in Wolof?",
        "questionFr": "Comment dit-on « À une prochaine fois » en wolof ?",
        "correctAnswer": "Ba beneen yoon",
        "options": [
          "Ëllëg",
          "Démb",
          "Tey",
          "Ba beneen yoon"
        ],
        "explain": "\"Beneen yoon\" = another time.",
        "explainFr": "« Beneen yoon » = une autre fois."
      },
      {
        "id": "wo-s1b4-q16",
        "type": "type-answer",
        "question": "Type \"Today\" in Wolof",
        "questionFr": "Écris « Aujourd'hui » en wolof",
        "correctAnswer": "Tey",
        "explain": "\"Tey\" = Today.",
        "explainFr": "« Tey » = Aujourd'hui."
      },
      {
        "id": "wo-s1b4-q17",
        "type": "multiple-choice",
        "question": "How do you say \"Today\" in Wolof?",
        "questionFr": "Comment dit-on « Aujourd'hui » en wolof ?",
        "correctAnswer": "Tey",
        "options": [
          "Ba beneen yoon",
          "Ëllëg",
          "Nanu dem",
          "Tey"
        ],
        "explain": "\"Tey\" = Today.",
        "explainFr": "« Tey » = Aujourd'hui."
      },
      {
        "id": "wo-s1b4-q18",
        "type": "multiple-choice",
        "question": "Do what Moodu says: \"Jógal! Nanu dem.\"",
        "questionFr": "Fais ce que dit Moodu : « Jógal! Nanu dem. »",
        "correctAnswer": "Stand up",
        "options": [
          "Sit down",
          "Stand up",
          "Come here",
          "Take the yam"
        ],
        "correctAnswerFr": "Lève-toi",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Viens ici",
          "Prends l'igname"
        ],
        "explain": "\"Jógal\" = stand up, \"nanu dem\" = let us go.",
        "explainFr": "« Jógal » = lève-toi, « nanu dem » = allons-y.",
        "act": {
          "scene": "obi",
          "line": "Jógal! Nanu dem.",
          "npc": "ugo"
        }
      },
      {
        "id": "wo-s1b4-q19",
        "type": "type-answer",
        "question": "Type \"Tomorrow\" in Wolof",
        "questionFr": "Écris « Demain » en wolof",
        "correctAnswer": "Ëllëg",
        "explain": "\"Ëllëg\" = Tomorrow.",
        "explainFr": "« Ëllëg » = Demain."
      },
      {
        "id": "wo-s1b4-q20",
        "type": "type-answer",
        "question": "Type \"Yesterday\" in Wolof",
        "questionFr": "Écris « Hier » en wolof",
        "correctAnswer": "Démb",
        "explain": "\"Démb\" = Yesterday.",
        "explainFr": "« Démb » = Hier."
      }
    ]
  },
  {
    "id": "wo-s1b-5",
    "stageId": "wolof-stage-1",
    "stage": 1,
    "section": 2,
    "lessonNumber": 5,
    "type": "vocabulary",
    "title": "Revision: the greetings chest",
    "titleFr": "Révision : le coffre des salutations",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-s1b5-q1",
        "type": "type-answer",
        "question": "Type \"Did you sleep in peace? (good morning)\" in Wolof",
        "questionFr": "Écris « As-tu passé la nuit en paix ? (bonjour) » en wolof",
        "correctAnswer": "Jàmm nga fanaane",
        "explain": "\"Jàmm\" = peace, \"fanaan\" = spend the night: the morning greeting.",
        "explainFr": "« Jàmm » = paix, « fanaan » = passer la nuit : le bonjour du matin."
      },
      {
        "id": "wo-s1b5-q2",
        "type": "multiple-choice",
        "question": "Awa asks you to do something. Tap it in her room.",
        "questionFr": "Awa te demande quelque chose. Touche-le dans sa chambre.",
        "correctAnswer": "Put out the lantern",
        "options": [
          "Open the door",
          "Put out the lantern"
        ],
        "correctAnswerFr": "Éteindre la lanterne",
        "optionsFr": [
          "Ouvrir la porte",
          "Éteindre la lanterne"
        ],
        "explain": "\"Jant bi fenk na\" = the sun is up. Feyal lampa bi = put out the lamp.",
        "explainFr": "« Jant bi fenk na » = le soleil est levé. Feyal lampa bi = éteins la lampe.",
        "scene": {
          "start": {
            "door": "closed",
            "lamp": "on"
          },
          "line": "Jant bi fenk na. Feyal lampa bi."
        }
      },
      {
        "id": "wo-s1b5-q3",
        "type": "multiple-choice",
        "question": "Do what Awa says: \"Kaay fii!\"",
        "questionFr": "Fais ce que dit Awa : « Kaay fii! »",
        "correctAnswer": "Come here",
        "options": [
          "Sit down",
          "Stand up",
          "Come here",
          "Pick up the basket"
        ],
        "correctAnswerFr": "Viens ici",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Viens ici",
          "Ramasse le panier"
        ],
        "explain": "\"Kaay fii\" = come here.",
        "explainFr": "« Kaay fii » = viens ici.",
        "act": {
          "scene": "obi",
          "line": "Kaay fii!",
          "npc": "woman"
        }
      },
      {
        "id": "wo-s1b5-q4",
        "type": "multiple-choice",
        "question": "How do you say \"Very good\" in Wolof?",
        "questionFr": "Comment dit-on « Très bien » en wolof ?",
        "correctAnswer": "Baax na lool",
        "options": [
          "Waaw",
          "Suba",
          "Baax na lool",
          "Déedéet"
        ],
        "explain": "\"Lool\" = very, a lot.",
        "explainFr": "« Lool » = très, beaucoup."
      },
      {
        "id": "wo-s1b5-q5",
        "type": "type-answer",
        "question": "Type \"Midday\" in Wolof",
        "questionFr": "Écris « Midi » en wolof",
        "correctAnswer": "Bëccëg",
        "explain": "\"Bëccëg\" = Midday.",
        "explainFr": "« Bëccëg » = Midi."
      },
      {
        "id": "wo-s1b5-q6",
        "type": "multiple-choice",
        "question": "What does \"Waaw\" mean?",
        "questionFr": "Que veut dire « Waaw » ?",
        "correctAnswer": "Yes",
        "options": [
          "No",
          "Yes",
          "Peace only (I am fine)",
          "Very good"
        ],
        "correctAnswerFr": "Oui",
        "optionsFr": [
          "Non",
          "Oui",
          "La paix seulement (ça va)",
          "Très bien"
        ],
        "explain": "\"Waaw\" = Yes.",
        "explainFr": "« Waaw » = Oui."
      },
      {
        "id": "wo-s1b5-q7",
        "type": "multiple-choice",
        "question": "What does \"Lëndëm na\" mean?",
        "questionFr": "Que veut dire « Lëndëm na » ?",
        "correctAnswer": "It is dark",
        "options": [
          "You too",
          "I am tired",
          "Evening",
          "It is dark"
        ],
        "correctAnswerFr": "Il fait sombre",
        "optionsFr": [
          "Toi aussi",
          "Je suis fatigué",
          "Le soir",
          "Il fait sombre"
        ],
        "explain": "\"Lëndëm na\" = It is dark.",
        "explainFr": "« Lëndëm na » = Il fait sombre."
      },
      {
        "id": "wo-s1b5-q8",
        "type": "multiple-choice",
        "question": "Do what Moodu says: \"Jógal! Nanu dem.\"",
        "questionFr": "Fais ce que dit Moodu : « Jógal! Nanu dem. »",
        "correctAnswer": "Stand up",
        "options": [
          "Sit down",
          "Stand up",
          "Come here",
          "Take the yam"
        ],
        "correctAnswerFr": "Lève-toi",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Viens ici",
          "Prends l'igname"
        ],
        "explain": "\"Jógal\" = stand up, \"nanu dem\" = let us go.",
        "explainFr": "« Jógal » = lève-toi, « nanu dem » = allons-y.",
        "act": {
          "scene": "obi",
          "line": "Jógal! Nanu dem.",
          "npc": "ugo"
        }
      },
      {
        "id": "wo-s1b5-q9",
        "type": "multiple-choice",
        "question": "What does \"Bëccëg\" mean?",
        "questionFr": "Que veut dire « Bëccëg » ?",
        "correctAnswer": "Midday",
        "options": [
          "Rest",
          "Midday",
          "Come here",
          "It is hot"
        ],
        "correctAnswerFr": "Midi",
        "optionsFr": [
          "Repose-toi",
          "Midi",
          "Viens ici",
          "Il fait chaud"
        ],
        "explain": "\"Bëccëg\" = Midday.",
        "explainFr": "« Bëccëg » = Midi."
      },
      {
        "id": "wo-s1b5-q10",
        "type": "multiple-choice",
        "question": "Maam Ndiaye sits in the shade. Moodu says \"Maam, noppalul.\" What does it mean?",
        "questionFr": "Maam Ndiaye est à l'ombre. Moodu dit « Maam, noppalul. » Qu'est-ce que ça veut dire ?",
        "correctAnswer": "Rest, grandparent",
        "options": [
          "Rest, grandparent",
          "Get up, grandparent",
          "Eat, grandparent",
          "Go home, grandparent"
        ],
        "correctAnswerFr": "Repose-toi, grand-parent",
        "optionsFr": [
          "Repose-toi, grand-parent",
          "Lève-toi, grand-parent",
          "Mange, grand-parent",
          "Rentre, grand-parent"
        ],
        "explain": "\"Noppalul\" = rest; \"Maam\" = grandparent, the respect word for an old person.",
        "explainFr": "« Noppalul » = repose-toi ; « Maam » = grand-parent."
      },
      {
        "id": "wo-s1b5-q11",
        "type": "multiple-choice",
        "question": "What does \"Indil ndox\" mean?",
        "questionFr": "Que veut dire « Indil ndox » ?",
        "correctAnswer": "Bring water",
        "options": [
          "Come here",
          "Did you spend the day in peace?",
          "Midday",
          "Bring water"
        ],
        "correctAnswerFr": "Apporte de l'eau",
        "optionsFr": [
          "Viens ici",
          "As-tu passé la journée en paix ?",
          "Midi",
          "Apporte de l'eau"
        ],
        "explain": "\"Indil\" = bring (indi + -l).",
        "explainFr": "« Indil » = apporte."
      },
      {
        "id": "wo-s1b5-q12",
        "type": "multiple-choice",
        "question": "Awa asks you to do something. Tap it in her room.",
        "questionFr": "Awa te demande quelque chose. Touche-le dans sa chambre.",
        "correctAnswer": "Close the door",
        "options": [
          "Close the door",
          "Put out the lantern"
        ],
        "correctAnswerFr": "Fermer la porte",
        "optionsFr": [
          "Fermer la porte",
          "Éteindre la lanterne"
        ],
        "explain": "Night: close the door, then \"Fanaanal jàmm\" = good night.",
        "explainFr": "La nuit : ferme la porte, puis « Fanaanal jàmm » = bonne nuit.",
        "scene": {
          "start": {
            "door": "open",
            "lamp": "on"
          },
          "line": "Tëjal bunt bi. Fanaanal jàmm!"
        }
      },
      {
        "id": "wo-s1b5-q13",
        "type": "multiple-choice",
        "question": "What does \"Ëllëg\" mean?",
        "questionFr": "Que veut dire « Ëllëg » ?",
        "correctAnswer": "Tomorrow",
        "options": [
          "Basket",
          "Let's go",
          "See you another time",
          "Tomorrow"
        ],
        "correctAnswerFr": "Demain",
        "optionsFr": [
          "Panier",
          "Allons-y",
          "À une prochaine fois",
          "Demain"
        ],
        "explain": "\"Ëllëg\" = Tomorrow.",
        "explainFr": "« Ëllëg » = Demain."
      },
      {
        "id": "wo-s1b5-q14",
        "type": "multiple-choice",
        "question": "How do you say \"Yes\" in Wolof?",
        "questionFr": "Comment dit-on « Oui » en wolof ?",
        "correctAnswer": "Waaw",
        "options": [
          "Waaw",
          "Déedéet",
          "Suba",
          "Jàmm rekk"
        ],
        "explain": "\"Waaw\" = Yes.",
        "explainFr": "« Waaw » = Oui."
      },
      {
        "id": "wo-s1b5-q15",
        "type": "type-answer",
        "question": "Type \"Good night\" in Wolof",
        "questionFr": "Écris « Bonne nuit » en wolof",
        "correctAnswer": "Fanaanal jàmm",
        "explain": "\"Fanaanal jàmm\" = spend the night in peace: good night.",
        "explainFr": "« Fanaanal jàmm » = passe la nuit en paix : bonne nuit."
      },
      {
        "id": "wo-s1b5-q16",
        "type": "multiple-choice",
        "question": "What does \"Pañe\" mean?",
        "questionFr": "Que veut dire « Pañe » ?",
        "correctAnswer": "Basket",
        "options": [
          "See you another time",
          "Yesterday",
          "Today",
          "Basket"
        ],
        "correctAnswerFr": "Panier",
        "optionsFr": [
          "À une prochaine fois",
          "Hier",
          "Aujourd'hui",
          "Panier"
        ],
        "explain": "\"Pañe\" = Basket.",
        "explainFr": "« Pañe » = Panier."
      },
      {
        "id": "wo-s1b5-q17",
        "type": "multiple-choice",
        "question": "6 pm. You meet Awa at the tap. What do you say?",
        "questionFr": "18 h. Tu croises Awa au robinet. Que dis-tu ?",
        "correctAnswer": "Naka ngoon si",
        "options": [
          "Jàmm nga fanaane",
          "Jàmm nga yendoo",
          "Naka ngoon si",
          "Fanaanal jàmm"
        ],
        "explain": "Evening: Naka ngoon si (how is the evening?). Going to bed: Fanaanal jàmm.",
        "explainFr": "Le soir : Naka ngoon si (comment va la soirée ?). Au coucher : Fanaanal jàmm."
      },
      {
        "id": "wo-s1b5-q18",
        "type": "type-answer",
        "question": "Type \"Today\" in Wolof",
        "questionFr": "Écris « Aujourd'hui » en wolof",
        "correctAnswer": "Tey",
        "explain": "\"Tey\" = Today.",
        "explainFr": "« Tey » = Aujourd'hui."
      },
      {
        "id": "wo-s1b5-q19",
        "type": "multiple-choice",
        "question": "How do you say \"Yesterday\" in Wolof?",
        "questionFr": "Comment dit-on « Hier » en wolof ?",
        "correctAnswer": "Démb",
        "options": [
          "Nanu dem",
          "Ëllëg",
          "Ba beneen yoon",
          "Démb"
        ],
        "explain": "\"Démb\" = Yesterday.",
        "explainFr": "« Démb » = Hier."
      },
      {
        "id": "wo-s1b5-q20",
        "type": "multiple-choice",
        "question": "How do you say \"Evening\" in Wolof?",
        "questionFr": "Comment dit-on « Le soir » en wolof ?",
        "correctAnswer": "Ngoon",
        "options": [
          "Lëndëm na",
          "Fanaanal jàmm",
          "Dama sonn",
          "Ngoon"
        ],
        "explain": "\"Ngoon\" = Evening.",
        "explainFr": "« Ngoon » = Le soir."
      }
    ]
  },
  {
    "id": "wo-s1b-6",
    "stageId": "wolof-stage-1",
    "stage": 1,
    "section": 2,
    "lessonNumber": 6,
    "type": "vocabulary",
    "title": "Bés bu lépp: a day of greetings",
    "titleFr": "Bés bu lépp : une journée de salutations",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-s1b6-q1",
        "type": "multiple-choice",
        "question": "Morning. Moodu asks \"Jàmm nga fanaane?\" What do you answer?",
        "questionFr": "Le matin. Moodu demande « Jàmm nga fanaane ? » Que réponds-tu ?",
        "correctAnswer": "Jàmm rekk",
        "options": [
          "Jàmm rekk",
          "Fanaanal jàmm",
          "Naka ngoon si",
          "Baal ma"
        ],
        "talk": {
          "who": "ugo",
          "line": "Jàmm nga fanaane?",
          "wave": true,
          "reply": "Baax na!"
        }
      },
      {
        "id": "wo-s1b6-q2",
        "type": "multiple-choice",
        "question": "How do you say \"It is hot\" in Wolof?",
        "questionFr": "Comment dit-on « Il fait chaud » en wolof ?",
        "correctAnswer": "Tàng na",
        "options": [
          "Tàng na",
          "Bëccëg",
          "Kaay fii",
          "Jàmm nga yendoo?"
        ],
        "explain": "\"Tàng na\" = It is hot.",
        "explainFr": "« Tàng na » = Il fait chaud."
      },
      {
        "id": "wo-s1b6-q3",
        "type": "multiple-choice",
        "question": "What does \"Nanu dem\" mean?",
        "questionFr": "Que veut dire « Nanu dem » ?",
        "correctAnswer": "Let's go",
        "options": [
          "Let's go",
          "See you another time",
          "Today",
          "Tomorrow"
        ],
        "correctAnswerFr": "Allons-y",
        "optionsFr": [
          "Allons-y",
          "À une prochaine fois",
          "Aujourd'hui",
          "Demain"
        ],
        "explain": "\"Nanu dem\" = Let's go.",
        "explainFr": "« Nanu dem » = Allons-y."
      },
      {
        "id": "wo-s1b6-q4",
        "type": "multiple-choice",
        "question": "Awa asks you to do something. Tap it in her room.",
        "questionFr": "Awa te demande quelque chose. Touche-le dans sa chambre.",
        "correctAnswer": "Put out the lantern",
        "options": [
          "Close the door",
          "Put out the lantern"
        ],
        "correctAnswerFr": "Éteindre la lanterne",
        "optionsFr": [
          "Fermer la porte",
          "Éteindre la lanterne"
        ],
        "explain": "The sun is up: put out the lamp.",
        "explainFr": "Le soleil est levé : éteins la lampe.",
        "scene": {
          "start": {
            "door": "open",
            "lamp": "on"
          },
          "line": "Jant bi fenk na. Feyal lampa bi."
        }
      },
      {
        "id": "wo-s1b6-q5",
        "type": "type-answer",
        "question": "Type \"Today\" in Wolof",
        "questionFr": "Écris « Aujourd'hui » en wolof",
        "correctAnswer": "Tey",
        "explain": "\"Tey\" = Today.",
        "explainFr": "« Tey » = Aujourd'hui."
      },
      {
        "id": "wo-s1b6-q6",
        "type": "multiple-choice",
        "question": "You did NOT sleep well. What can you answer?",
        "questionFr": "Tu n'as PAS bien dormi. Que peux-tu répondre ?",
        "correctAnswer": "Déedéet, fanaanuma bu baax",
        "options": [
          "Déedéet, fanaanuma bu baax",
          "Waaw, jàmm rekk",
          "Jërëjëf",
          "Fanaanal jàmm"
        ],
        "explain": "\"Déedéet\" = no, and \"-uma\" makes it NOT: fanaanuma bu baax = I did not spend the night well.",
        "explainFr": "« Déedéet » = non, et « -uma » rend la phrase négative : fanaanuma bu baax = je n'ai pas bien passé la nuit."
      },
      {
        "id": "wo-s1b6-q7",
        "type": "multiple-choice",
        "question": "Do what Maam Ndiaye says: \"Sama doom, su la neexee, indil ndox.\"",
        "questionFr": "Fais ce que dit Maam Ndiaye : « Sama doom, su la neexee, indil ndox. »",
        "correctAnswer": "Bring water",
        "options": [
          "Sit down",
          "Come here",
          "Bring water",
          "Take the yam"
        ],
        "correctAnswerFr": "Apporte de l'eau",
        "optionsFr": [
          "Assieds-toi",
          "Viens ici",
          "Apporte de l'eau",
          "Prends l'igname"
        ],
        "explain": "The elder asks for water.",
        "explainFr": "L'ancien demande de l'eau.",
        "act": {
          "scene": "obi",
          "line": "Sama doom, su la neexee, indil ndox.",
          "npc": "elder"
        }
      },
      {
        "id": "wo-s1b6-q8",
        "type": "type-answer",
        "question": "Type \"Did you sleep in peace? (good morning)\" in Wolof",
        "questionFr": "Écris « As-tu passé la nuit en paix ? (bonjour) » en wolof",
        "correctAnswer": "Jàmm nga fanaane",
        "explain": "\"Jàmm\" = peace, \"fanaan\" = spend the night: the morning greeting.",
        "explainFr": "« Jàmm » = paix, « fanaan » = passer la nuit : le bonjour du matin."
      },
      {
        "id": "wo-s1b6-q9",
        "type": "multiple-choice",
        "question": "What does \"Ëllëg\" mean?",
        "questionFr": "Que veut dire « Ëllëg » ?",
        "correctAnswer": "Tomorrow",
        "options": [
          "Basket",
          "Let's go",
          "See you another time",
          "Tomorrow"
        ],
        "correctAnswerFr": "Demain",
        "optionsFr": [
          "Panier",
          "Allons-y",
          "À une prochaine fois",
          "Demain"
        ],
        "explain": "\"Ëllëg\" = Tomorrow.",
        "explainFr": "« Ëllëg » = Demain."
      },
      {
        "id": "wo-s1b6-q10",
        "type": "multiple-choice",
        "question": "1 pm: Awa comes by.",
        "questionFr": "13 h : Awa passe.",
        "correctAnswer": "Jàmm nga yendoo",
        "options": [
          "Jàmm nga fanaane",
          "Jàmm nga yendoo",
          "Naka ngoon si",
          "Fanaanal jàmm"
        ],
        "talk": {
          "who": "ada",
          "line": "Jàmm nga yendoo!",
          "wave": true
        }
      },
      {
        "id": "wo-s1b6-q11",
        "type": "multiple-choice",
        "question": "How do you say \"Tomorrow\" in Wolof?",
        "questionFr": "Comment dit-on « Demain » en wolof ?",
        "correctAnswer": "Ëllëg",
        "options": [
          "Nanu dem",
          "Ba beneen yoon",
          "Pañe",
          "Ëllëg"
        ],
        "explain": "\"Ëllëg\" = Tomorrow.",
        "explainFr": "« Ëllëg » = Demain."
      },
      {
        "id": "wo-s1b6-q12",
        "type": "multiple-choice",
        "question": "How do you say \"Peace only (I am fine)\" in Wolof?",
        "questionFr": "Comment dit-on « La paix seulement (ça va) » en wolof ?",
        "correctAnswer": "Jàmm rekk",
        "options": [
          "Déedéet",
          "Suba",
          "Jàmm rekk",
          "Waaw"
        ],
        "explain": "\"Jàmm rekk\" = Peace only (I am fine).",
        "explainFr": "« Jàmm rekk » = La paix seulement (ça va)."
      },
      {
        "id": "wo-s1b6-q13",
        "type": "multiple-choice",
        "question": "7 pm: Maam Ndiaye walks past.",
        "questionFr": "19 h : Maam Ndiaye passe.",
        "correctAnswer": "Naka ngoon si",
        "options": [
          "Jàmm nga fanaane",
          "Jàmm nga yendoo",
          "Naka ngoon si",
          "Fanaanal jàmm"
        ]
      },
      {
        "id": "wo-s1b6-q14",
        "type": "multiple-choice",
        "question": "How do you say \"Basket\" in Wolof?",
        "questionFr": "Comment dit-on « Panier » en wolof ?",
        "correctAnswer": "Pañe",
        "options": [
          "Démb",
          "Pañe",
          "Nanu dem",
          "Ëllëg"
        ],
        "explain": "\"Pañe\" = Basket.",
        "explainFr": "« Pañe » = Panier."
      },
      {
        "id": "wo-s1b6-q15",
        "type": "multiple-choice",
        "question": "What does \"Ngoon\" mean?",
        "questionFr": "Que veut dire « Ngoon » ?",
        "correctAnswer": "Evening",
        "options": [
          "Evening",
          "You too",
          "Night",
          "Good night"
        ],
        "correctAnswerFr": "Le soir",
        "optionsFr": [
          "Le soir",
          "Toi aussi",
          "La nuit",
          "Bonne nuit"
        ],
        "explain": "\"Ngoon\" = Evening.",
        "explainFr": "« Ngoon » = Le soir."
      },
      {
        "id": "wo-s1b6-q16",
        "type": "multiple-choice",
        "question": "Awa asks you to do something. Tap it in her room.",
        "questionFr": "Awa te demande quelque chose. Touche-le dans sa chambre.",
        "correctAnswer": "Light the lantern",
        "options": [
          "Open the door",
          "Light the lantern"
        ],
        "correctAnswerFr": "Allumer la lanterne",
        "optionsFr": [
          "Ouvrir la porte",
          "Allumer la lanterne"
        ],
        "explain": "It is dark: light the lamp.",
        "explainFr": "Il fait sombre : allume la lampe.",
        "scene": {
          "start": {
            "door": "closed",
            "lamp": "off"
          },
          "line": "Lëndëm na. Taalal lampa bi."
        }
      },
      {
        "id": "wo-s1b6-q17",
        "type": "multiple-choice",
        "question": "How do you say \"Good night\" in Wolof?",
        "questionFr": "Comment dit-on « Bonne nuit » en wolof ?",
        "correctAnswer": "Fanaanal jàmm",
        "options": [
          "Yow itam",
          "Lëndëm na",
          "Guddi",
          "Fanaanal jàmm"
        ],
        "explain": "\"Fanaanal jàmm\" = spend the night in peace: good night.",
        "explainFr": "« Fanaanal jàmm » = passe la nuit en paix : bonne nuit."
      },
      {
        "id": "wo-s1b6-q18",
        "type": "multiple-choice",
        "question": "How do you say \"No\" in Wolof?",
        "questionFr": "Comment dit-on « Non » en wolof ?",
        "correctAnswer": "Déedéet",
        "options": [
          "Jàmm rekk",
          "Déedéet",
          "Baax na lool",
          "Waaw"
        ],
        "explain": "\"Déedéet\" = No.",
        "explainFr": "« Déedéet » = Non."
      },
      {
        "id": "wo-s1b6-q19",
        "type": "multiple-choice",
        "question": "Night. Awa says \"Fanaanal jàmm!\" What do you answer?",
        "questionFr": "La nuit. Awa dit « Fanaanal jàmm ! » Que réponds-tu ?",
        "correctAnswer": "Yow itam",
        "options": [
          "Yow itam",
          "Jàmm nga fanaane",
          "Jàmm nga yendoo",
          "Baal ma"
        ],
        "talk": {
          "who": "ada",
          "line": "Fanaanal jàmm!",
          "wave": true
        }
      },
      {
        "id": "wo-s1b6-q20",
        "type": "type-answer",
        "question": "Type \"Did you spend the day in peace?\" in Wolof",
        "questionFr": "Écris « As-tu passé la journée en paix ? » en wolof",
        "correctAnswer": "Jàmm nga yendoo",
        "explain": "\"Yendu\" = spend the day: the afternoon greeting.",
        "explainFr": "« Yendu » = passer la journée : le bonjour de l'après-midi."
      }
    ]
  },
  {
    "id": "wo-s1b-7",
    "stageId": "wolof-stage-1",
    "stage": 1,
    "section": 2,
    "lessonNumber": 7,
    "type": "vocabulary",
    "title": "The greetings test",
    "titleFr": "L'épreuve des salutations",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-s1b7-q1",
        "type": "multiple-choice",
        "question": "The greetings test. Maam Ndiaye says \"Jàmm nga fanaane!\" What is the best answer?",
        "questionFr": "L'épreuve des salutations. Maam Ndiaye dit « Jàmm nga fanaane ! » Quelle est la meilleure réponse ?",
        "correctAnswer": "Jàmm rekk, Maam",
        "options": [
          "Jàmm rekk, Maam",
          "Jàmm rekk, sama xarit",
          "Fanaanal jàmm",
          "Déedéet"
        ],
        "explain": "He is an elder, so add \"Maam\" (grandparent). \"Sama xarit\" (my friend) is for someone your age.",
        "explainFr": "C'est un ancien, alors ajoute « Maam » (grand-parent). « Sama xarit » (mon ami) est pour quelqu'un de ton âge.",
        "talk": {
          "who": "elder",
          "line": "Jàmm nga fanaane!",
          "wave": true,
          "reply": "Baax na!"
        }
      },
      {
        "id": "wo-s1b7-m1",
        "type": "multiple-choice",
        "question": "What does \"Lëndëm na\" mean?",
        "questionFr": "Que veut dire « Lëndëm na » ?",
        "correctAnswer": "It is dark",
        "options": [
          "You too",
          "I am tired",
          "Evening",
          "It is dark"
        ],
        "correctAnswerFr": "Il fait sombre",
        "optionsFr": [
          "Toi aussi",
          "Je suis fatigué",
          "Le soir",
          "Il fait sombre"
        ],
        "explain": "\"Lëndëm na\" = It is dark.",
        "explainFr": "« Lëndëm na » = Il fait sombre."
      },
      {
        "id": "wo-s1b7-m2",
        "type": "multiple-choice",
        "question": "Awa asks you to do something. Tap it in her room.",
        "questionFr": "Awa te demande quelque chose. Touche-le dans sa chambre.",
        "correctAnswer": "Put out the lantern",
        "options": [
          "Close the door",
          "Put out the lantern"
        ],
        "correctAnswerFr": "Éteindre la lanterne",
        "optionsFr": [
          "Fermer la porte",
          "Éteindre la lanterne"
        ],
        "explain": "The sun is up: put out the lamp.",
        "explainFr": "Le soleil est levé : éteins la lampe.",
        "scene": {
          "start": {
            "door": "open",
            "lamp": "on"
          },
          "line": "Jant bi fenk na. Feyal lampa bi."
        }
      },
      {
        "id": "wo-s1b7-m3",
        "type": "type-answer",
        "question": "Type \"It is hot\" in Wolof",
        "questionFr": "Écris « Il fait chaud » en wolof",
        "correctAnswer": "Tàng na",
        "explain": "\"Tàng na\" = It is hot.",
        "explainFr": "« Tàng na » = Il fait chaud."
      },
      {
        "id": "wo-s1b7-m4",
        "type": "multiple-choice",
        "question": "What does \"Déedéet\" mean?",
        "questionFr": "Que veut dire « Déedéet » ?",
        "correctAnswer": "No",
        "options": [
          "Very good",
          "Yes",
          "Peace only (I am fine)",
          "No"
        ],
        "correctAnswerFr": "Non",
        "optionsFr": [
          "Très bien",
          "Oui",
          "La paix seulement (ça va)",
          "Non"
        ],
        "explain": "\"Déedéet\" = No.",
        "explainFr": "« Déedéet » = Non."
      },
      {
        "id": "wo-s1b7-m5",
        "type": "multiple-choice",
        "question": "What does \"Indil ndox\" mean?",
        "questionFr": "Que veut dire « Indil ndox » ?",
        "correctAnswer": "Bring water",
        "options": [
          "Come here",
          "Did you spend the day in peace?",
          "Midday",
          "Bring water"
        ],
        "correctAnswerFr": "Apporte de l'eau",
        "optionsFr": [
          "Viens ici",
          "As-tu passé la journée en paix ?",
          "Midi",
          "Apporte de l'eau"
        ],
        "explain": "\"Indil\" = bring (indi + -l).",
        "explainFr": "« Indil » = apporte."
      },
      {
        "id": "wo-s1b7-m6",
        "type": "multiple-choice",
        "question": "How do you say \"Evening\" in Wolof?",
        "questionFr": "Comment dit-on « Le soir » en wolof ?",
        "correctAnswer": "Ngoon",
        "options": [
          "Lëndëm na",
          "Fanaanal jàmm",
          "Dama sonn",
          "Ngoon"
        ],
        "explain": "\"Ngoon\" = Evening.",
        "explainFr": "« Ngoon » = Le soir."
      },
      {
        "id": "wo-s1b7-m7",
        "type": "multiple-choice",
        "question": "How do you say \"Let's go\" in Wolof?",
        "questionFr": "Comment dit-on « Allons-y » en wolof ?",
        "correctAnswer": "Nanu dem",
        "options": [
          "Démb",
          "Ëllëg",
          "Nanu dem",
          "Tey"
        ],
        "explain": "\"Nanu dem\" = Let's go.",
        "explainFr": "« Nanu dem » = Allons-y."
      },
      {
        "id": "wo-s1b7-m8",
        "type": "multiple-choice",
        "question": "You did NOT sleep well. What can you answer?",
        "questionFr": "Tu n'as PAS bien dormi. Que peux-tu répondre ?",
        "correctAnswer": "Déedéet, fanaanuma bu baax",
        "options": [
          "Déedéet, fanaanuma bu baax",
          "Waaw, jàmm rekk",
          "Jërëjëf",
          "Fanaanal jàmm"
        ],
        "explain": "\"Déedéet\" = no, and \"-uma\" makes it NOT: fanaanuma bu baax = I did not spend the night well.",
        "explainFr": "« Déedéet » = non, et « -uma » rend la phrase négative : fanaanuma bu baax = je n'ai pas bien passé la nuit."
      },
      {
        "id": "wo-s1b7-m9",
        "type": "multiple-choice",
        "question": "What does \"Dama sonn\" mean?",
        "questionFr": "Que veut dire « Dama sonn » ?",
        "correctAnswer": "I am tired",
        "options": [
          "You too",
          "Evening",
          "I am tired",
          "It is dark"
        ],
        "correctAnswerFr": "Je suis fatigué",
        "optionsFr": [
          "Toi aussi",
          "Le soir",
          "Je suis fatigué",
          "Il fait sombre"
        ],
        "explain": "\"Dama sonn\" = I am tired.",
        "explainFr": "« Dama sonn » = Je suis fatigué."
      },
      {
        "id": "wo-s1b7-m10",
        "type": "multiple-choice",
        "question": "How do you say \"Tomorrow\" in Wolof?",
        "questionFr": "Comment dit-on « Demain » en wolof ?",
        "correctAnswer": "Ëllëg",
        "options": [
          "Nanu dem",
          "Ba beneen yoon",
          "Pañe",
          "Ëllëg"
        ],
        "explain": "\"Ëllëg\" = Tomorrow.",
        "explainFr": "« Ëllëg » = Demain."
      },
      {
        "id": "wo-s1b7-m11",
        "type": "multiple-choice",
        "question": "Awa asks you to do something. Tap it in her room.",
        "questionFr": "Awa te demande quelque chose. Touche-le dans sa chambre.",
        "correctAnswer": "Light the lantern",
        "options": [
          "Open the door",
          "Light the lantern"
        ],
        "correctAnswerFr": "Allumer la lanterne",
        "optionsFr": [
          "Ouvrir la porte",
          "Allumer la lanterne"
        ],
        "explain": "It is dark: light the lamp.",
        "explainFr": "Il fait sombre : allume la lampe.",
        "scene": {
          "start": {
            "door": "closed",
            "lamp": "off"
          },
          "line": "Lëndëm na. Taalal lampa bi."
        }
      },
      {
        "id": "wo-s1b7-m12",
        "type": "multiple-choice",
        "question": "What does \"Waaw\" mean?",
        "questionFr": "Que veut dire « Waaw » ?",
        "correctAnswer": "Yes",
        "options": [
          "No",
          "Yes",
          "Peace only (I am fine)",
          "Very good"
        ],
        "correctAnswerFr": "Oui",
        "optionsFr": [
          "Non",
          "Oui",
          "La paix seulement (ça va)",
          "Très bien"
        ],
        "explain": "\"Waaw\" = Yes.",
        "explainFr": "« Waaw » = Oui."
      },
      {
        "id": "wo-s1b7-m13",
        "type": "type-answer",
        "question": "Type \"Yesterday\" in Wolof",
        "questionFr": "Écris « Hier » en wolof",
        "correctAnswer": "Démb",
        "explain": "\"Démb\" = Yesterday.",
        "explainFr": "« Démb » = Hier."
      },
      {
        "id": "wo-s1b7-m14",
        "type": "multiple-choice",
        "question": "What does \"Nanu dem\" mean?",
        "questionFr": "Que veut dire « Nanu dem » ?",
        "correctAnswer": "Let's go",
        "options": [
          "Let's go",
          "See you another time",
          "Today",
          "Tomorrow"
        ],
        "correctAnswerFr": "Allons-y",
        "optionsFr": [
          "Allons-y",
          "À une prochaine fois",
          "Aujourd'hui",
          "Demain"
        ],
        "explain": "\"Nanu dem\" = Let's go.",
        "explainFr": "« Nanu dem » = Allons-y."
      },
      {
        "id": "wo-s1b7-m15",
        "type": "multiple-choice",
        "question": "What does \"Suba\" mean?",
        "questionFr": "Que veut dire « Suba » ?",
        "correctAnswer": "Morning",
        "options": [
          "No",
          "Did you sleep in peace? (good morning)",
          "Morning",
          "Very good"
        ],
        "correctAnswerFr": "Le matin",
        "optionsFr": [
          "Non",
          "As-tu passé la nuit en paix ? (bonjour)",
          "Le matin",
          "Très bien"
        ],
        "explain": "\"Suba\" = the morning, and also tomorrow.",
        "explainFr": "« Suba » = le matin, et aussi demain."
      },
      {
        "id": "wo-s1b7-m16",
        "type": "multiple-choice",
        "question": "How do you say \"Midday\" in Wolof?",
        "questionFr": "Comment dit-on « Midi » en wolof ?",
        "correctAnswer": "Bëccëg",
        "options": [
          "Tàng na",
          "Indil ndox",
          "Bëccëg",
          "Kaay fii"
        ],
        "explain": "\"Bëccëg\" = Midday.",
        "explainFr": "« Bëccëg » = Midi."
      },
      {
        "id": "wo-s1b7-m17",
        "type": "multiple-choice",
        "question": "What does \"Guddi\" mean?",
        "questionFr": "Que veut dire « Guddi » ?",
        "correctAnswer": "Night",
        "options": [
          "Good night",
          "You too",
          "Night",
          "Evening"
        ],
        "correctAnswerFr": "La nuit",
        "optionsFr": [
          "Bonne nuit",
          "Toi aussi",
          "La nuit",
          "Le soir"
        ],
        "explain": "\"Guddi\" = Night.",
        "explainFr": "« Guddi » = La nuit."
      },
      {
        "id": "wo-s1b7-m18",
        "type": "multiple-choice",
        "question": "How do you say \"Come here\" in Wolof?",
        "questionFr": "Comment dit-on « Viens ici » en wolof ?",
        "correctAnswer": "Kaay fii",
        "options": [
          "Tàng na",
          "Bëccëg",
          "Kaay fii",
          "Noppalul"
        ],
        "explain": "\"Kaay\" = come (a command), \"fii\" = here.",
        "explainFr": "« Kaay » = viens, « fii » = ici."
      },
      {
        "id": "wo-s1b7-q20",
        "type": "multiple-choice",
        "question": "The elder nods: \"Xam nga nuyu!\" What does he say?",
        "questionFr": "L'ancien hoche la tête : « Xam nga nuyu ! » Que dit-il ?",
        "correctAnswer": "You know how to greet!",
        "options": [
          "You know how to greet!",
          "You are late!",
          "Go to school!",
          "Bring water!"
        ],
        "correctAnswerFr": "Tu sais saluer !",
        "optionsFr": [
          "Tu sais saluer !",
          "Tu es en retard !",
          "Va à l'école !",
          "Apporte de l'eau !"
        ],
        "explain": "\"Xam nga\" = you know, \"nuyu\" = to greet.",
        "explainFr": "« Xam nga » = tu sais, « nuyu » = saluer.",
        "talk": {
          "who": "elder",
          "line": "Xam nga nuyu!",
          "wave": true
        }
      }
    ]
  },
  {
    "id": "wo-s1c-1",
    "stageId": "wolof-stage-1",
    "stage": 1,
    "section": 3,
    "lessonNumber": 1,
    "type": "vocabulary",
    "title": "Na nga def? Jàmm nga am? Everyday and warm",
    "titleFr": "Na nga def ? Jàmm nga am ? Familier et chaleureux",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-s1c1-q1",
        "type": "multiple-choice",
        "question": "Moodu, your friend, calls out to you. What is he asking?",
        "questionFr": "Moodu, ton ami, te lance un mot. Que demande-t-il ?",
        "correctAnswer": "How are you?",
        "options": [
          "How are you?",
          "Where are you?",
          "Are you hungry?",
          "Who is that?"
        ],
        "correctAnswerFr": "Comment ça va ?",
        "optionsFr": [
          "Comment ça va ?",
          "Où es-tu ?",
          "Tu as faim ?",
          "C'est qui ?"
        ],
        "talk": {
          "who": "ugo",
          "line": "Salaam aleekum, sama xarit! Na nga def?",
          "wave": true,
          "reply": "Maa ngi fi rekk!"
        }
      },
      {
        "id": "wo-s1c1-q2",
        "type": "multiple-choice",
        "question": "What does \"Jàmm nga am?\" mean?",
        "questionFr": "Que veut dire « Jàmm nga am? » ?",
        "correctAnswer": "Are you at peace?",
        "options": [
          "My child",
          "Peace only, praise God",
          "Long time no see!",
          "Are you at peace?"
        ],
        "correctAnswerFr": "Es-tu en paix ?",
        "optionsFr": [
          "Mon enfant",
          "La paix seulement, Dieu merci",
          "Ça fait longtemps !",
          "Es-tu en paix ?"
        ],
        "explain": "\"Jàmm nga am?\" = do you have peace? The longer, warmer way to ask how someone is.",
        "explainFr": "« Jàmm nga am ? » = as-tu la paix ? La façon plus longue et plus chaleureuse de demander comment on va."
      },
      {
        "id": "wo-s1c1-q3",
        "type": "multiple-choice",
        "question": "What does \"Jàmm rekk, alxamdulilaa\" mean?",
        "questionFr": "Que veut dire « Jàmm rekk, alxamdulilaa » ?",
        "correctAnswer": "Peace only, praise God",
        "options": [
          "Long time no see!",
          "Peace only, praise God",
          "Are you at peace?",
          "My child"
        ],
        "correctAnswerFr": "La paix seulement, Dieu merci",
        "optionsFr": [
          "Ça fait longtemps !",
          "La paix seulement, Dieu merci",
          "Es-tu en paix ?",
          "Mon enfant"
        ],
        "explain": "The usual answer: peace only, thanks be to God.",
        "explainFr": "La réponse habituelle : la paix seulement, Dieu merci."
      },
      {
        "id": "wo-s1c1-q4",
        "type": "multiple-choice",
        "question": "How do you greet an older man politely?",
        "questionFr": "Comment salues-tu poliment un homme plus âgé ?",
        "correctAnswer": "Salaam aleekum, Baay",
        "options": [
          "Salaam aleekum, Baay",
          "Na nga def, sama xarit",
          "Danga réer",
          "Yow itam"
        ],
        "explain": "With an elder, start with \"Salaam aleekum\" and a title: Baay (father, sir), Yaay (mother, madam), Maam. \"Sama xarit\" is for friends.",
        "explainFr": "Avec un ancien, commence par « Salaam aleekum » et un titre : Baay (père, monsieur), Yaay (mère, madame), Maam. « Sama xarit » est pour les amis."
      },
      {
        "id": "wo-s1c1-q5",
        "type": "multiple-choice",
        "question": "What does \"Danga réer!\" mean?",
        "questionFr": "Que veut dire « Danga réer! » ?",
        "correctAnswer": "Long time no see!",
        "options": [
          "My friend",
          "My child",
          "Peace only, praise God",
          "Long time no see!"
        ],
        "correctAnswerFr": "Ça fait longtemps !",
        "optionsFr": [
          "Mon ami",
          "Mon enfant",
          "La paix seulement, Dieu merci",
          "Ça fait longtemps !"
        ],
        "explain": "\"Danga réer\" = you are lost! Said with a smile to someone you have not seen for a while.",
        "explainFr": "« Danga réer » = tu es perdu ! Dit en souriant à quelqu'un qu'on n'a pas vu depuis longtemps."
      },
      {
        "id": "wo-s1c1-q6",
        "type": "multiple-choice",
        "question": "What does \"Sama xarit\" mean?",
        "questionFr": "Que veut dire « Sama xarit » ?",
        "correctAnswer": "My friend",
        "options": [
          "My friend",
          "Are you at peace?",
          "Long time no see!",
          "My child"
        ],
        "correctAnswerFr": "Mon ami",
        "optionsFr": [
          "Mon ami",
          "Es-tu en paix ?",
          "Ça fait longtemps !",
          "Mon enfant"
        ],
        "explain": "\"Sama xarit\" = My friend.",
        "explainFr": "« Sama xarit » = Mon ami."
      },
      {
        "id": "wo-s1c1-q7",
        "type": "multiple-choice",
        "question": "What does \"Sama doom\" mean?",
        "questionFr": "Que veut dire « Sama doom » ?",
        "correctAnswer": "My child",
        "options": [
          "Long time no see!",
          "My child",
          "My friend",
          "Peace only, praise God"
        ],
        "correctAnswerFr": "Mon enfant",
        "optionsFr": [
          "Ça fait longtemps !",
          "Mon enfant",
          "Mon ami",
          "La paix seulement, Dieu merci"
        ],
        "explain": "\"Sama doom\" = My child.",
        "explainFr": "« Sama doom » = Mon enfant."
      },
      {
        "id": "wo-s1c1-q8",
        "type": "multiple-choice",
        "question": "You have not seen Awa for weeks. What does she say?",
        "questionFr": "Tu n'as pas vu Awa depuis des semaines. Que dit-elle ?",
        "correctAnswer": "Long time no see!",
        "options": [
          "Long time no see!",
          "See you tomorrow!",
          "Good night!",
          "Sit down!"
        ],
        "correctAnswerFr": "Ça fait longtemps !",
        "optionsFr": [
          "Ça fait longtemps !",
          "À demain !",
          "Bonne nuit !",
          "Assieds-toi !"
        ],
        "talk": {
          "who": "ada",
          "line": "Salaam aleekum! Danga réer!",
          "wave": true,
          "reply": "Maa ngi fi rekk!"
        }
      },
      {
        "id": "wo-s1c1-q9",
        "type": "multiple-choice",
        "question": "How do you say \"Peace only, praise God\" in Wolof?",
        "questionFr": "Comment dit-on « La paix seulement, Dieu merci » en wolof ?",
        "correctAnswer": "Jàmm rekk, alxamdulilaa",
        "options": [
          "Sama xarit",
          "Sama doom",
          "Jàmm rekk, alxamdulilaa",
          "Jàmm nga am?"
        ],
        "explain": "The usual answer: peace only, thanks be to God.",
        "explainFr": "La réponse habituelle : la paix seulement, Dieu merci."
      },
      {
        "id": "wo-s1c1-q10",
        "type": "multiple-choice",
        "question": "How do you say \"Long time no see!\" in Wolof?",
        "questionFr": "Comment dit-on « Ça fait longtemps ! » en wolof ?",
        "correctAnswer": "Danga réer!",
        "options": [
          "Sama doom",
          "Danga réer!",
          "Jàmm nga am?",
          "Sama xarit"
        ],
        "explain": "\"Danga réer\" = you are lost! Said with a smile to someone you have not seen for a while.",
        "explainFr": "« Danga réer » = tu es perdu ! Dit en souriant à quelqu'un qu'on n'a pas vu depuis longtemps."
      },
      {
        "id": "wo-s1c1-q11",
        "type": "multiple-choice",
        "question": "How do you say \"My friend\" in Wolof?",
        "questionFr": "Comment dit-on « Mon ami » en wolof ?",
        "correctAnswer": "Sama xarit",
        "options": [
          "Sama xarit",
          "Jàmm nga am?",
          "Sama doom",
          "Danga réer!"
        ],
        "explain": "\"Sama xarit\" = My friend.",
        "explainFr": "« Sama xarit » = Mon ami."
      },
      {
        "id": "wo-s1c1-q12",
        "type": "type-answer",
        "question": "Maam asks \"Jàmm nga am?\" Answer: peace only.",
        "questionFr": "Maam demande « Jàmm nga am ? » Réponds : la paix seulement.",
        "correctAnswer": "Jàmm rekk",
        "talk": {
          "who": "elder",
          "line": "Jàmm nga am, sama doom?"
        }
      },
      {
        "id": "wo-s1c1-q13",
        "type": "type-answer",
        "question": "Type \"My friend\" in Wolof",
        "questionFr": "Écris « Mon ami » en wolof",
        "correctAnswer": "Sama xarit",
        "explain": "\"Sama xarit\" = My friend.",
        "explainFr": "« Sama xarit » = Mon ami."
      },
      {
        "id": "wo-s1c1-q14",
        "type": "type-answer",
        "question": "Type \"Long time no see!\" in Wolof",
        "questionFr": "Écris « Ça fait longtemps ! » en wolof",
        "correctAnswer": "Danga réer",
        "explain": "\"Danga réer\" = you are lost! Said with a smile to someone you have not seen for a while.",
        "explainFr": "« Danga réer » = tu es perdu ! Dit en souriant à quelqu'un qu'on n'a pas vu depuis longtemps."
      },
      {
        "id": "wo-s1c1-q15",
        "type": "type-answer",
        "question": "Type \"My child\" in Wolof",
        "questionFr": "Écris « Mon enfant » en wolof",
        "correctAnswer": "Sama doom",
        "explain": "\"Sama doom\" = My child.",
        "explainFr": "« Sama doom » = Mon enfant."
      },
      {
        "id": "wo-s1c1-q16",
        "type": "multiple-choice",
        "question": "Do what Maam Ndiaye says: \"Salaam aleekum, sama doom. Toogal.\"",
        "questionFr": "Fais ce que dit Maam Ndiaye : « Salaam aleekum, sama doom. Toogal. »",
        "correctAnswer": "Sit down",
        "options": [
          "Sit down",
          "Stand up",
          "Come here",
          "Bring water"
        ],
        "correctAnswerFr": "Assieds-toi",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Viens ici",
          "Apporte de l'eau"
        ],
        "explain": "\"Sama doom\" = my child: elders call young people this. \"Toogal\" = sit down.",
        "explainFr": "« Sama doom » = mon enfant : les anciens appellent ainsi les jeunes. « Toogal » = assieds-toi.",
        "act": {
          "scene": "obi",
          "line": "Salaam aleekum, sama doom. Toogal.",
          "npc": "elder"
        }
      },
      {
        "id": "wo-s1c1-q17",
        "type": "type-answer",
        "question": "Type \"Are you at peace?\" in Wolof",
        "questionFr": "Écris « Es-tu en paix ? » en wolof",
        "correctAnswer": "Jàmm nga am",
        "explain": "\"Jàmm nga am?\" = do you have peace? The longer, warmer way to ask how someone is.",
        "explainFr": "« Jàmm nga am ? » = as-tu la paix ? La façon plus longue et plus chaleureuse de demander comment on va."
      },
      {
        "id": "wo-s1c1-q18",
        "type": "type-answer",
        "question": "Type \"Peace only, praise God\" in Wolof",
        "questionFr": "Écris « La paix seulement, Dieu merci » en wolof",
        "correctAnswer": "Jàmm rekk, alxamdulilaa",
        "explain": "The usual answer: peace only, thanks be to God.",
        "explainFr": "La réponse habituelle : la paix seulement, Dieu merci."
      },
      {
        "id": "wo-s1c1-q19",
        "type": "multiple-choice",
        "question": "How do you say \"Are you at peace?\" in Wolof?",
        "questionFr": "Comment dit-on « Es-tu en paix ? » en wolof ?",
        "correctAnswer": "Jàmm nga am?",
        "options": [
          "Jàmm rekk, alxamdulilaa",
          "Jàmm nga am?",
          "Sama xarit",
          "Danga réer!"
        ],
        "explain": "\"Jàmm nga am?\" = do you have peace? The longer, warmer way to ask how someone is.",
        "explainFr": "« Jàmm nga am ? » = as-tu la paix ? La façon plus longue et plus chaleureuse de demander comment on va."
      },
      {
        "id": "wo-s1c1-q20",
        "type": "multiple-choice",
        "question": "How do you say \"My child\" in Wolof?",
        "questionFr": "Comment dit-on « Mon enfant » en wolof ?",
        "correctAnswer": "Sama doom",
        "options": [
          "Danga réer!",
          "Jàmm rekk, alxamdulilaa",
          "Sama doom",
          "Sama xarit"
        ],
        "explain": "\"Sama doom\" = My child.",
        "explainFr": "« Sama doom » = Mon enfant."
      }
    ]
  },
  {
    "id": "wo-s1c-2",
    "stageId": "wolof-stage-1",
    "stage": 1,
    "section": 3,
    "lessonNumber": 2,
    "type": "vocabulary",
    "title": "Baay, Yaay, Maam: greeting elders",
    "titleFr": "Baay, Yaay, Maam : saluer les anciens",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-s1c2-q1",
        "type": "multiple-choice",
        "question": "An older woman greets you: \"Salaam aleekum!\" What do you answer?",
        "questionFr": "Une femme plus âgée te salue : « Salaam aleekum ! » Que réponds-tu ?",
        "correctAnswer": "Maalekum salaam, Yaay",
        "options": [
          "Maalekum salaam, Yaay",
          "Maalekum salaam, sama xarit",
          "Maalekum salaam, Baay",
          "Jërëjëf"
        ],
        "explain": "Add who greeted you: an older woman = \"Yaay\".",
        "explainFr": "Ajoute qui t'a salué : une femme plus âgée = « Yaay »."
      },
      {
        "id": "wo-s1c2-q2",
        "type": "multiple-choice",
        "question": "What does \"Baay\" mean?",
        "questionFr": "Que veut dire « Baay » ?",
        "correctAnswer": "Father, sir",
        "options": [
          "Father, sir",
          "The right hand",
          "Younger brother or sister",
          "Grandparent"
        ],
        "correctAnswerFr": "Père, monsieur",
        "optionsFr": [
          "Père, monsieur",
          "La main droite",
          "Petit frère, petite sœur",
          "Grand-parent"
        ],
        "explain": "\"Baay\" = Father, sir.",
        "explainFr": "« Baay » = Père, monsieur."
      },
      {
        "id": "wo-s1c2-q3",
        "type": "multiple-choice",
        "question": "What does \"Yaay\" mean?",
        "questionFr": "Que veut dire « Yaay » ?",
        "correctAnswer": "Mother, madam",
        "options": [
          "Grandparent",
          "Younger brother or sister",
          "The right hand",
          "Mother, madam"
        ],
        "correctAnswerFr": "Mère, madame",
        "optionsFr": [
          "Grand-parent",
          "Petit frère, petite sœur",
          "La main droite",
          "Mère, madame"
        ],
        "explain": "\"Yaay\" = mother; also how you greet any older woman.",
        "explainFr": "« Yaay » = mère ; aussi pour saluer toute femme plus âgée."
      },
      {
        "id": "wo-s1c2-q4",
        "type": "multiple-choice",
        "question": "Moodu's father greets you: \"Jàmm nga yendoo!\" What do you answer?",
        "questionFr": "Le père de Moodu te salue : « Jàmm nga yendoo ! » Que réponds-tu ?",
        "correctAnswer": "Jàmm rekk, Baay",
        "options": [
          "Jàmm rekk, Baay",
          "Jàmm rekk, Yaay",
          "Jàmm rekk, sama xarit",
          "Fanaanal jàmm"
        ]
      },
      {
        "id": "wo-s1c2-q5",
        "type": "multiple-choice",
        "question": "What does \"Maam\" mean?",
        "questionFr": "Que veut dire « Maam » ?",
        "correctAnswer": "Grandparent",
        "options": [
          "Grandparent",
          "Mother, madam",
          "The right hand",
          "Younger brother or sister"
        ],
        "correctAnswerFr": "Grand-parent",
        "optionsFr": [
          "Grand-parent",
          "Mère, madame",
          "La main droite",
          "Petit frère, petite sœur"
        ],
        "explain": "\"Maam\" = grandfather or grandmother, and the respect word for any old person.",
        "explainFr": "« Maam » = grand-père ou grand-mère, et le mot de respect pour toute personne âgée."
      },
      {
        "id": "wo-s1c2-q6",
        "type": "multiple-choice",
        "question": "What does \"Mag\" mean?",
        "questionFr": "Que veut dire « Mag » ?",
        "correctAnswer": "Older brother or sister",
        "options": [
          "Grandparent",
          "The right hand",
          "Older brother or sister",
          "Father, sir"
        ],
        "correctAnswerFr": "Grand frère, grande sœur",
        "optionsFr": [
          "Grand-parent",
          "La main droite",
          "Grand frère, grande sœur",
          "Père, monsieur"
        ],
        "explain": "\"Mag\" = someone older than you: an older brother or sister, an elder.",
        "explainFr": "« Mag » = quelqu'un de plus âgé : un grand frère, une grande sœur, un ancien."
      },
      {
        "id": "wo-s1c2-q7",
        "type": "multiple-choice",
        "question": "What does \"Rakk\" mean?",
        "questionFr": "Que veut dire « Rakk » ?",
        "correctAnswer": "Younger brother or sister",
        "options": [
          "Younger brother or sister",
          "Mother, madam",
          "The right hand",
          "Older brother or sister"
        ],
        "correctAnswerFr": "Petit frère, petite sœur",
        "optionsFr": [
          "Petit frère, petite sœur",
          "Mère, madame",
          "La main droite",
          "Grand frère, grande sœur"
        ],
        "explain": "\"Rakk\" = Younger brother or sister.",
        "explainFr": "« Rakk » = Petit frère, petite sœur."
      },
      {
        "id": "wo-s1c2-q8",
        "type": "multiple-choice",
        "question": "Maam Ndiaye greets you. What do you answer?",
        "questionFr": "Maam Ndiaye te salue. Que réponds-tu ?",
        "correctAnswer": "Jàmm rekk, Maam",
        "options": [
          "Jàmm rekk, Maam",
          "Jàmm rekk, sama xarit",
          "Yow itam",
          "Baal ma"
        ],
        "talk": {
          "who": "elder",
          "line": "Naka ngoon si, sama doom!",
          "wave": true,
          "reply": "Baax na!"
        }
      },
      {
        "id": "wo-s1c2-q9",
        "type": "multiple-choice",
        "question": "What does \"Loxo ndeyjoor\" mean?",
        "questionFr": "Que veut dire « Loxo ndeyjoor » ?",
        "correctAnswer": "The right hand",
        "options": [
          "Younger brother or sister",
          "Mother, madam",
          "The right hand",
          "Older brother or sister"
        ],
        "correctAnswerFr": "La main droite",
        "optionsFr": [
          "Petit frère, petite sœur",
          "Mère, madame",
          "La main droite",
          "Grand frère, grande sœur"
        ],
        "explain": "\"Loxo\" = hand, \"ndeyjoor\" = right: give and take with the right hand.",
        "explainFr": "« Loxo » = main, « ndeyjoor » = droite : on donne et on reçoit de la main droite."
      },
      {
        "id": "wo-s1c2-q10",
        "type": "multiple-choice",
        "question": "How do you say \"Grandparent\" in Wolof?",
        "questionFr": "Comment dit-on « Grand-parent » en wolof ?",
        "correctAnswer": "Maam",
        "options": [
          "Mag",
          "Baay",
          "Loxo ndeyjoor",
          "Maam"
        ],
        "explain": "\"Maam\" = grandfather or grandmother, and the respect word for any old person.",
        "explainFr": "« Maam » = grand-père ou grand-mère, et le mot de respect pour toute personne âgée."
      },
      {
        "id": "wo-s1c2-q11",
        "type": "type-answer",
        "question": "Type \"Mother, madam\" in Wolof",
        "questionFr": "Écris « Mère, madame » en wolof",
        "correctAnswer": "Yaay",
        "explain": "\"Yaay\" = mother; also how you greet any older woman.",
        "explainFr": "« Yaay » = mère ; aussi pour saluer toute femme plus âgée."
      },
      {
        "id": "wo-s1c2-q12",
        "type": "multiple-choice",
        "question": "You are sitting and Maam walks in. What do you do?",
        "questionFr": "Tu es assis et Maam entre. Que fais-tu ?",
        "correctAnswer": "Greet first, politely",
        "options": [
          "Greet first, politely",
          "Stay seated, say nothing",
          "Leave the room",
          "Call them by their first name"
        ],
        "correctAnswerFr": "Saluer en premier, poliment",
        "optionsFr": [
          "Saluer en premier, poliment",
          "Rester assis sans rien dire",
          "Quitter la pièce",
          "Dire leur prénom"
        ],
        "explain": "The younger person greets first: \"Salaam aleekum, Maam\", then asks after the family.",
        "explainFr": "Le plus jeune salue en premier : « Salaam aleekum, Maam », puis demande des nouvelles de la famille."
      },
      {
        "id": "wo-s1c2-q13",
        "type": "type-answer",
        "question": "Type \"Father, sir\" in Wolof",
        "questionFr": "Écris « Père, monsieur » en wolof",
        "correctAnswer": "Baay",
        "explain": "\"Baay\" = Father, sir.",
        "explainFr": "« Baay » = Père, monsieur."
      },
      {
        "id": "wo-s1c2-q14",
        "type": "multiple-choice",
        "question": "How do you say \"Mother, madam\" in Wolof?",
        "questionFr": "Comment dit-on « Mère, madame » en wolof ?",
        "correctAnswer": "Yaay",
        "options": [
          "Loxo ndeyjoor",
          "Mag",
          "Baay",
          "Yaay"
        ],
        "explain": "\"Yaay\" = mother; also how you greet any older woman.",
        "explainFr": "« Yaay » = mère ; aussi pour saluer toute femme plus âgée."
      },
      {
        "id": "wo-s1c2-q15",
        "type": "multiple-choice",
        "question": "How do you say \"Older brother or sister\" in Wolof?",
        "questionFr": "Comment dit-on « Grand frère, grande sœur » en wolof ?",
        "correctAnswer": "Mag",
        "options": [
          "Mag",
          "Baay",
          "Yaay",
          "Loxo ndeyjoor"
        ],
        "explain": "\"Mag\" = someone older than you: an older brother or sister, an elder.",
        "explainFr": "« Mag » = quelqu'un de plus âgé : un grand frère, une grande sœur, un ancien."
      },
      {
        "id": "wo-s1c2-q16",
        "type": "multiple-choice",
        "question": "You hand Maam a glass of tea. How do you give it?",
        "questionFr": "Tu tends un verre de thé à Maam. Comment le donnes-tu ?",
        "correctAnswer": "With the right hand",
        "options": [
          "With the right hand",
          "With the left hand",
          "You throw it",
          "You leave it on the floor"
        ],
        "correctAnswerFr": "Avec la main droite",
        "optionsFr": [
          "Avec la main droite",
          "Avec la main gauche",
          "Tu le lances",
          "Tu le poses par terre"
        ],
        "explain": "Give and take with the right hand (or both hands). The left hand is not used to give.",
        "explainFr": "On donne et on reçoit de la main droite (ou des deux mains). La main gauche ne sert pas à donner."
      },
      {
        "id": "wo-s1c2-q17",
        "type": "multiple-choice",
        "question": "How do you say \"The right hand\" in Wolof?",
        "questionFr": "Comment dit-on « La main droite » en wolof ?",
        "correctAnswer": "Loxo ndeyjoor",
        "options": [
          "Yaay",
          "Baay",
          "Rakk",
          "Loxo ndeyjoor"
        ],
        "explain": "\"Loxo\" = hand, \"ndeyjoor\" = right: give and take with the right hand.",
        "explainFr": "« Loxo » = main, « ndeyjoor » = droite : on donne et on reçoit de la main droite."
      },
      {
        "id": "wo-s1c2-q18",
        "type": "type-answer",
        "question": "Type \"Grandparent\" in Wolof",
        "questionFr": "Écris « Grand-parent » en wolof",
        "correctAnswer": "Maam",
        "explain": "\"Maam\" = grandfather or grandmother, and the respect word for any old person.",
        "explainFr": "« Maam » = grand-père ou grand-mère, et le mot de respect pour toute personne âgée."
      },
      {
        "id": "wo-s1c2-q19",
        "type": "multiple-choice",
        "question": "How do you say \"Younger brother or sister\" in Wolof?",
        "questionFr": "Comment dit-on « Petit frère, petite sœur » en wolof ?",
        "correctAnswer": "Rakk",
        "options": [
          "Maam",
          "Rakk",
          "Baay",
          "Loxo ndeyjoor"
        ],
        "explain": "\"Rakk\" = Younger brother or sister.",
        "explainFr": "« Rakk » = Petit frère, petite sœur."
      },
      {
        "id": "wo-s1c2-q20",
        "type": "multiple-choice",
        "question": "How do you say \"Father, sir\" in Wolof?",
        "questionFr": "Comment dit-on « Père, monsieur » en wolof ?",
        "correctAnswer": "Baay",
        "options": [
          "Maam",
          "Baay",
          "Loxo ndeyjoor",
          "Mag"
        ],
        "explain": "\"Baay\" = Father, sir.",
        "explainFr": "« Baay » = Père, monsieur."
      }
    ]
  },
  {
    "id": "wo-s1c-3",
    "stageId": "wolof-stage-1",
    "stage": 1,
    "section": 3,
    "lessonNumber": 3,
    "type": "vocabulary",
    "title": "Na ngeen def? A group, hello and goodbye",
    "titleFr": "Na ngeen def ? Un groupe, bonjour et au revoir",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-s1c3-q1",
        "type": "multiple-choice",
        "question": "Maam asks the group \"Na ngeen def?\" What do you all answer?",
        "questionFr": "Maam demande au groupe « Na ngeen def ? » Que répondez-vous tous ?",
        "correctAnswer": "Ñu ngi fi rekk",
        "options": [
          "Ñu ngi fi rekk",
          "Maa ngi fi rekk",
          "Fanaanal jàmm",
          "Yow itam"
        ],
        "talk": {
          "who": "elder",
          "line": "Salaam aleekum ñépp! Na ngeen def?",
          "wave": true,
          "reply": "Baax na!"
        }
      },
      {
        "id": "wo-s1c3-q2",
        "type": "multiple-choice",
        "question": "What does \"Ñépp\" mean?",
        "questionFr": "Que veut dire « Ñépp » ?",
        "correctAnswer": "Everyone",
        "options": [
          "Everyone",
          "Welcome",
          "We are fine",
          "How are you all?"
        ],
        "correctAnswerFr": "Tout le monde",
        "optionsFr": [
          "Tout le monde",
          "Bienvenue",
          "Nous allons bien",
          "Comment allez-vous ?"
        ],
        "explain": "\"Ñépp\" = Everyone.",
        "explainFr": "« Ñépp » = Tout le monde."
      },
      {
        "id": "wo-s1c3-q3",
        "type": "multiple-choice",
        "question": "What does \"Na ngeen def?\" mean?",
        "questionFr": "Que veut dire « Na ngeen def? » ?",
        "correctAnswer": "How are you all?",
        "options": [
          "Welcome",
          "How are you all?",
          "I am off, I am going",
          "We are fine"
        ],
        "correctAnswerFr": "Comment allez-vous ?",
        "optionsFr": [
          "Bienvenue",
          "Comment allez-vous ?",
          "Je m'en vais",
          "Nous allons bien"
        ],
        "explain": "\"Ngeen\" = you (many people).",
        "explainFr": "« Ngeen » = vous (plusieurs personnes)."
      },
      {
        "id": "wo-s1c3-q4",
        "type": "multiple-choice",
        "question": "What does \"Ñu ngi fi rekk\" mean?",
        "questionFr": "Que veut dire « Ñu ngi fi rekk » ?",
        "correctAnswer": "We are fine",
        "options": [
          "We are fine",
          "How are you all?",
          "See you later",
          "I am off, I am going"
        ],
        "correctAnswerFr": "Nous allons bien",
        "optionsFr": [
          "Nous allons bien",
          "Comment allez-vous ?",
          "À plus tard",
          "Je m'en vais"
        ],
        "explain": "\"Ñu ngi fi rekk\" = we are just here: we are fine.",
        "explainFr": "« Ñu ngi fi rekk » = nous sommes juste là : nous allons bien."
      },
      {
        "id": "wo-s1c3-q5",
        "type": "type-answer",
        "question": "Greet a room of people.",
        "questionFr": "Salue une pièce pleine de monde.",
        "correctAnswer": "Salaam aleekum ñépp"
      },
      {
        "id": "wo-s1c3-q6",
        "type": "multiple-choice",
        "question": "What does \"Maa ngi dem\" mean?",
        "questionFr": "Que veut dire « Maa ngi dem » ?",
        "correctAnswer": "I am off, I am going",
        "options": [
          "See you later",
          "I am off, I am going",
          "How are you all?",
          "Go in peace"
        ],
        "correctAnswerFr": "Je m'en vais",
        "optionsFr": [
          "À plus tard",
          "Je m'en vais",
          "Comment allez-vous ?",
          "Va en paix"
        ],
        "explain": "\"Maa ngi dem\" = I am off, I am going.",
        "explainFr": "« Maa ngi dem » = Je m'en vais."
      },
      {
        "id": "wo-s1c3-q7",
        "type": "multiple-choice",
        "question": "What does \"Demal ak jàmm\" mean?",
        "questionFr": "Que veut dire « Demal ak jàmm » ?",
        "correctAnswer": "Go in peace",
        "options": [
          "How are you all?",
          "We are fine",
          "Go in peace",
          "See you later"
        ],
        "correctAnswerFr": "Va en paix",
        "optionsFr": [
          "Comment allez-vous ?",
          "Nous allons bien",
          "Va en paix",
          "À plus tard"
        ],
        "explain": "\"Demal ak jàmm\" = go in peace: said to the one who leaves.",
        "explainFr": "« Demal ak jàmm » = va en paix : à celui qui part."
      },
      {
        "id": "wo-s1c3-q8",
        "type": "multiple-choice",
        "question": "What does \"Ba ci kanam\" mean?",
        "questionFr": "Que veut dire « Ba ci kanam » ?",
        "correctAnswer": "See you later",
        "options": [
          "See you later",
          "Everyone",
          "How are you all?",
          "Go in peace"
        ],
        "correctAnswerFr": "À plus tard",
        "optionsFr": [
          "À plus tard",
          "Tout le monde",
          "Comment allez-vous ?",
          "Va en paix"
        ],
        "explain": "\"Ba ci kanam\" = until ahead: see you later. Said by the one who leaves.",
        "explainFr": "« Ba ci kanam » = jusqu'à plus loin : à plus tard. Dit par celui qui part."
      },
      {
        "id": "wo-s1c3-q9",
        "type": "multiple-choice",
        "question": "Awa says \"Maa ngi dem.\" What is happening?",
        "questionFr": "Awa dit « Maa ngi dem. » Que se passe-t-il ?",
        "correctAnswer": "She is leaving",
        "options": [
          "She is leaving",
          "She is arriving",
          "She is eating",
          "She is sleeping"
        ],
        "correctAnswerFr": "Elle part",
        "optionsFr": [
          "Elle part",
          "Elle arrive",
          "Elle mange",
          "Elle dort"
        ],
        "talk": {
          "who": "ada",
          "line": "Maa ngi dem.",
          "wave": true,
          "reply": "Demal ak jàmm!"
        }
      },
      {
        "id": "wo-s1c3-q10",
        "type": "multiple-choice",
        "question": "What does \"Dalal ak jàmm\" mean?",
        "questionFr": "Que veut dire « Dalal ak jàmm » ?",
        "correctAnswer": "Welcome",
        "options": [
          "I am off, I am going",
          "Welcome",
          "We are fine",
          "Go in peace"
        ],
        "correctAnswerFr": "Bienvenue",
        "optionsFr": [
          "Je m'en vais",
          "Bienvenue",
          "Nous allons bien",
          "Va en paix"
        ],
        "explain": "\"Dalal ak jàmm\" = land in peace: welcome.",
        "explainFr": "« Dalal ak jàmm » = pose-toi en paix : bienvenue."
      },
      {
        "id": "wo-s1c3-q11",
        "type": "multiple-choice",
        "question": "How do you say \"We are fine\" in Wolof?",
        "questionFr": "Comment dit-on « Nous allons bien » en wolof ?",
        "correctAnswer": "Ñu ngi fi rekk",
        "options": [
          "Dalal ak jàmm",
          "Demal ak jàmm",
          "Ba ci kanam",
          "Ñu ngi fi rekk"
        ],
        "explain": "\"Ñu ngi fi rekk\" = we are just here: we are fine.",
        "explainFr": "« Ñu ngi fi rekk » = nous sommes juste là : nous allons bien."
      },
      {
        "id": "wo-s1c3-q12",
        "type": "multiple-choice",
        "question": "How do you say \"Everyone\" in Wolof?",
        "questionFr": "Comment dit-on « Tout le monde » en wolof ?",
        "correctAnswer": "Ñépp",
        "options": [
          "Ñu ngi fi rekk",
          "Ñépp",
          "Ba ci kanam",
          "Maa ngi dem"
        ],
        "explain": "\"Ñépp\" = Everyone.",
        "explainFr": "« Ñépp » = Tout le monde."
      },
      {
        "id": "wo-s1c3-q13",
        "type": "multiple-choice",
        "question": "You are leaving Maam's home. What do you say?",
        "questionFr": "Tu quittes la maison de Maam. Que dis-tu ?",
        "correctAnswer": "Ba ci kanam",
        "options": [
          "Ba ci kanam",
          "Demal ak jàmm",
          "Dalal ak jàmm",
          "Jàmm nga fanaane"
        ],
        "explain": "The one who leaves says \"Ba ci kanam\" (see you later); the one who stays answers \"Demal ak jàmm\" (go in peace).",
        "explainFr": "Celui qui part dit « Ba ci kanam » (à plus tard) ; celui qui reste répond « Demal ak jàmm » (va en paix)."
      },
      {
        "id": "wo-s1c3-q14",
        "type": "multiple-choice",
        "question": "How do you say \"Welcome\" in Wolof?",
        "questionFr": "Comment dit-on « Bienvenue » en wolof ?",
        "correctAnswer": "Dalal ak jàmm",
        "options": [
          "Maa ngi dem",
          "Demal ak jàmm",
          "Dalal ak jàmm",
          "Ba ci kanam"
        ],
        "explain": "\"Dalal ak jàmm\" = land in peace: welcome.",
        "explainFr": "« Dalal ak jàmm » = pose-toi en paix : bienvenue."
      },
      {
        "id": "wo-s1c3-q15",
        "type": "multiple-choice",
        "question": "How do you say \"See you later\" in Wolof?",
        "questionFr": "Comment dit-on « À plus tard » en wolof ?",
        "correctAnswer": "Ba ci kanam",
        "options": [
          "Ñépp",
          "Ba ci kanam",
          "Na ngeen def?",
          "Demal ak jàmm"
        ],
        "explain": "\"Ba ci kanam\" = until ahead: see you later. Said by the one who leaves.",
        "explainFr": "« Ba ci kanam » = jusqu'à plus loin : à plus tard. Dit par celui qui part."
      },
      {
        "id": "wo-s1c3-q16",
        "type": "multiple-choice",
        "question": "How do you say \"How are you all?\" in Wolof?",
        "questionFr": "Comment dit-on « Comment allez-vous ? » en wolof ?",
        "correctAnswer": "Na ngeen def?",
        "options": [
          "Ñu ngi fi rekk",
          "Ba ci kanam",
          "Na ngeen def?",
          "Dalal ak jàmm"
        ],
        "explain": "\"Ngeen\" = you (many people).",
        "explainFr": "« Ngeen » = vous (plusieurs personnes)."
      },
      {
        "id": "wo-s1c3-q17",
        "type": "multiple-choice",
        "question": "Moodu is back from Thiès. What do you say?",
        "questionFr": "Moodu revient de Thiès. Que dis-tu ?",
        "correctAnswer": "Dalal ak jàmm",
        "options": [
          "Dalal ak jàmm",
          "Demal ak jàmm",
          "Fanaanal jàmm",
          "Baal ma"
        ],
        "explain": "\"Dalal ak jàmm\" = welcome. \"Ñibbi naa\" = I am back home.",
        "explainFr": "« Dalal ak jàmm » = bienvenue. « Ñibbi naa » = je suis rentré.",
        "talk": {
          "who": "ugo",
          "line": "Ñibbi naa!",
          "wave": true,
          "reply": "Dalal ak jàmm!"
        }
      },
      {
        "id": "wo-s1c3-q18",
        "type": "multiple-choice",
        "question": "How do you say \"Go in peace\" in Wolof?",
        "questionFr": "Comment dit-on « Va en paix » en wolof ?",
        "correctAnswer": "Demal ak jàmm",
        "options": [
          "Ba ci kanam",
          "Na ngeen def?",
          "Demal ak jàmm",
          "Ñépp"
        ],
        "explain": "\"Demal ak jàmm\" = go in peace: said to the one who leaves.",
        "explainFr": "« Demal ak jàmm » = va en paix : à celui qui part."
      },
      {
        "id": "wo-s1c3-q19",
        "type": "multiple-choice",
        "question": "How do you say \"I am off, I am going\" in Wolof?",
        "questionFr": "Comment dit-on « Je m'en vais » en wolof ?",
        "correctAnswer": "Maa ngi dem",
        "options": [
          "Ba ci kanam",
          "Maa ngi dem",
          "Na ngeen def?",
          "Ñu ngi fi rekk"
        ],
        "explain": "\"Maa ngi dem\" = I am off, I am going.",
        "explainFr": "« Maa ngi dem » = Je m'en vais."
      },
      {
        "id": "wo-s1c3-q20",
        "type": "type-answer",
        "question": "Type \"Everyone\" in Wolof",
        "questionFr": "Écris « Tout le monde » en wolof",
        "correctAnswer": "Ñépp",
        "explain": "\"Ñépp\" = Everyone.",
        "explainFr": "« Ñépp » = Tout le monde."
      }
    ]
  },
  {
    "id": "wo-s1c-4",
    "stageId": "wolof-stage-1",
    "stage": 1,
    "section": 3,
    "lessonNumber": 4,
    "type": "vocabulary",
    "title": "Ana waa kër ga? Asking after the family",
    "titleFr": "Ana waa kër ga ? Demander des nouvelles de la famille",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-s1c4-q1",
        "type": "multiple-choice",
        "question": "Maam asks you something. What does he want to know?",
        "questionFr": "Maam te demande quelque chose. Que veut-il savoir ?",
        "correctAnswer": "How your family is",
        "options": [
          "How your family is",
          "Your name",
          "Where the market is",
          "If you are hungry"
        ],
        "correctAnswerFr": "Comment va ta famille",
        "optionsFr": [
          "Comment va ta famille",
          "Ton nom",
          "Où est le marché",
          "Si tu as faim"
        ],
        "talk": {
          "who": "elder",
          "line": "Ana waa kër ga?",
          "reply": "Ñu ngi fa!"
        }
      },
      {
        "id": "wo-s1c4-q2",
        "type": "multiple-choice",
        "question": "What does \"Njaboot\" mean?",
        "questionFr": "Que veut dire « Njaboot » ?",
        "correctAnswer": "Family",
        "options": [
          "Your mother",
          "Child",
          "Family",
          "Greet your mother for me"
        ],
        "correctAnswerFr": "Famille",
        "optionsFr": [
          "Ta mère",
          "Enfant",
          "Famille",
          "Salue ta mère pour moi"
        ],
        "explain": "\"Njaboot\" = Family.",
        "explainFr": "« Njaboot » = Famille."
      },
      {
        "id": "wo-s1c4-q3",
        "type": "multiple-choice",
        "question": "What does \"Ana waa kër ga?\" mean?",
        "questionFr": "Que veut dire « Ana waa kër ga? » ?",
        "correctAnswer": "How is everyone at home?",
        "options": [
          "How is everyone at home?",
          "Your mother",
          "Family",
          "Poor you, sorry"
        ],
        "correctAnswerFr": "Comment va la famille ?",
        "optionsFr": [
          "Comment va la famille ?",
          "Ta mère",
          "Famille",
          "Le pauvre, désolé"
        ],
        "explain": "\"Waa kër ga\" = the people of the house. \"Ana\" = where are they, how are they.",
        "explainFr": "« Waa kër ga » = les gens de la maison. « Ana » = où sont-ils, comment vont-ils."
      },
      {
        "id": "wo-s1c4-q4",
        "type": "multiple-choice",
        "question": "What does \"Sa yaay\" mean?",
        "questionFr": "Que veut dire « Sa yaay » ?",
        "correctAnswer": "Your mother",
        "options": [
          "Poor you, sorry",
          "How is everyone at home?",
          "Your mother",
          "Child"
        ],
        "correctAnswerFr": "Ta mère",
        "optionsFr": [
          "Le pauvre, désolé",
          "Comment va la famille ?",
          "Ta mère",
          "Enfant"
        ],
        "explain": "\"Sa\" = your, \"yaay\" = mother.",
        "explainFr": "« Sa » = ta, « yaay » = mère."
      },
      {
        "id": "wo-s1c4-q5",
        "type": "multiple-choice",
        "question": "Awa says goodbye: \"Nuyul ma sa yaay!\" What does she ask?",
        "questionFr": "Awa dit au revoir : « Nuyul ma sa yaay ! » Que demande-t-elle ?",
        "correctAnswer": "To greet your mother for her",
        "options": [
          "To greet your mother for her",
          "To call your mother",
          "To bring your mother",
          "To thank your mother"
        ],
        "correctAnswerFr": "De saluer ta mère de sa part",
        "optionsFr": [
          "De saluer ta mère de sa part",
          "D'appeler ta mère",
          "D'amener ta mère",
          "De remercier ta mère"
        ],
        "talk": {
          "who": "ada",
          "line": "Nuyul ma sa yaay!",
          "wave": true,
          "reply": "Waaw!"
        }
      },
      {
        "id": "wo-s1c4-q6",
        "type": "multiple-choice",
        "question": "What does \"Nuyul ma sa yaay\" mean?",
        "questionFr": "Que veut dire « Nuyul ma sa yaay » ?",
        "correctAnswer": "Greet your mother for me",
        "options": [
          "How is everyone at home?",
          "Family",
          "Child",
          "Greet your mother for me"
        ],
        "correctAnswerFr": "Salue ta mère pour moi",
        "optionsFr": [
          "Comment va la famille ?",
          "Famille",
          "Enfant",
          "Salue ta mère pour moi"
        ],
        "explain": "\"Nuyul ma…\" = greet … for me.",
        "explainFr": "« Nuyul ma… » = salue … pour moi."
      },
      {
        "id": "wo-s1c4-q7",
        "type": "multiple-choice",
        "question": "What does \"Ndeysaan\" mean?",
        "questionFr": "Que veut dire « Ndeysaan » ?",
        "correctAnswer": "Poor you, sorry",
        "options": [
          "Family",
          "Greet your mother for me",
          "Poor you, sorry",
          "Child"
        ],
        "correctAnswerFr": "Le pauvre, désolé",
        "optionsFr": [
          "Famille",
          "Salue ta mère pour moi",
          "Le pauvre, désolé",
          "Enfant"
        ],
        "explain": "\"Ndeysaan\" = sorry, poor thing: when someone is hurt or sad.",
        "explainFr": "« Ndeysaan » = désolé, le pauvre : quand quelqu'un a mal ou est triste."
      },
      {
        "id": "wo-s1c4-q8",
        "type": "multiple-choice",
        "question": "What does \"Doom\" mean?",
        "questionFr": "Que veut dire « Doom » ?",
        "correctAnswer": "Child",
        "options": [
          "Child",
          "Your mother",
          "Poor you, sorry",
          "How is everyone at home?"
        ],
        "correctAnswerFr": "Enfant",
        "optionsFr": [
          "Enfant",
          "Ta mère",
          "Le pauvre, désolé",
          "Comment va la famille ?"
        ],
        "explain": "\"Doom\" = Child.",
        "explainFr": "« Doom » = Enfant."
      },
      {
        "id": "wo-s1c4-q9",
        "type": "multiple-choice",
        "question": "Moodu falls and hurts his knee. What do you say?",
        "questionFr": "Moodu tombe et se fait mal au genou. Que dis-tu ?",
        "correctAnswer": "Ndeysaan",
        "options": [
          "Ndeysaan",
          "Dalal ak jàmm",
          "Salaam aleekum",
          "Nanu dem"
        ],
        "explain": "\"Ndeysaan\" = poor you, sorry: when someone is hurt. \"Baal ma\" = sorry for your own mistake.",
        "explainFr": "« Ndeysaan » = le pauvre, désolé : quand quelqu'un a mal. « Baal ma » = pardon pour ta propre erreur.",
        "talk": {
          "who": "ugo",
          "line": "Waay!",
          "reply": "Ndeysaan!"
        }
      },
      {
        "id": "wo-s1c4-q10",
        "type": "multiple-choice",
        "question": "How do you say \"Family\" in Wolof?",
        "questionFr": "Comment dit-on « Famille » en wolof ?",
        "correctAnswer": "Njaboot",
        "options": [
          "Njaboot",
          "Sa yaay",
          "Doom",
          "Ndeysaan"
        ],
        "explain": "\"Njaboot\" = Family.",
        "explainFr": "« Njaboot » = Famille."
      },
      {
        "id": "wo-s1c4-q11",
        "type": "type-answer",
        "question": "Type \"Your mother\" in Wolof",
        "questionFr": "Écris « Ta mère » en wolof",
        "correctAnswer": "Sa yaay",
        "explain": "\"Sa\" = your, \"yaay\" = mother.",
        "explainFr": "« Sa » = ta, « yaay » = mère."
      },
      {
        "id": "wo-s1c4-q12",
        "type": "type-answer",
        "question": "Type \"Family\" in Wolof",
        "questionFr": "Écris « Famille » en wolof",
        "correctAnswer": "Njaboot",
        "explain": "\"Njaboot\" = Family.",
        "explainFr": "« Njaboot » = Famille."
      },
      {
        "id": "wo-s1c4-q13",
        "type": "multiple-choice",
        "question": "Which word means \"family\"?",
        "questionFr": "Quel mot veut dire « famille » ?",
        "correctAnswer": "Njaboot",
        "options": [
          "Njaboot",
          "Doom",
          "Pañe",
          "Marse"
        ]
      },
      {
        "id": "wo-s1c4-q14",
        "type": "multiple-choice",
        "question": "How do you say \"Child\" in Wolof?",
        "questionFr": "Comment dit-on « Enfant » en wolof ?",
        "correctAnswer": "Doom",
        "options": [
          "Ndeysaan",
          "Sa yaay",
          "Doom",
          "Njaboot"
        ],
        "explain": "\"Doom\" = Child.",
        "explainFr": "« Doom » = Enfant."
      },
      {
        "id": "wo-s1c4-q15",
        "type": "multiple-choice",
        "question": "How do you say \"Greet your mother for me\" in Wolof?",
        "questionFr": "Comment dit-on « Salue ta mère pour moi » en wolof ?",
        "correctAnswer": "Nuyul ma sa yaay",
        "options": [
          "Nuyul ma sa yaay",
          "Ana waa kër ga?",
          "Sa yaay",
          "Njaboot"
        ],
        "explain": "\"Nuyul ma…\" = greet … for me.",
        "explainFr": "« Nuyul ma… » = salue … pour moi."
      },
      {
        "id": "wo-s1c4-q16",
        "type": "type-answer",
        "question": "Type \"Poor you, sorry\" in Wolof",
        "questionFr": "Écris « Le pauvre, désolé » en wolof",
        "correctAnswer": "Ndeysaan",
        "explain": "\"Ndeysaan\" = sorry, poor thing: when someone is hurt or sad.",
        "explainFr": "« Ndeysaan » = désolé, le pauvre : quand quelqu'un a mal ou est triste."
      },
      {
        "id": "wo-s1c4-q17",
        "type": "multiple-choice",
        "question": "Do what Maam Ndiaye says: \"Su la neexee, indil ndox, sama doom.\"",
        "questionFr": "Fais ce que dit Maam Ndiaye : « Su la neexee, indil ndox, sama doom. »",
        "correctAnswer": "Bring water",
        "options": [
          "Sit down",
          "Stand up",
          "Come here",
          "Bring water"
        ],
        "correctAnswerFr": "Apporte de l'eau",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Viens ici",
          "Apporte de l'eau"
        ],
        "explain": "Bring the elder water, with the right hand.",
        "explainFr": "Apporte de l'eau à l'ancien, de la main droite.",
        "act": {
          "scene": "obi",
          "line": "Su la neexee, indil ndox, sama doom.",
          "npc": "elder"
        }
      },
      {
        "id": "wo-s1c4-q18",
        "type": "multiple-choice",
        "question": "How do you say \"Poor you, sorry\" in Wolof?",
        "questionFr": "Comment dit-on « Le pauvre, désolé » en wolof ?",
        "correctAnswer": "Ndeysaan",
        "options": [
          "Sa yaay",
          "Doom",
          "Njaboot",
          "Ndeysaan"
        ],
        "explain": "\"Ndeysaan\" = sorry, poor thing: when someone is hurt or sad.",
        "explainFr": "« Ndeysaan » = désolé, le pauvre : quand quelqu'un a mal ou est triste."
      },
      {
        "id": "wo-s1c4-q19",
        "type": "multiple-choice",
        "question": "How do you say \"How is everyone at home?\" in Wolof?",
        "questionFr": "Comment dit-on « Comment va la famille ? » en wolof ?",
        "correctAnswer": "Ana waa kër ga?",
        "options": [
          "Ndeysaan",
          "Ana waa kër ga?",
          "Nuyul ma sa yaay",
          "Doom"
        ],
        "explain": "\"Waa kër ga\" = the people of the house. \"Ana\" = where are they, how are they.",
        "explainFr": "« Waa kër ga » = les gens de la maison. « Ana » = où sont-ils, comment vont-ils."
      },
      {
        "id": "wo-s1c4-q20",
        "type": "multiple-choice",
        "question": "How do you say \"Your mother\" in Wolof?",
        "questionFr": "Comment dit-on « Ta mère » en wolof ?",
        "correctAnswer": "Sa yaay",
        "options": [
          "Ana waa kër ga?",
          "Ndeysaan",
          "Sa yaay",
          "Nuyul ma sa yaay"
        ],
        "explain": "\"Sa\" = your, \"yaay\" = mother.",
        "explainFr": "« Sa » = ta, « yaay » = mère."
      }
    ]
  },
  {
    "id": "wo-s1c-5",
    "stageId": "wolof-stage-1",
    "stage": 1,
    "section": 3,
    "lessonNumber": 5,
    "type": "vocabulary",
    "title": "Revision: the respect chest",
    "titleFr": "Révision : le coffre du respect",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-s1c5-q1",
        "type": "multiple-choice",
        "question": "You are sitting and Maam walks in. What do you do?",
        "questionFr": "Tu es assis et Maam entre. Que fais-tu ?",
        "correctAnswer": "Greet first, politely",
        "options": [
          "Greet first, politely",
          "Stay seated, say nothing",
          "Leave the room",
          "Call them by their first name"
        ],
        "correctAnswerFr": "Saluer en premier, poliment",
        "optionsFr": [
          "Saluer en premier, poliment",
          "Rester assis sans rien dire",
          "Quitter la pièce",
          "Dire leur prénom"
        ],
        "explain": "The younger person greets first: \"Salaam aleekum, Maam\", then asks after the family.",
        "explainFr": "Le plus jeune salue en premier : « Salaam aleekum, Maam », puis demande des nouvelles de la famille."
      },
      {
        "id": "wo-s1c5-q2",
        "type": "multiple-choice",
        "question": "What does \"Mag\" mean?",
        "questionFr": "Que veut dire « Mag » ?",
        "correctAnswer": "Older brother or sister",
        "options": [
          "Grandparent",
          "The right hand",
          "Older brother or sister",
          "Father, sir"
        ],
        "correctAnswerFr": "Grand frère, grande sœur",
        "optionsFr": [
          "Grand-parent",
          "La main droite",
          "Grand frère, grande sœur",
          "Père, monsieur"
        ],
        "explain": "\"Mag\" = someone older than you: an older brother or sister, an elder.",
        "explainFr": "« Mag » = quelqu'un de plus âgé : un grand frère, une grande sœur, un ancien."
      },
      {
        "id": "wo-s1c5-q3",
        "type": "multiple-choice",
        "question": "What does \"Maa ngi dem\" mean?",
        "questionFr": "Que veut dire « Maa ngi dem » ?",
        "correctAnswer": "I am off, I am going",
        "options": [
          "See you later",
          "I am off, I am going",
          "How are you all?",
          "Go in peace"
        ],
        "correctAnswerFr": "Je m'en vais",
        "optionsFr": [
          "À plus tard",
          "Je m'en vais",
          "Comment allez-vous ?",
          "Va en paix"
        ],
        "explain": "\"Maa ngi dem\" = I am off, I am going.",
        "explainFr": "« Maa ngi dem » = Je m'en vais."
      },
      {
        "id": "wo-s1c5-q4",
        "type": "multiple-choice",
        "question": "What does \"Ñépp\" mean?",
        "questionFr": "Que veut dire « Ñépp » ?",
        "correctAnswer": "Everyone",
        "options": [
          "Everyone",
          "Welcome",
          "We are fine",
          "How are you all?"
        ],
        "correctAnswerFr": "Tout le monde",
        "optionsFr": [
          "Tout le monde",
          "Bienvenue",
          "Nous allons bien",
          "Comment allez-vous ?"
        ],
        "explain": "\"Ñépp\" = Everyone.",
        "explainFr": "« Ñépp » = Tout le monde."
      },
      {
        "id": "wo-s1c5-q5",
        "type": "multiple-choice",
        "question": "How do you say \"Peace only, praise God\" in Wolof?",
        "questionFr": "Comment dit-on « La paix seulement, Dieu merci » en wolof ?",
        "correctAnswer": "Jàmm rekk, alxamdulilaa",
        "options": [
          "Sama xarit",
          "Sama doom",
          "Jàmm rekk, alxamdulilaa",
          "Jàmm nga am?"
        ],
        "explain": "The usual answer: peace only, thanks be to God.",
        "explainFr": "La réponse habituelle : la paix seulement, Dieu merci."
      },
      {
        "id": "wo-s1c5-q6",
        "type": "multiple-choice",
        "question": "What does \"Danga réer!\" mean?",
        "questionFr": "Que veut dire « Danga réer! » ?",
        "correctAnswer": "Long time no see!",
        "options": [
          "My friend",
          "My child",
          "Peace only, praise God",
          "Long time no see!"
        ],
        "correctAnswerFr": "Ça fait longtemps !",
        "optionsFr": [
          "Mon ami",
          "Mon enfant",
          "La paix seulement, Dieu merci",
          "Ça fait longtemps !"
        ],
        "explain": "\"Danga réer\" = you are lost! Said with a smile to someone you have not seen for a while.",
        "explainFr": "« Danga réer » = tu es perdu ! Dit en souriant à quelqu'un qu'on n'a pas vu depuis longtemps."
      },
      {
        "id": "wo-s1c5-q7",
        "type": "multiple-choice",
        "question": "How do you say \"Grandparent\" in Wolof?",
        "questionFr": "Comment dit-on « Grand-parent » en wolof ?",
        "correctAnswer": "Maam",
        "options": [
          "Mag",
          "Baay",
          "Loxo ndeyjoor",
          "Maam"
        ],
        "explain": "\"Maam\" = grandfather or grandmother, and the respect word for any old person.",
        "explainFr": "« Maam » = grand-père ou grand-mère, et le mot de respect pour toute personne âgée."
      },
      {
        "id": "wo-s1c5-q8",
        "type": "multiple-choice",
        "question": "Do what Maam Ndiaye says: \"Salaam aleekum, sama doom. Toogal.\"",
        "questionFr": "Fais ce que dit Maam Ndiaye : « Salaam aleekum, sama doom. Toogal. »",
        "correctAnswer": "Sit down",
        "options": [
          "Sit down",
          "Stand up",
          "Come here",
          "Bring water"
        ],
        "correctAnswerFr": "Assieds-toi",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Viens ici",
          "Apporte de l'eau"
        ],
        "explain": "\"Sama doom\" = my child: elders call young people this. \"Toogal\" = sit down.",
        "explainFr": "« Sama doom » = mon enfant : les anciens appellent ainsi les jeunes. « Toogal » = assieds-toi.",
        "act": {
          "scene": "obi",
          "line": "Salaam aleekum, sama doom. Toogal.",
          "npc": "elder"
        }
      },
      {
        "id": "wo-s1c5-q9",
        "type": "type-answer",
        "question": "Type \"Your mother\" in Wolof",
        "questionFr": "Écris « Ta mère » en wolof",
        "correctAnswer": "Sa yaay",
        "explain": "\"Sa\" = your, \"yaay\" = mother.",
        "explainFr": "« Sa » = ta, « yaay » = mère."
      },
      {
        "id": "wo-s1c5-q10",
        "type": "multiple-choice",
        "question": "How do you say \"Greet your mother for me\" in Wolof?",
        "questionFr": "Comment dit-on « Salue ta mère pour moi » en wolof ?",
        "correctAnswer": "Nuyul ma sa yaay",
        "options": [
          "Nuyul ma sa yaay",
          "Ana waa kër ga?",
          "Sa yaay",
          "Njaboot"
        ],
        "explain": "\"Nuyul ma…\" = greet … for me.",
        "explainFr": "« Nuyul ma… » = salue … pour moi."
      },
      {
        "id": "wo-s1c5-q11",
        "type": "multiple-choice",
        "question": "How do you say \"Go in peace\" in Wolof?",
        "questionFr": "Comment dit-on « Va en paix » en wolof ?",
        "correctAnswer": "Demal ak jàmm",
        "options": [
          "Ba ci kanam",
          "Na ngeen def?",
          "Demal ak jàmm",
          "Ñépp"
        ],
        "explain": "\"Demal ak jàmm\" = go in peace: said to the one who leaves.",
        "explainFr": "« Demal ak jàmm » = va en paix : à celui qui part."
      },
      {
        "id": "wo-s1c5-q12",
        "type": "type-answer",
        "question": "Greet a room of people.",
        "questionFr": "Salue une pièce pleine de monde.",
        "correctAnswer": "Salaam aleekum ñépp"
      },
      {
        "id": "wo-s1c5-q13",
        "type": "multiple-choice",
        "question": "How do you say \"My friend\" in Wolof?",
        "questionFr": "Comment dit-on « Mon ami » en wolof ?",
        "correctAnswer": "Sama xarit",
        "options": [
          "Sama xarit",
          "Jàmm nga am?",
          "Sama doom",
          "Danga réer!"
        ],
        "explain": "\"Sama xarit\" = My friend.",
        "explainFr": "« Sama xarit » = Mon ami."
      },
      {
        "id": "wo-s1c5-q14",
        "type": "multiple-choice",
        "question": "Which word means \"family\"?",
        "questionFr": "Quel mot veut dire « famille » ?",
        "correctAnswer": "Njaboot",
        "options": [
          "Njaboot",
          "Doom",
          "Pañe",
          "Marse"
        ]
      },
      {
        "id": "wo-s1c5-q15",
        "type": "type-answer",
        "question": "Type \"Long time no see!\" in Wolof",
        "questionFr": "Écris « Ça fait longtemps ! » en wolof",
        "correctAnswer": "Danga réer",
        "explain": "\"Danga réer\" = you are lost! Said with a smile to someone you have not seen for a while.",
        "explainFr": "« Danga réer » = tu es perdu ! Dit en souriant à quelqu'un qu'on n'a pas vu depuis longtemps."
      },
      {
        "id": "wo-s1c5-q16",
        "type": "multiple-choice",
        "question": "How do you say \"How are you all?\" in Wolof?",
        "questionFr": "Comment dit-on « Comment allez-vous ? » en wolof ?",
        "correctAnswer": "Na ngeen def?",
        "options": [
          "Ñu ngi fi rekk",
          "Ba ci kanam",
          "Na ngeen def?",
          "Dalal ak jàmm"
        ],
        "explain": "\"Ngeen\" = you (many people).",
        "explainFr": "« Ngeen » = vous (plusieurs personnes)."
      },
      {
        "id": "wo-s1c5-q17",
        "type": "multiple-choice",
        "question": "You hand Maam a glass of tea. How do you give it?",
        "questionFr": "Tu tends un verre de thé à Maam. Comment le donnes-tu ?",
        "correctAnswer": "With the right hand",
        "options": [
          "With the right hand",
          "With the left hand",
          "You throw it",
          "You leave it on the floor"
        ],
        "correctAnswerFr": "Avec la main droite",
        "optionsFr": [
          "Avec la main droite",
          "Avec la main gauche",
          "Tu le lances",
          "Tu le poses par terre"
        ],
        "explain": "Give and take with the right hand (or both hands). The left hand is not used to give.",
        "explainFr": "On donne et on reçoit de la main droite (ou des deux mains). La main gauche ne sert pas à donner."
      },
      {
        "id": "wo-s1c5-q18",
        "type": "multiple-choice",
        "question": "How do you say \"Child\" in Wolof?",
        "questionFr": "Comment dit-on « Enfant » en wolof ?",
        "correctAnswer": "Doom",
        "options": [
          "Ndeysaan",
          "Sa yaay",
          "Doom",
          "Njaboot"
        ],
        "explain": "\"Doom\" = Child.",
        "explainFr": "« Doom » = Enfant."
      },
      {
        "id": "wo-s1c5-q19",
        "type": "multiple-choice",
        "question": "How do you say \"Older brother or sister\" in Wolof?",
        "questionFr": "Comment dit-on « Grand frère, grande sœur » en wolof ?",
        "correctAnswer": "Mag",
        "options": [
          "Mag",
          "Baay",
          "Yaay",
          "Loxo ndeyjoor"
        ],
        "explain": "\"Mag\" = someone older than you: an older brother or sister, an elder.",
        "explainFr": "« Mag » = quelqu'un de plus âgé : un grand frère, une grande sœur, un ancien."
      },
      {
        "id": "wo-s1c5-q20",
        "type": "multiple-choice",
        "question": "Do what Maam Ndiaye says: \"Su la neexee, indil ndox, sama doom.\"",
        "questionFr": "Fais ce que dit Maam Ndiaye : « Su la neexee, indil ndox, sama doom. »",
        "correctAnswer": "Bring water",
        "options": [
          "Sit down",
          "Stand up",
          "Come here",
          "Bring water"
        ],
        "correctAnswerFr": "Apporte de l'eau",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Viens ici",
          "Apporte de l'eau"
        ],
        "explain": "Bring the elder water, with the right hand.",
        "explainFr": "Apporte de l'eau à l'ancien, de la main droite.",
        "act": {
          "scene": "obi",
          "line": "Su la neexee, indil ndox, sama doom.",
          "npc": "elder"
        }
      }
    ]
  },
  {
    "id": "wo-s1c-6",
    "stageId": "wolof-stage-1",
    "stage": 1,
    "section": 3,
    "lessonNumber": 6,
    "type": "vocabulary",
    "title": "A visit to Maam Ndiaye",
    "titleFr": "Une visite chez Maam Ndiaye",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-s1c6-q1",
        "type": "multiple-choice",
        "question": "You arrive at Maam Ndiaye's home in the morning. What do you say?",
        "questionFr": "Tu arrives chez Maam Ndiaye le matin. Que dis-tu ?",
        "correctAnswer": "Jàmm nga fanaane, Maam",
        "options": [
          "Jàmm nga fanaane, Maam",
          "Fanaanal jàmm, Maam",
          "Demal ak jàmm, Maam",
          "Baal ma, Maam"
        ],
        "talk": {
          "who": "elder",
          "line": "Dalal ak jàmm, sama doom!",
          "wave": true
        }
      },
      {
        "id": "wo-s1c6-q2",
        "type": "multiple-choice",
        "question": "What does \"Doom\" mean?",
        "questionFr": "Que veut dire « Doom » ?",
        "correctAnswer": "Child",
        "options": [
          "Child",
          "Your mother",
          "Poor you, sorry",
          "How is everyone at home?"
        ],
        "correctAnswerFr": "Enfant",
        "optionsFr": [
          "Enfant",
          "Ta mère",
          "Le pauvre, désolé",
          "Comment va la famille ?"
        ],
        "explain": "\"Doom\" = Child.",
        "explainFr": "« Doom » = Enfant."
      },
      {
        "id": "wo-s1c6-q3",
        "type": "multiple-choice",
        "question": "How do you say \"Everyone\" in Wolof?",
        "questionFr": "Comment dit-on « Tout le monde » en wolof ?",
        "correctAnswer": "Ñépp",
        "options": [
          "Ñu ngi fi rekk",
          "Ñépp",
          "Ba ci kanam",
          "Maa ngi dem"
        ],
        "explain": "\"Ñépp\" = Everyone.",
        "explainFr": "« Ñépp » = Tout le monde."
      },
      {
        "id": "wo-s1c6-q4",
        "type": "multiple-choice",
        "question": "Do what Maam Ndiaye says: \"Toogal, sama doom.\"",
        "questionFr": "Fais ce que dit Maam Ndiaye : « Toogal, sama doom. »",
        "correctAnswer": "Sit down",
        "options": [
          "Sit down",
          "Stand up",
          "Come here",
          "Bring water"
        ],
        "correctAnswerFr": "Assieds-toi",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Viens ici",
          "Apporte de l'eau"
        ],
        "explain": "\"Toogal\" = sit down.",
        "explainFr": "« Toogal » = assieds-toi.",
        "act": {
          "scene": "obi",
          "line": "Toogal, sama doom.",
          "npc": "elder"
        }
      },
      {
        "id": "wo-s1c6-q5",
        "type": "multiple-choice",
        "question": "How do you say \"Younger brother or sister\" in Wolof?",
        "questionFr": "Comment dit-on « Petit frère, petite sœur » en wolof ?",
        "correctAnswer": "Rakk",
        "options": [
          "Maam",
          "Rakk",
          "Baay",
          "Loxo ndeyjoor"
        ],
        "explain": "\"Rakk\" = Younger brother or sister.",
        "explainFr": "« Rakk » = Petit frère, petite sœur."
      },
      {
        "id": "wo-s1c6-q6",
        "type": "multiple-choice",
        "question": "What does \"Jàmm nga am?\" mean?",
        "questionFr": "Que veut dire « Jàmm nga am? » ?",
        "correctAnswer": "Are you at peace?",
        "options": [
          "My child",
          "Peace only, praise God",
          "Long time no see!",
          "Are you at peace?"
        ],
        "correctAnswerFr": "Es-tu en paix ?",
        "optionsFr": [
          "Mon enfant",
          "La paix seulement, Dieu merci",
          "Ça fait longtemps !",
          "Es-tu en paix ?"
        ],
        "explain": "\"Jàmm nga am?\" = do you have peace? The longer, warmer way to ask how someone is.",
        "explainFr": "« Jàmm nga am ? » = as-tu la paix ? La façon plus longue et plus chaleureuse de demander comment on va."
      },
      {
        "id": "wo-s1c6-q7",
        "type": "multiple-choice",
        "question": "An older woman comes in: \"Salaam aleekum!\" What do you answer?",
        "questionFr": "Une femme âgée entre : « Salaam aleekum ! » Que réponds-tu ?",
        "correctAnswer": "Maalekum salaam, Yaay",
        "options": [
          "Maalekum salaam, Yaay",
          "Maalekum salaam, Baay",
          "Maalekum salaam, sama xarit",
          "Baal ma"
        ]
      },
      {
        "id": "wo-s1c6-q8",
        "type": "multiple-choice",
        "question": "How do you say \"Your mother\" in Wolof?",
        "questionFr": "Comment dit-on « Ta mère » en wolof ?",
        "correctAnswer": "Sa yaay",
        "options": [
          "Ana waa kër ga?",
          "Ndeysaan",
          "Sa yaay",
          "Nuyul ma sa yaay"
        ],
        "explain": "\"Sa\" = your, \"yaay\" = mother.",
        "explainFr": "« Sa » = ta, « yaay » = mère."
      },
      {
        "id": "wo-s1c6-q9",
        "type": "multiple-choice",
        "question": "You are leaving Maam's home. What do you say?",
        "questionFr": "Tu quittes la maison de Maam. Que dis-tu ?",
        "correctAnswer": "Ba ci kanam",
        "options": [
          "Ba ci kanam",
          "Demal ak jàmm",
          "Dalal ak jàmm",
          "Jàmm nga fanaane"
        ],
        "explain": "The one who leaves says \"Ba ci kanam\" (see you later); the one who stays answers \"Demal ak jàmm\" (go in peace).",
        "explainFr": "Celui qui part dit « Ba ci kanam » (à plus tard) ; celui qui reste répond « Demal ak jàmm » (va en paix)."
      },
      {
        "id": "wo-s1c6-q10",
        "type": "multiple-choice",
        "question": "Do what Maam Ndiaye says: \"Su la neexee, indil ndox.\"",
        "questionFr": "Fais ce que dit Maam Ndiaye : « Su la neexee, indil ndox. »",
        "correctAnswer": "Bring water",
        "options": [
          "Sit down",
          "Come here",
          "Bring water",
          "Take the yam"
        ],
        "correctAnswerFr": "Apporte de l'eau",
        "optionsFr": [
          "Assieds-toi",
          "Viens ici",
          "Apporte de l'eau",
          "Prends l'igname"
        ],
        "explain": "Bring the elder water, with the right hand.",
        "explainFr": "Apporte de l'eau à l'ancien, de la main droite.",
        "act": {
          "scene": "obi",
          "line": "Su la neexee, indil ndox.",
          "npc": "elder"
        }
      },
      {
        "id": "wo-s1c6-q11",
        "type": "multiple-choice",
        "question": "What does \"Jàmm rekk, alxamdulilaa\" mean?",
        "questionFr": "Que veut dire « Jàmm rekk, alxamdulilaa » ?",
        "correctAnswer": "Peace only, praise God",
        "options": [
          "Long time no see!",
          "Peace only, praise God",
          "Are you at peace?",
          "My child"
        ],
        "correctAnswerFr": "La paix seulement, Dieu merci",
        "optionsFr": [
          "Ça fait longtemps !",
          "La paix seulement, Dieu merci",
          "Es-tu en paix ?",
          "Mon enfant"
        ],
        "explain": "The usual answer: peace only, thanks be to God.",
        "explainFr": "La réponse habituelle : la paix seulement, Dieu merci."
      },
      {
        "id": "wo-s1c6-q12",
        "type": "multiple-choice",
        "question": "What does \"Maam\" mean?",
        "questionFr": "Que veut dire « Maam » ?",
        "correctAnswer": "Grandparent",
        "options": [
          "Grandparent",
          "Mother, madam",
          "The right hand",
          "Younger brother or sister"
        ],
        "correctAnswerFr": "Grand-parent",
        "optionsFr": [
          "Grand-parent",
          "Mère, madame",
          "La main droite",
          "Petit frère, petite sœur"
        ],
        "explain": "\"Maam\" = grandfather or grandmother, and the respect word for any old person.",
        "explainFr": "« Maam » = grand-père ou grand-mère, et le mot de respect pour toute personne âgée."
      },
      {
        "id": "wo-s1c6-q13",
        "type": "multiple-choice",
        "question": "Maam tells you his leg hurts. What do you say?",
        "questionFr": "Maam te dit que sa jambe lui fait mal. Que dis-tu ?",
        "correctAnswer": "Ndeysaan, Maam",
        "options": [
          "Ndeysaan, Maam",
          "Dalal ak jàmm, Maam",
          "Nanu dem, Maam",
          "Jàmm nga fanaane, Maam"
        ]
      },
      {
        "id": "wo-s1c6-q14",
        "type": "multiple-choice",
        "question": "How do you say \"Long time no see!\" in Wolof?",
        "questionFr": "Comment dit-on « Ça fait longtemps ! » en wolof ?",
        "correctAnswer": "Danga réer!",
        "options": [
          "Sama doom",
          "Danga réer!",
          "Jàmm nga am?",
          "Sama xarit"
        ],
        "explain": "\"Danga réer\" = you are lost! Said with a smile to someone you have not seen for a while.",
        "explainFr": "« Danga réer » = tu es perdu ! Dit en souriant à quelqu'un qu'on n'a pas vu depuis longtemps."
      },
      {
        "id": "wo-s1c6-q15",
        "type": "multiple-choice",
        "question": "How do you say \"Are you at peace?\" in Wolof?",
        "questionFr": "Comment dit-on « Es-tu en paix ? » en wolof ?",
        "correctAnswer": "Jàmm nga am?",
        "options": [
          "Jàmm rekk, alxamdulilaa",
          "Jàmm nga am?",
          "Sama xarit",
          "Danga réer!"
        ],
        "explain": "\"Jàmm nga am?\" = do you have peace? The longer, warmer way to ask how someone is.",
        "explainFr": "« Jàmm nga am ? » = as-tu la paix ? La façon plus longue et plus chaleureuse de demander comment on va."
      },
      {
        "id": "wo-s1c6-q16",
        "type": "multiple-choice",
        "question": "Do what Maam Ndiaye says: \"Jógal, sama doom.\"",
        "questionFr": "Fais ce que dit Maam Ndiaye : « Jógal, sama doom. »",
        "correctAnswer": "Stand up",
        "options": [
          "Sit down",
          "Stand up",
          "Come here",
          "Take the yam"
        ],
        "correctAnswerFr": "Lève-toi",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Viens ici",
          "Prends l'igname"
        ],
        "explain": "\"Jógal\" = stand up: it is time to go.",
        "explainFr": "« Jógal » = lève-toi : il est l'heure de partir.",
        "act": {
          "scene": "obi",
          "line": "Jógal, sama doom.",
          "npc": "elder"
        }
      },
      {
        "id": "wo-s1c6-q17",
        "type": "multiple-choice",
        "question": "An older woman greets you: \"Salaam aleekum!\" What do you answer?",
        "questionFr": "Une femme plus âgée te salue : « Salaam aleekum ! » Que réponds-tu ?",
        "correctAnswer": "Maalekum salaam, Yaay",
        "options": [
          "Maalekum salaam, Yaay",
          "Maalekum salaam, sama xarit",
          "Maalekum salaam, Baay",
          "Jërëjëf"
        ],
        "explain": "Add who greeted you: an older woman = \"Yaay\".",
        "explainFr": "Ajoute qui t'a salué : une femme plus âgée = « Yaay »."
      },
      {
        "id": "wo-s1c6-q18",
        "type": "multiple-choice",
        "question": "How do you say \"Family\" in Wolof?",
        "questionFr": "Comment dit-on « Famille » en wolof ?",
        "correctAnswer": "Njaboot",
        "options": [
          "Njaboot",
          "Sa yaay",
          "Doom",
          "Ndeysaan"
        ],
        "explain": "\"Njaboot\" = Family.",
        "explainFr": "« Njaboot » = Famille."
      },
      {
        "id": "wo-s1c6-q19",
        "type": "multiple-choice",
        "question": "You leave. What do you say to Maam?",
        "questionFr": "Tu pars. Que dis-tu à Maam ?",
        "correctAnswer": "Ba ci kanam, Maam",
        "options": [
          "Ba ci kanam, Maam",
          "Dalal ak jàmm, Maam",
          "Ndeysaan, Maam",
          "Jàmm nga fanaane, Maam"
        ]
      },
      {
        "id": "wo-s1c6-q20",
        "type": "multiple-choice",
        "question": "How do you say \"How are you all?\" in Wolof?",
        "questionFr": "Comment dit-on « Comment allez-vous ? » en wolof ?",
        "correctAnswer": "Na ngeen def?",
        "options": [
          "Ñu ngi fi rekk",
          "Ba ci kanam",
          "Na ngeen def?",
          "Dalal ak jàmm"
        ],
        "explain": "\"Ngeen\" = you (many people).",
        "explainFr": "« Ngeen » = vous (plusieurs personnes)."
      }
    ]
  },
  {
    "id": "wo-s1c-7",
    "stageId": "wolof-stage-1",
    "stage": 1,
    "section": 3,
    "lessonNumber": 7,
    "type": "vocabulary",
    "title": "Maam Ndiaye's respect test",
    "titleFr": "L'épreuve du respect de Maam Ndiaye",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-s1c7-q1",
        "type": "multiple-choice",
        "question": "The elder's respect test. He offers you a bowl of food. What do you do?",
        "questionFr": "L'épreuve du respect. L'ancien t'offre un bol de nourriture. Que fais-tu ?",
        "correctAnswer": "Take it with the right hand and give thanks",
        "options": [
          "Take it with the right hand and give thanks",
          "Grab it with the left hand, saying nothing",
          "Say Demal ak jàmm and leave",
          "Say Déedéet"
        ],
        "correctAnswerFr": "Le prendre de la main droite et remercier",
        "optionsFr": [
          "Le prendre de la main droite et remercier",
          "L'attraper de la main gauche sans rien dire",
          "Dire Demal ak jàmm et partir",
          "Dire Déedéet"
        ],
        "talk": {
          "who": "elder",
          "line": "Jëlal, sama doom.",
          "wave": true,
          "reply": "Jërëjëf, Maam!"
        }
      },
      {
        "id": "wo-s1c7-m1",
        "type": "type-answer",
        "question": "Type \"Mother, madam\" in Wolof",
        "questionFr": "Écris « Mère, madame » en wolof",
        "correctAnswer": "Yaay",
        "explain": "\"Yaay\" = mother; also how you greet any older woman.",
        "explainFr": "« Yaay » = mère ; aussi pour saluer toute femme plus âgée."
      },
      {
        "id": "wo-s1c7-m2",
        "type": "multiple-choice",
        "question": "What does \"Ndeysaan\" mean?",
        "questionFr": "Que veut dire « Ndeysaan » ?",
        "correctAnswer": "Poor you, sorry",
        "options": [
          "Family",
          "Greet your mother for me",
          "Poor you, sorry",
          "Child"
        ],
        "correctAnswerFr": "Le pauvre, désolé",
        "optionsFr": [
          "Famille",
          "Salue ta mère pour moi",
          "Le pauvre, désolé",
          "Enfant"
        ],
        "explain": "\"Ndeysaan\" = sorry, poor thing: when someone is hurt or sad.",
        "explainFr": "« Ndeysaan » = désolé, le pauvre : quand quelqu'un a mal ou est triste."
      },
      {
        "id": "wo-s1c7-m3",
        "type": "multiple-choice",
        "question": "What does \"Ñu ngi fi rekk\" mean?",
        "questionFr": "Que veut dire « Ñu ngi fi rekk » ?",
        "correctAnswer": "We are fine",
        "options": [
          "We are fine",
          "How are you all?",
          "See you later",
          "I am off, I am going"
        ],
        "correctAnswerFr": "Nous allons bien",
        "optionsFr": [
          "Nous allons bien",
          "Comment allez-vous ?",
          "À plus tard",
          "Je m'en vais"
        ],
        "explain": "\"Ñu ngi fi rekk\" = we are just here: we are fine.",
        "explainFr": "« Ñu ngi fi rekk » = nous sommes juste là : nous allons bien."
      },
      {
        "id": "wo-s1c7-m4",
        "type": "type-answer",
        "question": "Type \"My friend\" in Wolof",
        "questionFr": "Écris « Mon ami » en wolof",
        "correctAnswer": "Sama xarit",
        "explain": "\"Sama xarit\" = My friend.",
        "explainFr": "« Sama xarit » = Mon ami."
      },
      {
        "id": "wo-s1c7-m5",
        "type": "multiple-choice",
        "question": "Do what Maam Ndiaye says: \"Toogal, sama doom.\"",
        "questionFr": "Fais ce que dit Maam Ndiaye : « Toogal, sama doom. »",
        "correctAnswer": "Sit down",
        "options": [
          "Sit down",
          "Stand up",
          "Come here",
          "Bring water"
        ],
        "correctAnswerFr": "Assieds-toi",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Viens ici",
          "Apporte de l'eau"
        ],
        "explain": "\"Toogal\" = sit down.",
        "explainFr": "« Toogal » = assieds-toi.",
        "act": {
          "scene": "obi",
          "line": "Toogal, sama doom.",
          "npc": "elder"
        }
      },
      {
        "id": "wo-s1c7-m6",
        "type": "multiple-choice",
        "question": "How do you say \"We are fine\" in Wolof?",
        "questionFr": "Comment dit-on « Nous allons bien » en wolof ?",
        "correctAnswer": "Ñu ngi fi rekk",
        "options": [
          "Dalal ak jàmm",
          "Demal ak jàmm",
          "Ba ci kanam",
          "Ñu ngi fi rekk"
        ],
        "explain": "\"Ñu ngi fi rekk\" = we are just here: we are fine.",
        "explainFr": "« Ñu ngi fi rekk » = nous sommes juste là : nous allons bien."
      },
      {
        "id": "wo-s1c7-m7",
        "type": "multiple-choice",
        "question": "Do what Maam Ndiaye says: \"Jógal, sama doom.\"",
        "questionFr": "Fais ce que dit Maam Ndiaye : « Jógal, sama doom. »",
        "correctAnswer": "Stand up",
        "options": [
          "Sit down",
          "Stand up",
          "Come here",
          "Take the yam"
        ],
        "correctAnswerFr": "Lève-toi",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Viens ici",
          "Prends l'igname"
        ],
        "explain": "\"Jógal\" = stand up: it is time to go.",
        "explainFr": "« Jógal » = lève-toi : il est l'heure de partir.",
        "act": {
          "scene": "obi",
          "line": "Jógal, sama doom.",
          "npc": "elder"
        }
      },
      {
        "id": "wo-s1c7-m8",
        "type": "multiple-choice",
        "question": "An older woman greets you: \"Salaam aleekum!\" What do you answer?",
        "questionFr": "Une femme plus âgée te salue : « Salaam aleekum ! » Que réponds-tu ?",
        "correctAnswer": "Maalekum salaam, Yaay",
        "options": [
          "Maalekum salaam, Yaay",
          "Maalekum salaam, sama xarit",
          "Maalekum salaam, Baay",
          "Jërëjëf"
        ],
        "explain": "Add who greeted you: an older woman = \"Yaay\".",
        "explainFr": "Ajoute qui t'a salué : une femme plus âgée = « Yaay »."
      },
      {
        "id": "wo-s1c7-m9",
        "type": "multiple-choice",
        "question": "What does \"Yaay\" mean?",
        "questionFr": "Que veut dire « Yaay » ?",
        "correctAnswer": "Mother, madam",
        "options": [
          "Grandparent",
          "Younger brother or sister",
          "The right hand",
          "Mother, madam"
        ],
        "correctAnswerFr": "Mère, madame",
        "optionsFr": [
          "Grand-parent",
          "Petit frère, petite sœur",
          "La main droite",
          "Mère, madame"
        ],
        "explain": "\"Yaay\" = mother; also how you greet any older woman.",
        "explainFr": "« Yaay » = mère ; aussi pour saluer toute femme plus âgée."
      },
      {
        "id": "wo-s1c7-m10",
        "type": "multiple-choice",
        "question": "What does \"Nuyul ma sa yaay\" mean?",
        "questionFr": "Que veut dire « Nuyul ma sa yaay » ?",
        "correctAnswer": "Greet your mother for me",
        "options": [
          "How is everyone at home?",
          "Family",
          "Child",
          "Greet your mother for me"
        ],
        "correctAnswerFr": "Salue ta mère pour moi",
        "optionsFr": [
          "Comment va la famille ?",
          "Famille",
          "Enfant",
          "Salue ta mère pour moi"
        ],
        "explain": "\"Nuyul ma…\" = greet … for me.",
        "explainFr": "« Nuyul ma… » = salue … pour moi."
      },
      {
        "id": "wo-s1c7-m11",
        "type": "multiple-choice",
        "question": "How do you say \"My child\" in Wolof?",
        "questionFr": "Comment dit-on « Mon enfant » en wolof ?",
        "correctAnswer": "Sama doom",
        "options": [
          "Danga réer!",
          "Jàmm rekk, alxamdulilaa",
          "Sama doom",
          "Sama xarit"
        ],
        "explain": "\"Sama doom\" = My child.",
        "explainFr": "« Sama doom » = Mon enfant."
      },
      {
        "id": "wo-s1c7-m12",
        "type": "multiple-choice",
        "question": "What does \"Doom\" mean?",
        "questionFr": "Que veut dire « Doom » ?",
        "correctAnswer": "Child",
        "options": [
          "Child",
          "Your mother",
          "Poor you, sorry",
          "How is everyone at home?"
        ],
        "correctAnswerFr": "Enfant",
        "optionsFr": [
          "Enfant",
          "Ta mère",
          "Le pauvre, désolé",
          "Comment va la famille ?"
        ],
        "explain": "\"Doom\" = Child.",
        "explainFr": "« Doom » = Enfant."
      },
      {
        "id": "wo-s1c7-m13",
        "type": "multiple-choice",
        "question": "What does \"Demal ak jàmm\" mean?",
        "questionFr": "Que veut dire « Demal ak jàmm » ?",
        "correctAnswer": "Go in peace",
        "options": [
          "How are you all?",
          "We are fine",
          "Go in peace",
          "See you later"
        ],
        "correctAnswerFr": "Va en paix",
        "optionsFr": [
          "Comment allez-vous ?",
          "Nous allons bien",
          "Va en paix",
          "À plus tard"
        ],
        "explain": "\"Demal ak jàmm\" = go in peace: said to the one who leaves.",
        "explainFr": "« Demal ak jàmm » = va en paix : à celui qui part."
      },
      {
        "id": "wo-s1c7-m14",
        "type": "multiple-choice",
        "question": "What does \"Maam\" mean?",
        "questionFr": "Que veut dire « Maam » ?",
        "correctAnswer": "Grandparent",
        "options": [
          "Grandparent",
          "Mother, madam",
          "The right hand",
          "Younger brother or sister"
        ],
        "correctAnswerFr": "Grand-parent",
        "optionsFr": [
          "Grand-parent",
          "Mère, madame",
          "La main droite",
          "Petit frère, petite sœur"
        ],
        "explain": "\"Maam\" = grandfather or grandmother, and the respect word for any old person.",
        "explainFr": "« Maam » = grand-père ou grand-mère, et le mot de respect pour toute personne âgée."
      },
      {
        "id": "wo-s1c7-m15",
        "type": "multiple-choice",
        "question": "How do you greet an older man politely?",
        "questionFr": "Comment salues-tu poliment un homme plus âgé ?",
        "correctAnswer": "Salaam aleekum, Baay",
        "options": [
          "Salaam aleekum, Baay",
          "Na nga def, sama xarit",
          "Danga réer",
          "Yow itam"
        ],
        "explain": "With an elder, start with \"Salaam aleekum\" and a title: Baay (father, sir), Yaay (mother, madam), Maam. \"Sama xarit\" is for friends.",
        "explainFr": "Avec un ancien, commence par « Salaam aleekum » et un titre : Baay (père, monsieur), Yaay (mère, madame), Maam. « Sama xarit » est pour les amis."
      },
      {
        "id": "wo-s1c7-m16",
        "type": "multiple-choice",
        "question": "How do you say \"Your mother\" in Wolof?",
        "questionFr": "Comment dit-on « Ta mère » en wolof ?",
        "correctAnswer": "Sa yaay",
        "options": [
          "Ana waa kër ga?",
          "Ndeysaan",
          "Sa yaay",
          "Nuyul ma sa yaay"
        ],
        "explain": "\"Sa\" = your, \"yaay\" = mother.",
        "explainFr": "« Sa » = ta, « yaay » = mère."
      },
      {
        "id": "wo-s1c7-m17",
        "type": "multiple-choice",
        "question": "What does \"Ba ci kanam\" mean?",
        "questionFr": "Que veut dire « Ba ci kanam » ?",
        "correctAnswer": "See you later",
        "options": [
          "See you later",
          "Everyone",
          "How are you all?",
          "Go in peace"
        ],
        "correctAnswerFr": "À plus tard",
        "optionsFr": [
          "À plus tard",
          "Tout le monde",
          "Comment allez-vous ?",
          "Va en paix"
        ],
        "explain": "\"Ba ci kanam\" = until ahead: see you later. Said by the one who leaves.",
        "explainFr": "« Ba ci kanam » = jusqu'à plus loin : à plus tard. Dit par celui qui part."
      },
      {
        "id": "wo-s1c7-m18",
        "type": "multiple-choice",
        "question": "How do you say \"My friend\" in Wolof?",
        "questionFr": "Comment dit-on « Mon ami » en wolof ?",
        "correctAnswer": "Sama xarit",
        "options": [
          "Sama xarit",
          "Jàmm nga am?",
          "Sama doom",
          "Danga réer!"
        ],
        "explain": "\"Sama xarit\" = My friend.",
        "explainFr": "« Sama xarit » = Mon ami."
      },
      {
        "id": "wo-s1c7-q20",
        "type": "multiple-choice",
        "question": "The elder smiles: \"Doom ju baax nga!\" What does it mean?",
        "questionFr": "L'ancien sourit : « Doom ju baax nga ! » Qu'est-ce que ça veut dire ?",
        "correctAnswer": "You are a good child",
        "options": [
          "You are a good child",
          "You are late",
          "You are a drummer",
          "You are hungry"
        ],
        "correctAnswerFr": "Tu es un bon enfant",
        "optionsFr": [
          "Tu es un bon enfant",
          "Tu es en retard",
          "Tu es tambourineur",
          "Tu as faim"
        ],
        "explain": "\"Doom ju baax\" = a good child, \"nga\" = you are. That is you now!",
        "explainFr": "« Doom ju baax » = un bon enfant, « nga » = tu es. C'est toi maintenant !",
        "talk": {
          "who": "elder",
          "line": "Doom ju baax nga!",
          "wave": true
        }
      }
    ]
  },
  // <<< stage-1
  // >>> stage-2 (art/lessons/wolof_stage2.py)
  {
    "id": "wo-k2a-1",
    "stageId": "wolof-stage-2",
    "lessonNumber": 1,
    "type": "vocabulary",
    "title": "Dalal ak jàmm! Arriving at Maam's house",
    "titleFr": "Dalal ak jàmm ! Arriver chez Maam",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k2a1-q1",
        "type": "multiple-choice",
        "question": "You reach Maam Ndiaye's house. He greets you at the door. What does he say?",
        "questionFr": "Tu arrives chez Maam Ndiaye. Il t'accueille à la porte. Que dit-il ?",
        "correctAnswer": "Welcome",
        "options": [
          "Welcome",
          "Goodbye",
          "Sorry",
          "Go away"
        ],
        "correctAnswerFr": "Bienvenue",
        "optionsFr": [
          "Bienvenue",
          "Au revoir",
          "Pardon",
          "Va-t-en"
        ],
        "talk": {
          "who": "elder",
          "line": "Dalal ak jàmm, sama doom!",
          "wave": true,
          "reply": "Jërëjëf, Maam!"
        }
      },
      {
        "id": "wo-k2a1-q2",
        "type": "multiple-choice",
        "question": "What does \"Pénc\" mean?",
        "questionFr": "Que veut dire « Pénc » ?",
        "correctAnswer": "Meeting place of the neighbourhood",
        "options": [
          "Meeting place of the neighbourhood",
          "Come in, help yourself",
          "Hospitality",
          "Come in"
        ],
        "correctAnswerFr": "Place de réunion du quartier",
        "optionsFr": [
          "Place de réunion du quartier",
          "Entre, sers-toi",
          "Hospitalité",
          "Entre"
        ],
        "explain": "\"Pénc\" = the open place where the elders meet and talk.",
        "explainFr": "« Pénc » = la place où les anciens se réunissent et parlent."
      },
      {
        "id": "wo-k2a1-q3",
        "type": "multiple-choice",
        "question": "What does \"Gan\" mean?",
        "questionFr": "Que veut dire « Gan » ?",
        "correctAnswer": "Guest, visitor",
        "options": [
          "Hospitality",
          "Sit here",
          "Guest, visitor",
          "Come in"
        ],
        "correctAnswerFr": "Invité, visiteur",
        "optionsFr": [
          "Hospitalité",
          "Assieds-toi ici",
          "Invité, visiteur",
          "Entre"
        ],
        "explain": "\"Gan\" = Guest, visitor.",
        "explainFr": "« Gan » = Invité, visiteur."
      },
      {
        "id": "wo-k2a1-q4",
        "type": "multiple-choice",
        "question": "Do what Maam Ndiaye says: \"Dalal ak jàmm. Toogal fii.\"",
        "questionFr": "Fais ce que dit Maam Ndiaye : « Dalal ak jàmm. Toogal fii. »",
        "correctAnswer": "Sit down",
        "options": [
          "Sit down",
          "Stand up",
          "Come here",
          "Bring water"
        ],
        "correctAnswerFr": "Assieds-toi",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Viens ici",
          "Apporte de l'eau"
        ],
        "explain": "The elder welcomes you and asks you to sit.",
        "explainFr": "L'ancien t'accueille et te demande de t'asseoir.",
        "act": {
          "scene": "obi",
          "line": "Dalal ak jàmm. Toogal fii.",
          "npc": "elder"
        }
      },
      {
        "id": "wo-k2a1-q5",
        "type": "multiple-choice",
        "question": "What does \"Teraanga\" mean?",
        "questionFr": "Que veut dire « Teraanga » ?",
        "correctAnswer": "Hospitality",
        "options": [
          "Guest, visitor",
          "Hospitality",
          "Sit here",
          "Come in"
        ],
        "correctAnswerFr": "Hospitalité",
        "optionsFr": [
          "Invité, visiteur",
          "Hospitalité",
          "Assieds-toi ici",
          "Entre"
        ],
        "explain": "\"Teraanga\" = welcoming guests: Senegal calls itself the land of teraanga.",
        "explainFr": "« Teraanga » = l'accueil des invités : le Sénégal se dit pays de la teraanga."
      },
      {
        "id": "wo-k2a1-q6",
        "type": "multiple-choice",
        "question": "What does \"Bismillaay\" mean?",
        "questionFr": "Que veut dire « Bismillaay » ?",
        "correctAnswer": "Come in, help yourself",
        "options": [
          "Meeting place of the neighbourhood",
          "Hospitality",
          "Guest, visitor",
          "Come in, help yourself"
        ],
        "correctAnswerFr": "Entre, sers-toi",
        "optionsFr": [
          "Place de réunion du quartier",
          "Hospitalité",
          "Invité, visiteur",
          "Entre, sers-toi"
        ],
        "explain": "\"Bismillaay\" = in the name of God: said to invite someone in, or to eat.",
        "explainFr": "« Bismillaay » = au nom de Dieu : pour inviter quelqu'un à entrer, ou à manger."
      },
      {
        "id": "wo-k2a1-q7",
        "type": "multiple-choice",
        "question": "What does \"Duggal\" mean?",
        "questionFr": "Que veut dire « Duggal » ?",
        "correctAnswer": "Come in",
        "options": [
          "Guest, visitor",
          "Hospitality",
          "Come in, help yourself",
          "Come in"
        ],
        "correctAnswerFr": "Entre",
        "optionsFr": [
          "Invité, visiteur",
          "Hospitalité",
          "Entre, sers-toi",
          "Entre"
        ],
        "explain": "\"Duggal\" = Come in.",
        "explainFr": "« Duggal » = Entre."
      },
      {
        "id": "wo-k2a1-q8",
        "type": "multiple-choice",
        "question": "A guest sits down in a Senegalese home. What comes first?",
        "questionFr": "Un invité s'assoit dans une maison sénégalaise. Que vient-il en premier ?",
        "correctAnswer": "Water to drink",
        "options": [
          "Water to drink",
          "A bill to pay",
          "A song",
          "A test"
        ],
        "correctAnswerFr": "De l'eau à boire",
        "optionsFr": [
          "De l'eau à boire",
          "Une note à payer",
          "Une chanson",
          "Un examen"
        ],
        "explain": "Teraanga: the host offers water and a seat first, then the long greetings; later comes attaaya, green tea in three rounds.",
        "explainFr": "La teraanga : l'hôte offre d'abord de l'eau et un siège, puis les longues salutations ; ensuite vient l'attaaya, le thé vert en trois tours."
      },
      {
        "id": "wo-k2a1-q9",
        "type": "multiple-choice",
        "question": "What does \"Toogal fii\" mean?",
        "questionFr": "Que veut dire « Toogal fii » ?",
        "correctAnswer": "Sit here",
        "options": [
          "Come in, help yourself",
          "Come in",
          "Sit here",
          "Hospitality"
        ],
        "correctAnswerFr": "Assieds-toi ici",
        "optionsFr": [
          "Entre, sers-toi",
          "Entre",
          "Assieds-toi ici",
          "Hospitalité"
        ],
        "explain": "\"Toogal\" = sit down, \"fii\" = here.",
        "explainFr": "« Toogal » = assieds-toi, « fii » = ici."
      },
      {
        "id": "wo-k2a1-q10",
        "type": "multiple-choice",
        "question": "How do you say \"Meeting place of the neighbourhood\" in Wolof?",
        "questionFr": "Comment dit-on « Place de réunion du quartier » en wolof ?",
        "correctAnswer": "Pénc",
        "options": [
          "Gan",
          "Pénc",
          "Toogal fii",
          "Bismillaay"
        ],
        "explain": "\"Pénc\" = the open place where the elders meet and talk.",
        "explainFr": "« Pénc » = la place où les anciens se réunissent et parlent."
      },
      {
        "id": "wo-k2a1-q11",
        "type": "multiple-choice",
        "question": "Do what Awa says: \"Indil ndox ngir gan gi.\"",
        "questionFr": "Fais ce que dit Awa : « Indil ndox ngir gan gi. »",
        "correctAnswer": "Bring water",
        "options": [
          "Sit down",
          "Come here",
          "Bring water",
          "Pick up the basket"
        ],
        "correctAnswerFr": "Apporte de l'eau",
        "optionsFr": [
          "Assieds-toi",
          "Viens ici",
          "Apporte de l'eau",
          "Ramasse le panier"
        ],
        "explain": "\"Ngir gan gi\" = for the guest.",
        "explainFr": "« Ngir gan gi » = pour l'invité.",
        "act": {
          "scene": "obi",
          "line": "Indil ndox ngir gan gi.",
          "npc": "woman"
        }
      },
      {
        "id": "wo-k2a1-q12",
        "type": "type-answer",
        "question": "Type \"Meeting place of the neighbourhood\" in Wolof",
        "questionFr": "Écris « Place de réunion du quartier » en wolof",
        "correctAnswer": "Pénc",
        "explain": "\"Pénc\" = the open place where the elders meet and talk.",
        "explainFr": "« Pénc » = la place où les anciens se réunissent et parlent."
      },
      {
        "id": "wo-k2a1-q13",
        "type": "multiple-choice",
        "question": "How do you say \"Come in, help yourself\" in Wolof?",
        "questionFr": "Comment dit-on « Entre, sers-toi » en wolof ?",
        "correctAnswer": "Bismillaay",
        "options": [
          "Toogal fii",
          "Bismillaay",
          "Pénc",
          "Duggal"
        ],
        "explain": "\"Bismillaay\" = in the name of God: said to invite someone in, or to eat.",
        "explainFr": "« Bismillaay » = au nom de Dieu : pour inviter quelqu'un à entrer, ou à manger."
      },
      {
        "id": "wo-k2a1-q14",
        "type": "multiple-choice",
        "question": "At the door you say \"Salaam aleekum\". Maam answers \"Bismillaay, duggal!\" What does he mean?",
        "questionFr": "À la porte tu dis « Salaam aleekum ». Maam répond « Bismillaay, duggal ! » Que veut-il dire ?",
        "correctAnswer": "Come in",
        "options": [
          "Come in",
          "Go away",
          "Sit down",
          "Wait"
        ],
        "correctAnswerFr": "Entre",
        "optionsFr": [
          "Entre",
          "Va-t-en",
          "Assieds-toi",
          "Attends"
        ],
        "talk": {
          "who": "elder",
          "line": "Bismillaay, duggal!",
          "wave": true
        }
      },
      {
        "id": "wo-k2a1-q15",
        "type": "multiple-choice",
        "question": "How do you say \"Come in\" in Wolof?",
        "questionFr": "Comment dit-on « Entre » en wolof ?",
        "correctAnswer": "Duggal",
        "options": [
          "Bismillaay",
          "Toogal fii",
          "Duggal",
          "Gan"
        ],
        "explain": "\"Duggal\" = Come in.",
        "explainFr": "« Duggal » = Entre."
      },
      {
        "id": "wo-k2a1-q16",
        "type": "type-answer",
        "question": "Type \"Guest, visitor\" in Wolof",
        "questionFr": "Écris « Invité, visiteur » en wolof",
        "correctAnswer": "Gan",
        "explain": "\"Gan\" = Guest, visitor.",
        "explainFr": "« Gan » = Invité, visiteur."
      },
      {
        "id": "wo-k2a1-q17",
        "type": "multiple-choice",
        "question": "Do what Awa says: \"Kaay fii, gan gi.\"",
        "questionFr": "Fais ce que dit Awa : « Kaay fii, gan gi. »",
        "correctAnswer": "Come here",
        "options": [
          "Sit down",
          "Stand up",
          "Come here",
          "Pick up the basket"
        ],
        "correctAnswerFr": "Viens ici",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Viens ici",
          "Ramasse le panier"
        ],
        "explain": "Awa calls the guest over: you!",
        "explainFr": "Awa appelle l'invité : toi !",
        "act": {
          "scene": "obi",
          "line": "Kaay fii, gan gi.",
          "npc": "woman"
        }
      },
      {
        "id": "wo-k2a1-q18",
        "type": "multiple-choice",
        "question": "How do you say \"Hospitality\" in Wolof?",
        "questionFr": "Comment dit-on « Hospitalité » en wolof ?",
        "correctAnswer": "Teraanga",
        "options": [
          "Toogal fii",
          "Gan",
          "Bismillaay",
          "Teraanga"
        ],
        "explain": "\"Teraanga\" = welcoming guests: Senegal calls itself the land of teraanga.",
        "explainFr": "« Teraanga » = l'accueil des invités : le Sénégal se dit pays de la teraanga."
      },
      {
        "id": "wo-k2a1-q19",
        "type": "multiple-choice",
        "question": "How do you say \"Guest, visitor\" in Wolof?",
        "questionFr": "Comment dit-on « Invité, visiteur » en wolof ?",
        "correctAnswer": "Gan",
        "options": [
          "Toogal fii",
          "Bismillaay",
          "Gan",
          "Duggal"
        ],
        "explain": "\"Gan\" = Guest, visitor.",
        "explainFr": "« Gan » = Invité, visiteur."
      },
      {
        "id": "wo-k2a1-q20",
        "type": "multiple-choice",
        "question": "How do you say \"Sit here\" in Wolof?",
        "questionFr": "Comment dit-on « Assieds-toi ici » en wolof ?",
        "correctAnswer": "Toogal fii",
        "options": [
          "Teraanga",
          "Duggal",
          "Toogal fii",
          "Gan"
        ],
        "explain": "\"Toogal\" = sit down, \"fii\" = here.",
        "explainFr": "« Toogal » = assieds-toi, « fii » = ici."
      }
    ]
  },
  {
    "id": "wo-k2a-2",
    "stageId": "wolof-stage-2",
    "lessonNumber": 2,
    "type": "vocabulary",
    "title": "Su la neexee, jërëjëf: please and thank you",
    "titleFr": "Su la neexee, jërëjëf : s'il te plaît et merci",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k2a2-q1",
        "type": "multiple-choice",
        "question": "Do what Maam Ndiaye says: \"Su la neexee, may ma ndox, sama doom.\"",
        "questionFr": "Fais ce que dit Maam Ndiaye : « Su la neexee, may ma ndox, sama doom. »",
        "correctAnswer": "Bring water",
        "options": [
          "Sit down",
          "Come here",
          "Bring water",
          "Pick up the basket"
        ],
        "correctAnswerFr": "Apporte de l'eau",
        "optionsFr": [
          "Assieds-toi",
          "Viens ici",
          "Apporte de l'eau",
          "Ramasse le panier"
        ],
        "explain": "\"May ma ndox\" = give me water: the elder asks politely.",
        "explainFr": "« May ma ndox » = donne-moi de l'eau : l'ancien demande poliment.",
        "act": {
          "scene": "obi",
          "line": "Su la neexee, may ma ndox, sama doom.",
          "npc": "elder"
        }
      },
      {
        "id": "wo-k2a2-q2",
        "type": "multiple-choice",
        "question": "What does \"Maa ngi lay ñaan\" mean?",
        "questionFr": "Que veut dire « Maa ngi lay ñaan » ?",
        "correctAnswer": "Please, I ask you",
        "options": [
          "Take (this)",
          "Please, I ask you",
          "Cassava",
          "Thank you very much"
        ],
        "correctAnswerFr": "Je te prie",
        "optionsFr": [
          "Prends",
          "Je te prie",
          "Manioc",
          "Merci beaucoup"
        ],
        "explain": "\"Maa ngi lay ñaan\" = I am asking you: a very polite please.",
        "explainFr": "« Maa ngi lay ñaan » = je te demande : un s'il te plaît très poli."
      },
      {
        "id": "wo-k2a2-q3",
        "type": "multiple-choice",
        "question": "What does \"Jërëjëf lool\" mean?",
        "questionFr": "Que veut dire « Jërëjëf lool » ?",
        "correctAnswer": "Thank you very much",
        "options": [
          "Bring me",
          "Please, I ask you",
          "Cassava",
          "Thank you very much"
        ],
        "correctAnswerFr": "Merci beaucoup",
        "optionsFr": [
          "Apporte-moi",
          "Je te prie",
          "Manioc",
          "Merci beaucoup"
        ],
        "explain": "\"Jërëjëf lool\" = Thank you very much.",
        "explainFr": "« Jërëjëf lool » = Merci beaucoup."
      },
      {
        "id": "wo-k2a2-q4",
        "type": "multiple-choice",
        "question": "What does \"Amul solo\" mean?",
        "questionFr": "Que veut dire « Amul solo » ?",
        "correctAnswer": "It's nothing, no problem",
        "options": [
          "Thank you very much",
          "Please, I ask you",
          "It's nothing, no problem",
          "Take (this)"
        ],
        "correctAnswerFr": "Ce n'est rien, pas de problème",
        "optionsFr": [
          "Merci beaucoup",
          "Je te prie",
          "Ce n'est rien, pas de problème",
          "Prends"
        ],
        "explain": "\"Amul solo\" = It's nothing, no problem.",
        "explainFr": "« Amul solo » = Ce n'est rien, pas de problème."
      },
      {
        "id": "wo-k2a2-q5",
        "type": "multiple-choice",
        "question": "Maam says \"Jërëjëf lool!\" What do you answer?",
        "questionFr": "Maam dit « Jërëjëf lool ! » Que réponds-tu ?",
        "correctAnswer": "Ñoo ko bokk",
        "options": [
          "Ñoo ko bokk",
          "Dalal ak jàmm",
          "Toogal fii",
          "Baal ma"
        ],
        "talk": {
          "who": "elder",
          "line": "Jërëjëf lool!",
          "wave": true,
          "reply": "Ñoo ko bokk, Maam!"
        }
      },
      {
        "id": "wo-k2a2-q6",
        "type": "multiple-choice",
        "question": "What does \"Ñambi\" mean?",
        "questionFr": "Que veut dire « Ñambi » ?",
        "correctAnswer": "Cassava",
        "options": [
          "Cassava",
          "Take (this)",
          "Please, I ask you",
          "Thank you very much"
        ],
        "correctAnswerFr": "Manioc",
        "optionsFr": [
          "Manioc",
          "Prends",
          "Je te prie",
          "Merci beaucoup"
        ],
        "explain": "\"Ñambi\" = Cassava.",
        "explainFr": "« Ñambi » = Manioc."
      },
      {
        "id": "wo-k2a2-q7",
        "type": "multiple-choice",
        "question": "What does \"Indil ma\" mean?",
        "questionFr": "Que veut dire « Indil ma » ?",
        "correctAnswer": "Bring me",
        "options": [
          "Take (this)",
          "Cassava",
          "Bring me",
          "Please, I ask you"
        ],
        "correctAnswerFr": "Apporte-moi",
        "optionsFr": [
          "Prends",
          "Manioc",
          "Apporte-moi",
          "Je te prie"
        ],
        "explain": "\"Indil ma\" = Bring me.",
        "explainFr": "« Indil ma » = Apporte-moi."
      },
      {
        "id": "wo-k2a2-q8",
        "type": "multiple-choice",
        "question": "What does \"Jëlal\" mean?",
        "questionFr": "Que veut dire « Jëlal » ?",
        "correctAnswer": "Take (this)",
        "options": [
          "Take (this)",
          "Cassava",
          "Thank you very much",
          "Please, I ask you"
        ],
        "correctAnswerFr": "Prends",
        "optionsFr": [
          "Prends",
          "Manioc",
          "Merci beaucoup",
          "Je te prie"
        ],
        "explain": "\"Jëlal\" = Take (this).",
        "explainFr": "« Jëlal » = Prends."
      },
      {
        "id": "wo-k2a2-q9",
        "type": "multiple-choice",
        "question": "Do what Awa says: \"Su la neexee, indil ma ñambi bi.\"",
        "questionFr": "Fais ce que dit Awa : « Su la neexee, indil ma ñambi bi. »",
        "correctAnswer": "Bring the yam",
        "options": [
          "Sit down",
          "Come here",
          "Bring water",
          "Bring the yam"
        ],
        "correctAnswerFr": "Apporte l'igname",
        "optionsFr": [
          "Assieds-toi",
          "Viens ici",
          "Apporte de l'eau",
          "Apporte l'igname"
        ],
        "explain": "\"Indil ma ñambi bi\" = bring me the cassava.",
        "explainFr": "« Indil ma ñambi bi » = apporte-moi le manioc.",
        "act": {
          "scene": "obi",
          "line": "Su la neexee, indil ma ñambi bi.",
          "npc": "woman"
        }
      },
      {
        "id": "wo-k2a2-q10",
        "type": "multiple-choice",
        "question": "How do you say \"Please, I ask you\" in Wolof?",
        "questionFr": "Comment dit-on « Je te prie » en wolof ?",
        "correctAnswer": "Maa ngi lay ñaan",
        "options": [
          "Jëlal",
          "Maa ngi lay ñaan",
          "Jërëjëf lool",
          "Ñambi"
        ],
        "explain": "\"Maa ngi lay ñaan\" = I am asking you: a very polite please.",
        "explainFr": "« Maa ngi lay ñaan » = je te demande : un s'il te plaît très poli."
      },
      {
        "id": "wo-k2a2-q11",
        "type": "type-answer",
        "question": "Type \"Cassava\" in Wolof",
        "questionFr": "Écris « Manioc » en wolof",
        "correctAnswer": "Ñambi",
        "explain": "\"Ñambi\" = Cassava.",
        "explainFr": "« Ñambi » = Manioc."
      },
      {
        "id": "wo-k2a2-q12",
        "type": "multiple-choice",
        "question": "How do you say \"Cassava\" in Wolof?",
        "questionFr": "Comment dit-on « Manioc » en wolof ?",
        "correctAnswer": "Ñambi",
        "options": [
          "Jëlal",
          "Maa ngi lay ñaan",
          "Ñambi",
          "Indil ma"
        ],
        "explain": "\"Ñambi\" = Cassava.",
        "explainFr": "« Ñambi » = Manioc."
      },
      {
        "id": "wo-k2a2-q13",
        "type": "multiple-choice",
        "question": "Moodu hands you a cassava root: \"Jëlal!\" What does he mean?",
        "questionFr": "Moodu te tend un manioc : « Jëlal ! » Que veut-il dire ?",
        "correctAnswer": "Take it",
        "options": [
          "Take it",
          "Throw it",
          "Cook it",
          "Sell it"
        ],
        "correctAnswerFr": "Prends-le",
        "optionsFr": [
          "Prends-le",
          "Lance-le",
          "Cuis-le",
          "Vends-le"
        ],
        "talk": {
          "who": "ugo",
          "line": "Jëlal!",
          "reply": "Jërëjëf!"
        }
      },
      {
        "id": "wo-k2a2-q14",
        "type": "multiple-choice",
        "question": "How do you say \"Bring me\" in Wolof?",
        "questionFr": "Comment dit-on « Apporte-moi » en wolof ?",
        "correctAnswer": "Indil ma",
        "options": [
          "Ñambi",
          "Indil ma",
          "Jëlal",
          "Maa ngi lay ñaan"
        ],
        "explain": "\"Indil ma\" = Bring me.",
        "explainFr": "« Indil ma » = Apporte-moi."
      },
      {
        "id": "wo-k2a2-q15",
        "type": "multiple-choice",
        "question": "How do you say \"Take (this)\" in Wolof?",
        "questionFr": "Comment dit-on « Prends » en wolof ?",
        "correctAnswer": "Jëlal",
        "options": [
          "Jëlal",
          "Ñambi",
          "Indil ma",
          "Jërëjëf lool"
        ],
        "explain": "\"Jëlal\" = Take (this).",
        "explainFr": "« Jëlal » = Prends."
      },
      {
        "id": "wo-k2a2-q16",
        "type": "type-answer",
        "question": "Type \"It's nothing, no problem\" in Wolof",
        "questionFr": "Écris « Ce n'est rien, pas de problème » en wolof",
        "correctAnswer": "Amul solo",
        "explain": "\"Amul solo\" = It's nothing, no problem.",
        "explainFr": "« Amul solo » = Ce n'est rien, pas de problème."
      },
      {
        "id": "wo-k2a2-q17",
        "type": "multiple-choice",
        "question": "Do what Awa says: \"Maa ngi lay ñaan, jëlal sama pañe.\"",
        "questionFr": "Fais ce que dit Awa : « Maa ngi lay ñaan, jëlal sama pañe. »",
        "correctAnswer": "Pick up the basket",
        "options": [
          "Sit down",
          "Bring water",
          "Take the yam",
          "Pick up the basket"
        ],
        "correctAnswerFr": "Ramasse le panier",
        "optionsFr": [
          "Assieds-toi",
          "Apporte de l'eau",
          "Prends l'igname",
          "Ramasse le panier"
        ],
        "explain": "Help her: take her basket.",
        "explainFr": "Aide-la : prends son panier.",
        "act": {
          "scene": "obi",
          "line": "Maa ngi lay ñaan, jëlal sama pañe.",
          "npc": "woman"
        }
      },
      {
        "id": "wo-k2a2-q18",
        "type": "multiple-choice",
        "question": "How do you say \"Thank you very much\" in Wolof?",
        "questionFr": "Comment dit-on « Merci beaucoup » en wolof ?",
        "correctAnswer": "Jërëjëf lool",
        "options": [
          "Amul solo",
          "Jëlal",
          "Indil ma",
          "Jërëjëf lool"
        ],
        "explain": "\"Jërëjëf lool\" = Thank you very much.",
        "explainFr": "« Jërëjëf lool » = Merci beaucoup."
      },
      {
        "id": "wo-k2a2-q19",
        "type": "multiple-choice",
        "question": "How do you say \"It's nothing, no problem\" in Wolof?",
        "questionFr": "Comment dit-on « Ce n'est rien, pas de problème » en wolof ?",
        "correctAnswer": "Amul solo",
        "options": [
          "Indil ma",
          "Maa ngi lay ñaan",
          "Ñambi",
          "Amul solo"
        ],
        "explain": "\"Amul solo\" = It's nothing, no problem.",
        "explainFr": "« Amul solo » = Ce n'est rien, pas de problème."
      },
      {
        "id": "wo-k2a2-q20",
        "type": "type-answer",
        "question": "Type \"Thank you very much\" in Wolof",
        "questionFr": "Écris « Merci beaucoup » en wolof",
        "correctAnswer": "Jërëjëf lool",
        "explain": "\"Jërëjëf lool\" = Thank you very much.",
        "explainFr": "« Jërëjëf lool » = Merci beaucoup."
      }
    ]
  },
  {
    "id": "wo-k2a-3",
    "stageId": "wolof-stage-2",
    "lessonNumber": 3,
    "type": "vocabulary",
    "title": "Baal ma! Saying sorry",
    "titleFr": "Baal ma ! Demander pardon",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k2a3-q1",
        "type": "multiple-choice",
        "question": "What does \"Baal ma\" mean?",
        "questionFr": "Que veut dire « Baal ma » ?",
        "correctAnswer": "Sorry, forgive me",
        "options": [
          "Sorry, forgive me",
          "It fell",
          "I am hurt",
          "Poor you, what a pity"
        ],
        "correctAnswerFr": "Pardon",
        "optionsFr": [
          "Pardon",
          "Ça est tombé",
          "Je me suis blessé",
          "Le pauvre, quel dommage"
        ],
        "explain": "\"Baal ma\" = Sorry, forgive me.",
        "explainFr": "« Baal ma » = Pardon."
      },
      {
        "id": "wo-k2a3-q2",
        "type": "multiple-choice",
        "question": "Do what Awa says: \"Pañe bi daanu na! Su la neexee, for ko.\"",
        "questionFr": "Fais ce que dit Awa : « Pañe bi daanu na! Su la neexee, for ko. »",
        "correctAnswer": "Pick up the basket",
        "options": [
          "Sit down",
          "Come here",
          "Bring water",
          "Pick up the basket"
        ],
        "correctAnswerFr": "Ramasse le panier",
        "optionsFr": [
          "Assieds-toi",
          "Viens ici",
          "Apporte de l'eau",
          "Ramasse le panier"
        ],
        "explain": "\"Daanu na\" = it fell; \"for ko\" = pick it up.",
        "explainFr": "« Daanu na » = c'est tombé ; « for ko » = ramasse-le.",
        "act": {
          "scene": "obi",
          "line": "Pañe bi daanu na! Su la neexee, for ko.",
          "npc": "woman"
        }
      },
      {
        "id": "wo-k2a3-q3",
        "type": "multiple-choice",
        "question": "What does \"Juum naa\" mean?",
        "questionFr": "Que veut dire « Juum naa » ?",
        "correctAnswer": "I made a mistake",
        "options": [
          "Poor you, what a pity",
          "I made a mistake",
          "It fell",
          "I am hurt"
        ],
        "correctAnswerFr": "Je me suis trompé",
        "optionsFr": [
          "Le pauvre, quel dommage",
          "Je me suis trompé",
          "Ça est tombé",
          "Je me suis blessé"
        ],
        "explain": "\"Juum naa\" = I made a mistake.",
        "explainFr": "« Juum naa » = Je me suis trompé."
      },
      {
        "id": "wo-k2a3-q4",
        "type": "multiple-choice",
        "question": "What does \"Daanu na\" mean?",
        "questionFr": "Que veut dire « Daanu na » ?",
        "correctAnswer": "It fell",
        "options": [
          "Do not worry",
          "Poor you, what a pity",
          "Sorry, forgive me",
          "It fell"
        ],
        "correctAnswerFr": "Ça est tombé",
        "optionsFr": [
          "Ne t'inquiète pas",
          "Le pauvre, quel dommage",
          "Pardon",
          "Ça est tombé"
        ],
        "explain": "\"Daanu na\" = It fell.",
        "explainFr": "« Daanu na » = Ça est tombé."
      },
      {
        "id": "wo-k2a3-q5",
        "type": "multiple-choice",
        "question": "You knock over Maam's glass of tea. What do you say?",
        "questionFr": "Tu renverses le verre de thé de Maam. Que dis-tu ?",
        "correctAnswer": "Baal ma, Maam",
        "options": [
          "Baal ma, Maam",
          "Dalal ak jàmm, Maam",
          "Duggal, Maam",
          "Nanu dem, Maam"
        ],
        "explain": "\"Baal ma\" = forgive me, I am sorry.",
        "explainFr": "« Baal ma » = pardonne-moi."
      },
      {
        "id": "wo-k2a3-q6",
        "type": "multiple-choice",
        "question": "What does \"Gaañu naa\" mean?",
        "questionFr": "Que veut dire « Gaañu naa » ?",
        "correctAnswer": "I am hurt",
        "options": [
          "Poor you, what a pity",
          "It fell",
          "I made a mistake",
          "I am hurt"
        ],
        "correctAnswerFr": "Je me suis blessé",
        "optionsFr": [
          "Le pauvre, quel dommage",
          "Ça est tombé",
          "Je me suis trompé",
          "Je me suis blessé"
        ],
        "explain": "\"Gaañu naa\" = I am hurt.",
        "explainFr": "« Gaañu naa » = Je me suis blessé."
      },
      {
        "id": "wo-k2a3-q7",
        "type": "multiple-choice",
        "question": "What does \"Bul jaaxle\" mean?",
        "questionFr": "Que veut dire « Bul jaaxle » ?",
        "correctAnswer": "Do not worry",
        "options": [
          "Poor you, what a pity",
          "Sorry, forgive me",
          "Do not worry",
          "I made a mistake"
        ],
        "correctAnswerFr": "Ne t'inquiète pas",
        "optionsFr": [
          "Le pauvre, quel dommage",
          "Pardon",
          "Ne t'inquiète pas",
          "Je me suis trompé"
        ],
        "explain": "\"Bul\" = do not, \"jaaxle\" = worry.",
        "explainFr": "« Bul » = ne ... pas, « jaaxle » = s'inquiéter."
      },
      {
        "id": "wo-k2a3-q8",
        "type": "multiple-choice",
        "question": "What does \"Ndeysaan\" mean?",
        "questionFr": "Que veut dire « Ndeysaan » ?",
        "correctAnswer": "Poor you, what a pity",
        "options": [
          "I am hurt",
          "Poor you, what a pity",
          "I made a mistake",
          "Do not worry"
        ],
        "correctAnswerFr": "Le pauvre, quel dommage",
        "optionsFr": [
          "Je me suis blessé",
          "Le pauvre, quel dommage",
          "Je me suis trompé",
          "Ne t'inquiète pas"
        ],
        "explain": "\"Ndeysaan\" = Poor you, what a pity.",
        "explainFr": "« Ndeysaan » = Le pauvre, quel dommage."
      },
      {
        "id": "wo-k2a3-q9",
        "type": "multiple-choice",
        "question": "Maam answers \"Bul jaaxle, amul solo.\" What does he mean?",
        "questionFr": "Maam répond « Bul jaaxle, amul solo. » Que veut-il dire ?",
        "correctAnswer": "Never mind, no problem",
        "options": [
          "Never mind, no problem",
          "Go home now",
          "Pay for the glass",
          "Say it again"
        ],
        "correctAnswerFr": "Ce n'est rien, pas de problème",
        "optionsFr": [
          "Ce n'est rien, pas de problème",
          "Rentre maintenant",
          "Paie le verre",
          "Répète"
        ],
        "talk": {
          "who": "elder",
          "line": "Bul jaaxle, amul solo."
        }
      },
      {
        "id": "wo-k2a3-q10",
        "type": "type-answer",
        "question": "Type \"Sorry, forgive me\" in Wolof",
        "questionFr": "Écris « Pardon » en wolof",
        "correctAnswer": "Baal ma",
        "explain": "\"Baal ma\" = Sorry, forgive me.",
        "explainFr": "« Baal ma » = Pardon."
      },
      {
        "id": "wo-k2a3-q11",
        "type": "multiple-choice",
        "question": "How do you say \"Poor you, what a pity\" in Wolof?",
        "questionFr": "Comment dit-on « Le pauvre, quel dommage » en wolof ?",
        "correctAnswer": "Ndeysaan",
        "options": [
          "Daanu na",
          "Baal ma",
          "Gaañu naa",
          "Ndeysaan"
        ],
        "explain": "\"Ndeysaan\" = Poor you, what a pity.",
        "explainFr": "« Ndeysaan » = Le pauvre, quel dommage."
      },
      {
        "id": "wo-k2a3-q12",
        "type": "multiple-choice",
        "question": "How do you say \"Sorry, forgive me\" in Wolof?",
        "questionFr": "Comment dit-on « Pardon » en wolof ?",
        "correctAnswer": "Baal ma",
        "options": [
          "Bul jaaxle",
          "Juum naa",
          "Gaañu naa",
          "Baal ma"
        ],
        "explain": "\"Baal ma\" = Sorry, forgive me.",
        "explainFr": "« Baal ma » = Pardon."
      },
      {
        "id": "wo-k2a3-q13",
        "type": "multiple-choice",
        "question": "You gave the wrong answer. What do you say?",
        "questionFr": "Tu as donné la mauvaise réponse. Que dis-tu ?",
        "correctAnswer": "Juum naa",
        "options": [
          "Juum naa",
          "Daanu na",
          "Duggal",
          "Jëlal"
        ]
      },
      {
        "id": "wo-k2a3-q14",
        "type": "multiple-choice",
        "question": "How do you say \"I am hurt\" in Wolof?",
        "questionFr": "Comment dit-on « Je me suis blessé » en wolof ?",
        "correctAnswer": "Gaañu naa",
        "options": [
          "Ndeysaan",
          "Juum naa",
          "Gaañu naa",
          "Bul jaaxle"
        ],
        "explain": "\"Gaañu naa\" = I am hurt.",
        "explainFr": "« Gaañu naa » = Je me suis blessé."
      },
      {
        "id": "wo-k2a3-q15",
        "type": "type-answer",
        "question": "Type \"It fell\" in Wolof",
        "questionFr": "Écris « Ça est tombé » en wolof",
        "correctAnswer": "Daanu na",
        "explain": "\"Daanu na\" = It fell.",
        "explainFr": "« Daanu na » = Ça est tombé."
      },
      {
        "id": "wo-k2a3-q16",
        "type": "multiple-choice",
        "question": "How do you say \"It fell\" in Wolof?",
        "questionFr": "Comment dit-on « Ça est tombé » en wolof ?",
        "correctAnswer": "Daanu na",
        "options": [
          "Ndeysaan",
          "Daanu na",
          "Juum naa",
          "Baal ma"
        ],
        "explain": "\"Daanu na\" = It fell.",
        "explainFr": "« Daanu na » = Ça est tombé."
      },
      {
        "id": "wo-k2a3-q17",
        "type": "multiple-choice",
        "question": "Awa cut her finger in the kitchen. What do you say?",
        "questionFr": "Awa s'est coupé le doigt à la cuisine. Que dis-tu ?",
        "correctAnswer": "Ndeysaan",
        "options": [
          "Ndeysaan",
          "Juum naa",
          "Amul solo",
          "Duggal"
        ],
        "explain": "\"Ndeysaan\" = poor you: for someone else who is hurt. \"Baal ma\" is for your own mistake.",
        "explainFr": "« Ndeysaan » = le pauvre : pour quelqu'un d'autre qui a mal. « Baal ma » est pour ta propre erreur.",
        "talk": {
          "who": "ada",
          "line": "Gaañu naa!",
          "reply": "Ndeysaan!"
        }
      },
      {
        "id": "wo-k2a3-q18",
        "type": "multiple-choice",
        "question": "How do you say \"I made a mistake\" in Wolof?",
        "questionFr": "Comment dit-on « Je me suis trompé » en wolof ?",
        "correctAnswer": "Juum naa",
        "options": [
          "Gaañu naa",
          "Daanu na",
          "Juum naa",
          "Bul jaaxle"
        ],
        "explain": "\"Juum naa\" = I made a mistake.",
        "explainFr": "« Juum naa » = Je me suis trompé."
      },
      {
        "id": "wo-k2a3-q19",
        "type": "type-answer",
        "question": "Type \"I made a mistake\" in Wolof",
        "questionFr": "Écris « Je me suis trompé » en wolof",
        "correctAnswer": "Juum naa",
        "explain": "\"Juum naa\" = I made a mistake.",
        "explainFr": "« Juum naa » = Je me suis trompé."
      },
      {
        "id": "wo-k2a3-q20",
        "type": "multiple-choice",
        "question": "How do you say \"Do not worry\" in Wolof?",
        "questionFr": "Comment dit-on « Ne t'inquiète pas » en wolof ?",
        "correctAnswer": "Bul jaaxle",
        "options": [
          "Ndeysaan",
          "Baal ma",
          "Bul jaaxle",
          "Gaañu naa"
        ],
        "explain": "\"Bul\" = do not, \"jaaxle\" = worry.",
        "explainFr": "« Bul » = ne ... pas, « jaaxle » = s'inquiéter."
      }
    ]
  },
  {
    "id": "wo-k2a-4",
    "stageId": "wolof-stage-2",
    "lessonNumber": 4,
    "type": "vocabulary",
    "title": "Kaay! Demal! Mbaye's sabar and the dance",
    "titleFr": "Kaay ! Demal ! Le sabar de Mbaye et la danse",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k2a4-q1",
        "type": "multiple-choice",
        "question": "Mbaye beats the sabar and calls \"Nanu fecc!\" What does he want?",
        "questionFr": "Mbaye frappe le sabar et crie « Nanu fecc ! » Que veut-il ?",
        "correctAnswer": "To dance together",
        "options": [
          "To dance together",
          "To eat together",
          "To go to sleep",
          "To be quiet"
        ],
        "correctAnswerFr": "Danser ensemble",
        "optionsFr": [
          "Danser ensemble",
          "Manger ensemble",
          "Aller dormir",
          "Se taire"
        ],
        "explain": "\"Nanu fecc\" = let us dance. Sabar drummers often come from griot (géwël) families who keep the music and the history.",
        "explainFr": "« Nanu fecc » = dansons. Les batteurs de sabar viennent souvent de familles de griots (géwël) qui gardent la musique et l'histoire."
      },
      {
        "id": "wo-k2a4-q2",
        "type": "multiple-choice",
        "question": "What does \"Sabar\" mean?",
        "questionFr": "Que veut dire « Sabar » ?",
        "correctAnswer": "Sabar drum, drum dance",
        "options": [
          "Sabar drum, drum dance",
          "Dance!",
          "Song",
          "Go"
        ],
        "correctAnswerFr": "Tambour sabar, danse",
        "optionsFr": [
          "Tambour sabar, danse",
          "Danse !",
          "Chanson",
          "Va"
        ],
        "explain": "\"Sabar\" = the tall Wolof drum played with a hand and a stick, and the dance party it plays for.",
        "explainFr": "« Sabar » = le grand tambour wolof joué avec une main et une baguette, et la fête dansée qu'il anime."
      },
      {
        "id": "wo-k2a4-q3",
        "type": "multiple-choice",
        "question": "What does \"Feccal\" mean?",
        "questionFr": "Que veut dire « Feccal » ?",
        "correctAnswer": "Dance!",
        "options": [
          "Dance!",
          "Go",
          "Stand up",
          "Song"
        ],
        "correctAnswerFr": "Danse !",
        "optionsFr": [
          "Danse !",
          "Va",
          "Lève-toi",
          "Chanson"
        ],
        "explain": "\"Fecc\" = dance; \"feccal!\" = dance! \"Nanu fecc\" = let us dance.",
        "explainFr": "« Fecc » = danser ; « feccal ! » = danse ! « Nanu fecc » = dansons."
      },
      {
        "id": "wo-k2a4-q4",
        "type": "multiple-choice",
        "question": "Do what Mbaye says: \"Jógal!\"",
        "questionFr": "Fais ce que dit Mbaye : « Jógal! »",
        "correctAnswer": "Stand up",
        "options": [
          "Sit down",
          "Stand up",
          "Bring water",
          "Go left"
        ],
        "correctAnswerFr": "Lève-toi",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Apporte de l'eau",
          "Va à gauche"
        ],
        "explain": "\"Jógal\" = stand up.",
        "explainFr": "« Jógal » = lève-toi.",
        "act": {
          "scene": "obi",
          "line": "Jógal!",
          "npc": "obinna",
          "start": {
            "seated": true
          }
        }
      },
      {
        "id": "wo-k2a4-q5",
        "type": "multiple-choice",
        "question": "What does \"Woy\" mean?",
        "questionFr": "Que veut dire « Woy » ?",
        "correctAnswer": "Song",
        "options": [
          "Stand up",
          "Now",
          "Song",
          "Dance!"
        ],
        "correctAnswerFr": "Chanson",
        "optionsFr": [
          "Lève-toi",
          "Maintenant",
          "Chanson",
          "Danse !"
        ],
        "explain": "\"Woy\" = Song.",
        "explainFr": "« Woy » = Chanson."
      },
      {
        "id": "wo-k2a4-q6",
        "type": "multiple-choice",
        "question": "What does \"Jógal\" mean?",
        "questionFr": "Que veut dire « Jógal » ?",
        "correctAnswer": "Stand up",
        "options": [
          "Stand up",
          "Dance!",
          "Now",
          "Song"
        ],
        "correctAnswerFr": "Lève-toi",
        "optionsFr": [
          "Lève-toi",
          "Danse !",
          "Maintenant",
          "Chanson"
        ],
        "explain": "\"Jógal\" = Stand up.",
        "explainFr": "« Jógal » = Lève-toi."
      },
      {
        "id": "wo-k2a4-q7",
        "type": "multiple-choice",
        "question": "Do what Mbaye says: \"Kaay fii!\"",
        "questionFr": "Fais ce que dit Mbaye : « Kaay fii! »",
        "correctAnswer": "Come here",
        "options": [
          "Sit down",
          "Come here",
          "Pick up the basket",
          "Go right"
        ],
        "correctAnswerFr": "Viens ici",
        "optionsFr": [
          "Assieds-toi",
          "Viens ici",
          "Ramasse le panier",
          "Va à droite"
        ],
        "explain": "\"Kaay fii\" = come here.",
        "explainFr": "« Kaay fii » = viens ici.",
        "act": {
          "scene": "obi",
          "line": "Kaay fii!",
          "npc": "obinna"
        }
      },
      {
        "id": "wo-k2a4-q8",
        "type": "multiple-choice",
        "question": "What does \"Kaay\" mean?",
        "questionFr": "Que veut dire « Kaay » ?",
        "correctAnswer": "Come",
        "options": [
          "Go",
          "Come",
          "Stand up",
          "Song"
        ],
        "correctAnswerFr": "Viens",
        "optionsFr": [
          "Va",
          "Viens",
          "Lève-toi",
          "Chanson"
        ],
        "explain": "\"Kaay\" = Come.",
        "explainFr": "« Kaay » = Viens."
      },
      {
        "id": "wo-k2a4-q9",
        "type": "multiple-choice",
        "question": "What does \"Demal\" mean?",
        "questionFr": "Que veut dire « Demal » ?",
        "correctAnswer": "Go",
        "options": [
          "Dance!",
          "Come",
          "Go",
          "Sabar drum, drum dance"
        ],
        "correctAnswerFr": "Va",
        "optionsFr": [
          "Danse !",
          "Viens",
          "Va",
          "Tambour sabar, danse"
        ],
        "explain": "\"Demal\" = Go.",
        "explainFr": "« Demal » = Va."
      },
      {
        "id": "wo-k2a4-q10",
        "type": "multiple-choice",
        "question": "Do what Mbaye says: \"Demal ci ndeyjoor!\"",
        "questionFr": "Fais ce que dit Mbaye : « Demal ci ndeyjoor! »",
        "correctAnswer": "Go right",
        "options": [
          "Sit down",
          "Bring water",
          "Go left",
          "Go right"
        ],
        "correctAnswerFr": "Va à droite",
        "optionsFr": [
          "Assieds-toi",
          "Apporte de l'eau",
          "Va à gauche",
          "Va à droite"
        ],
        "explain": "\"Ci ndeyjoor\" = to the right.",
        "explainFr": "« Ci ndeyjoor » = à droite.",
        "act": {
          "scene": "obi",
          "line": "Demal ci ndeyjoor!",
          "npc": "obinna"
        }
      },
      {
        "id": "wo-k2a4-q11",
        "type": "multiple-choice",
        "question": "What does \"Léegi\" mean?",
        "questionFr": "Que veut dire « Léegi » ?",
        "correctAnswer": "Now",
        "options": [
          "Now",
          "Go",
          "Sabar drum, drum dance",
          "Come"
        ],
        "correctAnswerFr": "Maintenant",
        "optionsFr": [
          "Maintenant",
          "Va",
          "Tambour sabar, danse",
          "Viens"
        ],
        "explain": "\"Léegi\" = Now.",
        "explainFr": "« Léegi » = Maintenant."
      },
      {
        "id": "wo-k2a4-q12",
        "type": "multiple-choice",
        "question": "How do you say \"Song\" in Wolof?",
        "questionFr": "Comment dit-on « Chanson » en wolof ?",
        "correctAnswer": "Woy",
        "options": [
          "Woy",
          "Jógal",
          "Sabar",
          "Léegi"
        ],
        "explain": "\"Woy\" = Song.",
        "explainFr": "« Woy » = Chanson."
      },
      {
        "id": "wo-k2a4-q13",
        "type": "multiple-choice",
        "question": "Do what Mbaye says: \"Demal ci càmmooñ!\"",
        "questionFr": "Fais ce que dit Mbaye : « Demal ci càmmooñ! »",
        "correctAnswer": "Go left",
        "options": [
          "Sit down",
          "Pick up the basket",
          "Go left",
          "Go right"
        ],
        "correctAnswerFr": "Va à gauche",
        "optionsFr": [
          "Assieds-toi",
          "Ramasse le panier",
          "Va à gauche",
          "Va à droite"
        ],
        "explain": "\"Ci càmmooñ\" = to the left.",
        "explainFr": "« Ci càmmooñ » = à gauche.",
        "act": {
          "scene": "obi",
          "line": "Demal ci càmmooñ!",
          "npc": "obinna"
        }
      },
      {
        "id": "wo-k2a4-q14",
        "type": "multiple-choice",
        "question": "How do you say \"Come\" in Wolof?",
        "questionFr": "Comment dit-on « Viens » en wolof ?",
        "correctAnswer": "Kaay",
        "options": [
          "Sabar",
          "Woy",
          "Demal",
          "Kaay"
        ],
        "explain": "\"Kaay\" = Come.",
        "explainFr": "« Kaay » = Viens."
      },
      {
        "id": "wo-k2a4-q15",
        "type": "multiple-choice",
        "question": "How do you say \"Stand up\" in Wolof?",
        "questionFr": "Comment dit-on « Lève-toi » en wolof ?",
        "correctAnswer": "Jógal",
        "options": [
          "Kaay",
          "Jógal",
          "Demal",
          "Woy"
        ],
        "explain": "\"Jógal\" = Stand up.",
        "explainFr": "« Jógal » = Lève-toi."
      },
      {
        "id": "wo-k2a4-q16",
        "type": "multiple-choice",
        "question": "Do what Mbaye says: \"Nanu fecc! Feccal!\"",
        "questionFr": "Fais ce que dit Mbaye : « Nanu fecc! Feccal! »",
        "correctAnswer": "Dance",
        "options": [
          "Sit down",
          "Dance",
          "Go left",
          "Go right"
        ],
        "correctAnswerFr": "Danse",
        "optionsFr": [
          "Assieds-toi",
          "Danse",
          "Va à gauche",
          "Va à droite"
        ],
        "explain": "\"Feccal!\" = dance!",
        "explainFr": "« Feccal ! » = danse !",
        "act": {
          "scene": "obi",
          "line": "Nanu fecc! Feccal!",
          "npc": "obinna"
        }
      },
      {
        "id": "wo-k2a4-q17",
        "type": "multiple-choice",
        "question": "How do you say \"Go\" in Wolof?",
        "questionFr": "Comment dit-on « Va » en wolof ?",
        "correctAnswer": "Demal",
        "options": [
          "Feccal",
          "Kaay",
          "Jógal",
          "Demal"
        ],
        "explain": "\"Demal\" = Go.",
        "explainFr": "« Demal » = Va."
      },
      {
        "id": "wo-k2a4-q18",
        "type": "multiple-choice",
        "question": "How do you say \"Sabar drum, drum dance\" in Wolof?",
        "questionFr": "Comment dit-on « Tambour sabar, danse » en wolof ?",
        "correctAnswer": "Sabar",
        "options": [
          "Demal",
          "Sabar",
          "Kaay",
          "Feccal"
        ],
        "explain": "\"Sabar\" = the tall Wolof drum played with a hand and a stick, and the dance party it plays for.",
        "explainFr": "« Sabar » = le grand tambour wolof joué avec une main et une baguette, et la fête dansée qu'il anime."
      },
      {
        "id": "wo-k2a4-q19",
        "type": "multiple-choice",
        "question": "Do what Mbaye says: \"Baax na! Léegi toogal.\"",
        "questionFr": "Fais ce que dit Mbaye : « Baax na! Léegi toogal. »",
        "correctAnswer": "Sit down",
        "options": [
          "Sit down",
          "Stand up",
          "Bring water",
          "Dance"
        ],
        "correctAnswerFr": "Assieds-toi",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Apporte de l'eau",
          "Danse"
        ],
        "explain": "\"Léegi\" = now; \"toogal\" = sit down.",
        "explainFr": "« Léegi » = maintenant ; « toogal » = assieds-toi.",
        "act": {
          "scene": "obi",
          "line": "Baax na! Léegi toogal.",
          "npc": "obinna"
        }
      },
      {
        "id": "wo-k2a4-q20",
        "type": "multiple-choice",
        "question": "How do you say \"Dance!\" in Wolof?",
        "questionFr": "Comment dit-on « Danse ! » en wolof ?",
        "correctAnswer": "Feccal",
        "options": [
          "Demal",
          "Woy",
          "Léegi",
          "Feccal"
        ],
        "explain": "\"Fecc\" = dance; \"feccal!\" = dance! \"Nanu fecc\" = let us dance.",
        "explainFr": "« Fecc » = danser ; « feccal ! » = danse ! « Nanu fecc » = dansons."
      }
    ]
  },
  {
    "id": "wo-k2a-5",
    "stageId": "wolof-stage-2",
    "lessonNumber": 5,
    "type": "vocabulary",
    "title": "Revision: the elder's chest",
    "titleFr": "Révision : le coffre de l'ancien",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k2a5-q1",
        "type": "type-answer",
        "question": "Type \"Meeting place of the neighbourhood\" in Wolof",
        "questionFr": "Écris « Place de réunion du quartier » en wolof",
        "correctAnswer": "Pénc",
        "explain": "\"Pénc\" = the open place where the elders meet and talk.",
        "explainFr": "« Pénc » = la place où les anciens se réunissent et parlent."
      },
      {
        "id": "wo-k2a5-q2",
        "type": "multiple-choice",
        "question": "What does \"Demal\" mean?",
        "questionFr": "Que veut dire « Demal » ?",
        "correctAnswer": "Go",
        "options": [
          "Dance!",
          "Come",
          "Go",
          "Sabar drum, drum dance"
        ],
        "correctAnswerFr": "Va",
        "optionsFr": [
          "Danse !",
          "Viens",
          "Va",
          "Tambour sabar, danse"
        ],
        "explain": "\"Demal\" = Go.",
        "explainFr": "« Demal » = Va."
      },
      {
        "id": "wo-k2a5-q3",
        "type": "type-answer",
        "question": "Type \"Cassava\" in Wolof",
        "questionFr": "Écris « Manioc » en wolof",
        "correctAnswer": "Ñambi",
        "explain": "\"Ñambi\" = Cassava.",
        "explainFr": "« Ñambi » = Manioc."
      },
      {
        "id": "wo-k2a5-q4",
        "type": "multiple-choice",
        "question": "What does \"Ñambi\" mean?",
        "questionFr": "Que veut dire « Ñambi » ?",
        "correctAnswer": "Cassava",
        "options": [
          "Cassava",
          "Take (this)",
          "Please, I ask you",
          "Thank you very much"
        ],
        "correctAnswerFr": "Manioc",
        "optionsFr": [
          "Manioc",
          "Prends",
          "Je te prie",
          "Merci beaucoup"
        ],
        "explain": "\"Ñambi\" = Cassava.",
        "explainFr": "« Ñambi » = Manioc."
      },
      {
        "id": "wo-k2a5-q5",
        "type": "multiple-choice",
        "question": "What does \"Gan\" mean?",
        "questionFr": "Que veut dire « Gan » ?",
        "correctAnswer": "Guest, visitor",
        "options": [
          "Hospitality",
          "Sit here",
          "Guest, visitor",
          "Come in"
        ],
        "correctAnswerFr": "Invité, visiteur",
        "optionsFr": [
          "Hospitalité",
          "Assieds-toi ici",
          "Invité, visiteur",
          "Entre"
        ],
        "explain": "\"Gan\" = Guest, visitor.",
        "explainFr": "« Gan » = Invité, visiteur."
      },
      {
        "id": "wo-k2a5-q6",
        "type": "multiple-choice",
        "question": "What does \"Daanu na\" mean?",
        "questionFr": "Que veut dire « Daanu na » ?",
        "correctAnswer": "It fell",
        "options": [
          "Do not worry",
          "Poor you, what a pity",
          "Sorry, forgive me",
          "It fell"
        ],
        "correctAnswerFr": "Ça est tombé",
        "optionsFr": [
          "Ne t'inquiète pas",
          "Le pauvre, quel dommage",
          "Pardon",
          "Ça est tombé"
        ],
        "explain": "\"Daanu na\" = It fell.",
        "explainFr": "« Daanu na » = Ça est tombé."
      },
      {
        "id": "wo-k2a5-q7",
        "type": "multiple-choice",
        "question": "How do you say \"Come\" in Wolof?",
        "questionFr": "Comment dit-on « Viens » en wolof ?",
        "correctAnswer": "Kaay",
        "options": [
          "Sabar",
          "Woy",
          "Demal",
          "Kaay"
        ],
        "explain": "\"Kaay\" = Come.",
        "explainFr": "« Kaay » = Viens."
      },
      {
        "id": "wo-k2a5-q8",
        "type": "multiple-choice",
        "question": "What does \"Ndeysaan\" mean?",
        "questionFr": "Que veut dire « Ndeysaan » ?",
        "correctAnswer": "Poor you, what a pity",
        "options": [
          "I am hurt",
          "Poor you, what a pity",
          "I made a mistake",
          "Do not worry"
        ],
        "correctAnswerFr": "Le pauvre, quel dommage",
        "optionsFr": [
          "Je me suis blessé",
          "Le pauvre, quel dommage",
          "Je me suis trompé",
          "Ne t'inquiète pas"
        ],
        "explain": "\"Ndeysaan\" = Poor you, what a pity.",
        "explainFr": "« Ndeysaan » = Le pauvre, quel dommage."
      },
      {
        "id": "wo-k2a5-q9",
        "type": "multiple-choice",
        "question": "How do you say \"Sorry, forgive me\" in Wolof?",
        "questionFr": "Comment dit-on « Pardon » en wolof ?",
        "correctAnswer": "Baal ma",
        "options": [
          "Bul jaaxle",
          "Juum naa",
          "Gaañu naa",
          "Baal ma"
        ],
        "explain": "\"Baal ma\" = Sorry, forgive me.",
        "explainFr": "« Baal ma » = Pardon."
      },
      {
        "id": "wo-k2a5-q10",
        "type": "multiple-choice",
        "question": "A guest sits down in a Senegalese home. What comes first?",
        "questionFr": "Un invité s'assoit dans une maison sénégalaise. Que vient-il en premier ?",
        "correctAnswer": "Water to drink",
        "options": [
          "Water to drink",
          "A bill to pay",
          "A song",
          "A test"
        ],
        "correctAnswerFr": "De l'eau à boire",
        "optionsFr": [
          "De l'eau à boire",
          "Une note à payer",
          "Une chanson",
          "Un examen"
        ],
        "explain": "Teraanga: the host offers water and a seat first, then the long greetings; later comes attaaya, green tea in three rounds.",
        "explainFr": "La teraanga : l'hôte offre d'abord de l'eau et un siège, puis les longues salutations ; ensuite vient l'attaaya, le thé vert en trois tours."
      },
      {
        "id": "wo-k2a5-q11",
        "type": "multiple-choice",
        "question": "What does \"Jëlal\" mean?",
        "questionFr": "Que veut dire « Jëlal » ?",
        "correctAnswer": "Take (this)",
        "options": [
          "Take (this)",
          "Cassava",
          "Thank you very much",
          "Please, I ask you"
        ],
        "correctAnswerFr": "Prends",
        "optionsFr": [
          "Prends",
          "Manioc",
          "Merci beaucoup",
          "Je te prie"
        ],
        "explain": "\"Jëlal\" = Take (this).",
        "explainFr": "« Jëlal » = Prends."
      },
      {
        "id": "wo-k2a5-q12",
        "type": "type-answer",
        "question": "Type \"Thank you very much\" in Wolof",
        "questionFr": "Écris « Merci beaucoup » en wolof",
        "correctAnswer": "Jërëjëf lool",
        "explain": "\"Jërëjëf lool\" = Thank you very much.",
        "explainFr": "« Jërëjëf lool » = Merci beaucoup."
      },
      {
        "id": "wo-k2a5-q13",
        "type": "multiple-choice",
        "question": "What does \"Sabar\" mean?",
        "questionFr": "Que veut dire « Sabar » ?",
        "correctAnswer": "Sabar drum, drum dance",
        "options": [
          "Sabar drum, drum dance",
          "Dance!",
          "Song",
          "Go"
        ],
        "correctAnswerFr": "Tambour sabar, danse",
        "optionsFr": [
          "Tambour sabar, danse",
          "Danse !",
          "Chanson",
          "Va"
        ],
        "explain": "\"Sabar\" = the tall Wolof drum played with a hand and a stick, and the dance party it plays for.",
        "explainFr": "« Sabar » = le grand tambour wolof joué avec une main et une baguette, et la fête dansée qu'il anime."
      },
      {
        "id": "wo-k2a5-q14",
        "type": "multiple-choice",
        "question": "Do what Awa says: \"Kaay fii, gan gi.\"",
        "questionFr": "Fais ce que dit Awa : « Kaay fii, gan gi. »",
        "correctAnswer": "Come here",
        "options": [
          "Sit down",
          "Stand up",
          "Come here",
          "Pick up the basket"
        ],
        "correctAnswerFr": "Viens ici",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Viens ici",
          "Ramasse le panier"
        ],
        "explain": "Awa calls the guest over: you!",
        "explainFr": "Awa appelle l'invité : toi !",
        "act": {
          "scene": "obi",
          "line": "Kaay fii, gan gi.",
          "npc": "woman"
        }
      },
      {
        "id": "wo-k2a5-q15",
        "type": "multiple-choice",
        "question": "How do you say \"Sit here\" in Wolof?",
        "questionFr": "Comment dit-on « Assieds-toi ici » en wolof ?",
        "correctAnswer": "Toogal fii",
        "options": [
          "Teraanga",
          "Duggal",
          "Toogal fii",
          "Gan"
        ],
        "explain": "\"Toogal\" = sit down, \"fii\" = here.",
        "explainFr": "« Toogal » = assieds-toi, « fii » = ici."
      },
      {
        "id": "wo-k2a5-q16",
        "type": "multiple-choice",
        "question": "Do what Awa says: \"Maa ngi lay ñaan, jëlal sama pañe.\"",
        "questionFr": "Fais ce que dit Awa : « Maa ngi lay ñaan, jëlal sama pañe. »",
        "correctAnswer": "Pick up the basket",
        "options": [
          "Sit down",
          "Bring water",
          "Take the yam",
          "Pick up the basket"
        ],
        "correctAnswerFr": "Ramasse le panier",
        "optionsFr": [
          "Assieds-toi",
          "Apporte de l'eau",
          "Prends l'igname",
          "Ramasse le panier"
        ],
        "explain": "Help her: take her basket.",
        "explainFr": "Aide-la : prends son panier.",
        "act": {
          "scene": "obi",
          "line": "Maa ngi lay ñaan, jëlal sama pañe.",
          "npc": "woman"
        }
      },
      {
        "id": "wo-k2a5-q17",
        "type": "multiple-choice",
        "question": "Do what Awa says: \"Pañe bi daanu na! Su la neexee, for ko.\"",
        "questionFr": "Fais ce que dit Awa : « Pañe bi daanu na! Su la neexee, for ko. »",
        "correctAnswer": "Pick up the basket",
        "options": [
          "Sit down",
          "Come here",
          "Bring water",
          "Pick up the basket"
        ],
        "correctAnswerFr": "Ramasse le panier",
        "optionsFr": [
          "Assieds-toi",
          "Viens ici",
          "Apporte de l'eau",
          "Ramasse le panier"
        ],
        "explain": "\"Daanu na\" = it fell; \"for ko\" = pick it up.",
        "explainFr": "« Daanu na » = c'est tombé ; « for ko » = ramasse-le.",
        "act": {
          "scene": "obi",
          "line": "Pañe bi daanu na! Su la neexee, for ko.",
          "npc": "woman"
        }
      },
      {
        "id": "wo-k2a5-q18",
        "type": "multiple-choice",
        "question": "How do you say \"I made a mistake\" in Wolof?",
        "questionFr": "Comment dit-on « Je me suis trompé » en wolof ?",
        "correctAnswer": "Juum naa",
        "options": [
          "Gaañu naa",
          "Daanu na",
          "Juum naa",
          "Bul jaaxle"
        ],
        "explain": "\"Juum naa\" = I made a mistake.",
        "explainFr": "« Juum naa » = Je me suis trompé."
      },
      {
        "id": "wo-k2a5-q19",
        "type": "multiple-choice",
        "question": "What does \"Feccal\" mean?",
        "questionFr": "Que veut dire « Feccal » ?",
        "correctAnswer": "Dance!",
        "options": [
          "Dance!",
          "Go",
          "Stand up",
          "Song"
        ],
        "correctAnswerFr": "Danse !",
        "optionsFr": [
          "Danse !",
          "Va",
          "Lève-toi",
          "Chanson"
        ],
        "explain": "\"Fecc\" = dance; \"feccal!\" = dance! \"Nanu fecc\" = let us dance.",
        "explainFr": "« Fecc » = danser ; « feccal ! » = danse ! « Nanu fecc » = dansons."
      },
      {
        "id": "wo-k2a5-q20",
        "type": "multiple-choice",
        "question": "Do what Mbaye says: \"Nanu fecc! Feccal!\"",
        "questionFr": "Fais ce que dit Mbaye : « Nanu fecc! Feccal! »",
        "correctAnswer": "Dance",
        "options": [
          "Sit down",
          "Dance",
          "Go left",
          "Go right"
        ],
        "correctAnswerFr": "Danse",
        "optionsFr": [
          "Assieds-toi",
          "Danse",
          "Va à gauche",
          "Va à droite"
        ],
        "explain": "\"Feccal!\" = dance!",
        "explainFr": "« Feccal ! » = danse !",
        "act": {
          "scene": "obi",
          "line": "Nanu fecc! Feccal!",
          "npc": "obinna"
        }
      }
    ]
  },
  {
    "id": "wo-k2a-6",
    "stageId": "wolof-stage-2",
    "lessonNumber": 6,
    "type": "vocabulary",
    "title": "Ngoon ci kër Maam: an evening at Maam's",
    "titleFr": "Ngoon ci kër Maam : une soirée chez Maam",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k2a6-q1",
        "type": "multiple-choice",
        "question": "Evening at Maam's house. He asks \"Naka ngoon si?\" What do you answer?",
        "questionFr": "Le soir chez Maam. Il demande « Naka ngoon si ? » Que réponds-tu ?",
        "correctAnswer": "Jàmm rekk, Maam",
        "options": [
          "Jàmm rekk, Maam",
          "Jàmm rekk, sama xarit",
          "Fanaanal jàmm",
          "Jëlal"
        ],
        "talk": {
          "who": "elder",
          "line": "Naka ngoon si, sama doom?",
          "wave": true,
          "reply": "Jàmm rekk, Maam!"
        }
      },
      {
        "id": "wo-k2a6-q2",
        "type": "multiple-choice",
        "question": "What does \"Gaañu naa\" mean?",
        "questionFr": "Que veut dire « Gaañu naa » ?",
        "correctAnswer": "I am hurt",
        "options": [
          "Poor you, what a pity",
          "It fell",
          "I made a mistake",
          "I am hurt"
        ],
        "correctAnswerFr": "Je me suis blessé",
        "optionsFr": [
          "Le pauvre, quel dommage",
          "Ça est tombé",
          "Je me suis trompé",
          "Je me suis blessé"
        ],
        "explain": "\"Gaañu naa\" = I am hurt.",
        "explainFr": "« Gaañu naa » = Je me suis blessé."
      },
      {
        "id": "wo-k2a6-q3",
        "type": "multiple-choice",
        "question": "How do you say \"Come in, help yourself\" in Wolof?",
        "questionFr": "Comment dit-on « Entre, sers-toi » en wolof ?",
        "correctAnswer": "Bismillaay",
        "options": [
          "Toogal fii",
          "Bismillaay",
          "Pénc",
          "Duggal"
        ],
        "explain": "\"Bismillaay\" = in the name of God: said to invite someone in, or to eat.",
        "explainFr": "« Bismillaay » = au nom de Dieu : pour inviter quelqu'un à entrer, ou à manger."
      },
      {
        "id": "wo-k2a6-q4",
        "type": "multiple-choice",
        "question": "How do you say \"Song\" in Wolof?",
        "questionFr": "Comment dit-on « Chanson » en wolof ?",
        "correctAnswer": "Woy",
        "options": [
          "Woy",
          "Jógal",
          "Sabar",
          "Léegi"
        ],
        "explain": "\"Woy\" = Song.",
        "explainFr": "« Woy » = Chanson."
      },
      {
        "id": "wo-k2a6-q5",
        "type": "multiple-choice",
        "question": "Do what Maam Ndiaye says: \"Toogal fii.\"",
        "questionFr": "Fais ce que dit Maam Ndiaye : « Toogal fii. »",
        "correctAnswer": "Sit down",
        "options": [
          "Sit down",
          "Stand up",
          "Come here",
          "Bring water"
        ],
        "correctAnswerFr": "Assieds-toi",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Viens ici",
          "Apporte de l'eau"
        ],
        "explain": "Sit when you are told.",
        "explainFr": "Assieds-toi quand on te le dit.",
        "act": {
          "scene": "obi",
          "line": "Toogal fii.",
          "npc": "elder"
        }
      },
      {
        "id": "wo-k2a6-q6",
        "type": "multiple-choice",
        "question": "How do you say \"Cassava\" in Wolof?",
        "questionFr": "Comment dit-on « Manioc » en wolof ?",
        "correctAnswer": "Ñambi",
        "options": [
          "Jëlal",
          "Maa ngi lay ñaan",
          "Ñambi",
          "Indil ma"
        ],
        "explain": "\"Ñambi\" = Cassava.",
        "explainFr": "« Ñambi » = Manioc."
      },
      {
        "id": "wo-k2a6-q7",
        "type": "multiple-choice",
        "question": "How do you say \"Stand up\" in Wolof?",
        "questionFr": "Comment dit-on « Lève-toi » en wolof ?",
        "correctAnswer": "Jógal",
        "options": [
          "Kaay",
          "Jógal",
          "Demal",
          "Woy"
        ],
        "explain": "\"Jógal\" = Stand up.",
        "explainFr": "« Jógal » = Lève-toi."
      },
      {
        "id": "wo-k2a6-q8",
        "type": "multiple-choice",
        "question": "Do what Awa says: \"Indil ndox ngir gan yi.\"",
        "questionFr": "Fais ce que dit Awa : « Indil ndox ngir gan yi. »",
        "correctAnswer": "Bring water",
        "options": [
          "Sit down",
          "Come here",
          "Bring water",
          "Pick up the basket"
        ],
        "correctAnswerFr": "Apporte de l'eau",
        "optionsFr": [
          "Assieds-toi",
          "Viens ici",
          "Apporte de l'eau",
          "Ramasse le panier"
        ],
        "explain": "\"Gan yi\" = the guests (many).",
        "explainFr": "« Gan yi » = les invités.",
        "act": {
          "scene": "obi",
          "line": "Indil ndox ngir gan yi.",
          "npc": "woman"
        }
      },
      {
        "id": "wo-k2a6-q9",
        "type": "multiple-choice",
        "question": "How do you say \"Please, I ask you\" in Wolof?",
        "questionFr": "Comment dit-on « Je te prie » en wolof ?",
        "correctAnswer": "Maa ngi lay ñaan",
        "options": [
          "Jëlal",
          "Maa ngi lay ñaan",
          "Jërëjëf lool",
          "Ñambi"
        ],
        "explain": "\"Maa ngi lay ñaan\" = I am asking you: a very polite please.",
        "explainFr": "« Maa ngi lay ñaan » = je te demande : un s'il te plaît très poli."
      },
      {
        "id": "wo-k2a6-q10",
        "type": "multiple-choice",
        "question": "What does \"Indil ma\" mean?",
        "questionFr": "Que veut dire « Indil ma » ?",
        "correctAnswer": "Bring me",
        "options": [
          "Take (this)",
          "Cassava",
          "Bring me",
          "Please, I ask you"
        ],
        "correctAnswerFr": "Apporte-moi",
        "optionsFr": [
          "Prends",
          "Manioc",
          "Apporte-moi",
          "Je te prie"
        ],
        "explain": "\"Indil ma\" = Bring me.",
        "explainFr": "« Indil ma » = Apporte-moi."
      },
      {
        "id": "wo-k2a6-q11",
        "type": "multiple-choice",
        "question": "Do what Maam Ndiaye says: \"Su la neexee, indil ma ñambi bi.\"",
        "questionFr": "Fais ce que dit Maam Ndiaye : « Su la neexee, indil ma ñambi bi. »",
        "correctAnswer": "Bring the yam",
        "options": [
          "Sit down",
          "Come here",
          "Bring water",
          "Bring the yam"
        ],
        "correctAnswerFr": "Apporte l'igname",
        "optionsFr": [
          "Assieds-toi",
          "Viens ici",
          "Apporte de l'eau",
          "Apporte l'igname"
        ],
        "explain": "The elder asks for the cassava.",
        "explainFr": "L'ancien demande le manioc.",
        "act": {
          "scene": "obi",
          "line": "Su la neexee, indil ma ñambi bi.",
          "npc": "elder"
        }
      },
      {
        "id": "wo-k2a6-q12",
        "type": "multiple-choice",
        "question": "You gave the wrong answer. What do you say?",
        "questionFr": "Tu as donné la mauvaise réponse. Que dis-tu ?",
        "correctAnswer": "Juum naa",
        "options": [
          "Juum naa",
          "Daanu na",
          "Duggal",
          "Jëlal"
        ]
      },
      {
        "id": "wo-k2a6-q13",
        "type": "multiple-choice",
        "question": "How do you say \"Come in\" in Wolof?",
        "questionFr": "Comment dit-on « Entre » en wolof ?",
        "correctAnswer": "Duggal",
        "options": [
          "Bismillaay",
          "Toogal fii",
          "Duggal",
          "Gan"
        ],
        "explain": "\"Duggal\" = Come in.",
        "explainFr": "« Duggal » = Entre."
      },
      {
        "id": "wo-k2a6-q14",
        "type": "multiple-choice",
        "question": "Do what Mbaye says: \"Jógal! Feccal!\"",
        "questionFr": "Fais ce que dit Mbaye : « Jógal! Feccal! »",
        "correctAnswer": "Dance",
        "options": [
          "Sit down",
          "Dance",
          "Go left",
          "Go right"
        ],
        "correctAnswerFr": "Danse",
        "optionsFr": [
          "Assieds-toi",
          "Danse",
          "Va à gauche",
          "Va à droite"
        ],
        "explain": "Mbaye plays: dance!",
        "explainFr": "Mbaye joue : danse !",
        "act": {
          "scene": "obi",
          "line": "Jógal! Feccal!",
          "npc": "obinna"
        }
      },
      {
        "id": "wo-k2a6-q15",
        "type": "multiple-choice",
        "question": "What does \"Sabar\" mean?",
        "questionFr": "Que veut dire « Sabar » ?",
        "correctAnswer": "Sabar drum, drum dance",
        "options": [
          "Sabar drum, drum dance",
          "Dance!",
          "Song",
          "Go"
        ],
        "correctAnswerFr": "Tambour sabar, danse",
        "optionsFr": [
          "Tambour sabar, danse",
          "Danse !",
          "Chanson",
          "Va"
        ],
        "explain": "\"Sabar\" = the tall Wolof drum played with a hand and a stick, and the dance party it plays for.",
        "explainFr": "« Sabar » = le grand tambour wolof joué avec une main et une baguette, et la fête dansée qu'il anime."
      },
      {
        "id": "wo-k2a6-q16",
        "type": "multiple-choice",
        "question": "Mbaye beats the sabar and calls \"Nanu fecc!\" What does he want?",
        "questionFr": "Mbaye frappe le sabar et crie « Nanu fecc ! » Que veut-il ?",
        "correctAnswer": "To dance together",
        "options": [
          "To dance together",
          "To eat together",
          "To go to sleep",
          "To be quiet"
        ],
        "correctAnswerFr": "Danser ensemble",
        "optionsFr": [
          "Danser ensemble",
          "Manger ensemble",
          "Aller dormir",
          "Se taire"
        ],
        "explain": "\"Nanu fecc\" = let us dance. Sabar drummers often come from griot (géwël) families who keep the music and the history.",
        "explainFr": "« Nanu fecc » = dansons. Les batteurs de sabar viennent souvent de familles de griots (géwël) qui gardent la musique et l'histoire."
      },
      {
        "id": "wo-k2a6-q17",
        "type": "multiple-choice",
        "question": "You step on Moodu's foot while dancing. What do you say?",
        "questionFr": "Tu marches sur le pied de Moodu en dansant. Que dis-tu ?",
        "correctAnswer": "Baal ma",
        "options": [
          "Baal ma",
          "Dalal ak jàmm",
          "Duggal",
          "Feccal"
        ]
      },
      {
        "id": "wo-k2a6-q18",
        "type": "multiple-choice",
        "question": "What does \"Duggal\" mean?",
        "questionFr": "Que veut dire « Duggal » ?",
        "correctAnswer": "Come in",
        "options": [
          "Guest, visitor",
          "Hospitality",
          "Come in, help yourself",
          "Come in"
        ],
        "correctAnswerFr": "Entre",
        "optionsFr": [
          "Invité, visiteur",
          "Hospitalité",
          "Entre, sers-toi",
          "Entre"
        ],
        "explain": "\"Duggal\" = Come in.",
        "explainFr": "« Duggal » = Entre."
      },
      {
        "id": "wo-k2a6-q19",
        "type": "multiple-choice",
        "question": "How do you say \"Sit here\" in Wolof?",
        "questionFr": "Comment dit-on « Assieds-toi ici » en wolof ?",
        "correctAnswer": "Toogal fii",
        "options": [
          "Teraanga",
          "Duggal",
          "Toogal fii",
          "Gan"
        ],
        "explain": "\"Toogal\" = sit down, \"fii\" = here.",
        "explainFr": "« Toogal » = assieds-toi, « fii » = ici."
      },
      {
        "id": "wo-k2a6-q20",
        "type": "multiple-choice",
        "question": "What does \"Jëlal\" mean?",
        "questionFr": "Que veut dire « Jëlal » ?",
        "correctAnswer": "Take (this)",
        "options": [
          "Take (this)",
          "Cassava",
          "Thank you very much",
          "Please, I ask you"
        ],
        "correctAnswerFr": "Prends",
        "optionsFr": [
          "Prends",
          "Manioc",
          "Merci beaucoup",
          "Je te prie"
        ],
        "explain": "\"Jëlal\" = Take (this).",
        "explainFr": "« Jëlal » = Prends."
      }
    ]
  },
  {
    "id": "wo-k2a-7",
    "stageId": "wolof-stage-2",
    "lessonNumber": 7,
    "type": "vocabulary",
    "title": "Maam Ndiaye's test",
    "titleFr": "L'épreuve de Maam Ndiaye",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k2a7-q1",
        "type": "multiple-choice",
        "question": "Maam's test. You arrive while Maam and two old men sit at the pénc. What do you do?",
        "questionFr": "L'épreuve de Maam. Tu arrives quand Maam et deux vieillards sont assis au pénc. Que fais-tu ?",
        "correctAnswer": "Greet them all, the oldest first",
        "options": [
          "Greet them all, the oldest first",
          "Greet only the youngest",
          "Say nothing and sit",
          "Shout from the street"
        ],
        "correctAnswerFr": "Les saluer tous, le plus âgé en premier",
        "optionsFr": [
          "Les saluer tous, le plus âgé en premier",
          "Saluer seulement le plus jeune",
          "Ne rien dire et s'asseoir",
          "Crier depuis la rue"
        ],
        "explain": "Walk up, greet them all with \"Salaam aleekum\" and shake hands with each one, the oldest first.",
        "explainFr": "Approche, salue-les tous avec « Salaam aleekum » et serre la main de chacun, le plus âgé en premier.",
        "talk": {
          "who": "elder",
          "line": "Dalal ak jàmm, sama doom!",
          "wave": true,
          "reply": "Jërëjëf!"
        }
      },
      {
        "id": "wo-k2a7-m1",
        "type": "multiple-choice",
        "question": "You gave the wrong answer. What do you say?",
        "questionFr": "Tu as donné la mauvaise réponse. Que dis-tu ?",
        "correctAnswer": "Juum naa",
        "options": [
          "Juum naa",
          "Daanu na",
          "Duggal",
          "Jëlal"
        ]
      },
      {
        "id": "wo-k2a7-m2",
        "type": "multiple-choice",
        "question": "How do you say \"Stand up\" in Wolof?",
        "questionFr": "Comment dit-on « Lève-toi » en wolof ?",
        "correctAnswer": "Jógal",
        "options": [
          "Kaay",
          "Jógal",
          "Demal",
          "Woy"
        ],
        "explain": "\"Jógal\" = Stand up.",
        "explainFr": "« Jógal » = Lève-toi."
      },
      {
        "id": "wo-k2a7-m3",
        "type": "multiple-choice",
        "question": "What does \"Baal ma\" mean?",
        "questionFr": "Que veut dire « Baal ma » ?",
        "correctAnswer": "Sorry, forgive me",
        "options": [
          "Sorry, forgive me",
          "It fell",
          "I am hurt",
          "Poor you, what a pity"
        ],
        "correctAnswerFr": "Pardon",
        "optionsFr": [
          "Pardon",
          "Ça est tombé",
          "Je me suis blessé",
          "Le pauvre, quel dommage"
        ],
        "explain": "\"Baal ma\" = Sorry, forgive me.",
        "explainFr": "« Baal ma » = Pardon."
      },
      {
        "id": "wo-k2a7-m4",
        "type": "multiple-choice",
        "question": "What does \"Gan\" mean?",
        "questionFr": "Que veut dire « Gan » ?",
        "correctAnswer": "Guest, visitor",
        "options": [
          "Hospitality",
          "Sit here",
          "Guest, visitor",
          "Come in"
        ],
        "correctAnswerFr": "Invité, visiteur",
        "optionsFr": [
          "Hospitalité",
          "Assieds-toi ici",
          "Invité, visiteur",
          "Entre"
        ],
        "explain": "\"Gan\" = Guest, visitor.",
        "explainFr": "« Gan » = Invité, visiteur."
      },
      {
        "id": "wo-k2a7-m5",
        "type": "multiple-choice",
        "question": "How do you say \"Guest, visitor\" in Wolof?",
        "questionFr": "Comment dit-on « Invité, visiteur » en wolof ?",
        "correctAnswer": "Gan",
        "options": [
          "Toogal fii",
          "Bismillaay",
          "Gan",
          "Duggal"
        ],
        "explain": "\"Gan\" = Guest, visitor.",
        "explainFr": "« Gan » = Invité, visiteur."
      },
      {
        "id": "wo-k2a7-m6",
        "type": "type-answer",
        "question": "Type \"I made a mistake\" in Wolof",
        "questionFr": "Écris « Je me suis trompé » en wolof",
        "correctAnswer": "Juum naa",
        "explain": "\"Juum naa\" = I made a mistake.",
        "explainFr": "« Juum naa » = Je me suis trompé."
      },
      {
        "id": "wo-k2a7-m7",
        "type": "multiple-choice",
        "question": "What does \"Léegi\" mean?",
        "questionFr": "Que veut dire « Léegi » ?",
        "correctAnswer": "Now",
        "options": [
          "Now",
          "Go",
          "Sabar drum, drum dance",
          "Come"
        ],
        "correctAnswerFr": "Maintenant",
        "optionsFr": [
          "Maintenant",
          "Va",
          "Tambour sabar, danse",
          "Viens"
        ],
        "explain": "\"Léegi\" = Now.",
        "explainFr": "« Léegi » = Maintenant."
      },
      {
        "id": "wo-k2a7-m8",
        "type": "multiple-choice",
        "question": "Do what Awa says: \"Indil ndox ngir gan yi.\"",
        "questionFr": "Fais ce que dit Awa : « Indil ndox ngir gan yi. »",
        "correctAnswer": "Bring water",
        "options": [
          "Sit down",
          "Come here",
          "Bring water",
          "Pick up the basket"
        ],
        "correctAnswerFr": "Apporte de l'eau",
        "optionsFr": [
          "Assieds-toi",
          "Viens ici",
          "Apporte de l'eau",
          "Ramasse le panier"
        ],
        "explain": "\"Gan yi\" = the guests (many).",
        "explainFr": "« Gan yi » = les invités.",
        "act": {
          "scene": "obi",
          "line": "Indil ndox ngir gan yi.",
          "npc": "woman"
        }
      },
      {
        "id": "wo-k2a7-m9",
        "type": "multiple-choice",
        "question": "Do what Mbaye says: \"Jógal! Feccal!\"",
        "questionFr": "Fais ce que dit Mbaye : « Jógal! Feccal! »",
        "correctAnswer": "Dance",
        "options": [
          "Sit down",
          "Dance",
          "Go left",
          "Go right"
        ],
        "correctAnswerFr": "Danse",
        "optionsFr": [
          "Assieds-toi",
          "Danse",
          "Va à gauche",
          "Va à droite"
        ],
        "explain": "Mbaye plays: dance!",
        "explainFr": "Mbaye joue : danse !",
        "act": {
          "scene": "obi",
          "line": "Jógal! Feccal!",
          "npc": "obinna"
        }
      },
      {
        "id": "wo-k2a7-m10",
        "type": "multiple-choice",
        "question": "How do you say \"Cassava\" in Wolof?",
        "questionFr": "Comment dit-on « Manioc » en wolof ?",
        "correctAnswer": "Ñambi",
        "options": [
          "Jëlal",
          "Maa ngi lay ñaan",
          "Ñambi",
          "Indil ma"
        ],
        "explain": "\"Ñambi\" = Cassava.",
        "explainFr": "« Ñambi » = Manioc."
      },
      {
        "id": "wo-k2a7-m11",
        "type": "multiple-choice",
        "question": "How do you say \"I am hurt\" in Wolof?",
        "questionFr": "Comment dit-on « Je me suis blessé » en wolof ?",
        "correctAnswer": "Gaañu naa",
        "options": [
          "Ndeysaan",
          "Juum naa",
          "Gaañu naa",
          "Bul jaaxle"
        ],
        "explain": "\"Gaañu naa\" = I am hurt.",
        "explainFr": "« Gaañu naa » = Je me suis blessé."
      },
      {
        "id": "wo-k2a7-m12",
        "type": "multiple-choice",
        "question": "What does \"Toogal fii\" mean?",
        "questionFr": "Que veut dire « Toogal fii » ?",
        "correctAnswer": "Sit here",
        "options": [
          "Come in, help yourself",
          "Come in",
          "Sit here",
          "Hospitality"
        ],
        "correctAnswerFr": "Assieds-toi ici",
        "optionsFr": [
          "Entre, sers-toi",
          "Entre",
          "Assieds-toi ici",
          "Hospitalité"
        ],
        "explain": "\"Toogal\" = sit down, \"fii\" = here.",
        "explainFr": "« Toogal » = assieds-toi, « fii » = ici."
      },
      {
        "id": "wo-k2a7-m13",
        "type": "multiple-choice",
        "question": "How do you say \"Take (this)\" in Wolof?",
        "questionFr": "Comment dit-on « Prends » en wolof ?",
        "correctAnswer": "Jëlal",
        "options": [
          "Jëlal",
          "Ñambi",
          "Indil ma",
          "Jërëjëf lool"
        ],
        "explain": "\"Jëlal\" = Take (this).",
        "explainFr": "« Jëlal » = Prends."
      },
      {
        "id": "wo-k2a7-m14",
        "type": "multiple-choice",
        "question": "What does \"Jërëjëf lool\" mean?",
        "questionFr": "Que veut dire « Jërëjëf lool » ?",
        "correctAnswer": "Thank you very much",
        "options": [
          "Bring me",
          "Please, I ask you",
          "Cassava",
          "Thank you very much"
        ],
        "correctAnswerFr": "Merci beaucoup",
        "optionsFr": [
          "Apporte-moi",
          "Je te prie",
          "Manioc",
          "Merci beaucoup"
        ],
        "explain": "\"Jërëjëf lool\" = Thank you very much.",
        "explainFr": "« Jërëjëf lool » = Merci beaucoup."
      },
      {
        "id": "wo-k2a7-m15",
        "type": "multiple-choice",
        "question": "Mbaye beats the sabar and calls \"Nanu fecc!\" What does he want?",
        "questionFr": "Mbaye frappe le sabar et crie « Nanu fecc ! » Que veut-il ?",
        "correctAnswer": "To dance together",
        "options": [
          "To dance together",
          "To eat together",
          "To go to sleep",
          "To be quiet"
        ],
        "correctAnswerFr": "Danser ensemble",
        "optionsFr": [
          "Danser ensemble",
          "Manger ensemble",
          "Aller dormir",
          "Se taire"
        ],
        "explain": "\"Nanu fecc\" = let us dance. Sabar drummers often come from griot (géwël) families who keep the music and the history.",
        "explainFr": "« Nanu fecc » = dansons. Les batteurs de sabar viennent souvent de familles de griots (géwël) qui gardent la musique et l'histoire."
      },
      {
        "id": "wo-k2a7-m16",
        "type": "multiple-choice",
        "question": "What does \"Duggal\" mean?",
        "questionFr": "Que veut dire « Duggal » ?",
        "correctAnswer": "Come in",
        "options": [
          "Guest, visitor",
          "Hospitality",
          "Come in, help yourself",
          "Come in"
        ],
        "correctAnswerFr": "Entre",
        "optionsFr": [
          "Invité, visiteur",
          "Hospitalité",
          "Entre, sers-toi",
          "Entre"
        ],
        "explain": "\"Duggal\" = Come in.",
        "explainFr": "« Duggal » = Entre."
      },
      {
        "id": "wo-k2a7-m17",
        "type": "multiple-choice",
        "question": "How do you say \"It's nothing, no problem\" in Wolof?",
        "questionFr": "Comment dit-on « Ce n'est rien, pas de problème » en wolof ?",
        "correctAnswer": "Amul solo",
        "options": [
          "Indil ma",
          "Maa ngi lay ñaan",
          "Ñambi",
          "Amul solo"
        ],
        "explain": "\"Amul solo\" = It's nothing, no problem.",
        "explainFr": "« Amul solo » = Ce n'est rien, pas de problème."
      },
      {
        "id": "wo-k2a7-m18",
        "type": "multiple-choice",
        "question": "What does \"Feccal\" mean?",
        "questionFr": "Que veut dire « Feccal » ?",
        "correctAnswer": "Dance!",
        "options": [
          "Dance!",
          "Go",
          "Stand up",
          "Song"
        ],
        "correctAnswerFr": "Danse !",
        "optionsFr": [
          "Danse !",
          "Va",
          "Lève-toi",
          "Chanson"
        ],
        "explain": "\"Fecc\" = dance; \"feccal!\" = dance! \"Nanu fecc\" = let us dance.",
        "explainFr": "« Fecc » = danser ; « feccal ! » = danse ! « Nanu fecc » = dansons."
      },
      {
        "id": "wo-k2a7-q20",
        "type": "multiple-choice",
        "question": "Maam Ndiaye: \"Doom ju baax nga!\" What are you?",
        "questionFr": "Maam Ndiaye : « Doom ju baax nga ! » Que es-tu ?",
        "correctAnswer": "A good child",
        "options": [
          "A good child",
          "A hungry child",
          "A late child",
          "A lost child"
        ],
        "correctAnswerFr": "Un bon enfant",
        "optionsFr": [
          "Un bon enfant",
          "Un enfant affamé",
          "Un enfant en retard",
          "Un enfant perdu"
        ],
        "explain": "\"Doom ju baax\" = a good child: your title for this stage!",
        "explainFr": "« Doom ju baax » = un bon enfant : ton titre !",
        "talk": {
          "who": "elder",
          "line": "Baax na! Doom ju baax nga!",
          "wave": true
        }
      }
    ]
  },
  {
    "id": "wo-k2b-1",
    "stageId": "wolof-stage-2",
    "stage": 2,
    "section": 2,
    "lessonNumber": 1,
    "type": "vocabulary",
    "title": "Kan? Lan? Who and what",
    "titleFr": "Kan ? Lan ? Qui et quoi",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k2b1-q1",
        "type": "multiple-choice",
        "question": "Someone calls at the door. Awa asks \"Kan la?\" What does she want to know?",
        "questionFr": "Quelqu'un appelle à la porte. Awa demande « Kan la ? » Que veut-elle savoir ?",
        "correctAnswer": "Who it is",
        "options": [
          "Who it is",
          "What time it is",
          "Where it is",
          "How much it is"
        ],
        "correctAnswerFr": "Qui c'est",
        "optionsFr": [
          "Qui c'est",
          "Quelle heure il est",
          "Où c'est",
          "Combien ça coûte"
        ],
        "talk": {
          "who": "ada",
          "line": "Kan la?",
          "reply": "Man la!"
        }
      },
      {
        "id": "wo-k2b1-q2",
        "type": "multiple-choice",
        "question": "What does \"Kan?\" mean?",
        "questionFr": "Que veut dire « Kan? » ?",
        "correctAnswer": "Who?",
        "options": [
          "What?",
          "Who is it?",
          "Who?",
          "This"
        ],
        "correctAnswerFr": "Qui ?",
        "optionsFr": [
          "Quoi ?",
          "Qui est-ce ?",
          "Qui ?",
          "Ceci"
        ],
        "explain": "\"Kan?\" = Who?",
        "explainFr": "« Kan? » = Qui ?"
      },
      {
        "id": "wo-k2b1-q3",
        "type": "multiple-choice",
        "question": "What does \"Lan?\" mean?",
        "questionFr": "Que veut dire « Lan? » ?",
        "correctAnswer": "What?",
        "options": [
          "Who?",
          "What?",
          "Who is it?",
          "What is this?"
        ],
        "correctAnswerFr": "Quoi ?",
        "optionsFr": [
          "Qui ?",
          "Quoi ?",
          "Qui est-ce ?",
          "Qu'est-ce que c'est ?"
        ],
        "explain": "\"Lan?\" = What?",
        "explainFr": "« Lan? » = Quoi ?"
      },
      {
        "id": "wo-k2b1-q4",
        "type": "multiple-choice",
        "question": "What does \"Lii lan la?\" mean?",
        "questionFr": "Que veut dire « Lii lan la? » ?",
        "correctAnswer": "What is this?",
        "options": [
          "What is this?",
          "Who?",
          "What?",
          "This"
        ],
        "correctAnswerFr": "Qu'est-ce que c'est ?",
        "optionsFr": [
          "Qu'est-ce que c'est ?",
          "Qui ?",
          "Quoi ?",
          "Ceci"
        ],
        "explain": "\"Lii\" = this (thing), \"lan la\" = is what.",
        "explainFr": "« Lii » = ceci, « lan la » = c'est quoi."
      },
      {
        "id": "wo-k2b1-q5",
        "type": "multiple-choice",
        "question": "Moodu holds up a strange fruit: \"Lii lan la?\" What does he ask?",
        "questionFr": "Moodu montre un fruit étrange : « Lii lan la ? » Que demande-t-il ?",
        "correctAnswer": "What is this?",
        "options": [
          "What is this?",
          "Who is this?",
          "Where is it?",
          "Why?"
        ],
        "correctAnswerFr": "Qu'est-ce que c'est ?",
        "optionsFr": [
          "Qu'est-ce que c'est ?",
          "Qui est-ce ?",
          "Où est-ce ?",
          "Pourquoi ?"
        ],
        "talk": {
          "who": "ugo",
          "line": "Lii lan la?"
        }
      },
      {
        "id": "wo-k2b1-q6",
        "type": "multiple-choice",
        "question": "What does \"Kan la?\" mean?",
        "questionFr": "Que veut dire « Kan la? » ?",
        "correctAnswer": "Who is it?",
        "options": [
          "Who?",
          "It is true, that is right",
          "Who is it?",
          "What?"
        ],
        "correctAnswerFr": "Qui est-ce ?",
        "optionsFr": [
          "Qui ?",
          "C'est vrai",
          "Qui est-ce ?",
          "Quoi ?"
        ],
        "explain": "\"Kan la?\" = Who is it?",
        "explainFr": "« Kan la? » = Qui est-ce ?"
      },
      {
        "id": "wo-k2b1-q7",
        "type": "multiple-choice",
        "question": "What does \"Lii\" mean?",
        "questionFr": "Que veut dire « Lii » ?",
        "correctAnswer": "This",
        "options": [
          "What is this?",
          "What?",
          "This",
          "It is true, that is right"
        ],
        "correctAnswerFr": "Ceci",
        "optionsFr": [
          "Qu'est-ce que c'est ?",
          "Quoi ?",
          "Ceci",
          "C'est vrai"
        ],
        "explain": "\"Lii\" = This.",
        "explainFr": "« Lii » = Ceci."
      },
      {
        "id": "wo-k2b1-q8",
        "type": "multiple-choice",
        "question": "What does \"Dëgg la\" mean?",
        "questionFr": "Que veut dire « Dëgg la » ?",
        "correctAnswer": "It is true, that is right",
        "options": [
          "What is this?",
          "It is true, that is right",
          "Who is it?",
          "This"
        ],
        "correctAnswerFr": "C'est vrai",
        "optionsFr": [
          "Qu'est-ce que c'est ?",
          "C'est vrai",
          "Qui est-ce ?",
          "Ceci"
        ],
        "explain": "\"Dëgg la\" = It is true, that is right.",
        "explainFr": "« Dëgg la » = C'est vrai."
      },
      {
        "id": "wo-k2b1-q9",
        "type": "multiple-choice",
        "question": "Awa: \"Kii Maam Ndiaye la?\" You agree. What do you say?",
        "questionFr": "Awa : « Kii Maam Ndiaye la ? » Tu es d'accord. Que dis-tu ?",
        "correctAnswer": "Waaw, dëgg la",
        "options": [
          "Waaw, dëgg la",
          "Déedéet",
          "Baal ma",
          "Jëlal"
        ],
        "explain": "\"Kii\" = this (person); \"dëgg la\" = it is true.",
        "explainFr": "« Kii » = celui-ci ; « dëgg la » = c'est vrai."
      },
      {
        "id": "wo-k2b1-q10",
        "type": "multiple-choice",
        "question": "How do you say \"Who?\" in Wolof?",
        "questionFr": "Comment dit-on « Qui ? » en wolof ?",
        "correctAnswer": "Kan?",
        "options": [
          "Lii lan la?",
          "Kan la?",
          "Kan?",
          "Lan?"
        ],
        "explain": "\"Kan?\" = Who?",
        "explainFr": "« Kan? » = Qui ?"
      },
      {
        "id": "wo-k2b1-q11",
        "type": "type-answer",
        "question": "Type \"Who?\" in Wolof",
        "questionFr": "Écris « Qui ? » en wolof",
        "correctAnswer": "Kan",
        "explain": "\"Kan?\" = Who?",
        "explainFr": "« Kan? » = Qui ?"
      },
      {
        "id": "wo-k2b1-q12",
        "type": "multiple-choice",
        "question": "How do you say \"Who is it?\" in Wolof?",
        "questionFr": "Comment dit-on « Qui est-ce ? » en wolof ?",
        "correctAnswer": "Kan la?",
        "options": [
          "Lan?",
          "Kan la?",
          "Dëgg la",
          "Kan?"
        ],
        "explain": "\"Kan la?\" = Who is it?",
        "explainFr": "« Kan la? » = Qui est-ce ?"
      },
      {
        "id": "wo-k2b1-q13",
        "type": "multiple-choice",
        "question": "Do what Maam Ndiaye says: \"Su la neexee, may ma kaas bii.\"",
        "questionFr": "Fais ce que dit Maam Ndiaye : « Su la neexee, may ma kaas bii. »",
        "correctAnswer": "Bring water",
        "options": [
          "Sit down",
          "Come here",
          "Bring water",
          "Pick up the basket"
        ],
        "correctAnswerFr": "Apporte de l'eau",
        "optionsFr": [
          "Assieds-toi",
          "Viens ici",
          "Apporte de l'eau",
          "Ramasse le panier"
        ],
        "explain": "\"Kaas bii\" = this glass.",
        "explainFr": "« Kaas bii » = ce verre.",
        "act": {
          "scene": "obi",
          "line": "Su la neexee, may ma kaas bii.",
          "npc": "elder"
        }
      },
      {
        "id": "wo-k2b1-q14",
        "type": "multiple-choice",
        "question": "How do you say \"What is this?\" in Wolof?",
        "questionFr": "Comment dit-on « Qu'est-ce que c'est ? » en wolof ?",
        "correctAnswer": "Lii lan la?",
        "options": [
          "Lii",
          "Kan?",
          "Lii lan la?",
          "Dëgg la"
        ],
        "explain": "\"Lii\" = this (thing), \"lan la\" = is what.",
        "explainFr": "« Lii » = ceci, « lan la » = c'est quoi."
      },
      {
        "id": "wo-k2b1-q15",
        "type": "type-answer",
        "question": "Type \"What?\" in Wolof",
        "questionFr": "Écris « Quoi ? » en wolof",
        "correctAnswer": "Lan",
        "explain": "\"Lan?\" = What?",
        "explainFr": "« Lan? » = Quoi ?"
      },
      {
        "id": "wo-k2b1-q16",
        "type": "multiple-choice",
        "question": "How do you say \"This\" in Wolof?",
        "questionFr": "Comment dit-on « Ceci » en wolof ?",
        "correctAnswer": "Lii",
        "options": [
          "Kan la?",
          "Kan?",
          "Lan?",
          "Lii"
        ],
        "explain": "\"Lii\" = This.",
        "explainFr": "« Lii » = Ceci."
      },
      {
        "id": "wo-k2b1-q17",
        "type": "multiple-choice",
        "question": "Which word asks \"who?\"",
        "questionFr": "Quel mot demande « qui ? »",
        "correctAnswer": "Kan",
        "options": [
          "Kan",
          "Lan",
          "Fan",
          "Ñaata"
        ]
      },
      {
        "id": "wo-k2b1-q18",
        "type": "multiple-choice",
        "question": "How do you say \"It is true, that is right\" in Wolof?",
        "questionFr": "Comment dit-on « C'est vrai » en wolof ?",
        "correctAnswer": "Dëgg la",
        "options": [
          "Kan?",
          "Lii lan la?",
          "Dëgg la",
          "Lan?"
        ],
        "explain": "\"Dëgg la\" = It is true, that is right.",
        "explainFr": "« Dëgg la » = C'est vrai."
      },
      {
        "id": "wo-k2b1-q19",
        "type": "multiple-choice",
        "question": "How do you say \"What?\" in Wolof?",
        "questionFr": "Comment dit-on « Quoi ? » en wolof ?",
        "correctAnswer": "Lan?",
        "options": [
          "Lii",
          "Kan?",
          "Dëgg la",
          "Lan?"
        ],
        "explain": "\"Lan?\" = What?",
        "explainFr": "« Lan? » = Quoi ?"
      },
      {
        "id": "wo-k2b1-q20",
        "type": "type-answer",
        "question": "Type \"What is this?\" in Wolof",
        "questionFr": "Écris « Qu'est-ce que c'est ? » en wolof",
        "correctAnswer": "Lii lan la",
        "explain": "\"Lii\" = this (thing), \"lan la\" = is what.",
        "explainFr": "« Lii » = ceci, « lan la » = c'est quoi."
      }
    ]
  },
  {
    "id": "wo-k2b-2",
    "stageId": "wolof-stage-2",
    "stage": 2,
    "section": 2,
    "lessonNumber": 2,
    "type": "vocabulary",
    "title": "Fan? Where, near and far",
    "titleFr": "Fan ? Où, près et loin",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k2b2-q1",
        "type": "multiple-choice",
        "question": "Moodu meets you in the street: \"Fan nga jëm?\" What does he ask?",
        "questionFr": "Moodu te croise dans la rue : « Fan nga jëm ? » Que demande-t-il ?",
        "correctAnswer": "Where are you going?",
        "options": [
          "Where are you going?",
          "Where is the market?",
          "Who are you?",
          "How are you?"
        ],
        "correctAnswerFr": "Où vas-tu ?",
        "optionsFr": [
          "Où vas-tu ?",
          "Où est le marché ?",
          "Qui es-tu ?",
          "Comment vas-tu ?"
        ],
        "talk": {
          "who": "ugo",
          "line": "Fan nga jëm?",
          "reply": "Maa ngi dem kër!"
        }
      },
      {
        "id": "wo-k2b2-q2",
        "type": "multiple-choice",
        "question": "What does \"Fan?\" mean?",
        "questionFr": "Que veut dire « Fan? » ?",
        "correctAnswer": "Where?",
        "options": [
          "Near, close by",
          "Where?",
          "Far",
          "Where are you going?"
        ],
        "correctAnswerFr": "Où ?",
        "optionsFr": [
          "Tout près",
          "Où ?",
          "Loin",
          "Où vas-tu ?"
        ],
        "explain": "\"Fan?\" = Where?",
        "explainFr": "« Fan? » = Où ?"
      },
      {
        "id": "wo-k2b2-q3",
        "type": "multiple-choice",
        "question": "What does \"Fan la nekk?\" mean?",
        "questionFr": "Que veut dire « Fan la nekk? » ?",
        "correctAnswer": "Where is it?",
        "options": [
          "Far",
          "Where is it?",
          "Where?",
          "Where are you going?"
        ],
        "correctAnswerFr": "Où est-ce ?",
        "optionsFr": [
          "Loin",
          "Où est-ce ?",
          "Où ?",
          "Où vas-tu ?"
        ],
        "explain": "\"Nekk\" = be (somewhere).",
        "explainFr": "« Nekk » = être (quelque part)."
      },
      {
        "id": "wo-k2b2-q4",
        "type": "multiple-choice",
        "question": "Show Moodu the way. Tap the road.",
        "questionFr": "Montre le chemin à Moodu. Touche la route.",
        "correctAnswer": "Go right",
        "options": [
          "Go right",
          "Go left",
          "Go straight on",
          "Turn back"
        ],
        "correctAnswerFr": "Va à droite",
        "optionsFr": [
          "Va à droite",
          "Va à gauche",
          "Va tout droit",
          "Fais demi-tour"
        ],
        "explain": "\"Lekkool bi ngi ci ndeyjoor\" = the school is on the right. \"Fa\" = there.",
        "explainFr": "« Lekkool bi ngi ci ndeyjoor » = l'école est à droite. « Fa » = là-bas.",
        "place": {
          "kind": "road",
          "line": "Lekkool bi ngi ci ndeyjoor. Demal fa!"
        }
      },
      {
        "id": "wo-k2b2-q5",
        "type": "multiple-choice",
        "question": "What does \"Fan nga jëm?\" mean?",
        "questionFr": "Que veut dire « Fan nga jëm? » ?",
        "correctAnswer": "Where are you going?",
        "options": [
          "Near, close by",
          "Where?",
          "Where are you going?",
          "Where is it?"
        ],
        "correctAnswerFr": "Où vas-tu ?",
        "optionsFr": [
          "Tout près",
          "Où ?",
          "Où vas-tu ?",
          "Où est-ce ?"
        ],
        "explain": "\"Jëm\" = be heading to.",
        "explainFr": "« Jëm » = se diriger vers."
      },
      {
        "id": "wo-k2b2-q6",
        "type": "multiple-choice",
        "question": "What does \"Maa ngi dem kër\" mean?",
        "questionFr": "Que veut dire « Maa ngi dem kër » ?",
        "correctAnswer": "I am going home",
        "options": [
          "Where is it?",
          "Where?",
          "Where are you going?",
          "I am going home"
        ],
        "correctAnswerFr": "Je rentre à la maison",
        "optionsFr": [
          "Où est-ce ?",
          "Où ?",
          "Où vas-tu ?",
          "Je rentre à la maison"
        ],
        "explain": "\"Maa ngi dem kër\" = I am going home.",
        "explainFr": "« Maa ngi dem kër » = Je rentre à la maison."
      },
      {
        "id": "wo-k2b2-q7",
        "type": "multiple-choice",
        "question": "Show Moodu the way. Tap the road.",
        "questionFr": "Montre le chemin à Moodu. Touche la route.",
        "correctAnswer": "Go straight on",
        "options": [
          "Go right",
          "Go left",
          "Go straight on",
          "Turn back"
        ],
        "correctAnswerFr": "Va tout droit",
        "optionsFr": [
          "Va à droite",
          "Va à gauche",
          "Va tout droit",
          "Fais demi-tour"
        ],
        "explain": "The market: go straight on.",
        "explainFr": "Le marché : va tout droit.",
        "place": {
          "kind": "road",
          "line": "Marse bi? Jubal!"
        }
      },
      {
        "id": "wo-k2b2-q8",
        "type": "multiple-choice",
        "question": "What does \"Jege\" mean?",
        "questionFr": "Que veut dire « Jege » ?",
        "correctAnswer": "Near, close by",
        "options": [
          "Where is it?",
          "Where?",
          "Near, close by",
          "Far"
        ],
        "correctAnswerFr": "Tout près",
        "optionsFr": [
          "Où est-ce ?",
          "Où ?",
          "Tout près",
          "Loin"
        ],
        "explain": "\"Jege\" = Near, close by.",
        "explainFr": "« Jege » = Tout près."
      },
      {
        "id": "wo-k2b2-q9",
        "type": "multiple-choice",
        "question": "What does \"Sore\" mean?",
        "questionFr": "Que veut dire « Sore » ?",
        "correctAnswer": "Far",
        "options": [
          "Near, close by",
          "Where are you going?",
          "Where?",
          "Far"
        ],
        "correctAnswerFr": "Loin",
        "optionsFr": [
          "Tout près",
          "Où vas-tu ?",
          "Où ?",
          "Loin"
        ],
        "explain": "\"Sore\" = Far.",
        "explainFr": "« Sore » = Loin."
      },
      {
        "id": "wo-k2b2-q10",
        "type": "multiple-choice",
        "question": "Show Moodu the way. Tap the road.",
        "questionFr": "Montre le chemin à Moodu. Touche la route.",
        "correctAnswer": "Go left",
        "options": [
          "Go right",
          "Go left",
          "Go straight on",
          "Turn back"
        ],
        "correctAnswerFr": "Va à gauche",
        "optionsFr": [
          "Va à droite",
          "Va à gauche",
          "Va tout droit",
          "Fais demi-tour"
        ],
        "explain": "\"Sa kër\" = your home: on the left.",
        "explainFr": "« Sa kër » = ta maison : à gauche.",
        "place": {
          "kind": "road",
          "line": "Sa kër ngi ci càmmooñ."
        }
      },
      {
        "id": "wo-k2b2-q11",
        "type": "multiple-choice",
        "question": "How do you say \"Where are you going?\" in Wolof?",
        "questionFr": "Comment dit-on « Où vas-tu ? » en wolof ?",
        "correctAnswer": "Fan nga jëm?",
        "options": [
          "Maa ngi dem kër",
          "Fan?",
          "Sore",
          "Fan nga jëm?"
        ],
        "explain": "\"Jëm\" = be heading to.",
        "explainFr": "« Jëm » = se diriger vers."
      },
      {
        "id": "wo-k2b2-q12",
        "type": "type-answer",
        "question": "Type \"Where is it?\" in Wolof",
        "questionFr": "Écris « Où est-ce ? » en wolof",
        "correctAnswer": "Fan la nekk",
        "explain": "\"Nekk\" = be (somewhere).",
        "explainFr": "« Nekk » = être (quelque part)."
      },
      {
        "id": "wo-k2b2-q13",
        "type": "multiple-choice",
        "question": "Is the market near? Awa: \"Déedéet, sore na.\" What does she mean?",
        "questionFr": "Le marché est-il près ? Awa : « Déedéet, sore na. » Que veut-elle dire ?",
        "correctAnswer": "No, it is far",
        "options": [
          "No, it is far",
          "Yes, it is near",
          "It is closed",
          "It is new"
        ],
        "correctAnswerFr": "Non, c'est loin",
        "optionsFr": [
          "Non, c'est loin",
          "Oui, c'est près",
          "C'est fermé",
          "C'est nouveau"
        ]
      },
      {
        "id": "wo-k2b2-q14",
        "type": "multiple-choice",
        "question": "How do you say \"Far\" in Wolof?",
        "questionFr": "Comment dit-on « Loin » en wolof ?",
        "correctAnswer": "Sore",
        "options": [
          "Fan la nekk?",
          "Jege",
          "Sore",
          "Fan?"
        ],
        "explain": "\"Sore\" = Far.",
        "explainFr": "« Sore » = Loin."
      },
      {
        "id": "wo-k2b2-q15",
        "type": "type-answer",
        "question": "Type \"Where?\" in Wolof",
        "questionFr": "Écris « Où ? » en wolof",
        "correctAnswer": "Fan",
        "explain": "\"Fan?\" = Where?",
        "explainFr": "« Fan? » = Où ?"
      },
      {
        "id": "wo-k2b2-q16",
        "type": "multiple-choice",
        "question": "Show Moodu the way. Tap the road.",
        "questionFr": "Montre le chemin à Moodu. Touche la route.",
        "correctAnswer": "Turn back",
        "options": [
          "Go right",
          "Go left",
          "Go straight on",
          "Turn back"
        ],
        "correctAnswerFr": "Fais demi-tour",
        "optionsFr": [
          "Va à droite",
          "Va à gauche",
          "Va tout droit",
          "Fais demi-tour"
        ],
        "explain": "\"Danga réer\" = you are lost: go back.",
        "explainFr": "« Danga réer » = tu es perdu : fais demi-tour.",
        "place": {
          "kind": "road",
          "line": "Danga réer! Dellul!"
        }
      },
      {
        "id": "wo-k2b2-q17",
        "type": "multiple-choice",
        "question": "How do you say \"Where?\" in Wolof?",
        "questionFr": "Comment dit-on « Où ? » en wolof ?",
        "correctAnswer": "Fan?",
        "options": [
          "Fan nga jëm?",
          "Sore",
          "Fan la nekk?",
          "Fan?"
        ],
        "explain": "\"Fan?\" = Where?",
        "explainFr": "« Fan? » = Où ?"
      },
      {
        "id": "wo-k2b2-q18",
        "type": "multiple-choice",
        "question": "How do you say \"I am going home\" in Wolof?",
        "questionFr": "Comment dit-on « Je rentre à la maison » en wolof ?",
        "correctAnswer": "Maa ngi dem kër",
        "options": [
          "Sore",
          "Fan la nekk?",
          "Jege",
          "Maa ngi dem kër"
        ],
        "explain": "\"Maa ngi dem kër\" = I am going home.",
        "explainFr": "« Maa ngi dem kër » = Je rentre à la maison."
      },
      {
        "id": "wo-k2b2-q19",
        "type": "multiple-choice",
        "question": "How do you say \"Where is it?\" in Wolof?",
        "questionFr": "Comment dit-on « Où est-ce ? » en wolof ?",
        "correctAnswer": "Fan la nekk?",
        "options": [
          "Fan la nekk?",
          "Jege",
          "Sore",
          "Fan nga jëm?"
        ],
        "explain": "\"Nekk\" = be (somewhere).",
        "explainFr": "« Nekk » = être (quelque part)."
      },
      {
        "id": "wo-k2b2-q20",
        "type": "multiple-choice",
        "question": "How do you say \"Near, close by\" in Wolof?",
        "questionFr": "Comment dit-on « Tout près » en wolof ?",
        "correctAnswer": "Jege",
        "options": [
          "Fan la nekk?",
          "Jege",
          "Fan nga jëm?",
          "Maa ngi dem kër"
        ],
        "explain": "\"Jege\" = Near, close by.",
        "explainFr": "« Jege » = Tout près."
      }
    ]
  },
  {
    "id": "wo-k2b-3",
    "stageId": "wolof-stage-2",
    "stage": 2,
    "section": 2,
    "lessonNumber": 3,
    "type": "vocabulary",
    "title": "Ñaata? Counting cassava at Maam's",
    "titleFr": "Ñaata ? Compter le manioc chez Maam",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k2b3-q1",
        "type": "multiple-choice",
        "question": "What does \"Ñaata?\" mean?",
        "questionFr": "Que veut dire « Ñaata? » ?",
        "correctAnswer": "How many?",
        "options": [
          "Two",
          "How many?",
          "Three",
          "Five"
        ],
        "correctAnswerFr": "Combien ?",
        "optionsFr": [
          "Deux",
          "Combien ?",
          "Trois",
          "Cinq"
        ],
        "explain": "\"Ñaata?\" = How many?",
        "explainFr": "« Ñaata? » = Combien ?"
      },
      {
        "id": "wo-k2b3-q2",
        "type": "multiple-choice",
        "question": "Maam Ndiaye asks: \"May ma benn ñambi.\" Give the right number.",
        "questionFr": "Maam Ndiaye demande : « May ma benn ñambi. » Donne le bon nombre.",
        "correctAnswer": "1",
        "options": [
          "1",
          "2",
          "3",
          "4"
        ],
        "explain": "\"Benn\" = one: benn ñambi = one cassava. The number comes BEFORE the thing.",
        "explainFr": "« Benn » = un : benn ñambi = un manioc. Le nombre vient AVANT la chose.",
        "act": {
          "scene": "obi",
          "line": "May ma benn ñambi.",
          "npc": "elder",
          "count": "yam"
        }
      },
      {
        "id": "wo-k2b3-q3",
        "type": "multiple-choice",
        "question": "What does \"Benn\" mean?",
        "questionFr": "Que veut dire « Benn » ?",
        "correctAnswer": "One",
        "options": [
          "Five",
          "How many?",
          "One",
          "Three"
        ],
        "correctAnswerFr": "Un",
        "optionsFr": [
          "Cinq",
          "Combien ?",
          "Un",
          "Trois"
        ],
        "explain": "\"Benn ñambi\" = one cassava. In Wolof the number comes BEFORE the thing.",
        "explainFr": "« Benn ñambi » = un manioc. En wolof, le nombre vient AVANT la chose."
      },
      {
        "id": "wo-k2b3-q4",
        "type": "multiple-choice",
        "question": "What does \"Ñaar\" mean?",
        "questionFr": "Que veut dire « Ñaar » ?",
        "correctAnswer": "Two",
        "options": [
          "One",
          "Five",
          "How many?",
          "Two"
        ],
        "correctAnswerFr": "Deux",
        "optionsFr": [
          "Un",
          "Cinq",
          "Combien ?",
          "Deux"
        ],
        "explain": "\"Ñaari ñambi\" = two cassavas: from two up, the number takes -i before the thing.",
        "explainFr": "« Ñaari ñambi » = deux maniocs : à partir de deux, le nombre prend -i devant la chose."
      },
      {
        "id": "wo-k2b3-q5",
        "type": "multiple-choice",
        "question": "Awa asks: \"Indil ma ñaari ñambi.\" Give the right number.",
        "questionFr": "Awa demande : « Indil ma ñaari ñambi. » Donne le bon nombre.",
        "correctAnswer": "2",
        "options": [
          "1",
          "2",
          "3",
          "4"
        ],
        "explain": "Ñaari ñambi = two cassavas (ñaar + -i).",
        "explainFr": "Ñaari ñambi = deux maniocs (ñaar + -i).",
        "act": {
          "scene": "obi",
          "line": "Indil ma ñaari ñambi.",
          "npc": "woman",
          "count": "yam"
        }
      },
      {
        "id": "wo-k2b3-q6",
        "type": "multiple-choice",
        "question": "What does \"Ñett\" mean?",
        "questionFr": "Que veut dire « Ñett » ?",
        "correctAnswer": "Three",
        "options": [
          "How many?",
          "Five",
          "Three",
          "Two"
        ],
        "correctAnswerFr": "Trois",
        "optionsFr": [
          "Combien ?",
          "Cinq",
          "Trois",
          "Deux"
        ],
        "explain": "\"Ñett\" = Three.",
        "explainFr": "« Ñett » = Trois."
      },
      {
        "id": "wo-k2b3-q7",
        "type": "multiple-choice",
        "question": "What does \"Ñeent\" mean?",
        "questionFr": "Que veut dire « Ñeent » ?",
        "correctAnswer": "Four",
        "options": [
          "Five",
          "Four",
          "How many?",
          "Two"
        ],
        "correctAnswerFr": "Quatre",
        "optionsFr": [
          "Cinq",
          "Quatre",
          "Combien ?",
          "Deux"
        ],
        "explain": "\"Ñeent\" = Four.",
        "explainFr": "« Ñeent » = Quatre."
      },
      {
        "id": "wo-k2b3-q8",
        "type": "multiple-choice",
        "question": "Moodu asks: \"Ñetti ñambi, su la neexee.\" Give the right number.",
        "questionFr": "Moodu demande : « Ñetti ñambi, su la neexee. » Donne le bon nombre.",
        "correctAnswer": "3",
        "options": [
          "2",
          "3",
          "4",
          "5"
        ],
        "explain": "Ñetti ñambi = three cassavas.",
        "explainFr": "Ñetti ñambi = trois maniocs.",
        "act": {
          "scene": "obi",
          "line": "Ñetti ñambi, su la neexee.",
          "npc": "ugo",
          "count": "yam"
        }
      },
      {
        "id": "wo-k2b3-q9",
        "type": "multiple-choice",
        "question": "What does \"Juróom\" mean?",
        "questionFr": "Que veut dire « Juróom » ?",
        "correctAnswer": "Five",
        "options": [
          "Four",
          "Five",
          "One",
          "Three"
        ],
        "correctAnswerFr": "Cinq",
        "optionsFr": [
          "Quatre",
          "Cinq",
          "Un",
          "Trois"
        ],
        "explain": "\"Juróom\" = Five.",
        "explainFr": "« Juróom » = Cinq."
      },
      {
        "id": "wo-k2b3-q10",
        "type": "multiple-choice",
        "question": "How do you say \"How many?\" in Wolof?",
        "questionFr": "Comment dit-on « Combien ? » en wolof ?",
        "correctAnswer": "Ñaata?",
        "options": [
          "Benn",
          "Ñeent",
          "Ñaar",
          "Ñaata?"
        ],
        "explain": "\"Ñaata?\" = How many?",
        "explainFr": "« Ñaata? » = Combien ?"
      },
      {
        "id": "wo-k2b3-q11",
        "type": "multiple-choice",
        "question": "Maam asks \"Ñaata ñambi nga am?\" What does he want to know?",
        "questionFr": "Maam demande « Ñaata ñambi nga am ? » Que veut-il savoir ?",
        "correctAnswer": "How many cassavas you have",
        "options": [
          "How many cassavas you have",
          "Where the cassavas are",
          "Who cooked the cassavas",
          "If the cassavas are good"
        ],
        "correctAnswerFr": "Combien de maniocs tu as",
        "optionsFr": [
          "Combien de maniocs tu as",
          "Où sont les maniocs",
          "Qui a cuit les maniocs",
          "Si les maniocs sont bons"
        ],
        "explain": "\"Ñaata\" = how many, \"nga am\" = you have.",
        "explainFr": "« Ñaata » = combien, « nga am » = tu as."
      },
      {
        "id": "wo-k2b3-q12",
        "type": "multiple-choice",
        "question": "How do you say \"Three\" in Wolof?",
        "questionFr": "Comment dit-on « Trois » en wolof ?",
        "correctAnswer": "Ñett",
        "options": [
          "Ñett",
          "Juróom",
          "Ñaata?",
          "Ñeent"
        ],
        "explain": "\"Ñett\" = Three.",
        "explainFr": "« Ñett » = Trois."
      },
      {
        "id": "wo-k2b3-q13",
        "type": "multiple-choice",
        "question": "How do you say \"Five\" in Wolof?",
        "questionFr": "Comment dit-on « Cinq » en wolof ?",
        "correctAnswer": "Juróom",
        "options": [
          "Juróom",
          "Ñaata?",
          "Ñett",
          "Ñeent"
        ],
        "explain": "\"Juróom\" = Five.",
        "explainFr": "« Juróom » = Cinq."
      },
      {
        "id": "wo-k2b3-q14",
        "type": "multiple-choice",
        "question": "Maam Ndiaye asks: \"Bëgg naa ñeenti ñambi.\" Give the right number.",
        "questionFr": "Maam Ndiaye demande : « Bëgg naa ñeenti ñambi. » Donne le bon nombre.",
        "correctAnswer": "4",
        "options": [
          "3",
          "4",
          "5",
          "6"
        ],
        "explain": "\"Bëgg naa\" = I want. Ñeenti ñambi = four cassavas.",
        "explainFr": "« Bëgg naa » = je veux. Ñeenti ñambi = quatre maniocs.",
        "act": {
          "scene": "obi",
          "line": "Bëgg naa ñeenti ñambi.",
          "npc": "elder",
          "count": "yam"
        }
      },
      {
        "id": "wo-k2b3-q15",
        "type": "multiple-choice",
        "question": "How do you say \"Two\" in Wolof?",
        "questionFr": "Comment dit-on « Deux » en wolof ?",
        "correctAnswer": "Ñaar",
        "options": [
          "Ñaata?",
          "Ñett",
          "Ñaar",
          "Benn"
        ],
        "explain": "\"Ñaari ñambi\" = two cassavas: from two up, the number takes -i before the thing.",
        "explainFr": "« Ñaari ñambi » = deux maniocs : à partir de deux, le nombre prend -i devant la chose."
      },
      {
        "id": "wo-k2b3-q16",
        "type": "type-answer",
        "question": "Type \"How many?\" in Wolof",
        "questionFr": "Écris « Combien ? » en wolof",
        "correctAnswer": "Ñaata",
        "explain": "\"Ñaata?\" = How many?",
        "explainFr": "« Ñaata? » = Combien ?"
      },
      {
        "id": "wo-k2b3-q17",
        "type": "type-answer",
        "question": "Type \"One\" in Wolof",
        "questionFr": "Écris « Un » en wolof",
        "correctAnswer": "Benn",
        "explain": "\"Benn ñambi\" = one cassava. In Wolof the number comes BEFORE the thing.",
        "explainFr": "« Benn ñambi » = un manioc. En wolof, le nombre vient AVANT la chose."
      },
      {
        "id": "wo-k2b3-q18",
        "type": "multiple-choice",
        "question": "Awa asks: \"Indil ma juróomi ñambi.\" Give the right number.",
        "questionFr": "Awa demande : « Indil ma juróomi ñambi. » Donne le bon nombre.",
        "correctAnswer": "5",
        "options": [
          "4",
          "5",
          "6",
          "7"
        ],
        "explain": "Juróomi ñambi = five cassavas.",
        "explainFr": "Juróomi ñambi = cinq maniocs.",
        "act": {
          "scene": "obi",
          "line": "Indil ma juróomi ñambi.",
          "npc": "woman",
          "count": "yam"
        }
      },
      {
        "id": "wo-k2b3-q19",
        "type": "multiple-choice",
        "question": "How do you say \"One\" in Wolof?",
        "questionFr": "Comment dit-on « Un » en wolof ?",
        "correctAnswer": "Benn",
        "options": [
          "Juróom",
          "Benn",
          "Ñett",
          "Ñaata?"
        ],
        "explain": "\"Benn ñambi\" = one cassava. In Wolof the number comes BEFORE the thing.",
        "explainFr": "« Benn ñambi » = un manioc. En wolof, le nombre vient AVANT la chose."
      },
      {
        "id": "wo-k2b3-q20",
        "type": "multiple-choice",
        "question": "How do you say \"Four\" in Wolof?",
        "questionFr": "Comment dit-on « Quatre » en wolof ?",
        "correctAnswer": "Ñeent",
        "options": [
          "Benn",
          "Ñaar",
          "Ñeent",
          "Ñett"
        ],
        "explain": "\"Ñeent\" = Four.",
        "explainFr": "« Ñeent » = Quatre."
      }
    ]
  },
  {
    "id": "wo-k2b-4",
    "stageId": "wolof-stage-2",
    "stage": 2,
    "section": 2,
    "lessonNumber": 4,
    "type": "vocabulary",
    "title": "Kañ? Lu tax? When and why",
    "titleFr": "Kañ ? Lu tax ? Quand et pourquoi",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k2b4-q1",
        "type": "multiple-choice",
        "question": "Awa: \"Kañ nga ñëwaat?\" What does she ask?",
        "questionFr": "Awa : « Kañ nga ñëwaat ? » Que demande-t-elle ?",
        "correctAnswer": "When will you come back?",
        "options": [
          "When will you come back?",
          "Why did you come?",
          "Who came?",
          "Where are you?"
        ],
        "correctAnswerFr": "Quand reviendras-tu ?",
        "optionsFr": [
          "Quand reviendras-tu ?",
          "Pourquoi es-tu venu ?",
          "Qui est venu ?",
          "Où es-tu ?"
        ],
        "talk": {
          "who": "ada",
          "line": "Kañ nga ñëwaat?",
          "reply": "Ëllëg!"
        }
      },
      {
        "id": "wo-k2b4-q2",
        "type": "multiple-choice",
        "question": "What does \"Kañ?\" mean?",
        "questionFr": "Que veut dire « Kañ? » ?",
        "correctAnswer": "When?",
        "options": [
          "Because",
          "Rain is coming",
          "When?",
          "Why?"
        ],
        "correctAnswerFr": "Quand ?",
        "optionsFr": [
          "Parce que",
          "La pluie arrive",
          "Quand ?",
          "Pourquoi ?"
        ],
        "explain": "\"Kañ?\" = When?",
        "explainFr": "« Kañ? » = Quand ?"
      },
      {
        "id": "wo-k2b4-q3",
        "type": "multiple-choice",
        "question": "What does \"Lu tax?\" mean?",
        "questionFr": "Que veut dire « Lu tax? » ?",
        "correctAnswer": "Why?",
        "options": [
          "Why?",
          "When?",
          "Rain is coming",
          "Because"
        ],
        "correctAnswerFr": "Pourquoi ?",
        "optionsFr": [
          "Pourquoi ?",
          "Quand ?",
          "La pluie arrive",
          "Parce que"
        ],
        "explain": "\"Lu tax\" = what caused it: why?",
        "explainFr": "« Lu tax » = qu'est-ce qui a causé : pourquoi ?"
      },
      {
        "id": "wo-k2b4-q4",
        "type": "multiple-choice",
        "question": "What does \"Ndaxte\" mean?",
        "questionFr": "Que veut dire « Ndaxte » ?",
        "correctAnswer": "Because",
        "options": [
          "Rain is coming",
          "I am hungry",
          "I am thirsty",
          "Because"
        ],
        "correctAnswerFr": "Parce que",
        "optionsFr": [
          "La pluie arrive",
          "J'ai faim",
          "J'ai soif",
          "Parce que"
        ],
        "explain": "\"Ndaxte\" = Because.",
        "explainFr": "« Ndaxte » = Parce que."
      },
      {
        "id": "wo-k2b4-q5",
        "type": "multiple-choice",
        "question": "Moodu: \"Lu tax ngay jooy?\" What does he ask?",
        "questionFr": "Moodu : « Lu tax ngay jooy ? » Que demande-t-il ?",
        "correctAnswer": "Why are you crying?",
        "options": [
          "Why are you crying?",
          "When are you crying?",
          "Who is crying?",
          "Are you eating?"
        ],
        "correctAnswerFr": "Pourquoi pleures-tu ?",
        "optionsFr": [
          "Pourquoi pleures-tu ?",
          "Quand pleures-tu ?",
          "Qui pleure ?",
          "Tu manges ?"
        ]
      },
      {
        "id": "wo-k2b4-q6",
        "type": "multiple-choice",
        "question": "What does \"Taw bi ngi ñëw\" mean?",
        "questionFr": "Que veut dire « Taw bi ngi ñëw » ?",
        "correctAnswer": "Rain is coming",
        "options": [
          "Why?",
          "I am hungry",
          "Because",
          "Rain is coming"
        ],
        "correctAnswerFr": "La pluie arrive",
        "optionsFr": [
          "Pourquoi ?",
          "J'ai faim",
          "Parce que",
          "La pluie arrive"
        ],
        "explain": "\"Taw bi ngi ñëw\" = Rain is coming.",
        "explainFr": "« Taw bi ngi ñëw » = La pluie arrive."
      },
      {
        "id": "wo-k2b4-q7",
        "type": "multiple-choice",
        "question": "What does \"Dama xiif\" mean?",
        "questionFr": "Que veut dire « Dama xiif » ?",
        "correctAnswer": "I am hungry",
        "options": [
          "Because",
          "Why?",
          "I am hungry",
          "Rain is coming"
        ],
        "correctAnswerFr": "J'ai faim",
        "optionsFr": [
          "Parce que",
          "Pourquoi ?",
          "J'ai faim",
          "La pluie arrive"
        ],
        "explain": "\"Dama xiif\" = I am hungry.",
        "explainFr": "« Dama xiif » = J'ai faim."
      },
      {
        "id": "wo-k2b4-q8",
        "type": "multiple-choice",
        "question": "What does \"Dama mar\" mean?",
        "questionFr": "Que veut dire « Dama mar » ?",
        "correctAnswer": "I am thirsty",
        "options": [
          "Why?",
          "I am thirsty",
          "Because",
          "Rain is coming"
        ],
        "correctAnswerFr": "J'ai soif",
        "optionsFr": [
          "Pourquoi ?",
          "J'ai soif",
          "Parce que",
          "La pluie arrive"
        ],
        "explain": "\"Dama mar\" = I am thirsty.",
        "explainFr": "« Dama mar » = J'ai soif."
      },
      {
        "id": "wo-k2b4-q9",
        "type": "multiple-choice",
        "question": "\"Maa ngi dem kër ndaxte dama xiif.\" Why is he going home?",
        "questionFr": "« Maa ngi dem kër ndaxte dama xiif. » Pourquoi rentre-t-il ?",
        "correctAnswer": "He is hungry",
        "options": [
          "He is hungry",
          "He is tired",
          "It is raining",
          "He is late"
        ],
        "correctAnswerFr": "Il a faim",
        "optionsFr": [
          "Il a faim",
          "Il est fatigué",
          "Il pleut",
          "Il est en retard"
        ],
        "explain": "\"Ndaxte\" = because; \"dama xiif\" = I am hungry.",
        "explainFr": "« Ndaxte » = parce que ; « dama xiif » = j'ai faim."
      },
      {
        "id": "wo-k2b4-q10",
        "type": "multiple-choice",
        "question": "How do you say \"Why?\" in Wolof?",
        "questionFr": "Comment dit-on « Pourquoi ? » en wolof ?",
        "correctAnswer": "Lu tax?",
        "options": [
          "Lu tax?",
          "Ndaxte",
          "Dama xiif",
          "Kañ?"
        ],
        "explain": "\"Lu tax\" = what caused it: why?",
        "explainFr": "« Lu tax » = qu'est-ce qui a causé : pourquoi ?"
      },
      {
        "id": "wo-k2b4-q11",
        "type": "multiple-choice",
        "question": "How do you say \"Rain is coming\" in Wolof?",
        "questionFr": "Comment dit-on « La pluie arrive » en wolof ?",
        "correctAnswer": "Taw bi ngi ñëw",
        "options": [
          "Lu tax?",
          "Kañ?",
          "Dama xiif",
          "Taw bi ngi ñëw"
        ],
        "explain": "\"Taw bi ngi ñëw\" = Rain is coming.",
        "explainFr": "« Taw bi ngi ñëw » = La pluie arrive."
      },
      {
        "id": "wo-k2b4-q12",
        "type": "type-answer",
        "question": "Type \"Why?\" in Wolof",
        "questionFr": "Écris « Pourquoi ? » en wolof",
        "correctAnswer": "Lu tax",
        "explain": "\"Lu tax\" = what caused it: why?",
        "explainFr": "« Lu tax » = qu'est-ce qui a causé : pourquoi ?"
      },
      {
        "id": "wo-k2b4-q13",
        "type": "multiple-choice",
        "question": "Do what Awa says: \"Taw bi ngi ñëw! Jëlal pañe bi.\"",
        "questionFr": "Fais ce que dit Awa : « Taw bi ngi ñëw! Jëlal pañe bi. »",
        "correctAnswer": "Pick up the basket",
        "options": [
          "Sit down",
          "Bring water",
          "Take the yam",
          "Pick up the basket"
        ],
        "correctAnswerFr": "Ramasse le panier",
        "optionsFr": [
          "Assieds-toi",
          "Apporte de l'eau",
          "Prends l'igname",
          "Ramasse le panier"
        ],
        "explain": "\"Taw bi ngi ñëw\" = the rain is coming: take the basket in.",
        "explainFr": "« Taw bi ngi ñëw » = la pluie arrive : rentre le panier.",
        "act": {
          "scene": "obi",
          "line": "Taw bi ngi ñëw! Jëlal pañe bi.",
          "npc": "woman"
        }
      },
      {
        "id": "wo-k2b4-q14",
        "type": "multiple-choice",
        "question": "How do you say \"I am thirsty\" in Wolof?",
        "questionFr": "Comment dit-on « J'ai soif » en wolof ?",
        "correctAnswer": "Dama mar",
        "options": [
          "Dama mar",
          "Taw bi ngi ñëw",
          "Dama xiif",
          "Lu tax?"
        ],
        "explain": "\"Dama mar\" = I am thirsty.",
        "explainFr": "« Dama mar » = J'ai soif."
      },
      {
        "id": "wo-k2b4-q15",
        "type": "multiple-choice",
        "question": "How do you say \"I am hungry\" in Wolof?",
        "questionFr": "Comment dit-on « J'ai faim » en wolof ?",
        "correctAnswer": "Dama xiif",
        "options": [
          "Lu tax?",
          "Kañ?",
          "Dama xiif",
          "Ndaxte"
        ],
        "explain": "\"Dama xiif\" = I am hungry.",
        "explainFr": "« Dama xiif » = J'ai faim."
      },
      {
        "id": "wo-k2b4-q16",
        "type": "multiple-choice",
        "question": "How do you say \"When?\" in Wolof?",
        "questionFr": "Comment dit-on « Quand ? » en wolof ?",
        "correctAnswer": "Kañ?",
        "options": [
          "Taw bi ngi ñëw",
          "Lu tax?",
          "Kañ?",
          "Ndaxte"
        ],
        "explain": "\"Kañ?\" = When?",
        "explainFr": "« Kañ? » = Quand ?"
      },
      {
        "id": "wo-k2b4-q17",
        "type": "multiple-choice",
        "question": "Which word means \"because\"?",
        "questionFr": "Quel mot veut dire « parce que » ?",
        "correctAnswer": "Ndaxte",
        "options": [
          "Ndaxte",
          "Fan",
          "Léegi",
          "Kan"
        ]
      },
      {
        "id": "wo-k2b4-q18",
        "type": "type-answer",
        "question": "Type \"Because\" in Wolof",
        "questionFr": "Écris « Parce que » en wolof",
        "correctAnswer": "Ndaxte",
        "explain": "\"Ndaxte\" = Because.",
        "explainFr": "« Ndaxte » = Parce que."
      },
      {
        "id": "wo-k2b4-q19",
        "type": "multiple-choice",
        "question": "How do you say \"Because\" in Wolof?",
        "questionFr": "Comment dit-on « Parce que » en wolof ?",
        "correctAnswer": "Ndaxte",
        "options": [
          "Kañ?",
          "Ndaxte",
          "Dama mar",
          "Lu tax?"
        ],
        "explain": "\"Ndaxte\" = Because.",
        "explainFr": "« Ndaxte » = Parce que."
      },
      {
        "id": "wo-k2b4-q20",
        "type": "type-answer",
        "question": "Type \"When?\" in Wolof",
        "questionFr": "Écris « Quand ? » en wolof",
        "correctAnswer": "Kañ",
        "explain": "\"Kañ?\" = When?",
        "explainFr": "« Kañ? » = Quand ?"
      }
    ]
  },
  {
    "id": "wo-k2b-5",
    "stageId": "wolof-stage-2",
    "stage": 2,
    "section": 2,
    "lessonNumber": 5,
    "type": "vocabulary",
    "title": "Revision: the questions chest",
    "titleFr": "Révision : le coffre des questions",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k2b5-q1",
        "type": "multiple-choice",
        "question": "Do what Maam Ndiaye says: \"Su la neexee, may ma kaas bii.\"",
        "questionFr": "Fais ce que dit Maam Ndiaye : « Su la neexee, may ma kaas bii. »",
        "correctAnswer": "Bring water",
        "options": [
          "Sit down",
          "Come here",
          "Bring water",
          "Pick up the basket"
        ],
        "correctAnswerFr": "Apporte de l'eau",
        "optionsFr": [
          "Assieds-toi",
          "Viens ici",
          "Apporte de l'eau",
          "Ramasse le panier"
        ],
        "explain": "\"Kaas bii\" = this glass.",
        "explainFr": "« Kaas bii » = ce verre.",
        "act": {
          "scene": "obi",
          "line": "Su la neexee, may ma kaas bii.",
          "npc": "elder"
        }
      },
      {
        "id": "wo-k2b5-q2",
        "type": "type-answer",
        "question": "Type \"Who?\" in Wolof",
        "questionFr": "Écris « Qui ? » en wolof",
        "correctAnswer": "Kan",
        "explain": "\"Kan?\" = Who?",
        "explainFr": "« Kan? » = Qui ?"
      },
      {
        "id": "wo-k2b5-q3",
        "type": "multiple-choice",
        "question": "Maam Ndiaye asks: \"Bëgg naa ñeenti ñambi.\" Give the right number.",
        "questionFr": "Maam Ndiaye demande : « Bëgg naa ñeenti ñambi. » Donne le bon nombre.",
        "correctAnswer": "4",
        "options": [
          "3",
          "4",
          "5",
          "6"
        ],
        "explain": "\"Bëgg naa\" = I want. Ñeenti ñambi = four cassavas.",
        "explainFr": "« Bëgg naa » = je veux. Ñeenti ñambi = quatre maniocs.",
        "act": {
          "scene": "obi",
          "line": "Bëgg naa ñeenti ñambi.",
          "npc": "elder",
          "count": "yam"
        }
      },
      {
        "id": "wo-k2b5-q4",
        "type": "multiple-choice",
        "question": "How do you say \"Why?\" in Wolof?",
        "questionFr": "Comment dit-on « Pourquoi ? » en wolof ?",
        "correctAnswer": "Lu tax?",
        "options": [
          "Lu tax?",
          "Ndaxte",
          "Dama xiif",
          "Kañ?"
        ],
        "explain": "\"Lu tax\" = what caused it: why?",
        "explainFr": "« Lu tax » = qu'est-ce qui a causé : pourquoi ?"
      },
      {
        "id": "wo-k2b5-q5",
        "type": "multiple-choice",
        "question": "What does \"Lan?\" mean?",
        "questionFr": "Que veut dire « Lan? » ?",
        "correctAnswer": "What?",
        "options": [
          "Who?",
          "What?",
          "Who is it?",
          "What is this?"
        ],
        "correctAnswerFr": "Quoi ?",
        "optionsFr": [
          "Qui ?",
          "Quoi ?",
          "Qui est-ce ?",
          "Qu'est-ce que c'est ?"
        ],
        "explain": "\"Lan?\" = What?",
        "explainFr": "« Lan? » = Quoi ?"
      },
      {
        "id": "wo-k2b5-q6",
        "type": "multiple-choice",
        "question": "Show Moodu the way. Tap the road.",
        "questionFr": "Montre le chemin à Moodu. Touche la route.",
        "correctAnswer": "Go straight on",
        "options": [
          "Go right",
          "Go left",
          "Go straight on",
          "Turn back"
        ],
        "correctAnswerFr": "Va tout droit",
        "optionsFr": [
          "Va à droite",
          "Va à gauche",
          "Va tout droit",
          "Fais demi-tour"
        ],
        "explain": "The market: go straight on.",
        "explainFr": "Le marché : va tout droit.",
        "place": {
          "kind": "road",
          "line": "Marse bi? Jubal!"
        }
      },
      {
        "id": "wo-k2b5-q7",
        "type": "type-answer",
        "question": "Type \"How many?\" in Wolof",
        "questionFr": "Écris « Combien ? » en wolof",
        "correctAnswer": "Ñaata",
        "explain": "\"Ñaata?\" = How many?",
        "explainFr": "« Ñaata? » = Combien ?"
      },
      {
        "id": "wo-k2b5-q8",
        "type": "type-answer",
        "question": "Type \"Where is it?\" in Wolof",
        "questionFr": "Écris « Où est-ce ? » en wolof",
        "correctAnswer": "Fan la nekk",
        "explain": "\"Nekk\" = be (somewhere).",
        "explainFr": "« Nekk » = être (quelque part)."
      },
      {
        "id": "wo-k2b5-q9",
        "type": "multiple-choice",
        "question": "Do what Awa says: \"Taw bi ngi ñëw! Jëlal pañe bi.\"",
        "questionFr": "Fais ce que dit Awa : « Taw bi ngi ñëw! Jëlal pañe bi. »",
        "correctAnswer": "Pick up the basket",
        "options": [
          "Sit down",
          "Bring water",
          "Take the yam",
          "Pick up the basket"
        ],
        "correctAnswerFr": "Ramasse le panier",
        "optionsFr": [
          "Assieds-toi",
          "Apporte de l'eau",
          "Prends l'igname",
          "Ramasse le panier"
        ],
        "explain": "\"Taw bi ngi ñëw\" = the rain is coming: take the basket in.",
        "explainFr": "« Taw bi ngi ñëw » = la pluie arrive : rentre le panier.",
        "act": {
          "scene": "obi",
          "line": "Taw bi ngi ñëw! Jëlal pañe bi.",
          "npc": "woman"
        }
      },
      {
        "id": "wo-k2b5-q10",
        "type": "multiple-choice",
        "question": "How do you say \"I am thirsty\" in Wolof?",
        "questionFr": "Comment dit-on « J'ai soif » en wolof ?",
        "correctAnswer": "Dama mar",
        "options": [
          "Dama mar",
          "Taw bi ngi ñëw",
          "Dama xiif",
          "Lu tax?"
        ],
        "explain": "\"Dama mar\" = I am thirsty.",
        "explainFr": "« Dama mar » = J'ai soif."
      },
      {
        "id": "wo-k2b5-q11",
        "type": "multiple-choice",
        "question": "How do you say \"What is this?\" in Wolof?",
        "questionFr": "Comment dit-on « Qu'est-ce que c'est ? » en wolof ?",
        "correctAnswer": "Lii lan la?",
        "options": [
          "Lii",
          "Kan?",
          "Lii lan la?",
          "Dëgg la"
        ],
        "explain": "\"Lii\" = this (thing), \"lan la\" = is what.",
        "explainFr": "« Lii » = ceci, « lan la » = c'est quoi."
      },
      {
        "id": "wo-k2b5-q12",
        "type": "type-answer",
        "question": "Type \"Why?\" in Wolof",
        "questionFr": "Écris « Pourquoi ? » en wolof",
        "correctAnswer": "Lu tax",
        "explain": "\"Lu tax\" = what caused it: why?",
        "explainFr": "« Lu tax » = qu'est-ce qui a causé : pourquoi ?"
      },
      {
        "id": "wo-k2b5-q13",
        "type": "multiple-choice",
        "question": "How do you say \"Five\" in Wolof?",
        "questionFr": "Comment dit-on « Cinq » en wolof ?",
        "correctAnswer": "Juróom",
        "options": [
          "Juróom",
          "Ñaata?",
          "Ñett",
          "Ñeent"
        ],
        "explain": "\"Juróom\" = Five.",
        "explainFr": "« Juróom » = Cinq."
      },
      {
        "id": "wo-k2b5-q14",
        "type": "type-answer",
        "question": "Type \"Where?\" in Wolof",
        "questionFr": "Écris « Où ? » en wolof",
        "correctAnswer": "Fan",
        "explain": "\"Fan?\" = Where?",
        "explainFr": "« Fan? » = Où ?"
      },
      {
        "id": "wo-k2b5-q15",
        "type": "multiple-choice",
        "question": "Is the market near? Awa: \"Déedéet, sore na.\" What does she mean?",
        "questionFr": "Le marché est-il près ? Awa : « Déedéet, sore na. » Que veut-elle dire ?",
        "correctAnswer": "No, it is far",
        "options": [
          "No, it is far",
          "Yes, it is near",
          "It is closed",
          "It is new"
        ],
        "correctAnswerFr": "Non, c'est loin",
        "optionsFr": [
          "Non, c'est loin",
          "Oui, c'est près",
          "C'est fermé",
          "C'est nouveau"
        ]
      },
      {
        "id": "wo-k2b5-q16",
        "type": "multiple-choice",
        "question": "What does \"Ñeent\" mean?",
        "questionFr": "Que veut dire « Ñeent » ?",
        "correctAnswer": "Four",
        "options": [
          "Five",
          "Four",
          "How many?",
          "Two"
        ],
        "correctAnswerFr": "Quatre",
        "optionsFr": [
          "Cinq",
          "Quatre",
          "Combien ?",
          "Deux"
        ],
        "explain": "\"Ñeent\" = Four.",
        "explainFr": "« Ñeent » = Quatre."
      },
      {
        "id": "wo-k2b5-q17",
        "type": "type-answer",
        "question": "Type \"What?\" in Wolof",
        "questionFr": "Écris « Quoi ? » en wolof",
        "correctAnswer": "Lan",
        "explain": "\"Lan?\" = What?",
        "explainFr": "« Lan? » = Quoi ?"
      },
      {
        "id": "wo-k2b5-q18",
        "type": "multiple-choice",
        "question": "What does \"Benn\" mean?",
        "questionFr": "Que veut dire « Benn » ?",
        "correctAnswer": "One",
        "options": [
          "Five",
          "How many?",
          "One",
          "Three"
        ],
        "correctAnswerFr": "Un",
        "optionsFr": [
          "Cinq",
          "Combien ?",
          "Un",
          "Trois"
        ],
        "explain": "\"Benn ñambi\" = one cassava. In Wolof the number comes BEFORE the thing.",
        "explainFr": "« Benn ñambi » = un manioc. En wolof, le nombre vient AVANT la chose."
      },
      {
        "id": "wo-k2b5-q19",
        "type": "multiple-choice",
        "question": "How do you say \"When?\" in Wolof?",
        "questionFr": "Comment dit-on « Quand ? » en wolof ?",
        "correctAnswer": "Kañ?",
        "options": [
          "Taw bi ngi ñëw",
          "Lu tax?",
          "Kañ?",
          "Ndaxte"
        ],
        "explain": "\"Kañ?\" = When?",
        "explainFr": "« Kañ? » = Quand ?"
      },
      {
        "id": "wo-k2b5-q20",
        "type": "multiple-choice",
        "question": "What does \"Maa ngi dem kër\" mean?",
        "questionFr": "Que veut dire « Maa ngi dem kër » ?",
        "correctAnswer": "I am going home",
        "options": [
          "Where is it?",
          "Where?",
          "Where are you going?",
          "I am going home"
        ],
        "correctAnswerFr": "Je rentre à la maison",
        "optionsFr": [
          "Où est-ce ?",
          "Où ?",
          "Où vas-tu ?",
          "Je rentre à la maison"
        ],
        "explain": "\"Maa ngi dem kër\" = I am going home.",
        "explainFr": "« Maa ngi dem kër » = Je rentre à la maison."
      }
    ]
  },
  {
    "id": "wo-k2b-6",
    "stageId": "wolof-stage-2",
    "stage": 2,
    "section": 2,
    "lessonNumber": 6,
    "type": "vocabulary",
    "title": "Laaj ci kër Maam: questions at Maam's",
    "titleFr": "Laaj ci kër Maam : des questions chez Maam",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k2b6-q1",
        "type": "multiple-choice",
        "question": "Moodu: \"Fan nga jëm?\" You are going to the market. What do you say?",
        "questionFr": "Moodu : « Fan nga jëm ? » Tu vas au marché. Que dis-tu ?",
        "correctAnswer": "Maa ngi dem marse",
        "options": [
          "Maa ngi dem marse",
          "Maa ngi dem kër",
          "Maa ngi dem lekkool",
          "Kan la"
        ],
        "talk": {
          "who": "ugo",
          "line": "Fan nga jëm?"
        }
      },
      {
        "id": "wo-k2b6-q2",
        "type": "multiple-choice",
        "question": "What does \"Kan la?\" mean?",
        "questionFr": "Que veut dire « Kan la? » ?",
        "correctAnswer": "Who is it?",
        "options": [
          "Who?",
          "It is true, that is right",
          "Who is it?",
          "What?"
        ],
        "correctAnswerFr": "Qui est-ce ?",
        "optionsFr": [
          "Qui ?",
          "C'est vrai",
          "Qui est-ce ?",
          "Quoi ?"
        ],
        "explain": "\"Kan la?\" = Who is it?",
        "explainFr": "« Kan la? » = Qui est-ce ?"
      },
      {
        "id": "wo-k2b6-q3",
        "type": "multiple-choice",
        "question": "How do you say \"Where are you going?\" in Wolof?",
        "questionFr": "Comment dit-on « Où vas-tu ? » en wolof ?",
        "correctAnswer": "Fan nga jëm?",
        "options": [
          "Maa ngi dem kër",
          "Fan?",
          "Sore",
          "Fan nga jëm?"
        ],
        "explain": "\"Jëm\" = be heading to.",
        "explainFr": "« Jëm » = se diriger vers."
      },
      {
        "id": "wo-k2b6-q4",
        "type": "multiple-choice",
        "question": "Show Moodu the way. Tap the road.",
        "questionFr": "Montre le chemin à Moodu. Touche la route.",
        "correctAnswer": "Go straight on",
        "options": [
          "Go right",
          "Go left",
          "Go straight on",
          "Turn back"
        ],
        "correctAnswerFr": "Va tout droit",
        "optionsFr": [
          "Va à droite",
          "Va à gauche",
          "Va tout droit",
          "Fais demi-tour"
        ],
        "explain": "Straight on to the market.",
        "explainFr": "Tout droit vers le marché.",
        "place": {
          "kind": "road",
          "line": "Jubal!"
        }
      },
      {
        "id": "wo-k2b6-q5",
        "type": "multiple-choice",
        "question": "How do you say \"This\" in Wolof?",
        "questionFr": "Comment dit-on « Ceci » en wolof ?",
        "correctAnswer": "Lii",
        "options": [
          "Kan la?",
          "Kan?",
          "Lan?",
          "Lii"
        ],
        "explain": "\"Lii\" = This.",
        "explainFr": "« Lii » = Ceci."
      },
      {
        "id": "wo-k2b6-q6",
        "type": "multiple-choice",
        "question": "What does \"Lii lan la?\" mean?",
        "questionFr": "Que veut dire « Lii lan la? » ?",
        "correctAnswer": "What is this?",
        "options": [
          "What is this?",
          "Who?",
          "What?",
          "This"
        ],
        "correctAnswerFr": "Qu'est-ce que c'est ?",
        "optionsFr": [
          "Qu'est-ce que c'est ?",
          "Qui ?",
          "Quoi ?",
          "Ceci"
        ],
        "explain": "\"Lii\" = this (thing), \"lan la\" = is what.",
        "explainFr": "« Lii » = ceci, « lan la » = c'est quoi."
      },
      {
        "id": "wo-k2b6-q7",
        "type": "multiple-choice",
        "question": "Awa asks: \"May ma ñaari ñambi.\" Give the right number.",
        "questionFr": "Awa demande : « May ma ñaari ñambi. » Donne le bon nombre.",
        "correctAnswer": "2",
        "options": [
          "1",
          "2",
          "3",
          "4"
        ],
        "explain": "Two cassavas.",
        "explainFr": "Deux maniocs.",
        "act": {
          "scene": "obi",
          "line": "May ma ñaari ñambi.",
          "npc": "woman",
          "count": "yam"
        }
      },
      {
        "id": "wo-k2b6-q8",
        "type": "multiple-choice",
        "question": "How do you say \"One\" in Wolof?",
        "questionFr": "Comment dit-on « Un » en wolof ?",
        "correctAnswer": "Benn",
        "options": [
          "Juróom",
          "Benn",
          "Ñett",
          "Ñaata?"
        ],
        "explain": "\"Benn ñambi\" = one cassava. In Wolof the number comes BEFORE the thing.",
        "explainFr": "« Benn ñambi » = un manioc. En wolof, le nombre vient AVANT la chose."
      },
      {
        "id": "wo-k2b6-q9",
        "type": "multiple-choice",
        "question": "What does \"Fan la nekk?\" mean?",
        "questionFr": "Que veut dire « Fan la nekk? » ?",
        "correctAnswer": "Where is it?",
        "options": [
          "Far",
          "Where is it?",
          "Where?",
          "Where are you going?"
        ],
        "correctAnswerFr": "Où est-ce ?",
        "optionsFr": [
          "Loin",
          "Où est-ce ?",
          "Où ?",
          "Où vas-tu ?"
        ],
        "explain": "\"Nekk\" = be (somewhere).",
        "explainFr": "« Nekk » = être (quelque part)."
      },
      {
        "id": "wo-k2b6-q10",
        "type": "multiple-choice",
        "question": "Maam holds up his stick: \"Lii lan la?\" What is he asking?",
        "questionFr": "Maam lève sa canne : « Lii lan la ? » Que demande-t-il ?",
        "correctAnswer": "What is this?",
        "options": [
          "What is this?",
          "Who is this?",
          "How many?",
          "When?"
        ],
        "correctAnswerFr": "Qu'est-ce que c'est ?",
        "optionsFr": [
          "Qu'est-ce que c'est ?",
          "Qui est-ce ?",
          "Combien ?",
          "Quand ?"
        ]
      },
      {
        "id": "wo-k2b6-q11",
        "type": "type-answer",
        "question": "Type \"Where?\" in Wolof",
        "questionFr": "Écris « Où ? » en wolof",
        "correctAnswer": "Fan",
        "explain": "\"Fan?\" = Where?",
        "explainFr": "« Fan? » = Où ?"
      },
      {
        "id": "wo-k2b6-q12",
        "type": "multiple-choice",
        "question": "What does \"Dëgg la\" mean?",
        "questionFr": "Que veut dire « Dëgg la » ?",
        "correctAnswer": "It is true, that is right",
        "options": [
          "What is this?",
          "It is true, that is right",
          "Who is it?",
          "This"
        ],
        "correctAnswerFr": "C'est vrai",
        "optionsFr": [
          "Qu'est-ce que c'est ?",
          "C'est vrai",
          "Qui est-ce ?",
          "Ceci"
        ],
        "explain": "\"Dëgg la\" = It is true, that is right.",
        "explainFr": "« Dëgg la » = C'est vrai."
      },
      {
        "id": "wo-k2b6-q13",
        "type": "multiple-choice",
        "question": "Show Moodu the way. Tap the road.",
        "questionFr": "Montre le chemin à Moodu. Touche la route.",
        "correctAnswer": "Go left",
        "options": [
          "Go right",
          "Go left",
          "Go straight on",
          "Turn back"
        ],
        "correctAnswerFr": "Va à gauche",
        "optionsFr": [
          "Va à droite",
          "Va à gauche",
          "Va tout droit",
          "Fais demi-tour"
        ],
        "explain": "Left to go home (\"dellul\" = go back).",
        "explainFr": "À gauche pour rentrer (« dellul » = retourne).",
        "place": {
          "kind": "road",
          "line": "Demal ci càmmooñ, dellul kër."
        }
      },
      {
        "id": "wo-k2b6-q14",
        "type": "multiple-choice",
        "question": "What does \"Kan?\" mean?",
        "questionFr": "Que veut dire « Kan? » ?",
        "correctAnswer": "Who?",
        "options": [
          "What?",
          "Who is it?",
          "Who?",
          "This"
        ],
        "correctAnswerFr": "Qui ?",
        "optionsFr": [
          "Quoi ?",
          "Qui est-ce ?",
          "Qui ?",
          "Ceci"
        ],
        "explain": "\"Kan?\" = Who?",
        "explainFr": "« Kan? » = Qui ?"
      },
      {
        "id": "wo-k2b6-q15",
        "type": "multiple-choice",
        "question": "How do you say \"Who?\" in Wolof?",
        "questionFr": "Comment dit-on « Qui ? » en wolof ?",
        "correctAnswer": "Kan?",
        "options": [
          "Lii lan la?",
          "Kan la?",
          "Kan?",
          "Lan?"
        ],
        "explain": "\"Kan?\" = Who?",
        "explainFr": "« Kan? » = Qui ?"
      },
      {
        "id": "wo-k2b6-q16",
        "type": "multiple-choice",
        "question": "Maam Ndiaye asks: \"Bëgg naa ñetti ñambi.\" Give the right number.",
        "questionFr": "Maam Ndiaye demande : « Bëgg naa ñetti ñambi. » Donne le bon nombre.",
        "correctAnswer": "3",
        "options": [
          "2",
          "3",
          "4",
          "5"
        ],
        "explain": "Three cassavas for Maam.",
        "explainFr": "Trois maniocs pour Maam.",
        "act": {
          "scene": "obi",
          "line": "Bëgg naa ñetti ñambi.",
          "npc": "elder",
          "count": "yam"
        }
      },
      {
        "id": "wo-k2b6-q17",
        "type": "type-answer",
        "question": "Type \"One\" in Wolof",
        "questionFr": "Écris « Un » en wolof",
        "correctAnswer": "Benn",
        "explain": "\"Benn ñambi\" = one cassava. In Wolof the number comes BEFORE the thing.",
        "explainFr": "« Benn ñambi » = un manioc. En wolof, le nombre vient AVANT la chose."
      },
      {
        "id": "wo-k2b6-q18",
        "type": "multiple-choice",
        "question": "How do you say \"Why?\" in Wolof?",
        "questionFr": "Comment dit-on « Pourquoi ? » en wolof ?",
        "correctAnswer": "Lu tax?",
        "options": [
          "Lu tax?",
          "Ndaxte",
          "Dama xiif",
          "Kañ?"
        ],
        "explain": "\"Lu tax\" = what caused it: why?",
        "explainFr": "« Lu tax » = qu'est-ce qui a causé : pourquoi ?"
      },
      {
        "id": "wo-k2b6-q19",
        "type": "multiple-choice",
        "question": "\"Lu tax nga ñëw?\" The best answer:",
        "questionFr": "« Lu tax nga ñëw ? » La meilleure réponse :",
        "correctAnswer": "Ndaxte bëgg naa la gis",
        "options": [
          "Ndaxte bëgg naa la gis",
          "Ñaata",
          "Kan",
          "Lii lan la"
        ],
        "explain": "\"Lu tax nga ñëw?\" = why did you come? \"Because I want to see you.\"",
        "explainFr": "« Lu tax nga ñëw ? » = pourquoi es-tu venu ? « Parce que je veux te voir. »"
      },
      {
        "id": "wo-k2b6-q20",
        "type": "multiple-choice",
        "question": "How do you say \"What is this?\" in Wolof?",
        "questionFr": "Comment dit-on « Qu'est-ce que c'est ? » en wolof ?",
        "correctAnswer": "Lii lan la?",
        "options": [
          "Lii",
          "Kan?",
          "Lii lan la?",
          "Dëgg la"
        ],
        "explain": "\"Lii\" = this (thing), \"lan la\" = is what.",
        "explainFr": "« Lii » = ceci, « lan la » = c'est quoi."
      }
    ]
  },
  {
    "id": "wo-k2b-7",
    "stageId": "wolof-stage-2",
    "stage": 2,
    "section": 2,
    "lessonNumber": 7,
    "type": "vocabulary",
    "title": "The questions test",
    "titleFr": "L'épreuve des questions",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k2b7-q1",
        "type": "multiple-choice",
        "question": "The questions test. Maam points at the market road: \"Ana marse bi?\" Where is it?",
        "questionFr": "L'épreuve des questions. Maam montre la route du marché : « Ana marse bi ? » Où est-il ?",
        "correctAnswer": "Straight ahead",
        "options": [
          "Straight ahead",
          "On the left",
          "On the right",
          "Behind you"
        ],
        "correctAnswerFr": "Tout droit",
        "optionsFr": [
          "Tout droit",
          "À gauche",
          "À droite",
          "Derrière toi"
        ],
        "talk": {
          "who": "elder",
          "line": "Ana marse bi?"
        }
      },
      {
        "id": "wo-k2b7-m1",
        "type": "type-answer",
        "question": "Type \"Why?\" in Wolof",
        "questionFr": "Écris « Pourquoi ? » en wolof",
        "correctAnswer": "Lu tax",
        "explain": "\"Lu tax\" = what caused it: why?",
        "explainFr": "« Lu tax » = qu'est-ce qui a causé : pourquoi ?"
      },
      {
        "id": "wo-k2b7-m2",
        "type": "type-answer",
        "question": "Type \"When?\" in Wolof",
        "questionFr": "Écris « Quand ? » en wolof",
        "correctAnswer": "Kañ",
        "explain": "\"Kañ?\" = When?",
        "explainFr": "« Kañ? » = Quand ?"
      },
      {
        "id": "wo-k2b7-m3",
        "type": "multiple-choice",
        "question": "How do you say \"What is this?\" in Wolof?",
        "questionFr": "Comment dit-on « Qu'est-ce que c'est ? » en wolof ?",
        "correctAnswer": "Lii lan la?",
        "options": [
          "Lii",
          "Kan?",
          "Lii lan la?",
          "Dëgg la"
        ],
        "explain": "\"Lii\" = this (thing), \"lan la\" = is what.",
        "explainFr": "« Lii » = ceci, « lan la » = c'est quoi."
      },
      {
        "id": "wo-k2b7-m4",
        "type": "multiple-choice",
        "question": "Show Moodu the way. Tap the road.",
        "questionFr": "Montre le chemin à Moodu. Touche la route.",
        "correctAnswer": "Go straight on",
        "options": [
          "Go right",
          "Go left",
          "Go straight on",
          "Turn back"
        ],
        "correctAnswerFr": "Va tout droit",
        "optionsFr": [
          "Va à droite",
          "Va à gauche",
          "Va tout droit",
          "Fais demi-tour"
        ],
        "explain": "Straight on to the market.",
        "explainFr": "Tout droit vers le marché.",
        "place": {
          "kind": "road",
          "line": "Jubal!"
        }
      },
      {
        "id": "wo-k2b7-m5",
        "type": "multiple-choice",
        "question": "How do you say \"Who is it?\" in Wolof?",
        "questionFr": "Comment dit-on « Qui est-ce ? » en wolof ?",
        "correctAnswer": "Kan la?",
        "options": [
          "Lan?",
          "Kan la?",
          "Dëgg la",
          "Kan?"
        ],
        "explain": "\"Kan la?\" = Who is it?",
        "explainFr": "« Kan la? » = Qui est-ce ?"
      },
      {
        "id": "wo-k2b7-m6",
        "type": "type-answer",
        "question": "Type \"Where is it?\" in Wolof",
        "questionFr": "Écris « Où est-ce ? » en wolof",
        "correctAnswer": "Fan la nekk",
        "explain": "\"Nekk\" = be (somewhere).",
        "explainFr": "« Nekk » = être (quelque part)."
      },
      {
        "id": "wo-k2b7-m7",
        "type": "multiple-choice",
        "question": "Show Moodu the way. Tap the road.",
        "questionFr": "Montre le chemin à Moodu. Touche la route.",
        "correctAnswer": "Go left",
        "options": [
          "Go right",
          "Go left",
          "Go straight on",
          "Turn back"
        ],
        "correctAnswerFr": "Va à gauche",
        "optionsFr": [
          "Va à droite",
          "Va à gauche",
          "Va tout droit",
          "Fais demi-tour"
        ],
        "explain": "Left to go home (\"dellul\" = go back).",
        "explainFr": "À gauche pour rentrer (« dellul » = retourne).",
        "place": {
          "kind": "road",
          "line": "Demal ci càmmooñ, dellul kër."
        }
      },
      {
        "id": "wo-k2b7-m8",
        "type": "multiple-choice",
        "question": "What does \"Juróom\" mean?",
        "questionFr": "Que veut dire « Juróom » ?",
        "correctAnswer": "Five",
        "options": [
          "Four",
          "Five",
          "One",
          "Three"
        ],
        "correctAnswerFr": "Cinq",
        "optionsFr": [
          "Quatre",
          "Cinq",
          "Un",
          "Trois"
        ],
        "explain": "\"Juróom\" = Five.",
        "explainFr": "« Juróom » = Cinq."
      },
      {
        "id": "wo-k2b7-m9",
        "type": "multiple-choice",
        "question": "Is the market near? Awa: \"Déedéet, sore na.\" What does she mean?",
        "questionFr": "Le marché est-il près ? Awa : « Déedéet, sore na. » Que veut-elle dire ?",
        "correctAnswer": "No, it is far",
        "options": [
          "No, it is far",
          "Yes, it is near",
          "It is closed",
          "It is new"
        ],
        "correctAnswerFr": "Non, c'est loin",
        "optionsFr": [
          "Non, c'est loin",
          "Oui, c'est près",
          "C'est fermé",
          "C'est nouveau"
        ]
      },
      {
        "id": "wo-k2b7-m10",
        "type": "multiple-choice",
        "question": "What does \"Maa ngi dem kër\" mean?",
        "questionFr": "Que veut dire « Maa ngi dem kër » ?",
        "correctAnswer": "I am going home",
        "options": [
          "Where is it?",
          "Where?",
          "Where are you going?",
          "I am going home"
        ],
        "correctAnswerFr": "Je rentre à la maison",
        "optionsFr": [
          "Où est-ce ?",
          "Où ?",
          "Où vas-tu ?",
          "Je rentre à la maison"
        ],
        "explain": "\"Maa ngi dem kër\" = I am going home.",
        "explainFr": "« Maa ngi dem kër » = Je rentre à la maison."
      },
      {
        "id": "wo-k2b7-m11",
        "type": "multiple-choice",
        "question": "What does \"Lan?\" mean?",
        "questionFr": "Que veut dire « Lan? » ?",
        "correctAnswer": "What?",
        "options": [
          "Who?",
          "What?",
          "Who is it?",
          "What is this?"
        ],
        "correctAnswerFr": "Quoi ?",
        "optionsFr": [
          "Qui ?",
          "Quoi ?",
          "Qui est-ce ?",
          "Qu'est-ce que c'est ?"
        ],
        "explain": "\"Lan?\" = What?",
        "explainFr": "« Lan? » = Quoi ?"
      },
      {
        "id": "wo-k2b7-m12",
        "type": "multiple-choice",
        "question": "What does \"Lii\" mean?",
        "questionFr": "Que veut dire « Lii » ?",
        "correctAnswer": "This",
        "options": [
          "What is this?",
          "What?",
          "This",
          "It is true, that is right"
        ],
        "correctAnswerFr": "Ceci",
        "optionsFr": [
          "Qu'est-ce que c'est ?",
          "Quoi ?",
          "Ceci",
          "C'est vrai"
        ],
        "explain": "\"Lii\" = This.",
        "explainFr": "« Lii » = Ceci."
      },
      {
        "id": "wo-k2b7-m13",
        "type": "multiple-choice",
        "question": "\"Maa ngi dem kër ndaxte dama xiif.\" Why is he going home?",
        "questionFr": "« Maa ngi dem kër ndaxte dama xiif. » Pourquoi rentre-t-il ?",
        "correctAnswer": "He is hungry",
        "options": [
          "He is hungry",
          "He is tired",
          "It is raining",
          "He is late"
        ],
        "correctAnswerFr": "Il a faim",
        "optionsFr": [
          "Il a faim",
          "Il est fatigué",
          "Il pleut",
          "Il est en retard"
        ],
        "explain": "\"Ndaxte\" = because; \"dama xiif\" = I am hungry.",
        "explainFr": "« Ndaxte » = parce que ; « dama xiif » = j'ai faim."
      },
      {
        "id": "wo-k2b7-m14",
        "type": "multiple-choice",
        "question": "How do you say \"Two\" in Wolof?",
        "questionFr": "Comment dit-on « Deux » en wolof ?",
        "correctAnswer": "Ñaar",
        "options": [
          "Ñaata?",
          "Ñett",
          "Ñaar",
          "Benn"
        ],
        "explain": "\"Ñaari ñambi\" = two cassavas: from two up, the number takes -i before the thing.",
        "explainFr": "« Ñaari ñambi » = deux maniocs : à partir de deux, le nombre prend -i devant la chose."
      },
      {
        "id": "wo-k2b7-m15",
        "type": "multiple-choice",
        "question": "What does \"Sore\" mean?",
        "questionFr": "Que veut dire « Sore » ?",
        "correctAnswer": "Far",
        "options": [
          "Near, close by",
          "Where are you going?",
          "Where?",
          "Far"
        ],
        "correctAnswerFr": "Loin",
        "optionsFr": [
          "Tout près",
          "Où vas-tu ?",
          "Où ?",
          "Loin"
        ],
        "explain": "\"Sore\" = Far.",
        "explainFr": "« Sore » = Loin."
      },
      {
        "id": "wo-k2b7-m16",
        "type": "multiple-choice",
        "question": "Moodu: \"Lu tax ngay jooy?\" What does he ask?",
        "questionFr": "Moodu : « Lu tax ngay jooy ? » Que demande-t-il ?",
        "correctAnswer": "Why are you crying?",
        "options": [
          "Why are you crying?",
          "When are you crying?",
          "Who is crying?",
          "Are you eating?"
        ],
        "correctAnswerFr": "Pourquoi pleures-tu ?",
        "optionsFr": [
          "Pourquoi pleures-tu ?",
          "Quand pleures-tu ?",
          "Qui pleure ?",
          "Tu manges ?"
        ]
      },
      {
        "id": "wo-k2b7-m17",
        "type": "multiple-choice",
        "question": "How do you say \"How many?\" in Wolof?",
        "questionFr": "Comment dit-on « Combien ? » en wolof ?",
        "correctAnswer": "Ñaata?",
        "options": [
          "Benn",
          "Ñeent",
          "Ñaar",
          "Ñaata?"
        ],
        "explain": "\"Ñaata?\" = How many?",
        "explainFr": "« Ñaata? » = Combien ?"
      },
      {
        "id": "wo-k2b7-m18",
        "type": "multiple-choice",
        "question": "How do you say \"Three\" in Wolof?",
        "questionFr": "Comment dit-on « Trois » en wolof ?",
        "correctAnswer": "Ñett",
        "options": [
          "Ñett",
          "Juróom",
          "Ñaata?",
          "Ñeent"
        ],
        "explain": "\"Ñett\" = Three.",
        "explainFr": "« Ñett » = Trois."
      },
      {
        "id": "wo-k2b7-q20",
        "type": "multiple-choice",
        "question": "Maam nods: \"Xam nga laaj!\" What does he say?",
        "questionFr": "Maam hoche la tête : « Xam nga laaj ! » Que dit-il ?",
        "correctAnswer": "You know how to ask!",
        "options": [
          "You know how to ask!",
          "You are lost!",
          "Go home!",
          "Bring the cassava!"
        ],
        "correctAnswerFr": "Tu sais poser des questions !",
        "optionsFr": [
          "Tu sais poser des questions !",
          "Tu es perdu !",
          "Rentre !",
          "Apporte le manioc !"
        ],
        "explain": "\"Xam nga\" = you know, \"laaj\" = to ask.",
        "explainFr": "« Xam nga » = tu sais, « laaj » = demander.",
        "talk": {
          "who": "elder",
          "line": "Xam nga laaj!",
          "wave": true
        }
      }
    ]
  },
  {
    "id": "wo-k2c-1",
    "stageId": "wolof-stage-2",
    "stage": 2,
    "section": 3,
    "lessonNumber": 1,
    "type": "vocabulary",
    "title": "Léebu: what proverbs are",
    "titleFr": "Léebu : ce que sont les proverbes",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k2c1-q1",
        "type": "multiple-choice",
        "question": "Maam says \"Déglul léebu bii.\" What is he going to do?",
        "questionFr": "Maam dit « Déglul léebu bii. » Que va-t-il faire ?",
        "correctAnswer": "Tell a proverb",
        "options": [
          "Tell a proverb",
          "Go to sleep",
          "Cook",
          "Leave"
        ],
        "correctAnswerFr": "Dire un proverbe",
        "optionsFr": [
          "Dire un proverbe",
          "Aller dormir",
          "Cuisiner",
          "Partir"
        ],
        "talk": {
          "who": "elder",
          "line": "Déglul léebu bii, sama doom."
        }
      },
      {
        "id": "wo-k2c1-q2",
        "type": "multiple-choice",
        "question": "What does \"Léebu\" mean?",
        "questionFr": "Que veut dire « Léebu » ?",
        "correctAnswer": "A proverb, saying",
        "options": [
          "The words of the elders",
          "The ancestors",
          "A proverb, saying",
          "The elders"
        ],
        "correctAnswerFr": "Un proverbe",
        "optionsFr": [
          "La parole des anciens",
          "Les ancêtres",
          "Un proverbe",
          "Les anciens"
        ],
        "explain": "\"Léebu\" = a proverb; \"léeb\" = a folk tale.",
        "explainFr": "« Léebu » = un proverbe ; « léeb » = un conte."
      },
      {
        "id": "wo-k2c1-q3",
        "type": "multiple-choice",
        "question": "What does \"Xel\" mean?",
        "questionFr": "Que veut dire « Xel » ?",
        "correctAnswer": "Mind, wisdom",
        "options": [
          "Listen",
          "The ancestors",
          "Mind, wisdom",
          "The words of the elders"
        ],
        "correctAnswerFr": "Esprit, sagesse",
        "optionsFr": [
          "Écoute",
          "Les ancêtres",
          "Esprit, sagesse",
          "La parole des anciens"
        ],
        "explain": "\"Xel\" = Mind, wisdom.",
        "explainFr": "« Xel » = Esprit, sagesse."
      },
      {
        "id": "wo-k2c1-q4",
        "type": "multiple-choice",
        "question": "What does \"Maam yi\" mean?",
        "questionFr": "Que veut dire « Maam yi » ?",
        "correctAnswer": "The ancestors",
        "options": [
          "The ancestors",
          "Mind, wisdom",
          "The words of the elders",
          "A proverb, saying"
        ],
        "correctAnswerFr": "Les ancêtres",
        "optionsFr": [
          "Les ancêtres",
          "Esprit, sagesse",
          "La parole des anciens",
          "Un proverbe"
        ],
        "explain": "\"Maam\" = grandparent; \"maam yi\" = the grandparents, the ancestors.",
        "explainFr": "« Maam » = grand-parent ; « maam yi » = les grands-parents, les ancêtres."
      },
      {
        "id": "wo-k2c1-q5",
        "type": "multiple-choice",
        "question": "Maam: \"Léebu yi, waxi maam yi lañu.\" What does he mean?",
        "questionFr": "Maam : « Léebu yi, waxi maam yi lañu. » Que veut-il dire ?",
        "correctAnswer": "Proverbs come from the ancestors",
        "options": [
          "Proverbs come from the ancestors",
          "Proverbs are for children only",
          "Proverbs are songs",
          "Proverbs are new"
        ],
        "correctAnswerFr": "Les proverbes viennent des ancêtres",
        "optionsFr": [
          "Les proverbes viennent des ancêtres",
          "Les proverbes sont pour les enfants",
          "Les proverbes sont des chansons",
          "Les proverbes sont nouveaux"
        ],
        "explain": "\"Waxi maam yi lañu\" = they are the words of the ancestors.",
        "explainFr": "« Waxi maam yi lañu » = ce sont les paroles des ancêtres."
      },
      {
        "id": "wo-k2c1-q6",
        "type": "multiple-choice",
        "question": "What does \"Déglul\" mean?",
        "questionFr": "Que veut dire « Déglul » ?",
        "correctAnswer": "Listen",
        "options": [
          "The ancestors",
          "The elders",
          "A proverb, saying",
          "Listen"
        ],
        "correctAnswerFr": "Écoute",
        "optionsFr": [
          "Les ancêtres",
          "Les anciens",
          "Un proverbe",
          "Écoute"
        ],
        "explain": "\"Déglul\" = Listen.",
        "explainFr": "« Déglul » = Écoute."
      },
      {
        "id": "wo-k2c1-q7",
        "type": "multiple-choice",
        "question": "What does \"Mag ñi\" mean?",
        "questionFr": "Que veut dire « Mag ñi » ?",
        "correctAnswer": "The elders",
        "options": [
          "The ancestors",
          "A proverb, saying",
          "The elders",
          "The words of the elders"
        ],
        "correctAnswerFr": "Les anciens",
        "optionsFr": [
          "Les ancêtres",
          "Un proverbe",
          "Les anciens",
          "La parole des anciens"
        ],
        "explain": "\"Mag ñi\" = The elders.",
        "explainFr": "« Mag ñi » = Les anciens."
      },
      {
        "id": "wo-k2c1-q8",
        "type": "multiple-choice",
        "question": "What does \"Waxi mag\" mean?",
        "questionFr": "Que veut dire « Waxi mag » ?",
        "correctAnswer": "The words of the elders",
        "options": [
          "The elders",
          "A proverb, saying",
          "The words of the elders",
          "The ancestors"
        ],
        "correctAnswerFr": "La parole des anciens",
        "optionsFr": [
          "Les anciens",
          "Un proverbe",
          "La parole des anciens",
          "Les ancêtres"
        ],
        "explain": "\"Waxi mag\" = The words of the elders.",
        "explainFr": "« Waxi mag » = La parole des anciens."
      },
      {
        "id": "wo-k2c1-q9",
        "type": "multiple-choice",
        "question": "Who usually speaks in proverbs at the pénc?",
        "questionFr": "Qui parle souvent en proverbes au pénc ?",
        "correctAnswer": "The elders",
        "options": [
          "The elders",
          "The babies",
          "Nobody",
          "Only strangers"
        ],
        "correctAnswerFr": "Les anciens",
        "optionsFr": [
          "Les anciens",
          "Les bébés",
          "Personne",
          "Seulement les étrangers"
        ],
        "explain": "At the pénc the mag ñi (elders) use léebu to give advice without pointing at anyone: listen for the meaning.",
        "explainFr": "Au pénc, les mag ñi (anciens) utilisent les léebu pour conseiller sans viser personne : écoute le sens."
      },
      {
        "id": "wo-k2c1-q10",
        "type": "multiple-choice",
        "question": "How do you say \"The words of the elders\" in Wolof?",
        "questionFr": "Comment dit-on « La parole des anciens » en wolof ?",
        "correctAnswer": "Waxi mag",
        "options": [
          "Waxi mag",
          "Léebu",
          "Mag ñi",
          "Déglul"
        ],
        "explain": "\"Waxi mag\" = The words of the elders.",
        "explainFr": "« Waxi mag » = La parole des anciens."
      },
      {
        "id": "wo-k2c1-q11",
        "type": "type-answer",
        "question": "Type \"The ancestors\" in Wolof",
        "questionFr": "Écris « Les ancêtres » en wolof",
        "correctAnswer": "Maam yi",
        "explain": "\"Maam\" = grandparent; \"maam yi\" = the grandparents, the ancestors.",
        "explainFr": "« Maam » = grand-parent ; « maam yi » = les grands-parents, les ancêtres."
      },
      {
        "id": "wo-k2c1-q12",
        "type": "multiple-choice",
        "question": "How do you say \"The elders\" in Wolof?",
        "questionFr": "Comment dit-on « Les anciens » en wolof ?",
        "correctAnswer": "Mag ñi",
        "options": [
          "Maam yi",
          "Xel",
          "Déglul",
          "Mag ñi"
        ],
        "explain": "\"Mag ñi\" = The elders.",
        "explainFr": "« Mag ñi » = Les anciens."
      },
      {
        "id": "wo-k2c1-q13",
        "type": "multiple-choice",
        "question": "Do what Maam Ndiaye says: \"Toogal, déglul léebu bi.\"",
        "questionFr": "Fais ce que dit Maam Ndiaye : « Toogal, déglul léebu bi. »",
        "correctAnswer": "Sit down",
        "options": [
          "Sit down",
          "Stand up",
          "Come here",
          "Bring water"
        ],
        "correctAnswerFr": "Assieds-toi",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Viens ici",
          "Apporte de l'eau"
        ],
        "explain": "\"Toogal, déglul\" = sit and listen.",
        "explainFr": "« Toogal, déglul » = assieds-toi et écoute.",
        "act": {
          "scene": "obi",
          "line": "Toogal, déglul léebu bi.",
          "npc": "elder"
        }
      },
      {
        "id": "wo-k2c1-q14",
        "type": "type-answer",
        "question": "Type \"Mind, wisdom\" in Wolof",
        "questionFr": "Écris « Esprit, sagesse » en wolof",
        "correctAnswer": "Xel",
        "explain": "\"Xel\" = Mind, wisdom.",
        "explainFr": "« Xel » = Esprit, sagesse."
      },
      {
        "id": "wo-k2c1-q15",
        "type": "multiple-choice",
        "question": "How do you say \"Mind, wisdom\" in Wolof?",
        "questionFr": "Comment dit-on « Esprit, sagesse » en wolof ?",
        "correctAnswer": "Xel",
        "options": [
          "Xel",
          "Mag ñi",
          "Léebu",
          "Waxi mag"
        ],
        "explain": "\"Xel\" = Mind, wisdom.",
        "explainFr": "« Xel » = Esprit, sagesse."
      },
      {
        "id": "wo-k2c1-q16",
        "type": "multiple-choice",
        "question": "How do you say \"A proverb, saying\" in Wolof?",
        "questionFr": "Comment dit-on « Un proverbe » en wolof ?",
        "correctAnswer": "Léebu",
        "options": [
          "Waxi mag",
          "Léebu",
          "Déglul",
          "Xel"
        ],
        "explain": "\"Léebu\" = a proverb; \"léeb\" = a folk tale.",
        "explainFr": "« Léebu » = un proverbe ; « léeb » = un conte."
      },
      {
        "id": "wo-k2c1-q17",
        "type": "multiple-choice",
        "question": "Which word means \"wisdom\"?",
        "questionFr": "Quel mot veut dire « sagesse » ?",
        "correctAnswer": "Xel",
        "options": [
          "Xel",
          "Ndox",
          "Sabar",
          "Pénc"
        ]
      },
      {
        "id": "wo-k2c1-q18",
        "type": "multiple-choice",
        "question": "How do you say \"Listen\" in Wolof?",
        "questionFr": "Comment dit-on « Écoute » en wolof ?",
        "correctAnswer": "Déglul",
        "options": [
          "Mag ñi",
          "Déglul",
          "Xel",
          "Waxi mag"
        ],
        "explain": "\"Déglul\" = Listen.",
        "explainFr": "« Déglul » = Écoute."
      },
      {
        "id": "wo-k2c1-q19",
        "type": "multiple-choice",
        "question": "How do you say \"The ancestors\" in Wolof?",
        "questionFr": "Comment dit-on « Les ancêtres » en wolof ?",
        "correctAnswer": "Maam yi",
        "options": [
          "Mag ñi",
          "Maam yi",
          "Déglul",
          "Waxi mag"
        ],
        "explain": "\"Maam\" = grandparent; \"maam yi\" = the grandparents, the ancestors.",
        "explainFr": "« Maam » = grand-parent ; « maam yi » = les grands-parents, les ancêtres."
      },
      {
        "id": "wo-k2c1-q20",
        "type": "type-answer",
        "question": "Type \"A proverb, saying\" in Wolof",
        "questionFr": "Écris « Un proverbe » en wolof",
        "correctAnswer": "Léebu",
        "explain": "\"Léebu\" = a proverb; \"léeb\" = a folk tale.",
        "explainFr": "« Léebu » = un proverbe ; « léeb » = un conte."
      }
    ]
  },
  {
    "id": "wo-k2c-2",
    "stageId": "wolof-stage-2",
    "stage": 2,
    "section": 3,
    "lessonNumber": 2,
    "type": "vocabulary",
    "title": "Benn loxo du tàccu: together we are strong",
    "titleFr": "Benn loxo du tàccu : ensemble nous sommes forts",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k2c2-q1",
        "type": "multiple-choice",
        "question": "Maam: \"Benn loxo du tàccu.\" What does it say?",
        "questionFr": "Maam : « Benn loxo du tàccu. » Que dit-il ?",
        "correctAnswer": "One hand cannot clap",
        "options": [
          "One hand cannot clap",
          "Wash your hands",
          "Hands are strong",
          "Clap loudly"
        ],
        "correctAnswerFr": "Une seule main ne peut pas applaudir",
        "optionsFr": [
          "Une seule main ne peut pas applaudir",
          "Lave-toi les mains",
          "Les mains sont fortes",
          "Applaudis fort"
        ],
        "talk": {
          "who": "elder",
          "line": "Benn loxo du tàccu."
        }
      },
      {
        "id": "wo-k2c2-q2",
        "type": "multiple-choice",
        "question": "What does \"Tàccu\" mean?",
        "questionFr": "Que veut dire « Tàccu » ?",
        "correctAnswer": "To clap",
        "options": [
          "To clap",
          "Work",
          "Strength",
          "One hand cannot clap"
        ],
        "correctAnswerFr": "Applaudir",
        "optionsFr": [
          "Applaudir",
          "Travail",
          "Force",
          "Une seule main ne peut pas applaudir"
        ],
        "explain": "\"Tàccu\" = To clap.",
        "explainFr": "« Tàccu » = Applaudir."
      },
      {
        "id": "wo-k2c2-q3",
        "type": "multiple-choice",
        "question": "What does \"Benn loxo du tàccu\" mean?",
        "questionFr": "Que veut dire « Benn loxo du tàccu » ?",
        "correctAnswer": "One hand cannot clap",
        "options": [
          "One hand cannot clap",
          "Help",
          "Strength",
          "Work"
        ],
        "correctAnswerFr": "Une seule main ne peut pas applaudir",
        "optionsFr": [
          "Une seule main ne peut pas applaudir",
          "Aide",
          "Force",
          "Travail"
        ],
        "explain": "\"Du\" = does not, cannot.",
        "explainFr": "« Du » = ne ... pas, ne peut pas."
      },
      {
        "id": "wo-k2c2-q4",
        "type": "multiple-choice",
        "question": "What does \"Ànd\" mean?",
        "questionFr": "Que veut dire « Ànd » ?",
        "correctAnswer": "Together, go along with",
        "options": [
          "Strength",
          "Together, go along with",
          "To clap",
          "One hand cannot clap"
        ],
        "correctAnswerFr": "Ensemble, accompagner",
        "optionsFr": [
          "Force",
          "Ensemble, accompagner",
          "Applaudir",
          "Une seule main ne peut pas applaudir"
        ],
        "explain": "\"Ànd\" = Together, go along with.",
        "explainFr": "« Ànd » = Ensemble, accompagner."
      },
      {
        "id": "wo-k2c2-q5",
        "type": "multiple-choice",
        "question": "What does the proverb teach?",
        "questionFr": "Que nous apprend ce proverbe ?",
        "correctAnswer": "Together we are strong",
        "options": [
          "Together we are strong",
          "Stay alone",
          "Hands are strong",
          "Never help others"
        ],
        "correctAnswerFr": "Ensemble nous sommes forts",
        "optionsFr": [
          "Ensemble nous sommes forts",
          "Reste seul",
          "Les mains sont fortes",
          "N'aide jamais les autres"
        ],
        "explain": "One hand alone makes no sound: we need each other. \"Ànd\" = together.",
        "explainFr": "Une main seule ne fait pas de bruit : nous avons besoin les uns des autres. « Ànd » = ensemble."
      },
      {
        "id": "wo-k2c2-q6",
        "type": "multiple-choice",
        "question": "What does \"Doole\" mean?",
        "questionFr": "Que veut dire « Doole » ?",
        "correctAnswer": "Strength",
        "options": [
          "Together, go along with",
          "Work",
          "Strength",
          "One hand cannot clap"
        ],
        "correctAnswerFr": "Force",
        "optionsFr": [
          "Ensemble, accompagner",
          "Travail",
          "Force",
          "Une seule main ne peut pas applaudir"
        ],
        "explain": "\"Doole\" = Strength.",
        "explainFr": "« Doole » = Force."
      },
      {
        "id": "wo-k2c2-q7",
        "type": "multiple-choice",
        "question": "What does \"Liggéey\" mean?",
        "questionFr": "Que veut dire « Liggéey » ?",
        "correctAnswer": "Work",
        "options": [
          "Help",
          "To clap",
          "One hand cannot clap",
          "Work"
        ],
        "correctAnswerFr": "Travail",
        "optionsFr": [
          "Aide",
          "Applaudir",
          "Une seule main ne peut pas applaudir",
          "Travail"
        ],
        "explain": "\"Liggéey\" = Work.",
        "explainFr": "« Liggéey » = Travail."
      },
      {
        "id": "wo-k2c2-q8",
        "type": "multiple-choice",
        "question": "What does \"Dimbali\" mean?",
        "questionFr": "Que veut dire « Dimbali » ?",
        "correctAnswer": "Help",
        "options": [
          "Help",
          "Strength",
          "Work",
          "Together, go along with"
        ],
        "correctAnswerFr": "Aide",
        "optionsFr": [
          "Aide",
          "Force",
          "Travail",
          "Ensemble, accompagner"
        ],
        "explain": "\"Dimbali\" = Help.",
        "explainFr": "« Dimbali » = Aide."
      },
      {
        "id": "wo-k2c2-q9",
        "type": "multiple-choice",
        "question": "The whole street helps to fix Maam's roof. Which proverb fits?",
        "questionFr": "Toute la rue aide à réparer le toit de Maam. Quel proverbe convient ?",
        "correctAnswer": "Benn loxo du tàccu",
        "options": [
          "Benn loxo du tàccu",
          "Taw bi ngi ñëw",
          "Dama xiif",
          "Amul solo"
        ]
      },
      {
        "id": "wo-k2c2-q10",
        "type": "type-answer",
        "question": "Type \"Strength\" in Wolof",
        "questionFr": "Écris « Force » en wolof",
        "correctAnswer": "Doole",
        "explain": "\"Doole\" = Strength.",
        "explainFr": "« Doole » = Force."
      },
      {
        "id": "wo-k2c2-q11",
        "type": "multiple-choice",
        "question": "How do you say \"Together, go along with\" in Wolof?",
        "questionFr": "Comment dit-on « Ensemble, accompagner » en wolof ?",
        "correctAnswer": "Ànd",
        "options": [
          "Ànd",
          "Liggéey",
          "Tàccu",
          "Doole"
        ],
        "explain": "\"Ànd\" = Together, go along with.",
        "explainFr": "« Ànd » = Ensemble, accompagner."
      },
      {
        "id": "wo-k2c2-q12",
        "type": "multiple-choice",
        "question": "How do you say \"Strength\" in Wolof?",
        "questionFr": "Comment dit-on « Force » en wolof ?",
        "correctAnswer": "Doole",
        "options": [
          "Tàccu",
          "Doole",
          "Benn loxo du tàccu",
          "Dimbali"
        ],
        "explain": "\"Doole\" = Strength.",
        "explainFr": "« Doole » = Force."
      },
      {
        "id": "wo-k2c2-q13",
        "type": "multiple-choice",
        "question": "Do what Awa says: \"Kaay, nanu ànd liggéey.\"",
        "questionFr": "Fais ce que dit Awa : « Kaay, nanu ànd liggéey. »",
        "correctAnswer": "Come here",
        "options": [
          "Sit down",
          "Stand up",
          "Come here",
          "Pick up the basket"
        ],
        "correctAnswerFr": "Viens ici",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Viens ici",
          "Ramasse le panier"
        ],
        "explain": "\"Nanu ànd liggéey\" = let us work together.",
        "explainFr": "« Nanu ànd liggéey » = travaillons ensemble.",
        "act": {
          "scene": "obi",
          "line": "Kaay, nanu ànd liggéey.",
          "npc": "woman"
        }
      },
      {
        "id": "wo-k2c2-q14",
        "type": "type-answer",
        "question": "Type \"Together, go along with\" in Wolof",
        "questionFr": "Écris « Ensemble, accompagner » en wolof",
        "correctAnswer": "Ànd",
        "explain": "\"Ànd\" = Together, go along with.",
        "explainFr": "« Ànd » = Ensemble, accompagner."
      },
      {
        "id": "wo-k2c2-q15",
        "type": "multiple-choice",
        "question": "How do you say \"One hand cannot clap\" in Wolof?",
        "questionFr": "Comment dit-on « Une seule main ne peut pas applaudir » en wolof ?",
        "correctAnswer": "Benn loxo du tàccu",
        "options": [
          "Liggéey",
          "Benn loxo du tàccu",
          "Ànd",
          "Tàccu"
        ],
        "explain": "\"Du\" = does not, cannot.",
        "explainFr": "« Du » = ne ... pas, ne peut pas."
      },
      {
        "id": "wo-k2c2-q16",
        "type": "type-answer",
        "question": "Type \"To clap\" in Wolof",
        "questionFr": "Écris « Applaudir » en wolof",
        "correctAnswer": "Tàccu",
        "explain": "\"Tàccu\" = To clap.",
        "explainFr": "« Tàccu » = Applaudir."
      },
      {
        "id": "wo-k2c2-q17",
        "type": "multiple-choice",
        "question": "Which word means \"together\"?",
        "questionFr": "Quel mot veut dire « ensemble » ?",
        "correctAnswer": "Ànd",
        "options": [
          "Ànd",
          "Loxo",
          "Doole",
          "Sore"
        ]
      },
      {
        "id": "wo-k2c2-q18",
        "type": "multiple-choice",
        "question": "How do you say \"To clap\" in Wolof?",
        "questionFr": "Comment dit-on « Applaudir » en wolof ?",
        "correctAnswer": "Tàccu",
        "options": [
          "Tàccu",
          "Ànd",
          "Dimbali",
          "Doole"
        ],
        "explain": "\"Tàccu\" = To clap.",
        "explainFr": "« Tàccu » = Applaudir."
      },
      {
        "id": "wo-k2c2-q19",
        "type": "multiple-choice",
        "question": "How do you say \"Help\" in Wolof?",
        "questionFr": "Comment dit-on « Aide » en wolof ?",
        "correctAnswer": "Dimbali",
        "options": [
          "Benn loxo du tàccu",
          "Doole",
          "Ànd",
          "Dimbali"
        ],
        "explain": "\"Dimbali\" = Help.",
        "explainFr": "« Dimbali » = Aide."
      },
      {
        "id": "wo-k2c2-q20",
        "type": "multiple-choice",
        "question": "How do you say \"Work\" in Wolof?",
        "questionFr": "Comment dit-on « Travail » en wolof ?",
        "correctAnswer": "Liggéey",
        "options": [
          "Liggéey",
          "Tàccu",
          "Benn loxo du tàccu",
          "Ànd"
        ],
        "explain": "\"Liggéey\" = Work.",
        "explainFr": "« Liggéey » = Travail."
      }
    ]
  },
  {
    "id": "wo-k2c-3",
    "stageId": "wolof-stage-2",
    "stage": 2,
    "section": 3,
    "lessonNumber": 3,
    "type": "vocabulary",
    "title": "Ku laaj du réer: ask the way",
    "titleFr": "Ku laaj du réer : demande le chemin",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k2c3-q1",
        "type": "multiple-choice",
        "question": "Maam: \"Ku laaj du réer.\" What does it say?",
        "questionFr": "Maam : « Ku laaj du réer. » Que dit-il ?",
        "correctAnswer": "Whoever asks does not get lost",
        "options": [
          "Whoever asks does not get lost",
          "Roads are long",
          "Never ask anything",
          "Stay at home"
        ],
        "correctAnswerFr": "Qui demande ne se perd pas",
        "optionsFr": [
          "Qui demande ne se perd pas",
          "Les routes sont longues",
          "Ne demande jamais rien",
          "Reste à la maison"
        ],
        "talk": {
          "who": "elder",
          "line": "Ku laaj du réer."
        }
      },
      {
        "id": "wo-k2c3-q2",
        "type": "multiple-choice",
        "question": "What does \"Yoon\" mean?",
        "questionFr": "Que veut dire « Yoon » ?",
        "correctAnswer": "Road, way",
        "options": [
          "Person",
          "Whoever, one who",
          "Does not get lost",
          "Road, way"
        ],
        "correctAnswerFr": "Route, chemin",
        "optionsFr": [
          "Personne",
          "Celui qui",
          "Ne se perd pas",
          "Route, chemin"
        ],
        "explain": "\"Yoon\" = Road, way.",
        "explainFr": "« Yoon » = Route, chemin."
      },
      {
        "id": "wo-k2c3-q3",
        "type": "multiple-choice",
        "question": "What does \"Laaj\" mean?",
        "questionFr": "Que veut dire « Laaj » ?",
        "correctAnswer": "To ask",
        "options": [
          "Road, way",
          "Whoever, one who",
          "Person",
          "To ask"
        ],
        "correctAnswerFr": "Demander",
        "optionsFr": [
          "Route, chemin",
          "Celui qui",
          "Personne",
          "Demander"
        ],
        "explain": "\"Laaj\" = To ask.",
        "explainFr": "« Laaj » = Demander."
      },
      {
        "id": "wo-k2c3-q4",
        "type": "multiple-choice",
        "question": "What does \"Ku\" mean?",
        "questionFr": "Que veut dire « Ku » ?",
        "correctAnswer": "Whoever, one who",
        "options": [
          "Whoever, one who",
          "Road, way",
          "Whoever asks does not get lost",
          "Person"
        ],
        "correctAnswerFr": "Celui qui",
        "optionsFr": [
          "Celui qui",
          "Route, chemin",
          "Qui demande ne se perd pas",
          "Personne"
        ],
        "explain": "\"Ku\" = Whoever, one who.",
        "explainFr": "« Ku » = Celui qui."
      },
      {
        "id": "wo-k2c3-q5",
        "type": "multiple-choice",
        "question": "What does the proverb teach?",
        "questionFr": "Que nous apprend ce proverbe ?",
        "correctAnswer": "Asking questions is wise",
        "options": [
          "Asking questions is wise",
          "Questions are rude",
          "Walk fast",
          "Only elders can ask"
        ],
        "correctAnswerFr": "Poser des questions est sage",
        "optionsFr": [
          "Poser des questions est sage",
          "Les questions sont impolies",
          "Marche vite",
          "Seuls les anciens peuvent demander"
        ]
      },
      {
        "id": "wo-k2c3-q6",
        "type": "multiple-choice",
        "question": "What does \"Du réer\" mean?",
        "questionFr": "Que veut dire « Du réer » ?",
        "correctAnswer": "Does not get lost",
        "options": [
          "Person",
          "Whoever, one who",
          "Does not get lost",
          "Whoever asks does not get lost"
        ],
        "correctAnswerFr": "Ne se perd pas",
        "optionsFr": [
          "Personne",
          "Celui qui",
          "Ne se perd pas",
          "Qui demande ne se perd pas"
        ],
        "explain": "\"Du réer\" = Does not get lost.",
        "explainFr": "« Du réer » = Ne se perd pas."
      },
      {
        "id": "wo-k2c3-q7",
        "type": "multiple-choice",
        "question": "What does \"Nit\" mean?",
        "questionFr": "Que veut dire « Nit » ?",
        "correctAnswer": "Person",
        "options": [
          "To ask",
          "Person",
          "Road, way",
          "Does not get lost"
        ],
        "correctAnswerFr": "Personne",
        "optionsFr": [
          "Demander",
          "Personne",
          "Route, chemin",
          "Ne se perd pas"
        ],
        "explain": "\"Nit\" = Person.",
        "explainFr": "« Nit » = Personne."
      },
      {
        "id": "wo-k2c3-q8",
        "type": "multiple-choice",
        "question": "What does \"Ku laaj du réer\" mean?",
        "questionFr": "Que veut dire « Ku laaj du réer » ?",
        "correctAnswer": "Whoever asks does not get lost",
        "options": [
          "Whoever asks does not get lost",
          "Road, way",
          "To ask",
          "Does not get lost"
        ],
        "correctAnswerFr": "Qui demande ne se perd pas",
        "optionsFr": [
          "Qui demande ne se perd pas",
          "Route, chemin",
          "Demander",
          "Ne se perd pas"
        ],
        "explain": "\"Ku laaj du réer\" = Whoever asks does not get lost.",
        "explainFr": "« Ku laaj du réer » = Qui demande ne se perd pas."
      },
      {
        "id": "wo-k2c3-q9",
        "type": "multiple-choice",
        "question": "Show Moodu the way. Tap the road.",
        "questionFr": "Montre le chemin à Moodu. Touche la route.",
        "correctAnswer": "Go straight on",
        "options": [
          "Go right",
          "Go left",
          "Go straight on",
          "Turn back"
        ],
        "correctAnswerFr": "Va tout droit",
        "optionsFr": [
          "Va à droite",
          "Va à gauche",
          "Va tout droit",
          "Fais demi-tour"
        ],
        "explain": "\"Laaj nga yoon wi\" = you asked the way: good! Go straight.",
        "explainFr": "« Laaj nga yoon wi » = tu as demandé le chemin : bien ! Va tout droit.",
        "place": {
          "kind": "road",
          "line": "Laaj nga yoon wi? Baax na! Jubal."
        }
      },
      {
        "id": "wo-k2c3-q10",
        "type": "multiple-choice",
        "question": "How do you say \"Does not get lost\" in Wolof?",
        "questionFr": "Comment dit-on « Ne se perd pas » en wolof ?",
        "correctAnswer": "Du réer",
        "options": [
          "Du réer",
          "Ku",
          "Laaj",
          "Yoon"
        ],
        "explain": "\"Du réer\" = Does not get lost.",
        "explainFr": "« Du réer » = Ne se perd pas."
      },
      {
        "id": "wo-k2c3-q11",
        "type": "type-answer",
        "question": "Type \"Road, way\" in Wolof",
        "questionFr": "Écris « Route, chemin » en wolof",
        "correctAnswer": "Yoon",
        "explain": "\"Yoon\" = Road, way.",
        "explainFr": "« Yoon » = Route, chemin."
      },
      {
        "id": "wo-k2c3-q12",
        "type": "multiple-choice",
        "question": "How do you say \"Person\" in Wolof?",
        "questionFr": "Comment dit-on « Personne » en wolof ?",
        "correctAnswer": "Nit",
        "options": [
          "Du réer",
          "Nit",
          "Yoon",
          "Ku"
        ],
        "explain": "\"Nit\" = Person.",
        "explainFr": "« Nit » = Personne."
      },
      {
        "id": "wo-k2c3-q13",
        "type": "multiple-choice",
        "question": "You don't understand the teacher. Which proverb tells you to ask?",
        "questionFr": "Tu ne comprends pas le maître. Quel proverbe te dit de demander ?",
        "correctAnswer": "Ku laaj du réer",
        "options": [
          "Ku laaj du réer",
          "Benn loxo du tàccu",
          "Taw bi ngi ñëw",
          "Amul solo"
        ]
      },
      {
        "id": "wo-k2c3-q14",
        "type": "multiple-choice",
        "question": "How do you say \"Whoever asks does not get lost\" in Wolof?",
        "questionFr": "Comment dit-on « Qui demande ne se perd pas » en wolof ?",
        "correctAnswer": "Ku laaj du réer",
        "options": [
          "Ku laaj du réer",
          "Yoon",
          "Ku",
          "Du réer"
        ],
        "explain": "\"Ku laaj du réer\" = Whoever asks does not get lost.",
        "explainFr": "« Ku laaj du réer » = Qui demande ne se perd pas."
      },
      {
        "id": "wo-k2c3-q15",
        "type": "type-answer",
        "question": "Type \"Whoever, one who\" in Wolof",
        "questionFr": "Écris « Celui qui » en wolof",
        "correctAnswer": "Ku",
        "explain": "\"Ku\" = Whoever, one who.",
        "explainFr": "« Ku » = Celui qui."
      },
      {
        "id": "wo-k2c3-q16",
        "type": "multiple-choice",
        "question": "How do you say \"Whoever, one who\" in Wolof?",
        "questionFr": "Comment dit-on « Celui qui » en wolof ?",
        "correctAnswer": "Ku",
        "options": [
          "Ku laaj du réer",
          "Du réer",
          "Ku",
          "Laaj"
        ],
        "explain": "\"Ku\" = Whoever, one who.",
        "explainFr": "« Ku » = Celui qui."
      },
      {
        "id": "wo-k2c3-q17",
        "type": "multiple-choice",
        "question": "Which word means \"road, way\"?",
        "questionFr": "Quel mot veut dire « route, chemin » ?",
        "correctAnswer": "Yoon",
        "options": [
          "Yoon",
          "Loxo",
          "Kër",
          "Pénc"
        ]
      },
      {
        "id": "wo-k2c3-q18",
        "type": "multiple-choice",
        "question": "How do you say \"Road, way\" in Wolof?",
        "questionFr": "Comment dit-on « Route, chemin » en wolof ?",
        "correctAnswer": "Yoon",
        "options": [
          "Laaj",
          "Yoon",
          "Ku laaj du réer",
          "Ku"
        ],
        "explain": "\"Yoon\" = Road, way.",
        "explainFr": "« Yoon » = Route, chemin."
      },
      {
        "id": "wo-k2c3-q19",
        "type": "type-answer",
        "question": "Type \"To ask\" in Wolof",
        "questionFr": "Écris « Demander » en wolof",
        "correctAnswer": "Laaj",
        "explain": "\"Laaj\" = To ask.",
        "explainFr": "« Laaj » = Demander."
      },
      {
        "id": "wo-k2c3-q20",
        "type": "multiple-choice",
        "question": "How do you say \"To ask\" in Wolof?",
        "questionFr": "Comment dit-on « Demander » en wolof ?",
        "correctAnswer": "Laaj",
        "options": [
          "Nit",
          "Laaj",
          "Du réer",
          "Ku laaj du réer"
        ],
        "explain": "\"Laaj\" = To ask.",
        "explainFr": "« Laaj » = Demander."
      }
    ]
  },
  {
    "id": "wo-k2c-4",
    "stageId": "wolof-stage-2",
    "stage": 2,
    "section": 3,
    "lessonNumber": 4,
    "type": "vocabulary",
    "title": "Ndànk ndànk: patience, and each other",
    "titleFr": "Ndànk ndànk : la patience, et les autres",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k2c4-q1",
        "type": "multiple-choice",
        "question": "Maam: \"Ndànk ndànk mooy japp golo ci naay.\" What does it mean?",
        "questionFr": "Maam : « Ndànk ndànk mooy japp golo ci naay. » Que veut-il dire ?",
        "correctAnswer": "Patience gets things done",
        "options": [
          "Patience gets things done",
          "Monkeys are fast",
          "Walk in the bush",
          "Never catch animals"
        ],
        "correctAnswerFr": "La patience vient à bout de tout",
        "optionsFr": [
          "La patience vient à bout de tout",
          "Les singes sont rapides",
          "Marche dans la brousse",
          "N'attrape jamais d'animaux"
        ],
        "explain": "Slowly and quietly you catch even the clever monkey in the bush: be patient (muñal).",
        "explainFr": "Doucement et en silence, on attrape même le singe malin dans la brousse : sois patient (muñal).",
        "talk": {
          "who": "elder",
          "line": "Ndànk ndànk mooy japp golo ci naay."
        }
      },
      {
        "id": "wo-k2c4-q2",
        "type": "multiple-choice",
        "question": "What does \"Golo\" mean?",
        "questionFr": "Que veut dire « Golo » ?",
        "correctAnswer": "Monkey",
        "options": [
          "Monkey",
          "Be patient",
          "The bush",
          "Tree, medicine"
        ],
        "correctAnswerFr": "Singe",
        "optionsFr": [
          "Singe",
          "Sois patient",
          "La brousse",
          "Arbre, remède"
        ],
        "explain": "\"Golo\" = Monkey.",
        "explainFr": "« Golo » = Singe."
      },
      {
        "id": "wo-k2c4-q3",
        "type": "multiple-choice",
        "question": "What does \"Ndànk ndànk mooy japp golo ci naay\" mean?",
        "questionFr": "Que veut dire « Ndànk ndànk mooy japp golo ci naay » ?",
        "correctAnswer": "Slowly, slowly catches the monkey in the bush",
        "options": [
          "Be patient",
          "The bush",
          "Slowly, slowly catches the monkey in the bush",
          "A person is the remedy of a person"
        ],
        "correctAnswerFr": "Doucement, doucement, on attrape le singe dans la brousse",
        "optionsFr": [
          "Sois patient",
          "La brousse",
          "Doucement, doucement, on attrape le singe dans la brousse",
          "L'homme est le remède de l'homme"
        ],
        "explain": "\"Japp\" = catch, \"naay\" = the bush. Go quietly and patiently and you catch even the clever monkey.",
        "explainFr": "« Japp » = attraper, « naay » = la brousse. Va doucement et patiemment, et tu attrapes même le singe malin."
      },
      {
        "id": "wo-k2c4-q4",
        "type": "multiple-choice",
        "question": "What does \"Garab\" mean?",
        "questionFr": "Que veut dire « Garab » ?",
        "correctAnswer": "Tree, medicine",
        "options": [
          "The bush",
          "Be patient",
          "Tree, medicine",
          "A person is the remedy of a person"
        ],
        "correctAnswerFr": "Arbre, remède",
        "optionsFr": [
          "La brousse",
          "Sois patient",
          "Arbre, remède",
          "L'homme est le remède de l'homme"
        ],
        "explain": "\"Garab\" = Tree, medicine.",
        "explainFr": "« Garab » = Arbre, remède."
      },
      {
        "id": "wo-k2c4-q5",
        "type": "multiple-choice",
        "question": "Maam: \"Nit nittay garabam.\" What does it say?",
        "questionFr": "Maam : « Nit nittay garabam. » Que dit-il ?",
        "correctAnswer": "People need each other",
        "options": [
          "People need each other",
          "Trees are medicine",
          "Stay away from people",
          "Plant a tree"
        ],
        "correctAnswerFr": "Les gens ont besoin les uns des autres",
        "optionsFr": [
          "Les gens ont besoin les uns des autres",
          "Les arbres sont des remèdes",
          "Reste loin des gens",
          "Plante un arbre"
        ],
        "explain": "A person is the medicine of another person: we heal and help one another.",
        "explainFr": "L'homme est le remède de l'homme : on se soigne et on s'aide les uns les autres."
      },
      {
        "id": "wo-k2c4-q6",
        "type": "multiple-choice",
        "question": "What does \"Nit nittay garabam\" mean?",
        "questionFr": "Que veut dire « Nit nittay garabam » ?",
        "correctAnswer": "A person is the remedy of a person",
        "options": [
          "Monkey",
          "Be patient",
          "A person is the remedy of a person",
          "The bush"
        ],
        "correctAnswerFr": "L'homme est le remède de l'homme",
        "optionsFr": [
          "Singe",
          "Sois patient",
          "L'homme est le remède de l'homme",
          "La brousse"
        ],
        "explain": "\"Nit nittay garabam\" = A person is the remedy of a person.",
        "explainFr": "« Nit nittay garabam » = L'homme est le remède de l'homme."
      },
      {
        "id": "wo-k2c4-q7",
        "type": "multiple-choice",
        "question": "What does \"Muñal\" mean?",
        "questionFr": "Que veut dire « Muñal » ?",
        "correctAnswer": "Be patient",
        "options": [
          "The bush",
          "Be patient",
          "Monkey",
          "Slowly, slowly catches the monkey in the bush"
        ],
        "correctAnswerFr": "Sois patient",
        "optionsFr": [
          "La brousse",
          "Sois patient",
          "Singe",
          "Doucement, doucement, on attrape le singe dans la brousse"
        ],
        "explain": "\"Muñal\" = Be patient.",
        "explainFr": "« Muñal » = Sois patient."
      },
      {
        "id": "wo-k2c4-q8",
        "type": "multiple-choice",
        "question": "What does \"Naay\" mean?",
        "questionFr": "Que veut dire « Naay » ?",
        "correctAnswer": "The bush",
        "options": [
          "The bush",
          "Slowly, slowly catches the monkey in the bush",
          "Monkey",
          "A person is the remedy of a person"
        ],
        "correctAnswerFr": "La brousse",
        "optionsFr": [
          "La brousse",
          "Doucement, doucement, on attrape le singe dans la brousse",
          "Singe",
          "L'homme est le remède de l'homme"
        ],
        "explain": "\"Naay\" = The bush.",
        "explainFr": "« Naay » = La brousse."
      },
      {
        "id": "wo-k2c4-q9",
        "type": "multiple-choice",
        "question": "Do what Awa says: \"Taw bi ngi ñëw! Jëlal pañe bi.\"",
        "questionFr": "Fais ce que dit Awa : « Taw bi ngi ñëw! Jëlal pañe bi. »",
        "correctAnswer": "Pick up the basket",
        "options": [
          "Sit down",
          "Come here",
          "Bring water",
          "Pick up the basket"
        ],
        "correctAnswerFr": "Ramasse le panier",
        "optionsFr": [
          "Assieds-toi",
          "Viens ici",
          "Apporte de l'eau",
          "Ramasse le panier"
        ],
        "explain": "The rain is coming: help Awa with her basket.",
        "explainFr": "La pluie arrive : aide Awa avec son panier.",
        "act": {
          "scene": "obi",
          "line": "Taw bi ngi ñëw! Jëlal pañe bi.",
          "npc": "woman"
        }
      },
      {
        "id": "wo-k2c4-q10",
        "type": "multiple-choice",
        "question": "How do you say \"A person is the remedy of a person\" in Wolof?",
        "questionFr": "Comment dit-on « L'homme est le remède de l'homme » en wolof ?",
        "correctAnswer": "Nit nittay garabam",
        "options": [
          "Nit nittay garabam",
          "Garab",
          "Golo",
          "Naay"
        ],
        "explain": "\"Nit nittay garabam\" = A person is the remedy of a person.",
        "explainFr": "« Nit nittay garabam » = L'homme est le remède de l'homme."
      },
      {
        "id": "wo-k2c4-q11",
        "type": "type-answer",
        "question": "Type \"Monkey\" in Wolof",
        "questionFr": "Écris « Singe » en wolof",
        "correctAnswer": "Golo",
        "explain": "\"Golo\" = Monkey.",
        "explainFr": "« Golo » = Singe."
      },
      {
        "id": "wo-k2c4-q12",
        "type": "type-answer",
        "question": "Type \"A person is the remedy of a person\" in Wolof",
        "questionFr": "Écris « L'homme est le remède de l'homme » en wolof",
        "correctAnswer": "Nit nittay garabam",
        "explain": "\"Nit nittay garabam\" = A person is the remedy of a person.",
        "explainFr": "« Nit nittay garabam » = L'homme est le remède de l'homme."
      },
      {
        "id": "wo-k2c4-q13",
        "type": "multiple-choice",
        "question": "Moodu saves one coin a day and at last buys a football. Which proverb fits?",
        "questionFr": "Moodu met une pièce de côté chaque jour et achète enfin un ballon. Quel proverbe convient ?",
        "correctAnswer": "Ndànk ndànk mooy japp golo ci naay",
        "options": [
          "Ndànk ndànk mooy japp golo ci naay",
          "Ku laaj du réer",
          "Benn loxo du tàccu",
          "Taw bi ngi ñëw"
        ]
      },
      {
        "id": "wo-k2c4-q14",
        "type": "type-answer",
        "question": "Type \"Tree, medicine\" in Wolof",
        "questionFr": "Écris « Arbre, remède » en wolof",
        "correctAnswer": "Garab",
        "explain": "\"Garab\" = Tree, medicine.",
        "explainFr": "« Garab » = Arbre, remède."
      },
      {
        "id": "wo-k2c4-q15",
        "type": "multiple-choice",
        "question": "How do you say \"Tree, medicine\" in Wolof?",
        "questionFr": "Comment dit-on « Arbre, remède » en wolof ?",
        "correctAnswer": "Garab",
        "options": [
          "Naay",
          "Muñal",
          "Garab",
          "Golo"
        ],
        "explain": "\"Garab\" = Tree, medicine.",
        "explainFr": "« Garab » = Arbre, remède."
      },
      {
        "id": "wo-k2c4-q16",
        "type": "multiple-choice",
        "question": "How do you say \"Monkey\" in Wolof?",
        "questionFr": "Comment dit-on « Singe » en wolof ?",
        "correctAnswer": "Golo",
        "options": [
          "Naay",
          "Nit nittay garabam",
          "Golo",
          "Garab"
        ],
        "explain": "\"Golo\" = Monkey.",
        "explainFr": "« Golo » = Singe."
      },
      {
        "id": "wo-k2c4-q17",
        "type": "multiple-choice",
        "question": "Which word means \"monkey\"?",
        "questionFr": "Quel mot veut dire « singe » ?",
        "correctAnswer": "Golo",
        "options": [
          "Golo",
          "Garab",
          "Yoon",
          "Xel"
        ]
      },
      {
        "id": "wo-k2c4-q18",
        "type": "multiple-choice",
        "question": "How do you say \"Be patient\" in Wolof?",
        "questionFr": "Comment dit-on « Sois patient » en wolof ?",
        "correctAnswer": "Muñal",
        "options": [
          "Golo",
          "Muñal",
          "Ndànk ndànk mooy japp golo ci naay",
          "Nit nittay garabam"
        ],
        "explain": "\"Muñal\" = Be patient.",
        "explainFr": "« Muñal » = Sois patient."
      },
      {
        "id": "wo-k2c4-q19",
        "type": "multiple-choice",
        "question": "How do you say \"The bush\" in Wolof?",
        "questionFr": "Comment dit-on « La brousse » en wolof ?",
        "correctAnswer": "Naay",
        "options": [
          "Ndànk ndànk mooy japp golo ci naay",
          "Muñal",
          "Naay",
          "Golo"
        ],
        "explain": "\"Naay\" = The bush.",
        "explainFr": "« Naay » = La brousse."
      },
      {
        "id": "wo-k2c4-q20",
        "type": "multiple-choice",
        "question": "How do you say \"Slowly, slowly catches the monkey in the bush\" in Wolof?",
        "questionFr": "Comment dit-on « Doucement, doucement, on attrape le singe dans la brousse » en wolof ?",
        "correctAnswer": "Ndànk ndànk mooy japp golo ci naay",
        "options": [
          "Nit nittay garabam",
          "Ndànk ndànk mooy japp golo ci naay",
          "Muñal",
          "Golo"
        ],
        "explain": "\"Japp\" = catch, \"naay\" = the bush. Go quietly and patiently and you catch even the clever monkey.",
        "explainFr": "« Japp » = attraper, « naay » = la brousse. Va doucement et patiemment, et tu attrapes même le singe malin."
      }
    ]
  },
  {
    "id": "wo-k2c-5",
    "stageId": "wolof-stage-2",
    "stage": 2,
    "section": 3,
    "lessonNumber": 5,
    "type": "vocabulary",
    "title": "Revision: the proverbs chest",
    "titleFr": "Révision : le coffre des proverbes",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k2c5-q1",
        "type": "multiple-choice",
        "question": "How do you say \"Help\" in Wolof?",
        "questionFr": "Comment dit-on « Aide » en wolof ?",
        "correctAnswer": "Dimbali",
        "options": [
          "Benn loxo du tàccu",
          "Doole",
          "Ànd",
          "Dimbali"
        ],
        "explain": "\"Dimbali\" = Help.",
        "explainFr": "« Dimbali » = Aide."
      },
      {
        "id": "wo-k2c5-q2",
        "type": "multiple-choice",
        "question": "What does the proverb teach?",
        "questionFr": "Que nous apprend ce proverbe ?",
        "correctAnswer": "Together we are strong",
        "options": [
          "Together we are strong",
          "Stay alone",
          "Hands are strong",
          "Never help others"
        ],
        "correctAnswerFr": "Ensemble nous sommes forts",
        "optionsFr": [
          "Ensemble nous sommes forts",
          "Reste seul",
          "Les mains sont fortes",
          "N'aide jamais les autres"
        ],
        "explain": "One hand alone makes no sound: we need each other. \"Ànd\" = together.",
        "explainFr": "Une main seule ne fait pas de bruit : nous avons besoin les uns des autres. « Ànd » = ensemble."
      },
      {
        "id": "wo-k2c5-q3",
        "type": "multiple-choice",
        "question": "What does \"Nit nittay garabam\" mean?",
        "questionFr": "Que veut dire « Nit nittay garabam » ?",
        "correctAnswer": "A person is the remedy of a person",
        "options": [
          "Monkey",
          "Be patient",
          "A person is the remedy of a person",
          "The bush"
        ],
        "correctAnswerFr": "L'homme est le remède de l'homme",
        "optionsFr": [
          "Singe",
          "Sois patient",
          "L'homme est le remède de l'homme",
          "La brousse"
        ],
        "explain": "\"Nit nittay garabam\" = A person is the remedy of a person.",
        "explainFr": "« Nit nittay garabam » = L'homme est le remède de l'homme."
      },
      {
        "id": "wo-k2c5-q4",
        "type": "multiple-choice",
        "question": "What does \"Ndànk ndànk mooy japp golo ci naay\" mean?",
        "questionFr": "Que veut dire « Ndànk ndànk mooy japp golo ci naay » ?",
        "correctAnswer": "Slowly, slowly catches the monkey in the bush",
        "options": [
          "Be patient",
          "The bush",
          "Slowly, slowly catches the monkey in the bush",
          "A person is the remedy of a person"
        ],
        "correctAnswerFr": "Doucement, doucement, on attrape le singe dans la brousse",
        "optionsFr": [
          "Sois patient",
          "La brousse",
          "Doucement, doucement, on attrape le singe dans la brousse",
          "L'homme est le remède de l'homme"
        ],
        "explain": "\"Japp\" = catch, \"naay\" = the bush. Go quietly and patiently and you catch even the clever monkey.",
        "explainFr": "« Japp » = attraper, « naay » = la brousse. Va doucement et patiemment, et tu attrapes même le singe malin."
      },
      {
        "id": "wo-k2c5-q5",
        "type": "type-answer",
        "question": "Type \"A proverb, saying\" in Wolof",
        "questionFr": "Écris « Un proverbe » en wolof",
        "correctAnswer": "Léebu",
        "explain": "\"Léebu\" = a proverb; \"léeb\" = a folk tale.",
        "explainFr": "« Léebu » = un proverbe ; « léeb » = un conte."
      },
      {
        "id": "wo-k2c5-q6",
        "type": "multiple-choice",
        "question": "How do you say \"To clap\" in Wolof?",
        "questionFr": "Comment dit-on « Applaudir » en wolof ?",
        "correctAnswer": "Tàccu",
        "options": [
          "Tàccu",
          "Ànd",
          "Dimbali",
          "Doole"
        ],
        "explain": "\"Tàccu\" = To clap.",
        "explainFr": "« Tàccu » = Applaudir."
      },
      {
        "id": "wo-k2c5-q7",
        "type": "type-answer",
        "question": "Type \"Tree, medicine\" in Wolof",
        "questionFr": "Écris « Arbre, remède » en wolof",
        "correctAnswer": "Garab",
        "explain": "\"Garab\" = Tree, medicine.",
        "explainFr": "« Garab » = Arbre, remède."
      },
      {
        "id": "wo-k2c5-q8",
        "type": "type-answer",
        "question": "Type \"Road, way\" in Wolof",
        "questionFr": "Écris « Route, chemin » en wolof",
        "correctAnswer": "Yoon",
        "explain": "\"Yoon\" = Road, way.",
        "explainFr": "« Yoon » = Route, chemin."
      },
      {
        "id": "wo-k2c5-q9",
        "type": "type-answer",
        "question": "Type \"Monkey\" in Wolof",
        "questionFr": "Écris « Singe » en wolof",
        "correctAnswer": "Golo",
        "explain": "\"Golo\" = Monkey.",
        "explainFr": "« Golo » = Singe."
      },
      {
        "id": "wo-k2c5-q10",
        "type": "multiple-choice",
        "question": "Show Moodu the way. Tap the road.",
        "questionFr": "Montre le chemin à Moodu. Touche la route.",
        "correctAnswer": "Go straight on",
        "options": [
          "Go right",
          "Go left",
          "Go straight on",
          "Turn back"
        ],
        "correctAnswerFr": "Va tout droit",
        "optionsFr": [
          "Va à droite",
          "Va à gauche",
          "Va tout droit",
          "Fais demi-tour"
        ],
        "explain": "\"Laaj nga yoon wi\" = you asked the way: good! Go straight.",
        "explainFr": "« Laaj nga yoon wi » = tu as demandé le chemin : bien ! Va tout droit.",
        "place": {
          "kind": "road",
          "line": "Laaj nga yoon wi? Baax na! Jubal."
        }
      },
      {
        "id": "wo-k2c5-q11",
        "type": "multiple-choice",
        "question": "Do what Awa says: \"Kaay, nanu ànd liggéey.\"",
        "questionFr": "Fais ce que dit Awa : « Kaay, nanu ànd liggéey. »",
        "correctAnswer": "Come here",
        "options": [
          "Sit down",
          "Stand up",
          "Come here",
          "Pick up the basket"
        ],
        "correctAnswerFr": "Viens ici",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Viens ici",
          "Ramasse le panier"
        ],
        "explain": "\"Nanu ànd liggéey\" = let us work together.",
        "explainFr": "« Nanu ànd liggéey » = travaillons ensemble.",
        "act": {
          "scene": "obi",
          "line": "Kaay, nanu ànd liggéey.",
          "npc": "woman"
        }
      },
      {
        "id": "wo-k2c5-q12",
        "type": "type-answer",
        "question": "Type \"Strength\" in Wolof",
        "questionFr": "Écris « Force » en wolof",
        "correctAnswer": "Doole",
        "explain": "\"Doole\" = Strength.",
        "explainFr": "« Doole » = Force."
      },
      {
        "id": "wo-k2c5-q13",
        "type": "multiple-choice",
        "question": "What does \"Maam yi\" mean?",
        "questionFr": "Que veut dire « Maam yi » ?",
        "correctAnswer": "The ancestors",
        "options": [
          "The ancestors",
          "Mind, wisdom",
          "The words of the elders",
          "A proverb, saying"
        ],
        "correctAnswerFr": "Les ancêtres",
        "optionsFr": [
          "Les ancêtres",
          "Esprit, sagesse",
          "La parole des anciens",
          "Un proverbe"
        ],
        "explain": "\"Maam\" = grandparent; \"maam yi\" = the grandparents, the ancestors.",
        "explainFr": "« Maam » = grand-parent ; « maam yi » = les grands-parents, les ancêtres."
      },
      {
        "id": "wo-k2c5-q14",
        "type": "multiple-choice",
        "question": "Maam: \"Léebu yi, waxi maam yi lañu.\" What does he mean?",
        "questionFr": "Maam : « Léebu yi, waxi maam yi lañu. » Que veut-il dire ?",
        "correctAnswer": "Proverbs come from the ancestors",
        "options": [
          "Proverbs come from the ancestors",
          "Proverbs are for children only",
          "Proverbs are songs",
          "Proverbs are new"
        ],
        "correctAnswerFr": "Les proverbes viennent des ancêtres",
        "optionsFr": [
          "Les proverbes viennent des ancêtres",
          "Les proverbes sont pour les enfants",
          "Les proverbes sont des chansons",
          "Les proverbes sont nouveaux"
        ],
        "explain": "\"Waxi maam yi lañu\" = they are the words of the ancestors.",
        "explainFr": "« Waxi maam yi lañu » = ce sont les paroles des ancêtres."
      },
      {
        "id": "wo-k2c5-q15",
        "type": "multiple-choice",
        "question": "Do what Maam Ndiaye says: \"Toogal, déglul léebu bi.\"",
        "questionFr": "Fais ce que dit Maam Ndiaye : « Toogal, déglul léebu bi. »",
        "correctAnswer": "Sit down",
        "options": [
          "Sit down",
          "Stand up",
          "Come here",
          "Bring water"
        ],
        "correctAnswerFr": "Assieds-toi",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Viens ici",
          "Apporte de l'eau"
        ],
        "explain": "\"Toogal, déglul\" = sit and listen.",
        "explainFr": "« Toogal, déglul » = assieds-toi et écoute.",
        "act": {
          "scene": "obi",
          "line": "Toogal, déglul léebu bi.",
          "npc": "elder"
        }
      },
      {
        "id": "wo-k2c5-q16",
        "type": "multiple-choice",
        "question": "How do you say \"Does not get lost\" in Wolof?",
        "questionFr": "Comment dit-on « Ne se perd pas » en wolof ?",
        "correctAnswer": "Du réer",
        "options": [
          "Du réer",
          "Ku",
          "Laaj",
          "Yoon"
        ],
        "explain": "\"Du réer\" = Does not get lost.",
        "explainFr": "« Du réer » = Ne se perd pas."
      },
      {
        "id": "wo-k2c5-q17",
        "type": "multiple-choice",
        "question": "Do what Awa says: \"Taw bi ngi ñëw! Jëlal pañe bi.\"",
        "questionFr": "Fais ce que dit Awa : « Taw bi ngi ñëw! Jëlal pañe bi. »",
        "correctAnswer": "Pick up the basket",
        "options": [
          "Sit down",
          "Come here",
          "Bring water",
          "Pick up the basket"
        ],
        "correctAnswerFr": "Ramasse le panier",
        "optionsFr": [
          "Assieds-toi",
          "Viens ici",
          "Apporte de l'eau",
          "Ramasse le panier"
        ],
        "explain": "The rain is coming: help Awa with her basket.",
        "explainFr": "La pluie arrive : aide Awa avec son panier.",
        "act": {
          "scene": "obi",
          "line": "Taw bi ngi ñëw! Jëlal pañe bi.",
          "npc": "woman"
        }
      },
      {
        "id": "wo-k2c5-q18",
        "type": "multiple-choice",
        "question": "Which word means \"wisdom\"?",
        "questionFr": "Quel mot veut dire « sagesse » ?",
        "correctAnswer": "Xel",
        "options": [
          "Xel",
          "Ndox",
          "Sabar",
          "Pénc"
        ]
      },
      {
        "id": "wo-k2c5-q19",
        "type": "multiple-choice",
        "question": "What does \"Nit\" mean?",
        "questionFr": "Que veut dire « Nit » ?",
        "correctAnswer": "Person",
        "options": [
          "To ask",
          "Person",
          "Road, way",
          "Does not get lost"
        ],
        "correctAnswerFr": "Personne",
        "optionsFr": [
          "Demander",
          "Personne",
          "Route, chemin",
          "Ne se perd pas"
        ],
        "explain": "\"Nit\" = Person.",
        "explainFr": "« Nit » = Personne."
      },
      {
        "id": "wo-k2c5-q20",
        "type": "multiple-choice",
        "question": "How do you say \"To ask\" in Wolof?",
        "questionFr": "Comment dit-on « Demander » en wolof ?",
        "correctAnswer": "Laaj",
        "options": [
          "Nit",
          "Laaj",
          "Du réer",
          "Ku laaj du réer"
        ],
        "explain": "\"Laaj\" = To ask.",
        "explainFr": "« Laaj » = Demander."
      }
    ]
  },
  {
    "id": "wo-k2c-6",
    "stageId": "wolof-stage-2",
    "stage": 2,
    "section": 3,
    "lessonNumber": 6,
    "type": "vocabulary",
    "title": "Léebu ci guddi: proverbs at night",
    "titleFr": "Léebu ci guddi : des proverbes la nuit",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k2c6-q1",
        "type": "multiple-choice",
        "question": "Night at Maam's. He says \"Déglul léebu yi.\" What will he do?",
        "questionFr": "La nuit chez Maam. Il dit « Déglul léebu yi. » Que va-t-il faire ?",
        "correctAnswer": "Tell proverbs",
        "options": [
          "Tell proverbs",
          "Sleep",
          "Cook",
          "Leave"
        ],
        "correctAnswerFr": "Dire des proverbes",
        "optionsFr": [
          "Dire des proverbes",
          "Dormir",
          "Cuisiner",
          "Partir"
        ],
        "talk": {
          "who": "elder",
          "line": "Déglul léebu yi, sama doom."
        }
      },
      {
        "id": "wo-k2c6-q2",
        "type": "multiple-choice",
        "question": "What does \"Nit nittay garabam\" mean?",
        "questionFr": "Que veut dire « Nit nittay garabam » ?",
        "correctAnswer": "A person is the remedy of a person",
        "options": [
          "Monkey",
          "Be patient",
          "A person is the remedy of a person",
          "The bush"
        ],
        "correctAnswerFr": "L'homme est le remède de l'homme",
        "optionsFr": [
          "Singe",
          "Sois patient",
          "L'homme est le remède de l'homme",
          "La brousse"
        ],
        "explain": "\"Nit nittay garabam\" = A person is the remedy of a person.",
        "explainFr": "« Nit nittay garabam » = L'homme est le remède de l'homme."
      },
      {
        "id": "wo-k2c6-q3",
        "type": "multiple-choice",
        "question": "The whole street helps to fix Maam's roof. Which proverb fits?",
        "questionFr": "Toute la rue aide à réparer le toit de Maam. Quel proverbe convient ?",
        "correctAnswer": "Benn loxo du tàccu",
        "options": [
          "Benn loxo du tàccu",
          "Taw bi ngi ñëw",
          "Dama xiif",
          "Amul solo"
        ]
      },
      {
        "id": "wo-k2c6-q4",
        "type": "multiple-choice",
        "question": "Do what Maam Ndiaye says: \"Toogal, déglul.\"",
        "questionFr": "Fais ce que dit Maam Ndiaye : « Toogal, déglul. »",
        "correctAnswer": "Sit down",
        "options": [
          "Sit down",
          "Stand up",
          "Come here",
          "Bring water"
        ],
        "correctAnswerFr": "Assieds-toi",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Viens ici",
          "Apporte de l'eau"
        ],
        "explain": "Sit and listen.",
        "explainFr": "Assieds-toi et écoute.",
        "act": {
          "scene": "obi",
          "line": "Toogal, déglul.",
          "npc": "elder"
        }
      },
      {
        "id": "wo-k2c6-q5",
        "type": "multiple-choice",
        "question": "How do you say \"Tree, medicine\" in Wolof?",
        "questionFr": "Comment dit-on « Arbre, remède » en wolof ?",
        "correctAnswer": "Garab",
        "options": [
          "Naay",
          "Muñal",
          "Garab",
          "Golo"
        ],
        "explain": "\"Garab\" = Tree, medicine.",
        "explainFr": "« Garab » = Arbre, remède."
      },
      {
        "id": "wo-k2c6-q6",
        "type": "multiple-choice",
        "question": "What does \"Nit\" mean?",
        "questionFr": "Que veut dire « Nit » ?",
        "correctAnswer": "Person",
        "options": [
          "To ask",
          "Person",
          "Road, way",
          "Does not get lost"
        ],
        "correctAnswerFr": "Personne",
        "optionsFr": [
          "Demander",
          "Personne",
          "Route, chemin",
          "Ne se perd pas"
        ],
        "explain": "\"Nit\" = Person.",
        "explainFr": "« Nit » = Personne."
      },
      {
        "id": "wo-k2c6-q7",
        "type": "multiple-choice",
        "question": "Three friends build a stall together. Which proverb fits?",
        "questionFr": "Trois amis construisent un étal ensemble. Quel proverbe convient ?",
        "correctAnswer": "Benn loxo du tàccu",
        "options": [
          "Benn loxo du tàccu",
          "Ku laaj du réer",
          "Ndànk ndànk mooy japp golo ci naay",
          "Taw bi ngi ñëw"
        ]
      },
      {
        "id": "wo-k2c6-q8",
        "type": "multiple-choice",
        "question": "How do you say \"The ancestors\" in Wolof?",
        "questionFr": "Comment dit-on « Les ancêtres » en wolof ?",
        "correctAnswer": "Maam yi",
        "options": [
          "Mag ñi",
          "Maam yi",
          "Déglul",
          "Waxi mag"
        ],
        "explain": "\"Maam\" = grandparent; \"maam yi\" = the grandparents, the ancestors.",
        "explainFr": "« Maam » = grand-parent ; « maam yi » = les grands-parents, les ancêtres."
      },
      {
        "id": "wo-k2c6-q9",
        "type": "multiple-choice",
        "question": "What does \"Yoon\" mean?",
        "questionFr": "Que veut dire « Yoon » ?",
        "correctAnswer": "Road, way",
        "options": [
          "Person",
          "Whoever, one who",
          "Does not get lost",
          "Road, way"
        ],
        "correctAnswerFr": "Route, chemin",
        "optionsFr": [
          "Personne",
          "Celui qui",
          "Ne se perd pas",
          "Route, chemin"
        ],
        "explain": "\"Yoon\" = Road, way.",
        "explainFr": "« Yoon » = Route, chemin."
      },
      {
        "id": "wo-k2c6-q10",
        "type": "multiple-choice",
        "question": "Do what Maam Ndiaye says: \"Indil ndox.\"",
        "questionFr": "Fais ce que dit Maam Ndiaye : « Indil ndox. »",
        "correctAnswer": "Bring water",
        "options": [
          "Sit down",
          "Come here",
          "Bring water",
          "Pick up the basket"
        ],
        "correctAnswerFr": "Apporte de l'eau",
        "optionsFr": [
          "Assieds-toi",
          "Viens ici",
          "Apporte de l'eau",
          "Ramasse le panier"
        ],
        "explain": "Talking makes the elder thirsty.",
        "explainFr": "Parler donne soif à l'ancien.",
        "act": {
          "scene": "obi",
          "line": "Indil ndox.",
          "npc": "elder"
        }
      },
      {
        "id": "wo-k2c6-q11",
        "type": "multiple-choice",
        "question": "How do you say \"Work\" in Wolof?",
        "questionFr": "Comment dit-on « Travail » en wolof ?",
        "correctAnswer": "Liggéey",
        "options": [
          "Liggéey",
          "Tàccu",
          "Benn loxo du tàccu",
          "Ànd"
        ],
        "explain": "\"Liggéey\" = Work.",
        "explainFr": "« Liggéey » = Travail."
      },
      {
        "id": "wo-k2c6-q12",
        "type": "type-answer",
        "question": "Type \"To clap\" in Wolof",
        "questionFr": "Écris « Applaudir » en wolof",
        "correctAnswer": "Tàccu",
        "explain": "\"Tàccu\" = To clap.",
        "explainFr": "« Tàccu » = Applaudir."
      },
      {
        "id": "wo-k2c6-q13",
        "type": "multiple-choice",
        "question": "You are new in Thiès and ask people the way. Which proverb fits?",
        "questionFr": "Tu es nouveau à Thiès et tu demandes le chemin. Quel proverbe convient ?",
        "correctAnswer": "Ku laaj du réer",
        "options": [
          "Ku laaj du réer",
          "Benn loxo du tàccu",
          "Ndànk ndànk mooy japp golo ci naay",
          "Amul solo"
        ]
      },
      {
        "id": "wo-k2c6-q14",
        "type": "type-answer",
        "question": "Type \"The ancestors\" in Wolof",
        "questionFr": "Écris « Les ancêtres » en wolof",
        "correctAnswer": "Maam yi",
        "explain": "\"Maam\" = grandparent; \"maam yi\" = the grandparents, the ancestors.",
        "explainFr": "« Maam » = grand-parent ; « maam yi » = les grands-parents, les ancêtres."
      },
      {
        "id": "wo-k2c6-q15",
        "type": "multiple-choice",
        "question": "What does \"Mag ñi\" mean?",
        "questionFr": "Que veut dire « Mag ñi » ?",
        "correctAnswer": "The elders",
        "options": [
          "The ancestors",
          "A proverb, saying",
          "The elders",
          "The words of the elders"
        ],
        "correctAnswerFr": "Les anciens",
        "optionsFr": [
          "Les ancêtres",
          "Un proverbe",
          "Les anciens",
          "La parole des anciens"
        ],
        "explain": "\"Mag ñi\" = The elders.",
        "explainFr": "« Mag ñi » = Les anciens."
      },
      {
        "id": "wo-k2c6-q16",
        "type": "multiple-choice",
        "question": "Awa learns a few new words every day, and now she reads whole books. Which proverb fits?",
        "questionFr": "Awa apprend quelques mots chaque jour, et maintenant elle lit des livres entiers. Quel proverbe convient ?",
        "correctAnswer": "Ndànk ndànk mooy japp golo ci naay",
        "options": [
          "Ndànk ndànk mooy japp golo ci naay",
          "Ku laaj du réer",
          "Dama xiif",
          "Fan nga jëm"
        ]
      },
      {
        "id": "wo-k2c6-q17",
        "type": "multiple-choice",
        "question": "What does \"Du réer\" mean?",
        "questionFr": "Que veut dire « Du réer » ?",
        "correctAnswer": "Does not get lost",
        "options": [
          "Person",
          "Whoever, one who",
          "Does not get lost",
          "Whoever asks does not get lost"
        ],
        "correctAnswerFr": "Ne se perd pas",
        "optionsFr": [
          "Personne",
          "Celui qui",
          "Ne se perd pas",
          "Qui demande ne se perd pas"
        ],
        "explain": "\"Du réer\" = Does not get lost.",
        "explainFr": "« Du réer » = Ne se perd pas."
      },
      {
        "id": "wo-k2c6-q18",
        "type": "multiple-choice",
        "question": "What does \"Benn loxo du tàccu\" mean?",
        "questionFr": "Que veut dire « Benn loxo du tàccu » ?",
        "correctAnswer": "One hand cannot clap",
        "options": [
          "One hand cannot clap",
          "Help",
          "Strength",
          "Work"
        ],
        "correctAnswerFr": "Une seule main ne peut pas applaudir",
        "optionsFr": [
          "Une seule main ne peut pas applaudir",
          "Aide",
          "Force",
          "Travail"
        ],
        "explain": "\"Du\" = does not, cannot.",
        "explainFr": "« Du » = ne ... pas, ne peut pas."
      },
      {
        "id": "wo-k2c6-q19",
        "type": "multiple-choice",
        "question": "What does the proverb teach?",
        "questionFr": "Que nous apprend ce proverbe ?",
        "correctAnswer": "Asking questions is wise",
        "options": [
          "Asking questions is wise",
          "Questions are rude",
          "Walk fast",
          "Only elders can ask"
        ],
        "correctAnswerFr": "Poser des questions est sage",
        "optionsFr": [
          "Poser des questions est sage",
          "Les questions sont impolies",
          "Marche vite",
          "Seuls les anciens peuvent demander"
        ]
      },
      {
        "id": "wo-k2c6-q20",
        "type": "multiple-choice",
        "question": "How do you say \"Whoever asks does not get lost\" in Wolof?",
        "questionFr": "Comment dit-on « Qui demande ne se perd pas » en wolof ?",
        "correctAnswer": "Ku laaj du réer",
        "options": [
          "Ku laaj du réer",
          "Yoon",
          "Ku",
          "Du réer"
        ],
        "explain": "\"Ku laaj du réer\" = Whoever asks does not get lost.",
        "explainFr": "« Ku laaj du réer » = Qui demande ne se perd pas."
      }
    ]
  },
  {
    "id": "wo-k2c-7",
    "stageId": "wolof-stage-2",
    "stage": 2,
    "section": 3,
    "lessonNumber": 7,
    "type": "vocabulary",
    "title": "The proverbs test",
    "titleFr": "L'épreuve des proverbes",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k2c7-q1",
        "type": "multiple-choice",
        "question": "The proverbs test. Maam: \"Benn loxo...\" Finish it.",
        "questionFr": "L'épreuve des proverbes. Maam : « Benn loxo... » Termine-le.",
        "correctAnswer": "Benn loxo du tàccu",
        "options": [
          "Benn loxo du tàccu",
          "Benn loxo du réer",
          "Benn loxo mooy japp golo",
          "Benn loxo ci naay"
        ],
        "talk": {
          "who": "elder",
          "line": "Benn loxo..."
        }
      },
      {
        "id": "wo-k2c7-m1",
        "type": "multiple-choice",
        "question": "What does \"Garab\" mean?",
        "questionFr": "Que veut dire « Garab » ?",
        "correctAnswer": "Tree, medicine",
        "options": [
          "The bush",
          "Be patient",
          "Tree, medicine",
          "A person is the remedy of a person"
        ],
        "correctAnswerFr": "Arbre, remède",
        "optionsFr": [
          "La brousse",
          "Sois patient",
          "Arbre, remède",
          "L'homme est le remède de l'homme"
        ],
        "explain": "\"Garab\" = Tree, medicine.",
        "explainFr": "« Garab » = Arbre, remède."
      },
      {
        "id": "wo-k2c7-m2",
        "type": "multiple-choice",
        "question": "What does \"Ku laaj du réer\" mean?",
        "questionFr": "Que veut dire « Ku laaj du réer » ?",
        "correctAnswer": "Whoever asks does not get lost",
        "options": [
          "Whoever asks does not get lost",
          "Road, way",
          "To ask",
          "Does not get lost"
        ],
        "correctAnswerFr": "Qui demande ne se perd pas",
        "optionsFr": [
          "Qui demande ne se perd pas",
          "Route, chemin",
          "Demander",
          "Ne se perd pas"
        ],
        "explain": "\"Ku laaj du réer\" = Whoever asks does not get lost.",
        "explainFr": "« Ku laaj du réer » = Qui demande ne se perd pas."
      },
      {
        "id": "wo-k2c7-m3",
        "type": "multiple-choice",
        "question": "Do what Maam Ndiaye says: \"Toogal, déglul.\"",
        "questionFr": "Fais ce que dit Maam Ndiaye : « Toogal, déglul. »",
        "correctAnswer": "Sit down",
        "options": [
          "Sit down",
          "Stand up",
          "Come here",
          "Bring water"
        ],
        "correctAnswerFr": "Assieds-toi",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Viens ici",
          "Apporte de l'eau"
        ],
        "explain": "Sit and listen.",
        "explainFr": "Assieds-toi et écoute.",
        "act": {
          "scene": "obi",
          "line": "Toogal, déglul.",
          "npc": "elder"
        }
      },
      {
        "id": "wo-k2c7-m4",
        "type": "multiple-choice",
        "question": "How do you say \"Whoever, one who\" in Wolof?",
        "questionFr": "Comment dit-on « Celui qui » en wolof ?",
        "correctAnswer": "Ku",
        "options": [
          "Ku laaj du réer",
          "Du réer",
          "Ku",
          "Laaj"
        ],
        "explain": "\"Ku\" = Whoever, one who.",
        "explainFr": "« Ku » = Celui qui."
      },
      {
        "id": "wo-k2c7-m5",
        "type": "multiple-choice",
        "question": "Do what Maam Ndiaye says: \"Indil ndox.\"",
        "questionFr": "Fais ce que dit Maam Ndiaye : « Indil ndox. »",
        "correctAnswer": "Bring water",
        "options": [
          "Sit down",
          "Come here",
          "Bring water",
          "Pick up the basket"
        ],
        "correctAnswerFr": "Apporte de l'eau",
        "optionsFr": [
          "Assieds-toi",
          "Viens ici",
          "Apporte de l'eau",
          "Ramasse le panier"
        ],
        "explain": "Talking makes the elder thirsty.",
        "explainFr": "Parler donne soif à l'ancien.",
        "act": {
          "scene": "obi",
          "line": "Indil ndox.",
          "npc": "elder"
        }
      },
      {
        "id": "wo-k2c7-m6",
        "type": "multiple-choice",
        "question": "How do you say \"Together, go along with\" in Wolof?",
        "questionFr": "Comment dit-on « Ensemble, accompagner » en wolof ?",
        "correctAnswer": "Ànd",
        "options": [
          "Ànd",
          "Liggéey",
          "Tàccu",
          "Doole"
        ],
        "explain": "\"Ànd\" = Together, go along with.",
        "explainFr": "« Ànd » = Ensemble, accompagner."
      },
      {
        "id": "wo-k2c7-m7",
        "type": "multiple-choice",
        "question": "What does \"Naay\" mean?",
        "questionFr": "Que veut dire « Naay » ?",
        "correctAnswer": "The bush",
        "options": [
          "The bush",
          "Slowly, slowly catches the monkey in the bush",
          "Monkey",
          "A person is the remedy of a person"
        ],
        "correctAnswerFr": "La brousse",
        "optionsFr": [
          "La brousse",
          "Doucement, doucement, on attrape le singe dans la brousse",
          "Singe",
          "L'homme est le remède de l'homme"
        ],
        "explain": "\"Naay\" = The bush.",
        "explainFr": "« Naay » = La brousse."
      },
      {
        "id": "wo-k2c7-m8",
        "type": "multiple-choice",
        "question": "What does \"Muñal\" mean?",
        "questionFr": "Que veut dire « Muñal » ?",
        "correctAnswer": "Be patient",
        "options": [
          "The bush",
          "Be patient",
          "Monkey",
          "Slowly, slowly catches the monkey in the bush"
        ],
        "correctAnswerFr": "Sois patient",
        "optionsFr": [
          "La brousse",
          "Sois patient",
          "Singe",
          "Doucement, doucement, on attrape le singe dans la brousse"
        ],
        "explain": "\"Muñal\" = Be patient.",
        "explainFr": "« Muñal » = Sois patient."
      },
      {
        "id": "wo-k2c7-m9",
        "type": "multiple-choice",
        "question": "How do you say \"Slowly, slowly catches the monkey in the bush\" in Wolof?",
        "questionFr": "Comment dit-on « Doucement, doucement, on attrape le singe dans la brousse » en wolof ?",
        "correctAnswer": "Ndànk ndànk mooy japp golo ci naay",
        "options": [
          "Nit nittay garabam",
          "Ndànk ndànk mooy japp golo ci naay",
          "Muñal",
          "Golo"
        ],
        "explain": "\"Japp\" = catch, \"naay\" = the bush. Go quietly and patiently and you catch even the clever monkey.",
        "explainFr": "« Japp » = attraper, « naay » = la brousse. Va doucement et patiemment, et tu attrapes même le singe malin."
      },
      {
        "id": "wo-k2c7-m10",
        "type": "type-answer",
        "question": "Type \"To ask\" in Wolof",
        "questionFr": "Écris « Demander » en wolof",
        "correctAnswer": "Laaj",
        "explain": "\"Laaj\" = To ask.",
        "explainFr": "« Laaj » = Demander."
      },
      {
        "id": "wo-k2c7-m11",
        "type": "multiple-choice",
        "question": "What does \"Xel\" mean?",
        "questionFr": "Que veut dire « Xel » ?",
        "correctAnswer": "Mind, wisdom",
        "options": [
          "Listen",
          "The ancestors",
          "Mind, wisdom",
          "The words of the elders"
        ],
        "correctAnswerFr": "Esprit, sagesse",
        "optionsFr": [
          "Écoute",
          "Les ancêtres",
          "Esprit, sagesse",
          "La parole des anciens"
        ],
        "explain": "\"Xel\" = Mind, wisdom.",
        "explainFr": "« Xel » = Esprit, sagesse."
      },
      {
        "id": "wo-k2c7-m12",
        "type": "multiple-choice",
        "question": "What does \"Ànd\" mean?",
        "questionFr": "Que veut dire « Ànd » ?",
        "correctAnswer": "Together, go along with",
        "options": [
          "Strength",
          "Together, go along with",
          "To clap",
          "One hand cannot clap"
        ],
        "correctAnswerFr": "Ensemble, accompagner",
        "optionsFr": [
          "Force",
          "Ensemble, accompagner",
          "Applaudir",
          "Une seule main ne peut pas applaudir"
        ],
        "explain": "\"Ànd\" = Together, go along with.",
        "explainFr": "« Ànd » = Ensemble, accompagner."
      },
      {
        "id": "wo-k2c7-m13",
        "type": "type-answer",
        "question": "Type \"Together, go along with\" in Wolof",
        "questionFr": "Écris « Ensemble, accompagner » en wolof",
        "correctAnswer": "Ànd",
        "explain": "\"Ànd\" = Together, go along with.",
        "explainFr": "« Ànd » = Ensemble, accompagner."
      },
      {
        "id": "wo-k2c7-m14",
        "type": "multiple-choice",
        "question": "How do you say \"The ancestors\" in Wolof?",
        "questionFr": "Comment dit-on « Les ancêtres » en wolof ?",
        "correctAnswer": "Maam yi",
        "options": [
          "Mag ñi",
          "Maam yi",
          "Déglul",
          "Waxi mag"
        ],
        "explain": "\"Maam\" = grandparent; \"maam yi\" = the grandparents, the ancestors.",
        "explainFr": "« Maam » = grand-parent ; « maam yi » = les grands-parents, les ancêtres."
      },
      {
        "id": "wo-k2c7-m15",
        "type": "multiple-choice",
        "question": "What does \"Waxi mag\" mean?",
        "questionFr": "Que veut dire « Waxi mag » ?",
        "correctAnswer": "The words of the elders",
        "options": [
          "The elders",
          "A proverb, saying",
          "The words of the elders",
          "The ancestors"
        ],
        "correctAnswerFr": "La parole des anciens",
        "optionsFr": [
          "Les anciens",
          "Un proverbe",
          "La parole des anciens",
          "Les ancêtres"
        ],
        "explain": "\"Waxi mag\" = The words of the elders.",
        "explainFr": "« Waxi mag » = La parole des anciens."
      },
      {
        "id": "wo-k2c7-m16",
        "type": "type-answer",
        "question": "Type \"To clap\" in Wolof",
        "questionFr": "Écris « Applaudir » en wolof",
        "correctAnswer": "Tàccu",
        "explain": "\"Tàccu\" = To clap.",
        "explainFr": "« Tàccu » = Applaudir."
      },
      {
        "id": "wo-k2c7-m17",
        "type": "type-answer",
        "question": "Type \"Road, way\" in Wolof",
        "questionFr": "Écris « Route, chemin » en wolof",
        "correctAnswer": "Yoon",
        "explain": "\"Yoon\" = Road, way.",
        "explainFr": "« Yoon » = Route, chemin."
      },
      {
        "id": "wo-k2c7-m18",
        "type": "multiple-choice",
        "question": "What does \"Déglul\" mean?",
        "questionFr": "Que veut dire « Déglul » ?",
        "correctAnswer": "Listen",
        "options": [
          "The ancestors",
          "The elders",
          "A proverb, saying",
          "Listen"
        ],
        "correctAnswerFr": "Écoute",
        "optionsFr": [
          "Les ancêtres",
          "Les anciens",
          "Un proverbe",
          "Écoute"
        ],
        "explain": "\"Déglul\" = Listen.",
        "explainFr": "« Déglul » = Écoute."
      },
      {
        "id": "wo-k2c7-q20",
        "type": "multiple-choice",
        "question": "Maam: \"Am nga xel!\" What does he say?",
        "questionFr": "Maam : « Am nga xel ! » Que dit-il ?",
        "correctAnswer": "You have wisdom!",
        "options": [
          "You have wisdom!",
          "You are late!",
          "You are a monkey!",
          "You forgot!"
        ],
        "correctAnswerFr": "Tu as de la sagesse !",
        "optionsFr": [
          "Tu as de la sagesse !",
          "Tu es en retard !",
          "Tu es un singe !",
          "Tu as oublié !"
        ],
        "explain": "\"Am nga\" = you have, \"xel\" = mind, wisdom.",
        "explainFr": "« Am nga » = tu as, « xel » = esprit, sagesse.",
        "talk": {
          "who": "elder",
          "line": "Am nga xel, sama doom!",
          "wave": true
        }
      }
    ]
  },
  // <<< stage-2
  // >>> stage-3 (art/lessons/wolof_stage3.py)
  {
    "id": "wo-k3a-1",
    "stageId": "wolof-stage-3",
    "lessonNumber": 1,
    "type": "vocabulary",
    "title": "Lekkool: at school",
    "titleFr": "Lekkool : à l'école",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k3a1-q1",
        "type": "multiple-choice",
        "question": "Do what the teacher says: \"Jógleen!\"",
        "questionFr": "Fais ce que dit l'enseignant : « Jógleen! »",
        "correctAnswer": "Stand up",
        "options": [
          "Sit down",
          "Stand up",
          "Point at the board",
          "Open your book"
        ],
        "correctAnswerFr": "Lève-toi",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Montre le tableau",
          "Ouvre ton livre"
        ],
        "explain": "Class starts: \"Jógleen!\" = stand up (all of you). Tap yourself.",
        "explainFr": "La classe commence : « Jógleen ! » = levez-vous. Touche-toi.",
        "act": {
          "scene": "school",
          "line": "Jógleen!"
        }
      },
      {
        "id": "wo-k3a1-q2",
        "type": "multiple-choice",
        "question": "What does \"Jàngalekat\" mean?",
        "questionFr": "Que veut dire « Jàngalekat » ?",
        "correctAnswer": "Teacher",
        "options": [
          "Bag",
          "Class, classroom",
          "Pupil, student",
          "Teacher"
        ],
        "correctAnswerFr": "Enseignant(e)",
        "optionsFr": [
          "Sac",
          "Classe",
          "Élève",
          "Enseignant(e)"
        ],
        "explain": "\"Jàngalekat\" = teacher: jàng = learn, jàngal = teach, -kat = the one who does it.",
        "explainFr": "« Jàngalekat » = enseignant : jàng = apprendre, jàngal = enseigner, -kat = celui qui le fait."
      },
      {
        "id": "wo-k3a1-q3",
        "type": "multiple-choice",
        "question": "The class greets the teacher in the morning. What do they say?",
        "questionFr": "La classe salue l'enseignant le matin. Que dit-elle ?",
        "correctAnswer": "Salaam aleekum, jàngalekat",
        "options": [
          "Salaam aleekum, jàngalekat",
          "Ba beneen yoon",
          "Fanaanal jàmm",
          "Déedéet"
        ],
        "explain": "The class stands and greets together; the teacher answers \"Maalekum salaam\".",
        "explainFr": "La classe se lève et salue ensemble ; l'enseignant répond « Maalekum salaam »."
      },
      {
        "id": "wo-k3a1-q4",
        "type": "multiple-choice",
        "question": "What does \"Ndongo\" mean?",
        "questionFr": "Que veut dire « Ndongo » ?",
        "correctAnswer": "Pupil, student",
        "options": [
          "Pupil, student",
          "Teacher",
          "Board",
          "School"
        ],
        "correctAnswerFr": "Élève",
        "optionsFr": [
          "Élève",
          "Enseignant(e)",
          "Tableau",
          "École"
        ],
        "explain": "\"Ndongo\" = Pupil, student.",
        "explainFr": "« Ndongo » = Élève."
      },
      {
        "id": "wo-k3a1-q5",
        "type": "multiple-choice",
        "question": "Do what the teacher says: \"Toogleen.\"",
        "questionFr": "Fais ce que dit l'enseignant : « Toogleen. »",
        "correctAnswer": "Sit down",
        "options": [
          "Sit down",
          "Stand up",
          "Take your bag",
          "Wipe the board"
        ],
        "correctAnswerFr": "Assieds-toi",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Prends ton sac",
          "Efface le tableau"
        ],
        "explain": "\"Toogleen\" = sit down (all of you). Tap your bench.",
        "explainFr": "« Toogleen » = asseyez-vous. Touche ton banc.",
        "act": {
          "scene": "school",
          "line": "Toogleen.",
          "start": {
            "seated": false
          }
        }
      },
      {
        "id": "wo-k3a1-q6",
        "type": "multiple-choice",
        "question": "What does \"Saku\" mean?",
        "questionFr": "Que veut dire « Saku » ?",
        "correctAnswer": "Bag",
        "options": [
          "Class, classroom",
          "Board",
          "Teacher",
          "Bag"
        ],
        "correctAnswerFr": "Sac",
        "optionsFr": [
          "Classe",
          "Tableau",
          "Enseignant(e)",
          "Sac"
        ],
        "explain": "\"Saku\" = Bag.",
        "explainFr": "« Saku » = Sac."
      },
      {
        "id": "wo-k3a1-q7",
        "type": "multiple-choice",
        "question": "What does \"Tablo\" mean?",
        "questionFr": "Que veut dire « Tablo » ?",
        "correctAnswer": "Board",
        "options": [
          "Class, classroom",
          "Bag",
          "School",
          "Board"
        ],
        "correctAnswerFr": "Tableau",
        "optionsFr": [
          "Classe",
          "Sac",
          "École",
          "Tableau"
        ],
        "explain": "\"Tablo\" comes from French \"tableau\": Wolof takes many school words from French.",
        "explainFr": "« Tablo » vient du français « tableau » : le wolof prend beaucoup de mots d'école au français."
      },
      {
        "id": "wo-k3a1-q8",
        "type": "multiple-choice",
        "question": "Do what the teacher says: \"Jëlal sa saku.\"",
        "questionFr": "Fais ce que dit l'enseignant : « Jëlal sa saku. »",
        "correctAnswer": "Take your bag",
        "options": [
          "Sit down",
          "Stand up",
          "Take your bag",
          "Write your name on the board"
        ],
        "correctAnswerFr": "Prends ton sac",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Prends ton sac",
          "Écris ton nom au tableau"
        ],
        "explain": "\"Jëlal\" = take, \"sa saku\" = your bag.",
        "explainFr": "« Jëlal » = prends, « sa saku » = ton sac.",
        "act": {
          "scene": "school",
          "line": "Jëlal sa saku."
        }
      },
      {
        "id": "wo-k3a1-q9",
        "type": "multiple-choice",
        "question": "What does \"Téere\" mean?",
        "questionFr": "Que veut dire « Téere » ?",
        "correctAnswer": "Book",
        "options": [
          "Class, classroom",
          "Book",
          "Teacher",
          "Board"
        ],
        "correctAnswerFr": "Livre",
        "optionsFr": [
          "Classe",
          "Livre",
          "Enseignant(e)",
          "Tableau"
        ],
        "explain": "\"Téere\" = Book.",
        "explainFr": "« Téere » = Livre."
      },
      {
        "id": "wo-k3a1-q10",
        "type": "multiple-choice",
        "question": "What does \"Klaas\" mean?",
        "questionFr": "Que veut dire « Klaas » ?",
        "correctAnswer": "Class, classroom",
        "options": [
          "Class, classroom",
          "Board",
          "Pupil, student",
          "School"
        ],
        "correctAnswerFr": "Classe",
        "optionsFr": [
          "Classe",
          "Tableau",
          "Élève",
          "École"
        ],
        "explain": "\"Klaas\" = Class, classroom.",
        "explainFr": "« Klaas » = Classe."
      },
      {
        "id": "wo-k3a1-q11",
        "type": "multiple-choice",
        "question": "Do what the teacher says: \"Joxoñal tablo bi.\"",
        "questionFr": "Fais ce que dit l'enseignant : « Joxoñal tablo bi. »",
        "correctAnswer": "Point at the board",
        "options": [
          "Sit down",
          "Stand up",
          "Point at the board",
          "Wipe the board"
        ],
        "correctAnswerFr": "Montre le tableau",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Montre le tableau",
          "Efface le tableau"
        ],
        "explain": "\"Joxoñ\" = point with the finger.",
        "explainFr": "« Joxoñ » = montrer du doigt.",
        "act": {
          "scene": "school",
          "line": "Joxoñal tablo bi."
        }
      },
      {
        "id": "wo-k3a1-q12",
        "type": "multiple-choice",
        "question": "What does \"Lekkool\" mean?",
        "questionFr": "Que veut dire « Lekkool » ?",
        "correctAnswer": "School",
        "options": [
          "Bag",
          "School",
          "Pupil, student",
          "Teacher"
        ],
        "correctAnswerFr": "École",
        "optionsFr": [
          "Sac",
          "École",
          "Élève",
          "Enseignant(e)"
        ],
        "explain": "\"Lekkool\" = School.",
        "explainFr": "« Lekkool » = École."
      },
      {
        "id": "wo-k3a1-q13",
        "type": "multiple-choice",
        "question": "How do you say \"Pupil, student\" in Wolof?",
        "questionFr": "Comment dit-on « Élève » en wolof ?",
        "correctAnswer": "Ndongo",
        "options": [
          "Lekkool",
          "Klaas",
          "Ndongo",
          "Tablo"
        ],
        "explain": "\"Ndongo\" = Pupil, student.",
        "explainFr": "« Ndongo » = Élève."
      },
      {
        "id": "wo-k3a1-q14",
        "type": "multiple-choice",
        "question": "Do what the teacher says: \"Fompal tablo bi.\"",
        "questionFr": "Fais ce que dit l'enseignant : « Fompal tablo bi. »",
        "correctAnswer": "Wipe the board",
        "options": [
          "Sit down",
          "Take your bag",
          "Wipe the board",
          "Open your book"
        ],
        "correctAnswerFr": "Efface le tableau",
        "optionsFr": [
          "Assieds-toi",
          "Prends ton sac",
          "Efface le tableau",
          "Ouvre ton livre"
        ],
        "explain": "\"Fomp\" = wipe. Fetch the duster from the table.",
        "explainFr": "« Fomp » = essuyer. Va chercher la brosse.",
        "act": {
          "scene": "school",
          "line": "Fompal tablo bi."
        }
      },
      {
        "id": "wo-k3a1-q15",
        "type": "multiple-choice",
        "question": "How do you say \"Board\" in Wolof?",
        "questionFr": "Comment dit-on « Tableau » en wolof ?",
        "correctAnswer": "Tablo",
        "options": [
          "Lekkool",
          "Tablo",
          "Téere",
          "Klaas"
        ],
        "explain": "\"Tablo\" comes from French \"tableau\": Wolof takes many school words from French.",
        "explainFr": "« Tablo » vient du français « tableau » : le wolof prend beaucoup de mots d'école au français."
      },
      {
        "id": "wo-k3a1-q16",
        "type": "multiple-choice",
        "question": "How do you say \"Book\" in Wolof?",
        "questionFr": "Comment dit-on « Livre » en wolof ?",
        "correctAnswer": "Téere",
        "options": [
          "Lekkool",
          "Ndongo",
          "Saku",
          "Téere"
        ],
        "explain": "\"Téere\" = Book.",
        "explainFr": "« Téere » = Livre."
      },
      {
        "id": "wo-k3a1-q17",
        "type": "multiple-choice",
        "question": "Do what the teacher says: \"Bindal sa tur ci tablo bi.\"",
        "questionFr": "Fais ce que dit l'enseignant : « Bindal sa tur ci tablo bi. »",
        "correctAnswer": "Write your name on the board",
        "options": [
          "Sit down",
          "Stand up",
          "Wipe the board",
          "Write your name on the board"
        ],
        "correctAnswerFr": "Écris ton nom au tableau",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Efface le tableau",
          "Écris ton nom au tableau"
        ],
        "explain": "\"Bindal\" = write, \"sa tur\" = your name, \"ci tablo bi\" = on the board.",
        "explainFr": "« Bindal » = écris, « sa tur » = ton nom, « ci tablo bi » = au tableau.",
        "act": {
          "scene": "school",
          "line": "Bindal sa tur ci tablo bi.",
          "start": {
            "board": "clean"
          }
        }
      },
      {
        "id": "wo-k3a1-q18",
        "type": "multiple-choice",
        "question": "How do you say \"Bag\" in Wolof?",
        "questionFr": "Comment dit-on « Sac » en wolof ?",
        "correctAnswer": "Saku",
        "options": [
          "Ndongo",
          "Saku",
          "Lekkool",
          "Téere"
        ],
        "explain": "\"Saku\" = Bag.",
        "explainFr": "« Saku » = Sac."
      },
      {
        "id": "wo-k3a1-q19",
        "type": "multiple-choice",
        "question": "How do you say \"Teacher\" in Wolof?",
        "questionFr": "Comment dit-on « Enseignant(e) » en wolof ?",
        "correctAnswer": "Jàngalekat",
        "options": [
          "Saku",
          "Jàngalekat",
          "Téere",
          "Tablo"
        ],
        "explain": "\"Jàngalekat\" = teacher: jàng = learn, jàngal = teach, -kat = the one who does it.",
        "explainFr": "« Jàngalekat » = enseignant : jàng = apprendre, jàngal = enseigner, -kat = celui qui le fait."
      },
      {
        "id": "wo-k3a1-q20",
        "type": "multiple-choice",
        "question": "Do what the teacher says: \"Ubbil sa téere.\"",
        "questionFr": "Fais ce que dit l'enseignant : « Ubbil sa téere. »",
        "correctAnswer": "Open your book",
        "options": [
          "Sit down",
          "Stand up",
          "Point at the board",
          "Open your book"
        ],
        "correctAnswerFr": "Ouvre ton livre",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Montre le tableau",
          "Ouvre ton livre"
        ],
        "explain": "\"Ubbil\" = open (like the door at home).",
        "explainFr": "« Ubbil » = ouvre (comme la porte à la maison).",
        "act": {
          "scene": "school",
          "line": "Ubbil sa téere."
        }
      }
    ]
  },
  {
    "id": "wo-k3a-2",
    "stageId": "wolof-stage-3",
    "lessonNumber": 2,
    "type": "vocabulary",
    "title": "Awa's food stall",
    "titleFr": "L'étal d'Awa",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k3a2-q1",
        "type": "multiple-choice",
        "question": "Do what Awa asks: \"Su la neexee, may ma mboq.\"",
        "questionFr": "Fais ce que demande Awa : « Su la neexee, may ma mboq. »",
        "correctAnswer": "Give the corn",
        "options": [
          "Give the corn",
          "Give the pepper",
          "Give the plantain",
          "Give the yam"
        ],
        "correctAnswerFr": "Donne le maïs",
        "optionsFr": [
          "Donne le maïs",
          "Donne le piment",
          "Donne la banane plantain",
          "Donne l'igname"
        ],
        "explain": "\"May ma mboq\" = give me maize.",
        "explainFr": "« May ma mboq » = donne-moi du maïs.",
        "act": {
          "scene": "food",
          "line": "Su la neexee, may ma mboq.",
          "npc": "woman"
        }
      },
      {
        "id": "wo-k3a2-q2",
        "type": "multiple-choice",
        "question": "What does \"Mboq\" mean?",
        "questionFr": "Que veut dire « Mboq » ?",
        "correctAnswer": "Corn, maize",
        "options": [
          "Hot pepper",
          "Corn, maize",
          "How much is it?",
          "Banana"
        ],
        "correctAnswerFr": "Maïs",
        "optionsFr": [
          "Piment",
          "Maïs",
          "Combien ça coûte ?",
          "Banane"
        ],
        "explain": "\"Mboq\" = maize: roasted cobs are a street snack in Dakar.",
        "explainFr": "« Mboq » = maïs : grillé, c'est un en-cas de rue à Dakar."
      },
      {
        "id": "wo-k3a2-q3",
        "type": "multiple-choice",
        "question": "What does \"Kaani\" mean?",
        "questionFr": "Que veut dire « Kaani » ?",
        "correctAnswer": "Hot pepper",
        "options": [
          "To sell",
          "How much is it?",
          "Banana",
          "Hot pepper"
        ],
        "correctAnswerFr": "Piment",
        "optionsFr": [
          "Vendre",
          "Combien ça coûte ?",
          "Banane",
          "Piment"
        ],
        "explain": "\"Kaani\" = Hot pepper.",
        "explainFr": "« Kaani » = Piment."
      },
      {
        "id": "wo-k3a2-q4",
        "type": "multiple-choice",
        "question": "Do what Moodu asks: \"May ma kaani.\"",
        "questionFr": "Fais ce que demande Moodu : « May ma kaani. »",
        "correctAnswer": "Give the pepper",
        "options": [
          "Give the corn",
          "Give the pepper",
          "Give the yam",
          "Take the money"
        ],
        "correctAnswerFr": "Donne le piment",
        "optionsFr": [
          "Donne le maïs",
          "Donne le piment",
          "Donne l'igname",
          "Prends l'argent"
        ],
        "explain": "\"Kaani\" = hot pepper.",
        "explainFr": "« Kaani » = piment.",
        "act": {
          "scene": "food",
          "line": "May ma kaani.",
          "npc": "ugo"
        }
      },
      {
        "id": "wo-k3a2-q5",
        "type": "multiple-choice",
        "question": "What does \"Banaana\" mean?",
        "questionFr": "Que veut dire « Banaana » ?",
        "correctAnswer": "Banana",
        "options": [
          "Banana",
          "How much is it?",
          "Food",
          "To sell"
        ],
        "correctAnswerFr": "Banane",
        "optionsFr": [
          "Banane",
          "Combien ça coûte ?",
          "Nourriture",
          "Vendre"
        ],
        "explain": "\"Banaana\" = Banana.",
        "explainFr": "« Banaana » = Banane."
      },
      {
        "id": "wo-k3a2-q6",
        "type": "multiple-choice",
        "question": "What does \"Xaalis\" mean?",
        "questionFr": "Que veut dire « Xaalis » ?",
        "correctAnswer": "Money",
        "options": [
          "Hot pepper",
          "Food",
          "Money",
          "Corn, maize"
        ],
        "correctAnswerFr": "Argent",
        "optionsFr": [
          "Piment",
          "Nourriture",
          "Argent",
          "Maïs"
        ],
        "explain": "\"Xaalis\" = Money.",
        "explainFr": "« Xaalis » = Argent."
      },
      {
        "id": "wo-k3a2-q7",
        "type": "multiple-choice",
        "question": "Do what Maam Ndiaye asks: \"Bëgg naa banaana, su la neexee.\"",
        "questionFr": "Fais ce que demande Maam Ndiaye : « Bëgg naa banaana, su la neexee. »",
        "correctAnswer": "Give the plantain",
        "options": [
          "Give the corn",
          "Give the pepper",
          "Give the plantain",
          "Give the yam"
        ],
        "correctAnswerFr": "Donne la banane plantain",
        "optionsFr": [
          "Donne le maïs",
          "Donne le piment",
          "Donne la banane plantain",
          "Donne l'igname"
        ],
        "explain": "\"Bëgg naa\" = I want, \"banaana\" = banana.",
        "explainFr": "« Bëgg naa » = je veux, « banaana » = banane.",
        "act": {
          "scene": "food",
          "line": "Bëgg naa banaana, su la neexee.",
          "npc": "elder"
        }
      },
      {
        "id": "wo-k3a2-q8",
        "type": "multiple-choice",
        "question": "What does \"Ñam\" mean?",
        "questionFr": "Que veut dire « Ñam » ?",
        "correctAnswer": "Food",
        "options": [
          "Banana",
          "Food",
          "Corn, maize",
          "Hot pepper"
        ],
        "correctAnswerFr": "Nourriture",
        "optionsFr": [
          "Banane",
          "Nourriture",
          "Maïs",
          "Piment"
        ],
        "explain": "\"Ñam\" = Food.",
        "explainFr": "« Ñam » = Nourriture."
      },
      {
        "id": "wo-k3a2-q9",
        "type": "multiple-choice",
        "question": "What does \"Ñaata la?\" mean?",
        "questionFr": "Que veut dire « Ñaata la? » ?",
        "correctAnswer": "How much is it?",
        "options": [
          "How much is it?",
          "Corn, maize",
          "Food",
          "Money"
        ],
        "correctAnswerFr": "Combien ça coûte ?",
        "optionsFr": [
          "Combien ça coûte ?",
          "Maïs",
          "Nourriture",
          "Argent"
        ],
        "explain": "\"Ñaata la?\" = it is how much?",
        "explainFr": "« Ñaata la ? » = c'est combien ?"
      },
      {
        "id": "wo-k3a2-q10",
        "type": "multiple-choice",
        "question": "Do what Awa asks: \"Jëlal xaalis bi.\"",
        "questionFr": "Fais ce que demande Awa : « Jëlal xaalis bi. »",
        "correctAnswer": "Take the money",
        "options": [
          "Give the corn",
          "Give the plantain",
          "Give the yam",
          "Take the money"
        ],
        "correctAnswerFr": "Prends l'argent",
        "optionsFr": [
          "Donne le maïs",
          "Donne la banane plantain",
          "Donne l'igname",
          "Prends l'argent"
        ],
        "explain": "\"Jëlal xaalis bi\" = take the money.",
        "explainFr": "« Jëlal xaalis bi » = prends l'argent.",
        "act": {
          "scene": "food",
          "line": "Jëlal xaalis bi.",
          "npc": "woman",
          "start": {
            "held": [
              "money"
            ]
          }
        }
      },
      {
        "id": "wo-k3a2-q11",
        "type": "multiple-choice",
        "question": "What does \"Jaay\" mean?",
        "questionFr": "Que veut dire « Jaay » ?",
        "correctAnswer": "To sell",
        "options": [
          "Corn, maize",
          "Hot pepper",
          "Money",
          "To sell"
        ],
        "correctAnswerFr": "Vendre",
        "optionsFr": [
          "Maïs",
          "Piment",
          "Argent",
          "Vendre"
        ],
        "explain": "\"Jaay\" = To sell.",
        "explainFr": "« Jaay » = Vendre."
      },
      {
        "id": "wo-k3a2-q12",
        "type": "multiple-choice",
        "question": "How do you say \"Banana\" in Wolof?",
        "questionFr": "Comment dit-on « Banane » en wolof ?",
        "correctAnswer": "Banaana",
        "options": [
          "Xaalis",
          "Ñaata la?",
          "Banaana",
          "Mboq"
        ],
        "explain": "\"Banaana\" = Banana.",
        "explainFr": "« Banaana » = Banane."
      },
      {
        "id": "wo-k3a2-q13",
        "type": "multiple-choice",
        "question": "Do what Maam Ndiaye asks: \"May ma ñambi bi, sama doom.\"",
        "questionFr": "Fais ce que demande Maam Ndiaye : « May ma ñambi bi, sama doom. »",
        "correctAnswer": "Give the yam",
        "options": [
          "Give the pepper",
          "Give the plantain",
          "Give the yam",
          "Take the money"
        ],
        "correctAnswerFr": "Donne l'igname",
        "optionsFr": [
          "Donne le piment",
          "Donne la banane plantain",
          "Donne l'igname",
          "Prends l'argent"
        ],
        "explain": "\"Ñambi\" = cassava (the big root on the stall).",
        "explainFr": "« Ñambi » = manioc (la grosse racine sur l'étal).",
        "act": {
          "scene": "food",
          "line": "May ma ñambi bi, sama doom.",
          "npc": "elder"
        }
      },
      {
        "id": "wo-k3a2-q14",
        "type": "multiple-choice",
        "question": "How do you say \"Corn, maize\" in Wolof?",
        "questionFr": "Comment dit-on « Maïs » en wolof ?",
        "correctAnswer": "Mboq",
        "options": [
          "Mboq",
          "Banaana",
          "Jaay",
          "Xaalis"
        ],
        "explain": "\"Mboq\" = maize: roasted cobs are a street snack in Dakar.",
        "explainFr": "« Mboq » = maïs : grillé, c'est un en-cas de rue à Dakar."
      },
      {
        "id": "wo-k3a2-q15",
        "type": "multiple-choice",
        "question": "How do you say \"How much is it?\" in Wolof?",
        "questionFr": "Comment dit-on « Combien ça coûte ? » en wolof ?",
        "correctAnswer": "Ñaata la?",
        "options": [
          "Ñam",
          "Ñaata la?",
          "Jaay",
          "Mboq"
        ],
        "explain": "\"Ñaata la?\" = it is how much?",
        "explainFr": "« Ñaata la ? » = c'est combien ?"
      },
      {
        "id": "wo-k3a2-q16",
        "type": "multiple-choice",
        "question": "A customer asks \"Ñaata la?\" What does she want to know?",
        "questionFr": "Une cliente demande « Ñaata la ? » Que veut-elle savoir ?",
        "correctAnswer": "The price",
        "options": [
          "The price",
          "Your name",
          "The time",
          "The way home"
        ],
        "correctAnswerFr": "Le prix",
        "optionsFr": [
          "Le prix",
          "Ton nom",
          "L'heure",
          "Le chemin de la maison"
        ],
        "explain": "\"Ñaata la?\" = how much is it? Senegal pays in CFA francs; people often count in dërëm (5 francs): \"téeméeri dërëm\" = 500 francs.",
        "explainFr": "« Ñaata la ? » = combien ? Au Sénégal on paie en francs CFA ; on compte souvent en dërëm (5 francs) : « téeméeri dërëm » = 500 francs.",
        "talk": {
          "who": "ada",
          "line": "Ñaata la?",
          "reply": "Téeméeri dërëm!"
        }
      },
      {
        "id": "wo-k3a2-q17",
        "type": "multiple-choice",
        "question": "How do you say \"Food\" in Wolof?",
        "questionFr": "Comment dit-on « Nourriture » en wolof ?",
        "correctAnswer": "Ñam",
        "options": [
          "Ñaata la?",
          "Banaana",
          "Ñam",
          "Kaani"
        ],
        "explain": "\"Ñam\" = Food.",
        "explainFr": "« Ñam » = Nourriture."
      },
      {
        "id": "wo-k3a2-q18",
        "type": "multiple-choice",
        "question": "How do you say \"Hot pepper\" in Wolof?",
        "questionFr": "Comment dit-on « Piment » en wolof ?",
        "correctAnswer": "Kaani",
        "options": [
          "Ñam",
          "Ñaata la?",
          "Jaay",
          "Kaani"
        ],
        "explain": "\"Kaani\" = Hot pepper.",
        "explainFr": "« Kaani » = Piment."
      },
      {
        "id": "wo-k3a2-q19",
        "type": "multiple-choice",
        "question": "Do what Moodu asks: \"Jërëjëf! Jëlal xaalis bi.\"",
        "questionFr": "Fais ce que demande Moodu : « Jërëjëf! Jëlal xaalis bi. »",
        "correctAnswer": "Take the money",
        "options": [
          "Give the corn",
          "Give the pepper",
          "Give the yam",
          "Take the money"
        ],
        "correctAnswerFr": "Prends l'argent",
        "optionsFr": [
          "Donne le maïs",
          "Donne le piment",
          "Donne l'igname",
          "Prends l'argent"
        ],
        "explain": "Last customer: take the money. Well done at the stall!",
        "explainFr": "Dernier client : prends l'argent. Bravo à l'étal !",
        "act": {
          "scene": "food",
          "line": "Jërëjëf! Jëlal xaalis bi.",
          "npc": "ugo",
          "start": {
            "held": [
              "money"
            ]
          }
        }
      },
      {
        "id": "wo-k3a2-q20",
        "type": "multiple-choice",
        "question": "How do you say \"Money\" in Wolof?",
        "questionFr": "Comment dit-on « Argent » en wolof ?",
        "correctAnswer": "Xaalis",
        "options": [
          "Jaay",
          "Ñam",
          "Xaalis",
          "Mboq"
        ],
        "explain": "\"Xaalis\" = Money.",
        "explainFr": "« Xaalis » = Argent."
      }
    ]
  },
  {
    "id": "wo-k3a-3",
    "stageId": "wolof-stage-3",
    "lessonNumber": 3,
    "type": "vocabulary",
    "title": "Waañ: in the kitchen",
    "titleFr": "Waañ : dans la cuisine",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k3a3-q1",
        "type": "multiple-choice",
        "question": "Do what Awa asks: \"Indil ma matt.\"",
        "questionFr": "Fais ce que demande Awa : « Indil ma matt. »",
        "correctAnswer": "Bring the firewood",
        "options": [
          "Bring the firewood",
          "Bring the salt",
          "Bring water",
          "Bring the plates"
        ],
        "correctAnswerFr": "Apporte le bois",
        "optionsFr": [
          "Apporte le bois",
          "Apporte le sel",
          "Apporte de l'eau",
          "Apporte les assiettes"
        ],
        "explain": "\"Matt\" = firewood, for the fire.",
        "explainFr": "« Matt » = bois de chauffe, pour le feu.",
        "act": {
          "scene": "kitchen",
          "line": "Indil ma matt.",
          "npc": "woman"
        }
      },
      {
        "id": "wo-k3a3-q2",
        "type": "multiple-choice",
        "question": "What does \"Matt\" mean?",
        "questionFr": "Que veut dire « Matt » ?",
        "correctAnswer": "Firewood",
        "options": [
          "Firewood",
          "Fire",
          "Salt",
          "Plate, dish"
        ],
        "correctAnswerFr": "Bois de chauffe",
        "optionsFr": [
          "Bois de chauffe",
          "Feu",
          "Sel",
          "Assiette, plat"
        ],
        "explain": "\"Matt\" = Firewood.",
        "explainFr": "« Matt » = Bois de chauffe."
      },
      {
        "id": "wo-k3a3-q3",
        "type": "multiple-choice",
        "question": "What does \"Xorom\" mean?",
        "questionFr": "Que veut dire « Xorom » ?",
        "correctAnswer": "Salt",
        "options": [
          "Kitchen",
          "Come and eat",
          "Salt",
          "The food is cooked"
        ],
        "correctAnswerFr": "Sel",
        "optionsFr": [
          "Cuisine",
          "Viens manger",
          "Sel",
          "Le repas est cuit"
        ],
        "explain": "\"Xorom\" = Salt.",
        "explainFr": "« Xorom » = Sel."
      },
      {
        "id": "wo-k3a3-q4",
        "type": "multiple-choice",
        "question": "Do what Awa asks: \"Indil ma xorom.\"",
        "questionFr": "Fais ce que demande Awa : « Indil ma xorom. »",
        "correctAnswer": "Bring the salt",
        "options": [
          "Bring the firewood",
          "Bring the salt",
          "Bring the pepper",
          "Bring the food"
        ],
        "correctAnswerFr": "Apporte le sel",
        "optionsFr": [
          "Apporte le bois",
          "Apporte le sel",
          "Apporte le piment",
          "Apporte la nourriture"
        ],
        "explain": "\"Xorom\" = salt.",
        "explainFr": "« Xorom » = sel.",
        "act": {
          "scene": "kitchen",
          "line": "Indil ma xorom.",
          "npc": "woman"
        }
      },
      {
        "id": "wo-k3a3-q5",
        "type": "multiple-choice",
        "question": "What does \"Ndab\" mean?",
        "questionFr": "Que veut dire « Ndab » ?",
        "correctAnswer": "Plate, dish",
        "options": [
          "Firewood",
          "The food is cooked",
          "Come and eat",
          "Plate, dish"
        ],
        "correctAnswerFr": "Assiette, plat",
        "optionsFr": [
          "Bois de chauffe",
          "Le repas est cuit",
          "Viens manger",
          "Assiette, plat"
        ],
        "explain": "\"Ndab\" = Plate, dish.",
        "explainFr": "« Ndab » = Assiette, plat."
      },
      {
        "id": "wo-k3a3-q6",
        "type": "multiple-choice",
        "question": "What does \"Waañ\" mean?",
        "questionFr": "Que veut dire « Waañ » ?",
        "correctAnswer": "Kitchen",
        "options": [
          "Salt",
          "Plate, dish",
          "Fire",
          "Kitchen"
        ],
        "correctAnswerFr": "Cuisine",
        "optionsFr": [
          "Sel",
          "Assiette, plat",
          "Feu",
          "Cuisine"
        ],
        "explain": "\"Waañ\" = Kitchen.",
        "explainFr": "« Waañ » = Cuisine."
      },
      {
        "id": "wo-k3a3-q7",
        "type": "multiple-choice",
        "question": "Do what Awa asks: \"Indil ma kaani.\"",
        "questionFr": "Fais ce que demande Awa : « Indil ma kaani. »",
        "correctAnswer": "Bring the pepper",
        "options": [
          "Bring the salt",
          "Bring the pepper",
          "Bring water",
          "Stand up"
        ],
        "correctAnswerFr": "Apporte le piment",
        "optionsFr": [
          "Apporte le sel",
          "Apporte le piment",
          "Apporte de l'eau",
          "Lève-toi"
        ],
        "explain": "\"Kaani\" = pepper: for the sauce.",
        "explainFr": "« Kaani » = piment : pour la sauce.",
        "act": {
          "scene": "kitchen",
          "line": "Indil ma kaani.",
          "npc": "woman"
        }
      },
      {
        "id": "wo-k3a3-q8",
        "type": "multiple-choice",
        "question": "What does \"Safara\" mean?",
        "questionFr": "Que veut dire « Safara » ?",
        "correctAnswer": "Fire",
        "options": [
          "Fire",
          "Salt",
          "The food is cooked",
          "Come and eat"
        ],
        "correctAnswerFr": "Feu",
        "optionsFr": [
          "Feu",
          "Sel",
          "Le repas est cuit",
          "Viens manger"
        ],
        "explain": "\"Safara\" = Fire.",
        "explainFr": "« Safara » = Feu."
      },
      {
        "id": "wo-k3a3-q9",
        "type": "multiple-choice",
        "question": "What does \"Ñam wi ñor na\" mean?",
        "questionFr": "Que veut dire « Ñam wi ñor na » ?",
        "correctAnswer": "The food is cooked",
        "options": [
          "Salt",
          "Firewood",
          "The food is cooked",
          "Come and eat"
        ],
        "correctAnswerFr": "Le repas est cuit",
        "optionsFr": [
          "Sel",
          "Bois de chauffe",
          "Le repas est cuit",
          "Viens manger"
        ],
        "explain": "\"Ñor na\" = it is cooked, it is ripe.",
        "explainFr": "« Ñor na » = c'est cuit, c'est mûr."
      },
      {
        "id": "wo-k3a3-q10",
        "type": "multiple-choice",
        "question": "Do what Moodu asks: \"Indil ma ndox.\"",
        "questionFr": "Fais ce que demande Moodu : « Indil ma ndox. »",
        "correctAnswer": "Bring water",
        "options": [
          "Bring the firewood",
          "Bring water",
          "Bring the plates",
          "Sit down"
        ],
        "correctAnswerFr": "Apporte de l'eau",
        "optionsFr": [
          "Apporte le bois",
          "Apporte de l'eau",
          "Apporte les assiettes",
          "Assieds-toi"
        ],
        "explain": "\"Ndox\" = water.",
        "explainFr": "« Ndox » = eau.",
        "act": {
          "scene": "kitchen",
          "line": "Indil ma ndox.",
          "npc": "ugo"
        }
      },
      {
        "id": "wo-k3a3-q11",
        "type": "multiple-choice",
        "question": "What does \"Kaay lekk\" mean?",
        "questionFr": "Que veut dire « Kaay lekk » ?",
        "correctAnswer": "Come and eat",
        "options": [
          "Salt",
          "Come and eat",
          "Plate, dish",
          "The food is cooked"
        ],
        "correctAnswerFr": "Viens manger",
        "optionsFr": [
          "Sel",
          "Viens manger",
          "Assiette, plat",
          "Le repas est cuit"
        ],
        "explain": "\"Kaay lekk\" = come, eat: the call to every meal, and you never refuse it twice.",
        "explainFr": "« Kaay lekk » = viens manger : l'appel à chaque repas."
      },
      {
        "id": "wo-k3a3-q12",
        "type": "multiple-choice",
        "question": "How do you say \"Kitchen\" in Wolof?",
        "questionFr": "Comment dit-on « Cuisine » en wolof ?",
        "correctAnswer": "Waañ",
        "options": [
          "Matt",
          "Waañ",
          "Ndab",
          "Xorom"
        ],
        "explain": "\"Waañ\" = Kitchen.",
        "explainFr": "« Waañ » = Cuisine."
      },
      {
        "id": "wo-k3a3-q13",
        "type": "multiple-choice",
        "question": "Do what Awa asks: \"Indil ma ndab yi.\"",
        "questionFr": "Fais ce que demande Awa : « Indil ma ndab yi. »",
        "correctAnswer": "Bring the plates",
        "options": [
          "Bring the salt",
          "Bring water",
          "Bring the plates",
          "Bring the food"
        ],
        "correctAnswerFr": "Apporte les assiettes",
        "optionsFr": [
          "Apporte le sel",
          "Apporte de l'eau",
          "Apporte les assiettes",
          "Apporte la nourriture"
        ],
        "explain": "\"Ndab yi\" = the plates.",
        "explainFr": "« Ndab yi » = les assiettes.",
        "act": {
          "scene": "kitchen",
          "line": "Indil ma ndab yi.",
          "npc": "woman"
        }
      },
      {
        "id": "wo-k3a3-q14",
        "type": "multiple-choice",
        "question": "How do you say \"Fire\" in Wolof?",
        "questionFr": "Comment dit-on « Feu » en wolof ?",
        "correctAnswer": "Safara",
        "options": [
          "Ndab",
          "Safara",
          "Matt",
          "Kaay lekk"
        ],
        "explain": "\"Safara\" = Fire.",
        "explainFr": "« Safara » = Feu."
      },
      {
        "id": "wo-k3a3-q15",
        "type": "multiple-choice",
        "question": "How do you say \"Salt\" in Wolof?",
        "questionFr": "Comment dit-on « Sel » en wolof ?",
        "correctAnswer": "Xorom",
        "options": [
          "Ndab",
          "Kaay lekk",
          "Xorom",
          "Waañ"
        ],
        "explain": "\"Xorom\" = Salt.",
        "explainFr": "« Xorom » = Sel."
      },
      {
        "id": "wo-k3a3-q16",
        "type": "multiple-choice",
        "question": "Do what Awa asks: \"Ñam wi ñor na. Indil ko.\"",
        "questionFr": "Fais ce que demande Awa : « Ñam wi ñor na. Indil ko. »",
        "correctAnswer": "Bring the food",
        "options": [
          "Bring the firewood",
          "Bring the pepper",
          "Bring the plates",
          "Bring the food"
        ],
        "correctAnswerFr": "Apporte la nourriture",
        "optionsFr": [
          "Apporte le bois",
          "Apporte le piment",
          "Apporte les assiettes",
          "Apporte la nourriture"
        ],
        "explain": "\"Ñam wi ñor na\" = the food is cooked; \"indil ko\" = bring it.",
        "explainFr": "« Ñam wi ñor na » = le repas est cuit ; « indil ko » = apporte-le.",
        "act": {
          "scene": "kitchen",
          "line": "Ñam wi ñor na. Indil ko.",
          "npc": "woman"
        }
      },
      {
        "id": "wo-k3a3-q17",
        "type": "multiple-choice",
        "question": "How do you say \"Firewood\" in Wolof?",
        "questionFr": "Comment dit-on « Bois de chauffe » en wolof ?",
        "correctAnswer": "Matt",
        "options": [
          "Xorom",
          "Matt",
          "Kaay lekk",
          "Ndab"
        ],
        "explain": "\"Matt\" = Firewood.",
        "explainFr": "« Matt » = Bois de chauffe."
      },
      {
        "id": "wo-k3a3-q18",
        "type": "multiple-choice",
        "question": "How do you say \"The food is cooked\" in Wolof?",
        "questionFr": "Comment dit-on « Le repas est cuit » en wolof ?",
        "correctAnswer": "Ñam wi ñor na",
        "options": [
          "Safara",
          "Ñam wi ñor na",
          "Waañ",
          "Xorom"
        ],
        "explain": "\"Ñor na\" = it is cooked, it is ripe.",
        "explainFr": "« Ñor na » = c'est cuit, c'est mûr."
      },
      {
        "id": "wo-k3a3-q19",
        "type": "multiple-choice",
        "question": "Do what Awa asks: \"Kaay lekk! Jëlal, toogal.\"",
        "questionFr": "Fais ce que demande Awa : « Kaay lekk! Jëlal, toogal. »",
        "correctAnswer": "Take the food and sit",
        "options": [
          "Bring water",
          "Take the food and sit",
          "Sit down",
          "Stand up"
        ],
        "correctAnswerFr": "Prends la nourriture et assieds-toi",
        "optionsFr": [
          "Apporte de l'eau",
          "Prends la nourriture et assieds-toi",
          "Assieds-toi",
          "Lève-toi"
        ],
        "explain": "\"Kaay lekk\" = come and eat; \"jëlal, toogal\" = take it and sit.",
        "explainFr": "« Kaay lekk » = viens manger ; « jëlal, toogal » = prends-le et assieds-toi.",
        "act": {
          "scene": "kitchen",
          "line": "Kaay lekk! Jëlal, toogal.",
          "npc": "woman"
        }
      },
      {
        "id": "wo-k3a3-q20",
        "type": "multiple-choice",
        "question": "How do you say \"Plate, dish\" in Wolof?",
        "questionFr": "Comment dit-on « Assiette, plat » en wolof ?",
        "correctAnswer": "Ndab",
        "options": [
          "Ñam wi ñor na",
          "Ndab",
          "Matt",
          "Kaay lekk"
        ],
        "explain": "\"Ndab\" = Plate, dish.",
        "explainFr": "« Ndab » = Assiette, plat."
      }
    ]
  },
  {
    "id": "wo-k3a-4",
    "stageId": "wolof-stage-3",
    "lessonNumber": 4,
    "type": "vocabulary",
    "title": "Waññ: counting to ten",
    "titleFr": "Waññ : compter jusqu'à dix",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k3a4-q1",
        "type": "multiple-choice",
        "question": "What does \"Juróom benn\" mean?",
        "questionFr": "Que veut dire « Juróom benn » ?",
        "correctAnswer": "Six",
        "options": [
          "Nine",
          "Seven",
          "Count",
          "Six"
        ],
        "correctAnswerFr": "Six",
        "optionsFr": [
          "Neuf",
          "Sept",
          "Compte",
          "Six"
        ],
        "explain": "\"Juróom benn\" = five and one: six.",
        "explainFr": "« Juróom benn » = cinq et un : six."
      },
      {
        "id": "wo-k3a4-q2",
        "type": "multiple-choice",
        "question": "Awa asks: \"May ma ñaari banaana.\" Give the right number.",
        "questionFr": "Awa demande : « May ma ñaari banaana. » Donne le bon nombre.",
        "correctAnswer": "2",
        "options": [
          "1",
          "2",
          "3",
          "4"
        ],
        "explain": "Ñaari banaana = two bananas. Six to nine are \"five and ...\": juróom benn = 6.",
        "explainFr": "Ñaari banaana = deux bananes. De six à neuf on dit « cinq et ... » : juróom benn = 6.",
        "act": {
          "scene": "food",
          "line": "May ma ñaari banaana.",
          "npc": "woman",
          "count": "plantain"
        }
      },
      {
        "id": "wo-k3a4-q3",
        "type": "multiple-choice",
        "question": "What does \"Juróom ñaar\" mean?",
        "questionFr": "Que veut dire « Juróom ñaar » ?",
        "correctAnswer": "Seven",
        "options": [
          "Count",
          "Ten",
          "Six",
          "Seven"
        ],
        "correctAnswerFr": "Sept",
        "optionsFr": [
          "Compte",
          "Dix",
          "Six",
          "Sept"
        ],
        "explain": "\"Juróom ñaar\" = Seven.",
        "explainFr": "« Juróom ñaar » = Sept."
      },
      {
        "id": "wo-k3a4-q4",
        "type": "multiple-choice",
        "question": "What does \"Juróom ñett\" mean?",
        "questionFr": "Que veut dire « Juróom ñett » ?",
        "correctAnswer": "Eight",
        "options": [
          "Seven",
          "Six",
          "Eight",
          "Nine"
        ],
        "correctAnswerFr": "Huit",
        "optionsFr": [
          "Sept",
          "Six",
          "Huit",
          "Neuf"
        ],
        "explain": "\"Juróom ñett\" = Eight.",
        "explainFr": "« Juróom ñett » = Huit."
      },
      {
        "id": "wo-k3a4-q5",
        "type": "multiple-choice",
        "question": "Maam Ndiaye asks: \"Ñetti banaana, su la neexee.\" Give the right number.",
        "questionFr": "Maam Ndiaye demande : « Ñetti banaana, su la neexee. » Donne le bon nombre.",
        "correctAnswer": "3",
        "options": [
          "2",
          "3",
          "4",
          "5"
        ],
        "explain": "Three bananas.",
        "explainFr": "Trois bananes.",
        "act": {
          "scene": "food",
          "line": "Ñetti banaana, su la neexee.",
          "npc": "elder",
          "count": "plantain"
        }
      },
      {
        "id": "wo-k3a4-q6",
        "type": "multiple-choice",
        "question": "What does \"Juróom ñeent\" mean?",
        "questionFr": "Que veut dire « Juróom ñeent » ?",
        "correctAnswer": "Nine",
        "options": [
          "Six",
          "Eight",
          "Seven",
          "Nine"
        ],
        "correctAnswerFr": "Neuf",
        "optionsFr": [
          "Six",
          "Huit",
          "Sept",
          "Neuf"
        ],
        "explain": "\"Juróom ñeent\" = Nine.",
        "explainFr": "« Juróom ñeent » = Neuf."
      },
      {
        "id": "wo-k3a4-q7",
        "type": "multiple-choice",
        "question": "What does \"Fukk\" mean?",
        "questionFr": "Que veut dire « Fukk » ?",
        "correctAnswer": "Ten",
        "options": [
          "Seven",
          "Ten",
          "Six",
          "Count"
        ],
        "correctAnswerFr": "Dix",
        "optionsFr": [
          "Sept",
          "Dix",
          "Six",
          "Compte"
        ],
        "explain": "\"Fukk\" = Ten.",
        "explainFr": "« Fukk » = Dix."
      },
      {
        "id": "wo-k3a4-q8",
        "type": "multiple-choice",
        "question": "Moodu asks: \"Bëgg naa ñeenti banaana.\" Give the right number.",
        "questionFr": "Moodu demande : « Bëgg naa ñeenti banaana. » Donne le bon nombre.",
        "correctAnswer": "4",
        "options": [
          "3",
          "4",
          "5",
          "6"
        ],
        "explain": "\"Ñeent\" = four.",
        "explainFr": "« Ñeent » = quatre.",
        "act": {
          "scene": "food",
          "line": "Bëgg naa ñeenti banaana.",
          "npc": "ugo",
          "count": "plantain"
        }
      },
      {
        "id": "wo-k3a4-q9",
        "type": "multiple-choice",
        "question": "What does \"Waññil\" mean?",
        "questionFr": "Que veut dire « Waññil » ?",
        "correctAnswer": "Count",
        "options": [
          "Count",
          "Ten",
          "Six",
          "Seven"
        ],
        "correctAnswerFr": "Compte",
        "optionsFr": [
          "Compte",
          "Dix",
          "Six",
          "Sept"
        ],
        "explain": "\"Waññ\" = count.",
        "explainFr": "« Waññ » = compter."
      },
      {
        "id": "wo-k3a4-q10",
        "type": "multiple-choice",
        "question": "How do you say \"Six\" in Wolof?",
        "questionFr": "Comment dit-on « Six » en wolof ?",
        "correctAnswer": "Juróom benn",
        "options": [
          "Juróom ñaar",
          "Juróom ñett",
          "Juróom benn",
          "Fukk"
        ],
        "explain": "\"Juróom benn\" = five and one: six.",
        "explainFr": "« Juróom benn » = cinq et un : six."
      },
      {
        "id": "wo-k3a4-q11",
        "type": "multiple-choice",
        "question": "Awa asks: \"Indil ma juróomi ndab.\" Give the right number.",
        "questionFr": "Awa demande : « Indil ma juróomi ndab. » Donne le bon nombre.",
        "correctAnswer": "5",
        "options": [
          "4",
          "5",
          "6",
          "7"
        ],
        "explain": "Five plates for the family dinner: juróomi ndab.",
        "explainFr": "Cinq assiettes pour le dîner : juróomi ndab.",
        "act": {
          "scene": "kitchen",
          "line": "Indil ma juróomi ndab.",
          "npc": "woman",
          "count": "plate"
        }
      },
      {
        "id": "wo-k3a4-q12",
        "type": "multiple-choice",
        "question": "How do you say \"Nine\" in Wolof?",
        "questionFr": "Comment dit-on « Neuf » en wolof ?",
        "correctAnswer": "Juróom ñeent",
        "options": [
          "Juróom ñeent",
          "Juróom ñett",
          "Juróom ñaar",
          "Juróom benn"
        ],
        "explain": "\"Juróom ñeent\" = Nine.",
        "explainFr": "« Juróom ñeent » = Neuf."
      },
      {
        "id": "wo-k3a4-q13",
        "type": "multiple-choice",
        "question": "How do you say \"Eight\" in Wolof?",
        "questionFr": "Comment dit-on « Huit » en wolof ?",
        "correctAnswer": "Juróom ñett",
        "options": [
          "Fukk",
          "Juróom ñeent",
          "Juróom ñett",
          "Juróom benn"
        ],
        "explain": "\"Juróom ñett\" = Eight.",
        "explainFr": "« Juróom ñett » = Huit."
      },
      {
        "id": "wo-k3a4-q14",
        "type": "multiple-choice",
        "question": "Maam Ndiaye asks: \"May ma juróom benni banaana.\" Give the right number.",
        "questionFr": "Maam Ndiaye demande : « May ma juróom benni banaana. » Donne le bon nombre.",
        "correctAnswer": "6",
        "options": [
          "5",
          "6",
          "7",
          "8"
        ],
        "explain": "\"Juróom benn\" = five and one: six.",
        "explainFr": "« Juróom benn » = cinq et un : six.",
        "act": {
          "scene": "food",
          "line": "May ma juróom benni banaana.",
          "npc": "elder",
          "count": "plantain"
        }
      },
      {
        "id": "wo-k3a4-q15",
        "type": "type-answer",
        "question": "Type \"Six\" in Wolof",
        "questionFr": "Écris « Six » en wolof",
        "correctAnswer": "Juróom benn",
        "explain": "\"Juróom benn\" = five and one: six.",
        "explainFr": "« Juróom benn » = cinq et un : six."
      },
      {
        "id": "wo-k3a4-q16",
        "type": "multiple-choice",
        "question": "How do you say \"Ten\" in Wolof?",
        "questionFr": "Comment dit-on « Dix » en wolof ?",
        "correctAnswer": "Fukk",
        "options": [
          "Juróom ñaar",
          "Fukk",
          "Waññil",
          "Juróom ñett"
        ],
        "explain": "\"Fukk\" = Ten.",
        "explainFr": "« Fukk » = Dix."
      },
      {
        "id": "wo-k3a4-q17",
        "type": "multiple-choice",
        "question": "Moodu asks: \"Juróom ñaari banaana, sama doom!\" Give the right number.",
        "questionFr": "Moodu demande : « Juróom ñaari banaana, sama doom! » Donne le bon nombre.",
        "correctAnswer": "7",
        "options": [
          "6",
          "7",
          "8",
          "9"
        ],
        "explain": "\"Juróom ñaar\" = five and two: seven.",
        "explainFr": "« Juróom ñaar » = cinq et deux : sept.",
        "act": {
          "scene": "food",
          "line": "Juróom ñaari banaana, sama doom!",
          "npc": "ugo",
          "count": "plantain"
        }
      },
      {
        "id": "wo-k3a4-q18",
        "type": "multiple-choice",
        "question": "How do you say \"Count\" in Wolof?",
        "questionFr": "Comment dit-on « Compte » en wolof ?",
        "correctAnswer": "Waññil",
        "options": [
          "Juróom ñaar",
          "Fukk",
          "Juróom ñett",
          "Waññil"
        ],
        "explain": "\"Waññ\" = count.",
        "explainFr": "« Waññ » = compter."
      },
      {
        "id": "wo-k3a4-q19",
        "type": "multiple-choice",
        "question": "How do you say \"Seven\" in Wolof?",
        "questionFr": "Comment dit-on « Sept » en wolof ?",
        "correctAnswer": "Juróom ñaar",
        "options": [
          "Juróom ñeent",
          "Juróom ñaar",
          "Juróom ñett",
          "Waññil"
        ],
        "explain": "\"Juróom ñaar\" = Seven.",
        "explainFr": "« Juróom ñaar » = Sept."
      },
      {
        "id": "wo-k3a4-q20",
        "type": "multiple-choice",
        "question": "Awa asks: \"Fukki banaana, su la neexee.\" Give the right number.",
        "questionFr": "Awa demande : « Fukki banaana, su la neexee. » Donne le bon nombre.",
        "correctAnswer": "10",
        "options": [
          "7",
          "8",
          "9",
          "10"
        ],
        "explain": "\"Fukk\" = ten. You can count to ten!",
        "explainFr": "« Fukk » = dix. Tu sais compter jusqu'à dix !",
        "act": {
          "scene": "food",
          "line": "Fukki banaana, su la neexee.",
          "npc": "woman",
          "count": "plantain"
        }
      }
    ]
  },
  {
    "id": "wo-k3a-5",
    "stageId": "wolof-stage-3",
    "lessonNumber": 5,
    "type": "vocabulary",
    "title": "Revision: the school chest",
    "titleFr": "Révision : le coffre de l'école",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k3a5-q1",
        "type": "multiple-choice",
        "question": "What does \"Téere\" mean?",
        "questionFr": "Que veut dire « Téere » ?",
        "correctAnswer": "Book",
        "options": [
          "Class, classroom",
          "Book",
          "Teacher",
          "Board"
        ],
        "correctAnswerFr": "Livre",
        "optionsFr": [
          "Classe",
          "Livre",
          "Enseignant(e)",
          "Tableau"
        ],
        "explain": "\"Téere\" = Book.",
        "explainFr": "« Téere » = Livre."
      },
      {
        "id": "wo-k3a5-q2",
        "type": "multiple-choice",
        "question": "How do you say \"How much is it?\" in Wolof?",
        "questionFr": "Comment dit-on « Combien ça coûte ? » en wolof ?",
        "correctAnswer": "Ñaata la?",
        "options": [
          "Ñam",
          "Ñaata la?",
          "Jaay",
          "Mboq"
        ],
        "explain": "\"Ñaata la?\" = it is how much?",
        "explainFr": "« Ñaata la ? » = c'est combien ?"
      },
      {
        "id": "wo-k3a5-q3",
        "type": "multiple-choice",
        "question": "What does \"Safara\" mean?",
        "questionFr": "Que veut dire « Safara » ?",
        "correctAnswer": "Fire",
        "options": [
          "Fire",
          "Salt",
          "The food is cooked",
          "Come and eat"
        ],
        "correctAnswerFr": "Feu",
        "optionsFr": [
          "Feu",
          "Sel",
          "Le repas est cuit",
          "Viens manger"
        ],
        "explain": "\"Safara\" = Fire.",
        "explainFr": "« Safara » = Feu."
      },
      {
        "id": "wo-k3a5-q4",
        "type": "multiple-choice",
        "question": "How do you say \"Salt\" in Wolof?",
        "questionFr": "Comment dit-on « Sel » en wolof ?",
        "correctAnswer": "Xorom",
        "options": [
          "Ndab",
          "Kaay lekk",
          "Xorom",
          "Waañ"
        ],
        "explain": "\"Xorom\" = Salt.",
        "explainFr": "« Xorom » = Sel."
      },
      {
        "id": "wo-k3a5-q5",
        "type": "multiple-choice",
        "question": "The class greets the teacher in the morning. What do they say?",
        "questionFr": "La classe salue l'enseignant le matin. Que dit-elle ?",
        "correctAnswer": "Salaam aleekum, jàngalekat",
        "options": [
          "Salaam aleekum, jàngalekat",
          "Ba beneen yoon",
          "Fanaanal jàmm",
          "Déedéet"
        ],
        "explain": "The class stands and greets together; the teacher answers \"Maalekum salaam\".",
        "explainFr": "La classe se lève et salue ensemble ; l'enseignant répond « Maalekum salaam »."
      },
      {
        "id": "wo-k3a5-q6",
        "type": "multiple-choice",
        "question": "How do you say \"Eight\" in Wolof?",
        "questionFr": "Comment dit-on « Huit » en wolof ?",
        "correctAnswer": "Juróom ñett",
        "options": [
          "Fukk",
          "Juróom ñeent",
          "Juróom ñett",
          "Juróom benn"
        ],
        "explain": "\"Juróom ñett\" = Eight.",
        "explainFr": "« Juróom ñett » = Huit."
      },
      {
        "id": "wo-k3a5-q7",
        "type": "multiple-choice",
        "question": "Do what Maam Ndiaye asks: \"May ma ñambi bi, sama doom.\"",
        "questionFr": "Fais ce que demande Maam Ndiaye : « May ma ñambi bi, sama doom. »",
        "correctAnswer": "Give the yam",
        "options": [
          "Give the pepper",
          "Give the plantain",
          "Give the yam",
          "Take the money"
        ],
        "correctAnswerFr": "Donne l'igname",
        "optionsFr": [
          "Donne le piment",
          "Donne la banane plantain",
          "Donne l'igname",
          "Prends l'argent"
        ],
        "explain": "\"Ñambi\" = cassava (the big root on the stall).",
        "explainFr": "« Ñambi » = manioc (la grosse racine sur l'étal).",
        "act": {
          "scene": "food",
          "line": "May ma ñambi bi, sama doom.",
          "npc": "elder"
        }
      },
      {
        "id": "wo-k3a5-q8",
        "type": "multiple-choice",
        "question": "What does \"Tablo\" mean?",
        "questionFr": "Que veut dire « Tablo » ?",
        "correctAnswer": "Board",
        "options": [
          "Class, classroom",
          "Bag",
          "School",
          "Board"
        ],
        "correctAnswerFr": "Tableau",
        "optionsFr": [
          "Classe",
          "Sac",
          "École",
          "Tableau"
        ],
        "explain": "\"Tablo\" comes from French \"tableau\": Wolof takes many school words from French.",
        "explainFr": "« Tablo » vient du français « tableau » : le wolof prend beaucoup de mots d'école au français."
      },
      {
        "id": "wo-k3a5-q9",
        "type": "multiple-choice",
        "question": "How do you say \"Food\" in Wolof?",
        "questionFr": "Comment dit-on « Nourriture » en wolof ?",
        "correctAnswer": "Ñam",
        "options": [
          "Ñaata la?",
          "Banaana",
          "Ñam",
          "Kaani"
        ],
        "explain": "\"Ñam\" = Food.",
        "explainFr": "« Ñam » = Nourriture."
      },
      {
        "id": "wo-k3a5-q10",
        "type": "multiple-choice",
        "question": "What does \"Juróom ñett\" mean?",
        "questionFr": "Que veut dire « Juróom ñett » ?",
        "correctAnswer": "Eight",
        "options": [
          "Seven",
          "Six",
          "Eight",
          "Nine"
        ],
        "correctAnswerFr": "Huit",
        "optionsFr": [
          "Sept",
          "Six",
          "Huit",
          "Neuf"
        ],
        "explain": "\"Juróom ñett\" = Eight.",
        "explainFr": "« Juróom ñett » = Huit."
      },
      {
        "id": "wo-k3a5-q11",
        "type": "multiple-choice",
        "question": "How do you say \"Plate, dish\" in Wolof?",
        "questionFr": "Comment dit-on « Assiette, plat » en wolof ?",
        "correctAnswer": "Ndab",
        "options": [
          "Ñam wi ñor na",
          "Ndab",
          "Matt",
          "Kaay lekk"
        ],
        "explain": "\"Ndab\" = Plate, dish.",
        "explainFr": "« Ndab » = Assiette, plat."
      },
      {
        "id": "wo-k3a5-q12",
        "type": "multiple-choice",
        "question": "What does \"Ñaata la?\" mean?",
        "questionFr": "Que veut dire « Ñaata la? » ?",
        "correctAnswer": "How much is it?",
        "options": [
          "How much is it?",
          "Corn, maize",
          "Food",
          "Money"
        ],
        "correctAnswerFr": "Combien ça coûte ?",
        "optionsFr": [
          "Combien ça coûte ?",
          "Maïs",
          "Nourriture",
          "Argent"
        ],
        "explain": "\"Ñaata la?\" = it is how much?",
        "explainFr": "« Ñaata la ? » = c'est combien ?"
      },
      {
        "id": "wo-k3a5-q13",
        "type": "multiple-choice",
        "question": "Awa asks: \"May ma ñaari banaana.\" Give the right number.",
        "questionFr": "Awa demande : « May ma ñaari banaana. » Donne le bon nombre.",
        "correctAnswer": "2",
        "options": [
          "1",
          "2",
          "3",
          "4"
        ],
        "explain": "Ñaari banaana = two bananas. Six to nine are \"five and ...\": juróom benn = 6.",
        "explainFr": "Ñaari banaana = deux bananes. De six à neuf on dit « cinq et ... » : juróom benn = 6.",
        "act": {
          "scene": "food",
          "line": "May ma ñaari banaana.",
          "npc": "woman",
          "count": "plantain"
        }
      },
      {
        "id": "wo-k3a5-q14",
        "type": "multiple-choice",
        "question": "How do you say \"Bag\" in Wolof?",
        "questionFr": "Comment dit-on « Sac » en wolof ?",
        "correctAnswer": "Saku",
        "options": [
          "Ndongo",
          "Saku",
          "Lekkool",
          "Téere"
        ],
        "explain": "\"Saku\" = Bag.",
        "explainFr": "« Saku » = Sac."
      },
      {
        "id": "wo-k3a5-q15",
        "type": "multiple-choice",
        "question": "Do what Awa asks: \"Ñam wi ñor na. Indil ko.\"",
        "questionFr": "Fais ce que demande Awa : « Ñam wi ñor na. Indil ko. »",
        "correctAnswer": "Bring the food",
        "options": [
          "Bring the firewood",
          "Bring the pepper",
          "Bring the plates",
          "Bring the food"
        ],
        "correctAnswerFr": "Apporte la nourriture",
        "optionsFr": [
          "Apporte le bois",
          "Apporte le piment",
          "Apporte les assiettes",
          "Apporte la nourriture"
        ],
        "explain": "\"Ñam wi ñor na\" = the food is cooked; \"indil ko\" = bring it.",
        "explainFr": "« Ñam wi ñor na » = le repas est cuit ; « indil ko » = apporte-le.",
        "act": {
          "scene": "kitchen",
          "line": "Ñam wi ñor na. Indil ko.",
          "npc": "woman"
        }
      },
      {
        "id": "wo-k3a5-q16",
        "type": "multiple-choice",
        "question": "What does \"Ndab\" mean?",
        "questionFr": "Que veut dire « Ndab » ?",
        "correctAnswer": "Plate, dish",
        "options": [
          "Firewood",
          "The food is cooked",
          "Come and eat",
          "Plate, dish"
        ],
        "correctAnswerFr": "Assiette, plat",
        "optionsFr": [
          "Bois de chauffe",
          "Le repas est cuit",
          "Viens manger",
          "Assiette, plat"
        ],
        "explain": "\"Ndab\" = Plate, dish.",
        "explainFr": "« Ndab » = Assiette, plat."
      },
      {
        "id": "wo-k3a5-q17",
        "type": "type-answer",
        "question": "Type \"Six\" in Wolof",
        "questionFr": "Écris « Six » en wolof",
        "correctAnswer": "Juróom benn",
        "explain": "\"Juróom benn\" = five and one: six.",
        "explainFr": "« Juróom benn » = cinq et un : six."
      },
      {
        "id": "wo-k3a5-q18",
        "type": "multiple-choice",
        "question": "Do what the teacher says: \"Bindal sa tur ci tablo bi.\"",
        "questionFr": "Fais ce que dit l'enseignant : « Bindal sa tur ci tablo bi. »",
        "correctAnswer": "Write your name on the board",
        "options": [
          "Sit down",
          "Stand up",
          "Wipe the board",
          "Write your name on the board"
        ],
        "correctAnswerFr": "Écris ton nom au tableau",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Efface le tableau",
          "Écris ton nom au tableau"
        ],
        "explain": "\"Bindal\" = write, \"sa tur\" = your name, \"ci tablo bi\" = on the board.",
        "explainFr": "« Bindal » = écris, « sa tur » = ton nom, « ci tablo bi » = au tableau.",
        "act": {
          "scene": "school",
          "line": "Bindal sa tur ci tablo bi.",
          "start": {
            "board": "clean"
          }
        }
      },
      {
        "id": "wo-k3a5-q19",
        "type": "multiple-choice",
        "question": "What does \"Fukk\" mean?",
        "questionFr": "Que veut dire « Fukk » ?",
        "correctAnswer": "Ten",
        "options": [
          "Seven",
          "Ten",
          "Six",
          "Count"
        ],
        "correctAnswerFr": "Dix",
        "optionsFr": [
          "Sept",
          "Dix",
          "Six",
          "Compte"
        ],
        "explain": "\"Fukk\" = Ten.",
        "explainFr": "« Fukk » = Dix."
      },
      {
        "id": "wo-k3a5-q20",
        "type": "multiple-choice",
        "question": "What does \"Kaani\" mean?",
        "questionFr": "Que veut dire « Kaani » ?",
        "correctAnswer": "Hot pepper",
        "options": [
          "To sell",
          "How much is it?",
          "Banana",
          "Hot pepper"
        ],
        "correctAnswerFr": "Piment",
        "optionsFr": [
          "Vendre",
          "Combien ça coûte ?",
          "Banane",
          "Piment"
        ],
        "explain": "\"Kaani\" = Hot pepper.",
        "explainFr": "« Kaani » = Piment."
      }
    ]
  },
  {
    "id": "wo-k3a-6",
    "stageId": "wolof-stage-3",
    "lessonNumber": 6,
    "type": "vocabulary",
    "title": "School, stall and home: a full day",
    "titleFr": "L'école, l'étal et la maison : une journée",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k3a6-q1",
        "type": "multiple-choice",
        "question": "Do what the teacher says: \"Jógleen! Salaam aleekum!\"",
        "questionFr": "Fais ce que dit l'enseignant : « Jógleen! Salaam aleekum! »",
        "correctAnswer": "Stand up",
        "options": [
          "Sit down",
          "Stand up",
          "Point at the board",
          "Open your book"
        ],
        "correctAnswerFr": "Lève-toi",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Montre le tableau",
          "Ouvre ton livre"
        ],
        "explain": "Morning at school: stand up for the teacher.",
        "explainFr": "Le matin à l'école : lève-toi pour l'enseignant.",
        "act": {
          "scene": "school",
          "line": "Jógleen! Salaam aleekum!"
        }
      },
      {
        "id": "wo-k3a6-q2",
        "type": "multiple-choice",
        "question": "How do you say \"Salt\" in Wolof?",
        "questionFr": "Comment dit-on « Sel » en wolof ?",
        "correctAnswer": "Xorom",
        "options": [
          "Ndab",
          "Kaay lekk",
          "Xorom",
          "Waañ"
        ],
        "explain": "\"Xorom\" = Salt.",
        "explainFr": "« Xorom » = Sel."
      },
      {
        "id": "wo-k3a6-q3",
        "type": "multiple-choice",
        "question": "What does \"Tablo\" mean?",
        "questionFr": "Que veut dire « Tablo » ?",
        "correctAnswer": "Board",
        "options": [
          "Class, classroom",
          "Bag",
          "School",
          "Board"
        ],
        "correctAnswerFr": "Tableau",
        "optionsFr": [
          "Classe",
          "Sac",
          "École",
          "Tableau"
        ],
        "explain": "\"Tablo\" comes from French \"tableau\": Wolof takes many school words from French.",
        "explainFr": "« Tablo » vient du français « tableau » : le wolof prend beaucoup de mots d'école au français."
      },
      {
        "id": "wo-k3a6-q4",
        "type": "multiple-choice",
        "question": "Do what the teacher says: \"Ubbil sa téere.\"",
        "questionFr": "Fais ce que dit l'enseignant : « Ubbil sa téere. »",
        "correctAnswer": "Open your book",
        "options": [
          "Sit down",
          "Stand up",
          "Point at the board",
          "Open your book"
        ],
        "correctAnswerFr": "Ouvre ton livre",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Montre le tableau",
          "Ouvre ton livre"
        ],
        "explain": "Open your book.",
        "explainFr": "Ouvre ton livre.",
        "act": {
          "scene": "school",
          "line": "Ubbil sa téere."
        }
      },
      {
        "id": "wo-k3a6-q5",
        "type": "multiple-choice",
        "question": "What does \"Ñam\" mean?",
        "questionFr": "Que veut dire « Ñam » ?",
        "correctAnswer": "Food",
        "options": [
          "Banana",
          "Food",
          "Corn, maize",
          "Hot pepper"
        ],
        "correctAnswerFr": "Nourriture",
        "optionsFr": [
          "Banane",
          "Nourriture",
          "Maïs",
          "Piment"
        ],
        "explain": "\"Ñam\" = Food.",
        "explainFr": "« Ñam » = Nourriture."
      },
      {
        "id": "wo-k3a6-q6",
        "type": "multiple-choice",
        "question": "What does \"Juróom ñaar\" mean?",
        "questionFr": "Que veut dire « Juróom ñaar » ?",
        "correctAnswer": "Seven",
        "options": [
          "Count",
          "Ten",
          "Six",
          "Seven"
        ],
        "correctAnswerFr": "Sept",
        "optionsFr": [
          "Compte",
          "Dix",
          "Six",
          "Sept"
        ],
        "explain": "\"Juróom ñaar\" = Seven.",
        "explainFr": "« Juróom ñaar » = Sept."
      },
      {
        "id": "wo-k3a6-q7",
        "type": "multiple-choice",
        "question": "Do what Moodu asks: \"May ma mboq.\"",
        "questionFr": "Fais ce que demande Moodu : « May ma mboq. »",
        "correctAnswer": "Give the corn",
        "options": [
          "Give the corn",
          "Give the pepper",
          "Give the plantain",
          "Give the yam"
        ],
        "correctAnswerFr": "Donne le maïs",
        "optionsFr": [
          "Donne le maïs",
          "Donne le piment",
          "Donne la banane plantain",
          "Donne l'igname"
        ],
        "explain": "After school, at Awa's stall.",
        "explainFr": "Après l'école, à l'étal d'Awa.",
        "act": {
          "scene": "food",
          "line": "May ma mboq.",
          "npc": "ugo"
        }
      },
      {
        "id": "wo-k3a6-q8",
        "type": "multiple-choice",
        "question": "What does \"Klaas\" mean?",
        "questionFr": "Que veut dire « Klaas » ?",
        "correctAnswer": "Class, classroom",
        "options": [
          "Class, classroom",
          "Board",
          "Pupil, student",
          "School"
        ],
        "correctAnswerFr": "Classe",
        "optionsFr": [
          "Classe",
          "Tableau",
          "Élève",
          "École"
        ],
        "explain": "\"Klaas\" = Class, classroom.",
        "explainFr": "« Klaas » = Classe."
      },
      {
        "id": "wo-k3a6-q9",
        "type": "multiple-choice",
        "question": "How do you say \"The food is cooked\" in Wolof?",
        "questionFr": "Comment dit-on « Le repas est cuit » en wolof ?",
        "correctAnswer": "Ñam wi ñor na",
        "options": [
          "Safara",
          "Ñam wi ñor na",
          "Waañ",
          "Xorom"
        ],
        "explain": "\"Ñor na\" = it is cooked, it is ripe.",
        "explainFr": "« Ñor na » = c'est cuit, c'est mûr."
      },
      {
        "id": "wo-k3a6-q10",
        "type": "multiple-choice",
        "question": "Do what Moodu asks: \"Jëlal xaalis bi.\"",
        "questionFr": "Fais ce que demande Moodu : « Jëlal xaalis bi. »",
        "correctAnswer": "Take the money",
        "options": [
          "Give the corn",
          "Give the pepper",
          "Give the yam",
          "Take the money"
        ],
        "correctAnswerFr": "Prends l'argent",
        "optionsFr": [
          "Donne le maïs",
          "Donne le piment",
          "Donne l'igname",
          "Prends l'argent"
        ],
        "explain": "Take the money.",
        "explainFr": "Prends l'argent.",
        "act": {
          "scene": "food",
          "line": "Jëlal xaalis bi.",
          "npc": "ugo",
          "start": {
            "held": [
              "money"
            ]
          }
        }
      },
      {
        "id": "wo-k3a6-q11",
        "type": "multiple-choice",
        "question": "How do you say \"How much is it?\" in Wolof?",
        "questionFr": "Comment dit-on « Combien ça coûte ? » en wolof ?",
        "correctAnswer": "Ñaata la?",
        "options": [
          "Ñam",
          "Ñaata la?",
          "Jaay",
          "Mboq"
        ],
        "explain": "\"Ñaata la?\" = it is how much?",
        "explainFr": "« Ñaata la ? » = c'est combien ?"
      },
      {
        "id": "wo-k3a6-q12",
        "type": "multiple-choice",
        "question": "Maam Ndiaye asks: \"May ma ñetti banaana.\" Give the right number.",
        "questionFr": "Maam Ndiaye demande : « May ma ñetti banaana. » Donne le bon nombre.",
        "correctAnswer": "3",
        "options": [
          "2",
          "3",
          "4",
          "5"
        ],
        "explain": "Three bananas.",
        "explainFr": "Trois bananes.",
        "act": {
          "scene": "food",
          "line": "May ma ñetti banaana.",
          "npc": "elder",
          "count": "plantain"
        }
      },
      {
        "id": "wo-k3a6-q13",
        "type": "multiple-choice",
        "question": "What does \"Safara\" mean?",
        "questionFr": "Que veut dire « Safara » ?",
        "correctAnswer": "Fire",
        "options": [
          "Fire",
          "Salt",
          "The food is cooked",
          "Come and eat"
        ],
        "correctAnswerFr": "Feu",
        "optionsFr": [
          "Feu",
          "Sel",
          "Le repas est cuit",
          "Viens manger"
        ],
        "explain": "\"Safara\" = Fire.",
        "explainFr": "« Safara » = Feu."
      },
      {
        "id": "wo-k3a6-q14",
        "type": "multiple-choice",
        "question": "How do you say \"Ten\" in Wolof?",
        "questionFr": "Comment dit-on « Dix » en wolof ?",
        "correctAnswer": "Fukk",
        "options": [
          "Juróom ñaar",
          "Fukk",
          "Waññil",
          "Juróom ñett"
        ],
        "explain": "\"Fukk\" = Ten.",
        "explainFr": "« Fukk » = Dix."
      },
      {
        "id": "wo-k3a6-q15",
        "type": "multiple-choice",
        "question": "Do what Awa asks: \"Indil ma matt.\"",
        "questionFr": "Fais ce que demande Awa : « Indil ma matt. »",
        "correctAnswer": "Bring the firewood",
        "options": [
          "Bring the firewood",
          "Bring the salt",
          "Bring water",
          "Bring the plates"
        ],
        "correctAnswerFr": "Apporte le bois",
        "optionsFr": [
          "Apporte le bois",
          "Apporte le sel",
          "Apporte de l'eau",
          "Apporte les assiettes"
        ],
        "explain": "Home: the fire needs firewood.",
        "explainFr": "À la maison : le feu a besoin de bois.",
        "act": {
          "scene": "kitchen",
          "line": "Indil ma matt.",
          "npc": "woman"
        }
      },
      {
        "id": "wo-k3a6-q16",
        "type": "multiple-choice",
        "question": "What does \"Banaana\" mean?",
        "questionFr": "Que veut dire « Banaana » ?",
        "correctAnswer": "Banana",
        "options": [
          "Banana",
          "How much is it?",
          "Food",
          "To sell"
        ],
        "correctAnswerFr": "Banane",
        "optionsFr": [
          "Banane",
          "Combien ça coûte ?",
          "Nourriture",
          "Vendre"
        ],
        "explain": "\"Banaana\" = Banana.",
        "explainFr": "« Banaana » = Banane."
      },
      {
        "id": "wo-k3a6-q17",
        "type": "multiple-choice",
        "question": "Awa asks: \"Ñeent lanu. Indil ma ñeenti ndab.\" Give the right number.",
        "questionFr": "Awa demande : « Ñeent lanu. Indil ma ñeenti ndab. » Donne le bon nombre.",
        "correctAnswer": "4",
        "options": [
          "3",
          "4",
          "5",
          "6"
        ],
        "explain": "\"Ñeent lanu\" = we are four.",
        "explainFr": "« Ñeent lanu » = nous sommes quatre.",
        "act": {
          "scene": "kitchen",
          "line": "Ñeent lanu. Indil ma ñeenti ndab.",
          "npc": "woman",
          "count": "plate"
        }
      },
      {
        "id": "wo-k3a6-q18",
        "type": "multiple-choice",
        "question": "How do you say \"Firewood\" in Wolof?",
        "questionFr": "Comment dit-on « Bois de chauffe » en wolof ?",
        "correctAnswer": "Matt",
        "options": [
          "Xorom",
          "Matt",
          "Kaay lekk",
          "Ndab"
        ],
        "explain": "\"Matt\" = Firewood.",
        "explainFr": "« Matt » = Bois de chauffe."
      },
      {
        "id": "wo-k3a6-q19",
        "type": "multiple-choice",
        "question": "How do you say \"Nine\" in Wolof?",
        "questionFr": "Comment dit-on « Neuf » en wolof ?",
        "correctAnswer": "Juróom ñeent",
        "options": [
          "Juróom ñeent",
          "Juróom ñett",
          "Juróom ñaar",
          "Juróom benn"
        ],
        "explain": "\"Juróom ñeent\" = Nine.",
        "explainFr": "« Juróom ñeent » = Neuf."
      },
      {
        "id": "wo-k3a6-q20",
        "type": "multiple-choice",
        "question": "Do what Awa asks: \"Kaay lekk! Jëlal, toogal.\"",
        "questionFr": "Fais ce que demande Awa : « Kaay lekk! Jëlal, toogal. »",
        "correctAnswer": "Take the food and sit",
        "options": [
          "Bring water",
          "Take the food and sit",
          "Sit down",
          "Stand up"
        ],
        "correctAnswerFr": "Prends la nourriture et assieds-toi",
        "optionsFr": [
          "Apporte de l'eau",
          "Prends la nourriture et assieds-toi",
          "Assieds-toi",
          "Lève-toi"
        ],
        "explain": "Dinner: come and eat!",
        "explainFr": "Le dîner : viens manger !",
        "act": {
          "scene": "kitchen",
          "line": "Kaay lekk! Jëlal, toogal.",
          "npc": "woman"
        }
      }
    ]
  },
  {
    "id": "wo-k3a-7",
    "stageId": "wolof-stage-3",
    "lessonNumber": 7,
    "type": "vocabulary",
    "title": "The school test",
    "titleFr": "L'épreuve de l'école",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k3a7-q1",
        "type": "multiple-choice",
        "question": "The school test. The teacher: \"Waññil li ko dale benn ba fukk.\" What must you do?",
        "questionFr": "L'épreuve de l'école. L'enseignant : « Waññil li ko dale benn ba fukk. » Que dois-tu faire ?",
        "correctAnswer": "Count from one to ten",
        "options": [
          "Count from one to ten",
          "Write your name",
          "Go home",
          "Sit down"
        ],
        "correctAnswerFr": "Compter de un à dix",
        "optionsFr": [
          "Compter de un à dix",
          "Écrire ton nom",
          "Rentrer",
          "T'asseoir"
        ],
        "explain": "\"Waññil\" = count, \"dale ... ba\" = from ... to.",
        "explainFr": "« Waññil » = compte, « dale ... ba » = de ... à.",
        "talk": {
          "who": "elder",
          "line": "Waññil li ko dale benn ba fukk.",
          "reply": "Baax na!"
        }
      },
      {
        "id": "wo-k3a7-m1",
        "type": "multiple-choice",
        "question": "What does \"Ñaata la?\" mean?",
        "questionFr": "Que veut dire « Ñaata la? » ?",
        "correctAnswer": "How much is it?",
        "options": [
          "How much is it?",
          "Corn, maize",
          "Food",
          "Money"
        ],
        "correctAnswerFr": "Combien ça coûte ?",
        "optionsFr": [
          "Combien ça coûte ?",
          "Maïs",
          "Nourriture",
          "Argent"
        ],
        "explain": "\"Ñaata la?\" = it is how much?",
        "explainFr": "« Ñaata la ? » = c'est combien ?"
      },
      {
        "id": "wo-k3a7-m2",
        "type": "type-answer",
        "question": "Type \"Six\" in Wolof",
        "questionFr": "Écris « Six » en wolof",
        "correctAnswer": "Juróom benn",
        "explain": "\"Juróom benn\" = five and one: six.",
        "explainFr": "« Juróom benn » = cinq et un : six."
      },
      {
        "id": "wo-k3a7-m3",
        "type": "multiple-choice",
        "question": "How do you say \"Hot pepper\" in Wolof?",
        "questionFr": "Comment dit-on « Piment » en wolof ?",
        "correctAnswer": "Kaani",
        "options": [
          "Ñam",
          "Ñaata la?",
          "Jaay",
          "Kaani"
        ],
        "explain": "\"Kaani\" = Hot pepper.",
        "explainFr": "« Kaani » = Piment."
      },
      {
        "id": "wo-k3a7-m4",
        "type": "multiple-choice",
        "question": "How do you say \"Fire\" in Wolof?",
        "questionFr": "Comment dit-on « Feu » en wolof ?",
        "correctAnswer": "Safara",
        "options": [
          "Ndab",
          "Safara",
          "Matt",
          "Kaay lekk"
        ],
        "explain": "\"Safara\" = Fire.",
        "explainFr": "« Safara » = Feu."
      },
      {
        "id": "wo-k3a7-m5",
        "type": "multiple-choice",
        "question": "What does \"Banaana\" mean?",
        "questionFr": "Que veut dire « Banaana » ?",
        "correctAnswer": "Banana",
        "options": [
          "Banana",
          "How much is it?",
          "Food",
          "To sell"
        ],
        "correctAnswerFr": "Banane",
        "optionsFr": [
          "Banane",
          "Combien ça coûte ?",
          "Nourriture",
          "Vendre"
        ],
        "explain": "\"Banaana\" = Banana.",
        "explainFr": "« Banaana » = Banane."
      },
      {
        "id": "wo-k3a7-m6",
        "type": "multiple-choice",
        "question": "Do what Moodu asks: \"Jëlal xaalis bi.\"",
        "questionFr": "Fais ce que demande Moodu : « Jëlal xaalis bi. »",
        "correctAnswer": "Take the money",
        "options": [
          "Give the corn",
          "Give the pepper",
          "Give the yam",
          "Take the money"
        ],
        "correctAnswerFr": "Prends l'argent",
        "optionsFr": [
          "Donne le maïs",
          "Donne le piment",
          "Donne l'igname",
          "Prends l'argent"
        ],
        "explain": "Take the money.",
        "explainFr": "Prends l'argent.",
        "act": {
          "scene": "food",
          "line": "Jëlal xaalis bi.",
          "npc": "ugo",
          "start": {
            "held": [
              "money"
            ]
          }
        }
      },
      {
        "id": "wo-k3a7-m7",
        "type": "multiple-choice",
        "question": "What does \"Jaay\" mean?",
        "questionFr": "Que veut dire « Jaay » ?",
        "correctAnswer": "To sell",
        "options": [
          "Corn, maize",
          "Hot pepper",
          "Money",
          "To sell"
        ],
        "correctAnswerFr": "Vendre",
        "optionsFr": [
          "Maïs",
          "Piment",
          "Argent",
          "Vendre"
        ],
        "explain": "\"Jaay\" = To sell.",
        "explainFr": "« Jaay » = Vendre."
      },
      {
        "id": "wo-k3a7-m8",
        "type": "multiple-choice",
        "question": "What does \"Téere\" mean?",
        "questionFr": "Que veut dire « Téere » ?",
        "correctAnswer": "Book",
        "options": [
          "Class, classroom",
          "Book",
          "Teacher",
          "Board"
        ],
        "correctAnswerFr": "Livre",
        "optionsFr": [
          "Classe",
          "Livre",
          "Enseignant(e)",
          "Tableau"
        ],
        "explain": "\"Téere\" = Book.",
        "explainFr": "« Téere » = Livre."
      },
      {
        "id": "wo-k3a7-m9",
        "type": "multiple-choice",
        "question": "What does \"Juróom ñaar\" mean?",
        "questionFr": "Que veut dire « Juróom ñaar » ?",
        "correctAnswer": "Seven",
        "options": [
          "Count",
          "Ten",
          "Six",
          "Seven"
        ],
        "correctAnswerFr": "Sept",
        "optionsFr": [
          "Compte",
          "Dix",
          "Six",
          "Sept"
        ],
        "explain": "\"Juróom ñaar\" = Seven.",
        "explainFr": "« Juróom ñaar » = Sept."
      },
      {
        "id": "wo-k3a7-m10",
        "type": "multiple-choice",
        "question": "How do you say \"Board\" in Wolof?",
        "questionFr": "Comment dit-on « Tableau » en wolof ?",
        "correctAnswer": "Tablo",
        "options": [
          "Lekkool",
          "Tablo",
          "Téere",
          "Klaas"
        ],
        "explain": "\"Tablo\" comes from French \"tableau\": Wolof takes many school words from French.",
        "explainFr": "« Tablo » vient du français « tableau » : le wolof prend beaucoup de mots d'école au français."
      },
      {
        "id": "wo-k3a7-m11",
        "type": "multiple-choice",
        "question": "How do you say \"Firewood\" in Wolof?",
        "questionFr": "Comment dit-on « Bois de chauffe » en wolof ?",
        "correctAnswer": "Matt",
        "options": [
          "Xorom",
          "Matt",
          "Kaay lekk",
          "Ndab"
        ],
        "explain": "\"Matt\" = Firewood.",
        "explainFr": "« Matt » = Bois de chauffe."
      },
      {
        "id": "wo-k3a7-m12",
        "type": "multiple-choice",
        "question": "What does \"Ndab\" mean?",
        "questionFr": "Que veut dire « Ndab » ?",
        "correctAnswer": "Plate, dish",
        "options": [
          "Firewood",
          "The food is cooked",
          "Come and eat",
          "Plate, dish"
        ],
        "correctAnswerFr": "Assiette, plat",
        "optionsFr": [
          "Bois de chauffe",
          "Le repas est cuit",
          "Viens manger",
          "Assiette, plat"
        ],
        "explain": "\"Ndab\" = Plate, dish.",
        "explainFr": "« Ndab » = Assiette, plat."
      },
      {
        "id": "wo-k3a7-m13",
        "type": "multiple-choice",
        "question": "How do you say \"Kitchen\" in Wolof?",
        "questionFr": "Comment dit-on « Cuisine » en wolof ?",
        "correctAnswer": "Waañ",
        "options": [
          "Matt",
          "Waañ",
          "Ndab",
          "Xorom"
        ],
        "explain": "\"Waañ\" = Kitchen.",
        "explainFr": "« Waañ » = Cuisine."
      },
      {
        "id": "wo-k3a7-m14",
        "type": "multiple-choice",
        "question": "How do you say \"Bag\" in Wolof?",
        "questionFr": "Comment dit-on « Sac » en wolof ?",
        "correctAnswer": "Saku",
        "options": [
          "Ndongo",
          "Saku",
          "Lekkool",
          "Téere"
        ],
        "explain": "\"Saku\" = Bag.",
        "explainFr": "« Saku » = Sac."
      },
      {
        "id": "wo-k3a7-m15",
        "type": "multiple-choice",
        "question": "Do what Moodu asks: \"May ma mboq.\"",
        "questionFr": "Fais ce que demande Moodu : « May ma mboq. »",
        "correctAnswer": "Give the corn",
        "options": [
          "Give the corn",
          "Give the pepper",
          "Give the plantain",
          "Give the yam"
        ],
        "correctAnswerFr": "Donne le maïs",
        "optionsFr": [
          "Donne le maïs",
          "Donne le piment",
          "Donne la banane plantain",
          "Donne l'igname"
        ],
        "explain": "After school, at Awa's stall.",
        "explainFr": "Après l'école, à l'étal d'Awa.",
        "act": {
          "scene": "food",
          "line": "May ma mboq.",
          "npc": "ugo"
        }
      },
      {
        "id": "wo-k3a7-m16",
        "type": "multiple-choice",
        "question": "What does \"Juróom benn\" mean?",
        "questionFr": "Que veut dire « Juróom benn » ?",
        "correctAnswer": "Six",
        "options": [
          "Nine",
          "Seven",
          "Count",
          "Six"
        ],
        "correctAnswerFr": "Six",
        "optionsFr": [
          "Neuf",
          "Sept",
          "Compte",
          "Six"
        ],
        "explain": "\"Juróom benn\" = five and one: six.",
        "explainFr": "« Juróom benn » = cinq et un : six."
      },
      {
        "id": "wo-k3a7-m17",
        "type": "multiple-choice",
        "question": "How do you say \"Pupil, student\" in Wolof?",
        "questionFr": "Comment dit-on « Élève » en wolof ?",
        "correctAnswer": "Ndongo",
        "options": [
          "Lekkool",
          "Klaas",
          "Ndongo",
          "Tablo"
        ],
        "explain": "\"Ndongo\" = Pupil, student.",
        "explainFr": "« Ndongo » = Élève."
      },
      {
        "id": "wo-k3a7-m18",
        "type": "multiple-choice",
        "question": "How do you say \"Ten\" in Wolof?",
        "questionFr": "Comment dit-on « Dix » en wolof ?",
        "correctAnswer": "Fukk",
        "options": [
          "Juróom ñaar",
          "Fukk",
          "Waññil",
          "Juróom ñett"
        ],
        "explain": "\"Fukk\" = Ten.",
        "explainFr": "« Fukk » = Dix."
      },
      {
        "id": "wo-k3a7-q20",
        "type": "multiple-choice",
        "question": "The teacher: \"Ndongo bu baax nga!\" What are you?",
        "questionFr": "L'enseignant : « Ndongo bu baax nga ! » Que es-tu ?",
        "correctAnswer": "A good student",
        "options": [
          "A good student",
          "A late student",
          "A teacher",
          "A trader"
        ],
        "correctAnswerFr": "Un bon élève",
        "optionsFr": [
          "Un bon élève",
          "Un élève en retard",
          "Un enseignant",
          "Un commerçant"
        ],
        "explain": "\"Ndongo bu baax\" = a good student: your title for this stage!",
        "explainFr": "« Ndongo bu baax » = un bon élève : ton titre !",
        "talk": {
          "who": "elder",
          "line": "Ndongo bu baax nga!",
          "wave": true
        }
      }
    ]
  },
  {
    "id": "wo-k3b-1",
    "stageId": "wolof-stage-3",
    "stage": 3,
    "section": 2,
    "lessonNumber": 1,
    "type": "vocabulary",
    "title": "Jàng, bind: read and write",
    "titleFr": "Jàng, bind : lire et écrire",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k3b1-q1",
        "type": "multiple-choice",
        "question": "The teacher says \"Jàngal téere bi.\" What must you do?",
        "questionFr": "L'enseignant dit « Jàngal téere bi. » Que dois-tu faire ?",
        "correctAnswer": "Read the book",
        "options": [
          "Read the book",
          "Close the book",
          "Write a letter",
          "Go home"
        ],
        "correctAnswerFr": "Lire le livre",
        "optionsFr": [
          "Lire le livre",
          "Fermer le livre",
          "Écrire une lettre",
          "Rentrer"
        ],
        "explain": "\"Jàngal\" here = read it (jàng + -al). The same word also means teach: listen to who says it.",
        "explainFr": "« Jàngal » ici = lis-le (jàng + -al). Le même mot veut aussi dire enseigner : écoute qui le dit."
      },
      {
        "id": "wo-k3b1-q2",
        "type": "multiple-choice",
        "question": "What does \"Jàng\" mean?",
        "questionFr": "Que veut dire « Jàng » ?",
        "correctAnswer": "To read, to learn",
        "options": [
          "To write",
          "Letter (of the alphabet)",
          "To read, to learn",
          "Study, lesson"
        ],
        "correctAnswerFr": "Lire, apprendre",
        "optionsFr": [
          "Écrire",
          "Lettre (de l'alphabet)",
          "Lire, apprendre",
          "Étude, leçon"
        ],
        "explain": "\"Jàng\" = read, and also learn, study.",
        "explainFr": "« Jàng » = lire, et aussi apprendre, étudier."
      },
      {
        "id": "wo-k3b1-q3",
        "type": "multiple-choice",
        "question": "What does \"Bind\" mean?",
        "questionFr": "Que veut dire « Bind » ?",
        "correctAnswer": "To write",
        "options": [
          "Pencil",
          "To teach",
          "To write",
          "To read, to learn"
        ],
        "correctAnswerFr": "Écrire",
        "optionsFr": [
          "Crayon",
          "Enseigner",
          "Écrire",
          "Lire, apprendre"
        ],
        "explain": "\"Bind\" = To write.",
        "explainFr": "« Bind » = Écrire."
      },
      {
        "id": "wo-k3b1-q4",
        "type": "multiple-choice",
        "question": "Do what the teacher says: \"Ubbil sa téere, jàngal.\"",
        "questionFr": "Fais ce que dit l'enseignant : « Ubbil sa téere, jàngal. »",
        "correctAnswer": "Open your book",
        "options": [
          "Sit down",
          "Stand up",
          "Point at the board",
          "Open your book"
        ],
        "correctAnswerFr": "Ouvre ton livre",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Montre le tableau",
          "Ouvre ton livre"
        ],
        "explain": "Open your book and read.",
        "explainFr": "Ouvre ton livre et lis.",
        "act": {
          "scene": "school",
          "line": "Ubbil sa téere, jàngal."
        }
      },
      {
        "id": "wo-k3b1-q5",
        "type": "multiple-choice",
        "question": "What does \"Jàngal\" mean?",
        "questionFr": "Que veut dire « Jàngal » ?",
        "correctAnswer": "To teach",
        "options": [
          "Letter (of the alphabet)",
          "Pencil",
          "To write",
          "To teach"
        ],
        "correctAnswerFr": "Enseigner",
        "optionsFr": [
          "Lettre (de l'alphabet)",
          "Crayon",
          "Écrire",
          "Enseigner"
        ],
        "explain": "\"Jàngal\" = To teach.",
        "explainFr": "« Jàngal » = Enseigner."
      },
      {
        "id": "wo-k3b1-q6",
        "type": "multiple-choice",
        "question": "What does \"Araf\" mean?",
        "questionFr": "Que veut dire « Araf » ?",
        "correctAnswer": "Letter (of the alphabet)",
        "options": [
          "To read, to learn",
          "Letter (of the alphabet)",
          "To teach",
          "To write"
        ],
        "correctAnswerFr": "Lettre (de l'alphabet)",
        "optionsFr": [
          "Lire, apprendre",
          "Lettre (de l'alphabet)",
          "Enseigner",
          "Écrire"
        ],
        "explain": "\"Araf\" = Letter (of the alphabet).",
        "explainFr": "« Araf » = Lettre (de l'alphabet)."
      },
      {
        "id": "wo-k3b1-q7",
        "type": "multiple-choice",
        "question": "What does \"Kereyo\" mean?",
        "questionFr": "Que veut dire « Kereyo » ?",
        "correctAnswer": "Pencil",
        "options": [
          "To write",
          "Pencil",
          "To read, to learn",
          "Letter (of the alphabet)"
        ],
        "correctAnswerFr": "Crayon",
        "optionsFr": [
          "Écrire",
          "Crayon",
          "Lire, apprendre",
          "Lettre (de l'alphabet)"
        ],
        "explain": "\"Kereyo\" = Pencil.",
        "explainFr": "« Kereyo » = Crayon."
      },
      {
        "id": "wo-k3b1-q8",
        "type": "multiple-choice",
        "question": "Do what the teacher says: \"Bindal sa tur.\"",
        "questionFr": "Fais ce que dit l'enseignant : « Bindal sa tur. »",
        "correctAnswer": "Write your name on the board",
        "options": [
          "Sit down",
          "Stand up",
          "Wipe the board",
          "Write your name on the board"
        ],
        "correctAnswerFr": "Écris ton nom au tableau",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Efface le tableau",
          "Écris ton nom au tableau"
        ],
        "explain": "\"Bindal sa tur\" = write your name.",
        "explainFr": "« Bindal sa tur » = écris ton nom.",
        "act": {
          "scene": "school",
          "line": "Bindal sa tur.",
          "start": {
            "board": "clean"
          }
        }
      },
      {
        "id": "wo-k3b1-q9",
        "type": "multiple-choice",
        "question": "What does \"Njàng\" mean?",
        "questionFr": "Que veut dire « Njàng » ?",
        "correctAnswer": "Study, lesson",
        "options": [
          "To read, to learn",
          "To teach",
          "To write",
          "Study, lesson"
        ],
        "correctAnswerFr": "Étude, leçon",
        "optionsFr": [
          "Lire, apprendre",
          "Enseigner",
          "Écrire",
          "Étude, leçon"
        ],
        "explain": "\"Njàng\" = Study, lesson.",
        "explainFr": "« Njàng » = Étude, leçon."
      },
      {
        "id": "wo-k3b1-q10",
        "type": "type-answer",
        "question": "Type \"To read, to learn\" in Wolof",
        "questionFr": "Écris « Lire, apprendre » en wolof",
        "correctAnswer": "Jàng",
        "explain": "\"Jàng\" = read, and also learn, study.",
        "explainFr": "« Jàng » = lire, et aussi apprendre, étudier."
      },
      {
        "id": "wo-k3b1-q11",
        "type": "multiple-choice",
        "question": "How do you say \"To teach\" in Wolof?",
        "questionFr": "Comment dit-on « Enseigner » en wolof ?",
        "correctAnswer": "Jàngal",
        "options": [
          "Araf",
          "Jàng",
          "Njàng",
          "Jàngal"
        ],
        "explain": "\"Jàngal\" = To teach.",
        "explainFr": "« Jàngal » = Enseigner."
      },
      {
        "id": "wo-k3b1-q12",
        "type": "multiple-choice",
        "question": "Awa: \"Maa ngi jàng wolof.\" What is she doing?",
        "questionFr": "Awa : « Maa ngi jàng wolof. » Que fait-elle ?",
        "correctAnswer": "Learning Wolof",
        "options": [
          "Learning Wolof",
          "Cooking",
          "Selling maize",
          "Sleeping"
        ],
        "correctAnswerFr": "Elle apprend le wolof",
        "optionsFr": [
          "Elle apprend le wolof",
          "Elle cuisine",
          "Elle vend du maïs",
          "Elle dort"
        ],
        "talk": {
          "who": "ada",
          "line": "Maa ngi jàng wolof!",
          "wave": true
        }
      },
      {
        "id": "wo-k3b1-q13",
        "type": "multiple-choice",
        "question": "How do you say \"To read, to learn\" in Wolof?",
        "questionFr": "Comment dit-on « Lire, apprendre » en wolof ?",
        "correctAnswer": "Jàng",
        "options": [
          "Jàngal",
          "Jàng",
          "Bind",
          "Araf"
        ],
        "explain": "\"Jàng\" = read, and also learn, study.",
        "explainFr": "« Jàng » = lire, et aussi apprendre, étudier."
      },
      {
        "id": "wo-k3b1-q14",
        "type": "multiple-choice",
        "question": "How do you say \"To write\" in Wolof?",
        "questionFr": "Comment dit-on « Écrire » en wolof ?",
        "correctAnswer": "Bind",
        "options": [
          "Jàng",
          "Njàng",
          "Kereyo",
          "Bind"
        ],
        "explain": "\"Bind\" = To write.",
        "explainFr": "« Bind » = Écrire."
      },
      {
        "id": "wo-k3b1-q15",
        "type": "multiple-choice",
        "question": "How do you say \"Letter (of the alphabet)\" in Wolof?",
        "questionFr": "Comment dit-on « Lettre (de l'alphabet) » en wolof ?",
        "correctAnswer": "Araf",
        "options": [
          "Njàng",
          "Bind",
          "Araf",
          "Jàng"
        ],
        "explain": "\"Araf\" = Letter (of the alphabet).",
        "explainFr": "« Araf » = Lettre (de l'alphabet)."
      },
      {
        "id": "wo-k3b1-q16",
        "type": "multiple-choice",
        "question": "You need something to write with. What do you ask for?",
        "questionFr": "Il te faut de quoi écrire. Que demandes-tu ?",
        "correctAnswer": "Kereyo",
        "options": [
          "Kereyo",
          "Bal",
          "Banaana",
          "Matt"
        ]
      },
      {
        "id": "wo-k3b1-q17",
        "type": "type-answer",
        "question": "Type \"To teach\" in Wolof",
        "questionFr": "Écris « Enseigner » en wolof",
        "correctAnswer": "Jàngal",
        "explain": "\"Jàngal\" = To teach.",
        "explainFr": "« Jàngal » = Enseigner."
      },
      {
        "id": "wo-k3b1-q18",
        "type": "multiple-choice",
        "question": "How do you say \"Pencil\" in Wolof?",
        "questionFr": "Comment dit-on « Crayon » en wolof ?",
        "correctAnswer": "Kereyo",
        "options": [
          "Jàngal",
          "Bind",
          "Kereyo",
          "Jàng"
        ],
        "explain": "\"Kereyo\" = Pencil.",
        "explainFr": "« Kereyo » = Crayon."
      },
      {
        "id": "wo-k3b1-q19",
        "type": "type-answer",
        "question": "Type \"To write\" in Wolof",
        "questionFr": "Écris « Écrire » en wolof",
        "correctAnswer": "Bind",
        "explain": "\"Bind\" = To write.",
        "explainFr": "« Bind » = Écrire."
      },
      {
        "id": "wo-k3b1-q20",
        "type": "multiple-choice",
        "question": "How do you say \"Study, lesson\" in Wolof?",
        "questionFr": "Comment dit-on « Étude, leçon » en wolof ?",
        "correctAnswer": "Njàng",
        "options": [
          "Jàngal",
          "Njàng",
          "Kereyo",
          "Araf"
        ],
        "explain": "\"Njàng\" = Study, lesson.",
        "explainFr": "« Njàng » = Étude, leçon."
      }
    ]
  },
  {
    "id": "wo-k3b-2",
    "stageId": "wolof-stage-3",
    "stage": 3,
    "section": 2,
    "lessonNumber": 2,
    "type": "vocabulary",
    "title": "Dégluleen! Noppileen! Class commands",
    "titleFr": "Dégluleen ! Noppileen ! Les ordres de la classe",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k3b2-q1",
        "type": "multiple-choice",
        "question": "The class is noisy. The teacher says \"Noppileen!\" What does he want?",
        "questionFr": "La classe est bruyante. L'enseignant dit « Noppileen ! » Que veut-il ?",
        "correctAnswer": "Silence",
        "options": [
          "Silence",
          "Food",
          "Music",
          "A story"
        ],
        "correctAnswerFr": "Le silence",
        "optionsFr": [
          "Le silence",
          "À manger",
          "De la musique",
          "Une histoire"
        ]
      },
      {
        "id": "wo-k3b2-q2",
        "type": "multiple-choice",
        "question": "What does \"Dégluleen\" mean?",
        "questionFr": "Que veut dire « Dégluleen » ?",
        "correctAnswer": "Listen (all of you)",
        "options": [
          "Sit down (all of you)",
          "Well done (to one)",
          "Be quiet (all of you)",
          "Listen (all of you)"
        ],
        "correctAnswerFr": "Écoutez",
        "optionsFr": [
          "Asseyez-vous",
          "Bravo (à un seul)",
          "Taisez-vous",
          "Écoutez"
        ],
        "explain": "\"-leen\" at the end = all of you: déglul = listen, dégluleen = listen, everyone.",
        "explainFr": "« -leen » à la fin = vous tous : déglul = écoute, dégluleen = écoutez."
      },
      {
        "id": "wo-k3b2-q3",
        "type": "multiple-choice",
        "question": "What does \"Noppileen\" mean?",
        "questionFr": "Que veut dire « Noppileen » ?",
        "correctAnswer": "Be quiet (all of you)",
        "options": [
          "Sit down (all of you)",
          "Listen (all of you)",
          "Be quiet (all of you)",
          "Stand up (all of you)"
        ],
        "correctAnswerFr": "Taisez-vous",
        "optionsFr": [
          "Asseyez-vous",
          "Écoutez",
          "Taisez-vous",
          "Levez-vous"
        ],
        "explain": "\"Noppi\" = be silent.",
        "explainFr": "« Noppi » = se taire."
      },
      {
        "id": "wo-k3b2-q4",
        "type": "multiple-choice",
        "question": "What does \"Jógleen\" mean?",
        "questionFr": "Que veut dire « Jógleen » ?",
        "correctAnswer": "Stand up (all of you)",
        "options": [
          "Listen (all of you)",
          "Stand up (all of you)",
          "Well done (to one)",
          "Be quiet (all of you)"
        ],
        "correctAnswerFr": "Levez-vous",
        "optionsFr": [
          "Écoutez",
          "Levez-vous",
          "Bravo (à un seul)",
          "Taisez-vous"
        ],
        "explain": "\"Jógleen\" = Stand up (all of you).",
        "explainFr": "« Jógleen » = Levez-vous."
      },
      {
        "id": "wo-k3b2-q5",
        "type": "multiple-choice",
        "question": "Do what the teacher says: \"Jógleen!\"",
        "questionFr": "Fais ce que dit l'enseignant : « Jógleen! »",
        "correctAnswer": "Stand up",
        "options": [
          "Sit down",
          "Stand up",
          "Point at the board",
          "Open your book"
        ],
        "correctAnswerFr": "Lève-toi",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Montre le tableau",
          "Ouvre ton livre"
        ],
        "explain": "Stand up, everyone.",
        "explainFr": "Levez-vous, tout le monde.",
        "act": {
          "scene": "school",
          "line": "Jógleen!"
        }
      },
      {
        "id": "wo-k3b2-q6",
        "type": "multiple-choice",
        "question": "What does \"Toogleen\" mean?",
        "questionFr": "Que veut dire « Toogleen » ?",
        "correctAnswer": "Sit down (all of you)",
        "options": [
          "Be quiet (all of you)",
          "Stand up (all of you)",
          "Listen (all of you)",
          "Sit down (all of you)"
        ],
        "correctAnswerFr": "Asseyez-vous",
        "optionsFr": [
          "Taisez-vous",
          "Levez-vous",
          "Écoutez",
          "Asseyez-vous"
        ],
        "explain": "\"Toogleen\" = Sit down (all of you).",
        "explainFr": "« Toogleen » = Asseyez-vous."
      },
      {
        "id": "wo-k3b2-q7",
        "type": "multiple-choice",
        "question": "What does \"Def ngeen ko bu baax\" mean?",
        "questionFr": "Que veut dire « Def ngeen ko bu baax » ?",
        "correctAnswer": "Well done (all of you)",
        "options": [
          "Well done (to one)",
          "Well done (all of you)",
          "Stand up (all of you)",
          "Listen (all of you)"
        ],
        "correctAnswerFr": "Bravo (à tous)",
        "optionsFr": [
          "Bravo (à un seul)",
          "Bravo (à tous)",
          "Levez-vous",
          "Écoutez"
        ],
        "explain": "\"Def ngeen ko bu baax\" = you (all) did it well.",
        "explainFr": "« Def ngeen ko bu baax » = vous l'avez bien fait."
      },
      {
        "id": "wo-k3b2-q8",
        "type": "multiple-choice",
        "question": "What does \"Def nga ko bu baax\" mean?",
        "questionFr": "Que veut dire « Def nga ko bu baax » ?",
        "correctAnswer": "Well done (to one)",
        "options": [
          "Well done (all of you)",
          "Stand up (all of you)",
          "Be quiet (all of you)",
          "Well done (to one)"
        ],
        "correctAnswerFr": "Bravo (à un seul)",
        "optionsFr": [
          "Bravo (à tous)",
          "Levez-vous",
          "Taisez-vous",
          "Bravo (à un seul)"
        ],
        "explain": "\"Def nga ko bu baax\" = Well done (to one).",
        "explainFr": "« Def nga ko bu baax » = Bravo (à un seul)."
      },
      {
        "id": "wo-k3b2-q9",
        "type": "multiple-choice",
        "question": "Do what the teacher says: \"Toogleen.\"",
        "questionFr": "Fais ce que dit l'enseignant : « Toogleen. »",
        "correctAnswer": "Sit down",
        "options": [
          "Sit down",
          "Stand up",
          "Take your bag",
          "Wipe the board"
        ],
        "correctAnswerFr": "Assieds-toi",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Prends ton sac",
          "Efface le tableau"
        ],
        "explain": "Sit down, everyone.",
        "explainFr": "Asseyez-vous, tout le monde.",
        "act": {
          "scene": "school",
          "line": "Toogleen.",
          "start": {
            "seated": false
          }
        }
      },
      {
        "id": "wo-k3b2-q10",
        "type": "type-answer",
        "question": "Type \"Stand up (all of you)\" in Wolof",
        "questionFr": "Écris « Levez-vous » en wolof",
        "correctAnswer": "Jógleen",
        "explain": "\"Jógleen\" = Stand up (all of you).",
        "explainFr": "« Jógleen » = Levez-vous."
      },
      {
        "id": "wo-k3b2-q11",
        "type": "multiple-choice",
        "question": "How do you say \"Listen (all of you)\" in Wolof?",
        "questionFr": "Comment dit-on « Écoutez » en wolof ?",
        "correctAnswer": "Dégluleen",
        "options": [
          "Def ngeen ko bu baax",
          "Def nga ko bu baax",
          "Dégluleen",
          "Jógleen"
        ],
        "explain": "\"-leen\" at the end = all of you: déglul = listen, dégluleen = listen, everyone.",
        "explainFr": "« -leen » à la fin = vous tous : déglul = écoute, dégluleen = écoutez."
      },
      {
        "id": "wo-k3b2-q12",
        "type": "type-answer",
        "question": "Type \"Listen (all of you)\" in Wolof",
        "questionFr": "Écris « Écoutez » en wolof",
        "correctAnswer": "Dégluleen",
        "explain": "\"-leen\" at the end = all of you: déglul = listen, dégluleen = listen, everyone.",
        "explainFr": "« -leen » à la fin = vous tous : déglul = écoute, dégluleen = écoutez."
      },
      {
        "id": "wo-k3b2-q13",
        "type": "multiple-choice",
        "question": "You answer well. The teacher says \"Def nga ko bu baax!\" What do you answer?",
        "questionFr": "Tu réponds bien. L'enseignant dit « Def nga ko bu baax ! » Que réponds-tu ?",
        "correctAnswer": "Jërëjëf, jàngalekat",
        "options": [
          "Jërëjëf, jàngalekat",
          "Def nga ko bu baax",
          "Déedéet",
          "Baal ma"
        ],
        "talk": {
          "who": "elder",
          "line": "Def nga ko bu baax!",
          "wave": true,
          "reply": "Jërëjëf, jàngalekat!"
        }
      },
      {
        "id": "wo-k3b2-q14",
        "type": "type-answer",
        "question": "Type \"Be quiet (all of you)\" in Wolof",
        "questionFr": "Écris « Taisez-vous » en wolof",
        "correctAnswer": "Noppileen",
        "explain": "\"Noppi\" = be silent.",
        "explainFr": "« Noppi » = se taire."
      },
      {
        "id": "wo-k3b2-q15",
        "type": "multiple-choice",
        "question": "How do you say \"Well done (to one)\" in Wolof?",
        "questionFr": "Comment dit-on « Bravo (à un seul) » en wolof ?",
        "correctAnswer": "Def nga ko bu baax",
        "options": [
          "Dégluleen",
          "Def ngeen ko bu baax",
          "Toogleen",
          "Def nga ko bu baax"
        ],
        "explain": "\"Def nga ko bu baax\" = Well done (to one).",
        "explainFr": "« Def nga ko bu baax » = Bravo (à un seul)."
      },
      {
        "id": "wo-k3b2-q16",
        "type": "multiple-choice",
        "question": "How do you say \"Be quiet (all of you)\" in Wolof?",
        "questionFr": "Comment dit-on « Taisez-vous » en wolof ?",
        "correctAnswer": "Noppileen",
        "options": [
          "Def nga ko bu baax",
          "Def ngeen ko bu baax",
          "Noppileen",
          "Toogleen"
        ],
        "explain": "\"Noppi\" = be silent.",
        "explainFr": "« Noppi » = se taire."
      },
      {
        "id": "wo-k3b2-q17",
        "type": "multiple-choice",
        "question": "Do what the teacher says: \"Dégluleen! Joxoñal tablo bi.\"",
        "questionFr": "Fais ce que dit l'enseignant : « Dégluleen! Joxoñal tablo bi. »",
        "correctAnswer": "Point at the board",
        "options": [
          "Sit down",
          "Stand up",
          "Point at the board",
          "Wipe the board"
        ],
        "correctAnswerFr": "Montre le tableau",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Montre le tableau",
          "Efface le tableau"
        ],
        "explain": "Listen, and point at the board.",
        "explainFr": "Écoutez, et montre le tableau.",
        "act": {
          "scene": "school",
          "line": "Dégluleen! Joxoñal tablo bi."
        }
      },
      {
        "id": "wo-k3b2-q18",
        "type": "multiple-choice",
        "question": "How do you say \"Well done (all of you)\" in Wolof?",
        "questionFr": "Comment dit-on « Bravo (à tous) » en wolof ?",
        "correctAnswer": "Def ngeen ko bu baax",
        "options": [
          "Def nga ko bu baax",
          "Noppileen",
          "Jógleen",
          "Def ngeen ko bu baax"
        ],
        "explain": "\"Def ngeen ko bu baax\" = you (all) did it well.",
        "explainFr": "« Def ngeen ko bu baax » = vous l'avez bien fait."
      },
      {
        "id": "wo-k3b2-q19",
        "type": "multiple-choice",
        "question": "How do you say \"Sit down (all of you)\" in Wolof?",
        "questionFr": "Comment dit-on « Asseyez-vous » en wolof ?",
        "correctAnswer": "Toogleen",
        "options": [
          "Toogleen",
          "Def nga ko bu baax",
          "Dégluleen",
          "Noppileen"
        ],
        "explain": "\"Toogleen\" = Sit down (all of you).",
        "explainFr": "« Toogleen » = Asseyez-vous."
      },
      {
        "id": "wo-k3b2-q20",
        "type": "multiple-choice",
        "question": "How do you say \"Stand up (all of you)\" in Wolof?",
        "questionFr": "Comment dit-on « Levez-vous » en wolof ?",
        "correctAnswer": "Jógleen",
        "options": [
          "Dégluleen",
          "Def nga ko bu baax",
          "Toogleen",
          "Jógleen"
        ],
        "explain": "\"Jógleen\" = Stand up (all of you).",
        "explainFr": "« Jógleen » = Levez-vous."
      }
    ]
  },
  {
    "id": "wo-k3b-3",
    "stageId": "wolof-stage-3",
    "stage": 3,
    "section": 2,
    "lessonNumber": 3,
    "type": "vocabulary",
    "title": "Xamuma: when you do not know",
    "titleFr": "Xamuma : quand tu ne sais pas",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k3b3-q1",
        "type": "multiple-choice",
        "question": "What does \"Xamuma\" mean?",
        "questionFr": "Que veut dire « Xamuma » ?",
        "correctAnswer": "I don't know",
        "options": [
          "I have a question",
          "I don't know",
          "I don't understand",
          "Slowly"
        ],
        "correctAnswerFr": "Je ne sais pas",
        "optionsFr": [
          "J'ai une question",
          "Je ne sais pas",
          "Je ne comprends pas",
          "Doucement"
        ],
        "explain": "\"Xam naa\" = I know; \"xamuma\" = I do not know (-uma at the end = I ... not).",
        "explainFr": "« Xam naa » = je sais ; « xamuma » = je ne sais pas (-uma à la fin = je ne ... pas)."
      },
      {
        "id": "wo-k3b3-q2",
        "type": "multiple-choice",
        "question": "The teacher asks a hard question. You have no idea. What do you say?",
        "questionFr": "L'enseignant pose une question difficile. Tu n'en sais rien. Que dis-tu ?",
        "correctAnswer": "Xamuma",
        "options": [
          "Xamuma",
          "Xam naa",
          "Def nga ko bu baax",
          "Jërëjëf"
        ]
      },
      {
        "id": "wo-k3b3-q3",
        "type": "multiple-choice",
        "question": "What does \"Xam naa\" mean?",
        "questionFr": "Que veut dire « Xam naa » ?",
        "correctAnswer": "I know",
        "options": [
          "Slowly",
          "I don't know",
          "Say it again",
          "I know"
        ],
        "correctAnswerFr": "Je sais",
        "optionsFr": [
          "Doucement",
          "Je ne sais pas",
          "Répète-le",
          "Je sais"
        ],
        "explain": "\"Xam naa\" = I know.",
        "explainFr": "« Xam naa » = Je sais."
      },
      {
        "id": "wo-k3b3-q4",
        "type": "multiple-choice",
        "question": "What does \"Dégguma\" mean?",
        "questionFr": "Que veut dire « Dégguma » ?",
        "correctAnswer": "I don't understand",
        "options": [
          "I don't know",
          "I don't understand",
          "I have a question",
          "Say it again"
        ],
        "correctAnswerFr": "Je ne comprends pas",
        "optionsFr": [
          "Je ne sais pas",
          "Je ne comprends pas",
          "J'ai une question",
          "Répète-le"
        ],
        "explain": "\"Dégg\" = hear, understand; \"dégguma\" = I do not understand.",
        "explainFr": "« Dégg » = entendre, comprendre ; « dégguma » = je ne comprends pas."
      },
      {
        "id": "wo-k3b3-q5",
        "type": "multiple-choice",
        "question": "What does \"Am naa laaj\" mean?",
        "questionFr": "Que veut dire « Am naa laaj » ?",
        "correctAnswer": "I have a question",
        "options": [
          "Say it again",
          "I don't understand",
          "I have a question",
          "I know"
        ],
        "correctAnswerFr": "J'ai une question",
        "optionsFr": [
          "Répète-le",
          "Je ne comprends pas",
          "J'ai une question",
          "Je sais"
        ],
        "explain": "\"Laaj\" = ask, and a question.",
        "explainFr": "« Laaj » = demander, et une question."
      },
      {
        "id": "wo-k3b3-q6",
        "type": "multiple-choice",
        "question": "You put up your hand to ask something. What do you say?",
        "questionFr": "Tu lèves la main pour demander quelque chose. Que dis-tu ?",
        "correctAnswer": "Jàngalekat, am naa laaj",
        "options": [
          "Jàngalekat, am naa laaj",
          "Jàngalekat, ba beneen yoon",
          "Jàngalekat, fanaanal jàmm",
          "Jàngalekat, jëlal"
        ]
      },
      {
        "id": "wo-k3b3-q7",
        "type": "multiple-choice",
        "question": "What does \"Waxaat ko\" mean?",
        "questionFr": "Que veut dire « Waxaat ko » ?",
        "correctAnswer": "Say it again",
        "options": [
          "Say it again",
          "I don't understand",
          "I have a question",
          "I don't know"
        ],
        "correctAnswerFr": "Répète-le",
        "optionsFr": [
          "Répète-le",
          "Je ne comprends pas",
          "J'ai une question",
          "Je ne sais pas"
        ],
        "explain": "\"Wax\" = say, \"-aat\" = again.",
        "explainFr": "« Wax » = dire, « -aat » = encore."
      },
      {
        "id": "wo-k3b3-q8",
        "type": "multiple-choice",
        "question": "What does \"Ndànk\" mean?",
        "questionFr": "Que veut dire « Ndànk » ?",
        "correctAnswer": "Slowly",
        "options": [
          "I know",
          "I have a question",
          "Say it again",
          "Slowly"
        ],
        "correctAnswerFr": "Doucement",
        "optionsFr": [
          "Je sais",
          "J'ai une question",
          "Répète-le",
          "Doucement"
        ],
        "explain": "\"Ndànk\" = Slowly.",
        "explainFr": "« Ndànk » = Doucement."
      },
      {
        "id": "wo-k3b3-q9",
        "type": "multiple-choice",
        "question": "How do you say \"I don't understand\" in Wolof?",
        "questionFr": "Comment dit-on « Je ne comprends pas » en wolof ?",
        "correctAnswer": "Dégguma",
        "options": [
          "Am naa laaj",
          "Ndànk",
          "Xam naa",
          "Dégguma"
        ],
        "explain": "\"Dégg\" = hear, understand; \"dégguma\" = I do not understand.",
        "explainFr": "« Dégg » = entendre, comprendre ; « dégguma » = je ne comprends pas."
      },
      {
        "id": "wo-k3b3-q10",
        "type": "multiple-choice",
        "question": "The teacher speaks too fast. What do you say?",
        "questionFr": "L'enseignant parle trop vite. Que dis-tu ?",
        "correctAnswer": "Su la neexee, waxaat ko ndànk",
        "options": [
          "Su la neexee, waxaat ko ndànk",
          "Xamuma",
          "Def nga ko bu baax",
          "Noppileen"
        ]
      },
      {
        "id": "wo-k3b3-q11",
        "type": "type-answer",
        "question": "Type \"I don't understand\" in Wolof",
        "questionFr": "Écris « Je ne comprends pas » en wolof",
        "correctAnswer": "Dégguma",
        "explain": "\"Dégg\" = hear, understand; \"dégguma\" = I do not understand.",
        "explainFr": "« Dégg » = entendre, comprendre ; « dégguma » = je ne comprends pas."
      },
      {
        "id": "wo-k3b3-q12",
        "type": "type-answer",
        "question": "Type \"I know\" in Wolof",
        "questionFr": "Écris « Je sais » en wolof",
        "correctAnswer": "Xam naa",
        "explain": "\"Xam naa\" = I know.",
        "explainFr": "« Xam naa » = Je sais."
      },
      {
        "id": "wo-k3b3-q13",
        "type": "multiple-choice",
        "question": "How do you say \"I know\" in Wolof?",
        "questionFr": "Comment dit-on « Je sais » en wolof ?",
        "correctAnswer": "Xam naa",
        "options": [
          "Am naa laaj",
          "Xam naa",
          "Waxaat ko",
          "Dégguma"
        ],
        "explain": "\"Xam naa\" = I know.",
        "explainFr": "« Xam naa » = Je sais."
      },
      {
        "id": "wo-k3b3-q14",
        "type": "type-answer",
        "question": "Tell the teacher you do not understand.",
        "questionFr": "Dis à l'enseignant que tu ne comprends pas.",
        "correctAnswer": "Dégguma"
      },
      {
        "id": "wo-k3b3-q15",
        "type": "type-answer",
        "question": "Type \"I don't know\" in Wolof",
        "questionFr": "Écris « Je ne sais pas » en wolof",
        "correctAnswer": "Xamuma",
        "explain": "\"Xam naa\" = I know; \"xamuma\" = I do not know (-uma at the end = I ... not).",
        "explainFr": "« Xam naa » = je sais ; « xamuma » = je ne sais pas (-uma à la fin = je ne ... pas)."
      },
      {
        "id": "wo-k3b3-q16",
        "type": "multiple-choice",
        "question": "How do you say \"I have a question\" in Wolof?",
        "questionFr": "Comment dit-on « J'ai une question » en wolof ?",
        "correctAnswer": "Am naa laaj",
        "options": [
          "Am naa laaj",
          "Xam naa",
          "Ndànk",
          "Waxaat ko"
        ],
        "explain": "\"Laaj\" = ask, and a question.",
        "explainFr": "« Laaj » = demander, et une question."
      },
      {
        "id": "wo-k3b3-q17",
        "type": "multiple-choice",
        "question": "How do you say \"Say it again\" in Wolof?",
        "questionFr": "Comment dit-on « Répète-le » en wolof ?",
        "correctAnswer": "Waxaat ko",
        "options": [
          "Waxaat ko",
          "Xamuma",
          "Am naa laaj",
          "Xam naa"
        ],
        "explain": "\"Wax\" = say, \"-aat\" = again.",
        "explainFr": "« Wax » = dire, « -aat » = encore."
      },
      {
        "id": "wo-k3b3-q18",
        "type": "multiple-choice",
        "question": "Now you know the answer. What do you say?",
        "questionFr": "Maintenant tu connais la réponse. Que dis-tu ?",
        "correctAnswer": "Xam naa",
        "options": [
          "Xam naa",
          "Xamuma",
          "Dégguma",
          "Waxaat ko"
        ]
      },
      {
        "id": "wo-k3b3-q19",
        "type": "multiple-choice",
        "question": "How do you say \"I don't know\" in Wolof?",
        "questionFr": "Comment dit-on « Je ne sais pas » en wolof ?",
        "correctAnswer": "Xamuma",
        "options": [
          "Waxaat ko",
          "Am naa laaj",
          "Xamuma",
          "Dégguma"
        ],
        "explain": "\"Xam naa\" = I know; \"xamuma\" = I do not know (-uma at the end = I ... not).",
        "explainFr": "« Xam naa » = je sais ; « xamuma » = je ne sais pas (-uma à la fin = je ne ... pas)."
      },
      {
        "id": "wo-k3b3-q20",
        "type": "multiple-choice",
        "question": "How do you say \"Slowly\" in Wolof?",
        "questionFr": "Comment dit-on « Doucement » en wolof ?",
        "correctAnswer": "Ndànk",
        "options": [
          "Waxaat ko",
          "Xam naa",
          "Am naa laaj",
          "Ndànk"
        ],
        "explain": "\"Ndànk\" = Slowly.",
        "explainFr": "« Ndànk » = Doucement."
      }
    ]
  },
  {
    "id": "wo-k3b-4",
    "stageId": "wolof-stage-3",
    "stage": 3,
    "section": 2,
    "lessonNumber": 4,
    "type": "vocabulary",
    "title": "Am nga kereyo? School things",
    "titleFr": "Am nga kereyo ? Les affaires d'école",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k3b4-q1",
        "type": "multiple-choice",
        "question": "Moodu: \"Am nga kereyo?\" What does he ask?",
        "questionFr": "Moodu : « Am nga kereyo ? » Que demande-t-il ?",
        "correctAnswer": "Do you have a pencil?",
        "options": [
          "Do you have a pencil?",
          "Is this your book?",
          "Where is the school?",
          "Are you hungry?"
        ],
        "correctAnswerFr": "As-tu un crayon ?",
        "optionsFr": [
          "As-tu un crayon ?",
          "C'est ton livre ?",
          "Où est l'école ?",
          "As-tu faim ?"
        ],
        "talk": {
          "who": "ugo",
          "line": "Am nga kereyo?",
          "reply": "Waaw, am naa ko!"
        }
      },
      {
        "id": "wo-k3b4-q2",
        "type": "multiple-choice",
        "question": "What does \"Am nga kereyo?\" mean?",
        "questionFr": "Que veut dire « Am nga kereyo? » ?",
        "correctAnswer": "Do you have a pencil?",
        "options": [
          "Do you have a pencil?",
          "I don't have (any)",
          "I have it",
          "Lend me"
        ],
        "correctAnswerFr": "As-tu un crayon ?",
        "optionsFr": [
          "As-tu un crayon ?",
          "Je n'en ai pas",
          "Je l'ai",
          "Prête-moi"
        ],
        "explain": "\"Am nga\" = you have; the voice going up makes it a question.",
        "explainFr": "« Am nga » = tu as ; la voix qui monte en fait une question."
      },
      {
        "id": "wo-k3b4-q3",
        "type": "multiple-choice",
        "question": "What does \"Am naa ko\" mean?",
        "questionFr": "Que veut dire « Am naa ko » ?",
        "correctAnswer": "I have it",
        "options": [
          "I have it",
          "Do you have a pencil?",
          "I don't have (any)",
          "Lend me"
        ],
        "correctAnswerFr": "Je l'ai",
        "optionsFr": [
          "Je l'ai",
          "As-tu un crayon ?",
          "Je n'en ai pas",
          "Prête-moi"
        ],
        "explain": "\"Am naa ko\" = I have it.",
        "explainFr": "« Am naa ko » = Je l'ai."
      },
      {
        "id": "wo-k3b4-q4",
        "type": "multiple-choice",
        "question": "What does \"Amuma\" mean?",
        "questionFr": "Que veut dire « Amuma » ?",
        "correctAnswer": "I don't have (any)",
        "options": [
          "I have it",
          "I don't have (any)",
          "Break time",
          "Lend me"
        ],
        "correctAnswerFr": "Je n'en ai pas",
        "optionsFr": [
          "Je l'ai",
          "Je n'en ai pas",
          "La récréation",
          "Prête-moi"
        ],
        "explain": "\"Amuma\" = I don't have (any).",
        "explainFr": "« Amuma » = Je n'en ai pas."
      },
      {
        "id": "wo-k3b4-q5",
        "type": "multiple-choice",
        "question": "You have no pencil. What do you answer?",
        "questionFr": "Tu n'as pas de crayon. Que réponds-tu ?",
        "correctAnswer": "Déedéet, amuma",
        "options": [
          "Déedéet, amuma",
          "Waaw, am naa ko",
          "Xam naa",
          "Def nga ko bu baax"
        ]
      },
      {
        "id": "wo-k3b4-q6",
        "type": "multiple-choice",
        "question": "What does \"Abal ma\" mean?",
        "questionFr": "Que veut dire « Abal ma » ?",
        "correctAnswer": "Lend me",
        "options": [
          "Lend me",
          "I don't have (any)",
          "Break time",
          "Table, desk"
        ],
        "correctAnswerFr": "Prête-moi",
        "optionsFr": [
          "Prête-moi",
          "Je n'en ai pas",
          "La récréation",
          "Table, bureau"
        ],
        "explain": "\"Abal ma\" = Lend me.",
        "explainFr": "« Abal ma » = Prête-moi."
      },
      {
        "id": "wo-k3b4-q7",
        "type": "multiple-choice",
        "question": "What does \"Taabal\" mean?",
        "questionFr": "Que veut dire « Taabal » ?",
        "correctAnswer": "Table, desk",
        "options": [
          "Lend me",
          "Do you have a pencil?",
          "I have it",
          "Table, desk"
        ],
        "correctAnswerFr": "Table, bureau",
        "optionsFr": [
          "Prête-moi",
          "As-tu un crayon ?",
          "Je l'ai",
          "Table, bureau"
        ],
        "explain": "\"Taabal\" = Table, desk.",
        "explainFr": "« Taabal » = Table, bureau."
      },
      {
        "id": "wo-k3b4-q8",
        "type": "multiple-choice",
        "question": "What does \"Waxtu noflaay\" mean?",
        "questionFr": "Que veut dire « Waxtu noflaay » ?",
        "correctAnswer": "Break time",
        "options": [
          "I have it",
          "Lend me",
          "Break time",
          "Do you have a pencil?"
        ],
        "correctAnswerFr": "La récréation",
        "optionsFr": [
          "Je l'ai",
          "Prête-moi",
          "La récréation",
          "As-tu un crayon ?"
        ],
        "explain": "\"Waxtu\" = time, hour; \"noflaay\" = resting.",
        "explainFr": "« Waxtu » = moment, heure ; « noflaay » = repos."
      },
      {
        "id": "wo-k3b4-q9",
        "type": "multiple-choice",
        "question": "Awa: \"Abal ma sa kereyo.\" What does she want?",
        "questionFr": "Awa : « Abal ma sa kereyo. » Que veut-elle ?",
        "correctAnswer": "To borrow your pencil",
        "options": [
          "To borrow your pencil",
          "To buy your book",
          "To sit at your desk",
          "To go home"
        ],
        "correctAnswerFr": "Emprunter ton crayon",
        "optionsFr": [
          "Emprunter ton crayon",
          "Acheter ton livre",
          "S'asseoir à ton bureau",
          "Rentrer"
        ]
      },
      {
        "id": "wo-k3b4-q10",
        "type": "type-answer",
        "question": "Type \"I don't have (any)\" in Wolof",
        "questionFr": "Écris « Je n'en ai pas » en wolof",
        "correctAnswer": "Amuma",
        "explain": "\"Amuma\" = I don't have (any).",
        "explainFr": "« Amuma » = Je n'en ai pas."
      },
      {
        "id": "wo-k3b4-q11",
        "type": "multiple-choice",
        "question": "How do you say \"Lend me\" in Wolof?",
        "questionFr": "Comment dit-on « Prête-moi » en wolof ?",
        "correctAnswer": "Abal ma",
        "options": [
          "Waxtu noflaay",
          "Amuma",
          "Abal ma",
          "Taabal"
        ],
        "explain": "\"Abal ma\" = Lend me.",
        "explainFr": "« Abal ma » = Prête-moi."
      },
      {
        "id": "wo-k3b4-q12",
        "type": "multiple-choice",
        "question": "How do you say \"Table, desk\" in Wolof?",
        "questionFr": "Comment dit-on « Table, bureau » en wolof ?",
        "correctAnswer": "Taabal",
        "options": [
          "Abal ma",
          "Taabal",
          "Am nga kereyo?",
          "Waxtu noflaay"
        ],
        "explain": "\"Taabal\" = Table, desk.",
        "explainFr": "« Taabal » = Table, bureau."
      },
      {
        "id": "wo-k3b4-q13",
        "type": "multiple-choice",
        "question": "Do what the teacher says: \"Waxtu noflaay! Jëlal sa saku.\"",
        "questionFr": "Fais ce que dit l'enseignant : « Waxtu noflaay! Jëlal sa saku. »",
        "correctAnswer": "Take your bag",
        "options": [
          "Sit down",
          "Stand up",
          "Take your bag",
          "Write your name on the board"
        ],
        "correctAnswerFr": "Prends ton sac",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Prends ton sac",
          "Écris ton nom au tableau"
        ],
        "explain": "Break time has come: take your bag.",
        "explainFr": "C'est la récréation : prends ton sac.",
        "act": {
          "scene": "school",
          "line": "Waxtu noflaay! Jëlal sa saku."
        }
      },
      {
        "id": "wo-k3b4-q14",
        "type": "multiple-choice",
        "question": "How do you say \"Break time\" in Wolof?",
        "questionFr": "Comment dit-on « La récréation » en wolof ?",
        "correctAnswer": "Waxtu noflaay",
        "options": [
          "Amuma",
          "Waxtu noflaay",
          "Am nga kereyo?",
          "Am naa ko"
        ],
        "explain": "\"Waxtu\" = time, hour; \"noflaay\" = resting.",
        "explainFr": "« Waxtu » = moment, heure ; « noflaay » = repos."
      },
      {
        "id": "wo-k3b4-q15",
        "type": "type-answer",
        "question": "Type \"I have it\" in Wolof",
        "questionFr": "Écris « Je l'ai » en wolof",
        "correctAnswer": "Am naa ko",
        "explain": "\"Am naa ko\" = I have it.",
        "explainFr": "« Am naa ko » = Je l'ai."
      },
      {
        "id": "wo-k3b4-q16",
        "type": "multiple-choice",
        "question": "How do you say \"I don't have (any)\" in Wolof?",
        "questionFr": "Comment dit-on « Je n'en ai pas » en wolof ?",
        "correctAnswer": "Amuma",
        "options": [
          "Am nga kereyo?",
          "Abal ma",
          "Waxtu noflaay",
          "Amuma"
        ],
        "explain": "\"Amuma\" = I don't have (any).",
        "explainFr": "« Amuma » = Je n'en ai pas."
      },
      {
        "id": "wo-k3b4-q17",
        "type": "multiple-choice",
        "question": "Do what the teacher says: \"Su la neexee, fompal tablo bi.\"",
        "questionFr": "Fais ce que dit l'enseignant : « Su la neexee, fompal tablo bi. »",
        "correctAnswer": "Wipe the board",
        "options": [
          "Sit down",
          "Take your bag",
          "Wipe the board",
          "Open your book"
        ],
        "correctAnswerFr": "Efface le tableau",
        "optionsFr": [
          "Assieds-toi",
          "Prends ton sac",
          "Efface le tableau",
          "Ouvre ton livre"
        ],
        "explain": "Wipe the board, please.",
        "explainFr": "Efface le tableau, s'il te plaît.",
        "act": {
          "scene": "school",
          "line": "Su la neexee, fompal tablo bi."
        }
      },
      {
        "id": "wo-k3b4-q18",
        "type": "multiple-choice",
        "question": "How do you say \"Do you have a pencil?\" in Wolof?",
        "questionFr": "Comment dit-on « As-tu un crayon ? » en wolof ?",
        "correctAnswer": "Am nga kereyo?",
        "options": [
          "Taabal",
          "Am nga kereyo?",
          "Am naa ko",
          "Waxtu noflaay"
        ],
        "explain": "\"Am nga\" = you have; the voice going up makes it a question.",
        "explainFr": "« Am nga » = tu as ; la voix qui monte en fait une question."
      },
      {
        "id": "wo-k3b4-q19",
        "type": "type-answer",
        "question": "Type \"Do you have a pencil?\" in Wolof",
        "questionFr": "Écris « As-tu un crayon ? » en wolof",
        "correctAnswer": "Am nga kereyo",
        "explain": "\"Am nga\" = you have; the voice going up makes it a question.",
        "explainFr": "« Am nga » = tu as ; la voix qui monte en fait une question."
      },
      {
        "id": "wo-k3b4-q20",
        "type": "multiple-choice",
        "question": "How do you say \"I have it\" in Wolof?",
        "questionFr": "Comment dit-on « Je l'ai » en wolof ?",
        "correctAnswer": "Am naa ko",
        "options": [
          "Am naa ko",
          "Abal ma",
          "Amuma",
          "Taabal"
        ],
        "explain": "\"Am naa ko\" = I have it.",
        "explainFr": "« Am naa ko » = Je l'ai."
      }
    ]
  },
  {
    "id": "wo-k3b-5",
    "stageId": "wolof-stage-3",
    "stage": 3,
    "section": 2,
    "lessonNumber": 5,
    "type": "vocabulary",
    "title": "Revision: the classroom chest",
    "titleFr": "Révision : le coffre de la classe",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k3b5-q1",
        "type": "multiple-choice",
        "question": "You put up your hand to ask something. What do you say?",
        "questionFr": "Tu lèves la main pour demander quelque chose. Que dis-tu ?",
        "correctAnswer": "Jàngalekat, am naa laaj",
        "options": [
          "Jàngalekat, am naa laaj",
          "Jàngalekat, ba beneen yoon",
          "Jàngalekat, fanaanal jàmm",
          "Jàngalekat, jëlal"
        ]
      },
      {
        "id": "wo-k3b5-q2",
        "type": "multiple-choice",
        "question": "What does \"Dégguma\" mean?",
        "questionFr": "Que veut dire « Dégguma » ?",
        "correctAnswer": "I don't understand",
        "options": [
          "I don't know",
          "I don't understand",
          "I have a question",
          "Say it again"
        ],
        "correctAnswerFr": "Je ne comprends pas",
        "optionsFr": [
          "Je ne sais pas",
          "Je ne comprends pas",
          "J'ai une question",
          "Répète-le"
        ],
        "explain": "\"Dégg\" = hear, understand; \"dégguma\" = I do not understand.",
        "explainFr": "« Dégg » = entendre, comprendre ; « dégguma » = je ne comprends pas."
      },
      {
        "id": "wo-k3b5-q3",
        "type": "type-answer",
        "question": "Type \"Stand up (all of you)\" in Wolof",
        "questionFr": "Écris « Levez-vous » en wolof",
        "correctAnswer": "Jógleen",
        "explain": "\"Jógleen\" = Stand up (all of you).",
        "explainFr": "« Jógleen » = Levez-vous."
      },
      {
        "id": "wo-k3b5-q4",
        "type": "multiple-choice",
        "question": "How do you say \"To teach\" in Wolof?",
        "questionFr": "Comment dit-on « Enseigner » en wolof ?",
        "correctAnswer": "Jàngal",
        "options": [
          "Araf",
          "Jàng",
          "Njàng",
          "Jàngal"
        ],
        "explain": "\"Jàngal\" = To teach.",
        "explainFr": "« Jàngal » = Enseigner."
      },
      {
        "id": "wo-k3b5-q5",
        "type": "multiple-choice",
        "question": "Awa: \"Abal ma sa kereyo.\" What does she want?",
        "questionFr": "Awa : « Abal ma sa kereyo. » Que veut-elle ?",
        "correctAnswer": "To borrow your pencil",
        "options": [
          "To borrow your pencil",
          "To buy your book",
          "To sit at your desk",
          "To go home"
        ],
        "correctAnswerFr": "Emprunter ton crayon",
        "optionsFr": [
          "Emprunter ton crayon",
          "Acheter ton livre",
          "S'asseoir à ton bureau",
          "Rentrer"
        ]
      },
      {
        "id": "wo-k3b5-q6",
        "type": "multiple-choice",
        "question": "How do you say \"Be quiet (all of you)\" in Wolof?",
        "questionFr": "Comment dit-on « Taisez-vous » en wolof ?",
        "correctAnswer": "Noppileen",
        "options": [
          "Def nga ko bu baax",
          "Def ngeen ko bu baax",
          "Noppileen",
          "Toogleen"
        ],
        "explain": "\"Noppi\" = be silent.",
        "explainFr": "« Noppi » = se taire."
      },
      {
        "id": "wo-k3b5-q7",
        "type": "multiple-choice",
        "question": "How do you say \"Do you have a pencil?\" in Wolof?",
        "questionFr": "Comment dit-on « As-tu un crayon ? » en wolof ?",
        "correctAnswer": "Am nga kereyo?",
        "options": [
          "Taabal",
          "Am nga kereyo?",
          "Am naa ko",
          "Waxtu noflaay"
        ],
        "explain": "\"Am nga\" = you have; the voice going up makes it a question.",
        "explainFr": "« Am nga » = tu as ; la voix qui monte en fait une question."
      },
      {
        "id": "wo-k3b5-q8",
        "type": "multiple-choice",
        "question": "How do you say \"Pencil\" in Wolof?",
        "questionFr": "Comment dit-on « Crayon » en wolof ?",
        "correctAnswer": "Kereyo",
        "options": [
          "Jàngal",
          "Bind",
          "Kereyo",
          "Jàng"
        ],
        "explain": "\"Kereyo\" = Pencil.",
        "explainFr": "« Kereyo » = Crayon."
      },
      {
        "id": "wo-k3b5-q9",
        "type": "multiple-choice",
        "question": "Do what the teacher says: \"Jógleen!\"",
        "questionFr": "Fais ce que dit l'enseignant : « Jógleen! »",
        "correctAnswer": "Stand up",
        "options": [
          "Sit down",
          "Stand up",
          "Point at the board",
          "Open your book"
        ],
        "correctAnswerFr": "Lève-toi",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Montre le tableau",
          "Ouvre ton livre"
        ],
        "explain": "Stand up, everyone.",
        "explainFr": "Levez-vous, tout le monde.",
        "act": {
          "scene": "school",
          "line": "Jógleen!"
        }
      },
      {
        "id": "wo-k3b5-q10",
        "type": "multiple-choice",
        "question": "Do what the teacher says: \"Su la neexee, fompal tablo bi.\"",
        "questionFr": "Fais ce que dit l'enseignant : « Su la neexee, fompal tablo bi. »",
        "correctAnswer": "Wipe the board",
        "options": [
          "Sit down",
          "Take your bag",
          "Wipe the board",
          "Open your book"
        ],
        "correctAnswerFr": "Efface le tableau",
        "optionsFr": [
          "Assieds-toi",
          "Prends ton sac",
          "Efface le tableau",
          "Ouvre ton livre"
        ],
        "explain": "Wipe the board, please.",
        "explainFr": "Efface le tableau, s'il te plaît.",
        "act": {
          "scene": "school",
          "line": "Su la neexee, fompal tablo bi."
        }
      },
      {
        "id": "wo-k3b5-q11",
        "type": "multiple-choice",
        "question": "How do you say \"Slowly\" in Wolof?",
        "questionFr": "Comment dit-on « Doucement » en wolof ?",
        "correctAnswer": "Ndànk",
        "options": [
          "Waxaat ko",
          "Xam naa",
          "Am naa laaj",
          "Ndànk"
        ],
        "explain": "\"Ndànk\" = Slowly.",
        "explainFr": "« Ndànk » = Doucement."
      },
      {
        "id": "wo-k3b5-q12",
        "type": "multiple-choice",
        "question": "How do you say \"I know\" in Wolof?",
        "questionFr": "Comment dit-on « Je sais » en wolof ?",
        "correctAnswer": "Xam naa",
        "options": [
          "Am naa laaj",
          "Xam naa",
          "Waxaat ko",
          "Dégguma"
        ],
        "explain": "\"Xam naa\" = I know.",
        "explainFr": "« Xam naa » = Je sais."
      },
      {
        "id": "wo-k3b5-q13",
        "type": "multiple-choice",
        "question": "Do what the teacher says: \"Bindal sa tur.\"",
        "questionFr": "Fais ce que dit l'enseignant : « Bindal sa tur. »",
        "correctAnswer": "Write your name on the board",
        "options": [
          "Sit down",
          "Stand up",
          "Wipe the board",
          "Write your name on the board"
        ],
        "correctAnswerFr": "Écris ton nom au tableau",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Efface le tableau",
          "Écris ton nom au tableau"
        ],
        "explain": "\"Bindal sa tur\" = write your name.",
        "explainFr": "« Bindal sa tur » = écris ton nom.",
        "act": {
          "scene": "school",
          "line": "Bindal sa tur.",
          "start": {
            "board": "clean"
          }
        }
      },
      {
        "id": "wo-k3b5-q14",
        "type": "multiple-choice",
        "question": "Now you know the answer. What do you say?",
        "questionFr": "Maintenant tu connais la réponse. Que dis-tu ?",
        "correctAnswer": "Xam naa",
        "options": [
          "Xam naa",
          "Xamuma",
          "Dégguma",
          "Waxaat ko"
        ]
      },
      {
        "id": "wo-k3b5-q15",
        "type": "multiple-choice",
        "question": "How do you say \"Listen (all of you)\" in Wolof?",
        "questionFr": "Comment dit-on « Écoutez » en wolof ?",
        "correctAnswer": "Dégluleen",
        "options": [
          "Def ngeen ko bu baax",
          "Def nga ko bu baax",
          "Dégluleen",
          "Jógleen"
        ],
        "explain": "\"-leen\" at the end = all of you: déglul = listen, dégluleen = listen, everyone.",
        "explainFr": "« -leen » à la fin = vous tous : déglul = écoute, dégluleen = écoutez."
      },
      {
        "id": "wo-k3b5-q16",
        "type": "multiple-choice",
        "question": "How do you say \"Letter (of the alphabet)\" in Wolof?",
        "questionFr": "Comment dit-on « Lettre (de l'alphabet) » en wolof ?",
        "correctAnswer": "Araf",
        "options": [
          "Njàng",
          "Bind",
          "Araf",
          "Jàng"
        ],
        "explain": "\"Araf\" = Letter (of the alphabet).",
        "explainFr": "« Araf » = Lettre (de l'alphabet)."
      },
      {
        "id": "wo-k3b5-q17",
        "type": "type-answer",
        "question": "Type \"Do you have a pencil?\" in Wolof",
        "questionFr": "Écris « As-tu un crayon ? » en wolof",
        "correctAnswer": "Am nga kereyo",
        "explain": "\"Am nga\" = you have; the voice going up makes it a question.",
        "explainFr": "« Am nga » = tu as ; la voix qui monte en fait une question."
      },
      {
        "id": "wo-k3b5-q18",
        "type": "multiple-choice",
        "question": "How do you say \"Study, lesson\" in Wolof?",
        "questionFr": "Comment dit-on « Étude, leçon » en wolof ?",
        "correctAnswer": "Njàng",
        "options": [
          "Jàngal",
          "Njàng",
          "Kereyo",
          "Araf"
        ],
        "explain": "\"Njàng\" = Study, lesson.",
        "explainFr": "« Njàng » = Étude, leçon."
      },
      {
        "id": "wo-k3b5-q19",
        "type": "multiple-choice",
        "question": "What does \"Taabal\" mean?",
        "questionFr": "Que veut dire « Taabal » ?",
        "correctAnswer": "Table, desk",
        "options": [
          "Lend me",
          "Do you have a pencil?",
          "I have it",
          "Table, desk"
        ],
        "correctAnswerFr": "Table, bureau",
        "optionsFr": [
          "Prête-moi",
          "As-tu un crayon ?",
          "Je l'ai",
          "Table, bureau"
        ],
        "explain": "\"Taabal\" = Table, desk.",
        "explainFr": "« Taabal » = Table, bureau."
      },
      {
        "id": "wo-k3b5-q20",
        "type": "multiple-choice",
        "question": "What does \"Def ngeen ko bu baax\" mean?",
        "questionFr": "Que veut dire « Def ngeen ko bu baax » ?",
        "correctAnswer": "Well done (all of you)",
        "options": [
          "Well done (to one)",
          "Well done (all of you)",
          "Stand up (all of you)",
          "Listen (all of you)"
        ],
        "correctAnswerFr": "Bravo (à tous)",
        "optionsFr": [
          "Bravo (à un seul)",
          "Bravo (à tous)",
          "Levez-vous",
          "Écoutez"
        ],
        "explain": "\"Def ngeen ko bu baax\" = you (all) did it well.",
        "explainFr": "« Def ngeen ko bu baax » = vous l'avez bien fait."
      }
    ]
  },
  {
    "id": "wo-k3b-6",
    "stageId": "wolof-stage-3",
    "stage": 3,
    "section": 2,
    "lessonNumber": 6,
    "type": "vocabulary",
    "title": "A school day",
    "titleFr": "Une journée d'école",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k3b6-q1",
        "type": "multiple-choice",
        "question": "Do what the teacher says: \"Dégluleen! Jógleen!\"",
        "questionFr": "Fais ce que dit l'enseignant : « Dégluleen! Jógleen! »",
        "correctAnswer": "Stand up",
        "options": [
          "Sit down",
          "Stand up",
          "Point at the board",
          "Open your book"
        ],
        "correctAnswerFr": "Lève-toi",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Montre le tableau",
          "Ouvre ton livre"
        ],
        "explain": "Listen: stand up!",
        "explainFr": "Écoutez : levez-vous !",
        "act": {
          "scene": "school",
          "line": "Dégluleen! Jógleen!"
        }
      },
      {
        "id": "wo-k3b6-q2",
        "type": "multiple-choice",
        "question": "What does \"Xam naa\" mean?",
        "questionFr": "Que veut dire « Xam naa » ?",
        "correctAnswer": "I know",
        "options": [
          "Slowly",
          "I don't know",
          "Say it again",
          "I know"
        ],
        "correctAnswerFr": "Je sais",
        "optionsFr": [
          "Doucement",
          "Je ne sais pas",
          "Répète-le",
          "Je sais"
        ],
        "explain": "\"Xam naa\" = I know.",
        "explainFr": "« Xam naa » = Je sais."
      },
      {
        "id": "wo-k3b6-q3",
        "type": "multiple-choice",
        "question": "What does \"Njàng\" mean?",
        "questionFr": "Que veut dire « Njàng » ?",
        "correctAnswer": "Study, lesson",
        "options": [
          "To read, to learn",
          "To teach",
          "To write",
          "Study, lesson"
        ],
        "correctAnswerFr": "Étude, leçon",
        "optionsFr": [
          "Lire, apprendre",
          "Enseigner",
          "Écrire",
          "Étude, leçon"
        ],
        "explain": "\"Njàng\" = Study, lesson.",
        "explainFr": "« Njàng » = Étude, leçon."
      },
      {
        "id": "wo-k3b6-q4",
        "type": "multiple-choice",
        "question": "Do what the teacher says: \"Toogleen, ubbileen seen téere.\"",
        "questionFr": "Fais ce que dit l'enseignant : « Toogleen, ubbileen seen téere. »",
        "correctAnswer": "Open your book",
        "options": [
          "Sit down",
          "Stand up",
          "Point at the board",
          "Open your book"
        ],
        "correctAnswerFr": "Ouvre ton livre",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Montre le tableau",
          "Ouvre ton livre"
        ],
        "explain": "Sit and open your books.",
        "explainFr": "Asseyez-vous et ouvrez vos livres.",
        "act": {
          "scene": "school",
          "line": "Toogleen, ubbileen seen téere."
        }
      },
      {
        "id": "wo-k3b6-q5",
        "type": "multiple-choice",
        "question": "How do you say \"I have a question\" in Wolof?",
        "questionFr": "Comment dit-on « J'ai une question » en wolof ?",
        "correctAnswer": "Am naa laaj",
        "options": [
          "Am naa laaj",
          "Xam naa",
          "Ndànk",
          "Waxaat ko"
        ],
        "explain": "\"Laaj\" = ask, and a question.",
        "explainFr": "« Laaj » = demander, et une question."
      },
      {
        "id": "wo-k3b6-q6",
        "type": "multiple-choice",
        "question": "What does \"Kereyo\" mean?",
        "questionFr": "Que veut dire « Kereyo » ?",
        "correctAnswer": "Pencil",
        "options": [
          "To write",
          "Pencil",
          "To read, to learn",
          "Letter (of the alphabet)"
        ],
        "correctAnswerFr": "Crayon",
        "optionsFr": [
          "Écrire",
          "Crayon",
          "Lire, apprendre",
          "Lettre (de l'alphabet)"
        ],
        "explain": "\"Kereyo\" = Pencil.",
        "explainFr": "« Kereyo » = Crayon."
      },
      {
        "id": "wo-k3b6-q7",
        "type": "multiple-choice",
        "question": "Awa has no pencil. What does she ask you?",
        "questionFr": "Awa n'a pas de crayon. Que te demande-t-elle ?",
        "correctAnswer": "Abal ma kereyo",
        "options": [
          "Abal ma kereyo",
          "Noppileen",
          "Def nga ko bu baax",
          "Xamuma"
        ]
      },
      {
        "id": "wo-k3b6-q8",
        "type": "multiple-choice",
        "question": "What does \"Araf\" mean?",
        "questionFr": "Que veut dire « Araf » ?",
        "correctAnswer": "Letter (of the alphabet)",
        "options": [
          "To read, to learn",
          "Letter (of the alphabet)",
          "To teach",
          "To write"
        ],
        "correctAnswerFr": "Lettre (de l'alphabet)",
        "optionsFr": [
          "Lire, apprendre",
          "Lettre (de l'alphabet)",
          "Enseigner",
          "Écrire"
        ],
        "explain": "\"Araf\" = Letter (of the alphabet).",
        "explainFr": "« Araf » = Lettre (de l'alphabet)."
      },
      {
        "id": "wo-k3b6-q9",
        "type": "multiple-choice",
        "question": "What does \"Ndànk\" mean?",
        "questionFr": "Que veut dire « Ndànk » ?",
        "correctAnswer": "Slowly",
        "options": [
          "I know",
          "I have a question",
          "Say it again",
          "Slowly"
        ],
        "correctAnswerFr": "Doucement",
        "optionsFr": [
          "Je sais",
          "J'ai une question",
          "Répète-le",
          "Doucement"
        ],
        "explain": "\"Ndànk\" = Slowly.",
        "explainFr": "« Ndànk » = Doucement."
      },
      {
        "id": "wo-k3b6-q10",
        "type": "multiple-choice",
        "question": "Do what the teacher says: \"Bindal sa tur ci tablo bi.\"",
        "questionFr": "Fais ce que dit l'enseignant : « Bindal sa tur ci tablo bi. »",
        "correctAnswer": "Write your name on the board",
        "options": [
          "Sit down",
          "Stand up",
          "Wipe the board",
          "Write your name on the board"
        ],
        "correctAnswerFr": "Écris ton nom au tableau",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Efface le tableau",
          "Écris ton nom au tableau"
        ],
        "explain": "Write your name on the board.",
        "explainFr": "Écris ton nom au tableau.",
        "act": {
          "scene": "school",
          "line": "Bindal sa tur ci tablo bi.",
          "start": {
            "board": "clean"
          }
        }
      },
      {
        "id": "wo-k3b6-q11",
        "type": "multiple-choice",
        "question": "What does \"Jógleen\" mean?",
        "questionFr": "Que veut dire « Jógleen » ?",
        "correctAnswer": "Stand up (all of you)",
        "options": [
          "Listen (all of you)",
          "Stand up (all of you)",
          "Well done (to one)",
          "Be quiet (all of you)"
        ],
        "correctAnswerFr": "Levez-vous",
        "optionsFr": [
          "Écoutez",
          "Levez-vous",
          "Bravo (à un seul)",
          "Taisez-vous"
        ],
        "explain": "\"Jógleen\" = Stand up (all of you).",
        "explainFr": "« Jógleen » = Levez-vous."
      },
      {
        "id": "wo-k3b6-q12",
        "type": "multiple-choice",
        "question": "The teacher says \"Jàngal téere bi.\" What must you do?",
        "questionFr": "L'enseignant dit « Jàngal téere bi. » Que dois-tu faire ?",
        "correctAnswer": "Read the book",
        "options": [
          "Read the book",
          "Close the book",
          "Write a letter",
          "Go home"
        ],
        "correctAnswerFr": "Lire le livre",
        "optionsFr": [
          "Lire le livre",
          "Fermer le livre",
          "Écrire une lettre",
          "Rentrer"
        ],
        "explain": "\"Jàngal\" here = read it (jàng + -al). The same word also means teach: listen to who says it.",
        "explainFr": "« Jàngal » ici = lis-le (jàng + -al). Le même mot veut aussi dire enseigner : écoute qui le dit."
      },
      {
        "id": "wo-k3b6-q13",
        "type": "multiple-choice",
        "question": "The teacher: \"Def nga ko bu baax!\" You answer:",
        "questionFr": "L'enseignant : « Def nga ko bu baax ! » Tu réponds :",
        "correctAnswer": "Jërëjëf",
        "options": [
          "Jërëjëf",
          "Def nga ko bu baax",
          "Baal ma",
          "Déedéet"
        ]
      },
      {
        "id": "wo-k3b6-q14",
        "type": "multiple-choice",
        "question": "How do you say \"I have it\" in Wolof?",
        "questionFr": "Comment dit-on « Je l'ai » en wolof ?",
        "correctAnswer": "Am naa ko",
        "options": [
          "Am naa ko",
          "Abal ma",
          "Amuma",
          "Taabal"
        ],
        "explain": "\"Am naa ko\" = I have it.",
        "explainFr": "« Am naa ko » = Je l'ai."
      },
      {
        "id": "wo-k3b6-q15",
        "type": "multiple-choice",
        "question": "The teacher asks a hard question. You have no idea. What do you say?",
        "questionFr": "L'enseignant pose une question difficile. Tu n'en sais rien. Que dis-tu ?",
        "correctAnswer": "Xamuma",
        "options": [
          "Xamuma",
          "Xam naa",
          "Def nga ko bu baax",
          "Jërëjëf"
        ]
      },
      {
        "id": "wo-k3b6-q16",
        "type": "multiple-choice",
        "question": "Do what the teacher says: \"Waxtu noflaay! Jëlal sa saku.\"",
        "questionFr": "Fais ce que dit l'enseignant : « Waxtu noflaay! Jëlal sa saku. »",
        "correctAnswer": "Take your bag",
        "options": [
          "Sit down",
          "Stand up",
          "Take your bag",
          "Write your name on the board"
        ],
        "correctAnswerFr": "Prends ton sac",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Prends ton sac",
          "Écris ton nom au tableau"
        ],
        "explain": "Break time: take your bag.",
        "explainFr": "La récré : prends ton sac.",
        "act": {
          "scene": "school",
          "line": "Waxtu noflaay! Jëlal sa saku."
        }
      },
      {
        "id": "wo-k3b6-q17",
        "type": "multiple-choice",
        "question": "How do you say \"Listen (all of you)\" in Wolof?",
        "questionFr": "Comment dit-on « Écoutez » en wolof ?",
        "correctAnswer": "Dégluleen",
        "options": [
          "Def ngeen ko bu baax",
          "Def nga ko bu baax",
          "Dégluleen",
          "Jógleen"
        ],
        "explain": "\"-leen\" at the end = all of you: déglul = listen, dégluleen = listen, everyone.",
        "explainFr": "« -leen » à la fin = vous tous : déglul = écoute, dégluleen = écoutez."
      },
      {
        "id": "wo-k3b6-q18",
        "type": "multiple-choice",
        "question": "How do you say \"Pencil\" in Wolof?",
        "questionFr": "Comment dit-on « Crayon » en wolof ?",
        "correctAnswer": "Kereyo",
        "options": [
          "Jàngal",
          "Bind",
          "Kereyo",
          "Jàng"
        ],
        "explain": "\"Kereyo\" = Pencil.",
        "explainFr": "« Kereyo » = Crayon."
      },
      {
        "id": "wo-k3b6-q19",
        "type": "multiple-choice",
        "question": "How do you say \"Slowly\" in Wolof?",
        "questionFr": "Comment dit-on « Doucement » en wolof ?",
        "correctAnswer": "Ndànk",
        "options": [
          "Waxaat ko",
          "Xam naa",
          "Am naa laaj",
          "Ndànk"
        ],
        "explain": "\"Ndànk\" = Slowly.",
        "explainFr": "« Ndànk » = Doucement."
      },
      {
        "id": "wo-k3b6-q20",
        "type": "multiple-choice",
        "question": "How do you say \"To read, to learn\" in Wolof?",
        "questionFr": "Comment dit-on « Lire, apprendre » en wolof ?",
        "correctAnswer": "Jàng",
        "options": [
          "Jàngal",
          "Jàng",
          "Bind",
          "Araf"
        ],
        "explain": "\"Jàng\" = read, and also learn, study.",
        "explainFr": "« Jàng » = lire, et aussi apprendre, étudier."
      }
    ]
  },
  {
    "id": "wo-k3b-7",
    "stageId": "wolof-stage-3",
    "stage": 3,
    "section": 2,
    "lessonNumber": 7,
    "type": "vocabulary",
    "title": "The classroom test",
    "titleFr": "L'épreuve de la classe",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k3b7-q1",
        "type": "multiple-choice",
        "question": "The classroom test. The teacher asks a word you do not know. Best answer?",
        "questionFr": "L'épreuve de la classe. L'enseignant demande un mot que tu ne connais pas. Meilleure réponse ?",
        "correctAnswer": "Xamuma, waxaat ko",
        "options": [
          "Xamuma, waxaat ko",
          "Def nga ko bu baax",
          "Noppileen",
          "Ba beneen yoon"
        ],
        "talk": {
          "who": "elder",
          "line": "Lan mooy golo?"
        }
      },
      {
        "id": "wo-k3b7-m1",
        "type": "type-answer",
        "question": "Type \"I know\" in Wolof",
        "questionFr": "Écris « Je sais » en wolof",
        "correctAnswer": "Xam naa",
        "explain": "\"Xam naa\" = I know.",
        "explainFr": "« Xam naa » = Je sais."
      },
      {
        "id": "wo-k3b7-m2",
        "type": "multiple-choice",
        "question": "How do you say \"Sit down (all of you)\" in Wolof?",
        "questionFr": "Comment dit-on « Asseyez-vous » en wolof ?",
        "correctAnswer": "Toogleen",
        "options": [
          "Toogleen",
          "Def nga ko bu baax",
          "Dégluleen",
          "Noppileen"
        ],
        "explain": "\"Toogleen\" = Sit down (all of you).",
        "explainFr": "« Toogleen » = Asseyez-vous."
      },
      {
        "id": "wo-k3b7-m3",
        "type": "multiple-choice",
        "question": "What does \"Dégguma\" mean?",
        "questionFr": "Que veut dire « Dégguma » ?",
        "correctAnswer": "I don't understand",
        "options": [
          "I don't know",
          "I don't understand",
          "I have a question",
          "Say it again"
        ],
        "correctAnswerFr": "Je ne comprends pas",
        "optionsFr": [
          "Je ne sais pas",
          "Je ne comprends pas",
          "J'ai une question",
          "Répète-le"
        ],
        "explain": "\"Dégg\" = hear, understand; \"dégguma\" = I do not understand.",
        "explainFr": "« Dégg » = entendre, comprendre ; « dégguma » = je ne comprends pas."
      },
      {
        "id": "wo-k3b7-m4",
        "type": "multiple-choice",
        "question": "You have no pencil. What do you answer?",
        "questionFr": "Tu n'as pas de crayon. Que réponds-tu ?",
        "correctAnswer": "Déedéet, amuma",
        "options": [
          "Déedéet, amuma",
          "Waaw, am naa ko",
          "Xam naa",
          "Def nga ko bu baax"
        ]
      },
      {
        "id": "wo-k3b7-m5",
        "type": "multiple-choice",
        "question": "How do you say \"Pencil\" in Wolof?",
        "questionFr": "Comment dit-on « Crayon » en wolof ?",
        "correctAnswer": "Kereyo",
        "options": [
          "Jàngal",
          "Bind",
          "Kereyo",
          "Jàng"
        ],
        "explain": "\"Kereyo\" = Pencil.",
        "explainFr": "« Kereyo » = Crayon."
      },
      {
        "id": "wo-k3b7-m6",
        "type": "multiple-choice",
        "question": "What does \"Abal ma\" mean?",
        "questionFr": "Que veut dire « Abal ma » ?",
        "correctAnswer": "Lend me",
        "options": [
          "Lend me",
          "I don't have (any)",
          "Break time",
          "Table, desk"
        ],
        "correctAnswerFr": "Prête-moi",
        "optionsFr": [
          "Prête-moi",
          "Je n'en ai pas",
          "La récréation",
          "Table, bureau"
        ],
        "explain": "\"Abal ma\" = Lend me.",
        "explainFr": "« Abal ma » = Prête-moi."
      },
      {
        "id": "wo-k3b7-m7",
        "type": "multiple-choice",
        "question": "Do what the teacher says: \"Waxtu noflaay! Jëlal sa saku.\"",
        "questionFr": "Fais ce que dit l'enseignant : « Waxtu noflaay! Jëlal sa saku. »",
        "correctAnswer": "Take your bag",
        "options": [
          "Sit down",
          "Stand up",
          "Take your bag",
          "Write your name on the board"
        ],
        "correctAnswerFr": "Prends ton sac",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Prends ton sac",
          "Écris ton nom au tableau"
        ],
        "explain": "Break time: take your bag.",
        "explainFr": "La récré : prends ton sac.",
        "act": {
          "scene": "school",
          "line": "Waxtu noflaay! Jëlal sa saku."
        }
      },
      {
        "id": "wo-k3b7-m8",
        "type": "multiple-choice",
        "question": "What does \"Ndànk\" mean?",
        "questionFr": "Que veut dire « Ndànk » ?",
        "correctAnswer": "Slowly",
        "options": [
          "I know",
          "I have a question",
          "Say it again",
          "Slowly"
        ],
        "correctAnswerFr": "Doucement",
        "optionsFr": [
          "Je sais",
          "J'ai une question",
          "Répète-le",
          "Doucement"
        ],
        "explain": "\"Ndànk\" = Slowly.",
        "explainFr": "« Ndànk » = Doucement."
      },
      {
        "id": "wo-k3b7-m9",
        "type": "multiple-choice",
        "question": "How do you say \"Well done (to one)\" in Wolof?",
        "questionFr": "Comment dit-on « Bravo (à un seul) » en wolof ?",
        "correctAnswer": "Def nga ko bu baax",
        "options": [
          "Dégluleen",
          "Def ngeen ko bu baax",
          "Toogleen",
          "Def nga ko bu baax"
        ],
        "explain": "\"Def nga ko bu baax\" = Well done (to one).",
        "explainFr": "« Def nga ko bu baax » = Bravo (à un seul)."
      },
      {
        "id": "wo-k3b7-m10",
        "type": "multiple-choice",
        "question": "What does \"Am nga kereyo?\" mean?",
        "questionFr": "Que veut dire « Am nga kereyo? » ?",
        "correctAnswer": "Do you have a pencil?",
        "options": [
          "Do you have a pencil?",
          "I don't have (any)",
          "I have it",
          "Lend me"
        ],
        "correctAnswerFr": "As-tu un crayon ?",
        "optionsFr": [
          "As-tu un crayon ?",
          "Je n'en ai pas",
          "Je l'ai",
          "Prête-moi"
        ],
        "explain": "\"Am nga\" = you have; the voice going up makes it a question.",
        "explainFr": "« Am nga » = tu as ; la voix qui monte en fait une question."
      },
      {
        "id": "wo-k3b7-m11",
        "type": "multiple-choice",
        "question": "Do what the teacher says: \"Toogleen, ubbileen seen téere.\"",
        "questionFr": "Fais ce que dit l'enseignant : « Toogleen, ubbileen seen téere. »",
        "correctAnswer": "Open your book",
        "options": [
          "Sit down",
          "Stand up",
          "Point at the board",
          "Open your book"
        ],
        "correctAnswerFr": "Ouvre ton livre",
        "optionsFr": [
          "Assieds-toi",
          "Lève-toi",
          "Montre le tableau",
          "Ouvre ton livre"
        ],
        "explain": "Sit and open your books.",
        "explainFr": "Asseyez-vous et ouvrez vos livres.",
        "act": {
          "scene": "school",
          "line": "Toogleen, ubbileen seen téere."
        }
      },
      {
        "id": "wo-k3b7-m12",
        "type": "multiple-choice",
        "question": "What does \"Kereyo\" mean?",
        "questionFr": "Que veut dire « Kereyo » ?",
        "correctAnswer": "Pencil",
        "options": [
          "To write",
          "Pencil",
          "To read, to learn",
          "Letter (of the alphabet)"
        ],
        "correctAnswerFr": "Crayon",
        "optionsFr": [
          "Écrire",
          "Crayon",
          "Lire, apprendre",
          "Lettre (de l'alphabet)"
        ],
        "explain": "\"Kereyo\" = Pencil.",
        "explainFr": "« Kereyo » = Crayon."
      },
      {
        "id": "wo-k3b7-m13",
        "type": "multiple-choice",
        "question": "What does \"Jógleen\" mean?",
        "questionFr": "Que veut dire « Jógleen » ?",
        "correctAnswer": "Stand up (all of you)",
        "options": [
          "Listen (all of you)",
          "Stand up (all of you)",
          "Well done (to one)",
          "Be quiet (all of you)"
        ],
        "correctAnswerFr": "Levez-vous",
        "optionsFr": [
          "Écoutez",
          "Levez-vous",
          "Bravo (à un seul)",
          "Taisez-vous"
        ],
        "explain": "\"Jógleen\" = Stand up (all of you).",
        "explainFr": "« Jógleen » = Levez-vous."
      },
      {
        "id": "wo-k3b7-m14",
        "type": "multiple-choice",
        "question": "You need something to write with. What do you ask for?",
        "questionFr": "Il te faut de quoi écrire. Que demandes-tu ?",
        "correctAnswer": "Kereyo",
        "options": [
          "Kereyo",
          "Bal",
          "Banaana",
          "Matt"
        ]
      },
      {
        "id": "wo-k3b7-m15",
        "type": "multiple-choice",
        "question": "What does \"Am naa ko\" mean?",
        "questionFr": "Que veut dire « Am naa ko » ?",
        "correctAnswer": "I have it",
        "options": [
          "I have it",
          "Do you have a pencil?",
          "I don't have (any)",
          "Lend me"
        ],
        "correctAnswerFr": "Je l'ai",
        "optionsFr": [
          "Je l'ai",
          "As-tu un crayon ?",
          "Je n'en ai pas",
          "Prête-moi"
        ],
        "explain": "\"Am naa ko\" = I have it.",
        "explainFr": "« Am naa ko » = Je l'ai."
      },
      {
        "id": "wo-k3b7-m16",
        "type": "multiple-choice",
        "question": "How do you say \"Well done (all of you)\" in Wolof?",
        "questionFr": "Comment dit-on « Bravo (à tous) » en wolof ?",
        "correctAnswer": "Def ngeen ko bu baax",
        "options": [
          "Def nga ko bu baax",
          "Noppileen",
          "Jógleen",
          "Def ngeen ko bu baax"
        ],
        "explain": "\"Def ngeen ko bu baax\" = you (all) did it well.",
        "explainFr": "« Def ngeen ko bu baax » = vous l'avez bien fait."
      },
      {
        "id": "wo-k3b7-m17",
        "type": "multiple-choice",
        "question": "How do you say \"I don't know\" in Wolof?",
        "questionFr": "Comment dit-on « Je ne sais pas » en wolof ?",
        "correctAnswer": "Xamuma",
        "options": [
          "Waxaat ko",
          "Am naa laaj",
          "Xamuma",
          "Dégguma"
        ],
        "explain": "\"Xam naa\" = I know; \"xamuma\" = I do not know (-uma at the end = I ... not).",
        "explainFr": "« Xam naa » = je sais ; « xamuma » = je ne sais pas (-uma à la fin = je ne ... pas)."
      },
      {
        "id": "wo-k3b7-m18",
        "type": "multiple-choice",
        "question": "What does \"Jàngal\" mean?",
        "questionFr": "Que veut dire « Jàngal » ?",
        "correctAnswer": "To teach",
        "options": [
          "Letter (of the alphabet)",
          "Pencil",
          "To write",
          "To teach"
        ],
        "correctAnswerFr": "Enseigner",
        "optionsFr": [
          "Lettre (de l'alphabet)",
          "Crayon",
          "Écrire",
          "Enseigner"
        ],
        "explain": "\"Jàngal\" = To teach.",
        "explainFr": "« Jàngal » = Enseigner."
      },
      {
        "id": "wo-k3b7-q20",
        "type": "multiple-choice",
        "question": "The teacher smiles: \"Jàng nga bu baax!\" What does he say?",
        "questionFr": "L'enseignant sourit : « Jàng nga bu baax ! » Que dit-il ?",
        "correctAnswer": "You learned well!",
        "options": [
          "You learned well!",
          "You are late!",
          "Go home!",
          "Be quiet!"
        ],
        "correctAnswerFr": "Tu as bien appris !",
        "optionsFr": [
          "Tu as bien appris !",
          "Tu es en retard !",
          "Rentre !",
          "Tais-toi !"
        ],
        "talk": {
          "who": "elder",
          "line": "Jàng nga bu baax!",
          "wave": true
        }
      }
    ]
  },
  {
    "id": "wo-k3c-1",
    "stageId": "wolof-stage-3",
    "stage": 3,
    "section": 3,
    "lessonNumber": 1,
    "type": "vocabulary",
    "title": "Fukk ak benn: numbers 8-15",
    "titleFr": "Fukk ak benn : les nombres 8-15",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k3c1-q1",
        "type": "multiple-choice",
        "question": "How is \"eleven\" made in Wolof?",
        "questionFr": "Comment se forme « onze » en wolof ?",
        "correctAnswer": "Ten and one: fukk ak benn",
        "options": [
          "Ten and one: fukk ak benn",
          "Two fives",
          "A new word",
          "Twenty minus nine"
        ],
        "correctAnswerFr": "Dix et un : fukk ak benn",
        "optionsFr": [
          "Dix et un : fukk ak benn",
          "Deux cinq",
          "Un mot nouveau",
          "Vingt moins neuf"
        ]
      },
      {
        "id": "wo-k3c1-q2",
        "type": "multiple-choice",
        "question": "What does \"Fukk ak benn\" mean?",
        "questionFr": "Que veut dire « Fukk ak benn » ?",
        "correctAnswer": "Eleven",
        "options": [
          "Eleven",
          "Thirteen",
          "Fifteen",
          "Twelve"
        ],
        "correctAnswerFr": "Onze",
        "optionsFr": [
          "Onze",
          "Treize",
          "Quinze",
          "Douze"
        ],
        "explain": "\"Fukk ak benn\" = ten and one: eleven.",
        "explainFr": "« Fukk ak benn » = dix et un : onze."
      },
      {
        "id": "wo-k3c1-q3",
        "type": "multiple-choice",
        "question": "What does \"Fukk ak ñaar\" mean?",
        "questionFr": "Que veut dire « Fukk ak ñaar » ?",
        "correctAnswer": "Twelve",
        "options": [
          "Twelve",
          "Eleven",
          "Eight",
          "Fourteen"
        ],
        "correctAnswerFr": "Douze",
        "optionsFr": [
          "Douze",
          "Onze",
          "Huit",
          "Quatorze"
        ],
        "explain": "\"Fukk ak ñaar\" = Twelve.",
        "explainFr": "« Fukk ak ñaar » = Douze."
      },
      {
        "id": "wo-k3c1-q4",
        "type": "multiple-choice",
        "question": "What does \"Fukk ak ñett\" mean?",
        "questionFr": "Que veut dire « Fukk ak ñett » ?",
        "correctAnswer": "Thirteen",
        "options": [
          "Fifteen",
          "Eleven",
          "Thirteen",
          "Fourteen"
        ],
        "correctAnswerFr": "Treize",
        "optionsFr": [
          "Quinze",
          "Onze",
          "Treize",
          "Quatorze"
        ],
        "explain": "\"Fukk ak ñett\" = Thirteen.",
        "explainFr": "« Fukk ak ñett » = Treize."
      },
      {
        "id": "wo-k3c1-q5",
        "type": "multiple-choice",
        "question": "Awa asks: \"May ma juróom ñetti banaana.\" Give the right number.",
        "questionFr": "Awa demande : « May ma juróom ñetti banaana. » Donne le bon nombre.",
        "correctAnswer": "8",
        "options": [
          "7",
          "8",
          "9",
          "10"
        ],
        "explain": "\"Juróom ñett\" = five and three: eight.",
        "explainFr": "« Juróom ñett » = cinq et trois : huit.",
        "act": {
          "scene": "food",
          "line": "May ma juróom ñetti banaana.",
          "npc": "woman",
          "count": "plantain"
        }
      },
      {
        "id": "wo-k3c1-q6",
        "type": "multiple-choice",
        "question": "What does \"Fukk ak ñeent\" mean?",
        "questionFr": "Que veut dire « Fukk ak ñeent » ?",
        "correctAnswer": "Fourteen",
        "options": [
          "Eight",
          "Thirteen",
          "Fourteen",
          "Eleven"
        ],
        "correctAnswerFr": "Quatorze",
        "optionsFr": [
          "Huit",
          "Treize",
          "Quatorze",
          "Onze"
        ],
        "explain": "\"Fukk ak ñeent\" = Fourteen.",
        "explainFr": "« Fukk ak ñeent » = Quatorze."
      },
      {
        "id": "wo-k3c1-q7",
        "type": "multiple-choice",
        "question": "What does \"Fukk ak juróom\" mean?",
        "questionFr": "Que veut dire « Fukk ak juróom » ?",
        "correctAnswer": "Fifteen",
        "options": [
          "Twelve",
          "Fifteen",
          "Thirteen",
          "Eleven"
        ],
        "correctAnswerFr": "Quinze",
        "optionsFr": [
          "Douze",
          "Quinze",
          "Treize",
          "Onze"
        ],
        "explain": "\"Fukk ak juróom\" = Fifteen.",
        "explainFr": "« Fukk ak juróom » = Quinze."
      },
      {
        "id": "wo-k3c1-q8",
        "type": "multiple-choice",
        "question": "What does \"Juróom ñett\" mean?",
        "questionFr": "Que veut dire « Juróom ñett » ?",
        "correctAnswer": "Eight",
        "options": [
          "Fifteen",
          "Thirteen",
          "Eight",
          "Twelve"
        ],
        "correctAnswerFr": "Huit",
        "optionsFr": [
          "Quinze",
          "Treize",
          "Huit",
          "Douze"
        ],
        "explain": "\"Juróom ñett\" = Eight.",
        "explainFr": "« Juróom ñett » = Huit."
      },
      {
        "id": "wo-k3c1-q9",
        "type": "multiple-choice",
        "question": "Maam Ndiaye asks: \"Juróom ñeenti banaana, su la neexee.\" Give the right number.",
        "questionFr": "Maam Ndiaye demande : « Juróom ñeenti banaana, su la neexee. » Donne le bon nombre.",
        "correctAnswer": "9",
        "options": [
          "7",
          "8",
          "9",
          "10"
        ],
        "explain": "\"Juróom ñeent\" = five and four: nine.",
        "explainFr": "« Juróom ñeent » = cinq et quatre : neuf.",
        "act": {
          "scene": "food",
          "line": "Juróom ñeenti banaana, su la neexee.",
          "npc": "elder",
          "count": "plantain"
        }
      },
      {
        "id": "wo-k3c1-q10",
        "type": "multiple-choice",
        "question": "How do you say \"Eleven\" in Wolof?",
        "questionFr": "Comment dit-on « Onze » en wolof ?",
        "correctAnswer": "Fukk ak benn",
        "options": [
          "Fukk ak ñaar",
          "Fukk ak ñett",
          "Fukk ak benn",
          "Fukk ak juróom"
        ],
        "explain": "\"Fukk ak benn\" = ten and one: eleven.",
        "explainFr": "« Fukk ak benn » = dix et un : onze."
      },
      {
        "id": "wo-k3c1-q11",
        "type": "type-answer",
        "question": "Type \"Eleven\" in Wolof",
        "questionFr": "Écris « Onze » en wolof",
        "correctAnswer": "Fukk ak benn",
        "explain": "\"Fukk ak benn\" = ten and one: eleven.",
        "explainFr": "« Fukk ak benn » = dix et un : onze."
      },
      {
        "id": "wo-k3c1-q12",
        "type": "multiple-choice",
        "question": "How do you say \"Fifteen\" in Wolof?",
        "questionFr": "Comment dit-on « Quinze » en wolof ?",
        "correctAnswer": "Fukk ak juróom",
        "options": [
          "Fukk ak ñaar",
          "Juróom ñett",
          "Fukk ak juróom",
          "Fukk ak ñett"
        ],
        "explain": "\"Fukk ak juróom\" = Fifteen.",
        "explainFr": "« Fukk ak juróom » = Quinze."
      },
      {
        "id": "wo-k3c1-q13",
        "type": "multiple-choice",
        "question": "What is \"fukk ak ñaar\"?",
        "questionFr": "Que vaut « fukk ak ñaar » ?",
        "correctAnswer": "12",
        "options": [
          "12",
          "2",
          "20",
          "11"
        ]
      },
      {
        "id": "wo-k3c1-q14",
        "type": "type-answer",
        "question": "Type \"Twelve\" in Wolof",
        "questionFr": "Écris « Douze » en wolof",
        "correctAnswer": "Fukk ak ñaar",
        "explain": "\"Fukk ak ñaar\" = Twelve.",
        "explainFr": "« Fukk ak ñaar » = Douze."
      },
      {
        "id": "wo-k3c1-q15",
        "type": "multiple-choice",
        "question": "How do you say \"Thirteen\" in Wolof?",
        "questionFr": "Comment dit-on « Treize » en wolof ?",
        "correctAnswer": "Fukk ak ñett",
        "options": [
          "Fukk ak ñett",
          "Juróom ñett",
          "Fukk ak ñaar",
          "Fukk ak ñeent"
        ],
        "explain": "\"Fukk ak ñett\" = Thirteen.",
        "explainFr": "« Fukk ak ñett » = Treize."
      },
      {
        "id": "wo-k3c1-q16",
        "type": "multiple-choice",
        "question": "How do you say \"Fourteen\" in Wolof?",
        "questionFr": "Comment dit-on « Quatorze » en wolof ?",
        "correctAnswer": "Fukk ak ñeent",
        "options": [
          "Juróom ñett",
          "Fukk ak ñaar",
          "Fukk ak benn",
          "Fukk ak ñeent"
        ],
        "explain": "\"Fukk ak ñeent\" = Fourteen.",
        "explainFr": "« Fukk ak ñeent » = Quatorze."
      },
      {
        "id": "wo-k3c1-q17",
        "type": "multiple-choice",
        "question": "Awa asks: \"Indil ma fukki ndab.\" Give the right number.",
        "questionFr": "Awa demande : « Indil ma fukki ndab. » Donne le bon nombre.",
        "correctAnswer": "10",
        "options": [
          "7",
          "8",
          "9",
          "10"
        ],
        "explain": "Ten plates: a big family!",
        "explainFr": "Dix assiettes : une grande famille !",
        "act": {
          "scene": "kitchen",
          "line": "Indil ma fukki ndab.",
          "npc": "woman",
          "count": "plate"
        }
      },
      {
        "id": "wo-k3c1-q18",
        "type": "multiple-choice",
        "question": "How do you say \"Eight\" in Wolof?",
        "questionFr": "Comment dit-on « Huit » en wolof ?",
        "correctAnswer": "Juróom ñett",
        "options": [
          "Juróom ñett",
          "Fukk ak ñett",
          "Fukk ak benn",
          "Fukk ak ñeent"
        ],
        "explain": "\"Juróom ñett\" = Eight.",
        "explainFr": "« Juróom ñett » = Huit."
      },
      {
        "id": "wo-k3c1-q19",
        "type": "multiple-choice",
        "question": "How do you say \"Twelve\" in Wolof?",
        "questionFr": "Comment dit-on « Douze » en wolof ?",
        "correctAnswer": "Fukk ak ñaar",
        "options": [
          "Fukk ak juróom",
          "Fukk ak ñeent",
          "Fukk ak ñaar",
          "Juróom ñett"
        ],
        "explain": "\"Fukk ak ñaar\" = Twelve.",
        "explainFr": "« Fukk ak ñaar » = Douze."
      },
      {
        "id": "wo-k3c1-q20",
        "type": "type-answer",
        "question": "Type \"Thirteen\" in Wolof",
        "questionFr": "Écris « Treize » en wolof",
        "correctAnswer": "Fukk ak ñett",
        "explain": "\"Fukk ak ñett\" = Thirteen.",
        "explainFr": "« Fukk ak ñett » = Treize."
      }
    ]
  },
  {
    "id": "wo-k3c-2",
    "stageId": "wolof-stage-3",
    "stage": 3,
    "section": 3,
    "lessonNumber": 2,
    "type": "vocabulary",
    "title": "Ñaar fukk: numbers to twenty",
    "titleFr": "Ñaar fukk : les nombres jusqu'à vingt",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k3c2-q1",
        "type": "multiple-choice",
        "question": "What does \"Fukk ak juróom benn\" mean?",
        "questionFr": "Que veut dire « Fukk ak juróom benn » ?",
        "correctAnswer": "Sixteen",
        "options": [
          "Nineteen",
          "Eighteen",
          "Twenty",
          "Sixteen"
        ],
        "correctAnswerFr": "Seize",
        "optionsFr": [
          "Dix-neuf",
          "Dix-huit",
          "Vingt",
          "Seize"
        ],
        "explain": "\"Fukk ak juróom benn\" = Sixteen.",
        "explainFr": "« Fukk ak juróom benn » = Seize."
      },
      {
        "id": "wo-k3c2-q2",
        "type": "multiple-choice",
        "question": "Which number is \"ñaar fukk\"?",
        "questionFr": "Quel nombre est « ñaar fukk » ?",
        "correctAnswer": "20",
        "options": [
          "20",
          "12",
          "2",
          "10"
        ]
      },
      {
        "id": "wo-k3c2-q3",
        "type": "multiple-choice",
        "question": "What does \"Fukk ak juróom ñaar\" mean?",
        "questionFr": "Que veut dire « Fukk ak juróom ñaar » ?",
        "correctAnswer": "Seventeen",
        "options": [
          "Twenty",
          "Nineteen",
          "Seventeen",
          "All of us"
        ],
        "correctAnswerFr": "Dix-sept",
        "optionsFr": [
          "Vingt",
          "Dix-neuf",
          "Dix-sept",
          "Nous tous"
        ],
        "explain": "\"Fukk ak juróom ñaar\" = Seventeen.",
        "explainFr": "« Fukk ak juróom ñaar » = Dix-sept."
      },
      {
        "id": "wo-k3c2-q4",
        "type": "multiple-choice",
        "question": "What does \"Fukk ak juróom ñett\" mean?",
        "questionFr": "Que veut dire « Fukk ak juróom ñett » ?",
        "correctAnswer": "Eighteen",
        "options": [
          "Eighteen",
          "Number",
          "Nineteen",
          "Twenty"
        ],
        "correctAnswerFr": "Dix-huit",
        "optionsFr": [
          "Dix-huit",
          "Nombre",
          "Dix-neuf",
          "Vingt"
        ],
        "explain": "\"Fukk ak juróom ñett\" = Eighteen.",
        "explainFr": "« Fukk ak juróom ñett » = Dix-huit."
      },
      {
        "id": "wo-k3c2-q5",
        "type": "multiple-choice",
        "question": "What does \"Fukk ak juróom ñeent\" mean?",
        "questionFr": "Que veut dire « Fukk ak juróom ñeent » ?",
        "correctAnswer": "Nineteen",
        "options": [
          "Nineteen",
          "All of us",
          "Twenty",
          "Eighteen"
        ],
        "correctAnswerFr": "Dix-neuf",
        "optionsFr": [
          "Dix-neuf",
          "Nous tous",
          "Vingt",
          "Dix-huit"
        ],
        "explain": "\"Fukk ak juróom ñeent\" = Nineteen.",
        "explainFr": "« Fukk ak juróom ñeent » = Dix-neuf."
      },
      {
        "id": "wo-k3c2-q6",
        "type": "multiple-choice",
        "question": "Count on: fukk ak juróom, fukk ak juróom benn, ...?",
        "questionFr": "Continue : fukk ak juróom, fukk ak juróom benn, ... ?",
        "correctAnswer": "Fukk ak juróom ñaar",
        "options": [
          "Fukk ak juróom ñaar",
          "Fukk ak ñeent",
          "Ñaar fukk",
          "Fukk ak benn"
        ]
      },
      {
        "id": "wo-k3c2-q7",
        "type": "multiple-choice",
        "question": "What does \"Ñaar fukk\" mean?",
        "questionFr": "Que veut dire « Ñaar fukk » ?",
        "correctAnswer": "Twenty",
        "options": [
          "Nineteen",
          "Seventeen",
          "Twenty",
          "Number"
        ],
        "correctAnswerFr": "Vingt",
        "optionsFr": [
          "Dix-neuf",
          "Dix-sept",
          "Vingt",
          "Nombre"
        ],
        "explain": "\"Ñaar fukk\" = two tens: twenty.",
        "explainFr": "« Ñaar fukk » = deux dizaines : vingt."
      },
      {
        "id": "wo-k3c2-q8",
        "type": "multiple-choice",
        "question": "What does \"Ñun ñépp\" mean?",
        "questionFr": "Que veut dire « Ñun ñépp » ?",
        "correctAnswer": "All of us",
        "options": [
          "All of us",
          "Eighteen",
          "Seventeen",
          "Twenty"
        ],
        "correctAnswerFr": "Nous tous",
        "optionsFr": [
          "Nous tous",
          "Dix-huit",
          "Dix-sept",
          "Vingt"
        ],
        "explain": "\"Ñun ñépp\" = All of us.",
        "explainFr": "« Ñun ñépp » = Nous tous."
      },
      {
        "id": "wo-k3c2-q9",
        "type": "multiple-choice",
        "question": "What does \"Limu\" mean?",
        "questionFr": "Que veut dire « Limu » ?",
        "correctAnswer": "Number",
        "options": [
          "Seventeen",
          "Number",
          "Eighteen",
          "Sixteen"
        ],
        "correctAnswerFr": "Nombre",
        "optionsFr": [
          "Dix-sept",
          "Nombre",
          "Dix-huit",
          "Seize"
        ],
        "explain": "\"Limu\" = Number.",
        "explainFr": "« Limu » = Nombre."
      },
      {
        "id": "wo-k3c2-q10",
        "type": "multiple-choice",
        "question": "Awa has 19 oranges. How does she say 19?",
        "questionFr": "Awa a 19 oranges. Comment dit-elle 19 ?",
        "correctAnswer": "Fukk ak juróom ñeent",
        "options": [
          "Fukk ak juróom ñeent",
          "Fukk ak juróom ñett",
          "Juróom ñeent",
          "Ñaar fukk"
        ]
      },
      {
        "id": "wo-k3c2-q11",
        "type": "multiple-choice",
        "question": "How do you say \"Twenty\" in Wolof?",
        "questionFr": "Comment dit-on « Vingt » en wolof ?",
        "correctAnswer": "Ñaar fukk",
        "options": [
          "Fukk ak juróom ñett",
          "Fukk ak juróom benn",
          "Limu",
          "Ñaar fukk"
        ],
        "explain": "\"Ñaar fukk\" = two tens: twenty.",
        "explainFr": "« Ñaar fukk » = deux dizaines : vingt."
      },
      {
        "id": "wo-k3c2-q12",
        "type": "multiple-choice",
        "question": "How do you say \"Nineteen\" in Wolof?",
        "questionFr": "Comment dit-on « Dix-neuf » en wolof ?",
        "correctAnswer": "Fukk ak juróom ñeent",
        "options": [
          "Fukk ak juróom ñett",
          "Ñun ñépp",
          "Limu",
          "Fukk ak juróom ñeent"
        ],
        "explain": "\"Fukk ak juróom ñeent\" = Nineteen.",
        "explainFr": "« Fukk ak juróom ñeent » = Dix-neuf."
      },
      {
        "id": "wo-k3c2-q13",
        "type": "multiple-choice",
        "question": "How do you say \"Eighteen\" in Wolof?",
        "questionFr": "Comment dit-on « Dix-huit » en wolof ?",
        "correctAnswer": "Fukk ak juróom ñett",
        "options": [
          "Ñun ñépp",
          "Fukk ak juróom benn",
          "Ñaar fukk",
          "Fukk ak juróom ñett"
        ],
        "explain": "\"Fukk ak juróom ñett\" = Eighteen.",
        "explainFr": "« Fukk ak juróom ñett » = Dix-huit."
      },
      {
        "id": "wo-k3c2-q14",
        "type": "multiple-choice",
        "question": "Moodu counts 20 mangoes on the tree. How does he say 20?",
        "questionFr": "Moodu compte 20 mangues sur l'arbre. Comment dit-il 20 ?",
        "correctAnswer": "Ñaar fukk",
        "options": [
          "Ñaar fukk",
          "Fukk ak ñaar",
          "Ñaar",
          "Fukk"
        ]
      },
      {
        "id": "wo-k3c2-q15",
        "type": "multiple-choice",
        "question": "How do you say \"Seventeen\" in Wolof?",
        "questionFr": "Comment dit-on « Dix-sept » en wolof ?",
        "correctAnswer": "Fukk ak juróom ñaar",
        "options": [
          "Fukk ak juróom ñaar",
          "Fukk ak juróom ñett",
          "Limu",
          "Fukk ak juróom benn"
        ],
        "explain": "\"Fukk ak juróom ñaar\" = Seventeen.",
        "explainFr": "« Fukk ak juróom ñaar » = Dix-sept."
      },
      {
        "id": "wo-k3c2-q16",
        "type": "multiple-choice",
        "question": "How do you say \"Sixteen\" in Wolof?",
        "questionFr": "Comment dit-on « Seize » en wolof ?",
        "correctAnswer": "Fukk ak juróom benn",
        "options": [
          "Ñaar fukk",
          "Fukk ak juróom benn",
          "Ñun ñépp",
          "Fukk ak juróom ñett"
        ],
        "explain": "\"Fukk ak juróom benn\" = Sixteen.",
        "explainFr": "« Fukk ak juróom benn » = Seize."
      },
      {
        "id": "wo-k3c2-q17",
        "type": "multiple-choice",
        "question": "How do you say \"Number\" in Wolof?",
        "questionFr": "Comment dit-on « Nombre » en wolof ?",
        "correctAnswer": "Limu",
        "options": [
          "Fukk ak juróom ñaar",
          "Fukk ak juróom ñeent",
          "Ñun ñépp",
          "Limu"
        ],
        "explain": "\"Limu\" = Number.",
        "explainFr": "« Limu » = Nombre."
      },
      {
        "id": "wo-k3c2-q18",
        "type": "multiple-choice",
        "question": "\"Ñun ñépp, ñaar fukk lanu.\" How many are you?",
        "questionFr": "« Ñun ñépp, ñaar fukk lanu. » Combien êtes-vous ?",
        "correctAnswer": "20",
        "options": [
          "20",
          "12",
          "10",
          "2"
        ],
        "explain": "\"Ñun ñépp\" = all of us, \"... lanu\" = we are ....",
        "explainFr": "« Ñun ñépp » = nous tous, « ... lanu » = nous sommes ...."
      },
      {
        "id": "wo-k3c2-q19",
        "type": "type-answer",
        "question": "Type \"Twenty\" in Wolof",
        "questionFr": "Écris « Vingt » en wolof",
        "correctAnswer": "Ñaar fukk",
        "explain": "\"Ñaar fukk\" = two tens: twenty.",
        "explainFr": "« Ñaar fukk » = deux dizaines : vingt."
      },
      {
        "id": "wo-k3c2-q20",
        "type": "multiple-choice",
        "question": "How do you say \"All of us\" in Wolof?",
        "questionFr": "Comment dit-on « Nous tous » en wolof ?",
        "correctAnswer": "Ñun ñépp",
        "options": [
          "Fukk ak juróom ñett",
          "Ñun ñépp",
          "Fukk ak juróom ñeent",
          "Fukk ak juróom ñaar"
        ],
        "explain": "\"Ñun ñépp\" = All of us.",
        "explainFr": "« Ñun ñépp » = Nous tous."
      }
    ]
  },
  {
    "id": "wo-k3c-3",
    "stageId": "wolof-stage-3",
    "stage": 3,
    "section": 3,
    "lessonNumber": 3,
    "type": "vocabulary",
    "title": "Ñaata at nga am? How old are you?",
    "titleFr": "Ñaata at nga am ? Quel âge as-tu ?",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k3c3-q1",
        "type": "multiple-choice",
        "question": "Moodu: \"Ñaata at nga am?\" What does he ask?",
        "questionFr": "Moodu : « Ñaata at nga am ? » Que demande-t-il ?",
        "correctAnswer": "How old are you?",
        "options": [
          "How old are you?",
          "What is your name?",
          "Where do you live?",
          "How much is it?"
        ],
        "correctAnswerFr": "Quel âge as-tu ?",
        "optionsFr": [
          "Quel âge as-tu ?",
          "Comment tu t'appelles ?",
          "Où habites-tu ?",
          "Combien ça coûte ?"
        ],
        "talk": {
          "who": "ugo",
          "line": "Ñaata at nga am?",
          "reply": "Am naa fukk ak ñaari at!"
        }
      },
      {
        "id": "wo-k3c3-q2",
        "type": "multiple-choice",
        "question": "What does \"Ñaata at nga am?\" mean?",
        "questionFr": "Que veut dire « Ñaata at nga am? » ?",
        "correctAnswer": "How old are you?",
        "options": [
          "Young, small",
          "Year, years",
          "The older one",
          "How old are you?"
        ],
        "correctAnswerFr": "Quel âge as-tu ?",
        "optionsFr": [
          "Jeune, petit",
          "Année, ans",
          "L'aîné",
          "Quel âge as-tu ?"
        ],
        "explain": "\"Ñaata at nga am?\" = how many years do you have?",
        "explainFr": "« Ñaata at nga am ? » = combien d'années as-tu ?"
      },
      {
        "id": "wo-k3c3-q3",
        "type": "multiple-choice",
        "question": "What does \"Am naa ... at\" mean?",
        "questionFr": "Que veut dire « Am naa ... at » ?",
        "correctAnswer": "I am ... years old",
        "options": [
          "How old are you?",
          "Year, years",
          "The younger one (sibling)",
          "I am ... years old"
        ],
        "correctAnswerFr": "J'ai ... ans",
        "optionsFr": [
          "Quel âge as-tu ?",
          "Année, ans",
          "Le cadet",
          "J'ai ... ans"
        ],
        "explain": "\"Am naa fukki at\" = I am ten. The number comes before at: fukk ak ñaari at = 12 years.",
        "explainFr": "« Am naa fukki at » = j'ai dix ans. Le nombre vient avant at : fukk ak ñaari at = 12 ans."
      },
      {
        "id": "wo-k3c3-q4",
        "type": "multiple-choice",
        "question": "What does \"At\" mean?",
        "questionFr": "Que veut dire « At » ?",
        "correctAnswer": "Year, years",
        "options": [
          "How old are you?",
          "I am ... years old",
          "Year, years",
          "Young, small"
        ],
        "correctAnswerFr": "Année, ans",
        "optionsFr": [
          "Quel âge as-tu ?",
          "J'ai ... ans",
          "Année, ans",
          "Jeune, petit"
        ],
        "explain": "\"At\" = Year, years.",
        "explainFr": "« At » = Année, ans."
      },
      {
        "id": "wo-k3c3-q5",
        "type": "multiple-choice",
        "question": "Moodu: \"Am naa fukk ak ñaari at.\" How old is he?",
        "questionFr": "Moodu : « Am naa fukk ak ñaari at. » Quel âge a-t-il ?",
        "correctAnswer": "12",
        "options": [
          "12",
          "2",
          "20",
          "11"
        ]
      },
      {
        "id": "wo-k3c3-q6",
        "type": "multiple-choice",
        "question": "What does \"Mag\" mean?",
        "questionFr": "Que veut dire « Mag » ?",
        "correctAnswer": "The older one",
        "options": [
          "I am ... years old",
          "How old are you?",
          "Year, years",
          "The older one"
        ],
        "correctAnswerFr": "L'aîné",
        "optionsFr": [
          "J'ai ... ans",
          "Quel âge as-tu ?",
          "Année, ans",
          "L'aîné"
        ],
        "explain": "\"Mag\" = The older one.",
        "explainFr": "« Mag » = L'aîné."
      },
      {
        "id": "wo-k3c3-q7",
        "type": "multiple-choice",
        "question": "What does \"Rakk\" mean?",
        "questionFr": "Que veut dire « Rakk » ?",
        "correctAnswer": "The younger one (sibling)",
        "options": [
          "The younger one (sibling)",
          "Year, years",
          "I am ... years old",
          "Young, small"
        ],
        "correctAnswerFr": "Le cadet",
        "optionsFr": [
          "Le cadet",
          "Année, ans",
          "J'ai ... ans",
          "Jeune, petit"
        ],
        "explain": "\"Rakk\" = The younger one (sibling).",
        "explainFr": "« Rakk » = Le cadet."
      },
      {
        "id": "wo-k3c3-q8",
        "type": "multiple-choice",
        "question": "What does \"Ndaw\" mean?",
        "questionFr": "Que veut dire « Ndaw » ?",
        "correctAnswer": "Young, small",
        "options": [
          "How old are you?",
          "Year, years",
          "Young, small",
          "The older one"
        ],
        "correctAnswerFr": "Jeune, petit",
        "optionsFr": [
          "Quel âge as-tu ?",
          "Année, ans",
          "Jeune, petit",
          "L'aîné"
        ],
        "explain": "\"Ndaw\" = Young, small.",
        "explainFr": "« Ndaw » = Jeune, petit."
      },
      {
        "id": "wo-k3c3-q9",
        "type": "type-answer",
        "question": "Say you are ten years old.",
        "questionFr": "Dis que tu as dix ans.",
        "correctAnswer": "Am naa fukki at"
      },
      {
        "id": "wo-k3c3-q10",
        "type": "multiple-choice",
        "question": "How do you say \"Young, small\" in Wolof?",
        "questionFr": "Comment dit-on « Jeune, petit » en wolof ?",
        "correctAnswer": "Ndaw",
        "options": [
          "Ndaw",
          "Rakk",
          "Ñaata at nga am?",
          "At"
        ],
        "explain": "\"Ndaw\" = Young, small.",
        "explainFr": "« Ndaw » = Jeune, petit."
      },
      {
        "id": "wo-k3c3-q11",
        "type": "type-answer",
        "question": "Type \"The older one\" in Wolof",
        "questionFr": "Écris « L'aîné » en wolof",
        "correctAnswer": "Mag",
        "explain": "\"Mag\" = The older one.",
        "explainFr": "« Mag » = L'aîné."
      },
      {
        "id": "wo-k3c3-q12",
        "type": "multiple-choice",
        "question": "How do you say \"How old are you?\" in Wolof?",
        "questionFr": "Comment dit-on « Quel âge as-tu ? » en wolof ?",
        "correctAnswer": "Ñaata at nga am?",
        "options": [
          "Am naa ... at",
          "Ndaw",
          "Mag",
          "Ñaata at nga am?"
        ],
        "explain": "\"Ñaata at nga am?\" = how many years do you have?",
        "explainFr": "« Ñaata at nga am ? » = combien d'années as-tu ?"
      },
      {
        "id": "wo-k3c3-q13",
        "type": "multiple-choice",
        "question": "Awa is 14, Moodu 12. Who is the \"mag\"?",
        "questionFr": "Awa a 14 ans, Moodu 12. Qui est le « mag » ?",
        "correctAnswer": "Awa",
        "options": [
          "Awa",
          "Moodu",
          "Both",
          "Nobody"
        ],
        "correctAnswerFr": "Awa",
        "optionsFr": [
          "Awa",
          "Moodu",
          "Les deux",
          "Personne"
        ],
        "explain": "\"Mag\" = the older one: Awa. Moodu is her \"rakk\", the younger one.",
        "explainFr": "« Mag » = l'aînée : Awa. Moodu est son « rakk », le cadet."
      },
      {
        "id": "wo-k3c3-q14",
        "type": "multiple-choice",
        "question": "How do you say \"Year, years\" in Wolof?",
        "questionFr": "Comment dit-on « Année, ans » en wolof ?",
        "correctAnswer": "At",
        "options": [
          "Ñaata at nga am?",
          "At",
          "Am naa ... at",
          "Mag"
        ],
        "explain": "\"At\" = Year, years.",
        "explainFr": "« At » = Année, ans."
      },
      {
        "id": "wo-k3c3-q15",
        "type": "type-answer",
        "question": "Type \"The younger one (sibling)\" in Wolof",
        "questionFr": "Écris « Le cadet » en wolof",
        "correctAnswer": "Rakk",
        "explain": "\"Rakk\" = The younger one (sibling).",
        "explainFr": "« Rakk » = Le cadet."
      },
      {
        "id": "wo-k3c3-q16",
        "type": "type-answer",
        "question": "Type \"Year, years\" in Wolof",
        "questionFr": "Écris « Année, ans » en wolof",
        "correctAnswer": "At",
        "explain": "\"At\" = Year, years.",
        "explainFr": "« At » = Année, ans."
      },
      {
        "id": "wo-k3c3-q17",
        "type": "multiple-choice",
        "question": "Maam Ndiaye: \"Am naa juróom ñaar fukki at.\" Is he young?",
        "questionFr": "Maam Ndiaye : « Am naa juróom ñaar fukki at. » Est-il jeune ?",
        "correctAnswer": "No, he is 70",
        "options": [
          "No, he is 70",
          "Yes, he is 7",
          "Yes, he is 17",
          "No, he is 20"
        ],
        "correctAnswerFr": "Non, il a 70 ans",
        "optionsFr": [
          "Non, il a 70 ans",
          "Oui, il a 7 ans",
          "Oui, il a 17 ans",
          "Non, il a 20 ans"
        ],
        "explain": "\"Juróom ñaar fukk\" = (five and two) tens: seventy.",
        "explainFr": "« Juróom ñaar fukk » = (cinq et deux) dizaines : soixante-dix."
      },
      {
        "id": "wo-k3c3-q18",
        "type": "multiple-choice",
        "question": "How do you say \"The older one\" in Wolof?",
        "questionFr": "Comment dit-on « L'aîné » en wolof ?",
        "correctAnswer": "Mag",
        "options": [
          "Ñaata at nga am?",
          "Am naa ... at",
          "Mag",
          "Ndaw"
        ],
        "explain": "\"Mag\" = The older one.",
        "explainFr": "« Mag » = L'aîné."
      },
      {
        "id": "wo-k3c3-q19",
        "type": "multiple-choice",
        "question": "How do you say \"The younger one (sibling)\" in Wolof?",
        "questionFr": "Comment dit-on « Le cadet » en wolof ?",
        "correctAnswer": "Rakk",
        "options": [
          "Ñaata at nga am?",
          "Ndaw",
          "Am naa ... at",
          "Rakk"
        ],
        "explain": "\"Rakk\" = The younger one (sibling).",
        "explainFr": "« Rakk » = Le cadet."
      },
      {
        "id": "wo-k3c3-q20",
        "type": "multiple-choice",
        "question": "How do you say \"I am ... years old\" in Wolof?",
        "questionFr": "Comment dit-on « J'ai ... ans » en wolof ?",
        "correctAnswer": "Am naa ... at",
        "options": [
          "Ñaata at nga am?",
          "Rakk",
          "Am naa ... at",
          "Mag"
        ],
        "explain": "\"Am naa fukki at\" = I am ten. The number comes before at: fukk ak ñaari at = 12 years.",
        "explainFr": "« Am naa fukki at » = j'ai dix ans. Le nombre vient avant at : fukk ak ñaari at = 12 ans."
      }
    ]
  },
  {
    "id": "wo-k3c-4",
    "stageId": "wolof-stage-3",
    "stage": 3,
    "section": 3,
    "lessonNumber": 4,
    "type": "vocabulary",
    "title": "Bésu juddu: birthdays",
    "titleFr": "Bésu juddu : les anniversaires",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k3c4-q1",
        "type": "multiple-choice",
        "question": "Awa: \"Tey mooy sama bésu juddu!\" What do you say?",
        "questionFr": "Awa : « Tey mooy sama bésu juddu ! » Que dis-tu ?",
        "correctAnswer": "Yàlla na nga gudd fan!",
        "options": [
          "Yàlla na nga gudd fan!",
          "Ba beneen yoon!",
          "Baal ma!",
          "Noppileen!"
        ],
        "talk": {
          "who": "ada",
          "line": "Tey mooy sama bésu juddu!",
          "wave": true,
          "reply": "Jërëjëf!"
        }
      },
      {
        "id": "wo-k3c4-q2",
        "type": "multiple-choice",
        "question": "What does \"Bésu juddu\" mean?",
        "questionFr": "Que veut dire « Bésu juddu » ?",
        "correctAnswer": "Birthday",
        "options": [
          "Gift",
          "May you live long",
          "Birthday",
          "Today is my birthday"
        ],
        "correctAnswerFr": "Anniversaire",
        "optionsFr": [
          "Cadeau",
          "Longue vie à toi",
          "Anniversaire",
          "Aujourd'hui c'est mon anniversaire"
        ],
        "explain": "\"Bés\" = day, \"juddu\" = be born: the day of being born.",
        "explainFr": "« Bés » = jour, « juddu » = naître : le jour de la naissance."
      },
      {
        "id": "wo-k3c4-q3",
        "type": "multiple-choice",
        "question": "What does \"Yàlla na nga gudd fan\" mean?",
        "questionFr": "Que veut dire « Yàlla na nga gudd fan » ?",
        "correctAnswer": "May you live long",
        "options": [
          "May you live long",
          "Today is my birthday",
          "Joy",
          "God bless you"
        ],
        "correctAnswerFr": "Longue vie à toi",
        "optionsFr": [
          "Longue vie à toi",
          "Aujourd'hui c'est mon anniversaire",
          "Joie",
          "Que Dieu te bénisse"
        ],
        "explain": "\"Gudd fan\" = long days: the blessing for a birthday or a new year.",
        "explainFr": "« Gudd fan » = de longs jours : la bénédiction pour un anniversaire ou un nouvel an."
      },
      {
        "id": "wo-k3c4-q4",
        "type": "multiple-choice",
        "question": "What does \"Yàlla na la Yàlla barkeel\" mean?",
        "questionFr": "Que veut dire « Yàlla na la Yàlla barkeel » ?",
        "correctAnswer": "God bless you",
        "options": [
          "God bless you",
          "Gift",
          "Joy",
          "Today is my birthday"
        ],
        "correctAnswerFr": "Que Dieu te bénisse",
        "optionsFr": [
          "Que Dieu te bénisse",
          "Cadeau",
          "Joie",
          "Aujourd'hui c'est mon anniversaire"
        ],
        "explain": "\"Yàlla na la Yàlla barkeel\" = God bless you.",
        "explainFr": "« Yàlla na la Yàlla barkeel » = Que Dieu te bénisse."
      },
      {
        "id": "wo-k3c4-q5",
        "type": "multiple-choice",
        "question": "You give Awa a present. What is it called?",
        "questionFr": "Tu offres un cadeau à Awa. Comment ça se dit ?",
        "correctAnswer": "Maye",
        "options": [
          "Maye",
          "Mbég",
          "At",
          "Limu"
        ]
      },
      {
        "id": "wo-k3c4-q6",
        "type": "multiple-choice",
        "question": "What does \"Maye\" mean?",
        "questionFr": "Que veut dire « Maye » ?",
        "correctAnswer": "Gift",
        "options": [
          "God bless you",
          "Birthday",
          "Today is my birthday",
          "Gift"
        ],
        "correctAnswerFr": "Cadeau",
        "optionsFr": [
          "Que Dieu te bénisse",
          "Anniversaire",
          "Aujourd'hui c'est mon anniversaire",
          "Cadeau"
        ],
        "explain": "\"Maye\" = a gift: from may = give.",
        "explainFr": "« Maye » = cadeau : de may = donner."
      },
      {
        "id": "wo-k3c4-q7",
        "type": "multiple-choice",
        "question": "What does \"Mbég\" mean?",
        "questionFr": "Que veut dire « Mbég » ?",
        "correctAnswer": "Joy",
        "options": [
          "God bless you",
          "Birthday",
          "Joy",
          "Gift"
        ],
        "correctAnswerFr": "Joie",
        "optionsFr": [
          "Que Dieu te bénisse",
          "Anniversaire",
          "Joie",
          "Cadeau"
        ],
        "explain": "\"Mbég\" = Joy.",
        "explainFr": "« Mbég » = Joie."
      },
      {
        "id": "wo-k3c4-q8",
        "type": "multiple-choice",
        "question": "What does \"Tey mooy sama bésu juddu\" mean?",
        "questionFr": "Que veut dire « Tey mooy sama bésu juddu » ?",
        "correctAnswer": "Today is my birthday",
        "options": [
          "God bless you",
          "Birthday",
          "Today is my birthday",
          "Gift"
        ],
        "correctAnswerFr": "Aujourd'hui c'est mon anniversaire",
        "optionsFr": [
          "Que Dieu te bénisse",
          "Anniversaire",
          "Aujourd'hui c'est mon anniversaire",
          "Cadeau"
        ],
        "explain": "\"Tey mooy sama bésu juddu\" = Today is my birthday.",
        "explainFr": "« Tey mooy sama bésu juddu » = Aujourd'hui c'est mon anniversaire."
      },
      {
        "id": "wo-k3c4-q9",
        "type": "multiple-choice",
        "question": "Awa is 13 today. How does she say it?",
        "questionFr": "Awa a 13 ans aujourd'hui. Comment le dit-elle ?",
        "correctAnswer": "Am naa fukk ak ñetti at",
        "options": [
          "Am naa fukk ak ñetti at",
          "Am naa ñetti at",
          "Am naa fanweeri at",
          "Am naa fukki at"
        ]
      },
      {
        "id": "wo-k3c4-q10",
        "type": "type-answer",
        "question": "Type \"Joy\" in Wolof",
        "questionFr": "Écris « Joie » en wolof",
        "correctAnswer": "Mbég",
        "explain": "\"Mbég\" = Joy.",
        "explainFr": "« Mbég » = Joie."
      },
      {
        "id": "wo-k3c4-q11",
        "type": "multiple-choice",
        "question": "How do you say \"Today is my birthday\" in Wolof?",
        "questionFr": "Comment dit-on « Aujourd'hui c'est mon anniversaire » en wolof ?",
        "correctAnswer": "Tey mooy sama bésu juddu",
        "options": [
          "Tey mooy sama bésu juddu",
          "Mbég",
          "Bésu juddu",
          "Maye"
        ],
        "explain": "\"Tey mooy sama bésu juddu\" = Today is my birthday.",
        "explainFr": "« Tey mooy sama bésu juddu » = Aujourd'hui c'est mon anniversaire."
      },
      {
        "id": "wo-k3c4-q12",
        "type": "multiple-choice",
        "question": "How do you say \"Birthday\" in Wolof?",
        "questionFr": "Comment dit-on « Anniversaire » en wolof ?",
        "correctAnswer": "Bésu juddu",
        "options": [
          "Yàlla na nga gudd fan",
          "Tey mooy sama bésu juddu",
          "Yàlla na la Yàlla barkeel",
          "Bésu juddu"
        ],
        "explain": "\"Bés\" = day, \"juddu\" = be born: the day of being born.",
        "explainFr": "« Bés » = jour, « juddu » = naître : le jour de la naissance."
      },
      {
        "id": "wo-k3c4-q13",
        "type": "multiple-choice",
        "question": "Do what Awa asks: \"Indil ñam wi, mbég la!\"",
        "questionFr": "Fais ce que demande Awa : « Indil ñam wi, mbég la! »",
        "correctAnswer": "Bring the food",
        "options": [
          "Bring the firewood",
          "Bring the pepper",
          "Bring the plates",
          "Bring the food"
        ],
        "correctAnswerFr": "Apporte la nourriture",
        "optionsFr": [
          "Apporte le bois",
          "Apporte le piment",
          "Apporte les assiettes",
          "Apporte la nourriture"
        ],
        "explain": "A birthday meal: bring the food (\"mbég la\" = it is a joy).",
        "explainFr": "Un repas d'anniversaire : apporte le repas (« mbég la » = c'est la joie).",
        "act": {
          "scene": "kitchen",
          "line": "Indil ñam wi, mbég la!",
          "npc": "woman"
        }
      },
      {
        "id": "wo-k3c4-q14",
        "type": "type-answer",
        "question": "Type \"Birthday\" in Wolof",
        "questionFr": "Écris « Anniversaire » en wolof",
        "correctAnswer": "Bésu juddu",
        "explain": "\"Bés\" = day, \"juddu\" = be born: the day of being born.",
        "explainFr": "« Bés » = jour, « juddu » = naître : le jour de la naissance."
      },
      {
        "id": "wo-k3c4-q15",
        "type": "multiple-choice",
        "question": "How do you say \"God bless you\" in Wolof?",
        "questionFr": "Comment dit-on « Que Dieu te bénisse » en wolof ?",
        "correctAnswer": "Yàlla na la Yàlla barkeel",
        "options": [
          "Yàlla na nga gudd fan",
          "Mbég",
          "Tey mooy sama bésu juddu",
          "Yàlla na la Yàlla barkeel"
        ],
        "explain": "\"Yàlla na la Yàlla barkeel\" = God bless you.",
        "explainFr": "« Yàlla na la Yàlla barkeel » = Que Dieu te bénisse."
      },
      {
        "id": "wo-k3c4-q16",
        "type": "multiple-choice",
        "question": "How do you say \"Joy\" in Wolof?",
        "questionFr": "Comment dit-on « Joie » en wolof ?",
        "correctAnswer": "Mbég",
        "options": [
          "Mbég",
          "Tey mooy sama bésu juddu",
          "Bésu juddu",
          "Yàlla na la Yàlla barkeel"
        ],
        "explain": "\"Mbég\" = Joy.",
        "explainFr": "« Mbég » = Joie."
      },
      {
        "id": "wo-k3c4-q17",
        "type": "type-answer",
        "question": "Wish Awa a long life for her birthday.",
        "questionFr": "Souhaite longue vie à Awa pour son anniversaire.",
        "correctAnswer": "Yàlla na nga gudd fan"
      },
      {
        "id": "wo-k3c4-q18",
        "type": "type-answer",
        "question": "Type \"Gift\" in Wolof",
        "questionFr": "Écris « Cadeau » en wolof",
        "correctAnswer": "Maye",
        "explain": "\"Maye\" = a gift: from may = give.",
        "explainFr": "« Maye » = cadeau : de may = donner."
      },
      {
        "id": "wo-k3c4-q19",
        "type": "multiple-choice",
        "question": "How do you say \"Gift\" in Wolof?",
        "questionFr": "Comment dit-on « Cadeau » en wolof ?",
        "correctAnswer": "Maye",
        "options": [
          "Mbég",
          "Yàlla na la Yàlla barkeel",
          "Yàlla na nga gudd fan",
          "Maye"
        ],
        "explain": "\"Maye\" = a gift: from may = give.",
        "explainFr": "« Maye » = cadeau : de may = donner."
      },
      {
        "id": "wo-k3c4-q20",
        "type": "multiple-choice",
        "question": "How do you say \"May you live long\" in Wolof?",
        "questionFr": "Comment dit-on « Longue vie à toi » en wolof ?",
        "correctAnswer": "Yàlla na nga gudd fan",
        "options": [
          "Maye",
          "Tey mooy sama bésu juddu",
          "Yàlla na nga gudd fan",
          "Mbég"
        ],
        "explain": "\"Gudd fan\" = long days: the blessing for a birthday or a new year.",
        "explainFr": "« Gudd fan » = de longs jours : la bénédiction pour un anniversaire ou un nouvel an."
      }
    ]
  },
  {
    "id": "wo-k3c-5",
    "stageId": "wolof-stage-3",
    "stage": 3,
    "section": 3,
    "lessonNumber": 5,
    "type": "vocabulary",
    "title": "Revision: the numbers chest",
    "titleFr": "Révision : le coffre des nombres",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k3c5-q1",
        "type": "multiple-choice",
        "question": "How do you say \"How old are you?\" in Wolof?",
        "questionFr": "Comment dit-on « Quel âge as-tu ? » en wolof ?",
        "correctAnswer": "Ñaata at nga am?",
        "options": [
          "Am naa ... at",
          "Ndaw",
          "Mag",
          "Ñaata at nga am?"
        ],
        "explain": "\"Ñaata at nga am?\" = how many years do you have?",
        "explainFr": "« Ñaata at nga am ? » = combien d'années as-tu ?"
      },
      {
        "id": "wo-k3c5-q2",
        "type": "multiple-choice",
        "question": "How do you say \"Today is my birthday\" in Wolof?",
        "questionFr": "Comment dit-on « Aujourd'hui c'est mon anniversaire » en wolof ?",
        "correctAnswer": "Tey mooy sama bésu juddu",
        "options": [
          "Tey mooy sama bésu juddu",
          "Mbég",
          "Bésu juddu",
          "Maye"
        ],
        "explain": "\"Tey mooy sama bésu juddu\" = Today is my birthday.",
        "explainFr": "« Tey mooy sama bésu juddu » = Aujourd'hui c'est mon anniversaire."
      },
      {
        "id": "wo-k3c5-q3",
        "type": "multiple-choice",
        "question": "What does \"Fukk ak ñeent\" mean?",
        "questionFr": "Que veut dire « Fukk ak ñeent » ?",
        "correctAnswer": "Fourteen",
        "options": [
          "Eight",
          "Thirteen",
          "Fourteen",
          "Eleven"
        ],
        "correctAnswerFr": "Quatorze",
        "optionsFr": [
          "Huit",
          "Treize",
          "Quatorze",
          "Onze"
        ],
        "explain": "\"Fukk ak ñeent\" = Fourteen.",
        "explainFr": "« Fukk ak ñeent » = Quatorze."
      },
      {
        "id": "wo-k3c5-q4",
        "type": "multiple-choice",
        "question": "How do you say \"God bless you\" in Wolof?",
        "questionFr": "Comment dit-on « Que Dieu te bénisse » en wolof ?",
        "correctAnswer": "Yàlla na la Yàlla barkeel",
        "options": [
          "Yàlla na nga gudd fan",
          "Mbég",
          "Tey mooy sama bésu juddu",
          "Yàlla na la Yàlla barkeel"
        ],
        "explain": "\"Yàlla na la Yàlla barkeel\" = God bless you.",
        "explainFr": "« Yàlla na la Yàlla barkeel » = Que Dieu te bénisse."
      },
      {
        "id": "wo-k3c5-q5",
        "type": "multiple-choice",
        "question": "How do you say \"The younger one (sibling)\" in Wolof?",
        "questionFr": "Comment dit-on « Le cadet » en wolof ?",
        "correctAnswer": "Rakk",
        "options": [
          "Ñaata at nga am?",
          "Ndaw",
          "Am naa ... at",
          "Rakk"
        ],
        "explain": "\"Rakk\" = The younger one (sibling).",
        "explainFr": "« Rakk » = Le cadet."
      },
      {
        "id": "wo-k3c5-q6",
        "type": "multiple-choice",
        "question": "How do you say \"Fourteen\" in Wolof?",
        "questionFr": "Comment dit-on « Quatorze » en wolof ?",
        "correctAnswer": "Fukk ak ñeent",
        "options": [
          "Juróom ñett",
          "Fukk ak ñaar",
          "Fukk ak benn",
          "Fukk ak ñeent"
        ],
        "explain": "\"Fukk ak ñeent\" = Fourteen.",
        "explainFr": "« Fukk ak ñeent » = Quatorze."
      },
      {
        "id": "wo-k3c5-q7",
        "type": "multiple-choice",
        "question": "How do you say \"Seventeen\" in Wolof?",
        "questionFr": "Comment dit-on « Dix-sept » en wolof ?",
        "correctAnswer": "Fukk ak juróom ñaar",
        "options": [
          "Fukk ak juróom ñaar",
          "Fukk ak juróom ñett",
          "Limu",
          "Fukk ak juróom benn"
        ],
        "explain": "\"Fukk ak juróom ñaar\" = Seventeen.",
        "explainFr": "« Fukk ak juróom ñaar » = Dix-sept."
      },
      {
        "id": "wo-k3c5-q8",
        "type": "multiple-choice",
        "question": "Moodu counts 20 mangoes on the tree. How does he say 20?",
        "questionFr": "Moodu compte 20 mangues sur l'arbre. Comment dit-il 20 ?",
        "correctAnswer": "Ñaar fukk",
        "options": [
          "Ñaar fukk",
          "Fukk ak ñaar",
          "Ñaar",
          "Fukk"
        ]
      },
      {
        "id": "wo-k3c5-q9",
        "type": "type-answer",
        "question": "Say you are ten years old.",
        "questionFr": "Dis que tu as dix ans.",
        "correctAnswer": "Am naa fukki at"
      },
      {
        "id": "wo-k3c5-q10",
        "type": "multiple-choice",
        "question": "What does \"Fukk ak benn\" mean?",
        "questionFr": "Que veut dire « Fukk ak benn » ?",
        "correctAnswer": "Eleven",
        "options": [
          "Eleven",
          "Thirteen",
          "Fifteen",
          "Twelve"
        ],
        "correctAnswerFr": "Onze",
        "optionsFr": [
          "Onze",
          "Treize",
          "Quinze",
          "Douze"
        ],
        "explain": "\"Fukk ak benn\" = ten and one: eleven.",
        "explainFr": "« Fukk ak benn » = dix et un : onze."
      },
      {
        "id": "wo-k3c5-q11",
        "type": "multiple-choice",
        "question": "Do what Awa asks: \"Indil ñam wi, mbég la!\"",
        "questionFr": "Fais ce que demande Awa : « Indil ñam wi, mbég la! »",
        "correctAnswer": "Bring the food",
        "options": [
          "Bring the firewood",
          "Bring the pepper",
          "Bring the plates",
          "Bring the food"
        ],
        "correctAnswerFr": "Apporte la nourriture",
        "optionsFr": [
          "Apporte le bois",
          "Apporte le piment",
          "Apporte les assiettes",
          "Apporte la nourriture"
        ],
        "explain": "A birthday meal: bring the food (\"mbég la\" = it is a joy).",
        "explainFr": "Un repas d'anniversaire : apporte le repas (« mbég la » = c'est la joie).",
        "act": {
          "scene": "kitchen",
          "line": "Indil ñam wi, mbég la!",
          "npc": "woman"
        }
      },
      {
        "id": "wo-k3c5-q12",
        "type": "multiple-choice",
        "question": "How do you say \"Sixteen\" in Wolof?",
        "questionFr": "Comment dit-on « Seize » en wolof ?",
        "correctAnswer": "Fukk ak juróom benn",
        "options": [
          "Ñaar fukk",
          "Fukk ak juróom benn",
          "Ñun ñépp",
          "Fukk ak juróom ñett"
        ],
        "explain": "\"Fukk ak juróom benn\" = Sixteen.",
        "explainFr": "« Fukk ak juróom benn » = Seize."
      },
      {
        "id": "wo-k3c5-q13",
        "type": "multiple-choice",
        "question": "What does \"Yàlla na nga gudd fan\" mean?",
        "questionFr": "Que veut dire « Yàlla na nga gudd fan » ?",
        "correctAnswer": "May you live long",
        "options": [
          "May you live long",
          "Today is my birthday",
          "Joy",
          "God bless you"
        ],
        "correctAnswerFr": "Longue vie à toi",
        "optionsFr": [
          "Longue vie à toi",
          "Aujourd'hui c'est mon anniversaire",
          "Joie",
          "Que Dieu te bénisse"
        ],
        "explain": "\"Gudd fan\" = long days: the blessing for a birthday or a new year.",
        "explainFr": "« Gudd fan » = de longs jours : la bénédiction pour un anniversaire ou un nouvel an."
      },
      {
        "id": "wo-k3c5-q14",
        "type": "multiple-choice",
        "question": "Maam Ndiaye asks: \"Juróom ñeenti banaana, su la neexee.\" Give the right number.",
        "questionFr": "Maam Ndiaye demande : « Juróom ñeenti banaana, su la neexee. » Donne le bon nombre.",
        "correctAnswer": "9",
        "options": [
          "7",
          "8",
          "9",
          "10"
        ],
        "explain": "\"Juróom ñeent\" = five and four: nine.",
        "explainFr": "« Juróom ñeent » = cinq et quatre : neuf.",
        "act": {
          "scene": "food",
          "line": "Juróom ñeenti banaana, su la neexee.",
          "npc": "elder",
          "count": "plantain"
        }
      },
      {
        "id": "wo-k3c5-q15",
        "type": "type-answer",
        "question": "Type \"Twenty\" in Wolof",
        "questionFr": "Écris « Vingt » en wolof",
        "correctAnswer": "Ñaar fukk",
        "explain": "\"Ñaar fukk\" = two tens: twenty.",
        "explainFr": "« Ñaar fukk » = deux dizaines : vingt."
      },
      {
        "id": "wo-k3c5-q16",
        "type": "type-answer",
        "question": "Type \"Twelve\" in Wolof",
        "questionFr": "Écris « Douze » en wolof",
        "correctAnswer": "Fukk ak ñaar",
        "explain": "\"Fukk ak ñaar\" = Twelve.",
        "explainFr": "« Fukk ak ñaar » = Douze."
      },
      {
        "id": "wo-k3c5-q17",
        "type": "multiple-choice",
        "question": "What does \"At\" mean?",
        "questionFr": "Que veut dire « At » ?",
        "correctAnswer": "Year, years",
        "options": [
          "How old are you?",
          "I am ... years old",
          "Year, years",
          "Young, small"
        ],
        "correctAnswerFr": "Année, ans",
        "optionsFr": [
          "Quel âge as-tu ?",
          "J'ai ... ans",
          "Année, ans",
          "Jeune, petit"
        ],
        "explain": "\"At\" = Year, years.",
        "explainFr": "« At » = Année, ans."
      },
      {
        "id": "wo-k3c5-q18",
        "type": "multiple-choice",
        "question": "How do you say \"Nineteen\" in Wolof?",
        "questionFr": "Comment dit-on « Dix-neuf » en wolof ?",
        "correctAnswer": "Fukk ak juróom ñeent",
        "options": [
          "Fukk ak juróom ñett",
          "Ñun ñépp",
          "Limu",
          "Fukk ak juróom ñeent"
        ],
        "explain": "\"Fukk ak juróom ñeent\" = Nineteen.",
        "explainFr": "« Fukk ak juróom ñeent » = Dix-neuf."
      },
      {
        "id": "wo-k3c5-q19",
        "type": "multiple-choice",
        "question": "How do you say \"Joy\" in Wolof?",
        "questionFr": "Comment dit-on « Joie » en wolof ?",
        "correctAnswer": "Mbég",
        "options": [
          "Mbég",
          "Tey mooy sama bésu juddu",
          "Bésu juddu",
          "Yàlla na la Yàlla barkeel"
        ],
        "explain": "\"Mbég\" = Joy.",
        "explainFr": "« Mbég » = Joie."
      },
      {
        "id": "wo-k3c5-q20",
        "type": "type-answer",
        "question": "Type \"Year, years\" in Wolof",
        "questionFr": "Écris « Année, ans » en wolof",
        "correctAnswer": "At",
        "explain": "\"At\" = Year, years.",
        "explainFr": "« At » = Année, ans."
      }
    ]
  },
  {
    "id": "wo-k3c-6",
    "stageId": "wolof-stage-3",
    "stage": 3,
    "section": 3,
    "lessonNumber": 6,
    "type": "vocabulary",
    "title": "Awa's birthday",
    "titleFr": "L'anniversaire d'Awa",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k3c6-q1",
        "type": "multiple-choice",
        "question": "Awa's birthday party. Moodu asks her \"Ñaata at nga am?\" She is 13. What does she say?",
        "questionFr": "La fête d'Awa. Moodu lui demande « Ñaata at nga am ? » Elle a 13 ans. Que dit-elle ?",
        "correctAnswer": "Am naa fukk ak ñetti at",
        "options": [
          "Am naa fukk ak ñetti at",
          "Am naa fukk ak juróom benni at",
          "Am naa ñaar fukki at",
          "Xamuma"
        ]
      },
      {
        "id": "wo-k3c6-q2",
        "type": "multiple-choice",
        "question": "Awa is 14, Moodu 12. Who is the \"mag\"?",
        "questionFr": "Awa a 14 ans, Moodu 12. Qui est le « mag » ?",
        "correctAnswer": "Awa",
        "options": [
          "Awa",
          "Moodu",
          "Both",
          "Nobody"
        ],
        "correctAnswerFr": "Awa",
        "optionsFr": [
          "Awa",
          "Moodu",
          "Les deux",
          "Personne"
        ],
        "explain": "\"Mag\" = the older one: Awa. Moodu is her \"rakk\", the younger one.",
        "explainFr": "« Mag » = l'aînée : Awa. Moodu est son « rakk », le cadet."
      },
      {
        "id": "wo-k3c6-q3",
        "type": "multiple-choice",
        "question": "What does \"Maye\" mean?",
        "questionFr": "Que veut dire « Maye » ?",
        "correctAnswer": "Gift",
        "options": [
          "God bless you",
          "Birthday",
          "Today is my birthday",
          "Gift"
        ],
        "correctAnswerFr": "Cadeau",
        "optionsFr": [
          "Que Dieu te bénisse",
          "Anniversaire",
          "Aujourd'hui c'est mon anniversaire",
          "Cadeau"
        ],
        "explain": "\"Maye\" = a gift: from may = give.",
        "explainFr": "« Maye » = cadeau : de may = donner."
      },
      {
        "id": "wo-k3c6-q4",
        "type": "type-answer",
        "question": "Say you are ten years old.",
        "questionFr": "Dis que tu as dix ans.",
        "correctAnswer": "Am naa fukki at"
      },
      {
        "id": "wo-k3c6-q5",
        "type": "multiple-choice",
        "question": "Awa asks: \"Indil ma fukki ndab.\" Give the right number.",
        "questionFr": "Awa demande : « Indil ma fukki ndab. » Donne le bon nombre.",
        "correctAnswer": "10",
        "options": [
          "7",
          "8",
          "9",
          "10"
        ],
        "explain": "Ten plates for the party.",
        "explainFr": "Dix assiettes pour la fête.",
        "act": {
          "scene": "kitchen",
          "line": "Indil ma fukki ndab.",
          "npc": "woman",
          "count": "plate"
        }
      },
      {
        "id": "wo-k3c6-q6",
        "type": "multiple-choice",
        "question": "How do you say \"All of us\" in Wolof?",
        "questionFr": "Comment dit-on « Nous tous » en wolof ?",
        "correctAnswer": "Ñun ñépp",
        "options": [
          "Fukk ak juróom ñett",
          "Ñun ñépp",
          "Fukk ak juróom ñeent",
          "Fukk ak juróom ñaar"
        ],
        "explain": "\"Ñun ñépp\" = All of us.",
        "explainFr": "« Ñun ñépp » = Nous tous."
      },
      {
        "id": "wo-k3c6-q7",
        "type": "multiple-choice",
        "question": "You give Awa a present. What is it called?",
        "questionFr": "Tu offres un cadeau à Awa. Comment ça se dit ?",
        "correctAnswer": "Maye",
        "options": [
          "Maye",
          "Mbég",
          "At",
          "Limu"
        ]
      },
      {
        "id": "wo-k3c6-q8",
        "type": "multiple-choice",
        "question": "How do you say \"Nineteen\" in Wolof?",
        "questionFr": "Comment dit-on « Dix-neuf » en wolof ?",
        "correctAnswer": "Fukk ak juróom ñeent",
        "options": [
          "Fukk ak juróom ñett",
          "Ñun ñépp",
          "Limu",
          "Fukk ak juróom ñeent"
        ],
        "explain": "\"Fukk ak juróom ñeent\" = Nineteen.",
        "explainFr": "« Fukk ak juróom ñeent » = Dix-neuf."
      },
      {
        "id": "wo-k3c6-q9",
        "type": "multiple-choice",
        "question": "Awa asks: \"May ma juróom ñetti banaana.\" Give the right number.",
        "questionFr": "Awa demande : « May ma juróom ñetti banaana. » Donne le bon nombre.",
        "correctAnswer": "8",
        "options": [
          "7",
          "8",
          "9",
          "10"
        ],
        "explain": "Eight bananas for the party.",
        "explainFr": "Huit bananes pour la fête.",
        "act": {
          "scene": "food",
          "line": "May ma juróom ñetti banaana.",
          "npc": "woman",
          "count": "plantain"
        }
      },
      {
        "id": "wo-k3c6-q10",
        "type": "type-answer",
        "question": "Type \"Birthday\" in Wolof",
        "questionFr": "Écris « Anniversaire » en wolof",
        "correctAnswer": "Bésu juddu",
        "explain": "\"Bés\" = day, \"juddu\" = be born: the day of being born.",
        "explainFr": "« Bés » = jour, « juddu » = naître : le jour de la naissance."
      },
      {
        "id": "wo-k3c6-q11",
        "type": "multiple-choice",
        "question": "How do you say \"The younger one (sibling)\" in Wolof?",
        "questionFr": "Comment dit-on « Le cadet » en wolof ?",
        "correctAnswer": "Rakk",
        "options": [
          "Ñaata at nga am?",
          "Ndaw",
          "Am naa ... at",
          "Rakk"
        ],
        "explain": "\"Rakk\" = The younger one (sibling).",
        "explainFr": "« Rakk » = Le cadet."
      },
      {
        "id": "wo-k3c6-q12",
        "type": "multiple-choice",
        "question": "What does \"Mag\" mean?",
        "questionFr": "Que veut dire « Mag » ?",
        "correctAnswer": "The older one",
        "options": [
          "I am ... years old",
          "How old are you?",
          "Year, years",
          "The older one"
        ],
        "correctAnswerFr": "L'aîné",
        "optionsFr": [
          "J'ai ... ans",
          "Quel âge as-tu ?",
          "Année, ans",
          "L'aîné"
        ],
        "explain": "\"Mag\" = The older one.",
        "explainFr": "« Mag » = L'aîné."
      },
      {
        "id": "wo-k3c6-q13",
        "type": "multiple-choice",
        "question": "Everyone blesses Awa. What do they say?",
        "questionFr": "Tout le monde bénit Awa. Que disent-ils ?",
        "correctAnswer": "Yàlla na nga gudd fan",
        "options": [
          "Yàlla na nga gudd fan",
          "Ba beneen yoon",
          "Fanaanal jàmm",
          "Baal ma"
        ]
      },
      {
        "id": "wo-k3c6-q14",
        "type": "multiple-choice",
        "question": "What does \"Ñaar fukk\" mean?",
        "questionFr": "Que veut dire « Ñaar fukk » ?",
        "correctAnswer": "Twenty",
        "options": [
          "Nineteen",
          "Seventeen",
          "Twenty",
          "Number"
        ],
        "correctAnswerFr": "Vingt",
        "optionsFr": [
          "Dix-neuf",
          "Dix-sept",
          "Vingt",
          "Nombre"
        ],
        "explain": "\"Ñaar fukk\" = two tens: twenty.",
        "explainFr": "« Ñaar fukk » = deux dizaines : vingt."
      },
      {
        "id": "wo-k3c6-q15",
        "type": "type-answer",
        "question": "Wish Awa a long life for her birthday.",
        "questionFr": "Souhaite longue vie à Awa pour son anniversaire.",
        "correctAnswer": "Yàlla na nga gudd fan"
      },
      {
        "id": "wo-k3c6-q16",
        "type": "multiple-choice",
        "question": "How do you say \"I am ... years old\" in Wolof?",
        "questionFr": "Comment dit-on « J'ai ... ans » en wolof ?",
        "correctAnswer": "Am naa ... at",
        "options": [
          "Ñaata at nga am?",
          "Rakk",
          "Am naa ... at",
          "Mag"
        ],
        "explain": "\"Am naa fukki at\" = I am ten. The number comes before at: fukk ak ñaari at = 12 years.",
        "explainFr": "« Am naa fukki at » = j'ai dix ans. Le nombre vient avant at : fukk ak ñaari at = 12 ans."
      },
      {
        "id": "wo-k3c6-q17",
        "type": "multiple-choice",
        "question": "20 friends come. How many?",
        "questionFr": "20 amis viennent. Combien ?",
        "correctAnswer": "Ñaar fukk",
        "options": [
          "Ñaar fukk",
          "Fukk ak ñaar",
          "Fukk",
          "Fukk ak juróom"
        ]
      },
      {
        "id": "wo-k3c6-q18",
        "type": "multiple-choice",
        "question": "How do you say \"Sixteen\" in Wolof?",
        "questionFr": "Comment dit-on « Seize » en wolof ?",
        "correctAnswer": "Fukk ak juróom benn",
        "options": [
          "Ñaar fukk",
          "Fukk ak juróom benn",
          "Ñun ñépp",
          "Fukk ak juróom ñett"
        ],
        "explain": "\"Fukk ak juróom benn\" = Sixteen.",
        "explainFr": "« Fukk ak juróom benn » = Seize."
      },
      {
        "id": "wo-k3c6-q19",
        "type": "multiple-choice",
        "question": "What does \"Bésu juddu\" mean?",
        "questionFr": "Que veut dire « Bésu juddu » ?",
        "correctAnswer": "Birthday",
        "options": [
          "Gift",
          "May you live long",
          "Birthday",
          "Today is my birthday"
        ],
        "correctAnswerFr": "Anniversaire",
        "optionsFr": [
          "Cadeau",
          "Longue vie à toi",
          "Anniversaire",
          "Aujourd'hui c'est mon anniversaire"
        ],
        "explain": "\"Bés\" = day, \"juddu\" = be born: the day of being born.",
        "explainFr": "« Bés » = jour, « juddu » = naître : le jour de la naissance."
      },
      {
        "id": "wo-k3c6-q20",
        "type": "multiple-choice",
        "question": "What does \"Fukk ak juróom ñeent\" mean?",
        "questionFr": "Que veut dire « Fukk ak juróom ñeent » ?",
        "correctAnswer": "Nineteen",
        "options": [
          "Nineteen",
          "All of us",
          "Twenty",
          "Eighteen"
        ],
        "correctAnswerFr": "Dix-neuf",
        "optionsFr": [
          "Dix-neuf",
          "Nous tous",
          "Vingt",
          "Dix-huit"
        ],
        "explain": "\"Fukk ak juróom ñeent\" = Nineteen.",
        "explainFr": "« Fukk ak juróom ñeent » = Dix-neuf."
      }
    ]
  },
  {
    "id": "wo-k3c-7",
    "stageId": "wolof-stage-3",
    "stage": 3,
    "section": 3,
    "lessonNumber": 7,
    "type": "vocabulary",
    "title": "The numbers test",
    "titleFr": "L'épreuve des nombres",
    "xpReward": 15,
    "exercises": [
      {
        "id": "wo-k3c7-q1",
        "type": "multiple-choice",
        "question": "The numbers test. The teacher writes 15. What is it?",
        "questionFr": "L'épreuve des nombres. L'enseignant écrit 15. Qu'est-ce que c'est ?",
        "correctAnswer": "Fukk ak juróom",
        "options": [
          "Fukk ak juróom",
          "Fukk ak ñeent",
          "Juróom",
          "Ñaar fukk"
        ],
        "talk": {
          "who": "elder",
          "line": "Limu bii, lan la?"
        }
      },
      {
        "id": "wo-k3c7-m1",
        "type": "multiple-choice",
        "question": "How do you say \"The younger one (sibling)\" in Wolof?",
        "questionFr": "Comment dit-on « Le cadet » en wolof ?",
        "correctAnswer": "Rakk",
        "options": [
          "Ñaata at nga am?",
          "Ndaw",
          "Am naa ... at",
          "Rakk"
        ],
        "explain": "\"Rakk\" = The younger one (sibling).",
        "explainFr": "« Rakk » = Le cadet."
      },
      {
        "id": "wo-k3c7-m2",
        "type": "multiple-choice",
        "question": "What does \"Rakk\" mean?",
        "questionFr": "Que veut dire « Rakk » ?",
        "correctAnswer": "The younger one (sibling)",
        "options": [
          "The younger one (sibling)",
          "Year, years",
          "I am ... years old",
          "Young, small"
        ],
        "correctAnswerFr": "Le cadet",
        "optionsFr": [
          "Le cadet",
          "Année, ans",
          "J'ai ... ans",
          "Jeune, petit"
        ],
        "explain": "\"Rakk\" = The younger one (sibling).",
        "explainFr": "« Rakk » = Le cadet."
      },
      {
        "id": "wo-k3c7-m3",
        "type": "multiple-choice",
        "question": "What does \"Fukk ak juróom ñeent\" mean?",
        "questionFr": "Que veut dire « Fukk ak juróom ñeent » ?",
        "correctAnswer": "Nineteen",
        "options": [
          "Nineteen",
          "All of us",
          "Twenty",
          "Eighteen"
        ],
        "correctAnswerFr": "Dix-neuf",
        "optionsFr": [
          "Dix-neuf",
          "Nous tous",
          "Vingt",
          "Dix-huit"
        ],
        "explain": "\"Fukk ak juróom ñeent\" = Nineteen.",
        "explainFr": "« Fukk ak juróom ñeent » = Dix-neuf."
      },
      {
        "id": "wo-k3c7-m4",
        "type": "multiple-choice",
        "question": "Awa asks: \"May ma juróom ñetti banaana.\" Give the right number.",
        "questionFr": "Awa demande : « May ma juróom ñetti banaana. » Donne le bon nombre.",
        "correctAnswer": "8",
        "options": [
          "7",
          "8",
          "9",
          "10"
        ],
        "explain": "Eight bananas for the party.",
        "explainFr": "Huit bananes pour la fête.",
        "act": {
          "scene": "food",
          "line": "May ma juróom ñetti banaana.",
          "npc": "woman",
          "count": "plantain"
        }
      },
      {
        "id": "wo-k3c7-m5",
        "type": "multiple-choice",
        "question": "What does \"Yàlla na la Yàlla barkeel\" mean?",
        "questionFr": "Que veut dire « Yàlla na la Yàlla barkeel » ?",
        "correctAnswer": "God bless you",
        "options": [
          "God bless you",
          "Gift",
          "Joy",
          "Today is my birthday"
        ],
        "correctAnswerFr": "Que Dieu te bénisse",
        "optionsFr": [
          "Que Dieu te bénisse",
          "Cadeau",
          "Joie",
          "Aujourd'hui c'est mon anniversaire"
        ],
        "explain": "\"Yàlla na la Yàlla barkeel\" = God bless you.",
        "explainFr": "« Yàlla na la Yàlla barkeel » = Que Dieu te bénisse."
      },
      {
        "id": "wo-k3c7-m6",
        "type": "multiple-choice",
        "question": "\"Ñun ñépp, ñaar fukk lanu.\" How many are you?",
        "questionFr": "« Ñun ñépp, ñaar fukk lanu. » Combien êtes-vous ?",
        "correctAnswer": "20",
        "options": [
          "20",
          "12",
          "10",
          "2"
        ],
        "explain": "\"Ñun ñépp\" = all of us, \"... lanu\" = we are ....",
        "explainFr": "« Ñun ñépp » = nous tous, « ... lanu » = nous sommes ...."
      },
      {
        "id": "wo-k3c7-m7",
        "type": "multiple-choice",
        "question": "Maam Ndiaye: \"Am naa juróom ñaar fukki at.\" Is he young?",
        "questionFr": "Maam Ndiaye : « Am naa juróom ñaar fukki at. » Est-il jeune ?",
        "correctAnswer": "No, he is 70",
        "options": [
          "No, he is 70",
          "Yes, he is 7",
          "Yes, he is 17",
          "No, he is 20"
        ],
        "correctAnswerFr": "Non, il a 70 ans",
        "optionsFr": [
          "Non, il a 70 ans",
          "Oui, il a 7 ans",
          "Oui, il a 17 ans",
          "Non, il a 20 ans"
        ],
        "explain": "\"Juróom ñaar fukk\" = (five and two) tens: seventy.",
        "explainFr": "« Juróom ñaar fukk » = (cinq et deux) dizaines : soixante-dix."
      },
      {
        "id": "wo-k3c7-m8",
        "type": "multiple-choice",
        "question": "Awa asks: \"Indil ma fukki ndab.\" Give the right number.",
        "questionFr": "Awa demande : « Indil ma fukki ndab. » Donne le bon nombre.",
        "correctAnswer": "10",
        "options": [
          "7",
          "8",
          "9",
          "10"
        ],
        "explain": "Ten plates for the party.",
        "explainFr": "Dix assiettes pour la fête.",
        "act": {
          "scene": "kitchen",
          "line": "Indil ma fukki ndab.",
          "npc": "woman",
          "count": "plate"
        }
      },
      {
        "id": "wo-k3c7-m9",
        "type": "multiple-choice",
        "question": "What does \"Yàlla na nga gudd fan\" mean?",
        "questionFr": "Que veut dire « Yàlla na nga gudd fan » ?",
        "correctAnswer": "May you live long",
        "options": [
          "May you live long",
          "Today is my birthday",
          "Joy",
          "God bless you"
        ],
        "correctAnswerFr": "Longue vie à toi",
        "optionsFr": [
          "Longue vie à toi",
          "Aujourd'hui c'est mon anniversaire",
          "Joie",
          "Que Dieu te bénisse"
        ],
        "explain": "\"Gudd fan\" = long days: the blessing for a birthday or a new year.",
        "explainFr": "« Gudd fan » = de longs jours : la bénédiction pour un anniversaire ou un nouvel an."
      },
      {
        "id": "wo-k3c7-m10",
        "type": "multiple-choice",
        "question": "How do you say \"May you live long\" in Wolof?",
        "questionFr": "Comment dit-on « Longue vie à toi » en wolof ?",
        "correctAnswer": "Yàlla na nga gudd fan",
        "options": [
          "Maye",
          "Tey mooy sama bésu juddu",
          "Yàlla na nga gudd fan",
          "Mbég"
        ],
        "explain": "\"Gudd fan\" = long days: the blessing for a birthday or a new year.",
        "explainFr": "« Gudd fan » = de longs jours : la bénédiction pour un anniversaire ou un nouvel an."
      },
      {
        "id": "wo-k3c7-m11",
        "type": "type-answer",
        "question": "Type \"Thirteen\" in Wolof",
        "questionFr": "Écris « Treize » en wolof",
        "correctAnswer": "Fukk ak ñett",
        "explain": "\"Fukk ak ñett\" = Thirteen.",
        "explainFr": "« Fukk ak ñett » = Treize."
      },
      {
        "id": "wo-k3c7-m12",
        "type": "multiple-choice",
        "question": "How do you say \"Seventeen\" in Wolof?",
        "questionFr": "Comment dit-on « Dix-sept » en wolof ?",
        "correctAnswer": "Fukk ak juróom ñaar",
        "options": [
          "Fukk ak juróom ñaar",
          "Fukk ak juróom ñett",
          "Limu",
          "Fukk ak juróom benn"
        ],
        "explain": "\"Fukk ak juróom ñaar\" = Seventeen.",
        "explainFr": "« Fukk ak juróom ñaar » = Dix-sept."
      },
      {
        "id": "wo-k3c7-m13",
        "type": "multiple-choice",
        "question": "How do you say \"All of us\" in Wolof?",
        "questionFr": "Comment dit-on « Nous tous » en wolof ?",
        "correctAnswer": "Ñun ñépp",
        "options": [
          "Fukk ak juróom ñett",
          "Ñun ñépp",
          "Fukk ak juróom ñeent",
          "Fukk ak juróom ñaar"
        ],
        "explain": "\"Ñun ñépp\" = All of us.",
        "explainFr": "« Ñun ñépp » = Nous tous."
      },
      {
        "id": "wo-k3c7-m14",
        "type": "multiple-choice",
        "question": "What does \"Fukk ak ñaar\" mean?",
        "questionFr": "Que veut dire « Fukk ak ñaar » ?",
        "correctAnswer": "Twelve",
        "options": [
          "Twelve",
          "Eleven",
          "Eight",
          "Fourteen"
        ],
        "correctAnswerFr": "Douze",
        "optionsFr": [
          "Douze",
          "Onze",
          "Huit",
          "Quatorze"
        ],
        "explain": "\"Fukk ak ñaar\" = Twelve.",
        "explainFr": "« Fukk ak ñaar » = Douze."
      },
      {
        "id": "wo-k3c7-m15",
        "type": "multiple-choice",
        "question": "What does \"Fukk ak benn\" mean?",
        "questionFr": "Que veut dire « Fukk ak benn » ?",
        "correctAnswer": "Eleven",
        "options": [
          "Eleven",
          "Thirteen",
          "Fifteen",
          "Twelve"
        ],
        "correctAnswerFr": "Onze",
        "optionsFr": [
          "Onze",
          "Treize",
          "Quinze",
          "Douze"
        ],
        "explain": "\"Fukk ak benn\" = ten and one: eleven.",
        "explainFr": "« Fukk ak benn » = dix et un : onze."
      },
      {
        "id": "wo-k3c7-m16",
        "type": "multiple-choice",
        "question": "What does \"Tey mooy sama bésu juddu\" mean?",
        "questionFr": "Que veut dire « Tey mooy sama bésu juddu » ?",
        "correctAnswer": "Today is my birthday",
        "options": [
          "God bless you",
          "Birthday",
          "Today is my birthday",
          "Gift"
        ],
        "correctAnswerFr": "Aujourd'hui c'est mon anniversaire",
        "optionsFr": [
          "Que Dieu te bénisse",
          "Anniversaire",
          "Aujourd'hui c'est mon anniversaire",
          "Cadeau"
        ],
        "explain": "\"Tey mooy sama bésu juddu\" = Today is my birthday.",
        "explainFr": "« Tey mooy sama bésu juddu » = Aujourd'hui c'est mon anniversaire."
      },
      {
        "id": "wo-k3c7-m17",
        "type": "multiple-choice",
        "question": "What does \"Fukk ak ñett\" mean?",
        "questionFr": "Que veut dire « Fukk ak ñett » ?",
        "correctAnswer": "Thirteen",
        "options": [
          "Fifteen",
          "Eleven",
          "Thirteen",
          "Fourteen"
        ],
        "correctAnswerFr": "Treize",
        "optionsFr": [
          "Quinze",
          "Onze",
          "Treize",
          "Quatorze"
        ],
        "explain": "\"Fukk ak ñett\" = Thirteen.",
        "explainFr": "« Fukk ak ñett » = Treize."
      },
      {
        "id": "wo-k3c7-m18",
        "type": "multiple-choice",
        "question": "How do you say \"Young, small\" in Wolof?",
        "questionFr": "Comment dit-on « Jeune, petit » en wolof ?",
        "correctAnswer": "Ndaw",
        "options": [
          "Ndaw",
          "Rakk",
          "Ñaata at nga am?",
          "At"
        ],
        "explain": "\"Ndaw\" = Young, small.",
        "explainFr": "« Ndaw » = Jeune, petit."
      },
      {
        "id": "wo-k3c7-q20",
        "type": "multiple-choice",
        "question": "The teacher: \"Xam nga waññ!\" What does he say?",
        "questionFr": "L'enseignant : « Xam nga waññ ! » Que dit-il ?",
        "correctAnswer": "You know how to count!",
        "options": [
          "You know how to count!",
          "You are hungry!",
          "Go home!",
          "Close the book!"
        ],
        "correctAnswerFr": "Tu sais compter !",
        "optionsFr": [
          "Tu sais compter !",
          "Tu as faim !",
          "Rentre !",
          "Ferme le livre !"
        ],
        "explain": "\"Xam nga\" = you know, \"waññ\" = count.",
        "explainFr": "« Xam nga » = tu sais, « waññ » = compter.",
        "talk": {
          "who": "elder",
          "line": "Xam nga waññ!",
          "wave": true
        }
      }
    ]
  },
  // <<< stage-3
  // <<< new course end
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
