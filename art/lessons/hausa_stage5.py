"""Hausa stage 5, Kasuwa (the market): 3 sections x 7 lessons (12/13, notes/hausa-plan.md).
  1 At the market (cloth stall with atamfa + shadda, days of the week + market days, bargaining, the body)
  2 Health (ba ni da lafiya, where it hurts on your own character, the asibiti, Lafiya uwar jiki)
  3 Getting around (mota / achaba / keke napep / bas / doki / raƙumi, near / far, stop / wait / fare, A sauka lafiya)
Scenes: cloth stall, body (the learner's avatar), crossroads, shop (paying). Run AFTER hausa_stage4.py:
  python art/lessons/hausa_stage5.py      (every line needs native review)
Body commands use the boy form (kanka = your head; to a girl: kanki), explained the first time."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('hk', HERE / 'hausa_kit.py')
hk = importlib.util.module_from_spec(spec); spec.loader.exec_module(hk)
spec4 = importlib.util.spec_from_file_location('h4', HERE / 'hausa_stage4.py')
h4 = importlib.util.module_from_spec(spec4); spec4.loader.exec_module(h4)
m, ty, talk, road, WHO = hk.m, hk.ty, hk.talk, hk.road, hk.WHO
topic, day, revision, boss = hk.topic, hk.day, hk.revision, hk.boss
cloth, pay, shop = h4.cloth, h4.pay, h4.shop
START, END = '  // >>> stage-5 (art/lessons/hausa_stage5.py)', '  // <<< stage-5'

# labels must match BODY_PARTS in src/features/lessons/BodyScene.tsx (same as yoruba_stage5.py)
BP = {'head': ('Head', 'Tête'), 'eye': ('Eyes', 'Yeux'), 'nose': ('Nose', 'Nez'), 'mouth': ('Mouth', 'Bouche'), 'ear': ('Ear', 'Oreille'),
      'hand': ('Hand', 'Main'), 'belly': ('Belly', 'Ventre'), 'leg': ('Leg and foot', 'Jambe et pied')}


def body(i, line, goal, npc, ex, exf):
    others = [k for k in BP if k != goal][:3]
    keys = sorted([goal] + others, key=list(BP).index)
    return m(i, f'Do what {WHO[npc]} says: "{line}"', f'Fais ce que dit {WHO[npc]} : « {line} »', BP[goal][0],
             [BP[k][0] for k in keys], [BP[k][1] for k in keys], BP[goal][1], ex, exf,
             act={'scene': 'body', 'line': line, 'npc': npc})


# ══ Section 1: at the market ══════════════════════════════════════════════════════════════════════════════════
A = 'ha-k5a1-'
A1 = topic(A, [
    ('Kasuwa', 'Market', 'Marché', None, None),
    ('Atamfa', 'Wax-print cloth', 'Pagne wax', None, None),
    ('Shadda', 'Shiny brocade cloth', 'Basin brillant', '"Shadda" = the shiny damask men wear for kaftans and the big gown.', "« Shadda » = le basin brillant des hommes, pour les caftans et le grand boubou."),
    ('Babbar riga', 'The big gown', 'Le grand boubou', '"Babbar riga" = the big flowing embroidered gown of Hausa men.', "« Babbar riga » = le grand boubou brodé des hommes haoussa."),
    ('Wando', 'Trousers', 'Pantalon', None, None),
    ('Ɗan kasuwa', 'Trader', 'Commerçant', '"Ɗan kasuwa" = child of the market: a trader.', "« Ɗan kasuwa » = enfant du marché : un commerçant."),
    ("Jama'a", 'Crowd, people', 'Foule, gens', None, None),
], [
    (1, m(None, 'The kasuwa is full of people. Amina says "Jama\'a sun yi yawa yau!" What does she mean?', "Le kasuwa est plein de monde. Amina dit « Jama'a sun yi yawa yau ! » Que veut-elle dire ?",
          'There is a big crowd today', ['There is a big crowd today', 'The market is closed', 'It is raining today', 'Everything is cheap'],
          ["Il y a foule aujourd'hui", 'Le marché est fermé', "Il pleut aujourd'hui", 'Tout est bon marché'], talk=talk('woman', "Jama'a sun yi yawa yau!", True, 'Madalla!'),
          ex='"Jama\'a" = people, crowd; "sun yi yawa" = they are many.', exf="« Jama'a » = les gens, la foule ; « sun yi yawa » = ils sont nombreux.")),
    (4, cloth(None, 'Don Allah, ba ni wannan atamfa.', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], 'You help the cloth seller. Give the atamfa.', "Tu aides le marchand de tissus. Donne l'atamfa.")),
    (7, cloth(None, 'Ina son sabuwar riga ta shadda.', 'uwe', 'ugo', ['akwa', 'shoes', 'ichafu'], 'A new shadda gown for Musa.', "Un nouveau boubou en shadda pour Musa.")),
    (10, m(None, 'Which cloth is shiny, for men\'s gowns?', 'Quel tissu brillant sert aux boubous des hommes ?', 'Shadda', ['Shadda', 'Atamfa', 'Ruwa', 'Wuta'])),
    (13, cloth(None, 'Hula don mijina, don Allah.', 'okpu', 'woman', ['shoes', 'uwe', 'akwa'], '"Mijina" = my husband.', "« Mijina » = mon mari.")),
    (16, cloth(None, 'Takalmi nawa ne suka rage?', 'shoes', 'elder', ['bag', 'okpu', 'ichafu'], '"Suka rage" = are left.', "« Suka rage » = il en reste.")),
    (19, cloth(None, 'Karɓi kuɗinka, ɗan kasuwa.', 'money', 'ugo', ['akwa', 'uwe', 'bag'], 'Take the money.', "Prends l'argent.")),
])

DAYS = [('Lahadi', 'Sunday', 'Dimanche'), ('Litinin', 'Monday', 'Lundi'), ('Talata', 'Tuesday', 'Mardi'), ('Laraba', 'Wednesday', 'Mercredi'),
        ('Alhamis', 'Thursday', 'Jeudi'), ("Juma'a", 'Friday', 'Vendredi'), ('Asabar', 'Saturday', 'Samedi')]
A = 'ha-k5a2-'
A2 = topic(A, [(ha, en, fr, None, None) for ha, en, fr in DAYS], [
    (1, m(None, 'Many Hausa towns hold their big market on one day of the week. What is it called?', 'Beaucoup de villes haoussa tiennent leur grand marché un jour fixe. Comment l\'appelle-t-on ?',
          'Ranar kasuwa', ['Ranar kasuwa', 'Ranar haihuwa', 'Sai gobe', 'Barka da yamma'],
          ex='"Ranar kasuwa" = market day. Some places are even named after it, like towns called "Kasuwar Talata" (Tuesday market).',
          exf="« Ranar kasuwa » = jour de marché. Certains lieux portent même son nom, comme « Kasuwar Talata » (le marché du mardi).")),
    (5, m(None, 'Amina: "Babbar kasuwa ranar Litinin ce." When is the big market?', 'Amina : « Babbar kasuwa ranar Litinin ce. » Quand est le grand marché ?', 'On Monday',
          ['On Monday', 'On Sunday', 'On Friday', 'Every day'], ['Le lundi', 'Le dimanche', 'Le vendredi', 'Tous les jours'], talk=talk('woman', 'Babbar kasuwa ranar Litinin ce.'))),
    (9, m(None, "What day comes after Juma'a?", "Quel jour vient après Juma'a ?", 'Asabar', ['Asabar', 'Lahadi', 'Litinin', 'Laraba'])),
    (13, m(None, 'Musa: "Yau Lahadi ce." What day is it?', 'Musa : « Yau Lahadi ce. » Quel jour est-ce ?', 'Sunday', ['Sunday', 'Saturday', 'Monday', 'Thursday'],
           ['Dimanche', 'Samedi', 'Lundi', 'Jeudi'], talk=talk('ugo', 'Yau Lahadi ce.'))),
    (17, m(None, "On Juma'a (Friday) many men go to the big mosque at midday. What is Juma'a?", "Le Juma'a, beaucoup d'hommes vont à la grande mosquée à midi. Qu'est-ce que Juma'a ?",
           'Friday', ['Friday', 'Monday', 'Sunday', 'Tuesday'], ['Vendredi', 'Lundi', 'Dimanche', 'Mardi'])),
])

A = 'ha-k5a3-'
A3 = topic(A, [
    ('Rage mini', 'Bring it down for me', 'Baisse pour moi', '"Rage" = reduce, "mini" = for me.', "« Rage » = réduire, « mini » = pour moi."),
    ('Farashi', 'Price', 'Prix', None, None),
    ('Na ƙarshe', 'The last (price)', 'Le dernier (prix)', None, None),
    ('Zan biya', 'I will pay', 'Je vais payer', None, None),
    ('Biya', 'Pay', 'Payer', None, None),
    ('Farashi ɗaya', 'One price, fixed', 'Prix unique, fixé', None, None),
], [
    (1, m(None, 'The seller says ₦100. Amina thinks it is too much. What does she say?', "Le vendeur dit 100 ₦. Amina trouve que c'est trop. Que dit-elle ?", 'Ya yi tsada, rage mini',
          ['Ya yi tsada, rage mini', 'Madalla, karɓa', 'Babu', 'Ba ni da yara'], talk=talk('woman', 'Naira ɗari?'),
          ex='Bargaining is normal at the kasuwa: smile and say "rage mini" (bring it down for me).', exf="Marchander est normal au kasuwa : souris et dis « rage mini » (baisse pour moi).")),
    (5, m(None, 'Ask the seller for the last price.', 'Demande au vendeur son dernier prix.', 'Nawa ne na ƙarshe?', ['Nawa ne na ƙarshe?', 'Wane ne na ƙarshe?', 'Ina kasuwa?', 'Ina kwana?'])),
    (9, m(None, 'Amina offers: "Zan biya hamsin." How much will she pay?', 'Amina propose : « Zan biya hamsin. » Combien va-t-elle payer ?', '₦50', ['₦50', '₦100', '₦20', '₦5'])),
    (13, pay(None, 'To, kawo sittin.', 60, 'elder', 'You meet in the middle: ₦60. "To" = OK.', "Vous coupez la poire en deux : 60 ₦. « To » = d'accord.")),
    (17, m(None, 'The seller says "Ba ragi, farashi ɗaya ne." What does he mean?', 'Le vendeur dit « Ba ragi, farashi ɗaya ne. » Que veut-il dire ?', 'The price is fixed',
           ['The price is fixed', 'It is free', 'It is sold out', 'Come back tomorrow'], ['Le prix est fixé', "C'est gratuit", "C'est épuisé", 'Reviens demain'])),
])

A = 'ha-k5a4-'
A4 = topic(A, [
    ('Kai', 'Head', 'Tête', '"Kai" = head; it is also "you" (to a boy).', "« Kai » = tête ; c'est aussi « toi » (à un garçon)."),
    ('Ido', 'Eye', 'Œil', None, None),
    ('Hanci', 'Nose', 'Nez', None, None),
    ('Baki', 'Mouth', 'Bouche', '"Baki" = mouth; careful, "baƙi" with ƙ = black!', "« Baki » = bouche ; attention, « baƙi » avec ƙ = noir !"),
    ('Kunne', 'Ear', 'Oreille', None, None),
    ('Ciki', 'Belly', 'Ventre', None, None),
    ('Ƙafa', 'Leg, foot', 'Jambe, pied', None, None),
], [
    (2, body(None, 'Taɓa kanka.', 'head', 'woman', '"Taɓa" = touch, "kanka" = your head (to a girl: kanki).', "« Taɓa » = touche, « kanka » = ta tête (à une fille : kanki).")),
    (5, body(None, 'Taɓa idonka.', 'eye', 'ugo', '"Ido" = eye.', "« Ido » = œil.")),
    (8, body(None, 'Taɓa hancinka.', 'nose', 'woman', '"Hanci" = nose.', "« Hanci » = nez.")),
    (11, body(None, 'Taɓa bakinka.', 'mouth', 'elder', '"Baki" = mouth.', "« Baki » = bouche.")),
    (14, body(None, 'Taɓa kunnenka.', 'ear', 'ugo', '"Kunne" = ear.', "« Kunne » = oreille.")),
    (17, body(None, 'Nuna mini hannunka.', 'hand', 'woman', '"Nuna mini" = show me. Hannu = hand.', "« Nuna mini » = montre-moi. Hannu = main.")),
    (20, body(None, 'Taɓa ƙafarka.', 'leg', 'elder', '"Ƙafa" = leg and foot.', "« Ƙafa » = jambe et pied.")),
])

A5 = revision('ha-k5a5-', [A1, A2, A3, A4])

A6 = day('ha-k5a6-', [
    (1, m(None, 'Market day! What do you ask the sellers?', 'Jour de marché ! Que demandes-tu aux vendeurs ?', 'Yaya ciniki?',
          ['Yaya ciniki?', 'Sai da safe!', 'Ban gane ba!', 'Ina jin yunwa!'], ex='"Yaya ciniki?" = how is trade? A friendly market greeting.', exf="« Yaya ciniki ? » = comment va le commerce ? Une salutation du marché.")),
    (4, cloth(None, 'Ina kwana! Ina son atamfa.', 'akwa', 'woman', ['uwe', 'bag', 'okpu'], 'Amina wants an atamfa wrapper.', "Amina veut un pagne atamfa.")),
    (7, m(None, 'It costs ₦80. Amina bargains:', 'Ça coûte 80 ₦. Amina marchande :', 'Don Allah, rage mini', ['Don Allah, rage mini', 'Madalla, na gode', 'Babu', 'Ba na son kuɗi'])),
    (10, pay(None, 'To, hamsin.', 50, 'woman', 'The seller agrees: ₦50.', "Le vendeur accepte : 50 ₦.")),
    (13, cloth(None, 'Karɓi kuɗi.', 'money', 'woman', ['akwa', 'okpu', 'shoes'], "Take Amina's money.", "Prends l'argent d'Amina.")),
    (16, body(None, "Jama'a sun yi yawa! Nuna mini hannunka, kada ka ɓata.", 'hand', 'elder', 'Big crowd: hold Malam Garba\'s hand so you don\'t get lost.', "Grande foule : tiens la main de Malam Garba pour ne pas te perdre.")),
    (19, m(None, 'What day comes after Litinin?', 'Quel jour vient après Litinin ?', 'Talata', ['Talata', 'Lahadi', "Juma'a", 'Asabar'])),
], [A1, A2, A3, A4])

A7 = boss('ha-k5a7-',
          m(None, 'The market test. A seller asks ₦100 for a cap worth ₦40. You say:', "L'épreuve du marché. Un vendeur demande 100 ₦ pour un bonnet à 40 ₦. Tu dis :",
            'Ya yi tsada, rage mini', ['Ya yi tsada, rage mini', 'Madalla, karɓa', 'Barka da zuwa', 'Amin'], talk=talk('elder', 'Naira ɗari ne.', False, 'Kai!')),
          m(None, 'The sellers laugh: "Kai ɗan kasuwa ne!" What are you?', 'Les vendeurs rient : « Kai ɗan kasuwa ne ! » Que es-tu ?', 'A real child of the market',
            ['A real child of the market', 'A lost child', 'A rich chief', 'A new teacher'], ['Un vrai enfant du marché', 'Un enfant perdu', 'Un chef riche', 'Un nouvel enseignant'],
            ex='"Ɗan kasuwa" = child of the market, a trader: you know the market now!', exf="« Ɗan kasuwa » = enfant du marché, commerçant : tu connais le marché maintenant !",
            talk=talk('woman', 'Kai ɗan kasuwa ne!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('ha-k5a-1', 'Kasuwa: the cloth stall', "Kasuwa : l'étal de tissus", A1),
      ('ha-k5a-2', 'Kwanakin mako: days of the week', 'Kwanakin mako : les jours de la semaine', A2),
      ('ha-k5a-3', 'Rage mini: bargaining', 'Rage mini : marchander', A3),
      ('ha-k5a-4', 'Jiki: the body', 'Jiki : le corps', A4),
      ('ha-k5a-5', 'Revision: the market chest', 'Révision : le coffre du marché', A5),
      ('ha-k5a-6', 'Ranar kasuwa: a day at the kasuwa', 'Ranar kasuwa : une journée au kasuwa', A6),
      ('ha-k5a-7', 'Jarrabawar kasuwa: the market test', "Jarrabawar kasuwa : l'épreuve du marché", A7)]

# ══ Section 2: health ═════════════════════════════════════════════════════════════════════════════════════════
A = 'ha-k5b1-'
B1 = topic(A, [
    ('Ba ni da lafiya', "I'm not well", 'Je ne vais pas bien', '"Ba ni da lafiya" = I do not have health.', "« Ba ni da lafiya » = je n'ai pas la santé."),
    ('Na warke', "I'm well again", 'Je suis guéri', None, None),
    ('Rashin lafiya', 'Illness', 'Maladie', '"Rashin lafiya" = lack of health.', "« Rashin lafiya » = manque de santé."),
    ('Zazzaɓi', 'Fever', 'Fièvre', None, None),
    ('Sauro', 'Mosquito', 'Moustique', None, None),
    ('Huta', 'Rest', 'Se reposer', None, None),
], [
    (1, m(None, 'Musa looks weak. He says "Ba ni da lafiya." What is wrong?', "Musa a l'air faible. Il dit « Ba ni da lafiya. » Qu'est-ce qui ne va pas ?", "He isn't well",
          ["He isn't well", 'He is hungry', 'He is late', 'He is happy'], ['Il ne va pas bien', 'Il a faim', 'Il est en retard', 'Il est content'],
          talk=talk('ugo', 'Ba ni da lafiya...', False, 'Na gode.'))),
    (5, m(None, 'What do you tell him?', 'Que lui dis-tu ?', 'Sannu! Je ka huta.', ['Sannu! Je ka huta.', 'Yaya ciniki?', 'Sai an jima!', 'Mu yi rawa!'],
          ex='"Sannu" = sorry for your trouble; "je ka huta" = go and rest.', exf="« Sannu » = courage ; « je ka huta » = va te reposer.")),
    (9, body(None, 'Taɓa kanka: yana da zafi?', 'head', 'woman', 'Feel your head: is it hot? A hot head can mean zazzaɓi (fever).', "Touche ta tête : est-elle chaude ? Une tête chaude peut vouloir dire zazzaɓi (fièvre).")),
    (13, m(None, 'Sauro (mosquitoes) bring zazzaɓin cizon sauro. What is it?', 'Les sauro (moustiques) apportent le zazzaɓin cizon sauro. Qu\'est-ce que c\'est ?', 'Malaria fever',
           ['Malaria fever', 'A cold drink', 'A market day', 'A drum'], ['La fièvre du paludisme', 'Une boisson fraîche', 'Un jour de marché', 'Un tambour'],
           ex='"Zazzaɓin cizon sauro" = the fever of the mosquito bite: malaria. Sleep under a net!', exf="« Zazzaɓin cizon sauro » = la fièvre de la piqûre de moustique : le paludisme. Dors sous une moustiquaire !")),
    (17, m(None, 'Three days later Musa smiles: "Na warke!" How is he?', 'Trois jours plus tard Musa sourit : « Na warke ! » Comment va-t-il ?', 'Well again',
           ['Well again', 'Still ill', 'Very tired', 'Lost'], ['Guéri', 'Toujours malade', 'Très fatigué', 'Perdu'], talk=talk('ugo', 'Na warke!', True, 'Alhamdulillahi!'))),
])

A = 'ha-k5b2-'
B2 = topic(A, [
    ('Ciwo', 'Pain, sickness', 'Douleur, mal', None, None),
    ('Ciwon kai', 'Headache', 'Mal de tête', '"Ciwon kai" = pain of the head.', "« Ciwon kai » = douleur de la tête."),
    ('Ciwon ciki', 'Stomach ache', 'Mal de ventre', None, None),
    ('Ina yake ciwo?', 'Where does it hurt?', 'Où as-tu mal ?', None, None),
    ('Haƙori', 'Tooth', 'Dent', None, None),
    ('Maƙogwaro', 'Throat', 'Gorge', None, None),
], [
    (1, m(None, 'Amina asks you a question at the clinic. What does she want to know?', 'Amina te pose une question au dispensaire. Que veut-elle savoir ?', 'Where it hurts',
          ['Where it hurts', 'Your name', 'Your age', 'The price'], ['Où tu as mal', 'Ton nom', 'Ton âge', 'Le prix'], talk=talk('woman', 'Ina yake ciwo?'))),
    (4, body(None, 'Kanka yana ciwo? Taɓa shi.', 'head', 'woman', '"Kaina yana ciwo" = my head hurts.', "« Kaina yana ciwo » = j'ai mal à la tête.")),
    (7, body(None, 'Cikinka yana ciwo? Nuna mini.', 'belly', 'woman', '"Ciki" = belly.', "« Ciki » = ventre.")),
    (10, body(None, 'Kunnenka yana ciwo? Taɓa shi.', 'ear', 'elder', 'Show the sore ear.', "Montre l'oreille qui fait mal.")),
    (13, m(None, 'Your tooth hurts. What do you say?', 'Ta dent te fait mal. Que dis-tu ?', 'Haƙorina yana ciwo', ['Haƙorina yana ciwo', 'Ƙafata tana ciwo', 'Ina jin yunwa', 'Na gaji'])),
    (16, body(None, 'Ƙafarka tana ciwo? Taɓa ta.', 'leg', 'ugo', 'Musa fell playing ball: show your sore leg. "Ƙafa" is feminine: "tana", "ta".', "Musa est tombé en jouant : montre ta jambe. « Ƙafa » est féminin : « tana », « ta ».")),
    (19, m(None, 'Your throat is sore. Which word do you need?', 'Tu as mal à la gorge. Quel mot te faut-il ?', 'Maƙogwaro', ['Maƙogwaro', 'Haƙori', 'Kunne', 'Hanci'])),
])

A = 'ha-k5b3-'
B3 = topic(A, [
    ('Asibiti', 'Hospital, clinic', 'Hôpital, dispensaire', None, None),
    ('Likita', 'Doctor', 'Médecin', None, None),
    ('Nas', 'Nurse', 'Infirmière', None, None),
    ('Magani', 'Medicine', 'Médicament', None, None),
    ('Sha', 'Drink, take (medicine)', 'Boire, prendre (un médicament)', '"Sha" = drink; you "drink" medicine: sha magani.', "« Sha » = boire ; on « boit » le médicament : sha magani."),
    ('Sau biyu a rana', 'Twice a day', 'Deux fois par jour', '"Sau" = times, "a rana" = in a day.', "« Sau » = fois, « a rana » = par jour."),
], [
    (1, road(None, 'Asibiti yana dama.', 'right', 'Take Musa to the clinic: it is on the right.', "Emmène Musa au dispensaire : c'est à droite.")),
    (5, m(None, 'The nurse says "Ku zauna, likita yana zuwa." What happens?', "L'infirmière dit « Ku zauna, likita yana zuwa. » Que se passe-t-il ?", 'Sit, the doctor is coming',
          ['Sit, the doctor is coming', 'Go home now', 'Pay first', 'The doctor is gone'], ['Asseyez-vous, le médecin arrive', 'Rentrez maintenant', "Payez d'abord", 'Le médecin est parti'],
          talk=talk('woman', 'Ku zauna, likita yana zuwa.'))),
    (9, m(None, 'The doctor: "Sha maganin nan sau biyu a rana." How often?', 'Le médecin : « Sha maganin nan sau biyu a rana. » Combien de fois ?', 'Twice a day',
          ['Twice a day', 'Once a week', 'Never', 'Ten times a day'], ['Deux fois par jour', 'Une fois par semaine', 'Jamais', 'Dix fois par jour'],
          talk=talk('elder', 'Sha maganin nan sau biyu a rana.'))),
    (13, pay(None, "Kuɗin magani naira arba'in ne.", 40, 'woman', 'Pay ₦40 for the medicine.', "Paie 40 ₦ pour le médicament.")),
    (17, ty(None, 'Type "medicine" in Hausa.', 'Écris « médicament » en haoussa.', 'Magani')),
])

A = 'ha-k5b4-'
B4 = topic(A, [
    ('Lafiya', 'Health', 'Santé', None, None),
    ('Allah ya ƙara sauƙi', 'Get well soon', 'Prompt rétablissement', '"Allah ya ƙara sauƙi" = may God add relief: said to someone who is ill.',
     "« Allah ya ƙara sauƙi » = que Dieu ajoute du soulagement : on le dit à un malade."),
    ('Amin', 'Amen', 'Amen', None, None),
    ('Lafiya uwar jiki', 'Health is the mother of the body', 'La santé est la mère du corps', '"Lafiya uwar jiki" = health is the mother of the body: a favourite Hausa saying.',
     "« Lafiya uwar jiki » = la santé est la mère du corps : un dicton haoussa aimé."),
    ('Wanke', 'Wash', 'Laver', None, None),
    ('Tsabta', 'Cleanliness', 'Propreté', None, None),
], [
    (1, m(None, 'Malam Garba visits sick Musa: "Allah ya ƙara sauƙi." What does Musa answer?', 'Malam Garba rend visite à Musa malade : « Allah ya ƙara sauƙi. » Que répond Musa ?',
          'Amin', ['Amin', "A'a", 'Babu', 'Ya ƙare'], talk=talk('elder', 'Allah ya ƙara sauƙi.', False, 'Amin!'))),
    (5, m(None, 'What does "Lafiya uwar jiki" teach?', 'Que nous apprend « Lafiya uwar jiki » ?', 'Health comes first', ['Health comes first', 'Money is everything', 'Eat a lot', 'Sleep late'],
          ['La santé passe avant tout', "L'argent est tout", 'Mange beaucoup', 'Couche-toi tard'])),
    (9, body(None, 'Wanke hannunka kafin ka ci abinci.', 'hand', 'woman', '"Kafin ka ci abinci" = before you eat. Wash your hands!', "« Kafin ka ci abinci » = avant de manger. Lave-toi les mains !")),
    (13, m(None, 'Keeping clean is called...', 'Être propre se dit...', 'Tsabta', ['Tsabta', 'Zafi', 'Tsada', 'Nauyi'])),
    (17, m(None, 'Amina is well again: "Na warke!" What do you say?', 'Amina est guérie : « Na warke ! » Que dis-tu ?', 'Alhamdulillahi!',
           ['Alhamdulillahi!', 'Yaya ciniki?', 'Yi haƙuri!', 'Sai an jima!'],
           ex='"Alhamdulillahi" = praise be to God: said for good news.', exf="« Alhamdulillahi » = louange à Dieu : pour une bonne nouvelle.", talk=talk('woman', 'Na warke!', True, 'Na gode!'))),
])

B5 = revision('ha-k5b5-', [B1, B2, B3, B4])

B6 = day('ha-k5b6-', [
    (1, m(None, 'Morning. Amina: "Ba ni da lafiya, kaina yana ciwo." What is wrong?', "Le matin. Amina : « Ba ni da lafiya, kaina yana ciwo. » Qu'est-ce qui ne va pas ?", 'She has a headache',
          ['She has a headache', 'She is hungry', 'She lost her bag', 'She is late'], ['Elle a mal à la tête', 'Elle a faim', 'Elle a perdu son sac', 'Elle est en retard'],
          talk=talk('woman', 'Ba ni da lafiya, kaina yana ciwo.', False, 'Na gode.'))),
    (4, road(None, 'Mu je asibiti. Ka wuce gaba.', 'straight', 'Go straight to the clinic.', "Va tout droit au dispensaire.")),
    (7, body(None, 'Taɓa kanka, ɗana.', 'head', 'elder', 'The doctor checks: touch your head.', "Le médecin vérifie : touche ta tête.")),
    (10, body(None, 'Buɗe bakinka.', 'mouth', 'elder', '"Buɗe bakinka" = open your mouth.', "« Buɗe bakinka » = ouvre la bouche.")),
    (13, pay(None, 'Magani naira talatin ne.', 30, 'woman', 'Pay for the medicine.', "Paie le médicament.")),
    (16, m(None, 'The doctor says "Je ki huta." What should Amina do?', 'Le médecin dit « Je ki huta. » Que doit faire Amina ?', 'Rest', ['Rest', 'Dance', 'Go to the market', 'Cook'],
           ['Se reposer', 'Danser', 'Aller au marché', 'Cuisiner'], ex='"Je ki huta" = go and rest (to a girl: ki).', exf="« Je ki huta » = va te reposer (à une fille : ki).")),
    (19, m(None, 'Evening: Amina feels better. What does she say?', 'Le soir : Amina va mieux. Que dit-elle ?', 'Na warke!', ['Na warke!', 'Ba ni da lafiya!', 'Kaina yana ciwo!', 'Ina jin yunwa!'])),
], [B1, B2, B3, B4])

B7 = boss('ha-k5b7-',
          m(None, 'The health test. The nurse asks "Ina yake ciwo?" Your belly hurts.', "L'épreuve. L'infirmière demande « Ina yake ciwo ? » Tu as mal au ventre.", 'Cikina yana ciwo',
            ['Cikina yana ciwo', 'Kaina yana ciwo', 'Ƙafata tana ciwo', 'Ina jin yunwa'], talk=talk('woman', 'Ina yake ciwo?', False, 'Sannu!')),
          m(None, 'The doctor smiles: "Lafiya uwar jiki!" Health is the mother of the...', 'Le médecin sourit : « Lafiya uwar jiki ! » La santé est la mère du...', 'Body',
            ['Body', 'Drum', 'Market', 'Song'], ['Corps', 'Tambour', 'Marché', 'Chant'], talk=talk('elder', 'Lafiya uwar jiki!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('ha-k5b-1', 'Ba ni da lafiya: feeling ill', 'Ba ni da lafiya : être malade', B1),
      ('ha-k5b-2', 'Ina yake ciwo? Where it hurts', 'Ina yake ciwo ? Où as-tu mal', B2),
      ('ha-k5b-3', 'Asibiti: at the clinic', 'Asibiti : au dispensaire', B3),
      ('ha-k5b-4', 'Lafiya: staying well', 'Lafiya : rester en bonne santé', B4),
      ('ha-k5b-5', 'Revision: the health chest', 'Révision : le coffre de la santé', B5),
      ('ha-k5b-6', 'Ranar rashin lafiya: a sick day', 'Ranar rashin lafiya : un jour de maladie', B6),
      ('ha-k5b-7', 'Jarrabawar lafiya: the health test', "Jarrabawar lafiya : l'épreuve de la santé", B7)]

# ══ Section 3: getting around ═════════════════════════════════════════════════════════════════════════════════
A = 'ha-k5c1-'
C1 = topic(A, [
    ('Mota', 'Car, vehicle', 'Voiture, véhicule', None, None),
    ('Achaba', 'Motorbike taxi', 'Moto-taxi', None, None),
    ('Keke napep', 'Tricycle taxi', 'Tricycle-taxi', '"Keke napep" = the three-wheeled taxi, named after a government scheme (NAPEP).', "« Keke napep » = le taxi à trois roues, d'après un programme du gouvernement (NAPEP)."),
    ('Keke', 'Bicycle', 'Vélo', None, None),
    ('Bas', 'Bus', 'Bus', None, None),
    ('Doki', 'Horse', 'Cheval', None, None),
    ('Raƙumi', 'Camel', 'Chameau', None, None),
], [
    (1, m(None, 'Musa is late for the kasuwa. What does he take to beat the traffic?', 'Musa est en retard pour le kasuwa. Que prend-il pour éviter les bouchons ?', 'Achaba',
          ['Achaba', 'Jaka', 'Tukunya', 'Hula'], ex='Achaba = a motorbike taxi, fast in traffic.', exf="Achaba = une moto-taxi, rapide dans les bouchons.")),
    (5, m(None, 'The three-wheeled taxi is called...', "Le taxi à trois roues s'appelle...", 'Keke napep', ['Keke napep', 'Doki', 'Mota', 'Achaba'])),
    (9, road(None, 'Tashar mota tana hagu.', 'left', '"Tashar mota" = the motor park, bus station: on the left.', "« Tashar mota » = la gare routière : à gauche.")),
    (13, m(None, 'Amina: "Zan tafi da ƙafa." How is she going?', 'Amina : « Zan tafi da ƙafa. » Comment y va-t-elle ?', 'On foot', ['On foot', 'By car', 'By bus', 'By motorbike'],
           ['À pied', 'En voiture', 'En bus', 'En moto'], talk=talk('woman', 'Zan tafi da ƙafa.'))),
    (17, m(None, 'At the Durbar, the horsemen ride...', 'Au Durbar, les cavaliers montent des...', 'Dawakai (horses)', ['Dawakai (horses)', 'Achaba', 'Bas', 'Keke'],
           ['Dawakai (chevaux)', 'Achaba', 'Bus', 'Vélos'], ex='"Doki" = horse, plural "dawakai". In the far north, traders also travelled with raƙumi (camels).',
           exf="« Doki » = cheval, pluriel « dawakai ». Dans le grand nord, les marchands voyageaient aussi à raƙumi (chameau).")),
])

A = 'ha-k5c2-'
C2 = topic(A, [
    ('Nisa', 'Distance, far', 'Distance, loin', None, None),
    ('Kusa', 'Near', 'Près', None, None),
    ('Hanya', 'Road, way', 'Route, chemin', None, None),
    ('Dama', 'Right', 'Droite', None, None),
    ('Hagu', 'Left', 'Gauche', None, None),
    ('Gaba', 'Straight on', 'Tout droit', None, None),
], [
    (1, m(None, 'A visitor asks "Kasuwa tana da nisa?" The market is close. You say:', 'Un visiteur demande « Kasuwa tana da nisa ? » Le marché est proche. Tu dis :', "A'a, tana kusa",
          ["A'a, tana kusa", 'Ee, tana da nisa sosai', 'Babu', 'Ya yi tsada'], talk=talk('elder', 'Kasuwa tana da nisa?', False, 'Na gode!'))),
    (4, road(None, 'Kasuwa tana kusa, ka wuce gaba.', 'straight', 'Straight on to the market.', "Tout droit vers le marché.")),
    (7, road(None, 'Makaranta tana dama.', 'right', 'School: right.', "L'école : à droite.")),
    (10, road(None, 'Gida yana hagu.', 'left', 'Home: left.', "La maison : à gauche.")),
    (13, m(None, 'Kano is far from Lagos. Which word?', 'Kano est loin de Lagos. Quel mot ?', 'Nisa', ['Nisa', 'Kusa', 'Gaba', 'Zafi'])),
    (16, road(None, "A'a, ba wannan hanya ba ce. Ka koma baya.", 'back', '"Ba wannan hanya ba ce" = it is not this road.', "« Ba wannan hanya ba ce » = ce n'est pas cette route.")),
])

A = 'ha-k5c3-'
C3 = topic(A, [
    ('Tsaya', 'Stop', 'Arrête', None, None),
    ('Jira ni', 'Wait for me', 'Attends-moi', None, None),
    ('Kuɗin mota', 'Fare', 'Prix du trajet', '"Kuɗin mota" = money of the vehicle: the fare.', "« Kuɗin mota » = l'argent du véhicule : le prix du trajet."),
    ('Sauka', 'Get off', 'Descendre', None, None),
    ('Shiga', 'Get in, enter', 'Monter, entrer', None, None),
    ('Da sauri', 'Quickly', 'Vite', None, None),
], [
    (1, m(None, 'You want the achaba to stop. What do you shout?', "Tu veux que la moto s'arrête. Que cries-tu ?", 'Tsaya!', ['Tsaya!', 'Tafi!', 'Yi rawa!', 'Zo!'])),
    (5, m(None, 'Musa runs for the bus: "Don Allah, ku jira ni!" What does he want?', 'Musa court vers le bus : « Don Allah, ku jira ni ! » Que veut-il ?', 'Wait for me!',
          ['Wait for me!', 'Go faster!', 'Get off!', 'Turn left!'], ['Attendez-moi !', 'Plus vite !', 'Descendez !', 'Tournez à gauche !'], talk=talk('ugo', 'Don Allah, ku jira ni!'))),
    (9, m(None, 'The driver asks "Ina kuɗin mota?" What does he want?', 'Le chauffeur demande « Ina kuɗin mota ? » Que veut-il ?', 'The fare', ['The fare', 'Your name', 'The time', 'A seat'],
          ['Le prix du trajet', 'Ton nom', "L'heure", 'Une place'])),
    (13, pay(None, 'Kuɗin mota naira ashirin ne.', 20, 'ugo', 'Pay the ₦20 fare.', "Paie le trajet de 20 ₦.")),
    (17, m(None, 'You are at the market. Tell the driver you get off here.', 'Tu es au marché. Dis au chauffeur que tu descends ici.', 'Zan sauka nan',
           ['Zan sauka nan', 'Zan shiga', 'Ka tafi da sauri', 'Babu'])),
])

A = 'ha-k5c4-'
C4 = topic(A, [
    ('Tafiya', 'Journey, trip; walking', 'Voyage ; marche', None, None),
    ('A sauka lafiya', 'Safe journey', 'Bon voyage', '"A sauka lafiya" = may you get down (arrive) in health: safe journey!', "« A sauka lafiya » = puisses-tu descendre (arriver) en bonne santé : bon voyage !"),
    ('Barka da dawowa', 'Welcome back', 'Bon retour', None, None),
    ('Ina hanya?', 'How was the road?', 'Comment était la route ?', '"Ina hanya?" = how is the road? Asked to someone back from a trip.', "« Ina hanya ? » = comment est la route ? On le demande au retour d'un voyage."),
    ('Gari', 'Town', 'Ville', None, None),
    ('Dawo', 'Come back, return', 'Revenir', None, None),
], [
    (1, m(None, 'Amina is going to Kano by bus. What do you say?', 'Amina part pour Kano en bus. Que lui dis-tu ?', 'A sauka lafiya!',
          ['A sauka lafiya!', 'Barka da dawowa!', 'Sannu!', 'Babu!'], talk=talk('woman', 'Zan tafi Kano!', True, 'Amin, na gode!'))),
    (5, m(None, 'She comes back a week later. What do you say now?', 'Elle revient une semaine plus tard. Que dis-tu maintenant ?', 'Barka da dawowa!',
          ['Barka da dawowa!', 'A sauka lafiya!', 'Sai an jima!', 'Barka da yamma!'])),
    (9, m(None, 'Then you ask about her trip: "Ina hanya?" What does she answer?', 'Puis tu demandes son voyage : « Ina hanya ? » Que répond-elle ?', 'Lafiya lau',
          ['Lafiya lau', 'Ya yi tsada', 'Babu', 'Ina jin yunwa'], talk=talk('woman', 'Lafiya lau!', True))),
    (13, road(None, 'Na dawo! Gida yana hagu.', 'left', 'Walk Amina home: left.', "Raccompagne Amina : à gauche.")),
    (17, m(None, 'What does "tafiya" mean here: "Tafiya ta yi daɗi"?', 'Que veut dire « tafiya » ici : « Tafiya ta yi daɗi » ?', 'The journey',
           ['The journey', 'The bus', 'The fare', 'The town'], ['Le voyage', 'Le bus', 'Le trajet', 'La ville'], ex='"Ta yi daɗi" = it was pleasant.', exf="« Ta yi daɗi » = il était agréable.")),
])

C5 = revision('ha-k5c5-', [C1, C2, C3, C4])

C6 = day('ha-k5c6-', [
    (1, m(None, 'You go with Musa to the big kasuwa across town. It is far. What do you take?', "Tu vas avec Musa au grand kasuwa de l'autre côté de la ville. C'est loin. Que prends-tu ?",
          'Keke napep', ['Keke napep', 'Da ƙafa', 'Jaka', 'Tukunya'])),
    (4, road(None, 'Tashar mota tana dama.', 'right', 'The motor park is on the right.', "La gare routière est à droite.")),
    (7, m(None, 'The bus is leaving! Musa shouts:', 'Le bus part ! Musa crie :', 'Ku jira mu!', ['Ku jira mu!', 'Ku tafi da sauri!', 'Ku sauka!', 'Na gode!'],
          ex='"Jira mu" = wait for us.', exf="« Jira mu » = attendez-nous.")),
    (10, pay(None, "Kuɗin motarmu naira arba'in ne.", 40, 'ugo', 'Two fares: ₦40.', "Deux trajets : 40 ₦.")),
    (13, m(None, 'At the market gate, tell the driver:', 'À la porte du marché, dis au chauffeur :', 'Zan sauka nan', ['Zan sauka nan', 'Zan shiga', 'Barka da zuwa', 'Tana da nisa'])),
    (16, cloth(None, 'Yaya ciniki? Ina son hula.', 'okpu', 'ugo', ['bag', 'uwe', 'shoes'], 'Musa buys a cap.', "Musa achète un bonnet.")),
    (19, m(None, 'Back home, Inna greets you:', 'De retour, Inna vous accueille :', 'Barka da dawowa!', ['Barka da dawowa!', 'A sauka lafiya!', 'Yaya ciniki?', 'Rage mini!'])),
], [C1, C2, C3, C4])

C7 = boss('ha-k5c7-',
          m(None, 'The travel test. The achaba driver goes too far. You shout:', "L'épreuve du voyage. Le conducteur de moto va trop loin. Tu cries :", 'Tsaya! Zan sauka.',
            ['Tsaya! Zan sauka.', 'Ka tafi da sauri!', 'Barka da zuwa!', 'A sauka lafiya!'], talk=talk('ugo', 'Jarrabawa ce!', False, 'Madalla!')),
          m(None, 'Malam Garba: "Ka san garin nan sosai!" What do you know?', 'Malam Garba : « Ka san garin nan sosai ! » Que connais-tu ?', 'This town, well',
            ['This town, well', 'Every proverb', 'Every song', 'Every price'], ['Bien cette ville', 'Tous les proverbes', 'Toutes les chansons', 'Tous les prix'],
            ex='"Ka san" = you know, "garin nan" = this town.', exf="« Ka san » = tu connais, « garin nan » = cette ville.", talk=talk('elder', 'Ka san garin nan sosai!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('ha-k5c-1', 'Mota da achaba: ways to travel', 'Mota da achaba : les moyens de transport', C1),
      ('ha-k5c-2', 'Nisa da kusa: far and near', 'Nisa da kusa : loin et près', C2),
      ('ha-k5c-3', 'Tsaya! On the bus', 'Tsaya ! Dans le bus', C3),
      ('ha-k5c-4', 'A sauka lafiya: a safe journey', 'A sauka lafiya : bon voyage', C4),
      ('ha-k5c-5', 'Revision: the travel chest', 'Révision : le coffre du voyage', C5),
      ('ha-k5c-6', 'Zuwa babbar kasuwa: to the big market', 'Zuwa babbar kasuwa : au grand marché', C6),
      ('ha-k5c-7', 'Jarrabawar tafiya: the travel test', "Jarrabawar tafiya : l'épreuve du voyage", C7)]

if __name__ == '__main__':
    hk.write(START, END, 5, {1: S1, 2: S2, 3: S3})
