"""Igbo stage 6 "Usekwu: Nne's kitchen" (12/09, user: "ok lets complete igbo lessons its the blueprint").
You cook with Adaeze in the usekwu (ActStage.tsx scene 'kitchen', art/blender/igbo_kitchen.py): put the salt and
pepper IN the soup, the wood IN the fire, the plates ON the table (put mode), bring water, count plates, eat.
Plus hungry / thirsty / tired / full (scene 'body' for the belly), Igbo foods and the three meals.
7 lessons: cooking, feelings, Igbo food, meals, revision chest, family dinner, the cook's test (title Osi Nri).
Written between the markers below (after stage 5).   Re-run:  python art/lessons/igbo_stage6.py
Native review needed for every Igbo line."""
import importlib.util, json, random
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('s5', HERE / 'igbo_stage5.py')
s5 = importlib.util.module_from_spec(spec); spec.loader.exec_module(s5)
s4, s3 = s5.s4, s5.s4.s3
m, ty, TS, talk, WHO, body = s5.m, s5.ty, s5.TS, s5.talk, s5.WHO, s5.body
cook, count, sell = s3.cook, s3.count, s3.sell
START, END = '  // >>> stage-6 lessons (art/lessons/igbo_stage6.py)', '  // <<< stage-6 lessons'
AFTER = s5.END

# labels must match KITCHEN_PLACES + the put actions in src/features/lessons/ActStage.tsx
KITEM = {'wood': ('the firewood', 'le bois'), 'salt': ('the salt', 'le sel'), 'pepper': ('the pepper', 'le piment'),
         'plate': ('the plates', 'les assiettes')}
KPLACE = {'pot': ('in the soup', 'dans la soupe'), 'fire': ('in the fire', 'dans le feu'), 'table': ('on the table', 'sur la table')}


def kput(i, line, prop, place, npc, others, ex, exf):
    """`npc` says where a thing goes in the kitchen: tap the thing, then the place."""
    pairs = [(prop, place)] + others
    assert len(set(pairs)) == 4, i
    lab = [(f'Put {KITEM[a][0]} {KPLACE[b][0]}', f'Mets {KITEM[a][1]} {KPLACE[b][1]}') for a, b in pairs]
    order = sorted(range(4), key=lambda k: (list(KITEM).index(pairs[k][0]), list(KPLACE).index(pairs[k][1])))
    who = WHO[npc]
    return m(i, f'Do what {who} says: "{line}"', f'Fais ce que dit {who} : « {line} »', lab[0][0],
             [lab[k][0] for k in order], [lab[k][1] for k in order], lab[0][1], ex, exf,
             act={'scene': 'kitchen', 'line': line, 'npc': npc, 'put': True})


def plates(i, line, n, npc, ex, exf):
    return count(i, line, n, npc, 'plate', ex, exf, scene='kitchen')


