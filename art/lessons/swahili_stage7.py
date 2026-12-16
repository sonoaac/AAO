"""Swahili stage 7, Sikukuu ya Lamu (the Lamu festival): 3 sections x 7 lessons (12/13, notes/swahili-plan.md).
  1 The festival (Tamasha la Lamu: dhow and donkey races, Hamisi's ngoma + dance, taarab, festival wishes Sikukuu njema /
    Idi Mubarak / Hongera, the feast with pilau)
  2 Swahili names (meaning names: Zawadi gift, Baraka blessing, Amani peace, Imani faith, Furaha joy; birth-order and
    twin names Kurwa / Doto; Mzee + Bi + Mama X; naming a baby)
  3 Hadithi: folk tales (Paukwa! -> Pakawa!, Hadithi hadithi! -> Hadithi njoo!, Sungura the clever hare, the moral,
    tell your own; final title Bingwa)
Run AFTER swahili_stage6.py:  python art/lessons/swahili_stage7.py      Every line needs native review."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


sk, s3, s4, s6 = load('sk', 'swahili_kit.py'), load('s3', 'swahili_stage3.py'), load('s4', 'swahili_stage4.py'), load('s6', 'swahili_stage6.py')
m, ty, talk, road, act, room, WHO = sk.m, sk.ty, sk.talk, sk.road, sk.act, sk.room, sk.WHO
topic, day, revision, boss = sk.topic, sk.day, sk.revision, sk.boss
cook, cloth, plates, kput = s3.cook, s4.cloth, s6.plates, s6.kput
START, END = '  // >>> stage-7 (art/lessons/swahili_stage7.py)', '  // <<< stage-7'

# ══ Section 1: the festival ═══════════════════════════════════════════════════════════════════════════════════
A = 'sw-k7a1-'
A1 = topic(A, [
    ('Sikukuu', 'Festival, holiday', 'Fête, jour férié', None, None),
    ('Tamasha', 'Show, festival', 'Spectacle, festival', '"Tamasha la Lamu" = the Lamu Cultural Festival, every year in November.', "« Tamasha la Lamu » = le festival culturel de Lamu, chaque année en novembre."),
    ('Mashindano', 'Race, competition', 'Course, concours', None, None),
    ('Shinda', 'Win', 'Gagner', None, None),
    ('Mshindi', 'Winner', 'Gagnant', None, None),
    ('Hongera', 'Congratulations', 'Félicitations', None, None),
], [
    (1, m(None, 'The town is full of people and flags. Mzee Bakari: "Leo ni Tamasha la Lamu!" What is today?', 'La ville est pleine de gens et de drapeaux. Mzee Bakari : « Leo ni Tamasha la Lamu ! » Qu\'est-ce aujourd\'hui ?',
          'The Lamu festival', ['The Lamu festival', 'A school test', 'Market day', 'A rainy day'], ['Le festival de Lamu', 'Un examen', 'Jour de marché', 'Un jour de pluie'],
          talk=talk('elder', 'Leo ni Tamasha la Lamu!', True, 'Twende!'))),
    (5, m(None, 'Big wooden boats race across the bay. Which race is it?', 'De grands bateaux en bois font la course dans la baie. Quelle course est-ce ?', 'Mashindano ya jahazi',
          ['Mashindano ya jahazi', 'Mashindano ya punda', 'Mashindano ya kuku', 'Mashindano ya basi'])),
    (9, m(None, 'Then donkeys race along the sea front. Which race?', 'Puis des ânes font la course sur le front de mer. Quelle course ?', 'Mashindano ya punda',
          ['Mashindano ya punda', 'Mashindano ya jahazi', 'Mashindano ya samaki', 'Mashindano ya gari'])),
    (13, m(None, 'Juma\'s donkey wins! What do you shout?', "L'âne de Juma gagne ! Que cries-tu ?", 'Hongera!', ['Hongera!', 'Pole!', 'Samahani!', 'Hodi!'],
           talk=talk('ugo', 'Nimeshinda!', True, 'Hongera, Juma!'))),
    (17, m(None, 'Who is the "mshindi"?', 'Qui est le « mshindi » ?', 'The winner', ['The winner', 'The loser', 'The judge', 'The donkey'], ['Le gagnant', 'Le perdant', 'Le juge', "L'âne"])),
])

A = 'sw-k7a2-'
A2 = topic(A, [
    ('Ngoma', 'Drum, dance', 'Tambour, danse', None, None),
    ('Taarab', 'Taarab music', 'Musique taarab', '"Taarab" = the sung poetry music of Zanzibar and the coast, with oud, violins and drums.', "« Taarab » = la musique de poésie chantée de Zanzibar, avec oud, violons et tambours."),
    ('Imba', 'Sing', 'Chante', None, None),
    ('Mwimbaji', 'Singer', 'Chanteur', None, None),
    ('Piga makofi', 'Clap your hands', 'Tape des mains', None, None),
    ('Furaha', 'Joy', 'Joie', None, None),
], [
    (1, act(None, 'Simama! Ngoma inaanza!', 'stand', 'obinna', ['sit', 'left', 'water'], '"Ngoma inaanza" = the drumming is starting.', "« Ngoma inaanza » = le tambour commence.", seated=True)),
    (4, act(None, 'Njoo hapa!', 'come', 'obinna', ['sit', 'right', 'kola'], 'Hamisi calls you into the circle.', "Hamisi t'appelle dans le cercle.")),
    (7, act(None, 'Nenda kulia!', 'right', 'obinna', ['left', 'sit', 'water'], 'Go right.', "Va à droite.")),
    (10, act(None, 'Nenda kushoto!', 'left', 'obinna', ['right', 'sit', 'kola'], 'Go left.', "Va à gauche.")),
    (13, act(None, 'Cheza ngoma!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Dance!', "Danse !")),
    (16, m(None, 'At night a woman sings old poems with violins and an oud. What music is it?', "La nuit, une femme chante de vieux poèmes avec violons et oud. Quelle musique est-ce ?", 'Taarab',
           ['Taarab', 'Ngoma ya punda', 'Bongo', 'Kanga'])),
    (19, m(None, 'Everyone claps for the singer. What do they do?', 'Tout le monde applaudit la chanteuse. Que font-ils ?', 'Piga makofi', ['Piga makofi', 'Piga mswaki', 'Fagia', 'Lala'])),
])

A = 'sw-k7a3-'
A3 = topic(A, [
    ('Sikukuu njema', 'Happy holiday', 'Bonne fête', None, None),
    ('Idi Mubarak', 'Blessed Eid', 'Aïd Moubarak', '"Idi Mubarak" = blessed Eid: the greeting at the end of Ramadan on the coast.', "« Idi Mubarak » = Aïd béni : la salutation à la fin du Ramadan sur la côte."),
    ('Heri ya Mwaka Mpya', 'Happy New Year', 'Bonne année', None, None),
    ('Baraka', 'Blessing', 'Bénédiction', None, None),
    ('Amani', 'Peace', 'Paix', None, None),
    ('Nakutakia', 'I wish you', 'Je te souhaite', None, None),
], [
    (1, m(None, 'Festival morning. You meet Zawadi. What do you say?', 'Matin de fête. Tu rencontres Zawadi. Que dis-tu ?', 'Sikukuu njema!', ['Sikukuu njema!', 'Pole sana!', 'Upone haraka!', 'Shusha hapa!'],
          talk=talk('woman', 'Sikukuu njema!', True, 'Nawe pia!'))),
    (5, m(None, 'The end of Ramadan. Mzee Bakari says:', 'La fin du Ramadan. Mzee Bakari dit :', 'Idi Mubarak!', ['Idi Mubarak!', 'Heri ya siku ya kuzaliwa!', 'Safari njema!', 'Lala salama!'],
          talk=talk('elder', 'Idi Mubarak, wanangu!', True, 'Idi Mubarak, Mzee!'))),
    (9, m(None, 'January 1st. What do you wish everyone?', 'Le 1er janvier. Que souhaites-tu à tous ?', 'Heri ya Mwaka Mpya!', ['Heri ya Mwaka Mpya!', 'Idi Mubarak!', 'Hongera!', 'Karibu chakula!'])),
    (13, m(None, 'Mzee Bakari: "Nakutakia baraka na amani." What does he wish you?', 'Mzee Bakari : « Nakutakia baraka na amani. » Que te souhaite-t-il ?', 'Blessings and peace',
           ['Blessings and peace', 'Money and food', 'Rain and sun', 'Work and school'], ['Bénédictions et paix', 'Argent et nourriture', 'Pluie et soleil', 'Travail et école'])),
    (17, ty(None, 'Wish Juma a happy holiday.', 'Souhaite une bonne fête à Juma.', 'Sikukuu njema')),
])

A = 'sw-k7a4-'
A4 = topic(A, [
    ('Karamu', 'Feast', 'Festin', None, None),
    ('Wageni', 'Guests', 'Invités', None, None),
    ('Halua', 'Halwa (sweet)', 'Halwa (douceur)', '"Halua" = the sticky sweet of the coast, made with sugar, ghee and cardamom.', "« Halua » = la douceur collante de la côte, au sucre, ghee et cardamome."),
    ('Kahawa chungu', 'Bitter coffee', 'Café amer', None, None),
    ('Shiriki', 'Share', 'Partage', None, None),
    ('Pamoja', 'Together', 'Ensemble', None, None),
], [
    (1, m(None, 'After the races everyone eats together. What is it?', 'Après les courses, tout le monde mange ensemble. Qu\'est-ce que c\'est ?', 'Karamu', ['Karamu', 'Mtihani', 'Kazi', 'Safari'])),
    (4, kput(None, 'Weka kuni motoni. Tupike pilau!', 'wood', 'fire', 'woman', [('wood', 'pot'), ('salt', 'fire'), ('plate', 'table')], 'Firewood for the pilau.', "Du bois pour le pilau.")),
    (8, plates(None, 'Wageni ni wengi! Lete sahani kumi.', 10, 'woman', 'Many guests: ten plates.', "Beaucoup d'invités : dix assiettes.")),
    (12, act(None, 'Lete tende kwa wageni.', 'kola', 'woman', ['water', 'sit', 'come'], 'Dates for the guests.', "Des dattes pour les invités.")),
    (16, m(None, 'Mama cuts a sticky sweet with cardamom for the guests. What is it?', 'Maman coupe une douceur collante à la cardamome pour les invités. Qu\'est-ce que c\'est ?', 'Halua',
           ['Halua', 'Ugali', 'Maharage', 'Samaki'])),
    (19, cook(None, 'Karibu chakula! Chukua, ukae. Tule pamoja!', 'eat', 'woman', ['sit', 'stand', 'water'], '"Tule pamoja" = let us eat together.', "« Tule pamoja » = mangeons ensemble.")),
])

A5 = revision('sw-k7a5-', [A1, A2, A3, A4])

A6 = day('sw-k7a6-', [
    (1, m(None, 'Festival day! First you meet Mzee Bakari. You say:', 'Jour de fête ! Tu rencontres d\'abord Mzee Bakari. Tu dis :', 'Shikamoo, Mzee! Sikukuu njema!',
          ['Shikamoo, Mzee! Sikukuu njema!', 'Mambo, Mzee!', 'Pole, Mzee!', 'Shusha hapa, Mzee!'], talk=talk('elder', 'Marahaba! Sikukuu njema!', True))),
    (3, road(None, 'Mashindano ni mbele. Nenda!', 'straight', 'The races: straight on.', "Les courses : tout droit.")),
    (5, m(None, 'Juma wins the donkey race:', "Juma gagne la course d'ânes :", 'Hongera, Juma!', ['Hongera, Juma!', 'Pole, Juma!', 'Lala salama, Juma!', 'Bado, Juma!'])),
    (7, cloth(None, 'Nataka kanga mpya kwa sikukuu.', 'akwa', 'woman', ['okpu', 'shoes', 'ichafu'], 'A new kanga for the festival.', "Une kanga neuve pour la fête.")),
    (10, act(None, 'Simama! Ngoma inaanza!', 'stand', 'obinna', ['sit', 'left', 'water'], 'The drums start.', "Les tambours commencent.", seated=True)),
    (12, act(None, 'Cheza ngoma!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Dance!', "Danse !")),
    (15, plates(None, 'Karamu! Lete sahani nane.', 8, 'woman', 'Eight plates for the feast.', "Huit assiettes pour le festin.")),
    (18, cook(None, 'Pilau imeiva. Ilete.', 'food', 'woman', ['plate', 'wood', 'pepper'], 'The pilau is ready: bring it.', "Le pilau est prêt : apporte-le.")),
    (20, m(None, 'Night. Zawadi: "Usiku mwema! Ilikuwa siku ya furaha." How was the day?', 'La nuit. Zawadi : « Usiku mwema ! Ilikuwa siku ya furaha. » Comment était la journée ?', 'A day of joy',
           ['A day of joy', 'A sad day', 'A long school day', 'A rainy day'], ['Une journée de joie', 'Une triste journée', "Une longue journée d'école", 'Un jour de pluie'])),
], [A1, A2, A3, A4])

A7 = boss('sw-k7a7-',
          m(None, 'The great test. Before the whole town Mzee Bakari asks you to greet the elders at the festival. You say:', "La grande épreuve. Devant toute la ville, Mzee Bakari te demande de saluer les anciens à la fête. Tu dis :",
            'Shikamoo, wazee! Sikukuu njema!', ['Shikamoo, wazee! Sikukuu njema!', 'Mambo, wazee! Poa!', 'Kwa heri, wazee!', 'Bei gani, wazee?'],
            talk=talk('elder', 'Salimia wazee, mwanangu.', False, 'Marahaba!')),
          m(None, 'Mzee Bakari: "Sasa wewe ni bingwa wa Kiswahili!" What are you now?', 'Mzee Bakari : « Sasa wewe ni bingwa wa Kiswahili ! » Que es-tu maintenant ?', 'A Swahili champion',
            ['A Swahili champion', 'A Swahili guest', 'A Swahili student', 'A Swahili trader'], ['Un champion du swahili', 'Un invité', 'Un élève', 'Un commerçant'],
            ex='"Bingwa" = champion, master. You speak Swahili like a mwenyeji. Hongera!', exf="« Bingwa » = champion, maître. Tu parles swahili comme un enfant du pays. Hongera !",
            talk=talk('elder', 'Sasa wewe ni bingwa wa Kiswahili!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('sw-k7a-1', 'Tamasha la Lamu: the festival', 'Tamasha la Lamu : le festival', A1),
      ('sw-k7a-2', 'Ngoma na taarab: drums and song', 'Ngoma na taarab : tambours et chants', A2),
      ('sw-k7a-3', 'Sikukuu njema! Festival wishes', 'Sikukuu njema ! Les voeux de fête', A3),
      ('sw-k7a-4', 'Karamu: the feast', 'Karamu : le festin', A4),
      ('sw-k7a-5', 'Revision: the festival chest', 'Révision : le coffre de la fête', A5),
      ('sw-k7a-6', 'Siku ya sikukuu: festival day', 'Siku ya sikukuu : le jour de la fête', A6),
      ('sw-k7a-7', 'Mtihani mkuu: the great test', 'Mtihani mkuu : la grande épreuve', A7)]

# ══ Section 2: Swahili names ═════════════════════════════════════════════════════════════════════════════════
A = 'sw-k7b1-'
B1 = topic(A, [
    ('Maana', 'Meaning', 'Sens', None, None),
    ('Jina lako lina maana gani?', 'What does your name mean?', 'Que veut dire ton prénom ?', None, None),
    ('Imani', 'Faith', 'Foi', None, None),
    ('Neema', 'Grace', 'Grâce', None, None),
    ('Upendo', 'Love', 'Amour', None, None),
    ('Tumaini', 'Hope', 'Espoir', None, None),
], [
    (1, m(None, 'Zawadi asks you something about names. What?', 'Zawadi te demande quelque chose sur les prénoms. Quoi ?', 'What your name means',
          ['What your name means', 'How old you are', 'Where you live', 'What you want'], ['Ce que veut dire ton prénom', 'Ton âge', 'Où tu habites', 'Ce que tu veux'],
          talk=talk('woman', 'Jina lako lina maana gani?', False))),
    (5, m(None, 'Zawadi\'s name means ...', 'Le prénom Zawadi veut dire ...', 'Gift', ['Gift', 'Peace', 'Hope', 'Friday'], ['Cadeau', 'Paix', 'Espoir', 'Vendredi'],
          talk=talk('woman', 'Zawadi maana yake ni zawadi, kipawa.', True))),
    (9, m(None, 'A baby girl is named "Tumaini". What does it mean?', 'Une petite fille s\'appelle « Tumaini ». Que veut dire ce prénom ?', 'Hope', ['Hope', 'Love', 'Faith', 'Joy'],
          ['Espoir', 'Amour', 'Foi', 'Joie'])),
    (13, m(None, 'Many Swahili names are words. "Upendo" means:', 'Beaucoup de prénoms swahili sont des mots. « Upendo » veut dire :', 'Love', ['Love', 'Grace', 'Rain', 'Hope'], ['Amour', 'Grâce', 'Pluie', 'Espoir'])),
    (17, ty(None, 'Ask Juma: what does your name mean?', 'Demande à Juma : que veut dire ton prénom ?', 'Jina lako lina maana gani')),
])

A = 'sw-k7b2-'
B2 = topic(A, [
    ('Mosi', 'First-born', 'Premier-né', '"Mosi" = one, first: a name for the first-born.', "« Mosi » = un, premier : un prénom pour le premier-né."),
    ('Pili', 'Second-born', 'Deuxième-né', None, None),
    ('Kurwa', 'First twin', 'Premier jumeau', '"Kurwa" and "Doto" = the names of twins: first and second.', "« Kurwa » et « Doto » = les prénoms des jumeaux : premier et second."),
    ('Doto', 'Second twin', 'Second jumeau', None, None),
    ('Mapacha', 'Twins', 'Jumeaux', None, None),
    ('Juma', 'Born on Friday', 'Né le vendredi', '"Juma" = Friday (the gathering day), and a name for a boy born then.', "« Juma » = vendredi, et un prénom pour un garçon né ce jour-là."),
], [
    (1, m(None, 'Hamisi\'s aunt has twins. What are they called?', 'La tante de Hamisi a des jumeaux. Comment les appelle-t-on ?', 'Mapacha', ['Mapacha', 'Wageni', 'Wazee', 'Wateja'])),
    (5, m(None, 'The twins are named Kurwa and Doto. Who is Doto?', 'Les jumeaux s\'appellent Kurwa et Doto. Qui est Doto ?', 'The second twin', ['The second twin', 'The first twin', 'Their father', 'The doctor'],
          ['Le second jumeau', 'Le premier jumeau', 'Leur père', 'Le médecin'])),
    (9, m(None, 'Juma laughs: "Nilizaliwa Ijumaa!" Why is he called Juma?', 'Juma rit : « Nilizaliwa Ijumaa ! » Pourquoi s\'appelle-t-il Juma ?', 'He was born on Friday',
          ['He was born on Friday', 'He likes drums', 'He is a twin', 'He is the oldest'], ['Il est né un vendredi', 'Il aime les tambours', "C'est un jumeau", "C'est l'aîné"],
          talk=talk('ugo', 'Nilizaliwa Ijumaa!', True))),
    (13, m(None, 'Mama\'s first baby is called ...', 'Le premier bébé de Maman s\'appelle ...', 'Mosi', ['Mosi', 'Pili', 'Doto', 'Kurwa'])),
    (17, act(None, 'Mapacha wamezaliwa! Cheza!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Twins are born: dance!', "Des jumeaux sont nés : danse !")),
])

A = 'sw-k7b3-'
B3 = topic(A, [
    ('Bi', 'Mrs, Ms (respectful)', 'Madame (respectueux)', '"Bi" (from Bibi) = Mrs / Ms before a woman\'s name: Bi Rehema.', "« Bi » (de Bibi) = Madame devant un prénom : Bi Rehema."),
    ('Bwana', 'Mr, sir', 'Monsieur', None, None),
    ('Mama Juma', "Juma's mother", 'La mère de Juma', '"Mama Juma" = Juma\'s mother: parents are often called by their first child\'s name.', "« Mama Juma » = la mère de Juma : on appelle souvent les parents par le nom de l'aîné."),
    ('Baba Juma', "Juma's father", 'Le père de Juma', None, None),
    ('Shangazi', "Aunt (father's sister)", 'Tante (soeur du père)', None, None),
    ('Mjomba', "Uncle (mother's brother)", 'Oncle (frère de la mère)', None, None),
], [
    (1, m(None, 'Neighbours call Juma\'s mother "Mama Juma". Why?', 'Les voisins appellent la mère de Juma « Mama Juma ». Pourquoi ?', 'Juma is her first child',
          ['Juma is her first child', 'Her name is Juma', 'She sells juma', 'It is rude'], ['Juma est son premier enfant', 'Elle s\'appelle Juma', 'Elle vend des juma', "C'est impoli"])),
    (5, m(None, 'How do you politely say "Mrs Rehema"?', 'Comment dire poliment « Madame Rehema » ?', 'Bi Rehema', ['Bi Rehema', 'Bwana Rehema', 'Mjomba Rehema', 'Rehema tu'])),
    (9, m(None, 'Your mother\'s brother is your ...', 'Le frère de ta mère est ton ...', 'Mjomba', ['Mjomba', 'Shangazi', 'Babu', 'Mwalimu'])),
    (13, m(None, 'Your father\'s sister is your ...', 'La soeur de ton père est ta ...', 'Shangazi', ['Shangazi', 'Mjomba', 'Bibi', 'Dada'])),
    (17, act(None, 'Bwana Bakari amekuja. Simama!', 'stand', 'woman', ['sit', 'come', 'water'], 'Stand up for the elder.', "Lève-toi pour l'ancien.", seated=True)),
])

A = 'sw-k7b4-'
B4 = topic(A, [
    ('Mtoto mchanga', 'Newborn baby', 'Nouveau-né', None, None),
    ('Kumpa jina', 'To give a name', 'Donner un prénom', None, None),
    ('Hongera kwa mtoto', 'Congratulations on the baby', 'Félicitations pour le bébé', None, None),
    ('Mungu ambariki', 'God bless (the baby)', 'Que Dieu le bénisse', None, None),
    ('Baraka', 'Blessing (also a name)', 'Bénédiction (aussi un prénom)', None, None),
    ('Sherehe ya jina', 'Naming party', 'Fête du prénom', None, None),
], [
    (1, m(None, 'Shangazi has a newborn. What do you say?', 'La tante a un nouveau-né. Que dis-tu ?', 'Hongera kwa mtoto!', ['Hongera kwa mtoto!', 'Pole sana!', 'Upone haraka!', 'Safari njema!'],
          talk=talk('woman', 'Tumepata mtoto!', True, 'Hongera!'))),
    (5, m(None, 'The family names the baby "Baraka". What does it mean?', 'La famille appelle le bébé « Baraka ». Que veut dire ce prénom ?', 'Blessing', ['Blessing', 'Twin', 'Friday', 'Gift'],
          ['Bénédiction', 'Jumeau', 'Vendredi', 'Cadeau'])),
    (9, m(None, 'Mzee Bakari holds the baby: "Mungu ambariki." What does he say?', 'Mzee Bakari tient le bébé : « Mungu ambariki. » Que dit-il ?', 'God bless him',
          ['God bless him', 'He is hungry', 'He is sleeping', 'Give him water'], ['Que Dieu le bénisse', 'Il a faim', 'Il dort', 'Donne-lui de l\'eau'],
          talk=talk('elder', 'Mungu ambariki mtoto huyu.', True, 'Amina!'))),
    (13, act(None, 'Lete tende kwa wageni.', 'kola', 'woman', ['water', 'sit', 'come'], 'Dates for the naming-party guests.', "Des dattes pour les invités.")),
    (17, act(None, 'Ni sherehe ya jina! Cheza!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Naming party: dance!', "Fête du prénom : danse !")),
])

B5 = revision('sw-k7b5-', [B1, B2, B3, B4])

B6 = day('sw-k7b6-', [
    (1, m(None, 'Naming day for the twins. You arrive at the door:', 'Le jour du prénom des jumeaux. Tu arrives à la porte :', 'Hodi!', ['Hodi!', 'Mambo!', 'Shusha hapa!', 'Bei gani?'],
          talk=talk('woman', 'Karibu ndani!', True))),
    (4, m(None, 'You greet the twins\' mother:', 'Tu salues la mère des jumeaux :', 'Hongera kwa mapacha!', ['Hongera kwa mapacha!', 'Pole kwa mapacha!', 'Kwa heri!', 'Sijui!'])),
    (7, m(None, 'The twins are named ...', 'Les jumeaux reçoivent les prénoms ...', 'Kurwa na Doto', ['Kurwa na Doto', 'Mosi na Pili', 'Juma na Zawadi', 'Bi na Bwana'])),
    (10, act(None, 'Lete maji kwa wageni.', 'water', 'woman', ['kola', 'sit', 'come'], 'Water for the guests.', "De l'eau pour les invités.")),
    (13, plates(None, 'Wageni ni saba. Lete sahani saba.', 7, 'woman', 'Seven guests: seven plates.', "Sept invités : sept assiettes.")),
    (16, m(None, 'Mzee Bakari blesses the twins:', 'Mzee Bakari bénit les jumeaux :', 'Mungu awabariki', ['Mungu awabariki', 'Haraka haraka', 'Shusha hapa', 'Bei ya mwisho'],
           ex='"Awabariki" = bless them (many); "ambariki" = bless him / her (one).', exf="« Awabariki » = les bénisse ; « ambariki » = le bénisse.")),
    (19, act(None, 'Cheza ngoma!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Dance for the twins!', "Danse pour les jumeaux !")),
], [B1, B2, B3, B4])

B7 = boss('sw-k7b7-',
          m(None, 'The names test. A boy born on Friday may be called ...', "L'épreuve des prénoms. Un garçon né un vendredi peut s'appeler ...", 'Juma', ['Juma', 'Doto', 'Mosi', 'Bi']),
          m(None, 'Mzee Bakari: "Unajua majina yetu!" What do you know?', 'Mzee Bakari : « Unajua majina yetu ! » Que sais-tu ?', 'Our names', ['Our names', 'Our songs', 'Our roads', 'Our prices'],
            ['Nos prénoms', 'Nos chansons', 'Nos routes', 'Nos prix'], talk=talk('elder', 'Unajua majina yetu!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('sw-k7b-1', 'Majina yenye maana: names with meaning', 'Majina yenye maana : des prénoms qui ont un sens', B1),
      ('sw-k7b-2', 'Kurwa na Doto: birth names and twins', 'Kurwa na Doto : prénoms de naissance et jumeaux', B2),
      ('sw-k7b-3', 'Bi, Bwana, Mama Juma: what we call people', 'Bi, Bwana, Mama Juma : comment on appelle les gens', B3),
      ('sw-k7b-4', 'Mtoto mchanga: a new baby', 'Mtoto mchanga : un nouveau bébé', B4),
      ('sw-k7b-5', 'Revision: the names chest', 'Révision : le coffre des prénoms', B5),
      ('sw-k7b-6', 'Sherehe ya mapacha: the twins\' naming day', 'Sherehe ya mapacha : le jour du prénom des jumeaux', B6),
      ('sw-k7b-7', 'Mtihani wa majina: the names test', "Mtihani wa majina : l'épreuve des prénoms", B7)]

# ══ Section 3: hadithi (folk tales) ══════════════════════════════════════════════════════════════════════════
A = 'sw-k7c1-'
C1 = topic(A, [
    ('Hadithi', 'Story, tale', 'Histoire, conte', None, None),
    ('Paukwa', 'Story opener: Once upon a time!', "Ouverture : Il était une fois !", '"Paukwa!" = the storyteller\'s call to start a tale.', "« Paukwa ! » = l'appel du conteur pour commencer."),
    ('Pakawa', "Listeners' answer: Tell it!", 'Réponse : Raconte !', '"Pakawa!" = the listeners\' answer: we are ready, tell it!', "« Pakawa ! » = la réponse : nous sommes prêts, raconte !"),
    ('Hadithi njoo', 'Story, come!', 'Histoire, viens !', '"Hadithi, hadithi!" -> "Hadithi njoo!" = another way to open a tale.', "« Hadithi, hadithi ! » -> « Hadithi njoo ! » = une autre ouverture."),
    ('Hapo zamani za kale', 'Long, long ago', 'Il y a très longtemps', None, None),
    ('Sikiliza', 'Listen', 'Écoute', None, None),
], [
    (1, m(None, 'Night on the baraza. Bibi says "Paukwa!" What do the children answer?', 'La nuit sur le baraza. Bibi dit « Paukwa ! » Que répondent les enfants ?', 'Pakawa!',
          ['Pakawa!', 'Hodi!', 'Kwa heri!', 'Poa!'], talk=talk('elder', 'Paukwa!', True, 'Pakawa!'))),
    (5, m(None, 'The storyteller calls "Hadithi, hadithi!" The answer is:', 'Le conteur appelle « Hadithi, hadithi ! » La réponse est :', 'Hadithi njoo!', ['Hadithi njoo!', 'Hongera!', 'Sijui!', 'Imekwisha!'])),
    (9, act(None, 'Kaa chini, usikilize.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit and listen: the tale begins.', "Assieds-toi et écoute : le conte commence.")),
    (13, m(None, '"Hapo zamani za kale ..." When does the story happen?', '« Hapo zamani za kale ... » Quand se passe l\'histoire ?', 'Long, long ago', ['Long, long ago', 'Tomorrow', 'Today', 'Next week'],
           ['Il y a très longtemps', 'Demain', "Aujourd'hui", 'La semaine prochaine'])),
    (17, room(None, 'Hadithi ni ya usiku. Zima taa.', 'lamp', 'open', 'on', 'Tales are for the night: lamp low.', "Les contes, c'est pour la nuit : éteins la lampe.")),
])

A = 'sw-k7c2-'
C2 = topic(A, [
    ('Sungura', 'Hare', 'Lièvre', '"Sungura" = the hare: the small, clever trickster of Swahili tales.', "« Sungura » = le lièvre : le petit rusé des contes swahili."),
    ('Mjanja', 'Clever, sly', 'Rusé', None, None),
    ('Tembo', 'Elephant', 'Éléphant', None, None),
    ('Simba', 'Lion', 'Lion', None, None),
    ('Kobe', 'Tortoise', 'Tortue', None, None),
    ('Nguvu', 'Strength', 'Force', None, None),
], [
    (1, m(None, 'Who is the small clever hero of many Swahili tales?', 'Qui est le petit héros rusé de beaucoup de contes swahili ?', 'Sungura', ['Sungura', 'Tembo', 'Simba', 'Kobe'])),
    (5, m(None, '"Sungura ni mdogo, lakini ni mjanja." What is the hare like?', '« Sungura ni mdogo, lakini ni mjanja. » Comment est le lièvre ?', 'Small but clever',
          ['Small but clever', 'Big and slow', 'Strong and kind', 'Old and tired'], ['Petit mais rusé', 'Grand et lent', 'Fort et gentil', 'Vieux et fatigué'])),
    (9, m(None, 'In the tale, Tembo has strength and Sungura has cleverness. Which wins?', 'Dans le conte, Tembo a la force et Sungura la ruse. Qui gagne ?', 'Cleverness', ['Cleverness', 'Strength', 'Nobody', 'The lion'],
          ['La ruse', 'La force', 'Personne', 'Le lion'], talk=talk('elder', 'Akili ni bora kuliko nguvu.', False))),
    (13, m(None, 'Which animal is slow but never gives up?', 'Quel animal est lent mais n\'abandonne jamais ?', 'Kobe', ['Kobe', 'Sungura', 'Simba', 'Ndege'])),
    (17, m(None, 'Simba is the ...', 'Simba, c\'est ...', 'Lion', ['Lion', 'Hare', 'Elephant', 'Tortoise'], ['Le lion', 'Le lièvre', "L'éléphant", 'La tortue'])),
])

A = 'sw-k7c3-'
C3 = topic(A, [
    ('Tembo na Sungura', 'The elephant and the hare', "L'éléphant et le lièvre", None, None),
    ('Kamba', 'Rope', 'Corde', None, None),
    ('Vuta', 'Pull', 'Tire', None, None),
    ('Kiboko', 'Hippo', 'Hippopotame', None, None),
    ('Mto', 'River', 'Rivière', None, None),
    ('Akili', 'Cleverness, mind', 'Intelligence', None, None),
], [
    (1, m(None, 'Sungura tells Tembo: "I am stronger than you! Let us pull a rope." What will they do?', "Sungura dit à Tembo : « Je suis plus fort que toi ! Tirons une corde. » Que vont-ils faire ?", 'A tug of war',
          ['A tug of war', 'A race', 'A dance', 'A meal'], ['Un tir à la corde', 'Une course', 'Une danse', 'Un repas'], talk=talk('elder', 'Sungura akamwambia Tembo, tuvute kamba!', False))),
    (5, m(None, 'Then Sungura tells Kiboko in the river the same thing. What is a kiboko?', 'Puis Sungura dit la même chose à Kiboko dans la rivière. Qu\'est-ce qu\'un kiboko ?', 'A hippo',
          ['A hippo', 'A fish', 'A boat', 'A bird'], ['Un hippopotame', 'Un poisson', 'Un bateau', 'Un oiseau'])),
    (9, m(None, 'Sungura gives Tembo one end of the rope and Kiboko the other. Who really pulls?', 'Sungura donne un bout de la corde à Tembo et l\'autre à Kiboko. Qui tire vraiment ?', 'Tembo and Kiboko, against each other',
          ['Tembo and Kiboko, against each other', 'Sungura alone', 'Nobody', 'The fish'], ["Tembo et Kiboko, l'un contre l'autre", 'Sungura seul', 'Personne', 'Les poissons'])),
    (13, m(None, 'Both think Sungura is very strong. What really won?', 'Tous deux pensent que Sungura est très fort. Qu\'est-ce qui a vraiment gagné ?', 'Akili', ['Akili', 'Nguvu', 'Kamba', 'Mto'])),
    (17, act(None, 'Sungura ameshinda! Cheza!', 'dance', 'obinna', ['sit', 'left', 'right'], 'The hare won: dance like him!', "Le lièvre a gagné : danse comme lui !")),
])

A = 'sw-k7c4-'
C4 = topic(A, [
    ('Funzo', 'Lesson, moral', 'Leçon, morale', None, None),
    ('Hadithi yangu imeishia hapo', 'My story ends there', "Mon histoire s'arrête là", '"Hadithi yangu imeishia hapo" = the storyteller\'s closing line.', "« Hadithi yangu imeishia hapo » = la phrase de fin du conteur."),
    ('Kama', 'If, like', 'Si, comme', None, None),
    ('Mwisho', 'The end', 'La fin', None, None),
    ('Simulia', 'Tell (a story)', 'Raconte', None, None),
    ('Bingwa', 'Champion, master', 'Champion, maître', None, None),
], [
    (1, m(None, 'Bibi ends the tale. What does she say?', 'Bibi termine le conte. Que dit-elle ?', 'Hadithi yangu imeishia hapo', ['Hadithi yangu imeishia hapo', 'Paukwa', 'Hodi', 'Karibu ndani'],
          talk=talk('elder', 'Hadithi yangu imeishia hapo.', True, 'Asante, Bibi!'))),
    (5, m(None, 'What is the funzo of the tale of Tembo and Sungura?', 'Quelle est la morale du conte de Tembo et Sungura ?', 'Cleverness beats strength',
          ['Cleverness beats strength', 'Big animals are kind', 'Never pull ropes', 'Rivers are dangerous'], ["La ruse bat la force", 'Les grands animaux sont gentils', 'Ne tire jamais de corde', 'Les rivières sont dangereuses'])),
    (9, m(None, 'Now Bibi says "Sasa wewe, simulia!" What does she want?', 'Maintenant Bibi dit « Sasa wewe, simulia ! » Que veut-elle ?', 'You to tell a story', ['You to tell a story', 'You to sleep', 'You to cook', 'You to go home'],
          ['Que tu racontes une histoire', 'Que tu dormes', 'Que tu cuisines', 'Que tu rentres'])),
    (13, ty(None, 'Open your own tale like a storyteller.', 'Commence ton propre conte comme un conteur.', 'Paukwa', talk=talk('woman', 'Simulia!', False, 'Pakawa!'))),
    (17, m(None, 'You finish your tale. You say:', 'Tu finis ton conte. Tu dis :', 'Hadithi yangu imeishia hapo', ['Hadithi yangu imeishia hapo', 'Hadithi njoo', 'Hapo zamani za kale', 'Paukwa'])),
])

C5 = revision('sw-k7c5-', [C1, C2, C3, C4])

C6 = day('sw-k7c6-', [
    (1, m(None, 'A night of tales on the baraza. Bibi: "Paukwa!" Everyone:', 'Une nuit de contes sur le baraza. Bibi : « Paukwa ! » Tout le monde :', 'Pakawa!', ['Pakawa!', 'Hodi!', 'Hongera!', 'Poa!'])),
    (4, act(None, 'Kaa chini, usikilize.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit and listen.', "Assieds-toi et écoute.")),
    (7, act(None, 'Lete kahawa na tende.', 'kola', 'woman', ['water', 'sit', 'come'], 'Coffee and dates for the storyteller.', "Café et dattes pour la conteuse.")),
    (10, m(None, 'Who tricks Tembo and Kiboko?', 'Qui trompe Tembo et Kiboko ?', 'Sungura', ['Sungura', 'Simba', 'Kobe', 'Paka'])),
    (13, m(None, 'Juma tells his tale and ends with:', 'Juma raconte son conte et finit par :', 'Hadithi yangu imeishia hapo', ['Hadithi yangu imeishia hapo', 'Paukwa', 'Shusha hapa', 'Bei ya mwisho'])),
    (16, act(None, 'Hadithi nzuri! Cheza!', 'dance', 'obinna', ['sit', 'left', 'right'], 'A great tale: dance!', "Un beau conte : danse !")),
    (19, room(None, 'Ni usiku sana. Zima taa. Lala salama!', 'lamp', 'open', 'on', 'Very late: lamp off, sleep well.', "Très tard : éteins la lampe, dors bien.")),
], [C1, C2, C3, C4])

C7 = boss('sw-k7c7-',
          m(None, 'The storyteller\'s test. You start a tale. You call:', "L'épreuve du conteur. Tu commences un conte. Tu appelles :", 'Paukwa!', ['Paukwa!', 'Pakawa!', 'Imekwisha!', 'Hodi!']),
          m(None, 'Bibi: "Wewe ni msimulizi hodari!" What are you?', 'Bibi : « Wewe ni msimulizi hodari ! » Que es-tu ?', 'A great storyteller', ['A great storyteller', 'A great cook', 'A great trader', 'A great drummer'],
            ['Un grand conteur', 'Un grand cuisinier', 'Un grand commerçant', 'Un grand tambourineur'], talk=talk('elder', 'Wewe ni msimulizi hodari!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('sw-k7c-1', 'Paukwa! Pakawa! Opening a tale', 'Paukwa ! Pakawa ! Ouvrir un conte', C1),
      ('sw-k7c-2', 'Sungura mjanja: the clever hare', 'Sungura mjanja : le lièvre rusé', C2),
      ('sw-k7c-3', 'Tembo na Kiboko: the tug of war', 'Tembo na Kiboko : le tir à la corde', C3),
      ('sw-k7c-4', 'Funzo: the moral, tell your own', 'Funzo : la morale, raconte le tien', C4),
      ('sw-k7c-5', 'Revision: the tales chest', 'Révision : le coffre des contes', C5),
      ('sw-k7c-6', 'Usiku wa hadithi: a night of tales', 'Usiku wa hadithi : une nuit de contes', C6),
      ('sw-k7c-7', 'Mtihani wa msimulizi: the storyteller\'s test', "Mtihani wa msimulizi : l'épreuve du conteur", C7)]

if __name__ == '__main__':
    sk.write(START, END, 7, {1: S1, 2: S2, 3: S3})
