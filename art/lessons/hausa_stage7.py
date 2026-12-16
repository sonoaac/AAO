"""Hausa stage 7, Hawan Sallah (the Sallah Durbar): 3 sections x 7 lessons (12/13, notes/hausa-plan.md).
  1 The festival (Barka da Sallah, the Durbar horsemen before the Emir, Sani's kalangu + dance, wishes, the feast; final title)
  2 Hausa names (day names: Ladi, Talatu, Jummai, Asabe, Danladi; nicknames Audu / Sule / Garba; twins Hassan / Husaini +
    Gambo; Tanko / Kande; the naming day on the 7th day)
  3 Tatsuniya: folk tales ("Ga ta nan, ga ta nanku!" -> "Ta zo mu ji ta!", Gizo the spider and his wife Ƙoƙi, the closing
    "Ƙurunƙus", telling your own)
Scenes: Gidan Sarki front (scene 'obi': Sani's dance commands, kola, water, yams), talk cards. Run AFTER hausa_stage6.py:
  python art/lessons/hausa_stage7.py
Sources: Hawan Sallah = Kano / Zaria / Katsina Durbar after Eid prayers (Hawan Daushe etc.); naming (suna) on the 7th day
with the Malam announcing the name; day names after the weekday of birth; twin names Hassan / Husaini (Hassana / Husaina),
Gambo after twins. The tale openings / closing vary by area: native review, like every line. The Gizo tale is told as one
example tale (greed punished), not as a fixed traditional text."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('hk', Path(__file__).resolve().parent / 'hausa_kit.py')
hk = importlib.util.module_from_spec(spec); spec.loader.exec_module(hk)
m, ty, talk, act, road, WHO = hk.m, hk.ty, hk.talk, hk.act, hk.road, hk.WHO
topic, day, revision, boss = hk.topic, hk.day, hk.revision, hk.boss
START, END = '  // >>> stage-7 (art/lessons/hausa_stage7.py)', '  // <<< stage-7'

# ══ Section 1: the festival ══════════════════════════════════════════════════════════════════════════════════
A = 'ha-k7a1-'
A1 = topic(A, [
    ('Sallah', 'Eid festival', "Fête de l'Aïd", '"Sallah" = prayer, and the two Eid festivals: Ƙaramar Sallah (after Ramadan) and Babbar Sallah (the ram festival).',
     "« Sallah » = la prière, et les deux fêtes de l'Aïd : Ƙaramar Sallah (après le Ramadan) et Babbar Sallah (la fête du mouton)."),
    ('Hawan Sallah', 'The Sallah Durbar', 'Le Durbar de la Sallah', '"Hawa" = riding: the horsemen ride to greet the Emir after the Eid prayers.',
     "« Hawa » = la chevauchée : les cavaliers viennent saluer l'émir après la prière de l'Aïd."),
    ('Barka da Sallah', 'Happy Sallah', 'Bonne fête', None, None),
    ('Sarki', 'Emir, king', 'Émir, roi', None, None),
    ('Mahayi', 'Rider, horseman', 'Cavalier', None, None),
    ('Doki', 'Horse', 'Cheval', None, None),
], [
    (1, m(None, 'The whole city is out: "Yau ne Hawan Sallah!" What is happening today?', 'Toute la ville est dehors : « Yau ne Hawan Sallah ! » Que se passe-t-il ?', 'The Sallah Durbar',
          ['The Sallah Durbar', 'The rainy season', 'The new school year', 'The market day'], ['Le Durbar de la Sallah', 'La saison des pluies', 'La rentrée', 'Le jour de marché'],
          talk=talk('woman', 'Yau ne Hawan Sallah!', True, 'Barka da Sallah!'))),
    (5, m(None, 'Who do the horsemen ride to greet?', 'Qui les cavaliers viennent-ils saluer ?', 'The Emir', ['The Emir', 'The traders', 'The teachers', 'The children'],
          ['Le roi (émir)', 'Les commerçants', 'Les enseignants', 'Les enfants'],
          ex='In bright robes and turbans, the horsemen gallop up in groups and salute the Sarki in front of his palace.', exf="En robes et turbans éclatants, les cavaliers galopent par groupes et saluent le Sarki devant son palais.")),
    (9, m(None, 'Everyone greets each other. What do they say?', 'Tout le monde se salue. Que dit-on ?', 'Barka da Sallah!', ['Barka da Sallah!', 'Barka da yamma!', 'Sai an jima!', 'Sannu!'],
          ex='"Barka da Sallah" = blessings on the Sallah. The answer: "Barka kaɗan" or "Yauwa, barka!"', exf="« Barka da Sallah » = bénédictions pour la Sallah. Réponse : « Barka kaɗan » ou « Yauwa, barka ! »")),
    (13, act(None, 'Zo nan, mu kalli mahaya!', 'come', 'woman', ['sit', 'dance', 'water'], '"Mu kalli" = let us watch, "mahaya" = the riders.', "« Mu kalli » = regardons, « mahaya » = les cavaliers.")),
    (17, m(None, 'The riders sit on...', 'Les cavaliers sont montés sur des...', 'Dawakai', ['Dawakai', 'Kekuna', 'Motoci', 'Kujeru'], ex='"Dawakai" = horses (one: doki).', exf="« Dawakai » = des chevaux (un : doki).")),
])

A = 'ha-k7a2-'
A2 = topic(A, [
    ('Kalangu', 'Talking drum', 'Tambour parlant', '"Kalangu" = the hourglass talking drum: squeeze its strings and it copies the tones of Hausa.',
     "« Kalangu » = le tambour parlant en sablier : serre ses cordes et il imite les tons du haoussa."),
    ('Makaɗi', 'Drummer', 'Tambourineur', None, None),
    ('Ganga tana magana', 'The drum is talking', 'Le tambour parle', None, None),
    ('Waƙa', 'Song', 'Chanson', None, None),
    ('Rera waƙa', 'Sing', 'Chanter', None, None),
    ('Rawa', 'Dance', 'Danse', None, None),
], [
    (1, m(None, 'Sani beats his kalangu and laughs: "Ganga tana magana!" What does he mean?', 'Sani bat son kalangu et rit : « Ganga tana magana ! » Que veut-il dire ?', 'The drum is talking',
          ['The drum is talking', 'The drum is broken', 'The drum is new', 'The drum is quiet'], ['Le tambour parle', 'Le tambour est cassé', 'Le tambour est neuf', 'Le tambour se tait'],
          talk=talk('obinna', 'Ganga tana magana!', True, 'Madalla!'),
          ex='Hausa has tones too, so the kalangu can "say" praise words by copying their high and low tones.', exf="Le haoussa a aussi des tons : le kalangu « dit » des louanges en imitant leurs tons.")),
    (4, act(None, 'Tashi! Mu yi rawa!', 'stand', 'obinna', ['sit', 'water', 'kola'], 'Stand up for the dance.', "Lève-toi pour la danse.", seated=True)),
    (7, act(None, 'Yi rawa!', 'dance', 'obinna', ['sit', 'left', 'right'], '"Yi rawa" = dance!', "« Yi rawa » = danse !")),
    (10, act(None, 'Yi dama, ka yi rawa!', 'right', 'obinna', ['left', 'sit', 'water'], 'Dance to the right.', "Danse vers la droite.")),
    (13, act(None, 'Yanzu ka yi hagu!', 'left', 'obinna', ['right', 'sit', 'kola'], 'Now the left.', "Maintenant la gauche.")),
    (16, m(None, 'Amina sings along. Which words?', 'Amina chante avec eux. Quels mots ?', 'Rera waƙa', ['Rera waƙa', 'Yi barci', 'Saya', 'Karanta'])),
    (19, act(None, 'Ya isa! Zauna, ka huta.', 'sit', 'obinna', ['stand', 'dance', 'water'], '"Ya isa" = that is enough. Sit and rest.', "« Ya isa » = ça suffit. Assieds-toi et repose-toi.")),
])

A = 'ha-k7a3-'
A3 = topic(A, [
    ('Allah ya maimaita mana', 'May God bring it round again for us', 'Que Dieu nous la fasse revivre', '"Maimaita" = repeat: may we see the next Sallah too.',
     "« Maimaita » = répéter : puissions-nous voir la prochaine Sallah aussi."),
    ('Amin', 'Amen', 'Amen', None, None),
    ('Sannu da shiri', 'Well done for preparing', 'Bravo pour les préparatifs', None, None),
    ('Zaman lafiya', 'Peace', 'Paix', '"Zaman lafiya" = living in health: peace.', "« Zaman lafiya » = vivre en bonne santé : la paix."),
    ('Murna', 'Joy', 'Joie', None, None),
    ('Baɗi', 'Next year', "L'an prochain", None, None),
], [
    (1, m(None, 'Malam Garba blesses everyone: "Allah ya maimaita mana!" What do you answer?', 'Malam Garba bénit tout le monde : « Allah ya maimaita mana ! » Que réponds-tu ?', 'Amin!',
          ['Amin!', "A'a!", 'Babu!', 'Na ƙoshi!'], talk=talk('elder', 'Allah ya maimaita mana!', True, 'Amin!'))),
    (5, m(None, 'Inna cooked for three days. What do you tell her?', 'Inna a cuisiné pendant trois jours. Que lui dis-tu ?', 'Sannu da shiri, Inna',
          ['Sannu da shiri, Inna', 'Barka da yamma, Inna', 'A sauka lafiya, Inna', 'Ina jin barci, Inna'])),
    (9, act(None, 'Don Allah, kawo goro don addu\'ar Sallah.', 'kola', 'elder', ['water', 'sit', 'come'], 'Kola for the Sallah prayer.', "La kola pour la prière de la Sallah.")),
    (13, m(None, 'Malam Garba: "Allah ya kai mu baɗi!" What is he wishing?', 'Malam Garba : « Allah ya kai mu baɗi ! » Que souhaite-t-il ?', 'To celebrate again next year',
           ['To celebrate again next year', 'To stop the festival', 'To leave town', 'To sell the drum'], ["Fêter encore l'an prochain", 'Arrêter la fête', 'Quitter la ville', 'Vendre le tambour'])),
    (17, m(None, 'What is "murna"?', 'Que veut dire « murna » ?', 'Joy', ['Joy', 'Peace', 'Food', 'A drum'], ['Joie', 'Paix', 'Nourriture', 'Un tambour'])),
])

A = 'ha-k7a4-'
A4 = topic(A, [
    ('Biki', 'Feast, celebration', 'Festin, fête', None, None),
    ('Rago', 'Ram', 'Bélier', '"Rago" = the ram slaughtered at Babbar Sallah and shared with family and the poor.', "« Rago » = le bélier égorgé à la Babbar Sallah et partagé avec la famille et les pauvres."),
    ("'Yan uwa", 'Relatives', 'La famille', None, None),
    ('Aboki', 'Friend', 'Ami', None, None),
    ('Raba', 'Share', 'Partager', None, None),
    ('Kyauta', 'Gift', 'Cadeau', None, None),
], [
    (2, act(None, 'Kawo doya don biki.', 'giveyam', 'ugo', ['water', 'kola', 'sit'], 'Yams for the feast.', "Des ignames pour le festin.")),
    (6, m(None, 'At the feast, Musa shares with his friends. "Mu raba ___."', 'Au festin, Musa partage avec ses amis. « Mu raba ___. »', 'abinci',
          ['abinci', 'ƙofa', 'allo', 'achaba'])),
    (10, act(None, 'Karɓi wannan kyauta, abokina.', 'yam', 'ugo', ['giveyam', 'water', 'basket'], '"Kyauta" = gift: take the yam he gives you.', "« Kyauta » = cadeau : prends l'igname qu'il te donne.", held=['yam'])),
    (14, m(None, 'Who comes home for Sallah?', 'Qui rentre pour la Sallah ?', 'The whole family', ['The whole family', 'Nobody', 'Only the Emir', 'Only the drummers'],
           ['Toute la famille', 'Personne', "Seulement l'émir", 'Seulement les tambourineurs'], talk=talk('woman', "Duk 'yan uwa suna nan!", True))),
    (18, act(None, 'Zauna, mu ci abinci tare.', 'sit', 'woman', ['stand', 'come', 'water'], '"Tare" = together.', "« Tare » = ensemble.")),
])

A5 = revision('ha-k7a5-', [A1, A2, A3, A4])

A6 = day('ha-k7a6-', [
    (1, m(None, 'Sallah morning. You greet Inna:', 'Le matin de la Sallah. Tu salues Inna :', 'Ina kwana, barka da Sallah!', ['Ina kwana, barka da Sallah!', 'Sai da safe!', 'Barka da yamma!', 'Rage mini!'])),
    (4, act(None, 'Zo nan, ɗana. Barka da Sallah!', 'come', 'elder', ['sit', 'kola', 'water'], 'Malam Garba calls you.', "Malam Garba t'appelle.", seated=True)),
    (7, act(None, 'Kawo goro.', 'kola', 'elder', ['water', 'sit', 'come'], 'Kola for the prayer.', "La kola pour la prière.")),
    (10, m(None, 'The riders gallop up and stop before the palace! Amina whispers "Suna gaishe da Sarki." What are they doing?', "Les cavaliers galopent et s'arrêtent devant le palais ! Amina chuchote « Suna gaishe da Sarki. » Que font-ils ?",
           'Greeting the Emir', ['Greeting the Emir', 'Selling horses', 'Going to school', 'Cooking'], ["Ils saluent l'émir", 'Ils vendent des chevaux', "Ils vont à l'école", 'Ils cuisinent'])),
    (13, act(None, 'Tashi! Kalangu ta fara!', 'stand', 'obinna', ['sit', 'water', 'kola'], '"Ta fara" = it has started.', "« Ta fara » = il a commencé.", seated=True)),
    (16, act(None, 'Yi rawa!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Dance with Sani!', "Danse avec Sani !")),
    (19, m(None, 'Night: Malam Garba says "Allah ya maimaita mana!" You answer:', 'Le soir : Malam Garba dit « Allah ya maimaita mana ! » Tu réponds :', 'Amin!', ['Amin!', "A'a!", 'Na ƙoshi!', 'Babu!'])),
], [A1, A2, A3, A4])

A7 = boss('ha-k7a7-',
          m(None, 'The festival test. Greet the city on Sallah day:', "L'épreuve de la fête. Salue la ville le jour de la Sallah :", 'Barka da Sallah!',
            ['Barka da Sallah!', 'Barka da yamma!', 'Sannu!', 'A sauka lafiya!'], talk=talk('elder', 'Jarrabawar ƙarshe ce!', False, 'Madalla!')),
          m(None, 'Malam Garba: "Kai sarkin magana ne!" What are you now?', 'Malam Garba : « Kai sarkin magana ne ! » Que es-tu maintenant ?', 'A master of words',
            ['A master of words', 'A visitor', 'A drummer', 'A trader'], ['Un maître de la parole', 'Un visiteur', 'Un tambourineur', 'Un commerçant'],
            ex='"Sarkin magana" = king of speech: someone who speaks Hausa well. Your final title!',
            exf="« Sarkin magana » = roi de la parole : quelqu'un qui parle bien le haoussa. Ton titre final !", talk=talk('elder', 'Kai sarkin magana ne!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('ha-k7a-1', 'Hawan Sallah: the Durbar', 'Hawan Sallah : le Durbar', A1),
      ('ha-k7a-2', 'Kalangu: the talking drum', 'Kalangu : le tambour parlant', A2),
      ('ha-k7a-3', 'Barka da Sallah: festival wishes', 'Barka da Sallah : les vœux de fête', A3),
      ('ha-k7a-4', 'Biki: the feast', 'Biki : le festin', A4),
      ('ha-k7a-5', 'Revision: the festival chest', 'Révision : le coffre de la fête', A5),
      ('ha-k7a-6', 'Ranar Sallah: festival day', 'Ranar Sallah : le jour de fête', A6),
      ('ha-k7a-7', 'Jarrabawar ƙarshe: the final test', "Jarrabawar ƙarshe : l'épreuve finale", A7)]

# ══ Section 2: Hausa names ═══════════════════════════════════════════════════════════════════════════════════
A = 'ha-k7b1-'
B1 = topic(A, [
    ('Suna', 'Name', 'Nom', None, None),
    ('Ladi', 'Name: girl born on Sunday', 'Prénom : fille née un dimanche', '"Ladi" comes from Lahadi (Sunday); a boy born on Sunday is often "Danladi".',
     "« Ladi » vient de Lahadi (dimanche) ; un garçon né un dimanche s'appelle souvent « Danladi »."),
    ('Talatu', 'Name: girl born on Tuesday', 'Prénom : fille née un mardi', None, None),
    ('Jummai', 'Name: girl born on Friday', 'Prénom : fille née un vendredi', None, None),
    ('Asabe', 'Name: girl born on Saturday', 'Prénom : fille née un samedi', None, None),
    ('Danladi', 'Name: boy born on Sunday', 'Prénom : garçon né un dimanche', None, None),
], [
    (1, m(None, 'Amina explains her friend\'s name: "An haife ta ranar Lahadi, shi ya sa ake ce mata Ladi." Why is she called Ladi?', "Amina explique le prénom de son amie : « An haife ta ranar Lahadi, shi ya sa ake ce mata Ladi. » Pourquoi s'appelle-t-elle Ladi ?",
          'She was born on a Sunday', ['She was born on a Sunday', 'She is a twin', 'She is the eldest', 'She likes the market'], ['Elle est née un dimanche', 'Elle est jumelle', "C'est l'aînée", 'Elle aime le marché'],
          talk=talk('woman', 'Ladi aminiyata ce.', True, 'Madalla!'),
          ex='Many Hausa names tell the day you were born: Ladi (Sunday), Talatu (Tuesday), Jummai (Friday), Asabe (Saturday).', exf="Beaucoup de prénoms haoussa disent le jour de naissance : Ladi (dimanche), Talatu (mardi), Jummai (vendredi), Asabe (samedi).")),
    (5, m(None, 'A girl born on Tuesday (Talata) is often called...', 'Une fille née un mardi (Talata) s\'appelle souvent...', 'Talatu', ['Talatu', 'Jummai', 'Asabe', 'Ladi'])),
    (9, m(None, 'Which name is for a girl born on Friday?', 'Quel prénom pour une fille née un vendredi ?', 'Jummai', ['Jummai', 'Talatu', 'Ladi', 'Danladi'])),
    (13, m(None, 'Amina asks you: "Mece ce ma\'anar sunanka?" What does she want?', "Amina te demande : « Mece ce ma'anar sunanka ? » Que veut-elle ?", 'The meaning of your name',
           ['The meaning of your name', 'Your age', 'Your town', 'Your food'], ['Le sens de ton prénom', 'Ton âge', 'Ta ville', 'Ton plat'], talk=talk('woman', "Mece ce ma'anar sunanka?"))),
])

A = 'ha-k7b2-'
B2 = topic(A, [
    ("'Yan biyu", 'Twins', 'Jumeaux', '"\'Yan biyu" = the two children: twins.', "« 'Yan biyu » = les deux enfants : des jumeaux."),
    ('Hassan', 'Name: first twin boy', 'Prénom : premier jumeau', None, None),
    ('Husaini', 'Name: second twin boy', 'Prénom : second jumeau', '"Hassan" and "Husaini" (girls: Hassana and Husaina), after the Prophet\'s twin-like grandsons.',
     "« Hassan » et « Husaini » (filles : Hassana et Husaina), d'après les petits-fils du Prophète."),
    ('Gambo', 'Name: born after twins', 'Prénom : né après des jumeaux', None, None),
    ('Tanko', 'Name: boy after many girls', 'Prénom : garçon après plusieurs filles', None, None),
    ('Kande', 'Name: girl after many boys', 'Prénom : fille après plusieurs garçons', None, None),
], [
    (1, m(None, 'What are twins called in Hausa?', 'Comment dit-on « jumeaux » en haoussa ?', "'Yan biyu", ["'Yan biyu", 'Yara', "'Yan uwa", 'Abokai'])),
    (5, m(None, 'Twin boys are often named...', 'Des jumeaux garçons s\'appellent souvent...', 'Hassan and Husaini', ['Hassan and Husaini', 'Tanko and Kande', 'Ladi and Asabe', 'Audu and Sule'],
          ['Hassan et Husaini', 'Tanko et Kande', 'Ladi et Asabe', 'Audu et Sule'])),
    (9, m(None, 'A baby born just after twins is called...', "Un bébé né juste après des jumeaux s'appelle...", 'Gambo', ['Gambo', 'Hassan', 'Talatu', 'Tanko'])),
    (13, m(None, 'These names (Gambo, Tanko, Kande...) come from...', 'Ces prénoms (Gambo, Tanko, Kande...) viennent de...', 'The family before the baby',
           ['The family before the baby', 'The weather', 'The market price', "The Emir's orders"], ['La famille avant le bébé', 'La météo', 'Le prix au marché', "Les ordres de l'émir"],
           ex='Tanko = a boy after several girls, Kande = a girl after several boys, Gambo = after twins.', exf="Tanko = un garçon après plusieurs filles, Kande = une fille après plusieurs garçons, Gambo = après des jumeaux.")),
    (17, m(None, "Amina's cousins are twin girls. The second one is...", "Les cousines d'Amina sont jumelles. La seconde est...", 'Husaina', ['Husaina', 'Hassana', 'Gambo', 'Kande'],
           talk=talk('woman', 'Ga Hassana da Husaina!', True))),
])

A = 'ha-k7b3-'
B3 = topic(A, [
    ('Laƙabi', 'Nickname', 'Surnom', '"Laƙabi" = the everyday name used instead of the long one.', "« Laƙabi » = le nom de tous les jours, à la place du nom long."),
    ('Audu', 'Nickname for Abdullahi', "Surnom d'Abdullahi", None, None),
    ('Sule', 'Nickname for Sulaimanu', 'Surnom de Sulaimanu', None, None),
    ('Garba', 'Nickname for Abubakar', "Surnom d'Abubakar", None, None),
    ('Yabo', 'Praise', 'Louange', None, None),
    ('Kirari', 'Praise poem', 'Poème de louange', '"Kirari" = praise lines shouted for someone, by griots (maroƙa) or by the person himself.',
     "« Kirari » = des louanges criées pour quelqu'un, par les griots (maroƙa) ou par la personne elle-même."),
], [
    (1, m(None, 'Musa\'s uncle is called Abdullahi, but everyone says "Audu". What is Audu?', "L'oncle de Musa s'appelle Abdullahi, mais tout le monde dit « Audu ». Qu'est-ce qu'Audu ?", 'His nickname',
          ['His nickname', 'His job', 'His town', 'His drum'], ['Son surnom', 'Son métier', 'Sa ville', 'Son tambour'], talk=talk('ugo', 'Kawuna Audu ne!', True, 'Madalla!'))),
    (5, m(None, 'Our Malam Garba\'s full name is...', 'Le nom complet de notre Malam Garba est...', 'Abubakar', ['Abubakar', 'Sulaimanu', 'Abdullahi', 'Hassan'],
          ex='Garba is a common laƙabi for Abubakar.', exf="Garba est un laƙabi courant pour Abubakar.")),
    (9, m(None, 'At the Durbar, the maroƙa shout praise lines for the riders. What is that?', 'Au Durbar, les maroƙa crient des louanges pour les cavaliers. Comment ça s\'appelle ?', 'Kirari',
          ['Kirari', 'Kasuwa', 'Kalangu', 'Kuɗi'], talk=talk('elder', 'Na gode, na gode!', True))),
    (13, act(None, 'Zo nan, Audu na!', 'come', 'elder', ['sit', 'water', 'kola'], 'Malam Garba calls you by a friendly nickname.', "Malam Garba t'appelle par un surnom affectueux.")),
    (17, m(None, 'Which word means "praise"?', 'Quel mot veut dire « louange » ?', 'Yabo', ['Yabo', 'Rawa', 'Saya', 'Barci'])),
])

A = 'ha-k7b4-'
B4 = topic(A, [
    ('Ranar suna', 'Naming day', 'Jour du baptême', '"Ranar suna" = the day of the name: the 7th day after the birth, when the Malam announces the name.',
     "« Ranar suna » = le jour du nom : le 7e jour après la naissance, quand le Malam annonce le nom."),
    ('Jariri', 'New baby', 'Nouveau-né', None, None),
    ('Dabino', 'Dates (fruit)', 'Dattes', 'Dates and kola are shared at the naming.', "On partage des dattes et de la kola au baptême."),
    ('Barka da haihuwa', 'Congratulations on the birth', 'Félicitations pour la naissance', None, None),
    ('Allah ya raya', 'May God let the child grow', "Que Dieu fasse grandir l'enfant", None, None),
    ('Albarka', 'Blessing', 'Bénédiction', None, None),
], [
    (1, m(None, "Amina's aunt had a baby. What do you say to her?", "La tante d'Amina a eu un bébé. Que lui dis-tu ?", 'Barka da haihuwa!', ['Barka da haihuwa!', 'Yaya ciniki?', 'Sannu!', 'Barka da Sallah!'])),
    (5, m(None, 'On which day is the name announced?', 'Quel jour annonce-t-on le nom ?', 'The 7th day', ['The 7th day', 'The 1st day', 'After one year', 'On market day'],
          ['Le 7e jour', 'Le 1er jour', 'Après un an', 'Le jour de marché'])),
    (9, act(None, 'Kawo goro don ranar suna.', 'kola', 'elder', ['water', 'sit', 'come'], 'Kola is shared at the naming too.', "La kola est aussi partagée au baptême.")),
    (13, act(None, 'Kawo ruwa.', 'water', 'elder', ['kola', 'sit', 'come'], 'Water for the guests.', "De l'eau pour les invités.")),
    (17, m(None, 'The Malam announces the name and prays: "Allah ya raya!" Everyone answers...', 'Le Malam annonce le nom et prie : « Allah ya raya ! » Tout le monde répond...', 'Amin!',
           ['Amin!', "A'a!", 'Ya ƙare!', 'Na ƙoshi!'], talk=talk('elder', 'Sunanta Jummai!', True, 'Amin!'))),
])

B5 = revision('ha-k7b5-', [B1, B2, B3, B4])

B6 = day('ha-k7b6-', [
    (1, m(None, 'The 7th day after the birth: the naming! You greet the family:', 'Le 7e jour après la naissance : le baptême ! Tu salues la famille :', 'Barka da haihuwa!',
          ['Barka da haihuwa!', 'Barka da yamma!', 'A sauka lafiya!', 'Rage mini!'])),
    (4, act(None, 'Ku shigo, ku zauna.', 'sit', 'woman', ['stand', 'come', 'water'], 'Come in and sit.', "Entre et assieds-toi.")),
    (7, act(None, 'Kawo goro don jariri.', 'kola', 'elder', ['water', 'sit', 'come'], 'Kola for the new baby.', "La kola pour le bébé.")),
    (10, m(None, 'The baby was born on a Friday. A good name?', 'Le bébé est né un vendredi. Un bon prénom ?', 'Jummai', ['Jummai', 'Talatu', 'Ladi', 'Gambo'])),
    (13, m(None, 'Grandma calls out praise lines for the baby\'s family. What is that?', 'Grand-mère crie des louanges pour la famille du bébé. Comment ça s\'appelle ?', 'Kirari', ['Kirari', 'Kasuwa', 'Kuɗi', 'Mota'])),
    (16, act(None, 'Mu yi rawa!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Sani drums for the new baby: dance!', "Sani joue pour le bébé : danse !")),
    (19, m(None, 'Last prayer: "Allah ya raya ta!" You answer:', 'Dernière prière : « Allah ya raya ta ! » Tu réponds :', 'Amin!', ['Amin!', "A'a!", 'Babu!', 'Ya yi tsada!'],
           ex='"Ya raya ta" = let her grow up.', exf="« Ya raya ta » = qu'elle grandisse.")),
], [B1, B2, B3, B4])

B7 = boss('ha-k7b7-',
          m(None, 'The names test. "Ladi" means...', "L'épreuve des prénoms. « Ladi » veut dire...", 'Born on a Sunday',
            ['Born on a Sunday', 'Born after twins', 'A first twin', 'A nickname for Abubakar'], ['Née un dimanche', 'Née après des jumeaux', 'Une première jumelle', "Un surnom d'Abubakar"],
            talk=talk('elder', 'Jarrabawar suna ce!', False, 'Madalla!')),
          m(None, 'Malam Garba: "Ka san sunayen Hausa!" What do you know?', 'Malam Garba : « Ka san sunayen Hausa ! » Que sais-tu ?', 'Hausa names',
            ['Hausa names', 'Hausa songs', 'Hausa prices', 'Hausa roads'], ['Les prénoms haoussa', 'Les chansons haoussa', 'Les prix haoussa', 'Les routes haoussa'],
            talk=talk('elder', 'Ka san sunayen Hausa!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('ha-k7b-1', 'Suna: names of the days', 'Suna : les prénoms des jours', B1),
      ('ha-k7b-2', "'Yan biyu: twin names", "'Yan biyu : les prénoms des jumeaux", B2),
      ('ha-k7b-3', 'Laƙabi da kirari: nicknames and praise', 'Laƙabi da kirari : surnoms et louanges', B3),
      ('ha-k7b-4', 'Ranar suna: the naming day', 'Ranar suna : le baptême', B4),
      ('ha-k7b-5', 'Revision: the names chest', 'Révision : le coffre des prénoms', B5),
      ('ha-k7b-6', 'Bikin suna: a naming day', 'Bikin suna : un jour de baptême', B6),
      ('ha-k7b-7', 'Jarrabawar suna: the names test', "Jarrabawar suna : l'épreuve des prénoms", B7)]

# ══ Section 3: tatsuniya, folk tales ═════════════════════════════════════════════════════════════════════════
A = 'ha-k7c1-'
C1 = topic(A, [
    ('Tatsuniya', 'Folk tale', 'Conte', None, None),
    ('Labari', 'Story, news', 'Histoire, nouvelle', None, None),
    ('Ga ta nan, ga ta nanku!', "The storyteller's call", "L'appel du conteur", '"Ga ta nan, ga ta nanku!" (here it is, here it is for you) opens a tale; everyone answers "Ta zo mu ji ta!" (let it come, so we hear it).',
     "« Ga ta nan, ga ta nanku ! » (la voici, la voici pour vous) ouvre un conte ; tout le monde répond « Ta zo mu ji ta ! » (qu'il vienne, qu'on l'écoute)."),
    ('Ta zo mu ji ta!', "The listeners' answer", 'La réponse des auditeurs', None, None),
    ('Wata rana', 'One day, once upon a time', 'Un jour, il était une fois', None, None),
    ('Ji', 'Hear, listen', 'Entendre, écouter', None, None),
], [
    (1, m(None, 'Night, in the courtyard. Malam Garba calls "Ga ta nan, ga ta nanku!" What do the children answer?', 'La nuit, dans la cour. Malam Garba lance « Ga ta nan, ga ta nanku ! » Que répondent les enfants ?', 'Ta zo mu ji ta!',
          ['Ta zo mu ji ta!', 'Amin!', "A'a!", 'Na gode!'], talk=talk('elder', 'Ga ta nan, ga ta nanku!', True, 'Ta zo mu ji ta!'),
          ex='The call and answer open the tale: now everyone is listening.', exf="L'appel et la réponse ouvrent le conte : tout le monde écoute.")),
    (5, act(None, 'Ku zauna, ku ji tatsuniya.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit and listen to the tale.', "Asseyez-vous et écoutez le conte.")),
    (9, m(None, 'How does the tale begin? "___, Gizo yana zaune a wani gari..."', 'Comment commence le conte ? « ___, Gizo yana zaune a wani gari... »', 'Wata rana',
          ['Wata rana', 'Sai gobe', 'Barka da zuwa', 'Gobe'], ex='"Wata rana, Gizo yana zaune a wani gari" = one day, Gizo was living in a town.', exf="« Wata rana, Gizo yana zaune a wani gari » = un jour, Gizo vivait dans une ville.")),
    (13, m(None, 'Who is the hero of most Hausa tatsuniya?', 'Qui est le héros de la plupart des tatsuniya ?', 'Gizo the spider', ['Gizo the spider', 'The Emir', 'A drummer', 'A teacher'],
           ["Gizo l'araignée", "L'émir", 'Un tambourineur', 'Un enseignant'])),
    (17, m(None, 'What is "labari"?', 'Que veut dire « labari » ?', 'Story', ['Story', 'Song', 'Drum', 'Feast'], ['Histoire', 'Chanson', 'Tambour', 'Festin'])),
])

A = 'ha-k7c2-'
C2 = topic(A, [
    ('Gizo', 'Spider (the trickster)', 'Araignée (le rusé)', None, None),
    ('Ƙoƙi', "The spider's wife", "La femme de l'araignée", None, None),
    ('Wayo', 'Cleverness, trickery', 'Ruse', None, None),
    ('Kwaɗayi', 'Greed', 'Avidité', None, None),
    ('Zuma', 'Honey', 'Miel', None, None),
    ('Daji', 'The bush', 'La brousse', None, None),
], [
    (1, m(None, 'In this tale the animals find a pot of zuma in the daji and agree to share it. What is zuma?', "Dans ce conte, les animaux trouvent un pot de zuma dans la brousse et décident de le partager. Qu'est-ce que la zuma ?",
          'Honey', ['Honey', 'Water', 'Rice', 'Salt'], ['Du miel', "De l'eau", 'Du riz', 'Du sel'], talk=talk('elder', 'Wata rana, dabbobi suka sami zuma...'))),
    (5, m(None, 'Gizo says "I will guard it tonight!" With his wayo, what does he plan?', 'Gizo dit « Je le garde cette nuit ! » Avec sa ruse, que prépare-t-il ?', 'To eat it alone',
          ['To eat it alone', 'To share it', 'To sell it', 'To give it to his wife'], ['Le manger tout seul', 'Le partager', 'Le vendre', 'Le donner à Ƙoƙi'])),
    (9, m(None, 'Which word describes Gizo here?', 'Quel mot décrit Gizo ici ?', 'Kwaɗayi', ['Kwaɗayi', 'Haƙuri', 'Ladabi', 'Ƙwazo'])),
    (13, m(None, 'Who often scolds Gizo in the tales?', 'Qui gronde souvent Gizo dans les contes ?', 'His wife', ['His wife', 'The Emir', 'The teacher', 'The drummer'],
           ['Sa femme', "L'émir", "L'enseignant", 'Le tambourineur'])),
    (17, m(None, 'What is "daji"?', 'Que veut dire « daji » ?', 'The bush', ['The bush', 'The market', 'The palace', 'The school'], ['La brousse', 'Le marché', 'Le palais', "L'école"])),
])

A = 'ha-k7c3-'
C3 = topic(A, [
    ('Fushi', 'Anger', 'Colère', None, None),
    ('Kama', 'Catch', 'Attraper', None, None),
    ('Ɗaure', 'Tie', 'Attacher', None, None),
    ('Ƙugu', 'Waist', 'Taille', None, None),
    ('Siriri', 'Thin', 'Mince', None, None),
    ('Darasi', 'Lesson', 'Leçon', None, None),
], [
    (1, m(None, 'In the morning the pot is empty. The animals are full of fushi. What do they do?', 'Le matin, le pot est vide. Les animaux sont en colère. Que font-ils ?', 'They catch Gizo',
          ['They catch Gizo', 'They thank Gizo', 'They buy more honey', 'They go to sleep'], ['Ils attrapent Gizo', 'Ils remercient Gizo', "Ils rachètent du miel", 'Ils vont dormir'])),
    (5, m(None, 'Gizo had tied a rope tight round his waist to fit all the honey in. "Ya ɗaure ƙugunsa." What did he tie?', 'Gizo avait serré une corde autour de sa taille pour avaler tout le miel. « Ya ɗaure ƙugunsa. » Qu\'a-t-il attaché ?', 'His waist',
          ['His waist', 'His head', 'His legs', 'The pot'], ['Sa taille', 'Sa tête', 'Ses pattes', 'Le pot'], talk=talk('elder', 'Gizo ya ɗaure ƙugunsa!'))),
    (9, m(None, 'The tale says that is why the spider\'s waist is...', "Le conte dit que c'est pourquoi la taille de l'araignée est...", 'Thin', ['Thin', 'Gold', 'Long', 'Wet'],
          ['Mince', 'Dorée', 'Longue', 'Mouillée'], ex='"Siriri" = thin: the spider\'s waist is thin to this day, says the tale.', exf="« Siriri » = mince : la taille de l'araignée est mince jusqu'à ce jour, dit le conte.")),
    (13, m(None, 'What is the darasi (lesson) of the tale?', 'Quelle est la leçon du conte ?', 'Greed gets you caught', ['Greed gets you caught', 'Always guard honey', 'Animals are bad', 'Eat fast'],
           ["L'avidité finit mal", 'Garde toujours le miel', 'Les animaux sont méchants', 'Mange vite'])),
    (17, m(None, 'Which saying from Gidan Sarki fits too?', 'Quel proverbe du Gidan Sarki convient aussi ?', 'Abin da ka shuka shi za ka girba', ['Abin da ka shuka shi za ka girba', 'Lafiya uwar jiki', 'Barka da Sallah', 'Sai an jima'],
           ex='What you sow is what you will reap: Gizo sowed greed.', exf="Ce que tu sèmes, tu le récolteras : Gizo a semé l'avidité.")),
])

A = 'ha-k7c4-'
C4 = topic(A, [
    ('Ba da labari', 'Tell a story', 'Raconter une histoire', None, None),
    ('Da farko', 'At first', 'Au début', None, None),
    ('Sai', 'Then', 'Puis', None, None),
    ('A ƙarshe', 'At the end', 'À la fin', None, None),
    ('Ƙurunƙus', 'The end (of a tale)', 'Fin (du conte)', '"Ƙurunƙus kan ɓera" = the end, the closing words of many tales (they vary by area).', "« Ƙurunƙus kan ɓera » = la fin, les mots de clôture de beaucoup de contes (ils varient selon les régions)."),
    ('Dariya', 'Laughter', 'Rire', None, None),
], [
    (1, m(None, 'Your turn! Malam Garba says "Ba mu labari." What should you do?', 'À toi ! Malam Garba dit « Ba mu labari. » Que dois-tu faire ?', 'Tell us a story',
          ['Tell us a story', 'Sing a song', 'Go to bed', 'Cook dinner'], ['Nous raconter une histoire', 'Chanter une chanson', 'Aller au lit', 'Faire le dîner'],
          talk=talk('elder', 'Ba mu labari.', True, 'Madalla!'))),
    (5, m(None, 'How do you open your tale?', 'Comment ouvres-tu ton conte ?', 'Ga ta nan, ga ta nanku!', ['Ga ta nan, ga ta nanku!', 'Ta zo mu ji ta!', 'Sai an jima!', 'Barka da Sallah!'])),
    (9, m(None, 'Put the story in order: at first, then...', "Mets le conte dans l'ordre : au début, puis...", 'Sai', ['Sai', 'Da farko', 'Wata rana', 'Ƙurunƙus'])),
    (13, m(None, 'How do you close your tale?', 'Comment fermes-tu ton conte ?', 'Ƙurunƙus!', ['Ƙurunƙus!', 'Ga ta nan!', 'Ta zo mu ji ta!', 'Amin!'])),
    (17, m(None, 'Everyone laughs: "Mun yi dariya sosai!" How was your story?', 'Tout le monde rit : « Mun yi dariya sosai ! » Comment était ton conte ?', 'Very funny',
           ['Very funny', 'Very sad', 'Too long', 'Boring'], ['Très drôle', 'Très triste', 'Trop long', 'Ennuyeux'], talk=talk('woman', 'Mun yi dariya sosai!', True))),
])

C5 = revision('ha-k7c5-', [C1, C2, C3, C4])

C6 = day('ha-k7c6-', [
    (1, m(None, 'The last night of Sallah. Everyone sits in the courtyard. Malam Garba: "Ga ta nan, ga ta nanku!"', 'La dernière nuit de la Sallah. Tous dans la cour. Malam Garba : « Ga ta nan, ga ta nanku ! »', 'Ta zo mu ji ta!',
          ['Ta zo mu ji ta!', 'Ga ta nan!', 'Amin!', 'Na gode!'])),
    (4, act(None, 'Ku zauna, ku ji.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit and listen.', "Assieds-toi et écoute.")),
    (7, m(None, '"Wata rana, Gizo..." Who is the tale about?', '« Wata rana, Gizo... » De qui parle le conte ?', 'The spider', ['The spider', 'The goat', 'The Emir', 'The drum'],
          ["L'araignée", 'La chèvre', "L'émir", 'Le tambour'])),
    (10, act(None, 'Kawo wa Malam ruwa.', 'water', 'woman', ['kola', 'sit', 'come'], 'Water for the storyteller.', "De l'eau pour le conteur.")),
    (13, m(None, "The tale's lesson about greed:", "La leçon du conte sur l'avidité :", 'Greed gets you caught', ['Greed gets you caught', 'Always guard honey', 'Eat alone', 'Never share'],
           ["L'avidité finit mal", 'Garde toujours le miel', 'Mange seul', 'Ne partage jamais'])),
    (16, act(None, 'Mu yi rawa don ƙarshen Sallah!', 'dance', 'obinna', ['sit', 'left', 'right'], 'One last dance for the end of Sallah.', "Une dernière danse pour la fin de la Sallah.")),
    (19, m(None, 'Goodnight, Sallah. What does everyone say?', 'Bonne nuit, la Sallah. Que dit tout le monde ?', 'Sai da safe! Barka da Sallah!', ['Sai da safe! Barka da Sallah!', 'Ina kwana!', 'Rage mini!', 'Ya ƙare!'])),
], [C1, C2, C3, C4])

C7 = boss('ha-k7c7-',
          m(None, 'The storyteller test. Open a tale:', "L'épreuve du conteur. Ouvre un conte :", 'Ga ta nan, ga ta nanku!', ['Ga ta nan, ga ta nanku!', 'Ta zo mu ji ta!', 'Amin!', 'Ƙurunƙus!'],
            talk=talk('elder', 'Jarrabawar ƙarshe!', False, 'Ta zo mu ji ta!')),
          m(None, 'Amina hugs you: "Ka iya Hausa!" What did you do?', 'Amina te serre dans ses bras : « Ka iya Hausa ! » Qu\'as-tu fait ?',
            'You learned Hausa!', ['You learned Hausa!', 'You got lost', 'You sold the drum', 'You slept'], ['Tu as appris le haoussa !', "Tu t'es perdu", 'Tu as vendu le tambour', 'Tu as dormi'],
            ex='"Ka iya Hausa" = you can speak Hausa. Sannu da ƙoƙari: well done on the whole course!', exf="« Ka iya Hausa » = tu sais parler haoussa. Sannu da ƙoƙari : bravo pour tout le parcours !",
            talk=talk('woman', 'Ka iya Hausa!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('ha-k7c-1', 'Ga ta nan! How tales begin', 'Ga ta nan ! Comment commencent les contes', C1),
      ('ha-k7c-2', 'Gizo and the honey', 'Gizo et le miel', C2),
      ('ha-k7c-3', "Why the spider's waist is thin", "Pourquoi l'araignée a la taille fine", C3),
      ('ha-k7c-4', 'Ba da labari: tell your own', 'Ba da labari : raconte le tien', C4),
      ('ha-k7c-5', 'Revision: the story chest', 'Révision : le coffre des contes', C5),
      ('ha-k7c-6', 'Daren tatsuniya: a night of tales', 'Daren tatsuniya : une nuit de contes', C6),
      ('ha-k7c-7', "Jarrabawa: the storyteller's test", "Jarrabawa : l'épreuve du conteur", C7)]

if __name__ == '__main__':
    hk.write(START, END, 7, {1: S1, 2: S2, 3: S3})
