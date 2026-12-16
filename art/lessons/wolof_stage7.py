"""Wolof stage 7, Tabaski (Eid al-Adha, the feast of the ram): 3 sections x 7 lessons (12/16, notes/wolof-plan.md).
Mirrors chichewa_stage7.py slot for slot (= IGBO stage 7):
  1 The festival (Tabaski: the ram, the prayer at the mosque, the best boubou, Mbaye's sabar, Dewenati! -> Dewenati ak jàmm,
    Baal ma àq (forgive me my wrongs) -> Baal naa la, the feast: yàppu xar; final title Xarañ ci Wolof)
  2 Wolof names (tur = first name, sant = family name: Ndiaye, Diop, Fall; Naka nga tudd?; twins séex: Awa + Adama,
    Assane + Useyni; the ngénte naming day a week after the birth; turandoo = namesake)
  3 Léeb: folk tales (Léeboon! -> Lippóon!, Amoon na fi... -> Daan na am; Lëg the hare and Bukki the hyena; the well in
    the drought: Lëg will not dig, drinks at night, the sticky figure; the moral; Foofa la léeb doxe tàbbi géej)
Sources: Peace Corps Practical Course in Wolof (ERIC ED226616: Tabaski, ngénte a week after birth, twin names Adama + Awa,
Assane + Ousseynou, children named after relatives = turandoo); Kobès 1923 (sîh = twin, lëb = fable, lëbal = tell a fable);
Lycée Jean-Mermoz Dakar course on the Wolof tale (opening Lippóón / Amoon na fi / Daan na am, closing "Fa la lééb doxe
tàbbi gééj ..."); the well-and-sticky-figure tale is told all over West Africa.
Run AFTER wolof_stage6.py:  python art/lessons/wolof_stage7.py      Every line needs native review."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


lk, l3, l4, l6 = load('lk', 'wolof_kit.py'), load('l3', 'wolof_stage3.py'), load('l4', 'wolof_stage4.py'), load('l6', 'wolof_stage6.py')
m, ty, talk, road, act, room, WHO = lk.m, lk.ty, lk.talk, lk.road, lk.act, lk.room, lk.WHO
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
cook, cloth, plates, kput = l3.cook, l4.cloth, l6.plates, l6.kput
START, END = '  // >>> stage-7 (art/lessons/wolof_stage7.py)', '  // <<< stage-7'

# ══ Section 1: the festival (Igbo: Iri Ji, music and dance, masquerades, wishes, revision, festival day, final test) ══
A = 'wo-k7a1-'
A1 = topic(A, [
    ('Tabaski', 'Tabaski (feast of the ram)', 'Tabaski (fête du mouton)', '"Tabaski" = the biggest feast of the year in Senegal: every family that can sacrifices a ram and shares the meat.',
     "« Tabaski » = la plus grande fête de l'année au Sénégal : chaque famille qui le peut sacrifie un mouton et partage la viande."),
    ('Xar', 'Sheep, ram', 'Mouton', None, None),
    ('Julli', 'Prayer', 'Prière', None, None),
    ('Jàkka', 'Mosque', 'Mosquée', None, None),
    ('Mbubb', 'Boubou (long robe)', 'Boubou', '"Mbubb" = the long flowing robe: everyone wears a new one for Tabaski.', "« Mbubb » = la longue robe ample : tout le monde en porte un neuf pour la Tabaski."),
    ('Ndaje', 'Gathering', 'Réunion, rassemblement', None, None),
], [
    (1, m(None, 'Once a year every family that can buys a ram, and the whole country celebrates. Which feast is it?', 'Une fois par an chaque famille qui le peut achète un mouton, et tout le pays fait la fête. Quelle fête ?', 'Tabaski',
          ['Tabaski', 'Marse', 'Lekkool', 'Lopitaal'], talk=talk('elder', 'Tey Tabaski la!', True, 'Waaw!'))),
    (4, act(None, 'Dalal ak jàmm! Toogal ak ñun.', 'sit', 'elder', ['stand', 'come', 'water'], 'Maam welcomes you to the feast: sit with us.', "Maam t'accueille à la fête : assieds-toi avec nous.")),
    (8, m(None, 'Everyone wears a new long robe for the feast. What is it?', 'Tout le monde porte une longue robe neuve pour la fête. Qu\'est-ce que c\'est ?', 'Mbubb',
          ['Mbubb', 'Malaan', 'Sabar', 'Lampa'], ex='"Mbubb" = the boubou; women often wear a matching head-tie (musóor).', exf="« Mbubb » = le boubou ; les femmes portent souvent un foulard assorti (musóor).")),
    (12, m(None, '"Jàkka" means ...?', '« Jàkka » veut dire ... ?', 'Mosque', ['Mosque', 'Market', 'Drum', 'Flag'], ['Mosquée', 'Marché', 'Tambour', 'Drapeau'])),
    (16, act(None, 'Jógal! Julli gi dina tàmbali.', 'stand', 'elder', ['sit', 'come', 'dance'], '"Julli gi dina tàmbali" = the prayer will start: stand.', "« Julli gi dina tàmbali » = la prière va commencer : lève-toi.", seated=True)),
    (19, m(None, 'Families look for this animal weeks before the feast. Which one?', 'Les familles cherchent cet animal des semaines avant la fête. Lequel ?', 'Xar', ['Xar', 'Bey', 'Ginaar', 'Xaj'])),
])

A = 'wo-k7a2-'
A2 = topic(A, [
    ('Sabar', 'Sabar drum and dance', 'Tambour et danse sabar', '"Sabar" = the drum played with one hand and one stick, and the fast dance that goes with it.',
     "« Sabar » = le tambour joué d'une main et d'une baguette, et la danse rapide qui l'accompagne."),
    ('Tëgg sabar', 'Play the sabar', 'Jouer du sabar', '"Tëgg" = beat (a drum); "tëggkat" = drummer.', "« Tëgg » = frapper (un tambour) ; « tëggkat » = tambourineur."),
    ('Fecc', 'To dance', 'Danser', None, None),
    ('Woy', 'Song; to sing', 'Chant ; chanter', None, None),
    ('Tàccu', 'Clap your hands', 'Taper des mains', None, None),
    ('Mbég', 'Joy', 'Joie', None, None),
], [
    (1, m(None, 'Mbaye plays it with one hand and a stick, and the dancers go wild. What is it?', "Mbaye en joue d'une main et d'une baguette, et les danseurs s'enflamment. Qu'est-ce que c'est ?", 'Sabar',
          ['Sabar', 'Mbubb', 'Jàkka', 'Cin'])),
    (4, act(None, 'Fecc! Fecc ak ñun!', 'dance', 'obinna', ['sit', 'left', 'right'], '"Fecc ak ñun" = dance with us.', "« Fecc ak ñun » = danse avec nous.")),
    (8, m(None, '"Woy" means ...?', '« Woy » veut dire ... ?', 'Song', ['Song', 'Drum', 'Flag', 'Robe'], ['Chant', 'Tambour', 'Drapeau', 'Boubou'])),
    (12, act(None, 'Demal ci ndeyjoor, Mbaye ngi tëgg sabar!', 'right', 'obinna', ['sit', 'left', 'dance'], 'Go right, Mbaye is drumming.', "Va à droite, Mbaye joue du sabar.")),
    (16, act(None, 'Nanu woy! Toogal.', 'sit', 'elder', ['stand', 'come', 'water'], '"Nanu woy" = let us sing: sit down for the song.', "« Nanu woy » = chantons : assieds-toi pour le chant.")),
    (19, ty(None, 'Say "play the sabar".', 'Dis « jouer du sabar ».', 'Tëgg sabar')),
])

A = 'wo-k7a3-'
A3 = topic(A, [
    ('Dewenati', 'Happy feast (may we see next year)', 'Bonne fête (à l\'année prochaine)', '"Dewenati!" = may we see next year\'s feast too: the feast-day wish.', "« Dewenati ! » = puissions-nous voir la fête l'an prochain : le vœu du jour de fête."),
    ('Dewenati ak jàmm', 'And next year in peace', "Et l'an prochain en paix", None, None),
    ('Baal ma àq', 'Forgive me my wrongs', 'Pardonne-moi mes torts', '"Baal ma àq" = forgive me what I owe you: on the feast morning people ask each other, and answer "Baal naa la".',
     "« Baal ma àq » = pardonne-moi mes torts : le matin de la fête on se le demande, et on répond « Baal naa la »."),
    ('Baal naa la', 'I forgive you', 'Je te pardonne', None, None),
    ('Def nga ko bu baax', 'Well done', 'Bravo', None, None),
    ('Barke', 'Blessing', 'Bénédiction', None, None),
], [
    (1, m(None, 'Maam greets you on the feast day: "Dewenati!" What do you answer?', 'Maam te salue le jour de fête : « Dewenati ! » Que réponds-tu ?', 'Dewenati ak jàmm',
          ['Dewenati ak jàmm', 'Jërëjëf lool', 'Fanaanal jàmm', 'Dem ak jàmm'], talk=talk('elder', 'Dewenati!', True, 'Dewenati ak jàmm!'))),
    (5, act(None, 'Def nga ko bu baax! Kaay fii!', 'come', 'obinna', ['sit', 'left', 'right'], 'Mbaye drummed well: come and congratulate him.', "Mbaye a bien joué : viens le féliciter.")),
    (9, m(None, 'On the feast morning Awa says to you "Baal ma àq." What does she ask?', 'Le matin de la fête Awa te dit « Baal ma àq. » Que demande-t-elle ?', 'To forgive her wrongs',
          ['To forgive her wrongs', 'To give her money', 'To dance with her', 'To go home'], ['De lui pardonner ses torts', 'De lui donner de l\'argent', 'De danser avec elle', 'De rentrer'],
          talk=talk('woman', 'Baal ma àq.', False, 'Baal naa la!'))),
    (13, m(None, 'Maam: "Yàlla na la Yàlla may barke!" What does he give you?', 'Maam : « Yàlla na la Yàlla may barke ! » Que te donne-t-il ?', 'A blessing', ['A blessing', 'Money', 'A drum', 'Food'],
           ['Une bénédiction', "De l'argent", 'Un tambour', 'De la nourriture'])),
    (17, ty(None, 'Wish everyone a happy feast.', 'Souhaite une bonne fête à tous.', 'Dewenati')),
])

A = 'wo-k7a4-'
A4 = topic(A, [
    ('Yàppu xar', 'Mutton, ram meat', 'Viande de mouton', '"Yàppu xar" = the meat of the ram: grilled, or cooked with onions and shared with neighbours and the poor.',
     "« Yàppu xar » = la viande du mouton : grillée, ou cuite aux oignons et partagée avec les voisins et les pauvres."),
    ('Dibi', 'Grilled meat', 'Viande grillée', None, None),
    ('Soble', 'Onion', 'Oignon', None, None),
    ('Bisaab', 'Hibiscus drink', 'Jus de bissap', None, None),
    ('Bokk', 'Share', 'Partager', None, None),
    ('Ñun ñépp', 'All of us', 'Nous tous', None, None),
], [
    (1, m(None, 'The feast plate: ram meat with onions. What is it?', "L'assiette de fête : de la viande de mouton aux oignons. Qu'est-ce ?", 'Yàppu xar',
          ['Yàppu xar', 'Kafe ak mburu', 'Ceere', 'Mburu'])),
    (5, kput(None, 'Tegal matt ci safara si, nanu togg yàpp wi.', 'wood', 'fire', 'woman', [('wood', 'pot'), ('salt', 'fire'), ('plate', 'table')], 'Wood on the fire for the meat.', "Du bois sur le feu pour la viande.")),
    (9, plates(None, 'Ñun ñépp ñu ngi ñëw! Indil ma juróom ñetti ndab.', 8, 'woman', 'Everyone is coming: eight plates ("juróom ñett" = five and three).', "Tout le monde vient : huit assiettes (« juróom ñett » = cinq et trois).")),
    (13, cook(None, 'Yàpp wi ñor na. Indil ko.', 'food', 'woman', ['plate', 'wood', 'pepper'], 'Bring the meat.', "Apporte la viande.")),
    (17, cook(None, 'Kaay lekk! Ñun ñépp!', 'eat', 'woman', ['sit', 'stand', 'water'], 'The feast: all of us, come and eat!', "Le festin : nous tous, venez manger !")),
])

A5 = revision('wo-k7a5-', [A1, A2, A3, A4])

A6 = day('wo-k7a6-', [
    (1, m(None, 'Tabaski morning. Awa greets you. What does she say?', 'Le matin de la Tabaski. Awa te salue. Que dit-elle ?', 'Dewenati!',
          ['Dewenati!', 'Fanaanal jàmm!', 'Maa ngi wàcc fii!', 'Yombal ko!'],
          talk=talk('woman', 'Dewenati!', True, 'Dewenati ak jàmm!'))),
    (4, cloth(None, 'May ma malaan bi, tey Tabaski la!', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], 'The malaan for the feast.', "Le malaan pour la fête.")),
    (7, act(None, 'Jógal! Julli gi dina tàmbali.', 'stand', 'elder', ['sit', 'come', 'dance'], 'Stand, the prayer starts.', "Lève-toi, la prière commence.", seated=True)),
    (10, act(None, 'Fecc ak ñun!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Dance with Mbaye.', "Danse avec Mbaye.")),
    (13, plates(None, 'Indil ma juróom benn ndab.', 6, 'woman', 'Six plates for the feast.', "Six assiettes pour le festin.")),
    (16, m(None, 'Mbaye stops drumming. What do you shout?', 'Mbaye arrête de jouer. Que cries-tu ?', 'Def nga ko bu baax!', ['Def nga ko bu baax!', 'Suur naa!', 'Xaar ma!', 'Mënuma!'])),
], [A1, A2, A3, A4])

A7 = boss('wo-k7a7-',
          m(None, 'The final test. Maam greets you: "Dewenati!" The right answer?', "L'épreuve finale. Maam te salue : « Dewenati ! » La bonne réponse ?", 'Dewenati ak jàmm',
            ['Dewenati ak jàmm', 'Jërëjëf lool', 'Baal naa la', 'Def nga ko bu baax'], talk=talk('elder', 'Dewenati, sama doom!', True)),
          m(None, 'Maam stands: "Léegi xarañ nga ci wolof!" What are you now?', 'Maam se lève : « Léegi xarañ nga ci wolof ! » Que es-tu maintenant ?', 'A Wolof expert',
            ['A Wolof expert', 'A visitor', 'A trader', 'A drummer'], ['Un expert du wolof', 'Un visiteur', 'Un commerçant', 'Un tambourineur'],
            ex='"Xarañ ci wolof" = expert in Wolof: the highest title!', exf="« Xarañ ci wolof » = expert du wolof : le plus haut titre !",
            talk=talk('elder', 'Léegi xarañ nga ci wolof!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('wo-k7a-1', 'Tabaski: the feast of the ram', 'Tabaski : la fête du mouton', A1),
      ('wo-k7a-2', 'Sabar: music and dance', 'Sabar : musique et danse', A2),
      ('wo-k7a-3', 'Dewenati! Feast wishes', 'Dewenati ! Les vœux de fête', A3),
      ('wo-k7a-4', 'Yàppu xar: the feast', 'Yàppu xar : le festin', A4),
      ('wo-k7a-5', 'Revision: the festival chest', 'Révision : le coffre de la fête', A5),
      ('wo-k7a-6', 'Tabaski day', 'Le jour de la Tabaski', A6),
      ('wo-k7a-7', 'The final test', "L'épreuve finale", A7)]

# ══ Section 2: Wolof names (Igbo: Chi names, family, blessing, market-day names, naming day) ══
A = 'wo-k7b1-'
B1 = topic(A, [
    ('Tur', 'Name, first name', 'Nom, prénom', None, None),
    ('Sant', 'Family name', 'Nom de famille', '"Sant" = the family name. People greet each other by it: "Ndiaye!", and the answer is the family\'s praise.',
     "« Sant » = le nom de famille. On se salue par lui : « Ndiaye ! », et on répond par la louange de la famille."),
    ('Naka nga tudd?', 'What is your name?', 'Comment tu t\'appelles ?', None, None),
    ('Ndiaye', 'Ndiaye (a family name)', 'Ndiaye (un nom de famille)', None, None),
    ('Diop', 'Diop (a family name)', 'Diop (un nom de famille)', None, None),
    ('Fall', 'Fall (a family name)', 'Fall (un nom de famille)', None, None),
], [
    (1, m(None, 'Maam Ndiaye, Awa Ndiaye, Moodu Ndiaye. Which part do they share?', 'Maam Ndiaye, Awa Ndiaye, Moodu Ndiaye. Quelle partie ont-ils en commun ?', 'The sant (family name)',
          ['The sant (family name)', 'The tur (first name)', 'The age', 'The town'], ['Le sant (nom de famille)', 'Le tur (prénom)', "L'âge", 'La ville'])),
    (4, m(None, '"Awa" is her ...?', '« Awa » est son ... ?', 'Tur', ['Tur', 'Sant', 'Mbubb', 'Ngénte'])),
    (8, m(None, 'A new friend asks "Naka nga tudd?" What does he want to know?', 'Un nouvel ami demande « Naka nga tudd ? » Que veut-il savoir ?', 'Your name',
          ['Your name', 'Your age', 'Your town', 'Your price'], ['Ton nom', 'Ton âge', 'Ta ville', 'Ton prix'])),
    (12, m(None, 'Which of these is a family name (sant)?', 'Lequel est un nom de famille (sant) ?', 'Diop', ['Diop', 'Awa', 'Moodu', 'Tabaski'])),
    (16, m(None, 'Moodu is the Wolof form of an Arabic name. Which one?', "Moodu est la forme wolof d'un prénom arabe. Lequel ?", 'Muhammad',
          ['Muhammad', 'Ibrahim', 'Musa', 'Yusuf'], ['Mohammed', 'Ibrahim', 'Moussa', 'Youssouf'],
          ex='Moodu (Mamadou) = Muhammad; Awa = Eve; many Wolof first names come from Arabic.', exf="Moodu (Mamadou) = Mohammed ; Awa = Ève ; beaucoup de prénoms wolof viennent de l'arabe.")),
    (19, ty(None, 'Type the family name "Fall".', 'Écris le nom de famille « Fall ».', 'Fall')),
])

A = 'wo-k7b2-'
B2 = topic(A, [
    ('Séex', 'Twin', 'Jumeau', None, None),
    ('Mag', 'Older sibling', 'Aîné(e)', None, None),
    ('Rakk', 'Younger sibling', 'Cadet(te)', None, None),
    ('Awa ak Adama', 'Awa and Adama (twin girls)', 'Awa et Adama (jumelles)', '"Awa ak Adama": twin girls are often named Awa and Adama (Eve and Adam).', "« Awa ak Adama » : les jumelles s'appellent souvent Awa et Adama (Ève et Adam)."),
    ('Assan ak Useyni', 'Assane and Ousseynou (twin boys)', 'Assane et Ousseynou (jumeaux)', None, None),
    ('Doom', 'Child', 'Enfant', None, None),
], [
    (1, m(None, 'Two babies are born together. What is a twin called?', 'Deux bébés naissent ensemble. Comment dit-on jumeau ?', 'Séex', ['Séex', 'Mag', 'Rakk', 'Gan'])),
    (5, m(None, 'Twin girls are born. Which names do families often give?', 'Des jumelles naissent. Quels prénoms donne-t-on souvent ?', 'Awa ak Adama', ['Awa ak Adama', 'Assan ak Useyni', 'Moodu ak Mbaye', 'Lëg ak Bukki'])),
    (9, m(None, 'Awa is 14, Moodu 12. Moodu is her ...?', 'Awa a 14 ans, Moodu 12. Moodu est son ... ?', 'Rakk', ['Rakk', 'Mag', 'Maam', 'Baay'])),
    (13, m(None, 'Twin boys are born. Which names fit?', 'Des jumeaux naissent. Quels prénoms conviennent ?', 'Assan ak Useyni', ['Assan ak Useyni', 'Awa ak Adama', 'Ndiaye ak Diop', 'Tur ak Sant'])),
    (17, m(None, 'Awa is older than Moodu. To Moodu she is his ...?', 'Awa est plus âgée que Moodu. Pour Moodu elle est sa ... ?', 'Mag', ['Mag', 'Rakk', 'Séex', 'Doom'])),
])

A = 'wo-k7b3-'
B3 = topic(A, [
    ('Ngénte', 'Naming day', 'Baptême', '"Ngénte" = the naming day, a week after the birth: the name is only told that day.', "« Ngénte » = le baptême, une semaine après la naissance : le nom n'est révélé que ce jour-là."),
    ('Liir', 'Baby', 'Bébé', None, None),
    ('Turandoo', 'Namesake', 'Homonyme', '"Turandoo" = the person the baby is named after: a relative or friend who stays close to the child all its life.',
     "« Turandoo » = la personne dont le bébé porte le nom : un parent ou un ami qui reste proche de l'enfant toute sa vie."),
    ('Njaboot', 'Family, household', 'Famille, foyer', None, None),
    ('Mbokk', 'Relative', 'Parent, proche', None, None),
    ('Barke', 'Blessing', 'Bénédiction', None, None),
], [
    (1, m(None, 'A week after the birth the family gathers and the baby\'s name is told. What is this day?', "Une semaine après la naissance la famille se réunit et on annonce le nom du bébé. Quel est ce jour ?", 'Ngénte',
          ['Ngénte', 'Tabaski', 'Marse', 'Tukki'])),
    (5, m(None, 'The baby is named after Maam. What is Maam to the baby?', "Le bébé porte le nom de Maam. Qu'est Maam pour le bébé ?", 'Turandoo',
          ['Turandoo', 'Séex', 'Rakk', 'Jaaykat'], ex='"Turandoo" = namesake: the baby and Maam share one name (tur).', exf="« Turandoo » = homonyme : le bébé et Maam partagent un nom (tur).")),
    (9, act(None, 'Yóbbul pañe bi ci yaayu liir bi.', 'basket', 'woman', ['sit', 'water', 'come'], "Carry the basket of gifts to the baby's mother.", "Porte le panier de cadeaux à la mère du bébé.")),
    (13, m(None, 'What is "njaboot"?', "Qu'est-ce que « njaboot » ?", 'Family', ['Family', 'Water', 'Name', 'Baby'], ['Famille', 'Eau', 'Nom', 'Bébé'])),
    (17, act(None, 'Duggal, toogal.', 'sit', 'elder', ['stand', 'come', 'water'], 'Come in and sit.', "Entre et assieds-toi.")),
])

A = 'wo-k7b4-'
B4 = topic(A, [
    ('Maa ngi tudd', 'My name is', "Je m'appelle", None, None),
    ('Juddu naa', 'I was born', 'Je suis né', None, None),
    ('Ci àjjuma laa juddu', 'I was born on Friday', 'Je suis né un vendredi', None, None),
    ('Sama mbokk', 'My relatives', 'Mes proches', None, None),
    ('Baay', 'Father', 'Père', None, None),
    ('Yaay', 'Mother', 'Mère', None, None),
], [
    (1, m(None, 'Mbaye introduces himself. What does he say first?', "Mbaye se présente. Que dit-il d'abord ?", 'Maa ngi tudd Mbaye', ['Maa ngi tudd Mbaye', 'Naka nga tudd Mbaye', 'Mbaye, kan la', 'Salaam aleekum Mbaye'])),
    (5, m(None, 'Mbaye: "Ci àjjuma laa juddu." When was he born?', 'Mbaye : « Ci àjjuma laa juddu. » Quand est-il né ?', 'Friday', ['Friday', 'Monday', 'Sunday', 'Saturday'],
          ['Vendredi', 'Lundi', 'Dimanche', 'Samedi'])),
    (9, m(None, 'Cousins, aunts and uncles are all your ...?', 'Les cousins, tantes et oncles sont tous tes ... ?', 'Mbokk', ['Mbokk', 'Gan', 'Séex', 'Jëndkat'])),
    (13, m(None, 'Which word is "father"?', 'Quel mot veut dire « père » ?', 'Baay', ['Baay', 'Yaay', 'Maam', 'Mag'])),
    (17, ty(None, 'Say you were born on Saturday.', 'Dis que tu es né un samedi.', 'Ci gaawu laa juddu')),
])

B5 = revision('wo-k7b5-', [B1, B2, B3, B4])

B6 = day('wo-k7b6-', [
    (1, m(None, "Awa's aunt had two babies at once, both girls. What are they called?", "La tante d'Awa a eu deux bébés d'un coup, deux filles. Comment s'appellent-elles ?", 'Awa ak Adama',
          ['Awa ak Adama', 'Assan ak Useyni', 'Lëg ak Bukki', 'Tur ak Sant'])),
    (4, act(None, 'Yóbbul pañe bi.', 'basket', 'woman', ['sit', 'water', 'come'], 'Bring the basket of gifts.', "Apporte le panier de cadeaux.")),
    (7, act(None, 'Dalal ak jàmm! Toogal.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit for the ngénte.', "Assieds-toi pour le baptême.")),
    (10, m(None, 'Maam gives the babies ...?', 'Maam donne aux bébés ... ?', 'Barke', ['Barke', 'Xaalis', 'Sabar', 'Séex'])),
    (13, plates(None, 'Indil ma juróom ndab.', 5, 'woman', 'Five plates for the guests.', "Cinq assiettes pour les invités.")),
    (16, m(None, 'A guest asks your name. What do you say?', 'Un invité demande ton nom. Que dis-tu ?', 'Maa ngi tudd ...', ['Maa ngi tudd ...', 'Naka nga tudd?', 'Juddu naa', 'Dewenati'])),
], [B1, B2, B3, B4])

B7 = boss('wo-k7b7-',
          m(None, 'The names test. The twin sister of Awa is called ...?', "L'épreuve des noms. La jumelle d'Awa s'appelle ... ?", 'Adama',
            ['Adama', 'Useyni', 'Ndiaye', 'Mbaye'], talk=talk('elder', 'Naka la tudd?', False)),
          m(None, 'Maam: "Xam nga sunu tur yi!" What does he say?', 'Maam : « Xam nga sunu tur yi ! » Que dit-il ?', 'You know our names!',
            ['You know our names!', 'You forgot your name!', 'You are a twin!', 'Go home!'], ['Tu connais nos prénoms !', 'Tu as oublié ton nom !', 'Tu es un jumeau !', 'Rentre !'],
            talk=talk('elder', 'Xam nga sunu tur yi!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('wo-k7b-1', 'Tur ak sant: first names and family names', 'Tur ak sant : prénoms et noms de famille', B1),
      ('wo-k7b-2', 'Séex: twins and siblings', 'Séex : jumeaux et frères et sœurs', B2),
      ('wo-k7b-3', 'Ngénte: the naming day', 'Ngénte : le baptême', B3),
      ('wo-k7b-4', 'Maa ngi tudd: telling your name', 'Maa ngi tudd : dire son nom', B4),
      ('wo-k7b-5', 'Revision: the names chest', 'Révision : le coffre des noms', B5),
      ('wo-k7b-6', 'A naming day', 'Un baptême', B6),
      ('wo-k7b-7', 'The names test', "L'épreuve des noms", B7)]

# ══ Section 3: léeb, folk tales (Igbo: akụkọ ifo, Mbe and the feast in the sky, the moral, tell your own) ══
A = 'wo-k7c1-'
C1 = topic(A, [
    ('Léeb', 'A folk tale', 'Un conte', '"Léeb" = a folk tale, told at night in the courtyard; the listeners answer the teller.', "« Léeb » = un conte, raconté le soir dans la cour ; le public répond au conteur."),
    ('Léeboon', 'A tale! (the opening call)', 'Un conte ! (appel d\'ouverture)', '"Léeboon!" = the teller opens; the listeners answer "Lippóon!"', "« Léeboon ! » = le conteur ouvre ; le public répond « Lippóon ! »"),
    ('Lippóon', "The listeners' reply", 'La réponse du public', None, None),
    ('Amoon na fi', 'Once there was', 'Il était une fois', '"Amoon na fi..." = there once was here...; the listeners answer "Daan na am" = so it was.', "« Amoon na fi... » = il y avait ici... ; le public répond « Daan na am » = il en était ainsi."),
    ('Lëg', 'Hare', 'Lièvre', None, None),
    ('Bukki', 'Hyena', 'Hyène', '"Bukki" = the hyena: greedy and foolish in the tales, always tricked by Lëg.', "« Bukki » = l'hyène : gourmande et sotte dans les contes, toujours trompée par Lëg."),
], [
    (1, m(None, 'At night Maam tells a tale. Who is the clever hero of Wolof tales?', 'Le soir Maam raconte un conte. Qui est le héros rusé des contes wolof ?', 'The hare',
          ['The hare', 'Moodu', 'The king', 'Baay Samba'], ['Le lièvre', 'Moodu', 'Le roi', 'Baay Samba'], talk=talk('elder', 'Déglu leen léeb bi!', False))),
    (4, act(None, 'Déglul! Toogal.', 'sit', 'elder', ['stand', 'come', 'water'], 'Listen: sit down.', "Écoute : assieds-toi.")),
    (8, m(None, 'Maam starts: "Léeboon!" What do the listeners answer?', 'Maam commence : « Léeboon ! » Que répond le public ?', 'Lippóon!',
          ['Lippóon!', 'Dewenati!', 'Suur naa!', 'Def nga ko bu baax!'], talk=talk('elder', 'Léeboon!', True, 'Lippóon!'))),
    (12, m(None, '"Amoon na fi" comes next. What does it mean?', '« Amoon na fi » vient ensuite. Que veut-il dire ?', 'Once there was',
           ['Once there was', 'The end', 'Tomorrow', 'Listen'], ['Il était une fois', 'Fin', 'Demain', 'Écoute'])),
    (16, m(None, 'Who is greedy and foolish in the tales?', 'Qui est gourmand et sot dans les contes ?', 'Bukki the hyena', ['Bukki the hyena', 'The hare', 'Maam', 'Mbaye'],
           ["Bukki l'hyène", 'Le lièvre', 'Maam', 'Mbaye'])),
])

A = 'wo-k7c2-'
C2 = topic(A, [
    ('Ndox amul', 'There is no water', "Il n'y a pas d'eau", None, None),
    ('Teen', 'Well', 'Puits', None, None),
    ('Gas', 'To dig', 'Creuser', None, None),
    ('Rab', 'Animal (wild)', 'Animal (sauvage)', None, None),
    ('Nataal', 'Figure, image', 'Figure, image', None, None),
    ('Taq', 'To stick', 'Coller', None, None),
], [
    (1, m(None, 'A great drought comes and the rivers are dry. The animals dig a well together. What does Lëg do?', 'Une grande sécheresse arrive et les rivières sont sèches. Les animaux creusent un puits ensemble. Que fait Lëg ?', 'He will not dig',
          ['He will not dig', 'He digs the most', 'He brings food', 'He sings for them'], ['Il ne veut pas creuser', 'Il creuse le plus', 'Il apporte à manger', 'Il chante pour eux'],
          talk=talk('elder', 'Ndox amul ci réew mi!', False))),
    (5, m(None, 'At night the water in the well goes down. Who comes to drink in secret?', "La nuit l'eau du puits baisse. Qui vient boire en cachette ?", 'Lëg',
          ['Lëg', 'The elephant', 'Maam', 'Mbaye'], ['Lëg', "L'éléphant", 'Maam', 'Mbaye'],
          ex='Lëg would not dig, but every night he drinks from the well (teen) the others dug.', exf="Lëg n'a pas voulu creuser, mais chaque nuit il boit au puits (teen) que les autres ont creusé.")),
    (9, road(None, 'Lëg ngi dem ca teen ba, jubal!', 'straight', 'Lëg goes to the well: straight down the road!', "Lëg va au puits : tout droit sur la route !")),
    (13, m(None, 'The animals make a figure (nataal) covered in sticky gum by the well. What happens to Lëg?', "Les animaux font une figure (nataal) couverte de gomme collante près du puits. Qu'arrive-t-il à Lëg ?", 'He gets stuck',
           ['He gets stuck', 'He flies away', 'He finds gold', 'He falls asleep'], ['Il reste collé', "Il s'envole", "Il trouve de l'or", "Il s'endort"],
           ex='"Taq" = stick: Lëg hits the figure and his paws stick to it.', exf="« Taq » = coller : Lëg frappe la figure et ses pattes y restent collées.")),
    (17, m(None, 'The animals dig in the drought. What do they dig?', 'Les animaux creusent pendant la sécheresse. Que creusent-ils ?', 'Teen', ['Teen', 'Nataal', 'Rab', 'Cin'])),
])

A = 'wo-k7c3-'
C3 = topic(A, [
    ('Xel', 'Cleverness, mind', 'Intelligence, esprit', None, None),
    ('Tayal', 'Laziness', 'Paresse', None, None),
    ('Dimbalante', 'To help one another', "S'entraider", None, None),
    ('Liggéey', 'Work', 'Travail', None, None),
    ('Ànd', 'Go together', 'Aller ensemble', None, None),
    ('Nit nittay garabam', 'A person is the remedy of a person', "L'homme est le remède de l'homme", '"Nit nittay garabam" = people need people: a famous Wolof saying.', "« Nit nittay garabam » = les gens ont besoin des gens : un dicton wolof célèbre."),
], [
    (1, m(None, 'What is the moral of the tale?', 'Quelle est la morale du conte ?', 'Help with the work if you want to share the reward',
          ['Help with the work if you want to share the reward', 'Hares are fast', 'Never drink water', 'Gum is bad'],
          ["Aide au travail si tu veux partager la récompense", 'Les lièvres sont rapides', "Ne bois jamais d'eau", 'La gomme est mauvaise'])),
    (5, m(None, 'Lëg would not dig. What was his fault?', "Lëg n'a pas voulu creuser. Quel était son défaut ?", 'Tayal', ['Tayal', 'Xel', 'Dimbalante', 'Ànd'])),
    (9, m(None, 'Lëg is small, but in most tales he wins with ...?', 'Lëg est petit, mais dans la plupart des contes il gagne avec ... ?', 'Xel', ['Xel', 'Nataal', 'Teen', 'Sabar'])),
    (13, act(None, 'Nanu dimbalante! Yóbbul pañe bi.', 'basket', 'woman', ['sit', 'water', 'come'], '"Nanu dimbalante" = let us help each other: carry the basket.', "« Nanu dimbalante » = entraidons-nous : porte le panier.")),
    (17, ty(None, 'Type the Wolof for "to help one another".', 'Écris le mot wolof pour « s\'entraider ».', 'Dimbalante')),
])

A = 'wo-k7c4-'
C4 = topic(A, [
    ('Foofa la léeb doxe tàbbi géej', 'There the tale went into the sea (the end)', 'Là le conte est entré dans la mer (fin)',
     '"Foofa la léeb doxe tàbbi géej" = there the tale walked into the sea: the closing words of a Wolof tale.', "« Foofa la léeb doxe tàbbi géej » = là le conte est parti dans la mer : les mots de fin d'un conte wolof."),
    ('Neex na', 'It is nice', "C'est bon, c'est agréable", None, None),
    ('Léebal nu', 'Tell us a tale', 'Raconte-nous un conte', None, None),
    ('Nettali', 'Tell, recount', 'Raconter', None, None),
    ('Ba noppi', 'Then, after that', 'Ensuite, après', None, None),
    ('Waatal', 'Again, repeat', 'Encore, répète', None, None),
], [
    (1, m(None, 'Maam ends: "Foofa la léeb doxe tàbbi géej." What does he say?', 'Maam finit : « Foofa la léeb doxe tàbbi géej. » Que dit-il ?', 'The tale is finished',
          ['The tale is finished', 'Go to sleep now', 'Pay for the tale', 'Forget the tale'], ['Le conte est fini', 'Dormez maintenant', 'Payez le conte', 'Oubliez le conte'],
          talk=talk('elder', 'Foofa la léeb doxe tàbbi géej!', True))),
    (5, m(None, 'The children loved it: "Waatal! Waatal!" What do they want?', 'Les enfants ont adoré : « Waatal ! Waatal ! » Que veulent-ils ?', 'Again!', ['Again!', 'Food!', 'Sleep!', 'Quiet!'],
          ['Encore !', 'À manger !', 'Dormir !', 'Silence !'])),
    (9, m(None, 'Maam: "Léegi yow, léebal nu!" What should you do?', 'Maam : « Léegi yow, léebal nu ! » Que dois-tu faire ?', 'Tell your own tale', ['Tell your own tale', 'Go home', 'Eat', 'Dance'],
          ['Raconter ton conte', 'Rentrer', 'Manger', 'Danser'])),
    (13, m(None, 'How do you start your own tale?', 'Comment commences-tu ton conte ?', 'Léeboon!', ['Léeboon!', 'Foofa la léeb doxe tàbbi géej', 'Dewenati', 'Fanaanal jàmm'])),
    (17, act(None, 'Sa léeb neex na! Fecc!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Your tale was great: dance!', "Ton conte était super : danse !")),
])

C5 = revision('wo-k7c5-', [C1, C2, C3, C4])

C6 = day('wo-k7c6-', [
    (1, m(None, 'After the feast, everyone sits in the courtyard. Maam: "Déglu leen!" What comes?', 'Après la fête, tout le monde est dans la cour. Maam : « Déglu leen ! » Que vient-il ?', 'A tale',
          ['A tale', 'A meal', 'A drum', 'A test'], ['Un conte', 'Un repas', 'Un tambour', 'Une épreuve'])),
    (4, act(None, 'Déglul! Toogal.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit for the tale.', "Assieds-toi pour le conte.")),
    (7, m(None, 'Maam opens the tale. What does he say?', 'Maam ouvre le conte. Que dit-il ?', 'Léeboon!', ['Léeboon!', 'Foofa la léeb doxe tàbbi géej', 'Def nga ko bu baax', 'Maa ngi wàcc fii'])),
    (10, m(None, 'In the tale, how do the animals catch Lëg at the well?', 'Dans le conte, comment les animaux attrapent-ils Lëg au puits ?', 'With a sticky gum figure',
           ['With a sticky gum figure', 'With a net', 'With a song', 'They ask the king'],
           ['Avec une figure de gomme collante', 'Avec un filet', 'Avec un chant', 'Ils demandent au roi'])),
    (13, act(None, 'Nanu dimbalante! Yóbbul pañe bi.', 'basket', 'woman', ['sit', 'water', 'come'], 'Help one another.', "Entraidez-vous.")),
    (16, m(None, 'Maam closes the tale. What does he say?', 'Maam termine le conte. Que dit-il ?', 'Foofa la léeb doxe tàbbi géej', ['Foofa la léeb doxe tàbbi géej', 'Léeboon', 'Amoon na fi', 'Déglul'])),
], [C1, C2, C3, C4])

C7 = boss('wo-k7c7-',
          m(None, 'The tale test. Why did Lëg get stuck by the well?', "L'épreuve des contes. Pourquoi Lëg est-il resté collé près du puits ?", 'He would not dig, but came to steal the water',
            ['He would not dig, but came to steal the water', 'He dug too deep', 'He was asleep', 'The king caught him'],
            ["Il n'a pas voulu creuser, mais il est venu voler l'eau", 'Il a creusé trop profond', 'Il dormait', "Le roi l'a attrapé"],
            talk=talk('elder', 'Lan la Lëg def?', False)),
          m(None, 'Maam: "Xam nga léeb!" What are you?', 'Maam : « Xam nga léeb ! » Que es-tu ?', 'A good storyteller',
            ['A good storyteller', 'A hare', 'A drummer', 'A cook'], ['Un bon conteur', 'Un lièvre', 'Un tambourineur', 'Un cuisinier'],
            talk=talk('elder', 'Xam nga léeb!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('wo-k7c-1', 'Léeboon! Opening a tale', 'Léeboon ! Ouvrir un conte', C1),
      ('wo-k7c-2', 'Lëg and the well in the drought', 'Lëg et le puits de la sécheresse', C2),
      ('wo-k7c-3', 'Xel ak tayel: the moral', 'Xel ak tayel : la morale', C3),
      ('wo-k7c-4', 'Foofa la léeb doxe tàbbi géej: closing and telling your own', 'Foofa la léeb doxe tàbbi géej : finir et raconter le tien', C4),
      ('wo-k7c-5', 'Revision: the tales chest', 'Révision : le coffre des contes', C5),
      ('wo-k7c-6', 'Tales in the courtyard', 'Contes dans la cour', C6),
      ('wo-k7c-7', 'The tale test', "L'épreuve des contes", C7)]

if __name__ == '__main__':
    lk.write(START, END, 7, {1: S1, 2: S2, 3: S3})
    # the old filler lessons the new course replaces (12/16)
    lk.drop_old(['wo-vocab-1-1', 'wo-vocab-1-2'])
