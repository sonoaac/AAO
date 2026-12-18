"""Amharic stage 6, Emama's ወጥ ቤት (kitchen): 3 sections x 7 lessons (12/18, notes/amharic-plan.md).
Mirrors IGBO / MOORE stage 6 lesson for lesson:
  1 Cooking (put things in the wat / the fire / on the table, hungry / thirsty / full, Ethiopian food, meals)
  2 Daily routine (waking in Meron's room, chores, በላህ?, bedtime)
  3 Around the house (inside / outside, the ግቢ, furniture, animals, where things are)
Scenes: kitchen (put mode + counting plates), body (belly, mouth), Meron's room, the shop shelves (on / in / under).
Food: እንጀራ (baked on the ምጣድ from ጤፍ), ሽሮ, ዶሮ ወጥ, ቆሎ, ቡና; ጉርሻ = feeding a friend a mouthful by hand.
Words checked with Downloads/Afroslang_tests/amharic_dict/amdict.py (notes/amharic-dictionary-check.md); native review.
Run AFTER amharic_stage5.py:  python art/lessons/amharic_stage6.py"""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


lk, l3, l4, l5 = load('lk', 'amharic_kit.py'), load('l3', 'amharic_stage3.py'), load('l4', 'amharic_stage4.py'), load('l5', 'amharic_stage5.py')
m, ty, talk, room, WHO = lk.m, lk.ty, lk.talk, lk.room, lk.WHO
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
cook, count, put, body = l3.cook, l3.count, l4.put, l5.body
START, END = '  // >>> stage-6 (art/lessons/amharic_stage6.py)', '  // <<< stage-6'

# labels must match KITCHEN_PLACES + the put actions in ActStage.tsx (same as somali_stage6.py)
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


# ══ Section 1: cooking ══
A = 'am-k6a1-'
A1 = topic(A, [
    ('ማብሰል', 'To cook', 'Cuisiner', None, None),
    ('እሳት', 'Fire', 'Feu', None, None),
    ('ድስት', 'Cooking pot', 'Marmite', None, None),
    ('ያማስሉ', 'Stir (polite)', 'Remuez', '"ማማሰል" = to stir: the wat is stirred for a long time with a wooden spoon.', "« ማማሰል » = remuer : on remue longtemps le wat avec une cuillère en bois."),
    ('በርበሬ', 'Berbere (red spice)', 'Berbéré (épice rouge)', '"በርበሬ" = the red chili spice mix that gives wat its colour.', "« በርበሬ » = le mélange d'épices rouge qui donne au wat sa couleur."),
    ('ጨው', 'Salt', 'Sel', None, None),
], [
    (1, m(None, "Meron is in Emama's kitchen: \"ምግብ እናብስል!\" What does she say?", "Meron est dans la cuisine d'Emama : « ምግብ እናብስል ! » Que dit-elle ?", "Come, let's cook!",
          ["Come, let's cook!", "Come, let's go to school!", "Come, let's dance!", "Come, let's sleep!"],
          ['Viens, cuisinons !', "Viens, allons à l'école !", 'Viens, dansons !', 'Viens, dormons !'],
          talk=talk('woman', 'ምግብ እናብስል!', True, 'እሺ!'))),
    (3, kput(None, 'እንጨቱን እሳቱ ውስጥ ያድርጉ።', 'wood', 'fire', 'woman', [('wood', 'pot'), ('salt', 'fire'), ('plate', 'table')],
             '"እሳቱ ውስጥ" = in the fire; "ያድርጉ" = put, do.', "« እሳቱ ውስጥ » = dans le feu ; « ያድርጉ » = mettez.")),
    (6, kput(None, 'ጨው ወጡ ውስጥ ያድርጉ።', 'salt', 'pot', 'woman', [('salt', 'fire'), ('pepper', 'pot'), ('salt', 'table')],
             'Salt into the wat.', "Le sel dans le wat.")),
    (9, kput(None, 'በርበሬ ወጡ ውስጥ ያድርጉ።', 'pepper', 'pot', 'woman', [('pepper', 'fire'), ('salt', 'pot'), ('wood', 'fire')], 'Berbere into the wat.', "Le berbéré dans le wat.")),
    (12, m(None, 'Emama says "ወጡን ያማስሉ።" What do you do?', 'Emama dit « ወጡን ያማስሉ። » Que fais-tu ?', 'Stir the stew',
           ['Stir the stew', 'Drink the stew', 'Throw the stew', 'Sell the stew'], ['Remuer le ragoût', 'Boire le ragoût', 'Jeter le ragoût', 'Vendre le ragoût'])),
    (15, kput(None, 'ሳህኖቹን ጠረጴዛው ላይ ያስቀምጡ።', 'plate', 'table', 'woman', [('plate', 'fire'), ('salt', 'table'), ('pepper', 'table')], 'Plates on the table.', "Les assiettes sur la table.")),
    (18, plates(None, 'ሦስት ነን። ሦስት ሳህን ያምጡ።', 3, 'woman', 'Three people, three plates ("ሦስት ሳህን").', "Trois personnes, trois assiettes (« ሦስት ሳህን »).")),
])

