"""Hausa stage 3, Makaranta da rumfar abinci (school and food stall): 3 sections x 7 lessons (12/13, notes/hausa-plan.md).
  1 School, food and counting (classroom acts, Amina's food stall, the kitchen, counting 1-10 with things)
  2 In the classroom (read / write, Boko + Ajami, listen, "Ban gane ba", school things)
  3 Numbers 11-20 and age (goma sha ... = ten and ..., ashirin, Shekarunka nawa?, birthdays)
Scenes (Hausa renders, art/blender/hausa_scene.py): school, food, kitchen. Run AFTER hausa_stage2.py:
  python art/lessons/hausa_stage3.py      (sources: art/HAUSA_RESEARCH.md; every line needs native review)
Teacher lines to the class use "ku" (you all); lines to one learner are imperatives or explained (ka / ki)."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('hk', Path(__file__).resolve().parent / 'hausa_kit.py')
hk = importlib.util.module_from_spec(spec); spec.loader.exec_module(hk)
m, ty, talk, WHO = hk.m, hk.ty, hk.talk, hk.WHO
topic, day, revision, boss = hk.topic, hk.day, hk.revision, hk.boss
START, END = '  // >>> stage-3 (art/lessons/hausa_stage3.py)', '  // <<< stage-3'

# ── scene helpers (labels must match SCHOOL_ACTIONS / FOOD_ACTIONS / KITCHEN_ACTIONS, same as yoruba_stage3.py) ─────
ACT = {'sit': ('Sit down', 'Assieds-toi'), 'stand': ('Stand up', 'Lève-toi'), 'bag': ('Take your bag', 'Prends ton sac'),
       'point': ('Point at the board', 'Montre le tableau'), 'erase': ('Wipe the board', 'Efface le tableau'),
       'write': ('Write your name on the board', 'Écris ton nom au tableau'), 'book': ('Open your book', 'Ouvre ton livre')}
ORDER = list(ACT)


def school(i, line, goal, ex, exf, seated=True, board='writing', book='closed'):
    """The teacher (malama) says `line`; the learner's own character does it."""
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
A = 'ha-k3a1-'
A1 = topic(A, [
    ('Makaranta', 'School', 'École', None, None),
    ('Malama', 'Teacher (a woman)', 'Enseignante', '"Malama" = a woman teacher, "malami" = a man teacher. Pupils call them Malama / Malam.',
     "« Malama » = une enseignante, « malami » = un enseignant. Les élèves disent Malama / Malam."),
    ('Ɗalibi', 'Student', 'Élève', None, None),
    ('Jaka', 'Bag', 'Sac', None, None),
    ('Allo', 'Board, slate', 'Tableau, ardoise', '"Allo" = the board; first it was the wooden writing slate of the Qur\'an schools.',
     "« Allo » = le tableau ; d'abord, l'ardoise en bois des écoles coraniques."),
    ('Littafi', 'Book', 'Livre', None, None),
    ('Alli', 'Chalk', 'Craie', None, None),
], [
    (1, school(None, 'Ku tashi!', 'stand', 'Class starts: "Ku tashi!" = stand up (to the whole class). Tap yourself.',
               "La classe commence : « Ku tashi ! » = levez-vous (à toute la classe). Touche-toi.")),
    (3, m(None, 'The class greets the teacher in the morning. What do they say?', "La classe salue l'enseignante le matin. Que dit-elle ?",
          'Ina kwana, Malama', ['Ina kwana, Malama', 'Sai an jima', 'Ba komai', 'Barka da yamma'],
          ex='"Ina kwana" + "Malama" (teacher, madam). For a man teacher: "Malam".', exf="« Ina kwana » + « Malama » (madame). Pour un homme : « Malam ».",
          talk=talk('woman', 'Ina kwananku, yara!', True, 'Ina kwana, Malama!'))),
    (5, school(None, 'Ku zauna.', 'sit', '"Zauna" = sit. Tap your bench.', "« Zauna » = assieds-toi. Touche ton banc.", seated=False)),
    (8, school(None, 'Ɗauki jaka.', 'bag', '"Ɗauki" = pick up, "jaka" = bag.', "« Ɗauki » = prends, « jaka » = sac.")),
    (11, school(None, 'Nuna allo.', 'point', '"Nuna" = show, point at.', "« Nuna » = montrer.")),
    (14, school(None, 'Goge allo.', 'erase', '"Goge" = wipe. Fetch the duster from the table.', "« Goge » = essuyer. Va chercher la brosse.")),
    (17, school(None, 'Rubuta sunanka a kan allo.', 'write', '"Rubuta" = write, "sunanka" = your name (to a girl: sunanki).',
                "« Rubuta » = écris, « sunanka » = ton nom (à une fille : sunanki).", board='clean')),
    (20, school(None, 'Buɗe littafi.', 'book', '"Buɗe" = open (like the door at home).', "« Buɗe » = ouvre (comme la porte à la maison).")),
])

