"""Yoruba stage 1, Gbàgede ìlú (the town square): 3 sections x 7 lessons (12/11, notes/yoruba-plan.md).
  1 Greetings & introductions   2 Greetings through the day   3 Respect: ẹ and o, kneeling, "Ẹ kú ..."
Re-run:  python art/lessons/yoruba_stage1.py      (sources: art/YORUBA_RESEARCH.md; every line needs native review)"""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('yk', Path(__file__).resolve().parent / 'yoruba_kit.py')
yk = importlib.util.module_from_spec(spec); spec.loader.exec_module(yk)
m, ty, talk, when, room, road, ball, act = yk.m, yk.ty, yk.talk, yk.when, yk.room, yk.road, yk.ball, yk.act
topic, day, revision, boss, TIMES = yk.topic, yk.day, yk.revision, yk.boss, yk.TIMES
START, END = '  // >>> stage-1 (art/lessons/yoruba_stage1.py)', '  // <<< stage-1'

# ══ Section 1: greetings & introductions ════════════════════════════════════════════════════════════════════════
A = 'yo-l1-'
L1 = topic(A, [
    ('Ẹ n lẹ́', 'Hello (polite)', 'Bonjour (poli)',
     '"Ẹ n lẹ́" = hello. "Ẹ" is the polite "you": use it with elders and people you don\'t know.',
     "« Ẹ n lẹ́ » = bonjour. « Ẹ » est le « vous » de politesse : avec les anciens et les inconnus."),
    ('Báwo ni?', 'How are you?', 'Comment ça va ?', '"Báwo ni?" = how is it? The everyday way to ask how someone is.',
     "« Báwo ni ? » = comment est-ce ? La façon courante de demander comment ça va."),
    ('Dáadáa ni', 'I am fine', 'Ça va bien', '"Dáadáa" = well, "ni" = it is: "it is well".', "« Dáadáa » = bien, « ni » = c'est : « c'est bien »."),
    ('Orúkọ', 'Name', 'Nom', None, None),
    ('Kí ni orúkọ rẹ?', 'What is your name?', "Comment tu t'appelles ?", '"Kí ni" = what is, "orúkọ" = name, "rẹ" = your.',
     "« Kí ni » = qu'est-ce que, « orúkọ » = nom, « rẹ » = ton."),
    ('Ẹ kú àbọ̀', 'Welcome', 'Bienvenue', '"Ẹ kú àbọ̀" = welcome, said to someone who has just arrived.',
     "« Ẹ kú àbọ̀ » = bienvenue, à quelqu'un qui vient d'arriver."),
    ('Ó dàbọ̀', 'Goodbye', 'Au revoir', None, None),
], [
    (1, m(None, 'Túndé waves at you. What is he saying?', "Túndé te fait signe. Que dit-il ?", 'Hello',
          ['Hello', 'Goodbye', 'Thank you', 'Sorry'], ['Bonjour', 'Au revoir', 'Merci', 'Pardon'],
          ex='"Ẹ n lẹ́ o!" = hello! The "o" at the end makes it warm and friendly.',
          exf="« Ẹ n lẹ́ o ! » = bonjour ! Le « o » final le rend chaleureux.", talk=talk('ugo', 'Ẹ n lẹ́ o!', True, 'Ẹ n lẹ́!'))),
    (4, m(None, 'Bísí asks you something. What does she want to know?', 'Bísí te demande quelque chose. Que veut-elle savoir ?',
          'How you are', ['How you are', 'Your name', 'Where you live', 'Your age'],
          ['Comment tu vas', 'Ton nom', 'Où tu habites', 'Ton âge'],
          ex='"Báwo ni?" = how are you?', exf="« Báwo ni ? » = comment ça va ?", talk=talk('woman', 'Báwo ni?', False, 'Dáadáa ni!'))),
    (7, ty(None, 'Answer Bísí: tell her you are fine.', "Réponds à Bísí : dis-lui que ça va bien.", 'Dáadáa ni',
           '"Dáadáa ni" = I am fine (it is well).', "« Dáadáa ni » = ça va bien.")),
    (10, m(None, 'What does Túndé ask you?', "Que te demande Túndé ?", 'What is your name?',
           ['What is your name?', 'How are you?', 'Where are you going?', 'How old are you?'],
           ["Comment tu t'appelles ?", 'Comment ça va ?', 'Où vas-tu ?', 'Quel âge as-tu ?'],
           talk=talk('ugo', 'Kí ni orúkọ rẹ?'))),
    (11, ty(None, 'Answer Túndé with YOUR name: "Orúkọ mi ni …"', "Réponds à Túndé avec TON prénom : « Orúkọ mi ni … »",
            'Orúkọ mi ni …', 'Orúkọ mi ni … = My name is …', "Orúkọ mi ni … = Je m'appelle …",
            acceptPrefix='Orúkọ mi ni', talk=talk('ugo', 'Kí ni orúkọ rẹ?', False, 'Ẹ kú àbọ̀, {name}!'))),
    (14, m(None, 'What is Bísí telling you?', "Que te dit Bísí ?", 'Her name', ['Her name', 'Her age', 'Her town', 'Her job'],
           ['Son prénom', 'Son âge', 'Sa ville', 'Son métier'], ex='"Orúkọ mi ni Bísí" = my name is Bísí.',
           exf="« Orúkọ mi ni Bísí » = je m'appelle Bísí.", talk=talk('woman', 'Orúkọ mi ni Bísí.'))),
    (17, m(None, 'In "Orúkọ mi ni Bísí", what does "mi" mean?', "Dans « Orúkọ mi ni Bísí », que veut dire « mi » ?", 'my',
           ['my', 'your', 'her', 'our'], ['mon', 'ton', 'son', 'notre'])),
    (20, m(None, 'Bísí is leaving. What does she say?', "Bísí s'en va. Que dit-elle ?", 'Goodbye',
           ['Goodbye', 'Good morning', 'Welcome', 'Please'], ['Au revoir', 'Bonjour (matin)', 'Bienvenue', "S'il te plaît"],
           talk=talk('woman', 'Ó dàbọ̀!', True, 'Ó dàbọ̀!'))),
])

A = 'yo-l2-'
L2 = topic(A, [
    ('Ilẹ̀kùn', 'Door', 'Porte', None, None),
    ('Fìtílà', 'Lantern', 'Lanterne', None, None),
    ('Yàrá', 'Room', 'Chambre', None, None),
    ('Ṣí', 'Open', 'Ouvrir', None, None),
    ('Tì', 'Close', 'Fermer', None, None),
    ('Tan', 'Light (switch on)', 'Allumer', None, None),
    ('Pa', 'Put out (switch off)', 'Éteindre', None, None),
    ('Jọ̀ọ́', 'Please', "S'il te plaît", '"Jọ̀ọ́" = please (to a friend; "Ẹ jọ̀ọ́" to an elder).',
     "« Jọ̀ọ́ » = s'il te plaît (à un ami ; « Ẹ jọ̀ọ́ » à un ancien)."),
], [
    (2, room(None, 'Jọ̀ọ́, tì ilẹ̀kùn.', 'door', 'open', 'on', '"Tì ilẹ̀kùn" = close the door: tì = close, ilẹ̀kùn = door.',
             "« Tì ilẹ̀kùn » = ferme la porte : tì = fermer, ilẹ̀kùn = porte.")),
    (6, room(None, 'Pa fìtílà.', 'lamp', 'closed', 'on', '"Pa fìtílà" = put out the lantern: pa = put out, fìtílà = lantern.',
             "« Pa fìtílà » = éteins la lanterne : pa = éteindre, fìtílà = lanterne.")),
    (10, room(None, 'Jọ̀ọ́, ṣí ilẹ̀kùn.', 'door', 'closed', 'off', '"Ṣí ilẹ̀kùn" = open the door: ṣí = open.',
              "« Ṣí ilẹ̀kùn » = ouvre la porte : ṣí = ouvrir.")),
    (14, room(None, 'Tan fìtílà.', 'lamp', 'open', 'off', '"Tan fìtílà" = light the lantern: tan = light, switch on.',
              "« Tan fìtílà » = allume la lanterne : tan = allumer.")),
    (17, room(None, 'Tì ilẹ̀kùn, jọ̀ọ́.', 'door', 'open', 'off', '"Jọ̀ọ́" can come first or last: it is still please.',
              "« Jọ̀ọ́ » peut venir au début ou à la fin : c'est toujours s'il te plaît.")),
    (19, m(None, 'Bísí says "Ẹ ṣé!" after you help her. What does it mean?', "Bísí dit « Ẹ ṣé ! » après ton aide. Que veut dire ce mot ?",
           'Thank you', ['Thank you', 'Sorry', 'Goodbye', 'Come here'], ['Merci', 'Pardon', 'Au revoir', 'Viens ici'],
           ex='"Ẹ ṣé" = thank you (polite). To a friend: "O ṣé".', exf="« Ẹ ṣé » = merci (poli). À un ami : « O ṣé ».",
           talk=talk('woman', 'Ẹ ṣé!', False, 'Ẹ ṣé!'))),
])

