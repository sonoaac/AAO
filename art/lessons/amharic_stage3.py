"""Amharic stage 3, school + Meron's food stall + Emama's kitchen: 3 sections x 7 lessons (12/17, notes/amharic-plan.md).
Mirrors IGBO / MOORE stage 3 lesson for lesson:
  1 School, food and counting (classroom acts with the መምህር, Meron's stall, Emama's ወጥ ቤት, counting 6-10)
  2 In the classroom (ማንበብ / መጻፍ, ተነሱ! ተቀመጡ! አዳምጡ! ዝም በሉ!, አላውቅም / አልገባኝም, school things)
  3 Numbers 11-20 and age (አስራ + unit, ሃያ, ዕድሜ, መልካም ልደት)
Commands to ONE person use the polite form (ይቀመጡ); the teacher's commands to the whole class use the plural (ተቀመጡ):
in Amharic the polite singular and the plural are different words. Numbers come BEFORE the thing: ሁለት ሙዝ.
Words checked with Downloads/Afroslang_tests/amharic_dict/amdict.py (notes/amharic-dictionary-check.md). The age question
is built from ዕድሜ + ስንት + ነው (FSI words, and the Preply pattern "ዕድሜዬ ___ ነው"): native review.
Run AFTER amharic_stage2.py:  python art/lessons/amharic_stage3.py"""
import importlib.util
from pathlib import Path

_here = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('lk', _here / 'amharic_kit.py')
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
m, ty, talk = lk.m, lk.ty, lk.talk
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
START, END = '  // >>> stage-3 (art/lessons/amharic_stage3.py)', '  // <<< stage-3'

# the scene helpers are language-free (labels must match SCHOOL_ACTIONS / FOOD_ACTIONS / KITCHEN_ACTIONS): borrow Somali's
_so = importlib.util.spec_from_file_location('so3', _here / 'somali_stage3.py')
so3 = importlib.util.module_from_spec(_so); _so.loader.exec_module(so3)
for _f in (so3.school, so3.sell, so3.cook, so3.count):
    _f.__globals__.update(m=m, WHO=lk.WHO)
school, sell, cook, count = so3.school, so3.sell, so3.cook, so3.count

# ══ Section 1: school, food and counting ══
A = 'am-k3a1-'
A1 = topic(A, [
    ('መምህር', 'Teacher', 'Enseignant', '"መምህር" = a (man) teacher; a woman teacher is "መምህርት".', "« መምህር » = un enseignant ; une enseignante = « መምህርት »."),
    ('ተማሪ', 'Pupil, student', 'Élève', '"ተማሪ" comes from "መማር" = to learn: the one who learns.', "« ተማሪ » vient de « መማር » = apprendre : celui qui apprend."),
    ('ቦርሳ', 'Bag', 'Sac', None, None),
    ('ሰሌዳ', 'Board, blackboard', 'Tableau', None, None),
    ('መጽሐፍ', 'Book', 'Livre', None, None),
    ('ትምህርት ቤት', 'School', 'École', '"ትምህርት" = learning, lesson; "ቤት" = house: the house of learning.', "« ትምህርት » = enseignement, leçon ; « ቤት » = maison : la maison du savoir."),
    ('ጠመኔ', 'Chalk', 'Craie', None, None),
], [
    (1, school(None, 'ተነሱ!', 'stand', 'Class starts: "ተነሱ!" = stand up (all of you). Tap yourself.',
               "La classe commence : « ተነሱ ! » = levez-vous. Touche-toi.")),
    (3, m(None, 'The class greets the teacher in the morning. What do they say?', "La classe salue l'enseignant le matin. Que dit-elle ?",
          'እንደምን አደሩ፣ መምህር', ['እንደምን አደሩ፣ መምህር', 'ደህና እደሩ፣ መምህር', 'መልካም ልደት', 'ቆሎ ይውሰዱ'],
          ex='The class stands and greets the teacher together with the polite morning greeting.',
          exf="La classe se lève et salue l'enseignant ensemble avec la salutation polie du matin.")),
    (5, school(None, 'ተቀመጡ።', 'sit', '"ተቀመጡ" = sit down (all of you). Tap your bench.', "« ተቀመጡ » = asseyez-vous. Touche ton banc.", seated=False)),
    (8, school(None, 'ቦርሳዎን ይያዙ።', 'bag', '"ቦርሳዎን" = your bag, "ይያዙ" = take, hold.', "« ቦርሳዎን » = votre sac, « ይያዙ » = prenez.")),
    (11, school(None, 'ሰሌዳውን ያሳዩ።', 'point', '"ያሳዩ" = show; "ሰሌዳውን" = the board.', "« ያሳዩ » = montrez ; « ሰሌዳውን » = le tableau.")),
    (14, school(None, 'ሰሌዳውን ያጥፉ።', 'erase', '"ያጥፉ" = wipe off, erase (and switch off a light). Fetch the duster.', "« ያጥፉ » = effacez (et éteignez une lampe). Va chercher la brosse.")),
    (17, school(None, 'ስምዎን በሰሌዳው ላይ ይጻፉ።', 'write', '"ይጻፉ" = write, "ስምዎን" = your name, "በሰሌዳው ላይ" = on the board.',
                "« ይጻፉ » = écrivez, « ስምዎን » = votre nom, « በሰሌዳው ላይ » = sur le tableau.", board='clean')),
    (20, school(None, 'መጽሐፍዎን ይክፈቱ።', 'book', '"መጽሐፍዎን ይክፈቱ" = open your book.', "« መጽሐፍዎን ይክፈቱ » = ouvrez votre livre.")),
])

