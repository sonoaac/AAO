"""Shona stage 2, Padare paSekuru (Sekuru Shumba's dare): 3 sections x 7 lessons (12/14, notes/shona-plan.md).
Mirrors IGBO stage 2 ("At the Obi") lesson for lesson:
  1 At the elder's dare: Mauya / Gara pasi, water first for the guest, please + thank you, Ndine urombo vs Pepi,
    Huya! Enda! Farai's ngoma + the dance, an evening at the dare, Sekuru's test
  2 Questions and answers: ani / chii, kupi + the crossroads, mangani + counting madhumbe (taro), rini / nei
  3 Tsumo (proverbs): what tsumo are, Chara chimwe hachitswanyi inda, Mubvunzi haarasiki, Kugara hunzwana +
    Rina manyanga hariputirwe (art/SHONA_RESEARCH.md; a native speaker must confirm the wording).
Re-run AFTER shona_stage1.py:  python art/lessons/shona_stage2.py   (every line needs native review)"""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('lk', Path(__file__).resolve().parent / 'shona_kit.py')
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
m, ty, talk, road, act = lk.m, lk.ty, lk.talk, lk.road, lk.act
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
START, END = '  // >>> stage-2 (art/lessons/shona_stage2.py)', '  // <<< stage-2'


def count(i, line, n, npc, ex, exf):
    """`npc` asks for n taro roots (madhumbe) at the dare; the learner hands them over one by one, then gives."""
    lo = max(1, min(n - 1, 7))
    opts = [str(k) for k in range(lo, lo + 4)]
    who = lk.WHO[npc]
    return m(i, f'{who} asks: "{line}" Give the right number.', f'{who} demande : « {line} » Donne le bon nombre.',
             str(n), opts, opts, str(n), ex, exf, act={'scene': 'obi', 'line': line, 'npc': npc, 'count': 'yam'})


# ══ Section 1: at the elder's dare (Igbo: Nnọọ n'Obi / Biko na Daalụ / Ndo / Obinna's dance / revision / day / council) ══
A = 'sn-k2a1-'
A1 = topic(A, [
    ('Dare', 'Meeting place of the elders', 'Lieu de réunion des anciens', '"Dare" = where the elders sit and talk, by the hut or under a tree.',
     "« Dare » = là où les anciens s'assoient et parlent, près de la case ou sous un arbre."),
    ('Mukuru', 'Elder, older person', 'Ancien, aîné', None, None),
    ('Mauya', 'Welcome', 'Bienvenue', None, None),
    ('Gara pasi', 'Sit down', 'Assieds-toi', '"Gara" = sit, stay, live; "pasi" = down.', "« Gara » = s'asseoir, rester, habiter ; « pasi » = en bas."),
    ('Muenzi', 'Guest, visitor', 'Invité, visiteur', None, None),
    ('Pinda', 'Come in', 'Entre', None, None),
], [
    (1, m(None, "You reach Sekuru Shumba's home. He greets you at the dare. What does he say?", "Tu arrives chez Sekuru Shumba. Il t'accueille au dare. Que dit-il ?",
          'Welcome', ['Welcome', 'Goodbye', 'Sorry', 'Go away'], ['Bienvenue', 'Au revoir', 'Pardon', 'Va-t-en'],
          talk=talk('elder', 'Mauya, mwana wangu!', True, 'Tatenda, Sekuru!'))),
    (4, act(None, 'Mauya. Gara pasi.', 'sit', 'elder', ['stand', 'come', 'water'], 'The elder welcomes you and asks you to sit.',
            "L'ancien t'accueille et te demande de t'asseoir.")),
    (8, m(None, 'A guest sits down in a Shona home. What comes first?', "Un invité s'assoit dans une maison shona. Que vient-il en premier ?", 'Water to drink',
          ['Water to drink', 'A bill to pay', 'A song', 'A test'], ["De l'eau à boire", 'Une note à payer', 'Une chanson', 'Un examen'],
          ex='The host offers water and a seat first, then the greetings, then asks why you have come.',
          exf="L'hôte offre d'abord de l'eau et un siège, puis les salutations, puis demande pourquoi tu viens.")),
    (11, act(None, 'Huya nemvura yemuenzi.', 'water', 'woman', ['sit', 'come', 'basket'], '"Yemuenzi" = for the guest.', "« Yemuenzi » = pour l'invité.")),
    (14, m(None, 'Sekuru says "Pinda!" at the door. What does he mean?', 'Sekuru dit « Pinda ! » à la porte. Que veut-il dire ?', 'Come in',
           ['Come in', 'Go away', 'Sit down', 'Wait'], ['Entre', 'Va-t-en', 'Assieds-toi', 'Attends'], talk=talk('elder', 'Pinda!', True))),
    (17, act(None, 'Huya pano, muenzi.', 'come', 'woman', ['sit', 'stand', 'basket'], 'Rufaro calls the guest over: you!', "Rufaro appelle l'invité : toi !")),
])

