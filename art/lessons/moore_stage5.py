"""Mooré stage 5, Raag-kãsenga (the big market, like Rood Woko in Ouagadougou): 3 sections x 7 lessons (12/17, notes/moore-plan.md).
Mirrors IGBO / SOMALI stage 5 slot for slot:
  1 At the market (peende / fu-yergo / neoda at the cloth stall, the days tẽne .. hato, bargaining, the body)
  2 Health (M bẽedame, where it hurts on your own character, logtor yiri + logtore + tɩɩm, get well)
  3 Getting around (kaare, wotoro, montɛɛre, kut-weefo; pẽ / zãrga, Yaas ka!, Yaas n gũ-ma!, Kẽng ne laafɩ / Ne y waoongo)
Scenes: cloth stall, body (the learner's avatar), crossroads, shop (paying in 50-franc coins, see moore_stage4.py).
Body commands use "Wilg …" (show …) + the part: the plain command fits anyone. Run AFTER moore_stage4.py:
  python art/lessons/moore_stage5.py      (sources: notes/moore-dictionary-check.md; native review)"""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('lk', HERE / 'moore_kit.py')
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
spec4 = importlib.util.spec_from_file_location('l4', HERE / 'moore_stage4.py')
l4 = importlib.util.module_from_spec(spec4); spec4.loader.exec_module(l4)
m, ty, talk, road, WHO = lk.m, lk.ty, lk.talk, lk.road, lk.WHO
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
cloth, pay, shop = l4.cloth, l4.pay, l4.shop
START, END = '  // >>> stage-5 (art/lessons/moore_stage5.py)', '  // <<< stage-5'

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
A = 'mo-k5a1-'
A1 = topic(A, [
    ('Raaga', 'Market', 'Marché', '"Raaga" = market; "raag-kãsenga" = the big market, like Rood Woko in Ouagadougou.', "« Raaga » = marché ; « raag-kãsenga » = le grand marché, comme Rood Woko à Ouagadougou."),
    ('Raadenga', 'Regular customer', 'Client fidèle', '"Raadenga" = the customer who always comes back to the same seller.', "« Raadenga » = le client qui revient toujours chez le même vendeur."),
    ('Kobre', 'Boubou, long robe', 'Boubou', None, None),
    ('Fidi', 'Wear nice clothes', 'Porter de beaux habits', 'The dictionary: "Pagã fida a meng ne fu-paale" = the woman wears new clothes.', "Le dictionnaire : « Pagã fida a meng ne fu-paale » = la femme porte des habits neufs."),
    ('Woto', 'This, like this', 'Ceci, comme ça', None, None),
    ('Raag-kãsenga', 'The big market', 'Le grand marché', None, None),
], [
    (1, cloth(None, 'Kõ-m peendã.', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], 'Woven Faso Dan Fani cloth hangs all along the stalls of the big market.',
              "Les pagnes tissés Faso Dan Fani pendent tout le long des étals du grand marché.")),
    (4, cloth(None, 'Mam data fu-yergã.', 'uwe', 'elder', ['akwa', 'okpu', 'shoes'], '"Fu-yergo" = shirt.', "« Fu-yergo » = chemise.")),
    (7, cloth(None, 'Kõ-m korgã.', 'bag', 'ugo', ['akwa', 'uwe', 'ichafu'], '"Korgã" = the bag.', "« Korgã » = le sac.")),
    (10, cloth(None, 'Boabgã sẽn yaa neerã, m biiga.', 'ichafu', 'woman', ['okpu', 'shoes', 'bag'], '"Sẽn yaa neerã" = the one that is beautiful: the pretty headscarf.', "« Sẽn yaa neerã » = celui qui est beau : le joli foulard.")),
    (13, m(None, 'A seller calls you "M raadenga!" What does it mean?', "Une vendeuse t'appelle « M raadenga ! » Que veut-elle dire ?", 'My regular customer',
           ['My regular customer', 'Thief', 'Teacher', 'Stranger'], ['Mon client fidèle', 'Voleur', 'Enseignant', 'Étranger'],
           talk=talk('woman', 'M raadenga, wa ka!', True, 'Ne y yibeoogo!'))),
    (16, cloth(None, 'Rɩk ligdã, m raadenga.', 'money', 'woman', ['akwa', 'uwe', 'shoes'], 'Take the money.', "Prends l'argent.")),
    (19, cloth(None, 'Mam data neodã.', 'shoes', 'ugo', ['akwa', 'okpu', 'bag'], 'The shoes ("neoda" = shoes).', "Les chaussures (« neoda » = chaussures).")),
])

