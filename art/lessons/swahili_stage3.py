"""Swahili stage 3, Shule na kibanda cha chakula (school and food stall): 3 sections x 7 lessons (12/13, notes/swahili-plan.md).
  1 School, food and counting (classroom acts with Mwalimu, Zawadi's food stall, the kitchen, counting 1-10 with things)
  2 In the classroom (soma / andika, sikilizeni / nyamazeni, Sielewi / Sijui, school things, asking + answering)
  3 Numbers 11-20 and age (kumi na ... = ten and ..., ishirini, Una miaka mingapi?, Heri ya siku ya kuzaliwa)
Scenes (Swahili renders, art/blender/swahili_scene.py): school, food, kitchen. Run AFTER swahili_stage2.py:
  python art/lessons/swahili_stage3.py      (sources: art/SWAHILI_RESEARCH.md; every line needs native review)
Numbers with things use the n- class (ndizi tatu, sahani tano), so they match the plain number words."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('sk', Path(__file__).resolve().parent / 'swahili_kit.py')
sk = importlib.util.module_from_spec(spec); spec.loader.exec_module(sk)
m, ty, talk, act, WHO = sk.m, sk.ty, sk.talk, sk.act, sk.WHO
topic, day, revision, boss = sk.topic, sk.day, sk.revision, sk.boss
START, END = '  // >>> stage-3 (art/lessons/swahili_stage3.py)', '  // <<< stage-3'

# ── scene helpers (labels must match SCHOOL_ACTIONS / FOOD_ACTIONS / KITCHEN_ACTIONS, same as hausa_stage3.py) ─────
ACT = {'sit': ('Sit down', 'Assieds-toi'), 'stand': ('Stand up', 'Lève-toi'), 'bag': ('Take your bag', 'Prends ton sac'),
       'point': ('Point at the board', 'Montre le tableau'), 'erase': ('Wipe the board', 'Efface le tableau'),
       'write': ('Write your name on the board', 'Écris ton nom au tableau'), 'book': ('Open your book', 'Ouvre ton livre')}
ORDER = list(ACT)


def school(i, line, goal, ex, exf, seated=True, board='writing', book='closed'):
    """The teacher (mwalimu) says `line`; the learner's own character does it."""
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
A = 'sw-k3a1-'
A1 = topic(A, [
    ('Mwalimu', 'Teacher', 'Enseignant(e)', '"Mwalimu" = teacher, for a man or a woman. Pupils simply call them "Mwalimu".',
     "« Mwalimu » = enseignant ou enseignante. Les élèves disent simplement « Mwalimu »."),
    ('Mwanafunzi', 'Student', 'Élève', None, None),
    ('Mkoba', 'Bag', 'Sac', None, None),
    ('Ubao', 'Board', 'Tableau', None, None),
    ('Kitabu', 'Book', 'Livre', '"Kitabu" (from Arabic kitab); many: "vitabu".', "« Kitabu » (de l'arabe kitab) ; plusieurs : « vitabu »."),
    ('Chaki', 'Chalk', 'Craie', None, None),
    ('Darasa', 'Classroom', 'Salle de classe', None, None),
], [
    (1, school(None, 'Simameni!', 'stand', 'Class starts: "Simameni!" = stand up (to the whole class: -eni). Tap yourself.',
               "La classe commence : « Simameni ! » = levez-vous (à toute la classe : -eni). Touche-toi.")),
    (3, m(None, 'The class greets the teacher in the morning. What do they say?', "La classe salue l'enseignant le matin. Que dit-elle ?",
          'Shikamoo, Mwalimu', ['Shikamoo, Mwalimu', 'Usiku mwema', 'Kwa heri', 'Poa'],
          ex='Pupils greet the teacher with respect: "Shikamoo, Mwalimu!" The teacher answers "Marahaba!"',
          exf="Les élèves saluent l'enseignant avec respect : « Shikamoo, Mwalimu ! » Il répond « Marahaba ! »")),
    (5, school(None, 'Kaeni.', 'sit', '"Kaeni" = sit down (all of you). Tap your bench.', "« Kaeni » = asseyez-vous. Touche ton banc.", seated=False)),
    (8, school(None, 'Chukua mkoba wako.', 'bag', '"Chukua" = take, "mkoba wako" = your bag.', "« Chukua » = prends, « mkoba wako » = ton sac.")),
    (11, school(None, 'Onyesha ubao.', 'point', '"Onyesha" = show, point at.', "« Onyesha » = montre.")),
    (14, school(None, 'Futa ubao.', 'erase', '"Futa" = wipe. Fetch the duster from the table.', "« Futa » = efface. Va chercher la brosse.")),
    (17, school(None, 'Andika jina lako ubaoni.', 'write', '"Andika" = write, "jina lako" = your name, "ubaoni" = on the board.',
                "« Andika » = écris, « jina lako » = ton nom, « ubaoni » = au tableau.", board='clean')),
    (20, school(None, 'Fungua kitabu.', 'book', '"Fungua" = open (like the door at home).', "« Fungua » = ouvre (comme la porte à la maison).")),
])

