"""Igbo stage 5 "Ahịa Nkwọ: the big market" (12/09, user: "ok lets complete igbo lessons its the blueprint").
You help at a cloth stall (ActStage.tsx scene 'cloth', art/blender/igbo_clothstall.py), learn the four market days,
bargain, and touch the parts of your OWN body (scene 'body', BodyScene.tsx). 7 lessons: clothes, market days,
bargaining, the body, revision chest, a day at Nkwọ, the market test (title Ọkachamara Ahịa).
Written between the markers below (after stage 4).   Re-run:  python art/lessons/igbo_stage5.py
Native review needed for every Igbo line."""
import importlib.util, json, random
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('s4', HERE / 'igbo_stage4.py')
s4 = importlib.util.module_from_spec(spec); spec.loader.exec_module(s4)
m, ty, TS, talk, WHO, shop, pay = s4.m, s4.ty, s4.TS, s4.talk, s4.WHO, s4.shop, s4.pay
START, END = '  // >>> stage-5 lessons (art/lessons/igbo_stage5.py)', '  // <<< stage-5 lessons'
AFTER = s4.END

# labels must match CLOTH_ACTIONS in src/features/lessons/ActStage.tsx
CL = {'akwa': ('Give the cloth', 'Donne le tissu'), 'uwe': ('Give the shirt', 'Donne la chemise'),
      'okpu': ('Give the cap', 'Donne le bonnet'), 'shoes': ('Give the sandals', 'Donne les sandales'),
      'ichafu': ('Give the head-tie', 'Donne le foulard'), 'bag': ('Give the bag', 'Donne le sac'),
      'money': ('Take the money', "Prends l'argent")}


def cloth(i, line, goal, npc, others, ex, exf):
    keys = sorted([goal] + others, key=list(CL).index)
    assert len(set(keys)) == 4, i
    a = {'scene': 'cloth', 'line': line, 'npc': npc}
    if goal == 'money': a['start'] = {'held': ['money']}
    who = WHO[npc]
    return m(i, f'Do what {who} asks: "{line}"', f'Fais ce que demande {who} : « {line} »', CL[goal][0],
             [CL[k][0] for k in keys], [CL[k][1] for k in keys], CL[goal][1], ex, exf, act=a)


# labels must match BODY_PARTS in src/features/lessons/BodyScene.tsx
BP = {'head': ('Head', 'Tête'), 'eye': ('Eyes', 'Yeux'), 'nose': ('Nose', 'Nez'), 'mouth': ('Mouth', 'Bouche'), 'ear': ('Ear', 'Oreille'),
      'hand': ('Hand', 'Main'), 'belly': ('Belly', 'Ventre'), 'leg': ('Leg and foot', 'Jambe et pied')}


def body(i, line, goal, npc, ex, exf):
    """`npc` says `line`; the learner taps that part of their own character."""
    others = [k for k in BP if k != goal][:3]
    keys = sorted([goal] + others, key=list(BP).index)
    who = WHO[npc]
    return m(i, f'Do what {who} says: "{line}"', f'Fais ce que dit {who} : « {line} »', BP[goal][0],
             [BP[k][0] for k in keys], [BP[k][1] for k in keys], BP[goal][1], ex, exf,
             act={'scene': 'body', 'line': line, 'npc': npc})


