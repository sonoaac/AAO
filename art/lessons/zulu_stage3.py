"""Zulu stage 3, Isikole nesitolo sokudla (school and Nomsa's food stall): 3 sections x 7 lessons (12/13, notes/zulu-plan.md).
  1 School, food and counting (classroom acts with Thisha, Nomsa's food stall, the kitchen, counting 1-10 with things)
  2 In the classroom (funda / bhala, lalelani / thulani, angazi / angizwa, school things, asking + answering)
  3 Numbers 11-20 and age (ishumi na- = ten and ..., amashumi amabili, Uneminyaka emingaki?, birthdays)
Scenes (Zulu renders, art/blender/zulu_scene.py): school, food, kitchen. Run AFTER zulu_stage2.py:
  python art/lessons/zulu_stage3.py      (sources: art/ZULU_RESEARCH.md; every line needs native review)
Numbers with things agree with the thing: o-bhanana / o-pelepele (class 2a) take aba- (ababili, abathathu, abayisithupha),
amapuleti (class 6) take ama- (amabili, amahlanu, ayishumi). Counting out loud: kunye, kubili, kuthathu ... ishumi."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('zk', Path(__file__).resolve().parent / 'zulu_kit.py')
zk = importlib.util.module_from_spec(spec); spec.loader.exec_module(zk)
m, ty, talk, act, WHO = zk.m, zk.ty, zk.talk, zk.act, zk.WHO
topic, day, revision, boss = zk.topic, zk.day, zk.revision, zk.boss
START, END = '  // >>> stage-3 (art/lessons/zulu_stage3.py)', '  // <<< stage-3'

# ── scene helpers (labels must match SCHOOL_ACTIONS / FOOD_ACTIONS / KITCHEN_ACTIONS, same as swahili_stage3.py) ─────
ACT = {'sit': ('Sit down', 'Assieds-toi'), 'stand': ('Stand up', 'Lève-toi'), 'bag': ('Take your bag', 'Prends ton sac'),
       'point': ('Point at the board', 'Montre le tableau'), 'erase': ('Wipe the board', 'Efface le tableau'),
       'write': ('Write your name on the board', 'Écris ton nom au tableau'), 'book': ('Open your book', 'Ouvre ton livre')}
ORDER = list(ACT)


def school(i, line, goal, ex, exf, seated=True, board='writing', book='closed'):
    """The teacher (uthisha) says `line`; the learner's own character does it."""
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


# ══ Section 1: school, food and counting ═══════════════════════════════════════════════════════════════════════
A = 'zu-k3a1-'
A1 = topic(A, [
    ('Uthisha', 'Teacher', 'Enseignant(e)', '"Uthisha" = teacher. Pupils call them "Thisha".', "« Uthisha » = enseignant. Les élèves disent « Thisha »."),
    ('Umfundi', 'Student', 'Élève', '"Umfundi" = student: from funda = learn, read.', "« Umfundi » = élève : de funda = apprendre, lire."),
    ('Isikhwama', 'Bag', 'Sac', None, None),
    ('Ibhodi', 'Board', 'Tableau', None, None),
    ('Incwadi', 'Book, letter', 'Livre, lettre', '"Incwadi" = a book, and also a letter you send.', "« Incwadi » = un livre, et aussi une lettre."),
    ('Ishoki', 'Chalk', 'Craie', None, None),
    ('Ikilasi', 'Classroom', 'Salle de classe', None, None),
], [
    (1, school(None, 'Sukumani!', 'stand', 'Class starts: "Sukumani!" = stand up (to the whole class: -ni). Tap yourself.',
               "La classe commence : « Sukumani ! » = levez-vous (à toute la classe : -ni). Touche-toi.")),
    (3, m(None, 'The class greets the teacher in the morning. What do they say?', "La classe salue l'enseignant le matin. Que dit-elle ?",
          'Sawubona, Thisha', ['Sawubona, Thisha', 'Lala kahle', 'Hamba kahle', 'Cha'],
          ex='The whole class greets together: "Sawubona, Thisha!" The teacher answers "Sanibonani, bafundi!"',
          exf="Toute la classe salue : « Sawubona, Thisha ! » L'enseignant répond « Sanibonani, bafundi ! »")),
    (5, school(None, 'Hlalani phansi.', 'sit', '"Hlalani phansi" = sit down (all of you). Tap your bench.', "« Hlalani phansi » = asseyez-vous. Touche ton banc.", seated=False)),
    (8, school(None, 'Thatha isikhwama sakho.', 'bag', '"Thatha" = take, "isikhwama sakho" = your bag.', "« Thatha » = prends, « isikhwama sakho » = ton sac.")),
    (11, school(None, 'Khomba ibhodi.', 'point', '"Khomba" = point at.', "« Khomba » = montre du doigt.")),
    (14, school(None, 'Sula ibhodi.', 'erase', '"Sula" = wipe. Fetch the duster from the table.', "« Sula » = efface. Va chercher la brosse.")),
    (17, school(None, 'Bhala igama lakho ebhodini.', 'write', '"Bhala" = write, "igama lakho" = your name, "ebhodini" = on the board.',
                "« Bhala » = écris, « igama lakho » = ton nom, « ebhodini » = au tableau.", board='clean')),
    (20, school(None, 'Vula incwadi.', 'book', '"Vula" = open (like the door at home).', "« Vula » = ouvre (comme la porte à la maison).")),
])