# ── Lesson 1: Isi nri, cooking with Adaeze ─────────────────────────────────────────────────────────────
A = 'ig-s6a-'
L1 = [
    m(A+'q1', 'Adaeze is in the usekwu (kitchen). What does she say?', "Adaeze est dans l'usekwu (la cuisine). Que dit-elle ?", "Come, let's cook soup!",
      ["Come, let's cook soup!", "Come, let's go to school!", "Come, let's dance!", "Come, let's sleep!"],
      ['Viens, faisons la soupe !', "Viens, allons à l'école !", 'Viens, dansons !', 'Viens, dormons !'],
      ex='"Bịa" = come, "ka anyị sie" = let us cook, "ofe" = soup.', exf='« Bịa » = viens, « ka anyị sie » = cuisinons, « ofe » = soupe.',
      talk=talk('ada', 'Bịa, ka anyị sie ofe!', True)),
    kput(A+'q2', "Tinye nkụ n'ọkụ.", 'wood', 'fire', 'woman', [('wood', 'pot'), ('salt', 'fire'), ('plate', 'table')],
         '"Tinye" = put, "nkụ" = firewood, "n\'ọkụ" = in the fire. Tap the wood, then the fire.',
         '« Tinye » = mets, « nkụ » = bois, « n\'ọkụ » = dans le feu. Touche le bois, puis le feu.'),
    m(A+'q3', 'What does "sie" mean?', 'Que veut dire « sie » ?', 'cook', ['cook', 'eat', 'bring', 'wash'], ['cuisine (cuire)', 'mange', 'apporte', 'lave'],
      ex='"Sie" = cook. "Sie ofe" = cook soup.', exf='« Sie » = cuisine, fais cuire. « Sie ofe » = fais la soupe.'),
    kput(A+'q4', "Tinye nnu n'ofe.", 'salt', 'pot', 'woman', [('salt', 'fire'), ('pepper', 'pot'), ('salt', 'table')],
         '"Nnu" = salt, "n\'ofe" = in the soup: the pot on the fire.', '« Nnu » = sel, « n\'ofe » = dans la soupe : la marmite sur le feu.'),
    m(A+'q5', 'What is "ofe"?', 'Que veut dire « ofe » ?', 'soup', ['soup', 'firewood', 'water', 'plate'], ['soupe', 'bois de chauffe', 'eau', 'assiette'],
      ex='"Ofe" = soup, "ọkụ" = fire. Don\'t mix them up in the kitchen!', exf='« Ofe » = soupe, « ọkụ » = feu. Ne les mélange pas !'),
    kput(A+'q6', "Tinye ose n'ofe, biko.", 'pepper', 'pot', 'woman', [('pepper', 'fire'), ('salt', 'pot'), ('wood', 'fire')],
         '"Ose" = pepper: into the soup.', '« Ose » = piment : dans la soupe.'),
    m(A+'q7', 'What is "nkụ"?', 'Que veut dire « nkụ » ?', 'firewood', ['firewood', 'salt', 'soup', 'pepper'], ['bois de chauffe', 'sel', 'soupe', 'piment']),
    cook(A+'q8', 'Weta mmiri, biko.', 'water', 'woman', ['salt', 'pepper', 'plate'],
         'The soup needs water: bring the cup from the udu.', "La soupe a besoin d'eau : apporte la tasse de l'udu."),
    ty(A+'q9', 'Type "soup" in Igbo', 'Écris « soupe » en igbo', 'ofe'),
    kput(A+'q10', "Tinye efere n'elu tebụl.", 'plate', 'table', 'woman', [('plate', 'pot'), ('wood', 'table'), ('pepper', 'table')],
         '"Efere" = plates, "n\'elu tebụl" = on the table: the low table by your stool.', '« Efere » = assiettes, « n\'elu tebụl » = sur la table : la table basse.'),
    m(A+'q11', 'What does "tinye" mean?', 'Que veut dire « tinye » ?', 'put', ['put', 'take', 'bring', 'cook'], ['mets', 'prends', 'apporte', 'cuisine']),
    m(A+'q12', 'What does "Nri esiela!" mean?', 'Que veut dire « Nri esiela ! » ?', 'The food is ready!',
      ['The food is ready!', 'The food is cold!', 'The food is finished!', 'The food is far!'],
      ['Le repas est prêt !', 'Le repas est froid !', 'Le repas est fini !', 'Le repas est loin !'],
      ex='"Esiela" = has cooked, is cooked: the food is ready.', exf='« Esiela » = a cuit, est cuit : le repas est prêt.'),
    cook(A+'q13', 'Nri esiela! Weta efere.', 'plate', 'woman', ['wood', 'water', 'salt'],
         'The food is ready: bring the plates.', 'Le repas est prêt : apporte les assiettes.'),
    kput(A+'q14', "Tinye ose n'ọkụ? Mba! Tinye ose n'ofe.", 'pepper', 'pot', 'woman', [('pepper', 'fire'), ('wood', 'pot'), ('pepper', 'table')],
         'Listen to the end: "Mba!" = no! The pepper goes in the soup, not the fire.', 'Écoute jusqu\'au bout : « Mba ! » = non ! Le piment va dans la soupe, pas dans le feu.'),
    ty(A+'q15', 'Type "fire" in Igbo', 'Écris « feu » en igbo', 'ọkụ', accept=['oku']),
    kput(A+'q16', "Tinye nkụ ọzọ n'ọkụ.", 'wood', 'fire', 'woman', [('wood', 'table'), ('salt', 'pot'), ('plate', 'fire')],
         '"Ọzọ" = another, more: more wood on the fire.', '« Ọzọ » = encore : encore du bois dans le feu.'),
    m(A+'q17', 'What goes IN the soup?', 'Que met-on DANS la soupe ?', 'nnu', ['nnu', 'nkụ', 'efere', 'iko'],
      ex='Salt (nnu) goes in the soup. Firewood (nkụ) goes in the fire.', exf='Le sel (nnu) va dans la soupe. Le bois (nkụ) va dans le feu.'),
    plates(A+'q18', 'Weta efere atọ.', 3, 'woman', '"Efere atọ" = three plates: one for Adaeze, one for Ugo, one for you.',
           '« Efere atọ » = trois assiettes : pour Adaeze, pour Ugo, pour toi.'),
    cook(A+'q19', 'Nri esiela! Were ya, rie.', 'eat', 'woman', ['plate', 'stand', 'water'],
         '"Were ya" = take it, "rie" = eat. Take the food and sit down.', '« Were ya » = prends-le, « rie » = mange. Prends le repas et assieds-toi.', held=['food']),
    m(A+'q20', 'Adaeze tastes your soup. What does she say?', 'Adaeze goûte ta soupe. Que dit-elle ?', 'Thank you! You know how to cook!',
      ['Thank you! You know how to cook!', 'Sorry! The soup is cold!', 'Go home! It is night!', 'Welcome to school!'],
      ['Merci ! Tu sais cuisiner !', 'Pardon ! La soupe est froide !', "Rentre ! C'est la nuit !", "Bienvenue à l'école !"],
      ex='"Ị ma" = you know, "isi nri" = cooking (to cook food).', exf='« Ị ma » = tu sais, « isi nri » = cuisiner.',
      talk=talk('ada', 'Daalụ! Ị ma isi nri!', True)),
]

