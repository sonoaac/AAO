"""Amharic stage 5, ገበያ (the big market, like Merkato in Addis Ababa): 3 sections x 7 lessons (12/18, notes/amharic-plan.md).
Mirrors IGBO / MOORE stage 5 lesson for lesson:
  1 At the market (ቀሚስ / ነጠላ / ጋቢ at the cloth stall, the days ሰኞ .. እሁድ, bargaining, the body)
  2 Health (አሞኛል, where it hurts on your own character, ሆስፒታል + ሐኪም + መድኃኒት, እግዚአብሔር ይማርዎ)
  3 Getting around (አውቶቡስ, ታክሲ, ባጃጅ, ጋሪ; ቅርብ / ሩቅ, ወራጅ አለ!, ይጠብቁኝ!, መልካም ጉዞ / እንኳን ደህና መጡ)
Scenes: cloth stall, body (the learner's avatar), crossroads, shop (paying in 10-birr notes, see amharic_stage4.py).
Body commands use the polite "… ያሳዩ" (show …) + the part with "-ዎን" (your): ራስዎን ያሳዩ = show your head.
Words checked with Downloads/Afroslang_tests/amharic_dict/amdict.py (notes/amharic-dictionary-check.md); native review.
Run AFTER amharic_stage4.py:  python art/lessons/amharic_stage5.py"""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('lk', HERE / 'amharic_kit.py')
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
spec4 = importlib.util.spec_from_file_location('l4', HERE / 'amharic_stage4.py')
l4 = importlib.util.module_from_spec(spec4); spec4.loader.exec_module(l4)
m, ty, talk, road, WHO = lk.m, lk.ty, lk.talk, lk.road, lk.WHO
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
cloth, pay, shop = l4.cloth, l4.pay, l4.shop
START, END = '  // >>> stage-5 (art/lessons/amharic_stage5.py)', '  // <<< stage-5'

# labels must match BODY_PARTS in src/features/lessons/BodyScene.tsx
BP = {'head': ('Head', 'Tête'), 'eye': ('Eyes', 'Yeux'), 'nose': ('Nose', 'Nez'), 'mouth': ('Mouth', 'Bouche'), 'ear': ('Ear', 'Oreille'),
      'hand': ('Hand', 'Main'), 'belly': ('Belly', 'Ventre'), 'leg': ('Leg and foot', 'Jambe et pied')}


def body(i, line, goal, npc, ex, exf):
    others = [k for k in BP if k != goal][:3]
    keys = sorted([goal] + others, key=list(BP).index)
    return m(i, f'Do what {WHO[npc]} says: "{line}"', f'Fais ce que dit {WHO[npc]} : « {line} »', BP[goal][0],
             [BP[k][0] for k in keys], [BP[k][1] for k in keys], BP[goal][1], ex, exf,
             act={'scene': 'body', 'line': line, 'npc': npc})


# ══ Section 1: at the market ══
A = 'am-k5a1-'
A1 = topic(A, [
    ('ገበያ', 'Market', 'Marché', '"ገበያ" = market; Merkato (መርካቶ) in Addis Ababa is one of the biggest open markets in Africa.', "« ገበያ » = marché ; Merkato (መርካቶ) à Addis-Abeba est l'un des plus grands marchés à ciel ouvert d'Afrique."),
    ('ደንበኛ', 'Regular customer', 'Client fidèle', '"ደንበኛ" = the customer who always comes back to the same seller.', "« ደንበኛ » = le client qui revient toujours chez le même vendeur."),
    ('ቀሚስ', 'Dress', 'Robe', '"ሀበሻ ቀሚስ" = the white cotton dress with a woven, coloured border (ጥለት).', "« ሀበሻ ቀሚስ » = la robe de coton blanc à bordure tissée colorée (ጥለት)."),
    ('ጋቢ', 'Gabi (thick cotton shawl)', 'Gabi (épais châle de coton)', '"ጋቢ" = the thick, warm cotton wrap; ነጠላ is the thin one.', "« ጋቢ » = l'épais châle chaud ; ነጠላ est le fin."),
    ('ሱሪ', 'Trousers', 'Pantalon', None, None),
    ('መርካቶ', 'Merkato (the big market)', 'Merkato (le grand marché)', None, None),
], [
    (1, cloth(None, 'ጨርቁን ይስጡኝ።', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], 'White cotton cloth with coloured borders hangs all along the stalls.',
              "Le tissu de coton blanc à bordures colorées pend tout le long des étals.")),
    (4, cloth(None, 'ሸሚዙን እፈልጋለሁ።', 'uwe', 'elder', ['akwa', 'okpu', 'shoes'], '"ሸሚዝ" = shirt.', "« ሸሚዝ » = chemise.")),
    (7, cloth(None, 'ቦርሳውን ይስጡኝ።', 'bag', 'ugo', ['akwa', 'uwe', 'ichafu'], '"ቦርሳውን" = the bag.', "« ቦርሳውን » = le sac.")),
    (10, cloth(None, 'ቆንጆውን ነጠላ ይስጡኝ።', 'ichafu', 'woman', ['okpu', 'shoes', 'bag'], '"ቆንጆውን" = the beautiful one: the pretty netela.', "« ቆንጆውን » = le beau : le joli netela.")),
    (13, m(None, 'A seller calls you "ደንበኛዬ!" What does it mean?', "Une vendeuse t'appelle « ደንበኛዬ ! » Que veut-elle dire ?", 'My regular customer',
           ['My regular customer', 'Thief', 'Teacher', 'Stranger'], ['Mon client fidèle', 'Voleur', 'Enseignant', 'Étranger'],
           talk=talk('woman', 'ደንበኛዬ፣ ይምጡ!', True, 'ሰላም!'))),
    (16, cloth(None, 'ገንዘቡን ይውሰዱ፣ ደንበኛዬ።', 'money', 'woman', ['akwa', 'uwe', 'shoes'], 'Take the money.', "Prends l'argent.")),
    (19, cloth(None, 'ጫማውን እፈልጋለሁ።', 'shoes', 'ugo', ['akwa', 'okpu', 'bag'], 'The shoes ("ጫማ" = shoes).', "Les chaussures (« ጫማ » = chaussures).")),
])