A = 'sw-k3a2-'
A2 = topic(A, [
    ('Mahindi', 'Corn', 'Maïs', None, None),
    ('Pilipili', 'Pepper', 'Piment', None, None),
    ('Ndizi', 'Banana, plantain', 'Banane, plantain', '"Ndizi" = banana; cooking plantains are "ndizi mbichi" (green bananas).',
     "« Ndizi » = banane ; les plantains à cuire sont « ndizi mbichi » (bananes vertes)."),
    ('Kiazi kikuu', 'Yam', 'Igname', '"Kiazi kikuu" = the big tuber: yam.', "« Kiazi kikuu » = le gros tubercule : igname."),
    ('Pesa', 'Money', 'Argent', None, None),
    ('Chakula', 'Food', 'Nourriture', None, None),
    ('Kibanda', 'Stall, hut', 'Étal, cabane', None, None),
], [
    (1, sell(None, 'Tafadhali, nipe mahindi.', 'corn', 'woman', ['pepper', 'yam', 'plantain'],
             '"Nipe mahindi" = give me corn: roasted corn is a coast street snack.', "« Nipe mahindi » = donne-moi du maïs : le maïs grillé est un en-cas de rue.")),
    (4, sell(None, 'Nipe pilipili.', 'pepper', 'ugo', ['corn', 'yam', 'money'], '"Pilipili" = pepper.', "« Pilipili » = piment.")),
    (7, sell(None, 'Nataka ndizi, tafadhali.', 'plantain', 'elder', ['corn', 'pepper', 'yam'],
             '"Nataka" = I want, "ndizi" = plantain.', "« Nataka » = je veux, « ndizi » = plantain.")),
    (10, sell(None, 'Chukua pesa.', 'money', 'woman', ['corn', 'plantain', 'yam'], '"Chukua pesa" = take the money.', "« Chukua pesa » = prends l'argent.")),
    (13, sell(None, 'Nipe kiazi kikuu, mwanangu.', 'yam', 'elder', ['pepper', 'plantain', 'money'], '"Kiazi kikuu" = yam.', "« Kiazi kikuu » = igname.")),
    (16, m(None, 'A customer asks "Bei gani?" What does she want to know?', 'Une cliente demande « Bei gani ? » Que veut-elle savoir ?', 'The price',
           ['The price', 'Your name', 'The time', 'The way home'], ['Le prix', 'Ton nom', "L'heure", 'Le chemin de la maison'],
           ex='"Bei" = price, "gani" = what: what price?', exf="« Bei » = prix, « gani » = quel : quel prix ?", talk=talk('woman', 'Bei gani?', False, 'Shilingi kumi!'))),
    (19, sell(None, 'Asante! Chukua pesa.', 'money', 'ugo', ['corn', 'pepper', 'yam'], 'Last customer: take the money. Well done at the stall!',
              "Dernier client : prends l'argent. Bravo à l'étal !")),
])

A = 'sw-k3a3-'
A3 = topic(A, [
    ('Jiko', 'Kitchen, stove', 'Cuisine, foyer', None, None),
    ('Kuni', 'Firewood', 'Bois de chauffe', None, None),
    ('Chumvi', 'Salt', 'Sel', None, None),
    ('Sahani', 'Plate', 'Assiette', None, None),
    ('Sufuria', 'Cooking pot', 'Marmite', None, None),
    ('Kimeiva', 'It is cooked', "C'est cuit", '"Chakula kimeiva" = the food is cooked, ready.', "« Chakula kimeiva » = la nourriture est cuite."),
    ('Mchuzi', 'Stew, curry', 'Sauce, ragoût', '"Mchuzi" = the stew or curry served with rice or ugali; coast mchuzi has coconut.',
     "« Mchuzi » = la sauce servie avec le riz ou l'ugali ; sur la côte, à la noix de coco."),
], [
    (1, cook(None, 'Lete kuni kwa moto.', 'wood', 'woman', ['salt', 'water', 'plate'],
             '"Lete kuni" = bring firewood, "kwa moto" = for the fire.', "« Lete kuni » = apporte du bois, « kwa moto » = pour le feu.")),
    (4, cook(None, 'Lete chumvi.', 'salt', 'woman', ['pepper', 'wood', 'food'], '"Chumvi" = salt.', "« Chumvi » = sel.")),
    (7, cook(None, 'Lete pilipili.', 'pepper', 'woman', ['salt', 'water', 'stand'], '"Pilipili" = pepper: for the mchuzi.', "« Pilipili » = piment : pour le mchuzi.")),
    (10, cook(None, 'Lete maji.', 'water', 'ugo', ['wood', 'plate', 'sit'], '"Maji" = water.', "« Maji » = eau.")),
    (13, cook(None, 'Lete sahani.', 'plate', 'woman', ['food', 'salt', 'water'], '"Sahani" = plate(s).', "« Sahani » = assiette(s).")),
    (16, cook(None, 'Chakula kimeiva. Kilete.', 'food', 'woman', ['plate', 'wood', 'pepper'], '"Kimeiva" = it is cooked; "kilete" = bring it.',
              "« Kimeiva » = c'est cuit ; « kilete » = apporte-le.")),
    (19, cook(None, 'Karibu chakula! Chukua, ukae.', 'eat', 'woman', ['sit', 'stand', 'water'], '"Karibu chakula" = come and eat; "chukua, ukae" = take it and sit.',
              "« Karibu chakula » = viens manger ; « chukua, ukae » = prends et assieds-toi.")),
])

