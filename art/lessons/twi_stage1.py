"""Twi stage 1, Abɔnten (the town square under the big odum tree): 3 sections x 7 lessons (12/14, notes/twi-plan.md).
  1 Greetings & introductions   2 Greetings through the day   3 Respect: Agya / Ɛna / Nana, the right hand, goodbyes, Kafra
Re-run:  python art/lessons/twi_stage1.py      (sources: art/TWI_RESEARCH.md; every line needs native review)
In Twi the greeting is the time of day (Maakye / Maaha / Maadwo), and the answer names WHO greeted you:
Yaa nua (someone your age), Yaa agya (an older man), Yaa ɛna (an older woman), Yaa nana (an elder or chief)."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('tk', Path(__file__).resolve().parent / 'twi_kit.py')
tk = importlib.util.module_from_spec(spec); spec.loader.exec_module(tk)
m, ty, talk, when, room, road, ball, act = tk.m, tk.ty, tk.talk, tk.when, tk.room, tk.road, tk.ball, tk.act
topic, day, revision, boss = tk.topic, tk.day, tk.revision, tk.boss
START, END = '  // >>> stage-1 (art/lessons/twi_stage1.py)', '  // <<< stage-1'
TIMES_EN = ['Good morning', 'Good afternoon', 'Good evening', 'Sleep well']
TIMES_FR = ['Bonjour (le matin)', "Bon après-midi", 'Bonsoir', 'Dors bien']

# ══ Section 1: greetings & introductions ════════════════════════════════════════════════════════════════════════
A = 'tw-l1-'
L1 = topic(A, [
    ('Maakye', 'Good morning', 'Bonjour (le matin)', '"Maakye" = good morning. Twi greets by the time of day.',
     "« Maakye » = bonjour le matin. Le twi salue selon le moment de la journée."),
    ('Yaa nua', 'Hello back, my age-mate', 'Bonjour à toi, mon égal', '"Yaa nua" = the answer to a greeting from someone your age (nua = brother, sister).',
     "« Yaa nua » = la réponse à une salutation de quelqu'un de ton âge (nua = frère, sœur)."),
    ('Wo ho te sɛn?', 'How are you?', 'Comment ça va ?', '"Wo ho te sɛn?" = how is your body, how are you?', "« Wo ho te sɛn ? » = comment est ton corps, comment vas-tu ?"),
    ('Me ho yɛ', 'I am fine', 'Je vais bien', '"Me ho yɛ" = I am fine (my body is good): the answer to Wo ho te sɛn?',
     "« Me ho yɛ » = je vais bien : la réponse à Wo ho te sɛn ?"),
    ('Din', 'Name', 'Nom', None, None),
    ('Wo din de sɛn?', 'What is your name?', "Comment tu t'appelles ?", '"Wo din" = your name, "de sɛn" = is called what.',
     "« Wo din » = ton nom, « de sɛn » = s'appelle comment."),
    ('Medaase', 'Thank you', 'Merci', '"Medaase" = thank you; "Medaase pii" = thank you very much.', "« Medaase » = merci ; « Medaase pii » = merci beaucoup."),
], [
    (1, m(None, 'Kwabena waves at you across the square. What is he saying?', "Kwabena te fait signe de l'autre côté de la place. Que dit-il ?", 'Good morning',
          ['Good morning', 'Goodbye', 'Thank you', 'Please'], ['Bonjour (le matin)', 'Au revoir', 'Merci', "S'il te plaît"],
          ex='"Maakye!" = good morning. You are his age, so you answer "Yaa nua!"', exf="« Maakye ! » = bonjour. Tu as son âge, alors tu réponds « Yaa nua ! »",
          talk=talk('ugo', 'Maakye!', True, 'Yaa nua!'))),
    (4, m(None, 'Ama asks you something. What does she want to know?', 'Ama te demande quelque chose. Que veut-elle savoir ?',
          'How you are', ['How you are', 'Your name', 'Where you live', 'Your age'],
          ['Comment tu vas', 'Ton nom', 'Où tu habites', 'Ton âge'],
          ex='"Wo ho te sɛn?" = how are you?', exf="« Wo ho te sɛn ? » = comment vas-tu ?", talk=talk('woman', 'Wo ho te sɛn?', False, 'Me ho yɛ!'))),
    (7, ty(None, 'Answer Ama: tell her you are fine.', "Réponds à Ama : dis-lui que tu vas bien.", 'Me ho yɛ',
           '"Me ho yɛ" = I am fine. You can add "na wo nso ɛ?" = and you?', "« Me ho yɛ » = je vais bien. Tu peux ajouter « na wo nso ɛ ? » = et toi ?")),
    (10, m(None, 'What does Kwabena ask you?', 'Que te demande Kwabena ?', 'What is your name?',
           ['What is your name?', 'How are you?', 'Where are you going?', 'How old are you?'],
           ["Comment tu t'appelles ?", 'Comment ça va ?', 'Où vas-tu ?', 'Quel âge as-tu ?'],
           talk=talk('ugo', 'Wo din de sɛn?'))),
    (11, ty(None, 'Answer Kwabena with YOUR name: "Me din de …"', "Réponds à Kwabena avec TON prénom : « Me din de … »",
            'Me din de …', 'Me din de … = My name is … (me = my, din = name, de = is called)',
            "Me din de … = Je m'appelle … (me = mon, din = nom, de = s'appelle)",
            acceptPrefix='Me din de', talk=talk('ugo', 'Wo din de sɛn?', False, 'Akwaaba, {name}!'))),
    (14, m(None, 'What is Ama telling you?', 'Que te dit Ama ?', 'Her name', ['Her name', 'Her age', 'Her town', 'Her job'],
           ['Son prénom', 'Son âge', 'Sa ville', 'Son métier'], ex='"Me din de Ama" = my name is Ama. (Ama = a girl born on Saturday.)',
           exf="« Me din de Ama » = je m'appelle Ama. (Ama = une fille née un samedi.)", talk=talk('woman', 'Me din de Ama.'))),
    (17, m(None, 'In "me din", which word means "my"?', 'Dans « me din », quel mot veut dire « mon » ?', 'me',
           ['me', 'din', 'wo', 'de'],
           ex='"Me" = my, "wo" = your, "din" = name: in Twi "my" comes BEFORE the thing, like English.',
           exf="« Me » = mon, « wo » = ton, « din » = nom : en twi, « mon » vient AVANT la chose.")),
    (20, m(None, 'Ama gives you an orange. What do you say?', 'Ama te donne une orange. Que dis-tu ?', 'Medaase',
           ['Medaase', 'Maakye', 'Me ho yɛ', 'Yaa nua'], talk=talk('woman', 'Gye!', False, 'Medaase!'))),
])

A = 'tw-l2-'
L2 = topic(A, [
    ('Ɔpon', 'Door', 'Porte', None, None),
    ('Kanea', 'Lamp, light', 'Lampe', None, None),
    ('Dan', 'Room, house', 'Chambre, maison', None, None),
    ('Bue', 'Open', 'Ouvrir', None, None),
    ('To ɔpon no mu', 'Close the door', 'Ferme la porte', '"To ... mu" = close: "to ɔpon no mu" = close the door (no = the).',
     "« To ... mu » = fermer : « to ɔpon no mu » = ferme la porte (no = le, la)."),
    ('Sɔ', 'Light (a lamp)', 'Allumer', None, None),
    ('Dum', 'Put out', 'Éteindre', None, None),
    ('Mepa wo kyɛw', 'Please', "S'il te plaît", '"Mepa wo kyɛw" = please, literally "I beg you".', "« Mepa wo kyɛw » = s'il te plaît, mot à mot « je te prie »."),
], [
    (2, room(None, 'Mepa wo kyɛw, to ɔpon no mu.', 'door', 'open', 'on', '"Mepa wo kyɛw, to ɔpon no mu" = please, close the door.',
             "« Mepa wo kyɛw, to ɔpon no mu » = ferme la porte, s'il te plaît.")),
    (6, room(None, 'Dum kanea no.', 'lamp', 'closed', 'on', '"Dum kanea no" = put out the lamp.', "« Dum kanea no » = éteins la lampe.")),
    (10, room(None, 'Mepa wo kyɛw, bue ɔpon no.', 'door', 'closed', 'off', '"Bue ɔpon no" = open the door.', "« Bue ɔpon no » = ouvre la porte.")),
    (14, room(None, 'Sɔ kanea no.', 'lamp', 'open', 'off', '"Sɔ kanea no" = light the lamp.', "« Sɔ kanea no » = allume la lampe.")),
    (17, room(None, 'To ɔpon no mu.', 'door', 'open', 'off', 'The plain command: "To ɔpon no mu!" = close the door! "Mepa wo kyɛw" makes it polite.',
              "L'ordre simple : « To ɔpon no mu ! » = ferme la porte ! « Mepa wo kyɛw » le rend poli.")),
    (19, m(None, 'Ama says "Medaase!" after you help her. What do you answer?', "Ama dit « Medaase ! » après ton aide. Que réponds-tu ?",
           'Ɛnnyɛ hwee', ['Ɛnnyɛ hwee', 'Maakye', 'Wo ho te sɛn', 'Dum'],
           ex='"Ɛnnyɛ hwee" = it is nothing: a friendly answer to thank you.', exf="« Ɛnnyɛ hwee » = ce n'est rien : une réponse amicale à merci.",
           talk=talk('woman', 'Medaase!', False, 'Ɛnnyɛ hwee!'))),
])

A = 'tw-l3-'
L3 = topic(A, [
    ('Ɛyɛ', 'It is good', "C'est bien", '"ɛ" sounds like the "e" in "bed": Ɛ-YƐ.', "« ɛ » se dit comme le « è » de « mère »."),
    ('Kɔ', 'Go', 'Va', '"ɔ" sounds like the "aw" in "law": kɔ.', "« ɔ » se dit comme le « o » de « porte »."),
    ('Nsuo', 'Water', 'Eau', None, None),
    ('Gyae', 'Stop', 'Arrête', '"gy" sounds like a soft "j": JAY.', "« gy » se dit comme un « dj » doux."),
    ('Mete aseɛ', 'I understand', 'Je comprends', '"Mete aseɛ" = I hear the bottom of it, I understand.', "« Mete aseɛ » = je comprends."),
    ('Mente aseɛ', 'I do not understand', 'Je ne comprends pas', '"Me-n-te": the n makes it NOT.', "« Me-n-te » : le n rend la phrase négative."),
    ('Ka bio', 'Say it again', 'Répète', '"Ka" = say, "bio" = again.', "« Ka » = dis, « bio » = encore."),
    ('Brɛoo', 'Slowly', 'Doucement', None, None),
], [
    (1, m(None, 'Twi has two letters English does not have. Which one is a Twi letter?', "Le twi a deux lettres que l'anglais n'a pas. Laquelle est une lettre twi ?", 'ɛ',
          ['ɛ', 'q', 'x', 'ç'],
          ex='ɛ = the "e" in "bed" (ɛyɛ), ɔ = the "aw" in "law" (kɔ). Seven vowels: a e ɛ i o ɔ u.',
          exf="ɛ = le « è » (ɛyɛ), ɔ = le « o » ouvert (kɔ). Sept voyelles : a e ɛ i o ɔ u.")),
    (5, m(None, 'Twi has tones. What does that mean?', 'Le twi a des tons. Que veut dire cela ?', 'The pitch of a syllable can change the word',
          ['The pitch of a syllable can change the word', 'Every word is shouted', 'Words are sung', 'Nothing'],
          ["La hauteur d'une syllabe peut changer le mot", 'Chaque mot est crié', 'Les mots sont chantés', 'Rien'],
          ex='High and low pitch matter, but normal spelling does not mark them: listen to people and copy.',
          exf="La voix haute ou basse compte, mais l'écriture ne la marque pas : écoute et imite.")),
    (8, m(None, 'How is "ky" said, as in "Mepa wo kyɛw"?', 'Comment se dit « ky », comme dans « Mepa wo kyɛw » ?', 'Like a soft "ch"',
          ['Like a soft "ch"', 'Like "k" then "y"', 'It is silent', 'Like "z"'], ['Comme un « tch » doux', 'Comme « k » puis « y »', "C'est muet", 'Comme « z »'])),
    (11, m(None, 'In "mmienu" (two), why is the m written twice?', 'Dans « mmienu » (deux), pourquoi le m est-il écrit deux fois ?', 'It is a long sound',
           ['It is a long sound', 'It is a spelling mistake', 'It is silent', 'It means plural'],
           ['Le son est long', "C'est une faute", "C'est muet", 'Ça veut dire pluriel'],
           ex='Double letters are held longer: m-mie-nu.', exf="Les lettres doubles se tiennent plus longtemps : m-mie-nu.")),
    (14, m(None, 'Which word means "stop"?', 'Quel mot veut dire « arrête » ?', 'Gyae', ['Gyae', 'Kɔ', 'Bue', 'Dum'])),
    (17, m(None, 'Ama speaks too fast. What do you say?', 'Ama parle trop vite. Que dis-tu ?', 'Mepa wo kyɛw, ka bio',
           ['Mepa wo kyɛw, ka bio', 'Mete aseɛ', 'Maakye', 'Medaase'],
           ex='"Mepa wo kyɛw, ka bio" = please say it again. Add "brɛoo" = slowly.', exf="« Mepa wo kyɛw, ka bio » = répète, s'il te plaît. Ajoute « brɛoo » = doucement.",
           talk=talk('woman', 'Maakye! Wo ho te sɛn? Wo din de sɛn?', False))),
    (20, m(None, 'Kwabena explains, and now you understand. What do you say?', 'Kwabena explique, et maintenant tu comprends. Que dis-tu ?', 'Mete aseɛ',
           ['Mete aseɛ', 'Mente aseɛ', 'Ka bio', 'Maakye'])),
])

A = 'tw-l4-'
L4 = topic(A, [
    ('Dwam', 'At the market', 'Au marché', '"Dwa" = market, "dwam" = at the market.', "« Dwa » = marché, « dwam » = au marché."),
    ('Fie', 'Home', 'Maison', None, None),
    ('Sukuu', 'School', 'École', None, None),
    ('Nifa', 'Right', 'Droite', None, None),
    ('Benkum', 'Left', 'Gauche', None, None),
    ('Kɔ tee', 'Go straight', 'Va tout droit', '"Kɔ" = go, "tee" = straight.', "« Kɔ » = va, « tee » = droit."),
    ('Akonnwa', 'Chair, stool', 'Chaise, tabouret', None, None),
    ('Adaka', 'Box, chest', 'Coffre', None, None),
], [
    (1, m(None, 'Kwabena is lost. What is he asking?', 'Kwabena est perdu. Que demande-t-il ?', 'Where is the market?',
          ['Where is the market?', 'Where is the school?', 'What is your name?', 'How are you?'],
          ['Où est le marché ?', "Où est l'école ?", "Comment tu t'appelles ?", 'Comment ça va ?'],
          ex='"Dwam no wɔ he?" = where is the market? (wɔ he = is where)', exf="« Dwam no wɔ he ? » = où est le marché ? (wɔ he = est où)",
          talk=talk('ugo', 'Dwam no wɔ he?'))),
    (3, road(None, 'Kɔ tee!', 'straight', '"Kɔ tee" = go straight: the market is ahead.', "« Kɔ tee » = va tout droit : le marché est devant.")),
    (6, road(None, 'Fa nifa!', 'right', '"Fa nifa" = take the right: the school.', "« Fa nifa » = prends à droite : l'école.")),
    (9, road(None, 'Fa benkum!', 'left', '"Fa benkum" = take the left: home.', "« Fa benkum » = prends à gauche : la maison.")),
    (12, road(None, 'San w akyi!', 'back', '"San w akyi" = turn back (san = return, akyi = behind).', "« San w akyi » = fais demi-tour (san = revenir, akyi = derrière).")),
    (15, ball(None, 'Fa bɔɔl no to akonnwa no so!', 'elu', '"So" = on top of: on the chair.', "« So » = sur : sur la chaise.")),
    (17, ball(None, 'Fa bɔɔl no to akonnwa no ase!', 'okpuru', '"Ase" = under.', "« Ase » = sous.")),
    (19, ball(None, 'Fa bɔɔl no to adaka no mu!', 'ime', '"Mu" = in: in the box.', "« Mu » = dans : dans le coffre.")),
    (20, ball(None, 'Fa bɔɔl no to akonnwa no nkyɛn!', 'akuku', '"Nkyɛn" = beside.', "« Nkyɛn » = à côté de.")),
])

L5 = revision('tw-l5-', [L1, L2, L3, L4])

L6 = day('tw-l6-', [
    (1, m(None, '7 in the morning. Kwabena greets you. What does he say?', '7 h du matin. Kwabena te salue. Que dit-il ?', 'Good morning',
          TIMES_EN, TIMES_FR,
          ex='"Maakye" = good morning, until about midday. You are his age: "Yaa nua!"',
          exf="« Maakye » = bonjour le matin, jusqu'à midi environ. Tu as son âge : « Yaa nua ! »",
          talk=talk('ugo', 'Maakye!', True, 'Yaa nua!'))),
    (3, ty(None, 'Answer Kwabena, your age-mate.', 'Réponds à Kwabena, qui a ton âge.', 'Yaa nua')),
    (5, m(None, '1 pm. Ama is back from the farm. What does she say?', '13 h. Ama revient du champ. Que dit-elle ?', 'Good afternoon', TIMES_EN, TIMES_FR,
          ex='"Maaha" = good afternoon, from midday to about 4 pm.', exf="« Maaha » = bon après-midi, de midi à 16 h environ.",
          talk=talk('woman', 'Maaha!', True, 'Yaa nua!'))),
    (7, m(None, 'You bump into Kwabena at the tap. What do you say?', 'Tu bouscules Kwabena au robinet. Que dis-tu ?', 'Kafra',
          ['Kafra', 'Medaase', 'Maakye', 'Aane'],
          ex='"Kafra" = sorry, excuse me.', exf="« Kafra » = pardon, excuse-moi.")),
    (9, m(None, 'Ama is thirsty. What does she ask?', 'Ama a soif. Que demande-t-elle ?', 'Please give me water',
          ['Please give me water', 'Where is the water?', 'Thank you for the water', 'I am going home'],
          ["S'il te plaît, donne-moi de l'eau", "Où est l'eau ?", "Merci pour l'eau", 'Je rentre à la maison'],
          ex='"Mepa wo kyɛw, ma me nsuo": ma me = give me, nsuo = water.', exf="« Mepa wo kyɛw, ma me nsuo » : ma me = donne-moi, nsuo = eau.",
          talk=talk('woman', 'Mepa wo kyɛw, ma me nsuo.', False, 'Medaase!'))),
    (11, ty(None, 'Ama shares her groundnuts with you. Type thank you.', "Ama partage ses arachides avec toi. Écris merci.",
            'Medaase', '"Medaase" = thank you; "Medaase pii" = thank you very much.', "« Medaase » = merci ; « Medaase pii » = merci beaucoup.")),
    (13, m(None, '6 pm. Nana Owusu, the elder, greets you. What does he say?', "18 h. Nana Owusu, l'ancien, te salue. Que dit-il ?",
           'Good evening, my child', ['Good evening, my child', 'Good night, my friend', 'Thank you, my father', 'Welcome to my house'],
           ['Bonsoir, mon enfant', 'Bonne nuit, mon ami', 'Merci, mon père', 'Bienvenue chez moi'],
           ex='"Maadwo, me ba" = good evening, my child. You answer "Yaa nana!" because he is an elder.',
           exf="« Maadwo, me ba » = bonsoir, mon enfant. Tu réponds « Yaa nana ! » car c'est un ancien.",
           talk=talk('elder', 'Maadwo, me ba.', True, 'Yaa nana!'))),
    (15, when(None, 'Kwabena is going to bed. What do you wish him?', 'Kwabena va se coucher. Que lui souhaites-tu ?', 'Da yie',
              'Maakye = morning, Maaha = afternoon, Maadwo = evening, Da yie = sleep well.',
              "Maakye = le matin, Maaha = l'après-midi, Maadwo = le soir, Da yie = dors bien.")),
    (18, m(None, '9 pm. Ama goes home to sleep. What do you say?', '21 h. Ama rentre dormir. Que dis-tu ?', 'Sleep well', TIMES_EN, TIMES_FR,
           ex='"Da yie" = sleep well: da = sleep, yie = well.', exf="« Da yie » = dors bien : da = dormir, yie = bien.",
           talk=talk('woman', 'Da yie!', True, 'Wo nso!'))),
    (20, m(None, 'Ama says "Yɛbɛhyia ɔkyena." What does it mean?', "Ama dit « Yɛbɛhyia ɔkyena. » Qu'est-ce que ça veut dire ?",
           'See you tomorrow', ['See you tomorrow', 'Good morning', 'Come here', 'Sit down'],
           ['À demain', 'Bonjour', 'Viens ici', 'Assieds-toi'], ex='"Yɛbɛhyia" = we will meet, "ɔkyena" = tomorrow.',
           exf="« Yɛbɛhyia » = nous nous verrons, « ɔkyena » = demain.", talk=talk('woman', 'Yɛbɛhyia ɔkyena!', True, 'Aane!'))),
], [L1, L2, L4])

L7 = boss('tw-l7-',
          ty(None, 'The elder tests you. Tell him YOUR name: "Me din de …"', "L'ancien te met à l'épreuve. Dis-lui TON prénom : « Me din de … »",
             'Me din de …', 'Me din de … = My name is …', "Me din de … = Je m'appelle …",
             acceptPrefix='Me din de', talk=talk('elder', 'Maakye, me ba! Wo din de sɛn?', True, 'Ɛyɛ papa, {name}!')),
          m(None, 'The elder is happy with you. What does "Woayɛ papa" mean?', "L'ancien est content. Que veut dire « Woayɛ papa » ?",
            'You did well', ['You did well', 'Go home', 'Sit down', 'Come back tomorrow'],
            ['Tu as bien fait', 'Rentre chez toi', 'Assieds-toi', 'Reviens demain'],
            ex='"Woayɛ papa" = you have done well. Now you are a child of the town!',
            exf="« Woayɛ papa » = tu as bien fait. Te voilà enfant de la ville !",
            talk=talk('elder', 'Woayɛ papa, me ba!', True)),
          [L1, L2, L3, L4], L6)

S1 = [('tw-lesson-1', 'Maakye! Meet Kwabena and Ama', 'Maakye ! Rencontre Kwabena et Ama', L1),
      ('tw-lesson-2', "Ama's room: open, close, light", "La chambre d'Ama : ouvrir, fermer, allumer", L2),
      ('tw-lesson-3', 'Nnyegyeɛ: the sounds of Twi, ɛ and ɔ', 'Nnyegyeɛ : les sons du twi, ɛ et ɔ', L3),
      ('tw-lesson-4', 'Dwam no wɔ he? Finding the way', 'Dwam no wɔ he ? Trouver le chemin', L4),
      ('tw-lesson-5', 'Revision: the greetings chest', 'Révision : le coffre des salutations', L5),
      ('tw-lesson-6', 'Maakye, Maaha, Maadwo: a day in town', 'Maakye, Maaha, Maadwo : une journée en ville', L6),
      ('tw-lesson-7', "Nana's test", "L'épreuve de Nana", L7)]

# ══ Section 2: greetings through the day ═══════════════════════════════════════════════════════════════════════
A = 'tw-s1b1-'
B1 = topic(A, [
    ('Anɔpa', 'Morning', 'Le matin', None, None),
    ('Wodaa yie?', 'Did you sleep well?', 'Tu as bien dormi ?', '"Wo-daa yie?" = did you sleep well?', "« Wodaa yie ? » = as-tu bien dormi ?"),
    ('Medaa yie', 'I slept well', "J'ai bien dormi", None, None),
    ('Yie', 'Well', 'Bien', None, None),
    ('Ɛyɛ papa', 'Very good', 'Très bien', '"Ɛyɛ" = it is good, "papa" = good, very good.', "« Ɛyɛ » = c'est bien, « papa » = bon, très bien."),
    ('Daabi', 'No', 'Non', None, None),
    ('Aane', 'Yes', 'Oui', None, None),
], [
    (1, m(None, 'Dawn in town. Kwabena comes out of his house. What does he ask after Maakye?', "L'aube en ville. Kwabena sort de chez lui. Que demande-t-il après Maakye ?",
          'Did you sleep well?', ['Did you sleep well?', 'Are you hungry?', 'Where are you going?', 'Who are you?'],
          ['Tu as bien dormi ?', 'Tu as faim ?', 'Où vas-tu ?', 'Qui es-tu ?'],
          talk=talk('ugo', 'Maakye! Wodaa yie?', True, 'Aane, medaa yie!'))),
    (4, room(None, 'Ahyɛmu. Dum kanea no.', 'lamp', 'closed', 'on', '"Ahyɛmu" = it is daylight now. Dum kanea no = put out the lamp.',
             "« Ahyɛmu » = il fait jour. Dum kanea no = éteins la lampe.")),
    (7, room(None, 'Mepa wo kyɛw, bue ɔpon no.', 'door', 'closed', 'off', 'Morning air: open the door.', "L'air du matin : ouvre la porte.")),
    (10, m(None, 'Did you sleep badly? What can you answer?', 'Tu as mal dormi ? Que peux-tu répondre ?', 'Daabi, menndaa yie',
           ['Daabi, menndaa yie', 'Aane, medaa yie', 'Medaase', 'Da yie'],
           ex='"Daabi" = no, "menndaa yie" = I did not sleep well (the n makes it NOT).', exf="« Daabi » = non, « menndaa yie » = je n'ai pas bien dormi.")),
    (13, act(None, 'Maakye, me ba. Tena ase.', 'sit', 'elder', ['stand', 'come', 'water'],
             'The elder greets you and says "Tena ase" = sit down.', "L'ancien te salue et dit « Tena ase » = assieds-toi.")),
    (16, ty(None, 'Answer the elder: very good.', "Réponds à l'ancien : très bien.", 'Ɛyɛ papa',
            talk=talk('elder', 'Ɛnnɛ wo ho te sɛn?', False, 'Ɛyɛ!'))),
])

A = 'tw-s1b2-'
B2 = topic(A, [
    ('Maaha', 'Good afternoon', 'Bon après-midi', '"Maaha" = good afternoon, from midday.', "« Maaha » = bon après-midi, à partir de midi."),
    ('Awia', 'Afternoon, sun', 'Après-midi, soleil', None, None),
    ('Ɛyɛ hyew', 'It is hot', 'Il fait chaud', None, None),
    ('Bra ha', 'Come here', 'Viens ici', '"Bra" = come, "ha" = here.', "« Bra » = viens, « ha » = ici."),
    ('Fa nsuo bra', 'Bring water', "Apporte de l'eau", '"Fa ... bra" = take ... and come: bring.', "« Fa ... bra » = prends ... et viens : apporte."),
    ('Home', 'Rest', 'Se reposer', None, None),
], [
    (1, m(None, 'Midday heat. Ama comes in from the sun. What does she say?', 'La chaleur de midi. Ama rentre du soleil. Que dit-elle ?',
          'Good afternoon! It is hot!', ['Good afternoon! It is hot!', 'Good morning! It is cold!', 'Good night! It is late!', 'Goodbye! It is raining!'],
          ['Bon après-midi ! Il fait chaud !', 'Bonjour ! Il fait froid !', 'Bonne nuit ! Il est tard !', 'Au revoir ! Il pleut !'],
          talk=talk('woman', 'Maaha! Ɛyɛ hyew!', True, 'Yaa nua!'))),
    (5, m(None, 'Nana is in the shade. Kwabena says "Nana, home." What does it mean?', "Nana est à l'ombre. Kwabena dit « Nana, home. » Qu'est-ce que ça veut dire ?",
          'Rest, grandfather', ['Rest, grandfather', 'Get up, grandfather', 'Eat, grandfather', 'Go home, grandfather'],
          ['Repose-toi, grand-père', 'Lève-toi, grand-père', 'Mange, grand-père', 'Rentre, grand-père'],
          ex='"Home" (ho-meh) = rest, breathe; "Nana" = grandparent, the respectful word for an old person.', exf="« Home » = repose-toi ; « Nana » = grand-parent.")),
    (11, act(None, 'Bra ha!', 'come', 'woman', ['sit', 'stand', 'kola'], '"Bra ha" = come here.', "« Bra ha » = viens ici.")),
    (14, act(None, 'Mepa wo kyɛw, fa nsuo bra.', 'water', 'woman', ['sit', 'come', 'kola'], '"Fa nsuo bra" = bring water.', "« Fa nsuo bra » = apporte de l'eau.")),
    (17, m(None, '2 pm. You meet Kwabena on the path. Which greeting fits?', '14 h. Tu croises Kwabena sur le chemin. Quelle salutation convient ?', 'Maaha',
           ['Maaha', 'Maakye', 'Maadwo', 'Da yie'])),
])

A = 'tw-s1b3-'
B3 = topic(A, [
    ('Maadwo', 'Good evening', 'Bonsoir', '"Maadwo" = good evening, from about 4 pm.', "« Maadwo » = bonsoir, à partir de 16 h environ."),
    ('Anwummerɛ', 'Evening', 'Le soir', None, None),
    ('Anadwo', 'Night', 'La nuit', None, None),
    ('Da yie', 'Sleep well', 'Dors bien', '"Da" = sleep, "yie" = well.', "« Da » = dors, « yie » = bien."),
    ('Ɛyɛ sum', 'It is dark', 'Il fait sombre', None, None),
    ('Mabrɛ', 'I am tired', 'Je suis fatigué', None, None),
    ('Wo nso', 'You too', 'Toi aussi', '"Wo nso" = you too: the answer to Da yie.', "« Wo nso » = toi aussi : la réponse à Da yie."),
], [
    (2, room(None, 'Ɛyɛ sum. Sɔ kanea no.', 'lamp', 'open', 'off', '"Ɛyɛ sum" = it is dark. Sɔ kanea no = light the lamp.',
             "« Ɛyɛ sum » = il fait sombre. Sɔ kanea no = allume la lampe.")),
    (6, m(None, 'Kwabena yawns: "Mabrɛ." How is he?', 'Kwabena bâille : « Mabrɛ. » Comment va-t-il ?', 'He is tired',
          ['He is tired', 'He is hungry', 'He is happy', 'He is lost'], ['Il est fatigué', 'Il a faim', 'Il est content', 'Il est perdu'],
          talk=talk('ugo', 'Mabrɛ.', False))),
    (9, room(None, 'To ɔpon no mu. Da yie!', 'door', 'open', 'on', 'Night: close the door, then "Da yie" = sleep well.',
             "La nuit : ferme la porte, puis « Da yie » = dors bien.")),
    (12, m(None, 'Ama says "Da yie!" What do you answer?', 'Ama dit « Da yie ! » Que réponds-tu ?', 'Wo nso',
           ['Wo nso', 'Maakye', 'Maaha', 'Kafra'], talk=talk('woman', 'Da yie!', True, 'Wo nso!'))),
    (16, when(None, '6 pm. You meet Ama at the well. What do you say?', '18 h. Tu croises Ama au puits. Que dis-tu ?', 'Maadwo',
              'Evening: Maadwo. Going to bed: Da yie.', "Le soir : Maadwo. Au coucher : Da yie.")),
])

A = 'tw-s1b4-'
B4 = topic(A, [
    ('Ɛnnɛ', 'Today', "Aujourd'hui", None, None),
    ('Ɔkyena', 'Tomorrow', 'Demain', '"Ɔkyena": ky = a soft ch, aw-CHEH-na.', "« Ɔkyena » : ky = un tch doux."),
    ('Nnɛra', 'Yesterday', 'Hier', None, None),
    ('Yɛbɛhyia', 'We will meet', 'Nous nous verrons', '"Yɛ-bɛ-hyia" = we-will-meet.', "« Yɛ-bɛ-hyia » = nous-allons-nous voir."),
    ('Yɛnkɔ', "Let's go", 'Allons-y', None, None),
    ('Sɔre', 'Stand up', 'Lève-toi', None, None),
    ('Kɛntɛn', 'Basket', 'Panier', None, None),
], [
    (1, m(None, 'Kwabena says "Yɛbɛhyia ɔkyena!" When will you meet?', 'Kwabena dit « Yɛbɛhyia ɔkyena ! » Quand vous verrez-vous ?', 'Tomorrow',
          ['Tomorrow', 'Today', 'Yesterday', 'Never'], ['Demain', "Aujourd'hui", 'Hier', 'Jamais'],
          talk=talk('ugo', 'Yɛbɛhyia ɔkyena!', True, 'Aane!'))),
    (5, m(None, '"Nnɛra mekɔɔ dwam." When did it happen?', '« Nnɛra mekɔɔ dwam. » Quand est-ce arrivé ?', 'Yesterday',
          ['Yesterday', 'Today', 'Tomorrow', 'Every day'], ['Hier', "Aujourd'hui", 'Demain', 'Chaque jour'],
          ex='"Nnɛra" = yesterday, "mekɔɔ" = I went, "dwam" = to the market.', exf="« Nnɛra » = hier, « mekɔɔ » = je suis allé, « dwam » = au marché.")),
    (10, act(None, 'Mepa wo kyɛw, soa me kɛntɛn no.', 'basket', 'woman', ['sit', 'come', 'water'],
             '"Soa" = carry (on the head), "me kɛntɛn" = my basket.', "« Soa » = porter (sur la tête), « me kɛntɛn » = mon panier.")),
    (14, m(None, 'Which word means "today"?', "Quel mot veut dire « aujourd'hui » ?", 'Ɛnnɛ', ['Ɛnnɛ', 'Ɔkyena', 'Nnɛra', 'Anadwo'])),
    (18, act(None, 'Sɔre! Yɛnkɔ.', 'stand', 'ugo', ['sit', 'come', 'kola'],
             '"Sɔre" = stand up, "yɛnkɔ" = let us go.', "« Sɔre » = lève-toi, « yɛnkɔ » = allons-y.")),
])

B5 = revision('tw-s1b5-', [B1, B2, B3, B4])

B6 = day('tw-s1b6-', [
    (1, m(None, 'Morning. Kwabena asks "Wodaa yie?" What do you answer?', 'Le matin. Kwabena demande « Wodaa yie ? » Que réponds-tu ?', 'Aane, medaa yie',
          ['Aane, medaa yie', 'Da yie', 'Maadwo', 'Kafra'], talk=talk('ugo', 'Wodaa yie?', True, 'Ɛyɛ!'))),
    (4, room(None, 'Ahyɛmu. Dum kanea no.', 'lamp', 'open', 'on', 'It is daylight: put out the lamp.', "Il fait jour : éteins la lampe.")),
    (7, act(None, 'Me ba, mepa wo kyɛw, fa nsuo bra.', 'water', 'elder', ['sit', 'come', 'kola'], 'The elder asks for water.', "L'ancien demande de l'eau.")),
    (10, when(None, '1 pm: Ama comes by.', '13 h : Ama passe.', 'Maaha', talk=talk('woman', 'Maaha!', True))),
    (13, when(None, '7 pm: Nana Owusu walks past.', '19 h : Nana Owusu passe.', 'Maadwo')),
    (16, room(None, 'Ɛyɛ sum. Sɔ kanea no.', 'lamp', 'closed', 'off', 'It is dark: light the lamp.', "Il fait sombre : allume la lampe.")),
    (19, m(None, 'Night. Ama says "Da yie!" What do you answer?', 'La nuit. Ama dit « Da yie ! » Que réponds-tu ?', 'Wo nso',
           ['Wo nso', 'Maakye', 'Maaha', 'Kafra'], talk=talk('woman', 'Da yie!', True))),
], [B1, B2, B3, B4])

B7 = boss('tw-s1b7-',
          m(None, 'The greetings test. Nana Owusu says "Maakye!" What is the best answer?', "L'épreuve des salutations. Nana Owusu dit « Maakye ! » Quelle est la meilleure réponse ?",
            'Yaa nana', ['Yaa nana', 'Yaa nua', 'Da yie', 'Daabi'], talk=talk('elder', 'Maakye!', True, 'Ɛyɛ!'),
            ex='He is an elder, so "Yaa nana". "Yaa nua" is for someone your age.', exf="C'est un ancien, donc « Yaa nana ». « Yaa nua » est pour quelqu'un de ton âge."),
          m(None, 'The elder nods: "Wonim nkyia no!" What does he say?', "L'ancien hoche la tête : « Wonim nkyia no ! » Que dit-il ?", 'You know the greetings!',
            ['You know the greetings!', 'You are late!', 'Go to school!', 'Bring water!'],
            ['Tu connais les salutations !', 'Tu es en retard !', "Va à l'école !", "Apporte de l'eau !"],
            ex='"Wonim" = you know, "nkyia" = greetings.', exf="« Wonim » = tu connais, « nkyia » = salutations.",
            talk=talk('elder', 'Wonim nkyia no!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('tw-s1b-1', 'Anɔpa: the morning', 'Anɔpa : le matin', B1),
      ('tw-s1b-2', 'Maaha: the afternoon', "Maaha : l'après-midi", B2),
      ('tw-s1b-3', 'Maadwo, Da yie: evening and night', 'Maadwo, Da yie : le soir et la nuit', B3),
      ('tw-s1b-4', 'Ɛnnɛ, ɔkyena, nnɛra: today, tomorrow, yesterday', "Ɛnnɛ, ɔkyena, nnɛra : aujourd'hui, demain, hier", B4),
      ('tw-s1b-5', 'Revision: the day chest', 'Révision : le coffre de la journée', B5),
      ('tw-s1b-6', 'Da mu nyinaa: a day of greetings', 'Da mu nyinaa : une journée de salutations', B6),
      ('tw-s1b-7', 'The greetings test', "L'épreuve des salutations", B7)]

# ══ Section 3: respect ══════════════════════════════════════════════════════════════════════════════════════════
A = 'tw-s1c1-'
C1 = topic(A, [
    ('Agya', 'Father, sir', 'Père, monsieur', '"Agya" = father; also how you call an older man.', "« Agya » = père ; aussi pour appeler un homme plus âgé."),
    ('Ɛna', 'Mother, madam', 'Mère, madame', '"Ɛna" = mother; also how you call an older woman (or Maame).', "« Ɛna » = mère ; aussi pour une femme plus âgée (ou Maame)."),
    ('Nana', 'Grandparent, chief', 'Grand-parent, chef', '"Nana" = grandparent, and the title of a chief.', "« Nana » = grand-parent, et le titre d'un chef."),
    ('Yaa agya', 'Reply to an older man', 'Réponse à un homme âgé', None, None),
    ('Yaa ɛna', 'Reply to an older woman', 'Réponse à une femme âgée', None, None),
    ('Yaa nana', 'Reply to an elder', 'Réponse à un ancien', None, None),
    ('Me ba', 'My child', 'Mon enfant', None, None),
], [
    (1, m(None, 'An older woman greets you: "Maakye!" What do you answer?', 'Une femme plus âgée te salue : « Maakye ! » Que réponds-tu ?', 'Yaa ɛna',
          ['Yaa ɛna', 'Yaa nua', 'Yaa agya', 'Medaase'],
          ex='The answer names who greeted you: an older woman = "Yaa ɛna".', exf="La réponse nomme qui t'a salué : une femme plus âgée = « Yaa ɛna »."),
     ),
    (4, m(None, 'Kwabena\'s father greets you: "Maaha!" What do you answer?', 'Le père de Kwabena te salue : « Maaha ! » Que réponds-tu ?', 'Yaa agya',
          ['Yaa agya', 'Yaa ɛna', 'Yaa nua', 'Da yie'])),
    (8, m(None, 'Nana Owusu greets you. What do you answer?', 'Nana Owusu te salue. Que réponds-tu ?', 'Yaa nana',
          ['Yaa nana', 'Yaa nua', 'Wo nso', 'Kafra'], talk=talk('elder', 'Maadwo, me ba!', True, 'Ɛyɛ!'))),
    (12, m(None, 'Why do people call a chief "Nana"?', 'Pourquoi appelle-t-on un chef « Nana » ?', 'Nana is the respect title of chiefs and grandparents',
           ['Nana is the respect title of chiefs and grandparents', 'It is his first name', 'It means "go away"', 'It is a joke'],
           ['Nana est le titre de respect des chefs et des grands-parents', "C'est son prénom", 'Ça veut dire « va-t-en »', "C'est une blague"])),
    (16, act(None, 'Me ba, bra ha.', 'come', 'elder', ['sit', 'stand', 'water'], '"Me ba" = my child: elders call young people this. "Bra ha" = come here.',
             "« Me ba » = mon enfant : les anciens appellent ainsi les jeunes. « Bra ha » = viens ici.")),
])

A = 'tw-s1c2-'
C2 = topic(A, [
    ('Mema wo akye', 'Good morning (polite)', 'Bonjour (poli)', '"Mema wo akye" = I give you the morning: a polite good morning.', "« Mema wo akye » = je te donne le matin : un bonjour poli."),
    ('Mema mo akye', 'Good morning, everyone', 'Bonjour à tous', '"Mo" = you all.', "« Mo » = vous (plusieurs)."),
    ('Mo ho te sɛn?', 'How are you all?', 'Comment allez-vous ?', None, None),
    ('Yɛn ho yɛ', 'We are fine', 'Nous allons bien', None, None),
    ('Nifa', 'Right', 'Droite', None, None),
    ('Nsa', 'Hand', 'Main', None, None),
], [
    (1, m(None, 'You walk up to a group of elders. Whom do you greet first?', "Tu arrives devant un groupe d'anciens. Qui salues-tu en premier ?", 'The person on the right, then along to the left',
          ['The person on the right, then along to the left', 'The youngest first', 'Only the chief', 'Nobody'],
          ['La personne de droite, puis vers la gauche', "Le plus jeune d'abord", 'Seulement le chef', 'Personne'],
          ex='Akan greet a group from right to left, shaking hands with the right hand.', exf="Les Akan saluent un groupe de droite à gauche, en serrant la main droite.")),
    (5, m(None, 'Which hand do you shake with?', 'Avec quelle main serres-tu la main ?', 'The right hand', ['The right hand', 'The left hand', 'Both feet', 'Any hand'],
          ['La main droite', 'La main gauche', 'Les deux pieds', "N'importe quelle main"],
          ex='"Nsa nifa" = the right hand. Never greet, give or eat with the left.', exf="« Nsa nifa » = la main droite. Jamais la gauche pour saluer, donner ou manger.")),
    (9, m(None, 'Nana asks the group "Mo ho te sɛn?" What do you all answer?', 'Nana demande au groupe « Mo ho te sɛn ? » Que répondez-vous tous ?', 'Yɛn ho yɛ',
          ['Yɛn ho yɛ', 'Me ho yɛ', 'Da yie', 'Yaa nua'], talk=talk('elder', 'Mo ho te sɛn?', True, 'Ɛyɛ!'))),
    (13, ty(None, 'Greet a room of people in the morning.', 'Salue une pièce pleine de monde le matin.', 'Mema mo akye')),
    (17, act(None, 'Mema wo akye, me ba. Tena ase.', 'sit', 'elder', ['stand', 'come', 'water'], 'A polite morning greeting, then "Tena ase" = sit down.',
             "Un bonjour poli, puis « Tena ase » = assieds-toi.")),
])

A = 'tw-s1c3-'
C3 = topic(A, [
    ('Nante yie', 'Walk well, goodbye', 'Marche bien, au revoir', '"Nante" = walk, "yie" = well.', "« Nante » = marche, « yie » = bien."),
    ('Mekɔ', 'I am going', "Je m'en vais", None, None),
    ('Yɛbɛhyia bio', 'We will meet again', 'Nous nous reverrons', None, None),
    ('Bio', 'Again', 'Encore', None, None),
    ('Kɔ na bra', 'Go and come back', 'Va et reviens', '"Kɔ na bra" = go and come back: a warm goodbye.', "« Kɔ na bra » = va et reviens : un au revoir chaleureux."),
    ('Akwaaba', 'Welcome', 'Bienvenue', None, None),
], [
    (2, m(None, 'Ama says "Mekɔ." What is happening?', 'Ama dit « Mekɔ. » Que se passe-t-il ?', 'She is leaving',
          ['She is leaving', 'She is arriving', 'She is eating', 'She is sleeping'], ['Elle part', 'Elle arrive', 'Elle mange', 'Elle dort'],
          talk=talk('woman', 'Mekɔ.', True, 'Nante yie!'))),
    (6, m(None, 'Ama is going. What do you say?', "Ama s'en va. Que dis-tu ?", 'Nante yie', ['Nante yie', 'Akwaaba', 'Maakye', 'Wo ho te sɛn'])),
    (10, m(None, 'Kwabena comes back from Kumasi. What do you say?', 'Kwabena revient de Kumasi. Que dis-tu ?', 'Akwaaba',
           ['Akwaaba', 'Nante yie', 'Da yie', 'Kafra'], talk=talk('ugo', 'Mesan aba!', True, 'Akwaaba!'),
           ex='"Akwaaba" = welcome. "Mesan aba" = I am back.', exf="« Akwaaba » = bienvenue. « Mesan aba » = je suis revenu.")),
    (14, m(None, 'Nana says "Kɔ na bra." What does he mean?', 'Nana dit « Kɔ na bra. » Que veut-il dire ?', 'Go and come back',
           ['Go and come back', 'Never come back', 'Sit down', 'Bring water'], ['Va et reviens', 'Ne reviens jamais', 'Assieds-toi', "Apporte de l'eau"],
           talk=talk('elder', 'Kɔ na bra, me ba.', True))),
    (18, ty(None, 'Tell your friend you will meet again.', 'Dis à ton ami que vous vous reverrez.', 'Yɛbɛhyia bio')),
])

A = 'tw-s1c4-'
C4 = topic(A, [
    ('Kafra', 'Sorry, excuse me', 'Pardon, excuse-moi', None, None),
    ('Due', 'Sorry (for your pain)', 'Désolé (pour ta peine)', '"Due" = sorry when someone is hurt or sad.', "« Due » = désolé quand quelqu'un a mal ou est triste."),
    ('Benkum', 'Left', 'Gauche', None, None),
    ('Mede benkum', 'Excuse my left hand', 'Pardon pour la main gauche', '"Mede benkum" = I use the left: say it when you must use your left hand.',
     "« Mede benkum » = j'utilise la gauche : dis-le quand tu dois utiliser la main gauche."),
    ('Gye', 'Take, receive', 'Prends, reçois', None, None),
    ('Ma me', 'Give me', 'Donne-moi', None, None),
], [
    (1, m(None, 'Kwabena falls and hurts his knee. What do you say?', 'Kwabena tombe et se fait mal au genou. Que dis-tu ?', 'Due',
          ['Due', 'Kafra', 'Medaase', 'Akwaaba'], ex='"Due" = sorry, I feel for you. "Kafra" is for your own mistake.',
          exf="« Due » = désolé, je compatis. « Kafra » est pour ta propre erreur.", talk=talk('ugo', 'Aaa!', False, 'Due!'))),
    (5, m(None, 'You step on Ama\'s foot. What do you say?', 'Tu marches sur le pied d\'Ama. Que dis-tu ?', 'Kafra',
          ['Kafra', 'Due', 'Nante yie', 'Maaha'])),
    (9, m(None, 'Your right hand is full and you must give Nana something with the left. What do you say?', 'Ta main droite est pleine et tu dois donner quelque chose à Nana de la gauche. Que dis-tu ?',
          'Mede benkum', ['Mede benkum', 'Medaase', 'Mabrɛ', 'Yɛnkɔ'])),
    (13, act(None, 'Gye nsuo no, me ba.', 'water', 'elder', ['sit', 'stand', 'come'], '"Gye" = take: the elder hands you water. Take it with the right hand.',
             "« Gye » = prends : l'ancien te tend de l'eau. Prends-la de la main droite.")),
    (17, m(None, 'Nana hands you a cup. How do you take it?', 'Nana te tend une tasse. Comment la prends-tu ?', 'With the right hand and say Medaase',
           ['With the right hand and say Medaase', 'With the left hand', 'Without a word', 'You throw it'],
           ['De la main droite en disant Medaase', 'De la main gauche', 'Sans un mot', 'Tu la lances'])),
])

C5 = revision('tw-s1c5-', [C1, C2, C3, C4])

C6 = day('tw-s1c6-', [
    (1, m(None, 'You arrive at Nana Owusu\'s house in the morning. What do you say?', 'Tu arrives chez Nana Owusu le matin. Que dis-tu ?', 'Mema wo akye, Nana',
          ['Mema wo akye, Nana', 'Da yie, Nana', 'Nante yie, Nana', 'Kafra, Nana'], talk=talk('elder', 'Akwaaba, me ba!', True))),
    (4, act(None, 'Tena ase, me ba.', 'sit', 'elder', ['stand', 'come', 'water'], '"Tena ase" = sit down.', "« Tena ase » = assieds-toi.")),
    (7, m(None, 'An older woman comes in: "Maakye!" What do you answer?', 'Une femme âgée entre : « Maakye ! » Que réponds-tu ?', 'Yaa ɛna',
          ['Yaa ɛna', 'Yaa agya', 'Yaa nua', 'Due'])),
    (10, act(None, 'Mepa wo kyɛw, fa nsuo bra.', 'water', 'elder', ['sit', 'come', 'kola'], 'Bring the elder water, with the right hand.', "Apporte de l'eau à l'ancien, de la main droite.")),
    (13, m(None, 'Nana tells you his leg hurts. What do you say?', 'Nana te dit que sa jambe lui fait mal. Que dis-tu ?', 'Due, Nana',
           ['Due, Nana', 'Kafra, Nana', 'Akwaaba, Nana', 'Yɛnkɔ, Nana'])),
    (16, act(None, 'Sɔre, me ba.', 'stand', 'elder', ['sit', 'come', 'kola'], '"Sɔre" = stand up: it is time to go.', "« Sɔre » = lève-toi : il est l'heure de partir.")),
    (19, m(None, 'You leave. Nana says "Nante yie." What do you answer?', 'Tu pars. Nana dit « Nante yie. » Que réponds-tu ?', 'Medaase, Nana',
           ['Medaase, Nana', 'Akwaaba, Nana', 'Kafra, Nana', 'Maakye, Nana'])),
], [C1, C2, C3, C4])

C7 = boss('tw-s1c7-',
          m(None, "The elder's respect test. He offers you a plate of food. What do you do?", "L'épreuve du respect. L'ancien t'offre une assiette. Que fais-tu ?",
            'Take it with the right hand and say Medaase', ['Take it with the right hand and say Medaase', 'Take it with the left hand, saying nothing', 'Say Nante yie and leave', 'Say Daabi'],
            ['La prendre de la main droite et dire Medaase', 'La prendre de la main gauche sans rien dire', 'Dire Nante yie et partir', 'Dire Daabi'],
            talk=talk('elder', 'Gye, me ba.', True, 'Medaase, Nana!')),
          m(None, 'The elder smiles: "Wobu nnipa!" What does it mean?', "L'ancien sourit : « Wobu nnipa ! » Qu'est-ce que ça veut dire ?", 'You respect people',
            ['You respect people', 'You are late', 'You are a drummer', 'You are hungry'],
            ['Tu respectes les gens', 'Tu es en retard', 'Tu es tambourineur', 'Tu as faim'],
            ex='"Bu" = respect, "nnipa" = people. A good person: that is you now!',
            exf="« Bu » = respecter, « nnipa » = les gens. Une personne de bien : c'est toi maintenant !",
            talk=talk('elder', 'Wobu nnipa, me ba!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('tw-s1c-1', 'Agya, Ɛna, Nana: who greeted you?', "Agya, Ɛna, Nana : qui t'a salué ?", C1),
      ('tw-s1c-2', 'Mema mo akye: greeting a group, right hand', 'Mema mo akye : saluer un groupe, main droite', C2),
      ('tw-s1c-3', 'Nante yie, Akwaaba: goodbye and welcome', 'Nante yie, Akwaaba : au revoir et bienvenue', C3),
      ('tw-s1c-4', 'Kafra, Due: sorry, and the left hand', 'Kafra, Due : pardon, et la main gauche', C4),
      ('tw-s1c-5', 'Revision: the respect chest', 'Révision : le coffre du respect', C5),
      ('tw-s1c-6', 'A visit to Nana Owusu', 'Une visite chez Nana Owusu', C6),
      ('tw-s1c-7', "Nana's respect test", "L'épreuve du respect de Nana", C7)]

if __name__ == '__main__':
    tk.write(START, END, 1, {1: S1, 2: S2, 3: S3})