# ── Lesson 1: Uwe, at the cloth stall ──────────────────────────────────────────────────────────────────
A = 'ig-s5a-'
L1 = [
    m(A+'q1', 'Today is Nkwọ, the big market day. Adaeze runs a cloth stall. What does she ask you?',
      "Aujourd'hui c'est Nkwọ, le grand jour de marché. Adaeze tient un étal de tissus. Que te demande-t-elle ?",
      'Help me at the stall', ['Help me at the stall', 'Go home', 'Sit down and eat', 'Wipe the board'],
      ["Aide-moi à l'étal", 'Rentre chez toi', 'Assieds-toi et mange', 'Efface le tableau'],
      ex='"Nyere m aka" = help me (give me a hand), "n\'ahịa" = at the market.', exf='« Nyere m aka » = aide-moi (donne-moi la main), « n\'ahịa » = au marché.',
      talk=talk('ada', "Nyere m aka n'ahịa!", True)),
    cloth(A+'q2', 'Biko, nye m okpu.', 'okpu', 'ugo', ['uwe', 'shoes', 'bag'],
          '"Okpu" = cap / hat: the red cap.', '« Okpu » = bonnet / chapeau : le bonnet rouge.'),
    m(A+'q3', 'What is "okpu"?', 'Que veut dire « okpu » ?', 'cap, hat', ['cap, hat', 'shirt', 'bag', 'shoes'], ['bonnet, chapeau', 'chemise', 'sac', 'chaussures']),
    cloth(A+'q4', 'Achọrọ m uwe.', 'uwe', 'elder', ['okpu', 'akwa', 'ichafu'],
          '"Uwe" = shirt, clothes: the folded white shirt.', '« Uwe » = chemise, vêtements : la chemise blanche pliée.'),
    m(A+'q5', 'What is "uwe"?', 'Que veut dire « uwe » ?', 'shirt, clothes', ['shirt, clothes', 'cap, hat', 'cloth', 'head-tie'],
      ['chemise, vêtements', 'bonnet, chapeau', 'tissu', 'foulard']),
    cloth(A+'q6', 'Nye m akwa.', 'akwa', 'woman', ['uwe', 'bag', 'shoes'],
          'At a cloth stall, "akwa" is cloth: the wax-print wrappers. (At the shop it was eggs!)',
          'À un étal de tissus, « akwa » est le tissu : les pagnes wax. (À la boutique, c\'était les œufs !)'),
    m(A+'q7', 'At the cloth stall, what is "akwa"?', "À l'étal de tissus, que veut dire « akwa » ?", 'cloth', ['cloth', 'shirt', 'cap, hat', 'bag'],
      ['tissu', 'chemise', 'bonnet, chapeau', 'sac'], ex='Akwa: cloth here, egg at the shop. Same letters, different tones.',
      exf='Akwa : tissu ici, œuf à la boutique. Mêmes lettres, tons différents.'),
    cloth(A+'q8', 'Achọrọ m akpụkpọ ụkwụ.', 'shoes', 'ugo', ['okpu', 'ichafu', 'akwa'],
          '"Akpụkpọ ụkwụ" = shoes: "akpụkpọ" = leather, skin, "ụkwụ" = foot. Foot-leather!',
          '« Akpụkpọ ụkwụ » = chaussures : « akpụkpọ » = cuir, peau, « ụkwụ » = pied. Le cuir du pied !'),
    ty(A+'q9', 'Type "cap" in Igbo', 'Écris « bonnet » en igbo', 'okpu'),
    cloth(A+'q10', 'Biko, nye m ịchafụ.', 'ichafu', 'woman', ['akwa', 'okpu', 'uwe'],
          '"Ịchafụ" = head-tie (gele): the gold folded one.', '« Ịchafụ » = foulard de tête : celui en or plié.'),
    m(A+'q11', 'What is "ịchafụ"?', 'Que veut dire « ịchafụ » ?', 'head-tie', ['head-tie', 'shoes', 'shirt', 'cap, hat'], ['foulard', 'chaussures', 'chemise', 'bonnet, chapeau']),
    cloth(A+'q12', 'Nye m akpa, nwa m.', 'bag', 'elder', ['shoes', 'uwe', 'okpu'],
          '"Akpa" = bag: you know it from school ("Were akpa gị").', '« Akpa » = sac : tu le connais de l\'école (« Were akpa gị »).'),
    cloth(A+'q13', 'Were ego.', 'money', 'ugo', ['okpu', 'bag', 'akwa'],
          'Ugo pays: take the money from his hand.', "Ugo paie : prends l'argent dans sa main."),
    m(A+'q14', 'What are "akpụkpọ ụkwụ"?', 'Que veut dire « akpụkpọ ụkwụ » ?', 'shoes', ['shoes', 'socks', 'trousers', 'head-tie'],
      ['chaussures', 'chaussettes', 'pantalon', 'foulard'], ex='"Akpụkpọ" = leather, "ụkwụ" = foot.', exf='« Akpụkpọ » = cuir, « ụkwụ » = pied.'),
    ty(A+'q15', 'Type "shirt" in Igbo', 'Écris « chemise » en igbo', 'uwe'),
    cloth(A+'q16', 'Achọrọ m ịchafụ edo.', 'ichafu', 'woman', ['okpu', 'akwa', 'bag'],
          '"Ịchafụ edo" = yellow head-tie: the colour comes after the thing.', '« Ịchafụ edo » = foulard jaune : la couleur vient après la chose.'),
    m(A+'q17', 'What colour is the cap (okpu) on the table?', 'De quelle couleur est le bonnet (okpu) sur la table ?', 'uhie', ['uhie', 'ọcha', 'edo', 'oji'],
      ex='The cap is red: okpu uhie. Red caps are worn by titled men.', exf='Le bonnet est rouge : okpu uhie. Les hommes titrés portent le bonnet rouge.'),
    cloth(A+'q18', 'Nye m okpu uhie, nwa m.', 'okpu', 'elder', ['uwe', 'shoes', 'ichafu'],
          '"Okpu uhie" = the red cap: the elder\'s favourite.', '« Okpu uhie » = le bonnet rouge : le préféré de l\'ancien.'),
    cloth(A+'q19', 'Daalụ! Were ego.', 'money', 'elder', ['akwa', 'uwe', 'shoes'],
          'The elder pays: take the money.', "L'ancien paie : prends l'argent."),
    m(A+'q20', 'Adaeze is happy. What does she say?', 'Adaeze est contente. Que dit-elle ?', 'Thank you for your help!',
      ['Thank you for your help!', 'Go home now!', 'Sit down!', 'Bring water!'],
      ["Merci pour ton aide !", 'Rentre maintenant !', 'Assieds-toi !', "Apporte de l'eau !"],
      ex='"Daalụ maka" = thank you for, "enyemaka" = help.', exf='« Daalụ maka » = merci pour, « enyemaka » = aide.',
      talk=talk('ada', 'Daalụ maka enyemaka gị!', True)),
]

