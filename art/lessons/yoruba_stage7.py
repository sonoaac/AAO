"""Yoruba stage 7, Ọdún (the festival): 3 sections x 7 lessons (12/11, notes/yoruba-plan.md: Egúngún + talking drum).
  1 The festival (Ọdún Egúngún, Kúnlé's dùndún talking drum + dance, festival wishes, the final test)
  2 Yoruba names (names that are sentences, twins Táíwò / Kẹ́hìndé + Ìdòwú, oríkì, the naming day)
  3 Àlọ́: folk tales (the opening call, Ìjàpá the tortoise, his cracked shell, telling your own)
Scenes: the palace veranda (Kúnlé's dance commands, kola, yams), talk cards. Run AFTER yoruba_stage6.py:
  python art/lessons/yoruba_stage7.py
Sources: Egúngún = ancestors returning in masks (Yoruba Studies Review); names (Wikipedia "Yoruba name"); naming day 7-9
varies, 8 is common today. "Ẹ kú ọdún" and the àlọ́ call need native review, like every line."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('yk', Path(__file__).resolve().parent / 'yoruba_kit.py')
yk = importlib.util.module_from_spec(spec); spec.loader.exec_module(yk)
m, ty, talk, act, road, WHO = yk.m, yk.ty, yk.talk, yk.act, yk.road, yk.WHO
topic, day, revision, boss = yk.topic, yk.day, yk.revision, yk.boss
START, END = '  // >>> stage-7 (art/lessons/yoruba_stage7.py)', '  // <<< stage-7'

# ══ Section 1: the festival ══════════════════════════════════════════════════════════════════════════════════
A = 'yo-k7a1-'
A1 = topic(A, [
    ('Ọdún', 'Festival; year', 'Fête ; année', '"Ọdún" = festival, and also year.', "« Ọdún » = fête, et aussi année."),
    ('Egúngún', 'Ancestor masquerade', 'Mascarade des ancêtres', '"Egúngún" = masked dancers who bring the ancestors back among the living.',
     "« Egúngún » = des danseurs masqués qui ramènent les ancêtres parmi les vivants."),
    ('Àwọn baba ńlá', 'The ancestors', 'Les ancêtres', '"Baba ńlá" = great father: an ancestor.', "« Baba ńlá » = grand père : un ancêtre."),
    ('Ayẹyẹ', 'Celebration', 'Célébration', None, None),
    ('Ẹ kú ọdún', 'Happy festival', 'Bonne fête', None, None),
    ('Aṣọ', 'Cloth', 'Tissu', None, None),
], [
    (1, m(None, 'The whole town is out: "Ọdún Egúngún dé!" What has come?', 'Toute la ville est dehors : « Ọdún Egúngún dé ! » Qu\'est-ce qui arrive ?', 'The masquerade festival',
          ['The masquerade festival', 'The rainy season', 'The new school year', 'The market day'], ['La fête des masques', 'La saison des pluies', 'La rentrée', 'Le jour de marché'],
          talk=talk('woman', 'Ọdún Egúngún dé!', True, 'Ẹ kú ọdún!'))),
    (5, m(None, 'Who do the Egúngún stand for?', 'Que représentent les Egúngún ?', 'The ancestors', ['The ancestors', 'The king\'s guards', 'The traders', 'The children'],
          ['Les ancêtres', 'Les gardes du roi', 'Les commerçants', 'Les enfants'],
          ex='Under the layers of bright cloth, the Egúngún bring the spirits of the ancestors to visit the town.', exf="Sous les couches de tissus, les Egúngún font revenir les esprits des ancêtres.")),
    (9, m(None, 'Everyone greets each other. What do they say?', 'Tout le monde se salue. Que dit-on ?', 'Ẹ kú ọdún o!', ['Ẹ kú ọdún o!', 'Ẹ kú alẹ́ o!', 'Ó dàbọ̀ o!', 'Pẹ̀lẹ́ o!'],
          ex='"Ẹ kú ọdún" = greetings for the festival.', exf="« Ẹ kú ọdún » = salut pour la fête.")),
    (13, act(None, 'Wá síbí, ká wo Egúngún!', 'come', 'woman', ['sit', 'dance', 'water'], '"Ká wo" = let us watch.', "« Ká wo » = regardons.")),
    (17, m(None, 'The Egúngún wears many layers of...', 'L\'Egúngún porte beaucoup de couches de...', 'Aṣọ', ['Aṣọ', 'Iṣu', 'Omi', 'Ìwé'])),
])

A = 'yo-k7a2-'
A2 = topic(A, [
    ('Dùndún', 'Talking drum', 'Tambour parlant', '"Dùndún" = the hourglass talking drum: squeeze its strings and it copies the tones of Yoruba.',
     "« Dùndún » = le tambour parlant en sablier : serre ses cordes et il imite les tons du yoruba."),
    ('Onílù', 'Drummer', 'Tambourineur', None, None),
    ('Ìlù ń sọ̀rọ̀', 'The drum is talking', 'Le tambour parle', None, None),
    ('Orin', 'Song', 'Chanson', None, None),
    ('Kọrin', 'Sing', 'Chanter', None, None),
    ('Ijó', 'Dance (the noun)', 'La danse', None, None),
], [
    (1, m(None, 'Kúnlé beats his drum and laughs: "Ìlù ń sọ̀rọ̀!" What does he mean?', 'Kúnlé bat son tambour et rit : « Ìlù ń sọ̀rọ̀ ! » Que veut-il dire ?', 'The drum is talking',
          ['The drum is talking', 'The drum is broken', 'The drum is new', 'The drum is quiet'], ['Le tambour parle', 'Le tambour est cassé', 'Le tambour est neuf', 'Le tambour se tait'],
          talk=talk('obinna', 'Ìlù ń sọ̀rọ̀!', True, 'Ó dáa!'),
          ex='Because Yoruba is tonal, the dùndún can "say" words by copying their high and low tones.', exf="Le yoruba étant tonal, le dùndún peut « dire » des mots en imitant leurs tons.")),
    (4, act(None, 'Dìde! Ẹ jẹ́ ká jó!', 'stand', 'obinna', ['sit', 'water', 'kola'], 'Stand up for the dance.', "Lève-toi pour la danse.", seated=True)),
    (7, act(None, 'Jó!', 'dance', 'obinna', ['sit', 'left', 'right'], '"Jó" = dance!', "« Jó » = danse !")),
    (10, act(None, 'Lọ sí apá ọ̀tún, kí o jó!', 'right', 'obinna', ['left', 'sit', 'water'], 'Dance to the right.', "Danse vers la droite.")),
    (13, act(None, 'Lọ sí apá òsì!', 'left', 'obinna', ['right', 'sit', 'kola'], 'Now the left.', "Maintenant la gauche.")),
    (16, m(None, 'Bísí sings along. Which word?', 'Bísí chante avec eux. Quel mot ?', 'Kọrin', ['Kọrin', 'Sùn', 'Rà', 'Kà'])),
    (19, act(None, 'Ó tó! Jókòó, kí o sinmi.', 'sit', 'obinna', ['stand', 'dance', 'water'], '"Ó tó" = that is enough. Sit and rest.', "« Ó tó » = ça suffit. Assieds-toi et repose-toi.")),
])

A = 'yo-k7a3-'
A3 = topic(A, [
    ('Ọdún á yabọ', 'May the festival go well', 'Que la fête se passe bien', None, None),
    ('Àṣẹ', 'So be it', 'Ainsi soit-il', None, None),
    ('Ẹ kú ìmúrasílẹ̀', 'Well done for preparing', 'Bravo pour les préparatifs', None, None),
    ('Àlàáfíà', 'Peace', 'Paix', None, None),
    ('Ayọ̀', 'Joy', 'Joie', None, None),
    ('Ọdún tó ń bọ̀', 'Next year', "L'an prochain", '"Tó ń bọ̀" = that is coming.', "« Tó ń bọ̀ » = qui vient."),
], [
    (1, m(None, 'Olóyè Àjàyí blesses everyone: "Ọdún á yabọ o!" What do you answer?', 'Olóyè Àjàyí bénit tout le monde : « Ọdún á yabọ o ! » Que réponds-tu ?', 'Àṣẹ!',
          ['Àṣẹ!', 'Rárá!', 'Kò sí!', 'Mo yó!'], talk=talk('elder', 'Ọdún á yabọ o!', True, 'Àṣẹ!'))),
    (5, m(None, 'Màámi cooked for three days. What do you tell her?', 'Màámi a cuisiné pendant trois jours. Que lui dis-tu ?', 'Ẹ kú ìmúrasílẹ̀, mà',
          ['Ẹ kú ìmúrasílẹ̀, mà', 'Ẹ kú alẹ́, mà', 'Ìrìn àjò àlàáfíà, mà', 'Mo fẹ́ sùn, mà'])),
    (9, act(None, 'Ẹ jọ̀ọ́, gbé obì wá fún àdúrà ọdún.', 'kola', 'elder', ['water', 'sit', 'come'], 'Kola for the festival prayer.', "La kola pour la prière de la fête.")),
    (13, m(None, 'The chief: "A ó ṣe é ní ọdún tó ń bọ̀!" What is he wishing?', 'Le chef : « A ó ṣe é ní ọdún tó ń bọ̀ ! » Que souhaite-t-il ?', 'To celebrate again next year',
           ['To celebrate again next year', 'To stop the festival', 'To leave town', 'To sell the drum'], ['Fêter encore l\'an prochain', 'Arrêter la fête', 'Quitter la ville', 'Vendre le tambour'])),
    (17, m(None, 'What is "ayọ̀"?', 'Que veut dire « ayọ̀ » ?', 'Joy', ['Joy', 'Peace', 'Food', 'A drum'], ['Joie', 'Paix', 'Nourriture', 'Un tambour'])),
])

A = 'yo-k7a4-'
A4 = topic(A, [
    ('Àsè', 'Feast', 'Festin', None, None),
    ('Iṣu', 'Yam', 'Igname', None, None),
    ('Ẹbí', 'Family', 'Famille', None, None),
    ('Ọ̀rẹ́', 'Friend', 'Ami', None, None),
    ('Pín', 'Share', 'Partager', None, None),
    ('Ẹ̀bùn', 'Gift', 'Cadeau', None, None),
], [
    (2, act(None, 'Gbé iṣu wá fún àsè.', 'giveyam', 'ugo', ['water', 'kola', 'sit'], 'Yams for the feast.', "Des ignames pour le festin.")),
    (6, m(None, 'At the feast, Túndé shares with his friends. "Ẹ jẹ́ ká pín ___."', 'Au festin, Túndé partage avec ses amis. « Ẹ jẹ́ ká pín ___. »', 'oúnjẹ',
          ['oúnjẹ', 'ilẹ̀kùn', 'pátákó', 'ọkadà'])),
    (10, act(None, 'Gbà ẹ̀bùn yìí, ọ̀rẹ́ mi.', 'yam', 'ugo', ['giveyam', 'water', 'basket'], '"Ẹ̀bùn" = gift: take the yam he gives you.', "« Ẹ̀bùn » = cadeau : prends l'igname qu'il te donne.", held=['yam'])),
    (14, m(None, 'Who comes home for the festival?', 'Qui rentre pour la fête ?', 'The whole family', ['The whole family', 'Nobody', 'Only the king', 'Only the drummers'],
           ['Toute la famille', 'Personne', 'Seulement le roi', 'Seulement les tambourineurs'], talk=talk('woman', 'Gbogbo ẹbí wà níbí!', True))),
    (18, act(None, 'Jókòó, ká jẹun pọ̀.', 'sit', 'woman', ['stand', 'come', 'water'], '"Pọ̀" = together.', "« Pọ̀ » = ensemble.")),
])

A5 = revision('yo-k7a5-', [A1, A2, A3, A4])

A6 = day('yo-k7a6-', [
    (1, m(None, 'Festival morning. You greet Màámi:', 'Le matin de la fête. Tu salues Màámi :', 'Ẹ káàárọ̀, ẹ kú ọdún o!', ['Ẹ káàárọ̀, ẹ kú ọdún o!', 'Ó dàárọ̀!', 'Ẹ kú alẹ́!', 'Ẹ dín in kù!'])),
    (4, act(None, 'Wá síbí, ọmọ mi. Ẹ kú ọdún!', 'come', 'elder', ['sit', 'kola', 'water'], 'The chief calls you.', "Le chef t'appelle.", seated=True)),
    (7, act(None, 'Gbé obì wá.', 'kola', 'elder', ['water', 'sit', 'come'], 'Kola for the prayer.', "La kola pour la prière.")),
    (10, m(None, 'The Egúngún come out! Bísí whispers "Àwọn baba ńlá wa ni." Who are they?', 'Les Egúngún sortent ! Bísí chuchote « Àwọn baba ńlá wa ni. » Qui sont-ils ?',
           'Our ancestors', ['Our ancestors', 'Our teachers', 'The traders', 'The drummers'], ['Nos ancêtres', 'Nos enseignants', 'Les commerçants', 'Les tambourineurs'])),
    (13, act(None, 'Dìde! Ìlù ti bẹ̀rẹ̀!', 'stand', 'obinna', ['sit', 'water', 'kola'], '"Ti bẹ̀rẹ̀" = has started.', "« Ti bẹ̀rẹ̀ » = a commencé.", seated=True)),
    (16, act(None, 'Jó!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Dance with Kúnlé!', "Danse avec Kúnlé !")),
    (19, m(None, 'Night: the chief says "Ọdún á yabọ!" You answer:', 'Le soir : le chef dit « Ọdún á yabọ ! » Tu réponds :', 'Àṣẹ!', ['Àṣẹ!', 'Rárá!', 'Mo yó!', 'Kò sí!'])),
], [A1, A2, A3, A4])

A7 = boss('yo-k7a7-',
          m(None, 'The festival test. Greet the town on festival day:', "L'épreuve de la fête. Salue la ville le jour de fête :", 'Ẹ kú ọdún o!',
            ['Ẹ kú ọdún o!', 'Ẹ kú alẹ́ o!', 'Pẹ̀lẹ́ o!', 'Ìrìn àjò àlàáfíà!'], talk=talk('elder', 'Ìdánwò ìkẹyìn ni!', False, 'Ó dáa!')),
          m(None, 'The chief: "Ọmọ Oòduà ni ọ́!" What are you now?', 'Le chef : « Ọmọ Oòduà ni ọ́ ! » Que es-tu maintenant ?', 'A true child of the Yoruba',
            ['A true child of the Yoruba', 'A visitor', 'A drummer', 'A trader'], ['Un vrai enfant des Yoruba', 'Un visiteur', 'Un tambourineur', 'Un commerçant'],
            ex='"Ọmọ Oòduà" = a child of Odùduwà, the father of the Yoruba people. Your final title!',
            exf="« Ọmọ Oòduà » = un enfant d'Odùduwà, le père du peuple yoruba. Ton titre final !", talk=talk('elder', 'Ọmọ Oòduà ni ọ́!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('yo-k7a-1', 'Ọdún Egúngún: the festival', 'Ọdún Egúngún : la fête', A1),
      ('yo-k7a-2', 'Dùndún: the talking drum', 'Dùndún : le tambour parlant', A2),
      ('yo-k7a-3', 'Ẹ kú ọdún: festival wishes', 'Ẹ kú ọdún : les vœux de fête', A3),
      ('yo-k7a-4', 'Àsè: the feast', 'Àsè : le festin', A4),
      ('yo-k7a-5', 'Revision: the festival chest', 'Révision : le coffre de la fête', A5),
      ('yo-k7a-6', 'Ọjọ́ ọdún: festival day', 'Ọjọ́ ọdún : le jour de fête', A6),
      ('yo-k7a-7', 'Ìdánwò ìkẹyìn: the final test', "Ìdánwò ìkẹyìn : l'épreuve finale", A7)]

# ══ Section 2: Yoruba names ══════════════════════════════════════════════════════════════════════════════════
A = 'yo-k7b1-'
B1 = topic(A, [
    ('Orúkọ', 'Name', 'Nom', None, None),
    ('Olúwaṣeun', 'Name: thank God', 'Prénom : merci Dieu', '"Olúwa ṣe é" = God has done it: thanks!', "« Olúwa ṣe é » = Dieu l'a fait : merci !"),
    ('Babátúndé', 'Name: father has come back', 'Prénom : le père est revenu', 'Given to a boy born soon after a grandfather died.', "Donné à un garçon né peu après la mort d'un grand-père."),
    ('Ìyábọ̀', 'Name: mother has come back', 'Prénom : la mère est revenue', None, None),
    ('Adébáyọ̀', 'Name: the crown meets joy', 'Prénom : la couronne rencontre la joie', '"Adé" = crown, a sign of a royal family.', "« Adé » = couronne, signe d'une famille royale."),
    ('Títílayọ̀', 'Name: joy forever', 'Prénom : la joie pour toujours', None, None),
], [
    (1, m(None, 'Túndé explains his name: "Babátúndé = baba tún dé." What does it mean?', 'Túndé explique son nom : « Babátúndé = baba tún dé. » Que veut-il dire ?',
          'Father has come back', ['Father has come back', 'The king is here', 'Joy forever', 'Thank God'], ['Le père est revenu', 'Le roi est là', 'La joie pour toujours', 'Merci Dieu'],
          talk=talk('ugo', 'Babátúndé ni orúkọ mi.', True, 'Ó dáa!'),
          ex='Yoruba names are little sentences: baba = father, tún = again, dé = arrive.', exf="Les prénoms yoruba sont de petites phrases : baba = père, tún = de nouveau, dé = arriver.")),
    (5, m(None, 'A name with "Adé" in it often shows...', 'Un prénom avec « Adé » montre souvent...', 'A royal family', ['A royal family', 'A trader family', 'A farming family', 'Twins'],
          ['Une famille royale', 'Une famille de commerçants', 'Une famille de fermiers', 'Des jumeaux'])),
    (9, m(None, 'Which name means "joy forever"?', 'Quel prénom veut dire « la joie pour toujours » ?', 'Títílayọ̀', ['Títílayọ̀', 'Ìyábọ̀', 'Olúwaṣeun', 'Babátúndé'])),
    (13, m(None, 'Bísí asks you: "Kí ni ìtumọ̀ orúkọ rẹ?" What does she want?', 'Bísí te demande : « Kí ni ìtumọ̀ orúkọ rẹ ? » Que veut-elle ?', 'The meaning of your name',
           ['The meaning of your name', 'Your age', 'Your town', 'Your food'], ['Le sens de ton prénom', 'Ton âge', 'Ta ville', 'Ton plat'], talk=talk('woman', 'Kí ni ìtumọ̀ orúkọ rẹ?'))),
])

A = 'yo-k7b2-'
B2 = topic(A, [
    ('Ìbejì', 'Twins', 'Jumeaux', None, None),
    ('Táíwò', 'Name: first twin', 'Prénom : premier jumeau', '"Tọ́ ayé wò" = taste the world: the first twin goes out to see if the world is good.',
     "« Tọ́ ayé wò » = goûter le monde : le premier jumeau sort voir si le monde est bon."),
    ('Kẹ́hìndé', 'Name: second twin', 'Prénom : second jumeau', '"Kẹ́hìndé" = the one who came last; often seen as the elder!', "« Kẹ́hìndé » = celui qui arrive en dernier ; souvent vu comme l'aîné !"),
    ('Ìdòwú', 'Name: born after twins', 'Prénom : né après des jumeaux', None, None),
    ('Àbíkẹ́', 'Name: born to be cherished', 'Prénom : née pour être choyée', None, None),
    ('Ìgè', 'Name: born feet first', 'Prénom : né par les pieds', None, None),
], [
    (1, m(None, 'Yoruba land has very many twins. What are twins called?', 'Le pays yoruba a beaucoup de jumeaux. Comment les appelle-t-on ?', 'Ìbejì', ['Ìbejì', 'Ọmọdé', 'Ẹbí', 'Ọ̀rẹ́'])),
    (5, m(None, 'Which twin comes out first?', 'Quel jumeau naît en premier ?', 'Táíwò', ['Táíwò', 'Kẹ́hìndé', 'Ìdòwú', 'Ìgè'])),
    (9, m(None, 'A baby born just after twins is called...', 'Un bébé né juste après des jumeaux s\'appelle...', 'Ìdòwú', ['Ìdòwú', 'Táíwò', 'Ìyábọ̀', 'Ìgè'])),
    (13, m(None, 'These names (Táíwò, Ìgè...) come from...', 'Ces prénoms (Táíwò, Ìgè...) viennent de...', 'How the baby was born', ['How the baby was born', 'The weather', 'The market price', 'The king\'s orders'],
           ['La façon dont le bébé est né', 'La météo', 'Le prix au marché', 'Les ordres du roi'])),
    (17, m(None, 'Bísí\'s cousins are twins. The second one is...', 'Les cousins de Bísí sont jumeaux. Le second est...', 'Kẹ́hìndé', ['Kẹ́hìndé', 'Táíwò', 'Ìdòwú', 'Àbíkẹ́'],
           talk=talk('woman', 'Táíwò àti Kẹ́hìndé nìyí!', True))),
])

A = 'yo-k7b3-'
B3 = topic(A, [
    ('Oríkì', 'Praise name, praise poem', 'Nom de louange', '"Oríkì" = praise names and praise poems that tell who you are and where your family comes from.',
     "« Oríkì » = noms et poèmes de louange qui disent qui tu es et d'où vient ta famille."),
    ('Àkànkẹ́', 'Name: met and cherished', 'Prénom : rencontrée et choyée', None, None),
    ('Àrẹ̀mú', 'Praise name: firstborn son', 'Prénom : fils aîné (louange)', None, None),
    ('Àdùkẹ́', 'Name: many want to care for her', 'Prénom : beaucoup veulent la choyer', None, None),
    ('Yìn', 'Praise', 'Louer', None, None),
    ('Ìdílé', 'Family line, lineage', 'Lignée', None, None),
], [
    (1, m(None, 'Màámi calls Bísí "Àdùkẹ́ mi!" What is she doing?', 'Màámi appelle Bísí « Àdùkẹ́ mi ! » Que fait-elle ?', 'Calling her by her praise name',
          ['Calling her by her praise name', 'Scolding her', 'Selling her cloth', 'Counting'], ['Elle l\'appelle par son nom de louange', 'Elle la gronde', 'Elle vend son tissu', 'Elle compte'],
          talk=talk('woman', 'Àdùkẹ́ mi!', True, 'Mà!'))),
    (5, m(None, 'What is an oríkì?', "Qu'est-ce qu'un oríkì ?", 'A praise name or poem', ['A praise name or poem', 'A kind of stew', 'A drum', 'A market'],
          ['Un nom ou poème de louange', 'Un ragoût', 'Un tambour', 'Un marché'])),
    (9, m(None, 'When the chief hears his oríkì sung, how does he feel?', "Quand le chef entend chanter son oríkì, comment se sent-il ?", 'Proud and happy',
          ['Proud and happy', 'Angry', 'Hungry', 'Sleepy'], ['Fier et heureux', 'En colère', 'Affamé', 'Endormi'], talk=talk('elder', 'Ẹ ṣé, ẹ ṣé!', True))),
    (13, act(None, 'Wá síbí, Àrẹ̀mú mi!', 'come', 'elder', ['sit', 'water', 'kola'], 'The chief calls his firstborn by his praise name.', "Le chef appelle son aîné par son nom de louange.")),
    (17, m(None, 'Which word means "praise"?', 'Quel mot veut dire « louer » ?', 'Yìn', ['Yìn', 'Jó', 'Rà', 'Sùn'])),
])

A = 'yo-k7b4-'
B4 = topic(A, [
    ('Ìsọmọlórúkọ', 'Naming ceremony', 'Cérémonie du nom', '"Ìsọmọlórúkọ" = giving the child a name. Traditionally on the 7th to 9th day; today often the 8th.',
     "« Ìsọmọlórúkọ » = donner un nom à l'enfant. Traditionnellement du 7e au 9e jour ; souvent le 8e aujourd'hui."),
    ('Ọmọ tuntun', 'New baby', 'Nouveau bébé', None, None),
    ('Oyin', 'Honey', 'Miel', 'Honey at the naming: may the child\'s life be sweet.', "Le miel au baptême : que la vie de l'enfant soit douce."),
    ('Iyọ̀', 'Salt', 'Sel', None, None),
    ('Ẹ kú ọmọ tuntun', 'Congratulations on the new baby', 'Félicitations pour le bébé', None, None),
    ('Ìbùkún', 'Blessing', 'Bénédiction', None, None),
], [
    (1, m(None, 'Bísí\'s aunt had a baby. What do you say to her?', 'La tante de Bísí a eu un bébé. Que lui dis-tu ?', 'Ẹ kú ọmọ tuntun!', ['Ẹ kú ọmọ tuntun!', 'Ẹ kú ọjà!', 'Pẹ̀lẹ́!', 'Ẹ kú ọdún!'])),
    (5, m(None, 'At the naming, the baby tastes a little oyin. Why?', 'Au baptême, le bébé goûte un peu d\'oyin. Pourquoi ?', 'So life will be sweet',
          ['So life will be sweet', 'Because he is hungry', 'To make him sleep', 'For the photo'], ['Pour que la vie soit douce', 'Parce qu\'il a faim', 'Pour qu\'il dorme', 'Pour la photo'])),
    (9, act(None, 'Gbé obì wá fún ìsọmọlórúkọ.', 'kola', 'elder', ['water', 'sit', 'come'], 'Kola is one of the naming-day things too.', "La kola fait aussi partie du baptême.")),
    (13, act(None, 'Gbé omi wá.', 'water', 'elder', ['kola', 'sit', 'come'], 'Water: may the child never thirst.', "L'eau : que l'enfant n'ait jamais soif.")),
    (17, m(None, 'The chief names the baby and blesses her. Everyone answers...', 'Le chef nomme le bébé et le bénit. Tout le monde répond...', 'Àṣẹ!',
           ['Àṣẹ!', 'Rárá!', 'Ó tán!', 'Mo yó!'], talk=talk('elder', 'Orúkọ rẹ̀ ni Títílayọ̀!', True, 'Àṣẹ!'))),
])

B5 = revision('yo-k7b5-', [B1, B2, B3, B4])

B6 = day('yo-k7b6-', [
    (1, m(None, 'The 8th day after the birth: the naming! You greet the family:', 'Le 8e jour après la naissance : le baptême ! Tu salues la famille :', 'Ẹ kú ọmọ tuntun!',
          ['Ẹ kú ọmọ tuntun!', 'Ẹ kú alẹ́!', 'Ìrìn àjò àlàáfíà!', 'Ẹ dín in kù!'])),
    (4, act(None, 'Ẹ wọlé, ẹ jókòó.', 'sit', 'woman', ['stand', 'come', 'water'], 'Come in and sit.', "Entre et assieds-toi.")),
    (7, act(None, 'Gbé obì wá fún ọmọ tuntun.', 'kola', 'elder', ['water', 'sit', 'come'], 'Kola for the new baby.', "La kola pour le bébé.")),
    (10, m(None, 'The baby is a twin, born second. Her name?', 'Le bébé est un jumeau, né en second. Son prénom ?', 'Kẹ́hìndé', ['Kẹ́hìndé', 'Táíwò', 'Ìdòwú', 'Babátúndé'])),
    (13, m(None, 'Grandma sings the baby\'s...', 'Grand-mère chante le... du bébé', 'Oríkì', ['Oríkì', 'Ọjà', 'Owó', 'Ọkọ̀'])),
    (16, act(None, 'Ẹ jẹ́ ká jó!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Kúnlé drums for the new baby: dance!', "Kúnlé joue pour le bébé : danse !")),
    (19, m(None, 'Last blessing: "Ọmọ yìí á dàgbà!" You answer:', 'Dernière bénédiction : « Ọmọ yìí á dàgbà ! » Tu réponds :', 'Àṣẹ!', ['Àṣẹ!', 'Rárá!', 'Kò sí!', 'Ó wọ́n jù!'],
           ex='"Á dàgbà" = will grow up.', exf="« Á dàgbà » = grandira.")),
], [B1, B2, B3, B4])

B7 = boss('yo-k7b7-',
          m(None, 'The names test. "Babátúndé" means...', "L'épreuve des prénoms. « Babátúndé » veut dire...", 'Father has come back',
            ['Father has come back', 'Joy forever', 'Thank God', 'Born feet first'], ['Le père est revenu', 'La joie pour toujours', 'Merci Dieu', 'Né par les pieds'],
            talk=talk('elder', 'Ìdánwò orúkọ ni!', False, 'Ó dáa!')),
          m(None, 'The chief: "O mọ orúkọ Yorùbá!" What do you know?', 'Le chef : « O mọ orúkọ Yorùbá ! » Que sais-tu ?', 'Yoruba names',
            ['Yoruba names', 'Yoruba songs', 'Yoruba prices', 'Yoruba roads'], ['Les prénoms yoruba', 'Les chansons yoruba', 'Les prix yoruba', 'Les routes yoruba'],
            talk=talk('elder', 'O mọ orúkọ Yorùbá!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('yo-k7b-1', 'Orúkọ: names that are sentences', 'Orúkọ : des prénoms qui sont des phrases', B1),
      ('yo-k7b-2', 'Ìbejì: twin names', 'Ìbejì : les prénoms des jumeaux', B2),
      ('yo-k7b-3', 'Oríkì: praise names', 'Oríkì : les noms de louange', B3),
      ('yo-k7b-4', 'Ìsọmọlórúkọ: the naming day', 'Ìsọmọlórúkọ : le baptême', B4),
      ('yo-k7b-5', 'Revision: the names chest', 'Révision : le coffre des prénoms', B5),
      ('yo-k7b-6', 'Ọjọ́ ìsọmọlórúkọ: a naming day', 'Ọjọ́ ìsọmọlórúkọ : un jour de baptême', B6),
      ('yo-k7b-7', 'Ìdánwò orúkọ: the names test', "Ìdánwò orúkọ : l'épreuve des prénoms", B7)]

# ══ Section 3: àlọ́, folk tales ══════════════════════════════════════════════════════════════════════════════
A = 'yo-k7c1-'
C1 = topic(A, [
    ('Àlọ́', 'Folk tale', 'Conte', None, None),
    ('Ìtàn', 'Story, history', 'Histoire', None, None),
    ('Àlọ́ o!', 'The storyteller\'s call', 'L\'appel du conteur', '"Àlọ́ o!" opens a tale; everyone answers "Ààlọ̀!"', "« Àlọ́ o ! » ouvre un conte ; tout le monde répond « Ààlọ̀ ! »"),
    ('Ààlọ̀', 'The listeners\' answer', 'La réponse des auditeurs', None, None),
    ('Ìgbà kan', 'Once upon a time', 'Il était une fois', '"Ìgbà kan" = one time: once upon a time.', "« Ìgbà kan » = une fois : il était une fois."),
    ('Gbọ́', 'Listen, hear', 'Écouter, entendre', None, None),
], [
    (1, m(None, 'Night, by the fire. Olóyè Àjàyí calls "Àlọ́ o!" What do the children answer?', 'La nuit, près du feu. Olóyè Àjàyí lance « Àlọ́ o ! » Que répondent les enfants ?', 'Ààlọ̀!',
          ['Ààlọ̀!', 'Àṣẹ!', 'Rárá!', 'Ẹ ṣé!'], talk=talk('elder', 'Àlọ́ o!', True, 'Ààlọ̀!'),
          ex='The call and answer open the story: now everyone is listening.', exf="L'appel et la réponse ouvrent le conte : tout le monde écoute.")),
    (5, act(None, 'Ẹ jókòó, kí ẹ gbọ́ àlọ́.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit and listen to the tale.', "Asseyez-vous et écoutez le conte.")),
    (9, m(None, 'How does the tale begin? "___, Ìjàpá ń gbé ní ìlú kan..."', 'Comment commence le conte ? « ___, Ìjàpá ń gbé ní ìlú kan... »', 'Ìgbà kan',
          ['Ìgbà kan', 'Ó dàbọ̀', 'Ẹ kú àbọ̀', 'Ọ̀la'], ex='"Ìgbà kan, Ìjàpá ń gbé ní ìlú kan" = once, Ìjàpá lived in a town.', exf="« Ìgbà kan, Ìjàpá ń gbé ní ìlú kan » = un jour, Ìjàpá vivait dans une ville.")),
    (13, m(None, 'Who is the hero of most Yoruba àlọ́?', 'Qui est le héros de la plupart des àlọ́ ?', 'The tortoise', ['The tortoise', 'The king', 'A drummer', 'A teacher'],
           ['La tortue', 'Le roi', 'Un tambourineur', 'Un enseignant'])),
    (17, m(None, 'What is "ìtàn"?', 'Que veut dire « ìtàn » ?', 'Story', ['Story', 'Song', 'Drum', 'Feast'], ['Histoire', 'Chanson', 'Tambour', 'Festin'])),
])

A = 'yo-k7c2-'
C2 = topic(A, [
    ('Ìjàpá', 'Tortoise', 'Tortue', None, None),
    ('Ọlọ́gbọ́n ẹ̀wẹ́', 'Too clever by half', 'Trop malin', None, None),
    ('Ọ̀kánjúwà', 'Greed', 'Avidité', None, None),
    ('Ẹyẹ', 'Bird', 'Oiseau', None, None),
    ('Ìyẹ́', 'Feather', 'Plume', None, None),
    ('Ọ̀run', 'Sky, heaven', 'Ciel', None, None),
], [
    (1, m(None, 'The birds are invited to a feast in the sky (ọ̀run). Ìjàpá wants to go. What does he lack?', 'Les oiseaux sont invités à un festin au ciel (ọ̀run). Ìjàpá veut y aller. Que lui manque-t-il ?',
          'Wings', ['Wings', 'Shoes', 'Money', 'A drum'], ['Des ailes', 'Des chaussures', "De l'argent", 'Un tambour'], talk=talk('elder', 'Ìjàpá fẹ́ lọ sí ọ̀run...'))),
    (5, m(None, 'Each bird gives him one ìyẹ́. What is ìyẹ́?', 'Chaque oiseau lui donne une ìyẹ́. Qu\'est-ce que ìyẹ́ ?', 'Feather', ['Feather', 'Stone', 'Yam', 'Cup'], ['Plume', 'Pierre', 'Igname', 'Tasse'])),
    (9, m(None, 'Ìjàpá tells the birds his name is now "Gbogbo yín" (all of you). The food is "for all of you"... who eats it?', 'Ìjàpá dit aux oiseaux qu\'il s\'appelle maintenant « Gbogbo yín » (vous tous). Le repas est « pour vous tous »... qui le mange ?',
          'The tortoise, alone', ['The tortoise, alone', 'The birds', 'The king', 'Nobody'], ['La tortue, toute seule', 'Les oiseaux', 'Le roi', 'Personne'],
          ex='A trick with words: his greed (ọ̀kánjúwà) wins... for now.', exf="Une ruse de mots : son avidité (ọ̀kánjúwà) gagne... pour l'instant.")),
    (13, m(None, 'Which word describes Ìjàpá here?', 'Quel mot décrit Ìjàpá ici ?', 'Ọ̀kánjúwà', ['Ọ̀kánjúwà', 'Inú rere', 'Sùúrù', 'Ìṣọ̀kan'])),
    (17, m(None, 'What is "ẹyẹ"?', 'Que veut dire « ẹyẹ » ?', 'Bird', ['Bird', 'Tortoise', 'Goat', 'Fish'], ['Oiseau', 'Tortue', 'Chèvre', 'Poisson'])),
])

A = 'yo-k7c3-'
C3 = topic(A, [
    ('Bínú', 'Get angry', 'Se fâcher', None, None),
    ('Gbà padà', 'Take back', 'Reprendre', None, None),
    ('Já bọ́', 'Fall down', 'Tomber', None, None),
    ('Ìkarahun', 'Shell', 'Carapace', None, None),
    ('Fọ́', 'Crack, break', 'Se fendre, casser', None, None),
    ('Ẹ̀kọ́', 'Lesson', 'Leçon', 'Careful: ẹ̀kọ́ (lesson) and ẹ̀kọ (corn pap) differ only in tone!', "Attention : ẹ̀kọ́ (leçon) et ẹ̀kọ (bouillie) ne diffèrent que par le ton !"),
], [
    (1, m(None, 'The hungry birds are angry. What do they do with their feathers?', 'Les oiseaux affamés sont fâchés. Que font-ils de leurs plumes ?', 'Take them back',
          ['Take them back', 'Give him more', 'Sell them', 'Cook them'], ['Ils les reprennent', 'Ils lui en donnent plus', 'Ils les vendent', 'Ils les cuisent'])),
    (5, m(None, 'Without feathers, Ìjàpá...', 'Sans plumes, Ìjàpá...', 'falls down to the earth', ['falls down to the earth', 'flies home', 'stays in the sky', 'becomes a bird'],
          ['tombe sur la terre', 'rentre en volant', 'reste au ciel', 'devient un oiseau'], talk=talk('elder', 'Ìjàpá já bọ́ láti ọ̀run!'))),
    (9, m(None, 'He lands hard. What happens to his shell?', 'Il atterrit durement. Qu\'arrive-t-il à sa carapace ?', 'It cracks', ['It cracks', 'It turns gold', 'It grows wings', 'Nothing'],
          ['Elle se fend', 'Elle devient dorée', 'Il lui pousse des ailes', 'Rien'],
          ex='That is why, the tale says, the tortoise\'s shell is in pieces to this day.', exf="C'est pourquoi, dit le conte, la carapace de la tortue est en morceaux jusqu'à ce jour.")),
    (13, m(None, 'What is the ẹ̀kọ́ (lesson) of the tale?', 'Quelle est l\'ẹ̀kọ́ (leçon) du conte ?', 'Greed brings a fall', ['Greed brings a fall', 'Always fly', 'Birds are bad', 'Eat fast'],
           ['L\'avidité mène à la chute', 'Il faut toujours voler', 'Les oiseaux sont méchants', 'Mange vite'])),
    (17, m(None, 'Which proverb from the palace fits Ìjàpá\'s lesson?', 'Quel proverbe du palais convient à la leçon d\'Ìjàpá ?', 'Ìwà lẹ̀wà', ['Ìwà lẹ̀wà', 'Ìlera ni ọrọ̀', 'Ẹ kú ọdún', 'Ó dàbọ̀'],
           ex='Good character is the real beauty: Ìjàpá was clever, but his character failed him.', exf="Le bon caractère est la vraie beauté : Ìjàpá était malin, mais son caractère l'a trahi.")),
])

A = 'yo-k7c4-'
C4 = topic(A, [
    ('Sọ ìtàn', 'Tell a story', 'Raconter une histoire', None, None),
    ('Ní ìbẹ̀rẹ̀', 'At the beginning', 'Au début', None, None),
    ('Lẹ́yìn náà', 'After that, then', 'Ensuite', None, None),
    ('Ní ìparí', 'At the end', 'À la fin', None, None),
    ('Ìdí abájọ', "That's why", "C'est pourquoi", '"Ìdí abájọ" = that is the reason: tales often end with it.', "« Ìdí abájọ » = voilà la raison : les contes finissent souvent ainsi."),
    ('Ẹ̀rín', 'Laughter', 'Rire', None, None),
], [
    (1, m(None, 'Your turn! Olóyè Àjàyí says "Sọ ìtàn kan fún wa." What should you do?', 'À toi ! Olóyè Àjàyí dit « Sọ ìtàn kan fún wa. » Que dois-tu faire ?', 'Tell us a story',
          ['Tell us a story', 'Sing a song', 'Go to bed', 'Cook dinner'], ['Nous raconter une histoire', 'Chanter une chanson', 'Aller au lit', 'Faire le dîner'],
          talk=talk('elder', 'Sọ ìtàn kan fún wa.', True, 'Ó dáa!'))),
    (5, m(None, 'How do you open your tale?', 'Comment ouvres-tu ton conte ?', 'Àlọ́ o!', ['Àlọ́ o!', 'Ààlọ̀!', 'Ó dàbọ̀!', 'Ẹ kú ọdún!'])),
    (9, m(None, 'Put the story in order: beginning, then...', 'Mets le conte dans l\'ordre : le début, puis...', 'Lẹ́yìn náà', ['Lẹ́yìn náà', 'Ní ìbẹ̀rẹ̀', 'Àlọ́ o', 'Ààlọ̀'])),
    (13, m(None, 'You end: "Ìdí abájọ tí ìkarahun ìjàpá fi fọ́." What does it explain?', 'Tu finis : « Ìdí abájọ tí ìkarahun ìjàpá fi fọ́. » Qu\'est-ce que ça explique ?',
           "Why the tortoise's shell is cracked", ["Why the tortoise's shell is cracked", 'Why birds sing', 'Why yams are big', 'Why drums talk'],
           ['Pourquoi la carapace de la tortue est fendue', 'Pourquoi les oiseaux chantent', 'Pourquoi les ignames sont grosses', 'Pourquoi les tambours parlent'])),
    (17, m(None, 'Everyone laughs: "Ẹ̀rín pa wá!" How was your story?', 'Tout le monde rit : « Ẹ̀rín pa wá ! » Comment était ton conte ?', 'Very funny',
           ['Very funny', 'Very sad', 'Too long', 'Boring'], ['Très drôle', 'Très triste', 'Trop long', 'Ennuyeux'], talk=talk('woman', 'Ẹ̀rín pa wá!', True))),
])

C5 = revision('yo-k7c5-', [C1, C2, C3, C4])

C6 = day('yo-k7c6-', [
    (1, m(None, 'The last night of the festival. Everyone sits round the fire. Olóyè Àjàyí: "Àlọ́ o!"', 'La dernière nuit de la fête. Tous autour du feu. Olóyè Àjàyí : « Àlọ́ o ! »', 'Ààlọ̀!',
          ['Ààlọ̀!', 'Àlọ́ o!', 'Àṣẹ!', 'Ẹ ṣé!'])),
    (4, act(None, 'Ẹ jókòó, ẹ gbọ́.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit and listen.', "Assieds-toi et écoute.")),
    (7, m(None, '"Ìgbà kan, Ìjàpá..." Who is the tale about?', '« Ìgbà kan, Ìjàpá... » De qui parle le conte ?', 'The tortoise', ['The tortoise', 'The goat', 'The king', 'The drum'],
          ['La tortue', 'La chèvre', 'Le roi', 'Le tambour'])),
    (10, act(None, 'Gbé omi wá fún Olóyè.', 'water', 'woman', ['kola', 'sit', 'come'], 'Water for the storyteller.', "De l'eau pour le conteur.")),
    (13, m(None, 'The tale\'s lesson about greed:', 'La leçon du conte sur l\'avidité :', 'Greed brings a fall', ['Greed brings a fall', 'Always fly', 'Eat alone', 'Never share'],
           ['L\'avidité mène à la chute', 'Il faut toujours voler', 'Mange seul', 'Ne partage jamais'])),
    (16, act(None, 'Ẹ jẹ́ ká jó fún ìparí ọdún!', 'dance', 'obinna', ['sit', 'left', 'right'], 'One last dance for the end of the festival.', "Une dernière danse pour la fin de la fête.")),
    (19, m(None, 'Goodnight, festival. What does everyone say?', 'Bonne nuit, la fête. Que dit tout le monde ?', 'Ó dàárọ̀! Ẹ kú ọdún!', ['Ó dàárọ̀! Ẹ kú ọdún!', 'Ẹ káàárọ̀!', 'Ẹ dín in kù!', 'Ó tán!'])),
], [C1, C2, C3, C4])

C7 = boss('yo-k7c7-',
          m(None, 'The storyteller test. Open a tale:', "L'épreuve du conteur. Ouvre un conte :", 'Àlọ́ o!', ['Àlọ́ o!', 'Ààlọ̀!', 'Àṣẹ!', 'Ó tán!'],
            talk=talk('elder', 'Ìdánwò ìkẹyìn!', False, 'Ààlọ̀!')),
          m(None, 'Bísí hugs you: "O gbọ́ Yorùbá!" What did you do?', 'Bísí te serre dans ses bras : « O gbọ́ Yorùbá ! » Qu\'as-tu fait ?',
            'You learned Yoruba!', ['You learned Yoruba!', 'You got lost', 'You sold the drum', 'You slept'], ['Tu as appris le yoruba !', 'Tu t\'es perdu', 'Tu as vendu le tambour', 'Tu as dormi'],
            ex='"O gbọ́ Yorùbá" = you hear / understand Yoruba. Ẹ kú iṣẹ́: well done on the whole course!', exf="« O gbọ́ Yorùbá » = tu comprends le yoruba. Ẹ kú iṣẹ́ : bravo pour tout le parcours !",
            talk=talk('woman', 'O gbọ́ Yorùbá!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('yo-k7c-1', 'Àlọ́ o! Ààlọ̀! How tales begin', 'Àlọ́ o ! Ààlọ̀ ! Comment commencent les contes', C1),
      ('yo-k7c-2', 'Ìjàpá and the feast in the sky', 'Ìjàpá et le festin au ciel', C2),
      ('yo-k7c-3', "Why Ìjàpá's shell is cracked", 'Pourquoi la carapace d\'Ìjàpá est fendue', C3),
      ('yo-k7c-4', 'Sọ ìtàn: tell your own', 'Sọ ìtàn : raconte le tien', C4),
      ('yo-k7c-5', 'Revision: the story chest', 'Révision : le coffre des contes', C5),
      ('yo-k7c-6', 'Alẹ́ àlọ́: a night of tales', 'Alẹ́ àlọ́ : une nuit de contes', C6),
      ('yo-k7c-7', "Ìdánwò: the storyteller's test", "Ìdánwò : l'épreuve du conteur", C7)]

if __name__ == '__main__':
    yk.write(START, END, 7, {1: S1, 2: S2, 3: S3})