A = 'zu-k3a2-'
A2 = topic(A, [
    ('Umbila', 'Corn, mealies', 'Maïs', '"Umbila" = maize: roasted mealies are a street snack.', "« Umbila » = maïs : le maïs grillé est un en-cas de rue."),
    ('Upelepele', 'Pepper', 'Piment', None, None),
    ('Ubhanana', 'Banana, plantain', 'Banane, plantain', None, None),
    ('Imali', 'Money', 'Argent', None, None),
    ('Ukudla', 'Food; to eat', 'Nourriture ; manger', '"Ukudla" = food, and also "to eat".', "« Ukudla » = nourriture, et aussi « manger »."),
    ('Malini?', 'How much?', 'Combien ?', '"Malini?" = how much money?', "« Malini ? » = combien d'argent ?"),
    ('Isitolo', 'Shop, stall', 'Boutique, étal', None, None),
], [
    (1, sell(None, 'Ngicela umbila.', 'corn', 'woman', ['pepper', 'yam', 'plantain'],
             '"Ngicela umbila" = may I have corn.', "« Ngicela umbila » = puis-je avoir du maïs.")),
    (4, sell(None, 'Nginike upelepele.', 'pepper', 'ugo', ['corn', 'yam', 'money'], '"Upelepele" = pepper.', "« Upelepele » = piment.")),
    (7, sell(None, 'Ngifuna ubhanana, ngicela.', 'plantain', 'elder', ['corn', 'pepper', 'yam'],
             '"Ngifuna" = I want, "ubhanana" = banana, plantain.', "« Ngifuna » = je veux, « ubhanana » = banane.")),
    (10, sell(None, 'Thatha imali.', 'money', 'woman', ['corn', 'plantain', 'yam'], '"Thatha imali" = take the money.', "« Thatha imali » = prends l'argent.")),
    (13, sell(None, 'Nginike idumbe, mntanami.', 'yam', 'elder', ['pepper', 'plantain', 'money'], '"Idumbe" = taro root (the big root on the stall).', "« Idumbe » = taro.")),
    (16, m(None, 'A customer asks "Malini?" What does she want to know?', 'Une cliente demande « Malini ? » Que veut-elle savoir ?', 'The price',
           ['The price', 'Your name', 'The time', 'The way home'], ['Le prix', 'Ton nom', "L'heure", 'Le chemin de la maison'],
           ex='"Malini?" = how much? The answer is in rand: "Amarandi amahlanu" = five rand.', exf="« Malini ? » = combien ? On répond en rands : « Amarandi amahlanu » = cinq rands.",
           talk=talk('woman', 'Malini?', False, 'Amarandi amahlanu!'))),
    (19, sell(None, 'Ngiyabonga! Thatha imali.', 'money', 'ugo', ['corn', 'pepper', 'yam'], 'Last customer: take the money. Well done at the stall!',
              "Dernier client : prends l'argent. Bravo à l'étal !")),
])

A = 'zu-k3a3-'
A3 = topic(A, [
    ('Ikhishi', 'Kitchen', 'Cuisine', None, None),
    ('Izinkuni', 'Firewood', 'Bois de chauffe', None, None),
    ('Usawoti', 'Salt', 'Sel', None, None),
    ('Ipuleti', 'Plate', 'Assiette', '"Ipuleti" = plate; many: "amapuleti".', "« Ipuleti » = assiette ; plusieurs : « amapuleti »."),
    ('Ibhodwe', 'Cooking pot', 'Marmite', None, None),
    ('Kuvuthiwe', 'It is cooked', "C'est cuit", None, None),
    ('Isitshulu', 'Stew', 'Ragoût', '"Isitshulu" = stew, served with uphuthu (crumbly maize porridge).', "« Isitshulu » = ragoût, servi avec l'uphuthu (bouillie de maïs émiettée)."),
], [
    (1, cook(None, 'Letha izinkuni zomlilo.', 'wood', 'woman', ['salt', 'water', 'plate'],
             '"Letha izinkuni" = bring firewood, "zomlilo" = for the fire.', "« Letha izinkuni » = apporte du bois, « zomlilo » = pour le feu.")),
    (4, cook(None, 'Letha usawoti.', 'salt', 'woman', ['pepper', 'wood', 'food'], '"Usawoti" = salt.', "« Usawoti » = sel.")),
    (7, cook(None, 'Letha upelepele.', 'pepper', 'woman', ['salt', 'water', 'stand'], '"Upelepele" = pepper: for the stew.', "« Upelepele » = piment : pour le ragoût.")),
    (10, cook(None, 'Letha amanzi.', 'water', 'ugo', ['wood', 'plate', 'sit'], '"Amanzi" = water.', "« Amanzi » = eau.")),
    (13, cook(None, 'Letha amapuleti.', 'plate', 'woman', ['food', 'salt', 'water'], '"Amapuleti" = plates.', "« Amapuleti » = assiettes.")),
    (16, cook(None, 'Ukudla kuvuthiwe. Kulethe.', 'food', 'woman', ['plate', 'wood', 'pepper'], '"Kuvuthiwe" = it is cooked; "kulethe" = bring it.',
              "« Kuvuthiwe » = c'est cuit ; « kulethe » = apporte-le.")),
    (19, cook(None, 'Woza udle! Thatha, uhlale.', 'eat', 'woman', ['sit', 'stand', 'water'], '"Woza udle" = come and eat; "thatha, uhlale" = take it and sit.',
              "« Woza udle » = viens manger ; « thatha, uhlale » = prends et assieds-toi.")),
])

