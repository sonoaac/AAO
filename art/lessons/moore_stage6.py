"""Mooré stage 6, Ma sɛgl roogo (Ma's kitchen): 3 sections x 7 lessons (12/17, notes/moore-plan.md).
Mirrors IGBO / SOMALI stage 6 slot for slot:
  1 Cooking (put things in the sauce / the fire / on the table, hungry / thirsty / full, Burkina food, meals)
  2 Daily routine (waking in Rasmata's room, chores, Fo rɩɩme?, bedtime)
  3 Around the house (inside / outside, the yard, furniture, animals, where things are)
Scenes: kitchen (put mode + counting plates), body (belly, mouth), Rasmata's room, the shop shelves (on / in / under).
Food: sagbo (tô) with zẽedo (sauce), zom koom (the welcome drink of flour and water), samsa (bean fritters), bɛnga, nanguri, alkam.
Run AFTER moore_stage5.py:  python art/lessons/moore_stage6.py      (sources: notes/moore-dictionary-check.md; native review)"""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


lk, l3, l4, l5 = load('lk', 'moore_kit.py'), load('l3', 'moore_stage3.py'), load('l4', 'moore_stage4.py'), load('l5', 'moore_stage5.py')
m, ty, talk, room, WHO = lk.m, lk.ty, lk.talk, lk.room, lk.WHO
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
cook, count, put, body = l3.cook, l3.count, l4.put, l5.body
START, END = '  // >>> stage-6 (art/lessons/moore_stage6.py)', '  // <<< stage-6'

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
A = 'mo-k6a1-'
A1 = topic(A, [
    ('Dʋge', 'Cook', 'Cuisiner', '"Dʋge" = cook, boil: the dictionary has "n na n dʋg zẽedo" = to cook a sauce.', "« Dʋge » = cuire, bouillir : le dictionnaire a « n na n dʋg zẽedo » = pour préparer une sauce."),
    ('Bugum', 'Fire, light', 'Feu, lumière', None, None),
    ('Rʋko', 'Cooking pot', 'Marmite', 'The dictionary: "Pibl rʋkã" = cover the cooking pot.', "Le dictionnaire : « Pibl rʋkã » = couvre la marmite."),
    ('Lenge', 'Stir', 'Remuer', None, None),
    ('Zẽedo', 'Sauce', 'Sauce', '"Zẽedo" = the sauce eaten with sagbo: baobab leaf, okra, groundnut.', "« Zẽedo » = la sauce qu'on mange avec le sagbo : feuilles de baobab, gombo, arachide."),
    ('Taablã zugu', 'On the table', 'Sur la table', None, None),
], [
    (1, m(None, "Rasmata is in Ma's kitchen: \"Wa tɩ d dʋg rɩɩbo!\" What does she say?", "Rasmata est dans la cuisine de Ma : « Wa tɩ d dʋg rɩɩbo ! » Que dit-elle ?", "Come, let's cook!",
          ["Come, let's cook!", "Come, let's go to school!", "Come, let's dance!", "Come, let's sleep!"],
          ['Viens, cuisinons !', "Viens, allons à l'école !", 'Viens, dansons !', 'Viens, dormons !'],
          talk=talk('woman', 'Wa tɩ d dʋg rɩɩbo!', True, 'N-ye!'))),
    (3, kput(None, 'Ning raado bugmã pʋgẽ.', 'wood', 'fire', 'woman', [('wood', 'pot'), ('salt', 'fire'), ('plate', 'table')],
             '"Bugmã pʋgẽ" = in the fire.', "« Bugmã pʋgẽ » = dans le feu.")),
    (6, kput(None, 'Ning yamsem zẽedã pʋgẽ.', 'salt', 'pot', 'woman', [('salt', 'fire'), ('pepper', 'pot'), ('salt', 'table')],
             'The dictionary: "A ninga zẽedã yamsem" = she put salt in the sauce.', "Le dictionnaire : « A ninga zẽedã yamsem » = elle a mis du sel dans la sauce.")),
    (9, kput(None, 'Ning kipare zẽedã pʋgẽ.', 'pepper', 'pot', 'woman', [('pepper', 'fire'), ('salt', 'pot'), ('wood', 'fire')], 'Pepper into the sauce.', "Le piment dans la sauce.")),
    (12, m(None, 'Ma says "Leng zẽedã." What do you do?', 'Ma dit « Leng zẽedã. » Que fais-tu ?', 'Stir the sauce',
           ['Stir the sauce', 'Drink the sauce', 'Throw the sauce', 'Sell the sauce'], ['Remuer la sauce', 'Boire la sauce', 'Jeter la sauce', 'Vendre la sauce'])),
    (15, kput(None, 'Ning laasã taablã zugu.', 'plate', 'table', 'woman', [('plate', 'fire'), ('salt', 'table'), ('pepper', 'table')], 'Plates on the table.', "Les assiettes sur la table.")),
    (18, plates(None, 'Tõnd yaa a tãabo. Wa ne laas a tãabo.', 3, 'woman', 'Three people, three plates ("laas a tãabo").', "Trois personnes, trois assiettes (« laas a tãabo »).")),
])

