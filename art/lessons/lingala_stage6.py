"""Lingala stage 6, Kuku ya Mama (Mama's kitchen): 3 sections x 7 lessons (12/14, notes/lingala-plan.md).
Mirrors IGBO stage 6 lesson for lesson:
  1 Cooking (put things in the sauce / the fire / on the table, hungry / thirsty / full, Congolese food, meals)
  2 Daily routine (waking in Esengo's room, chores, Olei?, bedtime)
  3 Around the house (inside / outside, the lopango, furniture, animals, where things are)
Scenes: kitchen (put mode + counting plates), body (belly, mouth), Esengo's room, the shop shelves (on / in / under).
Run AFTER lingala_stage5.py:  python art/lessons/lingala_stage6.py      Every line needs native review.
Congolese food: fufu + sosi, pondu (pounded cassava leaves), madesu (beans), makemba, mbisi (fish), kwanga, nsoso na mwambe."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


lk, l3, l4, l5 = load('lk', 'lingala_kit.py'), load('l3', 'lingala_stage3.py'), load('l4', 'lingala_stage4.py'), load('l5', 'lingala_stage5.py')
m, ty, talk, room, act, WHO = lk.m, lk.ty, lk.talk, lk.room, lk.act, lk.WHO
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
cook, count, put, body = l3.cook, l3.count, l4.put, l5.body
START, END = '  // >>> stage-6 (art/lessons/lingala_stage6.py)', '  // <<< stage-6'

# labels must match KITCHEN_PLACES + the put actions in ActStage.tsx (same as twi_stage6.py)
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
A = 'ln-k6a1-'
A1 = topic(A, [
    ('Kolamba', 'To cook', 'Cuisiner', None, None),
    ('Na moto', 'In the fire', 'Dans le feu', '"Moto" = fire, "na" = in, on.', "« Moto » = feu, « na » = dans, sur."),
    ('Ningisa', 'Stir', 'Remue', None, None),
    ('Nzungu', 'Pot', 'Marmite', None, None),
    ('Sopa', 'Pour', 'Verse', None, None),
    ('Likolo ya mesa', 'On the table', 'Sur la table', None, None),
], [
    (1, m(None, "Esengo is in Mama's kitchen: \"Yaka, tolamba bilei!\" What does she say?", "Esengo est dans la cuisine de Maman : « Yaka, tolamba bilei ! » Que dit-elle ?", "Come, let's cook!",
          ["Come, let's cook!", "Come, let's go to school!", "Come, let's dance!", "Come, let's sleep!"],
          ['Viens, cuisinons !', "Viens, allons à l'école !", 'Viens, dansons !', 'Viens, dormons !'],
          talk=talk('woman', 'Yaka, tolamba bilei!', True, 'Malamu!'))),
    (3, kput(None, 'Tia nkoni na moto.', 'wood', 'fire', 'woman', [('wood', 'pot'), ('salt', 'fire'), ('plate', 'table')],
             '"Tia ... na moto" = put in the fire.', "« Tia ... na moto » = mets dans le feu.")),
    (6, kput(None, 'Sopa mungwa na kati ya sosi.', 'salt', 'pot', 'woman', [('salt', 'fire'), ('pepper', 'pot'), ('salt', 'table')],
             '"Sopa ... na kati ya sosi" = pour into the sauce.', "« Sopa ... na kati ya sosi » = verse dans la sauce.")),
    (9, kput(None, 'Tia pilipili na kati ya sosi.', 'pepper', 'pot', 'woman', [('pepper', 'fire'), ('salt', 'pot'), ('wood', 'fire')], 'Pepper into the sauce.', "Le piment dans la sauce.")),
    (12, m(None, 'Mama says "Ningisa sosi." What do you do?', 'Maman dit « Ningisa sosi. » Que fais-tu ?', 'Stir the sauce',
           ['Stir the sauce', 'Drink the sauce', 'Throw the sauce', 'Sell the sauce'], ['Remuer la sauce', 'Boire la sauce', 'Jeter la sauce', 'Vendre la sauce'])),
    (15, kput(None, 'Tia sani likolo ya mesa.', 'plate', 'table', 'woman', [('plate', 'fire'), ('salt', 'table'), ('pepper', 'table')], 'Plates on the table.', "Les assiettes sur la table.")),
    (18, plates(None, 'Tozali bato misato. Memela sani misato.', 3, 'woman', 'Three people, three plates.', "Trois personnes, trois assiettes.")),
])

A = 'ln-k6a2-'
A2 = topic(A, [
    ('Nazali na nzala', 'I am hungry', "J'ai faim", None, None),
    ('Nazali na posa ya mai', 'I am thirsty', "J'ai soif", '"Posa ya mai" = a longing for water: thirst.', "« Posa ya mai » = l'envie d'eau : la soif."),
    ('Natondi', 'I am full', "J'ai assez mangé", '"Natondi" = I am filled up.', "« Natondi » = je suis rempli."),
    ('Nalembi', 'I am tired', 'Je suis fatigué', None, None),
    ('Kolia', 'To eat', 'Manger', None, None),
    ('Komela', 'To drink', 'Boire', None, None),
], [
    (1, m(None, 'Kiese holds his belly: "Nazali na nzala!" What does he need?', 'Kiese se tient le ventre : « Nazali na nzala ! » De quoi a-t-il besoin ?', 'Food',
          ['Food', 'Water', 'Sleep', 'Money'], ['De la nourriture', "De l'eau", 'Dormir', "De l'argent"], talk=talk('ugo', 'Nazali na nzala!', False))),
    (5, cook(None, 'Nazali na posa ya mai. Memela ngai mai.', 'water', 'ugo', ['wood', 'plate', 'sit'], '"Nazali na posa ya mai" = I am thirsty.', "« Nazali na posa ya mai » = j'ai soif.")),
    (9, body(None, 'Libumu na yo etondi? Lakisa ngai.', 'belly', 'woman', '"Etondi" = it is full: show your belly.', "« Etondi » = il est plein : montre ton ventre.")),
    (13, m(None, 'Mama offers more fufu. You are full. What do you say?', 'Maman propose encore du foufou. Tu as assez mangé. Que dis-tu ?', 'Te, natondi, matondi',
           ['Te, natondi, matondi', 'Iyo, nazali na nzala', 'Nazali na posa ya mai', 'Nalembi'])),
    (17, ty(None, 'Say you are hungry.', 'Dis que tu as faim.', 'Nazali na nzala')),
])

A = 'ln-k6a3-'
A3 = topic(A, [
    ('Pondu', 'Cassava leaves', 'Feuilles de manioc', '"Pondu" = cassava leaves, pounded in the mortar (eboko) and cooked with palm oil and fish.',
     "« Pondu » = feuilles de manioc, pilées dans le mortier (eboko) et cuites avec huile de palme et poisson."),
    ('Madesu', 'Beans', 'Haricots', None, None),
    ('Kwanga', 'Cassava bread', 'Chikwangue', '"Kwanga" = fermented cassava dough wrapped and steamed in leaves.', "« Kwanga » = pâte de manioc fermentée, cuite à la vapeur dans des feuilles."),
    ('Mbisi', 'Fish', 'Poisson', None, None),
    ('Nsoso na mwambe', 'Chicken in palm-nut sauce', 'Poulet à la moambe', '"Mwambe" (moambe) = the palm-nut sauce: chicken moambe is the national dish.',
     "« Mwambe » (moambe) = la sauce de noix de palme : le poulet moambe est le plat national."),
    ('Eboko', 'Mortar', 'Mortier', None, None),
], [
    (1, m(None, 'Mama pounds cassava leaves in a mortar. Which dish is she making?', 'Maman pile des feuilles de manioc dans un mortier. Quel plat prépare-t-elle ?', 'Pondu',
          ['Pondu', 'Madesu', 'Kwanga', 'Mbisi'])),
    (5, m(None, 'Which sauce is made from palm nuts?', 'Quelle sauce est faite de noix de palme ?', 'Mwambe', ['Mwambe', 'Madesu', 'Pondu', 'Kwanga'])),
    (9, cook(None, 'Memela madesu.', 'food', 'woman', ['plate', 'wood', 'pepper'], '"Madesu" = beans: bring the food.', "« Madesu » = haricots : apporte le repas.")),
    (13, m(None, 'A long cassava bread steamed in leaves. What is it?', 'Un long pain de manioc cuit dans des feuilles. Qu\'est-ce que c\'est ?', 'Kwanga',
           ['Kwanga', 'Pondu', 'Fufu', 'Madesu'])),
    (17, m(None, '"Mbisi" is ...?', '« Mbisi » est ... ?', 'Fish', ['Fish', 'Beans', 'Chicken', 'Pepper'], ['Du poisson', 'Des haricots', 'Du poulet', 'Du piment'])),
])

A = 'ln-k6a4-'
A4 = topic(A, [
    ('Bilei ya ntongo', 'Breakfast', 'Petit-déjeuner', None, None),
    ('Bilei ya moi', 'Lunch', 'Déjeuner', None, None),
    ('Bilei ya mpokwa', 'Dinner', 'Dîner', None, None),
    ('Mampa na ti', 'Bread and tea', 'Pain et thé', '"Mampa na ti" = bread and sweet tea: a Kinshasa breakfast.', "« Mampa na ti » = pain et thé sucré : un petit-déjeuner à Kinshasa."),
    ('Tolia', "Let's eat", 'Mangeons', None, None),
    ('Yaka tolia', 'Come, let us eat', 'Viens manger avec nous', None, None),
], [
    (1, m(None, 'Early morning, Esengo has bread and tea. Which meal is it?', 'Tôt le matin, Esengo prend du pain et du thé. Quel repas ?', 'Bilei ya ntongo',
          ['Bilei ya ntongo', 'Bilei ya moi', 'Bilei ya mpokwa', 'Mbotama'])),
    (5, plates(None, 'Bilei ya moi! Tozali bato mitano.', 5, 'woman', 'Lunch is ready! Five plates.', "Le déjeuner est prêt ! Cinq assiettes.")),
    (9, m(None, 'Someone walks past while you eat. Congolese custom: what do you say?', "Quelqu'un passe pendant que tu manges. La coutume congolaise : que dis-tu ?", 'Yaka tolia',
          ['Yaka tolia', 'Kende na ndako', 'Natondi', 'Mobembo malamu'], ex='You invite a passer-by to eat ("yaka tolia"); they often answer "Matondi, natondi".',
          exf="On invite un passant (« yaka tolia ») ; il répond souvent « Matondi, natondi ».")),
    (13, cook(None, 'Bilei ya mpokwa ebeli. Yaka kolia!', 'eat', 'woman', ['sit', 'stand', 'water'], 'Dinner is ready: take it and sit.', "Le dîner est prêt : prends et assieds-toi.")),
    (17, ty(None, "Say \"let's eat\".", 'Dis « mangeons ».', 'Tolia')),
])

A5 = revision('ln-k6a5-', [A1, A2, A3, A4])

A6 = day('ln-k6a6-', [
    (1, m(None, 'Sunday: the whole family comes. Mama: "Lelo tokolamba fufu na pondu!" What will you cook?', 'Dimanche : toute la famille vient. Maman : « Lelo tokolamba fufu na pondu ! » Que cuisinez-vous ?',
          'Fufu and cassava leaves', ['Fufu and cassava leaves', 'Bread and tea', 'Beans only', 'Rice'], ['Foufou et pondu', 'Pain et thé', 'Seulement des haricots', 'Du riz'])),
    (4, kput(None, 'Tia nkoni na moto.', 'wood', 'fire', 'woman', [('wood', 'table'), ('pepper', 'fire'), ('plate', 'pot')], 'Wood on the fire.', "Du bois dans le feu.")),
    (7, kput(None, 'Tia pilipili na kati ya sosi.', 'pepper', 'pot', 'woman', [('pepper', 'table'), ('salt', 'fire'), ('wood', 'pot')], 'Pepper into the sauce.', "Le piment dans la sauce.")),
    (10, plates(None, 'Tozali bato motoba. Memela sani motoba.', 6, 'woman', 'Six of us.', "Nous sommes six.")),
    (13, cook(None, 'Bilei ebeli. Memela yango.', 'food', 'woman', ['plate', 'wood', 'pepper'], 'Bring the food.', "Apporte le repas.")),
    (16, m(None, 'After the meal Koko says "Natondi!" What does it mean?', 'Après le repas Koko dit « Natondi ! » Que veut-il dire ?', 'I am full',
           ['I am full', 'I am hungry', 'I am tired', 'I am sick'], ["J'ai assez mangé", "J'ai faim", 'Je suis fatigué', 'Je suis malade'])),
], [A1, A2, A3, A4])

A7 = boss('ln-k6a7-',
          kput(None, 'Komeka! Sopa mungwa na kati ya sosi.', 'salt', 'pot', 'woman', [('salt', 'table'), ('pepper', 'fire'), ('wood', 'pot')],
               "Mama's test (komeka = to try): salt into the sauce.", "L'épreuve de Maman (komeka = essayer) : le sel dans la sauce."),
          m(None, 'Mama tastes: "Ozali molambi!" What are you?', 'Maman goûte : « Ozali molambi ! » Que es-tu ?', 'A cook',
            ['A cook', 'A trader', 'A drummer', 'A guest'], ['Un cuisinier', 'Un commerçant', 'Un tambourineur', 'Un invité'],
            ex='"Molambi" = a cook: your title for this stage!', exf="« Molambi » = un cuisinier : ton titre !", talk=talk('woman', 'Osali malamu! Ozali molambi!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('ln-k6a-1', 'Tolamba! Cooking with Mama', 'Tolamba ! Cuisiner avec Maman', A1),
      ('ln-k6a-2', 'Nazali na nzala: hungry, thirsty, full', 'Nazali na nzala : faim, soif, rassasié', A2),
      ('ln-k6a-3', 'Pondu, madesu, kwanga: Congolese food', 'Pondu, madesu, kwanga : la cuisine congolaise', A3),
      ('ln-k6a-4', 'Ntongo, moi, mpokwa: meals', 'Ntongo, moi, mpokwa : les repas', A4),
      ('ln-k6a-5', 'Revision: the kitchen chest', 'Révision : le coffre de la cuisine', A5),
      ('ln-k6a-6', 'Sunday family dinner', 'Le dîner du dimanche', A6),
      ('ln-k6a-7', "Mama's cooking test", "L'épreuve de cuisine de Maman", A7)]

# ══ Section 2: daily routine (Igbo: morning room, chores, ị riela nri?, bedtime) ══
A = 'ln-k6b1-'
B1 = topic(A, [
    ('Lamuka', 'Wake up', 'Réveille-toi', None, None),
    ('Ntongo etani', 'It is morning (day has broken)', 'Le jour est levé', None, None),
    ('Mwinda', 'Lamp, light', 'Lampe, lumière', None, None),
    ('Boma mwinda', 'Turn off the light', 'Éteins la lumière', None, None),
    ('Fungola ekuke', 'Open the door', 'Ouvre la porte', None, None),
    ('Ekuke', 'Door', 'Porte', None, None),
], [
    (1, m(None, 'Mama knocks: "Esengo, lamuka! Ntongo etani!" What does she want?', 'Maman frappe : « Esengo, lamuka ! Ntongo etani ! » Que veut-elle ?', 'Esengo to wake up',
          ['Esengo to wake up', 'Esengo to sleep', 'Esengo to cook', 'Esengo to leave'], ["Qu'Esengo se réveille", "Qu'Esengo dorme", "Qu'Esengo cuisine", "Qu'Esengo parte"])),
    (4, room(None, 'Ntongo etani. Boma mwinda.', 'lamp', 'closed', 'on', 'It is morning: put out the lamp.', "Le jour s'est levé : éteins la lampe.")),
    (8, room(None, 'Fungola ekuke, palado.', 'door', 'closed', 'off', 'Open the door for the morning air.', "Ouvre la porte pour l'air du matin.")),
    (12, m(None, 'Esengo answers Mama in the morning. Which greeting?', 'Esengo répond à Maman le matin. Quelle salutation ?', 'Mbote, Mama. Olamuki malamu?',
           ['Mbote, Mama. Olamuki malamu?', 'Butu malamu, Mama', 'Mpokwa malamu, Mama', 'Mobembo malamu, Mama'])),
    (16, ty(None, 'Say "wake up".', 'Dis « réveille-toi ».', 'Lamuka')),
])

A = 'ln-k6b2-'
B2 = topic(A, [
    ('Kosukola', 'To wash, bathe', 'Se laver', None, None),
    ('Sukola mino', 'Brush your teeth', 'Brosse-toi les dents', '"Sukola mino" = wash the teeth.', "« Sukola mino » = lave les dents."),
    ('Kokomba', 'To sweep', 'Balayer', None, None),
    ('Lata', 'Put on, wear', 'Mets (un vêtement)', None, None),
    ('Kotoka mai', 'To fetch water', "Puiser de l'eau", None, None),
    ('Mosala', 'Work, chore', 'Travail, corvée', None, None),
], [
    (1, m(None, 'First thing in the morning, Kiese sweeps the yard. What is he doing?', 'Tôt le matin, Kiese balaie la cour. Que fait-il ?', 'Azali kokomba',
          ['Azali kokomba', 'Azali kosukola', 'Azali kolia', 'Azali kolala'],
          ex='"Azali kokomba" = he is sweeping. Children sweep the lopango before school.', exf="« Azali kokomba » = il balaie. Les enfants balaient la parcelle avant l'école.")),
    (5, m(None, 'Mama: "Kende kosukola!" What should you do?', 'Maman : « Kende kosukola ! » Que dois-tu faire ?', 'Go and bathe', ['Go and bathe', 'Go to sleep', 'Go to school', 'Go and eat'],
          ['Aller te laver', 'Aller dormir', "Aller à l'école", 'Aller manger'])),
    (9, cook(None, 'Kende kotoka mai, memela yango.', 'water', 'woman', ['wood', 'plate', 'sit'], '"Kotoka mai" = fetch water: bring the water.', "« Kotoka mai » = puiser de l'eau : apporte l'eau.")),
    (13, body(None, 'Sukola mino. Lakisa ngai monoko na yo.', 'mouth', 'woman', 'Brushed? Show your mouth.', "Brossé ? Montre ta bouche.")),
    (17, m(None, 'Before school you put on your uniform. Which word?', "Avant l'école tu mets ton uniforme. Quel mot ?", 'Lata', ['Lata', 'Kokomba', 'Kosukola', 'Kolia'])),
])

A = 'ln-k6b3-'
B3 = topic(A, [
    ('Olei?', 'Have you eaten?', 'As-tu mangé ?', '"Olei?" = have you eaten? An everyday sign of care.', "« Olei ? » = as-tu mangé ? Un signe d'attention."),
    ('Nalei', 'I have eaten', "J'ai mangé", None, None),
    ('Nalei te', 'I have not eaten', "Je n'ai pas mangé", None, None),
    ('Nazongi na ndako', 'I am back home', 'Je suis rentré', None, None),
    ('Nalingi kolala', 'I want to sleep', 'Je veux dormir', None, None),
    ('Lala', 'Sleep, lie down', 'Dors, couche-toi', None, None),
], [
    (1, m(None, 'Kiese comes home from school. Mama asks "Olei?" What does she want to know?', "Kiese rentre de l'école. Maman demande « Olei ? » Que veut-elle savoir ?", 'If he has eaten',
          ['If he has eaten', 'If he has slept', 'If he has money', 'If he is sick'], ["S'il a mangé", "S'il a dormi", "S'il a de l'argent", "S'il est malade"],
          talk=talk('woman', 'Olei?', False, 'Te, nalei te!'))),
    (5, m(None, 'You ate at school. What do you answer?', "Tu as mangé à l'école. Que réponds-tu ?", 'Iyo, nalei', ['Iyo, nalei', 'Te, nalei te', 'Nalembi', 'Nazongi na ndako'])),
    (9, cook(None, 'Olei te? Yaka kolia!', 'eat', 'woman', ['sit', 'stand', 'water'], 'Not eaten yet? Come and eat!', "Pas encore mangé ? Viens manger !")),
    (13, m(None, 'Esengo yawns: "Nalembi, nalingi kolala." What does she want?', 'Esengo bâille : « Nalembi, nalingi kolala. » Que veut-elle ?', 'To sleep',
           ['To sleep', 'To eat', 'To dance', 'To shop'], ['Dormir', 'Manger', 'Danser', 'Faire des courses'])),
    (17, ty(None, 'Say you have eaten.', 'Dis que tu as mangé.', 'Nalei')),
])

A = 'ln-k6b4-'
B4 = topic(A, [
    ('Lala malamu', 'Sleep well', 'Dors bien', None, None),
    ('Pelisa mwinda', 'Turn on the light', 'Allume la lumière', None, None),
    ('Kanga ekuke', 'Close the door', 'Ferme la porte', None, None),
    ('Butu', 'Night', 'Nuit', None, None),
    ('Tokomonana lobi', 'See you tomorrow', 'À demain', None, None),
    ('Ndoto', 'Dream', 'Rêve', None, None),
], [
    (1, room(None, 'Butu ekomi. Pelisa mwinda.', 'lamp', 'open', 'off', 'Night has come: light the lamp.', "La nuit est venue : allume la lampe.")),
    (5, room(None, 'Kanga ekuke.', 'door', 'open', 'on', 'Close the door for the night.', "Ferme la porte pour la nuit.")),
    (9, m(None, 'Mama goes to bed. What do you say?', 'Maman va se coucher. Que dis-tu ?', 'Lala malamu, Mama', ['Lala malamu, Mama', 'Mbote, Mama', 'Mobembo malamu, Mama', 'Osali malamu, Mama'],
          talk=talk('woman', 'Nakei kolala.', False, 'Lala malamu!'))),
    (13, room(None, 'Boma mwinda, lala.', 'lamp', 'closed', 'on', 'Lamp off and sleep.', "Éteins la lampe et dors.")),
    (17, m(None, '"Tokomonana lobi!" means ...?', '« Tokomonana lobi ! » veut dire ... ?', 'See you tomorrow', ['See you tomorrow', 'Good morning', 'Welcome', 'Well done'],
           ['À demain', 'Bonjour', 'Bienvenue', 'Bravo'])),
])

B5 = revision('ln-k6b5-', [B1, B2, B3, B4])

B6 = day('ln-k6b6-', [
    (1, room(None, 'Esengo, lamuka! Boma mwinda.', 'lamp', 'closed', 'on', 'Morning: lamp off.', "Le matin : éteins la lampe.")),
    (4, room(None, 'Fungola ekuke.', 'door', 'closed', 'off', 'Open the door.', "Ouvre la porte.")),
    (7, cook(None, 'Kende kotoka mai.', 'water', 'woman', ['wood', 'plate', 'sit'], 'Fetch water.', "Va chercher de l'eau.")),
    (10, m(None, 'After school: "Olei?" You have not eaten. You say:', "Après l'école : « Olei ? » Tu n'as pas mangé. Tu dis :", 'Te, nalei te', ['Te, nalei te', 'Iyo, nalei', 'Natondi', 'Lala malamu'])),
    (13, cook(None, 'Yaka kolia!', 'eat', 'woman', ['sit', 'stand', 'water'], 'Come and eat.', "Viens manger.")),
    (16, room(None, 'Butu. Kanga ekuke.', 'door', 'open', 'on', 'Night: close the door.', "La nuit : ferme la porte.")),
], [B1, B2, B3, B4])

B7 = boss('ln-k6b7-',
          m(None, 'The routine test. Put the day in order: wake up, bathe, eat, sleep.', "L'épreuve de la routine. Mets la journée dans l'ordre : réveil, toilette, repas, sommeil.",
            'Lamuka, sukola, lia, lala', ['Lamuka, sukola, lia, lala', 'Lala, lia, sukola, lamuka', 'Lia, lala, lamuka, sukola', 'Sukola, lala, lamuka, lia'],
            talk=talk('woman', 'Lakisa ngai mokolo na yo.', False)),
          m(None, 'Mama: "Osalaka makambo malamu!" What does she say?', 'Maman : « Osalaka makambo malamu ! » Que dit-elle ?', 'You do things well!',
            ['You do things well!', 'You are dirty!', 'You are late!', 'Go to sleep!'], ['Tu fais bien les choses !', 'Tu es sale !', 'Tu es en retard !', 'Va dormir !'],
            ex='"Osalaka" = you (always) do, "makambo" = things, matters.', exf="« Osalaka » = tu fais (toujours), « makambo » = les choses.",
            talk=talk('woman', 'Osalaka makambo malamu!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('ln-k6b-1', 'Lamuka! Ntongo etani: waking up', 'Lamuka ! Ntongo etani : le réveil', B1),
      ('ln-k6b-2', 'Kosukola, kokomba: morning chores', 'Kosukola, kokomba : les corvées du matin', B2),
      ('ln-k6b-3', 'Olei? After school', "Olei ? Après l'école", B3),
      ('ln-k6b-4', 'Lala malamu: bedtime', 'Lala malamu : le coucher', B4),
      ('ln-k6b-5', 'Revision: the routine chest', 'Révision : le coffre de la routine', B5),
      ('ln-k6b-6', "A day in Esengo's house", "Une journée chez Esengo", B6),
      ('ln-k6b-7', 'The routine test', "L'épreuve de la routine", B7)]

# ══ Section 3: around the house (Igbo: inside / outside, furniture, animals, where things are) ══
A = 'ln-k6c1-'
C1 = topic(A, [
    ('Ndako', 'House, home', 'Maison', None, None),
    ('Na kati', 'Inside', 'Dedans', None, None),
    ('Libanda', 'Outside', 'Dehors', None, None),
    ('Lopango', 'Compound, yard', 'Parcelle, cour', '"Lopango" = the family compound: several houses around a yard behind a wall.', "« Lopango » = la parcelle : plusieurs maisons autour d'une cour, derrière un mur."),
    ('Suku', 'Bedroom', 'Chambre', None, None),
    ('Mbeto', 'Bed', 'Lit', None, None),
], [
    (1, m(None, 'In Kinshasa several houses share one walled yard. What is it called?', 'À Kinshasa plusieurs maisons partagent une cour fermée. Comment ça se dit ?', 'Lopango',
          ['Lopango', 'Mbeto', 'Ekuke', 'Mwinda'])),
    (5, m(None, 'It is raining. Mama: "Yaka na kati!" Where should you go?', 'Il pleut. Maman : « Yaka na kati ! » Où dois-tu aller ?', 'Inside', ['Inside', 'Outside', 'To the market', 'To school'],
          ['Dedans', 'Dehors', 'Au marché', "À l'école"])),
    (9, m(None, 'The children play ... (outside)', 'Les enfants jouent ... (dehors)', 'Libanda', ['Libanda', 'Na kati', 'Na mbeto', 'Na kuku'])),
    (13, room(None, 'Kende kosakana na libanda. Fungola ekuke.', 'door', 'closed', 'on', '"Kosakana" = to play: open the door and go out.', "« Kosakana » = jouer : ouvre la porte et sors.")),
    (17, m(None, 'Where do you sleep?', 'Où dors-tu ?', 'Na mbeto', ['Na mbeto', 'Na kuku', 'Na zando', 'Na moto'], ex='"Na mbeto" = in bed.', exf="« Na mbeto » = au lit.")),
])

A = 'ln-k6c2-'
C2 = topic(A, [
    ('Kiti', 'Chair', 'Chaise', None, None),
    ('Mesa', 'Table', 'Table', None, None),
    ('Kitunga', 'Basket', 'Panier', None, None),
    ('Lininisa', 'Window', 'Fenêtre', None, None),
    ('Etando', 'Shelf', 'Étagère', None, None),
    ('Kiti ya Koko', "Grandfather's chair", 'La chaise de Koko', '"Kiti ya Koko" = the elder\'s chair: the best seat is kept for the oldest person.', "« Kiti ya Koko » = la chaise de l'ancien : la meilleure place est pour le plus âgé."),
], [
    (2, m(None, 'Koko comes in. The best chair is free. Who sits there?', 'Koko entre. La meilleure chaise est libre. Qui s\'y assoit ?', 'Koko, the elder',
          ['Koko, the elder', 'The youngest child', 'Nobody ever', 'The goat'], ["Koko, l'ancien", 'Le plus jeune', 'Jamais personne', 'La chèvre'])),
    (6, put(None, 'Tia sabuni likolo ya mesa.', 'soap', 'shelf', 'woman', [('soap', 'basket'), ('bread', 'shelf'), ('soap', 'bench')], 'Soap on the table.', "Le savon sur la table.")),
    (10, put(None, 'Tia mampa na kati ya kitunga.', 'bread', 'basket', 'woman', [('bread', 'shelf'), ('eggs', 'basket'), ('bread', 'bench')], 'Bread in the basket.', "Le pain dans le panier.")),
    (14, m(None, 'Esengo looks out to see the rain. What does she open?', 'Esengo regarde dehors la pluie. Qu\'ouvre-t-elle ?', 'Lininisa', ['Lininisa', 'Nzungu', 'Mbeto', 'Kiti'])),
    (18, put(None, 'Tia mafuta na nse ya kiti.', 'oil', 'bench', 'elder', [('oil', 'shelf'), ('oil', 'basket'), ('rice', 'bench')], 'Oil under the bench.', "L'huile sous le banc.")),
])

A = 'ln-k6c3-'
C3 = topic(A, [
    ('Ntaba', 'Goat', 'Chèvre', None, None),
    ('Nsoso', 'Chicken', 'Poule', None, None),
    ('Mbwa', 'Dog', 'Chien', None, None),
    ('Pusu', 'Cat', 'Chat', None, None),
    ('Koba', 'Tortoise', 'Tortue', '"Koba" = tortoise: the clever hero of many Congolese tales.', "« Koba » = tortue : le héros rusé de beaucoup de contes congolais."),
    ('Ngombe', 'Cow', 'Vache', None, None),
], [
    (1, m(None, 'Which animal says "baa" in the yard?', 'Quel animal fait « bêê » dans la cour ?', 'Ntaba', ['Ntaba', 'Nsoso', 'Mbwa', 'Pusu'])),
    (5, m(None, 'The nsoso wakes everyone at dawn. What is it?', "La nsoso réveille tout le monde à l'aube. Qu'est-ce que c'est ?", 'Chicken', ['Chicken', 'Goat', 'Cat', 'Cow'],
          ['Poule', 'Chèvre', 'Chat', 'Vache'])),
    (9, m(None, 'Which animal is the clever hero of Congolese tales?', 'Quel animal est le héros rusé des contes congolais ?', 'Koba', ['Koba', 'Mbwa', 'Ngombe', 'Ntaba'])),
    (13, m(None, 'The mbwa guards the house. What is it?', "Le mbwa garde la maison. Qu'est-ce que c'est ?", 'Dog', ['Dog', 'Cat', 'Tortoise', 'Goat'],
           ['Chien', 'Chat', 'Tortue', 'Chèvre'])),
    (17, ty(None, 'Type "cat" in Lingala.', 'Écris « chat » en lingala.', 'Pusu')),
])

A = 'ln-k6c4-'
C4 = topic(A, [
    ('Ezali wapi?', 'Where is it?', 'Où est-ce ?', None, None),
    ('Ezali likolo ya mesa', 'It is on the table', "C'est sur la table", None, None),
    ('Ezali na kati ya kitunga', 'It is in the basket', "C'est dans le panier", None, None),
    ('Ezali na nse ya kiti', 'It is under the chair', "C'est sous la chaise", None, None),
    ('Pembeni', 'Beside', 'À côté', None, None),
    ('Liboso', 'In front, first', "Devant, d'abord", None, None),
], [
    (1, m(None, 'Mama: "Kitunga na ngai ezali wapi?" It is on the table. What do you say?', 'Maman : « Kitunga na ngai ezali wapi ? » Il est sur la table. Que dis-tu ?', 'Ezali likolo ya mesa',
          ['Ezali likolo ya mesa', 'Ezali na kati ya kitunga', 'Ezali na nse ya kiti', 'Ezali mosika'], talk=talk('woman', 'Kitunga na ngai ezali wapi?', False))),
    (5, put(None, 'Tia maki na kati ya kitunga.', 'eggs', 'basket', 'woman', [('eggs', 'shelf'), ('sugar', 'basket'), ('eggs', 'bench')], 'Eggs in the basket.', "Les œufs dans le panier.")),
    (9, m(None, 'The cat sleeps under the chair. Which is right?', 'Le chat dort sous la chaise. Lequel est juste ?', 'Pusu ezali kolala na nse ya kiti',
          ['Pusu ezali kolala na nse ya kiti', 'Pusu ezali kolala likolo ya mesa', 'Pusu ezali kolala na kati ya kitunga', 'Pusu ezali na zando'])),
    (13, put(None, 'Tia sukali na nse ya kiti.', 'sugar', 'bench', 'woman', [('sugar', 'shelf'), ('sugar', 'basket'), ('soap', 'bench')], 'Sugar under the bench.', "Le sucre sous le banc.")),
    (17, m(None, 'Kiese stands beside Esengo. Which word?', "Kiese est debout à côté d'Esengo. Quel mot ?", 'Pembeni', ['Pembeni', 'Liboso', 'Na nse', 'Na kati'])),
])

C5 = revision('ln-k6c5-', [C1, C2, C3, C4])

C6 = day('ln-k6c6-', [
    (1, m(None, 'Saturday cleaning! Mama: "Komba lopango." Where do you sweep?', 'Ménage du samedi ! Maman : « Komba lopango. » Où balaies-tu ?', 'The yard', ['The yard', 'The road', 'The market', 'The school'],
          ['La cour', 'La route', 'Le marché', "L'école"])),
    (4, put(None, 'Tia mampa likolo ya mesa.', 'bread', 'shelf', 'woman', [('bread', 'basket'), ('eggs', 'shelf'), ('bread', 'bench')], 'Bread on the table.', "Le pain sur la table.")),
    (7, m(None, 'The goat came into the room! Where must it go?', 'La chèvre est entrée dans la pièce ! Où doit-elle aller ?', 'Libanda', ['Libanda', 'Na kati', 'Na mbeto', 'Na kuku'])),
    (10, room(None, 'Fungola ekuke, ntaba ebima.', 'door', 'closed', 'on', 'Open the door to let the goat out ("ebima" = so it goes out).', "Ouvre la porte pour faire sortir la chèvre (« ebima » = qu'elle sorte).")),
    (13, put(None, 'Tia mafuta na nse ya kiti.', 'oil', 'bench', 'woman', [('oil', 'shelf'), ('oil', 'basket'), ('rice', 'bench')], 'Oil under the bench.', "L'huile sous le banc.")),
    (16, m(None, 'Clean house! Mama: "Osali malamu!" You answer:', 'Maison propre ! Maman : « Osali malamu ! » Tu réponds :', 'Matondi, Mama', ['Matondi, Mama', 'Osali malamu', 'Lala malamu', 'Natondi'])),
], [C1, C2, C3, C4])

C7 = boss('ln-k6c7-',
          m(None, 'The house test. Mama cannot find the salt. It is in the basket. Tell her.', "L'épreuve de la maison. Maman ne trouve pas le sel. Il est dans le panier. Dis-le-lui.",
            'Ezali na kati ya kitunga', ['Ezali na kati ya kitunga', 'Ezali likolo ya mesa', 'Ezali na nse ya kiti', 'Ezali libanda'], talk=talk('woman', 'Mungwa ezali wapi?', False)),
          m(None, 'Mama: "Oyebi ndako oyo malamu!" What does she say?', 'Maman : « Oyebi ndako oyo malamu ! » Que dit-elle ?', 'You know this house well!',
            ['You know this house well!', 'You are lost!', 'Go outside!', 'Feed the goat!'], ['Tu connais bien cette maison !', 'Tu es perdu !', 'Va dehors !', 'Nourris la chèvre !'],
            talk=talk('woman', 'Oyebi ndako oyo malamu!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('ln-k6c-1', 'Na kati, libanda: inside and outside', 'Na kati, libanda : dedans et dehors', C1),
      ('ln-k6c-2', 'Kiti, mesa: furniture', 'Kiti, mesa : les meubles', C2),
      ('ln-k6c-3', 'Ntaba, nsoso, koba: animals', 'Ntaba, nsoso, koba : les animaux', C3),
      ('ln-k6c-4', 'Ezali wapi? Where things are', 'Ezali wapi ? Où sont les choses', C4),
      ('ln-k6c-5', 'Revision: the house chest', 'Révision : le coffre de la maison', C5),
      ('ln-k6c-6', 'Saturday cleaning', 'Le ménage du samedi', C6),
      ('ln-k6c-7', 'The house test', "L'épreuve de la maison", C7)]

if __name__ == '__main__':
    lk.write(START, END, 6, {1: S1, 2: S2, 3: S3})