A = 'sn-k2a2-'
A2 = topic(A, [
    ('Ndinokumbira', 'Please, I ask you', "Je vous en prie", '"Ndinokumbira" = I ask: a very polite please.', "« Ndinokumbira » = je demande : un s'il te plaît très poli."),
    ('Maita basa', 'Thank you (for your help)', 'Merci (pour ton aide)', '"Maita basa" = you have done work: thank you for what you did.',
     "« Maita basa » = vous avez fait du travail : merci pour ce que tu as fait."),
    ('Hazvina basa', "No problem, you're welcome", 'Pas de problème, de rien', None, None),
    ('Dhumbe', 'Taro root', 'Taro (racine)', '"Dhumbe" (plural madhumbe) = taro, a root eaten boiled.', "« Dhumbe » (pluriel madhumbe) = le taro, une racine qu'on mange bouillie."),
    ('Ndiunzire', 'Bring me', 'Apporte-moi', None, None),
    ('Tora', 'Take', 'Prends', None, None),
], [
    (1, act(None, 'Ndapota, ndipe mvura, mwana wangu.', 'water', 'elder', ['sit', 'come', 'basket'], '"Ndipe mvura" = give me water: the elder asks politely.',
            "« Ndipe mvura » = donne-moi de l'eau : l'ancien demande poliment.")),
    (5, m(None, 'Sekuru says "Maita basa!" What do you answer?', 'Sekuru dit « Maita basa ! » Que réponds-tu ?', 'Hazvina basa',
          ['Hazvina basa', 'Mauya', 'Gara pasi', 'Ndine urombo'], talk=talk('elder', 'Maita basa!', True, 'Hazvina basa, Sekuru!'))),
    (9, act(None, 'Ndapota, ndiunzire dhumbe.', 'giveyam', 'woman', ['water', 'sit', 'come'], '"Ndiunzire dhumbe" = bring me the taro.', "« Ndiunzire dhumbe » = apporte-moi le taro.")),
    (13, m(None, 'Tinashe hands you a taro root: "Tora!" What does he mean?', 'Tinashe te tend un taro : « Tora ! » Que veut-il dire ?', 'Take it',
           ['Take it', 'Throw it', 'Cook it', 'Sell it'], ['Prends-le', 'Lance-le', 'Cuis-le', 'Vends-le'], talk=talk('ugo', 'Tora!', False, 'Tatenda!'))),
    (17, act(None, 'Ndinokumbira, tora tswanda yangu.', 'basket', 'woman', ['sit', 'water', 'yam'], 'Help her: take her basket.', "Aide-la : prends son panier.")),
])

A = 'sn-k2a3-'
A3 = topic(A, [
    ('Ndine urombo', 'Sorry', 'Pardon, désolé', None, None),
    ('Ndakanganisa', 'I made a mistake', 'Je me suis trompé', '"Nda-kanganisa" = I spoiled it, I got it wrong.', "« Nda-kanganisa » = j'ai gâché, je me suis trompé."),
    ('Yadonha', 'It fell', 'Ça est tombé', None, None),
    ('Ndarwadziwa', 'I am hurt', "J'ai mal", None, None),
    ('Usanetseke', 'Do not worry', "Ne t'inquiète pas", '"Usanetseke" = do not trouble yourself, never mind.', "« Usanetseke » = ne te tracasse pas, ce n'est rien."),
    ('Pepi chaizvo', 'So sorry', 'Vraiment désolé', None, None),
], [
    (2, act(None, 'Tswanda yadonha! Ndapota, nhonga tswanda.', 'basket', 'woman', ['sit', 'come', 'water'], '"Yadonha" = it fell; "nhonga" = pick up.',
            "« Yadonha » = c'est tombé ; « nhonga » = ramasse.")),
    (5, m(None, "You knock over Sekuru's cup. What do you say?", 'Tu renverses la tasse de Sekuru. Que dis-tu ?', 'Ndine urombo, Sekuru',
          ['Ndine urombo, Sekuru', 'Pepi chaizvo, Sekuru', 'Mauya, Sekuru', 'Pinda, Sekuru'],
          ex='Your own mistake: "Ndine urombo" = I am sorry. "Pepi" is for someone else\'s pain.',
          exf="Ta propre erreur : « Ndine urombo » = je suis désolé. « Pepi » est pour la peine d'un autre.")),
    (9, m(None, 'Sekuru answers "Usanetseke, hazvina basa." What does he mean?', 'Sekuru répond « Usanetseke, hazvina basa. » Que veut-il dire ?', 'Never mind, no problem',
          ['Never mind, no problem', 'Go home now', 'Pay for the cup', 'Say it again'], ["Ce n'est rien, pas de problème", 'Rentre maintenant', 'Paie la tasse', 'Répète'],
          talk=talk('elder', 'Usanetseke, hazvina basa.', False))),
    (13, m(None, 'You gave the wrong answer. What do you say?', 'Tu as donné la mauvaise réponse. Que dis-tu ?', 'Ndakanganisa',
           ['Ndakanganisa', 'Yadonha', 'Pinda', 'Tora'])),
    (17, m(None, 'Rufaro cut her finger in the kitchen. What do you say?', "Rufaro s'est coupé le doigt à la cuisine. Que dis-tu ?", 'Pepi chaizvo',
           ['Pepi chaizvo', 'Ndakanganisa', 'Hazvina basa', 'Pinda'], talk=talk('woman', 'Ndarwadziwa!', False, 'Pepi chaizvo!'))),
])