A = 'zu-k3a4-'
A4 = topic(A, [
    ('Kunye', 'One', 'Un', '"Kunye, kubili, kuthathu" = one, two, three: counting out loud.', "« Kunye, kubili, kuthathu » = un, deux, trois : compter à voix haute."),
    ('Kubili', 'Two', 'Deux', None, None),
    ('Kuthathu', 'Three', 'Trois', None, None),
    ('Kune', 'Four', 'Quatre', None, None),
    ('Kuhlanu', 'Five', 'Cinq', None, None),
    ('Isithupha', 'Six', 'Six', '"Isithupha" = six: it also means thumb (five fingers, then the thumb of the other hand).',
     "« Isithupha » = six : ça veut aussi dire pouce (cinq doigts, puis le pouce de l'autre main)."),
    ('Isikhombisa', 'Seven', 'Sept', '"Isikhombisa" = seven: the pointing finger (khomba = point).', "« Isikhombisa » = sept : le doigt qui montre (khomba = montrer)."),
    ('Ishumi', 'Ten', 'Dix', None, None),
], [
    (2, count(None, 'Nginike obhanana ababili.', 2, 'woman', 'plantain', 'Obhanana ababili = two plantains. The number comes AFTER the thing and takes its aba-.',
              "Obhanana ababili = deux plantains. Le nombre vient APRÈS la chose et prend son aba-.")),
    (5, count(None, 'Obhanana abathathu, ngicela.', 3, 'elder', 'plantain', 'Three plantains.', "Trois plantains.")),
    (8, count(None, 'Ngifuna opelepele abane.', 4, 'ugo', 'pepper', '"Abane" = four (people-like words).', "« Abane » = quatre.")),
    (11, count(None, 'Letha amapuleti amahlanu.', 5, 'woman', 'plate', 'Five plates for the family dinner (ama- words take ama-hlanu).', "Cinq assiettes pour le dîner.", scene='kitchen')),
    (14, count(None, 'Nginike opelepele abayisithupha.', 6, 'elder', 'pepper', '"Abayisithupha" = six (aba + yi + isithupha).', "« Abayisithupha » = six.")),
    (16, m(None, 'Count on: kuhlanu, isithupha, isikhombisa, isishiyagalombili ... What comes next?', 'Continue : kuhlanu, isithupha, isikhombisa, isishiyagalombili ... Quel nombre vient ensuite ?', 'Isishiyagalolunye',
           ['Isishiyagalolunye', 'Ishumi', 'Kune', 'Kunye'], ex='isishiyagalombili = 8 (leave out two), isishiyagalolunye = 9 (leave out one), ishumi = 10.',
           exf="isishiyagalombili = 8 (en laisser deux), isishiyagalolunye = 9 (en laisser un), ishumi = 10.")),
    (17, count(None, 'Obhanana abayisikhombisa, mntanami!', 7, 'ugo', 'plantain', '"Isikhombisa" = seven.', "« Isikhombisa » = sept.")),
    (20, count(None, 'Opelepele abayishumi, ngicela.', 10, 'woman', 'pepper', '"Ishumi" = ten. You can count to ten!', "« Ishumi » = dix. Tu sais compter jusqu'à dix !")),
])

A5 = revision('zu-k3a5-', [A1, A2, A3, A4])

A6 = day('zu-k3a6-', [
    (1, school(None, 'Sanibonani! Hlalani phansi.', 'sit', 'Morning: class starts.', "Le matin : la classe commence.", seated=False)),
    (3, school(None, 'Vula incwadi.', 'book', 'Reading time.', "L'heure de la lecture.")),
    (5, school(None, 'Bhala igama lakho ebhodini.', 'write', 'Your turn at the board.', "Ton tour au tableau.", board='clean')),
    (7, school(None, 'Hambani kahle! Thatha isikhwama sakho.', 'bag', 'Home time: take your bag.', "L'heure de rentrer : prends ton sac.")),
    (10, sell(None, 'Ngicela umbila.', 'corn', 'ugo', ['pepper', 'yam', 'plantain'], 'Afternoon at the stall.', "L'après-midi à l'étal.")),
    (12, count(None, 'Nginike obhanana abathathu.', 3, 'elder', 'plantain', 'Three plantains.', "Trois plantains.")),
    (14, sell(None, 'Thatha imali.', 'money', 'woman', ['corn', 'plantain', 'yam'], 'Take the money.', "Prends l'argent.")),
    (17, count(None, 'Sibane. Letha amapuleti amane.', 4, 'woman', 'plate', '"Sibane" = we are four.', "« Sibane » = nous sommes quatre.", scene='kitchen')),
    (20, cook(None, 'Woza udle! Thatha, uhlale. Masidle!', 'eat', 'woman', ['sit', 'stand', 'water'], 'Dinner: "Masidle!" = let us eat!', "Le dîner : « Masidle ! » = mangeons !")),
], [A1, A2, A3, A4])