A = 'mo-k5a2-'
A2 = topic(A, [
    ('Tẽne', 'Monday', 'Lundi', None, None),
    ('Talaato', 'Tuesday', 'Mardi', None, None),
    ('Arba', 'Wednesday', 'Mercredi', None, None),
    ('Lamusa', 'Thursday', 'Jeudi', None, None),
    ('Arzũma', 'Friday', 'Vendredi', '"Arzũma" = Friday: the day of the big midday prayer at the mosque.', "« Arzũma » = vendredi : le jour de la grande prière de midi à la mosquée."),
    ('Sibri', 'Saturday', 'Samedi', None, None),
    ('Hato', 'Sunday', 'Dimanche', None, None),
], [
    (1, m(None, 'Arzũma is the day of the big midday prayer at the mosque. Which day is it?', 'Arzũma est le jour de la grande prière de midi à la mosquée. Quel jour est-ce ?', 'Friday',
          ['Friday', 'Sunday', 'Monday', 'Wednesday'], ['Vendredi', 'Dimanche', 'Lundi', 'Mercredi'],
          ex='Tẽne, talaato, arba, lamusa, arzũma, sibri, hato: Monday to Sunday.', exf="Tẽne, talaato, arba, lamusa, arzũma, sibri, hato : de lundi à dimanche.")),
    (5, m(None, 'Rũndã yaa tẽne. Beoogo …?', "Rũndã yaa tẽne. Beoogo … ?", 'Talaato',
          ['Talaato', 'Hato', 'Arzũma', 'Sibri'], ex='Today Monday, tomorrow Tuesday.', exf="Aujourd'hui lundi, demain mardi.")),
    (9, m(None, 'Many families go to church on this day, after Saturday. Which day?', "Beaucoup de familles vont à l'église ce jour-là, après samedi. Quel jour ?", 'Hato',
          ['Hato', 'Tẽne', 'Arba', 'Lamusa'], ex='In Burkina, Muslims, Christians and the old religion live side by side: arzũma at the mosque, hato at church.',
          exf="Au Burkina, musulmans, chrétiens et la religion des ancêtres vivent côte à côte : arzũma à la mosquée, hato à l'église.")),
    (13, m(None, 'Wednesday comes after Tuesday. Which day?', 'Mercredi vient après mardi. Lequel ?', 'Arba', ['Arba', 'Talaato', 'Sibri', 'Hato'])),
    (17, ty(None, 'Type "Thursday" in Mooré.', 'Écris « jeudi » en mooré.', 'Lamusa')),
])

A = 'mo-k5a3-'
A3 = topic(A, [
    ('Barse', 'Bargain', 'Marchander', '"Barse" = bargain a price down: you will hear it all day in the big market.', "« Barse » = marchander : on l'entend toute la journée au grand marché."),
    ('Boog ligdã', 'Lower the price', 'Baisse le prix', None, None),
    ('Paas-m bilfu', 'Add a little for me', 'Ajoute-moi un peu', '"Paase" = add: a good customer asks for a little extra.', "« Paase » = ajouter : un bon client demande un petit plus."),
    ('M pa tõe ye', 'I cannot', 'Je ne peux pas', '"Tõe" = can; "pa … ye" = not.', "« Tõe » = pouvoir ; « pa … ye » = ne … pas."),
    ('A ka zug ye', 'It is expensive', "C'est cher", None, None),
    ('Ligdi', 'Money, price', 'Argent, prix', None, None),
], [
    (1, m(None, 'The cloth is 250 francs. You think it is too much. What do you say?', 'Le tissu coûte 250 francs. Tu trouves ça trop. Que dis-tu ?', 'A ka zug ye, boog ligdã',
          ['A ka zug ye, boog ligdã', 'Kõ-m ligd-bãoonego', 'Yaa neere', 'Barka'])),
    (5, m(None, 'The seller: "M pa tõe n boog ye." What does she mean?', 'La vendeuse : « M pa tõe n boog ye. » Que veut-elle dire ?', 'I cannot lower it',
          ['I cannot lower it', 'I will lower it', 'It is free', 'Come tomorrow'], ['Je ne peux pas baisser', 'Je vais baisser', "C'est gratuit", 'Reviens demain'],
          talk=talk('woman', 'M pa tõe n boog ye.', False))),
    (9, pay(None, 'Yaa sõama, pis-naase.', 200, 'woman', 'A deal: 200 francs.', "Marché conclu : 200 francs.")),
    (13, m(None, 'You buy a lot. You smile and ask for a little extra. What do you say?', 'Tu achètes beaucoup. Tu souris et demandes un petit plus. Que dis-tu ?', 'Paas-m bilfu',
           ['Paas-m bilfu', 'Boog ligdã', 'M pa tõe ye', 'A saa'])),
    (17, pay(None, 'Fãa, pis-nu.', 250, 'elder', '250 francs in all.', "250 francs en tout.")),
])

