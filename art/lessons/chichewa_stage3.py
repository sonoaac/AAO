"""Chichewa stage 3, Sukulu ndi msika (school and Chikondi's food stall): 3 sections x 7 lessons (12/14, notes/chichewa-plan.md).
Mirrors IGBO stage 3 lesson for lesson:
  1 School, food and counting (classroom acts with the teacher, Chikondi's food stall, the kitchen, counting 1-10)
  2 In the classroom (kuwerenga / kulemba, Tamverani! Imirirani! Khalani pansi!, Sindikudziwa / Sindikumva, school things)
  3 Numbers 11-20 and age (khumi ndi + the unit: khumi ndi imodzi ..., makumi awiri, Muli ndi zaka zingati?, Tsiku lobadwa labwino!)
Scenes (Malawi renders, art/blender/chichewa_scene.py): school, food, kitchen. Run AFTER chichewa_stage2.py:
  python art/lessons/chichewa_stage3.py      (sources: art/CHICHEWA_RESEARCH.md; every line needs native review)
Chichewa numbers come AFTER the thing and AGREE with it. The things counted here (nthochi bananas, mbale plates, zaka years,
ndalama money) all take the same forms: imodzi, ziwiri, zitatu, zinayi, zisanu; 6-9 = zisanu ndi (five and) + 1-4; khumi = 10."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('lk', Path(__file__).resolve().parent / 'chichewa_kit.py')
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
m, ty, talk, act, WHO = lk.m, lk.ty, lk.talk, lk.act, lk.WHO
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
START, END = '  // >>> stage-3 (art/lessons/chichewa_stage3.py)', '  // <<< stage-3'

# ── scene helpers (labels must match SCHOOL_ACTIONS / FOOD_ACTIONS / KITCHEN_ACTIONS, same as shona_stage3.py) ─────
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
A = 'ny-k3a1-'
A1 = topic(A, [
    ('Mphunzitsi', 'Teacher', 'Enseignant(e)', '"Mphunzitsi" = teacher: from kuphunzitsa = to teach. Pupils say "aphunzitsi" to show respect.',
     "« Mphunzitsi » = enseignant : de kuphunzitsa = enseigner. Les élèves disent « aphunzitsi » par respect."),
    ('Wophunzira', 'Student', 'Élève', '"Wophunzira" = student: from kuphunzira = to learn.', "« Wophunzira » = élève : de kuphunzira = apprendre."),
    ('Chikwama', 'Bag', 'Sac', None, None),
    ('Bolodi', 'Board', 'Tableau', None, None),
    ('Buku', 'Book', 'Livre', None, None),
    ('Choko', 'Chalk', 'Craie', None, None),
    ('Kalasi', 'Class, classroom', 'Classe', None, None),
], [
    (1, school(None, 'Imirirani!', 'stand', 'Class starts: "Imirirani!" = stand up (all of you). Tap yourself.',
               "La classe commence : « Imirirani ! » = levez-vous. Touche-toi.")),
    (3, m(None, 'The class greets the teacher in the morning. What do they say?', "La classe salue l'enseignant le matin. Que dit-elle ?",
          'Mwadzuka bwanji, aphunzitsi', ['Mwadzuka bwanji, aphunzitsi', 'Pitani bwino', 'Tsalani bwino', 'Ayi'],
          ex='"Mwadzuka bwanji, aphunzitsi" = good morning, teacher. The class says it together, standing.',
          exf="« Mwadzuka bwanji, aphunzitsi » = bonjour, maître. Toute la classe le dit, debout.")),
    (5, school(None, 'Khalani pansi.', 'sit', '"Khalani pansi" = sit down (all of you). Tap your bench.', "« Khalani pansi » = asseyez-vous. Touche ton banc.", seated=False)),
    (8, school(None, 'Tenga chikwama chako.', 'bag', '"Tenga" = take, "chikwama chako" = your bag.', "« Tenga » = prends, « chikwama chako » = ton sac.")),
    (11, school(None, 'Loza bolodi.', 'point', '"Loza" = point at.', "« Loza » = montre du doigt.")),
    (14, school(None, 'Fufuta bolodi.', 'erase', '"Fufuta" = wipe off. Fetch the duster from the table.', "« Fufuta » = efface. Va chercher la brosse.")),
    (17, school(None, 'Lemba dzina lako pa bolodi.', 'write', '"Lemba" = write, "dzina lako" = your name, "pa bolodi" = on the board.',
                "« Lemba » = écris, « dzina lako » = ton nom, « pa bolodi » = au tableau.", board='clean')),
    (20, school(None, 'Tsegula buku lako.', 'book', '"Tsegula" = open (like the door at home).', "« Tsegula » = ouvre (comme la porte à la maison).")),
])

A = 'ny-k3a2-'
A2 = topic(A, [
    ('Chimanga', 'Corn, maize', 'Maïs', '"Chimanga" = maize: the flour makes nsima, and roasted cobs are a roadside snack.', "« Chimanga » = maïs : sa farine fait la nsima, et grillé c'est un en-cas."),
    ('Tsabola', 'Pepper', 'Piment', None, None),
    ('Nthochi', 'Banana', 'Banane', None, None),
    ('Ndalama', 'Money', 'Argent', None, None),
    ('Chakudya', 'Food', 'Nourriture', None, None),
    ('Ndi zingati?', 'How much is it?', 'Combien ça coûte ?', '"Ndi zingati?" = it is how many? How much?', "« Ndi zingati ? » = c'est combien ?"),
    ('Kugulitsa', 'To sell', 'Vendre', None, None),
], [
    (1, sell(None, 'Chonde, ndipatseni chimanga.', 'corn', 'woman', ['pepper', 'yam', 'plantain'],
             '"Ndipatseni chimanga" = give me maize.', "« Ndipatseni chimanga » = donnez-moi du maïs.")),
    (4, sell(None, 'Ndipatseni tsabola.', 'pepper', 'ugo', ['corn', 'yam', 'money'], '"Tsabola" = pepper.', "« Tsabola » = piment.")),
    (7, sell(None, 'Ndikufuna nthochi, chonde.', 'plantain', 'elder', ['corn', 'pepper', 'yam'],
             '"Ndikufuna" = I want, "nthochi" = banana.', "« Ndikufuna » = je veux, « nthochi » = banane.")),
    (10, sell(None, 'Landirani ndalama.', 'money', 'woman', ['corn', 'plantain', 'yam'], '"Landirani ndalama" = take the money.', "« Landirani ndalama » = prenez l'argent.")),
    (13, sell(None, 'Ndipatseni mbatata, mwana wanga.', 'yam', 'elder', ['pepper', 'plantain', 'money'], '"Mbatata" = sweet potato (the big root on the stall).', "« Mbatata » = patate douce.")),
    (16, m(None, 'A customer asks "Ndi zingati?" What does she want to know?', 'Une cliente demande « Ndi zingati ? » Que veut-elle savoir ?', 'The price',
           ['The price', 'Your name', 'The time', 'The way home'], ['Le prix', 'Ton nom', "L'heure", 'Le chemin de la maison'],
           ex='"Ndi zingati?" = how much is it? Malawi pays in kwacha: "Kwacha zana" = one hundred kwacha.',
           exf="« Ndi zingati ? » = combien ? Au Malawi on paie en kwacha : « Kwacha zana » = cent kwacha.",
           talk=talk('woman', 'Ndi zingati?', False, 'Kwacha zana!'))),
    (19, sell(None, 'Zikomo! Landirani ndalama.', 'money', 'ugo', ['corn', 'pepper', 'yam'], 'Last customer: take the money. Well done at the stall!',
              "Dernier client : prends l'argent. Bravo à l'étal !")),
])

A = 'ny-k3a3-'
A3 = topic(A, [
    ('Nkhuni', 'Firewood', 'Bois de chauffe', None, None),
    ('Mchere', 'Salt', 'Sel', None, None),
    ('Mbale', 'Plate', 'Assiette', None, None),
    ('Khitchini', 'Kitchen', 'Cuisine', None, None),
    ('Moto', 'Fire', 'Feu', None, None),
    ('Chakudya chapsa', 'The food is cooked', 'Le repas est cuit', '"Chapsa" = it is cooked, done.', "« Chapsa » = c'est cuit."),
    ('Bwerani tidye', 'Come and eat', 'Venez manger', '"Bwerani tidye" = come, let us eat: the call to every meal.', "« Bwerani tidye » = venez, mangeons : l'appel à chaque repas."),
], [
    (1, cook(None, 'Ndibweretsereni nkhuni.', 'wood', 'woman', ['salt', 'water', 'plate'], '"Nkhuni" = firewood, for the fire.', "« Nkhuni » = bois de chauffe, pour le feu.")),
    (4, cook(None, 'Ndibweretsereni mchere.', 'salt', 'woman', ['pepper', 'wood', 'food'], '"Mchere" = salt.', "« Mchere » = sel.")),
    (7, cook(None, 'Ndibweretsereni tsabola.', 'pepper', 'woman', ['salt', 'water', 'stand'], '"Tsabola" = pepper: for the relish (ndiwo).', "« Tsabola » = piment : pour la sauce (ndiwo).")),
    (10, cook(None, 'Ndibweretsereni madzi.', 'water', 'ugo', ['wood', 'plate', 'sit'], '"Madzi" = water.', "« Madzi » = eau.")),
    (13, cook(None, 'Ndibweretsereni mbale.', 'plate', 'woman', ['food', 'salt', 'water'], '"Mbale" = plate.', "« Mbale » = assiette.")),
    (16, cook(None, 'Chakudya chapsa. Bweretsani.', 'food', 'woman', ['plate', 'wood', 'pepper'], '"Chakudya chapsa" = the food is cooked; "bweretsani" = bring it.',
              "« Chakudya chapsa » = le repas est cuit ; « bweretsani » = apportez-le.")),
    (19, cook(None, 'Bwerani tidye! Tengani, khalani pansi.', 'eat', 'woman', ['sit', 'stand', 'water'], '"Bwerani tidye" = come and eat; "tengani, khalani pansi" = take it and sit.',
              "« Bwerani tidye » = venez manger ; « tengani, khalani pansi » = prenez-le et asseyez-vous.")),
])

A = 'ny-k3a4-'
A4 = topic(A, [
    ('Zisanu ndi imodzi', 'Six', 'Six', '"Zisanu ndi imodzi" = five and one: six.', "« Zisanu ndi imodzi » = cinq et un : six."),
    ('Zisanu ndi ziwiri', 'Seven', 'Sept', None, None),
    ('Zisanu ndi zitatu', 'Eight', 'Huit', None, None),
    ('Zisanu ndi zinayi', 'Nine', 'Neuf', None, None),
    ('Khumi', 'Ten', 'Dix', None, None),
    ('Werengani', 'Count, read (polite)', 'Comptez, lisez', '"Kuwerenga" = to count, and to read.', "« Kuwerenga » = compter, et lire."),
], [
    (2, count(None, 'Ndipatseni nthochi ziwiri.', 2, 'woman', 'plantain', 'Nthochi ziwiri = two bananas. Six to nine are "five and ...": zisanu ndi imodzi = 6.',
              "Nthochi ziwiri = deux bananes. De six à neuf on dit « cinq et ... » : zisanu ndi imodzi = 6.")),
    (5, count(None, 'Nthochi zitatu, chonde.', 3, 'elder', 'plantain', 'Three bananas.', "Trois bananes.")),
    (8, count(None, 'Ndikufuna nthochi zinayi.', 4, 'ugo', 'plantain', '"Zinayi" = four.', "« Zinayi » = quatre.")),
    (11, count(None, 'Ndibweretsereni mbale zisanu.', 5, 'woman', 'plate', 'Five plates for the family dinner: mbale zisanu.',
               "Cinq assiettes pour le dîner : mbale zisanu.", scene='kitchen')),
    (14, count(None, 'Ndipatseni nthochi zisanu ndi imodzi.', 6, 'elder', 'plantain', '"Zisanu ndi imodzi" = five and one: six.', "« Zisanu ndi imodzi » = cinq et un : six.")),
    (17, count(None, 'Nthochi zisanu ndi ziwiri, mwana wanga!', 7, 'ugo', 'plantain', '"Zisanu ndi ziwiri" = five and two: seven.', "« Zisanu ndi ziwiri » = cinq et deux : sept.")),
    (20, count(None, 'Nthochi khumi, chonde.', 10, 'woman', 'plantain', '"Khumi" = ten. You can count to ten!', "« Khumi » = dix. Tu sais compter jusqu'à dix !")),
])

A5 = revision('ny-k3a5-', [A1, A2, A3, A4])

A6 = day('ny-k3a6-', [
    (1, school(None, 'Imirirani! Mwadzuka bwanji!', 'stand', 'Morning at school: stand up for the teacher.', "Le matin à l'école : lève-toi pour l'enseignant.")),
    (4, school(None, 'Tsegula buku lako.', 'book', 'Open your book.', "Ouvre ton livre.")),
    (7, sell(None, 'Ndipatseni chimanga.', 'corn', 'ugo', ['pepper', 'yam', 'plantain'], "After school, at Chikondi's stall.", "Après l'école, à l'étal de Chikondi.")),
    (10, sell(None, 'Landirani ndalama.', 'money', 'ugo', ['corn', 'pepper', 'yam'], 'Take the money.', "Prends l'argent.")),
    (12, count(None, 'Ndipatseni nthochi zitatu.', 3, 'elder', 'plantain', 'Three bananas.', "Trois bananes.")),
    (15, cook(None, 'Ndibweretsereni nkhuni.', 'wood', 'woman', ['salt', 'water', 'plate'], 'Home: the fire needs firewood.', "À la maison : le feu a besoin de bois.")),
    (17, count(None, 'Tili anthu anayi. Ndibweretsereni mbale zinayi.', 4, 'woman', 'plate', '"Tili anthu anayi" = we are four people.', "« Tili anthu anayi » = nous sommes quatre.", scene='kitchen')),
    (20, cook(None, 'Bwerani tidye! Tengani, khalani pansi.', 'eat', 'woman', ['sit', 'stand', 'water'], 'Dinner: come and eat!', "Le dîner : venez manger !")),
], [A1, A2, A3, A4])

A7 = boss('ny-k3a7-',
          m(None, 'The school test. The teacher: "Werengani kuyambira imodzi mpaka khumi." What must you do?', "L'épreuve de l'école. L'enseignant : « Werengani kuyambira imodzi mpaka khumi. » Que dois-tu faire ?",
            'Count from one to ten', ['Count from one to ten', 'Write your name', 'Go home', 'Sit down'],
            ['Compter de un à dix', 'Écrire ton nom', 'Rentrer', "T'asseoir"],
            ex='"Werengani" = count, "kuyambira ... mpaka" = from ... to.', exf="« Werengani » = comptez, « kuyambira ... mpaka » = de ... à.",
            talk=talk('elder', 'Werengani kuyambira imodzi mpaka khumi.', False, 'Zabwino!')),
          m(None, 'The teacher: "Ndinu wophunzira wabwino!" What are you?', "L'enseignant : « Ndinu wophunzira wabwino ! » Que es-tu ?", 'A good student',
            ['A good student', 'A late student', 'A teacher', 'A trader'], ['Un bon élève', 'Un élève en retard', 'Un enseignant', 'Un commerçant'],
            ex='"Wophunzira wabwino" = a good student: your title for this stage!', exf="« Wophunzira wabwino » = un bon élève : ton titre !",
            talk=talk('elder', 'Ndinu wophunzira wabwino!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('ny-k3a-1', 'Sukulu: at school', "Sukulu : à l'école", A1),
      ('ny-k3a-2', "Chikondi's food stall", "L'étal de Chikondi", A2),
      ('ny-k3a-3', 'Khitchini: in the kitchen', 'Khitchini : dans la cuisine', A3),
      ('ny-k3a-4', 'Kuwerenga: counting to ten', "Kuwerenga : compter jusqu'à dix", A4),
      ('ny-k3a-5', 'Revision: the school chest', "Révision : le coffre de l'école", A5),
      ('ny-k3a-6', 'School, stall and home: a full day', "L'école, l'étal et la maison : une journée", A6),
      ('ny-k3a-7', 'The school test', "L'épreuve de l'école", A7)]

# ══ Section 2: in the classroom (Igbo: read / write, listen, I don't understand, school things) ══
A = 'ny-k3b1-'
B1 = topic(A, [
    ('Kuwerenga', 'To read, to count', 'Lire, compter', None, None),
    ('Kulemba', 'To write', 'Écrire', None, None),
    ('Kuphunzira', 'To learn', 'Apprendre', None, None),
    ('Kalata', 'Letter', 'Lettre', None, None),
    ('Pensulo', 'Pencil', 'Crayon', None, None),
    ('Phunziro', 'Lesson', 'Leçon', None, None),
], [
    (1, m(None, 'The teacher says "Werengani buku." What must you do?', "L'enseignant dit « Werengani buku. » Que dois-tu faire ?", 'Read the book',
          ['Read the book', 'Close the book', 'Write a letter', 'Go home'], ['Lire le livre', 'Fermer le livre', 'Écrire une lettre', 'Rentrer'])),
    (4, school(None, 'Tsegula buku lako, werenga.', 'book', 'Open your book and read.', "Ouvre ton livre et lis.")),
    (8, school(None, 'Lemba dzina lako.', 'write', '"Lemba dzina lako" = write your name.', "« Lemba dzina lako » = écris ton nom.", board='clean')),
    (12, m(None, 'Chikondi: "Ndikuphunzira Chichewa." What is she doing?', 'Chikondi : « Ndikuphunzira Chichewa. » Que fait-elle ?', 'Learning Chichewa',
           ['Learning Chichewa', 'Cooking', 'Selling maize', 'Sleeping'], ['Elle apprend le chichewa', 'Elle cuisine', 'Elle vend du maïs', 'Elle dort'],
           talk=talk('woman', 'Ndikuphunzira Chichewa!', True))),
    (16, m(None, 'You need something to write with. What do you ask for?', "Il te faut de quoi écrire. Que demandes-tu ?", 'Pensulo', ['Pensulo', 'Mpira', 'Nthochi', 'Nkhuni'])),
])

A = 'ny-k3b2-'
B2 = topic(A, [
    ('Tamverani', 'Listen (all of you)', 'Écoutez', '"-ni" at the end = all of you, or polite: tamverani = listen, everyone.', "« -ni » à la fin = vous tous, ou poli : tamverani = écoutez."),
    ('Khalani chete', 'Be quiet (all of you)', 'Taisez-vous', '"Chete" = quiet, silent.', "« Chete » = silencieux."),
    ('Imirirani', 'Stand up (all of you)', 'Levez-vous', None, None),
    ('Khalani pansi', 'Sit down (all of you)', 'Asseyez-vous', None, None),
    ('Mwachita bwino', 'Well done (polite, or all)', 'Bravo (poli, ou à tous)', '"Mwachita bwino" = you did well.', "« Mwachita bwino » = vous avez bien fait."),
    ('Wachita bwino', 'Well done (to a friend)', 'Bravo (à un ami)', None, None),
], [
    (1, m(None, 'The class is noisy. The teacher says "Khalani chete!" What does he want?', "La classe est bruyante. L'enseignant dit « Khalani chete ! » Que veut-il ?", 'Silence',
          ['Silence', 'Food', 'Music', 'A story'], ['Le silence', 'À manger', 'De la musique', 'Une histoire'])),
    (5, school(None, 'Imirirani!', 'stand', 'Stand up, everyone.', "Levez-vous, tout le monde.")),
    (9, school(None, 'Khalani pansi.', 'sit', 'Sit down, everyone.', "Asseyez-vous, tout le monde.", seated=False)),
    (13, m(None, 'You answer well. The teacher says "Mwachita bwino!" What do you answer?', "Tu réponds bien. L'enseignant dit « Mwachita bwino ! » Que réponds-tu ?", 'Zikomo, aphunzitsi',
           ['Zikomo, aphunzitsi', 'Mwachita bwino', 'Ayi', 'Pepani'], talk=talk('elder', 'Mwachita bwino!', True, 'Zikomo, aphunzitsi!'))),
    (17, school(None, 'Tamverani! Loza bolodi.', 'point', 'Listen, and point at the board.', "Écoutez, et montre le tableau.")),
])

A = 'ny-k3b3-'
B3 = topic(A, [
    ('Sindikudziwa', "I don't know", 'Je ne sais pas', '"Ndikudziwa" = I know; "sindikudziwa" = I do not know (si- at the start).', "« Ndikudziwa » = je sais ; « sindikudziwa » = je ne sais pas (si- au début)."),
    ('Ndikudziwa', 'I know', 'Je sais', None, None),
    ('Sindikumva', 'I do not understand', 'Je ne comprends pas', None, None),
    ('Ndili ndi funso', 'I have a question', "J'ai une question", '"Funso" = a question.', "« Funso » = une question."),
    ('Bwerezani', 'Say it again', 'Répétez', None, None),
    ('Mofatsa', 'Gently, slowly', 'Doucement', None, None),
], [
    (2, m(None, 'The teacher asks a hard question. You have no idea. What do you say?', "L'enseignant pose une question difficile. Tu n'en sais rien. Que dis-tu ?", 'Sindikudziwa',
          ['Sindikudziwa', 'Ndikudziwa', 'Mwachita bwino', 'Zikomo'])),
    (6, m(None, 'You put up your hand to ask something. What do you say?', 'Tu lèves la main pour demander quelque chose. Que dis-tu ?', 'Aphunzitsi, ndili ndi funso',
          ['Aphunzitsi, ndili ndi funso', 'Aphunzitsi, pitani bwino', 'Aphunzitsi, tsalani bwino', 'Aphunzitsi, landirani'])),
    (10, m(None, 'The teacher speaks too fast. What do you say?', "L'enseignant parle trop vite. Que dis-tu ?", 'Chonde, bwerezani mofatsa',
           ['Chonde, bwerezani mofatsa', 'Sindikudziwa', 'Mwachita bwino', 'Khalani chete'])),
    (14, ty(None, 'Tell the teacher you do not understand.', "Dis à l'enseignant que tu ne comprends pas.", 'Sindikumva')),
    (18, m(None, 'Now you know the answer. What do you say?', 'Maintenant tu connais la réponse. Que dis-tu ?', 'Ndikudziwa', ['Ndikudziwa', 'Sindikudziwa', 'Sindikumva', 'Bwerezani'])),
])

A = 'ny-k3b4-'
B4 = topic(A, [
    ('Muli ndi pensulo?', 'Do you have a pencil?', 'Avez-vous un crayon ?', '"Muli ndi" = you have; the voice going up makes it a question.', "« Muli ndi » = vous avez ; la voix qui monte en fait une question."),
    ('Ndili nayo', 'I have it', "Je l'ai", None, None),
    ('Ndilibe', "I don't have it", "Je n'en ai pas", None, None),
    ('Ndibwerekeni', 'Lend me (polite)', 'Prêtez-moi', None, None),
    ('Tebulo', 'Table, desk', 'Table, bureau', None, None),
    ('Nthawi yopuma', 'Break time', 'La récréation', '"Nthawi" = time, "yopuma" = of resting.', "« Nthawi » = temps, « yopuma » = de repos."),
], [
    (1, m(None, 'Kondwani: "Muli ndi pensulo?" What does he ask?', 'Kondwani : « Muli ndi pensulo ? » Que demande-t-il ?', 'Do you have a pencil?',
          ['Do you have a pencil?', 'Is this your book?', 'Where is the school?', 'Are you hungry?'],
          ['As-tu un crayon ?', "C'est ton livre ?", "Où est l'école ?", 'As-tu faim ?'], talk=talk('ugo', 'Muli ndi pensulo?', False, 'Inde, ndili nayo!'))),
    (5, m(None, 'You have no pencil. What do you answer?', "Tu n'as pas de crayon. Que réponds-tu ?", 'Ayi, ndilibe',
          ['Ayi, ndilibe', 'Inde, ndili nayo', 'Ndikudziwa', 'Mwachita bwino'])),
    (9, m(None, 'Chikondi: "Ndibwerekeni pensulo yanu." What does she want?', "Chikondi : « Ndibwerekeni pensulo yanu. » Que veut-elle ?", 'To borrow your pencil',
          ['To borrow your pencil', 'To buy your book', 'To sit at your desk', 'To go home'],
          ['Emprunter ton crayon', 'Acheter ton livre', "S'asseoir à ton bureau", 'Rentrer'])),
    (13, school(None, 'Nthawi yopuma! Tenga chikwama chako.', 'bag', 'Break time has come: take your bag.', "C'est la récréation : prends ton sac.")),
    (17, school(None, 'Chonde, fufuta bolodi.', 'erase', 'Wipe the board, please.', "Efface le tableau, s'il te plaît.")),
])

B5 = revision('ny-k3b5-', [B1, B2, B3, B4])

B6 = day('ny-k3b6-', [
    (1, school(None, 'Tamverani! Imirirani!', 'stand', 'Listen: stand up!', "Écoutez : levez-vous !")),
    (4, school(None, 'Khalani pansi, tsegulani mabuku.', 'book', 'Sit and open your books.', "Asseyez-vous et ouvrez vos livres.")),
    (7, m(None, 'Chikondi has no pencil. What does she ask you?', "Chikondi n'a pas de crayon. Que te demande-t-elle ?", 'Ndibwerekeni pensulo',
          ['Ndibwerekeni pensulo', 'Khalani chete', 'Mwachita bwino', 'Sindikudziwa'])),
    (10, school(None, 'Lemba dzina lako pa bolodi.', 'write', 'Write your name on the board.', "Écris ton nom au tableau.", board='clean')),
    (13, m(None, 'The teacher: "Mwachita bwino!" You answer:', "L'enseignant : « Mwachita bwino ! » Tu réponds :", 'Zikomo', ['Zikomo', 'Mwachita bwino', 'Pepani', 'Ayi'])),
    (16, school(None, 'Nthawi yopuma! Tenga chikwama chako.', 'bag', 'Break time: take your bag.', "La récré : prends ton sac.")),
], [B1, B2, B3, B4])

B7 = boss('ny-k3b7-',
          m(None, 'The classroom test. The teacher asks a word you do not know. Best answer?', "L'épreuve de la classe. L'enseignant demande un mot que tu ne connais pas. Meilleure réponse ?",
            'Sindikudziwa, chonde bwerezani', ['Sindikudziwa, chonde bwerezani', 'Mwachita bwino', 'Khalani chete', 'Pitani bwino'], talk=talk('elder', 'Denga ndi chiyani?', False)),
          m(None, 'The teacher smiles: "Mwaphunzira bwino!" What does he say?', "L'enseignant sourit : « Mwaphunzira bwino ! » Que dit-il ?", 'You learned well!',
            ['You learned well!', 'You are late!', 'Go home!', 'Be quiet!'], ['Tu as bien appris !', 'Tu es en retard !', 'Rentre !', 'Tais-toi !'],
            talk=talk('elder', 'Mwaphunzira bwino!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('ny-k3b-1', 'Kuwerenga, kulemba: read and write', 'Kuwerenga, kulemba : lire et écrire', B1),
      ('ny-k3b-2', 'Tamverani! Khalani chete! Class commands', 'Tamverani ! Khalani chete ! Les ordres de la classe', B2),
      ('ny-k3b-3', 'Sindikudziwa: when you do not know', 'Sindikudziwa : quand tu ne sais pas', B3),
      ('ny-k3b-4', 'Muli ndi pensulo? School things', "Muli ndi pensulo ? Les affaires d'école", B4),
      ('ny-k3b-5', 'Revision: the classroom chest', 'Révision : le coffre de la classe', B5),
      ('ny-k3b-6', 'A school day', "Une journée d'école", B6),
      ('ny-k3b-7', 'The classroom test', "L'épreuve de la classe", B7)]

# ══ Section 3: numbers 11-20 and age (Igbo: counting up at the stall, afọ ole ka ị dị?, prices) ══
A = 'ny-k3c1-'
C1 = topic(A, [
    ('Khumi ndi imodzi', 'Eleven', 'Onze', '"Khumi ndi imodzi" = ten and one: eleven.', "« Khumi ndi imodzi » = dix et un : onze."),
    ('Khumi ndi ziwiri', 'Twelve', 'Douze', None, None),
    ('Khumi ndi zitatu', 'Thirteen', 'Treize', None, None),
    ('Khumi ndi zinayi', 'Fourteen', 'Quatorze', None, None),
    ('Khumi ndi zisanu', 'Fifteen', 'Quinze', None, None),
    ('Zisanu ndi zitatu', 'Eight', 'Huit', None, None),
], [
    (1, m(None, 'How is "eleven" made in Chichewa?', 'Comment se forme « onze » en chichewa ?', 'Ten and one: khumi ndi imodzi',
          ['Ten and one: khumi ndi imodzi', 'Two fives', 'A new word', 'Twenty minus nine'], ['Dix et un : khumi ndi imodzi', 'Deux cinq', 'Un mot nouveau', 'Vingt moins neuf'])),
    (5, count(None, 'Ndipatseni nthochi zisanu ndi zitatu.', 8, 'woman', 'plantain', '"Zisanu ndi zitatu" = five and three: eight.', "« Zisanu ndi zitatu » = cinq et trois : huit.")),
    (9, count(None, 'Nthochi zisanu ndi zinayi, chonde.', 9, 'elder', 'plantain', '"Zisanu ndi zinayi" = five and four: nine.', "« Zisanu ndi zinayi » = cinq et quatre : neuf.")),
    (13, m(None, 'What is "khumi ndi ziwiri"?', "Que vaut « khumi ndi ziwiri » ?", '12', ['12', '2', '20', '11'])),
    (17, count(None, 'Ndibweretsereni mbale khumi.', 10, 'woman', 'plate', 'Ten plates: a big family!', "Dix assiettes : une grande famille !", scene='kitchen')),
])

A = 'ny-k3c2-'
C2 = topic(A, [
    ('Khumi ndi zisanu ndi imodzi', 'Sixteen', 'Seize', None, None),
    ('Khumi ndi zisanu ndi ziwiri', 'Seventeen', 'Dix-sept', None, None),
    ('Khumi ndi zisanu ndi zitatu', 'Eighteen', 'Dix-huit', None, None),
    ('Khumi ndi zisanu ndi zinayi', 'Nineteen', 'Dix-neuf', None, None),
    ('Makumi awiri', 'Twenty', 'Vingt', '"Makumi awiri" = two tens: twenty.', "« Makumi awiri » = deux dizaines : vingt."),
    ('Tonse', 'All of us', 'Nous tous', None, None),
    ('Nambala', 'Number', 'Nombre', None, None),
], [
    (2, m(None, 'Which number is "makumi awiri"?', 'Quel nombre est « makumi awiri » ?', '20', ['20', '12', '2', '10'])),
    (6, m(None, 'Count on: khumi ndi zisanu, khumi ndi zisanu ndi imodzi, ...?', 'Continue : khumi ndi zisanu, khumi ndi zisanu ndi imodzi, ... ?', 'Khumi ndi zisanu ndi ziwiri',
          ['Khumi ndi zisanu ndi ziwiri', 'Khumi ndi zinayi', 'Makumi awiri', 'Khumi ndi imodzi'])),
    (10, m(None, 'Chikondi has 19 oranges. How does she say 19?', 'Chikondi a 19 oranges. Comment dit-elle 19 ?', 'Khumi ndi zisanu ndi zinayi',
           ['Khumi ndi zisanu ndi zinayi', 'Khumi ndi zisanu ndi zitatu', 'Zisanu ndi zinayi', 'Makumi awiri'])),
    (14, m(None, 'Kondwani counts 20 mangoes on the tree. How does he say 20?', 'Kondwani compte 20 mangues sur l\'arbre. Comment dit-il 20 ?', 'Makumi awiri',
           ['Makumi awiri', 'Khumi ndi ziwiri', 'Ziwiri', 'Khumi'])),
    (18, m(None, '"Tonse tili makumi awiri." How many are you?', '« Tonse tili makumi awiri. » Combien êtes-vous ?', '20', ['20', '12', '10', '2'],
           ex='"Tonse" = all of us, "tili" = we are.', exf="« Tonse » = nous tous, « tili » = nous sommes.")),
])

A = 'ny-k3c3-'
C3 = topic(A, [
    ('Muli ndi zaka zingati?', 'How old are you?', 'Quel âge avez-vous ?', '"Muli ndi zaka zingati?" = you have how many years?', "« Muli ndi zaka zingati ? » = vous avez combien d'années ?"),
    ('Ndili ndi zaka', 'I am ... years old', "J'ai ... ans", '"Ndili ndi zaka khumi" = I am ten. The number comes after zaka: zaka khumi ndi ziwiri = 12 years.',
     "« Ndili ndi zaka khumi » = j'ai dix ans. Le nombre vient après zaka : zaka khumi ndi ziwiri = 12 ans."),
    ('Zaka', 'Years', 'Ans', None, None),
    ('Chaka', 'Year', 'Année', None, None),
    ('Mkulu', 'The older one', "L'aîné", None, None),
    ("Wamng'ono", 'The younger one, small', 'Le plus jeune, petit', None, None),
], [
    (1, m(None, 'Kondwani: "Muli ndi zaka zingati?" What does he ask?', 'Kondwani : « Muli ndi zaka zingati ? » Que demande-t-il ?', 'How old are you?',
          ['How old are you?', 'What is your name?', 'Where do you live?', 'How much is it?'],
          ['Quel âge as-tu ?', "Comment tu t'appelles ?", 'Où habites-tu ?', 'Combien ça coûte ?'],
          talk=talk('ugo', 'Muli ndi zaka zingati?', False, 'Ndili ndi zaka khumi ndi ziwiri!'))),
    (5, m(None, 'Kondwani: "Ndili ndi zaka khumi ndi ziwiri." How old is he?', 'Kondwani : « Ndili ndi zaka khumi ndi ziwiri. » Quel âge a-t-il ?', '12', ['12', '2', '20', '11'])),
    (9, ty(None, 'Say you are ten years old.', 'Dis que tu as dix ans.', 'Ndili ndi zaka khumi')),
    (13, m(None, 'Chikondi is 14, Kondwani 12. Who is the "mkulu"?', 'Chikondi a 14 ans, Kondwani 12. Qui est le « mkulu » ?', 'Chikondi', ['Chikondi', 'Kondwani', 'Both', 'Nobody'],
           ['Chikondi', 'Kondwani', 'Les deux', 'Personne'], ex="\"Mkulu\" = the older one: Chikondi. Kondwani is the \"wamng'ono\", the younger one.",
           exf="« Mkulu » = l'aînée : Chikondi. Kondwani est le « wamng'ono », le plus jeune.")),
    (17, m(None, 'Agogo: "Ndili ndi zaka makumi asanu ndi awiri." Is he young?', 'Agogo : « Ndili ndi zaka makumi asanu ndi awiri. » Est-il jeune ?', 'No, he is 70',
           ['No, he is 70', 'Yes, he is 7', 'Yes, he is 17', 'No, he is 20'], ['Non, il a 70 ans', 'Oui, il a 7 ans', 'Oui, il a 17 ans', 'Non, il a 20 ans'],
           ex='"Makumi asanu ndi awiri" = (five and two) tens: seventy.', exf="« Makumi asanu ndi awiri » = (cinq et deux) dizaines : soixante-dix.")),
])

A = 'ny-k3c4-'
C4 = topic(A, [
    ('Tsiku lobadwa', 'Birthday', 'Anniversaire', '"Tsiku" = day, "lobadwa" = of being born.', "« Tsiku » = jour, « lobadwa » = de la naissance."),
    ('Tsiku lobadwa labwino', 'Happy birthday', 'Joyeux anniversaire', '"Tsiku lobadwa labwino" = a good birthday.', "« Tsiku lobadwa labwino » = un bon anniversaire."),
    ('Mulungu akudalitseni', 'God bless you', 'Que Dieu vous bénisse', None, None),
    ('Mphatso', 'Gift', 'Cadeau', '"Mphatso" = gift: it is also a name, like our drummer Mphatso.', "« Mphatso » = cadeau : c'est aussi un prénom, comme notre tambourineur Mphatso."),
    ('Chisangalalo', 'Joy', 'Joie', None, None),
    ('Lero ndi tsiku langa lobadwa', 'Today is my birthday', "Aujourd'hui c'est mon anniversaire", None, None),
], [
    (1, m(None, 'Chikondi: "Lero ndi tsiku langa lobadwa!" What do you say?', "Chikondi : « Lero ndi tsiku langa lobadwa ! » Que dis-tu ?", 'Tsiku lobadwa labwino!',
          ['Tsiku lobadwa labwino!', 'Pitani bwino!', 'Pepani!', 'Khalani chete!'], talk=talk('woman', 'Lero ndi tsiku langa lobadwa!', True, 'Zikomo!'))),
    (5, m(None, 'You give Chikondi a present. What is it called?', 'Tu offres un cadeau à Chikondi. Comment ça se dit ?', 'Mphatso', ['Mphatso', 'Chisangalalo', 'Chaka', 'Zaka'])),
    (9, m(None, 'Chikondi is 13 today. How does she say it?', "Chikondi a 13 ans aujourd'hui. Comment le dit-elle ?", 'Ndili ndi zaka khumi ndi zitatu',
          ['Ndili ndi zaka khumi ndi zitatu', 'Ndili ndi zaka zitatu', 'Ndili ndi zaka makumi atatu', 'Ndili ndi zaka khumi'])),
    (13, cook(None, 'Ndibweretsereni chakudya, tikusangalala!', 'food', 'woman', ['plate', 'wood', 'pepper'], 'A birthday meal: bring the food ("tikusangalala" = we are celebrating).',
              "Un repas d'anniversaire : apporte le repas (« tikusangalala » = on fait la fête).")),
    (17, ty(None, 'Wish Chikondi a happy birthday.', 'Souhaite un joyeux anniversaire à Chikondi.', 'Tsiku lobadwa labwino')),
])

C5 = revision('ny-k3c5-', [C1, C2, C3, C4])

C6 = day('ny-k3c6-', [
    (1, m(None, "Chikondi's birthday party. Kondwani asks her \"Muli ndi zaka zingati?\" She is 13. What does she say?", "La fête de Chikondi. Kondwani lui demande « Muli ndi zaka zingati ? » Elle a 13 ans. Que dit-elle ?",
          'Ndili ndi zaka khumi ndi zitatu', ['Ndili ndi zaka khumi ndi zitatu', 'Ndili ndi zaka khumi ndi zisanu ndi imodzi', 'Ndili ndi zaka makumi awiri', 'Sindikudziwa'])),
    (5, count(None, 'Ndibweretsereni mbale khumi.', 10, 'woman', 'plate', 'Ten plates for the party.', "Dix assiettes pour la fête.", scene='kitchen')),
    (9, count(None, 'Ndipatseni nthochi zisanu ndi zitatu.', 8, 'woman', 'plantain', 'Eight bananas for the party.', "Huit bananes pour la fête.")),
    (13, m(None, 'Everyone sings for Chikondi. What do they say?', "Tout le monde chante pour Chikondi. Que disent-ils ?", 'Tsiku lobadwa labwino',
           ['Tsiku lobadwa labwino', 'Pitani bwino', 'Tsalani bwino', 'Pepani'])),
    (17, m(None, '20 friends come. How many?', '20 amis viennent. Combien ?', 'Makumi awiri', ['Makumi awiri', 'Khumi ndi ziwiri', 'Khumi', 'Khumi ndi zisanu'])),
], [C1, C2, C3, C4])

C7 = boss('ny-k3c7-',
          m(None, 'The numbers test. The teacher writes 15. What is it?', "L'épreuve des nombres. L'enseignant écrit 15. Qu'est-ce que c'est ?", 'Khumi ndi zisanu',
            ['Khumi ndi zisanu', 'Khumi ndi zinayi', 'Zisanu', 'Makumi awiri'], talk=talk('elder', 'Iyi ndi nambala yanji?', False)),
          m(None, 'The teacher: "Mukudziwa kuwerenga!" What does he say?', "L'enseignant : « Mukudziwa kuwerenga ! » Que dit-il ?", 'You know how to count!',
            ['You know how to count!', 'You are hungry!', 'Go home!', 'Close the book!'], ['Tu sais compter !', 'Tu as faim !', 'Rentre !', 'Ferme le livre !'],
            ex='"Kuwerenga" = to count (and to read).', exf="« Kuwerenga » = compter (et lire).", talk=talk('elder', 'Mukudziwa kuwerenga!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('ny-k3c-1', 'Khumi ndi imodzi: numbers 8-15', 'Khumi ndi imodzi : les nombres 8-15', C1),
      ('ny-k3c-2', 'Makumi awiri: numbers to twenty', "Makumi awiri : les nombres jusqu'à vingt", C2),
      ('ny-k3c-3', 'Muli ndi zaka zingati? How old are you?', 'Muli ndi zaka zingati ? Quel âge as-tu ?', C3),
      ('ny-k3c-4', 'Tsiku lobadwa labwino! Birthdays', 'Tsiku lobadwa labwino ! Les anniversaires', C4),
      ('ny-k3c-5', 'Revision: the numbers chest', 'Révision : le coffre des nombres', C5),
      ('ny-k3c-6', "Chikondi's birthday", "L'anniversaire de Chikondi", C6),
      ('ny-k3c-7', 'The numbers test', "L'épreuve des nombres", C7)]

if __name__ == '__main__':
    lk.write(START, END, 3, {1: S1, 2: S2, 3: S3})
