"""Lingala stage 2, Lopango ya Koko (Koko Ndombe's compound): 3 sections x 7 lessons (12/14, notes/lingala-plan.md).
Mirrors IGBO stage 2 ("At the Obi") lesson for lesson:
  1 At the elder's house: Oyei malamu / Fanda, water first for the guest, please + thank you, Limbisa ngai (sorry),
    Yaka! Kende! Fiston's mbonda + ndombolo, an evening at Koko's, Koko's test
  2 Questions and answers: nani / nini, wapi + the crossroads, boni + counting mbala (yams), ntango nini / mpo na nini
  3 Masese (sayings): what sayings are, Nzete moko esalaka zamba te, Moto oyo atunaka nzela abungaka te,
    Mbula enokelaka moto moko te + Ndeko ya solo ayebanaka na mpasi. NO verified Lingala proverb collection was found
    (art/LINGALA_RESEARCH.md): these are common Bantu sayings put in Lingala; a native speaker must confirm or replace.
Re-run AFTER lingala_stage1.py:  python art/lessons/lingala_stage2.py   (every line needs native review)"""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('lk', Path(__file__).resolve().parent / 'lingala_kit.py')
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
m, ty, talk, road, act = lk.m, lk.ty, lk.talk, lk.road, lk.act
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
START, END = '  // >>> stage-2 (art/lessons/lingala_stage2.py)', '  // <<< stage-2'


def count(i, line, n, npc, ex, exf):
    """`npc` asks for n yams (mbala) on Koko's veranda; the learner hands them over one by one, then gives."""
    lo = max(1, min(n - 1, 7))
    opts = [str(k) for k in range(lo, lo + 4)]
    who = lk.WHO[npc]
    return m(i, f'{who} asks: "{line}" Give the right number.', f'{who} demande : « {line} » Donne le bon nombre.',
             str(n), opts, opts, str(n), ex, exf, act={'scene': 'obi', 'line': line, 'npc': npc, 'count': 'yam'})


# ══ Section 1: at the elder's house (Igbo: Nnọọ n'Obi / Biko na Daalụ / Ndo / Obinna's dance / revision / day / council) ══
A = 'ln-k2a1-'
A1 = topic(A, [
    ('Lopango', 'Compound, yard', 'Parcelle, cour', '"Lopango" = the family compound: houses around a yard, behind a wall.', "« Lopango » = la parcelle : des maisons autour d'une cour."),
    ('Mobange', 'Elder, old person', 'Ancien, vieillard', None, None),
    ('Oyei malamu', 'Welcome', 'Bienvenue', None, None),
    ('Fanda', 'Sit down', 'Assieds-toi', '"Fanda" = sit, stay, live.', "« Fanda » = s'asseoir, rester, habiter."),
    ('Mopaya', 'Guest, visitor', 'Invité, visiteur', None, None),
    ('Kota', 'Come in', 'Entre', None, None),
], [
    (1, m(None, "You reach Koko Ndombe's compound. He greets you at the gate. What does he say?", "Tu arrives à la parcelle de Koko Ndombe. Il t'accueille au portail. Que dit-il ?",
          'Welcome', ['Welcome', 'Goodbye', 'Sorry', 'Go away'], ['Bienvenue', 'Au revoir', 'Pardon', 'Va-t-en'],
          talk=talk('elder', 'Oyei malamu, mwana na ngai!', True, 'Matondi, Koko!'))),
    (4, act(None, 'Oyei malamu. Fanda.', 'sit', 'elder', ['stand', 'come', 'water'], 'The elder welcomes you and asks you to sit.',
            "L'ancien t'accueille et te demande de t'asseoir.")),
    (8, m(None, 'A guest sits down in a Congolese home. What comes first?', "Un invité s'assoit dans une maison congolaise. Que vient-il en premier ?", 'Water to drink',
          ['Water to drink', 'A bill to pay', 'A song', 'A test'], ["De l'eau à boire", 'Une note à payer', 'Une chanson', 'Un examen'],
          ex='The host offers water first, then asks "Sango nini?" = what news (why have you come)?',
          exf="L'hôte offre d'abord de l'eau, puis demande « Sango nini ? » = quelles nouvelles (pourquoi viens-tu) ?")),
    (11, act(None, 'Mema mai mpo na mopaya.', 'water', 'woman', ['sit', 'come', 'basket'], '"Mpo na mopaya" = for the guest.', "« Mpo na mopaya » = pour l'invité.")),
    (14, m(None, 'Koko says "Kota!" at the gate. What does he mean?', 'Koko dit « Kota ! » au portail. Que veut-il dire ?', 'Come in',
           ['Come in', 'Go away', 'Sit down', 'Wait'], ['Entre', 'Va-t-en', 'Assieds-toi', 'Attends'], talk=talk('elder', 'Kota!', True))),
    (17, act(None, 'Yaka awa, mopaya.', 'come', 'woman', ['sit', 'stand', 'basket'], 'Esengo calls the guest over: you!', "Esengo appelle l'invité : toi !")),
])