# ── Lesson 2: Agụụ na-agụ m: hungry, thirsty, tired, full ────────────────────────────────────────────────
F = 'ig-s6b-'
L2 = [
    m(F+'q1', 'Ugo runs into the kitchen. What does he say?', 'Ugo entre en courant dans la cuisine. Que dit-il ?', "I'm hungry!",
      ["I'm hungry!", "I'm thirsty!", "I'm tired!", "I'm full!"], ["J'ai faim !", "J'ai soif !", 'Je suis fatigué !', "J'ai bien mangé !"],
      ex='"Agụụ na-agụ m" = hunger is "biting" me: I\'m hungry.', exf='« Agụụ na-agụ m » = la faim me « mord » : j\'ai faim.',
      talk=talk('ugo', 'Agụụ na-agụ m!')),
    cook(F+'q2', 'Agụụ na-agụ m. Weta nri, biko.', 'food', 'ugo', ['water', 'plate', 'wood'],
         'Hungry Ugo: bring him the food.', 'Ugo a faim : apporte-lui le repas.'),
    m(F+'q3', 'What does "Akpịrị na-akpọ m nkụ" mean?', 'Que veut dire « Akpịrị na-akpọ m nkụ » ?', "I'm thirsty",
      ["I'm thirsty", "I'm hungry", "I'm tired", "I'm full"], ["J'ai soif", "J'ai faim", 'Je suis fatigué', "J'ai bien mangé"],
      ex='"Akpịrị" = throat, "na-akpọ nkụ" = is drying: my throat is dry.', exf='« Akpịrị » = gorge, « na-akpọ nkụ » = sèche : ma gorge est sèche.'),
    cook(F+'q4', 'Akpịrị na-akpọ m nkụ.', 'water', 'elder', ['food', 'salt', 'plate'],
         'Thirsty: he needs water. "Nkụ" here = dry (and it is also firewood!).', 'Soif : il lui faut de l\'eau. « Nkụ » ici = sec (c\'est aussi le bois !).'),
    m(F+'q5', 'What does "Ike gwụrụ m" mean?', 'Que veut dire « Ike gwụrụ m » ?', "I'm tired",
      ["I'm tired", "I'm hungry", "I'm thirsty", "I'm happy"], ['Je suis fatigué', "J'ai faim", "J'ai soif", 'Je suis content'],
      ex='"Ike" = strength, "gwụrụ" = is finished: my strength is finished.', exf='« Ike » = force, « gwụrụ » = est fini : ma force est finie.'),
    cook(F+'q6', 'Ike gwụrụ gị? Nọdụ ala.', 'sit', 'woman', ['stand', 'wood', 'plate'],
         '"Ike gwụrụ gị?" = are you tired? Sit down on your stool.', '« Ike gwụrụ gị ? » = tu es fatigué ? Assieds-toi.'),
    m(F+'q7', 'What does "Afọ m juru" mean?', 'Que veut dire « Afọ m juru » ?', "I'm full",
      ["I'm full", "I'm hungry", "I'm tired", "I'm thirsty"], ["J'ai bien mangé", "J'ai faim", 'Je suis fatigué', "J'ai soif"],
      ex='"Afọ m" = my belly, "juru" = is full.', exf='« Afọ m » = mon ventre, « juru » = est plein.'),
    body(F+'q8', 'Afọ m juru! Metụ afọ gị aka.', 'belly', 'ugo', 'Ugo pats his belly: "afọ" = belly. Touch yours!',
         'Ugo tape son ventre : « afọ » = ventre. Touche le tien !'),
    ty(F+'q9', 'Type "I\'m hungry" in Igbo', 'Écris « J\'ai faim » en igbo', 'Agụụ na-agụ m', accept=['Aguu na-agu m', 'Aguu na agu m']),
    m(F+'q10', 'Ugo ate three plates. What does he say?', 'Ugo a mangé trois assiettes. Que dit-il ?', 'Afọ m juru!',
      ['Afọ m juru!', 'Agụụ na-agụ m!', 'Akpịrị na-akpọ m nkụ!', 'Ike gwụrụ m!']),
    cook(F+'q11', 'Agụụ na-agụ gị? Were nri, rie!', 'eat', 'woman', ['plate', 'stand', 'water'],
         '"Agụụ na-agụ gị?" = are you hungry? Take the food and sit to eat.', '« Agụụ na-agụ gị ? » = tu as faim ? Prends le repas et assieds-toi.', held=['food']),
    m(F+'q12', 'What does "Agụụ na-agụ gị?" mean?', 'Que veut dire « Agụụ na-agụ gị ? » ?', 'Are you hungry?',
      ['Are you hungry?', 'Are you thirsty?', 'Are you tired?', 'Are you full?'], ['Tu as faim ?', 'Tu as soif ?', 'Tu es fatigué ?', 'Tu as bien mangé ?'],
      ex='"m" = me, "gị" = you: "Agụụ na-agụ m" (I\'m hungry), "Agụụ na-agụ gị?" (are you hungry?).',
      exf='« m » = moi, « gị » = toi : « Agụụ na-agụ m » (j\'ai faim), « Agụụ na-agụ gị ? » (tu as faim ?).'),
    cook(F+'q13', 'Ike gwụrụ m. Bilie, biko.', 'stand', 'elder', ['sit', 'water', 'plate'],
         'The elder is tired: get up and give him your stool. Tap yourself to stand.', "L'ancien est fatigué : lève-toi et donne-lui ton tabouret.", seated=True),
    m(F+'q14', 'Adaeze asks "Agụụ na-agụ gị?" You just ate. What do you say?', 'Adaeze demande « Agụụ na-agụ gị ? ». Tu viens de manger. Que réponds-tu ?',
      'Mba, afọ m juru.', ['Mba, afọ m juru.', 'Ee, agụụ na-agụ m.', 'Ee, ike gwụrụ m.', 'Mba, akpịrị na-akpọ m nkụ.'],
      ex='"Mba" = no, "afọ m juru" = I\'m full.', exf='« Mba » = non, « afọ m juru » = j\'ai bien mangé.'),
    ty(F+'q15', 'Type "water" in Igbo', 'Écris « eau » en igbo', 'mmiri'),
    cook(F+'q16', 'Akpịrị na-akpọ m nkụ! Weta mmiri.', 'water', 'ugo', ['food', 'wood', 'pepper'],
         'Pepper soup makes Ugo thirsty: bring water.', "La soupe pimentée donne soif à Ugo : apporte de l'eau."),
    m(F+'q17', 'In "Agụụ na-agụ gị?", what is "gị"?', 'Dans « Agụụ na-agụ gị ? », que veut dire « gị » ?', 'you', ['you', 'me', 'us', 'them'], ['toi', 'moi', 'nous', 'eux']),
    body(F+'q18', 'Agụụ na-agụ m! Metụ afọ gị aka.', 'belly', 'woman', 'Hunger lives in the belly: "afọ".', 'La faim est dans le ventre : « afọ ».'),
    m(F+'q19', 'What does "Ọ dị ụtọ!" mean?', 'Que veut dire « Ọ dị ụtọ ! » ?', "It's tasty!", ["It's tasty!", "It's bitter!", "It's cold!", "It's far!"],
      ["C'est bon !", "C'est amer !", "C'est froid !", "C'est loin !"], ex='"Ụtọ" = sweet, tasty, pleasant.', exf='« Ụtọ » = sucré, bon, agréable.'),
    m(F+'q20', 'Ugo finishes his food. What does he say?', 'Ugo finit son repas. Que dit-il ?', "This food is tasty! I'm full.",
      ["This food is tasty! I'm full.", "This food is cold! I'm hungry.", "This soup is bitter! I'm tired.", 'This water is hot! Bring more.'],
      ["Ce repas est bon ! J'ai bien mangé.", "Ce repas est froid ! J'ai faim.", 'Cette soupe est amère ! Je suis fatigué.', "Cette eau est chaude ! Apporte-en encore."],
      talk=talk('ugo', 'Nri a dị ụtọ! Afọ m juru.', True)),
]

