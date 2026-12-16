"""Lingala stage 3, Eteyelo na wenze (school and Esengo's food stall): 3 sections x 7 lessons (12/14, notes/lingala-plan.md).
Mirrors IGBO stage 3 lesson for lesson:
  1 School, food and counting (classroom acts with the teacher, Esengo's food stall, Mama's kuku (kitchen), counting 1-10)
  2 In the classroom (kotanga / kokoma, Boyoka! Botelema! Bofanda!, Nayebi te / Nasosoli te, school things, asking + answering)
  3 Numbers 11-20 and age (zomi na + the unit: zomi na moko ..., ntuku mibale, Ozali na mibu boni?, Mbotama malamu!)
Scenes (Kinshasa renders, art/blender/lingala_scene.py): school, food, kitchen. Run AFTER lingala_stage2.py:
  python art/lessons/lingala_stage3.py      (sources: art/LINGALA_RESEARCH.md; every line needs native review)
Lingala numbers come AFTER the thing: makemba mibale (two plantains), sani mitano (five plates)."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('lk', Path(__file__).resolve().parent / 'lingala_kit.py')
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
m, ty, talk, act, WHO = lk.m, lk.ty, lk.talk, lk.act, lk.WHO
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
START, END = '  // >>> stage-3 (art/lessons/lingala_stage3.py)', '  // <<< stage-3'

# ── scene helpers (labels must match SCHOOL_ACTIONS / FOOD_ACTIONS / KITCHEN_ACTIONS, same as twi_stage3.py) ─────
ACT = {'sit': ('Sit down', 'Assieds-toi'), 'stand': ('Stand up', 'Lève-toi'), 'bag': ('Take your bag', 'Prends ton sac'),
       'point': ('Point at the board', 'Montre le tableau'), 'erase': ('Wipe the board', 'Efface le tableau'),
       'write': ('Write your name on the board', 'Écris ton nom au tableau'), 'book': ('Open your book', 'Ouvre ton livre')}
ORDER = list(ACT)


def school(i, line, goal, ex, exf, seated=True, board='writing', book='closed'):
    """The teacher  says `line`; the learner's own character does it."""
    others = [k for k in ORDER if k != goal]
    pick = list(dict.fromkeys([goal] + [others[(ORDER.index(goal) * 2 + j * 3) % len(others)] for j in range(3)]))
    while len(pick) < 4:
        pick.append(next(k for k in others if k not in pick))
    pick.sort(key=ORDER.index)
    st = {}
    if not seated: st['seated'] = False
    if board != 'writing': st['board'] = board
    if book != 'closed': st['book'] = book
    a = {'scene': 'school', 'line': line}
    if st: a['start'] = st
    return m(i, f'Do what the teacher says: "{line}"', f"Fais ce que dit l'enseignant : « {line} »", ACT[goal][0],
             [ACT[k][0] for k in pick], [ACT[k][1] for k in pick], ACT[goal][1], ex, exf, act=a)


FOOD = {'corn': ('Give the corn', 'Donne le maïs'), 'pepper': ('Give the pepper', 'Donne le piment'),
        'plantain': ('Give the plantain', 'Donne la banane plantain'), 'yam': ('Give the yam', "Donne l'igname"),
        'money': ('Take the money', "Prends l'argent")}


def sell(i, line, goal, npc, others, ex, exf):
    keys = sorted([goal] + others, key=list(FOOD).index)
    assert len(set(keys)) == 4, i
    a = {'scene': 'food', 'line': line, 'npc': npc}
    if goal == 'money':
        a['start'] = {'held': ['money']}
    return m(i, f'Do what {WHO[npc]} asks: "{line}"', f'Fais ce que demande {WHO[npc]} : « {line} »', FOOD[goal][0],
             [FOOD[k][0] for k in keys], [FOOD[k][1] for k in keys], FOOD[goal][1], ex, exf, act=a)


KIT = {'wood': ('Bring the firewood', 'Apporte le bois'), 'salt': ('Bring the salt', 'Apporte le sel'),
       'pepper': ('Bring the pepper', 'Apporte le piment'), 'water': ('Bring water', "Apporte de l'eau"),
       'plate': ('Bring the plates', 'Apporte les assiettes'), 'food': ('Bring the food', 'Apporte la nourriture'),
       'eat': ('Take the food and sit', 'Prends la nourriture et assieds-toi'), 'sit': ('Sit down', 'Assieds-toi'),
       'stand': ('Stand up', 'Lève-toi')}


def cook(i, line, goal, npc, others, ex, exf, seated=False, held=None):
    keys = sorted([goal] + others, key=list(KIT).index)
    assert len(set(keys)) == 4, i
    a = {'scene': 'kitchen', 'line': line, 'npc': npc}
    st = {}
    if seated: st['seated'] = True
    if held: st['held'] = held
    if st: a['start'] = st
    return m(i, f'Do what {WHO[npc]} asks: "{line}"', f'Fais ce que demande {WHO[npc]} : « {line} »', KIT[goal][0],
             [KIT[k][0] for k in keys], [KIT[k][1] for k in keys], KIT[goal][1], ex, exf, act=a)


def count(i, line, n, npc, prop, ex, exf, scene='food'):
    lo = max(1, min(n - 1, 7))
    opts = [str(k) for k in range(lo, lo + 4)]
    return m(i, f'{WHO[npc]} asks: "{line}" Give the right number.', f'{WHO[npc]} demande : « {line} » Donne le bon nombre.',
             str(n), opts, opts, str(n), ex, exf, act={'scene': scene, 'line': line, 'npc': npc, 'count': prop})




