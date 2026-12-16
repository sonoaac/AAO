"""Somali stage 2, Aqalka Awoowe Nuur (the grandfather's house): 3 sections x 7 lessons (12/16, notes/somali-plan.md).
Mirrors IGBO stage 2 ("At the Obi") lesson for lesson:
  1 At the grandfather's house: Soo dhawoow / Soo gal, water first for the guest (martisoor), please + thank you,
    sorry, Kaalay! Tag! Xasan's durbaan + the dhaanto dance, an evening at Awoowe's, Awoowe's test
  2 Questions and answers: yaa / maxay, xaggee + the crossroads, imisa + counting baradho (potatoes), goorma / waayo
  3 Maahmaah (proverbs) from the Somali Wikipedia list "Maahmaah" (so.wikipedia.org/wiki/Maahmaah, written by
    Somali speakers): Far keliya fool ma dhaqdo, Nimaan dhul marin dhaayo la', Qunyar socde qodaxi ma mudo,
    Aqoon la'aan waa iftiin la'aan (also in art/SOMALI_RESEARCH.md; a native speaker must confirm the meanings).
Numbers come BEFORE the thing: hal baradho (one potato; "hal" is one with things, "kow" when counting), laba baradho.
Re-run AFTER somali_stage1.py:  python art/lessons/somali_stage2.py   (every line needs native review)"""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('lk', Path(__file__).resolve().parent / 'somali_kit.py')
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
m, ty, talk, road, act = lk.m, lk.ty, lk.talk, lk.road, lk.act
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
START, END = '  // >>> stage-2 (art/lessons/somali_stage2.py)', '  // <<< stage-2'


def count(i, line, n, npc, ex, exf):
    """`npc` asks for n potatoes (baradho) at the elder's house; the learner hands them over one by one, then gives."""
    lo = max(1, min(n - 1, 7))
    opts = [str(k) for k in range(lo, lo + 4)]
    who = lk.WHO[npc]
    return m(i, f'{who} asks: "{line}" Give the right number.', f'{who} demande : « {line} » Donne le bon nombre.',
             str(n), opts, opts, str(n), ex, exf, act={'scene': 'obi', 'line': line, 'npc': npc, 'count': 'yam'})




# ══ Section 1: at the grandfather's house (Igbo: Nnọọ n'Obi / Biko na Daalụ / Ndo / Obinna's dance / revision / day / council) ══
A = 'so-k2a1-'
A1 = topic(A, [
    ('Aqal', 'House, home (traditional)', 'Maison (traditionnelle)', '"Aqal" = a house; the nomads\' round aqal is made of bent sticks and mats.',
     "« Aqal » = une maison ; l'aqal rond des nomades est fait de branches courbées et de nattes."),
    ('Marti', 'Guest, visitor', 'Invité, visiteur', None, None),
    ('Martisoor', 'Hospitality', 'Hospitalité', '"Martisoor" = feeding and caring for guests (marti = guest, soor = food).', "« Martisoor » = nourrir et soigner les invités (marti = invité, soor = nourriture)."),
    ('Bismillaah', 'Come in, help yourself', 'Entre, sers-toi', '"Bismillaah" = in the name of God: said to invite someone in, or to eat.',
     "« Bismillaah » = au nom de Dieu : pour inviter quelqu'un à entrer, ou à manger."),
    ('Soo gal', 'Come in', 'Entre', '"Soo" = toward here, "gal" = enter.', "« Soo » = vers ici, « gal » = entre."),
    ('Halkan fadhiiso', 'Sit here', 'Assieds-toi ici', '"Halkan" = here, "fadhiiso" = sit down.', "« Halkan » = ici, « fadhiiso » = assieds-toi."),
], [
    (1, m(None, "You reach Awoowe Nuur's house. He greets you at the door. What does he say?", "Tu arrives chez Awoowe Nuur. Il t'accueille à la porte. Que dit-il ?",
          'Welcome', ['Welcome', 'Goodbye', 'Sorry', 'Go away'], ['Bienvenue', 'Au revoir', 'Pardon', 'Va-t-en'],
          talk=talk('elder', 'Soo dhawoow!', True, 'Mahadsanid, Awoowe!'))),
    (4, act(None, 'Soo dhawoow. Halkan fadhiiso.', 'sit', 'elder', ['stand', 'come', 'water'], 'The grandfather welcomes you and asks you to sit.',
            "Le grand-père t'accueille et te demande de t'asseoir.")),
    (8, m(None, 'A guest sits down in a Somali home. What comes first?', "Un invité s'assoit dans une maison somalie. Que vient-il en premier ?", 'Water or tea to drink',
          ['Water or tea to drink', 'A bill to pay', 'A song', 'A test'], ["De l'eau ou du thé à boire", 'Une note à payer', 'Une chanson', 'Un examen'],
          ex='Martisoor: the guest gets water and a seat first, then sweet spiced tea (shaah) and food. A guest is never sent away hungry.',
          exf="Le martisoor : l'invité reçoit d'abord de l'eau et un siège, puis du thé sucré aux épices (shaah) et à manger. On ne renvoie jamais un invité affamé.")),
    (11, act(None, 'Biyo u keen martida.', 'water', 'woman', ['sit', 'come', 'basket'], '"U keen martida" = bring for the guest.', "« U keen martida » = apporte pour l'invité.")),
    (14, m(None, 'At the door you say "Assalaamu calaykum". Awoowe answers "Bismillaah, soo gal!" What does he mean?', 'À la porte tu dis « Assalaamu calaykum ». Awoowe répond « Bismillaah, soo gal ! » Que veut-il dire ?', 'Come in',
           ['Come in', 'Go away', 'Sit down', 'Wait'], ['Entre', 'Va-t-en', 'Assieds-toi', 'Attends'], talk=talk('elder', 'Bismillaah, soo gal!', True))),
    (17, act(None, 'Kaalay halkan, marti.', 'come', 'woman', ['sit', 'stand', 'basket'], 'Hodan calls the guest over: you!', "Hodan appelle l'invité : toi !")),
])

