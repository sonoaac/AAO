"""Amharic stage 2, Gash Tesfaye's house + the coffee ceremony: 3 sections x 7 lessons (12/17, notes/amharic-plan.md).
Mirrors IGBO stage 2 ("At the Obi") lesson for lesson:
  1 At Gash Tesfaye's house: እንኳን ደህና መጡ / ይግቡ, the guest (እንግዳ) is offered food and coffee and must not refuse (DLI),
    thanks + ምንም አይደለም, sorry, Yonas's kebero + eskista, the coffee ceremony (abol, tona, bereka) instead of the kola nut
  2 Questions and answers: ማን / ምን, የት / ወዴት + the crossroads, ስንት + counting dabo (bread), መቼ / ለምን / ምክንያቱም
  3 Proverbs (ምሳሌ), taken from the ProverbEval Amharic set (arXiv 2411.05049) with its meanings: ቀስ በቀስ እንቁላል በእግሩ ይሄዳል
    (slowly the egg walks on its legs), አንድ እጅ እድፍ አያወጣም (one hand cannot wash out dirt), የአባይ ልጅ ውሃ ጠማው (the Nile's
    child is thirsty), ጅብ ከሄደ ውሻ ጮኸ (the dog barked after the hyena had gone). A native speaker must confirm them.
Numbers come BEFORE the thing: ሁለት ዳቦ (two loaves). The Obi scene's yam prop is drawn as a dabo loaf for Amharic, so the
lessons count bread and never use the engine's "yam" / "kola" actions (their labels are fixed in ActStage).
Re-run AFTER amharic_stage1.py:  python art/lessons/amharic_stage2.py   (every line needs native review)"""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('lk', Path(__file__).resolve().parent / 'amharic_kit.py')
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
m, ty, talk, road, act = lk.m, lk.ty, lk.talk, lk.road, lk.act
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
START, END = '  // >>> stage-2 (art/lessons/amharic_stage2.py)', '  // <<< stage-2'


def count(i, line, n, npc, ex, exf):
    """`npc` asks for n loaves (ዳቦ) at Gash Tesfaye's house; the learner hands them over one by one, then gives."""
    lo = max(1, min(n - 1, 7))
    opts = [str(k) for k in range(lo, lo + 4)]
    who = lk.WHO[npc]
    return m(i, f'{who} asks: "{line}" Give the right number.', f'{who} demande : « {line} » Donne le bon nombre.',
             str(n), opts, opts, str(n), ex, exf, act={'scene': 'obi', 'line': line, 'npc': npc, 'count': 'yam'})


PROVERBS = ['ቀስ በቀስ እንቁላል በእግሩ ይሄዳል', 'አንድ እጅ እድፍ አያወጣም', 'የአባይ ልጅ ውሃ ጠማው', 'ጅብ ከሄደ ውሻ ጮኸ']

# ══ Section 1: at Gash Tesfaye's house (Igbo: Nnọọ n'Obi / Biko na Daalụ / Ndo / Obinna's dance / revision / ọjị / council) ══
A = 'am-k2a1-'
A1 = topic(A, [
    ('እንግዳ', 'Guest, stranger', 'Invité, étranger', None, None),
    ('ይግቡ', 'Come in (polite)', 'Entrez', None, None),
    ('እዚህ ይቀመጡ', 'Sit here', 'Asseyez-vous ici', '"እዚህ" = here, "ይቀመጡ" = sit (polite).', "« እዚህ » = ici, « ይቀመጡ » = asseyez-vous."),
    ('ጀበና', 'Jebena, the clay coffee pot', 'Jebena, la cafetière en terre', '"ጀበና" = the round clay pot the coffee (ቡና) is brewed in for guests.', "« ጀበና » = la cafetière ronde en terre où l'on fait le café (ቡና) pour les invités."),
    ('ቤትዎ', 'Your house (polite)', 'Votre maison', '"ቤት" = house, "-ዎ" = your (polite).', "« ቤት » = maison, « -ዎ » = votre (poli)."),
    ('ጎረቤት', 'Neighbour', 'Voisin', None, None),
], [
    (1, m(None, 'You arrive at Gash Tesfaye\'s house. Meron says "እንኳን ደህና መጡ! ይግቡ!" What does she mean?', "Tu arrives chez Gash Tesfaye. Meron dit « እንኳን ደህና መጡ ! ይግቡ ! » Que veut-elle dire ?",
          'Welcome! Come in!', ['Welcome! Come in!', 'Goodbye! Go home!', 'Sit down! Eat!', 'Good night! Sleep!'],
          ['Bienvenue ! Entrez !', 'Au revoir ! Rentrez !', 'Asseyez-vous ! Mangez !', 'Bonne nuit ! Dormez !'],
          talk=talk('woman', 'እንኳን ደህና መጡ! ይግቡ!', True, 'አመሰግናለሁ!'))),
    (4, act(None, 'እንኳን ደህና መጡ። እዚህ ይቀመጡ።', 'sit', 'elder', ['stand', 'come', 'water'], 'The grandfather welcomes you and asks you to sit here.',
            "Le grand-père t'accueille et te demande de t'asseoir ici.")),
    (7, m(None, 'A guest arrives at an Ethiopian home. What happens?', 'Un invité arrive dans une maison éthiopienne. Que se passe-t-il ?', 'Food or coffee is offered, and it is rude to refuse',
          ['Food or coffee is offered, and it is rude to refuse', 'The guest must bring the food', 'Nothing until the guest asks', 'The guest waits outside'],
          ["On offre à manger ou du café, et refuser est impoli", "L'invité doit apporter à manger", "Rien jusqu'à ce que l'invité demande", "L'invité attend dehors"],
          ex='A guest is always offered something, food, coffee or water, and should accept it. Hands are washed before the meal.',
          exf="On offre toujours quelque chose à l'invité, à manger, du café ou de l'eau, et il doit accepter. On se lave les mains avant le repas.")),
    (11, act(None, 'ለእንግዳው ውሃ ያምጡ።', 'water', 'woman', ['sit', 'come', 'basket'], '"ለእንግዳው ውሃ ያምጡ" = bring water for the guest.', "« ለእንግዳው ውሃ ያምጡ » = apportez de l'eau pour l'invité.")),
    (14, m(None, 'Which word means "guest"?', 'Quel mot veut dire « invité » ?', 'እንግዳ', ['እንግዳ', 'ጋሽ', 'ጓደኛ', 'ልጅ'])),
    (17, act(None, 'እንግዳ፣ ወደዚህ ይምጡ።', 'come', 'woman', ['sit', 'stand', 'basket'], 'Meron calls the guest over: you!', "Meron appelle l'invité : toi !")),
])