# ── Lesson 2: Eke, Orie, Afọ, Nkwọ: the market days ─────────────────────────────────────────────────
D = 'ig-s5b-'
DAYS = ['Eke', 'Orie', 'Afọ', 'Nkwọ']
L2 = [
    m(D+'q1', 'How many market days are in the Igbo week (izu)?', 'Combien de jours de marché dans la semaine igbo (izu) ?', '4', ['4', '5', '7', '3'],
      ex='The Igbo week (izu) has 4 market days: Eke, Orie, Afọ, Nkwọ. Each town has its big market on one of them.',
      exf='La semaine igbo (izu) a 4 jours de marché : Eke, Orie, Afọ, Nkwọ. Chaque ville a son grand marché un de ces jours.'),
    m(D+'q2', 'Which market day comes first?', 'Quel jour de marché vient en premier ?', 'Eke', ['Eke', 'Orie', 'Afọ', 'Nkwọ'],
      ex='Eke, Orie, Afọ, Nkwọ: then Eke again.', exf='Eke, Orie, Afọ, Nkwọ : puis encore Eke.'),
    m(D+'q3', 'What comes after Eke?', 'Que vient après Eke ?', 'Orie', ['Orie', 'Nkwọ', 'Afọ', 'Eke']),
    m(D+'q4', 'What comes after Afọ?', 'Que vient après Afọ ?', 'Nkwọ', ['Nkwọ', 'Eke', 'Orie', 'Afọ']),
    m(D+'q5', 'Ugo says the market is today. What does "taa" mean?', "Ugo dit que le marché, c'est aujourd'hui. Que veut dire « taa » ?", 'today',
      ['today', 'tomorrow', 'yesterday', 'every day'], ["aujourd'hui", 'demain', 'hier', 'tous les jours'],
      ex='"Taa bụ Nkwọ" = today is Nkwọ.', exf='« Taa bụ Nkwọ » = aujourd\'hui c\'est Nkwọ.', talk=talk('ugo', 'Taa bụ Nkwọ!', True)),
    m(D+'q6', 'What does "echi" mean?', 'Que veut dire « echi » ?', 'tomorrow', ['tomorrow', 'today', 'yesterday', 'next week'],
      ['demain', "aujourd'hui", 'hier', 'la semaine prochaine']),
    m(D+'q7', 'Today is Nkwọ. What is tomorrow?', "Aujourd'hui c'est Nkwọ. Et demain ?", 'Eke', ['Eke', 'Afọ', 'Orie', 'Nkwọ'],
      ex='After Nkwọ the week starts again: Eke.', exf='Après Nkwọ la semaine recommence : Eke.'),
    m(D+'q8', 'What does "ụnyaahụ" mean?', 'Que veut dire « ụnyaahụ » ?', 'yesterday', ['yesterday', 'today', 'tomorrow', 'tonight'],
      ['hier', "aujourd'hui", 'demain', 'ce soir']),
    ty(D+'q9', 'Type "today" in Igbo', 'Écris « aujourd\'hui » en igbo', 'taa'),
    m(D+'q10', 'Today is Orie. What was yesterday?', "Aujourd'hui c'est Orie. C'était quoi hier ?", 'Eke', ['Eke', 'Afọ', 'Nkwọ', 'Orie']),
    m(D+'q11', 'Adaeze tells you when she goes to market. When?', "Adaeze te dit quand elle va au marché. Quand ?", 'Tomorrow',
      ['Tomorrow', 'Today', 'Yesterday', 'Next year'],
      ['Demain', "Aujourd'hui", 'Hier', "L'an prochain"],
      ex='"Echi" = tomorrow, "ga-aga" = will go, "ahịa Afọ" = the Afọ market.', exf='« Echi » = demain, « ga-aga » = ira, « ahịa Afọ » = le marché Afọ.',
      talk=talk('ada', 'Echi, m ga-aga ahịa Afọ.')),
    m(D+'q12', 'What is "izu"?', 'Que veut dire « izu » ?', 'week', ['week', 'day', 'market', 'month'], ['semaine', 'jour', 'marché', 'mois'],
      ex='"Izu" = the 4-day market week. "Izu ụka" (church week) = the 7-day week, and Sunday.',
      exf='« Izu » = la semaine de 4 jours de marché. « Izu ụka » (semaine de l\'église) = la semaine de 7 jours, et le dimanche.'),
    m(D+'q13', 'Which day comes before Orie?', 'Quel jour vient avant Orie ?', 'Eke', ['Eke', 'Afọ', 'Nkwọ', 'Orie']),
    ty(D+'q14', 'Type "tomorrow" in Igbo', 'Écris « demain » en igbo', 'echi'),
    m(D+'q15', 'In "Afọ" the market day, what else can "afọ" mean?', 'À part le jour de marché, que peut vouloir dire « afọ » ?', 'year, or belly',
      ['year, or belly', 'only the market', 'water', 'tomorrow'], ['année, ou ventre', 'seulement le marché', 'eau', 'demain'],
      ex='Afọ = a year, the belly, and Afọ market day: the tones and the sentence tell you which.',
      exf='Afọ = une année, le ventre, et le jour de marché Afọ : les tons et la phrase le disent.'),
    m(D+'q16', 'Ichie Nnamdi asks what day it is. Today is Nkwọ. What do you answer?', "Ichie Nnamdi demande quel jour on est. C'est Nkwọ. Que réponds-tu ?",
      'Taa bụ Nkwọ.', ['Taa bụ Nkwọ.', 'Echi bụ Nkwọ.', 'Ụnyaahụ bụ Nkwọ.', 'Taa bụ Eke.'],
      ex='"Taa bụ …" = today is …', exf='« Taa bụ … » = aujourd\'hui c\'est …', talk=talk('elder', 'Kedụ ụbọchị taa bụ?')),
    m(D+'q17', 'What day is two days after Eke?', 'Quel jour est deux jours après Eke ?', 'Afọ', ['Afọ', 'Orie', 'Nkwọ', 'Eke'],
      ex='Eke → Orie → Afọ.', exf='Eke → Orie → Afọ.'),
    ty(D+'q18', 'Type "yesterday" in Igbo', 'Écris « hier » en igbo', 'ụnyaahụ', accept=['unyaahu']),
    m(D+'q19', 'Why is our big market called "Ahịa Nkwọ"?', 'Pourquoi notre grand marché s\'appelle « Ahịa Nkwọ » ?', 'It is held on that day of the week',
      ['It is held on that day of the week', 'It sells only cloth', 'It is the oldest market', 'It opens at night'],
      ['Il a lieu ce jour de la semaine', 'Il ne vend que du tissu', "C'est le plus vieux marché", 'Il ouvre la nuit'],
      ex='Markets are named after their day: Eke Ukwu, Orie Ugba, Nkwọ Nnewi…', exf='Les marchés portent le nom de leur jour : Eke Ukwu, Orie Ugba, Nkwọ Nnewi…'),
    m(D+'q20', 'Ugo says goodbye until the next market. What does he say?', "Ugo dit au revoir jusqu'au prochain marché. Que dit-il ?", 'See you on market day!',
      ['See you on market day!', 'See you tomorrow morning!', 'Good night!', 'Welcome!'],
      ['À bientôt le jour de marché !', 'À demain matin !', 'Bonne nuit !', 'Bienvenue !'],
      ex='"Ka anyị hụ" = let us see (each other), "n\'ụbọchị Nkwọ" = on Nkwọ day.', exf='« Ka anyị hụ » = que nous (nous) voyions, « n\'ụbọchị Nkwọ » = le jour Nkwọ.',
      talk=talk('ugo', "Ka anyị hụ n'ụbọchị Nkwọ!", True)),
]