A = 'am-k6a2-'
A2 = topic(A, [
    ('ርቦኛል', 'I am hungry', "J'ai faim", '"ርቦኛል" = I am hungry (word for word: hunger has got me).', "« ርቦኛል » = j'ai faim (mot à mot : la faim m'a pris)."),
    ('ጠምቶኛል', 'I am thirsty', "J'ai soif", None, None),
    ('ጠግቤአለሁ', 'I am full', 'Je suis rassasié', None, None),
    ('በላ', 'Eat, he ate', 'Manger, il a mangé', None, None),
    ('ጠጣ', 'Drink, he drank', 'Boire, il a bu', None, None),
    ('ውሃ', 'Water', 'Eau', None, None),
], [
    (1, m(None, 'Dawit holds his belly: "ርቦኛል!" What does he need?', 'Dawit se tient le ventre : « ርቦኛል ! » De quoi a-t-il besoin ?', 'Food',
          ['Food', 'Water', 'Sleep', 'Money'], ['De la nourriture', "De l'eau", 'Dormir', "De l'argent"], talk=talk('ugo', 'ርቦኛል!', False))),
    (5, cook(None, 'ጠምቶኛል። ውሃ ያምጡ።', 'water', 'ugo', ['wood', 'plate', 'sit'], '"ጠምቶኛል" = I am thirsty.', "« ጠምቶኛል » = j'ai soif.")),
    (9, body(None, 'ጠገቡ? ሆድዎን ያሳዩኝ።', 'belly', 'woman', '"ጠገቡ?" = are you full? Show your belly.', "« ጠገቡ ? » = vous êtes rassasié ? Montrez votre ventre.")),
    (13, m(None, 'Emama offers more injera. You are full. What do you say?', 'Emama propose encore de l\'injera. Tu es rassasié. Que dis-tu ?', 'ጠግቤአለሁ፣ አመሰግናለሁ',
           ['ጠግቤአለሁ፣ አመሰግናለሁ', 'አዎ፣ ርቦኛል', 'ጠምቶኛል', 'ደክሞኛል'],
           ex='Ethiopian hosts offer again and again: say it twice and smile.', exf="Les hôtes éthiopiens proposent encore et encore : dis-le deux fois en souriant.")),
    (17, ty(None, 'Say you are hungry.', 'Dis que tu as faim.', 'ርቦኛል')),
])

A = 'am-k6a3-'
A3 = topic(A, [
    ('እንጀራ', 'Injera', 'Injera', '"እንጀራ" = the big soft sour flatbread, baked on the ምጣድ: you eat everything with it.', "« እንጀራ » = la grande galette souple et aigre, cuite sur le ምጣድ : on mange tout avec."),
    ('ጤፍ', 'Teff (grain)', 'Teff (céréale)', '"ጤፍ" = the tiny grain injera is made from; it grows in the highlands.', "« ጤፍ » = la minuscule céréale de l'injera ; elle pousse sur les hauts plateaux."),
    ('ሽሮ', 'Shiro (chickpea stew)', 'Shiro (ragoût de pois chiches)', '"ሽሮ" = a smooth stew of chickpea flour: the everyday and fasting-day dish.', "« ሽሮ » = un ragoût lisse de farine de pois chiches : le plat de tous les jours et des jours de jeûne."),
    ('ዶሮ ወጥ', 'Chicken wat', 'Wat de poulet', '"ዶሮ ወጥ" = chicken stew with eggs, red with berbere: the feast dish.', "« ዶሮ ወጥ » = ragoût de poulet aux œufs, rouge de berbéré : le plat des fêtes."),
    ('ምጣድ', 'Mitad (griddle)', 'Mitad (plaque)', None, None),
    ('ጉርሻ', 'Gursha (a mouthful fed by hand)', 'Gursha (bouchée donnée à la main)', '"ጉርሻ" = rolling a bite of injera and feeding it to a friend: a sign of love.', "« ጉርሻ » = rouler une bouchée d'injera et la donner à un ami : un signe d'affection."),
], [
    (1, m(None, 'Emama pours batter on the big hot griddle. Soft, sour flatbread comes out, and you eat everything with it. Which one?', 'Emama verse la pâte sur la grande plaque chaude. Il en sort une galette souple et aigre avec laquelle on mange tout. Laquelle ?', 'እንጀራ',
          ['እንጀራ', 'ሽሮ', 'ቆሎ', 'ቡና'], ex='"እንጀራ" is made from ጤፍ and baked on the ምጣድ.', exf="« እንጀራ » est faite de ጤፍ et cuite sur le ምጣድ.")),
    (5, m(None, 'Wednesday is a fasting day: no meat. Which stew does Emama cook?', 'Le mercredi est un jour de jeûne : pas de viande. Quel ragoût Emama prépare-t-elle ?', 'ሽሮ', ['ሽሮ', 'ዶሮ ወጥ', 'ሥጋ', 'እንቁላል'])),
    (9, cook(None, 'ምግቡ በሰለ። ያምጡ።', 'food', 'woman', ['plate', 'wood', 'pepper'], 'The food is cooked: bring it.', "Le repas est cuit : apporte-le.")),
    (13, m(None, 'Meron rolls a bite of injera and feeds it to you by hand. What is it called?', 'Meron roule une bouchée d\'injera et te la donne à la main. Comment ça s\'appelle ?', 'ጉርሻ',
           ['ጉርሻ', 'ምጣድ', 'ጤፍ', 'ሽሮ'])),
    (17, m(None, '"ዶሮ ወጥ" is made with …?', '« ዶሮ ወጥ » est fait avec … ?', 'Chicken', ['Chicken', 'Beans', 'Fish', 'Teff'], ['Du poulet', 'Des haricots', 'Du poisson', 'Du teff'])),
])

