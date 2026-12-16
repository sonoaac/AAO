"""Chichewa stage 2, Pabwalo pa Agogo (Agogo Banda's bwalo): 3 sections x 7 lessons (12/14, notes/chichewa-plan.md).
Mirrors IGBO stage 2 ("At the Obi") lesson for lesson:
  1 At the elder's bwalo: Odi! Lowani! / Takulandirani, water first for the guest, please + thank you, pepani,
    Bwera! Pita! Mphatso's ng'oma + the dance, an evening at the bwalo, Agogo's test
  2 Questions and answers: ndani / chiyani, kuti + the crossroads, zingati + counting mbatata (sweet potatoes), liti / chifukwa chiyani
  3 Miyambi (proverbs): what miyambi are, Mutu umodzi susenza denga, Wofunsa sasochera, Pang'ono pang'ono ndi mtolo +
    Kuyenda ndi kuona (art/CHICHEWA_RESEARCH.md; a native speaker must confirm the wording).
Re-run AFTER chichewa_stage1.py:  python art/lessons/chichewa_stage2.py   (every line needs native review)"""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('lk', Path(__file__).resolve().parent / 'chichewa_kit.py')
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
m, ty, talk, road, act = lk.m, lk.ty, lk.talk, lk.road, lk.act
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
START, END = '  // >>> stage-2 (art/lessons/chichewa_stage2.py)', '  // <<< stage-2'


def count(i, line, n, npc, ex, exf):
    """`npc` asks for n sweet potatoes (mbatata) at the bwalo; the learner hands them over one by one, then gives."""
    lo = max(1, min(n - 1, 7))
    opts = [str(k) for k in range(lo, lo + 4)]
    who = lk.WHO[npc]
    return m(i, f'{who} asks: "{line}" Give the right number.', f'{who} demande : « {line} » Donne le bon nombre.',
             str(n), opts, opts, str(n), ex, exf, act={'scene': 'obi', 'line': line, 'npc': npc, 'count': 'yam'})


# ══ Section 1: at the elder's bwalo (Igbo: Nnọọ n'Obi / Biko na Daalụ / Ndo / Obinna's dance / revision / day / council) ══
A = 'ny-k2a1-'
A1 = topic(A, [
    ('Bwalo', 'Meeting place of the village', 'Lieu de réunion du village', '"Bwalo" = the open ground by the village head\'s house where people meet and talk.',
     "« Bwalo » = la place près de la maison du chef où l'on se réunit et parle."),
    ('Wamkulu', 'Elder, older person', 'Ancien, aîné', None, None),
    ('Takulandirani', 'Welcome', 'Bienvenue', None, None),
    ('Khalani pansi', 'Sit down', 'Asseyez-vous', '"Khalani" = sit, stay (polite); "pansi" = down.', "« Khalani » = asseyez-vous, restez ; « pansi » = en bas."),
    ('Mlendo', 'Guest, visitor', 'Invité, visiteur', None, None),
    ('Odi!', 'May I come in? (at the door)', 'Je peux entrer ? (à la porte)', '"Odi!" = what you call at a door or a yard instead of knocking. The answer: "Lowani!" = come in.',
     "« Odi ! » = ce qu'on crie à une porte au lieu de frapper. La réponse : « Lowani ! » = entrez."),
    ('Lowani', 'Come in', 'Entrez', None, None),
], [
    (1, m(None, "You reach Agogo Banda's home. He greets you at the bwalo. What does he say?", "Tu arrives chez Agogo Banda. Il t'accueille au bwalo. Que dit-il ?",
          'Welcome', ['Welcome', 'Goodbye', 'Sorry', 'Go away'], ['Bienvenue', 'Au revoir', 'Pardon', 'Va-t-en'],
          talk=talk('elder', 'Takulandirani, mwana wanga!', True, 'Zikomo, Agogo!'))),
    (4, act(None, 'Takulandirani. Khalani pansi.', 'sit', 'elder', ['stand', 'come', 'water'], 'The elder welcomes you and asks you to sit.',
            "L'ancien t'accueille et te demande de t'asseoir.")),
    (8, m(None, 'A guest sits down in a Malawian home. What comes first?', "Un invité s'assoit dans une maison malawite. Que vient-il en premier ?", 'Water to drink',
          ['Water to drink', 'A bill to pay', 'A song', 'A test'], ["De l'eau à boire", 'Une note à payer', 'Une chanson', 'Un examen'],
          ex='The host offers water and a seat first, then the greetings, then asks why you have come.',
          exf="L'hôte offre d'abord de l'eau et un siège, puis les salutations, puis demande pourquoi tu viens.")),
    (11, act(None, 'Bweretsani madzi a mlendo.', 'water', 'woman', ['sit', 'come', 'basket'], '"A mlendo" = for the guest.', "« A mlendo » = pour l'invité.")),
    (14, m(None, 'You call "Odi!" at the door. Agogo answers "Lowani!" What does he mean?', 'Tu cries « Odi ! » à la porte. Agogo répond « Lowani ! » Que veut-il dire ?', 'Come in',
           ['Come in', 'Go away', 'Sit down', 'Wait'], ['Entrez', 'Va-t-en', 'Assieds-toi', 'Attends'], talk=talk('elder', 'Lowani!', True))),
    (17, act(None, 'Bwerani kuno, mlendo.', 'come', 'woman', ['sit', 'stand', 'basket'], 'Chikondi calls the guest over: you!', "Chikondi appelle l'invité : toi !")),
])

