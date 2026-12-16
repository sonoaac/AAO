"""Wolof stage 3, Lekkool ak marse (school and Awa's food stall): 3 sections x 7 lessons (12/15, notes/wolof-plan.md).
Mirrors IGBO stage 3 lesson for lesson:
  1 School, food and counting (classroom acts with the teacher, Awa's food stall, the kitchen, counting 1-10)
  2 In the classroom (jàng / bind, Dégluleen! Jógleen! Toogleen!, Xamuma / Dégguma, school things)
  3 Numbers 11-20 and age (fukk ak + the unit: fukk ak benn ..., ñaar fukk, Ñaata at nga am?, birthdays)
Scenes (Senegal renders, art/blender/wolof_scene.py): school, food, kitchen. Run AFTER wolof_stage2.py:
  python art/lessons/wolof_stage3.py      (sources: art/WOLOF_RESEARCH.md; every line needs native review)
Wolof numbers come BEFORE the thing; from two up the number takes -i: ñaari banaana, juróom benni banaana (6), fukki at (10 years).
6-9 = juróom (five) + 1-4; 11-19 = fukk ak (ten and) + 1-9; 20 = ñaar fukk (two tens). -leen at the end of a command = all of you."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('lk', Path(__file__).resolve().parent / 'wolof_kit.py')
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
m, ty, talk, act, WHO = lk.m, lk.ty, lk.talk, lk.act, lk.WHO
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
START, END = '  // >>> stage-3 (art/lessons/wolof_stage3.py)', '  // <<< stage-3'

# ── scene helpers (labels must match SCHOOL_ACTIONS / FOOD_ACTIONS / KITCHEN_ACTIONS, same as chichewa_stage3.py) ─────
ACT = {'sit': ('Sit down', 'Assieds-toi'), 'stand': ('Stand up', 'Lève-toi'), 'bag': ('Take your bag', 'Prends ton sac'),
       'point': ('Point at the board', 'Montre le tableau'), 'erase': ('Wipe the board', 'Efface le tableau'),
       'write': ('Write your name on the board', 'Écris ton nom au tableau'), 'book': ('Open your book', 'Ouvre ton livre')}
ORDER = list(ACT)


def school(i, line, goal, ex, exf, seated=True, board='writing', book='closed'):
    """The teacher says `line`; the learner's own character does it."""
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
A = 'wo-k3a1-'
A1 = topic(A, [
    ('Jàngalekat', 'Teacher', 'Enseignant(e)', '"Jàngalekat" = teacher: jàng = learn, jàngal = teach, -kat = the one who does it.',
     "« Jàngalekat » = enseignant : jàng = apprendre, jàngal = enseigner, -kat = celui qui le fait."),
    ('Ndongo', 'Pupil, student', 'Élève', None, None),
    ('Saku', 'Bag', 'Sac', None, None),
    ('Tablo', 'Board', 'Tableau', '"Tablo" comes from French "tableau": Wolof takes many school words from French.', "« Tablo » vient du français « tableau » : le wolof prend beaucoup de mots d'école au français."),
    ('Téere', 'Book', 'Livre', None, None),
    ('Klaas', 'Class, classroom', 'Classe', None, None),
    ('Lekkool', 'School', 'École', None, None),
], [
    (1, school(None, 'Jógleen!', 'stand', 'Class starts: "Jógleen!" = stand up (all of you). Tap yourself.',
               "La classe commence : « Jógleen ! » = levez-vous. Touche-toi.")),
    (3, m(None, 'The class greets the teacher in the morning. What do they say?', "La classe salue l'enseignant le matin. Que dit-elle ?",
          'Salaam aleekum, jàngalekat', ['Salaam aleekum, jàngalekat', 'Ba beneen yoon', 'Fanaanal jàmm', 'Déedéet'],
          ex='The class stands and greets together; the teacher answers "Maalekum salaam".',
          exf="La classe se lève et salue ensemble ; l'enseignant répond « Maalekum salaam ».")),
    (5, school(None, 'Toogleen.', 'sit', '"Toogleen" = sit down (all of you). Tap your bench.', "« Toogleen » = asseyez-vous. Touche ton banc.", seated=False)),
    (8, school(None, 'Jëlal sa saku.', 'bag', '"Jëlal" = take, "sa saku" = your bag.', "« Jëlal » = prends, « sa saku » = ton sac.")),
    (11, school(None, 'Joxoñal tablo bi.', 'point', '"Joxoñ" = point with the finger.', "« Joxoñ » = montrer du doigt.")),
    (14, school(None, 'Fompal tablo bi.', 'erase', '"Fomp" = wipe. Fetch the duster from the table.', "« Fomp » = essuyer. Va chercher la brosse.")),
    (17, school(None, 'Bindal sa tur ci tablo bi.', 'write', '"Bindal" = write, "sa tur" = your name, "ci tablo bi" = on the board.',
                "« Bindal » = écris, « sa tur » = ton nom, « ci tablo bi » = au tableau.", board='clean')),
    (20, school(None, 'Ubbil sa téere.', 'book', '"Ubbil" = open (like the door at home).', "« Ubbil » = ouvre (comme la porte à la maison).")),
])

