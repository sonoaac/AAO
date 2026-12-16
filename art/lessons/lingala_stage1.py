"""Lingala stage 1, Balabala (the street of a Kinshasa quarter): 3 sections x 7 lessons (12/14, notes/lingala-plan.md).
Mirrors IGBO stage 1 lesson for lesson (user 12/14: "everything is to be similar to igbo"):
  1 Greetings & introductions   2 Greetings through the day   3 Formal and everyday (elders, groups, the family)
Re-run:  python art/lessons/lingala_stage1.py      (sources: art/LINGALA_RESEARCH.md; every line needs native review)
"Mbote" = hello at any time of day; Boni? / Ozali malamu? = how are you; Nazali malamu = I am fine. "Na-" = I,
"o-" = you, "to-" = we, "bo-" = you all; "te" at the END makes a sentence negative (Nayoki te = I do not understand)."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('lk', Path(__file__).resolve().parent / 'lingala_kit.py')
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
m, ty, talk, when, room, road, ball, act = lk.m, lk.ty, lk.talk, lk.when, lk.room, lk.road, lk.ball, lk.act
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
START, END = '  // >>> stage-1 (art/lessons/lingala_stage1.py)', '  // <<< stage-1'
TIMES_EN = ['Good morning', 'Good afternoon', 'Good evening', 'Good night']
TIMES_FR = ['Bonjour (le matin)', "Bon après-midi", 'Bonsoir', 'Bonne nuit']

# ══ Section 1: greetings & introductions (Igbo: Ndewo! / Adaeze's room / sounds / the way / revision / a day / test) ══
A = 'ln-l1-'
L1 = topic(A, [
    ('Mbote', 'Hello', 'Bonjour', '"Mbote" = hello, at any time of day. The answer is "Mbote!" too.', "« Mbote » = bonjour, à toute heure. On répond aussi « Mbote ! »"),
    ('Boni?', 'How are you?', 'Comment ça va ?', '"Boni?" = how? A short "how are you?".', "« Boni ? » = comment ? Un « ça va ? » court."),
    ('Ozali malamu?', 'Are you well?', 'Tu vas bien ?', '"O-zali" = you are, "malamu" = good, well.', "« O-zali » = tu es, « malamu » = bien."),
    ('Nazali malamu', 'I am fine', 'Je vais bien', '"Na-zali" = I am: na- = I.', "« Na-zali » = je suis : na- = je."),
    ('Kombo', 'Name', 'Nom', None, None),
    ('Kombo na yo nani?', 'What is your name?', "Comment tu t'appelles ?", '"Kombo na yo" = your name (name of you), "nani" = who.',
     "« Kombo na yo » = ton nom (le nom de toi), « nani » = qui."),
    ('Matondi', 'Thank you', 'Merci', '"Matondi" = thank you; "Matondi mingi" = thank you very much. You also hear "Matondo".',
     "« Matondi » = merci ; « Matondi mingi » = merci beaucoup. On entend aussi « Matondo »."),
], [
    (1, m(None, 'Kiese waves at you across the street. What is he saying?', "Kiese te fait signe de l'autre côté de la rue. Que dit-il ?", 'Hello',
          ['Hello', 'Goodbye', 'Thank you', 'Please'], ['Bonjour', 'Au revoir', 'Merci', "S'il te plaît"],
          ex='"Mbote!" = hello. You answer "Mbote!" back.', exf="« Mbote ! » = bonjour. Tu réponds « Mbote ! »",
          talk=talk('ugo', 'Mbote!', True, 'Mbote!'))),
    (4, m(None, 'Esengo asks you something. What does she want to know?', 'Esengo te demande quelque chose. Que veut-elle savoir ?',
          'How you are', ['How you are', 'Your name', 'Where you live', 'Your age'],
          ['Comment tu vas', 'Ton nom', 'Où tu habites', 'Ton âge'],
          ex='"Boni?" = how are you?', exf="« Boni ? » = comment vas-tu ?", talk=talk('woman', 'Mbote! Boni?', False, 'Nazali malamu!'))),
    (7, ty(None, 'Answer Esengo: tell her you are fine.', "Réponds à Esengo : dis-lui que tu vas bien.", 'Nazali malamu',
           '"Nazali malamu" = I am fine. You can add "Bongo yo?" = and you?', "« Nazali malamu » = je vais bien. Tu peux ajouter « Bongo yo ? » = et toi ?")),
    (10, m(None, 'What does Kiese ask you?', 'Que te demande Kiese ?', 'What is your name?',
           ['What is your name?', 'How are you?', 'Where are you going?', 'How old are you?'],
           ["Comment tu t'appelles ?", 'Comment ça va ?', 'Où vas-tu ?', 'Quel âge as-tu ?'],
           talk=talk('ugo', 'Kombo na yo nani?'))),
    (11, ty(None, 'Answer Kiese with YOUR name: "Kombo na ngai …"', "Réponds à Kiese avec TON prénom : « Kombo na ngai … »",
            'Kombo na ngai …', 'Kombo na ngai … = My name is … (kombo = name, na ngai = of me, my)',
            "Kombo na ngai … = Je m'appelle … (kombo = nom, na ngai = de moi, mon)",
            acceptPrefix='Kombo na ngai', talk=talk('ugo', 'Kombo na yo nani?', False, 'Mbote, {name}!'))),
    (14, m(None, 'What is Esengo telling you?', 'Que te dit Esengo ?', 'Her name', ['Her name', 'Her age', 'Her town', 'Her job'],
           ['Son prénom', 'Son âge', 'Sa ville', 'Son métier'], ex='"Kombo na ngai Esengo" = my name is Esengo. (Esengo = joy.)',
           exf="« Kombo na ngai Esengo » = je m'appelle Esengo. (Esengo = la joie.)", talk=talk('woman', 'Kombo na ngai Esengo.'))),
    (17, m(None, 'In "kombo na ngai", which word means "me, my"?', 'Dans « kombo na ngai », quel mot veut dire « moi, mon » ?', 'ngai',
           ['ngai', 'kombo', 'yo', 'nani'],
           ex='"Na ngai" = of me, my; "na yo" = your. In Lingala "my" comes AFTER the thing: kombo na ngai = my name (like Igbo aha m).',
           exf="« Na ngai » = de moi, mon ; « na yo » = ton. En lingala, « mon » vient APRÈS la chose : kombo na ngai = mon nom.")),
    (20, m(None, 'Esengo gives you an orange. What do you say?', 'Esengo te donne une orange. Que dis-tu ?', 'Matondi',
           ['Matondi', 'Mbote', 'Nazali malamu', 'Boni'], talk=talk('woman', 'Zwa!', False, 'Matondi!'))),
])

A = 'ln-l2-'
L2 = topic(A, [
    ('Ekuke', 'Door', 'Porte', None, None),
    ('Mwinda', 'Lamp, light', 'Lampe, lumière', None, None),
    ('Ndako', 'House, room', 'Maison, chambre', None, None),
    ('Fungola', 'Open', 'Ouvre', None, None),
    ('Kanga ekuke', 'Close the door', 'Ferme la porte', '"Kanga" = close, shut; "ekuke" = door.', "« Kanga » = ferme ; « ekuke » = porte."),
    ('Pelisa', 'Light (a lamp, a fire)', 'Allume', None, None),
    ('Boma mwinda', 'Put out the light', 'Éteins la lumière', '"Boma" = kill: in Lingala you "kill" the light.', "« Boma » = tuer : en lingala on « tue » la lumière."),
    ('Palado', 'Please', "S'il te plaît", '"Palado" = please, excuse me (from French "pardon").', "« Palado » = s'il te plaît, pardon (du français « pardon »)."),
], [
    (2, room(None, 'Palado, kanga ekuke.', 'door', 'open', 'on', '"Palado, kanga ekuke" = please, close the door.',
             "« Palado, kanga ekuke » = ferme la porte, s'il te plaît.")),
    (6, room(None, 'Boma mwinda.', 'lamp', 'closed', 'on', '"Boma mwinda" = put out the lamp.', "« Boma mwinda » = éteins la lampe.")),
    (10, room(None, 'Palado, fungola ekuke.', 'door', 'closed', 'off', '"Fungola ekuke" = open the door.', "« Fungola ekuke » = ouvre la porte.")),
    (14, room(None, 'Pelisa mwinda.', 'lamp', 'open', 'off', '"Pelisa mwinda" = light the lamp.', "« Pelisa mwinda » = allume la lampe.")),
    (17, room(None, 'Kanga ekuke.', 'door', 'open', 'off', 'The plain command: "Kanga ekuke!" = close the door! "Palado" makes it polite.',
              "L'ordre simple : « Kanga ekuke ! » = ferme la porte ! « Palado » le rend poli.")),
    (19, m(None, 'Esengo says "Matondi!" after you help her. What do you answer?', "Esengo dit « Matondi ! » après ton aide. Que réponds-tu ?",
           'Likambo te', ['Likambo te', 'Mbote', 'Boni', 'Boma mwinda'],
           ex='"Likambo te" = no problem (likambo = matter, te = not): a friendly answer to thank you.',
           exf="« Likambo te » = pas de problème : une réponse amicale à merci.",
           talk=talk('woman', 'Matondi!', False, 'Likambo te!'))),
])

A = 'ln-l3-'
L3 = topic(A, [
    ('Malamu', 'Good, well', 'Bien', 'Almost every Lingala word ends in a vowel: ma-la-mu.', "Presque chaque mot lingala finit par une voyelle : ma-la-mu."),
    ('Mai', 'Water', 'Eau', None, None),
    ('Nzala', 'Hunger', 'Faim', '"nz" is one sound at the start: n-ZA-la.', "« nz » est un seul son : n-ZA-la."),
    ('Telema', 'Stand up', 'Lève-toi', None, None),
    ('Nayoki', 'I understand', 'Je comprends', '"Na-yoki" = I hear, I understand.', "« Na-yoki » = j'entends, je comprends."),
    ('Nayoki te', 'I do not understand', 'Je ne comprends pas', '"te" at the END makes it NOT.', "« te » à la FIN rend la phrase négative."),
    ('Loba lisusu', 'Say it again', 'Répète', '"Loba" = speak, say; "lisusu" = again.', "« Loba » = parle, dis ; « lisusu » = encore."),
    ('Malembe', 'Slowly, gently', 'Doucement', None, None),
], [
    (1, m(None, 'How is "mb" said, as in "Mbote"?', 'Comment se dit « mb », comme dans « Mbote » ?', 'As one sound, lips closed first',
          ['As one sound, lips closed first', 'As "em" then "bee"', 'The m is silent', 'Like "w"'],
          ['Un seul son, lèvres fermées', '« em » puis « bé »', 'Le m est muet', 'Comme « w »'],
          ex='mb, nd, ng, nz, nk are single sounds that start with a hum: m-BO-teh, n-ZA-la.',
          exf="mb, nd, ng, nz, nk sont des sons uniques qui commencent par un bourdonnement : m-BO-té.")),
    (5, m(None, 'Lingala has tones. What does that mean?', 'Le lingala a des tons. Que veut dire cela ?', 'The pitch of a syllable can change the word',
          ['The pitch of a syllable can change the word', 'Every word is shouted', 'Words are sung', 'Nothing'],
          ["La hauteur d'une syllabe peut changer le mot", 'Chaque mot est crié', 'Les mots sont chantés', 'Rien'],
          ex='High and low pitch matter (moto = person, head or fire!), but everyday spelling does not mark them: listen and copy.',
          exf="La voix haute ou basse compte (moto = personne, tête ou feu !), mais l'écriture ne la marque pas : écoute et imite.")),
    (8, m(None, 'How do you make a Lingala sentence negative?', 'Comment rend-on une phrase lingala négative ?', 'Put te at the end',
          ['Put te at the end', 'Put te at the start', 'Say it louder', 'Change nothing'],
          ['Mettre te à la fin', 'Mettre te au début', 'Le dire plus fort', 'Ne rien changer'],
          ex='"Nayoki" = I understand, "Nayoki te" = I do not understand.', exf="« Nayoki » = je comprends, « Nayoki te » = je ne comprends pas.")),
    (11, m(None, 'In "Nazali", what does "na" at the start mean?', 'Dans « Nazali », que veut dire « na » au début ?', 'I',
           ['I', 'You', 'We', 'They'], ['Je', 'Tu', 'Nous', 'Ils'],
           ex='"Na-" = I: nazali = I am, nayoki = I understand. "O-" = you: ozali = you are.',
           exf="« Na- » = je : nazali = je suis, nayoki = je comprends. « O- » = tu : ozali = tu es.")),
    (14, m(None, 'Which word means "stand up"?', 'Quel mot veut dire « lève-toi » ?', 'Telema', ['Telema', 'Fungola', 'Kanga', 'Pelisa'])),
    (17, m(None, 'Esengo speaks too fast. What do you say?', 'Esengo parle trop vite. Que dis-tu ?', 'Palado, loba lisusu',
           ['Palado, loba lisusu', 'Nayoki', 'Mbote', 'Matondi'],
           ex='"Palado, loba lisusu" = please say it again. Add "malembe" = slowly.', exf="« Palado, loba lisusu » = répète, s'il te plaît. Ajoute « malembe » = doucement.",
           talk=talk('woman', 'Mbote! Boni? Kombo na yo nani?', False))),
    (20, m(None, 'Kiese explains, and now you understand. What do you say?', 'Kiese explique, et maintenant tu comprends. Que dis-tu ?', 'Nayoki',
           ['Nayoki', 'Nayoki te', 'Loba lisusu', 'Mbote'])),
])

A = 'ln-l4-'
L4 = topic(A, [
    ('Zando', 'Market', 'Marché', None, None),
    ('Eteyelo', 'School', 'École', None, None),
    ('Loboko ya mobali', 'Right (hand)', 'Droite', '"Loboko ya mobali" = the right, literally "the man\'s hand".', "« Loboko ya mobali » = la droite, mot à mot « la main de l'homme »."),
    ('Loboko ya mwasi', 'Left (hand)', 'Gauche', '"Loboko ya mwasi" = the left, literally "the woman\'s hand".', "« Loboko ya mwasi » = la gauche, mot à mot « la main de la femme »."),
    ('Kende sembo', 'Go straight', 'Va tout droit', '"Kende" = go, "sembo" = straight.', "« Kende » = va, « sembo » = droit."),
    ('Kiti', 'Chair', 'Chaise', None, None),
    ('Sanduku', 'Box, chest', 'Coffre', None, None),
], [
    (1, m(None, 'Kiese is lost. What is he asking?', 'Kiese est perdu. Que demande-t-il ?', 'Where is the market?',
          ['Where is the market?', 'Where is the school?', 'What is your name?', 'How are you?'],
          ['Où est le marché ?', "Où est l'école ?", "Comment tu t'appelles ?", 'Comment ça va ?'],
          ex='"Zando ezali wapi?" = where is the market? (ezali = it is, wapi = where)', exf="« Zando ezali wapi ? » = où est le marché ? (ezali = il est, wapi = où)",
          talk=talk('ugo', 'Zando ezali wapi?'))),
    (3, road(None, 'Kende sembo!', 'straight', '"Kende sembo" = go straight: the market is ahead.', "« Kende sembo » = va tout droit : le marché est devant.")),
    (6, road(None, 'Kende na loboko ya mobali!', 'right', '"Loboko ya mobali" = the right: the school.', "« Loboko ya mobali » = à droite : l'école.")),
    (9, road(None, 'Kende na loboko ya mwasi!', 'left', '"Loboko ya mwasi" = the left: home.', "« Loboko ya mwasi » = à gauche : la maison.")),
    (12, road(None, 'Zonga sima!', 'back', '"Zonga sima" = go back (zonga = return, sima = behind).', "« Zonga sima » = fais demi-tour (zonga = revenir, sima = derrière).")),
    (15, ball(None, 'Tia ndembo likolo ya kiti!', 'elu', '"Likolo ya" = on top of: on the chair. (ndembo = ball)', "« Likolo ya » = sur : sur la chaise. (ndembo = ballon)")),
    (17, ball(None, 'Tia ndembo na nse ya kiti!', 'okpuru', '"Na nse ya" = under.', "« Na nse ya » = sous.")),
    (19, ball(None, 'Tia ndembo na kati ya sanduku!', 'ime', '"Na kati ya" = in, inside: in the box.', "« Na kati ya » = dans : dans le coffre.")),
    (20, ball(None, 'Tia ndembo pembeni ya kiti!', 'akuku', '"Pembeni ya" = beside.', "« Pembeni ya » = à côté de.")),
])

L5 = revision('ln-l5-', [L1, L2, L3, L4])

L6 = day('ln-l6-', [
    (1, m(None, '7 in the morning. Kiese greets you. What does he say?', '7 h du matin. Kiese te salue. Que dit-il ?', 'Good morning',
          TIMES_EN, TIMES_FR,
          ex='"Ntongo malamu" = good morning (ntongo = morning). "Mbote" works all day too.',
          exf="« Ntongo malamu » = bonjour le matin (ntongo = matin). « Mbote » marche toute la journée aussi.",
          talk=talk('ugo', 'Ntongo malamu!', True, 'Ntongo malamu!'))),
    (3, ty(None, 'Ask Kiese if he woke up well.', 'Demande à Kiese s\'il s\'est bien réveillé.', 'Olamuki malamu?',
           '"Olamuki malamu?" = did you wake up well? (o- = you, lamuka = wake up)', "« Olamuki malamu ? » = tu t'es bien réveillé ?")),
    (5, m(None, '1 pm. Esengo is back from the market. What does she say?', '13 h. Esengo revient du marché. Que dit-elle ?', 'Good afternoon', TIMES_EN, TIMES_FR,
          ex='"Moi malamu" = good afternoon (moi = the sun, midday).', exf="« Moi malamu » = bon après-midi (moi = le soleil, midi).",
          talk=talk('woman', 'Moi malamu!', True, 'Moi malamu!'))),
    (7, m(None, 'You bump into Kiese at the tap. What do you say?', 'Tu bouscules Kiese au robinet. Que dis-tu ?', 'Limbisa ngai',
          ['Limbisa ngai', 'Matondi', 'Mbote', 'Iyo'],
          ex='"Limbisa ngai" = forgive me, sorry.', exf="« Limbisa ngai » = pardonne-moi, pardon.")),
    (9, m(None, 'Esengo is thirsty. What does she ask?', 'Esengo a soif. Que demande-t-elle ?', 'Please give me water',
          ['Please give me water', 'Where is the water?', 'Thank you for the water', 'I am going home'],
          ["S'il te plaît, donne-moi de l'eau", "Où est l'eau ?", "Merci pour l'eau", 'Je rentre à la maison'],
          ex='"Palado, pesa ngai mai": pesa ngai = give me, mai = water.', exf="« Palado, pesa ngai mai » : pesa ngai = donne-moi, mai = eau.",
          talk=talk('woman', 'Palado, pesa ngai mai.', False, 'Matondi!'))),
    (11, ty(None, 'Esengo shares her peanuts with you. Type thank you.', "Esengo partage ses arachides avec toi. Écris merci.",
            'Matondi', '"Matondi" = thank you; "Matondi mingi" = thank you very much.', "« Matondi » = merci ; « Matondi mingi » = merci beaucoup.")),
    (13, m(None, '6 pm. Koko Ndombe, the elder, greets you. What does he say?', "18 h. Koko Ndombe, l'ancien, te salue. Que dit-il ?",
           'Good evening, my child', ['Good evening, my child', 'Good night, my friend', 'Thank you, my father', 'Welcome to my house'],
           ['Bonsoir, mon enfant', 'Bonne nuit, mon ami', 'Merci, mon père', 'Bienvenue chez moi'],
           ex='"Mpokwa malamu, mwana na ngai" = good evening, my child. You answer "Mpokwa malamu, Koko!"',
           exf="« Mpokwa malamu, mwana na ngai » = bonsoir, mon enfant. Tu réponds « Mpokwa malamu, Koko ! »",
           talk=talk('elder', 'Mpokwa malamu, mwana na ngai.', True, 'Mpokwa malamu, Koko!'))),
    (15, when(None, 'Kiese is going to bed. What do you wish him?', 'Kiese va se coucher. Que lui souhaites-tu ?', 'Butu malamu',
              'Ntongo = morning, Moi = afternoon, Mpokwa = evening, Butu malamu = good night.',
              "Ntongo = le matin, Moi = l'après-midi, Mpokwa = le soir, Butu malamu = bonne nuit.")),
    (18, m(None, '9 pm. Esengo goes home to sleep. What does she say?', '21 h. Esengo rentre dormir. Que dit-elle ?', 'Good night', TIMES_EN, TIMES_FR,
           ex='"Butu malamu" = good night: butu = night, malamu = good.', exf="« Butu malamu » = bonne nuit : butu = nuit, malamu = bonne.",
           talk=talk('woman', 'Butu malamu!', True, 'Yo pe!'))),
    (20, m(None, 'Esengo says "Tokomonana lobi." What does it mean?', "Esengo dit « Tokomonana lobi. » Qu'est-ce que ça veut dire ?",
           'See you tomorrow', ['See you tomorrow', 'Good morning', 'Come here', 'Sit down'],
           ['À demain', 'Bonjour', 'Viens ici', 'Assieds-toi'], ex='"Tokomonana" = we will see each other, "lobi" = tomorrow.',
           exf="« Tokomonana » = nous nous verrons, « lobi » = demain.", talk=talk('woman', 'Tokomonana lobi!', True, 'Iyo!'))),
], [L1, L2, L4])

L7 = boss('ln-l7-',
          ty(None, 'The elder tests you. Tell him YOUR name: "Kombo na ngai …"', "L'ancien te met à l'épreuve. Dis-lui TON prénom : « Kombo na ngai … »",
             'Kombo na ngai …', 'Kombo na ngai … = My name is …', "Kombo na ngai … = Je m'appelle …",
             acceptPrefix='Kombo na ngai', talk=talk('elder', 'Mbote, mwana na ngai! Kombo na yo nani?', True, 'Malamu mingi, {name}!')),
          m(None, 'The elder is happy with you. What does "Osali malamu" mean?', "L'ancien est content. Que veut dire « Osali malamu » ?",
            'You did well', ['You did well', 'Go home', 'Sit down', 'Come back tomorrow'],
            ['Tu as bien fait', 'Rentre chez toi', 'Assieds-toi', 'Reviens demain'],
            ex='"Osali malamu" = you have done well (o- = you, sala = do). Now you are a child of the town: Mwana mboka!',
            exf="« Osali malamu » = tu as bien fait. Te voilà enfant de la ville : Mwana mboka !",
            talk=talk('elder', 'Osali malamu, mwana na ngai!', True)),
          [L1, L2, L3, L4], L6)

S1 = [('ln-lesson-1', 'Mbote! Meet Kiese and Esengo', 'Mbote ! Rencontre Kiese et Esengo', L1),
      ('ln-lesson-2', "In Esengo's room: open, close, light", "Dans la chambre d'Esengo : ouvrir, fermer, allumer", L2),
      ('ln-lesson-3', 'Mbote, nayoki: the sounds of Lingala', 'Mbote, nayoki : les sons du lingala', L3),
      ('ln-lesson-4', 'Zando ezali wapi? Finding the way', 'Zando ezali wapi ? Trouver le chemin', L4),
      ('ln-lesson-5', 'Revision: the greetings chest', 'Révision : le coffre des salutations', L5),
      ('ln-lesson-6', 'Ntongo malamu! A day in the quarter', 'Ntongo malamu ! Une journée dans le quartier', L6),
      ('ln-lesson-7', "Koko's test", "L'épreuve de Koko", L7)]

# ══ Section 2: greetings through the day (Igbo: morning / afternoon / evening + night / today-tomorrow-yesterday) ══
A = 'ln-s1b1-'
B1 = topic(A, [
    ('Ntongo', 'Morning', 'Le matin', None, None),
    ('Olamuki malamu?', 'Did you wake up well?', 'Tu t\'es bien réveillé ?', '"O-lamuki" = you woke up: a morning greeting.', "« O-lamuki » = tu t'es réveillé : une salutation du matin."),
    ('Nalamuki malamu', 'I woke up well', "Je me suis bien réveillé", None, None),
    ('Malamu mingi', 'Very good', 'Très bien', '"Mingi" = a lot, very.', "« Mingi » = beaucoup, très."),
    ('Te', 'No, not', 'Non, ne pas', None, None),
    ('Iyo', 'Yes', 'Oui', None, None),
], [
    (1, m(None, 'Dawn in the quarter. Kiese comes out of his house. What does he ask after Mbote?', "L'aube dans le quartier. Kiese sort de chez lui. Que demande-t-il après Mbote ?",
          'Did you wake up well?', ['Did you wake up well?', 'Are you hungry?', 'Where are you going?', 'Who are you?'],
          ["Tu t'es bien réveillé ?", 'Tu as faim ?', 'Où vas-tu ?', 'Qui es-tu ?'],
          talk=talk('ugo', 'Mbote! Olamuki malamu?', True, 'Iyo, nalamuki malamu!'))),
    (4, room(None, 'Moi ebimi. Boma mwinda.', 'lamp', 'closed', 'on', '"Moi ebimi" = the sun is out. Boma mwinda = put out the lamp.',
             "« Moi ebimi » = le soleil est levé. Boma mwinda = éteins la lampe.")),
    (7, room(None, 'Palado, fungola ekuke.', 'door', 'closed', 'off', 'Morning air: open the door.', "L'air du matin : ouvre la porte.")),
    (10, m(None, 'You did NOT wake up well. What can you answer?', "Tu ne t'es PAS bien réveillé. Que peux-tu répondre ?", 'Te, nalamuki malamu te',
           ['Te, nalamuki malamu te', 'Iyo, nalamuki malamu', 'Matondi', 'Butu malamu'],
           ex='"Te" = no, and "te" at the end = not: nalamuki malamu te = I did not wake up well.',
           exf="« Te » = non, et « te » à la fin = pas : nalamuki malamu te = je ne me suis pas bien réveillé.")),
    (13, act(None, 'Mbote, mwana na ngai. Fanda.', 'sit', 'elder', ['stand', 'come', 'water'],
             'The elder greets you and says "Fanda" = sit down.', "L'ancien te salue et dit « Fanda » = assieds-toi.")),
    (16, ty(None, 'Answer the elder: very good.', "Réponds à l'ancien : très bien.", 'Malamu mingi',
            talk=talk('elder', 'Lelo ozali boni?', False, 'Malamu!'))),
])

A = 'ln-s1b2-'
B2 = topic(A, [
    ('Moi malamu', 'Good afternoon', 'Bon après-midi', '"Moi" = the sun: good afternoon, from midday.', "« Moi » = le soleil : bon après-midi, à partir de midi."),
    ('Moi', 'Sun, midday', 'Soleil, midi', None, None),
    ('Ezali molunge', 'It is hot', 'Il fait chaud', '"Molunge" = heat.', "« Molunge » = la chaleur."),
    ('Yaka awa', 'Come here', 'Viens ici', '"Yaka" = come, "awa" = here.', "« Yaka » = viens, « awa » = ici."),
    ('Mema mai', 'Bring water', "Apporte de l'eau", '"Mema" = carry, bring.', "« Mema » = porte, apporte."),
    ('Pema', 'Rest', 'Repose-toi', None, None),
], [
    (1, m(None, 'Midday heat. Esengo comes in from the sun. What does she say?', 'La chaleur de midi. Esengo rentre du soleil. Que dit-elle ?',
          'Good afternoon! It is hot!', ['Good afternoon! It is hot!', 'Good morning! It is cold!', 'Good night! It is late!', 'Goodbye! It is raining!'],
          ['Bon après-midi ! Il fait chaud !', 'Bonjour ! Il fait froid !', 'Bonne nuit ! Il est tard !', 'Au revoir ! Il pleut !'],
          talk=talk('woman', 'Moi malamu! Ezali molunge!', True, 'Moi malamu!'))),
    (5, m(None, 'Koko is in the shade. Kiese says "Koko, pema." What does it mean?', "Koko est à l'ombre. Kiese dit « Koko, pema. » Qu'est-ce que ça veut dire ?",
          'Rest, grandfather', ['Rest, grandfather', 'Get up, grandfather', 'Eat, grandfather', 'Go home, grandfather'],
          ['Repose-toi, grand-père', 'Lève-toi, grand-père', 'Mange, grand-père', 'Rentre, grand-père'],
          ex='"Pema" = rest, breathe; "Koko" = grandparent, the respectful word for an old person.', exf="« Pema » = repose-toi ; « Koko » = grand-parent.")),
    (11, act(None, 'Yaka awa!', 'come', 'woman', ['sit', 'stand', 'basket'], '"Yaka awa" = come here.', "« Yaka awa » = viens ici.")),
    (14, act(None, 'Palado, mema mai.', 'water', 'woman', ['sit', 'come', 'basket'], '"Mema mai" = bring water.', "« Mema mai » = apporte de l'eau.")),
    (17, m(None, '2 pm. You meet Kiese on the street. Which greeting fits?', '14 h. Tu croises Kiese dans la rue. Quelle salutation convient ?', 'Moi malamu',
           ['Moi malamu', 'Ntongo malamu', 'Mpokwa malamu', 'Butu malamu'])),
])

A = 'ln-s1b3-'
B3 = topic(A, [
    ('Mpokwa malamu', 'Good evening', 'Bonsoir', '"Mpokwa" = evening.', "« Mpokwa » = le soir."),
    ('Mpokwa', 'Evening', 'Le soir', None, None),
    ('Butu', 'Night', 'La nuit', None, None),
    ('Butu malamu', 'Good night', 'Bonne nuit', None, None),
    ('Ezali molili', 'It is dark', 'Il fait sombre', None, None),
    ('Nalembi', 'I am tired', 'Je suis fatigué', None, None),
    ('Yo pe', 'You too', 'Toi aussi', '"Yo pe" = you too: the answer to Butu malamu.', "« Yo pe » = toi aussi : la réponse à Butu malamu."),
], [
    (2, room(None, 'Ezali molili. Pelisa mwinda.', 'lamp', 'open', 'off', '"Ezali molili" = it is dark. Pelisa mwinda = light the lamp.',
             "« Ezali molili » = il fait sombre. Pelisa mwinda = allume la lampe.")),
    (6, m(None, 'Kiese yawns: "Nalembi." How is he?', 'Kiese bâille : « Nalembi. » Comment va-t-il ?', 'He is tired',
          ['He is tired', 'He is hungry', 'He is happy', 'He is lost'], ['Il est fatigué', 'Il a faim', 'Il est content', 'Il est perdu'],
          talk=talk('ugo', 'Nalembi.', False))),
    (9, room(None, 'Kanga ekuke. Butu malamu!', 'door', 'open', 'on', 'Night: close the door, then "Butu malamu" = good night.',
             "La nuit : ferme la porte, puis « Butu malamu » = bonne nuit.")),
    (12, m(None, 'Esengo says "Butu malamu!" What do you answer?', 'Esengo dit « Butu malamu ! » Que réponds-tu ?', 'Yo pe',
           ['Yo pe', 'Ntongo malamu', 'Moi malamu', 'Limbisa ngai'], talk=talk('woman', 'Butu malamu!', True, 'Yo pe!'))),
    (16, when(None, '6 pm. You meet Esengo at the tap. What do you say?', '18 h. Tu croises Esengo au robinet. Que dis-tu ?', 'Mpokwa malamu',
              'Evening: Mpokwa malamu. Going to bed: Butu malamu.', "Le soir : Mpokwa malamu. Au coucher : Butu malamu.")),
])

A = 'ln-s1b4-'
B4 = topic(A, [
    ('Lelo', 'Today', "Aujourd'hui", None, None),
    ('Lobi', 'Tomorrow, yesterday', 'Demain, hier', '"Lobi" = tomorrow AND yesterday: the verb tells you which.', "« Lobi » = demain ET hier : le verbe dit lequel."),
    ('Tokomonana', 'We will see each other', 'Nous nous verrons', '"To-ko-monana" = we-will-see each other.', "« To-ko-monana » = nous-allons-nous voir."),
    ('Tokende', "Let's go", 'Allons-y', None, None),
    ('Telema', 'Stand up', 'Lève-toi', None, None),
    ('Kitunga', 'Basket', 'Panier', None, None),
], [
    (1, m(None, 'Kiese says "Tokomonana lobi!" When will you meet?', 'Kiese dit « Tokomonana lobi ! » Quand vous verrez-vous ?', 'Tomorrow',
          ['Tomorrow', 'Today', 'Tonight', 'Never'], ['Demain', "Aujourd'hui", 'Ce soir', 'Jamais'],
          ex='"Toko-" = we will: the future, so here "lobi" = tomorrow.', exf="« Toko- » = nous allons : le futur, donc ici « lobi » = demain.",
          talk=talk('ugo', 'Tokomonana lobi!', True, 'Iyo!'))),
    (5, m(None, '"Lobi nakendeki na zando." When did it happen?', '« Lobi nakendeki na zando. » Quand est-ce arrivé ?', 'Yesterday',
          ['Yesterday', 'Today', 'Tonight', 'Every day'], ['Hier', "Aujourd'hui", 'Ce soir', 'Chaque jour'],
          ex='"Nakendeki" = I went: the past (-aki), so "lobi" = yesterday here. "Na zando" = to the market.',
          exf="« Nakendeki » = je suis allé : le passé (-aki), donc ici « lobi » = hier. « Na zando » = au marché.")),
    (10, act(None, 'Palado, memela ngai kitunga.', 'basket', 'woman', ['sit', 'come', 'water'],
             '"Memela ngai" = carry for me, "kitunga" = basket.', "« Memela ngai » = porte pour moi, « kitunga » = panier.")),
    (14, m(None, 'Which word means "today"?', "Quel mot veut dire « aujourd'hui » ?", 'Lelo', ['Lelo', 'Lobi', 'Butu', 'Mpokwa'])),
    (18, act(None, 'Telema! Tokende.', 'stand', 'ugo', ['sit', 'come', 'yam'],
             '"Telema" = stand up, "tokende" = let us go.', "« Telema » = lève-toi, « tokende » = allons-y.")),
])

B5 = revision('ln-s1b5-', [B1, B2, B3, B4])

B6 = day('ln-s1b6-', [
    (1, m(None, 'Morning. Kiese asks "Olamuki malamu?" What do you answer?', 'Le matin. Kiese demande « Olamuki malamu ? » Que réponds-tu ?', 'Iyo, nalamuki malamu',
          ['Iyo, nalamuki malamu', 'Butu malamu', 'Mpokwa malamu', 'Limbisa ngai'], talk=talk('ugo', 'Olamuki malamu?', True, 'Malamu!'))),
    (4, room(None, 'Moi ebimi. Boma mwinda.', 'lamp', 'open', 'on', 'The sun is out: put out the lamp.', "Le soleil est levé : éteins la lampe.")),
    (7, act(None, 'Mwana na ngai, palado, mema mai.', 'water', 'elder', ['sit', 'come', 'yam'], 'The elder asks for water.', "L'ancien demande de l'eau.")),
    (10, when(None, '1 pm: Esengo comes by.', '13 h : Esengo passe.', 'Moi malamu', talk=talk('woman', 'Moi malamu!', True))),
    (13, when(None, '7 pm: Koko Ndombe walks past.', '19 h : Koko Ndombe passe.', 'Mpokwa malamu')),
    (16, room(None, 'Ezali molili. Pelisa mwinda.', 'lamp', 'closed', 'off', 'It is dark: light the lamp.', "Il fait sombre : allume la lampe.")),
    (19, m(None, 'Night. Esengo says "Butu malamu!" What do you answer?', 'La nuit. Esengo dit « Butu malamu ! » Que réponds-tu ?', 'Yo pe',
           ['Yo pe', 'Ntongo malamu', 'Moi malamu', 'Limbisa ngai'], talk=talk('woman', 'Butu malamu!', True))),
], [B1, B2, B3, B4])

B7 = boss('ln-s1b7-',
          m(None, 'The greetings test. Koko Ndombe says "Ntongo malamu!" What is the best answer?', "L'épreuve des salutations. Koko Ndombe dit « Ntongo malamu ! » Quelle est la meilleure réponse ?",
            'Ntongo malamu, Koko', ['Ntongo malamu, Koko', 'Ntongo malamu, ndeko', 'Butu malamu', 'Te'], talk=talk('elder', 'Ntongo malamu!', True, 'Malamu!'),
            ex='He is an elder, so add "Koko" (grandparent). "Ndeko" (friend, sibling) is for someone your age.',
            exf="C'est un ancien, alors ajoute « Koko » (grand-parent). « Ndeko » (ami, frère) est pour quelqu'un de ton âge."),
          m(None, 'The elder nods: "Oyebi kopesa mbote!" What does he say?', "L'ancien hoche la tête : « Oyebi kopesa mbote ! » Que dit-il ?", 'You know how to greet!',
            ['You know how to greet!', 'You are late!', 'Go to school!', 'Bring water!'],
            ['Tu sais saluer !', 'Tu es en retard !', "Va à l'école !", "Apporte de l'eau !"],
            ex='"Oyebi" = you know, "kopesa mbote" = to give greetings, to greet.', exf="« Oyebi » = tu sais, « kopesa mbote » = donner le bonjour, saluer.",
            talk=talk('elder', 'Oyebi kopesa mbote!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('ln-s1b-1', 'Ntongo: the morning', 'Ntongo : le matin', B1),
      ('ln-s1b-2', 'Moi: the afternoon', "Moi : l'après-midi", B2),
      ('ln-s1b-3', 'Mpokwa, butu: evening and night', 'Mpokwa, butu : le soir et la nuit', B3),
      ('ln-s1b-4', 'Lelo, lobi: today, tomorrow, yesterday', "Lelo, lobi : aujourd'hui, demain, hier", B4),
      ('ln-s1b-5', 'Revision: the greetings chest', 'Révision : le coffre des salutations', B5),
      ('ln-s1b-6', 'Mokolo mobimba: a day of greetings', 'Mokolo mobimba : une journée de salutations', B6),
      ('ln-s1b-7', 'The greetings test', "L'épreuve des salutations", B7)]

# ══ Section 3: formal and everyday (Igbo: Kedụ vs Ndewo / greeting elders / a group / the family / visit / test) ══
A = 'ln-s1c1-'
C1 = topic(A, [
    ('Sango nini?', "What's new?", 'Quoi de neuf ?', '"Sango" = news: "Sango nini?" = what news? A friendly greeting.', "« Sango » = nouvelles : « Sango nini ? » = quelles nouvelles ? Un salut amical."),
    ('Sango malamu', 'Good news, all is well', 'Bonnes nouvelles, tout va bien', None, None),
    ('Ntango molai', 'Long time no see', 'Ça fait longtemps', '"Ntango" = time, "molai" = long.', "« Ntango » = temps, « molai » = long."),
    ('Mbote, Tata', 'Hello, sir', 'Bonjour, monsieur', '"Tata" = father; also how you greet any older man.', "« Tata » = père ; aussi pour saluer tout homme plus âgé."),
    ('Ndeko', 'Friend, brother, sister', 'Ami, frère, sœur', None, None),
    ('Mwana na ngai', 'My child', 'Mon enfant', None, None),
], [
    (1, m(None, 'Kiese, your friend, calls out to you. What is he asking?', 'Kiese, ton ami, te lance un mot. Que demande-t-il ?', "What's new?",
          ["What's new?", 'Where are you?', 'Are you hungry?', 'Who is that?'], ['Quoi de neuf ?', 'Où es-tu ?', 'Tu as faim ?', "C'est qui ?"],
          talk=talk('ugo', 'Mbote ndeko! Sango nini?', True, 'Sango malamu!'))),
    (4, m(None, 'How do you greet an older man politely?', 'Comment salues-tu poliment un homme plus âgé ?', 'Mbote, Tata',
          ['Mbote, Tata', 'Sango nini?', 'Mbote, ndeko', 'Yo pe'],
          ex='"Sango nini?" is friendly, for friends. For an older person: "Mbote, Tata" or "Mbote, Mama".',
          exf="« Sango nini ? » est amical, pour les amis. Pour une personne plus âgée : « Mbote, Tata » ou « Mbote, Mama ».")),
    (8, m(None, 'You have not seen Esengo for weeks. What does she say?', "Tu n'as pas vu Esengo depuis des semaines. Que dit-elle ?", 'Long time no see!',
          ['Long time no see!', 'See you tomorrow!', 'Good night!', 'Sit down!'], ['Ça fait longtemps !', 'À demain !', 'Bonne nuit !', 'Assieds-toi !'],
          talk=talk('woman', 'Mbote! Ntango molai!', True, 'Ntango molai!'))),
    (12, ty(None, 'Kiese asks "Sango nini?" Answer: good news.', 'Kiese demande « Sango nini ? » Réponds : bonnes nouvelles.', 'Sango malamu')),
    (16, act(None, 'Mbote, mwana na ngai. Fanda.', 'sit', 'elder', ['stand', 'come', 'water'], '"Mwana na ngai" = my child: elders call young people this. "Fanda" = sit down.',
             "« Mwana na ngai » = mon enfant : les anciens appellent ainsi les jeunes. « Fanda » = assieds-toi.")),
])

A = 'ln-s1c2-'
C2 = topic(A, [
    ('Tata', 'Father, sir', 'Père, monsieur', None, None),
    ('Mama', 'Mother, madam', 'Mère, madame', '"Mama" = mother; also how you greet any older woman.', "« Mama » = mère ; aussi pour saluer toute femme plus âgée."),
    ('Koko', 'Grandparent', 'Grand-parent', '"Koko" = grandparent, and the respect word for a very old person.', "« Koko » = grand-parent, et le mot de respect pour une personne très âgée."),
    ('Yaya', 'Older brother, older sister', 'Grand frère, grande sœur', None, None),
    ('Leki', 'Younger brother, younger sister', 'Petit frère, petite sœur', None, None),
    ('Maboko mibale', 'Both hands', 'Les deux mains', '"Maboko" = hands, "mibale" = two.', "« Maboko » = mains, « mibale » = deux."),
], [
    (1, m(None, 'An older woman greets you: "Mbote!" What do you answer?', 'Une femme plus âgée te salue : « Mbote ! » Que réponds-tu ?', 'Mbote, Mama',
          ['Mbote, Mama', 'Mbote, leki', 'Mbote, Tata', 'Matondi'],
          ex='Add who greeted you: an older woman = "Mama".', exf="Ajoute qui t'a salué : une femme plus âgée = « Mama »."),
     ),
    (4, m(None, "Kiese's father greets you: \"Moi malamu!\" What do you answer?", 'Le père de Kiese te salue : « Moi malamu ! » Que réponds-tu ?', 'Moi malamu, Tata',
          ['Moi malamu, Tata', 'Moi malamu, Mama', 'Moi malamu, leki', 'Butu malamu'])),
    (8, m(None, 'Koko Ndombe greets you. What do you answer?', 'Koko Ndombe te salue. Que réponds-tu ?', 'Mbote, Koko',
          ['Mbote, Koko', 'Mbote, leki', 'Yo pe', 'Limbisa ngai'], talk=talk('elder', 'Mpokwa malamu, mwana na ngai!', True, 'Malamu!'))),
    (12, m(None, 'You are sitting and Koko walks in. What do you do?', 'Tu es assis et Koko entre. Que fais-tu ?', 'Stand up and greet him',
           ['Stand up and greet him', 'Stay seated, say nothing', 'Leave the room', 'Call him by his first name'],
           ['Te lever et le saluer', 'Rester assis sans rien dire', 'Quitter la pièce', 'Lui dire son prénom'],
           ex='Young people stand up when an elder comes in, then greet: "Mbote, Koko".', exf="Les jeunes se lèvent quand un ancien entre, puis saluent : « Mbote, Koko »."),
     ),
    (16, m(None, 'You hand Koko a cup. How do you give it?', 'Tu tends une tasse à Koko. Comment la donnes-tu ?', 'With both hands',
           ['With both hands', 'With the left hand', 'You throw it', 'You leave it on the floor'],
           ['Avec les deux mains', 'Avec la main gauche', 'Tu la lances', 'Tu la poses par terre'],
           ex='"Maboko mibale" = both hands: give and take with both hands (or the right) to show respect.',
           exf="« Maboko mibale » = les deux mains : donne et prends avec les deux mains (ou la droite) par respect.")),
])

A = 'ln-s1c3-'
C3 = topic(A, [
    ('Mbote na bino', 'Hello everyone', 'Bonjour à tous', '"Bino" = you all (and a polite you).', "« Bino » = vous (plusieurs, ou poli)."),
    ('Bozali malamu?', 'Are you all well?', 'Vous allez bien ?', None, None),
    ('Tozali malamu', 'We are fine', 'Nous allons bien', '"To-" = we: tozali = we are.', "« To- » = nous : tozali = nous sommes."),
    ('Nakei', 'I am off, I am going', "Je m'en vais", None, None),
    ('Kende malamu', 'Go well, goodbye', 'Va bien, au revoir', '"Kende malamu" = go well: said to the one who leaves.', "« Kende malamu » = va bien : à celui qui part."),
    ('Tikala malamu', 'Stay well, goodbye', 'Reste bien, au revoir', '"Tikala malamu" = stay well: said by the one who leaves.', "« Tikala malamu » = reste bien : dit par celui qui part."),
    ('Oyei malamu', 'Welcome', 'Bienvenue', '"Oyei malamu" = you came well: welcome (to one person).', "« Oyei malamu » = tu es bien venu : bienvenue (à une personne)."),
], [
    (1, m(None, 'Koko asks the group "Bozali malamu?" What do you all answer?', 'Koko demande au groupe « Bozali malamu ? » Que répondez-vous tous ?', 'Tozali malamu',
          ['Tozali malamu', 'Nazali malamu', 'Butu malamu', 'Yo pe'], talk=talk('elder', 'Mbote na bino! Bozali malamu?', True, 'Malamu!'))),
    (5, ty(None, 'Greet a room of people.', 'Salue une pièce pleine de monde.', 'Mbote na bino')),
    (9, m(None, 'Esengo says "Nakei." What is happening?', 'Esengo dit « Nakei. » Que se passe-t-il ?', 'She is leaving',
          ['She is leaving', 'She is arriving', 'She is eating', 'She is sleeping'], ['Elle part', 'Elle arrive', 'Elle mange', 'Elle dort'],
          talk=talk('woman', 'Nakei.', True, 'Kende malamu!'))),
    (13, m(None, 'You are leaving Koko\'s house. What do you say to him?', 'Tu quittes la maison de Koko. Que lui dis-tu ?', 'Tikala malamu',
           ['Tikala malamu', 'Kende malamu', 'Oyei malamu', 'Ntongo malamu'],
           ex='The one who leaves says "Tikala malamu" (stay well); the one who stays answers "Kende malamu" (go well).',
           exf="Celui qui part dit « Tikala malamu » (reste bien) ; celui qui reste répond « Kende malamu » (va bien).")),
    (17, m(None, 'Kiese is back from Matadi. What do you say?', 'Kiese revient de Matadi. Que dis-tu ?', 'Oyei malamu',
           ['Oyei malamu', 'Kende malamu', 'Butu malamu', 'Limbisa ngai'], talk=talk('ugo', 'Nazongi!', True, 'Oyei malamu!'),
           ex='"Oyei malamu" = welcome. "Nazongi" = I am back.', exf="« Oyei malamu » = bienvenue. « Nazongi » = je suis revenu.")),
])

A = 'ln-s1c4-'
C4 = topic(A, [
    ('Libota', 'Family', 'Famille', None, None),
    ('Libota na yo ezali malamu?', 'Is your family well?', 'Ta famille va bien ?', None, None),
    ('Mama na yo', 'Your mother', 'Ta mère', None, None),
    ('Pesa mama na yo mbote', 'Greet your mother for me', 'Salue ta mère de ma part', '"Pesa mbote" = give greetings.', "« Pesa mbote » = donner le bonjour."),
    ('Limbisa ngai', 'Sorry, forgive me', 'Pardon, pardonne-moi', None, None),
    ('Mawa', 'So sorry (for your pain)', 'Désolé (pour ta peine)', '"Mawa" = pity, sorrow: say it when someone is hurt or sad.', "« Mawa » = pitié, tristesse : dis-le quand quelqu'un a mal ou est triste."),
], [
    (1, m(None, 'Koko asks you something. What does he want to know?', 'Koko te demande quelque chose. Que veut-il savoir ?', 'If your family is well',
          ['If your family is well', 'Your name', 'Where the market is', 'If you are hungry'],
          ['Si ta famille va bien', 'Ton nom', 'Où est le marché', 'Si tu as faim'],
          talk=talk('elder', 'Libota na yo ezali malamu?', False, 'Iyo, ezali malamu!'))),
    (5, m(None, 'Esengo says goodbye: "Pesa mama na yo mbote!" What does she ask?', 'Esengo dit au revoir : « Pesa mama na yo mbote ! » Que demande-t-elle ?',
          'To greet your mother for her', ['To greet your mother for her', 'To call your mother', 'To bring your mother', 'To thank your mother'],
          ['De saluer ta mère de sa part', "D'appeler ta mère", "D'amener ta mère", 'De remercier ta mère'],
          talk=talk('woman', 'Pesa mama na yo mbote!', True, 'Iyo!'))),
    (9, m(None, 'Kiese falls and hurts his knee. What do you say?', 'Kiese tombe et se fait mal au genou. Que dis-tu ?', 'Mawa',
          ['Mawa', 'Limbisa ngai', 'Matondi', 'Oyei malamu'], ex='"Mawa" = so sorry, I feel for you. "Limbisa ngai" is for your own mistake.',
          exf="« Mawa » = désolé, je compatis. « Limbisa ngai » est pour ta propre erreur.", talk=talk('ugo', 'Aaa!', False, 'Mawa!'))),
    (13, m(None, "You step on Esengo's foot. What do you say?", "Tu marches sur le pied d'Esengo. Que dis-tu ?", 'Limbisa ngai',
           ['Limbisa ngai', 'Mawa', 'Kende malamu', 'Moi malamu'])),
    (17, act(None, 'Palado, mema mai, mwana na ngai.', 'water', 'elder', ['sit', 'stand', 'come'], 'Bring the elder water, with both hands.',
             "Apporte de l'eau à l'ancien, avec les deux mains.")),
])

C5 = revision('ln-s1c5-', [C1, C2, C3, C4])

C6 = day('ln-s1c6-', [
    (1, m(None, "You arrive at Koko Ndombe's house in the morning. What do you say?", 'Tu arrives chez Koko Ndombe le matin. Que dis-tu ?', 'Ntongo malamu, Koko',
          ['Ntongo malamu, Koko', 'Butu malamu, Koko', 'Kende malamu, Koko', 'Limbisa ngai, Koko'], talk=talk('elder', 'Oyei malamu, mwana na ngai!', True))),
    (4, act(None, 'Fanda, mwana na ngai.', 'sit', 'elder', ['stand', 'come', 'water'], '"Fanda" = sit down.', "« Fanda » = assieds-toi.")),
    (7, m(None, 'An older woman comes in: "Mbote!" What do you answer?', 'Une femme âgée entre : « Mbote ! » Que réponds-tu ?', 'Mbote, Mama',
          ['Mbote, Mama', 'Mbote, Tata', 'Mbote, leki', 'Mawa'])),
    (10, act(None, 'Palado, mema mai.', 'water', 'elder', ['sit', 'come', 'yam'], 'Bring the elder water, with both hands.', "Apporte de l'eau à l'ancien, avec les deux mains.")),
    (13, m(None, 'Koko tells you his leg hurts. What do you say?', 'Koko te dit que sa jambe lui fait mal. Que dis-tu ?', 'Mawa, Koko',
           ['Mawa, Koko', 'Limbisa ngai, Koko', 'Oyei malamu, Koko', 'Tokende, Koko'])),
    (16, act(None, 'Telema, mwana na ngai.', 'stand', 'elder', ['sit', 'come', 'yam'], '"Telema" = stand up: it is time to go.', "« Telema » = lève-toi : il est l'heure de partir.")),
    (19, m(None, 'You leave. What do you say to Koko?', 'Tu pars. Que dis-tu à Koko ?', 'Tikala malamu, Koko',
           ['Tikala malamu, Koko', 'Oyei malamu, Koko', 'Limbisa ngai, Koko', 'Ntongo malamu, Koko'])),
], [C1, C2, C3, C4])

C7 = boss('ln-s1c7-',
          m(None, "The elder's respect test. He offers you a plate of food. What do you do?", "L'épreuve du respect. L'ancien t'offre une assiette. Que fais-tu ?",
            'Take it with both hands and say Matondi', ['Take it with both hands and say Matondi', 'Grab it with one hand, saying nothing', 'Say Kende malamu and leave', 'Say Te'],
            ['La prendre des deux mains et dire Matondi', "L'attraper d'une main sans rien dire", 'Dire Kende malamu et partir', 'Dire Te'],
            talk=talk('elder', 'Zwa, mwana na ngai.', True, 'Matondi, Koko!')),
          m(None, 'The elder smiles: "Ozali mwana malamu!" What does it mean?', "L'ancien sourit : « Ozali mwana malamu ! » Qu'est-ce que ça veut dire ?", 'You are a good child',
            ['You are a good child', 'You are late', 'You are a drummer', 'You are hungry'],
            ['Tu es un bon enfant', 'Tu es en retard', 'Tu es tambourineur', 'Tu as faim'],
            ex='"Ozali" = you are, "mwana malamu" = a good child. That is you now!',
            exf="« Ozali » = tu es, « mwana malamu » = un bon enfant. C'est toi maintenant !",
            talk=talk('elder', 'Ozali mwana malamu!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('ln-s1c-1', 'Sango nini? Everyday and polite', 'Sango nini ? Familier et poli', C1),
      ('ln-s1c-2', 'Tata, Mama, Koko: greeting elders', 'Tata, Mama, Koko : saluer les anciens', C2),
      ('ln-s1c-3', 'Mbote na bino: a group, hello and goodbye', 'Mbote na bino : un groupe, bonjour et au revoir', C3),
      ('ln-s1c-4', 'Libota na yo? Asking after the family', 'Libota na yo ? Demander des nouvelles de la famille', C4),
      ('ln-s1c-5', 'Revision: the respect chest', 'Révision : le coffre du respect', C5),
      ('ln-s1c-6', 'A visit to Koko Ndombe', 'Une visite chez Koko Ndombe', C6),
      ('ln-s1c-7', "Koko's respect test", "L'épreuve du respect de Koko", C7)]

if __name__ == '__main__':
    lk.write(START, END, 1, {1: S1, 2: S2, 3: S3})