A = 'ny-k2a2-'
A2 = topic(A, [
    ('Ndapempha', 'Please, I ask you', 'Je vous en prie', '"Ndapempha" = I ask, I beg: a very polite please.', "« Ndapempha » = je demande : un s'il vous plaît très poli."),
    ('Zikomo kwambiri', 'Thank you very much', 'Merci beaucoup', None, None),
    ('Palibe vuto', "No problem, you're welcome", 'Pas de problème, de rien', None, None),
    ('Mbatata', 'Sweet potato', 'Patate douce', None, None),
    ('Ndibweretsereni', 'Bring me (polite)', 'Apportez-moi', None, None),
    ('Landirani', 'Take, receive (polite)', 'Prenez, recevez', None, None),
], [
    (1, act(None, 'Chonde, ndipatseni madzi, mwana wanga.', 'water', 'elder', ['sit', 'come', 'basket'], '"Ndipatseni madzi" = give me water: the elder asks politely.',
            "« Ndipatseni madzi » = donnez-moi de l'eau : l'ancien demande poliment.")),
    (5, m(None, 'Agogo says "Zikomo kwambiri!" What do you answer?', 'Agogo dit « Zikomo kwambiri ! » Que réponds-tu ?', 'Palibe vuto',
          ['Palibe vuto', 'Takulandirani', 'Khalani pansi', 'Pepani'], talk=talk('elder', 'Zikomo kwambiri!', True, 'Palibe vuto, Agogo!'))),
    (9, act(None, 'Chonde, ndibweretsereni mbatata.', 'giveyam', 'woman', ['water', 'sit', 'come'], '"Ndibweretsereni mbatata" = bring me the sweet potato.', "« Ndibweretsereni mbatata » = apportez-moi la patate douce.")),
    (13, m(None, 'Kondwani hands you a sweet potato: "Landirani!" What does he mean?', 'Kondwani te tend une patate douce : « Landirani ! » Que veut-il dire ?', 'Take it',
           ['Take it', 'Throw it', 'Cook it', 'Sell it'], ['Prends-la', 'Lance-la', 'Cuis-la', 'Vends-la'], talk=talk('ugo', 'Landirani!', False, 'Zikomo!'))),
    (17, act(None, 'Ndapempha, nyamula dengu langa.', 'basket', 'woman', ['sit', 'water', 'yam'], 'Help her: take her basket.', "Aide-la : prends son panier.")),
])

A = 'ny-k2a3-'
A3 = topic(A, [
    ('Pepani', 'Sorry', 'Pardon, désolé', None, None),
    ('Ndalakwa', 'I made a mistake', 'Je me suis trompé', '"Nda-lakwa" = I went wrong.', "« Nda-lakwa » = je me suis trompé."),
    ('Lagwa', 'It fell', 'Ça est tombé', None, None),
    ('Ndavulala', 'I am hurt', "Je me suis blessé", None, None),
    ('Musadandaule', 'Do not worry', 'Ne vous inquiétez pas', '"Musadandaule" = do not worry, never mind.', "« Musadandaule » = ne vous inquiétez pas, ce n'est rien."),
    ('Pepani kwambiri', 'So sorry', 'Vraiment désolé', None, None),
], [
    (2, act(None, 'Dengu lagwa! Chonde, tola dengu.', 'basket', 'woman', ['sit', 'come', 'water'], '"Lagwa" = it fell; "tola" = pick up.',
            "« Lagwa » = c'est tombé ; « tola » = ramasse.")),
    (5, m(None, "You knock over Agogo's cup. What do you say?", "Tu renverses la tasse d'Agogo. Que dis-tu ?", 'Pepani, Agogo',
          ['Pepani, Agogo', 'Takulandirani, Agogo', 'Lowani, Agogo', 'Tiyeni, Agogo'],
          ex='"Pepani" = I am sorry.', exf="« Pepani » = je suis désolé.")),
    (9, m(None, 'Agogo answers "Musadandaule, palibe vuto." What does he mean?', 'Agogo répond « Musadandaule, palibe vuto. » Que veut-il dire ?', 'Never mind, no problem',
          ['Never mind, no problem', 'Go home now', 'Pay for the cup', 'Say it again'], ["Ce n'est rien, pas de problème", 'Rentre maintenant', 'Paie la tasse', 'Répète'],
          talk=talk('elder', 'Musadandaule, palibe vuto.', False))),
    (13, m(None, 'You gave the wrong answer. What do you say?', 'Tu as donné la mauvaise réponse. Que dis-tu ?', 'Ndalakwa',
           ['Ndalakwa', 'Lagwa', 'Lowani', 'Landirani'])),
    (17, m(None, 'Chikondi cut her finger in the kitchen. What do you say?', "Chikondi s'est coupé le doigt à la cuisine. Que dis-tu ?", 'Pepani kwambiri',
           ['Pepani kwambiri', 'Ndalakwa', 'Palibe vuto', 'Lowani'], talk=talk('woman', 'Ndavulala!', False, 'Pepani kwambiri!'))),
])