A = 'wo-k3a2-'
A2 = topic(A, [
    ('Mboq', 'Corn, maize', 'Maïs', '"Mboq" = maize: roasted cobs are a street snack in Dakar.', "« Mboq » = maïs : grillé, c'est un en-cas de rue à Dakar."),
    ('Kaani', 'Hot pepper', 'Piment', None, None),
    ('Banaana', 'Banana', 'Banane', None, None),
    ('Xaalis', 'Money', 'Argent', None, None),
    ('Ñam', 'Food', 'Nourriture', None, None),
    ('Ñaata la?', 'How much is it?', 'Combien ça coûte ?', '"Ñaata la?" = it is how much?', "« Ñaata la ? » = c'est combien ?"),
    ('Jaay', 'To sell', 'Vendre', None, None),
], [
    (1, sell(None, 'Su la neexee, may ma mboq.', 'corn', 'woman', ['pepper', 'yam', 'plantain'],
             '"May ma mboq" = give me maize.', "« May ma mboq » = donne-moi du maïs.")),
    (4, sell(None, 'May ma kaani.', 'pepper', 'ugo', ['corn', 'yam', 'money'], '"Kaani" = hot pepper.', "« Kaani » = piment.")),
    (7, sell(None, 'Bëgg naa banaana, su la neexee.', 'plantain', 'elder', ['corn', 'pepper', 'yam'],
             '"Bëgg naa" = I want, "banaana" = banana.', "« Bëgg naa » = je veux, « banaana » = banane.")),
    (10, sell(None, 'Jëlal xaalis bi.', 'money', 'woman', ['corn', 'plantain', 'yam'], '"Jëlal xaalis bi" = take the money.', "« Jëlal xaalis bi » = prends l'argent.")),
    (13, sell(None, 'May ma ñambi bi, sama doom.', 'yam', 'elder', ['pepper', 'plantain', 'money'], '"Ñambi" = cassava (the big root on the stall).', "« Ñambi » = manioc (la grosse racine sur l'étal).")),
    (16, m(None, 'A customer asks "Ñaata la?" What does she want to know?', 'Une cliente demande « Ñaata la ? » Que veut-elle savoir ?', 'The price',
           ['The price', 'Your name', 'The time', 'The way home'], ['Le prix', 'Ton nom', "L'heure", 'Le chemin de la maison'],
           ex='"Ñaata la?" = how much is it? Senegal pays in CFA francs; people often count in dërëm (5 francs): "téeméeri dërëm" = 500 francs.',
           exf="« Ñaata la ? » = combien ? Au Sénégal on paie en francs CFA ; on compte souvent en dërëm (5 francs) : « téeméeri dërëm » = 500 francs.",
           talk=talk('woman', 'Ñaata la?', False, 'Téeméeri dërëm!'))),
    (19, sell(None, 'Jërëjëf! Jëlal xaalis bi.', 'money', 'ugo', ['corn', 'pepper', 'yam'], 'Last customer: take the money. Well done at the stall!',
              "Dernier client : prends l'argent. Bravo à l'étal !")),
])

A = 'wo-k3a3-'
A3 = topic(A, [
    ('Matt', 'Firewood', 'Bois de chauffe', None, None),
    ('Xorom', 'Salt', 'Sel', None, None),
    ('Ndab', 'Plate, dish', 'Assiette, plat', None, None),
    ('Waañ', 'Kitchen', 'Cuisine', None, None),
    ('Safara', 'Fire', 'Feu', None, None),
    ('Ñam wi ñor na', 'The food is cooked', 'Le repas est cuit', '"Ñor na" = it is cooked, it is ripe.', "« Ñor na » = c'est cuit, c'est mûr."),
    ('Kaay lekk', 'Come and eat', 'Viens manger', '"Kaay lekk" = come, eat: the call to every meal, and you never refuse it twice.', "« Kaay lekk » = viens manger : l'appel à chaque repas."),
], [
    (1, cook(None, 'Indil ma matt.', 'wood', 'woman', ['salt', 'water', 'plate'], '"Matt" = firewood, for the fire.', "« Matt » = bois de chauffe, pour le feu.")),
    (4, cook(None, 'Indil ma xorom.', 'salt', 'woman', ['pepper', 'wood', 'food'], '"Xorom" = salt.', "« Xorom » = sel.")),
    (7, cook(None, 'Indil ma kaani.', 'pepper', 'woman', ['salt', 'water', 'stand'], '"Kaani" = pepper: for the sauce.', "« Kaani » = piment : pour la sauce.")),
    (10, cook(None, 'Indil ma ndox.', 'water', 'ugo', ['wood', 'plate', 'sit'], '"Ndox" = water.', "« Ndox » = eau.")),
    (13, cook(None, 'Indil ma ndab yi.', 'plate', 'woman', ['food', 'salt', 'water'], '"Ndab yi" = the plates.', "« Ndab yi » = les assiettes.")),
    (16, cook(None, 'Ñam wi ñor na. Indil ko.', 'food', 'woman', ['plate', 'wood', 'pepper'], '"Ñam wi ñor na" = the food is cooked; "indil ko" = bring it.',
              "« Ñam wi ñor na » = le repas est cuit ; « indil ko » = apporte-le.")),
    (19, cook(None, 'Kaay lekk! Jëlal, toogal.', 'eat', 'woman', ['sit', 'stand', 'water'], '"Kaay lekk" = come and eat; "jëlal, toogal" = take it and sit.',
              "« Kaay lekk » = viens manger ; « jëlal, toogal » = prends-le et assieds-toi.")),
])