A = 'sw-k3a4-'
A4 = topic(A, [
    ('Moja', 'One', 'Un', None, None),
    ('Mbili', 'Two', 'Deux', None, None),
    ('Tatu', 'Three', 'Trois', None, None),
    ('Nne', 'Four', 'Quatre', None, None),
    ('Tano', 'Five', 'Cinq', None, None),
    ('Sita', 'Six', 'Six', None, None),
    ('Saba', 'Seven', 'Sept', None, None),
    ('Kumi', 'Ten', 'Dix', None, None),
], [
    (2, count(None, 'Nipe ndizi mbili.', 2, 'woman', 'plantain', 'Ndizi mbili = two plantains. The number comes AFTER the thing.',
              "Ndizi mbili = deux plantains. Le nombre vient APRÈS la chose.")),
    (5, count(None, 'Ndizi tatu, tafadhali.', 3, 'elder', 'plantain', 'Three plantains.', "Trois plantains.")),
    (8, count(None, 'Nataka pilipili nne.', 4, 'ugo', 'pepper', '"Nne" = four.', "« Nne » = quatre.")),
    (11, count(None, 'Lete sahani tano.', 5, 'woman', 'plate', 'Five plates for the family dinner.', "Cinq assiettes pour le dîner.", scene='kitchen')),
    (14, count(None, 'Nipe pilipili sita.', 6, 'elder', 'pepper', '"Sita" = six.', "« Sita » = six.")),
    (16, m(None, 'Count on: tano, sita, saba, nane, ... What comes next?', 'Continue : tano, sita, saba, nane, ... Quel nombre vient ensuite ?', 'Tisa',
           ['Tisa', 'Kumi', 'Nne', 'Moja'], ex='nane = 8, tisa = 9, kumi = 10.', exf="nane = 8, tisa = 9, kumi = 10.")),
    (17, count(None, 'Ndizi saba, mwanangu!', 7, 'ugo', 'plantain', '"Saba" = seven.', "« Saba » = sept.")),
    (20, count(None, 'Pilipili kumi, tafadhali.', 10, 'woman', 'pepper', '"Kumi" = ten. You can count to ten!', "« Kumi » = dix. Tu sais compter jusqu'à dix !")),
])

A5 = revision('sw-k3a5-', [A1, A2, A3, A4])

A6 = day('sw-k3a6-', [
    (1, school(None, 'Habari za asubuhi! Kaeni.', 'sit', 'Morning: class starts.', "Le matin : la classe commence.", seated=False)),
    (3, school(None, 'Fungua kitabu.', 'book', 'Reading time.', "L'heure de la lecture.")),
    (5, school(None, 'Andika jina lako ubaoni.', 'write', 'Your turn at the board.', "Ton tour au tableau.", board='clean')),
    (7, school(None, 'Kwa heri! Chukua mkoba wako.', 'bag', 'Home time: take your bag.', "L'heure de rentrer : prends ton sac.")),
    (10, sell(None, 'Nipe mahindi, tafadhali.', 'corn', 'ugo', ['pepper', 'yam', 'plantain'], 'Afternoon at the stall.', "L'après-midi à l'étal.")),
    (12, count(None, 'Nipe ndizi tatu.', 3, 'elder', 'plantain', 'Three plantains.', "Trois plantains.")),
    (14, sell(None, 'Chukua pesa.', 'money', 'woman', ['corn', 'plantain', 'yam'], 'Take the money.', "Prends l'argent.")),
    (17, count(None, 'Tuko wanne. Lete sahani nne.', 4, 'woman', 'plate', '"Tuko wanne" = we are four.', "« Tuko wanne » = nous sommes quatre.", scene='kitchen')),
    (20, cook(None, 'Karibu chakula! Chukua, ukae. Tule!', 'eat', 'woman', ['sit', 'stand', 'water'], 'Dinner: "Tule!" = let us eat!', "Le dîner : « Tule ! » = mangeons !")),
], [A1, A2, A3, A4])

A7 = boss('sw-k3a7-',
          school(None, 'Habari za asubuhi! Simameni. Leo ni mtihani.', 'stand', '"Leo ni mtihani" = today is a test. Stand up!',
                 "« Leo ni mtihani » = aujourd'hui, c'est l'examen. Lève-toi !"),
          m(None, 'Mwalimu smiles: "Wewe ni mwanafunzi hodari!" What are you?', "Mwalimu sourit : « Wewe ni mwanafunzi hodari ! » Que es-tu ?", 'A clever student',
            ['A clever student', 'A late student', 'A new teacher', 'A trader'], ['Un élève doué', 'Un élève en retard', 'Un nouvel enseignant', 'Un commerçant'],
            ex='"Hodari" = clever, skilful, brave. You are now Mwanafunzi!', exf="« Hodari » = doué, habile, courageux. Te voilà Mwanafunzi !"),
          [A1, A2, A3, A4], A6)

