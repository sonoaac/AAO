"""Chichewa stage 5, Msika waukulu (the big market, like Lilongwe's Old Town market): 3 sections x 7 lessons (12/15, notes/chichewa-plan.md).
Mirrors shona_stage5.py slot for slot (= IGBO stage 5):
  1 At the market (chitenje / malaya / nsapato at the cloth stall, the days Lolemba .. Lamulungu, bargaining with
    tsitsani + onjezerani, the body)
  2 Health (Ndikudwala, where it hurts on your own character, chipatala + dokotala + mankhwala, Chira msanga)
  3 Getting around (minibasi, basi, galimoto, lole; pafupi / kutali, Ndikutsika pano, ndalama ya minibasi, Ulendo wabwino / Mwafika?)
Scenes: cloth stall, body (the learner's avatar), crossroads, shop (paying). Run AFTER chichewa_stage4.py:
  python art/lessons/chichewa_stage5.py      (every line needs native review)
Body commands use the polite plural (gwirani mutu wanu): it fits anyone."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('lk', HERE / 'chichewa_kit.py')
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
spec4 = importlib.util.spec_from_file_location('l4', HERE / 'chichewa_stage4.py')
l4 = importlib.util.module_from_spec(spec4); spec4.loader.exec_module(l4)
m, ty, talk, road, act, WHO = lk.m, lk.ty, lk.talk, lk.road, lk.act, lk.WHO
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
cloth, pay, shop = l4.cloth, l4.pay, l4.shop
START, END = '  // >>> stage-5 (art/lessons/chichewa_stage5.py)', '  // <<< stage-5'

# labels must match BODY_PARTS in src/features/lessons/BodyScene.tsx (same as lingala_stage5.py)
BP = {'head': ('Head', 'Tête'), 'eye': ('Eyes', 'Yeux'), 'nose': ('Nose', 'Nez'), 'mouth': ('Mouth', 'Bouche'), 'ear': ('Ear', 'Oreille'),
      'hand': ('Hand', 'Main'), 'belly': ('Belly', 'Ventre'), 'leg': ('Leg and foot', 'Jambe et pied')}


def body(i, line, goal, npc, ex, exf):
    others = [k for k in BP if k != goal][:3]
    keys = sorted([goal] + others, key=list(BP).index)
    return m(i, f'Do what {WHO[npc]} says: "{line}"', f'Fais ce que dit {WHO[npc]} : « {line} »', BP[goal][0],
             [BP[k][0] for k in keys], [BP[k][1] for k in keys], BP[goal][1], ex, exf,
             act={'scene': 'body', 'line': line, 'npc': npc})


# ══ Section 1: at the market (Igbo: cloth stall, market days, bargaining, the body, revision, a day at Nkwọ, test) ══
A = 'ny-k5a1-'
A1 = topic(A, [
    ('Msika waukulu', 'The big market', 'Le grand marché', '"Msika waukulu" = the big market. Old Town market in Lilongwe and Limbe market in Blantyre are among the biggest in Malawi.',
     "« Msika waukulu » = le grand marché. Le marché d'Old Town à Lilongwe et celui de Limbe à Blantyre sont parmi les plus grands du Malawi."),
    ('Zovala', 'Clothes', 'Vêtements', None, None),
    ('Kuvala', 'To wear, to dress', "S'habiller, porter", '"Kuvala bwino" = to dress well.', "« Kuvala bwino » = bien s'habiller."),
    ('Gulani', 'Buy (polite)', 'Achetez', None, None),
    ('Wogula', 'Customer', 'Client', '"Wogula" = customer (the one who buys); "wogulitsa" = seller.', "« Wogula » = client (celui qui achète) ; « wogulitsa » = vendeur."),
    ('Thumba', 'Bag, pocket', 'Sac, poche', None, None),
], [
    (1, cloth(None, 'Chonde, ndipatseni chitenje.', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], 'The chitenje is the queen of cloths at the market.', "Le chitenje est la reine des tissus au marché.")),
    (4, cloth(None, 'Ndikufuna malaya awa.', 'uwe', 'elder', ['akwa', 'okpu', 'shoes'], '"Malaya awa" = this shirt.', "« Malaya awa » = cette chemise.")),
    (7, cloth(None, 'Ndipatseni thumba.', 'bag', 'ugo', ['akwa', 'uwe', 'ichafu'], '"Thumba" = bag.', "« Thumba » = sac.")),
    (10, cloth(None, 'Duku lokongola, chonde.', 'ichafu', 'woman', ['okpu', 'shoes', 'bag'], '"Lokongola" = pretty: the pretty head-tie.', "« Lokongola » = joli : le joli foulard.")),
    (13, m(None, 'A seller calls you "Wogula!" What does it mean?', "Une vendeuse t'appelle « Wogula ! » Que veut-il dire ?", 'Customer',
           ['Customer', 'Thief', 'Teacher', 'Stranger'], ['Client', 'Voleur', 'Enseignant', 'Étranger'],
           talk=talk('woman', 'Wogula, bwerani!', True, 'Moni!'))),
    (16, cloth(None, 'Tengani ndalama, wogula.', 'money', 'woman', ['akwa', 'uwe', 'shoes'], 'Take the money.', "Prends l'argent.")),
    (19, cloth(None, 'Ndikufuna nsapato izi.', 'shoes', 'ugo', ['akwa', 'okpu', 'bag'], 'The shoes ("izi" = these).', "Les chaussures (« izi » = celles-ci).")),
])

A = 'ny-k5a2-'
A2 = topic(A, [
    ('Lolemba', 'Monday', 'Lundi', '"Lolemba" = Monday: the day the week of work opens.', "« Lolemba » = lundi : le jour où la semaine de travail s'ouvre."),
    ('Lachiwiri', 'Tuesday', 'Mardi', '"Lachiwiri" = the second (day): -wiri = two.', "« Lachiwiri » = le deuxième (jour) : -wiri = deux."),
    ('Lachitatu', 'Wednesday', 'Mercredi', None, None),
    ('Lachinayi', 'Thursday', 'Jeudi', None, None),
    ('Lachisanu', 'Friday', 'Vendredi', None, None),
    ('Loweruka', 'Saturday', 'Samedi', None, None),
    ('Lamulungu', 'Sunday', 'Dimanche', '"Lamulungu" = the day of God (Mulungu): the day of church.', "« Lamulungu » = le jour de Dieu (Mulungu) : le jour de l'église."),
], [
    (1, m(None, 'Chichewa days after Monday are counted: Lachiwiri = the second. Which day is Lachiwiri?', 'En chichewa les jours après lundi se comptent : Lachiwiri = le deuxième. Quel jour est Lachiwiri ?', 'Tuesday',
          ['Tuesday', 'Sunday', 'Friday', 'Wednesday'], ['Mardi', 'Dimanche', 'Vendredi', 'Mercredi'],
          ex='Lachiwiri 2, Lachitatu 3, Lachinayi 4, Lachisanu 5: like the numbers -wiri, -tatu, -nayi, -sanu.', exf="Lachiwiri 2, Lachitatu 3, Lachinayi 4, Lachisanu 5 : comme les nombres -wiri, -tatu, -nayi, -sanu.")),
    (5, m(None, 'Lero ndi Lolemba. Mawa ndi ...?', "Lero ndi Lolemba. Mawa ndi ... ?", 'Lachiwiri',
          ['Lachiwiri', 'Lamulungu', 'Lachisanu', 'Loweruka'], ex='Today Monday, tomorrow Tuesday.', exf="Aujourd'hui lundi, demain mardi.")),
    (9, m(None, 'The family goes to church on Sunday. Which day?', "La famille va à l'église le dimanche. Quel jour ?", 'Lamulungu', ['Lamulungu', 'Loweruka', 'Lolemba', 'Lachinayi'])),
    (13, m(None, 'Friday is day five. Which day?', 'Vendredi est le jour cinq. Lequel ?', 'Lachisanu', ['Lachisanu', 'Lachitatu', 'Loweruka', 'Lamulungu'])),
    (17, ty(None, 'Type "Saturday" in Chichewa.', 'Écris « samedi » en chichewa.', 'Loweruka')),
])

A = 'ny-k5a3-'
A3 = topic(A, [
    ('Tsitsani', 'Lower it (polite)', 'Baissez', None, None),
    ('Onjezerani', 'Add a little more', 'Ajoutez un peu', '"Onjezerani" = add some more: a good customer asks for a little extra.', "« Onjezerani » = ajoutez-en : un bon client demande un petit plus."),
    ('Ndavomera', 'I agree, deal', "D'accord, marché conclu", None, None),
    ('Sindingathe', 'I cannot', 'Je ne peux pas', None, None),
    ('Zachuluka', 'It is too much', "C'est trop", None, None),
    ('Kulipira', 'To pay', 'Payer', None, None),
], [
    (1, m(None, 'The chitenje is 30 kwacha. You think it is too much. What do you say?', 'Le chitenje coûte 30 kwacha. Tu trouves ça trop. Que dis-tu ?', 'Zachuluka, tsitsani',
          ['Zachuluka, tsitsani', 'Ndipatseni chenji', 'Ndi chokongola', 'Zikomo'])),
    (5, m(None, 'The seller: "Sindingathe kutsitsa." What does she mean?', 'La vendeuse : « Sindingathe kutsitsa. » Que veut-elle dire ?', 'I cannot lower it',
          ['I cannot lower it', 'I will lower it', 'It is free', 'Come tomorrow'], ['Je ne peux pas baisser', 'Je vais baisser', "C'est gratuit", 'Reviens demain'],
          talk=talk('woman', 'Sindingathe kutsitsa.', False))),
    (9, pay(None, 'Ndavomera, lipirani kwacha makumi atatu.', 30, 'woman', 'Deal: thirty kwacha.', "Marché conclu : trente kwacha.")),
    (13, m(None, 'You buy a lot. You smile and ask for a little extra. What do you say?', 'Tu achètes beaucoup. Tu souris et demandes un petit plus. Que dis-tu ?', 'Onjezerani',
           ['Onjezerani', 'Tsitsani', 'Sindingathe', 'Zatha'])),
    (17, pay(None, 'Zonse pamodzi kwacha makumi asanu.', 50, 'elder', 'Fifty kwacha in all.', "Cinquante kwacha en tout.")),
])

A = 'ny-k5a4-'
A4 = topic(A, [
    ('Mutu', 'Head', 'Tête', None, None),
    ('Maso', 'Eyes', 'Yeux', '"Diso" = an eye, "maso" = eyes.', "« Diso » = un œil, « maso » = des yeux."),
    ('Mphuno', 'Nose', 'Nez', None, None),
    ('Pakamwa', 'Mouth', 'Bouche', None, None),
    ('Khutu', 'Ear', 'Oreille', None, None),
    ('Dzanja', 'Hand, arm', 'Main, bras', None, None),
    ('Mwendo', 'Leg, foot', 'Jambe, pied', None, None),
], [
    (2, body(None, 'Gwirani mutu wanu.', 'head', 'woman', '"Gwirani" = hold, touch; "mutu wanu" = your head.', "« Gwirani » = tenez, touchez ; « mutu wanu » = votre tête.")),
    (5, body(None, 'Gwirani maso anu.', 'eye', 'ugo', '"Maso" = eyes.', "« Maso » = yeux.")),
    (8, body(None, 'Gwirani mphuno yanu.', 'nose', 'woman', '"Mphuno" = nose.', "« Mphuno » = nez.")),
    (11, body(None, 'Gwirani pakamwa panu.', 'mouth', 'elder', '"Pakamwa" = mouth.', "« Pakamwa » = bouche.")),
    (14, body(None, 'Gwirani khutu lanu.', 'ear', 'ugo', '"Khutu" = ear.', "« Khutu » = oreille.")),
    (17, body(None, 'Ndionetseni dzanja lanu.', 'hand', 'woman', '"Ndionetseni" = show me. Dzanja = hand.', "« Ndionetseni » = montrez-moi. Dzanja = main.")),
    (20, body(None, 'Gwirani mwendo wanu.', 'leg', 'elder', '"Mwendo" = leg and foot.', "« Mwendo » = jambe et pied.")),
])

A5 = revision('ny-k5a5-', [A1, A2, A3, A4])

A6 = day('ny-k5a6-', [
    (1, m(None, 'Saturday morning: Chikondi says "Tiyeni ku msika waukulu!" What does she want?', 'Samedi matin : Chikondi dit « Tiyeni ku msika waukulu ! » Que veut-elle ?', 'To go to the big market',
          ['To go to the big market', 'To sleep', 'To cook', 'To go to school'], ['Aller au grand marché', 'Dormir', 'Cuisiner', "Aller à l'école"],
          ex='"Tiyeni" = let us go.', exf="« Tiyeni » = allons-y.", talk=talk('woman', 'Tiyeni ku msika waukulu!', True))),
    (4, cloth(None, 'Chonde, ndipatseni chitenje.', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], 'The chitenje.', "Le chitenje.")),
    (7, m(None, 'Too dear! What do you say?', 'Trop cher ! Que dis-tu ?', 'Zachuluka, tsitsani', ['Zachuluka, tsitsani', 'Ndipatseni chenji', 'Sindingathe', 'Tiyeni'])),
    (10, pay(None, 'Ndavomera, kwacha makumi anayi.', 40, 'woman', 'Forty kwacha.', "Quarante kwacha.")),
    (13, body(None, 'Anthu ambiri! Ndionetseni dzanja lanu.', 'hand', 'elder', "Big crowd: give Agogo your hand so you don't get lost.", "Grande foule : donne la main à Agogo pour ne pas te perdre.")),
    (16, cloth(None, 'Ndikufuna nsapato izi.', 'shoes', 'ugo', ['akwa', 'okpu', 'bag'], 'New shoes for Kondwani.', "Des chaussures pour Kondwani.")),
], [A1, A2, A3, A4])

A7 = boss('ny-k5a7-',
          m(None, 'The market test. A seller asks 50 kwacha for a shirt worth 30. Best answer?', "L'épreuve du marché. Une vendeuse demande 50 kwacha pour une chemise qui en vaut 30. Meilleure réponse ?",
            "Zodula, tsitsani pang'ono", ["Zodula, tsitsani pang'ono", 'Ndavomera, ndipatseni', 'Sindikufuna malaya', 'Ndipatseni chenji'], talk=talk('woman', 'Kwacha makumi asanu!', False)),
          m(None, 'The seller laughs: "Ndinu mwana wa msika!" What are you?', 'La vendeuse rit : « Ndinu mwana wa msika ! » Que es-tu ?', 'A child of the market',
            ['A child of the market', 'A stranger', 'A drummer', 'A teacher'], ['Un enfant du marché', 'Un étranger', 'Un tambourineur', 'Un enseignant'],
            ex='"Mwana wa msika" = child of the market: your title for this stage!', exf="« Mwana wa msika » = enfant du marché : ton titre !", talk=talk('woman', 'Ndinu mwana wa msika!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('ny-k5a-1', 'Msika waukulu: at the cloth stall', 'Msika waukulu : au stand de tissus', A1),
      ('ny-k5a-2', 'Lolemba to Lamulungu: the days', 'Lolemba à Lamulungu : les jours', A2),
      ('ny-k5a-3', 'Tsitsani! Bargaining', 'Tsitsani ! Marchander', A3),
      ('ny-k5a-4', 'Mutu, maso, dzanja: the body', 'Mutu, maso, dzanja : le corps', A4),
      ('ny-k5a-5', 'Revision: the market chest', 'Révision : le coffre du marché', A5),
      ('ny-k5a-6', 'A Saturday at the big market', 'Un samedi au grand marché', A6),
      ('ny-k5a-7', 'The market test', "L'épreuve du marché", A7)]

# ══ Section 2: health (Igbo: ahụ adịghị m, where it hurts, clinic, get well) ══
A = 'ny-k5b1-'
B1 = topic(A, [
    ('Ndikudwala', 'I am sick', 'Je suis malade', '"Kudwala" = to be sick: "ndikudwala" = I am sick.', "« Kudwala » = être malade : « ndikudwala » = je suis malade."),
    ('Matenda', 'Sickness', 'Maladie', None, None),
    ('Malungo', 'Fever, malaria', 'Fièvre, paludisme', '"Malungo" = fever, malaria: common in the rainy season.', "« Malungo » = fièvre, paludisme : courant à la saison des pluies."),
    ('Ndatopa', 'I am tired', 'Je suis fatigué', None, None),
    ('Thupi', 'Body', 'Corps', None, None),
    ('Ndili bwino', 'I am well', 'Je vais bien', None, None),
], [
    (1, m(None, 'Kondwani looks pale: "Ndikudwala." What is wrong?', "Kondwani est pâle : « Ndikudwala. » Qu'est-ce qui ne va pas ?", 'He is sick',
          ['He is sick', 'He is hungry', 'He is happy', 'He is late'], ['Il est malade', 'Il a faim', 'Il est content', 'Il est en retard'],
          talk=talk('ugo', 'Ndikudwala...', False))),
    (5, body(None, 'Gwirani mutu wanu. Ndi wotentha?', 'head', 'woman', 'Feel your head: is it hot? A hot body can mean malungo (fever).', "Touche ta tête : est-elle chaude ? Un corps chaud peut vouloir dire malungo (fièvre).")),
    (9, m(None, 'Chikondi asks "Muli bwanji?" You feel fine. What do you say?', 'Chikondi demande « Muli bwanji ? » Tu vas bien. Que dis-tu ?', 'Ndili bwino',
          ['Ndili bwino', 'Ndikudwala', 'Ndatopa', 'Matenda'])),
    (13, m(None, '"Malungo" is common in the rainy season. What is it?', "« Malungo » est courant à la saison des pluies. Qu'est-ce que c'est ?", 'Fever',
           ['Fever', 'A food', 'A dance', 'A cloth'], ['La fièvre', 'Un plat', 'Une danse', 'Un tissu'])),
    (17, ty(None, 'Say you are tired.', 'Dis que tu es fatigué.', 'Ndatopa')),
])

A = 'ny-k5b2-'
B2 = topic(A, [
    ('Mutu ukupweteka', 'My head hurts', "J'ai mal à la tête", '"... ukupweteka" = ... is hurting: "mutu ukupweteka" = the head hurts.', "« ... ukupweteka » = ... fait mal : « mutu ukupweteka » = la tête fait mal."),
    ('Mimba ikupweteka', 'My belly hurts', "J'ai mal au ventre", None, None),
    ('Mimba', 'Belly', 'Ventre', None, None),
    ('Mukumva kupweteka kuti?', 'Where does it hurt?', 'Où avez-vous mal ?', None, None),
    ('Ululu', 'Pain', 'Douleur', None, None),
    ('Ndagwa', 'I fell down', 'Je suis tombé', None, None),
], [
    (2, body(None, 'Kodi mutu ukupweteka? Gwirani.', 'head', 'woman', 'Does your head hurt? Touch it.', "Tu as mal à la tête ? Touche-la.")),
    (5, body(None, 'Kodi mimba ikupweteka? Ndionetseni.', 'belly', 'woman', '"Mimba" = belly.', "« Mimba » = ventre.")),
    (8, body(None, 'Mwagwa! Kodi mwendo ukupweteka? Ndionetseni.', 'leg', 'ugo', 'Kondwani fell: does your leg hurt?', "Kondwani est tombé : ta jambe fait mal ?")),
    (11, body(None, 'Kodi khutu likupweteka? Gwirani.', 'ear', 'elder', 'Earache?', "Mal à l'oreille ?")),
    (14, m(None, 'The doctor asks "Mukumva kupweteka kuti?" What does she want?', 'Le médecin demande « Mukumva kupweteka kuti ? » Que veut-elle ?', 'Where it hurts',
           ['Where it hurts', 'Your name', 'Your money', 'Your age'], ['Où tu as mal', 'Ton nom', 'Ton argent', 'Ton âge'])),
    (17, ty(None, 'Say your head hurts.', 'Dis que tu as mal à la tête.', 'Mutu ukupweteka')),
])

A = 'ny-k5b3-'
B3 = topic(A, [
    ('Chipatala', 'Hospital, clinic', 'Hôpital, clinique', None, None),
    ('Dokotala', 'Doctor', 'Médecin', None, None),
    ('Mankhwala', 'Medicine', 'Médicament', None, None),
    ('Imwani mankhwala', 'Take the medicine', 'Prenez le médicament', '"Imwani" = drink: medicine is "drunk" in Chichewa.', "« Imwani » = buvez : on « boit » un médicament en chichewa."),
    ('Pumulani', 'Rest (polite)', 'Reposez-vous', None, None),
    ('Wodwala', 'Sick person, patient', 'Malade, patient', None, None),
], [
    (1, m(None, 'You have a high fever. Where do you go?', 'Tu as une forte fièvre. Où vas-tu ?', 'Chipatala', ['Chipatala', 'Msika', 'Sukulu', 'Khitchini'])),
    (5, m(None, 'The doctor: "Imwani mankhwala awa katatu pa tsiku." What must you do?', 'Le médecin : « Imwani mankhwala awa katatu pa tsiku. » Que dois-tu faire ?', 'Take this medicine three times a day',
          ['Take this medicine three times a day', 'Eat three times a day', 'Come back in three days', 'Sleep for three days'],
          ['Prendre ce médicament trois fois par jour', 'Manger trois fois par jour', 'Revenir dans trois jours', 'Dormir trois jours'],
          ex='"Katatu" = three times; "pa tsiku" = a day.', exf="« Katatu » = trois fois ; « pa tsiku » = par jour.")),
    (9, pay(None, 'Mankhwala ndi kwacha makumi awiri.', 20, 'elder', 'The medicine costs twenty kwacha.', "Le médicament coûte vingt kwacha.")),
    (13, m(None, 'The doctor says "Pumulani!" What should you do?', 'Le médecin dit « Pumulani ! » Que dois-tu faire ?', 'Rest', ['Rest', 'Run', 'Dance', 'Shop'],
           ['Te reposer', 'Courir', 'Danser', 'Faire des courses'])),
    (17, m(None, 'Who works at the chipatala?', 'Qui travaille au chipatala ?', 'Dokotala', ['Dokotala', 'Wogulitsa', 'Mphunzitsi', 'Wogula'])),
])

A = 'ny-k5b4-'
B4 = topic(A, [
    ('Chirani msanga', 'Get well soon', 'Bon rétablissement', '"Chirani msanga" = heal quickly: said to someone who is sick.', "« Chirani msanga » = guérissez vite : à quelqu'un de malade."),
    ('Mphamvu', 'Strength', 'Force', None, None),
    ('Zikupweteka', 'It hurts', 'Ça fait mal', None, None),
    ('Thanzi', 'Health', 'Santé', None, None),
    ('Ndachira', 'I am better now', 'Je suis guéri', None, None),
    ('Bwerani mudzandione', 'Come and see me', 'Venez me voir', None, None),
], [
    (1, m(None, 'Kondwani is sick. What do you wish him?', 'Kondwani est malade. Que lui souhaites-tu ?', 'Chirani msanga',
          ['Chirani msanga', 'Zikomo kwambiri', 'Mwachita bwino', 'Ulendo wabwino'], talk=talk('ugo', 'Ndikudwala...', False, 'Zikomo!'))),
    (5, m(None, 'Three days later Kondwani smiles: "Ndachira!" How is he?', 'Trois jours plus tard Kondwani sourit : « Ndachira ! » Comment va-t-il ?', 'Better',
          ['Better', 'Worse', 'Hungry', 'Lost'], ['Mieux', 'Plus mal', 'Il a faim', 'Perdu'])),
    (9, m(None, 'What is "mphamvu"?', "Qu'est-ce que « mphamvu » ?", 'Strength', ['Strength', 'Medicine', 'Pain', 'Doctor'], ['Force', 'Médicament', 'Douleur', 'Médecin'])),
    (13, body(None, 'Ndionetseni dzanja lanu, ndikuthandizani.', 'hand', 'elder', '"Ndikuthandizani" = I will help you.', "« Ndikuthandizani » = je vais vous aider.")),
    (17, ty(None, 'Wish someone a quick recovery.', 'Souhaite un bon rétablissement.', 'Chirani msanga')),
])

B5 = revision('ny-k5b5-', [B1, B2, B3, B4])

B6 = day('ny-k5b6-', [
    (1, m(None, 'Chikondi wakes up: "Ndikudwala, mutu ukupweteka." What is wrong?', "Chikondi se réveille : « Ndikudwala, mutu ukupweteka. » Qu'est-ce qui ne va pas ?", 'She is sick, her head hurts',
          ['She is sick, her head hurts', 'She is hungry', 'She is happy', 'She is late'], ['Elle est malade, elle a mal à la tête', 'Elle a faim', 'Elle est contente', 'Elle est en retard'])),
    (4, body(None, 'Gwirani mutu wanu.', 'head', 'woman', 'Amayi checks: feel your head.', "Amayi vérifie : touche ta tête.")),
    (7, m(None, 'Hot head! Where do you take Chikondi?', 'Tête chaude ! Où emmènes-tu Chikondi ?', 'Chipatala', ['Chipatala', 'Msika', 'Sukulu', 'Khitchini'])),
    (10, body(None, 'Mukumva kupweteka kuti? Ndionetseni.', 'belly', 'elder', 'The doctor asks where it hurts: the belly.', "Le médecin demande où ça fait mal : le ventre.")),
    (13, pay(None, 'Mankhwala ndi kwacha makumi atatu.', 30, 'elder', 'Pay for the medicine.', "Paie le médicament.")),
    (16, m(None, 'You leave. What do you say to Chikondi?', 'Tu pars. Que dis-tu à Chikondi ?', 'Chirani msanga', ['Chirani msanga', 'Zikomo kwambiri', 'Tsitsani', 'Onjezerani'])),
], [B1, B2, B3, B4])

B7 = boss('ny-k5b7-',
          m(None, 'The health test. Your belly hurts. Tell the doctor.', "L'épreuve de la santé. Tu as mal au ventre. Dis-le au médecin.", 'Mimba ikupweteka',
            ['Mimba ikupweteka', 'Mutu ukupweteka', 'Ndili bwino', 'Ndatopa'], talk=talk('elder', 'Mukumva kupweteka kuti?', False)),
          m(None, 'The doctor: "Mumadzisamalira bwino!" What does he say?', 'Le médecin : « Mumadzisamalira bwino ! » Que dit-il ?', 'You take good care of yourself!',
            ['You take good care of yourself!', 'You are very sick!', 'Go to the market!', 'Buy a shirt!'],
            ['Tu prends bien soin de toi !', 'Tu es très malade !', 'Va au marché !', 'Achète une chemise !'], talk=talk('elder', 'Mumadzisamalira bwino!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('ny-k5b-1', 'Ndikudwala: I am sick', 'Ndikudwala : je suis malade', B1),
      ('ny-k5b-2', 'Mukumva kupweteka kuti? Where it hurts', 'Mukumva kupweteka kuti ? Où tu as mal', B2),
      ('ny-k5b-3', 'Chipatala: doctor and medicine', 'Chipatala : médecin et médicament', B3),
      ('ny-k5b-4', 'Chirani msanga: get well', 'Chirani msanga : bon rétablissement', B4),
      ('ny-k5b-5', 'Revision: the health chest', 'Révision : le coffre de la santé', B5),
      ('ny-k5b-6', 'A day at the clinic', 'Une journée à la clinique', B6),
      ('ny-k5b-7', 'The health test', "L'épreuve de la santé", B7)]

# ══ Section 3: getting around (Igbo: ụgbọ ala / okada / keke, nso / anya, kwụsị / chere, njem ọma) ══
A = 'ny-k5c1-'
C1 = topic(A, [
    ('Minibasi', 'Minibus taxi', 'Minibus', '"Minibasi" = the minibus taxi: a conductor shouts where it goes.', "« Minibasi » = le minibus : un receveur crie la destination."),
    ('Galimoto', 'Car', 'Voiture', None, None),
    ('Basi', 'Bus', 'Bus', '"Basi" = the big bus between towns.', "« Basi » = le grand bus entre les villes."),
    ('Lole', 'Truck', 'Camion', None, None),
    ('Msewu', 'Road', 'Route', None, None),
    ('Ulendo', 'Journey, trip', 'Voyage', None, None),
], [
    (1, m(None, 'A conductor shouts "Lilongwe! Lilongwe!" from a minibus. What is the minibus called?', 'Un receveur crie « Lilongwe ! Lilongwe ! » depuis un minibus. Comment ça se dit ?', 'Minibasi',
          ['Minibasi', 'Lole', 'Galimoto', 'Msewu'])),
    (5, road(None, 'Siteji ya minibasi ili kumanja.', 'right', '"Siteji ya minibasi" = the minibus stop, on the right.', "« Siteji ya minibasi » = l'arrêt du minibus, à droite.")),
    (9, m(None, 'You travel to a far town with big bags. Which is the long-distance one?', 'Tu pars pour une ville lointaine avec de gros sacs. Lequel fait les longs trajets ?', 'Basi',
          ['Basi', 'Lole', 'Mwendo', 'Msewu'])),
    (13, road(None, 'Tsatirani msewu, pitani molunjika ku msika.', 'straight', '"Tsatirani msewu" = follow the road: go straight to the market.', "« Tsatirani msewu » = suivez la route : tout droit vers le marché.")),
    (17, m(None, '"Ulendo" means ...?', '« Ulendo » veut dire ... ?', 'Journey', ['Journey', 'Car', 'Road', 'Market'], ['Voyage', 'Voiture', 'Route', 'Marché'])),
])

A = 'ny-k5c2-'
C2 = topic(A, [
    ('Pafupi', 'Near', 'Près', None, None),
    ('Kutali kwambiri', 'Very far', 'Très loin', None, None),
    ('Wapansi', 'On foot', 'À pied', '"Kuyenda wapansi" = to go on foot.', "« Kuyenda wapansi » = aller à pied."),
    ('Zitenga nthawi', 'It will take long', 'Ça va prendre du temps', None, None),
    ('Fulumirani', 'Hurry (polite)', 'Dépêchez-vous', None, None),
    ("Pang'onopang'ono", 'Slowly', 'Doucement', None, None),
], [
    (1, m(None, "Agogo's house is two minutes away. Chikondi: \"Ili pafupi, tiyeni wapansi.\" What should you do?", "La maison d'Agogo est à deux minutes. Chikondi : « Ili pafupi, tiyeni wapansi. » Que dois-tu faire ?", 'Walk, it is near',
          ['Walk, it is near', 'Take a bus', 'Wait', 'Go home'], ["Marcher, c'est près", 'Prendre un bus', 'Attendre', 'Rentrer'])),
    (5, m(None, 'Blantyre is far from the village. Which fits?', 'Blantyre est loin du village. Lequel convient ?', 'Kutali kwambiri', ['Kutali kwambiri', 'Pafupi', 'Wapansi', 'Fulumirani'])),
    (9, road(None, 'Ili pafupi. Pitani kumanzere wapansi.', 'left', 'Near: go left on foot.', "Près : à gauche, à pied.")),
    (13, m(None, 'The minibus goes too fast. What do you say?', 'Le minibus va trop vite. Que dis-tu ?', "Pang'onopang'ono!", ["Pang'onopang'ono!", 'Fulumirani!', 'Zitenga nthawi', 'Wapansi'])),
    (17, road(None, 'Mwasochera? Bwererani.', 'back', 'Lost: turn back.', "Perdu : fais demi-tour.")),
])

A = 'ny-k5c3-'
C3 = topic(A, [
    ('Ndikutsika pano', 'I am getting off here', 'Je descends ici', '"Kutsika" = to get down: "ndikutsika pano" = I am getting off here.', "« Kutsika » = descendre : « ndikutsika pano » = je descends ici."),
    ('Imani pano', 'Stop here', 'Arrêtez-vous ici', None, None),
    ('Ndidikireni', 'Wait for me', 'Attendez-moi', None, None),
    ('Ndalama ya minibasi', 'Fare', 'Le prix du trajet', '"Ndalama ya minibasi" = minibus money: the fare.', "« Ndalama ya minibasi » = l'argent du minibus : le prix du trajet."),
    ('Siteji', 'Stop, station', 'Arrêt, gare', None, None),
    ('Pano', 'Here', 'Ici', None, None),
], [
    (1, m(None, 'The minibus reaches your stop. What do you say?', 'Le minibus arrive à ton arrêt. Que dis-tu ?', 'Ndikutsika pano!',
          ['Ndikutsika pano!', 'Ndidikireni!', 'Fulumirani!', 'Mwafika!'])),
    (5, pay(None, 'Ndalama ya minibasi kwacha khumi.', 10, 'ugo', '"Ndalama ya minibasi" = the fare: ten kwacha.', "« Ndalama ya minibasi » = le prix du trajet : dix kwacha.")),
    (9, m(None, 'You are running to the minibus. What do you shout?', 'Tu cours vers le minibus. Que cries-tu ?', 'Ndidikireni!', ['Ndidikireni!', 'Ndikutsika pano!', 'Imani pano!', 'Zitenga nthawi!'],
          talk=talk('ugo', 'Fulumirani! Minibasi ikunyamuka!', False))),
    (13, m(None, 'The car must stop at the gate. What do you say?', "La voiture doit s'arrêter au portail. Que dis-tu ?", 'Imani pano', ['Imani pano', 'Pitani molunjika', 'Ndidikireni', 'Fulumirani'])),
    (17, pay(None, 'Tili awiri, ndalama ya minibasi kwacha makumi awiri.', 20, 'ugo', '"Tili awiri" = we are two: twenty kwacha.', "« Tili awiri » = nous sommes deux : vingt kwacha.")),
])

A = 'ny-k5c4-'
C4 = topic(A, [
    ('Ulendo wabwino', 'Safe journey', 'Bon voyage', None, None),
    ('Mwafika bwino', 'Welcome back', 'Bon retour', None, None),
    ('Mwafika?', 'You are back?', 'Vous êtes arrivé ?', '"Mwafika?" = you have arrived? A warm welcome home. Answer "Inde, ndafika".', "« Mwafika ? » = vous êtes arrivé ? Un bon accueil. Réponds « Inde, ndafika »."),
    ('Ndafika', 'I am back, I have arrived', 'Je suis arrivé', None, None),
    ('Mzinda', 'Town, city', 'Ville', None, None),
    ('Kumudzi', 'Home village', 'Le village natal', '"Kumudzi" = home in the village, where the family comes from.', "« Kumudzi » = le chez-soi au village, d'où vient la famille."),
], [
    (1, m(None, 'Kondwani leaves for Lilongwe. What do you say?', 'Kondwani part pour Lilongwe. Que dis-tu ?', 'Ulendo wabwino', ['Ulendo wabwino', 'Mwafika bwino', 'Ndafika', 'Imani pano'],
          talk=talk('ugo', 'Ndikupita ku Lilongwe!', True, 'Zikomo!'))),
    (5, m(None, 'Kondwani comes back. Amayi says "Mwafika?" What does he answer?', 'Kondwani revient. Amayi dit « Mwafika ? » Que répond-il ?', 'Inde, ndafika',
          ['Inde, ndafika', 'Ayi, ndikutsika pano', 'Ulendo wabwino', 'Ndidikireni'], talk=talk('woman', 'Mwafika?', True, 'Inde, ndafika!'))),
    (9, m(None, 'Lilongwe is a big ...?', 'Lilongwe est une grande ... ?', 'Mzinda', ['Mzinda', 'Kumudzi', 'Msewu', 'Siteji'])),
    (13, road(None, 'Msewu wopita kumudzi, pitani kumanja.', 'right', 'The village road: right.', "La route du village : à droite.")),
    (17, ty(None, 'Wish someone a safe journey.', 'Souhaite bon voyage.', 'Ulendo wabwino')),
])

C5 = revision('ny-k5c5-', [C1, C2, C3, C4])

C6 = day('ny-k5c6-', [
    (1, m(None, 'You go to the big market by minibus. The conductor shouts. Which minibus?', 'Tu vas au grand marché en minibus. Le receveur crie. Quel minibus ?', 'The one shouting "Msika!"',
          ['The one shouting "Msika!"', 'The one shouting "Mzuzu!"', 'Any minibus', 'No minibus'], ['Celui qui crie « Msika ! »', 'Celui qui crie « Mzuzu ! »', "N'importe lequel", 'Aucun'])),
    (4, pay(None, 'Ndalama ya minibasi kwacha khumi.', 10, 'ugo', 'The fare.', "Le prix du trajet.")),
    (7, m(None, 'Your stop! You say:', 'Ton arrêt ! Tu dis :', 'Ndikutsika pano!', ['Ndikutsika pano!', 'Ndidikireni!', 'Ulendo wabwino!', 'Mwafika!'])),
    (10, road(None, 'Msika, pitani molunjika!', 'straight', 'Straight to the market.', "Tout droit vers le marché.")),
    (13, road(None, 'Bwererani kunyumba, pitani kumanzere.', 'left', 'Home: left.', "La maison : à gauche.")),
    (16, m(None, 'Amayi at the door: "Mwafika?"', 'Amayi à la porte : « Mwafika ? »', 'Inde, ndafika', ['Inde, ndafika', 'Ulendo wabwino', 'Ndikutsika pano', 'Fulumirani'])),
], [C1, C2, C3, C4])

C7 = boss('ny-k5c7-',
          m(None, 'The travel test. You want the minibus to wait. What do you shout?', "L'épreuve du voyage. Tu veux que le minibus attende. Que cries-tu ?", 'Ndidikireni!',
            ['Ndidikireni!', 'Ndikutsika pano!', 'Ulendo wabwino!', "Pang'onopang'ono!"], talk=talk('ugo', 'Minibasi ikunyamuka!', False)),
          m(None, 'Kondwani: "Mukudziwa njira!" What does he say?', 'Kondwani : « Mukudziwa njira ! » Que dit-il ?', 'You know the way!',
            ['You know the way!', 'You are lost!', 'Pay the fare!', 'Go home!'], ['Tu connais le chemin !', 'Tu es perdu !', 'Paie le trajet !', 'Rentre !'],
            talk=talk('ugo', 'Mukudziwa njira!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('ny-k5c-1', 'Minibasi, basi: getting around', 'Minibasi, basi : se déplacer', C1),
      ('ny-k5c-2', 'Pafupi, kutali: near and far', 'Pafupi, kutali : près et loin', C2),
      ('ny-k5c-3', 'Ndikutsika pano! On the minibus', 'Ndikutsika pano ! Dans le minibus', C3),
      ('ny-k5c-4', 'Ulendo wabwino, mwafika? Leaving and arriving', 'Ulendo wabwino, mwafika ? Partir et arriver', C4),
      ('ny-k5c-5', 'Revision: the travel chest', 'Révision : le coffre du voyage', C5),
      ('ny-k5c-6', 'A trip to the big market', 'Un voyage au grand marché', C6),
      ('ny-k5c-7', 'The travel test', "L'épreuve du voyage", C7)]

if __name__ == '__main__':
    lk.write(START, END, 5, {1: S1, 2: S2, 3: S3})
