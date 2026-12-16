"""Shona stage 7, Rusununguko (Independence Day, 18 April): 3 sections x 7 lessons (12/14, notes/shona-plan.md).
Mirrors IGBO stage 7 lesson for lesson (same slots as lingala_stage7.py):
  1 The festival (Rusununguko: the flag goes up, Farai's ngoma, mbira + hosho + the Jerusarema dance,
    Mutambo wakanaka -> Nemiwo, the feast: sadza nenyama; final title Nyanzvi yeChiShona)
  2 Shona names (names that are words: Rufaro, Tatenda, Chipo, Nyasha, Rudo; twins mapatya, mutupo totems,
    the naming day, telling your name and birth day)
  3 Ngano: folk tales (Paivapo! -> Dzepfunde!, Tsuro the hare and Gudo the baboon: the meal up the tree and the
    washed hands, the moral, closing and telling your own)
Run AFTER shona_stage6.py:  python art/lessons/shona_stage7.py      Every line needs native review."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


lk, l3, l4, l6 = load('lk', 'shona_kit.py'), load('l3', 'shona_stage3.py'), load('l4', 'shona_stage4.py'), load('l6', 'shona_stage6.py')
m, ty, talk, road, act, room, WHO = lk.m, lk.ty, lk.talk, lk.road, lk.act, lk.room, lk.WHO
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
cook, cloth, plates, kput = l3.cook, l4.cloth, l6.plates, l6.kput
START, END = '  // >>> stage-7 (art/lessons/shona_stage7.py)', '  // <<< stage-7'

# ══ Section 1: the festival (Igbo: Iri Ji, music and dance, masquerades, wishes, revision, festival day, final test) ══
A = 'sn-k7a1-'
A1 = topic(A, [
    ('Rusununguko', 'Independence, freedom', 'Indépendance, liberté', '"Rusununguko" = independence: Zimbabwe became independent on 18 April 1980, and the day is a big festival.',
     "« Rusununguko » = l'indépendance : le Zimbabwe est indépendant depuis le 18 avril 1980, et ce jour est une grande fête."),
    ('Mutambo', 'Festival, celebration', 'Fête, célébration', None, None),
    ('Mureza', 'Flag', 'Drapeau', None, None),
    ('Nyika', 'Country, nation', 'Pays, nation', None, None),
    ('Mutungamiri', 'Leader', 'Dirigeant', None, None),
    ('Mutsetse', 'Line, row (of a parade)', 'Rang, file (du défilé)', None, None),
], [
    (1, m(None, 'Every 18 April the whole country has a big festival. What does it celebrate?', 'Chaque 18 avril tout le pays fait une grande fête. Que célèbre-t-on ?', 'Rusununguko',
          ['Rusununguko', 'Musika', 'Chikoro', 'Chipatara'], talk=talk('elder', 'Nhasi mutambo weRusununguko!', True, 'Zvakanaka!'))),
    (4, act(None, 'Mauya! Garai pasi nesu.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sekuru welcomes you to the festival: sit with us.', "Sekuru t'accueille à la fête : assieds-toi avec nous.")),
    (8, m(None, 'Green, yellow, red and black stripes, a white triangle with a bird. What is it?', "Des bandes vertes, jaunes, rouges et noires, un triangle blanc avec un oiseau. Qu'est-ce que c'est ?", 'Mureza',
          ['Mureza', 'Zambia', 'Ngoma', 'Rambi'], ex='"Mureza wenyika" = the national flag. The bird is the Zimbabwe Bird from Great Zimbabwe.',
          exf="« Mureza wenyika » = le drapeau national. L'oiseau est l'oiseau du Grand Zimbabwe.")),
    (12, m(None, '"Nyika" means ...?', '« Nyika » veut dire ... ?', 'Country', ['Country', 'Flag', 'Drum', 'Market'], ['Pays', 'Drapeau', 'Tambour', 'Marché'])),
    (16, act(None, 'Simukai! Mureza uri kukwira!', 'stand', 'elder', ['sit', 'come', 'dance'], '"Mureza uri kukwira" = the flag is going up: stand.', "« Mureza uri kukwira » = le drapeau monte : lève-toi.", seated=True)),
    (19, m(None, 'Everyone wears their best cloth. Which one?', 'Tout le monde porte son plus beau tissu. Lequel ?', 'Zambia', ['Zambia', 'Sadza', 'Sipo', 'Kapu'])),
])

A = 'sn-k7a2-'
A2 = topic(A, [
    ('Mbira', 'Thumb piano', 'Piano à pouces', '"Mbira" = metal keys on a wooden board, played with the thumbs: the sound of Shona music.',
     "« Mbira » = des lames de métal sur une planche, jouées avec les pouces : le son de la musique shona."),
    ('Hosho', 'Shakers', 'Hochets (maracas)', '"Hosho" = gourd shakers that keep the beat with the mbira.', "« Hosho » = des calebasses qui gardent le rythme avec la mbira."),
    ('Jerusarema', 'Jerusarema dance', 'Danse jerusarema', '"Jerusarema" = a Shona drum dance on the UNESCO heritage list since 2005.', "« Jerusarema » = une danse shona au tambour, au patrimoine de l'UNESCO depuis 2005."),
    ('Ridza ngoma', 'Play the drum', 'Joue du tambour', None, None),
    ('Imba', 'Sing', 'Chante', None, None),
    ('Ombera maoko', 'Clap your hands', 'Tape des mains', None, None),
], [
    (1, m(None, 'Which Shona drum dance is on the UNESCO heritage list?', "Quelle danse shona au tambour est au patrimoine de l'UNESCO ?", 'Jerusarema',
          ['Jerusarema', 'Mbira', 'Hosho', 'Ngano'])),
    (4, act(None, 'Tamba! Tamba nesu!', 'dance', 'obinna', ['sit', 'left', 'right'], '"Tamba nesu" = dance with us.', "« Tamba nesu » = danse avec nous.")),
    (8, m(None, 'Metal keys on a wooden board, played with the thumbs, is ...?', 'Des lames de métal sur une planche, jouées avec les pouces, c\'est ... ?', 'Mbira', ['Mbira', 'Hosho', 'Ngoma', 'Mureza'])),
    (12, act(None, 'Enda kurudyi, Farai ari kuridza ngoma!', 'right', 'obinna', ['sit', 'left', 'dance'], 'Go right, Farai is drumming.', "Va à droite, Farai joue du tambour.")),
    (16, act(None, 'Ngatiimbe! Garai pasi.', 'sit', 'elder', ['stand', 'come', 'water'], '"Ngatiimbe" = let us sing: sit down for the song.', "« Ngatiimbe » = chantons : assieds-toi pour le chant.")),
    (19, ty(None, 'Say "play the drum".', 'Dis « joue du tambour ».', 'Ridza ngoma')),
])

A = 'sn-k7a3-'
A3 = topic(A, [
    ('Mutambo wakanaka', 'Happy festival', 'Bonne fête', None, None),
    ('Nemiwo', 'To you too', 'À vous aussi', '"Nemiwo" = and to you too (polite): "Mutambo wakanaka!" "Nemiwo!"', "« Nemiwo » = à vous aussi (poli) : « Mutambo wakanaka ! » « Nemiwo ! »"),
    ('Wagona', 'Well done', 'Bravo', None, None),
    ('Ngatiombere', "Let's clap", 'Applaudissons', None, None),
    ('Mufaro', 'Joy', 'Joie', None, None),
    ('Ropafadzo', 'Blessing', 'Bénédiction', None, None),
], [
    (1, m(None, 'Sekuru greets you on the festival day: "Mutambo wakanaka!" What do you answer?', 'Sekuru te salue le jour de fête : « Mutambo wakanaka ! » Que réponds-tu ?', 'Nemiwo',
          ['Nemiwo', 'Makorokoto', 'Murare zvakanaka', 'Rwendo rwakanaka'], talk=talk('elder', 'Mutambo wakanaka!', True, 'Nemiwo!'))),
    (5, act(None, 'Wagona! Huya pano!', 'come', 'obinna', ['sit', 'left', 'right'], 'Farai drummed well: come and congratulate him.', "Farai a bien joué : viens le féliciter.")),
    (9, m(None, "Farai's drumming was great. What does everyone do?", 'Farai a très bien joué. Que fait tout le monde ?', 'Ngatiombere!', ['Ngatiombere!', 'Ndichaburuka pano!', 'Ndimirire!', 'Ndaguta!'])),
    (13, m(None, 'Sekuru: "Mwari vakuropafadze!" What does he give you?', 'Sekuru : « Mwari vakuropafadze ! » Que te donne-t-il ?', 'A blessing', ['A blessing', 'Money', 'A drum', 'Food'],
           ['Une bénédiction', "De l'argent", 'Un tambour', 'De la nourriture'])),
    (17, ty(None, 'Wish everyone a happy festival.', 'Souhaite une bonne fête à tous.', 'Mutambo wakanaka')),
])

A = 'sn-k7a4-'
A4 = topic(A, [
    ('Sadza nenyama', 'Sadza with meat', 'Sadza avec de la viande', '"Sadza nenyama" = sadza with meat stew: the feast plate on a big day.', "« Sadza nenyama » = du sadza avec un ragoût de viande : l'assiette de fête des grands jours."),
    ('Nyama', 'Meat', 'Viande', None, None),
    ('Hove', 'Fish', 'Poisson', None, None),
    ('Huku', 'Chicken', 'Poulet', None, None),
    ('Zvinwiwa', 'Drinks', 'Boissons', None, None),
    ('Tose', 'All of us', 'Nous tous', None, None),
], [
    (1, m(None, 'The feast plate: sadza with meat stew. What is it?', "L'assiette de fête : du sadza avec un ragoût de viande. Qu'est-ce ?", 'Sadza nenyama',
          ['Sadza nenyama', 'Mupunga une dovi', 'Muriwo', 'Chingwa'])),
    (5, kput(None, 'Isa huni mumoto, tiri kubika nyama.', 'wood', 'fire', 'woman', [('wood', 'pot'), ('salt', 'fire'), ('plate', 'table')], 'Wood on the fire for the meat.', "Du bois dans le feu pour la viande.")),
    (9, plates(None, 'Tose tiri kuuya! Huya nendiro sere.', 8, 'woman', 'Everyone is coming: eight plates ("sere" = eight).', "Tout le monde vient : huit assiettes (« sere » = huit).")),
    (13, cook(None, 'Sadza nenyama zvaibva. Huya nazvo.', 'food', 'woman', ['plate', 'wood', 'pepper'], 'Bring the sadza and meat.', "Apporte le sadza et la viande.")),
    (17, cook(None, 'Huyai tidye! Tose!', 'eat', 'woman', ['sit', 'stand', 'water'], 'The feast: all of us, come and eat!', "Le festin : nous tous, venez manger !")),
])

A5 = revision('sn-k7a5-', [A1, A2, A3, A4])

A6 = day('sn-k7a6-', [
    (1, m(None, 'Rusununguko morning. Rufaro greets you. What does she say?', 'Le matin de Rusununguko. Rufaro te salue. Que dit-elle ?', 'Mutambo wakanaka!',
          ['Mutambo wakanaka!', 'Murare zvakanaka!', 'Ndichaburuka pano!', 'Deredza mutengo!'],
          talk=talk('woman', 'Mutambo wakanaka!', True, 'Nemiwo!'))),
    (4, cloth(None, 'Ndipe zambia, nhasi mutambo!', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], 'The zambia for the festival.', "Le zambia pour la fête.")),
    (7, act(None, 'Simukai! Mureza uri kukwira!', 'stand', 'elder', ['sit', 'come', 'dance'], 'Stand, the flag is going up.', "Lève-toi, le drapeau monte.", seated=True)),
    (10, act(None, 'Tamba Jerusarema!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Dance with Farai.', "Danse avec Farai.")),
    (13, plates(None, 'Huya nendiro nhanhatu.', 6, 'woman', 'Six plates for the feast.', "Six assiettes pour le festin.")),
    (16, m(None, 'Farai stops drumming. What do you shout?', 'Farai arrête de jouer. Que cries-tu ?', 'Wagona!', ['Wagona!', 'Ndaguta!', 'Ndimirire!', 'Handizivi!'])),
], [A1, A2, A3, A4])

A7 = boss('sn-k7a7-',
          m(None, 'The final test. Sekuru greets you: "Mutambo wakanaka!" The right answer?', "L'épreuve finale. Sekuru te salue : « Mutambo wakanaka ! » La bonne réponse ?", 'Nemiwo',
            ['Nemiwo', 'Makorokoto', 'Hapana basa', 'Wagona'], talk=talk('elder', 'Mutambo wakanaka, mwana wangu!', True)),
          m(None, 'Sekuru stands: "Wava nyanzvi yeChiShona!" What are you now?', 'Sekuru se lève : « Wava nyanzvi yeChiShona ! » Que es-tu maintenant ?', 'A master of Shona',
            ['A master of Shona', 'A visitor', 'A trader', 'A drummer'], ['Un maître du shona', 'Un visiteur', 'Un commerçant', 'Un tambourineur'],
            ex='"Nyanzvi yeChiShona" = master of Shona: the highest title!', exf="« Nyanzvi yeChiShona » = maître du shona : le plus haut titre !",
            talk=talk('elder', 'Wava nyanzvi yeChiShona!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('sn-k7a-1', 'Rusununguko: the festival', 'Rusununguko : la fête', A1),
      ('sn-k7a-2', 'Mbira, hosho, ngoma: music and dance', 'Mbira, hosho, ngoma : musique et danse', A2),
      ('sn-k7a-3', 'Mutambo wakanaka! Festival wishes', 'Mutambo wakanaka ! Les vœux de fête', A3),
      ('sn-k7a-4', 'Sadza nenyama: the feast', 'Sadza nenyama : le festin', A4),
      ('sn-k7a-5', 'Revision: the festival chest', 'Révision : le coffre de la fête', A5),
      ('sn-k7a-6', 'Rusununguko day', 'Le jour de Rusununguko', A6),
      ('sn-k7a-7', 'The final test', "L'épreuve finale", A7)]

# ══ Section 2: Shona names (Igbo: Chi names, family, blessing, market-day names, naming day) ══
A = 'sn-k7b1-'
B1 = topic(A, [
    ('Tatenda', 'We thank (a name)', 'Nous remercions (un prénom)', None, None),
    ('Chipo', 'Gift (a name)', 'Cadeau (un prénom)', None, None),
    ('Nyasha', 'Grace (a name)', 'Grâce (un prénom)', None, None),
    ('Rudo', 'Love (a name)', 'Amour (un prénom)', None, None),
    ('Rufaro', 'Happiness (a name)', 'Bonheur (un prénom)', None, None),
    ('Zita', 'Name', 'Nom', None, None),
], [
    (1, m(None, 'Many Shona names are words with a meaning. What does the name Tatenda mean?', 'Beaucoup de prénoms shona sont des mots. Que veut dire le prénom Tatenda ?', 'We thank',
          ['We thank', 'Love', 'Grace', 'Gift'], ['Nous remercions', 'Amour', 'Grâce', 'Cadeau'])),
    (4, m(None, 'Our Rufaro has a name that means ...?', 'Le prénom de notre Rufaro veut dire ... ?', 'Happiness', ['Happiness', 'Gift', 'Grace', 'Night'], ['Bonheur', 'Cadeau', 'Grâce', 'Nuit'])),
    (8, m(None, 'A baby came after a long wait and the parents are thankful. Which name fits best?', 'Un bébé est arrivé après une longue attente et les parents remercient. Quel prénom convient le mieux ?', 'Tatenda',
          ['Tatenda', 'Rudo', 'Nyasha', 'Hove'], ex='"Tatenda" = we thank: the parents thank God for the child.', exf="« Tatenda » = nous remercions : les parents remercient Dieu pour l'enfant.")),
    (12, m(None, 'The name Rudo means ...?', 'Le prénom Rudo veut dire ... ?', 'Love', ['Love', 'Grace', 'Gift', 'Strength'], ['Amour', 'Grâce', 'Cadeau', 'Force'])),
    (16, m(None, 'A child is a gift from God. Which name fits?', "Un enfant est un cadeau de Dieu. Quel prénom convient ?", 'Chipo', ['Chipo', 'Zita', 'Moto', 'Gudo'])),
    (19, ty(None, 'Type the name that means "grace".', 'Écris le prénom qui veut dire « grâce ».', 'Nyasha')),
])

A = 'sn-k7b2-'
B2 = topic(A, [
    ('Mapatya', 'Twins', 'Jumeaux', None, None),
    ('Mukoma', 'Older sibling', 'Aîné(e)', None, None),
    ('Munin\'ina', 'Younger sibling', 'Cadet(te)', None, None),
    ('Mutupo', 'Clan totem', 'Totem du clan', '"Mutupo" = the clan totem, an animal or a body part (Shumba = lion, Moyo = heart, Soko = monkey). People greet each other by it.',
     "« Mutupo » = le totem du clan, un animal ou une partie du corps (Shumba = lion, Moyo = cœur, Soko = singe). On se salue par lui."),
    ('Shumba', 'Lion (a totem)', 'Lion (un totem)', None, None),
    ('Zita rako ndiani?', 'What is your name?', "Comment tu t'appelles ?", None, None),
], [
    (1, m(None, 'Two babies are born together. What are twins called?', 'Deux bébés naissent ensemble. Comment dit-on jumeaux ?', 'Mapatya', ['Mapatya', 'Hama', 'Vasekuru', 'Vaenzi'])),
    (5, m(None, "Sekuru's family totem is the lion. What is his mutupo?", 'Le totem de la famille de Sekuru est le lion. Quel est son mutupo ?', 'Shumba', ['Shumba', 'Gudo', 'Tsuro', 'Huku'])),
    (9, m(None, 'Rufaro is 14, Tinashe 12. Tinashe is her ...?', 'Rufaro a 14 ans, Tinashe 12. Tinashe est son ... ?', "Munin'ina", ["Munin'ina", 'Mukoma', 'Sekuru', 'Baba'])),
    (13, m(None, 'Rufaro: "Zita rako ndiani?" What does she ask?', 'Rufaro : « Zita rako ndiani ? » Que demande-t-elle ?', 'What is your name?',
           ['What is your name?', 'How old are you?', 'Where do you live?', 'When were you born?'], ["Comment tu t'appelles ?", 'Quel âge as-tu ?', 'Où habites-tu ?', 'Quand es-tu né ?'])),
    (17, m(None, 'What is a mutupo?', "Qu'est-ce qu'un mutupo ?", 'A clan totem', ['A clan totem', 'A drum', 'A dish', 'A cloth'], ['Un totem du clan', 'Un tambour', 'Un plat', 'Un tissu'])),
])

A = 'sn-k7b3-'
B3 = topic(A, [
    ('Kupa zita', 'To give a name', 'Donner un nom', '"Kupa zita" = to give a name: the family meets and the baby gets its name.', "« Kupa zita » = donner un nom : la famille se réunit et le bébé reçoit son nom."),
    ('Mucheche', 'Baby', 'Bébé', None, None),
    ('Zvipo', 'Gifts', 'Cadeaux', None, None),
    ('Mhuri', 'Family', 'Famille', None, None),
    ('Ropafadzo', 'Blessing', 'Bénédiction', None, None),
    ('Hama', 'Relatives', 'Les proches', None, None),
], [
    (1, m(None, 'The family gathers to give the baby its name. What is this called?', 'La famille se réunit pour donner son nom au bébé. Comment ça s\'appelle ?', 'Kupa zita',
          ['Kupa zita', 'Rusununguko', 'Musika', 'Rwendo'])),
    (5, m(None, 'Sekuru holds the baby: "Mwari vakuropafadze, mucheche." What does he give?', 'Sekuru tient le bébé : « Mwari vakuropafadze, mucheche. » Que donne-t-il ?', 'A blessing',
          ['A blessing', 'A name tag', 'Money', 'A drum'], ['Une bénédiction', 'Une étiquette', "De l'argent", 'Un tambour'])),
    (9, act(None, 'Takura tswanda yezvipo zvamai vemucheche.', 'basket', 'woman', ['sit', 'water', 'come'], "Carry the basket of gifts for the baby's mother.", "Porte le panier de cadeaux pour la mère du bébé.")),
    (13, m(None, 'What is "mhuri"?', "Qu'est-ce que « mhuri » ?", 'Family', ['Family', 'Water', 'Name', 'Baby'], ['Famille', 'Eau', 'Nom', 'Bébé'])),
    (17, act(None, 'Pinda, garai pasi.', 'sit', 'elder', ['stand', 'come', 'water'], 'Come in and sit.', "Entre et assieds-toi.")),
])

A = 'sn-k7b4-'
B4 = topic(A, [
    ('Zita rangu ndi', 'My name is', "Je m'appelle", None, None),
    ('Ndakazvarwa', 'I was born', 'Je suis né', None, None),
    ('Ndakazvarwa neChishanu', 'I was born on Friday', 'Je suis né un vendredi', None, None),
    ('Hama dzangu', 'My relatives', 'Mes proches', None, None),
    ('Baba', 'Father', 'Père', None, None),
    ('Amai', 'Mother', 'Mère', None, None),
], [
    (1, m(None, 'Farai introduces himself. What does he say first?', "Farai se présente. Que dit-il d'abord ?", 'Zita rangu ndiFarai', ['Zita rangu ndiFarai', 'Zita rako ndiFarai', 'Farai ndiani', 'Mhoro Farai'])),
    (5, m(None, 'Farai: "Ndakazvarwa neChishanu." When was he born?', 'Farai : « Ndakazvarwa neChishanu. » Quand est-il né ?', 'Friday', ['Friday', 'Monday', 'Sunday', 'Saturday'],
          ['Vendredi', 'Lundi', 'Dimanche', 'Samedi'])),
    (9, m(None, 'Cousins, aunts and uncles are all your ...?', 'Les cousins, tantes et oncles sont tous tes ... ?', 'Hama', ['Hama', 'Vaenzi', 'Mapatya', 'Zvipo'])),
    (13, m(None, 'Which word is "father"?', 'Quel mot veut dire « père » ?', 'Baba', ['Baba', 'Amai', 'Sekuru', 'Mukoma'])),
    (17, ty(None, 'Say you were born on Saturday.', 'Dis que tu es né un samedi.', 'Ndakazvarwa neMugovera')),
])

B5 = revision('sn-k7b5-', [B1, B2, B3, B4])

B6 = day('sn-k7b6-', [
    (1, m(None, "Rufaro's aunt had two babies at once. What are they?", "La tante de Rufaro a eu deux bébés d'un coup. Que sont-ils ?", 'Mapatya',
          ['Mapatya', 'Hama', 'Zvipo', 'Vaenzi'])),
    (4, act(None, 'Takura tswanda yezvipo.', 'basket', 'woman', ['sit', 'water', 'come'], 'Bring the basket of gifts.', "Apporte le panier de cadeaux.")),
    (7, act(None, 'Mauya! Garai pasi.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit for the naming party.', "Assieds-toi pour la fête du nom.")),
    (10, m(None, 'Sekuru gives the babies ...?', 'Sekuru donne aux bébés ... ?', 'Ropafadzo', ['Ropafadzo', 'Mari', 'Ngoma', 'Mapatya'])),
    (13, plates(None, 'Huya nendiro shanu.', 5, 'woman', 'Five plates for the guests.', "Cinq assiettes pour les invités.")),
    (16, m(None, 'A guest asks your name. What do you say?', 'Un invité demande ton nom. Que dis-tu ?', 'Zita rangu ndi ...', ['Zita rangu ndi ...', 'Zita rako ndiani?', 'Ndakazvarwa', 'Mutambo wakanaka'])),
], [B1, B2, B3, B4])

B7 = boss('sn-k7b7-',
          m(None, 'The names test. A girl is named for the grace her parents felt. Her name?', "L'épreuve des noms. Une fille porte le nom de la grâce que ses parents ont reçue. Son prénom ?", 'Nyasha',
            ['Nyasha', 'Chipo', 'Rudo', 'Tatenda'], talk=talk('elder', 'Zita rake ndiani?', False)),
          m(None, 'Sekuru: "Unoziva mazita edu!" What does he say?', 'Sekuru : « Unoziva mazita edu ! » Que dit-il ?', 'You know our names!',
            ['You know our names!', 'You forgot your name!', 'You are a twin!', 'Go home!'], ['Tu connais nos prénoms !', 'Tu as oublié ton nom !', 'Tu es un jumeau !', 'Rentre !'],
            talk=talk('elder', 'Unoziva mazita edu!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('sn-k7b-1', 'Tatenda, Rudo: names with meanings', 'Tatenda, Rudo : des prénoms qui ont un sens', B1),
      ('sn-k7b-2', 'Mapatya and mutupo: twins and totems', 'Mapatya et mutupo : jumeaux et totems', B2),
      ('sn-k7b-3', 'Kupa zita: the naming day', 'Kupa zita : le jour du nom', B3),
      ('sn-k7b-4', 'Zita rangu: telling your name', 'Zita rangu : dire son nom', B4),
      ('sn-k7b-5', 'Revision: the names chest', 'Révision : le coffre des noms', B5),
      ('sn-k7b-6', 'A naming party', 'Une fête du nom', B6),
      ('sn-k7b-7', 'The names test', "L'épreuve des noms", B7)]

# ══ Section 3: ngano, folk tales (Igbo: akụkọ ifo, Mbe and the feast in the sky, the moral, tell your own) ══
A = 'sn-k7c1-'
C1 = topic(A, [
    ('Ngano', 'A folk tale', 'Un conte', '"Ngano" = a folk tale, told at night by the fire, often with a song.', "« Ngano » = un conte, raconté le soir près du feu, souvent avec un chant."),
    ('Paivapo', 'Once upon a time', 'Il était une fois', '"Paivapo!" = once there was: the teller opens the tale, and the listeners answer "Dzepfunde!"',
     "« Paivapo ! » = il était une fois : le conteur ouvre le conte, et on lui répond « Dzepfunde ! »"),
    ('Dzepfunde', 'The listeners\' reply (we hear you)', 'La réponse du public (on écoute)', None, None),
    ('Rimwe zuva', 'One day', 'Un jour', None, None),
    ('Tsuro', 'Hare', 'Lièvre', None, None),
    ('Teerera', 'Listen', 'Écoute', None, None),
], [
    (1, m(None, 'At night Sekuru tells a tale. Who is the clever hero of many Shona tales?', 'Le soir Sekuru raconte un conte. Qui est le héros rusé de beaucoup de contes shona ?', 'Tsuro the hare',
          ['Tsuro the hare', 'Tinashe', 'The chief', 'Mai Moyo'], ['Tsuro le lièvre', 'Tinashe', 'Le chef', 'Mai Moyo'], talk=talk('elder', 'Teererai ngano!', False))),
    (4, act(None, 'Teererai! Garai pasi.', 'sit', 'elder', ['stand', 'come', 'water'], 'Listen: sit down.', "Écoutez : asseyez-vous.")),
    (8, m(None, 'Sekuru starts: "Paivapo!" What do the listeners answer?', 'Sekuru commence : « Paivapo ! » Que répond le public ?', 'Dzepfunde!',
          ['Dzepfunde!', 'Nemiwo!', 'Ndaguta!', 'Wagona!'], talk=talk('elder', 'Paivapo!', True, 'Dzepfunde!'))),
    (12, m(None, '"Rimwe zuva" comes next in many tales. What does it mean?', '« Rimwe zuva » vient ensuite dans beaucoup de contes. Que veut-il dire ?', 'One day',
           ['One day', 'The end', 'Tomorrow', 'Listen'], ['Un jour', 'Fin', 'Demain', 'Écoute'])),
    (16, m(None, 'What is a "ngano"?', "Qu'est-ce qu'une « ngano » ?", 'A folk tale', ['A folk tale', 'A proverb', 'A drum', 'A dish'], ['Un conte', 'Un proverbe', 'Un tambour', 'Un plat'])),
])

A = 'sn-k7c2-'
C2 = topic(A, [
    ('Gudo', 'Baboon', 'Babouin', None, None),
    ('Muti', 'Tree', 'Arbre', None, None),
    ('Kukwira', 'To climb', 'Grimper', None, None),
    ('Geza maoko', 'Wash your hands', 'Lave-toi les mains', None, None),
    ('Rwizi', 'River', 'Rivière', None, None),
    ('Guruva', 'Dust', 'Poussière', None, None),
], [
    (1, m(None, 'Gudo the baboon invites Tsuro to eat, but puts the food high up a tree. What can Tsuro not do?', "Gudo le babouin invite Tsuro à manger, mais met la nourriture en haut d'un arbre. Que ne peut pas faire Tsuro ?", 'Climb',
          ['Climb', 'Run', 'Talk', 'Listen'], ['Grimper', 'Courir', 'Parler', 'Écouter'], talk=talk('elder', 'Gudo akakwira muti!', False))),
    (5, m(None, 'Next week Tsuro invites Gudo. He says "Geza maoko!" before every bite. What does Gudo have to do?', 'La semaine suivante Tsuro invite Gudo. Il dit « Geza maoko ! » avant chaque bouchée. Que doit faire Gudo ?', 'Wash his hands',
          ['Wash his hands', 'Climb a tree', 'Sing a song', 'Go to sleep'], ['Se laver les mains', 'Grimper à un arbre', 'Chanter', 'Dormir'],
          ex='Gudo walks on all four: each time he comes back from the river (rwizi) over the dusty path (guruva), his hands are black again.',
          exf="Gudo marche à quatre pattes : chaque fois qu'il revient de la rivière (rwizi) par le chemin poussiéreux (guruva), ses mains sont de nouveau noires.")),
    (9, road(None, 'Gudo ari kuenda kurwizi, enda wakananga!', 'straight', 'Gudo goes to the river: straight down the road!', "Gudo va à la rivière : tout droit sur la route !")),
    (13, m(None, 'When Gudo comes back, the food is all eaten. Who ate it?', 'Quand Gudo revient, tout est mangé. Qui l\'a mangé ?', 'Tsuro', ['Tsuro', 'Gudo', 'Sekuru', 'Farai'])),
    (17, m(None, 'Gudo walks back from the river. What is on the path?', 'Gudo revient de la rivière. Qu\'y a-t-il sur le chemin ?', 'Guruva', ['Guruva', 'Rwizi', 'Muti', 'Mvura'])),
])

A = 'sn-k7c3-'
C3 = topic(A, [
    ('Chidzidzo', 'Lesson, moral', 'Leçon, morale', None, None),
    ('Uchenjeri', 'Cleverness', 'Intelligence, ruse', None, None),
    ('Kubatsirana', 'To help one another', "S'entraider", None, None),
    ('Muenzi', 'Guest', 'Invité', None, None),
    ('Pamwe chete', 'Together', 'Ensemble', None, None),
    ('Rudo', 'Love', 'Amour', None, None),
], [
    (1, m(None, 'What is the moral (chidzidzo) of the tale?', 'Quelle est la morale (chidzidzo) du conte ?', 'Treat your guest well: what you do comes back to you',
          ['Treat your guest well: what you do comes back to you', 'Baboons are fast', 'Never wash', 'Hares are bad'],
          ['Traite bien ton invité : ce que tu fais te revient', 'Les babouins sont rapides', 'Ne te lave jamais', 'Les lièvres sont méchants'])),
    (5, m(None, 'Gudo did not feed his guest. Who is a guest?', 'Gudo n\'a pas nourri son invité. Comment dit-on invité ?', 'Muenzi', ['Muenzi', 'Gudo', 'Guruva', 'Muti'])),
    (9, m(None, 'Even a small hare can win with ...?', 'Même un petit lièvre peut gagner avec ... ?', 'Uchenjeri', ['Uchenjeri', 'Guruva', 'Rwizi', 'Mutambo'])),
    (13, act(None, 'Ngatibatsirane! Takura tswanda.', 'basket', 'woman', ['sit', 'water', 'come'], '"Ngatibatsirane" = let us help each other: carry the basket.', "« Ngatibatsirane » = entraidons-nous : porte le panier.")),
    (17, ty(None, 'Type the Shona for "together".', 'Écris le mot shona pour « ensemble ».', 'Pamwe chete')),
])

A = 'sn-k7c4-'
C4 = topic(A, [
    ('Ngano yapera', 'The tale is finished', 'Le conte est fini', None, None),
    ('Yakanaka', 'It is good', "C'est bien", None, None),
    ('Tiudze', 'Tell us', 'Raconte-nous', None, None),
    ('Yako', 'Yours', 'La tienne', None, None),
    ('Mushure', 'After, afterwards', 'Après', None, None),
    ('Zvakare', 'Again', 'Encore', None, None),
], [
    (1, m(None, 'Sekuru ends: "Ngano yapera." What does he say?', 'Sekuru finit : « Ngano yapera. » Que dit-il ?', 'The tale is finished',
          ['The tale is finished', 'Go to sleep now', 'Pay for the tale', 'Forget the tale'], ['Le conte est fini', 'Dormez maintenant', 'Payez le conte', 'Oubliez le conte'],
          talk=talk('elder', 'Ngano yapera!', True))),
    (5, m(None, 'The children loved it: "Zvakare! Zvakare!" What do they want?', 'Les enfants ont adoré : « Zvakare ! Zvakare ! » Que veulent-ils ?', 'Again!', ['Again!', 'Food!', 'Sleep!', 'Quiet!'],
          ['Encore !', 'À manger !', 'Dormir !', 'Silence !'])),
    (9, m(None, 'Sekuru: "Zvino, tiudze yako!" What should you do?', 'Sekuru : « Zvino, tiudze yako ! » Que dois-tu faire ?', 'Tell your own tale', ['Tell your own tale', 'Go home', 'Eat', 'Dance'],
          ['Raconter ton conte', 'Rentrer', 'Manger', 'Danser'])),
    (13, m(None, 'How do you start your own tale?', 'Comment commences-tu ton conte ?', 'Paivapo!', ['Paivapo!', 'Ngano yapera', 'Mutambo wakanaka', 'Murare zvakanaka'])),
    (17, act(None, 'Ngano yako yakanaka! Tamba!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Your tale was great: dance!', "Ton conte était super : danse !")),
])

C5 = revision('sn-k7c5-', [C1, C2, C3, C4])

C6 = day('sn-k7c6-', [
    (1, m(None, 'After the festival, everyone sits by the fire. Sekuru: "Teererai!" What comes?', 'Après la fête, tout le monde est près du feu. Sekuru : « Teererai ! » Que vient-il ?', 'A tale',
          ['A tale', 'A meal', 'A drum', 'A test'], ['Un conte', 'Un repas', 'Un tambour', 'Une épreuve'])),
    (4, act(None, 'Teererai! Garai pasi.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit for the tale.', "Assieds-toi pour le conte.")),
    (7, m(None, 'Sekuru opens the tale. What does he say?', 'Sekuru ouvre le conte. Que dit-il ?', 'Paivapo!', ['Paivapo!', 'Ngano yapera', 'Wagona', 'Ndichaburuka pano'])),
    (10, m(None, 'In the tale, why does Gudo never eat?', 'Dans le conte, pourquoi Gudo ne mange-t-il jamais ?', 'His hands get dusty again',
           ['His hands get dusty again', 'He is not hungry', 'The chief stops him', 'The goat eats it'],
           ['Ses mains se resalissent', "Il n'a pas faim", "Le chef l'arrête", 'La chèvre le mange'])),
    (13, act(None, 'Ngatibatsirane! Takura tswanda.', 'basket', 'woman', ['sit', 'water', 'come'], 'Help one another.', "Entraidez-vous.")),
    (16, m(None, 'Sekuru closes the tale. What does he say?', 'Sekuru termine le conte. Que dit-il ?', 'Ngano yapera', ['Ngano yapera', 'Paivapo', 'Rimwe zuva', 'Teererai'])),
], [C1, C2, C3, C4])

C7 = boss('sn-k7c7-',
          m(None, 'The tale test. How did little Tsuro pay Gudo back?', "L'épreuve des contes. Comment le petit Tsuro a-t-il rendu la pareille à Gudo ?", 'He sent him to wash his hands again and again',
            ['He sent him to wash his hands again and again', 'He climbed a tree', 'He ran away', 'The chief helped'],
            ['Il l\'a renvoyé se laver les mains encore et encore', 'Il a grimpé à un arbre', "Il s'est enfui", 'Le chef a aidé'],
            talk=talk('elder', 'Tsuro akaita sei?', False)),
          m(None, 'Sekuru: "Unoziva kutaura ngano!" What are you?', 'Sekuru : « Unoziva kutaura ngano ! » Que es-tu ?', 'A good storyteller',
            ['A good storyteller', 'A hare', 'A drummer', 'A cook'], ['Un bon conteur', 'Un lièvre', 'Un tambourineur', 'Un cuisinier'],
            talk=talk('elder', 'Unoziva kutaura ngano!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('sn-k7c-1', 'Paivapo! Opening a tale', 'Paivapo ! Ouvrir un conte', C1),
      ('sn-k7c-2', 'Tsuro and Gudo: the two meals', 'Tsuro et Gudo : les deux repas', C2),
      ('sn-k7c-3', 'Chidzidzo: the moral', 'Chidzidzo : la morale', C3),
      ('sn-k7c-4', 'Ngano yapera: closing and telling your own', 'Ngano yapera : finir et raconter le tien', C4),
      ('sn-k7c-5', 'Revision: the tales chest', 'Révision : le coffre des contes', C5),
      ('sn-k7c-6', 'Tales by the fire', 'Contes au coin du feu', C6),
      ('sn-k7c-7', 'The tale test', "L'épreuve des contes", C7)]

if __name__ == '__main__':
    lk.write(START, END, 7, {1: S1, 2: S2, 3: S3})
    # the old filler lessons the new course replaces (12/14)
    lk.drop_old(['sn-vocab-1-1', 'sn-vocab-1-2'])