A = 'sn-k2a4-'
A4 = topic(A, [
    ('Ngoma', 'Drum', 'Tambour', None, None),
    ('Tamba', 'Dance, play', 'Danse, joue', '"Tamba" = dance! "Ngatitambe" = let us dance.', "« Tamba » = danse ! « Ngatitambe » = dansons."),
    ('Mbira', 'Mbira, thumb piano', 'Mbira, piano à pouces', '"Mbira" = metal keys on a wooden board, played with the thumbs.',
     "« Mbira » = des lames de métal sur une planche, jouées avec les pouces."),
    ('Mimhanzi', 'Music', 'Musique', None, None),
    ('Simuka', 'Stand up', 'Lève-toi', None, None),
    ('Huya', 'Come', 'Viens', None, None),
    ('Enda', 'Go', 'Va', None, None),
], [
    (1, m(None, 'Farai beats the ngoma and calls "Ngatitambe!" What does he want?', 'Farai frappe le ngoma et crie « Ngatitambe ! » Que veut-il ?', 'To dance together',
          ['To dance together', 'To eat together', 'To go to sleep', 'To be quiet'], ['Danser ensemble', 'Manger ensemble', 'Aller dormir', 'Se taire'],
          ex='"Ngatitambe" = let us dance. The Mbende Jerusarema dance and mbira music are on the UNESCO heritage lists.',
          exf="« Ngatitambe » = dansons. La danse Mbende Jerusarema et la musique mbira sont au patrimoine de l'UNESCO.")),
    (4, act(None, 'Simuka!', 'stand', 'obinna', ['sit', 'left', 'water'], '"Simuka" = stand up.', "« Simuka » = lève-toi.", seated=True)),
    (7, act(None, 'Huya pano!', 'come', 'obinna', ['sit', 'right', 'basket'], '"Huya pano" = come here.', "« Huya pano » = viens ici.")),
    (10, act(None, 'Enda kurudyi!', 'right', 'obinna', ['left', 'sit', 'water'], '"Kurudyi" = to the right.', "« Kurudyi » = à droite.")),
    (13, act(None, 'Enda kuruboshwe!', 'left', 'obinna', ['right', 'sit', 'basket'], '"Kuruboshwe" = to the left.', "« Kuruboshwe » = à gauche.")),
    (16, act(None, 'Tamba Jerusarema!', 'dance', 'obinna', ['sit', 'left', 'right'], '"Tamba Jerusarema!" = dance the Jerusarema!', "« Tamba Jerusarema ! » = danse le Jerusarema !")),
    (19, act(None, 'Zvakanaka! Zvino gara pasi.', 'sit', 'obinna', ['stand', 'dance', 'water'], '"Zvino" = now.', "« Zvino » = maintenant.")),
])

A5 = revision('sn-k2a5-', [A1, A2, A3, A4])

A6 = day('sn-k2a6-', [
    (1, m(None, "Evening at Sekuru's dare. He greets you. What do you answer?", "Le soir au dare de Sekuru. Il te salue. Que réponds-tu ?", 'Manheru, Sekuru',
          ['Manheru, Sekuru', 'Manheru, shamwari', 'Murare zvakanaka', 'Tora'], talk=talk('elder', 'Manheru, mwana wangu!', True, 'Mauya!'))),
    (5, act(None, 'Gara pasi.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit when you are told.', "Assieds-toi quand on te le dit.")),
    (8, act(None, 'Huya nemvura yevaenzi.', 'water', 'woman', ['basket', 'sit', 'come'], '"Vaenzi" = guests (many).', "« Vaenzi » = les invités.")),
    (11, act(None, 'Ndapota, ndiunzire dhumbe.', 'giveyam', 'elder', ['water', 'sit', 'come'], 'The elder asks for the taro.', "L'ancien demande le taro.")),
    (14, act(None, 'Simuka! Tamba!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Farai plays: dance!', "Farai joue : danse !")),
    (17, m(None, "You step on Tinashe's foot while dancing. What do you say?", 'Tu marches sur le pied de Tinashe en dansant. Que dis-tu ?', 'Ndine urombo',
           ['Ndine urombo', 'Mauya', 'Pinda', 'Tamba'])),
], [A1, A2, A3, A4])