# ── Lesson 3: Nri Igbo, Igbo food ─────────────────────────────────────────────────────────────────────────
N = 'ig-s6c-'
L3 = [
    m(N+'q1', 'Adaeze tells you what we cook today. What is it?', "Adaeze te dit ce qu'on cuisine aujourd'hui. C'est quoi ?", 'Bitterleaf soup',
      ['Bitterleaf soup', 'Fried rice', 'Bean cakes', 'Roast corn'], ['La soupe aux feuilles amères', 'Du riz frit', 'Des beignets de haricots', 'Du maïs grillé'],
      ex='"Taa" = today, "anyị ga-esi" = we will cook, "ofe onugbu" = bitterleaf soup.', exf='« Taa » = aujourd\'hui, « anyị ga-esi » = nous allons cuisiner, « ofe onugbu » = soupe aux feuilles amères.',
      talk=talk('ada', 'Taa, anyị ga-esi ofe onugbu!', True)),
    m(N+'q2', 'What is "onugbu"?', 'Que veut dire « onugbu » ?', 'bitterleaf', ['bitterleaf', 'pepper', 'salt', 'palm oil'], ['feuille amère', 'piment', 'sel', "huile de palme"],
      ex='Onugbu = bitterleaf: washed many times, then cooked in ofe onugbu, the famous Igbo soup.', exf='Onugbu = feuille amère : lavée plusieurs fois, puis cuite dans l\'ofe onugbu, la célèbre soupe igbo.'),
    kput(N+'q3', "Tinye ose n'ofe onugbu.", 'pepper', 'pot', 'woman', [('pepper', 'table'), ('salt', 'fire'), ('wood', 'pot')],
         'Pepper into the bitterleaf soup.', 'Le piment dans la soupe aux feuilles amères.'),
    m(N+'q4', 'What is "akpụ"?', 'Que veut dire « akpụ » ?', 'fufu (cassava)', ['fufu (cassava)', 'rice', 'bread', 'beans'], ['foufou (manioc)', 'riz', 'pain', 'haricots'],
      ex='Akpụ = fufu made from cassava: you eat it with soup, with your hand.', exf='Akpụ = foufou de manioc : on le mange avec la soupe, à la main.'),
    m(N+'q5', 'What is "akara"?', 'Que veut dire « akara » ?', 'bean cakes', ['bean cakes', 'yam', 'soup', 'plantain'], ['beignets de haricots', 'igname', 'soupe', 'banane plantain'],
      ex='Akara = fried bean cakes, a favourite breakfast.', exf='Akara = beignets de haricots frits, un petit-déjeuner adoré.'),
    sell(N+'q6', 'Nye m ji, biko.', 'yam', 'woman', ['corn', 'plantain', 'pepper'],
         'At the food stall for the cooking: "ji" = yam.', "À l'étal pour la cuisine : « ji » = igname."),
    m(N+'q7', 'What is "abacha"?', 'Que veut dire « abacha » ?', 'African salad (cassava)',
      ['African salad (cassava)', 'bitterleaf soup', 'roast yam', 'palm wine'], ['salade africaine (manioc)', 'soupe aux feuilles amères', 'igname grillée', 'vin de palme'],
      ex='Abacha = shredded cassava with palm oil and ugba: "African salad".', exf='Abacha = manioc râpé avec huile de palme et ugba : la « salade africaine ».'),
    cook(N+'q8', 'Weta nnu, nwa m.', 'salt', 'woman', ['pepper', 'water', 'plate'],
         '"Nnu" = salt.', '« Nnu » = sel.'),
    ty(N+'q9', 'Type "yam" in Igbo', 'Écris « igname » en igbo', 'ji'),
    plates(N+'q10', 'Ndị ọbịa abịala. Weta efere ise.', 5, 'woman', '"Ndị ọbịa" = visitors, "efere ise" = five plates.', '« Ndị ọbịa » = des invités, « efere ise » = cinq assiettes.'),
    m(N+'q11', 'Which one is a soup?', 'Lequel est une soupe ?', 'ofe onugbu', ['ofe onugbu', 'akara', 'akpụ', 'abacha'],
      ex='"Ofe" = soup: ofe onugbu.', exf='« Ofe » = soupe : ofe onugbu.'),
    sell(N+'q12', 'Nye m ọgede.', 'plantain', 'ugo', ['yam', 'corn', 'pear'], '"Ọgede" = plantain.', '« Ọgede » = banane plantain.'),
    m(N+'q13', 'What is "ụtọ"?', 'Que veut dire « ụtọ » ?', 'sweet, tasty', ['sweet, tasty', 'bitter', 'hot', 'cold'], ['sucré, bon', 'amer', 'chaud', 'froid']),
    kput(N+'q14', "Ofe chọrọ nnu. Tinye nnu n'ofe.", 'salt', 'pot', 'woman', [('salt', 'table'), ('pepper', 'fire'), ('plate', 'pot')],
         '"Ofe chọrọ nnu" = the soup wants salt.', '« Ofe chọrọ nnu » = la soupe veut du sel.'),
    m(N+'q15', 'You eat akpụ with…', "On mange l'akpụ avec…", 'ofe', ['ofe', 'mmiri', 'nnu', 'nkụ'], ex='Fufu (akpụ) and soup (ofe) go together: "akpụ na ofe".', exf='Le foufou (akpụ) va avec la soupe (ofe) : « akpụ na ofe ».'),
    ty(N+'q16', 'Type "food" in Igbo', 'Écris « nourriture » en igbo', 'nri'),
    cook(N+'q17', 'Ofe onugbu esiela! Weta efere.', 'plate', 'woman', ['wood', 'salt', 'water'],
         'The bitterleaf soup is ready: bring the plates.', 'La soupe aux feuilles amères est prête : apporte les assiettes.'),
    m(N+'q18', 'Ugo asks you something. What does he ask?', 'Ugo te demande quelque chose. Quoi ?', 'What food do you want?',
      ['What food do you want?', 'Where is the food?', 'Who cooked the food?', 'Is the food cold?'],
      ['Quelle nourriture veux-tu ?', 'Où est la nourriture ?', 'Qui a cuisiné ?', 'La nourriture est froide ?'],
      ex='"Kedụ" = which / how, "nri" = food, "ị chọrọ" = you want.', exf='« Kedụ » = quel / comment, « nri » = nourriture, « ị chọrọ » = tu veux.',
      talk=talk('ugo', 'Kedụ nri ị chọrọ?')),
    m(N+'q19', 'You want fufu and bitterleaf soup. What do you say?', 'Tu veux du foufou et de la soupe aux feuilles amères. Que dis-tu ?',
      'Achọrọ m akpụ na ofe onugbu.', ['Achọrọ m akpụ na ofe onugbu.', 'Achọghị m akpụ na ofe onugbu.', 'Enwere m akpụ na ofe onugbu.', 'Weta akara na abacha.'],
      ex='"Achọrọ m" = I want, "na" = and.', exf='« Achọrọ m » = je veux, « na » = et.'),
    m(N+'q20', 'Ichie Nnamdi eats and smiles. What does he say?', 'Ichie Nnamdi mange et sourit. Que dit-il ?', 'Bitterleaf soup is real Igbo food!',
      ['Bitterleaf soup is real Igbo food!', 'Bitterleaf soup is too salty!', 'I want rice, not soup!', 'The fire is out!'],
      ['La soupe aux feuilles amères, c\'est la vraie cuisine igbo !', 'La soupe est trop salée !', 'Je veux du riz, pas de la soupe !', 'Le feu est éteint !'],
      ex='"Bụ" = is, "nri ndị Igbo" = the food of the Igbo people.', exf='« Bụ » = est, « nri ndị Igbo » = la nourriture des Igbo.',
      talk=talk('elder', 'Ofe onugbu bụ nri ndị Igbo!', True)),
]

