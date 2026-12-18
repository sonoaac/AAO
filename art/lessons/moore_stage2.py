"""Mooré stage 2, Na-yiri (the chief's courtyard): 3 sections x 7 lessons (12/17, notes/moore-plan.md).
Mirrors IGBO stage 2 ("At the Obi") lesson for lesson:
  1 At the chief's courtyard: Ne y waoongo / Kẽ, water first for the guest (sãana), barka wʋsgo + yel ka be, sorry,
    Wa! Kẽng! Tibo's bendre + the warba dance, gʋya (kola nuts) for the guest, Naaba's test
  2 Questions and answers: ãnda / bõe, bɛɛ + the crossroads, wãna + counting ku (yams), bõe yĩnga / bala
  3 Yel-bũna (proverbs), all taken from the SIL Mooré dictionary, which gives each one with its meaning:
    Sõng-taabã yĩng yɩt tɩ vɩɩmã yaa noogo (helping each other makes life pleasant), Yik pĩnd são kẽn-fãoodem
    (rising early beats rushing), Gãm rũndã são gãm beoogo (a hold today beats a hold tomorrow), Yol-vɩʋʋg pa tilgd ye
    (an empty bag does not stand up). A native speaker must confirm them.
Numbers come AFTER the thing, with "a": ku a yiibu (two yams). Counting: yembre, yiibu, tãabo, naase, nu.
Re-run AFTER moore_stage1.py:  python art/lessons/moore_stage2.py   (every line needs native review)"""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('lk', Path(__file__).resolve().parent / 'moore_kit.py')
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
m, ty, talk, road, act = lk.m, lk.ty, lk.talk, lk.road, lk.act
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
START, END = '  // >>> stage-2 (art/lessons/moore_stage2.py)', '  // <<< stage-2'


def count(i, line, n, npc, ex, exf):
    """`npc` asks for n yams (ku) in the chief's courtyard; the learner hands them over one by one, then gives."""
    lo = max(1, min(n - 1, 7))
    opts = [str(k) for k in range(lo, lo + 4)]
    who = lk.WHO[npc]
    return m(i, f'{who} asks: "{line}" Give the right number.', f'{who} demande : « {line} » Donne le bon nombre.',
             str(n), opts, opts, str(n), ex, exf, act={'scene': 'obi', 'line': line, 'npc': npc, 'count': 'yam'})


# ══ Section 1: at the chief's courtyard (Igbo: Nnọọ n'Obi / Biko na Daalụ / Ndo / Obinna's dance / revision / ọjị / council) ══
A = 'mo-k2a1-'
A1 = topic(A, [
    ('Na-yiri', "The chief's house, the palace", 'La cour du chef, le palais', '"Naaba" = chief, "yiri" = house: na-yiri = the chief\'s house.',
     "« Naaba » = chef, « yiri » = maison : na-yiri = la maison du chef."),
    ('Sãana', 'Guest, stranger', 'Invité, étranger', None, None),
    ('Sãan-deegre', 'Hospitality', 'Hospitalité', '"Sãana" = guest, "deegre" = welcome: taking care of the guest.', "« Sãana » = invité, « deegre » = accueil : bien recevoir l'invité."),
    ('Kẽ', 'Come in, enter', 'Entre', None, None),
    ('Zĩnd ka', 'Sit here', 'Assieds-toi ici', '"Zĩnd" = sit, "ka" = here.', "« Zĩnd » = assieds-toi, « ka » = ici."),
    ('Naaba', 'Chief', 'Chef', '"Naaba" = chief; the Mogho Naaba is the king of the Mossi in Ouagadougou.', "« Naaba » = chef ; le Mogho Naaba est le roi des Mossi à Ouagadougou."),
], [
    (1, m(None, 'You arrive at the chief\'s courtyard. Rasmata says "Ne y waoongo! Kẽ!" What does she mean?', "Tu arrives à la cour du chef. Rasmata dit « Ne y waoongo ! Kẽ ! » Que veut-elle dire ?",
          'Welcome! Come in!', ['Welcome! Come in!', 'Goodbye! Go home!', 'Sit down! Eat!', 'Good night! Sleep!'],
          ['Bienvenue ! Entre !', 'Au revoir ! Rentre !', 'Assieds-toi ! Mange !', 'Bonne nuit ! Dors !'],
          talk=talk('woman', 'Ne y waoongo! Kẽ!', True, 'Barka!'))),
    (4, act(None, 'Ne y waoongo. Zĩnd ka.', 'sit', 'elder', ['stand', 'come', 'water'], 'The chief welcomes you and asks you to sit here.',
            "Le chef t'accueille et te demande de t'asseoir ici.")),
    (7, m(None, 'A guest arrives. What do the Mossi give first?', 'Un invité arrive. Que donnent les Mossi en premier ?', 'Water to drink',
          ['Water to drink', 'A gift of money', 'Nothing until he asks', 'A song'], ["De l'eau à boire", "Un cadeau d'argent", "Rien jusqu'à ce qu'il demande", 'Une chanson'],
          ex='Sãan-deegre: the guest is first given fresh water (koom) to drink, with both hands, and only then asked for news.',
          exf="Sãan-deegre : on donne d'abord à l'invité de l'eau fraîche (koom) à boire, des deux mains, et ensuite seulement on demande les nouvelles.")),
    (11, act(None, 'Wa ne koom n kõ sãana.', 'water', 'woman', ['sit', 'come', 'basket'], '"Wa ne koom n kõ sãana" = bring water and give it to the guest.', "« Wa ne koom n kõ sãana » = apporte de l'eau et donne-la à l'invité.")),
    (14, m(None, 'Which word means "guest"?', 'Quel mot veut dire « invité » ?', 'Sãana', ['Sãana', 'Naaba', 'Zoa', 'Biiga'])),
    (17, act(None, 'Sãana, wa ka.', 'come', 'woman', ['sit', 'stand', 'basket'], 'Rasmata calls the guest over: you!', "Rasmata appelle l'invité : toi !")),
])