A = 'mo-k5a4-'
A4 = topic(A, [
    ('Zugu', 'Head', 'Tête', '"Zugu" = head, and also "on top": taablã zugu = on the table\'s head.', "« Zugu » = tête, et aussi « dessus » : taablã zugu = sur la table."),
    ('Nifu', 'Eye', 'Œil', '"Nifu" = eye; "nini" = eyes.', "« Nifu » = œil ; « nini » = yeux."),
    ('Yõore', 'Nose', 'Nez', None, None),
    ('Noore', 'Mouth', 'Bouche', None, None),
    ('Tʋbre', 'Ear', 'Oreille', None, None),
    ('Nugu', 'Hand', 'Main', None, None),
    ('Naoore', 'Leg, foot', 'Jambe, pied', None, None),
], [
    (2, body(None, 'Wilg f zugu.', 'head', 'woman', '"Wilg" = show; "f zugu" = your head.', "« Wilg » = montre ; « f zugu » = ta tête.")),
    (5, body(None, 'Wilg f nifu.', 'eye', 'ugo', '"Nifu" = eye.', "« Nifu » = œil.")),
    (8, body(None, 'Wilg f yõore.', 'nose', 'woman', '"Yõore" = nose (and life: "yõ-woko" = long life).', "« Yõore » = nez (et la vie : « yõ-woko » = longue vie).")),
    (11, body(None, 'Wilg f noore.', 'mouth', 'elder', '"Noore" = mouth.', "« Noore » = bouche.")),
    (14, body(None, 'Wilg f tʋbre.', 'ear', 'ugo', '"Tʋbre" = ear.', "« Tʋbre » = oreille.")),
    (17, body(None, 'Wilg-m f nugu.', 'hand', 'woman', '"Wilg-m" = show me. Nugu = hand.', "« Wilg-m » = montre-moi. Nugu = main.")),
    (20, body(None, 'Wilg f naoore.', 'leg', 'elder', '"Naoore" = leg and foot.', "« Naoore » = jambe et pied.")),
])

A5 = revision('mo-k5a5-', [A1, A2, A3, A4])

A6 = day('mo-k5a6-', [
    (1, m(None, 'Saturday morning: Rasmata says "Wa tɩ d kẽng raag-kãsenga!" What does she want?', 'Samedi matin : Rasmata dit « Wa tɩ d kẽng raag-kãsenga ! » Que veut-elle ?', 'To go to the big market',
          ['To go to the big market', 'To sleep', 'To cook', 'To go to school'], ['Aller au grand marché', 'Dormir', 'Cuisiner', "Aller à l'école"],
          ex='"Wa tɩ d kẽng" = come, let us go.', exf="« Wa tɩ d kẽng » = viens, allons-y.", talk=talk('woman', 'Wa tɩ d kẽng raag-kãsenga!', True))),
    (4, cloth(None, 'Kõ-m peendã.', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], 'The cloth.', "Le tissu.")),
    (7, m(None, 'Too dear! What do you say?', 'Trop cher ! Que dis-tu ?', 'A ka zug ye, boog ligdã', ['A ka zug ye, boog ligdã', 'Kõ-m ligd-bãoonego', 'M pa tõe ye', 'Wa tɩ d kẽng'])),
    (10, pay(None, 'Yaa sõama, pis-naase.', 200, 'woman', '200 francs.', "200 francs.")),
    (13, body(None, 'Nebã yaa wʋsgo! Wilg-m f nugu.', 'hand', 'elder', "Big crowd: give Yaaba your hand so you don't get lost.", "Grande foule : donne la main à Yaaba pour ne pas te perdre.")),
    (16, cloth(None, 'Mam data neodã.', 'shoes', 'ugo', ['akwa', 'okpu', 'bag'], 'New shoes for Noaga.', "Des chaussures pour Noaga.")),
], [A1, A2, A3, A4])