# ── Lesson 3: Ọ dị oke ọnụ! Bargaining ──────────────────────────────────────────────────────────────
B = 'ig-s5c-'
L3 = [
    m(B+'q1', 'What does "Ọ dị oke ọnụ" mean?', 'Que veut dire « Ọ dị oke ọnụ » ?', "It's too expensive", ["It's too expensive", "It's cheap", "It's beautiful", "It's mine"],
      ['C\'est trop cher', "C'est bon marché", "C'est beau", "C'est à moi"],
      ex='"Oke" = big, too much, "ọnụ" = price (also mouth!): a big price.', exf='« Oke » = gros, trop, « ọnụ » = prix (aussi la bouche !) : un gros prix.'),
    m(B+'q2', 'Ugo wants the cap but the price is high. What does he say?', 'Ugo veut le bonnet mais le prix est élevé. Que dit-il ?', "It's too expensive! Please reduce it.",
      ["It's too expensive! Please reduce it.", "It's cheap! I'll take two.", "Thank you! Goodbye.", 'Give me water, please.'],
      ['C\'est trop cher ! Baisse le prix, s\'il te plaît.', "C'est bon marché ! J'en prends deux.", 'Merci ! Au revoir.', "Donne-moi de l'eau, s'il te plaît."],
      ex='"Belata ya" = bring it down (the price).', exf='« Belata ya » = baisse-le (le prix).', talk=talk('ugo', 'Ọ dị oke ọnụ! Biko, belata ya.')),
    m(B+'q3', 'What does "belata" mean?', 'Que veut dire « belata » ?', 'reduce', ['reduce', 'raise', 'buy', 'sell'], ['baisser', 'augmenter', 'acheter', 'vendre']),
    m(B+'q4', 'Adaeze agrees to ₦80 for the cap. What do you say to Ugo?', 'Adaeze accepte 80 ₦ pour le bonnet. Que dis-tu à Ugo ?', 'Ọ bụ naịra iri asatọ.',
      ['Ọ bụ naịra iri asatọ.', 'Ọ bụ naịra iri asaa.', 'Ọ bụ naịra narị.', 'Ọ bụ naịra iri.'],
      ex='"Iri asatọ" = eight tens = 80.', exf='« Iri asatọ » = huit dizaines = 80.'),
    cloth(B+'q5', 'Ọ dị mma. Were ego.', 'money', 'ugo', ['okpu', 'akwa', 'uwe'],
          '"Ọ dị mma" = it\'s fine (deal!). Take his money.', '« Ọ dị mma » = d\'accord (marché conclu !). Prends son argent.'),
    cloth(B+'q6', 'Ugbu a, nye m okpu.', 'okpu', 'ugo', ['shoes', 'bag', 'ichafu'],
          '"Ugbu a" = now: he paid, now give him the cap.', '« Ugbu a » = maintenant : il a payé, donne-lui le bonnet.'),
    m(B+'q7', 'What does "Ọ dị ọnụ ala" mean?', 'Que veut dire « Ọ dị ọnụ ala » ?', "It's cheap", ["It's cheap", "It's too expensive", "It's on the ground", "It's broken"],
      ["C'est bon marché", "C'est trop cher", "C'est par terre", "C'est cassé"],
      ex='"Ọnụ ala" = a low price (ala = ground, low). Opposite of "oke ọnụ".', exf='« Ọnụ ala » = un prix bas (ala = sol, bas). Le contraire de « oke ọnụ ».'),
    ty(B+'q8', 'Type "It\'s too expensive" in Igbo', 'Écris « C\'est trop cher » en igbo', 'Ọ dị oke ọnụ', accept=['O di oke onu', 'Ọ dị oke ọnụ!']),
    m(B+'q9', 'The elder asks the price of the sandals. What does he ask?', 'L\'ancien demande le prix des sandales. Que demande-t-il ?', 'How much are the shoes?',
      ['How much are the shoes?', 'Where are the shoes?', 'Are these your shoes?', 'Bring the shoes!'],
      ['Combien coûtent les chaussures ?', 'Où sont les chaussures ?', 'Ce sont tes chaussures ?', 'Apporte les chaussures !'],
      ex='"Ego ole" = how much, "akpụkpọ ụkwụ" = shoes.', exf='« Ego ole » = combien, « akpụkpọ ụkwụ » = chaussures.', talk=talk('elder', 'Ego ole ka akpụkpọ ụkwụ a bụ?')),
    m(B+'q10', 'You want to buy. Which word means "buy"?', 'Tu veux acheter. Quel mot veut dire « acheter » ?', 'zụta', ['zụta', 'ree', 'belata', 'nye']),
    m(B+'q11', 'Which word means "sell"?', 'Quel mot veut dire « vendre » ?', 'ree', ['ree', 'zụta', 'were', 'weta'],
      ex='"Ree" = sell, "zụta" = buy. "Ahịa" is where both happen!', exf='« Ree » = vendre, « zụta » = acheter. Le « ahịa » est où les deux se font !'),
    cloth(B+'q12', 'Ọ dị mma, nwa m. Were ego.', 'money', 'elder', ['shoes', 'okpu', 'akwa'],
          'The elder agrees to the price: take his money.', "L'ancien accepte le prix : prends son argent."),
    cloth(B+'q13', 'Nye m akpụkpọ ụkwụ ugbu a.', 'shoes', 'elder', ['bag', 'uwe', 'ichafu'],
          'Now give him the sandals.', 'Maintenant donne-lui les sandales.'),
    m(B+'q14', 'What does "Achọrọ m ịzụta akwa" mean?', 'Que veut dire « Achọrọ m ịzụta akwa » ?', 'I want to buy cloth',
      ['I want to buy cloth', 'I want to sell cloth', 'I have cloth', "I don't want cloth"],
      ['Je veux acheter du tissu', 'Je veux vendre du tissu', "J'ai du tissu", 'Je ne veux pas de tissu'],
      ex='"Achọrọ m" = I want, "ịzụta" = to buy, "akwa" = cloth.', exf='« Achọrọ m » = je veux, « ịzụta » = acheter, « akwa » = tissu.'),
    cloth(B+'q15', 'Achọrọ m ịzụta akwa.', 'akwa', 'woman', ['uwe', 'ichafu', 'bag'],
          'Adaeze\'s friend wants to buy cloth: hand it over.', "L'amie d'Adaeze veut acheter du tissu : donne-le."),
    m(B+'q16', 'Too expensive! You offer less. What do you say?', 'Trop cher ! Tu proposes moins. Que dis-tu ?', 'Biko, belata ya.',
      ['Biko, belata ya.', 'Ọ dị ọnụ ala.', 'Nye m abụọ.', 'Ka ọ dị.']),
    ty(B+'q17', 'Type "buy" in Igbo', 'Écris « acheter » en igbo', 'zụta', accept=['zuta']),
    cloth(B+'q18', 'Were ego. Ọ dị ọnụ ala!', 'money', 'woman', ['akwa', 'shoes', 'okpu'],
          'She is happy: "ọ dị ọnụ ala" = it\'s cheap! Take the money.', 'Elle est contente : « ọ dị ọnụ ala » = c\'est bon marché ! Prends l\'argent.'),
    m(B+'q19', 'In "oke ọnụ", what does "ọnụ" mean?', 'Dans « oke ọnụ », que veut dire « ọnụ » ?', 'price', ['price', 'cloth', 'day', 'hand'], ['prix', 'tissu', 'jour', 'main'],
      ex='Ọnụ = mouth, and also price (and an opening: ọnụ ụzọ = doorway).', exf='Ọnụ = bouche, et aussi prix (et une ouverture : ọnụ ụzọ = l\'entrée).'),
    m(B+'q20', 'A good bargain! Adaeze laughs. What does she say?', 'Une bonne affaire ! Adaeze rit. Que dit-elle ?', 'You know how to bargain!',
      ['You know how to bargain!', 'You are late!', 'Go and sleep!', 'The market is closed!'],
      ['Tu sais marchander !', 'Tu es en retard !', 'Va dormir !', 'Le marché est fermé !'],
      ex='"Ị ma" = you know, "ịzụ ahịa" = to buy at the market, to bargain.', exf='« Ị ma » = tu sais, « ịzụ ahịa » = faire le marché, marchander.',
      talk=talk('ada', 'Ị ma ịzụ ahịa!', True)),
]

