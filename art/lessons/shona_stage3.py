"""Shona stage 3, Chikoro nechitoro (school and Rufaro's food stall): 3 sections x 7 lessons (12/14, notes/shona-plan.md).
Mirrors IGBO stage 3 lesson for lesson:
  1 School, food and counting (classroom acts with the teacher, Rufaro's food stall, Amai's kitchen hut, counting 1-10)
  2 In the classroom (kuverenga / kunyora, Teererai! Simukai! Garai pasi!, Handizivi / Handinzwisisi, school things)
  3 Numbers 11-20 and age (gumi ne- + the unit: gumi nerimwe ..., makumi maviri, Une makore mangani?, Makorokoto!)
Scenes (Zimbabwe renders, art/blender/shona_scene.py): school, food, kitchen. Run AFTER shona_stage2.py:
  python art/lessons/shona_stage3.py      (sources: art/SHONA_RESEARCH.md; every line needs native review)
Shona numbers come AFTER the thing and AGREE with it: mabhanana maviri (two bananas), makore gumi nemaviri (12 years);
with ndiro (plates) the plain forms stay: ndiro shanu (five plates)."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('lk', Path(__file__).resolve().parent / 'shona_kit.py')
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
m, ty, talk, act, WHO = lk.m, lk.ty, lk.talk, lk.act, lk.WHO
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
START, END = '  // >>> stage-3 (art/lessons/shona_stage3.py)', '  // <<< stage-3'

# ── scene helpers (labels must match SCHOOL_ACTIONS / FOOD_ACTIONS / KITCHEN_ACTIONS, same as lingala_stage3.py) ─────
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
A = 'sn-k3a1-'
A1 = topic(A, [
    ('Mudzidzisi', 'Teacher', 'Enseignant(e)', '"Mudzidzisi" = teacher: from kudzidzisa = to teach.', "« Mudzidzisi » = enseignant : de kudzidzisa = enseigner."),
    ('Mudzidzi', 'Student', 'Élève', '"Mudzidzi" = student: from kudzidza = to learn.', "« Mudzidzi » = élève : de kudzidza = apprendre."),
    ('Bhegi', 'Bag', 'Sac', None, None),
    ('Bhodhi', 'Board', 'Tableau', None, None),
    ('Bhuku', 'Book', 'Livre', None, None),
    ('Choko', 'Chalk', 'Craie', None, None),
    ('Kirasi', 'Class, classroom', 'Classe', None, None),
], [
    (1, school(None, 'Simukai!', 'stand', 'Class starts: "Simukai!" = stand up (all of you). Tap yourself.',
               "La classe commence : « Simukai ! » = levez-vous. Touche-toi.")),
    (3, m(None, 'The class greets the teacher in the morning. What do they say?', "La classe salue l'enseignant le matin. Que dit-elle ?",
          'Mangwanani, mudzidzisi', ['Mangwanani, mudzidzisi', 'Fambai zvakanaka', 'Chisarai zvakanaka', 'Kwete'],
          ex='"Mangwanani, mudzidzisi" = good morning, teacher. The class says it together, standing.',
          exf="« Mangwanani, mudzidzisi » = bonjour, maître. Toute la classe le dit, debout.")),
    (5, school(None, 'Garai pasi.', 'sit', '"Garai pasi" = sit down (all of you). Tap your bench.', "« Garai pasi » = asseyez-vous. Touche ton banc.", seated=False)),
    (8, school(None, 'Tora bhegi rako.', 'bag', '"Tora" = take, "bhegi rako" = your bag.', "« Tora » = prends, « bhegi rako » = ton sac.")),
    (11, school(None, 'Ratidza bhodhi.', 'point', '"Ratidza" = point at, show.', "« Ratidza » = montre.")),
    (14, school(None, 'Pukuta bhodhi.', 'erase', '"Pukuta" = wipe. Fetch the duster from the table.', "« Pukuta » = efface. Va chercher la brosse.")),
    (17, school(None, 'Nyora zita rako pabhodhi.', 'write', '"Nyora" = write, "zita rako" = your name, "pabhodhi" = on the board.',
                "« Nyora » = écris, « zita rako » = ton nom, « pabhodhi » = au tableau.", board='clean')),
    (20, school(None, 'Vhura bhuku rako.', 'book', '"Vhura" = open (like the door at home).', "« Vhura » = ouvre (comme la porte à la maison).")),
])

A = 'sn-k3a2-'
A2 = topic(A, [
    ('Chibage', 'Corn, maize', 'Maïs', '"Chibage" = maize: roasted cobs are a roadside snack.', "« Chibage » = maïs : grillé, c'est un en-cas du bord de route."),
    ('Mhiripiri', 'Pepper', 'Piment', None, None),
    ('Bhanana', 'Banana, plantain', 'Banane', '"Bhanana" = one banana, "mabhanana" = bananas.', "« Bhanana » = une banane, « mabhanana » = des bananes."),
    ('Mari', 'Money', 'Argent', None, None),
    ('Chikafu', 'Food', 'Nourriture', None, None),
    ('Imarii?', 'How much is it?', 'Combien ça coûte ?', '"Imarii?" = it is what money? How much?', "« Imarii ? » = c'est quel argent ? Combien ?"),
    ('Kamusika', 'Small market, stall', 'Petit marché, étal', '"Ka-" makes it small: kamusika = a little market.', "« Ka- » rend petit : kamusika = un petit marché."),
], [
    (1, sell(None, 'Ndapota, ndipe chibage.', 'corn', 'woman', ['pepper', 'yam', 'plantain'],
             '"Ndipe chibage" = give me corn.', "« Ndipe chibage » = donne-moi du maïs.")),
    (4, sell(None, 'Ndipe mhiripiri.', 'pepper', 'ugo', ['corn', 'yam', 'money'], '"Mhiripiri" = pepper.', "« Mhiripiri » = piment.")),
    (7, sell(None, 'Ndinoda bhanana, ndapota.', 'plantain', 'elder', ['corn', 'pepper', 'yam'],
             '"Ndinoda" = I want, "bhanana" = banana, plantain.', "« Ndinoda » = je veux, « bhanana » = banane.")),
    (10, sell(None, 'Tora mari.', 'money', 'woman', ['corn', 'plantain', 'yam'], '"Tora mari" = take the money.', "« Tora mari » = prends l'argent.")),
    (13, sell(None, 'Ndipe dhumbe, mwana wangu.', 'yam', 'elder', ['pepper', 'plantain', 'money'], '"Dhumbe" = taro (the big root on the stall).', "« Dhumbe » = taro.")),
    (16, m(None, 'A customer asks "Imarii?" What does she want to know?', 'Une cliente demande « Imarii ? » Que veut-elle savoir ?', 'The price',
           ['The price', 'Your name', 'The time', 'The way home'], ['Le prix', 'Ton nom', "L'heure", 'Le chemin de la maison'],
           ex='"Imarii?" = how much is it? US dollars are used every day in Zimbabwe: "Dhora rimwe" = one dollar.',
           exf="« Imarii ? » = combien ? Au Zimbabwe on paie tous les jours en dollars américains : « Dhora rimwe » = un dollar.",
           talk=talk('woman', 'Imarii?', False, 'Dhora rimwe!'))),
    (19, sell(None, 'Tatenda! Tora mari.', 'money', 'ugo', ['corn', 'pepper', 'yam'], 'Last customer: take the money. Well done at the stall!',
              "Dernier client : prends l'argent. Bravo à l'étal !")),
])

A = 'sn-k3a3-'
A3 = topic(A, [
    ('Huni', 'Firewood', 'Bois de chauffe', None, None),
    ('Munyu', 'Salt', 'Sel', None, None),
    ('Ndiro', 'Plate', 'Assiette', None, None),
    ('Imba yekubikira', 'Kitchen', 'Cuisine', '"Imba yekubikira" = the house for cooking: the round kitchen hut.', "« Imba yekubikira » = la maison pour cuisiner : la case-cuisine ronde."),
    ('Moto', 'Fire', 'Feu', None, None),
    ('Chikafu chaibva', 'The food is cooked', 'Le repas est cuit', '"Chaibva" = it is ripe, cooked.', "« Chaibva » = c'est mûr, cuit."),
    ('Huyai mudye', 'Come and eat', 'Venez manger', '"Huyai mudye" = come (all) and eat: the call to every meal.', "« Huyai mudye » = venez manger : l'appel à chaque repas."),
], [
    (1, cook(None, 'Ndiunzire huni.', 'wood', 'woman', ['salt', 'water', 'plate'], '"Huni" = firewood, for the fire.', "« Huni » = bois de chauffe, pour le feu.")),
    (4, cook(None, 'Ndiunzire munyu.', 'salt', 'woman', ['pepper', 'wood', 'food'], '"Munyu" = salt.', "« Munyu » = sel.")),
    (7, cook(None, 'Ndiunzire mhiripiri.', 'pepper', 'woman', ['salt', 'water', 'stand'], '"Mhiripiri" = pepper: for the relish.', "« Mhiripiri » = piment : pour la sauce.")),
    (10, cook(None, 'Ndiunzire mvura.', 'water', 'ugo', ['wood', 'plate', 'sit'], '"Mvura" = water.', "« Mvura » = eau.")),
    (13, cook(None, 'Ndiunzire ndiro.', 'plate', 'woman', ['food', 'salt', 'water'], '"Ndiro" = plate.', "« Ndiro » = assiette.")),
    (16, cook(None, 'Chikafu chaibva. Chiunze.', 'food', 'woman', ['plate', 'wood', 'pepper'], '"Chikafu chaibva" = the food is cooked; "chiunze" = bring it.',
              "« Chikafu chaibva » = le repas est cuit ; « chiunze » = apporte-le.")),
    (19, cook(None, 'Huyai mudye! Tora, gara pasi.', 'eat', 'woman', ['sit', 'stand', 'water'], '"Huyai mudye" = come and eat; "tora, gara pasi" = take it and sit.',
              "« Huyai mudye » = venez manger ; « tora, gara pasi » = prends-le et assieds-toi.")),
])

A = 'sn-k3a4-'
A4 = topic(A, [
    ('Tanhatu', 'Six', 'Six', None, None),
    ('Nomwe', 'Seven', 'Sept', None, None),
    ('Sere', 'Eight', 'Huit', None, None),
    ('Pfumbamwe', 'Nine', 'Neuf', None, None),
    ('Gumi', 'Ten', 'Dix', None, None),
    ('Verenga', 'Count, read', 'Compte, lis', '"Kuverenga" = to count, and to read.', "« Kuverenga » = compter, et lire."),
], [
    (2, count(None, 'Ndipe mabhanana maviri.', 2, 'woman', 'plantain', 'Mabhanana maviri = two bananas. With mabhanana the number takes ma-: maviri, matatu, mana...',
              "Mabhanana maviri = deux bananes. Avec mabhanana le nombre prend ma- : maviri, matatu, mana...")),
    (5, count(None, 'Mabhanana matatu, ndapota.', 3, 'elder', 'plantain', 'Three bananas.', "Trois bananes.")),
    (8, count(None, 'Ndinoda mabhanana mana.', 4, 'ugo', 'plantain', '"Mana" = four.', "« Mana » = quatre.")),
    (11, count(None, 'Ndiunzire ndiro shanu.', 5, 'woman', 'plate', 'Five plates for the family dinner. With ndiro the plain number stays: ndiro shanu.',
               "Cinq assiettes pour le dîner. Avec ndiro le nombre reste simple : ndiro shanu.", scene='kitchen')),
    (14, count(None, 'Ndipe mabhanana matanhatu.', 6, 'elder', 'plantain', '"Matanhatu" = six (tanhatu).', "« Matanhatu » = six (tanhatu).")),
    (17, count(None, 'Mabhanana manomwe, mwana wangu!', 7, 'ugo', 'plantain', '"Manomwe" = seven (nomwe).', "« Manomwe » = sept (nomwe).")),
    (20, count(None, 'Mabhanana gumi, ndapota.', 10, 'woman', 'plantain', '"Gumi" = ten. You can count to ten!', "« Gumi » = dix. Tu sais compter jusqu'à dix !")),
])

A5 = revision('sn-k3a5-', [A1, A2, A3, A4])

A6 = day('sn-k3a6-', [
    (1, school(None, 'Simukai! Mangwanani!', 'stand', 'Morning at school: stand up for the teacher.', "Le matin à l'école : lève-toi pour l'enseignant.")),
    (4, school(None, 'Vhura bhuku rako.', 'book', 'Open your book.', "Ouvre ton livre.")),
    (7, sell(None, 'Ndipe chibage.', 'corn', 'ugo', ['pepper', 'yam', 'plantain'], "After school, at Rufaro's stall.", "Après l'école, à l'étal de Rufaro.")),
    (10, sell(None, 'Tora mari.', 'money', 'ugo', ['corn', 'pepper', 'yam'], 'Take the money.', "Prends l'argent.")),
    (12, count(None, 'Ndipe mabhanana matatu.', 3, 'elder', 'plantain', 'Three bananas.', "Trois bananes.")),
    (15, cook(None, 'Ndiunzire huni.', 'wood', 'woman', ['salt', 'water', 'plate'], 'Home: Amai needs firewood.', "À la maison : Amai a besoin de bois.")),
    (17, count(None, 'Tiri vanhu vana. Ndiunzire ndiro ina.', 4, 'woman', 'plate', '"Tiri vanhu vana" = we are four people.', "« Tiri vanhu vana » = nous sommes quatre.", scene='kitchen')),
    (20, cook(None, 'Huyai mudye! Tora, gara pasi.', 'eat', 'woman', ['sit', 'stand', 'water'], 'Dinner: come and eat!', "Le dîner : venez manger !")),
], [A1, A2, A3, A4])

A7 = boss('sn-k3a7-',
          m(None, 'The school test. The teacher: "Verenga kubva pa potsi kusvika pa gumi." What must you do?', "L'épreuve de l'école. L'enseignant : « Verenga kubva pa potsi kusvika pa gumi. » Que dois-tu faire ?",
            'Count from one to ten', ['Count from one to ten', 'Write your name', 'Go home', 'Sit down'],
            ['Compter de un à dix', 'Écrire ton nom', 'Rentrer', "T'asseoir"],
            ex='"Verenga" = count, "kubva pa ... kusvika pa" = from ... to.', exf="« Verenga » = compte, « kubva pa ... kusvika pa » = de ... à.",
            talk=talk('elder', 'Verenga kubva pa potsi kusvika pa gumi.', False, 'Zvakanaka!')),
          m(None, 'The teacher: "Uri mudzidzi akanaka!" What are you?', "L'enseignant : « Uri mudzidzi akanaka ! » Que es-tu ?", 'A good student',
            ['A good student', 'A late student', 'A teacher', 'A trader'], ['Un bon élève', 'Un élève en retard', 'Un enseignant', 'Un commerçant'],
            ex='"Mudzidzi akanaka" = a good student: your title for this stage!', exf="« Mudzidzi akanaka » = un bon élève : ton titre !",
            talk=talk('elder', 'Uri mudzidzi akanaka!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('sn-k3a-1', 'Chikoro: at school', "Chikoro : à l'école", A1),
      ('sn-k3a-2', "Rufaro's food stall", "L'étal de Rufaro", A2),
      ('sn-k3a-3', "Imba yekubikira: in Amai's kitchen", "Imba yekubikira : dans la cuisine d'Amai", A3),
      ('sn-k3a-4', 'Kuverenga: counting to ten', "Kuverenga : compter jusqu'à dix", A4),
      ('sn-k3a-5', 'Revision: the school chest', "Révision : le coffre de l'école", A5),
      ('sn-k3a-6', 'School, stall and home: a full day', "L'école, l'étal et la maison : une journée", A6),
      ('sn-k3a-7', 'The school test', "L'épreuve de l'école", A7)]

# ══ Section 2: in the classroom (Igbo: read / write, listen, I don't understand, school things) ══
A = 'sn-k3b1-'
B1 = topic(A, [
    ('Kuverenga', 'To read, to count', 'Lire, compter', None, None),
    ('Kunyora', 'To write', 'Écrire', None, None),
    ('Kudzidza', 'To learn', 'Apprendre', None, None),
    ('Tsamba', 'Letter', 'Lettre', None, None),
    ('Penzura', 'Pencil', 'Crayon', None, None),
    ('Chidzidzo', 'Lesson', 'Leçon', None, None),
], [
    (1, m(None, 'The teacher says "Verenga bhuku." What must you do?', "L'enseignant dit « Verenga bhuku. » Que dois-tu faire ?", 'Read the book',
          ['Read the book', 'Close the book', 'Write a letter', 'Go home'], ['Lire le livre', 'Fermer le livre', 'Écrire une lettre', 'Rentrer'])),
    (4, school(None, 'Vhura bhuku rako, verenga.', 'book', 'Open your book and read.', "Ouvre ton livre et lis.")),
    (8, school(None, 'Nyora zita rako.', 'write', '"Nyora zita rako" = write your name.', "« Nyora zita rako » = écris ton nom.", board='clean')),
    (12, m(None, 'Rufaro: "Ndiri kudzidza chiShona." What is she doing?', 'Rufaro : « Ndiri kudzidza chiShona. » Que fait-elle ?', 'Learning Shona',
           ['Learning Shona', 'Cooking', 'Selling corn', 'Sleeping'], ['Elle apprend le shona', 'Elle cuisine', 'Elle vend du maïs', 'Elle dort'],
           talk=talk('woman', 'Ndiri kudzidza chiShona!', True))),
    (16, m(None, 'You need something to write with. What do you ask for?', "Il te faut de quoi écrire. Que demandes-tu ?", 'Penzura', ['Penzura', 'Bhora', 'Bhanana', 'Huni'])),
])

A = 'sn-k3b2-'
B2 = topic(A, [
    ('Teererai', 'Listen (all of you)', 'Écoutez', '"-ai" at the end = all of you: Teererai = listen, everyone.', "« -ai » à la fin = vous tous : Teererai = écoutez."),
    ('Nyararai', 'Be quiet (all of you)', 'Taisez-vous', None, None),
    ('Simukai', 'Stand up (all of you)', 'Levez-vous', None, None),
    ('Garai pasi', 'Sit down (all of you)', 'Asseyez-vous', None, None),
    ('Maita zvakanaka', 'Well done, all', 'Bravo à tous', '"Maita zvakanaka" = you (all) did well.', "« Maita zvakanaka » = vous avez bien fait."),
    ('Waita zvakanaka', 'Well done (you)', 'Bravo (toi)', None, None),
], [
    (1, m(None, 'The class is noisy. The teacher says "Nyararai!" What does he want?', "La classe est bruyante. L'enseignant dit « Nyararai ! » Que veut-il ?", 'Silence',
          ['Silence', 'Food', 'Music', 'A story'], ['Le silence', 'À manger', 'De la musique', 'Une histoire'])),
    (5, school(None, 'Simukai!', 'stand', 'Stand up, everyone.', "Levez-vous, tout le monde.")),
    (9, school(None, 'Garai pasi.', 'sit', 'Sit down, everyone.', "Asseyez-vous, tout le monde.", seated=False)),
    (13, m(None, 'You answer well. The teacher says "Waita zvakanaka!" What do you answer?', "Tu réponds bien. L'enseignant dit « Waita zvakanaka ! » Que réponds-tu ?", 'Tatenda, mudzidzisi',
           ['Tatenda, mudzidzisi', 'Waita zvakanaka', 'Kwete', 'Ndine urombo'], talk=talk('elder', 'Waita zvakanaka!', True, 'Tatenda, mudzidzisi!'))),
    (17, school(None, 'Teererai! Ratidza bhodhi.', 'point', 'Listen, and point at the board.', "Écoutez, et montre le tableau.")),
])

A = 'sn-k3b3-'
B3 = topic(A, [
    ('Handizivi', "I don't know", 'Je ne sais pas', '"Ndinoziva" = I know; "handizivi" = I do not know (ha- at the start).', "« Ndinoziva » = je sais ; « handizivi » = je ne sais pas (ha- au début)."),
    ('Ndinoziva', 'I know', 'Je sais', None, None),
    ('Handinzwisisi', 'I do not understand', 'Je ne comprends pas', None, None),
    ('Ndine mubvunzo', 'I have a question', "J'ai une question", '"Mubvunzo" = a question.', "« Mubvunzo » = une question."),
    ('Dzokorora', 'Say it again', 'Répète', None, None),
    ('Zvishoma nezvishoma', 'Slowly', 'Doucement', '"Zvishoma nezvishoma" = little by little: slowly.', "« Zvishoma nezvishoma » = petit à petit : doucement."),
], [
    (2, m(None, 'The teacher asks a hard question. You have no idea. What do you say?', "L'enseignant pose une question difficile. Tu n'en sais rien. Que dis-tu ?", 'Handizivi',
          ['Handizivi', 'Ndinoziva', 'Waita zvakanaka', 'Tatenda'])),
    (6, m(None, 'You put up your hand to ask something. What do you say?', 'Tu lèves la main pour demander quelque chose. Que dis-tu ?', 'Mudzidzisi, ndine mubvunzo',
          ['Mudzidzisi, ndine mubvunzo', 'Mudzidzisi, fambai zvakanaka', 'Mudzidzisi, chisarai zvakanaka', 'Mudzidzisi, tora'])),
    (10, m(None, 'The teacher speaks too fast. What do you say?', "L'enseignant parle trop vite. Que dis-tu ?", 'Ndapota, dzokorora zvishoma nezvishoma',
           ['Ndapota, dzokorora zvishoma nezvishoma', 'Handizivi', 'Waita zvakanaka', 'Nyararai'])),
    (14, ty(None, 'Tell the teacher you do not understand.', "Dis à l'enseignant que tu ne comprends pas.", 'Handinzwisisi')),
    (18, m(None, 'Now you know the answer. What do you say?', 'Maintenant tu connais la réponse. Que dis-tu ?', 'Ndinoziva', ['Ndinoziva', 'Handizivi', 'Handinzwisisi', 'Dzokorora'])),
])

A = 'sn-k3b4-'
B4 = topic(A, [
    ('Une penzura here?', 'Do you have a pencil?', 'As-tu un crayon ?', '"Une" = you have; "here?" at the end makes a yes / no question.', "« Une » = tu as ; « here ? » à la fin fait une question oui / non."),
    ('Ndinayo', 'I have it', "Je l'ai", None, None),
    ('Handinayo', "I don't have it", "Je ne l'ai pas", None, None),
    ('Ndikweretewo', 'Lend me', 'Prête-moi', None, None),
    ('Tafura', 'Table, desk', 'Table, bureau', None, None),
    ('Nguva yekuzorora', 'Break time', 'La récréation', '"Nguva" = time, "kuzorora" = to rest.', "« Nguva » = temps, « kuzorora » = se reposer."),
], [
    (1, m(None, 'Tinashe: "Une penzura here?" What does he ask?', 'Tinashe : « Une penzura here ? » Que demande-t-il ?', 'Do you have a pencil?',
          ['Do you have a pencil?', 'Is this your book?', 'Where is the school?', 'Are you hungry?'],
          ['As-tu un crayon ?', "C'est ton livre ?", "Où est l'école ?", 'As-tu faim ?'], talk=talk('ugo', 'Une penzura here?', False, 'Hongu, ndinayo!'))),
    (5, m(None, 'You have no pencil. What do you answer?', "Tu n'as pas de crayon. Que réponds-tu ?", 'Kwete, handinayo',
          ['Kwete, handinayo', 'Hongu, ndinayo', 'Ndinoziva', 'Waita zvakanaka'])),
    (9, m(None, 'Rufaro: "Ndikweretewo penzura yako." What does she want?', "Rufaro : « Ndikweretewo penzura yako. » Que veut-elle ?", 'To borrow your pencil',
          ['To borrow your pencil', 'To buy your book', 'To sit at your desk', 'To go home'],
          ['Emprunter ton crayon', 'Acheter ton livre', "S'asseoir à ton bureau", 'Rentrer'])),
    (13, school(None, 'Nguva yekuzorora! Tora bhegi rako.', 'bag', 'Break time has come: take your bag.', "C'est la récréation : prends ton sac.")),
    (17, school(None, 'Ndapota, pukuta bhodhi.', 'erase', 'Wipe the board, please.', "Efface le tableau, s'il te plaît.")),
])

B5 = revision('sn-k3b5-', [B1, B2, B3, B4])

B6 = day('sn-k3b6-', [
    (1, school(None, 'Teererai! Simukai!', 'stand', 'Listen: stand up!', "Écoutez : levez-vous !")),
    (4, school(None, 'Garai pasi, vhurai mabhuku.', 'book', 'Sit and open your books.', "Asseyez-vous et ouvrez vos livres.")),
    (7, m(None, 'Rufaro has no pencil. What does she ask you?', "Rufaro n'a pas de crayon. Que te demande-t-elle ?", 'Ndikweretewo penzura',
          ['Ndikweretewo penzura', 'Nyararai', 'Waita zvakanaka', 'Handizivi'])),
    (10, school(None, 'Nyora zita rako pabhodhi.', 'write', 'Write your name on the board.', "Écris ton nom au tableau.", board='clean')),
    (13, m(None, 'The teacher: "Waita zvakanaka!" You answer:', "L'enseignant : « Waita zvakanaka ! » Tu réponds :", 'Tatenda', ['Tatenda', 'Waita zvakanaka', 'Ndine urombo', 'Kwete'])),
    (16, school(None, 'Nguva yekuzorora! Tora bhegi rako.', 'bag', 'Break time: take your bag.', "La récré : prends ton sac.")),
], [B1, B2, B3, B4])

B7 = boss('sn-k3b7-',
          m(None, 'The classroom test. The teacher asks a word you do not know. Best answer?', "L'épreuve de la classe. L'enseignant demande un mot que tu ne connais pas. Meilleure réponse ?",
            'Handizivi, ndapota dzokorora', ['Handizivi, ndapota dzokorora', 'Waita zvakanaka', 'Nyararai', 'Fambai zvakanaka'], talk=talk('elder', 'Muti chii?', False)),
          m(None, 'The teacher smiles: "Wadzidza zvakanaka!" What does he say?', "L'enseignant sourit : « Wadzidza zvakanaka ! » Que dit-il ?", 'You learned well!',
            ['You learned well!', 'You are late!', 'Go home!', 'Be quiet!'], ['Tu as bien appris !', 'Tu es en retard !', 'Rentre !', 'Tais-toi !'],
            talk=talk('elder', 'Wadzidza zvakanaka!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('sn-k3b-1', 'Kuverenga, kunyora: read and write', 'Kuverenga, kunyora : lire et écrire', B1),
      ('sn-k3b-2', 'Teererai! Nyararai! Class commands', 'Teererai ! Nyararai ! Les ordres de la classe', B2),
      ('sn-k3b-3', 'Handizivi: when you do not know', 'Handizivi : quand tu ne sais pas', B3),
      ('sn-k3b-4', 'Une penzura here? School things', "Une penzura here ? Les affaires d'école", B4),
      ('sn-k3b-5', 'Revision: the classroom chest', 'Révision : le coffre de la classe', B5),
      ('sn-k3b-6', 'A school day', "Une journée d'école", B6),
      ('sn-k3b-7', 'The classroom test', "L'épreuve de la classe", B7)]

# ══ Section 3: numbers 11-20 and age (Igbo: counting up at the stall, afọ ole ka ị dị?, prices) ══
A = 'sn-k3c1-'
C1 = topic(A, [
    ('Gumi nerimwe', 'Eleven', 'Onze', '"Gumi nerimwe" = ten and one: eleven.', "« Gumi nerimwe » = dix et un : onze."),
    ('Gumi nembiri', 'Twelve', 'Douze', None, None),
    ('Gumi nenhatu', 'Thirteen', 'Treize', None, None),
    ('Gumi nemana', 'Fourteen', 'Quatorze', None, None),
    ('Gumi neshanu', 'Fifteen', 'Quinze', None, None),
    ('Sere', 'Eight', 'Huit', None, None),
], [
    (1, m(None, 'How is "eleven" made in Shona?', 'Comment se forme « onze » en shona ?', 'Ten and one: gumi nerimwe',
          ['Ten and one: gumi nerimwe', 'Two fives', 'A new word', 'Twenty minus nine'], ['Dix et un : gumi nerimwe', 'Deux cinq', 'Un mot nouveau', 'Vingt moins neuf'])),
    (5, count(None, 'Ndipe mabhanana masere.', 8, 'woman', 'plantain', '"Masere" = eight (sere).', "« Masere » = huit (sere).")),
    (9, count(None, 'Mabhanana mapfumbamwe, ndapota.', 9, 'elder', 'plantain', '"Mapfumbamwe" = nine (pfumbamwe).', "« Mapfumbamwe » = neuf (pfumbamwe).")),
    (13, m(None, 'What is "gumi nembiri"?', "Que vaut « gumi nembiri » ?", '12', ['12', '2', '20', '11'])),
    (17, count(None, 'Ndiunzire ndiro gumi.', 10, 'woman', 'plate', 'Ten plates: a big family!', "Dix assiettes : une grande famille !", scene='kitchen')),
])

A = 'sn-k3c2-'
C2 = topic(A, [
    ('Gumi nenhanhatu', 'Sixteen', 'Seize', None, None),
    ('Gumi nenomwe', 'Seventeen', 'Dix-sept', None, None),
    ('Gumi nesere', 'Eighteen', 'Dix-huit', None, None),
    ('Gumi nepfumbamwe', 'Nineteen', 'Dix-neuf', None, None),
    ('Makumi maviri', 'Twenty', 'Vingt', '"Makumi maviri" = two tens: twenty.', "« Makumi maviri » = deux dizaines : vingt."),
    ('Tese', 'All of us', 'Nous tous', None, None),
], [
    (2, m(None, 'Which number is "makumi maviri"?', 'Quel nombre est « makumi maviri » ?', '20', ['20', '12', '2', '10'])),
    (6, m(None, 'Count on: gumi neshanu, gumi nenhanhatu, ...?', 'Continue : gumi neshanu, gumi nenhanhatu, ... ?', 'Gumi nenomwe',
          ['Gumi nenomwe', 'Gumi nemana', 'Makumi maviri', 'Gumi nerimwe'])),
    (10, m(None, 'Rufaro has 19 oranges. How does she say 19?', 'Rufaro a 19 oranges. Comment dit-elle 19 ?', 'Gumi nepfumbamwe',
           ['Gumi nepfumbamwe', 'Gumi nesere', 'Pfumbamwe', 'Makumi maviri'])),
    (14, ty(None, 'Type "twenty" in Shona.', 'Écris « vingt » en shona.', 'Makumi maviri')),
    (18, m(None, '"Tese tiri makumi maviri." How many are you?', '« Tese tiri makumi maviri. » Combien êtes-vous ?', '20', ['20', '12', '10', '2'],
           ex='"Tese" = all of us, "tiri" = we are.', exf="« Tese » = nous tous, « tiri » = nous sommes.")),
])

A = 'sn-k3c3-'
C3 = topic(A, [
    ('Une makore mangani?', 'How old are you?', 'Quel âge as-tu ?', '"Une makore mangani?" = you have how many years?', "« Une makore mangani ? » = tu as combien d'années ?"),
    ('Ndine makore', 'I am ... years old', "J'ai ... ans", '"Ndine makore gumi" = I am ten. With makore the number agrees: gumi nemaviri = 12.',
     "« Ndine makore gumi » = j'ai dix ans. Avec makore le nombre s'accorde : gumi nemaviri = 12."),
    ('Makore', 'Years', 'Ans', None, None),
    ('Gore', 'Year', 'Année', None, None),
    ('Mukoma', 'Older brother or sister', 'Grand frère, grande sœur', None, None),
    ('Mudiki', 'The younger one, small', 'Le plus jeune, petit', None, None),
], [
    (1, m(None, 'Tinashe: "Une makore mangani?" What does he ask?', 'Tinashe : « Une makore mangani ? » Que demande-t-il ?', 'How old are you?',
          ['How old are you?', 'What is your name?', 'Where do you live?', 'How much is it?'],
          ['Quel âge as-tu ?', "Comment tu t'appelles ?", 'Où habites-tu ?', 'Combien ça coûte ?'],
          talk=talk('ugo', 'Une makore mangani?', False, 'Ndine makore gumi nemaviri!'))),
    (5, m(None, 'Tinashe: "Ndine makore gumi nemaviri." How old is he?', 'Tinashe : « Ndine makore gumi nemaviri. » Quel âge a-t-il ?', '12', ['12', '2', '20', '11'])),
    (9, ty(None, 'Say you are ten years old.', 'Dis que tu as dix ans.', 'Ndine makore gumi')),
    (13, m(None, 'Rufaro is 14, Tinashe 12. Who is the "mukoma"?', 'Rufaro a 14 ans, Tinashe 12. Qui est le « mukoma » ?', 'Rufaro', ['Rufaro', 'Tinashe', 'Both', 'Nobody'],
           ['Rufaro', 'Tinashe', 'Les deux', 'Personne'], ex='"Mukoma" = the older one: Rufaro. Tinashe is the "mudiki", the younger one.',
           exf="« Mukoma » = l'aînée : Rufaro. Tinashe est le « mudiki », le plus jeune.")),
    (17, m(None, 'Sekuru: "Ndine makore makumi manomwe." Is he young?', 'Sekuru : « Ndine makore makumi manomwe. » Est-il jeune ?', 'No, he is 70',
           ['No, he is 70', 'Yes, he is 7', 'Yes, he is 17', 'No, he is 20'], ['Non, il a 70 ans', 'Oui, il a 7 ans', 'Oui, il a 17 ans', 'Non, il a 20 ans'],
           ex='"Makumi manomwe" = seven tens: seventy.', exf="« Makumi manomwe » = sept dizaines : soixante-dix.")),
])

A = 'sn-k3c4-'
C4 = topic(A, [
    ('Zuva rekuzvarwa', 'Birthday', 'Anniversaire', '"Zuva" = day, "rekuzvarwa" = of being born.', "« Zuva » = jour, « rekuzvarwa » = de la naissance."),
    ('Makorokoto', 'Congratulations', 'Félicitations', '"Makorokoto" = congratulations: said at birthdays and for good news.', "« Makorokoto » = félicitations : aux anniversaires et pour les bonnes nouvelles."),
    ('Mwari vakuropafadze', 'God bless you', 'Que Dieu te bénisse', '"Mwari vakuropafadze" = may God bless you.', "« Mwari vakuropafadze » = que Dieu te bénisse."),
    ('Chipo', 'Gift', 'Cadeau', '"Chipo" = gift: it is also a name.', "« Chipo » = cadeau : c'est aussi un prénom."),
    ('Rufaro', 'Joy', 'Joie', '"Rufaro" = joy: it is also a name, like our Rufaro.', "« Rufaro » = la joie : c'est aussi un prénom, comme notre Rufaro."),
    ('Nhasi izuva rangu rekuzvarwa', 'Today is my birthday', "Aujourd'hui c'est mon anniversaire", None, None),
], [
    (1, m(None, 'Rufaro: "Nhasi izuva rangu rekuzvarwa!" What do you say?', "Rufaro : « Nhasi izuva rangu rekuzvarwa ! » Que dis-tu ?", 'Makorokoto!',
          ['Makorokoto!', 'Fambai zvakanaka!', 'Ndine urombo!', 'Nyararai!'], talk=talk('woman', 'Nhasi izuva rangu rekuzvarwa!', True, 'Tatenda!'))),
    (5, m(None, 'You give Rufaro a present. What is it called?', 'Tu offres un cadeau à Rufaro. Comment ça se dit ?', 'Chipo', ['Chipo', 'Rufaro', 'Gore', 'Makore'])),
    (9, m(None, 'Rufaro is 13 today. How does she say it?', "Rufaro a 13 ans aujourd'hui. Comment le dit-elle ?", 'Ndine makore gumi nematatu',
          ['Ndine makore gumi nematatu', 'Ndine makore matatu', 'Ndine makore makumi matatu', 'Ndine makore gumi'])),
    (13, cook(None, 'Ndiunzire chikafu, tiri kupemberera!', 'food', 'woman', ['plate', 'wood', 'pepper'], 'A birthday meal: bring the food ("tiri kupemberera" = we are celebrating).',
              "Un repas d'anniversaire : apporte le repas (« tiri kupemberera » = on fait la fête).")),
    (17, ty(None, 'Congratulate Rufaro on her birthday.', 'Félicite Rufaro pour son anniversaire.', 'Makorokoto')),
])

C5 = revision('sn-k3c5-', [C1, C2, C3, C4])

C6 = day('sn-k3c6-', [
    (1, m(None, "Rufaro's birthday party. Tinashe asks her \"Une makore mangani?\" She is 13. What does she say?", "La fête de Rufaro. Tinashe lui demande « Une makore mangani ? » Elle a 13 ans. Que dit-elle ?",
          'Ndine makore gumi nematatu', ['Ndine makore gumi nematatu', 'Ndine makore gumi nematanhatu', 'Ndine makore makumi maviri', 'Handizivi'])),
    (5, count(None, 'Ndiunzire ndiro gumi.', 10, 'woman', 'plate', 'Ten plates for the party.', "Dix assiettes pour la fête.", scene='kitchen')),
    (9, count(None, 'Ndipe mabhanana masere.', 8, 'woman', 'plantain', 'Eight bananas for the party.', "Huit bananes pour la fête.")),
    (13, m(None, 'Everyone sings for Rufaro. What do they say?', "Tout le monde chante pour Rufaro. Que disent-ils ?", 'Makorokoto',
           ['Makorokoto', 'Fambai zvakanaka', 'Chisarai zvakanaka', 'Ndine urombo'])),
    (17, m(None, '20 friends come. How many?', '20 amis viennent. Combien ?', 'Makumi maviri', ['Makumi maviri', 'Gumi nembiri', 'Gumi', 'Gumi neshanu'])),
], [C1, C2, C3, C4])

C7 = boss('sn-k3c7-',
          m(None, 'The numbers test. The teacher writes 15. What is it?', "L'épreuve des nombres. L'enseignant écrit 15. Qu'est-ce que c'est ?", 'Gumi neshanu',
            ['Gumi neshanu', 'Gumi nemana', 'Shanu', 'Makumi maviri'], talk=talk('elder', 'Iyi inhamba ipi?', False)),
          m(None, 'The teacher: "Unoziva kuverenga!" What does he say?', "L'enseignant : « Unoziva kuverenga ! » Que dit-il ?", 'You know how to count!',
            ['You know how to count!', 'You are hungry!', 'Go home!', 'Close the book!'], ['Tu sais compter !', 'Tu as faim !', 'Rentre !', 'Ferme le livre !'],
            ex='"Kuverenga" = to count (and to read).', exf="« Kuverenga » = compter (et lire).", talk=talk('elder', 'Unoziva kuverenga!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('sn-k3c-1', 'Gumi nerimwe: numbers 8-15', 'Gumi nerimwe : les nombres 8-15', C1),
      ('sn-k3c-2', 'Makumi maviri: numbers to twenty', "Makumi maviri : les nombres jusqu'à vingt", C2),
      ('sn-k3c-3', 'Une makore mangani? How old are you?', 'Une makore mangani ? Quel âge as-tu ?', C3),
      ('sn-k3c-4', 'Makorokoto! Birthdays', 'Makorokoto ! Les anniversaires', C4),
      ('sn-k3c-5', 'Revision: the numbers chest', 'Révision : le coffre des nombres', C5),
      ('sn-k3c-6', "Rufaro's birthday", "L'anniversaire de Rufaro", C6),
      ('sn-k3c-7', 'The numbers test', "L'épreuve des nombres", C7)]

if __name__ == '__main__':
    lk.write(START, END, 3, {1: S1, 2: S2, 3: S3})