A7 = boss('zu-k3a7-',
          school(None, 'Sanibonani! Sukumani. Namhlanje kunesivivinyo.', 'stand', '"Namhlanje kunesivivinyo" = today there is a test. Stand up!',
                 "« Namhlanje kunesivivinyo » = aujourd'hui, il y a une épreuve. Lève-toi !"),
          m(None, 'Thisha smiles: "Ungumfundi ohlakaniphile!" What are you?', "Thisha sourit : « Ungumfundi ohlakaniphile ! » Que es-tu ?", 'A clever student',
            ['A clever student', 'A late student', 'A new teacher', 'A trader'], ['Un élève doué', 'Un élève en retard', 'Un nouvel enseignant', 'Un commerçant'],
            ex='"Ohlakaniphile" = clever, wise. You are now Umfundi!', exf="« Ohlakaniphile » = doué, sage. Te voilà Umfundi !"),
          [A1, A2, A3, A4], A6)

S1 = [('zu-k3a-1', 'Esikoleni: at school', "Esikoleni : à l'école", A1),
      ('zu-k3a-2', 'Isitolo sokudla: at the food stall', "Isitolo sokudla : à l'étal", A2),
      ('zu-k3a-3', 'Ekhishini: in the kitchen', 'Ekhishini : à la cuisine', A3),
      ('zu-k3a-4', 'Ukubala: counting 1-10', "Ukubala : compter jusqu'à 10", A4),
      ('zu-k3a-5', 'Revision: the school chest', "Révision : le coffre de l'école", A5),
      ('zu-k3a-6', 'Usuku lwesikole: a school day', "Usuku lwesikole : une journée d'école", A6),
      ('zu-k3a-7', 'Isivivinyo: the school test', "Isivivinyo : l'examen de l'école", A7)]

# ══ Section 2: in the classroom ═══════════════════════════════════════════════════════════════════════════════
A = 'zu-k3b1-'
B1 = topic(A, [
    ('Funda', 'Read, learn', 'Lire, apprendre', '"Funda" = read AND learn: a student is umfundi.', "« Funda » = lire ET apprendre : un élève est umfundi."),
    ('Bhala', 'Write', 'Écrire', None, None),
    ('Ipeni', 'Pen', 'Stylo', None, None),
    ('Ibhuku', 'Exercise book', 'Cahier', None, None),
    ('Uhlamvu', 'Letter (of the alphabet)', "Lettre (de l'alphabet)", None, None),
    ('Amagama', 'Words, names', 'Mots, noms', '"Igama" = name AND word; many: "amagama".', "« Igama » = nom ET mot ; plusieurs : « amagama »."),
], [
    (1, school(None, 'Vula incwadi, uyifunde.', 'book', '"Uyifunde" = and read it.', "« Uyifunde » = et lis-le.")),
    (4, m(None, 'Zulu is written in which letters?', "Le zoulou s'écrit avec quelles lettres ?", 'Latin letters (a b c)',
          ['Latin letters (a b c)', 'Only Arabic letters', 'Chinese characters', 'It is never written'],
          ['Lettres latines (a b c)', 'Seulement en lettres arabes', 'Caractères chinois', "Il ne s'écrit jamais"],
          ex='Zulu is written in Latin letters; the clicks get their own letters: c, q and x.',
          exf="Le zoulou s'écrit en lettres latines ; les clics ont leurs propres lettres : c, q et x.")),
    (7, school(None, 'Bhala igama lakho ebhodini.', 'write', '"Bhala" = write.', "« Bhala » = écris.", board='clean')),
    (11, m(None, 'Thisha: "Fundani ngokuzwakalayo." What must the class do?', 'Thisha : « Fundani ngokuzwakalayo. » Que doit faire la classe ?', 'Read out loud',
           ['Read out loud', 'Write quietly', 'Go outside', 'Close the books'], ['Lire à voix haute', 'Écrire en silence', 'Sortir', 'Fermer les livres'],
           ex='"Fundani" = read (all of you), "ngokuzwakalayo" = so it is heard: out loud.', exf="« Fundani » = lisez, « ngokuzwakalayo » = à voix haute.")),
    (15, m(None, 'Which one do you write WITH: ipeni or ibhuku?', 'Avec lequel écris-tu : ipeni ou ibhuku ?', 'Ipeni',
           ['Ipeni', 'Ibhuku', 'Uhlamvu', 'Ikilasi'], ex='Ipeni = pen; ibhuku = exercise book (you write IN it).',
           exf="Ipeni = stylo ; ibhuku = cahier (on écrit DEDANS).")),
    (17, school(None, 'Sula ibhodi.', 'erase', 'Wipe the board.', "Efface le tableau.")),
])