A = 'ha-k3a2-'
A2 = topic(A, [
    ('Masara', 'Corn', 'Maïs', None, None),
    ('Barkono', 'Pepper', 'Piment', None, None),
    ('Agade', 'Plantain', 'Banane plantain', None, None),
    ('Doya', 'Yam', 'Igname', None, None),
    ('Kuɗi', 'Money', 'Argent', None, None),
    ('Abinci', 'Food', 'Nourriture', None, None),
    ('Rumfa', 'Market stall', 'Étal', None, None),
], [
    (1, sell(None, 'Don Allah, ba ni masara.', 'corn', 'woman', ['pepper', 'yam', 'plantain'],
             'You help at the stall after school. "Ba ni" = give me, "masara" = corn.',
             "Tu aides à l'étal après l'école. « Ba ni » = donne-moi, « masara » = maïs.")),
    (4, sell(None, 'Ba ni barkono.', 'pepper', 'ugo', ['corn', 'yam', 'money'], '"Barkono" = pepper.', "« Barkono » = piment.")),
    (7, sell(None, 'Don Allah, agade nake so.', 'plantain', 'elder', ['corn', 'pepper', 'yam'],
             '"Agade nake so" = it is plantain that I want.', "« Agade nake so » = c'est du plantain que je veux.")),
    (10, sell(None, 'Karɓi kuɗi.', 'money', 'woman', ['corn', 'plantain', 'yam'], '"Karɓi kuɗi" = take the money.', "« Karɓi kuɗi » = prends l'argent.")),
    (13, sell(None, 'Ba ni doya, ɗana.', 'yam', 'elder', ['pepper', 'plantain', 'money'], '"Doya" = yam.', "« Doya » = igname.")),
    (16, m(None, 'Musa is hungry. What does he say?', 'Musa a faim. Que dit-il ?', 'Ina jin yunwa', ['Ina jin yunwa', 'Na gaji', 'Ban gane ba', 'Sai an jima'],
           talk=talk('ugo', 'Ina jin yunwa! Ina abinci?', False, 'Na gode!'), ex='"Ina abinci?" = where is the food?', exf="« Ina abinci ? » = où est la nourriture ?")),
    (19, sell(None, 'Na gode! Karɓi kuɗi.', 'money', 'ugo', ['corn', 'pepper', 'yam'], 'Last customer: take the money. Well done at the stall!',
              "Dernier client : prends l'argent. Bravo à l'étal !")),
])

A = 'ha-k3a3-'
A3 = topic(A, [
    ('Ɗakin girki', 'Kitchen', 'Cuisine', '"Ɗakin girki" = room of cooking.', "« Ɗakin girki » = la pièce de la cuisine."),
    ('Itace', 'Firewood, wood', 'Bois', None, None),
    ('Gishiri', 'Salt', 'Sel', None, None),
    ('Faranti', 'Plate', 'Assiette', None, None),
    ('Tukunya', 'Cooking pot', 'Marmite', None, None),
    ('Wuta', 'Fire', 'Feu', None, None),
    ('Dafa', 'Cook', 'Cuire', None, None),
], [
    (1, cook(None, 'Kawo itace don wuta.', 'wood', 'woman', ['salt', 'water', 'plate'],
             'Amina cooks in the kitchen. "Kawo" = bring, "itace" = wood, "wuta" = fire.', "Amina cuisine. « Kawo » = apporte, « itace » = bois, « wuta » = feu.")),
    (4, cook(None, 'Kawo gishiri.', 'salt', 'woman', ['pepper', 'wood', 'food'], '"Gishiri" = salt.', "« Gishiri » = sel.")),
    (7, cook(None, 'Kawo barkono.', 'pepper', 'woman', ['salt', 'water', 'stand'], '"Barkono" = pepper: for the miyan kuka (baobab-leaf soup).',
             "« Barkono » = piment : pour le miyan kuka (sauce aux feuilles de baobab).")),
    (10, cook(None, 'Kawo ruwa.', 'water', 'ugo', ['wood', 'plate', 'sit'], '"Ruwa" = water.', "« Ruwa » = eau.")),
    (13, cook(None, 'Kawo faranti.', 'plate', 'woman', ['food', 'salt', 'water'], '"Faranti" = plate(s).', "« Faranti » = assiette(s).")),
    (16, cook(None, 'Abinci ya nuna. Kawo shi.', 'food', 'woman', ['plate', 'wood', 'pepper'], '"Ya nuna" = it is cooked, ready. The tuwo is ready!',
              "« Ya nuna » = c'est cuit, prêt. Le tuwo est prêt !")),
    (19, cook(None, 'Ga abinci! Karɓa, ka zauna.', 'eat', 'woman', ['sit', 'stand', 'water'], '"Karɓa, ka zauna" = take it and sit (to a girl: ki zauna).',
              "« Karɓa, ka zauna » = prends et assieds-toi (à une fille : ki zauna).")),
])