A = 'ln-k2a2-'
A2 = topic(A, [
    ('Nabondeli yo', 'Please, I beg you', "Je t'en prie", '"Nabondeli yo" = I beg you: a very polite please.', "« Nabondeli yo » = je t'en prie : un s'il te plaît très poli."),
    ('Matondi mingi', 'Thank you very much', 'Merci beaucoup', None, None),
    ('Likambo te', "No problem, you're welcome", 'Pas de problème, de rien', None, None),
    ('Mbala', 'Yam, tuber', 'Igname, tubercule', '"Mbala" = a tuber: yam, also cassava root.', "« Mbala » = un tubercule : igname, aussi manioc."),
    ('Memela ngai', 'Bring me', 'Apporte-moi', None, None),
    ('Zwa', 'Take', 'Prends', None, None),
], [
    (1, act(None, 'Palado, pesa ngai mai, mwana na ngai.', 'water', 'elder', ['sit', 'come', 'basket'], '"Pesa ngai mai" = give me water: the elder asks politely.',
            "« Pesa ngai mai » = donne-moi de l'eau : l'ancien demande poliment.")),
    (5, m(None, 'Koko says "Matondi mingi!" What do you answer?', 'Koko dit « Matondi mingi ! » Que réponds-tu ?', 'Likambo te',
          ['Likambo te', 'Oyei malamu', 'Fanda', 'Limbisa ngai'], talk=talk('elder', 'Matondi mingi!', True, 'Likambo te, Koko!'))),
    (9, act(None, 'Palado, memela ngai mbala.', 'giveyam', 'woman', ['water', 'sit', 'come'], '"Memela ngai mbala" = bring me the yam.', "« Memela ngai mbala » = apporte-moi l'igname.")),
    (13, m(None, 'Kiese hands you a yam: "Zwa!" What does he mean?', 'Kiese te tend une igname : « Zwa ! » Que veut-il dire ?', 'Take it',
           ['Take it', 'Throw it', 'Cook it', 'Sell it'], ['Prends-la', 'Lance-la', 'Cuis-la', 'Vends-la'], talk=talk('ugo', 'Zwa!', False, 'Matondi!'))),
    (17, act(None, 'Nabondeli yo, zwa kitunga na ngai.', 'basket', 'woman', ['sit', 'water', 'yam'], 'Help her: take her basket.', "Aide-la : prends son panier.")),
])

A = 'ln-k2a3-'
A3 = topic(A, [
    ('Limbisa ngai', 'Sorry, forgive me', 'Pardon, pardonne-moi', None, None),
    ('Nabungi', 'I made a mistake', "Je me suis trompé", '"Na-bungi" = I got it wrong, I am lost.', "« Na-bungi » = je me suis trompé, je suis perdu."),
    ('Ekweyi', 'It fell', 'Ça est tombé', None, None),
    ('Pasi', 'Pain, hardship', 'Douleur, peine', None, None),
    ('Tika', 'Leave it, never mind', 'Laisse, ce n\'est rien', None, None),
    ('Mawa mingi', 'So sorry', 'Vraiment désolé', None, None),
], [
    (2, act(None, 'Kitunga ekweyi! Palado, lokota yango.', 'basket', 'woman', ['sit', 'come', 'water'], '"Ekweyi" = it fell; "lokota yango" = pick it up.',
            "« Ekweyi » = c'est tombé ; « lokota yango » = ramasse-le.")),
    (5, m(None, "You knock over Koko's cup. What do you say?", 'Tu renverses la tasse de Koko. Que dis-tu ?', 'Limbisa ngai, Koko',
          ['Limbisa ngai, Koko', 'Mawa mingi, Koko', 'Oyei malamu, Koko', 'Kota, Koko'],
          ex='Your own mistake: "Limbisa ngai" = forgive me. "Mawa" is for someone else\'s pain.',
          exf="Ta propre erreur : « Limbisa ngai » = pardonne-moi. « Mawa » est pour la peine d'un autre.")),
    (9, m(None, 'Koko answers "Tika, likambo te." What does he mean?', 'Koko répond « Tika, likambo te. » Que veut-il dire ?', 'Never mind, no problem',
          ['Never mind, no problem', 'Go home now', 'Pay for the cup', 'Say it again'], ["Laisse, pas de problème", 'Rentre maintenant', 'Paie la tasse', 'Répète'],
          talk=talk('elder', 'Tika, likambo te.', False))),
    (13, m(None, 'You gave the wrong answer. What do you say?', 'Tu as donné la mauvaise réponse. Que dis-tu ?', 'Nabungi',
           ['Nabungi', 'Ekweyi', 'Kota', 'Zwa'])),
    (17, m(None, 'Esengo cut her finger in the kitchen. What do you say?', "Esengo s'est coupé le doigt à la cuisine. Que dis-tu ?", 'Mawa mingi',
           ['Mawa mingi', 'Nabungi', 'Likambo te', 'Kota'], talk=talk('woman', 'Pasi!', False, 'Mawa mingi!'))),
])