# ══ Section 1: school, food and counting (Igbo: Ụlọ akwụkwọ / food stall / Usekwu / counting / revision / day / test) ══
A = 'ln-k3a1-'
A1 = topic(A, [
    ('Molakisi', 'Teacher', 'Enseignant(e)', '"Molakisi" = teacher: from kolakisa = to show, to teach.', "« Molakisi » = enseignant : de kolakisa = montrer, enseigner."),
    ('Moyekoli', 'Student', 'Élève', '"Moyekoli" = student: from koyekola = to learn.', "« Moyekoli » = élève : de koyekola = apprendre."),
    ('Saki', 'Bag', 'Sac', None, None),
    ('Tablo', 'Board', 'Tableau', None, None),
    ('Buku', 'Book', 'Livre', None, None),
    ('Kreyo', 'Chalk', 'Craie', None, None),
    ('Kelasi', 'Class, classroom', 'Classe', None, None),
], [
    (1, school(None, 'Botelema!', 'stand', 'Class starts: "Botelema!" = stand up (all of you). Tap yourself.',
               "La classe commence : « Botelema ! » = levez-vous. Touche-toi.")),
    (3, m(None, 'The class greets the teacher in the morning. What do they say?', "La classe salue l'enseignant le matin. Que dit-elle ?",
          'Mbote, Tata molakisi', ['Mbote, Tata molakisi', 'Kende malamu', 'Tikala malamu', 'Te'],
          ex='"Tata molakisi" = sir teacher, "Mama molakisi" = madam teacher. The class says it together.',
          exf="« Tata molakisi » = monsieur, « Mama molakisi » = madame. Toute la classe le dit.")),
    (5, school(None, 'Bofanda.', 'sit', '"Bofanda" = sit down (all of you). Tap your bench.', "« Bofanda » = asseyez-vous. Touche ton banc.", seated=False)),
    (8, school(None, 'Zwa saki na yo.', 'bag', '"Zwa" = take, "saki na yo" = your bag.', "« Zwa » = prends, « saki na yo » = ton sac.")),
    (11, school(None, 'Lakisa tablo.', 'point', '"Lakisa" = point at, show.', "« Lakisa » = montre.")),
    (14, school(None, 'Pangusa tablo.', 'erase', '"Pangusa" = wipe. Fetch the duster from the table.', "« Pangusa » = efface. Va chercher la brosse.")),
    (17, school(None, 'Koma kombo na yo na tablo.', 'write', '"Koma" = write, "kombo na yo" = your name, "na tablo" = on the board.',
                "« Koma » = écris, « kombo na yo » = ton nom, « na tablo » = au tableau.", board='clean')),
    (20, school(None, 'Fungola buku na yo.', 'book', '"Fungola" = open (like the door at home).', "« Fungola » = ouvre (comme la porte à la maison).")),
])

A = 'ln-k3a2-'
A2 = topic(A, [
    ('Masangu', 'Corn, maize', 'Maïs', '"Masangu" = maize: roasted corn is a Kinshasa street snack.', "« Masangu » = maïs : grillé, c'est un en-cas de Kinshasa."),
    ('Pilipili', 'Pepper', 'Piment', None, None),
    ('Likemba', 'Plantain', 'Banane plantain', '"Likemba" = one plantain, "makemba" = plantains.', "« Likemba » = une banane plantain, « makemba » = des plantains."),
    ('Mbongo', 'Money', 'Argent', None, None),
    ('Bilei', 'Food', 'Nourriture', None, None),
    ('Ntalo boni?', 'How much is it?', 'Combien ça coûte ?', '"Ntalo" = price, "boni" = how much.', "« Ntalo » = prix, « boni » = combien."),
    ('Wenze', 'Small market, stall', 'Petit marché, étal', None, None),
], [
    (1, sell(None, 'Palado, pesa ngai masangu.', 'corn', 'woman', ['pepper', 'yam', 'plantain'],
             '"Pesa ngai masangu" = give me corn.', "« Pesa ngai masangu » = donne-moi du maïs.")),
    (4, sell(None, 'Pesa ngai pilipili.', 'pepper', 'ugo', ['corn', 'yam', 'money'], '"Pilipili" = pepper.', "« Pilipili » = piment.")),
    (7, sell(None, 'Nalingi likemba, palado.', 'plantain', 'elder', ['corn', 'pepper', 'yam'],
             '"Nalingi" = I want, "likemba" = plantain.', "« Nalingi » = je veux, « likemba » = plantain.")),
    (10, sell(None, 'Zwa mbongo.', 'money', 'woman', ['corn', 'plantain', 'yam'], '"Zwa mbongo" = take the money.', "« Zwa mbongo » = prends l'argent.")),
    (13, sell(None, 'Pesa ngai mbala, mwana na ngai.', 'yam', 'elder', ['pepper', 'plantain', 'money'], '"Mbala" = yam (the big root on the stall).', "« Mbala » = igname.")),
    (16, m(None, 'A customer asks "Ntalo boni?" What does she want to know?', 'Une cliente demande « Ntalo boni ? » Que veut-elle savoir ?', 'The price',
           ['The price', 'Your name', 'The time', 'The way home'], ['Le prix', 'Ton nom', "L'heure", 'Le chemin de la maison'],
           ex='"Ntalo boni?" = how much is it? The answer is in Congolese francs: "Falanga nkoto moko" = one thousand francs.',
           exf="« Ntalo boni ? » = combien ? On répond en francs congolais : « Falanga nkoto moko » = mille francs.",
           talk=talk('woman', 'Ntalo boni?', False, 'Falanga nkoto moko!'))),
    (19, sell(None, 'Matondi! Zwa mbongo.', 'money', 'ugo', ['corn', 'pepper', 'yam'], 'Last customer: take the money. Well done at the stall!',
              "Dernier client : prends l'argent. Bravo à l'étal !")),
])