# ── Lesson 4: Ahụ, the body (touch it on your own character) ──────────────────────────────────────────
H = 'ig-s5d-'
L4 = [
    body(H+'q1', 'Metụ isi gị aka.', 'head', 'woman', '"Metụ … aka" = touch … (with your hand), "isi" = head, "gị" = your.',
         '« Metụ … aka » = touche … (de la main), « isi » = tête, « gị » = ta.'),
    m(H+'q2', 'What is "isi"?', 'Que veut dire « isi » ?', 'head', ['head', 'hand', 'eye', 'foot'], ['tête', 'main', 'œil', 'pied']),
    body(H+'q3', 'Metụ anya gị aka.', 'eye', 'ugo', '"Anya" = eye.', '« Anya » = œil.'),
    m(H+'q4', 'What is "anya"?', 'Que veut dire « anya » ?', 'eye', ['eye', 'ear', 'nose', 'mouth'], ['œil', 'oreille', 'nez', 'bouche']),
    body(H+'q5', 'Metụ imi gị aka.', 'nose', 'elder', '"Imi" = nose.', '« Imi » = nez.'),
    body(H+'q6', 'Metụ ọnụ gị aka.', 'mouth', 'woman', '"Ọnụ" = mouth (and price, at the market!).', '« Ọnụ » = bouche (et prix, au marché !).'),
    m(H+'q7', 'What is "ntị"?', 'Que veut dire « ntị » ?', 'ear', ['ear', 'eye', 'head', 'nose'], ['oreille', 'œil', 'tête', 'nez'],
      ex='"Ntị" = ear. "Gee ntị!" = listen! (give ear).', exf='« Ntị » = oreille. « Gee ntị ! » = écoute ! (prête l\'oreille).'),
    body(H+'q8', 'Metụ ntị gị aka.', 'ear', 'ugo', '"Ntị" = ear.', '« Ntị » = oreille.'),
    ty(H+'q9', 'Type "head" in Igbo', 'Écris « tête » en igbo', 'isi'),
    body(H+'q10', 'Weli aka gị elu!', 'hand', 'elder', '"Weli" = lift, "aka" = hand / arm, "elu" = up: put your hand up! Tap your hand.',
         '« Weli » = lève, « aka » = main / bras, « elu » = en haut : lève la main ! Touche ta main.'),
    m(H+'q11', 'What is "aka"?', 'Que veut dire « aka » ?', 'hand, arm', ['hand, arm', 'leg, foot', 'head', 'belly'], ['main, bras', 'jambe, pied', 'tête', 'ventre']),
    body(H+'q12', 'Metụ afọ gị aka.', 'belly', 'woman', '"Afọ" = belly. Ugo after the kitchen: "Afọ m juru!" (my belly is full).',
         '« Afọ » = ventre. Ugo après la cuisine : « Afọ m juru ! » (mon ventre est plein).'),
    body(H+'q13', 'Metụ ụkwụ gị aka.', 'leg', 'ugo', '"Ụkwụ" = leg and foot: akpụkpọ ụkwụ (shoes) go on it.',
         '« Ụkwụ » = jambe et pied : les akpụkpọ ụkwụ (chaussures) vont dessus.'),
    m(H+'q14', 'Where does the okpu (cap) go?', 'Où va le okpu (bonnet) ?', 'n\'isi', ["n'isi", "n'ụkwụ", "n'aka", "n'afọ"],
      ex='On the head: n\'isi (na + isi).', exf='Sur la tête : n\'isi (na + isi).'),
    m(H+'q15', 'Where do akpụkpọ ụkwụ (shoes) go?', 'Où vont les akpụkpọ ụkwụ (chaussures) ?', "n'ụkwụ", ["n'ụkwụ", "n'isi", "n'aka", "n'anya"],
      ex='On the feet: n\'ụkwụ.', exf='Aux pieds : n\'ụkwụ.'),
    ty(H+'q16', 'Type "eye" in Igbo', 'Écris « œil » en igbo', 'anya'),
    body(H+'q17', 'Biko, metụ isi gị aka.', 'head', 'elder', '"Isi" = head.', '« Isi » = tête.'),
    m(H+'q18', 'What does "Gee ntị!" mean?', 'Que veut dire « Gee ntị ! » ?', 'Listen!', ['Listen!', 'Look!', 'Eat!', 'Come!'], ['Écoute !', 'Regarde !', 'Mange !', 'Viens !'],
      ex='"Gee ntị" = give ear: listen!', exf='« Gee ntị » = prête l\'oreille : écoute !'),
    body(H+'q19', 'Metụ anya gị aka, biko.', 'eye', 'woman', '"Anya" = eye.', '« Anya » = œil.'),
    body(H+'q20', 'Ugbu a, metụ ụkwụ gị aka!', 'leg', 'ugo', '"Ugbu a" = now. Head, eyes, ears, mouth, nose, hands, belly, feet: done!',
         '« Ugbu a » = maintenant. Tête, yeux, oreilles, bouche, nez, mains, ventre, pieds : fini !'),
]