A = 'mo-k6a2-'
A2 = topic(A, [
    ('Ko-yũud n tar-m', 'I am thirsty', "J'ai soif", '"Ko-yũudu" = thirst (stage 2): thirst has me, like "Kom n tar-m".', "« Ko-yũudu » = la soif (étape 2) : la soif me tient, comme « Kom n tar-m »."),
    ('M rɩɩme n tɩge', 'I ate and I am full', "J'ai mangé, je suis rassasié", 'The dictionary: "A rɩɩme n tɩge" = he ate and is full.', "Le dictionnaire : « A rɩɩme n tɩge » = il a mangé et il est rassasié."),
    ('Tɩge', 'Be full', 'Être rassasié', None, None),
    ('Kom', 'Hunger', 'Faim', None, None),
    ('Rɩ', 'Eat', 'Manger', None, None),
    ('Yũ', 'Drink', 'Boire', None, None),
], [
    (1, m(None, 'Noaga holds his belly: "Kom n tar-m!" What does he need?', 'Noaga se tient le ventre : « Kom n tar-m ! » De quoi a-t-il besoin ?', 'Food',
          ['Food', 'Water', 'Sleep', 'Money'], ['De la nourriture', "De l'eau", 'Dormir', "De l'argent"], talk=talk('ugo', 'Kom n tar-m!', False))),
    (5, cook(None, 'Ko-yũud n tar-m. Wa ne koom.', 'water', 'ugo', ['wood', 'plate', 'sit'], '"Ko-yũud n tar-m" = I am thirsty.', "« Ko-yũud n tar-m » = j'ai soif.")),
    (9, body(None, 'Fo tɩgame? Wilg-m f pʋga.', 'belly', 'woman', '"Fo tɩgame?" = are you full? Show your belly.', "« Fo tɩgame ? » = tu es rassasié ? Montre ton ventre.")),
    (13, m(None, 'Ma offers more sagbo. You are full. What do you say?', 'Ma propose encore du sagbo. Tu es rassasié. Que dis-tu ?', 'Ayo, m rɩɩme n tɩge, barka',
           ['Ayo, m rɩɩme n tɩge, barka', 'N-ye, kom n tar-m', 'Ko-yũud n tar-m', 'M tadgame'])),
    (17, ty(None, 'Say you are hungry.', 'Dis que tu as faim.', 'Kom n tar-m')),
])

A = 'mo-k6a3-'
A3 = topic(A, [
    ('Sagbo', 'To, millet paste', 'Tô, pâte de mil', '"Sagbo" = tô: a firm paste of millet or maize flour, eaten every day with a sauce.', "« Sagbo » = le tô : une pâte ferme de farine de mil ou de maïs, mangée chaque jour avec une sauce."),
    ('Zom koom', 'Flour water drink', 'Eau farinée', '"Zom koom" = water with millet flour: the dictionary calls it the traditional welcome drink.', "« Zom koom » = de l'eau avec de la farine de mil : le dictionnaire l'appelle la boisson de bienvenue."),
    ('Samsa', 'Bean fritters', 'Beignets de haricot', '"Samsa" = small fried bean fritters sold hot by the road in the morning.', "« Samsa » = petits beignets de haricot frits, vendus chauds au bord de la route le matin."),
    ('Bɛnga', 'Beans', 'Haricots', None, None),
    ('Nanguri', 'Groundnuts', 'Arachides', None, None),
    ('Alkam', 'White rice', 'Riz blanc', None, None),
], [
    (1, m(None, 'Ma stirs millet flour into boiling water until it is a firm paste, eaten with sauce every day. Which dish is it?', 'Ma remue la farine de mil dans l\'eau bouillante jusqu\'à une pâte ferme, mangée chaque jour avec la sauce. Quel plat ?', 'Sagbo',
          ['Sagbo', 'Samsa', 'Zom koom', 'Alkam'], ex='"Sagbo" with zẽedo: the everyday meal of the Moaaga family.', exf="« Sagbo » avec le zẽedo : le repas de tous les jours de la famille moaaga.")),
    (5, m(None, 'A guest arrives. You offer the welcome drink of water and flour. Which one?', 'Un invité arrive. Tu offres la boisson de bienvenue, de l\'eau et de la farine. Laquelle ?', 'Zom koom', ['Zom koom', 'Sagbo', 'Samsa', 'Bɛnga'])),
    (9, cook(None, 'Rɩɩbã bɩɩme. Wa ne.', 'food', 'woman', ['plate', 'wood', 'pepper'], 'The food is cooked: bring it.', "Le repas est cuit : apporte-le.")),
    (13, m(None, 'Small fried bean fritters, sold hot in the morning. What are they?', "De petits beignets de haricot frits, vendus chauds le matin. Qu'est-ce que c'est ?", 'Samsa',
           ['Samsa', 'Sagbo', 'Alkam', 'Zom koom'])),
    (17, m(None, '"Nanguri" are …?', '« Nanguri », ce sont … ?', 'Groundnuts', ['Groundnuts', 'Beans', 'Fish', 'Pepper'], ['Des arachides', 'Des haricots', 'Du poisson', 'Du piment'])),
])

