"""Wolof stage 2, Kër Maam Ndiaye (the elder's house): 3 sections x 7 lessons (12/15, notes/wolof-plan.md).
Mirrors IGBO stage 2 ("At the Obi") lesson for lesson:
  1 At the elder's house: Dalal ak jàmm / Bismillaay, duggal, water first for the guest (teraanga), please + thank you,
    baal ma, Kaay! Demal! Mbaye's sabar + the dance, an evening at Maam's, Maam's test
  2 Questions and answers: kan / lan, fan + the crossroads, ñaata + counting ñambi (cassava), kañ / lu tax
  3 Léebu (sayings): what they are, Benn loxo du tàccu, Ku laaj du réer, Ndànk ndànk mooy japp golo ci naay +
    Nit nittay garabam (art/WOLOF_RESEARCH.md; a native speaker must confirm the wording).
Numbers come BEFORE the thing and take -i from two up: benn ñambi, ñaari ñambi, ñetti ñambi.
Re-run AFTER wolof_stage1.py:  python art/lessons/wolof_stage2.py   (every line needs native review)"""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('lk', Path(__file__).resolve().parent / 'wolof_kit.py')
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
m, ty, talk, road, act = lk.m, lk.ty, lk.talk, lk.road, lk.act
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
START, END = '  // >>> stage-2 (art/lessons/wolof_stage2.py)', '  // <<< stage-2'


def count(i, line, n, npc, ex, exf):
    """`npc` asks for n cassava roots (ñambi) at the elder's house; the learner hands them over one by one, then gives."""
    lo = max(1, min(n - 1, 7))
    opts = [str(k) for k in range(lo, lo + 4)]
    who = lk.WHO[npc]
    return m(i, f'{who} asks: "{line}" Give the right number.', f'{who} demande : « {line} » Donne le bon nombre.',
             str(n), opts, opts, str(n), ex, exf, act={'scene': 'obi', 'line': line, 'npc': npc, 'count': 'yam'})


# ══ Section 1: at the elder's house (Igbo: Nnọọ n'Obi / Biko na Daalụ / Ndo / Obinna's dance / revision / day / council) ══
A = 'wo-k2a1-'
A1 = topic(A, [
    ('Pénc', 'Meeting place of the neighbourhood', 'Place de réunion du quartier', '"Pénc" = the open place where the elders meet and talk.',
     "« Pénc » = la place où les anciens se réunissent et parlent."),
    ('Gan', 'Guest, visitor', 'Invité, visiteur', None, None),
    ('Teraanga', 'Hospitality', 'Hospitalité', '"Teraanga" = welcoming guests: Senegal calls itself the land of teraanga.', "« Teraanga » = l'accueil des invités : le Sénégal se dit pays de la teraanga."),
    ('Bismillaay', 'Come in, help yourself', 'Entre, sers-toi', '"Bismillaay" = in the name of God: said to invite someone in, or to eat.',
     "« Bismillaay » = au nom de Dieu : pour inviter quelqu'un à entrer, ou à manger."),
    ('Duggal', 'Come in', 'Entre', None, None),
    ('Toogal fii', 'Sit here', 'Assieds-toi ici', '"Toogal" = sit down, "fii" = here.', "« Toogal » = assieds-toi, « fii » = ici."),
], [
    (1, m(None, "You reach Maam Ndiaye's house. He greets you at the door. What does he say?", "Tu arrives chez Maam Ndiaye. Il t'accueille à la porte. Que dit-il ?",
          'Welcome', ['Welcome', 'Goodbye', 'Sorry', 'Go away'], ['Bienvenue', 'Au revoir', 'Pardon', 'Va-t-en'],
          talk=talk('elder', 'Dalal ak jàmm, sama doom!', True, 'Jërëjëf, Maam!'))),
    (4, act(None, 'Dalal ak jàmm. Toogal fii.', 'sit', 'elder', ['stand', 'come', 'water'], 'The elder welcomes you and asks you to sit.',
            "L'ancien t'accueille et te demande de t'asseoir.")),
    (8, m(None, 'A guest sits down in a Senegalese home. What comes first?', "Un invité s'assoit dans une maison sénégalaise. Que vient-il en premier ?", 'Water to drink',
          ['Water to drink', 'A bill to pay', 'A song', 'A test'], ["De l'eau à boire", 'Une note à payer', 'Une chanson', 'Un examen'],
          ex='Teraanga: the host offers water and a seat first, then the long greetings; later comes attaaya, green tea in three rounds.',
          exf="La teraanga : l'hôte offre d'abord de l'eau et un siège, puis les longues salutations ; ensuite vient l'attaaya, le thé vert en trois tours.")),
    (11, act(None, 'Indil ndox ngir gan gi.', 'water', 'woman', ['sit', 'come', 'basket'], '"Ngir gan gi" = for the guest.', "« Ngir gan gi » = pour l'invité.")),
    (14, m(None, 'At the door you say "Salaam aleekum". Maam answers "Bismillaay, duggal!" What does he mean?', 'À la porte tu dis « Salaam aleekum ». Maam répond « Bismillaay, duggal ! » Que veut-il dire ?', 'Come in',
           ['Come in', 'Go away', 'Sit down', 'Wait'], ['Entre', 'Va-t-en', 'Assieds-toi', 'Attends'], talk=talk('elder', 'Bismillaay, duggal!', True))),
    (17, act(None, 'Kaay fii, gan gi.', 'come', 'woman', ['sit', 'stand', 'basket'], 'Awa calls the guest over: you!', "Awa appelle l'invité : toi !")),
])