# ── Lesson 6: Ụbọchị Nkwọ: a day at the market (everything together) ─────────────────────────────────
Y = 'ig-s5f-'
L6 = [
    m(Y+'q1', 'Morning. Ugo comes to your house. What does he say?', 'Le matin. Ugo vient chez toi. Que dit-il ?', "Good morning! It's market day. Let's go to the market!",
      ["Good morning! It's market day. Let's go to the market!", "Good night! See you tomorrow.", "Welcome! Sit down.", "Sorry! I'm late."],
      ["Bonjour ! C'est jour de marché. Allons au marché !", 'Bonne nuit ! À demain.', 'Bienvenue ! Assieds-toi.', 'Pardon ! Je suis en retard.'],
      ex='"Ka anyị gaa ahịa" = let us go to the market.', exf='« Ka anyị gaa ahịa » = allons au marché.', talk=talk('ugo', 'Ụtụtụ ọma! Taa bụ Nkwọ. Ka anyị gaa ahịa!', True)),
    cloth(Y+'q2', 'Ndewo! Achọrọ m ịchafụ.', 'ichafu', 'woman', ['okpu', 'bag', 'akwa'],
          'First customer: a head-tie.', 'Première cliente : un foulard.'),
    m(Y+'q3', 'The head-tie is ₦50. The customer says "Ọ dị oke ọnụ!" What does she mean?', 'Le foulard coûte 50 ₦. La cliente dit « Ọ dị oke ọnụ ! ». Que veut-elle dire ?',
      "It's too expensive!", ["It's too expensive!", "It's very nice!", "It's cheap!", "It's too small!"],
      ["C'est trop cher !", "C'est très joli !", "C'est bon marché !", "C'est trop petit !"],
      ex='"Oke ọnụ" = big price.', exf='« Oke ọnụ » = gros prix.'),
    cloth(Y+'q4', 'Ọ dị mma. Were ego.', 'money', 'woman', ['ichafu', 'shoes', 'uwe'],
          'Deal: take the money.', "Marché conclu : prends l'argent."),
    body(Y+'q5', 'Ọ dị gị mma! Metụ isi gị aka.', 'head', 'woman', 'She ties it on her head: "Metụ isi gị aka" = touch your head (where it goes).',
         'Elle le noue sur la tête : « Metụ isi gị aka » = touche ta tête (là où il va).'),
    m(Y+'q6', 'Ugo is hungry. He goes to the food stall. What does he ask for?', 'Ugo a faim. Il va à l\'étal de nourriture. Que demande-t-il ?', 'Corn and ube',
      ['Corn and ube', 'Rice and eggs', 'Soap and bread', 'Water and kola'], ['Du maïs et des ube', 'Du riz et des œufs', 'Du savon et du pain', "De l'eau et de la kola"],
      ex='"Ọka na ube" = corn and ube (na = and): the favourite market snack.', exf='« Ọka na ube » = maïs et ube (na = et) : le goûter préféré au marché.',
      talk=talk('ugo', 'Biko, nye m ọka na ube.')),
    s4.s3.sell(Y+'q7', 'Biko, nye m ọka.', 'corn', 'ugo', ['pear', 'yam', 'pepper'],
               'You help at the food stall too: corn for Ugo.', 'Tu aides aussi à l\'étal de nourriture : du maïs pour Ugo.'),
    s4.s3.sell(Y+'q8', 'Nye m ube atọ.', 'pear', 'ugo', ['corn', 'plantain', 'yam'],
               '"Ube" = African pear. (Three, but the scene gives the basket.)', '« Ube » = poire africaine. (Trois, mais la scène donne le panier.)'),
    m(Y+'q9', 'What day is it today in this story?', 'Quel jour est-on dans cette histoire ?', 'Nkwọ', ['Nkwọ', 'Eke', 'Orie', 'Afọ']),
    cloth(Y+'q10', 'Achọrọ m okpu uhie.', 'okpu', 'elder', ['uwe', 'ichafu', 'bag'],
          'The elder wants the red cap.', "L'ancien veut le bonnet rouge."),
    m(Y+'q11', 'The elder pays ₦60. How do you say 60?', "L'ancien paie 60 ₦. Comment dit-on 60 ?", 'iri isii', ['iri isii', 'iri ise', 'iri asaa', 'isii'],
      ex='iri isii = six tens = 60.', exf='iri isii = six dizaines = 60.'),
    cloth(Y+'q12', 'Were ego, nwa m.', 'money', 'elder', ['okpu', 'akwa', 'shoes'],
          'Take the elder\'s money.', "Prends l'argent de l'ancien."),
    ty(Y+'q13', 'Type "market" in Igbo', 'Écris « marché » en igbo', 'ahịa', accept=['ahia']),
    cloth(Y+'q14', 'Nye m uwe ọcha.', 'uwe', 'ugo', ['akwa', 'okpu', 'bag'],
          '"Uwe ọcha" = the white shirt.', '« Uwe ọcha » = la chemise blanche.'),
    m(Y+'q15', 'Ugo asks if the shirt is cheap. What does he say?', 'Ugo demande si la chemise est bon marché. Que dit-il ?', 'Ọ dị ọnụ ala?',
      ['Ọ dị ọnụ ala?', 'Ọ dị oke ọnụ!', 'Ọ bụ uwe ọcha.', 'Nye m okpu.']),
    cloth(Y+'q16', 'Achọghị m akwa. Nye m akpa.', 'bag', 'woman', ['akwa', 'uwe', 'shoes'],
          'Not the cloth: the bag.', 'Pas le tissu : le sac.'),
    m(Y+'q17', 'Evening. The market closes. What does Adaeze say?', 'Le soir. Le marché ferme. Que dit Adaeze ?', 'Good evening! See you on market day.',
      ['Good evening! See you on market day.', 'Good morning! Welcome.', 'Sit down and eat!', 'Go to school!'],
      ['Bonsoir ! À bientôt le jour de marché.', 'Bonjour ! Bienvenue.', 'Assieds-toi et mange !', "Va à l'école !"],
      talk=talk('ada', "Mgbede ọma! Ka anyị hụ n'ụbọchị Nkwọ.", True)),
    m(Y+'q18', 'The next Nkwọ is in 4 days. Why 4?', 'Le prochain Nkwọ est dans 4 jours. Pourquoi 4 ?', 'The Igbo week has 4 market days',
      ['The Igbo week has 4 market days', 'Adaeze is tired', 'It rains for 4 days', 'The market is far'],
      ['La semaine igbo a 4 jours de marché', 'Adaeze est fatiguée', 'Il pleut 4 jours', 'Le marché est loin']),
    ty(Y+'q19', 'Type "Thank you" in Igbo', 'Écris « Merci » en igbo', 'Daalụ', accept=['Daalu']),
    m(Y+'q20', 'At home, Ugo is tired. What does he say?', 'À la maison, Ugo est fatigué. Que dit-il ?', 'My legs are tired!',
      ['My legs are tired!', 'My head is big!', 'My cap is red!', 'My bag is full!'],
      ['Mes jambes sont fatiguées !', 'Ma tête est grosse !', 'Mon bonnet est rouge !', 'Mon sac est plein !'],
      ex='"Ụkwụ m" = my legs, "na-ada mbà" = are tired (losing strength).', exf='« Ụkwụ m » = mes jambes, « na-ada mbà » = sont fatiguées.',
      talk=talk('ugo', 'Ụkwụ m na-ada mbà!', True)),
]