S1 = [('sw-k3a-1', 'Shuleni: at school', "Shuleni : à l'école", A1),
      ('sw-k3a-2', 'Kibanda cha chakula: at the food stall', "Kibanda cha chakula : à l'étal", A2),
      ('sw-k3a-3', 'Jikoni: in the kitchen', 'Jikoni : à la cuisine', A3),
      ('sw-k3a-4', 'Hesabu: counting 1-10', "Hesabu : compter jusqu'à 10", A4),
      ('sw-k3a-5', 'Revision: the school chest', "Révision : le coffre de l'école", A5),
      ('sw-k3a-6', 'Siku ya shule: a school day', "Siku ya shule : une journée d'école", A6),
      ('sw-k3a-7', 'Mtihani: the school test', "Mtihani : l'examen de l'école", A7)]

# ══ Section 2: in the classroom ═══════════════════════════════════════════════════════════════════════════════
A = 'sw-k3b1-'
B1 = topic(A, [
    ('Soma', 'Read', 'Lis', None, None),
    ('Andika', 'Write', 'Écris', None, None),
    ('Kalamu', 'Pen', 'Stylo', None, None),
    ('Daftari', 'Exercise book', 'Cahier', None, None),
    ('Herufi', 'Letter (of the alphabet)', "Lettre (de l'alphabet)", None, None),
    ('Neno', 'Word', 'Mot', '"Neno" = word; many: "maneno".', "« Neno » = mot ; plusieurs : « maneno »."),
], [
    (1, school(None, 'Fungua kitabu, ukisome.', 'book', '"Ukisome" = and read it.', "« Ukisome » = et lis-le.")),
    (4, m(None, 'Swahili today is written in which letters?', "Le swahili s'écrit aujourd'hui avec quelles lettres ?", 'Latin letters (a b c)',
          ['Latin letters (a b c)', 'Only Arabic letters', 'Chinese characters', 'It is never written'],
          ['Lettres latines (a b c)', 'Seulement en lettres arabes', 'Caractères chinois', "Il ne s'écrit jamais"],
          ex='Swahili poems were first written in Arabic script on the coast; since the 1800s schools use Latin letters.',
          exf="Les poèmes swahili s'écrivaient d'abord en lettres arabes sur la côte ; depuis le XIXe siècle, l'école utilise les lettres latines.")),
    (7, school(None, 'Andika jina lako ubaoni.', 'write', '"Andika" = write.', "« Andika » = écris.", board='clean')),
    (11, m(None, 'Mwalimu: "Someni kwa sauti." What must the class do?', 'Mwalimu : « Someni kwa sauti. » Que doit faire la classe ?', 'Read out loud',
           ['Read out loud', 'Write quietly', 'Go outside', 'Close the books'], ['Lire à voix haute', 'Écrire en silence', 'Sortir', 'Fermer les livres'],
           ex='"Someni" = read (all of you), "kwa sauti" = with voice: out loud.', exf="« Someni » = lisez, « kwa sauti » = avec la voix : à voix haute.")),
    (15, m(None, 'Which one do you write WITH: kalamu or daftari?', 'Avec lequel écris-tu : kalamu ou daftari ?', 'Kalamu',
           ['Kalamu', 'Daftari', 'Herufi', 'Neno'], ex='Kalamu = pen; daftari = exercise book (you write IN it).',
           exf="Kalamu = stylo ; daftari = cahier (on écrit DEDANS).")),
    (17, school(None, 'Futa ubao.', 'erase', 'Wipe the board.', "Efface le tableau.")),
])

A = 'sw-k3b2-'
B2 = topic(A, [
    ('Sikilizeni', 'Listen (all of you)', 'Écoutez', None, None),
    ('Nyamazeni', 'Be quiet (all of you)', 'Taisez-vous', None, None),
    ('Sijui', "I don't know", 'Je ne sais pas', '"Sijui" = I do not know; "Najua" = I know.', "« Sijui » = je ne sais pas ; « Najua » = je sais."),
    ('Najua', 'I know', 'Je sais', None, None),
    ('Sielewi', "I don't understand", 'Je ne comprends pas', None, None),
    ('Polepole', 'Slowly', 'Lentement', None, None),
], [
    (1, m(None, 'The class is noisy. Mwalimu says "Nyamazeni!" What does she want?', 'La classe est bruyante. Mwalimu dit « Nyamazeni ! » Que veut-elle ?', 'Quiet',
          ['Quiet', 'Singing', 'Running', 'Eating'], ['Du silence', 'Des chants', 'Des courses', 'Manger'])),
    (5, school(None, 'Kaeni, msikilize.', 'sit', '"Msikilize" = and listen (all of you).', "« Msikilize » = et écoutez.", seated=False)),
    (9, m(None, 'Mwalimu asks a question and you have no idea. What do you say?', "Mwalimu pose une question et tu n'en as aucune idée. Que dis-tu ?", 'Sijui',
          ['Sijui', 'Najua', 'Poa', 'Hodi'])),
    (13, m(None, 'Mwalimu speaks too fast. What do you ask?', 'Mwalimu parle trop vite. Que demandes-tu ?', 'Polepole, tafadhali',
           ['Polepole, tafadhali', 'Haraka, tafadhali', 'Kwa heri', 'Karibu'])),
    (17, school(None, 'Onyesha jibu ubaoni.', 'point', 'Point at the answer on the board.', "Montre la réponse au tableau.")),
])