# ── Lesson 4: Nri ụtụtụ, ehihie, abalị: the three meals ─────────────────────────────────────────────────
T = 'ig-s6d-'
L4 = [
    m(T+'q1', 'What is "nri ụtụtụ"?', 'Que veut dire « nri ụtụtụ » ?', 'breakfast', ['breakfast', 'lunch', 'dinner', 'a snack'], ['petit-déjeuner', 'déjeuner', 'dîner', 'un goûter'],
      ex='"Nri" = food, "ụtụtụ" = morning: morning food.', exf='« Nri » = nourriture, « ụtụtụ » = matin : la nourriture du matin.'),
    m(T+'q2', 'What is "nri ehihie"?', 'Que veut dire « nri ehihie » ?', 'lunch', ['lunch', 'breakfast', 'dinner', 'a snack'], ['déjeuner', 'petit-déjeuner', 'dîner', 'un goûter'],
      ex='"Ehihie" = afternoon, midday.', exf='« Ehihie » = après-midi, midi.'),
    m(T+'q3', 'What is "nri abalị"?', 'Que veut dire « nri abalị » ?', 'dinner', ['dinner', 'breakfast', 'lunch', 'a snack'], ['dîner', 'petit-déjeuner', 'déjeuner', 'un goûter'],
      ex='"Abalị" = night.', exf='« Abalị » = nuit.'),
    cook(T+'q4', 'Ụtụtụ ọma! Were nri ụtụtụ, rie.', 'eat', 'woman', ['plate', 'stand', 'water'],
         'Good morning: breakfast is ready. Take it and sit.', 'Bonjour : le petit-déjeuner est prêt. Prends-le et assieds-toi.', held=['food']),
    m(T+'q5', 'Ugo eats when the moon is out. Which meal is it?', 'Ugo mange quand la lune est là. Quel repas ?', 'nri abalị',
      ['nri abalị', 'nri ụtụtụ', 'nri ehihie', 'akara']),
    plates(T+'q6', 'Ọ bụ nri ehihie. Weta efere abụọ.', 2, 'woman', 'Lunch for two: "efere abụọ".', 'Déjeuner pour deux : « efere abụọ ».'),
    m(T+'q7', 'How do you say "Good afternoon"?', 'Comment dit-on « Bon après-midi » ?', 'Ehihie ọma!', ['Ehihie ọma!', 'Ụtụtụ ọma!', 'Mgbede ọma!', 'Ka chi foo!']),
    ty(T+'q8', 'Type "night" in Igbo', 'Écris « nuit » en igbo', 'abalị', accept=['abali']),
    cook(T+'q9', 'Mgbede ọma! Weta mmiri, nwa m.', 'water', 'elder', ['food', 'plate', 'salt'],
         'The elder comes in the evening: bring him water.', "L'ancien vient le soir : apporte-lui de l'eau."),
    m(T+'q10', 'What does "Bịa rie nri!" mean?', 'Que veut dire « Bịa rie nri ! » ?', 'Come and eat!', ['Come and eat!', 'Come and cook!', 'Go and sleep!', 'Bring the plates!'],
      ['Viens manger !', 'Viens cuisiner !', 'Va dormir !', 'Apporte les assiettes !'], ex='"Bịa" = come, "rie" = eat, "nri" = food.', exf='« Bịa » = viens, « rie » = mange, « nri » = nourriture.'),
    cook(T+'q11', 'Bịa rie nri!', 'eat', 'woman', ['sit', 'water', 'plate'],
         'She holds out the food: take it and sit.', 'Elle te tend le repas : prends-le et assieds-toi.', held=['food']),
    m(T+'q12', 'What does "rie" mean?', 'Que veut dire « rie » ?', 'eat', ['eat', 'drink', 'cook', 'bring'], ['mange', 'bois', 'cuisine', 'apporte']),
    m(T+'q13', 'What does "Ṅụọ mmiri" mean?', 'Que veut dire « Ṅụọ mmiri » ?', 'Drink water', ['Drink water', 'Bring water', 'Pour water', 'Eat food'],
      ["Bois de l'eau", "Apporte de l'eau", "Verse de l'eau", 'Mange'], ex='"Ṅụọ" = drink, "rie" = eat.', exf='« Ṅụọ » = bois, « rie » = mange.'),
    cook(T+'q14', 'Ọ bụ abalị. Weta efere.', 'plate', 'ugo', ['wood', 'salt', 'water'],
         'Night: dinner time. Bring the plates.', 'La nuit : le dîner. Apporte les assiettes.'),
    m(T+'q15', 'When do you eat "nri abalị"?', 'Quand mange-t-on le « nri abalị » ?', 'At night', ['At night', 'In the morning', 'At midday', 'At the market'],
      ['La nuit', 'Le matin', 'À midi', 'Au marché']),
    ty(T+'q16', 'Type "eat" in Igbo', 'Écris « mange » en igbo', 'rie'),
    kput(T+'q17', "Ọ bụ nri abalị. Tinye efere n'elu tebụl.", 'plate', 'table', 'woman', [('plate', 'fire'), ('salt', 'table'), ('wood', 'table')],
         'Dinner: plates on the table.', 'Le dîner : les assiettes sur la table.'),
    m(T+'q18', 'What does "Ọ bụ oge nri!" mean?', 'Que veut dire « Ọ bụ oge nri ! » ?', "It's time to eat!",
      ["It's time to eat!", "It's time for school!", "It's time to sleep!", "It's market day!"],
      ["C'est l'heure de manger !", "C'est l'heure de l'école !", "C'est l'heure de dormir !", "C'est jour de marché !"],
      ex='"Oge" = time, "nri" = food.', exf='« Oge » = temps, heure, « nri » = nourriture.'),
    kput(T+'q19', "Abalị abịala. Tinye nkụ n'ọkụ.", 'wood', 'fire', 'woman', [('wood', 'pot'), ('pepper', 'fire'), ('plate', 'table')],
         '"Abalị abịala" = night has come: the fire needs wood.', '« Abalị abịala » = la nuit est venue : le feu a besoin de bois.'),
    m(T+'q20', 'Adaeze says goodnight. What does she say?', 'Adaeze dit bonne nuit. Que dit-elle ?', 'Good night! Tomorrow, breakfast.',
      ['Good night! Tomorrow, breakfast.', 'Good morning! Today, lunch.', 'Good evening! Yesterday, dinner.', 'Welcome! Come and cook.'],
      ['Bonne nuit ! Demain, le petit-déjeuner.', "Bonjour ! Aujourd'hui, le déjeuner.", 'Bonsoir ! Hier, le dîner.', 'Bienvenue ! Viens cuisiner.'],
      talk=talk('ada', 'Ka chi foo! Echi, nri ụtụtụ.', True)),
]

