"""Shona stage 5, Musika mukuru (the big market, like Mbare Musika): 3 sections x 7 lessons (12/14, notes/shona-plan.md).
Mirrors IGBO stage 5 lesson for lesson:
  1 At the market (zambia / hembe / shangu at the cloth stall, the days Muvhuro .. Svondo, bargaining with deredza +
    mbasera, the body)
  2 Health (Ndiri kurwara, where it hurts on your own character, chipatara + chiremba + mushonga, Pora zvakanaka)
  3 Getting around (kombi, bhazi, motokari, rori; pedyo / kure, Ndichaburuka pano, mari yekombi, Rwendo rwakanaka / Wadzoka?)
Scenes: cloth stall, body (the learner's avatar), crossroads, shop (paying). Run AFTER shona_stage4.py:
  python art/lessons/shona_stage5.py      (every line needs native review)
Body commands use "wako / yako / rwako" (your): Shona "you" has no boy / girl forms."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('lk', HERE / 'shona_kit.py')
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
spec4 = importlib.util.spec_from_file_location('l4', HERE / 'shona_stage4.py')
l4 = importlib.util.module_from_spec(spec4); spec4.loader.exec_module(l4)
m, ty, talk, road, act, WHO = lk.m, lk.ty, lk.talk, lk.road, lk.act, lk.WHO
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
cloth, pay, shop = l4.cloth, l4.pay, l4.shop
START, END = '  // >>> stage-5 (art/lessons/shona_stage5.py)', '  // <<< stage-5'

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
A = 'sn-k5a1-'
A1 = topic(A, [
    ('Musika mukuru', 'The big market', 'Le grand marché', '"Musika mukuru" = the big market. Mbare Musika in Harare is the biggest market in Zimbabwe.',
     "« Musika mukuru » = le grand marché. Mbare Musika à Harare est le plus grand marché du Zimbabwe."),
    ('Zvipfeko', 'Clothes', 'Vêtements', None, None),
    ('Kupfeka', 'To wear, to dress', "S'habiller, porter", '"Kupfeka zvakanaka" = to dress well.', "« Kupfeka zvakanaka » = bien s'habiller."),
    ('Tenga', 'Buy', 'Achète', None, None),
    ('Mutengi', 'Customer', 'Client', '"Mutengi" = customer (the one who buys); "mutengesi" = seller.', "« Mutengi » = client (celui qui achète) ; « mutengesi » = vendeur."),
    ('Homwe', 'Pocket, small bag', 'Poche, petit sac', None, None),
], [
    (1, cloth(None, 'Ndapota, ndipe zambia.', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], 'The zambia is the queen of cloths at the market.', "Le zambia est la reine des tissus au marché.")),
    (4, cloth(None, 'Ndinoda hembe iyi.', 'uwe', 'elder', ['akwa', 'okpu', 'shoes'], '"Hembe iyi" = this shirt.', "« Hembe iyi » = cette chemise.")),
    (7, cloth(None, 'Ndipe bhegi.', 'bag', 'ugo', ['akwa', 'uwe', 'ichafu'], '"Bhegi" = bag.', "« Bhegi » = sac.")),
    (10, cloth(None, 'Dhuku rakanaka, ndapota.', 'ichafu', 'woman', ['okpu', 'shoes', 'bag'], '"Rakanaka" = pretty: the pretty head-tie.', "« Rakanaka » = joli : le joli foulard.")),
    (13, m(None, 'A seller calls you "Mutengi!" What does it mean?', "Une vendeuse t'appelle « Mutengi ! » Que veut-il dire ?", 'Customer',
           ['Customer', 'Thief', 'Teacher', 'Stranger'], ['Client', 'Voleur', 'Enseignant', 'Étranger'],
           talk=talk('woman', 'Mutengi, huya!', True, 'Mhoro!'))),
    (16, cloth(None, 'Tora mari, mutengi.', 'money', 'woman', ['akwa', 'uwe', 'shoes'], 'Take the money.', "Prends l'argent.")),
    (19, cloth(None, 'Ndinoda shangu idzi.', 'shoes', 'ugo', ['akwa', 'okpu', 'bag'], 'The shoes ("idzi" = these).', "Les chaussures (« idzi » = celles-ci).")),
])

A = 'sn-k5a2-'
A2 = topic(A, [
    ('Muvhuro', 'Monday', 'Lundi', '"Muvhuro" = Monday: the day the week opens.', "« Muvhuro » = lundi : le jour où la semaine s'ouvre."),
    ('Chipiri', 'Tuesday', 'Mardi', '"Chipiri" = the second (day).', "« Chipiri » = le deuxième (jour)."),
    ('Chitatu', 'Wednesday', 'Mercredi', None, None),
    ('China', 'Thursday', 'Jeudi', None, None),
    ('Chishanu', 'Friday', 'Vendredi', None, None),
    ('Mugovera', 'Saturday', 'Samedi', None, None),
    ('Svondo', 'Sunday, week', 'Dimanche, semaine', '"Svondo" = Sunday, the day of church; it also means a week.', "« Svondo » = dimanche, le jour de l'église ; il veut aussi dire une semaine."),
], [
    (1, m(None, 'Shona days after Monday are counted: Chipiri = the second. Which day is Chipiri?', 'En shona les jours après lundi se comptent : Chipiri = le deuxième. Quel jour est Chipiri ?', 'Tuesday',
          ['Tuesday', 'Sunday', 'Friday', 'Wednesday'], ['Mardi', 'Dimanche', 'Vendredi', 'Mercredi'],
          ex='Chipiri 2, Chitatu 3, China 4, Chishanu 5: like the numbers piri, tatu, ina, shanu.', exf="Chipiri 2, Chitatu 3, China 4, Chishanu 5 : comme les nombres piri, tatu, ina, shanu.")),
    (5, m(None, 'Nhasi iMuvhuro. Mangwana i ...?', "Nhasi iMuvhuro. Mangwana i ... ?", 'Chipiri',
          ['Chipiri', 'Svondo', 'Chishanu', 'Mugovera'], ex='Today Monday, tomorrow Tuesday.', exf="Aujourd'hui lundi, demain mardi.")),
    (9, m(None, 'The family goes to church on Sunday. Which day?', "La famille va à l'église le dimanche. Quel jour ?", 'Svondo', ['Svondo', 'Mugovera', 'Muvhuro', 'China'])),
    (13, m(None, 'Friday is day five. Which day?', 'Vendredi est le jour cinq. Lequel ?', 'Chishanu', ['Chishanu', 'Chitatu', 'Mugovera', 'Svondo'])),
    (17, ty(None, 'Type "Saturday" in Shona.', 'Écris « samedi » en shona.', 'Mugovera')),
])

A = 'sn-k5a3-'
A3 = topic(A, [
    ('Deredza', 'Lower it', 'Baisse', None, None),
    ('Mbasera', 'A little extra', 'Un petit plus', '"Mbasera" = the little extra a seller adds for a good customer.', "« Mbasera » = le petit plus qu'un vendeur ajoute pour un bon client."),
    ('Ndabvuma', 'I agree, deal', "D'accord, marché conclu", None, None),
    ('Handigoni', 'I cannot', 'Je ne peux pas', None, None),
    ('Zvakawandisa', 'It is too much', "C'est trop", None, None),
    ('Kubhadhara', 'To pay', 'Payer', None, None),
], [
    (1, m(None, 'The zambia is 30 dollars. You think it is too much. What do you say?', 'Le pagne coûte 30 dollars. Tu trouves ça trop. Que dis-tu ?', 'Zvakawandisa, deredza',
          ['Zvakawandisa, deredza', 'Ndipe chenji', 'Yakanaka', 'Tatenda'])),
    (5, m(None, 'The seller: "Handigoni kuderedza." What does she mean?', 'La vendeuse : « Handigoni kuderedza. » Que veut-elle dire ?', 'I cannot lower it',
          ['I cannot lower it', 'I will lower it', 'It is free', 'Come tomorrow'], ['Je ne peux pas baisser', 'Je vais baisser', "C'est gratuit", 'Reviens demain'],
          talk=talk('woman', 'Handigoni kuderedza.', False))),
    (9, pay(None, 'Ndabvuma, bhadhara madhora makumi matatu.', 30, 'woman', 'Deal: thirty dollars.', "Marché conclu : trente dollars.")),
    (13, m(None, 'You buy a lot. You smile and ask for a little extra. What do you say?', 'Tu achètes beaucoup. Tu souris et demandes un petit plus. Que dis-tu ?', 'Ndipe mbasera',
           ['Ndipe mbasera', 'Deredza', 'Handigoni', 'Zvapera'])),
    (17, pay(None, 'Zvese madhora makumi mashanu.', 50, 'elder', 'Fifty dollars in all.', "Cinquante dollars en tout.")),
])

A = 'sn-k5a4-'
A4 = topic(A, [
    ('Musoro', 'Head', 'Tête', None, None),
    ('Maziso', 'Eyes', 'Yeux', '"Ziso" = an eye, "maziso" = eyes.', "« Ziso » = un œil, « maziso » = des yeux."),
    ('Mhino', 'Nose', 'Nez', None, None),
    ('Muromo', 'Mouth', 'Bouche', None, None),
    ('Nzeve', 'Ear', 'Oreille', None, None),
    ('Ruoko', 'Hand, arm', 'Main, bras', None, None),
    ('Gumbo', 'Leg, foot', 'Jambe, pied', None, None),
], [
    (2, body(None, 'Bata musoro wako.', 'head', 'woman', '"Bata" = hold, touch; "musoro wako" = your head.', "« Bata » = tiens, touche ; « musoro wako » = ta tête.")),
    (5, body(None, 'Bata maziso ako.', 'eye', 'ugo', '"Maziso" = eyes.', "« Maziso » = yeux.")),
    (8, body(None, 'Bata mhino yako.', 'nose', 'woman', '"Mhino" = nose.', "« Mhino » = nez.")),
    (11, body(None, 'Bata muromo wako.', 'mouth', 'elder', '"Muromo" = mouth.', "« Muromo » = bouche.")),
    (14, body(None, 'Bata nzeve yako.', 'ear', 'ugo', '"Nzeve" = ear.', "« Nzeve » = oreille.")),
    (17, body(None, 'Ndiratidze ruoko rwako.', 'hand', 'woman', '"Ndiratidze" = show me. Ruoko = hand.', "« Ndiratidze » = montre-moi. Ruoko = main.")),
    (20, body(None, 'Bata gumbo rako.', 'leg', 'elder', '"Gumbo" = leg and foot.', "« Gumbo » = jambe et pied.")),
])

A5 = revision('sn-k5a5-', [A1, A2, A3, A4])

A6 = day('sn-k5a6-', [
    (1, m(None, 'Saturday morning: Rufaro says "Ngatiende kumusika mukuru!" What does she want?', 'Samedi matin : Rufaro dit « Ngatiende kumusika mukuru ! » Que veut-elle ?', 'To go to the big market',
          ['To go to the big market', 'To sleep', 'To cook', 'To go to school'], ['Aller au grand marché', 'Dormir', 'Cuisiner', "Aller à l'école"],
          ex='"Ngatiende" = let us go.', exf="« Ngatiende » = allons-y.", talk=talk('woman', 'Ngatiende kumusika mukuru!', True))),
    (4, cloth(None, 'Ndapota, ndipe zambia.', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], 'The zambia.', "Le pagne.")),
    (7, m(None, 'Too dear! What do you say?', 'Trop cher ! Que dis-tu ?', 'Zvakawandisa, deredza', ['Zvakawandisa, deredza', 'Ndipe chenji', 'Handigoni', 'Ngatiende'])),
    (10, pay(None, 'Ndabvuma, madhora makumi mana.', 40, 'woman', 'Forty dollars.', "Quarante dollars.")),
    (13, body(None, 'Vanhu vakawanda! Ndiratidze ruoko rwako.', 'hand', 'elder', "Big crowd: give Sekuru your hand so you don't get lost.", "Grande foule : donne la main à Sekuru pour ne pas te perdre.")),
    (16, cloth(None, 'Ndinoda shangu idzi.', 'shoes', 'ugo', ['akwa', 'okpu', 'bag'], 'New shoes for Tinashe.', "Des chaussures pour Tinashe.")),
], [A1, A2, A3, A4])

A7 = boss('sn-k5a7-',
          m(None, 'The market test. A seller asks 50 dollars for a shirt worth 30. Best answer?', "L'épreuve du marché. Une vendeuse demande 50 dollars pour une chemise qui en vaut 30. Meilleure réponse ?",
            'Zvinodhura, deredza zvishoma', ['Zvinodhura, deredza zvishoma', 'Ndabvuma, ndipe', 'Handidi hembe', 'Ndipe chenji'], talk=talk('woman', 'Madhora makumi mashanu!', False)),
          m(None, 'The seller laughs: "Uri mwana wemusika!" What are you?', 'La vendeuse rit : « Uri mwana wemusika ! » Que es-tu ?', 'A child of the market',
            ['A child of the market', 'A stranger', 'A drummer', 'A teacher'], ['Un enfant du marché', 'Un étranger', 'Un tambourineur', 'Un enseignant'],
            ex='"Mwana wemusika" = child of the market: your title for this stage!', exf="« Mwana wemusika » = enfant du marché : ton titre !", talk=talk('woman', 'Uri mwana wemusika!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('sn-k5a-1', 'Musika mukuru: at the cloth stall', 'Musika mukuru : au stand de tissus', A1),
      ('sn-k5a-2', 'Muvhuro to Svondo: the days', 'Muvhuro à Svondo : les jours', A2),
      ('sn-k5a-3', 'Deredza! Bargaining', 'Deredza ! Marchander', A3),
      ('sn-k5a-4', 'Musoro, maziso, ruoko: the body', 'Musoro, maziso, ruoko : le corps', A4),
      ('sn-k5a-5', 'Revision: the market chest', 'Révision : le coffre du marché', A5),
      ('sn-k5a-6', 'A Saturday at the big market', 'Un samedi au grand marché', A6),
      ('sn-k5a-7', 'The market test', "L'épreuve du marché", A7)]

# ══ Section 2: health (Igbo: ahụ adịghị m, where it hurts, clinic, get well) ══
A = 'sn-k5b1-'
B1 = topic(A, [
    ('Ndiri kurwara', 'I am sick', 'Je suis malade', '"Kurwara" = to be sick: "ndiri kurwara" = I am sick.', "« Kurwara » = être malade : « ndiri kurwara » = je suis malade."),
    ('Chirwere', 'Sickness', 'Maladie', None, None),
    ('Fivha', 'Fever', 'Fièvre', '"Fivha" = fever (often malaria in the rainy season).', "« Fivha » = fièvre (souvent le paludisme à la saison des pluies)."),
    ('Ndaneta', 'I am tired', 'Je suis fatigué', None, None),
    ('Muviri', 'Body', 'Corps', None, None),
    ('Ndakasimba', 'I am well, strong', 'Je vais bien, je suis fort', None, None),
], [
    (1, m(None, 'Tinashe looks pale: "Ndiri kurwara." What is wrong?', "Tinashe est pâle : « Ndiri kurwara. » Qu'est-ce qui ne va pas ?", 'He is sick',
          ['He is sick', 'He is hungry', 'He is happy', 'He is late'], ['Il est malade', 'Il a faim', 'Il est content', 'Il est en retard'],
          talk=talk('ugo', 'Ndiri kurwara...', False))),
    (5, body(None, 'Bata musoro wako. Unopisa here?', 'head', 'woman', 'Feel your head: is it hot? A hot body can mean fivha (fever).', "Touche ta tête : est-elle chaude ? Un corps chaud peut vouloir dire la fièvre.")),
    (9, m(None, 'Rufaro asks "Wakadii?" You feel fine and strong. What do you say?', 'Rufaro demande « Wakadii ? » Tu vas bien. Que dis-tu ?', 'Ndakasimba',
          ['Ndakasimba', 'Ndiri kurwara', 'Ndaneta', 'Chirwere'])),
    (13, m(None, '"Fivha" is common in the rainy season. What is it?', "« Fivha » est courant à la saison des pluies. Qu'est-ce que c'est ?", 'Fever',
           ['Fever', 'A food', 'A dance', 'A cloth'], ['La fièvre', 'Un plat', 'Une danse', 'Un tissu'])),
    (17, ty(None, 'Say you are tired.', 'Dis que tu es fatigué.', 'Ndaneta')),
])

A = 'sn-k5b2-'
B2 = topic(A, [
    ('Musoro unorwadza', 'My head hurts', "J'ai mal à la tête", '"... unorwadza" = ... hurts: "musoro unorwadza" = the head hurts.', "« ... unorwadza » = ... fait mal : « musoro unorwadza » = la tête fait mal."),
    ('Dumbu rinorwadza', 'My belly hurts', "J'ai mal au ventre", None, None),
    ('Dumbu', 'Belly', 'Ventre', None, None),
    ('Kunorwadza kupi?', 'Where does it hurt?', 'Où as-tu mal ?', None, None),
    ('Marwadzo', 'Pain', 'Douleur', None, None),
    ('Ndawa', 'I fell down', 'Je suis tombé', None, None),
], [
    (2, body(None, 'Musoro unorwadza here? Ubate.', 'head', 'woman', 'Does your head hurt? Touch it.', "Tu as mal à la tête ? Touche-la.")),
    (5, body(None, 'Dumbu rinorwadza here? Ndiratidze.', 'belly', 'woman', '"Dumbu" = belly.', "« Dumbu » = ventre.")),
    (8, body(None, 'Wawa! Gumbo rinorwadza here? Ndiratidze.', 'leg', 'ugo', 'Tinashe fell: does your leg hurt?', "Tinashe est tombé : ta jambe fait mal ?")),
    (11, body(None, 'Nzeve inorwadza here? Ibate.', 'ear', 'elder', 'Earache?', "Mal à l'oreille ?")),
    (14, m(None, 'The doctor asks "Kunorwadza kupi?" What does she want?', 'Le médecin demande « Kunorwadza kupi ? » Que veut-elle ?', 'Where it hurts',
           ['Where it hurts', 'Your name', 'Your money', 'Your age'], ['Où tu as mal', 'Ton nom', 'Ton argent', 'Ton âge'])),
    (17, ty(None, 'Say your head hurts.', 'Dis que tu as mal à la tête.', 'Musoro unorwadza')),
])

A = 'sn-k5b3-'
B3 = topic(A, [
    ('Chipatara', 'Hospital, clinic', 'Hôpital, clinique', None, None),
    ('Chiremba', 'Doctor', 'Médecin', None, None),
    ('Mushonga', 'Medicine', 'Médicament', None, None),
    ('Inwa mushonga', 'Take the medicine', 'Prends le médicament', '"Inwa" = drink: medicine is "drunk" in Shona.', "« Inwa » = bois : on « boit » un médicament en shona."),
    ('Zorora', 'Rest', 'Repose-toi', None, None),
    ('Murwere', 'Sick person, patient', 'Malade, patient', None, None),
], [
    (1, m(None, 'You have a high fever. Where do you go?', 'Tu as une forte fièvre. Où vas-tu ?', 'Chipatara', ['Chipatara', 'Musika', 'Chikoro', 'Imba yekubikira'])),
    (5, m(None, 'The doctor: "Inwa mushonga uyu katatu pazuva." What must you do?', 'Le médecin : « Inwa mushonga uyu katatu pazuva. » Que dois-tu faire ?', 'Take this medicine three times a day',
          ['Take this medicine three times a day', 'Eat three times a day', 'Come back in three days', 'Sleep for three days'],
          ['Prendre ce médicament trois fois par jour', 'Manger trois fois par jour', 'Revenir dans trois jours', 'Dormir trois jours'],
          ex='"Katatu" = three times; "pazuva" = a day.', exf="« Katatu » = trois fois ; « pazuva » = par jour.")),
    (9, pay(None, 'Mushonga madhora makumi maviri.', 20, 'elder', 'The medicine costs twenty dollars.', "Le médicament coûte vingt dollars.")),
    (13, m(None, 'The doctor says "Zorora!" What should you do?', 'Le médecin dit « Zorora ! » Que dois-tu faire ?', 'Rest', ['Rest', 'Run', 'Dance', 'Shop'],
           ['Te reposer', 'Courir', 'Danser', 'Faire des courses'])),
    (17, m(None, 'Who works at the chipatara?', 'Qui travaille au chipatara ?', 'Chiremba', ['Chiremba', 'Mutengesi', 'Mudzidzisi', 'Mutengi'])),
])

A = 'sn-k5b4-'
B4 = topic(A, [
    ('Pora zvakanaka', 'Get well soon', 'Bon rétablissement', '"Pora zvakanaka" = heal well: said to someone who is sick.', "« Pora zvakanaka » = guéris bien : à quelqu'un de malade."),
    ('Simba', 'Strength', 'Force', None, None),
    ('Zvinorwadza', 'It hurts', 'Ça fait mal', None, None),
    ('Utano', 'Health', 'Santé', None, None),
    ('Ndava nani', 'I feel better now', 'Je vais mieux maintenant', None, None),
    ('Huya undione', 'Come and see me', 'Viens me voir', None, None),
], [
    (1, m(None, 'Tinashe is sick. What do you wish him?', 'Tinashe est malade. Que lui souhaites-tu ?', 'Pora zvakanaka',
          ['Pora zvakanaka', 'Makorokoto', 'Waita zvakanaka', 'Famba zvakanaka'], talk=talk('ugo', 'Ndiri kurwara...', False, 'Tatenda!'))),
    (5, m(None, 'Three days later Tinashe smiles: "Ndava nani!" How is he?', 'Trois jours plus tard Tinashe sourit : « Ndava nani ! » Comment va-t-il ?', 'Better',
          ['Better', 'Worse', 'Hungry', 'Lost'], ['Mieux', 'Plus mal', 'Il a faim', 'Perdu'])),
    (9, m(None, 'What is "simba"?', "Qu'est-ce que « simba » ?", 'Strength', ['Strength', 'Medicine', 'Pain', 'Doctor'], ['Force', 'Médicament', 'Douleur', 'Médecin'])),
    (13, body(None, 'Ndiratidze ruoko rwako, ndichakubatsira.', 'hand', 'elder', '"Ndichakubatsira" = I will help you.', "« Ndichakubatsira » = je vais t'aider.")),
    (17, ty(None, 'Wish someone a quick recovery.', 'Souhaite un bon rétablissement.', 'Pora zvakanaka')),
])

B5 = revision('sn-k5b5-', [B1, B2, B3, B4])

B6 = day('sn-k5b6-', [
    (1, m(None, 'Rufaro wakes up: "Ndiri kurwara, musoro unorwadza." What is wrong?', "Rufaro se réveille : « Ndiri kurwara, musoro unorwadza. » Qu'est-ce qui ne va pas ?", 'She is sick, her head hurts',
          ['She is sick, her head hurts', 'She is hungry', 'She is happy', 'She is late'], ['Elle est malade, elle a mal à la tête', 'Elle a faim', 'Elle est contente', 'Elle est en retard'])),
    (4, body(None, 'Bata musoro wako.', 'head', 'woman', 'Amai checks: feel your head.', "Amai vérifie : touche ta tête.")),
    (7, m(None, 'Hot head! Where do you take Rufaro?', 'Tête chaude ! Où emmènes-tu Rufaro ?', 'Chipatara', ['Chipatara', 'Musika', 'Chikoro', 'Imba yekubikira'])),
    (10, body(None, 'Kunorwadza kupi? Ndiratidze.', 'belly', 'elder', 'The doctor asks where it hurts: the belly.', "Le médecin demande où ça fait mal : le ventre.")),
    (13, pay(None, 'Mushonga madhora makumi matatu.', 30, 'elder', 'Pay for the medicine.', "Paie le médicament.")),
    (16, m(None, 'You leave. What do you say to Rufaro?', 'Tu pars. Que dis-tu à Rufaro ?', 'Pora zvakanaka', ['Pora zvakanaka', 'Makorokoto', 'Deredza', 'Ndipe mbasera'])),
], [B1, B2, B3, B4])

B7 = boss('sn-k5b7-',
          m(None, 'The health test. Your belly hurts. Tell the doctor.', "L'épreuve de la santé. Tu as mal au ventre. Dis-le au médecin.", 'Dumbu rinorwadza',
            ['Dumbu rinorwadza', 'Musoro unorwadza', 'Ndakasimba', 'Ndaneta'], talk=talk('elder', 'Kunorwadza kupi?', False)),
          m(None, 'The doctor: "Unozvichengeta zvakanaka!" What does he say?', 'Le médecin : « Unozvichengeta zvakanaka ! » Que dit-il ?', 'You take good care of yourself!',
            ['You take good care of yourself!', 'You are very sick!', 'Go to the market!', 'Buy a shirt!'],
            ['Tu prends bien soin de toi !', 'Tu es très malade !', 'Va au marché !', 'Achète une chemise !'], talk=talk('elder', 'Unozvichengeta zvakanaka!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('sn-k5b-1', 'Ndiri kurwara: I am sick', 'Ndiri kurwara : je suis malade', B1),
      ('sn-k5b-2', 'Kunorwadza kupi? Where it hurts', 'Kunorwadza kupi ? Où tu as mal', B2),
      ('sn-k5b-3', 'Chipatara: doctor and medicine', 'Chipatara : médecin et médicament', B3),
      ('sn-k5b-4', 'Pora zvakanaka: get well', 'Pora zvakanaka : bon rétablissement', B4),
      ('sn-k5b-5', 'Revision: the health chest', 'Révision : le coffre de la santé', B5),
      ('sn-k5b-6', 'A day at the clinic', 'Une journée à la clinique', B6),
      ('sn-k5b-7', 'The health test', "L'épreuve de la santé", B7)]

# ══ Section 3: getting around (Igbo: ụgbọ ala / okada / keke, nso / anya, kwụsị / chere, njem ọma) ══
A = 'sn-k5c1-'
C1 = topic(A, [
    ('Kombi', 'Minibus taxi', 'Minibus', '"Kombi" = the minibus taxi: a conductor (hwindi) shouts where it goes.', "« Kombi » = le minibus : un receveur (hwindi) crie la destination."),
    ('Motokari', 'Car', 'Voiture', None, None),
    ('Bhazi', 'Bus', 'Bus', '"Bhazi" = the big bus between towns.', "« Bhazi » = le grand bus entre les villes."),
    ('Rori', 'Truck', 'Camion', None, None),
    ('Mugwagwa', 'Road', 'Route', None, None),
    ('Rwendo', 'Journey, trip', 'Voyage', None, None),
], [
    (1, m(None, 'A conductor shouts "Masvingo! Masvingo!" from a minibus. What is the minibus called?', 'Un receveur crie « Masvingo ! Masvingo ! » depuis un minibus. Comment ça se dit ?', 'Kombi',
          ['Kombi', 'Rori', 'Motokari', 'Mugwagwa'])),
    (5, road(None, 'Chiteshi chekombi chiri kurudyi.', 'right', '"Chiteshi chekombi" = the minibus stop, on the right.', "« Chiteshi chekombi » = l'arrêt du minibus, à droite.")),
    (9, m(None, 'You travel to a far town with big bags. Which is the long-distance one?', 'Tu pars pour une ville lointaine avec de gros sacs. Lequel fait les longs trajets ?', 'Bhazi',
          ['Bhazi', 'Rori', 'Gumbo', 'Mugwagwa'])),
    (13, road(None, 'Tevera mugwagwa, enda wakananga kumusika.', 'straight', '"Tevera mugwagwa" = follow the road: go straight to the market.', "« Tevera mugwagwa » = suis la route : tout droit vers le marché.")),
    (17, m(None, '"Rwendo" means ...?', '« Rwendo » veut dire ... ?', 'Journey', ['Journey', 'Car', 'Road', 'Market'], ['Voyage', 'Voiture', 'Route', 'Marché'])),
])

A = 'sn-k5c2-'
C2 = topic(A, [
    ('Pedyo', 'Near', 'Près', None, None),
    ('Kure kwazvo', 'Very far', 'Très loin', None, None),
    ('Netsoka', 'On foot', 'À pied', '"Netsoka" = with the foot: on foot.', "« Netsoka » = avec le pied : à pied."),
    ('Zvichatora nguva', 'It will take long', 'Ça va prendre du temps', None, None),
    ('Chimbidza', 'Hurry, quickly', 'Dépêche-toi, vite', None, None),
    ('Zvishoma nezvishoma', 'Slowly', 'Doucement', None, None),
], [
    (1, m(None, "Sekuru's house is two minutes away. Rufaro: \"Iri pedyo, famba netsoka.\" What should you do?", 'La maison de Sekuru est à deux minutes. Rufaro : « Iri pedyo, famba netsoka. » Que dois-tu faire ?', 'Walk, it is near',
          ['Walk, it is near', 'Take a bus', 'Wait', 'Go home'], ["Marcher, c'est près", 'Prendre un bus', 'Attendre', 'Rentrer'])),
    (5, m(None, 'Harare is far from the village. Which fits?', 'Harare est loin du village. Lequel convient ?', 'Kure kwazvo', ['Kure kwazvo', 'Pedyo', 'Netsoka', 'Chimbidza'])),
    (9, road(None, 'Iri pedyo. Enda kuruboshwe netsoka.', 'left', 'Near: go left on foot.', "Près : à gauche, à pied.")),
    (13, m(None, 'The kombi goes too fast. What do you say?', 'Le kombi va trop vite. Que dis-tu ?', 'Zvishoma nezvishoma!', ['Zvishoma nezvishoma!', 'Chimbidza!', 'Zvichatora nguva', 'Netsoka'])),
    (17, road(None, 'Warasika? Dzoka.', 'back', 'Lost: turn back.', "Perdu : fais demi-tour.")),
])

A = 'sn-k5c3-'
C3 = topic(A, [
    ('Ndichaburuka pano', 'I will get off here', 'Je descends ici', '"Kuburuka" = to get down: "ndichaburuka pano" = I will get off here.', "« Kuburuka » = descendre : « ndichaburuka pano » = je descends ici."),
    ('Mira pano', 'Stop here', 'Arrête-toi ici', None, None),
    ('Ndimirire', 'Wait for me', 'Attends-moi', None, None),
    ('Mari yekombi', 'Fare', 'Le prix du trajet', '"Mari yekombi" = kombi money: the fare.', "« Mari yekombi » = l'argent du kombi : le prix du trajet."),
    ('Chiteshi', 'Stop, station', 'Arrêt, gare', None, None),
    ('Pano', 'Here', 'Ici', None, None),
], [
    (1, m(None, 'The kombi reaches your stop. What do you say?', 'Le kombi arrive à ton arrêt. Que dis-tu ?', 'Ndichaburuka pano!',
          ['Ndichaburuka pano!', 'Ndimirire!', 'Chimbidza!', 'Mauya!'])),
    (5, pay(None, 'Mari yekombi madhora gumi.', 10, 'ugo', '"Mari yekombi" = the fare: ten dollars.', "« Mari yekombi » = le prix du trajet : dix dollars.")),
    (9, m(None, 'You are running to the kombi. What do you shout?', 'Tu cours vers le kombi. Que cries-tu ?', 'Ndimirire!', ['Ndimirire!', 'Ndichaburuka pano!', 'Mira pano!', 'Zvichatora nguva!'],
          talk=talk('ugo', 'Chimbidza! Kombi iri kuenda!', False))),
    (13, m(None, 'The car must stop at the gate. What do you say?', "La voiture doit s'arrêter au portail. Que dis-tu ?", 'Mira pano', ['Mira pano', 'Enda wakananga', 'Ndimirire', 'Chimbidza'])),
    (17, pay(None, 'Tiri vaviri, mari yekombi madhora makumi maviri.', 20, 'ugo', '"Tiri vaviri" = we are two: twenty dollars.', "« Tiri vaviri » = nous sommes deux : vingt dollars.")),
])

A = 'sn-k5c4-'
C4 = topic(A, [
    ('Rwendo rwakanaka', 'Safe journey', 'Bon voyage', None, None),
    ('Mauya zvakanaka', 'Welcome back', 'Bon retour', None, None),
    ('Wadzoka?', 'You are back?', 'Tu es rentré ?', '"Wadzoka?" = you are back? A warm welcome home. Answer "Hongu, ndadzoka".', "« Wadzoka ? » = tu es rentré ? Un bon accueil. Réponds « Hongu, ndadzoka »."),
    ('Ndadzoka', 'I am back', 'Je suis rentré', None, None),
    ('Guta', 'Town, city', 'Ville', None, None),
    ('Kumusha', 'Home village', 'Le village natal', '"Kumusha" = home in the village, where the family comes from.', "« Kumusha » = le chez-soi au village, d'où vient la famille."),
], [
    (1, m(None, 'Tinashe leaves for Harare. What do you say?', 'Tinashe part pour Harare. Que dis-tu ?', 'Rwendo rwakanaka', ['Rwendo rwakanaka', 'Mauya zvakanaka', 'Ndadzoka', 'Mira pano'],
          talk=talk('ugo', 'Ndiri kuenda kuHarare!', True, 'Tatenda!'))),
    (5, m(None, 'Tinashe comes back. Amai says "Wadzoka?" What does he answer?', 'Tinashe revient. Amai dit « Wadzoka ? » Que répond-il ?', 'Hongu, ndadzoka',
          ['Hongu, ndadzoka', 'Kwete, ndichaburuka pano', 'Rwendo rwakanaka', 'Ndimirire'], talk=talk('woman', 'Wadzoka?', True, 'Hongu, ndadzoka!'))),
    (9, m(None, 'Harare is a big ...?', 'Harare est une grande ... ?', 'Guta', ['Guta', 'Kumusha', 'Mugwagwa', 'Chiteshi'])),
    (13, road(None, 'Mugwagwa wekumusha, enda kurudyi.', 'right', 'The village road: right.', "La route du village : à droite.")),
    (17, ty(None, 'Wish someone a safe journey.', 'Souhaite bon voyage.', 'Rwendo rwakanaka')),
])

C5 = revision('sn-k5c5-', [C1, C2, C3, C4])

C6 = day('sn-k5c6-', [
    (1, m(None, 'You go to the big market by kombi. The conductor shouts. Which kombi?', 'Tu vas au grand marché en kombi. Le receveur crie. Quel kombi ?', 'The one shouting "Musika!"',
          ['The one shouting "Musika!"', 'The one shouting "Bulawayo!"', 'Any kombi', 'No kombi'], ['Celui qui crie « Musika ! »', 'Celui qui crie « Bulawayo ! »', "N'importe lequel", 'Aucun'])),
    (4, pay(None, 'Mari yekombi madhora gumi.', 10, 'ugo', 'The fare.', "Le prix du trajet.")),
    (7, m(None, 'Your stop! You say:', 'Ton arrêt ! Tu dis :', 'Ndichaburuka pano!', ['Ndichaburuka pano!', 'Ndimirire!', 'Rwendo rwakanaka!', 'Mauya!'])),
    (10, road(None, 'Musika, enda wakananga!', 'straight', 'Straight to the market.', "Tout droit vers le marché.")),
    (13, road(None, 'Dzokera kumba, enda kuruboshwe.', 'left', 'Home: left.', "La maison : à gauche.")),
    (16, m(None, 'Amai at the door: "Wadzoka?"', 'Amai à la porte : « Wadzoka ? »', 'Hongu, ndadzoka', ['Hongu, ndadzoka', 'Rwendo rwakanaka', 'Ndichaburuka pano', 'Chimbidza'])),
], [C1, C2, C3, C4])

C7 = boss('sn-k5c7-',
          m(None, 'The travel test. You want the kombi to wait. What do you shout?', "L'épreuve du voyage. Tu veux que le kombi attende. Que cries-tu ?", 'Ndimirire!',
            ['Ndimirire!', 'Ndichaburuka pano!', 'Rwendo rwakanaka!', 'Zvishoma nezvishoma!'], talk=talk('ugo', 'Kombi iri kuenda!', False)),
          m(None, 'Tinashe: "Unoziva nzira!" What does he say?', 'Tinashe : « Unoziva nzira ! » Que dit-il ?', 'You know the way!',
            ['You know the way!', 'You are lost!', 'Pay the fare!', 'Go home!'], ['Tu connais le chemin !', 'Tu es perdu !', 'Paie le trajet !', 'Rentre !'],
            talk=talk('ugo', 'Unoziva nzira!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('sn-k5c-1', 'Kombi, bhazi: getting around', 'Kombi, bhazi : se déplacer', C1),
      ('sn-k5c-2', 'Pedyo, kure: near and far', 'Pedyo, kure : près et loin', C2),
      ('sn-k5c-3', 'Ndichaburuka pano! On the kombi', 'Ndichaburuka pano ! Dans le kombi', C3),
      ('sn-k5c-4', 'Rwendo rwakanaka, wadzoka? Leaving and arriving', 'Rwendo rwakanaka, wadzoka ? Partir et arriver', C4),
      ('sn-k5c-5', 'Revision: the travel chest', 'Révision : le coffre du voyage', C5),
      ('sn-k5c-6', 'A trip to the big market', 'Un voyage au grand marché', C6),
      ('sn-k5c-7', 'The travel test', "L'épreuve du voyage", C7)]

if __name__ == '__main__':
    lk.write(START, END, 5, {1: S1, 2: S2, 3: S3})