A = 'ny-k2a4-'
A4 = topic(A, [
    ("Ng'oma", 'Drum', 'Tambour', None, None),
    ('Vina', 'Dance', 'Danse', '"Vina" = dance! "Tivine" = let us dance.', "« Vina » = danse ! « Tivine » = dansons."),
    ('Gule', 'A dance', 'Une danse', '"Gule Wamkulu" = the great dance of the Chewa masked dancers.', "« Gule Wamkulu » = la grande danse des danseurs masqués chewa."),
    ('Nyimbo', 'Song, music', 'Chanson, musique', None, None),
    ('Imirira', 'Stand up', 'Lève-toi', None, None),
    ('Bwera', 'Come', 'Viens', None, None),
    ('Pita', 'Go', 'Va', None, None),
], [
    (1, m(None, "Mphatso beats the ng'oma and calls \"Tivine!\" What does he want?", "Mphatso frappe le ng'oma et crie « Tivine ! » Que veut-il ?", 'To dance together',
          ['To dance together', 'To eat together', 'To go to sleep', 'To be quiet'], ['Danser ensemble', 'Manger ensemble', 'Aller dormir', 'Se taire'],
          ex='"Tivine" = let us dance. The Gule Wamkulu masked dance of the Chewa is on the UNESCO heritage list (2005).',
          exf="« Tivine » = dansons. La danse masquée Gule Wamkulu des Chewa est au patrimoine de l'UNESCO (2005).")),
    (4, act(None, 'Imirira!', 'stand', 'obinna', ['sit', 'left', 'water'], '"Imirira" = stand up.', "« Imirira » = lève-toi.", seated=True)),
    (7, act(None, 'Bwera kuno!', 'come', 'obinna', ['sit', 'right', 'basket'], '"Bwera kuno" = come here.', "« Bwera kuno » = viens ici.")),
    (10, act(None, 'Pita kumanja!', 'right', 'obinna', ['left', 'sit', 'water'], '"Kumanja" = to the right.', "« Kumanja » = à droite.")),
    (13, act(None, 'Pita kumanzere!', 'left', 'obinna', ['right', 'sit', 'basket'], '"Kumanzere" = to the left.', "« Kumanzere » = à gauche.")),
    (16, act(None, 'Tivine! Vina!', 'dance', 'obinna', ['sit', 'left', 'right'], '"Vina!" = dance!', "« Vina ! » = danse !")),
    (19, act(None, 'Zabwino! Tsopano khala pansi.', 'sit', 'obinna', ['stand', 'dance', 'water'], '"Tsopano" = now; "khala pansi" = sit down (to a friend).', "« Tsopano » = maintenant ; « khala pansi » = assieds-toi.")),
])

A5 = revision('ny-k2a5-', [A1, A2, A3, A4])

A6 = day('ny-k2a6-', [
    (1, m(None, "Evening at Agogo's bwalo. He greets you. What do you answer?", "Le soir au bwalo d'Agogo. Il te salue. Que réponds-tu ?", 'Madzulo abwino, Agogo',
          ['Madzulo abwino, Agogo', 'Madzulo abwino, mnzanga', 'Gonani bwino', 'Landirani'], talk=talk('elder', 'Madzulo abwino, mwana wanga!', True, 'Takulandirani!'))),
    (5, act(None, 'Khalani pansi.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit when you are told.', "Assieds-toi quand on te le dit.")),
    (8, act(None, 'Bweretsani madzi a alendo.', 'water', 'woman', ['basket', 'sit', 'come'], '"Alendo" = guests (many).', "« Alendo » = les invités.")),
    (11, act(None, 'Chonde, ndibweretsereni mbatata.', 'giveyam', 'elder', ['water', 'sit', 'come'], 'The elder asks for the sweet potato.', "L'ancien demande la patate douce.")),
    (14, act(None, 'Imirira! Vina!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Mphatso plays: dance!', "Mphatso joue : danse !")),
    (17, m(None, "You step on Kondwani's foot while dancing. What do you say?", 'Tu marches sur le pied de Kondwani en dansant. Que dis-tu ?', 'Pepani',
           ['Pepani', 'Takulandirani', 'Lowani', 'Vina'])),
], [A1, A2, A3, A4])