A = 'am-k6a4-'
A4 = topic(A, [
    ('ቁርስ', 'Breakfast', 'Petit-déjeuner', None, None),
    ('ምሳ', 'Lunch', 'Déjeuner', None, None),
    ('እራት', 'Dinner', 'Dîner', None, None),
    ('ምግብ', 'Food', 'Nourriture', None, None),
    ('እንብላ', "Let's eat", 'Mangeons', '"እንብላ" = let us eat: you say it to anyone who passes while you eat.', "« እንብላ » = mangeons : on le dit à quiconque passe pendant qu'on mange."),
    ('ቆሎ', 'Kolo (roasted grain)', 'Kolo (grains grillés)', None, None),
], [
    (1, m(None, 'Early morning, Meron eats bread before school. Which meal is it?', "Tôt le matin, Meron mange du pain avant l'école. Quel repas ?", 'ቁርስ',
          ['ቁርስ', 'ምሳ', 'እራት', 'ቡና'])),
    (5, plates(None, 'ምሳ ደርሷል! አምስት ነን።', 5, 'woman', 'Lunch is ready! Five plates.', "Le déjeuner est prêt ! Cinq assiettes.")),
    (9, m(None, 'Someone walks past while you eat. Ethiopian custom: what do you say?', "Quelqu'un passe pendant que tu manges. La coutume éthiopienne : que dis-tu ?", 'እንብላ',
          ['እንብላ', 'ቻው', 'ጠግቤአለሁ', 'መልካም ጉዞ'], ex='You invite a passer-by to share the food; a guest is always welcome at the ማዕድ (shared tray).',
          exf="On invite un passant à partager le repas ; un invité est toujours le bienvenu au ማዕድ (plateau commun).")),
    (13, cook(None, 'እራቱ ደርሷል። ይምጡ ይብሉ!', 'eat', 'woman', ['sit', 'stand', 'water'], 'Dinner is ready: take it and sit.', "Le dîner est prêt : prends-le et assieds-toi.")),
    (17, ty(None, "Say \"let's eat\".", 'Dis « mangeons ».', 'እንብላ')),
])

A5 = revision('am-k6a5-', [A1, A2, A3, A4])

A6 = day('am-k6a6-', [
    (1, m(None, 'Sunday: the whole family comes. Emama: "ዛሬ ዶሮ ወጥ እና እንጀራ እናበስላለን!" What will you cook?', 'Dimanche : toute la famille vient. Emama : « ዛሬ ዶሮ ወጥ እና እንጀራ እናበስላለን ! » Que vas-tu cuisiner ?',
          'Chicken stew and injera', ['Chicken stew and injera', 'Bread and tea', 'Only shiro', 'Roasted grain'], ['Du ragoût de poulet et de l\'injera', 'Du pain et du thé', 'Seulement du shiro', 'Des grains grillés'])),
    (4, kput(None, 'እንጨቱን እሳቱ ውስጥ ያድርጉ።', 'wood', 'fire', 'woman', [('wood', 'table'), ('pepper', 'fire'), ('plate', 'pot')], 'Wood in the fire.', "Du bois dans le feu.")),
    (7, kput(None, 'በርበሬ ወጡ ውስጥ ያድርጉ።', 'pepper', 'pot', 'woman', [('pepper', 'table'), ('salt', 'fire'), ('wood', 'pot')], 'Berbere into the wat.', "Le berbéré dans le wat.")),
    (10, plates(None, 'ስድስት ነን። ስድስት ሳህን ያምጡ።', 6, 'woman', 'Six of us.', "Nous sommes six.")),
    (13, cook(None, 'ምግቡ በሰለ። ያምጡ።', 'food', 'woman', ['plate', 'wood', 'pepper'], 'Bring the food.', "Apporte le repas.")),
    (16, m(None, 'After the meal Gash Tesfaye says "ጠግቤአለሁ፣ እግዚአብሔር ይመስገን!" What does it mean?', 'Après le repas Gash Tesfaye dit « ጠግቤአለሁ፣ እግዚአብሔር ይመስገን ! » Que veut-il dire ?', 'I am full, thank God',
           ['I am full, thank God', 'I am hungry', 'I am tired', 'I am ill'], ["J'ai assez mangé, Dieu merci", "J'ai faim", 'Je suis fatigué', 'Je suis malade'])),
], [A1, A2, A3, A4])