A = 'sw-k3b3-'
B3 = topic(A, [
    ('Swali', 'Question', 'Question', None, None),
    ('Jibu', 'Answer', 'Réponse', None, None),
    ('Sawa', 'Right, OK', "C'est juste, d'accord", None, None),
    ('Kosa', 'Mistake', 'Erreur', None, None),
    ('Uliza', 'Ask', 'Demande', None, None),
    ('Jaribu tena', 'Try again', 'Réessaie', None, None),
], [
    (1, m(None, 'You want to ask Mwalimu something. What do you say first?', "Tu veux demander quelque chose à Mwalimu. Que dis-tu d'abord ?", 'Naomba kuuliza swali',
          ['Naomba kuuliza swali', 'Nyamazeni', 'Kwa heri', 'Lala salama'], ex='"Naomba kuuliza swali" = may I ask a question.', exf="« Naomba kuuliza swali » = puis-je poser une question.")),
    (5, school(None, 'Una swali? Simama.', 'stand', '"Una swali?" = do you have a question? Stand to ask it.', "« Una swali ? » = tu as une question ? Lève-toi pour la poser.")),
    (9, m(None, 'You answer and Mwalimu says "Sawa kabisa!" Was it right?', 'Tu réponds et Mwalimu dit « Sawa kabisa ! » Était-ce juste ?', 'Yes, exactly right',
          ['Yes, exactly right', 'No, it was wrong', 'She did not hear', 'It is home time'], ['Oui, tout à fait juste', "Non, c'était faux", "Elle n'a pas entendu", "C'est l'heure de rentrer"])),
    (13, m(None, 'Juma makes a mistake. Mwalimu says "Si kitu." What does she mean?', 'Juma fait une erreur. Mwalimu dit « Si kitu. » Que veut-elle dire ?', "It's nothing, don't worry",
           ["It's nothing, don't worry", 'Go home', 'Be quiet', 'Sit down'], ["Ce n'est rien, pas de souci", 'Rentre', 'Tais-toi', 'Assieds-toi'])),
    (17, school(None, 'Andika jibu ubaoni.', 'write', 'Write the answer on the board.', "Écris la réponse au tableau.", board='clean')),
])

A = 'sw-k3b4-'
B4 = topic(A, [
    ('Meza', 'Table', 'Table', None, None),
    ('Kifutio', 'Eraser', 'Gomme', None, None),
    ('Rula', 'Ruler', 'Règle', None, None),
    ('Penseli', 'Pencil', 'Crayon', None, None),
    ('Mapumziko', 'Break time', 'Récréation', None, None),
    ('Kengele', 'Bell', 'Cloche', None, None),
], [
    (2, school(None, 'Chukua mkoba, utoe penseli.', 'bag', '"Utoe" = and take out. First, take your bag.', "« Utoe » = et sors. D'abord, prends ton sac.")),
    (6, m(None, 'The kengele rings at 10. What time is it?', 'La kengele sonne à 10 h. Quelle heure est-ce ?', 'Break time',
          ['Break time', 'Bedtime', 'Market day', 'Prayer time'], ['La récréation', "L'heure du coucher", 'Jour de marché', "L'heure de la prière"],
          talk=talk('ugo', 'Kengele! Mapumziko!', True, 'Twende!'))),
    (10, school(None, 'Fungua kitabu cha hadithi.', 'book', '"Kitabu cha hadithi" = storybook.', "« Kitabu cha hadithi » = livre d'histoires.")),
    (14, m(None, 'You wrote a wrong letter. What do you need?', 'Tu as écrit une mauvaise lettre. De quoi as-tu besoin ?', 'Kifutio', ['Kifutio', 'Rula', 'Meza', 'Kengele'])),
    (18, school(None, 'Simama, utoke darasani.', 'stand', '"Utoke darasani" = and go out of the class. Stand up first!', "« Utoke darasani » = et sors de la classe. Lève-toi d'abord !")),
])

B5 = revision('sw-k3b5-', [B1, B2, B3, B4])

