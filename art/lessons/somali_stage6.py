"""Somali stage 6, Jikada Hooyo (Hooyo's kitchen): 3 sections x 7 lessons (12/16, notes/somali-plan.md).
Mirrors wolof_stage6.py slot for slot (= IGBO stage 6):
  1 Cooking (put things in the pot / the fire / on the table, hungry / thirsty / full, Somali food, meals)
  2 Daily routine (waking in Hodan's room, chores, Wax ma cuntay?, bedtime)
  3 Around the house (inside / outside, the yard, furniture, animals, where things are)
Scenes: kitchen (put mode + counting plates), body (belly, mouth), Hodan's room, the shop shelves (on / in / under).
Run AFTER somali_stage5.py:  python art/lessons/somali_stage6.py      Every line needs native review.
Somali food: canjeero, bariis iskukaris, sambuusi, hilib ari, muufo, soor; shaah (spiced tea) with every meal."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


lk, l3, l4, l5 = load('lk', 'somali_kit.py'), load('l3', 'somali_stage3.py'), load('l4', 'somali_stage4.py'), load('l5', 'somali_stage5.py')
m, ty, talk, room, act, WHO = lk.m, lk.ty, lk.talk, lk.room, lk.act, lk.WHO
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
cook, count, put, body = l3.cook, l3.count, l4.put, l5.body
START, END = '  // >>> stage-6 (art/lessons/somali_stage6.py)', '  // <<< stage-6'

# labels must match KITCHEN_PLACES + the put actions in ActStage.tsx (same as wolof_stage6.py)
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
A = 'so-k6a1-'
A1 = topic(A, [
    ('Karis', 'Cook', 'Cuisine', '"Karis" = cook: "aan karinno" = let us cook.', "« Karis » = cuisine : « aan karinno » = cuisinons."),
    ('Dabka', 'The fire', 'Le feu', None, None),
    ('Walaaq', 'Stir', 'Remue', None, None),
    ('Dheri', 'Cooking pot', 'Marmite', '"Dheri" = the cooking pot: the old clay pot, now often metal.', "« Dheri » = la marmite : l'ancienne marmite en terre, souvent en métal aujourd'hui."),
    ('Shub', 'Pour', 'Verse', None, None),
    ('Miiska dushiisa', 'On the table', 'Sur la table', None, None),
], [
    (1, m(None, "Hodan is in Hooyo's kitchen: \"Kaalay, aan karinno!\" What does she say?", "Hodan est dans la cuisine de Hooyo : « Kaalay, aan karinno ! » Que dit-elle ?", "Come, let's cook!",
          ["Come, let's cook!", "Come, let's go to school!", "Come, let's dance!", "Come, let's sleep!"],
          ['Viens, cuisinons !', "Viens, allons à l'école !", 'Viens, dansons !', 'Viens, dormons !'],
          talk=talk('woman', 'Kaalay, aan karinno!', True, 'Haa!'))),
    (3, kput(None, 'Xaabada dabka geli.', 'wood', 'fire', 'woman', [('wood', 'pot'), ('salt', 'fire'), ('plate', 'table')],
             '"Dabka geli" = put it in the fire.', "« Dabka geli » = mets-le dans le feu.")),
    (6, kput(None, 'Cusbada dheriga ku shub.', 'salt', 'pot', 'woman', [('salt', 'fire'), ('pepper', 'pot'), ('salt', 'table')],
             '"Dheriga ku shub" = pour it into the pot.', "« Dheriga ku shub » = verse-le dans la marmite.")),
    (9, kput(None, 'Basbaaska dheriga geli.', 'pepper', 'pot', 'woman', [('pepper', 'fire'), ('salt', 'pot'), ('wood', 'fire')], 'Pepper into the pot.', "Le piment dans la marmite.")),
    (12, m(None, 'Hooyo says "Bariiska walaaq." What do you do?', 'Hooyo dit « Bariiska walaaq. » Que fais-tu ?', 'Stir the rice',
           ['Stir the rice', 'Drink the rice', 'Throw the rice', 'Sell the rice'], ['Remuer le riz', 'Boire le riz', 'Jeter le riz', 'Vendre le riz'])),
    (15, kput(None, 'Saxamada miiska saar.', 'plate', 'table', 'woman', [('plate', 'fire'), ('salt', 'table'), ('pepper', 'table')], 'Plates on the table.', "Les assiettes sur la table.")),
    (18, plates(None, 'Saddex baan nahay. Saddex saxan i keen.', 3, 'woman', 'Three people, three plates ("saddex saxan").', "Trois personnes, trois assiettes (« saddex saxan »).")),
])

A = 'so-k6a2-'
A2 = topic(A, [
    ('Waan gaajaysanahay', 'I am hungry', "J'ai faim", '"Gaajo" = hunger: "waan gaajaysanahay" = I am hungry.', "« Gaajo » = la faim : « waan gaajaysanahay » = j'ai faim."),
    ('Waan harraadsanahay', 'I am thirsty', "J'ai soif", None, None),
    ('Waan dhergay', 'I am full', "J'ai assez mangé", '"Dhereg" = being full, satisfied.', "« Dhereg » = être rassasié."),
    ('Gaajo', 'Hunger', 'Faim', None, None),
    ('Cun', 'Eat', 'Mange', None, None),
    ('Cab', 'Drink', 'Bois', None, None),
], [
    (1, m(None, 'Cabdi holds his belly: "Waan gaajaysanahay!" What does he need?', 'Cabdi se tient le ventre : « Waan gaajaysanahay ! » De quoi a-t-il besoin ?', 'Food',
          ['Food', 'Water', 'Sleep', 'Money'], ['De la nourriture', "De l'eau", 'Dormir', "De l'argent"], talk=talk('ugo', 'Waan gaajaysanahay!', False))),
    (5, cook(None, 'Waan harraadsanahay. Biyo i keen.', 'water', 'ugo', ['wood', 'plate', 'sit'], '"Waan harraadsanahay" = I am thirsty.', "« Waan harraadsanahay » = j'ai soif.")),
    (9, body(None, 'Ma dhergtay? Caloosha i tus.', 'belly', 'woman', '"Ma dhergtay?" = are you full? Show your belly.', "« Ma dhergtay ? » = tu as assez mangé ? Montre ton ventre.")),
    (13, m(None, 'Hooyo offers more bariis. You are full. What do you say?', 'Hooyo propose encore du bariis. Tu as assez mangé. Que dis-tu ?', 'Maya, waan dhergay, mahadsanid',
           ['Maya, waan dhergay, mahadsanid', 'Haa, waan gaajaysanahay', 'Waan harraadsanahay', 'Waan daallanahay'])),
    (17, ty(None, 'Say you are hungry.', 'Dis que tu as faim.', 'Waan gaajaysanahay')),
])

A = 'so-k6a3-'
A3 = topic(A, [
    ('Canjeero', 'Canjeero flatbread', 'Galette canjeero', '"Canjeero" = the thin, spongy, slightly sour pancake eaten at breakfast, cooked on a flat pan.', "« Canjeero » = la crêpe fine, spongieuse et un peu aigre du petit-déjeuner, cuite sur une plaque."),
    ('Sambuusi', 'Sambuusi pastry', 'Sambuusi', '"Sambuusi" = fried triangle pastries filled with spiced meat, loved in Ramadan.', "« Sambuusi » = beignets triangulaires frits farcis de viande épicée, aimés pendant le Ramadan."),
    ('Muufo', 'Muufo bread', 'Pain muufo', None, None),
    ('Hilib ari', 'Goat meat', 'Viande de chèvre', '"Hilib ari" = goat meat: cooked for guests and feasts.', "« Hilib ari » = viande de chèvre : cuisinée pour les invités et les fêtes."),
    ('Digaag', 'Chicken', 'Poulet', None, None),
    ('Basal', 'Onion', 'Oignon', None, None),
], [
    (1, m(None, 'Hooyo cooks rice with spices, meat and raisins for guests. Which dish is it?', 'Hooyo cuit du riz aux épices, de la viande et des raisins pour les invités. Quel plat ?', 'Bariis iskukaris',
          ['Bariis iskukaris', 'Canjeero', 'Sambuusi', 'Muufo'], ex='"Bariis iskukaris" = spiced rice cooked together with the meat broth: the dish for guests.', exf="« Bariis iskukaris » = riz épicé cuit avec le bouillon de viande : le plat des invités.")),
    (5, m(None, 'Which is the thin spongy pancake of breakfast?', 'Laquelle est la crêpe fine et spongieuse du petit-déjeuner ?', 'Canjeero', ['Canjeero', 'Sambuusi', 'Hilib ari', 'Basal'])),
    (9, cook(None, 'Hilibka i keen.', 'food', 'woman', ['plate', 'wood', 'pepper'], '"Hilib" = meat: bring the food.', "« Hilib » = viande : apporte le repas.")),
    (13, m(None, 'Fried triangles filled with spiced meat. What are they?', "Des triangles frits farcis de viande épicée. Qu'est-ce que c'est ?", 'Sambuusi',
           ['Sambuusi', 'Muufo', 'Canjeero', 'Bariis'])),
    (17, m(None, '"Digaag" is ...?', '« Digaag » est ... ?', 'Chicken', ['Chicken', 'Beans', 'Fish', 'Pepper'], ['Du poulet', 'Des haricots', 'Du poisson', 'Du piment'])),
])

A = 'so-k6a4-'
A4 = topic(A, [
    ('Quraac', 'Breakfast', 'Petit-déjeuner', None, None),
    ('Qado', 'Lunch', 'Déjeuner', '"Qado" = the midday meal, the big meal of the day (often rice and meat).', "« Qado » = le repas de midi, le grand repas du jour (souvent riz et viande)."),
    ('Casho', 'Dinner', 'Dîner', None, None),
    ('Canjeero iyo shaah', 'Canjeero and tea', 'Canjeero et thé', '"Shaah" = tea, boiled with milk, sugar, cardamom and ginger.', "« Shaah » = le thé, bouilli avec du lait, du sucre, de la cardamome et du gingembre."),
    ('Aan wax cunno', "Let's eat", 'Mangeons', None, None),
    ('Shaah', 'Tea', 'Thé', None, None),
], [
    (1, m(None, 'Early morning, Hodan has canjeero and tea. Which meal is it?', 'Tôt le matin, Hodan prend du canjeero et du thé. Quel repas ?', 'Quraac',
          ['Quraac', 'Qado', 'Casho', 'Mahadsanid'])),
    (5, plates(None, 'Qadadu waa diyaar! Shan baan nahay.', 5, 'woman', 'Lunch is ready! Five plates.', "Le déjeuner est prêt ! Cinq assiettes.")),
    (9, m(None, 'Someone walks past while you eat. Somali custom: what do you say?', "Quelqu'un passe pendant que tu manges. La coutume somalie : que dis-tu ?", 'Kaalay wax cun',
          ['Kaalay wax cun', 'Guriga tag', 'Waan dhergay', 'Nabad gelyo'], ex='You invite a passer-by to share the food; a guest is always welcome at the plate.',
          exf="On invite un passant à partager le repas ; un invité est toujours le bienvenu au plat.")),
    (13, cook(None, 'Cashadu waa diyaar. Kaalay wax cun!', 'eat', 'woman', ['sit', 'stand', 'water'], 'Dinner is ready: take it and sit.', "Le dîner est prêt : prends et assieds-toi.")),
    (17, ty(None, "Say \"let's eat\".", 'Dis « mangeons ».', 'Aan wax cunno')),
])

A5 = revision('so-k6a5-', [A1, A2, A3, A4])

A6 = day('so-k6a6-', [
    (1, m(None, 'Friday: the whole family comes. Hooyo: "Maanta bariis iskukaris baan karinaynaa!" What will you cook?', 'Vendredi : toute la famille vient. Hooyo : « Maanta bariis iskukaris baan karinaynaa ! » Que cuisinez-vous ?',
          'Spiced rice', ['Spiced rice', 'Bread and tea', 'Only meat', 'Canjeero'], ['Du riz épicé', 'Du pain et du thé', 'Seulement de la viande', 'Du canjeero'])),
    (4, kput(None, 'Xaabada dabka geli.', 'wood', 'fire', 'woman', [('wood', 'table'), ('pepper', 'fire'), ('plate', 'pot')], 'Wood in the fire.', "Du bois dans le feu.")),
    (7, kput(None, 'Basbaaska dheriga geli.', 'pepper', 'pot', 'woman', [('pepper', 'table'), ('salt', 'fire'), ('wood', 'pot')], 'Pepper into the pot.', "Le piment dans la marmite.")),
    (10, plates(None, 'Lix baan nahay. Lix saxan i keen.', 6, 'woman', 'Six of us.', "Nous sommes six.")),
    (13, cook(None, 'Cuntadu way bislaatay. Keen.', 'food', 'woman', ['plate', 'wood', 'pepper'], 'Bring the food.', "Apporte le repas.")),
    (16, m(None, 'After the meal Awoowe says "Waan dhergay, alxamdulillaah!" What does it mean?', 'Après le repas Awoowe dit « Waan dhergay, alxamdulillaah ! » Que veut-il dire ?', 'I am full, praise God',
           ['I am full, praise God', 'I am hungry', 'I am tired', 'I am sick'], ["J'ai assez mangé, Dieu merci", "J'ai faim", 'Je suis fatigué', 'Je suis malade'])),
], [A1, A2, A3, A4])

A7 = boss('so-k6a7-',
          kput(None, 'Isku day! Cusbada dheriga ku shub.', 'salt', 'pot', 'woman', [('salt', 'table'), ('pepper', 'fire'), ('wood', 'pot')],
               "Hooyo's test (isku day = try): salt into the pot.", "L'épreuve de Hooyo (isku day = essaie) : le sel dans la marmite."),
          m(None, 'Hooyo tastes: "Cunto karinta waad taqaannaa!" What does she say?', 'Hooyo goûte : « Cunto karinta waad taqaannaa ! » Que dit-elle ?', 'You know how to cook!',
            ['You know how to cook!', 'You know how to trade!', 'You know how to drum!', 'You are a guest!'], ['Tu sais cuisiner !', 'Tu sais faire du commerce !', 'Tu sais jouer du tambour !', 'Tu es un invité !'],
            ex='"Cunto karis" = cooking food: your title for this stage!', exf="« Cunto karis » = la cuisine : ton titre !", talk=talk('woman', 'Si fiican baad u samaysay! Cunto karinta waad taqaannaa!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('so-k6a-1', 'Aan karinno! Cooking with Hooyo', 'Aan karinno ! Cuisiner avec Hooyo', A1),
      ('so-k6a-2', 'Waan gaajaysanahay: hungry, thirsty, full', 'Waan gaajaysanahay : faim, soif, rassasié', A2),
      ('so-k6a-3', 'Canjeero, sambuusi, hilib ari: Somali food', 'Canjeero, sambuusi, hilib ari : la cuisine somalie', A3),
      ('so-k6a-4', 'Quraac to casho: meals', 'Du quraac au casho : les repas', A4),
      ('so-k6a-5', 'Revision: the kitchen chest', 'Révision : le coffre de la cuisine', A5),
      ('so-k6a-6', 'Friday family dinner', 'Le dîner du vendredi', A6),
      ('so-k6a-7', "Hooyo's cooking test", "L'épreuve de cuisine de Hooyo", A7)]

# ══ Section 2: daily routine (Igbo: morning room, chores, ị riela nri?, bedtime) ══
A = 'so-k6b1-'
B1 = topic(A, [
    ('Toos', 'Wake up, get up', 'Réveille-toi', None, None),
    ('Waa subax', 'It is morning', "C'est le matin", None, None),
    ('Nal', 'Light, lamp', 'Lumière, lampe', None, None),
    ('Dami nalka', 'Put out the light', 'Éteins la lumière', None, None),
    ('Fur albaabka', 'Open the door', 'Ouvre la porte', None, None),
    ('Albaab', 'Door', 'Porte', None, None),
], [
    (1, m(None, 'Hooyo knocks: "Hodan, toos! Waa subax!" What does she want?', 'Hooyo frappe : « Hodan, toos ! Waa subax ! » Que veut-elle ?', 'Hodan to wake up',
          ['Hodan to wake up', 'Hodan to sleep', 'Hodan to cook', 'Hodan to leave'], ['Que Hodan se réveille', 'Que Hodan dorme', 'Que Hodan cuisine', 'Que Hodan parte'])),
    (4, room(None, 'Waa subax. Dami nalka.', 'lamp', 'closed', 'on', 'It is morning: put out the light.', "C'est le matin : éteins la lumière.")),
    (8, room(None, 'Fadlan, fur albaabka.', 'door', 'closed', 'off', 'Open the door for the morning air.', "Ouvre la porte pour l'air du matin.")),
    (12, m(None, 'Hodan greets Hooyo in the morning. Which greeting?', 'Hodan salue Hooyo le matin. Quelle salutation ?', 'Subax wanaagsan, Hooyo',
           ['Subax wanaagsan, Hooyo', 'Habeen wanaagsan, Hooyo', 'Nabad gelyo, Hooyo', 'Safar wanaagsan, Hooyo'])),
    (16, ty(None, 'Say "wake up".', 'Dis « réveille-toi ».', 'Toos')),
])

A = 'so-k6b2-'
B2 = topic(A, [
    ('Qubeyso', 'Take a bath, wash', 'Lave-toi', None, None),
    ('Cadayga', 'The tooth-stick', 'Le bâton à dents', '"Caday" = the tooth-stick, a twig chewed to clean the teeth; many people still use it.', "« Caday » = le bâton à dents, une brindille mâchée pour se nettoyer les dents ; beaucoup l'utilisent encore."),
    ('Xaaq', 'Sweep', 'Balaie', None, None),
    ('Xiro dharka', 'Put on your clothes', 'Mets tes habits', None, None),
    ('Biyo dhaami', 'Fetch water', "Va chercher de l'eau", None, None),
    ('Shaqo', 'Work, chore', 'Travail, corvée', None, None),
], [
    (1, m(None, 'First thing in the morning, Cabdi sweeps the yard. What is he doing?', 'Tôt le matin, Cabdi balaie la cour. Que fait-il ?', 'Wuu xaaqayaa',
          ['Wuu xaaqayaa', 'Wuu qubeysanayaa', 'Wuu cunayaa', 'Wuu seexanayaa'],
          ex='"Wuu xaaqayaa" = he is sweeping. Children sweep the yard (deyr) before school.', exf="« Wuu xaaqayaa » = il balaie. Les enfants balaient la cour (deyr) avant l'école.")),
    (5, m(None, 'Hooyo: "Tag qubeyso!" What should you do?', 'Hooyo : « Tag qubeyso ! » Que dois-tu faire ?', 'Go and bathe', ['Go and bathe', 'Go to sleep', 'Go to school', 'Go and eat'],
          ['Aller te laver', 'Aller dormir', "Aller à l'école", 'Aller manger'])),
    (9, cook(None, 'Biyo dhaami, keen.', 'water', 'woman', ['wood', 'plate', 'sit'], '"Biyo dhaami" = fetch water: bring the water.', "« Biyo dhaami » = va chercher de l'eau : apporte l'eau.")),
    (13, body(None, 'Cadayga ma isticmaashay? Afkaaga i tus.', 'mouth', 'woman', 'Used the tooth-stick? Show your mouth.', "Tu as utilisé le bâton à dents ? Montre ta bouche.")),
    (17, m(None, 'Before school you put on your uniform. Which words?', "Avant l'école tu mets ton uniforme. Quels mots ?", 'Xiro dharka', ['Xiro dharka', 'Xaaq', 'Qubeyso', 'Cun'])),
])

A = 'so-k6b3-'
B3 = topic(A, [
    ('Wax ma cuntay?', 'Have you eaten?', 'As-tu mangé ?', '"Wax ma cuntay?" = have you eaten something? An everyday sign of care.', "« Wax ma cuntay ? » = as-tu mangé quelque chose ? Un signe d'attention."),
    ('Waan cunay', 'I have eaten', "J'ai mangé", None, None),
    ('Weli ma cunin', 'I have not eaten yet', "Je n'ai pas encore mangé", '"Weli" = still, yet: "weli ma cunin" = I have not eaten yet.', "« Weli » = encore : « weli ma cunin » = je n'ai pas encore mangé."),
    ('Guriga ayaan joogaa', 'I am at home', 'Je suis à la maison', None, None),
    ('Waan seexanayaa', 'I am going to sleep', 'Je vais dormir', None, None),
    ('Hurdo', 'Sleep', 'Sommeil', None, None),
], [
    (1, m(None, 'Cabdi comes home from school. Hooyo asks "Wax ma cuntay?" What does she want to know?', "Cabdi rentre de l'école. Hooyo demande « Wax ma cuntay ? » Que veut-elle savoir ?", 'If he has eaten',
          ['If he has eaten', 'If he has slept', 'If he has money', 'If he is sick'], ["S'il a mangé", "S'il a dormi", "S'il a de l'argent", "S'il est malade"],
          talk=talk('woman', 'Wax ma cuntay?', False, 'Maya, weli ma cunin!'))),
    (5, m(None, 'You ate at school. What do you answer?', "Tu as mangé à l'école. Que réponds-tu ?", 'Haa, waan cunay', ['Haa, waan cunay', 'Maya, weli ma cunin', 'Waan daallanahay', 'Waan imid'])),
    (9, cook(None, 'Weli ma cunin? Kaalay wax cun!', 'eat', 'woman', ['sit', 'stand', 'water'], 'Not eaten yet? Come and eat!', "Pas encore mangé ? Viens manger !")),
    (13, m(None, 'Hodan yawns: "Waan daallanahay, waan seexanayaa." What does she want?', 'Hodan bâille : « Waan daallanahay, waan seexanayaa. » Que veut-elle ?', 'To sleep',
           ['To sleep', 'To eat', 'To dance', 'To shop'], ['Dormir', 'Manger', 'Danser', 'Faire des courses'])),
    (17, ty(None, 'Say you have eaten.', 'Dis que tu as mangé.', 'Waan cunay')),
])

A = 'so-k6b4-'
B4 = topic(A, [
    ('Habeen wanaagsan', 'Good night', 'Bonne nuit', '"Habeen wanaagsan" = good night; the answer is "Adiguna" = you too.', "« Habeen wanaagsan » = bonne nuit ; on répond « Adiguna » = toi aussi."),
    ('Shid nalka', 'Switch on the light', 'Allume la lumière', None, None),
    ('Xir albaabka', 'Close the door', 'Ferme la porte', None, None),
    ('Habeen', 'Night', 'Nuit', None, None),
    ('Adiguna', 'You too', 'Toi aussi', None, None),
    ('Riyo', 'Dream', 'Rêve', None, None),
], [
    (1, room(None, 'Waa habeen. Shid nalka.', 'lamp', 'open', 'off', 'It is night: switch on the light.', "Il fait nuit : allume la lumière.")),
    (5, room(None, 'Xir albaabka.', 'door', 'open', 'on', 'Close the door for the night.', "Ferme la porte pour la nuit.")),
    (9, m(None, 'Hooyo goes to bed. What do you say?', 'Hooyo va se coucher. Que dis-tu ?', 'Habeen wanaagsan, Hooyo', ['Habeen wanaagsan, Hooyo', 'Assalaamu calaykum, Hooyo', 'Safar wanaagsan, Hooyo', 'Si fiican baad u samaysay, Hooyo'],
          talk=talk('woman', 'Waan seexanayaa.', False, 'Habeen wanaagsan!'))),
    (13, room(None, 'Dami nalka, seexo.', 'lamp', 'closed', 'on', 'Light off and sleep.', "Éteins la lumière et dors.")),
    (17, m(None, '"Adiguna!" means ...?', '« Adiguna ! » veut dire ... ?', 'You too', ['You too', 'Good morning', 'Welcome', 'Well done'],
           ['Toi aussi', 'Bonjour', 'Bienvenue', 'Bravo'])),
])

B5 = revision('so-k6b5-', [B1, B2, B3, B4])

B6 = day('so-k6b6-', [
    (1, room(None, 'Hodan, toos! Dami nalka.', 'lamp', 'closed', 'on', 'Morning: light off.', "Le matin : éteins la lumière.")),
    (4, room(None, 'Fur albaabka.', 'door', 'closed', 'off', 'Open the door.', "Ouvre la porte.")),
    (7, cook(None, 'Biyo dhaami.', 'water', 'woman', ['wood', 'plate', 'sit'], 'Fetch water.', "Va chercher de l'eau.")),
    (10, m(None, 'After school: "Wax ma cuntay?" You have not eaten. You say:', "Après l'école : « Wax ma cuntay ? » Tu n'as pas mangé. Tu dis :", 'Maya, weli ma cunin',
           ['Maya, weli ma cunin', 'Haa, waan cunay', 'Waan dhergay', 'Habeen wanaagsan'])),
    (13, cook(None, 'Kaalay wax cun!', 'eat', 'woman', ['sit', 'stand', 'water'], 'Come and eat.', "Viens manger.")),
    (16, room(None, 'Waa habeen. Xir albaabka.', 'door', 'open', 'on', 'Night: close the door.', "La nuit : ferme la porte.")),
], [B1, B2, B3, B4])

B7 = boss('so-k6b7-',
          m(None, 'The routine test. Put the day in order: wake up, bathe, eat, sleep.', "L'épreuve de la routine. Mets la journée dans l'ordre : réveil, toilette, repas, sommeil.",
            'Toos, qubeyso, cun, seexo', ['Toos, qubeyso, cun, seexo', 'Seexo, cun, qubeyso, toos', 'Cun, seexo, toos, qubeyso', 'Qubeyso, seexo, toos, cun'],
            talk=talk('woman', 'Maalintaada i tus.', False)),
          m(None, 'Hooyo: "Wax walba si fiican baad u samaysaa!" What does she say?', 'Hooyo : « Wax walba si fiican baad u samaysaa ! » Que dit-elle ?', 'You do everything well!',
            ['You do everything well!', 'You are dirty!', 'You are late!', 'Go to sleep!'], ['Tu fais tout bien !', 'Tu es sale !', 'Tu es en retard !', 'Va dormir !'],
            talk=talk('woman', 'Wax walba si fiican baad u samaysaa!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('so-k6b-1', 'Toos! Waa subax: waking up', 'Toos ! Waa subax : le réveil', B1),
      ('so-k6b-2', 'Qubeyso, xaaq: morning chores', 'Qubeyso, xaaq : les corvées du matin', B2),
      ('so-k6b-3', 'Wax ma cuntay? After school', "Wax ma cuntay ? Après l'école", B3),
      ('so-k6b-4', 'Habeen wanaagsan: bedtime', 'Habeen wanaagsan : le coucher', B4),
      ('so-k6b-5', 'Revision: the routine chest', 'Révision : le coffre de la routine', B5),
      ('so-k6b-6', "A day in Hodan's house", "Une journée chez Hodan", B6),
      ('so-k6b-7', 'The routine test', "L'épreuve de la routine", B7)]

# ══ Section 3: around the house (Igbo: inside / outside, furniture, animals, where things are) ══
A = 'so-k6c1-'
C1 = topic(A, [
    ('Guri', 'House, home', 'Maison', None, None),
    ('Gudaha', 'Inside', 'Dedans', None, None),
    ('Dibadda', 'Outside', 'Dehors', None, None),
    ('Deyr', 'Yard, fence', 'Cour, clôture', '"Deyr" = the fence or wall around the yard, and the yard inside it, where people sit and drink shaah.', "« Deyr » = la clôture ou le mur autour de la cour, et la cour elle-même, où l'on s'assoit pour boire le shaah."),
    ('Qol', 'Room', 'Chambre', None, None),
    ('Sariir', 'Bed', 'Lit', None, None),
], [
    (1, m(None, 'A wall goes around the house and its yard. What is it called?', 'Un mur entoure la maison et sa cour. Comment ça se dit ?', 'Deyr',
          ['Deyr', 'Sariir', 'Albaab', 'Nal'])),
    (5, m(None, 'It is raining. Hooyo: "Gudaha soo gal!" Where should you go?', 'Il pleut. Hooyo : « Gudaha soo gal ! » Où dois-tu aller ?', 'Inside', ['Inside', 'Outside', 'To the market', 'To school'],
          ['Dedans', 'Dehors', 'Au marché', "À l'école"])),
    (9, m(None, 'The children play ... (outside)', 'Les enfants jouent ... (dehors)', 'Dibadda', ['Dibadda', 'Gudaha', 'Sariirta', 'Dheriga'])),
    (13, room(None, 'Dibadda u bax oo ciyaar. Fur albaabka.', 'door', 'closed', 'on', '"Ciyaar" = play: open the door and go out.', "« Ciyaar » = joue : ouvre la porte et sors.")),
    (17, m(None, 'Where do you sleep?', 'Où dors-tu ?', 'Sariirta', ['Sariirta', 'Dheriga', 'Suuqa', 'Dabka'], ex='"Sariirta" = the bed.', exf="« Sariirta » = le lit.")),
])

A = 'so-k6c2-'
C2 = topic(A, [
    ('Kursi', 'Chair', 'Chaise', None, None),
    ('Miis', 'Table', 'Table', None, None),
    ('Kolay', 'Basket', 'Panier', None, None),
    ('Daaqad', 'Window', 'Fenêtre', None, None),
    ('Gogol', 'Mat', 'Natte', '"Gogol" = the woven mat people sit and sleep on.', "« Gogol » = la natte tressée sur laquelle on s'assoit et on dort."),
    ('Kursiga Awoowe', "Grandfather's chair", "La chaise d'Awoowe", "\"Kursiga Awoowe\" = the elder's chair: the best seat is kept for the oldest person.", "« Kursiga Awoowe » = la chaise de l'ancien : la meilleure place est pour le plus âgé."),
], [
    (2, m(None, 'Awoowe comes in. The best chair is free. Who sits there?', "Awoowe entre. La meilleure chaise est libre. Qui s'y assoit ?", 'Awoowe, the elder',
          ['Awoowe, the elder', 'The youngest child', 'Nobody ever', 'The goat'], ["Awoowe, l'ancien", 'Le plus jeune', 'Jamais personne', 'La chèvre'])),
    (6, put(None, 'Saabuunta miiska saar.', 'soap', 'shelf', 'woman', [('soap', 'basket'), ('bread', 'shelf'), ('soap', 'bench')], 'Soap on the table.', "Le savon sur la table.")),
    (10, put(None, 'Rootiga kolayga geli.', 'bread', 'basket', 'woman', [('bread', 'shelf'), ('eggs', 'basket'), ('bread', 'bench')], 'Bread in the basket.', "Le pain dans le panier.")),
    (14, m(None, 'Hodan looks out at the rain. What does she open?', "Hodan regarde la pluie dehors. Qu'ouvre-t-elle ?", 'Daaqad', ['Daaqad', 'Dheri', 'Sariir', 'Kursi'])),
    (18, put(None, 'Saliidda kursiga hoostiisa dhig.', 'oil', 'bench', 'elder', [('oil', 'shelf'), ('oil', 'basket'), ('rice', 'bench')], 'Oil under the bench.', "L'huile sous le banc.")),
])

A = 'so-k6c3-'
C3 = topic(A, [
    ('Ri', 'Goat', 'Chèvre', None, None),
    ('Digaag', 'Chicken', 'Poule', None, None),
    ('Eey', 'Dog', 'Chien', None, None),
    ('Bisad', 'Cat', 'Chat', None, None),
    ('Geel', 'Camel', 'Chameau', '"Geel" = camels: the pride of Somali herders; there are more camels in Somalia than almost anywhere.', "« Geel » = les chameaux : la fierté des éleveurs somalis ; la Somalie compte plus de chameaux que presque tout autre pays."),
    ('Bakayle', 'Hare', 'Lièvre', '"Bakayle" = the hare, the clever one of many Somali tales.', "« Bakayle » = le lièvre, le malin de beaucoup de contes somalis."),
], [
    (1, m(None, 'Which animal says "meh" in the yard?', 'Quel animal fait « mêê » dans la cour ?', 'Ri', ['Ri', 'Digaag', 'Eey', 'Bisad'])),
    (5, m(None, 'Herders take the geel far into the bush for grass and water. What are they?', "Les éleveurs mènent les geel loin dans la brousse pour l'herbe et l'eau. Qu'est-ce que c'est ?", 'Camels', ['Camels', 'Goats', 'Cats', 'Chickens'],
          ['Des chameaux', 'Des chèvres', 'Des chats', 'Des poules'])),
    (9, m(None, 'Which animal is the clever one in many Somali tales?', 'Quel animal est le malin de beaucoup de contes somalis ?', 'Bakayle', ['Bakayle', 'Eey', 'Geel', 'Ri'])),
    (13, m(None, 'The eey guards the house. What is it?', "L'eey garde la maison. Qu'est-ce que c'est ?", 'Dog', ['Dog', 'Cat', 'Hare', 'Goat'],
           ['Chien', 'Chat', 'Lièvre', 'Chèvre'])),
    (17, ty(None, 'Type "cat" in Somali.', 'Écris « chat » en somali.', 'Bisad')),
])

A = 'so-k6c4-'
C4 = topic(A, [
    ('Xaggee buu yaal?', 'Where is it?', 'Où est-ce ?', '"Xaggee buu yaal?" = where is it lying? "Aaway ...?" also asks where something is.', "« Xaggee buu yaal ? » = où se trouve-t-il ? « Aaway ... ? » demande aussi où est quelque chose."),
    ('Miiska dusha ayuu saaran yahay', 'It is on the table', "C'est sur la table", None, None),
    ('Kolayga ayuu ku jiraa', 'It is in the basket', "C'est dans le panier", None, None),
    ('Kursiga hoostiisa ayuu yaal', 'It is under the chair', "C'est sous la chaise", None, None),
    ('Agtiisa', 'Beside it', 'À côté', None, None),
    ('Hortiisa', 'In front of it', 'Devant', None, None),
], [
    (1, m(None, 'Hooyo: "Aaway nalkaygii?" It is on the table. What do you say?', 'Hooyo : « Aaway nalkaygii ? » Elle est sur la table. Que dis-tu ?', 'Miiska dusha ayuu saaran yahay',
          ['Miiska dusha ayuu saaran yahay', 'Kolayga ayuu ku jiraa', 'Kursiga hoostiisa ayuu yaal', 'Waa fog yahay'], talk=talk('woman', 'Aaway nalkaygii?', False))),
    (5, put(None, 'Ukunta kolayga geli.', 'eggs', 'basket', 'woman', [('eggs', 'shelf'), ('sugar', 'basket'), ('eggs', 'bench')], 'Eggs in the basket.', "Les œufs dans le panier.")),
    (9, m(None, 'The cat sleeps under the chair. Which is right?', 'Le chat dort sous la chaise. Lequel est juste ?', 'Bisaddu kursiga hoostiisa ayay ku seexanaysaa',
          ['Bisaddu kursiga hoostiisa ayay ku seexanaysaa', 'Bisaddu miiska dusha ayay ku seexanaysaa', 'Bisaddu kolayga ayay ku seexanaysaa', 'Bisaddu suuqa ayay joogtaa'])),
    (13, put(None, 'Sonkorta kursiga hoostiisa dhig.', 'sugar', 'bench', 'woman', [('sugar', 'shelf'), ('sugar', 'basket'), ('soap', 'bench')], 'Sugar under the bench.', "Le sucre sous le banc.")),
    (17, m(None, 'Cabdi stands beside Hodan. Which word?', 'Cabdi est debout à côté de Hodan. Quel mot ?', 'Agteeda', ['Agteeda', 'Horteeda', 'Hoos', 'Gudaha'],
           ex='"Agtiisa" = beside him, "agteeda" = beside her.', exf="« Agtiisa » = à côté de lui, « agteeda » = à côté d'elle.")),
])

C5 = revision('so-k6c5-', [C1, C2, C3, C4])

C6 = day('so-k6c6-', [
    (1, m(None, 'Thursday cleaning! Hooyo: "Deyrka xaaq." Where do you sweep?', 'Ménage du jeudi ! Hooyo : « Deyrka xaaq. » Où balaies-tu ?', 'The yard', ['The yard', 'The road', 'The market', 'The school'],
          ['La cour', 'La route', 'Le marché', "L'école"])),
    (4, put(None, 'Rootiga miiska saar.', 'bread', 'shelf', 'woman', [('bread', 'basket'), ('eggs', 'shelf'), ('bread', 'bench')], 'Bread on the table.', "Le pain sur la table.")),
    (7, m(None, 'The goat came into the house! Where must it go?', 'La chèvre est entrée dans la maison ! Où doit-elle aller ?', 'Dibadda', ['Dibadda', 'Gudaha', 'Sariirta', 'Dheriga'])),
    (10, room(None, 'Fur albaabka, rida ha baxdo.', 'door', 'closed', 'on', 'Open the door to let the goat out ("ha baxdo" = let it go out).', "Ouvre la porte pour faire sortir la chèvre (« ha baxdo » = qu'elle sorte).")),
    (13, put(None, 'Saliidda kursiga hoostiisa dhig.', 'oil', 'bench', 'woman', [('oil', 'shelf'), ('oil', 'basket'), ('rice', 'bench')], 'Oil under the bench.', "L'huile sous le banc.")),
    (16, m(None, 'Clean house! Hooyo: "Si fiican baad u samaysay!" You answer:', 'Maison propre ! Hooyo : « Si fiican baad u samaysay ! » Tu réponds :', 'Mahadsanid, Hooyo', ['Mahadsanid, Hooyo', 'Si fiican baad u samaysay', 'Habeen wanaagsan', 'Waan dhergay'])),
], [C1, C2, C3, C4])

C7 = boss('so-k6c7-',
          m(None, 'The house test. Hooyo cannot find the salt. It is in the basket. Tell her.', "L'épreuve de la maison. Hooyo ne trouve pas le sel. Il est dans le panier. Dis-le-lui.",
            'Kolayga ayay ku jirtaa', ['Kolayga ayay ku jirtaa', 'Miiska dusha ayay saaran tahay', 'Kursiga hoostiisa ayay taal', 'Dibadda ayay joogtaa'],
            ex='"Cusbo" is a feminine word, so: "kolayga ayay ku jirtaa" = it (she) is in the basket.', exf="« Cusbo » est féminin, donc : « kolayga ayay ku jirtaa » = elle est dans le panier.",
            talk=talk('woman', 'Aaway cusbadii?', False)),
          m(None, 'Hooyo: "Guriga si fiican baad u taqaannaa!" What does she say?', 'Hooyo : « Guriga si fiican baad u taqaannaa ! » Que dit-elle ?', 'You know this house well!',
            ['You know this house well!', 'You are lost!', 'Go outside!', 'Feed the goat!'], ['Tu connais bien cette maison !', 'Tu es perdu !', 'Va dehors !', 'Nourris la chèvre !'],
            talk=talk('woman', 'Guriga si fiican baad u taqaannaa!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('so-k6c-1', 'Gudaha, dibadda: inside and outside', 'Gudaha, dibadda : dedans et dehors', C1),
      ('so-k6c-2', 'Kursi, miis: furniture', 'Kursi, miis : les meubles', C2),
      ('so-k6c-3', 'Ri, geel, bakayle: animals', 'Ri, geel, bakayle : les animaux', C3),
      ('so-k6c-4', 'Xaggee buu yaal? Where things are', 'Xaggee buu yaal ? Où sont les choses', C4),
      ('so-k6c-5', 'Revision: the house chest', 'Révision : le coffre de la maison', C5),
      ('so-k6c-6', 'Thursday cleaning', 'Le ménage du jeudi', C6),
      ('so-k6c-7', 'The house test', "L'épreuve de la maison", C7)]

if __name__ == '__main__':
    lk.write(START, END, 6, {1: S1, 2: S2, 3: S3})
