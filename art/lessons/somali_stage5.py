"""Somali stage 5, Suuqa weyn (the big market): 3 sections x 7 lessons (12/16, notes/somali-plan.md).
Mirrors wolof_stage5.py slot for slot (= IGBO stage 5):
  1 At the market (maro / shaati / kabo at the cloth stall, the days Isniin .. Axad, bargaining, the body)
  2 Health (Waan bukaa, where it hurts on your own character, isbitaal + dhakhtar + dawo, get well)
  3 Getting around (bas, baabuur, tagsi; dhow / fog, Halkan joogso!, kirada, Nabad gelyo / Soo dhawoow)
Scenes: cloth stall, body (the learner's avatar), crossroads, shop (paying). Run AFTER somali_stage4.py:
  python art/lessons/somali_stage5.py      (sources: notes/somali-dictionary-check.md; native review)
Body commands use the plain command (madaxaaga taabo): it fits anyone. Pay steps count in shillings by tens."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('lk', HERE / 'somali_kit.py')
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
spec4 = importlib.util.spec_from_file_location('l4', HERE / 'somali_stage4.py')
l4 = importlib.util.module_from_spec(spec4); spec4.loader.exec_module(l4)
m, ty, talk, road, act, WHO = lk.m, lk.ty, lk.talk, lk.road, lk.act, lk.WHO
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
cloth, pay, shop = l4.cloth, l4.pay, l4.shop
START, END = '  // >>> stage-5 (art/lessons/somali_stage5.py)', '  // <<< stage-5'

# labels must match BODY_PARTS in src/features/lessons/BodyScene.tsx (same as wolof_stage5.py)
BP = {'head': ('Head', 'Tête'), 'eye': ('Eyes', 'Yeux'), 'nose': ('Nose', 'Nez'), 'mouth': ('Mouth', 'Bouche'), 'ear': ('Ear', 'Oreille'),
      'hand': ('Hand', 'Main'), 'belly': ('Belly', 'Ventre'), 'leg': ('Leg and foot', 'Jambe et pied')}


def body(i, line, goal, npc, ex, exf):
    others = [k for k in BP if k != goal][:3]
    keys = sorted([goal] + others, key=list(BP).index)
    return m(i, f'Do what {WHO[npc]} says: "{line}"', f'Fais ce que dit {WHO[npc]} : « {line} »', BP[goal][0],
             [BP[k][0] for k in keys], [BP[k][1] for k in keys], BP[goal][1], ex, exf,
             act={'scene': 'body', 'line': line, 'npc': npc})


# ══ Section 1: at the market (Igbo: cloth stall, market days, bargaining, the body, revision, a day at Nkwọ, test) ══
A = 'so-k5a1-'
A1 = topic(A, [
    ('Suuqa weyn', 'The big market', 'Le grand marché', '"Suuqa weyn" = the big market: cloth, shoes, spices, phones, everything under one roof of stalls.',
     "« Suuqa weyn » = le grand marché : tissus, chaussures, épices, téléphones, tout sous un même toit d'étals."),
    ('Xiro', 'Wear, put on', 'Porte, mets', '"Xiro" = put on clothes: "dhar cusub xiro" = wear new clothes.', "« Xiro » = mettre des habits : « dhar cusub xiro » = porte des habits neufs."),
    ('Mushtari', 'Customer, buyer', 'Client', '"Mushtari" = customer (the one who buys); "baayacmushtar" = trader.', "« Mushtari » = client (celui qui achète) ; « baayacmushtar » = commerçant."),
    ('Dirac', 'Long dress', 'Robe longue', '"Dirac" = the light, flowing dress women wear over an underskirt.', "« Dirac » = la robe légère et ample que les femmes portent sur un jupon."),
    ('Shaal', 'Shawl', 'Châle', None, None),
    ('Kuwan', 'These', 'Ceux-ci', None, None),
], [
    (1, cloth(None, 'Fadlan, marada i sii.', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], 'Bright printed cloth hangs all along the stalls of the big market.', "Des tissus imprimés aux couleurs vives pendent tout le long des étals du grand marché.")),
    (4, cloth(None, 'Shaatigan ayaan rabaa.', 'uwe', 'elder', ['akwa', 'okpu', 'shoes'], '"Shaatigan" = this shirt.', "« Shaatigan » = cette chemise.")),
    (7, cloth(None, 'Boorsada i sii.', 'bag', 'ugo', ['akwa', 'uwe', 'ichafu'], '"Boorsada" = the bag.', "« Boorsada » = le sac.")),
    (10, cloth(None, 'Masarka qurxda badan, fadlan.', 'ichafu', 'woman', ['okpu', 'shoes', 'bag'], '"Qurxda badan" = very pretty: the pretty headscarf.', "« Qurxda badan » = très joli : le joli foulard.")),
    (13, m(None, 'A seller calls you "Mushtari!" What does it mean?', "Une vendeuse t'appelle « Mushtari ! » Que veut-il dire ?", 'Customer',
           ['Customer', 'Thief', 'Teacher', 'Stranger'], ['Client', 'Voleur', 'Enseignant', 'Étranger'],
           talk=talk('woman', 'Mushtari, kaalay!', True, 'Assalaamu calaykum!'))),
    (16, cloth(None, 'Lacagta qaado, mushtari.', 'money', 'woman', ['akwa', 'uwe', 'shoes'], 'Take the money.', "Prends l'argent.")),
    (19, cloth(None, 'Kabahan ayaan rabaa.', 'shoes', 'ugo', ['akwa', 'okpu', 'bag'], 'The shoes ("kabahan" = these shoes).', "Les chaussures (« kabahan » = ces chaussures).")),
])

A = 'so-k5a2-'
A2 = topic(A, [
    ('Isniin', 'Monday', 'Lundi', '"Isniin" = Monday. Somali day names come from Arabic numbers: Isniin = the second day.', "« Isniin » = lundi. Les noms de jours somalis viennent des nombres arabes : Isniin = le deuxième jour."),
    ('Talaado', 'Tuesday', 'Mardi', None, None),
    ('Arbaca', 'Wednesday', 'Mercredi', None, None),
    ('Khamiis', 'Thursday', 'Jeudi', None, None),
    ('Jimce', 'Friday', 'Vendredi', '"Jimce" = Friday: the day of the big midday prayer and the weekend.', "« Jimce » = vendredi : le jour de la grande prière de midi et du week-end."),
    ('Sabti', 'Saturday', 'Samedi', None, None),
    ('Axad', 'Sunday', 'Dimanche', None, None),
], [
    (1, m(None, 'Jimce is the day of the big midday prayer at the mosque. Which day is it?', 'Jimce est le jour de la grande prière de midi à la mosquée. Quel jour est-ce ?', 'Friday',
          ['Friday', 'Sunday', 'Monday', 'Wednesday'], ['Vendredi', 'Dimanche', 'Lundi', 'Mercredi'],
          ex='Isniin, Talaado, Arbaca, Khamiis, Jimce, Sabti, Axad: Monday to Sunday.', exf="Isniin, Talaado, Arbaca, Khamiis, Jimce, Sabti, Axad : de lundi à dimanche.")),
    (5, m(None, 'Maanta waa Isniin. Berri ...?', "Maanta waa Isniin. Berri ... ?", 'Talaado',
          ['Talaado', 'Axad', 'Jimce', 'Sabti'], ex='Today Monday, tomorrow Tuesday.', exf="Aujourd'hui lundi, demain mardi.")),
    (9, m(None, 'In Somalia the school week starts the day after Friday. Which day?', "En Somalie la semaine d'école commence le lendemain du vendredi. Quel jour ?", 'Sabti', ['Sabti', 'Axad', 'Isniin', 'Khamiis'])),
    (13, m(None, 'Wednesday comes after Tuesday. Which day?', 'Mercredi vient après mardi. Lequel ?', 'Arbaca', ['Arbaca', 'Talaado', 'Sabti', 'Axad'])),
    (17, ty(None, 'Type "Thursday" in Somali.', 'Écris « jeudi » en somali.', 'Khamiis')),
])

A = 'so-k5a3-'
A3 = topic(A, [
    ('Qiimaha dhim', 'Lower the price', 'Baisse le prix', '"Qiimaha dhim" = lower the price: you will hear it all day in the big market.', "« Qiimaha dhim » = baisse le prix : on l'entend toute la journée au grand marché."),
    ('Wax ii kordhi', 'Add a little for me', 'Ajoute-moi un peu', '"Kordhi" = add, increase: a good customer asks for a little extra.', "« Kordhi » = ajouter : un bon client demande un petit plus."),
    ('Heshiis', 'Deal, agreement', 'Marché conclu', None, None),
    ('Ma awoodo', 'I cannot', 'Je ne peux pas', None, None),
    ('Aad u badan', 'Too much', 'Trop', None, None),
    ('Qiime', 'Price, value', 'Prix, valeur', None, None),
], [
    (1, m(None, 'The cloth is 30 shillings. You think it is too much. What do you say?', 'Le tissu coûte 30 shillings. Tu trouves ça trop. Que dis-tu ?', 'Aad u badan, qiimaha dhim',
          ['Aad u badan, qiimaha dhim', 'Haraaga i sii', 'Qurux badan', 'Mahadsanid'])),
    (5, m(None, 'The seller: "Ma awoodo inaan dhimo." What does she mean?', 'La vendeuse : « Ma awoodo inaan dhimo. » Que veut-elle dire ?', 'I cannot lower it',
          ['I cannot lower it', 'I will lower it', 'It is free', 'Come tomorrow'], ['Je ne peux pas baisser', 'Je vais baisser', "C'est gratuit", 'Reviens demain'],
          talk=talk('woman', 'Ma awoodo inaan dhimo.', False))),
    (9, pay(None, 'Heshiis, soddon bixi.', 30, 'woman', 'Deal: thirty shillings.', "Marché conclu : trente shillings.")),
    (13, m(None, 'You buy a lot. You smile and ask for a little extra. What do you say?', 'Tu achètes beaucoup. Tu souris et demandes un petit plus. Que dis-tu ?', 'Wax ii kordhi',
           ['Wax ii kordhi', 'Qiimaha dhim', 'Ma awoodo', 'Waa dhammaaday'])),
    (17, pay(None, 'Dhammaan, konton.', 50, 'elder', 'Fifty shillings in all.', "Cinquante shillings en tout.")),
])

A = 'so-k5a4-'
A4 = topic(A, [
    ('Madax', 'Head', 'Tête', None, None),
    ('Il', 'Eye', 'Œil', '"Il" = eye; "indho" = eyes.', "« Il » = œil ; « indho » = yeux."),
    ('San', 'Nose', 'Nez', None, None),
    ('Af', 'Mouth', 'Bouche', None, None),
    ('Dheg', 'Ear', 'Oreille', None, None),
    ('Gacan', 'Hand, arm', 'Main, bras', None, None),
    ('Lug', 'Leg, foot', 'Jambe, pied', None, None),
], [
    (2, body(None, 'Madaxaaga taabo.', 'head', 'woman', '"Taabo" = touch; "madaxaaga" = your head.', "« Taabo » = touche ; « madaxaaga » = ta tête.")),
    (5, body(None, 'Ishaada taabo.', 'eye', 'ugo', '"Il" = eye; "ishaada" = your eye.', "« Il » = œil ; « ishaada » = ton œil.")),
    (8, body(None, 'Sankaaga taabo.', 'nose', 'woman', '"San" = nose.', "« San » = nez.")),
    (11, body(None, 'Afkaaga taabo.', 'mouth', 'elder', '"Af" = mouth (and language, as in Af Soomaali).', "« Af » = bouche (et langue, comme dans Af Soomaali).")),
    (14, body(None, 'Dhegtaada taabo.', 'ear', 'ugo', '"Dheg" = ear.', "« Dheg » = oreille.")),
    (17, body(None, 'Gacantaada i tus.', 'hand', 'woman', '"I tus" = show me. Gacan = hand.', "« I tus » = montre-moi. Gacan = main.")),
    (20, body(None, 'Lugtaada taabo.', 'leg', 'elder', '"Lug" = leg and foot.', "« Lug » = jambe et pied.")),
])

A5 = revision('so-k5a5-', [A1, A2, A3, A4])

A6 = day('so-k5a6-', [
    (1, m(None, 'Saturday morning: Hodan says "Aan tagno suuqa weyn!" What does she want?', 'Samedi matin : Hodan dit « Aan tagno suuqa weyn ! » Que veut-elle ?', 'To go to the big market',
          ['To go to the big market', 'To sleep', 'To cook', 'To go to school'], ['Aller au grand marché', 'Dormir', 'Cuisiner', "Aller à l'école"],
          ex='"Aan tagno" = let us go.', exf="« Aan tagno » = allons-y.", talk=talk('woman', 'Aan tagno suuqa weyn!', True))),
    (4, cloth(None, 'Fadlan, marada i sii.', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], 'The cloth.', "Le tissu.")),
    (7, m(None, 'Too dear! What do you say?', 'Trop cher ! Que dis-tu ?', 'Aad u badan, qiimaha dhim', ['Aad u badan, qiimaha dhim', 'Haraaga i sii', 'Ma awoodo', 'Aan tagno'])),
    (10, pay(None, 'Heshiis, afartan.', 40, 'woman', 'Forty shillings.', "Quarante shillings.")),
    (13, body(None, 'Dad badan baa jira! Gacantaada i tus.', 'hand', 'elder', "Big crowd: give Awoowe your hand so you don't get lost.", "Grande foule : donne la main à Awoowe pour ne pas te perdre.")),
    (16, cloth(None, 'Kabahan ayaan rabaa.', 'shoes', 'ugo', ['akwa', 'okpu', 'bag'], 'New shoes for Cabdi.', "Des chaussures pour Cabdi.")),
], [A1, A2, A3, A4])

A7 = boss('so-k5a7-',
          m(None, 'The market test. A seller asks 50 shillings for a shirt worth 30. Best answer?', "L'épreuve du marché. Une vendeuse demande 50 shillings pour une chemise qui en vaut 30. Meilleure réponse ?",
            'Waa qaali, qiimaha dhim', ['Waa qaali, qiimaha dhim', 'Heshiis, i sii', 'Shaati ma rabo', 'Haraaga i sii'], talk=talk('woman', 'Konton!', False)),
          m(None, 'The seller laughs: "Ilmaha suuqa baad tahay!" What are you?', 'La vendeuse rit : « Ilmaha suuqa baad tahay ! » Que es-tu ?', 'A child of the market',
            ['A child of the market', 'A stranger', 'A drummer', 'A teacher'], ['Un enfant du marché', 'Un étranger', 'Un tambourineur', 'Un enseignant'],
            ex='"Ilmaha suuqa" = child of the market: your title for this stage!', exf="« Ilmaha suuqa » = enfant du marché : ton titre !", talk=talk('woman', 'Ilmaha suuqa baad tahay!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('so-k5a-1', 'Suuqa weyn: at the cloth stall', 'Suuqa weyn : au stand de tissus', A1),
      ('so-k5a-2', 'Isniin to Axad: the days', 'Isniin à Axad : les jours', A2),
      ('so-k5a-3', 'Qiimaha dhim! Bargaining', 'Qiimaha dhim ! Marchander', A3),
      ('so-k5a-4', 'Madax, il, gacan: the body', 'Madax, il, gacan : le corps', A4),
      ('so-k5a-5', 'Revision: the market chest', 'Révision : le coffre du marché', A5),
      ('so-k5a-6', 'A Saturday at the big market', 'Un samedi au grand marché', A6),
      ('so-k5a-7', 'The market test', "L'épreuve du marché", A7)]

# ══ Section 2: health (Igbo: ahụ adịghị m, where it hurts, clinic, get well) ══
A = 'so-k5b1-'
B1 = topic(A, [
    ('Waan bukaa', 'I am sick', 'Je suis malade', '"Buka" = sick: "waan bukaa" = I am sick.', "« Buka » = malade : « waan bukaa » = je suis malade."),
    ('Qandho', 'Fever', 'Fièvre', None, None),
    ('Duumo', 'Malaria', 'Paludisme', '"Duumo" = malaria: it comes with the mosquitoes after the rains.', "« Duumo » = paludisme : il arrive avec les moustiques après les pluies."),
    ('Waan daallanahay', 'I am tired', 'Je suis fatigué', None, None),
    ('Jidh', 'Body', 'Corps', None, None),
    ('Waan fiicanahay', 'I am well', 'Je vais bien', '"Fiican" = good, well.', "« Fiican » = bon, bien."),
], [
    (1, m(None, 'Cabdi looks pale: "Waan bukaa." What is wrong?', "Cabdi est pâle : « Waan bukaa. » Qu'est-ce qui ne va pas ?", 'He is sick',
          ['He is sick', 'He is hungry', 'He is happy', 'He is late'], ['Il est malade', 'Il a faim', 'Il est content', 'Il est en retard'],
          talk=talk('ugo', 'Waan bukaa...', False))),
    (5, body(None, 'Madaxaaga taabo. Ma kulul yahay?', 'head', 'woman', 'Feel your head: is it hot? A hot body can mean qandho (fever), maybe duumo (malaria).', "Touche ta tête : est-elle chaude ? Un corps chaud peut vouloir dire qandho (fièvre), peut-être duumo (paludisme).")),
    (9, m(None, 'Hodan asks "Iska warran?" You feel fine. What do you say?', 'Hodan demande « Iska warran ? » Tu vas bien. Que dis-tu ?', 'Waan fiicanahay',
          ['Waan fiicanahay', 'Waan bukaa', 'Waan daallanahay', 'Duumo'])),
    (13, m(None, '"Duumo" comes with the mosquitoes after the rains. What is it?', "« Duumo » arrive avec les moustiques après les pluies. Qu'est-ce que c'est ?", 'Malaria',
           ['Malaria', 'A food', 'A dance', 'A cloth'], ['Le paludisme', 'Un plat', 'Une danse', 'Un tissu'])),
    (17, ty(None, 'Say you are tired.', 'Dis que tu es fatigué.', 'Waan daallanahay')),
])

A = 'so-k5b2-'
B2 = topic(A, [
    ('Madaxa ayaa i xanuunaya', 'My head hurts', "J'ai mal à la tête", '"Xanuun" = pain: "madaxa ayaa i xanuunaya" = the head is hurting me.', "« Xanuun » = douleur : « madaxa ayaa i xanuunaya » = la tête me fait mal."),
    ('Caloosha ayaa i xanuunaysa', 'My belly hurts', "J'ai mal au ventre", None, None),
    ('Calool', 'Belly', 'Ventre', None, None),
    ('Maxaa ku xanuunaya?', 'What hurts?', "Qu'est-ce qui te fait mal ?", None, None),
    ('Xanuun', 'Pain', 'Douleur', None, None),
    ('Waan dhacay', 'I fell down', 'Je suis tombé', None, None),
], [
    (2, body(None, 'Madaxa ma ku xanuunayaa? Taabo.', 'head', 'woman', 'Does your head hurt? Touch it.', "Tu as mal à la tête ? Touche-la.")),
    (5, body(None, 'Caloosha ma ku xanuunaysaa? I tus.', 'belly', 'woman', '"Calool" = belly.', "« Calool » = ventre.")),
    (8, body(None, 'Waad dhacday! Lugta ma ku xanuunaysaa? I tus.', 'leg', 'ugo', 'Cabdi fell: does your leg hurt?', "Cabdi est tombé : ta jambe fait mal ?")),
    (11, body(None, 'Dhegta ma ku xanuunaysaa? Taabo.', 'ear', 'elder', 'Earache?', "Mal à l'oreille ?")),
    (14, m(None, 'The doctor asks "Maxaa ku xanuunaya?" What does she want?', 'Le médecin demande « Maxaa ku xanuunaya ? » Que veut-elle ?', 'Where it hurts',
           ['Where it hurts', 'Your name', 'Your money', 'Your age'], ['Où tu as mal', 'Ton nom', 'Ton argent', 'Ton âge'])),
    (17, ty(None, 'Say your head hurts.', 'Dis que tu as mal à la tête.', 'Madaxa ayaa i xanuunaya')),
])

A = 'so-k5b3-'
B3 = topic(A, [
    ('Isbitaal', 'Hospital', 'Hôpital', None, None),
    ('Dhakhtar', 'Doctor', 'Médecin', None, None),
    ('Dawo', 'Medicine', 'Médicament', None, None),
    ('Dawada qaado', 'Take the medicine', 'Prends le médicament', None, None),
    ('Naso', 'Rest', 'Repose-toi', None, None),
    ('Bukaan', 'Sick person, patient', 'Malade, patient', None, None),
], [
    (1, m(None, 'You have a high fever. Where do you go?', 'Tu as une forte fièvre. Où vas-tu ?', 'Isbitaal', ['Isbitaal', 'Suuq', 'Dugsi', 'Jiko'])),
    (5, m(None, 'The doctor: "Dawadan qaado saddex jeer maalintii." What must you do?', 'Le médecin : « Dawadan qaado saddex jeer maalintii. » Que dois-tu faire ?', 'Take this medicine three times a day',
          ['Take this medicine three times a day', 'Eat three times a day', 'Come back in three days', 'Sleep for three days'],
          ['Prendre ce médicament trois fois par jour', 'Manger trois fois par jour', 'Revenir dans trois jours', 'Dormir trois jours'],
          ex='"Saddex jeer" = three times; "maalintii" = in the day.', exf="« Saddex jeer » = trois fois ; « maalintii » = par jour.")),
    (9, pay(None, 'Dawada, labaatan.', 20, 'elder', 'The medicine costs twenty shillings.', "Le médicament coûte vingt shillings.")),
    (13, m(None, 'The doctor says "Naso!" What should you do?', 'Le médecin dit « Naso ! » Que dois-tu faire ?', 'Rest', ['Rest', 'Run', 'Dance', 'Shop'],
           ['Te reposer', 'Courir', 'Danser', 'Faire des courses'])),
    (17, m(None, 'Who works at the isbitaal?', "Qui travaille à l'isbitaal ?", 'Dhakhtar', ['Dhakhtar', 'Baayacmushtar', 'Macallin', 'Mushtari'])),
])

A = 'so-k5b4-'
B4 = topic(A, [
    ('Ilaahay caafimaad ha ku siiyo', 'Get well soon', 'Bon rétablissement', '"Ilaahay caafimaad ha ku siiyo" = may God give you health: said to someone who is sick.', "« Ilaahay caafimaad ha ku siiyo » = que Dieu te donne la santé : à quelqu'un de malade."),
    ('Xoog', 'Strength', 'Force', None, None),
    ('Wuu xanuunayaa', 'It hurts', 'Ça fait mal', None, None),
    ('Caafimaad', 'Health', 'Santé', None, None),
    ('Hadda waan fiicanahay', 'I am better now', 'Je vais mieux', '"Hadda" = now.', "« Hadda » = maintenant."),
    ('I soo arag', 'Come and see me', 'Viens me voir', None, None),
], [
    (1, m(None, 'Cabdi is sick. What do you wish him?', 'Cabdi est malade. Que lui souhaites-tu ?', 'Ilaahay caafimaad ha ku siiyo',
          ['Ilaahay caafimaad ha ku siiyo', 'Mahadsanid', 'Si fiican baad u samaysay', 'Nabad gelyo'], talk=talk('ugo', 'Waan bukaa...', False, 'Mahadsanid!'))),
    (5, m(None, 'Three days later Cabdi smiles: "Hadda waan fiicanahay!" How is he?', 'Trois jours plus tard Cabdi sourit : « Hadda waan fiicanahay ! » Comment va-t-il ?', 'Better',
          ['Better', 'Worse', 'Hungry', 'Lost'], ['Mieux', 'Plus mal', 'Il a faim', 'Perdu'])),
    (9, m(None, 'What is "xoog"?', "Qu'est-ce que « xoog » ?", 'Strength', ['Strength', 'Medicine', 'Pain', 'Doctor'], ['Force', 'Médicament', 'Douleur', 'Médecin'])),
    (13, body(None, 'Gacantaada i tus, aan ku caawiyo.', 'hand', 'elder', '"Aan ku caawiyo" = let me help you.', "« Aan ku caawiyo » = que je t'aide.")),
    (17, ty(None, 'Wish someone a quick recovery.', 'Souhaite un bon rétablissement.', 'Ilaahay caafimaad ha ku siiyo')),
])

B5 = revision('so-k5b5-', [B1, B2, B3, B4])

B6 = day('so-k5b6-', [
    (1, m(None, 'Hodan wakes up: "Waan bukaa, madaxa ayaa i xanuunaya." What is wrong?', "Hodan se réveille : « Waan bukaa, madaxa ayaa i xanuunaya. » Qu'est-ce qui ne va pas ?", 'She is sick, her head hurts',
          ['She is sick, her head hurts', 'She is hungry', 'She is happy', 'She is late'], ['Elle est malade, elle a mal à la tête', 'Elle a faim', 'Elle est contente', 'Elle est en retard'])),
    (4, body(None, 'Madaxaaga taabo.', 'head', 'woman', 'Hooyo checks: feel your head.', "Hooyo vérifie : touche ta tête.")),
    (7, m(None, 'Hot head! Where do you take Hodan?', "Tête chaude ! Où emmènes-tu Hodan ?", 'Isbitaal', ['Isbitaal', 'Suuq', 'Dugsi', 'Jiko'])),
    (10, body(None, 'Maxaa ku xanuunaya? I tus.', 'belly', 'elder', 'The doctor asks what hurts: the belly.', "Le médecin demande ce qui fait mal : le ventre.")),
    (13, pay(None, 'Dawada, soddon.', 30, 'elder', 'Pay for the medicine.', "Paie le médicament.")),
    (16, m(None, 'You leave. What do you say to Hodan?', 'Tu pars. Que dis-tu à Hodan ?', 'Ilaahay caafimaad ha ku siiyo', ['Ilaahay caafimaad ha ku siiyo', 'Mahadsanid', 'Qiimaha dhim', 'Wax ii kordhi'])),
], [B1, B2, B3, B4])

B7 = boss('so-k5b7-',
          m(None, 'The health test. Your belly hurts. Tell the doctor.', "L'épreuve de la santé. Tu as mal au ventre. Dis-le au médecin.", 'Caloosha ayaa i xanuunaysa',
            ['Caloosha ayaa i xanuunaysa', 'Madaxa ayaa i xanuunaya', 'Waan fiicanahay', 'Waan daallanahay'], talk=talk('elder', 'Maxaa ku xanuunaya?', False)),
          m(None, 'The doctor: "Jidhkaaga si fiican baad u ilaalisaa!" What does he say?', 'Le médecin : « Jidhkaaga si fiican baad u ilaalisaa ! » Que dit-il ?', 'You take good care of yourself!',
            ['You take good care of yourself!', 'You are very sick!', 'Go to the market!', 'Buy a shirt!'],
            ['Tu prends bien soin de toi !', 'Tu es très malade !', 'Va au marché !', 'Achète une chemise !'],
            ex='"Ilaali" = look after, "jidhkaaga" = your body.', exf="« Ilaali » = prendre soin de, « jidhkaaga » = ton corps.", talk=talk('elder', 'Jidhkaaga si fiican baad u ilaalisaa!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('so-k5b-1', 'Waan bukaa: I am sick', 'Waan bukaa : je suis malade', B1),
      ('so-k5b-2', 'Maxaa ku xanuunaya? Where it hurts', "Maxaa ku xanuunaya ? Où tu as mal", B2),
      ('so-k5b-3', 'Isbitaal: doctor and medicine', 'Isbitaal : médecin et médicament', B3),
      ('so-k5b-4', 'Ilaahay caafimaad ha ku siiyo: get well', 'Ilaahay caafimaad ha ku siiyo : bon rétablissement', B4),
      ('so-k5b-5', 'Revision: the health chest', 'Révision : le coffre de la santé', B5),
      ('so-k5b-6', 'A day at the clinic', 'Une journée à la clinique', B6),
      ('so-k5b-7', 'The health test', "L'épreuve de la santé", B7)]

# ══ Section 3: getting around (Igbo: ụgbọ ala / okada / keke, nso / anya, kwụsị / chere, njem ọma) ══
A = 'so-k5c1-'
C1 = topic(A, [
    ('Bas', 'Bus, minibus', 'Bus, minibus', '"Bas" = the minibuses that carry people across town; the conductor calls the stops from the door.',
     "« Bas » = les minibus qui traversent la ville ; le receveur crie les arrêts depuis la porte."),
    ('Baabuur', 'Car, vehicle', 'Voiture, véhicule', None, None),
    ('Gaari', 'Cart, vehicle', 'Charrette, véhicule', '"Gaari" = a cart or vehicle: the donkey cart (gaari dameer) still carries water in many towns.', "« Gaari » = une charrette ou un véhicule : la charrette à âne (gaari dameer) porte encore l'eau dans beaucoup de villes."),
    ('Tagsi', 'Taxi', 'Taxi', None, None),
    ('Jid', 'Road', 'Route', None, None),
    ('Safar', 'Journey, to travel', 'Voyage, voyager', None, None),
], [
    (1, m(None, 'A minibus passes; a boy at the door calls the stops. What is it?', "Un minibus passe ; un garçon à la porte crie les arrêts. Qu'est-ce que c'est ?", 'Bas',
          ['Bas', 'Tagsi', 'Gaari', 'Jid'])),
    (5, road(None, 'Boosteejada baska waxay ku taal midigta.', 'right', '"Boosteejada baska" = the bus stop, on the right.', "« Boosteejada baska » = l'arrêt du bus, à droite.")),
    (9, m(None, 'You travel to a far town with big bags. Which one takes long trips?', 'Tu pars pour une ville lointaine avec de gros sacs. Lequel fait les longs trajets ?', 'Bas',
          ['Bas', 'Tagsi', 'Lug', 'Jid'])),
    (13, road(None, 'Jidka raac, toos u soco ilaa suuqa.', 'straight', '"Jidka raac" = follow the road: go straight to the market.', "« Jidka raac » = suis la route : tout droit jusqu'au marché.")),
    (17, m(None, '"Safar" means ...?', '« Safar » veut dire ... ?', 'Journey', ['Journey', 'Car', 'Road', 'Market'], ['Voyage', 'Voiture', 'Route', 'Marché'])),
])

A = 'so-k5c2-'
C2 = topic(A, [
    ('Dhow', 'Near', 'Près', None, None),
    ('Aad u fog', 'Very far', 'Très loin', None, None),
    ('Lug ku soco', 'Walk, go on foot', 'Va à pied', None, None),
    ('Waqti dheer', 'A long time', 'Longtemps', None, None),
    ('Degdeg', 'Hurry, quickly', 'Vite', None, None),
    ('Tartiib tartiib', 'Slowly, gently', 'Doucement', None, None),
], [
    (1, m(None, "Awoowe's house is two minutes away. Hodan: \"Waa dhow, lug ku soco.\" What should you do?", "La maison d'Awoowe est à deux minutes. Hodan : « Waa dhow, lug ku soco. » Que dois-tu faire ?", 'Walk, it is near',
          ['Walk, it is near', 'Take a bus', 'Wait', 'Go home'], ["Marcher, c'est près", 'Prendre un bus', 'Attendre', 'Rentrer'])),
    (5, m(None, 'Hargeisa is far from Mogadishu. Which fits?', 'Hargeisa est loin de Mogadiscio. Lequel convient ?', 'Aad u fog', ['Aad u fog', 'Dhow', 'Lug ku soco', 'Degdeg'])),
    (9, road(None, 'Waa dhow. Bidix u leexo, lug ku soco.', 'left', 'Near: go left on foot.', "Près : à gauche, à pied.")),
    (13, m(None, 'The taxi goes too fast. What do you say?', 'Le taxi va trop vite. Que dis-tu ?', 'Tartiib tartiib!', ['Tartiib tartiib!', 'Degdeg!', 'Waqti dheer', 'Lug ku soco'])),
    (17, road(None, 'Ma lumtay? Dib u noqo.', 'back', 'Lost: turn back.', "Perdu : fais demi-tour.")),
])

A = 'so-k5c3-'
C3 = topic(A, [
    ('Halkan ayaan ka degayaa', 'I am getting off here', 'Je descends ici', '"Ka degayaa" = I am getting down from: "halkan ayaan ka degayaa" = I am getting off here.', "« Ka degayaa » = je descends de : « halkan ayaan ka degayaa » = je descends ici."),
    ('Halkan joogso', 'Stop here', 'Arrête-toi ici', None, None),
    ('I sug', 'Wait for me', 'Attends-moi', None, None),
    ('Kiro', 'Fare', 'Le prix du trajet', '"Kiro" = hire, fare: "kirada" = the fare.', "« Kiro » = location, prix du trajet : « kirada » = le prix du trajet."),
    ('Boosteejo', 'Stop, station', 'Arrêt, gare', None, None),
    ('Halkan', 'Here', 'Ici', None, None),
], [
    (1, m(None, 'The bus reaches your stop. What do you say?', 'Le bus arrive à ton arrêt. Que dis-tu ?', 'Halkan ayaan ka degayaa!',
          ['Halkan ayaan ka degayaa!', 'I sug!', 'Degdeg!', 'Soo dhawoow!'])),
    (5, pay(None, 'Kirada, toban.', 10, 'ugo', '"Kirada" = the fare: ten shillings.', "« Kirada » = le prix du trajet : dix shillings.")),
    (9, m(None, 'You are running to the bus. What do you shout?', 'Tu cours vers le bus. Que cries-tu ?', 'I sug!', ['I sug!', 'Halkan ayaan ka degayaa!', 'Halkan joogso!', 'Waqti dheer!'],
          talk=talk('ugo', 'Degdeg! Basku wuu baxayaa!', False))),
    (13, m(None, 'The taxi must stop at the gate. What do you say?', "Le taxi doit s'arrêter au portail. Que dis-tu ?", 'Halkan joogso', ['Halkan joogso', 'Toos u soco', 'I sug', 'Degdeg'])),
    (17, pay(None, 'Laba baan nahay, kiradu waa labaatan.', 20, 'ugo', '"Laba baan nahay" = we are two: twenty shillings.', "« Laba baan nahay » = nous sommes deux : vingt shillings.")),
])

A = 'so-k5c4-'
C4 = topic(A, [
    ('Nabad gelyo', 'Goodbye, go in peace', 'Au revoir, va en paix', None, None),
    ('Safar wanaagsan', 'Safe journey', 'Bon voyage', None, None),
    ('Soo dhawoow', 'Welcome', 'Bienvenue', '"Soo dhawoow" = come closer: welcome. Said when someone arrives or comes home.', "« Soo dhawoow » = approche : bienvenue. On le dit quand quelqu'un arrive ou rentre."),
    ('Waan imid', 'I have come, I am here', 'Je suis arrivé', None, None),
    ('Magaalo', 'Town, city', 'Ville', None, None),
    ('Muqdisho', 'Mogadishu', 'Mogadiscio', '"Muqdisho" = Mogadishu, the capital, on the Indian Ocean.', "« Muqdisho » = Mogadiscio, la capitale, sur l'océan Indien."),
], [
    (1, m(None, 'Cabdi leaves for Baydhabo. What do you say?', 'Cabdi part pour Baidoa. Que dis-tu ?', 'Safar wanaagsan', ['Safar wanaagsan', 'Soo dhawoow', 'Waan imid', 'Halkan joogso'],
          talk=talk('ugo', 'Baydhabo ayaan u socdaa!', True, 'Mahadsanid!'))),
    (5, m(None, 'Cabdi comes back. Hooyo says "Soo dhawoow!" What does he answer?', 'Cabdi revient. Hooyo dit « Soo dhawoow ! » Que répond-il ?', 'Mahadsanid, waan imid',
          ['Mahadsanid, waan imid', 'Halkan ayaan ka degayaa', 'Safar wanaagsan', 'I sug'], talk=talk('woman', 'Soo dhawoow!', True, 'Mahadsanid, waan imid!'))),
    (9, m(None, 'Muqdisho is a big ...?', 'Muqdisho est une grande ... ?', 'Magaalo', ['Magaalo', 'Guri', 'Jid', 'Boosteejo'])),
    (13, road(None, 'Jidka magaalada, midig u leexo.', 'right', 'The road to town: right.', "La route de la ville : à droite.")),
    (17, ty(None, 'Wish someone a safe journey.', 'Souhaite bon voyage.', 'Safar wanaagsan')),
])

C5 = revision('so-k5c5-', [C1, C2, C3, C4])

C6 = day('so-k5c6-', [
    (1, m(None, 'You go to the big market by bus. The conductor calls the stops. Which bus?', "Tu vas au grand marché en bus. Le receveur crie les arrêts. Quel bus ?", 'The one calling "Suuqa!"',
          ['The one calling "Suuqa!"', 'The one calling "Airport!"', 'Any minibus', 'No minibus'], ['Celui qui crie « Suuqa ! »', 'Celui qui crie « Aéroport ! »', "N'importe lequel", 'Aucun'])),
    (4, pay(None, 'Kirada, toban.', 10, 'ugo', 'The fare.', "Le prix du trajet.")),
    (7, m(None, 'Your stop! You say:', 'Ton arrêt ! Tu dis :', 'Halkan ayaan ka degayaa!', ['Halkan ayaan ka degayaa!', 'I sug!', 'Safar wanaagsan!', 'Soo dhawoow!'])),
    (10, road(None, 'Suuqa? Toos u soco!', 'straight', 'Straight to the market.', "Tout droit vers le marché.")),
    (13, road(None, 'Guriga ku noqo, bidix u leexo.', 'left', 'Home: left.', "La maison : à gauche.")),
    (16, m(None, 'Hooyo at the door: "Soo dhawoow!"', 'Hooyo à la porte : « Soo dhawoow ! »', 'Mahadsanid, waan imid', ['Mahadsanid, waan imid', 'Safar wanaagsan', 'Halkan ayaan ka degayaa', 'Degdeg'])),
], [C1, C2, C3, C4])

C7 = boss('so-k5c7-',
          m(None, 'The travel test. You want the bus to wait. What do you shout?', "L'épreuve du voyage. Tu veux que le bus attende. Que cries-tu ?", 'I sug!',
            ['I sug!', 'Halkan ayaan ka degayaa!', 'Safar wanaagsan!', 'Tartiib tartiib!'], talk=talk('ugo', 'Basku wuu baxayaa!', False)),
          m(None, 'Cabdi: "Jidka waad taqaannaa!" What does he say?', 'Cabdi : « Jidka waad taqaannaa ! » Que dit-il ?', 'You know the way!',
            ['You know the way!', 'You are lost!', 'Pay the fare!', 'Go home!'], ['Tu connais le chemin !', 'Tu es perdu !', 'Paie le trajet !', 'Rentre !'],
            talk=talk('ugo', 'Jidka waad taqaannaa!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('so-k5c-1', 'Bas, baabuur: getting around', 'Bas, baabuur : se déplacer', C1),
      ('so-k5c-2', 'Dhow, fog: near and far', 'Dhow, fog : près et loin', C2),
      ('so-k5c-3', 'Halkan joogso! On the bus', 'Halkan joogso ! Dans le bus', C3),
      ('so-k5c-4', 'Safar wanaagsan, soo dhawoow: leaving and arriving', 'Safar wanaagsan, soo dhawoow : partir et arriver', C4),
      ('so-k5c-5', 'Revision: the travel chest', 'Révision : le coffre du voyage', C5),
      ('so-k5c-6', 'A trip to the big market', 'Un voyage au grand marché', C6),
      ('so-k5c-7', 'The travel test', "L'épreuve du voyage", C7)]

if __name__ == '__main__':
    lk.write(START, END, 5, {1: S1, 2: S2, 3: S3})
