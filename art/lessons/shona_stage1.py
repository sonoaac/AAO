"""Shona stage 1, Mumusha (the village near Masvingo): 3 sections x 7 lessons (12/14, notes/shona-plan.md).
Mirrors IGBO stage 1 lesson for lesson (user 12/14: "everything is to be similar to igbo"):
  1 Greetings & introductions   2 Greetings through the day   3 Formal and everyday (elders, groups, the family)
Re-run:  python art/lessons/shona_stage1.py      (sources: art/SHONA_RESEARCH.md; every line needs native review)
"Mhoro" = hello to a friend, "Mhoroi" = hello to an elder or a group; Wakadii? / Makadii? = how are you (friend / polite);
Ndiripo = I am fine. "ndi-" = I, "u-" = you, "ti-" = we; "ha-" at the START makes a verb negative (handinzwisisi)."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('lk', Path(__file__).resolve().parent / 'shona_kit.py')
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
m, ty, talk, when, room, road, ball, act = lk.m, lk.ty, lk.talk, lk.when, lk.room, lk.road, lk.ball, lk.act
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
START, END = '  // >>> stage-1 (art/lessons/shona_stage1.py)', '  // <<< stage-1'
TIMES_EN = ['Good morning', 'Good afternoon', 'Good evening', 'Good night']
TIMES_FR = ['Bonjour (le matin)', "Bon après-midi", 'Bonsoir', 'Bonne nuit']

# ══ Section 1: greetings & introductions (Igbo: Ndewo! / Adaeze's room / sounds / the way / revision / a day / test) ══
A = 'sn-l1-'
L1 = topic(A, [
    ('Mhoro', 'Hello', 'Bonjour', '"Mhoro" = hello to one friend. "Mhoroi" = hello to an elder or to a group.',
     "« Mhoro » = bonjour à un ami. « Mhoroi » = bonjour à un aîné ou à un groupe."),
    ('Wakadii?', 'How are you?', 'Comment ça va ?', '"Wakadii?" = how are you? to a friend your age.', "« Wakadii ? » = comment ça va ? à un ami de ton âge."),
    ('Ndiripo', 'I am fine', 'Je vais bien', '"Ndiripo" = I am here, I am fine: ndi- = I.', "« Ndiripo » = je suis là, je vais bien : ndi- = je."),
    ('Wakadiiwo?', 'And you?', 'Et toi ?', '"-wo" = too: "Ndiripo, wakadiiwo?" = I am fine, and you?', "« -wo » = aussi : « Ndiripo, wakadiiwo ? » = je vais bien, et toi ?"),
    ('Zita', 'Name', 'Nom', None, None),
    ('Zita rako ndiani?', 'What is your name?', "Comment tu t'appelles ?", '"Zita rako" = your name, "ndiani" = is who.',
     "« Zita rako » = ton nom, « ndiani » = c'est qui."),
    ('Tatenda', 'Thank you', 'Merci', '"Tatenda" = thank you (we thank). "Tatenda chaizvo" = thank you very much.',
     "« Tatenda » = merci (nous remercions). « Tatenda chaizvo » = merci beaucoup."),
], [
    (1, m(None, 'Tinashe waves at you across the path. What is he saying?', "Tinashe te fait signe de l'autre côté du chemin. Que dit-il ?", 'Hello',
          ['Hello', 'Goodbye', 'Thank you', 'Please'], ['Bonjour', 'Au revoir', 'Merci', "S'il te plaît"],
          ex='"Mhoro!" = hello. You answer "Mhoro!" back.', exf="« Mhoro ! » = bonjour. Tu réponds « Mhoro ! »",
          talk=talk('ugo', 'Mhoro!', True, 'Mhoro!'))),
    (4, m(None, 'Rufaro asks you something. What does she want to know?', 'Rufaro te demande quelque chose. Que veut-elle savoir ?',
          'How you are', ['How you are', 'Your name', 'Where you live', 'Your age'],
          ['Comment tu vas', 'Ton nom', 'Où tu habites', 'Ton âge'],
          ex='"Wakadii?" = how are you?', exf="« Wakadii ? » = comment vas-tu ?", talk=talk('woman', 'Mhoro! Wakadii?', False, 'Ndiripo!'))),
    (7, ty(None, 'Answer Rufaro: tell her you are fine.', "Réponds à Rufaro : dis-lui que tu vas bien.", 'Ndiripo',
           '"Ndiripo" = I am fine. You can add "wakadiiwo?" = and you?', "« Ndiripo » = je vais bien. Tu peux ajouter « wakadiiwo ? » = et toi ?")),
    (10, m(None, 'What does Tinashe ask you?', 'Que te demande Tinashe ?', 'What is your name?',
           ['What is your name?', 'How are you?', 'Where are you going?', 'How old are you?'],
           ["Comment tu t'appelles ?", 'Comment ça va ?', 'Où vas-tu ?', 'Quel âge as-tu ?'],
           talk=talk('ugo', 'Zita rako ndiani?'))),
    (11, ty(None, 'Answer Tinashe with YOUR name: "Zita rangu ndi…"', "Réponds à Tinashe avec TON prénom : « Zita rangu ndi… »",
            'Zita rangu ndi …', 'Zita rangu ndi… = My name is … (zita = name, rangu = my, ndi- = is). The name joins on: Zita rangu ndiRufaro.',
            "Zita rangu ndi… = Je m'appelle … (zita = nom, rangu = mon, ndi- = est). Le prénom se colle : Zita rangu ndiRufaro.",
            acceptPrefix='Zita rangu ndi', talk=talk('ugo', 'Zita rako ndiani?', False, 'Mhoro, {name}!'))),
    (14, m(None, 'What is Rufaro telling you?', 'Que te dit Rufaro ?', 'Her name', ['Her name', 'Her age', 'Her town', 'Her job'],
           ['Son prénom', 'Son âge', 'Sa ville', 'Son métier'], ex='"Zita rangu ndi Rufaro" = my name is Rufaro. (The name means joy.)',
           exf="« Zita rangu ndi Rufaro » = je m'appelle Rufaro. (Le prénom veut dire la joie.)", talk=talk('woman', 'Zita rangu ndi Rufaro.'))),
    (17, m(None, 'In "zita rangu", which word means "my"?', 'Dans « zita rangu », quel mot veut dire « mon » ?', 'rangu',
           ['rangu', 'zita', 'rako', 'ndiani'],
           ex='"Rangu" = my, "rako" = your. In Shona "my" comes AFTER the thing: zita rangu = my name (like Igbo aha m).',
           exf="« Rangu » = mon, « rako » = ton. En shona, « mon » vient APRÈS la chose : zita rangu = mon nom.")),
    (20, m(None, 'Rufaro gives you an orange. What do you say?', 'Rufaro te donne une orange. Que dis-tu ?', 'Tatenda',
           ['Tatenda', 'Mhoro', 'Ndiripo', 'Wakadii'], talk=talk('woman', 'Tora!', False, 'Tatenda!'))),
])

A = 'sn-l2-'
L2 = topic(A, [
    ('Musuwo', 'Door', 'Porte', None, None),
    ('Rambi', 'Lamp', 'Lampe', None, None),
    ('Imba', 'House, room', 'Maison, chambre', None, None),
    ('Vhura', 'Open', 'Ouvre', '"vh" is a breathy v: VHU-ra.', "« vh » est un v soufflé : VHU-ra."),
    ('Vhara musuwo', 'Close the door', 'Ferme la porte', '"Vhara" = close; "musuwo" = door. Vhura = open, vhara = close: one letter!',
     "« Vhara » = ferme ; « musuwo » = porte. Vhura = ouvre, vhara = ferme : une seule lettre !"),
    ('Batidza', 'Light (a lamp, a fire)', 'Allume', None, None),
    ('Dzima rambi', 'Put out the lamp', 'Éteins la lampe', '"Dzima" = put out, switch off.', "« Dzima » = éteindre."),
    ('Ndapota', 'Please', "S'il te plaît", '"Ndapota" = please (I beg you).', "« Ndapota » = s'il te plaît (je t'en prie)."),
], [
    (2, room(None, 'Ndapota, vhara musuwo.', 'door', 'open', 'on', '"Ndapota, vhara musuwo" = please, close the door.',
             "« Ndapota, vhara musuwo » = ferme la porte, s'il te plaît.")),
    (6, room(None, 'Dzima rambi.', 'lamp', 'closed', 'on', '"Dzima rambi" = put out the lamp.', "« Dzima rambi » = éteins la lampe.")),
    (10, room(None, 'Ndapota, vhura musuwo.', 'door', 'closed', 'off', '"Vhura musuwo" = open the door.', "« Vhura musuwo » = ouvre la porte.")),
    (14, room(None, 'Batidza rambi.', 'lamp', 'open', 'off', '"Batidza rambi" = light the lamp.', "« Batidza rambi » = allume la lampe.")),
    (17, room(None, 'Vhara musuwo.', 'door', 'open', 'off', 'The plain command: "Vhara musuwo!" = close the door! "Ndapota" makes it polite.',
              "L'ordre simple : « Vhara musuwo ! » = ferme la porte ! « Ndapota » le rend poli.")),
    (19, m(None, 'Rufaro says "Tatenda!" after you help her. What do you answer?', "Rufaro dit « Tatenda ! » après ton aide. Que réponds-tu ?",
           'Hazvina basa', ['Hazvina basa', 'Mhoro', 'Wakadii', 'Dzima rambi'],
           ex='"Hazvina basa" = it is nothing, no problem: a friendly answer to thank you.',
           exf="« Hazvina basa » = ce n'est rien, pas de problème : une réponse amicale à merci.",
           talk=talk('woman', 'Tatenda!', False, 'Hazvina basa!'))),
])

A = 'sn-l3-'
L3 = topic(A, [
    ('Zvakanaka', 'Good, well', 'Bien', '"zv" is a whistled z: zva-ka-NA-ka.', "« zv » est un z sifflé : zva-ka-NA-ka."),
    ('Mvura', 'Water', 'Eau', None, None),
    ('Nzara', 'Hunger', 'Faim', '"nz" is one sound at the start: n-ZA-ra.', "« nz » est un seul son : n-ZA-ra."),
    ('Simuka', 'Stand up', 'Lève-toi', None, None),
    ('Ndinonzwisisa', 'I understand', 'Je comprends', '"Ndi-no-nzwisisa" = I understand.', "« Ndi-no-nzwisisa » = je comprends."),
    ('Handinzwisisi', 'I do not understand', 'Je ne comprends pas', '"Ha-" at the START makes it NOT, and the end turns to -i.',
     "« Ha- » au DÉBUT rend la phrase négative, et la fin devient -i."),
    ('Dzokorora', 'Say it again', 'Répète', '"Dzokorora" = repeat, say it again.', "« Dzokorora » = répète."),
    ('Zvishoma', 'Slowly, a little', 'Doucement, un peu', None, None),
], [
    (1, m(None, 'How is "sv" said, as in "svika" (arrive)?', 'Comment se dit « sv », comme dans « svika » (arriver) ?', 'As a whistled s',
          ['As a whistled s', 'As "es" then "vee"', 'The s is silent', 'Like "w"'],
          ['Comme un s sifflé', '« ès » puis « vé »', 'Le s est muet', 'Comme « w »'],
          ex='sv and zv are whistled: round your lips as you hiss. zva-ka-NA-ka, SVI-ka.',
          exf="sv et zv sont sifflés : arrondis les lèvres en sifflant. zva-ka-NA-ka, SVI-ka.")),
    (5, m(None, 'Shona has tones. What does that mean?', 'Le shona a des tons. Que veut dire cela ?', 'The pitch of a syllable can change the word',
          ['The pitch of a syllable can change the word', 'Every word is shouted', 'Words are sung', 'Nothing'],
          ["La hauteur d'une syllabe peut changer le mot", 'Chaque mot est crié', 'Les mots sont chantés', 'Rien'],
          ex='High and low pitch matter, but everyday spelling does not mark them: listen and copy.',
          exf="La voix haute ou basse compte, mais l'écriture ne la marque pas : écoute et imite.")),
    (8, m(None, 'How do you make a Shona verb negative?', 'Comment rend-on un verbe shona négatif ?', 'Put ha- at the start',
          ['Put ha- at the start', 'Put ha- at the end', 'Say it louder', 'Change nothing'],
          ['Mettre ha- au début', 'Mettre ha- à la fin', 'Le dire plus fort', 'Ne rien changer'],
          ex='"Ndinonzwisisa" = I understand, "Handinzwisisi" = I do not understand.', exf="« Ndinonzwisisa » = je comprends, « Handinzwisisi » = je ne comprends pas.")),
    (11, m(None, 'In "Ndiripo", what does "ndi" at the start mean?', 'Dans « Ndiripo », que veut dire « ndi » au début ?', 'I',
           ['I', 'You', 'We', 'They'], ['Je', 'Tu', 'Nous', 'Ils'],
           ex='"Ndi-" = I: ndiripo = I am fine. "Ti-" = we: tiripo = we are fine.',
           exf="« Ndi- » = je : ndiripo = je vais bien. « Ti- » = nous : tiripo = nous allons bien.")),
    (14, m(None, 'Which word means "stand up"?', 'Quel mot veut dire « lève-toi » ?', 'Simuka', ['Simuka', 'Vhura', 'Vhara', 'Batidza'])),
    (17, m(None, 'Rufaro speaks too fast. What do you say?', 'Rufaro parle trop vite. Que dis-tu ?', 'Ndapota, dzokorora',
           ['Ndapota, dzokorora', 'Ndinonzwisisa', 'Mhoro', 'Tatenda'],
           ex='"Ndapota, dzokorora" = please say it again. Add "zvishoma" = slowly.', exf="« Ndapota, dzokorora » = répète, s'il te plaît. Ajoute « zvishoma » = doucement.",
           talk=talk('woman', 'Mhoro! Wakadii? Zita rako ndiani?', False))),
    (20, m(None, 'Tinashe explains, and now you understand. What do you say?', 'Tinashe explique, et maintenant tu comprends. Que dis-tu ?', 'Ndinonzwisisa',
           ['Ndinonzwisisa', 'Handinzwisisi', 'Dzokorora', 'Mhoro'])),
])

A = 'sn-l4-'
L4 = topic(A, [
    ('Musika', 'Market', 'Marché', None, None),
    ('Chikoro', 'School', 'École', None, None),
    ('Kurudyi', 'Right', 'Droite', '"Kurudyi" = to the right (rudyi = the right hand).', "« Kurudyi » = à droite (rudyi = la main droite)."),
    ('Kuruboshwe', 'Left', 'Gauche', '"Kuruboshwe" = to the left.', "« Kuruboshwe » = à gauche."),
    ('Enda wakananga', 'Go straight', 'Va tout droit', '"Enda" = go, "wakananga" = straight on.', "« Enda » = va, « wakananga » = tout droit."),
    ('Chigaro', 'Chair', 'Chaise', None, None),
    ('Bhokisi', 'Box, chest', 'Coffre', None, None),
], [
    (1, m(None, 'Tinashe is lost. What is he asking?', 'Tinashe est perdu. Que demande-t-il ?', 'Where is the market?',
          ['Where is the market?', 'Where is the school?', 'What is your name?', 'How are you?'],
          ['Où est le marché ?', "Où est l'école ?", "Comment tu t'appelles ?", 'Comment ça va ?'],
          ex='"Musika uri kupi?" = where is the market? (uri = it is, kupi = where)', exf="« Musika uri kupi ? » = où est le marché ? (uri = il est, kupi = où)",
          talk=talk('ugo', 'Musika uri kupi?'))),
    (3, road(None, 'Enda wakananga!', 'straight', '"Enda wakananga" = go straight: the market is ahead.', "« Enda wakananga » = va tout droit : le marché est devant.")),
    (6, road(None, 'Enda kurudyi!', 'right', '"Kurudyi" = to the right: the school.', "« Kurudyi » = à droite : l'école.")),
    (9, road(None, 'Enda kuruboshwe!', 'left', '"Kuruboshwe" = to the left: home.', "« Kuruboshwe » = à gauche : la maison.")),
    (12, road(None, 'Dzoka!', 'back', '"Dzoka" = go back, return.', "« Dzoka » = fais demi-tour, reviens.")),
    (15, ball(None, 'Isa bhora pachigaro!', 'elu', '"Pa-" = on: pachigaro = on the chair. (isa = put, bhora = ball)', "« Pa- » = sur : pachigaro = sur la chaise. (isa = mets, bhora = ballon)")),
    (17, ball(None, 'Isa bhora pasi pechigaro!', 'okpuru', '"Pasi pe-" = under.', "« Pasi pe- » = sous.")),
    (19, ball(None, 'Isa bhora mubhokisi!', 'ime', '"Mu-" = in: mubhokisi = in the box.', "« Mu- » = dans : mubhokisi = dans le coffre.")),
    (20, ball(None, 'Isa bhora parutivi pechigaro!', 'akuku', '"Parutivi pe-" = beside.', "« Parutivi pe- » = à côté de.")),
])

L5 = revision('sn-l5-', [L1, L2, L3, L4])

L6 = day('sn-l6-', [
    (1, m(None, '7 in the morning. Tinashe greets you. What does he say?', '7 h du matin. Tinashe te salue. Que dit-il ?', 'Good morning',
          TIMES_EN, TIMES_FR,
          ex='"Mangwanani" = good morning (and "morning"). Then you ask how they woke up.',
          exf="« Mangwanani » = bonjour le matin (et « le matin »). Puis on demande comment on s'est réveillé.",
          talk=talk('ugo', 'Mangwanani!', True, 'Mangwanani!'))),
    (3, ty(None, 'Ask Tinashe how he woke up.', "Demande à Tinashe comment il s'est réveillé.", 'Wamuka sei?',
           '"Wamuka sei?" = how did you wake up? (wa- = you, muka = wake up, sei = how)', "« Wamuka sei ? » = comment t'es-tu réveillé ?")),
    (5, m(None, '1 pm. Rufaro is back from the market. What does she say?', '13 h. Rufaro revient du marché. Que dit-elle ?', 'Good afternoon', TIMES_EN, TIMES_FR,
          ex='"Masikati" = good afternoon (the middle of the day).', exf="« Masikati » = bon après-midi (le milieu du jour).",
          talk=talk('woman', 'Masikati!', True, 'Masikati!'))),
    (7, m(None, 'You bump into Tinashe at the borehole. What do you say?', 'Tu bouscules Tinashe au forage. Que dis-tu ?', 'Ndine urombo',
          ['Ndine urombo', 'Tatenda', 'Mhoro', 'Hongu'],
          ex='"Ndine urombo" = I am sorry (I have sorrow).', exf="« Ndine urombo » = je suis désolé.")),
    (9, m(None, 'Rufaro is thirsty. What does she ask?', 'Rufaro a soif. Que demande-t-elle ?', 'Please give me water',
          ['Please give me water', 'Where is the water?', 'Thank you for the water', 'I am going home'],
          ["S'il te plaît, donne-moi de l'eau", "Où est l'eau ?", "Merci pour l'eau", 'Je rentre à la maison'],
          ex='"Ndapota, ndipe mvura": ndipe = give me, mvura = water.', exf="« Ndapota, ndipe mvura » : ndipe = donne-moi, mvura = eau.",
          talk=talk('woman', 'Ndapota, ndipe mvura.', False, 'Tatenda!'))),
    (11, ty(None, 'Rufaro shares her peanuts with you. Type thank you.', "Rufaro partage ses arachides avec toi. Écris merci.",
            'Tatenda', '"Tatenda" = thank you; "Tatenda chaizvo" = thank you very much.', "« Tatenda » = merci ; « Tatenda chaizvo » = merci beaucoup.")),
    (13, m(None, '6 pm. Sekuru Shumba, the elder, greets you. What does he say?', "18 h. Sekuru Shumba, l'ancien, te salue. Que dit-il ?",
           'Good evening, my child', ['Good evening, my child', 'Good night, my friend', 'Thank you, my father', 'Welcome to my house'],
           ['Bonsoir, mon enfant', 'Bonne nuit, mon ami', 'Merci, mon père', 'Bienvenue chez moi'],
           ex='"Manheru, mwana wangu" = good evening, my child. You answer "Manheru, Sekuru!"',
           exf="« Manheru, mwana wangu » = bonsoir, mon enfant. Tu réponds « Manheru, Sekuru ! »",
           talk=talk('elder', 'Manheru, mwana wangu.', True, 'Manheru, Sekuru!'))),
    (15, when(None, 'Tinashe is going to bed. What do you wish him?', 'Tinashe va se coucher. Que lui souhaites-tu ?', 'Murare zvakanaka',
              'Mangwanani = morning, Masikati = afternoon, Manheru = evening, Murare zvakanaka = sleep well, good night.',
              "Mangwanani = le matin, Masikati = l'après-midi, Manheru = le soir, Murare zvakanaka = dors bien, bonne nuit.")),
    (18, m(None, '9 pm. Rufaro goes home to sleep. What does she say?', '21 h. Rufaro rentre dormir. Que dit-elle ?', 'Good night', TIMES_EN, TIMES_FR,
           ex='"Murare zvakanaka" = sleep well, good night. You answer "Newewo!" = you too.', exf="« Murare zvakanaka » = dors bien, bonne nuit. Tu réponds « Newewo ! » = toi aussi.",
           talk=talk('woman', 'Murare zvakanaka!', True, 'Newewo!'))),
    (20, m(None, 'Rufaro says "Tichaonana mangwana." What does it mean?', "Rufaro dit « Tichaonana mangwana. » Qu'est-ce que ça veut dire ?",
           'See you tomorrow', ['See you tomorrow', 'Good morning', 'Come here', 'Sit down'],
           ['À demain', 'Bonjour', 'Viens ici', 'Assieds-toi'], ex='"Tichaonana" = we will see each other, "mangwana" = tomorrow.',
           exf="« Tichaonana » = nous nous verrons, « mangwana » = demain.", talk=talk('woman', 'Tichaonana mangwana!', True, 'Hongu!'))),
], [L1, L2, L4])

L7 = boss('sn-l7-',
          ty(None, 'The elder tests you. Tell him YOUR name: "Zita rangu ndi…"', "L'ancien te met à l'épreuve. Dis-lui TON prénom : « Zita rangu ndi… »",
             'Zita rangu ndi …', 'Zita rangu ndi… = My name is …', "Zita rangu ndi… = Je m'appelle …",
             acceptPrefix='Zita rangu ndi', talk=talk('elder', 'Mhoro, mwana wangu! Zita rako ndiani?', True, 'Zvakanaka chaizvo, {name}!')),
          m(None, 'The elder is happy with you. What does "Waita zvakanaka" mean?', "L'ancien est content. Que veut dire « Waita zvakanaka » ?",
            'You did well', ['You did well', 'Go home', 'Sit down', 'Come back tomorrow'],
            ['Tu as bien fait', 'Rentre chez toi', 'Assieds-toi', 'Reviens demain'],
            ex='"Waita zvakanaka" = you have done well (wa- = you, ita = do). Now you are a child of the village: Mwana wemusha!',
            exf="« Waita zvakanaka » = tu as bien fait. Te voilà enfant du village : Mwana wemusha !",
            talk=talk('elder', 'Waita zvakanaka, mwana wangu!', True)),
          [L1, L2, L3, L4], L6)

S1 = [('sn-lesson-1', 'Mhoro! Meet Tinashe and Rufaro', 'Mhoro ! Rencontre Tinashe et Rufaro', L1),
      ('sn-lesson-2', "In Rufaro's room: open, close, light", "Dans la chambre de Rufaro : ouvrir, fermer, allumer", L2),
      ('sn-lesson-3', 'Zvakanaka, ndinonzwisisa: the sounds of Shona', 'Zvakanaka, ndinonzwisisa : les sons du shona', L3),
      ('sn-lesson-4', 'Musika uri kupi? Finding the way', 'Musika uri kupi ? Trouver le chemin', L4),
      ('sn-lesson-5', 'Revision: the greetings chest', 'Révision : le coffre des salutations', L5),
      ('sn-lesson-6', 'Mangwanani! A day in the village', 'Mangwanani ! Une journée au village', L6),
      ('sn-lesson-7', "Sekuru's test", "L'épreuve de Sekuru", L7)]

# ══ Section 2: greetings through the day (Igbo: morning / afternoon / evening + night / today-tomorrow-yesterday) ══
A = 'sn-s1b1-'
B1 = topic(A, [
    ('Mangwanani', 'Morning, good morning', 'Le matin, bonjour', None, None),
    ('Wamuka sei?', 'How did you wake up?', "Comment t'es-tu réveillé ?", '"Wa-muka" = you woke up, "sei" = how: a morning greeting.',
     "« Wa-muka » = tu t'es réveillé, « sei » = comment : une salutation du matin."),
    ('Ndamuka zvakanaka', 'I woke up well', 'Je me suis bien réveillé', None, None),
    ('Zvakanaka chaizvo', 'Very good', 'Très bien', '"Chaizvo" = really, very.', "« Chaizvo » = vraiment, très."),
    ('Kwete', 'No', 'Non', None, None),
    ('Hongu', 'Yes', 'Oui', None, None),
], [
    (1, m(None, 'Dawn in the village. Tinashe comes out of his hut. What does he ask after Mangwanani?', "L'aube au village. Tinashe sort de sa case. Que demande-t-il après Mangwanani ?",
          'How did you wake up?', ['How did you wake up?', 'Are you hungry?', 'Where are you going?', 'Who are you?'],
          ["Comment t'es-tu réveillé ?", 'Tu as faim ?', 'Où vas-tu ?', 'Qui es-tu ?'],
          talk=talk('ugo', 'Mangwanani! Wamuka sei?', True, 'Ndamuka zvakanaka!'))),
    (4, room(None, 'Zuva rabuda. Dzima rambi.', 'lamp', 'closed', 'on', '"Zuva rabuda" = the sun is out. Dzima rambi = put out the lamp.',
             "« Zuva rabuda » = le soleil est levé. Dzima rambi = éteins la lampe.")),
    (7, room(None, 'Ndapota, vhura musuwo.', 'door', 'closed', 'off', 'Morning air: open the door.', "L'air du matin : ouvre la porte.")),
    (10, m(None, 'You did NOT wake up well. What can you answer?', "Tu ne t'es PAS bien réveillé. Que peux-tu répondre ?", 'Kwete, handina kumuka zvakanaka',
           ['Kwete, handina kumuka zvakanaka', 'Hongu, ndamuka zvakanaka', 'Tatenda', 'Murare zvakanaka'],
           ex='"Kwete" = no, and "handina ku-" = I did not: handina kumuka zvakanaka = I did not wake up well.',
           exf="« Kwete » = non, et « handina ku- » = je n'ai pas : handina kumuka zvakanaka = je ne me suis pas bien réveillé.")),
    (13, act(None, 'Mangwanani, mwana wangu. Gara pasi.', 'sit', 'elder', ['stand', 'come', 'water'],
             'The elder greets you and says "Gara pasi" = sit down.', "L'ancien te salue et dit « Gara pasi » = assieds-toi.")),
    (16, ty(None, 'Answer the elder: very good.', "Réponds à l'ancien : très bien.", 'Zvakanaka chaizvo',
            talk=talk('elder', 'Uri sei nhasi?', False, 'Zvakanaka!'))),
])

A = 'sn-s1b2-'
B2 = topic(A, [
    ('Masikati', 'Afternoon, good afternoon', "L'après-midi, bon après-midi", '"Masikati" = the middle of the day: good afternoon.', "« Masikati » = le milieu du jour : bon après-midi."),
    ('Maswera sei?', 'How was your day?', "Comment s'est passée ta journée ?", '"Maswera sei?" = how have you spent the day? An afternoon greeting.',
     "« Maswera sei ? » = comment as-tu passé la journée ? Une salutation de l'après-midi."),
    ('Kuri kupisa', 'It is hot', 'Il fait chaud', '"Kupisa" = to be hot.', "« Kupisa » = être chaud."),
    ('Huya pano', 'Come here', 'Viens ici', '"Huya" = come, "pano" = here.', "« Huya » = viens, « pano » = ici."),
    ('Huya nemvura', 'Bring water', "Apporte de l'eau", '"Huya ne-" = come with: bring.', "« Huya ne- » = viens avec : apporte."),
    ('Zorora', 'Rest', 'Repose-toi', '"Zorora" = rest; "zororai" = rest (polite, to an elder).', "« Zorora » = repose-toi ; « zororai » = reposez-vous (poli)."),
], [
    (1, m(None, 'Midday heat. Rufaro comes in from the sun. What does she say?', 'La chaleur de midi. Rufaro rentre du soleil. Que dit-elle ?',
          'Good afternoon! It is hot!', ['Good afternoon! It is hot!', 'Good morning! It is cold!', 'Good night! It is late!', 'Goodbye! It is raining!'],
          ['Bon après-midi ! Il fait chaud !', 'Bonjour ! Il fait froid !', 'Bonne nuit ! Il est tard !', 'Au revoir ! Il pleut !'],
          talk=talk('woman', 'Masikati! Kuri kupisa!', True, 'Masikati!'))),
    (5, m(None, 'Sekuru is in the shade. Tinashe says "Sekuru, zororai." What does it mean?', "Sekuru est à l'ombre. Tinashe dit « Sekuru, zororai. » Qu'est-ce que ça veut dire ?",
          'Rest, grandfather', ['Rest, grandfather', 'Get up, grandfather', 'Eat, grandfather', 'Go home, grandfather'],
          ['Repose-toi, grand-père', 'Lève-toi, grand-père', 'Mange, grand-père', 'Rentre, grand-père'],
          ex='"Zororai" = rest (polite); "Sekuru" = grandfather, the respectful word for an old man.', exf="« Zororai » = reposez-vous ; « Sekuru » = grand-père.")),
    (11, act(None, 'Huya pano!', 'come', 'woman', ['sit', 'stand', 'basket'], '"Huya pano" = come here.', "« Huya pano » = viens ici.")),
    (14, act(None, 'Ndapota, huya nemvura.', 'water', 'woman', ['sit', 'come', 'basket'], '"Huya nemvura" = bring water.', "« Huya nemvura » = apporte de l'eau.")),
    (17, m(None, '2 pm. You meet Tinashe on the path. Which greeting fits?', '14 h. Tu croises Tinashe sur le chemin. Quelle salutation convient ?', 'Masikati',
           ['Masikati', 'Mangwanani', 'Manheru', 'Murare zvakanaka'])),
])

A = 'sn-s1b3-'
B3 = topic(A, [
    ('Manheru', 'Evening, good evening', 'Le soir, bonsoir', None, None),
    ('Usiku', 'Night', 'La nuit', None, None),
    ('Murare zvakanaka', 'Good night', 'Bonne nuit', '"Murare zvakanaka" = sleep well: good night.', "« Murare zvakanaka » = dors bien : bonne nuit."),
    ('Kwasviba', 'It is dark', 'Il fait sombre', '"Kwasviba" = it has got dark.', "« Kwasviba » = il fait déjà sombre."),
    ('Ndaneta', 'I am tired', 'Je suis fatigué', None, None),
    ('Newewo', 'You too', 'Toi aussi', '"Newewo" = you too, to one person; "nemiwo" to an elder or to many.', "« Newewo » = toi aussi ; « nemiwo » = vous aussi (poli)."),
], [
    (2, room(None, 'Kwasviba. Batidza rambi.', 'lamp', 'open', 'off', '"Kwasviba" = it is dark. Batidza rambi = light the lamp.',
             "« Kwasviba » = il fait sombre. Batidza rambi = allume la lampe.")),
    (6, m(None, 'Tinashe yawns: "Ndaneta." How is he?', 'Tinashe bâille : « Ndaneta. » Comment va-t-il ?', 'He is tired',
          ['He is tired', 'He is hungry', 'He is happy', 'He is lost'], ['Il est fatigué', 'Il a faim', 'Il est content', 'Il est perdu'],
          talk=talk('ugo', 'Ndaneta.', False))),
    (9, room(None, 'Vhara musuwo. Murare zvakanaka!', 'door', 'open', 'on', 'Night: close the door, then "Murare zvakanaka" = good night.',
             "La nuit : ferme la porte, puis « Murare zvakanaka » = bonne nuit.")),
    (12, m(None, 'Rufaro says "Murare zvakanaka!" What do you answer?', 'Rufaro dit « Murare zvakanaka ! » Que réponds-tu ?', 'Newewo',
           ['Newewo', 'Mangwanani', 'Masikati', 'Ndine urombo'], talk=talk('woman', 'Murare zvakanaka!', True, 'Newewo!'))),
    (16, when(None, '6 pm. You meet Rufaro at the borehole. What do you say?', '18 h. Tu croises Rufaro au forage. Que dis-tu ?', 'Manheru',
              'Evening: Manheru. Going to bed: Murare zvakanaka.', "Le soir : Manheru. Au coucher : Murare zvakanaka.")),
])

A = 'sn-s1b4-'
B4 = topic(A, [
    ('Nhasi', 'Today', "Aujourd'hui", None, None),
    ('Mangwana', 'Tomorrow', 'Demain', '"Mangwana" = tomorrow; "mangwanani" = morning: listen to the end!', "« Mangwana » = demain ; « mangwanani » = le matin : écoute la fin !"),
    ('Nezuro', 'Yesterday', 'Hier', None, None),
    ('Tichaonana', 'We will see each other', 'Nous nous verrons', '"Ti-cha-onana" = we-will-see each other.', "« Ti-cha-onana » = nous-allons-nous voir."),
    ('Ngatiende', "Let's go", 'Allons-y', None, None),
    ('Tswanda', 'Basket', 'Panier', None, None),
], [
    (1, m(None, 'Tinashe says "Tichaonana mangwana!" When will you meet?', 'Tinashe dit « Tichaonana mangwana ! » Quand vous verrez-vous ?', 'Tomorrow',
          ['Tomorrow', 'Today', 'Tonight', 'Never'], ['Demain', "Aujourd'hui", 'Ce soir', 'Jamais'],
          ex='"Mangwana" = tomorrow.', exf="« Mangwana » = demain.",
          talk=talk('ugo', 'Tichaonana mangwana!', True, 'Hongu!'))),
    (5, m(None, '"Nezuro ndakaenda kumusika." When did it happen?', '« Nezuro ndakaenda kumusika. » Quand est-ce arrivé ?', 'Yesterday',
          ['Yesterday', 'Today', 'Tonight', 'Every day'], ['Hier', "Aujourd'hui", 'Ce soir', 'Chaque jour'],
          ex='"Nezuro" = yesterday; "ndakaenda" = I went; "kumusika" = to the market.',
          exf="« Nezuro » = hier ; « ndakaenda » = je suis allé ; « kumusika » = au marché.")),
    (10, act(None, 'Ndapota, takura tswanda.', 'basket', 'woman', ['sit', 'come', 'water'],
             '"Takura" = carry, "tswanda" = basket.', "« Takura » = porte, « tswanda » = panier.")),
    (14, m(None, 'Which word means "today"?', "Quel mot veut dire « aujourd'hui » ?", 'Nhasi', ['Nhasi', 'Mangwana', 'Nezuro', 'Usiku'])),
    (18, act(None, 'Simuka! Ngatiende.', 'stand', 'ugo', ['sit', 'come', 'yam'],
             '"Simuka" = stand up, "ngatiende" = let us go.', "« Simuka » = lève-toi, « ngatiende » = allons-y.")),
])

B5 = revision('sn-s1b5-', [B1, B2, B3, B4])

B6 = day('sn-s1b6-', [
    (1, m(None, 'Morning. Tinashe asks "Wamuka sei?" What do you answer?', 'Le matin. Tinashe demande « Wamuka sei ? » Que réponds-tu ?', 'Ndamuka zvakanaka',
          ['Ndamuka zvakanaka', 'Murare zvakanaka', 'Manheru', 'Ndine urombo'], talk=talk('ugo', 'Wamuka sei?', True, 'Zvakanaka!'))),
    (4, room(None, 'Zuva rabuda. Dzima rambi.', 'lamp', 'open', 'on', 'The sun is out: put out the lamp.', "Le soleil est levé : éteins la lampe.")),
    (7, act(None, 'Mwana wangu, ndapota, huya nemvura.', 'water', 'elder', ['sit', 'come', 'yam'], 'The elder asks for water.', "L'ancien demande de l'eau.")),
    (10, when(None, '1 pm: Rufaro comes by.', '13 h : Rufaro passe.', 'Masikati', talk=talk('woman', 'Masikati!', True))),
    (13, when(None, '7 pm: Sekuru Shumba walks past.', '19 h : Sekuru Shumba passe.', 'Manheru')),
    (16, room(None, 'Kwasviba. Batidza rambi.', 'lamp', 'closed', 'off', 'It is dark: light the lamp.', "Il fait sombre : allume la lampe.")),
    (19, m(None, 'Night. Rufaro says "Murare zvakanaka!" What do you answer?', 'La nuit. Rufaro dit « Murare zvakanaka ! » Que réponds-tu ?', 'Newewo',
           ['Newewo', 'Mangwanani', 'Masikati', 'Ndine urombo'], talk=talk('woman', 'Murare zvakanaka!', True))),
], [B1, B2, B3, B4])

B7 = boss('sn-s1b7-',
          m(None, 'The greetings test. Sekuru Shumba says "Mangwanani!" What is the best answer?', "L'épreuve des salutations. Sekuru Shumba dit « Mangwanani ! » Quelle est la meilleure réponse ?",
            'Mangwanani, Sekuru', ['Mangwanani, Sekuru', 'Mangwanani, shamwari', 'Murare zvakanaka', 'Kwete'], talk=talk('elder', 'Mangwanani!', True, 'Zvakanaka!'),
            ex='He is an elder, so add "Sekuru" (grandfather). "Shamwari" (friend) is for someone your age.',
            exf="C'est un ancien, alors ajoute « Sekuru » (grand-père). « Shamwari » (ami) est pour quelqu'un de ton âge."),
          m(None, 'The elder nods: "Unoziva kukwazisa!" What does he say?', "L'ancien hoche la tête : « Unoziva kukwazisa ! » Que dit-il ?", 'You know how to greet!',
            ['You know how to greet!', 'You are late!', 'Go to school!', 'Bring water!'],
            ['Tu sais saluer !', 'Tu es en retard !', "Va à l'école !", "Apporte de l'eau !"],
            ex='"Unoziva" = you know, "kukwazisa" = to greet.', exf="« Unoziva » = tu sais, « kukwazisa » = saluer.",
            talk=talk('elder', 'Unoziva kukwazisa!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('sn-s1b-1', 'Mangwanani: the morning', 'Mangwanani : le matin', B1),
      ('sn-s1b-2', 'Masikati: the afternoon', "Masikati : l'après-midi", B2),
      ('sn-s1b-3', 'Manheru, usiku: evening and night', 'Manheru, usiku : le soir et la nuit', B3),
      ('sn-s1b-4', 'Nhasi, mangwana, nezuro: today, tomorrow, yesterday', "Nhasi, mangwana, nezuro : aujourd'hui, demain, hier", B4),
      ('sn-s1b-5', 'Revision: the greetings chest', 'Révision : le coffre des salutations', B5),
      ('sn-s1b-6', 'Zuva rose: a day of greetings', 'Zuva rose : une journée de salutations', B6),
      ('sn-s1b-7', 'The greetings test', "L'épreuve des salutations", B7)]

# ══ Section 3: formal and everyday (Igbo: Kedụ vs Ndewo / greeting elders / a group / the family / visit / test) ══
A = 'sn-s1c1-'
C1 = topic(A, [
    ('Makadii?', 'How are you? (to an elder)', 'Comment allez-vous ?', '"Makadii?" = how are you? to an elder or to many: ma- shows respect. "Wakadii?" is for a friend.',
     "« Makadii ? » = comment allez-vous ? à un aîné ou à plusieurs : ma- montre le respect. « Wakadii ? » est pour un ami."),
    ('Ndiripo makadiiwo?', 'I am fine, and you?', 'Je vais bien, et vous ?', 'The polite answer: you are fine, and you ask back.', "La réponse polie : tu vas bien, et tu retournes la question."),
    ('Mhoroi', 'Hello (polite)', 'Bonjour (poli)', '"Mhoroi" = hello to an elder or a group; "mhoro" = to a friend.', "« Mhoroi » = bonjour à un aîné ou à un groupe ; « mhoro » = à un ami."),
    ('Wanyangarika', 'Long time no see', 'Ça fait longtemps', '"Wanyangarika!" = you disappeared! Said to someone you have not seen for a long time.',
     "« Wanyangarika ! » = tu as disparu ! À quelqu'un que tu n'as pas vu depuis longtemps."),
    ('Shamwari', 'Friend', 'Ami', None, None),
    ('Mwana wangu', 'My child', 'Mon enfant', None, None),
], [
    (1, m(None, 'Tinashe, your friend, calls out to you. What is he asking?', 'Tinashe, ton ami, te lance un mot. Que demande-t-il ?', 'How are you?',
          ['How are you?', 'Where are you?', 'Are you hungry?', 'Who is that?'], ['Comment ça va ?', 'Où es-tu ?', 'Tu as faim ?', "C'est qui ?"],
          talk=talk('ugo', 'Mhoro shamwari! Wakadii?', True, 'Ndiripo!'))),
    (4, m(None, 'How do you greet an older man politely?', 'Comment salues-tu poliment un homme plus âgé ?', 'Makadii, Baba',
          ['Makadii, Baba', 'Wakadii?', 'Mhoro, shamwari', 'Newewo'],
          ex='"Wakadii?" is for friends. For an older person: "Makadii, Baba" or "Makadii, Amai".',
          exf="« Wakadii ? » est pour les amis. Pour une personne plus âgée : « Makadii, Baba » ou « Makadii, Amai ».")),
    (8, m(None, 'You have not seen Rufaro for weeks. What does she say?', "Tu n'as pas vu Rufaro depuis des semaines. Que dit-elle ?", 'Long time no see!',
          ['Long time no see!', 'See you tomorrow!', 'Good night!', 'Sit down!'], ['Ça fait longtemps !', 'À demain !', 'Bonne nuit !', 'Assieds-toi !'],
          talk=talk('woman', 'Mhoro! Wanyangarika!', True, 'Ndiripo!'))),
    (12, ty(None, 'Sekuru asks "Makadii?" Answer: I am fine, and you?', 'Sekuru demande « Makadii ? » Réponds : je vais bien, et vous ?', 'Ndiripo makadiiwo',
            talk=talk('elder', 'Makadii, mwana wangu?', False))),
    (16, act(None, 'Mhoro, mwana wangu. Gara pasi.', 'sit', 'elder', ['stand', 'come', 'water'], '"Mwana wangu" = my child: elders call young people this. "Gara pasi" = sit down.',
             "« Mwana wangu » = mon enfant : les anciens appellent ainsi les jeunes. « Gara pasi » = assieds-toi.")),
])

A = 'sn-s1c2-'
C2 = topic(A, [
    ('Baba', 'Father, sir', 'Père, monsieur', None, None),
    ('Amai', 'Mother, madam', 'Mère, madame', '"Amai" = mother; also how you greet any older woman.', "« Amai » = mère ; aussi pour saluer toute femme plus âgée."),
    ('Sekuru', 'Grandfather', 'Grand-père', '"Sekuru" = grandfather, and the respect word for an old man.', "« Sekuru » = grand-père, et le mot de respect pour un vieil homme."),
    ('Ambuya', 'Grandmother', 'Grand-mère', None, None),
    ('Mukoma', 'Older brother, older sister', 'Grand frère, grande sœur', None, None),
    ('Kuombera', 'Clapping (to greet, to thank)', 'Applaudir (pour saluer, remercier)', '"Kuombera" = a soft clap of the hands, to greet and to thank elders.',
     "« Kuombera » = taper doucement des mains, pour saluer et remercier les anciens."),
], [
    (1, m(None, 'An older woman greets you: "Mhoroi!" What do you answer?', 'Une femme plus âgée te salue : « Mhoroi ! » Que réponds-tu ?', 'Mhoroi, Amai',
          ['Mhoroi, Amai', 'Mhoro, mukoma', 'Mhoroi, Baba', 'Tatenda'],
          ex='Add who greeted you: an older woman = "Amai".', exf="Ajoute qui t'a salué : une femme plus âgée = « Amai »."),
     ),
    (4, m(None, "Tinashe's father greets you: \"Masikati!\" What do you answer?", 'Le père de Tinashe te salue : « Masikati ! » Que réponds-tu ?', 'Masikati, Baba',
          ['Masikati, Baba', 'Masikati, Amai', 'Masikati, mukoma', 'Murare zvakanaka'])),
    (8, m(None, 'Sekuru Shumba greets you. What do you answer?', 'Sekuru Shumba te salue. Que réponds-tu ?', 'Manheru, Sekuru',
          ['Manheru, Sekuru', 'Manheru, mukoma', 'Newewo', 'Ndine urombo'], talk=talk('elder', 'Manheru, mwana wangu!', True, 'Zvakanaka!'))),
    (12, m(None, 'You are sitting and Sekuru walks in. What do you do?', 'Tu es assis et Sekuru entre. Que fais-tu ?', 'Clap softly and greet him',
           ['Clap softly and greet him', 'Stay seated, say nothing', 'Leave the room', 'Call him by his first name'],
           ['Taper doucement des mains et le saluer', 'Rester assis sans rien dire', 'Quitter la pièce', 'Lui dire son prénom'],
           ex='Young people lower themselves, clap softly (kuombera) and greet: "Mhoroi, Sekuru".',
           exf="Les jeunes se font petits, tapent doucement des mains (kuombera) et saluent : « Mhoroi, Sekuru »."),
     ),
    (16, m(None, 'You hand Sekuru a cup. How do you give it?', 'Tu tends une tasse à Sekuru. Comment la donnes-tu ?', 'With both hands',
           ['With both hands', 'With the left hand', 'You throw it', 'You leave it on the floor'],
           ['Avec les deux mains', 'Avec la main gauche', 'Tu la lances', 'Tu la poses par terre'],
           ex='Give and take with both hands (or the right), often kneeling, to show respect.',
           exf="Donne et prends avec les deux mains (ou la droite), souvent à genoux, par respect.")),
])

A = 'sn-s1c3-'
C3 = topic(A, [
    ('Mhoroi mese', 'Hello everyone', 'Bonjour à tous', '"Mese" = all of you.', "« Mese » = vous tous."),
    ('Makadii mese?', 'How are you all?', 'Comment allez-vous tous ?', None, None),
    ('Tiripo', 'We are fine', 'Nous allons bien', '"Ti-" = we: tiripo = we are fine.', "« Ti- » = nous : tiripo = nous allons bien."),
    ('Ndoenda', 'I am off, I am going', "Je m'en vais", None, None),
    ('Fambai zvakanaka', 'Go well, goodbye', 'Allez bien, au revoir', '"Fambai zvakanaka" = go well: said to the one who leaves.', "« Fambai zvakanaka » = allez bien : à celui qui part."),
    ('Chisarai zvakanaka', 'Stay well, goodbye', 'Restez bien, au revoir', '"Chisarai zvakanaka" = stay well: said by the one who leaves.', "« Chisarai zvakanaka » = restez bien : dit par celui qui part."),
    ('Mauya', 'Welcome', 'Bienvenue', '"Mauya" = you have come: welcome.', "« Mauya » = vous êtes venus : bienvenue."),
], [
    (1, m(None, 'Sekuru asks the group "Makadii mese?" What do you all answer?', 'Sekuru demande au groupe « Makadii mese ? » Que répondez-vous tous ?', 'Tiripo',
          ['Tiripo', 'Ndiripo', 'Murare zvakanaka', 'Newewo'], talk=talk('elder', 'Mhoroi mese! Makadii mese?', True, 'Zvakanaka!'))),
    (5, ty(None, 'Greet a room of people.', 'Salue une pièce pleine de monde.', 'Mhoroi mese')),
    (9, m(None, 'Rufaro says "Ndoenda." What is happening?', 'Rufaro dit « Ndoenda. » Que se passe-t-il ?', 'She is leaving',
          ['She is leaving', 'She is arriving', 'She is eating', 'She is sleeping'], ['Elle part', 'Elle arrive', 'Elle mange', 'Elle dort'],
          talk=talk('woman', 'Ndoenda.', True, 'Fambai zvakanaka!'))),
    (13, m(None, "You are leaving Sekuru's home. What do you say to him?", 'Tu quittes la maison de Sekuru. Que lui dis-tu ?', 'Chisarai zvakanaka',
           ['Chisarai zvakanaka', 'Fambai zvakanaka', 'Mauya', 'Mangwanani'],
           ex='The one who leaves says "Chisarai zvakanaka" (stay well); the one who stays answers "Fambai zvakanaka" (go well).',
           exf="Celui qui part dit « Chisarai zvakanaka » (restez bien) ; celui qui reste répond « Fambai zvakanaka » (allez bien).")),
    (17, m(None, 'Tinashe is back from Harare. What do you say?', 'Tinashe revient de Harare. Que dis-tu ?', 'Mauya',
           ['Mauya', 'Fambai zvakanaka', 'Murare zvakanaka', 'Ndine urombo'], talk=talk('ugo', 'Ndadzoka!', True, 'Mauya!'),
           ex='"Mauya" = welcome. "Ndadzoka" = I am back.', exf="« Mauya » = bienvenue. « Ndadzoka » = je suis revenu.")),
])

A = 'sn-s1c4-'
C4 = topic(A, [
    ('Mhuri', 'Family', 'Famille', None, None),
    ('Mhuri yako yakadii?', 'How is your family?', 'Comment va ta famille ?', None, None),
    ('Amai vako', 'Your mother', 'Ta mère', None, None),
    ('Ndikwazisirewo amai vako', 'Greet your mother for me', 'Salue ta mère de ma part', '"Ndikwazisirewo" = greet for me.', "« Ndikwazisirewo » = salue de ma part."),
    ('Ndine urombo', 'Sorry', 'Pardon, désolé', None, None),
    ('Pepi', 'So sorry (for your pain)', 'Désolé (pour ta peine)', '"Pepi" = so sorry: say it when someone falls or is hurt.', "« Pepi » = désolé : dis-le quand quelqu'un tombe ou a mal."),
], [
    (1, m(None, 'Sekuru asks you something. What does he want to know?', 'Sekuru te demande quelque chose. Que veut-il savoir ?', 'How your family is',
          ['How your family is', 'Your name', 'Where the market is', 'If you are hungry'],
          ['Comment va ta famille', 'Ton nom', 'Où est le marché', 'Si tu as faim'],
          talk=talk('elder', 'Mhuri yako yakadii?', False, 'Zvakanaka!'))),
    (5, m(None, 'Rufaro says goodbye: "Ndikwazisirewo amai vako!" What does she ask?', 'Rufaro dit au revoir : « Ndikwazisirewo amai vako ! » Que demande-t-elle ?',
          'To greet your mother for her', ['To greet your mother for her', 'To call your mother', 'To bring your mother', 'To thank your mother'],
          ['De saluer ta mère de sa part', "D'appeler ta mère", "D'amener ta mère", 'De remercier ta mère'],
          talk=talk('woman', 'Ndikwazisirewo amai vako!', True, 'Hongu!'))),
    (9, m(None, 'Tinashe falls and hurts his knee. What do you say?', 'Tinashe tombe et se fait mal au genou. Que dis-tu ?', 'Pepi',
          ['Pepi', 'Ndine urombo', 'Tatenda', 'Mauya'], ex='"Pepi" = so sorry, I feel for you. "Ndine urombo" is for your own mistake.',
          exf="« Pepi » = désolé, je compatis. « Ndine urombo » est pour ta propre erreur.", talk=talk('ugo', 'Maiwe!', False, 'Pepi!'))),
    (13, m(None, "You step on Rufaro's foot. What do you say?", "Tu marches sur le pied de Rufaro. Que dis-tu ?", 'Ndine urombo',
           ['Ndine urombo', 'Pepi', 'Fambai zvakanaka', 'Masikati'])),
    (17, act(None, 'Ndapota, huya nemvura, mwana wangu.', 'water', 'elder', ['sit', 'stand', 'come'], 'Bring the elder water, with both hands.',
             "Apporte de l'eau à l'ancien, avec les deux mains.")),
])

C5 = revision('sn-s1c5-', [C1, C2, C3, C4])

C6 = day('sn-s1c6-', [
    (1, m(None, "You arrive at Sekuru Shumba's home in the morning. What do you say?", 'Tu arrives chez Sekuru Shumba le matin. Que dis-tu ?', 'Mangwanani, Sekuru',
          ['Mangwanani, Sekuru', 'Murare zvakanaka, Sekuru', 'Fambai zvakanaka, Sekuru', 'Ndine urombo, Sekuru'], talk=talk('elder', 'Mauya, mwana wangu!', True))),
    (4, act(None, 'Gara pasi, mwana wangu.', 'sit', 'elder', ['stand', 'come', 'water'], '"Gara pasi" = sit down.', "« Gara pasi » = assieds-toi.")),
    (7, m(None, 'An older woman comes in: "Mhoroi!" What do you answer?', 'Une femme âgée entre : « Mhoroi ! » Que réponds-tu ?', 'Mhoroi, Amai',
          ['Mhoroi, Amai', 'Mhoroi, Baba', 'Mhoro, mukoma', 'Pepi'])),
    (10, act(None, 'Ndapota, huya nemvura.', 'water', 'elder', ['sit', 'come', 'yam'], 'Bring the elder water, with both hands.', "Apporte de l'eau à l'ancien, avec les deux mains.")),
    (13, m(None, 'Sekuru tells you his leg hurts. What do you say?', 'Sekuru te dit que sa jambe lui fait mal. Que dis-tu ?', 'Pepi, Sekuru',
           ['Pepi, Sekuru', 'Ndine urombo, Sekuru', 'Mauya, Sekuru', 'Ngatiende, Sekuru'])),
    (16, act(None, 'Simuka, mwana wangu.', 'stand', 'elder', ['sit', 'come', 'yam'], '"Simuka" = stand up: it is time to go.', "« Simuka » = lève-toi : il est l'heure de partir.")),
    (19, m(None, 'You leave. What do you say to Sekuru?', 'Tu pars. Que dis-tu à Sekuru ?', 'Chisarai zvakanaka, Sekuru',
           ['Chisarai zvakanaka, Sekuru', 'Mauya, Sekuru', 'Ndine urombo, Sekuru', 'Mangwanani, Sekuru'])),
], [C1, C2, C3, C4])

C7 = boss('sn-s1c7-',
          m(None, "The elder's respect test. He offers you a plate of food. What do you do?", "L'épreuve du respect. L'ancien t'offre une assiette. Que fais-tu ?",
            'Take it with both hands and say Tatenda', ['Take it with both hands and say Tatenda', 'Grab it with one hand, saying nothing', 'Say Fambai zvakanaka and leave', 'Say Kwete'],
            ['La prendre des deux mains et dire Tatenda', "L'attraper d'une main sans rien dire", 'Dire Fambai zvakanaka et partir', 'Dire Kwete'],
            talk=talk('elder', 'Tora, mwana wangu.', True, 'Tatenda, Sekuru!')),
          m(None, 'The elder smiles: "Uri mwana akanaka!" What does it mean?', "L'ancien sourit : « Uri mwana akanaka ! » Qu'est-ce que ça veut dire ?", 'You are a good child',
            ['You are a good child', 'You are late', 'You are a drummer', 'You are hungry'],
            ['Tu es un bon enfant', 'Tu es en retard', 'Tu es tambourineur', 'Tu as faim'],
            ex='"Uri" = you are, "mwana akanaka" = a good child. That is you now!',
            exf="« Uri » = tu es, « mwana akanaka » = un bon enfant. C'est toi maintenant !",
            talk=talk('elder', 'Uri mwana akanaka!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('sn-s1c-1', 'Wakadii? Makadii? Everyday and polite', 'Wakadii ? Makadii ? Familier et poli', C1),
      ('sn-s1c-2', 'Baba, Amai, Sekuru: greeting elders', 'Baba, Amai, Sekuru : saluer les anciens', C2),
      ('sn-s1c-3', 'Mhoroi mese: a group, hello and goodbye', 'Mhoroi mese : un groupe, bonjour et au revoir', C3),
      ('sn-s1c-4', 'Mhuri yako? Asking after the family', 'Mhuri yako ? Demander des nouvelles de la famille', C4),
      ('sn-s1c-5', 'Revision: the respect chest', 'Révision : le coffre du respect', C5),
      ('sn-s1c-6', 'A visit to Sekuru Shumba', 'Une visite chez Sekuru Shumba', C6),
      ('sn-s1c-7', "Sekuru's respect test", "L'épreuve du respect de Sekuru", C7)]

if __name__ == '__main__':
    lk.write(START, END, 1, {1: S1, 2: S2, 3: S3})