A = 'am-k2a2-'
A2 = topic(A, [
    ('በጣም አመሰግናለሁ', 'Thank you very much', 'Merci beaucoup', '"በጣም" = very: thank you very much.', "« በጣም » = très : merci beaucoup."),
    ('ምንም አይደለም', "It is nothing, you're welcome", "Ce n'est rien, de rien", '"ምንም" = nothing, "አይደለም" = it is not: it is nothing.', "« ምንም » = rien, « አይደለም » = ce n'est pas : ce n'est rien."),
    ('ዳቦ', 'Bread', 'Pain', None, None),
    ('ይስጡኝ', 'Give me (polite)', 'Donnez-moi', None, None),
    ('ይውሰዱ', 'Take (polite)', 'Prenez', None, None),
    ('ቆሎ', 'Kolo, roasted barley', 'Kolo, orge grillée', '"ቆሎ" = roasted barley (and chickpeas), the snack served with coffee.', "« ቆሎ » = orge grillée (et pois chiches), le grignotage servi avec le café."),
], [
    (1, act(None, 'እባክዎ ውሃ ይስጡኝ።', 'water', 'elder', ['sit', 'come', 'basket'], '"እባክዎ ውሃ ይስጡኝ" = please give me water: the grandfather asks.',
            "« እባክዎ ውሃ ይስጡኝ » = donnez-moi de l'eau, s'il vous plaît : le grand-père demande.")),
    (5, m(None, 'The grandfather thanks you: "በጣም አመሰግናለሁ!" What do you answer?', 'Le grand-père te remercie : « በጣም አመሰግናለሁ ! » Que réponds-tu ?', 'ምንም አይደለም',
          ['ምንም አይደለም', 'በጣም አመሰግናለሁ', 'እንደምን አደሩ', 'ይግቡ'], ex='"ምንም አይደለም" = it is nothing, you are welcome.', exf="« ምንም አይደለም » = ce n'est rien, de rien.",
          talk=talk('elder', 'በጣም አመሰግናለሁ!', True, 'ምንም አይደለም!'))),
    (9, count(None, 'አንድ ዳቦ ይስጡኝ።', 1, 'woman', '"አንድ ዳቦ ይስጡኝ" = give me one loaf of bread. "አንድ" = one.', "« አንድ ዳቦ ይስጡኝ » = donnez-moi un pain. « አንድ » = un.")),
    (13, m(None, 'Dawit holds out a bowl of kolo: "ቆሎ ይውሰዱ!" What does he say?', 'Dawit tend un bol de kolo : « ቆሎ ይውሰዱ ! » Que dit-il ?', 'Take some kolo!',
           ['Take some kolo!', 'Give me the kolo!', 'The kolo is gone!', 'Go home!'], ['Prenez du kolo !', 'Donnez-moi le kolo !', "Il n'y a plus de kolo !", 'Rentrez !'],
           talk=talk('ugo', 'ቆሎ ይውሰዱ!', False, 'አመሰግናለሁ!'))),
    (17, act(None, 'ቅርጫቱን ይውሰዱ።', 'basket', 'woman', ['sit', 'water', 'come'], 'Help her: take the basket.', "Aide-la : prends le panier.")),
])

A = 'am-k2a3-'
A3 = topic(A, [
    ('ተሳሳትኩ', 'I made a mistake', 'Je me suis trompé', None, None),
    ('ወደቀ', 'It fell', 'Il est tombé', None, None),
    ('ይቅርታ', 'Sorry, forgive me', 'Pardon, excusez-moi', None, None),
    ('ችግር የለም', 'No problem', 'Pas de problème', '"ችግር" = problem, "የለም" = there is not.', "« ችግር » = problème, « የለም » = il n'y a pas."),
    ('ይጠንቀቁ', 'Be careful (polite)', 'Faites attention', None, None),
    ('አይዞሽ', 'Take heart (to a girl)', 'Courage (à une fille)', '"አይዞሽ" to a girl, "አይዞህ" to a boy: when someone is hurt or sad.', "« አይዞሽ » à une fille, « አይዞህ » à un garçon : quand quelqu'un a mal ou est triste."),
], [
    (2, act(None, 'ቅርጫቱ ወደቀ! ያንሱት።', 'basket', 'woman', ['sit', 'come', 'water'], '"ወደቀ" = it fell; "ያንሱት" = pick it up (polite).',
            "« ወደቀ » = c'est tombé ; « ያንሱት » = ramassez-le.")),
    (5, m(None, 'You give the grandfather salt instead of water. What do you say?', "Tu donnes du sel au grand-père au lieu de l'eau. Que dis-tu ?", 'ተሳሳትኩ፣ ይቅርታ',
          ['ተሳሳትኩ፣ ይቅርታ', 'ችግር የለም', 'በጣም አመሰግናለሁ', 'እንኳን ደህና መጡ'],
          ex='"ተሳሳትኩ" = I made a mistake; "ይቅርታ" = sorry, forgive me.', exf="« ተሳሳትኩ » = je me suis trompé ; « ይቅርታ » = pardon.")),
    (9, m(None, 'The grandfather answers "ችግር የለም።" What does he mean?', 'Le grand-père répond « ችግር የለም። » Que veut-il dire ?', 'No problem',
          ['No problem', 'Go away', 'Bring more', 'Sit down'], ['Pas de problème', 'Va-t-en', 'Apporte encore', 'Assieds-toi'],
          talk=talk('elder', 'ችግር የለም።', False))),
    (13, m(None, 'Meron cuts her hand. What do you say?', 'Meron se coupe la main. Que dis-tu ?', 'አይዞሽ',
           ['አይዞሽ', 'ተሳሳትኩ', 'እንኳን ደህና መጡ', 'ይውሰዱ'], ex='"አይዞሽ" = take heart, to a girl. "ይቅርታ" = sorry, for your own mistake.',
           exf="« አይዞሽ » = courage, à une fille. « ይቅርታ » = pardon, pour ta propre erreur.")),
    (17, m(None, 'The floor is slippery. Dawit says "ይጠንቀቁ!" What does he mean?', 'Le sol est glissant. Dawit dit « ይጠንቀቁ ! » Que veut-il dire ?', 'Be careful!',
           ['Be careful!', 'Run!', 'Sit down!', 'Thank you!'], ['Faites attention !', 'Courez !', 'Asseyez-vous !', 'Merci !'],
           talk=talk('ugo', 'ይጠንቀቁ!', False))),
])

