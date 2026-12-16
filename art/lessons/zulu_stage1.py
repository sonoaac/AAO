"""Zulu stage 1, Esigcawini (the village meeting place): 3 sections x 7 lessons (12/13, notes/zulu-plan.md).
  1 Greetings & introductions   2 Greetings through the day   3 Respect: Sanibonani, Baba / Mama / Gogo / Mkhulu, goodbyes, Uxolo
Re-run:  python art/lessons/zulu_stage1.py      (sources: art/ZULU_RESEARCH.md; every line needs native review)
Zulu "you" is u- for one, ni- for many (Unjani? / Ninjani?); the plural is also used to greet one elder with respect.
Goodbye depends on who leaves: the one leaving says Sala kahle (stay well), the one staying says Hamba kahle (go well)."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('zk', Path(__file__).resolve().parent / 'zulu_kit.py')
zk = importlib.util.module_from_spec(spec); spec.loader.exec_module(zk)
m, ty, talk, when, room, road, ball, act = zk.m, zk.ty, zk.talk, zk.when, zk.room, zk.road, zk.ball, zk.act
topic, day, revision, boss = zk.topic, zk.day, zk.revision, zk.boss
START, END = '  // >>> stage-1 (art/lessons/zulu_stage1.py)', '  // <<< stage-1'
TIMES_EN = ['Did you sleep well?', 'Hello', 'Have a good day', 'Sleep well']
TIMES_FR = ['Tu as bien dormi ?', 'Bonjour', 'Bonne journée', 'Dors bien']

# ══ Section 1: greetings & introductions ════════════════════════════════════════════════════════════════════════
A = 'zu-l1-'
L1 = topic(A, [
    ('Sawubona', 'Hello', 'Bonjour', '"Sawubona" = hello, to one person. It means "I see you".',
     "« Sawubona » = bonjour, à une personne. Ça veut dire « je te vois »."),
    ('Yebo', 'Yes', 'Oui', '"Yebo" = yes. "Yebo, sawubona" is the answer to Sawubona: yes, I see you too.',
     "« Yebo » = oui. « Yebo, sawubona » est la réponse à Sawubona : oui, je te vois aussi."),
    ('Unjani?', 'How are you?', 'Comment ça va ?', '"Unjani?" = how are you? (to one person)', "« Unjani ? » = comment vas-tu ? (à une personne)"),
    ('Ngiyaphila', 'I am well', 'Je vais bien', '"Ngi-ya-phila" = I am living well: the answer to Unjani.', "« Ngi-ya-phila » = je vis bien : la réponse à Unjani."),
    ('Igama', 'Name', 'Nom', None, None),
    ('Ngubani igama lakho?', 'What is your name?', "Comment tu t'appelles ?", '"Ngubani" = who is it, "igama lakho" = your name: "who is your name?"',
     "« Ngubani » = qui est-ce, « igama lakho » = ton nom : « qui est ton nom ? »"),
    ('Ngiyabonga', 'Thank you', 'Merci', '"Ngi-ya-bonga" = I am thanking.', "« Ngi-ya-bonga » = je remercie."),
], [
    (1, m(None, 'Sipho waves at you across the meeting place. What is he saying?', "Sipho te fait signe de l'autre côté de la place. Que dit-il ?", 'Hello',
          ['Hello', 'Goodbye', 'Thank you', 'Please'], ['Bonjour', 'Au revoir', 'Merci', "S'il te plaît"],
          ex='"Sawubona!" = hello ("I see you"). The answer: "Yebo, sawubona!"', exf="« Sawubona ! » = bonjour (« je te vois »). On répond : « Yebo, sawubona ! »",
          talk=talk('ugo', 'Sawubona!', True, 'Yebo, sawubona!'))),
    (4, m(None, 'Nomsa asks you something. What does she want to know?', 'Nomsa te demande quelque chose. Que veut-elle savoir ?',
          'How you are', ['How you are', 'Your name', 'Where you live', 'Your age'],
          ['Comment tu vas', 'Ton nom', 'Où tu habites', 'Ton âge'],
          ex='"Unjani?" = how are you?', exf="« Unjani ? » = comment vas-tu ?", talk=talk('woman', 'Unjani?', False, 'Ngiyaphila!'))),
    (7, ty(None, 'Answer Nomsa: tell her you are well.', "Réponds à Nomsa : dis-lui que tu vas bien.", 'Ngiyaphila',
           '"Ngiyaphila" = I am well. You can add "wena unjani?" = and you?', "« Ngiyaphila » = je vais bien. Tu peux ajouter « wena unjani ? » = et toi ?")),
    (10, m(None, 'What does Sipho ask you?', 'Que te demande Sipho ?', 'What is your name?',
           ['What is your name?', 'How are you?', 'Where are you going?', 'How old are you?'],
           ["Comment tu t'appelles ?", 'Comment ça va ?', 'Où vas-tu ?', 'Quel âge as-tu ?'],
           talk=talk('ugo', 'Ngubani igama lakho?'))),
    (11, ty(None, 'Answer Sipho with YOUR name: "Igama lami ngu…" (the name joins on: nguSipho)',
            "Réponds à Sipho avec TON prénom : « Igama lami ngu… » (le prénom se colle : nguSipho)",
            'Igama lami ngu…', 'Igama lami ngu… = My name is … (igama = name, lami = my, ngu- = it is; it joins the name: nguNomsa)',
            "Igama lami ngu… = Je m'appelle … (igama = nom, lami = mon, ngu- = c'est ; il se colle au prénom : nguNomsa)",
            acceptPrefix='Igama lami ngu', talk=talk('ugo', 'Ngubani igama lakho?', False, 'Siyakwamukela, {name}!'))),
    (14, m(None, 'What is Nomsa telling you?', 'Que te dit Nomsa ?', 'Her name', ['Her name', 'Her age', 'Her town', 'Her job'],
           ['Son prénom', 'Son âge', 'Sa ville', 'Son métier'], ex='"Igama lami nguNomsa" = my name is Nomsa. (Nomsa means "kindness".)',
           exf="« Igama lami nguNomsa » = je m'appelle Nomsa. (Nomsa veut dire « bonté ».)", talk=talk('woman', 'Igama lami nguNomsa.'))),
    (17, m(None, 'In "igama lami", which word means "my"?', 'Dans « igama lami », quel mot veut dire « mon » ?', 'lami',
           ['lami', 'igama', 'lakho', 'yebo'],
           ex='"Igama" = name, "lami" = my, "lakho" = your: the word for "my" comes AFTER the thing in Zulu.',
           exf="« Igama » = nom, « lami » = mon, « lakho » = ton : en zoulou, « mon » vient APRÈS la chose.")),
    (20, m(None, 'Nomsa gives you a mango. What do you say?', 'Nomsa te donne une mangue. Que dis-tu ?', 'Ngiyabonga',
           ['Ngiyabonga', 'Sawubona', 'Unjani', 'Yebo'], talk=talk('woman', 'Nanti!', False, 'Ngiyabonga!'))),
])

A = 'zu-l2-'
L2 = topic(A, [
    ('Umnyango', 'Door', 'Porte', None, None),
    ('Isibani', 'Lamp, light', 'Lampe', None, None),
    ('Ikamelo', 'Room', 'Chambre', None, None),
    ('Vula', 'Open', 'Ouvrir', None, None),
    ('Vala', 'Close', 'Fermer', '"Vala" = close, "vula" = open: only one vowel changes.', "« Vala » = fermer, « vula » = ouvrir : une seule voyelle change."),
    ('Khanyisa', 'Switch on, light', 'Allumer', None, None),
    ('Cisha', 'Put out', 'Éteindre', '"Cisha": c is a click, the "tsk" sound of the tongue on the teeth.', "« Cisha » : le c est un clic, le « tss » de la langue sur les dents."),
    ('Ngicela', 'Please (I ask)', "S'il te plaît (je demande)", '"Ngicela" = I ask for, please: "Ngicela uvale umnyango" = please close the door.',
     "« Ngicela » = je demande, s'il te plaît : « Ngicela uvale umnyango » = ferme la porte, s'il te plaît."),
], [
    (2, room(None, 'Ngicela uvale umnyango.', 'door', 'open', 'on', '"Ngicela uvale umnyango" = please close the door: vala = close, umnyango = door.',
             "« Ngicela uvale umnyango » = ferme la porte, s'il te plaît : vala = fermer, umnyango = porte.")),
    (6, room(None, 'Cisha isibani.', 'lamp', 'closed', 'on', '"Cisha isibani" = put out the lamp.', "« Cisha isibani » = éteins la lampe.")),
    (10, room(None, 'Ngicela uvule umnyango.', 'door', 'closed', 'off', '"Uvule umnyango" = (that you) open the door: after ngicela, vula becomes uvule.',
              "« Uvule umnyango » = (que tu) ouvres la porte : après ngicela, vula devient uvule.")),
    (14, room(None, 'Khanyisa isibani.', 'lamp', 'open', 'off', '"Khanyisa isibani" = switch on the lamp.', "« Khanyisa isibani » = allume la lampe.")),
    (17, room(None, 'Vala umnyango.', 'door', 'open', 'off', 'The plain command: "Vala umnyango!" = close the door! "Ngicela" makes it polite.',
              "L'ordre simple : « Vala umnyango ! » = ferme la porte ! « Ngicela » le rend poli.")),
    (19, m(None, 'Nomsa says "Ngiyabonga!" after you help her. What do you answer?', "Nomsa dit « Ngiyabonga ! » après ton aide. Que réponds-tu ?",
           'Kulungile', ['Kulungile', 'Sawubona', 'Unjani', 'Cisha'],
           ex='"Kulungile" = it is fine, no problem: a friendly answer to thank you.', exf="« Kulungile » = c'est bon, pas de souci : une réponse amicale à merci.",
           talk=talk('woman', 'Ngiyabonga!', False, 'Kulungile!'))),
])

A = 'zu-l3-'
L3 = topic(A, [
    ('Iqanda', 'Egg', 'Œuf', '"q" = a hollow pop of the tongue from the roof of the mouth, like a cork: i-(pop)a-nda.', "« q » = un « plop » creux de la langue contre le palais, comme un bouchon."),
    ('Ixoxo', 'Frog', 'Grenouille', '"x" = a side click, the sound you make to urge on a horse.', "« x » = un clic sur le côté, le bruit pour faire avancer un cheval."),
    ('Hlala', 'Sit, stay', "S'asseoir, rester", '"hl" = a breathy "sl", air past the side of the tongue.', "« hl » = un « sl » soufflé, l'air passe sur le côté de la langue."),
    ('Dla', 'Eat', 'Manger', '"dl" = the voiced partner of hl.', "« dl » = le partenaire voisé de hl."),
    ('Ngiyezwa', 'I understand', 'Je comprends', '"Ngi-ya-izwa" = I hear, I understand.', "« Ngiyezwa » = j'entends, je comprends."),
    ('Angizwa', 'I do not understand', 'Je ne comprends pas', '"A-ngi-zwa" = I do not hear / understand.', "« Angizwa » = je n'entends pas / ne comprends pas."),
    ('Ngicela uphinde', 'Please say it again', "Répète, s'il te plaît", '"Phinda" = repeat; "ngicela uphinde" = please do it again.', "« Phinda » = répéter."),
], [
    (1, m(None, 'Zulu has three click letters. Which ones?', 'Le zoulou a trois lettres-clics. Lesquelles ?', 'c, q and x',
          ['c, q and x', 'k, g and h', 'b, d and p', 'There are no clicks'], ['c, q et x', 'k, g et h', 'b, d et p', "Il n'y a pas de clics"],
          ex='c = the "tsk" on the teeth (cisha), q = a hollow pop (iqanda), x = a side click (ixoxo). They are real letters, said inside words.',
          exf="c = le « tss » sur les dents (cisha), q = un « plop » creux (iqanda), x = un clic sur le côté (ixoxo). Ce sont de vraies lettres.")),
    (5, m(None, 'Where does the stress fall in most Zulu words?', "Où tombe l'accent dans la plupart des mots zoulous ?", 'On the second-last syllable',
          ['On the second-last syllable', 'On the first syllable', 'On the last syllable', 'Nowhere'],
          ["Sur l'avant-dernière syllabe", 'Sur la première syllabe', 'Sur la dernière syllabe', 'Nulle part'],
          ex='sa-wu-BO-na, ngi-ya-BO-nga: the second-last syllable is a little longer.', exf="sa-wu-BO-na, ngi-ya-BO-nga : l'avant-dernière syllabe est un peu plus longue.")),
    (8, m(None, 'Which word has the side click, like urging a horse?', 'Quel mot a le clic sur le côté, comme pour un cheval ?', 'Ixoxo',
          ['Ixoxo', 'Iqanda', 'Cisha', 'Hlala'])),
    (11, m(None, 'Zulu words are long. Why?', 'Les mots zoulous sont longs. Pourquoi ?', 'Small parts join into one word',
           ['Small parts join into one word', 'Every letter is doubled', 'Words are shouted', 'Nobody knows'],
           ['De petites parties se collent en un mot', 'Chaque lettre est doublée', 'On crie les mots', 'Personne ne sait'],
           ex='ngi-ya-bonga = I - (now) - thank: one word in Zulu, three in English.', exf="ngi-ya-bonga = je - (maintenant) - remercie : un mot en zoulou.")),
    (14, m(None, 'How is "hl" in "hlala" said?', 'Comment se dit « hl » dans « hlala » ?', 'A breathy "sl"',
           ['A breathy "sl"', 'Like h then l', 'It is silent', 'Like "k"'], ['Un « sl » soufflé', 'Comme h puis l', "C'est muet", 'Comme « k »'])),
    (17, m(None, 'Nomsa speaks too fast. What do you say?', 'Nomsa parle trop vite. Que dis-tu ?', 'Ngicela uphinde',
           ['Ngicela uphinde', 'Ngiyezwa', 'Sawubona', 'Ngiyabonga'],
           ex='"Ngicela uphinde" = please say it again. Add "kancane" = slowly.', exf="« Ngicela uphinde » = répète, s'il te plaît. Ajoute « kancane » = doucement.",
           talk=talk('woman', 'Sawubona! Unjani? Ngubani igama lakho?', False))),
    (20, m(None, 'Sipho explains, and now you understand. What do you say?', 'Sipho explique, et maintenant tu comprends. Que dis-tu ?', 'Ngiyezwa',
           ['Ngiyezwa', 'Angizwa', 'Ngicela uphinde', 'Sawubona'])),
])

A = 'zu-l4-'
L4 = topic(A, [
    ('Imakethe', 'Market', 'Marché', None, None),
    ('Ekhaya', 'At home', 'À la maison', '"Ikhaya" = home, "ekhaya" = at home (e- = at).', "« Ikhaya » = maison, « ekhaya » = à la maison (e- = à)."),
    ('Isikole', 'School', 'École', None, None),
    ('Kwesokudla', 'Right', 'Droite', None, None),
    ('Kwesobunxele', 'Left', 'Gauche', '"Kwesobunxele" has the side click x.', "« Kwesobunxele » a le clic x."),
    ('Qonda phambili', 'Straight on', 'Tout droit', '"Qonda" = go straight, "phambili" = ahead.', "« Qonda » = va droit, « phambili » = devant."),
    ('Isitulo', 'Chair', 'Chaise', None, None),
    ('Ibhokisi', 'Box, chest', 'Coffre', None, None),
], [
    (1, m(None, 'Sipho is lost. What is he asking?', 'Sipho est perdu. Que demande-t-il ?', 'Where is the market?',
          ['Where is the market?', 'Where is the school?', 'What is your name?', 'How are you?'],
          ['Où est le marché ?', "Où est l'école ?", "Comment tu t'appelles ?", 'Comment ça va ?'],
          ex='"Imakethe ikuphi?" = where is the market? (kuphi = where)', exf="« Imakethe ikuphi ? » = où est le marché ? (kuphi = où)",
          talk=talk('ugo', 'Imakethe ikuphi?'))),
    (3, road(None, 'Qonda phambili!', 'straight', '"Qonda phambili" = go straight on: the market is ahead.', "« Qonda phambili » = va tout droit : le marché est devant.")),
    (6, road(None, 'Jikela kwesokudla!', 'right', '"Jikela kwesokudla" = turn right: the school.', "« Jikela kwesokudla » = tourne à droite : l'école.")),
    (9, road(None, 'Jikela kwesobunxele!', 'left', '"Jikela kwesobunxele" = turn left: home.', "« Jikela kwesobunxele » = tourne à gauche : la maison.")),
    (12, road(None, 'Buyela emuva!', 'back', '"Buyela emuva" = go back.', "« Buyela emuva » = reviens en arrière.")),
    (15, ball(None, 'Beka ibhola phezu kwesitulo!', 'elu', '"Phezu kwe-" = on top of: on the chair.', "« Phezu kwe- » = sur : sur la chaise.")),
    (17, ball(None, 'Beka ibhola ngaphansi kwesitulo!', 'okpuru', '"Ngaphansi kwe-" = under.', "« Ngaphansi kwe- » = sous.")),
    (19, ball(None, 'Beka ibhola ebhokisini!', 'ime', '"Ebhokisini" = in the box: e- ... -ini = in.', "« Ebhokisini » = dans le coffre : e- ... -ini = dans.")),
    (20, ball(None, 'Beka ibhola eduze kwesitulo!', 'akuku', '"Eduze kwe-" = next to.', "« Eduze kwe- » = à côté de.")),
])

L5 = revision('zu-l5-', [L1, L2, L3, L4])

L6 = day('zu-l6-', [
    (1, m(None, '7 in the morning. Sipho greets you. What does he ask?', '7 h du matin. Sipho te salue. Que demande-t-il ?', 'Did you sleep well?',
          TIMES_EN, TIMES_FR,
          ex='"Ulale kahle?" = did you sleep well? It is how Zulu says good morning. Answer: "Yebo, ngilale kahle."',
          exf="« Ulale kahle ? » = as-tu bien dormi ? C'est le bonjour du matin en zoulou. Réponse : « Yebo, ngilale kahle. »",
          talk=talk('ugo', 'Sawubona! Ulale kahle?', True, 'Yebo, ngilale kahle!'))),
    (3, ty(None, 'Answer Sipho: yes, I slept well.', 'Réponds à Sipho : oui, j\'ai bien dormi.', 'Yebo, ngilale kahle')),
    (5, m(None, '1 pm. Nomsa is back from the river. What does she say?', '13 h. Nomsa revient de la rivière. Que dit-elle ?', 'Hello', TIMES_EN, TIMES_FR,
          ex='Zulu has no special afternoon greeting: "Sawubona" works all day.', exf="Le zoulou n'a pas de salutation spéciale l'après-midi : « Sawubona » marche toute la journée.",
          talk=talk('woman', 'Sawubona!', True, 'Yebo, sawubona!'))),
    (7, m(None, 'You bump into Sipho at the tap. What do you say?', 'Tu bouscules Sipho au robinet. Que dis-tu ?', 'Uxolo',
          ['Uxolo', 'Ngiyabonga', 'Sawubona', 'Yebo'],
          ex='"Uxolo" = sorry, excuse me (it also means "peace").', exf="« Uxolo » = pardon, excuse-moi (ça veut aussi dire « paix »).")),
    (9, m(None, 'Nomsa is thirsty. What does she ask?', 'Nomsa a soif. Que demande-t-elle ?', 'Please give me water',
          ['Please give me water', 'Where is the water?', 'Thank you for the water', 'I am going home'],
          ["S'il te plaît, donne-moi de l'eau", "Où est l'eau ?", "Merci pour l'eau", 'Je rentre à la maison'],
          ex='"Ngicela amanzi": ngicela = I ask for, amanzi = water.', exf="« Ngicela amanzi » : ngicela = je demande, amanzi = eau.",
          talk=talk('woman', 'Ngicela amanzi.', False, 'Ngiyabonga!'))),
    (11, ty(None, 'Nomsa shares her mealies with you. Type thank you.', 'Nomsa partage son maïs avec toi. Écris merci.',
            'Ngiyabonga', '"Ngiyabonga" = thank you; "Ngiyabonga kakhulu" = thank you very much.', "« Ngiyabonga » = merci ; « Ngiyabonga kakhulu » = merci beaucoup.")),
    (13, m(None, '6 pm. Mkhulu Ndlovu, the elder, greets you. What does he say?', "18 h. Mkhulu Ndlovu, l'ancien, te salue. Que dit-il ?",
           'Hello, my child', ['Hello, my child', 'Good night, my friend', 'Thank you, my father', 'Welcome to my house'],
           ['Bonjour, mon enfant', 'Bonne nuit, mon ami', 'Merci, mon père', 'Bienvenue chez moi'],
           ex='"Mntanami" = my child: elders call young people this.', exf="« Mntanami » = mon enfant : les anciens appellent ainsi les jeunes.",
           talk=talk('elder', 'Sawubona, mntanami.', True, 'Yebo, Mkhulu!'))),
    (15, when(None, 'Sipho is going home at noon. What do you wish him?', 'Sipho rentre chez lui à midi. Que lui souhaites-tu ?', 'Ube nosuku oluhle',
              'Ulale kahle = morning (did you sleep well?), Sawubona = hello any time, Ube nosuku oluhle = have a good day, Lala kahle = sleep well.',
              "Ulale kahle = le matin, Sawubona = bonjour à toute heure, Ube nosuku oluhle = bonne journée, Lala kahle = dors bien.")),
    (18, m(None, '9 pm. Sipho goes home to sleep. What do you say?', '21 h. Sipho rentre dormir. Que dis-tu ?', 'Sleep well', TIMES_EN, TIMES_FR,
           ex='"Lala kahle" = sleep well: lala = sleep, kahle = well.', exf="« Lala kahle » = dors bien : lala = dormir, kahle = bien.",
           talk=talk('ugo', 'Lala kahle!', True, 'Nawe!'))),
    (20, m(None, 'Nomsa says "Sizobonana kusasa." What does it mean?', "Nomsa dit « Sizobonana kusasa. » Qu'est-ce que ça veut dire ?",
           'See you tomorrow', ['See you tomorrow', 'Good morning', 'Come here', 'Sit down'],
           ['À demain', 'Bonjour', 'Viens ici', 'Assieds-toi'], ex='"Sizobonana" = we will see each other, "kusasa" = tomorrow.',
           exf="« Sizobonana » = nous nous verrons, « kusasa » = demain.", talk=talk('woman', 'Sizobonana kusasa!', True, 'Yebo!'))),
], [L1, L2, L4])

L7 = boss('zu-l7-',
          ty(None, 'The elder tests you. Tell him YOUR name: "Igama lami ngu…"', "L'ancien te met à l'épreuve. Dis-lui TON prénom : « Igama lami ngu… »",
             'Igama lami ngu…', 'Igama lami ngu… = My name is …', "Igama lami ngu… = Je m'appelle …",
             acceptPrefix='Igama lami ngu', talk=talk('elder', 'Sawubona, mntanami! Ngubani igama lakho?', True, 'Kuhle kakhulu, {name}!')),
          m(None, 'The elder is happy with you. What does "Wenze kahle" mean?', "L'ancien est content. Que veut dire « Wenze kahle » ?",
            'You did well', ['You did well', 'Go home', 'Sit down', 'Come back tomorrow'],
            ['Tu as bien fait', 'Rentre chez toi', 'Assieds-toi', 'Reviens demain'],
            ex='"Wenze kahle" = you have done well. You now belong to the homestead!',
            exf="« Wenze kahle » = tu as bien fait. Te voilà du foyer !",
            talk=talk('elder', 'Wenze kahle, mntanami!', True)),
          [L1, L2, L3, L4], L6)

S1 = [('zu-lesson-1', 'Sawubona! Meet Sipho and Nomsa', 'Sawubona ! Rencontre Sipho et Nomsa', L1),
      ('zu-lesson-2', "Ekamelweni likaNomsa: in Nomsa's room", 'Ekamelweni likaNomsa : dans la chambre de Nomsa', L2),
      ('zu-lesson-3', 'Imisindo: the sounds of Zulu, clicks and all', 'Imisindo : les sons du zoulou, clics compris', L3),
      ('zu-lesson-4', 'Imakethe ikuphi? Finding the way', 'Imakethe ikuphi ? Trouver le chemin', L4),
      ('zu-lesson-5', 'Revision: the greetings chest', 'Révision : le coffre des salutations', L5),
      ('zu-lesson-6', 'Ulale kahle? A day in the village', 'Ulale kahle ? Une journée au village', L6),
      ('zu-lesson-7', "Isivivinyo sikaMkhulu: the elder's test", "Isivivinyo sikaMkhulu : l'épreuve de l'ancien", L7)]

# ══ Section 2: greetings through the day ═══════════════════════════════════════════════════════════════════════
A = 'zu-s1b1-'
B1 = topic(A, [
    ('Ekuseni', 'In the morning', 'Le matin', None, None),
    ('Ulale kahle?', 'Did you sleep well?', 'Tu as bien dormi ?', '"Ulale kahle?" = did you sleep well? The Zulu good morning.', "« Ulale kahle ? » = as-tu bien dormi ? Le bonjour du matin."),
    ('Ngilale kahle', 'I slept well', "J'ai bien dormi", None, None),
    ('Kahle', 'Well', 'Bien', None, None),
    ('Kuhle kakhulu', 'Very good', 'Très bien', '"Kuhle" = it is good, "kakhulu" = very.', "« Kuhle » = c'est bien, « kakhulu » = très."),
    ('Cha', 'No', 'Non', None, None),
], [
    (1, m(None, 'Dawn in the village. Sipho comes out of his house. What does he ask?', "L'aube au village. Sipho sort de chez lui. Que demande-t-il ?",
          'Did you sleep well?', ['Did you sleep well?', 'Are you hungry?', 'Where are you going?', 'Who are you?'],
          ['Tu as bien dormi ?', 'Tu as faim ?', 'Où vas-tu ?', 'Qui es-tu ?'],
          talk=talk('ugo', 'Sawubona! Ulale kahle?', True, 'Yebo, ngilale kahle!'))),
    (4, room(None, 'Sekusile. Cisha isibani.', 'lamp', 'closed', 'on', '"Sekusile" = it is already morning. Cisha isibani = put out the lamp.',
             "« Sekusile » = c'est déjà le matin. Cisha isibani = éteins la lampe.")),
    (7, room(None, 'Ngicela uvule umnyango.', 'door', 'closed', 'off', 'Morning air: open the door.', "L'air du matin : ouvre la porte.")),
    (10, m(None, 'Did you sleep badly? What can you answer?', 'Tu as mal dormi ? Que peux-tu répondre ?', 'Cha, angilalanga kahle',
           ['Cha, angilalanga kahle', 'Yebo, ngilale kahle', 'Ngiyabonga', 'Lala kahle'],
           ex='"Cha" = no, "angilalanga kahle" = I did not sleep well.', exf="« Cha » = non, « angilalanga kahle » = je n'ai pas bien dormi.")),
    (13, act(None, 'Sawubona, mntanami. Hlala phansi.', 'sit', 'elder', ['stand', 'come', 'water'],
             'The elder greets you and says "Hlala phansi" = sit down.', "L'ancien te salue et dit « Hlala phansi » = assieds-toi.")),
    (16, ty(None, 'Answer the elder: very good.', "Réponds à l'ancien : très bien.", 'Kuhle kakhulu',
            talk=talk('elder', 'Unjani namhlanje?', False, 'Kuhle!'))),
])

A = 'zu-s1b2-'
B2 = topic(A, [
    ('Emini', 'At midday, in the daytime', 'À midi, en journée', None, None),
    ('Ilanga', 'Sun', 'Soleil', None, None),
    ('Kuyashisa', 'It is hot', 'Il fait chaud', None, None),
    ('Woza lapha', 'Come here', 'Viens ici', '"Woza" = come, "lapha" = here.', "« Woza » = viens, « lapha » = ici."),
    ('Letha amanzi', 'Bring water', "Apporte de l'eau", '"Letha" = bring, "amanzi" = water.', "« Letha » = apporte, « amanzi » = eau."),
    ('Phumula', 'Rest', 'Se reposer', None, None),
], [
    (1, m(None, 'Midday heat. Nomsa comes in from the sun. What does she say?', 'La chaleur de midi. Nomsa rentre du soleil. Que dit-elle ?',
          'Hello! It is hot!', ['Hello! It is hot!', 'Good morning! It is cold!', 'Good night! It is late!', 'Goodbye! It is raining!'],
          ['Bonjour ! Il fait chaud !', 'Bonjour ! Il fait froid !', 'Bonne nuit ! Il est tard !', 'Au revoir ! Il pleut !'],
          talk=talk('woman', 'Sawubona! Kuyashisa!', True, 'Yebo!'))),
    (5, m(None, 'Mkhulu is resting in the shade. Sipho says "Phumula, Mkhulu." What does it mean?', 'Mkhulu se repose à l\'ombre. Sipho dit « Phumula, Mkhulu. » Que veut dire ce mot ?',
          'Rest, grandfather', ['Rest, grandfather', 'Get up, grandfather', 'Eat, grandfather', 'Go home, grandfather'],
          ['Repose-toi, grand-père', 'Lève-toi, grand-père', 'Mange, grand-père', 'Rentre, grand-père'],
          ex='"Phumula" = rest; "Mkhulu" = grandfather, the respectful word for an old man.', exf="« Phumula » = repose-toi ; « Mkhulu » = grand-père.")),
    (11, act(None, 'Woza lapha!', 'come', 'woman', ['sit', 'stand', 'kola'], '"Woza lapha" = come here.', "« Woza lapha » = viens ici.")),
    (14, act(None, 'Ngicela ulethe amanzi.', 'water', 'woman', ['sit', 'come', 'kola'], '"Ulethe amanzi" = (that you) bring water: letha becomes ulethe after ngicela.',
             "« Ulethe amanzi » = (que tu) apportes de l'eau : letha devient ulethe après ngicela.")),
    (17, m(None, '2 pm. You meet Sipho on the path. Which greeting fits?', '14 h. Tu croises Sipho sur le chemin. Quelle salutation convient ?', 'Sawubona',
           ['Sawubona', 'Ulale kahle', 'Lala kahle', 'Sala kahle'])),
])

A = 'zu-s1b3-'
B3 = topic(A, [
    ('Kusihlwa', 'Evening, dusk', 'Le soir, au crépuscule', None, None),
    ('Ebusuku', 'At night', 'La nuit', None, None),
    ('Lala kahle', 'Sleep well', 'Dors bien', '"Lala" = sleep, "kahle" = well.', "« Lala » = dors, « kahle » = bien."),
    ('Kumnyama', 'It is dark', 'Il fait sombre', None, None),
    ('Ngikhathele', 'I am tired', 'Je suis fatigué', None, None),
    ('Nawe', 'You too', 'Toi aussi', '"Nawe" = and you, you too: the answer to Lala kahle.', "« Nawe » = toi aussi : la réponse à Lala kahle."),
], [
    (2, room(None, 'Kumnyama. Khanyisa isibani.', 'lamp', 'open', 'off', '"Kumnyama" = it is dark. Khanyisa isibani = switch on the lamp.',
             "« Kumnyama » = il fait sombre. Khanyisa isibani = allume la lampe.")),
    (6, m(None, 'Sipho yawns: "Ngikhathele." How is he?', 'Sipho bâille : « Ngikhathele. » Comment va-t-il ?', 'He is tired',
          ['He is tired', 'He is hungry', 'He is happy', 'He is lost'], ['Il est fatigué', 'Il a faim', 'Il est content', 'Il est perdu'],
          talk=talk('ugo', 'Ngikhathele.', False))),
    (9, room(None, 'Vala umnyango. Lala kahle!', 'door', 'open', 'on', 'Night: close the door, then "Lala kahle" = sleep well.',
             "La nuit : ferme la porte, puis « Lala kahle » = dors bien.")),
    (12, m(None, 'Nomsa says "Lala kahle!" What do you answer?', 'Nomsa dit « Lala kahle ! » Que réponds-tu ?', 'Nawe',
           ['Nawe', 'Ulale kahle', 'Sawubona', 'Uxolo'], talk=talk('woman', 'Lala kahle!', True, 'Nawe!'))),
    (16, when(None, '9 pm. Your friend goes to bed. What do you say?', '21 h. Ton ami va se coucher. Que dis-tu ?', 'Lala kahle',
              'At night: Lala kahle (sleep well). In the morning: Ulale kahle? (did you sleep well?)',
              "La nuit : Lala kahle (dors bien). Le matin : Ulale kahle ? (as-tu bien dormi ?)")),
])

A = 'zu-s1b4-'
B4 = topic(A, [
    ('Namhlanje', 'Today', "Aujourd'hui", '"Namhlanje" has hl: nam-HLA-nje.', "« Namhlanje » a un hl."),
    ('Kusasa', 'Tomorrow', 'Demain', None, None),
    ('Izolo', 'Yesterday', 'Hier', None, None),
    ('Usuku', 'Day', 'Jour', None, None),
    ('Sobonana', 'See you', 'À bientôt', '"Sobonana" = we will see each other.', "« Sobonana » = nous nous reverrons."),
    ('Asihambe', "Let's go", 'Allons-y', None, None),
    ('Sukuma', 'Stand up', 'Lève-toi', None, None),
], [
    (1, m(None, 'Sipho says "Sobonana kusasa!" When will you meet?', 'Sipho dit « Sobonana kusasa ! » Quand vous verrez-vous ?', 'Tomorrow',
          ['Tomorrow', 'Today', 'Yesterday', 'Never'], ['Demain', "Aujourd'hui", 'Hier', 'Jamais'],
          talk=talk('ugo', 'Sobonana kusasa!', True, 'Yebo, sobonana!'))),
    (5, m(None, '"Izolo ngiye emakethe." When did it happen?', '« Izolo ngiye emakethe. » Quand est-ce arrivé ?', 'Yesterday',
          ['Yesterday', 'Today', 'Tomorrow', 'Every day'], ['Hier', "Aujourd'hui", 'Demain', 'Chaque jour'],
          ex='"Izolo" = yesterday, "ngiye" = I went, "emakethe" = to the market.', exf="« Izolo » = hier, « ngiye » = je suis allé, « emakethe » = au marché.")),
    (10, act(None, 'Ngicela uthwale ubhasikidi wami.', 'basket', 'woman', ['sit', 'come', 'water'],
             '"Thwala" = carry on the head or back, "ubhasikidi wami" = my basket.', "« Thwala » = porter, « ubhasikidi wami » = mon panier.")),
    (14, m(None, 'Which word means "today"?', "Quel mot veut dire « aujourd'hui » ?", 'Namhlanje', ['Namhlanje', 'Kusasa', 'Izolo', 'Usuku'])),
    (18, act(None, 'Sukuma! Asihambe.', 'stand', 'ugo', ['sit', 'come', 'kola'],
             '"Sukuma" = stand up, "asihambe" = let us go.', "« Sukuma » = lève-toi, « asihambe » = allons-y.")),
])

B5 = revision('zu-s1b5-', [B1, B2, B3, B4])

B6 = day('zu-s1b6-', [
    (1, m(None, 'Morning. Sipho asks "Ulale kahle?" What do you answer?', 'Le matin. Sipho demande « Ulale kahle ? » Que réponds-tu ?', 'Yebo, ngilale kahle',
          ['Yebo, ngilale kahle', 'Lala kahle', 'Sala kahle', 'Uxolo'], talk=talk('ugo', 'Ulale kahle?', True, 'Kuhle!'))),
    (4, room(None, 'Sekusile. Cisha isibani.', 'lamp', 'open', 'on', 'It is morning: put out the lamp.', "C'est le matin : éteins la lampe.")),
    (7, act(None, 'Mntanami, ngicela ulethe amanzi.', 'water', 'elder', ['sit', 'come', 'kola'], 'The elder asks for water.', "L'ancien demande de l'eau.")),
    (10, when(None, '1 pm: Nomsa comes by.', '13 h : Nomsa passe.', 'Sawubona', talk=talk('woman', 'Sawubona!', True))),
    (13, when(None, 'Midday: Nomsa goes on to the market. Wish her a good day.', 'Midi : Nomsa continue vers le marché. Souhaite-lui une bonne journée.', 'Ube nosuku oluhle')),
    (16, room(None, 'Kumnyama. Khanyisa isibani.', 'lamp', 'closed', 'off', 'It is dark: switch on the lamp.', "Il fait sombre : allume la lampe.")),
    (19, m(None, 'Night. Nomsa says "Lala kahle!" What do you answer?', 'La nuit. Nomsa dit « Lala kahle ! » Que réponds-tu ?', 'Nawe',
           ['Nawe', 'Ulale kahle', 'Sawubona', 'Uxolo'], talk=talk('woman', 'Lala kahle!', True))),
], [B1, B2, B3, B4])

B7 = boss('zu-s1b7-',
          m(None, 'The greetings test. Mkhulu Ndlovu: "Ulale kahle?" What is the best answer?', "L'épreuve des salutations. Mkhulu Ndlovu : « Ulale kahle ? » Quelle est la meilleure réponse ?",
            'Yebo, Mkhulu, ngilale kahle', ['Yebo, Mkhulu, ngilale kahle', 'Lala kahle', 'Sala kahle, Mkhulu', 'Cha'], talk=talk('elder', 'Ulale kahle?', True, 'Kuhle!')),
          m(None, 'The elder nods: "Uyazazi izibingelelo!" What does he say?', "L'ancien hoche la tête : « Uyazazi izibingelelo ! » Que dit-il ?", 'You know the greetings!',
            ['You know the greetings!', 'You are late!', 'Go to school!', 'Bring water!'],
            ['Tu connais les salutations !', 'Tu es en retard !', "Va à l'école !", "Apporte de l'eau !"],
            ex='"Uyazazi" = you know them, "izibingelelo" = greetings.', exf="« Uyazazi » = tu les connais, « izibingelelo » = salutations.",
            talk=talk('elder', 'Uyazazi izibingelelo!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('zu-s1b-1', 'Ekuseni: the morning', 'Ekuseni : le matin', B1),
      ('zu-s1b-2', 'Emini: the middle of the day', 'Emini : le milieu de la journée', B2),
      ('zu-s1b-3', 'Kusihlwa nobusuku: evening and night', 'Kusihlwa nobusuku : le soir et la nuit', B3),
      ('zu-s1b-4', 'Namhlanje, kusasa, izolo: today, tomorrow, yesterday', "Namhlanje, kusasa, izolo : aujourd'hui, demain, hier", B4),
      ('zu-s1b-5', 'Revision: the day chest', 'Révision : le coffre de la journée', B5),
      ('zu-s1b-6', 'Usuku lonke: a day of greetings', 'Usuku lonke : une journée de salutations', B6),
      ('zu-s1b-7', 'Isivivinyo sezibingelelo: the greetings test', "Isivivinyo sezibingelelo : l'épreuve des salutations", B7)]

# ══ Section 3: respect ══════════════════════════════════════════════════════════════════════════════════════════
A = 'zu-s1c1-'
C1 = topic(A, [
    ('Sanibonani', 'Hello (to many, or to an elder)', 'Bonjour (à plusieurs, ou à un ancien)',
     '"Sanibonani" = hello to many people. Said to ONE elder, it shows respect.', "« Sanibonani » = bonjour à plusieurs. Dit à UN ancien, c'est une marque de respect."),
    ('Baba', 'Father, sir', 'Père, monsieur', None, None),
    ('Mama', 'Mother, madam', 'Mère, madame', None, None),
    ('Gogo', 'Grandmother', 'Grand-mère', None, None),
    ('Mkhulu', 'Grandfather', 'Grand-père', None, None),
    ('Mntanami', 'My child', 'Mon enfant', None, None),
], [
    (1, m(None, 'You meet Mkhulu Ndlovu alone at his gate. What is the most respectful greeting?', 'Tu rencontres Mkhulu Ndlovu seul à son portail. Quelle est la salutation la plus respectueuse ?',
          'Sanibonani, Mkhulu', ['Sanibonani, Mkhulu', 'Sawubona, mfana', 'Sala kahle', 'Lala kahle'],
          ex='To an elder, even alone, say "Sanibonani" (the plural): it honours him. Add Mkhulu, Gogo, Baba or Mama.',
          exf="À un ancien, même seul, dis « Sanibonani » (le pluriel) : c'est un honneur. Ajoute Mkhulu, Gogo, Baba ou Mama.")),
    (4, m(None, 'The elder answers you. What does he say?', "L'ancien te répond. Que dit-il ?", 'Yebo, mntanami',
          ['Yebo, mntanami', 'Sanibonani', 'Uxolo', 'Cha'], talk=talk('elder', 'Yebo, mntanami!', True))),
    (9, act(None, 'Ngicela ulethe isitsha kuMkhulu.', 'kola', 'woman', ['sit', 'come', 'water'],
            'Bring the dish to Mkhulu: a guest is always offered something.', "Apporte le plat à Mkhulu : on offre toujours quelque chose."),),
    (13, m(None, 'An old woman passes. What do you call her?', 'Une vieille dame passe. Comment l\'appelles-tu ?', 'Gogo',
           ['Gogo', 'Mkhulu', 'Mntanami', 'Baba'])),
    (17, act(None, 'Hlala phansi, mntanami.', 'sit', 'elder', ['stand', 'come', 'kola'], 'The elder tells you to sit down.', "L'ancien te dit de t'asseoir.")),
])

A = 'zu-s1c2-'
C2 = topic(A, [
    ('Ninjani?', 'How are you all?', 'Comment allez-vous ?', '"Ninjani?" = how are you (many)? "Ni-" = you, many.', "« Ninjani ? » = comment allez-vous ?"),
    ('Siyaphila', 'We are well', 'Nous allons bien', '"Si-ya-phila" = we are well: the group\'s answer.', "« Siyaphila » = nous allons bien : la réponse du groupe."),
    ('Siyabonga', 'We thank you', 'Nous vous remercions', None, None),
    ('Abangane', 'Friends', 'Amis', None, None),
    ('Umngane', 'Friend', 'Ami', None, None),
    ('Wozani', 'Come (to many)', 'Venez', '"-ni" at the end = to many: woza -> wozani.', "« -ni » à la fin = à plusieurs : woza -> wozani."),
], [
    (1, m(None, 'Nomsa meets you, Sipho and Themba together. What does she ask?', 'Nomsa vous rencontre, toi, Sipho et Themba. Que demande-t-elle ?', 'How are you all?',
          ['How are you all?', 'Where are you going?', 'What are your names?', 'Are you hungry?'],
          ['Comment allez-vous ?', 'Où allez-vous ?', 'Quels sont vos noms ?', 'Vous avez faim ?'], talk=talk('woman', 'Sanibonani! Ninjani?', True, 'Siyaphila!'))),
    (5, ty(None, 'Answer Nomsa for the whole group: we are well.', 'Réponds à Nomsa pour tout le groupe : nous allons bien.', 'Siyaphila')),
    (8, m(None, 'Mkhulu gives sweets to all of you. What do you all say?', 'Mkhulu vous donne des bonbons à tous. Que dites-vous ?', 'Siyabonga',
          ['Siyabonga', 'Ngiyabonga', 'Siyaphila', 'Sanibonani'], ex='One person: Ngiyabonga (I thank). A group: Siyabonga (we thank).',
          exf="Une personne : Ngiyabonga (je remercie). Un groupe : Siyabonga (nous remercions).")),
    (12, m(None, 'Mkhulu calls all of you. What does he say?', 'Mkhulu vous appelle tous. Que dit-il ?', 'Wozani!',
           ['Wozani!', 'Woza!', 'Sala kahle!', 'Ngiyabonga!'], ex='Woza to one person, Wozani to many.', exf="Woza à une personne, Wozani à plusieurs.",
           talk=talk('elder', 'Wozani, bantwana bami!', True))),
    (18, act(None, 'Woza lapha, mntanami.', 'come', 'elder', ['sit', 'stand', 'kola'], 'The elder calls you over.', "L'ancien t'appelle.")),
])

A = 'zu-s1c3-'
C3 = topic(A, [
    ('Sala kahle', 'Goodbye (from the one leaving)', 'Au revoir (dit par celui qui part)', '"Sala kahle" = stay well: said by the person who LEAVES.',
     "« Sala kahle » = reste bien : dit par celui qui PART."),
    ('Hamba kahle', 'Goodbye (to the one leaving)', 'Au revoir (à celui qui part)', '"Hamba kahle" = go well: said by the person who STAYS.',
     "« Hamba kahle » = va bien : dit par celui qui RESTE."),
    ('Salani kahle', 'Goodbye (leaving many)', 'Au revoir (en quittant plusieurs)', None, None),
    ('Hambani kahle', 'Goodbye (to many leaving)', 'Au revoir (à plusieurs qui partent)', None, None),
    ('Kulungile', 'It is fine, OK', "C'est bon, d'accord", None, None),
    ('Ngiyahamba', 'I am going', "Je m'en vais", None, None),
], [
    (1, m(None, 'You are leaving Nomsa\'s house. What do YOU say?', 'Tu quittes la maison de Nomsa. Que dis-TU ?', 'Sala kahle',
          ['Sala kahle', 'Hamba kahle', 'Sawubona', 'Lala kahle'],
          ex='You leave, she stays: you say "Sala kahle" (stay well), she says "Hamba kahle" (go well).',
          exf="Tu pars, elle reste : tu dis « Sala kahle » (reste bien), elle dit « Hamba kahle » (va bien).",
          talk=talk('woman', 'Hamba kahle!', True))),
    (5, m(None, 'Sipho leaves your house. What do you say to him?', 'Sipho quitte ta maison. Que lui dis-tu ?', 'Hamba kahle',
          ['Hamba kahle', 'Sala kahle', 'Ngiyahamba', 'Ulale kahle'])),
    (9, ty(None, 'You leave a group of friends. Say goodbye to them all.', 'Tu quittes un groupe d\'amis. Dis-leur au revoir à tous.', 'Salani kahle')),
    (12, m(None, 'Sipho says "Ngiyahamba." What is he telling you?', 'Sipho dit « Ngiyahamba. » Que te dit-il ?', 'He is going',
           ['He is going', 'He is hungry', 'He is sorry', 'He is tired'], ['Il s\'en va', 'Il a faim', 'Il est désolé', 'Il est fatigué'],
           talk=talk('ugo', 'Ngiyahamba. Sala kahle!', True, 'Hamba kahle!'))),
    (16, m(None, 'Your guests are all leaving. What do you say?', 'Tous tes invités partent. Que dis-tu ?', 'Hambani kahle',
           ['Hambani kahle', 'Salani kahle', 'Sawubona', 'Wozani'])),
])

A = 'zu-s1c4-'
C4 = topic(A, [
    ('Uxolo', 'Sorry, excuse me', 'Pardon, excuse-moi', '"Uxolo" = sorry, excuse me; it also means "peace".', "« Uxolo » = pardon, excuse-moi ; ça veut aussi dire « paix »."),
    ('Ngiyaxolisa', 'I apologise', "Je m'excuse", '"Ngiyaxolisa" = I apologise: a fuller sorry.', "« Ngiyaxolisa » = je m'excuse : un pardon plus fort."),
    ('Kunjani ekhaya?', 'How is it at home?', 'Comment ça va à la maison ?', None, None),
    ('Abazali', 'Parents', 'Parents', None, None),
    ('Ngezandla zombili', 'With both hands', 'Avec les deux mains', '"Ngezandla zombili" = with both hands: how you give and take things from an elder.',
     "« Ngezandla zombili » = avec les deux mains : on donne et on reçoit ainsi d'un ancien."),
    ('Hlonipha', 'Respect', 'Respecter', None, None),
], [
    (1, m(None, 'Sipho falls and hurts his knee. What do you say?', 'Sipho tombe et se fait mal au genou. Que dis-tu ?', 'Uxolo',
          ['Uxolo', 'Ngiyabonga', 'Sawubona', 'Kulungile'], ex='"Uxolo" = sorry: for his pain, or for something you did.',
          exf="« Uxolo » = pardon, désolé : pour sa douleur, ou pour ce que tu as fait.", talk=talk('ugo', 'Hhayi! Idolo lami!', False, 'Ngiyabonga!'))),
    (5, m(None, 'You broke Mama\'s cup. What do you say?', 'Tu as cassé la tasse de Maman. Que dis-tu ?', 'Ngiyaxolisa, Mama',
          ['Ngiyaxolisa, Mama', 'Sawubona, Mama', 'Lala kahle, Mama', 'Hamba kahle, Mama'])),
    (9, m(None, 'Nomsa asks "Kunjani ekhaya?" What does she want to know?', 'Nomsa demande « Kunjani ekhaya ? » Que veut-elle savoir ?', 'How your family is',
          ['How your family is', 'Where your house is', 'What you ate', 'When you sleep'],
          ['Comment va ta famille', 'Où est ta maison', 'Ce que tu as mangé', 'Quand tu dors'], talk=talk('woman', 'Kunjani ekhaya?', False, 'Kuhle!'))),
    (13, m(None, 'Mkhulu hands you a cup of tea. How do you take it?', 'Mkhulu te tend une tasse de thé. Comment la prends-tu ?', 'With both hands',
           ['With both hands', 'With one finger', 'Without looking', 'From far away'], ['Avec les deux mains', 'Avec un doigt', 'Sans regarder', 'De loin'],
           ex='"Ngezandla zombili" = with both hands: it shows respect (hlonipha).', exf="« Ngezandla zombili » = avec les deux mains : c'est le respect (hlonipha).")),
    (16, act(None, 'Yisa amanzi kuMama.', 'water', 'woman', ['sit', 'come', 'kola'], '"Yisa ... kuMama" = take ... to Mother.', "« Yisa ... kuMama » = apporte ... à Maman.")),
])

C5 = revision('zu-s1c5-', [C1, C2, C3, C4])

C6 = day('zu-s1c6-', [
    (1, m(None, 'A visit to Mkhulu Ndlovu. You reach his gate. What do you call out?', 'Une visite chez Mkhulu Ndlovu. Tu arrives à son portail. Que cries-tu ?', 'Ekhaya!',
          ['Ekhaya!', 'Sala kahle!', 'Lala kahle!', 'Cha!'], ex='"Ekhaya!" (= home!) is called at the gate to say a visitor is here. The answer from inside: "Ngena!" = come in.',
          exf="« Ekhaya ! » (= maison !) se crie au portail pour annoncer une visite. On répond de l'intérieur : « Ngena ! » = entre.", talk=talk('elder', 'Ngena!', True))),
    (4, act(None, 'Woza lapha, mntanami.', 'come', 'elder', ['sit', 'stand', 'water'], 'The elder calls you over.', "L'ancien t'appelle.")),
    (7, act(None, 'Hlala phansi.', 'sit', 'elder', ['stand', 'come', 'kola'], 'Sit when the elder tells you to.', "Assieds-toi quand l'ancien te le dit.")),
    (10, act(None, 'Ngicela ulethe isitsha kuMkhulu.', 'kola', 'woman', ['sit', 'come', 'water'], 'A dish for the elder: welcome and respect.', "Un plat pour l'ancien : accueil et respect.")),
    (13, act(None, 'Letha amanzi.', 'water', 'elder', ['sit', 'come', 'kola'], 'Bring the elder water.', "Apporte de l'eau à l'ancien.")),
    (17, m(None, 'Time to go. What do you say to the elder?', "C'est l'heure de partir. Que dis-tu à l'ancien ?", 'Sala kahle, Mkhulu',
           ['Sala kahle, Mkhulu', 'Hamba kahle, Mkhulu', 'Wozani', 'Ekhaya'], talk=talk('elder', 'Hamba kahle, mntanami.', True))),
], [C1, C2, C3, C4])

C7 = boss('zu-s1c7-',
          m(None, "The elder's respect test. He offers you a plate of food. What do you do?", "L'épreuve du respect. L'ancien t'offre une assiette. Que fais-tu ?",
            'Take it with both hands and say Ngiyabonga', ['Take it with both hands and say Ngiyabonga', 'Take it with one hand, saying nothing', 'Say Sala kahle and leave', 'Say Cha'],
            ['La prendre avec les deux mains et dire Ngiyabonga', "La prendre d'une main sans rien dire", 'Dire Sala kahle et partir', 'Dire Cha'],
            talk=talk('elder', 'Nanti, mntanami.', True, 'Ngiyabonga, Mkhulu!')),
          m(None, 'The elder smiles: "Unenhlonipho!" What does it mean?', "L'ancien sourit : « Unenhlonipho ! » Qu'est-ce que ça veut dire ?", 'You are respectful',
            ['You are respectful', 'You are late', 'You are a drummer', 'You are hungry'],
            ['Tu es respectueux', 'Tu es en retard', 'Tu es tambourineur', 'Tu as faim'],
            ex='"Inhlonipho" = respect; "unenhlonipho" = you have respect. That is you now!',
            exf="« Inhlonipho » = respect ; « unenhlonipho » = tu as du respect. C'est toi maintenant !",
            talk=talk('elder', 'Unenhlonipho, mntanami!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('zu-s1c-1', 'Sanibonani! Greeting elders', 'Sanibonani ! Saluer les anciens', C1),
      ('zu-s1c-2', 'Ninjani? Greeting a group', 'Ninjani ? Saluer un groupe', C2),
      ('zu-s1c-3', 'Sala kahle, Hamba kahle: who is leaving?', 'Sala kahle, Hamba kahle : qui part ?', C3),
      ('zu-s1c-4', 'Uxolo: sorry, and both hands', 'Uxolo : pardon, et les deux mains', C4),
      ('zu-s1c-5', 'Revision: the respect chest', 'Révision : le coffre du respect', C5),
      ('zu-s1c-6', 'Ekhaya! A visit to Mkhulu', 'Ekhaya ! Une visite chez Mkhulu', C6),
      ('zu-s1c-7', "Isivivinyo senhlonipho: the elder's respect test", "Isivivinyo senhlonipho : l'épreuve du respect", C7)]

if __name__ == '__main__':
    zk.write(START, END, 1, {1: S1, 2: S2, 3: S3})
