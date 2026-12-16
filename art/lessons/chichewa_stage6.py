"""Chichewa stage 6, Khitchini ya Amayi (Amayi's kitchen): 3 sections x 7 lessons (12/15, notes/chichewa-plan.md).
Mirrors shona_stage6.py slot for slot (= IGBO stage 6):
  1 Cooking (put things in the pot / the fire / on the table, hungry / thirsty / full, Malawian food, meals)
  2 Daily routine (waking in Chikondi's room, chores, Mwadya?, bedtime)
  3 Around the house (inside / outside, pakhomo, furniture, animals, where things are)
Scenes: kitchen (put mode + counting plates), body (belly, mouth), Chikondi's room, the shop shelves (on / in / under).
Run AFTER chichewa_stage5.py:  python art/lessons/chichewa_stage6.py      Every line needs native review.
Malawian food: nsima + ndiwo, nsinjiro (ground groundnuts), chambo from Lake Malawi, nyama, nkhuku."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


lk, l3, l4, l5 = load('lk', 'chichewa_kit.py'), load('l3', 'chichewa_stage3.py'), load('l4', 'chichewa_stage4.py'), load('l5', 'chichewa_stage5.py')
m, ty, talk, room, act, WHO = lk.m, lk.ty, lk.talk, lk.room, lk.act, lk.WHO
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
cook, count, put, body = l3.cook, l3.count, l4.put, l5.body
START, END = '  // >>> stage-6 (art/lessons/chichewa_stage6.py)', '  // <<< stage-6'

# labels must match KITCHEN_PLACES + the put actions in ActStage.tsx (same as lingala_stage6.py)
KITEM = {'wood': ('the firewood', 'le bois'), 'salt': ('the salt', 'le sel'), 'pepper': ('the pepper', 'le piment'), 'plate': ('the plates', 'les assiettes')}
KPLACE = {'pot': ('in the soup', 'dans la soupe'), 'fire': ('in the fire', 'dans le feu'), 'table': ('on the table', 'sur la table')}


def kput(i, line, prop, place, npc, others, ex, exf):
    pairs = [(prop, place)] + others
    assert len(set(pairs)) == 4, i
    lab = [(f'Put {KITEM[a][0]} {KPLACE[b][0]}', f'Mets {KITEM[a][1]} {KPLACE[b][1]}') for a, b in pairs]
    order = sorted(range(4), key=lambda k: (list(KITEM).index(pairs[k][0]), list(KPLACE).index(pairs[k][1])))
    return m(i, f'Do what {WHO[npc]} says: "{line}"', f'Fais ce que dit {WHO[npc]} : « {line} »', lab[0][0],
             [lab[k][0] for k in order], [lab[k][1] for k in order], lab[0][1], ex, exf,
             act={'scene': 'kitchen', 'line': line, 'npc': npc, 'put': True})


def plates(i, line, n, npc, ex, exf):
    return count(i, line, n, npc, 'plate', ex, exf, scene='kitchen')


# ══ Section 1: cooking (Igbo: cooking with put mode, hungry / thirsty / full, Igbo food, meals, revision, dinner, test) ══
A = 'ny-k6a1-'
A1 = topic(A, [
    ('Kuphika', 'To cook', 'Cuisiner', None, None),
    ('Pamoto', 'On the fire', 'Sur le feu', '"Moto" = fire, "pa-" = on.', "« Moto » = feu, « pa- » = sur."),
    ('Takasa', 'Stir (nsima)', 'Remue (la nsima)', '"Kutakasa" = to stir nsima: it is stirred hard with a flat wooden spoon (mthiko).', "« Kutakasa » = remuer la nsima : on la remue fort avec une cuillère en bois plate (mthiko)."),
    ('Mphika', 'Pot', 'Marmite', None, None),
    ('Thira', 'Pour', 'Verse', None, None),
    ('Pa tebulo', 'On the table', 'Sur la table', None, None),
], [
    (1, m(None, "Chikondi is in Amayi's kitchen: \"Bwera, tiphike!\" What does she say?", "Chikondi est dans la cuisine d'Amayi : « Bwera, tiphike ! » Que dit-elle ?", "Come, let's cook!",
          ["Come, let's cook!", "Come, let's go to school!", "Come, let's dance!", "Come, let's sleep!"],
          ['Viens, cuisinons !', "Viens, allons à l'école !", 'Viens, dansons !', 'Viens, dormons !'],
          talk=talk('woman', 'Bwera, tiphike!', True, 'Chabwino!'))),
    (3, kput(None, 'Ika nkhuni pamoto.', 'wood', 'fire', 'woman', [('wood', 'pot'), ('salt', 'fire'), ('plate', 'table')],
             '"Ika ... pamoto" = put on the fire.', "« Ika ... pamoto » = mets sur le feu.")),
    (6, kput(None, 'Thira mchere mu mphika.', 'salt', 'pot', 'woman', [('salt', 'fire'), ('pepper', 'pot'), ('salt', 'table')],
             '"Thira ... mu mphika" = pour into the pot.', "« Thira ... mu mphika » = verse dans la marmite.")),
    (9, kput(None, 'Ika tsabola mu mphika.', 'pepper', 'pot', 'woman', [('pepper', 'fire'), ('salt', 'pot'), ('wood', 'fire')], 'Pepper into the pot.', "Le piment dans la marmite.")),
    (12, m(None, 'Amayi says "Takasa nsima." What do you do?', 'Amayi dit « Takasa nsima. » Que fais-tu ?', 'Stir the nsima',
           ['Stir the nsima', 'Drink the nsima', 'Throw the nsima', 'Sell the nsima'], ['Remuer la nsima', 'Boire la nsima', 'Jeter la nsima', 'Vendre la nsima'])),
    (15, kput(None, 'Ika mbale pa tebulo.', 'plate', 'table', 'woman', [('plate', 'fire'), ('salt', 'table'), ('pepper', 'table')], 'Plates on the table.', "Les assiettes sur la table.")),
    (18, plates(None, 'Tili anthu atatu. Ndibweretsereni mbale zitatu.', 3, 'woman', 'Three people, three plates ("mbale zitatu").', "Trois personnes, trois assiettes (« mbale zitatu »).")),
])

A = 'ny-k6a2-'
A2 = topic(A, [
    ('Ndili ndi njala', 'I am hungry', "J'ai faim", '"Ndili ndi njala" = I am with hunger.', "« Ndili ndi njala » = je suis avec la faim."),
    ('Ndili ndi ludzu', 'I am thirsty', "J'ai soif", None, None),
    ('Ndakhuta', 'I am full', "J'ai assez mangé", '"Ndakhuta" = I am satisfied, full.', "« Ndakhuta » = je suis rassasié."),
    ('Ndatopa', 'I am tired', 'Je suis fatigué', None, None),
    ('Kudya', 'To eat', 'Manger', None, None),
    ('Kumwa', 'To drink', 'Boire', None, None),
], [
    (1, m(None, 'Kondwani holds his belly: "Ndili ndi njala!" What does he need?', 'Kondwani se tient le ventre : « Ndili ndi njala ! » De quoi a-t-il besoin ?', 'Food',
          ['Food', 'Water', 'Sleep', 'Money'], ['De la nourriture', "De l'eau", 'Dormir', "De l'argent"], talk=talk('ugo', 'Ndili ndi njala!', False))),
    (5, cook(None, 'Ndili ndi ludzu. Ndibweretsereni madzi.', 'water', 'ugo', ['wood', 'plate', 'sit'], '"Ndili ndi ludzu" = I am thirsty.', "« Ndili ndi ludzu » = j'ai soif.")),
    (9, body(None, 'Kodi mimba yanu yakhuta? Ndionetseni.', 'belly', 'woman', '"Yakhuta" = it is full: show your belly.', "« Yakhuta » = il est plein : montre ton ventre.")),
    (13, m(None, 'Amayi offers more nsima. You are full. What do you say?', 'Amayi propose encore de la nsima. Tu as assez mangé. Que dis-tu ?', 'Ayi, ndakhuta, zikomo',
           ['Ayi, ndakhuta, zikomo', 'Inde, ndili ndi njala', 'Ndili ndi ludzu', 'Ndatopa'])),
    (17, ty(None, 'Say you are hungry.', 'Dis que tu as faim.', 'Ndili ndi njala')),
])

A = 'ny-k6a3-'
A3 = topic(A, [
    ('Nsima', 'Maize porridge', 'Bouillie de maïs', '"Nsima" = thick maize porridge, eaten every day with the fingers and a relish (ndiwo).', "« Nsima » = bouillie épaisse de maïs, mangée chaque jour avec les doigts et une sauce (ndiwo)."),
    ('Nsinjiro', 'Ground groundnuts', "Arachides moulues", '"Nsinjiro" = pounded groundnut flour: greens are cooked "ndi nsinjiro".', "« Nsinjiro » = farine d'arachides pilées : les légumes se cuisent « ndi nsinjiro »."),
    ('Nyama', 'Meat', 'Viande', None, None),
    ('Nkhuku', 'Chicken', 'Poulet', None, None),
    ('Chambo', 'Chambo fish', 'Poisson chambo', '"Chambo" = the famous fish of Lake Malawi, fried or grilled with nsima.', "« Chambo » = le célèbre poisson du lac Malawi, frit ou grillé avec la nsima."),
    ('Mtondo', 'Mortar', 'Mortier', None, None),
], [
    (1, m(None, 'Amayi stirs maize flour into boiling water until it is thick. Which dish is she making?', "Amayi remue de la farine de maïs dans l'eau bouillante jusqu'à ce que ce soit épais. Quel plat prépare-t-elle ?", 'Nsima',
          ['Nsima', 'Nsinjiro', 'Nyama', 'Chambo'])),
    (5, m(None, 'Which is made from pounded groundnuts?', "Lequel est fait d'arachides pilées ?", 'Nsinjiro', ['Nsinjiro', 'Nsima', 'Nyama', 'Mtondo'])),
    (9, cook(None, 'Ndibweretsereni nyama.', 'food', 'woman', ['plate', 'wood', 'pepper'], '"Nyama" = meat: bring the food.', "« Nyama » = viande : apporte le repas.")),
    (13, m(None, 'A fish from Lake Malawi, grilled and eaten with nsima. What is it?', "Un poisson du lac Malawi, grillé et mangé avec la nsima. Qu'est-ce que c'est ?", 'Chambo',
           ['Chambo', 'Nsima', 'Ndiwo', 'Nyama'])),
    (17, m(None, '"Nkhuku" is ...?', '« Nkhuku » est ... ?', 'Chicken', ['Chicken', 'Beans', 'Fish', 'Pepper'], ['Du poulet', 'Des haricots', 'Du poisson', 'Du piment'])),
])

A = 'ny-k6a4-'
A4 = topic(A, [
    ("Chakudya cham'mawa", 'Breakfast', 'Petit-déjeuner', None, None),
    ('Chakudya chamasana', 'Lunch', 'Déjeuner', None, None),
    ('Chakudya chamadzulo', 'Dinner', 'Dîner', None, None),
    ('Tiyi ndi buledi', 'Tea and bread', 'Thé et pain', '"Tiyi ndi buledi" = tea and bread: a common breakfast; porridge (phala) is another.', "« Tiyi ndi buledi » = thé et pain : un petit-déjeuner courant ; la bouillie (phala) en est un autre."),
    ('Tiyeni tidye', "Let's eat", 'Mangeons', None, None),
    ('Bwerani tidye', 'Come, let us eat', 'Venez manger avec nous', None, None),
], [
    (1, m(None, 'Early morning, Chikondi has tea and bread. Which meal is it?', 'Tôt le matin, Chikondi prend du thé et du pain. Quel repas ?', "Chakudya cham'mawa",
          ["Chakudya cham'mawa", 'Chakudya chamasana', 'Chakudya chamadzulo', 'Zikomo'])),
    (5, plates(None, 'Chakudya chamasana! Tili anthu asanu.', 5, 'woman', 'Lunch is ready! Five plates.', "Le déjeuner est prêt ! Cinq assiettes.")),
    (9, m(None, 'Someone walks past while you eat. Malawian custom: what do you say?', "Quelqu'un passe pendant que tu manges. La coutume au Malawi : que dis-tu ?", 'Bwerani tidye',
          ['Bwerani tidye', 'Pitani kunyumba', 'Ndakhuta', 'Ulendo wabwino'], ex='You invite a passer-by to eat ("bwerani tidye"); they often answer "Zikomo, ndakhuta".',
          exf="On invite un passant (« bwerani tidye ») ; il répond souvent « Zikomo, ndakhuta ».")),
    (13, cook(None, 'Chakudya chamadzulo chapsa. Bwerani mudzadye!', 'eat', 'woman', ['sit', 'stand', 'water'], 'Dinner is ready: take it and sit.', "Le dîner est prêt : prends et assieds-toi.")),
    (17, ty(None, "Say \"let's eat\".", 'Dis « mangeons ».', 'Tiyeni tidye')),
])

A5 = revision('ny-k6a5-', [A1, A2, A3, A4])

A6 = day('ny-k6a6-', [
    (1, m(None, 'Sunday: the whole family comes. Amayi: "Lero tiphika nsima ndi ndiwo!" What will you cook?', 'Dimanche : toute la famille vient. Amayi : « Lero tiphika nsima ndi ndiwo ! » Que cuisinez-vous ?',
          'Nsima and relish', ['Nsima and relish', 'Bread and tea', 'Only meat', 'Rice'], ['Nsima et sauce', 'Pain et thé', 'Seulement de la viande', 'Du riz'])),
    (4, kput(None, 'Ika nkhuni pamoto.', 'wood', 'fire', 'woman', [('wood', 'table'), ('pepper', 'fire'), ('plate', 'pot')], 'Wood on the fire.', "Du bois sur le feu.")),
    (7, kput(None, 'Ika tsabola mu mphika.', 'pepper', 'pot', 'woman', [('pepper', 'table'), ('salt', 'fire'), ('wood', 'pot')], 'Pepper into the pot.', "Le piment dans la marmite.")),
    (10, plates(None, 'Tili anthu asanu ndi mmodzi. Ndibweretsereni mbale zisanu ndi imodzi.', 6, 'woman', 'Six of us.', "Nous sommes six.")),
    (13, cook(None, 'Chakudya chapsa. Bweretsani.', 'food', 'woman', ['plate', 'wood', 'pepper'], 'Bring the food.', "Apporte le repas.")),
    (16, m(None, 'After the meal Agogo says "Ndakhuta!" What does it mean?', 'Après le repas Agogo dit « Ndakhuta ! » Que veut-il dire ?', 'I am full',
           ['I am full', 'I am hungry', 'I am tired', 'I am sick'], ["J'ai assez mangé", "J'ai faim", 'Je suis fatigué', 'Je suis malade'])),
], [A1, A2, A3, A4])

A7 = boss('ny-k6a7-',
          kput(None, 'Yesa! Thira mchere mu mphika.', 'salt', 'pot', 'woman', [('salt', 'table'), ('pepper', 'fire'), ('wood', 'pot')],
               "Amayi's test (yesa = try): salt into the pot.", "L'épreuve d'Amayi (yesa = essaie) : le sel dans la marmite."),
          m(None, 'Amayi tastes: "Ndinu wophika!" What are you?', 'Amayi goûte : « Ndinu wophika ! » Que es-tu ?', 'A cook',
            ['A cook', 'A trader', 'A drummer', 'A guest'], ['Un cuisinier', 'Un commerçant', 'Un tambourineur', 'Un invité'],
            ex='"Wophika" = a cook: your title for this stage!', exf="« Wophika » = un cuisinier : ton titre !", talk=talk('woman', 'Mwachita bwino! Ndinu wophika!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('ny-k6a-1', 'Tiphike! Cooking with Amayi', 'Tiphike ! Cuisiner avec Amayi', A1),
      ('ny-k6a-2', 'Ndili ndi njala: hungry, thirsty, full', 'Ndili ndi njala : faim, soif, rassasié', A2),
      ('ny-k6a-3', 'Nsima, nsinjiro, chambo: Malawian food', 'Nsima, nsinjiro, chambo : la cuisine du Malawi', A3),
      ('ny-k6a-4', "Chakudya cham'mawa to dinner: meals", 'Du petit-déjeuner au dîner : les repas', A4),
      ('ny-k6a-5', 'Revision: the kitchen chest', 'Révision : le coffre de la cuisine', A5),
      ('ny-k6a-6', 'Sunday family dinner', 'Le dîner du dimanche', A6),
      ('ny-k6a-7', "Amayi's cooking test", "L'épreuve de cuisine d'Amayi", A7)]

# ══ Section 2: daily routine (Igbo: morning room, chores, ị riela nri?, bedtime) ══
A = 'ny-k6b1-'
B1 = topic(A, [
    ('Dzuka', 'Wake up', 'Réveille-toi', None, None),
    ('Kwacha', 'It is dawn', "C'est l'aube", '"Kwacha" = dawn has come; the money of Malawi has the same name.', "« Kwacha » = l'aube est arrivée ; la monnaie du Malawi porte le même nom."),
    ('Nyali', 'Lamp, light', 'Lampe, lumière', None, None),
    ('Zimitsa nyali', 'Turn off the light', 'Éteins la lumière', None, None),
    ('Tsegula chitseko', 'Open the door', 'Ouvre la porte', None, None),
    ('Chitseko', 'Door', 'Porte', None, None),
], [
    (1, m(None, 'Amayi knocks: "Chikondi, dzuka! Kwacha!" What does she want?', 'Amayi frappe : « Chikondi, dzuka ! Kwacha ! » Que veut-elle ?', 'Chikondi to wake up',
          ['Chikondi to wake up', 'Chikondi to sleep', 'Chikondi to cook', 'Chikondi to leave'], ['Que Chikondi se réveille', 'Que Chikondi dorme', 'Que Chikondi cuisine', 'Que Chikondi parte'])),
    (4, room(None, 'Kwacha. Zimitsa nyali.', 'lamp', 'closed', 'on', 'It is dawn: put out the lamp.', "C'est l'aube : éteins la lampe.")),
    (8, room(None, 'Chonde, tsegula chitseko.', 'door', 'closed', 'off', 'Open the door for the morning air.', "Ouvre la porte pour l'air du matin.")),
    (12, m(None, 'Chikondi answers Amayi in the morning. Which greeting?', 'Chikondi répond à Amayi le matin. Quelle salutation ?', 'Mwadzuka bwanji, Amayi?',
           ['Mwadzuka bwanji, Amayi?', 'Gonani bwino, Amayi', 'Tionana mawa, Amayi', 'Ulendo wabwino, Amayi'])),
    (16, ty(None, 'Say "wake up".', 'Dis « réveille-toi ».', 'Dzuka')),
])

A = 'ny-k6b2-'
B2 = topic(A, [
    ('Kusamba', 'To wash, bathe', 'Se laver', None, None),
    ('Tsuka mano', 'Brush your teeth', 'Brosse-toi les dents', None, None),
    ('Kusesa', 'To sweep', 'Balayer', None, None),
    ('Vala', 'Put on, wear', 'Mets (un vêtement)', None, None),
    ('Kutunga madzi', 'To fetch water', "Puiser de l'eau", None, None),
    ('Ntchito', 'Work, chore', 'Travail, corvée', None, None),
], [
    (1, m(None, 'First thing in the morning, Kondwani sweeps the yard. What is he doing?', 'Tôt le matin, Kondwani balaie la cour. Que fait-il ?', 'Akusesa',
          ['Akusesa', 'Akusamba', 'Akudya', 'Akugona'],
          ex='"Akusesa" = he is sweeping. Children sweep the yard (bwalo) before school.', exf="« Akusesa » = il balaie. Les enfants balaient la cour (bwalo) avant l'école.")),
    (5, m(None, 'Amayi: "Pita ukasambe!" What should you do?', 'Amayi : « Pita ukasambe ! » Que dois-tu faire ?', 'Go and bathe', ['Go and bathe', 'Go to sleep', 'Go to school', 'Go and eat'],
          ['Aller te laver', 'Aller dormir', "Aller à l'école", 'Aller manger'])),
    (9, cook(None, 'Pita ukatunge madzi, ubweretse.', 'water', 'woman', ['wood', 'plate', 'sit'], '"Kutunga madzi" = fetch water: bring the water.', "« Kutunga madzi » = puiser de l'eau : apporte l'eau.")),
    (13, body(None, 'Tsuka mano. Ndionetse pakamwa pako.', 'mouth', 'woman', 'Brushed? Show your mouth.', "Brossé ? Montre ta bouche.")),
    (17, m(None, 'Before school you put on your uniform. Which word?', "Avant l'école tu mets ton uniforme. Quel mot ?", 'Vala', ['Vala', 'Kusesa', 'Kusamba', 'Kudya'])),
])

A = 'ny-k6b3-'
B3 = topic(A, [
    ('Mwadya?', 'Have you eaten?', 'Avez-vous mangé ?', '"Mwadya?" = have you eaten? An everyday sign of care.', "« Mwadya ? » = avez-vous mangé ? Un signe d'attention."),
    ('Ndadya', 'I have eaten', "J'ai mangé", None, None),
    ('Sindinadye', 'I have not eaten yet', "Je n'ai pas encore mangé", None, None),
    ('Ndabwera kunyumba', 'I am back home', 'Je suis rentré', None, None),
    ('Ndikufuna kugona', 'I want to sleep', 'Je veux dormir', None, None),
    ('Gona', 'Sleep, lie down', 'Dors, couche-toi', None, None),
], [
    (1, m(None, 'Kondwani comes home from school. Amayi asks "Mwadya?" What does she want to know?', "Kondwani rentre de l'école. Amayi demande « Mwadya ? » Que veut-elle savoir ?", 'If he has eaten',
          ['If he has eaten', 'If he has slept', 'If he has money', 'If he is sick'], ["S'il a mangé", "S'il a dormi", "S'il a de l'argent", "S'il est malade"],
          talk=talk('woman', 'Mwadya?', False, 'Ayi, sindinadye!'))),
    (5, m(None, 'You ate at school. What do you answer?', "Tu as mangé à l'école. Que réponds-tu ?", 'Inde, ndadya', ['Inde, ndadya', 'Ayi, sindinadye', 'Ndatopa', 'Ndabwera kunyumba'])),
    (9, cook(None, 'Simunadye? Bwerani mudzadye!', 'eat', 'woman', ['sit', 'stand', 'water'], 'Not eaten yet? Come and eat!', "Pas encore mangé ? Viens manger !")),
    (13, m(None, 'Chikondi yawns: "Ndatopa, ndikufuna kugona." What does she want?', 'Chikondi bâille : « Ndatopa, ndikufuna kugona. » Que veut-elle ?', 'To sleep',
           ['To sleep', 'To eat', 'To dance', 'To shop'], ['Dormir', 'Manger', 'Danser', 'Faire des courses'])),
    (17, ty(None, 'Say you have eaten.', 'Dis que tu as mangé.', 'Ndadya')),
])

A = 'ny-k6b4-'
B4 = topic(A, [
    ('Gonani bwino', 'Sleep well', 'Dormez bien', '"Gonani bwino" = sleep well; the answer is "Inunso" = you too.', "« Gonani bwino » = dormez bien ; on répond « Inunso » = vous aussi."),
    ('Yatsa nyali', 'Turn on the light', 'Allume la lumière', None, None),
    ('Tseka chitseko', 'Close the door', 'Ferme la porte', None, None),
    ('Usiku', 'Night', 'Nuit', None, None),
    ('Tionana mawa', 'See you tomorrow', 'À demain', None, None),
    ('Maloto', 'Dream', 'Rêve', None, None),
], [
    (1, room(None, 'Kwada. Yatsa nyali.', 'lamp', 'open', 'off', 'It is dark: light the lamp.', "Il fait nuit : allume la lampe.")),
    (5, room(None, 'Tseka chitseko.', 'door', 'open', 'on', 'Close the door for the night.', "Ferme la porte pour la nuit.")),
    (9, m(None, 'Amayi goes to bed. What do you say?', 'Amayi va se coucher. Que dis-tu ?', 'Gonani bwino, Amayi', ['Gonani bwino, Amayi', 'Moni, Amayi', 'Ulendo wabwino, Amayi', 'Mwachita bwino, Amayi'],
          talk=talk('woman', 'Ndikupita kukagona.', False, 'Gonani bwino!'))),
    (13, room(None, 'Zimitsa nyali, gona.', 'lamp', 'closed', 'on', 'Lamp off and sleep.', "Éteins la lampe et dors.")),
    (17, m(None, '"Tionana mawa!" means ...?', '« Tionana mawa ! » veut dire ... ?', 'See you tomorrow', ['See you tomorrow', 'Good morning', 'Welcome', 'Well done'],
           ['À demain', 'Bonjour', 'Bienvenue', 'Bravo'])),
])

B5 = revision('ny-k6b5-', [B1, B2, B3, B4])

B6 = day('ny-k6b6-', [
    (1, room(None, 'Chikondi, dzuka! Zimitsa nyali.', 'lamp', 'closed', 'on', 'Morning: lamp off.', "Le matin : éteins la lampe.")),
    (4, room(None, 'Tsegula chitseko.', 'door', 'closed', 'off', 'Open the door.', "Ouvre la porte.")),
    (7, cook(None, 'Pita ukatunge madzi.', 'water', 'woman', ['wood', 'plate', 'sit'], 'Fetch water.', "Va chercher de l'eau.")),
    (10, m(None, 'After school: "Mwadya?" You have not eaten. You say:', "Après l'école : « Mwadya ? » Tu n'as pas mangé. Tu dis :", 'Ayi, sindinadye',
           ['Ayi, sindinadye', 'Inde, ndadya', 'Ndakhuta', 'Gonani bwino'])),
    (13, cook(None, 'Bwerani mudzadye!', 'eat', 'woman', ['sit', 'stand', 'water'], 'Come and eat.', "Viens manger.")),
    (16, room(None, 'Usiku. Tseka chitseko.', 'door', 'open', 'on', 'Night: close the door.', "La nuit : ferme la porte.")),
], [B1, B2, B3, B4])

B7 = boss('ny-k6b7-',
          m(None, 'The routine test. Put the day in order: wake up, bathe, eat, sleep.', "L'épreuve de la routine. Mets la journée dans l'ordre : réveil, toilette, repas, sommeil.",
            'Dzuka, samba, idya, gona', ['Dzuka, samba, idya, gona', 'Gona, idya, samba, dzuka', 'Idya, gona, dzuka, samba', 'Samba, gona, dzuka, idya'],
            talk=talk('woman', 'Ndionetseni tsiku lanu.', False)),
          m(None, 'Amayi: "Mumachita zinthu bwino!" What does she say?', 'Amayi : « Mumachita zinthu bwino ! » Que dit-elle ?', 'You do things well!',
            ['You do things well!', 'You are dirty!', 'You are late!', 'Go to sleep!'], ['Tu fais bien les choses !', 'Tu es sale !', 'Tu es en retard !', 'Va dormir !'],
            ex='"Mumachita" = you do, "zinthu" = things.', exf="« Mumachita » = vous faites, « zinthu » = les choses.",
            talk=talk('woman', 'Mumachita zinthu bwino!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('ny-k6b-1', 'Dzuka! Kwacha: waking up', 'Dzuka ! Kwacha : le réveil', B1),
      ('ny-k6b-2', 'Kusamba, kusesa: morning chores', 'Kusamba, kusesa : les corvées du matin', B2),
      ('ny-k6b-3', 'Mwadya? After school', "Mwadya ? Après l'école", B3),
      ('ny-k6b-4', 'Gonani bwino: bedtime', 'Gonani bwino : le coucher', B4),
      ('ny-k6b-5', 'Revision: the routine chest', 'Révision : le coffre de la routine', B5),
      ('ny-k6b-6', "A day in Chikondi's house", 'Une journée chez Chikondi', B6),
      ('ny-k6b-7', 'The routine test', "L'épreuve de la routine", B7)]

# ══ Section 3: around the house (Igbo: inside / outside, furniture, animals, where things are) ══
A = 'ny-k6c1-'
C1 = topic(A, [
    ('Nyumba', 'House', 'Maison', None, None),
    ('Mkati', 'Inside', 'Dedans', None, None),
    ('Panja', 'Outside', 'Dehors', None, None),
    ('Pakhomo', 'Home, homestead', 'La maison, la concession', '"Pakhomo" = at home: the houses and the swept yard (bwalo) of the family.', "« Pakhomo » = à la maison : les maisons et la cour balayée (bwalo) de la famille."),
    ('Chipinda chogona', 'Bedroom', 'Chambre', None, None),
    ('Bedi', 'Bed', 'Lit', None, None),
], [
    (1, m(None, 'In the village, several houses stand around one swept yard. What is the whole home called?', 'Au village, plusieurs maisons entourent une cour balayée. Comment se dit tout le chez-soi ?', 'Pakhomo',
          ['Pakhomo', 'Bedi', 'Chitseko', 'Nyali'])),
    (5, m(None, 'It is raining. Amayi: "Lowani mkati!" Where should you go?', 'Il pleut. Amayi : « Lowani mkati ! » Où dois-tu aller ?', 'Inside', ['Inside', 'Outside', 'To the market', 'To school'],
          ['Dedans', 'Dehors', 'Au marché', "À l'école"])),
    (9, m(None, 'The children play ... (outside)', 'Les enfants jouent ... (dehors)', 'Panja', ['Panja', 'Mkati', 'Pabedi', 'Mu mphika'])),
    (13, room(None, 'Pita ukasewere panja. Tsegula chitseko.', 'door', 'closed', 'on', '"Kusewera" = to play: open the door and go out.', "« Kusewera » = jouer : ouvre la porte et sors.")),
    (17, m(None, 'Where do you sleep?', 'Où dors-tu ?', 'Pabedi', ['Pabedi', 'Mu mphika', 'Pamsika', 'Pamoto'], ex='"Pabedi" = on the bed.', exf="« Pabedi » = sur le lit.")),
])

A = 'ny-k6c2-'
C2 = topic(A, [
    ('Mpando', 'Chair', 'Chaise', None, None),
    ('Tebulo', 'Table', 'Table', None, None),
    ('Dengu', 'Basket', 'Panier', None, None),
    ('Zenera', 'Window', 'Fenêtre', None, None),
    ('Shelefu', 'Shelf', 'Étagère', None, None),
    ('Mpando wa Agogo', "Grandfather's chair", "La chaise d'Agogo", "\"Mpando wa Agogo\" = the elder's chair: the best seat is kept for the oldest person.", "« Mpando wa Agogo » = la chaise de l'ancien : la meilleure place est pour le plus âgé."),
], [
    (2, m(None, 'Agogo comes in. The best chair is free. Who sits there?', "Agogo entre. La meilleure chaise est libre. Qui s'y assoit ?", 'Agogo, the elder',
          ['Agogo, the elder', 'The youngest child', 'Nobody ever', 'The goat'], ["Agogo, l'ancien", 'Le plus jeune', 'Jamais personne', 'La chèvre'])),
    (6, put(None, 'Ika sopo pa tebulo.', 'soap', 'shelf', 'woman', [('soap', 'basket'), ('bread', 'shelf'), ('soap', 'bench')], 'Soap on the table.', "Le savon sur la table.")),
    (10, put(None, 'Ika buledi mu dengu.', 'bread', 'basket', 'woman', [('bread', 'shelf'), ('eggs', 'basket'), ('bread', 'bench')], 'Bread in the basket.', "Le pain dans le panier.")),
    (14, m(None, 'Chikondi looks out at the rain. What does she open?', "Chikondi regarde la pluie dehors. Qu'ouvre-t-elle ?", 'Zenera', ['Zenera', 'Mphika', 'Bedi', 'Mpando'])),
    (18, put(None, 'Ika mafuta pansi pa benchi.', 'oil', 'bench', 'elder', [('oil', 'shelf'), ('oil', 'basket'), ('rice', 'bench')], 'Oil under the bench.', "L'huile sous le banc.")),
])

A = 'ny-k6c3-'
C3 = topic(A, [
    ('Mbuzi', 'Goat', 'Chèvre', None, None),
    ('Nkhuku', 'Chicken', 'Poule', None, None),
    ('Galu', 'Dog', 'Chien', None, None),
    ('Mphaka', 'Cat', 'Chat', None, None),
    ('Kalulu', 'Hare', 'Lièvre', '"Kalulu" = hare: the clever hero of many Chewa tales.', "« Kalulu » = lièvre : le héros rusé de beaucoup de contes chewa."),
    ("Ng'ombe", 'Cow', 'Vache', "\"Ng'ombe\" = cattle: kept in the kraal (khola) near the homestead.", "« Ng'ombe » = bétail : gardé dans l'enclos (khola) près de la concession."),
], [
    (1, m(None, 'Which animal says "baa" in the yard?', 'Quel animal fait « bêê » dans la cour ?', 'Mbuzi', ['Mbuzi', 'Nkhuku', 'Galu', 'Mphaka'])),
    (5, m(None, 'The nkhuku wakes everyone at dawn. What is it?', "La nkhuku réveille tout le monde à l'aube. Qu'est-ce que c'est ?", 'Chicken', ['Chicken', 'Goat', 'Cat', 'Cow'],
          ['Poule', 'Chèvre', 'Chat', 'Vache'])),
    (9, m(None, 'Which animal is the clever hero of Chewa tales?', 'Quel animal est le héros rusé des contes chewa ?', 'Kalulu', ['Kalulu', 'Galu', "Ng'ombe", 'Mbuzi'])),
    (13, m(None, 'The galu guards the house. What is it?', "Le galu garde la maison. Qu'est-ce que c'est ?", 'Dog', ['Dog', 'Cat', 'Hare', 'Goat'],
           ['Chien', 'Chat', 'Lièvre', 'Chèvre'])),
    (17, ty(None, 'Type "cat" in Chichewa.', 'Écris « chat » en chichewa.', 'Mphaka')),
])

A = 'ny-k6c4-'
C4 = topic(A, [
    ('Ili kuti?', 'Where is it?', 'Où est-ce ?', '"Ili kuti?" = where is it? The first part changes with the thing: nyali ili kuti?, mchere uli kuti?, dengu lili kuti?', "« Ili kuti ? » = où est-ce ? Le début change avec la chose : nyali ili kuti ?, mchere uli kuti ?, dengu lili kuti ?"),
    ('Ili pa tebulo', 'It is on the table', "C'est sur la table", None, None),
    ('Ili mu dengu', 'It is in the basket', "C'est dans le panier", None, None),
    ('Ili pansi pa mpando', 'It is under the chair', "C'est sous la chaise", None, None),
    ('Pambali', 'Beside', 'À côté', None, None),
    ('Patsogolo', 'In front', 'Devant', None, None),
], [
    (1, m(None, 'Amayi: "Nyali yanga ili kuti?" It is on the table. What do you say?', 'Amayi : « Nyali yanga ili kuti ? » Elle est sur la table. Que dis-tu ?', 'Ili pa tebulo',
          ['Ili pa tebulo', 'Ili mu dengu', 'Ili pansi pa mpando', 'Ili kutali'], talk=talk('woman', 'Nyali yanga ili kuti?', False))),
    (5, put(None, 'Ika mazira mu dengu.', 'eggs', 'basket', 'woman', [('eggs', 'shelf'), ('sugar', 'basket'), ('eggs', 'bench')], 'Eggs in the basket.', "Les œufs dans le panier.")),
    (9, m(None, 'The cat sleeps under the chair. Which is right?', 'Le chat dort sous la chaise. Lequel est juste ?', 'Mphaka akugona pansi pa mpando',
          ['Mphaka akugona pansi pa mpando', 'Mphaka akugona pa tebulo', 'Mphaka akugona mu dengu', 'Mphaka ali ku msika'])),
    (13, put(None, 'Ika shuga pansi pa benchi.', 'sugar', 'bench', 'woman', [('sugar', 'shelf'), ('sugar', 'basket'), ('soap', 'bench')], 'Sugar under the bench.', "Le sucre sous le banc.")),
    (17, m(None, 'Kondwani stands beside Chikondi. Which word?', 'Kondwani est debout à côté de Chikondi. Quel mot ?', 'Pambali', ['Pambali', 'Patsogolo', 'Pansi', 'Mkati'])),
])

C5 = revision('ny-k6c5-', [C1, C2, C3, C4])

C6 = day('ny-k6c6-', [
    (1, m(None, 'Saturday cleaning! Amayi: "Sesa bwalo." Where do you sweep?', 'Ménage du samedi ! Amayi : « Sesa bwalo. » Où balaies-tu ?', 'The yard', ['The yard', 'The road', 'The market', 'The school'],
          ['La cour', 'La route', 'Le marché', "L'école"])),
    (4, put(None, 'Ika buledi pa tebulo.', 'bread', 'shelf', 'woman', [('bread', 'basket'), ('eggs', 'shelf'), ('bread', 'bench')], 'Bread on the table.', "Le pain sur la table.")),
    (7, m(None, 'The goat came into the house! Where must it go?', 'La chèvre est entrée dans la maison ! Où doit-elle aller ?', 'Panja', ['Panja', 'Mkati', 'Pabedi', 'Mu mphika'])),
    (10, room(None, 'Tsegula chitseko, mbuzi ituluke.', 'door', 'closed', 'on', 'Open the door to let the goat out ("ituluke" = so it goes out).', "Ouvre la porte pour faire sortir la chèvre (« ituluke » = qu'elle sorte).")),
    (13, put(None, 'Ika mafuta pansi pa benchi.', 'oil', 'bench', 'woman', [('oil', 'shelf'), ('oil', 'basket'), ('rice', 'bench')], 'Oil under the bench.', "L'huile sous le banc.")),
    (16, m(None, 'Clean house! Amayi: "Mwachita bwino!" You answer:', 'Maison propre ! Amayi : « Mwachita bwino ! » Tu réponds :', 'Zikomo, Amayi', ['Zikomo, Amayi', 'Mwachita bwino', 'Gonani bwino', 'Ndakhuta'])),
], [C1, C2, C3, C4])

C7 = boss('ny-k6c7-',
          m(None, 'The house test. Amayi cannot find the salt. It is in the basket. Tell her.', "L'épreuve de la maison. Amayi ne trouve pas le sel. Il est dans le panier. Dis-le-lui.",
            'Uli mu dengu', ['Uli mu dengu', 'Uli pa tebulo', 'Uli pansi pa mpando', 'Uli panja'],
            ex='"Mchere uli kuti?" -> "Uli mu dengu": with mchere, "ili" becomes "uli".', exf="« Mchere uli kuti ? » -> « Uli mu dengu » : avec mchere, « ili » devient « uli ».",
            talk=talk('woman', 'Mchere uli kuti?', False)),
          m(None, 'Amayi: "Mukudziwa nyumba iyi bwino!" What does she say?', 'Amayi : « Mukudziwa nyumba iyi bwino ! » Que dit-elle ?', 'You know this house well!',
            ['You know this house well!', 'You are lost!', 'Go outside!', 'Feed the goat!'], ['Tu connais bien cette maison !', 'Tu es perdu !', 'Va dehors !', 'Nourris la chèvre !'],
            talk=talk('woman', 'Mukudziwa nyumba iyi bwino!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('ny-k6c-1', 'Mkati, panja: inside and outside', 'Mkati, panja : dedans et dehors', C1),
      ('ny-k6c-2', 'Mpando, tebulo: furniture', 'Mpando, tebulo : les meubles', C2),
      ('ny-k6c-3', 'Mbuzi, nkhuku, kalulu: animals', 'Mbuzi, nkhuku, kalulu : les animaux', C3),
      ('ny-k6c-4', 'Ili kuti? Where things are', 'Ili kuti ? Où sont les choses', C4),
      ('ny-k6c-5', 'Revision: the house chest', 'Révision : le coffre de la maison', C5),
      ('ny-k6c-6', 'Saturday cleaning', 'Le ménage du samedi', C6),
      ('ny-k6c-7', 'The house test', "L'épreuve de la maison", C7)]

if __name__ == '__main__':
    lk.write(START, END, 6, {1: S1, 2: S2, 3: S3})