A = 'yo-l3-'
L3 = topic(A, [
    ('Ọkọ', 'Husband', 'Mari', '"Ọkọ" (middle, middle tone) = husband.', "« Ọkọ » (ton moyen, moyen) = mari."),
    ('Ọkọ̀', 'Vehicle', 'Véhicule', '"Ọkọ̀" (the last tone goes down) = vehicle: a car, a boat.', "« Ọkọ̀ » (le dernier ton descend) = véhicule."),
    ('Ọkọ́', 'Hoe', 'Houe', '"Ọkọ́" (the last tone goes up) = hoe, the farm tool.', "« Ọkọ́ » (le dernier ton monte) = houe."),
    ('Gbọ́', 'Hear, understand', 'Entendre, comprendre', None, None),
    ('Mo gbọ́', 'I understand', 'Je comprends', '"Mo" = I, "gbọ́" = hear / understand.', "« Mo » = je, « gbọ́ » = entendre / comprendre."),
    ('N kò gbọ́', 'I do not understand', 'Je ne comprends pas', '"N kò" = I do not.', "« N kò » = je ne ... pas."),
    ('Ẹ jọ̀ọ́, ẹ tún un sọ', 'Please say it again', "Répétez, s'il vous plaît", '"Tún ... sọ" = say again.', "« Tún ... sọ » = redire."),
], [
    (1, m(None, 'Yoruba has three tones. Which mark shows a HIGH tone, as in "ọkọ́"?', 'Le yoruba a trois tons. Quelle marque montre un ton HAUT, comme dans « ọkọ́ » ?',
          'The mark going up', ['The mark going up', 'The mark going down', 'No mark', 'The dot under'],
          ['La marque qui monte', 'La marque qui descend', 'Pas de marque', 'Le point dessous'],
          ex='High tone = the mark going up (á), low tone = going down (à), middle tone = no mark (a).',
          exf="Ton haut = la marque qui monte (á), ton bas = qui descend (à), ton moyen = pas de marque (a).")),
    (5, m(None, '"ọkọ", "ọkọ̀" and "ọkọ́" have the same letters. What makes them three different words?',
          "« ọkọ », « ọkọ̀ » et « ọkọ́ » ont les mêmes lettres. Qu'est-ce qui en fait trois mots ?", 'The tone',
          ['The tone', 'The first letter', 'How long you say it', 'Nothing'], ['Le ton', 'La première lettre', 'La durée', 'Rien'],
          ex='Husband, vehicle and hoe: only the tone changes. Sing the word, don\'t just say it.',
          exf="Mari, véhicule et houe : seul le ton change. Chante le mot.")),
    (8, m(None, 'How is the letter "ṣ" said?', 'Comment se dit la lettre « ṣ » ?', 'Like "sh" in "shoe"',
          ['Like "sh" in "shoe"', 'Like "s" in "sun"', 'Like "ch" in "chair"', 'Like "z" in "zoo"'],
          ['Comme « ch » dans « chat »', 'Comme « s » dans « sol »', 'Comme « tch » dans « tchao »', 'Comme « z » dans « zoo »'])),
    (11, m(None, 'How is the letter "ẹ" said?', 'Comment se dit la lettre « ẹ » ?', 'Like "e" in "bed"',
           ['Like "e" in "bed"', 'Like "ay" in "day"', 'Like "ee" in "see"', 'Like "u" in "cup"'],
           ['Comme « è » dans « mère »', 'Comme « é » dans « été »', 'Comme « i » dans « lit »', 'Comme « eu » dans « peur »'])),
    (14, m(None, 'How is the letter "ọ" said?', 'Comment se dit la lettre « ọ » ?', 'Like "o" in "pot"',
           ['Like "o" in "pot"', 'Like "oo" in "food"', 'Like "o" in "go"', 'Like "a" in "cat"'],
           ['Comme « o » dans « porte »', 'Comme « ou » dans « fou »', 'Comme « o » dans « beau »', 'Comme « a » dans « chat »'])),
    (17, m(None, 'How do you say "gb" in "gbọ́"?', 'Comment dit-on « gb » dans « gbọ́ » ?', 'g and b at the same time',
           ['g and b at the same time', 'g, then b', 'only g', 'only b'], ['g et b en même temps', 'g, puis b', 'seulement g', 'seulement b'])),
    (20, m(None, 'Yoruba "p" (as in "pupa", red) is said...', 'Le « p » yoruba (comme dans « pupa », rouge) se dit...',
           'like k and p at the same time', ['like k and p at the same time', 'like p in "pen"', 'like b in "bed"', 'like f in "fan"'],
           ['comme k et p en même temps', 'comme p dans « papa »', 'comme b dans « bébé »', 'comme f dans « fête »'],
           ex='Yoruba has no plain "p": the letter p is "kp", like "gb" but without the voice.',
           exf="Le yoruba n'a pas de « p » simple : la lettre p se dit « kp », comme « gb » sans la voix.")),
])