A = 'zu-k3b2-'
B2 = topic(A, [
    ('Lalelani', 'Listen (all of you)', 'Écoutez', None, None),
    ('Thulani', 'Be quiet (all of you)', 'Taisez-vous', None, None),
    ('Angazi', "I don't know", 'Je ne sais pas', '"Angazi" = I do not know; "Ngiyazi" = I know.', "« Angazi » = je ne sais pas ; « Ngiyazi » = je sais."),
    ('Ngiyazi', 'I know', 'Je sais', None, None),
    ('Angiqondi', "I don't understand", 'Je ne comprends pas', '"Angiqondi" = I do not understand (qonda = understand, also go straight).',
     "« Angiqondi » = je ne comprends pas (qonda = comprendre, aussi aller droit)."),
    ('Kancane', 'Slowly', 'Lentement', None, None),
], [
    (1, m(None, 'The class is noisy. Thisha says "Thulani!" What does she want?', 'La classe est bruyante. Thisha dit « Thulani ! » Que veut-elle ?', 'Quiet',
          ['Quiet', 'Singing', 'Running', 'Eating'], ['Du silence', 'Des chants', 'Des courses', 'Manger'])),
    (5, school(None, 'Hlalani phansi, nilalele.', 'sit', '"Nilalele" = and listen (all of you).', "« Nilalele » = et écoutez.", seated=False)),
    (9, m(None, 'Thisha asks a question and you have no idea. What do you say?', "Thisha pose une question et tu n'en as aucune idée. Que dis-tu ?", 'Angazi',
          ['Angazi', 'Ngiyazi', 'Yebo', 'Ekhaya'])),
    (13, m(None, 'Thisha speaks too fast. What do you ask?', 'Thisha parle trop vite. Que demandes-tu ?', 'Kancane, ngicela',
           ['Kancane, ngicela', 'Ngokushesha, ngicela', 'Hamba kahle', 'Siyakwamukela'])),
    (17, school(None, 'Khomba impendulo ebhodini.', 'point', 'Point at the answer on the board.', "Montre la réponse au tableau.")),
])

A = 'zu-k3b3-'
B3 = topic(A, [
    ('Umbuzo', 'Question', 'Question', None, None),
    ('Impendulo', 'Answer', 'Réponse', None, None),
    ('Kulungile', 'Right, OK', "C'est juste, d'accord", None, None),
    ('Iphutha', 'Mistake', 'Erreur', None, None),
    ('Buza', 'Ask', 'Demande', None, None),
    ('Zama futhi', 'Try again', 'Réessaie', None, None),
], [
    (1, m(None, 'You want to ask Thisha something. What do you say first?', "Tu veux demander quelque chose à Thisha. Que dis-tu d'abord ?", 'Ngicela ukubuza umbuzo',
          ['Ngicela ukubuza umbuzo', 'Thulani', 'Hamba kahle', 'Lala kahle'], ex='"Ngicela ukubuza umbuzo" = may I ask a question.', exf="« Ngicela ukubuza umbuzo » = puis-je poser une question.")),
    (5, school(None, 'Unombuzo? Sukuma.', 'stand', '"Unombuzo?" = do you have a question? Stand to ask it.', "« Unombuzo ? » = tu as une question ? Lève-toi pour la poser.")),
    (9, m(None, 'You answer and Thisha says "Kulungile impela!" Was it right?', 'Tu réponds et Thisha dit « Kulungile impela ! » Était-ce juste ?', 'Yes, exactly right',
          ['Yes, exactly right', 'No, it was wrong', 'She did not hear', 'It is home time'], ['Oui, tout à fait juste', "Non, c'était faux", "Elle n'a pas entendu", "C'est l'heure de rentrer"])),
    (13, m(None, 'Sipho makes a mistake. Thisha says "Akunandaba, zama futhi." What does she mean?', 'Sipho fait une erreur. Thisha dit « Akunandaba, zama futhi. » Que veut-elle dire ?', "Never mind, try again",
           ["Never mind, try again", 'Go home', 'Be quiet', 'Sit down'], ["Pas grave, réessaie", 'Rentre', 'Tais-toi', 'Assieds-toi'])),
    (17, school(None, 'Bhala impendulo ebhodini.', 'write', 'Write the answer on the board.', "Écris la réponse au tableau.", board='clean')),
])

A = 'zu-k3b4-'
B4 = topic(A, [
    ('Itafula', 'Table', 'Table', None, None),
    ('Irabha', 'Eraser', 'Gomme', None, None),
    ('Irula', 'Ruler', 'Règle', None, None),
    ('Ipensela', 'Pencil', 'Crayon', None, None),
    ('Ikhefu', 'Break time', 'Récréation', None, None),
    ('Insimbi', 'Bell', 'Cloche', '"Insimbi" = iron, metal: the school bell.', "« Insimbi » = fer, métal : la cloche de l'école."),
], [
    (2, school(None, 'Thatha isikhwama, ukhiphe ipensela.', 'bag', '"Ukhiphe" = and take out. First, take your bag.', "« Ukhiphe » = et sors. D'abord, prends ton sac.")),
    (6, m(None, 'The insimbi rings at 10. What time is it?', "L'insimbi sonne à 10 h. Quelle heure est-ce ?", 'Break time',
          ['Break time', 'Bedtime', 'Market day', 'Prayer time'], ['La récréation', "L'heure du coucher", 'Jour de marché', "L'heure de la prière"],
          talk=talk('ugo', 'Insimbi! Yikhefu!', True, 'Asihambe!'))),
    (10, school(None, 'Vula incwadi yezindaba.', 'book', '"Incwadi yezindaba" = storybook.', "« Incwadi yezindaba » = livre d'histoires.")),
    (14, m(None, 'You wrote a wrong letter. What do you need?', 'Tu as écrit une mauvaise lettre. De quoi as-tu besoin ?', 'Irabha', ['Irabha', 'Irula', 'Itafula', 'Insimbi'])),
    (18, school(None, 'Sukuma, uphume ekilasini.', 'stand', '"Uphume ekilasini" = and go out of the class. Stand up first!', "« Uphume ekilasini » = et sors de la classe. Lève-toi d'abord !")),
])

B5 = revision('zu-k3b5-', [B1, B2, B3, B4])