def renumber(ex, prefix):
    out = []
    for k, e in enumerate(ex, 1):
        e = json.loads(json.dumps(e)); e['id'] = f'{prefix}{k}'; out.append(e)
    return out


rng = random.Random(512)
plain = lambda L: [e for e in L if 'talk' not in e and 'act' not in e]
acts = lambda L: [e for e in L if 'act' in e]
R = renumber(sum((rng.sample(plain(L), 4) + rng.sample(acts(L), 1) for L in (L1, L3, L4)), []) +
             rng.sample(plain(L2), 5), 'ig-s5r-q')
rng.shuffle(R)
mix = sum((rng.sample(plain(L), 3) for L in (L1, L2, L3, L4)), []) + rng.sample(plain(L6), 3)
rng.shuffle(mix)
BOSS = [
    m('ig-s5t-q1', 'Mama Ngozi, the cloth queen of Nkwọ, tests you. What does she say?', 'Mama Ngozi, la reine du tissu de Nkwọ, te teste. Que dit-elle ?',
      'Today is your market test!', ['Today is your market test!', 'Today the market is closed!', 'Go home today!', 'Today is Eke!'],
      ["Aujourd'hui c'est ton examen du marché !", "Aujourd'hui le marché est fermé !", "Rentre aujourd'hui !", "Aujourd'hui c'est Eke !"],
      ex='"Taa bụ" = today is, "ụbọchị ule gị" = your test day.', exf='« Taa bụ » = aujourd\'hui c\'est, « ụbọchị ule gị » = ton jour d\'examen.',
      talk=talk('ada', 'Taa bụ ụbọchị ule gị!', True)),
    cloth('ig-s5t-q2', 'Achọghị m okpu. Nye m ịchafụ.', 'ichafu', 'woman', ['okpu', 'bag', 'uwe'], 'Not the cap: the head-tie.', 'Pas le bonnet : le foulard.'),
    body('ig-s5t-q3', 'Metụ ntị gị aka.', 'ear', 'elder', '"Ntị" = ear.', '« Ntị » = oreille.'),
    *renumber(mix, 'ig-s5t-m'),
    cloth('ig-s5t-q19', 'Ọ dị mma. Were ego.', 'money', 'ugo', ['akwa', 'shoes', 'uwe'], 'Deal: take the money.', "Marché conclu : prends l'argent."),
    m('ig-s5t-q20', 'You passed! What does Mama Ngozi say?', 'Tu as réussi ! Que dit Mama Ngozi ?', 'You are a market expert!',
      ['You are a market expert!', 'You are a visitor!', 'You are late!', 'You are tired!'],
      ['Tu es un expert du marché !', 'Tu es un visiteur !', 'Tu es en retard !', 'Tu es fatigué !'],
      ex='"Ọkachamara" = expert. Your new title: Ọkachamara Ahịa!', exf='« Ọkachamara » = expert. Ton nouveau titre : Ọkachamara Ahịa !',
      talk=talk('ada', 'Ị bụ ọkachamara ahịa!', True)),
]