A = 'wo-k2a2-'
A2 = topic(A, [
    ('Maa ngi lay ñaan', 'Please, I ask you', 'Je te prie', '"Maa ngi lay ñaan" = I am asking you: a very polite please.', "« Maa ngi lay ñaan » = je te demande : un s'il te plaît très poli."),
    ('Jërëjëf lool', 'Thank you very much', 'Merci beaucoup', None, None),
    ('Amul solo', "It's nothing, no problem", "Ce n'est rien, pas de problème", None, None),
    ('Ñambi', 'Cassava', 'Manioc', None, None),
    ('Indil ma', 'Bring me', 'Apporte-moi', None, None),
    ('Jëlal', 'Take (this)', 'Prends', None, None),
], [
    (1, act(None, 'Su la neexee, may ma ndox, sama doom.', 'water', 'elder', ['sit', 'come', 'basket'], '"May ma ndox" = give me water: the elder asks politely.',
            "« May ma ndox » = donne-moi de l'eau : l'ancien demande poliment.")),
    (5, m(None, 'Maam says "Jërëjëf lool!" What do you answer?', 'Maam dit « Jërëjëf lool ! » Que réponds-tu ?', 'Ñoo ko bokk',
          ['Ñoo ko bokk', 'Dalal ak jàmm', 'Toogal fii', 'Baal ma'], talk=talk('elder', 'Jërëjëf lool!', True, 'Ñoo ko bokk, Maam!'))),
    (9, act(None, 'Su la neexee, indil ma ñambi bi.', 'giveyam', 'woman', ['water', 'sit', 'come'], '"Indil ma ñambi bi" = bring me the cassava.', "« Indil ma ñambi bi » = apporte-moi le manioc.")),
    (13, m(None, 'Moodu hands you a cassava root: "Jëlal!" What does he mean?', 'Moodu te tend un manioc : « Jëlal ! » Que veut-il dire ?', 'Take it',
           ['Take it', 'Throw it', 'Cook it', 'Sell it'], ['Prends-le', 'Lance-le', 'Cuis-le', 'Vends-le'], talk=talk('ugo', 'Jëlal!', False, 'Jërëjëf!'))),
    (17, act(None, 'Maa ngi lay ñaan, jëlal sama pañe.', 'basket', 'woman', ['sit', 'water', 'yam'], 'Help her: take her basket.', "Aide-la : prends son panier.")),
])

A = 'wo-k2a3-'
A3 = topic(A, [
    ('Baal ma', 'Sorry, forgive me', 'Pardon', None, None),
    ('Juum naa', 'I made a mistake', 'Je me suis trompé', None, None),
    ('Daanu na', 'It fell', 'Ça est tombé', None, None),
    ('Gaañu naa', 'I am hurt', 'Je me suis blessé', None, None),
    ('Bul jaaxle', 'Do not worry', "Ne t'inquiète pas", '"Bul" = do not, "jaaxle" = worry.', "« Bul » = ne ... pas, « jaaxle » = s'inquiéter."),
    ('Ndeysaan', 'Poor you, what a pity', 'Le pauvre, quel dommage', None, None),
], [
    (2, act(None, 'Pañe bi daanu na! Su la neexee, for ko.', 'basket', 'woman', ['sit', 'come', 'water'], '"Daanu na" = it fell; "for ko" = pick it up.',
            "« Daanu na » = c'est tombé ; « for ko » = ramasse-le.")),
    (5, m(None, "You knock over Maam's glass of tea. What do you say?", "Tu renverses le verre de thé de Maam. Que dis-tu ?", 'Baal ma, Maam',
          ['Baal ma, Maam', 'Dalal ak jàmm, Maam', 'Duggal, Maam', 'Nanu dem, Maam'],
          ex='"Baal ma" = forgive me, I am sorry.', exf="« Baal ma » = pardonne-moi.")),
    (9, m(None, 'Maam answers "Bul jaaxle, amul solo." What does he mean?', 'Maam répond « Bul jaaxle, amul solo. » Que veut-il dire ?', 'Never mind, no problem',
          ['Never mind, no problem', 'Go home now', 'Pay for the glass', 'Say it again'], ["Ce n'est rien, pas de problème", 'Rentre maintenant', 'Paie le verre', 'Répète'],
          talk=talk('elder', 'Bul jaaxle, amul solo.', False))),
    (13, m(None, 'You gave the wrong answer. What do you say?', 'Tu as donné la mauvaise réponse. Que dis-tu ?', 'Juum naa',
           ['Juum naa', 'Daanu na', 'Duggal', 'Jëlal'])),
    (17, m(None, 'Awa cut her finger in the kitchen. What do you say?', "Awa s'est coupé le doigt à la cuisine. Que dis-tu ?", 'Ndeysaan',
           ['Ndeysaan', 'Juum naa', 'Amul solo', 'Duggal'], talk=talk('woman', 'Gaañu naa!', False, 'Ndeysaan!'),
           ex='"Ndeysaan" = poor you: for someone else who is hurt. "Baal ma" is for your own mistake.',
           exf="« Ndeysaan » = le pauvre : pour quelqu'un d'autre qui a mal. « Baal ma » est pour ta propre erreur.")),
])