A = 'ln-k3a3-'
A3 = topic(A, [
    ('Nkoni', 'Firewood', 'Bois de chauffe', None, None),
    ('Mungwa', 'Salt', 'Sel', None, None),
    ('Sani', 'Plate', 'Assiette', None, None),
    ('Kuku', 'Kitchen', 'Cuisine', '"Kuku" = kitchen (from French cuisine).', "« Kuku » = cuisine (du français)."),
    ('Moto', 'Fire', 'Feu', '"Moto" = fire; the same letters also mean person and head.', "« Moto » = feu ; les mêmes lettres veulent aussi dire personne et tête."),
    ('Bilei ebeli', 'The food is cooked', 'Le repas est cuit', '"Ebeli" = it is cooked, ripe.', "« Ebeli » = c'est cuit, mûr."),
    ('Yaka kolia', 'Come and eat', 'Viens manger', '"Yaka kolia" = come and eat: the call to every meal.', "« Yaka kolia » = viens manger : l'appel à chaque repas."),
], [
    (1, cook(None, 'Memela ngai nkoni.', 'wood', 'woman', ['salt', 'water', 'plate'], '"Nkoni" = firewood, for the fire.', "« Nkoni » = bois de chauffe, pour le feu.")),
    (4, cook(None, 'Memela ngai mungwa.', 'salt', 'woman', ['pepper', 'wood', 'food'], '"Mungwa" = salt.', "« Mungwa » = sel.")),
    (7, cook(None, 'Memela ngai pilipili.', 'pepper', 'woman', ['salt', 'water', 'stand'], '"Pilipili" = pepper: for the sauce.', "« Pilipili » = piment : pour la sauce.")),
    (10, cook(None, 'Memela ngai mai.', 'water', 'ugo', ['wood', 'plate', 'sit'], '"Mai" = water.', "« Mai » = eau.")),
    (13, cook(None, 'Memela ngai sani.', 'plate', 'woman', ['food', 'salt', 'water'], '"Sani" = plate.', "« Sani » = assiette.")),
    (16, cook(None, 'Bilei ebeli. Memela yango.', 'food', 'woman', ['plate', 'wood', 'pepper'], '"Bilei ebeli" = the food is cooked; "memela yango" = bring it.',
              "« Bilei ebeli » = le repas est cuit ; « memela yango » = apporte-le.")),
    (19, cook(None, 'Yaka kolia! Zwa, fanda.', 'eat', 'woman', ['sit', 'stand', 'water'], '"Yaka kolia" = come and eat; "zwa, fanda" = take it and sit.',
              "« Yaka kolia » = viens manger ; « zwa, fanda » = prends-le et assieds-toi.")),
])

A = 'ln-k3a4-'
A4 = topic(A, [
    ('Motoba', 'Six', 'Six', None, None),
    ('Nsambo', 'Seven', 'Sept', None, None),
    ('Mwambe', 'Eight', 'Huit', '"Mwambe" = eight, and also the palm-nut sauce (moambe).', "« Mwambe » = huit, et aussi la sauce de noix de palme (moambe)."),
    ('Libwa', 'Nine', 'Neuf', None, None),
    ('Zomi', 'Ten', 'Dix', None, None),
    ('Tanga', 'Count, read', 'Compte, lis', '"Kotanga" = to count, and to read.', "« Kotanga » = compter, et lire."),
], [
    (2, count(None, 'Pesa ngai makemba mibale.', 2, 'woman', 'plantain', 'Makemba mibale = two plantains. The number comes AFTER the thing.',
              "Makemba mibale = deux plantains. Le nombre vient APRÈS la chose.")),
    (5, count(None, 'Makemba misato, palado.', 3, 'elder', 'plantain', 'Three plantains.', "Trois plantains.")),
    (8, count(None, 'Nalingi pilipili minei.', 4, 'ugo', 'pepper', '"Minei" = four.', "« Minei » = quatre.")),
    (11, count(None, 'Memela ngai sani mitano.', 5, 'woman', 'plate', 'Five plates for the family dinner.', "Cinq assiettes pour le dîner.", scene='kitchen')),
    (14, count(None, 'Pesa ngai pilipili motoba.', 6, 'elder', 'pepper', '"Motoba" = six.', "« Motoba » = six.")),
    (17, count(None, 'Makemba nsambo, mwana na ngai!', 7, 'ugo', 'plantain', '"Nsambo" = seven.', "« Nsambo » = sept.")),
    (20, count(None, 'Pilipili zomi, palado.', 10, 'woman', 'pepper', '"Zomi" = ten. You can count to ten!', "« Zomi » = dix. Tu sais compter jusqu'à dix !")),
])

A5 = revision('ln-k3a5-', [A1, A2, A3, A4])