A = 'mo-k2a2-'
A2 = topic(A, [
    ('Barka wʋsgo', 'Thank you very much', 'Merci beaucoup', '"Wʋsgo" = a lot: thank you very much.', "« Wʋsgo » = beaucoup : merci beaucoup."),
    ('Yel ka be', 'No problem', 'Pas de problème', '"Yelle" = a problem, "ka be" = is not there: there is no problem.', "« Yelle » = un problème, « ka be » = n'est pas là : pas de problème."),
    ('Ku', 'Yam', 'Igname', None, None),
    ('Kõ-m', 'Give me', 'Donne-moi', '"Kõ" = give, "-m" = me.', "« Kõ » = donne, « -m » = moi."),
    ('Rɩk', 'Take', 'Prends', None, None),
    ('Nanguri', 'Peanuts, groundnuts', 'Arachides', None, None),
], [
    (1, act(None, 'Kõ-m koom tɩ m yũ.', 'water', 'elder', ['sit', 'come', 'basket'], '"Kõ-m koom tɩ m yũ" = give me water to drink: the chief asks.',
            "« Kõ-m koom tɩ m yũ » = donne-moi de l'eau à boire : le chef demande.")),
    (5, m(None, 'The chief thanks you: "Barka wʋsgo!" What do you answer?', 'Le chef te remercie : « Barka wʋsgo ! » Que réponds-tu ?', 'Yel ka be',
          ['Yel ka be', 'Barka wʋsgo', 'Ne y yibeoogo', 'Kẽ'], ex='"Yel ka be" = no problem, it is nothing.', exf="« Yel ka be » = pas de problème, ce n'est rien.",
          talk=talk('elder', 'Barka wʋsgo!', True, 'Yel ka be!'))),
    (9, act(None, 'Wa ne ku n kõ-m.', 'giveyam', 'woman', ['water', 'sit', 'come'], '"Wa ne ku n kõ-m" = bring the yam and give it to me.', "« Wa ne ku n kõ-m » = apporte l'igname et donne-la-moi.")),
    (13, m(None, 'Noaga holds out peanuts: "Rɩk!" What does he say?', 'Noaga tend des arachides : « Rɩk ! » Que dit-il ?', 'Take!',
           ['Take!', 'Give!', 'Eat!', 'Go!'], ['Prends !', 'Donne !', 'Mange !', 'Va !'], talk=talk('ugo', 'Rɩk nanguri!', False, 'Barka!'))),
    (17, act(None, 'Rɩk gũndgu.', 'basket', 'woman', ['sit', 'water', 'yam'], 'Help her: take the basket.', "Aide-la : prends le panier.")),
])

A = 'mo-k2a3-'
A3 = topic(A, [
    ('Mam tudgame', 'I made a mistake', 'Je me suis trompé', '"Tudgi" = make a mistake.', "« Tudgi » = se tromper."),
    ('A lʋɩɩme', 'It fell', 'Ça est tombé', '"Lʋɩ" = fall.', "« Lʋɩ » = tomber."),
    ('Maan-m sugri', 'Forgive me', 'Pardonne-moi', None, None),
    ('Da maan yɩɩre', 'Do not worry', "Ne t'inquiète pas", '"Yɩɩre" = worry; "da … " = do not.', "« Yɩɩre » = souci ; « da … » = ne … pas."),
    ('Gũus f menga', 'Be careful', 'Fais attention à toi', '"Gũus" = watch, "f menga" = yourself.', "« Gũus » = surveille, « f menga » = toi-même."),
    ('Yaafa', 'Sorry', 'Désolé', None, None),
], [
    (2, act(None, 'Gũndgã lʋɩɩme! Rɩk-a.', 'basket', 'woman', ['sit', 'come', 'water'], '"Lʋɩɩme" = it fell; "rɩk-a" = pick it up.',
            "« Lʋɩɩme » = c'est tombé ; « rɩk-a » = ramasse-le.")),
    (5, m(None, 'You give the chief salt instead of water. What do you say?', "Tu donnes du sel au chef au lieu de l'eau. Que dis-tu ?", 'Mam tudgame, maan-m sugri',
          ['Mam tudgame, maan-m sugri', 'Yel ka be', 'Barka wʋsgo', 'Ne y waoongo'],
          ex='"Mam tudgame" = I made a mistake; "maan-m sugri" = forgive me.', exf="« Mam tudgame » = je me suis trompé ; « maan-m sugri » = pardonne-moi.")),
    (9, m(None, 'The chief answers "Da maan yɩɩre." What does he mean?', 'Le chef répond « Da maan yɩɩre. » Que veut-il dire ?', 'Do not worry',
          ['Do not worry', 'Go away', 'Bring more', 'Sit down'], ["Ne t'inquiète pas", 'Va-t-en', 'Apporte encore', 'Assieds-toi'],
          talk=talk('elder', 'Da maan yɩɩre.', False))),
    (13, m(None, 'Rasmata cuts her hand. What do you say?', 'Rasmata se coupe la main. Que dis-tu ?', 'Yaafa',
           ['Yaafa', 'Mam tudgame', 'Ne y waoongo', 'Rɩk'], ex='"Yaafa" = sorry, when someone is hurt. "Maan-m sugri" = forgive me, for your own mistake.',
           exf="« Yaafa » = désolé, quand quelqu'un a mal. « Maan-m sugri » = pardonne-moi, pour ta propre erreur.")),
    (17, m(None, 'The ground is slippery. Noaga says "Gũus f menga!" What does he mean?', 'Le sol est glissant. Noaga dit « Gũus f menga ! » Que veut-il dire ?', 'Be careful!',
           ['Be careful!', 'Run!', 'Sit down!', 'Thank you!'], ['Fais attention !', 'Cours !', 'Assieds-toi !', 'Merci !'],
           talk=talk('ugo', 'Gũus f menga!', False))),
])