A = 'yo-l4-'
L4 = topic(A, [
    ('Ọjà', 'Market', 'Marché', None, None),
    ('Ilé', 'Home, house', 'Maison', None, None),
    ('Ilé-ìwé', 'School', 'École', '"Ilé-ìwé" = school: ilé = house, ìwé = book.', "« Ilé-ìwé » = école : ilé = maison, ìwé = livre."),
    ('Ọ̀tún', 'Right', 'Droite', None, None),
    ('Òsì', 'Left', 'Gauche', None, None),
    ('Tààrà', 'Straight on', 'Tout droit', None, None),
    ('Àga', 'Chair', 'Chaise', None, None),
    ('Àpótí', 'Box, chest', 'Coffre', None, None),
], [
    (1, m(None, 'Túndé is lost. What is he asking?', 'Túndé est perdu. Que demande-t-il ?', 'Where is the market?',
          ['Where is the market?', 'Where is the school?', 'What is your name?', 'How are you?'],
          ['Où est le marché ?', "Où est l'école ?", "Comment tu t'appelles ?", 'Comment ça va ?'],
          ex='"Ibo ni ... wà?" = where is ...? Ọjà = market.', exf="« Ibo ni ... wà ? » = où est ... ? Ọjà = marché.",
          talk=talk('ugo', 'Ibo ni ọjà wà?'))),
    (3, road(None, 'Lọ tààrà!', 'straight', '"Lọ tààrà" = go straight on: the market is ahead.', "« Lọ tààrà » = va tout droit : le marché est devant.")),
    (6, road(None, 'Yà sí ọ̀tún!', 'right', '"Yà sí ọ̀tún" = turn right: the school.', "« Yà sí ọ̀tún » = tourne à droite : l'école.")),
    (9, road(None, 'Yà sí òsì!', 'left', '"Yà sí òsì" = turn left: home.', "« Yà sí òsì » = tourne à gauche : la maison.")),
    (12, road(None, 'Padà sẹ́yìn!', 'back', '"Padà sẹ́yìn" = turn back: padà = return, sẹ́yìn = behind.',
              "« Padà sẹ́yìn » = fais demi-tour : padà = revenir, sẹ́yìn = derrière.")),
    (15, ball(None, 'Fi bọ́ọ̀lù sí orí àga!', 'elu', '"Sí orí" = on top of: on the chair.', "« Sí orí » = sur : sur la chaise.")),
    (17, ball(None, 'Fi bọ́ọ̀lù sí abẹ́ àga!', 'okpuru', '"Sí abẹ́" = under.', "« Sí abẹ́ » = sous.")),
    (19, ball(None, 'Fi bọ́ọ̀lù sínú àpótí!', 'ime', '"Sínú" = into: into the chest.', "« Sínú » = dans : dans le coffre.")),
    (20, ball(None, 'Fi bọ́ọ̀lù sí ẹ̀gbẹ́ àga!', 'akuku', '"Sí ẹ̀gbẹ́" = beside.', "« Sí ẹ̀gbẹ́ » = à côté de.")),
])

L5 = revision('yo-l5-', [L1, L2, L3, L4])

L6 = day('yo-l6-', [
    (1, m(None, '7 in the morning. Túndé greets you. What does he say?', '7 h du matin. Túndé te salue. Que dit-il ?', 'Good morning', *TIMES,
          ex='"Ẹ káàárọ̀" = good morning.', exf="« Ẹ káàárọ̀ » = bonjour (le matin).", talk=talk('ugo', 'Ẹ káàárọ̀!', True, 'Ẹ káàárọ̀!'))),
    (3, ty(None, 'Greet Túndé back: it is still morning.', "Réponds à Túndé : c'est encore le matin.", 'Ẹ káàárọ̀')),
    (5, m(None, '1 pm. Bísí is back from the stream. What does she say?', '13 h. Bísí revient du ruisseau. Que dit-elle ?', 'Good afternoon', *TIMES,
          ex='"Ẹ káàsán" = good afternoon (ọ̀sán = afternoon).', exf="« Ẹ káàsán » = bon après-midi (ọ̀sán = après-midi).",
          talk=talk('woman', 'Ẹ káàsán!', True, 'Ẹ káàsán!'))),
    (7, m(None, 'You bump into Túndé at the well. What do you say?', 'Tu bouscules Túndé au puits. Que dis-tu ?', 'Má bínú',
          ['Má bínú', 'O ṣé', 'Ẹ kú àbọ̀', 'Ó dàbọ̀'],
          ex='"Má bínú" = sorry: "don\'t be angry". O ṣé = thank you, Ẹ kú àbọ̀ = welcome, Ó dàbọ̀ = goodbye.',
          exf="« Má bínú » = pardon : « ne te fâche pas ». O ṣé = merci, Ẹ kú àbọ̀ = bienvenue, Ó dàbọ̀ = au revoir.")),
    (9, m(None, 'Bísí is thirsty. What does she ask?', 'Bísí a soif. Que demande-t-elle ?', 'Please give me water',
          ['Please give me water', 'Where is the water?', 'Thank you for the water', 'I am going home'],
          ["S'il te plaît, donne-moi de l'eau", "Où est l'eau ?", "Merci pour l'eau", 'Je rentre à la maison'],
          ex='"Jọ̀ọ́, fún mi ní omi": jọ̀ọ́ = please, fún mi = give me, omi = water.',
          exf="« Jọ̀ọ́, fún mi ní omi » : jọ̀ọ́ = s'il te plaît, fún mi = donne-moi, omi = eau.",
          talk=talk('woman', 'Jọ̀ọ́, fún mi ní omi.', False, 'O ṣé!'))),
    (11, ty(None, 'Bísí shares her mangoes with you. She is your friend: type thank you.',
            "Bísí partage ses mangues avec toi. C'est ton amie : écris merci.", 'O ṣé', '"O ṣé" = thank you, to a friend.', "« O ṣé » = merci, à un ami.",
            accept=['O ṣeun'])),
    (13, m(None, '6 pm. Olóyè Àjàyí, the chief, greets you. What does he say?', '18 h. Olóyè Àjàyí, le chef, te salue. Que dit-il ?',
           'Good evening, my child', ['Good evening, my child', 'Good morning, my friend', 'Good night, my father', 'Welcome to my house'],
           ['Bonsoir, mon enfant', 'Bonjour, mon ami', 'Bonne nuit, mon père', 'Bienvenue chez moi'],
           ex='"Ẹ kúùrọ̀lẹ́" = good evening, "ọmọ mi" = my child. Elders call young people "ọmọ mi".',
           exf="« Ẹ kúùrọ̀lẹ́ » = bonsoir, « ọmọ mi » = mon enfant. Les anciens appellent les jeunes « ọmọ mi ».",
           talk=talk('elder', 'Ẹ kúùrọ̀lẹ́, ọmọ mi.', True, 'Ẹ kúùrọ̀lẹ́, ọmọ mi.'))),
    (15, when(None, 'Greet the chief back: it is evening.', "Réponds au chef : c'est le soir.", 'Ẹ kúùrọ̀lẹ́',
              'Ẹ káàárọ̀ = morning, Ẹ káàsán = afternoon, Ẹ kúùrọ̀lẹ́ = evening, Ó dàárọ̀ = good night.',
              "Ẹ káàárọ̀ = matin, Ẹ káàsán = après-midi, Ẹ kúùrọ̀lẹ́ = soir, Ó dàárọ̀ = bonne nuit.")),
    (18, m(None, '9 pm. Túndé goes home to sleep. What does he say?', '21 h. Túndé rentre dormir. Que dit-il ?', 'Good night', *TIMES,
           ex='"Ó dàárọ̀" = good night: "until the morning".', exf="« Ó dàárọ̀ » = bonne nuit : « jusqu'au matin ».",
           talk=talk('ugo', 'Ó dàárọ̀!', True, 'Ó dàárọ̀!'))),
    (20, m(None, 'Bísí says "Ó dàbọ̀! Ó di ọ̀la." What is "Ó di ọ̀la"?', "Bísí dit « Ó dàbọ̀ ! Ó di ọ̀la. » Que veut dire « Ó di ọ̀la » ?",
           'See you tomorrow', ['See you tomorrow', 'Good morning', 'Come here', 'Sit down'],
           ['À demain', 'Bonjour (matin)', 'Viens ici', 'Assieds-toi'], ex='"Ọ̀la" = tomorrow.', exf="« Ọ̀la » = demain.",
           talk=talk('woman', 'Ó dàbọ̀! Ó di ọ̀la.', True, 'Ó di ọ̀la!'))),
], [L1, L2, L4])