A6 = day('ln-k3a6-', [
    (1, school(None, 'Botelema! Mbote!', 'stand', 'Morning at school: stand up for the teacher.', "Le matin à l'école : lève-toi pour l'enseignant.")),
    (4, school(None, 'Fungola buku na yo.', 'book', 'Open your book.', "Ouvre ton livre.")),
    (7, sell(None, 'Pesa ngai masangu.', 'corn', 'ugo', ['pepper', 'yam', 'plantain'], "After school, at Esengo's stall.", "Après l'école, à l'étal d'Esengo.")),
    (10, sell(None, 'Zwa mbongo.', 'money', 'ugo', ['corn', 'pepper', 'yam'], 'Take the money.', "Prends l'argent.")),
    (12, count(None, 'Pesa ngai makemba misato.', 3, 'elder', 'plantain', 'Three plantains.', "Trois plantains.")),
    (15, cook(None, 'Memela ngai nkoni.', 'wood', 'woman', ['salt', 'water', 'plate'], 'Home: Mama needs firewood.', "À la maison : Maman a besoin de bois.")),
    (17, count(None, 'Tozali bato minei. Memela sani minei.', 4, 'woman', 'plate', '"Tozali bato minei" = we are four people.', "« Tozali bato minei » = nous sommes quatre.", scene='kitchen')),
    (20, cook(None, 'Yaka kolia! Zwa, fanda.', 'eat', 'woman', ['sit', 'stand', 'water'], 'Dinner: come and eat!', "Le dîner : viens manger !")),
], [A1, A2, A3, A4])