B6 = day('sw-k3b6-', [
    (1, school(None, 'Habari za asubuhi! Kaeni.', 'sit', 'Class starts.', "La classe commence.", seated=False)),
    (4, school(None, 'Fungua kitabu, ukisome.', 'book', 'Reading time.', "L'heure de la lecture.")),
    (7, m(None, 'Mwalimu: "Nini maana ya neno ubao?" What is she asking?', 'Mwalimu : « Nini maana ya neno ubao ? » Que demande-t-elle ?', 'What the word ubao means',
          ['What the word ubao means', 'Where the board is', 'Who wrote it', 'How old you are'],
          ['Ce que veut dire le mot ubao', 'Où est le tableau', "Qui l'a écrit", 'Quel âge tu as'])),
    (10, school(None, 'Andika jina lako ubaoni.', 'write', 'Your turn at the board.', "Ton tour au tableau.", board='clean')),
    (13, school(None, 'Futa ubao, tafadhali.', 'erase', 'Clean the board.', "Efface le tableau.")),
    (16, m(None, 'Kengele! What does Juma shout?', 'Kengele ! Que crie Juma ?', 'Mapumziko!', ['Mapumziko!', 'Nyamazeni!', 'Sijui!', 'Hodi!'])),
    (19, school(None, 'Kwa herini! Chukua mkoba wako.', 'bag', 'Home time.', "L'heure de rentrer.")),
], [B1, B2, B3, B4])

B7 = boss('sw-k3b7-',
          m(None, 'The classroom test. Mwalimu asks something you do not understand. What do you say?', "L'épreuve de la classe. Mwalimu demande quelque chose que tu ne comprends pas. Que dis-tu ?",
            'Sielewi, tafadhali rudia', ['Sielewi, tafadhali rudia', 'Nyamazeni', 'Mapumziko', 'Kwa heri']),
          m(None, 'Mwalimu: "Umesoma vizuri!" What did you do?', "Mwalimu : « Umesoma vizuri ! » Qu'as-tu fait ?", 'You read well',
            ['You read well', 'You ran fast', 'You sang loudly', 'You ate everything'], ['Tu as bien lu', 'Tu as couru vite', 'Tu as chanté fort', 'Tu as tout mangé']),
          [B1, B2, B3, B4], B6)

S2 = [('sw-k3b-1', 'Soma na andika: read and write', 'Soma na andika : lire et écrire', B1),
      ('sw-k3b-2', 'Sikilizeni! Listen, I do not understand', 'Sikilizeni ! Écoutez, je ne comprends pas', B2),
      ('sw-k3b-3', 'Swali na jibu: questions and answers', 'Swali na jibu : questions et réponses', B3),
      ('sw-k3b-4', 'Vitu vya shule: school things', "Vitu vya shule : les affaires d'école", B4),
      ('sw-k3b-5', 'Revision: the classroom chest', 'Révision : le coffre de la classe', B5),
      ('sw-k3b-6', 'Darasani: a day in class', 'Darasani : une journée en classe', B6),
      ('sw-k3b-7', 'Mtihani wa darasa: the classroom test', "Mtihani wa darasa : l'épreuve de la classe", B7)]

# ══ Section 3: numbers 11-20 and age ═══════════════════════════════════════════════════════════════════════════
A = 'sw-k3c1-'
C1 = topic(A, [
    ('Nane', 'Eight', 'Huit', None, None),
    ('Tisa', 'Nine', 'Neuf', None, None),
    ('Kumi na moja', 'Eleven', 'Onze', '"Kumi na moja" = ten and one: eleven.', "« Kumi na moja » = dix et un : onze."),
    ('Kumi na mbili', 'Twelve', 'Douze', None, None),
    ('Kumi na tatu', 'Thirteen', 'Treize', None, None),
    ('Kumi na tano', 'Fifteen', 'Quinze', None, None),
], [
    (1, m(None, 'How do you make 11 in Swahili?', 'Comment dit-on 11 en swahili ?', 'Ten and one', ['Ten and one', 'Two ones', 'Twelve minus one', 'It has its own word'],
          ['Dix et un', 'Deux uns', 'Douze moins un', 'Il a son propre mot'], ex='11 = kumi na moja (ten and one), 12 = kumi na mbili ... up to 19.',
          exf="11 = kumi na moja (dix et un), 12 = kumi na mbili ... jusqu'à 19.")),
    (5, count(None, 'Nipe ndizi nane.', 8, 'woman', 'plantain', '"Nane" = eight.', "« Nane » = huit.")),
    (9, count(None, 'Pilipili tisa, tafadhali.', 9, 'elder', 'pepper', '"Tisa" = nine.', "« Tisa » = neuf.")),
    (13, m(None, 'Mama Rehema: "Ndizi kumi na mbili." How many?', 'Mama Rehema : « Ndizi kumi na mbili. » Combien ?', '12', ['12', '2', '10', '20'], ['12', '2', '10', '20'])),
    (17, m(None, 'Which number is "kumi na tano"?', 'Quel nombre est « kumi na tano » ?', '15', ['15', '5', '50', '14'], ['15', '5', '50', '14'])),
])