# ── Lesson 6: Nri abalị: dinner with the family (everything together) ─────────────────────────────────────
Y = 'ig-s6f-'
L6 = [
    m(Y+'q1', 'Adaeze has big news. What is it?', 'Adaeze a une grande nouvelle. Laquelle ?', 'The whole family is coming for dinner!',
      ['The whole family is coming for dinner!', 'The market is closed today!', 'School starts tomorrow!', 'The fire is out!'],
      ['Toute la famille vient dîner !', "Le marché est fermé aujourd'hui !", "L'école commence demain !", 'Le feu est éteint !'],
      ex='"Ezinụlọ anyị niile" = our whole family, "ga-abịa" = will come.', exf='« Ezinụlọ anyị niile » = toute notre famille, « ga-abịa » = va venir.',
      talk=talk('ada', 'Ezinụlọ anyị niile ga-abịa rie nri abalị!', True)),
    kput(Y+'q2', "Tinye nkụ n'ọkụ, nwa m.", 'wood', 'fire', 'woman', [('wood', 'table'), ('pepper', 'fire'), ('salt', 'pot')],
         'First the fire: wood in the fire.', "D'abord le feu : le bois dans le feu."),
    kput(Y+'q3', "Ugbu a, tinye ose n'ofe.", 'pepper', 'pot', 'woman', [('pepper', 'table'), ('salt', 'fire'), ('plate', 'pot')],
         '"Ugbu a" = now: pepper into the soup.', '« Ugbu a » = maintenant : le piment dans la soupe.'),
    m(Y+'q4', 'What is "ezinụlọ"?', 'Que veut dire « ezinụlọ » ?', 'family', ['family', 'kitchen', 'village', 'market'], ['famille', 'cuisine', 'village', 'marché']),
    plates(Y+'q5', 'Anyị dị ise. Weta efere ise.', 5, 'woman', '"Anyị dị ise" = we are five: five plates.', '« Anyị dị ise » = nous sommes cinq : cinq assiettes.'),
    cook(Y+'q6', 'Agụụ na-agụ m! Weta nri.', 'food', 'ugo', ['water', 'plate', 'salt'],
         'Ugo is hungry as always: bring the food.', 'Ugo a faim comme toujours : apporte le repas.'),
    m(Y+'q7', 'How does Ugo feel?', 'Comment se sent Ugo ?', 'hungry', ['hungry', 'thirsty', 'tired', 'full'], ['il a faim', 'il a soif', 'il est fatigué', 'il a bien mangé'],
      ex='"Agụụ na-agụ m" = I\'m hungry.', exf='« Agụụ na-agụ m » = j\'ai faim.'),
    cook(Y+'q8', 'Akpịrị na-akpọ m nkụ. Weta mmiri, nwa m.', 'water', 'elder', ['food', 'plate', 'pepper'],
         'The elder is thirsty: water.', "L'ancien a soif : de l'eau."),
    m(Y+'q9', 'What does "nwa m" mean?', 'Que veut dire « nwa m » ?', 'my child', ['my child', 'my mother', 'my friend', 'my food'], ['mon enfant', 'ma mère', 'mon ami', 'mon repas']),
    kput(Y+'q10', "Tinye efere n'elu tebụl, biko.", 'plate', 'table', 'woman', [('plate', 'pot'), ('wood', 'table'), ('salt', 'table')],
         'Plates on the table for the family.', 'Les assiettes sur la table pour la famille.'),
    m(Y+'q11', 'Adaeze calls "Nri esiela!" What does it mean?', 'Adaeze crie « Nri esiela ! ». Ça veut dire ?', 'The food is ready!',
      ['The food is ready!', 'The food is burnt!', 'The food is finished!', 'The food is cold!'],
      ['Le repas est prêt !', 'Le repas a brûlé !', 'Le repas est fini !', 'Le repas est froid !']),
    cook(Y+'q12', 'Nri esiela! Were nri gị, rie.', 'eat', 'woman', ['plate', 'stand', 'water'],
         '"Nri gị" = your food: take it and sit.', '« Nri gị » = ton repas : prends-le et assieds-toi.', held=['food']),
    m(Y+'q13', 'What does "Ọ dị ụtọ?" mean?', 'Que veut dire « Ọ dị ụtọ ? » ?', 'Is it tasty?', ['Is it tasty?', 'Is it hot?', 'Is it ready?', 'Is it far?'],
      ["C'est bon ?", "C'est chaud ?", "C'est prêt ?", "C'est loin ?"]),
    m(Y+'q14', 'The soup is very good. How do you answer "Ọ dị ụtọ?"', 'La soupe est très bonne. Que réponds-tu à « Ọ dị ụtọ ? » ?', 'Ee, ọ dị ụtọ!',
      ['Ee, ọ dị ụtọ!', 'Mba, ọ dịghị ụtọ.', 'Agụụ na-agụ m.', 'Ike gwụrụ m.'], ex='"Ee" = yes.', exf='« Ee » = oui.'),
    body(Y+'q15', 'Ewoo, afọ m juru! Metụ afọ gị aka.', 'belly', 'ugo', 'Everyone is full: touch your belly.', 'Tout le monde a bien mangé : touche ton ventre.'),
    ty(Y+'q16', 'Type "family" in Igbo', 'Écris « famille » en igbo', 'ezinụlọ', accept=['ezinulo']),
    m(Y+'q17', 'The elder thanks the cook. What does he say?', "L'ancien remercie la cuisinière. Que dit-il ?", 'Thank you for the food!',
      ['Thank you for the food!', 'Bring more pepper!', 'The soup is cold!', 'Go to the market!'],
      ['Merci pour le repas !', 'Apporte encore du piment !', 'La soupe est froide !', 'Va au marché !'],
      ex='"Daalụ maka" = thank you for, "nri" = food.', exf='« Daalụ maka » = merci pour, « nri » = repas.', talk=talk('elder', 'Daalụ maka nri!', True)),
    cook(Y+'q18', 'Ike gwụrụ m. Bilie, nwa m.', 'stand', 'elder', ['sit', 'plate', 'water'],
         'Respect: the tired elder takes your stool. Stand up.', 'Respect : l\'ancien fatigué prend ton tabouret. Lève-toi.', seated=True),
    m(Y+'q19', 'What does "Ka chi foo" mean?', 'Que veut dire « Ka chi foo » ?', 'Good night', ['Good night', 'Good morning', 'Welcome', 'Thank you'],
      ['Bonne nuit', 'Bonjour', 'Bienvenue', 'Merci']),
    m(Y+'q20', 'Ugo goes home. What does he say?', 'Ugo rentre chez lui. Que dit-il ?', 'This dinner was tasty! Good night!',
      ['This dinner was tasty! Good night!', 'This dinner was cold! Good morning!', 'I am hungry! Bring food!', 'See you at school!'],
      ['Ce dîner était bon ! Bonne nuit !', 'Ce dîner était froid ! Bonjour !', "J'ai faim ! Apporte à manger !", "À l'école !"],
      talk=talk('ugo', 'Nri abalị a dị ụtọ! Ka chi foo!', True)),
]