A7 = boss('mo-k5a7-',
          m(None, 'The market test. A seller asks 250 francs for a shirt worth 150. Best answer?', "L'épreuve du marché. Une vendeuse demande 250 francs pour une chemise qui en vaut 150. Meilleure réponse ?",
            'A ka zug ye, boog ligdã', ['A ka zug ye, boog ligdã', 'Yaa sõama, kõ-m', 'Ayo, barka', 'Kõ-m ligd-bãoonego'], talk=talk('woman', 'Pis-nu!', False)),
          m(None, 'The seller laughs: "Fo yaa raag biiga!" What are you?', 'La vendeuse rit : « Fo yaa raag biiga ! » Que es-tu ?', 'A child of the market',
            ['A child of the market', 'A stranger', 'A drummer', 'A teacher'], ['Un enfant du marché', 'Un étranger', 'Un tambourineur', 'Un enseignant'],
            ex='"Raag biiga" = child of the market (the dictionary: a market trader): your title for this stage!', exf="« Raag biiga » = enfant du marché (le dictionnaire : un commerçant du marché) : ton titre !",
            talk=talk('woman', 'Fo yaa raag biiga!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('mo-k5a-1', 'Raag-kãsenga: at the cloth stall', 'Raag-kãsenga : au stand de tissus', A1),
      ('mo-k5a-2', 'Tẽne to hato: the days', 'Tẽne à hato : les jours', A2),
      ('mo-k5a-3', 'Boog ligdã! Bargaining', 'Boog ligdã ! Marchander', A3),
      ('mo-k5a-4', 'Zugu, nifu, nugu: the body', 'Zugu, nifu, nugu : le corps', A4),
      ('mo-k5a-5', 'Revision: the market chest', 'Révision : le coffre du marché', A5),
      ('mo-k5a-6', 'A Saturday at the big market', 'Un samedi au grand marché', A6),
      ('mo-k5a-7', 'The market test', "L'épreuve du marché", A7)]

# ══ Section 2: health ══
A = 'mo-k5b1-'
B1 = topic(A, [
    ('M bẽedame', 'I am sick', 'Je suis malade', 'The dictionary: "A bẽedame" = he is sick.', "Le dictionnaire : « A bẽedame » = il est malade."),
    ('Tʋʋlem', 'Heat, fever, temperature', 'Chaleur, fièvre, température', None, None),
    ('Meoogo', 'Cold; malaria', 'Rhume ; paludisme', '"Meoogo" = a cold, and also malaria: it comes with the mosquitoes in the rainy season.', "« Meoogo » = rhume, et aussi paludisme : il arrive avec les moustiques à la saison des pluies."),
    ('M tadgame', 'I am tired', 'Je suis fatigué', '"Tadge" = be tired, worn out.', "« Tadge » = être fatigué, épuisé."),
    ('Yĩnga', 'Body', 'Corps', None, None),
    ('Laafɩ bala', 'I am well (peace only)', 'Je vais bien', None, None),
], [
    (1, m(None, 'Noaga looks pale: "M bẽedame." What is wrong?', "Noaga est pâle : « M bẽedame. » Qu'est-ce qui ne va pas ?", 'He is sick',
          ['He is sick', 'He is hungry', 'He is happy', 'He is late'], ['Il est malade', 'Il a faim', 'Il est content', 'Il est en retard'],
          talk=talk('ugo', 'M bẽedame…', False))),
    (5, body(None, 'Wilg f zugu. Tʋʋlem bee?', 'head', 'woman', 'Show your head: is there fever? A hot body (tʋʋlem) can mean meoogo, malaria.', "Montre ta tête : y a-t-il de la fièvre ? Un corps chaud (tʋʋlem) peut vouloir dire meoogo, le paludisme.")),
    (9, m(None, 'Rasmata asks "Laafɩ bee?" You feel fine. What do you say?', 'Rasmata demande « Laafɩ bee ? » Tu vas bien. Que dis-tu ?', 'Laafɩ bala',
          ['Laafɩ bala', 'M bẽedame', 'M tadgame', 'Meoogo'])),
    (13, m(None, '"Meoogo" comes with the mosquitoes in the rainy season. What is it here?', "« Meoogo » arrive avec les moustiques à la saison des pluies. Qu'est-ce que c'est ici ?", 'Malaria',
           ['Malaria', 'A food', 'A dance', 'A cloth'], ['Le paludisme', 'Un plat', 'Une danse', 'Un tissu'])),
    (17, ty(None, 'Say you are tired.', 'Dis que tu es fatigué.', 'M tadgame')),
])

A = 'mo-k5b2-'
B2 = topic(A, [
    ('M zugã zabdame', 'My head hurts', "J'ai mal à la tête", '"Zabde" = hurt, ache: the dictionary has "yĩns zabdame" = the body aches, he is ill.', "« Zabde » = faire mal : le dictionnaire a « yĩns zabdame » = le corps fait mal, il est malade."),
    ('M pʋgã zabdame', 'My belly hurts', "J'ai mal au ventre", None, None),
    ('Pʋga', 'Belly', 'Ventre', None, None),
    ('Bõe n zabda fo?', 'What hurts you?', "Qu'est-ce qui te fait mal ?", None, None),
    ('Toogo', 'Pain, hardship', 'Douleur, peine', None, None),
    ('M lʋɩɩme', 'I fell down', 'Je suis tombé', None, None),
], [
    (2, body(None, 'Fo zugã zabdame? Wilg-a.', 'head', 'woman', 'Does your head hurt? Show it.', "Tu as mal à la tête ? Montre-la.")),
    (5, body(None, 'Fo pʋgã zabdame? Wilg-m.', 'belly', 'woman', '"Pʋga" = belly.', "« Pʋga » = ventre.")),
    (8, body(None, 'Fo lʋɩɩme! Fo naoorã zabdame? Wilg-m.', 'leg', 'ugo', 'Noaga fell: does your leg hurt?', "Noaga est tombé : ta jambe fait mal ?")),
    (11, body(None, 'Fo tʋbrã zabdame? Wilg-a.', 'ear', 'elder', 'Earache?', "Mal à l'oreille ?")),
    (14, m(None, 'The doctor asks "Bõe n zabda fo?" What does she want?', 'Le médecin demande « Bõe n zabda fo ? » Que veut-elle ?', 'Where it hurts',
           ['Where it hurts', 'Your name', 'Your money', 'Your age'], ['Où tu as mal', 'Ton nom', 'Ton argent', 'Ton âge'])),
    (17, ty(None, 'Say your head hurts.', 'Dis que tu as mal à la tête.', 'M zugã zabdame')),
])

A = 'mo-k5b3-'
B3 = topic(A, [
    ('Logtor yiri', 'Hospital, clinic', 'Hôpital, dispensaire', None, None),
    ('Logtore', 'Doctor, nurse', 'Médecin, infirmier', '"Logtore" comes from French "le docteur".', "« Logtore » vient du français « le docteur »."),
    ('Tɩɩm', 'Medicine', 'Médicament', '"Tɩɩm" = medicine, and the leaves and roots of the traditional healer (tɩpa).', "« Tɩɩm » = médicament, et les feuilles et racines du guérisseur (tɩpa)."),
    ('Rɩk tɩɩmã', 'Take the medicine', 'Prends le médicament', None, None),
    ('Vʋʋse', 'Rest', 'Se reposer', None, None),
    ('Tɩpa', 'Healer, doctor', 'Guérisseur, médecin', None, None),
], [
    (1, m(None, 'You have a high fever. Where do you go?', 'Tu as une forte fièvre. Où vas-tu ?', 'Logtor yiri', ['Logtor yiri', 'Raaga', 'Lekolle', 'Sɛgl roogo'])),
    (5, m(None, 'The doctor: "Rɩk tɩɩmã naoor a tãabo daar fãa." What must you do?', 'Le médecin : « Rɩk tɩɩmã naoor a tãabo daar fãa. » Que dois-tu faire ?', 'Take the medicine three times a day',
          ['Take the medicine three times a day', 'Eat three times a day', 'Come back in three days', 'Sleep for three days'],
          ['Prendre le médicament trois fois par jour', 'Manger trois fois par jour', 'Revenir dans trois jours', 'Dormir trois jours'],
          ex='"Naoor a tãabo" = three times (the dictionary\'s own example); "daar fãa" = every day.', exf="« Naoor a tãabo » = trois fois (l'exemple du dictionnaire) ; « daar fãa » = chaque jour.")),
    (9, pay(None, 'Tɩɩmã, pisi.', 100, 'elder', 'The medicine costs 100 francs.', "Le médicament coûte 100 francs.")),
    (13, m(None, 'The doctor says "Vʋʋse!" What should you do?', 'Le médecin dit « Vʋʋse ! » Que dois-tu faire ?', 'Rest', ['Rest', 'Run', 'Dance', 'Shop'],
           ['Te reposer', 'Courir', 'Danser', 'Faire des courses'])),
    (17, m(None, 'Who works at the logtor yiri?', 'Qui travaille au logtor yiri ?', 'Logtore', ['Logtore', 'Lɛɛba', 'Karen-saamba', 'Raadenga'])),
])

A = 'mo-k5b4-'
B4 = topic(A, [
    ('Wẽnd na kõ-f laafɩ', 'May God give you health (get well)', 'Que Dieu te donne la santé', 'The dictionary has "Wẽnd na kõt laafɩ!" = may God give health: said to someone who is sick.', "Le dictionnaire a « Wẽnd na kõt laafɩ ! » = que Dieu donne la santé : on le dit à un malade."),
    ('Pãnga', 'Strength', 'Force', None, None),
    ('A zabdame', 'It hurts', 'Ça fait mal', None, None),
    ('Laafɩ', 'Health, peace', 'Santé, paix', None, None),
    ('Masã m yaa laafɩ', 'I am well now', 'Maintenant je vais bien', '"Masã" = now.', "« Masã » = maintenant."),
    ('Wa n ges-m', 'Come and see me', 'Viens me voir', None, None),
], [
    (1, m(None, 'Noaga is sick. What do you wish him?', 'Noaga est malade. Que lui souhaites-tu ?', 'Wẽnd na kõ-f laafɩ',
          ['Wẽnd na kõ-f laafɩ', 'Barka', 'Yaa sõama', 'Wẽnd na kõ-d nindaare'], talk=talk('ugo', 'M bẽedame…', False, 'Barka!'))),
    (5, m(None, 'Three days later Noaga smiles: "Masã m yaa laafɩ!" How is he?', 'Trois jours plus tard Noaga sourit : « Masã m yaa laafɩ ! » Comment va-t-il ?', 'Better',
          ['Better', 'Worse', 'Hungry', 'Lost'], ['Mieux', 'Plus mal', 'Il a faim', 'Perdu'])),
    (9, m(None, 'What is "pãnga"?', "Qu'est-ce que « pãnga » ?", 'Strength', ['Strength', 'Medicine', 'Pain', 'Doctor'], ['Force', 'Médicament', 'Douleur', 'Médecin'])),
    (13, body(None, 'Wilg-m f nugu, m na n sõng-f.', 'hand', 'elder', '"M na n sõng-f" = I will help you.', "« M na n sõng-f » = je vais t'aider.")),
    (17, ty(None, 'Wish someone health.', 'Souhaite la santé à quelqu\'un.', 'Wẽnd na kõ-f laafɩ')),
])

B5 = revision('mo-k5b5-', [B1, B2, B3, B4])

B6 = day('mo-k5b6-', [
    (1, m(None, 'Rasmata wakes up: "M bẽedame, m zugã zabdame." What is wrong?', "Rasmata se réveille : « M bẽedame, m zugã zabdame. » Qu'est-ce qui ne va pas ?", 'She is sick, her head hurts',
          ['She is sick, her head hurts', 'She is hungry', 'She is happy', 'She is late'], ['Elle est malade, elle a mal à la tête', 'Elle a faim', 'Elle est contente', 'Elle est en retard'])),
    (4, body(None, 'Wilg f zugu.', 'head', 'woman', 'Ma checks: show your head.', "Ma vérifie : montre ta tête.")),
    (7, m(None, 'Hot head! Where do you take Rasmata?', "Tête chaude ! Où emmènes-tu Rasmata ?", 'Logtor yiri', ['Logtor yiri', 'Raaga', 'Lekolle', 'Sɛgl roogo'])),
    (10, body(None, 'Bõe n zabda fo? Wilg-m.', 'belly', 'elder', 'The doctor asks what hurts: the belly.', "Le médecin demande ce qui fait mal : le ventre.")),
    (13, pay(None, 'Tɩɩmã, pis-tã.', 150, 'elder', 'Pay for the medicine.', "Paie le médicament.")),
    (16, m(None, 'You leave. What do you say to Rasmata?', 'Tu pars. Que dis-tu à Rasmata ?', 'Wẽnd na kõ-f laafɩ', ['Wẽnd na kõ-f laafɩ', 'Barka', 'Boog ligdã', 'Yaas ka'])),
], [B1, B2, B3, B4])

B7 = boss('mo-k5b7-',
          m(None, 'The health test. Your belly hurts. Tell the doctor.', "L'épreuve de la santé. Tu as mal au ventre. Dis-le au médecin.", 'M pʋgã zabdame',
            ['M pʋgã zabdame', 'M zugã zabdame', 'Laafɩ bala', 'M tadgame'], talk=talk('elder', 'Bõe n zabda fo?', False)),
          m(None, 'The doctor: "Fo gũusda f menga sõama!" What does he say?', 'Le médecin : « Fo gũusda f menga sõama ! » Que dit-il ?', 'You take good care of yourself!',
            ['You take good care of yourself!', 'You are very sick!', 'Go to the market!', 'Buy a shirt!'],
            ['Tu prends bien soin de toi !', 'Tu es très malade !', 'Va au marché !', 'Achète une chemise !'],
            ex='"Gũus f menga" = watch yourself (stage 2); "sõama" = well.', exf="« Gũus f menga » = fais attention à toi (étape 2) ; « sõama » = bien.", talk=talk('elder', 'Fo gũusda f menga sõama!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('mo-k5b-1', 'M bẽedame: I am sick', 'M bẽedame : je suis malade', B1),
      ('mo-k5b-2', 'Bõe n zabda fo? Where it hurts', "Bõe n zabda fo ? Où tu as mal", B2),
      ('mo-k5b-3', 'Logtor yiri: doctor and medicine', 'Logtor yiri : médecin et médicament', B3),
      ('mo-k5b-4', 'Wẽnd na kõ-f laafɩ: get well', 'Wẽnd na kõ-f laafɩ : bon rétablissement', B4),
      ('mo-k5b-5', 'Revision: the health chest', 'Révision : le coffre de la santé', B5),
      ('mo-k5b-6', 'A day at the clinic', 'Une journée au dispensaire', B6),
      ('mo-k5b-7', 'The health test', "L'épreuve de la santé", B7)]

# ══ Section 3: getting around ══
A = 'mo-k5c1-'
C1 = topic(A, [
    ('Kaare', 'Bus, coach', 'Car, autocar', '"Kaare" = the coach that goes from town to town, from French "car".', "« Kaare » = l'autocar qui va de ville en ville, du français « car »."),
    ('Wotoro', 'Car', 'Voiture', None, None),
    ('Montɛɛre', 'Motorbike, moped', 'Moto, mobylette', 'Ouagadougou is the city of mopeds: thousands of montɛɛr fill the roads every morning.', "Ouagadougou est la ville des mobylettes : des milliers de motos remplissent les routes chaque matin."),
    ('Kut-weefo', 'Bicycle', 'Vélo', 'The dictionary: "A raa kut-weefo" = he bought a bicycle.', "Le dictionnaire : « A raa kut-weefo » = il a acheté un vélo."),
    ('Sore', 'Road, way', 'Route, chemin', None, None),
    ('Kẽnda', 'Journey, going', 'Voyage, marche', None, None),
], [
    (1, m(None, 'Every morning thousands of these fill the roads of Ouagadougou. What are they?', "Chaque matin, des milliers remplissent les routes de Ouagadougou. Qu'est-ce que c'est ?", 'Montɛɛre',
          ['Montɛɛre', 'Kaare', 'Wotoro', 'Sore'])),
    (5, road(None, 'Kaarã yalsg zĩigã bee rɩtgo.', 'right', '"Kaarã yalsg zĩigã" = the place where the bus stops: on the right.', "« Kaarã yalsg zĩigã » = l'endroit où le car s'arrête : à droite.")),
    (9, m(None, 'You travel to Bobo-Dioulasso with big bags. Which one takes long trips?', 'Tu pars pour Bobo-Dioulasso avec de gros sacs. Lequel fait les longs trajets ?', 'Kaare',
          ['Kaare', 'Kut-weefo', 'Naoore', 'Sore'])),
    (13, road(None, 'Kẽng susi n tʋg raaga.', 'straight', '"N tʋg raaga" = up to the market: go straight.', "« N tʋg raaga » = jusqu'au marché : tout droit.")),
    (17, m(None, '"Kẽnda" means …?', '« Kẽnda » veut dire … ?', 'Journey', ['Journey', 'Car', 'Road', 'Market'], ['Voyage', 'Voiture', 'Route', 'Marché'])),
])

A = 'mo-k5c2-'
C2 = topic(A, [
    ('Pẽ', 'Near', 'Près', None, None),
    ('Zãrga', 'Far', 'Loin', None, None),
    ('Kẽng ne naoore', 'Walk, go on foot', 'Va à pied', '"Ne naoore" = with the foot.', "« Ne naoore » = avec le pied."),
    ('Luk karg', 'Hurry up', 'Dépêche-toi', 'The dictionary: "Luk karg tɩ d paam n ta tao-tao" = hurry so we get there fast.', "Le dictionnaire : « Luk karg tɩ d paam n ta tao-tao » = dépêche-toi pour qu'on arrive vite."),
    ('Tao-tao', 'Quickly', 'Vite', None, None),
    ('Bilf-bilfu', 'Slowly, gently', 'Doucement', None, None),
], [
    (1, m(None, "Yaaba's house is two minutes away. Rasmata: \"A pẽ, kẽng ne naoore.\" What should you do?", "La maison de Yaaba est à deux minutes. Rasmata : « A pẽ, kẽng ne naoore. » Que dois-tu faire ?",
          'Walk, it is near', ['Walk, it is near', 'Take a bus', 'Wait', 'Go home'], ["Marcher, c'est près", 'Prendre le car', 'Attendre', 'Rentrer'])),
    (5, m(None, 'Bobo-Dioulasso is far from Ouagadougou. Which fits?', 'Bobo-Dioulasso est loin de Ouagadougou. Lequel convient ?', 'Zãrga', ['Zãrga', 'Pẽ', 'Kẽng ne naoore', 'Tao-tao'],
          ex='The dictionary: "Bobo … hal yɩɩga" = Bobo is very far away.', exf="Le dictionnaire : « Bobo … hal yɩɩga » = Bobo est très loin.")),
    (9, road(None, 'A pẽ. Gõdg goabga, kẽng ne naoore.', 'left', 'Near: go left on foot.', "Près : à gauche, à pied.")),
    (13, m(None, 'The moped goes too fast. What do you say?', 'La moto va trop vite. Que dis-tu ?', 'Bilf-bilfu!', ['Bilf-bilfu!', 'Luk karg!', 'Tao-tao', 'Kẽng ne naoore'])),
    (17, road(None, 'A yaa zãrga wʋsgo. Lebg n kuili.', 'back', 'Too far: turn back home.', "Trop loin : retourne à la maison.")),
])

A = 'mo-k5c3-'
C3 = topic(A, [
    ('Yaas ka', 'Stop here', 'Arrête-toi ici', '"Yaas" = stop, wait: "Yaas bilfu" = wait a little (dictionary).', "« Yaas » = arrête-toi, attends : « Yaas bilfu » = attends un peu (dictionnaire)."),
    ('Yaas n gũ-ma', 'Stop and wait for me', 'Arrête-toi et attends-moi', 'The dictionary\'s own example.', "L'exemple du dictionnaire."),
    ('Gũ', 'Wait', 'Attendre', None, None),
    ('Kaarã ligdi', 'The bus fare', 'Le prix du car', None, None),
    ('Loay yalsgo zĩiga', 'Bus station', 'Gare routière', '"The place where vehicles stand": the bus station.', "« L'endroit où les véhicules s'arrêtent » : la gare routière."),
    ('Ka', 'Here', 'Ici', None, None),
], [
    (1, m(None, 'The bus reaches your stop. What do you say?', 'Le car arrive à ton arrêt. Que dis-tu ?', 'Yaas ka!',
          ['Yaas ka!', 'Yaas n gũ-ma!', 'Luk karg!', 'Ne y waoongo!'])),
    (5, pay(None, 'Kaarã ligdi, pis-tã.', 150, 'ugo', 'The bus fare: 150 francs.', "Le prix du car : 150 francs.")),
    (9, m(None, 'You are running to the bus. What do you shout?', 'Tu cours vers le car. Que cries-tu ?', 'Yaas n gũ-ma!', ['Yaas n gũ-ma!', 'Yaas ka!', 'Bilf-bilfu!', 'Kẽng ne laafɩ!'],
          talk=talk('ugo', 'Luk karg! Kaarã yiime!', False))),
    (13, m(None, 'Where do you find the big coaches to Bobo?', 'Où trouves-tu les grands cars pour Bobo ?', 'Loay yalsgo zĩiga', ['Loay yalsgo zĩiga', 'Logtor yiri', 'Lekolle', 'Bitga'])),
    (17, pay(None, 'Tõnd yaa a yiibu, ligdã yaa pisi.', 100, 'ugo', '"Tõnd yaa a yiibu" = we are two: 100 francs.', "« Tõnd yaa a yiibu » = nous sommes deux : 100 francs.")),
])

A = 'mo-k5c4-'
C4 = topic(A, [
    ('Kẽng ne laafɩ', 'Go in peace, safe journey', 'Va en paix, bon voyage', '"Ne laafɩ" = in health, in peace.', "« Ne laafɩ » = en bonne santé, en paix."),
    ('Wẽnd na kõ-d nindaare', 'Goodbye, see you another day', 'Au revoir, à une autre fois', 'From the dictionary: may God give us another day.', "Du dictionnaire : que Dieu nous donne un autre jour."),
    ('Ne y waoongo', 'Welcome', 'Bienvenue', None, None),
    ('M waame', 'I have come, I am back', 'Je suis arrivé', None, None),
    ('Tẽnga', 'Town, land, village', 'Ville, pays, village', None, None),
    ('Waogdgo', 'Ouagadougou', 'Ouagadougou', '"Waogdgo" = Ouagadougou, the capital of Burkina Faso and home of the Mogho Naaba.', "« Waogdgo » = Ouagadougou, la capitale du Burkina Faso et la ville du Mogho Naaba."),
], [
    (1, m(None, 'Noaga leaves for Koudougou. What do you say?', 'Noaga part pour Koudougou. Que dis-tu ?', 'Kẽng ne laafɩ', ['Kẽng ne laafɩ', 'Ne y waoongo', 'M waame', 'Yaas ka'],
          talk=talk('ugo', 'Mam kẽnda Kʋdgo!', True, 'Barka!'))),
    (5, m(None, 'Noaga comes back. Ma says "Ne y waoongo!" What does he answer?', 'Noaga revient. Ma dit « Ne y waoongo ! » Que répond-il ?', 'Barka, m waame',
          ['Barka, m waame', 'Yaas ka', 'Kẽng ne laafɩ', 'Yaas n gũ-ma'], talk=talk('woman', 'Ne y waoongo!', True, 'Barka, m waame!'))),
    (9, m(None, 'Waogdgo is a big …?', 'Waogdgo est une grande … ?', 'Tẽnga', ['Tẽnga', 'Roogo', 'Sore', 'Kaare'])),
    (13, road(None, 'Tẽngã sore, gõdg rɩtgo.', 'right', 'The road to town: right.', "La route de la ville : à droite.")),
    (17, ty(None, 'Wish someone a safe journey.', 'Souhaite bon voyage.', 'Kẽng ne laafɩ')),
])

C5 = revision('mo-k5c5-', [C1, C2, C3, C4])

C6 = day('mo-k5c6-', [
    (1, m(None, 'You go to the big market by bus. A boy calls the stops from the door. Which bus?', "Tu vas au grand marché en car. Un garçon crie les arrêts depuis la porte. Quel car ?", 'The one calling "Raaga!"',
          ['The one calling "Raaga!"', 'The one calling "Airport!"', 'Any bus', 'No bus'], ['Celui qui crie « Raaga ! »', 'Celui qui crie « Aéroport ! »', "N'importe quel car", 'Aucun car'])),
    (4, pay(None, 'Kaarã ligdi, pis-tã.', 150, 'ugo', 'The fare.', "Le prix du trajet.")),
    (7, m(None, 'Your stop! You say:', 'Ton arrêt ! Tu dis :', 'Yaas ka!', ['Yaas ka!', 'Yaas n gũ-ma!', 'Kẽng ne laafɩ!', 'Ne y waoongo!'])),
    (10, road(None, 'Raagã? Kẽng susi!', 'straight', 'Straight to the market.', "Tout droit vers le marché.")),
    (13, road(None, 'Lebg zakã, gõdg goabga.', 'left', 'Home: left.', "La maison : à gauche.")),
    (16, m(None, 'Ma at the door: "Ne y waoongo!"', 'Ma à la porte : « Ne y waoongo ! »', 'Barka, m waame', ['Barka, m waame', 'Kẽng ne laafɩ', 'Yaas ka', 'Luk karg'])),
], [C1, C2, C3, C4])

C7 = boss('mo-k5c7-',
          m(None, 'The travel test. You want the bus to wait. What do you shout?', "L'épreuve du voyage. Tu veux que le car attende. Que cries-tu ?", 'Yaas n gũ-ma!',
            ['Yaas n gũ-ma!', 'Yaas ka!', 'Kẽng ne laafɩ!', 'Bilf-bilfu!'], talk=talk('ugo', 'Kaarã yiime!', False)),
          m(None, 'Noaga: "Fo mii sore!" What does he say?', 'Noaga : « Fo mii sore ! » Que dit-il ?', 'You know the way!',
            ['You know the way!', 'You are lost!', 'Pay the fare!', 'Go home!'], ['Tu connais le chemin !', 'Tu es perdu !', 'Paie le trajet !', 'Rentre !'],
            ex='"Mii" = know; "sore" = the road, the way.', exf="« Mii » = connaître ; « sore » = la route, le chemin.", talk=talk('ugo', 'Fo mii sore!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('mo-k5c-1', 'Kaare, montɛɛre: getting around', 'Kaare, montɛɛre : se déplacer', C1),
      ('mo-k5c-2', 'Pẽ, zãrga: near and far', 'Pẽ, zãrga : près et loin', C2),
      ('mo-k5c-3', 'Yaas ka! On the bus', 'Yaas ka ! Dans le car', C3),
      ('mo-k5c-4', 'Kẽng ne laafɩ, ne y waoongo: leaving and arriving', 'Kẽng ne laafɩ, ne y waoongo : partir et arriver', C4),
      ('mo-k5c-5', 'Revision: the travel chest', 'Révision : le coffre du voyage', C5),
      ('mo-k5c-6', 'A trip to the big market', 'Un voyage au grand marché', C6),
      ('mo-k5c-7', 'The travel test', "L'épreuve du voyage", C7)]

if __name__ == '__main__':
    lk.write(START, END, 5, {1: S1, 2: S2, 3: S3})