A = 'am-k2a4-'
A4 = topic(A, [
    ('ከበሮ', 'Kebero (drum)', 'Kebero (tambour)', '"ከበሮ" = the big two-headed drum, played at church feasts and weddings.',
     "« ከበሮ » = le grand tambour à deux peaux, joué aux fêtes d'église et aux mariages."),
    ('እስክስታ', 'Eskista (shoulder dance)', 'Eskista (danse des épaules)', '"እስክስታ" = the Amhara dance where the shoulders shake and bounce.',
     "« እስክስታ » = la danse amhara où les épaules tremblent et rebondissent."),
    ('ጭፈራ', 'Dancing', 'La danse', None, None),
    ('ዘፈን', 'Song', 'Chanson', None, None),
    ('ይጨፍሩ', 'Dance (polite)', 'Dansez', None, None),
    ('ይሂዱ', 'Go (polite)', 'Allez', None, None),
    ('አሁን', 'Now', 'Maintenant', None, None),
], [
    (1, m(None, 'Yonas beats his kebero. What is a kebero?', 'Yonas frappe son kebero. Qu\'est-ce qu\'un kebero ?', 'A drum',
          ['A drum', 'A flute', 'A cooking pot', 'A chair'], ['Un tambour', 'Une flûte', 'Une marmite', 'Une chaise'])),
    (4, act(None, 'ይነሱ!', 'stand', 'obinna', ['sit', 'left', 'water'], '"ይነሱ" = stand up.', "« ይነሱ » = levez-vous.", seated=True)),
    (7, act(None, 'ወደዚህ ይምጡ!', 'come', 'obinna', ['sit', 'right', 'basket'], '"ወደዚህ ይምጡ" = come here.', "« ወደዚህ ይምጡ » = venez ici.")),
    (10, act(None, 'ወደ ቀኝ ይሂዱ!', 'right', 'obinna', ['left', 'sit', 'water'], '"ወደ ቀኝ ይሂዱ" = go to the right.', "« ወደ ቀኝ ይሂዱ » = allez à droite.")),
    (13, act(None, 'ወደ ግራ ይሂዱ!', 'left', 'obinna', ['right', 'sit', 'basket'], '"ወደ ግራ ይሂዱ" = go to the left.', "« ወደ ግራ ይሂዱ » = allez à gauche.")),
    (16, act(None, 'እስክስታ ይጨፍሩ!', 'dance', 'obinna', ['sit', 'left', 'right'], '"ይጨፍሩ" = dance! Shake your shoulders: eskista.', "« ይጨፍሩ » = dansez ! Les épaules : l'eskista.")),
    (19, act(None, 'ጎበዝ! አሁን ይቀመጡ።', 'sit', 'obinna', ['stand', 'dance', 'water'], '"አሁን" = now; "ይቀመጡ" = sit down.', "« አሁን » = maintenant ; « ይቀመጡ » = asseyez-vous.")),
])

A5 = revision('am-k2a5-', [A1, A2, A3, A4])