A7 = boss('am-k6a7-',
          kput(None, 'ይሞክሩ! ጨው ወጡ ውስጥ ያድርጉ።', 'salt', 'pot', 'woman', [('salt', 'table'), ('pepper', 'fire'), ('wood', 'pot')],
               "Emama's test (ይሞክሩ = try): salt into the wat.", "L'épreuve d'Emama (ይሞክሩ = essayez) : le sel dans le wat."),
          m(None, 'Emama tastes: "ማብሰል ያውቃሉ!" What does she say?', 'Emama goûte : « ማብሰል ያውቃሉ ! » Que dit-elle ?', 'You know how to cook!',
            ['You know how to cook!', 'You know how to trade!', 'You know how to drum!', 'You are a guest!'], ['Tu sais cuisiner !', 'Tu sais faire du commerce !', 'Tu sais jouer du tambour !', 'Tu es un invité !'],
            ex='"ማብሰል" = cooking: your title for this stage!', exf="« ማብሰል » = la cuisine : ton titre !", talk=talk('woman', 'ማብሰል ያውቃሉ!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('am-k6a-1', 'ምግብ እናብስል! Cooking with Emama', 'ምግብ እናብስል ! Cuisiner avec Emama', A1),
      ('am-k6a-2', 'ርቦኛል: hungry, thirsty, full', 'ርቦኛል : faim, soif, rassasié', A2),
      ('am-k6a-3', 'እንጀራ, ሽሮ, ጉርሻ: Ethiopian food', 'እንጀራ, ሽሮ, ጉርሻ : la cuisine éthiopienne', A3),
      ('am-k6a-4', 'ቁርስ to እራት: meals', 'Du ቁርስ au እራት : les repas', A4),
      ('am-k6a-5', 'Revision: the kitchen chest', 'Révision : le coffre de la cuisine', A5),
      ('am-k6a-6', 'Sunday family dinner', 'Le dîner du dimanche', A6),
      ('am-k6a-7', "Emama's cooking test", "L'épreuve de cuisine d'Emama", A7)]

# ══ Section 2: daily routine ══
A = 'am-k6b1-'
B1 = topic(A, [
    ('ተነሺ', 'Get up (to a girl)', 'Lève-toi (à une fille)', '"ተነሺ" to a girl, "ተነሳ" to a boy, "ይነሱ" polite.', "« ተነሺ » à une fille, « ተነሳ » à un garçon, « ይነሱ » poli."),
    ('ጠዋት', 'Morning', 'Matin', None, None),
    ('መብራት', 'Light, lamp', 'Lumière, lampe', None, None),
    ('መብራቱን ያጥፉ', 'Switch off the light', 'Éteignez la lumière', None, None),
    ('በሩን ይክፈቱ', 'Open the door', 'Ouvrez la porte', None, None),
    ('በር', 'Door', 'Porte', None, None),
], [
    (1, m(None, 'Emama knocks: "ሜሮን፣ ተነሺ!" What does she want?', 'Emama frappe : « ሜሮን፣ ተነሺ ! » Que veut-elle ?', 'Meron to get up',
          ['Meron to get up', 'Meron to sleep', 'Meron to cook', 'Meron to leave'], ['Que Meron se lève', 'Que Meron dorme', 'Que Meron cuisine', 'Que Meron parte'])),
    (4, room(None, 'እንደምን አደሩ! መብራቱን ያጥፉ።', 'lamp', 'closed', 'on', 'Good morning: switch off the light.', "Bonjour : éteins la lumière.")),
    (8, room(None, 'በሩን ይክፈቱ።', 'door', 'closed', 'off', 'Open the door for the morning air.', "Ouvre la porte pour l'air du matin.")),
    (12, m(None, 'Meron greets Emama in the morning. Which greeting?', 'Meron salue Emama le matin. Quelle salutation ?', 'እንደምን አደርሽ፣ እማማ',
           ['እንደምን አደርሽ፣ እማማ', 'ደህና እደሪ፣ እማማ', 'መልካም ጉዞ፣ እማማ', 'እንደምን አመሸሽ፣ እማማ'],
           ex='"እንደምን አደርሽ" = how did you spend the night, to a woman: the morning greeting.', exf="« እንደምን አደርሽ » = comment as-tu passé la nuit, à une femme : la salutation du matin.")),
    (16, ty(None, 'Say "get up" to a girl.', 'Dis « lève-toi » à une fille.', 'ተነሺ')),
])

A = 'am-k6b2-'
B2 = topic(A, [
    ('ይታጠቡ', 'Wash (polite)', 'Lavez-vous', None, None),
    ('ፊት', 'Face', 'Visage', None, None),
    ('ጥርስ', 'Tooth, teeth', 'Dent, dents', '"ጥርስ" = teeth: many still clean them with a መፋቂያ, a chewing stick.', "« ጥርስ » = les dents : beaucoup les nettoient encore avec un መፋቂያ, un bâtonnet."),
    ('ይጥረጉ', 'Sweep (polite)', 'Balayez', None, None),
    ('ልብስዎን ይልበሱ', 'Put on your clothes', 'Mettez vos habits', None, None),
    ('ሥራ', 'Work, chore', 'Travail, corvée', None, None),
], [
    (1, m(None, 'First thing in the morning, Dawit takes the broom: "ግቢውን እጠርጋለሁ።" What is he doing?', 'Tôt le matin, Dawit prend le balai : « ግቢውን እጠርጋለሁ። » Que fait-il ?', 'Sweeping the yard',
          ['Sweeping the yard', 'Bathing', 'Eating', 'Sleeping'], ['Il balaie la cour', 'Il se lave', 'Il mange', 'Il dort'],
          ex='Children sweep the compound (ግቢ) before school.', exf="Les enfants balaient la cour (ግቢ) avant l'école.")),
    (5, m(None, 'Emama: "ፊትዎን ይታጠቡ!" What should you do?', 'Emama : « ፊትዎን ይታጠቡ ! » Que dois-tu faire ?', 'Wash your face', ['Wash your face', 'Go to sleep', 'Go to school', 'Go and eat'],
          ['Te laver le visage', 'Aller dormir', "Aller à l'école", 'Aller manger'])),
    (9, cook(None, 'ውሃ ያምጡ።', 'water', 'woman', ['wood', 'plate', 'sit'], 'Fetch water: bring the water.', "Va chercher de l'eau : apporte l'eau.")),
    (13, body(None, 'ጥርስዎን ያሳዩኝ።', 'mouth', 'woman', 'Clean teeth? Show me your teeth: the mouth.', "Dents propres ? Montre-moi tes dents : la bouche.")),
    (17, m(None, 'Before school you put on your uniform. Which words?', "Avant l'école tu mets ton uniforme. Quels mots ?", 'ልብስዎን ይልበሱ', ['ልብስዎን ይልበሱ', 'ይጥረጉ', 'ይታጠቡ', 'ተነሺ'])),
])

A = 'am-k6b3-'
B3 = topic(A, [
    ('በላህ?', 'Have you eaten? (to a boy)', 'As-tu mangé ? (à un garçon)', '"በላህ?" = have you eaten? An everyday sign of care.', "« በላህ ? » = as-tu mangé ? Un signe d'attention de tous les jours."),
    ('በላሁ', 'I have eaten', "J'ai mangé", None, None),
    ('አልበላሁም', 'I have not eaten', "Je n'ai pas mangé", '"አል-…-ም" = not.', "« አል-…-ም » = ne … pas."),
    ('እተኛለሁ', 'I am going to sleep', 'Je vais dormir', None, None),
    ('እንቅልፍ', 'Sleep', 'Sommeil', None, None),
    ('ሕልም', 'Dream', 'Rêve', None, None),
], [
    (1, m(None, 'Dawit comes home from school. Emama asks "በላህ?" What does she want to know?', "Dawit rentre de l'école. Emama demande « በላህ ? » Que veut-elle savoir ?", 'If he has eaten',
          ['If he has eaten', 'If he has slept', 'If he has money', 'If he is ill'], ["S'il a mangé", "S'il a dormi", "S'il a de l'argent", "S'il est malade"],
          talk=talk('woman', 'በላህ?', False, 'አይ፣ አልበላሁም!'))),
    (5, m(None, 'You ate at school. What do you answer?', "Tu as mangé à l'école. Que réponds-tu ?", 'አዎ፣ በላሁ', ['አዎ፣ በላሁ', 'አይ፣ አልበላሁም', 'እተኛለሁ', 'ርቦኛል'])),
    (9, cook(None, 'አልበላህም? ይምጡ ይብሉ!', 'eat', 'woman', ['sit', 'stand', 'water'], 'Not eaten? Come and eat!', "Pas mangé ? Viens manger !")),
    (13, m(None, 'Meron yawns: "ደክሞኛል፣ እተኛለሁ።" What does she want?', 'Meron bâille : « ደክሞኛል፣ እተኛለሁ። » Que veut-elle ?', 'To sleep',
           ['To sleep', 'To eat', 'To dance', 'To shop'], ['Dormir', 'Manger', 'Danser', 'Faire des courses'])),
    (17, ty(None, 'Say you have eaten.', 'Dis que tu as mangé.', 'በላሁ')),
])

A = 'am-k6b4-'
B4 = topic(A, [
    ('ደህና እደሩ', 'Good night (polite)', 'Bonne nuit', None, None),
    ('መብራቱን ያብሩ', 'Switch on the light', 'Allumez la lumière', None, None),
    ('በሩን ይዝጉ', 'Close the door', 'Fermez la porte', None, None),
    ('ሌሊት', 'Night', 'Nuit', None, None),
    ('አልጋ', 'Bed', 'Lit', None, None),
    ('ተኛ', 'Sleep, he slept', 'Dormir, il a dormi', None, None),
], [
    (1, room(None, 'ሌሊት ሆነ። መብራቱን ያብሩ።', 'lamp', 'open', 'off', 'Night is coming: switch on the light.', "La nuit arrive : allume la lumière.")),
    (5, room(None, 'በሩን ይዝጉ።', 'door', 'open', 'on', 'Close the door for the night.', "Ferme la porte pour la nuit.")),
    (9, m(None, 'Emama goes to bed. What do you say?', 'Emama va se coucher. Que dis-tu ?', 'ደህና እደሩ', ['ደህና እደሩ', 'እንደምን አደሩ', 'መልካም ጉዞ', 'እንብላ'],
          talk=talk('woman', 'እተኛለሁ።', False, 'ደህና እደሩ!'))),
    (13, room(None, 'መብራቱን ያጥፉ፣ ይተኙ።', 'lamp', 'closed', 'on', 'Light off and sleep.', "Éteins la lumière et dors.")),
    (17, m(None, 'Where do you sleep?', 'Où dors-tu ?', 'አልጋ', ['አልጋ', 'ድስት', 'ገበያ', 'እሳት'])),
])

B5 = revision('am-k6b5-', [B1, B2, B3, B4])

B6 = day('am-k6b6-', [
    (1, room(None, 'ሜሮን፣ ተነሺ! መብራቱን ያጥፉ።', 'lamp', 'closed', 'on', 'Morning: light off.', "Le matin : éteins la lumière.")),
    (4, room(None, 'በሩን ይክፈቱ።', 'door', 'closed', 'off', 'Open the door.', "Ouvre la porte.")),
    (7, cook(None, 'ውሃ ያምጡ።', 'water', 'woman', ['wood', 'plate', 'sit'], 'Fetch water.', "Va chercher de l'eau.")),
    (10, m(None, 'After school: "በላህ?" You have not eaten. You say:', "Après l'école : « በላህ ? » Tu n'as pas mangé. Tu dis :", 'አይ፣ አልበላሁም',
           ['አይ፣ አልበላሁም', 'አዎ፣ በላሁ', 'ጠግቤአለሁ', 'ደህና እደሩ'])),
    (13, cook(None, 'ይምጡ ይብሉ!', 'eat', 'woman', ['sit', 'stand', 'water'], 'Come and eat.', "Viens manger.")),
    (16, room(None, 'ሌሊት ሆነ። በሩን ይዝጉ።', 'door', 'open', 'on', 'Night: close the door.', "La nuit : ferme la porte.")),
], [B1, B2, B3, B4])

B7 = boss('am-k6b7-',
          m(None, 'The routine test. Put the day in order: get up, wash, eat, sleep.', "L'épreuve de la routine. Mets la journée dans l'ordre : lever, toilette, repas, sommeil.",
            'ተነሺ፣ ይታጠቡ፣ ይብሉ፣ ይተኙ', ['ተነሺ፣ ይታጠቡ፣ ይብሉ፣ ይተኙ', 'ይተኙ፣ ይብሉ፣ ይታጠቡ፣ ተነሺ', 'ይብሉ፣ ይተኙ፣ ተነሺ፣ ይታጠቡ', 'ይታጠቡ፣ ይተኙ፣ ተነሺ፣ ይብሉ'],
            talk=talk('woman', 'ያሳዩኝ!', False)),
          m(None, 'Emama: "ሁሉንም በደንብ ይሠራሉ!" What does she say?', 'Emama : « ሁሉንም በደንብ ይሠራሉ ! » Que dit-elle ?', 'You do everything well!',
            ['You do everything well!', 'You are dirty!', 'You are late!', 'Go to sleep!'], ['Vous faites tout bien !', 'Vous êtes sale !', 'Vous êtes en retard !', 'Allez dormir !'],
            talk=talk('woman', 'ሁሉንም በደንብ ይሠራሉ!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('am-k6b-1', 'ተነሺ! እንደምን አደርሽ: waking up', 'ተነሺ ! እንደምን አደርሽ : le réveil', B1),
      ('am-k6b-2', 'ይታጠቡ, ይጥረጉ: morning chores', 'ይታጠቡ, ይጥረጉ : les corvées du matin', B2),
      ('am-k6b-3', 'በላህ? After school', "በላህ ? Après l'école", B3),
      ('am-k6b-4', 'ደህና እደሩ: bedtime', 'ደህና እደሩ : le coucher', B4),
      ('am-k6b-5', 'Revision: the routine chest', 'Révision : le coffre de la routine', B5),
      ('am-k6b-6', "A day in Meron's house", 'Une journée chez Meron', B6),
      ('am-k6b-7', 'The routine test', "L'épreuve de la routine", B7)]

# ══ Section 3: around the house ══
A = 'am-k6c1-'
C1 = topic(A, [
    ('ግቢ', 'Compound, yard', 'Concession, cour', '"ግቢ" = the family compound: houses around one yard, inside a fence or wall.', "« ግቢ » = la concession familiale : des maisons autour d'une cour, dans une clôture."),
    ('ቤት ውስጥ', 'Inside the house', 'Dans la maison', None, None),
    ('ውጭ', 'Outside', 'Dehors', None, None),
    ('በረንዳ', 'Veranda, porch', 'Véranda', '"በረንዳ" = the porch in front of the house, where people sit in the evening.', "« በረንዳ » = la véranda devant la maison, où l'on s'assoit le soir."),
    ('ክፍል', 'Room', 'Pièce, chambre', None, None),
    ('ሳሎን', 'Living room', 'Salon', None, None),
], [
    (1, m(None, 'Houses stand around one yard, inside a fence. What is it called?', 'Des maisons autour d\'une cour, dans une clôture. Comment ça se dit ?', 'ግቢ',
          ['ግቢ', 'አልጋ', 'በር', 'መብራት'])),
    (5, m(None, 'It is raining. Emama: "ቤት ውስጥ ይግቡ!" Where should you go?', 'Il pleut. Emama : « ቤት ውስጥ ይግቡ ! » Où dois-tu aller ?', 'Inside', ['Inside', 'Outside', 'To the market', 'To school'],
          ['Dedans', 'Dehors', 'Au marché', "À l'école"])),
    (9, m(None, 'The children play … (outside)', 'Les enfants jouent … (dehors)', 'ውጭ', ['ውጭ', 'ቤት ውስጥ', 'አልጋ', 'ድስት'])),
    (13, room(None, 'ውጭ ይጫወቱ። በሩን ይክፈቱ።', 'door', 'closed', 'on', '"ውጭ ይጫወቱ" = play outside: open the door.', "« ውጭ ይጫወቱ » = jouez dehors : ouvre la porte.")),
    (17, m(None, 'In the evening the family sits in front of the house. Where?', 'Le soir la famille s\'assoit devant la maison. Où ?', 'በረንዳ', ['በረንዳ', 'ድስት', 'ገበያ', 'እሳት'])),
])

A = 'am-k6c2-'
C2 = topic(A, [
    ('ወንበር', 'Chair, bench', 'Chaise, banc', None, None),
    ('ጠረጴዛ', 'Table', 'Table', None, None),
    ('ቅርጫት', 'Basket', 'Panier', None, None),
    ('መስኮት', 'Window', 'Fenêtre', None, None),
    ('ምንጣፍ', 'Mat, carpet', 'Natte, tapis', None, None),
    ('መደብ', 'Medeb (built-in mud bench)', 'Medeb (banc de terre)', '"መደብ" = the bench built of mud along the wall, covered with a mat.', "« መደብ » = le banc de terre bâti le long du mur, couvert d'une natte."),
], [
    (2, m(None, 'Gash Tesfaye comes in. The best seat is free. Who sits there?', "Gash Tesfaye entre. Le meilleur siège est libre. Qui s'y assoit ?", 'Gash Tesfaye, the elder',
          ['Gash Tesfaye, the elder', 'The youngest child', 'Nobody ever', 'The goat'], ["Gash Tesfaye, l'ancien", 'Le plus jeune', 'Jamais personne', 'La chèvre'])),
    (6, put(None, 'ሳሙናውን ጠረጴዛው ላይ ያስቀምጡ።', 'soap', 'shelf', 'woman', [('soap', 'basket'), ('bread', 'shelf'), ('soap', 'bench')], 'Soap on the table.', "Le savon sur la table.")),
    (10, put(None, 'ዳቦውን በቅርጫቱ ውስጥ ያስቀምጡ።', 'bread', 'basket', 'woman', [('bread', 'shelf'), ('eggs', 'basket'), ('bread', 'bench')], 'Bread in the basket.', "Le pain dans le panier.")),
    (14, m(None, 'Meron looks out at the rain. What does she open?', "Meron regarde la pluie dehors. Qu'ouvre-t-elle ?", 'መስኮት', ['መስኮት', 'ድስት', 'አልጋ', 'ወንበር'])),
    (18, put(None, 'ዘይቱን ከወንበሩ ስር ያስቀምጡ።', 'oil', 'bench', 'elder', [('oil', 'shelf'), ('oil', 'basket'), ('rice', 'bench')], 'Oil under the bench.', "L'huile sous le banc.")),
])

A = 'am-k6c3-'
C3 = topic(A, [
    ('ፍየል', 'Goat', 'Chèvre', None, None),
    ('ዶሮ', 'Chicken', 'Poule', None, None),
    ('ውሻ', 'Dog', 'Chien', None, None),
    ('ድመት', 'Cat', 'Chat', None, None),
    ('ላም', 'Cow', 'Vache', None, None),
    ('ጥንቸል', 'Rabbit, hare', 'Lapin, lièvre', None, None),
], [
    (1, m(None, 'Which animal says "meh" in the yard?', 'Quel animal fait « mêê » dans la cour ?', 'ፍየል', ['ፍየል', 'ዶሮ', 'ውሻ', 'ድመት'])),
    (5, m(None, 'Farmers plough the highland fields with oxen and get milk from the ላም. What is a ላም?', "Les paysans labourent avec des bœufs et ont du lait de la ላም. Qu'est-ce qu'une ላም ?", 'A cow',
          ['A cow', 'A goat', 'A cat', 'A chicken'], ['Une vache', 'Une chèvre', 'Un chat', 'Une poule'])),
    (9, m(None, 'The ዶሮ goes into the feast stew, ዶሮ ወጥ. What is it?', "La ዶሮ va dans le ragoût des fêtes, le ዶሮ ወጥ. Qu'est-ce que c'est ?", 'A chicken', ['A chicken', 'A dog', 'A cow', 'A goat'],
          ['Une poule', 'Un chien', 'Une vache', 'Une chèvre'])),
    (13, m(None, 'The ውሻ guards the house. What is it?', "Le ውሻ garde la maison. Qu'est-ce que c'est ?", 'Dog', ['Dog', 'Cat', 'Hare', 'Goat'],
           ['Chien', 'Chat', 'Lièvre', 'Chèvre'])),
    (17, ty(None, 'Type "cat" in Amharic.', 'Écris « chat » en amharique.', 'ድመት')),
])

A = 'am-k6c4-'
C4 = topic(A, [
    ('የት ነው?', 'Where is it?', 'Où est-ce ?', '"የት" = where, "ነው" = is.', "« የት » = où, « ነው » = est."),
    ('ጠረጴዛው ላይ ነው', 'It is on the table', "C'est sur la table", None, None),
    ('በቅርጫቱ ውስጥ ነው', 'It is in the basket', "C'est dans le panier", None, None),
    ('ከወንበሩ ስር ነው', 'It is under the chair', "C'est sous la chaise", None, None),
    ('ስር', 'Under', 'Sous', None, None),
    ('የት', 'Where', 'Où', None, None),
], [
    (1, m(None, 'Emama: "መብራቱ የት ነው?" It is on the table. What do you say?', 'Emama : « መብራቱ የት ነው ? » Elle est sur la table. Que dis-tu ?', 'ጠረጴዛው ላይ ነው',
          ['ጠረጴዛው ላይ ነው', 'በቅርጫቱ ውስጥ ነው', 'ከወንበሩ ስር ነው', 'ሩቅ ነው'], talk=talk('woman', 'መብራቱ የት ነው?', False))),
    (5, put(None, 'እንቁላሉን በቅርጫቱ ውስጥ ያስቀምጡ።', 'eggs', 'basket', 'woman', [('eggs', 'shelf'), ('sugar', 'basket'), ('eggs', 'bench')], 'Eggs in the basket.', "Les œufs dans le panier.")),
    (9, m(None, 'The cat sleeps under the chair. Which is right?', 'Le chat dort sous la chaise. Lequel est juste ?', 'ድመቱ ከወንበሩ ስር ይተኛል',
          ['ድመቱ ከወንበሩ ስር ይተኛል', 'ድመቱ ጠረጴዛው ላይ ይተኛል', 'ድመቱ በቅርጫቱ ውስጥ ይተኛል', 'ድመቱ ገበያ ነው'])),
    (13, put(None, 'ስኳሩን ከወንበሩ ስር ያስቀምጡ።', 'sugar', 'bench', 'woman', [('sugar', 'shelf'), ('sugar', 'basket'), ('soap', 'bench')], 'Sugar under the bench.', "Le sucre sous le banc.")),
    (17, m(None, 'Emama cannot find the soap. It is in the basket. Tell her.', 'Emama ne trouve pas le savon. Il est dans le panier. Dis-le-lui.', 'በቅርጫቱ ውስጥ ነው',
           ['በቅርጫቱ ውስጥ ነው', 'ጠረጴዛው ላይ ነው', 'ከወንበሩ ስር ነው', 'አለቀ'])),
])

C5 = revision('am-k6c5-', [C1, C2, C3, C4])

C6 = day('am-k6c6-', [
    (1, m(None, 'Saturday cleaning! Emama: "ግቢውን ይጥረጉ።" Where do you sweep?', 'Ménage du samedi ! Emama : « ግቢውን ይጥረጉ። » Où balaies-tu ?', 'The yard', ['The yard', 'The road', 'The market', 'The school'],
          ['La cour', 'La route', 'Le marché', "L'école"])),
    (4, put(None, 'ዳቦውን ጠረጴዛው ላይ ያስቀምጡ።', 'bread', 'shelf', 'woman', [('bread', 'basket'), ('eggs', 'shelf'), ('bread', 'bench')], 'Bread on the table.', "Le pain sur la table.")),
    (7, m(None, 'The goat came into the house! Where must it go?', 'La chèvre est entrée dans la maison ! Où doit-elle aller ?', 'ውጭ', ['ውጭ', 'ቤት ውስጥ', 'አልጋ', 'ድስት'])),
    (10, room(None, 'በሩን ይክፈቱ፣ ፍየሉ ይውጣ።', 'door', 'closed', 'on', 'Open the door so the goat goes out ("ይውጣ" = let it go out).', "Ouvre la porte pour que la chèvre sorte (« ይውጣ » = qu'elle sorte).")),
    (13, put(None, 'ዘይቱን ከወንበሩ ስር ያስቀምጡ።', 'oil', 'bench', 'woman', [('oil', 'shelf'), ('oil', 'basket'), ('rice', 'bench')], 'Oil under the bench.', "L'huile sous le banc.")),
    (16, m(None, 'Clean house! Emama: "በጣም ጥሩ!" You answer:', 'Maison propre ! Emama : « በጣም ጥሩ ! » Tu réponds :', 'አመሰግናለሁ', ['አመሰግናለሁ', 'የት ነው?', 'ርቦኛል', 'እተኛለሁ'])),
], [C1, C2, C3, C4])

C7 = boss('am-k6c7-',
          m(None, 'The house test. Emama cannot find the salt. It is in the basket. Tell her.', "L'épreuve de la maison. Emama ne trouve pas le sel. Il est dans le panier. Dis-le-lui.",
            'በቅርጫቱ ውስጥ ነው', ['በቅርጫቱ ውስጥ ነው', 'ጠረጴዛው ላይ ነው', 'ከወንበሩ ስር ነው', 'ውጭ ነው'],
            talk=talk('woman', 'ጨው የት ነው?', False)),
          m(None, 'Emama: "ቤቱን በደንብ ያውቃሉ!" What does she say?', 'Emama : « ቤቱን በደንብ ያውቃሉ ! » Que dit-elle ?', 'You know this house well!',
            ['You know this house well!', 'You are lost!', 'Go outside!', 'Feed the goat!'], ['Vous connaissez bien cette maison !', 'Vous êtes perdu !', 'Allez dehors !', 'Nourrissez la chèvre !'],
            talk=talk('woman', 'ቤቱን በደንብ ያውቃሉ!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('am-k6c-1', 'ቤት ውስጥ, ውጭ: inside and outside', 'ቤት ውስጥ, ውጭ : dedans et dehors', C1),
      ('am-k6c-2', 'ወንበር, ጠረጴዛ: furniture', 'ወንበር, ጠረጴዛ : les meubles', C2),
      ('am-k6c-3', 'ፍየል, ላም, ጥንቸል: animals', 'ፍየል, ላም, ጥንቸል : les animaux', C3),
      ('am-k6c-4', 'የት ነው? Where things are', 'የት ነው ? Où sont les choses', C4),
      ('am-k6c-5', 'Revision: the house chest', 'Révision : le coffre de la maison', C5),
      ('am-k6c-6', 'Saturday cleaning', 'Le ménage du samedi', C6),
      ('am-k6c-7', 'The house test', "L'épreuve de la maison", C7)]

if __name__ == '__main__':
    lk.write(START, END, 6, {1: S1, 2: S2, 3: S3})