B6 = day('zu-k3b6-', [
    (1, school(None, 'Sanibonani! Hlalani phansi.', 'sit', 'Class starts.', "La classe commence.", seated=False)),
    (4, school(None, 'Vula incwadi, uyifunde.', 'book', 'Reading time.', "L'heure de la lecture.")),
    (7, m(None, 'Thisha: "Lithini igama elithi ibhodi?" What is she asking?', 'Thisha : « Lithini igama elithi ibhodi ? » Que demande-t-elle ?', 'What the word ibhodi means',
          ['What the word ibhodi means', 'Where the board is', 'Who wrote it', 'How old you are'],
          ['Ce que veut dire le mot ibhodi', 'Où est le tableau', "Qui l'a écrit", 'Quel âge tu as'])),
    (10, school(None, 'Bhala igama lakho ebhodini.', 'write', 'Your turn at the board.', "Ton tour au tableau.", board='clean')),
    (13, school(None, 'Sula ibhodi, ngicela.', 'erase', 'Clean the board.', "Efface le tableau.")),
    (16, m(None, 'The bell rings! What does Sipho shout?', 'La cloche sonne ! Que crie Sipho ?', 'Yikhefu!', ['Yikhefu!', 'Thulani!', 'Angazi!', 'Ekhaya!'])),
    (19, school(None, 'Hambani kahle! Thatha isikhwama sakho.', 'bag', 'Home time.', "L'heure de rentrer.")),
], [B1, B2, B3, B4])

B7 = boss('zu-k3b7-',
          m(None, 'The classroom test. Thisha asks something you do not understand. What do you say?', "L'épreuve de la classe. Thisha demande quelque chose que tu ne comprends pas. Que dis-tu ?",
            'Angiqondi, ngicela uphinde', ['Angiqondi, ngicela uphinde', 'Thulani', 'Yikhefu', 'Hamba kahle']),
          m(None, 'Thisha: "Ufunde kahle!" What did you do?', "Thisha : « Ufunde kahle ! » Qu'as-tu fait ?", 'You read well',
            ['You read well', 'You ran fast', 'You sang loudly', 'You ate everything'], ['Tu as bien lu', 'Tu as couru vite', 'Tu as chanté fort', 'Tu as tout mangé']),
          [B1, B2, B3, B4], B6)

S2 = [('zu-k3b-1', 'Funda ubhale: read and write', 'Funda ubhale : lire et écrire', B1),
      ('zu-k3b-2', 'Lalelani! Listen, I do not understand', 'Lalelani ! Écoutez, je ne comprends pas', B2),
      ('zu-k3b-3', 'Umbuzo nempendulo: questions and answers', 'Umbuzo nempendulo : questions et réponses', B3),
      ('zu-k3b-4', 'Izinto zesikole: school things', "Izinto zesikole : les affaires d'école", B4),
      ('zu-k3b-5', 'Revision: the classroom chest', 'Révision : le coffre de la classe', B5),
      ('zu-k3b-6', 'Ekilasini: a day in class', 'Ekilasini : une journée en classe', B6),
      ('zu-k3b-7', 'Isivivinyo sekilasi: the classroom test', "Isivivinyo sekilasi : l'épreuve de la classe", B7)]

# ══ Section 3: numbers 11-20 and age ═══════════════════════════════════════════════════════════════════════════
A = 'zu-k3c1-'
C1 = topic(A, [
    ('Isishiyagalombili', 'Eight', 'Huit', '"Isishiyagalombili" = eight: "leave out two" (of ten).', "« Isishiyagalombili » = huit : « en laisser deux »."),
    ('Isishiyagalolunye', 'Nine', 'Neuf', '"Isishiyagalolunye" = nine: "leave out one".', "« Isishiyagalolunye » = neuf : « en laisser un »."),
    ('Ishumi nanye', 'Eleven', 'Onze', '"Ishumi nanye" = ten and one: eleven.', "« Ishumi nanye » = dix et un : onze."),
    ('Ishumi nambili', 'Twelve', 'Douze', None, None),
    ('Ishumi nantathu', 'Thirteen', 'Treize', None, None),
    ('Ishumi nanhlanu', 'Fifteen', 'Quinze', None, None),
], [
    (1, m(None, 'How do you make 11 in Zulu?', 'Comment dit-on 11 en zoulou ?', 'Ten and one', ['Ten and one', 'Two ones', 'Twelve minus one', 'It has its own word'],
          ['Dix et un', 'Deux uns', 'Douze moins un', 'Il a son propre mot'], ex='11 = ishumi nanye (ten and one), 12 = ishumi nambili ... up to 19.',
          exf="11 = ishumi nanye (dix et un), 12 = ishumi nambili ... jusqu'à 19.")),
    (5, count(None, 'Nginike obhanana abayisishiyagalombili.', 8, 'woman', 'plantain', '"Isishiyagalombili" = eight.', "« Isishiyagalombili » = huit.")),
    (9, count(None, 'Opelepele abayisishiyagalolunye, ngicela.', 9, 'elder', 'pepper', '"Isishiyagalolunye" = nine.', "« Isishiyagalolunye » = neuf.")),
    (13, m(None, 'Nomsa: "Obhanana abayishumi nambili." How many?', 'Nomsa : « Obhanana abayishumi nambili. » Combien ?', '12', ['12', '2', '10', '20'], ['12', '2', '10', '20'])),
    (17, m(None, 'Which number is "ishumi nanhlanu"?', 'Quel nombre est « ishumi nanhlanu » ?', '15', ['15', '5', '50', '14'], ['15', '5', '50', '14'])),
])