A7 = boss('ny-k2a7-',
          m(None, "Agogo's test. You arrive while Agogo and two old men sit at the bwalo. What do you do?", "L'épreuve d'Agogo. Tu arrives quand Agogo et deux vieillards sont assis au bwalo. Que fais-tu ?",
            'Greet them all: Moni nonse', ['Greet them all: Moni nonse', 'Greet only the youngest', 'Say nothing and sit', 'Shout Uli bwanji from the path'],
            ['Les saluer tous : Moni nonse', 'Saluer seulement le plus jeune', "Ne rien dire et s'asseoir", 'Crier Uli bwanji du chemin'],
            ex='Walk up, bend the knee, clap softly and greet them all: "Moni nonse" (nonse = all of you).',
            exf="Approche, plie le genou, tape doucement des mains et salue-les tous : « Moni nonse » (nonse = vous tous).",
            talk=talk('elder', 'Takulandirani, mwana wanga!', True, 'Zikomo!')),
          m(None, 'Agogo Banda: "Ndinu mwana wabwino!" What are you?', "Agogo Banda : « Ndinu mwana wabwino ! » Que es-tu ?", 'A good child',
            ['A good child', 'A hungry child', 'A late child', 'A lost child'], ['Un bon enfant', 'Un enfant affamé', 'Un enfant en retard', 'Un enfant perdu'],
            ex='"Mwana wabwino" = a good child: your title for this stage!', exf="« Mwana wabwino » = un bon enfant : ton titre !",
            talk=talk('elder', 'Zabwino! Ndinu mwana wabwino!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('ny-k2a-1', "Odi! Lowani! Arriving at Agogo's bwalo", "Odi ! Lowani ! Arriver au bwalo d'Agogo", A1),
      ('ny-k2a-2', 'Chonde ndi Zikomo: please and thank you', "Chonde ndi Zikomo : s'il vous plaît et merci", A2),
      ('ny-k2a-3', 'Pepani! Saying sorry', 'Pepani ! Demander pardon', A3),
      ('ny-k2a-4', "Bwera! Pita! Mphatso's ng'oma and the dance", "Bwera ! Pita ! Le ng'oma de Mphatso et la danse", A4),
      ('ny-k2a-5', 'Revision: the bwalo chest', 'Révision : le coffre du bwalo', A5),
      ('ny-k2a-6', "Madzulo pabwalo: an evening at Agogo's", "Madzulo pabwalo : une soirée chez Agogo", A6),
      ('ny-k2a-7', "Agogo Banda's test", "L'épreuve d'Agogo Banda", A7)]

# ══ Section 2: questions and answers (Igbo: onye / gịnị, ebee + road, olee mgbe / ole + yams, maka gịnị) ══
A = 'ny-k2b1-'
B1 = topic(A, [
    ('Ndani?', 'Who?', 'Qui ?', None, None),
    ('Chiyani?', 'What?', 'Quoi ?', None, None),
    ('Ichi nchiyani?', 'What is this?', "Qu'est-ce que c'est ?", '"Ichi" = this (thing), "nchiyani" = is what.', "« Ichi » = ceci, « nchiyani » = c'est quoi."),
    ('Ndi ndani?', 'Who is it?', "Qui est-ce ?", None, None),
    ('Ichi', 'This', 'Ceci', None, None),
    ('Nzoona', 'It is true, that is right', "C'est vrai", None, None),
], [
    (1, m(None, 'Someone calls "Odi!" Chikondi asks "Ndi ndani?" What does she want to know?', "Quelqu'un crie « Odi ! » Chikondi demande « Ndi ndani ? » Que veut-elle savoir ?", 'Who it is',
          ['Who it is', 'What time it is', 'Where it is', 'How much it is'], ["Qui c'est", 'Quelle heure il est', "Où c'est", 'Combien ça coûte'],
          talk=talk('woman', 'Ndi ndani?', False, 'Ndine!'))),
    (5, m(None, 'Kondwani holds up a strange fruit: "Ichi nchiyani?" What does he ask?', 'Kondwani montre un fruit étrange : « Ichi nchiyani ? » Que demande-t-il ?', 'What is this?',
          ['What is this?', 'Who is this?', 'Where is it?', 'Why?'], ["Qu'est-ce que c'est ?", 'Qui est-ce ?', 'Où est-ce ?', 'Pourquoi ?'],
          talk=talk('ugo', 'Ichi nchiyani?', False))),
    (9, m(None, 'Chikondi: "Uyu ndi Agogo Banda?" You agree. What do you say?', "Chikondi : « Uyu ndi Agogo Banda ? » Tu es d'accord. Que dis-tu ?", 'Inde, nzoona',
          ['Inde, nzoona', 'Ayi', 'Pepani', 'Landirani'], ex='"Uyu" = this (person); "nzoona" = it is true.', exf="« Uyu » = celui-ci ; « nzoona » = c'est vrai.")),
    (13, act(None, 'Chonde, ndipatseni kapu iyi.', 'water', 'elder', ['basket', 'sit', 'come'], '"Kapu iyi" = this cup.', "« Kapu iyi » = cette tasse.")),
    (17, m(None, 'Which word asks "who?"', 'Quel mot demande « qui ? »', 'Ndani', ['Ndani', 'Chiyani', 'Kuti', 'Zingati'])),
])

A = 'ny-k2b2-'
B2 = topic(A, [
    ('Kuti?', 'Where?', 'Où ?', None, None),
    ('Chili kuti?', 'Where is it?', 'Où est-ce ?', None, None),
    ('Mukupita kuti?', 'Where are you going?', 'Où allez-vous ?', '"Mukupita" = you are going (polite).', "« Mukupita » = vous allez."),
    ('Ndikupita kunyumba', 'I am going home', 'Je rentre à la maison', None, None),
    ('Pafupi', 'Near, close by', 'Tout près', None, None),
    ('Kutali', 'Far', 'Loin', None, None),
], [
    (1, m(None, 'Kondwani meets you on the path: "Mukupita kuti?" What does he ask?', 'Kondwani te croise sur le chemin : « Mukupita kuti ? » Que demande-t-il ?', 'Where are you going?',
          ['Where are you going?', 'Where is the market?', 'Who are you?', 'How are you?'], ['Où vas-tu ?', 'Où est le marché ?', 'Qui es-tu ?', 'Comment vas-tu ?'],
          talk=talk('ugo', 'Mukupita kuti?', False, 'Ndikupita kunyumba!'))),
    (4, road(None, 'Sukulu ili kumanja. Pitani kumeneko!', 'right', '"Sukulu ili kumanja" = the school is on the right. "Kumeneko" = there.',
             "« Sukulu ili kumanja » = l'école est à droite. « Kumeneko » = là-bas.")),
    (7, road(None, 'Msika? Pitani molunjika!', 'straight', 'The market: go straight on.', "Le marché : allez tout droit.")),
    (10, road(None, 'Kunyumba kwanu kuli kumanzere.', 'left', '"Kunyumba kwanu" = your home: on the left.', "« Kunyumba kwanu » = votre maison : à gauche.")),
    (13, m(None, 'Is the market near? Chikondi: "Ayi, uli kutali." What does she mean?', 'Le marché est-il près ? Chikondi : « Ayi, uli kutali. » Que veut-elle dire ?', 'No, it is far',
           ['No, it is far', 'Yes, it is near', 'It is closed', 'It is new'], ["Non, c'est loin", "Oui, c'est près", "C'est fermé", "C'est nouveau"])),
    (16, road(None, 'Mwasochera! Bwererani!', 'back', '"Mwasochera" = you are lost: go back.', "« Mwasochera » = vous êtes perdu : faites demi-tour.")),
])

A = 'ny-k2b3-'
B3 = topic(A, [
    ('Zingati?', 'How many?', 'Combien ?', '"Zingati" = how many (for things like mbatata).', "« Zingati » = combien (pour des choses comme mbatata)."),
    ('Imodzi', 'One', 'Un', '"Imodzi" = one (mbatata imodzi). The number comes after the thing and agrees with it.', "« Imodzi » = un (mbatata imodzi). Le nombre vient après la chose et s'accorde."),
    ('Ziwiri', 'Two', 'Deux', None, None),
    ('Zitatu', 'Three', 'Trois', None, None),
    ('Zinayi', 'Four', 'Quatre', None, None),
    ('Zisanu', 'Five', 'Cinq', None, None),
], [
    (2, count(None, 'Ndipatseni mbatata imodzi.', 1, 'elder', '"Imodzi" = one: mbatata imodzi = one sweet potato. The number comes AFTER the thing.',
              "« Imodzi » = un : mbatata imodzi = une patate douce. Le nombre vient APRÈS la chose.")),
    (5, count(None, 'Ndibweretsereni mbatata ziwiri.', 2, 'woman', 'Mbatata ziwiri = two sweet potatoes.', "Mbatata ziwiri = deux patates douces.")),
    (8, count(None, 'Mbatata zitatu, chonde.', 3, 'ugo', 'Mbatata zitatu = three sweet potatoes.', "Mbatata zitatu = trois patates douces.")),
    (11, m(None, 'Agogo asks "Muli ndi mbatata zingati?" What does he want to know?', 'Agogo demande « Muli ndi mbatata zingati ? » Que veut-il savoir ?', 'How many sweet potatoes you have',
           ['How many sweet potatoes you have', 'Where the sweet potatoes are', 'Who cooked the sweet potatoes', 'If the sweet potatoes are good'],
           ['Combien de patates douces tu as', 'Où sont les patates douces', 'Qui a cuit les patates douces', 'Si les patates douces sont bonnes'],
           ex='"Muli ndi" = you have, "zingati" = how many.', exf="« Muli ndi » = vous avez, « zingati » = combien.")),
    (14, count(None, 'Ndikufuna mbatata zinayi.', 4, 'elder', '"Ndikufuna" = I want. Mbatata zinayi = four sweet potatoes.', "« Ndikufuna » = je veux. Mbatata zinayi = quatre patates douces.")),
    (18, count(None, 'Ndibweretsereni mbatata zisanu.', 5, 'woman', 'Mbatata zisanu = five sweet potatoes.', "Mbatata zisanu = cinq patates douces.")),
])

A = 'ny-k2b4-'
B4 = topic(A, [
    ('Liti?', 'When?', 'Quand ?', None, None),
    ('Chifukwa chiyani?', 'Why?', 'Pourquoi ?', None, None),
    ('Chifukwa', 'Because', 'Parce que', None, None),
    ('Mvula ikubwera', 'Rain is coming', 'La pluie arrive', None, None),
    ('Ndili ndi njala', 'I am hungry', "J'ai faim", '"Ndili ndi njala" = I am with hunger: I am hungry.', "« Ndili ndi njala » = je suis avec la faim : j'ai faim."),
    ('Tsopano', 'Now', 'Maintenant', None, None),
], [
    (1, m(None, 'Chikondi: "Mudzabwera liti?" What does she ask?', 'Chikondi : « Mudzabwera liti ? » Que demande-t-elle ?', 'When will you come?',
          ['When will you come?', 'Why did you come?', 'Who came?', 'Where are you?'], ['Quand viendras-tu ?', 'Pourquoi es-tu venu ?', 'Qui est venu ?', 'Où es-tu ?'],
          talk=talk('woman', 'Mudzabwera liti?', False, 'Mawa!'))),
    (5, m(None, 'Kondwani: "Mukulira chifukwa chiyani?" What does he ask?', 'Kondwani : « Mukulira chifukwa chiyani ? » Que demande-t-il ?', 'Why are you crying?',
          ['Why are you crying?', 'When are you crying?', 'Who is crying?', 'Are you eating?'], ['Pourquoi pleures-tu ?', 'Quand pleures-tu ?', 'Qui pleure ?', 'Tu manges ?'])),
    (9, m(None, '"Ndikupita kunyumba chifukwa ndili ndi njala." Why is he going home?', '« Ndikupita kunyumba chifukwa ndili ndi njala. » Pourquoi rentre-t-il ?', 'He is hungry',
          ['He is hungry', 'He is tired', 'It is raining', 'He is late'], ['Il a faim', 'Il est fatigué', 'Il pleut', 'Il est en retard'],
          ex='"Chifukwa" = because; "ndili ndi njala" = I am hungry.', exf="« Chifukwa » = parce que ; « ndili ndi njala » = j'ai faim.")),
    (13, act(None, 'Mvula ikubwera! Nyamula dengu.', 'basket', 'woman', ['sit', 'water', 'yam'], '"Mvula ikubwera" = the rain is coming: take the basket in.', "« Mvula ikubwera » = la pluie arrive : rentre le panier.")),
    (17, m(None, 'Which word means "because"?', 'Quel mot veut dire « parce que » ?', 'Chifukwa', ['Chifukwa', 'Kuti', 'Tsopano', 'Ndani'])),
])

B5 = revision('ny-k2b5-', [B1, B2, B3, B4])

B6 = day('ny-k2b6-', [
    (1, m(None, 'Kondwani: "Mukupita kuti?" You are going to the market. What do you say?', 'Kondwani : « Mukupita kuti ? » Tu vas au marché. Que dis-tu ?', 'Ndikupita kumsika',
          ['Ndikupita kumsika', 'Ndikupita kunyumba', 'Ndikupita kusukulu', 'Ndi ndani'], talk=talk('ugo', 'Mukupita kuti?', False))),
    (4, road(None, 'Pitani molunjika!', 'straight', 'Straight on to the market.', "Tout droit vers le marché.")),
    (7, count(None, 'Ndipatseni mbatata ziwiri.', 2, 'woman', 'Two sweet potatoes.', "Deux patates douces.")),
    (10, m(None, 'Agogo holds up his walking stick: "Ichi nchiyani?" What is he asking?', "Agogo lève sa canne : « Ichi nchiyani ? » Que demande-t-il ?",
           'What is this?', ['What is this?', 'Who is this?', 'How many?', 'When?'], ["Qu'est-ce que c'est ?", 'Qui est-ce ?', 'Combien ?', 'Quand ?'])),
    (13, road(None, 'Pitani kumanzere, bwererani kunyumba.', 'left', 'Left to go home ("bwererani" = go back).', "À gauche pour rentrer (« bwererani » = retournez).")),
    (16, count(None, 'Ndikufuna mbatata zitatu.', 3, 'elder', 'Three sweet potatoes for Agogo.', "Trois patates douces pour Agogo.")),
    (19, m(None, '"Mwabwera chifukwa chiyani?" The best answer:', '« Mwabwera chifukwa chiyani ? » La meilleure réponse :', 'Chifukwa ndikufuna kukuonani',
           ['Chifukwa ndikufuna kukuonani', 'Zingati', 'Ndani', 'Ichi nchiyani'], ex='"Mwabwera chifukwa chiyani?" = why did you come? "Because I want to see you."',
           exf="« Mwabwera chifukwa chiyani ? » = pourquoi êtes-vous venu ? « Parce que je veux vous voir. »")),
], [B1, B2, B3, B4])

B7 = boss('ny-k2b7-',
          m(None, 'The questions test. Agogo points at the market path: "Msika uli kuti?" Where is it?', "L'épreuve des questions. Agogo montre le chemin du marché : « Msika uli kuti ? » Où est-il ?",
            'Straight ahead', ['Straight ahead', 'On the left', 'On the right', 'Behind you'], ['Tout droit', 'À gauche', 'À droite', 'Derrière toi'],
            talk=talk('elder', 'Msika uli kuti?', False)),
          m(None, 'Agogo nods: "Mukudziwa kufunsa!" What does he say?', "Agogo hoche la tête : « Mukudziwa kufunsa ! » Que dit-il ?", 'You know how to ask!',
            ['You know how to ask!', 'You are lost!', 'Go home!', 'Bring the sweet potato!'],
            ['Tu sais poser des questions !', 'Tu es perdu !', 'Rentre !', 'Apporte la patate douce !'],
            ex='"Mukudziwa" = you know, "kufunsa" = to ask.', exf="« Mukudziwa » = vous savez, « kufunsa » = demander.",
            talk=talk('elder', 'Mukudziwa kufunsa!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('ny-k2b-1', 'Ndani? Chiyani? Who and what', 'Ndani ? Chiyani ? Qui et quoi', B1),
      ('ny-k2b-2', 'Kuti? Where, near and far', 'Kuti ? Où, près et loin', B2),
      ('ny-k2b-3', "Zingati? Counting sweet potatoes at Agogo's", "Zingati ? Compter les patates douces chez Agogo", B3),
      ('ny-k2b-4', 'Liti? Chifukwa chiyani? When and why', 'Liti ? Chifukwa chiyani ? Quand et pourquoi', B4),
      ('ny-k2b-5', 'Revision: the questions chest', 'Révision : le coffre des questions', B5),
      ('ny-k2b-6', 'Mafunso pabwalo: questions at the bwalo', 'Mafunso pabwalo : des questions au bwalo', B6),
      ('ny-k2b-7', 'The questions test', "L'épreuve des questions", B7)]

# ══ Section 3: miyambi, proverbs (Igbo: what proverbs are / together / ask the way / living together) ══
A = 'ny-k2c1-'
C1 = topic(A, [
    ('Mwambi', 'A proverb, saying', 'Un proverbe', '"Mwambi" = a proverb; "miyambi" = proverbs.', "« Mwambi » = un proverbe ; « miyambi » = des proverbes."),
    ('Miyambi', 'Proverbs', 'Des proverbes', None, None),
    ('Nzeru', 'Wisdom', 'Sagesse', None, None),
    ('Makolo', 'The ancestors, the forefathers', 'Les ancêtres', None, None),
    ('Mverani', 'Listen (polite)', 'Écoutez', None, None),
    ('Akuluakulu', 'The elders', 'Les anciens', None, None),
], [
    (1, m(None, 'Agogo says "Mverani mwambi uwu." What is he going to do?', 'Agogo dit « Mverani mwambi uwu. » Que va-t-il faire ?', 'Tell a proverb',
          ['Tell a proverb', 'Go to sleep', 'Cook', 'Leave'], ['Dire un proverbe', 'Aller dormir', 'Cuisiner', 'Partir'],
          talk=talk('elder', 'Mverani mwambi uwu, mwana wanga.', False))),
    (5, m(None, 'Agogo: "Miyambi imachokera kwa makolo." What does he mean?', 'Agogo : « Miyambi imachokera kwa makolo. » Que veut-il dire ?', 'Proverbs come from the ancestors',
          ['Proverbs come from the ancestors', 'Proverbs are for children only', 'Proverbs are songs', 'Proverbs are new'],
          ['Les proverbes viennent des ancêtres', 'Les proverbes sont pour les enfants', 'Les proverbes sont des chansons', 'Les proverbes sont nouveaux'])),
    (9, m(None, 'Who usually speaks in proverbs at the bwalo?', 'Qui parle souvent en proverbes au bwalo ?', 'The elders',
          ['The elders', 'The babies', 'Nobody', 'Only strangers'], ['Les anciens', 'Les bébés', 'Personne', 'Seulement les étrangers'],
          ex='At the bwalo the akuluakulu (elders) use miyambi to give advice without pointing at anyone: listen for the meaning.',
          exf="Au bwalo, les akuluakulu (anciens) utilisent les miyambi pour conseiller sans viser personne : écoute le sens.")),
    (13, act(None, 'Khalani pansi, mverani mwambi.', 'sit', 'elder', ['stand', 'come', 'water'], '"Khalani pansi, mverani" = sit and listen.', "« Khalani pansi, mverani » = asseyez-vous et écoutez.")),
    (17, m(None, 'Which word means "wisdom"?', 'Quel mot veut dire « sagesse » ?', 'Nzeru', ['Nzeru', 'Madzi', "Ng'oma", 'Bwalo'])),
])

A = 'ny-k2c2-'
C2 = topic(A, [
    ('Mutu', 'Head', 'Tête', None, None),
    ('Umodzi', 'One (head, person)', 'Un seul', None, None),
    ('Denga', 'Roof', 'Toit', None, None),
    ('Mutu umodzi susenza denga', 'One head cannot carry a roof', 'Une seule tête ne peut pas porter un toit', None, None),
    ('Pamodzi', 'Together', 'Ensemble', None, None),
    ('Mphamvu', 'Strength', 'Force', None, None),
], [
    (1, m(None, 'Agogo: "Mutu umodzi susenza denga." What does it say?', 'Agogo : « Mutu umodzi susenza denga. » Que dit-il ?', 'One head cannot carry a roof',
          ['One head cannot carry a roof', 'Wash your head', 'Roofs are heavy', 'Wear a hat'],
          ['Une seule tête ne peut pas porter un toit', 'Lave-toi la tête', 'Les toits sont lourds', 'Mets un chapeau'],
          talk=talk('elder', 'Mutu umodzi susenza denga.', False))),
    (5, m(None, 'What does the proverb teach?', 'Que nous apprend ce proverbe ?', 'Together we are strong',
          ['Together we are strong', 'Stay alone', 'Heads are strong', 'Never help others'],
          ['Ensemble nous sommes forts', 'Reste seul', 'Les têtes sont fortes', "N'aide jamais les autres"],
          ex='A grass roof is lifted onto a house by many people: one person alone cannot do everything. "Pamodzi" = together.',
          exf="Un toit de paille se pose sur la maison à plusieurs : seul, on ne peut pas tout faire. « Pamodzi » = ensemble.")),
    (9, m(None, "The whole village helps to fix Agogo's roof. Which proverb fits?", "Tout le village aide à réparer le toit d'Agogo. Quel proverbe convient ?", 'Mutu umodzi susenza denga',
          ['Mutu umodzi susenza denga', 'Mvula ikubwera', 'Ndili ndi njala', 'Palibe vuto'])),
    (13, act(None, 'Bwerani, tigwire ntchito pamodzi.', 'come', 'woman', ['sit', 'stand', 'basket'], '"Tigwire ntchito pamodzi" = let us work together.', "« Tigwire ntchito pamodzi » = travaillons ensemble.")),
    (17, m(None, 'Which word means "together"?', 'Quel mot veut dire « ensemble » ?', 'Pamodzi', ['Pamodzi', 'Mutu', 'Denga', 'Kutali'])),
])

A = 'ny-k2c3-'
C3 = topic(A, [
    ('Njira', 'Road, way', 'Route, chemin', None, None),
    ('Kufunsa', 'To ask', 'Demander', None, None),
    ('Wofunsa', 'One who asks', 'Celui qui demande', None, None),
    ('Sasochera', 'Does not get lost', 'Ne se perd pas', None, None),
    ('Munthu', 'Person', 'Personne', None, None),
    ('Wofunsa sasochera', 'Whoever asks does not get lost', 'Qui demande ne se perd pas', None, None),
], [
    (1, m(None, 'Agogo: "Wofunsa sasochera." What does it say?', 'Agogo : « Wofunsa sasochera. » Que dit-il ?', 'Whoever asks does not get lost',
          ['Whoever asks does not get lost', 'Roads are long', 'Never ask anything', 'Stay at home'],
          ['Qui demande ne se perd pas', 'Les routes sont longues', 'Ne demande jamais rien', 'Reste à la maison'],
          talk=talk('elder', 'Wofunsa sasochera.', False))),
    (5, m(None, 'What does the proverb teach?', 'Que nous apprend ce proverbe ?', 'Asking questions is wise',
          ['Asking questions is wise', 'Questions are rude', 'Walk fast', 'Only elders can ask'],
          ['Poser des questions est sage', 'Les questions sont impolies', 'Marche vite', 'Seuls les anciens peuvent demander'])),
    (9, road(None, 'Mwafunsa njira? Zabwino! Pitani molunjika.', 'straight', '"Mwafunsa njira" = you asked the way: good! Go straight.', "« Mwafunsa njira » = vous avez demandé le chemin : bien ! Allez tout droit.")),
    (13, m(None, "You don't understand the teacher. Which proverb tells you to ask?", 'Tu ne comprends pas le maître. Quel proverbe te dit de demander ?', 'Wofunsa sasochera',
           ['Wofunsa sasochera', 'Mutu umodzi susenza denga', 'Mvula ikubwera', 'Palibe vuto'])),
    (17, m(None, 'Which word means "road, way"?', 'Quel mot veut dire « route, chemin » ?', 'Njira', ['Njira', 'Mutu', 'Denga', 'Bwalo'])),
])

A = 'ny-k2c4-'
C4 = topic(A, [
    ('Mtolo', 'Bundle (of firewood)', 'Fagot (de bois)', None, None),
    ("Pang'ono pang'ono ndi mtolo", 'Little by little makes a bundle', 'Petit à petit on fait un fagot', None, None),
    ('Kuyenda', 'To travel, to walk', 'Voyager, marcher', None, None),
    ('Kuona', 'To see', 'Voir', None, None),
    ('Kuyenda ndi kuona', 'To travel is to see', "Voyager, c'est voir", None, None),
    ('Pirira', 'Be patient', 'Sois patient', None, None),
], [
    (1, m(None, "Agogo: \"Pang'ono pang'ono ndi mtolo.\" What does it mean?", "Agogo : « Pang'ono pang'ono ndi mtolo. » Que veut-il dire ?", 'Small steps add up to a lot',
          ['Small steps add up to a lot', 'Carry less wood', 'Walk slowly home', 'Never collect wood'],
          ['Les petits pas finissent par faire beaucoup', 'Porte moins de bois', 'Rentre lentement', 'Ne ramasse jamais de bois'],
          talk=talk('elder', "Pang'ono pang'ono ndi mtolo.", False),
          ex='One stick at a time, you end up with a whole bundle of firewood: be patient (pirira).',
          exf="Un bâton à la fois, on finit par avoir un fagot entier : sois patient (pirira).")),
    (5, m(None, 'Agogo: "Kuyenda ndi kuona." What does it say?', 'Agogo : « Kuyenda ndi kuona. » Que dit-il ?', 'Travelling teaches you',
          ['Travelling teaches you', 'Never leave home', 'Your eyes are tired', 'Walk at night'],
          ['Le voyage instruit', 'Ne quitte jamais la maison', 'Tes yeux sont fatigués', 'Marche la nuit'],
          ex='Whoever travels sees new things and learns.', exf="Celui qui voyage voit des choses nouvelles et apprend.")),
    (9, act(None, 'Mvula ikubwera! Nyamula dengu.', 'basket', 'woman', ['sit', 'come', 'water'], 'The rain is coming: help Chikondi with her basket.', "La pluie arrive : aide Chikondi avec son panier.")),
    (13, m(None, 'Kondwani saves one coin a day and at last buys a football. Which proverb fits?', 'Kondwani met une pièce de côté chaque jour et achète enfin un ballon. Quel proverbe convient ?',
           "Pang'ono pang'ono ndi mtolo",
           ["Pang'ono pang'ono ndi mtolo", 'Wofunsa sasochera', 'Mutu umodzi susenza denga', 'Mvula ikubwera'])),
    (17, m(None, 'Which word means "bundle"?', 'Quel mot veut dire « fagot » ?', 'Mtolo', ['Mtolo', 'Mutu', 'Njira', 'Nzeru'])),
])

C5 = revision('ny-k2c5-', [C1, C2, C3, C4])

C6 = day('ny-k2c6-', [
    (1, m(None, "Night at Agogo's. He says \"Mverani miyambi.\" What will he do?", "La nuit chez Agogo. Il dit « Mverani miyambi. » Que va-t-il faire ?", 'Tell proverbs',
          ['Tell proverbs', 'Sleep', 'Cook', 'Leave'], ['Dire des proverbes', 'Dormir', 'Cuisiner', 'Partir'],
          talk=talk('elder', 'Mverani miyambi, mwana wanga.', False))),
    (4, act(None, 'Khalani pansi, mverani.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit and listen.', "Asseyez-vous et écoutez.")),
    (7, m(None, 'Three friends build a stall together. Which proverb fits?', 'Trois amis construisent un étal ensemble. Quel proverbe convient ?', 'Mutu umodzi susenza denga',
          ['Mutu umodzi susenza denga', 'Wofunsa sasochera', 'Kuyenda ndi kuona', 'Mvula ikubwera'])),
    (10, act(None, 'Bweretsani madzi.', 'water', 'elder', ['basket', 'sit', 'come'], 'Talking makes the elder thirsty.', "Parler donne soif à l'ancien.")),
    (13, m(None, 'You are new in Lilongwe and ask people the way. Which proverb fits?', 'Tu es nouveau à Lilongwe et tu demandes le chemin. Quel proverbe convient ?', 'Wofunsa sasochera',
           ['Wofunsa sasochera', 'Mutu umodzi susenza denga', "Pang'ono pang'ono ndi mtolo", 'Palibe vuto'])),
    (16, m(None, 'Chikondi learns a few new words every day, and now she reads whole books. Which proverb fits?', 'Chikondi apprend quelques mots chaque jour, et maintenant elle lit des livres entiers. Quel proverbe convient ?',
           "Pang'ono pang'ono ndi mtolo",
           ["Pang'ono pang'ono ndi mtolo", 'Wofunsa sasochera', 'Ndili ndi njala', 'Mukupita kuti'])),
], [C1, C2, C3, C4])

C7 = boss('ny-k2c7-',
          m(None, 'The proverbs test. Agogo: "Mutu umodzi..." Finish it.', "L'épreuve des proverbes. Agogo : « Mutu umodzi... » Termine-le.", 'Mutu umodzi susenza denga',
            ['Mutu umodzi susenza denga', 'Mutu umodzi sasochera', 'Mutu umodzi ndi mtolo', 'Mutu umodzi ndi kuona'], talk=talk('elder', 'Mutu umodzi...', False)),
          m(None, 'Agogo: "Muli ndi nzeru!" What does he say?', "Agogo : « Muli ndi nzeru ! » Que dit-il ?", 'You have wisdom!',
            ['You have wisdom!', 'You are late!', 'You are a roof!', 'You forgot!'], ['Tu as de la sagesse !', 'Tu es en retard !', 'Tu es un toit !', 'Tu as oublié !'],
            ex='"Muli ndi" = you have, "nzeru" = wisdom.', exf="« Muli ndi » = vous avez, « nzeru » = sagesse.", talk=talk('elder', 'Muli ndi nzeru, mwana wanga!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('ny-k2c-1', 'Miyambi: what proverbs are', 'Miyambi : ce que sont les proverbes', C1),
      ('ny-k2c-2', 'Mutu umodzi: together we are strong', 'Mutu umodzi : ensemble nous sommes forts', C2),
      ('ny-k2c-3', 'Wofunsa sasochera: ask the way', 'Wofunsa sasochera : demande le chemin', C3),
      ('ny-k2c-4', "Pang'ono pang'ono: patience, and travel", "Pang'ono pang'ono : la patience, et le voyage", C4),
      ('ny-k2c-5', 'Revision: the proverbs chest', 'Révision : le coffre des proverbes', C5),
      ('ny-k2c-6', 'Miyambi usiku: proverbs at night', 'Miyambi usiku : des proverbes la nuit', C6),
      ('ny-k2c-7', 'The proverbs test', "L'épreuve des proverbes", C7)]

if __name__ == '__main__':
    lk.write(START, END, 2, {1: S1, 2: S2, 3: S3})
