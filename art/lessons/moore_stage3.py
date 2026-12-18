"""Mooré stage 3, Lekolle la Rasmata koosgo (school and Rasmata's food stall): 3 sections x 7 lessons (12/17, notes/moore-plan.md).
Mirrors IGBO / SOMALI stage 3 lesson for lesson:
  1 School, food and counting (classroom acts with the karen-saamba, Rasmata's food stall, Ma's kitchen, counting 1-10)
  2 In the classroom (karm / gʋls, Yik-y! Zĩnd-y! Kelg-y!, M ka mi ye / M ka wʋm ye, school things)
  3 Numbers 11-20 and age (piig la a ye = ten and one, pisi, Fo tara yʋʋm a wãna?, birthdays)
Scenes reuse the act engines: school, food, kitchen (Mooré renders come with the art pass). Run AFTER moore_stage2.py:
  python art/lessons/moore_stage3.py      (sources: art/MOORE_RESEARCH.md, notes/moore-dictionary-check.md; native review)
Numbers come AFTER the thing with "a": bordɩ a yiibu (two plantains). 11-19 = piig la a + unit (the SIL dictionary lists
11, 13, 14, 15, 16; 12 and 17-19 follow the same pattern). 20 = pisi. In MONEY pisi means 100 francs CFA (Mossi count
in 5-franc pieces): the dictionary gives both meanings. Commands to many add -y: Yik-y! Zĩnd-y! (dictionary: Yik-y-yã)."""
import importlib.util
from pathlib import Path

_here = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('lk', _here / 'moore_kit.py')
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
m, ty, talk = lk.m, lk.ty, lk.talk
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
START, END = '  // >>> stage-3 (art/lessons/moore_stage3.py)', '  // <<< stage-3'

# the scene helpers are language-free (labels must match SCHOOL_ACTIONS / FOOD_ACTIONS / KITCHEN_ACTIONS): borrow Somali's
_so = importlib.util.spec_from_file_location('so3', _here / 'somali_stage3.py')
so3 = importlib.util.module_from_spec(_so); _so.loader.exec_module(so3)
for _f in (so3.school, so3.sell, so3.cook, so3.count):
    _f.__globals__.update(m=m, WHO=lk.WHO)
school, sell, cook, count = so3.school, so3.sell, so3.cook, so3.count

# ══ Section 1: school, food and counting ══
A = 'mo-k3a1-'
A1 = topic(A, [
    ('Karen-saamba', 'Teacher', 'Enseignant(e)', '"Karen-saamba" = the one who teaches reading: a teacher.', "« Karen-saamba » = celui qui enseigne la lecture : un enseignant."),
    ('Karen-biiga', 'Pupil, student', 'Élève', '"Karen" = reading, "biiga" = child: a school child.', "« Karen » = lecture, « biiga » = enfant : un écolier."),
    ('Korgo', 'Bag', 'Sac', None, None),
    ('Walga', 'Writing board, slate', 'Ardoise, tableau', None, None),
    ('Sebre', 'Book', 'Livre', None, None),
    ('Lekolle', 'School', 'École', '"Lekolle" comes from French "l\'école".', "« Lekolle » vient du français « l'école »."),
    ('Lakrɛ', 'Chalk', 'Craie', None, None),
], [
    (1, school(None, 'Yik-y!', 'stand', 'Class starts: "Yik-y!" = stand up (all of you). Tap yourself.',
               "La classe commence : « Yik-y ! » = levez-vous. Touche-toi.")),
    (3, m(None, 'The class greets the teacher in the morning. What do they say?', "La classe salue l'enseignant le matin. Que dit-elle ?",
          'Ne y yibeoogo, karen-saamba', ['Ne y yibeoogo, karen-saamba', 'Wẽnd na kõ-d bilfu', 'Ne y yʋngo', 'Ayo'],
          ex='The class stands and greets together; the teacher answers "Naaba" (a man) or "Ẽyyn" (a woman).',
          exf="La classe se lève et salue ensemble ; l'enseignant répond « Naaba » (un homme) ou « Ẽyyn » (une femme).")),
    (5, school(None, 'Zĩnd-y.', 'sit', '"Zĩnd-y" = sit down (all of you). Tap your bench.', "« Zĩnd-y » = asseyez-vous. Touche ton banc.", seated=False)),
    (8, school(None, 'Rɩk f korgo.', 'bag', '"Rɩk" = take, "f korgo" = your bag.', "« Rɩk » = prends, « f korgo » = ton sac.")),
    (11, school(None, 'Wilg walgã.', 'point', '"Wilg" = show, point out; "walgã" = the board.', "« Wilg » = montre ; « walgã » = le tableau.")),
    (14, school(None, 'Yẽes walgã.', 'erase', '"Yẽes" = wipe off, erase. Fetch the duster from the table.', "« Yẽes » = efface. Va chercher la brosse.")),
    (17, school(None, 'Gʋls f yʋʋr walgã zugu.', 'write', '"Gʋls" = write, "f yʋʋr" = your name, "walgã zugu" = on the board.',
                "« Gʋls » = écris, « f yʋʋr » = ton nom, « walgã zugu » = sur le tableau.", board='clean')),
    (20, school(None, 'Lak f sebrã.', 'book', '"Lak f sebrã" = open your book: the dictionary\'s own example.', "« Lak f sebrã » = ouvre ton livre : l'exemple du dictionnaire.")),
])