A7 = boss('ln-k3a7-',
          m(None, 'The school test. The teacher: "Tanga banda moko tii zomi." What must you do?', "L'épreuve de l'école. L'enseignant : « Tanga banda moko tii zomi. » Que dois-tu faire ?",
            'Count from one to ten', ['Count from one to ten', 'Write your name', 'Go home', 'Sit down'],
            ['Compter de un à dix', 'Écrire ton nom', 'Rentrer', "T'asseoir"],
            ex='"Tanga" = count, "banda ... tii" = from ... to.', exf="« Tanga » = compte, « banda ... tii » = de ... à.",
            talk=talk('elder', 'Tanga banda moko tii zomi.', False, 'Malamu!')),
          m(None, 'The teacher: "Ozali moyekoli malamu!" What are you?', "L'enseignant : « Ozali moyekoli malamu ! » Que es-tu ?", 'A good student',
            ['A good student', 'A late student', 'A teacher', 'A trader'], ['Un bon élève', 'Un élève en retard', 'Un enseignant', 'Un commerçant'],
            ex='"Moyekoli malamu" = a good student: your title for this stage!', exf="« Moyekoli malamu » = un bon élève : ton titre !",
            talk=talk('elder', 'Ozali moyekoli malamu!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('ln-k3a-1', 'Eteyelo: at school', "Eteyelo : à l'école", A1),
      ('ln-k3a-2', "Esengo's food stall", "L'étal d'Esengo", A2),
      ('ln-k3a-3', "Kuku: in Mama's kitchen", 'Kuku : dans la cuisine de Maman', A3),
      ('ln-k3a-4', 'Kotanga: counting to ten', "Kotanga : compter jusqu'à dix", A4),
      ('ln-k3a-5', 'Revision: the school chest', "Révision : le coffre de l'école", A5),
      ('ln-k3a-6', 'School, stall and home: a full day', "L'école, l'étal et la maison : une journée", A6),
      ('ln-k3a-7', 'The school test', "L'épreuve de l'école", A7)]

# ══ Section 2: in the classroom (Igbo: read / write, listen, I don't understand, school things) ══
A = 'ln-k3b1-'
B1 = topic(A, [
    ('Kotanga', 'To read, to count', 'Lire, compter', None, None),
    ('Kokoma', 'To write', 'Écrire', None, None),
    ('Koyekola', 'To learn', 'Apprendre', None, None),
    ('Mokanda', 'Letter, paper, document', 'Lettre, papier', None, None),
    ('Krayo', 'Pencil', 'Crayon', None, None),
    ('Liteya', 'Lesson', 'Leçon', None, None),
], [
    (1, m(None, 'The teacher says "Tanga buku." What must you do?', "L'enseignant dit « Tanga buku. » Que dois-tu faire ?", 'Read the book',
          ['Read the book', 'Close the book', 'Write a letter', 'Go home'], ['Lire le livre', 'Fermer le livre', 'Écrire une lettre', 'Rentrer'])),
    (4, school(None, 'Fungola buku na yo, tanga.', 'book', 'Open your book and read.', "Ouvre ton livre et lis.")),
    (8, school(None, 'Koma kombo na yo.', 'write', '"Koma kombo na yo" = write your name.', "« Koma kombo na yo » = écris ton nom.", board='clean')),
    (12, m(None, 'Esengo: "Nazali koyekola Lingala." What is she doing?', 'Esengo : « Nazali koyekola Lingala. » Que fait-elle ?', 'Learning Lingala',
           ['Learning Lingala', 'Cooking', 'Selling corn', 'Sleeping'], ['Elle apprend le lingala', 'Elle cuisine', 'Elle vend du maïs', 'Elle dort'],
           talk=talk('woman', 'Nazali koyekola Lingala!', True))),
    (16, m(None, 'You need something to write with. What do you ask for?', "Il te faut de quoi écrire. Que demandes-tu ?", 'Krayo', ['Krayo', 'Balo', 'Likemba', 'Nkoni'])),
])

A = 'ln-k3b2-'
B2 = topic(A, [
    ('Boyoka', 'Listen (all of you)', 'Écoutez', '"Bo-" = all of you: Boyoka = listen, everyone.', "« Bo- » = vous tous : Boyoka = écoutez."),
    ('Bokanga minoko', 'Be quiet (all of you)', 'Taisez-vous', '"Bokanga minoko" = close your mouths.', "« Bokanga minoko » = fermez vos bouches."),
    ('Botelema', 'Stand up (all of you)', 'Levez-vous', None, None),
    ('Bofanda', 'Sit down (all of you)', 'Asseyez-vous', None, None),
    ('Bosali malamu', 'Well done, all', 'Bravo à tous', '"Bosali malamu" = you (all) did well.', "« Bosali malamu » = vous avez bien fait."),
    ('Osali malamu', 'Well done (you)', 'Bravo (toi)', None, None),
], [
    (1, m(None, 'The class is noisy. The teacher says "Bokanga minoko!" What does he want?', "La classe est bruyante. L'enseignant dit « Bokanga minoko ! » Que veut-il ?", 'Silence',
          ['Silence', 'Food', 'Music', 'A story'], ['Le silence', 'À manger', 'De la musique', 'Une histoire'])),
    (5, school(None, 'Botelema!', 'stand', 'Stand up, everyone.', "Levez-vous, tout le monde.")),
    (9, school(None, 'Bofanda.', 'sit', 'Sit down, everyone.', "Asseyez-vous, tout le monde.", seated=False)),
    (13, m(None, 'You answer well. The teacher says "Osali malamu!" What do you answer?', "Tu réponds bien. L'enseignant dit « Osali malamu ! » Que réponds-tu ?", 'Matondi, Tata',
           ['Matondi, Tata', 'Osali malamu', 'Te', 'Limbisa ngai'], talk=talk('elder', 'Osali malamu!', True, 'Matondi, Tata!'))),
    (17, school(None, 'Boyoka! Lakisa tablo.', 'point', 'Listen, and point at the board.', "Écoutez, et montre le tableau.")),
])

A = 'ln-k3b3-'
B3 = topic(A, [
    ('Nayebi te', "I don't know", 'Je ne sais pas', '"Nayebi" = I know; "te" at the end makes it not.', "« Nayebi » = je sais ; « te » à la fin fait la négation."),
    ('Nayebi', 'I know', 'Je sais', None, None),
    ('Nasosoli te', 'I do not understand', 'Je ne comprends pas', None, None),
    ('Nazali na motuna', 'I have a question', "J'ai une question", '"Motuna" = a question.', "« Motuna » = une question."),
    ('Loba lisusu', 'Say it again', 'Répète', None, None),
    ('Malembe', 'Slowly', 'Doucement', None, None),
], [
    (2, m(None, 'The teacher asks a hard question. You have no idea. What do you say?', "L'enseignant pose une question difficile. Tu n'en sais rien. Que dis-tu ?", 'Nayebi te',
          ['Nayebi te', 'Nayebi', 'Osali malamu', 'Matondi'])),
    (6, m(None, 'You put up your hand to ask something. What do you say?', 'Tu lèves la main pour demander quelque chose. Que dis-tu ?', 'Tata, nazali na motuna',
          ['Tata, nazali na motuna', 'Tata, kende malamu', 'Tata, tikala malamu', 'Tata, zwa'])),
    (10, m(None, 'The teacher speaks too fast. What do you say?', "L'enseignant parle trop vite. Que dis-tu ?", 'Palado, loba lisusu malembe',
           ['Palado, loba lisusu malembe', 'Nayebi te', 'Osali malamu', 'Bokanga minoko'])),
    (14, ty(None, 'Tell the teacher you do not understand.', "Dis à l'enseignant que tu ne comprends pas.", 'Nasosoli te')),
    (18, m(None, 'Now you know the answer. What do you say?', 'Maintenant tu connais la réponse. Que dis-tu ?', 'Nayebi', ['Nayebi', 'Nayebi te', 'Nasosoli te', 'Loba lisusu'])),
])

A = 'ln-k3b4-'
B4 = topic(A, [
    ('Ozali na krayo?', 'Do you have a pencil?', 'As-tu un crayon ?', '"Ozali na" = you have (you are with).', "« Ozali na » = tu as (tu es avec)."),
    ('Nazali na yango', 'I have it', "Je l'ai", None, None),
    ('Nazali na yango te', "I don't have it", "Je ne l'ai pas", None, None),
    ('Defisa ngai', 'Lend me', 'Prête-moi', None, None),
    ('Mesa', 'Table, desk', 'Table, bureau', None, None),
    ('Ntango ya kopema', 'Break time', 'La récréation', '"Kopema" = to rest, to breathe.', "« Kopema » = se reposer, respirer."),
], [
    (1, m(None, 'Kiese: "Ozali na krayo?" What does he ask?', 'Kiese : « Ozali na krayo ? » Que demande-t-il ?', 'Do you have a pencil?',
          ['Do you have a pencil?', 'Is this your book?', 'Where is the school?', 'Are you hungry?'],
          ['As-tu un crayon ?', "C'est ton livre ?", "Où est l'école ?", 'As-tu faim ?'], talk=talk('ugo', 'Ozali na krayo?', False, 'Iyo, nazali na yango!'))),
    (5, m(None, 'You have no pencil. What do you answer?', "Tu n'as pas de crayon. Que réponds-tu ?", 'Te, nazali na yango te',
          ['Te, nazali na yango te', 'Iyo, nazali na yango', 'Nayebi', 'Osali malamu'])),
    (9, m(None, 'Esengo: "Defisa ngai krayo na yo." What does she want?', "Esengo : « Defisa ngai krayo na yo. » Que veut-elle ?", 'To borrow your pencil',
          ['To borrow your pencil', 'To buy your book', 'To sit at your desk', 'To go home'],
          ['Emprunter ton crayon', 'Acheter ton livre', "S'asseoir à ton bureau", 'Rentrer'])),
    (13, school(None, 'Ntango ya kopema! Zwa saki na yo.', 'bag', 'Break time has come: take your bag.', "C'est la récréation : prends ton sac.")),
    (17, school(None, 'Palado, pangusa tablo.', 'erase', 'Wipe the board, please.', "Efface le tableau, s'il te plaît.")),
])

B5 = revision('ln-k3b5-', [B1, B2, B3, B4])

B6 = day('ln-k3b6-', [
    (1, school(None, 'Boyoka! Botelema!', 'stand', 'Listen: stand up!', "Écoutez : levez-vous !")),
    (4, school(None, 'Bofanda, bofungola babuku.', 'book', 'Sit and open your books.', "Asseyez-vous et ouvrez vos livres.")),
    (7, m(None, 'Esengo has no pencil. What does she ask you?', "Esengo n'a pas de crayon. Que te demande-t-elle ?", 'Defisa ngai krayo',
          ['Defisa ngai krayo', 'Bokanga minoko', 'Osali malamu', 'Nayebi te'])),
    (10, school(None, 'Koma kombo na yo na tablo.', 'write', 'Write your name on the board.', "Écris ton nom au tableau.", board='clean')),
    (13, m(None, 'The teacher: "Osali malamu!" You answer:', "L'enseignant : « Osali malamu ! » Tu réponds :", 'Matondi', ['Matondi', 'Osali malamu', 'Limbisa ngai', 'Te'])),
    (16, school(None, 'Ntango ya kopema! Zwa saki na yo.', 'bag', 'Break time: take your bag.', "La récré : prends ton sac.")),
], [B1, B2, B3, B4])

B7 = boss('ln-k3b7-',
          m(None, 'The classroom test. The teacher asks a word you do not know. Best answer?', "L'épreuve de la classe. L'enseignant demande un mot que tu ne connais pas. Meilleure réponse ?",
            'Nayebi te, palado loba lisusu', ['Nayebi te, palado loba lisusu', 'Osali malamu', 'Bokanga minoko', 'Kende malamu'], talk=talk('elder', 'Nzete ezali nini?', False)),
          m(None, 'The teacher smiles: "Oyekoli malamu!" What does he say?', "L'enseignant sourit : « Oyekoli malamu ! » Que dit-il ?", 'You learned well!',
            ['You learned well!', 'You are late!', 'Go home!', 'Be quiet!'], ['Tu as bien appris !', 'Tu es en retard !', 'Rentre !', 'Tais-toi !'],
            talk=talk('elder', 'Oyekoli malamu!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('ln-k3b-1', 'Kotanga, kokoma: read and write', 'Kotanga, kokoma : lire et écrire', B1),
      ('ln-k3b-2', 'Boyoka! Bokanga minoko! Class commands', 'Boyoka ! Bokanga minoko ! Les ordres de la classe', B2),
      ('ln-k3b-3', 'Nayebi te: when you do not know', 'Nayebi te : quand tu ne sais pas', B3),
      ('ln-k3b-4', 'Ozali na krayo? School things', "Ozali na krayo ? Les affaires d'école", B4),
      ('ln-k3b-5', 'Revision: the classroom chest', 'Révision : le coffre de la classe', B5),
      ('ln-k3b-6', 'A school day', "Une journée d'école", B6),
      ('ln-k3b-7', 'The classroom test', "L'épreuve de la classe", B7)]

# ══ Section 3: numbers 11-20 and age (Igbo: counting up at the stall, afọ ole ka ị dị?, prices) ══
A = 'ln-k3c1-'
C1 = topic(A, [
    ('Zomi na moko', 'Eleven', 'Onze', '"Zomi na moko" = ten and one: eleven.', "« Zomi na moko » = dix et un : onze."),
    ('Zomi na mibale', 'Twelve', 'Douze', None, None),
    ('Zomi na misato', 'Thirteen', 'Treize', None, None),
    ('Zomi na minei', 'Fourteen', 'Quatorze', None, None),
    ('Zomi na mitano', 'Fifteen', 'Quinze', None, None),
    ('Mwambe', 'Eight', 'Huit', None, None),
], [
    (1, m(None, 'How is "eleven" made in Lingala?', 'Comment se forme « onze » en lingala ?', 'Ten and one: zomi na moko',
          ['Ten and one: zomi na moko', 'Two fives', 'A new word', 'Twenty minus nine'], ['Dix et un : zomi na moko', 'Deux cinq', 'Un mot nouveau', 'Vingt moins neuf'])),
    (5, count(None, 'Pesa ngai makemba mwambe.', 8, 'woman', 'plantain', '"Mwambe" = eight.', "« Mwambe » = huit.")),
    (9, count(None, 'Pilipili libwa, palado.', 9, 'elder', 'pepper', '"Libwa" = nine.', "« Libwa » = neuf.")),
    (13, m(None, 'What is "zomi na mibale"?', "Que vaut « zomi na mibale » ?", '12', ['12', '2', '20', '11'])),
    (17, count(None, 'Memela ngai sani zomi.', 10, 'woman', 'plate', 'Ten plates: a big family!', "Dix assiettes : une grande famille !", scene='kitchen')),
])

A = 'ln-k3c2-'
C2 = topic(A, [
    ('Zomi na motoba', 'Sixteen', 'Seize', None, None),
    ('Zomi na nsambo', 'Seventeen', 'Dix-sept', None, None),
    ('Zomi na mwambe', 'Eighteen', 'Dix-huit', None, None),
    ('Zomi na libwa', 'Nineteen', 'Dix-neuf', None, None),
    ('Ntuku mibale', 'Twenty', 'Vingt', '"Ntuku mibale" = two tens: twenty.', "« Ntuku mibale » = deux dizaines : vingt."),
    ('Nyonso', 'All, everything', 'Tout', None, None),
], [
    (2, m(None, 'Which number is "ntuku mibale"?', 'Quel nombre est « ntuku mibale » ?', '20', ['20', '12', '2', '10'])),
    (6, m(None, 'Count on: zomi na mitano, zomi na motoba, ...?', 'Continue : zomi na mitano, zomi na motoba, ... ?', 'Zomi na nsambo',
          ['Zomi na nsambo', 'Zomi na minei', 'Ntuku mibale', 'Zomi na moko'])),
    (10, m(None, 'Esengo has 19 oranges. How does she say 19?', 'Esengo a 19 oranges. Comment dit-elle 19 ?', 'Zomi na libwa',
           ['Zomi na libwa', 'Zomi na mwambe', 'Libwa', 'Ntuku mibale'])),
    (14, ty(None, 'Type "twenty" in Lingala.', 'Écris « vingt » en lingala.', 'Ntuku mibale')),
    (18, m(None, '"Biso nyonso tozali ntuku mibale." How many are you?', '« Biso nyonso tozali ntuku mibale. » Combien êtes-vous ?', '20', ['20', '12', '10', '2'],
           ex='"Biso nyonso" = all of us.', exf="« Biso nyonso » = nous tous.")),
])

A = 'ln-k3c3-'
C3 = topic(A, [
    ('Ozali na mibu boni?', 'How old are you?', 'Quel âge as-tu ?', '"Ozali na mibu boni?" = you are with how many years?', "« Ozali na mibu boni ? » = tu as combien d'années ?"),
    ('Nazali na mibu', 'I am ... years old', "J'ai ... ans", '"Nazali na mibu zomi" = I am ten.', "« Nazali na mibu zomi » = j'ai dix ans."),
    ('Mibu', 'Years', 'Ans', None, None),
    ('Mobu', 'Year', 'Année', None, None),
    ('Yaya', 'Older brother or sister', 'Grand frère, grande sœur', None, None),
    ('Leki', 'Younger brother or sister', 'Petit frère, petite sœur', None, None),
], [
    (1, m(None, 'Kiese: "Ozali na mibu boni?" What does he ask?', 'Kiese : « Ozali na mibu boni ? » Que demande-t-il ?', 'How old are you?',
          ['How old are you?', 'What is your name?', 'Where do you live?', 'How much is it?'],
          ['Quel âge as-tu ?', "Comment tu t'appelles ?", 'Où habites-tu ?', 'Combien ça coûte ?'],
          talk=talk('ugo', 'Ozali na mibu boni?', False, 'Nazali na mibu zomi na mibale!'))),
    (5, m(None, 'Kiese: "Nazali na mibu zomi na mibale." How old is he?', 'Kiese : « Nazali na mibu zomi na mibale. » Quel âge a-t-il ?', '12', ['12', '2', '20', '11'])),
    (9, ty(None, 'Say you are ten years old.', 'Dis que tu as dix ans.', 'Nazali na mibu zomi')),
    (13, m(None, 'Esengo is 14, Kiese 12. Who is the "yaya"?', 'Esengo a 14 ans, Kiese 12. Qui est le « yaya » ?', 'Esengo', ['Esengo', 'Kiese', 'Both', 'Nobody'],
           ['Esengo', 'Kiese', 'Les deux', 'Personne'], ex='"Yaya" = the older one: Esengo. Kiese is her "leki".', exf="« Yaya » = l'aînée : Esengo. Kiese est son « leki ».")),
    (17, m(None, 'Koko: "Nazali na mibu ntuku nsambo." Is he young?', 'Koko : « Nazali na mibu ntuku nsambo. » Est-il jeune ?', 'No, he is 70',
           ['No, he is 70', 'Yes, he is 7', 'Yes, he is 17', 'No, he is 20'], ['Non, il a 70 ans', 'Oui, il a 7 ans', 'Oui, il a 17 ans', 'Non, il a 20 ans'],
           ex='"Ntuku nsambo" = seven tens: seventy.', exf="« Ntuku nsambo » = sept dizaines : soixante-dix.")),
])

A = 'ln-k3c4-'
C4 = topic(A, [
    ('Mokolo ya mbotama', 'Birthday', 'Anniversaire', '"Mokolo" = day, "mbotama" = birth.', "« Mokolo » = jour, « mbotama » = naissance."),
    ('Mbotama malamu', 'Happy birthday', 'Joyeux anniversaire', None, None),
    ('Nzambe apambola yo', 'God bless you', 'Que Dieu te bénisse', '"Nzambe apambola yo" = may God bless you: said at birthdays and feasts.', "« Nzambe apambola yo » = que Dieu te bénisse : aux anniversaires et aux fêtes."),
    ('Likabo', 'Gift', 'Cadeau', None, None),
    ('Esengo', 'Joy', 'Joie', '"Esengo" = joy: it is also a name, like our Esengo.', "« Esengo » = joie : c'est aussi un prénom, comme notre Esengo."),
    ('Lelo ezali mokolo ya mbotama na ngai', 'Today is my birthday', "Aujourd'hui c'est mon anniversaire", None, None),
], [
    (1, m(None, 'Esengo: "Lelo ezali mokolo ya mbotama na ngai!" What do you say?', "Esengo : « Lelo ezali mokolo ya mbotama na ngai ! » Que dis-tu ?", 'Mbotama malamu!',
          ['Mbotama malamu!', 'Kende malamu!', 'Limbisa ngai!', 'Bokanga minoko!'], talk=talk('woman', 'Lelo ezali mokolo ya mbotama na ngai!', True, 'Matondi!'))),
    (5, m(None, 'You give Esengo a present. What is it called?', 'Tu offres un cadeau à Esengo. Comment ça se dit ?', 'Likabo', ['Likabo', 'Esengo', 'Mbotama', 'Mobu'])),
    (9, m(None, 'Esengo is 13 today. How does she say it?', "Esengo a 13 ans aujourd'hui. Comment le dit-elle ?", 'Nazali na mibu zomi na misato',
          ['Nazali na mibu zomi na misato', 'Nazali na mibu misato', 'Nazali na mibu ntuku misato', 'Nazali na mibu zomi'])),
    (13, cook(None, 'Memela bilei, ezali mokolo ya mbotama ya Esengo!', 'food', 'woman', ['plate', 'wood', 'pepper'], 'A birthday meal: bring the food.', "Un repas d'anniversaire : apporte le repas.")),
    (17, ty(None, 'Wish Esengo a happy birthday.', 'Souhaite un joyeux anniversaire à Esengo.', 'Mbotama malamu')),
])

C5 = revision('ln-k3c5-', [C1, C2, C3, C4])

C6 = day('ln-k3c6-', [
    (1, m(None, "Esengo's birthday party. Kiese asks her \"Ozali na mibu boni?\" She is 13. What does she say?", "La fête d'Esengo. Kiese lui demande « Ozali na mibu boni ? » Elle a 13 ans. Que dit-elle ?",
          'Nazali na mibu zomi na misato', ['Nazali na mibu zomi na misato', 'Nazali na mibu zomi na motoba', 'Nazali na mibu ntuku mibale', 'Nayebi te'])),
    (5, count(None, 'Memela ngai sani zomi.', 10, 'woman', 'plate', 'Ten plates for the party.', "Dix assiettes pour la fête.", scene='kitchen')),
    (9, count(None, 'Pesa ngai makemba mwambe.', 8, 'woman', 'plantain', 'Eight plantains to fry.', "Huit plantains à frire.")),
    (13, m(None, 'Everyone sings for Esengo. What do they say?', "Tout le monde chante pour Esengo. Que disent-ils ?", 'Mbotama malamu',
           ['Mbotama malamu', 'Kende malamu', 'Tikala malamu', 'Limbisa ngai'])),
    (17, m(None, '20 friends come. How many?', '20 amis viennent. Combien ?', 'Ntuku mibale', ['Ntuku mibale', 'Zomi na mibale', 'Zomi', 'Zomi na mitano'])),
], [C1, C2, C3, C4])

C7 = boss('ln-k3c7-',
          m(None, 'The numbers test. The teacher writes 15. What is it?', "L'épreuve des nombres. L'enseignant écrit 15. Qu'est-ce que c'est ?", 'Zomi na mitano',
            ['Zomi na mitano', 'Zomi na minei', 'Mitano', 'Ntuku mibale'], talk=talk('elder', 'Oyo ezali boni?', False)),
          m(None, 'The teacher: "Oyebi kotanga!" What does he say?', "L'enseignant : « Oyebi kotanga ! » Que dit-il ?", 'You know how to count!',
            ['You know how to count!', 'You are hungry!', 'Go home!', 'Close the book!'], ['Tu sais compter !', 'Tu as faim !', 'Rentre !', 'Ferme le livre !'],
            ex='"Kotanga" = to count (and to read).', exf="« Kotanga » = compter (et lire).", talk=talk('elder', 'Oyebi kotanga!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('ln-k3c-1', 'Zomi na moko: numbers 8-15', 'Zomi na moko : les nombres 8-15', C1),
      ('ln-k3c-2', 'Ntuku mibale: numbers to twenty', "Ntuku mibale : les nombres jusqu'à vingt", C2),
      ('ln-k3c-3', 'Ozali na mibu boni? How old are you?', 'Ozali na mibu boni ? Quel âge as-tu ?', C3),
      ('ln-k3c-4', 'Mbotama malamu! Birthdays', 'Mbotama malamu ! Les anniversaires', C4),
      ('ln-k3c-5', 'Revision: the numbers chest', 'Révision : le coffre des nombres', C5),
      ('ln-k3c-6', "Esengo's birthday", "L'anniversaire d'Esengo", C6),
      ('ln-k3c-7', 'The numbers test', "L'épreuve des nombres", C7)]

if __name__ == '__main__':
    lk.write(START, END, 3, {1: S1, 2: S2, 3: S3})
