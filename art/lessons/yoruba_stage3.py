"""Yoruba stage 3, Ilé-ìwé àti ìsọ̀ oúnjẹ (school and food stall): 3 sections x 7 lessons (12/11, notes/yoruba-plan.md).
  1 School, food and counting (classroom acts, the food stall, Màámi's kitchen, counting 1-10 with things)
  2 In the classroom (read / write, listen + understand, "Kò yé mi", school things)
  3 Numbers 11-20 and age (counting forms, 11-14 add to ten, 15-19 take from twenty, Ọmọ ọdún mélòó ni ọ́?)
Scenes (Yoruba renders, art/blender/yoruba_scene.py): school, food, kitchen. Run AFTER yoruba_stage2.py:
  python art/lessons/yoruba_stage3.py      (numbers: art/YORUBA_RESEARCH.md; every line needs native review)"""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('yk', Path(__file__).resolve().parent / 'yoruba_kit.py')
yk = importlib.util.module_from_spec(spec); spec.loader.exec_module(yk)
m, ty, talk, WHO = yk.m, yk.ty, yk.talk, yk.WHO
topic, day, revision, boss = yk.topic, yk.day, yk.revision, yk.boss
START, END = '  // >>> stage-3 (art/lessons/yoruba_stage3.py)', '  // <<< stage-3'

# ── scene helpers (labels must match SCHOOL_ACTIONS / FOOD_ACTIONS / KITCHEN_ACTIONS, same as igbo_stage3.py) ──────
ACT = {'sit': ('Sit down', 'Assieds-toi'), 'stand': ('Stand up', 'Lève-toi'), 'bag': ('Take your bag', 'Prends ton sac'),
       'point': ('Point at the board', 'Montre le tableau'), 'erase': ('Wipe the board', 'Efface le tableau'),
       'write': ('Write your name on the board', 'Écris ton nom au tableau'), 'book': ('Open your book', 'Ouvre ton livre')}
ORDER = list(ACT)