A = 'mo-k3a2-'
A2 = topic(A, [
    ('Kamaana', 'Corn, maize', 'Maïs', '"Kamaana" = maize; "kamaande" = one cob, roasted on coals by the road.', "« Kamaana » = maïs ; « kamaande » = un épi, grillé sur la braise au bord de la route."),
    ('Kipare', 'Hot pepper', 'Piment', None, None),
    ('Bordɩ', 'Plantain', 'Banane plantain', None, None),
    ('Ligdi', 'Money', 'Argent', None, None),
    ('Rɩɩbo', 'Food', 'Nourriture', None, None),
    ('Yaa wãna?', 'How much is it?', 'Combien ça coûte ?', '"Yaa" = it is, "wãna" = how much.', "« Yaa » = c'est, « wãna » = combien."),
    ('Koose', 'Sell', 'Vendre', None, None),
], [
    (1, sell(None, 'Kõ-m kamaana.', 'corn', 'woman', ['pepper', 'yam', 'plantain'],
             '"Kõ-m kamaana" = give me maize.', "« Kõ-m kamaana » = donne-moi du maïs.")),
    (4, sell(None, 'Kõ-m kipare.', 'pepper', 'ugo', ['corn', 'yam', 'money'], '"Kipare" = hot pepper.', "« Kipare » = piment.")),
    (7, sell(None, 'Mam data bordɩ.', 'plantain', 'elder', ['corn', 'pepper', 'yam'],
             '"Mam data" = I want, "bordɩ" = plantain.', "« Mam data » = je veux, « bordɩ » = banane plantain.")),
    (10, sell(None, 'Rɩk ligdã.', 'money', 'woman', ['corn', 'plantain', 'yam'], '"Rɩk ligdã" = take the money.', "« Rɩk ligdã » = prends l'argent.")),
    (13, sell(None, 'Kõ-m ku, m biiga.', 'yam', 'elder', ['pepper', 'plantain', 'money'], '"Ku" = yam. "M biiga" = my child.',
              "« Ku » = igname. « M biiga » = mon enfant.")),
    (16, m(None, 'A customer asks "Yaa wãna?" What does she want to know?', 'Une cliente demande « Yaa wãna ? » Que veut-elle savoir ?', 'The price',
           ['The price', 'Your name', 'The time', 'The way home'], ['Le prix', 'Ton nom', "L'heure", 'Le chemin de la maison'],
           ex='"Yaa wãna?" = how much is it? Mossi count money in 5-franc pieces: "pisi" = twenty = 100 francs CFA.',
           exf="« Yaa wãna ? » = combien ? Les Mossi comptent l'argent en pièces de 5 francs : « pisi » = vingt = 100 francs CFA.",
           talk=talk('woman', 'Yaa wãna?', False, 'Pisi!'))),
    (19, sell(None, 'Barka! Rɩk ligdã.', 'money', 'ugo', ['corn', 'pepper', 'yam'], 'Last customer: take the money. Well done at the stall!',
              "Dernier client : prends l'argent. Bravo à l'étal !")),
])

A = 'mo-k3a3-'
A3 = topic(A, [
    ('Raado', 'Firewood', 'Bois de chauffe', None, None),
    ('Yamsem', 'Salt', 'Sel', None, None),
    ('Laaga', 'Plate, dish', 'Assiette, plat', '"Laaga" = a plate; plural "laase".', "« Laaga » = une assiette ; pluriel « laase »."),
    ('Sɛgl roogo', 'Kitchen', 'Cuisine', '"Sɛgle" = cook, "roogo" = room, house.', "« Sɛgle » = cuisiner, « roogo » = pièce, case."),
    ('Bugum', 'Fire', 'Feu', None, None),
    ('Rɩɩbã bɩɩme', 'The food is cooked', 'Le repas est cuit', '"Bɩ" = be cooked, be ripe.', "« Bɩ » = être cuit, être mûr."),
    ('Wa n rɩ', 'Come and eat', 'Viens manger', '"Wa" = come, "rɩ" = eat.', "« Wa » = viens, « rɩ » = manger."),
], [
    (1, cook(None, 'Wa ne raado.', 'wood', 'woman', ['salt', 'water', 'plate'], '"Wa ne raado" = bring firewood, for the fire.', "« Wa ne raado » = apporte du bois, pour le feu.")),
    (4, cook(None, 'Wa ne yamsem.', 'salt', 'woman', ['pepper', 'wood', 'food'], '"Yamsem" = salt.', "« Yamsem » = sel.")),
    (7, cook(None, 'Wa ne kipare.', 'pepper', 'woman', ['salt', 'water', 'stand'], '"Kipare" = pepper: for the sauce (zẽedo).', "« Kipare » = piment : pour la sauce (zẽedo).")),
    (10, cook(None, 'Wa ne koom.', 'water', 'ugo', ['wood', 'plate', 'sit'], '"Koom" = water.', "« Koom » = eau.")),
    (13, cook(None, 'Wa ne laasã.', 'plate', 'woman', ['food', 'salt', 'water'], '"Laasã" = the plates.', "« Laasã » = les assiettes.")),
    (16, cook(None, 'Rɩɩbã bɩɩme. Wa ne.', 'food', 'woman', ['plate', 'wood', 'pepper'], '"Rɩɩbã bɩɩme" = the food is cooked; "wa ne" = bring it.',
              "« Rɩɩbã bɩɩme » = le repas est cuit ; « wa ne » = apporte-le.")),
    (19, cook(None, 'Wa n rɩ! Rɩk n zĩnd.', 'eat', 'woman', ['sit', 'stand', 'water'], '"Wa n rɩ" = come and eat; "rɩk n zĩnd" = take it and sit.',
              "« Wa n rɩ » = viens manger ; « rɩk n zĩnd » = prends-le et assieds-toi.")),
])

