"""Shona stage 6, Imba yekubikira yaAmai (Amai's kitchen hut): 3 sections x 7 lessons (12/14, notes/shona-plan.md).
Mirrors IGBO stage 6 lesson for lesson:
  1 Cooking (put things in the pot / the fire / on the table, hungry / thirsty / full, Zimbabwean food, meals)
  2 Daily routine (waking in Rufaro's room, chores, Wadya here?, bedtime)
  3 Around the house (inside / outside, the musha, furniture, animals, where things are)
Scenes: kitchen (put mode + counting plates), body (belly, mouth), Rufaro's room, the shop shelves (on / in / under).
Run AFTER shona_stage5.py:  python art/lessons/shona_stage6.py      Every line needs native review.
Zimbabwean food: sadza + muriwo, dovi (peanut butter), muriwo une dovi, mupunga une dovi, nyama, huku."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


lk, l3, l4, l5 = load('lk', 'shona_kit.py'), load('l3', 'shona_stage3.py'), load('l4', 'shona_stage4.py'), load('l5', 'shona_stage5.py')
m, ty, talk, room, act, WHO = lk.m, lk.ty, lk.talk, lk.room, lk.act, lk.WHO
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
cook, count, put, body = l3.cook, l3.count, l4.put, l5.body
START, END = '  // >>> stage-6 (art/lessons/shona_stage6.py)', '  // <<< stage-6'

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
A = 'sn-k6a1-'
A1 = topic(A, [
    ('Kubika', 'To cook', 'Cuisiner', None, None),
    ('Mumoto', 'In the fire', 'Dans le feu', '"Moto" = fire, "mu-" = in.', "« Moto » = feu, « mu- » = dans."),
    ('Runga', 'Stir', 'Remue', '"Kurunga" = to stir: sadza is stirred hard with a wooden stick (mugoti).', "« Kurunga » = remuer : le sadza se remue fort avec un bâton (mugoti)."),
    ('Hari', 'Pot', 'Marmite', None, None),
    ('Dira', 'Pour', 'Verse', None, None),
    ('Patafura', 'On the table', 'Sur la table', None, None),
], [
    (1, m(None, "Rufaro is in Amai's kitchen: \"Huya, tibike!\" What does she say?", "Rufaro est dans la cuisine d'Amai : « Huya, tibike ! » Que dit-elle ?", "Come, let's cook!",
          ["Come, let's cook!", "Come, let's go to school!", "Come, let's dance!", "Come, let's sleep!"],
          ['Viens, cuisinons !', "Viens, allons à l'école !", 'Viens, dansons !', 'Viens, dormons !'],
          talk=talk('woman', 'Huya, tibike!', True, 'Zvakanaka!'))),
    (3, kput(None, 'Isa huni mumoto.', 'wood', 'fire', 'woman', [('wood', 'pot'), ('salt', 'fire'), ('plate', 'table')],
             '"Isa ... mumoto" = put in the fire.', "« Isa ... mumoto » = mets dans le feu.")),
    (6, kput(None, 'Dira munyu muhari.', 'salt', 'pot', 'woman', [('salt', 'fire'), ('pepper', 'pot'), ('salt', 'table')],
             '"Dira ... muhari" = pour into the pot.', "« Dira ... muhari » = verse dans la marmite.")),
    (9, kput(None, 'Isa mhiripiri muhari.', 'pepper', 'pot', 'woman', [('pepper', 'fire'), ('salt', 'pot'), ('wood', 'fire')], 'Pepper into the pot.', "Le piment dans la marmite.")),
    (12, m(None, 'Amai says "Runga sadza." What do you do?', 'Amai dit « Runga sadza. » Que fais-tu ?', 'Stir the sadza',
           ['Stir the sadza', 'Drink the sadza', 'Throw the sadza', 'Sell the sadza'], ['Remuer le sadza', 'Boire le sadza', 'Jeter le sadza', 'Vendre le sadza'])),
    (15, kput(None, 'Isa ndiro patafura.', 'plate', 'table', 'woman', [('plate', 'fire'), ('salt', 'table'), ('pepper', 'table')], 'Plates on the table.', "Les assiettes sur la table.")),
    (18, plates(None, 'Tiri vanhu vatatu. Ndiunzire ndiro nhatu.', 3, 'woman', 'Three people, three plates ("ndiro nhatu").', "Trois personnes, trois assiettes (« ndiro nhatu »).")),
])

A = 'sn-k6a2-'
A2 = topic(A, [
    ('Ndine nzara', 'I am hungry', "J'ai faim", '"Ndine nzara" = I have hunger.', "« Ndine nzara » = j'ai la faim."),
    ('Ndine nyota', 'I am thirsty', "J'ai soif", None, None),
    ('Ndaguta', 'I am full', "J'ai assez mangé", '"Ndaguta" = I am satisfied, full.', "« Ndaguta » = je suis rassasié."),
    ('Ndaneta', 'I am tired', 'Je suis fatigué', None, None),
    ('Kudya', 'To eat, food', 'Manger, nourriture', None, None),
    ('Kunwa', 'To drink', 'Boire', None, None),
], [
    (1, m(None, 'Tinashe holds his belly: "Ndine nzara!" What does he need?', 'Tinashe se tient le ventre : « Ndine nzara ! » De quoi a-t-il besoin ?', 'Food',
          ['Food', 'Water', 'Sleep', 'Money'], ['De la nourriture', "De l'eau", 'Dormir', "De l'argent"], talk=talk('ugo', 'Ndine nzara!', False))),
    (5, cook(None, 'Ndine nyota. Ndiunzire mvura.', 'water', 'ugo', ['wood', 'plate', 'sit'], '"Ndine nyota" = I am thirsty.', "« Ndine nyota » = j'ai soif.")),
    (9, body(None, 'Dumbu rako raguta here? Ndiratidze.', 'belly', 'woman', '"Raguta" = it is full: show your belly.', "« Raguta » = il est plein : montre ton ventre.")),
    (13, m(None, 'Amai offers more sadza. You are full. What do you say?', 'Amai propose encore du sadza. Tu as assez mangé. Que dis-tu ?', 'Kwete, ndaguta, tatenda',
           ['Kwete, ndaguta, tatenda', 'Hongu, ndine nzara', 'Ndine nyota', 'Ndaneta'])),
    (17, ty(None, 'Say you are hungry.', 'Dis que tu as faim.', 'Ndine nzara')),
])

A = 'sn-k6a3-'
A3 = topic(A, [
    ('Sadza', 'Maize porridge', 'Bouillie de maïs', '"Sadza" = thick maize porridge, eaten every day with the fingers and a relish.', "« Sadza » = bouillie épaisse de maïs, mangée chaque jour avec les doigts et une sauce."),
    ('Dovi', 'Peanut butter', "Beurre d'arachide", '"Dovi" = ground peanuts: greens and rice are cooked "une dovi", with peanut butter.', "« Dovi » = arachides moulues : légumes et riz se cuisent « une dovi », au beurre d'arachide."),
    ('Nyama', 'Meat', 'Viande', None, None),
    ('Huku', 'Chicken', 'Poulet', None, None),
    ('Mupunga une dovi', 'Rice with peanut butter', "Riz au beurre d'arachide", None, None),
    ('Duri', 'Mortar', 'Mortier', None, None),
], [
    (1, m(None, 'Amai stirs maize meal into boiling water until it is thick. Which dish is she making?', "Amai remue de la farine de maïs dans l'eau bouillante jusqu'à ce que ce soit épais. Quel plat prépare-t-elle ?", 'Sadza',
          ['Sadza', 'Dovi', 'Nyama', 'Huku'])),
    (5, m(None, 'Which is made from ground peanuts?', 'Lequel est fait d\'arachides moulues ?', 'Dovi', ['Dovi', 'Sadza', 'Nyama', 'Duri'])),
    (9, cook(None, 'Ndiunzire nyama.', 'food', 'woman', ['plate', 'wood', 'pepper'], '"Nyama" = meat: bring the food.', "« Nyama » = viande : apporte le repas.")),
    (13, m(None, 'Rice cooked with peanut butter. What is it?', "Du riz cuit au beurre d'arachide. Qu'est-ce que c'est ?", 'Mupunga une dovi',
           ['Mupunga une dovi', 'Sadza', 'Muriwo', 'Nyama'])),
    (17, m(None, '"Huku" is ...?', '« Huku » est ... ?', 'Chicken', ['Chicken', 'Beans', 'Fish', 'Pepper'], ['Du poulet', 'Des haricots', 'Du poisson', 'Du piment'])),
])

A = 'sn-k6a4-'
A4 = topic(A, [
    ('Chisvusvuro', 'Breakfast', 'Petit-déjeuner', None, None),
    ('Kudya kwemasikati', 'Lunch', 'Déjeuner', None, None),
    ('Kudya kwemanheru', 'Dinner', 'Dîner', None, None),
    ('Tii nechingwa', 'Tea and bread', 'Thé et pain', '"Tii nechingwa" = tea and bread: a common breakfast; porridge (bota) is another.', "« Tii nechingwa » = thé et pain : un petit-déjeuner courant ; la bouillie (bota) en est un autre."),
    ('Ngatidye', "Let's eat", 'Mangeons', None, None),
    ('Huya tidye', 'Come, let us eat', 'Viens manger avec nous', None, None),
], [
    (1, m(None, 'Early morning, Rufaro has tea and bread. Which meal is it?', 'Tôt le matin, Rufaro prend du thé et du pain. Quel repas ?', 'Chisvusvuro',
          ['Chisvusvuro', 'Kudya kwemasikati', 'Kudya kwemanheru', 'Makorokoto'])),
    (5, plates(None, 'Kudya kwemasikati! Tiri vanhu vashanu.', 5, 'woman', 'Lunch is ready! Five plates.', "Le déjeuner est prêt ! Cinq assiettes.")),
    (9, m(None, 'Someone walks past while you eat. Shona custom: what do you say?', "Quelqu'un passe pendant que tu manges. La coutume shona : que dis-tu ?", 'Huya tidye',
          ['Huya tidye', 'Enda kumba', 'Ndaguta', 'Rwendo rwakanaka'], ex='You invite a passer-by to eat ("huya tidye"); they often answer "Tatenda, ndaguta".',
          exf="On invite un passant (« huya tidye ») ; il répond souvent « Tatenda, ndaguta ».")),
    (13, cook(None, 'Kudya kwemanheru kwaibva. Huyai mudye!', 'eat', 'woman', ['sit', 'stand', 'water'], 'Dinner is ready: take it and sit.', "Le dîner est prêt : prends et assieds-toi.")),
    (17, ty(None, "Say \"let's eat\".", 'Dis « mangeons ».', 'Ngatidye')),
])

A5 = revision('sn-k6a5-', [A1, A2, A3, A4])

A6 = day('sn-k6a6-', [
    (1, m(None, 'Sunday: the whole family comes. Amai: "Nhasi tichabika sadza nemuriwo!" What will you cook?', 'Dimanche : toute la famille vient. Amai : « Nhasi tichabika sadza nemuriwo ! » Que cuisinez-vous ?',
          'Sadza and greens', ['Sadza and greens', 'Bread and tea', 'Only meat', 'Rice'], ['Sadza et légumes', 'Pain et thé', 'Seulement de la viande', 'Du riz'])),
    (4, kput(None, 'Isa huni mumoto.', 'wood', 'fire', 'woman', [('wood', 'table'), ('pepper', 'fire'), ('plate', 'pot')], 'Wood on the fire.', "Du bois dans le feu.")),
    (7, kput(None, 'Isa mhiripiri muhari.', 'pepper', 'pot', 'woman', [('pepper', 'table'), ('salt', 'fire'), ('wood', 'pot')], 'Pepper into the pot.', "Le piment dans la marmite.")),
    (10, plates(None, 'Tiri vanhu vatanhatu. Ndiunzire ndiro nhanhatu.', 6, 'woman', 'Six of us.', "Nous sommes six.")),
    (13, cook(None, 'Chikafu chaibva. Chiunze.', 'food', 'woman', ['plate', 'wood', 'pepper'], 'Bring the food.', "Apporte le repas.")),
    (16, m(None, 'After the meal Sekuru says "Ndaguta!" What does it mean?', 'Après le repas Sekuru dit « Ndaguta ! » Que veut-il dire ?', 'I am full',
           ['I am full', 'I am hungry', 'I am tired', 'I am sick'], ["J'ai assez mangé", "J'ai faim", 'Je suis fatigué', 'Je suis malade'])),
], [A1, A2, A3, A4])

A7 = boss('sn-k6a7-',
          kput(None, 'Edza! Dira munyu muhari.', 'salt', 'pot', 'woman', [('salt', 'table'), ('pepper', 'fire'), ('wood', 'pot')],
               "Amai's test (edza = try): salt into the pot.", "L'épreuve d'Amai (edza = essaie) : le sel dans la marmite."),
          m(None, 'Amai tastes: "Uri mubiki!" What are you?', 'Amai goûte : « Uri mubiki ! » Que es-tu ?', 'A cook',
            ['A cook', 'A trader', 'A drummer', 'A guest'], ['Un cuisinier', 'Un commerçant', 'Un tambourineur', 'Un invité'],
            ex='"Mubiki" = a cook: your title for this stage!', exf="« Mubiki » = un cuisinier : ton titre !", talk=talk('woman', 'Waita zvakanaka! Uri mubiki!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('sn-k6a-1', 'Tibike! Cooking with Amai', 'Tibike ! Cuisiner avec Amai', A1),
      ('sn-k6a-2', 'Ndine nzara: hungry, thirsty, full', 'Ndine nzara : faim, soif, rassasié', A2),
      ('sn-k6a-3', 'Sadza, dovi, nyama: Zimbabwean food', 'Sadza, dovi, nyama : la cuisine zimbabwéenne', A3),
      ('sn-k6a-4', 'Chisvusvuro to dinner: meals', 'Du petit-déjeuner au dîner : les repas', A4),
      ('sn-k6a-5', 'Revision: the kitchen chest', 'Révision : le coffre de la cuisine', A5),
      ('sn-k6a-6', 'Sunday family dinner', 'Le dîner du dimanche', A6),
      ('sn-k6a-7', "Amai's cooking test", "L'épreuve de cuisine d'Amai", A7)]

# ══ Section 2: daily routine (Igbo: morning room, chores, ị riela nri?, bedtime) ══
A = 'sn-k6b1-'
B1 = topic(A, [
    ('Muka', 'Wake up', 'Réveille-toi', None, None),
    ('Kwaedza', 'It is morning (day has broken)', 'Le jour est levé', None, None),
    ('Rambi', 'Lamp, light', 'Lampe, lumière', None, None),
    ('Dzima rambi', 'Turn off the light', 'Éteins la lumière', None, None),
    ('Vhura musuwo', 'Open the door', 'Ouvre la porte', None, None),
    ('Musuwo', 'Door', 'Porte', None, None),
], [
    (1, m(None, 'Amai knocks: "Rufaro, muka! Kwaedza!" What does she want?', 'Amai frappe : « Rufaro, muka ! Kwaedza ! » Que veut-elle ?', 'Rufaro to wake up',
          ['Rufaro to wake up', 'Rufaro to sleep', 'Rufaro to cook', 'Rufaro to leave'], ['Que Rufaro se réveille', 'Que Rufaro dorme', 'Que Rufaro cuisine', 'Que Rufaro parte'])),
    (4, room(None, 'Kwaedza. Dzima rambi.', 'lamp', 'closed', 'on', 'It is morning: put out the lamp.', "Le jour s'est levé : éteins la lampe.")),
    (8, room(None, 'Vhura musuwo, ndapota.', 'door', 'closed', 'off', 'Open the door for the morning air.', "Ouvre la porte pour l'air du matin.")),
    (12, m(None, 'Rufaro answers Amai in the morning. Which greeting?', 'Rufaro répond à Amai le matin. Quelle salutation ?', 'Mangwanani, Amai. Mamuka sei?',
           ['Mangwanani, Amai. Mamuka sei?', 'Murare zvakanaka, Amai', 'Manheru, Amai', 'Rwendo rwakanaka, Amai'])),
    (16, ty(None, 'Say "wake up".', 'Dis « réveille-toi ».', 'Muka')),
])

A = 'sn-k6b2-'
B2 = topic(A, [
    ('Kugeza', 'To wash, bathe', 'Se laver', None, None),
    ('Kwesha mazino', 'Brush your teeth', 'Brosse-toi les dents', None, None),
    ('Kutsvaira', 'To sweep', 'Balayer', None, None),
    ('Pfeka', 'Put on, wear', 'Mets (un vêtement)', None, None),
    ('Kuchera mvura', 'To fetch water', "Puiser de l'eau", None, None),
    ('Basa', 'Work, chore', 'Travail, corvée', None, None),
], [
    (1, m(None, 'First thing in the morning, Tinashe sweeps the yard. What is he doing?', 'Tôt le matin, Tinashe balaie la cour. Que fait-il ?', 'Ari kutsvaira',
          ['Ari kutsvaira', 'Ari kugeza', 'Ari kudya', 'Ari kurara'],
          ex='"Ari kutsvaira" = he is sweeping. Children sweep the yard (chivanze) before school.', exf="« Ari kutsvaira » = il balaie. Les enfants balaient la cour (chivanze) avant l'école.")),
    (5, m(None, 'Amai: "Enda unogeza!" What should you do?', 'Amai : « Enda unogeza ! » Que dois-tu faire ?', 'Go and bathe', ['Go and bathe', 'Go to sleep', 'Go to school', 'Go and eat'],
          ['Aller te laver', 'Aller dormir', "Aller à l'école", 'Aller manger'])),
    (9, cook(None, 'Enda unochera mvura, uiunze.', 'water', 'woman', ['wood', 'plate', 'sit'], '"Kuchera mvura" = fetch water: bring the water.', "« Kuchera mvura » = puiser de l'eau : apporte l'eau.")),
    (13, body(None, 'Kwesha mazino. Ndiratidze muromo wako.', 'mouth', 'woman', 'Brushed? Show your mouth.', "Brossé ? Montre ta bouche.")),
    (17, m(None, 'Before school you put on your uniform. Which word?', "Avant l'école tu mets ton uniforme. Quel mot ?", 'Pfeka', ['Pfeka', 'Kutsvaira', 'Kugeza', 'Kudya'])),
])

A = 'sn-k6b3-'
B3 = topic(A, [
    ('Wadya here?', 'Have you eaten?', 'As-tu mangé ?', '"Wadya here?" = have you eaten? An everyday sign of care.', "« Wadya here ? » = as-tu mangé ? Un signe d'attention."),
    ('Ndadya', 'I have eaten', "J'ai mangé", None, None),
    ('Handisati ndadya', 'I have not eaten yet', "Je n'ai pas encore mangé", None, None),
    ('Ndadzoka kumba', 'I am back home', 'Je suis rentré', None, None),
    ('Ndinoda kurara', 'I want to sleep', 'Je veux dormir', None, None),
    ('Rara', 'Sleep, lie down', 'Dors, couche-toi', None, None),
], [
    (1, m(None, 'Tinashe comes home from school. Amai asks "Wadya here?" What does she want to know?', "Tinashe rentre de l'école. Amai demande « Wadya here ? » Que veut-elle savoir ?", 'If he has eaten',
          ['If he has eaten', 'If he has slept', 'If he has money', 'If he is sick'], ["S'il a mangé", "S'il a dormi", "S'il a de l'argent", "S'il est malade"],
          talk=talk('woman', 'Wadya here?', False, 'Kwete, handisati ndadya!'))),
    (5, m(None, 'You ate at school. What do you answer?', "Tu as mangé à l'école. Que réponds-tu ?", 'Hongu, ndadya', ['Hongu, ndadya', 'Kwete, handisati ndadya', 'Ndaneta', 'Ndadzoka kumba'])),
    (9, cook(None, 'Hausati wadya? Huya udye!', 'eat', 'woman', ['sit', 'stand', 'water'], 'Not eaten yet? Come and eat!', "Pas encore mangé ? Viens manger !")),
    (13, m(None, 'Rufaro yawns: "Ndaneta, ndinoda kurara." What does she want?', 'Rufaro bâille : « Ndaneta, ndinoda kurara. » Que veut-elle ?', 'To sleep',
           ['To sleep', 'To eat', 'To dance', 'To shop'], ['Dormir', 'Manger', 'Danser', 'Faire des courses'])),
    (17, ty(None, 'Say you have eaten.', 'Dis que tu as mangé.', 'Ndadya')),
])

A = 'sn-k6b4-'
B4 = topic(A, [
    ('Rara zvakanaka', 'Sleep well', 'Dors bien', '"Rara zvakanaka" to a friend; to an elder or a parent say "Murare zvakanaka".', "« Rara zvakanaka » à un ami ; à un aîné ou un parent dis « Murare zvakanaka »."),
    ('Batidza rambi', 'Turn on the light', 'Allume la lumière', None, None),
    ('Vhara musuwo', 'Close the door', 'Ferme la porte', None, None),
    ('Usiku', 'Night', 'Nuit', None, None),
    ('Tichaonana mangwana', 'See you tomorrow', 'À demain', None, None),
    ('Chiroto', 'Dream', 'Rêve', None, None),
], [
    (1, room(None, 'Kwasviba. Batidza rambi.', 'lamp', 'open', 'off', 'It is dark: light the lamp.', "Il fait nuit : allume la lampe.")),
    (5, room(None, 'Vhara musuwo.', 'door', 'open', 'on', 'Close the door for the night.', "Ferme la porte pour la nuit.")),
    (9, m(None, 'Amai goes to bed. What do you say?', 'Amai va se coucher. Que dis-tu ?', 'Murare zvakanaka, Amai', ['Murare zvakanaka, Amai', 'Mhoro, Amai', 'Rwendo rwakanaka, Amai', 'Waita zvakanaka, Amai'],
          talk=talk('woman', 'Ndava kurara.', False, 'Murare zvakanaka!'))),
    (13, room(None, 'Dzima rambi, rara.', 'lamp', 'closed', 'on', 'Lamp off and sleep.', "Éteins la lampe et dors.")),
    (17, m(None, '"Tichaonana mangwana!" means ...?', '« Tichaonana mangwana ! » veut dire ... ?', 'See you tomorrow', ['See you tomorrow', 'Good morning', 'Welcome', 'Well done'],
           ['À demain', 'Bonjour', 'Bienvenue', 'Bravo'])),
])

B5 = revision('sn-k6b5-', [B1, B2, B3, B4])

B6 = day('sn-k6b6-', [
    (1, room(None, 'Rufaro, muka! Dzima rambi.', 'lamp', 'closed', 'on', 'Morning: lamp off.', "Le matin : éteins la lampe.")),
    (4, room(None, 'Vhura musuwo.', 'door', 'closed', 'off', 'Open the door.', "Ouvre la porte.")),
    (7, cook(None, 'Enda unochera mvura.', 'water', 'woman', ['wood', 'plate', 'sit'], 'Fetch water.', "Va chercher de l'eau.")),
    (10, m(None, 'After school: "Wadya here?" You have not eaten. You say:', "Après l'école : « Wadya here ? » Tu n'as pas mangé. Tu dis :", 'Kwete, handisati ndadya',
           ['Kwete, handisati ndadya', 'Hongu, ndadya', 'Ndaguta', 'Rara zvakanaka'])),
    (13, cook(None, 'Huya udye!', 'eat', 'woman', ['sit', 'stand', 'water'], 'Come and eat.', "Viens manger.")),
    (16, room(None, 'Usiku. Vhara musuwo.', 'door', 'open', 'on', 'Night: close the door.', "La nuit : ferme la porte.")),
], [B1, B2, B3, B4])

B7 = boss('sn-k6b7-',
          m(None, 'The routine test. Put the day in order: wake up, bathe, eat, sleep.', "L'épreuve de la routine. Mets la journée dans l'ordre : réveil, toilette, repas, sommeil.",
            'Muka, geza, idya, rara', ['Muka, geza, idya, rara', 'Rara, idya, geza, muka', 'Idya, rara, muka, geza', 'Geza, rara, muka, idya'],
            talk=talk('woman', 'Ndiratidze zuva rako.', False)),
          m(None, 'Amai: "Unoita zvinhu zvakanaka!" What does she say?', 'Amai : « Unoita zvinhu zvakanaka ! » Que dit-elle ?', 'You do things well!',
            ['You do things well!', 'You are dirty!', 'You are late!', 'Go to sleep!'], ['Tu fais bien les choses !', 'Tu es sale !', 'Tu es en retard !', 'Va dormir !'],
            ex='"Unoita" = you do, "zvinhu" = things.', exf="« Unoita » = tu fais, « zvinhu » = les choses.",
            talk=talk('woman', 'Unoita zvinhu zvakanaka!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('sn-k6b-1', 'Muka! Kwaedza: waking up', 'Muka ! Kwaedza : le réveil', B1),
      ('sn-k6b-2', 'Kugeza, kutsvaira: morning chores', 'Kugeza, kutsvaira : les corvées du matin', B2),
      ('sn-k6b-3', 'Wadya here? After school', "Wadya here ? Après l'école", B3),
      ('sn-k6b-4', 'Rara zvakanaka: bedtime', 'Rara zvakanaka : le coucher', B4),
      ('sn-k6b-5', 'Revision: the routine chest', 'Révision : le coffre de la routine', B5),
      ('sn-k6b-6', "A day in Rufaro's house", 'Une journée chez Rufaro', B6),
      ('sn-k6b-7', 'The routine test', "L'épreuve de la routine", B7)]

# ══ Section 3: around the house (Igbo: inside / outside, furniture, animals, where things are) ══
A = 'sn-k6c1-'
C1 = topic(A, [
    ('Imba', 'House, hut', 'Maison, case', None, None),
    ('Mukati', 'Inside', 'Dedans', None, None),
    ('Panze', 'Outside', 'Dehors', None, None),
    ('Musha', 'Homestead', 'Concession', '"Musha" = the family homestead: round huts and houses around a swept yard (chivanze).', "« Musha » = la concession familiale : cases rondes et maisons autour d'une cour balayée (chivanze)."),
    ('Imba yekurara', 'Bedroom', 'Chambre', None, None),
    ('Mubhedha', 'Bed', 'Lit', None, None),
], [
    (1, m(None, 'In the village, several huts stand around one swept yard. What is the whole home called?', 'Au village, plusieurs cases entourent une cour balayée. Comment se dit tout le chez-soi ?', 'Musha',
          ['Musha', 'Mubhedha', 'Musuwo', 'Rambi'])),
    (5, m(None, 'It is raining. Amai: "Huya mukati!" Where should you go?', 'Il pleut. Amai : « Huya mukati ! » Où dois-tu aller ?', 'Inside', ['Inside', 'Outside', 'To the market', 'To school'],
          ['Dedans', 'Dehors', 'Au marché', "À l'école"])),
    (9, m(None, 'The children play ... (outside)', 'Les enfants jouent ... (dehors)', 'Panze', ['Panze', 'Mukati', 'Pamubhedha', 'Muhari'])),
    (13, room(None, 'Enda unotamba panze. Vhura musuwo.', 'door', 'closed', 'on', '"Kutamba" = to play: open the door and go out.', "« Kutamba » = jouer : ouvre la porte et sors.")),
    (17, m(None, 'Where do you sleep?', 'Où dors-tu ?', 'Pamubhedha', ['Pamubhedha', 'Muhari', 'Pamusika', 'Mumoto'], ex='"Pamubhedha" = on the bed.', exf="« Pamubhedha » = sur le lit.")),
])

A = 'sn-k6c2-'
C2 = topic(A, [
    ('Chigaro', 'Chair', 'Chaise', None, None),
    ('Tafura', 'Table', 'Table', None, None),
    ('Tswanda', 'Basket', 'Panier', None, None),
    ('Hwindo', 'Window', 'Fenêtre', None, None),
    ('Sherufu', 'Shelf', 'Étagère', None, None),
    ('Chigaro chaSekuru', "Grandfather's chair", 'La chaise de Sekuru', "\"Chigaro chaSekuru\" = the elder's chair: the best seat is kept for the oldest person.", "« Chigaro chaSekuru » = la chaise de l'ancien : la meilleure place est pour le plus âgé."),
], [
    (2, m(None, 'Sekuru comes in. The best chair is free. Who sits there?', "Sekuru entre. La meilleure chaise est libre. Qui s'y assoit ?", 'Sekuru, the elder',
          ['Sekuru, the elder', 'The youngest child', 'Nobody ever', 'The goat'], ["Sekuru, l'ancien", 'Le plus jeune', 'Jamais personne', 'La chèvre'])),
    (6, put(None, 'Isa sipo patafura.', 'soap', 'shelf', 'woman', [('soap', 'basket'), ('bread', 'shelf'), ('soap', 'bench')], 'Soap on the table.', "Le savon sur la table.")),
    (10, put(None, 'Isa chingwa mutswanda.', 'bread', 'basket', 'woman', [('bread', 'shelf'), ('eggs', 'basket'), ('bread', 'bench')], 'Bread in the basket.', "Le pain dans le panier.")),
    (14, m(None, 'Rufaro looks out at the rain. What does she open?', "Rufaro regarde la pluie dehors. Qu'ouvre-t-elle ?", 'Hwindo', ['Hwindo', 'Hari', 'Mubhedha', 'Chigaro'])),
    (18, put(None, 'Isa mafuta pasi pechigaro.', 'oil', 'bench', 'elder', [('oil', 'shelf'), ('oil', 'basket'), ('rice', 'bench')], 'Oil under the bench.', "L'huile sous le banc.")),
])

A = 'sn-k6c3-'
C3 = topic(A, [
    ('Mbudzi', 'Goat', 'Chèvre', None, None),
    ('Huku', 'Chicken', 'Poule', None, None),
    ('Imbwa', 'Dog', 'Chien', None, None),
    ('Katsi', 'Cat', 'Chat', None, None),
    ('Tsuro', 'Hare', 'Lièvre', '"Tsuro" = hare: the clever hero of many Shona tales.', "« Tsuro » = lièvre : le héros rusé de beaucoup de contes shona."),
    ('Mombe', 'Cow', 'Vache', '"Mombe" = cattle: kept in the kraal (danga) near the homestead.', "« Mombe » = bétail : gardé dans l'enclos (danga) près de la concession."),
], [
    (1, m(None, 'Which animal says "baa" in the yard?', 'Quel animal fait « bêê » dans la cour ?', 'Mbudzi', ['Mbudzi', 'Huku', 'Imbwa', 'Katsi'])),
    (5, m(None, 'The huku wakes everyone at dawn. What is it?', "La huku réveille tout le monde à l'aube. Qu'est-ce que c'est ?", 'Chicken', ['Chicken', 'Goat', 'Cat', 'Cow'],
          ['Poule', 'Chèvre', 'Chat', 'Vache'])),
    (9, m(None, 'Which animal is the clever hero of Shona tales?', 'Quel animal est le héros rusé des contes shona ?', 'Tsuro', ['Tsuro', 'Imbwa', 'Mombe', 'Mbudzi'])),
    (13, m(None, 'The imbwa guards the house. What is it?', "L'imbwa garde la maison. Qu'est-ce que c'est ?", 'Dog', ['Dog', 'Cat', 'Hare', 'Goat'],
           ['Chien', 'Chat', 'Lièvre', 'Chèvre'])),
    (17, ty(None, 'Type "cat" in Shona.', 'Écris « chat » en shona.', 'Katsi')),
])

A = 'sn-k6c4-'
C4 = topic(A, [
    ('Iri kupi?', 'Where is it?', 'Où est-ce ?', '"Iri kupi?" = where is it? The first part changes with the thing: munyu uri kupi?, chingwa chiri kupi?', "« Iri kupi ? » = où est-ce ? Le début change avec la chose : munyu uri kupi ?, chingwa chiri kupi ?"),
    ('Iri patafura', 'It is on the table', "C'est sur la table", None, None),
    ('Iri mutswanda', 'It is in the basket', "C'est dans le panier", None, None),
    ('Iri pasi pechigaro', 'It is under the chair', "C'est sous la chaise", None, None),
    ('Padivi', 'Beside', 'À côté', None, None),
    ('Pamberi', 'In front', 'Devant', None, None),
], [
    (1, m(None, 'Amai: "Tswanda yangu iri kupi?" It is on the table. What do you say?', 'Amai : « Tswanda yangu iri kupi ? » Il est sur la table. Que dis-tu ?', 'Iri patafura',
          ['Iri patafura', 'Iri mutswanda', 'Iri pasi pechigaro', 'Iri kure'], talk=talk('woman', 'Tswanda yangu iri kupi?', False))),
    (5, put(None, 'Isa mazai mutswanda.', 'eggs', 'basket', 'woman', [('eggs', 'shelf'), ('sugar', 'basket'), ('eggs', 'bench')], 'Eggs in the basket.', "Les œufs dans le panier.")),
    (9, m(None, 'The cat sleeps under the chair. Which is right?', 'Le chat dort sous la chaise. Lequel est juste ?', 'Katsi iri kurara pasi pechigaro',
          ['Katsi iri kurara pasi pechigaro', 'Katsi iri kurara patafura', 'Katsi iri kurara mutswanda', 'Katsi iri kumusika'])),
    (13, put(None, 'Isa shuga pasi pechigaro.', 'sugar', 'bench', 'woman', [('sugar', 'shelf'), ('sugar', 'basket'), ('soap', 'bench')], 'Sugar under the bench.', "Le sucre sous le banc.")),
    (17, m(None, 'Tinashe stands beside Rufaro. Which word?', 'Tinashe est debout à côté de Rufaro. Quel mot ?', 'Padivi', ['Padivi', 'Pamberi', 'Pasi', 'Mukati'])),
])

C5 = revision('sn-k6c5-', [C1, C2, C3, C4])

C6 = day('sn-k6c6-', [
    (1, m(None, 'Saturday cleaning! Amai: "Tsvaira chivanze." Where do you sweep?', 'Ménage du samedi ! Amai : « Tsvaira chivanze. » Où balaies-tu ?', 'The yard', ['The yard', 'The road', 'The market', 'The school'],
          ['La cour', 'La route', 'Le marché', "L'école"])),
    (4, put(None, 'Isa chingwa patafura.', 'bread', 'shelf', 'woman', [('bread', 'basket'), ('eggs', 'shelf'), ('bread', 'bench')], 'Bread on the table.', "Le pain sur la table.")),
    (7, m(None, 'The goat came into the hut! Where must it go?', 'La chèvre est entrée dans la case ! Où doit-elle aller ?', 'Panze', ['Panze', 'Mukati', 'Pamubhedha', 'Muhari'])),
    (10, room(None, 'Vhura musuwo, mbudzi ibude.', 'door', 'closed', 'on', 'Open the door to let the goat out ("ibude" = so it goes out).', "Ouvre la porte pour faire sortir la chèvre (« ibude » = qu'elle sorte).")),
    (13, put(None, 'Isa mafuta pasi pechigaro.', 'oil', 'bench', 'woman', [('oil', 'shelf'), ('oil', 'basket'), ('rice', 'bench')], 'Oil under the bench.', "L'huile sous le banc.")),
    (16, m(None, 'Clean house! Amai: "Waita zvakanaka!" You answer:', 'Maison propre ! Amai : « Waita zvakanaka ! » Tu réponds :', 'Tatenda, Amai', ['Tatenda, Amai', 'Waita zvakanaka', 'Rara zvakanaka', 'Ndaguta'])),
], [C1, C2, C3, C4])

C7 = boss('sn-k6c7-',
          m(None, 'The house test. Amai cannot find the salt. It is in the basket. Tell her.', "L'épreuve de la maison. Amai ne trouve pas le sel. Il est dans le panier. Dis-le-lui.",
            'Uri mutswanda', ['Uri mutswanda', 'Uri patafura', 'Uri pasi pechigaro', 'Uri panze'],
            ex='"Munyu uri kupi?" -> "Uri mutswanda": with munyu, "iri" becomes "uri".', exf="« Munyu uri kupi ? » -> « Uri mutswanda » : avec munyu, « iri » devient « uri ».",
            talk=talk('woman', 'Munyu uri kupi?', False)),
          m(None, 'Amai: "Unoziva imba iyi zvakanaka!" What does she say?', 'Amai : « Unoziva imba iyi zvakanaka ! » Que dit-elle ?', 'You know this house well!',
            ['You know this house well!', 'You are lost!', 'Go outside!', 'Feed the goat!'], ['Tu connais bien cette maison !', 'Tu es perdu !', 'Va dehors !', 'Nourris la chèvre !'],
            talk=talk('woman', 'Unoziva imba iyi zvakanaka!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('sn-k6c-1', 'Mukati, panze: inside and outside', 'Mukati, panze : dedans et dehors', C1),
      ('sn-k6c-2', 'Chigaro, tafura: furniture', 'Chigaro, tafura : les meubles', C2),
      ('sn-k6c-3', 'Mbudzi, huku, tsuro: animals', 'Mbudzi, huku, tsuro : les animaux', C3),
      ('sn-k6c-4', 'Iri kupi? Where things are', 'Iri kupi ? Où sont les choses', C4),
      ('sn-k6c-5', 'Revision: the house chest', 'Révision : le coffre de la maison', C5),
      ('sn-k6c-6', 'Saturday cleaning', 'Le ménage du samedi', C6),
      ('sn-k6c-7', 'The house test', "L'épreuve de la maison", C7)]

if __name__ == '__main__':
    lk.write(START, END, 6, {1: S1, 2: S2, 3: S3})
