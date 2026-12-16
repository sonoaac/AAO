"""Hausa stage 2, Gidan Sarki (the Emir's palace): 3 sections x 7 lessons (12/13, notes/hausa-plan.md).
  1 At the palace (welcome + Ranka ya daɗe, please / thanks, sorry: sannu vs yi haƙuri, Sani's kalangu, goro, the fada)
  2 Questions and answers (wane ne / mene ne, ina + crossroads, nawa / yaushe + yam counting, me ya faru / don me / saboda)
  3 Karin magana: proverbs (Rashin sani ya fi dare duhu, Hannu ɗaya ba ya ɗaukar jinka, Haƙuri maganin duniya +
    Sannu sannu ba ta hana zuwa, Zomo ba ya kamuwa daga zaune + Abin da ka shuka shi za ka girba)
Scenes: the palace front (act, scene 'obi'), the crossroads (road), yam counting at the palace (count).
Re-run AFTER hausa_stage1.py:  python art/lessons/hausa_stage2.py   (sources: art/HAUSA_RESEARCH.md; native review)
Hausa "you" is kai / ke / ku: lines spoken to the learner are imperatives, use "ku" (polite plural), or are explained."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('hk', Path(__file__).resolve().parent / 'hausa_kit.py')
hk = importlib.util.module_from_spec(spec); spec.loader.exec_module(hk)
m, ty, talk, road, act = hk.m, hk.ty, hk.talk, hk.road, hk.act
topic, day, revision, boss = hk.topic, hk.day, hk.revision, hk.boss
START, END = '  // >>> stage-2 (art/lessons/hausa_stage2.py)', '  // <<< stage-2'


def count(i, line, n, npc, ex, exf):
    """`npc` asks for n yams in front of the palace; the learner hands them over one by one, then gives."""
    lo = max(1, min(n - 1, 7))
    opts = [str(k) for k in range(lo, lo + 4)]
    who = hk.WHO[npc]
    return m(i, f'{who} asks: "{line}" Give the right number.', f'{who} demande : « {line} » Donne le bon nombre.',
             str(n), opts, opts, str(n), ex, exf, act={'scene': 'obi', 'line': line, 'npc': npc, 'count': 'yam'})


# ══ Section 1: at the palace ════════════════════════════════════════════════════════════════════════════════════
A = 'ha-k2a1-'
A1 = topic(A, [
    ('Fada', 'Palace court', "Cour du palais", '"Fada" = the emir\'s court, where people come to greet him and bring their cases.',
     "« Fada » = la cour de l'émir, où l'on vient le saluer et présenter ses affaires."),
    ('Sarki', 'King, emir', 'Roi, émir', None, None),
    ('Shigo', 'Come in', 'Entre', None, None),
    ('Zauna', 'Sit down', 'Assieds-toi', None, None),
    ('Baƙo', 'Guest, stranger', 'Invité, étranger', None, None),
    ('Maraba', 'Welcome (to a guest)', 'Bienvenue (à un invité)', '"Maraba" = welcome: said to a guest who has arrived.', "« Maraba » = bienvenue : à un invité qui arrive."),
    ('Ranka ya daɗe', 'May your life be long', 'Longue vie à toi', '"Ranka ya daɗe" = may your life be long: how you greet an emir, a chief or an important man.',
     "« Ranka ya daɗe » = que ta vie soit longue : la salutation pour un émir, un chef ou un homme important."),
], [
    (1, m(None, 'Amina meets you at the palace gate. What does she say?', "Amina t'accueille à la porte du palais. Que dit-elle ?",
          'Welcome to the palace', ['Welcome to the palace', 'Goodbye, my friend', 'Where is the market?', 'Sit down'],
          ['Bienvenue au palais', 'Au revoir, mon ami', 'Où est le marché ?', 'Assieds-toi'],
          ex='"Barka da zuwa Gidan Sarki" = welcome to the palace. Gidan Sarki = the house of the Sarki (emir): in Kano it is Gidan Rumfa.',
          exf="« Barka da zuwa Gidan Sarki » = bienvenue au palais. Gidan Sarki = la maison du Sarki (l'émir) : à Kano, c'est Gidan Rumfa.",
          talk=talk('woman', 'Barka da zuwa Gidan Sarki!', True, 'Na gode!'))),
    (4, act(None, 'Shigo. Zauna.', 'sit', 'woman', ['stand', 'come', 'water'], 'Amina lets you in and asks you to sit: shigo = come in, zauna = sit.',
            "Amina te fait entrer et te demande de t'asseoir : shigo = entre, zauna = assieds-toi.")),
    (8, m(None, 'Who lives in the Gidan Sarki?', 'Qui habite le Gidan Sarki ?', 'The emir', ['The emir', 'The market women', 'The school teacher', 'Nobody'],
          ["L'émir", 'Les commerçantes', "L'instituteur", 'Personne'])),
    (11, m(None, 'Malam Garba welcomes you to the fada. What do you answer?', 'Malam Garba te reçoit à la fada. Que réponds-tu ?', 'Na gode, ranka ya daɗe',
           ['Na gode, ranka ya daɗe', 'Sai an jima', 'Ba komai', 'Sai da safe'],
           ex='At the palace, thank a man of rank with "Na gode" + "ranka ya daɗe" (may your life be long).',
           exf="Au palais, on remercie un homme de rang avec « Na gode » + « ranka ya daɗe » (longue vie à toi).",
           talk=talk('elder', 'Maraba da baƙo!', True, 'Madalla!'))),
    (14, act(None, 'Zo nan, ɗana.', 'come', 'elder', ['sit', 'stand', 'kola'], 'Malam Garba calls you to him.', "Malam Garba t'appelle.", seated=True)),
    (17, act(None, 'Don Allah, kawo wa baƙo ruwa.', 'water', 'elder', ['sit', 'come', 'kola'],
             'Water for the guest: the first thing a Hausa host offers. "Kawo wa baƙo" = bring (to) the guest.',
             "De l'eau pour l'invité : la première chose qu'on offre. « Kawo wa baƙo » = apporte à l'invité.")),
])

A = 'ha-k2a2-'
A2 = topic(A, [
    ('Don Allah', 'Please', "S'il te plaît", None, None),
    ('Na gode sosai', 'Thank you very much', 'Merci beaucoup', '"Sosai" = very much, a lot.', "« Sosai » = beaucoup."),
    ('Ba komai', "You're welcome", 'De rien', '"Ba komai" = it is nothing: the answer to Na gode.', "« Ba komai » = ce n'est rien : la réponse à Na gode."),
    ('Ba ni', 'Give me', 'Donne-moi', None, None),
    ('Karɓa', 'Take it', 'Prends', None, None),
    ('Doya', 'Yam', 'Igname', None, None),
    ('Ruwa', 'Water', 'Eau', None, None),
], [
    (2, act(None, 'Don Allah, kawo ruwa.', 'water', 'ugo', ['kola', 'giveyam', 'sit'], '"Kawo ruwa" = bring water.', "« Kawo ruwa » = apporte de l'eau.")),
    (5, act(None, 'Don Allah, kawo doya.', 'giveyam', 'ugo', ['water', 'yam', 'dance'], '"Doya" = yam. Kawo = bring.', "« Doya » = igname. Kawo = apporter.")),
    (8, m(None, 'Musa thanks you: "Na gode sosai!" What do you answer?', 'Musa te remercie : « Na gode sosai ! » Que réponds-tu ?', 'Ba komai',
          ['Ba komai', 'Yi haƙuri', 'Sai an jima', 'Don Allah'], talk=talk('ugo', 'Na gode sosai!', True, 'Madalla!'))),
    (11, act(None, 'Ga doya. Karɓa.', 'yam', 'ugo', ['giveyam', 'water', 'basket'], '"Ga" = here is, "karɓa" = take (it is offered to you).',
             "« Ga » = voici, « karɓa » = prends (on te l'offre).", held=['yam'])),
    (14, m(None, 'Which words make a request polite?', 'Quels mots rendent une demande polie ?', 'Don Allah', ['Don Allah', 'Yi haƙuri', "A'a", 'Ee'])),
    (18, ty(None, 'Answer Malam Garba\'s "Na gode": you are welcome.', "Réponds au « Na gode » de Malam Garba : de rien.", 'Ba komai',
            talk=talk('elder', 'Na gode, ɗana.', False, 'Madalla!'))),
])

A = 'ha-k2a3-'
A3 = topic(A, [
    ('Yi haƙuri', 'Sorry (my fault)', 'Pardon (ma faute)', '"Yi haƙuri" = have patience: sorry when YOU did something wrong.',
     "« Yi haƙuri » = aie de la patience : pardon quand c'est TOI qui as mal fait."),
    ('Faɗi', 'Fall', 'Tomber', None, None),
    ('Kwando', 'Basket', 'Panier', None, None),
    ('Ƙafa', 'Foot, leg', 'Pied, jambe', None, None),
    ('Lemu', 'Orange', 'Orange', None, None),
    ('Na gaji', 'I am tired', 'Je suis fatigué', '"Na gaji" = I got tired: I am tired.', "« Na gaji » = je me suis fatigué : je suis fatigué."),
], [
    (1, m(None, 'Amina trips and her basket falls. What do you say to her?', 'Amina trébuche et son panier tombe. Que lui dis-tu ?', 'Sannu',
          ['Sannu', 'Na gode', 'Maraba', 'Sai gobe'],
          ex='"Sannu" is hello, AND "sorry for your trouble" to someone who fell, works hard or is ill.',
          exf="« Sannu » veut dire bonjour, ET « désolé pour toi » à quelqu'un qui tombe, travaille dur ou est malade.",
          talk=talk('woman', 'Kwandona ya faɗi!', False, 'Na gode!'))),
    (4, act(None, 'Don Allah, ɗauki kwandona.', 'basket', 'woman', ['sit', 'water', 'kola'], 'Help her: pick up the basket.', "Aide-la : ramasse le panier.")),
    (8, m(None, "You step on Malam Garba's foot. What do you say?", 'Tu marches sur le pied de Malam Garba. Que dis-tu ?', 'Yi haƙuri, Malam',
          ['Yi haƙuri, Malam', 'Sannu da zuwa', 'Na gode', 'Ba komai'],
          ex='It was YOUR fault: "Yi haƙuri" (have patience, forgive me). "Sannu" is for someone else\'s trouble.',
          exf="C'est TA faute : « Yi haƙuri » (pardonne-moi). « Sannu » est pour le malheur des autres.")),
    (11, m(None, 'Malam Garba smiles and answers. What does he mean?', 'Malam Garba sourit et répond. Que veut-il dire ?', "It's nothing",
           ["It's nothing", 'Go away', 'Thank you', 'Come here'], ["Ce n'est rien", "Va-t'en", 'Merci', 'Viens ici'],
           talk=talk('elder', 'Ba komai, ɗana.', False, 'Madalla!'))),
    (15, m(None, 'Musa comes back tired from the farm. What do you tell him?', 'Musa rentre fatigué de la ferme. Que lui dis-tu ?', 'Sannu da aiki!',
           ['Sannu da aiki!', 'Yi haƙuri!', 'Ba komai!', 'Sai an jima!'], talk=talk('ugo', 'Na dawo. Na gaji!', False, 'Yauwa, na gode!'),
           ex='"Na gaji" = I am tired. "Sannu da aiki" = well done for the work: kind words for a tired worker.',
           exf="« Na gaji » = je suis fatigué. « Sannu da aiki » = bravo pour le travail : des mots gentils pour qui est fatigué.")),
])

A = 'ha-k2a4-'
A4 = topic(A, [
    ('Ganga', 'Drum', 'Tambour', None, None),
    ('Kalangu', 'Talking drum', 'Tambour parlant', '"Kalangu" = the hourglass talking drum: squeezing its strings changes the note.',
     "« Kalangu » = le tambour d'aisselle en sablier : serrer les cordes change la note."),
    ('Rawa', 'Dance', 'Danse', None, None),
    ('Kiɗa', 'Drumming, music', 'Musique, rythme', None, None),
    ('Tsaya', 'Stop, wait', 'Arrête, attends', None, None),
    ('Tashi', 'Stand up', 'Lève-toi', None, None),
    ('Tare', 'Together', 'Ensemble', None, None),
], [
    (1, m(None, 'Sani arrives with his kalangu. What does he say?', 'Sani arrive avec son kalangu. Que dit-il ?', "Let's dance!",
          ["Let's dance!", "Let's eat!", "Let's sleep!", "Let's go home!"], ['Dansons !', 'Mangeons !', 'Dormons !', 'Rentrons !'],
          ex='"Mu yi rawa" = let us dance. His kalangu is a talking drum: it copies the high and low tones of Hausa words.',
          exf="« Mu yi rawa » = dansons. Son kalangu est un tambour parlant : il imite les tons hauts et bas du haoussa.",
          talk=talk('obinna', 'Mu yi rawa!', True, 'Madalla!'))),
    (4, act(None, 'Tashi!', 'stand', 'obinna', ['sit', 'left', 'water'], '"Tashi" = stand up.', "« Tashi » = lève-toi.", seated=True)),
    (7, act(None, 'Zo nan!', 'come', 'obinna', ['sit', 'right', 'kola'], '"Zo nan" = come here.', "« Zo nan » = viens ici.")),
    (10, act(None, 'Yi dama!', 'right', 'obinna', ['left', 'sit', 'water'], '"Yi dama" = go (to the) right.', "« Yi dama » = va à droite.")),
    (13, act(None, 'Yi hagu!', 'left', 'obinna', ['right', 'sit', 'kola'], '"Yi hagu" = go (to the) left.', "« Yi hagu » = va à gauche.")),
    (16, act(None, 'Yi rawa!', 'dance', 'obinna', ['sit', 'left', 'right'], '"Yi rawa" = dance!', "« Yi rawa » = danse !")),
    (19, act(None, 'Madalla! Zauna yanzu.', 'sit', 'obinna', ['stand', 'dance', 'water'], '"Yanzu" = now.', "« Yanzu » = maintenant.")),
])

A5 = revision('ha-k2a5-', [A1, A2, A3, A4])

A = 'ha-k2a6-'
A6 = topic(A, [
    ('Goro', 'Kola nut', 'Noix de kola', '"Goro" = kola nut: given as a gift of welcome and respect, at weddings and naming days too.',
     "« Goro » = noix de kola : un cadeau de bienvenue et de respect, aussi aux mariages et aux baptêmes."),
    ('Raba', 'Share', 'Partager', None, None),
    ("Addu'a", 'Prayer', 'Prière', None, None),
    ('Amin', 'Amen', 'Amen', '"Amin" answers a prayer or a blessing: so be it.', "« Amin » répond à une prière ou une bénédiction : ainsi soit-il."),
    ('Albarka', 'Blessing', 'Bénédiction', None, None),
    ('Dattijo', 'Elder', 'Ancien', None, None),
], [
    (1, act(None, 'Don Allah, kawo goro.', 'kola', 'elder', ['water', 'sit', 'come'], 'Malam Garba asks for the kola.', "Malam Garba demande la kola.")),
    (4, m(None, 'Why does Malam Garba give kola to his guests?', 'Pourquoi Malam Garba donne-t-il de la kola à ses invités ?', 'To welcome them',
          ['To welcome them', 'To sell it', 'To plant it', 'To throw it away'], ['Pour les accueillir', 'Pour la vendre', 'Pour la planter', 'Pour la jeter'])),
    (7, m(None, 'Malam Garba prays: "Allah ya ba mu lafiya." What do you answer?', 'Malam Garba prie : « Allah ya ba mu lafiya. » Que réponds-tu ?', 'Amin!',
          ['Amin!', "A'a!", 'Yi haƙuri!', 'Sai an jima!'], ex='"Allah ya ba mu lafiya" = may God give us health. You answer "Amin!" = so be it.',
          exf="« Allah ya ba mu lafiya » = que Dieu nous donne la santé. On répond « Amin ! » = ainsi soit-il.",
          talk=talk('elder', 'Allah ya ba mu lafiya.', False, 'Amin!'))),
    (10, act(None, 'Zauna, mu raba goro.', 'sit', 'woman', ['stand', 'come', 'water'], '"Mu raba goro" = let us share the kola.', "« Mu raba goro » = partageons la kola.")),
    (13, m(None, 'At a Hausa wedding the families share goro. What does it show?', 'À un mariage haoussa, les familles partagent le goro. Que montre-t-il ?',
           'Respect and friendship', ['Respect and friendship', 'That it is time to sleep', 'That the food is ready', 'Anger'],
           ['Le respect et l\'amitié', "Qu'il est l'heure de dormir", 'Que le repas est prêt', 'La colère'],
           ex='Kola (goro) goes with greetings, weddings and naming days: a small gift that says respect.',
           exf="La kola (goro) accompagne salutations, mariages et baptêmes : un petit cadeau qui dit le respect.")),
    (17, ty(None, 'Malam Garba blesses you. Answer him: amen.', 'Malam Garba te bénit. Réponds-lui : amen.', 'Amin',
            talk=talk('elder', 'Allah ya sa albarka.', False, 'Amin!'),
            ex='"Allah ya sa albarka" = may God put a blessing (on it).', exf="« Allah ya sa albarka » = que Dieu y mette sa bénédiction.")),
])

A7 = boss('ha-k2a7-',
          m(None, "The emir's court (fada). A chief turns to you. What do you say first?", "La cour de l'émir (fada). Un chef se tourne vers toi. Que dis-tu d'abord ?",
            'Ranka ya daɗe', ['Ranka ya daɗe', 'Ba komai', 'Karɓa', 'Sai gobe'], ex='To a man of rank at the fada: "Ranka ya daɗe", may your life be long.',
            exf="À un homme de rang à la fada : « Ranka ya daɗe », longue vie à toi.", talk=talk('elder', 'Shigo, ɗana!', True, 'Madalla!')),
          m(None, 'The elders are pleased. What is "ladabi"?', "Les anciens sont contents. Qu'est-ce que « ladabi » ?", 'Good manners, politeness',
            ['Good manners, politeness', 'Rudeness', 'A king', 'A guest'], ['Les bonnes manières, la politesse', "L'impolitesse", 'Un roi', 'Un invité'],
            ex='"Mai ladabi" = a person with good manners: the title of this stage! (a girl: "mai ladabi" too)',
            exf="« Mai ladabi » = une personne bien élevée : le titre de cette étape ! (une fille aussi : « mai ladabi »)",
            talk=talk('elder', 'Madalla! Kai mai ladabi ne!', True)),
          [A1, A2, A3, A6], A4)

S1 = [('ha-k2a-1', 'Barka da zuwa Gidan Sarki: welcome to the palace', 'Barka da zuwa Gidan Sarki : bienvenue au palais', A1),
      ('ha-k2a-2', 'Don Allah da Na gode: please and thank you', "Don Allah da Na gode : s'il te plaît et merci", A2),
      ('ha-k2a-3', 'Sannu da Yi haƙuri: saying sorry', 'Sannu da Yi haƙuri : dire pardon', A3),
      ('ha-k2a-4', "Kalangun Sani: Sani's drum", 'Kalangun Sani : le tambour de Sani', A4),
      ('ha-k2a-5', 'Revision: the palace chest', 'Révision : le coffre du palais', A5),
      ('ha-k2a-6', 'Goro: the kola nut', 'Goro : la noix de kola', A6),
      ('ha-k2a-7', "A fadar Sarki: the emir's court", "A fadar Sarki : la cour de l'émir", A7)]

# ══ Section 2: questions and answers ════════════════════════════════════════════════════════════════════════════
A = 'ha-k2b1-'
B1 = topic(A, [
    ('Wane ne?', 'Who is it?', "Qui est-ce ?", '"Wane ne?" = who is it? (for a woman: "Wace ce?")', "« Wane ne ? » = qui est-ce ? (pour une femme : « Wace ce ? »)"),
    ('Mene ne?', 'What is it?', "Qu'est-ce que c'est ?", None, None),
    ('Mene ne wannan?', 'What is this?', "Qu'est-ce que c'est que ça ?", '"Wannan" = this.', "« Wannan » = ceci."),
    ('Ni ne', 'It is me', "C'est moi", None, None),
    ('Mutum', 'Person', 'Personne', None, None),
    ('Ƙanena', 'My younger brother', 'Mon petit frère', None, None),
    ('Abokina', 'My friend', 'Mon ami', None, None),
], [
    (1, m(None, 'Someone knocks at the palace door. What does Malam Garba ask?', 'On frappe à la porte du palais. Que demande Malam Garba ?', 'Who is it?',
          ['Who is it?', 'What is this?', 'Where are you?', 'Why?'], ["Qui est-ce ?", "Qu'est-ce que c'est ?", 'Où es-tu ?', 'Pourquoi ?'],
          talk=talk('elder', 'Wane ne?', False, 'Shigo!'))),
    (4, ty(None, 'Answer Malam Garba: it is you (write "It is me").', "Réponds à Malam Garba : c'est toi (écris « C'est moi »).", 'Ni ne',
           '"Ni" = me, "ne" = it is.', "« Ni » = moi, « ne » = c'est.")),
    (7, m(None, 'Amina points at the kola. What is she asking?', 'Amina montre la kola. Que demande-t-elle ?', 'What is this?',
          ['What is this?', 'Who is it?', 'Where is it?', 'How many?'], ["Qu'est-ce que c'est que ça ?", "Qui est-ce ?", 'Où est-ce ?', 'Combien ?'],
          talk=talk('woman', 'Mene ne wannan?', False, 'Goro ne!'))),
    (10, m(None, 'What is the answer to "Mene ne wannan?" about the kola?', 'Quelle est la réponse à « Mene ne wannan ? » pour la kola ?', 'Goro ne',
           ['Goro ne', 'Amina ce', 'Sai an jima', 'Ba komai'], ex='"Goro ne" = it is kola. "ne" after a man\'s or a thing\'s name, "ce" after a woman\'s.',
           exf="« Goro ne » = c'est de la kola. « ne » après un nom masculin, « ce » après un nom féminin.")),
    (13, m(None, 'Musa shows you a boy: "Wane ne wannan?" What does Musa answer himself?', 'Musa te montre un garçon : « Wane ne wannan ? » Que répond Musa ?',
           'This is my younger brother', ['This is my younger brother', 'This is my father', 'This is the emir', 'This is a guest'],
           ['Voici mon petit frère', 'Voici mon père', "Voici l'émir", 'Voici un invité'], talk=talk('ugo', 'Ƙanena ne.', False, 'Sannu!'))),
    (16, act(None, 'Mene ne wannan? Kawo shi.', 'kola', 'elder', ['water', 'sit', 'come'], '"Kawo shi" = bring it.', "« Kawo shi » = apporte-le.")),
])

A = 'ha-k2b2-'
B2 = topic(A, [
    ('Ina?', 'Where?', 'Où ?', None, None),
    ('Nan', 'Here', 'Ici', None, None),
    ('Can', 'There', 'Là-bas', None, None),
    ('Yana can', 'It is over there', "C'est là-bas", '"Yana can" = he / it is over there (for a woman or a feminine thing: "tana can").',
     "« Yana can » = il est là-bas (au féminin : « tana can »)."),
    ('Hanya', 'Road, way', 'Route, chemin', None, None),
    ('Kusa', 'Near', 'Près', None, None),
    ('Nesa', 'Far', 'Loin', None, None),
], [
    (2, road(None, 'Kasuwa tana gaba. Ka wuce!', 'straight', 'The market is straight ahead: "tana gaba" = it is in front.', "Le marché est tout droit : « tana gaba » = il est devant.")),
    (5, m(None, 'Musa asks "Ina makaranta take?" What does he want?', 'Musa demande « Ina makaranta take ? » Que veut-il ?', 'The way to school',
          ['The way to school', 'The way home', 'Some water', 'The time'], ["Le chemin de l'école", 'Le chemin de la maison', "De l'eau", "L'heure"],
          talk=talk('ugo', 'Ina makaranta take?'))),
    (8, road(None, 'Makaranta tana dama.', 'right', 'The school is on the right.', "L'école est à droite.")),
    (11, road(None, 'Gida yana hagu.', 'left', 'Home is on the left: "gida" takes "yana" (masculine).', "La maison est à gauche : « gida » prend « yana » (masculin).")),
    (14, m(None, 'Amina asks where Malam Garba is. The answer is "Yana can". Where is he?', 'Amina demande où est Malam Garba. Réponse : « Yana can ». Où est-il ?',
           'Over there', ['Over there', 'Here', 'At school', 'Nowhere'], ['Là-bas', 'Ici', "À l'école", 'Nulle part'])),
    (17, road(None, "A'a! Ka koma baya.", 'back', '"Ka koma baya" = go back.', "« Ka koma baya » = reviens en arrière.")),
])

A = 'ha-k2b3-'
B3 = topic(A, [
    ('Nawa?', 'How many?', 'Combien ?', None, None),
    ('Yaushe?', 'When?', 'Quand ?', None, None),
    ('Ɗaya', 'One', 'Un', None, None),
    ('Biyu', 'Two', 'Deux', None, None),
    ('Uku', 'Three', 'Trois', None, None),
    ('Huɗu', 'Four', 'Quatre', None, None),
    ('Biyar', 'Five', 'Cinq', None, None),
], [
    (2, count(None, 'Ba ni doya ɗaya.', 1, 'elder', '"Ɗaya" = one: doya ɗaya = one yam. The number comes AFTER the thing.',
              "« Ɗaya » = un : doya ɗaya = une igname. Le nombre vient APRÈS la chose.")),
    (5, count(None, 'Ba ni doya biyu.', 2, 'woman', 'Doya biyu = two yams.', "Doya biyu = deux ignames.")),
    (8, count(None, 'Doya uku, don Allah.', 3, 'ugo', 'Doya uku = three yams.', "Doya uku = trois ignames.")),
    (11, m(None, 'Malam Garba asks "Yaushe za ku dawo?" What does he want to know?', 'Malam Garba demande « Yaushe za ku dawo ? » Que veut-il savoir ?',
           'When you will come back', ['When you will come back', 'Where you live', 'How many yams', 'Who you are'],
           ['Quand vous reviendrez', 'Où tu habites', "Combien d'ignames", 'Qui tu es'], talk=talk('elder', 'Yaushe za ku dawo?', False, 'Madalla!'),
           ex='"Yaushe" = when, "za ku dawo" = you (polite) will come back.', exf="« Yaushe » = quand, « za ku dawo » = vous reviendrez.")),
    (14, count(None, 'Ina son doya huɗu.', 4, 'elder', '"Ina son" = I want. Doya huɗu = four yams.', "« Ina son » = je veux. Doya huɗu = quatre ignames.")),
    (17, ty(None, 'Answer Malam Garba: you will come back tomorrow. Type "tomorrow".', 'Réponds à Malam Garba : tu reviendras demain. Écris « demain ».', 'Gobe')),
])

A = 'ha-k2b4-'
B4 = topic(A, [
    ('Me ya faru?', 'What happened?', "Qu'est-ce qui s'est passé ?", '"Me ya faru?" = what has happened? = what is wrong?',
     "« Me ya faru ? » = qu'est-ce qui est arrivé ? = qu'est-ce qui ne va pas ?"),
    ('Don me?', 'Why?', 'Pourquoi ?', '"Don me?" = for what? = why?', "« Don me ? » = pour quoi ? = pourquoi ?"),
    ('Saboda', 'Because', 'Parce que', None, None),
    ('Ina jin yunwa', 'I am hungry', "J'ai faim", '"Ina jin yunwa" = I am feeling hunger: I am hungry.', "« Ina jin yunwa » = je sens la faim : j'ai faim."),
    ('Ina jin ƙishirwa', 'I am thirsty', "J'ai soif", None, None),
    ('Ina so', 'I want', 'Je veux', None, None),
], [
    (2, m(None, 'Amina looks sad. What do you ask her?', "Amina a l'air triste. Que lui demandes-tu ?", 'Me ya faru?',
          ['Me ya faru?', 'Wane ne?', 'Nawa?', 'Ina?'], talk=talk('woman', 'Na gaji...', False, 'Na gode!'))),
    (5, act(None, 'Ina jin ƙishirwa. Kawo ruwa.', 'water', 'woman', ['kola', 'sit', 'come'], 'She is thirsty: bring water.', "Elle a soif : apporte de l'eau.")),
    (8, m(None, 'Musa: "Ina so in ci abinci saboda ina jin yunwa." Why does he want to eat?', 'Musa : « Ina so in ci abinci saboda ina jin yunwa. » Pourquoi veut-il manger ?',
          'Because he is hungry', ['Because he is hungry', 'Because he is tired', 'Because it is late', 'Because he is cold'],
          ["Parce qu'il a faim", "Parce qu'il est fatigué", "Parce qu'il est tard", "Parce qu'il a froid"],
          talk=talk('ugo', 'Ina so in ci abinci saboda ina jin yunwa.'), ex='"In ci abinci" = that I eat food.', exf="« In ci abinci » = que je mange.")),
    (11, act(None, 'Kun gaji? Ku zauna.', 'sit', 'elder', ['stand', 'come', 'water'], '"Kun gaji?" = are you (all) tired? Then sit. "Ku" = you, polite.',
             "« Kun gaji ? » = vous êtes fatigués ? Alors asseyez-vous. « Ku » = vous, poli.")),
    (15, act(None, 'Ina jin yunwa. Kawo doya.', 'giveyam', 'ugo', ['water', 'kola', 'sit'], 'He is hungry: bring the yam.', "Il a faim : apporte l'igname.")),
])

B5 = revision('ha-k2b5-', [B1, B2, B3, B4])

B6 = day('ha-k2b6-', [
    (1, m(None, 'You knock at the palace. "Wane ne?" What do you answer?', 'Tu frappes au palais. « Wane ne ? » Que réponds-tu ?', 'Ni ne',
          ['Ni ne', 'Yana can', 'Nawa?', 'Me ya faru?'], talk=talk('elder', 'Wane ne?', False, 'Shigo!'))),
    (4, act(None, 'Zo nan. Mene ne wannan?', 'come', 'elder', ['sit', 'water', 'kola'], 'Go to Malam Garba.', "Va vers Malam Garba.")),
    (7, count(None, 'Kawo doya biyu.', 2, 'woman', 'Two yams.', "Deux ignames.")),
    (10, road(None, 'Kasuwa tana gaba. Ka wuce!', 'straight', 'Market: straight on.', "Le marché : tout droit.")),
    (13, act(None, 'Ina jin ƙishirwa! Kawo ruwa.', 'water', 'ugo', ['kola', 'sit', 'come'], 'Musa is thirsty.', "Musa a soif.")),
    (16, count(None, 'Ina son doya uku.', 3, 'elder', 'Three yams for Malam Garba.', "Trois ignames pour Malam Garba.")),
    (19, m(None, 'Evening. Sani asks "Yaushe za mu yi rawa?" What is he asking?', 'Le soir. Sani demande « Yaushe za mu yi rawa ? » Que demande-t-il ?',
           'When we will dance', ['When we will dance', 'Where the drum is', 'Who will dance', 'Why we dance'],
           ['Quand on dansera', 'Où est le tambour', 'Qui va danser', 'Pourquoi on danse'], talk=talk('obinna', 'Yaushe za mu yi rawa?'))),
], [B1, B2, B3, B4])

B7 = boss('ha-k2b7-',
          m(None, 'Malam Garba\'s question test. He points at the kola: "Mene ne wannan?"', "L'épreuve des questions. Malam Garba montre la kola : « Mene ne wannan ? »",
            'Goro ne', ['Goro ne', 'Wane ne', 'Yana can', 'Ni ne'], talk=talk('elder', 'Mene ne wannan?', False, 'Madalla!')),
          m(None, 'Malam Garba is proud. What does "Ka iya tambaya" mean?', 'Malam Garba est fier. Que veut dire « Ka iya tambaya » ?', 'You know how to ask questions',
            ['You know how to ask questions', 'You ask too much', 'You know the emir', 'You must go home'],
            ['Tu sais poser des questions', 'Tu demandes trop', "Tu connais l'émir", 'Tu dois rentrer'],
            ex='"Tambaya" = question, "ka iya" = you can, you know how.', exf="« Tambaya » = question, « ka iya » = tu sais.",
            talk=talk('elder', 'Ka iya tambaya, ɗana!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('ha-k2b-1', 'Wane ne? Mene ne? Who and what', "Wane ne ? Mene ne ? Qui et quoi", B1),
      ('ha-k2b-2', 'Ina? Where', 'Ina ? Où', B2),
      ('ha-k2b-3', 'Yaushe? Nawa? When and how many', 'Yaushe ? Nawa ? Quand et combien', B3),
      ('ha-k2b-4', 'Don me? Why and because', 'Don me ? Pourquoi et parce que', B4),
      ('ha-k2b-5', 'Revision: the question chest', 'Révision : le coffre des questions', B5),
      ('ha-k2b-6', 'Tambayoyi a Gidan Sarki: questions at the palace', 'Tambayoyi a Gidan Sarki : questions au palais', B6),
      ('ha-k2b-7', "Jarrabawar tambaya: the question test", "Jarrabawar tambaya : l'épreuve des questions", B7)]

# ══ Section 3: karin magana, proverbs ═══════════════════════════════════════════════════════════════════════════
A = 'ha-k2c1-'
C1 = topic(A, [
    ('Karin magana', 'Proverb', 'Proverbe', '"Karin magana" = a proverb: a few words that carry a lot of meaning.',
     "« Karin magana » = un proverbe : peu de mots qui portent beaucoup de sens."),
    ('Magana', 'Speech, talk', 'Parole', None, None),
    ('Hikima', 'Wisdom', 'Sagesse', None, None),
    ("Ma'ana", 'Meaning', 'Sens', None, None),
    ('Sani', 'Knowing, knowledge', 'Savoir', '"Sani" = knowing (it is also a boy\'s name, like our drummer).', "« Sani » = le savoir (c'est aussi un prénom, comme notre tambourineur)."),
    ('Duhu', 'Darkness', 'Obscurité', None, None),
], [
    (1, m(None, 'Malam Garba says: "Rashin sani ya fi dare duhu." What is darker than night?', 'Malam Garba dit : « Rashin sani ya fi dare duhu. » Qu\'est-ce qui est plus sombre que la nuit ?',
          'Not knowing', ['Not knowing', 'The palace', 'The drum', 'The market'], ['Ne pas savoir', 'Le palais', 'Le tambour', 'Le marché'],
          ex='"Rashin sani" = lack of knowing, "ya fi dare duhu" = is darker than night: so keep learning!',
          exf="« Rashin sani » = le manque de savoir, « ya fi dare duhu » = est plus sombre que la nuit : alors continue d'apprendre !",
          talk=talk('elder', 'Rashin sani ya fi dare duhu.', False, 'Madalla!'))),
    (5, m(None, 'What is a "karin magana"?', "Qu'est-ce qu'une « karin magana » ?", 'A proverb', ['A proverb', 'A drum', 'A song for babies', 'A kind of food'],
          ['Un proverbe', 'Un tambour', 'Une berceuse', 'Une sorte de plat'],
          ex='Hausa speakers use karin magana all the time: in talk, in songs, on the back of lorries.',
          exf="Les Haoussas utilisent les karin magana tout le temps : en parlant, dans les chansons, à l'arrière des camions.")),
    (9, m(None, 'Who uses proverbs the most at the palace?', 'Qui utilise le plus les proverbes au palais ?', 'The elders', ['The elders', 'Babies', 'Animals', 'Nobody'],
          ['Les anciens', 'Les bébés', 'Les animaux', 'Personne'],
          ex='Proverbs show hikima (wisdom): the elders teach with them, and a young person listens.',
          exf="Les proverbes montrent la hikima (sagesse) : les anciens enseignent avec, les jeunes écoutent.")),
    (13, act(None, 'Zauna, mu yi magana.', 'sit', 'elder', ['stand', 'come', 'water'], '"Mu yi magana" = let us talk.', "« Mu yi magana » = parlons.")),
    (17, m(None, 'What does "ma\'ana" mean when Amina asks about a proverb?', "Que veut dire « ma'ana » quand Amina pose une question sur un proverbe ?", 'meaning',
           ['meaning', 'horse', 'king', 'drum'], ['sens', 'cheval', 'roi', 'tambour'])),
])

A = 'ha-k2c2-'
C2 = topic(A, [
    ('Hannu', 'Hand', 'Main', None, None),
    ('Jinka', 'Thatch roof', 'Toit de chaume', '"Jinka" = a thatch roof (or a big bundle of thatch).', "« Jinka » = un toit de chaume (ou une grosse botte de chaume)."),
    ('Haɗin kai', 'Unity', 'Unité', '"Haɗin kai" = joining heads: unity.', "« Haɗin kai » = joindre les têtes : l'unité."),
    ('Ƙarfi', 'Strength', 'Force', None, None),
    ('Ɗauka', 'Lift, carry', 'Soulever, porter', None, None),
    ('Tare', 'Together', 'Ensemble', None, None),
], [
    (1, m(None, 'Sani says: "Hannu ɗaya ba ya ɗaukar jinka." What is it about?', 'Sani dit : « Hannu ɗaya ba ya ɗaukar jinka. » De quoi parle-t-il ?',
          'Unity: together we are strong', ['Unity: together we are strong', 'Washing your hands', 'Beating a drum', 'Counting fingers'],
          ["L'unité : ensemble on est forts", 'Se laver les mains', 'Battre le tambour', 'Compter ses doigts'],
          ex='"One hand can\'t lift a thatch roof": it takes many people. Unity is strength (haɗin kai).',
          exf="« Une seule main ne soulève pas un toit de chaume » : il faut beaucoup de monde. L'union fait la force (haɗin kai).",
          talk=talk('obinna', 'Hannu ɗaya ba ya ɗaukar jinka!', True, 'Madalla!'))),
    (5, m(None, 'In the proverb, what is the one hand like?', 'Dans le proverbe, à quoi ressemble la main seule ?', 'One person working alone',
          ['One person working alone', 'A drum', 'A king', 'A yam'], ['Une personne qui travaille seule', 'Un tambour', 'Un roi', 'Une igname'])),
    (9, act(None, 'Mu yi rawa tare!', 'dance', 'obinna', ['sit', 'left', 'right'], '"Tare" = together: dance together.', "« Tare » = ensemble : dansez ensemble.")),
    (13, m(None, 'Amina and Musa carry the big basket together. Which proverb fits?', 'Amina et Musa portent le gros panier ensemble. Quel proverbe convient ?',
           'Hannu ɗaya ba ya ɗaukar jinka', ['Hannu ɗaya ba ya ɗaukar jinka', 'Rashin sani ya fi dare duhu', 'Sai an jima', 'Ba komai'])),
    (17, act(None, 'Ɗauki kwando, mu ɗauka tare.', 'basket', 'woman', ['sit', 'water', 'come'], 'Carry it together.', "Portez-le ensemble.")),
])

A = 'ha-k2c3-'
C3 = topic(A, [
    ('Haƙuri', 'Patience', 'Patience', None, None),
    ('Magani', 'Medicine, cure', 'Remède', None, None),
    ('Duniya', 'World', 'Monde', None, None),
    ('Hali', 'Character', 'Caractère', None, None),
    ('Kirki', 'Goodness, kindness', 'Bonté', None, None),
    ('Girman kai', 'Pride, arrogance', 'Orgueil', '"Girman kai" = bigness of head: arrogance.', "« Girman kai » = grosseur de tête : l'orgueil."),
], [
    (1, m(None, 'Amina\'s grandmother says "Haƙuri maganin duniya." What does it mean?', 'La grand-mère d\'Amina dit « Haƙuri maganin duniya. » Que veut dire ce proverbe ?',
          'Patience is the cure for everything', ['Patience is the cure for everything', 'Medicine is expensive', 'The world is big', 'Talk is cheap'],
          ['La patience guérit tout', 'Les remèdes coûtent cher', 'Le monde est grand', 'Les paroles ne coûtent rien'],
          ex='"Haƙuri" = patience, "maganin duniya" = the medicine of the world: patience cures the world\'s troubles.',
          exf="« Haƙuri » = patience, « maganin duniya » = le remède du monde : la patience guérit les soucis du monde.",
          talk=talk('woman', 'Haƙuri maganin duniya!', False, 'Gaskiya ne!'))),
    (5, m(None, 'Malam Garba says "Sannu sannu ba ta hana zuwa." What does slowly-slowly NOT stop?', 'Malam Garba dit « Sannu sannu ba ta hana zuwa. » Qu\'est-ce que « doucement » n\'empêche PAS ?',
          'Arriving', ['Arriving', 'Eating', 'Sleeping', 'Talking'], ["D'arriver", 'De manger', 'De dormir', 'De parler'],
          ex='Here "sannu sannu" = slowly, slowly: going slowly still gets you there.',
          exf="Ici « sannu sannu » = doucement, doucement : en allant doucement, on arrive quand même.",
          talk=talk('elder', 'Sannu sannu ba ta hana zuwa.', False, 'Madalla!'))),
    (9, act(None, 'Tsaya! Yi haƙuri, zauna.', 'sit', 'elder', ['come', 'water', 'kola'], '"Yi haƙuri" here = be patient: sit and wait.', "« Yi haƙuri » ici = sois patient : assieds-toi et attends.")),
    (13, m(None, 'Musa shares his food with a guest. Which word fits him?', 'Musa partage son repas avec un invité. Quel mot lui convient ?',
           'Kirki', ['Kirki', 'Girman kai', 'Duhu', 'Ganga'])),
    (17, m(None, 'Which is the OPPOSITE of good character?', 'Quel est le CONTRAIRE du bon caractère ?', 'Girman kai', ['Girman kai', 'Haƙuri', 'Kirki', 'Hikima'],
           ex='Girman kai = pride, arrogance.', exf="Girman kai = orgueil.")),
])

A = 'ha-k2c4-'
C4 = topic(A, [
    ('Zomo', 'Hare', 'Lièvre', None, None),
    ('Shuka', 'Sow, plant', 'Semer, planter', None, None),
    ('Girba', 'Harvest', 'Récolter', None, None),
    ('Gona', 'Farm', 'Champ', None, None),
    ('Noma', 'Farming', 'Agriculture', None, None),
    ('Ƙoƙari', 'Effort', 'Effort', None, None),
], [
    (1, m(None, 'Malam Garba: "Zomo ba ya kamuwa daga zaune." What does it teach?', 'Malam Garba : « Zomo ba ya kamuwa daga zaune. » Que nous apprend ce proverbe ?',
          'You must get up and work for what you want', ['You must get up and work for what you want', 'Hares are lazy', 'Never sit down', 'Do not eat hare'],
          ['Il faut se lever et travailler pour ce qu\'on veut', 'Les lièvres sont paresseux', "Ne t'assieds jamais", 'Ne mange pas de lièvre'],
          ex='"A hare is not caught by someone sitting down": nothing comes without effort (ƙoƙari).',
          exf="« On n'attrape pas le lièvre en restant assis » : rien ne vient sans effort (ƙoƙari).",
          talk=talk('elder', 'Zomo ba ya kamuwa daga zaune.', False, 'Madalla!'))),
    (5, act(None, 'Tashi! Mu je gona.', 'stand', 'ugo', ['sit', 'come', 'water'], '"Mu je gona" = let us go to the farm.', "« Mu je gona » = allons au champ.", seated=True)),
    (9, m(None, '"Abin da ka shuka, shi za ka girba." What will you harvest?', '« Abin da ka shuka, shi za ka girba. » Que vas-tu récolter ?', 'What you planted',
          ['What you planted', 'Nothing', "Your friend's yams", 'Only kola'], ["Ce que tu as planté", 'Rien', "Les ignames de ton ami", 'Seulement de la kola'],
          ex='"What you sow is what you will harvest": good deeds bring good, bad deeds bring bad.',
          exf="« Ce que tu sèmes, c'est ce que tu récolteras » : le bien appelle le bien, le mal appelle le mal.")),
    (13, m(None, 'Which proverb tells a lazy boy to get up and try?', 'Quel proverbe dit à un garçon paresseux de se lever et d\'essayer ?', 'Zomo ba ya kamuwa daga zaune',
           ['Zomo ba ya kamuwa daga zaune', 'Haƙuri maganin duniya', 'Rashin sani ya fi dare duhu', 'Ba komai'])),
    (17, act(None, 'Ga doya daga gona. Karɓa.', 'yam', 'elder', ['giveyam', 'water', 'basket'], 'Malam Garba gives you a yam from his farm: take it.',
             "Malam Garba te donne une igname de son champ : prends-la.", held=['yam'])),
])

C5 = revision('ha-k2c5-', [C1, C2, C3, C4])

C6 = day('ha-k2c6-', [
    (1, m(None, 'Night at the palace. The elders tell proverbs. Malam Garba starts: "Rashin sani..." What comes next?',
          'La nuit au palais. Les anciens disent des proverbes. Malam Garba commence : « Rashin sani... » Quelle est la suite ?',
          'is darker than night', ['is darker than night', 'is the cure for everything', 'can not lift a roof', 'is not caught sitting down'],
          ["est plus sombre que la nuit", 'guérit tout', 'ne soulève pas un toit', "ne s'attrape pas assis"],
          talk=talk('elder', 'Rashin sani...', False, 'Madalla!'))),
    (4, act(None, 'Zauna, mu ji karin magana.', 'sit', 'woman', ['stand', 'come', 'kola'], '"Mu ji" = let us hear.', "« Mu ji » = écoutons.")),
    (7, act(None, 'Kawo wa dattijo goro.', 'kola', 'elder', ['water', 'sit', 'come'], 'Kola for the elders.', "La kola pour les anciens.")),
    (10, m(None, 'Sani drums and says "Hannu ɗaya..." What is the proverb about?', 'Sani joue et dit « Hannu ɗaya... » De quoi parle le proverbe ?', 'Unity',
           ['Unity', 'Food', 'Sleep', 'Money'], ["L'unité", 'La nourriture', 'Le sommeil', "L'argent"], talk=talk('obinna', 'Hannu ɗaya ba ya ɗaukar jinka!', True))),
    (13, act(None, 'Ina jin ƙishirwa. Kawo ruwa.', 'water', 'ugo', ['kola', 'sit', 'come'], 'Musa is thirsty after the drumming.', "Musa a soif après la musique.")),
    (16, m(None, 'Amina waits calmly for her turn. Malam Garba says "Haƙuri maganin duniya." Why?', "Amina attend calmement son tour. Malam Garba dit « Haƙuri maganin duniya. » Pourquoi ?",
           'She is patient', ['She is patient', 'Her clothes are new', 'She is tall', 'She is rich'],
           ['Elle est patiente', 'Ses habits sont neufs', 'Elle est grande', 'Elle est riche'])),
    (19, act(None, 'Tashi. Sai da safe!', 'stand', 'elder', ['sit', 'come', 'water'], 'Stand to say good night to Malam Garba.', "Lève-toi pour dire bonne nuit à Malam Garba.", seated=True)),
], [C1, C2, C3, C4])

C7 = boss('ha-k2c7-',
          m(None, 'Malam Garba\'s proverb test: "Haƙuri maganin..."', "L'épreuve des proverbes : « Haƙuri maganin... »", 'duniya',
            ['duniya', 'jinka', 'hannu', 'ganga'], ex='Haƙuri maganin duniya = patience is the cure for (all) the world.', exf="Haƙuri maganin duniya = la patience guérit le monde.",
            talk=talk('elder', 'Haƙuri maganin...?', False, 'Madalla!')),
          m(None, 'Malam Garba laughs: "Kai mai hikima ne!" What are you?', 'Malam Garba rit : « Kai mai hikima ne ! » Que es-tu ?', 'A wise person',
            ['A wise person', 'A drummer', 'A trader', 'A stranger'], ['Une personne sage', 'Un tambourineur', 'Un commerçant', 'Un étranger'],
            ex='"Mai hikima" = someone with wisdom (hikima).', exf="« Mai hikima » = quelqu'un qui a de la sagesse (hikima).",
            talk=talk('elder', 'Kai mai hikima ne!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('ha-k2c-1', 'Karin magana: what proverbs are', 'Karin magana : ce que sont les proverbes', C1),
      ('ha-k2c-2', 'Hannu ɗaya: together we are strong', "Hannu ɗaya : l'union fait la force", C2),
      ('ha-k2c-3', 'Haƙuri maganin duniya: patience', 'Haƙuri maganin duniya : la patience', C3),
      ('ha-k2c-4', 'Zomo da gona: effort and harvest', 'Zomo da gona : effort et récolte', C4),
      ('ha-k2c-5', 'Revision: the proverb chest', 'Révision : le coffre des proverbes', C5),
      ('ha-k2c-6', 'Karin magana da dare: proverbs at night', 'Karin magana da dare : proverbes la nuit', C6),
      ('ha-k2c-7', "Jarrabawar karin magana: the proverb test", "Jarrabawar karin magana : l'épreuve des proverbes", C7)]

if __name__ == '__main__':
    hk.write(START, END, 2, {1: S1, 2: S2, 3: S3})