A = 'ha-k3a4-'
A4 = topic(A, [
    ('Shida', 'Six', 'Six', None, None),
    ('Bakwai', 'Seven', 'Sept', None, None),
    ('Takwas', 'Eight', 'Huit', None, None),
    ('Tara', 'Nine', 'Neuf', None, None),
    ('Goma', 'Ten', 'Dix', None, None),
    ('Ƙirga', 'Count', 'Compter', None, None),
], [
    (2, count(None, 'Ba ni masara biyu.', 2, 'woman', 'corn', 'Masara biyu = two corn cobs. The number comes AFTER the thing.',
              "Masara biyu = deux épis. Le nombre vient APRÈS la chose.")),
    (5, count(None, 'Agade uku, don Allah.', 3, 'elder', 'plantain', 'Three plantains.', "Trois plantains.")),
    (8, count(None, 'Ina son barkono huɗu.', 4, 'ugo', 'pepper', '"Huɗu" = four.', "« Huɗu » = quatre.")),
    (11, count(None, 'Kawo faranti biyar.', 5, 'woman', 'plate', 'Five plates for the family dinner.', "Cinq assiettes pour le dîner.", scene='kitchen')),
    (14, count(None, 'Ba ni masara shida.', 6, 'elder', 'corn', '"Shida" = six.', "« Shida » = six.")),
    (17, count(None, 'Doya bakwai, ɗana!', 7, 'ugo', 'yam', '"Bakwai" = seven.', "« Bakwai » = sept.")),
    (20, count(None, 'Barkono goma, don Allah.', 10, 'woman', 'pepper', '"Goma" = ten. You can count to ten!', "« Goma » = dix. Tu sais compter jusqu'à dix !")),
])

A5 = revision('ha-k3a5-', [A1, A2, A3, A4])

A6 = day('ha-k3a6-', [
    (1, school(None, 'Ina kwananku! Ku tashi.', 'stand', 'Morning at school.', "Le matin à l'école.")),
    (4, school(None, 'Buɗe littafi.', 'book', 'Open your book.', "Ouvre ton livre.")),
    (7, school(None, 'Ɗauki jaka. Sai gobe!', 'bag', 'School is over: take your bag.', "L'école est finie : prends ton sac.")),
    (10, sell(None, 'Ba ni masara, don Allah.', 'corn', 'ugo', ['pepper', 'yam', 'plantain'], 'Afternoon at the stall.', "L'après-midi à l'étal.")),
    (12, count(None, 'Ba ni doya uku.', 3, 'elder', 'yam', 'Three yams.', "Trois ignames.")),
    (14, sell(None, 'Karɓi kuɗi.', 'money', 'woman', ['corn', 'plantain', 'yam'], 'Take the money.', "Prends l'argent.")),
    (17, count(None, 'Mu huɗu ne. Kawo faranti huɗu.', 4, 'woman', 'plate', '"Mu huɗu ne" = we are four.', "« Mu huɗu ne » = nous sommes quatre.", scene='kitchen')),
    (20, cook(None, 'Ga abinci! Karɓa, ka zauna. Mu ci!', 'eat', 'woman', ['sit', 'stand', 'water'], 'Dinner: let us eat!', "Le dîner : mangeons !")),
], [A1, A2, A3, A4])