A = 'so-k2a2-'
A2 = topic(A, [
    ('Aad baad u mahadsantahay', 'Thank you very much', 'Merci beaucoup', '"Aad u" = very: thank you very much.', "« Aad u » = très : merci beaucoup."),
    ('Waxba ma aha', "It's nothing, no problem", "Ce n'est rien", '"Waxba" = nothing, "ma aha" = is not: it is nothing.', "« Waxba » = rien, « ma aha » = n'est pas : ce n'est rien."),
    ('Baradho', 'Potato', 'Pomme de terre', None, None),
    ('I keen', 'Bring me', 'Apporte-moi', '"I" = me, "keen" = bring.', "« I » = me, « keen » = apporte."),
    ('Qaado', 'Take (this)', 'Prends', None, None),
    ('Timir', 'Dates (the fruit)', 'Dattes', None, None),
], [
    (1, act(None, 'Fadlan, biyo i sii.', 'water', 'elder', ['sit', 'come', 'basket'], '"Biyo i sii" = give me water: the grandfather asks politely.',
            "« Biyo i sii » = donne-moi de l'eau : le grand-père demande poliment.")),
    (5, m(None, 'Awoowe says "Aad baad u mahadsantahay!" What do you answer?', 'Awoowe dit « Aad baad u mahadsantahay ! » Que réponds-tu ?', 'Waxba ma aha',
          ['Waxba ma aha', 'Soo dhawoow', 'Halkan fadhiiso', 'Iga raali ahaw'], talk=talk('elder', 'Aad baad u mahadsantahay!', True, 'Waxba ma aha, Awoowe!'))),
    (9, act(None, 'Fadlan, baradhada i keen.', 'giveyam', 'woman', ['water', 'sit', 'come'], '"Baradhada i keen" = bring me the potatoes.', "« Baradhada i keen » = apporte-moi les pommes de terre.")),
    (13, m(None, 'Cabdi hands you a potato: "Qaado!" What does he mean?', 'Cabdi te tend une pomme de terre : « Qaado ! » Que veut-il dire ?', 'Take it',
           ['Take it', 'Throw it', 'Cook it', 'Sell it'], ['Prends-la', 'Lance-la', 'Cuis-la', 'Vends-la'], talk=talk('ugo', 'Qaado!', False, 'Mahadsanid!'))),
    (17, act(None, 'Fadlan, kolaygayga qaado.', 'basket', 'woman', ['sit', 'water', 'yam'], 'Help her: take her basket ("kolaygayga" = my basket).', "Aide-la : prends son panier (« kolaygayga » = mon panier).")),
])

A = 'so-k2a3-'
A3 = topic(A, [
    ('Waan qaldamay', 'I made a mistake', 'Je me suis trompé', None, None),
    ('Way dhacday', 'It fell', 'Ça est tombé', None, None),
    ('Waan dhaawacmay', 'I am hurt', 'Je me suis blessé', None, None),
    ('Ha welwelin', 'Do not worry', "Ne t'inquiète pas", '"Ha" + verb = do not: ha welwelin = do not worry.', "« Ha » + verbe = ne ... pas : ha welwelin = ne t'inquiète pas."),
    ('Dhib ma leh', 'No problem', 'Pas de problème', '"Dhib" = trouble, "ma leh" = has not.', "« Dhib » = souci, « ma leh » = n'a pas."),
    ('Iska jir', 'Be careful', 'Fais attention', None, None),
], [
    (2, act(None, 'Kolaygii wuu dhacay! Fadlan, qaado.', 'basket', 'woman', ['sit', 'come', 'water'], '"Wuu dhacay" = it fell; "qaado" = pick it up.',
            "« Wuu dhacay » = c'est tombé ; « qaado » = ramasse-le.")),
    (5, m(None, "You knock over Awoowe's cup of tea. What do you say?", "Tu renverses la tasse de thé d'Awoowe. Que dis-tu ?", 'Iga raali ahaw, Awoowe',
          ['Iga raali ahaw, Awoowe', 'Soo dhawoow, Awoowe', 'Soo gal, Awoowe', 'Aan tagno, Awoowe'],
          ex='"Iga raali ahaw" = forgive me, I am sorry: for your own mistake.', exf="« Iga raali ahaw » = pardonne-moi : pour ta propre erreur.")),
    (9, m(None, 'Awoowe answers "Ha welwelin, dhib ma leh." What does he mean?', 'Awoowe répond « Ha welwelin, dhib ma leh. » Que veut-il dire ?', 'Never mind, no problem',
          ['Never mind, no problem', 'Go home now', 'Pay for the cup', 'Say it again'], ["Ce n'est rien, pas de problème", 'Rentre maintenant', 'Paie la tasse', 'Répète'],
          talk=talk('elder', 'Ha welwelin, dhib ma leh.', False))),
    (13, m(None, 'You gave the wrong answer. What do you say?', 'Tu as donné la mauvaise réponse. Que dis-tu ?', 'Waan qaldamay',
           ['Waan qaldamay', 'Way dhacday', 'Soo gal', 'Qaado'])),
    (17, m(None, 'Hodan cut her finger in the kitchen. What do you say?', "Hodan s'est coupé le doigt à la cuisine. Que dis-tu ?", 'Waan ka xumahay',
           ['Waan ka xumahay', 'Waan qaldamay', 'Dhib ma leh', 'Soo gal'], talk=talk('woman', 'Waan dhaawacmay!', False, 'Waan ka xumahay!'),
           ex='"Waan ka xumahay" = I am sorry for you: for someone else who is hurt. "Iga raali ahaw" is for your own mistake.',
           exf="« Waan ka xumahay » = je suis désolé : pour quelqu'un d'autre qui a mal. « Iga raali ahaw » est pour ta propre erreur.")),
])