A = 'ln-k2a4-'
A4 = topic(A, [
    ('Mbonda', 'Drum', 'Tambour', None, None),
    ('Bina', 'Dance', 'Danse', '"Bina" = dance! "Tobina" = let\'s dance.', "« Bina » = danse ! « Tobina » = dansons."),
    ('Ndombolo', 'Ndombolo dance', 'Danse ndombolo', '"Ndombolo" = the fast Congolese dance: hips and shoulders move with the guitar.',
     "« Ndombolo » = la danse congolaise rapide : les hanches et les épaules suivent la guitare."),
    ('Miziki', 'Music', 'Musique', None, None),
    ('Telema', 'Stand up', 'Lève-toi', None, None),
    ('Yaka', 'Come', 'Viens', None, None),
    ('Kende', 'Go', 'Va', None, None),
], [
    (1, m(None, 'Fiston beats the mbonda and calls "Tobina!" What does he want?', 'Fiston frappe le mbonda et crie « Tobina ! » Que veut-il ?', 'To dance together',
          ['To dance together', 'To eat together', 'To go to sleep', 'To be quiet'], ['Danser ensemble', 'Manger ensemble', 'Aller dormir', 'Se taire'],
          ex='"To-bina" = let us dance. Kinshasa is famous for its music: Congolese rumba is on the UNESCO heritage list.',
          exf="« To-bina » = dansons. Kinshasa est célèbre pour sa musique : la rumba congolaise est au patrimoine de l'UNESCO.")),
    (4, act(None, 'Telema!', 'stand', 'obinna', ['sit', 'left', 'water'], '"Telema" = stand up.', "« Telema » = lève-toi.", seated=True)),
    (7, act(None, 'Yaka awa!', 'come', 'obinna', ['sit', 'right', 'basket'], '"Yaka awa" = come here.', "« Yaka awa » = viens ici.")),
    (10, act(None, 'Kende na loboko ya mobali!', 'right', 'obinna', ['left', 'sit', 'water'], '"Loboko ya mobali" = the right.', "« Loboko ya mobali » = la droite.")),
    (13, act(None, 'Kende na loboko ya mwasi!', 'left', 'obinna', ['right', 'sit', 'basket'], '"Loboko ya mwasi" = the left.', "« Loboko ya mwasi » = la gauche.")),
    (16, act(None, 'Bina ndombolo!', 'dance', 'obinna', ['sit', 'left', 'right'], '"Bina ndombolo!" = dance the ndombolo!', "« Bina ndombolo ! » = danse le ndombolo !")),
    (19, act(None, 'Malamu! Sikoyo fanda.', 'sit', 'obinna', ['stand', 'dance', 'water'], '"Sikoyo" = now.', "« Sikoyo » = maintenant.")),
])

A5 = revision('ln-k2a5-', [A1, A2, A3, A4])

A6 = day('ln-k2a6-', [
    (1, m(None, "Evening at Koko's compound. He greets you. What do you answer?", "Le soir à la parcelle de Koko. Il te salue. Que réponds-tu ?", 'Mpokwa malamu, Koko',
          ['Mpokwa malamu, Koko', 'Mpokwa malamu, ndeko', 'Butu malamu', 'Zwa'], talk=talk('elder', 'Mpokwa malamu, mwana na ngai!', True, 'Oyei malamu!'))),
    (5, act(None, 'Fanda.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit when you are told.', "Assieds-toi quand on te le dit.")),
    (8, act(None, 'Mema mai mpo na bapaya.', 'water', 'woman', ['basket', 'sit', 'come'], '"Bapaya" = guests (many).', "« Bapaya » = les invités.")),
    (11, act(None, 'Palado, memela ngai mbala.', 'giveyam', 'elder', ['water', 'sit', 'come'], 'The elder asks for the yam.', "L'ancien demande l'igname.")),
    (14, act(None, 'Telema! Bina!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Fiston plays: dance!', "Fiston joue : danse !")),
    (17, m(None, 'You step on Kiese\'s foot while dancing. What do you say?', 'Tu marches sur le pied de Kiese en dansant. Que dis-tu ?', 'Limbisa ngai',
           ['Limbisa ngai', 'Oyei malamu', 'Kota', 'Bina'])),
], [A1, A2, A3, A4])