A7 = boss('sn-k2a7-',
          m(None, "Sekuru's test. You arrive while Sekuru and two old men sit at the dare. What do you do?", "L'épreuve de Sekuru. Tu arrives quand Sekuru et deux vieillards sont assis au dare. Que fais-tu ?",
            'Greet them all: Mhoroi mese', ['Greet them all: Mhoroi mese', 'Greet only the youngest', 'Say nothing and sit', 'Shout Wakadii from the path'],
            ['Les saluer tous : Mhoroi mese', 'Saluer seulement le plus jeune', "Ne rien dire et s'asseoir", 'Crier Wakadii du chemin'],
            ex='Walk up, lower yourself, clap softly and greet them all: "Mhoroi mese" (mese = all of you).',
            exf="Approche, fais-toi petit, tape doucement des mains et salue-les tous : « Mhoroi mese » (mese = vous tous).",
            talk=talk('elder', 'Mauya, mwana wangu!', True, 'Tatenda!')),
          m(None, 'Sekuru Shumba: "Uri mwana akanaka!" What are you?', "Sekuru Shumba : « Uri mwana akanaka ! » Que es-tu ?", 'A good child',
            ['A good child', 'A hungry child', 'A late child', 'A lost child'], ['Un bon enfant', 'Un enfant affamé', 'Un enfant en retard', 'Un enfant perdu'],
            ex='"Mwana akanaka" = a good child: your title for this stage!', exf="« Mwana akanaka » = un bon enfant : ton titre !",
            talk=talk('elder', 'Zvakanaka! Uri mwana akanaka!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('sn-k2a-1', "Mauya! Arriving at Sekuru's dare", 'Mauya ! Arriver au dare de Sekuru', A1),
      ('sn-k2a-2', 'Ndapota na Tatenda: please and thank you', "Ndapota na Tatenda : s'il te plaît et merci", A2),
      ('sn-k2a-3', 'Ndine urombo! Saying sorry', 'Ndine urombo ! Demander pardon', A3),
      ('sn-k2a-4', "Huya! Enda! Farai's ngoma and the dance", 'Huya ! Enda ! Le ngoma de Farai et la danse', A4),
      ('sn-k2a-5', 'Revision: the dare chest', 'Révision : le coffre du dare', A5),
      ('sn-k2a-6', "Manheru padare: an evening at Sekuru's", 'Manheru padare : une soirée chez Sekuru', A6),
      ('sn-k2a-7', "Sekuru Shumba's test", "L'épreuve de Sekuru Shumba", A7)]

# ══ Section 2: questions and answers (Igbo: onye / gịnị, ebee + road, olee mgbe / ole + yams, maka gịnị) ══
A = 'sn-k2b1-'
B1 = topic(A, [
    ('Ani?', 'Who?', 'Qui ?', None, None),
    ('Chii?', 'What?', 'Quoi ?', None, None),
    ('Ichi chii?', 'What is this?', "Qu'est-ce que c'est ?", '"Ichi" = this (thing).', "« Ichi » = ceci."),
    ('Ndiani?', 'Who is it?', "Qui est-ce ?", None, None),
    ('Ichi', 'This', 'Ceci', None, None),
    ('Ichokwadi', 'It is true, that is right', "C'est vrai", '"Chokwadi" = truth.', "« Chokwadi » = la vérité."),
], [
    (1, m(None, 'Someone knocks. Rufaro asks "Ndiani?" What does she want to know?', 'On frappe. Rufaro demande « Ndiani ? » Que veut-elle savoir ?', 'Who it is',
          ['Who it is', 'What time it is', 'Where it is', 'How much it is'], ["Qui c'est", 'Quelle heure il est', "Où c'est", 'Combien ça coûte'],
          talk=talk('woman', 'Ndiani?', False, 'Ndini!'))),
    (5, m(None, 'Tinashe holds up a strange fruit: "Ichi chii?" What does he ask?', 'Tinashe montre un fruit étrange : « Ichi chii ? » Que demande-t-il ?', 'What is this?',
          ['What is this?', 'Who is this?', 'Where is it?', 'Why?'], ["Qu'est-ce que c'est ?", 'Qui est-ce ?', 'Où est-ce ?', 'Pourquoi ?'],
          talk=talk('ugo', 'Ichi chii?', False))),
    (9, m(None, 'Rufaro: "Uyu ndi Sekuru Shumba?" You agree. What do you say?', "Rufaro : « Uyu ndi Sekuru Shumba ? » Tu es d'accord. Que dis-tu ?", 'Hongu, ichokwadi',
          ['Hongu, ichokwadi', 'Kwete', 'Ndine urombo', 'Tora'], ex='"Uyu" = this (person); "ichokwadi" = it is true.', exf="« Uyu » = celui-ci ; « ichokwadi » = c'est vrai.")),
    (13, act(None, 'Ndapota, ndipe kapu iyi.', 'water', 'elder', ['basket', 'sit', 'come'], '"Kapu iyi" = this cup.', "« Kapu iyi » = cette tasse.")),
    (17, m(None, 'Which word asks "who?"', 'Quel mot demande « qui ? »', 'Ani', ['Ani', 'Chii', 'Kupi', 'Mangani'])),
])

A = 'sn-k2b2-'
B2 = topic(A, [
    ('Kupi?', 'Where?', 'Où ?', None, None),
    ('Chiri kupi?', 'Where is it?', 'Où est-ce ?', None, None),
    ('Uri kuenda kupi?', 'Where are you going?', 'Où vas-tu ?', '"Uri kuenda" = you are going.', "« Uri kuenda » = tu es en train d'aller."),
    ('Ndiri kuenda kumba', 'I am going home', 'Je rentre à la maison', None, None),
    ('Pedyo', 'Near, close by', 'Tout près', None, None),
    ('Kure', 'Far', 'Loin', None, None),
], [
    (1, m(None, 'Tinashe meets you on the path: "Uri kuenda kupi?" What does he ask?', 'Tinashe te croise sur le chemin : « Uri kuenda kupi ? » Que demande-t-il ?', 'Where are you going?',
          ['Where are you going?', 'Where is the market?', 'Who are you?', 'How are you?'], ['Où vas-tu ?', 'Où est le marché ?', 'Qui es-tu ?', 'Comment vas-tu ?'],
          talk=talk('ugo', 'Uri kuenda kupi?', False, 'Ndiri kuenda kumba!'))),
    (4, road(None, 'Chikoro chiri kurudyi. Enda ikoko!', 'right', '"Chikoro chiri kurudyi" = the school is on the right. "Ikoko" = there.',
             "« Chikoro chiri kurudyi » = l'école est à droite. « Ikoko » = là-bas.")),
    (7, road(None, 'Musika? Enda wakananga!', 'straight', 'The market: go straight on.', "Le marché : va tout droit.")),
    (10, road(None, 'Kumba kwako kuri kuruboshwe.', 'left', '"Kumba kwako" = your home: on the left.', "« Kumba kwako » = ta maison : à gauche.")),
    (13, m(None, 'Is the market near? Rufaro: "Kwete, uri kure." What does she mean?', 'Le marché est-il près ? Rufaro : « Kwete, uri kure. » Que veut-elle dire ?', 'No, it is far',
           ['No, it is far', 'Yes, it is near', 'It is closed', 'It is new'], ["Non, c'est loin", "Oui, c'est près", "C'est fermé", "C'est nouveau"])),
    (16, road(None, 'Warasika! Dzoka!', 'back', '"Warasika" = you are lost: go back.', "« Warasika » = tu es perdu : fais demi-tour.")),
])

A = 'sn-k2b3-'
B3 = topic(A, [
    ('Mangani?', 'How many?', 'Combien ?', '"Mangani" = how many (for things like madhumbe).', "« Mangani » = combien (pour des choses comme madhumbe)."),
    ('Rimwe', 'One', 'Un', '"Rimwe" = one (dhumbe rimwe). Counting aloud: potsi, piri, tatu...', "« Rimwe » = un (dhumbe rimwe). Pour compter : potsi, piri, tatu..."),
    ('Maviri', 'Two', 'Deux', None, None),
    ('Matatu', 'Three', 'Trois', None, None),
    ('Mana', 'Four', 'Quatre', None, None),
    ('Mashanu', 'Five', 'Cinq', None, None),
], [
    (2, count(None, 'Ndipe dhumbe rimwe.', 1, 'elder', '"Rimwe" = one: dhumbe rimwe = one taro. The number comes AFTER the thing and agrees with it.',
              "« Rimwe » = un : dhumbe rimwe = un taro. Le nombre vient APRÈS la chose et s'accorde avec elle.")),
    (5, count(None, 'Ndiunzire madhumbe maviri.', 2, 'woman', 'Madhumbe maviri = two taro roots.', "Madhumbe maviri = deux taros.")),
    (8, count(None, 'Madhumbe matatu, ndapota.', 3, 'ugo', 'Madhumbe matatu = three taro roots.', "Madhumbe matatu = trois taros.")),
    (11, m(None, 'Sekuru asks "Une madhumbe mangani?" What does he want to know?', 'Sekuru demande « Une madhumbe mangani ? » Que veut-il savoir ?', 'How many taro roots you have',
           ['How many taro roots you have', 'Where the taro is', 'Who cooked the taro', 'If the taro is good'],
           ['Combien de taros tu as', 'Où est le taro', 'Qui a cuit le taro', 'Si le taro est bon'],
           ex='"Une" = you have, "mangani" = how many.', exf="« Une » = tu as, « mangani » = combien.")),
    (14, count(None, 'Ndinoda madhumbe mana.', 4, 'elder', '"Ndinoda" = I want. Madhumbe mana = four taro roots.', "« Ndinoda » = je veux. Madhumbe mana = quatre taros.")),
    (18, count(None, 'Ndiunzire madhumbe mashanu.', 5, 'woman', 'Madhumbe mashanu = five taro roots.', "Madhumbe mashanu = cinq taros.")),
])

A = 'sn-k2b4-'
B4 = topic(A, [
    ('Rini?', 'When?', 'Quand ?', None, None),
    ('Nei?', 'Why?', 'Pourquoi ?', None, None),
    ('Nokuti', 'Because', 'Parce que', None, None),
    ('Mvura iri kuuya', 'Rain is coming', 'La pluie arrive', '"Mvura" = water AND rain.', "« Mvura » = l'eau ET la pluie."),
    ('Ndine nzara', 'I am hungry', "J'ai faim", '"Ndine nzara" = I have hunger: I am hungry.', "« Ndine nzara » = j'ai la faim : j'ai faim."),
    ('Zvino', 'Now', 'Maintenant', None, None),
], [
    (1, m(None, 'Rufaro: "Uchauya rini?" What does she ask?', 'Rufaro : « Uchauya rini ? » Que demande-t-elle ?', 'When will you come?',
          ['When will you come?', 'Why did you come?', 'Who came?', 'Where are you?'], ['Quand viendras-tu ?', 'Pourquoi es-tu venu ?', 'Qui est venu ?', 'Où es-tu ?'],
          talk=talk('woman', 'Uchauya rini?', False, 'Mangwana!'))),
    (5, m(None, 'Tinashe: "Uri kuchema nei?" What does he ask?', 'Tinashe : « Uri kuchema nei ? » Que demande-t-il ?', 'Why are you crying?',
          ['Why are you crying?', 'When are you crying?', 'Who is crying?', 'Are you eating?'], ['Pourquoi pleures-tu ?', 'Quand pleures-tu ?', 'Qui pleure ?', 'Tu manges ?'])),
    (9, m(None, '"Ndiri kuenda kumba nokuti ndine nzara." Why is he going home?', '« Ndiri kuenda kumba nokuti ndine nzara. » Pourquoi rentre-t-il ?', 'He is hungry',
          ['He is hungry', 'He is tired', 'It is raining', 'He is late'], ['Il a faim', 'Il est fatigué', 'Il pleut', 'Il est en retard'],
          ex='"Nokuti" = because; "ndine nzara" = I am hungry.', exf="« Nokuti » = parce que ; « ndine nzara » = j'ai faim.")),
    (13, act(None, 'Mvura iri kuuya! Tora tswanda.', 'basket', 'woman', ['sit', 'water', 'yam'], '"Mvura iri kuuya" = the rain is coming: take the basket in.', "« Mvura iri kuuya » = la pluie arrive : rentre le panier.")),
    (17, m(None, 'Which word means "because"?', 'Quel mot veut dire « parce que » ?', 'Nokuti', ['Nokuti', 'Kupi', 'Zvino', 'Ani'])),
])

B5 = revision('sn-k2b5-', [B1, B2, B3, B4])

B6 = day('sn-k2b6-', [
    (1, m(None, 'Tinashe: "Uri kuenda kupi?" You are going to the market. What do you say?', 'Tinashe : « Uri kuenda kupi ? » Tu vas au marché. Que dis-tu ?', 'Ndiri kuenda kumusika',
          ['Ndiri kuenda kumusika', 'Ndiri kuenda kumba', 'Ndiri kuenda kuchikoro', 'Ndiani'], talk=talk('ugo', 'Uri kuenda kupi?', False))),
    (4, road(None, 'Enda wakananga!', 'straight', 'Straight on to the market.', "Tout droit vers le marché.")),
    (7, count(None, 'Ndipe madhumbe maviri.', 2, 'woman', 'Two taro roots.', "Deux taros.")),
    (10, m(None, 'Sekuru holds up his walking stick: "Ichi chii?" What is he asking?', 'Sekuru lève sa canne : « Ichi chii ? » Que demande-t-il ?',
           'What is this?', ['What is this?', 'Who is this?', 'How many?', 'When?'], ["Qu'est-ce que c'est ?", 'Qui est-ce ?', 'Combien ?', 'Quand ?'])),
    (13, road(None, 'Enda kuruboshwe, dzokera kumba.', 'left', 'Left to go home ("dzokera" = go back to).', "À gauche pour rentrer (« dzokera » = retourner à).")),
    (16, count(None, 'Ndinoda madhumbe matatu.', 3, 'elder', 'Three taro roots for Sekuru.', "Trois taros pour Sekuru.")),
    (19, m(None, '"Wauya nei?" The best answer:', '« Wauya nei ? » La meilleure réponse :', 'Nokuti ndinoda kukuona',
           ['Nokuti ndinoda kukuona', 'Mangani', 'Ani', 'Ichi chii'], ex='"Wauya nei?" = why did you come? "Because I want to see you."',
           exf="« Wauya nei ? » = pourquoi es-tu venu ? « Parce que je veux te voir. »")),
], [B1, B2, B3, B4])

B7 = boss('sn-k2b7-',
          m(None, 'The questions test. Sekuru points at the market path: "Musika uri kupi?" Where is it?', "L'épreuve des questions. Sekuru montre le chemin du marché : « Musika uri kupi ? » Où est-il ?",
            'Straight ahead', ['Straight ahead', 'On the left', 'On the right', 'Behind you'], ['Tout droit', 'À gauche', 'À droite', 'Derrière toi'],
            talk=talk('elder', 'Musika uri kupi?', False)),
          m(None, 'Sekuru nods: "Unoziva kubvunza!" What does he say?', "Sekuru hoche la tête : « Unoziva kubvunza ! » Que dit-il ?", 'You know how to ask!',
            ['You know how to ask!', 'You are lost!', 'Go home!', 'Bring the taro!'],
            ['Tu sais poser des questions !', 'Tu es perdu !', 'Rentre !', 'Apporte le taro !'],
            ex='"Unoziva" = you know, "kubvunza" = to ask.', exf="« Unoziva » = tu sais, « kubvunza » = demander.",
            talk=talk('elder', 'Unoziva kubvunza!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('sn-k2b-1', 'Ani? Chii? Who and what', 'Ani ? Chii ? Qui et quoi', B1),
      ('sn-k2b-2', 'Kupi? Where, near and far', 'Kupi ? Où, près et loin', B2),
      ('sn-k2b-3', "Mangani? Counting taro at Sekuru's", 'Mangani ? Compter les taros chez Sekuru', B3),
      ('sn-k2b-4', 'Rini? Nei? When and why', 'Rini ? Nei ? Quand et pourquoi', B4),
      ('sn-k2b-5', 'Revision: the questions chest', 'Révision : le coffre des questions', B5),
      ('sn-k2b-6', 'Mibvunzo padare: questions at the dare', 'Mibvunzo padare : des questions au dare', B6),
      ('sn-k2b-7', 'The questions test', "L'épreuve des questions", B7)]

# ══ Section 3: tsumo, proverbs (Igbo: what proverbs are / together / ask the way / living together) ══
A = 'sn-k2c1-'
C1 = topic(A, [
    ('Tsumo', 'A proverb, saying', 'Un proverbe', '"Tsumo" = a proverb (one or many).', "« Tsumo » = un proverbe (un ou plusieurs)."),
    ('Huchenjeri', 'Wisdom', 'Sagesse', None, None),
    ('Ungwaru', 'Cleverness', 'Intelligence', None, None),
    ('Madzitateguru', 'The ancestors', 'Les ancêtres', '"Madzitateguru" = the forefathers, the ancestors.', "« Madzitateguru » = les aïeux, les ancêtres."),
    ('Teerera', 'Listen', 'Écoute', None, None),
    ('Vakuru', 'The elders', 'Les anciens', None, None),
], [
    (1, m(None, 'Sekuru says "Teerera tsumo iyi." What is he going to do?', 'Sekuru dit « Teerera tsumo iyi. » Que va-t-il faire ?', 'Tell a proverb',
          ['Tell a proverb', 'Go to sleep', 'Cook', 'Leave'], ['Dire un proverbe', 'Aller dormir', 'Cuisiner', 'Partir'],
          talk=talk('elder', 'Teerera tsumo iyi, mwana wangu.', False))),
    (5, m(None, 'Sekuru: "Tsumo dzinobva kumadzitateguru." What does he mean?', 'Sekuru : « Tsumo dzinobva kumadzitateguru. » Que veut-il dire ?', 'Proverbs come from the ancestors',
          ['Proverbs come from the ancestors', 'Proverbs are for children only', 'Proverbs are songs', 'Proverbs are new'],
          ['Les proverbes viennent des ancêtres', 'Les proverbes sont pour les enfants', 'Les proverbes sont des chansons', 'Les proverbes sont nouveaux'])),
    (9, m(None, 'Who usually speaks in proverbs at the dare?', 'Qui parle souvent en proverbes au dare ?', 'The elders',
          ['The elders', 'The babies', 'Nobody', 'Only strangers'], ['Les anciens', 'Les bébés', 'Personne', 'Seulement les étrangers'],
          ex='At the dare the vakuru (elders) use tsumo to give advice without pointing at anyone: listen for the meaning.',
          exf="Au dare, les vakuru (anciens) utilisent les tsumo pour conseiller sans viser personne : écoute le sens.")),
    (13, act(None, 'Gara pasi, teerera tsumo.', 'sit', 'elder', ['stand', 'come', 'water'], '"Gara pasi, teerera" = sit and listen.', "« Gara pasi, teerera » = assieds-toi et écoute.")),
    (17, m(None, 'Which word means "wisdom"?', 'Quel mot veut dire « sagesse » ?', 'Huchenjeri', ['Huchenjeri', 'Mvura', 'Ngoma', 'Dare'])),
])

A = 'sn-k2c2-'
C2 = topic(A, [
    ('Chara', 'Thumb', 'Pouce', None, None),
    ('Inda', 'Louse', 'Pou', None, None),
    ('Hachitswanyi', 'It does not crush', "Il n'écrase pas", None, None),
    ('Chara chimwe hachitswanyi inda', 'One thumb cannot crush a louse', 'Un seul pouce ne peut pas écraser un pou', None, None),
    ('Pamwe chete', 'Together', 'Ensemble', None, None),
    ('Simba', 'Strength', 'Force', None, None),
], [
    (1, m(None, 'Sekuru: "Chara chimwe hachitswanyi inda." What does it say?', 'Sekuru : « Chara chimwe hachitswanyi inda. » Que dit-il ?', 'One thumb cannot crush a louse',
          ['One thumb cannot crush a louse', 'Wash your hands', 'Lice are small', 'Cut your nails'],
          ['Un seul pouce ne peut pas écraser un pou', 'Lave-toi les mains', 'Les poux sont petits', 'Coupe tes ongles'],
          talk=talk('elder', 'Chara chimwe hachitswanyi inda.', False))),
    (5, m(None, 'What does the proverb teach?', 'Que nous apprend ce proverbe ?', 'Together we are strong',
          ['Together we are strong', 'Stay alone', 'Thumbs are strong', 'Never help others'],
          ['Ensemble nous sommes forts', 'Reste seul', 'Les pouces sont forts', "N'aide jamais les autres"],
          ex='You need two thumbs to crush a louse: one person alone cannot do everything. "Pamwe chete" = together.',
          exf="Il faut deux pouces pour écraser un pou : seul, on ne peut pas tout faire. « Pamwe chete » = ensemble.")),
    (9, m(None, "The whole village helps to fix Sekuru's roof. Which proverb fits?", 'Tout le village aide à réparer le toit de Sekuru. Quel proverbe convient ?', 'Chara chimwe hachitswanyi inda',
          ['Chara chimwe hachitswanyi inda', 'Mvura iri kuuya', 'Ndine nzara', 'Hazvina basa'])),
    (13, act(None, 'Huya, tishande pamwe chete.', 'come', 'woman', ['sit', 'stand', 'basket'], '"Tishande pamwe chete" = let us work together.', "« Tishande pamwe chete » = travaillons ensemble.")),
    (17, m(None, 'Which words mean "together"?', 'Quels mots veulent dire « ensemble » ?', 'Pamwe chete', ['Pamwe chete', 'Chara', 'Inda', 'Kure'])),
])

A = 'sn-k2c3-'
C3 = topic(A, [
    ('Nzira', 'Road, way', 'Route, chemin', None, None),
    ('Kubvunza', 'To ask', 'Demander', None, None),
    ('Mubvunzi', 'One who asks', 'Celui qui demande', None, None),
    ('Haarasiki', 'Does not get lost', 'Ne se perd pas', None, None),
    ('Munhu', 'Person', 'Personne', None, None),
    ('Mubvunzi haarasiki', 'Whoever asks does not get lost', 'Qui demande ne se perd pas', None, None),
], [
    (1, m(None, 'Sekuru: "Mubvunzi haarasiki." What does it say?', 'Sekuru : « Mubvunzi haarasiki. » Que dit-il ?', 'Whoever asks does not get lost',
          ['Whoever asks does not get lost', 'Roads are long', 'Never ask anything', 'Stay at home'],
          ['Qui demande ne se perd pas', 'Les routes sont longues', 'Ne demande jamais rien', 'Reste à la maison'],
          talk=talk('elder', 'Mubvunzi haarasiki.', False))),
    (5, m(None, 'What does the proverb teach?', 'Que nous apprend ce proverbe ?', 'Asking questions is wise',
          ['Asking questions is wise', 'Questions are rude', 'Walk fast', 'Only elders can ask'],
          ['Poser des questions est sage', 'Les questions sont impolies', 'Marche vite', 'Seuls les anciens peuvent demander'])),
    (9, road(None, 'Wabvunza nzira? Zvakanaka! Enda wakananga.', 'straight', '"Wabvunza nzira" = you asked the way: good! Go straight.', "« Wabvunza nzira » = tu as demandé le chemin : bien ! Va tout droit.")),
    (13, m(None, "You don't understand the teacher. Which proverb tells you to ask?", 'Tu ne comprends pas le maître. Quel proverbe te dit de demander ?', 'Mubvunzi haarasiki',
           ['Mubvunzi haarasiki', 'Chara chimwe hachitswanyi inda', 'Mvura iri kuuya', 'Hazvina basa'])),
    (17, m(None, 'Which word means "road, way"?', 'Quel mot veut dire « route, chemin » ?', 'Nzira', ['Nzira', 'Chara', 'Inda', 'Dare'])),
])

A = 'sn-k2c4-'
C4 = topic(A, [
    ('Kugara', 'To live, to stay', 'Vivre, rester', None, None),
    ('Hunzwana', 'Understanding each other', 'Se comprendre', None, None),
    ('Kugara hunzwana', 'Living together means understanding each other', "Vivre ensemble, c'est se comprendre", None, None),
    ('Manyanga', 'Horns', 'Cornes', None, None),
    ('Hariputirwe', 'Cannot be wrapped up', 'Ne peut pas être emballé', None, None),
    ('Rina manyanga hariputirwe', 'What has horns cannot be wrapped up', 'Ce qui a des cornes ne peut pas être emballé', None, None),
], [
    (1, m(None, 'Sekuru: "Kugara hunzwana." What does it mean?', 'Sekuru : « Kugara hunzwana. » Que veut-il dire ?', 'To live together, people must understand each other',
          ['To live together, people must understand each other', 'Stay alone', 'Always sit down', 'Never talk'],
          ['Pour vivre ensemble, il faut se comprendre', 'Reste seul', 'Assieds-toi toujours', 'Ne parle jamais'],
          talk=talk('elder', 'Kugara hunzwana.', False))),
    (5, m(None, 'Sekuru: "Rina manyanga hariputirwe." What does it say?', 'Sekuru : « Rina manyanga hariputirwe. » Que dit-il ?', 'The truth always comes out',
          ['The truth always comes out', 'Cows have horns', 'Wrap your gifts', 'Hide everything'],
          ['La vérité finit toujours par sortir', 'Les vaches ont des cornes', 'Emballe tes cadeaux', 'Cache tout'],
          ex='An animal with horns cannot be hidden in a cloth: a secret or a lie shows in the end.',
          exf="Un animal à cornes ne se cache pas dans un tissu : un secret ou un mensonge finit par se voir.")),
    (9, act(None, 'Mvura iri kuuya! Ndiunzire tswanda.', 'basket', 'woman', ['sit', 'come', 'water'], 'The rain is coming: help Rufaro with her basket.', "La pluie arrive : aide Rufaro avec son panier.")),
    (13, m(None, 'Tinashe broke a pot and hid it, but everyone sees the pieces. Which proverb fits?', 'Tinashe a cassé un pot et l\'a caché, mais tout le monde voit les morceaux. Quel proverbe convient ?',
           'Rina manyanga hariputirwe',
           ['Rina manyanga hariputirwe', 'Mubvunzi haarasiki', 'Chara chimwe hachitswanyi inda', 'Mvura iri kuuya'])),
    (17, m(None, 'Which word means "horns"?', 'Quel mot veut dire « cornes » ?', 'Manyanga', ['Manyanga', 'Inda', 'Nzira', 'Huchenjeri'])),
])

C5 = revision('sn-k2c5-', [C1, C2, C3, C4])

C6 = day('sn-k2c6-', [
    (1, m(None, "Night at Sekuru's. He says \"Teerera tsumo.\" What will he do?", 'La nuit chez Sekuru. Il dit « Teerera tsumo. » Que va-t-il faire ?', 'Tell proverbs',
          ['Tell proverbs', 'Sleep', 'Cook', 'Leave'], ['Dire des proverbes', 'Dormir', 'Cuisiner', 'Partir'],
          talk=talk('elder', 'Teerera tsumo, mwana wangu.', False))),
    (4, act(None, 'Gara pasi, teerera.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit and listen.', "Assieds-toi et écoute.")),
    (7, m(None, 'Three friends build a stall together. Which proverb fits?', 'Trois amis construisent un étal ensemble. Quel proverbe convient ?', 'Chara chimwe hachitswanyi inda',
          ['Chara chimwe hachitswanyi inda', 'Mubvunzi haarasiki', 'Rina manyanga hariputirwe', 'Mvura iri kuuya'])),
    (10, act(None, 'Huya nemvura.', 'water', 'elder', ['basket', 'sit', 'come'], 'Talking makes the elder thirsty.', "Parler donne soif à l'ancien.")),
    (13, m(None, 'You are new in Harare and ask people the way. Which proverb fits?', 'Tu es nouveau à Harare et tu demandes le chemin. Quel proverbe convient ?', 'Mubvunzi haarasiki',
           ['Mubvunzi haarasiki', 'Chara chimwe hachitswanyi inda', 'Kugara hunzwana', 'Hazvina basa'])),
    (16, m(None, 'Two brothers keep arguing, and Sekuru tells them to listen to each other. Which proverb fits?', 'Deux frères se disputent, et Sekuru leur dit de s\'écouter. Quel proverbe convient ?',
           'Kugara hunzwana',
           ['Kugara hunzwana', 'Mubvunzi haarasiki', 'Ndine nzara', 'Uri kuenda kupi'])),
], [C1, C2, C3, C4])

C7 = boss('sn-k2c7-',
          m(None, 'The proverbs test. Sekuru: "Chara chimwe..." Finish it.', "L'épreuve des proverbes. Sekuru : « Chara chimwe... » Termine-le.", 'Chara chimwe hachitswanyi inda',
            ['Chara chimwe hachitswanyi inda', 'Chara chimwe haarasiki', 'Chara chimwe hariputirwe', 'Chara chimwe hunzwana'], talk=talk('elder', 'Chara chimwe...', False)),
          m(None, 'Sekuru: "Une huchenjeri!" What does he say?', "Sekuru : « Une huchenjeri ! » Que dit-il ?", 'You have wisdom!',
            ['You have wisdom!', 'You are late!', 'You are a thumb!', 'You forgot!'], ['Tu as de la sagesse !', 'Tu es en retard !', 'Tu es un pouce !', 'Tu as oublié !'],
            ex='"Une" = you have, "huchenjeri" = wisdom.', exf="« Une » = tu as, « huchenjeri » = sagesse.", talk=talk('elder', 'Une huchenjeri, mwana wangu!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('sn-k2c-1', 'Tsumo: what proverbs are', 'Tsumo : ce que sont les proverbes', C1),
      ('sn-k2c-2', 'Chara chimwe: together we are strong', 'Chara chimwe : ensemble nous sommes forts', C2),
      ('sn-k2c-3', 'Mubvunzi haarasiki: ask the way', 'Mubvunzi haarasiki : demande le chemin', C3),
      ('sn-k2c-4', 'Kugara hunzwana: living together, and the truth', 'Kugara hunzwana : vivre ensemble, et la vérité', C4),
      ('sn-k2c-5', 'Revision: the proverbs chest', 'Révision : le coffre des proverbes', C5),
      ('sn-k2c-6', 'Tsumo usiku: proverbs at night', 'Tsumo usiku : des proverbes la nuit', C6),
      ('sn-k2c-7', 'The proverbs test', "L'épreuve des proverbes", C7)]

if __name__ == '__main__':
    lk.write(START, END, 2, {1: S1, 2: S2, 3: S3})