A = 'so-k2a4-'
A4 = topic(A, [
    ('Durbaan', 'Drum', 'Tambour', None, None),
    ('Dhaanto', 'Dhaanto (a Somali folk dance)', 'Dhaanto (une danse somalie)', '"Dhaanto" = a folk dance and song with stamping feet and clapping hands, from the nomads.',
     "« Dhaanto » = une danse et un chant populaires, avec les pieds qui frappent et les mains qui claquent, venus des nomades."),
    ('Ciyaar', 'Dance, play', 'Danse, jeu', '"Ciyaar" = to play, and to dance at a party: "aan ciyaarno" = let us dance.', "« Ciyaar » = jouer, et danser à une fête : « aan ciyaarno » = dansons."),
    ('Hees', 'Song', 'Chanson', None, None),
    ('Kaalay', 'Come', 'Viens', None, None),
    ('Tag', 'Go', 'Va', None, None),
    ('Hadda', 'Now', 'Maintenant', None, None),
], [
    (1, m(None, 'Xasan beats the durbaan and calls "Aan ciyaarno!" What does he want?', 'Xasan frappe le durbaan et crie « Aan ciyaarno ! » Que veut-il ?', 'To dance together',
          ['To dance together', 'To eat together', 'To go to sleep', 'To be quiet'], ['Danser ensemble', 'Manger ensemble', 'Aller dormir', 'Se taire'],
          ex='"Aan ciyaarno" = let us dance. At weddings and holidays people dance the dhaanto in a line, stamping and clapping.',
          exf="« Aan ciyaarno » = dansons. Aux mariages et aux fêtes, on danse le dhaanto en ligne, en frappant des pieds et des mains.")),
    (4, act(None, 'Kac!', 'stand', 'obinna', ['sit', 'left', 'water'], '"Kac" = stand up.', "« Kac » = lève-toi.", seated=True)),
    (7, act(None, 'Kaalay halkan!', 'come', 'obinna', ['sit', 'right', 'basket'], '"Kaalay halkan" = come here.', "« Kaalay halkan » = viens ici.")),
    (10, act(None, 'Midig u tag!', 'right', 'obinna', ['left', 'sit', 'water'], '"Midig u tag" = go to the right.', "« Midig u tag » = va à droite.")),
    (13, act(None, 'Bidix u tag!', 'left', 'obinna', ['right', 'sit', 'basket'], '"Bidix u tag" = go to the left.', "« Bidix u tag » = va à gauche.")),
    (16, act(None, 'Aan ciyaarno! Ciyaar!', 'dance', 'obinna', ['sit', 'left', 'right'], '"Ciyaar!" = dance!', "« Ciyaar ! » = danse !")),
    (19, act(None, 'Waa fiican! Hadda fadhiiso.', 'sit', 'obinna', ['stand', 'dance', 'water'], '"Hadda" = now; "fadhiiso" = sit down.', "« Hadda » = maintenant ; « fadhiiso » = assieds-toi.")),
])

A5 = revision('so-k2a5-', [A1, A2, A3, A4])

A6 = day('so-k2a6-', [
    (1, m(None, "Evening at Awoowe's house. He asks \"Fiid wanaagsan! Ma nabad baa?\" What do you answer?", "Le soir chez Awoowe. Il demande « Fiid wanaagsan ! Ma nabad baa ? » Que réponds-tu ?", 'Waa nabad, Awoowe',
          ['Waa nabad, Awoowe', 'Waa nabad, walaal', 'Habeen wanaagsan', 'Qaado'], talk=talk('elder', 'Fiid wanaagsan! Ma nabad baa?', True, 'Waa nabad, Awoowe!'))),
    (5, act(None, 'Halkan fadhiiso.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit when you are told.', "Assieds-toi quand on te le dit.")),
    (8, act(None, 'Biyo u keen martida.', 'water', 'woman', ['basket', 'sit', 'come'], '"Martida" = the guests.', "« Martida » = les invités.")),
    (11, act(None, 'Fadlan, baradhada i keen.', 'giveyam', 'elder', ['water', 'sit', 'come'], 'The grandfather asks for the potatoes.', "Le grand-père demande les pommes de terre.")),
    (14, act(None, 'Kac! Ciyaar!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Xasan plays: dance!', "Xasan joue : danse !")),
    (17, m(None, "You step on Cabdi's foot while dancing. What do you say?", 'Tu marches sur le pied de Cabdi en dansant. Que dis-tu ?', 'Iga raali ahaw',
           ['Iga raali ahaw', 'Soo dhawoow', 'Soo gal', 'Ciyaar'])),
], [A1, A2, A3, A4])