A = 'mo-k2a4-'
A4 = topic(A, [
    ('Bendre', 'Calabash drum', 'Tambour-calebasse', '"Bendre" = a big calabash with a skin on top: the talking drum of the Mossi court.',
     "« Bendre » = une grande calebasse couverte d'une peau : le tambour parleur de la cour mossi."),
    ('Warba', 'Warba (a Mossi dance)', 'Warba (une danse mossi)', '"Warba" = a Mossi dance with quick steps and shaking shoulders, to drums.',
     "« Warba » = une danse mossi aux pas rapides, les épaules qui vibrent, au son des tambours."),
    ('Sao', 'Dance', 'Danse', None, None),
    ('Yɩɩlle', 'Song', 'Chanson', None, None),
    ('Wa', 'Come', 'Viens', None, None),
    ('Kẽng', 'Go', 'Va', None, None),
    ('Masã', 'Now', 'Maintenant', None, None),
], [
    (1, m(None, 'Tibo beats his bendre. What is a bendre?', 'Tibo frappe son bendre. Qu\'est-ce qu\'un bendre ?', 'A calabash drum',
          ['A calabash drum', 'A flute', 'A cooking pot', 'A chair'], ['Un tambour-calebasse', 'Une flûte', 'Une marmite', 'Une chaise'])),
    (4, act(None, 'Yik!', 'stand', 'obinna', ['sit', 'left', 'water'], '"Yik" = stand up.', "« Yik » = lève-toi.", seated=True)),
    (7, act(None, 'Wa ka!', 'come', 'obinna', ['sit', 'right', 'basket'], '"Wa ka" = come here.', "« Wa ka » = viens ici.")),
    (10, act(None, 'Kẽng rɩtgo!', 'right', 'obinna', ['left', 'sit', 'water'], '"Kẽng rɩtgo" = go to the right.', "« Kẽng rɩtgo » = va à droite.")),
    (13, act(None, 'Kẽng goabga!', 'left', 'obinna', ['right', 'sit', 'basket'], '"Kẽng goabga" = go to the left.', "« Kẽng goabga » = va à gauche.")),
    (16, act(None, 'Sao warba!', 'dance', 'obinna', ['sit', 'left', 'right'], '"Sao!" = dance!', "« Sao ! » = danse !")),
    (19, act(None, 'Yaa sõama! Masã, zĩnd.', 'sit', 'obinna', ['stand', 'dance', 'water'], '"Masã" = now; "zĩnd" = sit down.', "« Masã » = maintenant ; « zĩnd » = assieds-toi.")),
])

A5 = revision('mo-k2a5-', [A1, A2, A3, A4])

A6 = day('mo-k2a6-', [
    (1, m(None, "Evening at the chief's courtyard. He asks \"Ne y zaabre! Laafɩ bee?\" What do you answer?", "Le soir à la cour du chef. Il demande « Ne y zaabre ! Laafɩ bee ? » Que réponds-tu ?", 'Laafɩ bala, Naaba',
          ['Laafɩ bala, Naaba', 'Laafɩ bala, zoa', 'Wẽnd na gãneg-y bãane', 'Rɩk'], talk=talk('elder', 'Ne y zaabre! Laafɩ bee?', True, 'Laafɩ bala, Naaba!'))),
    (4, m(None, 'The chief offers the guest kola nuts (gʋya). What do they mean?', 'Le chef offre des noix de cola (gʋya) à l\'invité. Que veulent-elles dire ?', 'Welcome and friendship',
          ['Welcome and friendship', 'Go away', 'You must pay', 'Nothing'], ['Bienvenue et amitié', 'Va-t-en', 'Tu dois payer', 'Rien'],
          ex='Gʋʋre (the kola nut, plural gʋya) is shared with guests and at weddings and namings: a sign of welcome and good will.',
          exf="La gʋʋre (noix de cola, pluriel gʋya) se partage avec les invités, aux mariages et aux baptêmes : un signe d'accueil et d'amitié.")),
    (6, act(None, 'Zĩnd ka.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit when you are told.', "Assieds-toi quand on te le dit.")),
    (9, act(None, 'Wa ne koom n kõ sãana.', 'water', 'woman', ['basket', 'sit', 'come'], 'Water for the guest first.', "D'abord l'eau pour l'invité.")),
    (12, act(None, 'Wa ne ku n kõ-m.', 'giveyam', 'elder', ['water', 'sit', 'come'], 'The chief asks for the yam.', "Le chef demande l'igname.")),
    (15, act(None, 'Yik! Sao!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Tibo plays the bendre: dance!', "Tibo joue du bendre : danse !")),
    (18, m(None, "You step on Noaga's foot while dancing. What do you say?", 'Tu marches sur le pied de Noaga en dansant. Que dis-tu ?', 'Maan-m sugri',
           ['Maan-m sugri', 'Ne y waoongo', 'Kẽ', 'Sao'])),
], [A1, A2, A3, A4])

