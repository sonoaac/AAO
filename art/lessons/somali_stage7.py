"""Somali stage 7, Xuska Xorriyadda (Independence Day, 1 July): 3 sections x 7 lessons (12/16, notes/somali-plan.md).
Mirrors wolof_stage7.py slot for slot (= IGBO stage 7):
  1 The festival (1 July: the blue flag with the white star, Xasan's durbaan + dhaanto, Hambalyo! Dabaaldeg wanaagsan!,
    Iga raalli ahaw -> Waan kaa raalli ahay, the feast; final title Aqoonyahan Af Soomaali)
  2 Somali names (no family name: your name + your father's name + your grandfather's name; twin boys Xasan + Xuseen;
    Magacaa?; magac bixin, the naming of a new baby)
  3 Sheeko xariir: folk tales (Sheeko sheeko! -> Sheeko xariir!; the lion, the hyena and the fox share the hunt: the hyena
    shares it equally and is struck; the fox gives the lion the biggest share: "Who taught you?" "The hyena's head.")
Sources: "Sheeko sheeko / Sheeko xariir" opening (USAID 2030 storytellers article, Mogadishu Book Fair); Somali naming
(SBS Cultural Atlas: personal + father's + grandfather's name, twin boys Hassan + Hussein); the tale = "The Lion, King of
the Animals" (ethiopianfolktales.com, Somalia, narrated by Osman Abdulahi Ahmed) and the "parable of predation" in Somali
animal tales (Lilius 2006). Words: Larajasse 1897 (dawa'o = fox, haibi = divide), notes/somali-dictionary-check.md.
Run AFTER somali_stage6.py:  python art/lessons/somali_stage7.py      Every line needs native review."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


lk, l3, l4, l6 = load('lk', 'somali_kit.py'), load('l3', 'somali_stage3.py'), load('l4', 'somali_stage4.py'), load('l6', 'somali_stage6.py')
m, ty, talk, road, act, room, WHO = lk.m, lk.ty, lk.talk, lk.road, lk.act, lk.room, lk.WHO
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
cook, cloth, plates, kput = l3.cook, l4.cloth, l6.plates, l6.kput
START, END = '  // >>> stage-7 (art/lessons/somali_stage7.py)', '  // <<< stage-7'

# ══ Section 1: the festival (Igbo: Iri Ji, music and dance, masquerades, wishes, revision, festival day, final test) ══
A = 'so-k7a1-'
A1 = topic(A, [
    ('Xorriyad', 'Freedom, independence', 'Liberté, indépendance', '"Xorriyad" = freedom: on 1 July 1960 the south and the north joined as one free Somalia.',
     "« Xorriyad » = la liberté : le 1er juillet 1960 le sud et le nord se sont unis en une Somalie libre."),
    ('Calan', 'Flag', 'Drapeau', None, None),
    ('Dabaaldeg', 'Celebration', 'Fête, célébration', None, None),
    ('Kow Luulyo', 'The first of July', 'Le premier juillet', None, None),
    ('Xiddig', 'Star', 'Étoile', '"Xiddig" = star: the white star on the blue flag has five points.', "« Xiddig » = étoile : l'étoile blanche du drapeau bleu a cinq branches."),
    ('Shacab', 'The people, the nation', 'Le peuple', None, None),
], [
    (1, m(None, 'Every year on the first of July the whole country celebrates its freedom. Which day is it?', 'Chaque année le premier juillet tout le pays fête sa liberté. Quel jour est-ce ?', 'Kow Luulyo',
          ['Kow Luulyo', 'Suuqa', 'Dugsi', 'Isbitaal'], talk=talk('elder', 'Maanta waa Kow Luulyo!', True, 'Haa!'))),
    (4, act(None, 'Soo dhawoow! Nala fadhiiso.', 'sit', 'elder', ['stand', 'come', 'water'], 'Awoowe welcomes you to the celebration: sit with us.', "Awoowe t'accueille à la fête : assieds-toi avec nous.")),
    (8, m(None, 'Light blue with a white star in the middle. What is it?', "Bleu clair avec une étoile blanche au milieu. Qu'est-ce que c'est ?", 'Calan',
          ['Calan', 'Maro', 'Durbaan', 'Nal'], ex='"Calanka" = the flag: blue for the sky and the sea, the star for the Somali people.', exf="« Calanka » = le drapeau : le bleu pour le ciel et la mer, l'étoile pour le peuple somali.")),
    (12, m(None, '"Xiddig" means ...?', '« Xiddig » veut dire ... ?', 'Star', ['Star', 'Market', 'Drum', 'Flag'], ['Étoile', 'Marché', 'Tambour', 'Drapeau'])),
    (16, act(None, 'Kaca! Calanka ayaa kor u kacaya.', 'stand', 'elder', ['sit', 'come', 'dance'], '"Calanka ayaa kor u kacaya" = the flag is going up: stand.', "« Calanka ayaa kor u kacaya » = le drapeau monte : lève-toi.", seated=True)),
    (19, m(None, 'What does the whole country celebrate on Kow Luulyo?', 'Que fête tout le pays le Kow Luulyo ?', 'Xorriyad', ['Xorriyad', 'Suuq', 'Dawo', 'Safar'])),
])

A = 'so-k7a2-'
A2 = topic(A, [
    ('Durbaan', 'Drum', 'Tambour', None, None),
    ('Dhaanto', 'Dhaanto dance', 'Danse dhaanto', '"Dhaanto" = a lively dance and song style, danced in a line with stamping feet.',
     "« Dhaanto » = une danse et un chant vifs, dansés en ligne en frappant du pied."),
    ('Hees', 'Song', 'Chanson', None, None),
    ('Sacab', 'Clapping', 'Applaudissements', '"Sacab tum" = clap your hands.', "« Sacab tum » = tape des mains."),
    ('Garaac', 'Beat (a drum)', 'Frappe (un tambour)', None, None),
    ('Faraxsan', 'Happy', 'Content', None, None),
], [
    (1, m(None, 'Xasan beats it with both hands, and the dancers stamp in a line. What is it?', "Xasan le frappe des deux mains, et les danseurs frappent du pied en ligne. Qu'est-ce que c'est ?", 'Durbaan',
          ['Durbaan', 'Calan', 'Dheri', 'Kolay'])),
    (4, act(None, 'Ciyaar! Nala ciyaar!', 'dance', 'obinna', ['sit', 'left', 'right'], '"Nala ciyaar" = dance with us.', "« Nala ciyaar » = danse avec nous.")),
    (8, m(None, '"Hees" means ...?', '« Hees » veut dire ... ?', 'Song', ['Song', 'Drum', 'Flag', 'Robe'], ['Chanson', 'Tambour', 'Drapeau', 'Robe'])),
    (12, act(None, 'Midig u leexo, Xasan wuu garaacayaa durbaanka!', 'right', 'obinna', ['sit', 'left', 'dance'], 'Go right, Xasan is beating the drum.', "Va à droite, Xasan frappe le tambour.")),
    (16, act(None, 'Aan heesno! Fadhiiso.', 'sit', 'elder', ['stand', 'come', 'water'], '"Aan heesno" = let us sing: sit down for the song.', "« Aan heesno » = chantons : assieds-toi pour la chanson.")),
    (19, ty(None, 'Say "drum".', 'Dis « tambour ».', 'Durbaan')),
])

A = 'so-k7a3-'
A3 = topic(A, [
    ('Hambalyo', 'Congratulations', 'Félicitations', '"Hambalyo!" = congratulations: said on feast days and good news.', "« Hambalyo ! » = félicitations : on le dit les jours de fête et pour les bonnes nouvelles."),
    ('Dabaaldeg wanaagsan', 'Happy celebration', 'Bonne fête', None, None),
    ('Iga raalli ahaw', 'Forgive me', 'Pardonne-moi', '"Iga raalli ahaw" = be pleased with me: forgive me. The answer is "Waan kaa raalli ahay" = I am pleased with you.',
     "« Iga raalli ahaw » = sois content de moi : pardonne-moi. On répond « Waan kaa raalli ahay » = je suis content de toi."),
    ('Waan kaa raalli ahay', 'I forgive you', 'Je te pardonne', None, None),
    ('Duco', 'Prayer, blessing', 'Prière, bénédiction', None, None),
    ('Si fiican baad u samaysay', 'Well done', 'Bravo', None, None),
], [
    (1, m(None, 'Awoowe greets you on the feast day: "Dabaaldeg wanaagsan!" What do you answer?', 'Awoowe te salue le jour de fête : « Dabaaldeg wanaagsan ! » Que réponds-tu ?', 'Adiguna, Awoowe',
          ['Adiguna, Awoowe', 'Habeen wanaagsan', 'Nabad gelyo', 'Halkan joogso'], talk=talk('elder', 'Dabaaldeg wanaagsan!', True, 'Adiguna!'))),
    (5, act(None, 'Si fiican baad u garaacday! Kaalay!', 'come', 'obinna', ['sit', 'left', 'right'], 'Xasan drummed well: come and congratulate him.', "Xasan a bien joué : viens le féliciter.")),
    (9, m(None, 'On the feast morning Hodan says to you "Iga raalli ahaw." What does she ask?', 'Le matin de la fête Hodan te dit « Iga raalli ahaw. » Que demande-t-elle ?', 'To forgive her',
          ['To forgive her', 'To give her money', 'To dance with her', 'To go home'], ['De lui pardonner', "De lui donner de l'argent", 'De danser avec elle', 'De rentrer'],
          talk=talk('woman', 'Iga raalli ahaw.', False, 'Waan kaa raalli ahay!'))),
    (13, m(None, 'Awoowe: "Ilaahay ha ku barakeeyo!" What does he give you?', 'Awoowe : « Ilaahay ha ku barakeeyo ! » Que te donne-t-il ?', 'A blessing', ['A blessing', 'Money', 'A drum', 'Food'],
           ['Une bénédiction', "De l'argent", 'Un tambour', 'De la nourriture'])),
    (17, ty(None, 'Say "congratulations".', 'Dis « félicitations ».', 'Hambalyo')),
])

A = 'so-k7a4-'
A4 = topic(A, [
    ('Hilib geel', 'Camel meat', 'Viande de chameau', '"Hilib geel" = camel meat: for big feasts, served on a large shared tray of rice.',
     "« Hilib geel » = viande de chameau : pour les grandes fêtes, servie sur un grand plat de riz partagé."),
    ('Caano', 'Milk', 'Lait', '"Caano geel" = camel milk, the drink of the herders.', "« Caano geel » = le lait de chamelle, la boisson des éleveurs."),
    ('Malab', 'Honey', 'Miel', None, None),
    ('Xalwo', 'Xalwo (sweet)', 'Xalwo (confiserie)', '"Xalwo" = a sticky sweet of sugar, butter and cardamom, served at weddings and feasts.', "« Xalwo » = une confiserie collante de sucre, beurre et cardamome, servie aux mariages et aux fêtes."),
    ('Qaybi', 'Share out, divide', 'Partage, divise', None, None),
    ('Kulligeen', 'All of us', 'Nous tous', None, None),
], [
    (1, m(None, 'The feast tray: rice with camel meat. What is the meat?', "Le plat de fête : du riz avec de la viande de chameau. Quelle viande ?", 'Hilib geel',
          ['Hilib geel', 'Canjeero iyo shaah', 'Muufo', 'Rooti'])),
    (5, kput(None, 'Xaabada dabka geli, aan hilibka karinno.', 'wood', 'fire', 'woman', [('wood', 'pot'), ('salt', 'fire'), ('plate', 'table')], 'Wood in the fire for the meat.', "Du bois dans le feu pour la viande.")),
    (9, plates(None, 'Kulligeen waan imanaynaa! Siddeed saxan i keen.', 8, 'woman', 'Everyone is coming: eight plates ("siddeed" = eight).', "Tout le monde vient : huit assiettes (« siddeed » = huit).")),
    (13, cook(None, 'Hilibkii waa bislaaday. Keen.', 'food', 'woman', ['plate', 'wood', 'pepper'], 'Bring the meat.', "Apporte la viande.")),
    (17, cook(None, 'Kaalay wax cun! Kulligeen!', 'eat', 'woman', ['sit', 'stand', 'water'], 'The feast: all of us, come and eat!', "Le festin : nous tous, venez manger !")),
])

A5 = revision('so-k7a5-', [A1, A2, A3, A4])

A6 = day('so-k7a6-', [
    (1, m(None, 'Kow Luulyo morning. Hodan greets you. What does she say?', 'Le matin du Kow Luulyo. Hodan te salue. Que dit-elle ?', 'Dabaaldeg wanaagsan!',
          ['Dabaaldeg wanaagsan!', 'Habeen wanaagsan!', 'Halkan ayaan ka degayaa!', 'Qiimaha dhim!'],
          talk=talk('woman', 'Dabaaldeg wanaagsan!', True, 'Adiguna!'))),
    (4, cloth(None, 'Marada buluugga ah i sii, maanta waa Kow Luulyo!', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], 'The blue cloth for the feast, the colour of the flag.', "Le tissu bleu pour la fête, la couleur du drapeau.")),
    (7, act(None, 'Kaca! Calanka ayaa kor u kacaya.', 'stand', 'elder', ['sit', 'come', 'dance'], 'Stand, the flag goes up.', "Lève-toi, le drapeau monte.", seated=True)),
    (10, act(None, 'Nala ciyaar!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Dance with Xasan.', "Danse avec Xasan.")),
    (13, plates(None, 'Lix saxan i keen.', 6, 'woman', 'Six plates for the feast.', "Six assiettes pour le festin.")),
    (16, m(None, 'Xasan stops drumming. What do you shout?', 'Xasan arrête de jouer. Que cries-tu ?', 'Si fiican baad u samaysay!', ['Si fiican baad u samaysay!', 'Waan dhergay!', 'I sug!', 'Ma awoodo!'])),
], [A1, A2, A3, A4])

A7 = boss('so-k7a7-',
          m(None, 'The final test. Awoowe greets you: "Dabaaldeg wanaagsan!" The right answer?', "L'épreuve finale. Awoowe te salue : « Dabaaldeg wanaagsan ! » La bonne réponse ?", 'Adiguna',
            ['Adiguna', 'Habeen wanaagsan', 'Waan kaa raalli ahay', 'Si fiican baad u samaysay'], talk=talk('elder', 'Dabaaldeg wanaagsan, ilmahayga!', True)),
          m(None, 'Awoowe stands: "Hadda aqoonyahan Af Soomaali baad tahay!" What are you now?', 'Awoowe se lève : « Hadda aqoonyahan Af Soomaali baad tahay ! » Que es-tu maintenant ?', 'A Somali expert',
            ['A Somali expert', 'A visitor', 'A trader', 'A drummer'], ['Un expert du somali', 'Un visiteur', 'Un commerçant', 'Un tambourineur'],
            ex='"Aqoonyahan Af Soomaali" = a scholar of Somali: the highest title!', exf="« Aqoonyahan Af Soomaali » = un savant du somali : le plus haut titre !",
            talk=talk('elder', 'Hadda aqoonyahan Af Soomaali baad tahay!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('so-k7a-1', 'Kow Luulyo: Independence Day', "Kow Luulyo : la fête de l'indépendance", A1),
      ('so-k7a-2', 'Durbaan iyo dhaanto: music and dance', 'Durbaan iyo dhaanto : musique et danse', A2),
      ('so-k7a-3', 'Hambalyo! Feast wishes', 'Hambalyo ! Les vœux de fête', A3),
      ('so-k7a-4', 'Hilib geel: the feast', 'Hilib geel : le festin', A4),
      ('so-k7a-5', 'Revision: the festival chest', 'Révision : le coffre de la fête', A5),
      ('so-k7a-6', 'Kow Luulyo day', 'Le jour du Kow Luulyo', A6),
      ('so-k7a-7', 'The final test', "L'épreuve finale", A7)]

# ══ Section 2: Somali names (Igbo: Chi names, family, blessing, market-day names, naming day) ══
A = 'so-k7b1-'
B1 = topic(A, [
    ('Magac', 'Name', 'Nom', '"Magac" = name. Somalis have no family name: your name, then your father\'s name, then your grandfather\'s.',
     "« Magac » = nom. Les Somalis n'ont pas de nom de famille : ton nom, puis celui de ton père, puis celui de ton grand-père."),
    ('Magacaa?', 'What is your name?', "Comment tu t'appelles ?", None, None),
    ('Magaca aabbe', "Father's name", 'Le nom du père', None, None),
    ('Magaca awoowe', "Grandfather's name", 'Le nom du grand-père', None, None),
    ('Aabbe', 'Father', 'Père', None, None),
    ('Cali', 'Cali (a name)', 'Cali (un prénom)', None, None),
], [
    (1, m(None, 'Hodan Cali Nuur. Who is Cali?', 'Hodan Cali Nuur. Qui est Cali ?', "Hodan's father",
          ["Hodan's father", "Hodan's brother", "Hodan's teacher", "Hodan's town"], ['Le père de Hodan', 'Le frère de Hodan', "L'enseignant de Hodan", 'La ville de Hodan'],
          ex='Name + father\'s name + grandfather\'s name: Hodan, daughter of Cali, son of Nuur.', exf="Nom + nom du père + nom du grand-père : Hodan, fille de Cali, fils de Nuur.")),
    (4, m(None, 'In "Hodan Cali Nuur", Nuur is ...?', 'Dans « Hodan Cali Nuur », Nuur est ... ?', "Her grandfather's name", ["Her grandfather's name", "Her father's name", 'Her family name', 'Her town'],
          ['Le nom de son grand-père', 'Le nom de son père', 'Son nom de famille', 'Sa ville'])),
    (8, m(None, 'A new friend asks "Magacaa?" What does he want to know?', 'Un nouvel ami demande « Magacaa ? » Que veut-il savoir ?', 'Your name',
          ['Your name', 'Your age', 'Your town', 'Your price'], ['Ton nom', 'Ton âge', 'Ta ville', 'Ton prix'])),
    (12, m(None, 'Cabdi Cali Nuur and Hodan Cali Nuur share their father. Which name do they share?', "Cabdi Cali Nuur et Hodan Cali Nuur ont le même père. Quel nom ont-ils en commun ?", 'Cali Nuur', ['Cali Nuur', 'Hodan', 'Cabdi', 'Kow Luulyo'])),
    (16, m(None, 'Cabdi is short for an Arabic name, like Cabdullaahi. What does "Cabd" mean?', "Cabdi est la forme courte d'un nom arabe, comme Cabdullaahi. Que veut dire « Cabd » ?", 'Servant (of God)',
          ['Servant (of God)', 'King', 'Lion', 'Star'], ['Serviteur (de Dieu)', 'Roi', 'Lion', 'Étoile'],
          ex='Cabdullaahi = servant of God; many Somali names come from Arabic.', exf="Cabdullaahi = serviteur de Dieu ; beaucoup de prénoms somalis viennent de l'arabe.")),
    (19, ty(None, 'Type the word for "name".', 'Écris le mot pour « nom ».', 'Magac')),
])

A = 'so-k7b2-'
B2 = topic(A, [
    ('Mataan', 'Twin', 'Jumeau', None, None),
    ('Walaal', 'Sibling', 'Frère, sœur', None, None),
    ('Walaalkay', 'My brother', 'Mon frère', None, None),
    ('Xasan iyo Xuseen', 'Xasan and Xuseen (twin boys)', 'Xasan et Xuseen (jumeaux)', '"Xasan iyo Xuseen": twin boys are often named Xasan and Xuseen.', "« Xasan iyo Xuseen » : les jumeaux s'appellent souvent Xasan et Xuseen."),
    ('Ka weyn', 'Older than', 'Plus âgé que', None, None),
    ('Ilmo', 'Child', 'Enfant', None, None),
], [
    (1, m(None, 'Two babies are born together. What is a twin called?', 'Deux bébés naissent ensemble. Comment dit-on jumeau ?', 'Mataan', ['Mataan', 'Walaal', 'Ilmo', 'Martida'])),
    (5, m(None, 'Twin boys are born. Which names do families often give?', 'Des jumeaux naissent. Quels prénoms donne-t-on souvent ?', 'Xasan iyo Xuseen', ['Xasan iyo Xuseen', 'Hodan iyo Cabdi', 'Libaax iyo Waraabe', 'Magac iyo Aabbe'])),
    (9, m(None, 'Hodan is 14, Cabdi 12. To Hodan, Cabdi is her ...?', 'Hodan a 14 ans, Cabdi 12. Pour Hodan, Cabdi est son ... ?', 'Walaalkay', ['Walaalkay', 'Aabbe', 'Awoowe', 'Macallin'],
          ex='"Walaalkay" = my brother; "walaashay" = my sister.', exf="« Walaalkay » = mon frère ; « walaashay » = ma sœur.")),
    (13, m(None, 'Hodan is older than Cabdi. Which words?', 'Hodan est plus âgée que Cabdi. Quels mots ?', 'Ka weyn', ['Ka weyn', 'Ka yar', 'Mataan', 'Ilmo'])),
    (17, m(None, 'Xasan and his brother were born on the same day. They are ...?', 'Xasan et son frère sont nés le même jour. Ils sont ... ?', 'Mataan', ['Mataan', 'Awoowe', 'Aabbe', 'Martida'])),
])

A = 'so-k7b3-'
B3 = topic(A, [
    ('Magac bixin', 'Naming (giving the name)', 'Le baptême (donner le nom)', '"Magac bixin" = giving the name: the family gathers, prays and announces the baby\'s name.',
     "« Magac bixin » = donner le nom : la famille se réunit, prie et annonce le nom du bébé."),
    ('Dhallaan', 'Baby', 'Bébé', None, None),
    ('Qoys', 'Family', 'Famille', None, None),
    ('Qaraabo', 'Relatives', 'Parents, proches', None, None),
    ('Martida', 'The guests', 'Les invités', None, None),
    ('Hadiyad', 'Gift', 'Cadeau', None, None),
], [
    (1, m(None, "The family gathers, prays and tells everyone the baby's name. What is this called?", "La famille se réunit, prie et annonce à tous le nom du bébé. Comment ça s'appelle ?", 'Magac bixin',
          ['Magac bixin', 'Kow Luulyo', 'Suuqa', 'Safar'])),
    (5, m(None, 'The baby is named after Awoowe. Whose name does the baby carry?', 'Le bébé porte le nom d\'Awoowe. Le nom de qui porte-t-il ?', "Grandfather's", ["Grandfather's", "The teacher's", "The trader's", "The doctor's"],
          ['Celui du grand-père', "Celui de l'enseignant", 'Celui du commerçant', 'Celui du médecin'])),
    (9, act(None, 'Kolayga u qaad hooyada dhallaanka.', 'basket', 'woman', ['sit', 'water', 'come'], "Carry the basket of gifts to the baby's mother.", "Porte le panier de cadeaux à la mère du bébé.")),
    (13, m(None, 'What is "qoys"?', "Qu'est-ce que « qoys » ?", 'Family', ['Family', 'Water', 'Name', 'Baby'], ['Famille', 'Eau', 'Nom', 'Bébé'])),
    (17, act(None, 'Soo gal, fadhiiso.', 'sit', 'elder', ['stand', 'come', 'water'], 'Come in and sit.', "Entre et assieds-toi.")),
])

A = 'so-k7b4-'
B4 = topic(A, [
    ('Magacaygu waa', 'My name is', "Je m'appelle", None, None),
    ('Waan dhashay', 'I was born', 'Je suis né', None, None),
    ('Jimce ayaan dhashay', 'I was born on Friday', 'Je suis né un vendredi', None, None),
    ('Qaraabadayda', 'My relatives', 'Mes proches', None, None),
    ('Aabo', 'Dad, father', 'Papa, père', None, None),
    ('Hooyo', 'Mum, mother', 'Maman, mère', None, None),
], [
    (1, m(None, 'Xasan introduces himself. What does he say first?', "Xasan se présente. Que dit-il d'abord ?", 'Magacaygu waa Xasan', ['Magacaygu waa Xasan', 'Magacaa Xasan?', 'Xasan waa kuma?', 'Assalaamu calaykum Xasan'])),
    (5, m(None, 'Xasan: "Jimce ayaan dhashay." When was he born?', 'Xasan : « Jimce ayaan dhashay. » Quand est-il né ?', 'Friday', ['Friday', 'Monday', 'Sunday', 'Saturday'],
          ['Vendredi', 'Lundi', 'Dimanche', 'Samedi'])),
    (9, m(None, 'Cousins, aunts and uncles are all your ...?', 'Les cousins, tantes et oncles sont tous tes ... ?', 'Qaraabo', ['Qaraabo', 'Martida', 'Mataan', 'Mushtari'])),
    (13, m(None, 'Which word is "mother"?', 'Quel mot veut dire « mère » ?', 'Hooyo', ['Hooyo', 'Aabo', 'Awoowe', 'Walaal'])),
    (17, ty(None, 'Say you were born on Saturday.', 'Dis que tu es né un samedi.', 'Sabti ayaan dhashay')),
])

B5 = revision('so-k7b5-', [B1, B2, B3, B4])

B6 = day('so-k7b6-', [
    (1, m(None, "Hodan's aunt had two baby boys at once. What are they called?", "La tante de Hodan a eu deux garçons d'un coup. Comment s'appellent-ils ?", 'Xasan iyo Xuseen',
          ['Xasan iyo Xuseen', 'Hodan iyo Cabdi', 'Libaax iyo Waraabe', 'Magac iyo Aabbe'])),
    (4, act(None, 'Kolayga qaad.', 'basket', 'woman', ['sit', 'water', 'come'], 'Bring the basket of gifts.', "Apporte le panier de cadeaux.")),
    (7, act(None, 'Soo dhawoow! Fadhiiso.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit for the naming.', "Assieds-toi pour le baptême.")),
    (10, m(None, 'Awoowe gives the babies ...?', 'Awoowe donne aux bébés ... ?', 'Duco', ['Duco', 'Lacag', 'Durbaan', 'Mataan'])),
    (13, plates(None, 'Shan saxan i keen.', 5, 'woman', 'Five plates for the guests.', "Cinq assiettes pour les invités.")),
    (16, m(None, 'A guest asks your name. What do you say?', 'Un invité demande ton nom. Que dis-tu ?', 'Magacaygu waa ...', ['Magacaygu waa ...', 'Magacaa?', 'Waan dhashay', 'Hambalyo'])),
], [B1, B2, B3, B4])

B7 = boss('so-k7b7-',
          m(None, "The names test. Xasan's twin brother is called ...?", "L'épreuve des noms. Le jumeau de Xasan s'appelle ... ?", 'Xuseen',
            ['Xuseen', 'Cali', 'Nuur', 'Cabdi'], talk=talk('elder', 'Magaciisa?', False)),
          m(None, 'Awoowe: "Magacyadayada waad taqaannaa!" What does he say?', 'Awoowe : « Magacyadayada waad taqaannaa ! » Que dit-il ?', 'You know our names!',
            ['You know our names!', 'You forgot your name!', 'You are a twin!', 'Go home!'], ['Tu connais nos noms !', 'Tu as oublié ton nom !', 'Tu es un jumeau !', 'Rentre !'],
            talk=talk('elder', 'Magacyadayada waad taqaannaa!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('so-k7b-1', "Magac: your name, your father's, your grandfather's", 'Magac : ton nom, celui de ton père, de ton grand-père', B1),
      ('so-k7b-2', 'Mataan: twins and siblings', 'Mataan : jumeaux et frères et sœurs', B2),
      ('so-k7b-3', 'Magac bixin: naming a baby', 'Magac bixin : nommer un bébé', B3),
      ('so-k7b-4', 'Magacaygu waa: telling your name', 'Magacaygu waa : dire son nom', B4),
      ('so-k7b-5', 'Revision: the names chest', 'Révision : le coffre des noms', B5),
      ('so-k7b-6', 'A naming day', 'Un baptême', B6),
      ('so-k7b-7', 'The names test', "L'épreuve des noms", B7)]

# ══ Section 3: sheeko xariir, folk tales (Igbo: akụkọ ifo, Mbe and the feast in the sky, the moral, tell your own) ══
A = 'so-k7c1-'
C1 = topic(A, [
    ('Sheeko', 'Story', 'Histoire', None, None),
    ('Sheeko xariir', 'Folk tale', 'Conte', '"Sheeko xariir" = a folk tale. The teller calls "Sheeko sheeko!" and the listeners answer "Sheeko xariir!"',
     "« Sheeko xariir » = un conte. Le conteur lance « Sheeko sheeko ! » et le public répond « Sheeko xariir ! »"),
    ('Sheeko sheeko', 'A story, a story! (the opening call)', "Une histoire, une histoire ! (appel d'ouverture)", None, None),
    ('Libaax', 'Lion', 'Lion', None, None),
    ('Waraabe', 'Hyena', 'Hyène', '"Waraabe" = the hyena: greedy and foolish in the tales.', "« Waraabe » = l'hyène : gourmande et sotte dans les contes."),
    ('Dawaco', 'Fox, jackal', 'Renard, chacal', '"Dawaco" = the fox (or jackal): small but clever in the tales.', "« Dawaco » = le renard (ou chacal) : petit mais malin dans les contes."),
], [
    (1, m(None, 'At night Awoowe tells a tale. Who is the clever one in this tale?', 'Le soir Awoowe raconte un conte. Qui est le malin de ce conte ?', 'The fox',
          ['The fox', 'Cabdi', 'The hyena', 'Eedo Sahra'], ['Le renard', 'Cabdi', "L'hyène", 'Eedo Sahra'], talk=talk('elder', 'Sheeko dhegaysta!', False))),
    (4, act(None, 'Dhegayso! Fadhiiso.', 'sit', 'elder', ['stand', 'come', 'water'], 'Listen: sit down.', "Écoute : assieds-toi.")),
    (8, m(None, 'Awoowe starts: "Sheeko sheeko!" What do the listeners answer?', 'Awoowe commence : « Sheeko sheeko ! » Que répond le public ?', 'Sheeko xariir!',
          ['Sheeko xariir!', 'Hambalyo!', 'Waan dhergay!', 'Si fiican baad u samaysay!'], talk=talk('elder', 'Sheeko sheeko!', True, 'Sheeko xariir!'))),
    (12, m(None, 'Which animal is the king of the animals in the tale?', 'Quel animal est le roi des animaux dans le conte ?', 'Libaax',
           ['Libaax', 'Dawaco', 'Waraabe', 'Bakayle'])),
    (16, m(None, 'Who is greedy and foolish in the tales?', 'Qui est gourmand et sot dans les contes ?', 'The hyena', ['The hyena', 'The fox', 'Awoowe', 'Xasan'],
           ["L'hyène", 'Le renard', 'Awoowe', 'Xasan'])),
])

A = 'so-k7c2-'
C2 = topic(A, [
    ('Ugaarsi', 'Hunting', 'La chasse', None, None),
    ('Awr', 'Camel (male)', 'Chameau (mâle)', None, None),
    ('Qaybi', 'Share out, divide', 'Partage, divise', None, None),
    ('Siman', 'Equal', 'Égal', None, None),
    ('Boqor', 'King', 'Roi', None, None),
    ('Qayb', 'Share, part', 'Part', None, None),
], [
    (1, m(None, 'The lion, the hyena and the fox go hunting together and catch a fat camel. Who must share it out?', 'Le lion, l\'hyène et le renard chassent ensemble et attrapent un gros chameau. Qui doit le partager ?', 'The lion asks the hyena',
          ['The lion asks the hyena', 'The fox eats it alone', 'They sell it', 'They let it go'], ["Le lion le demande à l'hyène", 'Le renard le mange seul', 'Ils le vendent', 'Ils le relâchent'],
          talk=talk('elder', 'Libaaxii wuxuu yiri, waraabe, qaybi!', False))),
    (5, m(None, 'The hyena cuts the camel into equal parts: one for each. How are the parts?', "L'hyène coupe le chameau en parts égales : une pour chacun. Comment sont les parts ?", 'Siman',
          ['Siman', 'Weyn', 'Yar', 'Qaali'], ex='"Siman" = equal: the hyena gives the king the same as everyone.', exf="« Siman » = égal : l'hyène donne au roi la même chose qu'à tous.")),
    (9, road(None, 'Libaaxu wuxuu u socdaa xagga awrka, toos u soco!', 'straight', 'The lion walks to the camel: straight down the road!', "Le lion va vers le chameau : tout droit sur la route !")),
    (13, m(None, 'The lion is angry: the king gets only one share? What does he do to the hyena?', "Le lion est fâché : le roi n'a qu'une part ? Que fait-il à l'hyène ?", 'He strikes him',
           ['He strikes him', 'He thanks him', 'He gives him the camel', 'He sings to him'], ['Il le frappe', 'Il le remercie', 'Il lui donne le chameau', 'Il lui chante'])),
    (17, m(None, 'In the tale, who is the "boqor" (king) of the animals?', 'Dans le conte, qui est le « boqor » (roi) des animaux ?', 'Libaax', ['Libaax', 'Waraabe', 'Dawaco', 'Awr'])),
])

A = 'so-k7c3-'
C3 = topic(A, [
    ('Caqli', 'Wisdom, good sense', 'Sagesse, bon sens', None, None),
    ('Xoog', 'Strength, force', 'Force', None, None),
    ('Cadaalad', 'Justice, fairness', 'Justice', None, None),
    ('Yaa ku baray?', 'Who taught you?', "Qui t'a appris ?", None, None),
    ('Baray', 'Taught', 'A appris', None, None),
    ('Madaxa waraabaha', "The hyena's head", "La tête de l'hyène", '"Madaxa waraabaha" = the hyena\'s head: the fox learned from what happened to the hyena.', "« Madaxa waraabaha » = la tête de l'hyène : le renard a appris de ce qui est arrivé à l'hyène."),
], [
    (1, m(None, 'Now the lion asks the fox to share. The fox gives almost all of it to the lion. The lion: "Yaa ku baray?" What does he ask?', 'Le lion demande au renard de partager. Le renard donne presque tout au lion. Le lion : « Yaa ku baray ? » Que demande-t-il ?', 'Who taught you?',
          ['Who taught you?', 'Are you hungry?', 'Where is the camel?', 'What is your name?'], ["Qui t'a appris ?", 'As-tu faim ?', 'Où est le chameau ?', "Comment t'appelles-tu ?"],
          talk=talk('elder', 'Yaa ku baray?', False, 'Madaxa waraabaha!'))),
    (5, m(None, 'The fox answers "Madaxa waraabaha." What taught him?', 'Le renard répond « Madaxa waraabaha. » Qui lui a appris ?', "What happened to the hyena",
          ['What happened to the hyena', 'His teacher', 'His mother', 'A book'], ["Ce qui est arrivé à l'hyène", 'Son enseignant', 'Sa mère', 'Un livre'])),
    (9, m(None, 'The fox is small, but he saves himself with ...?', 'Le renard est petit, mais il se sauve avec ... ?', 'Caqli', ['Caqli', 'Xoog', 'Durbaan', 'Awr'])),
    (13, m(None, 'The lion takes everything because he is strong. What does the tale say about power?', 'Le lion prend tout parce qu\'il est fort. Que dit le conte du pouvoir ?', 'The strong often take more than is fair',
           ['The strong often take more than is fair', 'Hyenas are fast', 'Camels are bad', 'Never go hunting'],
           ['Les forts prennent souvent plus que leur juste part', 'Les hyènes sont rapides', 'Les chameaux sont méchants', "N'allez jamais chasser"],
           ex='Somalis tell this tale about power and fairness (cadaalad): watch and learn, like the fox.', exf="Les Somalis racontent ce conte sur le pouvoir et la justice (cadaalad) : observe et apprends, comme le renard.")),
    (17, ty(None, 'Type the Somali word for "wisdom".', 'Écris le mot somali pour « sagesse ».', 'Caqli')),
])

A = 'so-k7c4-'
C4 = topic(A, [
    ('Sheekadii waa dhammaatay', 'The story is over', "L'histoire est finie", None, None),
    ('Waa macaan tahay', 'It is sweet, it is lovely', "C'est doux, c'est bon", None, None),
    ('Noo sheeg', 'Tell us', 'Raconte-nous', None, None),
    ('Sheeg', 'Tell', 'Dis, raconte', None, None),
    ('Kadib', 'Then, after', 'Ensuite, après', None, None),
    ('Mar kale', 'Again', 'Encore', None, None),
], [
    (1, m(None, 'Awoowe ends: "Sheekadii waa dhammaatay." What does he say?', 'Awoowe finit : « Sheekadii waa dhammaatay. » Que dit-il ?', 'The story is over',
          ['The story is over', 'Go to sleep now', 'Pay for the story', 'Forget the story'], ["L'histoire est finie", 'Dormez maintenant', "Payez l'histoire", "Oubliez l'histoire"],
          talk=talk('elder', 'Sheekadii waa dhammaatay!', True))),
    (5, m(None, 'The children loved it: "Mar kale! Mar kale!" What do they want?', 'Les enfants ont adoré : « Mar kale ! Mar kale ! » Que veulent-ils ?', 'Again!', ['Again!', 'Food!', 'Sleep!', 'Quiet!'],
          ['Encore !', 'À manger !', 'Dormir !', 'Silence !'])),
    (9, m(None, 'Awoowe: "Hadda adigu, sheeko noo sheeg!" What should you do?', 'Awoowe : « Hadda adigu, sheeko noo sheeg ! » Que dois-tu faire ?', 'Tell your own story', ['Tell your own story', 'Go home', 'Eat', 'Dance'],
          ['Raconter ton histoire', 'Rentrer', 'Manger', 'Danser'])),
    (13, m(None, 'How do you start your own tale?', 'Comment commences-tu ton conte ?', 'Sheeko sheeko!', ['Sheeko sheeko!', 'Sheekadii waa dhammaatay', 'Hambalyo', 'Habeen wanaagsan'])),
    (17, act(None, 'Sheekadaadu waa macaan tahay! Ciyaar!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Your story was great: dance!', "Ton histoire était super : danse !")),
])

C5 = revision('so-k7c5-', [C1, C2, C3, C4])

C6 = day('so-k7c6-', [
    (1, m(None, 'After the feast, everyone sits in the yard. Awoowe: "Dhegaysta!" What comes?', 'Après la fête, tout le monde est dans la cour. Awoowe : « Dhegaysta ! » Que vient-il ?', 'A story',
          ['A story', 'A meal', 'A drum', 'A test'], ['Une histoire', 'Un repas', 'Un tambour', 'Une épreuve'])),
    (4, act(None, 'Dhegayso! Fadhiiso.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit for the story.', "Assieds-toi pour l'histoire.")),
    (7, m(None, 'Awoowe opens the tale. What does he say?', 'Awoowe ouvre le conte. Que dit-il ?', 'Sheeko sheeko!', ['Sheeko sheeko!', 'Sheekadii waa dhammaatay', 'Si fiican baad u samaysay', 'Halkan ayaan ka degayaa'])),
    (10, m(None, 'In the tale, why does the lion strike the hyena?', 'Dans le conte, pourquoi le lion frappe-t-il l\'hyène ?', 'The hyena gave the king only an equal share',
           ['The hyena gave the king only an equal share', 'The hyena ate the camel', 'The hyena sang badly', 'The hyena was late'],
           ["L'hyène n'a donné au roi qu'une part égale", "L'hyène a mangé le chameau", "L'hyène a mal chanté", "L'hyène était en retard"])),
    (13, act(None, 'Kolayga qaad, martida u gee.', 'basket', 'woman', ['sit', 'water', 'come'], 'Carry the basket to the guests.', "Porte le panier aux invités.")),
    (16, m(None, 'Awoowe closes the tale. What does he say?', 'Awoowe termine le conte. Que dit-il ?', 'Sheekadii waa dhammaatay', ['Sheekadii waa dhammaatay', 'Sheeko sheeko', 'Noo sheeg', 'Dhegayso'])),
], [C1, C2, C3, C4])

C7 = boss('so-k7c7-',
          m(None, 'The tale test. Who taught the fox to give the lion the biggest share?', "L'épreuve des contes. Qui a appris au renard à donner la plus grosse part au lion ?", "The hyena's head (what happened to the hyena)",
            ["The hyena's head (what happened to the hyena)", 'The camel', 'His teacher', 'The king'],
            ["La tête de l'hyène (ce qui est arrivé à l'hyène)", 'Le chameau', 'Son enseignant', 'Le roi'],
            talk=talk('elder', 'Yaa dawacada baray?', False)),
          m(None, 'Awoowe: "Sheekada waad taqaannaa!" What does he say?', 'Awoowe : « Sheekada waad taqaannaa ! » Que dit-il ?', 'You know the story!',
            ['You know the story!', 'You are a fox!', 'You are a drummer!', 'You are a cook!'], ["Tu connais l'histoire !", 'Tu es un renard !', 'Tu es un tambourineur !', 'Tu es un cuisinier !'],
            talk=talk('elder', 'Sheekada waad taqaannaa!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('so-k7c-1', 'Sheeko sheeko! Opening a tale', 'Sheeko sheeko ! Ouvrir un conte', C1),
      ('so-k7c-2', 'The lion, the hyena and the camel', "Le lion, l'hyène et le chameau", C2),
      ('so-k7c-3', 'Madaxa waraabaha: the moral', 'Madaxa waraabaha : la morale', C3),
      ('so-k7c-4', 'Sheekadii waa dhammaatay: closing and telling your own', 'Sheekadii waa dhammaatay : finir et raconter la tienne', C4),
      ('so-k7c-5', 'Revision: the tales chest', 'Révision : le coffre des contes', C5),
      ('so-k7c-6', 'Tales in the yard', 'Contes dans la cour', C6),
      ('so-k7c-7', 'The tale test', "L'épreuve des contes", C7)]

if __name__ == '__main__':
    lk.write(START, END, 7, {1: S1, 2: S2, 3: S3})
    # the old filler lessons the new course replaces (12/16)
    lk.drop_old(['so-vocab-1-1', 'so-vocab-1-2', 'so-vocab-1-3', 'so-vocab-1-4', 'so-vocab-1-5',
                 'so-s2-1', 'so-s2-2', 'so-s2-3', 'so-s2-4', 'so-s2-5', 'so-s2-6', 'so-s2-7'])