A = 'am-k5a2-'
A2 = topic(A, [
    ('ሰኞ', 'Monday', 'Lundi', None, None),
    ('ማክሰኞ', 'Tuesday', 'Mardi', '"ማክሰኞ" = the day after ሰኞ (Monday).', "« ማክሰኞ » = le jour après ሰኞ (lundi)."),
    ('ረቡዕ', 'Wednesday', 'Mercredi', '"ረቡዕ" = Wednesday: an Orthodox fasting day, no meat or milk.', "« ረቡዕ » = mercredi : un jour de jeûne orthodoxe, sans viande ni lait."),
    ('ሐሙስ', 'Thursday', 'Jeudi', None, None),
    ('ዓርብ', 'Friday', 'Vendredi', '"ዓርብ" = Friday: the big prayer at the mosque, and a fasting day for Orthodox Christians.', "« ዓርብ » = vendredi : la grande prière à la mosquée, et un jour de jeûne pour les orthodoxes."),
    ('ቅዳሜ', 'Saturday', 'Samedi', None, None),
    ('እሁድ', 'Sunday', 'Dimanche', None, None),
], [
    (1, m(None, 'ዓርብ is the day of the big prayer at the mosque. Which day is it?', 'ዓርብ est le jour de la grande prière à la mosquée. Quel jour est-ce ?', 'Friday',
          ['Friday', 'Sunday', 'Monday', 'Wednesday'], ['Vendredi', 'Dimanche', 'Lundi', 'Mercredi'],
          ex='ሰኞ, ማክሰኞ, ረቡዕ, ሐሙስ, ዓርብ, ቅዳሜ, እሁድ: Monday to Sunday.', exf="ሰኞ, ማክሰኞ, ረቡዕ, ሐሙስ, ዓርብ, ቅዳሜ, እሁድ : de lundi à dimanche.")),
    (5, m(None, 'ዛሬ ሰኞ ነው። ነገ …?', "ዛሬ ሰኞ ነው። ነገ … ?", 'ማክሰኞ',
          ['ማክሰኞ', 'እሁድ', 'ዓርብ', 'ቅዳሜ'], ex='Today Monday, tomorrow Tuesday.', exf="Aujourd'hui lundi, demain mardi.")),
    (9, m(None, 'Many families go to church (ቤተ ክርስቲያን) on this day, after Saturday. Which day?', "Beaucoup de familles vont à l'église (ቤተ ክርስቲያን) ce jour-là, après samedi. Quel jour ?", 'እሁድ',
          ['እሁድ', 'ሰኞ', 'ረቡዕ', 'ሐሙስ'], ex='In Ethiopia, Orthodox Christians, Muslims and others live side by side: ዓርብ at the mosque, እሁድ at church.',
          exf="En Éthiopie, orthodoxes, musulmans et autres vivent côte à côte : ዓርብ à la mosquée, እሁድ à l'église.")),
    (13, m(None, 'Wednesday comes after Tuesday. Which day?', 'Mercredi vient après mardi. Lequel ?', 'ረቡዕ', ['ረቡዕ', 'ማክሰኞ', 'ቅዳሜ', 'እሁድ'])),
    (17, ty(None, 'Type "Thursday" in Amharic.', 'Écris « jeudi » en amharique.', 'ሐሙስ')),
])

A = 'am-k5a3-'
A3 = topic(A, [
    ('ዋጋው ውድ ነው', 'The price is high', 'Le prix est élevé', '"ዋጋው" = the price, "ውድ ነው" = is dear.', "« ዋጋው » = le prix, « ውድ ነው » = est cher."),
    ('ትንሽ ይቀንሱ', 'Lower it a little', 'Baissez un peu', None, None),
    ('ጨምሩልኝ', 'Add a little for me', 'Ajoutez-moi un peu', '"ጨምሩ" = add, "-ልኝ" = for me: a good customer asks for a little extra.', "« ጨምሩ » = ajoutez, « -ልኝ » = pour moi : un bon client demande un petit plus."),
    ('አልችልም', 'I cannot', 'Je ne peux pas', '"አል-…-ም" = not: እችላለሁ (I can), አልችልም (I cannot).', "« አል-…-ም » = ne … pas : እችላለሁ (je peux), አልችልም (je ne peux pas)."),
    ('ዋጋ', 'Price', 'Prix', None, None),
    ('እሺ', 'OK, all right', "D'accord", None, None),
], [
    (1, m(None, 'The cloth is 50 birr. You think it is too much. What do you say?', 'Le tissu coûte 50 birr. Tu trouves ça trop. Que dis-tu ?', 'ዋጋው ውድ ነው፣ ትንሽ ይቀንሱ',
          ['ዋጋው ውድ ነው፣ ትንሽ ይቀንሱ', 'መልሱን ይስጡኝ', 'ቆንጆ ነው', 'አመሰግናለሁ'])),
    (5, m(None, 'The seller: "አልችልም፣ አልቀንስም።" What does she mean?', 'La vendeuse : « አልችልም፣ አልቀንስም። » Que veut-elle dire ?', 'I cannot lower it',
          ['I cannot lower it', 'I will lower it', 'It is free', 'Come tomorrow'], ['Je ne peux pas baisser', 'Je vais baisser', "C'est gratuit", 'Revenez demain'],
          talk=talk('woman', 'አልችልም፣ አልቀንስም።', False))),
    (9, pay(None, 'እሺ፣ አርባ ብር።', 40, 'woman', 'A deal: 40 birr.', "Marché conclu : 40 birr.")),
    (13, m(None, 'You buy a lot. You smile and ask for a little extra. What do you say?', 'Tu achètes beaucoup. Tu souris et demandes un petit plus. Que dis-tu ?', 'ጨምሩልኝ',
           ['ጨምሩልኝ', 'ትንሽ ይቀንሱ', 'አልችልም', 'አለቀ'])),
    (17, pay(None, 'ሁሉም ሃምሳ ብር።', 50, 'elder', '50 birr in all.', "50 birr en tout.")),
])