L7 = boss('yo-l7-',
          ty(None, 'The chief tests you. Tell him YOUR name: "Orúkọ mi ni …"', "Le chef te met à l'épreuve. Dis-lui TON prénom : « Orúkọ mi ni … »",
             'Orúkọ mi ni …', 'Orúkọ mi ni … = My name is …', "Orúkọ mi ni … = Je m'appelle …",
             acceptPrefix='Orúkọ mi ni', talk=talk('elder', 'Ẹ kú àbọ̀, ọmọ mi! Kí ni orúkọ rẹ?', True, 'Ó dáa, {name}!')),
          m(None, 'The chief is happy with you. What does "O ṣe dáadáa" mean?', "Le chef est content. Que veut dire « O ṣe dáadáa » ?",
            'You did well', ['You did well', 'Go home', 'Sit down', 'Come back tomorrow'],
            ['Tu as bien fait', 'Rentre chez toi', 'Assieds-toi', 'Reviens demain'],
            ex='"O ṣe dáadáa" = you did well. You are now Ọmọ Ìlú, a child of the town!',
            exf="« O ṣe dáadáa » = tu as bien fait. Te voilà Ọmọ Ìlú, enfant de la ville !",
            talk=talk('elder', 'O ṣe dáadáa! Ọmọ Ìlú ni ọ́!', True)),
          [L1, L2, L3, L4], L6)

S1 = [('yo-lesson-1', 'Ẹ n lẹ́! Meet Túndé and Bísí', 'Ẹ n lẹ́ ! Rencontre Túndé et Bísí', L1),
      ('yo-lesson-2', "Nínú yàrá Bísí: in Bísí's room", 'Nínú yàrá Bísí : dans la chambre de Bísí', L2),
      ('yo-lesson-3', 'Ìró àti ohùn: sounds and tones', 'Ìró àti ohùn : sons et tons', L3),
      ('yo-lesson-4', 'Ibo ni ọjà wà? Finding the way', 'Ibo ni ọjà wà ? Trouver le chemin', L4),
      ('yo-lesson-5', 'Revision: the greetings chest', 'Révision : le coffre des salutations', L5),
      ('yo-lesson-6', 'Ẹ káàárọ̀! A day in the town', 'Ẹ káàárọ̀ ! Une journée en ville', L6),
      ('yo-lesson-7', "Ìdánwò Olóyè: the chief's test", "Ìdánwò Olóyè : l'épreuve du chef", L7)]

# ══ Section 2: greetings through the day ════════════════════════════════════════════════════════════════════════
A = 'yo-s1b1-'
B1 = topic(A, [
    ('Àárọ̀', 'Morning', 'Matin', None, None),
    ('Ẹ káàárọ̀', 'Good morning (polite)', 'Bonjour (poli)', '"Ẹ káàárọ̀" = good morning, to an elder or a stranger.', "« Ẹ káàárọ̀ » = bonjour, à un ancien ou un inconnu."),
    ('Káàárọ̀', 'Good morning (to a friend)', 'Bonjour (à un ami)', 'Without "Ẹ": to a friend your age or someone younger.', "Sans « Ẹ » : à un ami de ton âge ou plus jeune."),
    ('Ṣé o jí dáadáa?', 'Did you wake up well?', "Tu t'es bien réveillé ?", '"Jí" = wake up, "dáadáa" = well.', "« Jí » = se réveiller, « dáadáa » = bien."),
    ('Mo jí dáadáa', 'I woke up well', "Je me suis bien réveillé", None, None),
    ('Bẹ́ẹ̀ ni', 'Yes', 'Oui', None, None),
    ('Rárá', 'No', 'Non', None, None),
], [
    (1, m(None, 'Dawn in the town. Túndé comes out of his house. What does he say?', "L'aube en ville. Túndé sort de chez lui. Que dit-il ?",
          'Good morning! Did you wake up well?', ['Good morning! Did you wake up well?', 'Good night! Sleep well.', 'Good afternoon! Are you hungry?', 'Welcome! Sit down.'],
          ['Bonjour ! Tu t\'es bien réveillé ?', 'Bonne nuit ! Dors bien.', 'Bon après-midi ! Tu as faim ?', 'Bienvenue ! Assieds-toi.'],
          talk=talk('ugo', 'Káàárọ̀! Ṣé o jí dáadáa?', True, 'Mo jí dáadáa!'))),
    (4, room(None, 'Ilẹ̀ ti mọ́. Pa fìtílà.', 'lamp', 'closed', 'on', '"Ilẹ̀ ti mọ́" = day has broken. Pa fìtílà = put out the lantern.',
             "« Ilẹ̀ ti mọ́ » = le jour s'est levé. Pa fìtílà = éteins la lanterne.")),
    (7, room(None, 'Ṣí ilẹ̀kùn, jọ̀ọ́.', 'door', 'closed', 'off', 'Morning air: open the door.', "L'air du matin : ouvre la porte.")),
    (10, m(None, 'Why does Túndé say "Káàárọ̀" and not "Ẹ káàárọ̀" to you?', "Pourquoi Túndé te dit « Káàárọ̀ » et pas « Ẹ káàárọ̀ » ?",
           'You are friends of the same age', ['You are friends of the same age', 'You are older than him', 'It is the afternoon', 'He is angry'],
           ['Vous êtes amis du même âge', 'Tu es plus âgé que lui', "C'est l'après-midi", 'Il est fâché'],
           ex='"Ẹ" = the polite you, for elders. Between friends of the same age, just "Káàárọ̀".',
           exf="« Ẹ » = le vous de politesse, pour les anciens. Entre amis du même âge, juste « Káàárọ̀ ».")),
    (13, act(None, 'Ẹ káàárọ̀, ọmọ mi. Jókòó.', 'sit', 'elder', ['stand', 'come', 'water'],
             'The chief greets you and says "Jókòó" = sit down.', "Le chef te salue et dit « Jókòó » = assieds-toi.")),
    (16, ty(None, 'Answer the chief: yes, you woke up well.', 'Réponds au chef : oui, tu t\'es bien réveillé.', 'Mo jí dáadáa',
            talk=talk('elder', 'Ṣé o jí dáadáa?', False, 'Ó dáa!'))),
])

A = 'yo-s1b2-'
B2 = topic(A, [
    ('Ọ̀sán', 'Afternoon', 'Après-midi', None, None),
    ('Ẹ káàsán', 'Good afternoon', 'Bon après-midi', None, None),
    ('Iṣẹ́', 'Work', 'Travail', None, None),
    ('Ẹ kú iṣẹ́', 'Well done at work', 'Bon travail', '"Ẹ kú iṣẹ́" greets someone who is working: "well done, keep it up".',
     "« Ẹ kú iṣẹ́ » salue quelqu'un qui travaille : « bon courage, bravo »."),
    ('Mo dé', 'I am back', 'Je suis rentré', '"Mo dé" = I have arrived, I am back home.', "« Mo dé » = je suis arrivé, je suis rentré."),
    ('Káàbọ̀', 'Welcome back', 'Bon retour', '"Káàbọ̀" answers "Mo dé" (to a friend; to an elder: "Ẹ kú àbọ̀").',
     "« Káàbọ̀ » répond à « Mo dé » (à un ami ; à un ancien : « Ẹ kú àbọ̀ »)."),
    ('Oòrùn', 'Sun', 'Soleil', None, None),
], [
    (2, m(None, 'Noon. Bísí greets you in the yard. What does she say?', 'Midi. Bísí te salue dans la cour. Que dit-elle ?', 'Good afternoon', *TIMES,
          talk=talk('woman', 'Ẹ káàsán!', True, 'Ẹ káàsán!'))),
    (5, m(None, 'Túndé is sweeping the yard in the hot sun. What do you say to him?', 'Túndé balaie la cour sous le soleil. Que lui dis-tu ?',
          'Ẹ kú iṣẹ́', ['Ẹ kú iṣẹ́', 'Ó dàárọ̀', 'Má bínú', 'Mo dé'],
          ex='Ẹ kú iṣẹ́ = well done at work. Yoruba greets people in what they are doing.',
          exf="Ẹ kú iṣẹ́ = bon travail. En yoruba, on salue les gens dans ce qu'ils font.")),
    (8, m(None, 'Túndé comes home from school: "Mo dé!" What do you answer?', "Túndé rentre de l'école : « Mo dé ! » Que réponds-tu ?",
          'Káàbọ̀', ['Káàbọ̀', 'Ó dàbọ̀', 'Má bínú', 'Ó dàárọ̀'], talk=talk('ugo', 'Mo dé!', True, 'Ẹ ṣé!'))),
    (11, act(None, 'Wá síbí!', 'come', 'woman', ['sit', 'stand', 'kola'], '"Wá síbí" = come here: wá = come, síbí = here.',
             "« Wá síbí » = viens ici : wá = viens, síbí = ici.", seated=True)),
    (14, act(None, 'Jọ̀ọ́, gbé omi wá.', 'water', 'woman', ['sit', 'come', 'kola'], '"Gbé omi wá" = bring water: gbé ... wá = bring, omi = water.',
             "« Gbé omi wá » = apporte de l'eau : gbé ... wá = apporter, omi = eau.")),
    (18, m(None, 'Olóyè Àjàyí comes back from the farm. Which greeting fits HIM?', 'Olóyè Àjàyí revient de la ferme. Quelle salutation lui convient ?',
           'Ẹ kú àbọ̀, sà', ['Ẹ kú àbọ̀, sà', 'Káàbọ̀', 'Ó dàbọ̀', 'Mo dé'],
           ex='To an elder: "Ẹ kú àbọ̀" + "sà" (sir). "Káàbọ̀" is for friends.', exf="À un ancien : « Ẹ kú àbọ̀ » + « sà » (monsieur). « Káàbọ̀ » est pour les amis.")),
])