A = 'am-k3a2-'
A2 = topic(A, [
    ('በቆሎ', 'Corn, maize', 'Maïs', '"በቆሎ" = maize; roasted cobs are sold by the road.', "« በቆሎ » = maïs ; on vend des épis grillés au bord de la route."),
    ('ቃሪያ', 'Green chili pepper', 'Piment vert', '"ቃሪያ" = the fresh chili; "በርበሬ" = the red spice mix.', "« ቃሪያ » = le piment frais ; « በርበሬ » = le mélange d'épices rouge."),
    ('ሙዝ', 'Banana, plantain', 'Banane', None, None),
    ('ገንዘብ', 'Money', 'Argent', None, None),
    ('ምግብ', 'Food', 'Nourriture', None, None),
    ('ዋጋው ስንት ነው?', 'How much is it?', 'Combien ça coûte ?', '"ዋጋው" = the price, "ስንት ነው" = how much is it.', "« ዋጋው » = le prix, « ስንት ነው » = c'est combien."),
    ('ቦዬ', 'Yam', 'Igname', None, None),
], [
    (1, sell(None, 'በቆሎ ይስጡኝ።', 'corn', 'woman', ['pepper', 'yam', 'plantain'],
             '"በቆሎ ይስጡኝ" = give me maize.', "« በቆሎ ይስጡኝ » = donnez-moi du maïs.")),
    (4, sell(None, 'ቃሪያ ይስጡኝ።', 'pepper', 'ugo', ['corn', 'yam', 'money'], '"ቃሪያ" = green chili.', "« ቃሪያ » = piment vert.")),
    (7, sell(None, 'ሙዝ እፈልጋለሁ።', 'plantain', 'elder', ['corn', 'pepper', 'yam'],
             '"እፈልጋለሁ" = I want, "ሙዝ" = banana, plantain.', "« እፈልጋለሁ » = je veux, « ሙዝ » = banane.")),
    (10, sell(None, 'ገንዘቡን ይውሰዱ።', 'money', 'woman', ['corn', 'plantain', 'yam'], '"ገንዘቡን ይውሰዱ" = take the money.', "« ገንዘቡን ይውሰዱ » = prenez l'argent.")),
    (13, sell(None, 'ቦዬ ይስጡኝ፣ ልጄ።', 'yam', 'elder', ['pepper', 'plantain', 'money'], '"ቦዬ" = yam. "ልጄ" = my child.',
              "« ቦዬ » = igname. « ልጄ » = mon enfant.")),
    (16, m(None, 'A customer asks "ዋጋው ስንት ነው?" What does she want to know?', 'Une cliente demande « ዋጋው ስንት ነው ? » Que veut-elle savoir ?', 'The price',
           ['The price', 'Your name', 'The time', 'The way home'], ['Le prix', 'Ton nom', "L'heure", 'Le chemin de la maison'],
           ex='"ዋጋው ስንት ነው?" = how much is it? Prices are in birr (ብር).', exf="« ዋጋው ስንት ነው ? » = combien ? Les prix sont en birr (ብር).",
           talk=talk('woman', 'ዋጋው ስንት ነው?', False, 'አስር ብር!'))),
    (19, sell(None, 'አመሰግናለሁ! ገንዘቡን ይውሰዱ።', 'money', 'ugo', ['corn', 'pepper', 'yam'], 'Last customer: take the money. Well done at the stall!',
              "Dernier client : prends l'argent. Bravo à l'étal !")),
])

A = 'am-k3a3-'
A3 = topic(A, [
    ('እንጨት', 'Firewood, wood', 'Bois', None, None),
    ('ጨው', 'Salt', 'Sel', None, None),
    ('ሳህን', 'Plate, dish', 'Assiette', '"ሳህን" = a plate; "ሳህኖቹ" = the plates.', "« ሳህን » = une assiette ; « ሳህኖቹ » = les assiettes."),
    ('ወጥ ቤት', 'Kitchen', 'Cuisine', '"ወጥ" = stew, "ቤት" = house: the stew house.', "« ወጥ » = ragoût, « ቤት » = maison : la maison du ragoût."),
    ('እሳት', 'Fire', 'Feu', None, None),
    ('ምግቡ በሰለ', 'The food is cooked', 'Le repas est cuit', '"በሰለ" = it is cooked, it is ripe.', "« በሰለ » = c'est cuit, c'est mûr."),
    ('ይምጡ ይብሉ', 'Come and eat', 'Venez manger', '"ይምጡ" = come, "ይብሉ" = eat (polite).', "« ይምጡ » = venez, « ይብሉ » = mangez."),
], [
    (1, cook(None, 'እንጨት ያምጡ።', 'wood', 'woman', ['salt', 'water', 'plate'], '"እንጨት ያምጡ" = bring firewood, for the fire.', "« እንጨት ያምጡ » = apportez du bois, pour le feu.")),
    (4, cook(None, 'ጨው ያምጡ።', 'salt', 'woman', ['pepper', 'wood', 'food'], '"ጨው" = salt.', "« ጨው » = sel.")),
    (7, cook(None, 'ቃሪያ ያምጡ።', 'pepper', 'woman', ['salt', 'water', 'stand'], '"ቃሪያ" = chili: for the ወጥ (stew).', "« ቃሪያ » = piment : pour le ወጥ (ragoût).")),
    (10, cook(None, 'ውሃ ያምጡ።', 'water', 'ugo', ['wood', 'plate', 'sit'], '"ውሃ" = water.', "« ውሃ » = eau.")),
    (13, cook(None, 'ሳህኖቹን ያምጡ።', 'plate', 'woman', ['food', 'salt', 'water'], '"ሳህኖቹን" = the plates.', "« ሳህኖቹን » = les assiettes.")),
    (16, cook(None, 'ምግቡ በሰለ። ያምጡት።', 'food', 'woman', ['plate', 'wood', 'pepper'], '"ምግቡ በሰለ" = the food is cooked; "ያምጡት" = bring it.',
              "« ምግቡ በሰለ » = le repas est cuit ; « ያምጡት » = apportez-le.")),
    (19, cook(None, 'ይምጡ ይብሉ! ይውሰዱና ይቀመጡ።', 'eat', 'woman', ['sit', 'stand', 'water'], '"ይምጡ ይብሉ" = come and eat; "ይውሰዱና ይቀመጡ" = take it and sit.',
              "« ይምጡ ይብሉ » = venez manger ; « ይውሰዱና ይቀመጡ » = prenez-le et asseyez-vous.")),
])