A = 'am-k5a4-'
A4 = topic(A, [
    ('ራስ', 'Head', 'Tête', '"ራስ" = head; it is also a noble title: Ras Tafari.', "« ራስ » = tête ; c'est aussi un titre de noblesse : Ras Tafari."),
    ('ዓይን', 'Eye', 'Œil', None, None),
    ('አፍንጫ', 'Nose', 'Nez', None, None),
    ('አፍ', 'Mouth', 'Bouche', None, None),
    ('ጆሮ', 'Ear', 'Oreille', None, None),
    ('እጅ', 'Hand', 'Main', None, None),
    ('እግር', 'Leg, foot', 'Jambe, pied', None, None),
], [
    (2, body(None, 'ራስዎን ያሳዩ።', 'head', 'woman', '"ያሳዩ" = show; "ራስዎን" = your head.', "« ያሳዩ » = montrez ; « ራስዎን » = votre tête.")),
    (5, body(None, 'ዓይንዎን ያሳዩ።', 'eye', 'ugo', '"ዓይን" = eye.', "« ዓይን » = œil.")),
    (8, body(None, 'አፍንጫዎን ያሳዩ።', 'nose', 'woman', '"አፍንጫ" = nose.', "« አፍንጫ » = nez.")),
    (11, body(None, 'አፍዎን ያሳዩ።', 'mouth', 'elder', '"አፍ" = mouth.', "« አፍ » = bouche.")),
    (14, body(None, 'ጆሮዎን ያሳዩ።', 'ear', 'ugo', '"ጆሮ" = ear.', "« ጆሮ » = oreille.")),
    (17, body(None, 'እጅዎን ያሳዩኝ።', 'hand', 'woman', '"ያሳዩኝ" = show me. እጅ = hand.', "« ያሳዩኝ » = montrez-moi. እጅ = main.")),
    (20, body(None, 'እግርዎን ያሳዩ።', 'leg', 'elder', '"እግር" = leg and foot.', "« እግር » = jambe et pied.")),
])

A5 = revision('am-k5a5-', [A1, A2, A3, A4])

A6 = day('am-k5a6-', [
    (1, m(None, 'Saturday morning: Meron says "ወደ መርካቶ እንሂድ!" What does she want?', 'Samedi matin : Meron dit « ወደ መርካቶ እንሂድ ! » Que veut-elle ?', 'To go to Merkato',
          ['To go to Merkato', 'To sleep', 'To cook', 'To go to school'], ['Aller à Merkato', 'Dormir', 'Cuisiner', "Aller à l'école"],
          ex='"እንሂድ" = let us go.', exf="« እንሂድ » = allons-y.", talk=talk('woman', 'ወደ መርካቶ እንሂድ!', True))),
    (4, cloth(None, 'ጨርቁን ይስጡኝ።', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], 'The cloth.', "Le tissu.")),
    (7, m(None, 'Too dear! What do you say?', 'Trop cher ! Que dis-tu ?', 'ዋጋው ውድ ነው፣ ትንሽ ይቀንሱ', ['ዋጋው ውድ ነው፣ ትንሽ ይቀንሱ', 'መልሱን ይስጡኝ', 'አልችልም', 'እንሂድ'])),
    (10, pay(None, 'እሺ፣ አርባ ብር።', 40, 'woman', '40 birr.', "40 birr.")),
    (13, body(None, 'ብዙ ሰው አለ! እጅዎን ያሳዩኝ።', 'hand', 'elder', "Big crowd: give Gash Tesfaye your hand so you don't get lost.", "Grande foule : donne la main à Gash Tesfaye pour ne pas te perdre.")),
    (16, cloth(None, 'ጫማውን እፈልጋለሁ።', 'shoes', 'ugo', ['akwa', 'okpu', 'bag'], 'New shoes for Dawit.', "Des chaussures pour Dawit.")),
], [A1, A2, A3, A4])