A = 'yo-s1b3-'
B3 = topic(A, [
    ('Ìrọ̀lẹ́', 'Evening', 'Soir', None, None),
    ('Alẹ́', 'Night', 'Nuit', None, None),
    ('Ẹ kúùrọ̀lẹ́', 'Good evening', 'Bonsoir', None, None),
    ('Ẹ káalẹ́', 'Good evening (late)', 'Bonsoir (tard)', '"Ẹ káalẹ́" is said later at night, after about 7 pm.', "« Ẹ káalẹ́ » se dit plus tard le soir, après 19 h environ."),
    ('Ó dàárọ̀', 'Good night', 'Bonne nuit', None, None),
    ('Sùn dáadáa', 'Sleep well', 'Dors bien', None, None),
    ('Ọ̀rẹ́ mi', 'My friend', 'Mon ami', None, None),
], [
    (2, room(None, 'Ilẹ̀ ti ṣú. Tan fìtílà.', 'lamp', 'open', 'off', '"Ilẹ̀ ti ṣú" = it is dark. Tan fìtílà = light the lantern.',
             "« Ilẹ̀ ti ṣú » = il fait nuit. Tan fìtílà = allume la lanterne.")),
    (5, m(None, '6 pm. The chief greets you on his way home. What does he say?', '18 h. Le chef te salue en rentrant. Que dit-il ?', 'Good evening', *TIMES,
          talk=talk('elder', 'Ẹ kúùrọ̀lẹ́ o!', True, 'Ẹ kúùrọ̀lẹ́, sà!'))),
    (9, room(None, 'Tì ilẹ̀kùn. Ó dàárọ̀!', 'door', 'open', 'on', 'Night: close the door, then "Ó dàárọ̀" = good night.',
             "La nuit : ferme la porte, puis « Ó dàárọ̀ » = bonne nuit.")),
    (12, m(None, 'Túndé goes to bed. What does he wish you?', 'Túndé va se coucher. Que te souhaite-t-il ?', 'Good night, sleep well',
           ['Good night, sleep well', 'Good morning, my friend', 'Welcome back', 'Well done at work'],
           ['Bonne nuit, dors bien', 'Bonjour, mon ami', 'Bon retour', 'Bon travail'],
           talk=talk('ugo', 'Ó dàárọ̀, ọ̀rẹ́ mi. Sùn dáadáa!', True, 'Ó dàárọ̀!'))),
    (16, when(None, '8 pm. Which greeting is the best fit now?', '20 h. Quelle salutation convient le mieux ?', 'Ó dàárọ̀',
              'Late at night, when people part to sleep: Ó dàárọ̀.', "Tard le soir, quand on se quitte pour dormir : Ó dàárọ̀.")),
])

A = 'yo-s1b4-'
B4 = topic(A, [
    ('Òní', 'Today', "Aujourd'hui", None, None),
    ('Ọ̀la', 'Tomorrow', 'Demain', None, None),
    ('Àná', 'Yesterday', 'Hier', None, None),
    ('Ó di ọ̀la', 'See you tomorrow', 'À demain', None, None),
    ('Ó dìgbà', 'See you later', 'À plus tard', '"Ó dìgbà" = until (another) time.', "« Ó dìgbà » = jusqu'à une autre fois."),
    ('Ọjọ́', 'Day', 'Jour', None, None),
    ('Ọ̀sẹ̀', 'Week', 'Semaine', None, None),
], [
    (2, m(None, 'Bísí leaves the market: "Ó dàbọ̀! Ó di ọ̀la!" When will you see her?', 'Bísí quitte le marché : « Ó dàbọ̀ ! Ó di ọ̀la ! » Quand la reverras-tu ?',
          'Tomorrow', ['Tomorrow', 'Yesterday', 'Today', 'Next week'], ['Demain', 'Hier', "Aujourd'hui", 'La semaine prochaine'],
          talk=talk('woman', 'Ó dàbọ̀! Ó di ọ̀la!', True, 'Ó di ọ̀la!'))),
    (6, m(None, 'Túndé says "Mo lọ sí ọjà àná." When did he go to the market?', 'Túndé dit « Mo lọ sí ọjà àná. » Quand est-il allé au marché ?',
          'Yesterday', ['Yesterday', 'Today', 'Tomorrow', 'Every day'], ['Hier', "Aujourd'hui", 'Demain', 'Chaque jour'],
          ex='"Mo lọ" = I went, "sí ọjà" = to the market, "àná" = yesterday.', exf="« Mo lọ » = je suis allé, « sí ọjà » = au marché, « àná » = hier.",
          talk=talk('ugo', 'Mo lọ sí ọjà àná.'))),
    (10, act(None, 'Gbé apẹ̀rẹ̀ mi, jọ̀ọ́.', 'basket', 'woman', ['sit', 'come', 'water'],
             '"Gbé apẹ̀rẹ̀" = pick up the basket.', "« Gbé apẹ̀rẹ̀ » = ramasse le panier.")),
    (14, m(None, 'Which word means "today"?', "Quel mot veut dire « aujourd'hui » ?", 'Òní', ['Òní', 'Ọ̀la', 'Àná', 'Ọ̀sẹ̀'])),
    (18, act(None, 'Dìde! Ẹ jẹ́ ká lọ.', 'stand', 'ugo', ['sit', 'come', 'kola'],
             '"Dìde" = stand up. "Ẹ jẹ́ ká lọ" = let us go.', "« Dìde » = lève-toi. « Ẹ jẹ́ ká lọ » = allons-y.", seated=True)),
])

B5 = revision('yo-s1b5-', [B1, B2, B3, B4])