A7 = boss('mo-k2a7-',
          m(None, "The chief's test. You arrive while the chief and two old men sit in the shade. What do you do?", "L'épreuve du chef. Tu arrives quand le chef et deux vieillards sont assis à l'ombre. Que fais-tu ?",
            'Crouch a little and greet them all, the chief first', ['Crouch a little and greet them all, the chief first', 'Greet only the youngest', 'Say nothing and sit', 'Shout from the street'],
            ["T'accroupir un peu et les saluer tous, le chef en premier", 'Saluer seulement le plus jeune', "Ne rien dire et s'asseoir", 'Crier depuis la rue'],
            ex='Come close, crouch a little (rõbende) and greet them all, the chief first: "Ne y yibeoogo, Naaba".',
            exf="Approche, accroupis-toi un peu (rõbende) et salue-les tous, le chef en premier : « Ne y yibeoogo, Naaba ».",
            talk=talk('elder', 'Ne y waoongo!', True, 'Barka, Naaba!')),
          m(None, 'The chief: "Fo yaa biig sõngo!" What are you?', "Le chef : « Fo yaa biig sõngo ! » Que es-tu ?", 'A good child',
            ['A good child', 'A hungry child', 'A late child', 'A lost child'], ['Un bon enfant', 'Un enfant affamé', 'Un enfant en retard', 'Un enfant perdu'],
            ex='"Biig sõngo" = a good, well-behaved child. Your title for this stage!', exf="« Biig sõngo » = un bon enfant, bien élevé. Ton titre !",
            talk=talk('elder', 'Yaa sõama! Fo yaa biig sõngo!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('mo-k2a-1', "Ne y waoongo! Arriving at the chief's courtyard", "Ne y waoongo ! Arriver à la cour du chef", A1),
      ('mo-k2a-2', 'Barka wʋsgo, yel ka be: thank you and no problem', 'Barka wʋsgo, yel ka be : merci et pas de problème', A2),
      ('mo-k2a-3', 'Maan-m sugri! Saying sorry', 'Maan-m sugri ! Demander pardon', A3),
      ('mo-k2a-4', "Wa! Kẽng! Tibo's bendre and the warba", "Wa ! Kẽng ! Le bendre de Tibo et la warba", A4),
      ('mo-k2a-5', "Revision: the chief's chest", 'Révision : le coffre du chef', A5),
      ('mo-k2a-6', "Gʋya: an evening at the chief's courtyard", "Gʋya : une soirée à la cour du chef", A6),
      ('mo-k2a-7', "The chief's test", "L'épreuve du chef", A7)]

# ══ Section 2: questions and answers (Igbo: onye / gịnị, ebee + road, olee mgbe / ole + yams, maka gịnị) ══
A = 'mo-k2b1-'
B1 = topic(A, [
    ('Ãnda?', 'Who?', 'Qui ?', None, None),
    ('Bõe?', 'What?', 'Quoi ?', None, None),
    ('Yaa bõe?', 'What is it?', "Qu'est-ce que c'est ?", '"Yaa" = it is, "bõe" = what.', "« Yaa » = c'est, « bõe » = quoi."),
    ('Ãnd n wa?', 'Who came?', 'Qui est venu ?', None, None),
    ('Woto', 'Like this, so', 'Comme ça', None, None),
    ('Yaa sɩda', 'It is true', "C'est vrai", '"Sɩda" = the truth.', "« Sɩda » = la vérité."),
], [
    (1, m(None, 'Someone knocks. The chief asks "Ãnd n wa?" What does he want to know?', 'On frappe. Le chef demande « Ãnd n wa ? » Que veut-il savoir ?', 'Who came',
          ['Who came', 'What time it is', 'Where you live', 'How you are'], ['Qui est venu', "Quelle heure il est", 'Où tu habites', 'Comment tu vas'],
          talk=talk('elder', 'Ãnd n wa?', False, 'Mam la!'))),
    (4, m(None, 'Noaga holds up a calabash drum. "Yaa bõe?" What is the answer?', 'Noaga montre un tambour-calebasse. « Yaa bõe ? » Quelle est la réponse ?', 'Yaa bendre',
          ['Yaa bendre', 'Yaa ku', 'Yaa koom', 'Yaa goeele'], talk=talk('ugo', 'Yaa bõe?', False))),
    (8, m(None, 'Which word asks "who?"', 'Quel mot demande « qui ? »', 'Ãnda', ['Ãnda', 'Bõe', 'Bɛɛ', 'Wãna'])),
    (11, m(None, 'Rasmata: "Tibo yaa bendre maanda." Noaga answers "Yaa sɩda!" What does he say?', 'Rasmata : « Tibo yaa bendre maanda. » Noaga répond « Yaa sɩda ! » Que dit-il ?', 'It is true!',
           ['It is true!', 'It is a lie!', 'I do not know!', 'Who?'], ["C'est vrai !", "C'est faux !", 'Je ne sais pas !', 'Qui ?'])),
    (14, act(None, 'Kõ-m koom tɩ m yũ.', 'water', 'elder', ['basket', 'sit', 'come'], 'The chief is thirsty.', "Le chef a soif.")),
    (17, ty(None, 'Ask "What is it?"', "Demande « Qu'est-ce que c'est ? »", 'Yaa bõe')),
])

A = 'mo-k2b2-'
B2 = topic(A, [
    ('Bɛɛ?', 'Where is?', 'Où est ?', '"Raagã bɛɛ?" = where is the market?', "« Raagã bɛɛ ? » = où est le marché ?"),
    ('Yɛ?', 'Where?', 'Où ?', None, None),
    ('Fo kẽnda yɛ?', 'Where are you going?', 'Où vas-tu ?', '"Kẽnda" = are going.', "« Kẽnda » = vas."),
    ('Mam kẽnda zakẽ', 'I am going home', 'Je rentre à la maison', '"Zakẽ" = at home, to the house.', "« Zakẽ » = à la maison."),
    ('Pẽ', 'Near', 'Près', None, None),
    ('Zãrga', 'Far', 'Loin', None, None),
], [
    (1, m(None, 'Noaga meets you on the road. What does he ask?', 'Noaga te croise sur la route. Que demande-t-il ?', 'Where are you going?',
          ['Where are you going?', 'What is your name?', 'How are you?', 'Who came?'], ['Où vas-tu ?', "Comment tu t'appelles ?", 'Ça va ?', 'Qui est venu ?'],
          talk=talk('ugo', 'Fo kẽnda yɛ?', False, 'Mam kẽnda zakẽ!'))),
    (4, road(None, 'Raagã bɛɛ? Kẽng susi!', 'straight', 'Where is the market? Go straight.', "Où est le marché ? Va tout droit.")),
    (7, road(None, 'Lekollã bɛɛ? Gõdg rɩtgo!', 'right', 'Where is the school? Turn right.', "Où est l'école ? Tourne à droite.")),
    (10, m(None, '"Lekollã pẽ." Is the school near or far?', "« Lekollã pẽ. » L'école est près ou loin ?", 'Near',
           ['Near', 'Far', 'Closed', 'New'], ['Près', 'Loin', 'Fermée', 'Nouvelle'])),
    (13, road(None, 'Zakã bɛɛ? Gõdg goabga!', 'left', 'Where is home? Turn left.', "Où est la maison ? Tourne à gauche.")),
    (16, m(None, 'Ouagadougou is a day away on foot. Is it near or far?', 'Ouagadougou est à un jour de marche. Près ou loin ?', 'Zãrga',
           ['Zãrga', 'Pẽ', 'Ka', 'Zakẽ'])),
    (19, road(None, 'Lebg n kuili!', 'back', 'Go back home.', "Retourne à la maison.")),
])

A = 'mo-k2b3-'
B3 = topic(A, [
    ('Wãna?', 'How many? How much?', 'Combien ?', None, None),
    ('Yembre', 'One', 'Un', '"Yembre" = one when you count; with things "a ye": ku a ye = one yam.', "« Yembre » = un quand on compte ; avec les choses « a ye » : ku a ye = une igname."),
    ('Yiibu', 'Two', 'Deux', '"Ku a yiibu" = two yams: the number comes AFTER the thing, with "a".', "« Ku a yiibu » = deux ignames : le nombre vient APRÈS la chose, avec « a »."),
    ('Tãabo', 'Three', 'Trois', None, None),
    ('Naase', 'Four', 'Quatre', None, None),
    ('Nu', 'Five', 'Cinq', None, None),
], [
    (2, count(None, 'Kõ-m ku a ye.', 1, 'elder', '"Ku a ye" = one yam. The number comes AFTER the thing.',
              "« Ku a ye » = une igname. Le nombre vient APRÈS la chose.")),
    (5, count(None, 'Wa ne ku a yiibu.', 2, 'woman', 'Ku a yiibu = two yams.', "Ku a yiibu = deux ignames.")),
    (8, count(None, 'Kõ-m ku a tãabo.', 3, 'ugo', 'Ku a tãabo = three yams.', "Ku a tãabo = trois ignames.")),
    (11, m(None, 'Count in Mooré: yembre, yiibu, … What comes next?', 'Compte en mooré : yembre, yiibu, … Qu\'est-ce qui vient ensuite ?', 'Tãabo',
           ['Tãabo', 'Naase', 'Nu', 'Yembre'])),
    (14, count(None, 'Mam data ku a naase.', 4, 'elder', '"Mam data" = I want. Ku a naase = four yams.', "« Mam data » = je veux. Ku a naase = quatre ignames.")),
    (18, count(None, 'Wa ne ku a nu.', 5, 'woman', 'Ku a nu = five yams.', "Ku a nu = cinq ignames.")),
])

A = 'mo-k2b4-'
B4 = topic(A, [
    ('Wakat bõe?', 'When? What time?', 'Quand ? Quelle heure ?', '"Wakat" = time.', "« Wakat » = le temps, l'heure."),
    ('Bõe yĩnga?', 'Why?', 'Pourquoi ?', '"Bõe yĩnga" = for what.', "« Bõe yĩnga » = pour quoi."),
    ('Bala', 'Because', 'Parce que', None, None),
    ('Saagã watame', 'The rain is coming', 'La pluie arrive', '"Saaga" = rain, "watame" = is coming.', "« Saaga » = pluie, « watame » = arrive."),
    ('Kom n tar-m', 'I am hungry', "J'ai faim", '"Kom" = hunger: hunger has me.', "« Kom » = la faim : la faim me tient."),
    ('Ko-yũudu', 'Thirst', 'Soif', None, None),
], [
    (1, m(None, 'Noaga asks "Bõe yĩnga?" What does he want to know?', 'Noaga demande « Bõe yĩnga ? » Que veut-il savoir ?', 'Why',
          ['Why', 'When', 'Who', 'Where'], ['Pourquoi', 'Quand', 'Qui', 'Où'])),
    (4, m(None, '"Mam ka kẽng raagã ye, bala saagã watame." Why does Rasmata stay home?', "« Mam ka kẽng raagã ye, bala saagã watame. » Pourquoi Rasmata reste-t-elle ?", 'Because the rain is coming',
          ['Because the rain is coming', 'Because she is hungry', 'Because it is night', 'Because the market is far'],
          ['Parce que la pluie arrive', "Parce qu'elle a faim", "Parce qu'il fait nuit", 'Parce que le marché est loin'],
          talk=talk('woman', 'Mam ka kẽng raagã ye, bala saagã watame.', False))),
    (8, m(None, 'Noaga rubs his belly: "Kom n tar-m!" What is wrong?', 'Noaga se frotte le ventre : « Kom n tar-m ! » Qu\'est-ce qui ne va pas ?', 'He is hungry',
          ['He is hungry', 'He is thirsty', 'He is tired', 'He is cold'], ['Il a faim', 'Il a soif', 'Il est fatigué', 'Il a froid'],
          talk=talk('ugo', 'Kom n tar-m!', False))),
    (11, m(None, 'Which words ask "when?"', 'Quels mots demandent « quand ? »', 'Wakat bõe', ['Wakat bõe', 'Bõe yĩnga', 'Ãnda', 'Wãna'])),
    (14, act(None, 'Saagã watame! Rɩk gũndgu.', 'basket', 'woman', ['sit', 'water', 'yam'], 'The rain is coming: take the basket in.', "La pluie arrive : rentre le panier.")),
    (18, m(None, 'You walked far in the sun. What do you need?', 'Tu as marché loin au soleil. De quoi as-tu besoin ?', 'Koom',
           ['Koom', 'Bugum', 'Saaga', 'Goeele'], ex='Ko-yũudu = thirst: you need koom (water).', exf="Ko-yũudu = la soif : il te faut du koom (eau).")),
])

B5 = revision('mo-k2b5-', [B1, B2, B3, B4])

B6 = day('mo-k2b6-', [
    (1, m(None, 'The chief asks "Ãnd n wa?" when you arrive. What do you say?', 'Le chef demande « Ãnd n wa ? » à ton arrivée. Que dis-tu ?', 'Mam la',
          ['Mam la', 'Yaa bõe', 'Bõe yĩnga', 'Wãna'], ex='"Mam la" = it is me.', exf="« Mam la » = c'est moi.", talk=talk('elder', 'Ãnd n wa?', False))),
    (4, road(None, 'Raagã bɛɛ? Kẽng susi!', 'straight', 'Show Noaga the way to the market.', "Montre à Noaga le chemin du marché.")),
    (7, count(None, 'Kõ-m ku a yiibu.', 2, 'woman', 'Two yams.', "Deux ignames.")),
    (10, m(None, 'Rasmata asks "Fo kẽnda yɛ?" What do you answer?', 'Rasmata demande « Fo kẽnda yɛ ? » Que réponds-tu ?', 'Mam kẽnda zakẽ',
           ['Mam kẽnda zakẽ', 'Yaa sɩda', 'Ku a yiibu', 'Bala'])),
    (13, act(None, 'Saagã watame! Rɩk gũndgu.', 'basket', 'woman', ['sit', 'water', 'yam'], 'Help her before the rain.', "Aide-la avant la pluie.")),
    (16, count(None, 'Mam data ku a tãabo.', 3, 'elder', 'Three yams for the chief.', "Trois ignames pour le chef.")),
    (19, m(None, 'The chief asks why you are late. You answer "… bala saagã watame." What did you say?', "Le chef demande pourquoi tu es en retard. Tu réponds « … bala saagã watame. » Qu'as-tu dit ?",
           'Because the rain came', ['Because the rain came', 'Because I was hungry', 'Because it is far', 'Because of the drum'],
           ['Parce que la pluie est venue', "Parce que j'avais faim", "Parce que c'est loin", 'À cause du tambour'])),
], [B1, B2, B3, B4])

B7 = boss('mo-k2b7-',
          m(None, 'The questions test. The chief holds up four kola nuts: "Gʋya wãna?" What is the answer?', "L'épreuve des questions. Le chef montre quatre noix de cola : « Gʋya wãna ? » Quelle est la réponse ?",
            'Gʋya a naase', ['Gʋya a naase', 'Gʋya a tãabo', 'Gʋya a nu', 'Gʋya a yiibu'], talk=talk('elder', 'Gʋya wãna?', False),
            ex='"Wãna?" = how many? Four = naase: gʋya a naase.', exf="« Wãna ? » = combien ? Quatre = naase : gʋya a naase."),
          m(None, 'The chief smiles: "Fo bãngame!" What does he say?', "Le chef sourit : « Fo bãngame ! » Que dit-il ?", 'You know it!',
            ['You know it!', 'You are wrong!', 'Go home!', 'Ask again!'], ['Tu le sais !', 'Tu te trompes !', 'Rentre chez toi !', 'Redemande !'],
            ex='"Bãnge" = know: fo bãngame = you know (it).', exf="« Bãnge » = savoir : fo bãngame = tu sais.",
            talk=talk('elder', 'Fo bãngame!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('mo-k2b-1', 'Ãnda? Bõe? Who and what', 'Ãnda ? Bõe ? Qui et quoi', B1),
      ('mo-k2b-2', 'Bɛɛ? Fo kẽnda yɛ? Where', 'Bɛɛ ? Fo kẽnda yɛ ? Où', B2),
      ('mo-k2b-3', 'Wãna? Counting yams', 'Wãna ? Compter les ignames', B3),
      ('mo-k2b-4', 'Wakat bõe? Bõe yĩnga? When and why', 'Wakat bõe ? Bõe yĩnga ? Quand et pourquoi', B4),
      ('mo-k2b-5', 'Revision: the questions chest', 'Révision : le coffre des questions', B5),
      ('mo-k2b-6', 'A day of questions', 'Une journée de questions', B6),
      ('mo-k2b-7', "The chief's questions test", "L'épreuve des questions du chef", B7)]

# ══ Section 3: yel-bũna, proverbs (Igbo: Ilu bụ mmanụ…, Egbe bere ugo bere, Onye ajụjụ…, Onye aghala nwanne ya…) ══
A = 'mo-k2c1-'
C1 = topic(A, [
    ('Yel-bũndi', 'A proverb, saying', 'Un proverbe', '"Yel-bũndi" = a proverb (plural yel-bũna); "sɩɩlga" = a proverb or a riddle.', "« Yel-bũndi » = un proverbe (pluriel yel-bũna) ; « sɩɩlga » = un proverbe ou une devinette."),
    ('Kelg', 'Listen', 'Écoute', None, None),
    ('Kãsma', 'Elder, senior', 'Ancien, aîné', None, None),
    ('Yaab-rãmba', 'The ancestors', 'Les ancêtres', '"Yaaba" = grandparent; "yaab-rãmba" = the grandparents, the ancestors.', "« Yaaba » = grand-parent ; « yaab-rãmba » = les ancêtres."),
    ('Sũ-maasga', 'Wisdom, calm', 'Sagesse, calme', '"Sũ-maasga" = a cool heart: calm and wisdom.', "« Sũ-maasga » = un cœur frais : le calme et la sagesse."),
    ('Goama', 'Words', 'Paroles', None, None),
], [
    (1, m(None, 'The chief says "Kelg yel-bũndi." What is he going to do?', 'Le chef dit « Kelg yel-bũndi. » Que va-t-il faire ?', 'Tell a proverb',
          ['Tell a proverb', 'Go to sleep', 'Cook', 'Leave'], ['Dire un proverbe', 'Aller dormir', 'Cuisiner', 'Partir'],
          talk=talk('elder', 'Kelg yel-bũndi.', False))),
    (5, m(None, 'Where do the proverbs come from?', "D'où viennent les proverbes ?", 'From the ancestors',
          ['From the ancestors', 'From the radio', 'From the children', 'From books only'], ['Des ancêtres', 'De la radio', 'Des enfants', 'Seulement des livres'],
          ex='Yel-bũna are the words of the yaab-rãmba (ancestors), passed from elder to child.', exf="Les yel-bũna sont les paroles des yaab-rãmba (ancêtres), transmises des anciens aux enfants.")),
    (9, m(None, 'Who usually speaks in proverbs at the chief\'s courtyard?', 'Qui parle souvent en proverbes à la cour du chef ?', 'The elders',
          ['The elders', 'The babies', 'Nobody', 'Only strangers'], ['Les anciens', 'Les bébés', 'Personne', 'Seulement les étrangers'],
          ex='The kãsma (elders) give advice with proverbs, without pointing at anyone.', exf="Les kãsma (anciens) conseillent avec des proverbes, sans viser personne.")),
    (13, act(None, 'Zĩnd, kelg yel-bũndi.', 'sit', 'elder', ['stand', 'come', 'water'], '"Zĩnd, kelg" = sit and listen.', "« Zĩnd, kelg » = assieds-toi et écoute.")),
    (17, m(None, 'Which word means "listen"?', 'Quel mot veut dire « écoute » ?', 'Kelg', ['Kelg', 'Kẽng', 'Kẽ', 'Kiis'])),
])

A = 'mo-k2c2-'
C2 = topic(A, [
    ('Sõng-taaba', 'Helping each other', "L'entraide", '"Sõng" = help, "taaba" = each other.', "« Sõng » = aider, « taaba » = les uns les autres."),
    ('Vɩɩm', 'Life', 'La vie', None, None),
    ('Noogo', 'Sweet, pleasant', 'Agréable, doux', None, None),
    ('Sõng-taabã yĩng yɩt tɩ vɩɩmã yaa noogo', 'Helping each other makes life pleasant', "L'entraide rend la vie agréable",
     'The dictionary\'s own example: helping one another is what makes life sweet.', "L'exemple du dictionnaire : c'est l'entraide qui rend la vie douce."),
    ('Tʋʋmde', 'Work', 'Travail', None, None),
    ('Wa lɩɩs-m', 'Come and help me', 'Viens m\'aider', '"Lɩɩse" = help.', "« Lɩɩse » = aider."),
], [
    (1, m(None, 'The chief: "Sõng-taabã yĩng yɩt tɩ vɩɩmã yaa noogo." What does it teach?', 'Le chef : « Sõng-taabã yĩng yɩt tɩ vɩɩmã yaa noogo. » Que veut-il apprendre ?', 'Helping each other makes life sweet',
          ['Helping each other makes life sweet', 'Work alone', 'Life is short', 'Eat slowly'], ["L'entraide rend la vie douce", 'Travaille seul', 'La vie est courte', 'Mange lentement'],
          talk=talk('elder', 'Sõng-taabã yĩng yɩt tɩ vɩɩmã yaa noogo.', False))),
    (5, m(None, 'In the proverb, what does "vɩɩm" mean?', 'Dans le proverbe, que veut dire « vɩɩm » ?', 'Life', ['Life', 'Work', 'Water', 'Help'], ['La vie', 'Le travail', "L'eau", "L'aide"])),
    (9, m(None, 'Rasmata carries a heavy basket alone. Which proverb fits?', 'Rasmata porte seule un lourd panier. Quel proverbe convient ?', 'Sõng-taabã yĩng yɩt tɩ vɩɩmã yaa noogo',
          ['Sõng-taabã yĩng yɩt tɩ vɩɩmã yaa noogo', 'Gãm rũndã são gãm beoogo', 'Yik pĩnd são kẽn-fãoodem', 'Yol-vɩʋʋg pa tilgd ye'])),
    (13, act(None, 'Wa lɩɩs-m. Rɩk gũndgu.', 'basket', 'woman', ['sit', 'stand', 'water'], '"Wa lɩɩs-m" = come and help me.', "« Wa lɩɩs-m » = viens m'aider.")),
    (17, m(None, 'People greet someone at work with "Ne y tʋʋmde!" What does it mean?', 'On salue quelqu\'un au travail par « Ne y tʋʋmde ! » Qu\'est-ce que ça veut dire ?', 'Good work! (well done)',
           ['Good work! (well done)', 'Stop working!', 'Go home!', 'Good night!'], ['Bon travail ! (courage)', 'Arrête de travailler !', 'Rentre !', 'Bonne nuit !'],
           ex='"Ne y tʋʋmde" = with you and the work: a greeting to someone working. A man answers "Naaba", a woman "Ẽyyn".',
           exf="« Ne y tʋʋmde » = avec vous et le travail : une salutation à quelqu'un qui travaille. Un homme répond « Naaba », une femme « Ẽyyn ».",
           talk=talk('woman', 'Ne y tʋʋmde!', True, 'Naaba!'))),
])

A = 'mo-k2c3-'
C3 = topic(A, [
    ('Pĩnda', 'Early', 'Tôt', None, None),
    ('Kẽn-fãoodem', 'Rushing, haste', 'La précipitation', None, None),
    ('Yik pĩnd são kẽn-fãoodem', 'Rising early beats rushing', 'Se lever tôt vaut mieux que se précipiter',
     'From the dictionary: when you have a journey, leave early instead of hurrying on the road.', "Du dictionnaire : pour un voyage, pars tôt au lieu de te presser en route."),
    ('São', 'Is better than', 'Vaut mieux que', None, None),
    ('Sore', 'Road, way', 'Route, chemin', None, None),
    ('Gũus', 'Watch, pay attention', 'Fais attention', None, None),
], [
    (1, m(None, 'The chief: "Yik pĩnd são kẽn-fãoodem." What does it teach?', 'Le chef : « Yik pĩnd são kẽn-fãoodem. » Que veut-il apprendre ?', 'Start early instead of rushing',
          ['Start early instead of rushing', 'Sleep a lot', 'Walk fast', 'Never travel'], ['Commencer tôt au lieu de se presser', 'Dormir beaucoup', 'Marcher vite', 'Ne jamais voyager'],
          talk=talk('elder', 'Yik pĩnd são kẽn-fãoodem.', False))),
    (5, m(None, 'In the proverb, what does "são" mean?', 'Dans le proverbe, que veut dire « são » ?', 'Is better than', ['Is better than', 'Is the same as', 'Is not', 'Comes after'],
          ['Vaut mieux que', 'Est pareil que', "N'est pas", 'Vient après'])),
    (9, m(None, 'Noaga has a long trip tomorrow. Which proverb do you tell him?', 'Noaga a un long voyage demain. Quel proverbe lui dis-tu ?', 'Yik pĩnd são kẽn-fãoodem',
          ['Yik pĩnd são kẽn-fãoodem', 'Sõng-taabã yĩng yɩt tɩ vɩɩmã yaa noogo', 'Gãm rũndã são gãm beoogo', 'Yol-vɩʋʋg pa tilgd ye'])),
    (12, road(None, 'Gũus f menga! Kẽng susi.', 'straight', 'Watch yourself and go straight.', "Fais attention à toi et va tout droit.")),
    (16, m(None, 'Which word means "road"?', 'Quel mot veut dire « route » ?', 'Sore', ['Sore', 'Saaga', 'Sao', 'Sãana'])),
])

A = 'mo-k2c4-'
C4 = topic(A, [
    ('Gãm rũndã são gãm beoogo', 'A hold today beats a hold tomorrow', "Le tiens d'aujourd'hui vaut mieux que le tiens de demain",
     'From the dictionary: what you hold today is worth more than a promise for tomorrow ("a bird in the hand").', "Du dictionnaire : un tiens vaut mieux que deux tu l'auras."),
    ('Gãm', 'What you hold', 'Ce que tu tiens', None, None),
    ('Yol-vɩʋʋg pa tilgd ye', 'An empty bag does not stand up', 'Un sac vide ne tient pas debout',
     'From the dictionary: get ready first; without what you need, you cannot hope to succeed.', "Du dictionnaire : prépare-toi d'abord ; sans le nécessaire, on ne peut réussir."),
    ('Yol-vɩʋʋgo', 'An empty bag', 'Un sac vide', None, None),
    ('Bãnge', 'Know', 'Savoir', None, None),
    ('Sũ-maasga', 'Wisdom, calm', 'Sagesse, calme', None, None),
], [
    (1, m(None, 'The chief: "Gãm rũndã são gãm beoogo." What does it teach?', 'Le chef : « Gãm rũndã são gãm beoogo. » Que veut-il apprendre ?', "What you have today is worth more than tomorrow's promise",
          ["What you have today is worth more than tomorrow's promise", 'Wait for tomorrow', 'Give everything away', 'Today is a holiday'],
          ["Ce que tu as aujourd'hui vaut plus que la promesse de demain", 'Attends demain', 'Donne tout', "Aujourd'hui est un jour de fête"],
          talk=talk('elder', 'Gãm rũndã são gãm beoogo.', False))),
    (5, m(None, 'The chief: "Yol-vɩʋʋg pa tilgd ye." What does it teach?', 'Le chef : « Yol-vɩʋʋg pa tilgd ye. » Que veut-il apprendre ?', 'Get ready before you start',
          ['Get ready before you start', 'Bags are heavy', 'Do not buy bags', 'Sit down'], ['Se préparer avant de commencer', 'Les sacs sont lourds', "N'achète pas de sacs", 'Assieds-toi'],
          talk=talk('elder', 'Yol-vɩʋʋg pa tilgd ye.', False))),
    (9, act(None, 'Saagã watame! Rɩk gũndgu.', 'basket', 'woman', ['sit', 'come', 'water'], 'The rain is coming: help Rasmata with her basket.', "La pluie arrive : aide Rasmata avec son panier.")),
    (12, m(None, 'Noaga wants to go to school with no pen and no book. Which proverb fits?', "Noaga veut aller à l'école sans stylo ni cahier. Quel proverbe convient ?", 'Yol-vɩʋʋg pa tilgd ye',
           ['Yol-vɩʋʋg pa tilgd ye', 'Yik pĩnd são kẽn-fãoodem', 'Gãm rũndã são gãm beoogo', 'Sõng-taabã yĩng yɩt tɩ vɩɩmã yaa noogo'])),
    (16, m(None, 'A trader offers you 100 francs now or "maybe 200 tomorrow". Which proverb fits?', 'Un marchand t\'offre 100 francs maintenant ou « peut-être 200 demain ». Quel proverbe convient ?', 'Gãm rũndã são gãm beoogo',
           ['Gãm rũndã são gãm beoogo', 'Yol-vɩʋʋg pa tilgd ye', 'Yik pĩnd são kẽn-fãoodem', 'Sõng-taabã yĩng yɩt tɩ vɩɩmã yaa noogo'])),
])

C5 = revision('mo-k2c5-', [C1, C2, C3, C4])

C6 = day('mo-k2c6-', [
    (1, m(None, 'Evening under the tree. The chief says "Kelg." What do you do?', "Le soir sous l'arbre. Le chef dit « Kelg. » Que fais-tu ?", 'Listen',
          ['Listen', 'Leave', 'Sing', 'Sleep'], ['Écouter', 'Partir', 'Chanter', 'Dormir'], talk=talk('elder', 'Kelg.', False))),
    (4, act(None, 'Zĩnd, kelg.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit and listen.', "Assieds-toi et écoute.")),
    (7, m(None, 'Rasmata needs help with the millet. What does she say?', "Rasmata a besoin d'aide avec le mil. Que dit-elle ?", 'Wa lɩɩs-m',
          ['Wa lɩɩs-m', 'Kelg', 'Gũus', 'Yel ka be'])),
    (10, act(None, 'Kõ-m koom tɩ m yũ.', 'water', 'elder', ['basket', 'sit', 'come'], 'Talking makes the chief thirsty.', "Parler donne soif au chef.")),
    (13, m(None, 'Noaga rushes off late. What does the chief tell him?', 'Noaga part en courant, en retard. Que lui dit le chef ?', 'Yik pĩnd são kẽn-fãoodem',
           ['Yik pĩnd são kẽn-fãoodem', 'Gãm rũndã são gãm beoogo', 'Yel ka be', 'Ne y waoongo'])),
    (16, m(None, '"Yel-bũna yaa yaab-rãmbã goama." What does the chief say?', '« Yel-bũna yaa yaab-rãmbã goama. » Que dit le chef ?', 'Proverbs are the words of the ancestors',
           ['Proverbs are the words of the ancestors', 'Proverbs are for children', 'Proverbs are songs', 'Proverbs are new'],
           ['Les proverbes sont les paroles des ancêtres', 'Les proverbes sont pour les enfants', 'Les proverbes sont des chansons', 'Les proverbes sont nouveaux'])),
], [C1, C2, C3, C4])

C7 = boss('mo-k2c7-',
          m(None, 'The proverbs test. Finish the proverb: "Yik pĩnd são …"', "L'épreuve des proverbes. Termine le proverbe : « Yik pĩnd são … »", 'kẽn-fãoodem',
            ['kẽn-fãoodem', 'gãm beoogo', 'vɩɩmã', 'tilgd ye'], talk=talk('elder', 'Yik pĩnd são …', False),
            ex='"Yik pĩnd são kẽn-fãoodem" = rising early beats rushing.', exf="« Yik pĩnd são kẽn-fãoodem » = se lever tôt vaut mieux que se précipiter."),
          m(None, 'The chief: "Fo tara sũ-maasga!" What does he say?', "Le chef : « Fo tara sũ-maasga ! » Que dit-il ?", 'You have wisdom!',
            ['You have wisdom!', 'You are tired!', 'You talk too much!', 'You are late!'], ['Tu as la sagesse !', 'Tu es fatigué !', 'Tu parles trop !', 'Tu es en retard !'],
            ex='"Fo tara" = you have, "sũ-maasga" = a calm heart, wisdom.', exf="« Fo tara » = tu as, « sũ-maasga » = un cœur calme, la sagesse.",
            talk=talk('elder', 'Fo tara sũ-maasga!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('mo-k2c-1', 'Yel-bũndi: what proverbs are', 'Yel-bũndi : ce que sont les proverbes', C1),
      ('mo-k2c-2', 'Sõng-taaba: helping each other', "Sõng-taaba : l'entraide", C2),
      ('mo-k2c-3', 'Yik pĩnd: rising early beats rushing', 'Yik pĩnd : se lever tôt vaut mieux que se précipiter', C3),
      ('mo-k2c-4', 'Gãm rũndã, yol-vɩʋʋgo: today and the empty bag', "Gãm rũndã, yol-vɩʋʋgo : aujourd'hui et le sac vide", C4),
      ('mo-k2c-5', 'Revision: the proverbs chest', 'Révision : le coffre des proverbes', C5),
      ('mo-k2c-6', 'An evening of proverbs', 'Une soirée de proverbes', C6),
      ('mo-k2c-7', "The chief's proverbs test", "L'épreuve des proverbes du chef", C7)]

if __name__ == '__main__':
    lk.write(START, END, 2, {1: S1, 2: S2, 3: S3})