A = 'mo-k6a4-'
A4 = topic(A, [
    ('No-soaka', 'Breakfast', 'Petit-déjeuner', None, None),
    ('Wĩndg rɩɩbo', 'Lunch', 'Déjeuner', '"Wĩndg rɩɩbo" = the midday meal ("wĩndga" = midday, "rɩɩbo" = food).', "« Wĩndg rɩɩbo » = le repas de midi (« wĩndga » = midi, « rɩɩbo » = nourriture)."),
    ('Zaab rɩɩbo', 'Dinner', 'Dîner', '"Zaabre" = evening: the evening meal, often sagbo again.', "« Zaabre » = soir : le repas du soir, souvent encore du sagbo."),
    ('Rɩɩbo', 'Food', 'Nourriture', None, None),
    ('Wa tɩ d rɩ', "Let's eat", 'Mangeons', None, None),
    ('Soke noore', 'Eat breakfast', 'Prendre le petit-déjeuner', 'The dictionary: "M sokda m noore" = I am eating my breakfast.', "Le dictionnaire : « M sokda m noore » = je prends mon petit-déjeuner."),
], [
    (1, m(None, 'Early morning, Rasmata eats samsa before school. Which meal is it?', "Tôt le matin, Rasmata mange des samsa avant l'école. Quel repas ?", 'No-soaka',
          ['No-soaka', 'Wĩndg rɩɩbo', 'Zaab rɩɩbo', 'Barka'])),
    (5, plates(None, 'Wĩndg rɩɩbã bɩɩme! Tõnd yaa a nu.', 5, 'woman', 'Lunch is ready! Five plates.', "Le déjeuner est prêt ! Cinq assiettes.")),
    (9, m(None, 'Someone walks past while you eat. Burkina custom: what do you say?', "Quelqu'un passe pendant que tu manges. La coutume au Burkina : que dis-tu ?", 'Wa tɩ d rɩ',
          ['Wa tɩ d rɩ', 'Kẽng yiri', 'M rɩɩme n tɩge', 'Kẽng ne laafɩ'], ex='You invite a passer-by to share the food; a guest is always welcome at the bowl.',
          exf="On invite un passant à partager le repas ; un invité est toujours le bienvenu au plat.")),
    (13, cook(None, 'Zaab rɩɩbã bɩɩme. Wa n rɩ!', 'eat', 'woman', ['sit', 'stand', 'water'], 'Dinner is ready: take it and sit.', "Le dîner est prêt : prends-le et assieds-toi.")),
    (17, ty(None, "Say \"let's eat\".", 'Dis « mangeons ».', 'Wa tɩ d rɩ')),
])

A5 = revision('mo-k6a5-', [A1, A2, A3, A4])

A6 = day('mo-k6a6-', [
    (1, m(None, 'Sunday: the whole family comes. Ma: "Rũndã d na n dʋg sagbo ne zẽedo!" What will you cook?', 'Dimanche : toute la famille vient. Ma : « Rũndã d na n dʋg sagbo ne zẽedo ! » Que vas-tu cuisiner ?',
          'Millet paste and sauce', ['Millet paste and sauce', 'Bread and tea', 'Only meat', 'Bean fritters'], ['Du tô et de la sauce', 'Du pain et du thé', 'Seulement de la viande', 'Des beignets de haricot'])),
    (4, kput(None, 'Ning raado bugmã pʋgẽ.', 'wood', 'fire', 'woman', [('wood', 'table'), ('pepper', 'fire'), ('plate', 'pot')], 'Wood in the fire.', "Du bois dans le feu.")),
    (7, kput(None, 'Ning kipare zẽedã pʋgẽ.', 'pepper', 'pot', 'woman', [('pepper', 'table'), ('salt', 'fire'), ('wood', 'pot')], 'Pepper into the sauce.', "Le piment dans la sauce.")),
    (10, plates(None, 'Tõnd yaa a yoobe. Wa ne laas a yoobe.', 6, 'woman', 'Six of us.', "Nous sommes six.")),
    (13, cook(None, 'Rɩɩbã bɩɩme. Wa ne.', 'food', 'woman', ['plate', 'wood', 'pepper'], 'Bring the food.', "Apporte le repas.")),
    (16, m(None, 'After the meal Yaaba says "M rɩɩme n tɩge, barka Wẽnnaam!" What does it mean?', 'Après le repas Yaaba dit « M rɩɩme n tɩge, barka Wẽnnaam ! » Que veut-il dire ?', 'I am full, thank God',
           ['I am full, thank God', 'I am hungry', 'I am tired', 'I am sick'], ["J'ai assez mangé, Dieu merci", "J'ai faim", 'Je suis fatigué', 'Je suis malade'])),
], [A1, A2, A3, A4])

