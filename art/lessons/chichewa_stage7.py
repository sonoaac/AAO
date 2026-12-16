"""Chichewa stage 7, Tsiku la Ufulu (Independence Day, 6 July 1964): 3 sections x 7 lessons (12/15, notes/chichewa-plan.md).
Mirrors shona_stage7.py slot for slot (= IGBO stage 7):
  1 The festival (Ufulu: the flag goes up, Mphatso's ng'oma, Gule wamkulu (UNESCO 2005), Phwando labwino -> Inunso,
    the feast: nsima ndi nyama; final title Katswiri wa Chichewa)
  2 Chichewa names (names that are words: Chikondi, Mphatso, Chisomo, Yamikani, Kondwani; twins mapasa, clan names
    (mfunda) like Phiri and Banda, the naming day, telling your name and birth day)
  3 Nthano: folk tales (Padangokhala! -> Tili tonse!, Kalulu the hare and the well in the drought: the animals dig,
    Kalulu won't, steals the water at night, the sticky wax figure; the moral, closing and telling your own)
Sources: Nyanja dictionaries (Scott 1929, Laws 1894; notes/chichewa-dictionary-check.md); Nation Online (mwnation.com)
on nthano openings "Padangokhala" / "tili tonse"; Hugh Tracey's recording "Kalulu nthawi ya cilala" (the hare in the drought).
Run AFTER chichewa_stage6.py:  python art/lessons/chichewa_stage7.py      Every line needs native review."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


lk, l3, l4, l6 = load('lk', 'chichewa_kit.py'), load('l3', 'chichewa_stage3.py'), load('l4', 'chichewa_stage4.py'), load('l6', 'chichewa_stage6.py')
m, ty, talk, road, act, room, WHO = lk.m, lk.ty, lk.talk, lk.road, lk.act, lk.room, lk.WHO
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
cook, cloth, plates, kput = l3.cook, l4.cloth, l6.plates, l6.kput
START, END = '  // >>> stage-7 (art/lessons/chichewa_stage7.py)', '  // <<< stage-7'

# ══ Section 1: the festival (Igbo: Iri Ji, music and dance, masquerades, wishes, revision, festival day, final test) ══
A = 'ny-k7a1-'
A1 = topic(A, [
    ('Ufulu', 'Independence, freedom', 'Indépendance, liberté', '"Ufulu" = freedom: Malawi became independent on 6 July 1964, and the day is a big festival.',
     "« Ufulu » = la liberté : le Malawi est indépendant depuis le 6 juillet 1964, et ce jour est une grande fête."),
    ('Phwando', 'Festival, celebration', 'Fête, célébration', None, None),
    ('Mbendera', 'Flag', 'Drapeau', None, None),
    ('Dziko', 'Country, nation', 'Pays, nation', None, None),
    ('Mtsogoleri', 'Leader', 'Dirigeant', None, None),
    ('Mzere', 'Line, row (of a parade)', 'Rang, file (du défilé)', None, None),
], [
    (1, m(None, 'Every 6 July the whole country has a big festival. What does it celebrate?', 'Chaque 6 juillet tout le pays fait une grande fête. Que célèbre-t-on ?', 'Ufulu',
          ['Ufulu', 'Msika', 'Sukulu', 'Chipatala'], talk=talk('elder', 'Lero ndi tsiku la Ufulu!', True, 'Chabwino!'))),
    (4, act(None, 'Takulandirani! Khalani pansi nafe.', 'sit', 'elder', ['stand', 'come', 'water'], 'Agogo welcomes you to the festival: sit with us.', "Agogo t'accueille à la fête : assieds-toi avec nous.")),
    (8, m(None, 'Black, red and green stripes, a red rising sun. What is it?', "Des bandes noire, rouge et verte, un soleil levant rouge. Qu'est-ce que c'est ?", 'Mbendera',
          ['Mbendera', 'Chitenje', "Ng'oma", 'Nyali'], ex='"Mbendera ya dziko" = the national flag. The rising sun is the dawn of hope and freedom for Africa.',
          exf="« Mbendera ya dziko » = le drapeau national. Le soleil levant est l'aube de l'espoir et de la liberté pour l'Afrique.")),
    (12, m(None, '"Dziko" means ...?', '« Dziko » veut dire ... ?', 'Country', ['Country', 'Flag', 'Drum', 'Market'], ['Pays', 'Drapeau', 'Tambour', 'Marché'])),
    (16, act(None, 'Imirirani! Mbendera ikukwera!', 'stand', 'elder', ['sit', 'come', 'dance'], '"Mbendera ikukwera" = the flag is going up: stand.', "« Mbendera ikukwera » = le drapeau monte : lève-toi.", seated=True)),
    (19, m(None, 'Everyone wears their best cloth. Which one?', 'Tout le monde porte son plus beau tissu. Lequel ?', 'Chitenje', ['Chitenje', 'Nsima', 'Sopo', 'Kapu'])),
])

A = 'ny-k7a2-'
A2 = topic(A, [
    ('Gule wamkulu', 'The great dance', 'La grande danse', '"Gule wamkulu" = the great dance of the Chewa: masked dancers of the Nyau society. On the UNESCO heritage list since 2005.',
     "« Gule wamkulu » = la grande danse des Chewa : des danseurs masqués de la société Nyau. Au patrimoine de l'UNESCO depuis 2005."),
    ("Ng'oma", 'Drum', 'Tambour', None, None),
    ('Kuvina', 'To dance', 'Danser', None, None),
    ("Imbani ng'oma", 'Play the drum', 'Jouez du tambour', '"Kuimba ng\'oma" = to play the drum; "kuimba" alone = to sing.', "« Kuimba ng'oma » = jouer du tambour ; « kuimba » seul = chanter."),
    ('Imbani', 'Sing (polite)', 'Chantez', None, None),
    ("Ombani m'manja", 'Clap your hands', 'Tapez des mains', None, None),
], [
    (1, m(None, 'Which Chewa masked dance is on the UNESCO heritage list?', "Quelle danse masquée chewa est au patrimoine de l'UNESCO ?", 'Gule wamkulu',
          ['Gule wamkulu', "Ng'oma", 'Nthano', 'Phwando'])),
    (4, act(None, 'Vina! Vina nafe!', 'dance', 'obinna', ['sit', 'left', 'right'], '"Vina nafe" = dance with us.', "« Vina nafe » = danse avec nous.")),
    (8, m(None, 'Mphatso beats it with his hands at every festival. What is it?', "Mphatso le frappe avec les mains à chaque fête. Qu'est-ce que c'est ?", "Ng'oma", ["Ng'oma", 'Mbendera', 'Chitenje', 'Mphika'])),
    (12, act(None, "Pita kumanja, Mphatso akuimba ng'oma!", 'right', 'obinna', ['sit', 'left', 'dance'], 'Go right, Mphatso is drumming.', "Va à droite, Mphatso joue du tambour.")),
    (16, act(None, 'Tiyeni tiimbe! Khalani pansi.', 'sit', 'elder', ['stand', 'come', 'water'], '"Tiyeni tiimbe" = let us sing: sit down for the song.', "« Tiyeni tiimbe » = chantons : assieds-toi pour le chant.")),
    (19, ty(None, 'Say "play the drum".', 'Dis « jouez du tambour ».', "Imbani ng'oma")),
])

A = 'ny-k7a3-'
A3 = topic(A, [
    ('Phwando labwino', 'Happy festival', 'Bonne fête', None, None),
    ('Inunso', 'You too', 'Vous aussi', '"Inunso" = and you too (polite): "Phwando labwino!" "Inunso!"', "« Inunso » = et vous aussi (poli) : « Phwando labwino ! » « Inunso ! »"),
    ('Mwachita bwino', 'Well done', 'Bravo', None, None),
    ("Tiombe m'manja", "Let's clap", 'Applaudissons', None, None),
    ('Chisangalalo', 'Joy', 'Joie', None, None),
    ('Madalitso', 'Blessing', 'Bénédiction', None, None),
], [
    (1, m(None, 'Agogo greets you on the festival day: "Phwando labwino!" What do you answer?', 'Agogo te salue le jour de fête : « Phwando labwino ! » Que réponds-tu ?', 'Inunso',
          ['Inunso', 'Zikomo kwambiri', 'Gonani bwino', 'Ulendo wabwino'], talk=talk('elder', 'Phwando labwino!', True, 'Inunso!'))),
    (5, act(None, 'Mwachita bwino! Bwera kuno!', 'come', 'obinna', ['sit', 'left', 'right'], 'Mphatso drummed well: come and congratulate him.', "Mphatso a bien joué : viens le féliciter.")),
    (9, m(None, "Mphatso's drumming was great. What does everyone do?", 'Mphatso a très bien joué. Que fait tout le monde ?', "Tiombe m'manja!", ["Tiombe m'manja!", 'Ndikutsika pano!', 'Ndidikireni!', 'Ndakhuta!'])),
    (13, m(None, 'Agogo: "Mulungu akudalitseni!" What does he give you?', 'Agogo : « Mulungu akudalitseni ! » Que te donne-t-il ?', 'A blessing', ['A blessing', 'Money', 'A drum', 'Food'],
           ['Une bénédiction', "De l'argent", 'Un tambour', 'De la nourriture'])),
    (17, ty(None, 'Wish everyone a happy festival.', 'Souhaite une bonne fête à tous.', 'Phwando labwino')),
])

A = 'ny-k7a4-'
A4 = topic(A, [
    ('Nsima ndi nyama', 'Nsima with meat', 'Nsima avec de la viande', '"Nsima ndi nyama" = nsima with meat stew: the feast plate on a big day.', "« Nsima ndi nyama » = de la nsima avec un ragoût de viande : l'assiette de fête des grands jours."),
    ('Nyama', 'Meat', 'Viande', None, None),
    ('Nsomba', 'Fish', 'Poisson', None, None),
    ('Nkhuku', 'Chicken', 'Poulet', None, None),
    ('Zakumwa', 'Drinks', 'Boissons', None, None),
    ('Tonse', 'All of us', 'Nous tous', None, None),
], [
    (1, m(None, 'The feast plate: nsima with meat stew. What is it?', "L'assiette de fête : de la nsima avec un ragoût de viande. Qu'est-ce ?", 'Nsima ndi nyama',
          ['Nsima ndi nyama', 'Tiyi ndi buledi', 'Ndiwo', 'Buledi'])),
    (5, kput(None, 'Ika nkhuni pamoto, tikuphika nyama.', 'wood', 'fire', 'woman', [('wood', 'pot'), ('salt', 'fire'), ('plate', 'table')], 'Wood on the fire for the meat.', "Du bois sur le feu pour la viande.")),
    (9, plates(None, 'Tonse tikubwera! Bweretsani mbale zisanu ndi zitatu.', 8, 'woman', 'Everyone is coming: eight plates ("zisanu ndi zitatu" = five and three).', "Tout le monde vient : huit assiettes (« zisanu ndi zitatu » = cinq et trois).")),
    (13, cook(None, 'Nsima ndi nyama zapsa. Bweretsani.', 'food', 'woman', ['plate', 'wood', 'pepper'], 'Bring the nsima and meat.', "Apporte la nsima et la viande.")),
    (17, cook(None, 'Bwerani tidye! Tonse!', 'eat', 'woman', ['sit', 'stand', 'water'], 'The feast: all of us, come and eat!', "Le festin : nous tous, venez manger !")),
])

A5 = revision('ny-k7a5-', [A1, A2, A3, A4])

A6 = day('ny-k7a6-', [
    (1, m(None, 'Ufulu morning. Chikondi greets you. What does she say?', "Le matin d'Ufulu. Chikondi te salue. Que dit-elle ?", 'Phwando labwino!',
          ['Phwando labwino!', 'Gonani bwino!', 'Ndikutsika pano!', 'Tsitsani mtengo!'],
          talk=talk('woman', 'Phwando labwino!', True, 'Inunso!'))),
    (4, cloth(None, 'Ndipatseni chitenje, lero ndi phwando!', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], 'The chitenje for the festival.', "Le chitenje pour la fête.")),
    (7, act(None, 'Imirirani! Mbendera ikukwera!', 'stand', 'elder', ['sit', 'come', 'dance'], 'Stand, the flag is going up.', "Lève-toi, le drapeau monte.", seated=True)),
    (10, act(None, 'Vina nafe!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Dance with Mphatso.', "Danse avec Mphatso.")),
    (13, plates(None, 'Bweretsani mbale zisanu ndi imodzi.', 6, 'woman', 'Six plates for the feast.', "Six assiettes pour le festin.")),
    (16, m(None, 'Mphatso stops drumming. What do you shout?', 'Mphatso arrête de jouer. Que cries-tu ?', 'Mwachita bwino!', ['Mwachita bwino!', 'Ndakhuta!', 'Ndidikireni!', 'Sindingathe!'])),
], [A1, A2, A3, A4])

A7 = boss('ny-k7a7-',
          m(None, 'The final test. Agogo greets you: "Phwando labwino!" The right answer?', "L'épreuve finale. Agogo te salue : « Phwando labwino ! » La bonne réponse ?", 'Inunso',
            ['Inunso', 'Zikomo kwambiri', 'Palibe vuto', 'Mwachita bwino'], talk=talk('elder', 'Phwando labwino, mwana wanga!', True)),
          m(None, 'Agogo stands: "Tsopano ndinu katswiri wa Chichewa!" What are you now?', 'Agogo se lève : « Tsopano ndinu katswiri wa Chichewa ! » Que es-tu maintenant ?', 'A Chichewa expert',
            ['A Chichewa expert', 'A visitor', 'A trader', 'A drummer'], ['Un expert du chichewa', 'Un visiteur', 'Un commerçant', 'Un tambourineur'],
            ex='"Katswiri wa Chichewa" = Chichewa expert: the highest title!', exf="« Katswiri wa Chichewa » = expert du chichewa : le plus haut titre !",
            talk=talk('elder', 'Tsopano ndinu katswiri wa Chichewa!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('ny-k7a-1', 'Ufulu: the festival', 'Ufulu : la fête', A1),
      ('ny-k7a-2', "Ng'oma, gule wamkulu: music and dance", "Ng'oma, gule wamkulu : musique et danse", A2),
      ('ny-k7a-3', 'Phwando labwino! Festival wishes', 'Phwando labwino ! Les vœux de fête', A3),
      ('ny-k7a-4', 'Nsima ndi nyama: the feast', 'Nsima ndi nyama : le festin', A4),
      ('ny-k7a-5', 'Revision: the festival chest', 'Révision : le coffre de la fête', A5),
      ('ny-k7a-6', 'Ufulu day', "Le jour d'Ufulu", A6),
      ('ny-k7a-7', 'The final test', "L'épreuve finale", A7)]

# ══ Section 2: Chichewa names (Igbo: Chi names, family, blessing, market-day names, naming day) ══
A = 'ny-k7b1-'
B1 = topic(A, [
    ('Yamikani', 'Give thanks, praise (a name)', 'Rendez grâce (un prénom)', None, None),
    ('Mphatso', 'Gift (a name)', 'Cadeau (un prénom)', None, None),
    ('Chisomo', 'Grace (a name)', 'Grâce (un prénom)', None, None),
    ('Chikondi', 'Love (a name)', 'Amour (un prénom)', None, None),
    ('Kondwani', 'Be glad (a name)', 'Réjouissez-vous (un prénom)', None, None),
    ('Dzina', 'Name', 'Nom', None, None),
], [
    (1, m(None, 'Many Chichewa names are words with a meaning. What does the name Yamikani mean?', 'Beaucoup de prénoms chichewa sont des mots. Que veut dire le prénom Yamikani ?', 'Give thanks',
          ['Give thanks', 'Love', 'Grace', 'Gift'], ['Rendez grâce', 'Amour', 'Grâce', 'Cadeau'])),
    (4, m(None, 'Our Kondwani has a name that means ...?', 'Le prénom de notre Kondwani veut dire ... ?', 'Be glad', ['Be glad', 'Gift', 'Grace', 'Night'], ['Réjouissez-vous', 'Cadeau', 'Grâce', 'Nuit'])),
    (8, m(None, 'A baby came after a long wait and the parents are thankful. Which name fits best?', 'Un bébé est arrivé après une longue attente et les parents remercient. Quel prénom convient le mieux ?', 'Yamikani',
          ['Yamikani', 'Chikondi', 'Chisomo', 'Nsomba'], ex='"Yamikani" = give thanks: the parents thank God for the child.', exf="« Yamikani » = rendez grâce : les parents remercient Dieu pour l'enfant.")),
    (12, m(None, 'The name Chikondi means ...?', 'Le prénom Chikondi veut dire ... ?', 'Love', ['Love', 'Grace', 'Gift', 'Strength'], ['Amour', 'Grâce', 'Cadeau', 'Force'])),
    (16, m(None, 'A child is a gift from God. Which name fits?', "Un enfant est un cadeau de Dieu. Quel prénom convient ?", 'Mphatso', ['Mphatso', 'Dzina', 'Moto', 'Kalulu'])),
    (19, ty(None, 'Type the name that means "grace".', 'Écris le prénom qui veut dire « grâce ».', 'Chisomo')),
])

A = 'ny-k7b2-'
B2 = topic(A, [
    ('Mapasa', 'Twins', 'Jumeaux', None, None),
    ('Mkulu', 'Older sibling', 'Aîné(e)', None, None),
    ("Mng'ono", 'Younger sibling', 'Cadet(te)', None, None),
    ('Mfunda', 'Clan name', 'Nom de clan', '"Mfunda" = the clan name a family carries, like Phiri, Banda or Mwale. People of one clan call each other by it.',
     "« Mfunda » = le nom de clan d'une famille, comme Phiri, Banda ou Mwale. Les gens d'un même clan s'appellent ainsi."),
    ('Phiri', 'Hill (a clan name)', 'Colline (un nom de clan)', None, None),
    ('Dzina lanu ndani?', 'What is your name?', 'Comment vous appelez-vous ?', None, None),
], [
    (1, m(None, 'Two babies are born together. What are twins called?', 'Deux bébés naissent ensemble. Comment dit-on jumeaux ?', 'Mapasa', ['Mapasa', 'Achibale', 'Agogo', 'Alendo'])),
    (5, m(None, "Mayi Phiri's clan name means hill. What is her mfunda?", 'Le nom de clan de Mayi Phiri veut dire colline. Quel est son mfunda ?', 'Phiri', ['Phiri', 'Kalulu', 'Nsomba', 'Nkhuku'])),
    (9, m(None, 'Chikondi is 14, Kondwani 12. Kondwani is her ...?', 'Chikondi a 14 ans, Kondwani 12. Kondwani est son ... ?', "Mng'ono", ["Mng'ono", 'Mkulu', 'Agogo', 'Bambo'])),
    (13, m(None, 'Chikondi: "Dzina lanu ndani?" What does she ask?', 'Chikondi : « Dzina lanu ndani ? » Que demande-t-elle ?', 'What is your name?',
           ['What is your name?', 'How old are you?', 'Where do you live?', 'When were you born?'], ["Comment tu t'appelles ?", 'Quel âge as-tu ?', 'Où habites-tu ?', 'Quand es-tu né ?'])),
    (17, m(None, 'What is a mfunda?', "Qu'est-ce qu'un mfunda ?", 'A clan name', ['A clan name', 'A drum', 'A dish', 'A cloth'], ['Un nom de clan', 'Un tambour', 'Un plat', 'Un tissu'])),
])

A = 'ny-k7b3-'
B3 = topic(A, [
    ('Kupatsa dzina', 'To give a name', 'Donner un nom', '"Kupatsa dzina" = to give a name: the family meets and the baby gets its name.', "« Kupatsa dzina » = donner un nom : la famille se réunit et le bébé reçoit son nom."),
    ('Khanda', 'Baby', 'Bébé', None, None),
    ('Mphatso', 'Gift', 'Cadeau', None, None),
    ('Banja', 'Family', 'Famille', None, None),
    ('Madalitso', 'Blessing', 'Bénédiction', None, None),
    ('Achibale', 'Relatives', 'Les proches', None, None),
], [
    (1, m(None, 'The family gathers to give the baby its name. What is this called?', "La famille se réunit pour donner son nom au bébé. Comment ça s'appelle ?", 'Kupatsa dzina',
          ['Kupatsa dzina', 'Ufulu', 'Msika', 'Ulendo'])),
    (5, m(None, 'Agogo holds the baby: "Mulungu akudalitse, khanda." What does he give?', 'Agogo tient le bébé : « Mulungu akudalitse, khanda. » Que donne-t-il ?', 'A blessing',
          ['A blessing', 'A name tag', 'Money', 'A drum'], ['Une bénédiction', 'Une étiquette', "De l'argent", 'Un tambour'])),
    (9, act(None, 'Nyamula dengu la mphatso za mayi wa khanda.', 'basket', 'woman', ['sit', 'water', 'come'], "Carry the basket of gifts for the baby's mother.", "Porte le panier de cadeaux pour la mère du bébé.")),
    (13, m(None, 'What is "banja"?', "Qu'est-ce que « banja » ?", 'Family', ['Family', 'Water', 'Name', 'Baby'], ['Famille', 'Eau', 'Nom', 'Bébé'])),
    (17, act(None, 'Lowani, khalani pansi.', 'sit', 'elder', ['stand', 'come', 'water'], 'Come in and sit.', "Entre et assieds-toi.")),
])

A = 'ny-k7b4-'
B4 = topic(A, [
    ('Dzina langa ndine', 'My name is', "Je m'appelle", None, None),
    ('Ndinabadwa', 'I was born', 'Je suis né', None, None),
    ('Ndinabadwa Lachisanu', 'I was born on Friday', 'Je suis né un vendredi', None, None),
    ('Achibale anga', 'My relatives', 'Mes proches', None, None),
    ('Bambo', 'Father', 'Père', None, None),
    ('Mayi', 'Mother', 'Mère', None, None),
], [
    (1, m(None, 'Mphatso introduces himself. What does he say first?', "Mphatso se présente. Que dit-il d'abord ?", 'Dzina langa ndine Mphatso', ['Dzina langa ndine Mphatso', 'Dzina lanu ndi Mphatso', 'Mphatso ndani', 'Moni Mphatso'])),
    (5, m(None, 'Mphatso: "Ndinabadwa Lachisanu." When was he born?', 'Mphatso : « Ndinabadwa Lachisanu. » Quand est-il né ?', 'Friday', ['Friday', 'Monday', 'Sunday', 'Saturday'],
          ['Vendredi', 'Lundi', 'Dimanche', 'Samedi'])),
    (9, m(None, 'Cousins, aunts and uncles are all your ...?', 'Les cousins, tantes et oncles sont tous tes ... ?', 'Achibale', ['Achibale', 'Alendo', 'Mapasa', 'Mphatso'])),
    (13, m(None, 'Which word is "father"?', 'Quel mot veut dire « père » ?', 'Bambo', ['Bambo', 'Mayi', 'Agogo', 'Mkulu'])),
    (17, ty(None, 'Say you were born on Saturday.', 'Dis que tu es né un samedi.', 'Ndinabadwa Loweruka')),
])

B5 = revision('ny-k7b5-', [B1, B2, B3, B4])

B6 = day('ny-k7b6-', [
    (1, m(None, "Chikondi's aunt had two babies at once. What are they?", "La tante de Chikondi a eu deux bébés d'un coup. Que sont-ils ?", 'Mapasa',
          ['Mapasa', 'Achibale', 'Mphatso', 'Alendo'])),
    (4, act(None, 'Nyamula dengu la mphatso.', 'basket', 'woman', ['sit', 'water', 'come'], 'Bring the basket of gifts.', "Apporte le panier de cadeaux.")),
    (7, act(None, 'Takulandirani! Khalani pansi.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit for the naming party.', "Assieds-toi pour la fête du nom.")),
    (10, m(None, 'Agogo gives the babies ...?', 'Agogo donne aux bébés ... ?', 'Madalitso', ['Madalitso', 'Ndalama', "Ng'oma", 'Mapasa'])),
    (13, plates(None, 'Bweretsani mbale zisanu.', 5, 'woman', 'Five plates for the guests.', "Cinq assiettes pour les invités.")),
    (16, m(None, 'A guest asks your name. What do you say?', 'Un invité demande ton nom. Que dis-tu ?', 'Dzina langa ndine ...', ['Dzina langa ndine ...', 'Dzina lanu ndani?', 'Ndinabadwa', 'Phwando labwino'])),
], [B1, B2, B3, B4])

B7 = boss('ny-k7b7-',
          m(None, 'The names test. A girl is named for the grace her parents felt. Her name?', "L'épreuve des noms. Une fille porte le nom de la grâce que ses parents ont reçue. Son prénom ?", 'Chisomo',
            ['Chisomo', 'Mphatso', 'Chikondi', 'Yamikani'], talk=talk('elder', 'Dzina lake ndani?', False)),
          m(None, 'Agogo: "Mukudziwa maina athu!" What does he say?', 'Agogo : « Mukudziwa maina athu ! » Que dit-il ?', 'You know our names!',
            ['You know our names!', 'You forgot your name!', 'You are a twin!', 'Go home!'], ['Tu connais nos prénoms !', 'Tu as oublié ton nom !', 'Tu es un jumeau !', 'Rentre !'],
            talk=talk('elder', 'Mukudziwa maina athu!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('ny-k7b-1', 'Chikondi, Mphatso: names with meanings', 'Chikondi, Mphatso : des prénoms qui ont un sens', B1),
      ('ny-k7b-2', 'Mapasa and mfunda: twins and clan names', 'Mapasa et mfunda : jumeaux et noms de clan', B2),
      ('ny-k7b-3', 'Kupatsa dzina: the naming day', 'Kupatsa dzina : le jour du nom', B3),
      ('ny-k7b-4', 'Dzina langa: telling your name', 'Dzina langa : dire son nom', B4),
      ('ny-k7b-5', 'Revision: the names chest', 'Révision : le coffre des noms', B5),
      ('ny-k7b-6', 'A naming party', 'Une fête du nom', B6),
      ('ny-k7b-7', 'The names test', "L'épreuve des noms", B7)]

# ══ Section 3: nthano, folk tales (Igbo: akụkọ ifo, Mbe and the feast in the sky, the moral, tell your own) ══
A = 'ny-k7c1-'
C1 = topic(A, [
    ('Nthano', 'A folk tale', 'Un conte', '"Nthano" = a folk tale, told at night by the fire, with songs the listeners answer.', "« Nthano » = un conte, raconté le soir près du feu, avec des chants auxquels on répond."),
    ('Padangokhala', 'Once upon a time', 'Il était une fois', '"Padangokhala!" = once there was: the teller opens the tale, and the listeners answer "Tili tonse!"',
     "« Padangokhala ! » = il était une fois : le conteur ouvre le conte, et on lui répond « Tili tonse ! »"),
    ('Tili tonse', "The listeners' reply (we are all here)", 'La réponse du public (nous sommes tous là)', None, None),
    ('Tsiku lina', 'One day', 'Un jour', None, None),
    ('Kalulu', 'Hare', 'Lièvre', None, None),
    ('Mverani', 'Listen (polite)', 'Écoutez', None, None),
], [
    (1, m(None, 'At night Agogo tells a tale. Who is the clever hero of many Chewa tales?', 'Le soir Agogo raconte un conte. Qui est le héros rusé de beaucoup de contes chewa ?', 'Kalulu the hare',
          ['Kalulu the hare', 'Kondwani', 'The chief', 'Mayi Phiri'], ['Kalulu le lièvre', 'Kondwani', 'Le chef', 'Mayi Phiri'], talk=talk('elder', 'Mverani nthano!', False))),
    (4, act(None, 'Mverani! Khalani pansi.', 'sit', 'elder', ['stand', 'come', 'water'], 'Listen: sit down.', "Écoutez : asseyez-vous.")),
    (8, m(None, 'Agogo starts: "Padangokhala!" What do the listeners answer?', 'Agogo commence : « Padangokhala ! » Que répond le public ?', 'Tili tonse!',
          ['Tili tonse!', 'Inunso!', 'Ndakhuta!', 'Mwachita bwino!'], talk=talk('elder', 'Padangokhala!', True, 'Tili tonse!'))),
    (12, m(None, '"Tsiku lina" comes next in many tales. What does it mean?', '« Tsiku lina » vient ensuite dans beaucoup de contes. Que veut-il dire ?', 'One day',
           ['One day', 'The end', 'Tomorrow', 'Listen'], ['Un jour', 'Fin', 'Demain', 'Écoute'])),
    (16, m(None, 'What is a "nthano"?', "Qu'est-ce qu'une « nthano » ?", 'A folk tale', ['A folk tale', 'A proverb', 'A drum', 'A dish'], ['Un conte', 'Un proverbe', 'Un tambour', 'Un plat'])),
])

A = 'ny-k7c2-'
C2 = topic(A, [
    ('Chilala', 'Drought', 'Sécheresse', None, None),
    ('Chitsime', 'Well', 'Puits', None, None),
    ('Kukumba', 'To dig', 'Creuser', None, None),
    ('Zinyama', 'Animals', 'Animaux', None, None),
    ('Phula', 'Wax, gum', 'Cire, gomme', None, None),
    ('Kumata', 'To stick', 'Coller', None, None),
], [
    (1, m(None, 'A great drought comes and the rivers are dry. The animals dig a well together. What does Kalulu do?', 'Une grande sécheresse arrive et les rivières sont sèches. Les animaux creusent un puits ensemble. Que fait Kalulu ?', 'He will not dig',
          ['He will not dig', 'He digs the most', 'He brings food', 'He sings for them'], ['Il ne veut pas creuser', 'Il creuse le plus', 'Il apporte à manger', 'Il chante pour eux'],
          talk=talk('elder', 'Panali chilala chachikulu!', False))),
    (5, m(None, 'At night the water in the well goes down. Who comes to drink in secret?', "La nuit l'eau du puits baisse. Qui vient boire en cachette ?", 'Kalulu',
          ['Kalulu', 'The elephant', 'Agogo', 'Mphatso'], ['Kalulu', "L'éléphant", 'Agogo', 'Mphatso'],
          ex='Kalulu would not dig, but every night he drinks from the well (chitsime) the others dug.', exf="Kalulu n'a pas voulu creuser, mais chaque nuit il boit au puits (chitsime) que les autres ont creusé.")),
    (9, road(None, 'Kalulu akupita ku chitsime, pitani molunjika!', 'straight', 'Kalulu goes to the well: straight down the road!', "Kalulu va au puits : tout droit sur la route !")),
    (13, m(None, 'The animals make a figure covered in sticky wax (phula) by the well. What happens to Kalulu?', "Les animaux font une figure couverte de cire collante (phula) près du puits. Qu'arrive-t-il à Kalulu ?", 'He gets stuck',
           ['He gets stuck', 'He flies away', 'He finds gold', 'He falls asleep'], ['Il reste collé', "Il s'envole", "Il trouve de l'or", "Il s'endort"])),
    (17, m(None, 'The animals dig in the drought. What do they dig?', 'Les animaux creusent pendant la sécheresse. Que creusent-ils ?', 'Chitsime', ['Chitsime', 'Chilala', 'Phula', 'Mtondo'])),
])

A = 'ny-k7c3-'
C3 = topic(A, [
    ('Phunziro', 'Lesson, moral', 'Leçon, morale', None, None),
    ('Kuchenjera', 'Cleverness', 'Intelligence, ruse', None, None),
    ('Kuthandizana', 'To help one another', "S'entraider", None, None),
    ('Ulesi', 'Laziness', 'Paresse', None, None),
    ('Pamodzi', 'Together', 'Ensemble', None, None),
    ('Chikondi', 'Love', 'Amour', None, None),
], [
    (1, m(None, 'What is the moral (phunziro) of the tale?', 'Quelle est la morale (phunziro) du conte ?', 'Help with the work if you want to share the reward',
          ['Help with the work if you want to share the reward', 'Hares are fast', 'Never drink water', 'Wax is bad'],
          ["Aide au travail si tu veux partager la récompense", 'Les lièvres sont rapides', "Ne bois jamais d'eau", 'La cire est mauvaise'])),
    (5, m(None, 'Kalulu would not dig. What was his fault?', "Kalulu n'a pas voulu creuser. Quel était son défaut ?", 'Ulesi', ['Ulesi', 'Chikondi', 'Kuthandizana', 'Pamodzi'])),
    (9, m(None, 'Kalulu is small, but in many tales he wins with ...?', 'Kalulu est petit, mais dans beaucoup de contes il gagne avec ... ?', 'Kuchenjera', ['Kuchenjera', 'Phula', 'Chitsime', 'Phwando'])),
    (13, act(None, 'Tithandizane! Nyamula dengu.', 'basket', 'woman', ['sit', 'water', 'come'], '"Tithandizane" = let us help each other: carry the basket.', "« Tithandizane » = entraidons-nous : porte le panier.")),
    (17, ty(None, 'Type the Chichewa for "together".', 'Écris le mot chichewa pour « ensemble ».', 'Pamodzi')),
])

A = 'ny-k7c4-'
C4 = topic(A, [
    ('Nthano yatha', 'The tale is finished', 'Le conte est fini', None, None),
    ('Ndi yabwino', 'It is good', "C'est bien", None, None),
    ('Tiuzeni', 'Tell us', 'Racontez-nous', None, None),
    ('Yanu', 'Yours', 'La vôtre', None, None),
    ('Kenako', 'Then, afterwards', 'Ensuite, après', None, None),
    ('Kachiwiri', 'Again', 'Encore', None, None),
], [
    (1, m(None, 'Agogo ends: "Nthano yatha." What does he say?', 'Agogo finit : « Nthano yatha. » Que dit-il ?', 'The tale is finished',
          ['The tale is finished', 'Go to sleep now', 'Pay for the tale', 'Forget the tale'], ['Le conte est fini', 'Dormez maintenant', 'Payez le conte', 'Oubliez le conte'],
          talk=talk('elder', 'Nthano yatha!', True))),
    (5, m(None, 'The children loved it: "Kachiwiri! Kachiwiri!" What do they want?', 'Les enfants ont adoré : « Kachiwiri ! Kachiwiri ! » Que veulent-ils ?', 'Again!', ['Again!', 'Food!', 'Sleep!', 'Quiet!'],
          ['Encore !', 'À manger !', 'Dormir !', 'Silence !'])),
    (9, m(None, 'Agogo: "Tsopano, tiuzeni yanu!" What should you do?', 'Agogo : « Tsopano, tiuzeni yanu ! » Que dois-tu faire ?', 'Tell your own tale', ['Tell your own tale', 'Go home', 'Eat', 'Dance'],
          ['Raconter ton conte', 'Rentrer', 'Manger', 'Danser'])),
    (13, m(None, 'How do you start your own tale?', 'Comment commences-tu ton conte ?', 'Padangokhala!', ['Padangokhala!', 'Nthano yatha', 'Phwando labwino', 'Gonani bwino'])),
    (17, act(None, 'Nthano yanu ndi yabwino! Vina!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Your tale was great: dance!', "Ton conte était super : danse !")),
])

C5 = revision('ny-k7c5-', [C1, C2, C3, C4])

C6 = day('ny-k7c6-', [
    (1, m(None, 'After the festival, everyone sits by the fire. Agogo: "Mverani!" What comes?', 'Après la fête, tout le monde est près du feu. Agogo : « Mverani ! » Que vient-il ?', 'A tale',
          ['A tale', 'A meal', 'A drum', 'A test'], ['Un conte', 'Un repas', 'Un tambour', 'Une épreuve'])),
    (4, act(None, 'Mverani! Khalani pansi.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit for the tale.', "Assieds-toi pour le conte.")),
    (7, m(None, 'Agogo opens the tale. What does he say?', 'Agogo ouvre le conte. Que dit-il ?', 'Padangokhala!', ['Padangokhala!', 'Nthano yatha', 'Mwachita bwino', 'Ndikutsika pano'])),
    (10, m(None, 'In the tale, how do the animals catch Kalulu at the well?', 'Dans le conte, comment les animaux attrapent-ils Kalulu au puits ?', 'With a sticky wax figure',
           ['With a sticky wax figure', 'With a net', 'With a song', 'They ask the chief'],
           ['Avec une figure de cire collante', 'Avec un filet', 'Avec un chant', 'Ils demandent au chef'])),
    (13, act(None, 'Tithandizane! Nyamula dengu.', 'basket', 'woman', ['sit', 'water', 'come'], 'Help one another.', "Entraidez-vous.")),
    (16, m(None, 'Agogo closes the tale. What does he say?', 'Agogo termine le conte. Que dit-il ?', 'Nthano yatha', ['Nthano yatha', 'Padangokhala', 'Tsiku lina', 'Mverani'])),
], [C1, C2, C3, C4])

C7 = boss('ny-k7c7-',
          m(None, 'The tale test. Why did Kalulu get stuck by the well?', "L'épreuve des contes. Pourquoi Kalulu est-il resté collé près du puits ?", 'He would not dig, but came to steal the water',
            ['He would not dig, but came to steal the water', 'He dug too deep', 'He was asleep', 'The chief caught him'],
            ["Il n'a pas voulu creuser, mais il est venu voler l'eau", 'Il a creusé trop profond', 'Il dormait', "Le chef l'a attrapé"],
            talk=talk('elder', 'Kalulu anachita chiyani?', False)),
          m(None, 'Agogo: "Mukudziwa kunena nthano!" What are you?', 'Agogo : « Mukudziwa kunena nthano ! » Que es-tu ?', 'A good storyteller',
            ['A good storyteller', 'A hare', 'A drummer', 'A cook'], ['Un bon conteur', 'Un lièvre', 'Un tambourineur', 'Un cuisinier'],
            talk=talk('elder', 'Mukudziwa kunena nthano!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('ny-k7c-1', 'Padangokhala! Opening a tale', 'Padangokhala ! Ouvrir un conte', C1),
      ('ny-k7c-2', 'Kalulu and the well in the drought', 'Kalulu et le puits de la sécheresse', C2),
      ('ny-k7c-3', 'Phunziro: the moral', 'Phunziro : la morale', C3),
      ('ny-k7c-4', 'Nthano yatha: closing and telling your own', 'Nthano yatha : finir et raconter le tien', C4),
      ('ny-k7c-5', 'Revision: the tales chest', 'Révision : le coffre des contes', C5),
      ('ny-k7c-6', 'Tales by the fire', 'Contes au coin du feu', C6),
      ('ny-k7c-7', 'The tale test', "L'épreuve des contes", C7)]

if __name__ == '__main__':
    lk.write(START, END, 7, {1: S1, 2: S2, 3: S3})
    # the old filler lessons the new course replaces (12/15)
    lk.drop_old(['ny-vocab-1-1', 'ny-vocab-1-2'])