A = 'wo-k3a4-'
A4 = topic(A, [
    ('Juróom benn', 'Six', 'Six', '"Juróom benn" = five and one: six.', "« Juróom benn » = cinq et un : six."),
    ('Juróom ñaar', 'Seven', 'Sept', None, None),
    ('Juróom ñett', 'Eight', 'Huit', None, None),
    ('Juróom ñeent', 'Nine', 'Neuf', None, None),
    ('Fukk', 'Ten', 'Dix', None, None),
    ('Waññil', 'Count', 'Compte', '"Waññ" = count.', "« Waññ » = compter."),
], [
    (2, count(None, 'May ma ñaari banaana.', 2, 'woman', 'plantain', 'Ñaari banaana = two bananas. Six to nine are "five and ...": juróom benn = 6.',
              "Ñaari banaana = deux bananes. De six à neuf on dit « cinq et ... » : juróom benn = 6.")),
    (5, count(None, 'Ñetti banaana, su la neexee.', 3, 'elder', 'plantain', 'Three bananas.', "Trois bananes.")),
    (8, count(None, 'Bëgg naa ñeenti banaana.', 4, 'ugo', 'plantain', '"Ñeent" = four.', "« Ñeent » = quatre.")),
    (11, count(None, 'Indil ma juróomi ndab.', 5, 'woman', 'plate', 'Five plates for the family dinner: juróomi ndab.',
               "Cinq assiettes pour le dîner : juróomi ndab.", scene='kitchen')),
    (14, count(None, 'May ma juróom benni banaana.', 6, 'elder', 'plantain', '"Juróom benn" = five and one: six.', "« Juróom benn » = cinq et un : six.")),
    (17, count(None, 'Juróom ñaari banaana, sama doom!', 7, 'ugo', 'plantain', '"Juróom ñaar" = five and two: seven.', "« Juróom ñaar » = cinq et deux : sept.")),
    (20, count(None, 'Fukki banaana, su la neexee.', 10, 'woman', 'plantain', '"Fukk" = ten. You can count to ten!', "« Fukk » = dix. Tu sais compter jusqu'à dix !")),
])

A5 = revision('wo-k3a5-', [A1, A2, A3, A4])

A6 = day('wo-k3a6-', [
    (1, school(None, 'Jógleen! Salaam aleekum!', 'stand', 'Morning at school: stand up for the teacher.', "Le matin à l'école : lève-toi pour l'enseignant.")),
    (4, school(None, 'Ubbil sa téere.', 'book', 'Open your book.', "Ouvre ton livre.")),
    (7, sell(None, 'May ma mboq.', 'corn', 'ugo', ['pepper', 'yam', 'plantain'], "After school, at Awa's stall.", "Après l'école, à l'étal d'Awa.")),
    (10, sell(None, 'Jëlal xaalis bi.', 'money', 'ugo', ['corn', 'pepper', 'yam'], 'Take the money.', "Prends l'argent.")),
    (12, count(None, 'May ma ñetti banaana.', 3, 'elder', 'plantain', 'Three bananas.', "Trois bananes.")),
    (15, cook(None, 'Indil ma matt.', 'wood', 'woman', ['salt', 'water', 'plate'], 'Home: the fire needs firewood.', "À la maison : le feu a besoin de bois.")),
    (17, count(None, 'Ñeent lanu. Indil ma ñeenti ndab.', 4, 'woman', 'plate', '"Ñeent lanu" = we are four.', "« Ñeent lanu » = nous sommes quatre.", scene='kitchen')),
    (20, cook(None, 'Kaay lekk! Jëlal, toogal.', 'eat', 'woman', ['sit', 'stand', 'water'], 'Dinner: come and eat!', "Le dîner : viens manger !")),
], [A1, A2, A3, A4])