A7 = boss('mo-k6a7-',
          kput(None, 'Mak! Ning yamsem zẽedã pʋgẽ.', 'salt', 'pot', 'woman', [('salt', 'table'), ('pepper', 'fire'), ('wood', 'pot')],
               "Ma's test (mak = try): salt into the sauce.", "L'épreuve de Ma (mak = essaie) : le sel dans la sauce."),
          m(None, 'Ma tastes: "Fo mii dʋgre!" What does she say?', 'Ma goûte : « Fo mii dʋgre ! » Que dit-elle ?', 'You know how to cook!',
            ['You know how to cook!', 'You know how to trade!', 'You know how to drum!', 'You are a guest!'], ['Tu sais cuisiner !', 'Tu sais faire du commerce !', 'Tu sais jouer du tambour !', 'Tu es un invité !'],
            ex='"Dʋgre" = cooking: your title for this stage!', exf="« Dʋgre » = la cuisine : ton titre !", talk=talk('woman', 'Fo mii dʋgre!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('mo-k6a-1', 'Wa tɩ d dʋg! Cooking with Ma', 'Wa tɩ d dʋg ! Cuisiner avec Ma', A1),
      ('mo-k6a-2', 'Kom n tar-m: hungry, thirsty, full', 'Kom n tar-m : faim, soif, rassasié', A2),
      ('mo-k6a-3', 'Sagbo, zom koom, samsa: Burkina food', 'Sagbo, zom koom, samsa : la cuisine du Burkina', A3),
      ('mo-k6a-4', 'No-soaka to zaab rɩɩbo: meals', 'Du no-soaka au zaab rɩɩbo : les repas', A4),
      ('mo-k6a-5', 'Revision: the kitchen chest', 'Révision : le coffre de la cuisine', A5),
      ('mo-k6a-6', 'Sunday family dinner', 'Le dîner du dimanche', A6),
      ('mo-k6a-7', "Ma's cooking test", "L'épreuve de cuisine de Ma", A7)]

# ══ Section 2: daily routine ══
A = 'mo-k6b1-'
B1 = topic(A, [
    ('Neke', 'Wake up', 'Réveille-toi', 'The dictionary: "A gũsame n neke" = he slept and woke up.', "Le dictionnaire : « A gũsame n neke » = il a dormi et s'est réveillé."),
    ('Yibeoogo', 'Morning', 'Matin', None, None),
    ('Fɩtla', 'Oil lamp', 'Lampe à pétrole', None, None),
    ('Kiis fɩtlã', 'Put out the lamp', 'Éteins la lampe', '"Kiise" = put out: the dictionary has "Kiis bugmã" = put out the fire.', "« Kiise » = éteindre : le dictionnaire a « Kiis bugmã » = éteins le feu."),
    ('Pak kʋlengã', 'Open the door', 'Ouvre la porte', None, None),
    ('Kʋlenga', 'Door', 'Porte', None, None),
], [
    (1, m(None, 'Ma knocks: "Rasmata, neke!" What does she want?', 'Ma frappe : « Rasmata, neke ! » Que veut-elle ?', 'Rasmata to wake up',
          ['Rasmata to wake up', 'Rasmata to sleep', 'Rasmata to cook', 'Rasmata to leave'], ['Que Rasmata se réveille', 'Que Rasmata dorme', 'Que Rasmata cuisine', 'Que Rasmata parte'])),
    (4, room(None, 'Ne y yibeoogo! Kiis fɩtlã.', 'lamp', 'closed', 'on', 'Good morning: put out the lamp.', "Bonjour : éteins la lampe.")),
    (8, room(None, 'Pak kʋlengã.', 'door', 'closed', 'off', 'Open the door for the morning air.', "Ouvre la porte pour l'air du matin.")),
    (12, m(None, 'Rasmata greets Ma in the morning. Which greeting?', 'Rasmata salue Ma le matin. Quelle salutation ?', 'Ne y yibeoogo, Ma',
           ['Ne y yibeoogo, Ma', 'Ne y yʋngo, Ma', 'Kẽng ne laafɩ, Ma', 'Ne y zaabre, Ma'])),
    (16, ty(None, 'Say "wake up".', 'Dis « réveille-toi ».', 'Neke')),
])

A = 'mo-k6b2-'
B2 = topic(A, [
    ('So koom', 'Bathe, wash', 'Se laver', None, None),
    ('Yẽn sẽsdga', 'Toothbrush', 'Brosse à dents', '"Yẽna" = teeth: many people still clean them with a chewing stick from the neem tree.', "« Yẽna » = les dents : beaucoup les nettoient encore avec un bâtonnet de neem."),
    ('Pɩɩge', 'Sweep', 'Balayer', 'The dictionary: "A pɩɩgda roogã" = she is sweeping the room.', "Le dictionnaire : « A pɩɩgda roogã » = elle balaie la chambre."),
    ('Ning f fuugu', 'Put on your clothes', 'Mets tes habits', '"Ning fuugu" = dress (dictionary): put on the clothes.', "« Ning fuugu » = habiller (dictionnaire) : mettre les habits."),
    ('Yẽna', 'Teeth', 'Dents', None, None),
    ('Tʋʋmde', 'Work, chore', 'Travail, corvée', None, None),
], [
    (1, m(None, 'First thing in the morning, Noaga takes the broom: "M pɩɩgda zakã." What is he doing?', 'Tôt le matin, Noaga prend le balai : « M pɩɩgda zakã. » Que fait-il ?', 'Sweeping the yard',
          ['Sweeping the yard', 'Bathing', 'Eating', 'Sleeping'], ['Il balaie la cour', 'Il se lave', 'Il mange', 'Il dort'],
          ex='Children sweep the compound (zaka) before school.', exf="Les enfants balaient la cour (zaka) avant l'école.")),
    (5, m(None, 'Ma: "Kẽng n so koom!" What should you do?', 'Ma : « Kẽng n so koom ! » Que dois-tu faire ?', 'Go and bathe', ['Go and bathe', 'Go to sleep', 'Go to school', 'Go and eat'],
          ['Aller te laver', 'Aller dormir', "Aller à l'école", 'Aller manger'])),
    (9, cook(None, 'Wa ne koom.', 'water', 'woman', ['wood', 'plate', 'sit'], 'Fetch water: bring the water.', "Va chercher de l'eau : apporte l'eau.")),
    (13, body(None, 'Wilg-m f yẽna.', 'mouth', 'woman', 'Clean teeth? Show me your teeth: the mouth.', "Dents propres ? Montre-moi tes dents : la bouche.")),
    (17, m(None, 'Before school you put on your uniform. Which words?', "Avant l'école tu mets ton uniforme. Quels mots ?", 'Ning f fuugu', ['Ning f fuugu', 'Pɩɩge', 'So koom', 'Neke'])),
])

A = 'mo-k6b3-'
B3 = topic(A, [
    ('Fo rɩɩme?', 'Have you eaten?', 'As-tu mangé ?', '"Fo rɩɩme?" = have you eaten? An everyday sign of care.', "« Fo rɩɩme ? » = as-tu mangé ? Un signe d'attention de tous les jours."),
    ('M rɩɩme', 'I have eaten', "J'ai mangé", None, None),
    ('M ka rɩ ye', 'I have not eaten', "Je n'ai pas mangé", '"Ka … ye" = not.', "« Ka … ye » = ne … pas."),
    ('M na n gũs', 'I am going to sleep', 'Je vais dormir', '"Gũsi" = sleep; "na n" = will.', "« Gũsi » = dormir ; « na n » = va."),
    ('Gõeem', 'Sleep, slumber', 'Sommeil', None, None),
    ('Zãmsdo', 'Dream', 'Rêve', None, None),
], [
    (1, m(None, 'Noaga comes home from school. Ma asks "Fo rɩɩme?" What does she want to know?', "Noaga rentre de l'école. Ma demande « Fo rɩɩme ? » Que veut-elle savoir ?", 'If he has eaten',
          ['If he has eaten', 'If he has slept', 'If he has money', 'If he is sick'], ["S'il a mangé", "S'il a dormi", "S'il a de l'argent", "S'il est malade"],
          talk=talk('woman', 'Fo rɩɩme?', False, 'Ayo, m ka rɩ ye!'))),
    (5, m(None, 'You ate at school. What do you answer?', "Tu as mangé à l'école. Que réponds-tu ?", 'N-ye, m rɩɩme', ['N-ye, m rɩɩme', 'Ayo, m ka rɩ ye', 'M na n gũs', 'Kom n tar-m'])),
    (9, cook(None, 'Fo ka rɩ ye? Wa n rɩ!', 'eat', 'woman', ['sit', 'stand', 'water'], 'Not eaten? Come and eat!', "Pas mangé ? Viens manger !")),
    (13, m(None, 'Rasmata yawns: "M tadgame, m na n gũs." What does she want?', 'Rasmata bâille : « M tadgame, m na n gũs. » Que veut-elle ?', 'To sleep',
           ['To sleep', 'To eat', 'To dance', 'To shop'], ['Dormir', 'Manger', 'Danser', 'Faire des courses'])),
    (17, ty(None, 'Say you have eaten.', 'Dis que tu as mangé.', 'M rɩɩme')),
])

A = 'mo-k6b4-'
B4 = topic(A, [
    ('Wẽnd na kõ-d yʋ-sõngo', 'Good night', 'Bonne nuit', 'From the dictionary: "may God give us a good night".', "Du dictionnaire : « que Dieu nous donne une bonne nuit »."),
    ('Kosg fɩtlã', 'Light the lamp', 'Allume la lampe', '"Kosge" = light, kindle.', "« Kosge » = allumer."),
    ('Pag kʋlengã', 'Close the door', 'Ferme la porte', '"Page" = close; "pake" = open.', "« Page » = fermer ; « pake » = ouvrir."),
    ('Yʋngo', 'Night', 'Nuit', None, None),
    ('Gaosgo', 'Bed', 'Lit', None, None),
    ('Gũsi', 'Sleep', 'Dormir', None, None),
], [
    (1, room(None, 'Yʋngo watame. Kosg fɩtlã.', 'lamp', 'open', 'off', 'Night is coming: light the lamp.', "La nuit arrive : allume la lampe.")),
    (5, room(None, 'Pag kʋlengã.', 'door', 'open', 'on', 'Close the door for the night.', "Ferme la porte pour la nuit.")),
    (9, m(None, 'Ma goes to bed. What do you say?', 'Ma va se coucher. Que dis-tu ?', 'Wẽnd na kõ-d yʋ-sõngo', ['Wẽnd na kõ-d yʋ-sõngo', 'Ne y yibeoogo', 'Kẽng ne laafɩ', 'Wa tɩ d rɩ'],
          talk=talk('woman', 'M na n gũs.', False, 'Wẽnd na kõ-d yʋ-sõngo!'))),
    (13, room(None, 'Kiis fɩtlã, gũsi.', 'lamp', 'closed', 'on', 'Lamp out and sleep.', "Éteins la lampe et dors.")),
    (17, m(None, 'Where do you sleep?', 'Où dors-tu ?', 'Gaosgo', ['Gaosgo', 'Rʋko', 'Raaga', 'Bugum'], ex='"Gaosgo" = a bed on posts.', exf="« Gaosgo » = un lit sur piquets.")),
])

B5 = revision('mo-k6b5-', [B1, B2, B3, B4])

B6 = day('mo-k6b6-', [
    (1, room(None, 'Rasmata, neke! Kiis fɩtlã.', 'lamp', 'closed', 'on', 'Morning: lamp out.', "Le matin : éteins la lampe.")),
    (4, room(None, 'Pak kʋlengã.', 'door', 'closed', 'off', 'Open the door.', "Ouvre la porte.")),
    (7, cook(None, 'Wa ne koom.', 'water', 'woman', ['wood', 'plate', 'sit'], 'Fetch water.', "Va chercher de l'eau.")),
    (10, m(None, 'After school: "Fo rɩɩme?" You have not eaten. You say:', "Après l'école : « Fo rɩɩme ? » Tu n'as pas mangé. Tu dis :", 'Ayo, m ka rɩ ye',
           ['Ayo, m ka rɩ ye', 'N-ye, m rɩɩme', 'M rɩɩme n tɩge', 'Wẽnd na kõ-d yʋ-sõngo'])),
    (13, cook(None, 'Wa n rɩ!', 'eat', 'woman', ['sit', 'stand', 'water'], 'Come and eat.', "Viens manger.")),
    (16, room(None, 'Yʋngo watame. Pag kʋlengã.', 'door', 'open', 'on', 'Night: close the door.', "La nuit : ferme la porte.")),
], [B1, B2, B3, B4])

B7 = boss('mo-k6b7-',
          m(None, 'The routine test. Put the day in order: wake up, bathe, eat, sleep.', "L'épreuve de la routine. Mets la journée dans l'ordre : réveil, toilette, repas, sommeil.",
            'Neke, so koom, rɩ, gũsi', ['Neke, so koom, rɩ, gũsi', 'Gũsi, rɩ, so koom, neke', 'Rɩ, gũsi, neke, so koom', 'So koom, gũsi, neke, rɩ'],
            talk=talk('woman', 'Wilg-m!', False)),
          m(None, 'Ma: "Fo maanda bũmb fãa sõama!" What does she say?', 'Ma : « Fo maanda bũmb fãa sõama ! » Que dit-elle ?', 'You do everything well!',
            ['You do everything well!', 'You are dirty!', 'You are late!', 'Go to sleep!'], ['Tu fais tout bien !', 'Tu es sale !', 'Tu es en retard !', 'Va dormir !'],
            talk=talk('woman', 'Fo maanda bũmb fãa sõama!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('mo-k6b-1', 'Neke! Ne y yibeoogo: waking up', 'Neke ! Ne y yibeoogo : le réveil', B1),
      ('mo-k6b-2', 'So koom, pɩɩge: morning chores', 'So koom, pɩɩge : les corvées du matin', B2),
      ('mo-k6b-3', 'Fo rɩɩme? After school', "Fo rɩɩme ? Après l'école", B3),
      ('mo-k6b-4', 'Wẽnd na kõ-d yʋ-sõngo: bedtime', 'Wẽnd na kõ-d yʋ-sõngo : le coucher', B4),
      ('mo-k6b-5', 'Revision: the routine chest', 'Révision : le coffre de la routine', B5),
      ('mo-k6b-6', "A day in Rasmata's house", 'Une journée chez Rasmata', B6),
      ('mo-k6b-7', 'The routine test', "L'épreuve de la routine", B7)]

# ══ Section 3: around the house ══
A = 'mo-k6c1-'
C1 = topic(A, [
    ('Zaka', 'Compound, home', 'Concession, maison', '"Zaka" = the family compound: round and square houses around one yard, inside a wall.', "« Zaka » = la concession familiale : cases rondes et carrées autour d'une cour, dans un mur."),
    ('Zakã pʋga', 'Inside the house', 'Dans la maison', 'The dictionary: "A kẽe zakã pʋga" = he went into the house.', "Le dictionnaire : « A kẽe zakã pʋga » = il est entré dans la maison."),
    ('Yɩnga', 'Outside', 'Dehors', None, None),
    ('Sɩmande', 'Front yard', 'Cour de devant', '"Sɩmande" = the yard in front of the house, where people sit in the evening.', "« Sɩmande » = la cour devant la maison, où l'on s'assoit le soir."),
    ('Roogo', 'Room, hut', 'Chambre, case', None, None),
    ('Gãaga', 'Sleeping place', 'Couchette', None, None),
], [
    (1, m(None, 'Round and square houses stand around one yard, inside a wall. What is it called?', 'Des cases rondes et carrées autour d\'une cour, dans un mur. Comment ça se dit ?', 'Zaka',
          ['Zaka', 'Gaosgo', 'Kʋlenga', 'Fɩtla'])),
    (5, m(None, 'It is raining. Ma: "Kẽ zakã pʋga!" Where should you go?', 'Il pleut. Ma : « Kẽ zakã pʋga ! » Où dois-tu aller ?', 'Inside', ['Inside', 'Outside', 'To the market', 'To school'],
          ['Dedans', 'Dehors', 'Au marché', "À l'école"])),
    (9, m(None, 'The children play … (outside)', 'Les enfants jouent … (dehors)', 'Yɩnga', ['Yɩnga', 'Zakã pʋga', 'Gaosgo', 'Rʋko'])),
    (13, room(None, 'Yi yɩnga n reem. Pak kʋlengã.', 'door', 'closed', 'on', '"Yi" = go out: open the door and go out to play.', "« Yi » = sortir : ouvre la porte et sors jouer.")),
    (17, m(None, 'In the evening the family sits in front of the house. Where?', 'Le soir la famille s\'assoit devant la maison. Où ?', 'Sɩmande', ['Sɩmande', 'Rʋko', 'Raaga', 'Bugum'])),
])

A = 'mo-k6c2-'
C2 = topic(A, [
    ('Goeele', 'Chair, stool, bench', 'Chaise, tabouret, banc', None, None),
    ('Taable', 'Table', 'Table', None, None),
    ('Gũndgu', 'Basket', 'Panier', None, None),
    ('Peem-lɛɛga', 'Window', 'Fenêtre', None, None),
    ('Pilga', 'Small mat', 'Petite natte', None, None),
    ('Yaabã goeele', "Grandfather's seat", 'Le siège de grand-père', 'The best seat is kept for the oldest person.', "Le meilleur siège est gardé pour le plus âgé."),
], [
    (2, m(None, 'Yaaba comes in. The best seat is free. Who sits there?', "Yaaba entre. Le meilleur siège est libre. Qui s'y assoit ?", 'Yaaba, the elder',
          ['Yaaba, the elder', 'The youngest child', 'Nobody ever', 'The goat'], ["Yaaba, l'ancien", 'Le plus jeune', 'Jamais personne', 'La chèvre'])),
    (6, put(None, 'Ning safãndã taablã zugu.', 'soap', 'shelf', 'woman', [('soap', 'basket'), ('bread', 'shelf'), ('soap', 'bench')], 'Soap on the table.', "Le savon sur la table.")),
    (10, put(None, 'Ning burã gũndgã pʋgẽ.', 'bread', 'basket', 'woman', [('bread', 'shelf'), ('eggs', 'basket'), ('bread', 'bench')], 'Bread in the basket.', "Le pain dans le panier.")),
    (14, m(None, 'Rasmata looks out at the rain. What does she open?', "Rasmata regarde la pluie dehors. Qu'ouvre-t-elle ?", 'Peem-lɛɛga', ['Peem-lɛɛga', 'Rʋko', 'Gaosgo', 'Goeele'])),
    (18, put(None, 'Ning kaamã goeelã tẽngre.', 'oil', 'bench', 'elder', [('oil', 'shelf'), ('oil', 'basket'), ('rice', 'bench')], 'Oil under the bench.', "L'huile sous le banc.")),
])

A = 'mo-k6c3-'
C3 = topic(A, [
    ('Bʋʋga', 'Goat', 'Chèvre', None, None),
    ('Noaaga', 'Chicken', 'Poule', None, None),
    ('Baaga', 'Dog', 'Chien', None, None),
    ('Yũuga', 'Cat', 'Chat', None, None),
    ('Naafo', 'Cow, ox', 'Vache, bœuf', '"Naafo" = cattle: herders take them far into the bush in the dry season.', "« Naafo » = les bovins : les éleveurs les mènent loin en brousse en saison sèche."),
    ('Soaamba', 'Hare', 'Lièvre', '"Soaamba" = the hare, the clever one of many Mooré tales.', "« Soaamba » = le lièvre, le malin de beaucoup de contes mooré."),
], [
    (1, m(None, 'Which animal says "meh" in the yard?', 'Quel animal fait « mêê » dans la cour ?', 'Bʋʋga', ['Bʋʋga', 'Noaaga', 'Baaga', 'Yũuga'])),
    (5, m(None, 'Herders take the niisi far into the bush for grass and water. What are they?', "Les éleveurs mènent les niisi loin en brousse pour l'herbe et l'eau. Que sont-ils ?", 'Cattle',
          ['Cattle', 'Goats', 'Cats', 'Chickens'], ['Des bovins', 'Des chèvres', 'Des chats', 'Des poules'], ex='"Niisi" = the plural of naafo.', exf="« Niisi » = le pluriel de naafo.")),
    (9, m(None, 'Which animal is the clever one in many Mooré tales?', 'Quel animal est le malin de beaucoup de contes mooré ?', 'Soaamba', ['Soaamba', 'Baaga', 'Naafo', 'Noaaga'])),
    (13, m(None, 'The baaga guards the house. What is it?', "Le baaga garde la maison. Qu'est-ce que c'est ?", 'Dog', ['Dog', 'Cat', 'Hare', 'Goat'],
           ['Chien', 'Chat', 'Lièvre', 'Chèvre'])),
    (17, ty(None, 'Type "cat" in Mooré.', 'Écris « chat » en mooré.', 'Yũuga')),
])

A = 'mo-k6c4-'
C4 = topic(A, [
    ('A bee yɛ?', 'Where is it?', 'Où est-ce ?', '"Bee" = is (somewhere); "yɛ" = where.', "« Bee » = être (quelque part) ; « yɛ » = où."),
    ('A bee taablã zugu', 'It is on the table', "C'est sur la table", None, None),
    ('A bee gũndgã pʋgẽ', 'It is in the basket', "C'est dans le panier", None, None),
    ('A bee goeelã tẽngre', 'It is under the chair', "C'est sous la chaise", None, None),
    ('Tẽngre', 'Under, below', 'Sous, en bas', None, None),
    ('Yɛ', 'Where', 'Où', None, None),
], [
    (1, m(None, 'Ma: "M fɩtlã bee yɛ?" It is on the table. What do you say?', 'Ma : « M fɩtlã bee yɛ ? » Elle est sur la table. Que dis-tu ?', 'A bee taablã zugu',
          ['A bee taablã zugu', 'A bee gũndgã pʋgẽ', 'A bee goeelã tẽngre', 'A yaa zãrga'], talk=talk('woman', 'M fɩtlã bee yɛ?', False))),
    (5, put(None, 'Ning gellã gũndgã pʋgẽ.', 'eggs', 'basket', 'woman', [('eggs', 'shelf'), ('sugar', 'basket'), ('eggs', 'bench')], 'Eggs in the basket.', "Les œufs dans le panier.")),
    (9, m(None, 'The cat sleeps under the chair. Which is right?', 'Le chat dort sous la chaise. Lequel est juste ?', 'Yũugã gũsda goeelã tẽngre',
          ['Yũugã gũsda goeelã tẽngre', 'Yũugã gũsda taablã zugu', 'Yũugã gũsda gũndgã pʋgẽ', 'Yũugã bee raaga'])),
    (13, put(None, 'Ning sʋkrã goeelã tẽngre.', 'sugar', 'bench', 'woman', [('sugar', 'shelf'), ('sugar', 'basket'), ('soap', 'bench')], 'Sugar under the bench.', "Le sucre sous le banc.")),
    (17, m(None, 'Ma cannot find the soap. It is in the basket. Tell her.', 'Ma ne trouve pas le savon. Il est dans le panier. Dis-le-lui.', 'A bee gũndgã pʋgẽ',
           ['A bee gũndgã pʋgẽ', 'A bee taablã zugu', 'A bee goeelã tẽngre', 'A ka be ye'])),
])

C5 = revision('mo-k6c5-', [C1, C2, C3, C4])

C6 = day('mo-k6c6-', [
    (1, m(None, 'Saturday cleaning! Ma: "Pɩɩg zakã." Where do you sweep?', 'Ménage du samedi ! Ma : « Pɩɩg zakã. » Où balaies-tu ?', 'The yard', ['The yard', 'The road', 'The market', 'The school'],
          ['La cour', 'La route', 'Le marché', "L'école"])),
    (4, put(None, 'Ning burã taablã zugu.', 'bread', 'shelf', 'woman', [('bread', 'basket'), ('eggs', 'shelf'), ('bread', 'bench')], 'Bread on the table.', "Le pain sur la table.")),
    (7, m(None, 'The goat came into the house! Where must it go?', 'La chèvre est entrée dans la maison ! Où doit-elle aller ?', 'Yɩnga', ['Yɩnga', 'Zakã pʋga', 'Gaosgo', 'Rʋko'])),
    (10, room(None, 'Pak kʋlengã, bʋʋgã yi.', 'door', 'closed', 'on', 'Open the door so the goat goes out ("yi" = go out).', "Ouvre la porte pour que la chèvre sorte (« yi » = sortir).")),
    (13, put(None, 'Ning kaamã goeelã tẽngre.', 'oil', 'bench', 'woman', [('oil', 'shelf'), ('oil', 'basket'), ('rice', 'bench')], 'Oil under the bench.', "L'huile sous le banc.")),
    (16, m(None, 'Clean house! Ma: "Fo maana sõama!" You answer:', 'Maison propre ! Ma : « Fo maana sõama ! » Tu réponds :', 'Barka', ['Barka', 'A bee yɛ?', 'Kom n tar-m', 'M na n gũs'])),
], [C1, C2, C3, C4])

C7 = boss('mo-k6c7-',
          m(None, 'The house test. Ma cannot find the salt. It is in the basket. Tell her.', "L'épreuve de la maison. Ma ne trouve pas le sel. Il est dans le panier. Dis-le-lui.",
            'A bee gũndgã pʋgẽ', ['A bee gũndgã pʋgẽ', 'A bee taablã zugu', 'A bee goeelã tẽngre', 'A bee yɩnga'],
            talk=talk('woman', 'Yamsem bee yɛ?', False)),
          m(None, 'Ma: "Fo mii zakã sõama!" What does she say?', 'Ma : « Fo mii zakã sõama ! » Que dit-elle ?', 'You know this house well!',
            ['You know this house well!', 'You are lost!', 'Go outside!', 'Feed the goat!'], ['Tu connais bien cette maison !', 'Tu es perdu !', 'Va dehors !', 'Nourris la chèvre !'],
            talk=talk('woman', 'Fo mii zakã sõama!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('mo-k6c-1', 'Zakã pʋga, yɩnga: inside and outside', 'Zakã pʋga, yɩnga : dedans et dehors', C1),
      ('mo-k6c-2', 'Goeele, taable: furniture', 'Goeele, taable : les meubles', C2),
      ('mo-k6c-3', 'Bʋʋga, naafo, soaamba: animals', 'Bʋʋga, naafo, soaamba : les animaux', C3),
      ('mo-k6c-4', 'A bee yɛ? Where things are', 'A bee yɛ ? Où sont les choses', C4),
      ('mo-k6c-5', 'Revision: the house chest', 'Révision : le coffre de la maison', C5),
      ('mo-k6c-6', 'Saturday cleaning', 'Le ménage du samedi', C6),
      ('mo-k6c-7', 'The house test', "L'épreuve de la maison", C7)]

if __name__ == '__main__':
    lk.write(START, END, 6, {1: S1, 2: S2, 3: S3})
