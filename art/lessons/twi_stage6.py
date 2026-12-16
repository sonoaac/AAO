"""Twi stage 6, Maame's kitchen (gyaade): 3 sections x 7 lessons (12/14, notes/twi-plan.md).
  1 Cooking (put things in the soup / the fire / on the table, hungry / thirsty / full, Akan food, meals)
  2 Daily routine (waking in Ama's room, chores, Wodidi?, bedtime)
  3 Around the house (inside / outside, the yard, furniture, animals, where things are)
Scenes: kitchen (put mode + counting plates), body (belly), Ama's room, the kiosk shelves (on / in / under).
Run AFTER twi_stage5.py:  python art/lessons/twi_stage6.py      Every line needs native review.
Akan food: fufuo + nkwan (light soup, palm-nut soup, groundnut soup), ampesi, kenkey, banku, kelewele, ɛtɔ, waakye."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


tk, t3, t4, t5 = load('tk', 'twi_kit.py'), load('t3', 'twi_stage3.py'), load('t4', 'twi_stage4.py'), load('t5', 'twi_stage5.py')
m, ty, talk, room, act, WHO = tk.m, tk.ty, tk.talk, tk.room, tk.act, tk.WHO
topic, day, revision, boss = tk.topic, tk.day, tk.revision, tk.boss
cook, count, put, body = t3.cook, t3.count, t4.put, t5.body
START, END = '  // >>> stage-6 (art/lessons/twi_stage6.py)', '  // <<< stage-6'

# labels must match KITCHEN_PLACES + the put actions in ActStage.tsx (same as zulu_stage6.py)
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


# ══ Section 1: cooking ═══════════════════════════════════════════════════════════════════════════════════════
A = 'tw-k6a1-'
A1 = topic(A, [
    ('Noa', 'Cook', 'Cuisiner', None, None),
    ('Gya mu', 'In the fire', 'Dans le feu', '"Gya" = fire, "mu" = in.', "« Gya » = feu, « mu » = dans."),
    ('Kyinkyim', 'Stir', 'Remuer', None, None),
    ('Kuku', 'Pot', 'Marmite', None, None),
    ('Gu mu', 'Pour in, put in', 'Verse dedans', None, None),
    ('Ɛpono no so', 'On the table', 'Sur la table', None, None),
], [
    (1, m(None, "Ama is in Maame's kitchen: \"Bra, yɛnnoa aduane!\" What does she say?", "Ama est dans la cuisine de Maame : « Bra, yɛnnoa aduane ! » Que dit-elle ?", "Come, let's cook!",
          ["Come, let's cook!", "Come, let's go to school!", "Come, let's dance!", "Come, let's sleep!"],
          ['Viens, cuisinons !', "Viens, allons à l'école !", 'Viens, dansons !', 'Viens, dormons !'],
          talk=talk('woman', 'Bra, yɛnnoa aduane!', True, 'Ɛyɛ!'))),
    (3, kput(None, 'Fa nnyina no to gya mu.', 'wood', 'fire', 'woman', [('wood', 'pot'), ('salt', 'fire'), ('plate', 'table')],
             '"To gya mu" = put in the fire.', "« To gya mu » = mets dans le feu.")),
    (6, kput(None, 'Gu nkyene no nkwan no mu.', 'salt', 'pot', 'woman', [('salt', 'fire'), ('pepper', 'pot'), ('salt', 'table')],
             '"Gu ... nkwan no mu" = pour into the soup.', "« Gu ... nkwan no mu » = verse dans la soupe.")),
    (9, kput(None, 'Gu mako no nkwan no mu.', 'pepper', 'pot', 'woman', [('pepper', 'fire'), ('salt', 'pot'), ('wood', 'fire')], 'Pepper into the soup.', "Le piment dans la soupe.")),
    (12, m(None, 'Maame says "Kyinkyim nkwan no." What do you do?', 'Maame dit « Kyinkyim nkwan no. » Que fais-tu ?', 'Stir the soup',
           ['Stir the soup', 'Drink the soup', 'Throw the soup', 'Sell the soup'], ['Remuer la soupe', 'Boire la soupe', 'Jeter la soupe', 'Vendre la soupe'])),
    (15, kput(None, 'To prɛte no ɛpono no so.', 'plate', 'table', 'woman', [('plate', 'fire'), ('salt', 'table'), ('pepper', 'table')], 'Plates on the table.', "Les assiettes sur la table.")),
    (18, plates(None, 'Yɛyɛ baasa. Fa prɛte mmiɛnsa bra.', 3, 'woman', 'Three people, three plates.', "Trois personnes, trois assiettes.")),
])

A = 'tw-k6a2-'
A2 = topic(A, [
    ('Ɛkɔm de me', 'I am hungry', "J'ai faim", None, None),
    ('Sukɔm de me', 'I am thirsty', "J'ai soif", '"Sukɔm" = water-hunger: thirst.', "« Sukɔm » = faim d'eau : la soif."),
    ('Mamee', 'I am full', "J'ai assez mangé", None, None),
    ('Mabrɛ', 'I am tired', 'Je suis fatigué', None, None),
    ('Di', 'Eat', 'Manger', None, None),
    ('Nom', 'Drink', 'Boire', None, None),
], [
    (1, m(None, 'Kwabena holds his belly: "Ɛkɔm de me!" What does he need?', 'Kwabena se tient le ventre : « Ɛkɔm de me ! » De quoi a-t-il besoin ?', 'Food',
          ['Food', 'Water', 'Sleep', 'Money'], ['De la nourriture', "De l'eau", 'Dormir', "De l'argent"], talk=talk('ugo', 'Ɛkɔm de me!', False))),
    (5, cook(None, 'Sukɔm de me. Fa nsuo bra.', 'water', 'ugo', ['wood', 'plate', 'sit'], '"Sukɔm de me" = I am thirsty.', "« Sukɔm de me » = j'ai soif.")),
    (9, body(None, 'Wo yafunu ayɛ ma? Kyerɛ me.', 'belly', 'woman', '"Ayɛ ma" = is full: show your belly.', "« Ayɛ ma » = est plein : montre ton ventre.")),
    (13, m(None, 'Maame offers more fufu. You are full. What do you say?', 'Maame propose encore du foufou. Tu as assez mangé. Que dis-tu ?', 'Daabi, mamee, medaase',
           ['Daabi, mamee, medaase', 'Aane, ɛkɔm de me', 'Sukɔm de me', 'Mabrɛ'])),
    (17, ty(None, 'Say you are hungry.', 'Dis que tu as faim.', 'Ɛkɔm de me')),
])

A = 'tw-k6a3-'
A3 = topic(A, [
    ('Fufuo', 'Fufu', 'Foufou', '"Fufuo" = cassava and plantain pounded in the waduro (mortar) with the woma (pestle).', "« Fufuo » = manioc et plantain pilés dans le waduro (mortier) avec le woma (pilon)."),
    ('Abɛnkwan', 'Palm-nut soup', 'Soupe de noix de palme', None, None),
    ('Nkatenkwan', 'Groundnut soup', "Soupe d'arachide", None, None),
    ('Ampesi', 'Boiled yam and plantain', 'Igname et plantain bouillis', None, None),
    ('Kenkey', 'Kenkey (fermented corn dough)', 'Kenkey (pâte de maïs fermentée)', None, None),
    ('Kelewele', 'Spicy fried plantain', 'Plantain frit épicé', None, None),
], [
    (1, m(None, 'Two people pound fufu together. What do they pound it in?', 'Deux personnes pilent le foufou ensemble. Dans quoi ?', 'A mortar (waduro)',
          ['A mortar (waduro)', 'A pot', 'A basket', 'A cup'], ['Un mortier (waduro)', 'Une marmite', 'Un panier', 'Une tasse'])),
    (5, m(None, 'Which soup is made from palm nuts?', 'Quelle soupe est faite de noix de palme ?', 'Abɛnkwan', ['Abɛnkwan', 'Nkatenkwan', 'Kelewele', 'Kenkey'])),
    (9, cook(None, 'Fa ampesi no bra.', 'food', 'woman', ['plate', 'wood', 'pepper'], '"Ampesi" = boiled yam and plantain: bring the food.', "« Ampesi » = igname et plantain bouillis : apporte le repas.")),
    (13, m(None, 'Ama fries plantain with ginger and pepper. What is it?', 'Ama fait frire du plantain avec gingembre et piment. Qu\'est-ce ?', 'Kelewele',
           ['Kelewele', 'Fufuo', 'Kenkey', 'Nkatenkwan'])),
    (17, m(None, '"Nkatenkwan" = soup of ...?', '« Nkatenkwan » = soupe de ... ?', 'Groundnuts', ['Groundnuts', 'Palm nuts', 'Fish', 'Pepper'],
           ['Arachides', 'Noix de palme', 'Poisson', 'Piment'])),
])

A = 'tw-k6a4-'
A4 = topic(A, [
    ('Anɔpa aduane', 'Breakfast', 'Petit-déjeuner', None, None),
    ('Awia aduane', 'Lunch', 'Déjeuner', None, None),
    ('Anwummere aduane', 'Dinner', 'Dîner', None, None),
    ('Hausa koko', 'Millet porridge', 'Bouillie de mil', '"Hausa koko" = spicy millet porridge, a morning favourite with koose.', "« Hausa koko » = bouillie de mil épicée, le matin avec du koose."),
    ('Yɛnni', "Let's eat", 'Mangeons', None, None),
    ('Mesrɛ wo, bra bɛdidi', 'Please come and eat', 'Viens manger, je te prie', None, None),
], [
    (1, m(None, 'Early morning, Ama drinks hausa koko. Which meal is it?', 'Tôt le matin, Ama boit du hausa koko. Quel repas ?', 'Anɔpa aduane',
          ['Anɔpa aduane', 'Awia aduane', 'Anwummere aduane', 'Awoda'])),
    (5, plates(None, 'Awia aduane! Yɛyɛ baanum.', 5, 'woman', 'Lunch is ready! Five plates.', "Le déjeuner est prêt ! Cinq assiettes.")),
    (9, m(None, 'Someone walks past while you eat. Akan custom: what do you say?', 'Quelqu\'un passe pendant que tu manges. La coutume akan : que dis-tu ?', 'Bra bɛdidi',
          ['Bra bɛdidi', 'Kɔ wo fie', 'Mamee', 'Nante yie'], ex='You always invite a passer-by to eat ("bra bɛdidi"); they usually answer "Medaase, mamee".',
          exf="On invite toujours un passant (« bra bɛdidi ») ; il répond « Medaase, mamee ».")),
    (13, cook(None, 'Anwummere aduane ahyɛ. Bra bɛdidi!', 'eat', 'woman', ['sit', 'stand', 'water'], 'Dinner is ready: take it and sit.', "Le dîner est prêt : prends et assieds-toi.")),
    (17, ty(None, "Say \"let's eat\".", 'Dis « mangeons ».', 'Yɛnni')),
])

A5 = revision('tw-k6a5-', [A1, A2, A3, A4])

A6 = day('tw-k6a6-', [
    (1, m(None, 'Sunday: the whole family comes. Maame: "Ɛnnɛ yɛnnoa fufuo ne abɛnkwan!" What will you cook?', 'Dimanche : toute la famille vient. Maame : « Ɛnnɛ yɛnnoa fufuo ne abɛnkwan ! » Que cuisinez-vous ?',
          'Fufu and palm-nut soup', ['Fufu and palm-nut soup', 'Kenkey and fish', 'Kelewele', 'Rice'], ['Foufou et soupe de noix de palme', 'Kenkey et poisson', 'Kelewele', 'Du riz'])),
    (4, kput(None, 'Fa nnyina to gya mu.', 'wood', 'fire', 'woman', [('wood', 'table'), ('pepper', 'fire'), ('plate', 'pot')], 'Wood on the fire.', "Du bois dans le feu.")),
    (7, kput(None, 'Gu mako no nkwan no mu.', 'pepper', 'pot', 'woman', [('pepper', 'table'), ('salt', 'fire'), ('wood', 'pot')], 'Pepper into the soup.', "Le piment dans la soupe.")),
    (10, plates(None, 'Yɛyɛ baasia. Fa prɛte nsia bra.', 6, 'woman', 'Six of us.', "Nous sommes six.")),
    (13, cook(None, 'Aduane no ahyɛ. Fa bra.', 'food', 'woman', ['plate', 'wood', 'pepper'], 'Bring the food.', "Apporte le repas.")),
    (16, m(None, 'After the meal Nana says "Mamee!" What does it mean?', 'Après le repas Nana dit « Mamee ! » Que veut-il dire ?', 'I am full',
           ['I am full', 'I am hungry', 'I am tired', 'I am sick'], ["J'ai assez mangé", "J'ai faim", 'Je suis fatigué', 'Je suis malade'])),
], [A1, A2, A3, A4])

A7 = boss('tw-k6a7-',
          kput(None, 'Sɔhwɛ! Gu nkyene no nkwan no mu.', 'salt', 'pot', 'woman', [('salt', 'table'), ('pepper', 'fire'), ('wood', 'pot')],
               "Maame's test: salt into the soup.", "L'épreuve de Maame : le sel dans la soupe."),
          m(None, 'Maame tastes: "Woyɛ aduannoafo!" What are you?', 'Maame goûte : « Woyɛ aduannoafo ! » Que es-tu ?', 'A cook',
            ['A cook', 'A trader', 'A drummer', 'A guest'], ['Un cuisinier', 'Un commerçant', 'Un tambourineur', 'Un invité'],
            ex='"Aduannoafo" = a cook: your title for this stage!', exf="« Aduannoafo » = un cuisinier : ton titre !", talk=talk('woman', 'Ayekoo! Woyɛ aduannoafo!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('tw-k6a-1', 'Yɛnnoa! Cooking with Maame', 'Yɛnnoa ! Cuisiner avec Maame', A1),
      ('tw-k6a-2', 'Ɛkɔm de me: hungry, thirsty, full', "Ɛkɔm de me : faim, soif, rassasié", A2),
      ('tw-k6a-3', 'Fufuo ne nkwan: Akan food', 'Fufuo ne nkwan : la cuisine akan', A3),
      ('tw-k6a-4', 'Anɔpa, awia, anwummere: meals', 'Anɔpa, awia, anwummere : les repas', A4),
      ('tw-k6a-5', 'Revision: the kitchen chest', 'Révision : le coffre de la cuisine', A5),
      ('tw-k6a-6', 'Sunday family dinner', 'Le dîner du dimanche', A6),
      ('tw-k6a-7', "Maame's cooking test", "L'épreuve de cuisine de Maame", A7)]

# ══ Section 2: daily routine ═════════════════════════════════════════════════════════════════════════════════
A = 'tw-k6b1-'
B1 = topic(A, [
    ('Sɔre', 'Wake up, get up', 'Réveille-toi, lève-toi', None, None),
    ('Ade akye', 'It is morning (day has broken)', 'Le jour est levé', None, None),
    ('Kanea', 'Lamp, light', 'Lampe, lumière', None, None),
    ('Dum kanea no', 'Turn off the light', 'Éteins la lumière', None, None),
    ('Bue ɔpon no', 'Open the door', 'Ouvre la porte', None, None),
    ('Ɔpon', 'Door', 'Porte', None, None),
], [
    (1, m(None, 'Maame knocks: "Ama, sɔre! Ade akye!" What does she want?', 'Maame frappe : « Ama, sɔre ! Ade akye ! » Que veut-elle ?', 'Ama to wake up',
          ['Ama to wake up', 'Ama to sleep', 'Ama to cook', 'Ama to leave'], ['Qu\'Ama se réveille', "Qu'Ama dorme", "Qu'Ama cuisine", "Qu'Ama parte"])),
    (4, room(None, 'Ade akye. Dum kanea no.', 'lamp', 'closed', 'on', 'It is morning: put out the lamp.', "Le jour s'est levé : éteins la lampe.")),
    (8, room(None, 'Bue ɔpon no, mepa wo kyɛw.', 'door', 'closed', 'off', 'Open the door for the morning air.', "Ouvre la porte pour l'air du matin.")),
    (12, m(None, 'Ama answers Maame in the morning. Which greeting?', 'Ama répond à Maame le matin. Quelle salutation ?', 'Maakye, Maame', ['Maakye, Maame', 'Da yie, Maame', 'Maadwo, Maame', 'Nante yie, Maame'])),
    (16, ty(None, 'Say "wake up".', 'Dis « réveille-toi ».', 'Sɔre')),
])

A = 'tw-k6b2-'
B2 = topic(A, [
    ('Guare', 'Bathe', 'Se laver', None, None),
    ('Twitwi wo se', 'Brush your teeth', 'Brosse-toi les dents', None, None),
    ('Pra', 'Sweep', 'Balayer', None, None),
    ('Hyɛ', 'Put on, wear', 'Mettre (un vêtement)', None, None),
    ('Saa nsuo', 'Fetch water', "Puiser de l'eau", None, None),
    ('Adwuma', 'Work, chore', 'Travail, corvée', None, None),
], [
    (1, m(None, 'First thing in the morning, Kwabena sweeps the yard. What is he doing?', 'Tôt le matin, Kwabena balaie la cour. Que fait-il ?', 'Ɔpra', ['Ɔpra', 'Ɔguare', 'Ɔdi', 'Ɔda'],
          ex='"Ɔpra" = he sweeps. Children sweep the compound before school.', exf="« Ɔpra » = il balaie. Les enfants balaient la cour avant l'école.")),
    (5, m(None, 'Maame: "Kɔ guare!" What should you do?', 'Maame : « Kɔ guare ! » Que dois-tu faire ?', 'Go and bathe', ['Go and bathe', 'Go to sleep', 'Go to school', 'Go and eat'],
          ['Aller te laver', 'Aller dormir', "Aller à l'école", 'Aller manger'])),
    (9, cook(None, 'Kɔsaa nsuo bra.', 'water', 'woman', ['wood', 'plate', 'sit'], '"Saa nsuo" = fetch water: bring the water.', "« Saa nsuo » = puiser de l'eau : apporte l'eau.")),
    (13, body(None, 'Twitwi wo se. Kyerɛ me w\'ano.', 'mouth', 'woman', 'Brushed? Show your mouth.', "Brossé ? Montre ta bouche.")),
    (17, m(None, 'Before school you put on your uniform. Which word?', "Avant l'école tu mets ton uniforme. Quel mot ?", 'Hyɛ', ['Hyɛ', 'Pra', 'Guare', 'Di'])),
])

A = 'tw-k6b3-'
B3 = topic(A, [
    ('Wodidi?', 'Have you eaten?', 'As-tu mangé ?', '"Wodidi?" = have you eaten? An everyday sign of care.', "« Wodidi ? » = as-tu mangé ? Un signe d'attention."),
    ('Madidi', 'I have eaten', "J'ai mangé", None, None),
    ('Mennidii', 'I have not eaten', "Je n'ai pas mangé", None, None),
    ('Mesi fie', 'I am back home', 'Je suis rentré', None, None),
    ('Mepɛ sɛ meda', 'I want to sleep', 'Je veux dormir', None, None),
    ('Da', 'Sleep, lie down', 'Dormir, se coucher', None, None),
], [
    (1, m(None, 'Kwabena comes home from school. Maame asks "Wodidi?" What does she want to know?', "Kwabena rentre de l'école. Maame demande « Wodidi ? » Que veut-elle savoir ?", 'If he has eaten',
          ['If he has eaten', 'If he has slept', 'If he has money', 'If he is sick'], ["S'il a mangé", "S'il a dormi", "S'il a de l'argent", "S'il est malade"],
          talk=talk('woman', 'Wodidi?', False, 'Daabi, mennidii!'))),
    (5, m(None, 'You ate at school. What do you answer?', "Tu as mangé à l'école. Que réponds-tu ?", 'Aane, madidi', ['Aane, madidi', 'Daabi, mennidii', 'Mabrɛ', 'Mesi fie'])),
    (9, cook(None, 'Wonnidii? Bra bɛdidi!', 'eat', 'woman', ['sit', 'stand', 'water'], 'Not eaten yet? Come and eat!', "Pas encore mangé ? Viens manger !")),
    (13, m(None, 'Ama yawns: "Mabrɛ, mepɛ sɛ meda." What does she want?', 'Ama bâille : « Mabrɛ, mepɛ sɛ meda. » Que veut-elle ?', 'To sleep',
           ['To sleep', 'To eat', 'To dance', 'To shop'], ['Dormir', 'Manger', 'Danser', 'Faire des courses'])),
    (17, ty(None, 'Say you have eaten.', 'Dis que tu as mangé.', 'Madidi')),
])

A = 'tw-k6b4-'
B4 = topic(A, [
    ('Da yie', 'Sleep well', 'Dors bien', None, None),
    ('Sɔ kanea no', 'Turn on the light', 'Allume la lumière', None, None),
    ('To ɔpon no mu', 'Close the door', 'Ferme la porte', None, None),
    ('Anadwo', 'Night', 'Nuit', None, None),
    ('Ɔkyena bio', 'Until tomorrow', "À demain", None, None),
    ('Daeɛ', 'Dream', 'Rêve', None, None),
], [
    (1, room(None, 'Anadwo aduru. Sɔ kanea no.', 'lamp', 'open', 'off', 'Night has come: light the lamp.', "La nuit est venue : allume la lampe.")),
    (5, room(None, 'To ɔpon no mu.', 'door', 'open', 'on', 'Close the door for the night.', "Ferme la porte pour la nuit.")),
    (9, m(None, 'Maame goes to bed. What do you say?', 'Maame va se coucher. Que dis-tu ?', 'Da yie, Maame', ['Da yie, Maame', 'Maakye, Maame', 'Nante yie, Maame', 'Ayekoo, Maame'],
          talk=talk('woman', 'Me rekɔ da.', False, 'Da yie!'))),
    (13, room(None, 'Dum kanea no, na da.', 'lamp', 'closed', 'on', 'Lamp off and sleep.', "Éteins la lampe et dors.")),
    (17, m(None, '"Ɔkyena bio!" means ...?', '« Ɔkyena bio ! » veut dire ... ?', 'Until tomorrow', ['Until tomorrow', 'Good morning', 'Welcome', 'Well done'],
           ['À demain', 'Bonjour', 'Bienvenue', 'Bravo'])),
])

B5 = revision('tw-k6b5-', [B1, B2, B3, B4])

B6 = day('tw-k6b6-', [
    (1, room(None, 'Ama, sɔre! Dum kanea no.', 'lamp', 'closed', 'on', 'Morning: lamp off.', "Le matin : éteins la lampe.")),
    (4, room(None, 'Bue ɔpon no.', 'door', 'closed', 'off', 'Open the door.', "Ouvre la porte.")),
    (7, cook(None, 'Kɔsaa nsuo bra.', 'water', 'woman', ['wood', 'plate', 'sit'], 'Fetch water.', "Va chercher de l'eau.")),
    (10, m(None, 'After school: "Wodidi?" You have not eaten. You say:', "Après l'école : « Wodidi ? » Tu n'as pas mangé. Tu dis :", 'Daabi, mennidii', ['Daabi, mennidii', 'Aane, madidi', 'Mamee', 'Da yie'])),
    (13, cook(None, 'Bra bɛdidi!', 'eat', 'woman', ['sit', 'stand', 'water'], 'Come and eat.', "Viens manger.")),
    (16, room(None, 'Anadwo. To ɔpon no mu.', 'door', 'open', 'on', 'Night: close the door.', "La nuit : ferme la porte.")),
], [B1, B2, B3, B4])

B7 = boss('tw-k6b7-',
          m(None, 'The routine test. Put the day in order: wake up, bathe, eat, sleep.', "L'épreuve de la routine. Mets la journée dans l'ordre : réveil, toilette, repas, sommeil.",
            'Sɔre, guare, di, da', ['Sɔre, guare, di, da', 'Da, di, guare, sɔre', 'Di, da, sɔre, guare', 'Guare, da, sɔre, di'], talk=talk('woman', 'Kyerɛ me wo da mu nneɛma.', False)),
          m(None, 'Maame: "Wotete wo ho yie!" What does she say?', 'Maame : « Wotete wo ho yie ! » Que dit-elle ?', 'You look after yourself well!',
            ['You look after yourself well!', 'You are dirty!', 'You are late!', 'Go to sleep!'], ['Tu prends bien soin de toi !', 'Tu es sale !', 'Tu es en retard !', 'Va dormir !'],
            talk=talk('woman', 'Wotete wo ho yie!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('tw-k6b-1', 'Sɔre! Ade akye: waking up', 'Sɔre ! Ade akye : le réveil', B1),
      ('tw-k6b-2', 'Guare, pra: morning chores', 'Guare, pra : les corvées du matin', B2),
      ('tw-k6b-3', 'Wodidi? After school', "Wodidi ? Après l'école", B3),
      ('tw-k6b-4', 'Da yie: bedtime', 'Da yie : le coucher', B4),
      ('tw-k6b-5', 'Revision: the routine chest', 'Révision : le coffre de la routine', B5),
      ('tw-k6b-6', "A day in Ama's house", "Une journée chez Ama", B6),
      ('tw-k6b-7', 'The routine test', "L'épreuve de la routine", B7)]

# ══ Section 3: around the house ═════════════════════════════════════════════════════════════════════════════
A = 'tw-k6c1-'
C1 = topic(A, [
    ('Fie', 'House, home', 'Maison', None, None),
    ('Dan mu', 'Inside the room', 'Dans la pièce', None, None),
    ('Abɔnten', 'Outside', 'Dehors', None, None),
    ('Adiwo', 'Yard, compound', 'Cour', '"Adiwo" = the open yard in the middle of an Akan compound house.', "« Adiwo » = la cour au milieu d'une maison akan."),
    ('Ɛdan', 'Room, building', 'Pièce, bâtiment', None, None),
    ('Mpa', 'Bed', 'Lit', None, None),
], [
    (1, m(None, 'An Akan compound house has rooms around an open middle. What is the middle called?', 'Une maison akan a des pièces autour d\'un espace ouvert. Comment s\'appelle-t-il ?', 'Adiwo',
          ['Adiwo', 'Mpa', 'Ɔpon', 'Kanea'])),
    (5, m(None, 'It is raining. Maame: "Bra dan mu!" Where should you go?', 'Il pleut. Maame : « Bra dan mu ! » Où dois-tu aller ?', 'Inside', ['Inside', 'Outside', 'To the market', 'To school'],
          ['Dedans', 'Dehors', 'Au marché', "À l'école"])),
    (9, m(None, 'The children play ... (outside)', 'Les enfants jouent ... (dehors)', 'Abɔnten', ['Abɔnten', 'Dan mu', 'Mpa so', 'Kuku mu'])),
    (13, room(None, 'Kɔ abɔnten kɔ di agorɔ. Bue ɔpon no.', 'door', 'closed', 'on', '"Di agorɔ" = play: open the door and go out.', "« Di agorɔ » = jouer : ouvre la porte et sors.")),
    (17, m(None, 'Where do you sleep?', 'Où dors-tu ?', 'Mpa so', ['Mpa so', 'Kuku mu', 'Gua so', 'Gya mu'], ex='"Mpa so" = on the bed.', exf="« Mpa so » = sur le lit.")),
])

A = 'tw-k6c2-'
C2 = topic(A, [
    ('Akonnwa', 'Chair, stool', 'Chaise, tabouret', '"Akonnwa" = stool; the Golden Stool (Sika Dwa) holds the soul of the Asante nation.',
     "« Akonnwa » = tabouret ; le Tabouret d'or (Sika Dwa) porte l'âme de la nation ashanti."),
    ('Ɛpono', 'Table', 'Table', None, None),
    ('Kɛntɛn', 'Basket', 'Panier', None, None),
    ('Mfɛnsere', 'Window', 'Fenêtre', None, None),
    ('Kyɛnsee', 'Bowl, dish', 'Bol, plat', None, None),
    ('Sika Dwa', 'The Golden Stool', "Le Tabouret d'or", None, None),
], [
    (2, m(None, 'Which stool is sacred to the Asante and must never touch the ground?', 'Quel tabouret est sacré pour les Ashanti et ne doit jamais toucher le sol ?', 'Sika Dwa',
          ['Sika Dwa', 'Akonnwa', 'Ɛpono', 'Kɛntɛn'])),
    (6, put(None, 'To samina no ɛpono no so.', 'soap', 'shelf', 'woman', [('soap', 'basket'), ('bread', 'shelf'), ('soap', 'bench')], 'Soap on the table.', "Le savon sur la table.")),
    (10, put(None, 'To paanoo no kɛntɛn no mu.', 'bread', 'basket', 'woman', [('bread', 'shelf'), ('eggs', 'basket'), ('bread', 'bench')], 'Bread in the basket.', "Le pain dans le panier.")),
    (14, m(None, 'Ama looks out to see the rain. What does she open?', 'Ama regarde dehors la pluie. Qu\'ouvre-t-elle ?', 'Mfɛnsere', ['Mfɛnsere', 'Kuku', 'Mpa', 'Akonnwa'])),
    (18, put(None, 'To ngo no akonnwa no ase.', 'oil', 'bench', 'elder', [('oil', 'shelf'), ('oil', 'basket'), ('rice', 'bench')], 'Oil under the bench.', "L'huile sous le banc.")),
])

A = 'tw-k6c3-'
C3 = topic(A, [
    ('Abirekyie', 'Goat', 'Chèvre', None, None),
    ('Akokɔ', 'Chicken', 'Poule', None, None),
    ('Kraman', 'Dog', 'Chien', None, None),
    ('Agyinamoa', 'Cat', 'Chat', None, None),
    ('Ananse', 'Spider', 'Araignée', '"Ananse" = spider, and Kwaku Ananse, the clever hero of Akan stories.', "« Ananse » = araignée, et Kwaku Ananse, le héros rusé des contes akan."),
    ('Nantwie', 'Cow', 'Vache', None, None),
], [
    (1, m(None, 'Which animal says "baa" in the yard?', 'Quel animal fait « bêê » dans la cour ?', 'Abirekyie', ['Abirekyie', 'Akokɔ', 'Kraman', 'Agyinamoa'])),
    (5, m(None, 'The akokɔ wakes everyone at dawn. What is it?', "L'akokɔ réveille tout le monde à l'aube. Qu'est-ce que c'est ?", 'Chicken', ['Chicken', 'Goat', 'Cat', 'Cow'],
          ['Poule', 'Chèvre', 'Chat', 'Vache'])),
    (9, m(None, 'Which animal is the hero of Akan folk tales?', 'Quel animal est le héros des contes akan ?', 'Ananse', ['Ananse', 'Kraman', 'Nantwie', 'Abirekyie'])),
    (13, m(None, 'The kraman guards the house. What is it?', 'Le kraman garde la maison. Qu\'est-ce que c\'est ?', 'Dog', ['Dog', 'Cat', 'Spider', 'Goat'],
           ['Chien', 'Chat', 'Araignée', 'Chèvre'])),
    (17, ty(None, 'Type "cat" in Twi.', 'Écris « chat » en twi.', 'Agyinamoa')),
])

A = 'tw-k6c4-'
C4 = topic(A, [
    ('Ɛwɔ he?', 'Where is it?', 'Où est-ce ?', None, None),
    ('Ɛwɔ ɛpono no so', 'It is on the table', "C'est sur la table", None, None),
    ('Ɛwɔ kɛntɛn no mu', 'It is in the basket', "C'est dans le panier", None, None),
    ('Ɛwɔ akonnwa no ase', 'It is under the stool', "C'est sous le tabouret", None, None),
    ('Nkyɛn', 'Beside', 'À côté', None, None),
    ('Anim', 'In front', 'Devant', None, None),
], [
    (1, m(None, 'Maame: "Me kɛntɛn wɔ he?" It is on the table. What do you say?', 'Maame : « Me kɛntɛn wɔ he ? » Il est sur la table. Que dis-tu ?', 'Ɛwɔ ɛpono no so',
          ['Ɛwɔ ɛpono no so', 'Ɛwɔ kɛntɛn no mu', 'Ɛwɔ akonnwa no ase', 'Ɛwɔ akyiri'], talk=talk('woman', 'Me kɛntɛn wɔ he?', False))),
    (5, put(None, 'To nkesua no kɛntɛn no mu.', 'eggs', 'basket', 'woman', [('eggs', 'shelf'), ('sugar', 'basket'), ('eggs', 'bench')], 'Eggs in the basket.', "Les œufs dans le panier.")),
    (9, m(None, 'The cat sleeps under the stool. Which is right?', 'Le chat dort sous le tabouret. Lequel est juste ?', 'Agyinamoa no da akonnwa no ase',
          ['Agyinamoa no da akonnwa no ase', 'Agyinamoa no da ɛpono no so', 'Agyinamoa no da kɛntɛn no mu', 'Agyinamoa no wɔ gua'])),
    (13, put(None, 'To asikyire no akonnwa no ase.', 'sugar', 'bench', 'woman', [('sugar', 'shelf'), ('sugar', 'basket'), ('soap', 'bench')], 'Sugar under the bench.', "Le sucre sous le banc.")),
    (17, m(None, 'Kwabena stands beside Ama. Which word?', 'Kwabena est debout à côté d\'Ama. Quel mot ?', 'Nkyɛn', ['Nkyɛn', 'Anim', 'Ase', 'Mu'])),
])

C5 = revision('tw-k6c5-', [C1, C2, C3, C4])

C6 = day('tw-k6c6-', [
    (1, m(None, 'Saturday cleaning! Maame: "Pra adiwo no." Where do you sweep?', 'Ménage du samedi ! Maame : « Pra adiwo no. » Où balaies-tu ?', 'The yard', ['The yard', 'The road', 'The market', 'The school'],
          ['La cour', 'La route', 'Le marché', "L'école"])),
    (4, put(None, 'To paanoo no ɛpono no so.', 'bread', 'shelf', 'woman', [('bread', 'basket'), ('eggs', 'shelf'), ('bread', 'bench')], 'Bread on the table.', "Le pain sur la table.")),
    (7, m(None, 'The goat came into the room! Where must it go?', 'La chèvre est entrée dans la pièce ! Où doit-elle aller ?', 'Abɔnten', ['Abɔnten', 'Dan mu', 'Mpa so', 'Kuku mu'])),
    (10, room(None, 'Bue ɔpon no ma abirekyie no mfi.', 'door', 'closed', 'on', 'Open the door to let the goat out.', "Ouvre la porte pour faire sortir la chèvre.")),
    (13, put(None, 'To ngo no akonnwa no ase.', 'oil', 'bench', 'woman', [('oil', 'shelf'), ('oil', 'basket'), ('rice', 'bench')], 'Oil under the bench.', "L'huile sous le banc.")),
    (16, m(None, 'Clean house! Maame: "Ayekoo!" You answer:', 'Maison propre ! Maame : « Ayekoo ! » Tu réponds :', 'Yaa yɛ', ['Yaa yɛ', 'Ayekoo', 'Da yie', 'Mamee'])),
], [C1, C2, C3, C4])

C7 = boss('tw-k6c7-',
          m(None, 'The house test. Maame cannot find the salt. It is in the basket. Tell her.', "L'épreuve de la maison. Maame ne trouve pas le sel. Il est dans le panier. Dis-le-lui.",
            'Ɛwɔ kɛntɛn no mu', ['Ɛwɔ kɛntɛn no mu', 'Ɛwɔ ɛpono no so', 'Ɛwɔ akonnwa no ase', 'Ɛwɔ abɔnten'], talk=talk('woman', 'Nkyene no wɔ he?', False)),
          m(None, 'Maame: "Wonim fie yi mu yie!" What does she say?', 'Maame : « Wonim fie yi mu yie ! » Que dit-elle ?', 'You know this house well!',
            ['You know this house well!', 'You are lost!', 'Go outside!', 'Feed the goat!'], ['Tu connais bien cette maison !', 'Tu es perdu !', 'Va dehors !', 'Nourris la chèvre !'],
            talk=talk('woman', 'Wonim fie yi mu yie!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('tw-k6c-1', 'Dan mu, abɔnten: inside and outside', 'Dan mu, abɔnten : dedans et dehors', C1),
      ('tw-k6c-2', 'Akonnwa, ɛpono: furniture', 'Akonnwa, ɛpono : les meubles', C2),
      ('tw-k6c-3', 'Abirekyie, akokɔ, ananse: animals', 'Abirekyie, akokɔ, ananse : les animaux', C3),
      ('tw-k6c-4', 'Ɛwɔ he? Where things are', 'Ɛwɔ he ? Où sont les choses', C4),
      ('tw-k6c-5', 'Revision: the house chest', 'Révision : le coffre de la maison', C5),
      ('tw-k6c-6', 'Saturday cleaning', 'Le ménage du samedi', C6),
      ('tw-k6c-7', 'The house test', "L'épreuve de la maison", C7)]

if __name__ == '__main__':
    tk.write(START, END, 6, {1: S1, 2: S2, 3: S3})