A = 'wo-k2a4-'
A4 = topic(A, [
    ('Sabar', 'Sabar drum, drum dance', 'Tambour sabar, danse', '"Sabar" = the tall Wolof drum played with a hand and a stick, and the dance party it plays for.',
     "« Sabar » = le grand tambour wolof joué avec une main et une baguette, et la fête dansée qu'il anime."),
    ('Feccal', 'Dance!', 'Danse !', '"Fecc" = dance; "feccal!" = dance! "Nanu fecc" = let us dance.', "« Fecc » = danser ; « feccal ! » = danse ! « Nanu fecc » = dansons."),
    ('Woy', 'Song', 'Chanson', None, None),
    ('Jógal', 'Stand up', 'Lève-toi', None, None),
    ('Kaay', 'Come', 'Viens', None, None),
    ('Demal', 'Go', 'Va', None, None),
    ('Léegi', 'Now', 'Maintenant', None, None),
], [
    (1, m(None, 'Mbaye beats the sabar and calls "Nanu fecc!" What does he want?', 'Mbaye frappe le sabar et crie « Nanu fecc ! » Que veut-il ?', 'To dance together',
          ['To dance together', 'To eat together', 'To go to sleep', 'To be quiet'], ['Danser ensemble', 'Manger ensemble', 'Aller dormir', 'Se taire'],
          ex='"Nanu fecc" = let us dance. Sabar drummers often come from griot (géwël) families who keep the music and the history.',
          exf="« Nanu fecc » = dansons. Les batteurs de sabar viennent souvent de familles de griots (géwël) qui gardent la musique et l'histoire.")),
    (4, act(None, 'Jógal!', 'stand', 'obinna', ['sit', 'left', 'water'], '"Jógal" = stand up.', "« Jógal » = lève-toi.", seated=True)),
    (7, act(None, 'Kaay fii!', 'come', 'obinna', ['sit', 'right', 'basket'], '"Kaay fii" = come here.', "« Kaay fii » = viens ici.")),
    (10, act(None, 'Demal ci ndeyjoor!', 'right', 'obinna', ['left', 'sit', 'water'], '"Ci ndeyjoor" = to the right.', "« Ci ndeyjoor » = à droite.")),
    (13, act(None, 'Demal ci càmmooñ!', 'left', 'obinna', ['right', 'sit', 'basket'], '"Ci càmmooñ" = to the left.', "« Ci càmmooñ » = à gauche.")),
    (16, act(None, 'Nanu fecc! Feccal!', 'dance', 'obinna', ['sit', 'left', 'right'], '"Feccal!" = dance!', "« Feccal ! » = danse !")),
    (19, act(None, 'Baax na! Léegi toogal.', 'sit', 'obinna', ['stand', 'dance', 'water'], '"Léegi" = now; "toogal" = sit down.', "« Léegi » = maintenant ; « toogal » = assieds-toi.")),
])

A5 = revision('wo-k2a5-', [A1, A2, A3, A4])

A6 = day('wo-k2a6-', [
    (1, m(None, "Evening at Maam's house. He asks \"Naka ngoon si?\" What do you answer?", "Le soir chez Maam. Il demande « Naka ngoon si ? » Que réponds-tu ?", 'Jàmm rekk, Maam',
          ['Jàmm rekk, Maam', 'Jàmm rekk, sama xarit', 'Fanaanal jàmm', 'Jëlal'], talk=talk('elder', 'Naka ngoon si, sama doom?', True, 'Jàmm rekk, Maam!'))),
    (5, act(None, 'Toogal fii.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit when you are told.', "Assieds-toi quand on te le dit.")),
    (8, act(None, 'Indil ndox ngir gan yi.', 'water', 'woman', ['basket', 'sit', 'come'], '"Gan yi" = the guests (many).', "« Gan yi » = les invités.")),
    (11, act(None, 'Su la neexee, indil ma ñambi bi.', 'giveyam', 'elder', ['water', 'sit', 'come'], 'The elder asks for the cassava.', "L'ancien demande le manioc.")),
    (14, act(None, 'Jógal! Feccal!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Mbaye plays: dance!', "Mbaye joue : danse !")),
    (17, m(None, "You step on Moodu's foot while dancing. What do you say?", 'Tu marches sur le pied de Moodu en dansant. Que dis-tu ?', 'Baal ma',
           ['Baal ma', 'Dalal ak jàmm', 'Duggal', 'Feccal'])),
], [A1, A2, A3, A4])

