"""Swahili stage 5, Sokoni (the market): 3 sections x 7 lessons (12/13, notes/swahili-plan.md).
  1 At the market (kanga / kitenge / kikoi at the cloth stall, days of the week counted from Saturday, bargaining, the body)
  2 Health (Ninaumwa, where it hurts on your own character, the hospitali + daktari + dawa, Pole / Upone haraka)
  3 Getting around (daladala / matatu, bodaboda, bajaji, punda in Lamu, jahazi (dhow); near / far, Shusha hapa, nauli, Safari njema)
Scenes: cloth stall, body (the learner's avatar), crossroads, shop (paying). Run AFTER swahili_stage4.py:
  python art/lessons/swahili_stage5.py      (every line needs native review)
Body commands fit anyone: "Gusa kichwa chako" (touch your head); Swahili has no boy / girl forms."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('sk', HERE / 'swahili_kit.py')
sk = importlib.util.module_from_spec(spec); spec.loader.exec_module(sk)
spec4 = importlib.util.spec_from_file_location('s4', HERE / 'swahili_stage4.py')
s4 = importlib.util.module_from_spec(spec4); spec4.loader.exec_module(s4)
m, ty, talk, road, act, WHO = sk.m, sk.ty, sk.talk, sk.road, sk.act, sk.WHO
topic, day, revision, boss = sk.topic, sk.day, sk.revision, sk.boss
cloth, pay, shop = s4.cloth, s4.pay, s4.shop
START, END = '  // >>> stage-5 (art/lessons/swahili_stage5.py)', '  // <<< stage-5'

# labels must match BODY_PARTS in src/features/lessons/BodyScene.tsx (same as hausa_stage5.py)
BP = {'head': ('Head', 'Tête'), 'eye': ('Eyes', 'Yeux'), 'nose': ('Nose', 'Nez'), 'mouth': ('Mouth', 'Bouche'), 'ear': ('Ear', 'Oreille'),
      'hand': ('Hand', 'Main'), 'belly': ('Belly', 'Ventre'), 'leg': ('Leg and foot', 'Jambe et pied')}


def body(i, line, goal, npc, ex, exf):
    others = [k for k in BP if k != goal][:3]
    keys = sorted([goal] + others, key=list(BP).index)
    return m(i, f'Do what {WHO[npc]} says: "{line}"', f'Fais ce que dit {WHO[npc]} : « {line} »', BP[goal][0],
             [BP[k][0] for k in keys], [BP[k][1] for k in keys], BP[goal][1], ex, exf,
             act={'scene': 'body', 'line': line, 'npc': npc})


# ══ Section 1: at the market ══════════════════════════════════════════════════════════════════════════════════
A = 'sw-k5a1-'
A1 = topic(A, [
    ('Soko', 'Market', 'Marché', None, None),
    ('Kitenge', 'Wax-print cloth', 'Pagne wax', '"Kitenge" = the thick wax-print cloth for dresses and shirts.', "« Kitenge » = le tissu wax épais pour robes et chemises."),
    ('Kikoi', 'Striped wrap', 'Pagne rayé', '"Kikoi" = the striped cotton wrap men wear on the coast.', "« Kikoi » = le pagne rayé en coton des hommes de la côte."),
    ('Kanzu', 'Long white robe', 'Longue robe blanche', '"Kanzu" = the long white robe men wear, often with a kofia cap.', "« Kanzu » = la longue robe blanche des hommes, souvent avec une kofia."),
    ('Muuzaji', 'Seller', 'Vendeur', None, None),
    ('Jina la kanga', 'The kanga saying', 'Le dicton du kanga', None, None),
], [
    (1, cloth(None, 'Karibu sokoni! Nipe kanga.', 'akwa', 'woman', ['okpu', 'shoes', 'ichafu'], '"Sokoni" = at the market.', "« Sokoni » = au marché.")),
    (4, cloth(None, 'Nataka kofia ya kanzu.', 'okpu', 'elder', ['akwa', 'shoes', 'bag'], 'The elder wants a kofia to wear with his kanzu.', "L'ancien veut une kofia pour sa kanzu.")),
    (8, m(None, 'Mzee Bakari wears a long white robe to the mosque on Friday. What is it?', "Mzee Bakari porte une longue robe blanche à la mosquée le vendredi. Qu'est-ce que c'est ?", 'Kanzu',
          ['Kanzu', 'Kitenge', 'Kanga', 'Kilemba'])),
    (12, cloth(None, 'Shati la kitenge, tafadhali.', 'uwe', 'ugo', ['akwa', 'okpu', 'bag'], 'A kitenge shirt.', "Une chemise en kitenge.")),
    (16, m(None, 'Zawadi reads her kanga: "Akipenda chongo huita kengeza." What is she reading?', 'Zawadi lit sa kanga : « Akipenda chongo huita kengeza. » Que lit-elle ?', 'The saying on the cloth',
           ['The saying on the cloth', 'The price', 'A shop sign', 'Her name'], ['Le dicton sur le tissu', 'Le prix', 'Une enseigne', 'Son nom'],
           ex='That saying means "love makes a one-eyed person look just squinting": love does not see faults.', exf="Ce dicton veut dire : l'amour ne voit pas les défauts.")),
    (19, cloth(None, 'Asante! Chukua pesa.', 'money', 'woman', ['akwa', 'okpu', 'shoes'], 'Take the money.', "Prends l'argent.")),
])

A = 'sw-k5a2-'
A2 = topic(A, [
    ('Jumamosi', 'Saturday', 'Samedi', '"Juma-mosi" = week-one: the Swahili week starts on Saturday!', "« Juma-mosi » = semaine-un : la semaine swahili commence le samedi !"),
    ('Jumapili', 'Sunday', 'Dimanche', '"Juma-pili" = week-two.', "« Juma-pili » = semaine-deux."),
    ('Jumatatu', 'Monday', 'Lundi', None, None),
    ('Jumanne', 'Tuesday', 'Mardi', None, None),
    ('Jumatano', 'Wednesday', 'Mercredi', None, None),
    ('Alhamisi', 'Thursday', 'Jeudi', '"Alhamisi" (from Arabic: the fifth day).', "« Alhamisi » (de l'arabe : le cinquième jour)."),
    ('Ijumaa', 'Friday', 'Vendredi', '"Ijumaa" = the day of gathering, for Friday prayers.', "« Ijumaa » = le jour du rassemblement, pour la prière du vendredi."),
], [
    (1, m(None, 'Why is Monday "Jumatatu" (week-three)?', 'Pourquoi lundi est-il « Jumatatu » (semaine-trois) ?', 'The week starts on Saturday',
          ['The week starts on Saturday', 'It is the third market', 'It is a mistake', 'Monday has three prayers'],
          ['La semaine commence le samedi', "C'est le troisième marché", "C'est une erreur", 'Le lundi a trois prières'],
          ex='Jumamosi (Sat) = 1, Jumapili (Sun) = 2, Jumatatu (Mon) = 3, Jumanne (Tue) = 4, Jumatano (Wed) = 5. Then Alhamisi and Ijumaa.',
          exf="Jumamosi (sam.) = 1, Jumapili (dim.) = 2, Jumatatu (lun.) = 3, Jumanne (mar.) = 4, Jumatano (mer.) = 5. Puis Alhamisi et Ijumaa.")),
    (5, m(None, 'Juma: "Leo ni Jumatano." What day is it?', 'Juma : « Leo ni Jumatano. » Quel jour sommes-nous ?', 'Wednesday', ['Wednesday', 'Friday', 'Monday', 'Saturday'],
          ['Mercredi', 'Vendredi', 'Lundi', 'Samedi'], talk=talk('ugo', 'Leo ni Jumatano.'))),
    (9, m(None, 'The big market is "kila Jumamosi". When?', 'Le grand marché est « kila Jumamosi ». Quand ?', 'Every Saturday', ['Every Saturday', 'Every Sunday', 'Every day', 'Once a year'],
          ['Chaque samedi', 'Chaque dimanche', 'Chaque jour', 'Une fois par an'], ex='"Kila" = every.', exf="« Kila » = chaque.")),
    (13, m(None, 'Today is Jumatatu. What is tomorrow?', "Aujourd'hui, c'est Jumatatu. Et demain ?", 'Jumanne', ['Jumanne', 'Jumapili', 'Ijumaa', 'Jumamosi'])),
    (17, m(None, 'Mzee Bakari goes to the mosque for the big prayer. Which day?', "Mzee Bakari va à la mosquée pour la grande prière. Quel jour ?", 'Ijumaa', ['Ijumaa', 'Jumatatu', 'Jumanne', 'Alhamisi'])),
])

A = 'sw-k5a3-'
A3 = topic(A, [
    ('Bei ya mwisho', 'Last price', 'Dernier prix', None, None),
    ('Kidogo', 'A little', 'Un peu', None, None),
    ('Nitakupa', "I'll give you", 'Je te donnerai', None, None),
    ('Elfu', 'Thousand', 'Mille', None, None),
    ('Mia', 'Hundred', 'Cent', None, None),
    ('Haiwezekani', "It's not possible", "Ce n'est pas possible", None, None),
], [
    (1, m(None, 'The seller asks 2000 for a kanga. Zawadi says "Punguza kidogo." What does she want?', 'Le vendeur demande 2000 pour une kanga. Zawadi dit « Punguza kidogo. » Que veut-elle ?',
          'A little lower', ['A little lower', 'A bigger one', 'Two kangas', 'Her money back'], ['Un peu moins cher', 'Une plus grande', 'Deux kangas', 'Être remboursée'],
          talk=talk('woman', 'Punguza kidogo, tafadhali.', False))),
    (5, m(None, 'Zawadi: "Nitakupa elfu moja na mia tano." How much does she offer?', 'Zawadi : « Nitakupa elfu moja na mia tano. » Combien propose-t-elle ?', '1500',
          ['1500', '1050', '150', '15000'], ['1500', '1050', '150', '15000'], ex='Elfu moja = 1000, mia tano = 500.', exf="Elfu moja = 1000, mia tano = 500.")),
    (9, m(None, 'The seller says "Haiwezekani! Bei ya mwisho elfu moja na mia nane." What is his last price?', 'Le vendeur dit « Haiwezekani ! Bei ya mwisho elfu moja na mia nane. » Quel est son dernier prix ?',
          '1800', ['1800', '1500', '2000', '800'], ['1800', '1500', '2000', '800'], talk=talk('elder', 'Haiwezekani! Bei ya mwisho elfu moja na mia nane.', False))),
    (13, m(None, 'Bargaining at a market is ...', 'Marchander au marché, c\'est ...', 'Normal and friendly', ['Normal and friendly', 'Very rude', 'Against the law', 'Only for elders'],
           ['Normal et amical', 'Très impoli', 'Interdit', 'Seulement pour les anciens'], ex='On the coast, bargaining with a smile is part of buying; fixed-price shops (duka) don\'t bargain much.',
           exf="Sur la côte, marchander en souriant fait partie de l'achat.")),
    (17, cloth(None, 'Sawa, elfu moja na mia sita. Chukua pesa.', 'money', 'woman', ['akwa', 'okpu', 'shoes'], 'Deal at 1600: take the money.', "Marché conclu à 1600 : prends l'argent.")),
])

A = 'sw-k5a4-'
A4 = topic(A, [
    ('Kichwa', 'Head', 'Tête', None, None),
    ('Macho', 'Eyes', 'Yeux', '"Jicho" = eye, "macho" = eyes.', "« Jicho » = œil, « macho » = yeux."),
    ('Pua', 'Nose', 'Nez', None, None),
    ('Mdomo', 'Mouth', 'Bouche', None, None),
    ('Sikio', 'Ear', 'Oreille', None, None),
    ('Mkono', 'Hand, arm', 'Main, bras', None, None),
    ('Mguu', 'Leg, foot', 'Jambe, pied', None, None),
], [
    (2, body(None, 'Gusa kichwa chako.', 'head', 'woman', '"Gusa" = touch, "kichwa chako" = your head.', "« Gusa » = touche, « kichwa chako » = ta tête.")),
    (5, body(None, 'Gusa macho yako.', 'eye', 'ugo', '"Macho" = eyes.', "« Macho » = yeux.")),
    (8, body(None, 'Gusa pua yako.', 'nose', 'woman', '"Pua" = nose.', "« Pua » = nez.")),
    (11, body(None, 'Gusa mdomo wako.', 'mouth', 'elder', '"Mdomo" = mouth.', "« Mdomo » = bouche.")),
    (14, body(None, 'Gusa sikio lako.', 'ear', 'ugo', '"Sikio" = ear.', "« Sikio » = oreille.")),
    (17, body(None, 'Nionyeshe mkono wako.', 'hand', 'woman', '"Nionyeshe" = show me. Mkono = hand.', "« Nionyeshe » = montre-moi. Mkono = main.")),
    (20, body(None, 'Gusa mguu wako.', 'leg', 'elder', '"Mguu" = leg and foot.', "« Mguu » = jambe et pied.")),
])

A5 = revision('sw-k5a5-', [A1, A2, A3, A4])

A6 = day('sw-k5a6-', [
    (1, m(None, 'Jumamosi: the big market. Mzee Bakari says "Twende sokoni!" Where?', 'Jumamosi : le grand marché. Mzee Bakari dit « Twende sokoni ! » Où ?', 'To the market',
          ['To the market', 'To school', 'Home', 'To the sea'], ['Au marché', "À l'école", 'À la maison', 'À la mer'], talk=talk('elder', 'Twende sokoni!', True))),
    (4, road(None, 'Soko liko mbele. Nenda moja kwa moja!', 'straight', 'The market: straight on.', "Le marché : tout droit.")),
    (7, cloth(None, 'Nipe kanga.', 'akwa', 'woman', ['okpu', 'shoes', 'ichafu'], 'A kanga.', "Une kanga.")),
    (10, m(None, 'The kanga is too dear. Zawadi:', 'La kanga est trop chère. Zawadi :', 'Punguza kidogo', ['Punguza kidogo', 'Imekwisha', 'Hodi', 'Lala salama'])),
    (13, cloth(None, 'Sawa. Chukua pesa.', 'money', 'woman', ['akwa', 'okpu', 'shoes'], 'Deal: take the money.', "Marché conclu : prends l'argent.")),
    (16, body(None, 'Watu wengi! Nionyeshe mkono wako, usipotee.', 'hand', 'elder', 'Big crowd: give the elder your hand so you don\'t get lost.', "Grande foule : donne la main à l'ancien pour ne pas te perdre.")),
    (19, road(None, 'Nyumbani ni kushoto.', 'left', 'Home: to the left.', "La maison : à gauche.")),
], [A1, A2, A3, A4])

A7 = boss('sw-k5a7-',
          m(None, 'The market test. The seller says "Bei ya mwisho." What does he mean?', "L'épreuve du marché. Le vendeur dit « Bei ya mwisho. » Que veut-il dire ?", 'That is my last price',
            ['That is my last price', 'It is sold out', 'Come back tomorrow', 'It is free'], ['C\'est mon dernier prix', "C'est épuisé", 'Reviens demain', "C'est gratuit"]),
          m(None, 'Mzee Bakari: "Sasa wewe ni mwenyeji wa soko!" What are you now?', 'Mzee Bakari : « Sasa wewe ni mwenyeji wa soko ! » Que es-tu maintenant ?', 'At home in the market',
            ['At home in the market', 'A guest in the market', 'Lost in the market', 'A thief in the market'], ['Chez toi au marché', 'Un invité au marché', 'Perdu au marché', 'Un voleur au marché'],
            ex='"Mwenyeji wa soko" = a local of the market: your new title!', exf="« Mwenyeji wa soko » = un habitué du marché : ton nouveau titre !",
            talk=talk('elder', 'Sasa wewe ni mwenyeji wa soko!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('sw-k5a-1', 'Sokoni: at the cloth stall', 'Sokoni : au stand de tissus', A1),
      ('sw-k5a-2', 'Siku za wiki: days of the week', 'Siku za wiki : les jours de la semaine', A2),
      ('sw-k5a-3', 'Punguza kidogo: bargaining', 'Punguza kidogo : marchander', A3),
      ('sw-k5a-4', 'Mwili: the body', 'Mwili : le corps', A4),
      ('sw-k5a-5', 'Revision: the market chest', 'Révision : le coffre du marché', A5),
      ('sw-k5a-6', 'Jumamosi sokoni: Saturday market', 'Jumamosi sokoni : le marché du samedi', A6),
      ('sw-k5a-7', 'Mtihani wa soko: the market test', "Mtihani wa soko : l'épreuve du marché", A7)]

# ══ Section 2: health ═════════════════════════════════════════════════════════════════════════════════════════
A = 'sw-k5b1-'
B1 = topic(A, [
    ('Ninaumwa', 'I am sick', 'Je suis malade', '"Ninaumwa" = I am hurting, I am sick.', "« Ninaumwa » = j'ai mal, je suis malade."),
    ('Homa', 'Fever', 'Fièvre', None, None),
    ('Mafua', 'A cold', 'Un rhume', None, None),
    ('Kikohozi', 'Cough', 'Toux', None, None),
    ('Mgonjwa', 'Sick person', 'Malade', None, None),
    ('Afya', 'Health', 'Santé', None, None),
], [
    (1, m(None, 'Juma looks pale: "Ninaumwa." How is he?', 'Juma a l\'air pâle : « Ninaumwa. » Comment va-t-il ?', 'He is sick', ['He is sick', 'He is hungry', 'He is happy', 'He is late'],
          ['Il est malade', 'Il a faim', 'Il est content', 'Il est en retard'], talk=talk('ugo', 'Ninaumwa.', False, 'Pole!'))),
    (5, m(None, 'What do you say to Juma?', 'Que dis-tu à Juma ?', 'Pole sana!', ['Pole sana!', 'Samahani!', 'Hongera!', 'Mambo!'], ex='"Pole" = I feel for you: right for someone who is sick.', exf="« Pole » = je compatis : juste pour un malade.")),
    (9, body(None, 'Gusa kichwa chako: kina joto?', 'head', 'woman', 'Feel your head: is it hot? A hot head can mean homa (fever).', "Touche ta tête : est-elle chaude ? Une tête chaude peut vouloir dire homa (fièvre).")),
    (13, m(None, 'Zawadi coughs and sneezes. She has ...', 'Zawadi tousse et éternue. Elle a ...', 'Mafua', ['Mafua', 'Afya', 'Homa kali', 'Furaha'])),
    (17, ty(None, 'Tell Zawadi: I am sick.', 'Dis à Zawadi : je suis malade.', 'Ninaumwa')),
])

A = 'sw-k5b2-'
B2 = topic(A, [
    ('Naumwa kichwa', 'I have a headache', "J'ai mal à la tête", '"Naumwa kichwa" = I hurt (in the) head.', "« Naumwa kichwa » = j'ai mal à la tête."),
    ('Tumbo', 'Belly', 'Ventre', None, None),
    ('Jino', 'Tooth', 'Dent', None, None),
    ('Inauma', 'It hurts', 'Ça fait mal', None, None),
    ('Wapi?', 'Where?', 'Où ?', None, None),
    ('Hapa', 'Here', 'Ici', None, None),
], [
    (1, m(None, 'Zawadi asks "Inauma wapi?" What does she want to know?', 'Zawadi demande « Inauma wapi ? » Que veut-elle savoir ?', 'Where it hurts',
          ['Where it hurts', 'What you ate', 'When you slept', 'Who you are'], ['Où ça fait mal', 'Ce que tu as mangé', 'Quand tu as dormi', 'Qui tu es'], talk=talk('woman', 'Pole! Inauma wapi?', False))),
    (4, body(None, 'Kichwa kinauma? Kiguse.', 'head', 'woman', '"Kichwa kinauma" = the head hurts. Kiguse = touch it.', "« Kichwa kinauma » = la tête fait mal. Kiguse = touche-la.")),
    (7, body(None, 'Tumbo linauma? Nionyeshe.', 'belly', 'woman', '"Tumbo" = belly.', "« Tumbo » = ventre.")),
    (10, body(None, 'Mguu unauma? Uguse.', 'leg', 'ugo', 'Juma fell: does your leg hurt?', "Juma est tombé : ta jambe fait mal ?")),
    (13, body(None, 'Sikio linauma? Liguse.', 'ear', 'elder', 'Earache?', "Mal à l'oreille ?")),
    (17, m(None, 'Hamisi holds his cheek: "Jino linauma!" What hurts?', 'Hamisi se tient la joue : « Jino linauma ! » Qu\'est-ce qui fait mal ?', 'A tooth',
           ['A tooth', 'His leg', 'His ear', 'His belly'], ['Une dent', 'Sa jambe', 'Son oreille', 'Son ventre'])),
])

A = 'sw-k5b3-'
B3 = topic(A, [
    ('Hospitali', 'Hospital', 'Hôpital', None, None),
    ('Daktari', 'Doctor', 'Médecin', None, None),
    ('Dawa', 'Medicine', 'Médicament', None, None),
    ('Muuguzi', 'Nurse', 'Infirmier', None, None),
    ('Pumzika', 'Rest', 'Repose-toi', None, None),
    ('Kunywa', 'Drink', 'Boire', None, None),
], [
    (1, road(None, 'Hospitali iko kulia.', 'right', 'The hospital is on the right.', "L'hôpital est à droite.")),
    (5, m(None, 'The daktari says "Kunywa dawa hii mara tatu kwa siku." How often?', 'Le médecin dit « Kunywa dawa hii mara tatu kwa siku. » Combien de fois ?', 'Three times a day',
          ['Three times a day', 'Once a week', 'Every hour', 'Never'], ['Trois fois par jour', 'Une fois par semaine', 'Chaque heure', 'Jamais'],
          ex='"Mara tatu" = three times, "kwa siku" = per day.', exf="« Mara tatu » = trois fois, « kwa siku » = par jour.")),
    (9, act(None, 'Kunywa maji mengi. Lete maji.', 'water', 'woman', ['sit', 'come', 'kola'], '"Maji mengi" = a lot of water.', "« Maji mengi » = beaucoup d'eau.")),
    (13, act(None, 'Pumzika. Kaa chini.', 'sit', 'elder', ['stand', 'come', 'water'], 'Rest: sit down.', "Repose-toi : assieds-toi.")),
    (17, m(None, 'Who helps the daktari at the hospital?', "Qui aide le médecin à l'hôpital ?", 'Muuguzi', ['Muuguzi', 'Mwalimu', 'Muuzaji', 'Mteja'])),
])

A = 'sw-k5b4-'
B4 = topic(A, [
    ('Upone haraka', 'Get well soon', 'Guéris vite', None, None),
    ('Nimepona', 'I am better', 'Je suis guéri', None, None),
    ('Mungu akuponye', 'May God heal you', 'Que Dieu te guérisse', None, None),
    ('Mzima', 'Well, healthy', 'En bonne santé', None, None),
    ('Bora', 'Better, best', 'Mieux, meilleur', None, None),
    ('Mali', 'Wealth', 'Richesse', None, None),
], [
    (1, m(None, 'Juma is sick at home. What do you say when you leave?', 'Juma est malade à la maison. Que dis-tu en partant ?', 'Upone haraka!',
          ['Upone haraka!', 'Hongera!', 'Lala salama!', 'Mambo!'], talk=talk('ugo', 'Asante kwa kuja.', False, 'Upone haraka!'))),
    (5, m(None, 'Mzee Bakari says "Mungu akuponye." What does he wish?', 'Mzee Bakari dit « Mungu akuponye. » Que souhaite-t-il ?', 'That God heals you',
          ['That God heals you', 'That you go home', 'That you eat', 'That you sleep'], ['Que Dieu te guérisse', 'Que tu rentres', 'Que tu manges', 'Que tu dormes'])),
    (9, m(None, 'Juma comes back: "Nimepona!" How is he?', 'Juma revient : « Nimepona ! » Comment va-t-il ?', 'Better now', ['Better now', 'Still sick', 'Very tired', 'Hungry'],
          ['Guéri', 'Toujours malade', 'Très fatigué', 'Affamé'], talk=talk('ugo', 'Nimepona! Mimi ni mzima.', True, 'Hongera!'))),
    (13, m(None, '"Afya ni bora kuliko mali." What does the proverb say?', '« Afya ni bora kuliko mali. » Que dit le proverbe ?', 'Health is better than wealth',
           ['Health is better than wealth', 'Money buys health', 'Eat more meat', 'Work every day'], ['La santé vaut mieux que la richesse', "L'argent achète la santé", 'Mange plus de viande', 'Travaille chaque jour'])),
    (17, act(None, 'Umepona! Cheza!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Hamisi is happy you are better: dance!', "Hamisi est content que tu ailles mieux : danse !")),
])

B5 = revision('sw-k5b5-', [B1, B2, B3, B4])

B6 = day('sw-k5b6-', [
    (1, m(None, 'Morning. You wake up hot and tired. You tell Mama:', 'Le matin. Tu te réveilles chaud et fatigué. Tu dis à Maman :', 'Ninaumwa', ['Ninaumwa', 'Nimepona', 'Nina njaa', 'Poa'])),
    (4, body(None, 'Gusa kichwa chako.', 'head', 'woman', 'Mama checks: feel your head.', "Maman vérifie : touche ta tête.")),
    (7, road(None, 'Hospitali iko kulia.', 'right', 'Go to the hospital: on the right.', "Va à l'hôpital : à droite.")),
    (10, body(None, 'Tumbo linauma? Nionyeshe.', 'belly', 'elder', 'The doctor asks where it hurts.', "Le médecin demande où ça fait mal.")),
    (13, m(None, 'The doctor gives you something to take. What is it?', 'Le médecin te donne quelque chose à prendre. Qu\'est-ce que c\'est ?', 'Dawa', ['Dawa', 'Kanga', 'Ugali', 'Kalamu'])),
    (16, act(None, 'Pumzika. Kaa chini.', 'sit', 'woman', ['stand', 'come', 'water'], 'Rest.', "Repose-toi.")),
    (19, m(None, 'Next day you feel fine. You tell Zawadi:', 'Le lendemain, tu vas bien. Tu dis à Zawadi :', 'Nimepona!', ['Nimepona!', 'Ninaumwa!', 'Pole!', 'Sijui!'])),
], [B1, B2, B3, B4])

B7 = boss('sw-k5b7-',
          m(None, 'The health test. A friend has a headache. What does he say?', "L'épreuve de la santé. Un ami a mal à la tête. Que dit-il ?", 'Naumwa kichwa',
            ['Naumwa kichwa', 'Nimepona', 'Upone haraka', 'Bei ya mwisho']),
          m(None, 'The daktari: "Unajua kusema unachohisi!" What can you do?', 'Le médecin : « Unajua kusema unachohisi ! » Que sais-tu faire ?', 'Say how you feel',
            ['Say how you feel', 'Cook ugali', 'Count to ten', 'Find the market'], ['Dire comment tu te sens', "Cuire l'ugali", "Compter jusqu'à dix", 'Trouver le marché']),
          [B1, B2, B3, B4], B6)

S2 = [('sw-k5b-1', 'Ninaumwa: I am sick', 'Ninaumwa : je suis malade', B1),
      ('sw-k5b-2', 'Inauma wapi? Where does it hurt?', 'Inauma wapi ? Où as-tu mal ?', B2),
      ('sw-k5b-3', 'Hospitali: at the hospital', "Hospitali : à l'hôpital", B3),
      ('sw-k5b-4', 'Upone haraka: get well soon', 'Upone haraka : guéris vite', B4),
      ('sw-k5b-5', 'Revision: the health chest', 'Révision : le coffre de la santé', B5),
      ('sw-k5b-6', 'Siku ya daktari: a day at the doctor', 'Siku ya daktari : une journée chez le médecin', B6),
      ('sw-k5b-7', 'Mtihani wa afya: the health test', "Mtihani wa afya : l'épreuve de la santé", B7)]

# ══ Section 3: getting around ═════════════════════════════════════════════════════════════════════════════════
A = 'sw-k5c1-'
C1 = topic(A, [
    ('Gari', 'Car', 'Voiture', None, None),
    ('Basi', 'Bus', 'Bus', None, None),
    ('Daladala', 'Minibus taxi', 'Minibus', '"Daladala" = the minibus taxi of Tanzania; in Kenya it is a "matatu".', "« Daladala » = le minibus de Tanzanie ; au Kenya, c'est un « matatu »."),
    ('Bodaboda', 'Motorbike taxi', 'Moto-taxi', '"Bodaboda" comes from "border-border": bikes that carried people across the Kenya-Uganda border.',
     "« Bodaboda » vient de « border-border » : les vélos qui passaient la frontière Kenya-Ouganda."),
    ('Bajaji', 'Three-wheeled taxi', 'Tricycle taxi', None, None),
    ('Punda', 'Donkey', 'Âne', '"Punda" = donkey: in Lamu old town there are almost no cars, people use donkeys!', "« Punda » = âne : dans la vieille ville de Lamu, il n'y a presque pas de voitures, on prend l'âne !"),
], [
    (1, m(None, 'In Lamu old town the lanes are narrow. What carries loads?', 'Dans la vieille ville de Lamu, les ruelles sont étroites. Qu\'est-ce qui porte les charges ?', 'Punda',
          ['Punda', 'Basi', 'Gari', 'Daladala'])),
    (5, m(None, 'Juma rides behind a driver on a motorbike. What is it?', 'Juma monte derrière un conducteur à moto. Qu\'est-ce que c\'est ?', 'Bodaboda', ['Bodaboda', 'Punda', 'Basi', 'Jahazi'])),
    (9, road(None, 'Kituo cha daladala kiko mbele.', 'straight', '"Kituo" = stop, station: the minibus stop is ahead.', "« Kituo » = arrêt : l'arrêt du minibus est devant.")),
    (13, m(None, 'In Nairobi, what do people call the minibus taxi?', 'À Nairobi, comment appelle-t-on le minibus ?', 'Matatu', ['Matatu', 'Daladala', 'Bajaji', 'Punda'])),
    (17, road(None, 'Kituo cha bajaji ni kushoto.', 'left', 'The tuk-tuk stand is on the left.', "La station de tricycles est à gauche.")),
])

A = 'sw-k5c2-'
C2 = topic(A, [
    ('Karibu', 'Near', 'Près', '"Karibu" = welcome AND near: "ni karibu" = it is near.', "« Karibu » = bienvenue ET près : « ni karibu » = c'est près."),
    ('Mbali', 'Far', 'Loin', None, None),
    ('Tembea', 'Walk', 'Marche', None, None),
    ('Kwa miguu', 'On foot', 'À pied', None, None),
    ('Bahari', 'Sea', 'Mer', None, None),
    ('Jahazi', 'Dhow (sailing boat)', 'Boutre (voilier)', '"Jahazi" = the big wooden dhow with a triangle sail, sailing the Indian Ocean for centuries.',
     "« Jahazi » = le grand boutre en bois à voile triangulaire, qui navigue sur l'océan Indien depuis des siècles."),
], [
    (1, m(None, '"Soko ni mbali?" "Hapana, ni karibu." Should you take a bus?', '« Soko ni mbali ? » « Hapana, ni karibu. » Faut-il prendre le bus ?', 'No, you can walk',
          ['No, you can walk', 'Yes, it is far', 'Take a dhow', 'Take a donkey'], ['Non, tu peux marcher', "Oui, c'est loin", 'Prends un boutre', 'Prends un âne'])),
    (5, road(None, 'Shule ni karibu. Tembea, pinda kulia.', 'right', 'Walk: turn right for school.', "Marche : tourne à droite pour l'école.")),
    (9, m(None, 'To cross from Lamu to Shela by sea, what do you take?', 'Pour aller de Lamu à Shela par la mer, que prends-tu ?', 'Jahazi', ['Jahazi', 'Basi', 'Bodaboda', 'Bajaji'])),
    (13, m(None, 'Hamisi: "Nilikuja kwa miguu." How did he come?', 'Hamisi : « Nilikuja kwa miguu. » Comment est-il venu ?', 'On foot', ['On foot', 'By bus', 'By boat', 'By car'],
           ['À pied', 'En bus', 'En bateau', 'En voiture'])),
    (17, road(None, 'Hapana! Rudi nyuma.', 'back', 'Wrong way: go back.', "Mauvais chemin : reviens.")),
])

A = 'sw-k5c3-'
C3 = topic(A, [
    ('Shusha hapa', 'Drop me here', 'Dépose-moi ici', '"Shusha hapa" = let me down here: what you call to the daladala driver.', "« Shusha hapa » = fais-moi descendre ici : ce qu'on crie au chauffeur."),
    ('Subiri', 'Wait', 'Attends', None, None),
    ('Nauli', 'Fare', 'Prix du trajet', None, None),
    ('Dereva', 'Driver', 'Chauffeur', None, None),
    ('Kondakta', 'Conductor', 'Receveur', None, None),
    ('Haraka', 'Fast, hurry', 'Vite', None, None),
], [
    (1, m(None, 'Your stop is here. What do you call to the driver?', "C'est ton arrêt. Que cries-tu au chauffeur ?", 'Shusha hapa!', ['Shusha hapa!', 'Subiri!', 'Twende haraka!', 'Hodi!'])),
    (5, m(None, 'The kondakta asks for the fare. What does he say?', 'Le receveur demande le prix du trajet. Que dit-il ?', 'Nauli!', ['Nauli!', 'Chenji!', 'Hodi!', 'Pole!'])),
    (9, pay(None, 'Nauli ni shilingi hamsini.', 50, 'ugo', 'The fare is 50 shillings.', "Le trajet coûte 50 shillings.")),
    (13, m(None, 'Zawadi is still getting her basket. She shouts:', 'Zawadi prend encore son panier. Elle crie :', 'Subiri!', ['Subiri!', 'Haraka!', 'Kwa heri!', 'Shusha hapa!'],
           talk=talk('woman', 'Dereva, subiri kidogo!', False))),
    (17, m(None, 'The dereva drives too fast. Mzee Bakari says:', 'Le chauffeur roule trop vite. Mzee Bakari dit :', 'Pole pole!', ['Pole pole!', 'Haraka!', 'Mambo!', 'Hongera!'])),
])

A = 'sw-k5c4-'
C4 = topic(A, [
    ('Safari njema', 'Have a good trip', 'Bon voyage', '"Safari" = journey (English took the word from Swahili!), "njema" = good.', "« Safari » = voyage (l'anglais a pris ce mot au swahili !), « njema » = bon."),
    ('Karibu tena', 'Welcome back, come again', 'Reviens nous voir', None, None),
    ('Nimefika', 'I have arrived', 'Je suis arrivé', None, None),
    ('Umefika salama?', 'Did you arrive safely?', 'Tu es bien arrivé ?', None, None),
    ('Safari', 'Journey', 'Voyage', None, None),
    ('Mji', 'Town', 'Ville', None, None),
], [
    (1, m(None, 'Juma is going to Mombasa. What do you wish him?', 'Juma part à Mombasa. Que lui souhaites-tu ?', 'Safari njema!', ['Safari njema!', 'Upone haraka!', 'Lala salama!', 'Hongera!'],
          talk=talk('ugo', 'Ninakwenda Mombasa kesho.', True, 'Asante!'))),
    (5, m(None, 'The English word "safari" comes from Swahili. What does "safari" mean in Swahili?', 'Le mot anglais « safari » vient du swahili. Que veut dire « safari » en swahili ?',
          'Any journey', ['Any journey', 'Only a lion hunt', 'A car', 'A hat'], ['Tout voyage', 'Seulement une chasse au lion', 'Une voiture', 'Un chapeau'])),
    (9, m(None, 'Juma calls: "Nimefika!" What happened?', 'Juma appelle : « Nimefika ! » Que s\'est-il passé ?', 'He arrived', ['He arrived', 'He got lost', 'He is sick', 'He missed the bus'],
          ['Il est arrivé', "Il s'est perdu", 'Il est malade', 'Il a raté le bus'])),
    (13, m(None, 'Juma comes back from Mombasa. What does Mzee Bakari say?', 'Juma revient de Mombasa. Que dit Mzee Bakari ?', 'Karibu tena! Umefika salama?',
           ['Karibu tena! Umefika salama?', 'Safari njema!', 'Kwa heri!', 'Shusha hapa!'], talk=talk('elder', 'Karibu tena, mwanangu!', True, 'Asante, Mzee!'))),
    (17, act(None, 'Juma amerudi! Cheza!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Juma is back: dance!', "Juma est revenu : danse !")),
])

C5 = revision('sw-k5c5-', [C1, C2, C3, C4])

C6 = day('sw-k5c6-', [
    (1, m(None, 'A trip to town. Mama says "Safari njema!" You answer:', 'Un voyage en ville. Maman dit « Safari njema ! » Tu réponds :', 'Asante!', ['Asante!', 'Pole!', 'Samahani!', 'Hodi!'])),
    (4, road(None, 'Kituo cha daladala kiko mbele.', 'straight', 'The minibus stop: straight on.', "L'arrêt du minibus : tout droit.")),
    (7, pay(None, 'Nauli ni shilingi thelathini.', 30, 'ugo', 'Pay the fare.', "Paie le trajet.")),
    (10, m(None, 'The daladala is leaving and Zawadi is not on yet. You shout:', "Le minibus part et Zawadi n'est pas encore montée. Tu cries :", 'Subiri!', ['Subiri!', 'Haraka!', 'Shusha hapa!', 'Karibu tena!'])),
    (13, m(None, 'Your stop! You tell the driver:', 'Ton arrêt ! Tu dis au chauffeur :', 'Shusha hapa', ['Shusha hapa', 'Subiri', 'Nauli', 'Bodaboda'])),
    (16, road(None, 'Hospitali iko kulia.', 'right', 'Visit Juma\'s aunt at the hospital: right.', "Rends visite à la tante de Juma à l'hôpital : à droite.")),
    (19, m(None, 'Home again. Mama asks:', 'De retour. Maman demande :', 'Umefika salama?', ['Umefika salama?', 'Safari njema?', 'Inauma wapi?', 'Bei gani?'])),
], [C1, C2, C3, C4])

C7 = boss('sw-k5c7-',
          m(None, 'The travel test. Lamu to Shela by water: you take a ...', "L'épreuve des voyages. De Lamu à Shela par l'eau : tu prends un ...", 'Jahazi',
            ['Jahazi', 'Punda', 'Daladala', 'Bodaboda']),
          m(None, 'Mzee Bakari: "Unajua kusafiri!" What do you know?', 'Mzee Bakari : « Unajua kusafiri ! » Que sais-tu ?', 'How to travel', ['How to travel', 'How to cook', 'How to sing', 'How to sew'],
            ['Voyager', 'Cuisiner', 'Chanter', 'Coudre'], talk=talk('elder', 'Unajua kusafiri!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('sw-k5c-1', 'Daladala na bodaboda: getting around', 'Daladala na bodaboda : se déplacer', C1),
      ('sw-k5c-2', 'Karibu, mbali: near and far', 'Karibu, mbali : près et loin', C2),
      ('sw-k5c-3', 'Shusha hapa! On the minibus', 'Shusha hapa ! Dans le minibus', C3),
      ('sw-k5c-4', 'Safari njema: have a good trip', 'Safari njema : bon voyage', C4),
      ('sw-k5c-5', 'Revision: the travel chest', 'Révision : le coffre des voyages', C5),
      ('sw-k5c-6', 'Safari ya mjini: a trip to town', 'Safari ya mjini : un voyage en ville', C6),
      ('sw-k5c-7', 'Mtihani wa safari: the travel test', "Mtihani wa safari : l'épreuve des voyages", C7)]

if __name__ == '__main__':
    sk.write(START, END, 5, {1: S1, 2: S2, 3: S3})
