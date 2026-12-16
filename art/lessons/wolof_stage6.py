"""Wolof stage 6, Waañu Yaay (Yaay's kitchen): 3 sections x 7 lessons (12/16, notes/wolof-plan.md).
Mirrors chichewa_stage6.py slot for slot (= IGBO stage 6):
  1 Cooking (put things in the pot / the fire / on the table, hungry / thirsty / full, Senegalese food, meals)
  2 Daily routine (waking in Awa's room, chores, Lekk nga?, bedtime)
  3 Around the house (inside / outside, the yard, furniture, animals, where things are)
Scenes: kitchen (put mode + counting plates), body (belly, mouth), Awa's room, the shop shelves (on / in / under).
Run AFTER wolof_stage5.py:  python art/lessons/wolof_stage6.py      Every line needs native review.
Senegalese food: ceebu jën, yàssa, maafe, ceere, yàpp, ginaar; café Touba and bread for breakfast."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


lk, l3, l4, l5 = load('lk', 'wolof_kit.py'), load('l3', 'wolof_stage3.py'), load('l4', 'wolof_stage4.py'), load('l5', 'wolof_stage5.py')
m, ty, talk, room, act, WHO = lk.m, lk.ty, lk.talk, lk.room, lk.act, lk.WHO
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
cook, count, put, body = l3.cook, l3.count, l4.put, l5.body
START, END = '  // >>> stage-6 (art/lessons/wolof_stage6.py)', '  // <<< stage-6'

# labels must match KITCHEN_PLACES + the put actions in ActStage.tsx (same as chichewa_stage6.py)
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
A = 'wo-k6a1-'
A1 = topic(A, [
    ('Togg', 'To cook', 'Cuisiner', '"Togg" = cook; "toggkat" = a cook.', "« Togg » = cuisiner ; « toggkat » = un cuisinier."),
    ('Ci safara si', 'On the fire', 'Sur le feu', None, None),
    ('Yëngal', 'Stir', 'Remue', None, None),
    ('Cin', 'Pot', 'Marmite', '"Cin" = the cooking pot: ceebu jën is cooked in one big cin.', "« Cin » = la marmite : le ceebu jën se cuit dans une grande cin."),
    ('Sottil', 'Pour', 'Verse', None, None),
    ('Ci kow taabal bi', 'On the table', 'Sur la table', None, None),
], [
    (1, m(None, "Awa is in Yaay's kitchen: \"Kaay, nanu togg!\" What does she say?", "Awa est dans la cuisine de Yaay : « Kaay, nanu togg ! » Que dit-elle ?", "Come, let's cook!",
          ["Come, let's cook!", "Come, let's go to school!", "Come, let's dance!", "Come, let's sleep!"],
          ['Viens, cuisinons !', "Viens, allons à l'école !", 'Viens, dansons !', 'Viens, dormons !'],
          talk=talk('woman', 'Kaay, nanu togg!', True, 'Waaw!'))),
    (3, kput(None, 'Tegal matt ci safara si.', 'wood', 'fire', 'woman', [('wood', 'pot'), ('salt', 'fire'), ('plate', 'table')],
             '"Tegal ... ci safara si" = put on the fire.', "« Tegal ... ci safara si » = mets sur le feu.")),
    (6, kput(None, 'Sottil xorom ci cin li.', 'salt', 'pot', 'woman', [('salt', 'fire'), ('pepper', 'pot'), ('salt', 'table')],
             '"Sottil ... ci cin li" = pour into the pot.', "« Sottil ... ci cin li » = verse dans la marmite.")),
    (9, kput(None, 'Defal kaani ci cin li.', 'pepper', 'pot', 'woman', [('pepper', 'fire'), ('salt', 'pot'), ('wood', 'fire')], 'Pepper into the pot ("defal" = put, do).', "Le piment dans la marmite (« defal » = mets, fais).")),
    (12, m(None, 'Yaay says "Yëngal ceeb bi." What do you do?', 'Yaay dit « Yëngal ceeb bi. » Que fais-tu ?', 'Stir the rice',
           ['Stir the rice', 'Drink the rice', 'Throw the rice', 'Sell the rice'], ['Remuer le riz', 'Boire le riz', 'Jeter le riz', 'Vendre le riz'])),
    (15, kput(None, 'Tegal ndab yi ci kow taabal bi.', 'plate', 'table', 'woman', [('plate', 'fire'), ('salt', 'table'), ('pepper', 'table')], 'Plates on the table.', "Les assiettes sur la table.")),
    (18, plates(None, 'Ñett lanu. Indil ma ñetti ndab.', 3, 'woman', 'Three people, three plates ("ñetti ndab").', "Trois personnes, trois assiettes (« ñetti ndab »).")),
])

A = 'wo-k6a2-'
A2 = topic(A, [
    ('Dama xiif', 'I am hungry', "J'ai faim", None, None),
    ('Dama mar', 'I am thirsty', "J'ai soif", None, None),
    ('Suur naa', 'I am full', "J'ai assez mangé", '"Suur" = be full, satisfied.', "« Suur » = être rassasié."),
    ('Dama sonn', 'I am tired', 'Je suis fatigué', None, None),
    ('Lekk', 'To eat', 'Manger', None, None),
    ('Naan', 'To drink', 'Boire', None, None),
], [
    (1, m(None, 'Moodu holds his belly: "Dama xiif!" What does he need?', 'Moodu se tient le ventre : « Dama xiif ! » De quoi a-t-il besoin ?', 'Food',
          ['Food', 'Water', 'Sleep', 'Money'], ['De la nourriture', "De l'eau", 'Dormir', "De l'argent"], talk=talk('ugo', 'Dama xiif!', False))),
    (5, cook(None, 'Dama mar. Indil ma ndox.', 'water', 'ugo', ['wood', 'plate', 'sit'], '"Dama mar" = I am thirsty.', "« Dama mar » = j'ai soif.")),
    (9, body(None, 'Ndax suur nga? Won ma sa biir.', 'belly', 'woman', '"Suur nga?" = are you full? Show your belly.', "« Suur nga ? » = tu as assez mangé ? Montre ton ventre.")),
    (13, m(None, 'Yaay offers more ceebu jën. You are full. What do you say?', 'Yaay propose encore du ceebu jën. Tu as assez mangé. Que dis-tu ?', 'Déedéet, suur naa, jërëjëf',
           ['Déedéet, suur naa, jërëjëf', 'Waaw, dama xiif', 'Dama mar', 'Dama sonn'])),
    (17, ty(None, 'Say you are hungry.', 'Dis que tu as faim.', 'Dama xiif')),
])

A = 'wo-k6a3-'
A3 = topic(A, [
    ('Yàssa', 'Yassa', 'Yassa', '"Yàssa" = chicken or fish cooked with lots of onion and lemon, from Casamance.', "« Yàssa » = poulet ou poisson cuit avec beaucoup d'oignon et de citron, de Casamance."),
    ('Maafe', 'Groundnut stew', "Sauce d'arachide", '"Maafe" = meat in a thick groundnut sauce, eaten with rice.', "« Maafe » = viande dans une épaisse sauce d'arachide, mangée avec du riz."),
    ('Ceere', 'Millet couscous', 'Couscous de mil', None, None),
    ('Yàpp', 'Meat', 'Viande', None, None),
    ('Ginaar', 'Chicken', 'Poulet', None, None),
    ('Soble', 'Onion', 'Oignon', None, None),
], [
    (1, m(None, 'Yaay cooks fish and rice together in one big pot with vegetables. Which dish is it?', 'Yaay cuit le poisson et le riz ensemble dans une grande marmite avec des légumes. Quel plat ?', 'Ceebu jën',
          ['Ceebu jën', 'Maafe', 'Ceere', 'Yàssa'], ex='"Ceebu jën" = rice of fish: the national dish of Senegal.', exf="« Ceebu jën » = riz au poisson : le plat national du Sénégal.")),
    (5, m(None, 'Which is made with a thick groundnut sauce?', "Lequel est fait d'une épaisse sauce d'arachide ?", 'Maafe', ['Maafe', 'Yàssa', 'Ceere', 'Soble'])),
    (9, cook(None, 'Indil ma yàpp wi.', 'food', 'woman', ['plate', 'wood', 'pepper'], '"Yàpp" = meat: bring the food.', "« Yàpp » = viande : apporte le repas.")),
    (13, m(None, 'Chicken with lots of onion and lemon. What is it?', "Du poulet avec beaucoup d'oignon et de citron. Qu'est-ce que c'est ?", 'Yàssa',
           ['Yàssa', 'Ceere', 'Maafe', 'Ceebu jën'])),
    (17, m(None, '"Ginaar" is ...?', '« Ginaar » est ... ?', 'Chicken', ['Chicken', 'Beans', 'Fish', 'Pepper'], ['Du poulet', 'Des haricots', 'Du poisson', 'Du piment'])),
])

A = 'wo-k6a4-'
A4 = topic(A, [
    ('Ndekki', 'Breakfast', 'Petit-déjeuner', None, None),
    ('Añ', 'Lunch', 'Déjeuner', '"Añ" = the midday meal, the big meal of the day (often ceebu jën).', "« Añ » = le repas de midi, le grand repas du jour (souvent le ceebu jën)."),
    ('Reer', 'Dinner', 'Dîner', None, None),
    ('Kafe ak mburu', 'Coffee and bread', 'Café et pain', '"Kafe ak mburu" = coffee and bread: a common breakfast; café Touba is spiced with pepper (jaar).', "« Kafe ak mburu » = café et pain : un petit-déjeuner courant ; le café Touba est épicé au poivre (jaar)."),
    ('Nanu lekk', "Let's eat", 'Mangeons', None, None),
    ('Kaay lekk', 'Come and eat', 'Viens manger', None, None),
], [
    (1, m(None, 'Early morning, Awa has coffee and bread. Which meal is it?', 'Tôt le matin, Awa prend du café et du pain. Quel repas ?', 'Ndekki',
          ['Ndekki', 'Añ', 'Reer', 'Jërëjëf'])),
    (5, plates(None, 'Añ bi jot na! Juróom lanu.', 5, 'woman', 'Lunch is ready! Five plates.', "Le déjeuner est prêt ! Cinq assiettes.")),
    (9, m(None, 'Someone walks past while you eat. Senegalese custom: what do you say?', "Quelqu'un passe pendant que tu manges. La coutume au Sénégal : que dis-tu ?", 'Kaay lekk',
          ['Kaay lekk', 'Demal kër', 'Suur naa', 'Dem ak jàmm'], ex='You invite a passer-by to the bowl ("kaay lekk"); teraanga means there is always enough for a guest.',
          exf="On invite un passant au bol (« kaay lekk ») ; la teraanga veut qu'il y ait toujours assez pour un invité.")),
    (13, cook(None, 'Reer bi ñor na. Kaay lekk!', 'eat', 'woman', ['sit', 'stand', 'water'], 'Dinner is ready: take it and sit.', "Le dîner est prêt : prends et assieds-toi.")),
    (17, ty(None, "Say \"let's eat\".", 'Dis « mangeons ».', 'Nanu lekk')),
])

A5 = revision('wo-k6a5-', [A1, A2, A3, A4])

A6 = day('wo-k6a6-', [
    (1, m(None, 'Sunday: the whole family comes. Yaay: "Tey dinanu togg ceebu jën!" What will you cook?', 'Dimanche : toute la famille vient. Yaay : « Tey dinanu togg ceebu jën ! » Que cuisinez-vous ?',
          'Rice with fish', ['Rice with fish', 'Bread and coffee', 'Only meat', 'Millet couscous'], ['Du riz au poisson', 'Du pain et du café', 'Seulement de la viande', 'Du couscous de mil'])),
    (4, kput(None, 'Tegal matt ci safara si.', 'wood', 'fire', 'woman', [('wood', 'table'), ('pepper', 'fire'), ('plate', 'pot')], 'Wood on the fire.', "Du bois sur le feu.")),
    (7, kput(None, 'Defal kaani ci cin li.', 'pepper', 'pot', 'woman', [('pepper', 'table'), ('salt', 'fire'), ('wood', 'pot')], 'Pepper into the pot.', "Le piment dans la marmite.")),
    (10, plates(None, 'Juróom benn lanu. Indil ma juróom benn ndab.', 6, 'woman', 'Six of us.', "Nous sommes six.")),
    (13, cook(None, 'Ñam wi ñor na. Indil ko.', 'food', 'woman', ['plate', 'wood', 'pepper'], 'Bring the food.', "Apporte le repas.")),
    (16, m(None, 'After the meal Maam says "Suur naa!" What does it mean?', 'Après le repas Maam dit « Suur naa ! » Que veut-il dire ?', 'I am full',
           ['I am full', 'I am hungry', 'I am tired', 'I am sick'], ["J'ai assez mangé", "J'ai faim", 'Je suis fatigué', 'Je suis malade'])),
], [A1, A2, A3, A4])

A7 = boss('wo-k6a7-',
          kput(None, 'Jéemal! Sottil xorom ci cin li.', 'salt', 'pot', 'woman', [('salt', 'table'), ('pepper', 'fire'), ('wood', 'pot')],
               "Yaay's test (jéemal = try): salt into the pot.", "L'épreuve de Yaay (jéemal = essaie) : le sel dans la marmite."),
          m(None, 'Yaay tastes: "Toggkat nga!" What are you?', 'Yaay goûte : « Toggkat nga ! » Que es-tu ?', 'A cook',
            ['A cook', 'A trader', 'A drummer', 'A guest'], ['Un cuisinier', 'Un commerçant', 'Un tambourineur', 'Un invité'],
            ex='"Toggkat" = a cook: your title for this stage!', exf="« Toggkat » = un cuisinier : ton titre !", talk=talk('woman', 'Def nga ko bu baax! Toggkat nga!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('wo-k6a-1', 'Nanu togg! Cooking with Yaay', 'Nanu togg ! Cuisiner avec Yaay', A1),
      ('wo-k6a-2', 'Dama xiif: hungry, thirsty, full', 'Dama xiif : faim, soif, rassasié', A2),
      ('wo-k6a-3', 'Ceebu jën, yàssa, maafe: Senegalese food', 'Ceebu jën, yàssa, maafe : la cuisine du Sénégal', A3),
      ('wo-k6a-4', 'Ndekki to reer: meals', 'Du ndekki au reer : les repas', A4),
      ('wo-k6a-5', 'Revision: the kitchen chest', 'Révision : le coffre de la cuisine', A5),
      ('wo-k6a-6', 'Sunday family dinner', 'Le dîner du dimanche', A6),
      ('wo-k6a-7', "Yaay's cooking test", "L'épreuve de cuisine de Yaay", A7)]

# ══ Section 2: daily routine (Igbo: morning room, chores, ị riela nri?, bedtime) ══
A = 'wo-k6b1-'
B1 = topic(A, [
    ('Yewwu', 'Wake up', 'Se réveiller', None, None),
    ('Bët set na', 'It is daylight', 'Il fait jour', '"Bët set na" = the eye is clear: it is light, morning has come.', "« Bët set na » = l'œil est clair : il fait jour."),
    ('Lampa', 'Lamp, light', 'Lampe, lumière', None, None),
    ('Feyal lampa bi', 'Turn off the lamp', 'Éteins la lampe', None, None),
    ('Ubbil bunt bi', 'Open the door', 'Ouvre la porte', None, None),
    ('Bunt', 'Door', 'Porte', None, None),
], [
    (1, m(None, 'Yaay knocks: "Awa, yewwu! Bët set na!" What does she want?', 'Yaay frappe : « Awa, yewwu ! Bët set na ! » Que veut-elle ?', 'Awa to wake up',
          ['Awa to wake up', 'Awa to sleep', 'Awa to cook', 'Awa to leave'], ["Qu'Awa se réveille", "Qu'Awa dorme", "Qu'Awa cuisine", "Qu'Awa parte"])),
    (4, room(None, 'Bët set na. Feyal lampa bi.', 'lamp', 'closed', 'on', 'It is daylight: put out the lamp.', "Il fait jour : éteins la lampe.")),
    (8, room(None, 'Su la neexee, ubbil bunt bi.', 'door', 'closed', 'off', 'Open the door for the morning air.', "Ouvre la porte pour l'air du matin.")),
    (12, m(None, 'Awa greets Yaay in the morning. Which greeting?', 'Awa salue Yaay le matin. Quelle salutation ?', 'Jàmm nga fanaane, Yaay?',
           ['Jàmm nga fanaane, Yaay?', 'Fanaanal jàmm, Yaay', 'Ba ëllëg, Yaay', 'Dem ak jàmm, Yaay'])),
    (16, ty(None, 'Say "wake up".', 'Dis « réveille-toi ».', 'Yewwu')),
])

A = 'wo-k6b2-'
B2 = topic(A, [
    ('Sangu', 'To wash, bathe', 'Se laver', None, None),
    ('Sóccu', 'Brush your teeth', 'Se brosser les dents', '"Sóccu" = clean your teeth with a sócc, the chewing stick many people still use.', "« Sóccu » = se nettoyer les dents avec un sócc, le bâton à mâcher que beaucoup utilisent encore."),
    ('Bale', 'To sweep', 'Balayer', None, None),
    ('Solal', 'Put on, wear', 'Mets (un vêtement)', None, None),
    ('Root ndox', 'To fetch water', "Puiser de l'eau", None, None),
    ('Liggéey', 'Work, chore', 'Travail, corvée', None, None),
], [
    (1, m(None, 'First thing in the morning, Moodu sweeps the yard. What is he doing?', 'Tôt le matin, Moodu balaie la cour. Que fait-il ?', 'Mu ngi bale',
          ['Mu ngi bale', 'Mu ngi sangu', 'Mu ngi lekk', 'Mu ngi nelaw'],
          ex='"Mu ngi bale" = he is sweeping. Children sweep the yard (ëtt) before school.', exf="« Mu ngi bale » = il balaie. Les enfants balaient la cour (ëtt) avant l'école.")),
    (5, m(None, 'Yaay: "Demal sangu!" What should you do?', 'Yaay : « Demal sangu ! » Que dois-tu faire ?', 'Go and bathe', ['Go and bathe', 'Go to sleep', 'Go to school', 'Go and eat'],
          ['Aller te laver', 'Aller dormir', "Aller à l'école", 'Aller manger'])),
    (9, cook(None, 'Demal root ndox, indil ko.', 'water', 'woman', ['wood', 'plate', 'sit'], '"Root ndox" = fetch water: bring the water.', "« Root ndox » = puiser de l'eau : apporte l'eau.")),
    (13, body(None, 'Sóccu nga? Won ma sa gémmiñ.', 'mouth', 'woman', 'Brushed? Show your mouth.', "Brossé ? Montre ta bouche.")),
    (17, m(None, 'Before school you put on your uniform. Which word?', "Avant l'école tu mets ton uniforme. Quel mot ?", 'Solal', ['Solal', 'Bale', 'Sangu', 'Lekk'])),
])

A = 'wo-k6b3-'
B3 = topic(A, [
    ('Lekk nga?', 'Have you eaten?', 'As-tu mangé ?', '"Lekk nga?" = have you eaten? An everyday sign of care.', "« Lekk nga ? » = as-tu mangé ? Un signe d'attention."),
    ('Lekk naa', 'I have eaten', "J'ai mangé", None, None),
    ('Lekkaguma', 'I have not eaten yet', "Je n'ai pas encore mangé", '"-aguma" = I have not ... yet: lekk-aguma.', "« -aguma » = je n'ai pas encore ... : lekk-aguma."),
    ('Ñibbisi naa', 'I am back home', 'Je suis rentré', None, None),
    ('Bëgg naa nelaw', 'I want to sleep', 'Je veux dormir', None, None),
    ('Nelaw', 'Sleep', 'Dormir', None, None),
], [
    (1, m(None, 'Moodu comes home from school. Yaay asks "Lekk nga?" What does she want to know?', "Moodu rentre de l'école. Yaay demande « Lekk nga ? » Que veut-elle savoir ?", 'If he has eaten',
          ['If he has eaten', 'If he has slept', 'If he has money', 'If he is sick'], ["S'il a mangé", "S'il a dormi", "S'il a de l'argent", "S'il est malade"],
          talk=talk('woman', 'Lekk nga?', False, 'Déedéet, lekkaguma!'))),
    (5, m(None, 'You ate at school. What do you answer?', "Tu as mangé à l'école. Que réponds-tu ?", 'Waaw, lekk naa', ['Waaw, lekk naa', 'Déedéet, lekkaguma', 'Dama sonn', 'Ñibbisi naa'])),
    (9, cook(None, 'Lekkaguloo? Kaay lekk!', 'eat', 'woman', ['sit', 'stand', 'water'], 'Not eaten yet? Come and eat!', "Pas encore mangé ? Viens manger !")),
    (13, m(None, 'Awa yawns: "Dama sonn, bëgg naa nelaw." What does she want?', 'Awa bâille : « Dama sonn, bëgg naa nelaw. » Que veut-elle ?', 'To sleep',
           ['To sleep', 'To eat', 'To dance', 'To shop'], ['Dormir', 'Manger', 'Danser', 'Faire des courses'])),
    (17, ty(None, 'Say you have eaten.', 'Dis que tu as mangé.', 'Lekk naa')),
])

A = 'wo-k6b4-'
B4 = topic(A, [
    ('Fanaanal jàmm', 'Sleep well', 'Dors bien', '"Fanaanal jàmm" = spend the night in peace; the answer is "Yow itam" = you too.', "« Fanaanal jàmm » = passe la nuit en paix ; on répond « Yow itam » = toi aussi."),
    ('Taalal lampa bi', 'Light the lamp', 'Allume la lampe', None, None),
    ('Tëjal bunt bi', 'Close the door', 'Ferme la porte', None, None),
    ('Guddi', 'Night', 'Nuit', None, None),
    ('Ba ëllëg', 'See you tomorrow', 'À demain', None, None),
    ('Gént', 'Dream', 'Rêve', None, None),
], [
    (1, room(None, 'Guddi na. Taalal lampa bi.', 'lamp', 'open', 'off', 'It is night: light the lamp.', "Il fait nuit : allume la lampe.")),
    (5, room(None, 'Tëjal bunt bi.', 'door', 'open', 'on', 'Close the door for the night.', "Ferme la porte pour la nuit.")),
    (9, m(None, 'Yaay goes to bed. What do you say?', 'Yaay va se coucher. Que dis-tu ?', 'Fanaanal jàmm, Yaay', ['Fanaanal jàmm, Yaay', 'Salaam aleekum, Yaay', 'Dem ak jàmm, Yaay', 'Def nga ko bu baax, Yaay'],
          talk=talk('woman', 'Maa ngi dem nelaw.', False, 'Fanaanal jàmm!'))),
    (13, room(None, 'Feyal lampa bi, nelawal.', 'lamp', 'closed', 'on', 'Lamp off and sleep.', "Éteins la lampe et dors.")),
    (17, m(None, '"Ba ëllëg!" means ...?', '« Ba ëllëg ! » veut dire ... ?', 'See you tomorrow', ['See you tomorrow', 'Good morning', 'Welcome', 'Well done'],
           ['À demain', 'Bonjour', 'Bienvenue', 'Bravo'])),
])

B5 = revision('wo-k6b5-', [B1, B2, B3, B4])

B6 = day('wo-k6b6-', [
    (1, room(None, 'Awa, yewwu! Feyal lampa bi.', 'lamp', 'closed', 'on', 'Morning: lamp off.', "Le matin : éteins la lampe.")),
    (4, room(None, 'Ubbil bunt bi.', 'door', 'closed', 'off', 'Open the door.', "Ouvre la porte.")),
    (7, cook(None, 'Demal root ndox.', 'water', 'woman', ['wood', 'plate', 'sit'], 'Fetch water.', "Va chercher de l'eau.")),
    (10, m(None, 'After school: "Lekk nga?" You have not eaten. You say:', "Après l'école : « Lekk nga ? » Tu n'as pas mangé. Tu dis :", 'Déedéet, lekkaguma',
           ['Déedéet, lekkaguma', 'Waaw, lekk naa', 'Suur naa', 'Fanaanal jàmm'])),
    (13, cook(None, 'Kaay lekk!', 'eat', 'woman', ['sit', 'stand', 'water'], 'Come and eat.', "Viens manger.")),
    (16, room(None, 'Guddi na. Tëjal bunt bi.', 'door', 'open', 'on', 'Night: close the door.', "La nuit : ferme la porte.")),
], [B1, B2, B3, B4])

B7 = boss('wo-k6b7-',
          m(None, 'The routine test. Put the day in order: wake up, bathe, eat, sleep.', "L'épreuve de la routine. Mets la journée dans l'ordre : réveil, toilette, repas, sommeil.",
            'Yewwu, sangu, lekk, nelaw', ['Yewwu, sangu, lekk, nelaw', 'Nelaw, lekk, sangu, yewwu', 'Lekk, nelaw, yewwu, sangu', 'Sangu, nelaw, yewwu, lekk'],
            talk=talk('woman', 'Won ma sa bés.', False)),
          m(None, 'Yaay: "Xam nga def lépp bu baax!" What does she say?', 'Yaay : « Xam nga def lépp bu baax ! » Que dit-elle ?', 'You do everything well!',
            ['You do everything well!', 'You are dirty!', 'You are late!', 'Go to sleep!'], ['Tu fais tout bien !', 'Tu es sale !', 'Tu es en retard !', 'Va dormir !'],
            ex='"Xam nga def" = you know how to do, "lépp" = everything.', exf="« Xam nga def » = tu sais faire, « lépp » = tout.",
            talk=talk('woman', 'Xam nga def lépp bu baax!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('wo-k6b-1', 'Yewwu! Bët set na: waking up', 'Yewwu ! Bët set na : le réveil', B1),
      ('wo-k6b-2', 'Sangu, bale: morning chores', 'Sangu, bale : les corvées du matin', B2),
      ('wo-k6b-3', 'Lekk nga? After school', "Lekk nga ? Après l'école", B3),
      ('wo-k6b-4', 'Fanaanal jàmm: bedtime', 'Fanaanal jàmm : le coucher', B4),
      ('wo-k6b-5', 'Revision: the routine chest', 'Révision : le coffre de la routine', B5),
      ('wo-k6b-6', "A day in Awa's house", "Une journée chez Awa", B6),
      ('wo-k6b-7', 'The routine test', "L'épreuve de la routine", B7)]

# ══ Section 3: around the house (Igbo: inside / outside, furniture, animals, where things are) ══
A = 'wo-k6c1-'
C1 = topic(A, [
    ('Kër', 'House, home', 'Maison', None, None),
    ('Ci biir', 'Inside', 'Dedans', None, None),
    ('Biti', 'Outside', 'Dehors', None, None),
    ('Ëtt', 'Yard, courtyard', 'Cour', '"Ëtt" = the courtyard in the middle of the family compound, where people eat, talk and drink attaaya.', "« Ëtt » = la cour au milieu de la concession, où l'on mange, parle et boit l'attaaya."),
    ('Néeg', 'Room, bedroom', 'Chambre', None, None),
    ('Lal', 'Bed', 'Lit', None, None),
], [
    (1, m(None, 'The rooms of the family stand around one open courtyard. What is the courtyard called?', 'Les chambres de la famille entourent une cour ouverte. Comment se dit la cour ?', 'Ëtt',
          ['Ëtt', 'Lal', 'Bunt', 'Lampa'])),
    (5, m(None, 'It is raining. Yaay: "Duggal ci biir!" Where should you go?', 'Il pleut. Yaay : « Duggal ci biir ! » Où dois-tu aller ?', 'Inside', ['Inside', 'Outside', 'To the market', 'To school'],
          ['Dedans', 'Dehors', 'Au marché', "À l'école"])),
    (9, m(None, 'The children play ... (outside)', 'Les enfants jouent ... (dehors)', 'Biti', ['Biti', 'Ci biir', 'Ci lal bi', 'Ci cin li'])),
    (13, room(None, 'Demal fo biti. Ubbil bunt bi.', 'door', 'closed', 'on', '"Fo" = to play: open the door and go out.', "« Fo » = jouer : ouvre la porte et sors.")),
    (17, m(None, 'Where do you sleep?', 'Où dors-tu ?', 'Ci lal bi', ['Ci lal bi', 'Ci cin li', 'Ci marse bi', 'Ci safara si'], ex='"Ci lal bi" = on the bed.', exf="« Ci lal bi » = sur le lit.")),
])

A = 'wo-k6c2-'
C2 = topic(A, [
    ('Siis', 'Chair', 'Chaise', None, None),
    ('Taabal', 'Table', 'Table', None, None),
    ('Pañe', 'Basket', 'Panier', None, None),
    ('Palanteer', 'Window', 'Fenêtre', None, None),
    ('Bank', 'Bench', 'Banc', None, None),
    ('Siisu Maam', "Grandfather's chair", 'La chaise de Maam', "\"Siisu Maam\" = the elder's chair: the best seat is kept for the oldest person.", "« Siisu Maam » = la chaise de l'ancien : la meilleure place est pour le plus âgé."),
], [
    (2, m(None, 'Maam comes in. The best chair is free. Who sits there?', "Maam entre. La meilleure chaise est libre. Qui s'y assoit ?", 'Maam, the elder',
          ['Maam, the elder', 'The youngest child', 'Nobody ever', 'The goat'], ["Maam, l'ancien", 'Le plus jeune', 'Jamais personne', 'La chèvre'])),
    (6, put(None, 'Tegal saabu bi ci kow taabal bi.', 'soap', 'shelf', 'woman', [('soap', 'basket'), ('bread', 'shelf'), ('soap', 'bench')], 'Soap on the table.', "Le savon sur la table.")),
    (10, put(None, 'Defal mburu mi ci biir pañe bi.', 'bread', 'basket', 'woman', [('bread', 'shelf'), ('eggs', 'basket'), ('bread', 'bench')], 'Bread in the basket.', "Le pain dans le panier.")),
    (14, m(None, 'Awa looks out at the rain. What does she open?', "Awa regarde la pluie dehors. Qu'ouvre-t-elle ?", 'Palanteer', ['Palanteer', 'Cin', 'Lal', 'Siis'])),
    (18, put(None, 'Tegal diw wi ci suufu bank bi.', 'oil', 'bench', 'elder', [('oil', 'shelf'), ('oil', 'basket'), ('rice', 'bench')], 'Oil under the bench.', "L'huile sous le banc.")),
])

A = 'wo-k6c3-'
C3 = topic(A, [
    ('Bey', 'Goat', 'Chèvre', None, None),
    ('Ginaar', 'Chicken', 'Poule', None, None),
    ('Xaj', 'Dog', 'Chien', None, None),
    ('Muus', 'Cat', 'Chat', None, None),
    ('Lëg', 'Hare', 'Lièvre', '"Lëg" = hare: the clever trickster of Wolof tales, always outwitting Bukki the hyena.', "« Lëg » = lièvre : le rusé des contes wolof, qui trompe toujours Bukki l'hyène."),
    ('Xar', 'Sheep', 'Mouton', '"Xar" = sheep: families raise a ram for Tabaski.', "« Xar » = mouton : les familles élèvent un bélier pour la Tabaski."),
], [
    (1, m(None, 'Which animal says "meh" in the yard?', 'Quel animal fait « mêê » dans la cour ?', 'Bey', ['Bey', 'Ginaar', 'Xaj', 'Muus'])),
    (5, m(None, 'The ginaar wakes everyone at dawn. What is it?', "La ginaar réveille tout le monde à l'aube. Qu'est-ce que c'est ?", 'Chicken', ['Chicken', 'Goat', 'Cat', 'Sheep'],
          ['Poule', 'Chèvre', 'Chat', 'Mouton'])),
    (9, m(None, 'Which animal is the clever hero of Wolof tales?', 'Quel animal est le héros rusé des contes wolof ?', 'Lëg', ['Lëg', 'Xaj', 'Xar', 'Bey'])),
    (13, m(None, 'The xaj guards the house. What is it?', "Le xaj garde la maison. Qu'est-ce que c'est ?", 'Dog', ['Dog', 'Cat', 'Hare', 'Goat'],
           ['Chien', 'Chat', 'Lièvre', 'Chèvre'])),
    (17, ty(None, 'Type "cat" in Wolof.', 'Écris « chat » en wolof.', 'Muus')),
])

A = 'wo-k6c4-'
C4 = topic(A, [
    ('Fan la nekk?', 'Where is it?', 'Où est-ce ?', '"Fan la nekk?" = where is it? "Ana ...?" also asks where someone or something is.', "« Fan la nekk ? » = où est-ce ? « Ana ... ? » demande aussi où est quelqu'un ou quelque chose."),
    ('Mu ngi ci kow taabal bi', 'It is on the table', "C'est sur la table", None, None),
    ('Mu ngi ci biir pañe bi', 'It is in the basket', "C'est dans le panier", None, None),
    ('Mu ngi ci suufu siis bi', 'It is under the chair', "C'est sous la chaise", None, None),
    ('Ci wetu', 'Beside', 'À côté', None, None),
    ('Ci kanam', 'In front', 'Devant', None, None),
], [
    (1, m(None, 'Yaay: "Ana sama lampa?" It is on the table. What do you say?', 'Yaay : « Ana sama lampa ? » Elle est sur la table. Que dis-tu ?', 'Mu ngi ci kow taabal bi',
          ['Mu ngi ci kow taabal bi', 'Mu ngi ci biir pañe bi', 'Mu ngi ci suufu siis bi', 'Mu ngi sore'], talk=talk('woman', 'Ana sama lampa?', False))),
    (5, put(None, 'Defal nen yi ci biir pañe bi.', 'eggs', 'basket', 'woman', [('eggs', 'shelf'), ('sugar', 'basket'), ('eggs', 'bench')], 'Eggs in the basket.', "Les œufs dans le panier.")),
    (9, m(None, 'The cat sleeps under the chair. Which is right?', 'Le chat dort sous la chaise. Lequel est juste ?', 'Muus mi ngi nelaw ci suufu siis bi',
          ['Muus mi ngi nelaw ci suufu siis bi', 'Muus mi ngi nelaw ci kow taabal bi', 'Muus mi ngi nelaw ci biir pañe bi', 'Muus mi ngi ci marse bi'])),
    (13, put(None, 'Tegal suukar bi ci suufu bank bi.', 'sugar', 'bench', 'woman', [('sugar', 'shelf'), ('sugar', 'basket'), ('soap', 'bench')], 'Sugar under the bench.', "Le sucre sous le banc.")),
    (17, m(None, 'Moodu stands beside Awa. Which word?', 'Moodu est debout à côté de Awa. Quel mot ?', 'Ci wetu', ['Ci wetu', 'Ci kanam', 'Ci suuf', 'Ci biir'])),
])

C5 = revision('wo-k6c5-', [C1, C2, C3, C4])

C6 = day('wo-k6c6-', [
    (1, m(None, 'Saturday cleaning! Yaay: "Baleel ëtt bi." Where do you sweep?', 'Ménage du samedi ! Yaay : « Baleel ëtt bi. » Où balaies-tu ?', 'The yard', ['The yard', 'The road', 'The market', 'The school'],
          ['La cour', 'La route', 'Le marché', "L'école"])),
    (4, put(None, 'Tegal mburu mi ci kow taabal bi.', 'bread', 'shelf', 'woman', [('bread', 'basket'), ('eggs', 'shelf'), ('bread', 'bench')], 'Bread on the table.', "Le pain sur la table.")),
    (7, m(None, 'The goat came into the house! Where must it go?', 'La chèvre est entrée dans la maison ! Où doit-elle aller ?', 'Biti', ['Biti', 'Ci biir', 'Ci lal bi', 'Ci cin li'])),
    (10, room(None, 'Ubbil bunt bi, bey bi génn.', 'door', 'closed', 'on', 'Open the door to let the goat out ("génn" = go out).', "Ouvre la porte pour faire sortir la chèvre (« génn » = sortir).")),
    (13, put(None, 'Tegal diw wi ci suufu bank bi.', 'oil', 'bench', 'woman', [('oil', 'shelf'), ('oil', 'basket'), ('rice', 'bench')], 'Oil under the bench.', "L'huile sous le banc.")),
    (16, m(None, 'Clean house! Yaay: "Def nga ko bu baax!" You answer:', 'Maison propre ! Yaay : « Def nga ko bu baax ! » Tu réponds :', 'Jërëjëf, Yaay', ['Jërëjëf, Yaay', 'Def nga ko bu baax', 'Fanaanal jàmm', 'Suur naa'])),
], [C1, C2, C3, C4])

C7 = boss('wo-k6c7-',
          m(None, 'The house test. Yaay cannot find the salt. It is in the basket. Tell her.', "L'épreuve de la maison. Yaay ne trouve pas le sel. Il est dans le panier. Dis-le-lui.",
            'Mu ngi ci biir pañe bi', ['Mu ngi ci biir pañe bi', 'Mu ngi ci kow taabal bi', 'Mu ngi ci suufu siis bi', 'Mu ngi biti'],
            ex='"Ana xorom bi?" -> "Mu ngi ci biir pañe bi": "mu ngi" = it is (here).', exf="« Ana xorom bi ? » -> « Mu ngi ci biir pañe bi » : « mu ngi » = il est (là).",
            talk=talk('woman', 'Ana xorom bi?', False)),
          m(None, 'Yaay: "Xam nga kër gi bu baax!" What does she say?', 'Yaay : « Xam nga kër gi bu baax ! » Que dit-elle ?', 'You know this house well!',
            ['You know this house well!', 'You are lost!', 'Go outside!', 'Feed the goat!'], ['Tu connais bien cette maison !', 'Tu es perdu !', 'Va dehors !', 'Nourris la chèvre !'],
            talk=talk('woman', 'Xam nga kër gi bu baax!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('wo-k6c-1', 'Ci biir, biti: inside and outside', 'Ci biir, biti : dedans et dehors', C1),
      ('wo-k6c-2', 'Siis, taabal: furniture', 'Siis, taabal : les meubles', C2),
      ('wo-k6c-3', 'Bey, ginaar, lëg: animals', 'Bey, ginaar, lëg : les animaux', C3),
      ('wo-k6c-4', 'Fan la nekk? Where things are', 'Fan la nekk ? Où sont les choses', C4),
      ('wo-k6c-5', 'Revision: the house chest', 'Révision : le coffre de la maison', C5),
      ('wo-k6c-6', 'Saturday cleaning', 'Le ménage du samedi', C6),
      ('wo-k6c-7', 'The house test', "L'épreuve de la maison", C7)]

if __name__ == '__main__':
    lk.write(START, END, 6, {1: S1, 2: S2, 3: S3})