B6 = day('yo-s1b6-', [
    (1, m(None, 'Morning. Túndé is up early. What does he say?', 'Le matin. Túndé est debout tôt. Que dit-il ?', 'Good morning! Did you wake up well?',
          ['Good morning! Did you wake up well?', 'Good night! Sleep well.', 'Welcome back!', 'See you tomorrow!'],
          ["Bonjour ! Tu t'es bien réveillé ?", 'Bonne nuit ! Dors bien.', 'Bon retour !', 'À demain !'],
          talk=talk('ugo', 'Káàárọ̀! Ṣé o jí dáadáa?', True, 'Mo jí dáadáa!'))),
    (4, room(None, 'Ilẹ̀ ti mọ́. Pa fìtílà.', 'lamp', 'open', 'on', 'Day has broken: put out the lantern.', "Le jour s'est levé : éteins la lanterne.")),
    (7, act(None, 'Ẹ kú iṣẹ́! Gbé omi wá, jọ̀ọ́.', 'water', 'elder', ['sit', 'come', 'kola'],
            'The chief is working in the heat and asks for water.', "Le chef travaille sous la chaleur et demande de l'eau.")),
    (10, m(None, 'Bísí comes home: "Mo dé!" She is your friend. What do you say?', 'Bísí rentre : « Mo dé ! » C\'est ton amie. Que dis-tu ?',
           'Káàbọ̀', ['Káàbọ̀', 'Ẹ kú àbọ̀, sà', 'Ó dàárọ̀', 'Ẹ káalẹ́'], talk=talk('woman', 'Mo dé!', True, 'Ẹ ṣé!'))),
    (13, when(None, '6 pm: the chief walks by.', '18 h : le chef passe.', 'Ẹ kúùrọ̀lẹ́', talk=talk('elder', 'Ọmọ mi!', True))),
    (16, room(None, 'Ilẹ̀ ti ṣú. Tan fìtílà.', 'lamp', 'closed', 'off', 'It is dark: light the lantern.', "Il fait nuit : allume la lanterne.")),
    (19, m(None, 'Túndé goes home. What does he say?', 'Túndé rentre. Que dit-il ?', 'Good night, see you tomorrow',
           ['Good night, see you tomorrow', 'Good morning, my friend', 'Welcome back', 'Well done at work'],
           ['Bonne nuit, à demain', 'Bonjour, mon ami', 'Bon retour', 'Bon travail'],
           talk=talk('ugo', 'Ó dàárọ̀! Ó di ọ̀la.', True, 'Ó di ọ̀la!'))),
], [B1, B2, B3, B4])

