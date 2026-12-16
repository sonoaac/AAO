"""Swahili stage 1, Barazani (the stone benches by the square): 3 sections x 7 lessons (12/13, notes/swahili-plan.md).
  1 Greetings & introductions   2 Greetings through the day   3 Respect: Shikamoo / Marahaba, groups, Pole
Re-run:  python art/lessons/swahili_stage1.py      (sources: art/SWAHILI_RESEARCH.md; every line needs native review)
Swahili has one "you" for anyone (wewe); plural forms (Hamjambo, Karibuni, Kwa herini) are taught in section 3."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('sk', Path(__file__).resolve().parent / 'swahili_kit.py')
sk = importlib.util.module_from_spec(spec); spec.loader.exec_module(sk)
m, ty, talk, when, room, road, ball, act = sk.m, sk.ty, sk.talk, sk.when, sk.room, sk.road, sk.ball, sk.act
topic, day, revision, boss, TIMES = sk.topic, sk.day, sk.revision, sk.boss, sk.TIMES
START, END = '  // >>> stage-1 (art/lessons/swahili_stage1.py)', '  // <<< stage-1'

# ══ Section 1: greetings & introductions ════════════════════════════════════════════════════════════════════════
A = 'sw-l1-'
L1 = topic(A, [
    ('Jambo', 'Hello', 'Bonjour', '"Jambo" = hello: the short, friendly greeting you hear everywhere on the coast.',
     "« Jambo » = bonjour : la salutation courte et amicale qu'on entend partout sur la côte."),
    ('Hujambo?', 'How are you?', 'Comment ça va ?', '"Hujambo?" = are you without trouble? It is said to one person.',
     "« Hujambo ? » = tu n'as pas de souci ? Ça se dit à une personne."),
    ('Sijambo', 'I am fine', 'Ça va bien', '"Sijambo" = I have no trouble: the answer to Hujambo.', "« Sijambo » = je n'ai pas de souci : la réponse à Hujambo."),
    ('Jina', 'Name', 'Nom', None, None),
    ('Jina lako nani?', 'What is your name?', "Comment tu t'appelles ?", '"Jina lako" = your name, "nani" = who: "your name is who?"',
     "« Jina lako » = ton nom, « nani » = qui : « ton nom est qui ? »"),
    ('Karibu', 'Welcome', 'Bienvenue', '"Karibu" = welcome, come in. It is also the answer to "Asante": you are welcome.',
     "« Karibu » = bienvenue, entre. C'est aussi la réponse à « Asante » : de rien."),
    ('Kwa heri', 'Goodbye', 'Au revoir', '"Kwa heri" = with blessing: goodbye.', "« Kwa heri » = avec bénédiction : au revoir."),
], [
    (1, m(None, 'Juma waves at you from the baraza. What is he saying?', 'Juma te fait signe depuis le baraza. Que dit-il ?', 'Hello',
          ['Hello', 'Goodbye', 'Thank you', 'Please'], ['Bonjour', 'Au revoir', 'Merci', "S'il te plaît"],
          ex='"Jambo!" = hello! You can answer "Jambo!" too.', exf="« Jambo ! » = bonjour ! Tu peux répondre « Jambo ! » aussi.",
          talk=talk('ugo', 'Jambo!', True, 'Jambo!'))),
    (4, m(None, 'Zawadi asks you something. What does she want to know?', 'Zawadi te demande quelque chose. Que veut-elle savoir ?',
          'How you are', ['How you are', 'Your name', 'Where you live', 'Your age'],
          ['Comment tu vas', 'Ton nom', 'Où tu habites', 'Ton âge'],
          ex='"Hujambo?" = how are you? (are you without trouble?)', exf="« Hujambo ? » = comment ça va ?", talk=talk('woman', 'Hujambo?', False, 'Sijambo!'))),
    (7, ty(None, 'Answer Zawadi: tell her you are fine.', "Réponds à Zawadi : dis-lui que ça va bien.", 'Sijambo',
           '"Sijambo" = I am fine (I have no trouble).', "« Sijambo » = ça va bien.")),
    (10, m(None, 'What does Juma ask you?', 'Que te demande Juma ?', 'What is your name?',
           ['What is your name?', 'How are you?', 'Where are you going?', 'How old are you?'],
           ["Comment tu t'appelles ?", 'Comment ça va ?', 'Où vas-tu ?', 'Quel âge as-tu ?'],
           talk=talk('ugo', 'Jina lako nani?'))),
    (11, ty(None, 'Answer Juma with YOUR name: "Jina langu ni …"', "Réponds à Juma avec TON prénom : « Jina langu ni … »",
            'Jina langu ni …', 'Jina langu ni … = My name is … (jina = name, langu = my, ni = is)',
            "Jina langu ni … = Je m'appelle … (jina = nom, langu = mon, ni = est)",
            acceptPrefix='Jina langu ni', talk=talk('ugo', 'Jina lako nani?', False, 'Karibu, {name}!'))),
    (14, m(None, 'What is Zawadi telling you?', 'Que te dit Zawadi ?', 'Her name', ['Her name', 'Her age', 'Her town', 'Her job'],
           ['Son prénom', 'Son âge', 'Sa ville', 'Son métier'], ex='"Jina langu ni Zawadi" = my name is Zawadi. (Zawadi also means "gift".)',
           exf="« Jina langu ni Zawadi » = je m'appelle Zawadi. (Zawadi veut aussi dire « cadeau ».)", talk=talk('woman', 'Jina langu ni Zawadi.'))),
    (17, m(None, 'In "Jina langu", which word means "my"?', 'Dans « Jina langu », quel mot veut dire « mon » ?', 'langu',
           ['langu', 'jina', 'ni', 'nani'],
           ex='"Jina" = name, "langu" = my: the word for "my" comes AFTER the thing in Swahili.',
           exf="« Jina » = nom, « langu » = mon : en swahili, « mon » vient APRÈS la chose.")),
    (20, m(None, 'Zawadi is leaving. What does she say?', "Zawadi s'en va. Que dit-elle ?", 'Goodbye',
           ['Goodbye', 'Good morning', 'Welcome', 'Please'], ['Au revoir', 'Bonjour (matin)', 'Bienvenue', "S'il te plaît"],
           talk=talk('woman', 'Kwa heri!', True, 'Kwa heri!'))),
])

A = 'sw-l2-'
L2 = topic(A, [
    ('Mlango', 'Door', 'Porte', None, None),
    ('Taa', 'Lamp', 'Lampe', None, None),
    ('Chumba', 'Room', 'Chambre', None, None),
    ('Fungua', 'Open', 'Ouvrir', None, None),
    ('Funga', 'Close', 'Fermer', '"Funga" = close, shut; "fungua" (with -ua) = undo it: open.', "« Funga » = fermer ; « fungua » (avec -ua) = défaire : ouvrir."),
    ('Washa', 'Switch on', 'Allumer', None, None),
    ('Zima', 'Put out', 'Éteindre', None, None),
    ('Tafadhali', 'Please', "S'il te plaît", '"Tafadhali" = please, to anyone.', "« Tafadhali » = s'il te plaît, à tout le monde."),
], [
    (2, room(None, 'Tafadhali, funga mlango.', 'door', 'open', 'on', '"Funga mlango" = close the door: funga = close, mlango = door.',
             "« Funga mlango » = ferme la porte : funga = fermer, mlango = porte.")),
    (6, room(None, 'Zima taa.', 'lamp', 'closed', 'on', '"Zima taa" = put out the lamp: zima = put out, taa = lamp.',
             "« Zima taa » = éteins la lampe : zima = éteindre, taa = lampe.")),
    (10, room(None, 'Tafadhali, fungua mlango.', 'door', 'closed', 'off', '"Fungua mlango" = open the door.',
              "« Fungua mlango » = ouvre la porte.")),
    (14, room(None, 'Washa taa.', 'lamp', 'open', 'off', '"Washa taa" = switch on the lamp.', "« Washa taa » = allume la lampe.")),
    (17, room(None, 'Funga mlango, tafadhali.', 'door', 'open', 'off', '"Tafadhali" can come first or last: it is still please.',
              "« Tafadhali » peut venir au début ou à la fin : c'est toujours s'il te plaît.")),
    (19, m(None, 'Zawadi says "Asante!" after you help her. What does it mean?', "Zawadi dit « Asante ! » après ton aide. Que veut dire ce mot ?",
           'Thank you', ['Thank you', 'Sorry', 'Goodbye', 'Come here'], ['Merci', 'Pardon', 'Au revoir', 'Viens ici'],
           ex='"Asante" = thank you. The answer: "Karibu" (you are welcome).', exf="« Asante » = merci. On répond : « Karibu » (de rien).",
           talk=talk('woman', 'Asante!', False, 'Karibu!'))),
])

A = 'sw-l3-'
L3 = topic(A, [
    ("Ng'ombe", 'Cow', 'Vache', '"Ng\'" is the "ng" of "singer", at the start of a word: ng\'ombe.', "« Ng' » est le « ng » de « parking », en début de mot : ng'ombe."),
    ('Nyumba', 'House', 'Maison', '"Ny" as in "canyon": nyumba.', "« Ny » comme « gn » dans « montagne » : nyumba."),
    ('Ghali', 'Expensive', 'Cher', '"Gh" is a soft g from the throat (from Arabic).', "« Gh » est un g doux de la gorge (de l'arabe)."),
    ('Chai', 'Tea', 'Thé', '"Ch" as in "chair": chai.', "« Ch » comme « tch » : chai."),
    ('Ninaelewa', 'I understand', 'Je comprends', '"Ni-na-elewa" = I - now - understand.', "« Ni-na-elewa » = je - en ce moment - comprendre."),
    ('Sielewi', 'I do not understand', 'Je ne comprends pas', '"Si-" = I ... not: sielewi = I do not understand.', "« Si- » = je ne ... pas : sielewi = je ne comprends pas."),
    ('Tafadhali rudia', 'Please say it again', "Répète, s'il te plaît", '"Rudia" = repeat, say again.', "« Rudia » = répéter."),
], [
    (1, m(None, 'Swahili has five vowels: a e i o u. How are they said?', 'Le swahili a cinq voyelles : a e i o u. Comment se disent-elles ?',
          'Always the same, clear and short', ['Always the same, clear and short', 'Like English, it changes', 'Some are silent', 'Only a and o are said'],
          ['Toujours pareil, clair et court', "Comme l'anglais, ça change", 'Certaines sont muettes', 'Seuls a et o se disent'],
          ex='a as in "father", e as in "bed", i as in "ski", o as in "or", u as in "rule". Every vowel is said, every time.',
          exf="a comme « papa », e comme « été », i comme « ski », o comme « or », u comme « ou ». Chaque voyelle se dit, toujours.")),
    (5, m(None, 'Where does the stress fall in most Swahili words?', "Où tombe l'accent dans la plupart des mots swahili ?", 'On the second-last syllable',
          ['On the second-last syllable', 'On the first syllable', 'On the last syllable', 'Nowhere'],
          ['Sur l\'avant-dernière syllabe', 'Sur la première syllabe', 'Sur la dernière syllabe', 'Nulle part'],
          ex='ha-BA-ri, a-SAN-te, ka-RI-bu: the second-last syllable is a little stronger.',
          exf="ha-BA-ri, a-SAN-te, ka-RI-bu : l'avant-dernière syllabe est un peu plus forte.")),
    (8, m(None, '"ng\'ombe" (cow) and "ngoma" (drum): what is different?', "« ng'ombe » (vache) et « ngoma » (tambour) : quelle différence ?",
          'ng\' has no g sound after it', ["ng' has no g sound after it", 'Nothing at all', 'ng is silent', "ng' is said like k"],
          ["ng' n'a pas de son g après", 'Rien du tout', 'ng est muet', "ng' se dit comme k"],
          ex='ng\' = the "ng" of "singer"; ng = the "ng" of "finger" (with a g). The little mark shows which one.',
          exf="ng' = le « ng » de « parking » ; ng = « ng » suivi d'un g. La petite marque montre lequel.")),
    (11, m(None, 'Does Swahili use tones, like Yoruba or Hausa?', 'Le swahili utilise-t-il des tons, comme le yoruba ou le haoussa ?',
           'No, it has no tones', ['No, it has no tones', 'Yes, high and low', 'Only in questions', 'Only for names'],
           ['Non, il n\'a pas de tons', 'Oui, haut et bas', 'Seulement dans les questions', 'Seulement pour les noms'],
           ex='Swahili is one of the few big African languages without tones: the stress on the second-last syllable does the work.',
           exf="Le swahili est l'une des rares grandes langues africaines sans tons : l'accent sur l'avant-dernière syllabe fait le travail.")),
    (14, m(None, 'Many Swahili words come from Arabic, like "dh" in "tafadhali". How is "dh" said?', 'Beaucoup de mots viennent de l\'arabe, comme « dh » dans « tafadhali ». Comment se dit « dh » ?',
           'Like "th" in "this"', ['Like "th" in "this"', 'Like d in "dog"', 'Like z in "zoo"', 'It is silent'],
           ['Comme « th » anglais dans « this »', 'Comme d dans « dos »', 'Comme z dans « zoo »', "C'est muet"],
           ex='"dh" = the soft "th" of "this"; "th" = the "th" of "think".', exf="« dh » = le « th » doux de « this » ; « th » = le « th » de « think ».")),
    (17, m(None, 'Zawadi speaks too fast. What do you say?', 'Zawadi parle trop vite. Que dis-tu ?', 'Tafadhali rudia',
           ['Tafadhali rudia', 'Ninaelewa', 'Kwa heri', 'Karibu'],
           ex='"Tafadhali rudia" = please say it again. You can add "pole pole" = slowly.', exf="« Tafadhali rudia » = répète, s'il te plaît. Tu peux ajouter « pole pole » = doucement.",
           talk=talk('woman', 'Habari? Jina lako nani? Unatoka wapi?', False))),
    (20, m(None, 'Juma explains, and now you understand. What do you say?', 'Juma explique, et maintenant tu comprends. Que dis-tu ?', 'Ninaelewa',
           ['Ninaelewa', 'Sielewi', 'Tafadhali rudia', 'Jambo'])),
])

A = 'sw-l4-'
L4 = topic(A, [
    ('Soko', 'Market', 'Marché', None, None),
    ('Nyumbani', 'At home', 'À la maison', '"Nyumba" = house, "nyumbani" = at home (-ni = at, in).', "« Nyumba » = maison, « nyumbani » = à la maison (-ni = à, dans)."),
    ('Shule', 'School', 'École', None, None),
    ('Kulia', 'Right', 'Droite', None, None),
    ('Kushoto', 'Left', 'Gauche', None, None),
    ('Moja kwa moja', 'Straight on', 'Tout droit', '"Moja kwa moja" = one by one: straight on.', "« Moja kwa moja » = un par un : tout droit."),
    ('Kiti', 'Chair', 'Chaise', None, None),
    ('Sanduku', 'Box, chest', 'Coffre', None, None),
], [
    (1, m(None, 'Juma is lost. What is he asking?', 'Juma est perdu. Que demande-t-il ?', 'Where is the market?',
          ['Where is the market?', 'Where is the school?', 'What is your name?', 'How are you?'],
          ['Où est le marché ?', "Où est l'école ?", "Comment tu t'appelles ?", 'Comment ça va ?'],
          ex='"... liko wapi?" = where is ...? Soko = market.', exf="« ... liko wapi ? » = où est ... ? Soko = marché.",
          talk=talk('ugo', 'Soko liko wapi?'))),
    (3, road(None, 'Nenda moja kwa moja!', 'straight', '"Nenda moja kwa moja" = go straight on: the market is ahead.',
             "« Nenda moja kwa moja » = va tout droit : le marché est devant.")),
    (6, road(None, 'Pinda kulia!', 'right', '"Pinda kulia" = turn right: the school.', "« Pinda kulia » = tourne à droite : l'école.")),
    (9, road(None, 'Pinda kushoto!', 'left', '"Pinda kushoto" = turn left: home.', "« Pinda kushoto » = tourne à gauche : la maison.")),
    (12, road(None, 'Rudi nyuma!', 'back', '"Rudi nyuma" = go back: rudi = return, nyuma = behind.', "« Rudi nyuma » = reviens : rudi = revenir, nyuma = derrière.")),
    (15, ball(None, 'Weka mpira juu ya kiti!', 'elu', '"Juu ya" = on top of: on the chair.', "« Juu ya » = sur : sur la chaise.")),
    (17, ball(None, 'Weka mpira chini ya kiti!', 'okpuru', '"Chini ya" = under.', "« Chini ya » = sous.")),
    (19, ball(None, 'Weka mpira ndani ya sanduku!', 'ime', '"Ndani ya" = inside: into the chest.', "« Ndani ya » = dans : dans le coffre.")),
    (20, ball(None, 'Weka mpira kando ya kiti!', 'akuku', '"Kando ya" = beside.', "« Kando ya » = à côté de.")),
])

L5 = revision('sw-l5-', [L1, L2, L3, L4])

L6 = day('sw-l6-', [
    (1, m(None, '7 in the morning. Juma greets you. What does he say?', '7 h du matin. Juma te salue. Que dit-il ?', 'Good morning', *TIMES,
          ex='"Habari za asubuhi?" = good morning ("news of the morning?"). Answer: "Nzuri" (good).',
          exf="« Habari za asubuhi ? » = bonjour (« des nouvelles du matin ? »). Réponse : « Nzuri » (bien).",
          talk=talk('ugo', 'Habari za asubuhi!', True, 'Nzuri!'))),
    (3, ty(None, 'Answer Juma: the news is good.', 'Réponds à Juma : les nouvelles sont bonnes.', 'Nzuri')),
    (5, m(None, '1 pm. Zawadi is back from the well. What does she say?', '13 h. Zawadi revient du puits. Que dit-elle ?', 'Good afternoon', *TIMES,
          ex='"Habari za mchana?" = good afternoon ("news of the afternoon?").', exf="« Habari za mchana ? » = bon après-midi.",
          talk=talk('woman', 'Habari za mchana!', True, 'Nzuri!'))),
    (7, m(None, 'You bump into Juma at the well. What do you say?', 'Tu bouscules Juma au puits. Que dis-tu ?', 'Samahani',
          ['Samahani', 'Asante', 'Karibu', 'Kwa heri'],
          ex='"Samahani" = excuse me, I am sorry (for something you did). Asante = thank you, Karibu = welcome, Kwa heri = goodbye.',
          exf="« Samahani » = excuse-moi, pardon (pour ce que tu as fait). Asante = merci, Karibu = bienvenue, Kwa heri = au revoir.")),
    (9, m(None, 'Zawadi is thirsty. What does she ask?', 'Zawadi a soif. Que demande-t-elle ?', 'Please give me water',
          ['Please give me water', 'Where is the water?', 'Thank you for the water', 'I am going home'],
          ["S'il te plaît, donne-moi de l'eau", "Où est l'eau ?", "Merci pour l'eau", 'Je rentre à la maison'],
          ex='"Tafadhali, nipe maji": tafadhali = please, nipe = give me, maji = water.',
          exf="« Tafadhali, nipe maji » : tafadhali = s'il te plaît, nipe = donne-moi, maji = eau.",
          talk=talk('woman', 'Tafadhali, nipe maji.', False, 'Asante!'))),
    (11, ty(None, 'Zawadi shares her mangoes with you. Type thank you.', 'Zawadi partage ses mangues avec toi. Écris merci.',
            'Asante', '"Asante" = thank you; "Asante sana" = thank you very much.', "« Asante » = merci ; « Asante sana » = merci beaucoup.")),
    (13, m(None, '6 pm. Mzee Bakari, the elder, greets you. What does he say?', "18 h. Mzee Bakari, l'ancien, te salue. Que dit-il ?",
           'Good evening, my child', ['Good evening, my child', 'Good morning, my friend', 'Good night, my father', 'Welcome to my house'],
           ['Bonsoir, mon enfant', 'Bonjour, mon ami', 'Bonne nuit, mon père', 'Bienvenue chez moi'],
           ex='"Habari za jioni" = good evening, "mwanangu" = my child. Elders call young people "mwanangu".',
           exf="« Habari za jioni » = bonsoir, « mwanangu » = mon enfant.",
           talk=talk('elder', 'Habari za jioni, mwanangu.', True, 'Nzuri, Mzee!'))),
    (15, when(None, 'Greet the elder back: it is evening.', "Réponds à l'ancien : c'est le soir.", 'Habari za jioni',
              'Habari za asubuhi = morning, Habari za mchana = afternoon, Habari za jioni = evening, Usiku mwema = good night.',
              "Habari za asubuhi = matin, Habari za mchana = après-midi, Habari za jioni = soir, Usiku mwema = bonne nuit.")),
    (18, m(None, '9 pm. Juma goes home to sleep. What does he say?', '21 h. Juma rentre dormir. Que dit-il ?', 'Good night', *TIMES,
           ex='"Usiku mwema" = good night: "a good night".', exf="« Usiku mwema » = bonne nuit.",
           talk=talk('ugo', 'Usiku mwema!', True, 'Usiku mwema!'))),
    (20, m(None, 'Zawadi says "Kwa heri! Tutaonana kesho." What is "Tutaonana kesho"?', "Zawadi dit « Kwa heri ! Tutaonana kesho. » Que veut dire « Tutaonana kesho » ?",
           'See you tomorrow', ['See you tomorrow', 'Good morning', 'Come here', 'Sit down'],
           ['À demain', 'Bonjour (matin)', 'Viens ici', 'Assieds-toi'], ex='"Tutaonana" = we will see each other, "kesho" = tomorrow.',
           exf="« Tutaonana » = nous nous verrons, « kesho » = demain.", talk=talk('woman', 'Kwa heri! Tutaonana kesho.', True, 'Tutaonana!'))),
], [L1, L2, L4])

L7 = boss('sw-l7-',
          ty(None, 'The elder tests you. Tell him YOUR name: "Jina langu ni …"', "L'ancien te met à l'épreuve. Dis-lui TON prénom : « Jina langu ni … »",
             'Jina langu ni …', 'Jina langu ni … = My name is …', "Jina langu ni … = Je m'appelle …",
             acceptPrefix='Jina langu ni', talk=talk('elder', 'Karibu, mwanangu! Jina lako nani?', True, 'Vizuri sana, {name}!')),
          m(None, 'The elder is happy with you. What does "Umefanya vizuri" mean?', "L'ancien est content. Que veut dire « Umefanya vizuri » ?",
            'You did well', ['You did well', 'Go home', 'Sit down', 'Come back tomorrow'],
            ['Tu as bien fait', 'Rentre chez toi', 'Assieds-toi', 'Reviens demain'],
            ex='"Umefanya vizuri" = you have done well. You are now Mwenyeji, a local of the town!',
            exf="« Umefanya vizuri » = tu as bien fait. Te voilà Mwenyeji, un enfant de la ville !",
            talk=talk('elder', 'Umefanya vizuri! Sasa wewe ni mwenyeji.', True)),
          [L1, L2, L3, L4], L6)

S1 = [('sw-lesson-1', 'Jambo! Meet Juma and Zawadi', 'Jambo ! Rencontre Juma et Zawadi', L1),
      ('sw-lesson-2', "Chumbani kwa Zawadi: in Zawadi's room", 'Chumbani kwa Zawadi : dans la chambre de Zawadi', L2),
      ('sw-lesson-3', 'Sauti: the sounds of Swahili', 'Sauti : les sons du swahili', L3),
      ('sw-lesson-4', 'Soko liko wapi? Finding the way', 'Soko liko wapi ? Trouver le chemin', L4),
      ('sw-lesson-5', 'Revision: the greetings chest', 'Révision : le coffre des salutations', L5),
      ('sw-lesson-6', 'Habari za asubuhi! A day in the town', 'Habari za asubuhi ! Une journée en ville', L6),
      ('sw-lesson-7', "Mtihani wa Mzee: the elder's test", "Mtihani wa Mzee : l'épreuve de l'ancien", L7)]

# ══ Section 2: greetings through the day ═══════════════════════════════════════════════════════════════════════
A = 'sw-s1b1-'
B1 = topic(A, [
    ('Asubuhi', 'Morning', 'Matin', None, None),
    ('Habari za asubuhi', 'Good morning', 'Bonjour (matin)', '"Habari za asubuhi?" = news of the morning? Said until about noon.',
     "« Habari za asubuhi ? » = des nouvelles du matin ? Jusqu'à midi environ."),
    ('Umeamkaje?', 'How did you wake up?', "Comment t'es-tu réveillé ?", '"Umeamkaje?" = how have you woken up? A warm morning question.',
     "« Umeamkaje ? » = comment t'es-tu réveillé ? Une question chaleureuse du matin."),
    ('Salama', 'Peacefully, well', 'En paix, bien', '"Salama" = peace, safely: "Nimeamka salama" = I woke up well.', "« Salama » = paix : « Nimeamka salama » = je me suis bien réveillé."),
    ('Vizuri sana', 'Very well', 'Très bien', '"Vizuri" = well, "sana" = very.', "« Vizuri » = bien, « sana » = très."),
    ('Ndiyo', 'Yes', 'Oui', None, None),
    ('Hapana', 'No', 'Non', None, None),
], [
    (1, m(None, 'Dawn in the town. Juma comes out of his house. What does he say?', "L'aube en ville. Juma sort de chez lui. Que dit-il ?",
          'Good morning! How did you wake up?', ['Good morning! How did you wake up?', 'Good night! Sleep well.', 'Good afternoon! Are you hungry?', 'Welcome! Sit down.'],
          ["Bonjour ! Comment t'es-tu réveillé ?", 'Bonne nuit ! Dors bien.', 'Bon après-midi ! Tu as faim ?', 'Bienvenue ! Assieds-toi.'],
          talk=talk('ugo', 'Habari za asubuhi! Umeamkaje?', True, 'Salama!'))),
    (4, room(None, 'Kumekucha. Zima taa.', 'lamp', 'closed', 'on', '"Kumekucha" = it has dawned. Zima taa = put out the lamp.',
             "« Kumekucha » = le jour s'est levé. Zima taa = éteins la lampe.")),
    (7, room(None, 'Fungua mlango, tafadhali.', 'door', 'closed', 'off', 'Morning air: open the door.', "L'air du matin : ouvre la porte.")),
    (10, m(None, 'What does "Habari za asubuhi?" really ask?', 'Que demande vraiment « Habari za asubuhi ? » ?', 'What is the news this morning?',
           ['What is the news this morning?', 'Where are you going?', 'Did you eat?', 'What time is it?'],
           ['Quelles sont les nouvelles ce matin ?', 'Où vas-tu ?', 'Tu as mangé ?', 'Quelle heure est-il ?'],
           ex='"Habari" = news, "za" = of, "asubuhi" = morning. The usual answer is "Nzuri" (good), even on a hard day.',
           exf="« Habari » = nouvelles, « za » = de, « asubuhi » = matin. On répond d'habitude « Nzuri » (bien), même un jour difficile.")),
    (13, act(None, 'Habari za asubuhi, mwanangu. Kaa.', 'sit', 'elder', ['stand', 'come', 'water'],
             'The elder greets you and says "Kaa" = sit down.', "L'ancien te salue et dit « Kaa » = assieds-toi.")),
    (16, ty(None, 'Answer the elder: very well.', "Réponds à l'ancien : très bien.", 'Vizuri sana',
            talk=talk('elder', 'Umeamkaje?', False, 'Vizuri!'))),
])

A = 'sw-s1b2-'
B2 = topic(A, [
    ('Mchana', 'Afternoon, daytime', 'Après-midi, journée', None, None),
    ('Habari za mchana', 'Good afternoon', 'Bon après-midi', '"Habari za mchana?" = news of the afternoon? From midday to about 4 pm.',
     "« Habari za mchana ? » = des nouvelles de l'après-midi ? De midi à 16 h environ."),
    ('Jua', 'Sun', 'Soleil', None, None),
    ('Joto', 'Heat', 'Chaleur', None, None),
    ('Njoo hapa', 'Come here', 'Viens ici', '"Njoo" = come, "hapa" = here.', "« Njoo » = viens, « hapa » = ici."),
    ('Lete maji', 'Bring water', "Apporte de l'eau", '"Lete" = bring, "maji" = water.', "« Lete » = apporte, « maji » = eau."),
    ('Pumzika', 'Rest', 'Se reposer', None, None),
], [
    (1, m(None, 'Midday heat. Zawadi comes in from the sun. What does she say?', 'La chaleur de midi. Zawadi rentre du soleil. Que dit-elle ?',
          'Good afternoon! It is hot!', ['Good afternoon! It is hot!', 'Good morning! It is cold!', 'Good night! It is late!', 'Goodbye! It is raining!'],
          ['Bon après-midi ! Il fait chaud !', 'Bonjour ! Il fait froid !', 'Bonne nuit ! Il est tard !', 'Au revoir ! Il pleut !'],
          talk=talk('woman', 'Habari za mchana! Kuna joto!', True, 'Nzuri!'))),
    (5, m(None, 'Mzee Bakari is resting on the baraza in the heat. Juma says "Pumzika, Mzee." What does it mean?', 'Mzee Bakari se repose sur le baraza. Juma dit « Pumzika, Mzee. » Que veut dire ce mot ?',
          'Rest, sir', ['Rest, sir', 'Get up, sir', 'Eat, sir', 'Go home, sir'], ['Repose-toi, monsieur', 'Lève-toi, monsieur', 'Mange, monsieur', 'Rentre, monsieur'],
          ex='"Pumzika" = rest; "Mzee" = elder, sir: the respectful word for an older man.', exf="« Pumzika » = repose-toi ; « Mzee » = ancien, monsieur.")),
    (11, act(None, 'Njoo hapa!', 'come', 'woman', ['sit', 'stand', 'kola'], '"Njoo hapa" = come here: njoo = come, hapa = here.',
             "« Njoo hapa » = viens ici : njoo = viens, hapa = ici.")),
    (14, act(None, 'Tafadhali, lete maji.', 'water', 'woman', ['sit', 'come', 'kola'], '"Lete maji" = bring water: lete = bring, maji = water.',
             "« Lete maji » = apporte de l'eau : lete = apporte, maji = eau.")),
    (17, m(None, '2 pm. Which greeting fits best?', '14 h. Quelle salutation convient le mieux ?', 'Habari za mchana',
           ['Habari za mchana', 'Habari za asubuhi', 'Usiku mwema', 'Kwa heri'])),
])

A = 'sw-s1b3-'
B3 = topic(A, [
    ('Jioni', 'Evening', 'Soir', None, None),
    ('Habari za jioni', 'Good evening', 'Bonsoir', None, None),
    ('Usiku', 'Night', 'Nuit', None, None),
    ('Usiku mwema', 'Good night', 'Bonne nuit', '"Usiku mwema" = a good night.', "« Usiku mwema » = une bonne nuit."),
    ('Lala salama', 'Sleep well', 'Dors bien', '"Lala" = sleep, "salama" = in peace.', "« Lala » = dors, « salama » = en paix."),
    ('Giza', 'Darkness', 'Obscurité', None, None),
    ('Choka', 'Get tired', 'Se fatiguer', '"Nimechoka" = I am tired.', "« Nimechoka » = je suis fatigué."),
], [
    (2, room(None, 'Kuna giza. Washa taa.', 'lamp', 'open', 'off', '"Kuna giza" = it is dark. Washa taa = switch on the lamp.',
             "« Kuna giza » = il fait sombre. Washa taa = allume la lampe.")),
    (6, m(None, 'Juma yawns: "Nimechoka." How is he?', 'Juma bâille : « Nimechoka. » Comment va-t-il ?', 'He is tired',
          ['He is tired', 'He is hungry', 'He is happy', 'He is lost'], ['Il est fatigué', 'Il a faim', 'Il est content', 'Il est perdu'],
          talk=talk('ugo', 'Nimechoka.', False))),
    (9, room(None, 'Funga mlango. Usiku mwema!', 'door', 'open', 'on', 'Night: close the door, then "Usiku mwema" = good night.',
             "La nuit : ferme la porte, puis « Usiku mwema » = bonne nuit.")),
    (12, m(None, 'Zawadi says "Lala salama!" when?', 'Zawadi dit « Lala salama ! » quand ?', 'When someone goes to bed',
           ['When someone goes to bed', 'In the morning', 'At lunch', 'When she arrives'],
           ['Quand quelqu\'un va se coucher', 'Le matin', 'Au déjeuner', 'Quand elle arrive'],
           talk=talk('woman', 'Lala salama!', True, 'Nawe pia!'))),
    (16, when(None, '9 pm. Which greeting is the best fit now?', '21 h. Quelle salutation convient le mieux ?', 'Usiku mwema',
              'At night: Usiku mwema (good night) or Lala salama (sleep well).', "La nuit : Usiku mwema (bonne nuit) ou Lala salama (dors bien).")),
])

A = 'sw-s1b4-'
B4 = topic(A, [
    ('Leo', 'Today', "Aujourd'hui", None, None),
    ('Kesho', 'Tomorrow', 'Demain', None, None),
    ('Jana', 'Yesterday', 'Hier', None, None),
    ('Siku', 'Day', 'Jour', None, None),
    ('Tutaonana', 'See you', 'À bientôt', '"Tutaonana" = we will see each other.', "« Tutaonana » = nous nous reverrons."),
    ('Twende', "Let's go", 'Allons-y', None, None),
    ('Simama', 'Stand up', 'Lève-toi', None, None),
], [
    (1, m(None, 'Juma says "Tutaonana kesho!" When will you meet?', 'Juma dit « Tutaonana kesho ! » Quand vous verrez-vous ?', 'Tomorrow',
          ['Tomorrow', 'Today', 'Yesterday', 'Never'], ['Demain', "Aujourd'hui", 'Hier', 'Jamais'],
          talk=talk('ugo', 'Tutaonana kesho!', True, 'Haya, tutaonana!'))),
    (5, m(None, '"Jana nilikwenda sokoni." When did it happen?', '« Jana nilikwenda sokoni. » Quand est-ce arrivé ?', 'Yesterday',
          ['Yesterday', 'Today', 'Tomorrow', 'Every day'], ['Hier', "Aujourd'hui", 'Demain', 'Chaque jour'],
          ex='"Jana" = yesterday, "nilikwenda" = I went, "sokoni" = to the market.', exf="« Jana » = hier, « nilikwenda » = je suis allé, « sokoni » = au marché.")),
    (10, act(None, 'Tafadhali, beba kikapu changu.', 'basket', 'woman', ['sit', 'come', 'water'],
             '"Beba" = carry, "kikapu changu" = my basket.', "« Beba » = porte, « kikapu changu » = mon panier.")),
    (14, m(None, 'Which word means "today"?', "Quel mot veut dire « aujourd'hui » ?", 'Leo', ['Leo', 'Kesho', 'Jana', 'Siku'])),
    (18, act(None, 'Simama! Twende.', 'stand', 'ugo', ['sit', 'come', 'kola'],
             '"Simama" = stand up, "twende" = let us go.', "« Simama » = lève-toi, « twende » = allons-y.")),
])

B5 = revision('sw-s1b5-', [B1, B2, B3, B4])

B6 = day('sw-s1b6-', [
    (1, m(None, 'Morning on the baraza. Juma greets you. What do you answer?', 'Le matin sur le baraza. Juma te salue. Que réponds-tu ?', 'Nzuri',
          ['Nzuri', 'Usiku mwema', 'Kwa heri', 'Samahani'], talk=talk('ugo', 'Habari za asubuhi!', True, 'Nzuri!'))),
    (4, room(None, 'Kumekucha. Zima taa.', 'lamp', 'open', 'on', 'It has dawned: put out the lamp.', "Le jour s'est levé : éteins la lampe.")),
    (7, act(None, 'Mwanangu, lete maji, tafadhali.', 'water', 'elder', ['sit', 'come', 'kola'],
            'The elder asks for water.', "L'ancien demande de l'eau.")),
    (10, when(None, '1 pm: Zawadi comes by.', '13 h : Zawadi passe.', 'Habari za mchana', talk=talk('woman', 'Habari!', True))),
    (13, when(None, '6 pm: the elder walks by.', "18 h : l'ancien passe.", 'Habari za jioni', talk=talk('elder', 'Mwanangu!', True))),
    (16, room(None, 'Kuna giza. Washa taa.', 'lamp', 'closed', 'off', 'It is dark: switch on the lamp.', "Il fait sombre : allume la lampe.")),
    (19, m(None, 'Night. Zawadi says "Lala salama!" What do you answer?', 'La nuit. Zawadi dit « Lala salama ! » Que réponds-tu ?', 'Usiku mwema',
           ['Usiku mwema', 'Habari za asubuhi', 'Karibu', 'Samahani'], talk=talk('woman', 'Lala salama!', True))),
], [B1, B2, B3, B4])

B7 = boss('sw-s1b7-',
          m(None, "The greetings test. Mzee Bakari: \"Habari za asubuhi?\" What is the best answer?", "L'épreuve des salutations. Mzee Bakari : « Habari za asubuhi ? » Quelle est la meilleure réponse ?",
            'Nzuri, Mzee', ['Nzuri, Mzee', 'Usiku mwema', 'Kwa heri, Mzee', 'Hapana'], talk=talk('elder', 'Habari za asubuhi?', True, 'Vizuri!')),
          m(None, 'The elder nods: "Unajua salamu!" What does he say?', "L'ancien hoche la tête : « Unajua salamu ! » Que dit-il ?", 'You know the greetings!',
            ['You know the greetings!', 'You are late!', 'Go to school!', 'Bring water!'],
            ['Tu connais les salutations !', 'Tu es en retard !', "Va à l'école !", "Apporte de l'eau !"],
            ex='"Unajua" = you know, "salamu" = greetings.', exf="« Unajua » = tu connais, « salamu » = salutations.",
            talk=talk('elder', 'Unajua salamu!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('sw-s1b-1', 'Asubuhi: the morning', 'Asubuhi : le matin', B1),
      ('sw-s1b-2', 'Mchana: the afternoon', "Mchana : l'après-midi", B2),
      ('sw-s1b-3', 'Jioni na usiku: evening and night', 'Jioni na usiku : le soir et la nuit', B3),
      ('sw-s1b-4', 'Leo, kesho, jana: today, tomorrow, yesterday', "Leo, kesho, jana : aujourd'hui, demain, hier", B4),
      ('sw-s1b-5', 'Revision: the day chest', 'Révision : le coffre de la journée', B5),
      ('sw-s1b-6', 'Siku nzima: a day of greetings', 'Siku nzima : une journée de salutations', B6),
      ('sw-s1b-7', 'Mtihani wa salamu: the greetings test', "Mtihani wa salamu : l'épreuve des salutations", B7)]

# ══ Section 3: respect ══════════════════════════════════════════════════════════════════════════════════════════
A = 'sw-s1c1-'
C1 = topic(A, [
    ('Shikamoo', 'Greetings (to an elder)', 'Mes respects (à un ancien)', '"Shikamoo" = the respectful greeting to an older person ("I hold your feet").',
     "« Shikamoo » = la salutation respectueuse à une personne plus âgée (« je tiens tes pieds »)."),
    ('Marahaba', 'Delighted (the elder\'s answer)', "Ravi (la réponse de l'ancien)", '"Marahaba" = the elder\'s answer to Shikamoo: delighted, welcome.',
     "« Marahaba » = la réponse de l'ancien à Shikamoo : ravi."),
    ('Mzee', 'Elder, sir', 'Ancien, monsieur', None, None),
    ('Bibi', 'Grandmother, lady', 'Grand-mère, madame', None, None),
    ('Babu', 'Grandfather', 'Grand-père', None, None),
    ('Mwanangu', 'My child', 'Mon enfant', '"Mwana" = child, "-ngu" = my.', "« Mwana » = enfant, « -ngu » = mon."),
], [
    (1, m(None, 'You meet Mzee Bakari on the baraza. What do you say first?', 'Tu rencontres Mzee Bakari sur le baraza. Que dis-tu d\'abord ?', 'Shikamoo',
          ['Shikamoo', 'Mambo', 'Kwa heri', 'Poa'],
          ex='To an elder you always say "Shikamoo" first. "Mambo?" and "Poa" are only for friends your age.',
          exf="À un ancien, on dit toujours « Shikamoo » d'abord. « Mambo ? » et « Poa » sont seulement pour les amis de ton âge.")),
    (4, m(None, 'The elder answers your Shikamoo. What does he say?', "L'ancien répond à ton Shikamoo. Que dit-il ?", 'Marahaba',
          ['Marahaba', 'Shikamoo', 'Samahani', 'Hapana'], talk=talk('elder', 'Marahaba, mwanangu!', True))),
    (9, act(None, 'Tafadhali, lete tende.', 'kola', 'woman', ['sit', 'come', 'water'],
            '"Tende" = dates: offered with coffee when an elder visits.', "« Tende » = dattes : offertes avec le café quand un ancien vient.")),
    (13, m(None, 'Who do you greet with "Shikamoo"?', 'Qui salues-tu avec « Shikamoo » ?', 'Someone older than you',
           ['Someone older than you', 'A small child', 'Your best friend', 'Nobody, it is rude'],
           ['Quelqu\'un de plus âgé que toi', 'Un petit enfant', 'Ton meilleur ami', "Personne, c'est impoli"])),
    (17, act(None, 'Kaa, mwanangu.', 'sit', 'elder', ['stand', 'come', 'kola'], 'The elder tells you to sit: "kaa".', "L'ancien te dit de t'asseoir : « kaa ».")),
])

A = 'sw-s1c2-'
C2 = topic(A, [
    ('Hamjambo?', 'How are you all?', 'Comment allez-vous ?', '"Hamjambo?" = are you all without trouble? (to a group)', "« Hamjambo ? » = vous n'avez pas de souci ? (à un groupe)"),
    ('Hatujambo', 'We are fine', 'Nous allons bien', '"Hatujambo" = we have no trouble: the group\'s answer.', "« Hatujambo » = nous n'avons pas de souci : la réponse du groupe."),
    ('Karibuni', 'Welcome (to many)', 'Bienvenue (à plusieurs)', '"-ni" at the end = to many people: karibu -> karibuni.', "« -ni » à la fin = à plusieurs : karibu -> karibuni."),
    ('Asanteni', 'Thank you (to many)', 'Merci (à plusieurs)', None, None),
    ('Kwa herini', 'Goodbye (to many)', 'Au revoir (à plusieurs)', None, None),
    ('Rafiki', 'Friend', 'Ami', None, None),
], [
    (1, m(None, 'Zawadi meets you, Juma and Hamisi together. What does she ask?', 'Zawadi vous rencontre, toi, Juma et Hamisi. Que demande-t-elle ?', 'How are you all?',
          ['How are you all?', 'Where are you going?', 'What are your names?', 'Are you hungry?'],
          ['Comment allez-vous ?', 'Où allez-vous ?', 'Quels sont vos noms ?', 'Vous avez faim ?'], talk=talk('woman', 'Hamjambo?', True, 'Hatujambo!'))),
    (5, ty(None, 'Answer Zawadi for the whole group: we are fine.', 'Réponds à Zawadi pour tout le groupe : nous allons bien.', 'Hatujambo')),
    (7, act(None, 'Simama! Mzee amekuja.', 'stand', 'woman', ['sit', 'come', 'water'],
            '"Mzee amekuja" = the elder has come: young people stand up.', "« Mzee amekuja » = l'ancien est arrivé : les jeunes se lèvent.")),
    (12, m(None, 'Mzee Bakari welcomes all of you. What does he say?', 'Mzee Bakari vous accueille tous. Que dit-il ?', 'Karibuni',
           ['Karibuni', 'Karibu', 'Kwa heri', 'Asante'], ex='Karibu to one person, Karibuni to many.', exf="Karibu à une personne, Karibuni à plusieurs.",
           talk=talk('elder', 'Karibuni, wanangu!', True))),
    (18, act(None, 'Njoo hapa, mwanangu.', 'come', 'elder', ['sit', 'stand', 'kola'], 'The elder calls you over.', "L'ancien t'appelle.")),
])

A = 'sw-s1c3-'
C3 = topic(A, [
    ('Mambo?', "What's up?", 'Quoi de neuf ?', '"Mambo?" = things? How are things: only with friends your age.', "« Mambo ? » = les choses ? Quoi de neuf : seulement entre amis du même âge."),
    ('Poa', 'Cool, fine', 'Cool, ça va', '"Poa" = cool: the answer to Mambo.', "« Poa » = cool : la réponse à Mambo."),
    ('Safi', 'Fine, clean', 'Nickel, propre', None, None),
    ('Habari gani?', 'How are things?', 'Comment ça va ?', '"Habari gani?" = what news? It fits anyone.', "« Habari gani ? » = quelles nouvelles ? Ça convient à tout le monde."),
    ('Nzuri', 'Good, fine', 'Bien', None, None),
    ('Je?', 'And? (asking back)', 'Et ? (en retour)', '"Je?" turns a statement into a question: "Na wewe je?" = and you?', "« Je ? » fait une question : « Na wewe je ? » = et toi ?"),
], [
    (1, m(None, 'Juma meets his friend Hamisi in the lane. What does he say?', 'Juma croise son ami Hamisi dans la ruelle. Que dit-il ?', "What's up?",
          ["What's up?", 'Good night', 'Thank you, sir', 'Welcome, all'], ['Quoi de neuf ?', 'Bonne nuit', 'Merci, monsieur', 'Bienvenue, à tous'],
          talk=talk('ugo', 'Mambo?', True, 'Poa!'))),
    (5, m(None, 'Can you say "Mambo?" to Mzee Bakari?', 'Peux-tu dire « Mambo ? » à Mzee Bakari ?', 'No: say Shikamoo',
          ['No: say Shikamoo', 'Yes, always', 'Only at night', 'Only at the market'], ['Non : dis Shikamoo', 'Oui, toujours', 'Seulement la nuit', 'Seulement au marché'],
          ex='"Mambo" is street talk for friends. To an elder: Shikamoo, or "Habari gani, Mzee?"', exf="« Mambo » est le langage de la rue entre amis. À un ancien : Shikamoo, ou « Habari gani, Mzee ? »")),
    (9, ty(None, 'Hamisi asks "Mambo?" Answer like a friend.', 'Hamisi demande « Mambo ? » Réponds comme un ami.', 'Poa', accept=['Safi'])),
    (12, act(None, 'Mambo! Kaa hapa.', 'sit', 'woman', ['stand', 'come', 'water'], 'Friends on the baraza: sit with them.', "Des amis sur le baraza : assieds-toi avec eux.")),
    (16, m(None, 'Zawadi: "Habari gani?" What does she ask?', 'Zawadi : « Habari gani ? » Que demande-t-elle ?', 'How are things?',
           ['How are things?', 'What is your name?', 'Where is the market?', 'Who is that?'],
           ['Comment ça va ?', "Comment tu t'appelles ?", 'Où est le marché ?', 'Qui est-ce ?'], talk=talk('woman', 'Habari gani?', False, 'Nzuri!'))),
])

A = 'sw-s1c4-'
C4 = topic(A, [
    ('Pole', 'Sorry (for your trouble)', 'Désolé (pour toi)', '"Pole" = I feel for you: when someone is hurt, tired or sad. It is not "I did it".',
     "« Pole » = je compatis : quand quelqu'un a mal, est fatigué ou triste. Ce n'est pas « c'est ma faute »."),
    ('Pole sana', 'So sorry', 'Vraiment désolé', None, None),
    ('Samahani', 'Excuse me, sorry', 'Excuse-moi, pardon', '"Samahani" = excuse me, or sorry for a fault you made.', "« Samahani » = excuse-moi, ou pardon pour ta faute."),
    ('Habari za nyumbani?', 'How is the family?', 'Comment va la famille ?', '"Habari za nyumbani?" = news of home?', "« Habari za nyumbani ? » = des nouvelles de la maison ?"),
    ('Wazazi', 'Parents', 'Parents', None, None),
    ('Mama', 'Mother', 'Mère', None, None),
    ('Baba', 'Father', 'Père', None, None),
], [
    (1, m(None, 'Juma falls and hurts his knee. What do you say?', 'Juma tombe et se fait mal au genou. Que dis-tu ?', 'Pole',
          ['Pole', 'Samahani', 'Asante', 'Karibu'], ex='"Pole" = sorry for your pain. "Samahani" is for something YOU did wrong.',
          exf="« Pole » = désolé pour ta douleur. « Samahani », c'est pour ce que TU as fait de mal.", talk=talk('ugo', 'Aah! Mguu wangu!', False, 'Asante!'))),
    (5, m(None, 'You step on Zawadi\'s foot. What do you say?', 'Tu marches sur le pied de Zawadi. Que dis-tu ?', 'Samahani',
          ['Samahani', 'Pole sana', 'Shikamoo', 'Karibuni'])),
    (9, m(None, 'Zawadi asks "Habari za nyumbani?" What does she want to know?', 'Zawadi demande « Habari za nyumbani ? » Que veut-elle savoir ?', 'How your family is',
          ['How your family is', 'Where your house is', 'What you ate', 'When you sleep'],
          ['Comment va ta famille', 'Où est ta maison', 'Ce que tu as mangé', 'Quand tu dors'], talk=talk('woman', 'Habari za nyumbani?', False, 'Nzuri!'))),
    (16, act(None, 'Peleka maji kwa Mama.', 'water', 'woman', ['sit', 'come', 'kola'], '"Peleka ... kwa Mama" = take ... to Mother.', "« Peleka ... kwa Mama » = apporte ... à Maman.")),
])

C5 = revision('sw-s1c5-', [C1, C2, C3, C4])

C6 = day('sw-s1c6-', [
    (1, m(None, 'A visit to Mzee Bakari. You reach his carved door. What do you say?', 'Une visite chez Mzee Bakari. Tu arrives à sa porte sculptée. Que dis-tu ?', 'Hodi!',
          ['Hodi!', 'Mambo!', 'Kwa heri!', 'Poa!'], ex='"Hodi!" = may I come in? The answer from inside: "Karibu!"',
          exf="« Hodi ! » = je peux entrer ? On répond de l'intérieur : « Karibu ! »", talk=talk('elder', 'Karibu!', True))),
    (4, act(None, 'Njoo hapa, mwanangu.', 'come', 'elder', ['sit', 'stand', 'water'], 'The elder calls you over.', "L'ancien t'appelle.")),
    (7, act(None, 'Kaa.', 'sit', 'elder', ['stand', 'come', 'kola'], 'Sit when the elder tells you to.', "Assieds-toi quand l'ancien te le dit.")),
    (10, act(None, 'Tafadhali, lete tende kwa Mzee.', 'kola', 'woman', ['sit', 'come', 'water'], 'Dates for the elder: welcome and respect.',
             "Des dattes pour l'ancien : accueil et respect.")),
    (13, act(None, 'Lete maji.', 'water', 'elder', ['sit', 'come', 'kola'], 'Bring the elder water.', "Apporte de l'eau à l'ancien.")),
    (17, m(None, 'Time to go. What do you say to the elder?', "C'est l'heure de partir. Que dis-tu à l'ancien ?", 'Kwa heri, Mzee',
           ['Kwa heri, Mzee', 'Poa', 'Mambo', 'Hodi'], talk=talk('elder', 'Kwa heri, mwanangu.', True))),
], [C1, C2, C3, C4])

C7 = boss('sw-s1c7-',
          m(None, "The elder's respect test. He walks in while you sit. What do you do first?", "L'épreuve du respect. L'ancien entre alors que tu es assis. Que fais-tu d'abord ?",
            'Stand up and say Shikamoo', ['Stand up and say Shikamoo', 'Stay seated', 'Say Mambo', 'Wave from far'],
            ['Me lever et dire Shikamoo', 'Rester assis', 'Dire Mambo', 'Faire signe de loin'],
            talk=talk('elder', 'Marahaba!', True)),
          m(None, 'The elder smiles. What is "mtoto mwenye adabu"?', "L'ancien sourit. Qu'est-ce qu'un « mtoto mwenye adabu » ?", 'A well-mannered child',
            ['A well-mannered child', 'A market trader', 'A drummer', 'A fisherman'],
            ['Un enfant bien élevé', 'Un commerçant', 'Un tambourineur', 'Un pêcheur'],
            ex='"Mtoto" = child, "mwenye adabu" = with good manners. That is you now!',
            exf="« Mtoto » = enfant, « mwenye adabu » = qui a de bonnes manières. C'est toi maintenant !",
            talk=talk('elder', 'Wewe ni mtoto mwenye adabu!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('sw-s1c-1', 'Shikamoo! Greeting elders', 'Shikamoo ! Saluer les anciens', C1),
      ('sw-s1c-2', 'Hamjambo? Greeting a group', 'Hamjambo ? Saluer un groupe', C2),
      ('sw-s1c-3', 'Mambo? Poa! Friends and elders', 'Mambo ? Poa ! Amis et anciens', C3),
      ('sw-s1c-4', 'Pole na samahani: sorry and excuse me', 'Pole na samahani : désolé et pardon', C4),
      ('sw-s1c-5', 'Revision: the respect chest', 'Révision : le coffre du respect', C5),
      ('sw-s1c-6', 'Hodi! A visit to Mzee Bakari', 'Hodi ! Une visite chez Mzee Bakari', C6),
      ('sw-s1c-7', "Mtihani wa adabu: the elder's respect test", "Mtihani wa adabu : l'épreuve du respect", C7)]

if __name__ == '__main__':
    sk.write(START, END, 1, {1: S1, 2: S2, 3: S3})