A = 'zu-k3c2-'
C2 = topic(A, [
    ('Ishumi nesithupha', 'Sixteen', 'Seize', None, None),
    ('Ishumi nesikhombisa', 'Seventeen', 'Dix-sept', None, None),
    ('Ishumi nesishiyagalombili', 'Eighteen', 'Dix-huit', None, None),
    ('Ishumi nesishiyagalolunye', 'Nineteen', 'Dix-neuf', None, None),
    ('Amashumi amabili', 'Twenty', 'Vingt', '"Amashumi amabili" = two tens: twenty.', "« Amashumi amabili » = deux dizaines : vingt."),
    ('Irandi', 'Rand', 'Rand', '"Irandi" = the rand, South Africa\'s money; many: "amarandi".', "« Irandi » = le rand, la monnaie sud-africaine ; plusieurs : « amarandi »."),
], [
    (1, m(None, 'Sipho counts: ishumi nesithupha, ishumi nesikhombisa, ... What comes next?', 'Sipho compte : ishumi nesithupha, ishumi nesikhombisa, ... Quel nombre vient ensuite ?', 'Ishumi nesishiyagalombili',
          ['Ishumi nesishiyagalombili', 'Ishumi nantathu', 'Amashumi amabili', 'Ishumi'])),
    (5, m(None, 'Which number is "amashumi amabili"?', 'Quel nombre est « amashumi amabili » ?', '20', ['20', '12', '2', '200'], ['20', '12', '2', '200'])),
    (9, m(None, 'The corn costs "amarandi ayishumi nanhlanu". How much?', 'Le maïs coûte « amarandi ayishumi nanhlanu ». Combien ?', 'R15',
          ['R15', 'R50', 'R5', 'R10'], ['R15', 'R50', 'R5', 'R10'], talk=talk('woman', 'Amarandi ayishumi nanhlanu!'))),
    (13, m(None, 'Ten plus nine. Say it in Zulu.', 'Dix plus neuf. Dis-le en zoulou.', 'Ishumi nesishiyagalolunye',
           ['Ishumi nesishiyagalolunye', 'Ishumi nane', 'Isishiyagalolunye', 'Amashumi amabili'])),
    (17, count(None, 'Letha amapuleti ayishumi.', 10, 'woman', 'plate', 'Ten plates: a big family!', "Dix assiettes : une grande famille !", scene='kitchen')),
])

A = 'zu-k3c3-'
C3 = topic(A, [
    ('Iminyaka', 'Years', 'Années, ans', '"Unyaka" = year; many: "iminyaka".', "« Unyaka » = année ; plusieurs : « iminyaka »."),
    ('Uneminyaka emingaki?', 'How old are you?', 'Quel âge as-tu ?', '"Une-" = you have, "iminyaka emingaki" = how many years.', "« Une- » = tu as, « iminyaka emingaki » = combien d'années."),
    ('Ngineminyaka eyishumi', 'I am ten years old', "J'ai dix ans", '"Ngine-" = I have: you HAVE years in Zulu, like in French.', "« Ngine- » = j'ai : on A des années, comme en français."),
    ('Omdala', 'Older', 'Plus âgé', None, None),
    ('Omncane', 'Younger, small', 'Plus jeune, petit', None, None),
    ('Kuno', 'Than', 'Que', None, None),
], [
    (1, m(None, 'Nomsa asks you something. What does she want to know?', 'Nomsa te demande quelque chose. Que veut-elle savoir ?', 'Your age',
          ['Your age', 'Your name', 'Your town', 'Your school'], ['Ton âge', 'Ton prénom', 'Ta ville', 'Ton école'], talk=talk('woman', 'Uneminyaka emingaki?', False))),
    (9, m(None, 'Sipho: "Ngineminyaka eyishumi nambili." How old is he?', 'Sipho : « Ngineminyaka eyishumi nambili. » Quel âge a-t-il ?', '12', ['12', '10', '2', '20'], ['12', '10', '2', '20'],
          talk=talk('ugo', 'Ngineminyaka eyishumi nambili.'))),
    (13, m(None, '"USipho mdala kunoNomsa." Who is older?', '« USipho mdala kunoNomsa. » Qui est le plus âgé ?', 'Sipho',
           ['Sipho', 'Nomsa', 'Both the same', 'Nobody'], ['Sipho', 'Nomsa', 'Le même âge', 'Personne'], ex='"Kuno-" = than: older than Nomsa.', exf="« Kuno- » = que : plus âgé que Nomsa.")),
    (17, m(None, 'Themba is 8 and his sister is 6. Which word fits her?', 'Themba a 8 ans et sa soeur 6. Quel mot lui convient ?', 'Omncane', ['Omncane', 'Omdala', 'Mkhulu', 'Thisha'])),
])

