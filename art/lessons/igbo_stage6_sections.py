"""Igbo stage 6 (Nne's Kitchen), sections 2-3 (12/09). Section 1 "Food & Daily Life" = the original 7 lessons.
Section 2 "Daily routine": waking and washing (room), chores (kitchen), have you eaten? (kitchen), bedtime (room).
Section 3 "Around the house": rooms, furniture, animals at home, where things are (kitchen put + Obi).
Re-run:  python art/lessons/igbo_stage6_sections.py        Native review needed for every Igbo line."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('kit', HERE / 'igbo_section_kit.py')
kit = importlib.util.module_from_spec(spec); spec.loader.exec_module(kit)
m, talk, room, cook, kput, plates, obi = kit.m, kit.talk, kit.room, kit.cook, kit.kput, kit.plates, kit.obi
topic, day, revision, boss = kit.topic, kit.day, kit.revision, kit.boss
START, END = '  // >>> stage-6 sections (art/lessons/igbo_stage6_sections.py)', '  // <<< stage-6 sections'
spec2 = importlib.util.spec_from_file_location('st5', HERE / 'igbo_stage5_sections.py')
st5 = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(st5)
AFTER = st5.END

# ══ Section 2: Daily routine ═════════════════════════════════════════════════════════════════════════════
P = 'ig-s6b1-'
R1 = topic(P, [
    ('Etetala m.', 'I have woken up.', 'Je suis réveillé.', None, None),
    ('Bilie n\'ụra!', 'Get up (from sleep)!', 'Lève-toi !', None, None),
    ('Saa ahụ.', 'Have a bath.', 'Lave-toi (prends un bain).', '"Saa ahụ" = wash the body.', '« Saa ahụ » = lave le corps.'),
    ('Kwọọ ihu gị.', 'Wash your face.', 'Lave-toi le visage.', None, None),
    ('Sachaa eze gị.', 'Brush your teeth.', 'Brosse-toi les dents.', '"Eze" = teeth (it also means king!).', '« Eze » = dents (ça veut aussi dire roi !).'),
    ('Yiri uwe gị.', 'Put on your clothes.', "Mets tes vêtements.", None, None),
    ('A na m asa ahụ.', 'I am having a bath.', 'Je prends mon bain.', None, None),
    ('ihu', 'face', 'visage', None, None),
], [
    (1, room(None, 'Bilie n\'ụra! Chi abọọla. Meghee ọnụ ụzọ.', 'door', 'closed', 'on',
             'Morning: Adaeze wakes you up. Open the door to the day.', 'Le matin : Adaeze te réveille. Ouvre la porte au jour.')),
    (4, m(None, 'Adaeze asks if you are awake. What do you answer?', 'Adaeze demande si tu es réveillé. Que réponds-tu ?', 'Etetala m.',
          ['Etetala m.', 'Ụra na-atụ m.', 'Erila m nri.', 'Agụụ na-agụ m.'], talk=talk('ada', 'Ị tetala?', False, 'Ọ dị mma!'))),
    (8, room(None, 'Ọ bụ ụtụtụ. Gbanyụọ ọkụ.', 'lamp', 'open', 'on', "It's daylight: put out the lantern.", "Il fait jour : éteins la lanterne.")),
    (12, cook(None, 'Weta mmiri ka ị saa ahụ.', 'water', 'woman', ['wood', 'salt', 'plate'], 'Bring water for your bath.', "Apporte de l'eau pour ton bain.")),
    (16, m(None, 'What comes after the bath? Nne says…', 'Après le bain ? Nne dit…', 'Put on your clothes.',
           ['Put on your clothes.', 'Go back to sleep.', 'Put out the fire.', 'Sell the yams.'], ['Mets tes vêtements.', 'Retourne dormir.', 'Éteins le feu.', 'Vends les ignames.'],
           talk=talk('ada', 'Yiri uwe gị, ngwa ngwa!', False, 'Ọ dị mma!'))),
    (20, m(None, 'Ugo comes out with a toothbrush. What is he doing?', 'Ugo sort avec une brosse à dents. Que fait-il ?', 'Sachaa eze gị.',
           ['Sachaa eze gị.', 'Saa efere.', 'Zachaa ụlọ.', 'Gbaa egwu.'], ex='He is brushing his teeth.', exf='Il se brosse les dents.')),
])

P = 'ig-s6b2-'
R2 = topic(P, [
    ('Zachaa ụlọ.', 'Sweep the house.', 'Balaie la maison.', None, None),
    ('Saa efere.', 'Wash the plates.', 'Lave les assiettes.', None, None),
    ('Kuta mmiri.', 'Fetch water.', "Va chercher de l'eau.", None, None),
    ('Nyere m aka.', 'Help me.', 'Aide-moi.', None, None),
    ('Emechaala m.', 'I have finished.', "J'ai fini.", None, None),
    ('ọrụ ụlọ', 'housework, chores', 'tâches ménagères', None, None),
    ('aziza', 'broom', 'balai', None, None),
    ('Ị mere nke ọma.', 'You did well.', 'Tu as bien fait.', None, None),
], [
    (1, m(None, 'Saturday morning. What does Nne say to everyone?', 'Samedi matin. Que dit Nne à tout le monde ?', 'Sweep the house!',
          ['Sweep the house!', 'Go to the party!', 'Sleep more!', 'Buy a car!'], ['Balayez la maison !', 'Allez à la fête !', 'Dormez encore !', 'Achetez une voiture !'],
          ex='"Zachaa nụ ụlọ" = sweep the house (all of you).', exf='« Zachaa nụ ụlọ » = balayez la maison (vous tous).', talk=talk('ada', 'Zachaa nụ ụlọ!', False, 'Ọ dị mma!'))),
    (5, cook(None, 'Kuta mmiri, weta ya ebe a.', 'water', 'woman', ['plate', 'wood', 'pepper'], 'Fetch the water.', "Va chercher l'eau.")),
    (9, cook(None, 'Weta efere ka anyị saa ha.', 'plate', 'woman', ['food', 'salt', 'water'], 'Bring the plates to wash.', 'Apporte les assiettes à laver.')),
    (12, kput(None, 'Tinye efere n\'elu tebụl.', 'plate', 'table', 'woman', [('plate', 'fire'), ('salt', 'table'), ('wood', 'pot')],
              'Clean plates go on the table.', 'Les assiettes propres vont sur la table.')),
    (15, kput(None, 'Tinye nkụ n\'ọkụ.', 'wood', 'fire', 'woman', [('wood', 'table'), ('plate', 'fire'), ('pepper', 'pot')], 'Keep the fire going.', 'Entretiens le feu.')),
    (18, m(None, 'All the chores are done. What do you tell Nne?', 'Toutes les tâches sont faites. Que dis-tu à Nne ?', 'Emechaala m.',
           ['Emechaala m.', 'Nyere m aka.', 'Zachaa ụlọ.', 'Saa efere.'])),
    (20, m(None, 'Nne is pleased. What does she say?', 'Nne est contente. Que dit-elle ?', 'You did well.', ['You did well.', 'You did badly.', 'Do it again.', 'Go away.'],
           ['Tu as bien fait.', 'Tu as mal fait.', 'Refais-le.', "Va-t'en."], talk=talk('ada', 'Ị mere nke ọma!', True, 'Daalụ!'))),
])

P = 'ig-s6b3-'
R3 = topic(P, [
    ('Ị riela nri?', 'Have you eaten?', 'As-tu mangé ?', 'A common way to greet and care for someone.', 'Une façon courante de saluer et de prendre soin de quelqu\'un.'),
    ('Erila m nri.', 'I have eaten.', "J'ai mangé.", None, None),
    ('Erighị m nri.', "I haven't eaten.", "Je n'ai pas mangé.", None, None),
    ('nri ụtụtụ', 'breakfast', 'petit-déjeuner', '"Nri ụtụtụ" = morning food.', '« Nri ụtụtụ » = nourriture du matin.'),
    ('nri ehihie', 'lunch', 'déjeuner', None, None),
    ('nri abalị', 'dinner', 'dîner', None, None),
    ('Afọ ejuola m.', "I'm full.", "J'ai assez mangé.", None, None),
    ('Bịa rie nri!', 'Come and eat!', 'Viens manger !', None, None),
], [
    (1, m(None, 'Ichie greets you at noon. What does he ask?', 'Ichie te salue à midi. Que demande-t-il ?', 'Have you eaten?',
          ['Have you eaten?', 'Have you slept?', 'Have you paid?', 'Have you danced?'], ['As-tu mangé ?', 'As-tu dormi ?', 'As-tu payé ?', 'As-tu dansé ?'],
          talk=talk('elder', 'Ị riela nri, nwa m?', False, 'Ọ dị mma!'))),
    (4, m(None, "You haven't eaten yet. Answer Ichie.", "Tu n'as pas encore mangé. Réponds à Ichie.", 'Erighị m nri.',
          ['Erighị m nri.', 'Erila m nri.', 'Afọ ejuola m.', 'Emechaala m.'])),
    (8, cook(None, 'Bịa rie nri ehihie! Weta efere.', 'plate', 'woman', ['wood', 'salt', 'water'], 'Lunch is ready: plates.', 'Le déjeuner est prêt : les assiettes.')),
    (11, plates(None, 'Anyị dị anọ. Weta efere anọ.', 4, 'woman', 'Four of us: four plates.', 'Nous sommes quatre : quatre assiettes.')),
    (14, cook(None, 'Were nri, nọdụ ala, rie.', 'eat', 'woman', ['sit', 'water', 'pepper'], 'Take your food and sit.', 'Prends ta nourriture et assieds-toi.')),
    (17, m(None, 'Nne offers more. You ate a lot. What do you say?', 'Nne en propose encore. Tu as beaucoup mangé. Que dis-tu ?', 'Afọ ejuola m.',
           ['Afọ ejuola m.', 'Erighị m nri.', 'Agụụ na-agụ m.', 'Bịa rie nri!'])),
    (20, m(None, 'Evening comes. "Nri abalị" is…', 'Le soir arrive. « Nri abalị » c\'est…', 'dinner', ['dinner', 'breakfast', 'lunch', 'a snack at noon'],
           ['le dîner', 'le petit-déjeuner', 'le déjeuner', 'un en-cas à midi'])),
])

P = 'ig-s6b4-'
R4 = topic(P, [
    ('Ọ bụ oge ụra.', "It's bedtime.", "C'est l'heure de dormir.", '"Oge" = time, "ụra" = sleep.', '« Oge » = moment, « ụra » = sommeil.'),
    ('Ụra na-atụ m.', "I'm sleepy.", "J'ai sommeil.", None, None),
    ('Gaa rahụ ụra.', 'Go to sleep.', 'Va dormir.', None, None),
    ('Mechie ọnụ ụzọ.', 'Close the door.', 'Ferme la porte.', None, None),
    ('Gbanyụọ ọkụ.', 'Put out the light.', 'Éteins la lumière.', None, None),
    ('Rahụ nke ọma.', 'Sleep well.', 'Dors bien.', None, None),
    ('Ka chi foo.', 'Good night.', 'Bonne nuit.', None, None),
    ('oge', 'time', 'moment, heure', None, None),
], [
    (1, m(None, 'Ugo yawns after dinner. What does he say?', 'Ugo bâille après le dîner. Que dit-il ?', "I'm sleepy.",
          ["I'm sleepy.", "I'm hungry.", "I'm full.", "I'm sick."], ["J'ai sommeil.", "J'ai faim.", "J'ai assez mangé.", 'Je suis malade.'],
          talk=talk('ugo', 'Ụra na-atụ m.', False, 'Gaa rahụ ụra!'))),
    (4, room(None, 'Ọ bụ oge ụra. Mechie ọnụ ụzọ.', 'door', 'open', 'on', "Bedtime: close the door.", "L'heure de dormir : ferme la porte.")),
    (8, room(None, 'Gbanyụọ ọkụ, nwa m.', 'lamp', 'closed', 'on', 'Put out the lantern.', 'Éteins la lanterne.')),
    (12, m(None, 'Adaeze leaves the room. What does she say?', 'Adaeze quitte la chambre. Que dit-elle ?', 'Ka chi foo.',
           ['Ka chi foo.', 'Chi abọọla.', 'Ị riela nri?', 'Daalụ ọrụ.'])),
    (16, room(None, 'Ọ dị ọchịchịrị! Mụnye ọkụ.', 'lamp', 'closed', 'off', '"Ọchịchịrị" = dark: Ugo is scared, light it again.', "« Ọchịchịrị » = noir : Ugo a peur, rallume.")),
    (20, m(None, 'Finally everyone sleeps. Nne whispers…', 'Enfin tout le monde dort. Nne murmure…', 'Sleep well.', ['Sleep well.', 'Wake up.', 'Eat well.', 'Sell well.'],
           ['Dors bien.', 'Réveille-toi.', 'Mange bien.', 'Vends bien.'], talk=talk('ada', 'Rahụ nke ọma.', False, 'Ka chi foo!'))),
])

P = 'ig-s6b6-'
RD = day(P, [
    (1, room(None, 'Bilie n\'ụra! Meghee ọnụ ụzọ.', 'door', 'closed', 'on', 'Morning.', 'Le matin.')),
    (4, cook(None, 'Kuta mmiri, saa ahụ.', 'water', 'woman', ['wood', 'salt', 'food'], 'Water for the bath.', "De l'eau pour le bain.")),
    (7, kput(None, 'Tinye nkụ n\'ọkụ maka nri ụtụtụ.', 'wood', 'fire', 'woman', [('wood', 'pot'), ('salt', 'fire'), ('plate', 'table')], 'Fire for breakfast.', 'Le feu pour le petit-déjeuner.')),
    (10, plates(None, 'Weta efere atọ.', 3, 'woman', 'Three plates.', 'Trois assiettes.')),
    (13, cook(None, 'Were nri, rie.', 'eat', 'woman', ['sit', 'water', 'salt'], 'Eat your breakfast.', 'Mange ton petit-déjeuner.')),
    (16, m(None, 'After the chores Nne asks…', 'Après les tâches, Nne demande…', 'Have you finished?', ['Have you finished?', 'Have you eaten?', 'Are you sleepy?', 'Where are you going?'],
           ['As-tu fini ?', 'As-tu mangé ?', 'As-tu sommeil ?', 'Où vas-tu ?'], ex='"Ị mechaala?" = have you finished?', exf='« Ị mechaala ? » = as-tu fini ?')),
    (19, room(None, 'Ọ bụ oge ụra. Gbanyụọ ọkụ.', 'lamp', 'closed', 'on', 'The day ends.', 'La journée se termine.')),
], [R1, R2, R3, R4])
RR = revision('ig-s6br-', [R1, R2, R3, R4])
RB = boss('ig-s6bf-',
          m(None, "Nne's day test: you run the house from morning to night. What does she say first?", 'L\'épreuve de Nne : tu tiens la maison du matin au soir. Que dit-elle d\'abord ?',
            'Get up, the day has begun!', ['Get up, the day has begun!', 'Sleep, it is night!', 'Go to the clinic!', 'The shop is closed!'],
            ['Lève-toi, le jour a commencé !', "Dors, c'est la nuit !", 'Va à la clinique !', 'La boutique est fermée !'],
            ex='"Bilie, ụbọchị abịala!" = get up, the day has come!', exf='« Bilie, ụbọchị abịala ! » = lève-toi, le jour est venu !'),
          m(None, 'The house is clean, everyone has eaten. What does Nne say?', 'La maison est propre, tout le monde a mangé. Que dit Nne ?', 'You can run a home!',
            ['You can run a home!', 'The house is dirty!', 'Nobody has eaten!', 'You slept all day!'],
            ['Tu sais tenir une maison !', 'La maison est sale !', "Personne n'a mangé !", 'Tu as dormi toute la journée !'],
            ex='"Ị ma elekọta ụlọ!" = you know how to look after a home!', exf='« Ị ma elekọta ụlọ ! » = tu sais t\'occuper d\'une maison !'),
          [R1, R2, R3, R4], RD)

# ══ Section 3: Around the house ══════════════════════════════════════════════════════════════════════════
P = 'ig-s6c1-'
U1 = topic(P, [
    ('ime ụlọ', 'room, inside the house', 'chambre, intérieur', '"Ime" = inside.', '« Ime » = intérieur.'),
    ('n\'ime ụlọ', 'inside the house', 'dans la maison', None, None),
    ('ezi', 'compound, outside', 'cour, dehors', None, None),
    ('n\'ezi', 'outside', 'dehors', None, None),
    ('ụlọ ịsa ahụ', 'bathroom', 'salle de bain', '"Ụlọ ịsa ahụ" = house for washing the body.', '« Ụlọ ịsa ahụ » = maison pour se laver.'),
    ('usekwu', 'kitchen', 'cuisine', None, None),
    ('Ọ nọ n\'ime ụlọ.', 'He is inside.', 'Il est à l\'intérieur.', None, None),
    ('Ọ nọ n\'ezi.', 'He is outside.', 'Il est dehors.', None, None),
], [
    (1, m(None, 'Adaeze looks for Ugo. Where is he? He is playing in the compound.', 'Adaeze cherche Ugo. Où est-il ? Il joue dans la cour.', "Ọ nọ n'ezi.",
          ["Ọ nọ n'ezi.", "Ọ nọ n'ime ụlọ.", 'Ọ nọ n\'usekwu.', 'Ọ nọ n\'ụlọ ọgwụ.'], talk=talk('ada', 'Ugo nọ ebee?', False, 'Ọ dị mma!'))),
    (5, room(None, 'Bịa n\'ime ụlọ. Mechie ọnụ ụzọ.', 'door', 'open', 'on', 'Come inside and close the door.', 'Entre et ferme la porte.')),
    (9, cook(None, 'Anyị nọ n\'usekwu. Weta nnu.', 'salt', 'woman', ['wood', 'water', 'plate'], 'In the kitchen: bring the salt.', 'Dans la cuisine : apporte le sel.')),
    (13, m(None, 'Where do you have a bath?', 'Où prends-tu ton bain ?', 'ụlọ ịsa ahụ', ['ụlọ ịsa ahụ', 'usekwu', 'ụlọ ahịa', 'ụlọ akwụkwọ'])),
    (17, obi(None, 'Pụta n\'ezi! Bịa ebe a.', 'come', 'woman', ['sit', 'kola', 'dance'], '"Pụta" = come out: come outside.', '« Pụta » = sors : viens dehors.')),
    (20, m(None, 'Ugo runs inside when it rains. Where is he now?', 'Ugo rentre en courant quand il pleut. Où est-il maintenant ?', 'inside the house',
           ['inside the house', 'outside', 'at the market', 'at school'], ['dans la maison', 'dehors', 'au marché', "à l'école"],
           talk=talk('ugo', "A nọ m n'ime ụlọ!", True, 'Ọ dị mma!'))),
])

P = 'ig-s6c2-'
U2 = topic(P, [
    ('oche', 'chair', 'chaise', None, None),
    ('tebụl', 'table', 'table', None, None),
    ('ute', 'mat', 'natte', None, None),
    ('windo', 'window', 'fenêtre', None, None),
    ('ọnụ ụzọ', 'door', 'porte', '"Ọnụ ụzọ" = mouth of the way.', '« Ọnụ ụzọ » = bouche du chemin.'),
    ('ite', 'pot', 'marmite', None, None),
    ('igbe', 'box, cupboard', 'boîte, placard', None, None),
    ('ihe ndị dị n\'ụlọ', 'things in the house', 'les choses de la maison', None, None),
], [
    (1, room(None, 'Lee ọnụ ụzọ. Meghee ya.', 'door', 'closed', 'off', '"Lee" = look: there is the door, open it.', '« Lee » = regarde : voilà la porte, ouvre-la.')),
    (4, m(None, 'Grandma sleeps on a woven "ute". What is it?', 'Grand-mère dort sur une « ute » tressée. Qu\'est-ce que c\'est ?', 'a mat', ['a mat', 'a pot', 'a window', 'a chair'],
          ['une natte', 'une marmite', 'une fenêtre', 'une chaise'])),
    (8, kput(None, 'Tinye efere n\'elu tebụl.', 'plate', 'table', 'woman', [('plate', 'pot'), ('wood', 'table'), ('salt', 'fire')], 'Plates on the table.', 'Les assiettes sur la table.')),
    (12, m(None, 'The soup cooks in the…', 'La soupe cuit dans la…', 'ite', ['ite', 'ute', 'oche', 'windo'])),
    (16, obi(None, 'Nọdụ ala n\'oche.', 'sit', 'elder', ['stand', 'dance', 'come'], 'Sit on the chair.', 'Assieds-toi sur la chaise.')),
    (20, m(None, 'It is hot inside. What does Nne ask Ugo to open?', 'Il fait chaud dedans. Qu\'est-ce que Nne demande à Ugo d\'ouvrir ?', 'the window',
           ['the window', 'the pot', 'the mat', 'the box'], ['la fenêtre', 'la marmite', 'la natte', 'la boîte'], talk=talk('ada', 'Meghee windo, ọ na-ekpo ọkụ!', False, 'Ọ dị mma!'))),
])

P = 'ig-s6c3-'
U3 = topic(P, [
    ('nkịta', 'dog', 'chien', None, None),
    ('pusi', 'cat', 'chat', None, None),
    ('ọkụkọ', 'chicken', 'poulet', None, None),
    ('ewu', 'goat', 'chèvre', None, None),
    ('atụrụ', 'sheep', 'mouton', None, None),
    ('ehi', 'cow', 'vache', None, None),
    ('anụ ụlọ', 'animals at home (pets, livestock)', 'animaux domestiques', '"Anụ" = animal, meat.', '« Anụ » = animal, viande.'),
    ('Nkịta na-agbọ ụja.', 'The dog is barking.', 'Le chien aboie.', None, None),
], [
    (1, m(None, 'Something says "woof woof" at the gate. What is it?', 'Quelque chose fait « ouaf ouaf » au portail. Qu\'est-ce que c\'est ?', 'nkịta',
          ['nkịta', 'pusi', 'ọkụkọ', 'ehi'], talk=talk('ugo', 'Nkịta na-agbọ ụja!', False, 'Ọ dị mma!'))),
    (5, obi(None, 'Ewu na-eri ji! Weta ji ahụ.', 'yam', 'woman', ['water', 'kola', 'basket'], 'The goat is eating the yam: save it!', "La chèvre mange l'igname : sauve-la !")),
    (9, m(None, 'The bird that wakes the compound at dawn is…', 'L\'oiseau qui réveille la cour à l\'aube est…', 'ọkụkọ', ['ọkụkọ', 'ewu', 'atụrụ', 'pusi'],
          ex='The cock crows at dawn.', exf="Le coq chante à l'aube.")),
    (13, obi(None, 'Ọkụkọ kwaturu nkata! Bulie ya.', 'basket', 'woman', ['yam', 'water', 'sit'], 'The chicken knocked the basket over: pick it up.', 'La poule a renversé le panier : ramasse-le.')),
    (17, m(None, 'Which animal says "moo"?', 'Quel animal fait « meuh » ?', 'ehi', ['ehi', 'atụrụ', 'pusi', 'nkịta'])),
    (20, m(None, 'The cat chases the chicken. Adaeze laughs: "Pusi na-achụ ọkụkọ!" What is happening?', 'Le chat poursuit la poule. Adaeze rit : « Pusi na-achụ ọkụkọ ! » Que se passe-t-il ?',
           'The cat is chasing the chicken.', ['The cat is chasing the chicken.', 'The chicken is chasing the cat.', 'The dog is sleeping.', 'The goat is eating.'],
           ['Le chat poursuit la poule.', 'La poule poursuit le chat.', 'Le chien dort.', 'La chèvre mange.'])),
])

P = 'ig-s6c4-'
U4 = topic(P, [
    ('Ebee ka ọ nọ?', 'Where is it?', 'Où est-il ?', None, None),
    ('n\'elu', 'on, on top of', 'sur', None, None),
    ('n\'okpuru', 'under', 'sous', None, None),
    ('n\'ime', 'in, inside', 'dans', None, None),
    ('n\'akụkụ', 'beside', 'à côté de', None, None),
    ('Ọ nọ n\'elu tebụl.', "It's on the table.", "C'est sur la table.", None, None),
    ('Pusi nọ n\'okpuru oche.', 'The cat is under the chair.', 'Le chat est sous la chaise.', None, None),
    ('Achọtara m ya!', 'I found it!', "Je l'ai trouvé !", None, None),
], [
    (1, m(None, 'Nne cannot find the salt. What does she ask?', 'Nne ne trouve pas le sel. Que demande-t-elle ?', 'Where is the salt?',
          ['Where is the salt?', 'Is the salt cheap?', 'Do you want salt?', 'Who is the salt?'], ['Où est le sel ?', 'Le sel est bon marché ?', 'Veux-tu du sel ?', 'Qui est le sel ?'],
          talk=talk('ada', 'Nnu nọ ebee?', False, 'Ọ dị mma!'))),
    (5, cook(None, 'Ọ nọ n\'elu tebụl! Weta nnu.', 'salt', 'woman', ['pepper', 'wood', 'water'], 'It is on the shelf-table: bring the salt.', "Il est sur la table : apporte le sel.")),
    (9, kput(None, 'Tinye nnu n\'ime ofe.', 'salt', 'pot', 'woman', [('salt', 'table'), ('pepper', 'fire'), ('plate', 'pot')], 'Salt in the soup.', 'Le sel dans la soupe.')),
    (12, m(None, 'Where is the cat? It is hiding under the chair.', 'Où est le chat ? Il se cache sous la chaise.', "Pusi nọ n'okpuru oche.",
           ["Pusi nọ n'okpuru oche.", "Pusi nọ n'elu tebụl.", "Pusi nọ n'ime ite.", "Pusi nọ n'ezi."])),
    (16, kput(None, 'Tinye ose n\'akụkụ… mba, n\'ime ofe.', 'pepper', 'pot', 'woman', [('pepper', 'table'), ('salt', 'fire'), ('wood', 'pot')],
              'She changes her mind: in the soup.', "Elle change d'avis : dans la soupe.")),
    (20, m(None, 'Ugo finds his lost cap under the mat. What does he shout?', 'Ugo retrouve son bonnet sous la natte. Que crie-t-il ?', 'Achọtara m ya!',
           ['Achọtara m ya!', 'Emechaala m.', 'Ụra na-atụ m.', 'Erila m nri.'], talk=talk('ugo', 'Achọtara m ya!', True, 'Ọ dị mma!'))),
])

P = 'ig-s6c6-'
UD = day(P, [
    (1, m(None, 'Visitors are coming! Nne wants the house ready. What does she say?', 'Des visiteurs arrivent ! Nne veut que la maison soit prête. Que dit-elle ?',
          'Sweep the house!', ['Sweep the house!', 'Sleep!', 'Go to Enugu!', 'Sell the goat!'], ['Balaie la maison !', 'Dors !', 'Va à Enugu !', 'Vends la chèvre !'],
          talk=talk('ada', 'Zachaa ụlọ! Ndị ọbịa na-abịa.', False, 'Ọ dị mma!'))),
    (4, room(None, 'Meghee ọnụ ụzọ ka ikuku bata.', 'door', 'closed', 'on', 'Open the door to let the air in ("ikuku").', "Ouvre la porte pour faire entrer l'air (« ikuku »).")),
    (7, kput(None, 'Tinye efere n\'elu tebụl.', 'plate', 'table', 'woman', [('plate', 'fire'), ('wood', 'table'), ('salt', 'pot')], 'Set the table.', 'Mets la table.')),
    (10, obi(None, 'Ewu abatala n\'ime ụlọ! Chụpụ ya, weta ji.', 'yam', 'woman', ['basket', 'water', 'kola'], 'The goat got in: save the yam!', "La chèvre est entrée : sauve l'igname !")),
    (13, plates(None, 'Ndị ọbịa dị ise. Weta efere ise.', 5, 'woman', 'Five visitors: five plates.', 'Cinq visiteurs : cinq assiettes.')),
    (16, obi(None, 'Nnọọ! Nọdụ ala.', 'sit', 'elder', ['stand', 'come', 'dance'], 'The visitors are here: sit with them.', 'Les visiteurs sont là : assieds-toi avec eux.')),
    (19, obi(None, 'Weta ọjị maka ndị ọbịa.', 'kola', 'elder', ['water', 'yam', 'basket'], 'Kola for the guests.', 'La kola pour les invités.')),
], [U1, U2, U3, U4])
UR = revision('ig-s6cr-', [U1, U2, U3, U4])
UB = boss('ig-s6cf-',
          m(None, "Nne's house test. She hides things all over the house. First question…", "L'épreuve de la maison de Nne. Elle cache des choses partout. Première question…",
            "It's under the chair.", ["It's under the chair.", "It's very expensive.", "It's far away.", "It's my birthday."],
            ['C\'est sous la chaise.', "C'est très cher.", "C'est loin.", "C'est mon anniversaire."],
            ex='"Ọ nọ n\'okpuru oche" = it is under the chair.', exf='« Ọ nọ n\'okpuru oche » = c\'est sous la chaise.', talk=talk('ada', "Ọ nọ n'okpuru oche?", False, 'Ee!')),
          m(None, 'You found everything. What does Nne say?', 'Tu as tout trouvé. Que dit Nne ?', 'You know this house well!',
            ['You know this house well!', 'You are lost in the house!', 'The goat is cleverer!', 'Go back to school!'],
            ['Tu connais bien cette maison !', 'Tu es perdu dans la maison !', 'La chèvre est plus maline !', "Retourne à l'école !"],
            ex='"Ị ma ụlọ a nke ọma!" = you know this house well!', exf='« Ị ma ụlọ a nke ọma ! » = tu connais bien cette maison !'),
          [U1, U2, U3, U4], UD)

SECTIONS = {
    2: [('ig-s6b-1', 'Bilie n\'ụra: my morning', 'Bilie n\'ụra : mon matin', R1),
        ('ig-s6b-2', 'Ọrụ ụlọ: chores', 'Ọrụ ụlọ : les tâches', R2),
        ('ig-s6b-3', 'Ị riela nri? Meals', 'Ị riela nri ? Les repas', R3),
        ('ig-s6b-4', 'Oge ụra: bedtime', "Oge ụra : l'heure de dormir", R4),
        ('ig-s6b-5', 'Revision: the routine chest', 'Révision : le coffre du quotidien', RR),
        ('ig-s6b-6', 'One day at home', 'Une journée à la maison', RD),
        ('ig-s6b-7', "Nne's day test", "L'épreuve de Nne", RB)],
    3: [('ig-s6c-1', 'Ime ụlọ na ezi: inside and outside', 'Ime ụlọ na ezi : dedans et dehors', U1),
        ('ig-s6c-2', 'Ihe dị n\'ụlọ: furniture', "Ihe dị n'ụlọ : les meubles", U2),
        ('ig-s6c-3', 'Anụ ụlọ: animals at home', 'Anụ ụlọ : les animaux de la maison', U3),
        ('ig-s6c-4', 'Ebee ka ọ nọ? Where things are', 'Ebee ka ọ nọ ? Où sont les choses', U4),
        ('ig-s6c-5', 'Revision: the house chest', 'Révision : le coffre de la maison', UR),
        ('ig-s6c-6', 'Visitors are coming', 'Des visiteurs arrivent', UD),
        ('ig-s6c-7', "Nne's house test", "L'épreuve de la maison de Nne", UB)],
}
CAST2 = [('ada', 'Bilie n\'ụra!', 'Get up!', 'Lève-toi !', 'Wake up and wash', 'Réveille-toi et lave-toi'),
         ('ada', 'Zachaa nụ ụlọ!', 'Sweep the house!', 'Balayez la maison !', 'Do the chores', 'Fais les tâches'),
         ('ichie', 'Ị riela nri?', 'Have you eaten?', 'As-tu mangé ?', 'Talk about meals', 'Parle des repas'),
         ('ugo', 'Ụra na-atụ m.', "I'm sleepy.", "J'ai sommeil.", 'Bedtime', "L'heure de dormir"),
         (None, 'Meghee akpati!', 'Open the chest!', 'Ouvre le coffre !', 'Revise the routine', 'Révise le quotidien'),
         ('ada', 'Ụbọchị ọhụrụ!', 'A new day!', 'Un nouveau jour !', 'One whole day at home', 'Une journée entière à la maison'),
         ('ada', 'Ị ma elekọta ụlọ?', 'Can you run a home?', 'Sais-tu tenir une maison ?', "Pass Nne's day test", "Réussis l'épreuve de Nne")]
CAST3 = [('ada', 'Ugo nọ ebee?', 'Where is Ugo?', 'Où est Ugo ?', 'Inside and outside', 'Dedans et dehors'),
         ('ada', 'Meghee windo!', 'Open the window!', 'Ouvre la fenêtre !', 'Name the furniture', 'Nomme les meubles'),
         ('ugo', 'Nkịta na-agbọ ụja!', 'The dog is barking!', 'Le chien aboie !', 'Animals at home', 'Les animaux de la maison'),
         ('ada', 'Nnu nọ ebee?', 'Where is the salt?', 'Où est le sel ?', 'Say where things are', 'Dis où sont les choses'),
         (None, 'Meghee akpati!', 'Open the chest!', 'Ouvre le coffre !', 'Revise the house words', 'Révise les mots de la maison'),
         ('ada', 'Ndị ọbịa na-abịa!', 'Visitors are coming!', 'Des visiteurs arrivent !', 'Get the house ready', 'Prépare la maison'),
         ('ada', 'Ọ nọ ebee?', 'Where is it?', 'Où est-il ?', "Pass Nne's house test", "Réussis l'épreuve de la maison")]

if __name__ == '__main__':
    kit.write(START, END, AFTER, 6, SECTIONS)
    kit.casts(6, 2, CAST2)
    kit.casts(6, 3, CAST3)
