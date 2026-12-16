"""Chichewa stage 1, Pamudzi (a lakeshore village near Salima, Lake Malawi): 3 sections x 7 lessons (12/14, notes/chichewa-plan.md).
Mirrors IGBO stage 1 lesson for lesson (user 12/14: "everything is to be similar to igbo"):
  1 Greetings & introductions   2 Greetings through the day   3 Formal and everyday (elders, groups, the family)
Re-run:  python art/lessons/chichewa_stage1.py      (sources: art/CHICHEWA_RESEARCH.md; every line needs native review)
"Moni" = hello to anyone; Muli bwanji? = how are you (polite / to many, fits anyone), Uli bwanji? = to a friend;
Ndili bwino = I am fine. "ndi-" = I, "mu-" = you (polite), "ti-" = we; "si-" at the START makes a verb negative (sindikumva)."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('lk', Path(__file__).resolve().parent / 'chichewa_kit.py')
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
m, ty, talk, when, room, road, ball, act = lk.m, lk.ty, lk.talk, lk.when, lk.room, lk.road, lk.ball, lk.act
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
START, END = '  // >>> stage-1 (art/lessons/chichewa_stage1.py)', '  // <<< stage-1'
TIMES_EN = ['Good morning', 'Good afternoon', 'Good evening', 'Good night']
TIMES_FR = ['Bonjour (le matin)', "Bon après-midi", 'Bonsoir', 'Bonne nuit']

# ══ Section 1: greetings & introductions (Igbo: Ndewo! / Adaeze's room / sounds / the way / revision / a day / test) ══
A = 'ny-l1-'
L1 = topic(A, [
    ('Moni', 'Hello', 'Bonjour', '"Moni" = hello, to anyone at any time of day.', "« Moni » = bonjour, à tout le monde, à toute heure."),
    ('Muli bwanji?', 'How are you?', 'Comment allez-vous ?', '"Muli bwanji?" = how are you? (polite, or to many). To a friend: "Uli bwanji?"',
     "« Muli bwanji ? » = comment allez-vous ? (poli, ou à plusieurs). À un ami : « Uli bwanji ? »"),
    ('Ndili bwino', 'I am fine', 'Je vais bien', '"Ndili bwino" = I am well: ndi- = I, bwino = well.', "« Ndili bwino » = je vais bien : ndi- = je, bwino = bien."),
    ('Kaya inu?', 'And you?', 'Et vous ?', '"Ndili bwino, kaya inu?" = I am fine, and you?', "« Ndili bwino, kaya inu ? » = je vais bien, et vous ?"),
    ('Dzina', 'Name', 'Nom', None, None),
    ('Dzina lanu ndani?', 'What is your name?', "Comment vous appelez-vous ?", '"Dzina lanu" = your name, "ndani" = is who.',
     "« Dzina lanu » = votre nom, « ndani » = c'est qui."),
    ('Zikomo', 'Thank you', 'Merci', '"Zikomo" = thank you. "Zikomo kwambiri" = thank you very much.',
     "« Zikomo » = merci. « Zikomo kwambiri » = merci beaucoup."),
], [
    (1, m(None, 'Kondwani waves at you across the path. What is he saying?', "Kondwani te fait signe de l'autre côté du chemin. Que dit-il ?", 'Hello',
          ['Hello', 'Goodbye', 'Thank you', 'Please'], ['Bonjour', 'Au revoir', 'Merci', "S'il te plaît"],
          ex='"Moni!" = hello. You answer "Moni!" back.', exf="« Moni ! » = bonjour. Tu réponds « Moni ! »",
          talk=talk('ugo', 'Moni!', True, 'Moni!'))),
    (4, m(None, 'Chikondi asks you something. What does she want to know?', 'Chikondi te demande quelque chose. Que veut-elle savoir ?',
          'How you are', ['How you are', 'Your name', 'Where you live', 'Your age'],
          ['Comment tu vas', 'Ton nom', 'Où tu habites', 'Ton âge'],
          ex='"Muli bwanji?" = how are you?', exf="« Muli bwanji ? » = comment allez-vous ?", talk=talk('woman', 'Moni! Muli bwanji?', False, 'Ndili bwino!'))),
    (7, ty(None, 'Answer Chikondi: tell her you are fine.', "Réponds à Chikondi : dis-lui que tu vas bien.", 'Ndili bwino',
           '"Ndili bwino" = I am fine. You can add "kaya inu?" = and you?', "« Ndili bwino » = je vais bien. Tu peux ajouter « kaya inu ? » = et vous ?")),
    (10, m(None, 'What does Kondwani ask you?', 'Que te demande Kondwani ?', 'What is your name?',
           ['What is your name?', 'How are you?', 'Where are you going?', 'How old are you?'],
           ["Comment tu t'appelles ?", 'Comment ça va ?', 'Où vas-tu ?', 'Quel âge as-tu ?'],
           talk=talk('ugo', 'Dzina lanu ndani?'))),
    (11, ty(None, 'Answer Kondwani with YOUR name: "Dzina langa ndi…"', "Réponds à Kondwani avec TON prénom : « Dzina langa ndi… »",
            'Dzina langa ndi …', 'Dzina langa ndi… = My name is … (dzina = name, langa = my, ndi = is).',
            "Dzina langa ndi… = Je m'appelle … (dzina = nom, langa = mon, ndi = est).",
            acceptPrefix='Dzina langa ndi', talk=talk('ugo', 'Dzina lanu ndani?', False, 'Moni, {name}!'))),
    (14, m(None, 'What is Chikondi telling you?', 'Que te dit Chikondi ?', 'Her name', ['Her name', 'Her age', 'Her town', 'Her job'],
           ['Son prénom', 'Son âge', 'Sa ville', 'Son métier'], ex='"Dzina langa ndi Chikondi" = my name is Chikondi. (The name means love.)',
           exf="« Dzina langa ndi Chikondi » = je m'appelle Chikondi. (Le prénom veut dire l'amour.)", talk=talk('woman', 'Dzina langa ndi Chikondi.'))),
    (17, m(None, 'In "dzina langa", which word means "my"?', 'Dans « dzina langa », quel mot veut dire « mon » ?', 'langa',
           ['langa', 'dzina', 'lanu', 'ndani'],
           ex='"Langa" = my, "lanu" = your. In Chichewa "my" comes AFTER the thing: dzina langa = my name (like Igbo aha m).',
           exf="« Langa » = mon, « lanu » = votre. En chichewa, « mon » vient APRÈS la chose : dzina langa = mon nom.")),
    (20, m(None, 'Chikondi gives you an orange. What do you say?', 'Chikondi te donne une orange. Que dis-tu ?', 'Zikomo',
           ['Zikomo', 'Moni', 'Ndili bwino', 'Muli bwanji'], talk=talk('woman', 'Landirani!', False, 'Zikomo!'))),
])

A = 'ny-l2-'
L2 = topic(A, [
    ('Chitseko', 'Door', 'Porte', '"ch" as in church: chi-TSE-ko.', "« ch » se dit « tch » : tchi-TSÉ-ko."),
    ('Nyali', 'Lamp', 'Lampe', None, None),
    ('Nyumba', 'House, home', 'Maison', None, None),
    ('Tsegula', 'Open', 'Ouvre', '"ts" is one sound: tse-GU-la.', "« ts » est un seul son : tsé-GOU-la."),
    ('Tseka chitseko', 'Close the door', 'Ferme la porte', '"Tseka" = close; "chitseko" = door. Tsegula = open, tseka = close.',
     "« Tseka » = ferme ; « chitseko » = porte. Tsegula = ouvre, tseka = ferme."),
    ('Yatsa', 'Light (a lamp, a fire)', 'Allume', None, None),
    ('Zimitsa nyali', 'Put out the lamp', 'Éteins la lampe', '"Zimitsa" = put out, switch off.', "« Zimitsa » = éteindre."),
    ('Chonde', 'Please', "S'il te plaît", '"Chonde" = please.', "« Chonde » = s'il te plaît."),
], [
    (2, room(None, 'Chonde, tseka chitseko.', 'door', 'open', 'on', '"Chonde, tseka chitseko" = please, close the door.',
             "« Chonde, tseka chitseko » = ferme la porte, s'il te plaît.")),
    (6, room(None, 'Zimitsa nyali.', 'lamp', 'closed', 'on', '"Zimitsa nyali" = put out the lamp.', "« Zimitsa nyali » = éteins la lampe.")),
    (10, room(None, 'Chonde, tsegula chitseko.', 'door', 'closed', 'off', '"Tsegula chitseko" = open the door.', "« Tsegula chitseko » = ouvre la porte.")),
    (14, room(None, 'Yatsa nyali.', 'lamp', 'open', 'off', '"Yatsa nyali" = light the lamp.', "« Yatsa nyali » = allume la lampe.")),
    (17, room(None, 'Tseka chitseko.', 'door', 'open', 'off', 'The plain command: "Tseka chitseko!" = close the door! "Chonde" makes it polite.',
              "L'ordre simple : « Tseka chitseko ! » = ferme la porte ! « Chonde » le rend poli.")),
    (19, m(None, 'Chikondi says "Zikomo!" after you help her. What do you answer?', "Chikondi dit « Zikomo ! » après ton aide. Que réponds-tu ?",
           'Palibe vuto', ['Palibe vuto', 'Moni', 'Muli bwanji', 'Zimitsa nyali'],
           ex='"Palibe vuto" = there is no problem: a friendly answer to thank you.',
           exf="« Palibe vuto » = il n'y a pas de problème : une réponse amicale à merci.",
           talk=talk('woman', 'Zikomo!', False, 'Palibe vuto!'))),
])

A = 'ny-l3-'
L3 = topic(A, [
    ('Zabwino', 'Good, fine', 'Bien', None, None),
    ('Madzi', 'Water', 'Eau', '"dz" is one sound: MA-dzi.', "« dz » est un seul son : MA-dzi."),
    ('Njala', 'Hunger', 'Faim', '"nj" is one sound at the start: n-JA-la.', "« nj » est un seul son : n-DJA-la."),
    ('Imirira', 'Stand up', 'Lève-toi', None, None),
    ('Ndikumva', 'I understand', 'Je comprends', '"Ndi-ku-mva" = I hear, I understand.', "« Ndi-kou-mva » = j'entends, je comprends."),
    ('Sindikumva', 'I do not understand', 'Je ne comprends pas', '"Si-" at the START makes it NOT: sindikumva.',
     "« Si- » au DÉBUT rend la phrase négative : sindikumva."),
    ('Bwerezani', 'Say it again', 'Répétez', '"Bwerezani" = repeat, say it again (polite).', "« Bwerezani » = répétez (poli)."),
    ("Pang'ono pang'ono", 'Slowly, little by little', 'Doucement, petit à petit', None, None),
], [
    (1, m(None, "How is \"ng'\" said, as in \"ng'oma\" (drum)?", "Comment se dit « ng' », comme dans « ng'oma » (tambour) ?", 'Like the ng in sing',
          ['Like the ng in sing', 'As "n" then "g"', 'The g is silent', 'Like "w"'],
          ['Comme le ng de « parking »', '« n » puis « g »', 'Le g est muet', 'Comme « w »'],
          ex="ng' with the little mark = the ng of sing, at the start of a word: NG'O-ma. Without the mark, ng = n + g: NGA-la.",
          exf="ng' avec la petite marque = le ng de « parking », en début de mot : NG'O-ma. Sans la marque, ng = n + g.")),
    (5, m(None, 'Chichewa has tones. What does that mean?', 'Le chichewa a des tons. Que veut dire cela ?', 'The pitch of a syllable can change the word',
          ['The pitch of a syllable can change the word', 'Every word is shouted', 'Words are sung', 'Nothing'],
          ["La hauteur d'une syllabe peut changer le mot", 'Chaque mot est crié', 'Les mots sont chantés', 'Rien'],
          ex='High and low pitch matter, but everyday spelling does not mark them: listen and copy. The stress falls on the second-last syllable.',
          exf="La voix haute ou basse compte, mais l'écriture ne la marque pas : écoute et imite. L'accent tombe sur l'avant-dernière syllabe.")),
    (8, m(None, 'How do you make a Chichewa verb negative?', 'Comment rend-on un verbe chichewa négatif ?', 'Put si- at the start',
          ['Put si- at the start', 'Put si- at the end', 'Say it louder', 'Change nothing'],
          ['Mettre si- au début', 'Mettre si- à la fin', 'Le dire plus fort', 'Ne rien changer'],
          ex='"Ndikumva" = I understand, "Sindikumva" = I do not understand.', exf="« Ndikumva » = je comprends, « Sindikumva » = je ne comprends pas.")),
    (11, m(None, 'In "Ndili bwino", what does "ndi" at the start mean?', 'Dans « Ndili bwino », que veut dire « ndi » au début ?', 'I',
           ['I', 'You', 'We', 'They'], ['Je', 'Tu', 'Nous', 'Ils'],
           ex='"Ndi-" = I: ndili bwino = I am fine. "Ti-" = we: tili bwino = we are fine.',
           exf="« Ndi- » = je : ndili bwino = je vais bien. « Ti- » = nous : tili bwino = nous allons bien.")),
    (14, m(None, 'Which word means "stand up"?', 'Quel mot veut dire « lève-toi » ?', 'Imirira', ['Imirira', 'Tsegula', 'Tseka', 'Yatsa'])),
    (17, m(None, 'Chikondi speaks too fast. What do you say?', 'Chikondi parle trop vite. Que dis-tu ?', 'Chonde, bwerezani',
           ['Chonde, bwerezani', 'Ndikumva', 'Moni', 'Zikomo'],
           ex="\"Chonde, bwerezani\" = please say it again. Add \"pang'ono pang'ono\" = slowly.", exf="« Chonde, bwerezani » = répétez, s'il vous plaît. Ajoute « pang'ono pang'ono » = doucement.",
           talk=talk('woman', 'Moni! Muli bwanji? Dzina lanu ndani?', False))),
    (20, m(None, 'Kondwani explains, and now you understand. What do you say?', 'Kondwani explique, et maintenant tu comprends. Que dis-tu ?', 'Ndikumva',
           ['Ndikumva', 'Sindikumva', 'Bwerezani', 'Moni'])),
])

A = 'ny-l4-'
L4 = topic(A, [
    ('Msika', 'Market', 'Marché', None, None),
    ('Sukulu', 'School', 'École', None, None),
    ('Kumanja', 'Right', 'Droite', '"Kumanja" = to the right (dzanja lamanja = the right hand).', "« Kumanja » = à droite."),
    ('Kumanzere', 'Left', 'Gauche', '"Kumanzere" = to the left.', "« Kumanzere » = à gauche."),
    ('Pitani molunjika', 'Go straight', 'Allez tout droit', '"Pitani" = go (polite), "molunjika" = straight on.', "« Pitani » = allez, « molunjika » = tout droit."),
    ('Mpando', 'Chair', 'Chaise', None, None),
    ('Bokosi', 'Box, chest', 'Coffre', None, None),
], [
    (1, m(None, 'Kondwani is lost. What is he asking?', 'Kondwani est perdu. Que demande-t-il ?', 'Where is the market?',
          ['Where is the market?', 'Where is the school?', 'What is your name?', 'How are you?'],
          ['Où est le marché ?', "Où est l'école ?", "Comment tu t'appelles ?", 'Comment ça va ?'],
          ex='"Msika uli kuti?" = where is the market? (uli = it is, kuti = where)', exf="« Msika uli kuti ? » = où est le marché ? (uli = il est, kuti = où)",
          talk=talk('ugo', 'Msika uli kuti?'))),
    (3, road(None, 'Pitani molunjika!', 'straight', '"Pitani molunjika" = go straight: the market is ahead.', "« Pitani molunjika » = allez tout droit : le marché est devant.")),
    (6, road(None, 'Pitani kumanja!', 'right', '"Kumanja" = to the right: the school.', "« Kumanja » = à droite : l'école.")),
    (9, road(None, 'Pitani kumanzere!', 'left', '"Kumanzere" = to the left: home.', "« Kumanzere » = à gauche : la maison.")),
    (12, road(None, 'Bwererani!', 'back', '"Bwererani" = go back, return.', "« Bwererani » = faites demi-tour, revenez.")),
    (15, ball(None, 'Ika mpira pa mpando!', 'elu', '"Pa" = on: pa mpando = on the chair. (ika = put, mpira = ball)', "« Pa » = sur : pa mpando = sur la chaise. (ika = mets, mpira = ballon)")),
    (17, ball(None, 'Ika mpira pansi pa mpando!', 'okpuru', '"Pansi pa" = under.', "« Pansi pa » = sous.")),
    (19, ball(None, 'Ika mpira mu bokosi!', 'ime', '"Mu" = in: mu bokosi = in the box.', "« Mu » = dans : mu bokosi = dans le coffre.")),
    (20, ball(None, 'Ika mpira pambali pa mpando!', 'akuku', '"Pambali pa" = beside.', "« Pambali pa » = à côté de.")),
])

L5 = revision('ny-l5-', [L1, L2, L3, L4])

L6 = day('ny-l6-', [
    (1, m(None, '7 in the morning. Kondwani greets you. What does he say?', '7 h du matin. Kondwani te salue. Que dit-il ?', 'Good morning',
          TIMES_EN, TIMES_FR,
          ex='"Mwadzuka bwanji?" = how did you wake up? It IS the morning greeting. You answer "Ndadzuka bwino".',
          exf="« Mwadzuka bwanji ? » = comment vous êtes-vous réveillé ? C'EST le bonjour du matin. Tu réponds « Ndadzuka bwino ».",
          talk=talk('ugo', 'Mwadzuka bwanji?', True, 'Ndadzuka bwino!'))),
    (3, ty(None, 'Greet Kondwani in the morning: ask how he woke up.', "Salue Kondwani le matin : demande-lui comment il s'est réveillé.", 'Mwadzuka bwanji?',
           '"Mwadzuka bwanji?" = how did you wake up? (mu- = you, dzuka = wake up, bwanji = how)', "« Mwadzuka bwanji ? » = comment vous êtes-vous réveillé ?")),
    (5, m(None, '1 pm. Chikondi is back from the market. What does she say?', '13 h. Chikondi revient du marché. Que dit-elle ?', 'Good afternoon', TIMES_EN, TIMES_FR,
          ex='"Mwaswera bwanji?" = how have you spent the day? The afternoon greeting.', exf="« Mwaswera bwanji ? » = comment avez-vous passé la journée ? Le bonjour de l'après-midi.",
          talk=talk('woman', 'Mwaswera bwanji?', True, 'Ndaswera bwino!'))),
    (7, m(None, 'You bump into Kondwani at the borehole. What do you say?', 'Tu bouscules Kondwani au forage. Que dis-tu ?', 'Pepani',
          ['Pepani', 'Moni', 'Inde', 'Tiyeni'],
          ex='"Pepani" = sorry.', exf="« Pepani » = pardon, désolé.")),
    (9, m(None, 'Chikondi is thirsty. What does she ask?', 'Chikondi a soif. Que demande-t-elle ?', 'Please give me water',
          ['Please give me water', 'Where is the water?', 'Thank you for the water', 'I am going home'],
          ["S'il te plaît, donne-moi de l'eau", "Où est l'eau ?", "Merci pour l'eau", 'Je rentre à la maison'],
          ex='"Chonde, ndipatseni madzi": ndipatseni = give me, madzi = water.', exf="« Chonde, ndipatseni madzi » : ndipatseni = donnez-moi, madzi = eau.",
          talk=talk('woman', 'Chonde, ndipatseni madzi.', False, 'Zikomo!'))),
    (11, ty(None, 'Chikondi shares her groundnuts with you. Type thank you.', "Chikondi partage ses arachides avec toi. Écris merci.",
            'Zikomo', '"Zikomo" = thank you; "Zikomo kwambiri" = thank you very much.', "« Zikomo » = merci ; « Zikomo kwambiri » = merci beaucoup.")),
    (13, m(None, '6 pm. Agogo Banda, the elder, greets you. What does he say?', "18 h. Agogo Banda, l'ancien, te salue. Que dit-il ?",
           'Good evening, my child', ['Good evening, my child', 'Good night, my friend', 'Thank you, my father', 'Welcome to my house'],
           ['Bonsoir, mon enfant', 'Bonne nuit, mon ami', 'Merci, mon père', 'Bienvenue chez moi'],
           ex='"Madzulo abwino, mwana wanga" = good evening, my child. You answer "Madzulo abwino, Agogo!"',
           exf="« Madzulo abwino, mwana wanga » = bonsoir, mon enfant. Tu réponds « Madzulo abwino, Agogo ! »",
           talk=talk('elder', 'Madzulo abwino, mwana wanga.', True, 'Madzulo abwino, Agogo!'))),
    (15, when(None, 'Kondwani is going to bed. What do you wish him?', 'Kondwani va se coucher. Que lui souhaites-tu ?', 'Gonani bwino',
              'Mwadzuka bwanji = morning, Mwaswera bwanji = afternoon, Madzulo abwino = evening, Gonani bwino = sleep well, good night.',
              "Mwadzuka bwanji = le matin, Mwaswera bwanji = l'après-midi, Madzulo abwino = le soir, Gonani bwino = dormez bien, bonne nuit.")),
    (18, m(None, '9 pm. Chikondi goes home to sleep. What does she say?', '21 h. Chikondi rentre dormir. Que dit-elle ?', 'Good night', TIMES_EN, TIMES_FR,
           ex='"Gonani bwino" = sleep well, good night. You answer "Inunso!" = you too.', exf="« Gonani bwino » = dormez bien, bonne nuit. Tu réponds « Inunso ! » = vous aussi.",
           talk=talk('woman', 'Gonani bwino!', True, 'Inunso!'))),
    (20, m(None, 'Chikondi says "Tionana mawa." What does it mean?', "Chikondi dit « Tionana mawa. » Qu'est-ce que ça veut dire ?",
           'See you tomorrow', ['See you tomorrow', 'Good morning', 'Come here', 'Sit down'],
           ['À demain', 'Bonjour', 'Viens ici', 'Assieds-toi'], ex='"Tionana" = we will see each other, "mawa" = tomorrow.',
           exf="« Tionana » = nous nous verrons, « mawa » = demain.", talk=talk('woman', 'Tionana mawa!', True, 'Inde!'))),
], [L1, L2, L4])

L7 = boss('ny-l7-',
          ty(None, 'The elder tests you. Tell him YOUR name: "Dzina langa ndi…"', "L'ancien te met à l'épreuve. Dis-lui TON prénom : « Dzina langa ndi… »",
             'Dzina langa ndi …', 'Dzina langa ndi… = My name is …', "Dzina langa ndi… = Je m'appelle …",
             acceptPrefix='Dzina langa ndi', talk=talk('elder', 'Moni, mwana wanga! Dzina lanu ndani?', True, 'Zabwino kwambiri, {name}!')),
          m(None, 'The elder is happy with you. What does "Mwachita bwino" mean?', "L'ancien est content. Que veut dire « Mwachita bwino » ?",
            'You did well', ['You did well', 'Go home', 'Sit down', 'Come back tomorrow'],
            ['Tu as bien fait', 'Rentre chez toi', 'Assieds-toi', 'Reviens demain'],
            ex='"Mwachita bwino" = you have done well (mu- = you, chita = do). Now you are a child of the village: Mwana wa mudzi!',
            exf="« Mwachita bwino » = vous avez bien fait. Te voilà enfant du village : Mwana wa mudzi !",
            talk=talk('elder', 'Mwachita bwino, mwana wanga!', True)),
          [L1, L2, L3, L4], L6)

S1 = [('ny-lesson-1', 'Moni! Meet Kondwani and Chikondi', 'Moni ! Rencontre Kondwani et Chikondi', L1),
      ('ny-lesson-2', "In Chikondi's room: open, close, light", "Dans la chambre de Chikondi : ouvrir, fermer, allumer", L2),
      ('ny-lesson-3', 'Zabwino, ndikumva: the sounds of Chichewa', 'Zabwino, ndikumva : les sons du chichewa', L3),
      ('ny-lesson-4', 'Msika uli kuti? Finding the way', 'Msika uli kuti ? Trouver le chemin', L4),
      ('ny-lesson-5', 'Revision: the greetings chest', 'Révision : le coffre des salutations', L5),
      ('ny-lesson-6', 'Mwadzuka bwanji! A day in the village', 'Mwadzuka bwanji ! Une journée au village', L6),
      ('ny-lesson-7', "Agogo's test", "L'épreuve d'Agogo", L7)]

# ══ Section 2: greetings through the day (Igbo: morning / afternoon / evening + night / today-tomorrow-yesterday) ══
A = 'ny-s1b1-'
B1 = topic(A, [
    ('Mmawa', 'Morning', 'Le matin', None, None),
    ('Mwadzuka bwanji?', 'How did you wake up? (good morning)', "Comment vous êtes-vous réveillé ? (bonjour)", '"Mwa-dzuka" = you woke up, "bwanji" = how: the morning greeting.',
     "« Mwa-dzuka » = vous vous êtes réveillé, « bwanji » = comment : le bonjour du matin."),
    ('Ndadzuka bwino', 'I woke up well', 'Je me suis bien réveillé', None, None),
    ('Zabwino kwambiri', 'Very good', 'Très bien', '"Kwambiri" = very, a lot.', "« Kwambiri » = très, beaucoup."),
    ('Ayi', 'No', 'Non', None, None),
    ('Inde', 'Yes', 'Oui', None, None),
], [
    (1, m(None, 'Dawn by the lake. Kondwani comes out of his house. What does he ask?', "L'aube au bord du lac. Kondwani sort de sa maison. Que demande-t-il ?",
          'How did you wake up?', ['How did you wake up?', 'Are you hungry?', 'Where are you going?', 'Who are you?'],
          ["Comment t'es-tu réveillé ?", 'Tu as faim ?', 'Où vas-tu ?', 'Qui es-tu ?'],
          talk=talk('ugo', 'Mwadzuka bwanji?', True, 'Ndadzuka bwino!'))),
    (4, room(None, 'Dzuwa latuluka. Zimitsa nyali.', 'lamp', 'closed', 'on', '"Dzuwa latuluka" = the sun is out. Zimitsa nyali = put out the lamp.',
             "« Dzuwa latuluka » = le soleil est levé. Zimitsa nyali = éteins la lampe.")),
    (7, room(None, 'Chonde, tsegula chitseko.', 'door', 'closed', 'off', 'Morning air: open the door.', "L'air du matin : ouvre la porte.")),
    (10, m(None, 'You did NOT wake up well. What can you answer?', "Tu ne t'es PAS bien réveillé. Que peux-tu répondre ?", 'Ayi, sindinadzuke bwino',
           ['Ayi, sindinadzuke bwino', 'Inde, ndadzuka bwino', 'Zikomo', 'Gonani bwino'],
           ex='"Ayi" = no, and "si-" makes it NOT: sindinadzuke bwino = I did not wake up well.',
           exf="« Ayi » = non, et « si- » rend la phrase négative : sindinadzuke bwino = je ne me suis pas bien réveillé.")),
    (13, act(None, 'Mwadzuka bwanji, mwana wanga. Khalani pansi.', 'sit', 'elder', ['stand', 'come', 'water'],
             'The elder greets you and says "Khalani pansi" = sit down (polite).', "L'ancien te salue et dit « Khalani pansi » = asseyez-vous.")),
    (16, ty(None, 'Answer the elder: very good.', "Réponds à l'ancien : très bien.", 'Zabwino kwambiri',
            talk=talk('elder', 'Muli bwanji lero?', False, 'Zabwino!'))),
])

A = 'ny-s1b2-'
B2 = topic(A, [
    ('Masana', 'Afternoon, midday', "L'après-midi, midi", None, None),
    ('Mwaswera bwanji?', 'How was your day?', "Comment s'est passée votre journée ?", '"Mwaswera bwanji?" = how have you spent the day? An afternoon and evening greeting.',
     "« Mwaswera bwanji ? » = comment avez-vous passé la journée ? Une salutation de l'après-midi et du soir."),
    ('Kukutentha', 'It is hot', 'Il fait chaud', None, None),
    ('Bwerani kuno', 'Come here', 'Venez ici', '"Bwerani" = come (polite), "kuno" = here.', "« Bwerani » = venez, « kuno » = ici."),
    ('Bweretsani madzi', 'Bring water', "Apportez de l'eau", '"Bweretsani" = bring (polite).', "« Bweretsani » = apportez."),
    ('Pumulani', 'Rest', 'Reposez-vous', '"Pumulani" = rest (polite, to an elder).', "« Pumulani » = reposez-vous (poli)."),
], [
    (1, m(None, 'Midday heat. Chikondi comes in from the sun. What does she say?', 'La chaleur de midi. Chikondi rentre du soleil. Que dit-elle ?',
          'How was your day? It is hot!', ['How was your day? It is hot!', 'Good morning! It is cold!', 'Good night! It is late!', 'Goodbye! It is raining!'],
          ['Comment va la journée ? Il fait chaud !', 'Bonjour ! Il fait froid !', 'Bonne nuit ! Il est tard !', 'Au revoir ! Il pleut !'],
          talk=talk('woman', 'Mwaswera bwanji? Kukutentha!', True, 'Ndaswera bwino!'))),
    (5, m(None, 'Agogo is in the shade. Kondwani says "Agogo, pumulani." What does it mean?', "Agogo est à l'ombre. Kondwani dit « Agogo, pumulani. » Qu'est-ce que ça veut dire ?",
          'Rest, grandparent', ['Rest, grandparent', 'Get up, grandparent', 'Eat, grandparent', 'Go home, grandparent'],
          ['Reposez-vous, grand-parent', 'Levez-vous, grand-parent', 'Mangez, grand-parent', 'Rentrez, grand-parent'],
          ex='"Pumulani" = rest (polite); "Agogo" = grandparent, the respectful word for any old person.', exf="« Pumulani » = reposez-vous ; « Agogo » = grand-parent.")),
    (11, act(None, 'Bwerani kuno!', 'come', 'woman', ['sit', 'stand', 'basket'], '"Bwerani kuno" = come here.', "« Bwerani kuno » = venez ici.")),
    (14, act(None, 'Chonde, bweretsani madzi.', 'water', 'woman', ['sit', 'come', 'basket'], '"Bweretsani madzi" = bring water.', "« Bweretsani madzi » = apportez de l'eau.")),
    (17, m(None, '2 pm. You meet Kondwani on the path. Which greeting fits?', '14 h. Tu croises Kondwani sur le chemin. Quelle salutation convient ?', 'Mwaswera bwanji',
           ['Mwaswera bwanji', 'Mwadzuka bwanji', 'Gonani bwino', 'Tionana mawa'])),
])

A = 'ny-s1b3-'
B3 = topic(A, [
    ('Madzulo', 'Evening', 'Le soir', None, None),
    ('Usiku', 'Night', 'La nuit', None, None),
    ('Gonani bwino', 'Good night', 'Bonne nuit', '"Gonani bwino" = sleep well: good night.', "« Gonani bwino » = dormez bien : bonne nuit."),
    ('Kwada', 'It is dark', 'Il fait sombre', '"Kwada" = it has got dark.', "« Kwada » = il fait déjà sombre."),
    ('Ndatopa', 'I am tired', 'Je suis fatigué', None, None),
    ('Inunso', 'You too', 'Vous aussi', '"Inunso" = you too (polite); "iwenso" to a friend.', "« Inunso » = vous aussi ; « iwenso » à un ami."),
], [
    (2, room(None, 'Kwada. Yatsa nyali.', 'lamp', 'open', 'off', '"Kwada" = it is dark. Yatsa nyali = light the lamp.',
             "« Kwada » = il fait sombre. Yatsa nyali = allume la lampe.")),
    (6, m(None, 'Kondwani yawns: "Ndatopa." How is he?', 'Kondwani bâille : « Ndatopa. » Comment va-t-il ?', 'He is tired',
          ['He is tired', 'He is hungry', 'He is happy', 'He is lost'], ['Il est fatigué', 'Il a faim', 'Il est content', 'Il est perdu'],
          talk=talk('ugo', 'Ndatopa.', False))),
    (9, room(None, 'Tseka chitseko. Gonani bwino!', 'door', 'open', 'on', 'Night: close the door, then "Gonani bwino" = good night.',
             "La nuit : ferme la porte, puis « Gonani bwino » = bonne nuit.")),
    (12, m(None, 'Chikondi says "Gonani bwino!" What do you answer?', 'Chikondi dit « Gonani bwino ! » Que réponds-tu ?', 'Inunso',
           ['Inunso', 'Mwadzuka bwanji', 'Mwaswera bwanji', 'Pepani'], talk=talk('woman', 'Gonani bwino!', True, 'Inunso!'))),
    (16, when(None, '6 pm. You meet Chikondi at the borehole. What do you say?', '18 h. Tu croises Chikondi au forage. Que dis-tu ?', 'Madzulo abwino',
              'Evening: Madzulo abwino. Going to bed: Gonani bwino.', "Le soir : Madzulo abwino. Au coucher : Gonani bwino.")),
])

A = 'ny-s1b4-'
B4 = topic(A, [
    ('Lero', 'Today', "Aujourd'hui", None, None),
    ('Mawa', 'Tomorrow', 'Demain', None, None),
    ('Dzulo', 'Yesterday', 'Hier', None, None),
    ('Tionana', 'We will see each other', 'Nous nous verrons', '"Ti-onana" = we see each other.', "« Ti-onana » = nous nous voyons."),
    ('Tiyeni', "Let's go", 'Allons-y', None, None),
    ('Dengu', 'Basket', 'Panier', None, None),
], [
    (1, m(None, 'Kondwani says "Tionana mawa!" When will you meet?', 'Kondwani dit « Tionana mawa ! » Quand vous verrez-vous ?', 'Tomorrow',
          ['Tomorrow', 'Today', 'Tonight', 'Never'], ['Demain', "Aujourd'hui", 'Ce soir', 'Jamais'],
          ex='"Mawa" = tomorrow.', exf="« Mawa » = demain.",
          talk=talk('ugo', 'Tionana mawa!', True, 'Inde!'))),
    (5, m(None, '"Dzulo ndinapita kumsika." When did it happen?', '« Dzulo ndinapita kumsika. » Quand est-ce arrivé ?', 'Yesterday',
          ['Yesterday', 'Today', 'Tonight', 'Every day'], ['Hier', "Aujourd'hui", 'Ce soir', 'Chaque jour'],
          ex='"Dzulo" = yesterday; "ndinapita" = I went; "kumsika" = to the market.',
          exf="« Dzulo » = hier ; « ndinapita » = je suis allé ; « kumsika » = au marché.")),
    (10, act(None, 'Chonde, nyamula dengu.', 'basket', 'woman', ['sit', 'come', 'water'],
             '"Nyamula" = carry, "dengu" = basket.', "« Nyamula » = porte, « dengu » = panier.")),
    (14, m(None, 'Which word means "today"?', "Quel mot veut dire « aujourd'hui » ?", 'Lero', ['Lero', 'Mawa', 'Dzulo', 'Usiku'])),
    (18, act(None, 'Imirira! Tiyeni.', 'stand', 'ugo', ['sit', 'come', 'yam'],
             '"Imirira" = stand up, "tiyeni" = let us go.', "« Imirira » = lève-toi, « tiyeni » = allons-y.")),
])

B5 = revision('ny-s1b5-', [B1, B2, B3, B4])

B6 = day('ny-s1b6-', [
    (1, m(None, 'Morning. Kondwani asks "Mwadzuka bwanji?" What do you answer?', 'Le matin. Kondwani demande « Mwadzuka bwanji ? » Que réponds-tu ?', 'Ndadzuka bwino',
          ['Ndadzuka bwino', 'Gonani bwino', 'Madzulo abwino', 'Pepani'], talk=talk('ugo', 'Mwadzuka bwanji?', True, 'Zabwino!'))),
    (4, room(None, 'Dzuwa latuluka. Zimitsa nyali.', 'lamp', 'open', 'on', 'The sun is out: put out the lamp.', "Le soleil est levé : éteins la lampe.")),
    (7, act(None, 'Mwana wanga, chonde, bweretsani madzi.', 'water', 'elder', ['sit', 'come', 'yam'], 'The elder asks for water.', "L'ancien demande de l'eau.")),
    (10, when(None, '1 pm: Chikondi comes by.', '13 h : Chikondi passe.', 'Mwaswera bwanji', talk=talk('woman', 'Mwaswera bwanji!', True))),
    (13, when(None, '7 pm: Agogo Banda walks past.', '19 h : Agogo Banda passe.', 'Madzulo abwino')),
    (16, room(None, 'Kwada. Yatsa nyali.', 'lamp', 'closed', 'off', 'It is dark: light the lamp.', "Il fait sombre : allume la lampe.")),
    (19, m(None, 'Night. Chikondi says "Gonani bwino!" What do you answer?', 'La nuit. Chikondi dit « Gonani bwino ! » Que réponds-tu ?', 'Inunso',
           ['Inunso', 'Mwadzuka bwanji', 'Mwaswera bwanji', 'Pepani'], talk=talk('woman', 'Gonani bwino!', True))),
], [B1, B2, B3, B4])

B7 = boss('ny-s1b7-',
          m(None, 'The greetings test. Agogo Banda says "Mwadzuka bwanji!" What is the best answer?', "L'épreuve des salutations. Agogo Banda dit « Mwadzuka bwanji ! » Quelle est la meilleure réponse ?",
            'Ndadzuka bwino, Agogo', ['Ndadzuka bwino, Agogo', 'Ndadzuka bwino, mnzanga', 'Gonani bwino', 'Ayi'], talk=talk('elder', 'Mwadzuka bwanji!', True, 'Zabwino!'),
            ex='He is an elder, so add "Agogo" (grandparent). "Mnzanga" (my friend) is for someone your age.',
            exf="C'est un ancien, alors ajoute « Agogo » (grand-parent). « Mnzanga » (mon ami) est pour quelqu'un de ton âge."),
          m(None, 'The elder nods: "Mukudziwa kupereka moni!" What does he say?', "L'ancien hoche la tête : « Mukudziwa kupereka moni ! » Que dit-il ?", 'You know how to greet!',
            ['You know how to greet!', 'You are late!', 'Go to school!', 'Bring water!'],
            ['Tu sais saluer !', 'Tu es en retard !', "Va à l'école !", "Apporte de l'eau !"],
            ex='"Mukudziwa" = you know, "kupereka moni" = to give greetings.', exf="« Mukudziwa » = vous savez, « kupereka moni » = saluer.",
            talk=talk('elder', 'Mukudziwa kupereka moni!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('ny-s1b-1', 'Mmawa: the morning', 'Mmawa : le matin', B1),
      ('ny-s1b-2', 'Masana: the afternoon', "Masana : l'après-midi", B2),
      ('ny-s1b-3', 'Madzulo, usiku: evening and night', 'Madzulo, usiku : le soir et la nuit', B3),
      ('ny-s1b-4', 'Lero, mawa, dzulo: today, tomorrow, yesterday', "Lero, mawa, dzulo : aujourd'hui, demain, hier", B4),
      ('ny-s1b-5', 'Revision: the greetings chest', 'Révision : le coffre des salutations', B5),
      ('ny-s1b-6', 'Tsiku lonse: a day of greetings', 'Tsiku lonse : une journée de salutations', B6),
      ('ny-s1b-7', 'The greetings test', "L'épreuve des salutations", B7)]

# ══ Section 3: formal and everyday (Igbo: Kedụ vs Ndewo / greeting elders / a group / the family / visit / test) ══
A = 'ny-s1c1-'
C1 = topic(A, [
    ('Uli bwanji?', 'How are you? (to a friend)', 'Comment ça va ? (à un ami)', '"Uli bwanji?" = how are you? to a friend your age. "Muli bwanji?" is polite: for elders and for many.',
     "« Uli bwanji ? » = comment ça va ? à un ami de ton âge. « Muli bwanji ? » est poli : pour les anciens et pour plusieurs."),
    ('Kaya iwe?', 'And you? (to a friend)', 'Et toi ? (à un ami)', None, None),
    ('Ndili bwino, kaya inu?', 'I am fine, and you?', 'Je vais bien, et vous ?', 'The polite answer: you are fine, and you ask back.', "La réponse polie : tu vas bien, et tu retournes la question."),
    ('Kwanthawi yaitali', 'Long time no see', 'Ça fait longtemps', '"Kwanthawi yaitali" = it has been a long time.', "« Kwanthawi yaitali » = ça fait longtemps."),
    ('Mnzanga', 'My friend', 'Mon ami', None, None),
    ('Mwana wanga', 'My child', 'Mon enfant', None, None),
], [
    (1, m(None, 'Kondwani, your friend, calls out to you. What is he asking?', 'Kondwani, ton ami, te lance un mot. Que demande-t-il ?', 'How are you?',
          ['How are you?', 'Where are you?', 'Are you hungry?', 'Who is that?'], ['Comment ça va ?', 'Où es-tu ?', 'Tu as faim ?', "C'est qui ?"],
          talk=talk('ugo', 'Moni mnzanga! Uli bwanji?', True, 'Ndili bwino!'))),
    (4, m(None, 'How do you greet an older man politely?', 'Comment salues-tu poliment un homme plus âgé ?', 'Muli bwanji, Bambo',
          ['Muli bwanji, Bambo', 'Uli bwanji?', 'Moni, mnzanga', 'Inunso'],
          ex='"Uli bwanji?" is for friends. For an older person: "Muli bwanji, Bambo" or "Muli bwanji, Mayi".',
          exf="« Uli bwanji ? » est pour les amis. Pour une personne plus âgée : « Muli bwanji, Bambo » ou « Muli bwanji, Mayi ».")),
    (8, m(None, 'You have not seen Chikondi for weeks. What does she say?', "Tu n'as pas vu Chikondi depuis des semaines. Que dit-elle ?", 'Long time no see!',
          ['Long time no see!', 'See you tomorrow!', 'Good night!', 'Sit down!'], ['Ça fait longtemps !', 'À demain !', 'Bonne nuit !', 'Assieds-toi !'],
          talk=talk('woman', 'Moni! Kwanthawi yaitali!', True, 'Inde!'))),
    (12, ty(None, 'Agogo asks "Muli bwanji?" Answer: I am fine, and you?', 'Agogo demande « Muli bwanji ? » Réponds : je vais bien, et vous ?', 'Ndili bwino, kaya inu?',
            talk=talk('elder', 'Muli bwanji, mwana wanga?', False))),
    (16, act(None, 'Moni, mwana wanga. Khalani pansi.', 'sit', 'elder', ['stand', 'come', 'water'], '"Mwana wanga" = my child: elders call young people this. "Khalani pansi" = sit down.',
             "« Mwana wanga » = mon enfant : les anciens appellent ainsi les jeunes. « Khalani pansi » = asseyez-vous.")),
])

A = 'ny-s1c2-'
C2 = topic(A, [
    ('Bambo', 'Father, sir', 'Père, monsieur', None, None),
    ('Mayi', 'Mother, madam', 'Mère, madame', '"Mayi" = mother; also how you greet any older woman.', "« Mayi » = mère ; aussi pour saluer toute femme plus âgée."),
    ('Agogo', 'Grandparent', 'Grand-parent', '"Agogo" = grandfather or grandmother, and the respect word for any old person.', "« Agogo » = grand-père ou grand-mère, et le mot de respect pour toute personne âgée."),
    ('Mchimwene', 'Brother', 'Frère', None, None),
    ('Mlongo', 'Sister', 'Sœur', None, None),
    ('Kugwada', 'Kneeling (to greet)', "S'agenouiller (pour saluer)", '"Kugwada" = to kneel: young people bend the knee to greet elders.',
     "« Kugwada » = s'agenouiller : les jeunes plient le genou pour saluer les anciens."),
], [
    (1, m(None, 'An older woman greets you: "Moni!" What do you answer?', 'Une femme plus âgée te salue : « Moni ! » Que réponds-tu ?', 'Moni, Mayi',
          ['Moni, Mayi', 'Moni, mnzanga', 'Moni, Bambo', 'Zikomo'],
          ex='Add who greeted you: an older woman = "Mayi".', exf="Ajoute qui t'a salué : une femme plus âgée = « Mayi »."),
     ),
    (4, m(None, "Kondwani's father greets you: \"Mwaswera bwanji!\" What do you answer?", 'Le père de Kondwani te salue : « Mwaswera bwanji ! » Que réponds-tu ?', 'Ndaswera bwino, Bambo',
          ['Ndaswera bwino, Bambo', 'Ndaswera bwino, Mayi', 'Ndaswera bwino, mnzanga', 'Gonani bwino'])),
    (8, m(None, 'Agogo Banda greets you. What do you answer?', 'Agogo Banda te salue. Que réponds-tu ?', 'Madzulo abwino, Agogo',
          ['Madzulo abwino, Agogo', 'Madzulo abwino, mnzanga', 'Inunso', 'Pepani'], talk=talk('elder', 'Madzulo abwino, mwana wanga!', True, 'Zabwino!'))),
    (12, m(None, 'You are sitting and Agogo walks in. What do you do?', 'Tu es assis et Agogo entre. Que fais-tu ?', 'Bend the knee and greet',
           ['Bend the knee and greet', 'Stay seated, say nothing', 'Leave the room', 'Call them by their first name'],
           ['Plier le genou et saluer', 'Rester assis sans rien dire', 'Quitter la pièce', 'Dire leur prénom'],
           ex='Young people bend the knee (kugwada), clap softly and greet: "Moni, Agogo".',
           exf="Les jeunes plient le genou (kugwada), tapent doucement des mains et saluent : « Moni, Agogo »."),
     ),
    (16, m(None, 'You hand Agogo a cup. How do you give it?', 'Tu tends une tasse à Agogo. Comment la donnes-tu ?', 'With both hands',
           ['With both hands', 'With the left hand', 'You throw it', 'You leave it on the floor'],
           ['Avec les deux mains', 'Avec la main gauche', 'Tu la lances', 'Tu la poses par terre'],
           ex='Give and take with both hands, or the right hand with the left touching the right arm, to show respect.',
           exf="Donne et prends avec les deux mains, ou la main droite avec la gauche sur le bras droit, par respect.")),
])

A = 'ny-s1c3-'
C3 = topic(A, [
    ('Moni nonse', 'Hello everyone', 'Bonjour à tous', '"Nonse" = all of you.', "« Nonse » = vous tous."),
    ('Muli bwanji nonse?', 'How are you all?', 'Comment allez-vous tous ?', None, None),
    ('Tili bwino', 'We are fine', 'Nous allons bien', '"Ti-" = we: tili bwino = we are fine.', "« Ti- » = nous : tili bwino = nous allons bien."),
    ('Ndikupita', 'I am off, I am going', "Je m'en vais", None, None),
    ('Pitani bwino', 'Go well, goodbye', 'Allez bien, au revoir', '"Pitani bwino" = go well: said to the one who leaves.', "« Pitani bwino » = allez bien : à celui qui part."),
    ('Tsalani bwino', 'Stay well, goodbye', 'Restez bien, au revoir', '"Tsalani bwino" = stay well: said by the one who leaves.', "« Tsalani bwino » = restez bien : dit par celui qui part."),
    ('Takulandirani', 'Welcome', 'Bienvenue', '"Takulandirani" = we have received you: welcome.', "« Takulandirani » = nous vous avons reçu : bienvenue."),
], [
    (1, m(None, 'Agogo asks the group "Muli bwanji nonse?" What do you all answer?', 'Agogo demande au groupe « Muli bwanji nonse ? » Que répondez-vous tous ?', 'Tili bwino',
          ['Tili bwino', 'Ndili bwino', 'Gonani bwino', 'Inunso'], talk=talk('elder', 'Moni nonse! Muli bwanji nonse?', True, 'Zabwino!'))),
    (5, ty(None, 'Greet a room of people.', 'Salue une pièce pleine de monde.', 'Moni nonse')),
    (9, m(None, 'Chikondi says "Ndikupita." What is happening?', 'Chikondi dit « Ndikupita. » Que se passe-t-il ?', 'She is leaving',
          ['She is leaving', 'She is arriving', 'She is eating', 'She is sleeping'], ['Elle part', 'Elle arrive', 'Elle mange', 'Elle dort'],
          talk=talk('woman', 'Ndikupita.', True, 'Pitani bwino!'))),
    (13, m(None, "You are leaving Agogo's home. What do you say?", "Tu quittes la maison d'Agogo. Que dis-tu ?", 'Tsalani bwino',
           ['Tsalani bwino', 'Pitani bwino', 'Takulandirani', 'Mwadzuka bwanji'],
           ex='The one who leaves says "Tsalani bwino" (stay well); the one who stays answers "Pitani bwino" (go well).',
           exf="Celui qui part dit « Tsalani bwino » (restez bien) ; celui qui reste répond « Pitani bwino » (allez bien).")),
    (17, m(None, 'Kondwani is back from Lilongwe. What do you say?', 'Kondwani revient de Lilongwe. Que dis-tu ?', 'Takulandirani',
           ['Takulandirani', 'Pitani bwino', 'Gonani bwino', 'Pepani'], talk=talk('ugo', 'Ndabwera!', True, 'Takulandirani!'),
           ex='"Takulandirani" = welcome. "Ndabwera" = I have come back.', exf="« Takulandirani » = bienvenue. « Ndabwera » = je suis revenu.")),
])

A = 'ny-s1c4-'
C4 = topic(A, [
    ('Banja', 'Family', 'Famille', None, None),
    ('Banja lanu lili bwanji?', 'How is your family?', 'Comment va votre famille ?', None, None),
    ('Amayi anu', 'Your mother', 'Votre mère', '"Amayi" = mother (respectful), "anu" = your.', "« Amayi » = mère (respectueux), « anu » = votre."),
    ('Moni kwa amayi anu', 'Greetings to your mother', 'Bonjour à votre mère', '"Moni kwa…" = greetings to…', "« Moni kwa… » = bonjour à…"),
    ('Pepani', 'Sorry', 'Pardon, désolé', None, None),
    ('Mwana', 'Child', 'Enfant', None, None),
], [
    (1, m(None, 'Agogo asks you something. What does he want to know?', 'Agogo te demande quelque chose. Que veut-il savoir ?', 'How your family is',
          ['How your family is', 'Your name', 'Where the market is', 'If you are hungry'],
          ['Comment va ta famille', 'Ton nom', 'Où est le marché', 'Si tu as faim'],
          talk=talk('elder', 'Banja lanu lili bwanji?', False, 'Zabwino!'))),
    (5, m(None, 'Chikondi says goodbye: "Moni kwa amayi anu!" What does she ask?', 'Chikondi dit au revoir : « Moni kwa amayi anu ! » Que demande-t-elle ?',
          'To greet your mother for her', ['To greet your mother for her', 'To call your mother', 'To bring your mother', 'To thank your mother'],
          ['De saluer ta mère de sa part', "D'appeler ta mère", "D'amener ta mère", 'De remercier ta mère'],
          talk=talk('woman', 'Moni kwa amayi anu!', True, 'Inde!'))),
    (9, m(None, 'Kondwani falls and hurts his knee. What do you say?', 'Kondwani tombe et se fait mal au genou. Que dis-tu ?', 'Pepani',
          ['Pepani', 'Takulandirani', 'Moni', 'Tiyeni'], ex='"Pepani" = sorry: for your own mistake, and when someone is hurt.',
          exf="« Pepani » = désolé : pour ta propre erreur, et quand quelqu'un a mal.", talk=talk('ugo', 'Mayo!', False, 'Pepani!'))),
    (13, m(None, 'Which word means "family"?', 'Quel mot veut dire « famille » ?', 'Banja', ['Banja', 'Mwana', 'Dengu', 'Msika'])),
    (17, act(None, 'Chonde, bweretsani madzi, mwana wanga.', 'water', 'elder', ['sit', 'stand', 'come'], 'Bring the elder water, with both hands.',
             "Apporte de l'eau à l'ancien, avec les deux mains.")),
])

C5 = revision('ny-s1c5-', [C1, C2, C3, C4])

C6 = day('ny-s1c6-', [
    (1, m(None, "You arrive at Agogo Banda's home in the morning. What do you say?", "Tu arrives chez Agogo Banda le matin. Que dis-tu ?", 'Mwadzuka bwanji, Agogo',
          ['Mwadzuka bwanji, Agogo', 'Gonani bwino, Agogo', 'Pitani bwino, Agogo', 'Pepani, Agogo'], talk=talk('elder', 'Takulandirani, mwana wanga!', True))),
    (4, act(None, 'Khalani pansi, mwana wanga.', 'sit', 'elder', ['stand', 'come', 'water'], '"Khalani pansi" = sit down.', "« Khalani pansi » = asseyez-vous.")),
    (7, m(None, 'An older woman comes in: "Moni!" What do you answer?', 'Une femme âgée entre : « Moni ! » Que réponds-tu ?', 'Moni, Mayi',
          ['Moni, Mayi', 'Moni, Bambo', 'Moni, mnzanga', 'Pepani'])),
    (10, act(None, 'Chonde, bweretsani madzi.', 'water', 'elder', ['sit', 'come', 'yam'], 'Bring the elder water, with both hands.', "Apporte de l'eau à l'ancien, avec les deux mains.")),
    (13, m(None, 'Agogo tells you his leg hurts. What do you say?', 'Agogo te dit que sa jambe lui fait mal. Que dis-tu ?', 'Pepani, Agogo',
           ['Pepani, Agogo', 'Takulandirani, Agogo', 'Tiyeni, Agogo', 'Mwadzuka bwanji, Agogo'])),
    (16, act(None, 'Imirirani, mwana wanga.', 'stand', 'elder', ['sit', 'come', 'yam'], '"Imirirani" = stand up (polite): it is time to go.', "« Imirirani » = levez-vous : il est l'heure de partir.")),
    (19, m(None, 'You leave. What do you say to Agogo?', 'Tu pars. Que dis-tu à Agogo ?', 'Tsalani bwino, Agogo',
           ['Tsalani bwino, Agogo', 'Takulandirani, Agogo', 'Pepani, Agogo', 'Mwadzuka bwanji, Agogo'])),
], [C1, C2, C3, C4])

C7 = boss('ny-s1c7-',
          m(None, "The elder's respect test. He offers you a plate of food. What do you do?", "L'épreuve du respect. L'ancien t'offre une assiette. Que fais-tu ?",
            'Take it with both hands and say Zikomo', ['Take it with both hands and say Zikomo', 'Grab it with one hand, saying nothing', 'Say Pitani bwino and leave', 'Say Ayi'],
            ['La prendre des deux mains et dire Zikomo', "L'attraper d'une main sans rien dire", 'Dire Pitani bwino et partir', 'Dire Ayi'],
            talk=talk('elder', 'Landirani, mwana wanga.', True, 'Zikomo, Agogo!')),
          m(None, 'The elder smiles: "Ndinu mwana wabwino!" What does it mean?', "L'ancien sourit : « Ndinu mwana wabwino ! » Qu'est-ce que ça veut dire ?", 'You are a good child',
            ['You are a good child', 'You are late', 'You are a drummer', 'You are hungry'],
            ['Tu es un bon enfant', 'Tu es en retard', 'Tu es tambourineur', 'Tu as faim'],
            ex='"Ndinu" = you are (polite), "mwana wabwino" = a good child. That is you now!',
            exf="« Ndinu » = vous êtes, « mwana wabwino » = un bon enfant. C'est toi maintenant !",
            talk=talk('elder', 'Ndinu mwana wabwino!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('ny-s1c-1', 'Uli bwanji? Muli bwanji? Everyday and polite', 'Uli bwanji ? Muli bwanji ? Familier et poli', C1),
      ('ny-s1c-2', 'Bambo, Mayi, Agogo: greeting elders', 'Bambo, Mayi, Agogo : saluer les anciens', C2),
      ('ny-s1c-3', 'Moni nonse: a group, hello and goodbye', 'Moni nonse : un groupe, bonjour et au revoir', C3),
      ('ny-s1c-4', 'Banja lanu? Asking after the family', 'Banja lanu ? Demander des nouvelles de la famille', C4),
      ('ny-s1c-5', 'Revision: the respect chest', 'Révision : le coffre du respect', C5),
      ('ny-s1c-6', 'A visit to Agogo Banda', 'Une visite chez Agogo Banda', C6),
      ('ny-s1c-7', "Agogo's respect test", "L'épreuve du respect d'Agogo", C7)]

if __name__ == '__main__':
    lk.write(START, END, 1, {1: S1, 2: S2, 3: S3})