def lesson(i, num, title, titleFr, ex):
    body_ = json.dumps({'id': i, 'stageId': 'igbo-stage-5', 'lessonNumber': num, 'type': 'vocabulary', 'title': title,
                        'titleFr': titleFr, 'xpReward': 15, 'exercises': ex}, ensure_ascii=False, indent=2)
    return '\n'.join('  ' + l for l in body_.split('\n')) + ','


def main():
    for L in (L1, L2, L3, L4, R, L6, BOSS):
        assert len(L) == 20, len(L)
    block = '\n'.join([START,
        lesson('ig-s5-1', 29, 'Uwe: at the cloth stall', "Uwe : à l'étal de tissus", L1),
        lesson('ig-s5-2', 30, 'Eke, Orie, Afọ, Nkwọ: market days', 'Eke, Orie, Afọ, Nkwọ : les jours de marché', L2),
        lesson('ig-s5-3', 31, 'Ọ dị oke ọnụ! Bargaining', 'Ọ dị oke ọnụ ! Marchander', L3),
        lesson('ig-s5-4', 32, 'Ahụ: the body', 'Ahụ : le corps', L4),
        lesson('ig-s5-5', 33, 'Revision 5: the market chest', 'Révision 5 : le coffre du marché', R),
        lesson('ig-s5-6', 34, 'Ụbọchị Nkwọ: a day at the market', 'Ụbọchị Nkwọ : une journée au marché', L6),
        lesson('ig-s5-7', 35, 'Ule ahịa Nkwọ: the market test', "Ule ahịa Nkwọ : l'examen du marché", BOSS), END])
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
