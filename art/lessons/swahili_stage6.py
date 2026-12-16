"""Swahili stage 6, Jikoni kwa Mama (Mama's kitchen): 3 sections x 7 lessons (12/13, notes/swahili-plan.md).
  1 Cooking (put things in the stew / the fire / on the table, hungry / thirsty / full, coast food, meals)
  2 Daily routine (waking in Zawadi's room, chores, Umekula?, bedtime)
  3 Around the house (inside / outside, furniture, animals, where things are)
Scenes: kitchen (put mode + counting plates), body (belly), Zawadi's room, the shop shelves (on / in / under).
Run AFTER swahili_stage5.py:  python art/lessons/swahili_stage6.py      Every line needs native review.
Food of the coast: wali wa nazi (coconut rice), pilau, samaki wa kupaka, maharage ya nazi, chapati, mandazi, ugali."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


sk, s3, s4, s5 = load('sk', 'swahili_kit.py'), load('s3', 'swahili_stage3.py'), load('s4', 'swahili_stage4.py'), load('s5', 'swahili_stage5.py')
m, ty, talk, room, act, WHO = sk.m, sk.ty, sk.talk, sk.room, sk.act, sk.WHO
topic, day, revision, boss = sk.topic, sk.day, sk.revision, sk.boss
cook, count, put, body = s3.cook, s3.count, s4.put, s5.body
START, END = '  // >>> stage-6 (art/lessons/swahili_stage6.py)', '  // <<< stage-6'

# labels must match KITCHEN_PLACES + the put actions in ActStage.tsx (same as hausa_stage6.py)
KITEM = {'wood': ('the firewood', 'le bois'), 'salt': ('the salt', 'le sel'), 'pepper': ('the pepper', 'le piment'), 'plate': ('the plates', 'les assiettes')}
KPLACE = {'pot': ('in the soup', 'dans la soupe'), 'fire': ('in the fire', 'dans le feu'), 'table': ('on the table', 'sur la table')}


def kput(i, line, prop, place, npc, others, ex, exf):
    pairs = [(prop, place)] + others
    assert len(set(pairs)) == 4, i
    lab = [(f'Put {KITEM[a][0]} {KPLACE[b][0]}', f'Mets {KITEM[a][1]} {KPLACE[b][1]}') for a, b in pairs]
    order = sorted(range(4), key=lambda k: (list(KITEM).index(pairs[k][0]), list(KPLACE).index(pairs[k][1])))
    return m(i, f'Do what {WHO[npc]} says: "{line}"', f'Fais ce que dit {WHO[npc]} : « {line} »', lab[0][0],
             [lab[k][0] for k in order], [lab[k][1] for k in order], lab[0][1], ex, exf,
             act={'scene': 'kitchen', 'line': line, 'npc': npc, 'put': True})


def plates(i, line, n, npc, ex, exf):
    return count(i, line, n, npc, 'plate', ex, exf, scene='kitchen')


# ══ Section 1: cooking ═══════════════════════════════════════════════════════════════════════════════════════
A = 'sw-k6a1-'
A1 = topic(A, [
    ('Pika', 'Cook', 'Cuisine', None, None),
    ('Motoni', 'In the fire', 'Dans le feu', '"Moto" = fire, "motoni" = in the fire (-ni = in, at).', "« Moto » = feu, « motoni » = dans le feu (-ni = dans)."),
    ('Koroga', 'Stir', 'Remue', None, None),
    ('Nazi', 'Coconut', 'Noix de coco', '"Nazi" = coconut: coast cooking puts coconut milk in rice, beans and fish.', "« Nazi » = noix de coco : la cuisine de la côte en met dans le riz, les haricots et le poisson."),
    ('Kwenye', 'Into, in', 'Dans', None, None),
    ('Mezani', 'On the table', 'Sur la table', None, None),
], [
    (1, m(None, "Zawadi is in Mama's kitchen. What does she say?", "Zawadi est dans la cuisine de Maman. Que dit-elle ?", "Come, let's cook!",
          ["Come, let's cook!", "Come, let's go to school!", "Come, let's dance!", "Come, let's sleep!"],
          ['Viens, cuisinons !', "Viens, allons à l'école !", 'Viens, dansons !', 'Viens, dormons !'],
          ex='"Njoo" = come, "tupike" = let us cook.', exf="« Njoo » = viens, « tupike » = cuisinons.", talk=talk('woman', 'Njoo, tupike!', True))),
    (3, kput(None, 'Weka kuni motoni.', 'wood', 'fire', 'woman', [('wood', 'pot'), ('salt', 'fire'), ('plate', 'table')],
             '"Weka" = put, "motoni" = in the fire. Tap the wood, then the fire.', "« Weka » = mets, « motoni » = dans le feu. Touche le bois, puis le feu.")),
    (6, kput(None, 'Weka chumvi kwenye mchuzi.', 'salt', 'pot', 'woman', [('salt', 'fire'), ('pepper', 'pot'), ('salt', 'table')],
             '"Kwenye mchuzi" = into the stew: the pot on the fire.', "« Kwenye mchuzi » = dans la sauce : la marmite sur le feu.")),
    (9, kput(None, 'Weka pilipili kwenye mchuzi, tafadhali.', 'pepper', 'pot', 'woman', [('pepper', 'fire'), ('salt', 'pot'), ('wood', 'fire')], 'Pepper into the stew.', "Le piment dans la sauce.")),
    (12, m(None, 'Zawadi says "Koroga polepole." What should you do?', 'Zawadi dit « Koroga polepole. » Que dois-tu faire ?', 'Stir it slowly',
           ['Stir it slowly', 'Eat it fast', 'Throw it away', 'Sell it'], ['La remuer doucement', 'La manger vite', 'La jeter', 'La vendre'])),
    (15, kput(None, 'Weka sahani mezani.', 'plate', 'table', 'woman', [('plate', 'fire'), ('salt', 'table'), ('pepper', 'table')], 'Plates on the table.', "Les assiettes sur la table.")),
    (18, plates(None, 'Tuko watatu. Lete sahani tatu.', 3, 'woman', 'Three people, three plates.', "Trois personnes, trois assiettes.")),
])

A = 'sw-k6a2-'
A2 = topic(A, [
    ('Nina njaa', "I'm hungry", "J'ai faim", '"Nina njaa" = I have hunger.', "« Nina njaa » = j'ai la faim."),
    ('Nina kiu', "I'm thirsty", "J'ai soif", None, None),
    ('Nimeshiba', "I'm full", "J'ai assez mangé", None, None),
    ('Kula', 'Eat', 'Manger', None, None),
    ('Zaidi', 'More', 'Encore, plus', None, None),
    ('Tosha', 'Enough', 'Assez', None, None),
], [
    (1, m(None, 'Juma comes home from school: "Nina njaa!" How is he?', "Juma rentre de l'école : « Nina njaa ! » Comment va-t-il ?", 'Hungry', ['Hungry', 'Thirsty', 'Full', 'Sick'],
          ['Il a faim', 'Il a soif', 'Il a assez mangé', 'Il est malade'], talk=talk('ugo', 'Mama, nina njaa!', False))),
    (5, body(None, 'Una njaa? Gusa tumbo lako.', 'belly', 'woman', 'Hungry? Touch your belly.', "Tu as faim ? Touche ton ventre.")),
    (9, act(None, 'Una kiu? Kunywa maji.', 'water', 'woman', ['sit', 'come', 'kola'], 'Thirsty? Drink water.', "Soif ? Bois de l'eau.")),
    (13, m(None, 'Mama offers more rice. You are full. You say:', 'Maman propose encore du riz. Tu as assez mangé. Tu dis :', 'Asante, nimeshiba',
           ['Asante, nimeshiba', 'Nina njaa sana', 'Zaidi, tafadhali', 'Sijui'])),
    (17, m(None, 'Hamisi wants more food. What does he say?', 'Hamisi veut encore à manger. Que dit-il ?', 'Zaidi, tafadhali', ['Zaidi, tafadhali', 'Tosha', 'Nimeshiba', 'Kwa heri'])),
])

A = 'sw-k6a3-'
A3 = topic(A, [
    ('Wali wa nazi', 'Coconut rice', 'Riz à la noix de coco', None, None),
    ('Pilau', 'Spiced rice', 'Riz épicé', '"Pilau" = rice cooked with spices (cumin, cardamom, cinnamon): the feast dish of the coast.', "« Pilau » = riz cuit aux épices : le plat de fête de la côte."),
    ('Samaki', 'Fish', 'Poisson', None, None),
    ('Maharage', 'Beans', 'Haricots', None, None),
    ('Chapati', 'Flatbread', 'Galette', None, None),
    ('Mandazi', 'Sweet fried bun', 'Beignet sucré', '"Mandazi" = the sweet fried dough (with coconut and cardamom) eaten with morning chai.', "« Mandazi » = le beignet frit (coco et cardamome) mangé avec le chai du matin."),
], [
    (1, m(None, 'A fisherman brings the catch to Mama. What does he bring?', 'Un pêcheur apporte sa pêche à Maman. Qu\'apporte-t-il ?', 'Samaki', ['Samaki', 'Maharage', 'Chapati', 'Mandazi'])),
    (5, m(None, 'For the wedding feast Mama cooks rice with cumin and cardamom. What is it?', 'Pour le festin de mariage, Maman cuit du riz au cumin et à la cardamome. Qu\'est-ce que c\'est ?', 'Pilau',
          ['Pilau', 'Ugali', 'Mandazi', 'Chai'])),
    (9, cook(None, 'Wali wa nazi umeiva. Ulete.', 'food', 'woman', ['plate', 'wood', 'pepper'], 'The coconut rice is cooked: bring it.', "Le riz à la noix de coco est cuit : apporte-le.")),
    (13, m(None, 'Morning chai with a sweet fried bun. Which one?', 'Le chai du matin avec un beignet sucré. Lequel ?', 'Mandazi', ['Mandazi', 'Samaki', 'Pilau', 'Maharage'])),
    (17, ty(None, 'Tell Mama what you want: fish.', 'Dis à Maman ce que tu veux : du poisson.', 'Nataka samaki')),
])

A = 'sw-k6a4-'
A4 = topic(A, [
    ('Kifungua kinywa', 'Breakfast', 'Petit-déjeuner', '"Kifungua kinywa" = the mouth-opener: breakfast.', "« Kifungua kinywa » = ce qui ouvre la bouche : le petit-déjeuner."),
    ('Chakula cha mchana', 'Lunch', 'Déjeuner', None, None),
    ('Chakula cha jioni', 'Dinner', 'Dîner', None, None),
    ('Karibu chakula', 'Come and eat', 'Viens manger', '"Karibu chakula" = welcome to the food: anyone passing by is invited.', "« Karibu chakula » = bienvenue au repas : toute personne qui passe est invitée."),
    ('Tule', "Let's eat", 'Mangeons', None, None),
    ('Mkono wa kulia', 'Right hand', 'Main droite', None, None),
], [
    (1, m(None, 'Mama: "Kifungua kinywa! Chai na mandazi." Which meal?', 'Maman : « Kifungua kinywa ! Chai na mandazi. » Quel repas ?', 'Breakfast', ['Breakfast', 'Lunch', 'Dinner', 'A party'],
          ['Le petit-déjeuner', 'Le déjeuner', 'Le dîner', 'Une fête'])),
    (5, plates(None, 'Chakula cha mchana! Tuko watano.', 5, 'woman', 'Lunch is ready! Five plates.', "Le déjeuner est prêt ! Cinq assiettes.")),
    (9, m(None, 'A neighbour walks past while you eat. What do you say?', 'Un voisin passe pendant que tu manges. Que dis-tu ?', 'Karibu chakula!', ['Karibu chakula!', 'Kwa heri!', 'Shusha hapa!', 'Pole!'],
          ex='Inviting passers-by to eat is good manners; they usually answer "Asante, nimeshiba" or join you.', exf="Inviter les passants à manger est poli ; on répond souvent « Asante, nimeshiba » ou on se joint.")),
    (13, m(None, 'Eating with your hand on the coast, which hand do you use?', 'Si tu manges avec la main sur la côte, laquelle utilises-tu ?', 'Mkono wa kulia', ['Mkono wa kulia', 'Mkono wa kushoto', 'Both', 'Your foot'],
           ['Mkono wa kulia', 'Mkono wa kushoto', 'Les deux', 'Ton pied'], ex='Eat and give things with the right hand.', exf="On mange et on donne avec la main droite.")),
    (17, cook(None, 'Chakula cha jioni! Chukua, ukae. Tule!', 'eat', 'woman', ['sit', 'stand', 'water'], 'Dinner: let us eat!', "Le dîner : mangeons !")),
])

A5 = revision('sw-k6a5-', [A1, A2, A3, A4])

A6 = day('sw-k6a6-', [
    (1, m(None, 'Family dinner tonight. Zawadi: "Njoo, tupike!" What do you do?', "Dîner de famille ce soir. Zawadi : « Njoo, tupike ! » Que fais-tu ?", 'Help her cook', ['Help her cook', 'Go to sleep', 'Go to school', 'Go shopping'],
          ['L\'aider à cuisiner', 'Aller dormir', "Aller à l'école", 'Faire les courses'])),
    (4, kput(None, 'Weka kuni motoni.', 'wood', 'fire', 'woman', [('wood', 'table'), ('pepper', 'fire'), ('plate', 'pot')], 'Wood on the fire.', "Du bois dans le feu.")),
    (7, kput(None, 'Weka pilipili kwenye mchuzi.', 'pepper', 'pot', 'woman', [('pepper', 'table'), ('salt', 'fire'), ('wood', 'pot')], 'Pepper into the stew.', "Le piment dans la sauce.")),
    (10, plates(None, 'Tuko sita. Lete sahani sita.', 6, 'woman', 'Six of us.', "Nous sommes six.")),
    (13, cook(None, 'Wali umeiva. Ulete.', 'food', 'woman', ['plate', 'wood', 'pepper'], 'Bring the rice.', "Apporte le riz.")),
    (16, m(None, 'Mzee Bakari passes the door. You call:', 'Mzee Bakari passe devant la porte. Tu l\'appelles :', 'Karibu chakula, Mzee!', ['Karibu chakula, Mzee!', 'Mambo, Mzee!', 'Shusha hapa!', 'Bei gani?'])),
    (19, m(None, 'After dinner Juma says "Nimeshiba!" How is he?', 'Après le dîner, Juma dit « Nimeshiba ! » Comment va-t-il ?', 'Full', ['Full', 'Hungry', 'Thirsty', 'Lost'],
           ['Rassasié', 'Affamé', 'Assoiffé', 'Perdu'])),
], [A1, A2, A3, A4])

A7 = boss('sw-k6a7-',
          kput(None, 'Mtihani! Weka chumvi kwenye mchuzi.', 'salt', 'pot', 'woman', [('salt', 'table'), ('pepper', 'fire'), ('wood', 'pot')],
               "The cook's test: salt into the stew.", "L'épreuve du cuisinier : le sel dans la sauce."),
          m(None, 'Mama tastes: "Wewe ni mpishi hodari!" What are you?', 'Maman goûte : « Wewe ni mpishi hodari ! » Que es-tu ?', 'A great cook',
            ['A great cook', 'A clever student', 'A trader', 'A drummer'], ['Un grand cuisinier', 'Un élève doué', 'Un commerçant', 'Un tambourineur'],
            ex='"Mpishi" = cook. Your new title!', exf="« Mpishi » = cuisinier. Ton nouveau titre !"),
          [A1, A2, A3, A4], A6)

S1 = [('sw-k6a-1', 'Tupike! Cooking with Mama', 'Tupike ! Cuisiner avec Maman', A1),
      ('sw-k6a-2', 'Nina njaa: hungry, thirsty, full', 'Nina njaa : faim, soif, rassasié', A2),
      ('sw-k6a-3', 'Chakula cha pwani: coast food', 'Chakula cha pwani : la cuisine de la côte', A3),
      ('sw-k6a-4', 'Milo: meals of the day', 'Milo : les repas de la journée', A4),
      ('sw-k6a-5', 'Revision: the kitchen chest', 'Révision : le coffre de la cuisine', A5),
      ('sw-k6a-6', 'Chakula cha familia: family dinner', 'Chakula cha familia : le dîner de famille', A6),
      ('sw-k6a-7', 'Mtihani wa mpishi: the cook\'s test', "Mtihani wa mpishi : l'épreuve du cuisinier", A7)]

# ══ Section 2: daily routine ═════════════════════════════════════════════════════════════════════════════════
A = 'sw-k6b1-'
B1 = topic(A, [
    ('Amka', 'Wake up', 'Réveille-toi', None, None),
    ('Osha uso', 'Wash your face', 'Lave-toi le visage', None, None),
    ('Piga mswaki', 'Brush your teeth', 'Brosse-toi les dents', '"Mswaki" = toothbrush (once a stick from the mswaki tree).', "« Mswaki » = brosse à dents (autrefois une branche de l'arbre mswaki)."),
    ('Vaa', 'Get dressed, put on', "Habille-toi, mets", None, None),
    ('Oga', 'Take a shower, bathe', 'Prends une douche', None, None),
    ('Sare', 'School uniform', "Uniforme d'école", None, None),
], [
    (1, m(None, 'Dawn. Mama calls into the room: "Amka!" What does she want?', "L'aube. Maman appelle dans la chambre : « Amka ! » Que veut-elle ?", 'You to wake up',
          ['You to wake up', 'You to sleep', 'You to eat', 'You to sing'], ['Que tu te réveilles', 'Que tu dormes', 'Que tu manges', 'Que tu chantes'], talk=talk('woman', 'Amka! Kumekucha!', True))),
    (4, room(None, 'Kumekucha. Zima taa.', 'lamp', 'closed', 'on', 'It has dawned: put out the lamp.', "Le jour s'est levé : éteins la lampe.")),
    (8, m(None, 'After you wake up, what do you do with your mswaki?', 'Après le réveil, que fais-tu avec ton mswaki ?', 'Brush your teeth', ['Brush your teeth', 'Comb your hair', 'Sweep the floor', 'Write'],
          ['Te brosser les dents', 'Te coiffer', 'Balayer', 'Écrire'])),
    (12, room(None, 'Fungua mlango, tafadhali.', 'door', 'closed', 'off', 'Open the door for the morning air.', "Ouvre la porte pour l'air du matin.")),
    (16, m(None, 'Mama: "Vaa sare yako, twende shule." What do you put on?', 'Maman : « Vaa sare yako, twende shule. » Que mets-tu ?', 'Your school uniform', ['Your school uniform', 'Your kanga', 'Your shoes only', 'A hat'],
           ["Ton uniforme d'école", 'Ta kanga', 'Seulement tes chaussures', 'Un chapeau'])),
])

A = 'sw-k6b2-'
B2 = topic(A, [
    ('Fagia', 'Sweep', 'Balaie', None, None),
    ('Osha vyombo', 'Wash the dishes', 'Lave la vaisselle', None, None),
    ('Chota maji', 'Fetch water', "Va chercher de l'eau", None, None),
    ('Saidia', 'Help', 'Aide', None, None),
    ('Kazi', 'Work, chore', 'Travail, corvée', None, None),
    ('Ufagio', 'Broom', 'Balai', None, None),
], [
    (1, m(None, 'Zawadi has an ufagio in her hand. What will she do?', 'Zawadi a un ufagio à la main. Que va-t-elle faire ?', 'Sweep', ['Sweep', 'Cook', 'Read', 'Sleep'], ['Balayer', 'Cuisiner', 'Lire', 'Dormir'])),
    (5, act(None, 'Chota maji, tafadhali.', 'water', 'woman', ['sit', 'come', 'kola'], 'Fetch water.', "Va chercher de l'eau.")),
    (9, act(None, 'Nisaidie! Beba kikapu.', 'basket', 'woman', ['sit', 'water', 'kola'], '"Nisaidie" = help me.', "« Nisaidie » = aide-moi.")),
    (13, m(None, 'After dinner Mama says "Osheni vyombo." What must the children do?', 'Après le dîner, Maman dit « Osheni vyombo. » Que doivent faire les enfants ?', 'Wash the dishes',
           ['Wash the dishes', 'Go to bed', 'Sweep outside', 'Buy bread'], ['Laver la vaisselle', 'Aller au lit', 'Balayer dehors', 'Acheter du pain'])),
    (17, m(None, 'Juma finishes his chores: "Kazi imekwisha!" What happened?', 'Juma finit ses corvées : « Kazi imekwisha ! » Que s\'est-il passé ?', 'The work is done', ['The work is done', 'He lost his job', 'He is tired', 'He is late'],
           ['Le travail est fini', 'Il a perdu son travail', 'Il est fatigué', 'Il est en retard'])),
])

A = 'sw-k6b3-'
B3 = topic(A, [
    ('Umekula?', 'Have you eaten?', 'As-tu mangé ?', '"Umekula?" = have you eaten? A caring question, like a greeting.', "« Umekula ? » = as-tu mangé ? Une question attentionnée, comme une salutation."),
    ('Nimekula', 'I have eaten', "J'ai mangé", None, None),
    ('Bado', 'Not yet', 'Pas encore', None, None),
    ('Sasa hivi', 'Right now', 'Tout de suite', None, None),
    ('Baadaye', 'Later', 'Plus tard', None, None),
    ('Mapema', 'Early', 'Tôt', None, None),
], [
    (1, m(None, 'Mzee Bakari asks "Umekula?" What does he want to know?', 'Mzee Bakari demande « Umekula ? » Que veut-il savoir ?', 'If you have eaten', ['If you have eaten', 'If you are sick', 'Where you live', 'Your age'],
          ['Si tu as mangé', 'Si tu es malade', 'Où tu habites', 'Ton âge'], talk=talk('elder', 'Umekula, mwanangu?', False, 'Nimekula, Mzee!'))),
    (5, ty(None, 'Answer: I have eaten.', "Réponds : j'ai mangé.", 'Nimekula')),
    (9, m(None, 'You have NOT eaten yet. What do you answer?', "Tu n'as PAS encore mangé. Que réponds-tu ?", 'Bado', ['Bado', 'Nimekula', 'Nimeshiba', 'Tosha'])),
    (13, m(None, 'Mama: "Tutakula baadaye." When will you eat?', 'Maman : « Tutakula baadaye. » Quand mangerez-vous ?', 'Later', ['Later', 'Right now', 'Yesterday', 'Never'], ['Plus tard', 'Tout de suite', 'Hier', 'Jamais'])),
    (17, act(None, 'Njoo sasa hivi!', 'come', 'woman', ['sit', 'stand', 'kola'], '"Sasa hivi" = right now.', "« Sasa hivi » = tout de suite.")),
])

A = 'sw-k6b4-'
B4 = topic(A, [
    ('Kitanda', 'Bed', 'Lit', None, None),
    ('Lala', 'Sleep', 'Dors', None, None),
    ('Ndoto', 'Dream', 'Rêve', None, None),
    ('Ndoto njema', 'Sweet dreams', 'Fais de beaux rêves', None, None),
    ('Chandarua', 'Mosquito net', 'Moustiquaire', None, None),
    ('Saa nne', '10 o\'clock (at night)', '22 heures', '"Saa nne usiku" = 10 pm: Swahili hours count from dawn and from dusk (saa moja = 7 o\'clock, saa nne = 10 o\'clock).',
     "« Saa nne usiku » = 22 h : l'heure swahili compte depuis le lever du jour (saa moja = 7 h)."),
], [
    (1, m(None, 'Swahili time counts hours from 6 am. So "saa moja asubuhi" is ...', "L'heure swahili compte depuis 6 h. Donc « saa moja asubuhi », c'est ...", '7 am', ['7 am', '1 am', '1 pm', '6 am'],
          ['7 h', '1 h', '13 h', '6 h'], ex='Saa moja = the first hour after sunrise (7:00). Saa nne usiku = 10 pm.', exf="Saa moja = la première heure après le lever du soleil (7 h). Saa nne usiku = 22 h.")),
    (5, room(None, 'Ni usiku. Funga mlango.', 'door', 'open', 'on', 'Night: close the door.', "La nuit : ferme la porte.")),
    (9, m(None, 'Before sleeping by the coast, what do you put over the bed?', 'Avant de dormir sur la côte, que mets-tu au-dessus du lit ?', 'Chandarua', ['Chandarua', 'Kitenge', 'Sufuria', 'Ufagio'],
          ex='"Chandarua" = mosquito net: it keeps away the mosquitoes that bring malaria.', exf="« Chandarua » = moustiquaire : elle éloigne les moustiques du paludisme.")),
    (13, room(None, 'Zima taa. Lala salama.', 'lamp', 'open', 'on', 'Lamp off, sleep well.', "Éteins la lampe, dors bien.")),
    (17, m(None, 'Zawadi says "Usiku mwema! Ndoto njema!" What does she wish?', 'Zawadi dit « Usiku mwema ! Ndoto njema ! » Que souhaite-t-elle ?', 'Good night and sweet dreams',
           ['Good night and sweet dreams', 'Good morning', 'Get well soon', 'Have a good trip'], ['Bonne nuit et beaux rêves', 'Bonjour', 'Guéris vite', 'Bon voyage'],
           talk=talk('woman', 'Usiku mwema! Ndoto njema!', True, 'Nawe pia!'))),
])

B5 = revision('sw-k6b5-', [B1, B2, B3, B4])

B6 = day('sw-k6b6-', [
    (1, room(None, 'Amka! Zima taa.', 'lamp', 'closed', 'on', 'Wake up: lamp off.', "Réveille-toi : éteins la lampe.")),
    (4, m(None, 'First: brush your teeth. In Swahili:', "D'abord : brosse-toi les dents. En swahili :", 'Piga mswaki', ['Piga mswaki', 'Osha vyombo', 'Fagia', 'Lala'])),
    (7, act(None, 'Chota maji, tafadhali.', 'water', 'woman', ['sit', 'come', 'kola'], 'Morning chore: water.', "Corvée du matin : l'eau.")),
    (10, m(None, 'Mzee Bakari: "Umekula?" You had breakfast:', 'Mzee Bakari : « Umekula ? » Tu as pris le petit-déjeuner :', 'Nimekula, Mzee', ['Nimekula, Mzee', 'Bado', 'Nina njaa', 'Sijui'])),
    (13, act(None, 'Nisaidie! Beba kikapu.', 'basket', 'woman', ['sit', 'water', 'kola'], 'Help Zawadi.', "Aide Zawadi.")),
    (16, room(None, 'Ni usiku. Funga mlango.', 'door', 'open', 'on', 'Night: close the door.', "La nuit : ferme la porte.")),
    (19, m(None, 'Bedtime. Mama says "Lala salama!" You answer:', "L'heure du coucher. Maman dit « Lala salama ! » Tu réponds :", 'Nawe pia, Mama!', ['Nawe pia, Mama!', 'Hodi, Mama!', 'Nimekula!', 'Bei gani?'])),
], [B1, B2, B3, B4])

B7 = boss('sw-k6b7-',
          m(None, 'The routine test. Put them in order: morning first.', "L'épreuve de la routine. Dans l'ordre : le matin d'abord.", 'Amka, piga mswaki, kula, lala',
            ['Amka, piga mswaki, kula, lala', 'Lala, kula, amka, piga mswaki', 'Kula, lala, amka, piga mswaki', 'Piga mswaki, lala, amka, kula']),
          m(None, 'Mama: "Wewe ni mtoto msaidizi!" What are you?', 'Maman : « Wewe ni mtoto msaidizi ! » Que es-tu ?', 'A helpful child', ['A helpful child', 'A lazy child', 'A sick child', 'A late child'],
            ['Un enfant serviable', 'Un enfant paresseux', 'Un enfant malade', 'Un enfant en retard']),
          [B1, B2, B3, B4], B6)

S2 = [('sw-k6b-1', 'Amka! Waking up', 'Amka ! Le réveil', B1),
      ('sw-k6b-2', 'Kazi za nyumbani: chores', 'Kazi za nyumbani : les corvées', B2),
      ('sw-k6b-3', 'Umekula? Have you eaten?', 'Umekula ? As-tu mangé ?', B3),
      ('sw-k6b-4', 'Lala salama: bedtime', "Lala salama : l'heure du coucher", B4),
      ('sw-k6b-5', 'Revision: the routine chest', 'Révision : le coffre de la routine', B5),
      ('sw-k6b-6', 'Siku nzima nyumbani: a whole day at home', 'Siku nzima nyumbani : une journée à la maison', B6),
      ('sw-k6b-7', 'Mtihani wa nyumbani: the routine test', "Mtihani wa nyumbani : l'épreuve de la routine", B7)]

# ══ Section 3: around the house ══════════════════════════════════════════════════════════════════════════════
A = 'sw-k6c1-'
C1 = topic(A, [
    ('Ndani', 'Inside', 'Dedans', None, None),
    ('Nje', 'Outside', 'Dehors', None, None),
    ('Uani', 'In the courtyard', 'Dans la cour', '"Uani" = in the courtyard: coast houses are built around an open court.', "« Uani » = dans la cour : les maisons de la côte entourent une cour ouverte."),
    ('Dirisha', 'Window', 'Fenêtre', None, None),
    ('Paa', 'Roof', 'Toit', None, None),
    ('Ngazi', 'Stairs, ladder', 'Escalier, échelle', None, None),
], [
    (1, m(None, 'Mama: "Watoto, chezeni nje!" Where should the children play?', 'Maman : « Watoto, chezeni nje ! » Où les enfants doivent-ils jouer ?', 'Outside', ['Outside', 'Inside', 'In bed', 'In the kitchen'],
          ['Dehors', 'Dedans', 'Au lit', 'À la cuisine'])),
    (5, room(None, 'Mvua! Funga mlango, tukae ndani.', 'door', 'open', 'off', 'Rain: close the door and stay inside.', "La pluie : ferme la porte et restons dedans.")),
    (9, m(None, 'In an old Lamu house, the family sits in the open centre. Where?', 'Dans une vieille maison de Lamu, la famille s\'assoit au centre ouvert. Où ?', 'Uani', ['Uani', 'Paani', 'Sokoni', 'Shuleni'])),
    (13, room(None, 'Kuna giza ndani. Washa taa.', 'lamp', 'open', 'off', 'Dark inside: lamp on.', "Il fait sombre dedans : allume la lampe.")),
    (17, m(None, 'Juma climbs up to the roof terrace. What does he use?', 'Juma monte sur la terrasse du toit. Qu\'utilise-t-il ?', 'Ngazi', ['Ngazi', 'Dirisha', 'Mlango', 'Kitanda'])),
])

A = 'sw-k6c2-'
C2 = topic(A, [
    ('Kitanda', 'Bed', 'Lit', None, None),
    ('Kabati', 'Cupboard', 'Placard', None, None),
    ('Mkeka', 'Woven mat', 'Natte', '"Mkeka" = the woven palm mat people sit and pray on.', "« Mkeka » = la natte de palme tressée pour s'asseoir et prier."),
    ('Kioo', 'Mirror, glass', 'Miroir, verre', None, None),
    ('Mto', 'Pillow', 'Oreiller', '"Mto" = pillow, and also river!', "« Mto » = oreiller, et aussi rivière !"),
    ('Kiti', 'Chair', 'Chaise', None, None),
], [
    (1, m(None, 'Guests sit on the floor on a woven palm mat. What is it?', 'Les invités s\'assoient par terre sur une natte de palme. Qu\'est-ce que c\'est ?', 'Mkeka', ['Mkeka', 'Kabati', 'Kioo', 'Kitanda'])),
    (5, act(None, 'Kaa kitini.', 'sit', 'elder', ['stand', 'come', 'water'], '"Kitini" = on the chair.', "« Kitini » = sur la chaise.")),
    (9, m(None, 'Zawadi looks at her new kanga in the ...', 'Zawadi regarde sa nouvelle kanga dans le ...', 'Kioo', ['Kioo', 'Mto', 'Mkeka', 'Kabati'])),
    (13, m(None, '"Mto" has two meanings. Which pair is right?', '« Mto » a deux sens. Quelle paire est juste ?', 'Pillow and river', ['Pillow and river', 'Bed and chair', 'Cup and plate', 'Door and window'],
           ['Oreiller et rivière', 'Lit et chaise', 'Tasse et assiette', 'Porte et fenêtre'])),
    (17, act(None, 'Simama kutoka kitandani!', 'stand', 'woman', ['sit', 'come', 'water'], '"Kutoka kitandani" = out of bed.', "« Kutoka kitandani » = hors du lit.", seated=True)),
])

A = 'sw-k6c3-'
C3 = topic(A, [
    ('Paka', 'Cat', 'Chat', '"Paka" = cat: Lamu is famous for its many thin cats.', "« Paka » = chat : Lamu est célèbre pour ses nombreux chats."),
    ('Mbwa', 'Dog', 'Chien', None, None),
    ('Kuku', 'Chicken', 'Poule', None, None),
    ('Mbuzi', 'Goat', 'Chèvre', None, None),
    ('Ng\'ombe', 'Cow', 'Vache', None, None),
    ('Ndege', 'Bird, plane', 'Oiseau, avion', '"Ndege" = bird AND aeroplane.', "« Ndege » = oiseau ET avion."),
], [
    (1, m(None, 'Something says "meow" in the lane. What is it?', 'Quelque chose fait « miaou » dans la ruelle. Qu\'est-ce que c\'est ?', 'Paka', ['Paka', 'Mbwa', 'Kuku', 'Mbuzi'])),
    (5, m(None, 'The kuku lays eggs in the courtyard. What is a kuku?', 'La kuku pond des œufs dans la cour. Qu\'est-ce qu\'une kuku ?', 'A chicken', ['A chicken', 'A goat', 'A dog', 'A cat'],
          ['Une poule', 'Une chèvre', 'Un chien', 'Un chat'])),
    (9, m(None, 'Juma points up: "Ndege!" It has wings and an engine. What is it?', 'Juma montre le ciel : « Ndege ! » Elle a des ailes et un moteur. Qu\'est-ce que c\'est ?', 'An aeroplane',
          ['An aeroplane', 'A bird', 'A boat', 'A car'], ['Un avion', 'Un oiseau', 'Un bateau', 'Une voiture'])),
    (13, m(None, 'Which animal gives milk on the farm?', 'Quel animal donne du lait à la ferme ?', "Ng'ombe", ["Ng'ombe", 'Paka', 'Kuku', 'Ndege'])),
    (17, m(None, 'The mbuzi eats Mama\'s cassava leaves! What is it?', 'La mbuzi mange les feuilles de manioc de Maman ! Qu\'est-ce que c\'est ?', 'A goat', ['A goat', 'A cow', 'A dog', 'A bird'],
           ['Une chèvre', 'Une vache', 'Un chien', 'Un oiseau'])),
])

A = 'sw-k6c4-'
C4 = topic(A, [
    ('Iko wapi?', 'Where is it?', 'Où est-il ?', None, None),
    ('Yuko wapi?', 'Where is he / she?', 'Où est-il / elle ?', '"Yuko" for people and animals, "iko / kiko" for things.', "« Yuko » pour les personnes et animaux, « iko / kiko » pour les choses."),
    ('Hapa', 'Here', 'Ici', None, None),
    ('Pale', 'There', 'Là-bas', None, None),
    ('Karibu na', 'Next to', 'À côté de', None, None),
    ('Nyuma ya', 'Behind', 'Derrière', None, None),
], [
    (1, m(None, 'Zawadi: "Paka yuko wapi?" "Yuko chini ya kiti." Where is the cat?', 'Zawadi : « Paka yuko wapi ? » « Yuko chini ya kiti. » Où est le chat ?', 'Under the chair',
          ['Under the chair', 'On the table', 'In the basket', 'Behind the door'], ['Sous la chaise', 'Sur la table', 'Dans le panier', 'Derrière la porte'])),
    (5, put(None, 'Weka mkate juu ya meza.', 'bread', 'shelf', 'woman', [('bread', 'bench'), ('eggs', 'shelf'), ('oil', 'basket')], 'Bread on the table.', "Le pain sur la table.")),
    (9, put(None, 'Weka mayai ndani ya kikapu.', 'eggs', 'basket', 'ugo', [('eggs', 'shelf'), ('oil', 'basket'), ('soap', 'bench')], 'Eggs in the basket.', "Les œufs dans le panier.")),
    (13, m(None, '"Mbwa yuko nyuma ya nyumba." Where is the dog?', '« Mbwa yuko nyuma ya nyumba. » Où est le chien ?', 'Behind the house', ['Behind the house', 'In the house', 'On the roof', 'At school'],
           ['Derrière la maison', 'Dans la maison', 'Sur le toit', "À l'école"])),
    (17, put(None, 'Weka mchele chini ya benchi.', 'rice', 'bench', 'elder', [('rice', 'basket'), ('sugar', 'bench'), ('bread', 'shelf')], 'Rice under the bench.', "Le riz sous le banc.")),
])

C5 = revision('sw-k6c5-', [C1, C2, C3, C4])

C6 = day('sw-k6c6-', [
    (1, m(None, 'Tidying the house. Mama: "Paka yuko wapi?" He is under the bed:', 'On range la maison. Maman : « Paka yuko wapi ? » Il est sous le lit :', 'Yuko chini ya kitanda',
          ['Yuko chini ya kitanda', 'Iko juu ya meza', 'Yuko sokoni', 'Hapana'])),
    (4, room(None, 'Fungua mlango.', 'door', 'closed', 'off', 'Open the door.', "Ouvre la porte.")),
    (7, put(None, 'Weka sabuni juu ya meza.', 'soap', 'shelf', 'woman', [('soap', 'basket'), ('bread', 'shelf'), ('eggs', 'bench')], 'Soap on the table.', "Le savon sur la table.")),
    (10, act(None, 'Kaa kitini.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit on the chair.', "Assieds-toi sur la chaise.")),
    (13, m(None, 'The goat is in the courtyard! Where?', 'La chèvre est dans la cour ! Où ?', 'Uani', ['Uani', 'Ndani ya kabati', 'Kitandani', 'Paani'])),
    (16, put(None, 'Weka mafuta chini ya benchi.', 'oil', 'bench', 'ugo', [('oil', 'shelf'), ('soap', 'bench'), ('sugar', 'basket')], 'Oil under the bench.', "L'huile sous le banc.")),
    (19, room(None, 'Kazi imekwisha. Zima taa.', 'lamp', 'open', 'on', 'Work done: lamp off.', "Travail fini : éteins la lampe.")),
], [C1, C2, C3, C4])

C7 = boss('sw-k6c7-',
          m(None, 'The house test. "Kuku yuko wapi?" She is outside:', "L'épreuve de la maison. « Kuku yuko wapi ? » Elle est dehors :", 'Yuko nje', ['Yuko nje', 'Iko ndani ya sufuria', 'Yuko shuleni', 'Iko mezani']),
          m(None, 'Mama: "Unaijua nyumba yetu vizuri!" What do you know well?', 'Maman : « Unaijua nyumba yetu vizuri ! » Que connais-tu bien ?', 'Our house', ['Our house', 'The school', 'The sea', 'The market'],
            ['Notre maison', "L'école", 'La mer', 'Le marché']),
          [C1, C2, C3, C4], C6)

S3 = [('sw-k6c-1', 'Ndani na nje: inside and outside', 'Ndani na nje : dedans et dehors', C1),
      ('sw-k6c-2', 'Vitu vya nyumbani: furniture', 'Vitu vya nyumbani : les meubles', C2),
      ('sw-k6c-3', 'Wanyama: animals', 'Wanyama : les animaux', C3),
      ('sw-k6c-4', 'Iko wapi? Where things are', 'Iko wapi ? Où sont les choses', C4),
      ('sw-k6c-5', 'Revision: the house chest', 'Révision : le coffre de la maison', C5),
      ('sw-k6c-6', 'Kupanga nyumba: tidying the house', 'Kupanga nyumba : ranger la maison', C6),
      ('sw-k6c-7', 'Mtihani wa nyumba: the house test', "Mtihani wa nyumba : l'épreuve de la maison", C7)]

if __name__ == '__main__':
    sk.write(START, END, 6, {1: S1, 2: S2, 3: S3})