A7 = boss('am-k5a7-',
          m(None, 'The market test. A seller asks 50 birr for a shirt worth 30. Best answer?', "L'épreuve du marché. Une vendeuse demande 50 birr pour une chemise qui en vaut 30. Meilleure réponse ?",
            'ዋጋው ውድ ነው፣ ትንሽ ይቀንሱ', ['ዋጋው ውድ ነው፣ ትንሽ ይቀንሱ', 'እሺ፣ ይስጡኝ', 'አይ፣ አመሰግናለሁ', 'መልሱን ይስጡኝ'], talk=talk('woman', 'ሃምሳ ብር!', False)),
          m(None, 'The seller laughs: "የገበያ ልጅ ነዎት!" What are you?', 'La vendeuse rit : « የገበያ ልጅ ነዎት ! » Que es-tu ?', 'A child of the market',
            ['A child of the market', 'A stranger', 'A drummer', 'A teacher'], ['Un enfant du marché', 'Un étranger', 'Un tambourineur', 'Un enseignant'],
            ex='"የገበያ ልጅ" = child of the market: your title for this stage!', exf="« የገበያ ልጅ » = enfant du marché : ton titre !",
            talk=talk('woman', 'የገበያ ልጅ ነዎት!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('am-k5a-1', 'መርካቶ: at the cloth stall', 'መርካቶ : au stand de tissus', A1),
      ('am-k5a-2', 'ሰኞ to እሁድ: the days', 'ሰኞ à እሁድ : les jours', A2),
      ('am-k5a-3', 'ትንሽ ይቀንሱ! Bargaining', 'ትንሽ ይቀንሱ ! Marchander', A3),
      ('am-k5a-4', 'ራስ, ዓይን, እጅ: the body', 'ራስ, ዓይን, እጅ : le corps', A4),
      ('am-k5a-5', 'Revision: the market chest', 'Révision : le coffre du marché', A5),
      ('am-k5a-6', 'A Saturday at Merkato', 'Un samedi à Merkato', A6),
      ('am-k5a-7', 'The market test', "L'épreuve du marché", A7)]

# ══ Section 2: health ══
A = 'am-k5b1-'
B1 = topic(A, [
    ('አሞኛል', 'I am ill', 'Je suis malade', '"አሞኛል" = I am ill (word for word: it has made me ill).', "« አሞኛል » = je suis malade (mot à mot : ça m'a rendu malade)."),
    ('ጉንፋን', 'Cold, flu', 'Rhume, grippe', None, None),
    ('ወባ', 'Malaria', 'Paludisme', '"ወባ" = malaria: it lives in the hot lowlands, not up in cool Addis.', "« ወባ » = paludisme : il vit dans les basses terres chaudes, pas dans la fraîche Addis."),
    ('ደክሞኛል', 'I am tired', 'Je suis fatigué', None, None),
    ('ሰውነት', 'Body', 'Corps', None, None),
    ('ደህና ነኝ', 'I am well', 'Je vais bien', None, None),
], [
    (1, m(None, 'Dawit looks pale: "አሞኛል።" What is wrong?', "Dawit est pâle : « አሞኛል። » Qu'est-ce qui ne va pas ?", 'He is ill',
          ['He is ill', 'He is hungry', 'He is happy', 'He is late'], ['Il est malade', 'Il a faim', 'Il est content', 'Il est en retard'],
          talk=talk('ugo', 'አሞኛል…', False))),
    (5, body(None, 'ራስዎን ያሳዩ። ሙቀት አለ?', 'head', 'woman', 'Show your head: is there a fever ("ሙቀት" = heat)?', "Montre ta tête : y a-t-il de la fièvre (« ሙቀት » = chaleur) ?")),
    (9, m(None, 'Meron asks "እንዴት ነዎት?" You feel fine. What do you say?', 'Meron demande « እንዴት ነዎት ? » Tu vas bien. Que dis-tu ?', 'ደህና ነኝ',
          ['ደህና ነኝ', 'አሞኛል', 'ደክሞኛል', 'ጉንፋን'])),
    (13, m(None, '"ወባ" comes with mosquitoes in the hot lowlands. What is it?', "« ወባ » vient avec les moustiques des basses terres chaudes. Qu'est-ce que c'est ?", 'Malaria',
           ['Malaria', 'A food', 'A dance', 'A cloth'], ['Le paludisme', 'Un plat', 'Une danse', 'Un tissu'])),
    (17, ty(None, 'Say you are tired.', 'Dis que tu es fatigué.', 'ደክሞኛል')),
])

A = 'am-k5b2-'
B2 = topic(A, [
    ('ራሴን ያመኛል', 'My head hurts', "J'ai mal à la tête", '"ያመኛል" = it hurts me; "ራሴን" = my head.', "« ያመኛል » = ça me fait mal ; « ራሴን » = ma tête."),
    ('ሆዴን ያመኛል', 'My belly hurts', "J'ai mal au ventre", None, None),
    ('ሆድ', 'Belly, stomach', 'Ventre', None, None),
    ('ምን ያምዎታል?', 'What hurts you? (polite)', "Qu'est-ce qui vous fait mal ?", None, None),
    ('ሕመም', 'Pain, illness', 'Douleur, maladie', None, None),
    ('ወደቅኩ', 'I fell down', 'Je suis tombé', None, None),
], [
    (2, body(None, 'ራስዎን ያምዎታል? ያሳዩ።', 'head', 'woman', 'Does your head hurt? Show it.', "Vous avez mal à la tête ? Montrez-la.")),
    (5, body(None, 'ሆድዎን ያምዎታል? ያሳዩኝ።', 'belly', 'woman', '"ሆድ" = belly.', "« ሆድ » = ventre.")),
    (8, body(None, 'ወደቁ! እግርዎን ያምዎታል? ያሳዩኝ።', 'leg', 'ugo', 'You fell: does your leg hurt?', "Tu es tombé : ta jambe fait mal ?")),
    (11, body(None, 'ጆሮዎን ያምዎታል? ያሳዩ።', 'ear', 'elder', 'Earache?', "Mal à l'oreille ?")),
    (14, m(None, 'The doctor asks "ምን ያምዎታል?" What does she want?', 'Le médecin demande « ምን ያምዎታል ? » Que veut-elle ?', 'Where it hurts',
           ['Where it hurts', 'Your name', 'Your money', 'Your age'], ['Où tu as mal', 'Ton nom', 'Ton argent', 'Ton âge'])),
    (17, ty(None, 'Say your head hurts.', 'Dis que tu as mal à la tête.', 'ራሴን ያመኛል')),
])

A = 'am-k5b3-'
B3 = topic(A, [
    ('ሆስፒታል', 'Hospital', 'Hôpital', None, None),
    ('ሐኪም', 'Doctor', 'Médecin', None, None),
    ('መድኃኒት', 'Medicine', 'Médicament', None, None),
    ('መድኃኒቱን ይውሰዱ', 'Take the medicine', 'Prenez le médicament', None, None),
    ('ያርፉ', 'Rest (polite)', 'Reposez-vous', None, None),
    ('እርዳታ', 'Help', 'Aide', None, None),
], [
    (1, m(None, 'You have a high fever. Where do you go?', 'Tu as une forte fièvre. Où vas-tu ?', 'ሆስፒታል', ['ሆስፒታል', 'ገበያ', 'ትምህርት ቤት', 'ሱቅ'])),
    (5, m(None, 'The doctor: "በቀን ሦስት ጊዜ መድኃኒቱን ይውሰዱ።" What must you do?', 'Le médecin : « በቀን ሦስት ጊዜ መድኃኒቱን ይውሰዱ። » Que dois-tu faire ?', 'Take the medicine three times a day',
          ['Take the medicine three times a day', 'Eat three times a day', 'Come back in three days', 'Sleep for three days'],
          ['Prendre le médicament trois fois par jour', 'Manger trois fois par jour', 'Revenir dans trois jours', 'Dormir trois jours'],
          ex='"በቀን" = a day, "ሦስት ጊዜ" = three times.', exf="« በቀን » = par jour, « ሦስት ጊዜ » = trois fois.")),
    (9, pay(None, 'መድኃኒቱ ሃያ ብር ነው።', 20, 'elder', 'The medicine costs 20 birr.', "Le médicament coûte 20 birr.")),
    (13, m(None, 'The doctor says "ያርፉ!" What should you do?', 'Le médecin dit « ያርፉ ! » Que dois-tu faire ?', 'Rest', ['Rest', 'Run', 'Dance', 'Shop'],
           ['Te reposer', 'Courir', 'Danser', 'Faire des courses'])),
    (17, m(None, 'Who works at the ሆስፒታል?', 'Qui travaille au ሆስፒታል ?', 'ሐኪም', ['ሐኪም', 'ነጋዴ', 'መምህር', 'ደንበኛ'])),
])

A = 'am-k5b4-'
B4 = topic(A, [
    ('እግዚአብሔር ይማርዎ', 'May God heal you (get well)', 'Que Dieu vous guérisse', 'Said to someone who is ill: "ይማርዎ" = may He heal you (polite).', "On le dit à un malade : « ይማርዎ » = qu'Il vous guérisse."),
    ('ጉልበት', 'Strength', 'Force', None, None),
    ('ያመኛል', 'It hurts me', 'Ça me fait mal', None, None),
    ('ጤና', 'Health', 'Santé', None, None),
    ('አሁን ተሻለኝ', 'I am better now', 'Je vais mieux maintenant', '"አሁን" = now, "ተሻለኝ" = I got better.', "« አሁን » = maintenant, « ተሻለኝ » = je vais mieux."),
    ('አሁን', 'Now', 'Maintenant', None, None),
], [
    (1, m(None, 'Dawit is ill. What do you wish him?', 'Dawit est malade. Que lui souhaites-tu ?', 'እግዚአብሔር ይማርዎ',
          ['እግዚአብሔር ይማርዎ', 'አመሰግናለሁ', 'መልካም ልደት', 'ደህና እደሩ'], talk=talk('ugo', 'አሞኛል…', False, 'አመሰግናለሁ!'))),
    (5, m(None, 'Three days later Dawit smiles: "አሁን ተሻለኝ!" How is he?', 'Trois jours plus tard Dawit sourit : « አሁን ተሻለኝ ! » Comment va-t-il ?', 'Better',
          ['Better', 'Worse', 'Hungry', 'Lost'], ['Mieux', 'Plus mal', 'Il a faim', 'Perdu'])),
    (9, m(None, 'What is "ጉልበት"?', "Qu'est-ce que « ጉልበት » ?", 'Strength', ['Strength', 'Medicine', 'Pain', 'Doctor'], ['Force', 'Médicament', 'Douleur', 'Médecin'])),
    (13, body(None, 'እጅዎን ያሳዩኝ፣ እረዳዎታለሁ።', 'hand', 'elder', '"እረዳዎታለሁ" = I will help you.', "« እረዳዎታለሁ » = je vais vous aider.")),
    (17, ty(None, 'Wish someone well when they are ill.', 'Souhaite un bon rétablissement.', 'እግዚአብሔር ይማርዎ')),
])

B5 = revision('am-k5b5-', [B1, B2, B3, B4])

B6 = day('am-k5b6-', [
    (1, m(None, 'Meron wakes up: "አሞኛል፣ ራሴን ያመኛል።" What is wrong?', "Meron se réveille : « አሞኛል፣ ራሴን ያመኛል። » Qu'est-ce qui ne va pas ?", 'She is ill, her head hurts',
          ['She is ill, her head hurts', 'She is hungry', 'She is happy', 'She is late'], ['Elle est malade, elle a mal à la tête', 'Elle a faim', 'Elle est contente', 'Elle est en retard'])),
    (4, body(None, 'ራስዎን ያሳዩ።', 'head', 'woman', 'Emama checks: show your head.', "Emama vérifie : montre ta tête.")),
    (7, m(None, 'Hot head! Where do you take Meron?', "Tête chaude ! Où emmènes-tu Meron ?", 'ሆስፒታል', ['ሆስፒታል', 'ገበያ', 'ትምህርት ቤት', 'ሱቅ'])),
    (10, body(None, 'ምን ያምዎታል? ያሳዩኝ።', 'belly', 'elder', 'The doctor asks what hurts: the belly.', "Le médecin demande ce qui fait mal : le ventre.")),
    (13, pay(None, 'መድኃኒቱ ሰላሳ ብር ነው።', 30, 'elder', 'Pay for the medicine.', "Paie le médicament.")),
    (16, m(None, 'You leave. What do you say to Meron?', 'Tu pars. Que dis-tu à Meron ?', 'እግዚአብሔር ይማርሽ', ['እግዚአብሔር ይማርሽ', 'አመሰግናለሁ', 'ትንሽ ይቀንሱ', 'ወራጅ አለ'],
           ex='"ይማርሽ" = may He heal you, said to a girl or woman (ይማርዎ is the polite form).', exf="« ይማርሽ » = qu'Il te guérisse, à une fille (ይማርዎ est la forme polie).")),
], [B1, B2, B3, B4])

B7 = boss('am-k5b7-',
          m(None, 'The health test. Your belly hurts. Tell the doctor.', "L'épreuve de la santé. Tu as mal au ventre. Dis-le au médecin.", 'ሆዴን ያመኛል',
            ['ሆዴን ያመኛል', 'ራሴን ያመኛል', 'ደህና ነኝ', 'ደክሞኛል'], talk=talk('elder', 'ምን ያምዎታል?', False)),
          m(None, 'The doctor: "ጤናዎን በደንብ ይጠብቃሉ!" What does he say?', 'Le médecin : « ጤናዎን በደንብ ይጠብቃሉ ! » Que dit-il ?', 'You take good care of your health!',
            ['You take good care of your health!', 'You are very ill!', 'Go to the market!', 'Buy a shirt!'],
            ['Vous prenez bien soin de votre santé !', 'Vous êtes très malade !', 'Allez au marché !', 'Achetez une chemise !'],
            ex='"ጤናዎን" = your health, "በደንብ" = well, "ይጠብቃሉ" = you keep, you look after.', exf="« ጤናዎን » = votre santé, « በደንብ » = bien, « ይጠብቃሉ » = vous gardez.",
            talk=talk('elder', 'ጤናዎን በደንብ ይጠብቃሉ!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('am-k5b-1', 'አሞኛል: I am ill', 'አሞኛል : je suis malade', B1),
      ('am-k5b-2', 'ምን ያምዎታል? Where it hurts', "ምን ያምዎታል ? Où vous avez mal", B2),
      ('am-k5b-3', 'ሆስፒታል: doctor and medicine', 'ሆስፒታል : médecin et médicament', B3),
      ('am-k5b-4', 'እግዚአብሔር ይማርዎ: get well', 'እግዚአብሔር ይማርዎ : bon rétablissement', B4),
      ('am-k5b-5', 'Revision: the health chest', 'Révision : le coffre de la santé', B5),
      ('am-k5b-6', 'A day at the clinic', 'Une journée au dispensaire', B6),
      ('am-k5b-7', 'The health test', "L'épreuve de la santé", B7)]

# ══ Section 3: getting around ══
A = 'am-k5c1-'
C1 = topic(A, [
    ('አውቶቡስ', 'Bus', 'Bus', None, None),
    ('መኪና', 'Car', 'Voiture', None, None),
    ('ታክሲ', 'Minibus taxi', 'Minibus taxi', '"ታክሲ" = the blue-and-white minibus that runs set routes in Addis.', "« ታክሲ » = le minibus bleu et blanc qui fait des trajets fixes à Addis."),
    ('ባጃጅ', 'Bajaj (three-wheeler)', 'Bajaj (tricycle)', '"ባጃጅ" = the little blue three-wheeled taxi of Ethiopian towns.', "« ባጃጅ » = le petit taxi bleu à trois roues des villes éthiopiennes."),
    ('ጋሪ', 'Horse cart', 'Charrette à cheval', '"ጋሪ" = the horse-drawn cart still used in many towns.', "« ጋሪ » = la charrette tirée par un cheval, encore utilisée dans beaucoup de villes."),
    ('መንገድ', 'Road, way', 'Route, chemin', None, None),
    ('ጉዞ', 'Journey, trip', 'Voyage', None, None),
], [
    (1, m(None, 'Blue three-wheeled taxis fill the streets of Ethiopian towns. What are they?', "Des taxis bleus à trois roues remplissent les rues des villes éthiopiennes. Qu'est-ce que c'est ?", 'ባጃጅ',
          ['ባጃጅ', 'አውቶቡስ', 'መኪና', 'መንገድ'])),
    (5, road(None, 'ታክሲው የት ነው? ወደ ቀኝ ይታጠፉ!', 'right', 'Where is the taxi? Turn right.', "Où est le taxi ? Tournez à droite.")),
    (9, m(None, 'You travel to Bahir Dar with big bags. Which one takes long trips?', 'Tu pars pour Bahir Dar avec de gros sacs. Lequel fait les longs trajets ?', 'አውቶቡስ',
          ['አውቶቡስ', 'ባጃጅ', 'ጋሪ', 'መንገድ'])),
    (13, road(None, 'ገበያው የት ነው? በቀጥታ ይሂዱ!', 'straight', 'The market: go straight.', "Le marché : tout droit.")),
    (17, m(None, '"ጉዞ" means …?', '« ጉዞ » veut dire … ?', 'Journey', ['Journey', 'Car', 'Road', 'Market'], ['Voyage', 'Voiture', 'Route', 'Marché'])),
])

A = 'am-k5c2-'
C2 = topic(A, [
    ('ቅርብ', 'Near', 'Près', None, None),
    ('ሩቅ', 'Far', 'Loin', None, None),
    ('በእግር', 'On foot', 'À pied', '"በእግር" = with the foot.', "« በእግር » = avec le pied."),
    ('ይፍጠኑ', 'Hurry up (polite)', 'Dépêchez-vous', None, None),
    ('ቶሎ', 'Quickly', 'Vite', None, None),
    ('ቀስ ብለው', 'Slowly (polite)', 'Doucement', None, None),
], [
    (1, m(None, "Gash Tesfaye's house is two minutes away. Meron: \"ቅርብ ነው፣ በእግር ይሂዱ።\" What should you do?", "La maison de Gash Tesfaye est à deux minutes. Meron : « ቅርብ ነው፣ በእግር ይሂዱ። » Que dois-tu faire ?",
          'Walk, it is near', ['Walk, it is near', 'Take a bus', 'Wait', 'Go home'], ["Marcher, c'est près", 'Prendre le bus', 'Attendre', 'Rentrer'])),
    (5, m(None, 'Bahir Dar is far from Addis Ababa. Which fits?', 'Bahir Dar est loin d\'Addis-Abeba. Lequel convient ?', 'ሩቅ', ['ሩቅ', 'ቅርብ', 'በእግር', 'ቶሎ'])),
    (9, road(None, 'ቅርብ ነው። ወደ ግራ ይታጠፉ፣ በእግር ይሂዱ።', 'left', 'Near: go left on foot.', "Près : à gauche, à pied.")),
    (13, m(None, 'The bajaj goes too fast. What do you say?', 'Le bajaj va trop vite. Que dis-tu ?', 'ቀስ ብለው!', ['ቀስ ብለው!', 'ይፍጠኑ!', 'ቶሎ', 'በእግር'])),
    (17, road(None, 'በጣም ሩቅ ነው። ወደ ቤት ይመለሱ።', 'back', 'Too far: go back home.', "Trop loin : rentrez à la maison.")),
])

A = 'am-k5c3-'
C3 = topic(A, [
    ('ወራጅ አለ', 'Someone is getting off! (stop)', 'Quelqu\'un descend ! (arrêtez)', 'What you call out in a minibus taxi to get off: "ወራጅ" = one who gets off.', "Ce qu'on crie dans le minibus pour descendre : « ወራጅ » = celui qui descend."),
    ('ይጠብቁኝ', 'Wait for me (polite)', 'Attendez-moi', None, None),
    ('ይቆዩ', 'Wait, stay (polite)', 'Attendez, restez', None, None),
    ('ሂሳብ', 'Fare, bill', 'Le prix du trajet, l\'addition', None, None),
    ('ሹፌር', 'Driver', 'Chauffeur', None, None),
    ('እዚህ', 'Here', 'Ici', None, None),
], [
    (1, m(None, 'The minibus reaches your stop. What do you call out?', 'Le minibus arrive à ton arrêt. Que cries-tu ?', 'ወራጅ አለ!',
          ['ወራጅ አለ!', 'ይጠብቁኝ!', 'ይፍጠኑ!', 'እንኳን ደህና መጡ!'])),
    (5, pay(None, 'ሂሳብ፣ ሃያ ብር።', 20, 'ugo', 'The fare: 20 birr.', "Le prix du trajet : 20 birr.")),
    (9, m(None, 'You are running to the bus. What do you shout?', 'Tu cours vers le bus. Que cries-tu ?', 'ይጠብቁኝ!', ['ይጠብቁኝ!', 'ወራጅ አለ!', 'ቀስ ብለው!', 'መልካም ጉዞ!'],
          talk=talk('ugo', 'ይፍጠኑ! አውቶቡሱ መጣ!', False))),
    (13, m(None, 'Who drives the bus?', 'Qui conduit le bus ?', 'ሹፌር', ['ሹፌር', 'ሐኪም', 'መምህር', 'ደንበኛ'])),
    (17, pay(None, 'ሁለት ነን፣ ሂሳቡ አርባ ብር ነው።', 40, 'ugo', '"ሁለት ነን" = we are two: 40 birr.', "« ሁለት ነን » = nous sommes deux : 40 birr.")),
])

A = 'am-k5c4-'
C4 = topic(A, [
    ('መልካም ጉዞ', 'Safe journey', 'Bon voyage', '"መልካም" = good, "ጉዞ" = journey.', "« መልካም » = bon, « ጉዞ » = voyage."),
    ('ደህና ይሁኑ', 'Goodbye, stay well (polite)', 'Au revoir, portez-vous bien', None, None),
    ('እንኳን ደህና መጡ', 'Welcome', 'Bienvenue', None, None),
    ('መጣሁ', 'I have come, I am back', 'Je suis arrivé', None, None),
    ('ከተማ', 'Town, city', 'Ville', None, None),
    ('አዲስ አበባ', 'Addis Ababa', 'Addis-Abeba', '"አዲስ አበባ" = new flower: the capital, high in the mountains.', "« አዲስ አበባ » = nouvelle fleur : la capitale, haut dans les montagnes."),
], [
    (1, m(None, 'Dawit leaves for Gondar. What do you say?', 'Dawit part pour Gondar. Que dis-tu ?', 'መልካም ጉዞ', ['መልካም ጉዞ', 'እንኳን ደህና መጡ', 'መጣሁ', 'ወራጅ አለ'],
          talk=talk('ugo', 'ወደ ጎንደር እሄዳለሁ!', True, 'አመሰግናለሁ!'))),
    (5, m(None, 'Dawit comes back. Emama says "እንኳን ደህና መጣህ!" What does he answer?', 'Dawit revient. Emama dit « እንኳን ደህና መጣህ ! » Que répond-il ?', 'አመሰግናለሁ፣ መጣሁ',
          ['አመሰግናለሁ፣ መጣሁ', 'ወራጅ አለ', 'መልካም ጉዞ', 'ይጠብቁኝ'], talk=talk('woman', 'እንኳን ደህና መጣህ!', True, 'አመሰግናለሁ፣ መጣሁ!'))),
    (9, m(None, 'አዲስ አበባ is a big …?', 'አዲስ አበባ est une grande … ?', 'ከተማ', ['ከተማ', 'ቤት', 'መንገድ', 'አውቶቡስ'])),
    (13, road(None, 'ከተማው በቀኝ ነው። ወደ ቀኝ ይታጠፉ!', 'right', 'The road to town: right.', "La route de la ville : à droite.")),
    (17, ty(None, 'Wish someone a safe journey.', 'Souhaite bon voyage.', 'መልካም ጉዞ')),
])

C5 = revision('am-k5c5-', [C1, C2, C3, C4])

C6 = day('am-k5c6-', [
    (1, m(None, 'You go to Merkato by minibus. The ወያላ (helper) calls the stops from the door. Which minibus?', "Tu vas à Merkato en minibus. Le ወያላ (aide) crie les arrêts depuis la porte. Quel minibus ?", 'The one calling "Merkato!"',
          ['The one calling "Merkato!"', 'The one calling "Airport!"', 'Any minibus', 'No minibus'], ['Celui qui crie « Merkato ! »', 'Celui qui crie « Aéroport ! »', "N'importe quel minibus", 'Aucun minibus'])),
    (4, pay(None, 'ሂሳብ፣ ሃያ ብር።', 20, 'ugo', 'The fare.', "Le prix du trajet.")),
    (7, m(None, 'Your stop! You call out:', 'Ton arrêt ! Tu cries :', 'ወራጅ አለ!', ['ወራጅ አለ!', 'ይጠብቁኝ!', 'መልካም ጉዞ!', 'እንኳን ደህና መጡ!'])),
    (10, road(None, 'ገበያው የት ነው? በቀጥታ ይሂዱ!', 'straight', 'Straight to the market.', "Tout droit vers le marché.")),
    (13, road(None, 'ቤቱ የት ነው? ወደ ግራ ይታጠፉ!', 'left', 'Home: left.', "La maison : à gauche.")),
    (16, m(None, 'Emama at the door: "እንኳን ደህና መጣህ!"', 'Emama à la porte : « እንኳን ደህና መጣህ ! »', 'አመሰግናለሁ፣ መጣሁ', ['አመሰግናለሁ፣ መጣሁ', 'መልካም ጉዞ', 'ወራጅ አለ', 'ይፍጠኑ'])),
], [C1, C2, C3, C4])

C7 = boss('am-k5c7-',
          m(None, 'The travel test. You want the bus to wait. What do you shout?', "L'épreuve du voyage. Tu veux que le bus attende. Que cries-tu ?", 'ይጠብቁኝ!',
            ['ይጠብቁኝ!', 'ወራጅ አለ!', 'መልካም ጉዞ!', 'ቀስ ብለው!'], talk=talk('ugo', 'አውቶቡሱ መጣ!', False)),
          m(None, 'Dawit: "መንገዱን ያውቃሉ!" What does he say?', 'Dawit : « መንገዱን ያውቃሉ ! » Que dit-il ?', 'You know the way!',
            ['You know the way!', 'You are lost!', 'Pay the fare!', 'Go home!'], ['Tu connais le chemin !', 'Tu es perdu !', 'Paie le trajet !', 'Rentre !'],
            ex='"መንገዱን" = the road, the way; "ያውቃሉ" = you know.', exf="« መንገዱን » = la route, le chemin ; « ያውቃሉ » = vous savez.", talk=talk('ugo', 'መንገዱን ያውቃሉ!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('am-k5c-1', 'ታክሲ, ባጃጅ: getting around', 'ታክሲ, ባጃጅ : se déplacer', C1),
      ('am-k5c-2', 'ቅርብ, ሩቅ: near and far', 'ቅርብ, ሩቅ : près et loin', C2),
      ('am-k5c-3', 'ወራጅ አለ! In the minibus', 'ወራጅ አለ ! Dans le minibus', C3),
      ('am-k5c-4', 'መልካም ጉዞ, እንኳን ደህና መጡ: leaving and arriving', 'መልካም ጉዞ, እንኳን ደህና መጡ : partir et arriver', C4),
      ('am-k5c-5', 'Revision: the travel chest', 'Révision : le coffre du voyage', C5),
      ('am-k5c-6', 'A trip to Merkato', 'Un voyage à Merkato', C6),
      ('am-k5c-7', 'The travel test', "L'épreuve du voyage", C7)]

if __name__ == '__main__':
    lk.write(START, END, 5, {1: S1, 2: S2, 3: S3})