A = 'mo-k3a4-'
A4 = topic(A, [
    ('Yoobe', 'Six', 'Six', None, None),
    ('Yopoe', 'Seven', 'Sept', None, None),
    ('Nii', 'Eight', 'Huit', None, None),
    ('Wɛ', 'Nine', 'Neuf', None, None),
    ('Piiga', 'Ten', 'Dix', None, None),
    ('Sõde', 'Count', 'Compter', None, None),
], [
    (2, count(None, 'Kõ-m bordɩ a yiibu.', 2, 'woman', 'plantain', 'Bordɩ a yiibu = two plantains. The number comes AFTER the thing.',
              "Bordɩ a yiibu = deux bananes plantains. Le nombre vient APRÈS la chose.")),
    (5, count(None, 'Bordɩ a tãabo.', 3, 'elder', 'plantain', 'Three plantains.', "Trois bananes plantains.")),
    (8, count(None, 'Mam data bordɩ a naase.', 4, 'ugo', 'plantain', '"Naase" = four.', "« Naase » = quatre.")),
    (11, count(None, 'Wa ne laas a nu.', 5, 'woman', 'plate', 'Five plates for the family dinner: laas a nu.',
               "Cinq assiettes pour le dîner : laas a nu.", scene='kitchen')),
    (14, count(None, 'Kõ-m bordɩ a yoobe.', 6, 'elder', 'plantain', '"Yoobe" = six.', "« Yoobe » = six.")),
    (17, count(None, 'Bordɩ a yopoe, m biiga!', 7, 'ugo', 'plantain', '"Yopoe" = seven.', "« Yopoe » = sept.")),
    (20, count(None, 'Kõ-m bordɩ a piiga.', 10, 'woman', 'plantain', '"Piiga" = ten. You can count to ten!', "« Piiga » = dix. Tu sais compter jusqu'à dix !")),
])

A5 = revision('mo-k3a5-', [A1, A2, A3, A4])

A6 = day('mo-k3a6-', [
    (1, school(None, 'Yik-y! Ne y yibeoogo!', 'stand', 'Morning at school: stand up for the teacher.', "Le matin à l'école : lève-toi pour l'enseignant.")),
    (4, school(None, 'Lak f sebrã.', 'book', 'Open your book.', "Ouvre ton livre.")),
    (7, sell(None, 'Kõ-m kamaana.', 'corn', 'ugo', ['pepper', 'yam', 'plantain'], "After school, at Rasmata's stall.", "Après l'école, à l'étal de Rasmata.")),
    (10, sell(None, 'Rɩk ligdã.', 'money', 'ugo', ['corn', 'pepper', 'yam'], 'Take the money.', "Prends l'argent.")),
    (12, count(None, 'Kõ-m bordɩ a tãabo.', 3, 'elder', 'plantain', 'Three plantains.', "Trois bananes plantains.")),
    (15, cook(None, 'Wa ne raado.', 'wood', 'woman', ['salt', 'water', 'plate'], 'Home: the fire needs firewood.', "À la maison : le feu a besoin de bois.")),
    (17, count(None, 'Tõnd yaa a naase. Wa ne laas a naase.', 4, 'woman', 'plate', '"Tõnd yaa a naase" = we are four.', "« Tõnd yaa a naase » = nous sommes quatre.", scene='kitchen')),
    (20, cook(None, 'Wa n rɩ! Rɩk n zĩnd.', 'eat', 'woman', ['sit', 'stand', 'water'], 'Dinner: come and eat!', "Le dîner : viens manger !")),
], [A1, A2, A3, A4])

