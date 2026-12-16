"""Lingala stage 5, Zando monene (the big Kinshasa market): 3 sections x 7 lessons (12/14, notes/lingala-plan.md).
Mirrors IGBO stage 5 lesson for lesson:
  1 At the market (liputa / bilamba / sapato at the cloth stall, the days mokolo ya yambo .. mposo, eyenga, bargaining
    with kitisa + matabisi, the body)
  2 Health (Nazali malamu te, where it hurts on your own character, lopitalo + monganga + nkisi, Nzambe apesa yo makasi)
  3 Getting around (bisi, motuka, wewa, kamio; near / far, Nakokita awa, mbongo ya motuka, Mobembo malamu / Ozongi?)
Scenes: cloth stall, body (the learner's avatar), crossroads, shop (paying). Run AFTER lingala_stage4.py:
  python art/lessons/lingala_stage5.py      (every line needs native review)
Body commands fit anyone: "Simba moto na yo" (touch your head); Lingala "yo" has no boy / girl forms."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('lk', HERE / 'lingala_kit.py')
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
spec4 = importlib.util.spec_from_file_location('l4', HERE / 'lingala_stage4.py')
l4 = importlib.util.module_from_spec(spec4); spec4.loader.exec_module(l4)
m, ty, talk, road, act, WHO = lk.m, lk.ty, lk.talk, lk.road, lk.act, lk.WHO
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
cloth, pay, shop = l4.cloth, l4.pay, l4.shop
START, END = '  // >>> stage-5 (art/lessons/lingala_stage5.py)', '  // <<< stage-5'

# labels must match BODY_PARTS in src/features/lessons/BodyScene.tsx (same as twi_stage5.py)
BP = {'head': ('Head', 'Tête'), 'eye': ('Eyes', 'Yeux'), 'nose': ('Nose', 'Nez'), 'mouth': ('Mouth', 'Bouche'), 'ear': ('Ear', 'Oreille'),
      'hand': ('Hand', 'Main'), 'belly': ('Belly', 'Ventre'), 'leg': ('Leg and foot', 'Jambe et pied')}


def body(i, line, goal, npc, ex, exf):
    others = [k for k in BP if k != goal][:3]
    keys = sorted([goal] + others, key=list(BP).index)
    return m(i, f'Do what {WHO[npc]} says: "{line}"', f'Fais ce que dit {WHO[npc]} : « {line} »', BP[goal][0],
             [BP[k][0] for k in keys], [BP[k][1] for k in keys], BP[goal][1], ex, exf,
             act={'scene': 'body', 'line': line, 'npc': npc})


# ══ Section 1: at the market (Igbo: cloth stall, market days, bargaining, the body, revision, a day at Nkwọ, test) ══
A = 'ln-k5a1-'
A1 = topic(A, [
    ('Zando', 'Market', 'Marché', '"Zando" = market. The Zando in Kinshasa (the Grand Marché) is one of the biggest markets in Central Africa.',
     "« Zando » = marché. Le Zando de Kinshasa (le Grand Marché) est l'un des plus grands marchés d'Afrique centrale."),
    ('Bilamba', 'Clothes', 'Vêtements', '"Elamba" = a garment, "bilamba" = clothes.', "« Elamba » = un vêtement, « bilamba » = des vêtements."),
    ('Kolata', 'To wear, to dress', "S'habiller, porter", '"Kolata kitoko" = to dress well: Kinshasa\'s sapeurs are famous for it.', "« Kolata kitoko » = bien s'habiller : les sapeurs de Kinshasa en sont célèbres."),
    ('Saki', 'Bag', 'Sac', None, None),
    ('Somba', 'Buy', 'Achète', None, None),
    ('Kiliya', 'Customer', 'Client', '"Kiliya" = customer: sellers call out "Kiliya, yaka!"', "« Kiliya » = client : les vendeurs crient « Kiliya, yaka ! »"),
], [
    (1, cloth(None, 'Kiliya, pesa ngai liputa.', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], 'Wax print is the queen of cloths at the Zando.', "Le wax est la reine des tissus au Zando.")),
    (4, cloth(None, 'Nalingi simisi oyo.', 'uwe', 'elder', ['akwa', 'okpu', 'shoes'], '"Simisi oyo" = this shirt.', "« Simisi oyo » = cette chemise.")),
    (7, cloth(None, 'Pesa ngai saki.', 'bag', 'ugo', ['akwa', 'uwe', 'ichafu'], '"Saki" = bag.', "« Saki » = sac.")),
    (10, cloth(None, 'Kitambala ya kitoko, palado.', 'ichafu', 'woman', ['okpu', 'shoes', 'bag'], '"Ya kitoko" = pretty: the pretty head-tie.', "« Ya kitoko » = joli : le joli foulard.")),
    (13, m(None, 'A seller calls you "Kiliya!" What does it mean?', "Une vendeuse t'appelle « Kiliya ! » Que veut-il dire ?", 'Customer',
           ['Customer', 'Thief', 'Teacher', 'Stranger'], ['Client', 'Voleur', 'Enseignant', 'Étranger'],
           talk=talk('woman', 'Kiliya, yaka!', True, 'Mbote!'))),
    (16, cloth(None, 'Zwa mbongo, kiliya.', 'money', 'woman', ['akwa', 'uwe', 'shoes'], 'Take the money.', "Prends l'argent.")),
    (19, cloth(None, 'Nalingi sapato oyo.', 'shoes', 'ugo', ['akwa', 'okpu', 'bag'], 'The shoes.', "Les chaussures.")),
])

A = 'ln-k5a2-'
A2 = topic(A, [
    ('Mokolo ya yambo', 'Monday', 'Lundi', '"Mokolo ya yambo" = the first day: Monday.', "« Mokolo ya yambo » = le premier jour : lundi."),
    ('Mokolo ya mibale', 'Tuesday', 'Mardi', None, None),
    ('Mokolo ya misato', 'Wednesday', 'Mercredi', None, None),
    ('Mokolo ya minei', 'Thursday', 'Jeudi', None, None),
    ('Mokolo ya mitano', 'Friday', 'Vendredi', None, None),
    ('Mposo', 'Saturday, week', 'Samedi, semaine', '"Mposo" = Saturday, and also a week.', "« Mposo » = samedi, et aussi une semaine."),
    ('Eyenga', 'Sunday', 'Dimanche', '"Eyenga" = feast: Sunday, the day of church and family.', "« Eyenga » = fête : dimanche, le jour de l'église et de la famille."),
], [
    (1, m(None, 'Most Lingala days are counted. "Mokolo ya yambo" is the first day. Which day is it?', 'La plupart des jours en lingala se comptent. « Mokolo ya yambo » est le premier jour. Lequel ?', 'Monday',
          ['Monday', 'Sunday', 'Friday', 'Wednesday'], ['Lundi', 'Dimanche', 'Vendredi', 'Mercredi'],
          ex='Monday = day one, Tuesday = day two ... Friday = day five; then mposo and eyenga.', exf="Lundi = jour un, mardi = jour deux ... vendredi = jour cinq ; puis mposo et eyenga.")),
    (5, m(None, 'Lelo ezali mokolo ya yambo. Mokolo oyo ekolanda ezali ...?', 'Lelo ezali mokolo ya yambo. Mokolo oyo ekolanda ezali ... ?', 'Mokolo ya mibale',
          ['Mokolo ya mibale', 'Eyenga', 'Mokolo ya mitano', 'Mposo'], ex='Today Monday, the next day Tuesday ("ekolanda" = that follows).', exf="Aujourd'hui lundi, le jour suivant mardi (« ekolanda » = qui suit).")),
    (9, m(None, 'The family goes to church on Sunday. Which day?', "La famille va à l'église le dimanche. Quel jour ?", 'Eyenga', ['Eyenga', 'Mposo', 'Mokolo ya yambo', 'Mokolo ya minei'])),
    (13, m(None, 'Friday is day five. Which day?', 'Vendredi est le jour cinq. Lequel ?', 'Mokolo ya mitano', ['Mokolo ya mitano', 'Mokolo ya misato', 'Mposo', 'Eyenga'])),
    (17, ty(None, 'Type "Saturday" in Lingala.', 'Écris « samedi » en lingala.', 'Mposo')),
])

A = 'ln-k5a3-'
A3 = topic(A, [
    ('Talo boni?', 'How much is it?', 'Combien ça coûte ?', '"Talo" = "ntalo" = price.', "« Talo » = « ntalo » = prix."),
    ('Kitisa', 'Lower it', 'Baisse', None, None),
    ('Matabisi', 'A little extra', 'Un petit plus', '"Matabisi" = the little extra (or tip) a seller adds for a good customer.', "« Matabisi » = le petit plus (ou pourboire) pour un bon client."),
    ('Ebongi', 'It is fine, deal', "C'est bon, d'accord", None, None),
    ('Nakoki te', 'I cannot', 'Je ne peux pas', None, None),
    ('Koteka', 'To sell', 'Vendre', None, None),
], [
    (1, m(None, 'The liputa is 300 francs. You think it is too much. What do you say?', 'Le pagne coûte 300 francs. Tu trouves ça trop. Que dis-tu ?', 'Kitisa ntalo moke',
          ['Kitisa ntalo moke', 'Zongisa mbongo', 'Ezali kitoko', 'Matondi'])),
    (5, m(None, 'The seller: "Nakoki kokitisa te." What does she mean?', 'La vendeuse : « Nakoki kokitisa te. » Que veut-elle dire ?', 'I cannot lower it',
          ['I cannot lower it', 'I will lower it', 'It is free', 'Come tomorrow'], ['Je ne peux pas baisser', 'Je vais baisser', "C'est gratuit", 'Reviens demain'],
          talk=talk('woman', 'Nakoki kokitisa te.', False))),
    (9, pay(None, 'Ebongi, pesa falanga ntuku misato.', 30, 'woman', 'Deal: thirty francs.', "Marché conclu : trente francs.")),
    (13, m(None, 'You buy a lot. You smile and ask for a little extra. What do you say?', 'Tu achètes beaucoup. Tu souris et demandes un petit plus. Que dis-tu ?', 'Pesa ngai matabisi',
           ['Pesa ngai matabisi', 'Kitisa', 'Nakoki te', 'Esili'])),
    (17, pay(None, 'Nyonso ezali falanga ntuku mitano.', 50, 'elder', 'Fifty francs in all.', "Cinquante francs en tout.")),
])

A = 'ln-k5a4-'
A4 = topic(A, [
    ('Moto', 'Head', 'Tête', '"Moto" = head; the same letters also mean person and fire.', "« Moto » = tête ; les mêmes lettres veulent aussi dire personne et feu."),
    ('Miso', 'Eyes', 'Yeux', '"Liso" = an eye, "miso" = eyes.', "« Liso » = un œil, « miso » = des yeux."),
    ('Zolo', 'Nose', 'Nez', None, None),
    ('Monoko', 'Mouth', 'Bouche', None, None),
    ('Litoi', 'Ear', 'Oreille', None, None),
    ('Loboko', 'Hand, arm', 'Main, bras', None, None),
    ('Lokolo', 'Leg, foot', 'Jambe, pied', None, None),
], [
    (2, body(None, 'Simba moto na yo.', 'head', 'woman', '"Simba" = hold, touch; "moto na yo" = your head.', "« Simba » = tiens, touche ; « moto na yo » = ta tête.")),
    (5, body(None, 'Simba miso na yo.', 'eye', 'ugo', '"Miso" = eyes.', "« Miso » = yeux.")),
    (8, body(None, 'Simba zolo na yo.', 'nose', 'woman', '"Zolo" = nose.', "« Zolo » = nez.")),
    (11, body(None, 'Simba monoko na yo.', 'mouth', 'elder', '"Monoko" = mouth.', "« Monoko » = bouche.")),
    (14, body(None, 'Simba litoi na yo.', 'ear', 'ugo', '"Litoi" = ear.', "« Litoi » = oreille.")),
    (17, body(None, 'Lakisa ngai loboko na yo.', 'hand', 'woman', '"Lakisa ngai" = show me. Loboko = hand.', "« Lakisa ngai » = montre-moi. Loboko = main.")),
    (20, body(None, 'Simba lokolo na yo.', 'leg', 'elder', '"Lokolo" = leg and foot.', "« Lokolo » = jambe et pied.")),
])

A5 = revision('ln-k5a5-', [A1, A2, A3, A4])

A6 = day('ln-k5a6-', [
    (1, m(None, 'Saturday morning: Esengo says "Tokende na Zando!" What does she want?', 'Samedi matin : Esengo dit « Tokende na Zando ! » Que veut-elle ?', 'To go to the market',
          ['To go to the market', 'To sleep', 'To cook', 'To go to school'], ['Aller au marché', 'Dormir', 'Cuisiner', "Aller à l'école"],
          ex='"Tokende" = let us go.', exf="« Tokende » = allons-y.", talk=talk('woman', 'Tokende na Zando!', True))),
    (4, cloth(None, 'Kiliya, pesa ngai liputa.', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], 'The liputa.', "Le pagne.")),
    (7, m(None, 'Too dear! What do you say?', 'Trop cher ! Que dis-tu ?', 'Kitisa ntalo moke', ['Kitisa ntalo moke', 'Zongisa mbongo', 'Nakoki te', 'Tokende'])),
    (10, pay(None, 'Ebongi, falanga ntuku minei.', 40, 'woman', 'Forty francs.', "Quarante francs.")),
    (13, body(None, 'Bato mingi! Lakisa ngai loboko na yo.', 'hand', 'elder', "Big crowd: give the elder your hand so you don't get lost.", "Grande foule : donne la main à l'ancien pour ne pas te perdre.")),
    (16, cloth(None, 'Nalingi sapato oyo.', 'shoes', 'ugo', ['akwa', 'okpu', 'bag'], 'New shoes for Kiese.', "Des chaussures pour Kiese.")),
], [A1, A2, A3, A4])

A7 = boss('ln-k5a7-',
          m(None, 'The market test. A seller asks 100 francs for a shirt worth 60. Best answer?', "L'épreuve du marché. Une vendeuse demande 100 francs pour une chemise qui en vaut 60. Meilleure réponse ?",
            'Ntalo makasi, kitisa moke', ['Ntalo makasi, kitisa moke', 'Ebongi, pesa ngai', 'Nalingi simisi te', 'Zongisa mbongo'], talk=talk('woman', 'Falanga nkama!', False)),
          m(None, 'The seller laughs: "Ozali mwana zando!" What are you?', 'La vendeuse rit : « Ozali mwana zando ! » Que es-tu ?', 'A child of the market',
            ['A child of the market', 'A stranger', 'A drummer', 'A teacher'], ['Un enfant du marché', 'Un étranger', 'Un tambourineur', 'Un enseignant'],
            ex='"Mwana zando" = child of the market: your title for this stage!', exf="« Mwana zando » = enfant du marché : ton titre !", talk=talk('woman', 'Ozali mwana zando!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('ln-k5a-1', 'Zando: at the cloth stall', 'Zando : au stand de tissus', A1),
      ('ln-k5a-2', 'Mokolo ya yambo to eyenga: the days', 'Mokolo ya yambo à eyenga : les jours', A2),
      ('ln-k5a-3', 'Kitisa! Bargaining', 'Kitisa ! Marchander', A3),
      ('ln-k5a-4', 'Moto, miso, loboko: the body', 'Moto, miso, loboko : le corps', A4),
      ('ln-k5a-5', 'Revision: the market chest', 'Révision : le coffre du marché', A5),
      ('ln-k5a-6', 'A Saturday at the Zando', 'Un samedi au Zando', A6),
      ('ln-k5a-7', 'The market test', "L'épreuve du marché", A7)]

# ══ Section 2: health (Igbo: ahụ adịghị m, where it hurts, clinic, get well) ══
A = 'ln-k5b1-'
B1 = topic(A, [
    ('Nazali malamu te', 'I am not well', 'Je ne vais pas bien', '"Nazali malamu" = I am well; "te" at the end = not.', "« Nazali malamu » = je vais bien ; « te » à la fin = pas."),
    ('Bokono', 'Sickness', 'Maladie', None, None),
    ('Molunge ya nzoto', 'Fever', 'Fièvre', '"Molunge ya nzoto" = heat of the body: fever (often malaria).', "« Molunge ya nzoto » = chaleur du corps : la fièvre (souvent le paludisme)."),
    ('Nalembi', 'I am tired', 'Je suis fatigué', None, None),
    ('Nzoto', 'Body', 'Corps', None, None),
    ('Nazali malamu', 'I am well', 'Je vais bien', None, None),
], [
    (1, m(None, 'Kiese looks pale: "Nazali malamu te." What is wrong?', "Kiese est pâle : « Nazali malamu te. » Qu'est-ce qui ne va pas ?", 'He is not well',
          ['He is not well', 'He is hungry', 'He is happy', 'He is late'], ['Il ne va pas bien', 'Il a faim', 'Il est content', 'Il est en retard'],
          talk=talk('ugo', 'Nazali malamu te...', False))),
    (5, body(None, 'Simba moto na yo. Ezali moto?', 'head', 'woman', 'Feel your head: is it hot? A hot body can mean molunge ya nzoto (fever).', "Touche ta tête : est-elle chaude ? Un corps chaud peut vouloir dire la fièvre.")),
    (9, m(None, 'Esengo asks "Nzoto ezali malamu?" You feel fine. What do you say?', 'Esengo demande « Nzoto ezali malamu ? » Tu vas bien. Que dis-tu ?', 'Nazali malamu',
          ['Nazali malamu', 'Nazali malamu te', 'Nalembi', 'Bokono'])),
    (13, m(None, '"Molunge ya nzoto" is common in the rainy season. What is it?', "« Molunge ya nzoto » est courant à la saison des pluies. Qu'est-ce que c'est ?", 'Fever',
           ['Fever', 'A food', 'A dance', 'A cloth'], ['La fièvre', 'Un plat', 'Une danse', 'Un tissu'])),
    (17, ty(None, 'Say you are tired.', 'Dis que tu es fatigué.', 'Nalembi')),
])

A = 'ln-k5b2-'
B2 = topic(A, [
    ('Moto ezali kobeta ngai', 'My head hurts', "J'ai mal à la tête", '"... ezali kobeta ngai" = ... is beating me: ... hurts.', "« ... ezali kobeta ngai » = ... me bat : ... me fait mal."),
    ('Libumu ezali kobeta ngai', 'My belly hurts', "J'ai mal au ventre", None, None),
    ('Libumu', 'Belly', 'Ventre', None, None),
    ('Wapi ezali kobeta yo?', 'Where does it hurt?', 'Où as-tu mal ?', None, None),
    ('Pasi', 'Pain', 'Douleur', None, None),
    ('Nakweyi', 'I fell down', 'Je suis tombé', None, None),
], [
    (2, body(None, 'Moto ezali kobeta yo? Simba yango.', 'head', 'woman', 'Does your head hurt? Touch it.', "Tu as mal à la tête ? Touche-la.")),
    (5, body(None, 'Libumu ezali kobeta yo? Lakisa ngai.', 'belly', 'woman', '"Libumu" = belly.', "« Libumu » = ventre.")),
    (8, body(None, 'Okweyi! Lokolo ezali kobeta yo? Lakisa ngai.', 'leg', 'ugo', 'Kiese fell: does your leg hurt?', "Kiese est tombé : ta jambe fait mal ?")),
    (11, body(None, 'Litoi ezali kobeta yo? Simba yango.', 'ear', 'elder', 'Earache?', "Mal à l'oreille ?")),
    (14, m(None, 'The doctor asks "Wapi ezali kobeta yo?" What does she want?', 'Le médecin demande « Wapi ezali kobeta yo ? » Que veut-elle ?', 'Where it hurts',
           ['Where it hurts', 'Your name', 'Your money', 'Your age'], ['Où tu as mal', 'Ton nom', 'Ton argent', 'Ton âge'])),
    (17, ty(None, 'Say your head hurts.', 'Dis que tu as mal à la tête.', 'Moto ezali kobeta ngai')),
])

A = 'ln-k5b3-'
B3 = topic(A, [
    ('Lopitalo', 'Hospital', 'Hôpital', None, None),
    ('Monganga', 'Doctor, healer', 'Médecin, guérisseur', None, None),
    ('Nkisi', 'Medicine', 'Médicament', None, None),
    ('Mela nkisi', 'Take the medicine', 'Prends le médicament', '"Mela" = drink: medicine is "drunk" in Lingala.', "« Mela » = bois : on « boit » un médicament en lingala."),
    ('Pema', 'Rest', 'Repose-toi', None, None),
    ('Mokoni', 'Sick person, patient', 'Malade, patient', None, None),
], [
    (1, m(None, 'You have a high fever. Where do you go?', 'Tu as une forte fièvre. Où vas-tu ?', 'Lopitalo', ['Lopitalo', 'Zando', 'Eteyelo', 'Kuku'])),
    (5, m(None, 'The doctor: "Mela nkisi oyo mbala misato na mokolo." What must you do?', 'Le médecin : « Mela nkisi oyo mbala misato na mokolo. » Que dois-tu faire ?', 'Take this medicine three times a day',
          ['Take this medicine three times a day', 'Eat three times a day', 'Come back in three days', 'Sleep for three days'],
          ['Prendre ce médicament trois fois par jour', 'Manger trois fois par jour', 'Revenir dans trois jours', 'Dormir trois jours'],
          ex='"Mbala misato" = three times (mbala = a time, and also a tuber); "na mokolo" = a day.', exf="« Mbala misato » = trois fois (mbala = une fois, et aussi un tubercule) ; « na mokolo » = par jour.")),
    (9, pay(None, 'Nkisi ezali falanga ntuku mibale.', 20, 'elder', 'The medicine costs twenty francs.', "Le médicament coûte vingt francs.")),
    (13, m(None, 'The doctor says "Pema!" What should you do?', 'Le médecin dit « Pema ! » Que dois-tu faire ?', 'Rest', ['Rest', 'Run', 'Dance', 'Shop'],
           ['Te reposer', 'Courir', 'Danser', 'Faire des courses'])),
    (17, m(None, 'Who works at the lopitalo?', 'Qui travaille au lopitalo ?', 'Monganga', ['Monganga', 'Moteki', 'Molakisi', 'Kiliya'])),
])

A = 'ln-k5b4-'
B4 = topic(A, [
    ('Nzambe apesa yo makasi', 'Get well soon', 'Bon rétablissement', '"May God give you strength": said to someone who is sick.', "« Que Dieu te donne la force » : à quelqu'un de malade."),
    ('Makasi', 'Strength', 'Force', None, None),
    ('Ezali kobeta ngai', 'It hurts me', 'Ça me fait mal', None, None),
    ('Nzoto kolongonu', 'Good health', 'Bonne santé', None, None),
    ('Nazali malamu sikoyo', 'I feel better now', 'Je vais mieux maintenant', None, None),
    ('Yaka kotala ngai', 'Come and see me', 'Viens me voir', None, None),
], [
    (1, m(None, 'Kiese is sick. What do you wish him?', 'Kiese est malade. Que lui souhaites-tu ?', 'Nzambe apesa yo makasi',
          ['Nzambe apesa yo makasi', 'Mbotama malamu', 'Osali malamu', 'Kende malamu'], talk=talk('ugo', 'Nazali malamu te...', False, 'Matondi!'))),
    (5, m(None, 'Three days later Kiese smiles: "Nazali malamu sikoyo!" How is he?', 'Trois jours plus tard Kiese sourit : « Nazali malamu sikoyo ! » Comment va-t-il ?', 'Better',
          ['Better', 'Worse', 'Hungry', 'Lost'], ['Mieux', 'Plus mal', 'Il a faim', 'Perdu'])),
    (9, m(None, 'What is "makasi"?', "Qu'est-ce que « makasi » ?", 'Strength', ['Strength', 'Medicine', 'Pain', 'Doctor'], ['Force', 'Médicament', 'Douleur', 'Médecin'])),
    (13, body(None, 'Lakisa ngai loboko na yo, nakosalisa yo.', 'hand', 'elder', '"Nakosalisa yo" = I will help you.', "« Nakosalisa yo » = je vais t'aider.")),
    (17, ty(None, 'Wish someone strength (get well).', 'Souhaite un bon rétablissement.', 'Nzambe apesa yo makasi')),
])

B5 = revision('ln-k5b5-', [B1, B2, B3, B4])

B6 = day('ln-k5b6-', [
    (1, m(None, 'Esengo wakes up: "Nazali malamu te, moto ezali kobeta ngai." What is wrong?', "Esengo se réveille : « Nazali malamu te, moto ezali kobeta ngai. » Qu'est-ce qui ne va pas ?", 'She is unwell, her head hurts',
          ['She is unwell, her head hurts', 'She is hungry', 'She is happy', 'She is late'], ['Elle est malade, elle a mal à la tête', 'Elle a faim', 'Elle est contente', 'Elle est en retard'])),
    (4, body(None, 'Simba moto na yo.', 'head', 'woman', 'Mama checks: feel your head.', "Maman vérifie : touche ta tête.")),
    (7, m(None, 'Hot head! Where do you take Esengo?', 'Tête chaude ! Où emmènes-tu Esengo ?', 'Lopitalo', ['Lopitalo', 'Zando', 'Eteyelo', 'Kuku'])),
    (10, body(None, 'Wapi ezali kobeta yo? Lakisa ngai.', 'belly', 'elder', 'The doctor asks where it hurts: the belly.', "Le médecin demande où ça fait mal : le ventre.")),
    (13, pay(None, 'Nkisi ezali falanga ntuku misato.', 30, 'elder', 'Pay for the medicine.', "Paie le médicament.")),
    (16, m(None, 'You leave. What do you say to Esengo?', 'Tu pars. Que dis-tu à Esengo ?', 'Nzambe apesa yo makasi', ['Nzambe apesa yo makasi', 'Mbotama malamu', 'Kitisa', 'Pesa ngai matabisi'])),
], [B1, B2, B3, B4])

B7 = boss('ln-k5b7-',
          m(None, 'The health test. Your belly hurts. Tell the doctor.', "L'épreuve de la santé. Tu as mal au ventre. Dis-le au médecin.", 'Libumu ezali kobeta ngai',
            ['Libumu ezali kobeta ngai', 'Moto ezali kobeta ngai', 'Nazali malamu', 'Nalembi'], talk=talk('elder', 'Wapi ezali kobeta yo?', False)),
          m(None, 'The doctor: "Obatelaka nzoto na yo malamu!" What does he say?', 'Le médecin : « Obatelaka nzoto na yo malamu ! » Que dit-il ?', 'You take good care of yourself!',
            ['You take good care of yourself!', 'You are very sick!', 'Go to the market!', 'Buy a shirt!'],
            ['Tu prends bien soin de toi !', 'Tu es très malade !', 'Va au marché !', 'Achète une chemise !'], talk=talk('elder', 'Obatelaka nzoto na yo malamu!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('ln-k5b-1', 'Nazali malamu te: I am not well', 'Nazali malamu te : je ne vais pas bien', B1),
      ('ln-k5b-2', 'Wapi ezali kobeta yo? Where it hurts', 'Wapi ezali kobeta yo ? Où tu as mal', B2),
      ('ln-k5b-3', 'Lopitalo: doctor and medicine', 'Lopitalo : médecin et médicament', B3),
      ('ln-k5b-4', 'Nzambe apesa yo makasi: get well', 'Nzambe apesa yo makasi : bon rétablissement', B4),
      ('ln-k5b-5', 'Revision: the health chest', 'Révision : le coffre de la santé', B5),
      ('ln-k5b-6', 'A day at the hospital', "Une journée à l'hôpital", B6),
      ('ln-k5b-7', 'The health test', "L'épreuve de la santé", B7)]

# ══ Section 3: getting around (Igbo: ụgbọ ala / okada / keke, nso / anya, kwụsị / chere, njem ọma) ══
A = 'ln-k5c1-'
C1 = topic(A, [
    ('Bisi', 'Bus, minibus', 'Bus, minibus', '"Bisi" = bus: Kinshasa\'s minibuses are packed, and a conductor shouts where they go.',
     "« Bisi » = bus : les minibus de Kinshasa sont pleins, et un receveur crie la destination."),
    ('Motuka', 'Car', 'Voiture', None, None),
    ('Wewa', 'Motorbike taxi', 'Moto-taxi', None, None),
    ('Kamio', 'Truck', 'Camion', None, None),
    ('Nzela', 'Road, way', 'Route, chemin', None, None),
    ('Mobembo', 'Journey, trip', 'Voyage', None, None),
], [
    (1, m(None, 'A conductor shouts "Zando! Zando!" from a minibus. What is the minibus called?', 'Un receveur crie « Zando ! Zando ! » depuis un minibus. Comment ça se dit ?', 'Bisi',
          ['Bisi', 'Wewa', 'Motuka', 'Nzela'])),
    (5, road(None, 'Esika ya bisi ezali na loboko ya mobali.', 'right', '"Esika ya bisi" = the bus stop, on the right.', "« Esika ya bisi » = l'arrêt de bus, à droite.")),
    (9, m(None, 'You are late and the road is jammed. What is quickest?', 'Tu es en retard et la route est bouchée. Le plus rapide ?', 'Wewa', ['Wewa', 'Kamio', 'Bisi', 'Lokolo'])),
    (13, road(None, 'Landa nzela, kende sembo tii na zando.', 'straight', '"Tii na zando" = up to the market: go straight on.', "« Tii na zando » = jusqu'au marché : tout droit.")),
    (17, m(None, '"Mobembo" means ...?', '« Mobembo » veut dire ... ?', 'Journey', ['Journey', 'Car', 'Road', 'Market'], ['Voyage', 'Voiture', 'Route', 'Marché'])),
])

A = 'ln-k5c2-'
C2 = topic(A, [
    ('Ezali penepene', 'It is near', "C'est près", None, None),
    ('Ezali mosika mingi', 'It is very far', "C'est très loin", None, None),
    ('Na makolo', 'On foot', 'À pied', '"Na makolo" = with the feet: on foot.', "« Na makolo » = avec les pieds : à pied."),
    ('Ekozwa ntango', 'It will take long', 'Ça va prendre du temps', None, None),
    ('Noki', 'Quickly', 'Vite', None, None),
    ('Malembe', 'Slowly', 'Doucement', None, None),
], [
    (1, m(None, "Koko's house is two minutes away. Esengo: \"Ezali penepene, kende na makolo.\" What should you do?", 'La maison de Koko est à deux minutes. Esengo : « Ezali penepene, kende na makolo. » Que dois-tu faire ?', 'Walk, it is near',
          ['Walk, it is near', 'Take a bus', 'Wait', 'Go home'], ["Marcher, c'est près", 'Prendre un bus', 'Attendre', 'Rentrer'])),
    (5, m(None, 'Lubumbashi is far from Kinshasa. Which fits?', 'Lubumbashi est loin de Kinshasa. Lequel convient ?', 'Ezali mosika mingi', ['Ezali mosika mingi', 'Ezali penepene', 'Na makolo', 'Noki'])),
    (9, road(None, 'Ezali penepene. Kende na loboko ya mwasi na makolo.', 'left', 'Near: go left on foot.', "Près : à gauche, à pied.")),
    (13, m(None, 'The wewa goes too fast. What do you say?', 'Le wewa va trop vite. Que dis-tu ?', 'Malembe! Malembe!', ['Malembe! Malembe!', 'Noki! Noki!', 'Ekozwa ntango', 'Na makolo'])),
    (17, road(None, 'Obungi? Zonga sima.', 'back', 'Lost: turn back.', "Perdu : fais demi-tour.")),
])

A = 'ln-k5c3-'
C3 = topic(A, [
    ('Nakokita awa', 'I will get off here', 'Je descends ici', '"Kokita" = to get down: "nakokita awa" = I will get off here.', "« Kokita » = descendre : « nakokita awa » = je descends ici."),
    ('Telema awa', 'Stop here', 'Arrête-toi ici', None, None),
    ('Zela ngai', 'Wait for me', 'Attends-moi', None, None),
    ('Mbongo ya motuka', 'Fare', 'Le prix du trajet', '"Mbongo ya motuka" = car money: the fare.', "« Mbongo ya motuka » = l'argent de la voiture : le prix du trajet."),
    ('Esika', 'Place, stop', 'Endroit, arrêt', None, None),
    ('Awa', 'Here', 'Ici', None, None),
], [
    (1, m(None, 'The bus reaches your stop. What do you say?', 'Le bus arrive à ton arrêt. Que dis-tu ?', 'Nakokita awa!',
          ['Nakokita awa!', 'Zela ngai!', 'Noki!', 'Oyei malamu!'])),
    (5, pay(None, 'Mbongo ya motuka ezali falanga zomi.', 10, 'ugo', '"Mbongo ya motuka" = the fare: ten francs.', "« Mbongo ya motuka » = le prix du trajet : dix francs.")),
    (9, m(None, 'You are running to the bus. What do you shout?', 'Tu cours vers le bus. Que cries-tu ?', 'Zela ngai!', ['Zela ngai!', 'Nakokita awa!', 'Telema awa!', 'Ekozwa ntango!'],
          talk=talk('ugo', 'Noki! Bisi ezali kokende!', False))),
    (13, m(None, 'The wewa must stop at the gate. What do you say?', "Le wewa doit s'arrêter au portail. Que dis-tu ?", 'Telema awa', ['Telema awa', 'Kende sembo', 'Zela ngai', 'Noki'])),
    (17, pay(None, 'Biso mibale, mbongo ya motuka ezali falanga ntuku mibale.', 20, 'ugo', '"Biso mibale" = the two of us: twenty francs.', "« Biso mibale » = nous deux : vingt francs.")),
])

A = 'ln-k5c4-'
C4 = topic(A, [
    ('Mobembo malamu', 'Safe journey', 'Bon voyage', None, None),
    ('Bozongi malamu', 'Welcome back (to many)', 'Bon retour', None, None),
    ('Ozongi?', 'You are back?', 'Tu es rentré ?', '"Ozongi?" = you are back? A warm welcome home. Answer "Iyo, nazongi".', "« Ozongi ? » = tu es rentré ? Un bon accueil. Réponds « Iyo, nazongi »."),
    ('Nazongi', 'I am back', 'Je suis rentré', None, None),
    ('Engumba', 'Town, city', 'Ville', None, None),
    ('Mboka', 'Village, home country', 'Village, pays', '"Mboka" = village, home place, and country.', "« Mboka » = village, chez soi, et pays."),
], [
    (1, m(None, 'Kiese leaves for Lubumbashi. What do you say?', 'Kiese part pour Lubumbashi. Que dis-tu ?', 'Mobembo malamu', ['Mobembo malamu', 'Bozongi malamu', 'Nazongi', 'Telema'],
          talk=talk('ugo', 'Nazali kokende na Lubumbashi!', True, 'Matondi!'))),
    (5, m(None, 'Kiese comes back. Mama says "Ozongi?" What does he answer?', 'Kiese revient. Maman dit « Ozongi ? » Que répond-il ?', 'Iyo, nazongi',
          ['Iyo, nazongi', 'Te, nakokita awa', 'Mobembo malamu', 'Zela ngai'], talk=talk('woman', 'Ozongi?', True, 'Iyo, nazongi!'))),
    (9, m(None, 'Kinshasa is a big ...?', 'Kinshasa est une grande ... ?', 'Engumba', ['Engumba', 'Mboka', 'Nzela', 'Esika'])),
    (13, road(None, 'Nzela ya mboka, kende na loboko ya mobali.', 'right', 'The village road: right.', "La route du village : à droite.")),
    (17, ty(None, 'Wish someone a safe journey.', 'Souhaite bon voyage.', 'Mobembo malamu')),
])

C5 = revision('ln-k5c5-', [C1, C2, C3, C4])

C6 = day('ln-k5c6-', [
    (1, m(None, 'You go to the Zando by bus. The conductor shouts. Which bus?', 'Tu vas au Zando en bus. Le receveur crie. Quel bus ?', 'The one shouting "Zando!"',
          ['The one shouting "Zando!"', 'The one shouting "Matadi!"', 'Any bus', 'No bus'], ['Celui qui crie « Zando ! »', 'Celui qui crie « Matadi ! »', "N'importe lequel", 'Aucun'])),
    (4, pay(None, 'Mbongo ya motuka ezali falanga zomi.', 10, 'ugo', 'The fare.', "Le prix du trajet.")),
    (7, m(None, 'Your stop! You say:', 'Ton arrêt ! Tu dis :', 'Nakokita awa!', ['Nakokita awa!', 'Zela ngai!', 'Mobembo malamu!', 'Oyei malamu!'])),
    (10, road(None, 'Zando, kende sembo!', 'straight', 'Straight to the market.', "Tout droit vers le marché.")),
    (13, road(None, 'Zonga na ndako, kende na loboko ya mwasi.', 'left', 'Home: left.', "La maison : à gauche.")),
    (16, m(None, 'Mama at the door: "Ozongi?"', 'Maman à la porte : « Ozongi ? »', 'Iyo, nazongi', ['Iyo, nazongi', 'Mobembo malamu', 'Nakokita awa', 'Noki'])),
], [C1, C2, C3, C4])

C7 = boss('ln-k5c7-',
          m(None, 'The travel test. You want the bus to wait. What do you shout?', "L'épreuve du voyage. Tu veux que le bus attende. Que cries-tu ?", 'Zela ngai!',
            ['Zela ngai!', 'Nakokita awa!', 'Mobembo malamu!', 'Malembe!'], talk=talk('ugo', 'Bisi ezali kokende!', False)),
          m(None, 'Kiese: "Oyebi nzela!" What does he say?', 'Kiese : « Oyebi nzela ! » Que dit-il ?', 'You know the way!',
            ['You know the way!', 'You are lost!', 'Pay the fare!', 'Go home!'], ['Tu connais le chemin !', 'Tu es perdu !', 'Paie le trajet !', 'Rentre !'],
            talk=talk('ugo', 'Oyebi nzela!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('ln-k5c-1', 'Bisi, wewa: getting around', 'Bisi, wewa : se déplacer', C1),
      ('ln-k5c-2', 'Penepene, mosika: near and far', 'Penepene, mosika : près et loin', C2),
      ('ln-k5c-3', 'Nakokita awa! On the bus', 'Nakokita awa ! Dans le bus', C3),
      ('ln-k5c-4', 'Mobembo malamu, ozongi? Leaving and arriving', 'Mobembo malamu, ozongi ? Partir et arriver', C4),
      ('ln-k5c-5', 'Revision: the travel chest', 'Révision : le coffre du voyage', C5),
      ('ln-k5c-6', 'A trip to the Zando', 'Un voyage au Zando', C6),
      ('ln-k5c-7', 'The travel test', "L'épreuve du voyage", C7)]

if __name__ == '__main__':
    lk.write(START, END, 5, {1: S1, 2: S2, 3: S3})