A = 'zu-k3c4-'
C4 = topic(A, [
    ('Usuku lokuzalwa', 'Birthday', 'Anniversaire', '"Usuku lokuzalwa" = the day of being born.', "« Usuku lokuzalwa » = le jour de la naissance."),
    ('Halala', 'Hooray, congratulations', 'Bravo, félicitations', '"Halala!" = hooray: for birthdays, weddings, good news.', "« Halala ! » = bravo : pour les anniversaires, les mariages, les bonnes nouvelles."),
    ('Ikhekhe', 'Cake', 'Gâteau', None, None),
    ('Isipho', 'Gift', 'Cadeau', '"Isipho" = gift: also the name Sipho!', "« Isipho » = cadeau : c'est aussi le prénom Sipho !"),
    ('Umcimbi', 'Party, celebration', 'Fête', None, None),
    ('Inyanga', 'Month, moon', 'Mois, lune', None, None),
], [
    (1, m(None, "It is Sipho's birthday. What do you say?", "C'est l'anniversaire de Sipho. Que dis-tu ?", 'Halala! Usuku lokuzalwa oluhle!',
          ['Halala! Usuku lokuzalwa oluhle!', 'Lala kahle!', 'Uxolo kakhulu!', 'Sala kahle!'], talk=talk('ugo', 'Namhlanje wusuku lwami lokuzalwa!', True, 'Ngiyabonga!'))),
    (9, act(None, 'Letha amanzi kubavakashi.', 'water', 'woman', ['kola', 'sit', 'come'], 'Guests are coming to the party: bring water.', "Des invités viennent à la fête : apporte de l'eau.")),
    (13, m(None, '"Umcimbi ukusasa." When is the party?', '« Umcimbi ukusasa. » Quand est la fête ?', 'Tomorrow', ['Tomorrow', 'Today', 'Yesterday', 'Next year'],
           ['Demain', "Aujourd'hui", 'Hier', "L'an prochain"])),
    (17, act(None, 'Gida! Ngumcimbi!', 'dance', 'obinna', ['sit', 'left', 'right'], 'A party: dance!', "Une fête : danse !")),
])

C5 = revision('zu-k3c5-', [C1, C2, C3, C4])

C6 = day('zu-k3c6-', [
    (1, m(None, "Sipho's birthday at school. Thisha asks how old he is. He answers:", "L'anniversaire de Sipho à l'école. Thisha demande son âge. Il répond :",
          'Ngineminyaka eyishumi nantathu', ['Ngineminyaka eyishumi nantathu', 'Igama lami nguSipho', 'Angazi', 'Sala kahle'])),
    (4, school(None, 'Sukumani! Asimculele uSipho.', 'stand', '"Asimculele uSipho" = let us sing for Sipho. Stand up!', "« Asimculele uSipho » = chantons pour Sipho. Debout !")),
    (7, m(None, 'The class sings. What do they shout at the end?', 'La classe chante. Que crie-t-elle à la fin ?', 'Halala!', ['Halala!', 'Lala kahle!', 'Sanibonani!', 'Thulani!'])),
    (10, count(None, 'Nginike obhanana abayisishiyagalombili bomcimbi.', 8, 'woman', 'plantain', 'Eight plantains for the party.', "Huit plantains pour la fête.")),
    (13, m(None, 'Twelve children come to the party. Say twelve.', 'Douze enfants viennent à la fête. Dis douze.', 'Ishumi nambili', ['Ishumi nambili', 'Amashumi amabili', 'Kubili', 'Ishumi'])),
    (16, count(None, 'Letha amapuleti ayishumi.', 10, 'woman', 'plate', 'Ten plates for the party.', "Dix assiettes pour la fête.", scene='kitchen')),
    (19, act(None, 'Gida! Ngumcimbi!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Dance at the party!', "Danse à la fête !")),
], [C1, C2, C3, C4])

C7 = boss('zu-k3c7-',
          m(None, 'The numbers test. Nomsa: "Amarandi angamashumi amabili." How much?', "L'épreuve des nombres. Nomsa : « Amarandi angamashumi amabili. » Combien ?", 'R20',
            ['R20', 'R12', 'R2', 'R200'], ['R20', 'R12', 'R2', 'R200'], talk=talk('woman', 'Amarandi angamashumi amabili.', False)),
          m(None, 'Thisha: "Uyakwazi ukubala!" What can you do?', 'Thisha : « Uyakwazi ukubala ! » Que sais-tu faire ?', 'Count', ['Count', 'Sing', 'Cook', 'Find the way home'],
            ['Compter', 'Chanter', 'Cuisiner', 'Trouver le chemin de la maison']),
          [C1, C2, C3, C4], C6)

S3 = [('zu-k3c-1', 'Ishumi nanye: numbers 8-15', 'Ishumi nanye : les nombres 8-15', C1),
      ('zu-k3c-2', 'Kuya kumashumi amabili: up to twenty', "Kuya kumashumi amabili : jusqu'à vingt", C2),
      ('zu-k3c-3', 'Uneminyaka emingaki? Your age', 'Uneminyaka emingaki ? Ton âge', C3),
      ('zu-k3c-4', 'Usuku lokuzalwa: birthdays', 'Usuku lokuzalwa : les anniversaires', C4),
      ('zu-k3c-5', 'Revision: the numbers chest', 'Révision : le coffre des nombres', C5),
      ('zu-k3c-6', "Umcimbi kaSipho: Sipho's birthday", "Umcimbi kaSipho : l'anniversaire de Sipho", C6),
      ('zu-k3c-7', 'Isivivinyo sezinombolo: the numbers test', "Isivivinyo sezinombolo : l'épreuve des nombres", C7)]

if __name__ == '__main__':
    zk.write(START, END, 3, {1: S1, 2: S2, 3: S3})