renumber = s5.renumber
rng = random.Random(613)
plain = lambda L: [e for e in L if 'talk' not in e and 'act' not in e]
acts = lambda L: [e for e in L if 'act' in e]
R = renumber(sum((rng.sample(plain(L), 4) + rng.sample(acts(L), 1) for L in (L1, L2, L3, L4)), []), 'ig-s6r-q')
rng.shuffle(R)
mix = sum((rng.sample(plain(L), 3) for L in (L1, L2, L3, L4)), []) + rng.sample(plain(L6), 3)
rng.shuffle(mix)
BOSS = [
    m('ig-s6t-q1', "Adaeze's mother, Nne Ụzọ, the best cook in the village, tests you. What does she say?",
      "La mère d'Adaeze, Nne Ụzọ, la meilleure cuisinière du village, te teste. Que dit-elle ?", 'Cook for me today!',
      ['Cook for me today!', 'Sleep here today!', 'Go to school today!', 'Sell cloth today!'],
      ["Cuisine pour moi aujourd'hui !", "Dors ici aujourd'hui !", "Va à l'école aujourd'hui !", "Vends du tissu aujourd'hui !"],
      ex='"Sie nri" = cook food, "nye m" = for me (give me), "taa" = today.', exf='« Sie nri » = cuisine, « nye m » = pour moi, « taa » = aujourd\'hui.',
      talk=talk('ada', 'Sie nri nye m taa!', True)),
    kput('ig-s6t-q2', "Tinye nnu n'ofe, ọ bụghị n'ọkụ!", 'salt', 'pot', 'woman', [('salt', 'fire'), ('wood', 'pot'), ('salt', 'table')],
         '"Ọ bụghị" = not: the salt goes in the soup, not the fire.', '« Ọ bụghị » = pas : le sel va dans la soupe, pas dans le feu.'),
    plates('ig-s6t-q3', 'Anyị dị anọ taa. Weta efere anọ.', 4, 'woman', 'Four people, four plates: "efere anọ".', 'Quatre personnes, quatre assiettes : « efere anọ ».'),
    *renumber(mix, 'ig-s6t-m'),
    cook('ig-s6t-q19', 'Akpịrị na-akpọ m nkụ, nwa m.', 'water', 'elder', ['food', 'salt', 'plate'], 'Thirsty elder: water.', "L'ancien a soif : de l'eau."),
    m('ig-s6t-q20', 'Nne Ụzọ tastes everything. What does she say?', 'Nne Ụzọ goûte tout. Que dit-elle ?', 'You are a real cook!',
      ['You are a real cook!', 'You are a visitor!', 'You are late!', 'You are hungry!'],
      ['Tu es un vrai cuisinier !', 'Tu es un visiteur !', 'Tu es en retard !', 'Tu as faim !'],
      ex='"Osi nri" = a cook (one who cooks food). Your new title: Osi Nri!', exf='« Osi nri » = un cuisinier. Ton nouveau titre : Osi Nri !',
      talk=talk('ada', 'Ị bụ ezigbo osi nri!', True)),
]


