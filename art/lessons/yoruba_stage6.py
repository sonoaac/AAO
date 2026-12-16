"""Yoruba stage 6, Ilé ìdáná Màámi (Màámi's kitchen): 3 sections x 7 lessons (12/11, notes/yoruba-plan.md).
  1 Cooking (put things in the stew / the fire / on the table, hungry / thirsty / full, Yoruba food, meals)
  2 Daily routine (waking in Bísí's room, chores, Ṣé o ti jẹun?, bedtime)
  3 Around the house (inside / outside, furniture, animals, where things are)
Scenes: kitchen (put mode + counting plates), body (belly), Bísí's room, the shop shelves (on / in / under).
Run AFTER yoruba_stage5.py:  python art/lessons/yoruba_stage6.py      Every line needs native review."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


yk, y3, y4, y5 = load('yk', 'yoruba_kit.py'), load('y3', 'yoruba_stage3.py'), load('y4', 'yoruba_stage4.py'), load('y5', 'yoruba_stage5.py')
m, ty, talk, room, WHO = yk.m, yk.ty, yk.talk, yk.room, yk.WHO
topic, day, revision, boss = yk.topic, yk.day, yk.revision, yk.boss
cook, count, put, body = y3.cook, y3.count, y4.put, y5.body
START, END = '  // >>> stage-6 (art/lessons/yoruba_stage6.py)', '  // <<< stage-6'

# labels must match KITCHEN_PLACES + the put actions in ActStage.tsx (same as igbo_stage6.py)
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
A = 'yo-k6a1-'
A1 = topic(A, [
    ('Se oúnjẹ', 'Cook (food)', 'Cuisiner', '"Se" = cook, "oúnjẹ" = food.', "« Se » = cuire, « oúnjẹ » = nourriture."),
    ('Ọbẹ̀', 'Stew, soup', 'Ragoût, sauce', None, None),
    ('Iná', 'Fire', 'Feu', None, None),
    ('Iyọ̀', 'Salt', 'Sel', None, None),
    ('Ata', 'Pepper', 'Piment', None, None),
    ('Rò', 'Stir', 'Remuer', None, None),
    ('Ìkòkò', 'Cooking pot', 'Marmite', None, None),
], [
    (1, m(None, 'Bísí is in Màámi\'s kitchen. What does she say?', 'Bísí est dans la cuisine de Màámi. Que dit-elle ?', "Come, let's cook stew!",
          ["Come, let's cook stew!", "Come, let's go to school!", "Come, let's dance!", "Come, let's sleep!"],
          ['Viens, faisons le ragoût !', "Viens, allons à l'école !", 'Viens, dansons !', 'Viens, dormons !'],
          ex='"Wá" = come, "ká se ọbẹ̀" = let us cook stew.', exf="« Wá » = viens, « ká se ọbẹ̀ » = faisons le ragoût.", talk=talk('woman', 'Wá, ká se ọbẹ̀!', True))),
    (3, kput(None, 'Fi igi sínú iná.', 'wood', 'fire', 'woman', [('wood', 'pot'), ('salt', 'fire'), ('plate', 'table')],
             '"Fi ... sínú" = put ... into. Tap the wood, then the fire.', "« Fi ... sínú » = mettre ... dans. Touche le bois, puis le feu.")),
    (6, kput(None, 'Fi iyọ̀ sínú ọbẹ̀.', 'salt', 'pot', 'woman', [('salt', 'fire'), ('pepper', 'pot'), ('salt', 'table')],
             '"Sínú ọbẹ̀" = into the stew: the pot on the fire.', "« Sínú ọbẹ̀ » = dans le ragoût : la marmite sur le feu.")),
    (9, kput(None, 'Fi ata sínú ọbẹ̀, jọ̀ọ́.', 'pepper', 'pot', 'woman', [('pepper', 'fire'), ('salt', 'pot'), ('wood', 'fire')], 'Pepper into the stew.', "Le piment dans le ragoût.")),
    (12, m(None, 'Bísí says "Rò ó díẹ̀díẹ̀." What should you do?', 'Bísí dit « Rò ó díẹ̀díẹ̀. » Que dois-tu faire ?', 'Stir it slowly',
           ['Stir it slowly', 'Eat it fast', 'Throw it away', 'Sell it'], ['Le remuer doucement', 'Le manger vite', 'Le jeter', 'Le vendre'])),
    (15, kput(None, 'Fi àwo sí orí tábìlì.', 'plate', 'table', 'woman', [('plate', 'fire'), ('salt', 'table'), ('pepper', 'table')], 'Plates on the table.', "Les assiettes sur la table.")),
    (18, plates(None, 'A jẹ́ mẹ́ta. Gbé àwo mẹ́ta wá.', 3, 'woman', 'Three people, three plates.', "Trois personnes, trois assiettes.")),
])

A = 'yo-k6a2-'
A2 = topic(A, [
    ('Ebi ń pa mí', "I'm hungry", "J'ai faim", None, None),
    ('Òùngbẹ ń gbẹ mí', "I'm thirsty", "J'ai soif", None, None),
    ('Mo yó', "I'm full", "J'ai assez mangé", None, None),
    ('Ó rẹ̀ mí', "I'm tired", 'Je suis fatigué', None, None),
    ('Oorun ń kùn mí', "I'm sleepy", "J'ai sommeil", '"Oorun ń kùn mí" = sleep is calling me.', "« Oorun ń kùn mí » = le sommeil m'appelle."),
    ('Inú mi dùn', "I'm happy", 'Je suis content', '"Inú mi dùn" = my inside is sweet.', "« Inú mi dùn » = mon intérieur est doux."),
], [
    (1, body(None, 'Ebi ń pa ọ́? Fọwọ́ kan ikùn rẹ.', 'belly', 'woman', 'Hungry? Show your belly.', "Tu as faim ? Montre ton ventre.")),
    (5, cook(None, 'Òùngbẹ ń gbẹ mí. Gbé omi wá.', 'water', 'ugo', ['wood', 'plate', 'salt'], 'Túndé is thirsty.', "Túndé a soif.")),
    (9, m(None, 'After two plates of àmàlà, Túndé says:', "Après deux assiettes d'àmàlà, Túndé dit :", 'Mo yó!', ['Mo yó!', 'Ebi ń pa mí!', 'Mo fẹ́ sí i!', 'Kò sí!'],
          talk=talk('ugo', 'Háà, mo yó!', True, 'Ó dáa!'))),
    (13, m(None, 'It is late and your eyes close. What do you say?', 'Il est tard et tes yeux se ferment. Que dis-tu ?', 'Oorun ń kùn mí', ['Oorun ń kùn mí', 'Mo yó', 'Inú mi dùn', 'Ebi ń pa mí'])),
    (17, m(None, 'Bísí got a gift: "Inú mi dùn gan!" How does she feel?', 'Bísí a reçu un cadeau : « Inú mi dùn gan ! » Comment se sent-elle ?', 'Very happy',
           ['Very happy', 'Very hungry', 'Very tired', 'Very sad'], ['Très contente', 'Très affamée', 'Très fatiguée', 'Très triste'], talk=talk('woman', 'Inú mi dùn gan!', True))),
])

A = 'yo-k6a3-'
A3 = topic(A, [
    ('Àmàlà', 'Yam flour swallow', "Pâte de farine d'igname", None, None),
    ('Ẹ̀wẹ̀dú', 'Jute leaf soup', 'Soupe de corète', None, None),
    ('Ẹ̀fọ́ rírò', 'Rich vegetable stew', 'Ragoût de légumes', '"Ẹ̀fọ́" = leafy greens, "rírò" = stirred.', "« Ẹ̀fọ́ » = légumes verts, « rírò » = remué."),
    ('Ìyán', 'Pounded yam', 'Igname pilée', None, None),
    ('Mọ́ín-mọ́ín', 'Steamed bean pudding', 'Pudding de haricots vapeur', None, None),
    ('Àkàrà', 'Bean fritters', 'Beignets de haricots', None, None),
    ('Ẹ̀wà', 'Beans', 'Haricots', None, None),
], [
    (1, m(None, 'Màámi pounds yam in a big mortar (odó). What will it become?', 'Màámi pile l\'igname dans un grand mortier (odó). Que va-t-elle devenir ?', 'Ìyán',
          ['Ìyán', 'Àkàrà', 'Ẹ̀wà', 'Ẹ̀wẹ̀dú'], ex='Ìyán = pounded yam, pounded in the odó (mortar) with the ọmọ odó (pestle).', exf="Ìyán = igname pilée, au odó (mortier) avec l'ọmọ odó (pilon).")),
    (5, m(None, 'What is eaten with ẹ̀wẹ̀dú in Ìbàdàn?', "Qu'est-ce qu'on mange avec l'ẹ̀wẹ̀dú à Ìbàdàn ?", 'Àmàlà', ['Àmàlà', 'Búrẹ́dì', 'Ẹyin', 'Ṣúgà'],
          ex='Àmàlà with ẹ̀wẹ̀dú (and often gbẹ̀gìrì bean soup) is the Ìbàdàn favourite.', exf="L'àmàlà avec l'ẹ̀wẹ̀dú (et souvent la soupe gbẹ̀gìrì) est le plat préféré d'Ìbàdàn.")),
    (9, m(None, 'Mọ́ín-mọ́ín and àkàrà are both made from...', 'Le mọ́ín-mọ́ín et l\'àkàrà sont faits de...', 'Ẹ̀wà', ['Ẹ̀wà', 'Iṣu', 'Ìrẹsì', 'Ẹyin'],
          ex='Both start as ground beans: mọ́ín-mọ́ín is steamed in leaves, àkàrà is fried.', exf="Les deux sont des haricots moulus : le mọ́ín-mọ́ín cuit à la vapeur dans des feuilles, l'àkàrà frit.")),
    (13, cook(None, 'Ìyán ti jinná. Gbé e wá.', 'food', 'woman', ['plate', 'salt', 'water'], 'The pounded yam is ready.', "L'igname pilée est prête.")),
    (17, m(None, 'Túndé asks "Kí la ó jẹ lónìí?" What does he want to know?', 'Túndé demande « Kí la ó jẹ lónìí ? » Que veut-il savoir ?', 'What we will eat today',
           ['What we will eat today', 'Where we will go', 'Who will cook', 'When school starts'], ['Ce que nous mangerons', 'Où nous irons', 'Qui va cuisiner', "Quand l'école commence"],
           talk=talk('ugo', 'Kí la ó jẹ lónìí?', False, 'Ìyán!'))),
])

A = 'yo-k6a4-'
A4 = topic(A, [
    ('Oúnjẹ àárọ̀', 'Breakfast', 'Petit-déjeuner', None, None),
    ('Oúnjẹ ọ̀sán', 'Lunch', 'Déjeuner', None, None),
    ('Oúnjẹ alẹ́', 'Dinner', 'Dîner', None, None),
    ('Ẹ̀kọ', 'Corn pap', 'Bouillie de maïs', '"Ẹ̀kọ" (also ògì) = corn pap, often eaten with àkàrà in the morning.', "« Ẹ̀kọ » (aussi ògì) = bouillie de maïs, souvent avec l'àkàrà le matin."),
    ('Jẹ', 'Eat', 'Manger', None, None),
    ('Mu', 'Drink', 'Boire', None, None),
], [
    (1, m(None, 'Ẹ̀kọ and àkàrà in the morning. Which meal is it?', 'Ẹ̀kọ et àkàrà le matin. Quel repas est-ce ?', 'Oúnjẹ àárọ̀', ['Oúnjẹ àárọ̀', 'Oúnjẹ ọ̀sán', 'Oúnjẹ alẹ́', 'Kò sí'])),
    (5, plates(None, 'Oúnjẹ ọ̀sán ti tó! A jẹ́ márùn-ún.', 5, 'woman', 'Lunch is ready! Five plates.', "Le déjeuner est prêt ! Cinq assiettes.")),
    (9, cook(None, 'Ṣé o ti jẹun? Gba oúnjẹ rẹ, kí o jókòó.', 'eat', 'woman', ['sit', 'stand', 'water'], '"Ṣé o ti jẹun?" = have you eaten? A caring Yoruba question.',
             "« Ṣé o ti jẹun ? » = as-tu mangé ? Une question attentionnée.")),
    (13, m(None, 'Olóyè Àjàyí: "Ẹ jẹ́ ká jẹun alẹ́." Which meal?', 'Olóyè Àjàyí : « Ẹ jẹ́ ká jẹun alẹ́. » Quel repas ?', 'Dinner', ['Dinner', 'Breakfast', 'Lunch', 'A snack'],
           ['Le dîner', 'Le petit-déjeuner', 'Le déjeuner', 'Un goûter'], talk=talk('elder', 'Ẹ jẹ́ ká jẹun alẹ́.'))),
    (17, cook(None, 'Mu omi lẹ́yìn oúnjẹ.', 'water', 'ugo', ['salt', 'food', 'wood'], '"Lẹ́yìn" = after.', "« Lẹ́yìn » = après.")),
])

A5 = revision('yo-k6a5-', [A1, A2, A3, A4])

A6 = day('yo-k6a6-', [
    (1, m(None, 'Sunday dinner: the whole family comes. Màámi says "Ẹ kú àbọ̀!" Bísí answers:', 'Dîner du dimanche : toute la famille vient. Màámi dit « Ẹ kú àbọ̀ ! » Bísí répond :',
          'Ẹ ṣé, mà', ['Ẹ ṣé, mà', 'Kò tọ́pẹ́', 'Ó dàbọ̀', 'Mo yó'], talk=talk('woman', 'Ẹ kú àbọ̀, ẹ̀yin ọmọ mi!', True, 'Ẹ ṣé, mà!'))),
    (4, kput(None, 'Fi igi sínú iná.', 'wood', 'fire', 'woman', [('wood', 'table'), ('pepper', 'fire'), ('plate', 'pot')], 'Wood on the fire.', "Du bois dans le feu.")),
    (7, kput(None, 'Fi ata àti iyọ̀ sínú ọbẹ̀. Ata ni kí o kọ́kọ́ fi.', 'pepper', 'pot', 'woman', [('pepper', 'table'), ('salt', 'fire'), ('wood', 'pot')],
             '"Kọ́kọ́" = first: the pepper first.', "« Kọ́kọ́ » = d'abord : le piment d'abord.")),
    (10, plates(None, 'A jẹ́ mẹ́fà. Gbé àwo mẹ́fà wá.', 6, 'woman', 'Six of us.', "Nous sommes six.")),
    (13, cook(None, 'Ẹ̀fọ́ rírò ti jinná. Gbé e wá.', 'food', 'woman', ['water', 'plate', 'salt'], 'The ẹ̀fọ́ rírò is ready.', "L'ẹ̀fọ́ rírò est prêt.")),
    (16, cook(None, 'Gba oúnjẹ rẹ, kí o jókòó.', 'eat', 'elder', ['stand', 'sit', 'water'], 'Eat with the elders.', "Mange avec les anciens.")),
    (19, m(None, 'After dinner Túndé says "Mo yó, ẹ ṣé Màámi!" Why?', 'Après le dîner Túndé dit « Mo yó, ẹ ṣé Màámi ! » Pourquoi ?', 'He is full and thanks the cook',
           ['He is full and thanks the cook', 'He is still hungry', 'He wants to sleep', 'He is going out'],
           ['Il est rassasié et remercie la cuisinière', 'Il a encore faim', 'Il veut dormir', 'Il sort'])),
], [A1, A2, A3, A4])

A7 = boss('yo-k6a7-',
          kput('yo-x', 'Ìdánwò ni! Fi iyọ̀ sínú ọbẹ̀.', 'salt', 'pot', 'woman', [('salt', 'table'), ('pepper', 'fire'), ('wood', 'pot')],
               "The cook's test: salt into the stew.", "L'épreuve du cuisinier : le sel dans le ragoût."),
          m(None, 'Màámi tastes it: "Alásè ni ọ́!" What are you?', 'Màámi goûte : « Alásè ni ọ́ ! » Que es-tu ?', 'A cook',
            ['A cook', 'A trader', 'A teacher', 'A drummer'], ['Un cuisinier', 'Un commerçant', 'Un enseignant', 'Un tambourineur'],
            ex='"Alásè" = a cook: your title for this section!', exf="« Alásè » = un cuisinier : ton titre !", talk=talk('woman', 'Alásè ni ọ́!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('yo-k6a-1', 'Ká se ọbẹ̀: cooking with Bísí', 'Ká se ọbẹ̀ : cuisiner avec Bísí', A1),
      ('yo-k6a-2', 'Ebi ń pa mí: hungry, thirsty, full', 'Ebi ń pa mí : faim, soif, rassasié', A2),
      ('yo-k6a-3', 'Oúnjẹ Yorùbá: Yoruba food', 'Oúnjẹ Yorùbá : la cuisine yoruba', A3),
      ('yo-k6a-4', 'Àárọ̀, ọ̀sán, alẹ́: meals', 'Àárọ̀, ọ̀sán, alẹ́ : les repas', A4),
      ('yo-k6a-5', 'Revision: the kitchen chest', 'Révision : le coffre de la cuisine', A5),
      ('yo-k6a-6', 'Oúnjẹ ẹbí: the family dinner', 'Oúnjẹ ẹbí : le dîner de famille', A6),
      ('yo-k6a-7', "Ìdánwò alásè: the cook's test", "Ìdánwò alásè : l'épreuve du cuisinier", A7)]

# ══ Section 2: daily routine ═════════════════════════════════════════════════════════════════════════════════
A = 'yo-k6b1-'
B1 = topic(A, [
    ('Jí', 'Wake up', 'Se réveiller', None, None),
    ('Dìde', 'Get up', 'Se lever', None, None),
    ('Wẹ̀', 'Bathe', 'Se laver', None, None),
    ('Fọ ehín', 'Brush your teeth', 'Se brosser les dents', None, None),
    ('Wọṣọ', 'Get dressed', "S'habiller", '"Wọṣọ" = wear clothes (wọ aṣọ).', "« Wọṣọ » = mettre ses vêtements (wọ aṣọ)."),
    ('Àárọ̀', 'Morning', 'Matin', None, None),
], [
    (1, room(None, 'Jí! Ilẹ̀ ti mọ́. Ṣí ilẹ̀kùn.', 'door', 'closed', 'on', '"Ilẹ̀ ti mọ́" = day has broken. Open the door.', "« Ilẹ̀ ti mọ́ » = le jour s'est levé. Ouvre la porte.")),
    (5, room(None, 'Ọ̀sán ti dé. Pa fìtílà.', 'lamp', 'open', 'on', "It's daylight: put out the lantern.", "Il fait jour : éteins la lanterne.")),
    (9, m(None, 'Bísí: "Lọ fọ ehín rẹ, kí o wẹ̀." What two things?', 'Bísí : « Lọ fọ ehín rẹ, kí o wẹ̀. » Quelles deux choses ?', 'Brush your teeth and bathe',
          ['Brush your teeth and bathe', 'Eat and sleep', 'Read and write', 'Cook and sell'], ['Brosse-toi les dents et lave-toi', 'Mange et dors', 'Lis et écris', 'Cuisine et vends'],
          talk=talk('woman', 'Lọ fọ ehín rẹ, kí o wẹ̀.'))),
    (13, m(None, 'Then you put on your school clothes. Which word?', 'Puis tu mets tes habits d\'école. Quel mot ?', 'Wọṣọ', ['Wọṣọ', 'Jí', 'Sùn', 'Jẹun'])),
    (17, m(None, 'What do you say to Màámi in the morning? (kneel!)', 'Que dis-tu à Màámi le matin ? (à genoux !)', 'Ẹ káàárọ̀, mà', ['Ẹ káàárọ̀, mà', 'Ó dàárọ̀, mà', 'Ẹ kú alẹ́, mà', 'Mo yó, mà'])),
])

A = 'yo-k6b2-'
B2 = topic(A, [
    ('Gbálẹ̀', 'Sweep', 'Balayer', None, None),
    ('Fọ àwo', 'Wash the dishes', 'Faire la vaisselle', None, None),
    ('Pọn omi', 'Fetch water', "Puiser de l'eau", None, None),
    ('Fọ aṣọ', 'Wash clothes', 'Laver le linge', None, None),
    ('Iṣẹ́ ilé', 'Housework, chores', 'Tâches ménagères', None, None),
    ('Ìgbálẹ̀', 'Broom', 'Balai', None, None),
], [
    (1, m(None, 'Màámi gives you a broom: "Gbálẹ̀ ilé." What do you do?', 'Màámi te donne un balai : « Gbálẹ̀ ilé. » Que fais-tu ?', 'Sweep the house',
          ['Sweep the house', 'Wash the dishes', 'Fetch water', 'Cook'], ['Balayer la maison', 'Faire la vaisselle', "Puiser de l'eau", 'Cuisiner'])),
    (5, cook(None, 'Pọn omi wá, jọ̀ọ́.', 'water', 'woman', ['wood', 'salt', 'plate'], '"Pọn omi" = fetch water.', "« Pọn omi » = puiser de l'eau.")),
    (9, kput(None, 'Fọ àwo, kí o fi wọ́n sí orí tábìlì.', 'plate', 'table', 'woman', [('plate', 'fire'), ('salt', 'table'), ('wood', 'fire')],
             'Washed plates back on the table.', "Les assiettes lavées sur la table.")),
    (13, m(None, 'Túndé is washing his school shirt. Which chore?', "Túndé lave sa chemise d'école. Quelle tâche ?", 'Fọ aṣọ', ['Fọ aṣọ', 'Gbálẹ̀', 'Pọn omi', 'Se oúnjẹ'])),
    (17, m(None, 'Màámi: "Ẹ kú iṣẹ́!" after your chores. You answer:', 'Màámi : « Ẹ kú iṣẹ́ ! » après tes tâches. Tu réponds :', 'Ẹ ṣé, mà', ['Ẹ ṣé, mà', 'Kò yé mi', 'Ó tán', 'Mo fẹ́'])),
])

A = 'yo-k6b3-'
B3 = topic(A, [
    ('Ṣé o ti jẹun?', 'Have you eaten?', 'As-tu mangé ?', '"Ṣé o ti jẹun?" is how Yoruba people show they care.', "« Ṣé o ti jẹun ? » montre qu'on tient à quelqu'un."),
    ('Mo ti jẹun', 'I have eaten', "J'ai mangé", None, None),
    ('Mi ò tíì jẹun', "I haven't eaten yet", "Je n'ai pas encore mangé", None, None),
    ('Ti', 'Already (ti + verb)', 'Déjà (ti + verbe)', None, None),
    ('Tíì', 'Yet', 'Encore', None, None),
    ('Báyìí', 'Now', 'Maintenant', None, None),
], [
    (1, m(None, 'Màámi asks Túndé a question when he comes home. What is she asking?', 'Màámi pose une question à Túndé quand il rentre. Que demande-t-elle ?',
          'Have you eaten?', ['Have you eaten?', 'Where were you?', 'Are you tired?', 'Who is it?'], ['As-tu mangé ?', 'Où étais-tu ?', 'Es-tu fatigué ?', "Qui est-ce ?"],
          talk=talk('woman', 'Túndé, ṣé o ti jẹun?'))),
    (5, m(None, "He hasn't eaten yet. What does he say?", "Il n'a pas encore mangé. Que dit-il ?", 'Mi ò tíì jẹun, mà', ['Mi ò tíì jẹun, mà', 'Mo ti jẹun, mà', 'Mo yó, mà', 'Kò sí, mà'])),
    (9, cook(None, 'Wá jẹun báyìí.', 'eat', 'woman', ['sit', 'stand', 'water'], '"Báyìí" = now. Come and eat.', "« Báyìí » = maintenant. Viens manger.")),
    (13, m(None, 'Bísí ate at school. What does she answer?', "Bísí a mangé à l'école. Que répond-elle ?", 'Mo ti jẹun, mà', ['Mo ti jẹun, mà', 'Mi ò tíì jẹun, mà', 'Ebi ń pa mí', 'Mi ò ní owó'])),
    (17, plates(None, 'Àwa mẹ́rin la ò tíì jẹun. Gbé àwo mẹ́rin wá.', 4, 'woman', "Four of us haven't eaten: four plates.", "Quatre n'ont pas mangé : quatre assiettes.")),
])

A = 'yo-k6b4-'
B4 = topic(A, [
    ('Sùn', 'Sleep', 'Dormir', None, None),
    ('Ó dàárọ̀', 'Good night (until morning)', 'Bonne nuit (à demain)', '"Ó dàárọ̀" = until the morning.', "« Ó dàárọ̀ » = jusqu'au matin."),
    ('Sùn re o', 'Sleep well', 'Dors bien', None, None),
    ('Ibùsùn', 'Bed', 'Lit', None, None),
    ('Alẹ́', 'Evening, night', 'Soir, nuit', None, None),
    ('Àlá', 'Dream', 'Rêve', None, None),
], [
    (1, room(None, 'Alẹ́ ti lẹ́. Tì ilẹ̀kùn.', 'door', 'open', 'on', 'Night has come: close the door.', "La nuit est tombée : ferme la porte.")),
    (5, room(None, 'Ó tó àkókò oorun. Pa fìtílà.', 'lamp', 'closed', 'on', '"Àkókò oorun" = time to sleep. Put out the lantern.', "« Àkókò oorun » = l'heure de dormir. Éteins la lanterne.")),
    (9, m(None, 'Màámi says good night. What does she say?', 'Màámi dit bonne nuit. Que dit-elle ?', 'Ó dàárọ̀, sùn re o', ['Ó dàárọ̀, sùn re o', 'Ẹ káàárọ̀', 'Ẹ kú ọjà', 'Ìrìn àjò àlàáfíà'],
          talk=talk('woman', 'Ó dàárọ̀, sùn re o!', False, 'Ó dàárọ̀, mà!'))),
    (13, m(None, 'Túndé wakes up laughing: "Mo lá àlá kan!" What happened?', 'Túndé se réveille en riant : « Mo lá àlá kan ! » Que s\'est-il passé ?', 'He had a dream',
           ['He had a dream', 'He fell', 'He is hungry', 'He lost his cap'], ['Il a fait un rêve', 'Il est tombé', 'Il a faim', 'Il a perdu son bonnet'])),
    (17, room(None, 'Ilẹ̀ ti ṣú. Tan fìtílà.', 'lamp', 'closed', 'off', '"Ilẹ̀ ti ṣú" = it is dark. "Tan" = light it.', "« Ilẹ̀ ti ṣú » = il fait nuit. « Tan » = allume.")),
])

B5 = revision('yo-k6b5-', [B1, B2, B3, B4])

B6 = day('yo-k6b6-', [
    (1, room(None, 'Jí! Ṣí ilẹ̀kùn.', 'door', 'closed', 'on', 'Morning: open the door.', "Le matin : ouvre la porte.")),
    (4, m(None, 'Kneel and greet Màámi:', 'Agenouille-toi et salue Màámi :', 'Ẹ káàárọ̀, mà', ['Ẹ káàárọ̀, mà', 'Ó dàárọ̀, mà', 'Sùn re o', 'Mo yó'])),
    (7, cook(None, 'Pọn omi wá kí o tó lọ sí ilé-ìwé.', 'water', 'woman', ['wood', 'salt', 'plate'], 'Fetch water before school.', "Puise de l'eau avant l'école.")),
    (10, m(None, 'After school Màámi asks "Ṣé o ti jẹun?" You ate already.', "Après l'école Màámi demande « Ṣé o ti jẹun ? » Tu as déjà mangé.", 'Mo ti jẹun, mà',
           ['Mo ti jẹun, mà', 'Mi ò tíì jẹun, mà', 'Kò sí, mà', 'Ó tán, mà'])),
    (13, kput(None, 'Fọ àwo, kí o fi wọ́n sí orí tábìlì.', 'plate', 'table', 'woman', [('plate', 'pot'), ('wood', 'table'), ('salt', 'fire')], 'Dishes done.', "La vaisselle est faite.")),
    (16, room(None, 'Alẹ́ ti lẹ́. Tì ilẹ̀kùn.', 'door', 'open', 'on', 'Night: close the door.', "La nuit : ferme la porte.")),
    (19, room(None, 'Ó dàárọ̀! Pa fìtílà.', 'lamp', 'closed', 'on', 'Good night: lantern out.', "Bonne nuit : éteins la lanterne.")),
], [B1, B2, B3, B4])

B7 = boss('yo-k6b7-',
          m(None, 'The routine test. What comes first in the morning?', "L'épreuve de la journée. Qu'est-ce qui vient d'abord le matin ?", 'Jí', ['Jí', 'Sùn', 'Jẹun alẹ́', 'Pa fìtílà'],
            talk=talk('woman', 'Ìdánwò ni!', False, 'Ó dáa!')),
          m(None, 'Màámi: "Ọmọ tó ń ṣiṣẹ́ ni ọ́!" What are you?', 'Màámi : « Ọmọ tó ń ṣiṣẹ́ ni ọ́ ! » Que es-tu ?', 'A hard-working child',
            ['A hard-working child', 'A lazy child', 'A sleepy child', 'A lost child'], ['Un enfant travailleur', 'Un enfant paresseux', 'Un enfant endormi', 'Un enfant perdu'],
            ex='"Ṣiṣẹ́" = to work.', exf="« Ṣiṣẹ́ » = travailler.", talk=talk('woman', 'Ọmọ tó ń ṣiṣẹ́ ni ọ́!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('yo-k6b-1', 'Jí: the morning', 'Jí : le matin', B1),
      ('yo-k6b-2', 'Iṣẹ́ ilé: chores', 'Iṣẹ́ ilé : les tâches', B2),
      ('yo-k6b-3', 'Ṣé o ti jẹun? Have you eaten?', 'Ṣé o ti jẹun ? As-tu mangé ?', B3),
      ('yo-k6b-4', 'Ó dàárọ̀: bedtime', "Ó dàárọ̀ : l'heure du coucher", B4),
      ('yo-k6b-5', 'Revision: the routine chest', 'Révision : le coffre de la journée', B5),
      ('yo-k6b-6', 'Ọjọ́ kan nílé: a day at home', 'Ọjọ́ kan nílé : une journée à la maison', B6),
      ('yo-k6b-7', 'Ìdánwò: the routine test', "Ìdánwò : l'épreuve de la journée", B7)]

# ══ Section 3: around the house ══════════════════════════════════════════════════════════════════════════════
A = 'yo-k6c1-'
C1 = topic(A, [
    ('Nínú ilé', 'Inside the house', 'Dans la maison', None, None),
    ('Níta', 'Outside', 'Dehors', None, None),
    ('Àgbàlá', 'Yard, compound', 'Cour', None, None),
    ('Yàrá', 'Room', 'Chambre, pièce', None, None),
    ('Ilẹ̀kùn', 'Door', 'Porte', None, None),
    ('Fèrèsé', 'Window', 'Fenêtre', None, None),
], [
    (1, m(None, 'The children play in the àgbàlá. Where are they?', "Les enfants jouent dans l'àgbàlá. Où sont-ils ?", 'In the yard', ['In the yard', 'In the kitchen', 'At school', 'In bed'],
          ['Dans la cour', 'Dans la cuisine', "À l'école", 'Au lit'])),
    (5, room(None, 'Ẹ wá sínú ilé! Ṣí ilẹ̀kùn.', 'door', 'closed', 'on', 'Come inside: open the door.', "Entrez : ouvre la porte.")),
    (9, m(None, 'Màámi: "Ẹ má ṣeré níta lálẹ́." What does she mean?', 'Màámi : « Ẹ má ṣeré níta lálẹ́. » Que veut-elle dire ?', "Don't play outside at night",
          ["Don't play outside at night", 'Play outside all night', 'Eat outside', 'Sleep in the yard'], ['Ne jouez pas dehors la nuit', 'Jouez dehors toute la nuit', 'Mangez dehors', 'Dormez dans la cour'])),
    (13, m(None, 'Light comes in through the...', 'La lumière entre par la...', 'Fèrèsé', ['Fèrèsé', 'Ilẹ̀kùn', 'Ìkòkò', 'Àpò'])),
    (17, room(None, 'Yàrá mi nìyí. Tì ilẹ̀kùn.', 'door', 'open', 'off', '"Yàrá mi nìyí" = this is my room.', "« Yàrá mi nìyí » = voici ma chambre.")),
])

A = 'yo-k6c2-'
C2 = topic(A, [
    ('Àga', 'Chair', 'Chaise', None, None),
    ('Ibùsùn', 'Bed', 'Lit', None, None),
    ('Tábìlì', 'Table', 'Table', None, None),
    ('Ẹní', 'Woven mat', 'Natte', None, None),
    ('Fìtílà', 'Lantern', 'Lanterne', None, None),
    ('Bẹ́ǹṣì', 'Bench', 'Banc', None, None),
], [
    (1, room(None, 'Ẹ jọ̀ọ́, tan fìtílà.', 'lamp', 'closed', 'off', '"Fìtílà" = lantern. Light it.', "« Fìtílà » = lanterne. Allume-la.")),
    (5, m(None, 'Grandma sits on the floor on a woven...', "Grand-mère s'assoit par terre sur une...", 'Ẹní', ['Ẹní', 'Àga', 'Ibùsùn', 'Fèrèsé'], ex='Ẹní = a woven mat.', exf="Ẹní = une natte tissée.")),
    (9, put(None, 'Fi búrẹ́dì sí orí tábìlì.', 'bread', 'shelf', 'woman', [('bread', 'basket'), ('soap', 'shelf'), ('rice', 'bench')], 'Bread on the table.', "Le pain sur la table.")),
    (13, m(None, 'Where do you sleep?', 'Où dors-tu ?', 'Lórí ibùsùn', ['Lórí ibùsùn', 'Lórí tábìlì', 'Nínú ìkòkò', 'Lábẹ́ àga'])),
    (17, put(None, 'Fi ìrẹsì sábẹ́ bẹ́ǹṣì.', 'rice', 'bench', 'ugo', [('rice', 'shelf'), ('sugar', 'bench'), ('eggs', 'basket')], 'Rice under the bench.', "Le riz sous le banc.")),
])

A = 'yo-k6c3-'
C3 = topic(A, [
    ('Ewúrẹ́', 'Goat', 'Chèvre', None, None),
    ('Adìẹ', 'Chicken', 'Poule', None, None),
    ('Ajá', 'Dog', 'Chien', None, None),
    ('Ológbò', 'Cat', 'Chat', None, None),
    ('Àgùntàn', 'Sheep', 'Mouton', None, None),
    ('Ẹranko', 'Animal', 'Animal', None, None),
    ('Ìjàpá', 'Tortoise', 'Tortue', '"Ìjàpá" = tortoise, the trickster of Yoruba folk tales.', "« Ìjàpá » = la tortue, le rusé des contes yoruba."),
], [
    (1, m(None, 'A goat walks into the yard eating Màámi\'s ẹ̀fọ́! What is it?', 'Une chèvre entre dans la cour et mange l\'ẹ̀fọ́ de Màámi ! Qu\'est-ce que c\'est ?', 'Ewúrẹ́',
          ['Ewúrẹ́', 'Adìẹ', 'Ajá', 'Ológbò'], talk=talk('woman', 'Háà! Ewúrẹ́ yìí!', False, 'Ó dáa!'))),
    (5, m(None, 'Which animal lays eggs (ẹyin)?', 'Quel animal pond des œufs (ẹyin) ?', 'Adìẹ', ['Adìẹ', 'Ajá', 'Ewúrẹ́', 'Ológbò'])),
    (9, m(None, 'Which animal guards the house and barks?', 'Quel animal garde la maison et aboie ?', 'Ajá', ['Ajá', 'Ológbò', 'Àgùntàn', 'Ìjàpá'])),
    (13, m(None, 'Who is the clever trickster in Yoruba stories?', 'Qui est le rusé des contes yoruba ?', 'Ìjàpá', ['Ìjàpá', 'Ajá', 'Adìẹ', 'Ewúrẹ́'])),
    (17, ty(None, 'Type "cat" in Yoruba.', 'Écris « chat » en yoruba.', 'Ológbò', accept=['Ologbo'])),
])

A = 'yo-k6c4-'
C4 = topic(A, [
    ('Ibo ni ... wà?', 'Where is ...?', 'Où est ... ?', None, None),
    ('Ẹ̀gbẹ́', 'Side, beside', 'Côté, à côté', None, None),
    ('Iwájú', 'Front', 'Devant', None, None),
    ('Ẹ̀yìn', 'Back, behind', 'Derrière', None, None),
    ('Lórí', 'On', 'Sur', None, None),
    ('Lábẹ́', 'Under', 'Sous', None, None),
], [
    (1, m(None, 'Túndé: "Ibo ni fìlà mi wà?" It is under the chair.', 'Túndé : « Ibo ni fìlà mi wà ? » Il est sous la chaise.', 'Ó wà lábẹ́ àga',
          ['Ó wà lábẹ́ àga', 'Ó wà lórí àga', 'Ó wà nínú ìkòkò', 'Ó wà níta'], talk=talk('ugo', 'Ibo ni fìlà mi wà?', False, 'Ẹ ṣé!'))),
    (5, put(None, 'Fi ẹyin sínú apẹ̀rẹ̀.', 'eggs', 'basket', 'woman', [('eggs', 'shelf'), ('bread', 'basket'), ('oil', 'bench')], 'Eggs in the basket.', "Les œufs dans le panier.")),
    (9, m(None, 'The cat sleeps behind the house. Which word?', 'Le chat dort derrière la maison. Quel mot ?', 'Ẹ̀yìn', ['Ẹ̀yìn', 'Iwájú', 'Lórí', 'Nínú'])),
    (13, put(None, 'Fi epo sábẹ́ bẹ́ǹṣì.', 'oil', 'bench', 'elder', [('oil', 'basket'), ('soap', 'bench'), ('sugar', 'shelf')], 'Oil under the bench.', "L'huile sous le banc.")),
    (17, m(None, 'The goat stands in front of the door. Which word?', 'La chèvre est devant la porte. Quel mot ?', 'Iwájú', ['Iwájú', 'Ẹ̀yìn', 'Lábẹ́', 'Ẹ̀gbẹ́'])),
])

C5 = revision('yo-k6c5-', [C1, C2, C3, C4])

C6 = day('yo-k6c6-', [
    (1, room(None, 'Ẹ káàárọ̀! Ṣí ilẹ̀kùn, ká rí àgbàlá.', 'door', 'closed', 'on', 'Open up to see the yard.', "Ouvre pour voir la cour.")),
    (4, m(None, 'The chickens are out. Bísí shouts "Adìẹ ti jáde!" What happened?', 'Les poules sont sorties. Bísí crie « Adìẹ ti jáde ! » Que s\'est-il passé ?', 'The chickens got out',
          ['The chickens got out', 'The dog is sleeping', 'The goat is eating', 'The cat is lost'], ['Les poules sont sorties', 'Le chien dort', 'La chèvre mange', 'Le chat est perdu'])),
    (7, put(None, 'Fi ẹyin adìẹ sínú apẹ̀rẹ̀.', 'eggs', 'basket', 'woman', [('eggs', 'bench'), ('bread', 'shelf'), ('rice', 'basket')], 'Collect the eggs.', "Ramasse les œufs.")),
    (10, m(None, 'Where is Màámi? "Ó wà ní ilé ìdáná." Where?', 'Où est Màámi ? « Ó wà ní ilé ìdáná. » Où ?', 'In the kitchen', ['In the kitchen', 'In the yard', 'At the market', 'At school'],
           ['Dans la cuisine', 'Dans la cour', 'Au marché', "À l'école"])),
    (13, kput(None, 'Fi igi sínú iná.', 'wood', 'fire', 'woman', [('wood', 'table'), ('salt', 'pot'), ('plate', 'fire')], 'Help Màámi: wood on the fire.', "Aide Màámi : du bois dans le feu.")),
    (16, m(None, 'Ìjàpá the tortoise is under the bench! Where?', 'Ìjàpá la tortue est sous le banc ! Où ?', 'Lábẹ́ bẹ́ǹṣì', ['Lábẹ́ bẹ́ǹṣì', 'Lórí bẹ́ǹṣì', 'Nínú ìkòkò', 'Níta'])),
    (19, room(None, 'Alẹ́ ti lẹ́. Pa fìtílà.', 'lamp', 'closed', 'on', 'Night: lantern out.', "La nuit : éteins la lanterne.")),
], [C1, C2, C3, C4])

C7 = boss('yo-k6c7-',
          m(None, 'The house test. "Ibo ni ológbò wà?" The cat is on the bed.', "L'épreuve de la maison. « Ibo ni ológbò wà ? » Le chat est sur le lit.", 'Ó wà lórí ibùsùn',
            ['Ó wà lórí ibùsùn', 'Ó wà lábẹ́ ibùsùn', 'Ó wà níta', 'Ó wà nínú ìkòkò'], talk=talk('woman', 'Ibo ni ológbò wà?', False, 'Ó dáa!')),
          m(None, 'Màámi: "O mọ ilé yìí bí ẹni mọ ẹsẹ̀!" What does she mean?', 'Màámi : « O mọ ilé yìí bí ẹni mọ ẹsẹ̀ ! » Que veut-elle dire ?', 'You know this house very well',
            ['You know this house very well', 'Your feet are dirty', 'You must leave', 'You are lost'], ['Tu connais très bien cette maison', 'Tes pieds sont sales', 'Tu dois partir', 'Tu es perdu'],
            ex='"Like someone knows their own feet": very, very well.', exf="« Comme on connaît ses propres pieds » : très, très bien.", talk=talk('woman', 'O mọ ilé yìí!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('yo-k6c-1', 'Nínú ilé àti níta: inside and outside', 'Nínú ilé àti níta : dedans et dehors', C1),
      ('yo-k6c-2', 'Àga àti ibùsùn: furniture', 'Àga àti ibùsùn : les meubles', C2),
      ('yo-k6c-3', 'Ẹranko: animals at home', 'Ẹranko : les animaux de la maison', C3),
      ('yo-k6c-4', 'Ibo ló wà? Where things are', 'Ibo ló wà ? Où sont les choses', C4),
      ('yo-k6c-5', 'Revision: the house chest', 'Révision : le coffre de la maison', C5),
      ('yo-k6c-6', 'Àgbàlá: a day in the compound', 'Àgbàlá : une journée dans la cour', C6),
      ('yo-k6c-7', 'Ìdánwò ilé: the house test', "Ìdánwò ilé : l'épreuve de la maison", C7)]

if __name__ == '__main__':
    yk.write(START, END, 6, {1: S1, 2: S2, 3: S3})