A = 'sw-k3c2-'
C2 = topic(A, [
    ('Kumi na sita', 'Sixteen', 'Seize', None, None),
    ('Kumi na saba', 'Seventeen', 'Dix-sept', None, None),
    ('Kumi na nane', 'Eighteen', 'Dix-huit', None, None),
    ('Kumi na tisa', 'Nineteen', 'Dix-neuf', None, None),
    ('Ishirini', 'Twenty', 'Vingt', '"Ishirini" = twenty (from Arabic, like thelathini 30, arobaini 40).', "« Ishirini » = vingt (de l'arabe, comme thelathini 30, arobaini 40)."),
    ('Shilingi', 'Shilling', 'Shilling', '"Shilingi" = shilling: the money of Kenya and Tanzania.', "« Shilingi » = shilling : la monnaie du Kenya et de la Tanzanie."),
], [
    (1, m(None, 'Juma counts: kumi na sita, kumi na saba, ... What comes next?', 'Juma compte : kumi na sita, kumi na saba, ... Quel nombre vient ensuite ?', 'Kumi na nane',
          ['Kumi na nane', 'Kumi na tatu', 'Ishirini', 'Kumi'])),
    (5, m(None, 'Which number is "ishirini"?', 'Quel nombre est « ishirini » ?', '20', ['20', '12', '2', '200'], ['20', '12', '2', '200'])),
    (9, m(None, 'The corn costs "shilingi kumi na tano". How much?', 'Le maïs coûte « shilingi kumi na tano ». Combien ?', '15 shillings',
          ['15 shillings', '50 shillings', '5 shillings', '10 shillings'], ['15 shillings', '50 shillings', '5 shillings', '10 shillings'], talk=talk('woman', 'Shilingi kumi na tano!'))),
    (13, m(None, 'Ten plus nine. Say it in Swahili.', 'Dix plus neuf. Dis-le en swahili.', 'Kumi na tisa', ['Kumi na tisa', 'Kumi na nne', 'Tisa', 'Ishirini'])),
    (17, count(None, 'Lete sahani kumi.', 10, 'woman', 'plate', 'Ten plates: a big family!', "Dix assiettes : une grande famille !", scene='kitchen')),
])

A = 'sw-k3c3-'
C3 = topic(A, [
    ('Umri', 'Age', 'Âge', None, None),
    ('Miaka', 'Years', 'Ans, années', '"Mwaka" = year; many: "miaka".', "« Mwaka » = année ; plusieurs : « miaka »."),
    ('Una miaka mingapi?', 'How old are you?', 'Quel âge as-tu ?', '"Una" = you have, "miaka mingapi" = how many years.', "« Una » = tu as, « miaka mingapi » = combien d'années."),
    ('Nina miaka kumi', 'I am ten years old', "J'ai dix ans", '"Nina" = I have: you HAVE years in Swahili, like in French.', "« Nina » = j'ai : on A des années, comme en français."),
    ('Mkubwa', 'Older, big', 'Plus âgé, grand', None, None),
    ('Mdogo', 'Younger, small', 'Plus jeune, petit', None, None),
], [
    (1, m(None, 'Zawadi asks you something. What does she want to know?', 'Zawadi te demande quelque chose. Que veut-elle savoir ?', 'Your age',
          ['Your age', 'Your name', 'Your town', 'Your school'], ['Ton âge', 'Ton prénom', 'Ta ville', 'Ton école'], talk=talk('woman', 'Una miaka mingapi?', False))),
    (9, m(None, 'Juma: "Nina miaka kumi na mbili." How old is he?', 'Juma : « Nina miaka kumi na mbili. » Quel âge a-t-il ?', '12', ['12', '10', '2', '20'], ['12', '10', '2', '20'],
          talk=talk('ugo', 'Nina miaka kumi na mbili.'))),
    (13, m(None, '"Juma ni mkubwa kuliko Zawadi." Who is older?', '« Juma ni mkubwa kuliko Zawadi. » Qui est le plus âgé ?', 'Juma',
           ['Juma', 'Zawadi', 'Both the same', 'Nobody'], ['Juma', 'Zawadi', 'Le même âge', 'Personne'], ex='"Kuliko" = than: older than.', exf="« Kuliko » = que : plus âgé que.")),
    (17, m(None, 'Hamisi is 8 and his sister is 6. Which word fits her?', 'Hamisi a 8 ans et sa soeur 6. Quel mot lui convient ?', 'Mdogo', ['Mdogo', 'Mkubwa', 'Mzee', 'Mwalimu'])),
])

