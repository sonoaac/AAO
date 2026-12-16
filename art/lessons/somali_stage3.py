"""Somali stage 3, Dugsiga iyo makhaayadda (school and Hodan's food stall): 3 sections x 7 lessons (12/16, notes/somali-plan.md).
Mirrors IGBO stage 3 lesson for lesson:
  1 School, food and counting (classroom acts with the macallin, Hodan's food stall, Hooyo's kitchen, counting 1-10)
  2 In the classroom (akhri / qor, Kaca! Fadhiista! Dhegeysta!, Ma aqaan / Ma fahmin, school things)
  3 Numbers 11-20 and age (kow iyo toban ... = one and ten, labaatan, Immisa jir baad tahay?, birthdays)
Scenes (Somali renders, art/blender/somali_scene.py): school, food, kitchen. Run AFTER somali_stage2.py:
  python art/lessons/somali_stage3.py      (sources: art/SOMALI_RESEARCH.md, notes/somali-dictionary-check.md; native review)
Somali numbers come BEFORE the thing: laba moos (two bananas), toban jir (ten years old). 11-19 = the unit + iyo toban
(and ten): kow iyo toban = 11; 20 = labaatan. A command to many ends in -a: kac -> kaca, fadhiiso -> fadhiista."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('lk', Path(__file__).resolve().parent / 'somali_kit.py')
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
m, ty, talk, act, WHO = lk.m, lk.ty, lk.talk, lk.act, lk.WHO
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
START, END = '  // >>> stage-3 (art/lessons/somali_stage3.py)', '  // <<< stage-3'

# ── scene helpers (labels must match SCHOOL_ACTIONS / FOOD_ACTIONS / KITCHEN_ACTIONS, same as wolof_stage3.py) ─────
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
A = 'so-k3a1-'
A1 = topic(A, [
    ('Macallin', 'Teacher', 'Enseignant(e)', '"Macallin" = a (man) teacher; "macallimad" = a woman teacher.', "« Macallin » = un enseignant ; « macallimad » = une enseignante."),
    ('Arday', 'Pupil, student', 'Élève', None, None),
    ('Boorso', 'Bag', 'Sac', None, None),
    ('Sabuurad', 'Board', 'Tableau', None, None),
    ('Buug', 'Book', 'Livre', '"Buug" comes from English "book"; the old word is "kitaab".', "« Buug » vient de l'anglais « book » ; le mot ancien est « kitaab »."),
    ('Fasal', 'Class, classroom', 'Classe', None, None),
    ('Dugsi', 'School', 'École', None, None),
], [
    (1, school(None, 'Kaca!', 'stand', 'Class starts: "Kaca!" = stand up (all of you). Tap yourself.',
               "La classe commence : « Kaca ! » = levez-vous. Touche-toi.")),
    (3, m(None, 'The class greets the teacher in the morning. What do they say?', "La classe salue l'enseignant le matin. Que dit-elle ?",
          'Subax wanaagsan, macallin', ['Subax wanaagsan, macallin', 'Is arag', 'Habeen wanaagsan', 'Maya'],
          ex='The class stands and greets together; the teacher answers "Subax wanaagsan".',
          exf="La classe se lève et salue ensemble ; l'enseignant répond « Subax wanaagsan ».")),
    (5, school(None, 'Fadhiista.', 'sit', '"Fadhiista" = sit down (all of you). Tap your bench.', "« Fadhiista » = asseyez-vous. Touche ton banc.", seated=False)),
    (8, school(None, 'Boorsadaada qaado.', 'bag', '"Qaado" = take, "boorsadaada" = your bag.', "« Qaado » = prends, « boorsadaada » = ton sac.")),
    (11, school(None, 'Sabuuradda tilmaan.', 'point', '"Tilmaan" = point out, show.', "« Tilmaan » = montre, indique.")),
    (14, school(None, 'Sabuuradda tirtir.', 'erase', '"Tirtir" = wipe off, erase. Fetch the duster from the table.', "« Tirtir » = efface. Va chercher la brosse.")),
    (17, school(None, 'Magacaaga ku qor sabuuradda.', 'write', '"Qor" = write, "magacaaga" = your name, "sabuuradda" = the board.',
                "« Qor » = écris, « magacaaga » = ton nom, « sabuuradda » = le tableau.", board='clean')),
    (20, school(None, 'Buuggaaga fur.', 'book', '"Fur" = open (like the door at home).', "« Fur » = ouvre (comme la porte à la maison).")),
])

A = 'so-k3a2-'
A2 = topic(A, [
    ('Galley', 'Corn, maize', 'Maïs', '"Galley" = maize: roasted cobs are a street snack.', "« Galley » = maïs : grillé, c'est un en-cas de rue."),
    ('Basbaas', 'Hot pepper', 'Piment', None, None),
    ('Moos', 'Banana', 'Banane', '"Moos" = banana: bananas grow along the rivers of the south, near Marka.', "« Moos » = banane : on en cultive le long des fleuves du sud, près de Marka."),
    ('Lacag', 'Money', 'Argent', None, None),
    ('Cunto', 'Food', 'Nourriture', None, None),
    ('Waa imisa?', 'How much is it?', 'Combien ça coûte ?', '"Waa imisa?" = it is how much?', "« Waa imisa ? » = c'est combien ?"),
    ('Iibi', 'Sell', 'Vends', None, None),
], [
    (1, sell(None, 'Fadlan, galley i sii.', 'corn', 'woman', ['pepper', 'yam', 'plantain'],
             '"Galley i sii" = give me maize.', "« Galley i sii » = donne-moi du maïs.")),
    (4, sell(None, 'Basbaas i sii.', 'pepper', 'ugo', ['corn', 'yam', 'money'], '"Basbaas" = hot pepper.', "« Basbaas » = piment.")),
    (7, sell(None, 'Moos ayaan rabaa, fadlan.', 'plantain', 'elder', ['corn', 'pepper', 'yam'],
             '"Ayaan rabaa" = I want, "moos" = banana.', "« Ayaan rabaa » = je veux, « moos » = banane.")),
    (10, sell(None, 'Lacagta qaado.', 'money', 'woman', ['corn', 'plantain', 'yam'], '"Lacagta qaado" = take the money.', "« Lacagta qaado » = prends l'argent.")),
    (13, sell(None, 'Baradhada i sii, ilmahayga.', 'yam', 'elder', ['pepper', 'plantain', 'money'], '"Baradhada" = the potatoes (the big roots on the stall). "Ilmahayga" = my child.',
              "« Baradhada » = les pommes de terre (les grosses racines sur l'étal). « Ilmahayga » = mon enfant.")),
    (16, m(None, 'A customer asks "Waa imisa?" What does she want to know?', 'Une cliente demande « Waa imisa ? » Que veut-elle savoir ?', 'The price',
           ['The price', 'Your name', 'The time', 'The way home'], ['Le prix', 'Ton nom', "L'heure", 'Le chemin de la maison'],
           ex='"Waa imisa?" = how much is it? Somalia pays in shillings (shilin); "kun shilin" = a thousand shillings. Many people also pay by phone.',
           exf="« Waa imisa ? » = combien ? En Somalie on paie en shillings (shilin) ; « kun shilin » = mille shillings. Beaucoup paient aussi par téléphone.",
           talk=talk('woman', 'Waa imisa?', False, 'Kun shilin!'))),
    (19, sell(None, 'Mahadsanid! Lacagta qaado.', 'money', 'ugo', ['corn', 'pepper', 'yam'], 'Last customer: take the money. Well done at the stall!',
              "Dernier client : prends l'argent. Bravo à l'étal !")),
])

A = 'so-k3a3-'
A3 = topic(A, [
    ('Xaabo', 'Firewood', 'Bois de chauffe', None, None),
    ('Cusbo', 'Salt', 'Sel', None, None),
    ('Saxan', 'Plate, dish', 'Assiette, plat', None, None),
    ('Jiko', 'Kitchen', 'Cuisine', None, None),
    ('Dab', 'Fire', 'Feu', None, None),
    ('Cuntadu way bislaatay', 'The food is cooked', 'Le repas est cuit', '"Bislaatay" = it is cooked, it is ripe.', "« Bislaatay » = c'est cuit, c'est mûr."),
    ('Kaalay wax cun', 'Come and eat', 'Viens manger', '"Kaalay wax cun" = come, eat something: the call to every meal.', "« Kaalay wax cun » = viens manger quelque chose : l'appel à chaque repas."),
], [
    (1, cook(None, 'Xaabo i keen.', 'wood', 'woman', ['salt', 'water', 'plate'], '"Xaabo" = firewood, for the fire.', "« Xaabo » = bois de chauffe, pour le feu.")),
    (4, cook(None, 'Cusbo i keen.', 'salt', 'woman', ['pepper', 'wood', 'food'], '"Cusbo" = salt.', "« Cusbo » = sel.")),
    (7, cook(None, 'Basbaas i keen.', 'pepper', 'woman', ['salt', 'water', 'stand'], '"Basbaas" = pepper: for the sauce.', "« Basbaas » = piment : pour la sauce.")),
    (10, cook(None, 'Biyo i keen.', 'water', 'ugo', ['wood', 'plate', 'sit'], '"Biyo" = water.', "« Biyo » = eau.")),
    (13, cook(None, 'Saxamada i keen.', 'plate', 'woman', ['food', 'salt', 'water'], '"Saxamada" = the plates.', "« Saxamada » = les assiettes.")),
    (16, cook(None, 'Cuntadu way bislaatay. Keen.', 'food', 'woman', ['plate', 'wood', 'pepper'], '"Cuntadu way bislaatay" = the food is cooked; "keen" = bring it.',
              "« Cuntadu way bislaatay » = le repas est cuit ; « keen » = apporte-le.")),
    (19, cook(None, 'Kaalay wax cun! Qaado, fadhiiso.', 'eat', 'woman', ['sit', 'stand', 'water'], '"Kaalay wax cun" = come and eat; "qaado, fadhiiso" = take it and sit.',
              "« Kaalay wax cun » = viens manger ; « qaado, fadhiiso » = prends-le et assieds-toi.")),
])

A = 'so-k3a4-'
A4 = topic(A, [
    ('Lix', 'Six', 'Six', None, None),
    ('Toddoba', 'Seven', 'Sept', None, None),
    ('Siddeed', 'Eight', 'Huit', None, None),
    ('Sagaal', 'Nine', 'Neuf', None, None),
    ('Toban', 'Ten', 'Dix', None, None),
    ('Tiri', 'Count', 'Compte', None, None),
], [
    (2, count(None, 'Laba moos i sii.', 2, 'woman', 'plantain', 'Laba moos = two bananas. The number comes first, the thing stays as it is.',
              "Laba moos = deux bananes. Le nombre vient d'abord, la chose ne change pas.")),
    (5, count(None, 'Saddex moos, fadlan.', 3, 'elder', 'plantain', 'Three bananas.', "Trois bananes.")),
    (8, count(None, 'Afar moos ayaan rabaa.', 4, 'ugo', 'plantain', '"Afar" = four.', "« Afar » = quatre.")),
    (11, count(None, 'Shan saxan i keen.', 5, 'woman', 'plate', 'Five plates for the family dinner: shan saxan.',
               "Cinq assiettes pour le dîner : shan saxan.", scene='kitchen')),
    (14, count(None, 'Lix moos i sii.', 6, 'elder', 'plantain', '"Lix" = six.', "« Lix » = six.")),
    (17, count(None, 'Toddoba moos, ilmahayga!', 7, 'ugo', 'plantain', '"Toddoba" = seven.', "« Toddoba » = sept.")),
    (20, count(None, 'Toban moos, fadlan.', 10, 'woman', 'plantain', '"Toban" = ten. You can count to ten!', "« Toban » = dix. Tu sais compter jusqu'à dix !")),
])

A5 = revision('so-k3a5-', [A1, A2, A3, A4])

A6 = day('so-k3a6-', [
    (1, school(None, 'Kaca! Subax wanaagsan!', 'stand', 'Morning at school: stand up for the teacher.', "Le matin à l'école : lève-toi pour l'enseignant.")),
    (4, school(None, 'Buuggaaga fur.', 'book', 'Open your book.', "Ouvre ton livre.")),
    (7, sell(None, 'Galley i sii.', 'corn', 'ugo', ['pepper', 'yam', 'plantain'], "After school, at Hodan's stall.", "Après l'école, à l'étal de Hodan.")),
    (10, sell(None, 'Lacagta qaado.', 'money', 'ugo', ['corn', 'pepper', 'yam'], 'Take the money.', "Prends l'argent.")),
    (12, count(None, 'Saddex moos i sii.', 3, 'elder', 'plantain', 'Three bananas.', "Trois bananes.")),
    (15, cook(None, 'Xaabo i keen.', 'wood', 'woman', ['salt', 'water', 'plate'], 'Home: the fire needs firewood.', "À la maison : le feu a besoin de bois.")),
    (17, count(None, 'Afar baan nahay. Afar saxan i keen.', 4, 'woman', 'plate', '"Afar baan nahay" = we are four.', "« Afar baan nahay » = nous sommes quatre.", scene='kitchen')),
    (20, cook(None, 'Kaalay wax cun! Qaado, fadhiiso.', 'eat', 'woman', ['sit', 'stand', 'water'], 'Dinner: come and eat!', "Le dîner : viens manger !")),
], [A1, A2, A3, A4])

A7 = boss('so-k3a7-',
          m(None, 'The school test. The teacher: "Kow ilaa toban tiri." What must you do?', "L'épreuve de l'école. L'enseignant : « Kow ilaa toban tiri. » Que dois-tu faire ?",
            'Count from one to ten', ['Count from one to ten', 'Write your name', 'Go home', 'Sit down'],
            ['Compter de un à dix', 'Écrire ton nom', 'Rentrer', "T'asseoir"],
            ex='"Tiri" = count, "kow ilaa toban" = one to ten.', exf="« Tiri » = compte, « kow ilaa toban » = de un à dix.",
            talk=talk('elder', 'Kow ilaa toban tiri.', False, 'Waa fiican!')),
          m(None, 'The teacher: "Arday wanaagsan baad tahay!" What are you?', "L'enseignant : « Arday wanaagsan baad tahay ! » Que es-tu ?", 'A good student',
            ['A good student', 'A late student', 'A teacher', 'A trader'], ['Un bon élève', 'Un élève en retard', 'Un enseignant', 'Un commerçant'],
            ex='"Arday wanaagsan" = a good student: your title for this stage!', exf="« Arday wanaagsan » = un bon élève : ton titre !",
            talk=talk('elder', 'Arday wanaagsan baad tahay!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('so-k3a-1', 'Dugsiga: at school', "Dugsiga : à l'école", A1),
      ('so-k3a-2', "Hodan's food stall", "L'étal de Hodan", A2),
      ('so-k3a-3', 'Jikada: in the kitchen', 'Jikada : dans la cuisine', A3),
      ('so-k3a-4', 'Tiri: counting to ten', "Tiri : compter jusqu'à dix", A4),
      ('so-k3a-5', 'Revision: the school chest', "Révision : le coffre de l'école", A5),
      ('so-k3a-6', 'School, stall and home: a full day', "L'école, l'étal et la maison : une journée", A6),
      ('so-k3a-7', 'The school test', "L'épreuve de l'école", A7)]

# ══ Section 2: in the classroom (Igbo: read / write, listen, I don't understand, school things) ══
A = 'so-k3b1-'
B1 = topic(A, [
    ('Akhri', 'Read', 'Lis', None, None),
    ('Qor', 'Write', 'Écris', None, None),
    ('Bar', 'Teach; learn (baro)', 'Enseigne ; apprends (baro)', '"Bar" = teach; "baro" = learn..', "« Bar » = enseigner ; « baro » = apprendre."),
    ('Xaraf', 'Letter (of the alphabet)', "Lettre (de l'alphabet)", None, None),
    ('Qalin', 'Pen, pencil', 'Stylo, crayon', None, None),
    ('Cashar', 'Lesson', 'Leçon', None, None),
], [
    (1, m(None, 'The teacher says "Buugga akhri." What must you do?', "L'enseignant dit « Buugga akhri. » Que dois-tu faire ?", 'Read the book',
          ['Read the book', 'Close the book', 'Write a letter', 'Go home'], ['Lire le livre', 'Fermer le livre', 'Écrire une lettre', 'Rentrer'],
          ex='"Akhri" = read; "buugga" = the book.', exf="« Akhri » = lis ; « buugga » = le livre.")),
    (4, school(None, 'Buuggaaga fur, akhri.', 'book', 'Open your book and read.', "Ouvre ton livre et lis.")),
    (8, school(None, 'Magacaaga qor.', 'write', '"Magacaaga qor" = write your name.', "« Magacaaga qor » = écris ton nom.", board='clean')),
    (12, m(None, 'Hodan: "Af Soomaali ayaan baranayaa." What is she doing?', 'Hodan : « Af Soomaali ayaan baranayaa. » Que fait-elle ?', 'Learning Somali',
           ['Learning Somali', 'Cooking', 'Selling maize', 'Sleeping'], ['Elle apprend le somali', 'Elle cuisine', 'Elle vend du maïs', 'Elle dort'],
           ex='"Af Soomaali" = the Somali language (af = mouth, language); "baranayaa" = I am learning.',
           exf="« Af Soomaali » = la langue somalie (af = bouche, langue) ; « baranayaa » = j'apprends.",
           talk=talk('woman', 'Af Soomaali ayaan baranayaa!', True))),
    (16, m(None, 'You need something to write with. What do you ask for?', "Il te faut de quoi écrire. Que demandes-tu ?", 'Qalin', ['Qalin', 'Kubbad', 'Moos', 'Xaabo'])),
])

A = 'so-k3b2-'
B2 = topic(A, [
    ('Dhegeysta', 'Listen (all of you)', 'Écoutez', '"-a" at the end = all of you: dhegayso = listen, dhegeysta = listen, everyone.', "« -a » à la fin = vous tous : dhegayso = écoute, dhegeysta = écoutez."),
    ('Aamusa', 'Be quiet (all of you)', 'Taisez-vous', '"Aamus" = be silent; "aamusa" = be silent, all of you.', "« Aamus » = tais-toi ; « aamusa » = taisez-vous."),
    ('Kaca', 'Stand up (all of you)', 'Levez-vous', None, None),
    ('Fadhiista', 'Sit down (all of you)', 'Asseyez-vous', None, None),
    ('Si fiican baad u samayseen', 'Well done (all of you)', 'Bravo (à tous)', '"Si fiican" = well, "baad u samayseen" = you (all) did it.', "« Si fiican » = bien, « baad u samayseen » = vous l'avez fait."),
    ('Si fiican baad u samaysay', 'Well done (to one)', 'Bravo (à un seul)', None, None),
], [
    (1, m(None, 'The class is noisy. The teacher says "Aamusa!" What does he want?', "La classe est bruyante. L'enseignant dit « Aamusa ! » Que veut-il ?", 'Silence',
          ['Silence', 'Food', 'Music', 'A story'], ['Le silence', 'À manger', 'De la musique', 'Une histoire'])),
    (5, school(None, 'Kaca!', 'stand', 'Stand up, everyone.', "Levez-vous, tout le monde.")),
    (9, school(None, 'Fadhiista.', 'sit', 'Sit down, everyone.', "Asseyez-vous, tout le monde.", seated=False)),
    (13, m(None, 'You answer well. The teacher says "Si fiican baad u samaysay!" What do you answer?', "Tu réponds bien. L'enseignant dit « Si fiican baad u samaysay ! » Que réponds-tu ?", 'Mahadsanid, macallin',
           ['Mahadsanid, macallin', 'Si fiican baad u samaysay', 'Maya', 'Iga raali ahaw'], talk=talk('elder', 'Si fiican baad u samaysay!', True, 'Mahadsanid, macallin!'))),
    (17, school(None, 'Dhegeysta! Sabuuradda tilmaan.', 'point', 'Listen, and point at the board.', "Écoutez, et montre le tableau.")),
])

A = 'so-k3b3-'
B3 = topic(A, [
    ('Ma aqaan', "I don't know", 'Je ne sais pas', '"Waan aqaan" = I know; "ma aqaan" = I do not know (ma = not).', "« Waan aqaan » = je sais ; « ma aqaan » = je ne sais pas (ma = ne ... pas)."),
    ('Waan aqaan', 'I know', 'Je sais', None, None),
    ('Ma fahmin', "I don't understand", 'Je ne comprends pas', None, None),
    ("Su'aal baan qabaa", 'I have a question', "J'ai une question", '"Su\'aal" = a question, "baan qabaa" = I have.', "« Su'aal » = une question, « baan qabaa » = j'ai."),
    ('Mar kale dheh', 'Say it again', 'Redis-le', '"Mar kale" = another time, "dheh" = say.', "« Mar kale » = une autre fois, « dheh » = dis."),
    ('Tartiib', 'Slowly', 'Doucement', None, None),
], [
    (2, m(None, 'The teacher asks a hard question. You have no idea. What do you say?', "L'enseignant pose une question difficile. Tu n'en sais rien. Que dis-tu ?", 'Ma aqaan',
          ['Ma aqaan', 'Waan aqaan', 'Si fiican baad u samaysay', 'Mahadsanid'])),
    (6, m(None, 'You put up your hand to ask something. What do you say?', 'Tu lèves la main pour demander quelque chose. Que dis-tu ?', "Macallin, su'aal baan qabaa",
          ["Macallin, su'aal baan qabaa", 'Macallin, is arag', 'Macallin, habeen wanaagsan', 'Macallin, qaado'])),
    (10, m(None, 'The teacher speaks too fast. What do you say?', "L'enseignant parle trop vite. Que dis-tu ?", 'Fadlan, tartiib mar kale dheh',
           ['Fadlan, tartiib mar kale dheh', 'Ma aqaan', 'Si fiican baad u samaysay', 'Aamusa'])),
    (14, ty(None, 'Tell the teacher you do not understand.', "Dis à l'enseignant que tu ne comprends pas.", 'Ma fahmin')),
    (18, m(None, 'Now you know the answer. What do you say?', 'Maintenant tu connais la réponse. Que dis-tu ?', 'Waan aqaan', ['Waan aqaan', 'Ma aqaan', 'Ma fahmin', 'Mar kale dheh'])),
])

A = 'so-k3b4-'
B4 = topic(A, [
    ('Qalin ma haysaa?', 'Do you have a pen?', 'As-tu un stylo ?', '"Ma haysaa?" = do you have? "Ma" at the start makes a yes / no question.', "« Ma haysaa ? » = as-tu ? « Ma » au début pose une question oui / non."),
    ('Waan haystaa', 'I have it', "Je l'ai", None, None),
    ('Ma haysto', "I don't have (any)", "Je n'en ai pas", None, None),
    ('I amaahi', 'Lend me', 'Prête-moi', None, None),
    ('Miis', 'Table, desk', 'Table, bureau', None, None),
    ('Nasasho', 'Break, rest', 'Récréation, repos', '"Nasasho" = rest: "waqtiga nasashada" = break time.', "« Nasasho » = repos : « waqtiga nasashada » = la récréation."),
], [
    (1, m(None, 'Cabdi: "Qalin ma haysaa?" What does he ask?', 'Cabdi : « Qalin ma haysaa ? » Que demande-t-il ?', 'Do you have a pen?',
          ['Do you have a pen?', 'Is this your book?', 'Where is the school?', 'Are you hungry?'],
          ['As-tu un stylo ?', "C'est ton livre ?", "Où est l'école ?", 'As-tu faim ?'], talk=talk('ugo', 'Qalin ma haysaa?', False, 'Haa, waan haystaa!'))),
    (5, m(None, 'You have no pen. What do you answer?', "Tu n'as pas de stylo. Que réponds-tu ?", 'Maya, ma haysto',
          ['Maya, ma haysto', 'Haa, waan haystaa', 'Waan aqaan', 'Si fiican baad u samaysay'])),
    (9, m(None, 'Hodan: "Qalinkaaga i amaahi." What does she want?', "Hodan : « Qalinkaaga i amaahi. » Que veut-elle ?", 'To borrow your pen',
          ['To borrow your pen', 'To buy your book', 'To sit at your desk', 'To go home'],
          ['Emprunter ton stylo', 'Acheter ton livre', "S'asseoir à ton bureau", 'Rentrer'])),
    (13, school(None, 'Waa waqtiga nasashada! Boorsadaada qaado.', 'bag', 'Break time has come: take your bag.', "C'est la récréation : prends ton sac.")),
    (17, school(None, 'Fadlan, sabuuradda tirtir.', 'erase', 'Wipe the board, please.', "Efface le tableau, s'il te plaît.")),
])

B5 = revision('so-k3b5-', [B1, B2, B3, B4])

B6 = day('so-k3b6-', [
    (1, school(None, 'Dhegeysta! Kaca!', 'stand', 'Listen: stand up!', "Écoutez : levez-vous !")),
    (4, school(None, 'Fadhiista, buugaagtiinna fura.', 'book', 'Sit and open your books ("fura" = open, all of you).', "Asseyez-vous et ouvrez vos livres (« fura » = ouvrez).")),
    (7, m(None, 'Hodan has no pen. What does she ask you?', "Hodan n'a pas de stylo. Que te demande-t-elle ?", 'Qalin i amaahi',
          ['Qalin i amaahi', 'Aamusa', 'Si fiican baad u samaysay', 'Ma aqaan'])),
    (10, school(None, 'Magacaaga ku qor sabuuradda.', 'write', 'Write your name on the board.', "Écris ton nom au tableau.", board='clean')),
    (13, m(None, 'The teacher: "Si fiican baad u samaysay!" You answer:', "L'enseignant : « Si fiican baad u samaysay ! » Tu réponds :", 'Mahadsanid', ['Mahadsanid', 'Si fiican baad u samaysay', 'Iga raali ahaw', 'Maya'])),
    (16, school(None, 'Waa waqtiga nasashada! Boorsadaada qaado.', 'bag', 'Break time: take your bag.', "La récré : prends ton sac.")),
], [B1, B2, B3, B4])

B7 = boss('so-k3b7-',
          m(None, 'The classroom test. The teacher asks a word you do not know. Best answer?', "L'épreuve de la classe. L'enseignant demande un mot que tu ne connais pas. Meilleure réponse ?",
            'Ma aqaan, mar kale dheh', ['Ma aqaan, mar kale dheh', 'Si fiican baad u samaysay', 'Aamusa', 'Is arag'], talk=talk('elder', 'Waa maxay qodax?', False)),
          m(None, 'The teacher smiles: "Si fiican baad wax u baratay!" What does he say?', "L'enseignant sourit : « Si fiican baad wax u baratay ! » Que dit-il ?", 'You learned well!',
            ['You learned well!', 'You are late!', 'Go home!', 'Be quiet!'], ['Tu as bien appris !', 'Tu es en retard !', 'Rentre !', 'Tais-toi !'],
            talk=talk('elder', 'Si fiican baad wax u baratay!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('so-k3b-1', 'Akhri, qor: read and write', 'Akhri, qor : lire et écrire', B1),
      ('so-k3b-2', 'Dhegeysta! Aamusa! Class commands', 'Dhegeysta ! Aamusa ! Les ordres de la classe', B2),
      ('so-k3b-3', 'Ma aqaan: when you do not know', 'Ma aqaan : quand tu ne sais pas', B3),
      ('so-k3b-4', 'Qalin ma haysaa? School things', "Qalin ma haysaa ? Les affaires d'école", B4),
      ('so-k3b-5', 'Revision: the classroom chest', 'Révision : le coffre de la classe', B5),
      ('so-k3b-6', 'A school day', "Une journée d'école", B6),
      ('so-k3b-7', 'The classroom test', "L'épreuve de la classe", B7)]

# ══ Section 3: numbers 11-20 and age (Igbo: counting up at the stall, afọ ole ka ị dị?, prices) ══
A = 'so-k3c1-'
C1 = topic(A, [
    ('Kow iyo toban', 'Eleven', 'Onze', '"Kow iyo toban" = one and ten: eleven. "Iyo" = and.', "« Kow iyo toban » = un et dix : onze. « Iyo » = et."),
    ('Laba iyo toban', 'Twelve', 'Douze', None, None),
    ('Saddex iyo toban', 'Thirteen', 'Treize', None, None),
    ('Afar iyo toban', 'Fourteen', 'Quatorze', None, None),
    ('Shan iyo toban', 'Fifteen', 'Quinze', None, None),
    ('Siddeed', 'Eight', 'Huit', None, None),
], [
    (1, m(None, 'How is "eleven" made in Somali?', 'Comment se forme « onze » en somali ?', 'One and ten: kow iyo toban',
          ['One and ten: kow iyo toban', 'Two fives', 'A new word', 'Twenty minus nine'], ['Un et dix : kow iyo toban', 'Deux cinq', 'Un mot nouveau', 'Vingt moins neuf'])),
    (5, count(None, 'Siddeed moos i sii.', 8, 'woman', 'plantain', '"Siddeed" = eight.', "« Siddeed » = huit.")),
    (9, count(None, 'Sagaal moos, fadlan.', 9, 'elder', 'plantain', '"Sagaal" = nine.', "« Sagaal » = neuf.")),
    (13, m(None, 'What is "laba iyo toban"?', "Que vaut « laba iyo toban » ?", '12', ['12', '2', '20', '11'])),
    (17, count(None, 'Toban saxan i keen.', 10, 'woman', 'plate', 'Ten plates: a big family!', "Dix assiettes : une grande famille !", scene='kitchen')),
])

A = 'so-k3c2-'
C2 = topic(A, [
    ('Lix iyo toban', 'Sixteen', 'Seize', None, None),
    ('Toddoba iyo toban', 'Seventeen', 'Dix-sept', None, None),
    ('Siddeed iyo toban', 'Eighteen', 'Dix-huit', None, None),
    ('Sagaal iyo toban', 'Nineteen', 'Dix-neuf', None, None),
    ('Labaatan', 'Twenty', 'Vingt', None, None),
    ('Dhammaanteen', 'All of us', 'Nous tous', None, None),
    ('Tiro', 'Number', 'Nombre', None, None),
], [
    (2, m(None, 'Which number is "labaatan"?', 'Quel nombre est « labaatan » ?', '20', ['20', '12', '2', '10'])),
    (6, m(None, 'Count on: shan iyo toban, lix iyo toban, ...?', 'Continue : shan iyo toban, lix iyo toban, ... ?', 'Toddoba iyo toban',
          ['Toddoba iyo toban', 'Afar iyo toban', 'Labaatan', 'Kow iyo toban'])),
    (10, m(None, 'Hodan has 19 oranges. How does she say 19?', 'Hodan a 19 oranges. Comment dit-elle 19 ?', 'Sagaal iyo toban',
           ['Sagaal iyo toban', 'Siddeed iyo toban', 'Sagaal', 'Labaatan'])),
    (14, m(None, 'Cabdi counts 20 mangoes on the tree. How does he say 20?', "Cabdi compte 20 mangues sur l'arbre. Comment dit-il 20 ?", 'Labaatan',
           ['Labaatan', 'Laba iyo toban', 'Laba', 'Toban'])),
    (18, m(None, '"Dhammaanteen, labaatan baan nahay." How many are you?', '« Dhammaanteen, labaatan baan nahay. » Combien êtes-vous ?', '20', ['20', '12', '10', '2'],
           ex='"Dhammaanteen" = all of us, "... baan nahay" = we are ....', exf="« Dhammaanteen » = nous tous, « ... baan nahay » = nous sommes ....")),
])

A = 'so-k3c3-'
C3 = topic(A, [
    ('Immisa jir baad tahay?', 'How old are you?', 'Quel âge as-tu ?', '"Immisa jir" = how many years old, "baad tahay" = are you.', "« Immisa jir » = de combien d'années, « baad tahay » = es-tu."),
    ('... jir baan ahay', 'I am ... years old', "J'ai ... ans", '"Toban jir baan ahay" = I am ten. The number comes before jir: laba iyo toban jir = 12 years old.',
     "« Toban jir baan ahay » = j'ai dix ans. Le nombre vient avant jir : laba iyo toban jir = 12 ans."),
    ('Sano', 'Year', 'Année', None, None),
    ('Ka weyn', 'Older than', 'Plus âgé que', '"Weyn" = big, old; "ka weyn" = bigger, older than.', "« Weyn » = grand, âgé ; « ka weyn » = plus grand, plus âgé que."),
    ('Ka yar', 'Younger than', 'Plus jeune que', None, None),
    ('Yar', 'Young, small', 'Jeune, petit', None, None),
], [
    (1, m(None, 'Cabdi: "Immisa jir baad tahay?" What does he ask?', 'Cabdi : « Immisa jir baad tahay ? » Que demande-t-il ?', 'How old are you?',
          ['How old are you?', 'What is your name?', 'Where do you live?', 'How much is it?'],
          ['Quel âge as-tu ?', "Comment tu t'appelles ?", 'Où habites-tu ?', 'Combien ça coûte ?'],
          talk=talk('ugo', 'Immisa jir baad tahay?', False, 'Laba iyo toban jir baan ahay!'))),
    (5, m(None, 'Cabdi: "Laba iyo toban jir baan ahay." How old is he?', 'Cabdi : « Laba iyo toban jir baan ahay. » Quel âge a-t-il ?', '12', ['12', '2', '20', '11'])),
    (9, ty(None, 'Say you are ten years old.', 'Dis que tu as dix ans.', 'Toban jir baan ahay')),
    (13, m(None, 'Hodan is 14, Cabdi 12. Who is older?', 'Hodan a 14 ans, Cabdi 12. Qui est le plus âgé ?', 'Hodan', ['Hodan', 'Cabdi', 'Both', 'Nobody'],
           ['Hodan', 'Cabdi', 'Les deux', 'Personne'], ex='"Hodan waa ka weyn tahay Cabdi" = Hodan is older than Cabdi. Cabdi is "ka yar", younger.',
           exf="« Hodan waa ka weyn tahay Cabdi » = Hodan est plus âgée que Cabdi. Cabdi est « ka yar », plus jeune.")),
    (17, m(None, 'Awoowe Nuur: "Toddobaatan jir baan ahay." Is he young?', 'Awoowe Nuur : « Toddobaatan jir baan ahay. » Est-il jeune ?', 'No, he is 70',
           ['No, he is 70', 'Yes, he is 7', 'Yes, he is 17', 'No, he is 20'], ['Non, il a 70 ans', 'Oui, il a 7 ans', 'Oui, il a 17 ans', 'Non, il a 20 ans'],
           ex='"Toddobaatan" = seventy (toddoba = seven, -aatan = tens).', exf="« Toddobaatan » = soixante-dix (toddoba = sept, -aatan = dizaines).")),
])

A = 'so-k3c4-'
C4 = topic(A, [
    ('Dhalasho', 'Birth, birthday', 'Naissance, anniversaire', '"Dhalasho" = birth; "maalinta dhalashada" = the birthday.', "« Dhalasho » = naissance ; « maalinta dhalashada » = l'anniversaire."),
    ('Dhalasho wanaagsan', 'Happy birthday', 'Joyeux anniversaire', None, None),
    ('Cimrigaagu ha raago', 'May your life be long', 'Longue vie à toi', '"Cimri" = a lifetime, "ha raago" = may it last long: the blessing for a birthday.', "« Cimri » = une vie, « ha raago » = qu'elle dure longtemps : la bénédiction pour un anniversaire."),
    ('Ilaahay ha ku barakeeyo', 'God bless you', 'Que Dieu te bénisse', None, None),
    ('Hadiyad', 'Gift', 'Cadeau', None, None),
    ('Farxad', 'Joy', 'Joie', None, None),
    ('Maanta waa dhalashadayda', 'Today is my birthday', "Aujourd'hui c'est mon anniversaire", None, None),
], [
    (1, m(None, 'Hodan: "Maanta waa dhalashadayda!" What do you say?', "Hodan : « Maanta waa dhalashadayda ! » Que dis-tu ?", 'Dhalasho wanaagsan!',
          ['Dhalasho wanaagsan!', 'Is arag!', 'Iga raali ahaw!', 'Aamusa!'], talk=talk('woman', 'Maanta waa dhalashadayda!', True, 'Mahadsanid!'))),
    (5, m(None, 'You give Hodan a present. What is it called?', 'Tu offres un cadeau à Hodan. Comment ça se dit ?', 'Hadiyad', ['Hadiyad', 'Farxad', 'Sano', 'Tiro'])),
    (9, m(None, 'Hodan is 13 today. How does she say it?', "Hodan a 13 ans aujourd'hui. Comment le dit-elle ?", 'Saddex iyo toban jir baan ahay',
          ['Saddex iyo toban jir baan ahay', 'Saddex jir baan ahay', 'Soddon jir baan ahay', 'Toban jir baan ahay'])),
    (13, cook(None, 'Cuntada keen, waa farxad!', 'food', 'woman', ['plate', 'wood', 'pepper'], 'A birthday meal: bring the food ("waa farxad" = it is a joy).',
              "Un repas d'anniversaire : apporte le repas (« waa farxad » = c'est la joie).")),
    (17, ty(None, 'Wish Hodan a long life for her birthday.', 'Souhaite longue vie à Hodan pour son anniversaire.', 'Cimrigaagu ha raago')),
])

C5 = revision('so-k3c5-', [C1, C2, C3, C4])

C6 = day('so-k3c6-', [
    (1, m(None, "Hodan's birthday party. Cabdi asks her \"Immisa jir baad tahay?\" She is 13. What does she say?", "La fête de Hodan. Cabdi lui demande « Immisa jir baad tahay ? » Elle a 13 ans. Que dit-elle ?",
          'Saddex iyo toban jir baan ahay', ['Saddex iyo toban jir baan ahay', 'Lix iyo toban jir baan ahay', 'Labaatan jir baan ahay', 'Ma aqaan'])),
    (5, count(None, 'Toban saxan i keen.', 10, 'woman', 'plate', 'Ten plates for the party.', "Dix assiettes pour la fête.", scene='kitchen')),
    (9, count(None, 'Siddeed moos i sii.', 8, 'woman', 'plantain', 'Eight bananas for the party.', "Huit bananes pour la fête.")),
    (13, m(None, 'Everyone blesses Hodan. What do they say?', "Tout le monde bénit Hodan. Que disent-ils ?", 'Cimrigaagu ha raago',
           ['Cimrigaagu ha raago', 'Is arag', 'Habeen wanaagsan', 'Iga raali ahaw'])),
    (17, m(None, '20 friends come. How many?', '20 amis viennent. Combien ?', 'Labaatan', ['Labaatan', 'Laba iyo toban', 'Toban', 'Shan iyo toban'])),
], [C1, C2, C3, C4])

C7 = boss('so-k3c7-',
          m(None, 'The numbers test. The teacher writes 15. What is it?', "L'épreuve des nombres. L'enseignant écrit 15. Qu'est-ce que c'est ?", 'Shan iyo toban',
            ['Shan iyo toban', 'Afar iyo toban', 'Shan', 'Labaatan'], talk=talk('elder', 'Tirodan waa maxay?', False)),
          m(None, 'The teacher: "Tirinta waad taqaannaa!" What does he say?', "L'enseignant : « Tirinta waad taqaannaa ! » Que dit-il ?", 'You know how to count!',
            ['You know how to count!', 'You are hungry!', 'Go home!', 'Close the book!'], ['Tu sais compter !', 'Tu as faim !', 'Rentre !', 'Ferme le livre !'],
            ex='"Tirinta" = counting, "waad taqaannaa" = you know.', exf="« Tirinta » = le comptage, « waad taqaannaa » = tu sais.", talk=talk('elder', 'Tirinta waad taqaannaa!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('so-k3c-1', 'Kow iyo toban: numbers 8-15', 'Kow iyo toban : les nombres 8-15', C1),
      ('so-k3c-2', 'Labaatan: numbers to twenty', "Labaatan : les nombres jusqu'à vingt", C2),
      ('so-k3c-3', 'Immisa jir baad tahay? How old are you?', 'Immisa jir baad tahay ? Quel âge as-tu ?', C3),
      ('so-k3c-4', 'Dhalasho: birthdays', 'Dhalasho : les anniversaires', C4),
      ('so-k3c-5', 'Revision: the numbers chest', 'Révision : le coffre des nombres', C5),
      ('so-k3c-6', "Hodan's birthday", "L'anniversaire de Hodan", C6),
      ('so-k3c-7', 'The numbers test', "L'épreuve des nombres", C7)]

if __name__ == '__main__':
    lk.write(START, END, 3, {1: S1, 2: S2, 3: S3})