B7 = boss('yo-s1b7-',
          m(None, 'The chief tests your greetings. It is morning. What do you say to him?', 'Le chef teste tes salutations. C\'est le matin. Que lui dis-tu ?',
            'Ẹ káàárọ̀, sà', ['Ẹ káàárọ̀, sà', 'Káàárọ̀', 'Ó dàárọ̀', 'Ẹ káalẹ́'],
            ex='To an elder in the morning: Ẹ káàárọ̀ + sà (sir).', exf="À un ancien le matin : Ẹ káàárọ̀ + sà (monsieur).",
            talk=talk('elder', 'Ọmọ mi, kí ni à ń sọ ní àárọ̀?', False, 'Ó dáa!')),
          m(None, 'The chief is proud of you. What does he call you?', 'Le chef est fier de toi. Comment t\'appelle-t-il ?', 'A child who knows how to greet',
            ['A child who knows how to greet', 'A lazy child', 'A stranger', 'A trader'],
            ['Un enfant qui sait saluer', 'Un enfant paresseux', 'Un étranger', 'Un commerçant'],
            ex='"Ọmọ tó mọ ìkíni" = a child who knows greetings: the best praise in a Yoruba town.',
            exf="« Ọmọ tó mọ ìkíni » = un enfant qui sait saluer : le plus beau compliment en ville.",
            talk=talk('elder', 'Ọmọ tó mọ ìkíni ni ọ́!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('yo-s1b-1', 'Àárọ̀: the morning', 'Àárọ̀ : le matin', B1),
      ('yo-s1b-2', 'Ọ̀sán: the afternoon', "Ọ̀sán : l'après-midi", B2),
      ('yo-s1b-3', 'Ìrọ̀lẹ́ àti alẹ́: evening and night', 'Ìrọ̀lẹ́ àti alẹ́ : le soir et la nuit', B3),
      ('yo-s1b-4', 'Òní, ọ̀la, àná: today, tomorrow, yesterday', "Òní, ọ̀la, àná : aujourd'hui, demain, hier", B4),
      ('yo-s1b-5', 'Revision: the day chest', 'Révision : le coffre de la journée', B5),
      ('yo-s1b-6', 'Ọjọ́ kan: a day of greetings', 'Ọjọ́ kan : une journée de salutations', B6),
      ('yo-s1b-7', "Ìdánwò ìkíni: the chief's greetings test", "Ìdánwò ìkíni : l'épreuve des salutations", B7)]

# ══ Section 3: respect ══════════════════════════════════════════════════════════════════════════════════════════
A = 'yo-s1c1-'
C1 = topic(A, [
    ('Ẹ ṣé', 'Thank you (polite)', 'Merci (poli)', None, None),
    ('O ṣé', 'Thank you (to a friend)', 'Merci (à un ami)', None, None),
    ('Ẹ jọ̀ọ́', 'Please (polite)', "S'il vous plaît", None, None),
    ('Ẹ má bínú', 'Sorry (polite)', 'Pardon (poli)', None, None),
    ('Má bínú', 'Sorry (to a friend)', 'Pardon (à un ami)', None, None),
    ('Ẹ', 'You (polite)', 'Vous', '"Ẹ" = you, for elders, strangers and groups.', "« Ẹ » = vous, pour les anciens, les inconnus et les groupes."),
    ('Ìwọ', 'You (to a friend)', 'Tu, toi', '"Ìwọ" (short form "o") = you, for friends and younger people.', "« Ìwọ » (forme courte « o ») = tu, pour les amis et les plus jeunes."),
], [
    (1, m(None, 'Who do you greet with "Ẹ káàárọ̀"?', 'Qui salues-tu avec « Ẹ káàárọ̀ » ?', 'An elder or a stranger',
          ['An elder or a stranger', 'Only your little brother', 'Nobody, it is rude', 'Only animals'],
          ['Un ancien ou un inconnu', 'Seulement ton petit frère', "Personne, c'est impoli", 'Seulement les animaux'],
          ex='In Yoruba, respect is in the words: "Ẹ" for elders and strangers, no "Ẹ" for friends.',
          exf="En yoruba, le respect est dans les mots : « Ẹ » pour les anciens et les inconnus, pas de « Ẹ » entre amis.")),
    (5, m(None, 'Túndé gives you a mango. He is your friend. How do you thank him?', 'Túndé te donne une mangue. C\'est ton ami. Comment le remercies-tu ?',
          'O ṣé', ['O ṣé', 'Ẹ ṣé, sà', 'Ẹ má bínú', 'Ẹ kú iṣẹ́'], talk=talk('ugo', 'Gbà!', True, 'Kò tọ́pẹ́!'))),
    (9, act(None, 'Ẹ jọ̀ọ́, gbé obì wá.', 'kola', 'woman', ['sit', 'come', 'water'],
            '"Obì" = kola nut, offered to welcome guests. Gbé ... wá = bring.', "« Obì » = noix de kola, offerte pour accueillir. Gbé ... wá = apporter.")),
    (13, m(None, 'You step on the chief\'s foot. What do you say?', 'Tu marches sur le pied du chef. Que dis-tu ?', 'Ẹ má bínú, sà',
           ['Ẹ má bínú, sà', 'Má bínú', 'O ṣé', 'Káàbọ̀'], ex='To an elder: "Ẹ má bínú" + "sà".', exf="À un ancien : « Ẹ má bínú » + « sà ».")),
    (17, act(None, 'Jókòó, ọmọ mi.', 'sit', 'elder', ['stand', 'come', 'kola'], 'The chief says "Jókòó" (sit) to you: no "Ẹ", you are young.',
             "Le chef te dit « Jókòó » (assieds-toi) : pas de « Ẹ », tu es jeune.")),
])

A = 'yo-s1c2-'
C2 = topic(A, [
    ('Ìkúnlẹ̀', 'Kneeling to greet', "S'agenouiller pour saluer", None, None),
    ('Ìdọ̀bálẹ̀', 'Lying flat to greet', 'Se prosterner pour saluer', None, None),
    ('Bàbá', 'Father, sir', 'Père, monsieur', None, None),
    ('Màmá', 'Mother, madam', 'Mère, madame', None, None),
    ('Sà', 'Sir', 'Monsieur', None, None),
    ('Mà', 'Madam', 'Madame', None, None),
    ('Ọmọ', 'Child', 'Enfant', None, None),
], [
    (1, m(None, 'Traditionally, how does a Yoruba boy greet an elder?', "Traditionnellement, comment un garçon yoruba salue-t-il un ancien ?",
          'He lies flat on the ground', ['He lies flat on the ground', 'He waves from far', 'He shakes hands', 'He says nothing'],
          ['Il se couche au sol', 'Il fait signe de loin', 'Il serre la main', 'Il ne dit rien'],
          ex='"Ìdọ̀bálẹ̀" = lying flat to greet an elder ("meeting the earth"). Many boys now just bow low.',
          exf="« Ìdọ̀bálẹ̀ » = se prosterner pour saluer un ancien. Beaucoup s'inclinent juste aujourd'hui.")),
    (4, m(None, 'And how does a Yoruba girl greet an elder?', 'Et comment une fille yoruba salue-t-elle un ancien ?', 'She kneels',
          ['She kneels', 'She lies flat', 'She claps', 'She sings'], ["Elle s'agenouille", 'Elle se couche', 'Elle applaudit', 'Elle chante'],
          ex='"Ìkúnlẹ̀" = kneeling to greet. Bísí goes down on her knees: "Ẹ káàárọ̀, mà."',
          exf="« Ìkúnlẹ̀ » = s'agenouiller pour saluer. Bísí se met à genoux : « Ẹ káàárọ̀, mà. »")),
    (7, act(None, 'Dìde! Olóyè ti dé.', 'stand', 'woman', ['sit', 'come', 'water'],
            'When an elder arrives, stand up to greet him. "Olóyè ti dé" = the chief has come.',
            "Quand un ancien arrive, lève-toi pour le saluer. « Olóyè ti dé » = le chef est arrivé.", seated=True)),
    (10, ty(None, 'Greet Màmá Bísí: good morning, madam (polite).', 'Salue Màmá Bísí : bonjour, madame (poli).', 'Ẹ káàárọ̀, mà',
            talk=talk('woman', 'Màmá mi nìyí.', False, 'Ẹ ṣé!'))),
    (14, m(None, 'Why do Yoruba people greet elders this way?', 'Pourquoi les Yoruba saluent-ils les anciens ainsi ?', 'To show respect',
           ['To show respect', 'Because they are tired', 'To ask for money', 'It is a game'],
           ['Pour montrer le respect', 'Parce qu\'ils sont fatigués', "Pour demander de l'argent", "C'est un jeu"],
           ex='Respect for elders (ọ̀wọ̀) is at the heart of Yoruba manners.', exf="Le respect des anciens (ọ̀wọ̀) est au cœur des manières yoruba.")),
    (18, act(None, 'Wá síbí, ọmọ mi.', 'come', 'elder', ['sit', 'stand', 'kola'], 'The chief calls you over.', "Le chef t'appelle.")),
])

A = 'yo-s1c3-'
C3 = topic(A, [
    ('Ẹ kú iṣẹ́', 'Well done at work', 'Bon travail', None, None),
    ('Ẹ kú ilé', 'Greetings to all at home', 'Salut à tous à la maison', '"Ẹ kú ilé" = said as you arrive at someone\'s home.',
     "« Ẹ kú ilé » = se dit en arrivant chez quelqu'un."),
    ('Ẹ kú àtijọ́', 'Long time no see', 'Ça fait longtemps', None, None),
    ('Ẹ kú ìjókòó', 'Greetings as you sit', 'Salut, vous qui êtes assis', '"Ẹ kú ìjókòó" greets people who are sitting down.',
     "« Ẹ kú ìjókòó » salue des gens assis."),
    ('Ẹ kú oríire', 'Congratulations', 'Félicitations', None, None),
    ('Ẹ kú ọdún', 'Happy festival', 'Bonne fête', '"Ẹ kú ọdún" = greetings for the festival, the new year.', "« Ẹ kú ọdún » = vœux de fête, de nouvel an."),
], [
    (1, m(None, 'What do greetings that start with "Ẹ kú" do?', 'À quoi servent les salutations qui commencent par « Ẹ kú » ?',
          'Greet someone in what they are doing', ['Greet someone in what they are doing', 'Say goodbye forever', 'Ask for food', 'Count to ten'],
          ["Saluer quelqu'un dans ce qu'il fait", 'Dire adieu', 'Demander à manger', "Compter jusqu'à dix"],
          ex='"Ẹ kú" + the moment: work, home, sitting, a festival. There is one for almost everything!',
          exf="« Ẹ kú » + le moment : travail, maison, assis, fête. Il y en a pour presque tout !")),
    (4, m(None, 'You arrive at Bísí\'s home. Her family is inside. What do you call out?', 'Tu arrives chez Bísí. Sa famille est à l\'intérieur. Que dis-tu ?',
          'Ẹ kú ilé o!', ['Ẹ kú ilé o!', 'Ẹ kú iṣẹ́!', 'Ó dàárọ̀!', 'Mo lọ!'], talk=talk('woman', 'Ẹ wọlé!', True, 'Ẹ ṣé!'),
          ex='"Ẹ kú ilé" as you arrive; they answer "Ẹ wọlé!" = come in!', exf="« Ẹ kú ilé » en arrivant ; on répond « Ẹ wọlé ! » = entrez !")),
    (8, m(None, 'You have not seen the chief for a month. What do you say?', "Tu n'as pas vu le chef depuis un mois. Que dis-tu ?", 'Ẹ kú àtijọ́, sà',
          ['Ẹ kú àtijọ́, sà', 'Ẹ kú iṣẹ́', 'Káàbọ̀', 'Ó dìgbà'], talk=talk('elder', 'Ọmọ mi! Ìwọ nìyí!', True, 'Ẹ kú àtijọ́!'))),
    (12, act(None, 'Ẹ kú ìjókòó! Jókòó, jọ̀ọ́.', 'sit', 'woman', ['stand', 'come', 'water'], 'They are sitting: join them.', "Ils sont assis : rejoins-les.")),
    (15, m(None, 'Túndé passed his exams. What do you tell him?', 'Túndé a réussi ses examens. Que lui dis-tu ?', 'Ẹ kú oríire!',
           ['Ẹ kú oríire!', 'Ẹ má bínú!', 'Ó dàárọ̀!', 'Ẹ kú àtijọ́!'], talk=talk('ugo', 'Mo yege!', True, 'Ẹ ṣé!'),
           ex='"Mo yege" = I passed. "Ẹ kú oríire" = congratulations (to a friend you can also say "Kú oríire").',
           exf="« Mo yege » = j'ai réussi. « Ẹ kú oríire » = félicitations.")),
])

A = 'yo-s1c4-'
C4 = topic(A, [
    ('Báwo ni ilé?', 'How is your family?', 'Comment va ta famille ?', '"Ilé" = house, home, and also the family in it.', "« Ilé » = maison, et aussi la famille."),
    ('Ilé wà dáadáa', 'The family is fine', 'La famille va bien', None, None),
    ('Báwo ni àwọn ọmọ?', 'How are the children?', 'Comment vont les enfants ?', None, None),
    ('Wọ́n wà dáadáa', 'They are fine', 'Ils vont bien', None, None),
    ('Ẹ kí Màmá', 'Greet your mother for me', 'Salue ta mère pour moi', None, None),
    ('Ẹ̀gbọ́n', 'Older brother or sister', 'Grand frère ou grande sœur', None, None),
    ('Àbúrò', 'Younger brother or sister', 'Petit frère ou petite sœur', None, None),
], [
    (2, m(None, 'The chief asks: "Báwo ni ilé?" What does he want to know?', 'Le chef demande : « Báwo ni ilé ? » Que veut-il savoir ?',
          'How your family is', ['How your family is', 'Where your house is', 'What you ate', 'How old you are'],
          ['Comment va ta famille', 'Où est ta maison', "Ce que tu as mangé", 'Quel âge tu as'],
          talk=talk('elder', 'Ọmọ mi, báwo ni ilé?', False, 'Ó dáa!'))),
    (5, ty(None, 'Answer the chief: the family is fine.', 'Réponds au chef : la famille va bien.', 'Ilé wà dáadáa')),
    (8, m(None, 'Bísí says goodbye: "Ẹ kí Màmá!" What does she ask you to do?', 'Bísí te quitte : « Ẹ kí Màmá ! » Que te demande-t-elle ?',
          'Greet your mother for her', ['Greet your mother for her', 'Call your mother now', 'Cook for your mother', 'Go to the market'],
          ['Saluer ta mère pour elle', 'Appeler ta mère maintenant', 'Cuisiner pour ta mère', 'Aller au marché'],
          talk=talk('woman', 'Ó dàbọ̀! Ẹ kí Màmá!', True, 'Wọ́n á gbọ́!'))),
    (12, m(None, 'Kúnlé is older than Túndé. What is Kúnlé to Túndé?', 'Kúnlé est plus âgé que Túndé. Que est Kúnlé pour Túndé ?',
           'Ẹ̀gbọ́n', ['Ẹ̀gbọ́n', 'Àbúrò', 'Bàbá', 'Màmá'],
           ex='Yoruba says older (ẹ̀gbọ́n) or younger (àbúrò): not brother or sister. Age matters more than gender.',
           exf="Le yoruba dit aîné (ẹ̀gbọ́n) ou cadet (àbúrò) : pas frère ou sœur. L'âge compte plus que le genre.")),
    (16, act(None, 'Gbé omi wá fún Bàbá.', 'water', 'woman', ['sit', 'come', 'kola'], '"Fún Bàbá" = for father (the chief).', "« Fún Bàbá » = pour père (le chef).")),
])

C5 = revision('yo-s1c5-', [C1, C2, C3, C4])

C6 = day('yo-s1c6-', [
    (1, m(None, 'You reach the Ààfin, the king\'s palace. Olóyè Àjàyí sits on the veranda. What do you say?',
          "Tu arrives à l'Ààfin, le palais du roi. Olóyè Àjàyí est assis sur la véranda. Que dis-tu ?",
          'Ẹ kú ìjókòó, sà', ['Ẹ kú ìjókòó, sà', 'Káàbọ̀', 'Mo dé', 'Ó dàárọ̀'], talk=talk('elder', 'Ẹ kú àbọ̀, ọmọ mi!', True, 'Ẹ ṣé, sà!'))),
    (4, act(None, 'Wá síbí, ọmọ mi.', 'come', 'elder', ['sit', 'stand', 'water'], 'The chief calls you over.', "Le chef t'appelle.")),
    (7, act(None, 'Jókòó.', 'sit', 'elder', ['stand', 'come', 'kola'], 'Sit when the chief tells you to.', "Assieds-toi quand le chef te le dit.")),
    (10, act(None, 'Ẹ jọ̀ọ́, gbé obì wá fún Olóyè.', 'kola', 'woman', ['sit', 'come', 'water'], 'Kola (obì) for the chief: welcome and respect.',
             "La kola (obì) pour le chef : accueil et respect.", seated=True)),
    (13, act(None, 'Gbé omi wá.', 'water', 'elder', ['sit', 'come', 'kola'], 'Bring the chief water.', "Apporte de l'eau au chef.")),
    (16, ty(None, 'The chief asks after your family. Answer: they are fine.', 'Le chef demande des nouvelles de ta famille. Réponds : ils vont bien.',
            'Wọ́n wà dáadáa', talk=talk('elder', 'Báwo ni àwọn ará ilé?', False, 'Ó dáa!'))),
    (19, m(None, 'You leave the palace. What do you say to the chief?', 'Tu quittes le palais. Que dis-tu au chef ?', 'Ó dàbọ̀, sà',
           ['Ó dàbọ̀, sà', 'Ó dàbọ̀', 'Mo dé', 'Káàbọ̀'], ex='To an elder, add "sà" (sir) or "mà" (madam).', exf="À un ancien, ajoute « sà » ou « mà ».")),
], [C1, C2, C3, C4])

C7 = boss('yo-s1c7-',
          m(None, 'The chief\'s respect test. He walks in while you sit. What do you do first?', "L'épreuve du respect. Le chef entre alors que tu es assis. Que fais-tu d'abord ?",
            'Stand up and greet him', ['Stand up and greet him', 'Stay seated', 'Walk away', 'Wave from far'],
            ['Me lever et le saluer', 'Rester assis', "M'en aller", 'Faire signe de loin'],
            talk=talk('elder', 'Ẹ kú ìjókòó o!', True, 'Ó dáa!')),
          m(None, 'The chief smiles. What is "ọmọlúàbí"?', "Le chef sourit. Qu'est-ce qu'un « ọmọlúàbí » ?", 'A well-mannered person',
            ['A well-mannered person', 'A market trader', 'A drummer', 'A farmer'],
            ['Une personne bien élevée', 'Un commerçant', 'Un tambourineur', 'Un fermier'],
            ex='"Ọmọlúàbí" = a person of good character and manners: the Yoruba ideal. You are one now!',
            exf="« Ọmọlúàbí » = une personne de bon caractère : l'idéal yoruba. Tu en es un maintenant !",
            talk=talk('elder', 'Ọmọlúàbí ni ọ́!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('yo-s1c-1', 'Ẹ àti ìwọ: polite and friendly', 'Ẹ àti ìwọ : poli et familier', C1),
      ('yo-s1c-2', 'Ìkúnlẹ̀ àti ìdọ̀bálẹ̀: greeting elders', 'Ìkúnlẹ̀ àti ìdọ̀bálẹ̀ : saluer les anciens', C2),
      ('yo-s1c-3', 'Ẹ kú…: a greeting for every moment', 'Ẹ kú… : une salutation pour chaque moment', C3),
      ('yo-s1c-4', 'Báwo ni ilé? Asking after the family', 'Báwo ni ilé ? Demander des nouvelles de la famille', C4),
      ('yo-s1c-5', 'Revision: the respect chest', 'Révision : le coffre du respect', C5),
      ('yo-s1c-6', 'Ìbẹ̀wò sí Ààfin: a visit to the palace', 'Ìbẹ̀wò sí Ààfin : une visite au palais', C6),
      ('yo-s1c-7', "Ìdánwò ọ̀wọ̀: the chief's respect test", "Ìdánwò ọ̀wọ̀ : l'épreuve du respect", C7)]

if __name__ == '__main__':
    yk.write(START, END, 1, {1: S1, 2: S2, 3: S3})