A7 = boss('ln-k2a7-',
          m(None, "Koko's test. You arrive while Koko and two old men sit on the veranda. What do you do?", "L'épreuve de Koko. Tu arrives quand Koko et deux vieillards sont assis sous la véranda. Que fais-tu ?",
            'Greet them all: Mbote na bino', ['Greet them all: Mbote na bino', 'Greet only the youngest', 'Say nothing and sit', 'Shout Sango nini from the gate'],
            ['Les saluer tous : Mbote na bino', 'Saluer seulement le plus jeune', 'Ne rien dire et s\'asseoir', 'Crier Sango nini du portail'],
            ex='Walk up and greet them all politely: "Mbote na bino" (bino = you all, the polite you).',
            exf="Approche et salue-les tous poliment : « Mbote na bino » (bino = vous).",
            talk=talk('elder', 'Oyei malamu, mwana na ngai!', True, 'Matondi!')),
          m(None, 'Koko Ndombe: "Ozali mwana malamu!" What are you?', "Koko Ndombe : « Ozali mwana malamu ! » Que es-tu ?", 'A good child',
            ['A good child', 'A hungry child', 'A late child', 'A lost child'], ['Un bon enfant', 'Un enfant affamé', 'Un enfant en retard', 'Un enfant perdu'],
            ex='"Mwana malamu" = a good child: your title for this stage!', exf="« Mwana malamu » = un bon enfant : ton titre !",
            talk=talk('elder', 'Malamu! Ozali mwana malamu!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('ln-k2a-1', "Oyei malamu! Arriving at Koko's compound", 'Oyei malamu ! Arriver à la parcelle de Koko', A1),
      ('ln-k2a-2', 'Palado na Matondi: please and thank you', "Palado na Matondi : s'il te plaît et merci", A2),
      ('ln-k2a-3', 'Limbisa ngai! Saying sorry', 'Limbisa ngai ! Demander pardon', A3),
      ('ln-k2a-4', "Yaka! Kende! Fiston's mbonda and the ndombolo", 'Yaka ! Kende ! Le mbonda de Fiston et le ndombolo', A4),
      ('ln-k2a-5', 'Revision: the compound chest', 'Révision : le coffre de la parcelle', A5),
      ('ln-k2a-6', "Mpokwa na lopango: an evening at Koko's", 'Mpokwa na lopango : une soirée chez Koko', A6),
      ('ln-k2a-7', "Koko Ndombe's test", "L'épreuve de Koko Ndombe", A7)]

# ══ Section 2: questions and answers (Igbo: onye / gịnị, ebee + road, olee mgbe / ole + yams, maka gịnị) ══
A = 'ln-k2b1-'
B1 = topic(A, [
    ('Nani?', 'Who?', 'Qui ?', None, None),
    ('Nini?', 'What?', 'Quoi ?', None, None),
    ('Oyo nini?', 'What is this?', "Qu'est-ce que c'est ?", '"Oyo" = this.', "« Oyo » = ceci."),
    ('Ezali nani?', 'Who is it?', "Qui est-ce ?", None, None),
    ('Oyo', 'This', 'Ceci', None, None),
    ('Ya solo', 'It is true, that is right', "C'est vrai", '"Solo" = truth.', "« Solo » = la vérité."),
], [
    (1, m(None, 'Someone knocks. Esengo asks "Ezali nani?" What does she want to know?', 'On frappe. Esengo demande « Ezali nani ? » Que veut-elle savoir ?', 'Who it is',
          ['Who it is', 'What time it is', 'Where it is', 'How much it is'], ["Qui c'est", 'Quelle heure il est', "Où c'est", 'Combien ça coûte'],
          talk=talk('woman', 'Ezali nani?', False, 'Ezali ngai!'))),
    (5, m(None, 'Kiese holds up a strange fruit: "Oyo nini?" What does he ask?', 'Kiese montre un fruit étrange : « Oyo nini ? » Que demande-t-il ?', 'What is this?',
          ['What is this?', 'Who is this?', 'Where is it?', 'Why?'], ["Qu'est-ce que c'est ?", 'Qui est-ce ?', 'Où est-ce ?', 'Pourquoi ?'],
          talk=talk('ugo', 'Oyo nini?', False))),
    (9, m(None, 'Esengo: "Oyo Koko Ndombe?" You agree. What do you say?', "Esengo : « Oyo Koko Ndombe ? » Tu es d'accord. Que dis-tu ?", 'Iyo, ya solo',
          ['Iyo, ya solo', 'Te', 'Limbisa ngai', 'Zwa'], ex='"Ya solo" = it is true, that is right.', exf="« Ya solo » = c'est vrai.")),
    (13, act(None, 'Palado, pesa ngai kopo oyo.', 'water', 'elder', ['basket', 'sit', 'come'], '"Kopo oyo" = this cup.', "« Kopo oyo » = cette tasse.")),
    (17, m(None, 'Which word asks "who?"', 'Quel mot demande « qui ? »', 'Nani', ['Nani', 'Nini', 'Wapi', 'Boni'])),
])

A = 'ln-k2b2-'
B2 = topic(A, [
    ('Wapi?', 'Where?', 'Où ?', None, None),
    ('Ezali wapi?', 'Where is it?', 'Où est-ce ?', None, None),
    ('Ozali kokende wapi?', 'Where are you going?', 'Où vas-tu ?', '"Ozali kokende" = you are going.', "« Ozali kokende » = tu es en train d'aller."),
    ('Nazali kozonga na ndako', 'I am going home', 'Je rentre à la maison', None, None),
    ('Penepene', 'Near, close by', 'Tout près', None, None),
    ('Mosika', 'Far', 'Loin', None, None),
], [
    (1, m(None, 'Kiese meets you on the road: "Ozali kokende wapi?" What does he ask?', 'Kiese te croise sur la route : « Ozali kokende wapi ? » Que demande-t-il ?', 'Where are you going?',
          ['Where are you going?', 'Where is the market?', 'Who are you?', 'How are you?'], ['Où vas-tu ?', 'Où est le marché ?', 'Qui es-tu ?', 'Comment vas-tu ?'],
          talk=talk('ugo', 'Ozali kokende wapi?', False, 'Nazali kozonga na ndako!'))),
    (4, road(None, 'Eteyelo ezali na loboko ya mobali. Kende kuna!', 'right', '"Eteyelo ezali na loboko ya mobali" = the school is on the right. "Kuna" = there.',
             "« Eteyelo ezali na loboko ya mobali » = l'école est à droite. « Kuna » = là-bas.")),
    (7, road(None, 'Zando? Kende sembo!', 'straight', 'The market: go straight on.', "Le marché : va tout droit.")),
    (10, road(None, 'Ndako na yo ezali na loboko ya mwasi.', 'left', '"Ndako na yo" = your home: on the left.', "« Ndako na yo » = ta maison : à gauche.")),
    (13, m(None, 'Is the market near? Esengo: "Te, ezali mosika." What does she mean?', 'Le marché est-il près ? Esengo : « Te, ezali mosika. » Que veut-elle dire ?', 'No, it is far',
           ['No, it is far', 'Yes, it is near', 'It is closed', 'It is new'], ["Non, c'est loin", "Oui, c'est près", "C'est fermé", "C'est nouveau"])),
    (16, road(None, 'Obungi! Zonga sima!', 'back', '"Obungi" = you are lost: go back.', "« Obungi » = tu es perdu : fais demi-tour.")),
])

A = 'ln-k2b3-'
B3 = topic(A, [
    ('Boni?', 'How many? How much?', 'Combien ?', '"Boni" = how, and how many.', "« Boni » = comment, et combien."),
    ('Moko', 'One', 'Un', None, None),
    ('Mibale', 'Two', 'Deux', None, None),
    ('Misato', 'Three', 'Trois', None, None),
    ('Minei', 'Four', 'Quatre', None, None),
    ('Mitano', 'Five', 'Cinq', None, None),
], [
    (2, count(None, 'Pesa ngai mbala moko.', 1, 'elder', '"Moko" = one: mbala moko = one yam. The number comes AFTER the thing.',
              "« Moko » = un : mbala moko = une igname. Le nombre vient APRÈS la chose.")),
    (5, count(None, 'Memela ngai mbala mibale.', 2, 'woman', 'Mbala mibale = two yams.', "Mbala mibale = deux ignames.")),
    (8, count(None, 'Mbala misato, palado.', 3, 'ugo', 'Mbala misato = three yams.', "Mbala misato = trois ignames.")),
    (11, m(None, 'Koko asks "Ozali na mbala boni?" What does he want to know?', 'Koko demande « Ozali na mbala boni ? » Que veut-il savoir ?', 'How many yams you have',
           ['How many yams you have', 'Where the yams are', 'Who cooked the yams', 'If the yams are good'],
           ["Combien d'ignames tu as", 'Où sont les ignames', 'Qui a cuit les ignames', 'Si les ignames sont bonnes'],
           ex='"Ozali na" = you have (you are with), "boni" = how many.', exf="« Ozali na » = tu as (tu es avec), « boni » = combien.")),
    (14, count(None, 'Nalingi mbala minei.', 4, 'elder', '"Nalingi" = I want. Mbala minei = four yams.', "« Nalingi » = je veux. Mbala minei = quatre ignames.")),
    (18, count(None, 'Memela ngai mbala mitano.', 5, 'woman', 'Mbala mitano = five yams.', "Mbala mitano = cinq ignames.")),
])

A = 'ln-k2b4-'
B4 = topic(A, [
    ('Ntango nini?', 'When?', 'Quand ?', '"Ntango nini" = what time, when.', "« Ntango nini » = quel moment, quand."),
    ('Mpo na nini?', 'Why?', 'Pourquoi ?', '"Mpo na nini" = for what, why.', "« Mpo na nini » = pour quoi, pourquoi."),
    ('Mpo', 'Because', 'Parce que', None, None),
    ('Mbula ezali koya', 'Rain is coming', 'La pluie arrive', None, None),
    ('Nazali na nzala', 'I am hungry', "J'ai faim", '"Nazali na nzala" = I am with hunger: I am hungry.', "« Nazali na nzala » = je suis avec la faim : j'ai faim."),
    ('Sikoyo', 'Now', 'Maintenant', None, None),
], [
    (1, m(None, 'Esengo: "Okoya ntango nini?" What does she ask?', 'Esengo : « Okoya ntango nini ? » Que demande-t-elle ?', 'When will you come?',
          ['When will you come?', 'Why did you come?', 'Who came?', 'Where are you?'], ['Quand viendras-tu ?', 'Pourquoi es-tu venu ?', 'Qui est venu ?', 'Où es-tu ?'],
          talk=talk('woman', 'Okoya ntango nini?', False, 'Lobi!'))),
    (5, m(None, 'Kiese: "Mpo na nini ozali kolela?" What does he ask?', 'Kiese : « Mpo na nini ozali kolela ? » Que demande-t-il ?', 'Why are you crying?',
          ['Why are you crying?', 'When are you crying?', 'Who is crying?', 'Are you eating?'], ['Pourquoi pleures-tu ?', 'Quand pleures-tu ?', 'Qui pleure ?', 'Tu manges ?'])),
    (9, m(None, '"Nazali kozonga na ndako mpo nazali na nzala." Why is he going home?', '« Nazali kozonga na ndako mpo nazali na nzala. » Pourquoi rentre-t-il ?', 'He is hungry',
          ['He is hungry', 'He is tired', 'It is raining', 'He is late'], ['Il a faim', 'Il est fatigué', 'Il pleut', 'Il est en retard'],
          ex='"Mpo" = because; "nazali na nzala" = I am hungry.', exf="« Mpo » = parce que ; « nazali na nzala » = j'ai faim.")),
    (13, act(None, 'Mbula ezali koya! Zwa kitunga.', 'basket', 'woman', ['sit', 'water', 'yam'], '"Mbula ezali koya" = the rain is coming: take the basket in.', "« Mbula ezali koya » = la pluie arrive : rentre le panier.")),
    (17, m(None, 'Which word means "because"?', 'Quel mot veut dire « parce que » ?', 'Mpo', ['Mpo', 'Wapi', 'Sikoyo', 'Nani'])),
])

B5 = revision('ln-k2b5-', [B1, B2, B3, B4])

B6 = day('ln-k2b6-', [
    (1, m(None, 'Kiese: "Ozali kokende wapi?" You are going to the market. What do you say?', 'Kiese : « Ozali kokende wapi ? » Tu vas au marché. Que dis-tu ?', 'Nazali kokende na zando',
          ['Nazali kokende na zando', 'Nazali kozonga na ndako', 'Nazali kokende na eteyelo', 'Ezali nani'], talk=talk('ugo', 'Ozali kokende wapi?', False))),
    (4, road(None, 'Kende sembo!', 'straight', 'Straight on to the market.', "Tout droit vers le marché.")),
    (7, count(None, 'Pesa ngai mbala mibale.', 2, 'woman', 'Two yams.', "Deux ignames.")),
    (10, m(None, 'Koko holds up his cane: "Oyo nini?" What is he asking?', 'Koko lève sa canne : « Oyo nini ? » Que demande-t-il ?',
           'What is this?', ['What is this?', 'Who is this?', 'How many?', 'When?'], ["Qu'est-ce que c'est ?", 'Qui est-ce ?', 'Combien ?', 'Quand ?'])),
    (13, road(None, 'Kende na loboko ya mwasi, zonga na ndako.', 'left', 'Left to go home.', "À gauche pour rentrer.")),
    (16, count(None, 'Nalingi mbala misato.', 3, 'elder', 'Three yams for Koko.', "Trois ignames pour Koko.")),
    (19, m(None, '"Mpo na nini oyei?" The best answer:', '« Mpo na nini oyei ? » La meilleure réponse :', 'Mpo nalingi komona yo',
           ['Mpo nalingi komona yo', 'Boni', 'Nani', 'Oyo nini'], ex='"Mpo na nini oyei?" = why did you come? "Because I want to see you."',
           exf="« Mpo na nini oyei ? » = pourquoi es-tu venu ? « Parce que je veux te voir. »")),
], [B1, B2, B3, B4])

B7 = boss('ln-k2b7-',
          m(None, 'The questions test. Koko points at the market road: "Zando ezali wapi?" Where is it?', "L'épreuve des questions. Koko montre la route du marché : « Zando ezali wapi ? » Où est-il ?",
            'Straight ahead', ['Straight ahead', 'On the left', 'On the right', 'Behind you'], ['Tout droit', 'À gauche', 'À droite', 'Derrière toi'],
            talk=talk('elder', 'Zando ezali wapi?', False)),
          m(None, 'Koko nods: "Oyebi kotuna!" What does he say?', "Koko hoche la tête : « Oyebi kotuna ! » Que dit-il ?", 'You know how to ask!',
            ['You know how to ask!', 'You are lost!', 'Go home!', 'Bring the yam!'],
            ['Tu sais poser des questions !', 'Tu es perdu !', 'Rentre !', "Apporte l'igname !"],
            ex='"Oyebi" = you know, "kotuna" = to ask.', exf="« Oyebi » = tu sais, « kotuna » = demander.",
            talk=talk('elder', 'Oyebi kotuna!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('ln-k2b-1', 'Nani? Nini? Who and what', 'Nani ? Nini ? Qui et quoi', B1),
      ('ln-k2b-2', 'Wapi? Where, near and far', 'Wapi ? Où, près et loin', B2),
      ('ln-k2b-3', "Boni? Counting yams at Koko's", "Boni ? Compter les ignames chez Koko", B3),
      ('ln-k2b-4', 'Ntango nini? Mpo na nini? When and why', 'Ntango nini ? Mpo na nini ? Quand et pourquoi', B4),
      ('ln-k2b-5', 'Revision: the questions chest', 'Révision : le coffre des questions', B5),
      ('ln-k2b-6', 'Mituna na lopango: questions at the compound', 'Mituna na lopango : des questions à la parcelle', B6),
      ('ln-k2b-7', 'The questions test', "L'épreuve des questions", B7)]

# ══ Section 3: masese, sayings (Igbo: what proverbs are / live and let live / ask the way / clean hands) ══
A = 'ln-k2c1-'
C1 = topic(A, [
    ('Lisese', 'A saying, proverb', 'Un proverbe', '"Lisese" (plural masese) = a saying, a proverb.', "« Lisese » (pluriel masese) = un proverbe."),
    ('Masese', 'Sayings, proverbs', 'Proverbes', None, None),
    ('Bwanya', 'Wisdom', 'Sagesse', None, None),
    ('Mayele', 'Cleverness, intelligence', 'Intelligence', None, None),
    ('Bankoko', 'The ancestors', 'Les ancêtres', '"Bankoko" = grandparents, the ancestors.', "« Bankoko » = les grands-parents, les ancêtres."),
    ('Yoka', 'Listen, hear', 'Écoute', None, None),
], [
    (1, m(None, 'Koko says "Yoka lisese oyo." What is he going to do?', 'Koko dit « Yoka lisese oyo. » Que va-t-il faire ?', 'Tell a saying',
          ['Tell a saying', 'Go to sleep', 'Cook', 'Leave'], ['Dire un proverbe', 'Aller dormir', 'Cuisiner', 'Partir'],
          talk=talk('elder', 'Yoka lisese oyo, mwana na ngai.', False))),
    (5, m(None, 'Koko: "Masese ezali bwanya ya bankoko." What does he mean?', 'Koko : « Masese ezali bwanya ya bankoko. » Que veut-il dire ?', 'Sayings are the wisdom of the ancestors',
          ['Sayings are the wisdom of the ancestors', 'Sayings are for children only', 'Sayings are songs', 'Sayings are new'],
          ['Les proverbes sont la sagesse des ancêtres', 'Les proverbes sont pour les enfants', 'Les proverbes sont des chansons', 'Les proverbes sont nouveaux'])),
    (9, m(None, 'Who usually speaks in sayings at a family meeting?', 'Qui parle souvent en proverbes à une réunion de famille ?', 'The elders',
          ['The elders', 'The babies', 'Nobody', 'Only strangers'], ['Les anciens', 'Les bébés', 'Personne', 'Seulement les étrangers'],
          ex='Elders use masese to give advice without pointing at anyone: listen for the meaning.',
          exf="Les anciens utilisent les masese pour conseiller sans viser personne : écoute le sens.")),
    (13, act(None, 'Fanda, yoka lisese.', 'sit', 'elder', ['stand', 'come', 'water'], '"Fanda, yoka" = sit and listen.', "« Fanda, yoka » = assieds-toi et écoute.")),
    (17, m(None, 'Which word means "wisdom"?', 'Quel mot veut dire « sagesse » ?', 'Bwanya', ['Bwanya', 'Mbula', 'Mbonda', 'Lopango'])),
])

A = 'ln-k2c2-'
C2 = topic(A, [
    ('Nzete', 'Tree', 'Arbre', None, None),
    ('Zamba', 'Forest', 'Forêt', None, None),
    ('Esalaka', 'It makes, it does', 'Il fait', '"E-sal-aka" = it (always) makes: -aka = something that always happens.', "« E-sal-aka » = il fait (toujours) : -aka = une chose habituelle."),
    ('Nzete moko esalaka zamba te', 'One tree does not make a forest', 'Un arbre ne fait pas une forêt', None, None),
    ('Elongo', 'Together', 'Ensemble', None, None),
    ('Makasi', 'Strong, strength', 'Fort, force', None, None),
], [
    (1, m(None, 'Koko: "Nzete moko esalaka zamba te." What does it say?', 'Koko : « Nzete moko esalaka zamba te. » Que dit-il ?', 'One tree does not make a forest',
          ['One tree does not make a forest', 'Trees grow fast', 'The forest is dark', 'Cut the tree'],
          ['Un arbre ne fait pas une forêt', 'Les arbres poussent vite', 'La forêt est sombre', "Coupe l'arbre"],
          talk=talk('elder', 'Nzete moko esalaka zamba te.', False))),
    (5, m(None, 'What does the saying teach?', 'Que nous apprend ce proverbe ?', 'Together we are strong',
          ['Together we are strong', 'Stay alone', 'Trees are better than people', 'Never plant trees'],
          ['Ensemble nous sommes forts', 'Reste seul', 'Les arbres valent mieux que les gens', 'Ne plante jamais d\'arbres'],
          ex='One person alone cannot do everything: "Elongo tozali makasi" = together we are strong.',
          exf="Une personne seule ne peut pas tout faire : « Elongo tozali makasi » = ensemble nous sommes forts.")),
    (9, m(None, 'The whole street helps to fix Koko\'s roof. Which saying fits?', 'Toute la rue aide à réparer le toit de Koko. Quel proverbe convient ?', 'Nzete moko esalaka zamba te',
          ['Nzete moko esalaka zamba te', 'Mbula ezali koya', 'Nazali na nzala', 'Likambo te'])),
    (13, act(None, 'Yaka, tosala elongo.', 'come', 'woman', ['sit', 'stand', 'basket'], '"Tosala elongo" = let us work together.', "« Tosala elongo » = travaillons ensemble.")),
    (17, m(None, 'Which word means "together"?', 'Quel mot veut dire « ensemble » ?', 'Elongo', ['Elongo', 'Zamba', 'Nzete', 'Mosika'])),
])

A = 'ln-k2c3-'
C3 = topic(A, [
    ('Nzela', 'Road, way', 'Route, chemin', None, None),
    ('Kotuna', 'To ask', 'Demander', None, None),
    ('Atunaka', 'He asks, she asks (always)', 'Il demande (toujours)', None, None),
    ('Abungaka te', 'Does not get lost', 'Ne se perd pas', None, None),
    ('Moto', 'Person', 'Personne', '"Moto" = person (also head, and fire: the tone is different).', "« Moto » = personne (aussi tête, et feu : le ton change)."),
    ('Moto oyo atunaka nzela abungaka te', 'Whoever asks the way does not get lost', 'Qui demande le chemin ne se perd pas', None, None),
], [
    (1, m(None, 'Koko: "Moto oyo atunaka nzela abungaka te." What does it say?', 'Koko : « Moto oyo atunaka nzela abungaka te. » Que dit-il ?', 'Whoever asks the way does not get lost',
          ['Whoever asks the way does not get lost', 'Roads are long', 'Never ask anything', 'Stay at home'],
          ['Qui demande le chemin ne se perd pas', 'Les routes sont longues', 'Ne demande jamais rien', 'Reste à la maison'],
          talk=talk('elder', 'Moto oyo atunaka nzela abungaka te.', False))),
    (5, m(None, 'What does the saying teach?', 'Que nous apprend ce proverbe ?', 'Asking questions is wise',
          ['Asking questions is wise', 'Questions are rude', 'Walk fast', 'Only elders can ask'],
          ['Poser des questions est sage', 'Les questions sont impolies', 'Marche vite', 'Seuls les anciens peuvent demander'])),
    (9, road(None, 'Otuni nzela? Malamu! Kende sembo.', 'straight', '"Otuni nzela" = you asked the way: good! Go straight.', "« Otuni nzela » = tu as demandé le chemin : bien ! Va tout droit.")),
    (13, m(None, "You don't understand the teacher. Which saying tells you to ask?", 'Tu ne comprends pas le maître. Quel proverbe te dit de demander ?', 'Moto oyo atunaka nzela abungaka te',
           ['Moto oyo atunaka nzela abungaka te', 'Nzete moko esalaka zamba te', 'Mbula ezali koya', 'Likambo te'])),
    (17, m(None, 'Which word means "road, way"?', 'Quel mot veut dire « route, chemin » ?', 'Nzela', ['Nzela', 'Zamba', 'Nzete', 'Lopango'])),
])

A = 'ln-k2c4-'
C4 = topic(A, [
    ('Mbula', 'Rain', 'Pluie', None, None),
    ('Enokelaka', 'It falls (rain, always)', 'Elle tombe (la pluie)', None, None),
    ('Mbula enokelaka moto moko te', 'Rain does not fall on one person only', 'La pluie ne tombe pas sur une seule personne', None, None),
    ('Mpasi', 'Hardship, suffering', 'Souffrance, difficulté', None, None),
    ('Ndeko ya solo', 'A true friend', 'Un vrai ami', None, None),
    ('Ayebanaka', 'Is known', 'Se fait connaître', None, None),
], [
    (1, m(None, 'Koko: "Mbula enokelaka moto moko te." What does it mean?', 'Koko : « Mbula enokelaka moto moko te. » Que veut-il dire ?', 'Troubles come to everyone, so help each other',
          ['Troubles come to everyone, so help each other', 'Take an umbrella', 'It never rains', 'Stay inside'],
          ['Les malheurs arrivent à tous, alors aidons-nous', 'Prends un parapluie', 'Il ne pleut jamais', 'Reste dedans'],
          talk=talk('elder', 'Mbula enokelaka moto moko te.', False))),
    (5, m(None, 'Koko: "Ndeko ya solo ayebanaka na mpasi." What does it say?', 'Koko : « Ndeko ya solo ayebanaka na mpasi. » Que dit-il ?', 'A true friend is known in hard times',
          ['A true friend is known in hard times', 'Friends are always rich', 'Never have friends', 'Hard times never end'],
          ['On reconnaît un vrai ami dans les difficultés', 'Les amis sont toujours riches', "N'aie jamais d'amis", 'Les difficultés ne finissent jamais'])),
    (9, act(None, 'Mbula ezali koya! Memela ngai kitunga.', 'basket', 'woman', ['sit', 'come', 'water'], 'The rain is coming: help Esengo with her basket.', "La pluie arrive : aide Esengo avec son panier.")),
    (13, m(None, 'Kiese is sick and you bring him food every day. Which saying fits you?', 'Kiese est malade et tu lui apportes à manger chaque jour. Quel proverbe te va ?', 'Ndeko ya solo ayebanaka na mpasi',
           ['Ndeko ya solo ayebanaka na mpasi', 'Moto oyo atunaka nzela abungaka te', 'Nzete moko esalaka zamba te', 'Mbula ezali koya'])),
    (17, m(None, 'Which word means "rain"?', 'Quel mot veut dire « pluie » ?', 'Mbula', ['Mbula', 'Mpasi', 'Nzela', 'Bwanya'])),
])

C5 = revision('ln-k2c5-', [C1, C2, C3, C4])

C6 = day('ln-k2c6-', [
    (1, m(None, "Night at Koko's. He says \"Yoka masese.\" What will he do?", 'La nuit chez Koko. Il dit « Yoka masese. » Que va-t-il faire ?', 'Tell sayings',
          ['Tell sayings', 'Sleep', 'Cook', 'Leave'], ['Dire des proverbes', 'Dormir', 'Cuisiner', 'Partir'],
          talk=talk('elder', 'Yoka masese, mwana na ngai.', False))),
    (4, act(None, 'Fanda, yoka.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit and listen.', "Assieds-toi et écoute.")),
    (7, m(None, 'Three friends build a stall together. Which saying fits?', 'Trois amis construisent un étal ensemble. Quel proverbe convient ?', 'Nzete moko esalaka zamba te',
          ['Nzete moko esalaka zamba te', 'Moto oyo atunaka nzela abungaka te', 'Ndeko ya solo ayebanaka na mpasi', 'Mbula ezali koya'])),
    (10, act(None, 'Mema mai.', 'water', 'elder', ['basket', 'sit', 'come'], 'Talking makes the elder thirsty.', "Parler donne soif à l'ancien.")),
    (13, m(None, 'You are new in Kinshasa and ask people the way. Which saying fits?', 'Tu es nouveau à Kinshasa et tu demandes le chemin. Quel proverbe convient ?', 'Moto oyo atunaka nzela abungaka te',
           ['Moto oyo atunaka nzela abungaka te', 'Nzete moko esalaka zamba te', 'Mbula enokelaka moto moko te', 'Likambo te'])),
    (16, m(None, 'The flood hit the whole street, and everyone helps everyone. Which saying fits?', 'L\'inondation a touché toute la rue, et chacun aide chacun. Quel proverbe convient ?', 'Mbula enokelaka moto moko te',
           ['Mbula enokelaka moto moko te', 'Moto oyo atunaka nzela abungaka te', 'Nazali na nzala', 'Ozali kokende wapi'])),
], [C1, C2, C3, C4])

C7 = boss('ln-k2c7-',
          m(None, 'The sayings test. Koko: "Nzete moko..." Finish it.', "L'épreuve des proverbes. Koko : « Nzete moko... » Termine-le.", 'Nzete moko esalaka zamba te',
            ['Nzete moko esalaka zamba te', 'Nzete moko abungaka te', 'Nzete moko ayebanaka na mpasi', 'Nzete moko enokelaka'], talk=talk('elder', 'Nzete moko...', False)),
          m(None, 'Koko: "Ozali na bwanya!" What does he say?', "Koko : « Ozali na bwanya ! » Que dit-il ?", 'You have wisdom!',
            ['You have wisdom!', 'You are late!', 'You are a tree!', 'You forgot!'], ['Tu as de la sagesse !', 'Tu es en retard !', 'Tu es un arbre !', 'Tu as oublié !'],
            ex='"Ozali na" = you have, "bwanya" = wisdom.', exf="« Ozali na » = tu as, « bwanya » = sagesse.", talk=talk('elder', 'Ozali na bwanya, mwana na ngai!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('ln-k2c-1', 'Masese: what sayings are', 'Masese : ce que sont les proverbes', C1),
      ('ln-k2c-2', 'Nzete moko: together we are strong', 'Nzete moko : ensemble nous sommes forts', C2),
      ('ln-k2c-3', 'Kotuna nzela: ask the way', 'Kotuna nzela : demande le chemin', C3),
      ('ln-k2c-4', 'The rain and the true friend', 'La pluie et le vrai ami', C4),
      ('ln-k2c-5', 'Revision: the sayings chest', 'Révision : le coffre des proverbes', C5),
      ('ln-k2c-6', 'Masese na butu: sayings at night', 'Masese na butu : des proverbes la nuit', C6),
      ('ln-k2c-7', 'The sayings test', "L'épreuve des proverbes", C7)]

if __name__ == '__main__':
    lk.write(START, END, 2, {1: S1, 2: S2, 3: S3})
