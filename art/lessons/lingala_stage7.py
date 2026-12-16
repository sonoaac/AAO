"""Lingala stage 7, Lipanda (Independence Day, 30 June): 3 sections x 7 lessons (12/14, notes/lingala-plan.md).
Mirrors IGBO stage 7 lesson for lesson:
  1 The festival (Lipanda: the flag goes up, Fiston's mbonda, rumba + likembe + guitar, Feti malamu -> na yo pe,
    the feast: nsoso na mwambe; final title Nkolo ya Lingala)
  2 Congolese names (names that are words: Esengo, Elikya, Bolingo, Nkembo; twins mapasa with Nsimba + Nzuzi,
    the naming / baptism day, telling your name and birth day)
  3 Masapo: folk tales (the opening "Kala kala...", Koba the tortoise races Mboloko the antelope, the moral,
    closing and telling your own). Twin names Nsimba / Nzuzi come from Kikongo and are used across Kinshasa.
Run AFTER lingala_stage6.py:  python art/lessons/lingala_stage7.py      Every line needs native review."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


lk, l3, l4, l6 = load('lk', 'lingala_kit.py'), load('l3', 'lingala_stage3.py'), load('l4', 'lingala_stage4.py'), load('l6', 'lingala_stage6.py')
m, ty, talk, road, act, room, WHO = lk.m, lk.ty, lk.talk, lk.road, lk.act, lk.room, lk.WHO
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
cook, cloth, plates, kput = l3.cook, l4.cloth, l6.plates, l6.kput
START, END = '  // >>> stage-7 (art/lessons/lingala_stage7.py)', '  // <<< stage-7'

# ══ Section 1: the festival (Igbo: Iri Ji, music and dance, masquerades, wishes, revision, festival day, final test) ══
A = 'ln-k7a1-'
A1 = topic(A, [
    ('Lipanda', 'Independence', 'Indépendance', '"Lipanda" = independence: DR Congo became independent on 30 June 1960, and the day is a big festival.',
     "« Lipanda » = l'indépendance : la RD Congo est indépendante depuis le 30 juin 1960, et ce jour est une grande fête."),
    ('Feti', 'Party, festival', 'Fête', None, None),
    ('Bendele', 'Flag', 'Drapeau', None, None),
    ('Ekolo', 'Nation, country', 'Nation, pays', None, None),
    ('Mokonzi', 'Chief, leader', 'Chef', None, None),
    ('Molongo', 'Line, row (of a parade)', 'Rang, file (du défilé)', None, None),
], [
    (1, m(None, 'Every 30 June the whole country has a big festival. What does it celebrate?', 'Chaque 30 juin tout le pays fait une grande fête. Que célèbre-t-on ?', 'Lipanda',
          ['Lipanda', 'Mbotama', 'Zando', 'Kelasi'], talk=talk('elder', 'Lelo ezali feti ya Lipanda!', True, 'Malamu!'))),
    (4, act(None, 'Oyei malamu! Fanda elongo na biso.', 'sit', 'elder', ['stand', 'come', 'water'], 'Koko welcomes you to the festival: sit with us.', "Koko t'accueille à la fête : assieds-toi avec nous.")),
    (8, m(None, 'Sky blue, a red stripe, a yellow star. What is it?', "Bleu ciel, une bande rouge, une étoile jaune. Qu'est-ce que c'est ?", 'Bendele', ['Bendele', 'Liputa', 'Mbonda', 'Mwinda'],
          ex='"Bendele ya ekolo" = the national flag.', exf="« Bendele ya ekolo » = le drapeau national.")),
    (12, m(None, '"Ekolo" means ...?', '« Ekolo » veut dire ... ?', 'Nation', ['Nation', 'Flag', 'Drum', 'Market'], ['Nation', 'Drapeau', 'Tambour', 'Marché'])),
    (16, act(None, 'Telema! Bendele ezali komata!', 'stand', 'elder', ['sit', 'come', 'dance'], '"Bendele ezali komata" = the flag is going up: stand.', "« Bendele ezali komata » = le drapeau monte : lève-toi.", seated=True)),
    (19, m(None, 'Everyone wears their best cloth. Which one?', 'Tout le monde porte son plus beau tissu. Lequel ?', 'Liputa', ['Liputa', 'Mampa', 'Sabuni', 'Kopo'])),
])

A = 'ln-k7a2-'
A2 = topic(A, [
    ('Rumba', 'Congolese rumba', 'Rumba congolaise', '"Rumba" = Congolese rumba, guitar music on the UNESCO heritage list since 2021.', "« Rumba » = la rumba congolaise, musique de guitare au patrimoine de l'UNESCO depuis 2021."),
    ('Likembe', 'Thumb piano', 'Piano à pouces', '"Likembe" = a small box with metal keys played with the thumbs.', "« Likembe » = une petite boîte à lames de métal jouée avec les pouces."),
    ('Gitare', 'Guitar', 'Guitare', None, None),
    ('Beta mbonda', 'Play the drum', 'Joue du tambour', None, None),
    ('Yemba', 'Sing', 'Chante', None, None),
    ('Beta maboko', 'Clap your hands', 'Tape des mains', None, None),
], [
    (1, m(None, 'Which Congolese guitar music is on the UNESCO heritage list?', "Quelle musique congolaise de guitare est au patrimoine de l'UNESCO ?", 'Rumba',
          ['Rumba', 'Likembe', 'Mbonda', 'Masapo'])),
    (4, act(None, 'Bina! Bina elongo na biso!', 'dance', 'obinna', ['sit', 'left', 'right'], '"Bina elongo na biso" = dance with us.', "« Bina elongo na biso » = danse avec nous.")),
    (8, m(None, 'A small box with metal keys you play with your thumbs is ...?', 'Une petite boîte à lames de métal jouée avec les pouces est ... ?', 'Likembe', ['Likembe', 'Gitare', 'Mbonda', 'Bendele'])),
    (12, act(None, 'Kende na loboko ya mobali, Fiston azali kobeta mbonda!', 'right', 'obinna', ['sit', 'left', 'dance'], 'Go right, Fiston is drumming.', "Va à droite, Fiston joue du tambour.")),
    (16, act(None, 'Toyemba! Fanda.', 'sit', 'elder', ['stand', 'come', 'water'], '"Toyemba" = let us sing: sit down for the song.', "« Toyemba » = chantons : assieds-toi pour le chant.")),
    (19, ty(None, 'Say "play the drum".', 'Dis « joue du tambour ».', 'Beta mbonda')),
])

A = 'ln-k7a3-'
A3 = topic(A, [
    ('Feti malamu', 'Happy festival', 'Bonne fête', None, None),
    ('Na yo pe', 'To you too', 'À toi aussi', '"Pe" = too, also: "Feti malamu na yo pe" = happy festival to you too.', "« Pe » = aussi : « Feti malamu na yo pe » = bonne fête à toi aussi."),
    ('Bravo', 'Well done, bravo', 'Bravo', None, None),
    ('Tobeta maboko', "Let's clap", 'Applaudissons', None, None),
    ('Esengo', 'Joy', 'Joie', None, None),
    ('Lipamboli', 'Blessing', 'Bénédiction', None, None),
], [
    (1, m(None, 'Koko greets you on the festival day: "Feti malamu!" What do you answer?', 'Koko te salue le jour de fête : « Feti malamu ! » Que réponds-tu ?', 'Feti malamu na yo pe',
          ['Feti malamu na yo pe', 'Mbotama malamu', 'Lala malamu', 'Mobembo malamu'], talk=talk('elder', 'Feti malamu!', True, 'Feti malamu na yo pe!'))),
    (5, act(None, 'Bravo! Yaka awa!', 'come', 'obinna', ['sit', 'left', 'right'], 'Fiston drummed well: come and congratulate him.', "Fiston a bien joué : viens le féliciter.")),
    (9, m(None, "Fiston's drumming was great. What does everyone do?", 'Fiston a très bien joué. Que fait tout le monde ?', 'Tobeta maboko!', ['Tobeta maboko!', 'Nakokita awa!', 'Zela ngai!', 'Natondi!'])),
    (13, m(None, 'Koko: "Nzambe apambola yo!" What does he give you?', 'Koko : « Nzambe apambola yo ! » Que te donne-t-il ?', 'A blessing', ['A blessing', 'Money', 'A drum', 'Food'],
           ['Une bénédiction', "De l'argent", 'Un tambour', 'De la nourriture'])),
    (17, ty(None, 'Wish everyone a happy festival.', 'Souhaite une bonne fête à tous.', 'Feti malamu')),
])

A = 'ln-k7a4-'
A4 = topic(A, [
    ('Nsoso na mwambe', 'Chicken in palm-nut sauce', 'Poulet à la moambe', '"Nsoso na mwambe" = chicken moambe, the national feast dish.', "« Nsoso na mwambe » = le poulet moambe, le plat national de fête."),
    ('Nsoso', 'Chicken', 'Poulet', None, None),
    ('Mosuni', 'Meat', 'Viande', None, None),
    ('Mbisi', 'Fish', 'Poisson', None, None),
    ('Masanga', 'Drinks', 'Boissons', None, None),
    ('Biso nyonso', 'All of us', 'Nous tous', None, None),
], [
    (1, m(None, 'The festival dish: chicken cooked in palm-nut sauce. What is it?', 'Le plat de fête : du poulet cuit dans la sauce de noix de palme. Qu\'est-ce ?', 'Nsoso na mwambe',
          ['Nsoso na mwambe', 'Mampa na ti', 'Madesu', 'Kwanga'])),
    (5, kput(None, 'Tia nkoni na moto, tozali kolamba mosuni.', 'wood', 'fire', 'woman', [('wood', 'pot'), ('salt', 'fire'), ('plate', 'table')], 'Wood on the fire for the meat.', "Du bois dans le feu pour la viande.")),
    (9, plates(None, 'Biso nyonso tozali koya! Memela sani mwambe.', 8, 'woman', 'Everyone is coming: eight plates ("mwambe" = eight, and the sauce!).', "Tout le monde vient : huit assiettes (« mwambe » = huit, et la sauce !).")),
    (13, cook(None, 'Nsoso na mwambe ebeli. Memela yango.', 'food', 'woman', ['plate', 'wood', 'pepper'], 'Bring the chicken moambe.', "Apporte le poulet moambe.")),
    (17, cook(None, 'Yaka kolia! Biso nyonso!', 'eat', 'woman', ['sit', 'stand', 'water'], 'The feast: all of us, come and eat!', "Le festin : nous tous, venez manger !")),
])

A5 = revision('ln-k7a5-', [A1, A2, A3, A4])

A6 = day('ln-k7a6-', [
    (1, m(None, 'Lipanda morning. Esengo greets you. What does she say?', 'Le matin de Lipanda. Esengo te salue. Que dit-elle ?', 'Feti malamu!', ['Feti malamu!', 'Lala malamu!', 'Nakokita awa!', 'Kitisa!'],
          talk=talk('woman', 'Feti malamu!', True, 'Feti malamu na yo pe!'))),
    (4, cloth(None, 'Pesa ngai liputa, lelo ezali feti!', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], 'Liputa for the festival.', "Le pagne pour la fête.")),
    (7, act(None, 'Telema! Bendele ezali komata!', 'stand', 'elder', ['sit', 'come', 'dance'], 'Stand, the flag is going up.', "Lève-toi, le drapeau monte.", seated=True)),
    (10, act(None, 'Bina rumba!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Dance with Fiston.', "Danse avec Fiston.")),
    (13, plates(None, 'Memela sani motoba.', 6, 'woman', 'Six plates for the feast.', "Six assiettes pour le festin.")),
    (16, m(None, 'Fiston stops drumming. What do you shout?', 'Fiston arrête de jouer. Que cries-tu ?', 'Bravo!', ['Bravo!', 'Natondi!', 'Zela ngai!', 'Nayebi te!'])),
], [A1, A2, A3, A4])

A7 = boss('ln-k7a7-',
          m(None, 'The final test. Koko greets you: "Feti malamu!" The right answer?', "L'épreuve finale. Koko te salue : « Feti malamu ! » La bonne réponse ?", 'Feti malamu na yo pe',
            ['Feti malamu na yo pe', 'Mbotama malamu', 'Likambo te', 'Bravo'], talk=talk('elder', 'Feti malamu, mwana na ngai!', True)),
          m(None, 'Koko stands: "Sikoyo ozali nkolo ya Lingala!" What are you now?', 'Koko se lève : « Sikoyo ozali nkolo ya Lingala ! » Que es-tu maintenant ?', 'A master of Lingala',
            ['A master of Lingala', 'A visitor', 'A trader', 'A drummer'], ['Un maître du lingala', 'Un visiteur', 'Un commerçant', 'Un tambourineur'],
            ex='"Nkolo ya Lingala" = master of Lingala: the highest title!', exf="« Nkolo ya Lingala » = maître du lingala : le plus haut titre !",
            talk=talk('elder', 'Sikoyo ozali nkolo ya Lingala!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('ln-k7a-1', 'Lipanda: the festival', 'Lipanda : la fête', A1),
      ('ln-k7a-2', 'Rumba, likembe, mbonda: music and dance', 'Rumba, likembe, mbonda : musique et danse', A2),
      ('ln-k7a-3', 'Feti malamu! Festival wishes', 'Feti malamu ! Les vœux de fête', A3),
      ('ln-k7a-4', 'Nsoso na mwambe: the feast', 'Nsoso na mwambe : le festin', A4),
      ('ln-k7a-5', 'Revision: the festival chest', 'Révision : le coffre de la fête', A5),
      ('ln-k7a-6', 'Lipanda day', 'Le jour de Lipanda', A6),
      ('ln-k7a-7', 'The final test', "L'épreuve finale", A7)]

# ══ Section 2: Congolese names (Igbo: Chi names, family, blessing, market-day names, naming day) ══
A = 'ln-k7b1-'
B1 = topic(A, [
    ('Elikya', 'Hope (a name)', 'Espoir (un prénom)', None, None),
    ('Bolingo', 'Love (a name)', 'Amour (un prénom)', None, None),
    ('Nkembo', 'Glory (a name)', 'Gloire (un prénom)', None, None),
    ('Esengo', 'Joy (a name)', 'Joie (un prénom)', None, None),
    ('Likabo', 'Gift (a name)', 'Cadeau (un prénom)', None, None),
    ('Kombo', 'Name', 'Nom', None, None),
], [
    (1, m(None, 'Many Congolese names are words with a meaning. What does the name Elikya mean?', 'Beaucoup de prénoms congolais sont des mots. Que veut dire le prénom Elikya ?', 'Hope',
          ['Hope', 'Joy', 'Love', 'Glory'], ['Espoir', 'Joie', 'Amour', 'Gloire'])),
    (4, m(None, 'Our Esengo has a name that means ...?', 'Le prénom de notre Esengo veut dire ... ?', 'Joy', ['Joy', 'Hope', 'Gift', 'Night'], ['Joie', 'Espoir', 'Cadeau', 'Nuit'])),
    (8, m(None, 'A baby came after a long wait. Which name fits best?', 'Un bébé est arrivé après une longue attente. Quel prénom convient le mieux ?', 'Elikya',
          ['Elikya', 'Bolingo', 'Nkembo', 'Mbisi'], ex='"Elikya" = hope: the parents never stopped hoping.', exf="« Elikya » = espoir : les parents n'ont jamais cessé d'espérer.")),
    (12, m(None, 'The name Bolingo means ...?', 'Le prénom Bolingo veut dire ... ?', 'Love', ['Love', 'Glory', 'Hope', 'Strength'], ['Amour', 'Gloire', 'Espoir', 'Force'])),
    (16, m(None, 'A child is a gift from God. Which name fits?', "Un enfant est un cadeau de Dieu. Quel prénom convient ?", 'Likabo', ['Likabo', 'Kombo', 'Moto', 'Ntaba'])),
    (19, ty(None, 'Type the name that means "glory".', 'Écris le prénom qui veut dire « gloire ».', 'Nkembo')),
])

A = 'ln-k7b2-'
B2 = topic(A, [
    ('Mapasa', 'Twins', 'Jumeaux', '"Mapasa" = twins: in Kinshasa they are often named Nsimba and Nzuzi.', "« Mapasa » = jumeaux : à Kinshasa on les appelle souvent Nsimba et Nzuzi."),
    ('Nsimba', 'First-born twin', 'Premier jumeau', None, None),
    ('Nzuzi', 'Second-born twin', 'Second jumeau', None, None),
    ('Yaya', 'Older sibling', 'Aîné(e)', None, None),
    ('Leki', 'Younger sibling', 'Cadet(te)', None, None),
    ('Kombo na yo nani?', 'What is your name?', "Comment tu t'appelles ?", None, None),
], [
    (1, m(None, 'Twins are born. What are twins called?', 'Des jumeaux naissent. Comment dit-on jumeaux ?', 'Mapasa', ['Mapasa', 'Bandeko', 'Bankoko', 'Bapaya'])),
    (5, m(None, 'The first twin out is Nsimba. The second?', 'Le premier jumeau né est Nsimba. Le second ?', 'Nzuzi', ['Nzuzi', 'Nsimba', 'Yaya', 'Leki'])),
    (9, m(None, 'Esengo is 14, Kiese 12. Kiese is her ...?', 'Esengo a 14 ans, Kiese 12. Kiese est son ... ?', 'Leki', ['Leki', 'Yaya', 'Koko', 'Tata'])),
    (13, m(None, 'Esengo: "Kombo na yo nani?" What does she ask?', 'Esengo : « Kombo na yo nani ? » Que demande-t-elle ?', 'What is your name?',
           ['What is your name?', 'How old are you?', 'Where do you live?', 'When were you born?'], ["Comment tu t'appelles ?", 'Quel âge as-tu ?', 'Où habites-tu ?', 'Quand es-tu né ?'])),
    (17, m(None, 'Nsimba and Nzuzi are twins. Who came out first?', 'Nsimba et Nzuzi sont jumeaux. Qui est né en premier ?', 'Nsimba',
           ['Nsimba', 'Nzuzi', 'Both', 'Neither'], ['Nsimba', 'Nzuzi', 'Les deux', 'Aucun'])),
])

A = 'ln-k7b3-'
B3 = topic(A, [
    ('Batisimo', 'Baptism, naming day', 'Baptême', '"Batisimo" = baptism: for many families the day the baby\'s name is given in church.', "« Batisimo » = le baptême : pour beaucoup de familles le jour où le bébé reçoit son nom à l'église."),
    ('Bebe', 'Baby', 'Bébé', None, None),
    ('Kopesa kombo', 'To give a name', 'Donner un nom', None, None),
    ('Makabo', 'Gifts', 'Cadeaux', None, None),
    ('Libota', 'Family', 'Famille', None, None),
    ('Lipamboli', 'Blessing', 'Bénédiction', None, None),
], [
    (1, m(None, 'The family gathers in church to give the baby its name. What is this day?', "La famille se réunit à l'église pour donner son nom au bébé. Quel est ce jour ?", 'Batisimo',
          ['Batisimo', 'Lipanda', 'Mbotama', 'Zando'])),
    (5, m(None, 'Koko holds the baby: "Nzambe apambola bebe oyo." What does he give?', 'Koko tient le bébé : « Nzambe apambola bebe oyo. » Que donne-t-il ?', 'A blessing',
          ['A blessing', 'A name tag', 'Money', 'A drum'], ['Une bénédiction', 'Une étiquette', "De l'argent", 'Un tambour'])),
    (9, act(None, 'Memela makabo mpo na mama ya bebe.', 'basket', 'woman', ['sit', 'water', 'come'], "Carry the basket of gifts for the baby's mother.", "Porte le panier de cadeaux pour la mère du bébé.")),
    (13, m(None, 'What is "libota"?', "Qu'est-ce que « libota » ?", 'Family', ['Family', 'Water', 'Name', 'Baby'], ['Famille', 'Eau', 'Nom', 'Bébé'])),
    (17, act(None, 'Kota, fanda.', 'sit', 'elder', ['stand', 'come', 'water'], 'Come in and sit.', "Entre et assieds-toi.")),
])

A = 'ln-k7b4-'
B4 = topic(A, [
    ('Kombo na ngai', 'My name is', "Je m'appelle", None, None),
    ('Nabotamaki', 'I was born', 'Je suis né', None, None),
    ('Nabotamaki na mokolo ya mitano', 'I was born on Friday', 'Je suis né un vendredi', None, None),
    ('Bandeko', 'Relatives, siblings', 'Parents, frères et sœurs', None, None),
    ('Tata', 'Father', 'Père', None, None),
    ('Mama', 'Mother', 'Mère', None, None),
], [
    (1, m(None, 'Fiston introduces himself. What does he say first?', "Fiston se présente. Que dit-il d'abord ?", 'Kombo na ngai Fiston', ['Kombo na ngai Fiston', 'Kombo na yo Fiston', 'Fiston nani', 'Mbote Fiston'])),
    (5, m(None, 'Fiston: "Nabotamaki na mokolo ya mitano." When was he born?', 'Fiston : « Nabotamaki na mokolo ya mitano. » Quand est-il né ?', 'Friday', ['Friday', 'Monday', 'Sunday', 'Saturday'],
          ['Vendredi', 'Lundi', 'Dimanche', 'Samedi'])),
    (9, m(None, 'Cousins, aunts and uncles are all your ...?', 'Les cousins, tantes et oncles sont tous tes ... ?', 'Bandeko', ['Bandeko', 'Bapaya', 'Bankoko', 'Mapasa'])),
    (13, m(None, 'Which word is "father"?', 'Quel mot veut dire « père » ?', 'Tata', ['Tata', 'Mama', 'Koko', 'Leki'])),
    (17, ty(None, 'Say you were born on Saturday.', 'Dis que tu es né un samedi.', 'Nabotamaki na mposo')),
])

B5 = revision('ln-k7b5-', [B1, B2, B3, B4])

B6 = day('ln-k7b6-', [
    (1, m(None, "Esengo's aunt had twins. The first one out is called ...?", "La tante d'Esengo a eu des jumeaux. Le premier né s'appelle ... ?", 'Nsimba',
          ['Nsimba', 'Nzuzi', 'Elikya', 'Kiese'])),
    (4, act(None, 'Memela makabo.', 'basket', 'woman', ['sit', 'water', 'come'], 'Bring the basket of gifts.', "Apporte le panier de cadeaux.")),
    (7, act(None, 'Oyei malamu! Fanda.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit for the baptism party.', "Assieds-toi pour la fête du baptême.")),
    (10, m(None, 'Koko gives the babies ...?', 'Koko donne aux bébés ... ?', 'Lipamboli', ['Lipamboli', 'Mbongo', 'Mbonda', 'Mapasa'])),
    (13, plates(None, 'Memela sani mitano.', 5, 'woman', 'Five plates for the guests.', "Cinq assiettes pour les invités.")),
    (16, m(None, 'A guest asks your name. What do you say?', 'Un invité demande ton nom. Que dis-tu ?', 'Kombo na ngai ...', ['Kombo na ngai ...', 'Kombo na yo nani?', 'Nabotamaki', 'Feti malamu'])),
], [B1, B2, B3, B4])

B7 = boss('ln-k7b7-',
          m(None, 'The names test. A girl is named for the joy she brings. Her name?', "L'épreuve des noms. Une fille porte le nom de la joie qu'elle apporte. Son prénom ?", 'Esengo',
            ['Esengo', 'Elikya', 'Nkembo', 'Nzuzi'], talk=talk('elder', 'Kombo na ye nani?', False)),
          m(None, 'Koko: "Oyebi bankombo na biso!" What does he say?', 'Koko : « Oyebi bankombo na biso ! » Que dit-il ?', 'You know our names!',
            ['You know our names!', 'You forgot your name!', 'You are a twin!', 'Go home!'], ['Tu connais nos prénoms !', 'Tu as oublié ton nom !', 'Tu es un jumeau !', 'Rentre !'],
            talk=talk('elder', 'Oyebi bankombo na biso!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('ln-k7b-1', 'Elikya, Bolingo: names with meanings', 'Elikya, Bolingo : des prénoms qui ont un sens', B1),
      ('ln-k7b-2', 'Mapasa: twins and siblings', 'Mapasa : jumeaux et frères et sœurs', B2),
      ('ln-k7b-3', 'Batisimo: the naming day', 'Batisimo : le jour du nom', B3),
      ('ln-k7b-4', 'Kombo na ngai: telling your name', 'Kombo na ngai : dire son nom', B4),
      ('ln-k7b-5', 'Revision: the names chest', 'Révision : le coffre des noms', B5),
      ('ln-k7b-6', 'A baptism party', 'Une fête de baptême', B6),
      ('ln-k7b-7', 'The names test', "L'épreuve des noms", B7)]

# ══ Section 3: masapo, folk tales (Igbo: akụkọ ifo, Mbe and the feast in the sky, the moral, tell your own) ══
A = 'ln-k7c1-'
C1 = topic(A, [
    ('Lisapo', 'A tale, story', 'Un conte', '"Lisapo" = a tale, "masapo" = tales.', "« Lisapo » = un conte, « masapo » = des contes."),
    ('Masapo', 'Tales, folk tales', 'Contes', None, None),
    ('Kala kala', 'Long, long ago', 'Il y a très longtemps', '"Kala kala..." = long, long ago: how a tale begins.', "« Kala kala... » = il y a très longtemps : le début d'un conte."),
    ('Mokolo moko', 'One day', 'Un jour', None, None),
    ('Koba', 'Tortoise', 'Tortue', None, None),
    ('Yoka', 'Listen', 'Écoute', None, None),
], [
    (1, m(None, 'At night Koko tells a tale. Who is the clever hero of many Congolese tales?', 'Le soir Koko raconte un conte. Qui est le héros rusé de beaucoup de contes congolais ?', 'Koba the tortoise',
          ['Koba the tortoise', 'Kiese', 'The chief', 'Mama Nsimba'], ['Koba la tortue', 'Kiese', 'Le chef', 'Mama Nsimba'], talk=talk('elder', 'Boyoka lisapo!', False))),
    (4, act(None, 'Boyoka! Fanda.', 'sit', 'elder', ['stand', 'come', 'water'], 'Listen: sit down.', "Écoutez : asseyez-vous.")),
    (8, m(None, 'Koko starts: "Kala kala..." What does it say?', 'Koko commence : « Kala kala... » Que dit-il ?', 'Long, long ago',
          ['Long, long ago', 'This is true', 'Go to sleep', 'Happy festival'], ['Il y a très longtemps', "C'est vrai", 'Allez dormir', 'Bonne fête'])),
    (12, m(None, '"Mokolo moko" comes next in many tales. What does it mean?', '« Mokolo moko » vient ensuite dans beaucoup de contes. Que veut-il dire ?', 'One day',
           ['One day', 'The end', 'Tomorrow', 'Listen'], ['Un jour', 'Fin', 'Demain', 'Écoute'])),
    (16, m(None, 'What are "masapo"?', 'Que sont les « masapo » ?', 'Folk tales', ['Folk tales', 'Sayings', 'Songs', 'Drums'], ['Les contes', 'Les proverbes', 'Les chants', 'Les tambours'])),
])

A = 'ln-k7c2-'
C2 = topic(A, [
    ('Mboloko', 'Small antelope', 'Petite antilope', None, None),
    ('Kopota mbangu', 'To run a race', 'Faire la course', '"Kopota mbangu" = to run fast, to race.', "« Kopota mbangu » = courir vite, faire la course."),
    ('Mbangu', 'Fast, speed', 'Vite, vitesse', None, None),
    ('Lolendo', 'Pride, boasting', 'Orgueil, vantardise', None, None),
    ('Alongi', 'He won', 'Il a gagné', None, None),
    ('Nsuka', 'The end, finish line', 'La fin, l\'arrivée', None, None),
], [
    (1, m(None, 'Mboloko the antelope boasts: nobody is faster. Koba says "Topota mbangu!" What does Koba want?', "Mboloko l'antilope se vante : personne n'est plus rapide. Koba dit « Topota mbangu ! » Que veut Koba ?", 'A race',
          ['A race', 'A meal', 'A song', 'A nap'], ['Une course', 'Un repas', 'Une chanson', 'Une sieste'],
          talk=talk('elder', 'Mboloko azali na lolendo mingi!', False))),
    (5, m(None, 'Koba is slow. The night before, he puts his relatives along the road. Why?', 'Koba est lent. La veille, il place ses parents le long de la route. Pourquoi ?', 'So a tortoise always answers ahead',
          ['So a tortoise always answers ahead', 'To sell food', 'To sleep there', 'To dance'], ['Pour qu\'une tortue réponde toujours devant', 'Pour vendre à manger', 'Pour y dormir', 'Pour danser'],
          ex='Every tortoise looks the same: each time Mboloko calls "Koba!", one answers "Ngai oyo!" (here I am!) further on.',
          exf="Toutes les tortues se ressemblent : chaque fois que Mboloko crie « Koba ! », une répond « Ngai oyo ! » (me voici !) plus loin.")),
    (9, road(None, 'Mboloko apoti mbangu, kende sembo!', 'straight', 'Mboloko runs: straight down the road!', "Mboloko court : tout droit sur la route !")),
    (13, m(None, 'At the finish line Koba is already there. Who won?', "À l'arrivée Koba est déjà là. Qui a gagné ?", 'Koba alongi', ['Koba alongi', 'Mboloko alongi', 'Moto moko te', 'Bango mibale'],
           ex='"Alongi" = he won.', exf="« Alongi » = il a gagné.")),
    (17, m(None, 'Mboloko boasted. What is boasting called?', "Mboloko s'est vanté. Comment dit-on vantardise ?", 'Lolendo', ['Lolendo', 'Mbangu', 'Nsuka', 'Mayele'])),
])

A = 'ln-k7c3-'
C3 = topic(A, [
    ('Liteya', 'Lesson, moral', 'Leçon, morale', None, None),
    ('Mayele', 'Cleverness', 'Intelligence, ruse', None, None),
    ('Kosalisana', 'To help one another', "S'entraider", None, None),
    ('Moto ya mayele', 'A clever person', 'Une personne intelligente', None, None),
    ('Elongo', 'Together', 'Ensemble', None, None),
    ('Bolingo', 'Love', 'Amour', None, None),
], [
    (1, m(None, 'What is the moral (liteya) of the race?', 'Quelle est la morale (liteya) de la course ?', 'Do not boast: cleverness and teamwork win',
          ['Do not boast: cleverness and teamwork win', 'Tortoises are fast', 'Never run', 'Antelopes are bad'],
          ["Ne te vante pas : la ruse et l'entraide gagnent", 'Les tortues sont rapides', 'Ne cours jamais', 'Les antilopes sont méchantes'])),
    (5, m(None, "Koba's whole family helped. What is helping one another?", "Toute la famille de Koba a aidé. Comment dit-on s'entraider ?", 'Kosalisana', ['Kosalisana', 'Lolendo', 'Mbangu', 'Nsuka'])),
    (9, m(None, 'Even a slow tortoise can be a ...?', 'Même une tortue lente peut être une ... ?', 'Moto ya mayele', ['Moto ya mayele', 'Mokonzi', 'Monganga', 'Moteki'])),
    (13, act(None, 'Tosalisana! Memela kitunga.', 'basket', 'woman', ['sit', 'water', 'come'], '"Tosalisana" = let us help each other: carry the basket.', "« Tosalisana » = entraidons-nous : porte le panier.")),
    (17, ty(None, 'Type the Lingala word for "together".', 'Écris le mot lingala pour « ensemble ».', 'Elongo')),
])

A = 'ln-k7c4-'
C4 = topic(A, [
    ('Lisapo esili', 'The tale is finished', 'Le conte est fini', None, None),
    ('Ezali kitoko', 'It is beautiful', "C'est beau", None, None),
    ('Lobela biso', 'Tell us', 'Raconte-nous', None, None),
    ('Oyo ya yo', 'Yours', 'Le tien', None, None),
    ('Na nsima', 'After, afterwards', 'Après', None, None),
    ('Lisusu', 'Again', 'Encore', None, None),
], [
    (1, m(None, 'Koko ends: "Lisapo esili." What does he say?', 'Koko finit : « Lisapo esili. » Que dit-il ?', 'The tale is finished',
          ['The tale is finished', 'Go to sleep now', 'Pay for the tale', 'Forget the tale'], ['Le conte est fini', 'Dormez maintenant', 'Payez le conte', 'Oubliez le conte'],
          talk=talk('elder', 'Lisapo esili!', True))),
    (5, m(None, 'The children loved it: "Lisusu! Lisusu!" What do they want?', 'Les enfants ont adoré : « Lisusu ! Lisusu ! » Que veulent-ils ?', 'Again!', ['Again!', 'Food!', 'Sleep!', 'Quiet!'],
          ['Encore !', 'À manger !', 'Dormir !', 'Silence !'])),
    (9, m(None, 'Koko: "Sikoyo, lobela biso oyo ya yo!" What should you do?', 'Koko : « Sikoyo, lobela biso oyo ya yo ! » Que dois-tu faire ?', 'Tell your own tale', ['Tell your own tale', 'Go home', 'Eat', 'Dance'],
          ['Raconter ton conte', 'Rentrer', 'Manger', 'Danser'])),
    (13, m(None, 'How do you start your own tale?', 'Comment commences-tu ton conte ?', 'Kala kala...', ['Kala kala...', 'Lisapo esili', 'Feti malamu', 'Lala malamu'])),
    (17, act(None, 'Lisapo na yo ezali kitoko! Bina!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Your tale was great: dance!', "Ton conte était super : danse !")),
])

C5 = revision('ln-k7c5-', [C1, C2, C3, C4])

C6 = day('ln-k7c6-', [
    (1, m(None, 'After the festival, everyone sits by the fire. Koko: "Boyoka!" What comes?', 'Après la fête, tout le monde est près du feu. Koko : « Boyoka ! » Que vient-il ?', 'A tale',
          ['A tale', 'A meal', 'A drum', 'A test'], ['Un conte', 'Un repas', 'Un tambour', 'Une épreuve'])),
    (4, act(None, 'Boyoka! Fanda.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit for the tale.', "Assieds-toi pour le conte.")),
    (7, m(None, 'Koko opens the tale. What does he say?', 'Koko ouvre le conte. Que dit-il ?', 'Kala kala...', ['Kala kala...', 'Lisapo esili', 'Bravo', 'Nakokita awa'])),
    (10, m(None, 'In the tale, who helps Koba win?', 'Dans le conte, qui aide Koba à gagner ?', 'His relatives', ['His relatives', 'Mboloko', 'The chief', 'The goat'],
           ['Sa famille', 'Mboloko', 'Le chef', 'La chèvre'])),
    (13, act(None, 'Tosalisana! Memela kitunga.', 'basket', 'woman', ['sit', 'water', 'come'], 'Help one another.', "Entraidez-vous.")),
    (16, m(None, 'Koko closes the tale. What does he say?', 'Koko termine le conte. Que dit-il ?', 'Lisapo esili', ['Lisapo esili', 'Kala kala', 'Mokolo moko', 'Boyoka'])),
], [C1, C2, C3, C4])

C7 = boss('ln-k7c7-',
          m(None, 'The tale test. How did slow Koba beat fast Mboloko?', "L'épreuve des contes. Comment la lente Koba a-t-elle battu le rapide Mboloko ?", 'His family stood along the road',
            ['His family stood along the road', 'He ran faster', 'Mboloko fell asleep', 'The chief helped'], ['Sa famille était le long de la route', 'Il a couru plus vite', "Mboloko s'est endormi", 'Le chef a aidé'],
            talk=talk('elder', 'Koba alongi ndenge nini?', False)),
          m(None, 'Koko: "Oyebi kolobela masapo malamu!" What are you?', 'Koko : « Oyebi kolobela masapo malamu ! » Que es-tu ?', 'A good storyteller',
            ['A good storyteller', 'A tortoise', 'A drummer', 'A cook'], ['Un bon conteur', 'Une tortue', 'Un tambourineur', 'Un cuisinier'],
            talk=talk('elder', 'Oyebi kolobela masapo malamu!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('ln-k7c-1', 'Kala kala: opening a tale', 'Kala kala : ouvrir un conte', C1),
      ('ln-k7c-2', 'Koba and Mboloko: the race', 'Koba et Mboloko : la course', C2),
      ('ln-k7c-3', 'Liteya: the moral', 'Liteya : la morale', C3),
      ('ln-k7c-4', 'Lisapo esili: closing and telling your own', 'Lisapo esili : finir et raconter le tien', C4),
      ('ln-k7c-5', 'Revision: the tales chest', 'Révision : le coffre des contes', C5),
      ('ln-k7c-6', 'Tales by the fire', 'Contes au coin du feu', C6),
      ('ln-k7c-7', 'The tale test', "L'épreuve des contes", C7)]

if __name__ == '__main__':
    lk.write(START, END, 7, {1: S1, 2: S2, 3: S3})
    # the old filler lessons the new course replaces (12/14)
    lk.drop_old(['li-vocab-1-1', 'li-vocab-1-2'])
