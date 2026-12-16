"""Igbo stage 7 (New Yam Festival), sections 2-3 (12/09). Section 1 "Music, Masquerades & Wishes" = the original 7 lessons.
Section 2 "Igbo names": names with Chi / Chukwu, family names (Nnamdi, Nneka, Obinna, Adaeze), blessing names (Ngozi,
Amaka, Uchenna), market-day names (Okeke, Okorie, Okafor, Okonkwo; Mgbeke …), naming day.
Section 3 "Folk tales": akụkọ ifo, Mbe the tortoise and the birds' feast (Things Fall Apart, ch. 11), why his shell is
cracked, telling a story yourself.
Re-run:  python art/lessons/igbo_stage7_sections.py        Native review needed for every Igbo line."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('kit', HERE / 'igbo_section_kit.py')
kit = importlib.util.module_from_spec(spec); spec.loader.exec_module(kit)
m, talk, obi, cook = kit.m, kit.talk, kit.obi, kit.cook
topic, day, revision, boss = kit.topic, kit.day, kit.revision, kit.boss
START, END = '  // >>> stage-7 sections (art/lessons/igbo_stage7_sections.py)', '  // <<< stage-7 sections'
spec2 = importlib.util.spec_from_file_location('st6', HERE / 'igbo_stage6_sections.py')
st6 = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(st6)
AFTER = st6.END

# ══ Section 2: Igbo names ════════════════════════════════════════════════════════════════════════════════
P = 'ig-s7b1-'
N1 = topic(P, [
    ('Chukwu', 'God (the great Chi)', 'Dieu (le grand Chi)', '"Chi" + "ukwu" (great) = Chukwu.', '« Chi » + « ukwu » (grand) = Chukwu.'),
    ('Chidi', 'God exists', 'Dieu existe', '"Chi" + "dị" (exists).', '« Chi » + « dị » (existe).'),
    ('Chiamaka', 'God is beautiful', 'Dieu est beau', None, None),
    ('Chinedu', 'God leads', 'Dieu guide', '"Edu" = lead.', '« Edu » = guider.'),
    ('Chioma', 'good God (good fortune)', 'bon Dieu (bonne fortune)', '"Ọma" = good.', '« Ọma » = bon.'),
    ('Chukwuemeka', 'God has done great things', 'Dieu a fait de grandes choses', None, None),
    ('Gịnị ka aha gị pụtara?', 'What does your name mean?', 'Que veut dire ton prénom ?', None, None),
    ('Aha m pụtara…', 'My name means…', 'Mon prénom veut dire…', None, None),
], [
    (1, m(None, 'At the festival a girl says: "Aha m bụ Chiamaka." Ugo asks her…', 'À la fête, une fille dit : « Aha m bụ Chiamaka. » Ugo lui demande…', 'What does your name mean?',
          ['What does your name mean?', 'Where do you live?', 'How old are you?', 'Have you eaten?'], ['Que veut dire ton prénom ?', 'Où habites-tu ?', 'Quel âge as-tu ?', 'As-tu mangé ?'],
          talk=talk('ugo', 'Gịnị ka aha gị pụtara?', False, 'Chi mara mma!'))),
    (5, m(None, 'Most Igbo names with "Chi" are about…', 'La plupart des prénoms igbo avec « Chi » parlent de…', 'God / one\'s guardian spirit',
          ["God / one's guardian spirit", 'food', 'the market', 'the weather'], ['Dieu / l\'esprit gardien', 'la nourriture', 'le marché', 'le temps'],
          ex='"Chi" = God, a person\'s guardian spirit; "Chukwu" = the great Chi.', exf='« Chi » = Dieu, l\'esprit gardien ; « Chukwu » = le grand Chi.')),
    (9, obi(None, 'Chidi, bịa ebe a!', 'come', 'elder', ['sit', 'dance', 'kola'], 'Ichie calls a boy named Chidi: you are Chidi today. Come!', "Ichie appelle un garçon nommé Chidi : aujourd'hui c'est toi. Viens !")),
    (13, m(None, 'A baby is born after hard times. The family calls him "Chinedu". Why?', 'Un bébé naît après des temps durs. La famille l\'appelle « Chinedu ». Pourquoi ?', 'God leads',
           ['God leads', 'God is beautiful', 'Good fortune', 'God exists'], ['Dieu guide', 'Dieu est beau', 'Bonne fortune', 'Dieu existe'])),
    (17, obi(None, 'Chioma, gbaa egwu!', 'dance', 'obinna', ['sit', 'come', 'water'], 'Chioma (you!) is asked to dance.', 'On demande à Chioma (toi !) de danser.')),
    (20, m(None, 'Ichie says: "Aha m bụ Nnamdi, mana nna m kpọrọ m Chukwuemeka." What does Chukwuemeka mean?',
           'Ichie dit : « Aha m bụ Nnamdi, mana nna m kpọrọ m Chukwuemeka. » Que veut dire Chukwuemeka ?', 'God has done great things',
           ['God has done great things', 'God leads', 'my father lives', 'a blessing'], ['Dieu a fait de grandes choses', 'Dieu guide', 'mon père vit', 'une bénédiction'])),
])

P = 'ig-s7b2-'
N2 = topic(P, [
    ('Nnamdi', 'my father lives', 'mon père vit', '"Nna m" (my father) + "dị" (lives): often given after a grandfather.', '« Nna m » (mon père) + « dị » (vit) : souvent donné en souvenir d\'un grand-père.'),
    ('Nneka', 'mother is supreme', 'la mère est suprême', '"Nne" + "ka" (is greater).', '« Nne » + « ka » (est plus grand).'),
    ('Obinna', "father's heart", 'le cœur du père', '"Obi" (heart) + "nna" (father).', '« Obi » (cœur) + « nna » (père).'),
    ('Adaeze', "king's (first) daughter, princess", 'fille du roi, princesse', '"Ada" = first daughter, "eze" = king.', '« Ada » = fille aînée, « eze » = roi.'),
    ('Ada', 'first daughter', 'fille aînée', None, None),
    ('Okpara', 'first son', 'fils aîné', None, None),
    ('Nwanneka', 'a sibling is greater (than wealth)', 'un frère vaut plus (que la richesse)', None, None),
    ('Ezinne', 'good mother', 'bonne mère', '"Ezi" = good, true; "nne" = mother.', '« Ezi » = bon, vrai ; « nne » = mère.'),
], [
    (1, m(None, 'Obinna proudly explains his name. What does it mean?', 'Obinna explique fièrement son prénom. Que veut-il dire ?', "father's heart",
          ["father's heart", 'first son', 'God leads', 'mother is supreme'], ['le cœur du père', 'fils aîné', 'Dieu guide', 'la mère est suprême'],
          talk=talk('obinna', 'Aha m pụtara obi nna!', True, 'Ọ mara mma!'))),
    (5, m(None, 'And Adaeze? Her name means…', 'Et Adaeze ? Son prénom veut dire…', "the king's daughter", ["the king's daughter", 'good mother', 'blessing', 'God exists'],
          ['la fille du roi', 'bonne mère', 'bénédiction', 'Dieu existe'], talk=talk('ada', 'Ada eze, nwa nwaanyị eze!', True, 'Ọ mara mma!'))),
    (9, obi(None, 'Okpara m, weta ọjị.', 'kola', 'elder', ['water', 'yam', 'dance'], '"Okpara m" = my first son: the first son brings the kola.', '« Okpara m » = mon fils aîné : le fils aîné apporte la kola.')),
    (13, m(None, 'Ichie named his son "Nnamdi" after his late father. "Nnamdi" means…', 'Ichie a appelé son fils « Nnamdi » en souvenir de son père. « Nnamdi » veut dire…', 'my father lives',
           ['my father lives', "father's heart", 'first son', 'good mother'], ['mon père vit', 'le cœur du père', 'fils aîné', 'bonne mère'])),
    (17, obi(None, 'Ada m, nyere m aka. Bulie nkata.', 'basket', 'woman', ['water', 'kola', 'yam'], '"Ada m" = my first daughter: help with the basket.', '« Ada m » = ma fille aînée : aide avec le panier.')),
    (20, m(None, 'Which name says a brother or sister is worth more than wealth?', 'Quel prénom dit qu\'un frère ou une sœur vaut plus que la richesse ?', 'Nwanneka',
           ['Nwanneka', 'Nneka', 'Ezinne', 'Okpara'])),
])

P = 'ig-s7b3-'
N3 = topic(P, [
    ('Ngozi', 'blessing', 'bénédiction', None, None),
    ('Amaka', 'beautiful (precious)', 'belle (précieuse)', None, None),
    ('Uchenna', "the father's will (God's will)", 'la volonté du père (de Dieu)', '"Uche" = will, mind.', '« Uche » = volonté, pensée.'),
    ('Ifeoma', 'a good thing', 'une bonne chose', '"Ife" = thing, "ọma" = good.', '« Ife » = chose, « ọma » = bon.'),
    ('Obioma', 'kind heart', 'cœur bon', None, None),
    ('Ugo', 'eagle (honour, glory)', 'aigle (honneur, gloire)', None, None),
    ('Somto', 'praise (God) with me', 'loue (Dieu) avec moi', None, None),
    ('Ifeanyi', 'nothing is greater than God', 'rien n\'est plus grand que Dieu', '"Ife anyị" short for "ọ dịghị ihe Chukwu na-apụghị ime".', '« Ife anyị » : rien n\'est impossible à Dieu.'),
], [
    (1, m(None, 'A baby girl is born at the festival. Her mother calls her "Ngozi". Why?', 'Une petite fille naît pendant la fête. Sa mère l\'appelle « Ngozi ». Pourquoi ?', 'She is a blessing',
          ['She is a blessing', 'She is the first son', 'She is far away', 'She is hungry'], ['Elle est une bénédiction', 'Elle est le fils aîné', 'Elle est loin', 'Elle a faim'])),
    (5, m(None, 'Ugo tells you what his own name means. What is it?', 'Ugo te dit ce que veut dire son prénom. Quoi ?', 'eagle', ['eagle', 'kite', 'tortoise', 'goat'],
          ['aigle', 'milan', 'tortue', 'chèvre'], talk=talk('ugo', 'Ugo pụtara ugo, nnụnụ nsọpụrụ!', True, 'Ọ mara mma!'))),
    (9, obi(None, 'Amaka, nọdụ ala n\'akụkụ m.', 'sit', 'woman', ['stand', 'dance', 'come'], 'Adaeze calls "Amaka" (beautiful one): sit beside her.', 'Adaeze appelle « Amaka » (la belle) : assieds-toi près d\'elle.')),
    (13, m(None, 'Which name means "a good thing"?', 'Quel prénom veut dire « une bonne chose » ?', 'Ifeoma', ['Ifeoma', 'Obioma', 'Ezinne', 'Somto'])),
    (17, m(None, '"Obioma" means kind heart. Which word means heart?', '« Obioma » veut dire cœur bon. Quel mot veut dire cœur ?', 'obi', ['obi', 'oma', 'ife', 'uche'],
           ex='"Obi" = heart (and the elder\'s house!).', exf='« Obi » = cœur (et la maison de l\'aîné !).')),
    (20, obi(None, 'Ifeanyi, bilie gbaa egwu!', 'stand', 'obinna', ['sit', 'kola', 'water'], 'Ifeanyi (you) is called to dance.', 'Ifeanyi (toi) est appelé à danser.', seated=True)),
])

P = 'ig-s7b4-'
N4 = topic(P, [
    ('Okeke', 'boy born on Eke day', 'garçon né le jour Eke', '"Oke" = male + the market day.', '« Oke » = mâle + le jour de marché.'),
    ('Okorie', 'boy born on Orie day', 'garçon né le jour Orie', None, None),
    ('Okafor', 'boy born on the 3rd market day', 'garçon né le 3e jour de marché', 'Afọ is the third market day.', 'Afọ est le troisième jour de marché.'),
    ('Okonkwo', 'boy born on the 4th market day', 'garçon né le 4e jour de marché', 'Nkwọ is the fourth market day. Okonkwo is the hero of Achebe\'s "Things Fall Apart".', 'Okonkwo est le héros du « Monde s\'effondre » d\'Achebe.'),
    ('Mgbeke', 'girl born on Eke day', 'fille née le jour Eke', '"Mgbo" = female + Eke.', '« Mgbo » = femelle + Eke.'),
    ('Mgborie', 'girl born on Orie day', 'fille née le jour Orie', None, None),
    ('iku aha', 'naming (a child)', 'baptême (donner un nom)', None, None),
    ('Gịnị bụ aha nwa ahụ?', "What is the baby's name?", 'Comment s\'appelle le bébé ?', None, None),
], [
    (1, m(None, 'A boy was born on Nkwọ day. A good name for him is…', 'Un garçon est né le jour Nkwọ. Un bon prénom pour lui est…', 'Okonkwo',
          ['Okonkwo', 'Okeke', 'Mgbeke', 'Okafor'], ex='Nkwọ day → Okonkwo.', exf='Jour Nkwọ → Okonkwo.')),
    (5, m(None, 'A girl born on Eke day could be called…', 'Une fille née le jour Eke pourrait s\'appeler…', 'Mgbeke', ['Mgbeke', 'Okeke', 'Mgborie', 'Okorie'])),
    (8, m(None, 'Ichie announces the naming ceremony. What does he ask the family?', 'Ichie annonce le baptême. Que demande-t-il à la famille ?', "What is the baby's name?",
          ["What is the baby's name?", 'Where is the market?', 'How much is the baby?', 'Is the baby sick?'],
          ['Comment s\'appelle le bébé ?', 'Où est le marché ?', 'Combien coûte le bébé ?', 'Le bébé est-il malade ?'], talk=talk('elder', 'Gịnị bụ aha nwa ahụ?', False, 'Okafor!'))),
    (11, m(None, 'The baby is "Okafor". On which day was he born?', 'Le bébé s\'appelle « Okafor ». Quel jour est-il né ?', 'Afọ', ['Afọ', 'Eke', 'Orie', 'Nkwọ'])),
    (14, obi(None, 'Weta ọjị maka iku aha.', 'kola', 'elder', ['water', 'yam', 'basket'], 'Kola opens the naming ceremony.', 'La kola ouvre le baptême.')),
    (17, obi(None, 'Weta mmiri maka ndị ọbịa.', 'water', 'woman', ['kola', 'yam', 'dance'], 'Water for the guests.', "De l'eau pour les invités.")),
    (20, obi(None, 'Okafor abịala! Gbaa egwu!', 'dance', 'obinna', ['sit', 'come', 'water'], 'Welcome, Okafor! Everyone dances.', 'Bienvenue, Okafor ! Tout le monde danse.')),
])

P = 'ig-s7b6-'
ND = day(P, [
    (1, m(None, 'Naming day in the compound. Ichie holds the baby up. What does he ask?', 'Jour du baptême dans la cour. Ichie lève le bébé. Que demande-t-il ?', "What is the baby's name?",
          ["What is the baby's name?", 'Who brought kola?', 'Where are you going?', 'Are you tired?'],
          ["Comment s'appelle le bébé ?", 'Qui a apporté la kola ?', 'Où vas-tu ?', 'Es-tu fatigué ?'], talk=talk('elder', 'Gịnị bụ aha nwa ahụ?', True, 'Ngozi!'))),
    (4, obi(None, 'Weta ọjị.', 'kola', 'elder', ['water', 'yam', 'dance'], 'Kola first.', "La kola d'abord.")),
    (7, m(None, 'The parents call her "Ngozi". Everybody understands she is…', 'Les parents l\'appellent « Ngozi ». Tout le monde comprend qu\'elle est…', 'a blessing',
          ['a blessing', "father's heart", 'first son', 'born on Eke day'], ['une bénédiction', 'le cœur du père', 'fils aîné', 'née le jour Eke'])),
    (10, obi(None, 'Nye nne nwa ahụ ji a.', 'giveyam', 'elder', ['yam', 'kola', 'water'], 'A yam for the new mother.', 'Une igname pour la jeune maman.')),
    (13, m(None, 'Grandma gives her a second name: "Chiamaka". It means…', 'Grand-mère lui donne un second prénom : « Chiamaka ». Il veut dire…', 'God is beautiful',
           ['God is beautiful', 'God leads', 'good mother', 'my father lives'], ['Dieu est beau', 'Dieu guide', 'bonne mère', 'mon père vit'])),
    (16, cook(None, 'Weta nri maka ndị ọbịa.', 'food', 'woman', ['salt', 'wood', 'water'], 'Food for the guests.', 'De la nourriture pour les invités.')),
    (19, obi(None, 'Ngozi abịala! Gbaa egwu!', 'dance', 'obinna', ['sit', 'come', 'kola'], 'Dance for baby Ngozi.', 'Danse pour la petite Ngozi.')),
], [N1, N2, N3, N4])
NR = revision('ig-s7br-', [N1, N2, N3, N4])
NB = boss('ig-s7bf-',
          m(None, "Ichie's names test. He says a name, you give the meaning. \"Obinna\"…", "L'épreuve des prénoms d'Ichie. Il dit un prénom, tu donnes le sens. « Obinna »…",
            "father's heart", ["father's heart", 'God exists', 'blessing', 'good mother'], ['le cœur du père', 'Dieu existe', 'bénédiction', 'bonne mère'],
            talk=talk('elder', 'Obinna. Gịnị ka ọ pụtara?', False, 'Ọ dị mma!')),
          m(None, 'You knew every name. What does Ichie say?', 'Tu connaissais tous les prénoms. Que dit Ichie ?', 'You understand our names!',
            ['You understand our names!', 'Change your name!', 'Names mean nothing!', 'Go and sleep!'],
            ['Tu comprends nos prénoms !', 'Change de prénom !', 'Les prénoms ne veulent rien dire !', 'Va dormir !'],
            ex='"Ị ghọtara aha anyị!" = you understand our names!', exf='« Ị ghọtara aha anyị ! » = tu comprends nos prénoms !'),
          [N1, N2, N3, N4], ND)

# ══ Section 3: Folk tales ════════════════════════════════════════════════════════════════════════════════
P = 'ig-s7c1-'
F1 = topic(P, [
    ('akụkọ ifo', 'folk tale', 'conte', '"Ifo" = tale told at night.', '« Ifo » = conte du soir.'),
    ('Otu mgbe gara aga…', 'Once upon a time…', 'Il était une fois…', '"Otu mgbe gara aga" = one time that has gone.', '« Otu mgbe gara aga » = un temps qui est passé.'),
    ('Kọọrọ anyị akụkọ!', 'Tell us a story!', 'Raconte-nous une histoire !', None, None),
    ('mbe', 'tortoise', 'tortue', 'Mbe is the trickster of Igbo tales.', 'Mbe est le rusé des contes igbo.'),
    ('nnụnụ', 'bird', 'oiseau', None, None),
    ('ọnwa', 'moon', 'lune', 'Tales are told in the moonlight.', 'Les contes se racontent au clair de lune.'),
    ('Ọ dị otu mbe…', 'There was a tortoise…', 'Il y avait une tortue…', None, None),
    ('aghụghọ', 'trickery, cunning', 'ruse', None, None),
], [
    (1, m(None, 'Night after the festival. The children sit around Ichie. What do they shout?', 'La nuit après la fête. Les enfants entourent Ichie. Que crient-ils ?', 'Tell us a story!',
          ['Tell us a story!', 'Go to sleep!', 'Sweep the house!', 'Sell the yams!'], ['Raconte-nous une histoire !', 'Va dormir !', 'Balaie la maison !', 'Vends les ignames !'],
          talk=talk('ugo', 'Nna anyị, kọọrọ anyị akụkọ!', True, 'Ọ dị mma!'))),
    (4, obi(None, 'Nọdụ ala, gee ntị.', 'sit', 'elder', ['stand', 'dance', 'come'], 'Sit and listen: story time.', "Assieds-toi et écoute : c'est l'heure du conte.")),
    (8, m(None, 'How does Ichie begin?', 'Comment Ichie commence-t-il ?', 'Otu mgbe gara aga…', ['Otu mgbe gara aga…', 'Ka chi foo…', 'Ọ dị oke ọnụ…', 'Gbakee ngwa ngwa…'],
          talk=talk('elder', 'Otu mgbe gara aga…', False, 'Ee!'))),
    (12, m(None, 'Who is the hero (and trickster) of most Igbo tales?', 'Qui est le héros (et le rusé) de la plupart des contes igbo ?', 'mbe', ['mbe', 'ehi', 'nkịta', 'atụrụ'],
           ex='"Mbe" the tortoise wins by "aghụghọ" (cunning)… usually.', exf='« Mbe » la tortue gagne par « aghụghọ » (la ruse)… en général.')),
    (16, obi(None, 'Weta ọjị tupu akụkọ amalite.', 'kola', 'elder', ['water', 'yam', 'basket'], '"Tupu akụkọ amalite" = before the story starts.', '« Tupu akụkọ amalite » = avant que l\'histoire commence.')),
    (20, m(None, 'Why are tales told when the moon is out?', 'Pourquoi raconte-t-on les contes quand la lune brille ?', 'The work is done and the moonlight lets everyone gather',
           ['The work is done and the moonlight lets everyone gather', 'The moon tells them', 'It is too hot in the day to speak', 'Tortoises only come out at night'],
           ['Le travail est fini et la lune permet de se réunir', 'La lune les raconte', 'Il fait trop chaud le jour pour parler', 'Les tortues ne sortent que la nuit'])),
])

P = 'ig-s7c2-'
F2 = topic(P, [
    ('oriri', 'feast', 'festin', None, None),
    ('n\'elu igwe', 'in the sky', 'dans le ciel', '"Igwe" = sky (also: iron, and the title of a king).', '« Igwe » = ciel (aussi : fer, et un titre de roi).'),
    ('igwe', 'sky', 'ciel', None, None),
    ('Mbe nwere ọnụ ụtọ.', 'Tortoise had a sweet mouth (sweet talk).', 'La tortue avait la langue douce.', None, None),
    ('Nnụnụ nyere ya nku.', 'The birds gave him feathers.', 'Les oiseaux lui ont donné des plumes.', None, None),
    ('Unu niile', 'All of you', 'Vous tous', 'Mbe took the new name "Unu niile" (All of you).', 'Mbe a pris le nouveau nom « Unu niile » (Vous tous).'),
    ('Nri a bụ maka unu niile.', 'This food is for all of you.', 'Cette nourriture est pour vous tous.', None, None),
    ('Mbe riri nri niile.', 'Tortoise ate all the food.', 'La tortue a mangé toute la nourriture.', None, None),
], [
    (1, m(None, 'Ichie: "The birds were invited to a feast in the sky." Where was the feast?', 'Ichie : « Les oiseaux étaient invités à un festin dans le ciel. » Où était le festin ?',
          "n'elu igwe", ["n'elu igwe", "n'okpuru oche", "n'ime ite", "n'ahịa Nkwọ"], talk=talk('elder', "Oriri dị n'elu igwe!", False, 'Ee!'))),
    (5, m(None, 'Tortoise wanted to go but had no wings. What did the birds give him?', 'La tortue voulait y aller mais n\'avait pas d\'ailes. Que lui ont donné les oiseaux ?',
          'feathers (one each)', ['feathers (one each)', 'a boat', 'a ladder', 'an okada'], ['des plumes (une chacun)', 'un bateau', 'une échelle', 'une okada'],
          ex='"Nnụnụ nyere ya nku" = the birds gave him feathers.', exf='« Nnụnụ nyere ya nku » = les oiseaux lui ont donné des plumes.')),
    (9, m(None, 'On the way, Tortoise took a new name for the feast. What?', 'En route, la tortue prend un nouveau nom pour le festin. Lequel ?', 'Unu niile',
          ['Unu niile', 'Okonkwo', 'Ngozi', 'Mbe ọhụrụ'], ex='"Unu niile" = All of you. Watch what he does with it…', exf='« Unu niile » = Vous tous. Regarde ce qu\'il en fait…')),
    (13, cook(None, 'Ndị igwe wetara nri. Weta efere!', 'plate', 'woman', ['wood', 'salt', 'water'], 'The sky people bring food: plates! (you play the host)', 'Les gens du ciel apportent à manger : les assiettes ! (tu joues l\'hôte)')),
    (16, m(None, 'The hosts said: "Nri a bụ maka unu niile." Tortoise said…', 'Les hôtes ont dit : « Nri a bụ maka unu niile. » La tortue a dit…', '"That means me! My name is All of you."',
           ['"That means me! My name is All of you."', '"Let us share it."', '"I am not hungry."', '"The birds first."'],
           ['« C\'est pour moi ! Je m\'appelle Vous tous. »', '« Partageons. »', "« Je n'ai pas faim. »", '« Les oiseaux d\'abord. »'])),
    (20, m(None, 'What happened to the food?', 'Qu\'est-il arrivé à la nourriture ?', 'Tortoise ate all the food.',
           ['Tortoise ate all the food.', 'The birds ate all the food.', 'They shared the food.', 'Nobody ate.'],
           ['La tortue a mangé toute la nourriture.', 'Les oiseaux ont tout mangé.', 'Ils ont partagé.', "Personne n'a mangé."],
           talk=talk('elder', 'Mbe riri nri niile!', False, 'Chei!'))),
])

P = 'ig-s7c3-'
F3 = topic(P, [
    ('Iwe were ha.', 'They were angry.', 'Ils étaient en colère.', '"Iwe" = anger.', '« Iwe » = colère.'),
    ('iwe', 'anger', 'colère', None, None),
    ('Ha weghachiri nku ha.', 'They took back their feathers.', 'Ils ont repris leurs plumes.', None, None),
    ('Mbe dara n\'ala.', 'Tortoise fell to the ground.', 'La tortue est tombée par terre.', None, None),
    ('Azụ ya gbajiri.', 'His shell (back) broke.', 'Sa carapace (son dos) s\'est cassée.', None, None),
    ('Ọ bụ ya mere…', "That's why…", "C'est pour ça que…", None, None),
    ('anyaukwu', 'greed', 'gourmandise, avidité', '"Anya ukwu" = big eye: greed.', '« Anya ukwu » = gros œil : avidité.'),
    ('Ihe akụkọ a na-akụzi', 'What this story teaches', 'Ce que ce conte enseigne', None, None),
], [
    (1, m(None, 'The birds got nothing to eat. How did they feel?', "Les oiseaux n'ont rien eu à manger. Comment se sentaient-ils ?", 'They were angry.',
          ['They were angry.', 'They were happy.', 'They were sleepy.', 'They were full.'], ['Ils étaient en colère.', 'Ils étaient contents.', 'Ils avaient sommeil.', 'Ils étaient rassasiés.'])),
    (4, m(None, 'What did the angry birds do?', 'Qu\'ont fait les oiseaux en colère ?', 'They took back their feathers.',
          ['They took back their feathers.', 'They gave him more food.', 'They sang for him.', 'They carried him home.'],
          ['Ils ont repris leurs plumes.', "Ils lui ont donné plus à manger.", "Ils ont chanté pour lui.", "Ils l'ont ramené chez lui."])),
    (8, m(None, 'Tortoise had to jump down. What happened?', 'La tortue a dû sauter. Que s\'est-il passé ?', "Mbe dara n'ala.",
          ["Mbe dara n'ala.", 'Mbe fere n\'elu.', 'Mbe riri nri niile.', 'Mbe gbara egwu.'], talk=talk('elder', "Mbe dara n'ala… gbam!", False, 'Chei!'))),
    (12, m(None, 'Look at a tortoise today. Ichie says: "Ọ bụ ya mere azụ mbe ji agbaji agbaji." Why is the shell cracked?',
           'Regarde une tortue aujourd\'hui. Ichie dit : « Ọ bụ ya mere azụ mbe ji agbaji agbaji. » Pourquoi la carapace est-elle fendue ?', 'Because he fell from the sky feast',
           ['Because he fell from the sky feast', 'Because he is very old', 'Because a goat stepped on him', 'Because he was born on Eke day'],
           ['Parce qu\'il est tombé du festin du ciel', 'Parce qu\'il est très vieux', "Parce qu'une chèvre l'a piétiné", 'Parce qu\'il est né le jour Eke'])),
    (16, m(None, 'What does the story teach?', 'Qu\'enseigne ce conte ?', 'Greed (anyaukwu) brings a fall', ['Greed (anyaukwu) brings a fall', 'Always take a new name', 'Birds are bad friends', 'Never go to a feast'],
           ['L\'avidité (anyaukwu) mène à la chute', 'Prends toujours un nouveau nom', 'Les oiseaux sont de mauvais amis', "Ne va jamais à un festin"])),
    (20, obi(None, 'Kee ji a, nye ndị ọzọ. Anyị anaghị eme dị ka mbe!', 'giveyam', 'elder', ['yam', 'kola', 'water'],
             'Share the yam: "we don\'t act like the tortoise!"', 'Partage l\'igname : « on n\'agit pas comme la tortue ! »')),
])

P = 'ig-s7c4-'
F4 = topic(P, [
    ('gara', 'went', 'est allé', None, None),
    ('hụrụ', 'saw', 'a vu', None, None),
    ('kwuru', 'said', 'a dit', None, None),
    ('mgbe ahụ', 'then, at that time', 'alors, à ce moment-là', None, None),
    ('n\'ikpeazụ', 'in the end, finally', 'à la fin, finalement', None, None),
    ('Ugo gara ahịa.', 'Ugo went to the market.', 'Ugo est allé au marché.', None, None),
    ('Ọ hụrụ mbe.', 'He saw a tortoise.', 'Il a vu une tortue.', None, None),
    ('Akụkọ m agwụla.', 'My story is finished.', 'Mon histoire est finie.', None, None),
], [
    (1, m(None, 'Now it is YOUR turn to tell a story. Ichie says…', "Maintenant c'est TON tour de raconter. Ichie dit…", 'Tell us your story!',
          ['Tell us your story!', 'Be quiet!', 'Go to sleep!', 'Bring the yams!'], ['Raconte-nous ton histoire !', 'Tais-toi !', 'Va dormir !', 'Apporte les ignames !'],
          ex='"Kọọrọ anyị akụkọ gị!" = tell us your story!', exf='« Kọọrọ anyị akụkọ gị ! » = raconte-nous ton histoire !', talk=talk('elder', 'Kọọrọ anyị akụkọ gị!', True, 'Ọ dị mma!'))),
    (4, m(None, 'Start your story the Igbo way.', 'Commence ton histoire à la façon igbo.', 'Otu mgbe gara aga…', ['Otu mgbe gara aga…', 'Akụkọ m agwụla.', "N'ikpeazụ…", 'Mgbe ahụ…'])),
    (8, m(None, 'Next: "Ugo went to the market." In Igbo?', 'Ensuite : « Ugo est allé au marché. » En igbo ?', 'Ugo gara ahịa.', ['Ugo gara ahịa.', 'Ugo bịara ahịa.', 'Ugo hụrụ ahịa.', 'Ugo kwuru ahịa.'])),
    (12, m(None, '"Ọ hụrụ mbe." means…', '« Ọ hụrụ mbe. » veut dire…', 'He saw a tortoise.', ['He saw a tortoise.', 'He ate a tortoise.', 'He was a tortoise.', 'He sold a tortoise.'],
           ['Il a vu une tortue.', 'Il a mangé une tortue.', 'Il était une tortue.', 'Il a vendu une tortue.'])),
    (16, m(None, 'How do you end your story?', 'Comment finis-tu ton histoire ?', 'Akụkọ m agwụla.', ['Akụkọ m agwụla.', 'Otu mgbe gara aga…', 'Kọọrọ anyị akụkọ!', 'Mbe dara n\'ala.'])),
    (20, obi(None, 'Akụkọ ọma! Bilie, ka anyị gbaa egwu!', 'stand', 'obinna', ['sit', 'kola', 'water'], 'A good story: everyone gets up to dance.', 'Une belle histoire : tout le monde se lève pour danser.', seated=True)),
])

P = 'ig-s7c6-'
FD = day(P, [
    (1, m(None, 'The last night of the festival. The full moon is up. The children shout…', 'La dernière nuit de la fête. La pleine lune est levée. Les enfants crient…',
          'Kọọrọ anyị akụkọ!', ['Kọọrọ anyị akụkọ!', 'Ka chi foo!', 'Gbakee ngwa ngwa!', 'Zachaa ụlọ!'], talk=talk('ugo', 'Ọnwa apụtala! Kọọrọ anyị akụkọ!', True, 'Ọ dị mma!'))),
    (4, obi(None, 'Nọdụ ala, gee ntị.', 'sit', 'elder', ['stand', 'dance', 'come'], 'Sit and listen.', 'Assieds-toi et écoute.')),
    (7, obi(None, 'Weta ọjị.', 'kola', 'elder', ['water', 'yam', 'basket'], 'Kola before the tale.', 'La kola avant le conte.')),
    (10, m(None, 'Ichie tells the tortoise story again. What name did Mbe take?', 'Ichie raconte encore l\'histoire de la tortue. Quel nom Mbe a-t-il pris ?', 'Unu niile',
           ['Unu niile', 'Chukwuemeka', 'Okafor', 'Ngozi'])),
    (13, m(None, 'Which proverb fits greedy Mbe?', 'Quel proverbe convient à la tortue gourmande ?', 'Egbe bere, ugo bere', ['Egbe bere, ugo bere', 'Ilu bụ mmanụ e ji eri okwu', 'Onye ajụjụ anaghị efu ụzọ', 'Njem ọma'],
           ex='Let both perch: share, and don\'t take it all like Mbe.', exf='Que les deux se perchent : partage, ne prends pas tout comme Mbe.')),
    (16, obi(None, 'Kee ji ahụ, nye ndị ọzọ.', 'giveyam', 'elder', ['yam', 'kola', 'water'], 'Share the yam with everyone.', "Partage l'igname avec tout le monde.")),
    (19, obi(None, 'Akụkọ agwụla. Bilie, gbaa egwu!', 'stand', 'obinna', ['sit', 'kola', 'water'], 'The tale is over: the festival ends dancing.', 'Le conte est fini : la fête finit en dansant.', seated=True)),
], [F1, F2, F3, F4])
FR = revision('ig-s7cr-', [F1, F2, F3, F4])
FB = boss('ig-s7cf-',
          m(None, "Ichie's storyteller test: tell the tortoise tale back. How does it start?", "L'épreuve du conteur d'Ichie : raconte le conte de la tortue. Comment commence-t-il ?",
            'Otu mgbe gara aga…', ['Otu mgbe gara aga…', 'Akụkọ m agwụla.', 'Mbe dara n\'ala.', 'Iwe were ha.'], talk=talk('elder', 'Malite akụkọ ahụ!', False, 'Ee!')),
          m(None, 'You told the whole tale. What does Ichie say?', 'Tu as raconté tout le conte. Que dit Ichie ?', 'You are a true storyteller!',
            ['You are a true storyteller!', 'You forgot everything!', 'You are a tortoise!', 'Go and sell yams!'],
            ['Tu es un vrai conteur !', 'Tu as tout oublié !', 'Tu es une tortue !', 'Va vendre des ignames !'],
            ex='"Ị bụ ezigbo onye akụkọ!" = you are a real storyteller!', exf='« Ị bụ ezigbo onye akụkọ ! » = tu es un vrai conteur !'),
          [F1, F2, F3, F4], FD)

SECTIONS = {
    2: [('ig-s7b-1', 'Aha Chi: names with God', 'Aha Chi : les prénoms avec Dieu', N1),
        ('ig-s7b-2', 'Family names', 'Les prénoms de la famille', N2),
        ('ig-s7b-3', 'Blessing names', 'Les prénoms de bénédiction', N3),
        ('ig-s7b-4', 'Market-day names', 'Les prénoms des jours de marché', N4),
        ('ig-s7b-5', 'Revision: the name chest', 'Révision : le coffre des prénoms', NR),
        ('ig-s7b-6', 'Iku aha: naming day', 'Iku aha : le jour du baptême', ND),
        ('ig-s7b-7', "Ichie's names test", "L'épreuve des prénoms d'Ichie", NB)],
    3: [('ig-s7c-1', 'Akụkọ ifo: story time', "Akụkọ ifo : l'heure du conte", F1),
        ('ig-s7c-2', 'Mbe and the feast in the sky', 'Mbe et le festin du ciel', F2),
        ('ig-s7c-3', "Why the tortoise's shell is cracked", 'Pourquoi la carapace de la tortue est fendue', F3),
        ('ig-s7c-4', 'Tell your own story', 'Raconte ta propre histoire', F4),
        ('ig-s7c-5', 'Revision: the story chest', 'Révision : le coffre des contes', FR),
        ('ig-s7c-6', 'Tales under the full moon', 'Contes sous la pleine lune', FD),
        ('ig-s7c-7', "Ichie's storyteller test", "L'épreuve du conteur d'Ichie", FB)],
}
CAST2 = [('ugo', 'Gịnị ka aha gị pụtara?', 'What does your name mean?', 'Que veut dire ton prénom ?', 'Names with Chi', 'Les prénoms avec Chi'),
         ('obinna', 'Aha m pụtara obi nna!', "My name means father's heart!", 'Mon prénom veut dire cœur du père !', 'Family names', 'Les prénoms de la famille'),
         ('ugo', 'Ugo pụtara ugo!', 'Ugo means eagle!', 'Ugo veut dire aigle !', 'Blessing names', 'Les prénoms de bénédiction'),
         ('ichie', 'Gịnị bụ aha nwa ahụ?', "What is the baby's name?", "Comment s'appelle le bébé ?", 'Market-day names', 'Les prénoms des jours de marché'),
         (None, 'Meghee akpati!', 'Open the chest!', 'Ouvre le coffre !', 'Revise the names', 'Révise les prénoms'),
         ('ichie', 'Iku aha taa!', 'Naming day today!', "Baptême aujourd'hui !", 'A naming ceremony', 'Un baptême'),
         ('ichie', 'Obinna. Gịnị ka ọ pụtara?', 'Obinna. What does it mean?', 'Obinna. Que veut-il dire ?', "Pass Ichie's names test", "Réussis l'épreuve des prénoms")]
CAST3 = [('ugo', 'Kọọrọ anyị akụkọ!', 'Tell us a story!', 'Raconte-nous une histoire !', 'Story time', "L'heure du conte"),
         ('ichie', "Oriri dị n'elu igwe!", 'A feast in the sky!', 'Un festin dans le ciel !', 'Mbe and the birds', 'Mbe et les oiseaux'),
         ('ichie', "Mbe dara n'ala!", 'Tortoise fell!', 'La tortue est tombée !', "Why the shell is cracked", 'Pourquoi la carapace est fendue'),
         ('ichie', 'Kọọrọ anyị akụkọ gị!', 'Tell us your story!', 'Raconte-nous ton histoire !', 'Tell your own story', 'Raconte ta propre histoire'),
         (None, 'Meghee akpati!', 'Open the chest!', 'Ouvre le coffre !', 'Revise the tales', 'Révise les contes'),
         ('ugo', 'Ọnwa apụtala!', 'The moon is out!', 'La lune est levée !', 'Tales under the full moon', 'Contes sous la pleine lune'),
         ('ichie', 'Malite akụkọ ahụ!', 'Begin the story!', "Commence l'histoire !", "Pass Ichie's storyteller test", "Réussis l'épreuve du conteur")]

if __name__ == '__main__':
    kit.write(START, END, AFTER, 7, SECTIONS)
    kit.casts(7, 2, CAST2)
    kit.casts(7, 3, CAST3)
