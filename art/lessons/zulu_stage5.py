"""Zulu stage 5, Emakethe (the market): 3 sections x 7 lessons (12/13, notes/zulu-plan.md).
  1 At the market (isishweshwe / ingubo / isidwaba at the cloth stall, days of the week from Monday, bargaining, the body)
  2 Health (ngiyagula, where it hurts on your own character, isibhedlela + udokotela + umuthi, Ululame masinyane)
  3 Getting around (itekisi = minibus taxi + its hand signs, ibhasi, isitimela, isithuthuthu, imbongolo; near / far,
    Ngicela ukwehla lapha, imali yetekisi, Uhambe kahle)
Scenes: cloth stall, body (the learner's avatar), crossroads, shop (paying). Run AFTER zulu_stage4.py:
  python art/lessons/zulu_stage5.py      (every line needs native review)
Body commands fit anyone: "Thinta ikhanda lakho" (touch your head); Zulu has no boy / girl forms."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('zk', HERE / 'zulu_kit.py')
zk = importlib.util.module_from_spec(spec); spec.loader.exec_module(zk)
spec4 = importlib.util.spec_from_file_location('z4', HERE / 'zulu_stage4.py')
z4 = importlib.util.module_from_spec(spec4); spec4.loader.exec_module(z4)
m, ty, talk, road, act, WHO = zk.m, zk.ty, zk.talk, zk.road, zk.act, zk.WHO
topic, day, revision, boss = zk.topic, zk.day, zk.revision, zk.boss
cloth, pay, shop = z4.cloth, z4.pay, z4.shop
START, END = '  // >>> stage-5 (art/lessons/zulu_stage5.py)', '  // <<< stage-5'

# labels must match BODY_PARTS in src/features/lessons/BodyScene.tsx (same as swahili_stage5.py)
BP = {'head': ('Head', 'Tête'), 'eye': ('Eyes', 'Yeux'), 'nose': ('Nose', 'Nez'), 'mouth': ('Mouth', 'Bouche'), 'ear': ('Ear', 'Oreille'),
      'hand': ('Hand', 'Main'), 'belly': ('Belly', 'Ventre'), 'leg': ('Leg and foot', 'Jambe et pied')}


def body(i, line, goal, npc, ex, exf):
    others = [k for k in BP if k != goal][:3]
    keys = sorted([goal] + others, key=list(BP).index)
    return m(i, f'Do what {WHO[npc]} says: "{line}"', f'Fais ce que dit {WHO[npc]} : « {line} »', BP[goal][0],
             [BP[k][0] for k in keys], [BP[k][1] for k in keys], BP[goal][1], ex, exf,
             act={'scene': 'body', 'line': line, 'npc': npc})


# ══ Section 1: at the market ══════════════════════════════════════════════════════════════════════════════════
A = 'zu-k5a1-'
A1 = topic(A, [
    ('Imakethe', 'Market', 'Marché', None, None),
    ('Isishweshwe', 'Shweshwe print cloth', 'Tissu imprimé shweshwe', None, None),
    ('Isidwaba', 'Pleated leather skirt', 'Jupe plissée en cuir', '"Isidwaba" = the pleated cowhide skirt a married Zulu woman wears on special days.',
     "« Isidwaba » = la jupe plissée en cuir de vache que porte une femme mariée les jours de fête."),
    ('Isicholo', "Married woman's wide hat", 'Large chapeau de femme mariée', '"Isicholo" = the wide red hat of a married woman.', "« Isicholo » = le large chapeau rouge d'une femme mariée."),
    ('Umdayisi', 'Seller', 'Vendeur', None, None),
    ('Ubuhlalu', 'Beads, beadwork', 'Perles, perlage', '"Ubuhlalu" = beads: Zulu beadwork colours carry messages.', "« Ubuhlalu » = perles : les couleurs du perlage zoulou portent des messages."),
], [
    (1, cloth(None, 'Siyakwamukela emakethe! Nginike indwangu.', 'akwa', 'woman', ['okpu', 'shoes', 'ichafu'], '"Emakethe" = at the market.', "« Emakethe » = au marché.")),
    (4, cloth(None, 'Ngifuna isigqoko sikaMkhulu.', 'okpu', 'elder', ['akwa', 'shoes', 'bag'], 'The elder wants a hat.', "L'ancien veut un chapeau.")),
    (8, m(None, "Mama wears a wide red hat to the wedding. What is it?", "Maman porte un large chapeau rouge au mariage. Qu'est-ce que c'est ?", 'Isicholo',
          ['Isicholo', 'Isishweshwe', 'Isidwaba', 'Iduku'])),
    (12, cloth(None, 'Ihembe lesishweshwe, ngicela.', 'uwe', 'ugo', ['akwa', 'okpu', 'bag'], 'A shweshwe shirt.', "Une chemise en shweshwe.")),
    (16, m(None, 'Nomsa buys a necklace of tiny coloured beads. What are they?', 'Nomsa achète un collier de petites perles colorées. Que sont-elles ?', 'Ubuhlalu',
           ['Ubuhlalu', 'Isicholo', 'Ingubo', 'Imali'], ex='In Zulu beadwork the colours speak: white for love and purity, for example.',
           exf="Dans le perlage zoulou, les couleurs parlent : le blanc pour l'amour et la pureté, par exemple.")),
    (19, cloth(None, 'Ngiyabonga! Thatha imali.', 'money', 'woman', ['akwa', 'okpu', 'shoes'], 'Take the money.', "Prends l'argent.")),
])

A = 'zu-k5a2-'
A2 = topic(A, [
    ('UMsombuluko', 'Monday', 'Lundi', '"UMsombuluko" = Monday: the day the week unrolls.', "« UMsombuluko » = lundi : le jour où la semaine se déroule."),
    ('ULwesibili', 'Tuesday', 'Mardi', '"ULwesibili" = the second (day): Tuesday.', "« ULwesibili » = le deuxième (jour) : mardi."),
    ('ULwesithathu', 'Wednesday', 'Mercredi', None, None),
    ('ULwesine', 'Thursday', 'Jeudi', None, None),
    ('ULwesihlanu', 'Friday', 'Vendredi', None, None),
    ('UMgqibelo', 'Saturday', 'Samedi', '"UMgqibelo" = the finishing day (gqiba = finish).', "« UMgqibelo » = le jour qui termine (gqiba = finir)."),
    ('ISonto', 'Sunday', 'Dimanche', '"ISonto" = Sunday, and also church and week.', "« ISonto » = dimanche, et aussi église et semaine."),
], [
    (1, m(None, 'Why is Wednesday "uLwesithathu"?', 'Pourquoi mercredi est-il « uLwesithathu » ?', 'It is the third working day',
          ['It is the third working day', 'It is the third market', 'It is a mistake', 'Wednesday has three prayers'],
          ['C\'est le troisième jour de travail', "C'est le troisième marché", "C'est une erreur", 'Le mercredi a trois prières'],
          ex='After uMsombuluko (Monday) the days count: uLwesibili (2nd) Tuesday, uLwesithathu (3rd) Wednesday, uLwesine (4th), uLwesihlanu (5th).',
          exf="Après uMsombuluko (lundi), les jours se comptent : uLwesibili (2e) mardi, uLwesithathu (3e) mercredi, uLwesine (4e), uLwesihlanu (5e).")),
    (5, m(None, 'Sipho: "Namuhla nguLwesithathu." What day is it?', 'Sipho : « Namuhla nguLwesithathu. » Quel jour sommes-nous ?', 'Wednesday', ['Wednesday', 'Friday', 'Monday', 'Saturday'],
          ['Mercredi', 'Vendredi', 'Lundi', 'Samedi'], talk=talk('ugo', 'Namuhla nguLwesithathu.'))),
    (9, m(None, 'The big market is "njalo ngoMgqibelo". When?', 'Le grand marché est « njalo ngoMgqibelo ». Quand ?', 'Every Saturday', ['Every Saturday', 'Every Sunday', 'Every day', 'Once a year'],
          ['Chaque samedi', 'Chaque dimanche', 'Chaque jour', 'Une fois par an'], ex='"Njalo" = always, every.', exf="« Njalo » = toujours, chaque.")),
    (13, m(None, 'Today is uMsombuluko. What is tomorrow?', "Aujourd'hui, c'est uMsombuluko. Et demain ?", 'ULwesibili', ['ULwesibili', 'ISonto', 'ULwesihlanu', 'UMgqibelo'])),
    (17, m(None, 'Gogo goes to church in her best clothes. Which day?', "Gogo va à l'église dans ses plus beaux habits. Quel jour ?", 'ISonto', ['ISonto', 'UMsombuluko', 'ULwesibili', 'ULwesine'])),
])

A = 'zu-k5a3-'
A3 = topic(A, [
    ('Intengo yokugcina', 'Last price', 'Dernier prix', None, None),
    ('Kancane', 'A little', 'Un peu', None, None),
    ('Ngizokunika', "I'll give you", 'Je te donnerai', None, None),
    ('Ikhulu', 'Hundred', 'Cent', None, None),
    ('Inkulungwane', 'Thousand', 'Mille', None, None),
    ('Akwenzeki', "It's not possible", "Ce n'est pas possible", None, None),
], [
    (1, m(None, 'The seller asks R100 (ikhulu) for a cloth. Nomsa says "Yehlisa kancane." What does she want?', 'Le vendeur demande 100 rands (ikhulu) pour un tissu. Nomsa dit « Yehlisa kancane. » Que veut-elle ?',
          'A little lower', ['A little lower', 'A bigger one', 'Two cloths', 'Her money back'], ['Un peu moins cher', 'Un plus grand', 'Deux tissus', 'Être remboursée'],
          talk=talk('woman', 'Yehlisa kancane, ngicela.', False))),
    (5, m(None, 'Nomsa: "Ngizokunika amashumi ayisikhombisa." How much does she offer?', 'Nomsa : « Ngizokunika amashumi ayisikhombisa. » Combien propose-t-elle ?', 'R70',
          ['R70', 'R7', 'R17', 'R700'], ['70 rands', '7 rands', '17 rands', '700 rands'], ex='Amashumi ayisikhombisa = seven tens = 70.', exf="Amashumi ayisikhombisa = sept dizaines = 70.")),
    (9, m(None, 'The seller says "Akwenzeki! Intengo yokugcina amashumi ayisishiyagalolunye." What is his last price?', 'Le vendeur dit « Akwenzeki ! Intengo yokugcina amashumi ayisishiyagalolunye. » Quel est son dernier prix ?',
          'R90', ['R90', 'R70', 'R100', 'R9'], ['90 rands', '70 rands', '100 rands', '9 rands'], talk=talk('elder', 'Akwenzeki! Intengo yokugcina amashumi ayisishiyagalolunye.', False))),
    (13, m(None, 'Bargaining at an open market is ...', 'Marchander au marché, c\'est ...', 'Normal and friendly', ['Normal and friendly', 'Very rude', 'Against the law', 'Only for elders'],
           ['Normal et amical', 'Très impoli', 'Interdit', 'Seulement pour les anciens'], ex='At open stalls, bargaining with a smile is part of buying; shops with price tags do not bargain.',
           exf="Aux étals, marchander en souriant fait partie de l'achat ; les boutiques avec étiquettes ne marchandent pas.")),
    (17, cloth(None, 'Kulungile, amashumi ayisishiyagalombili. Thatha imali.', 'money', 'woman', ['akwa', 'okpu', 'shoes'], 'Deal at R80: take the money.', "Marché conclu à 80 rands : prends l'argent.")),
])

A = 'zu-k5a4-'
A4 = topic(A, [
    ('Ikhanda', 'Head', 'Tête', None, None),
    ('Amehlo', 'Eyes', 'Yeux', '"Iso" = eye, "amehlo" = eyes.', "« Iso » = œil, « amehlo » = yeux."),
    ('Ikhala', 'Nose', 'Nez', None, None),
    ('Umlomo', 'Mouth', 'Bouche', None, None),
    ('Indlebe', 'Ear', 'Oreille', None, None),
    ('Isandla', 'Hand', 'Main', None, None),
    ('Umlenze', 'Leg', 'Jambe', None, None),
], [
    (2, body(None, 'Thinta ikhanda lakho.', 'head', 'woman', '"Thinta" = touch, "ikhanda lakho" = your head.', "« Thinta » = touche, « ikhanda lakho » = ta tête.")),
    (5, body(None, 'Thinta amehlo akho.', 'eye', 'ugo', '"Amehlo" = eyes.', "« Amehlo » = yeux.")),
    (8, body(None, 'Thinta ikhala lakho.', 'nose', 'woman', '"Ikhala" = nose.', "« Ikhala » = nez.")),
    (11, body(None, 'Thinta umlomo wakho.', 'mouth', 'elder', '"Umlomo" = mouth.', "« Umlomo » = bouche.")),
    (14, body(None, 'Thinta indlebe yakho.', 'ear', 'ugo', '"Indlebe" = ear.', "« Indlebe » = oreille.")),
    (17, body(None, 'Ngikhombise isandla sakho.', 'hand', 'woman', '"Ngikhombise" = show me. Isandla = hand.', "« Ngikhombise » = montre-moi. Isandla = main.")),
    (20, body(None, 'Thinta umlenze wakho.', 'leg', 'elder', '"Umlenze" = leg.', "« Umlenze » = jambe.")),
])

A5 = revision('zu-k5a5-', [A1, A2, A3, A4])

A6 = day('zu-k5a6-', [
    (1, m(None, 'UMgqibelo: the big market. Mkhulu says "Asiye emakethe!" Where?', 'UMgqibelo : le grand marché. Mkhulu dit « Asiye emakethe ! » Où ?', 'To the market',
          ['To the market', 'To school', 'Home', 'To church'], ['Au marché', "À l'école", 'À la maison', "À l'église"], talk=talk('elder', 'Asiye emakethe!', True))),
    (4, road(None, 'Imakethe iphambili. Qonda!', 'straight', 'The market: straight on.', "Le marché : tout droit.")),
    (7, cloth(None, 'Nginike indwangu.', 'akwa', 'woman', ['okpu', 'shoes', 'ichafu'], 'A cloth.', "Un tissu.")),
    (10, m(None, 'The cloth is too dear. Nomsa:', 'Le tissu est trop cher. Nomsa :', 'Yehlisa kancane', ['Yehlisa kancane', 'Kuphelile', 'Ekhaya', 'Lala kahle'])),
    (13, cloth(None, 'Kulungile. Thatha imali.', 'money', 'woman', ['akwa', 'okpu', 'shoes'], 'Deal: take the money.', "Marché conclu : prends l'argent.")),
    (16, body(None, 'Kunabantu abaningi! Ngikhombise isandla sakho, ungalahleki.', 'hand', 'elder', "Big crowd: give the elder your hand so you don't get lost.", "Grande foule : donne la main à l'ancien pour ne pas te perdre.")),
    (19, road(None, 'Ekhaya kukwesobunxele.', 'left', 'Home: to the left.', "La maison : à gauche.")),
], [A1, A2, A3, A4])

A7 = boss('zu-k5a7-',
          m(None, 'The market test. The seller says "Intengo yokugcina." What does he mean?', "L'épreuve du marché. Le vendeur dit « Intengo yokugcina. » Que veut-il dire ?", 'That is my last price',
            ['That is my last price', 'It is sold out', 'Come back tomorrow', 'It is free'], ["C'est mon dernier prix", "C'est épuisé", 'Reviens demain', "C'est gratuit"]),
          m(None, 'Mkhulu: "Ungumthengi ohlakaniphile!" What are you now?', 'Mkhulu : « Ungumthengi ohlakaniphile ! » Que es-tu maintenant ?', 'A clever shopper',
            ['A clever shopper', 'A guest in the market', 'Lost in the market', 'A thief in the market'], ['Un acheteur malin', 'Un invité au marché', 'Perdu au marché', 'Un voleur au marché'],
            ex='"Umthengi ohlakaniphile" = a clever buyer: your new title!', exf="« Umthengi ohlakaniphile » = un acheteur malin : ton nouveau titre !",
            talk=talk('elder', 'Manje ungumthengi ohlakaniphile!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('zu-k5a-1', 'Emakethe: at the cloth stall', 'Emakethe : au stand de tissus', A1),
      ('zu-k5a-2', 'Izinsuku zesonto: days of the week', 'Izinsuku zesonto : les jours de la semaine', A2),
      ('zu-k5a-3', 'Yehlisa kancane: bargaining', 'Yehlisa kancane : marchander', A3),
      ('zu-k5a-4', 'Umzimba: the body', 'Umzimba : le corps', A4),
      ('zu-k5a-5', 'Revision: the market chest', 'Révision : le coffre du marché', A5),
      ('zu-k5a-6', 'UMgqibelo emakethe: Saturday market', 'UMgqibelo emakethe : le marché du samedi', A6),
      ('zu-k5a-7', 'Isivivinyo semakethe: the market test', "Isivivinyo semakethe : l'épreuve du marché", A7)]

# ══ Section 2: health ═════════════════════════════════════════════════════════════════════════════════════════
A = 'zu-k5b1-'
B1 = topic(A, [
    ('Ngiyagula', 'I am sick', 'Je suis malade', None, None),
    ('Imfiva', 'Fever', 'Fièvre', None, None),
    ('Umkhuhlane', 'A cold, flu', 'Un rhume, la grippe', None, None),
    ('Ukukhwehlela', 'Coughing', 'La toux', None, None),
    ('Isiguli', 'Sick person, patient', 'Malade, patient', None, None),
    ('Impilo', 'Health, life', 'Santé, vie', '"Impilo" = health AND life: from phila = live, be well (ngiyaphila).', "« Impilo » = santé ET vie : de phila = vivre, aller bien (ngiyaphila)."),
], [
    (1, m(None, 'Sipho looks pale: "Ngiyagula." How is he?', "Sipho a l'air pâle : « Ngiyagula. » Comment va-t-il ?", 'He is sick', ['He is sick', 'He is hungry', 'He is happy', 'He is late'],
          ['Il est malade', 'Il a faim', 'Il est content', 'Il est en retard'], talk=talk('ugo', 'Ngiyagula.', False, 'Uxolo!'))),
    (5, m(None, 'What do you say to Sipho?', 'Que dis-tu à Sipho ?', 'Uxolo kakhulu!', ['Uxolo kakhulu!', 'Halala!', 'Ngena!', 'Sala kahle!'], ex='"Uxolo" = sorry: for someone who is sick too.', exf="« Uxolo » = désolé : aussi pour un malade.")),
    (9, body(None, 'Thinta ikhanda lakho: liyashisa?', 'head', 'woman', 'Feel your head: is it hot? A hot head can mean imfiva (fever).', "Touche ta tête : est-elle chaude ? Une tête chaude peut vouloir dire imfiva (fièvre).")),
    (13, m(None, 'Nomsa coughs and sneezes. She has ...', 'Nomsa tousse et éternue. Elle a ...', 'Umkhuhlane', ['Umkhuhlane', 'Impilo', 'Injabulo', 'Imali'])),
    (17, ty(None, 'Tell Nomsa: I am sick.', 'Dis à Nomsa : je suis malade.', 'Ngiyagula')),
])

A = 'zu-k5b2-'
B2 = topic(A, [
    ('Ngiphethwe yikhanda', 'I have a headache', "J'ai mal à la tête", '"Ngiphethwe yikhanda" = I am held by the head: a headache.', "« Ngiphethwe yikhanda » = la tête me tient : mal de tête."),
    ('Isisu', 'Belly', 'Ventre', None, None),
    ('Izinyo', 'Tooth', 'Dent', None, None),
    ('Kubuhlungu', 'It hurts', 'Ça fait mal', None, None),
    ('Kuphi?', 'Where?', 'Où ?', None, None),
    ('Lapha', 'Here', 'Ici', None, None),
], [
    (1, m(None, 'Nomsa asks "Kubuhlungu kuphi?" What does she want to know?', 'Nomsa demande « Kubuhlungu kuphi ? » Que veut-elle savoir ?', 'Where it hurts',
          ['Where it hurts', 'What you ate', 'When you slept', 'Who you are'], ['Où ça fait mal', 'Ce que tu as mangé', 'Quand tu as dormi', 'Qui tu es'], talk=talk('woman', 'Uxolo! Kubuhlungu kuphi?', False))),
    (4, body(None, 'Ikhanda libuhlungu? Lithinte.', 'head', 'woman', '"Ikhanda libuhlungu" = the head hurts. Lithinte = touch it.', "« Ikhanda libuhlungu » = la tête fait mal. Lithinte = touche-la.")),
    (7, body(None, 'Isisu sibuhlungu? Ngikhombise.', 'belly', 'woman', '"Isisu" = belly.', "« Isisu » = ventre.")),
    (10, body(None, 'Umlenze ubuhlungu? Wuthinte.', 'leg', 'ugo', 'Sipho fell: does your leg hurt?', "Sipho est tombé : ta jambe fait mal ?")),
    (13, body(None, 'Indlebe ibuhlungu? Yithinte.', 'ear', 'elder', 'Earache?', "Mal à l'oreille ?")),
    (17, m(None, 'Themba holds his cheek: "Izinyo libuhlungu!" What hurts?', 'Themba se tient la joue : « Izinyo libuhlungu ! » Qu\'est-ce qui fait mal ?', 'A tooth',
           ['A tooth', 'His leg', 'His ear', 'His belly'], ['Une dent', 'Sa jambe', 'Son oreille', 'Son ventre'])),
])

A = 'zu-k5b3-'
B3 = topic(A, [
    ('Isibhedlela', 'Hospital', 'Hôpital', None, None),
    ('Udokotela', 'Doctor', 'Médecin', None, None),
    ('Umuthi', 'Medicine; tree', 'Médicament ; arbre', '"Umuthi" = medicine, and also tree (medicine first came from plants).', "« Umuthi » = médicament, et aussi arbre (les remèdes venaient des plantes)."),
    ('Unesi', 'Nurse', 'Infirmier', None, None),
    ('Phumula', 'Rest', 'Repose-toi', None, None),
    ('Phuza', 'Drink', 'Boire', None, None),
], [
    (1, road(None, 'Isibhedlela sikwesokudla.', 'right', 'The hospital is on the right.', "L'hôpital est à droite.")),
    (5, m(None, 'The doctor says "Phuza lo muthi kathathu ngosuku." How often?', 'Le médecin dit « Phuza lo muthi kathathu ngosuku. » Combien de fois ?', 'Three times a day',
          ['Three times a day', 'Once a week', 'Every hour', 'Never'], ['Trois fois par jour', 'Une fois par semaine', 'Chaque heure', 'Jamais'],
          ex='"Kathathu" = three times, "ngosuku" = per day.', exf="« Kathathu » = trois fois, « ngosuku » = par jour.")),
    (9, act(None, 'Phuza amanzi amaningi. Letha amanzi.', 'water', 'woman', ['sit', 'come', 'kola'], '"Amanzi amaningi" = a lot of water.', "« Amanzi amaningi » = beaucoup d'eau.")),
    (13, act(None, 'Phumula. Hlala phansi.', 'sit', 'elder', ['stand', 'come', 'water'], 'Rest: sit down.', "Repose-toi : assieds-toi.")),
    (17, m(None, 'Who helps the doctor at the hospital?', "Qui aide le médecin à l'hôpital ?", 'Unesi', ['Unesi', 'Uthisha', 'Umdayisi', 'Ikhasimende'])),
])

A = 'zu-k5b4-'
B4 = topic(A, [
    ('Ululame masinyane', 'Get well soon', 'Guéris vite', '"Ululame" = may you get better, "masinyane" = soon.', "« Ululame » = que tu guérisses, « masinyane » = vite."),
    ('Sengiphilile', 'I am better now', 'Je vais mieux', None, None),
    ('UNkulunkulu akusize', 'May God help you', 'Que Dieu t\'aide', None, None),
    ('Uphilile', 'You are well', 'Tu vas bien', None, None),
    ('Kangcono', 'Better', 'Mieux', None, None),
    ('Masinyane', 'Soon, quickly', 'Bientôt, vite', None, None),
], [
    (1, m(None, 'Sipho is sick at home. What do you say when you leave?', 'Sipho est malade à la maison. Que dis-tu en partant ?', 'Ululame masinyane!',
          ['Ululame masinyane!', 'Halala!', 'Lala kahle!', 'Ngena!'], talk=talk('ugo', 'Ngiyabonga ngokuza.', False, 'Ululame masinyane!'))),
    (5, m(None, 'Mkhulu says "UNkulunkulu akusize." What does he wish?', 'Mkhulu dit « UNkulunkulu akusize. » Que souhaite-t-il ?', 'That God helps you',
          ['That God helps you', 'That you go home', 'That you eat', 'That you sleep'], ["Que Dieu t'aide", 'Que tu rentres', 'Que tu manges', 'Que tu dormes'])),
    (9, m(None, 'Sipho comes back: "Sengiphilile!" How is he?', 'Sipho revient : « Sengiphilile ! » Comment va-t-il ?', 'Better now', ['Better now', 'Still sick', 'Very tired', 'Hungry'],
          ['Guéri', 'Toujours malade', 'Très fatigué', 'Affamé'], talk=talk('ugo', 'Sengiphilile! Ngizizwa kangcono.', True, 'Halala!'))),
    (13, m(None, 'Why do Zulu people greet with "Ngiyaphila" (I am alive, well)?', 'Pourquoi les Zoulous répondent-ils « Ngiyaphila » (je vis, je vais bien) ?', 'Health and life are the same word',
           ['Health and life are the same word', 'It means I am rich', 'It is a joke', 'It means goodbye'], ['Santé et vie sont le même mot', 'Ça veut dire je suis riche', "C'est une blague", 'Ça veut dire au revoir'],
           ex='Phila = live, be well; impilo = life and health. To be well IS to be alive.', exf="Phila = vivre, aller bien ; impilo = vie et santé.")),
    (17, act(None, 'Uphilile! Gida!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Themba is happy you are better: dance!', "Themba est content que tu ailles mieux : danse !")),
])

B5 = revision('zu-k5b5-', [B1, B2, B3, B4])

B6 = day('zu-k5b6-', [
    (1, m(None, 'Morning. You wake up hot and tired. You tell Mama:', 'Le matin. Tu te réveilles chaud et fatigué. Tu dis à Maman :', 'Ngiyagula', ['Ngiyagula', 'Sengiphilile', 'Ngilambile', 'Halala'])),
    (4, body(None, 'Thinta ikhanda lakho.', 'head', 'woman', 'Mama checks: feel your head.', "Maman vérifie : touche ta tête.")),
    (7, road(None, 'Isibhedlela sikwesokudla.', 'right', 'Go to the hospital: on the right.', "Va à l'hôpital : à droite.")),
    (10, body(None, 'Isisu sibuhlungu? Ngikhombise.', 'belly', 'elder', 'The doctor asks where it hurts.', "Le médecin demande où ça fait mal.")),
    (13, m(None, 'The doctor gives you something to take. What is it?', "Le médecin te donne quelque chose à prendre. Qu'est-ce que c'est ?", 'Umuthi', ['Umuthi', 'Indwangu', 'Uphuthu', 'Ipeni'])),
    (16, act(None, 'Phumula. Hlala phansi.', 'sit', 'woman', ['stand', 'come', 'water'], 'Rest.', "Repose-toi.")),
    (19, m(None, 'Next day you feel fine. You tell Nomsa:', 'Le lendemain, tu vas bien. Tu dis à Nomsa :', 'Sengiphilile!', ['Sengiphilile!', 'Ngiyagula!', 'Uxolo!', 'Angazi!'])),
], [B1, B2, B3, B4])

B7 = boss('zu-k5b7-',
          m(None, 'The health test. A friend has a headache. What does he say?', "L'épreuve de la santé. Un ami a mal à la tête. Que dit-il ?", 'Ngiphethwe yikhanda',
            ['Ngiphethwe yikhanda', 'Sengiphilile', 'Ululame masinyane', 'Intengo yokugcina']),
          m(None, 'The doctor: "Uyakwazi ukusho ukuthi uzizwa kanjani!" What can you do?', 'Le médecin : « Uyakwazi ukusho ukuthi uzizwa kanjani ! » Que sais-tu faire ?', 'Say how you feel',
            ['Say how you feel', 'Cook uphuthu', 'Count to ten', 'Find the market'], ['Dire comment tu te sens', "Cuire l'uphuthu", "Compter jusqu'à dix", 'Trouver le marché']),
          [B1, B2, B3, B4], B6)

S2 = [('zu-k5b-1', 'Ngiyagula: I am sick', 'Ngiyagula : je suis malade', B1),
      ('zu-k5b-2', 'Kubuhlungu kuphi? Where does it hurt?', 'Kubuhlungu kuphi ? Où as-tu mal ?', B2),
      ('zu-k5b-3', 'Esibhedlela: at the hospital', "Esibhedlela : à l'hôpital", B3),
      ('zu-k5b-4', 'Ululame masinyane: get well soon', 'Ululame masinyane : guéris vite', B4),
      ('zu-k5b-5', 'Revision: the health chest', 'Révision : le coffre de la santé', B5),
      ('zu-k5b-6', 'Usuku lukadokotela: a day at the doctor', 'Usuku lukadokotela : une journée chez le médecin', B6),
      ('zu-k5b-7', 'Isivivinyo sempilo: the health test', "Isivivinyo sempilo : l'épreuve de la santé", B7)]

# ══ Section 3: getting around ═════════════════════════════════════════════════════════════════════════════════
A = 'zu-k5c1-'
C1 = topic(A, [
    ('Imoto', 'Car', 'Voiture', None, None),
    ('Ibhasi', 'Bus', 'Bus', None, None),
    ('Itekisi', 'Minibus taxi', 'Minibus', '"Itekisi" = the shared minibus taxi: most people in South Africa travel this way.', "« Itekisi » = le minibus partagé : la plupart des Sud-Africains voyagent ainsi."),
    ('Isithuthuthu', 'Motorbike', 'Moto', None, None),
    ('Isitimela', 'Train', 'Train', None, None),
    ('Imbongolo', 'Donkey', 'Âne', None, None),
], [
    (1, m(None, 'At the roadside people point a finger up or down to stop a taxi. Why?', 'Au bord de la route, on lève ou baisse un doigt pour arrêter un taxi. Pourquoi ?', 'The hand sign says where you are going',
          ['The hand sign says where you are going', 'To say hello', 'To ask the time', 'It is a game'], ['Le signe dit où tu vas', 'Pour dire bonjour', "Pour demander l'heure", "C'est un jeu"],
          ex='Minibus taxis have a hand-sign language: one finger up = going to town, finger down = a nearby stop, and so on in each city.',
          exf="Les minibus ont un langage de signes : un doigt levé = en ville, un doigt baissé = un arrêt proche, etc.")),
    (5, m(None, 'Sipho rides behind a driver on a motorbike. What is it?', 'Sipho monte derrière un conducteur à moto. Qu\'est-ce que c\'est ?', 'Isithuthuthu', ['Isithuthuthu', 'Imbongolo', 'Ibhasi', 'Isitimela'])),
    (9, road(None, 'Irenki yamatekisi iphambili.', 'straight', '"Irenki yamatekisi" = the taxi rank: it is ahead.', "« Irenki yamatekisi » = la station de taxis : elle est devant.")),
    (13, m(None, 'Gogo goes to Durban on rails. What does she take?', 'Gogo va à Durban sur des rails. Que prend-elle ?', 'Isitimela', ['Isitimela', 'Itekisi', 'Imbongolo', 'Imoto'])),
    (17, road(None, 'Isiteshi sebhasi sikwesobunxele.', 'left', 'The bus stop is on the left.', "L'arrêt de bus est à gauche.")),
])

A = 'zu-k5c2-'
C2 = topic(A, [
    ('Eduze', 'Near', 'Près', None, None),
    ('Kude', 'Far', 'Loin', None, None),
    ('Hamba ngezinyawo', 'Walk, go on foot', 'Aller à pied', '"Ngezinyawo" = with the feet: on foot.', "« Ngezinyawo » = avec les pieds : à pied."),
    ('Ngezinyawo', 'On foot', 'À pied', None, None),
    ('Umfula', 'River', 'Rivière', None, None),
    ('Ibhuloho', 'Bridge', 'Pont', None, None),
], [
    (1, m(None, '"Imakethe ikude?" "Cha, iseduze." Should you take a taxi?', '« Imakethe ikude ? » « Cha, iseduze. » Faut-il prendre un taxi ?', 'No, you can walk',
          ['No, you can walk', 'Yes, it is far', 'Take a train', 'Take a donkey'], ['Non, tu peux marcher', "Oui, c'est loin", 'Prends un train', 'Prends un âne'])),
    (5, road(None, 'Isikole siseduze. Hamba ngezinyawo, ujikele kwesokudla.', 'right', 'Walk: turn right for school.', "Marche : tourne à droite pour l'école.")),
    (9, m(None, 'To cross the river without getting wet, what do you use?', 'Pour traverser la rivière sans te mouiller, qu\'utilises-tu ?', 'Ibhuloho', ['Ibhuloho', 'Ibhasi', 'Isithuthuthu', 'Imbongolo'])),
    (13, m(None, 'Themba: "Ngize ngezinyawo." How did he come?', 'Themba : « Ngize ngezinyawo. » Comment est-il venu ?', 'On foot', ['On foot', 'By bus', 'By train', 'By car'],
           ['À pied', 'En bus', 'En train', 'En voiture'])),
    (17, road(None, 'Cha! Buyela emuva.', 'back', 'Wrong way: go back.', "Mauvais chemin : reviens.")),
])

A = 'zu-k5c3-'
C3 = topic(A, [
    ('Ngicela ukwehla lapha', 'May I get off here', 'Je descends ici, s\'il vous plaît', '"Ukwehla" = to get down, get off: what you call to the taxi driver.',
     "« Ukwehla » = descendre : ce qu'on dit au chauffeur."),
    ('Linda', 'Wait', 'Attends', None, None),
    ('Imali yetekisi', 'Taxi fare', 'Prix du taxi', None, None),
    ('Umshayeli', 'Driver', 'Chauffeur', None, None),
    ('Shesha', 'Hurry, be quick', 'Dépêche-toi', None, None),
    ('Isiteshi', 'Stop, station', 'Arrêt, gare', None, None),
], [
    (1, m(None, 'Your stop is here. What do you call to the driver?', "C'est ton arrêt. Que cries-tu au chauffeur ?", 'Ngicela ukwehla lapha!', ['Ngicela ukwehla lapha!', 'Linda!', 'Shesha!', 'Ekhaya!'])),
    (5, m(None, 'In a taxi, people pass the fare forward hand to hand to the driver. What are they passing?', "Dans le taxi, on passe l'argent de main en main jusqu'au chauffeur. Que passe-t-on ?", 'Imali yetekisi',
          ['Imali yetekisi', 'Ushintshi', 'Ibhuku', 'Umuthi'], ex='In a minibus taxi the money goes forward from row to row, and the change comes back the same way.',
          exf="Dans le minibus, l'argent avance de rang en rang, et la monnaie revient de la même façon.")),
    (9, pay(None, 'Imali yetekisi ngamarandi angamashumi amabili.', 20, 'ugo', 'The fare is R20.', "Le trajet coûte 20 rands.")),
    (13, m(None, 'Nomsa is still getting her basket. She shouts:', 'Nomsa prend encore son panier. Elle crie :', 'Linda!', ['Linda!', 'Shesha!', 'Hamba kahle!', 'Ngicela ukwehla lapha!'],
           talk=talk('woman', 'Mshayeli, linda kancane!', False))),
    (17, m(None, 'The driver goes too fast. Mkhulu says:', 'Le chauffeur roule trop vite. Mkhulu dit :', 'Kancane!', ['Kancane!', 'Shesha!', 'Halala!', 'Ngena!'])),
])

A = 'zu-k5c4-'
C4 = topic(A, [
    ('Uhambe kahle', 'Have a good trip', 'Bon voyage', '"Uhambe kahle" = may you travel well.', "« Uhambe kahle » = que tu voyages bien."),
    ('Siyakwamukela futhi', 'Welcome back', 'Bon retour', None, None),
    ('Ngifikile', 'I have arrived', 'Je suis arrivé', None, None),
    ('Ufike kahle?', 'Did you arrive safely?', 'Tu es bien arrivé ?', None, None),
    ('Uhambo', 'Journey', 'Voyage', None, None),
    ('Idolobha', 'Town, city', 'Ville', None, None),
], [
    (1, m(None, 'Sipho is going to Durban. What do you wish him?', 'Sipho part à Durban. Que lui souhaites-tu ?', 'Uhambe kahle!', ['Uhambe kahle!', 'Ululame masinyane!', 'Lala kahle!', 'Halala!'],
          talk=talk('ugo', 'Ngiya eThekwini kusasa.', True, 'Ngiyabonga!'))),
    (5, m(None, 'Sipho says "eThekwini". Which city is it?', 'Sipho dit « eThekwini ». Quelle ville est-ce ?', 'Durban',
          ['Durban', 'Cape Town', 'Nairobi', 'Lagos'], ['Durban', 'Le Cap', 'Nairobi', 'Lagos'], ex='eThekwini = Durban, the big city by the sea in KwaZulu-Natal.', exf="eThekwini = Durban, la grande ville au bord de la mer au KwaZulu-Natal.")),
    (9, m(None, 'Sipho calls: "Ngifikile!" What happened?', 'Sipho appelle : « Ngifikile ! » Que s\'est-il passé ?', 'He arrived', ['He arrived', 'He got lost', 'He is sick', 'He missed the bus'],
          ['Il est arrivé', "Il s'est perdu", 'Il est malade', 'Il a raté le bus'])),
    (13, m(None, 'Sipho comes back from Durban. What does Mkhulu say?', 'Sipho revient de Durban. Que dit Mkhulu ?', 'Siyakwamukela futhi! Ufike kahle?',
           ['Siyakwamukela futhi! Ufike kahle?', 'Uhambe kahle!', 'Sala kahle!', 'Ngicela ukwehla lapha!'], talk=talk('elder', 'Siyakwamukela futhi, mntanami!', True, 'Ngiyabonga, Mkhulu!'))),
    (17, act(None, 'USipho ubuyile! Gida!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Sipho is back: dance!', "Sipho est revenu : danse !")),
])

C5 = revision('zu-k5c5-', [C1, C2, C3, C4])

C6 = day('zu-k5c6-', [
    (1, m(None, 'A trip to town. Mama says "Uhambe kahle!" You answer:', 'Un voyage en ville. Maman dit « Uhambe kahle ! » Tu réponds :', 'Ngiyabonga!', ['Ngiyabonga!', 'Uxolo!', 'Ngena!', 'Ekhaya!'])),
    (4, road(None, 'Irenki yamatekisi iphambili.', 'straight', 'The taxi rank: straight on.', "La station de taxis : tout droit.")),
    (7, pay(None, 'Imali yetekisi ngamarandi angamashumi amathathu.', 30, 'ugo', 'Pay the fare.', "Paie le trajet.")),
    (10, m(None, 'The taxi is leaving and Nomsa is not on yet. You shout:', "Le taxi part et Nomsa n'est pas encore montée. Tu cries :", 'Linda!', ['Linda!', 'Shesha!', 'Ngicela ukwehla lapha!', 'Siyakwamukela futhi!'])),
    (13, m(None, 'Your stop! You tell the driver:', 'Ton arrêt ! Tu dis au chauffeur :', 'Ngicela ukwehla lapha', ['Ngicela ukwehla lapha', 'Linda', 'Imali yetekisi', 'Isithuthuthu'])),
    (16, road(None, 'Isibhedlela sikwesokudla.', 'right', "Visit Sipho's aunt at the hospital: right.", "Rends visite à la tante de Sipho à l'hôpital : à droite.")),
    (19, m(None, 'Home again. Mama asks:', 'De retour. Maman demande :', 'Ufike kahle?', ['Ufike kahle?', 'Uhambe kahle?', 'Kubuhlungu kuphi?', 'Malini?'])),
], [C1, C2, C3, C4])

C7 = boss('zu-k5c7-',
          m(None, 'The travel test. Most people travel to town in a shared ...', "L'épreuve des voyages. La plupart vont en ville dans un ... partagé", 'Itekisi',
            ['Itekisi', 'Imbongolo', 'Isithuthuthu', 'Ibhuloho']),
          m(None, 'Mkhulu: "Uyakwazi ukuhamba!" What can you do?', 'Mkhulu : « Uyakwazi ukuhamba ! » Que sais-tu faire ?', 'Travel', ['Travel', 'Cook', 'Sing', 'Sew'],
            ['Voyager', 'Cuisiner', 'Chanter', 'Coudre'], talk=talk('elder', 'Uyakwazi ukuhamba!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('zu-k5c-1', 'Itekisi nebhasi: getting around', 'Itekisi nebhasi : se déplacer', C1),
      ('zu-k5c-2', 'Eduze, kude: near and far', 'Eduze, kude : près et loin', C2),
      ('zu-k5c-3', 'Ngicela ukwehla lapha! In the taxi', 'Ngicela ukwehla lapha ! Dans le taxi', C3),
      ('zu-k5c-4', 'Uhambe kahle: have a good trip', 'Uhambe kahle : bon voyage', C4),
      ('zu-k5c-5', 'Revision: the travel chest', 'Révision : le coffre des voyages', C5),
      ('zu-k5c-6', 'Uhambo oluya edolobheni: a trip to town', 'Uhambo oluya edolobheni : un voyage en ville', C6),
      ('zu-k5c-7', 'Isivivinyo sohambo: the travel test', "Isivivinyo sohambo : l'épreuve des voyages", C7)]

if __name__ == '__main__':
    zk.write(START, END, 5, {1: S1, 2: S2, 3: S3})