A7 = boss('wo-k3a7-',
          m(None, 'The school test. The teacher: "Waññil li ko dale benn ba fukk." What must you do?', "L'épreuve de l'école. L'enseignant : « Waññil li ko dale benn ba fukk. » Que dois-tu faire ?",
            'Count from one to ten', ['Count from one to ten', 'Write your name', 'Go home', 'Sit down'],
            ['Compter de un à dix', 'Écrire ton nom', 'Rentrer', "T'asseoir"],
            ex='"Waññil" = count, "dale ... ba" = from ... to.', exf="« Waññil » = compte, « dale ... ba » = de ... à.",
            talk=talk('elder', 'Waññil li ko dale benn ba fukk.', False, 'Baax na!')),
          m(None, 'The teacher: "Ndongo bu baax nga!" What are you?', "L'enseignant : « Ndongo bu baax nga ! » Que es-tu ?", 'A good student',
            ['A good student', 'A late student', 'A teacher', 'A trader'], ['Un bon élève', 'Un élève en retard', 'Un enseignant', 'Un commerçant'],
            ex='"Ndongo bu baax" = a good student: your title for this stage!', exf="« Ndongo bu baax » = un bon élève : ton titre !",
            talk=talk('elder', 'Ndongo bu baax nga!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('wo-k3a-1', 'Lekkool: at school', "Lekkool : à l'école", A1),
      ('wo-k3a-2', "Awa's food stall", "L'étal d'Awa", A2),
      ('wo-k3a-3', 'Waañ: in the kitchen', 'Waañ : dans la cuisine', A3),
      ('wo-k3a-4', 'Waññ: counting to ten', "Waññ : compter jusqu'à dix", A4),
      ('wo-k3a-5', 'Revision: the school chest', "Révision : le coffre de l'école", A5),
      ('wo-k3a-6', 'School, stall and home: a full day', "L'école, l'étal et la maison : une journée", A6),
      ('wo-k3a-7', 'The school test', "L'épreuve de l'école", A7)]

# ══ Section 2: in the classroom (Igbo: read / write, listen, I don't understand, school things) ══
A = 'wo-k3b1-'
B1 = topic(A, [
    ('Jàng', 'To read, to learn', 'Lire, apprendre', '"Jàng" = read, and also learn, study.', "« Jàng » = lire, et aussi apprendre, étudier."),
    ('Bind', 'To write', 'Écrire', None, None),
    ('Jàngal', 'To teach', 'Enseigner', None, None),
    ('Araf', 'Letter (of the alphabet)', "Lettre (de l'alphabet)", None, None),
    ('Kereyo', 'Pencil', 'Crayon', None, None),
    ('Njàng', 'Study, lesson', 'Étude, leçon', None, None),
], [
    (1, m(None, 'The teacher says "Jàngal téere bi." What must you do?', "L'enseignant dit « Jàngal téere bi. » Que dois-tu faire ?", 'Read the book',
          ['Read the book', 'Close the book', 'Write a letter', 'Go home'], ['Lire le livre', 'Fermer le livre', 'Écrire une lettre', 'Rentrer'],
          ex='"Jàngal" here = read it (jàng + -al). The same word also means teach: listen to who says it.',
          exf="« Jàngal » ici = lis-le (jàng + -al). Le même mot veut aussi dire enseigner : écoute qui le dit.")),
    (4, school(None, 'Ubbil sa téere, jàngal.', 'book', 'Open your book and read.', "Ouvre ton livre et lis.")),
    (8, school(None, 'Bindal sa tur.', 'write', '"Bindal sa tur" = write your name.', "« Bindal sa tur » = écris ton nom.", board='clean')),
    (12, m(None, 'Awa: "Maa ngi jàng wolof." What is she doing?', 'Awa : « Maa ngi jàng wolof. » Que fait-elle ?', 'Learning Wolof',
           ['Learning Wolof', 'Cooking', 'Selling maize', 'Sleeping'], ['Elle apprend le wolof', 'Elle cuisine', 'Elle vend du maïs', 'Elle dort'],
           talk=talk('woman', 'Maa ngi jàng wolof!', True))),
    (16, m(None, 'You need something to write with. What do you ask for?', "Il te faut de quoi écrire. Que demandes-tu ?", 'Kereyo', ['Kereyo', 'Bal', 'Banaana', 'Matt'])),
])

A = 'wo-k3b2-'
B2 = topic(A, [
    ('Dégluleen', 'Listen (all of you)', 'Écoutez', '"-leen" at the end = all of you: déglul = listen, dégluleen = listen, everyone.', "« -leen » à la fin = vous tous : déglul = écoute, dégluleen = écoutez."),
    ('Noppileen', 'Be quiet (all of you)', 'Taisez-vous', '"Noppi" = be silent.', "« Noppi » = se taire."),
    ('Jógleen', 'Stand up (all of you)', 'Levez-vous', None, None),
    ('Toogleen', 'Sit down (all of you)', 'Asseyez-vous', None, None),
    ('Def ngeen ko bu baax', 'Well done (all of you)', 'Bravo (à tous)', '"Def ngeen ko bu baax" = you (all) did it well.', "« Def ngeen ko bu baax » = vous l'avez bien fait."),
    ('Def nga ko bu baax', 'Well done (to one)', 'Bravo (à un seul)', None, None),
], [
    (1, m(None, 'The class is noisy. The teacher says "Noppileen!" What does he want?', "La classe est bruyante. L'enseignant dit « Noppileen ! » Que veut-il ?", 'Silence',
          ['Silence', 'Food', 'Music', 'A story'], ['Le silence', 'À manger', 'De la musique', 'Une histoire'])),
    (5, school(None, 'Jógleen!', 'stand', 'Stand up, everyone.', "Levez-vous, tout le monde.")),
    (9, school(None, 'Toogleen.', 'sit', 'Sit down, everyone.', "Asseyez-vous, tout le monde.", seated=False)),
    (13, m(None, 'You answer well. The teacher says "Def nga ko bu baax!" What do you answer?', "Tu réponds bien. L'enseignant dit « Def nga ko bu baax ! » Que réponds-tu ?", 'Jërëjëf, jàngalekat',
           ['Jërëjëf, jàngalekat', 'Def nga ko bu baax', 'Déedéet', 'Baal ma'], talk=talk('elder', 'Def nga ko bu baax!', True, 'Jërëjëf, jàngalekat!'))),
    (17, school(None, 'Dégluleen! Joxoñal tablo bi.', 'point', 'Listen, and point at the board.', "Écoutez, et montre le tableau.")),
])

A = 'wo-k3b3-'
B3 = topic(A, [
    ('Xamuma', "I don't know", 'Je ne sais pas', '"Xam naa" = I know; "xamuma" = I do not know (-uma at the end = I ... not).', "« Xam naa » = je sais ; « xamuma » = je ne sais pas (-uma à la fin = je ne ... pas)."),
    ('Xam naa', 'I know', 'Je sais', None, None),
    ('Dégguma', "I don't understand", 'Je ne comprends pas', '"Dégg" = hear, understand; "dégguma" = I do not understand.', "« Dégg » = entendre, comprendre ; « dégguma » = je ne comprends pas."),
    ('Am naa laaj', 'I have a question', "J'ai une question", '"Laaj" = ask, and a question.', "« Laaj » = demander, et une question."),
    ('Waxaat ko', 'Say it again', 'Répète-le', '"Wax" = say, "-aat" = again.', "« Wax » = dire, « -aat » = encore."),
    ('Ndànk', 'Slowly', 'Doucement', None, None),
], [
    (2, m(None, 'The teacher asks a hard question. You have no idea. What do you say?', "L'enseignant pose une question difficile. Tu n'en sais rien. Que dis-tu ?", 'Xamuma',
          ['Xamuma', 'Xam naa', 'Def nga ko bu baax', 'Jërëjëf'])),
    (6, m(None, 'You put up your hand to ask something. What do you say?', 'Tu lèves la main pour demander quelque chose. Que dis-tu ?', 'Jàngalekat, am naa laaj',
          ['Jàngalekat, am naa laaj', 'Jàngalekat, ba beneen yoon', 'Jàngalekat, fanaanal jàmm', 'Jàngalekat, jëlal'])),
    (10, m(None, 'The teacher speaks too fast. What do you say?', "L'enseignant parle trop vite. Que dis-tu ?", 'Su la neexee, waxaat ko ndànk',
           ['Su la neexee, waxaat ko ndànk', 'Xamuma', 'Def nga ko bu baax', 'Noppileen'])),
    (14, ty(None, 'Tell the teacher you do not understand.', "Dis à l'enseignant que tu ne comprends pas.", 'Dégguma')),
    (18, m(None, 'Now you know the answer. What do you say?', 'Maintenant tu connais la réponse. Que dis-tu ?', 'Xam naa', ['Xam naa', 'Xamuma', 'Dégguma', 'Waxaat ko'])),
])

A = 'wo-k3b4-'
B4 = topic(A, [
    ('Am nga kereyo?', 'Do you have a pencil?', 'As-tu un crayon ?', '"Am nga" = you have; the voice going up makes it a question.', "« Am nga » = tu as ; la voix qui monte en fait une question."),
    ('Am naa ko', 'I have it', "Je l'ai", None, None),
    ('Amuma', "I don't have (any)", "Je n'en ai pas", None, None),
    ('Abal ma', 'Lend me', 'Prête-moi', None, None),
    ('Taabal', 'Table, desk', 'Table, bureau', None, None),
    ('Waxtu noflaay', 'Break time', 'La récréation', '"Waxtu" = time, hour; "noflaay" = resting.', "« Waxtu » = moment, heure ; « noflaay » = repos."),
], [
    (1, m(None, 'Moodu: "Am nga kereyo?" What does he ask?', 'Moodu : « Am nga kereyo ? » Que demande-t-il ?', 'Do you have a pencil?',
          ['Do you have a pencil?', 'Is this your book?', 'Where is the school?', 'Are you hungry?'],
          ['As-tu un crayon ?', "C'est ton livre ?", "Où est l'école ?", 'As-tu faim ?'], talk=talk('ugo', 'Am nga kereyo?', False, 'Waaw, am naa ko!'))),
    (5, m(None, 'You have no pencil. What do you answer?', "Tu n'as pas de crayon. Que réponds-tu ?", 'Déedéet, amuma',
          ['Déedéet, amuma', 'Waaw, am naa ko', 'Xam naa', 'Def nga ko bu baax'])),
    (9, m(None, 'Awa: "Abal ma sa kereyo." What does she want?', "Awa : « Abal ma sa kereyo. » Que veut-elle ?", 'To borrow your pencil',
          ['To borrow your pencil', 'To buy your book', 'To sit at your desk', 'To go home'],
          ['Emprunter ton crayon', 'Acheter ton livre', "S'asseoir à ton bureau", 'Rentrer'])),
    (13, school(None, 'Waxtu noflaay! Jëlal sa saku.', 'bag', 'Break time has come: take your bag.', "C'est la récréation : prends ton sac.")),
    (17, school(None, 'Su la neexee, fompal tablo bi.', 'erase', 'Wipe the board, please.', "Efface le tableau, s'il te plaît.")),
])

B5 = revision('wo-k3b5-', [B1, B2, B3, B4])

B6 = day('wo-k3b6-', [
    (1, school(None, 'Dégluleen! Jógleen!', 'stand', 'Listen: stand up!', "Écoutez : levez-vous !")),
    (4, school(None, 'Toogleen, ubbileen seen téere.', 'book', 'Sit and open your books.', "Asseyez-vous et ouvrez vos livres.")),
    (7, m(None, 'Awa has no pencil. What does she ask you?', "Awa n'a pas de crayon. Que te demande-t-elle ?", 'Abal ma kereyo',
          ['Abal ma kereyo', 'Noppileen', 'Def nga ko bu baax', 'Xamuma'])),
    (10, school(None, 'Bindal sa tur ci tablo bi.', 'write', 'Write your name on the board.', "Écris ton nom au tableau.", board='clean')),
    (13, m(None, 'The teacher: "Def nga ko bu baax!" You answer:', "L'enseignant : « Def nga ko bu baax ! » Tu réponds :", 'Jërëjëf', ['Jërëjëf', 'Def nga ko bu baax', 'Baal ma', 'Déedéet'])),
    (16, school(None, 'Waxtu noflaay! Jëlal sa saku.', 'bag', 'Break time: take your bag.', "La récré : prends ton sac.")),
], [B1, B2, B3, B4])

B7 = boss('wo-k3b7-',
          m(None, 'The classroom test. The teacher asks a word you do not know. Best answer?', "L'épreuve de la classe. L'enseignant demande un mot que tu ne connais pas. Meilleure réponse ?",
            'Xamuma, waxaat ko', ['Xamuma, waxaat ko', 'Def nga ko bu baax', 'Noppileen', 'Ba beneen yoon'], talk=talk('elder', 'Lan mooy golo?', False)),
          m(None, 'The teacher smiles: "Jàng nga bu baax!" What does he say?', "L'enseignant sourit : « Jàng nga bu baax ! » Que dit-il ?", 'You learned well!',
            ['You learned well!', 'You are late!', 'Go home!', 'Be quiet!'], ['Tu as bien appris !', 'Tu es en retard !', 'Rentre !', 'Tais-toi !'],
            talk=talk('elder', 'Jàng nga bu baax!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('wo-k3b-1', 'Jàng, bind: read and write', 'Jàng, bind : lire et écrire', B1),
      ('wo-k3b-2', 'Dégluleen! Noppileen! Class commands', 'Dégluleen ! Noppileen ! Les ordres de la classe', B2),
      ('wo-k3b-3', 'Xamuma: when you do not know', 'Xamuma : quand tu ne sais pas', B3),
      ('wo-k3b-4', 'Am nga kereyo? School things', "Am nga kereyo ? Les affaires d'école", B4),
      ('wo-k3b-5', 'Revision: the classroom chest', 'Révision : le coffre de la classe', B5),
      ('wo-k3b-6', 'A school day', "Une journée d'école", B6),
      ('wo-k3b-7', 'The classroom test', "L'épreuve de la classe", B7)]

# ══ Section 3: numbers 11-20 and age (Igbo: counting up at the stall, afọ ole ka ị dị?, prices) ══
A = 'wo-k3c1-'
C1 = topic(A, [
    ('Fukk ak benn', 'Eleven', 'Onze', '"Fukk ak benn" = ten and one: eleven.', "« Fukk ak benn » = dix et un : onze."),
    ('Fukk ak ñaar', 'Twelve', 'Douze', None, None),
    ('Fukk ak ñett', 'Thirteen', 'Treize', None, None),
    ('Fukk ak ñeent', 'Fourteen', 'Quatorze', None, None),
    ('Fukk ak juróom', 'Fifteen', 'Quinze', None, None),
    ('Juróom ñett', 'Eight', 'Huit', None, None),
], [
    (1, m(None, 'How is "eleven" made in Wolof?', 'Comment se forme « onze » en wolof ?', 'Ten and one: fukk ak benn',
          ['Ten and one: fukk ak benn', 'Two fives', 'A new word', 'Twenty minus nine'], ['Dix et un : fukk ak benn', 'Deux cinq', 'Un mot nouveau', 'Vingt moins neuf'])),
    (5, count(None, 'May ma juróom ñetti banaana.', 8, 'woman', 'plantain', '"Juróom ñett" = five and three: eight.', "« Juróom ñett » = cinq et trois : huit.")),
    (9, count(None, 'Juróom ñeenti banaana, su la neexee.', 9, 'elder', 'plantain', '"Juróom ñeent" = five and four: nine.', "« Juróom ñeent » = cinq et quatre : neuf.")),
    (13, m(None, 'What is "fukk ak ñaar"?', "Que vaut « fukk ak ñaar » ?", '12', ['12', '2', '20', '11'])),
    (17, count(None, 'Indil ma fukki ndab.', 10, 'woman', 'plate', 'Ten plates: a big family!', "Dix assiettes : une grande famille !", scene='kitchen')),
])

A = 'wo-k3c2-'
C2 = topic(A, [
    ('Fukk ak juróom benn', 'Sixteen', 'Seize', None, None),
    ('Fukk ak juróom ñaar', 'Seventeen', 'Dix-sept', None, None),
    ('Fukk ak juróom ñett', 'Eighteen', 'Dix-huit', None, None),
    ('Fukk ak juróom ñeent', 'Nineteen', 'Dix-neuf', None, None),
    ('Ñaar fukk', 'Twenty', 'Vingt', '"Ñaar fukk" = two tens: twenty.', "« Ñaar fukk » = deux dizaines : vingt."),
    ('Ñun ñépp', 'All of us', 'Nous tous', None, None),
    ('Limu', 'Number', 'Nombre', None, None),
], [
    (2, m(None, 'Which number is "ñaar fukk"?', 'Quel nombre est « ñaar fukk » ?', '20', ['20', '12', '2', '10'])),
    (6, m(None, 'Count on: fukk ak juróom, fukk ak juróom benn, ...?', 'Continue : fukk ak juróom, fukk ak juróom benn, ... ?', 'Fukk ak juróom ñaar',
          ['Fukk ak juróom ñaar', 'Fukk ak ñeent', 'Ñaar fukk', 'Fukk ak benn'])),
    (10, m(None, 'Awa has 19 oranges. How does she say 19?', 'Awa a 19 oranges. Comment dit-elle 19 ?', 'Fukk ak juróom ñeent',
           ['Fukk ak juróom ñeent', 'Fukk ak juróom ñett', 'Juróom ñeent', 'Ñaar fukk'])),
    (14, m(None, 'Moodu counts 20 mangoes on the tree. How does he say 20?', "Moodu compte 20 mangues sur l'arbre. Comment dit-il 20 ?", 'Ñaar fukk',
           ['Ñaar fukk', 'Fukk ak ñaar', 'Ñaar', 'Fukk'])),
    (18, m(None, '"Ñun ñépp, ñaar fukk lanu." How many are you?', '« Ñun ñépp, ñaar fukk lanu. » Combien êtes-vous ?', '20', ['20', '12', '10', '2'],
           ex='"Ñun ñépp" = all of us, "... lanu" = we are ....', exf="« Ñun ñépp » = nous tous, « ... lanu » = nous sommes ....")),
])

A = 'wo-k3c3-'
C3 = topic(A, [
    ('Ñaata at nga am?', 'How old are you?', 'Quel âge as-tu ?', '"Ñaata at nga am?" = how many years do you have?', "« Ñaata at nga am ? » = combien d'années as-tu ?"),
    ('Am naa ... at', 'I am ... years old', "J'ai ... ans", '"Am naa fukki at" = I am ten. The number comes before at: fukk ak ñaari at = 12 years.',
     "« Am naa fukki at » = j'ai dix ans. Le nombre vient avant at : fukk ak ñaari at = 12 ans."),
    ('At', 'Year, years', 'Année, ans', None, None),
    ('Mag', 'The older one', "L'aîné", None, None),
    ('Rakk', 'The younger one (sibling)', 'Le cadet', None, None),
    ('Ndaw', 'Young, small', 'Jeune, petit', None, None),
], [
    (1, m(None, 'Moodu: "Ñaata at nga am?" What does he ask?', 'Moodu : « Ñaata at nga am ? » Que demande-t-il ?', 'How old are you?',
          ['How old are you?', 'What is your name?', 'Where do you live?', 'How much is it?'],
          ['Quel âge as-tu ?', "Comment tu t'appelles ?", 'Où habites-tu ?', 'Combien ça coûte ?'],
          talk=talk('ugo', 'Ñaata at nga am?', False, 'Am naa fukk ak ñaari at!'))),
    (5, m(None, 'Moodu: "Am naa fukk ak ñaari at." How old is he?', 'Moodu : « Am naa fukk ak ñaari at. » Quel âge a-t-il ?', '12', ['12', '2', '20', '11'])),
    (9, ty(None, 'Say you are ten years old.', 'Dis que tu as dix ans.', 'Am naa fukki at')),
    (13, m(None, 'Awa is 14, Moodu 12. Who is the "mag"?', 'Awa a 14 ans, Moodu 12. Qui est le « mag » ?', 'Awa', ['Awa', 'Moodu', 'Both', 'Nobody'],
           ['Awa', 'Moodu', 'Les deux', 'Personne'], ex='"Mag" = the older one: Awa. Moodu is her "rakk", the younger one.',
           exf="« Mag » = l'aînée : Awa. Moodu est son « rakk », le cadet.")),
    (17, m(None, 'Maam Ndiaye: "Am naa juróom ñaar fukki at." Is he young?', 'Maam Ndiaye : « Am naa juróom ñaar fukki at. » Est-il jeune ?', 'No, he is 70',
           ['No, he is 70', 'Yes, he is 7', 'Yes, he is 17', 'No, he is 20'], ['Non, il a 70 ans', 'Oui, il a 7 ans', 'Oui, il a 17 ans', 'Non, il a 20 ans'],
           ex='"Juróom ñaar fukk" = (five and two) tens: seventy.', exf="« Juróom ñaar fukk » = (cinq et deux) dizaines : soixante-dix.")),
])

A = 'wo-k3c4-'
C4 = topic(A, [
    ('Bésu juddu', 'Birthday', 'Anniversaire', '"Bés" = day, "juddu" = be born: the day of being born.', "« Bés » = jour, « juddu » = naître : le jour de la naissance."),
    ('Yàlla na nga gudd fan', 'May you live long', 'Longue vie à toi', '"Gudd fan" = long days: the blessing for a birthday or a new year.', "« Gudd fan » = de longs jours : la bénédiction pour un anniversaire ou un nouvel an."),
    ('Yàlla na la Yàlla barkeel', 'God bless you', 'Que Dieu te bénisse', None, None),
    ('Maye', 'Gift', 'Cadeau', '"Maye" = a gift: from may = give.', "« Maye » = cadeau : de may = donner."),
    ('Mbég', 'Joy', 'Joie', None, None),
    ('Tey mooy sama bésu juddu', 'Today is my birthday', "Aujourd'hui c'est mon anniversaire", None, None),
], [
    (1, m(None, 'Awa: "Tey mooy sama bésu juddu!" What do you say?', "Awa : « Tey mooy sama bésu juddu ! » Que dis-tu ?", 'Yàlla na nga gudd fan!',
          ['Yàlla na nga gudd fan!', 'Ba beneen yoon!', 'Baal ma!', 'Noppileen!'], talk=talk('woman', 'Tey mooy sama bésu juddu!', True, 'Jërëjëf!'))),
    (5, m(None, 'You give Awa a present. What is it called?', 'Tu offres un cadeau à Awa. Comment ça se dit ?', 'Maye', ['Maye', 'Mbég', 'At', 'Limu'])),
    (9, m(None, 'Awa is 13 today. How does she say it?', "Awa a 13 ans aujourd'hui. Comment le dit-elle ?", 'Am naa fukk ak ñetti at',
          ['Am naa fukk ak ñetti at', 'Am naa ñetti at', 'Am naa fanweeri at', 'Am naa fukki at'])),
    (13, cook(None, 'Indil ñam wi, mbég la!', 'food', 'woman', ['plate', 'wood', 'pepper'], 'A birthday meal: bring the food ("mbég la" = it is a joy).',
              "Un repas d'anniversaire : apporte le repas (« mbég la » = c'est la joie).")),
    (17, ty(None, 'Wish Awa a long life for her birthday.', 'Souhaite longue vie à Awa pour son anniversaire.', 'Yàlla na nga gudd fan')),
])

C5 = revision('wo-k3c5-', [C1, C2, C3, C4])

C6 = day('wo-k3c6-', [
    (1, m(None, "Awa's birthday party. Moodu asks her \"Ñaata at nga am?\" She is 13. What does she say?", "La fête d'Awa. Moodu lui demande « Ñaata at nga am ? » Elle a 13 ans. Que dit-elle ?",
          'Am naa fukk ak ñetti at', ['Am naa fukk ak ñetti at', 'Am naa fukk ak juróom benni at', 'Am naa ñaar fukki at', 'Xamuma'])),
    (5, count(None, 'Indil ma fukki ndab.', 10, 'woman', 'plate', 'Ten plates for the party.', "Dix assiettes pour la fête.", scene='kitchen')),
    (9, count(None, 'May ma juróom ñetti banaana.', 8, 'woman', 'plantain', 'Eight bananas for the party.', "Huit bananes pour la fête.")),
    (13, m(None, 'Everyone blesses Awa. What do they say?', "Tout le monde bénit Awa. Que disent-ils ?", 'Yàlla na nga gudd fan',
           ['Yàlla na nga gudd fan', 'Ba beneen yoon', 'Fanaanal jàmm', 'Baal ma'])),
    (17, m(None, '20 friends come. How many?', '20 amis viennent. Combien ?', 'Ñaar fukk', ['Ñaar fukk', 'Fukk ak ñaar', 'Fukk', 'Fukk ak juróom'])),
], [C1, C2, C3, C4])

C7 = boss('wo-k3c7-',
          m(None, 'The numbers test. The teacher writes 15. What is it?', "L'épreuve des nombres. L'enseignant écrit 15. Qu'est-ce que c'est ?", 'Fukk ak juróom',
            ['Fukk ak juróom', 'Fukk ak ñeent', 'Juróom', 'Ñaar fukk'], talk=talk('elder', 'Limu bii, lan la?', False)),
          m(None, 'The teacher: "Xam nga waññ!" What does he say?', "L'enseignant : « Xam nga waññ ! » Que dit-il ?", 'You know how to count!',
            ['You know how to count!', 'You are hungry!', 'Go home!', 'Close the book!'], ['Tu sais compter !', 'Tu as faim !', 'Rentre !', 'Ferme le livre !'],
            ex='"Xam nga" = you know, "waññ" = count.', exf="« Xam nga » = tu sais, « waññ » = compter.", talk=talk('elder', 'Xam nga waññ!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('wo-k3c-1', 'Fukk ak benn: numbers 8-15', 'Fukk ak benn : les nombres 8-15', C1),
      ('wo-k3c-2', 'Ñaar fukk: numbers to twenty', "Ñaar fukk : les nombres jusqu'à vingt", C2),
      ('wo-k3c-3', 'Ñaata at nga am? How old are you?', 'Ñaata at nga am ? Quel âge as-tu ?', C3),
      ('wo-k3c-4', 'Bésu juddu: birthdays', 'Bésu juddu : les anniversaires', C4),
      ('wo-k3c-5', 'Revision: the numbers chest', 'Révision : le coffre des nombres', C5),
      ('wo-k3c-6', "Awa's birthday", "L'anniversaire d'Awa", C6),
      ('wo-k3c-7', 'The numbers test', "L'épreuve des nombres", C7)]

if __name__ == '__main__':
    lk.write(START, END, 3, {1: S1, 2: S2, 3: S3})