A = 'sw-k3c4-'
C4 = topic(A, [
    ('Siku ya kuzaliwa', 'Birthday', 'Anniversaire', '"Siku ya kuzaliwa" = the day of being born.', "« Siku ya kuzaliwa » = le jour de la naissance."),
    ('Heri ya siku ya kuzaliwa', 'Happy birthday', 'Joyeux anniversaire', None, None),
    ('Keki', 'Cake', 'Gâteau', None, None),
    ('Zawadi', 'Gift', 'Cadeau', '"Zawadi" = gift: also Zawadi\'s name!', "« Zawadi » = cadeau : c'est aussi le prénom de Zawadi !"),
    ('Sherehe', 'Party, celebration', 'Fête', None, None),
    ('Mwezi', 'Month, moon', 'Mois, lune', None, None),
], [
    (1, m(None, "It is Juma's birthday. What do you say?", "C'est l'anniversaire de Juma. Que dis-tu ?", 'Heri ya siku ya kuzaliwa!',
          ['Heri ya siku ya kuzaliwa!', 'Lala salama!', 'Pole sana!', 'Kwa heri!'], talk=talk('ugo', 'Leo ni siku yangu ya kuzaliwa!', True, 'Asante!'))),
    (9, act(None, 'Lete maji kwa wageni.', 'water', 'woman', ['kola', 'sit', 'come'], 'Guests are coming to the party: bring water.', "Des invités viennent à la fête : apporte de l'eau.")),
    (13, m(None, '"Sherehe ni kesho." When is the party?', '« Sherehe ni kesho. » Quand est la fête ?', 'Tomorrow', ['Tomorrow', 'Today', 'Yesterday', 'Next year'],
           ['Demain', "Aujourd'hui", 'Hier', "L'an prochain"])),
    (17, act(None, 'Cheza! Ni sherehe!', 'dance', 'obinna', ['sit', 'left', 'right'], 'A party: dance!', "Une fête : danse !")),
])

C5 = revision('sw-k3c5-', [C1, C2, C3, C4])

C6 = day('sw-k3c6-', [
    (1, m(None, "Juma's birthday at school. Mwalimu asks how old he is. He answers:", "L'anniversaire de Juma à l'école. Mwalimu demande son âge. Il répond :",
          'Nina miaka kumi na tatu', ['Nina miaka kumi na tatu', 'Jina langu ni Juma', 'Sijui', 'Kwa heri'])),
    (4, school(None, 'Simameni! Tumwimbie Juma.', 'stand', '"Tumwimbie Juma" = let us sing for Juma. Stand up!', "« Tumwimbie Juma » = chantons pour Juma. Debout !")),
    (7, m(None, 'The class sings. What do they sing?', 'La classe chante. Que chante-t-elle ?', 'Heri ya siku ya kuzaliwa', ['Heri ya siku ya kuzaliwa', 'Usiku mwema', 'Shikamoo', 'Haba na haba'])),
    (10, count(None, 'Nipe ndizi nane kwa sherehe.', 8, 'woman', 'plantain', 'Eight plantains for the party.', "Huit plantains pour la fête.")),
    (13, m(None, 'Twelve children come to the party. Say twelve.', 'Douze enfants viennent à la fête. Dis douze.', 'Kumi na mbili', ['Kumi na mbili', 'Ishirini', 'Mbili', 'Kumi'])),
    (16, count(None, 'Lete sahani kumi.', 10, 'woman', 'plate', 'Ten plates for the party.', "Dix assiettes pour la fête.", scene='kitchen')),
    (19, act(None, 'Cheza ngoma! Ni sherehe!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Dance at the party!', "Danse à la fête !")),
], [C1, C2, C3, C4])

C7 = boss('sw-k3c7-',
          m(None, 'The numbers test. Mama Rehema: "Shilingi ishirini." How much?', "L'épreuve des nombres. Mama Rehema : « Shilingi ishirini. » Combien ?", '20 shillings',
            ['20 shillings', '12 shillings', '2 shillings', '200 shillings'], ['20 shillings', '12 shillings', '2 shillings', '200 shillings'], talk=talk('woman', 'Shilingi ishirini.', False)),
          m(None, 'Mwalimu: "Unajua hesabu!" What do you know?', 'Mwalimu : « Unajua hesabu ! » Que sais-tu ?', 'Numbers, counting', ['Numbers, counting', 'Songs', 'Cooking', 'The way home'],
            ['Les nombres, compter', 'Des chansons', 'Cuisiner', 'Le chemin de la maison']),
          [C1, C2, C3, C4], C6)

S3 = [('sw-k3c-1', 'Kumi na moja: numbers 8-15', 'Kumi na moja : les nombres 8-15', C1),
      ('sw-k3c-2', 'Hadi ishirini: up to twenty', "Hadi ishirini : jusqu'à vingt", C2),
      ('sw-k3c-3', 'Una miaka mingapi? Your age', 'Una miaka mingapi ? Ton âge', C3),
      ('sw-k3c-4', 'Siku ya kuzaliwa: birthdays', 'Siku ya kuzaliwa : les anniversaires', C4),
      ('sw-k3c-5', 'Revision: the numbers chest', 'Révision : le coffre des nombres', C5),
      ('sw-k3c-6', "Sherehe ya Juma: Juma's birthday", "Sherehe ya Juma : l'anniversaire de Juma", C6),
      ('sw-k3c-7', 'Mtihani wa hesabu: the numbers test', "Mtihani wa hesabu : l'épreuve des nombres", C7)]

if __name__ == '__main__':
    sk.write(START, END, 3, {1: S1, 2: S2, 3: S3})