A7 = boss('so-k2a7-',
          m(None, "Awoowe's test. You arrive while Awoowe and two old men sit in the shade. What do you do?", "L'épreuve d'Awoowe. Tu arrives quand Awoowe et deux vieillards sont assis à l'ombre. Que fais-tu ?",
            'Greet them all, the oldest first', ['Greet them all, the oldest first', 'Greet only the youngest', 'Say nothing and sit', 'Shout from the street'],
            ['Les saluer tous, le plus âgé en premier', 'Saluer seulement le plus jeune', "Ne rien dire et s'asseoir", 'Crier depuis la rue'],
            ex='Walk up, greet them all with "Assalaamu calaykum" and shake hands with each one, the oldest first.',
            exf="Approche, salue-les tous avec « Assalaamu calaykum » et serre la main de chacun, le plus âgé en premier.",
            talk=talk('elder', 'Soo dhawoow!', True, 'Mahadsanid!')),
          m(None, 'Awoowe Nuur: "Ilmo edeb leh baad tahay!" What are you?', "Awoowe Nuur : « Ilmo edeb leh baad tahay ! » Que es-tu ?", 'A polite child',
            ['A polite child', 'A hungry child', 'A late child', 'A lost child'], ['Un enfant poli', 'Un enfant affamé', 'Un enfant en retard', 'Un enfant perdu'],
            ex='"Edeb" = good manners, "leh" = having: a child with good manners. Your title for this stage!', exf="« Edeb » = bonnes manières, « leh » = qui a : un enfant bien élevé. Ton titre !",
            talk=talk('elder', 'Waa fiican! Ilmo edeb leh baad tahay!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('so-k2a-1', "Soo dhawoow! Arriving at Awoowe's house", "Soo dhawoow ! Arriver chez Awoowe", A1),
      ('so-k2a-2', 'Fadlan, mahadsanid: please and thank you', "Fadlan, mahadsanid : s'il te plaît et merci", A2),
      ('so-k2a-3', 'Iga raali ahaw! Saying sorry', 'Iga raali ahaw ! Demander pardon', A3),
      ('so-k2a-4', "Kaalay! Tag! Xasan's durbaan and the dance", "Kaalay ! Tag ! Le durbaan de Xasan et la danse", A4),
      ('so-k2a-5', "Revision: the grandfather's chest", 'Révision : le coffre du grand-père', A5),
      ('so-k2a-6', "Fiid aqalka Awoowe: an evening at Awoowe's", "Fiid aqalka Awoowe : une soirée chez Awoowe", A6),
      ('so-k2a-7', "Awoowe Nuur's test", "L'épreuve d'Awoowe Nuur", A7)]

# ══ Section 2: questions and answers (Igbo: onye / gịnị, ebee + road, olee mgbe / ole + yams, maka gịnị) ══
A = 'so-k2b1-'
B1 = topic(A, [
    ('Yaa?', 'Who?', 'Qui ?', None, None),
    ('Maxay?', 'What?', 'Quoi ?', None, None),
    ('Waa maxay kan?', 'What is this?', "Qu'est-ce que c'est ?", '"Kan" = this (thing), "waa maxay" = it is what.', "« Kan » = ceci, « waa maxay » = c'est quoi."),
    ('Waa kuma?', 'Who is it?', "Qui est-ce ?", None, None),
    ('Kan', 'This', 'Ceci', None, None),
    ('Waa run', 'It is true, that is right', "C'est vrai", None, None),
], [
    (1, m(None, 'Someone knocks at the door. Hodan asks "Waa kuma?" What does she want to know?', "Quelqu'un frappe à la porte. Hodan demande « Waa kuma ? » Que veut-elle savoir ?", 'Who it is',
          ['Who it is', 'What time it is', 'Where it is', 'How much it is'], ["Qui c'est", 'Quelle heure il est', "Où c'est", 'Combien ça coûte'],
          talk=talk('woman', 'Waa kuma?', False, 'Waa aniga!'))),
    (5, m(None, 'Cabdi holds up a strange fruit: "Waa maxay kan?" What does he ask?', 'Cabdi montre un fruit étrange : « Waa maxay kan ? » Que demande-t-il ?', 'What is this?',
          ['What is this?', 'Who is this?', 'Where is it?', 'Why?'], ["Qu'est-ce que c'est ?", 'Qui est-ce ?', 'Où est-ce ?', 'Pourquoi ?'],
          talk=talk('ugo', 'Waa maxay kan?', False))),
    (9, m(None, 'Hodan: "Kani ma Awoowe Nuur baa?" You agree. What do you say?', "Hodan : « Kani ma Awoowe Nuur baa ? » Tu es d'accord. Que dis-tu ?", 'Haa, waa run',
          ['Haa, waa run', 'Maya', 'Iga raali ahaw', 'Qaado'], ex='"Kani" = this one; "waa run" = it is true.', exf="« Kani » = celui-ci ; « waa run » = c'est vrai.")),
    (13, act(None, 'Fadlan, koobkan i sii.', 'water', 'elder', ['basket', 'sit', 'come'], '"Koobkan" = this cup (koob + -kan).', "« Koobkan » = cette tasse (koob + -kan).")),
    (17, m(None, 'Which word asks "who?"', 'Quel mot demande « qui ? »', 'Yaa', ['Yaa', 'Maxay', 'Xaggee', 'Imisa'])),
])

A = 'so-k2b2-'
B2 = topic(A, [
    ('Xaggee?', 'Where?', 'Où ?', None, None),
    ('Xaggee buu yaal?', 'Where is it?', 'Où est-ce ?', '"Yaal" = lies, is (in a place).', "« Yaal » = se trouve."),
    ('Xaggee baad u socotaa?', 'Where are you going?', 'Où vas-tu ?', '"Socotaa" = you are walking, going.', "« Socotaa » = tu marches, tu vas."),
    ('Guriga ayaan u socdaa', 'I am going home', 'Je rentre à la maison', None, None),
    ('Dhow', 'Near, close by', 'Tout près', None, None),
    ('Fog', 'Far', 'Loin', None, None),
], [
    (1, m(None, 'Cabdi meets you in the street: "Xaggee baad u socotaa?" What does he ask?', 'Cabdi te croise dans la rue : « Xaggee baad u socotaa ? » Que demande-t-il ?', 'Where are you going?',
          ['Where are you going?', 'Where is the market?', 'Who are you?', 'How are you?'], ['Où vas-tu ?', 'Où est le marché ?', 'Qui es-tu ?', 'Comment vas-tu ?'],
          talk=talk('ugo', 'Xaggee baad u socotaa?', False, 'Guriga ayaan u socdaa!'))),
    (4, road(None, 'Dugsigu wuxuu ku yaal midigta. Halkaas u tag!', 'right', '"Dugsigu wuxuu ku yaal midigta" = the school is on the right. "Halkaas" = there.',
             "« Dugsigu wuxuu ku yaal midigta » = l'école est à droite. « Halkaas » = là-bas.")),
    (7, road(None, 'Suuqa? Toos u soco!', 'straight', 'The market: go straight on.', "Le marché : va tout droit.")),
    (10, road(None, 'Gurigaagu wuxuu ku yaal bidixda.', 'left', '"Gurigaagu" = your home: on the left.', "« Gurigaagu » = ta maison : à gauche.")),
    (13, m(None, 'Is the market near? Hodan: "Maya, waa fog yahay." What does she mean?', 'Le marché est-il près ? Hodan : « Maya, waa fog yahay. » Que veut-elle dire ?', 'No, it is far',
           ['No, it is far', 'Yes, it is near', 'It is closed', 'It is new'], ["Non, c'est loin", "Oui, c'est près", "C'est fermé", "C'est nouveau"])),
    (16, road(None, 'Waad lumtay! Dib u noqo!', 'back', '"Waad lumtay" = you are lost: go back.', "« Waad lumtay » = tu es perdu : fais demi-tour.")),
])

A = 'so-k2b3-'
B3 = topic(A, [
    ('Imisa?', 'How many?', 'Combien ?', None, None),
    ('Hal', 'One (with things)', 'Un (avec les choses)', '"Hal baradho" = one potato. "Hal" is one with things; "kow" is one when you count: kow, laba, saddex.',
     "« Hal baradho » = une pomme de terre. « Hal » = un avec les choses ; « kow » = un quand on compte : kow, laba, saddex."),
    ('Laba', 'Two', 'Deux', '"Laba baradho" = two potatoes: the number comes BEFORE the thing.', "« Laba baradho » = deux pommes de terre : le nombre vient AVANT la chose."),
    ('Saddex', 'Three', 'Trois', None, None),
    ('Afar', 'Four', 'Quatre', None, None),
    ('Shan', 'Five', 'Cinq', None, None),
], [
    (2, count(None, 'Hal baradho i sii.', 1, 'elder', '"Hal" = one: hal baradho = one potato. The number comes BEFORE the thing.',
              "« Hal » = un : hal baradho = une pomme de terre. Le nombre vient AVANT la chose.")),
    (5, count(None, 'Laba baradho i keen.', 2, 'woman', 'Laba baradho = two potatoes.', "Laba baradho = deux pommes de terre.")),
    (8, count(None, 'Saddex baradho, fadlan.', 3, 'ugo', 'Saddex baradho = three potatoes.', "Saddex baradho = trois pommes de terre.")),
    (11, m(None, 'Awoowe asks "Imisa baradho ayaad haysaa?" What does he want to know?', 'Awoowe demande « Imisa baradho ayaad haysaa ? » Que veut-il savoir ?', 'How many potatoes you have',
           ['How many potatoes you have', 'Where the potatoes are', 'Who cooked the potatoes', 'If the potatoes are good'],
           ['Combien de pommes de terre tu as', 'Où sont les pommes de terre', 'Qui a cuit les pommes de terre', 'Si les pommes de terre sont bonnes'],
           ex='"Imisa" = how many, "ayaad haysaa" = you have.', exf="« Imisa » = combien, « ayaad haysaa » = tu as.")),
    (14, count(None, 'Afar baradho ayaan rabaa.', 4, 'elder', '"Ayaan rabaa" = I want. Afar baradho = four potatoes.', "« Ayaan rabaa » = je veux. Afar baradho = quatre pommes de terre.")),
    (18, count(None, 'Shan baradho i keen.', 5, 'woman', 'Shan baradho = five potatoes.', "Shan baradho = cinq pommes de terre.")),
])

A = 'so-k2b4-'
B4 = topic(A, [
    ('Goorma?', 'When?', 'Quand ?', None, None),
    ('Waayo?', 'Why?', 'Pourquoi ?', None, None),
    ('Maxaa yeelay', 'Because', 'Parce que', '"Maxaa yeelay" = what made it: because.', "« Maxaa yeelay » = ce qui l'a fait : parce que."),
    ('Roob baa imanaya', 'Rain is coming', 'La pluie arrive', None, None),
    ('Waan gaajaysanahay', 'I am hungry', "J'ai faim", None, None),
    ('Waan harraadsanahay', 'I am thirsty', "J'ai soif", None, None),
], [
    (1, m(None, 'Hodan: "Goorma ayaad soo noqonaysaa?" What does she ask?', 'Hodan : « Goorma ayaad soo noqonaysaa ? » Que demande-t-elle ?', 'When will you come back?',
          ['When will you come back?', 'Why did you come?', 'Who came?', 'Where are you?'], ['Quand reviendras-tu ?', 'Pourquoi es-tu venu ?', 'Qui est venu ?', 'Où es-tu ?'],
          talk=talk('woman', 'Goorma ayaad soo noqonaysaa?', False, 'Berri!'))),
    (5, m(None, 'Cabdi: "Waayo baad u ooynaysaa?" What does he ask?', 'Cabdi : « Waayo baad u ooynaysaa ? » Que demande-t-il ?', 'Why are you crying?',
          ['Why are you crying?', 'When are you crying?', 'Who is crying?', 'Are you eating?'], ['Pourquoi pleures-tu ?', 'Quand pleures-tu ?', 'Qui pleure ?', 'Tu manges ?'])),
    (9, m(None, '"Guriga ayaan u socdaa maxaa yeelay waan gaajaysanahay." Why is he going home?', '« Guriga ayaan u socdaa maxaa yeelay waan gaajaysanahay. » Pourquoi rentre-t-il ?', 'He is hungry',
          ['He is hungry', 'He is tired', 'It is raining', 'He is late'], ['Il a faim', 'Il est fatigué', 'Il pleut', 'Il est en retard'],
          ex='"Maxaa yeelay" = because; "waan gaajaysanahay" = I am hungry.', exf="« Maxaa yeelay » = parce que ; « waan gaajaysanahay » = j'ai faim.")),
    (13, act(None, 'Roob baa imanaya! Kolayga qaado.', 'basket', 'woman', ['sit', 'water', 'yam'], '"Roob baa imanaya" = the rain is coming: take the basket in.', "« Roob baa imanaya » = la pluie arrive : rentre le panier.")),
    (17, m(None, 'Which word means "because"?', 'Quel mot veut dire « parce que » ?', 'Maxaa yeelay', ['Maxaa yeelay', 'Xaggee', 'Hadda', 'Yaa'])),
])

B5 = revision('so-k2b5-', [B1, B2, B3, B4])

B6 = day('so-k2b6-', [
    (1, m(None, 'Cabdi: "Xaggee baad u socotaa?" You are going to the market. What do you say?', 'Cabdi : « Xaggee baad u socotaa ? » Tu vas au marché. Que dis-tu ?', 'Suuqa ayaan u socdaa',
          ['Suuqa ayaan u socdaa', 'Guriga ayaan u socdaa', 'Dugsiga ayaan u socdaa', 'Waa kuma'], talk=talk('ugo', 'Xaggee baad u socotaa?', False))),
    (4, road(None, 'Toos u soco!', 'straight', 'Straight on to the market.', "Tout droit vers le marché.")),
    (7, count(None, 'Laba baradho i sii.', 2, 'woman', 'Two potatoes.', "Deux pommes de terre.")),
    (10, m(None, 'Awoowe holds up his stick: "Waa maxay kan?" What is he asking?', "Awoowe lève sa canne : « Waa maxay kan ? » Que demande-t-il ?",
           'What is this?', ['What is this?', 'Who is this?', 'How many?', 'When?'], ["Qu'est-ce que c'est ?", 'Qui est-ce ?', 'Combien ?', 'Quand ?'])),
    (13, road(None, 'Bidix u leexo, guriga ku noqo.', 'left', 'Left to go home ("ku noqo" = go back to).', "À gauche pour rentrer (« ku noqo » = retourne à).")),
    (16, count(None, 'Saddex baradho ayaan rabaa.', 3, 'elder', 'Three potatoes for Awoowe.', "Trois pommes de terre pour Awoowe.")),
    (19, m(None, '"Waayo baad u timid?" The best answer:', '« Waayo baad u timid ? » La meilleure réponse :', 'Maxaa yeelay waan ku jeclahay',
           ['Maxaa yeelay waan ku jeclahay', 'Imisa', 'Yaa', 'Waa maxay kan'], ex='"Waayo baad u timid?" = why did you come? "Because I love you" (waan ku jeclahay).',
           exf="« Waayo baad u timid ? » = pourquoi es-tu venu ? « Parce que je t'aime » (waan ku jeclahay).")),
], [B1, B2, B3, B4])

B7 = boss('so-k2b7-',
          m(None, 'The questions test. Awoowe points at the market road: "Suuqu xaggee buu yaal?" Where is it?', "L'épreuve des questions. Awoowe montre la route du marché : « Suuqu xaggee buu yaal ? » Où est-il ?",
            'Straight ahead', ['Straight ahead', 'On the left', 'On the right', 'Behind you'], ['Tout droit', 'À gauche', 'À droite', 'Derrière toi'],
            talk=talk('elder', 'Suuqu xaggee buu yaal?', False)),
          m(None, 'Awoowe nods: "Su\'aal waad taqaannaa!" What does he say?', "Awoowe hoche la tête : « Su'aal waad taqaannaa ! » Que dit-il ?", 'You know how to ask!',
            ['You know how to ask!', 'You are lost!', 'Go home!', 'Bring the potatoes!'],
            ['Tu sais poser des questions !', 'Tu es perdu !', 'Rentre !', 'Apporte les pommes de terre !'],
            ex='"Su\'aal" = a question, "waad taqaannaa" = you know.', exf="« Su'aal » = une question, « waad taqaannaa » = tu sais.",
            talk=talk('elder', "Su'aal waad taqaannaa!", True)),
          [B1, B2, B3, B4], B6)

S2 = [('so-k2b-1', 'Yaa? Maxay? Who and what', 'Yaa ? Maxay ? Qui et quoi', B1),
      ('so-k2b-2', 'Xaggee? Where, near and far', 'Xaggee ? Où, près et loin', B2),
      ('so-k2b-3', "Imisa? Counting potatoes at Awoowe's", "Imisa ? Compter les pommes de terre chez Awoowe", B3),
      ('so-k2b-4', 'Goorma? Waayo? When and why', 'Goorma ? Waayo ? Quand et pourquoi', B4),
      ('so-k2b-5', 'Revision: the questions chest', 'Révision : le coffre des questions', B5),
      ('so-k2b-6', "Su'aalo aqalka Awoowe: questions at Awoowe's", "Su'aalo aqalka Awoowe : des questions chez Awoowe", B6),
      ('so-k2b-7', 'The questions test', "L'épreuve des questions", B7)]

# ══ Section 3: maahmaah, proverbs (Igbo: what proverbs are / together / ask the way / living together) ══
A = 'so-k2c1-'
C1 = topic(A, [
    ('Maahmaah', 'A proverb, saying', 'Un proverbe', '"Maahmaah" = a proverb; "sheeko" = a story.', "« Maahmaah » = un proverbe ; « sheeko » = une histoire."),
    ('Xikmad', 'Wisdom', 'Sagesse', None, None),
    ('Awoowayaasha', 'The forefathers', 'Les ancêtres', '"Awoowe" = grandfather; "awoowayaasha" = the grandfathers, the forefathers.', "« Awoowe » = grand-père ; « awoowayaasha » = les aïeux, les ancêtres."),
    ('Dhegayso', 'Listen', 'Écoute', None, None),
    ('Waayeel', 'An elder, the elders', 'Un ancien, les anciens', None, None),
    ('Murti', 'Wise words', 'Paroles sages', None, None),
], [
    (1, m(None, 'Awoowe says "Dhegayso maahmaahdan." What is he going to do?', 'Awoowe dit « Dhegayso maahmaahdan. » Que va-t-il faire ?', 'Tell a proverb',
          ['Tell a proverb', 'Go to sleep', 'Cook', 'Leave'], ['Dire un proverbe', 'Aller dormir', 'Cuisiner', 'Partir'],
          talk=talk('elder', 'Dhegayso maahmaahdan.', False))),
    (5, m(None, 'Awoowe: "Maahmaahyadu waa murtidii awoowayaasha." What does he mean?', 'Awoowe : « Maahmaahyadu waa murtidii awoowayaasha. » Que veut-il dire ?', 'Proverbs come from the forefathers',
          ['Proverbs come from the forefathers', 'Proverbs are for children only', 'Proverbs are songs', 'Proverbs are new'],
          ['Les proverbes viennent des ancêtres', 'Les proverbes sont pour les enfants', 'Les proverbes sont des chansons', 'Les proverbes sont nouveaux'],
          ex='"Waa murtidii awoowayaasha" = they are the wise words of the forefathers.', exf="« Waa murtidii awoowayaasha » = ce sont les paroles sages des ancêtres.")),
    (9, m(None, 'Who usually speaks in proverbs when people meet under the tree?', "Qui parle souvent en proverbes quand on se réunit sous l'arbre ?", 'The elders',
          ['The elders', 'The babies', 'Nobody', 'Only strangers'], ['Les anciens', 'Les bébés', 'Personne', 'Seulement les étrangers'],
          ex='The waayeel (elders) use maahmaah to give advice without pointing at anyone. A proverb says: "Kor waayeel waa wada indho", an elder is all eyes.',
          exf="Les waayeel (anciens) utilisent les maahmaah pour conseiller sans viser personne. Un proverbe dit : « Kor waayeel waa wada indho », un ancien n'est qu'yeux.")),
    (13, act(None, 'Fadhiiso, dhegayso maahmaahda.', 'sit', 'elder', ['stand', 'come', 'water'], '"Fadhiiso, dhegayso" = sit and listen.', "« Fadhiiso, dhegayso » = assieds-toi et écoute.")),
    (17, m(None, 'Which word means "wisdom"?', 'Quel mot veut dire « sagesse » ?', 'Xikmad', ['Xikmad', 'Biyo', 'Durbaan', 'Aqal'])),
])

A = 'so-k2c2-'
C2 = topic(A, [
    ('Far', 'Finger', 'Doigt', None, None),
    ('Fool', 'Face', 'Visage', None, None),
    ('Far keliya fool ma dhaqdo', 'One finger cannot wash a face', 'Un seul doigt ne lave pas un visage',
     '"Far" = finger, "keliya" = alone, "fool" = face, "ma dhaqdo" = does not wash.', "« Far » = doigt, « keliya » = seul, « fool » = visage, « ma dhaqdo » = ne lave pas."),
    ('Wadajir', 'Together', 'Ensemble', None, None),
    ('Caawi', 'Help', 'Aide', None, None),
    ('Shaqo', 'Work', 'Travail', None, None),
], [
    (1, m(None, 'Awoowe: "Far keliya fool ma dhaqdo." What does it say?', 'Awoowe : « Far keliya fool ma dhaqdo. » Que dit-il ?', 'One finger cannot wash a face',
          ['One finger cannot wash a face', 'Wash your hands', 'Fingers are strong', 'Wash your face'],
          ['Un seul doigt ne lave pas un visage', 'Lave-toi les mains', 'Les doigts sont forts', 'Lave-toi le visage'],
          talk=talk('elder', 'Far keliya fool ma dhaqdo.', False))),
    (5, m(None, 'What does the proverb teach?', 'Que nous apprend ce proverbe ?', 'Together we are strong',
          ['Together we are strong', 'Stay alone', 'Fingers are strong', 'Never help others'],
          ['Ensemble nous sommes forts', 'Reste seul', 'Les doigts sont forts', "N'aide jamais les autres"],
          ex='One finger alone cannot wash a face: we need each other. "Wadajir" = together.',
          exf="Un doigt seul ne lave pas un visage : nous avons besoin les uns des autres. « Wadajir » = ensemble.")),
    (9, m(None, "The whole street helps to fix Awoowe's roof. Which proverb fits?", "Toute la rue aide à réparer le toit d'Awoowe. Quel proverbe convient ?", 'Far keliya fool ma dhaqdo',
          ['Far keliya fool ma dhaqdo', 'Roob baa imanaya', 'Waan gaajaysanahay', 'Dhib ma leh'])),
    (13, act(None, 'Kaalay, aan wadajir u shaqayno.', 'come', 'woman', ['sit', 'stand', 'basket'], '"Aan wadajir u shaqayno" = let us work together.', "« Aan wadajir u shaqayno » = travaillons ensemble.")),
    (17, m(None, 'Which word means "together"?', 'Quel mot veut dire « ensemble » ?', 'Wadajir', ['Wadajir', 'Far', 'Fool', 'Fog'])),
])

A = 'so-k2c3-'
C3 = topic(A, [
    ('Dhul', 'Land, ground', 'Terre, pays', None, None),
    ('Dhaayo', 'Eyes', 'Yeux', '"Dhaayo" = eyes, a word of poems and proverbs; everyday "indho".', "« Dhaayo » = yeux, un mot des poèmes et des proverbes ; au quotidien « indho »."),
    ('Socdaal', 'Travel, a journey', 'Voyage', None, None),
    ('Weydii', 'Ask', 'Demande', None, None),
    ('Jid', 'Road, way', 'Route, chemin', None, None),
    ("Nimaan dhul marin dhaayo la'", 'Who has not travelled has no eyes', "Qui n'a pas voyagé n'a pas d'yeux",
     '"Nimaan" = a man who does not, "dhul marin" = travel the land, "dhaayo la\'" = without eyes.',
     "« Nimaan » = l'homme qui ne ... pas, « dhul marin » = parcourir le pays, « dhaayo la' » = sans yeux."),
], [
    (1, m(None, 'Awoowe: "Nimaan dhul marin dhaayo la\'." What does it say?', "Awoowe : « Nimaan dhul marin dhaayo la'. » Que dit-il ?", 'Who has not travelled has no eyes',
          ['Who has not travelled has no eyes', 'Roads are long', 'Never leave home', 'Close your eyes'],
          ["Qui n'a pas voyagé n'a pas d'yeux", 'Les routes sont longues', 'Ne quitte jamais la maison', 'Ferme les yeux'],
          talk=talk('elder', "Nimaan dhul marin dhaayo la'.", False))),
    (5, m(None, 'What does the proverb teach?', 'Que nous apprend ce proverbe ?', 'Go out, see and learn',
          ['Go out, see and learn', 'Stay at home', 'Walk fast', 'Only elders travel'],
          ['Sors, regarde et apprends', 'Reste à la maison', 'Marche vite', 'Seuls les anciens voyagent'],
          ex='Who has never travelled the land has not really seen: going out, asking and looking makes you wise.',
          exf="Qui n'a jamais parcouru le pays n'a pas vraiment vu : sortir, demander et regarder rend sage.")),
    (9, road(None, 'Jidka waad weydiisay? Waa fiican! Toos u soco.', 'straight', '"Jidka waad weydiisay" = you asked the way: good! Go straight.', "« Jidka waad weydiisay » = tu as demandé le chemin : bien ! Va tout droit.")),
    (13, m(None, 'Cabdi comes back from a long journey and knows many new things. Which proverb fits?', "Cabdi revient d'un long voyage et sait beaucoup de choses nouvelles. Quel proverbe convient ?",
           "Nimaan dhul marin dhaayo la'", ["Nimaan dhul marin dhaayo la'", 'Far keliya fool ma dhaqdo', 'Roob baa imanaya', 'Dhib ma leh'])),
    (17, m(None, 'Which word means "road, way"?', 'Quel mot veut dire « route, chemin » ?', 'Jid', ['Jid', 'Far', 'Aqal', 'Dhul'])),
])

A = 'so-k2c4-'
C4 = topic(A, [
    ('Qunyar', 'Slowly, gently', 'Doucement', None, None),
    ('Qodax', 'Thorn', 'Épine', None, None),
    ('Qunyar socde qodaxi ma mudo', 'Whoever walks slowly is not pricked by thorns', "Qui marche doucement n'est pas piqué par les épines",
     '"Socde" = one who walks, "qodaxi" = thorns, "ma mudo" = does not prick. Go carefully and patiently.',
     "« Socde » = celui qui marche, « qodaxi » = les épines, « ma mudo » = ne pique pas. Va doucement et patiemment."),
    ('Aqoon', 'Knowledge', 'Savoir', None, None),
    ('Iftiin', 'Light', 'Lumière', None, None),
    ("Aqoon la'aan waa iftiin la'aan", 'No knowledge is no light', 'Sans savoir, pas de lumière', '"La\'aan" = without: without knowledge is without light.',
     "« La'aan » = sans : sans savoir, c'est sans lumière."),
    ('Samir', 'Patience', 'Patience', None, None),
], [
    (1, m(None, 'Awoowe: "Qunyar socde qodaxi ma mudo." What does it mean?', "Awoowe : « Qunyar socde qodaxi ma mudo. » Que veut-il dire ?", 'Go slowly and carefully',
          ['Go slowly and carefully', 'Thorns are good', 'Run in the bush', 'Never walk'],
          ['Va doucement et prudemment', 'Les épines sont bonnes', 'Cours dans la brousse', 'Ne marche jamais'],
          talk=talk('elder', 'Qunyar socde qodaxi ma mudo.', False),
          ex='Whoever walks slowly is not pricked by thorns: take your time and you avoid trouble (samir = patience).',
          exf="Qui marche doucement n'est pas piqué par les épines : prends ton temps et tu évites les ennuis (samir = patience).")),
    (5, m(None, 'Awoowe: "Aqoon la\'aan waa iftiin la\'aan." What does it say?', "Awoowe : « Aqoon la'aan waa iftiin la'aan. » Que dit-il ?", 'Learning lights the way',
          ['Learning lights the way', 'Turn off the light', 'Stay in the dark', 'Lamps are dear'],
          ['Le savoir éclaire le chemin', 'Éteins la lumière', 'Reste dans le noir', 'Les lampes sont chères'],
          ex='No knowledge is no light: learning is what lets you see.', exf="Sans savoir, pas de lumière : c'est le savoir qui fait voir.")),
    (9, act(None, 'Roob baa imanaya! Kolayga qaado.', 'basket', 'woman', ['sit', 'come', 'water'], 'The rain is coming: help Hodan with her basket.', "La pluie arrive : aide Hodan avec son panier.")),
    (13, m(None, 'Cabdi carries the full tea tray slowly and spills nothing. Which proverb fits?', 'Cabdi porte doucement le plateau de thé plein et ne renverse rien. Quel proverbe convient ?',
           'Qunyar socde qodaxi ma mudo',
           ['Qunyar socde qodaxi ma mudo', "Nimaan dhul marin dhaayo la'", 'Far keliya fool ma dhaqdo', 'Roob baa imanaya'])),
    (17, m(None, 'Which word means "light"?', 'Quel mot veut dire « lumière » ?', 'Iftiin', ['Iftiin', 'Qodax', 'Jid', 'Xikmad'])),
])

C5 = revision('so-k2c5-', [C1, C2, C3, C4])

C6 = day('so-k2c6-', [
    (1, m(None, "Night at Awoowe's. He says \"Dhegayso maahmaahyada.\" What will he do?", "La nuit chez Awoowe. Il dit « Dhegayso maahmaahyada. » Que va-t-il faire ?", 'Tell proverbs',
          ['Tell proverbs', 'Sleep', 'Cook', 'Leave'], ['Dire des proverbes', 'Dormir', 'Cuisiner', 'Partir'],
          talk=talk('elder', 'Dhegayso maahmaahyada.', False))),
    (4, act(None, 'Fadhiiso, dhegayso.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit and listen.', "Assieds-toi et écoute.")),
    (7, m(None, 'Three friends build a stall together. Which proverb fits?', 'Trois amis construisent un étal ensemble. Quel proverbe convient ?', 'Far keliya fool ma dhaqdo',
          ['Far keliya fool ma dhaqdo', "Nimaan dhul marin dhaayo la'", 'Qunyar socde qodaxi ma mudo', 'Roob baa imanaya'])),
    (10, act(None, 'Biyo keen.', 'water', 'elder', ['basket', 'sit', 'come'], 'Talking makes the grandfather thirsty.', "Parler donne soif au grand-père.")),
    (13, m(None, 'You visit Hargeysa and learn how people live there. Which proverb fits?', 'Tu visites Hargeysa et tu apprends comment on y vit. Quel proverbe convient ?', "Nimaan dhul marin dhaayo la'",
           ["Nimaan dhul marin dhaayo la'", 'Far keliya fool ma dhaqdo', 'Qunyar socde qodaxi ma mudo', 'Dhib ma leh'])),
    (16, m(None, 'Hodan goes to school every day and now reads whole books. Which proverb fits?', "Hodan va à l'école chaque jour et maintenant elle lit des livres entiers. Quel proverbe convient ?",
           "Aqoon la'aan waa iftiin la'aan",
           ["Aqoon la'aan waa iftiin la'aan", "Nimaan dhul marin dhaayo la'", 'Waan gaajaysanahay', 'Xaggee baad u socotaa'])),
], [C1, C2, C3, C4])

C7 = boss('so-k2c7-',
          m(None, 'The proverbs test. Awoowe: "Far keliya..." Finish it.', "L'épreuve des proverbes. Awoowe : « Far keliya... » Termine-le.", 'Far keliya fool ma dhaqdo',
            ['Far keliya fool ma dhaqdo', 'Far keliya qodaxi ma mudo', "Far keliya dhaayo la'", 'Far keliya waa iftiin'], talk=talk('elder', 'Far keliya...', False)),
          m(None, 'Awoowe: "Xikmad baad leedahay!" What does he say?', "Awoowe : « Xikmad baad leedahay ! » Que dit-il ?", 'You have wisdom!',
            ['You have wisdom!', 'You are late!', 'You are a thorn!', 'You forgot!'], ['Tu as de la sagesse !', 'Tu es en retard !', 'Tu es une épine !', 'Tu as oublié !'],
            ex='"Baad leedahay" = you have, "xikmad" = wisdom.', exf="« Baad leedahay » = tu as, « xikmad » = sagesse.", talk=talk('elder', 'Xikmad baad leedahay!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('so-k2c-1', 'Maahmaah: what proverbs are', 'Maahmaah : ce que sont les proverbes', C1),
      ('so-k2c-2', 'Far keliya fool ma dhaqdo: together we are strong', 'Far keliya fool ma dhaqdo : ensemble nous sommes forts', C2),
      ('so-k2c-3', "Nimaan dhul marin dhaayo la': go out and see", "Nimaan dhul marin dhaayo la' : sors et regarde", C3),
      ('so-k2c-4', 'Qunyar socde: patience, and knowledge', 'Qunyar socde : la patience, et le savoir', C4),
      ('so-k2c-5', 'Revision: the proverbs chest', 'Révision : le coffre des proverbes', C5),
      ('so-k2c-6', 'Maahmaah habeenkii: proverbs at night', 'Maahmaah habeenkii : des proverbes la nuit', C6),
      ('so-k2c-7', 'The proverbs test', "L'épreuve des proverbes", C7)]

if __name__ == '__main__':
    lk.write(START, END, 2, {1: S1, 2: S2, 3: S3})
