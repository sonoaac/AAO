"""Twi stage 7, Akwasidae (the festival day at the palace): 3 sections x 7 lessons (12/14, notes/twi-plan.md).
  1 The festival (Akwasidae every 42 days: the chief in kente under the big umbrella, Kofi's atumpan + fontomfrom,
    adowa dance, festival wishes Afehyia pa -> Afe nkɔ mmɛto yɛn, the feast: ɛtɔ, fufuo + abɛnkwan)
  2 Akan names (day names Kwasi / Akosua ... Kwame / Ama, twins Ata, birth-order names, the naming day: dinto)
  3 Anansesɛm: Ananse stories (the opening "Yɛnse sɛ, nse sɛ...", Kwaku Ananse and the pot of wisdom, Ntikuma,
    the closing "... momfa bi nkɔ, na momfa bi mmrɛ me"; final title Twi Kasa Nimdefoɔ)
Run AFTER twi_stage6.py:  python art/lessons/twi_stage7.py      Every line needs native review."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


tk, t3, t4, t6 = load('tk', 'twi_kit.py'), load('t3', 'twi_stage3.py'), load('t4', 'twi_stage4.py'), load('t6', 'twi_stage6.py')
m, ty, talk, road, act, room, WHO = tk.m, tk.ty, tk.talk, tk.road, tk.act, tk.room, tk.WHO
topic, day, revision, boss = tk.topic, tk.day, tk.revision, tk.boss
cook, cloth, plates, kput = t3.cook, t4.cloth, t6.plates, t6.kput
START, END = '  // >>> stage-7 (art/lessons/twi_stage7.py)', '  // <<< stage-7'

# ══ Section 1: the festival ═══════════════════════════════════════════════════════════════════════════════════
A = 'tw-k7a1-'
A1 = topic(A, [
    ('Afahyɛ', 'Festival', 'Fête, festival', None, None),
    ('Akwasidae', 'Akwasidae festival', 'Fête Akwasidae', '"Akwasidae" = the big Sunday festival every 42 days (six Akan weeks), when the Asantehene sits in state.',
     "« Akwasidae » = la grande fête du dimanche tous les 42 jours, quand l'Asantehene siège en majesté."),
    ('Asantehene', 'King of Asante', "Roi des Ashanti", None, None),
    ('Kyiniɛ', 'Big umbrella', 'Grand parasol', '"Kyiniɛ" = the huge state umbrella that shades the chief.', "« Kyiniɛ » = le grand parasol d'État qui ombrage le chef."),
    ('Ahenkɔfoɔ', 'The chiefs', 'Les chefs', None, None),
    ('Dwabɔ', 'Gathering, durbar', 'Rassemblement', None, None),
], [
    (1, m(None, 'Every 42 days the palace holds a big Sunday festival. What is it called?', 'Tous les 42 jours le palais tient une grande fête du dimanche. Comment s\'appelle-t-elle ?', 'Akwasidae',
          ['Akwasidae', 'Awoda', 'Kejetia', 'Ahomegyeɛ'], talk=talk('elder', 'Ɛnnɛ yɛ Akwasidae!', True, 'Ɛyɛ!'))),
    (4, act(None, 'Akwaaba! Tena ase ka yɛn ho.', 'sit', 'elder', ['stand', 'come', 'water'], 'Nana welcomes you to the festival: sit with us.', "Nana t'accueille à la fête : assieds-toi avec nous.")),
    (8, m(None, 'The chief sits under a huge umbrella. What is it?', 'Le chef est assis sous un grand parasol. Qu\'est-ce ?', 'Kyiniɛ', ['Kyiniɛ', 'Kente', 'Kuku', 'Kanea'])),
    (12, m(None, 'Who is the king of all Asante?', 'Qui est le roi de tous les Ashanti ?', 'Asantehene', ['Asantehene', 'Okyerɛkyerɛfoɔ', 'Ɔdwadini', 'Dɔkota'])),
    (16, act(None, 'Sɔre! Ahenkɔfoɔ reba!', 'stand', 'elder', ['sit', 'come', 'dance'], '"Ahenkɔfoɔ reba" = the chiefs are coming: stand up.', "« Ahenkɔfoɔ reba » = les chefs arrivent : lève-toi.", seated=True)),
    (19, m(None, 'Everyone wears their best cloth. Which one?', 'Tout le monde porte son plus beau tissu. Lequel ?', 'Kente', ['Kente', 'Paanoo', 'Samina', 'Kuruwa'])),
])

A = 'tw-k7a2-'
A2 = topic(A, [
    ('Fontomfrom', 'Big royal drums', 'Grands tambours royaux', None, None),
    ('Atumpan', 'Talking drums', 'Tambours parlants', None, None),
    ('Bɔ twene', 'Play the drum', 'Jouer du tambour', None, None),
    ('To dwom', 'Sing', 'Chanter', None, None),
    ('Adowa', 'Adowa dance', 'Danse adowa', None, None),
    ('Hwehwɛ', 'Clap, shake', 'Agiter', None, None),
], [
    (1, m(None, 'Kofi plays the atumpan to greet the chief. What do the drums do?', "Kofi joue de l'atumpan pour saluer le chef. Que font les tambours ?", 'They speak the greeting',
          ['They speak the greeting', 'They call the rain', 'They sell cloth', 'They cook'], ['Ils disent la salutation', 'Ils appellent la pluie', 'Ils vendent du tissu', 'Ils cuisinent'])),
    (4, act(None, 'Sa adowa! Sa ka yɛn ho!', 'dance', 'obinna', ['sit', 'left', 'right'], '"Sa ka yɛn ho" = dance with us.', "« Sa ka yɛn ho » = danse avec nous.")),
    (8, m(None, 'The huge drums that boom for the king are ...?', 'Les énormes tambours qui grondent pour le roi sont ... ?', 'Fontomfrom', ['Fontomfrom', 'Kente', 'Kyiniɛ', 'Trotro'])),
    (12, act(None, 'Kɔ nifa, Kofi rebɔ twene!', 'right', 'obinna', ['sit', 'left', 'dance'], 'Go right, Kofi is drumming.', "Va à droite, Kofi joue du tambour.")),
    (16, act(None, 'Yɛnto dwom! Tena ase.', 'sit', 'elder', ['stand', 'come', 'water'], '"Yɛnto dwom" = let us sing: sit down for the song.', "« Yɛnto dwom » = chantons : assieds-toi pour le chant.")),
    (19, ty(None, 'Say "play the drum".', 'Dis « joue du tambour ».', 'Bɔ twene')),
])

A = 'tw-k7a3-'
A3 = topic(A, [
    ('Afehyia pa', 'Happy festival, happy new year', 'Bonne fête, bonne année', '"Afehyia pa" = a good meeting of the year: the festival greeting.', "« Afehyia pa » = une bonne rencontre de l'année : le souhait de fête."),
    ('Afe nkɔ mmɛto yɛn', 'May the year come and find us', "Que l'année revienne nous trouver", 'The answer to "Afehyia pa".', "La réponse à « Afehyia pa »."),
    ('Ayekoo', 'Well done', 'Bravo', None, None),
    ('Mo', 'Congratulations', 'Félicitations', '"Mo!" = congratulations, well done.', "« Mo ! » = félicitations."),
    ('Anigyeɛ', 'Joy', 'Joie', None, None),
    ('Nhyira', 'Blessing', 'Bénédiction', None, None),
], [
    (1, m(None, 'Nana greets you on the festival day: "Afehyia pa!" What do you answer?', 'Nana te salue le jour de fête : « Afehyia pa ! » Que réponds-tu ?', 'Afe nkɔ mmɛto yɛn',
          ['Afe nkɔ mmɛto yɛn', 'Awoda pa', 'Da yie', 'Nante yie'], talk=talk('elder', 'Afehyia pa!', True, 'Afe nkɔ mmɛto yɛn!'))),
    (5, act(None, 'Mo! Bra ha!', 'come', 'obinna', ['sit', 'left', 'right'], 'Kofi drummed well: come and congratulate him.', "Kofi a bien joué : viens le féliciter.")),
    (9, m(None, 'Kofi\'s drumming was great. What do you shout?', 'Kofi a très bien joué. Que cries-tu ?', 'Ayekoo!', ['Ayekoo!', 'Mesi ha!', 'Twɛn me!', 'Mamee!'])),
    (13, m(None, 'Nana: "Nyame nhyira wo!" What does he give you?', 'Nana : « Nyame nhyira wo ! » Que te donne-t-il ?', 'A blessing', ['A blessing', 'Money', 'A drum', 'Food'],
           ['Une bénédiction', "De l'argent", 'Un tambour', 'De la nourriture'])),
    (17, ty(None, 'Wish everyone a happy festival.', 'Souhaite une bonne fête à tous.', 'Afehyia pa')),
])

A = 'tw-k7a4-'
A4 = topic(A, [
    ('Ɛtɔ', 'Mashed yam with palm oil', "Igname écrasée à l'huile de palme", '"Ɛtɔ" = mashed yam or plantain with red palm oil and boiled eggs, the festival dish.',
     "« Ɛtɔ » = igname ou plantain écrasés à l'huile de palme rouge avec des œufs durs, le plat de fête."),
    ('Nkesua', 'Eggs', 'Œufs', None, None),
    ('Nam', 'Meat, fish', 'Viande, poisson', None, None),
    ('Aponkyerɛne', 'Grasscutter', 'Agouti', None, None),
    ('Pito', 'Millet drink', 'Boisson de mil', None, None),
    ('Yɛn nyinaa', 'All of us', 'Nous tous', None, None),
], [
    (1, m(None, 'The festival dish: mashed yam with red palm oil and eggs. What is it?', 'Le plat de fête : igname écrasée, huile de palme et œufs. Qu\'est-ce ?', 'Ɛtɔ',
          ['Ɛtɔ', 'Kenkey', 'Kelewele', 'Paanoo'])),
    (5, kput(None, 'Fa nnyina to gya mu, yɛrenoa nam.', 'wood', 'fire', 'woman', [('wood', 'pot'), ('salt', 'fire'), ('plate', 'table')], 'Wood on the fire for the meat.', "Du bois dans le feu pour la viande.")),
    (9, plates(None, 'Yɛn nyinaa reba! Fa prɛte nwɔtwe bra.', 8, 'woman', 'Everyone is coming: eight plates.', "Tout le monde vient : huit assiettes.")),
    (13, cook(None, 'Ɛtɔ no ahyɛ. Fa bra.', 'food', 'woman', ['plate', 'wood', 'pepper'], 'Bring the ɛtɔ.', "Apporte l'ɛtɔ.")),
    (17, cook(None, 'Bra bɛdidi! Yɛn nyinaa!', 'eat', 'woman', ['sit', 'stand', 'water'], 'The feast: all of us, come and eat!', "Le festin : nous tous, venez manger !")),
])

A5 = revision('tw-k7a5-', [A1, A2, A3, A4])

A6 = day('tw-k7a6-', [
    (1, m(None, 'Akwasidae morning. Ama greets you. What does she say?', 'Le matin d\'Akwasidae. Ama te salue. Que dit-elle ?', 'Afehyia pa!', ['Afehyia pa!', 'Da yie!', 'Mesi ha!', 'Te so!'],
          talk=talk('woman', 'Afehyia pa!', True, 'Afe nkɔ mmɛto yɛn!'))),
    (4, cloth(None, 'Ma me kente no, ɛnnɛ yɛ afahyɛ!', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], 'Kente for the festival.', "Le kente pour la fête.")),
    (7, act(None, 'Sɔre! Ahenkɔfoɔ reba!', 'stand', 'elder', ['sit', 'come', 'dance'], 'Stand, the chiefs are coming.', "Lève-toi, les chefs arrivent.", seated=True)),
    (10, act(None, 'Sa adowa!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Dance with Kofi.', "Danse avec Kofi.")),
    (13, plates(None, 'Fa prɛte nsia bra.', 6, 'woman', 'Six plates for the feast.', "Six assiettes pour le festin.")),
    (16, m(None, 'Kofi stops drumming. What do you shout?', 'Kofi arrête de jouer. Que cries-tu ?', 'Ayekoo!', ['Ayekoo!', 'Mamee!', 'Twɛn me!', 'Mennim!'])),
], [A1, A2, A3, A4])

A7 = boss('tw-k7a7-',
          m(None, 'The final test. Nana greets you: "Afehyia pa!" The right answer?', "L'épreuve finale. Nana te salue : « Afehyia pa ! » La bonne réponse ?", 'Afe nkɔ mmɛto yɛn',
            ['Afe nkɔ mmɛto yɛn', 'Afehyia pa', 'Ɛnnyɛ hwee', 'Ayekoo'], talk=talk('elder', 'Afehyia pa, me ba!', True)),
          m(None, 'Nana stands: "Seesei woyɛ Twi kasa nimdefoɔ!" What are you now?', 'Nana se lève : « Seesei woyɛ Twi kasa nimdefoɔ ! » Que es-tu maintenant ?', 'A Twi expert',
            ['A Twi expert', 'A visitor', 'A trader', 'A drummer'], ['Un expert du twi', 'Un visiteur', 'Un commerçant', 'Un tambourineur'],
            ex='"Twi kasa nimdefoɔ" = one who knows the Twi language: the highest title!', exf="« Twi kasa nimdefoɔ » = celui qui connaît le twi : le plus haut titre !",
            talk=talk('elder', 'Seesei woyɛ Twi kasa nimdefoɔ!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('tw-k7a-1', 'Akwasidae: the festival at the palace', 'Akwasidae : la fête au palais', A1),
      ('tw-k7a-2', 'Fontomfrom ne adowa: drums and dance', 'Fontomfrom ne adowa : tambours et danse', A2),
      ('tw-k7a-3', 'Afehyia pa! Festival wishes', 'Afehyia pa ! Les vœux de fête', A3),
      ('tw-k7a-4', 'Ɛtɔ: the feast', "Ɛtɔ : le festin", A4),
      ('tw-k7a-5', 'Revision: the festival chest', 'Révision : le coffre de la fête', A5),
      ('tw-k7a-6', 'Akwasidae day', "Le jour d'Akwasidae", A6),
      ('tw-k7a-7', 'Nsɔhwɛ a ɛtwa toɔ: the final test', "Nsɔhwɛ a ɛtwa toɔ : l'épreuve finale", A7)]

# ══ Section 2: Akan names ═══════════════════════════════════════════════════════════════════════════════════
A = 'tw-k7b1-'
B1 = topic(A, [
    ('Kwadwo', 'Boy born on Monday', 'Garçon né un lundi', None, None),
    ('Adwoa', 'Girl born on Monday', 'Fille née un lundi', None, None),
    ('Kwaku', 'Boy born on Wednesday', 'Garçon né un mercredi', None, None),
    ('Akua', 'Girl born on Wednesday', 'Fille née un mercredi', None, None),
    ('Yaw', 'Boy born on Thursday', 'Garçon né un jeudi', None, None),
    ('Yaa', 'Girl born on Thursday', 'Fille née un jeudi', None, None),
    ('Kwame', 'Boy born on Saturday', 'Garçon né un samedi', None, None),
], [
    (1, m(None, 'Every Akan child gets a "kra din", a soul name. Where does it come from?', 'Chaque enfant akan reçoit un « kra din », un nom d\'âme. D\'où vient-il ?', 'The day of birth',
          ['The day of birth', 'The month', 'The weather', 'The father\'s job'], ['Le jour de naissance', 'Le mois', 'La météo', 'Le métier du père'])),
    (4, m(None, 'Ama is a girl born on Saturday. A boy born on Saturday is ...?', 'Ama est une fille née un samedi. Un garçon né un samedi est ... ?', 'Kwame', ['Kwame', 'Kwaku', 'Yaw', 'Kwadwo'])),
    (8, m(None, 'Kwabena (Tuesday) has a sister born on Tuesday. Her name is ...?', 'Kwabena (mardi) a une sœur née un mardi. Elle s\'appelle ... ?', 'Abena', ['Abena', 'Akua', 'Yaa', 'Adwoa'])),
    (12, m(None, 'Kofi was born on Friday. His sister born on Friday is ...?', 'Kofi est né un vendredi. Sa sœur née un vendredi est ... ?', 'Afua', ['Afua', 'Ama', 'Akosua', 'Akua'])),
    (16, m(None, 'Yaw and Yaa were born on ...?', 'Yaw et Yaa sont nés le ... ?', 'Yawoada', ['Yawoada', 'Fiada', 'Dwoada', 'Kwasiada'])),
    (19, ty(None, 'Type the name of a boy born on Monday.', "Écris le nom d'un garçon né un lundi.", 'Kwadwo')),
])

A = 'tw-k7b2-'
B2 = topic(A, [
    ('Ata', 'Twin', 'Jumeau', '"Ata" = a twin; boy twins Ata Panin / Ata Kakra, girl twins Ataa.', "« Ata » = jumeau ; garçons Ata Panin / Ata Kakra, filles Ataa."),
    ('Panin', 'The elder one', "L'aîné", None, None),
    ('Kakra', 'The younger one, small', 'Le cadet, petit', None, None),
    ('Mensah', 'Third son', 'Troisième fils', None, None),
    ('Nsiah', 'Sixth child', 'Sixième enfant', None, None),
    ('Din', 'Name', 'Nom', None, None),
], [
    (1, m(None, 'Twins are born. Both boys are called ...?', 'Des jumeaux naissent. Les deux garçons s\'appellent ... ?', 'Ata', ['Ata', 'Kwame', 'Mensah', 'Nana'])),
    (5, m(None, 'The first twin out is "Ata Panin". The second?', 'Le premier jumeau né est « Ata Panin ». Le second ?', 'Ata Kakra', ['Ata Kakra', 'Ata Panin', 'Ata Mensah', 'Ata Nsiah'])),
    (9, m(None, 'A third son is often called ...?', 'Un troisième fils s\'appelle souvent ... ?', 'Mensah', ['Mensah', 'Nsiah', 'Ata', 'Kwame'])),
    (13, m(None, 'Ama: "Wo din de sɛn?" What does she ask?', 'Ama : « Wo din de sɛn ? » Que demande-t-elle ?', 'What is your name?',
           ['What is your name?', 'How old are you?', 'Where do you live?', 'When were you born?'], ['Comment tu t\'appelles ?', 'Quel âge as-tu ?', 'Où habites-tu ?', 'Quand es-tu né ?'])),
    (17, m(None, 'Ama Panin and Ama Kakra are sisters. Which one is older?', 'Ama Panin et Ama Kakra sont sœurs. Laquelle est l\'aînée ?', 'Ama Panin',
           ['Ama Panin', 'Ama Kakra', 'Both', 'Neither'], ['Ama Panin', 'Ama Kakra', 'Les deux', 'Aucune'])),
])

A = 'tw-k7b3-'
B3 = topic(A, [
    ('Abadinto', 'Naming ceremony', 'Cérémonie du nom', '"Abadinto" = giving the baby its name, on the eighth day (also "outdooring").', "« Abadinto » = donner son nom au bébé, le huitième jour."),
    ('Abofra', 'Baby, child', 'Bébé, enfant', None, None),
    ('Nsã', 'Drink (gin, palm wine)', 'Boisson (gin, vin de palme)', None, None),
    ('Nokware', 'Truth', 'Vérité', None, None),
    ('Da a ɛtɔ so nwɔtwe', 'The eighth day', 'Le huitième jour', None, None),
    ('Ade pa', 'A good thing', 'Une bonne chose', None, None),
], [
    (1, m(None, 'When is an Akan baby given its name?', 'Quand donne-t-on son nom à un bébé akan ?', 'On the eighth day', ['On the eighth day', 'On the first day', 'After a year', 'At school'],
          ['Le huitième jour', 'Le premier jour', 'Après un an', "À l'école"])),
    (5, m(None, 'At the abadinto the elder dips a finger in water, then in drink, and says "Sɛ wose nsuo a, nsuo..." What is taught?', 'À l\'abadinto l\'ancien trempe un doigt dans l\'eau, puis dans la boisson. Qu\'enseigne-t-on ?',
          'Tell the truth: water is water, drink is drink', ['Tell the truth: water is water, drink is drink', 'Drink a lot', 'Never wash', 'Cook well'],
          ["Dire la vérité : l'eau est l'eau, la boisson est la boisson", 'Boire beaucoup', 'Ne jamais se laver', 'Bien cuisiner'],
          ex='"If you say it is water, let it be water": the child must always speak the truth (nokware).', exf="« Si tu dis que c'est de l'eau, que ce soit de l'eau » : l'enfant doit dire la vérité (nokware).")),
    (9, act(None, 'Fa kɛntɛn no ma abofra no maame.', 'basket', 'woman', ['sit', 'water', 'kola'], "Carry the basket of gifts for the baby's mother.", "Porte le panier de cadeaux pour la mère du bébé.")),
    (13, m(None, 'What is "nokware"?', "Qu'est-ce que « nokware » ?", 'Truth', ['Truth', 'Water', 'Name', 'Baby'], ['Vérité', 'Eau', 'Nom', 'Bébé'])),
    (17, act(None, 'Bra mu, tena ase.', 'sit', 'elder', ['stand', 'come', 'water'], 'Come in and sit.', "Entre et assieds-toi.")),
])

A = 'tw-k7b4-'
B4 = topic(A, [
    ('Me din de', 'My name is', "Je m'appelle", None, None),
    ('Wɔwoo me', 'I was born', 'Je suis né', None, None),
    ('Wɔwoo me Fiada', 'I was born on Friday', 'Je suis né un vendredi', None, None),
    ('Abusua', 'Family, clan', 'Famille, clan', '"Abusua" = the mother\'s clan: Akan families go through the mother.', "« Abusua » = le clan de la mère : chez les Akan, la famille passe par la mère."),
    ('Agya', 'Father', 'Père', None, None),
    ('Ɛna', 'Mother', 'Mère', None, None),
], [
    (1, m(None, 'Kofi introduces himself. What does he say first?', 'Kofi se présente. Que dit-il d\'abord ?', 'Me din de Kofi', ['Me din de Kofi', 'Me din de Fiada', 'Wo din de Kofi', 'Kofi din'])),
    (5, m(None, 'Kofi: "Wɔwoo me Fiada." When was he born?', 'Kofi : « Wɔwoo me Fiada. » Quand est-il né ?', 'Friday', ['Friday', 'Monday', 'Sunday', 'Saturday'],
          ['Vendredi', 'Lundi', 'Dimanche', 'Samedi'])),
    (9, m(None, 'Akan families go through the mother. What is the family clan called?', 'Chez les Akan la famille passe par la mère. Comment s\'appelle le clan ?', 'Abusua',
          ['Abusua', 'Agya', 'Abadinto', 'Adiwo'])),
    (13, m(None, 'Which word is "father"?', 'Quel mot veut dire « père » ?', 'Agya', ['Agya', 'Ɛna', 'Nana', 'Ata'])),
    (17, ty(None, 'Say you were born on Saturday.', 'Dis que tu es né un samedi.', 'Wɔwoo me Memeneda')),
])

B5 = revision('tw-k7b5-', [B1, B2, B3, B4])

B6 = day('tw-k7b6-', [
    (1, m(None, 'Ama\'s aunt had a baby boy on Wednesday. On the eighth day, what is his day name?', 'La tante d\'Ama a eu un garçon un mercredi. Le huitième jour, quel est son nom du jour ?', 'Kwaku',
          ['Kwaku', 'Kwame', 'Kofi', 'Yaw'])),
    (4, act(None, 'Fa kɛntɛn no bra.', 'basket', 'woman', ['sit', 'water', 'kola'], 'Bring the basket of gifts.', "Apporte le panier de cadeaux.")),
    (7, act(None, 'Akwaaba! Tena ase.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit for the abadinto.', "Assieds-toi pour l'abadinto.")),
    (10, m(None, 'The elder teaches the baby to tell the ... ?', "L'ancien apprend au bébé à dire la ... ?", 'Nokware', ['Nokware', 'Nsuo', 'Din', 'Ata'])),
    (13, plates(None, 'Fa prɛte nnum bra.', 5, 'woman', 'Five plates for the guests.', "Cinq assiettes pour les invités.")),
    (16, m(None, 'Someone asks your day name. You were born on Thursday (a girl would be Yaa). A boy says:', 'On demande ton nom du jour. Tu es né un jeudi (une fille serait Yaa). Un garçon dit :',
           'Me din de Yaw', ['Me din de Yaw', 'Me din de Kofi', 'Me din de Kwame', 'Me din de Ata'])),
], [B1, B2, B3, B4])

B7 = boss('tw-k7b7-',
          m(None, 'The names test. A girl born on Friday. Her day name?', "L'épreuve des noms. Une fille née un vendredi. Son nom du jour ?", 'Afua',
            ['Afua', 'Akua', 'Abena', 'Adwoa'], talk=talk('elder', 'Ne din de sɛn?', False)),
          m(None, 'Nana: "Wonim Akan din!" What does he say?', 'Nana : « Wonim Akan din ! » Que dit-il ?', 'You know Akan names!',
            ['You know Akan names!', 'You forgot your name!', 'You are a twin!', 'Go home!'], ['Tu connais les noms akan !', 'Tu as oublié ton nom !', 'Tu es un jumeau !', 'Rentre !'],
            talk=talk('elder', 'Wonim Akan din!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('tw-k7b-1', 'Kra din: day names', 'Kra din : les noms du jour', B1),
      ('tw-k7b-2', 'Ata, Mensah: twins and birth order', "Ata, Mensah : jumeaux et rang de naissance", B2),
      ('tw-k7b-3', 'Abadinto: the naming day', 'Abadinto : le jour du nom', B3),
      ('tw-k7b-4', 'Me din de: telling your name', "Me din de : dire son nom", B4),
      ('tw-k7b-5', 'Revision: the names chest', 'Révision : le coffre des noms', B5),
      ('tw-k7b-6', 'A naming day', 'Un jour de baptême', B6),
      ('tw-k7b-7', 'The names test', "L'épreuve des noms", B7)]

# ══ Section 3: Anansesɛm ═══════════════════════════════════════════════════════════════════════════════════════
A = 'tw-k7c1-'
C1 = topic(A, [
    ('Anansesɛm', 'Ananse stories, folk tales', "Contes d'Ananse", '"Anansesɛm" = Ananse stories: every folk tale, even without the spider.', "« Anansesɛm » = les contes d'Ananse : tous les contes."),
    ('Kwaku Ananse', 'Kwaku Ananse the spider', "Kwaku Ananse l'araignée", None, None),
    ('Yɛnse sɛ', 'We do not really mean', 'Nous ne disons pas vraiment', 'The opening: "Yɛnse sɛ, nse sɛ..." = we do not really mean that what we will say is true.',
     "L'ouverture : « Yɛnse sɛ, nse sɛ... » = nous ne disons pas que ce qui suit est vrai."),
    ('Tete', 'Long ago', "Il y a longtemps", None, None),
    ('Bere bi', 'Once, one time', 'Une fois', None, None),
    ('Tie', 'Listen', 'Écoute', None, None),
], [
    (1, m(None, 'At night Nana tells a tale. Who is the hero of most Akan tales?', 'Le soir Nana raconte un conte. Qui est le héros de la plupart des contes akan ?', 'Kwaku Ananse',
          ['Kwaku Ananse', 'Kwabena', 'The Asantehene', 'Maame Esi'], talk=talk('elder', 'Montie anansesɛm!', False))),
    (4, act(None, 'Montie! Tena ase.', 'sit', 'elder', ['stand', 'come', 'water'], 'Listen: sit down.', "Écoutez : asseyez-vous.")),
    (8, m(None, 'Nana starts: "Yɛnse sɛ, nse sɛ..." What does it say?', 'Nana commence : « Yɛnse sɛ, nse sɛ... » Que dit-il ?', 'We do not say it is true',
          ['We do not say it is true', 'This is a true story', 'Go to sleep', 'Happy festival'], ['Nous ne disons pas que c\'est vrai', 'Ceci est une histoire vraie', 'Allez dormir', 'Bonne fête'])),
    (12, m(None, '"Bere bi" starts many tales. What does it mean?', '« Bere bi » commence beaucoup de contes. Que veut-il dire ?', 'Once upon a time',
           ['Once upon a time', 'The end', 'Tomorrow', 'Listen'], ['Il était une fois', 'Fin', 'Demain', 'Écoute'])),
    (16, m(None, 'What is "anansesɛm"?', "Qu'est-ce que « anansesɛm » ?", 'Folk tales', ['Folk tales', 'Proverbs', 'Songs', 'Drums'], ['Les contes', 'Les proverbes', 'Les chants', 'Les tambours'])),
])

A = 'tw-k7c2-'
C2 = topic(A, [
    ('Nyansa kuku', 'The pot of wisdom', 'Le pot de sagesse', '"Nyansa kuku" = the pot in which Ananse tried to keep all the wisdom of the world.', "« Nyansa kuku » = le pot où Ananse voulut garder toute la sagesse du monde."),
    ('Ntikuma', "Ananse's son", "Le fils d'Ananse", None, None),
    ('Dua', 'Tree', 'Arbre', None, None),
    ('Foro', 'Climb', 'Grimper', None, None),
    ('Akyi', 'Back', 'Dos', None, None),
    ('Pɛ ne nyinaa', 'Wants it all', 'Veut tout', None, None),
], [
    (1, m(None, 'Ananse put all the wisdom of the world in a pot. Why?', 'Ananse mit toute la sagesse du monde dans un pot. Pourquoi ?', 'He wanted it all for himself',
          ['He wanted it all for himself', 'To cook it', 'To sell it at Kejetia', 'To give it to the chief'], ['Il la voulait toute pour lui', 'Pour la cuire', 'Pour la vendre à Kejetia', 'Pour la donner au chef'],
          talk=talk('elder', 'Ananse pɛ nyansa no nyinaa.', False))),
    (5, m(None, 'He tried to climb a tree with the pot tied to his front. What happened?', 'Il essaya de grimper à un arbre avec le pot attaché devant lui. Que se passa-t-il ?', 'He could not climb',
          ['He could not climb', 'He flew', 'He fell asleep', 'He sold it'], ["Il n'arrivait pas à grimper", "Il s'envola", "Il s'endormit", 'Il le vendit'])),
    (9, m(None, 'His son Ntikuma said "Fa kuku no to w\'akyi." What did he advise?', 'Son fils Ntikuma dit « Fa kuku no to w\'akyi. » Que conseilla-t-il ?', 'Tie the pot on your back',
          ['Tie the pot on your back', 'Throw the pot away', 'Eat the pot', 'Go home'], ['Attache le pot sur ton dos', 'Jette le pot', 'Mange le pot', 'Rentre'])),
    (13, m(None, 'Ananse was angry a child was wiser. He dropped the pot. Where did the wisdom go?', "Ananse fut fâché qu'un enfant soit plus sage. Il lâcha le pot. Où alla la sagesse ?", 'Everywhere, to everyone',
           ['Everywhere, to everyone', 'Into the river', 'Back to Ananse', 'To the chief only'], ['Partout, à tout le monde', 'Dans la rivière', 'Chez Ananse', 'Au chef seulement'],
           ex='That is why everyone has a little wisdom, and nobody has it all.', exf="C'est pourquoi chacun a un peu de sagesse, et personne ne l'a toute.")),
    (17, m(None, 'Which word means "climb"?', 'Quel mot veut dire « grimper » ?', 'Foro', ['Foro', 'Dua', 'Akyi', 'Kuku'])),
])

A = 'tw-k7c3-'
C3 = topic(A, [
    ('Asuadeɛ', 'Lesson, moral', 'Leçon, morale', None, None),
    ('Pɛsɛmenkominya', 'Selfishness', 'Égoïsme', '"Pɛsɛmenkominya" = wanting things for me alone.', "« Pɛsɛmenkominya » = vouloir tout pour soi seul."),
    ('Ɔbrɛmpɔn', 'Great person', 'Grand personnage', None, None),
    ('Nyansafoɔ', 'Wise person', 'Sage', None, None),
    ('Kyɛ', 'Share', 'Partager', None, None),
    ('Ɔdɔ', 'Love', 'Amour', None, None),
], [
    (1, m(None, 'What is the moral (asuadeɛ) of the pot of wisdom?', 'Quelle est la morale (asuadeɛ) du pot de sagesse ?', 'Nobody has all the wisdom',
          ['Nobody has all the wisdom', 'Spiders are bad', 'Never climb trees', 'Pots break'], ['Personne n\'a toute la sagesse', 'Les araignées sont mauvaises', 'Ne grimpe jamais aux arbres', 'Les pots se cassent'])),
    (5, m(None, 'Ananse wanted it all for himself. What is that called?', 'Ananse voulait tout pour lui. Comment ça s\'appelle ?', 'Pɛsɛmenkominya', ['Pɛsɛmenkominya', 'Nyansa', 'Ɔdɔ', 'Nokware'])),
    (9, m(None, 'Even a child can be a ...?', 'Même un enfant peut être un ... ?', 'Nyansafoɔ', ['Nyansafoɔ', 'Ɔhene', 'Dɔkota', 'Ɔdwadini'])),
    (13, act(None, 'Kyɛ bese no ma obiara.', 'kola', 'elder', ['water', 'sit', 'come'], '"Kyɛ ... ma obiara" = share with everyone: unlike Ananse!', "« Kyɛ ... ma obiara » = partage avec tout le monde : pas comme Ananse !")),
    (17, ty(None, 'Type the Twi word for "share".', 'Écris le mot twi pour « partager ».', 'Kyɛ')),
])

A = 'tw-k7c4-'
C4 = topic(A, [
    ('Momfa bi nkɔ', 'Take some away', 'Emportez-en un peu', 'The closing: "... sɛ ɛyɛ dɛ o, sɛ ɛnyɛ dɛ o, momfa bi nkɔ, na momfa bi mmrɛ me" = sweet or not, take some away and bring some back to me.',
     "La fin : « ... doux ou pas, emportez-en un peu et rapportez-m'en »."),
    ('Ɛyɛ dɛ', 'It is sweet', "C'est doux", None, None),
    ('Mmrɛ me', 'Bring back to me', 'Rapportez-moi', None, None),
    ('Ka wo deɛ', 'Tell yours', 'Raconte le tien', None, None),
    ('Akyiri', 'The end, after', 'La fin, après', None, None),
    ('Bio', 'Again', 'Encore', None, None),
], [
    (1, m(None, 'Nana ends: "...momfa bi nkɔ, na momfa bi mmrɛ me." What does he ask?', 'Nana finit : « ...momfa bi nkɔ, na momfa bi mmrɛ me. » Que demande-t-il ?', 'Take the story away and bring one back',
          ['Take the story away and bring one back', 'Go to sleep now', 'Pay for the story', 'Forget the story'],
          ["Emportez le conte et rapportez-en un", 'Dormez maintenant', 'Payez le conte', 'Oubliez le conte'], talk=talk('elder', 'Momfa bi nkɔ, na momfa bi mmrɛ me!', True))),
    (5, m(None, 'The children loved it: "Ɛyɛ dɛ!" What do they say?', 'Les enfants ont adoré : « Ɛyɛ dɛ ! » Que disent-ils ?', 'It is sweet!', ['It is sweet!', 'It is hot!', 'It is far!', 'It is finished!'],
          ["C'est doux !", "C'est chaud !", "C'est loin !", "C'est fini !"])),
    (9, m(None, 'Nana: "Seesei, ka wo deɛ!" What should you do?', 'Nana : « Seesei, ka wo deɛ ! » Que dois-tu faire ?', 'Tell your own tale', ['Tell your own tale', 'Go home', 'Eat', 'Dance'],
          ['Raconter ton conte', 'Rentrer', 'Manger', 'Danser'])),
    (13, m(None, 'How do you start your own tale?', 'Comment commences-tu ton conte ?', 'Yɛnse sɛ, nse sɛ...', ['Yɛnse sɛ, nse sɛ...', 'Momfa bi nkɔ', 'Afehyia pa', 'Da yie'])),
    (17, act(None, 'W\'anansesɛm yɛ dɛ! Sa!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Your tale was great: dance!', "Ton conte était super : danse !")),
])

C5 = revision('tw-k7c5-', [C1, C2, C3, C4])

C6 = day('tw-k7c6-', [
    (1, m(None, 'After the festival, everyone sits by the fire. Nana: "Montie!" What comes?', 'Après la fête, tout le monde est près du feu. Nana : « Montie ! » Que vient-il ?', 'A tale',
          ['A tale', 'A meal', 'A drum', 'A test'], ['Un conte', 'Un repas', 'Un tambour', 'Une épreuve'])),
    (4, act(None, 'Montie! Tena ase.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit for the tale.', "Assieds-toi pour le conte.")),
    (7, m(None, 'Nana opens the tale. What does he say?', 'Nana ouvre le conte. Que dit-il ?', 'Yɛnse sɛ, nse sɛ...', ['Yɛnse sɛ, nse sɛ...', 'Momfa bi nkɔ', 'Ayekoo', 'Mesi ha'])),
    (10, m(None, 'In the tale, who gives Ananse good advice?', 'Dans le conte, qui donne un bon conseil à Ananse ?', 'Ntikuma', ['Ntikuma', 'Kwabena', 'The chief', 'The goat'],
           ['Ntikuma', 'Kwabena', 'Le chef', 'La chèvre'])),
    (13, act(None, 'Kyɛ bese no ma obiara.', 'kola', 'elder', ['water', 'sit', 'come'], 'Share with everyone.', "Partage avec tout le monde.")),
    (16, m(None, 'Nana closes the tale. What does he say?', 'Nana termine le conte. Que dit-il ?', 'Momfa bi nkɔ', ['Momfa bi nkɔ', 'Yɛnse sɛ', 'Bere bi', 'Montie'])),
], [C1, C2, C3, C4])

C7 = boss('tw-k7c7-',
          m(None, 'The tale test. Where did all the wisdom go when Ananse dropped the pot?', "L'épreuve des contes. Où est allée la sagesse quand Ananse a lâché le pot ?", 'To everyone',
            ['To everyone', 'To Ananse only', 'Into the pot again', 'To the chief only'], ['À tout le monde', 'À Ananse seulement', 'Dans le pot', 'Au chef seulement'],
            talk=talk('elder', 'Nyansa no kɔɔ he?', False)),
          m(None, 'Nana: "Woyɛ anansesɛm kafoɔ pa!" What are you?', 'Nana : « Woyɛ anansesɛm kafoɔ pa ! » Que es-tu ?', 'A good storyteller',
            ['A good storyteller', 'A spider', 'A drummer', 'A cook'], ['Un bon conteur', 'Une araignée', 'Un tambourineur', 'Un cuisinier'],
            talk=talk('elder', 'Woyɛ anansesɛm kafoɔ pa!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('tw-k7c-1', 'Yɛnse sɛ: opening a tale', 'Yɛnse sɛ : ouvrir un conte', C1),
      ('tw-k7c-2', 'Ananse and the pot of wisdom', 'Ananse et le pot de sagesse', C2),
      ('tw-k7c-3', 'Asuadeɛ: the moral', 'Asuadeɛ : la morale', C3),
      ('tw-k7c-4', 'Momfa bi nkɔ: closing and telling your own', 'Momfa bi nkɔ : finir et raconter le tien', C4),
      ('tw-k7c-5', 'Revision: the tales chest', 'Révision : le coffre des contes', C5),
      ('tw-k7c-6', 'Tales by the fire', 'Contes au coin du feu', C6),
      ('tw-k7c-7', 'The tale test', "L'épreuve des contes", C7)]

if __name__ == '__main__':
    tk.write(START, END, 7, {1: S1, 2: S2, 3: S3})
    # the old filler lessons the new course replaces (12/14)
    tk.drop_old(['tw-vocab-1-1', 'tw-vocab-1-2'])