A7 = boss('wo-k2a7-',
          m(None, "Maam's test. You arrive while Maam and two old men sit at the pénc. What do you do?", "L'épreuve de Maam. Tu arrives quand Maam et deux vieillards sont assis au pénc. Que fais-tu ?",
            'Greet them all, the oldest first', ['Greet them all, the oldest first', 'Greet only the youngest', 'Say nothing and sit', 'Shout from the street'],
            ['Les saluer tous, le plus âgé en premier', 'Saluer seulement le plus jeune', "Ne rien dire et s'asseoir", 'Crier depuis la rue'],
            ex='Walk up, greet them all with "Salaam aleekum" and shake hands with each one, the oldest first.',
            exf="Approche, salue-les tous avec « Salaam aleekum » et serre la main de chacun, le plus âgé en premier.",
            talk=talk('elder', 'Dalal ak jàmm, sama doom!', True, 'Jërëjëf!')),
          m(None, 'Maam Ndiaye: "Doom ju baax nga!" What are you?', "Maam Ndiaye : « Doom ju baax nga ! » Que es-tu ?", 'A good child',
            ['A good child', 'A hungry child', 'A late child', 'A lost child'], ['Un bon enfant', 'Un enfant affamé', 'Un enfant en retard', 'Un enfant perdu'],
            ex='"Doom ju baax" = a good child: your title for this stage!', exf="« Doom ju baax » = un bon enfant : ton titre !",
            talk=talk('elder', 'Baax na! Doom ju baax nga!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('wo-k2a-1', "Dalal ak jàmm! Arriving at Maam's house", "Dalal ak jàmm ! Arriver chez Maam", A1),
      ('wo-k2a-2', 'Su la neexee, jërëjëf: please and thank you', "Su la neexee, jërëjëf : s'il te plaît et merci", A2),
      ('wo-k2a-3', 'Baal ma! Saying sorry', 'Baal ma ! Demander pardon', A3),
      ('wo-k2a-4', "Kaay! Demal! Mbaye's sabar and the dance", "Kaay ! Demal ! Le sabar de Mbaye et la danse", A4),
      ('wo-k2a-5', "Revision: the elder's chest", "Révision : le coffre de l'ancien", A5),
      ('wo-k2a-6', "Ngoon ci kër Maam: an evening at Maam's", "Ngoon ci kër Maam : une soirée chez Maam", A6),
      ('wo-k2a-7', "Maam Ndiaye's test", "L'épreuve de Maam Ndiaye", A7)]

# ══ Section 2: questions and answers (Igbo: onye / gịnị, ebee + road, olee mgbe / ole + yams, maka gịnị) ══
A = 'wo-k2b1-'
B1 = topic(A, [
    ('Kan?', 'Who?', 'Qui ?', None, None),
    ('Lan?', 'What?', 'Quoi ?', None, None),
    ('Lii lan la?', 'What is this?', "Qu'est-ce que c'est ?", '"Lii" = this (thing), "lan la" = is what.', "« Lii » = ceci, « lan la » = c'est quoi."),
    ('Kan la?', 'Who is it?', "Qui est-ce ?", None, None),
    ('Lii', 'This', 'Ceci', None, None),
    ('Dëgg la', 'It is true, that is right', "C'est vrai", None, None),
], [
    (1, m(None, 'Someone calls at the door. Awa asks "Kan la?" What does she want to know?', "Quelqu'un appelle à la porte. Awa demande « Kan la ? » Que veut-elle savoir ?", 'Who it is',
          ['Who it is', 'What time it is', 'Where it is', 'How much it is'], ["Qui c'est", 'Quelle heure il est', "Où c'est", 'Combien ça coûte'],
          talk=talk('woman', 'Kan la?', False, 'Man la!'))),
    (5, m(None, 'Moodu holds up a strange fruit: "Lii lan la?" What does he ask?', 'Moodu montre un fruit étrange : « Lii lan la ? » Que demande-t-il ?', 'What is this?',
          ['What is this?', 'Who is this?', 'Where is it?', 'Why?'], ["Qu'est-ce que c'est ?", 'Qui est-ce ?', 'Où est-ce ?', 'Pourquoi ?'],
          talk=talk('ugo', 'Lii lan la?', False))),
    (9, m(None, 'Awa: "Kii Maam Ndiaye la?" You agree. What do you say?', "Awa : « Kii Maam Ndiaye la ? » Tu es d'accord. Que dis-tu ?", 'Waaw, dëgg la',
          ['Waaw, dëgg la', 'Déedéet', 'Baal ma', 'Jëlal'], ex='"Kii" = this (person); "dëgg la" = it is true.', exf="« Kii » = celui-ci ; « dëgg la » = c'est vrai.")),
    (13, act(None, 'Su la neexee, may ma kaas bii.', 'water', 'elder', ['basket', 'sit', 'come'], '"Kaas bii" = this glass.', "« Kaas bii » = ce verre.")),
    (17, m(None, 'Which word asks "who?"', 'Quel mot demande « qui ? »', 'Kan', ['Kan', 'Lan', 'Fan', 'Ñaata'])),
])

A = 'wo-k2b2-'
B2 = topic(A, [
    ('Fan?', 'Where?', 'Où ?', None, None),
    ('Fan la nekk?', 'Where is it?', 'Où est-ce ?', '"Nekk" = be (somewhere).', "« Nekk » = être (quelque part)."),
    ('Fan nga jëm?', 'Where are you going?', 'Où vas-tu ?', '"Jëm" = be heading to.', "« Jëm » = se diriger vers."),
    ('Maa ngi dem kër', 'I am going home', 'Je rentre à la maison', None, None),
    ('Jege', 'Near, close by', 'Tout près', None, None),
    ('Sore', 'Far', 'Loin', None, None),
], [
    (1, m(None, 'Moodu meets you in the street: "Fan nga jëm?" What does he ask?', 'Moodu te croise dans la rue : « Fan nga jëm ? » Que demande-t-il ?', 'Where are you going?',
          ['Where are you going?', 'Where is the market?', 'Who are you?', 'How are you?'], ['Où vas-tu ?', 'Où est le marché ?', 'Qui es-tu ?', 'Comment vas-tu ?'],
          talk=talk('ugo', 'Fan nga jëm?', False, 'Maa ngi dem kër!'))),
    (4, road(None, 'Lekkool bi ngi ci ndeyjoor. Demal fa!', 'right', '"Lekkool bi ngi ci ndeyjoor" = the school is on the right. "Fa" = there.',
             "« Lekkool bi ngi ci ndeyjoor » = l'école est à droite. « Fa » = là-bas.")),
    (7, road(None, 'Marse bi? Jubal!', 'straight', 'The market: go straight on.', "Le marché : va tout droit.")),
    (10, road(None, 'Sa kër ngi ci càmmooñ.', 'left', '"Sa kër" = your home: on the left.', "« Sa kër » = ta maison : à gauche.")),
    (13, m(None, 'Is the market near? Awa: "Déedéet, sore na." What does she mean?', 'Le marché est-il près ? Awa : « Déedéet, sore na. » Que veut-elle dire ?', 'No, it is far',
           ['No, it is far', 'Yes, it is near', 'It is closed', 'It is new'], ["Non, c'est loin", "Oui, c'est près", "C'est fermé", "C'est nouveau"])),
    (16, road(None, 'Danga réer! Dellul!', 'back', '"Danga réer" = you are lost: go back.', "« Danga réer » = tu es perdu : fais demi-tour.")),
])

A = 'wo-k2b3-'
B3 = topic(A, [
    ('Ñaata?', 'How many?', 'Combien ?', None, None),
    ('Benn', 'One', 'Un', '"Benn ñambi" = one cassava. In Wolof the number comes BEFORE the thing.', "« Benn ñambi » = un manioc. En wolof, le nombre vient AVANT la chose."),
    ('Ñaar', 'Two', 'Deux', '"Ñaari ñambi" = two cassavas: from two up, the number takes -i before the thing.', "« Ñaari ñambi » = deux maniocs : à partir de deux, le nombre prend -i devant la chose."),
    ('Ñett', 'Three', 'Trois', None, None),
    ('Ñeent', 'Four', 'Quatre', None, None),
    ('Juróom', 'Five', 'Cinq', None, None),
], [
    (2, count(None, 'May ma benn ñambi.', 1, 'elder', '"Benn" = one: benn ñambi = one cassava. The number comes BEFORE the thing.',
              "« Benn » = un : benn ñambi = un manioc. Le nombre vient AVANT la chose.")),
    (5, count(None, 'Indil ma ñaari ñambi.', 2, 'woman', 'Ñaari ñambi = two cassavas (ñaar + -i).', "Ñaari ñambi = deux maniocs (ñaar + -i).")),
    (8, count(None, 'Ñetti ñambi, su la neexee.', 3, 'ugo', 'Ñetti ñambi = three cassavas.', "Ñetti ñambi = trois maniocs.")),
    (11, m(None, 'Maam asks "Ñaata ñambi nga am?" What does he want to know?', 'Maam demande « Ñaata ñambi nga am ? » Que veut-il savoir ?', 'How many cassavas you have',
           ['How many cassavas you have', 'Where the cassavas are', 'Who cooked the cassavas', 'If the cassavas are good'],
           ['Combien de maniocs tu as', 'Où sont les maniocs', 'Qui a cuit les maniocs', 'Si les maniocs sont bons'],
           ex='"Ñaata" = how many, "nga am" = you have.', exf="« Ñaata » = combien, « nga am » = tu as.")),
    (14, count(None, 'Bëgg naa ñeenti ñambi.', 4, 'elder', '"Bëgg naa" = I want. Ñeenti ñambi = four cassavas.', "« Bëgg naa » = je veux. Ñeenti ñambi = quatre maniocs.")),
    (18, count(None, 'Indil ma juróomi ñambi.', 5, 'woman', 'Juróomi ñambi = five cassavas.', "Juróomi ñambi = cinq maniocs.")),
])

A = 'wo-k2b4-'
B4 = topic(A, [
    ('Kañ?', 'When?', 'Quand ?', None, None),
    ('Lu tax?', 'Why?', 'Pourquoi ?', '"Lu tax" = what caused it: why?', "« Lu tax » = qu'est-ce qui a causé : pourquoi ?"),
    ('Ndaxte', 'Because', 'Parce que', None, None),
    ('Taw bi ngi ñëw', 'Rain is coming', 'La pluie arrive', None, None),
    ('Dama xiif', 'I am hungry', "J'ai faim", None, None),
    ('Dama mar', 'I am thirsty', "J'ai soif", None, None),
], [
    (1, m(None, 'Awa: "Kañ nga ñëwaat?" What does she ask?', 'Awa : « Kañ nga ñëwaat ? » Que demande-t-elle ?', 'When will you come back?',
          ['When will you come back?', 'Why did you come?', 'Who came?', 'Where are you?'], ['Quand reviendras-tu ?', 'Pourquoi es-tu venu ?', 'Qui est venu ?', 'Où es-tu ?'],
          talk=talk('woman', 'Kañ nga ñëwaat?', False, 'Ëllëg!'))),
    (5, m(None, 'Moodu: "Lu tax ngay jooy?" What does he ask?', 'Moodu : « Lu tax ngay jooy ? » Que demande-t-il ?', 'Why are you crying?',
          ['Why are you crying?', 'When are you crying?', 'Who is crying?', 'Are you eating?'], ['Pourquoi pleures-tu ?', 'Quand pleures-tu ?', 'Qui pleure ?', 'Tu manges ?'])),
    (9, m(None, '"Maa ngi dem kër ndaxte dama xiif." Why is he going home?', '« Maa ngi dem kër ndaxte dama xiif. » Pourquoi rentre-t-il ?', 'He is hungry',
          ['He is hungry', 'He is tired', 'It is raining', 'He is late'], ['Il a faim', 'Il est fatigué', 'Il pleut', 'Il est en retard'],
          ex='"Ndaxte" = because; "dama xiif" = I am hungry.', exf="« Ndaxte » = parce que ; « dama xiif » = j'ai faim.")),
    (13, act(None, 'Taw bi ngi ñëw! Jëlal pañe bi.', 'basket', 'woman', ['sit', 'water', 'yam'], '"Taw bi ngi ñëw" = the rain is coming: take the basket in.', "« Taw bi ngi ñëw » = la pluie arrive : rentre le panier.")),
    (17, m(None, 'Which word means "because"?', 'Quel mot veut dire « parce que » ?', 'Ndaxte', ['Ndaxte', 'Fan', 'Léegi', 'Kan'])),
])

B5 = revision('wo-k2b5-', [B1, B2, B3, B4])

B6 = day('wo-k2b6-', [
    (1, m(None, 'Moodu: "Fan nga jëm?" You are going to the market. What do you say?', 'Moodu : « Fan nga jëm ? » Tu vas au marché. Que dis-tu ?', 'Maa ngi dem marse',
          ['Maa ngi dem marse', 'Maa ngi dem kër', 'Maa ngi dem lekkool', 'Kan la'], talk=talk('ugo', 'Fan nga jëm?', False))),
    (4, road(None, 'Jubal!', 'straight', 'Straight on to the market.', "Tout droit vers le marché.")),
    (7, count(None, 'May ma ñaari ñambi.', 2, 'woman', 'Two cassavas.', "Deux maniocs.")),
    (10, m(None, 'Maam holds up his stick: "Lii lan la?" What is he asking?', "Maam lève sa canne : « Lii lan la ? » Que demande-t-il ?",
           'What is this?', ['What is this?', 'Who is this?', 'How many?', 'When?'], ["Qu'est-ce que c'est ?", 'Qui est-ce ?', 'Combien ?', 'Quand ?'])),
    (13, road(None, 'Demal ci càmmooñ, dellul kër.', 'left', 'Left to go home ("dellul" = go back).', "À gauche pour rentrer (« dellul » = retourne).")),
    (16, count(None, 'Bëgg naa ñetti ñambi.', 3, 'elder', 'Three cassavas for Maam.', "Trois maniocs pour Maam.")),
    (19, m(None, '"Lu tax nga ñëw?" The best answer:', '« Lu tax nga ñëw ? » La meilleure réponse :', 'Ndaxte bëgg naa la gis',
           ['Ndaxte bëgg naa la gis', 'Ñaata', 'Kan', 'Lii lan la'], ex='"Lu tax nga ñëw?" = why did you come? "Because I want to see you."',
           exf="« Lu tax nga ñëw ? » = pourquoi es-tu venu ? « Parce que je veux te voir. »")),
], [B1, B2, B3, B4])

B7 = boss('wo-k2b7-',
          m(None, 'The questions test. Maam points at the market road: "Ana marse bi?" Where is it?', "L'épreuve des questions. Maam montre la route du marché : « Ana marse bi ? » Où est-il ?",
            'Straight ahead', ['Straight ahead', 'On the left', 'On the right', 'Behind you'], ['Tout droit', 'À gauche', 'À droite', 'Derrière toi'],
            talk=talk('elder', 'Ana marse bi?', False)),
          m(None, 'Maam nods: "Xam nga laaj!" What does he say?', "Maam hoche la tête : « Xam nga laaj ! » Que dit-il ?", 'You know how to ask!',
            ['You know how to ask!', 'You are lost!', 'Go home!', 'Bring the cassava!'],
            ['Tu sais poser des questions !', 'Tu es perdu !', 'Rentre !', 'Apporte le manioc !'],
            ex='"Xam nga" = you know, "laaj" = to ask.', exf="« Xam nga » = tu sais, « laaj » = demander.",
            talk=talk('elder', 'Xam nga laaj!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('wo-k2b-1', 'Kan? Lan? Who and what', 'Kan ? Lan ? Qui et quoi', B1),
      ('wo-k2b-2', 'Fan? Where, near and far', 'Fan ? Où, près et loin', B2),
      ('wo-k2b-3', "Ñaata? Counting cassava at Maam's", "Ñaata ? Compter le manioc chez Maam", B3),
      ('wo-k2b-4', 'Kañ? Lu tax? When and why', 'Kañ ? Lu tax ? Quand et pourquoi', B4),
      ('wo-k2b-5', 'Revision: the questions chest', 'Révision : le coffre des questions', B5),
      ('wo-k2b-6', "Laaj ci kër Maam: questions at Maam's", "Laaj ci kër Maam : des questions chez Maam", B6),
      ('wo-k2b-7', 'The questions test', "L'épreuve des questions", B7)]

# ══ Section 3: léebu, sayings (Igbo: what proverbs are / together / ask the way / living together) ══
A = 'wo-k2c1-'
C1 = topic(A, [
    ('Léebu', 'A proverb, saying', 'Un proverbe', '"Léebu" = a proverb; "léeb" = a folk tale.', "« Léebu » = un proverbe ; « léeb » = un conte."),
    ('Xel', 'Mind, wisdom', 'Esprit, sagesse', None, None),
    ('Maam yi', 'The ancestors', 'Les ancêtres', '"Maam" = grandparent; "maam yi" = the grandparents, the ancestors.', "« Maam » = grand-parent ; « maam yi » = les grands-parents, les ancêtres."),
    ('Déglul', 'Listen', 'Écoute', None, None),
    ('Mag ñi', 'The elders', 'Les anciens', None, None),
    ('Waxi mag', 'The words of the elders', 'La parole des anciens', None, None),
], [
    (1, m(None, 'Maam says "Déglul léebu bii." What is he going to do?', 'Maam dit « Déglul léebu bii. » Que va-t-il faire ?', 'Tell a proverb',
          ['Tell a proverb', 'Go to sleep', 'Cook', 'Leave'], ['Dire un proverbe', 'Aller dormir', 'Cuisiner', 'Partir'],
          talk=talk('elder', 'Déglul léebu bii, sama doom.', False))),
    (5, m(None, 'Maam: "Léebu yi, waxi maam yi lañu." What does he mean?', 'Maam : « Léebu yi, waxi maam yi lañu. » Que veut-il dire ?', 'Proverbs come from the ancestors',
          ['Proverbs come from the ancestors', 'Proverbs are for children only', 'Proverbs are songs', 'Proverbs are new'],
          ['Les proverbes viennent des ancêtres', 'Les proverbes sont pour les enfants', 'Les proverbes sont des chansons', 'Les proverbes sont nouveaux'],
          ex='"Waxi maam yi lañu" = they are the words of the ancestors.', exf="« Waxi maam yi lañu » = ce sont les paroles des ancêtres.")),
    (9, m(None, 'Who usually speaks in proverbs at the pénc?', 'Qui parle souvent en proverbes au pénc ?', 'The elders',
          ['The elders', 'The babies', 'Nobody', 'Only strangers'], ['Les anciens', 'Les bébés', 'Personne', 'Seulement les étrangers'],
          ex='At the pénc the mag ñi (elders) use léebu to give advice without pointing at anyone: listen for the meaning.',
          exf="Au pénc, les mag ñi (anciens) utilisent les léebu pour conseiller sans viser personne : écoute le sens.")),
    (13, act(None, 'Toogal, déglul léebu bi.', 'sit', 'elder', ['stand', 'come', 'water'], '"Toogal, déglul" = sit and listen.', "« Toogal, déglul » = assieds-toi et écoute.")),
    (17, m(None, 'Which word means "wisdom"?', 'Quel mot veut dire « sagesse » ?', 'Xel', ['Xel', 'Ndox', 'Sabar', 'Pénc'])),
])

A = 'wo-k2c2-'
C2 = topic(A, [
    ('Tàccu', 'To clap', 'Applaudir', None, None),
    ('Benn loxo du tàccu', 'One hand cannot clap', 'Une seule main ne peut pas applaudir', '"Du" = does not, cannot.', "« Du » = ne ... pas, ne peut pas."),
    ('Ànd', 'Together, go along with', 'Ensemble, accompagner', None, None),
    ('Doole', 'Strength', 'Force', None, None),
    ('Liggéey', 'Work', 'Travail', None, None),
    ('Dimbali', 'Help', 'Aide', None, None),
], [
    (1, m(None, 'Maam: "Benn loxo du tàccu." What does it say?', 'Maam : « Benn loxo du tàccu. » Que dit-il ?', 'One hand cannot clap',
          ['One hand cannot clap', 'Wash your hands', 'Hands are strong', 'Clap loudly'],
          ['Une seule main ne peut pas applaudir', 'Lave-toi les mains', 'Les mains sont fortes', 'Applaudis fort'],
          talk=talk('elder', 'Benn loxo du tàccu.', False))),
    (5, m(None, 'What does the proverb teach?', 'Que nous apprend ce proverbe ?', 'Together we are strong',
          ['Together we are strong', 'Stay alone', 'Hands are strong', 'Never help others'],
          ['Ensemble nous sommes forts', 'Reste seul', 'Les mains sont fortes', "N'aide jamais les autres"],
          ex='One hand alone makes no sound: we need each other. "Ànd" = together.',
          exf="Une main seule ne fait pas de bruit : nous avons besoin les uns des autres. « Ànd » = ensemble.")),
    (9, m(None, "The whole street helps to fix Maam's roof. Which proverb fits?", "Toute la rue aide à réparer le toit de Maam. Quel proverbe convient ?", 'Benn loxo du tàccu',
          ['Benn loxo du tàccu', 'Taw bi ngi ñëw', 'Dama xiif', 'Amul solo'])),
    (13, act(None, 'Kaay, nanu ànd liggéey.', 'come', 'woman', ['sit', 'stand', 'basket'], '"Nanu ànd liggéey" = let us work together.', "« Nanu ànd liggéey » = travaillons ensemble.")),
    (17, m(None, 'Which word means "together"?', 'Quel mot veut dire « ensemble » ?', 'Ànd', ['Ànd', 'Loxo', 'Doole', 'Sore'])),
])

A = 'wo-k2c3-'
C3 = topic(A, [
    ('Yoon', 'Road, way', 'Route, chemin', None, None),
    ('Laaj', 'To ask', 'Demander', None, None),
    ('Ku', 'Whoever, one who', 'Celui qui', None, None),
    ('Du réer', 'Does not get lost', 'Ne se perd pas', None, None),
    ('Nit', 'Person', 'Personne', None, None),
    ('Ku laaj du réer', 'Whoever asks does not get lost', 'Qui demande ne se perd pas', None, None),
], [
    (1, m(None, 'Maam: "Ku laaj du réer." What does it say?', 'Maam : « Ku laaj du réer. » Que dit-il ?', 'Whoever asks does not get lost',
          ['Whoever asks does not get lost', 'Roads are long', 'Never ask anything', 'Stay at home'],
          ['Qui demande ne se perd pas', 'Les routes sont longues', 'Ne demande jamais rien', 'Reste à la maison'],
          talk=talk('elder', 'Ku laaj du réer.', False))),
    (5, m(None, 'What does the proverb teach?', 'Que nous apprend ce proverbe ?', 'Asking questions is wise',
          ['Asking questions is wise', 'Questions are rude', 'Walk fast', 'Only elders can ask'],
          ['Poser des questions est sage', 'Les questions sont impolies', 'Marche vite', 'Seuls les anciens peuvent demander'])),
    (9, road(None, 'Laaj nga yoon wi? Baax na! Jubal.', 'straight', '"Laaj nga yoon wi" = you asked the way: good! Go straight.', "« Laaj nga yoon wi » = tu as demandé le chemin : bien ! Va tout droit.")),
    (13, m(None, "You don't understand the teacher. Which proverb tells you to ask?", 'Tu ne comprends pas le maître. Quel proverbe te dit de demander ?', 'Ku laaj du réer',
           ['Ku laaj du réer', 'Benn loxo du tàccu', 'Taw bi ngi ñëw', 'Amul solo'])),
    (17, m(None, 'Which word means "road, way"?', 'Quel mot veut dire « route, chemin » ?', 'Yoon', ['Yoon', 'Loxo', 'Kër', 'Pénc'])),
])

A = 'wo-k2c4-'
C4 = topic(A, [
    ('Golo', 'Monkey', 'Singe', None, None),
    ('Ndànk ndànk mooy japp golo ci naay', 'Slowly, slowly catches the monkey in the bush', 'Doucement, doucement, on attrape le singe dans la brousse',
     '"Japp" = catch, "naay" = the bush. Go quietly and patiently and you catch even the clever monkey.',
     "« Japp » = attraper, « naay » = la brousse. Va doucement et patiemment, et tu attrapes même le singe malin."),
    ('Garab', 'Tree, medicine', 'Arbre, remède', None, None),
    ('Nit nittay garabam', 'A person is the remedy of a person', "L'homme est le remède de l'homme", None, None),
    ('Muñal', 'Be patient', 'Sois patient', None, None),
    ('Naay', 'The bush', 'La brousse', None, None),
], [
    (1, m(None, 'Maam: "Ndànk ndànk mooy japp golo ci naay." What does it mean?', "Maam : « Ndànk ndànk mooy japp golo ci naay. » Que veut-il dire ?", 'Patience gets things done',
          ['Patience gets things done', 'Monkeys are fast', 'Walk in the bush', 'Never catch animals'],
          ['La patience vient à bout de tout', 'Les singes sont rapides', 'Marche dans la brousse', "N'attrape jamais d'animaux"],
          talk=talk('elder', 'Ndànk ndànk mooy japp golo ci naay.', False),
          ex='Slowly and quietly you catch even the clever monkey in the bush: be patient (muñal).',
          exf="Doucement et en silence, on attrape même le singe malin dans la brousse : sois patient (muñal).")),
    (5, m(None, 'Maam: "Nit nittay garabam." What does it say?', 'Maam : « Nit nittay garabam. » Que dit-il ?', 'People need each other',
          ['People need each other', 'Trees are medicine', 'Stay away from people', 'Plant a tree'],
          ['Les gens ont besoin les uns des autres', 'Les arbres sont des remèdes', 'Reste loin des gens', 'Plante un arbre'],
          ex='A person is the medicine of another person: we heal and help one another.', exf="L'homme est le remède de l'homme : on se soigne et on s'aide les uns les autres.")),
    (9, act(None, 'Taw bi ngi ñëw! Jëlal pañe bi.', 'basket', 'woman', ['sit', 'come', 'water'], 'The rain is coming: help Awa with her basket.', "La pluie arrive : aide Awa avec son panier.")),
    (13, m(None, 'Moodu saves one coin a day and at last buys a football. Which proverb fits?', 'Moodu met une pièce de côté chaque jour et achète enfin un ballon. Quel proverbe convient ?',
           'Ndànk ndànk mooy japp golo ci naay',
           ['Ndànk ndànk mooy japp golo ci naay', 'Ku laaj du réer', 'Benn loxo du tàccu', 'Taw bi ngi ñëw'])),
    (17, m(None, 'Which word means "monkey"?', 'Quel mot veut dire « singe » ?', 'Golo', ['Golo', 'Garab', 'Yoon', 'Xel'])),
])

C5 = revision('wo-k2c5-', [C1, C2, C3, C4])

C6 = day('wo-k2c6-', [
    (1, m(None, "Night at Maam's. He says \"Déglul léebu yi.\" What will he do?", "La nuit chez Maam. Il dit « Déglul léebu yi. » Que va-t-il faire ?", 'Tell proverbs',
          ['Tell proverbs', 'Sleep', 'Cook', 'Leave'], ['Dire des proverbes', 'Dormir', 'Cuisiner', 'Partir'],
          talk=talk('elder', 'Déglul léebu yi, sama doom.', False))),
    (4, act(None, 'Toogal, déglul.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit and listen.', "Assieds-toi et écoute.")),
    (7, m(None, 'Three friends build a stall together. Which proverb fits?', 'Trois amis construisent un étal ensemble. Quel proverbe convient ?', 'Benn loxo du tàccu',
          ['Benn loxo du tàccu', 'Ku laaj du réer', 'Ndànk ndànk mooy japp golo ci naay', 'Taw bi ngi ñëw'])),
    (10, act(None, 'Indil ndox.', 'water', 'elder', ['basket', 'sit', 'come'], 'Talking makes the elder thirsty.', "Parler donne soif à l'ancien.")),
    (13, m(None, 'You are new in Thiès and ask people the way. Which proverb fits?', 'Tu es nouveau à Thiès et tu demandes le chemin. Quel proverbe convient ?', 'Ku laaj du réer',
           ['Ku laaj du réer', 'Benn loxo du tàccu', 'Ndànk ndànk mooy japp golo ci naay', 'Amul solo'])),
    (16, m(None, 'Awa learns a few new words every day, and now she reads whole books. Which proverb fits?', 'Awa apprend quelques mots chaque jour, et maintenant elle lit des livres entiers. Quel proverbe convient ?',
           'Ndànk ndànk mooy japp golo ci naay',
           ['Ndànk ndànk mooy japp golo ci naay', 'Ku laaj du réer', 'Dama xiif', 'Fan nga jëm'])),
], [C1, C2, C3, C4])

C7 = boss('wo-k2c7-',
          m(None, 'The proverbs test. Maam: "Benn loxo..." Finish it.', "L'épreuve des proverbes. Maam : « Benn loxo... » Termine-le.", 'Benn loxo du tàccu',
            ['Benn loxo du tàccu', 'Benn loxo du réer', 'Benn loxo mooy japp golo', 'Benn loxo ci naay'], talk=talk('elder', 'Benn loxo...', False)),
          m(None, 'Maam: "Am nga xel!" What does he say?', "Maam : « Am nga xel ! » Que dit-il ?", 'You have wisdom!',
            ['You have wisdom!', 'You are late!', 'You are a monkey!', 'You forgot!'], ['Tu as de la sagesse !', 'Tu es en retard !', 'Tu es un singe !', 'Tu as oublié !'],
            ex='"Am nga" = you have, "xel" = mind, wisdom.', exf="« Am nga » = tu as, « xel » = esprit, sagesse.", talk=talk('elder', 'Am nga xel, sama doom!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('wo-k2c-1', 'Léebu: what proverbs are', 'Léebu : ce que sont les proverbes', C1),
      ('wo-k2c-2', 'Benn loxo du tàccu: together we are strong', 'Benn loxo du tàccu : ensemble nous sommes forts', C2),
      ('wo-k2c-3', 'Ku laaj du réer: ask the way', 'Ku laaj du réer : demande le chemin', C3),
      ('wo-k2c-4', 'Ndànk ndànk: patience, and each other', "Ndànk ndànk : la patience, et les autres", C4),
      ('wo-k2c-5', 'Revision: the proverbs chest', 'Révision : le coffre des proverbes', C5),
      ('wo-k2c-6', 'Léebu ci guddi: proverbs at night', 'Léebu ci guddi : des proverbes la nuit', C6),
      ('wo-k2c-7', 'The proverbs test', "L'épreuve des proverbes", C7)]

if __name__ == '__main__':
    lk.write(START, END, 2, {1: S1, 2: S2, 3: S3})