def school(i, line, goal, ex, exf, seated=True, board='writing', book='closed'):
    """The teacher (olùkọ́) says `line`; the learner's own character does it."""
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
    return m(i, f'Do what the teacher says: "{line}"', f"Fais ce que dit l'enseignante : « {line} »", ACT[goal][0],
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
A = 'yo-k3a1-'
A1 = topic(A, [
    ('Ilé-ìwé', 'School', 'École', '"Ilé-ìwé" = house of books (ilé = house, ìwé = book).', "« Ilé-ìwé » = maison des livres (ilé = maison, ìwé = livre)."),
    ('Olùkọ́', 'Teacher', 'Enseignant', None, None),
    ('Akẹ́kọ̀ọ́', 'Student', 'Élève', None, None),
    ('Àpò', 'Bag', 'Sac', None, None),
    ('Pátákó', 'Board', 'Tableau', None, None),
    ('Ìwé', 'Book', 'Livre', None, None),
    ('Ẹfun', 'Chalk', 'Craie', None, None),
], [
    (1, school(None, 'Ẹ dìde!', 'stand', 'Class starts: "Ẹ dìde!" = stand up (to the whole class). Tap yourself.',
               "La classe commence : « Ẹ dìde ! » = levez-vous (à toute la classe). Touche-toi.")),
    (3, m(None, 'The class greets the teacher in the morning. What do they say?', "La classe salue l'enseignante le matin. Que dit-elle ?",
          'Ẹ káàárọ̀, mà', ['Ẹ káàárọ̀, mà', 'Ó dàbọ̀', 'Kò tọ́pẹ́', 'Ẹ kú alẹ́'],
          ex='Polite "Ẹ káàárọ̀" + "mà" (madam). For a man teacher: "sà".', exf="« Ẹ káàárọ̀ » poli + « mà » (madame). Pour un homme : « sà »."
          , talk=talk('woman', 'Ẹ káàárọ̀, ẹ̀yin ọmọ mi!', True, 'Ẹ káàárọ̀, mà!'))),
    (5, school(None, 'Ẹ jókòó.', 'sit', '"Jókòó" = sit. Tap your bench.', "« Jókòó » = assieds-toi. Touche ton banc.", seated=False)),
    (8, school(None, 'Gbé àpò rẹ.', 'bag', '"Gbé" = pick up, "àpò rẹ" = your bag.', "« Gbé » = prends, « àpò rẹ » = ton sac.")),
    (11, school(None, 'Tọ́ka sí pátákó.', 'point', '"Tọ́ka sí" = point at.', "« Tọ́ka sí » = montrer du doigt.")),
    (14, school(None, 'Nu pátákó.', 'erase', '"Nu" = wipe. Fetch the duster from the table.', "« Nu » = essuyer. Va chercher la brosse.")),
    (17, school(None, 'Kọ orúkọ rẹ sí pátákó.', 'write', '"Kọ" = write, "orúkọ rẹ" = your name.', "« Kọ » = écris, « orúkọ rẹ » = ton nom.", board='clean')),
    (20, school(None, 'Ṣí ìwé rẹ.', 'book', '"Ṣí" = open (like the door at home).', "« Ṣí » = ouvre (comme la porte à la maison).")),
])

A = 'yo-k3a2-'
A2 = topic(A, [
    ('Àgbàdo', 'Corn', 'Maïs', None, None),
    ('Ata', 'Pepper', 'Piment', None, None),
    ('Ọ̀gẹ̀dẹ̀', 'Plantain, banana', 'Banane plantain', None, None),
    ('Iṣu', 'Yam', 'Igname', None, None),
    ('Owó', 'Money', 'Argent', None, None),
    ('Oúnjẹ', 'Food', 'Nourriture', None, None),
    ('Ìsọ̀', 'Market stall', 'Étal', None, None),
], [
    (1, sell(None, 'Ẹ jọ̀ọ́, fún mi ní àgbàdo.', 'corn', 'woman', ['pepper', 'yam', 'plantain'],
             'You help at the stall after school. "Fún mi ní" = give me, "àgbàdo" = corn.',
             "Tu aides à l'étal après l'école. « Fún mi ní » = donne-moi, « àgbàdo » = maïs.")),
    (4, sell(None, 'Fún mi ní ata.', 'pepper', 'ugo', ['corn', 'yam', 'money'], '"Ata" = pepper.', "« Ata » = piment.")),
    (7, sell(None, 'Ẹ jọ̀ọ́, ọ̀gẹ̀dẹ̀ ni mo fẹ́.', 'plantain', 'elder', ['corn', 'pepper', 'yam'],
             '"Ọ̀gẹ̀dẹ̀ ni mo fẹ́" = it is plantain that I want.', "« Ọ̀gẹ̀dẹ̀ ni mo fẹ́ » = c'est du plantain que je veux.")),
    (10, sell(None, 'Gbà owó.', 'money', 'woman', ['corn', 'plantain', 'yam'], '"Gbà owó" = take the money.', "« Gbà owó » = prends l'argent.")),
    (13, sell(None, 'Fún mi ní iṣu, ọmọ mi.', 'yam', 'elder', ['pepper', 'plantain', 'money'], '"Iṣu" = yam.', "« Iṣu » = igname.")),
    (16, m(None, 'Túndé is hungry. What does he say?', 'Túndé a faim. Que dit-il ?', 'Ebi ń pa mí', ['Ebi ń pa mí', 'Ó rẹ̀ mí', 'Kò yé mi', 'Ó dàbọ̀'],
           talk=talk('ugo', 'Ebi ń pa mí! Oúnjẹ dà?', False, 'Ẹ ṣé!'), ex='"Oúnjẹ dà?" = where is the food?', exf="« Oúnjẹ dà ? » = où est la nourriture ?")),
    (19, sell(None, 'Ẹ ṣé! Gbà owó rẹ.', 'money', 'ugo', ['corn', 'pepper', 'yam'], 'Last customer: take the money. Well done at the stall!',
              "Dernier client : prends l'argent. Bravo à l'étal !")),
])

A = 'yo-k3a3-'
A3 = topic(A, [
    ('Ilé ìdáná', 'Kitchen', 'Cuisine', None, None),
    ('Igi', 'Firewood, wood', 'Bois', None, None),
    ('Iyọ̀', 'Salt', 'Sel', None, None),
    ('Àwo', 'Plate', 'Assiette', None, None),
    ('Ìkòkò', 'Cooking pot', 'Marmite', None, None),
    ('Iná', 'Fire', 'Feu', None, None),
    ('Jẹun', 'Eat', 'Manger', None, None),
], [
    (1, cook(None, 'Gbé igi wá fún iná.', 'wood', 'woman', ['salt', 'water', 'plate'],
             'Bísí cooks in the kitchen. "Gbé ... wá" = bring, "igi" = wood, "iná" = fire.', "Bísí cuisine. « Gbé ... wá » = apporte, « igi » = bois, « iná » = feu.")),
    (4, cook(None, 'Gbé iyọ̀ wá.', 'salt', 'woman', ['pepper', 'wood', 'food'], '"Iyọ̀" = salt.', "« Iyọ̀ » = sel.")),
    (7, cook(None, 'Gbé ata wá.', 'pepper', 'woman', ['salt', 'water', 'stand'], '"Ata" = pepper: for the ẹ̀fọ́ rírò (vegetable stew).',
             "« Ata » = piment : pour l'ẹ̀fọ́ rírò (ragoût de légumes).")),
    (10, cook(None, 'Gbé omi wá.', 'water', 'ugo', ['wood', 'plate', 'sit'], '"Omi" = water.', "« Omi » = eau.")),
    (13, cook(None, 'Gbé àwo wá.', 'plate', 'woman', ['food', 'salt', 'water'], '"Àwo" = plate(s).', "« Àwo » = assiette(s).")),
    (16, cook(None, 'Oúnjẹ ti jinná. Gbé e wá.', 'food', 'woman', ['plate', 'wood', 'pepper'], '"Ti jinná" = is cooked. The àmàlà is ready!',
              "« Ti jinná » = est cuit. L'àmàlà est prête !")),
    (19, cook(None, 'Gba oúnjẹ rẹ, kí o jókòó.', 'eat', 'woman', ['sit', 'stand', 'water'], '"Kí o jókòó" = and sit down. Jẹun!',
              "« Kí o jókòó » = et assieds-toi. Jẹun (mange) !")),
])

A = 'yo-k3a4-'
A4 = topic(A, [
    ('Kan', 'One (thing)', 'Un (objet)', 'With things the number comes AFTER: iṣu kan = one yam.', "Avec les choses, le nombre vient APRÈS : iṣu kan = une igname."),
    ('Méjì', 'Two (things)', 'Deux (objets)', None, None),
    ('Mẹ́ta', 'Three (things)', 'Trois (objets)', None, None),
    ('Mẹ́fà', 'Six (things)', 'Six (objets)', None, None),
    ('Méje', 'Seven (things)', 'Sept (objets)', None, None),
    ('Mẹ́jọ', 'Eight (things)', 'Huit (objets)', None, None),
    ('Mẹ́wàá', 'Ten (things)', 'Dix (objets)', None, None),
], [
    (2, count(None, 'Fún mi ní àgbàdo méjì.', 2, 'woman', 'corn', 'Àgbàdo méjì = two corn cobs.', "Àgbàdo méjì = deux épis.")),
    (5, count(None, 'Ọ̀gẹ̀dẹ̀ mẹ́ta, ẹ jọ̀ọ́.', 3, 'elder', 'plantain', 'Three plantains.', "Trois plantains.")),
    (8, count(None, 'Mo fẹ́ ata mẹ́rin.', 4, 'ugo', 'pepper', '"Mẹ́rin" = four.', "« Mẹ́rin » = quatre.")),
    (11, count(None, 'Gbé àwo márùn-ún wá.', 5, 'woman', 'plate', 'Five plates for the family dinner.', "Cinq assiettes pour le dîner.", scene='kitchen')),
    (14, count(None, 'Fún mi ní àgbàdo mẹ́fà.', 6, 'elder', 'corn', '"Mẹ́fà" = six.', "« Mẹ́fà » = six.")),
    (17, count(None, 'Iṣu méje, ọmọ mi!', 7, 'ugo', 'yam', '"Méje" = seven.', "« Méje » = sept.")),
    (20, count(None, 'Ata mẹ́wàá, jọ̀ọ́.', 10, 'woman', 'pepper', '"Mẹ́wàá" = ten. You can count to ten!', "« Mẹ́wàá » = dix. Tu sais compter jusqu'à dix !")),
])

A5 = revision('yo-k3a5-', [A1, A2, A3, A4])

A6 = day('yo-k3a6-', [
    (1, school(None, 'Ẹ káàárọ̀! Ẹ dìde.', 'stand', 'Morning at school.', "Le matin à l'école.")),
    (4, school(None, 'Ṣí ìwé rẹ.', 'book', 'Open your book.', "Ouvre ton livre.")),
    (7, school(None, 'Gbé àpò rẹ. Ó dàbọ̀!', 'bag', 'School is over: take your bag.', "L'école est finie : prends ton sac.")),
    (10, sell(None, 'Fún mi ní àgbàdo, jọ̀ọ́.', 'corn', 'ugo', ['pepper', 'yam', 'plantain'], 'Afternoon at the stall.', "L'après-midi à l'étal.")),
    (12, count(None, 'Fún mi ní iṣu mẹ́ta.', 3, 'elder', 'yam', 'Three yams.', "Trois ignames.")),
    (14, sell(None, 'Gbà owó.', 'money', 'woman', ['corn', 'plantain', 'yam'], 'Take the money.', "Prends l'argent.")),
    (17, count(None, 'A jẹ́ mẹ́rin. Gbé àwo mẹ́rin wá.', 4, 'woman', 'plate', '"A jẹ́ mẹ́rin" = we are four.', "« A jẹ́ mẹ́rin » = nous sommes quatre.", scene='kitchen')),
    (20, cook(None, 'Gba oúnjẹ rẹ, kí o jókòó. Ẹ jẹ́ ká jẹun!', 'eat', 'woman', ['sit', 'stand', 'water'], 'Dinner: let us eat!', "Le dîner : mangeons !")),
], [A1, A2, A3, A4])

A7 = boss('yo-k3a7-',
          school('yo-x', 'Ẹ káàárọ̀! Ẹ dìde. Ìdánwò ni òní.', 'stand', '"Ìdánwò ni òní" = today is a test. Stand up!',
                 "« Ìdánwò ni òní » = aujourd'hui c'est l'examen. Lève-toi !"),
          m(None, 'The teacher smiles: "Akẹ́kọ̀ọ́ rere ni ọ́!" What are you?', "L'enseignante sourit : « Akẹ́kọ̀ọ́ rere ni ọ́ ! » Que es-tu ?",
            'A good student', ['A good student', 'A teacher', 'A trader', 'A cook'], ['Un bon élève', 'Un enseignant', 'Un commerçant', 'Un cuisinier'],
            ex='"Akẹ́kọ̀ọ́ rere" = a good student: your title for this section!', exf="« Akẹ́kọ̀ọ́ rere » = un bon élève : ton titre pour cette section !",
            talk=talk('woman', 'Akẹ́kọ̀ọ́ rere ni ọ́!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('yo-k3a-1', 'Ilé-ìwé: at school', "Ilé-ìwé : à l'école", A1),
      ('yo-k3a-2', 'Ìsọ̀ oúnjẹ: at the food stall', "Ìsọ̀ oúnjẹ : à l'étal", A2),
      ('yo-k3a-3', 'Ilé ìdáná: in the kitchen', 'Ilé ìdáná : dans la cuisine', A3),
      ('yo-k3a-4', 'Kíka: counting 1-10', 'Kíka : compter de 1 à 10', A4),
      ('yo-k3a-5', 'Revision: the school chest', "Révision : le coffre de l'école", A5),
      ('yo-k3a-6', 'Ọjọ́ kan: a school day', "Ọjọ́ kan : une journée d'école", A6),
      ('yo-k3a-7', 'Ìdánwò: the test day', "Ìdánwò : le jour de l'examen", A7)]

# ══ Section 2: in the classroom ═══════════════════════════════════════════════════════════════════════════════
A = 'yo-k3b1-'
B1 = topic(A, [
    ('Kà', 'Read', 'Lire', None, None),
    ('Kọ', 'Write', 'Écrire', None, None),
    ('Kíkà', 'Reading', 'La lecture', None, None),
    ('Lẹ́tà', 'Letter (of the alphabet)', "Lettre (de l'alphabet)", None, None),
    ('Ọ̀rọ̀', 'Word', 'Mot', None, None),
    ('Ojú ewé', 'Page', 'Page', '"Ojú ewé" = face of the leaf: a page.', "« Ojú ewé » = la face de la feuille : une page."),
], [
    (1, school(None, 'Ṣí ìwé rẹ, kí o kà á.', 'book', '"Kà á" = read it.', "« Kà á » = lis-le.")),
    (4, m(None, 'The teacher says "Ẹ kà á sókè." What should you do?', "L'enseignante dit « Ẹ kà á sókè. » Que dois-tu faire ?", 'Read it aloud',
          ['Read it aloud', 'Write it', 'Close the book', 'Go home'], ['Lis-le à voix haute', "Écris-le", 'Ferme le livre', 'Rentre'],
          ex='"Sókè" = up, out loud.', exf="« Sókè » = en haut, à voix haute.")),
    (7, school(None, 'Kọ orúkọ rẹ sí pátákó.', 'write', '"Kọ" = write.', "« Kọ » = écris.", board='clean')),
    (11, m(None, 'The Yoruba alphabet has letters English does not. Which one?', "L'alphabet yoruba a des lettres que l'anglais n'a pas. Laquelle ?", 'ẹ',
           ['ẹ', 'c', 'q', 'x'], ex='Yoruba writes ẹ, ọ, ṣ and gb, and has no c, q, v, x or z.', exf="Le yoruba écrit ẹ, ọ, ṣ et gb, et n'a pas c, q, v, x ni z.")),
    (15, school(None, 'Nu pátákó.', 'erase', 'Wipe the board.', "Efface le tableau.")),
])

A = 'yo-k3b2-'
B2 = topic(A, [
    ('Gbọ́', 'Hear', 'Entendre', None, None),
    ('Ẹ tẹ́tí sílẹ̀', 'Listen (polite / all)', 'Écoutez', '"Tẹ́tí sílẹ̀" = put your ear down: listen.', "« Tẹ́tí sílẹ̀ » = pose ton oreille : écoute."),
    ('Ó yé mi', 'I understand', 'Je comprends', '"Ó yé mi" = it is clear to me.', "« Ó yé mi » = c'est clair pour moi."),
    ('Ìbéèrè', 'Question', 'Question', None, None),
    ('Ìdáhùn', 'Answer', 'Réponse', None, None),
    ('Dákẹ́', 'Be quiet', 'Tais-toi', None, None),
], [
    (1, m(None, 'The class is noisy. The teacher says "Ẹ dákẹ́! Ẹ tẹ́tí sílẹ̀." What does she want?', "La classe est bruyante. L'enseignante dit « Ẹ dákẹ́ ! Ẹ tẹ́tí sílẹ̀. » Que veut-elle ?",
          'Quiet, and listen', ['Quiet, and listen', 'Stand up and dance', 'Go outside', 'Eat your food'], ['Le silence, et écoutez', 'Levez-vous et dansez', 'Sortez', 'Mangez'],
          talk=talk('woman', 'Ẹ dákẹ́! Ẹ tẹ́tí sílẹ̀.', False, 'Ó dáa!'))),
    (5, school(None, 'Ẹ jókòó, kí ẹ tẹ́tí sílẹ̀.', 'sit', 'Sit and listen.', "Assieds-toi et écoute.", seated=False)),
    (9, m(None, 'She explains and asks "Ṣé ó yé ọ?" You understood. What do you say?', 'Elle explique et demande « Ṣé ó yé ọ ? » Tu as compris. Que dis-tu ?',
          'Ó yé mi, mà', ['Ó yé mi, mà', 'Kò tọ́pẹ́, mà', 'Ó dàbọ̀, mà', 'Ẹ kú àbọ̀, mà'], talk=talk('woman', 'Ṣé ó yé ọ?'))),
    (13, m(None, 'What is the "ìdáhùn" to a question?', "Qu'est-ce que l'« ìdáhùn » d'une question ?", 'The answer',
           ['The answer', 'The teacher', 'The book', 'The board'], ['La réponse', "L'enseignant", 'Le livre', 'Le tableau'])),
    (17, school(None, 'Tọ́ka sí ìdáhùn lórí pátákó.', 'point', '"Lórí" = on. Point at the answer on the board.', "« Lórí » = sur. Montre la réponse au tableau.")),
])

A = 'yo-k3b3-'
B3 = topic(A, [
    ('Kò yé mi', "I don't understand", 'Je ne comprends pas', None, None),
    ('Ẹ tún un sọ', 'Say it again (please)', 'Répétez', '"Tún ... sọ" = say again.', "« Tún ... sọ » = redire."),
    ('Díẹ̀díẹ̀', 'Slowly', 'Doucement, lentement', None, None),
    ('Mo ní ìbéèrè', 'I have a question', "J'ai une question", None, None),
    ('Ràn mí lọ́wọ́', 'Help me', 'Aide-moi', '"Ràn ... lọ́wọ́" = help (lend a hand).', "« Ràn ... lọ́wọ́ » = aider (prêter la main)."),
    ('Mo gbàgbé', 'I forgot', "J'ai oublié", None, None),
], [
    (1, m(None, 'The teacher speaks very fast. What can you ask?', "L'enseignante parle très vite. Que peux-tu demander ?", 'Ẹ jọ̀ọ́, ẹ sọ ọ́ díẹ̀díẹ̀',
          ['Ẹ jọ̀ọ́, ẹ sọ ọ́ díẹ̀díẹ̀', 'Ẹ jọ̀ọ́, ẹ jókòó', 'Ẹ kú àbọ̀', 'Ó dàbọ̀, mà'],
          ex='"Ẹ sọ ọ́ díẹ̀díẹ̀" = say it slowly. Polite ẹ for the teacher.', exf="« Ẹ sọ ọ́ díẹ̀díẹ̀ » = dites-le lentement. Le poli ẹ pour l'enseignante.")),
    (5, m(None, 'You did not understand at all. What do you tell the teacher?', "Tu n'as rien compris. Que dis-tu à l'enseignante ?", 'Kò yé mi, mà',
          ['Kò yé mi, mà', 'Ó yé mi, mà', 'Ẹ ṣé, mà', 'Mo dé, mà'], ex='Kò = not: "kò yé mi" = it is not clear to me.', exf="Kò = ne pas : « kò yé mi » = ce n'est pas clair pour moi.")),
    (9, school(None, 'Ṣé o ní ìbéèrè? Dìde.', 'stand', 'Stand to ask your question.', "Lève-toi pour poser ta question.")),
    (13, m(None, 'Bísí forgot her book at home. What does she say?', 'Bísí a oublié son livre à la maison. Que dit-elle ?', 'Mo gbàgbé ìwé mi',
           ['Mo gbàgbé ìwé mi', 'Mo ní ìwé mi', 'Ìwé mi dára', 'Mo kà ìwé mi'], talk=talk('woman', 'Háà! Mo gbàgbé ìwé mi!', False, 'Pẹ̀lẹ́!'))),
    (17, ty(None, 'Ask Túndé for help: type "help me".', 'Demande de l\'aide à Túndé : écris « aide-moi ».', 'Ràn mí lọ́wọ́', accept=['Ran mi lowo'])),
])

A = 'yo-k3b4-'
B4 = topic(A, [
    ('Pẹ́ńsùlù', 'Pencil', 'Crayon', '"Pẹ́ńsùlù" comes from English "pencil".', "« Pẹ́ńsùlù » vient de l'anglais « pencil »."),
    ('Kálámù', 'Pen', 'Stylo', None, None),
    ('Tábìlì', 'Table, desk', 'Table, bureau', None, None),
    ('Àga', 'Chair', 'Chaise', None, None),
    ('Kíláàsì', 'Classroom, class', 'Classe', None, None),
    ('Ìwé ìtàn', 'Storybook', "Livre d'histoires", None, None),
    ('Rúlà', 'Ruler', 'Règle', None, None),
], [
    (2, school(None, 'Gbé àpò rẹ, mú kálámù jáde.', 'bag', '"Mú ... jáde" = take out. First, take your bag.', "« Mú ... jáde » = sortir. D'abord, prends ton sac.")),
    (6, m(None, 'Túndé asks "Ṣé o ní pẹ́ńsùlù?" What does he want?', 'Túndé demande « Ṣé o ní pẹ́ńsùlù ? » Que veut-il ?', 'A pencil',
          ['A pencil', 'A chair', 'A bag', 'Some food'], ['Un crayon', 'Une chaise', 'Un sac', 'De la nourriture'], talk=talk('ugo', 'Ṣé o ní pẹ́ńsùlù?'))),
    (10, school(None, 'Ṣí ìwé ìtàn rẹ.', 'book', 'Open your storybook.', "Ouvre ton livre d'histoires.")),
    (14, m(None, 'Where do you sit in class?', 'Où tʼassieds-tu en classe ?', 'Lórí àga', ['Lórí àga', 'Lórí pátákó', 'Nínú àpò', 'Nínú ìwé'],
           ex='"Lórí àga" = on the chair.', exf="« Lórí àga » = sur la chaise.")),
    (18, school(None, 'Dìde, kí o jáde kúrò ní kíláàsì.', 'stand', '"Jáde kúrò ní" = go out of. Stand up first!', "« Jáde kúrò ní » = sortir de. Lève-toi d'abord !")),
])

B5 = revision('yo-k3b5-', [B1, B2, B3, B4])

B6 = day('yo-k3b6-', [
    (1, school(None, 'Ẹ káàárọ̀! Ẹ jókòó.', 'sit', 'Class starts.', "La classe commence.", seated=False)),
    (4, school(None, 'Ṣí ìwé rẹ, kí o kà á.', 'book', 'Reading time.', "L'heure de la lecture.")),
    (7, m(None, 'You lost the page. What do you say?', 'Tu as perdu la page. Que dis-tu ?', 'Ẹ jọ̀ọ́, ẹ tún un sọ',
          ['Ẹ jọ̀ọ́, ẹ tún un sọ', 'Ẹ kú alẹ́', 'Ẹ ṣé púpọ̀', 'Ó dàbọ̀'], talk=talk('woman', 'Ojú ewé kẹwàá.', False, 'Ó dáa!'),
          ex='"Ojú ewé kẹwàá" = page ten. Ask her to say it again.', exf="« Ojú ewé kẹwàá » = page dix. Demande-lui de répéter.")),
    (10, school(None, 'Kọ orúkọ rẹ sí pátákó.', 'write', 'Your turn at the board.', "Ton tour au tableau.", board='clean')),
    (13, school(None, 'Nu pátákó, jọ̀ọ́.', 'erase', 'Clean the board.', "Efface le tableau.")),
    (16, m(None, 'Túndé is stuck on a question. What does he say to you?', 'Túndé bloque sur une question. Que te dit-il ?', 'Ràn mí lọ́wọ́',
           ['Ràn mí lọ́wọ́', 'Ó yé mi', 'Mo dé', 'Dákẹ́'], talk=talk('ugo', 'Kò yé mi...'))),
    (19, school(None, 'Ó dàbọ̀! Gbé àpò rẹ.', 'bag', 'Home time.', "L'heure de rentrer.")),
], [B1, B2, B3, B4])

B7 = boss('yo-k3b7-',
          m(None, "The teacher's class test. She asks \"Ṣé ó yé gbogbo yín?\" What is she asking?", "L'épreuve de l'enseignante. Elle demande « Ṣé ó yé gbogbo yín ? » Que demande-t-elle ?",
            'Do you all understand?', ['Do you all understand?', 'Are you all hungry?', 'Are you all here?', 'Do you all have bags?'],
            ['Vous comprenez tous ?', 'Vous avez tous faim ?', 'Vous êtes tous là ?', 'Vous avez tous un sac ?'],
            ex='"Gbogbo yín" = all of you.', exf="« Gbogbo yín » = vous tous.", talk=talk('woman', 'Ṣé ó yé gbogbo yín?', False, 'Ó dáa!')),
          m(None, 'She says "Ọmọ tó gbọ́n ni ọ́!" What are you?', 'Elle dit « Ọmọ tó gbọ́n ni ọ́ ! » Que es-tu ?', 'A clever child',
            ['A clever child', 'A lazy child', 'A new child', 'A hungry child'], ['Un enfant intelligent', 'Un enfant paresseux', 'Un nouvel enfant', 'Un enfant affamé'],
            ex='"Gbọ́n" = be clever, wise.', exf="« Gbọ́n » = être intelligent, sage.", talk=talk('woman', 'Ọmọ tó gbọ́n ni ọ́!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('yo-k3b-1', 'Kà àti kọ: read and write', 'Kà àti kọ : lire et écrire', B1),
      ('yo-k3b-2', 'Ẹ tẹ́tí sílẹ̀: listen', 'Ẹ tẹ́tí sílẹ̀ : écoutez', B2),
      ('yo-k3b-3', "Kò yé mi: I don't understand", 'Kò yé mi : je ne comprends pas', B3),
      ('yo-k3b-4', 'Nǹkan ilé-ìwé: school things', "Nǹkan ilé-ìwé : les affaires d'école", B4),
      ('yo-k3b-5', 'Revision: the classroom chest', 'Révision : le coffre de la classe', B5),
      ('yo-k3b-6', 'Ní kíláàsì: a day in class', 'Ní kíláàsì : une journée en classe', B6),
      ('yo-k3b-7', "Ìdánwò olùkọ́: the teacher's test", "Ìdánwò olùkọ́ : l'épreuve de l'enseignante", B7)]

# ══ Section 3: numbers 11-20 and age ═════════════════════════════════════════════════════════════════════════
A = 'yo-k3c1-'
C1 = topic(A, [
    ('Ọ̀kan', 'One (counting)', 'Un (compter)', 'Counting out loud uses these forms: ọ̀kan, èjì, ẹ̀ta... With things: iṣu kan, iṣu méjì.',
     "Pour compter à voix haute : ọ̀kan, èjì, ẹ̀ta... Avec des choses : iṣu kan, iṣu méjì."),
    ('Èjì', 'Two (counting)', 'Deux (compter)', None, None),
    ('Ẹ̀ta', 'Three (counting)', 'Trois (compter)', None, None),
    ('Ẹ̀rin', 'Four (counting)', 'Quatre (compter)', None, None),
    ('Àrún', 'Five (counting)', 'Cinq (compter)', None, None),
    ('Ẹ̀fà', 'Six (counting)', 'Six (compter)', None, None),
    ('Ẹ̀wá', 'Ten (counting)', 'Dix (compter)', None, None),
], [
    (1, m(None, 'Kúnlé counts the drum beats: "Ọ̀kan, èjì, ẹ̀ta..." What comes next?', 'Kúnlé compte les coups : « Ọ̀kan, èjì, ẹ̀ta... » Quelle est la suite ?', 'Ẹ̀rin',
          ['Ẹ̀rin', 'Àrún', 'Ẹ̀wá', 'Èjì'], talk=talk('obinna', 'Ọ̀kan, èjì, ẹ̀ta...', True, 'Ó dáa!'))),
    (5, m(None, 'How do you say "seven, eight, nine" when counting?', 'Comment dit-on « sept, huit, neuf » en comptant ?', 'Èje, ẹ̀jọ, ẹ̀sán',
          ['Èje, ẹ̀jọ, ẹ̀sán', 'Ẹ̀fà, èje, ẹ̀jọ', 'Ọ̀kan, èjì, ẹ̀ta', 'Ẹ̀ta, ẹ̀rin, àrún'])),
    (9, count(None, 'Fún mi ní àgbàdo márùn-ún.', 5, 'woman', 'corn', 'With things it is "márùn-ún", counting aloud "àrún".',
              "Avec les choses c'est « márùn-ún », en comptant « àrún ».")),
    (13, m(None, 'Which one is "two yams"?', 'Lequel veut dire « deux ignames » ?', 'Iṣu méjì', ['Iṣu méjì', 'Iṣu èjì', 'Méjì iṣu', 'Èjì iṣu'],
           ex='With things: the number AFTER the thing, in its "m-" form: iṣu méjì.', exf="Avec les choses : le nombre APRÈS la chose, forme en « m- » : iṣu méjì.")),
    (17, count(None, 'Iṣu mẹ́jọ, jọ̀ọ́.', 8, 'elder', 'yam', '"Mẹ́jọ" = eight (with things).', "« Mẹ́jọ » = huit (avec les choses).")),
])

A = 'yo-k3c2-'
C2 = topic(A, [
    ('Ọ̀kanlá', 'Eleven', 'Onze', '"Ọ̀kanlá" = one added to ten: -lá = on top of ten.', "« Ọ̀kanlá » = un ajouté à dix : -lá = en plus de dix."),
    ('Èjìlá', 'Twelve', 'Douze', None, None),
    ('Ẹ̀tàlá', 'Thirteen', 'Treize', None, None),
    ('Ẹ̀rìnlá', 'Fourteen', 'Quatorze', None, None),
    ('Mọ́kànlá', 'Eleven (things)', 'Onze (objets)', None, None),
    ('Méjìlá', 'Twelve (things)', 'Douze (objets)', None, None),
], [
    (1, m(None, '11 to 14 add to ten with "-lá". What is 12 when counting?', '11 à 14 ajoutent à dix avec « -lá ». Comment dit-on 12 en comptant ?', 'Èjìlá',
          ['Èjìlá', 'Ẹ̀tàlá', 'Ọ̀kanlá', 'Ẹ̀rìnlá'], ex='Èjì (two) + lá = èjìlá, 12.', exf="Èjì (deux) + lá = èjìlá, 12.")),
    (5, m(None, 'What is "ẹ̀rìnlá"?', 'Que veut dire « ẹ̀rìnlá » ?', '14', ['14', '4', '40', '13'])),
    (9, m(None, 'Bísí buys "ẹyin méjìlá". How many eggs?', 'Bísí achète « ẹyin méjìlá ». Combien d\'œufs ?', '12', ['12', '2', '20', '11'],
          talk=talk('woman', 'Mo fẹ́ ẹyin méjìlá.'), ex='"Ẹyin" = egg(s). Méjìlá = twelve (with things).', exf="« Ẹyin » = œuf(s). Méjìlá = douze (avec les choses).")),
    (13, m(None, 'Count on from ten: ẹ̀wá, ọ̀kanlá, èjìlá...', 'Continue après dix : ẹ̀wá, ọ̀kanlá, èjìlá...', 'Ẹ̀tàlá', ['Ẹ̀tàlá', 'Ẹ̀ta', 'Ẹ̀rìnlá', 'Ogún'])),
    (17, ty(None, 'Type 11 in Yoruba (counting form).', 'Écris 11 en yoruba (forme pour compter).', 'Ọ̀kanlá')),
])

A = 'yo-k3c3-'
C3 = topic(A, [
    ('Ẹ̀ẹ́dógún', 'Fifteen', 'Quinze', '"Ẹ̀ẹ́dógún" = five taken from twenty: 15 counts DOWN from 20!', "« Ẹ̀ẹ́dógún » = cinq ôtés de vingt : 15 compte À REBOURS depuis 20 !"),
    ('Ẹ̀rìndínlógún', 'Sixteen', 'Seize', '"Ẹ̀rìn dín ní ogún" = four less than twenty.', "« Ẹ̀rìn dín ní ogún » = quatre de moins que vingt."),
    ('Ẹ̀tàdínlógún', 'Seventeen', 'Dix-sept', None, None),
    ('Èjìdínlógún', 'Eighteen', 'Dix-huit', '"Èjì dín ní ogún" = two less than twenty.', "« Èjì dín ní ogún » = deux de moins que vingt."),
    ('Ọ̀kàndínlógún', 'Nineteen', 'Dix-neuf', None, None),
    ('Ogún', 'Twenty', 'Vingt', None, None),
], [
    (1, m(None, 'In Yoruba, 18 is "èjìdínlógún". What does it really say?', 'En yoruba, 18 se dit « èjìdínlógún ». Que dit ce mot ?', 'Two less than twenty',
          ['Two less than twenty', 'Ten plus eight', 'Eight tens', 'Two times nine'], ['Deux de moins que vingt', 'Dix plus huit', 'Huit dizaines', 'Deux fois neuf'],
          ex='From 15 to 19, Yoruba counts BACK from twenty: dín = less, lógún = from twenty.', exf="De 15 à 19, le yoruba compte DEPUIS vingt : dín = moins, lógún = de vingt.")),
    (5, m(None, 'So what is "ọ̀kàndínlógún"?', 'Alors, que veut dire « ọ̀kàndínlógún » ?', '19', ['19', '11', '21', '9'], ex='One less than twenty = 19.', exf="Un de moins que vingt = 19.")),
    (9, m(None, 'What is 20?', 'Comment dit-on 20 ?', 'Ogún', ['Ogún', 'Ẹ̀wá', 'Ẹ̀ẹ́dógún', 'Èjìlá'])),
    (13, m(None, 'Kúnlé says "ẹ̀tàdínlógún". Which number?', 'Kúnlé dit « ẹ̀tàdínlógún ». Quel nombre ?', '17', ['17', '13', '3', '23'],
           talk=talk('obinna', 'Ẹ̀tàdínlógún!', True))),
    (17, ty(None, 'Type 20 in Yoruba.', 'Écris 20 en yoruba.', 'Ogún')),
])

A = 'yo-k3c4-'
C4 = topic(A, [
    ('Ọdún', 'Year', 'Année', None, None),
    ('Ọmọ ọdún mélòó ni ọ́?', 'How old are you?', 'Quel âge as-tu ?', '"Ọmọ ọdún mélòó ni ọ́?" = a child of how many years are you?',
     "« Ọmọ ọdún mélòó ni ọ́ ? » = tu es un enfant de combien d'années ?"),
    ('Ọjọ́ ìbí', 'Birthday', 'Anniversaire', '"Ọjọ́ ìbí" = day of birth.', "« Ọjọ́ ìbí » = jour de naissance."),
    ('Ẹ kú ọjọ́ ìbí', 'Happy birthday', 'Joyeux anniversaire', None, None),
    ('Àgbà', 'Elder, older', 'Ancien, plus âgé', None, None),
    ('Kékeré', 'Small, young', 'Petit, jeune', None, None),
], [
    (1, m(None, 'Túndé asks you a question. What does he want to know?', 'Túndé te pose une question. Que veut-il savoir ?', 'How old you are',
          ['How old you are', 'Your name', 'Where you live', 'What you want'], ['Ton âge', 'Ton nom', 'Où tu habites', 'Ce que tu veux'],
          talk=talk('ugo', 'Ọmọ ọdún mélòó ni ọ́?'))),
    (5, m(None, 'You are ten. How do you answer?', 'Tu as dix ans. Comment réponds-tu ?', 'Ọmọ ọdún mẹ́wàá ni mí',
          ['Ọmọ ọdún mẹ́wàá ni mí', 'Ọmọ ọdún mẹ́ta ni mí', 'Ọdún mẹ́wàá ni ìwé', 'Mẹ́wàá ni orúkọ mi'],
          ex='"Ọmọ ọdún mẹ́wàá ni mí" = I am ten years old (a child of ten years).', exf="« Ọmọ ọdún mẹ́wàá ni mí » = j'ai dix ans.")),
    (9, m(None, "It is Bísí's birthday. What do you say?", "C'est l'anniversaire de Bísí. Que lui dis-tu ?", 'Ẹ kú ọjọ́ ìbí!',
          ['Ẹ kú ọjọ́ ìbí!', 'Ẹ kú alẹ́!', 'Pẹ̀lẹ́!', 'Ẹ má bínú!'], talk=talk('woman', 'Òní ni ọjọ́ ìbí mi!', True, 'Ẹ ṣé!'))),
    (13, m(None, 'Bísí is twelve: "Ọmọ ọdún ___ ni mí."', 'Bísí a douze ans : « Ọmọ ọdún ___ ni mí. »', 'méjìlá', ['méjìlá', 'mẹ́ta', 'ogún', 'mẹ́wàá'])),
    (17, count(None, 'Ọjọ́ ìbí mi ni! Fún mi ní àgbàdo méje.', 7, 'ugo', 'corn', "Túndé's birthday treat: seven corn cobs.", "Pour l'anniversaire de Túndé : sept épis.")),
])

C5 = revision('yo-k3c5-', [C1, C2, C3, C4])

C6 = day('yo-k3c6-', [
    (1, school(None, 'Ẹ dìde, kí ẹ ka ọ̀kan dé ogún.', 'stand', '"Ka ... dé" = count ... to. Stand up and count to twenty!',
               "« Ka ... dé » = compter ... jusqu'à. Lève-toi et compte jusqu'à vingt !")),
    (4, m(None, 'Count on: ẹ̀rìnlá, ẹ̀ẹ́dógún, ...', 'Continue : ẹ̀rìnlá, ẹ̀ẹ́dógún, ...', 'Ẹ̀rìndínlógún', ['Ẹ̀rìndínlógún', 'Ẹ̀tàlá', 'Ogún', 'Ẹ̀fà'])),
    (7, count(None, 'Fún mi ní ọ̀gẹ̀dẹ̀ mẹ́sàn-án.', 9, 'woman', 'plantain', '"Mẹ́sàn-án" = nine.', "« Mẹ́sàn-án » = neuf.")),
    (10, m(None, "Túndé's grandmother asks his age: he is 15. What does he say?", "La grand-mère de Túndé demande son âge : il a 15 ans. Que dit-il ?", 'Ọmọ ọdún mẹ́ẹ̀ẹ́dógún ni mí',
           ['Ọmọ ọdún mẹ́ẹ̀ẹ́dógún ni mí', 'Ọmọ ọdún márùn-ún ni mí', 'Ọmọ ọdún ogún ni mí', 'Ọmọ ọdún mẹ́wàá ni mí'],
           ex='15 with things = mẹ́ẹ̀ẹ́dógún.', exf="15 avec les choses = mẹ́ẹ̀ẹ́dógún.")),
    (13, count(None, 'Ata mẹ́wàá, ẹ jọ̀ọ́.', 10, 'elder', 'pepper', 'Ten peppers.', "Dix piments.")),
    (16, count(None, 'A jẹ́ mẹ́fà lónìí. Gbé àwo mẹ́fà wá.', 6, 'woman', 'plate', 'Six people for the birthday dinner.', "Six personnes pour le dîner d'anniversaire.", scene='kitchen')),
    (19, m(None, 'Everyone sings for Bísí. What do they say?', 'Tout le monde chante pour Bísí. Que disent-ils ?', 'Ẹ kú ọjọ́ ìbí!',
           ['Ẹ kú ọjọ́ ìbí!', 'Ẹ kú àárọ̀!', 'Ó dàbọ̀!', 'Kò yé mi!'], talk=talk('woman', 'Ẹ ṣé o!', True))),
], [C1, C2, C3, C4])

C7 = boss('yo-k3c7-',
          m(None, 'The number test. The teacher writes 18. What is it?', "L'épreuve des nombres. L'enseignante écrit 18. Comment le dit-on ?", 'Èjìdínlógún',
            ['Èjìdínlógún', 'Ẹ̀jọ', 'Ẹ̀tàdínlógún', 'Èjìlá'], ex='Two less than twenty.', exf="Deux de moins que vingt.",
            talk=talk('woman', 'Kí ni èyí?', False, 'Ó dáa!')),
          m(None, 'She says "O mọ ìṣirò!" What do you know?', 'Elle dit « O mọ ìṣirò ! » Que sais-tu ?', 'Numbers, maths',
            ['Numbers, maths', 'Proverbs', 'Cooking', 'Dancing'], ['Les nombres, les maths', 'Les proverbes', 'La cuisine', 'La danse'],
            ex='"Ìṣirò" = counting, maths.', exf="« Ìṣirò » = le calcul, les maths.", talk=talk('woman', 'O mọ ìṣirò!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('yo-k3c-1', 'Ọ̀kan, èjì, ẹ̀ta: counting aloud', 'Ọ̀kan, èjì, ẹ̀ta : compter à voix haute', C1),
      ('yo-k3c-2', 'Ọ̀kanlá: 11 to 14', 'Ọ̀kanlá : de 11 à 14', C2),
      ('yo-k3c-3', 'Ẹ̀ẹ́dógún: 15 to 20, counting back', 'Ẹ̀ẹ́dógún : de 15 à 20, à rebours', C3),
      ('yo-k3c-4', 'Ọmọ ọdún mélòó? Age and birthdays', 'Ọmọ ọdún mélòó ? Âge et anniversaires', C4),
      ('yo-k3c-5', 'Revision: the number chest', 'Révision : le coffre des nombres', C5),
      ('yo-k3c-6', 'Ọjọ́ ìbí: a birthday', 'Ọjọ́ ìbí : un anniversaire', C6),
      ('yo-k3c-7', 'Ìdánwò ìṣirò: the number test', "Ìdánwò ìṣirò : l'épreuve des nombres", C7)]

if __name__ == '__main__':
    yk.write(START, END, 3, {1: S1, 2: S2, 3: S3})