A = 'am-k3a4-'
A4 = topic(A, [
    ('ስድስት', 'Six', 'Six', None, None),
    ('ሰባት', 'Seven', 'Sept', None, None),
    ('ስምንት', 'Eight', 'Huit', None, None),
    ('ዘጠኝ', 'Nine', 'Neuf', None, None),
    ('አስር', 'Ten', 'Dix', None, None),
    ('ይቁጠሩ', 'Count (polite)', 'Comptez', None, None),
], [
    (2, count(None, 'ሁለት ሙዝ ይስጡኝ።', 2, 'woman', 'plantain', 'ሁለት ሙዝ = two bananas. The number comes BEFORE the thing.',
              "ሁለት ሙዝ = deux bananes. Le nombre vient AVANT la chose.")),
    (5, count(None, 'ሦስት ሙዝ።', 3, 'elder', 'plantain', 'Three bananas.', "Trois bananes.")),
    (8, count(None, 'አራት ሙዝ እፈልጋለሁ።', 4, 'ugo', 'plantain', '"አራት" = four.', "« አራት » = quatre.")),
    (11, count(None, 'አምስት ሳህን ያምጡ።', 5, 'woman', 'plate', 'Five plates for the family dinner: አምስት ሳህን.',
               "Cinq assiettes pour le dîner : አምስት ሳህን.", scene='kitchen')),
    (14, count(None, 'ስድስት ሙዝ ይስጡኝ።', 6, 'elder', 'plantain', '"ስድስት" = six.', "« ስድስት » = six.")),
    (17, count(None, 'ሰባት ሙዝ፣ ልጄ!', 7, 'ugo', 'plantain', '"ሰባት" = seven.', "« ሰባት » = sept.")),
    (20, count(None, 'አስር ሙዝ ይስጡኝ።', 10, 'woman', 'plantain', '"አስር" = ten. You can count to ten!', "« አስር » = dix. Tu sais compter jusqu'à dix !")),
])

A5 = revision('am-k3a5-', [A1, A2, A3, A4])

A6 = day('am-k3a6-', [
    (1, school(None, 'ተነሱ! እንደምን አደሩ!', 'stand', 'Morning at school: stand up for the teacher.', "Le matin à l'école : lève-toi pour l'enseignant.")),
    (4, school(None, 'መጽሐፍዎን ይክፈቱ።', 'book', 'Open your book.', "Ouvre ton livre.")),
    (7, sell(None, 'በቆሎ ይስጡኝ።', 'corn', 'ugo', ['pepper', 'yam', 'plantain'], "After school, at Meron's stall.", "Après l'école, à l'étal de Meron.")),
    (10, sell(None, 'ገንዘቡን ይውሰዱ።', 'money', 'ugo', ['corn', 'pepper', 'yam'], 'Take the money.', "Prends l'argent.")),
    (12, count(None, 'ሦስት ሙዝ ይስጡኝ።', 3, 'elder', 'plantain', 'Three bananas.', "Trois bananes.")),
    (15, cook(None, 'እንጨት ያምጡ።', 'wood', 'woman', ['salt', 'water', 'plate'], 'Home: the fire needs firewood.', "À la maison : le feu a besoin de bois.")),
    (17, count(None, 'እኛ አራት ነን። አራት ሳህን ያምጡ።', 4, 'woman', 'plate', '"እኛ አራት ነን" = we are four.', "« እኛ አራት ነን » = nous sommes quatre.", scene='kitchen')),
    (20, cook(None, 'ይምጡ ይብሉ! ይውሰዱና ይቀመጡ።', 'eat', 'woman', ['sit', 'stand', 'water'], 'Dinner: come and eat!', "Le dîner : viens manger !")),
], [A1, A2, A3, A4])

