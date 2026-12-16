"""Wolof stage 1, Sunu gox (a Dakar neighbourhood): 3 sections x 7 lessons (12/15, notes/wolof-plan.md).
Mirrors IGBO stage 1 lesson for lesson (user: "everything is to be similar to igbo"):
  1 Greetings & introductions   2 Greetings through the day   3 Formal and everyday (elders, groups, the family)
Re-run:  python art/lessons/wolof_stage1.py      (sources: art/WOLOF_RESEARCH.md; every line needs native review)
"Salaam aleekum" -> "Maalekum salaam" = the greeting to anyone; "Na nga def?" = how are you (Wolof "you" fits anyone);
"Maa ngi fi rekk" = I am fine (I am just here). Verb + "naa" = I ... (dégg naa), verb + "-uma" = I ... not (dégguma).
Imperatives end in -al / -il / -ul (tëjal, ubbil, dellul). Official CLAD spelling: ë ñ ŋ x, double letters = long."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('lk', Path(__file__).resolve().parent / 'wolof_kit.py')
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
m, ty, talk, when, room, road, ball, act = lk.m, lk.ty, lk.talk, lk.when, lk.room, lk.road, lk.ball, lk.act
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
START, END = '  // >>> stage-1 (art/lessons/wolof_stage1.py)', '  // <<< stage-1'
TIMES_EN = ['Good morning', 'Good afternoon', 'Good evening', 'Good night']
TIMES_FR = ['Bonjour (le matin)', "Bon après-midi", 'Bonsoir', 'Bonne nuit']

# ══ Section 1: greetings & introductions (Igbo: Ndewo! / Adaeze's room / sounds / the way / revision / a day / test) ══
A = 'wo-l1-'
L1 = topic(A, [
    ('Salaam aleekum', 'Hello', 'Bonjour', '"Salaam aleekum" = peace be with you: hello, to anyone. The answer is "Maalekum salaam".',
     "« Salaam aleekum » = la paix soit avec vous : bonjour, à tout le monde. On répond « Maalekum salaam »."),
    ('Na nga def?', 'How are you?', 'Comment ça va ?', '"Na nga def?" = how are you? Wolof "you" (nga) is the same for anyone.',
     "« Na nga def ? » = comment ça va ? Le « tu » wolof (nga) est le même pour tout le monde."),
    ('Maa ngi fi rekk', 'I am fine', 'Je vais bien', '"Maa ngi fi rekk" = I am just here: the usual "I am fine".',
     "« Maa ngi fi rekk » = je suis juste là : le « je vais bien » de tous les jours."),
    ('Yow nag?', 'And you?', 'Et toi ?', '"Maa ngi fi rekk, yow nag?" = I am fine, and you?', "« Maa ngi fi rekk, yow nag ? » = je vais bien, et toi ?"),
    ('Tur', 'Name', 'Nom', None, None),
    ('Naka nga tudd?', 'What is your name?', "Comment tu t'appelles ?", '"Naka nga tudd?" = how are you called? (tudd = be called)',
     "« Naka nga tudd ? » = comment es-tu appelé ? (tudd = s'appeler)"),
    ('Jërëjëf', 'Thank you', 'Merci', '"Jërëjëf" = thank you. The answer is "Ñoo ko bokk" = we share it.',
     "« Jërëjëf » = merci. On répond « Ñoo ko bokk » = nous le partageons."),
], [
    (1, m(None, 'Moodu waves at you across the street. What is he saying?', "Moodu te fait signe de l'autre côté de la rue. Que dit-il ?", 'Hello',
          ['Hello', 'Goodbye', 'Thank you', 'Please'], ['Bonjour', 'Au revoir', 'Merci', "S'il te plaît"],
          ex='"Salaam aleekum!" = hello. You answer "Maalekum salaam!"', exf="« Salaam aleekum ! » = bonjour. Tu réponds « Maalekum salaam ! »",
          talk=talk('ugo', 'Salaam aleekum!', True, 'Maalekum salaam!'))),
    (4, m(None, 'Awa asks you something. What does she want to know?', 'Awa te demande quelque chose. Que veut-elle savoir ?',
          'How you are', ['How you are', 'Your name', 'Where you live', 'Your age'],
          ['Comment tu vas', 'Ton nom', 'Où tu habites', 'Ton âge'],
          ex='"Na nga def?" = how are you?', exf="« Na nga def ? » = comment ça va ?", talk=talk('woman', 'Salaam aleekum! Na nga def?', False, 'Maa ngi fi rekk!'))),
    (7, ty(None, 'Answer Awa: tell her you are fine.', "Réponds à Awa : dis-lui que tu vas bien.", 'Maa ngi fi rekk',
           '"Maa ngi fi rekk" = I am fine. You can add "yow nag?" = and you?', "« Maa ngi fi rekk » = je vais bien. Tu peux ajouter « yow nag ? » = et toi ?")),
    (10, m(None, 'What does Moodu ask you?', 'Que te demande Moodu ?', 'What is your name?',
           ['What is your name?', 'How are you?', 'Where are you going?', 'How old are you?'],
           ["Comment tu t'appelles ?", 'Comment ça va ?', 'Où vas-tu ?', 'Quel âge as-tu ?'],
           talk=talk('ugo', 'Naka nga tudd?'))),
    (11, ty(None, 'Answer Moodu with YOUR name: "Maa ngi tudd…"', "Réponds à Moodu avec TON prénom : « Maa ngi tudd… »",
            'Maa ngi tudd …', 'Maa ngi tudd… = My name is … (maa ngi = I am, tudd = called).',
            "Maa ngi tudd… = Je m'appelle … (maa ngi = je suis, tudd = appelé).",
            acceptPrefix='Maa ngi tudd', talk=talk('ugo', 'Naka nga tudd?', False, 'Dalal ak jàmm, {name}!'))),
    (14, m(None, 'What is Awa telling you?', 'Que te dit Awa ?', 'Her name', ['Her name', 'Her age', 'Her town', 'Her job'],
           ['Son prénom', 'Son âge', 'Sa ville', 'Son métier'], ex='"Maa ngi tudd Awa" = my name is Awa.',
           exf="« Maa ngi tudd Awa » = je m'appelle Awa.", talk=talk('woman', 'Maa ngi tudd Awa.'))),
    (17, m(None, 'In "sama tur", which word means "my"?', 'Dans « sama tur », quel mot veut dire « mon » ?', 'sama',
           ['sama', 'tur', 'sa', 'naka'],
           ex='"Sama" = my, "sa" = your. In Wolof "my" comes BEFORE the thing: sama tur = my name (Igbo puts it after: aha m).',
           exf="« Sama » = mon, « sa » = ton. En wolof, « mon » vient AVANT la chose : sama tur = mon nom.")),
    (20, m(None, 'Awa gives you an orange. What do you say?', 'Awa te donne une orange. Que dis-tu ?', 'Jërëjëf',
           ['Jërëjëf', 'Salaam aleekum', 'Maa ngi fi rekk', 'Na nga def'], talk=talk('woman', 'Jëlal!', False, 'Jërëjëf!'))),
])

A = 'wo-l2-'
L2 = topic(A, [
    ('Bunt', 'Door', 'Porte', None, None),
    ('Lampa', 'Lamp', 'Lampe', None, None),
    ('Kër', 'House, home', 'Maison', '"ë" is a short "uh": KUHR.', "« ë » est un « e » court, comme dans « le » : KEUR."),
    ('Ubbil', 'Open', 'Ouvre', '"Ubbi" = open; "-l" makes it a command: ubbil!', "« Ubbi » = ouvrir ; « -l » en fait un ordre : ubbil !"),
    ('Tëjal bunt bi', 'Close the door', 'Ferme la porte', '"Tëjal" = close (tëj + -al); "bunt bi" = the door. "Bi" = the, after the word.',
     "« Tëjal » = ferme (tëj + -al) ; « bunt bi » = la porte. « Bi » = le, la, après le mot."),
    ('Taalal', 'Light (a lamp, a fire)', 'Allume', None, None),
    ('Feyal lampa bi', 'Put out the lamp', 'Éteins la lampe', '"Fey" = put out, switch off.', "« Fey » = éteindre."),
    ('Su la neexee', 'Please', "S'il te plaît", '"Su la neexee" = if it pleases you: please.', "« Su la neexee » = si cela te plaît : s'il te plaît."),
], [
    (2, room(None, 'Su la neexee, tëjal bunt bi.', 'door', 'open', 'on', '"Su la neexee, tëjal bunt bi" = please, close the door.',
             "« Su la neexee, tëjal bunt bi » = ferme la porte, s'il te plaît.")),
    (6, room(None, 'Feyal lampa bi.', 'lamp', 'closed', 'on', '"Feyal lampa bi" = put out the lamp.', "« Feyal lampa bi » = éteins la lampe.")),
    (10, room(None, 'Su la neexee, ubbil bunt bi.', 'door', 'closed', 'off', '"Ubbil bunt bi" = open the door.', "« Ubbil bunt bi » = ouvre la porte.")),
    (14, room(None, 'Taalal lampa bi.', 'lamp', 'open', 'off', '"Taalal lampa bi" = light the lamp.', "« Taalal lampa bi » = allume la lampe.")),
    (17, room(None, 'Tëjal bunt bi.', 'door', 'open', 'off', 'The plain command: "Tëjal bunt bi!" = close the door! "Su la neexee" makes it polite.',
              "L'ordre simple : « Tëjal bunt bi ! » = ferme la porte ! « Su la neexee » le rend poli.")),
    (19, m(None, 'Awa says "Jërëjëf!" after you help her. What do you answer?', "Awa dit « Jërëjëf ! » après ton aide. Que réponds-tu ?",
           'Ñoo ko bokk', ['Ñoo ko bokk', 'Salaam aleekum', 'Na nga def', 'Feyal lampa bi'],
           ex='"Ñoo ko bokk" = we share it: the usual answer to thank you.',
           exf="« Ñoo ko bokk » = nous le partageons : la réponse habituelle à merci.",
           talk=talk('woman', 'Jërëjëf!', False, 'Ñoo ko bokk!'))),
])

A = 'wo-l3-'
L3 = topic(A, [
    ('Baax na', 'It is good', "C'est bien", '"Baax" = good, "na" = it is: baax na. The "aa" is long.', "« Baax » = bon, « na » = c'est : baax na. Le « aa » est long."),
    ('Ndox', 'Water', 'Eau', '"nd" is one sound at the start: n-DOKH.', "« nd » est un seul son au début : n-DOKH."),
    ('Dama xiif', 'I am hungry', "J'ai faim", '"x" is the rough "kh" of loch: dama KHEEF.', "« x » est le « kh » rauque de la jota espagnole : dama KHIIF."),
    ('Jógal', 'Stand up', 'Lève-toi', None, None),
    ('Dégg naa', 'I understand', 'Je comprends', '"Dégg" = hear, understand; "naa" = I.', "« Dégg » = entendre, comprendre ; « naa » = je."),
    ('Dégguma', 'I do not understand', 'Je ne comprends pas', '"-uma" at the END makes it "I ... not": dégguma.',
     "« -uma » à la FIN donne « je ne ... pas » : dégguma."),
    ('Waxaatal', 'Say it again', 'Répète', '"Wax" = speak, "-aat" = again: waxaatal = say it again.', "« Wax » = parler, « -aat » = encore : waxaatal = répète."),
    ('Ndànk ndànk', 'Slowly, little by little', 'Doucement, petit à petit', None, None),
], [
    (1, m(None, 'How is "ñ" said, as in "ñaar" (two)?', 'Comment se dit « ñ », comme dans « ñaar » (deux) ?', 'Like the ny in canyon',
          ['Like the ny in canyon', 'As "n" then "g"', 'Like "w"', 'It is silent'],
          ['Comme le gn de « montagne »', '« n » puis « g »', 'Comme « w »', 'Il est muet'],
          ex='ñ = the ny of canyon: ÑAAR (two). And ŋ = the ng of sing, even at the start of a word.',
          exf="ñ = le gn de « montagne » : ÑAAR (deux). Et ŋ = le ng de « parking », même en début de mot.")),
    (5, m(None, 'What do double letters mean in Wolof, as in "baax" or "Jërëjëf"?', 'Que veulent dire les lettres doubles en wolof, comme dans « baax » ?',
          'The sound is held longer', ['The sound is held longer', 'The word is shouted', 'The letter is silent', 'Nothing'],
          ['Le son est tenu plus longtemps', 'Le mot est crié', 'La lettre est muette', 'Rien'],
          ex='"baax" (good): the aa is long. Wolof has no tones, but long and short sounds matter.',
          exf="« baax » (bon) : le aa est long. Le wolof n'a pas de tons, mais les sons longs et courts comptent.")),
    (8, m(None, 'How do you say "I ... not" with a Wolof verb?', 'Comment dit-on « je ne ... pas » avec un verbe wolof ?', 'Add -uma to the verb',
          ['Add -uma to the verb', 'Put -uma before the verb', 'Say it louder', 'Change nothing'],
          ['Ajouter -uma au verbe', 'Mettre -uma avant le verbe', 'Le dire plus fort', 'Ne rien changer'],
          ex='"Dégg naa" = I understand, "Dégguma" = I do not understand.', exf="« Dégg naa » = je comprends, « Dégguma » = je ne comprends pas.")),
    (11, m(None, 'In "Dégg naa", what does "naa" mean?', 'Dans « Dégg naa », que veut dire « naa » ?', 'I',
           ['I', 'You', 'We', 'They'], ['Je', 'Tu', 'Nous', 'Ils'],
           ex='"Naa" = I, after the verb: dégg naa = I understand. "Nga" = you: dégg nga = you understand.',
           exf="« Naa » = je, après le verbe : dégg naa = je comprends. « Nga » = tu : dégg nga = tu comprends.")),
    (14, m(None, 'Which word means "stand up"?', 'Quel mot veut dire « lève-toi » ?', 'Jógal', ['Jógal', 'Ubbil', 'Tëjal', 'Taalal'])),
    (17, m(None, 'Awa speaks too fast. What do you say?', 'Awa parle trop vite. Que dis-tu ?', 'Su la neexee, waxaatal',
           ['Su la neexee, waxaatal', 'Dégg naa', 'Salaam aleekum', 'Jërëjëf'],
           ex='"Su la neexee, waxaatal" = please say it again. Add "ndànk ndànk" = slowly.', exf="« Su la neexee, waxaatal » = répète, s'il te plaît. Ajoute « ndànk ndànk » = doucement.",
           talk=talk('woman', 'Salaam aleekum! Na nga def? Naka nga tudd?', False))),
    (20, m(None, 'Moodu explains, and now you understand. What do you say?', 'Moodu explique, et maintenant tu comprends. Que dis-tu ?', 'Dégg naa',
           ['Dégg naa', 'Dégguma', 'Waxaatal', 'Salaam aleekum'])),
])

A = 'wo-l4-'
L4 = topic(A, [
    ('Marse', 'Market', 'Marché', None, None),
    ('Lekkool', 'School', 'École', None, None),
    ('Ndeyjoor', 'Right', 'Droite', '"Ci ndeyjoor" = on the right.', "« Ci ndeyjoor » = à droite."),
    ('Càmmooñ', 'Left', 'Gauche', '"Ci càmmooñ" = on the left.', "« Ci càmmooñ » = à gauche."),
    ('Jubal', 'Go straight', 'Va tout droit', '"Jubal" = go straight on.', "« Jubal » = va tout droit."),
    ('Siis', 'Chair', 'Chaise', None, None),
    ('Kees', 'Box, chest', 'Coffre', None, None),
], [
    (1, m(None, 'Moodu is lost. What is he asking?', 'Moodu est perdu. Que demande-t-il ?', 'Where is the market?',
          ['Where is the market?', 'Where is the school?', 'What is your name?', 'How are you?'],
          ['Où est le marché ?', "Où est l'école ?", "Comment tu t'appelles ?", 'Comment ça va ?'],
          ex='"Ana marse bi?" = where is the market? (ana = where is, bi = the)', exf="« Ana marse bi ? » = où est le marché ? (ana = où est, bi = le)",
          talk=talk('ugo', 'Ana marse bi?'))),
    (3, road(None, 'Jubal!', 'straight', '"Jubal" = go straight: the market is ahead.', "« Jubal » = va tout droit : le marché est devant.")),
    (6, road(None, 'Demal ci ndeyjoor!', 'right', '"Ci ndeyjoor" = to the right: the school. (demal = go)', "« Ci ndeyjoor » = à droite : l'école. (demal = va)")),
    (9, road(None, 'Demal ci càmmooñ!', 'left', '"Ci càmmooñ" = to the left: home.', "« Ci càmmooñ » = à gauche : la maison.")),
    (12, road(None, 'Dellul!', 'back', '"Dellul" = go back, return.', "« Dellul » = fais demi-tour, reviens.")),
    (15, ball(None, 'Tegal bal bi ci kow siis bi!', 'elu', '"Ci kow" = on top of: ci kow siis bi = on the chair. (tegal = put, bal = ball)', "« Ci kow » = sur : ci kow siis bi = sur la chaise. (tegal = mets, bal = ballon)")),
    (17, ball(None, 'Tegal bal bi ci suufu siis bi!', 'okpuru', '"Ci suufu" = under (suuf = the ground).', "« Ci suufu » = sous (suuf = le sol).")),
    (19, ball(None, 'Tegal bal bi ci biir kees bi!', 'ime', '"Ci biir" = in: ci biir kees bi = in the box.', "« Ci biir » = dans : ci biir kees bi = dans le coffre.")),
    (20, ball(None, 'Tegal bal bi ci wetu siis bi!', 'akuku', '"Ci wetu" = beside (wet = side).', "« Ci wetu » = à côté de (wet = côté).")),
])

L5 = revision('wo-l5-', [L1, L2, L3, L4])

L6 = day('wo-l6-', [
    (1, m(None, '7 in the morning. Moodu greets you. What does he say?', '7 h du matin. Moodu te salue. Que dit-il ?', 'Good morning',
          TIMES_EN, TIMES_FR,
          ex='"Jàmm nga fanaane?" = did you spend the night in peace? It IS the morning greeting. You answer "Jàmm rekk" = peace only.',
          exf="« Jàmm nga fanaane ? » = as-tu passé la nuit en paix ? C'EST le bonjour du matin. Tu réponds « Jàmm rekk » = la paix seulement.",
          talk=talk('ugo', 'Jàmm nga fanaane?', True, 'Jàmm rekk!'))),
    (3, ty(None, 'Greet Moodu in the morning: ask if he spent the night in peace.', "Salue Moodu le matin : demande-lui s'il a passé la nuit en paix.", 'Jàmm nga fanaane?',
           '"Jàmm nga fanaane?" = did you spend the night in peace? (jàmm = peace, fanaan = spend the night)', "« Jàmm nga fanaane ? » = as-tu passé la nuit en paix ?")),
    (5, m(None, '1 pm. Awa is back from the market. What does she say?', '13 h. Awa revient du marché. Que dit-elle ?', 'Good afternoon', TIMES_EN, TIMES_FR,
          ex='"Jàmm nga yendoo?" = did you spend the day in peace? The afternoon greeting.', exf="« Jàmm nga yendoo ? » = as-tu passé la journée en paix ? Le bonjour de l'après-midi.",
          talk=talk('woman', 'Jàmm nga yendoo?', True, 'Jàmm rekk!'))),
    (7, m(None, 'You bump into Moodu at the tap. What do you say?', 'Tu bouscules Moodu au robinet. Que dis-tu ?', 'Baal ma',
          ['Baal ma', 'Salaam aleekum', 'Waaw', 'Nanu dem'],
          ex='"Baal ma" = forgive me, sorry.', exf="« Baal ma » = pardonne-moi, pardon.")),
    (9, m(None, 'Awa is thirsty. What does she ask?', 'Awa a soif. Que demande-t-elle ?', 'Please give me water',
          ['Please give me water', 'Where is the water?', 'Thank you for the water', 'I am going home'],
          ["S'il te plaît, donne-moi de l'eau", "Où est l'eau ?", "Merci pour l'eau", 'Je rentre à la maison'],
          ex='"Su la neexee, may ma ndox": may ma = give me, ndox = water.', exf="« Su la neexee, may ma ndox » : may ma = donne-moi, ndox = eau.",
          talk=talk('woman', 'Su la neexee, may ma ndox.', False, 'Jërëjëf!'))),
    (11, ty(None, 'Awa shares her groundnuts with you. Type thank you.', "Awa partage ses arachides avec toi. Écris merci.",
            'Jërëjëf', '"Jërëjëf" = thank you; "Jërëjëf lool" = thank you very much.', "« Jërëjëf » = merci ; « Jërëjëf lool » = merci beaucoup.")),
    (13, m(None, '6 pm. Maam Ndiaye, the elder, greets you. What does he say?', "18 h. Maam Ndiaye, l'ancien, te salue. Que dit-il ?",
           'How is the evening, my child?', ['How is the evening, my child?', 'Good night, my friend', 'Thank you, my father', 'Welcome to my house'],
           ['Comment va la soirée, mon enfant ?', 'Bonne nuit, mon ami', 'Merci, mon père', 'Bienvenue chez moi'],
           ex='"Naka ngoon si, sama doom?" = how is the evening, my child? You answer "Jàmm rekk, Maam!"',
           exf="« Naka ngoon si, sama doom ? » = comment va la soirée, mon enfant ? Tu réponds « Jàmm rekk, Maam ! »",
           talk=talk('elder', 'Naka ngoon si, sama doom?', True, 'Jàmm rekk, Maam!'))),
    (15, when(None, 'Moodu is going to bed. What do you wish him?', 'Moodu va se coucher. Que lui souhaites-tu ?', 'Fanaanal jàmm',
              'Jàmm nga fanaane = morning, Jàmm nga yendoo = afternoon, Naka ngoon si = evening, Fanaanal jàmm = good night.',
              "Jàmm nga fanaane = le matin, Jàmm nga yendoo = l'après-midi, Naka ngoon si = le soir, Fanaanal jàmm = bonne nuit.")),
    (18, m(None, '9 pm. Awa goes home to sleep. What does she say?', '21 h. Awa rentre dormir. Que dit-elle ?', 'Good night', TIMES_EN, TIMES_FR,
           ex='"Fanaanal jàmm" = spend the night in peace: good night. You answer "Yow itam!" = you too.', exf="« Fanaanal jàmm » = passe la nuit en paix : bonne nuit. Tu réponds « Yow itam ! » = toi aussi.",
           talk=talk('woman', 'Fanaanal jàmm!', True, 'Yow itam!'))),
    (20, m(None, 'Awa says "Ba suba." What does it mean?', "Awa dit « Ba suba. » Qu'est-ce que ça veut dire ?",
           'See you tomorrow', ['See you tomorrow', 'Good morning', 'Come here', 'Sit down'],
           ['À demain', 'Bonjour', 'Viens ici', 'Assieds-toi'], ex='"Ba" = until, "suba" = the morning, tomorrow: until tomorrow.',
           exf="« Ba » = jusqu'à, « suba » = le matin, demain : à demain.", talk=talk('woman', 'Ba suba!', True, 'Waaw!'))),
], [L1, L2, L4])

L7 = boss('wo-l7-',
          ty(None, 'The elder tests you. Tell him YOUR name: "Maa ngi tudd…"', "L'ancien te met à l'épreuve. Dis-lui TON prénom : « Maa ngi tudd… »",
             'Maa ngi tudd …', 'Maa ngi tudd… = My name is …', "Maa ngi tudd… = Je m'appelle …",
             acceptPrefix='Maa ngi tudd', talk=talk('elder', 'Salaam aleekum, sama doom! Naka nga tudd?', True, 'Baax na, {name}!')),
          m(None, 'The elder is happy with you. What does "Baax na lool" mean?', "L'ancien est content. Que veut dire « Baax na lool » ?",
            'Very good', ['Very good', 'Go home', 'Sit down', 'Come back tomorrow'],
            ['Très bien', 'Rentre chez toi', 'Assieds-toi', 'Reviens demain'],
            ex='"Baax na" = it is good, "lool" = very. Now you are a child of the neighbourhood: Doomu gox!',
            exf="« Baax na » = c'est bien, « lool » = très. Te voilà enfant du quartier : Doomu gox !",
            talk=talk('elder', 'Baax na lool, sama doom!', True)),
          [L1, L2, L3, L4], L6)

S1 = [('wo-lesson-1', 'Salaam aleekum! Meet Moodu and Awa', 'Salaam aleekum ! Rencontre Moodu et Awa', L1),
      ('wo-lesson-2', "In Awa's room: open, close, light", "Dans la chambre d'Awa : ouvrir, fermer, allumer", L2),
      ('wo-lesson-3', 'Baax na, dégg naa: the sounds of Wolof', 'Baax na, dégg naa : les sons du wolof', L3),
      ('wo-lesson-4', 'Ana marse bi? Finding the way', 'Ana marse bi ? Trouver le chemin', L4),
      ('wo-lesson-5', 'Revision: the greetings chest', 'Révision : le coffre des salutations', L5),
      ('wo-lesson-6', 'Jàmm nga fanaane! A day in the neighbourhood', 'Jàmm nga fanaane ! Une journée au quartier', L6),
      ('wo-lesson-7', "Maam Ndiaye's test", "L'épreuve de Maam Ndiaye", L7)]

# ══ Section 2: greetings through the day (Igbo: morning / afternoon / evening + night / today-tomorrow-yesterday) ══
A = 'wo-s1b1-'
B1 = topic(A, [
    ('Suba', 'Morning', 'Le matin', '"Suba" = the morning, and also tomorrow.', "« Suba » = le matin, et aussi demain."),
    ('Jàmm nga fanaane?', 'Did you sleep in peace? (good morning)', 'As-tu passé la nuit en paix ? (bonjour)', '"Jàmm" = peace, "fanaan" = spend the night: the morning greeting.',
     "« Jàmm » = paix, « fanaan » = passer la nuit : le bonjour du matin."),
    ('Jàmm rekk', 'Peace only (I am fine)', 'La paix seulement (ça va)', None, None),
    ('Baax na lool', 'Very good', 'Très bien', '"Lool" = very, a lot.', "« Lool » = très, beaucoup."),
    ('Déedéet', 'No', 'Non', None, None),
    ('Waaw', 'Yes', 'Oui', None, None),
], [
    (1, m(None, 'Dawn in the neighbourhood. Moodu comes out of his house. What does he ask?', "L'aube au quartier. Moodu sort de chez lui. Que demande-t-il ?",
          'Did you sleep in peace?', ['Did you sleep in peace?', 'Are you hungry?', 'Where are you going?', 'Who are you?'],
          ['As-tu passé la nuit en paix ?', 'Tu as faim ?', 'Où vas-tu ?', 'Qui es-tu ?'],
          talk=talk('ugo', 'Jàmm nga fanaane?', True, 'Jàmm rekk!'))),
    (4, room(None, 'Jant bi fenk na. Feyal lampa bi.', 'lamp', 'closed', 'on', '"Jant bi fenk na" = the sun is up. Feyal lampa bi = put out the lamp.',
             "« Jant bi fenk na » = le soleil est levé. Feyal lampa bi = éteins la lampe.")),
    (7, room(None, 'Su la neexee, ubbil bunt bi.', 'door', 'closed', 'off', 'Morning air: open the door.', "L'air du matin : ouvre la porte.")),
    (10, m(None, 'You did NOT sleep well. What can you answer?', "Tu n'as PAS bien dormi. Que peux-tu répondre ?", 'Déedéet, fanaanuma bu baax',
           ['Déedéet, fanaanuma bu baax', 'Waaw, jàmm rekk', 'Jërëjëf', 'Fanaanal jàmm'],
           ex='"Déedéet" = no, and "-uma" makes it NOT: fanaanuma bu baax = I did not spend the night well.',
           exf="« Déedéet » = non, et « -uma » rend la phrase négative : fanaanuma bu baax = je n'ai pas bien passé la nuit.")),
    (13, act(None, 'Jàmm nga fanaane, sama doom? Toogal.', 'sit', 'elder', ['stand', 'come', 'water'],
             'The elder greets you and says "Toogal" = sit down.', "L'ancien te salue et dit « Toogal » = assieds-toi.")),
    (16, ty(None, 'Answer the elder: very good.', "Réponds à l'ancien : très bien.", 'Baax na lool',
            talk=talk('elder', 'Na nga def tey?', False, 'Baax na!'))),
])

A = 'wo-s1b2-'
B2 = topic(A, [
    ('Bëccëg', 'Midday', 'Midi', None, None),
    ('Jàmm nga yendoo?', 'Did you spend the day in peace?', 'As-tu passé la journée en paix ?', '"Yendu" = spend the day: the afternoon greeting.',
     "« Yendu » = passer la journée : le bonjour de l'après-midi."),
    ('Tàng na', 'It is hot', 'Il fait chaud', None, None),
    ('Kaay fii', 'Come here', 'Viens ici', '"Kaay" = come (a command), "fii" = here.', "« Kaay » = viens, « fii » = ici."),
    ('Indil ndox', 'Bring water', "Apporte de l'eau", '"Indil" = bring (indi + -l).', "« Indil » = apporte."),
    ('Noppalul', 'Rest', 'Repose-toi', None, None),
], [
    (1, m(None, 'Midday heat. Awa comes in from the sun. What does she say?', 'La chaleur de midi. Awa rentre du soleil. Que dit-elle ?',
          'How was your day? It is hot!', ['How was your day? It is hot!', 'Good morning! It is cold!', 'Good night! It is late!', 'Goodbye! It is raining!'],
          ['Comment va la journée ? Il fait chaud !', 'Bonjour ! Il fait froid !', 'Bonne nuit ! Il est tard !', 'Au revoir ! Il pleut !'],
          talk=talk('woman', 'Jàmm nga yendoo? Tàng na!', True, 'Jàmm rekk!'))),
    (5, m(None, 'Maam Ndiaye sits in the shade. Moodu says "Maam, noppalul." What does it mean?', "Maam Ndiaye est à l'ombre. Moodu dit « Maam, noppalul. » Qu'est-ce que ça veut dire ?",
          'Rest, grandparent', ['Rest, grandparent', 'Get up, grandparent', 'Eat, grandparent', 'Go home, grandparent'],
          ['Repose-toi, grand-parent', 'Lève-toi, grand-parent', 'Mange, grand-parent', 'Rentre, grand-parent'],
          ex='"Noppalul" = rest; "Maam" = grandparent, the respect word for an old person.', exf="« Noppalul » = repose-toi ; « Maam » = grand-parent.")),
    (11, act(None, 'Kaay fii!', 'come', 'woman', ['sit', 'stand', 'basket'], '"Kaay fii" = come here.', "« Kaay fii » = viens ici.")),
    (14, act(None, 'Su la neexee, indil ndox.', 'water', 'woman', ['sit', 'come', 'basket'], '"Indil ndox" = bring water.', "« Indil ndox » = apporte de l'eau.")),
    (17, m(None, '2 pm. You meet Moodu in the street. Which greeting fits?', '14 h. Tu croises Moodu dans la rue. Quelle salutation convient ?', 'Jàmm nga yendoo',
           ['Jàmm nga yendoo', 'Jàmm nga fanaane', 'Fanaanal jàmm', 'Ba suba'])),
])

A = 'wo-s1b3-'
B3 = topic(A, [
    ('Ngoon', 'Evening', 'Le soir', None, None),
    ('Guddi', 'Night', 'La nuit', None, None),
    ('Fanaanal jàmm', 'Good night', 'Bonne nuit', '"Fanaanal jàmm" = spend the night in peace: good night.', "« Fanaanal jàmm » = passe la nuit en paix : bonne nuit."),
    ('Lëndëm na', 'It is dark', 'Il fait sombre', None, None),
    ('Dama sonn', 'I am tired', 'Je suis fatigué', None, None),
    ('Yow itam', 'You too', 'Toi aussi', '"Itam" = too, also.', "« Itam » = aussi."),
], [
    (2, room(None, 'Lëndëm na. Taalal lampa bi.', 'lamp', 'open', 'off', '"Lëndëm na" = it is dark. Taalal lampa bi = light the lamp.',
             "« Lëndëm na » = il fait sombre. Taalal lampa bi = allume la lampe.")),
    (6, m(None, 'Moodu yawns: "Dama sonn." How is he?', 'Moodu bâille : « Dama sonn. » Comment va-t-il ?', 'He is tired',
          ['He is tired', 'He is hungry', 'He is happy', 'He is lost'], ['Il est fatigué', 'Il a faim', 'Il est content', 'Il est perdu'],
          talk=talk('ugo', 'Dama sonn.', False))),
    (9, room(None, 'Tëjal bunt bi. Fanaanal jàmm!', 'door', 'open', 'on', 'Night: close the door, then "Fanaanal jàmm" = good night.',
             "La nuit : ferme la porte, puis « Fanaanal jàmm » = bonne nuit.")),
    (12, m(None, 'Awa says "Fanaanal jàmm!" What do you answer?', 'Awa dit « Fanaanal jàmm ! » Que réponds-tu ?', 'Yow itam',
           ['Yow itam', 'Jàmm nga fanaane', 'Jàmm nga yendoo', 'Baal ma'], talk=talk('woman', 'Fanaanal jàmm!', True, 'Yow itam!'))),
    (16, when(None, '6 pm. You meet Awa at the tap. What do you say?', '18 h. Tu croises Awa au robinet. Que dis-tu ?', 'Naka ngoon si',
              'Evening: Naka ngoon si (how is the evening?). Going to bed: Fanaanal jàmm.', "Le soir : Naka ngoon si (comment va la soirée ?). Au coucher : Fanaanal jàmm.")),
])

A = 'wo-s1b4-'
B4 = topic(A, [
    ('Tey', 'Today', "Aujourd'hui", None, None),
    ('Ëllëg', 'Tomorrow', 'Demain', None, None),
    ('Démb', 'Yesterday', 'Hier', None, None),
    ('Ba beneen yoon', 'See you another time', 'À une prochaine fois', '"Beneen yoon" = another time.', "« Beneen yoon » = une autre fois."),
    ('Nanu dem', "Let's go", 'Allons-y', None, None),
    ('Pañe', 'Basket', 'Panier', None, None),
], [
    (1, m(None, 'Moodu says "Ba ëllëg!" When will you meet?', 'Moodu dit « Ba ëllëg ! » Quand vous verrez-vous ?', 'Tomorrow',
          ['Tomorrow', 'Today', 'Tonight', 'Never'], ['Demain', "Aujourd'hui", 'Ce soir', 'Jamais'],
          ex='"Ëllëg" = tomorrow; "ba" = until.', exf="« Ëllëg » = demain ; « ba » = jusqu'à.",
          talk=talk('ugo', 'Ba ëllëg!', True, 'Waaw!'))),
    (5, m(None, '"Démb dem naa marse." When did it happen?', '« Démb dem naa marse. » Quand est-ce arrivé ?', 'Yesterday',
          ['Yesterday', 'Today', 'Tonight', 'Every day'], ['Hier', "Aujourd'hui", 'Ce soir', 'Chaque jour'],
          ex='"Démb" = yesterday; "dem naa" = I went; "marse" = the market.',
          exf="« Démb » = hier ; « dem naa » = je suis allé ; « marse » = le marché.")),
    (10, act(None, 'Su la neexee, jëlal pañe bi.', 'basket', 'woman', ['sit', 'come', 'water'],
             '"Jëlal" = take, "pañe bi" = the basket.', "« Jëlal » = prends, « pañe bi » = le panier.")),
    (14, m(None, 'Which word means "today"?', "Quel mot veut dire « aujourd'hui » ?", 'Tey', ['Tey', 'Ëllëg', 'Démb', 'Guddi'])),
    (18, act(None, 'Jógal! Nanu dem.', 'stand', 'ugo', ['sit', 'come', 'yam'],
             '"Jógal" = stand up, "nanu dem" = let us go.', "« Jógal » = lève-toi, « nanu dem » = allons-y.")),
])

B5 = revision('wo-s1b5-', [B1, B2, B3, B4])

B6 = day('wo-s1b6-', [
    (1, m(None, 'Morning. Moodu asks "Jàmm nga fanaane?" What do you answer?', 'Le matin. Moodu demande « Jàmm nga fanaane ? » Que réponds-tu ?', 'Jàmm rekk',
          ['Jàmm rekk', 'Fanaanal jàmm', 'Naka ngoon si', 'Baal ma'], talk=talk('ugo', 'Jàmm nga fanaane?', True, 'Baax na!'))),
    (4, room(None, 'Jant bi fenk na. Feyal lampa bi.', 'lamp', 'open', 'on', 'The sun is up: put out the lamp.', "Le soleil est levé : éteins la lampe.")),
    (7, act(None, 'Sama doom, su la neexee, indil ndox.', 'water', 'elder', ['sit', 'come', 'yam'], 'The elder asks for water.', "L'ancien demande de l'eau.")),
    (10, when(None, '1 pm: Awa comes by.', '13 h : Awa passe.', 'Jàmm nga yendoo', talk=talk('woman', 'Jàmm nga yendoo!', True))),
    (13, when(None, '7 pm: Maam Ndiaye walks past.', '19 h : Maam Ndiaye passe.', 'Naka ngoon si')),
    (16, room(None, 'Lëndëm na. Taalal lampa bi.', 'lamp', 'closed', 'off', 'It is dark: light the lamp.', "Il fait sombre : allume la lampe.")),
    (19, m(None, 'Night. Awa says "Fanaanal jàmm!" What do you answer?', 'La nuit. Awa dit « Fanaanal jàmm ! » Que réponds-tu ?', 'Yow itam',
           ['Yow itam', 'Jàmm nga fanaane', 'Jàmm nga yendoo', 'Baal ma'], talk=talk('woman', 'Fanaanal jàmm!', True))),
], [B1, B2, B3, B4])

B7 = boss('wo-s1b7-',
          m(None, 'The greetings test. Maam Ndiaye says "Jàmm nga fanaane!" What is the best answer?', "L'épreuve des salutations. Maam Ndiaye dit « Jàmm nga fanaane ! » Quelle est la meilleure réponse ?",
            'Jàmm rekk, Maam', ['Jàmm rekk, Maam', 'Jàmm rekk, sama xarit', 'Fanaanal jàmm', 'Déedéet'], talk=talk('elder', 'Jàmm nga fanaane!', True, 'Baax na!'),
            ex='He is an elder, so add "Maam" (grandparent). "Sama xarit" (my friend) is for someone your age.',
            exf="C'est un ancien, alors ajoute « Maam » (grand-parent). « Sama xarit » (mon ami) est pour quelqu'un de ton âge."),
          m(None, 'The elder nods: "Xam nga nuyu!" What does he say?', "L'ancien hoche la tête : « Xam nga nuyu ! » Que dit-il ?", 'You know how to greet!',
            ['You know how to greet!', 'You are late!', 'Go to school!', 'Bring water!'],
            ['Tu sais saluer !', 'Tu es en retard !', "Va à l'école !", "Apporte de l'eau !"],
            ex='"Xam nga" = you know, "nuyu" = to greet.', exf="« Xam nga » = tu sais, « nuyu » = saluer.",
            talk=talk('elder', 'Xam nga nuyu!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('wo-s1b-1', 'Suba: the morning', 'Suba : le matin', B1),
      ('wo-s1b-2', 'Bëccëg: midday and afternoon', "Bëccëg : midi et l'après-midi", B2),
      ('wo-s1b-3', 'Ngoon, guddi: evening and night', 'Ngoon, guddi : le soir et la nuit', B3),
      ('wo-s1b-4', 'Tey, ëllëg, démb: today, tomorrow, yesterday', "Tey, ëllëg, démb : aujourd'hui, demain, hier", B4),
      ('wo-s1b-5', 'Revision: the greetings chest', 'Révision : le coffre des salutations', B5),
      ('wo-s1b-6', 'Bés bu lépp: a day of greetings', 'Bés bu lépp : une journée de salutations', B6),
      ('wo-s1b-7', 'The greetings test', "L'épreuve des salutations", B7)]

# ══ Section 3: formal and everyday (Igbo: Kedụ vs Ndewo / greeting elders / a group / the family / visit / test) ══
A = 'wo-s1c1-'
C1 = topic(A, [
    ('Jàmm nga am?', 'Are you at peace?', 'Es-tu en paix ?', '"Jàmm nga am?" = do you have peace? The longer, warmer way to ask how someone is.',
     "« Jàmm nga am ? » = as-tu la paix ? La façon plus longue et plus chaleureuse de demander comment on va."),
    ('Jàmm rekk, alxamdulilaa', 'Peace only, praise God', 'La paix seulement, Dieu merci', 'The usual answer: peace only, thanks be to God.', "La réponse habituelle : la paix seulement, Dieu merci."),
    ('Danga réer!', 'Long time no see!', 'Ça fait longtemps !', '"Danga réer" = you are lost! Said with a smile to someone you have not seen for a while.',
     "« Danga réer » = tu es perdu ! Dit en souriant à quelqu'un qu'on n'a pas vu depuis longtemps."),
    ('Sama xarit', 'My friend', 'Mon ami', None, None),
    ('Sama doom', 'My child', 'Mon enfant', None, None),
], [
    (1, m(None, 'Moodu, your friend, calls out to you. What is he asking?', 'Moodu, ton ami, te lance un mot. Que demande-t-il ?', 'How are you?',
          ['How are you?', 'Where are you?', 'Are you hungry?', 'Who is that?'], ['Comment ça va ?', 'Où es-tu ?', 'Tu as faim ?', "C'est qui ?"],
          talk=talk('ugo', 'Salaam aleekum, sama xarit! Na nga def?', True, 'Maa ngi fi rekk!'))),
    (4, m(None, 'How do you greet an older man politely?', 'Comment salues-tu poliment un homme plus âgé ?', 'Salaam aleekum, Baay',
          ['Salaam aleekum, Baay', 'Na nga def, sama xarit', 'Danga réer', 'Yow itam'],
          ex='With an elder, start with "Salaam aleekum" and a title: Baay (father, sir), Yaay (mother, madam), Maam. "Sama xarit" is for friends.',
          exf="Avec un ancien, commence par « Salaam aleekum » et un titre : Baay (père, monsieur), Yaay (mère, madame), Maam. « Sama xarit » est pour les amis.")),
    (8, m(None, 'You have not seen Awa for weeks. What does she say?', "Tu n'as pas vu Awa depuis des semaines. Que dit-elle ?", 'Long time no see!',
          ['Long time no see!', 'See you tomorrow!', 'Good night!', 'Sit down!'], ['Ça fait longtemps !', 'À demain !', 'Bonne nuit !', 'Assieds-toi !'],
          talk=talk('woman', 'Salaam aleekum! Danga réer!', True, 'Maa ngi fi rekk!'))),
    (12, ty(None, 'Maam asks "Jàmm nga am?" Answer: peace only.', 'Maam demande « Jàmm nga am ? » Réponds : la paix seulement.', 'Jàmm rekk',
            talk=talk('elder', 'Jàmm nga am, sama doom?', False))),
    (16, act(None, 'Salaam aleekum, sama doom. Toogal.', 'sit', 'elder', ['stand', 'come', 'water'], '"Sama doom" = my child: elders call young people this. "Toogal" = sit down.',
             "« Sama doom » = mon enfant : les anciens appellent ainsi les jeunes. « Toogal » = assieds-toi.")),
])

A = 'wo-s1c2-'
C2 = topic(A, [
    ('Baay', 'Father, sir', 'Père, monsieur', None, None),
    ('Yaay', 'Mother, madam', 'Mère, madame', '"Yaay" = mother; also how you greet any older woman.', "« Yaay » = mère ; aussi pour saluer toute femme plus âgée."),
    ('Maam', 'Grandparent', 'Grand-parent', '"Maam" = grandfather or grandmother, and the respect word for any old person.', "« Maam » = grand-père ou grand-mère, et le mot de respect pour toute personne âgée."),
    ('Mag', 'Older brother or sister', 'Grand frère, grande sœur', '"Mag" = someone older than you: an older brother or sister, an elder.', "« Mag » = quelqu'un de plus âgé : un grand frère, une grande sœur, un ancien."),
    ('Rakk', 'Younger brother or sister', 'Petit frère, petite sœur', None, None),
    ('Loxo ndeyjoor', 'The right hand', 'La main droite', '"Loxo" = hand, "ndeyjoor" = right: give and take with the right hand.',
     "« Loxo » = main, « ndeyjoor » = droite : on donne et on reçoit de la main droite."),
], [
    (1, m(None, 'An older woman greets you: "Salaam aleekum!" What do you answer?', 'Une femme plus âgée te salue : « Salaam aleekum ! » Que réponds-tu ?', 'Maalekum salaam, Yaay',
          ['Maalekum salaam, Yaay', 'Maalekum salaam, sama xarit', 'Maalekum salaam, Baay', 'Jërëjëf'],
          ex='Add who greeted you: an older woman = "Yaay".', exf="Ajoute qui t'a salué : une femme plus âgée = « Yaay »."),
     ),
    (4, m(None, "Moodu's father greets you: \"Jàmm nga yendoo!\" What do you answer?", 'Le père de Moodu te salue : « Jàmm nga yendoo ! » Que réponds-tu ?', 'Jàmm rekk, Baay',
          ['Jàmm rekk, Baay', 'Jàmm rekk, Yaay', 'Jàmm rekk, sama xarit', 'Fanaanal jàmm'])),
    (8, m(None, 'Maam Ndiaye greets you. What do you answer?', 'Maam Ndiaye te salue. Que réponds-tu ?', 'Jàmm rekk, Maam',
          ['Jàmm rekk, Maam', 'Jàmm rekk, sama xarit', 'Yow itam', 'Baal ma'], talk=talk('elder', 'Naka ngoon si, sama doom!', True, 'Baax na!'))),
    (12, m(None, 'You are sitting and Maam walks in. What do you do?', 'Tu es assis et Maam entre. Que fais-tu ?', 'Greet first, politely',
           ['Greet first, politely', 'Stay seated, say nothing', 'Leave the room', 'Call them by their first name'],
           ['Saluer en premier, poliment', 'Rester assis sans rien dire', 'Quitter la pièce', 'Dire leur prénom'],
           ex='The younger person greets first: "Salaam aleekum, Maam", then asks after the family.',
           exf="Le plus jeune salue en premier : « Salaam aleekum, Maam », puis demande des nouvelles de la famille."),
     ),
    (16, m(None, 'You hand Maam a glass of tea. How do you give it?', 'Tu tends un verre de thé à Maam. Comment le donnes-tu ?', 'With the right hand',
           ['With the right hand', 'With the left hand', 'You throw it', 'You leave it on the floor'],
           ['Avec la main droite', 'Avec la main gauche', 'Tu le lances', 'Tu le poses par terre'],
           ex='Give and take with the right hand (or both hands). The left hand is not used to give.',
           exf="On donne et on reçoit de la main droite (ou des deux mains). La main gauche ne sert pas à donner.")),
])

A = 'wo-s1c3-'
C3 = topic(A, [
    ('Ñépp', 'Everyone', 'Tout le monde', None, None),
    ('Na ngeen def?', 'How are you all?', 'Comment allez-vous ?', '"Ngeen" = you (many people).', "« Ngeen » = vous (plusieurs personnes)."),
    ('Ñu ngi fi rekk', 'We are fine', 'Nous allons bien', '"Ñu ngi fi rekk" = we are just here: we are fine.', "« Ñu ngi fi rekk » = nous sommes juste là : nous allons bien."),
    ('Maa ngi dem', 'I am off, I am going', "Je m'en vais", None, None),
    ('Demal ak jàmm', 'Go in peace', 'Va en paix', '"Demal ak jàmm" = go in peace: said to the one who leaves.', "« Demal ak jàmm » = va en paix : à celui qui part."),
    ('Ba ci kanam', 'See you later', 'À plus tard', '"Ba ci kanam" = until ahead: see you later. Said by the one who leaves.', "« Ba ci kanam » = jusqu'à plus loin : à plus tard. Dit par celui qui part."),
    ('Dalal ak jàmm', 'Welcome', 'Bienvenue', '"Dalal ak jàmm" = land in peace: welcome.', "« Dalal ak jàmm » = pose-toi en paix : bienvenue."),
], [
    (1, m(None, 'Maam asks the group "Na ngeen def?" What do you all answer?', 'Maam demande au groupe « Na ngeen def ? » Que répondez-vous tous ?', 'Ñu ngi fi rekk',
          ['Ñu ngi fi rekk', 'Maa ngi fi rekk', 'Fanaanal jàmm', 'Yow itam'], talk=talk('elder', 'Salaam aleekum ñépp! Na ngeen def?', True, 'Baax na!'))),
    (5, ty(None, 'Greet a room of people.', 'Salue une pièce pleine de monde.', 'Salaam aleekum ñépp')),
    (9, m(None, 'Awa says "Maa ngi dem." What is happening?', 'Awa dit « Maa ngi dem. » Que se passe-t-il ?', 'She is leaving',
          ['She is leaving', 'She is arriving', 'She is eating', 'She is sleeping'], ['Elle part', 'Elle arrive', 'Elle mange', 'Elle dort'],
          talk=talk('woman', 'Maa ngi dem.', True, 'Demal ak jàmm!'))),
    (13, m(None, "You are leaving Maam's home. What do you say?", "Tu quittes la maison de Maam. Que dis-tu ?", 'Ba ci kanam',
           ['Ba ci kanam', 'Demal ak jàmm', 'Dalal ak jàmm', 'Jàmm nga fanaane'],
           ex='The one who leaves says "Ba ci kanam" (see you later); the one who stays answers "Demal ak jàmm" (go in peace).',
           exf="Celui qui part dit « Ba ci kanam » (à plus tard) ; celui qui reste répond « Demal ak jàmm » (va en paix).")),
    (17, m(None, 'Moodu is back from Thiès. What do you say?', 'Moodu revient de Thiès. Que dis-tu ?', 'Dalal ak jàmm',
           ['Dalal ak jàmm', 'Demal ak jàmm', 'Fanaanal jàmm', 'Baal ma'], talk=talk('ugo', 'Ñibbi naa!', True, 'Dalal ak jàmm!'),
           ex='"Dalal ak jàmm" = welcome. "Ñibbi naa" = I am back home.', exf="« Dalal ak jàmm » = bienvenue. « Ñibbi naa » = je suis rentré.")),
])

A = 'wo-s1c4-'
C4 = topic(A, [
    ('Njaboot', 'Family', 'Famille', None, None),
    ('Ana waa kër ga?', 'How is everyone at home?', 'Comment va la famille ?', '"Waa kër ga" = the people of the house. "Ana" = where are they, how are they.',
     "« Waa kër ga » = les gens de la maison. « Ana » = où sont-ils, comment vont-ils."),
    ('Sa yaay', 'Your mother', 'Ta mère', '"Sa" = your, "yaay" = mother.', "« Sa » = ta, « yaay » = mère."),
    ('Nuyul ma sa yaay', 'Greet your mother for me', 'Salue ta mère pour moi', '"Nuyul ma…" = greet … for me.', "« Nuyul ma… » = salue … pour moi."),
    ('Ndeysaan', 'Poor you, sorry', 'Le pauvre, désolé', '"Ndeysaan" = sorry, poor thing: when someone is hurt or sad.', "« Ndeysaan » = désolé, le pauvre : quand quelqu'un a mal ou est triste."),
    ('Doom', 'Child', 'Enfant', None, None),
], [
    (1, m(None, 'Maam asks you something. What does he want to know?', 'Maam te demande quelque chose. Que veut-il savoir ?', 'How your family is',
          ['How your family is', 'Your name', 'Where the market is', 'If you are hungry'],
          ['Comment va ta famille', 'Ton nom', 'Où est le marché', 'Si tu as faim'],
          talk=talk('elder', 'Ana waa kër ga?', False, 'Ñu ngi fa!'))),
    (5, m(None, 'Awa says goodbye: "Nuyul ma sa yaay!" What does she ask?', 'Awa dit au revoir : « Nuyul ma sa yaay ! » Que demande-t-elle ?',
          'To greet your mother for her', ['To greet your mother for her', 'To call your mother', 'To bring your mother', 'To thank your mother'],
          ['De saluer ta mère de sa part', "D'appeler ta mère", "D'amener ta mère", 'De remercier ta mère'],
          talk=talk('woman', 'Nuyul ma sa yaay!', True, 'Waaw!'))),
    (9, m(None, 'Moodu falls and hurts his knee. What do you say?', 'Moodu tombe et se fait mal au genou. Que dis-tu ?', 'Ndeysaan',
          ['Ndeysaan', 'Dalal ak jàmm', 'Salaam aleekum', 'Nanu dem'], ex='"Ndeysaan" = poor you, sorry: when someone is hurt. "Baal ma" = sorry for your own mistake.',
          exf="« Ndeysaan » = le pauvre, désolé : quand quelqu'un a mal. « Baal ma » = pardon pour ta propre erreur.", talk=talk('ugo', 'Waay!', False, 'Ndeysaan!'))),
    (13, m(None, 'Which word means "family"?', 'Quel mot veut dire « famille » ?', 'Njaboot', ['Njaboot', 'Doom', 'Pañe', 'Marse'])),
    (17, act(None, 'Su la neexee, indil ndox, sama doom.', 'water', 'elder', ['sit', 'stand', 'come'], 'Bring the elder water, with the right hand.',
             "Apporte de l'eau à l'ancien, de la main droite.")),
])

C5 = revision('wo-s1c5-', [C1, C2, C3, C4])

C6 = day('wo-s1c6-', [
    (1, m(None, "You arrive at Maam Ndiaye's home in the morning. What do you say?", "Tu arrives chez Maam Ndiaye le matin. Que dis-tu ?", 'Jàmm nga fanaane, Maam',
          ['Jàmm nga fanaane, Maam', 'Fanaanal jàmm, Maam', 'Demal ak jàmm, Maam', 'Baal ma, Maam'], talk=talk('elder', 'Dalal ak jàmm, sama doom!', True))),
    (4, act(None, 'Toogal, sama doom.', 'sit', 'elder', ['stand', 'come', 'water'], '"Toogal" = sit down.', "« Toogal » = assieds-toi.")),
    (7, m(None, 'An older woman comes in: "Salaam aleekum!" What do you answer?', 'Une femme âgée entre : « Salaam aleekum ! » Que réponds-tu ?', 'Maalekum salaam, Yaay',
          ['Maalekum salaam, Yaay', 'Maalekum salaam, Baay', 'Maalekum salaam, sama xarit', 'Baal ma'])),
    (10, act(None, 'Su la neexee, indil ndox.', 'water', 'elder', ['sit', 'come', 'yam'], 'Bring the elder water, with the right hand.', "Apporte de l'eau à l'ancien, de la main droite.")),
    (13, m(None, 'Maam tells you his leg hurts. What do you say?', 'Maam te dit que sa jambe lui fait mal. Que dis-tu ?', 'Ndeysaan, Maam',
           ['Ndeysaan, Maam', 'Dalal ak jàmm, Maam', 'Nanu dem, Maam', 'Jàmm nga fanaane, Maam'])),
    (16, act(None, 'Jógal, sama doom.', 'stand', 'elder', ['sit', 'come', 'yam'], '"Jógal" = stand up: it is time to go.', "« Jógal » = lève-toi : il est l'heure de partir.")),
    (19, m(None, 'You leave. What do you say to Maam?', 'Tu pars. Que dis-tu à Maam ?', 'Ba ci kanam, Maam',
           ['Ba ci kanam, Maam', 'Dalal ak jàmm, Maam', 'Ndeysaan, Maam', 'Jàmm nga fanaane, Maam'])),
], [C1, C2, C3, C4])

C7 = boss('wo-s1c7-',
          m(None, "The elder's respect test. He offers you a bowl of food. What do you do?", "L'épreuve du respect. L'ancien t'offre un bol de nourriture. Que fais-tu ?",
            'Take it with the right hand and give thanks', ['Take it with the right hand and give thanks', 'Grab it with the left hand, saying nothing', 'Say Demal ak jàmm and leave', 'Say Déedéet'],
            ['Le prendre de la main droite et remercier', "L'attraper de la main gauche sans rien dire", 'Dire Demal ak jàmm et partir', 'Dire Déedéet'],
            talk=talk('elder', 'Jëlal, sama doom.', True, 'Jërëjëf, Maam!')),
          m(None, 'The elder smiles: "Doom ju baax nga!" What does it mean?', "L'ancien sourit : « Doom ju baax nga ! » Qu'est-ce que ça veut dire ?", 'You are a good child',
            ['You are a good child', 'You are late', 'You are a drummer', 'You are hungry'],
            ['Tu es un bon enfant', 'Tu es en retard', 'Tu es tambourineur', 'Tu as faim'],
            ex='"Doom ju baax" = a good child, "nga" = you are. That is you now!',
            exf="« Doom ju baax » = un bon enfant, « nga » = tu es. C'est toi maintenant !",
            talk=talk('elder', 'Doom ju baax nga!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('wo-s1c-1', 'Na nga def? Jàmm nga am? Everyday and warm', 'Na nga def ? Jàmm nga am ? Familier et chaleureux', C1),
      ('wo-s1c-2', 'Baay, Yaay, Maam: greeting elders', 'Baay, Yaay, Maam : saluer les anciens', C2),
      ('wo-s1c-3', 'Na ngeen def? A group, hello and goodbye', 'Na ngeen def ? Un groupe, bonjour et au revoir', C3),
      ('wo-s1c-4', 'Ana waa kër ga? Asking after the family', 'Ana waa kër ga ? Demander des nouvelles de la famille', C4),
      ('wo-s1c-5', 'Revision: the respect chest', 'Révision : le coffre du respect', C5),
      ('wo-s1c-6', 'A visit to Maam Ndiaye', 'Une visite chez Maam Ndiaye', C6),
      ('wo-s1c-7', "Maam Ndiaye's respect test", "L'épreuve du respect de Maam Ndiaye", C7)]

if __name__ == '__main__':
    lk.write(START, END, 1, {1: S1, 2: S2, 3: S3})
