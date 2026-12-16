"""Zulu stage 7, Umkhosi (the festival): 3 sections x 7 lessons (12/13, notes/zulu-plan.md).
  1 The festival (Heritage Day / Usuku Lwamagugu in the village: Themba's isigubhu + ingoma dance, izibongo praise poetry,
    festival wishes Halala / Siyakuhalalisela, the feast: inyama on the fire, umngqusho, ujeqe)
  2 Zulu names (meaning names: Sipho gift, Themba hope, Thandeka lovable, Sibusiso blessing, Lindiwe awaited, Nkosinathi;
    isibongo clan names greeted with izithakazelo; naming a baby)
  3 Izinganekwane: folk tales (Kwesukela! -> Cosu!, uChakijana the little trickster, the big animals, the moral,
    Cosu cosu iyaphela; final title Ingcweti YesiZulu)
Run AFTER zulu_stage6.py:  python art/lessons/zulu_stage7.py      Every line needs native review."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


zk, z3, z4, z6 = load('zk', 'zulu_kit.py'), load('z3', 'zulu_stage3.py'), load('z4', 'zulu_stage4.py'), load('z6', 'zulu_stage6.py')
m, ty, talk, road, act, room, WHO = zk.m, zk.ty, zk.talk, zk.road, zk.act, zk.room, zk.WHO
topic, day, revision, boss = zk.topic, zk.day, zk.revision, zk.boss
cook, cloth, plates, kput = z3.cook, z4.cloth, z6.plates, z6.kput
START, END = '  // >>> stage-7 (art/lessons/zulu_stage7.py)', '  // <<< stage-7'

# ══ Section 1: the festival ═══════════════════════════════════════════════════════════════════════════════════
A = 'zu-k7a1-'
A1 = topic(A, [
    ('Umkhosi', 'Festival, celebration', 'Fête, festival', None, None),
    ('Amagugu', 'Heritage, treasures', 'Patrimoine, trésors', '"Usuku Lwamagugu" = Heritage Day, 24 September: people wear traditional dress and celebrate.', "« Usuku Lwamagugu » = la Journée du patrimoine, le 24 septembre : on porte les habits traditionnels et on fait la fête."),
    ('Umncintiswano', 'Competition', 'Concours', None, None),
    ('Wina', 'Win', 'Gagner', None, None),
    ('Umnqobi', 'Winner', 'Gagnant', None, None),
    ('Siyakuhalalisela', 'Congratulations', 'Félicitations', '"Siyakuhalalisela" = we congratulate you; the short cheer is "Halala!"', "« Siyakuhalalisela » = nous te félicitons ; le cri court est « Halala ! »"),
], [
    (1, m(None, 'The village is full of people in beads and skins. Mkhulu: "Namuhla wusuku lwamagugu!" What is today?', "Le village est plein de gens en perles et en peaux. Mkhulu : « Namuhla wusuku lwamagugu ! » Qu'est-ce aujourd'hui ?",
          'Heritage Day', ['Heritage Day', 'A school test', 'Market day', 'A rainy day'], ['La Journée du patrimoine', 'Un examen', 'Jour de marché', 'Un jour de pluie'],
          talk=talk('elder', 'Namuhla wusuku lwamagugu!', True, 'Halala!'))),
    (5, m(None, 'Groups of dancers compete to dance best. What is it?', 'Des groupes de danseurs rivalisent. Qu\'est-ce que c\'est ?', 'Umncintiswano', ['Umncintiswano', 'Umngqusho', 'Umshanelo', 'Umcamelo'])),
    (9, m(None, "Themba's group wins. What do you shout?", 'Le groupe de Themba gagne. Que cries-tu ?', 'Halala!', ['Halala!', 'Uxolo!', 'Sala kahle!', 'Ngicela ukwehla lapha!'])),
    (13, m(None, 'Themba is the umnqobi. What is he?', "Themba est l'umnqobi. Qu'est-il ?", 'The winner', ['The winner', 'The loser', 'The teacher', 'The driver'], ['Le gagnant', 'Le perdant', "L'enseignant", 'Le chauffeur'])),
    (17, act(None, 'Siyakuhalalisela! Woza lapha!', 'come', 'obinna', ['sit', 'left', 'right'], 'Themba won: come and congratulate him.', "Themba a gagné : viens le féliciter.")),
])

A = 'zu-k7a2-'
A2 = topic(A, [
    ('Isigubhu', 'Drum', 'Tambour', None, None),
    ('Ingoma', 'Song; dance', 'Chant ; danse', '"Ingoma" = song, and also the traditional Zulu dance with high kicks and stamps.', "« Ingoma » = chant, et aussi la danse zouloue traditionnelle aux coups de pied hauts."),
    ('Gida', 'Dance', 'Danse', None, None),
    ('Cula', 'Sing', 'Chante', None, None),
    ('Shaya', 'Beat, hit', 'Frappe', None, None),
    ('Izibongo', 'Praise poetry', 'Poésie de louange', '"Izibongo" = praise poems; the imbongi (praise poet) shouts them for a chief or a family.', "« Izibongo » = poèmes de louange ; l'imbongi les clame pour un chef ou une famille."),
], [
    (1, m(None, 'Themba beats his isigubhu. What is he playing?', 'Themba frappe son isigubhu. De quoi joue-t-il ?', 'A drum', ['A drum', 'A flute', 'A guitar', 'A bell'], ['Un tambour', 'Une flûte', 'Une guitare', 'Une cloche'])),
    (4, act(None, 'Gida! Gida nathi!', 'dance', 'obinna', ['sit', 'left', 'right'], '"Gida nathi" = dance with us.', "« Gida nathi » = danse avec nous.")),
    (8, m(None, 'In the ingoma dance, the dancer kicks a leg high and stamps it down. What does the stamp make?', 'Dans la danse ingoma, le danseur lève la jambe et frappe le sol. Que fait ce coup ?', 'A loud beat with the drum',
          ['A loud beat with the drum', 'Silence', 'Rain', 'A song'], ['Un grand battement avec le tambour', 'Le silence', 'La pluie', 'Un chant'])),
    (12, act(None, 'Iya kwesokudla, Themba ushaya isigubhu!', 'right', 'obinna', ['sit', 'left', 'dance'], 'Go right, Themba is drumming.', "Va à droite, Themba joue du tambour.")),
    (16, m(None, 'An old man stands and shouts proud verses about the family. What is he doing?', 'Un vieil homme se lève et clame des vers fiers sur la famille. Que fait-il ?', 'Izibongo',
           ['Izibongo', 'Izicathulo', 'Izinyo', 'Izitsha'])),
    (19, act(None, 'Masicule! Hlala phansi.', 'sit', 'elder', ['stand', 'come', 'water'], '"Masicule" = let us sing: sit down for the song.', "« Masicule » = chantons : assieds-toi pour le chant.")),
])

A = 'zu-k7a3-'
A3 = topic(A, [
    ('Halala!', 'Hooray! Well done!', 'Bravo ! Hourra !', None, None),
    ('Usuku olumnandi', 'Have a nice day', 'Bonne journée de fête', None, None),
    ('Jabula', 'Be happy, rejoice', 'Réjouis-toi', None, None),
    ('Injabulo', 'Joy', 'Joie', None, None),
    ('Siyabonga', 'We thank you', 'Nous te remercions', '"Siyabonga" = we thank: the whole family thanks you.', "« Siyabonga » = nous remercions : toute la famille te remercie."),
    ('Ngikufisela', 'I wish you', 'Je te souhaite', None, None),
], [
    (1, m(None, 'Nomsa greets you at the festival: "Usuku olumnandi!" You answer:', 'Nomsa te salue à la fête : « Usuku olumnandi ! » Tu réponds :', 'Nawe!', ['Nawe!', 'Uxolo!', 'Ngiyagula!', 'Kuphelile!'],
          talk=talk('woman', 'Usuku olumnandi!', True, 'Nawe!'))),
    (5, m(None, 'What is "injabulo"?', 'Que veut dire « injabulo » ?', 'Joy', ['Joy', 'Rain', 'Hunger', 'A drum'], ['La joie', 'La pluie', 'La faim', 'Un tambour'])),
    (9, m(None, 'Mkhulu: "Ngikufisela impilo ende." What does he wish you?', 'Mkhulu : « Ngikufisela impilo ende. » Que te souhaite-t-il ?', 'A long life', ['A long life', 'A big house', 'A new hat', 'Good food'],
          ['Une longue vie', 'Une grande maison', 'Un nouveau chapeau', 'Un bon repas'], ex='"Impilo ende" = a long life (impilo = life, health).', exf="« Impilo ende » = une longue vie.")),
    (13, ty(None, 'Shout: Hooray!', 'Crie : Bravo !', 'Halala')),
    (17, m(None, 'The whole family thanks you for helping. What do they say?', 'Toute la famille te remercie de ton aide. Que disent-ils ?', 'Siyabonga!', ['Siyabonga!', 'Ngiyagula!', 'Linda!', 'Angazi!'])),
])

A = 'zu-k7a4-'
A4 = topic(A, [
    ('Idili', 'Feast', 'Festin', None, None),
    ('Osa', 'Roast, grill', 'Griller', '"Ukosa inyama" = to grill meat over the fire: the heart of every celebration.', "« Ukosa inyama » = griller la viande sur le feu : le cœur de chaque fête."),
    ('Umndeni', 'Family', 'Famille', None, None),
    ('Izivakashi', 'Guests', 'Invités', None, None),
    ('Abaningi', 'Many (people)', 'Beaucoup (de gens)', None, None),
    ('Yabelana', 'Share', 'Partager', None, None),
], [
    (1, kput(None, 'Faka izinkuni emlilweni, sizokosa inyama.', 'wood', 'fire', 'woman', [('wood', 'pot'), ('salt', 'fire'), ('plate', 'table')], 'Wood on the fire: we will grill meat.', "Du bois dans le feu : on va griller la viande.")),
    (5, kput(None, 'Faka usawoti esitshulwini.', 'salt', 'pot', 'woman', [('salt', 'fire'), ('pepper', 'pot'), ('plate', 'table')], 'Salt into the stew.', "Le sel dans le ragoût.")),
    (9, plates(None, 'Izivakashi ziningi! Letha amapuleti ayisishiyagalombili.', 8, 'woman', 'Many guests: eight plates.', "Beaucoup d'invités : huit assiettes.")),
    (13, m(None, 'At a feast, everyone eats from the same food. What is the custom?', 'Au festin, tout le monde mange de la même nourriture. Quelle est la coutume ?', 'Share with everyone',
           ['Share with everyone', 'Eat alone', 'Hide the meat', 'Only elders eat'], ['Partager avec tous', 'Manger seul', 'Cacher la viande', 'Seuls les anciens mangent'],
           ex='"Siyabelana" = we share: no one leaves a feast hungry.', exf="« Siyabelana » = nous partageons : personne ne repart affamé.")),
    (17, cook(None, 'Idili selilungile! Thatha, uhlale. Masidle!', 'eat', 'woman', ['sit', 'stand', 'water'], 'The feast is ready: let us eat!', "Le festin est prêt : mangeons !")),
])

A5 = revision('zu-k7a5-', [A1, A2, A3, A4])

A6 = day('zu-k7a6-', [
    (1, m(None, 'Heritage Day morning. Nomsa: "Usuku olumnandi!" You answer:', 'Matin de la Journée du patrimoine. Nomsa : « Usuku olumnandi ! » Tu réponds :', 'Nawe!', ['Nawe!', 'Ngiyagula!', 'Linda!', 'Kuphelile!'])),
    (4, cloth(None, 'Nginike indwangu yesishweshwe.', 'akwa', 'woman', ['okpu', 'shoes', 'ichafu'], 'Shweshwe cloth for the festival.', "Du tissu shweshwe pour la fête.")),
    (7, road(None, 'Umkhosi uphambili. Qonda!', 'straight', 'The festival: straight on.', "La fête : tout droit.")),
    (10, act(None, 'Gida! Gida nathi!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Dance with Themba.', "Danse avec Themba.")),
    (13, m(None, "Themba's group wins the dance. You shout:", 'Le groupe de Themba gagne la danse. Tu cries :', 'Halala!', ['Halala!', 'Uxolo!', 'Shesha!', 'Ngisuthi!'])),
    (16, kput(None, 'Faka izinkuni emlilweni.', 'wood', 'fire', 'woman', [('wood', 'table'), ('pepper', 'fire'), ('plate', 'pot')], 'Wood for the feast fire.', "Du bois pour le feu du festin.")),
    (19, cook(None, 'Idili selilungile! Thatha, uhlale. Masidle!', 'eat', 'woman', ['sit', 'stand', 'water'], 'Feast time!', "C'est le festin !")),
], [A1, A2, A3, A4])

A7 = boss('zu-k7a7-',
          m(None, 'The festival test. Someone wins. What do you say?', "L'épreuve de la fête. Quelqu'un gagne. Que dis-tu ?", 'Siyakuhalalisela!', ['Siyakuhalalisela!', 'Ululame masinyane!', 'Uhambe kahle!', 'Ngicela ukwehla lapha!']),
          m(None, 'Mkhulu: "Manje uyingcweti yesiZulu!" What are you now?', 'Mkhulu : « Manje uyingcweti yesiZulu ! » Que es-tu maintenant ?', 'A master of Zulu',
            ['A master of Zulu', 'A Zulu beginner', 'A visitor', 'A drummer'], ['Un maître du zoulou', 'Un débutant', 'Un visiteur', 'Un tambourineur'],
            ex='"Ingcweti yesiZulu" = master of the Zulu language: the highest title!', exf="« Ingcweti yesiZulu » = maître de la langue zouloue : le plus haut titre !",
            talk=talk('elder', 'Manje uyingcweti yesiZulu!', True, 'Ngiyabonga, Mkhulu!')),
          [A1, A2, A3, A4], A6)

S1 = [('zu-k7a-1', 'Usuku Lwamagugu: Heritage Day', 'Usuku Lwamagugu : la Journée du patrimoine', A1),
      ('zu-k7a-2', 'Isigubhu nengoma: drum and dance', 'Isigubhu nengoma : tambour et danse', A2),
      ('zu-k7a-3', 'Halala! Festival wishes', 'Halala ! Les vœux de fête', A3),
      ('zu-k7a-4', 'Idili: the feast', 'Idili : le festin', A4),
      ('zu-k7a-5', 'Revision: the festival chest', 'Révision : le coffre de la fête', A5),
      ('zu-k7a-6', 'Usuku lomkhosi: festival day', 'Usuku lomkhosi : le jour de la fête', A6),
      ('zu-k7a-7', 'Isivivinyo sokugcina: the final test', "Isivivinyo sokugcina : l'épreuve finale", A7)]

# ══ Section 2: Zulu names ═════════════════════════════════════════════════════════════════════════════════════
A = 'zu-k7b1-'
B1 = topic(A, [
    ('Igama', 'Name', 'Nom', None, None),
    ('Isipho', 'Gift', 'Cadeau', '"Sipho" (a name) comes from "isipho" = gift: the child is a gift.', "« Sipho » vient de « isipho » = cadeau : l'enfant est un cadeau."),
    ('Ithemba', 'Hope', 'Espoir', None, None),
    ('Isibusiso', 'Blessing', 'Bénédiction', None, None),
    ('Uthando', 'Love', 'Amour', None, None),
    ('Lindiwe', 'Awaited (a name)', 'Attendue (un prénom)', '"Lindiwe" = the one we waited for.', "« Lindiwe » = celle qu'on attendait."),
], [
    (1, m(None, 'Sipho says his name comes from "isipho". What does it mean?', 'Sipho dit que son prénom vient de « isipho ». Que veut-il dire ?', 'Gift', ['Gift', 'Hope', 'Love', 'Blessing'],
          ['Cadeau', 'Espoir', 'Amour', 'Bénédiction'], talk=talk('ugo', 'Igama lami lisho isipho.', True))),
    (5, m(None, 'Themba was born when the family needed hope. His name comes from ...', "Themba est né quand la famille avait besoin d'espoir. Son prénom vient de ...", 'Ithemba', ['Ithemba', 'Isipho', 'Uthando', 'Isibusiso'])),
    (9, m(None, 'A baby girl is named Thandeka. Which word is inside her name?', 'Une petite fille s\'appelle Thandeka. Quel mot est dans son prénom ?', 'Uthando', ['Uthando', 'Ithemba', 'Isipho', 'Ikhaya'],
          ex='Thandeka = lovable: from thanda (love).', exf="Thandeka = aimable : de thanda (aimer).")),
    (13, m(None, 'Sibusiso: which word is in this name?', 'Sibusiso : quel mot est dans ce prénom ?', 'Isibusiso', ['Isibusiso', 'Isipho', 'Isitulo', 'Isisu'])),
    (17, m(None, 'Lindiwe was born after her parents waited many years. Her name means ...', 'Lindiwe est née après des années d\'attente. Son prénom veut dire ...', 'The awaited one',
           ['The awaited one', 'The strong one', 'The last one', 'The quiet one'], ["Celle qu'on attendait", 'La forte', 'La dernière', 'La calme'])),
])

A = 'zu-k7b2-'
B2 = topic(A, [
    ('Isibongo', 'Clan name, surname', 'Nom de clan', '"Isibongo" = the clan name (Ndlovu, Dlamini, Zulu...): it links you to all your ancestors.', "« Isibongo » = le nom de clan (Ndlovu, Dlamini, Zulu...) : il te relie à tous tes ancêtres."),
    ('Izithakazelo', 'Clan praise names', 'Noms de louange du clan', '"Izithakazelo" = praise names of a clan, used to greet or thank someone with great respect.', "« Izithakazelo » = noms de louange d'un clan, pour saluer ou remercier avec grand respect."),
    ('Indlovu', 'Elephant', 'Éléphant', None, None),
    ('Okhokho', 'Ancestors', 'Ancêtres', None, None),
    ('Umndeni', 'Family', 'Famille', None, None),
    ('Ungubani?', 'Who are you?', 'Qui es-tu ?', None, None),
], [
    (1, m(None, 'Mkhulu Ndlovu. Which part is his isibongo (clan name)?', "Mkhulu Ndlovu. Quelle partie est son isibongo (nom de clan) ?", 'Ndlovu', ['Ndlovu', 'Mkhulu', 'Both', 'Neither'],
          ['Ndlovu', 'Mkhulu', 'Les deux', 'Aucun'], ex='Mkhulu = grandfather; Ndlovu = his clan, the elephant clan.', exf="Mkhulu = grand-père ; Ndlovu = son clan, le clan de l'éléphant.")),
    (5, m(None, '"Ndlovu" means ...', '« Ndlovu » veut dire ...', 'Elephant', ['Elephant', 'Lion', 'Bird', 'Goat'], ['Éléphant', 'Lion', 'Oiseau', 'Chèvre'])),
    (9, m(None, 'You thank Mkhulu with his clan name: "Ngiyabonga, Ndlovu!" How does he feel?', 'Tu remercies Mkhulu par son nom de clan : « Ngiyabonga, Ndlovu ! » Comment se sent-il ?', 'Very respected',
          ['Very respected', 'Angry', 'Confused', 'Sad'], ['Très respecté', 'Fâché', 'Perdu', 'Triste'], talk=talk('elder', 'Yebo, mntanami! Unenhlonipho!', True))),
    (13, m(None, 'Who are "okhokho"?', 'Qui sont les « okhokho » ?', 'The ancestors', ['The ancestors', 'The children', 'The guests', 'The teachers'], ['Les ancêtres', 'Les enfants', 'Les invités', 'Les enseignants'])),
    (17, ty(None, 'Ask a new friend: Who are you?', 'Demande à un nouvel ami : qui es-tu ?', 'Ungubani')),
])

A = 'zu-k7b3-'
B3 = topic(A, [
    ('Ingane', 'Child, baby', 'Enfant, bébé', None, None),
    ('Usana', 'Baby', 'Bébé', None, None),
    ('Zalwa', 'Be born', 'Naître', None, None),
    ('Igama lakhe', 'His / her name', 'Son nom', None, None),
    ('Ugogo', 'Grandmother', 'Grand-mère', None, None),
    ('Umkhulu', 'Grandfather', 'Grand-père', None, None),
], [
    (1, m(None, 'Nomsa: "Usana luzelwe izolo!" What happened?', 'Nomsa : « Usana luzelwe izolo ! » Que s\'est-il passé ?', 'A baby was born yesterday',
          ['A baby was born yesterday', 'A baby is sick', 'A baby is lost', 'A baby is sleeping'], ['Un bébé est né hier', 'Un bébé est malade', 'Un bébé est perdu', 'Un bébé dort'],
          talk=talk('woman', 'Usana luzelwe izolo!', True, 'Halala!'))),
    (5, m(None, 'Who often chooses the baby\'s name in a Zulu family?', 'Qui choisit souvent le prénom du bébé dans une famille zouloue ?', 'The grandparents or the father',
          ['The grandparents or the father', 'The teacher', 'The shopkeeper', 'The driver'], ['Les grands-parents ou le père', "L'enseignant", 'Le commerçant', 'Le chauffeur'])),
    (9, m(None, 'Gogo: "Igama lakhe nguSibusiso." What is the baby called?', 'Gogo : « Igama lakhe nguSibusiso. » Comment s\'appelle le bébé ?', 'Sibusiso', ['Sibusiso', 'Gogo', 'Igama', 'Lakhe'])),
    (13, act(None, 'Thwala ubhasikidi kaGogo.', 'basket', 'woman', ['sit', 'water', 'kola'], "Carry Gogo's basket of gifts for the baby.", "Porte le panier de cadeaux de Gogo pour le bébé.")),
    (17, m(None, 'What do you say to the new parents?', 'Que dis-tu aux nouveaux parents ?', 'Siyakuhalalisela!', ['Siyakuhalalisela!', 'Ululame masinyane!', 'Sala kahle!', 'Angazi!'])),
])

A = 'zu-k7b4-'
B4 = topic(A, [
    ('Mandla', 'Power, strength (a name)', 'Force (un prénom)', None, None),
    ('Nkosinathi', 'The Lord is with us (a name)', 'Le Seigneur est avec nous (un prénom)', None, None),
    ('Busisiwe', 'Blessed (a name)', 'Bénie (un prénom)', None, None),
    ('Nomsa', 'Mother of kindness (a name)', 'Mère de bonté (un prénom)', '"No-" at the start of a girl\'s name = mother of: Nomsa = mother of mercy, kindness.', "« No- » au début d'un prénom de fille = mère de : Nomsa = mère de bonté."),
    ('Lisho', 'It means', 'Il veut dire', None, None),
    ('Lithini?', 'What does it say?', 'Que dit-il ?', None, None),
], [
    (1, m(None, 'Ask Nomsa what her name means:', 'Demande à Nomsa ce que veut dire son prénom :', 'Igama lakho lisho ukuthini?', ['Igama lakho lisho ukuthini?', 'Ungubani?', 'Malini?', 'Ikuphi?'],
          talk=talk('woman', 'Igama lami lisho umama womusa.', True))),
    (5, m(None, 'A strong baby boy is named Mandla. What does it mean?', 'Un bébé fort s\'appelle Mandla. Que veut dire ce prénom ?', 'Strength', ['Strength', 'Gift', 'Hope', 'Joy'], ['Force', 'Cadeau', 'Espoir', 'Joie'])),
    (9, m(None, 'Many girls\' names start with "No-" (Nomsa, Nomvula). What does "No-" mean?', 'Beaucoup de prénoms de filles commencent par « No- ». Que veut dire « No- » ?', 'Mother of', ['Mother of', 'Daughter of', 'Never', 'New'],
          ['Mère de', 'Fille de', 'Jamais', 'Nouveau'], ex='Nomvula = mother of rain (born on a rainy day).', exf="Nomvula = mère de la pluie (née un jour de pluie).")),
    (13, m(None, 'Nkosinathi: "Nkosi" = Lord, "nathi" = with us. The name means ...', 'Nkosinathi : « Nkosi » = Seigneur, « nathi » = avec nous. Le prénom veut dire ...', 'The Lord is with us',
           ['The Lord is with us', 'Go with us', 'We are kings', 'The lion is near'], ['Le Seigneur est avec nous', 'Viens avec nous', 'Nous sommes rois', 'Le lion est près'])),
    (17, ty(None, 'Say: my name means gift.', 'Dis : mon prénom veut dire cadeau.', 'Igama lami lisho isipho')),
])

B5 = revision('zu-k7b5-', [B1, B2, B3, B4])

B6 = day('zu-k7b6-', [
    (1, m(None, 'A new baby in the family! Nomsa: "Usana luzelwe!" You say:', 'Un bébé dans la famille ! Nomsa : « Usana luzelwe ! » Tu dis :', 'Halala!', ['Halala!', 'Uxolo!', 'Linda!', 'Ngiyagula!'])),
    (4, road(None, 'Ekhaya likaGogo likwesobunxele.', 'left', "Gogo's house: to the left.", "La maison de Gogo : à gauche.")),
    (7, act(None, 'Ngena, uhlale phansi.', 'sit', 'elder', ['stand', 'come', 'water'], 'Come in and sit.', "Entre et assieds-toi.")),
    (10, m(None, 'Gogo: "Igama lakhe nguLindiwe." Why that name?', 'Gogo : « Igama lakhe nguLindiwe. » Pourquoi ce prénom ?', 'The family waited a long time for her',
           ['The family waited a long time for her', 'She is very strong', 'It rained that day', 'She is a twin'], ["La famille l'a attendue longtemps", 'Elle est très forte', 'Il a plu ce jour-là', "C'est une jumelle"])),
    (13, m(None, 'You thank Mkhulu Ndlovu with respect:', 'Tu remercies Mkhulu Ndlovu avec respect :', 'Ngiyabonga, Ndlovu!', ['Ngiyabonga, Ndlovu!', 'Sawubona, mngane!', 'Shesha, Ndlovu!', 'Malini, Ndlovu?'])),
    (16, plates(None, 'Izivakashi! Letha amapuleti amane.', 4, 'woman', 'Four plates for the guests.', "Quatre assiettes pour les invités.")),
    (19, m(None, 'Leaving, you wish the baby a long life:', 'En partant, tu souhaites une longue vie au bébé :', 'Ngikufisela impilo ende', ['Ngikufisela impilo ende', 'Uhambe kahle', 'Ngicela okunye', 'Kwanele'])),
], [B1, B2, B3, B4])

B7 = boss('zu-k7b7-',
          m(None, 'The names test. "Isibongo" is ...', "L'épreuve des noms. « Isibongo », c'est ...", 'The clan name', ['The clan name', 'A first name', 'A nickname', 'A song'],
            ['Le nom de clan', 'Un prénom', 'Un surnom', 'Un chant']),
          m(None, 'Gogo: "Uyawazi amagama ethu!" What do you know?', 'Gogo : « Uyawazi amagama ethu ! » Que connais-tu ?', 'Our names and their meanings', ['Our names and their meanings', 'Our money', 'Our roads', 'Our food'],
            ['Nos noms et leur sens', 'Notre argent', 'Nos routes', 'Notre cuisine']),
          [B1, B2, B3, B4], B6)

S2 = [('zu-k7b-1', 'Amagama anencazelo: names with meaning', 'Amagama anencazelo : des prénoms qui ont un sens', B1),
      ('zu-k7b-2', 'Isibongo: clan names', 'Isibongo : les noms de clan', B2),
      ('zu-k7b-3', 'Usana olusha: a new baby', 'Usana olusha : un nouveau bébé', B3),
      ('zu-k7b-4', 'Lisho ukuthini? What it means', 'Lisho ukuthini ? Ce que ça veut dire', B4),
      ('zu-k7b-5', 'Revision: the names chest', 'Révision : le coffre des noms', B5),
      ('zu-k7b-6', 'Ukuvakashela uGogo: visiting Gogo', 'Ukuvakashela uGogo : visite chez Gogo', B6),
      ('zu-k7b-7', 'Isivivinyo samagama: the names test', "Isivivinyo samagama : l'épreuve des noms", B7)]

# ══ Section 3: folk tales ═════════════════════════════════════════════════════════════════════════════════════
A = 'zu-k7c1-'
C1 = topic(A, [
    ('Inganekwane', 'Folk tale', 'Conte', None, None),
    ('Kwesukela', 'Once upon a time', 'Il était une fois', '"Kwesukela!" opens a tale; the listeners answer "Cosu!" to say: we are listening.', "« Kwesukela ! » ouvre un conte ; les auditeurs répondent « Cosu ! » : nous écoutons."),
    ('Cosu!', 'We are listening! (reply)', 'Nous écoutons ! (réponse)', None, None),
    ('Lalelani', 'Listen (all of you)', 'Écoutez', None, None),
    ('Indaba', 'Story, news, matter', 'Histoire, nouvelle', None, None),
    ('Ebusuku', 'At night', 'La nuit', None, None),
], [
    (1, m(None, 'At night by the fire Gogo says "Kwesukela!" What do the children answer?', 'La nuit près du feu, Gogo dit « Kwesukela ! » Que répondent les enfants ?', 'Cosu!', ['Cosu!', 'Halala!', 'Uxolo!', 'Sawubona!'],
          talk=talk('woman', 'Kwesukela!', True, 'Cosu!'))),
    (5, m(None, 'When are folk tales usually told?', 'Quand raconte-t-on les contes ?', 'At night, after the work', ['At night, after the work', 'At school only', 'At the market', 'In the taxi'],
          ['La nuit, après le travail', "Seulement à l'école", 'Au marché', 'Dans le taxi'])),
    (9, room(None, 'Kusebusuku. Khanyisa isibani, silalele inganekwane.', 'lamp', 'closed', 'off', 'Night: lamp on, listen to the tale.', "La nuit : allume la lampe, écoutons le conte.")),
    (13, act(None, 'Lalelani! Hlalani phansi.', 'sit', 'elder', ['stand', 'come', 'water'], 'Listen: sit down.', "Écoutez : asseyez-vous.")),
    (17, m(None, 'What is an "inganekwane"?', 'Qu\'est-ce qu\'une « inganekwane » ?', 'A folk tale', ['A folk tale', 'A song', 'A drum', 'A recipe'], ['Un conte', 'Un chant', 'Un tambour', 'Une recette'])),
])

A = 'zu-k7c2-'
C2 = topic(A, [
    ('Ibhubesi', 'Lion', 'Lion', None, None),
    ('Ingwenya', 'Crocodile', 'Crocodile', None, None),
    ('Imfene', 'Baboon', 'Babouin', None, None),
    ('Ufudu', 'Tortoise', 'Tortue', None, None),
    ('UChakijana', 'Chakijana, the little trickster', 'Chakijana, le petit malin', '"UChakijana" = the tiny clever trickster of Zulu tales (a little mongoose or weasel) who beats the big animals with his head.',
     "« UChakijana » = le petit malin des contes zoulous (une petite mangouste) qui bat les gros animaux par la ruse."),
    ('Unogwaja', 'Hare', 'Lièvre', None, None),
], [
    (1, m(None, 'The king of the animals in the tale is ...', 'Le roi des animaux dans le conte, c\'est ...', 'Ibhubesi', ['Ibhubesi', 'Ufudu', 'Imfene', 'Inkukhu'])),
    (5, m(None, 'Who lives in the river and has big teeth?', 'Qui vit dans la rivière et a de grandes dents ?', 'Ingwenya', ['Ingwenya', 'Ufudu', 'Inyoni', 'Ikati'])),
    (9, m(None, 'UChakijana is very small. How does he win?', 'UChakijana est tout petit. Comment gagne-t-il ?', 'By being clever', ['By being clever', 'By being strong', 'By running away', 'By crying'],
          ['Par la ruse', 'Par la force', 'En fuyant', 'En pleurant'])),
    (13, m(None, 'Which animal carries its house on its back?', 'Quel animal porte sa maison sur son dos ?', 'Ufudu', ['Ufudu', 'Imfene', 'Ibhubesi', 'Unogwaja'])),
    (17, m(None, 'Gogo: "Imfene iyahleka!" What does the baboon do?', 'Gogo : « Imfene iyahleka ! » Que fait le babouin ?', 'It laughs', ['It laughs', 'It sleeps', 'It cooks', 'It swims'], ['Il rit', 'Il dort', 'Il cuisine', 'Il nage'])),
])

A = 'zu-k7c3-'
C3 = topic(A, [
    ('Ubuhlakani', 'Cleverness', 'Ruse, intelligence', None, None),
    ('Amandla', 'Strength, power', 'Force', None, None),
    ('Khohlisa', 'Trick, deceive', 'Tromper', None, None),
    ('Bamba', 'Catch', 'Attraper', None, None),
    ('Baleka', 'Run away', 'S\'enfuir', None, None),
    ('Isifundo', 'Lesson, moral', 'Leçon, morale', None, None),
], [
    (1, m(None, 'Gogo: "Ibhubesi lifuna ukubamba uChakijana." What does the lion want?', 'Gogo : « Ibhubesi lifuna ukubamba uChakijana. » Que veut le lion ?', 'To catch Chakijana',
          ['To catch Chakijana', 'To help Chakijana', 'To sing', 'To sleep'], ['Attraper Chakijana', 'Aider Chakijana', 'Chanter', 'Dormir'], talk=talk('woman', 'Ibhubesi lifuna ukubamba uChakijana.', False))),
    (5, m(None, 'Chakijana tells the lion: "Ngizokunika inyama eningi, ngilandele!" Then he hides. What did he do?', 'Chakijana dit au lion : « Ngizokunika inyama eningi, ngilandele ! » Puis il se cache. Qu\'a-t-il fait ?', 'He tricked the lion',
          ['He tricked the lion', 'He fed the lion', 'He fought the lion', 'He cried'], ['Il a trompé le lion', 'Il a nourri le lion', 'Il a combattu le lion', 'Il a pleuré'])),
    (9, road(None, 'UChakijana ubaleka! Jikela kwesokudla!', 'right', 'Chakijana runs away: to the right!', "Chakijana s'enfuit : à droite !")),
    (13, m(None, 'The moral: "Ubuhlakani budlula amandla." What does it say?', 'La morale : « Ubuhlakani budlula amandla. » Que dit-elle ?', 'Cleverness beats strength',
           ['Cleverness beats strength', 'Strength beats everything', 'Lions are kind', 'Never run'], ['La ruse bat la force', 'La force bat tout', 'Les lions sont gentils', 'Ne cours jamais'])),
    (17, m(None, 'What is the "isifundo" of a tale?', 'Qu\'est-ce que l\'« isifundo » d\'un conte ?', 'Its lesson', ['Its lesson', 'Its price', 'Its drum', 'Its name'], ['Sa leçon', 'Son prix', 'Son tambour', 'Son nom'])),
])

A = 'zu-k7c4-'
C4 = topic(A, [
    ('Cosu cosu iyaphela', 'And so the story ends', 'Et ainsi finit le conte', '"Cosu cosu iyaphela" = the tale is finished: how a Zulu folk tale ends.', "« Cosu cosu iyaphela » = le conte est fini : ainsi se termine un conte zoulou."),
    ('Xoxa', 'Tell (a story), chat', 'Raconter', None, None),
    ('Ngixoxele', 'Tell me', 'Raconte-moi', None, None),
    ('Futhi', 'Again, also', 'Encore, aussi', None, None),
    ('Okumnandi', 'Something nice', 'Quelque chose de bien', None, None),
    ('Ekugcineni', 'At the end', 'À la fin', None, None),
], [
    (1, m(None, 'Gogo finishes the tale. What does she say?', 'Gogo finit le conte. Que dit-elle ?', 'Cosu cosu iyaphela', ['Cosu cosu iyaphela', 'Kwesukela', 'Sawubona', 'Ngicela ukwehla lapha'],
          talk=talk('woman', 'Cosu cosu iyaphela!', True, 'Ngiyabonga, Gogo!'))),
    (5, m(None, 'Sipho loved it: "Gogo, ngixoxele futhi!" What does he want?', 'Sipho a adoré : « Gogo, ngixoxele futhi ! » Que veut-il ?', 'Another story', ['Another story', 'Food', 'Sleep', 'Money'],
          ['Une autre histoire', 'À manger', 'Dormir', "De l'argent"])),
    (9, m(None, 'Now YOU tell a tale. How do you start?', 'Maintenant, c\'est TOI qui racontes. Comment commences-tu ?', 'Kwesukela!', ['Kwesukela!', 'Cosu cosu iyaphela!', 'Halala!', 'Uxolo!'])),
    (13, ty(None, 'The children answer your opening. Type their reply.', 'Les enfants répondent à ton ouverture. Écris leur réponse.', 'Cosu')),
    (17, act(None, 'Inganekwane yakho imnandi! Gida!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Your tale was great: dance!', "Ton conte était super : danse !")),
])

C5 = revision('zu-k7c5-', [C1, C2, C3, C4])

C6 = day('zu-k7c6-', [
    (1, room(None, 'Kusebusuku. Khanyisa isibani.', 'lamp', 'closed', 'off', 'Night: lamp on for the tale.', "La nuit : allume la lampe pour le conte.")),
    (4, m(None, 'Gogo: "Kwesukela!" You answer:', 'Gogo : « Kwesukela ! » Tu réponds :', 'Cosu!', ['Cosu!', 'Nawe!', 'Halala!', 'Linda!'])),
    (7, act(None, 'Lalelani! Hlalani phansi.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit for the tale.', "Assieds-toi pour le conte.")),
    (10, m(None, 'In the tale, who is tiny but clever?', 'Dans le conte, qui est tout petit mais malin ?', 'UChakijana', ['UChakijana', 'Ibhubesi', 'Ingwenya', 'Indlovu'])),
    (13, road(None, 'UChakijana ubaleka! Buyela emuva!', 'back', 'He runs back the way he came!', "Il repart par où il est venu !")),
    (16, m(None, 'The moral of the tale:', 'La morale du conte :', 'Ubuhlakani budlula amandla', ['Ubuhlakani budlula amandla', 'Amandla adlula konke', 'Ibhubesi linomusa', 'Ungalokothi ubaleke'])),
    (19, m(None, 'The tale is over. Gogo says:', 'Le conte est fini. Gogo dit :', 'Cosu cosu iyaphela', ['Cosu cosu iyaphela', 'Kwesukela', 'Usuku olumnandi', 'Ngicela okunye'])),
], [C1, C2, C3, C4])

C7 = boss('zu-k7c7-',
          m(None, 'The storyteller\'s test. Start a tale and say how it ends:', "L'épreuve du conteur. Commence un conte et dis comment il finit :", 'Kwesukela ... Cosu cosu iyaphela',
            ['Kwesukela ... Cosu cosu iyaphela', 'Sawubona ... Sala kahle', 'Halala ... Uxolo', 'Ngena ... Phuma']),
          m(None, 'Gogo: "Usungumxoxi wezinganekwane!" What are you now?', 'Gogo : « Usungumxoxi wezinganekwane ! » Que es-tu maintenant ?', 'A storyteller', ['A storyteller', 'A cook', 'A driver', 'A trader'],
            ['Un conteur', 'Un cuisinier', 'Un chauffeur', 'Un commerçant'], talk=talk('woman', 'Usungumxoxi wezinganekwane!', True, 'Ngiyabonga, Gogo!')),
          [C1, C2, C3, C4], C6)

S3 = [('zu-k7c-1', 'Kwesukela! Cosu! Opening a tale', 'Kwesukela ! Cosu ! Ouvrir un conte', C1),
      ('zu-k7c-2', 'Izilwane zezinganekwane: the animals of the tales', 'Izilwane zezinganekwane : les animaux des contes', C2),
      ('zu-k7c-3', 'UChakijana nebhubesi: Chakijana and the lion', 'UChakijana nebhubesi : Chakijana et le lion', C3),
      ('zu-k7c-4', 'Cosu cosu iyaphela: ending a tale', 'Cosu cosu iyaphela : finir un conte', C4),
      ('zu-k7c-5', 'Revision: the tales chest', 'Révision : le coffre des contes', C5),
      ('zu-k7c-6', 'Ubusuku bezinganekwane: a night of tales', 'Ubusuku bezinganekwane : une nuit de contes', C6),
      ('zu-k7c-7', 'Isivivinyo somxoxi: the storyteller test', "Isivivinyo somxoxi : l'épreuve du conteur", C7)]

if __name__ == '__main__':
    zk.write(START, END, 7, {1: S1, 2: S2, 3: S3})
