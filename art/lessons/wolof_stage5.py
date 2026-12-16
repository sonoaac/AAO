"""Wolof stage 5, Marse Sàndaga (the big market in Dakar): 3 sections x 7 lessons (12/15, notes/wolof-plan.md).
Mirrors chichewa_stage5.py slot for slot (= IGBO stage 5):
  1 At the market (malaan / simis / dàll at the cloth stall, the days altine .. dibéer, bargaining with yombal + yokkal,
    the body)
  2 Health (Dama feebar, where it hurts on your own character, lopitaal + doktoor + garab, Yàlla na nga wér)
  3 Getting around (kaar rapid, bis, taksi, oto; jege / sore, Taxawal fii!, njëgu yoon, Dem ak jàmm / Ñibbisi nga?)
Scenes: cloth stall, body (the learner's avatar), crossroads, shop (paying). Run AFTER wolof_stage4.py:
  python art/lessons/wolof_stage5.py      (every line needs native review)
Body commands use the plain command (laalal sa bopp): it fits anyone. Pay steps count in plain francs (10 F pieces)."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('lk', HERE / 'wolof_kit.py')
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
spec4 = importlib.util.spec_from_file_location('l4', HERE / 'wolof_stage4.py')
l4 = importlib.util.module_from_spec(spec4); spec4.loader.exec_module(l4)
m, ty, talk, road, act, WHO = lk.m, lk.ty, lk.talk, lk.road, lk.act, lk.WHO
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
cloth, pay, shop = l4.cloth, l4.pay, l4.shop
START, END = '  // >>> stage-5 (art/lessons/wolof_stage5.py)', '  // <<< stage-5'

# labels must match BODY_PARTS in src/features/lessons/BodyScene.tsx (same as chichewa_stage5.py)
BP = {'head': ('Head', 'Tête'), 'eye': ('Eyes', 'Yeux'), 'nose': ('Nose', 'Nez'), 'mouth': ('Mouth', 'Bouche'), 'ear': ('Ear', 'Oreille'),
      'hand': ('Hand', 'Main'), 'belly': ('Belly', 'Ventre'), 'leg': ('Leg and foot', 'Jambe et pied')}


def body(i, line, goal, npc, ex, exf):
    others = [k for k in BP if k != goal][:3]
    keys = sorted([goal] + others, key=list(BP).index)
    return m(i, f'Do what {WHO[npc]} says: "{line}"', f'Fais ce que dit {WHO[npc]} : « {line} »', BP[goal][0],
             [BP[k][0] for k in keys], [BP[k][1] for k in keys], BP[goal][1], ex, exf,
             act={'scene': 'body', 'line': line, 'npc': npc})


# ══ Section 1: at the market (Igbo: cloth stall, market days, bargaining, the body, revision, a day at Nkwọ, test) ══
A = 'wo-k5a1-'
A1 = topic(A, [
    ('Marse Sàndaga', 'Sandaga market', 'Le marché Sandaga', '"Marse Sàndaga" = the big old market in the middle of Dakar: cloth, shoes, radios, everything.',
     "« Marse Sàndaga » = le grand vieux marché au cœur de Dakar : tissus, chaussures, radios, tout."),
    ('Sol', 'To wear, to put on', 'Porter, mettre', '"Sol" = put on clothes: "sol yére yu rafet" = wear nice clothes.', "« Sol » = mettre des habits : « sol yére yu rafet » = porter de beaux habits."),
    ('Jëndal', 'Buy', 'Achète', None, None),
    ('Jëndkat', 'Customer, buyer', 'Client', '"Jëndkat" = customer (the one who buys); "jaaykat" = seller.', "« Jëndkat » = client (celui qui achète) ; « jaaykat » = vendeur."),
    ('Mbuus', 'Bag', 'Sac', None, None),
    ('Bitig', 'Shop', 'Boutique', None, None),
], [
    (1, cloth(None, 'Su la neexee, may ma malaan bi.', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], 'The wax-print malaan is the queen of cloths at Sàndaga.', "Le malaan en wax est la reine des tissus à Sàndaga.")),
    (4, cloth(None, 'Bëgg naa simis bii.', 'uwe', 'elder', ['akwa', 'okpu', 'shoes'], '"Simis bii" = this shirt.', "« Simis bii » = cette chemise.")),
    (7, cloth(None, 'May ma mbuus bi.', 'bag', 'ugo', ['akwa', 'uwe', 'ichafu'], '"Mbuus" = bag.', "« Mbuus » = sac.")),
    (10, cloth(None, 'Musóor bu rafet bi, su la neexee.', 'ichafu', 'woman', ['okpu', 'shoes', 'bag'], '"Bu rafet" = pretty: the pretty head-tie.', "« Bu rafet » = joli : le joli foulard.")),
    (13, m(None, 'A seller calls you "Jëndkat!" What does it mean?', "Une vendeuse t'appelle « Jëndkat ! » Que veut-il dire ?", 'Customer',
           ['Customer', 'Thief', 'Teacher', 'Stranger'], ['Client', 'Voleur', 'Enseignant', 'Étranger'],
           talk=talk('woman', 'Jëndkat, kaay!', True, 'Salaam aleekum!'))),
    (16, cloth(None, 'Jëlal xaalis bi, jëndkat.', 'money', 'woman', ['akwa', 'uwe', 'shoes'], 'Take the money.', "Prends l'argent.")),
    (19, cloth(None, 'Bëgg naa dàll yii.', 'shoes', 'ugo', ['akwa', 'okpu', 'bag'], 'The shoes ("yii" = these).', "Les chaussures (« yii » = celles-ci).")),
])

A = 'wo-k5a2-'
A2 = topic(A, [
    ('Altine', 'Monday', 'Lundi', '"Altine" = Monday. Most Wolof day names come from Arabic.', "« Altine » = lundi. La plupart des noms de jours wolof viennent de l'arabe."),
    ('Talaata', 'Tuesday', 'Mardi', None, None),
    ('Àllarba', 'Wednesday', 'Mercredi', None, None),
    ('Alxames', 'Thursday', 'Jeudi', None, None),
    ('Àjjuma', 'Friday', 'Vendredi', '"Àjjuma" = Friday: the day of the big midday prayer at the mosque.', "« Àjjuma » = vendredi : le jour de la grande prière de midi à la mosquée."),
    ('Gaawu', 'Saturday', 'Samedi', None, None),
    ('Dibéer', 'Sunday', 'Dimanche', None, None),
], [
    (1, m(None, 'Àjjuma is the day of the big midday prayer at the mosque. Which day is it?', 'Àjjuma est le jour de la grande prière de midi à la mosquée. Quel jour est-ce ?', 'Friday',
          ['Friday', 'Sunday', 'Monday', 'Wednesday'], ['Vendredi', 'Dimanche', 'Lundi', 'Mercredi'],
          ex='Altine, talaata, àllarba, alxames, àjjuma, gaawu, dibéer: Monday to Sunday.', exf="Altine, talaata, àllarba, alxames, àjjuma, gaawu, dibéer : de lundi à dimanche.")),
    (5, m(None, 'Tey altine la. Ëllëg ...?', "Tey altine la. Ëllëg ... ?", 'Talaata',
          ['Talaata', 'Dibéer', 'Àjjuma', 'Gaawu'], ex='Today Monday, tomorrow Tuesday.', exf="Aujourd'hui lundi, demain mardi.")),
    (9, m(None, 'School is closed and families rest on Sunday. Which day?', "L'école est fermée et les familles se reposent le dimanche. Quel jour ?", 'Dibéer', ['Dibéer', 'Gaawu', 'Altine', 'Alxames'])),
    (13, m(None, 'Wednesday comes after Tuesday. Which day?', 'Mercredi vient après mardi. Lequel ?', 'Àllarba', ['Àllarba', 'Talaata', 'Gaawu', 'Dibéer'])),
    (17, ty(None, 'Type "Saturday" in Wolof.', 'Écris « samedi » en wolof.', 'Gaawu')),
])

A = 'wo-k5a3-'
A3 = topic(A, [
    ('Yombal ko', 'Lower the price', 'Baisse le prix', '"Yombal ko" = make it cheaper: you will hear it all day at Sàndaga.', "« Yombal ko » = rends-le moins cher : on l'entend toute la journée à Sàndaga."),
    ('Yokkal tuuti', 'Add a little more', 'Ajoute un peu', '"Yokk" = add, increase: a good customer asks for a little extra.', "« Yokk » = ajouter : un bon client demande un petit plus."),
    ('Déal na', 'It is a deal', "C'est d'accord", None, None),
    ('Mënuma', 'I cannot', 'Je ne peux pas', None, None),
    ('Bari na', 'It is too much', "C'est trop", None, None),
    ('Fey', 'To pay', 'Payer', None, None),
], [
    (1, m(None, 'The malaan is 30 francs. You think it is too much. What do you say?', 'Le malaan coûte 30 francs. Tu trouves ça trop. Que dis-tu ?', 'Bari na, yombal ko',
          ['Bari na, yombal ko', 'May ma weccit bi', 'Rafet na', 'Jërëjëf'])),
    (5, m(None, 'The seller: "Mënuma ko yombal." What does she mean?', 'La vendeuse : « Mënuma ko yombal. » Que veut-elle dire ?', 'I cannot lower it',
          ['I cannot lower it', 'I will lower it', 'It is free', 'Come tomorrow'], ['Je ne peux pas baisser', 'Je vais baisser', "C'est gratuit", 'Reviens demain'],
          talk=talk('woman', 'Mënuma ko yombal.', False))),
    (9, pay(None, 'Déal na, feyal fanweer.', 30, 'woman', 'Deal: thirty francs.', "Marché conclu : trente francs.")),
    (13, m(None, 'You buy a lot. You smile and ask for a little extra. What do you say?', 'Tu achètes beaucoup. Tu souris et demandes un petit plus. Que dis-tu ?', 'Yokkal tuuti',
           ['Yokkal tuuti', 'Yombal ko', 'Mënuma', 'Jeex na'])),
    (17, pay(None, 'Lépp, juróom fukk.', 50, 'elder', 'Fifty francs in all.', "Cinquante francs en tout.")),
])

A = 'wo-k5a4-'
A4 = topic(A, [
    ('Bopp', 'Head', 'Tête', None, None),
    ('Bët', 'Eye, eyes', 'Œil, yeux', None, None),
    ('Bakkan', 'Nose', 'Nez', None, None),
    ('Gémmiñ', 'Mouth', 'Bouche', None, None),
    ('Nopp', 'Ear', 'Oreille', None, None),
    ('Loxo', 'Hand, arm', 'Main, bras', None, None),
    ('Tànk', 'Leg, foot', 'Jambe, pied', None, None),
], [
    (2, body(None, 'Laalal sa bopp.', 'head', 'woman', '"Laalal" = touch; "sa bopp" = your head.', "« Laalal » = touche ; « sa bopp » = ta tête.")),
    (5, body(None, 'Laalal sa bët.', 'eye', 'ugo', '"Bët" = eye.', "« Bët » = œil.")),
    (8, body(None, 'Laalal sa bakkan.', 'nose', 'woman', '"Bakkan" = nose.', "« Bakkan » = nez.")),
    (11, body(None, 'Laalal sa gémmiñ.', 'mouth', 'elder', '"Gémmiñ" = mouth.', "« Gémmiñ » = bouche.")),
    (14, body(None, 'Laalal sa nopp.', 'ear', 'ugo', '"Nopp" = ear.', "« Nopp » = oreille.")),
    (17, body(None, 'Won ma sa loxo.', 'hand', 'woman', '"Won ma" = show me. Loxo = hand.', "« Won ma » = montre-moi. Loxo = main.")),
    (20, body(None, 'Laalal sa tànk.', 'leg', 'elder', '"Tànk" = leg and foot.', "« Tànk » = jambe et pied.")),
])

A5 = revision('wo-k5a5-', [A1, A2, A3, A4])

A6 = day('wo-k5a6-', [
    (1, m(None, 'Saturday morning: Awa says "Nanu dem Sàndaga!" What does she want?', 'Samedi matin : Awa dit « Nanu dem Sàndaga ! » Que veut-elle ?', 'To go to the big market',
          ['To go to the big market', 'To sleep', 'To cook', 'To go to school'], ['Aller au grand marché', 'Dormir', 'Cuisiner', "Aller à l'école"],
          ex='"Nanu dem" = let us go.', exf="« Nanu dem » = allons-y.", talk=talk('woman', 'Nanu dem Sàndaga!', True))),
    (4, cloth(None, 'Su la neexee, may ma malaan bi.', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], 'The malaan.', "Le malaan.")),
    (7, m(None, 'Too dear! What do you say?', 'Trop cher ! Que dis-tu ?', 'Bari na, yombal ko', ['Bari na, yombal ko', 'May ma weccit bi', 'Mënuma', 'Nanu dem'])),
    (10, pay(None, 'Déal na, ñeent fukk.', 40, 'woman', 'Forty francs.', "Quarante francs.")),
    (13, body(None, 'Nit ñi bari nañu! Won ma sa loxo.', 'hand', 'elder', "Big crowd: give Maam your hand so you don't get lost.", "Grande foule : donne la main à Maam pour ne pas te perdre.")),
    (16, cloth(None, 'Bëgg naa dàll yii.', 'shoes', 'ugo', ['akwa', 'okpu', 'bag'], 'New shoes for Moodu.', "Des chaussures pour Moodu.")),
], [A1, A2, A3, A4])

A7 = boss('wo-k5a7-',
          m(None, 'The market test. A seller asks 50 francs for a shirt worth 30. Best answer?', "L'épreuve du marché. Une vendeuse demande 50 francs pour une chemise qui en vaut 30. Meilleure réponse ?",
            'Seer na, yombal ko tuuti', ['Seer na, yombal ko tuuti', 'Déal na, may ma ko', 'Bëgguma simis', 'May ma weccit bi'], talk=talk('woman', 'Juróom fukk!', False)),
          m(None, 'The seller laughs: "Doomu marse nga!" What are you?', 'La vendeuse rit : « Doomu marse nga ! » Que es-tu ?', 'A child of the market',
            ['A child of the market', 'A stranger', 'A drummer', 'A teacher'], ['Un enfant du marché', 'Un étranger', 'Un tambourineur', 'Un enseignant'],
            ex='"Doomu marse" = child of the market: your title for this stage!', exf="« Doomu marse » = enfant du marché : ton titre !", talk=talk('woman', 'Doomu marse nga!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('wo-k5a-1', 'Marse Sàndaga: at the cloth stall', 'Marse Sàndaga : au stand de tissus', A1),
      ('wo-k5a-2', 'Altine to dibéer: the days', 'Altine à dibéer : les jours', A2),
      ('wo-k5a-3', 'Yombal ko! Bargaining', 'Yombal ko ! Marchander', A3),
      ('wo-k5a-4', 'Bopp, bët, loxo: the body', 'Bopp, bët, loxo : le corps', A4),
      ('wo-k5a-5', 'Revision: the market chest', 'Révision : le coffre du marché', A5),
      ('wo-k5a-6', 'A Saturday at Sàndaga', 'Un samedi à Sàndaga', A6),
      ('wo-k5a-7', 'The market test', "L'épreuve du marché", A7)]

# ══ Section 2: health (Igbo: ahụ adịghị m, where it hurts, clinic, get well) ══
A = 'wo-k5b1-'
B1 = topic(A, [
    ('Dama feebar', 'I am sick', 'Je suis malade', '"Feebar" = be sick, a fever: "dama feebar" = I am sick.', "« Feebar » = être malade, la fièvre : « dama feebar » = je suis malade."),
    ('Feebar', 'Illness, fever', 'Maladie, fièvre', None, None),
    ('Sibbiru', 'Malaria', 'Paludisme', '"Sibbiru" = malaria: it comes with the mosquitoes of the rainy season.', "« Sibbiru » = paludisme : il arrive avec les moustiques de l'hivernage."),
    ('Dama sonn', 'I am tired', 'Je suis fatigué', None, None),
    ('Yaram', 'Body', 'Corps', None, None),
    ('Wér naa', 'I am well', 'Je vais bien', '"Wér" = be healthy, well.', "« Wér » = être en bonne santé."),
], [
    (1, m(None, 'Moodu looks pale: "Dama feebar." What is wrong?', "Moodu est pâle : « Dama feebar. » Qu'est-ce qui ne va pas ?", 'He is sick',
          ['He is sick', 'He is hungry', 'He is happy', 'He is late'], ['Il est malade', 'Il a faim', 'Il est content', 'Il est en retard'],
          talk=talk('ugo', 'Dama feebar...', False))),
    (5, body(None, 'Laalal sa bopp. Ndax dafa tàng?', 'head', 'woman', 'Feel your head: is it hot? A hot body can mean a fever, maybe sibbiru (malaria).', "Touche ta tête : est-elle chaude ? Un corps chaud peut vouloir dire de la fièvre, peut-être le sibbiru (paludisme).")),
    (9, m(None, 'Awa asks "Na nga def?" You feel fine. What do you say?', 'Awa demande « Na nga def ? » Tu vas bien. Que dis-tu ?', 'Wér naa',
          ['Wér naa', 'Dama feebar', 'Dama sonn', 'Sibbiru'])),
    (13, m(None, '"Sibbiru" comes with the mosquitoes of the rainy season. What is it?', "« Sibbiru » arrive avec les moustiques de l'hivernage. Qu'est-ce que c'est ?", 'Malaria',
           ['Malaria', 'A food', 'A dance', 'A cloth'], ['Le paludisme', 'Un plat', 'Une danse', 'Un tissu'])),
    (17, ty(None, 'Say you are tired.', 'Dis que tu es fatigué.', 'Dama sonn')),
])

A = 'wo-k5b2-'
B2 = topic(A, [
    ('Sama bopp dafa metti', 'My head hurts', "J'ai mal à la tête", '"Metti" = hurt, be painful: "sama bopp dafa metti" = my head hurts.', "« Metti » = faire mal : « sama bopp dafa metti » = j'ai mal à la tête."),
    ('Sama biir dafa metti', 'My belly hurts', "J'ai mal au ventre", None, None),
    ('Biir', 'Belly', 'Ventre', None, None),
    ('Fan moo lay metti?', 'Where does it hurt?', 'Où as-tu mal ?', None, None),
    ('Metit', 'Pain', 'Douleur', None, None),
    ('Daanu naa', 'I fell down', 'Je suis tombé', None, None),
], [
    (2, body(None, 'Ndax sa bopp dafa metti? Laalal ko.', 'head', 'woman', 'Does your head hurt? Touch it.', "Tu as mal à la tête ? Touche-la.")),
    (5, body(None, 'Ndax sa biir dafa metti? Won ma ko.', 'belly', 'woman', '"Biir" = belly.', "« Biir » = ventre.")),
    (8, body(None, 'Daanu nga! Ndax sa tànk dafa metti? Won ma ko.', 'leg', 'ugo', 'Moodu fell: does your leg hurt?', "Moodu est tombé : ta jambe fait mal ?")),
    (11, body(None, 'Ndax sa nopp dafa metti? Laalal ko.', 'ear', 'elder', 'Earache?', "Mal à l'oreille ?")),
    (14, m(None, 'The doctor asks "Fan moo lay metti?" What does she want?', 'Le médecin demande « Fan moo lay metti ? » Que veut-elle ?', 'Where it hurts',
           ['Where it hurts', 'Your name', 'Your money', 'Your age'], ['Où tu as mal', 'Ton nom', 'Ton argent', 'Ton âge'])),
    (17, ty(None, 'Say your head hurts.', 'Dis que tu as mal à la tête.', 'Sama bopp dafa metti')),
])

A = 'wo-k5b3-'
B3 = topic(A, [
    ('Lopitaal', 'Hospital', 'Hôpital', None, None),
    ('Doktoor', 'Doctor', 'Médecin', None, None),
    ('Garab', 'Medicine', 'Médicament', '"Garab" = tree, and medicine: the first medicines were leaves and roots.', "« Garab » = arbre, et médicament : les premiers remèdes étaient des feuilles et des racines."),
    ('Naanal garab bi', 'Take the medicine', 'Prends le médicament', '"Naanal" = drink: medicine is "drunk" in Wolof.', "« Naanal » = bois : on « boit » un médicament en wolof."),
    ('Noppalul', 'Rest', 'Repose-toi', None, None),
    ('Feebarkat', 'Sick person, patient', 'Malade, patient', None, None),
], [
    (1, m(None, 'You have a high fever. Where do you go?', 'Tu as une forte fièvre. Où vas-tu ?', 'Lopitaal', ['Lopitaal', 'Marse', 'Lekkool', 'Waañ'])),
    (5, m(None, 'The doctor: "Naanal garab bii ñetti yoon ci bés bi." What must you do?', 'Le médecin : « Naanal garab bii ñetti yoon ci bés bi. » Que dois-tu faire ?', 'Take this medicine three times a day',
          ['Take this medicine three times a day', 'Eat three times a day', 'Come back in three days', 'Sleep for three days'],
          ['Prendre ce médicament trois fois par jour', 'Manger trois fois par jour', 'Revenir dans trois jours', 'Dormir trois jours'],
          ex='"Ñetti yoon" = three times; "ci bés bi" = in the day.', exf="« Ñetti yoon » = trois fois ; « ci bés bi » = dans la journée.")),
    (9, pay(None, 'Garab bi, ñaar fukk.', 20, 'elder', 'The medicine costs twenty francs.', "Le médicament coûte vingt francs.")),
    (13, m(None, 'The doctor says "Noppalul!" What should you do?', 'Le médecin dit « Noppalul ! » Que dois-tu faire ?', 'Rest', ['Rest', 'Run', 'Dance', 'Shop'],
           ['Te reposer', 'Courir', 'Danser', 'Faire des courses'])),
    (17, m(None, 'Who works at the lopitaal?', "Qui travaille au lopitaal ?", 'Doktoor', ['Doktoor', 'Jaaykat', 'Jàngalekat', 'Jëndkat'])),
])

A = 'wo-k5b4-'
B4 = topic(A, [
    ('Yàlla na nga wér', 'Get well soon', 'Bon rétablissement', '"Yàlla na nga wér" = may God make you well: said to someone who is sick.', "« Yàlla na nga wér » = que Dieu te guérisse : à quelqu'un de malade."),
    ('Doole', 'Strength', 'Force', None, None),
    ('Dafa metti', 'It hurts', 'Ça fait mal', None, None),
    ('Wér-gi-yaram', 'Health', 'Santé', '"Wér-gi-yaram" = the health of the body.', "« Wér-gi-yaram » = la santé du corps."),
    ('Wér naa léegi', 'I am better now', 'Je suis guéri', None, None),
    ('Kaay seeti ma', 'Come and see me', 'Viens me voir', '"Seeti" = visit someone.', "« Seeti » = rendre visite."),
], [
    (1, m(None, 'Moodu is sick. What do you wish him?', 'Moodu est malade. Que lui souhaites-tu ?', 'Yàlla na nga wér',
          ['Yàlla na nga wér', 'Jërëjëf lool', 'Def nga ko bu baax', 'Dem ak jàmm'], talk=talk('ugo', 'Dama feebar...', False, 'Jërëjëf!'))),
    (5, m(None, 'Three days later Moodu smiles: "Wér naa léegi!" How is he?', 'Trois jours plus tard Moodu sourit : « Wér naa léegi ! » Comment va-t-il ?', 'Better',
          ['Better', 'Worse', 'Hungry', 'Lost'], ['Mieux', 'Plus mal', 'Il a faim', 'Perdu'])),
    (9, m(None, 'What is "doole"?', "Qu'est-ce que « doole » ?", 'Strength', ['Strength', 'Medicine', 'Pain', 'Doctor'], ['Force', 'Médicament', 'Douleur', 'Médecin'])),
    (13, body(None, 'Won ma sa loxo, ma dimbali la.', 'hand', 'elder', '"Ma dimbali la" = so I can help you.', "« Ma dimbali la » = que je t'aide.")),
    (17, ty(None, 'Wish someone a quick recovery.', 'Souhaite un bon rétablissement.', 'Yàlla na nga wér')),
])

B5 = revision('wo-k5b5-', [B1, B2, B3, B4])

B6 = day('wo-k5b6-', [
    (1, m(None, 'Awa wakes up: "Dama feebar, sama bopp dafa metti." What is wrong?', "Awa se réveille : « Dama feebar, sama bopp dafa metti. » Qu'est-ce qui ne va pas ?", 'She is sick, her head hurts',
          ['She is sick, her head hurts', 'She is hungry', 'She is happy', 'She is late'], ['Elle est malade, elle a mal à la tête', 'Elle a faim', 'Elle est contente', 'Elle est en retard'])),
    (4, body(None, 'Laalal sa bopp.', 'head', 'woman', 'Yaay checks: feel your head.', "Yaay vérifie : touche ta tête.")),
    (7, m(None, 'Hot head! Where do you take Awa?', "Tête chaude ! Où emmènes-tu Awa ?", 'Lopitaal', ['Lopitaal', 'Marse', 'Lekkool', 'Waañ'])),
    (10, body(None, 'Fan moo lay metti? Won ma ko.', 'belly', 'elder', 'The doctor asks where it hurts: the belly.', "Le médecin demande où ça fait mal : le ventre.")),
    (13, pay(None, 'Garab bi, fanweer.', 30, 'elder', 'Pay for the medicine.', "Paie le médicament.")),
    (16, m(None, 'You leave. What do you say to Awa?', 'Tu pars. Que dis-tu à Awa ?', 'Yàlla na nga wér', ['Yàlla na nga wér', 'Jërëjëf lool', 'Yombal ko', 'Yokkal tuuti'])),
], [B1, B2, B3, B4])

B7 = boss('wo-k5b7-',
          m(None, 'The health test. Your belly hurts. Tell the doctor.', "L'épreuve de la santé. Tu as mal au ventre. Dis-le au médecin.", 'Sama biir dafa metti',
            ['Sama biir dafa metti', 'Sama bopp dafa metti', 'Wér naa', 'Dama sonn'], talk=talk('elder', 'Fan moo lay metti?', False)),
          m(None, 'The doctor: "Xam nga topptoo sa yaram!" What does he say?', 'Le médecin : « Xam nga topptoo sa yaram ! » Que dit-il ?', 'You take good care of yourself!',
            ['You take good care of yourself!', 'You are very sick!', 'Go to the market!', 'Buy a shirt!'],
            ['Tu prends bien soin de toi !', 'Tu es très malade !', 'Va au marché !', 'Achète une chemise !'],
            ex='"Topptoo" = take care of, "sa yaram" = your body.', exf="« Topptoo » = prendre soin de, « sa yaram » = ton corps.", talk=talk('elder', 'Xam nga topptoo sa yaram!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('wo-k5b-1', 'Dama feebar: I am sick', 'Dama feebar : je suis malade', B1),
      ('wo-k5b-2', 'Fan moo lay metti? Where it hurts', 'Fan moo lay metti ? Où tu as mal', B2),
      ('wo-k5b-3', 'Lopitaal: doctor and medicine', 'Lopitaal : médecin et médicament', B3),
      ('wo-k5b-4', 'Yàlla na nga wér: get well', 'Yàlla na nga wér : bon rétablissement', B4),
      ('wo-k5b-5', 'Revision: the health chest', 'Révision : le coffre de la santé', B5),
      ('wo-k5b-6', 'A day at the clinic', 'Une journée à la clinique', B6),
      ('wo-k5b-7', 'The health test', "L'épreuve de la santé", B7)]

# ══ Section 3: getting around (Igbo: ụgbọ ala / okada / keke, nso / anya, kwụsị / chere, njem ọma) ══
A = 'wo-k5c1-'
C1 = topic(A, [
    ('Kaar rapid', 'Car rapide minibus', 'Car rapide', '"Kaar rapid" = the blue-and-yellow painted minibuses of Dakar; the apprentice hangs off the back door and calls the stops.',
     "« Kaar rapid » = les minibus peints en bleu et jaune de Dakar ; l'apprenti, accroché à la porte arrière, crie les arrêts."),
    ('Oto', 'Car', 'Voiture', None, None),
    ('Bis', 'Bus', 'Bus', None, None),
    ('Taksi', 'Taxi', 'Taxi', None, None),
    ('Tali', 'Road, paved street', 'Route, rue goudronnée', None, None),
    ('Tukki', 'Journey, to travel', 'Voyage, voyager', None, None),
], [
    (1, m(None, 'A blue-and-yellow minibus passes; a boy hangs off the back calling the stops. What is it?', "Un minibus bleu et jaune passe ; un garçon accroché derrière crie les arrêts. Qu'est-ce que c'est ?", 'Kaar rapid',
          ['Kaar rapid', 'Taksi', 'Oto', 'Tali'])),
    (5, road(None, 'Garaasu kaar rapid bi ngi ci ndeyjoor.', 'right', '"Garaasu kaar rapid bi" = the car rapide stop, on the right.', "« Garaasu kaar rapid bi » = l'arrêt du car rapide, à droite.")),
    (9, m(None, 'You travel to a far town with big bags. Which one takes long trips?', 'Tu pars pour une ville lointaine avec de gros sacs. Lequel fait les longs trajets ?', 'Bis',
          ['Bis', 'Taksi', 'Tànk', 'Tali'])),
    (13, road(None, 'Toppal tali bi, jubal ba marse.', 'straight', '"Toppal tali bi" = follow the road: go straight to the market.', "« Toppal tali bi » = suis la route : tout droit jusqu'au marché.")),
    (17, m(None, '"Tukki" means ...?', '« Tukki » veut dire ... ?', 'Journey', ['Journey', 'Car', 'Road', 'Market'], ['Voyage', 'Voiture', 'Route', 'Marché'])),
])

A = 'wo-k5c2-'
C2 = topic(A, [
    ('Jege', 'Near', 'Près', None, None),
    ('Sore lool', 'Very far', 'Très loin', None, None),
    ('Ci tànk', 'On foot', 'À pied', '"Dem ci tànk" = go on foot.', "« Dem ci tànk » = aller à pied."),
    ('Dina yàgg', 'It will take long', 'Ça va prendre du temps', None, None),
    ('Gaawal', 'Hurry', 'Dépêche-toi', None, None),
    ('Ndànk ndànk', 'Slowly', 'Doucement', None, None),
], [
    (1, m(None, "Maam's house is two minutes away. Awa: \"Jege na, nanu dem ci tànk.\" What should you do?", "La maison de Maam est à deux minutes. Awa : « Jege na, nanu dem ci tànk. » Que dois-tu faire ?", 'Walk, it is near',
          ['Walk, it is near', 'Take a bus', 'Wait', 'Go home'], ["Marcher, c'est près", 'Prendre un bus', 'Attendre', 'Rentrer'])),
    (5, m(None, 'Saint-Louis is far from Dakar. Which fits?', 'Saint-Louis est loin de Dakar. Lequel convient ?', 'Sore lool', ['Sore lool', 'Jege', 'Ci tànk', 'Gaawal'])),
    (9, road(None, 'Jege na. Demal ci càmmooñ ci tànk.', 'left', 'Near: go left on foot.', "Près : à gauche, à pied.")),
    (13, m(None, 'The taxi goes too fast. What do you say?', 'Le taxi va trop vite. Que dis-tu ?', 'Ndànk ndànk!', ['Ndànk ndànk!', 'Gaawal!', 'Dina yàgg', 'Ci tànk'])),
    (17, road(None, 'Danga réer? Dellul.', 'back', 'Lost: turn back.', "Perdu : fais demi-tour.")),
])

A = 'wo-k5c3-'
C3 = topic(A, [
    ('Maa ngi wàcc fii', 'I am getting off here', 'Je descends ici', '"Wàcc" = get down, get off: "maa ngi wàcc fii" = I am getting off here.', "« Wàcc » = descendre : « maa ngi wàcc fii » = je descends ici."),
    ('Taxawal fii', 'Stop here', 'Arrête-toi ici', None, None),
    ('Xaar ma', 'Wait for me', 'Attends-moi', None, None),
    ('Njëgu yoon', 'Fare', 'Le prix du trajet', '"Njëgu yoon" = the price of the road: the fare.', "« Njëgu yoon » = le prix de la route : le prix du trajet."),
    ('Garaas', 'Stop, station', 'Arrêt, gare', None, None),
    ('Fii', 'Here', 'Ici', None, None),
], [
    (1, m(None, 'The car rapide reaches your stop. What do you say?', 'Le car rapide arrive à ton arrêt. Que dis-tu ?', 'Maa ngi wàcc fii!',
          ['Maa ngi wàcc fii!', 'Xaar ma!', 'Gaawal!', 'Ñibbisi nga?'])),
    (5, pay(None, 'Njëgu yoon wi, fukk.', 10, 'ugo', '"Njëgu yoon" = the fare: ten francs.', "« Njëgu yoon » = le prix du trajet : dix francs.")),
    (9, m(None, 'You are running to the car rapide. What do you shout?', 'Tu cours vers le car rapide. Que cries-tu ?', 'Xaar ma!', ['Xaar ma!', 'Maa ngi wàcc fii!', 'Taxawal fii!', 'Dina yàgg!'],
          talk=talk('ugo', 'Gaawal! Kaar rapid bi ngi dem!', False))),
    (13, m(None, 'The taxi must stop at the gate. What do you say?', "Le taxi doit s'arrêter au portail. Que dis-tu ?", 'Taxawal fii', ['Taxawal fii', 'Jubal', 'Xaar ma', 'Gaawal'])),
    (17, pay(None, 'Ñaar lanu, njëgu yoon wi ñaar fukk.', 20, 'ugo', '"Ñaar lanu" = we are two: twenty francs.', "« Ñaar lanu » = nous sommes deux : vingt francs.")),
])

A = 'wo-k5c4-'
C4 = topic(A, [
    ('Dem ak jàmm', 'Go in peace, safe journey', 'Va en paix, bon voyage', None, None),
    ('Dalal ak jàmm', 'Welcome back', 'Bon retour', None, None),
    ('Ñibbisi nga?', 'You are home?', 'Tu es rentré ?', '"Ñibbisi nga?" = you have come home? A warm welcome. Answer "Waaw, ñibbisi naa".', "« Ñibbisi nga ? » = tu es rentré ? Un bon accueil. Réponds « Waaw, ñibbisi naa »."),
    ('Ñibbisi naa', 'I am home, I have arrived', 'Je suis rentré', None, None),
    ('Dëkk', 'Town, city', 'Ville', None, None),
    ('Ndakaaru', 'Dakar', 'Dakar', '"Ndakaaru" = Dakar in Wolof.', "« Ndakaaru » = Dakar en wolof."),
], [
    (1, m(None, 'Moodu leaves for Thiès. What do you say?', 'Moodu part pour Thiès. Que dis-tu ?', 'Dem ak jàmm', ['Dem ak jàmm', 'Dalal ak jàmm', 'Ñibbisi naa', 'Taxawal fii'],
          talk=talk('ugo', 'Maa ngi dem Cees!', True, 'Jërëjëf!'))),
    (5, m(None, 'Moodu comes back. Yaay says "Ñibbisi nga?" What does he answer?', 'Moodu revient. Yaay dit « Ñibbisi nga ? » Que répond-il ?', 'Waaw, ñibbisi naa',
          ['Waaw, ñibbisi naa', 'Déedéet, maa ngi wàcc fii', 'Dem ak jàmm', 'Xaar ma'], talk=talk('woman', 'Ñibbisi nga?', True, 'Waaw, ñibbisi naa!'))),
    (9, m(None, 'Ndakaaru is a big ...?', 'Ndakaaru est une grande ... ?', 'Dëkk', ['Dëkk', 'Kër', 'Tali', 'Garaas'])),
    (13, road(None, 'Yoonu dëkk bi, demal ci ndeyjoor.', 'right', 'The road to town: right.', "La route de la ville : à droite.")),
    (17, ty(None, 'Wish someone a safe journey.', 'Souhaite bon voyage.', 'Dem ak jàmm')),
])

C5 = revision('wo-k5c5-', [C1, C2, C3, C4])

C6 = day('wo-k5c6-', [
    (1, m(None, 'You go to Sàndaga by car rapide. The apprentice shouts the stops. Which car rapide?', "Tu vas à Sàndaga en car rapide. L'apprenti crie les arrêts. Quel car rapide ?", 'The one shouting "Sàndaga!"',
          ['The one shouting "Sàndaga!"', 'The one shouting "Rufisque!"', 'Any minibus', 'No minibus'], ['Celui qui crie « Sàndaga ! »', 'Celui qui crie « Rufisque ! »', "N'importe lequel", 'Aucun'])),
    (4, pay(None, 'Njëgu yoon wi, fukk.', 10, 'ugo', 'The fare.', "Le prix du trajet.")),
    (7, m(None, 'Your stop! You say:', 'Ton arrêt ! Tu dis :', 'Maa ngi wàcc fii!', ['Maa ngi wàcc fii!', 'Xaar ma!', 'Dem ak jàmm!', 'Ñibbisi nga?'])),
    (10, road(None, 'Marse bi? Jubal!', 'straight', 'Straight to the market.', "Tout droit vers le marché.")),
    (13, road(None, 'Dellul kër, demal ci càmmooñ.', 'left', 'Home: left.', "La maison : à gauche.")),
    (16, m(None, 'Yaay at the door: "Ñibbisi nga?"', 'Yaay à la porte : « Ñibbisi nga ? »', 'Waaw, ñibbisi naa', ['Waaw, ñibbisi naa', 'Dem ak jàmm', 'Maa ngi wàcc fii', 'Gaawal'])),
], [C1, C2, C3, C4])

C7 = boss('wo-k5c7-',
          m(None, 'The travel test. You want the car rapide to wait. What do you shout?', "L'épreuve du voyage. Tu veux que le car rapide attende. Que cries-tu ?", 'Xaar ma!',
            ['Xaar ma!', 'Maa ngi wàcc fii!', 'Dem ak jàmm!', 'Ndànk ndànk!'], talk=talk('ugo', 'Kaar rapid bi ngi dem!', False)),
          m(None, 'Moodu: "Xam nga yoon wi!" What does he say?', 'Moodu : « Xam nga yoon wi ! » Que dit-il ?', 'You know the way!',
            ['You know the way!', 'You are lost!', 'Pay the fare!', 'Go home!'], ['Tu connais le chemin !', 'Tu es perdu !', 'Paie le trajet !', 'Rentre !'],
            talk=talk('ugo', 'Xam nga yoon wi!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('wo-k5c-1', 'Kaar rapid, bis: getting around', 'Kaar rapid, bis : se déplacer', C1),
      ('wo-k5c-2', 'Jege, sore: near and far', 'Jege, sore : près et loin', C2),
      ('wo-k5c-3', 'Taxawal fii! On the car rapide', 'Taxawal fii ! Dans le car rapide', C3),
      ('wo-k5c-4', 'Dem ak jàmm, ñibbisi nga? Leaving and arriving', 'Dem ak jàmm, ñibbisi nga ? Partir et arriver', C4),
      ('wo-k5c-5', 'Revision: the travel chest', 'Révision : le coffre du voyage', C5),
      ('wo-k5c-6', 'A trip to Sàndaga', 'Un voyage à Sàndaga', C6),
      ('wo-k5c-7', 'The travel test', "L'épreuve du voyage", C7)]

if __name__ == '__main__':
    lk.write(START, END, 5, {1: S1, 2: S2, 3: S3})