A7 = boss('ha-k3a7-',
          school('ha-x', 'Ina kwananku! Ku tashi. Yau jarrabawa ce.', 'stand', '"Yau jarrabawa ce" = today is a test. Stand up!',
                 "« Yau jarrabawa ce » = aujourd'hui c'est l'examen. Lève-toi !"),
          m(None, 'The teacher smiles: "Kai ɗalibi nagari ne!" What are you?', "L'enseignante sourit : « Kai ɗalibi nagari ne ! » Que es-tu ?",
            'A good student', ['A good student', 'A teacher', 'A trader', 'A cook'], ['Un bon élève', 'Un enseignant', 'Un commerçant', 'Un cuisinier'],
            ex='"Ɗalibi nagari" = a good student (a girl: ɗaliba ta gari): your title for this stage!',
            exf="« Ɗalibi nagari » = un bon élève (une fille : ɗaliba ta gari) : ton titre pour cette étape !",
            talk=talk('woman', 'Kai ɗalibi nagari ne!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('ha-k3a-1', 'Makaranta: at school', "Makaranta : à l'école", A1),
      ('ha-k3a-2', 'Rumfar abinci: at the food stall', "Rumfar abinci : à l'étal", A2),
      ('ha-k3a-3', 'Ɗakin girki: in the kitchen', 'Ɗakin girki : dans la cuisine', A3),
      ('ha-k3a-4', 'Ƙirga: counting 1-10', 'Ƙirga : compter de 1 à 10', A4),
      ('ha-k3a-5', 'Revision: the school chest', "Révision : le coffre de l'école", A5),
      ('ha-k3a-6', 'Rana ɗaya: a school day', "Rana ɗaya : une journée d'école", A6),
      ('ha-k3a-7', 'Jarrabawa: the test day', "Jarrabawa : le jour de l'examen", A7)]

# ══ Section 2: in the classroom ═══════════════════════════════════════════════════════════════════════════════
A = 'ha-k3b1-'
B1 = topic(A, [
    ('Karanta', 'Read', 'Lire', None, None),
    ('Rubuta', 'Write', 'Écrire', None, None),
    ('Karatu', 'Reading, studying', 'La lecture, les études', None, None),
    ('Harafi', 'Letter (of the alphabet)', "Lettre (de l'alphabet)", None, None),
    ('Kalma', 'Word', 'Mot', None, None),
    ('Shafi', 'Page', 'Page', None, None),
], [
    (1, school(None, 'Buɗe littafi, karanta shi.', 'book', '"Karanta shi" = read it.', "« Karanta shi » = lis-le.")),
    (4, m(None, 'The teacher says "Ku karanta da ƙarfi." What should you do?', "L'enseignante dit « Ku karanta da ƙarfi. » Que dois-tu faire ?", 'Read it aloud',
          ['Read it aloud', 'Write it', 'Close the book', 'Go home'], ['Lis-le à voix haute', "Écris-le", 'Ferme le livre', 'Rentre'],
          ex='"Da ƙarfi" = with strength: out loud.', exf="« Da ƙarfi » = avec force : à voix haute.")),
    (7, school(None, 'Rubuta sunanka a kan allo.', 'write', '"Rubuta" = write.', "« Rubuta » = écris.", board='clean')),
    (10, m(None, 'The Hausa (Boko) alphabet has a letter English does not. Which one?', "L'alphabet haoussa (boko) a une lettre que l'anglais n'a pas. Laquelle ?", 'ƙ',
           ['ƙ', 'p', 'v', 'x'], ex='Boko adds ɓ, ɗ, ƙ and ƴ, and has no p, q, v or x (Hausa says f where English has p).',
           exf="Le boko ajoute ɓ, ɗ, ƙ et ƴ, et n'a pas de p, q, v ni x (le haoussa dit f là où l'anglais a p).")),
    (13, m(None, 'Long before Boko (Latin letters), Hausa was written in another script. Which?', 'Bien avant le boko (lettres latines), le haoussa s\'écrivait avec une autre écriture. Laquelle ?',
           'Ajami, Arabic letters', ['Ajami, Arabic letters', 'Chinese characters', 'Greek letters', 'It was never written'],
           ['Ajami, en lettres arabes', 'Caractères chinois', 'Lettres grecques', "Il ne s'écrivait pas"],
           ex='Ajami = Hausa in Arabic letters, used for centuries for poems, letters and history. Many people still read it.',
           exf="L'ajami = le haoussa en lettres arabes, utilisé depuis des siècles pour les poèmes, les lettres et l'histoire. Beaucoup le lisent encore.")),
    (17, school(None, 'Goge allo.', 'erase', 'Wipe the board.', "Efface le tableau.")),
])

A = 'ha-k3b2-'
B2 = topic(A, [
    ('Ji', 'Hear', 'Entendre', None, None),
    ('Ku saurara', 'Listen (all of you)', 'Écoutez', None, None),
    ('Na gane', 'I understand', 'Je comprends', None, None),
    ('Tambaya', 'Question', 'Question', None, None),
    ('Amsa', 'Answer', 'Réponse', None, None),
    ('Ku yi shiru', 'Be quiet (all of you)', 'Taisez-vous', '"Shiru" = silence: "Ku yi shiru" = make silence.', "« Shiru » = silence : « Ku yi shiru » = faites silence."),
], [
    (1, m(None, 'The class is noisy. The teacher says "Ku yi shiru! Ku saurara." What does she want?', "La classe est bruyante. L'enseignante dit « Ku yi shiru ! Ku saurara. » Que veut-elle ?",
          'Quiet, and listen', ['Quiet, and listen', 'Stand up and dance', 'Go outside', 'Eat your food'], ['Le silence, et écoutez', 'Levez-vous et dansez', 'Sortez', 'Mangez'],
          talk=talk('woman', 'Ku yi shiru! Ku saurara.', False, 'Madalla!'))),
    (5, school(None, 'Ku zauna, ku saurara.', 'sit', 'Sit and listen.', "Assieds-toi et écoute.", seated=False)),
    (9, m(None, 'She explains and asks "Kun gane?" You understood. What do you say?', 'Elle explique et demande « Kun gane ? » Tu as compris. Que dis-tu ?',
          'Na gane, Malama', ['Na gane, Malama', 'Ba komai, Malama', 'Sai an jima, Malama', 'Barka da zuwa, Malama'], talk=talk('woman', 'Kun gane?'))),
    (13, m(None, 'What is the "amsa" to a question?', "Qu'est-ce que l'« amsa » d'une question ?", 'The answer',
           ['The answer', 'The teacher', 'The book', 'The board'], ['La réponse', "L'enseignant", 'Le livre', 'Le tableau'])),
    (17, school(None, 'Nuna amsa a kan allo.', 'point', 'Point at the answer on the board.', "Montre la réponse au tableau.")),
])

A = 'ha-k3b3-'
B3 = topic(A, [
    ('Ban gane ba', "I don't understand", 'Je ne comprends pas', None, None),
    ('Don Allah, sake faɗa', 'Please say it again', "Répète, s'il te plaît", None, None),
    ('A hankali', 'Slowly, carefully', 'Lentement, doucement', None, None),
    ('Ina da tambaya', 'I have a question', "J'ai une question", '"Ina da" = I have.', "« Ina da » = j'ai."),
    ('Taimake ni', 'Help me', 'Aide-moi', None, None),
    ('Na manta', 'I forgot', "J'ai oublié", None, None),
], [
    (1, m(None, 'The teacher speaks very fast. What can you ask?', "L'enseignante parle très vite. Que peux-tu demander ?", 'Don Allah, a hankali',
          ['Don Allah, a hankali', 'Don Allah, zauna', 'Barka da zuwa', 'Sai an jima, Malama'],
          ex='"A hankali" = slowly, carefully.', exf="« A hankali » = lentement, doucement.")),
    (5, m(None, 'You did not understand at all. What do you tell the teacher?', "Tu n'as rien compris. Que dis-tu à l'enseignante ?", 'Ban gane ba, Malama',
          ['Ban gane ba, Malama', 'Na gane, Malama', 'Na gode, Malama', 'Na dawo, Malama'],
          ex='"Ban ... ba" = I did not: "ban gane ba" = I did not understand.', exf="« Ban ... ba » = je n'ai pas : « ban gane ba » = je n'ai pas compris.")),
    (9, school(None, 'Kana da tambaya? Tashi.', 'stand', '"Kana da tambaya?" = do you have a question? (to a girl: kina). Stand to ask it.',
               "« Kana da tambaya ? » = tu as une question ? (à une fille : kina). Lève-toi pour la poser.")),
    (13, m(None, 'Amina forgot her book at home. What does she say?', 'Amina a oublié son livre à la maison. Que dit-elle ?', 'Na manta littafina',
           ['Na manta littafina', 'Ina da littafina', 'Na karanta littafina', 'Na gode'], talk=talk('woman', 'Kai! Na manta littafina!', False, 'Sannu!'))),
    (17, ty(None, 'Ask Musa for help: type "help me".', 'Demande de l\'aide à Musa : écris « aide-moi ».', 'Taimake ni', accept=['Taimakeni'])),
])

A = 'ha-k3b4-'
B4 = topic(A, [
    ('Fensir', 'Pencil', 'Crayon', '"Fensir" comes from English "pencil": Hausa has no p, so it says f.', "« Fensir » vient de l'anglais « pencil » : le haoussa n'a pas de p, il dit f."),
    ('Biro', 'Pen', 'Stylo', None, None),
    ('Tebur', 'Table, desk', 'Table, bureau', None, None),
    ('Aji', 'Classroom, class', 'Classe', None, None),
    ('Littafin labari', 'Storybook', "Livre d'histoires", '"Littafin labari" = book of stories (labari = story, news).', "« Littafin labari » = livre d'histoires (labari = histoire, nouvelle)."),
    ('Rula', 'Ruler', 'Règle', None, None),
], [
    (2, school(None, 'Ɗauki jaka, ka fitar da biro.', 'bag', '"Fitar da" = take out. First, take your bag.', "« Fitar da » = sortir. D'abord, prends ton sac.")),
    (6, m(None, 'Musa asks "Akwai fensir?" What does he want?', 'Musa demande « Akwai fensir ? » Que veut-il ?', 'A pencil',
          ['A pencil', 'A chair', 'A bag', 'Some food'], ['Un crayon', 'Une chaise', 'Un sac', 'De la nourriture'], talk=talk('ugo', 'Akwai fensir?'),
          ex='"Akwai" = there is: "Akwai fensir?" = is there a pencil?', exf="« Akwai » = il y a : « Akwai fensir ? » = il y a un crayon ?")),
    (10, school(None, 'Buɗe littafin labari.', 'book', 'Open your storybook.', "Ouvre ton livre d'histoires.")),
    (14, m(None, 'Where do you sit in class?', "Où t'assieds-tu en classe ?", 'A kan kujera', ['A kan kujera', 'A kan allo', 'Cikin jaka', 'Cikin littafi'],
           ex='"A kan kujera" = on the chair.', exf="« A kan kujera » = sur la chaise.")),
    (18, school(None, 'Tashi, ka fita daga aji.', 'stand', '"Ka fita daga aji" = go out of the class. Stand up first!', "« Ka fita daga aji » = sors de la classe. Lève-toi d'abord !")),
])

B5 = revision('ha-k3b5-', [B1, B2, B3, B4])

B6 = day('ha-k3b6-', [
    (1, school(None, 'Ina kwananku! Ku zauna.', 'sit', 'Class starts.', "La classe commence.", seated=False)),
    (4, school(None, 'Buɗe littafi, karanta shi.', 'book', 'Reading time.', "L'heure de la lecture.")),
    (7, m(None, 'You lost the page. What do you say?', 'Tu as perdu la page. Que dis-tu ?', 'Don Allah, sake faɗa',
          ['Don Allah, sake faɗa', 'Barka da yamma', 'Na gode sosai', 'Sai an jima'], talk=talk('woman', 'Shafi na goma.', False, 'Madalla!'),
          ex='"Shafi na goma" = page ten. Ask her to say it again.', exf="« Shafi na goma » = page dix. Demande-lui de répéter.")),
    (10, school(None, 'Rubuta sunanka a kan allo.', 'write', 'Your turn at the board.', "Ton tour au tableau.", board='clean')),
    (13, school(None, 'Goge allo, don Allah.', 'erase', 'Clean the board.', "Efface le tableau.")),
    (16, m(None, 'Musa is stuck on a question. What does he say to you?', 'Musa bloque sur une question. Que te dit-il ?', 'Taimake ni',
           ['Taimake ni', 'Na gane', 'Na dawo', 'Ku yi shiru'], talk=talk('ugo', 'Ban gane ba...'))),
    (19, school(None, 'Sai gobe! Ɗauki jaka.', 'bag', 'Home time.', "L'heure de rentrer.")),
], [B1, B2, B3, B4])

B7 = boss('ha-k3b7-',
          m(None, 'The teacher\'s class test. She asks "Kun gane duka?" What is she asking?', "L'épreuve de l'enseignante. Elle demande « Kun gane duka ? » Que demande-t-elle ?",
            'Do you all understand?', ['Do you all understand?', 'Are you all hungry?', 'Are you all here?', 'Do you all have bags?'],
            ['Vous comprenez tous ?', 'Vous avez tous faim ?', 'Vous êtes tous là ?', 'Vous avez tous un sac ?'],
            ex='"Duka" = all.', exf="« Duka » = tous.", talk=talk('woman', 'Kun gane duka?', False, 'Madalla!')),
          m(None, 'She says "Kai mai hankali ne!" What are you?', 'Elle dit « Kai mai hankali ne ! » Que es-tu ?', 'A clever, sensible child',
            ['A clever, sensible child', 'A lazy child', 'A new child', 'A hungry child'], ['Un enfant intelligent et sage', 'Un enfant paresseux', 'Un nouvel enfant', 'Un enfant affamé'],
            ex='"Hankali" = good sense, intelligence (and "a hankali" = carefully).', exf="« Hankali » = bon sens, intelligence (et « a hankali » = doucement).",
            talk=talk('woman', 'Kai mai hankali ne!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('ha-k3b-1', 'Karanta da rubuta: read and write', 'Karanta da rubuta : lire et écrire', B1),
      ('ha-k3b-2', 'Ku saurara: listen', 'Ku saurara : écoutez', B2),
      ('ha-k3b-3', "Ban gane ba: I don't understand", 'Ban gane ba : je ne comprends pas', B3),
      ('ha-k3b-4', 'Kayan makaranta: school things', "Kayan makaranta : les affaires d'école", B4),
      ('ha-k3b-5', 'Revision: the classroom chest', 'Révision : le coffre de la classe', B5),
      ('ha-k3b-6', 'A cikin aji: a day in class', 'A cikin aji : une journée en classe', B6),
      ('ha-k3b-7', "Jarrabawar Malama: the teacher's test", "Jarrabawar Malama : l'épreuve de l'enseignante", B7)]

# ══ Section 3: numbers 11-20 and age ═════════════════════════════════════════════════════════════════════════
A = 'ha-k3c1-'
C1 = topic(A, [
    ('Sifili', 'Zero', 'Zéro', None, None),
    ('Ɗaya', 'One', 'Un', None, None),
    ('Biyu', 'Two', 'Deux', None, None),
    ('Uku', 'Three', 'Trois', None, None),
    ('Huɗu', 'Four', 'Quatre', None, None),
    ('Biyar', 'Five', 'Cinq', None, None),
    ('Goma', 'Ten', 'Dix', None, None),
], [
    (1, m(None, 'Sani counts the drum beats: "Ɗaya, biyu, uku..." What comes next?', 'Sani compte les coups : « Ɗaya, biyu, uku... » Quelle est la suite ?', 'Huɗu',
          ['Huɗu', 'Biyar', 'Goma', 'Biyu'], talk=talk('obinna', 'Ɗaya, biyu, uku...', True, 'Madalla!'))),
    (5, m(None, 'How do you say "seven, eight, nine"?', 'Comment dit-on « sept, huit, neuf » ?', 'Bakwai, takwas, tara',
          ['Bakwai, takwas, tara', 'Shida, bakwai, takwas', 'Ɗaya, biyu, uku', 'Uku, huɗu, biyar'])),
    (9, count(None, 'Ba ni masara biyar.', 5, 'woman', 'corn', '"Biyar" = five. Hausa uses the same number for counting aloud and for things.',
              "« Biyar » = cinq. Le haoussa utilise le même nombre pour compter et pour les choses.")),
    (13, m(None, 'Which one is "two yams"?', 'Lequel veut dire « deux ignames » ?', 'Doya biyu', ['Doya biyu', 'Biyu doya', 'Doya ɗaya', 'Biyar doya'],
           ex='The number comes AFTER the thing: doya biyu.', exf="Le nombre vient APRÈS la chose : doya biyu.")),
    (17, count(None, 'Doya takwas, don Allah.', 8, 'elder', 'yam', '"Takwas" = eight.', "« Takwas » = huit.")),
])

A = 'ha-k3c2-'
C2 = topic(A, [
    ('Goma sha ɗaya', 'Eleven', 'Onze', '"Goma sha ɗaya" = ten and one: "sha" joins the ten and the one.', "« Goma sha ɗaya » = dix et un : « sha » relie le dix et le un."),
    ('Goma sha biyu', 'Twelve', 'Douze', None, None),
    ('Goma sha uku', 'Thirteen', 'Treize', None, None),
    ('Goma sha huɗu', 'Fourteen', 'Quatorze', None, None),
    ('Ƙwai', 'Egg', 'Œuf', None, None),
    ('Lamba', 'Number', 'Nombre, numéro', None, None),
], [
    (1, m(None, '11 to 19 say "ten and ...". What is 12?', '11 à 19 se disent « dix et ... ». Comment dit-on 12 ?', 'Goma sha biyu',
          ['Goma sha biyu', 'Goma sha uku', 'Goma sha ɗaya', 'Goma sha huɗu'], ex='Goma (ten) sha biyu (and two) = 12.', exf="Goma (dix) sha biyu (et deux) = 12.")),
    (5, m(None, 'What is "goma sha huɗu"?', 'Que veut dire « goma sha huɗu » ?', '14', ['14', '4', '40', '13'])),
    (9, m(None, 'Amina buys "ƙwai goma sha biyu". How many eggs?', "Amina achète « ƙwai goma sha biyu ». Combien d'œufs ?", '12', ['12', '2', '20', '11'],
          talk=talk('woman', 'Ina son ƙwai goma sha biyu.'), ex='"Ƙwai" = egg(s).', exf="« Ƙwai » = œuf(s).")),
    (13, m(None, 'Count on from ten: goma, goma sha ɗaya, goma sha biyu...', 'Continue après dix : goma, goma sha ɗaya, goma sha biyu...', 'Goma sha uku',
           ['Goma sha uku', 'Uku', 'Goma sha huɗu', 'Ashirin'])),
    (17, ty(None, 'Type 11 in Hausa.', 'Écris 11 en haoussa.', 'Goma sha ɗaya')),
])

A = 'ha-k3c3-'
C3 = topic(A, [
    ('Goma sha biyar', 'Fifteen', 'Quinze', None, None),
    ('Goma sha shida', 'Sixteen', 'Seize', None, None),
    ('Goma sha bakwai', 'Seventeen', 'Dix-sept', None, None),
    ('Goma sha takwas', 'Eighteen', 'Dix-huit', None, None),
    ('Goma sha tara', 'Nineteen', 'Dix-neuf', None, None),
    ('Ashirin', 'Twenty', 'Vingt', '"Ashirin" = twenty, from Arabic, like talatin (30) and arba\'in (40).', "« Ashirin » = vingt, de l'arabe, comme talatin (30) et arba'in (40)."),
], [
    (1, m(None, 'In Hausa, 18 is "goma sha takwas". What does it really say?', 'En haoussa, 18 se dit « goma sha takwas ». Que dit ce nombre ?', 'Ten and eight',
          ['Ten and eight', 'Two less than twenty', 'Eight tens', 'Two times nine'], ['Dix et huit', 'Deux de moins que vingt', 'Huit dizaines', 'Deux fois neuf'],
          ex='Goma = ten, sha = and, takwas = eight. Every number from 11 to 19 works the same way.',
          exf="Goma = dix, sha = et, takwas = huit. Tous les nombres de 11 à 19 marchent pareil.")),
    (5, m(None, 'So what is "goma sha tara"?', 'Alors, que veut dire « goma sha tara » ?', '19', ['19', '11', '21', '9'], ex='Ten and nine = 19.', exf="Dix et neuf = 19.")),
    (9, m(None, 'What is 20?', 'Comment dit-on 20 ?', 'Ashirin', ['Ashirin', 'Goma', 'Goma sha biyar', 'Goma sha biyu'])),
    (13, m(None, 'Sani says "goma sha bakwai". Which number?', 'Sani dit « goma sha bakwai ». Quel nombre ?', '17', ['17', '13', '7', '27'],
           talk=talk('obinna', 'Goma sha bakwai!', True))),
    (17, ty(None, 'Type 20 in Hausa.', 'Écris 20 en haoussa.', 'Ashirin')),
])

A = 'ha-k3c4-'
C4 = topic(A, [
    ('Shekara', 'Year', 'Année', None, None),
    ('Shekarunka nawa?', 'How old are you?', 'Quel âge as-tu ?', '"Shekarunka nawa?" = your years are how many? (to a girl: shekarunki).',
     "« Shekarunka nawa ? » = tes années sont combien ? (à une fille : shekarunki)."),
    ('Ranar haihuwa', 'Birthday', 'Anniversaire', '"Ranar haihuwa" = day of birth.', "« Ranar haihuwa » = jour de naissance."),
    ('Barka da ranar haihuwa', 'Happy birthday', 'Joyeux anniversaire', None, None),
    ('Babba', 'Big, older', 'Grand, aîné', None, None),
    ('Ƙarami', 'Small, younger', 'Petit, cadet', None, None),
], [
    (1, m(None, 'Musa asks you a question. What does he want to know?', 'Musa te pose une question. Que veut-il savoir ?', 'How old you are',
          ['How old you are', 'Your name', 'Where you live', 'What you want'], ['Ton âge', 'Ton nom', 'Où tu habites', 'Ce que tu veux'],
          talk=talk('ugo', 'Shekarunka nawa?'))),
    (5, m(None, 'You are ten. How do you answer?', 'Tu as dix ans. Comment réponds-tu ?', 'Shekaruna goma',
          ['Shekaruna goma', 'Shekaruna uku', 'Sunana goma', 'Goma littafi'],
          ex='"Shekaruna goma" = my years are ten: I am ten.', exf="« Shekaruna goma » = mes années sont dix : j'ai dix ans.")),
    (9, m(None, "It is Amina's birthday. What do you say?", "C'est l'anniversaire d'Amina. Que lui dis-tu ?", 'Barka da ranar haihuwa!',
          ['Barka da ranar haihuwa!', 'Barka da yamma!', 'Sannu!', 'Yi haƙuri!'], talk=talk('woman', 'Yau ce ranar haihuwata!', True, 'Na gode!'))),
    (13, m(None, 'Amina is twelve: "Shekaruna ___."', 'Amina a douze ans : « Shekaruna ___. »', 'goma sha biyu', ['goma sha biyu', 'uku', 'ashirin', 'goma'])),
    (17, count(None, 'Ranar haihuwata ce! Ba ni masara bakwai.', 7, 'ugo', 'corn', "Musa's birthday treat: seven corn cobs.", "Pour l'anniversaire de Musa : sept épis.")),
])

C5 = revision('ha-k3c5-', [C1, C2, C3, C4])

C6 = day('ha-k3c6-', [
    (1, school(None, 'Ku tashi, ku ƙirga daga ɗaya zuwa ashirin.', 'stand', '"Ƙirga daga ... zuwa" = count from ... to. Stand up and count to twenty!',
               "« Ƙirga daga ... zuwa » = compter de ... à. Lève-toi et compte jusqu'à vingt !")),
    (4, m(None, 'Count on: goma sha huɗu, goma sha biyar, ...', 'Continue : goma sha huɗu, goma sha biyar, ...', 'Goma sha shida',
          ['Goma sha shida', 'Goma sha uku', 'Ashirin', 'Shida'])),
    (7, count(None, 'Ba ni agade tara.', 9, 'woman', 'plantain', '"Tara" = nine.', "« Tara » = neuf.")),
    (10, m(None, "Musa's grandmother asks his age: he is 15. What does he say?", "La grand-mère de Musa demande son âge : il a 15 ans. Que dit-il ?", 'Shekaruna goma sha biyar',
           ['Shekaruna goma sha biyar', 'Shekaruna biyar', 'Shekaruna ashirin', 'Shekaruna goma'])),
    (13, count(None, 'Barkono goma, don Allah.', 10, 'elder', 'pepper', 'Ten peppers.', "Dix piments.")),
    (16, count(None, 'Mu shida ne yau. Kawo faranti shida.', 6, 'woman', 'plate', 'Six people for the birthday dinner.', "Six personnes pour le dîner d'anniversaire.", scene='kitchen')),
    (19, m(None, 'Everyone sings for Amina. What do they say?', 'Tout le monde chante pour Amina. Que disent-ils ?', 'Barka da ranar haihuwa!',
           ['Barka da ranar haihuwa!', 'Ina kwana!', 'Sai an jima!', 'Ban gane ba!'], talk=talk('woman', 'Na gode sosai!', True))),
], [C1, C2, C3, C4])

C7 = boss('ha-k3c7-',
          m(None, 'The number test. The teacher writes 18. What is it?', "L'épreuve des nombres. L'enseignante écrit 18. Comment le dit-on ?", 'Goma sha takwas',
            ['Goma sha takwas', 'Takwas', 'Goma sha bakwai', 'Goma sha biyu'], ex='Ten and eight.', exf="Dix et huit.",
            talk=talk('woman', 'Mene ne wannan?', False, 'Madalla!')),
          m(None, 'She says "Ka iya lissafi!" What do you know?', 'Elle dit « Ka iya lissafi ! » Que sais-tu ?', 'Numbers, maths',
            ['Numbers, maths', 'Proverbs', 'Cooking', 'Dancing'], ['Les nombres, les maths', 'Les proverbes', 'La cuisine', 'La danse'],
            ex='"Lissafi" = counting, maths.', exf="« Lissafi » = le calcul, les maths.", talk=talk('woman', 'Ka iya lissafi!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('ha-k3c-1', 'Ɗaya, biyu, uku: counting aloud', 'Ɗaya, biyu, uku : compter à voix haute', C1),
      ('ha-k3c-2', 'Goma sha ɗaya: 11 to 14', 'Goma sha ɗaya : de 11 à 14', C2),
      ('ha-k3c-3', 'Goma sha biyar zuwa ashirin: 15 to 20', 'Goma sha biyar zuwa ashirin : de 15 à 20', C3),
      ('ha-k3c-4', 'Shekarunka nawa? Age and birthdays', 'Shekarunka nawa ? Âge et anniversaires', C4),
      ('ha-k3c-5', 'Revision: the number chest', 'Révision : le coffre des nombres', C5),
      ('ha-k3c-6', 'Ranar haihuwa: a birthday', 'Ranar haihuwa : un anniversaire', C6),
      ('ha-k3c-7', 'Jarrabawar lissafi: the number test', "Jarrabawar lissafi : l'épreuve des nombres", C7)]

if __name__ == '__main__':
    hk.write(START, END, 3, {1: S1, 2: S2, 3: S3})