def lesson(i, num, title, titleFr, ex):
    body_ = json.dumps({'id': i, 'stageId': 'igbo-stage-6', 'lessonNumber': num, 'type': 'vocabulary', 'title': title,
                        'titleFr': titleFr, 'xpReward': 15, 'exercises': ex}, ensure_ascii=False, indent=2)
    return '\n'.join('  ' + l for l in body_.split('\n')) + ','


def main():
    for L in (L1, L2, L3, L4, R, L6, BOSS):
        assert len(L) == 20, len(L)
    block = '\n'.join([START,
        lesson('ig-s6-1', 36, 'Isi nri: cooking', 'Isi nri : cuisiner', L1),
        lesson('ig-s6-2', 37, 'Agụụ na-agụ m: hungry and thirsty', "Agụụ na-agụ m : faim et soif", L2),
        lesson('ig-s6-3', 38, 'Nri Igbo: Igbo food', 'Nri Igbo : la cuisine igbo', L3),
        lesson('ig-s6-4', 39, 'Nri ụtụtụ, ehihie, abalị: meals', 'Nri ụtụtụ, ehihie, abalị : les repas', L4),
        lesson('ig-s6-5', 40, 'Revision 6: the kitchen chest', 'Révision 6 : le coffre de la cuisine', R),
        lesson('ig-s6-6', 41, 'Nri abalị: dinner with the family', 'Nri abalị : le dîner en famille', L6),
        lesson('ig-s6-7', 42, "Ule osi nri: the cook's test", "Ule osi nri : l'examen du cuisinier", BOSS), END])
    s = open(TS, encoding='utf-8', newline='').read()
    crlf = '\r\n' in s
    s = s.replace('\r\n', '\n')
    if START in s:
        s = s[:s.index(START)] + block + s[s.index(END) + len(END):]
    else:
        i = s.index(AFTER) + len(AFTER)
        s = s[:i] + '\n' + block + s[i:]
    if crlf: s = s.replace('\n', '\r\n')
    open(TS, 'w', encoding='utf-8', newline='').write(s)
    print('ok')


if __name__ == '__main__':
    main()