A6 = day('am-k2a6-', [
    (1, m(None, "Evening at Gash Tesfaye's house. He asks \"እንደምን አመሹ? ሰላም ነው?\" What do you answer?", "Le soir chez Gash Tesfaye. Il demande « እንደምን አመሹ ? ሰላም ነው ? » Que réponds-tu ?", 'ደህና ነኝ፣ ጋሽ',
          ['ደህና ነኝ፣ ጋሽ', 'ደህና ነኝ፣ ጓደኛዬ', 'ደህና እደሩ', 'ይውሰዱ'], talk=talk('elder', 'እንደምን አመሹ? ሰላም ነው?', True, 'ደህና ነኝ፣ ጋሽ!'))),
    (4, m(None, 'Meron makes coffee (ቡና) for the guests. How many cups does each guest drink?', 'Meron fait le café (ቡና) pour les invités. Combien de tasses boit chaque invité ?', 'Three: abol, tona, bereka',
          ['Three: abol, tona, bereka', 'One, very fast', 'None: coffee is only for elders', 'Ten'], ['Trois : abol, tona, bereka', 'Une, très vite', 'Aucune : le café est pour les anciens', 'Dix'],
          ex='The coffee ceremony: the beans are roasted, the smoke is offered to the guests, ground and brewed in the jebena, then poured three times: abol, tona, bereka (the blessing). Kolo is served with it.',
          exf="La cérémonie du café : on torréfie les grains, on offre la fumée aux invités, on moud et on infuse dans la jebena, puis on sert trois fois : abol, tona, bereka (la bénédiction). On sert du kolo avec.")),
    (6, act(None, 'እዚህ ይቀመጡ።', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit when you are told.', "Assieds-toi quand on te le dit.")),
    (9, act(None, 'ለእንግዳው ውሃ ያምጡ።', 'water', 'woman', ['basket', 'sit', 'come'], 'Water for the guest first.', "D'abord l'eau pour l'invité.")),
    (12, count(None, 'አንድ ዳቦ ይስጡኝ።', 1, 'elder', 'The grandfather asks for one loaf.', "Le grand-père demande un pain.")),
    (15, act(None, 'ይነሱ! እስክስታ!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Yonas plays the kebero: dance!', "Yonas joue du kebero : danse !")),
    (18, m(None, "You step on Dawit's foot while dancing. What do you say?", 'Tu marches sur le pied de Dawit en dansant. Que dis-tu ?', 'ይቅርታ',
           ['ይቅርታ', 'እንኳን ደህና መጡ', 'ይግቡ', 'ይጨፍሩ'])),
], [A1, A2, A3, A4])

A7 = boss('am-k2a7-',
          m(None, "The grandfather's test. You arrive while Gash Tesfaye and two old men sit in the shade. What do you do?", "L'épreuve du grand-père. Tu arrives quand Gash Tesfaye et deux vieillards sont assis à l'ombre. Que fais-tu ?",
            'Bow a little and greet them all, the eldest first', ['Bow a little and greet them all, the eldest first', 'Greet only the youngest', 'Say nothing and sit', 'Shout from the street'],
            ["T'incliner un peu et les saluer tous, le plus âgé en premier", 'Saluer seulement le plus jeune', "Ne rien dire et s'asseoir", 'Crier depuis la rue'],
            ex='Come close, bow a little and greet them all, the eldest first: "ጤና ይስጥልኝ".',
            exf="Approche, incline-toi un peu et salue-les tous, le plus âgé en premier : « ጤና ይስጥልኝ ».",
            talk=talk('elder', 'እንኳን ደህና መጡ!', True, 'ጤና ይስጥልኝ፣ ጋሽ!')),
          m(None, 'The grandfather: "ጨዋ ልጅ ነዎት!" What are you?', "Le grand-père : « ጨዋ ልጅ ነዎት ! » Que es-tu ?", 'A well-mannered child',
            ['A well-mannered child', 'A hungry child', 'A late child', 'A lost child'], ['Un enfant bien élevé', 'Un enfant affamé', 'Un enfant en retard', 'Un enfant perdu'],
            ex='"ጨዋ ልጅ" = a polite, well-brought-up child. Your title for this stage!', exf="« ጨዋ ልጅ » = un enfant poli, bien élevé. Ton titre !",
            talk=talk('elder', 'ጎበዝ! ጨዋ ልጅ ነዎት!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('am-k2a-1', "እንኳን ደህና መጡ! Arriving at Gash Tesfaye's house", "እንኳን ደህና መጡ ! Arriver chez Gash Tesfaye", A1),
      ('am-k2a-2', 'በጣም አመሰግናለሁ, ምንም አይደለም: thanks and you are welcome', 'በጣም አመሰግናለሁ, ምንም አይደለም : merci et de rien', A2),
      ('am-k2a-3', 'ይቅርታ! Saying sorry', 'ይቅርታ ! Demander pardon', A3),
      ('am-k2a-4', "ይነሱ! ይጨፍሩ! Yonas's kebero and the eskista", "ይነሱ ! ይጨፍሩ ! Le kebero de Yonas et l'eskista", A4),
      ('am-k2a-5', "Revision: the grandfather's chest", 'Révision : le coffre du grand-père', A5),
      ('am-k2a-6', 'ቡና: the coffee ceremony', 'ቡና : la cérémonie du café', A6),
      ('am-k2a-7', "The grandfather's test", "L'épreuve du grand-père", A7)]

# ══ Section 2: questions and answers (Igbo: onye / gịnị, ebee + road, olee mgbe / ole + yams, maka gịnị) ══
A = 'am-k2b1-'
B1 = topic(A, [
    ('ማን?', 'Who?', 'Qui ?', None, None),
    ('ምን?', 'What?', 'Quoi ?', None, None),
    ('ምንድን ነው?', 'What is it?', "Qu'est-ce que c'est ?", '"ምንድን" = what, "ነው" = is it.', "« ምንድን » = quoi, « ነው » = est-ce."),
    ('ማን መጣ?', 'Who came?', 'Qui est venu ?', '"መጣ" = he came.', "« መጣ » = il est venu."),
    ('እኔ ነኝ', 'It is me', "C'est moi", '"እኔ" = I, "ነኝ" = am.', "« እኔ » = je, « ነኝ » = suis."),
    ('እውነት ነው', 'It is true', "C'est vrai", '"እውነት" = the truth.', "« እውነት » = la vérité."),
], [
    (1, m(None, 'Someone knocks. The grandfather asks "ማን መጣ?" What does he want to know?', 'On frappe. Le grand-père demande « ማን መጣ ? » Que veut-il savoir ?', 'Who came',
          ['Who came', 'What time it is', 'Where you live', 'How you are'], ['Qui est venu', "Quelle heure il est", 'Où tu habites', 'Comment tu vas'],
          talk=talk('elder', 'ማን መጣ?', False, 'እኔ ነኝ!'))),
    (4, m(None, 'Dawit holds up a drum. "ምንድን ነው?" What is the answer?', 'Dawit montre un tambour. « ምንድን ነው ? » Quelle est la réponse ?', 'ከበሮ ነው',
          ['ከበሮ ነው', 'ዳቦ ነው', 'ውሃ ነው', 'ወንበር ነው'], talk=talk('ugo', 'ምንድን ነው?', False))),
    (8, m(None, 'Which word asks "who?"', 'Quel mot demande « qui ? »', 'ማን', ['ማን', 'ምን', 'የት', 'ስንት'])),
    (11, m(None, 'Meron: "ዮናስ ከበሮ ይመታል።" Dawit answers "እውነት ነው!" What does he say?', 'Meron : « ዮናስ ከበሮ ይመታል። » Dawit répond « እውነት ነው ! » Que dit-il ?', 'It is true!',
           ['It is true!', 'It is a lie!', 'I do not know!', 'Who?'], ["C'est vrai !", "C'est faux !", 'Je ne sais pas !', 'Qui ?'],
           ex='"ዮናስ ከበሮ ይመታል" = Yonas beats the drum. "እውነት ነው" = it is true.', exf="« ዮናስ ከበሮ ይመታል » = Yonas bat le tambour. « እውነት ነው » = c'est vrai.")),
    (14, act(None, 'እባክዎ ውሃ ይስጡኝ።', 'water', 'elder', ['basket', 'sit', 'come'], 'The grandfather is thirsty.', "Le grand-père a soif.")),
    (17, ty(None, 'Ask "What is it?"', "Demande « Qu'est-ce que c'est ? »", 'ምንድን ነው')),
])

A = 'am-k2b2-'
B2 = topic(A, [
    ('የት?', 'Where?', 'Où ?', '"ገበያው የት ነው?" = where is the market?', "« ገበያው የት ነው ? » = où est le marché ?"),
    ('ወዴት?', 'Where to?', 'Vers où ?', None, None),
    ('ወዴት ይሄዳሉ?', 'Where are you going?', 'Où allez-vous ?', '"ይሄዳሉ" = you are going (polite).', "« ይሄዳሉ » = vous allez (poli)."),
    ('ወደ ቤት እሄዳለሁ', 'I am going home', 'Je rentre à la maison', '"እሄዳለሁ" = I go, I am going.', "« እሄዳለሁ » = je vais."),
    ('ቅርብ', 'Near', 'Près', None, None),
    ('ሩቅ', 'Far', 'Loin', None, None),
], [
    (1, m(None, 'Dawit meets you on the road. What does he ask?', 'Dawit te croise sur la route. Que demande-t-il ?', 'Where are you going?',
          ['Where are you going?', 'What is your name?', 'How are you?', 'Who came?'], ['Où vas-tu ?', "Comment tu t'appelles ?", 'Ça va ?', 'Qui est venu ?'],
          talk=talk('ugo', 'ወዴት ይሄዳሉ?', False, 'ወደ ቤት እሄዳለሁ!'))),
    (4, road(None, 'ገበያው የት ነው? በቀጥታ ይሂዱ!', 'straight', 'Where is the market? Go straight.', "Où est le marché ? Allez tout droit.")),
    (7, road(None, 'ትምህርት ቤቱ የት ነው? ወደ ቀኝ ይታጠፉ!', 'right', 'Where is the school? Turn right.', "Où est l'école ? Tournez à droite.")),
    (10, m(None, '"ትምህርት ቤቱ ቅርብ ነው።" Is the school near or far?', "« ትምህርት ቤቱ ቅርብ ነው። » L'école est près ou loin ?", 'Near',
           ['Near', 'Far', 'Closed', 'New'], ['Près', 'Loin', 'Fermée', 'Nouvelle'])),
    (13, road(None, 'ቤቱ የት ነው? ወደ ግራ ይታጠፉ!', 'left', 'Where is home? Turn left.', "Où est la maison ? Tournez à gauche.")),
    (16, m(None, 'Addis Ababa is a day away by bus. Is it near or far?', "Addis-Abeba est à un jour de bus. Près ou loin ?", 'ሩቅ',
           ['ሩቅ', 'ቅርብ', 'እዚህ', 'ቤት'])),
    (19, road(None, 'ወደ ቤት ይመለሱ!', 'back', 'Go back home.', "Rentrez à la maison.")),
])

A = 'am-k2b3-'
B3 = topic(A, [
    ('ስንት?', 'How many? How much?', 'Combien ?', None, None),
    ('አንድ', 'One', 'Un', '"አንድ ዳቦ" = one loaf: the number comes BEFORE the thing.', "« አንድ ዳቦ » = un pain : le nombre vient AVANT la chose."),
    ('ሁለት', 'Two', 'Deux', '"ሁለት ዳቦ" = two loaves (the thing does not change).', "« ሁለት ዳቦ » = deux pains (la chose ne change pas)."),
    ('ሦስት', 'Three', 'Trois', None, None),
    ('አራት', 'Four', 'Quatre', None, None),
    ('አምስት', 'Five', 'Cinq', None, None),
], [
    (2, count(None, 'አንድ ዳቦ ይስጡኝ።', 1, 'elder', '"አንድ ዳቦ" = one loaf. The number comes BEFORE the thing.',
              "« አንድ ዳቦ » = un pain. Le nombre vient AVANT la chose.")),
    (5, count(None, 'ሁለት ዳቦ ያምጡ።', 2, 'woman', 'ሁለት ዳቦ = two loaves.', "ሁለት ዳቦ = deux pains.")),
    (8, count(None, 'ሦስት ዳቦ ይስጡኝ።', 3, 'ugo', 'ሦስት ዳቦ = three loaves.', "ሦስት ዳቦ = trois pains.")),
    (11, m(None, 'Count in Amharic: አንድ, ሁለት, … What comes next?', "Compte en amharique : አንድ, ሁለት, … Qu'est-ce qui vient ensuite ?", 'ሦስት',
           ['ሦስት', 'አራት', 'አምስት', 'አንድ'])),
    (14, count(None, 'አራት ዳቦ እፈልጋለሁ።', 4, 'elder', '"እፈልጋለሁ" = I want. አራት ዳቦ = four loaves.', "« እፈልጋለሁ » = je veux. አራት ዳቦ = quatre pains.")),
    (18, count(None, 'አምስት ዳቦ ያምጡ።', 5, 'woman', 'አምስት ዳቦ = five loaves.', "አምስት ዳቦ = cinq pains.")),
])

A = 'am-k2b4-'
B4 = topic(A, [
    ('መቼ?', 'When?', 'Quand ?', None, None),
    ('ለምን?', 'Why?', 'Pourquoi ?', None, None),
    ('ምክንያቱም', 'Because', 'Parce que', None, None),
    ('ዝናብ ሊመጣ ነው', 'The rain is coming', 'La pluie arrive', '"ዝናብ" = rain, "ሊመጣ ነው" = is about to come.', "« ዝናብ » = pluie, « ሊመጣ ነው » = va venir."),
    ('ርቦኛል', 'I am hungry', "J'ai faim", None, None),
    ('ጠምቶኛል', 'I am thirsty', "J'ai soif", None, None),
], [
    (1, m(None, 'Dawit asks "ለምን?" What does he want to know?', 'Dawit demande « ለምን ? » Que veut-il savoir ?', 'Why',
          ['Why', 'When', 'Who', 'Where'], ['Pourquoi', 'Quand', 'Qui', 'Où'])),
    (4, m(None, '"ገበያ አልሄድም፣ ምክንያቱም ዝናብ ሊመጣ ነው።" Why does Meron stay home?', "« ገበያ አልሄድም፣ ምክንያቱም ዝናብ ሊመጣ ነው። » Pourquoi Meron reste-t-elle ?", 'Because the rain is coming',
          ['Because the rain is coming', 'Because she is hungry', 'Because it is night', 'Because the market is far'],
          ['Parce que la pluie arrive', "Parce qu'elle a faim", "Parce qu'il fait nuit", 'Parce que le marché est loin'],
          talk=talk('woman', 'ገበያ አልሄድም፣ ምክንያቱም ዝናብ ሊመጣ ነው።', False))),
    (8, m(None, 'Dawit rubs his belly: "ርቦኛል!" What is wrong?', "Dawit se frotte le ventre : « ርቦኛል ! » Qu'est-ce qui ne va pas ?", 'He is hungry',
          ['He is hungry', 'He is thirsty', 'He is tired', 'He is cold'], ['Il a faim', 'Il a soif', 'Il est fatigué', 'Il a froid'],
          talk=talk('ugo', 'ርቦኛል!', False))),
    (11, m(None, 'Which word asks "when?"', 'Quel mot demande « quand ? »', 'መቼ', ['መቼ', 'ለምን', 'ማን', 'ስንት'])),
    (14, act(None, 'ዝናብ ሊመጣ ነው! ቅርጫቱን ይውሰዱ።', 'basket', 'woman', ['sit', 'water', 'come'], 'The rain is coming: take the basket in.', "La pluie arrive : rentre le panier.")),
    (18, m(None, 'You walked far in the sun: "ጠምቶኛል!" What do you need?', 'Tu as marché loin au soleil : « ጠምቶኛል ! » De quoi as-tu besoin ?', 'ውሃ',
           ['ውሃ', 'መብራት', 'ዝናብ', 'ወንበር'], ex='"ጠምቶኛል" = I am thirsty: you need ውሃ (water).', exf="« ጠምቶኛል » = j'ai soif : il te faut de l'ውሃ (eau).")),
])

B5 = revision('am-k2b5-', [B1, B2, B3, B4])

B6 = day('am-k2b6-', [
    (1, m(None, 'The grandfather asks "ማን መጣ?" when you arrive. What do you say?', 'Le grand-père demande « ማን መጣ ? » à ton arrivée. Que dis-tu ?', 'እኔ ነኝ',
          ['እኔ ነኝ', 'ምንድን ነው', 'ለምን', 'ስንት'], ex='"እኔ ነኝ" = it is me.', exf="« እኔ ነኝ » = c'est moi.", talk=talk('elder', 'ማን መጣ?', False))),
    (4, road(None, 'ገበያው የት ነው? በቀጥታ ይሂዱ!', 'straight', 'Show Dawit the way to the market.', "Montre à Dawit le chemin du marché.")),
    (7, count(None, 'ሁለት ዳቦ ይስጡኝ።', 2, 'woman', 'Two loaves.', "Deux pains.")),
    (10, m(None, 'Meron asks "ወዴት ይሄዳሉ?" What do you answer?', 'Meron demande « ወዴት ይሄዳሉ ? » Que réponds-tu ?', 'ወደ ቤት እሄዳለሁ',
           ['ወደ ቤት እሄዳለሁ', 'እውነት ነው', 'ሁለት ዳቦ', 'ምክንያቱም'])),
    (13, act(None, 'ዝናብ ሊመጣ ነው! ቅርጫቱን ይውሰዱ።', 'basket', 'woman', ['sit', 'water', 'come'], 'Help her before the rain.', "Aide-la avant la pluie.")),
    (16, count(None, 'ሦስት ዳቦ እፈልጋለሁ።', 3, 'elder', 'Three loaves for the grandfather.', "Trois pains pour le grand-père.")),
    (19, m(None, 'The grandfather asks why you are late. You answer "… ምክንያቱም ዝናብ መጣ።" What did you say?', "Le grand-père demande pourquoi tu es en retard. Tu réponds « … ምክንያቱም ዝናብ መጣ። » Qu'as-tu dit ?",
           'Because the rain came', ['Because the rain came', 'Because I was hungry', 'Because it is far', 'Because of the drum'],
           ['Parce que la pluie est venue', "Parce que j'avais faim", "Parce que c'est loin", 'À cause du tambour'])),
], [B1, B2, B3, B4])

B7 = boss('am-k2b7-',
          m(None, 'The questions test. The grandfather holds up four coffee cups: "ስንት ሲኒ?" What is the answer?', "L'épreuve des questions. Le grand-père montre quatre tasses à café : « ስንት ሲኒ ? » Quelle est la réponse ?",
            'አራት ሲኒ', ['አራት ሲኒ', 'ሦስት ሲኒ', 'አምስት ሲኒ', 'ሁለት ሲኒ'], talk=talk('elder', 'ስንት ሲኒ?', False),
            ex='"ስንት?" = how many? Four = አራት; ሲኒ = a little coffee cup: አራት ሲኒ.', exf="« ስንት ? » = combien ? Quatre = አራት ; ሲኒ = une petite tasse à café : አራት ሲኒ."),
          m(None, 'The grandfather smiles: "ያውቃሉ!" What does he say?', "Le grand-père sourit : « ያውቃሉ ! » Que dit-il ?", 'You know it!',
            ['You know it!', 'You are wrong!', 'Go home!', 'Ask again!'], ['Tu le sais !', 'Tu te trompes !', 'Rentre chez toi !', 'Redemande !'],
            ex='"ያውቃሉ" = you know (polite).', exf="« ያውቃሉ » = vous savez (poli).",
            talk=talk('elder', 'ያውቃሉ!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('am-k2b-1', 'ማን? ምን? Who and what', 'ማን ? ምን ? Qui et quoi', B1),
      ('am-k2b-2', 'የት? ወዴት? Where', 'የት ? ወዴት ? Où', B2),
      ('am-k2b-3', 'ስንት? Counting the bread', 'ስንት ? Compter les pains', B3),
      ('am-k2b-4', 'መቼ? ለምን? When and why', 'መቼ ? ለምን ? Quand et pourquoi', B4),
      ('am-k2b-5', 'Revision: the questions chest', 'Révision : le coffre des questions', B5),
      ('am-k2b-6', 'A day of questions', 'Une journée de questions', B6),
      ('am-k2b-7', "The grandfather's questions test", "L'épreuve des questions du grand-père", B7)]

# ══ Section 3: ምሳሌ, proverbs (Igbo: Ilu bụ mmanụ…, Egbe bere ugo bere, Onye ajụjụ…, Onye aghala nwanne ya…) ══
A = 'am-k2c1-'
C1 = topic(A, [
    ('ምሳሌ', 'A proverb, saying', 'Un proverbe', None, None),
    ('ያዳምጡ', 'Listen (polite)', 'Écoutez', None, None),
    ('ሽማግሌ', 'Elder, old man', 'Ancien, vieillard', '"ሽማግሌ" = an elder; elders also settle quarrels.', "« ሽማግሌ » = un ancien ; les anciens règlent aussi les disputes."),
    ('አባቶች', 'The fathers, the forefathers', 'Les pères, les aïeux', None, None),
    ('ጥበብ', 'Wisdom', 'Sagesse', None, None),
    ('ቃል', 'Word', 'Parole, mot', None, None),
], [
    (1, m(None, 'The grandfather says "ምሳሌ ያዳምጡ።" What is he going to do?', 'Le grand-père dit « ምሳሌ ያዳምጡ። » Que va-t-il faire ?', 'Tell a proverb',
          ['Tell a proverb', 'Go to sleep', 'Cook', 'Leave'], ['Dire un proverbe', 'Aller dormir', 'Cuisiner', 'Partir'],
          talk=talk('elder', 'ምሳሌ ያዳምጡ።', False))),
    (5, m(None, 'Where do the proverbs come from?', "D'où viennent les proverbes ?", 'From the forefathers',
          ['From the forefathers', 'From the radio', 'From the children', 'From books only'], ['Des aïeux', 'De la radio', 'Des enfants', 'Seulement des livres'],
          ex='ምሳሌ are the words of the አባቶች (forefathers), passed from elder to child.', exf="Les ምሳሌ sont les paroles des አባቶች (aïeux), transmises des anciens aux enfants.")),
    (9, m(None, 'Who usually speaks in proverbs in the town?', 'Qui parle souvent en proverbes en ville ?', 'The elders',
          ['The elders', 'The babies', 'Nobody', 'Only strangers'], ['Les anciens', 'Les bébés', 'Personne', 'Seulement les étrangers'],
          ex='The ሽማግሌ (elders) give advice with proverbs, without pointing at anyone.', exf="Les ሽማግሌ (anciens) conseillent avec des proverbes, sans viser personne.")),
    (13, act(None, 'ይቀመጡ፣ ያዳምጡ።', 'sit', 'elder', ['stand', 'come', 'water'], '"ይቀመጡ፣ ያዳምጡ" = sit and listen.', "« ይቀመጡ፣ ያዳምጡ » = asseyez-vous et écoutez.")),
    (17, m(None, 'Which word means "listen"?', 'Quel mot veut dire « écoute » ?', 'ያዳምጡ', ['ያዳምጡ', 'ይሂዱ', 'ይግቡ', 'ያጥፉ'])),
])

A = 'am-k2c2-'
C2 = topic(A, [
    ('አንድ እጅ እድፍ አያወጣም', 'One hand cannot wash out dirt', 'Une seule main ne lave pas la saleté',
     'A proverb: one hand alone cannot wash itself clean; people need each other.', "Un proverbe : une main seule ne se lave pas ; on a besoin les uns des autres."),
    ('እጅ', 'Hand', 'Main', None, None),
    ('እድፍ', 'Dirt, stain', 'Saleté, tache', None, None),
    ('መረዳዳት', 'Helping each other', "L'entraide", None, None),
    ('ሥራ', 'Work', 'Travail', None, None),
    ('ይርዱኝ', 'Help me (polite)', 'Aidez-moi', None, None),
], [
    (1, m(None, 'The grandfather: "አንድ እጅ እድፍ አያወጣም።" What does it teach?', 'Le grand-père : « አንድ እጅ እድፍ አያወጣም። » Que veut-il apprendre ?', 'People need to help each other',
          ['People need to help each other', 'Wash your hands', 'Work alone', 'Eat slowly'], ["On a besoin de s'entraider", 'Lave-toi les mains', 'Travaille seul', 'Mange lentement'],
          talk=talk('elder', 'አንድ እጅ እድፍ አያወጣም።', False))),
    (5, m(None, 'In the proverb, what does "እጅ" mean?', 'Dans le proverbe, que veut dire « እጅ » ?', 'Hand', ['Hand', 'Work', 'Water', 'Help'], ['Main', 'Travail', 'Eau', 'Aide'])),
    (9, m(None, 'Meron carries a heavy basket alone. Which proverb fits?', 'Meron porte seule un lourd panier. Quel proverbe convient ?', 'አንድ እጅ እድፍ አያወጣም',
          PROVERBS[1:2] + PROVERBS[:1] + PROVERBS[2:])),
    (13, act(None, 'ይርዱኝ! ቅርጫቱን ይውሰዱ።', 'basket', 'woman', ['sit', 'stand', 'water'], '"ይርዱኝ" = help me.', "« ይርዱኝ » = aidez-moi.")),
    (17, m(None, 'People greet someone at work with "በርቱ!" What does it mean?', "On salue quelqu'un au travail par « በርቱ ! » Qu'est-ce que ça veut dire ?", 'Keep it up! (be strong)',
           ['Keep it up! (be strong)', 'Stop working!', 'Go home!', 'Good night!'], ['Courage ! (tenez bon)', 'Arrêtez de travailler !', 'Rentrez !', 'Bonne nuit !'],
           ex='"በርቱ" = be strong: said to someone who is working. The answer: "አመሰግናለሁ".',
           exf="« በርቱ » = soyez forts : dit à quelqu'un qui travaille. La réponse : « አመሰግናለሁ ».",
           talk=talk('woman', 'በርቱ!', True, 'አመሰግናለሁ!'))),
])

A = 'am-k2c3-'
C3 = topic(A, [
    ('ቀስ በቀስ እንቁላል በእግሩ ይሄዳል', 'Slowly, slowly, the egg walks on its own legs', "Petit à petit, l'œuf marche sur ses pattes",
     'A proverb: be patient; an egg becomes a chick that walks. Big things come little by little.', "Un proverbe : sois patient ; l'œuf devient un poussin qui marche. Les grandes choses viennent petit à petit."),
    ('ቀስ በቀስ', 'Little by little', 'Petit à petit', None, None),
    ('እንቁላል', 'Egg', 'Œuf', None, None),
    ('እግር', 'Leg, foot', 'Jambe, pied', None, None),
    ('ትዕግሥት', 'Patience', 'Patience', None, None),
    ('መንገድ', 'Road, way', 'Route, chemin', None, None),
], [
    (1, m(None, 'The grandfather: "ቀስ በቀስ እንቁላል በእግሩ ይሄዳል።" What does it teach?', 'Le grand-père : « ቀስ በቀስ እንቁላል በእግሩ ይሄዳል። » Que veut-il apprendre ?', 'Be patient: big things come little by little',
          ['Be patient: big things come little by little', 'Eggs are food', 'Walk fast', 'Never travel'], ['Sois patient : les grandes choses viennent petit à petit', 'Les œufs se mangent', 'Marche vite', 'Ne voyage jamais'],
          talk=talk('elder', 'ቀስ በቀስ እንቁላል በእግሩ ይሄዳል።', False))),
    (5, m(None, 'In the proverb, what does "እንቁላል" mean?', 'Dans le proverbe, que veut dire « እንቁላል » ?', 'Egg', ['Egg', 'Road', 'Leg', 'Bread'],
          ['Œuf', 'Route', 'Jambe', 'Pain'])),
    (9, m(None, 'Dawit wants to learn all the fidel letters in one day. Which proverb do you tell him?', 'Dawit veut apprendre toutes les lettres du fidel en un jour. Quel proverbe lui dis-tu ?', 'ቀስ በቀስ እንቁላል በእግሩ ይሄዳል',
          PROVERBS)),
    (12, road(None, 'ይጠንቀቁ! በቀጥታ ይሂዱ።', 'straight', 'Be careful and go straight.', "Faites attention et allez tout droit.")),
    (16, m(None, 'Which word means "road"?', 'Quel mot veut dire « route » ?', 'መንገድ', ['መንገድ', 'እግር', 'እጅ', 'ቃል'])),
])

A = 'am-k2c4-'
C4 = topic(A, [
    ('የአባይ ልጅ ውሃ ጠማው', "The Nile's child is thirsty", "L'enfant du Nil a soif",
     'A proverb: having plenty all around you and still going without it. (አባይ = the Blue Nile, which starts in Ethiopia.)',
     "Un proverbe : avoir de tout autour de soi et en manquer quand même. (አባይ = le Nil Bleu, qui naît en Éthiopie.)"),
    ('አባይ', 'The Blue Nile', 'Le Nil Bleu', None, None),
    ('ጅብ ከሄደ ውሻ ጮኸ', 'The dog barked after the hyena had gone', "Le chien a aboyé après le départ de la hyène",
     'A proverb: complaining or acting when it is already too late.', "Un proverbe : se plaindre ou agir quand il est déjà trop tard."),
    ('ጅብ', 'Hyena', 'Hyène', None, None),
    ('ውሻ', 'Dog', 'Chien', None, None),
    ('ጠማው', 'He was thirsty', 'Il avait soif', None, None),
], [
    (1, m(None, 'The grandfather: "የአባይ ልጅ ውሃ ጠማው።" What does it teach?', 'Le grand-père : « የአባይ ልጅ ውሃ ጠማው። » Que veut-il apprendre ?', 'You can lack what is all around you',
          ['You can lack what is all around you', 'Drink a lot of water', 'Rivers are dangerous', 'Children are thirsty'],
          ["On peut manquer de ce qui est tout autour de soi", "Bois beaucoup d'eau", 'Les rivières sont dangereuses', 'Les enfants ont soif'],
          talk=talk('elder', 'የአባይ ልጅ ውሃ ጠማው።', False))),
    (5, m(None, 'The grandfather: "ጅብ ከሄደ ውሻ ጮኸ።" What does it teach?', 'Le grand-père : « ጅብ ከሄደ ውሻ ጮኸ። » Que veut-il apprendre ?', 'Acting when it is too late is no use',
          ['Acting when it is too late is no use', 'Dogs are brave', 'Hyenas are fast', 'Sit down'], ['Agir trop tard ne sert à rien', 'Les chiens sont courageux', 'Les hyènes sont rapides', 'Assieds-toi'],
          talk=talk('elder', 'ጅብ ከሄደ ውሻ ጮኸ።', False))),
    (9, act(None, 'ዝናብ ሊመጣ ነው! ቅርጫቱን ይውሰዱ።', 'basket', 'woman', ['sit', 'come', 'water'], 'The rain is coming: help Meron with her basket.', "La pluie arrive : aide Meron avec son panier.")),
    (12, m(None, 'Dawit shouts "Stop, thief!" an hour after the thief ran away. Which proverb fits?', "Dawit crie « Au voleur ! » une heure après sa fuite. Quel proverbe convient ?", 'ጅብ ከሄደ ውሻ ጮኸ',
           PROVERBS[3:] + PROVERBS[:3])),
    (16, m(None, 'A family grows coffee but has no coffee to drink at home. Which proverb fits?', "Une famille cultive le café mais n'en a pas à boire. Quel proverbe convient ?", 'የአባይ ልጅ ውሃ ጠማው',
           PROVERBS[2:] + PROVERBS[:2])),
])

C5 = revision('am-k2c5-', [C1, C2, C3, C4])

C6 = day('am-k2c6-', [
    (1, m(None, 'Evening by the fire. The grandfather says "ያዳምጡ።" What do you do?', "Le soir près du feu. Le grand-père dit « ያዳምጡ። » Que fais-tu ?", 'Listen',
          ['Listen', 'Leave', 'Sing', 'Sleep'], ['Écouter', 'Partir', 'Chanter', 'Dormir'], talk=talk('elder', 'ያዳምጡ።', False))),
    (4, act(None, 'ይቀመጡ፣ ያዳምጡ።', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit and listen.', "Asseyez-vous et écoutez.")),
    (7, m(None, 'Meron needs help carrying the coffee things. What does she say?', "Meron a besoin d'aide pour porter le café. Que dit-elle ?", 'ይርዱኝ',
          ['ይርዱኝ', 'ያዳምጡ', 'ይጠንቀቁ', 'ችግር የለም'])),
    (10, act(None, 'እባክዎ ውሃ ይስጡኝ።', 'water', 'elder', ['basket', 'sit', 'come'], 'Talking makes the grandfather thirsty.', "Parler donne soif au grand-père.")),
    (13, m(None, 'Dawit wants everything at once. What does the grandfather tell him?', 'Dawit veut tout, tout de suite. Que lui dit le grand-père ?', 'ቀስ በቀስ እንቁላል በእግሩ ይሄዳል',
           PROVERBS)),
    (16, m(None, '"ምሳሌ የአባቶች ቃል ነው።" What does the grandfather say?', '« ምሳሌ የአባቶች ቃል ነው። » Que dit le grand-père ?', 'Proverbs are the words of the forefathers',
           ['Proverbs are the words of the forefathers', 'Proverbs are for children', 'Proverbs are songs', 'Proverbs are new'],
           ['Les proverbes sont les paroles des aïeux', 'Les proverbes sont pour les enfants', 'Les proverbes sont des chansons', 'Les proverbes sont nouveaux'])),
], [C1, C2, C3, C4])

C7 = boss('am-k2c7-',
          m(None, 'The proverbs test. Finish the proverb: "ቀስ በቀስ እንቁላል …"', "L'épreuve des proverbes. Termine le proverbe : « ቀስ በቀስ እንቁላል … »", 'በእግሩ ይሄዳል',
            ['በእግሩ ይሄዳል', 'እድፍ አያወጣም', 'ውሃ ጠማው', 'ውሻ ጮኸ'], talk=talk('elder', 'ቀስ በቀስ እንቁላል …', False),
            ex='"ቀስ በቀስ እንቁላል በእግሩ ይሄዳል" = slowly, slowly, the egg walks on its own legs.', exf="« ቀስ በቀስ እንቁላል በእግሩ ይሄዳል » = petit à petit, l'œuf marche sur ses pattes."),
          m(None, 'The grandfather: "ጥበበኛ ነዎት!" What does he say?', "Le grand-père : « ጥበበኛ ነዎት ! » Que dit-il ?", 'You are wise!',
            ['You are wise!', 'You are tired!', 'You talk too much!', 'You are late!'], ['Tu es sage !', 'Tu es fatigué !', 'Tu parles trop !', 'Tu es en retard !'],
            ex='"ጥበበኛ" = a wise person (ጥበብ = wisdom), "ነዎት" = you are (polite).', exf="« ጥበበኛ » = un sage (ጥበብ = sagesse), « ነዎት » = vous êtes.",
            talk=talk('elder', 'ጥበበኛ ነዎት!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('am-k2c-1', 'ምሳሌ: what proverbs are', 'ምሳሌ : ce que sont les proverbes', C1),
      ('am-k2c-2', 'አንድ እጅ: helping each other', "አንድ እጅ : l'entraide", C2),
      ('am-k2c-3', 'ቀስ በቀስ: little by little', 'ቀስ በቀስ : petit à petit', C3),
      ('am-k2c-4', 'The Nile and the hyena', 'Le Nil et la hyène', C4),
      ('am-k2c-5', 'Revision: the proverbs chest', 'Révision : le coffre des proverbes', C5),
      ('am-k2c-6', 'An evening of proverbs', 'Une soirée de proverbes', C6),
      ('am-k2c-7', "The grandfather's proverbs test", "L'épreuve des proverbes du grand-père", C7)]

if __name__ == '__main__':
    lk.write(START, END, 2, {1: S1, 2: S2, 3: S3})
