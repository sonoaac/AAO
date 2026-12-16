"""Twi stage 3, Sukuu ne aduane dwa (school and Ama's food stall): 3 sections x 7 lessons (12/14, notes/twi-plan.md).
  1 School, food and counting (classroom acts with the teacher, Ama's food stall, Maame's kitchen, counting 1-10 with things)
  2 In the classroom (kenkan / kyerɛw, montie / monyɛ dinn, mennim / mente aseɛ, school things, asking + answering)
  3 Numbers 11-20 and age (du + the unit: dubaako ..., aduonu, Wadi mfeɛ sɛn?, Awoda pa!)
Scenes (Asante renders, art/blender/twi_scene.py): school, food, kitchen. Run AFTER twi_stage2.py:
  python art/lessons/twi_stage3.py      (sources: art/TWI_RESEARCH.md; every line needs native review)
Twi numbers come AFTER the thing and do not change it: brɔdeɛ mmienu (two plantains), prɛte enum (five plates)."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('tk', Path(__file__).resolve().parent / 'twi_kit.py')
tk = importlib.util.module_from_spec(spec); spec.loader.exec_module(tk)
m, ty, talk, act, WHO = tk.m, tk.ty, tk.talk, tk.act, tk.WHO
topic, day, revision, boss = tk.topic, tk.day, tk.revision, tk.boss
START, END = '  // >>> stage-3 (art/lessons/twi_stage3.py)', '  // <<< stage-3'

# ── scene helpers (labels must match SCHOOL_ACTIONS / FOOD_ACTIONS / KITCHEN_ACTIONS, same as zulu_stage3.py) ─────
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


# ══ Section 1: school, food and counting ═══════════════════════════════════════════════════════════════════════
A = 'tw-k3a1-'
A1 = topic(A, [
    ('Okyerɛkyerɛfoɔ', 'Teacher', 'Enseignant(e)', '"Okyerɛkyerɛfoɔ" = teacher: from kyerɛ = teach, show.', "« Okyerɛkyerɛfoɔ » = enseignant : de kyerɛ = enseigner."),
    ('Sukuuni', 'Student', 'Élève', None, None),
    ('Kotokuo', 'Bag', 'Sac', None, None),
    ('Bɔɔd', 'Board', 'Tableau', None, None),
    ('Nwoma', 'Book', 'Livre', None, None),
    ('Hyire', 'Chalk', 'Craie', '"Hyire" = white clay, chalk.', "« Hyire » = argile blanche, craie."),
    ('Adesuadan', 'Classroom', 'Salle de classe', '"Adesua" = learning, "dan" = room.', "« Adesua » = apprentissage, « dan » = salle."),
], [
    (1, school(None, 'Mo nsɔre!', 'stand', 'Class starts: "Mo nsɔre!" = stand up (all of you). Tap yourself.',
               "La classe commence : « Mo nsɔre ! » = levez-vous. Touche-toi.")),
    (3, m(None, 'The class greets the teacher in the morning. What do they say?', "La classe salue l'enseignant le matin. Que dit-elle ?",
          'Maakye, Owura', ['Maakye, Owura', 'Da yie', 'Nante yie', 'Daabi'],
          ex='"Owura" = sir (a man teacher), "Awuraa" = madam. The class says it together.',
          exf="« Owura » = monsieur (un enseignant), « Awuraa » = madame. Toute la classe le dit.")),
    (5, school(None, 'Montena ase.', 'sit', '"Montena ase" = sit down (all of you). Tap your bench.', "« Montena ase » = asseyez-vous. Touche ton banc.", seated=False)),
    (8, school(None, 'Fa wo kotokuo.', 'bag', '"Fa" = take, "wo kotokuo" = your bag.', "« Fa » = prends, « wo kotokuo » = ton sac.")),
    (11, school(None, 'Kyerɛ bɔɔd no.', 'point', '"Kyerɛ" = point at, show.', "« Kyerɛ » = montre.")),
    (14, school(None, 'Popa bɔɔd no.', 'erase', '"Popa" = wipe. Fetch the duster from the table.', "« Popa » = efface. Va chercher la brosse.")),
    (17, school(None, 'Kyerɛw wo din wɔ bɔɔd no so.', 'write', '"Kyerɛw" = write, "wo din" = your name, "wɔ bɔɔd no so" = on the board.',
                "« Kyerɛw » = écris, « wo din » = ton nom, « wɔ bɔɔd no so » = au tableau.", board='clean')),
    (20, school(None, 'Bue wo nwoma.', 'book', '"Bue" = open (like the door at home).', "« Bue » = ouvre (comme la porte à la maison).")),
])

A = 'tw-k3a2-'
A2 = topic(A, [
    ('Aburoo', 'Corn, maize', 'Maïs', '"Aburoo" = maize: roasted corn with coconut is a street snack.', "« Aburoo » = maïs : grillé avec de la noix de coco, c'est un en-cas."),
    ('Mako', 'Pepper', 'Piment', None, None),
    ('Brɔdeɛ', 'Plantain', 'Banane plantain', None, None),
    ('Sika', 'Money', 'Argent', '"Sika" = money, and gold.', "« Sika » = argent, et or."),
    ('Aduane', 'Food', 'Nourriture', None, None),
    ('Ɛyɛ sɛn?', 'How much is it?', 'Combien ça coûte ?', None, None),
    ('Dwa', 'Market, stall', 'Marché, étal', None, None),
], [
    (1, sell(None, 'Mepa wo kyɛw, ma me aburoo.', 'corn', 'woman', ['pepper', 'yam', 'plantain'],
             '"Ma me aburoo" = give me corn.', "« Ma me aburoo » = donne-moi du maïs.")),
    (4, sell(None, 'Ma me mako.', 'pepper', 'ugo', ['corn', 'yam', 'money'], '"Mako" = pepper.', "« Mako » = piment.")),
    (7, sell(None, 'Mepɛ brɔdeɛ, mepa wo kyɛw.', 'plantain', 'elder', ['corn', 'pepper', 'yam'],
             '"Mepɛ" = I want, "brɔdeɛ" = plantain.', "« Mepɛ » = je veux, « brɔdeɛ » = plantain.")),
    (10, sell(None, 'Gye sika no.', 'money', 'woman', ['corn', 'plantain', 'yam'], '"Gye sika no" = take the money.', "« Gye sika no » = prends l'argent.")),
    (13, sell(None, 'Ma me bayerɛ, me ba.', 'yam', 'elder', ['pepper', 'plantain', 'money'], '"Bayerɛ" = yam (the big root on the stall).', "« Bayerɛ » = igname.")),
    (16, m(None, 'A customer asks "Ɛyɛ sɛn?" What does she want to know?', 'Une cliente demande « Ɛyɛ sɛn ? » Que veut-elle savoir ?', 'The price',
           ['The price', 'Your name', 'The time', 'The way home'], ['Le prix', 'Ton nom', "L'heure", 'Le chemin de la maison'],
           ex='"Ɛyɛ sɛn?" = how much is it? The answer is in cedis: "Sidi enum" = five cedis.', exf="« Ɛyɛ sɛn ? » = combien ? On répond en cédis : « Sidi enum » = cinq cédis.",
           talk=talk('woman', 'Ɛyɛ sɛn?', False, 'Sidi enum!'))),
    (19, sell(None, 'Medaase! Gye sika no.', 'money', 'ugo', ['corn', 'pepper', 'yam'], 'Last customer: take the money. Well done at the stall!',
              "Dernier client : prends l'argent. Bravo à l'étal !")),
])

A = 'tw-k3a3-'
A3 = topic(A, [
    ('Nnyina', 'Firewood', 'Bois de chauffe', None, None),
    ('Nkyene', 'Salt', 'Sel', None, None),
    ('Prɛte', 'Plate', 'Assiette', None, None),
    ('Gyaade', 'Kitchen', 'Cuisine', '"Gya" = fire, "gyaade" = the fire place, kitchen.', "« Gya » = feu, « gyaade » = la cuisine."),
    ('Gya', 'Fire', 'Feu', None, None),
    ('Aduane no ahyɛ', 'The food is ready', 'Le repas est prêt', None, None),
    ('Bra bɛdidi', 'Come and eat', 'Viens manger', '"Bra bɛdidi" = come and eat: the call to every meal.', "« Bra bɛdidi » = viens manger : l'appel à chaque repas."),
], [
    (1, cook(None, 'Fa nnyina bra.', 'wood', 'woman', ['salt', 'water', 'plate'], '"Nnyina" = firewood, for the fire.', "« Nnyina » = bois de chauffe, pour le feu.")),
    (4, cook(None, 'Fa nkyene bra.', 'salt', 'woman', ['pepper', 'wood', 'food'], '"Nkyene" = salt.', "« Nkyene » = sel.")),
    (7, cook(None, 'Fa mako bra.', 'pepper', 'woman', ['salt', 'water', 'stand'], '"Mako" = pepper: for the soup.', "« Mako » = piment : pour la soupe.")),
    (10, cook(None, 'Fa nsuo bra.', 'water', 'ugo', ['wood', 'plate', 'sit'], '"Nsuo" = water.', "« Nsuo » = eau.")),
    (13, cook(None, 'Fa prɛte no bra.', 'plate', 'woman', ['food', 'salt', 'water'], '"Prɛte" = plate.', "« Prɛte » = assiette.")),
    (16, cook(None, 'Aduane no ahyɛ. Fa bra.', 'food', 'woman', ['plate', 'wood', 'pepper'], '"Aduane no ahyɛ" = the food is ready; "fa bra" = bring it.',
              "« Aduane no ahyɛ » = le repas est prêt ; « fa bra » = apporte-le.")),
    (19, cook(None, 'Bra bɛdidi! Fa, na tena ase.', 'eat', 'woman', ['sit', 'stand', 'water'], '"Bra bɛdidi" = come and eat; "fa, na tena ase" = take it and sit.',
              "« Bra bɛdidi » = viens manger ; « fa, na tena ase » = prends-le et assieds-toi.")),
])

A = 'tw-k3a4-'
A4 = topic(A, [
    ('Nsia', 'Six', 'Six', None, None),
    ('Nson', 'Seven', 'Sept', None, None),
    ('Nwɔtwe', 'Eight', 'Huit', None, None),
    ('Nkron', 'Nine', 'Neuf', None, None),
    ('Du', 'Ten', 'Dix', None, None),
    ('Kan', 'Count', 'Compter', None, None),
], [
    (2, count(None, 'Ma me brɔdeɛ mmienu.', 2, 'woman', 'plantain', 'Brɔdeɛ mmienu = two plantains. The number comes AFTER the thing.',
              "Brɔdeɛ mmienu = deux plantains. Le nombre vient APRÈS la chose.")),
    (5, count(None, 'Brɔdeɛ mmiɛnsa, mepa wo kyɛw.', 3, 'elder', 'plantain', 'Three plantains.', "Trois plantains.")),
    (8, count(None, 'Mepɛ mako ɛnan.', 4, 'ugo', 'pepper', '"Ɛnan" = four.', "« Ɛnan » = quatre.")),
    (11, count(None, 'Fa prɛte enum bra.', 5, 'woman', 'plate', 'Five plates for the family dinner.', "Cinq assiettes pour le dîner.", scene='kitchen')),
    (14, count(None, 'Ma me mako nsia.', 6, 'elder', 'pepper', '"Nsia" = six.', "« Nsia » = six.")),
    (17, count(None, 'Brɔdeɛ nson, me ba!', 7, 'ugo', 'plantain', '"Nson" = seven.', "« Nson » = sept.")),
    (20, count(None, 'Mako du, mepa wo kyɛw.', 10, 'woman', 'pepper', '"Du" = ten. You can count to ten!', "« Du » = dix. Tu sais compter jusqu'à dix !")),
])

A5 = revision('tw-k3a5-', [A1, A2, A3, A4])

A6 = day('tw-k3a6-', [
    (1, school(None, 'Mo nsɔre! Maakye!', 'stand', 'Morning at school: stand up for the teacher.', "Le matin à l'école : lève-toi pour l'enseignant.")),
    (4, school(None, 'Bue wo nwoma.', 'book', 'Open your book.', "Ouvre ton livre.")),
    (7, sell(None, 'Ma me aburoo.', 'corn', 'ugo', ['pepper', 'yam', 'plantain'], 'After school, at Ama\'s stall.', "Après l'école, à l'étal d'Ama.")),
    (10, sell(None, 'Gye sika no.', 'money', 'ugo', ['corn', 'pepper', 'yam'], 'Take the money.', "Prends l'argent.")),
    (12, count(None, 'Ma me brɔdeɛ mmiɛnsa.', 3, 'elder', 'plantain', 'Three plantains.', "Trois plantains.")),
    (15, cook(None, 'Fa nnyina bra.', 'wood', 'woman', ['salt', 'water', 'plate'], 'Home: Maame needs firewood.', "À la maison : Maame a besoin de bois.")),
    (17, count(None, 'Yɛyɛ baanan. Fa prɛte ɛnan bra.', 4, 'woman', 'plate', '"Yɛyɛ baanan" = we are four.', "« Yɛyɛ baanan » = nous sommes quatre.", scene='kitchen')),
    (20, cook(None, 'Bra bɛdidi! Fa, na tena ase.', 'eat', 'woman', ['sit', 'stand', 'water'], 'Dinner: come and eat!', "Le dîner : viens manger !")),
], [A1, A2, A3, A4])

A7 = boss('tw-k3a7-',
          m(None, 'The school test. The teacher: "Kan fi baako kɔsi du." What must you do?', "L'épreuve de l'école. L'enseignant : « Kan fi baako kɔsi du. » Que dois-tu faire ?",
            'Count from one to ten', ['Count from one to ten', 'Write your name', 'Go home', 'Sit down'],
            ['Compter de un à dix', 'Écrire ton nom', 'Rentrer', "T'asseoir"],
            ex='"Kan" = count, "fi ... kɔsi" = from ... to.', exf="« Kan » = compte, « fi ... kɔsi » = de ... à.",
            talk=talk('elder', 'Kan fi baako kɔsi du.', False, 'Ɛyɛ!')),
          m(None, 'The teacher: "Woyɛ sukuuni pa!" What are you?', "L'enseignant : « Woyɛ sukuuni pa ! » Que es-tu ?", 'A good student',
            ['A good student', 'A late student', 'A teacher', 'A trader'], ['Un bon élève', 'Un élève en retard', 'Un enseignant', 'Un commerçant'],
            ex='"Sukuuni pa" = a good student: your title for this stage!', exf="« Sukuuni pa » = un bon élève : ton titre !",
            talk=talk('elder', 'Woyɛ sukuuni pa!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('tw-k3a-1', 'Sukuu: at school', "Sukuu : à l'école", A1),
      ('tw-k3a-2', "Ama's food stall", "L'étal d'Ama", A2),
      ('tw-k3a-3', "Gyaade: in Maame's kitchen", 'Gyaade : dans la cuisine de Maame', A3),
      ('tw-k3a-4', 'Kan: counting to ten', "Kan : compter jusqu'à dix", A4),
      ('tw-k3a-5', 'Revision: the school chest', "Révision : le coffre de l'école", A5),
      ('tw-k3a-6', 'School, stall and home: a full day', "L'école, l'étal et la maison : une journée", A6),
      ('tw-k3a-7', 'The school test', "L'épreuve de l'école", A7)]

# ══ Section 2: in the classroom ═══════════════════════════════════════════════════════════════════════════════
A = 'tw-k3b1-'
B1 = topic(A, [
    ('Kenkan', 'Read', 'Lire', None, None),
    ('Kyerɛw', 'Write', 'Écrire', None, None),
    ('Sua', 'Learn, study', 'Apprendre', None, None),
    ('Krataa', 'Paper, letter', 'Papier, lettre', None, None),
    ('Pɛnsɛl', 'Pencil', 'Crayon', None, None),
    ('Adesua', 'Lesson, learning', 'Leçon, apprentissage', None, None),
], [
    (1, m(None, 'The teacher says "Kenkan nwoma no." What must you do?', "L'enseignant dit « Kenkan nwoma no. » Que dois-tu faire ?", 'Read the book',
          ['Read the book', 'Close the book', 'Write a letter', 'Go home'], ['Lire le livre', 'Fermer le livre', 'Écrire une lettre', 'Rentrer'])),
    (4, school(None, 'Bue wo nwoma, na kenkan.', 'book', 'Open your book and read.', "Ouvre ton livre et lis.")),
    (8, school(None, 'Kyerɛw wo din.', 'write', '"Kyerɛw wo din" = write your name.', "« Kyerɛw wo din » = écris ton nom.", board='clean')),
    (12, m(None, 'Ama: "Mesua Twi." What is she doing?', 'Ama : « Mesua Twi. » Que fait-elle ?', 'Learning Twi',
           ['Learning Twi', 'Cooking', 'Selling corn', 'Sleeping'], ['Elle apprend le twi', 'Elle cuisine', 'Elle vend du maïs', 'Elle dort'],
           talk=talk('woman', 'Mesua Twi!', True))),
    (16, m(None, 'You need something to write with. What do you ask for?', "Il te faut de quoi écrire. Que demandes-tu ?", 'Pɛnsɛl', ['Pɛnsɛl', 'Bɔɔl', 'Brɔdeɛ', 'Nnyina'])),
])

A = 'tw-k3b2-'
B2 = topic(A, [
    ('Montie', 'Listen (all of you)', 'Écoutez', '"Mon-" = all of you: Montie = listen, everyone.', "« Mon- » = vous tous : Montie = écoutez."),
    ('Monyɛ dinn', 'Be quiet (all of you)', 'Taisez-vous', None, None),
    ('Mo nsɔre', 'Stand up (all of you)', 'Levez-vous', None, None),
    ('Montena ase', 'Sit down (all of you)', 'Asseyez-vous', None, None),
    ('Mo ne adwuma', 'Well done, all', 'Bravo à tous', '"Mo ne adwuma" = (you all) with the work: well done.', "« Mo ne adwuma » = bravo (pour le travail)."),
    ('Ayekoo', 'Well done', 'Bravo', '"Ayekoo!" = well done! The answer: "Yaa yɛ!"', "« Ayekoo ! » = bravo ! La réponse : « Yaa yɛ ! »"),
], [
    (1, m(None, 'The class is noisy. The teacher says "Monyɛ dinn!" What does he want?', "La classe est bruyante. L'enseignant dit « Monyɛ dinn ! » Que veut-il ?", 'Silence',
          ['Silence', 'Food', 'Music', 'A story'], ['Le silence', 'À manger', 'De la musique', 'Une histoire'])),
    (5, school(None, 'Mo nsɔre!', 'stand', 'Stand up, everyone.', "Levez-vous, tout le monde.")),
    (9, school(None, 'Montena ase.', 'sit', 'Sit down, everyone.', "Asseyez-vous, tout le monde.", seated=False)),
    (13, m(None, 'You answer well. The teacher says "Ayekoo!" What do you answer?', "Tu réponds bien. L'enseignant dit « Ayekoo ! » Que réponds-tu ?", 'Yaa yɛ',
           ['Yaa yɛ', 'Ayekoo', 'Daabi', 'Kafra'], talk=talk('elder', 'Ayekoo!', True, 'Yaa yɛ!'))),
    (17, school(None, 'Montie! Kyerɛ bɔɔd no.', 'point', 'Listen, and point at the board.', "Écoutez, et montre le tableau.")),
])

A = 'tw-k3b3-'
B3 = topic(A, [
    ('Mennim', "I don't know", 'Je ne sais pas', '"Menim" = I know, "mennim" = I do not know.', "« Menim » = je sais, « mennim » = je ne sais pas."),
    ('Menim', 'I know', 'Je sais', None, None),
    ('Mente aseɛ', 'I do not understand', 'Je ne comprends pas', None, None),
    ('Mebisa asɛm', 'I have a question', "J'ai une question", '"Mebisa asɛm" = I ask a thing.', "« Mebisa asɛm » = je pose une question."),
    ('Ka bio', 'Say it again', 'Répète', None, None),
    ('Brɛoo', 'Slowly', 'Doucement', None, None),
], [
    (2, m(None, 'The teacher asks a hard question. You have no idea. What do you say?', "L'enseignant pose une question difficile. Tu n'en sais rien. Que dis-tu ?", 'Mennim',
          ['Mennim', 'Menim', 'Ayekoo', 'Medaase'])),
    (6, m(None, 'You put up your hand to ask something. What do you say?', 'Tu lèves la main pour demander quelque chose. Que dis-tu ?', 'Owura, mebisa asɛm',
          ['Owura, mebisa asɛm', 'Owura, da yie', 'Owura, nante yie', 'Owura, gye'])),
    (10, m(None, 'The teacher speaks too fast. What do you say?', "L'enseignant parle trop vite. Que dis-tu ?", 'Mepa wo kyɛw, ka bio brɛoo',
           ['Mepa wo kyɛw, ka bio brɛoo', 'Mennim', 'Ayekoo', 'Monyɛ dinn'])),
    (14, ty(None, 'Tell the teacher you do not understand.', "Dis à l'enseignant que tu ne comprends pas.", 'Mente aseɛ')),
    (18, m(None, 'Now you know the answer. What do you say?', 'Maintenant tu connais la réponse. Que dis-tu ?', 'Menim', ['Menim', 'Mennim', 'Mente aseɛ', 'Ka bio'])),
])

A = 'tw-k3b4-'
B4 = topic(A, [
    ('Wowɔ pɛnsɛl?', 'Do you have a pencil?', 'As-tu un crayon ?', '"Wowɔ" = you have.', "« Wowɔ » = tu as."),
    ('Mewɔ', 'I have', "J'ai", None, None),
    ('Menni', "I don't have", "Je n'ai pas", None, None),
    ('Bosea me', 'Lend me', 'Prête-moi', None, None),
    ('Ɛpono', 'Table, desk', 'Table, bureau', None, None),
    ('Ahomegyeɛ', 'Break time', 'La récréation', None, None),
], [
    (1, m(None, 'Kwabena: "Wowɔ pɛnsɛl?" What does he ask?', 'Kwabena : « Wowɔ pɛnsɛl ? » Que demande-t-il ?', 'Do you have a pencil?',
          ['Do you have a pencil?', 'Is this your book?', 'Where is the school?', 'Are you hungry?'],
          ['As-tu un crayon ?', "C'est ton livre ?", "Où est l'école ?", 'As-tu faim ?'], talk=talk('ugo', 'Wowɔ pɛnsɛl?', False, 'Aane, mewɔ!'))),
    (5, m(None, 'You have no pencil. What do you answer?', "Tu n'as pas de crayon. Que réponds-tu ?", 'Daabi, menni',
          ['Daabi, menni', 'Aane, mewɔ', 'Menim', 'Ayekoo'])),
    (9, m(None, 'Ama: "Bosea me wo pɛnsɛl." What does she want?', "Ama : « Bosea me wo pɛnsɛl. » Que veut-elle ?", 'To borrow your pencil',
          ['To borrow your pencil', 'To buy your book', 'To sit at your desk', 'To go home'],
          ['Emprunter ton crayon', 'Acheter ton livre', "S'asseoir à ton bureau", 'Rentrer'])),
    (13, school(None, 'Fa wo kotokuo, ahomegyeɛ aduru.', 'bag', '"Ahomegyeɛ aduru" = break time has come.', "« Ahomegyeɛ aduru » = c'est la récréation.")),
    (17, school(None, 'Popa bɔɔd no, mepa wo kyɛw.', 'erase', 'Wipe the board, please.', "Efface le tableau, s'il te plaît.")),
])

B5 = revision('tw-k3b5-', [B1, B2, B3, B4])

B6 = day('tw-k3b6-', [
    (1, school(None, 'Montie! Mo nsɔre!', 'stand', 'Listen: stand up!', "Écoutez : levez-vous !")),
    (4, school(None, 'Montena ase, na bue mo nwoma.', 'book', 'Sit and open your books.', "Asseyez-vous et ouvrez vos livres.")),
    (7, m(None, 'Ama has no pencil. What does she ask you?', "Ama n'a pas de crayon. Que te demande-t-elle ?", 'Bosea me wo pɛnsɛl',
          ['Bosea me wo pɛnsɛl', 'Monyɛ dinn', 'Ayekoo', 'Mennim'])),
    (10, school(None, 'Kyerɛw wo din wɔ bɔɔd no so.', 'write', 'Write your name on the board.', "Écris ton nom au tableau.", board='clean')),
    (13, m(None, 'The teacher: "Ayekoo!" You answer:', "L'enseignant : « Ayekoo ! » Tu réponds :", 'Yaa yɛ', ['Yaa yɛ', 'Ayekoo', 'Kafra', 'Daabi'])),
    (16, school(None, 'Ahomegyeɛ! Fa wo kotokuo.', 'bag', 'Break time: take your bag.', "La récré : prends ton sac.")),
], [B1, B2, B3, B4])

B7 = boss('tw-k3b7-',
          m(None, 'The classroom test. The teacher asks a word you do not know. Best answer?', "L'épreuve de la classe. L'enseignant demande un mot que tu ne connais pas. Meilleure réponse ?",
            'Mennim, mepa wo kyɛw ka bio', ['Mennim, mepa wo kyɛw ka bio', 'Ayekoo', 'Monyɛ dinn', 'Nante yie'], talk=talk('elder', 'Ɛdeɛn ne "dua"?', False)),
          m(None, 'The teacher smiles: "Wosua adeɛ yie!" What does he say?', "L'enseignant sourit : « Wosua adeɛ yie ! » Que dit-il ?", 'You learn well!',
            ['You learn well!', 'You are late!', 'Go home!', 'Be quiet!'], ['Tu apprends bien !', 'Tu es en retard !', 'Rentre !', 'Tais-toi !'],
            talk=talk('elder', 'Wosua adeɛ yie!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('tw-k3b-1', 'Kenkan, kyerɛw: read and write', 'Kenkan, kyerɛw : lire et écrire', B1),
      ('tw-k3b-2', 'Montie! Monyɛ dinn! Class commands', 'Montie ! Monyɛ dinn ! Les ordres de la classe', B2),
      ('tw-k3b-3', 'Mennim: when you do not know', 'Mennim : quand tu ne sais pas', B3),
      ('tw-k3b-4', 'Wowɔ pɛnsɛl? School things', 'Wowɔ pɛnsɛl ? Les affaires d\'école', B4),
      ('tw-k3b-5', 'Revision: the classroom chest', 'Révision : le coffre de la classe', B5),
      ('tw-k3b-6', 'A school day', "Une journée d'école", B6),
      ('tw-k3b-7', 'The classroom test', "L'épreuve de la classe", B7)]

# ══ Section 3: numbers 11-20 and age ══════════════════════════════════════════════════════════════════════════
A = 'tw-k3c1-'
C1 = topic(A, [
    ('Dubaako', 'Eleven', 'Onze', '"Du-baako" = ten-one: eleven.', "« Du-baako » = dix-un : onze."),
    ('Dummienu', 'Twelve', 'Douze', None, None),
    ('Dummiɛnsa', 'Thirteen', 'Treize', None, None),
    ('Dunan', 'Fourteen', 'Quatorze', None, None),
    ('Dunum', 'Fifteen', 'Quinze', None, None),
    ('Nwɔtwe', 'Eight', 'Huit', None, None),
], [
    (1, m(None, 'How is "eleven" made in Twi?', 'Comment se forme « onze » en twi ?', 'Ten + one: dubaako',
          ['Ten + one: dubaako', 'Two fives', 'A new word', 'Twenty minus nine'], ['Dix + un : dubaako', 'Deux cinq', 'Un mot nouveau', 'Vingt moins neuf'])),
    (5, count(None, 'Ma me brɔdeɛ nwɔtwe.', 8, 'woman', 'plantain', '"Nwɔtwe" = eight.', "« Nwɔtwe » = huit.")),
    (9, count(None, 'Mako nkron, mepa wo kyɛw.', 9, 'elder', 'pepper', '"Nkron" = nine.', "« Nkron » = neuf.")),
    (13, m(None, 'What is "dummienu"?', "Que vaut « dummienu » ?", '12', ['12', '2', '20', '11'])),
    (17, count(None, 'Fa prɛte du bra.', 10, 'woman', 'plate', 'Ten plates: a big family!', "Dix assiettes : une grande famille !", scene='kitchen')),
])

A = 'tw-k3c2-'
C2 = topic(A, [
    ('Dunsia', 'Sixteen', 'Seize', None, None),
    ('Dunson', 'Seventeen', 'Dix-sept', None, None),
    ('Dunwɔtwe', 'Eighteen', 'Dix-huit', None, None),
    ('Dunkron', 'Nineteen', 'Dix-neuf', None, None),
    ('Aduonu', 'Twenty', 'Vingt', '"Aduonu" = twenty: a new word, not "two tens".', "« Aduonu » = vingt : un mot nouveau."),
    ('Nyinaa', 'All, everything', 'Tout', None, None),
], [
    (2, m(None, 'Which number is "aduonu"?', 'Quel nombre est « aduonu » ?', '20', ['20', '12', '2', '10'])),
    (6, m(None, 'Count on: dunum, dunsia, ...?', 'Continue : dunum, dunsia, ... ?', 'Dunson', ['Dunson', 'Dunan', 'Aduonu', 'Dubaako'])),
    (10, m(None, 'Ama has 19 oranges. How does she say 19?', 'Ama a 19 oranges. Comment dit-elle 19 ?', 'Dunkron', ['Dunkron', 'Dunwɔtwe', 'Nkron', 'Aduonu'])),
    (14, ty(None, 'Type "twenty" in Twi.', 'Écris « vingt » en twi.', 'Aduonu')),
    (18, m(None, '"Yɛn nyinaa yɛ aduonu." How many are you?', '« Yɛn nyinaa yɛ aduonu. » Combien êtes-vous ?', '20', ['20', '12', '10', '2'],
           ex='"Yɛn nyinaa" = all of us.', exf="« Yɛn nyinaa » = nous tous.")),
])

A = 'tw-k3c3-'
C3 = topic(A, [
    ('Wadi mfeɛ sɛn?', 'How old are you?', 'Quel âge as-tu ?', '"Wadi mfeɛ sɛn?" = how many years have you eaten?', "« Wadi mfeɛ sɛn ? » = combien d'années as-tu mangées ?"),
    ('Madi mfeɛ', 'I am ... years old', "J'ai ... ans", '"Madi mfeɛ du" = I am ten (I have eaten ten years).', "« Madi mfeɛ du » = j'ai dix ans."),
    ('Mfeɛ', 'Years', 'Ans', None, None),
    ('Afe', 'Year', 'Année', None, None),
    ('Panin', 'Older, elder', 'Aîné', None, None),
    ('Kumaa', 'Younger, small', 'Cadet, petit', None, None),
], [
    (1, m(None, 'Kwabena: "Wadi mfeɛ sɛn?" What does he ask?', 'Kwabena : « Wadi mfeɛ sɛn ? » Que demande-t-il ?', 'How old are you?',
          ['How old are you?', 'What is your name?', 'Where do you live?', 'How much is it?'],
          ['Quel âge as-tu ?', "Comment tu t'appelles ?", 'Où habites-tu ?', 'Combien ça coûte ?'], talk=talk('ugo', 'Wadi mfeɛ sɛn?', False, 'Madi mfeɛ dummienu!'))),
    (5, m(None, 'Kwabena: "Madi mfeɛ dummienu." How old is he?', 'Kwabena : « Madi mfeɛ dummienu. » Quel âge a-t-il ?', '12', ['12', '2', '20', '11'])),
    (9, ty(None, 'Say you are ten years old.', 'Dis que tu as dix ans.', 'Madi mfeɛ du')),
    (13, m(None, 'Ama is 14, Kwabena 12. Who is "panin"?', 'Ama a 14 ans, Kwabena 12. Qui est « panin » ?', 'Ama', ['Ama', 'Kwabena', 'Both', 'Nobody'],
           ['Ama', 'Kwabena', 'Les deux', 'Personne'], ex='"Panin" = the older one: Ama.', exf="« Panin » = l'aîné : Ama.")),
    (17, m(None, 'Nana: "Madi mfeɛ aduonson." Is he young?', 'Nana : « Madi mfeɛ aduonson. » Est-il jeune ?', 'No, he is 70',
           ['No, he is 70', 'Yes, he is 7', 'Yes, he is 17', 'No, he is 20'], ['Non, il a 70 ans', 'Oui, il a 7 ans', 'Oui, il a 17 ans', 'Non, il a 20 ans'],
           ex='"Aduonson" = seventy.', exf="« Aduonson » = soixante-dix.")),
])

A = 'tw-k3c4-'
C4 = topic(A, [
    ('Awoda', 'Birthday', 'Anniversaire', '"Awo" = birth, "da" = day.', "« Awo » = naissance, « da » = jour."),
    ('Awoda pa', 'Happy birthday', 'Joyeux anniversaire', None, None),
    ('Afe nkɔ mmɛto yɛn', 'Many happy returns', 'Encore beaucoup d\'années', '"May the year come and find us": said at birthdays and festivals.', "« Que l'année revienne nous trouver » : pour les anniversaires et les fêtes."),
    ('Akyɛdeɛ', 'Gift', 'Cadeau', None, None),
    ('Anigyeɛ', 'Joy, fun', 'Joie', None, None),
    ('Ɛnnɛ yɛ me awoda', 'Today is my birthday', "Aujourd'hui c'est mon anniversaire", None, None),
], [
    (1, m(None, 'Ama: "Ɛnnɛ yɛ me awoda!" What do you say?', "Ama : « Ɛnnɛ yɛ me awoda ! » Que dis-tu ?", 'Awoda pa!',
          ['Awoda pa!', 'Da yie!', 'Kafra!', 'Due!'], talk=talk('woman', 'Ɛnnɛ yɛ me awoda!', True, 'Medaase!'))),
    (5, m(None, 'You give Ama a present. What is it called?', 'Tu offres un cadeau à Ama. Comment ça se dit ?', 'Akyɛdeɛ', ['Akyɛdeɛ', 'Anigyeɛ', 'Awoda', 'Afe'])),
    (9, m(None, 'Ama is 13 today. How does she say it?', "Ama a 13 ans aujourd'hui. Comment le dit-elle ?", 'Madi mfeɛ dummiɛnsa',
          ['Madi mfeɛ dummiɛnsa', 'Madi mfeɛ mmiɛnsa', 'Madi mfeɛ aduasa', 'Madi mfeɛ du'])),
    (13, cook(None, 'Fa aduane no bra, ɛyɛ Ama awoda!', 'food', 'woman', ['plate', 'wood', 'pepper'], 'A birthday meal: bring the food.', "Un repas d'anniversaire : apporte le repas.")),
    (17, ty(None, 'Wish Ama a happy birthday.', 'Souhaite un joyeux anniversaire à Ama.', 'Awoda pa')),
])

C5 = revision('tw-k3c5-', [C1, C2, C3, C4])

C6 = day('tw-k3c6-', [
    (1, m(None, "Ama's birthday party. Kwabena asks Ama \"Wadi mfeɛ sɛn?\" She is 13. What does she say?", "La fête d'Ama. Kwabena lui demande « Wadi mfeɛ sɛn ? » Elle a 13 ans. Que dit-elle ?",
          'Madi mfeɛ dummiɛnsa', ['Madi mfeɛ dummiɛnsa', 'Madi mfeɛ dunsia', 'Madi mfeɛ aduonu', 'Mennim'])),
    (5, count(None, 'Fa prɛte du bra.', 10, 'woman', 'plate', 'Ten plates for the party.', "Dix assiettes pour la fête.", scene='kitchen')),
    (9, count(None, 'Ma me brɔdeɛ nwɔtwe.', 8, 'woman', 'plantain', 'Eight plantains for kelewele.', "Huit plantains pour le kelewele.")),
    (13, m(None, 'Everyone sings for Ama. What do they say?', "Tout le monde chante pour Ama. Que disent-ils ?", 'Awoda pa', ['Awoda pa', 'Da yie', 'Nante yie', 'Kafra'])),
    (17, m(None, '20 friends come. How many?', '20 amis viennent. Combien ?', 'Aduonu', ['Aduonu', 'Dummienu', 'Du', 'Dunum'])),
], [C1, C2, C3, C4])

C7 = boss('tw-k3c7-',
          m(None, 'The numbers test. The teacher writes 15. What is it?', "L'épreuve des nombres. L'enseignant écrit 15. Qu'est-ce que c'est ?", 'Dunum',
            ['Dunum', 'Dunan', 'Enum', 'Aduonu'], talk=talk('elder', 'Ɛyɛ ahe?', False)),
          m(None, 'The teacher: "Wonim nkontabuo!" What does he say?', "L'enseignant : « Wonim nkontabuo ! » Que dit-il ?", 'You know numbers!',
            ['You know numbers!', 'You are hungry!', 'Go home!', 'Read the book!'], ['Tu connais les nombres !', 'Tu as faim !', 'Rentre !', 'Lis le livre !'],
            ex='"Nkontabuo" = counting, numbers.', exf="« Nkontabuo » = le calcul, les nombres.", talk=talk('elder', 'Wonim nkontabuo!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('tw-k3c-1', 'Dubaako: numbers 8-15', 'Dubaako : les nombres 8-15', C1),
      ('tw-k3c-2', 'Aduonu: numbers to twenty', "Aduonu : les nombres jusqu'à vingt", C2),
      ('tw-k3c-3', 'Wadi mfeɛ sɛn? How old are you?', 'Wadi mfeɛ sɛn ? Quel âge as-tu ?', C3),
      ('tw-k3c-4', 'Awoda pa! Birthdays', 'Awoda pa ! Les anniversaires', C4),
      ('tw-k3c-5', 'Revision: the numbers chest', 'Révision : le coffre des nombres', C5),
      ('tw-k3c-6', "Ama's birthday", "L'anniversaire d'Ama", C6),
      ('tw-k3c-7', 'The numbers test', "L'épreuve des nombres", C7)]

if __name__ == '__main__':
    tk.write(START, END, 3, {1: S1, 2: S2, 3: S3})