A7 = boss('mo-k3a7-',
          m(None, 'The school test. The teacher: "Sõd yembre n tʋg piiga." What must you do?', "L'épreuve de l'école. L'enseignant : « Sõd yembre n tʋg piiga. » Que dois-tu faire ?",
            'Count from one to ten', ['Count from one to ten', 'Write your name', 'Go home', 'Sit down'],
            ['Compter de un à dix', 'Écrire ton nom', 'Rentrer', "T'asseoir"],
            ex='"Sõd" = count, "yembre n tʋg piiga" = one up to ten.', exf="« Sõd » = compte, « yembre n tʋg piiga » = de un jusqu'à dix.",
            talk=talk('elder', 'Sõd yembre n tʋg piiga.', False, 'Yaa sõama!')),
          m(None, 'The teacher: "Fo yaa karen-bi-sõngo!" What are you?', "L'enseignant : « Fo yaa karen-bi-sõngo ! » Que es-tu ?", 'A good student',
            ['A good student', 'A late student', 'A teacher', 'A trader'], ['Un bon élève', 'Un élève en retard', 'Un enseignant', 'Un commerçant'],
            ex='"Karen-biiga" = a pupil, "sõngo" = good: your title for this stage!', exf="« Karen-biiga » = un élève, « sõngo » = bon : ton titre !",
            talk=talk('elder', 'Yaa sõama! Fo yaa karen-bi-sõngo!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('mo-k3a-1', 'Lekolle: at school', "Lekolle : à l'école", A1),
      ('mo-k3a-2', "Rasmata's food stall", "L'étal de Rasmata", A2),
      ('mo-k3a-3', 'Sɛgl roogo: in the kitchen', 'Sɛgl roogo : dans la cuisine', A3),
      ('mo-k3a-4', 'Sõde: counting to ten', "Sõde : compter jusqu'à dix", A4),
      ('mo-k3a-5', 'Revision: the school chest', "Révision : le coffre de l'école", A5),
      ('mo-k3a-6', 'School, stall and home: a full day', "L'école, l'étal et la maison : une journée", A6),
      ('mo-k3a-7', 'The school test', "L'épreuve de l'école", A7)]

# ══ Section 2: in the classroom ══
A = 'mo-k3b1-'
B1 = topic(A, [
    ('Karme', 'Read, study', 'Lire, étudier', None, None),
    ('Gʋlse', 'Write', 'Écrire', None, None),
    ('Zãmse', 'Learn', 'Apprendre', None, None),
    ('Gʋls-bila', 'Letter (of the alphabet)', "Lettre (de l'alphabet)", None, None),
    ('Gʋls-moogo', 'Pen, pencil', 'Stylo, crayon', None, None),
    ('Kaorengo', 'Reading, lesson', 'Lecture, leçon', None, None),
], [
    (1, m(None, 'The teacher says "Karm sebrã." What must you do?', "L'enseignant dit « Karm sebrã. » Que dois-tu faire ?", 'Read the book',
          ['Read the book', 'Close the book', 'Write a letter', 'Go home'], ['Lire le livre', 'Fermer le livre', 'Écrire une lettre', 'Rentrer'],
          ex='"Karm" = read; "sebrã" = the book.', exf="« Karm » = lis ; « sebrã » = le livre.")),
    (4, school(None, 'Lak f sebrã n karme.', 'book', 'Open your book and read.', "Ouvre ton livre et lis.")),
    (8, school(None, 'Gʋls f yʋʋre.', 'write', '"Gʋls f yʋʋre" = write your name.', "« Gʋls f yʋʋre » = écris ton nom.", board='clean')),
    (12, m(None, 'Rasmata: "Mam zãmsda moore." What is she doing?', 'Rasmata : « Mam zãmsda moore. » Que fait-elle ?', 'Learning Mooré',
           ['Learning Mooré', 'Cooking', 'Selling maize', 'Sleeping'], ['Elle apprend le mooré', 'Elle cuisine', 'Elle vend du maïs', 'Elle dort'],
           ex='"Zãmse" = learn; "zãmsda" = am learning. The dictionary: "A zãmsa moor kaoreng n bãnge" = he learned to read Mooré.',
           exf="« Zãmse » = apprendre ; « zãmsda » = j'apprends. Le dictionnaire : « A zãmsa moor kaoreng n bãnge » = il a appris à lire le mooré.",
           talk=talk('woman', 'Mam zãmsda moore!', True))),
    (16, m(None, 'You need something to write with. What do you ask for?', "Il te faut de quoi écrire. Que demandes-tu ?", 'Gʋls-moogo', ['Gʋls-moogo', 'Ballã', 'Bordɩ', 'Raado'])),
])

A = 'mo-k3b2-'
B2 = topic(A, [
    ('Kelg-y', 'Listen (all of you)', 'Écoutez', '"-y" at the end = all of you: kelg = listen, kelg-y = listen, everyone.', "« -y » à la fin = vous tous : kelg = écoute, kelg-y = écoutez."),
    ('Sĩnd-y', 'Be quiet (all of you)', 'Taisez-vous', '"Sĩndi" = be quiet; "sĩnd-y" = be quiet, all of you.', "« Sĩndi » = se taire ; « sĩnd-y » = taisez-vous."),
    ('Yik-y', 'Stand up (all of you)', 'Levez-vous', None, None),
    ('Zĩnd-y', 'Sit down (all of you)', 'Asseyez-vous', None, None),
    ('Yaa sõama', 'Well done, it is good', "C'est bien, bravo", None, None),
    ('Bilf-bilfu', 'Slowly, little by little', 'Doucement, petit à petit', None, None),
], [
    (1, m(None, 'The class is noisy. The teacher says "Sĩnd-y!" What does he want?', "La classe est bruyante. L'enseignant dit « Sĩnd-y ! » Que veut-il ?", 'Silence',
          ['Silence', 'Food', 'Music', 'A story'], ['Le silence', 'À manger', 'De la musique', 'Une histoire'])),
    (5, school(None, 'Yik-y!', 'stand', 'Stand up, everyone.', "Levez-vous, tout le monde.")),
    (9, school(None, 'Zĩnd-y.', 'sit', 'Sit down, everyone.', "Asseyez-vous, tout le monde.", seated=False)),
    (13, m(None, 'You answer well. The teacher says "Yaa sõama!" What do you answer?', "Tu réponds bien. L'enseignant dit « Yaa sõama ! » Que réponds-tu ?", 'Barka, karen-saamba',
           ['Barka, karen-saamba', 'Yaa sõama', 'Ayo', 'Maan-m sugri'], talk=talk('elder', 'Yaa sõama!', True, 'Barka, karen-saamba!'))),
    (17, school(None, 'Kelg-y! Wilg walgã.', 'point', 'Listen, and point at the board.', "Écoutez, et montre le tableau.")),
])

A = 'mo-k3b3-'
B3 = topic(A, [
    ('M ka mi ye', "I don't know", 'Je ne sais pas', '"Mi" = know; "ka … ye" = not. The dictionary: "M ka mi …ye" = I don\'t know ….', "« Mi » = savoir ; « ka … ye » = ne … pas."),
    ('M bãngame', 'I know (it)', 'Je sais', None, None),
    ('M ka wʋm ye', "I don't understand", 'Je ne comprends pas', '"Wʋm" = hear, understand.', "« Wʋm » = entendre, comprendre."),
    ('Õhõo', 'I see, I understand', "Je vois, j'ai compris", None, None),
    ('Maneg n togs', 'Say it again', 'Redis-le', 'The dictionary\'s own example: "Maneg n togs" = say it once more.', "L'exemple du dictionnaire : « Maneg n togs » = dis-le encore une fois."),
    ('Gomde', 'Word, speech', 'Parole, mot', None, None),
], [
    (2, m(None, 'The teacher asks a hard question. You have no idea. What do you say?', "L'enseignant pose une question difficile. Tu n'en sais rien. Que dis-tu ?", 'M ka mi ye',
          ['M ka mi ye', 'M bãngame', 'Yaa sõama', 'Barka'])),
    (6, m(None, 'The teacher explains. Now you get it. What do you say?', "L'enseignant explique. Maintenant tu comprends. Que dis-tu ?", 'Õhõo!',
          ['Õhõo!', 'M ka wʋm ye', 'Sĩnd-y', 'Yel ka be'])),
    (10, m(None, 'The teacher speaks too fast. What do you say?', "L'enseignant parle trop vite. Que dis-tu ?", 'Bilf-bilfu, maneg n togs',
           ['Bilf-bilfu, maneg n togs', 'M ka mi ye', 'Yaa sõama', 'Sĩnd-y'])),
    (14, ty(None, 'Tell the teacher you do not understand.', "Dis à l'enseignant que tu ne comprends pas.", 'M ka wʋm ye')),
    (18, m(None, 'Now you know the answer. What do you say?', 'Maintenant tu connais la réponse. Que dis-tu ?', 'M bãngame', ['M bãngame', 'M ka mi ye', 'M ka wʋm ye', 'Maneg n togs'])),
])

A = 'mo-k3b4-'
B4 = topic(A, [
    ('Fo tara gʋls-moogo?', 'Do you have a pen?', 'As-tu un stylo ?', '"Fo tara" = you have.', "« Fo tara » = tu as."),
    ('N-ye, m tara', 'Yes, I have (one)', "Oui, j'en ai", '"N-ye" = yes.', "« N-ye » = oui."),
    ('Ayo, m ka tar ye', "No, I don't have (one)", "Non, je n'en ai pas", None, None),
    ('Pẽng-m', 'Lend me', 'Prête-moi', '"Penge" = lend, borrow.', "« Penge » = prêter, emprunter."),
    ('Taable', 'Table, desk', 'Table, bureau', None, None),
    ('Vʋʋsg', 'Rest, break', 'Repos, récréation', None, None),
], [
    (1, m(None, 'Noaga: "Fo tara gʋls-moogo?" What does he ask?', 'Noaga : « Fo tara gʋls-moogo ? » Que demande-t-il ?', 'Do you have a pen?',
          ['Do you have a pen?', 'Is this your book?', 'Where is the school?', 'Are you hungry?'],
          ['As-tu un stylo ?', "C'est ton livre ?", "Où est l'école ?", 'As-tu faim ?'], talk=talk('ugo', 'Fo tara gʋls-moogo?', False, 'N-ye, m tara!'))),
    (5, m(None, 'You have no pen. What do you answer?', "Tu n'as pas de stylo. Que réponds-tu ?", 'Ayo, m ka tar ye',
          ['Ayo, m ka tar ye', 'N-ye, m tara', 'M bãngame', 'Yaa sõama'])),
    (9, m(None, 'Rasmata: "Pẽng-m f gʋls-moogã." What does she want?', "Rasmata : « Pẽng-m f gʋls-moogã. » Que veut-elle ?", 'To borrow your pen',
          ['To borrow your pen', 'To buy your book', 'To sit at your desk', 'To go home'],
          ['Emprunter ton stylo', 'Acheter ton livre', "S'asseoir à ton bureau", 'Rentrer'])),
    (13, school(None, 'Vʋʋsg wakat ta! Rɩk f korgo.', 'bag', 'Break time has come: take your bag.', "C'est la récréation : prends ton sac.")),
    (17, school(None, 'Yẽes walgã, m biiga.', 'erase', 'Wipe the board, my child.', "Efface le tableau, mon enfant.")),
])

B5 = revision('mo-k3b5-', [B1, B2, B3, B4])

B6 = day('mo-k3b6-', [
    (1, school(None, 'Kelg-y! Yik-y!', 'stand', 'Listen: stand up!', "Écoutez : levez-vous !")),
    (4, school(None, 'Zĩnd-y. Lak f sebrã.', 'book', 'Sit and open your book.', "Asseyez-vous et ouvre ton livre.")),
    (7, m(None, 'Rasmata has no pen. What does she ask you?', "Rasmata n'a pas de stylo. Que te demande-t-elle ?", 'Pẽng-m gʋls-moogo',
          ['Pẽng-m gʋls-moogo', 'Sĩnd-y', 'Yaa sõama', 'M ka mi ye'])),
    (10, school(None, 'Gʋls f yʋʋr walgã zugu.', 'write', 'Write your name on the board.', "Écris ton nom au tableau.", board='clean')),
    (13, m(None, 'The teacher: "Yaa sõama!" You answer:', "L'enseignant : « Yaa sõama ! » Tu réponds :", 'Barka', ['Barka', 'Yaa sõama', 'Maan-m sugri', 'Ayo'])),
    (16, school(None, 'Vʋʋsg wakat ta! Rɩk f korgo.', 'bag', 'Break time: take your bag.', "La récré : prends ton sac.")),
], [B1, B2, B3, B4])

B7 = boss('mo-k3b7-',
          m(None, 'The classroom test. The teacher asks a word you do not know. Best answer?', "L'épreuve de la classe. L'enseignant demande un mot que tu ne connais pas. Meilleure réponse ?",
            'M ka mi ye, maneg n togs', ['M ka mi ye, maneg n togs', 'Yaa sõama', 'Sĩnd-y', 'Ne y zaabre'], talk=talk('elder', 'Gomd-kãngã võor yaa bõe?', False)),
          m(None, 'The teacher smiles: "Fo zãmsa sõama!" What does he say?', "L'enseignant sourit : « Fo zãmsa sõama ! » Que dit-il ?", 'You learned well!',
            ['You learned well!', 'You are late!', 'Go home!', 'Be quiet!'], ['Tu as bien appris !', 'Tu es en retard !', 'Rentre !', 'Tais-toi !'],
            talk=talk('elder', 'Fo zãmsa sõama!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('mo-k3b-1', 'Karme, gʋlse: read and write', 'Karme, gʋlse : lire et écrire', B1),
      ('mo-k3b-2', 'Kelg-y! Sĩnd-y! Class commands', 'Kelg-y ! Sĩnd-y ! Les ordres de la classe', B2),
      ('mo-k3b-3', 'M ka mi ye: when you do not know', 'M ka mi ye : quand tu ne sais pas', B3),
      ('mo-k3b-4', 'Fo tara gʋls-moogo? School things', "Fo tara gʋls-moogo ? Les affaires d'école", B4),
      ('mo-k3b-5', 'Revision: the classroom chest', 'Révision : le coffre de la classe', B5),
      ('mo-k3b-6', 'A school day', "Une journée d'école", B6),
      ('mo-k3b-7', 'The classroom test', "L'épreuve de la classe", B7)]

# ══ Section 3: numbers 11-20 and age ══
A = 'mo-k3c1-'
C1 = topic(A, [
    ('Piig la a ye', 'Eleven', 'Onze', '"Piig la a ye" = ten and one: eleven.', "« Piig la a ye » = dix et un : onze."),
    ('Piig la a yiibu', 'Twelve', 'Douze', None, None),
    ('Piig la a tãabo', 'Thirteen', 'Treize', None, None),
    ('Piig la a naase', 'Fourteen', 'Quatorze', None, None),
    ('Piig la a nu', 'Fifteen', 'Quinze', None, None),
    ('Nii', 'Eight', 'Huit', None, None),
    ('Wɛ', 'Nine', 'Neuf', None, None),
], [
    (1, m(None, 'How is "eleven" made in Mooré?', 'Comment se forme « onze » en mooré ?', 'Ten and one: piig la a ye',
          ['Ten and one: piig la a ye', 'Two fives', 'A new word', 'Twenty minus nine'], ['Dix et un : piig la a ye', 'Deux cinq', 'Un mot nouveau', 'Vingt moins neuf'])),
    (5, count(None, 'Kõ-m bordɩ a nii.', 8, 'woman', 'plantain', '"Nii" = eight.', "« Nii » = huit.")),
    (9, count(None, 'Bordɩ a wɛ.', 9, 'elder', 'plantain', '"Wɛ" = nine.', "« Wɛ » = neuf.")),
    (13, m(None, 'What is "piig la a yiibu"?', "Que vaut « piig la a yiibu » ?", '12', ['12', '2', '20', '11'])),
    (17, count(None, 'Wa ne laas a piiga.', 10, 'woman', 'plate', 'Ten plates: a big family!', "Dix assiettes : une grande famille !", scene='kitchen')),
])

A = 'mo-k3c2-'
C2 = topic(A, [
    ('Piig la a yoobe', 'Sixteen', 'Seize', None, None),
    ('Piig la a yopoe', 'Seventeen', 'Dix-sept', None, None),
    ('Piig la a nii', 'Eighteen', 'Dix-huit', None, None),
    ('Piig la a wɛ', 'Nineteen', 'Dix-neuf', None, None),
    ('Pisi', 'Twenty', 'Vingt', '"Pisi" = twenty. In money it also means 100 francs CFA.', "« Pisi » = vingt. En argent, cela veut aussi dire 100 francs CFA."),
    ('Tõnd fãa', 'All of us', 'Nous tous', None, None),
    ('Sõd-bila', 'Number, digit', 'Chiffre', None, None),
], [
    (2, m(None, 'Which number is "pisi"?', 'Quel nombre est « pisi » ?', '20', ['20', '12', '2', '10'])),
    (6, m(None, 'Count on: piig la a nu, piig la a yoobe, ...?', 'Continue : piig la a nu, piig la a yoobe, ... ?', 'Piig la a yopoe',
          ['Piig la a yopoe', 'Piig la a naase', 'Pisi', 'Piig la a ye'])),
    (10, m(None, 'Rasmata has 19 mangoes. How does she say 19?', 'Rasmata a 19 mangues. Comment dit-elle 19 ?', 'Piig la a wɛ',
           ['Piig la a wɛ', 'Piig la a nii', 'Wɛ', 'Pisi'])),
    (14, m(None, 'At the market, Noaga pays "pisi". How much is that in francs CFA?', 'Au marché, Noaga paie « pisi ». Combien de francs CFA ?', '100 francs',
           ['100 francs', '20 francs', '2 francs', '1000 francs'], ['100 francs', '20 francs', '2 francs', '1000 francs'],
           ex='Mossi count money in 5-franc pieces: pisi (20) = 100 F, piiga (10) = 50 F. The dictionary gives both meanings.',
           exf="Les Mossi comptent l'argent en pièces de 5 F : pisi (20) = 100 F, piiga (10) = 50 F. Le dictionnaire donne les deux sens.")),
    (18, m(None, '"Tõnd fãa, tõnd yaa a pisi." How many are you?', '« Tõnd fãa, tõnd yaa a pisi. » Combien êtes-vous ?', '20', ['20', '12', '10', '2'],
           ex='"Tõnd fãa" = all of us, "tõnd yaa a …" = we are ….', exf="« Tõnd fãa » = nous tous, « tõnd yaa a … » = nous sommes ….")),
])

A = 'mo-k3c3-'
C3 = topic(A, [
    ('Fo tara yʋʋm a wãna?', 'How old are you?', 'Quel âge as-tu ?', 'The dictionary\'s own example: "you have years how many?"', "L'exemple du dictionnaire : « tu as combien d'années ? »"),
    ('M tara yʋʋm a …', 'I am … years old', "J'ai … ans", '"M tara yʋʋm a piiga" = I am ten (I have ten years).', "« M tara yʋʋm a piiga » = j'ai dix ans."),
    ('Yʋʋmde', 'Year', 'Année', '"Yʋʋmde" = a year; plural "yʋʋma".', "« Yʋʋmde » = une année ; pluriel « yʋʋma »."),
    ('Kẽema', 'Older brother or sister', 'Aîné(e)', None, None),
    ('Yao', 'Younger brother or sister', 'Cadet(te)', None, None),
    ('Bila', 'Small, young', 'Petit, jeune', None, None),
], [
    (1, m(None, 'Noaga: "Fo tara yʋʋm a wãna?" What does he ask?', 'Noaga : « Fo tara yʋʋm a wãna ? » Que demande-t-il ?', 'How old are you?',
          ['How old are you?', 'What is your name?', 'Where do you live?', 'How much is it?'],
          ['Quel âge as-tu ?', "Comment tu t'appelles ?", 'Où habites-tu ?', 'Combien ça coûte ?'],
          talk=talk('ugo', 'Fo tara yʋʋm a wãna?', False, 'M tara yʋʋm a piig la a yiibu!'))),
    (5, m(None, 'Noaga: "M tara yʋʋm a piig la a yiibu." How old is he?', 'Noaga : « M tara yʋʋm a piig la a yiibu. » Quel âge a-t-il ?', '12', ['12', '2', '20', '11'])),
    (9, ty(None, 'Say you are ten years old.', 'Dis que tu as dix ans.', 'M tara yʋʋm a piiga')),
    (13, m(None, 'Rasmata is 14, Noaga 12. What is Rasmata to Noaga?', 'Rasmata a 14 ans, Noaga 12. Que représente Rasmata pour Noaga ?', 'Kẽema',
           ['Kẽema', 'Yao', 'Naaba', 'Sãana'],
           ex='"Kẽema" = the older brother or sister; Noaga is her "yao", the younger one.',
           exf="« Kẽema » = l'aîné(e) ; Noaga est son « yao », le cadet.")),
    (17, m(None, 'Yaaba Kulga: "M tara yʋʋm pis-yoobe." Is she young?', 'Yaaba Kulga : « M tara yʋʋm pis-yoobe. » Est-elle jeune ?', 'No, she is 60',
           ['No, she is 60', 'Yes, she is 6', 'Yes, she is 16', 'No, she is 20'], ['Non, elle a 60 ans', 'Oui, elle a 6 ans', 'Oui, elle a 16 ans', 'Non, elle a 20 ans'],
           ex='"Pis-yoobe" = sixty: "pis-" = tens, "yoobe" = six.', exf="« Pis-yoobe » = soixante : « pis- » = dizaines, « yoobe » = six.")),
])

A = 'mo-k3c4-'
C4 = topic(A, [
    ('Daar tẽegre', 'Birthday, anniversary', 'Anniversaire', '"Daare" = day, "tẽegre" = remembering: the day you remember.', "« Daare » = jour, « tẽegre » = souvenir : le jour dont on se souvient."),
    ('Wẽnd na kõ-f yõ-woko', 'May God give you a long life', 'Que Dieu te donne longue vie', 'From the dictionary: the blessing for a long life ("a long nose" = a long breath of life).',
     "Du dictionnaire : la bénédiction pour une longue vie."),
    ('Kũuni', 'Gift', 'Cadeau', None, None),
    ('Sũ-noogo', 'Joy, happiness', 'Joie, bonheur', '"Sũuri" = heart, "noogo" = sweet: a sweet heart.', "« Sũuri » = cœur, « noogo » = doux : un cœur doux."),
    ('Rũnda', 'Today', "Aujourd'hui", None, None),
    ('Rũndã yaa m daar tẽegre', 'Today is my birthday', "Aujourd'hui c'est mon anniversaire", None, None),
], [
    (1, m(None, 'Rasmata: "Rũndã yaa m daar tẽegre!" What do you say?', "Rasmata : « Rũndã yaa m daar tẽegre ! » Que dis-tu ?", 'Wẽnd na kõ-f yõ-woko!',
          ['Wẽnd na kõ-f yõ-woko!', 'Wẽnd na kõ-d bilfu!', 'Maan-m sugri!', 'Sĩnd-y!'], talk=talk('woman', 'Rũndã yaa m daar tẽegre!', True, 'Barka!'))),
    (5, m(None, 'You give Rasmata a present. What is it called?', 'Tu offres un cadeau à Rasmata. Comment ça se dit ?', 'Kũuni', ['Kũuni', 'Sũ-noogo', 'Yʋʋmde', 'Sõd-bila'])),
    (9, m(None, 'Rasmata is 13 today. How does she say it?', "Rasmata a 13 ans aujourd'hui. Comment le dit-elle ?", 'M tara yʋʋm a piig la a tãabo',
          ['M tara yʋʋm a piig la a tãabo', 'M tara yʋʋm a tãabo', 'M tara yʋʋm a pisi', 'M tara yʋʋm a piiga'])),
    (13, cook(None, 'Wa ne rɩɩbã, yaa sũ-noogo!', 'food', 'woman', ['plate', 'wood', 'pepper'], 'A birthday meal: bring the food ("yaa sũ-noogo" = it is a joy).',
              "Un repas d'anniversaire : apporte le repas (« yaa sũ-noogo » = c'est la joie).")),
    (17, ty(None, 'Wish Rasmata a long life for her birthday.', 'Souhaite longue vie à Rasmata pour son anniversaire.', 'Wẽnd na kõ-f yõ-woko')),
])

C5 = revision('mo-k3c5-', [C1, C2, C3, C4])

C6 = day('mo-k3c6-', [
    (1, m(None, "Rasmata's birthday party. Noaga asks her \"Fo tara yʋʋm a wãna?\" She is 13. What does she say?", "La fête de Rasmata. Noaga lui demande « Fo tara yʋʋm a wãna ? » Elle a 13 ans. Que dit-elle ?",
          'M tara yʋʋm a piig la a tãabo', ['M tara yʋʋm a piig la a tãabo', 'M tara yʋʋm a piig la a yoobe', 'M tara yʋʋm a pisi', 'M ka mi ye'])),
    (5, count(None, 'Wa ne laas a piiga.', 10, 'woman', 'plate', 'Ten plates for the party.', "Dix assiettes pour la fête.", scene='kitchen')),
    (9, count(None, 'Kõ-m bordɩ a nii.', 8, 'woman', 'plantain', 'Eight plantains for the party.', "Huit bananes plantains pour la fête.")),
    (13, m(None, 'Everyone blesses Rasmata. What do they say?', "Tout le monde bénit Rasmata. Que disent-ils ?", 'Wẽnd na kõ-f yõ-woko',
           ['Wẽnd na kõ-f yõ-woko', 'Ne y yʋngo', 'Maan-m sugri', 'Sĩnd-y'])),
    (17, m(None, '20 friends come. How many?', '20 amis viennent. Combien ?', 'Pisi', ['Pisi', 'Piig la a yiibu', 'Piiga', 'Piig la a nu'])),
], [C1, C2, C3, C4])

C7 = boss('mo-k3c7-',
          m(None, 'The numbers test. The teacher writes 15. What is it?', "L'épreuve des nombres. L'enseignant écrit 15. Qu'est-ce que c'est ?", 'Piig la a nu',
            ['Piig la a nu', 'Piig la a naase', 'Nu', 'Pisi'], talk=talk('elder', 'Sõd-bil-kãngã yaa wãna?', False)),
          m(None, 'The teacher: "Fo bãngame n sõdẽ!" What does he say?', "L'enseignant : « Fo bãngame n sõdẽ ! » Que dit-il ?", 'You know how to count!',
            ['You know how to count!', 'You are hungry!', 'Go home!', 'Close the book!'], ['Tu sais compter !', 'Tu as faim !', 'Rentre !', 'Ferme le livre !'],
            ex='"Fo bãngame" = you know, "n sõdẽ" = how to count.', exf="« Fo bãngame » = tu sais, « n sõdẽ » = compter.", talk=talk('elder', 'Fo bãngame n sõdẽ!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('mo-k3c-1', 'Piig la a ye: numbers 8-15', 'Piig la a ye : les nombres 8-15', C1),
      ('mo-k3c-2', "Pisi: numbers to twenty", "Pisi : les nombres jusqu'à vingt", C2),
      ('mo-k3c-3', 'Fo tara yʋʋm a wãna? How old are you?', 'Fo tara yʋʋm a wãna ? Quel âge as-tu ?', C3),
      ('mo-k3c-4', 'Daar tẽegre: birthdays', 'Daar tẽegre : les anniversaires', C4),
      ('mo-k3c-5', 'Revision: the numbers chest', 'Révision : le coffre des nombres', C5),
      ('mo-k3c-6', "Rasmata's birthday", "L'anniversaire de Rasmata", C6),
      ('mo-k3c-7', 'The numbers test', "L'épreuve des nombres", C7)]

if __name__ == '__main__':
    lk.write(START, END, 3, {1: S1, 2: S2, 3: S3})