A7 = boss('am-k3a7-',
          m(None, 'The school test. The teacher: "ከአንድ እስከ አስር ይቁጠሩ።" What must you do?', "L'épreuve de l'école. L'enseignant : « ከአንድ እስከ አስር ይቁጠሩ። » Que dois-tu faire ?",
            'Count from one to ten', ['Count from one to ten', 'Write your name', 'Go home', 'Sit down'],
            ['Compter de un à dix', 'Écrire ton nom', 'Rentrer', "T'asseoir"],
            ex='"ይቁጠሩ" = count, "ከአንድ እስከ አስር" = from one up to ten.', exf="« ይቁጠሩ » = comptez, « ከአንድ እስከ አስር » = de un jusqu'à dix.",
            talk=talk('elder', 'ከአንድ እስከ አስር ይቁጠሩ።', False, 'ጎበዝ!')),
          m(None, 'The teacher: "ጎበዝ ተማሪ ነዎት!" What are you?', "L'enseignant : « ጎበዝ ተማሪ ነዎት ! » Que es-tu ?", 'A clever student',
            ['A clever student', 'A late student', 'A teacher', 'A trader'], ['Un élève doué', 'Un élève en retard', 'Un enseignant', 'Un commerçant'],
            ex='"ጎበዝ" = clever, well done; "ተማሪ" = student: your title for this stage!', exf="« ጎበዝ » = doué, bravo ; « ተማሪ » = élève : ton titre !",
            talk=talk('elder', 'ጎበዝ ተማሪ ነዎት!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('am-k3a-1', 'ትምህርት ቤት: at school', "ትምህርት ቤት : à l'école", A1),
      ('am-k3a-2', "Meron's food stall", "L'étal de Meron", A2),
      ('am-k3a-3', 'ወጥ ቤት: in the kitchen', 'ወጥ ቤት : dans la cuisine', A3),
      ('am-k3a-4', 'Counting to ten', "Compter jusqu'à dix", A4),
      ('am-k3a-5', 'Revision: the school chest', "Révision : le coffre de l'école", A5),
      ('am-k3a-6', 'School, stall and home: a full day', "L'école, l'étal et la maison : une journée", A6),
      ('am-k3a-7', 'The school test', "L'épreuve de l'école", A7)]

# ══ Section 2: in the classroom ══
A = 'am-k3b1-'
B1 = topic(A, [
    ('ማንበብ', 'To read', 'Lire', None, None),
    ('መጻፍ', 'To write', 'Écrire', None, None),
    ('መማር', 'To learn', 'Apprendre', None, None),
    ('ፊደል', 'Letter, the alphabet', "Lettre, l'alphabet", '"ፊደል" = a letter, and the whole Ge\'ez alphabet (the fidel).', "« ፊደል » = une lettre, et tout l'alphabet guèze (le fidel)."),
    ('እርሳስ', 'Pencil', 'Crayon', None, None),
    ('ደብተር', 'Exercise book', 'Cahier', None, None),
], [
    (1, m(None, 'The teacher says "መጽሐፉን ያንብቡ።" What must you do?', "L'enseignant dit « መጽሐፉን ያንብቡ። » Que dois-tu faire ?", 'Read the book',
          ['Read the book', 'Close the book', 'Write a letter', 'Go home'], ['Lire le livre', 'Fermer le livre', 'Écrire une lettre', 'Rentrer'],
          ex='"ያንብቡ" = read (polite); "መጽሐፉን" = the book.', exf="« ያንብቡ » = lisez ; « መጽሐፉን » = le livre.")),
    (4, school(None, 'መጽሐፍዎን ይክፈቱና ያንብቡ።', 'book', 'Open your book and read.', "Ouvre ton livre et lis.")),
    (8, school(None, 'ስምዎን ይጻፉ።', 'write', '"ስምዎን ይጻፉ" = write your name.', "« ስምዎን ይጻፉ » = écrivez votre nom.", board='clean')),
    (12, m(None, 'Meron: "አማርኛ እማራለሁ።" What is she doing?', 'Meron : « አማርኛ እማራለሁ። » Que fait-elle ?', 'Learning Amharic',
           ['Learning Amharic', 'Cooking', 'Selling maize', 'Sleeping'], ["Elle apprend l'amharique", 'Elle cuisine', 'Elle vend du maïs', 'Elle dort'],
           ex='"እማራለሁ" = I learn, I am learning (from መማር).', exf="« እማራለሁ » = j'apprends (de መማር).",
           talk=talk('woman', 'አማርኛ እማራለሁ!', True))),
    (16, m(None, 'You need something to write with. What do you ask for?', "Il te faut de quoi écrire. Que demandes-tu ?", 'እርሳስ', ['እርሳስ', 'ቦዬ', 'ሙዝ', 'እንጨት'])),
])

A = 'am-k3b2-'
B2 = topic(A, [
    ('አዳምጡ', 'Listen (all of you)', 'Écoutez', 'To the whole class: "አዳምጡ". To one person, politely: "ያዳምጡ".', "À toute la classe : « አዳምጡ ». À une personne, poliment : « ያዳምጡ »."),
    ('ዝም በሉ', 'Be quiet (all of you)', 'Taisez-vous', '"ዝም" = silent, "በሉ" = say, do (all of you).', "« ዝም » = silencieux, « በሉ » = dites, faites (vous tous)."),
    ('ተነሱ', 'Stand up (all of you)', 'Levez-vous', None, None),
    ('ተቀመጡ', 'Sit down (all of you)', 'Asseyez-vous', None, None),
    ('ተማሪዎች', 'Students', 'Élèves', '"-ዎች" makes the plural: ተማሪ, ተማሪዎች.', "« -ዎች » fait le pluriel : ተማሪ, ተማሪዎች."),
    ('ቀስ ብለው', 'Slowly (polite)', 'Doucement', None, None),
], [
    (1, m(None, 'The class is noisy. The teacher says "ዝም በሉ!" What does he want?', "La classe est bruyante. L'enseignant dit « ዝም በሉ ! » Que veut-il ?", 'Silence',
          ['Silence', 'Food', 'Music', 'A story'], ['Le silence', 'À manger', 'De la musique', 'Une histoire'])),
    (5, school(None, 'ተማሪዎች፣ ተነሱ!', 'stand', 'Stand up, students.', "Levez-vous, les élèves.")),
    (9, school(None, 'ተቀመጡ።', 'sit', 'Sit down, everyone.', "Asseyez-vous, tout le monde.", seated=False)),
    (13, m(None, 'You answer well. The teacher says "ጎበዝ!" What do you answer?', "Tu réponds bien. L'enseignant dit « ጎበዝ ! » Que réponds-tu ?", 'አመሰግናለሁ፣ መምህር',
           ['አመሰግናለሁ፣ መምህር', 'ዝም በሉ', 'ተቀመጡ', 'ቦዬ ይስጡኝ'], talk=talk('elder', 'ጎበዝ!', True, 'አመሰግናለሁ፣ መምህር!'))),
    (17, school(None, 'አዳምጡ! ሰሌዳውን ያሳዩ።', 'point', 'Listen, and point at the board.', "Écoutez, et montre le tableau.")),
])

A = 'am-k3b3-'
B3 = topic(A, [
    ('አላውቅም', "I don't know", 'Je ne sais pas', '"አ-…-ም" around a verb = not: አውቃለሁ = I know, አላውቅም = I don\'t know.', "« አ-…-ም » autour d'un verbe = ne… pas : አውቃለሁ = je sais, አላውቅም = je ne sais pas."),
    ('አውቃለሁ', 'I know', 'Je sais', None, None),
    ('አልገባኝም', "I don't understand", 'Je ne comprends pas', '"ገባኝ" = it entered me: I understand. "አልገባኝም" = it did not enter me.', "« ገባኝ » = c'est entré en moi : je comprends. « አልገባኝም » = ce n'est pas entré."),
    ('ገባኝ', 'I understand, I get it', "J'ai compris", None, None),
    ('እንደገና ይናገሩ', 'Say it again (polite)', 'Redites-le', '"እንደገና" = again, "ይናገሩ" = speak.', "« እንደገና » = encore, « ይናገሩ » = parlez."),
    ('ጥያቄ', 'Question', 'Question', None, None),
], [
    (2, m(None, 'The teacher asks a hard question. You have no idea. What do you say?', "L'enseignant pose une question difficile. Tu n'en sais rien. Que dis-tu ?", 'አላውቅም',
          ['አላውቅም', 'አውቃለሁ', 'ጎበዝ', 'አመሰግናለሁ'])),
    (6, m(None, 'The teacher explains. Now you get it. What do you say?', "L'enseignant explique. Maintenant tu comprends. Que dis-tu ?", 'ገባኝ!',
          ['ገባኝ!', 'አልገባኝም', 'ዝም በሉ', 'ይቅርታ'])),
    (10, m(None, 'The teacher speaks too fast. What do you say?', "L'enseignant parle trop vite. Que dis-tu ?", 'ቀስ ብለው፣ እንደገና ይናገሩ',
           ['ቀስ ብለው፣ እንደገና ይናገሩ', 'አላውቅም', 'ጎበዝ', 'ዝም በሉ'])),
    (14, ty(None, 'Tell the teacher you do not understand.', "Dis à l'enseignant que tu ne comprends pas.", 'አልገባኝም')),
    (18, m(None, 'Now you know the answer. What do you say?', 'Maintenant tu connais la réponse. Que dis-tu ?', 'አውቃለሁ', ['አውቃለሁ', 'አላውቅም', 'አልገባኝም', 'እንደገና ይናገሩ'])),
])

A = 'am-k3b4-'
B4 = topic(A, [
    ('እርሳስ አለዎት?', 'Do you have a pencil? (polite)', 'Avez-vous un crayon ?', '"አለዎት" = you have (polite).', "« አለዎት » = vous avez."),
    ('አዎ፣ አለኝ', 'Yes, I have (one)', "Oui, j'en ai", '"አዎ" = yes, "አለኝ" = I have.', "« አዎ » = oui, « አለኝ » = j'ai."),
    ('የለኝም', "I don't have (one)", "Je n'en ai pas", None, None),
    ('ያውሱኝ', 'Lend me (polite)', 'Prêtez-moi', None, None),
    ('ጠረጴዛ', 'Table, desk', 'Table, bureau', None, None),
    ('እረፍት', 'Rest, break', 'Repos, récréation', None, None),
], [
    (1, m(None, 'Dawit: "እርሳስ አለዎት?" What does he ask?', 'Dawit : « እርሳስ አለዎት ? » Que demande-t-il ?', 'Do you have a pencil?',
          ['Do you have a pencil?', 'Is this your book?', 'Where is the school?', 'Are you hungry?'],
          ['As-tu un crayon ?', "C'est ton livre ?", "Où est l'école ?", 'As-tu faim ?'], talk=talk('ugo', 'እርሳስ አለዎት?', False, 'አዎ፣ አለኝ!'))),
    (5, m(None, 'You have no pencil. What do you answer?', "Tu n'as pas de crayon. Que réponds-tu ?", 'የለኝም',
          ['የለኝም', 'አዎ፣ አለኝ', 'አውቃለሁ', 'ጎበዝ'])),
    (9, m(None, 'Meron: "እርሳስዎን ያውሱኝ።" What does she want?', "Meron : « እርሳስዎን ያውሱኝ። » Que veut-elle ?", 'To borrow your pencil',
          ['To borrow your pencil', 'To buy your book', 'To sit at your desk', 'To go home'],
          ['Emprunter ton crayon', 'Acheter ton livre', "S'asseoir à ton bureau", 'Rentrer'])),
    (13, school(None, 'የእረፍት ሰዓት ነው! ቦርሳዎን ይያዙ።', 'bag', 'Break time: take your bag.', "C'est la récréation : prends ton sac.")),
    (17, school(None, 'ሰሌዳውን ያጥፉ፣ ልጄ።', 'erase', 'Wipe the board, my child.', "Efface le tableau, mon enfant.")),
])

B5 = revision('am-k3b5-', [B1, B2, B3, B4])

B6 = day('am-k3b6-', [
    (1, school(None, 'አዳምጡ! ተነሱ!', 'stand', 'Listen: stand up!', "Écoutez : levez-vous !")),
    (4, school(None, 'ተቀመጡ። መጽሐፍዎን ይክፈቱ።', 'book', 'Sit and open your book.', "Asseyez-vous et ouvre ton livre.")),
    (7, m(None, 'Meron has no pencil. What does she ask you?', "Meron n'a pas de crayon. Que te demande-t-elle ?", 'እርሳስ ያውሱኝ',
          ['እርሳስ ያውሱኝ', 'ዝም በሉ', 'ጎበዝ', 'አላውቅም'])),
    (10, school(None, 'ስምዎን በሰሌዳው ላይ ይጻፉ።', 'write', 'Write your name on the board.', "Écris ton nom au tableau.", board='clean')),
    (13, m(None, 'The teacher: "ጎበዝ!" You answer:', "L'enseignant : « ጎበዝ ! » Tu réponds :", 'አመሰግናለሁ', ['አመሰግናለሁ', 'ጎበዝ', 'ይቅርታ', 'የለኝም'])),
    (16, school(None, 'የእረፍት ሰዓት ነው! ቦርሳዎን ይያዙ።', 'bag', 'Break time: take your bag.', "La récré : prends ton sac.")),
], [B1, B2, B3, B4])

B7 = boss('am-k3b7-',
          m(None, 'The classroom test. The teacher asks a word you do not know. Best answer?', "L'épreuve de la classe. L'enseignant demande un mot que tu ne connais pas. Meilleure réponse ?",
            'አላውቅም፣ እንደገና ይናገሩ', ['አላውቅም፣ እንደገና ይናገሩ', 'ጎበዝ', 'ዝም በሉ', 'መልካም ልደት'], talk=talk('elder', 'ይህ ቃል ምን ማለት ነው?', False)),
          m(None, 'The teacher smiles: "በደንብ ተማሩ!" What does he say?', "L'enseignant sourit : « በደንብ ተማሩ ! » Que dit-il ?", 'You learned well!',
            ['You learned well!', 'You are late!', 'Go home!', 'Be quiet!'], ['Tu as bien appris !', 'Tu es en retard !', 'Rentre !', 'Tais-toi !'],
            ex='"በደንብ" = well, "ተማሩ" = you learned (polite).', exf="« በደንብ » = bien, « ተማሩ » = vous avez appris.",
            talk=talk('elder', 'በደንብ ተማሩ!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('am-k3b-1', 'ማንበብ, መጻፍ: read and write', 'ማንበብ, መጻፍ : lire et écrire', B1),
      ('am-k3b-2', 'ተነሱ! ዝም በሉ! Class commands', 'ተነሱ ! ዝም በሉ ! Les ordres de la classe', B2),
      ('am-k3b-3', 'አላውቅም: when you do not know', 'አላውቅም : quand tu ne sais pas', B3),
      ('am-k3b-4', 'እርሳስ አለዎት? School things', "እርሳስ አለዎት ? Les affaires d'école", B4),
      ('am-k3b-5', 'Revision: the classroom chest', 'Révision : le coffre de la classe', B5),
      ('am-k3b-6', 'A school day', "Une journée d'école", B6),
      ('am-k3b-7', 'The classroom test', "L'épreuve de la classe", B7)]

# ══ Section 3: numbers 11-20 and age ══
A = 'am-k3c1-'
C1 = topic(A, [
    ('አስራ አንድ', 'Eleven', 'Onze', '"አስራ" = ten-and: አስራ አንድ = ten and one.', "« አስራ » = dix-et : አስራ አንድ = dix et un."),
    ('አስራ ሁለት', 'Twelve', 'Douze', None, None),
    ('አስራ ሦስት', 'Thirteen', 'Treize', None, None),
    ('አስራ አራት', 'Fourteen', 'Quatorze', None, None),
    ('አስራ አምስት', 'Fifteen', 'Quinze', None, None),
    ('ስምንት', 'Eight', 'Huit', None, None),
    ('ዘጠኝ', 'Nine', 'Neuf', None, None),
], [
    (1, m(None, 'How is "eleven" made in Amharic?', 'Comment se forme « onze » en amharique ?', 'Ten and one',
          ['Ten and one', 'Two fives', 'A new word', 'Twenty minus nine'], ['Dix et un', 'Deux cinq', 'Un mot nouveau', 'Vingt moins neuf'])),
    (5, count(None, 'ስምንት ሙዝ ይስጡኝ።', 8, 'woman', 'plantain', '"ስምንት" = eight.', "« ስምንት » = huit.")),
    (9, count(None, 'ዘጠኝ ሙዝ።', 9, 'elder', 'plantain', '"ዘጠኝ" = nine.', "« ዘጠኝ » = neuf.")),
    (13, m(None, 'What is "አስራ ሁለት"?', "Que vaut « አስራ ሁለት » ?", '12', ['12', '2', '20', '11'])),
    (17, count(None, 'አስር ሳህን ያምጡ።', 10, 'woman', 'plate', 'Ten plates: a big family!', "Dix assiettes : une grande famille !", scene='kitchen')),
])

A = 'am-k3c2-'
C2 = topic(A, [
    ('አስራ ስድስት', 'Sixteen', 'Seize', None, None),
    ('አስራ ሰባት', 'Seventeen', 'Dix-sept', None, None),
    ('አስራ ስምንት', 'Eighteen', 'Dix-huit', None, None),
    ('አስራ ዘጠኝ', 'Nineteen', 'Dix-neuf', None, None),
    ('ሃያ', 'Twenty', 'Vingt', None, None),
    ('እኛ', 'We, us', 'Nous', None, None),
    ('ቁጥር', 'Number', 'Nombre', None, None),
], [
    (2, m(None, 'Which number is "ሃያ"?', 'Quel nombre est « ሃያ » ?', '20', ['20', '12', '2', '10'])),
    (6, m(None, 'Count on: አስራ አምስት, አስራ ስድስት, ...?', 'Continue : አስራ አምስት, አስራ ስድስት, ... ?', 'አስራ ሰባት',
          ['አስራ ሰባት', 'አስራ አራት', 'ሃያ', 'አስራ አንድ'])),
    (10, m(None, 'Meron has 19 oranges. How does she say 19?', 'Meron a 19 oranges. Comment dit-elle 19 ?', 'አስራ ዘጠኝ',
           ['አስራ ዘጠኝ', 'አስራ ስምንት', 'ዘጠኝ', 'ሃያ'])),
    (14, m(None, 'At the stall, Dawit pays "ሃያ ብር". How much is that?', "À l'étal, Dawit paie « ሃያ ብር ». C'est combien ?", '20 birr',
           ['20 birr', '12 birr', '2 birr', '200 birr'], ['20 birr', '12 birr', '2 birr', '200 birr'],
           ex='"ብር" = birr, the Ethiopian money; the number comes first: ሃያ ብር.', exf="« ብር » = le birr, la monnaie éthiopienne ; le nombre vient d'abord : ሃያ ብር.")),
    (18, m(None, '"እኛ ሃያ ነን።" How many are you?', '« እኛ ሃያ ነን። » Combien êtes-vous ?', '20', ['20', '12', '10', '2'],
           ex='"እኛ" = we, "… ነን" = we are ….', exf="« እኛ » = nous, « … ነን » = nous sommes ….")),
])

A = 'am-k3c3-'
C3 = topic(A, [
    ('ዕድሜዎ ስንት ነው?', 'How old are you? (polite)', 'Quel âge avez-vous ?', '"ዕድሜ" = age, "-ዎ" = your (polite), "ስንት ነው" = how much is it.', "« ዕድሜ » = âge, « -ዎ » = votre, « ስንት ነው » = c'est combien."),
    ('ዕድሜዬ … ነው', 'I am … years old', "J'ai … ans", '"ዕድሜዬ አስር ነው" = my age is ten.', "« ዕድሜዬ አስር ነው » = mon âge est dix."),
    ('ዓመት', 'Year', 'Année', None, None),
    ('ታላቅ', 'Older (brother, sister)', 'Aîné', '"ታላቅ እህቴ" = my older sister.', "« ታላቅ እህቴ » = ma grande sœur."),
    ('ታናሽ', 'Younger (brother, sister)', 'Cadet', None, None),
    ('ትንሽ', 'Small, young', 'Petit', None, None),
], [
    (1, m(None, 'Dawit: "ዕድሜዎ ስንት ነው?" What does he ask?', 'Dawit : « ዕድሜዎ ስንት ነው ? » Que demande-t-il ?', 'How old are you?',
          ['How old are you?', 'What is your name?', 'Where do you live?', 'How much is it?'],
          ['Quel âge as-tu ?', "Comment tu t'appelles ?", 'Où habites-tu ?', 'Combien ça coûte ?'],
          talk=talk('ugo', 'ዕድሜዎ ስንት ነው?', False, 'ዕድሜዬ አስራ ሁለት ነው!'))),
    (5, m(None, 'Dawit: "ዕድሜዬ አስራ ሁለት ነው።" How old is he?', 'Dawit : « ዕድሜዬ አስራ ሁለት ነው። » Quel âge a-t-il ?', '12', ['12', '2', '20', '11'])),
    (9, ty(None, 'Say you are ten years old.', 'Dis que tu as dix ans.', 'ዕድሜዬ አስር ነው')),
    (13, m(None, 'Meron is 14, Dawit 12. What is Meron to Dawit?', 'Meron a 14 ans, Dawit 12. Que représente Meron pour Dawit ?', 'ታላቅ እህቱ',
           ['ታላቅ እህቱ', 'ታናሽ እህቱ', 'መምህሩ', 'ጎረቤቱ'],
           ex='"ታላቅ እህቱ" = his older sister; Dawit is her "ታናሽ ወንድም", her younger brother.',
           exf="« ታላቅ እህቱ » = sa grande sœur ; Dawit est son « ታናሽ ወንድም », son petit frère.")),
    (17, m(None, 'Gash Tesfaye: "ዕድሜዬ ስልሳ ነው።" Is he young?', 'Gash Tesfaye : « ዕድሜዬ ስልሳ ነው። » Est-il jeune ?', 'No, he is 60',
           ['No, he is 60', 'Yes, he is 6', 'Yes, he is 16', 'No, he is 20'], ['Non, il a 60 ans', 'Oui, il a 6 ans', 'Oui, il a 16 ans', 'Non, il a 20 ans'],
           ex='"ስልሳ" = sixty.', exf="« ስልሳ » = soixante.")),
])

A = 'am-k3c4-'
C4 = topic(A, [
    ('ልደት', 'Birthday, birth', 'Anniversaire, naissance', '"ልደት" = birth; it is also Christmas (Genna is its other name).', "« ልደት » = naissance ; c'est aussi Noël (son autre nom est Genna)."),
    ('መልካም ልደት', 'Happy birthday', 'Joyeux anniversaire', '"መልካም" = good, happy.', "« መልካም » = bon, heureux."),
    ('ስጦታ', 'Gift', 'Cadeau', None, None),
    ('ደስታ', 'Joy, happiness', 'Joie, bonheur', None, None),
    ('ዛሬ ልደቴ ነው', 'Today is my birthday', "Aujourd'hui c'est mon anniversaire", '"ልደቴ" = my birthday.', "« ልደቴ » = mon anniversaire."),
    ('ዛሬ', 'Today', "Aujourd'hui", None, None),
], [
    (1, m(None, 'Meron: "ዛሬ ልደቴ ነው!" What do you say?', "Meron : « ዛሬ ልደቴ ነው ! » Que dis-tu ?", 'መልካም ልደት!',
          ['መልካም ልደት!', 'ደህና እደሩ!', 'ይቅርታ!', 'ዝም በሉ!'], talk=talk('woman', 'ዛሬ ልደቴ ነው!', True, 'አመሰግናለሁ!'))),
    (5, m(None, 'You give Meron a present. What is it called?', 'Tu offres un cadeau à Meron. Comment ça se dit ?', 'ስጦታ', ['ስጦታ', 'ደስታ', 'ዓመት', 'ቁጥር'])),
    (9, m(None, 'Meron is 13 today. How does she say it?', "Meron a 13 ans aujourd'hui. Comment le dit-elle ?", 'ዕድሜዬ አስራ ሦስት ነው',
          ['ዕድሜዬ አስራ ሦስት ነው', 'ዕድሜዬ ሦስት ነው', 'ዕድሜዬ ሃያ ነው', 'ዕድሜዬ አስር ነው'])),
    (13, cook(None, 'ምግቡን ያምጡ፣ ደስታ ነው!', 'food', 'woman', ['plate', 'wood', 'pepper'], 'A birthday meal: bring the food ("ደስታ ነው" = it is a joy).',
              "Un repas d'anniversaire : apporte le repas (« ደስታ ነው » = c'est la joie).")),
    (17, ty(None, 'Wish Meron a happy birthday.', 'Souhaite un joyeux anniversaire à Meron.', 'መልካም ልደት')),
])

C5 = revision('am-k3c5-', [C1, C2, C3, C4])

C6 = day('am-k3c6-', [
    (1, m(None, "Meron's birthday party. Dawit asks her \"ዕድሜሽ ስንት ነው?\" She is 13. What does she say?", "La fête de Meron. Dawit lui demande « ዕድሜሽ ስንት ነው ? » Elle a 13 ans. Que dit-elle ?",
          'ዕድሜዬ አስራ ሦስት ነው', ['ዕድሜዬ አስራ ሦስት ነው', 'ዕድሜዬ አስራ ስድስት ነው', 'ዕድሜዬ ሃያ ነው', 'አላውቅም'],
          ex='"ዕድሜሽ" = your age, said to a girl or woman; "ዕድሜዎ" is the polite form.', exf="« ዕድሜሽ » = ton âge, à une fille ; « ዕድሜዎ » est la forme polie.")),
    (5, count(None, 'አስር ሳህን ያምጡ።', 10, 'woman', 'plate', 'Ten plates for the party.', "Dix assiettes pour la fête.", scene='kitchen')),
    (9, count(None, 'ስምንት ሙዝ ይስጡኝ።', 8, 'woman', 'plantain', 'Eight bananas for the party.', "Huit bananes pour la fête.")),
    (13, m(None, 'Everyone wishes Meron well. What do they say?', "Tout le monde souhaite le meilleur à Meron. Que disent-ils ?", 'መልካም ልደት',
           ['መልካም ልደት', 'ደህና እደሩ', 'ይቅርታ', 'ዝም በሉ'])),
    (17, m(None, '20 friends come. How many?', '20 amis viennent. Combien ?', 'ሃያ', ['ሃያ', 'አስራ ሁለት', 'አስር', 'አስራ አምስት'])),
], [C1, C2, C3, C4])

C7 = boss('am-k3c7-',
          m(None, 'The numbers test. The teacher writes 15. What is it?', "L'épreuve des nombres. L'enseignant écrit 15. Qu'est-ce que c'est ?", 'አስራ አምስት',
            ['አስራ አምስት', 'አስራ አራት', 'አምስት', 'ሃያ'], talk=talk('elder', 'ይህ ቁጥር ስንት ነው?', False)),
          m(None, 'The teacher: "መቁጠር ያውቃሉ!" What does he say?', "L'enseignant : « መቁጠር ያውቃሉ ! » Que dit-il ?", 'You know how to count!',
            ['You know how to count!', 'You are hungry!', 'Go home!', 'Close the book!'], ['Tu sais compter !', 'Tu as faim !', 'Rentre !', 'Ferme le livre !'],
            ex='"መቁጠር" = to count, "ያውቃሉ" = you know.', exf="« መቁጠር » = compter, « ያውቃሉ » = vous savez.", talk=talk('elder', 'መቁጠር ያውቃሉ!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('am-k3c-1', 'አስራ አንድ: numbers 8-15', 'አስራ አንድ : les nombres 8-15', C1),
      ('am-k3c-2', 'ሃያ: numbers to twenty', "ሃያ : les nombres jusqu'à vingt", C2),
      ('am-k3c-3', 'ዕድሜዎ ስንት ነው? How old are you?', 'ዕድሜዎ ስንት ነው ? Quel âge avez-vous ?', C3),
      ('am-k3c-4', 'መልካም ልደት: birthdays', 'መልካም ልደት : les anniversaires', C4),
      ('am-k3c-5', 'Revision: the numbers chest', 'Révision : le coffre des nombres', C5),
      ('am-k3c-6', "Meron's birthday", "L'anniversaire de Meron", C6),
      ('am-k3c-7', 'The numbers test', "L'épreuve des nombres", C7)]

if __name__ == '__main__':
    lk.write(START, END, 3, {1: S1, 2: S2, 3: S3})
