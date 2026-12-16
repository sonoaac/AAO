"""Hausa stage 6, Ɗakin girkin Inna (Inna's kitchen): 3 sections x 7 lessons (12/13, notes/hausa-plan.md).
  1 Cooking (put things in the soup / the fire / on the table, hungry / thirsty / full, Hausa food, meals)
  2 Daily routine (waking in Amina's room, chores, Ka ci abinci?, bedtime)
  3 Around the house (inside / outside, furniture, animals, where things are)
Scenes: kitchen (put mode + counting plates), body (belly), Amina's room, the shop shelves (on / in / under).
Run AFTER hausa_stage5.py:  python art/lessons/hausa_stage6.py      Every line needs native review.
Food: tuwo shinkafa / tuwon masara + miyan kuka / miyan taushe, fura da nono, masa, kosai, ƙosai (bean fritters), suya,
dambu. Spelling follows everyday usage (no tone marks)."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


hk, h3, h4, h5 = load('hk', 'hausa_kit.py'), load('h3', 'hausa_stage3.py'), load('h4', 'hausa_stage4.py'), load('h5', 'hausa_stage5.py')
m, ty, talk, room, WHO = hk.m, hk.ty, hk.talk, hk.room, hk.WHO
topic, day, revision, boss = hk.topic, hk.day, hk.revision, hk.boss
cook, count, put, body = h3.cook, h3.count, h4.put, h5.body
START, END = '  // >>> stage-6 (art/lessons/hausa_stage6.py)', '  // <<< stage-6'

# labels must match KITCHEN_PLACES + the put actions in ActStage.tsx (same as yoruba_stage6.py)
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
A = 'ha-k6a1-'
A1 = topic(A, [
    ('Dafa abinci', 'Cook (food)', 'Cuisiner', '"Dafa" = cook, "abinci" = food.', "« Dafa » = cuire, « abinci » = nourriture."),
    ('Miya', 'Soup, stew', 'Sauce, ragoût', None, None),
    ('Wuta', 'Fire', 'Feu', None, None),
    ('Gishiri', 'Salt', 'Sel', None, None),
    ('Barkono', 'Pepper', 'Piment', None, None),
    ('Juya', 'Stir', 'Remuer', None, None),
    ('Tukunya', 'Cooking pot', 'Marmite', None, None),
], [
    (1, m(None, "Amina is in Inna's kitchen. What does she say?", "Amina est dans la cuisine d'Inna. Que dit-elle ?", "Come, let's cook soup!",
          ["Come, let's cook soup!", "Come, let's go to school!", "Come, let's dance!", "Come, let's sleep!"],
          ['Viens, faisons la sauce !', "Viens, allons à l'école !", 'Viens, dansons !', 'Viens, dormons !'],
          ex='"Zo" = come, "mu dafa miya" = let us cook soup.', exf="« Zo » = viens, « mu dafa miya » = faisons la sauce.", talk=talk('woman', 'Zo, mu dafa miya!', True))),
    (3, kput(None, 'Sa itace cikin wuta.', 'wood', 'fire', 'woman', [('wood', 'pot'), ('salt', 'fire'), ('plate', 'table')],
             '"Sa ... cikin" = put ... into. Tap the wood, then the fire.', "« Sa ... cikin » = mettre ... dans. Touche le bois, puis le feu.")),
    (6, kput(None, 'Sa gishiri cikin miya.', 'salt', 'pot', 'woman', [('salt', 'fire'), ('pepper', 'pot'), ('salt', 'table')],
             '"Cikin miya" = into the soup: the pot on the fire.', "« Cikin miya » = dans la sauce : la marmite sur le feu.")),
    (9, kput(None, 'Sa barkono cikin miya, don Allah.', 'pepper', 'pot', 'woman', [('pepper', 'fire'), ('salt', 'pot'), ('wood', 'fire')], 'Pepper into the soup.', "Le piment dans la sauce.")),
    (12, m(None, 'Amina says "Juya ta a hankali." What should you do?', 'Amina dit « Juya ta a hankali. » Que dois-tu faire ?', 'Stir it slowly',
           ['Stir it slowly', 'Eat it fast', 'Throw it away', 'Sell it'], ['La remuer doucement', 'La manger vite', 'La jeter', 'La vendre'],
           ex='"Ta" = it (miya is feminine); "a hankali" = slowly, gently.', exf="« Ta » = la (miya est féminin) ; « a hankali » = doucement.")),
    (15, kput(None, 'Sa faranti a kan tebur.', 'plate', 'table', 'woman', [('plate', 'fire'), ('salt', 'table'), ('pepper', 'table')], 'Plates on the table.', "Les assiettes sur la table.")),
    (18, plates(None, 'Mu uku ne. Kawo faranti uku.', 3, 'woman', 'Three people, three plates.', "Trois personnes, trois assiettes.")),
])

A = 'ha-k6a2-'
A2 = topic(A, [
    ('Ina jin yunwa', "I'm hungry", "J'ai faim", '"Ina jin yunwa" = I am feeling hunger.', "« Ina jin yunwa » = je sens la faim."),
    ('Ina jin ƙishirwa', "I'm thirsty", "J'ai soif", None, None),
    ('Na ƙoshi', "I'm full", "J'ai assez mangé", None, None),
    ('Na gaji', "I'm tired", 'Je suis fatigué', None, None),
    ('Ina jin barci', "I'm sleepy", "J'ai sommeil", None, None),
    ('Ina farin ciki', "I'm happy", 'Je suis content', '"Farin ciki" = a white belly: happiness!', "« Farin ciki » = un ventre blanc : le bonheur !"),
], [
    (1, body(None, 'Kana jin yunwa? Taɓa cikinka.', 'belly', 'woman', 'Hungry? Show your belly.', "Tu as faim ? Montre ton ventre.")),
    (5, cook(None, 'Ina jin ƙishirwa. Kawo ruwa.', 'water', 'ugo', ['wood', 'plate', 'salt'], 'Musa is thirsty.', "Musa a soif.")),
    (9, m(None, 'After two plates of tuwo, Musa says:', 'Après deux assiettes de tuwo, Musa dit :', 'Na ƙoshi!', ['Na ƙoshi!', 'Ina jin yunwa!', 'Ƙara mini!', 'Babu!'],
          talk=talk('ugo', 'Kai, na ƙoshi!', True, 'Madalla!'))),
    (13, m(None, 'It is late and your eyes close. What do you say?', 'Il est tard et tes yeux se ferment. Que dis-tu ?', 'Ina jin barci', ['Ina jin barci', 'Na ƙoshi', 'Ina farin ciki', 'Ina jin yunwa'])),
    (17, m(None, 'Amina got a gift: "Ina farin ciki sosai!" How does she feel?', 'Amina a reçu un cadeau : « Ina farin ciki sosai ! » Comment se sent-elle ?', 'Very happy',
           ['Very happy', 'Very hungry', 'Very tired', 'Very sad'], ['Très contente', 'Très affamée', 'Très fatiguée', 'Très triste'], talk=talk('woman', 'Ina farin ciki sosai!', True))),
])

A = 'ha-k6a3-'
A3 = topic(A, [
    ('Tuwo', 'Soft swallow (tuwo)', 'Pâte (tuwo)', None, None),
    ('Miyan kuka', 'Baobab-leaf soup', 'Sauce aux feuilles de baobab', None, None),
    ('Fura da nono', 'Millet balls in fresh milk', 'Boules de mil au lait caillé', '"Fura" = spiced millet balls, crushed into "nono" (soured fresh milk) and drunk: sold by Fulani women.',
     "« Fura » = boules de mil épicées, écrasées dans le « nono » (lait caillé) et bues : vendues par les femmes peules."),
    ('Masa', 'Rice cakes', 'Galettes de riz', None, None),
    ('Ƙosai', 'Bean fritters', 'Beignets de haricots', None, None),
    ('Suya', 'Spiced grilled meat', 'Brochettes épicées', '"Suya" = thin beef on sticks with yaji (pepper-peanut spice), grilled at night by the mai suya.',
     "« Suya » = fines brochettes de bœuf au yaji (épice piment-arachide), grillées le soir par le mai suya."),
    ('Wake', 'Beans', 'Haricots', None, None),
], [
    (1, m(None, 'Inna pounds and stirs rice until it is soft and thick. What will it become?', "Inna pile et remue le riz jusqu'à ce qu'il soit épais. Que va-t-il devenir ?", 'Tuwo',
          ['Tuwo', 'Ƙosai', 'Wake', 'Suya'], ex='Tuwo shinkafa = rice tuwo, shaped by hand and eaten with miya.', exf="Tuwo shinkafa = tuwo de riz, façonné à la main et mangé avec la sauce.")),
    (5, m(None, 'What is drunk in a calabash: millet balls in fresh milk?', 'Que boit-on dans une calebasse : boules de mil dans du lait ?', 'Fura da nono',
          ['Fura da nono', 'Miyan kuka', 'Masa', 'Suya'])),
    (9, m(None, 'Ƙosai is made from...', 'Le ƙosai est fait de...', 'Wake', ['Wake', 'Doya', 'Shinkafa', 'Ƙwai'],
          ex='Ƙosai = ground beans fried into puffs, often eaten in the morning with koko (millet pap).', exf="Ƙosai = haricots moulus frits, souvent le matin avec le koko (bouillie de mil).")),
    (13, cook(None, 'Tuwo ya nuna. Kawo shi.', 'food', 'woman', ['plate', 'salt', 'water'], 'The tuwo is ready.', "Le tuwo est prêt.")),
    (17, m(None, 'Musa asks "Me za mu ci yau?" What does he want to know?', 'Musa demande « Me za mu ci yau ? » Que veut-il savoir ?', 'What we will eat today',
           ['What we will eat today', 'Where we will go', 'Who will cook', 'When school starts'], ['Ce que nous mangerons', 'Où nous irons', 'Qui va cuisiner', "Quand l'école commence"],
           talk=talk('ugo', 'Me za mu ci yau?', False, 'Tuwo!'))),
])

A = 'ha-k6a4-'
A4 = topic(A, [
    ('Karin kumallo', 'Breakfast', 'Petit-déjeuner', '"Karin kumallo" = breaking the morning hunger.', "« Karin kumallo » = casser la faim du matin."),
    ('Abincin rana', 'Lunch', 'Déjeuner', None, None),
    ("Abincin dare", 'Dinner', 'Dîner', None, None),
    ('Koko', 'Millet pap', 'Bouillie de mil', None, None),
    ('Ci', 'Eat', 'Manger', None, None),
    ('Sha', 'Drink', 'Boire', None, None),
], [
    (1, m(None, 'Koko and ƙosai in the morning. Which meal is it?', 'Koko et ƙosai le matin. Quel repas est-ce ?', 'Karin kumallo', ['Karin kumallo', 'Abincin rana', 'Abincin dare', 'Babu'])),
    (5, plates(None, 'Abincin rana ya yi! Mu biyar ne.', 5, 'woman', 'Lunch is ready! Five plates.', "Le déjeuner est prêt ! Cinq assiettes.")),
    (9, cook(None, 'Ka ci abinci? Karɓi abincinka, ka zauna.', 'eat', 'woman', ['sit', 'stand', 'water'], '"Ka ci abinci?" = have you eaten? A caring question.',
             "« Ka ci abinci ? » = as-tu mangé ? Une question attentionnée.")),
    (13, m(None, 'Malam Garba: "Mu ci abincin dare." Which meal?', 'Malam Garba : « Mu ci abincin dare. » Quel repas ?', 'Dinner', ['Dinner', 'Breakfast', 'Lunch', 'A snack'],
           ['Le dîner', 'Le petit-déjeuner', 'Le déjeuner', 'Un goûter'], talk=talk('elder', 'Mu ci abincin dare.'))),
    (17, cook(None, 'Sha ruwa bayan abinci.', 'water', 'ugo', ['salt', 'food', 'wood'], '"Bayan" = after.', "« Bayan » = après.")),
])

A5 = revision('ha-k6a5-', [A1, A2, A3, A4])

A6 = day('ha-k6a6-', [
    (1, m(None, 'Friday dinner: the whole family comes. Inna says "Barka da zuwa!" Amina answers:', 'Dîner du vendredi : toute la famille vient. Inna dit « Barka da zuwa ! » Amina répond :',
          'Yauwa, Inna', ['Yauwa, Inna', 'Sai gobe', 'Na ƙoshi', 'Ban gane ba'], talk=talk('woman', 'Barka da zuwa, yarana!', True, 'Yauwa, Inna!'),
          ex='"Yauwa" = good, OK: a warm answer to a welcome.', exf="« Yauwa » = bien, d'accord : une réponse chaleureuse.")),
    (4, kput(None, 'Sa itace cikin wuta.', 'wood', 'fire', 'woman', [('wood', 'table'), ('pepper', 'fire'), ('plate', 'pot')], 'Wood on the fire.', "Du bois dans le feu.")),
    (7, kput(None, 'Sa barkono da gishiri cikin miya. Barkono da farko.', 'pepper', 'pot', 'woman', [('pepper', 'table'), ('salt', 'fire'), ('wood', 'pot')],
             '"Da farko" = first: the pepper first.', "« Da farko » = d'abord : le piment d'abord.")),
    (10, plates(None, 'Mu shida ne. Kawo faranti shida.', 6, 'woman', 'Six of us.', "Nous sommes six.")),
    (13, cook(None, 'Miyan kuka ta nuna. Kawo ta.', 'food', 'woman', ['water', 'plate', 'salt'], 'The miyan kuka is ready.', "Le miyan kuka est prêt.")),
    (16, cook(None, 'Karɓi abincinka, ka zauna.', 'eat', 'elder', ['stand', 'sit', 'water'], 'Eat with the elders.', "Mange avec les anciens.")),
    (19, m(None, 'After dinner Musa says "Na ƙoshi, na gode Inna!" Why?', 'Après le dîner Musa dit « Na ƙoshi, na gode Inna ! » Pourquoi ?', 'He is full and thanks the cook',
           ['He is full and thanks the cook', 'He is still hungry', 'He wants to sleep', 'He is going out'],
           ['Il est rassasié et remercie la cuisinière', 'Il a encore faim', 'Il veut dormir', 'Il sort'])),
], [A1, A2, A3, A4])

A7 = boss('ha-k6a7-',
          kput('ha-x', 'Jarrabawa ce! Sa gishiri cikin miya.', 'salt', 'pot', 'woman', [('salt', 'table'), ('pepper', 'fire'), ('wood', 'pot')],
               "The cook's test: salt into the soup.", "L'épreuve du cuisinier : le sel dans la sauce."),
          m(None, 'Inna tastes it: "Kai mai girki ne!" What are you?', 'Inna goûte : « Kai mai girki ne ! » Que es-tu ?', 'A cook',
            ['A cook', 'A trader', 'A teacher', 'A drummer'], ['Un cuisinier', 'Un commerçant', 'Un enseignant', 'Un tambourineur'],
            ex='"Mai girki" = a cook (girki = cooking): your title for this stage!', exf="« Mai girki » = un cuisinier (girki = la cuisine) : ton titre !", talk=talk('woman', 'Kai mai girki ne!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('ha-k6a-1', 'Mu dafa miya: cooking with Amina', 'Mu dafa miya : cuisiner avec Amina', A1),
      ('ha-k6a-2', 'Ina jin yunwa: hungry, thirsty, full', 'Ina jin yunwa : faim, soif, rassasié', A2),
      ('ha-k6a-3', 'Abincin Hausa: Hausa food', 'Abincin Hausa : la cuisine haoussa', A3),
      ('ha-k6a-4', 'Safe, rana, dare: meals', 'Safe, rana, dare : les repas', A4),
      ('ha-k6a-5', 'Revision: the kitchen chest', 'Révision : le coffre de la cuisine', A5),
      ('ha-k6a-6', 'Abincin iyali: the family dinner', 'Abincin iyali : le dîner de famille', A6),
      ('ha-k6a-7', "Jarrabawar girki: the cook's test", "Jarrabawar girki : l'épreuve du cuisinier", A7)]

# ══ Section 2: daily routine ═════════════════════════════════════════════════════════════════════════════════
A = 'ha-k6b1-'
B1 = topic(A, [
    ('Farka', 'Wake up', 'Se réveiller', None, None),
    ('Tashi', 'Get up', 'Se lever', None, None),
    ('Yi wanka', 'Bathe', 'Se laver', None, None),
    ('Goge haƙora', 'Brush your teeth', 'Se brosser les dents', None, None),
    ('Sa tufafi', 'Get dressed', "S'habiller", '"Sa tufafi" = put on clothes.', "« Sa tufafi » = mettre ses vêtements."),
    ('Safe', 'Morning', 'Matin', None, None),
], [
    (1, room(None, 'Ka farka! Gari ya waye. Buɗe ƙofa.', 'door', 'closed', 'on', '"Gari ya waye" = the day has dawned. Open the door.', "« Gari ya waye » = le jour s'est levé. Ouvre la porte.")),
    (5, room(None, 'Rana ta fito. Kashe fitila.', 'lamp', 'open', 'on', "The sun is out: put out the lantern.", "Le soleil est levé : éteins la lanterne.")),
    (9, m(None, 'Amina: "Je ka goge haƙoranka, ka yi wanka." What two things?', 'Amina : « Je ka goge haƙoranka, ka yi wanka. » Quelles deux choses ?', 'Brush your teeth and bathe',
          ['Brush your teeth and bathe', 'Eat and sleep', 'Read and write', 'Cook and sell'], ['Brosse-toi les dents et lave-toi', 'Mange et dors', 'Lis et écris', 'Cuisine et vends'],
          talk=talk('woman', 'Je ka goge haƙoranka, ka yi wanka.'))),
    (13, m(None, 'Then you put on your school clothes. Which words?', "Puis tu mets tes habits d'école. Quels mots ?", 'Sa tufafi', ['Sa tufafi', 'Farka', 'Yi barci', 'Ci abinci'])),
    (17, m(None, 'What do you say to Inna in the morning? (squat or kneel!)', "Que dis-tu à Inna le matin ? (accroupi ou à genoux !)", 'Ina kwana, Inna?', ['Ina kwana, Inna?', 'Sai da safe, Inna', 'Barka da yamma, Inna', 'Na ƙoshi, Inna'])),
])

A = 'ha-k6b2-'
B2 = topic(A, [
    ('Share', 'Sweep', 'Balayer', None, None),
    ('Wanke kwanuka', 'Wash the dishes', 'Faire la vaisselle', None, None),
    ('Ɗebo ruwa', 'Fetch water', "Puiser de l'eau", None, None),
    ('Wanke tufafi', 'Wash clothes', 'Laver le linge', None, None),
    ('Aikin gida', 'Housework, chores', 'Tâches ménagères', None, None),
    ('Tsintsiya', 'Broom', 'Balai', '"Tsintsiya" = the broom of bound sticks. "Tsintsiya maɗaurinki ɗaya" = a broom bound as one: unity!',
     "« Tsintsiya » = le balai de tiges liées. « Tsintsiya maɗaurinki ɗaya » = un balai lié en un : l'unité !"),
], [
    (1, m(None, 'Inna gives you a broom: "Share gida." What do you do?', 'Inna te donne un balai : « Share gida. » Que fais-tu ?', 'Sweep the house',
          ['Sweep the house', 'Wash the dishes', 'Fetch water', 'Cook'], ['Balayer la maison', 'Faire la vaisselle', "Puiser de l'eau", 'Cuisiner'])),
    (5, cook(None, 'Ɗebo ruwa, don Allah.', 'water', 'woman', ['wood', 'salt', 'plate'], '"Ɗebo ruwa" = fetch water.', "« Ɗebo ruwa » = puiser de l'eau.")),
    (9, kput(None, 'Wanke faranti, ka sa su a kan tebur.', 'plate', 'table', 'woman', [('plate', 'fire'), ('salt', 'table'), ('wood', 'fire')],
             'Washed plates back on the table.', "Les assiettes lavées sur la table.")),
    (13, m(None, 'Musa is washing his school shirt. Which chore?', "Musa lave sa chemise d'école. Quelle tâche ?", 'Wanke tufafi', ['Wanke tufafi', 'Share', 'Ɗebo ruwa', 'Dafa abinci'])),
    (17, m(None, 'Inna: "Sannu da aiki!" after your chores. You answer:', 'Inna : « Sannu da aiki ! » après tes tâches. Tu réponds :', 'Yauwa, na gode', ['Yauwa, na gode', 'Ban gane ba', 'Ya ƙare', 'Ina so'])),
])

A = 'ha-k6b3-'
B3 = topic(A, [
    ('Ka ci abinci?', 'Have you eaten?', 'As-tu mangé ?', '"Ka ci abinci?" (to a girl: "Kin ci abinci?") is how people show they care.', "« Ka ci abinci ? » (à une fille : « Kin ci abinci ? ») montre qu'on tient à quelqu'un."),
    ('Na ci', 'I have eaten', "J'ai mangé", None, None),
    ('Ban ci ba tukuna', "I haven't eaten yet", "Je n'ai pas encore mangé", None, None),
    ('Tukuna', 'Yet', 'Encore', None, None),
    ('Yanzu', 'Now', 'Maintenant', None, None),
    ('Ɗazu', 'A moment ago', "Tout à l'heure", None, None),
], [
    (1, m(None, 'Inna asks Musa a question when he comes home. What is she asking?', 'Inna pose une question à Musa quand il rentre. Que demande-t-elle ?',
          'Have you eaten?', ['Have you eaten?', 'Where were you?', 'Are you tired?', 'Who is it?'], ['As-tu mangé ?', 'Où étais-tu ?', 'Es-tu fatigué ?', "Qui est-ce ?"],
          talk=talk('woman', 'Musa, ka ci abinci?'))),
    (5, m(None, "He hasn't eaten yet. What does he say?", "Il n'a pas encore mangé. Que dit-il ?", 'Ban ci ba tukuna, Inna', ['Ban ci ba tukuna, Inna', 'Na ci, Inna', 'Na ƙoshi, Inna', 'Babu, Inna'])),
    (9, cook(None, 'Zo ka ci abinci yanzu.', 'eat', 'woman', ['sit', 'stand', 'water'], '"Yanzu" = now. Come and eat.', "« Yanzu » = maintenant. Viens manger.")),
    (13, m(None, 'Amina ate at school ɗazu. What does she answer?', "Amina a mangé à l'école tout à l'heure. Que répond-elle ?", 'Na ci ɗazu, Inna', ['Na ci ɗazu, Inna', 'Ban ci ba tukuna', 'Ina jin yunwa', 'Ba ni da kuɗi'])),
    (17, plates(None, 'Mu huɗu ba mu ci ba tukuna. Kawo faranti huɗu.', 4, 'woman', "Four of us haven't eaten: four plates.", "Quatre n'ont pas mangé : quatre assiettes.")),
])

A = 'ha-k6b4-'
B4 = topic(A, [
    ('Barci', 'Sleep', 'Dormir', None, None),
    ('Sai da safe', 'Good night (until morning)', 'Bonne nuit (à demain)', '"Sai da safe" = until the morning.', "« Sai da safe » = jusqu'au matin."),
    ('Allah ya kai mu', 'May God take us (to morning)', 'Que Dieu nous y mène', None, None),
    ('Gado', 'Bed', 'Lit', None, None),
    ('Dare', 'Night', 'Nuit', None, None),
    ('Mafarki', 'Dream', 'Rêve', None, None),
], [
    (1, room(None, 'Dare ya yi. Rufe ƙofa.', 'door', 'open', 'on', 'Night has come: close the door.', "La nuit est tombée : ferme la porte.")),
    (5, room(None, 'Lokacin barci ya yi. Kashe fitila.', 'lamp', 'closed', 'on', '"Lokacin barci" = time for sleep. Put out the lantern.', "« Lokacin barci » = l'heure de dormir. Éteins la lanterne.")),
    (9, m(None, 'Inna says good night. What does she say?', 'Inna dit bonne nuit. Que dit-elle ?', 'Sai da safe', ['Sai da safe', 'Ina kwana', 'Yaya ciniki', 'A sauka lafiya'],
          talk=talk('woman', 'Sai da safe!', False, 'Allah ya kai mu!'), ex='The answer: "Allah ya kai mu" (may God take us to the morning).', exf="La réponse : « Allah ya kai mu » (que Dieu nous mène au matin).")),
    (13, m(None, 'Musa wakes up laughing: "Na yi mafarki!" What happened?', "Musa se réveille en riant : « Na yi mafarki ! » Que s'est-il passé ?", 'He had a dream',
           ['He had a dream', 'He fell', 'He is hungry', 'He lost his cap'], ['Il a fait un rêve', 'Il est tombé', 'Il a faim', 'Il a perdu son bonnet'])),
    (17, room(None, 'Duhu ya yi. Kunna fitila.', 'lamp', 'closed', 'off', '"Duhu ya yi" = it is dark. "Kunna" = light it.', "« Duhu ya yi » = il fait noir. « Kunna » = allume.")),
])

B5 = revision('ha-k6b5-', [B1, B2, B3, B4])

B6 = day('ha-k6b6-', [
    (1, room(None, 'Ka farka! Buɗe ƙofa.', 'door', 'closed', 'on', 'Morning: open the door.', "Le matin : ouvre la porte.")),
    (4, m(None, 'Greet Inna:', 'Salue Inna :', 'Ina kwana, Inna?', ['Ina kwana, Inna?', 'Sai da safe, Inna', 'Allah ya kai mu', 'Na ƙoshi'])),
    (7, cook(None, 'Ɗebo ruwa kafin ka tafi makaranta.', 'water', 'woman', ['wood', 'salt', 'plate'], 'Fetch water before school.', "Puise de l'eau avant l'école.")),
    (10, m(None, 'After school Inna asks "Ka ci abinci?" You ate already.', "Après l'école Inna demande « Ka ci abinci ? » Tu as déjà mangé.", 'Na ci, Inna',
           ['Na ci, Inna', 'Ban ci ba tukuna, Inna', 'Babu, Inna', 'Ya ƙare, Inna'])),
    (13, kput(None, 'Wanke faranti, ka sa su a kan tebur.', 'plate', 'table', 'woman', [('plate', 'pot'), ('wood', 'table'), ('salt', 'fire')], 'Dishes done.', "La vaisselle est faite.")),
    (16, room(None, 'Dare ya yi. Rufe ƙofa.', 'door', 'open', 'on', 'Night: close the door.', "La nuit : ferme la porte.")),
    (19, room(None, 'Sai da safe! Kashe fitila.', 'lamp', 'closed', 'on', 'Good night: lantern out.', "Bonne nuit : éteins la lanterne.")),
], [B1, B2, B3, B4])

B7 = boss('ha-k6b7-',
          m(None, 'The routine test. What comes first in the morning?', "L'épreuve de la journée. Qu'est-ce qui vient d'abord le matin ?", 'Farka', ['Farka', 'Barci', 'Abincin dare', 'Kashe fitila'],
            talk=talk('woman', 'Jarrabawa ce!', False, 'Madalla!')),
          m(None, 'Inna: "Kai mai ƙwazo ne!" What are you?', 'Inna : « Kai mai ƙwazo ne ! » Que es-tu ?', 'A hard-working child',
            ['A hard-working child', 'A lazy child', 'A sleepy child', 'A lost child'], ['Un enfant travailleur', 'Un enfant paresseux', 'Un enfant endormi', 'Un enfant perdu'],
            ex='"Ƙwazo" = hard work, effort.', exf="« Ƙwazo » = l'ardeur au travail.", talk=talk('woman', 'Kai mai ƙwazo ne!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('ha-k6b-1', 'Farka: the morning', 'Farka : le matin', B1),
      ('ha-k6b-2', 'Aikin gida: chores', 'Aikin gida : les tâches', B2),
      ('ha-k6b-3', 'Ka ci abinci? Have you eaten?', 'Ka ci abinci ? As-tu mangé ?', B3),
      ('ha-k6b-4', 'Sai da safe: bedtime', "Sai da safe : l'heure du coucher", B4),
      ('ha-k6b-5', 'Revision: the routine chest', 'Révision : le coffre de la journée', B5),
      ('ha-k6b-6', 'Rana a gida: a day at home', 'Rana a gida : une journée à la maison', B6),
      ('ha-k6b-7', 'Jarrabawa: the routine test', "Jarrabawa : l'épreuve de la journée", B7)]

# ══ Section 3: around the house ══════════════════════════════════════════════════════════════════════════════
A = 'ha-k6c1-'
C1 = topic(A, [
    ('Cikin gida', 'Inside the house', 'Dans la maison', None, None),
    ('Waje', 'Outside', 'Dehors', None, None),
    ('Tsakar gida', 'Courtyard', 'Cour intérieure', '"Tsakar gida" = the middle of the compound: the open yard inside the walls.', "« Tsakar gida » = le milieu de la concession : la cour à l'intérieur des murs."),
    ('Ɗaki', 'Room', 'Chambre, pièce', None, None),
    ('Ƙofa', 'Door', 'Porte', None, None),
    ('Taga', 'Window', 'Fenêtre', None, None),
], [
    (1, m(None, 'The children play in the tsakar gida. Where are they?', 'Les enfants jouent dans la tsakar gida. Où sont-ils ?', 'In the courtyard', ['In the courtyard', 'In the kitchen', 'At school', 'In bed'],
          ['Dans la cour', 'Dans la cuisine', "À l'école", 'Au lit'])),
    (5, room(None, 'Ku shigo cikin gida! Buɗe ƙofa.', 'door', 'closed', 'on', 'Come inside: open the door.', "Entrez : ouvre la porte.")),
    (9, m(None, 'Inna: "Kada ku yi wasa a waje da dare." What does she mean?', 'Inna : « Kada ku yi wasa a waje da dare. » Que veut-elle dire ?', "Don't play outside at night",
          ["Don't play outside at night", 'Play outside all night', 'Eat outside', 'Sleep in the yard'], ['Ne jouez pas dehors la nuit', 'Jouez dehors toute la nuit', 'Mangez dehors', 'Dormez dans la cour'])),
    (13, m(None, 'Light comes in through the...', 'La lumière entre par la...', 'Taga', ['Taga', 'Ƙofa', 'Tukunya', 'Jaka'])),
    (17, room(None, 'Wannan ɗakina ne. Rufe ƙofa.', 'door', 'open', 'off', '"Wannan ɗakina ne" = this is my room.', "« Wannan ɗakina ne » = voici ma chambre.")),
])

A = 'ha-k6c2-'
C2 = topic(A, [
    ('Kujera', 'Chair', 'Chaise', None, None),
    ('Gado', 'Bed', 'Lit', None, None),
    ('Tebur', 'Table', 'Table', None, None),
    ('Tabarma', 'Woven mat', 'Natte', None, None),
    ('Fitila', 'Lantern, lamp', 'Lanterne', None, None),
    ('Benci', 'Bench', 'Banc', None, None),
], [
    (1, room(None, 'Don Allah, kunna fitila.', 'lamp', 'closed', 'off', '"Fitila" = lantern. Light it.', "« Fitila » = lanterne. Allume-la.")),
    (5, m(None, 'Grandma sits on the floor on a woven...', "Grand-mère s'assoit par terre sur une...", 'Tabarma', ['Tabarma', 'Kujera', 'Gado', 'Taga'], ex='Tabarma = a woven mat.', exf="Tabarma = une natte tissée.")),
    (9, put(None, 'Sa burodi a kan tebur.', 'bread', 'shelf', 'woman', [('bread', 'basket'), ('soap', 'shelf'), ('rice', 'bench')], 'Bread on the table.', "Le pain sur la table.")),
    (13, m(None, 'Where do you sleep?', 'Où dors-tu ?', 'A kan gado', ['A kan gado', 'A kan tebur', 'Cikin tukunya', 'A ƙarƙashin kujera'])),
    (17, put(None, 'Sa shinkafa a ƙarƙashin benci.', 'rice', 'bench', 'ugo', [('rice', 'shelf'), ('sugar', 'bench'), ('eggs', 'basket')], 'Rice under the bench.', "Le riz sous le banc.")),
])

A = 'ha-k6c3-'
C3 = topic(A, [
    ('Akuya', 'Goat', 'Chèvre', None, None),
    ('Kaza', 'Chicken', 'Poule', None, None),
    ('Kare', 'Dog', 'Chien', None, None),
    ('Mage', 'Cat', 'Chat', None, None),
    ('Tunkiya', 'Sheep', 'Mouton', None, None),
    ('Dabba', 'Animal', 'Animal', None, None),
    ('Gizo', 'Spider (Gizo of the tales)', 'Araignée (Gizo des contes)', '"Gizo" = the spider, the trickster of Hausa folk tales, with his wife Ƙoƙi.',
     "« Gizo » = l'araignée, le rusé des contes haoussa, avec sa femme Ƙoƙi."),
], [
    (1, m(None, "A goat walks into the yard eating Inna's vegetables! What is it?", "Une chèvre entre dans la cour et mange les légumes d'Inna ! Qu'est-ce que c'est ?", 'Akuya',
          ['Akuya', 'Kaza', 'Kare', 'Mage'], talk=talk('woman', 'Kai! Wannan akuya!', False, 'Madalla!'))),
    (5, m(None, 'Which animal lays eggs (ƙwai)?', 'Quel animal pond des œufs (ƙwai) ?', 'Kaza', ['Kaza', 'Kare', 'Akuya', 'Mage'])),
    (9, m(None, 'Which animal guards the house and barks?', 'Quel animal garde la maison et aboie ?', 'Kare', ['Kare', 'Mage', 'Tunkiya', 'Gizo'])),
    (13, m(None, 'Who is the clever trickster in Hausa stories?', 'Qui est le rusé des contes haoussa ?', 'Gizo', ['Gizo', 'Kare', 'Kaza', 'Akuya'])),
    (17, ty(None, 'Type "cat" in Hausa.', 'Écris « chat » en haoussa.', 'Mage', accept=['Kyanwa'])),
])

A = 'ha-k6c4-'
C4 = topic(A, [
    ('Ina ... yake?', 'Where is ...?', 'Où est ... ?', None, None),
    ('Gefe', 'Side, beside', 'Côté, à côté', None, None),
    ('Gaban', 'In front of', 'Devant', None, None),
    ('Bayan', 'Behind; after', 'Derrière ; après', None, None),
    ('A kan', 'On', 'Sur', None, None),
    ('A ƙarƙashin', 'Under', 'Sous', None, None),
], [
    (1, m(None, 'Musa: "Ina hulata take?" It is under the chair.', 'Musa : « Ina hulata take ? » Il est sous la chaise.', 'Tana ƙarƙashin kujera',
          ['Tana ƙarƙashin kujera', 'Tana kan kujera', 'Tana cikin tukunya', 'Tana waje'], talk=talk('ugo', 'Ina hulata take?', False, 'Na gode!'),
          ex='"Hula" is feminine, so "take" and "tana".', exf="« Hula » est féminin, donc « take » et « tana ».")),
    (5, put(None, 'Sa ƙwai cikin kwando.', 'eggs', 'basket', 'woman', [('eggs', 'shelf'), ('bread', 'basket'), ('oil', 'bench')], 'Eggs in the basket.', "Les œufs dans le panier.")),
    (9, m(None, 'The cat sleeps behind the house. Which word?', 'Le chat dort derrière la maison. Quel mot ?', 'Bayan', ['Bayan', 'Gaban', 'A kan', 'Cikin'])),
    (13, put(None, 'Sa man ja a ƙarƙashin benci.', 'oil', 'bench', 'elder', [('oil', 'basket'), ('soap', 'bench'), ('sugar', 'shelf')], 'Oil under the bench.', "L'huile sous le banc.")),
    (17, m(None, 'The goat stands in front of the door. Which word?', 'La chèvre est devant la porte. Quel mot ?', 'Gaban', ['Gaban', 'Bayan', 'A ƙarƙashin', 'Gefe'])),
])

C5 = revision('ha-k6c5-', [C1, C2, C3, C4])

C6 = day('ha-k6c6-', [
    (1, room(None, 'Ina kwana! Buɗe ƙofa, mu ga tsakar gida.', 'door', 'closed', 'on', 'Open up to see the courtyard.', "Ouvre pour voir la cour.")),
    (4, m(None, 'The chickens are out. Amina shouts "Kaji sun fita!" What happened?', "Les poules sont sorties. Amina crie « Kaji sun fita ! » Que s'est-il passé ?", 'The chickens got out',
          ['The chickens got out', 'The dog is sleeping', 'The goat is eating', 'The cat is lost'], ['Les poules sont sorties', 'Le chien dort', 'La chèvre mange', 'Le chat est perdu'],
          ex='"Kaji" = chickens (plural of kaza).', exf="« Kaji » = des poules (pluriel de kaza).")),
    (7, put(None, 'Sa ƙwan kaza cikin kwando.', 'eggs', 'basket', 'woman', [('eggs', 'bench'), ('bread', 'shelf'), ('rice', 'basket')], 'Collect the eggs.', "Ramasse les œufs.")),
    (10, m(None, 'Where is Inna? "Tana ɗakin girki." Where?', 'Où est Inna ? « Tana ɗakin girki. » Où ?', 'In the kitchen', ['In the kitchen', 'In the yard', 'At the market', 'At school'],
           ['Dans la cuisine', 'Dans la cour', 'Au marché', "À l'école"])),
    (13, kput(None, 'Sa itace cikin wuta.', 'wood', 'fire', 'woman', [('wood', 'table'), ('salt', 'pot'), ('plate', 'fire')], 'Help Inna: wood on the fire.', "Aide Inna : du bois dans le feu.")),
    (16, m(None, 'Gizo the spider is under the bench! Where?', "Gizo l'araignée est sous le banc ! Où ?", 'A ƙarƙashin benci', ['A ƙarƙashin benci', 'A kan benci', 'Cikin tukunya', 'Waje'])),
    (19, room(None, 'Dare ya yi. Kashe fitila.', 'lamp', 'closed', 'on', 'Night: lantern out.', "La nuit : éteins la lanterne.")),
], [C1, C2, C3, C4])

C7 = boss('ha-k6c7-',
          m(None, 'The house test. "Ina mage take?" The cat is on the bed.', "L'épreuve de la maison. « Ina mage take ? » Le chat est sur le lit.", 'Tana kan gado',
            ['Tana kan gado', 'Tana ƙarƙashin gado', 'Tana waje', 'Tana cikin tukunya'], talk=talk('woman', 'Ina mage take?', False, 'Madalla!')),
          m(None, 'Inna: "Ka san gidan nan kamar tafin hannunka!" What does she mean?', 'Inna : « Ka san gidan nan kamar tafin hannunka ! » Que veut-elle dire ?', 'You know this house very well',
            ['You know this house very well', 'Your hands are dirty', 'You must leave', 'You are lost'], ['Tu connais très bien cette maison', 'Tes mains sont sales', 'Tu dois partir', 'Tu es perdu'],
            ex='"Like the palm of your hand": very, very well.', exf="« Comme la paume de ta main » : très, très bien.", talk=talk('woman', 'Ka san gidan nan!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('ha-k6c-1', 'Cikin gida da waje: inside and outside', 'Cikin gida da waje : dedans et dehors', C1),
      ('ha-k6c-2', 'Kujera da gado: furniture', 'Kujera da gado : les meubles', C2),
      ('ha-k6c-3', 'Dabbobi: animals at home', 'Dabbobi : les animaux de la maison', C3),
      ('ha-k6c-4', 'Ina yake? Where things are', 'Ina yake ? Où sont les choses', C4),
      ('ha-k6c-5', 'Revision: the house chest', 'Révision : le coffre de la maison', C5),
      ('ha-k6c-6', 'Tsakar gida: a day in the compound', 'Tsakar gida : une journée dans la cour', C6),
      ('ha-k6c-7', 'Jarrabawar gida: the house test', "Jarrabawar gida : l'épreuve de la maison", C7)]

if __name__ == '__main__':
    hk.write(START, END, 6, {1: S1, 2: S2, 3: S3})
