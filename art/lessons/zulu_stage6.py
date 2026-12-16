"""Zulu stage 6, Ekhishini likaMama (Mama's kitchen): 3 sections x 7 lessons (12/13, notes/zulu-plan.md).
  1 Cooking (put things in the stew / the fire / on the table, hungry / thirsty / full, Zulu food, meals)
  2 Daily routine (waking in Nomsa's room, chores, Usudlile?, bedtime)
  3 Around the house (inside / outside, the yard and the isibaya, furniture, animals, where things are)
Scenes: kitchen (put mode + counting plates), body (belly), Nomsa's room, the shop shelves (on / in / under).
Run AFTER zulu_stage5.py:  python art/lessons/zulu_stage6.py      Every line needs native review.
Zulu food: uphuthu + amasi, isijingi (pumpkin and maize), umngqusho (samp and beans), ujeqe (steamed bread), imifino, inyama."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


zk, z3, z4, z5 = load('zk', 'zulu_kit.py'), load('z3', 'zulu_stage3.py'), load('z4', 'zulu_stage4.py'), load('z5', 'zulu_stage5.py')
m, ty, talk, room, act, WHO = zk.m, zk.ty, zk.talk, zk.room, zk.act, zk.WHO
topic, day, revision, boss = zk.topic, zk.day, zk.revision, zk.boss
cook, count, put, body = z3.cook, z3.count, z4.put, z5.body
START, END = '  // >>> stage-6 (art/lessons/zulu_stage6.py)', '  // <<< stage-6'

# labels must match KITCHEN_PLACES + the put actions in ActStage.tsx (same as swahili_stage6.py)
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
A = 'zu-k6a1-'
A1 = topic(A, [
    ('Pheka', 'Cook', 'Cuisine', None, None),
    ('Emlilweni', 'In the fire', 'Dans le feu', '"Umlilo" = fire, "emlilweni" = in the fire (e- ... -ini = in).', "« Umlilo » = feu, « emlilweni » = dans le feu (e- ... -ini = dans)."),
    ('Govuza', 'Stir', 'Remue', None, None),
    ('Ibhodwe', 'Pot', 'Marmite', '"Ibhodwe" = the cooking pot; the black three-legged pot sits right on the fire.', "« Ibhodwe » = la marmite ; la marmite noire à trois pieds va directement sur le feu."),
    ('Faka', 'Put in', 'Mets dedans', None, None),
    ('Etafuleni', 'On the table', 'Sur la table', None, None),
], [
    (1, m(None, "Nomsa is in Mama's kitchen. What does she say?", "Nomsa est dans la cuisine de Maman. Que dit-elle ?", "Come, let's cook!",
          ["Come, let's cook!", "Come, let's go to school!", "Come, let's dance!", "Come, let's sleep!"],
          ['Viens, cuisinons !', "Viens, allons à l'école !", 'Viens, dansons !', 'Viens, dormons !'],
          ex='"Woza" = come, "sipheke" = let us cook.', exf="« Woza » = viens, « sipheke » = cuisinons.", talk=talk('woman', 'Woza, sipheke!', True))),
    (3, kput(None, 'Faka izinkuni emlilweni.', 'wood', 'fire', 'woman', [('wood', 'pot'), ('salt', 'fire'), ('plate', 'table')],
             '"Faka" = put in, "emlilweni" = in the fire. Tap the wood, then the fire.', "« Faka » = mets, « emlilweni » = dans le feu. Touche le bois, puis le feu.")),
    (6, kput(None, 'Faka usawoti esitshulwini.', 'salt', 'pot', 'woman', [('salt', 'fire'), ('pepper', 'pot'), ('salt', 'table')],
             '"Esitshulwini" = into the stew: the pot on the fire.', "« Esitshulwini » = dans le ragoût : la marmite sur le feu.")),
    (9, kput(None, 'Faka upelepele esitshulwini, ngicela.', 'pepper', 'pot', 'woman', [('pepper', 'fire'), ('salt', 'pot'), ('wood', 'fire')], 'Pepper into the stew.', "Le piment dans le ragoût.")),
    (12, m(None, 'Nomsa says "Govuza kancane." What should you do?', 'Nomsa dit « Govuza kancane. » Que dois-tu faire ?', 'Stir it slowly',
           ['Stir it slowly', 'Eat it fast', 'Throw it away', 'Sell it'], ['La remuer doucement', 'La manger vite', 'La jeter', 'La vendre'])),
    (15, kput(None, 'Beka amapuleti etafuleni.', 'plate', 'table', 'woman', [('plate', 'fire'), ('salt', 'table'), ('pepper', 'table')], 'Plates on the table.', "Les assiettes sur la table.")),
    (18, plates(None, 'Sibathathu. Letha amapuleti amathathu.', 3, 'woman', 'Three people, three plates.', "Trois personnes, trois assiettes.")),
])

A = 'zu-k6a2-'
A2 = topic(A, [
    ('Ngilambile', "I'm hungry", "J'ai faim", None, None),
    ('Ngomile', "I'm thirsty", "J'ai soif", None, None),
    ('Ngisuthi', "I'm full", "J'ai assez mangé", None, None),
    ('Dla', 'Eat', 'Manger', None, None),
    ('Okunye', 'Some more', 'Encore', None, None),
    ('Kwanele', "That's enough", "C'est assez", None, None),
], [
    (1, m(None, 'Sipho comes home from school: "Ngilambile!" How is he?', "Sipho rentre de l'école : « Ngilambile ! » Comment va-t-il ?", 'Hungry', ['Hungry', 'Thirsty', 'Full', 'Sick'],
          ['Il a faim', 'Il a soif', 'Il a assez mangé', 'Il est malade'], talk=talk('ugo', 'Mama, ngilambile!', False))),
    (5, body(None, 'Ulambile? Thinta isisu sakho.', 'belly', 'woman', 'Hungry? Touch your belly.', "Tu as faim ? Touche ton ventre.")),
    (9, act(None, 'Womile? Phuza amanzi.', 'water', 'woman', ['sit', 'come', 'kola'], 'Thirsty? Drink water.', "Soif ? Bois de l'eau.")),
    (13, m(None, 'Mama offers more food. You are full. You say:', 'Maman propose encore à manger. Tu as assez mangé. Tu dis :', 'Ngiyabonga, ngisuthi',
           ['Ngiyabonga, ngisuthi', 'Ngilambile kakhulu', 'Ngicela okunye', 'Angazi'])),
    (17, m(None, 'Themba wants more food. What does he say?', 'Themba veut encore à manger. Que dit-il ?', 'Ngicela okunye', ['Ngicela okunye', 'Kwanele', 'Ngisuthi', 'Sala kahle'])),
])

A = 'zu-k6a3-'
A3 = topic(A, [
    ('Isijingi', 'Pumpkin and maize porridge', 'Bouillie de courge et maïs', '"Isijingi" = pumpkin cooked with maize meal: sweet, soft and orange.', "« Isijingi » = courge cuite avec de la farine de maïs : douce et orange."),
    ('Umngqusho', 'Samp and beans', 'Maïs concassé et haricots', '"Umngqusho" = samp (crushed dried maize) cooked slowly with beans.', "« Umngqusho » = maïs séché concassé cuit lentement avec des haricots."),
    ('Ujeqe', 'Steamed bread', 'Pain cuit à la vapeur', None, None),
    ('Inyama', 'Meat', 'Viande', None, None),
    ('Imifino', 'Wild greens', 'Légumes verts sauvages', None, None),
    ('Ubhontshisi', 'Beans', 'Haricots', None, None),
], [
    (1, m(None, 'Mama cooks pumpkin with maize meal. What is it?', "Maman cuit de la courge avec de la farine de maïs. Qu'est-ce que c'est ?", 'Isijingi', ['Isijingi', 'Ujeqe', 'Inyama', 'Amasi'])),
    (5, m(None, 'For a big family day Mama cooks crushed maize with beans for hours. What is it?', "Pour une grande journée de famille, Maman cuit du maïs concassé avec des haricots pendant des heures. Qu'est-ce que c'est ?", 'Umngqusho',
          ['Umngqusho', 'Ujeqe', 'Imifino', 'Itiye'])),
    (9, cook(None, 'Uphuthu luvuthiwe. Lulethe.', 'food', 'woman', ['plate', 'wood', 'pepper'], 'The porridge is cooked: bring it.', "La bouillie est cuite : apporte-la.")),
    (13, m(None, 'Uphuthu with sour milk is a favourite. What is the sour milk?', 'Uphuthu avec du lait caillé, un régal. Comment dit-on lait caillé ?', 'Amasi', ['Amasi', 'Ujeqe', 'Inyama', 'Umngqusho'],
           ex='Amasi is milk left to sour in a gourd or pot; mixed with crumbly uphuthu it is a classic Zulu meal.', exf="L'amasi est du lait laissé cailler ; avec l'uphuthu émietté, c'est un plat zoulou classique.")),
    (17, ty(None, 'Tell Mama what you want: meat.', 'Dis à Maman ce que tu veux : de la viande.', 'Ngifuna inyama')),
])

A = 'zu-k6a4-'
A4 = topic(A, [
    ('Ukudla kwasekuseni', 'Breakfast', 'Petit-déjeuner', '"Ukudla kwasekuseni" = the food of the morning.', "« Ukudla kwasekuseni » = la nourriture du matin."),
    ('Ukudla kwasemini', 'Lunch', 'Déjeuner', None, None),
    ('Ukudla kwakusihlwa', 'Dinner', 'Dîner', None, None),
    ('Masidle', "Let's eat", 'Mangeons', None, None),
    ('Isitsha', 'Bowl, dish', 'Bol, plat', None, None),
    ('Ngezandla zombili', 'With both hands', 'À deux mains', None, None),
], [
    (1, m(None, 'Mama: "Ukudla kwasekuseni! Itiye nesinkwa." Which meal?', 'Maman : « Ukudla kwasekuseni ! Itiye nesinkwa. » Quel repas ?', 'Breakfast', ['Breakfast', 'Lunch', 'Dinner', 'A party'],
          ['Le petit-déjeuner', 'Le déjeuner', 'Le dîner', 'Une fête'])),
    (5, plates(None, 'Ukudla kwasemini! Sibahlanu.', 5, 'woman', 'Lunch is ready! Five plates.', "Le déjeuner est prêt ! Cinq assiettes.")),
    (9, m(None, 'A neighbour walks past while you eat. What do you say?', 'Un voisin passe pendant que tu manges. Que dis-tu ?', 'Woza udle!', ['Woza udle!', 'Sala kahle!', 'Ngicela ukwehla lapha!', 'Uxolo!'],
          ex='Inviting a passer-by to share the food is good manners.', exf="Inviter un passant à partager le repas est poli.")),
    (13, m(None, 'Mkhulu passes you a dish. How do you take it?', 'Mkhulu te passe un plat. Comment le prends-tu ?', 'Ngezandla zombili', ['Ngezandla zombili', 'With one finger', 'With your foot', 'You leave it'],
           ['Ngezandla zombili', 'Avec un doigt', 'Avec le pied', 'Tu le laisses'], ex='Take things from an elder with both hands, or with the right hand touching the left arm: it shows respect.',
           exf="On prend ce que donne un ancien à deux mains : c'est du respect.")),
    (17, cook(None, 'Ukudla kwakusihlwa! Thatha, uhlale. Masidle!', 'eat', 'woman', ['sit', 'stand', 'water'], 'Dinner: let us eat!', "Le dîner : mangeons !")),
])

A5 = revision('zu-k6a5-', [A1, A2, A3, A4])

A6 = day('zu-k6a6-', [
    (1, m(None, 'Family dinner tonight. Nomsa: "Woza, sipheke!" What do you do?', "Dîner de famille ce soir. Nomsa : « Woza, sipheke ! » Que fais-tu ?", 'Help her cook', ['Help her cook', 'Go to sleep', 'Go to school', 'Go shopping'],
          ["L'aider à cuisiner", 'Aller dormir', "Aller à l'école", 'Faire les courses'])),
    (4, kput(None, 'Faka izinkuni emlilweni.', 'wood', 'fire', 'woman', [('wood', 'table'), ('pepper', 'fire'), ('plate', 'pot')], 'Wood on the fire.', "Du bois dans le feu.")),
    (7, kput(None, 'Faka upelepele esitshulwini.', 'pepper', 'pot', 'woman', [('pepper', 'table'), ('salt', 'fire'), ('wood', 'pot')], 'Pepper into the stew.', "Le piment dans le ragoût.")),
    (10, plates(None, 'Siyisithupha. Letha amapuleti ayisithupha.', 6, 'woman', 'Six of us.', "Nous sommes six.")),
    (13, cook(None, 'Uphuthu luvuthiwe. Lulethe.', 'food', 'woman', ['plate', 'wood', 'pepper'], 'Bring the porridge.', "Apporte la bouillie.")),
    (16, m(None, 'Mkhulu passes the door. You call:', "Mkhulu passe devant la porte. Tu l'appelles :", 'Woza udle, Mkhulu!', ['Woza udle, Mkhulu!', 'Sala kahle, Mkhulu!', 'Ngicela ukwehla lapha!', 'Malini?'])),
    (19, m(None, 'After dinner Sipho says "Ngisuthi!" How is he?', 'Après le dîner, Sipho dit « Ngisuthi ! » Comment va-t-il ?', 'Full', ['Full', 'Hungry', 'Thirsty', 'Lost'],
           ['Rassasié', 'Affamé', 'Assoiffé', 'Perdu'])),
], [A1, A2, A3, A4])

A7 = boss('zu-k6a7-',
          kput(None, 'Isivivinyo! Faka usawoti esitshulwini.', 'salt', 'pot', 'woman', [('salt', 'table'), ('pepper', 'fire'), ('wood', 'pot')],
               "The cook's test: salt into the stew.", "L'épreuve du cuisinier : le sel dans le ragoût."),
          m(None, 'Mama tastes: "Ungumpheki onekhono!" What are you?', 'Maman goûte : « Ungumpheki onekhono ! » Que es-tu ?', 'A skilled cook',
            ['A skilled cook', 'A clever student', 'A trader', 'A drummer'], ['Un cuisinier doué', 'Un élève doué', 'Un commerçant', 'Un tambourineur'],
            ex='"Umpheki" = cook. Your new title!', exf="« Umpheki » = cuisinier. Ton nouveau titre !"),
          [A1, A2, A3, A4], A6)

S1 = [('zu-k6a-1', 'Sipheke! Cooking with Mama', 'Sipheke ! Cuisiner avec Maman', A1),
      ('zu-k6a-2', 'Ngilambile: hungry, thirsty, full', 'Ngilambile : faim, soif, rassasié', A2),
      ('zu-k6a-3', 'Ukudla kwesiZulu: Zulu food', 'Ukudla kwesiZulu : la cuisine zouloue', A3),
      ('zu-k6a-4', 'Ukudla kosuku: meals of the day', 'Ukudla kosuku : les repas de la journée', A4),
      ('zu-k6a-5', 'Revision: the kitchen chest', 'Révision : le coffre de la cuisine', A5),
      ('zu-k6a-6', 'Ukudla komndeni: family dinner', 'Ukudla komndeni : le dîner de famille', A6),
      ('zu-k6a-7', "Isivivinyo sompheki: the cook's test", "Isivivinyo sompheki : l'épreuve du cuisinier", A7)]

# ══ Section 2: daily routine ═════════════════════════════════════════════════════════════════════════════════
A = 'zu-k6b1-'
B1 = topic(A, [
    ('Vuka', 'Wake up', 'Réveille-toi', None, None),
    ('Geza ubuso', 'Wash your face', 'Lave-toi le visage', None, None),
    ('Xubha amazinyo', 'Brush your teeth', 'Brosse-toi les dents', None, None),
    ('Gqoka', 'Get dressed', "Habille-toi", None, None),
    ('Geza', 'Wash, bathe', 'Lave-toi', None, None),
    ('Iyunifomu', 'School uniform', "Uniforme d'école", None, None),
], [
    (1, m(None, 'Dawn. Mama calls into the room: "Vuka!" What does she want?', "L'aube. Maman appelle dans la chambre : « Vuka ! » Que veut-elle ?", 'You to wake up',
          ['You to wake up', 'You to sleep', 'You to eat', 'You to sing'], ['Que tu te réveilles', 'Que tu dormes', 'Que tu manges', 'Que tu chantes'], talk=talk('woman', 'Vuka! Sekusile!', True))),
    (4, room(None, 'Sekusile. Cisha isibani.', 'lamp', 'closed', 'on', 'It is morning: put out the lamp.', "Le jour s'est levé : éteins la lampe.")),
    (8, m(None, 'After you wake up, what do you do with your toothbrush?', 'Après le réveil, que fais-tu avec ta brosse à dents ?', 'Xubha amazinyo', ['Xubha amazinyo', 'Geza izitsha', 'Shanela', 'Bhala'])),
    (12, room(None, 'Vula umnyango, ngicela.', 'door', 'closed', 'off', 'Open the door for the morning air.', "Ouvre la porte pour l'air du matin.")),
    (16, m(None, 'Mama: "Gqoka iyunifomu yakho, siye esikoleni." What do you put on?', 'Maman : « Gqoka iyunifomu yakho, siye esikoleni. » Que mets-tu ?', 'Your school uniform', ['Your school uniform', 'Your shweshwe dress', 'Your shoes only', 'A hat'],
           ["Ton uniforme d'école", 'Ta robe shweshwe', 'Seulement tes chaussures', 'Un chapeau'])),
])

A = 'zu-k6b2-'
B2 = topic(A, [
    ('Shanela', 'Sweep', 'Balaie', None, None),
    ('Geza izitsha', 'Wash the dishes', 'Lave la vaisselle', None, None),
    ('Kha amanzi', 'Fetch water', "Va chercher de l'eau", None, None),
    ('Siza', 'Help', 'Aide', None, None),
    ('Umsebenzi', 'Work, chore', 'Travail, corvée', None, None),
    ('Umshanelo', 'Broom', 'Balai', None, None),
], [
    (1, m(None, 'Nomsa has an umshanelo in her hand. What will she do?', 'Nomsa a un umshanelo à la main. Que va-t-elle faire ?', 'Sweep', ['Sweep', 'Cook', 'Read', 'Sleep'], ['Balayer', 'Cuisiner', 'Lire', 'Dormir'])),
    (5, act(None, 'Kha amanzi, ngicela.', 'water', 'woman', ['sit', 'come', 'kola'], 'Fetch water.', "Va chercher de l'eau.")),
    (9, act(None, 'Ngisize! Thwala ubhasikidi.', 'basket', 'woman', ['sit', 'water', 'kola'], '"Ngisize" = help me.', "« Ngisize » = aide-moi.")),
    (13, m(None, 'After dinner Mama says "Gezani izitsha." What must the children do?', 'Après le dîner, Maman dit « Gezani izitsha. » Que doivent faire les enfants ?', 'Wash the dishes',
           ['Wash the dishes', 'Go to bed', 'Sweep outside', 'Buy bread'], ['Laver la vaisselle', 'Aller au lit', 'Balayer dehors', 'Acheter du pain'])),
    (17, m(None, 'Sipho finishes his chores: "Umsebenzi uphelile!" What happened?', 'Sipho finit ses corvées : « Umsebenzi uphelile ! » Que s\'est-il passé ?', 'The work is done', ['The work is done', 'He lost his job', 'He is tired', 'He is late'],
           ['Le travail est fini', 'Il a perdu son travail', 'Il est fatigué', 'Il est en retard'])),
])

A = 'zu-k6b3-'
B3 = topic(A, [
    ('Usudlile?', 'Have you eaten?', 'As-tu mangé ?', '"Usudlile?" = have you eaten already? A caring question, like a greeting.', "« Usudlile ? » = as-tu déjà mangé ? Une question attentionnée, comme une salutation."),
    ('Sengidlile', 'I have eaten', "J'ai mangé", None, None),
    ('Angikadli', "I haven't eaten yet", "Je n'ai pas encore mangé", None, None),
    ('Manje', 'Now', 'Maintenant', None, None),
    ('Kamuva', 'Later', 'Plus tard', None, None),
    ('Ekuseni kakhulu', 'Very early', 'Très tôt', None, None),
], [
    (1, m(None, 'Mkhulu asks "Usudlile?" What does he want to know?', 'Mkhulu demande « Usudlile ? » Que veut-il savoir ?', 'If you have eaten', ['If you have eaten', 'If you are sick', 'Where you live', 'Your age'],
          ['Si tu as mangé', 'Si tu es malade', 'Où tu habites', 'Ton âge'], talk=talk('elder', 'Usudlile, mntanami?', False, 'Sengidlile, Mkhulu!'))),
    (5, ty(None, 'Answer: I have eaten.', "Réponds : j'ai mangé.", 'Sengidlile')),
    (9, m(None, 'You have NOT eaten yet. What do you answer?', "Tu n'as PAS encore mangé. Que réponds-tu ?", 'Angikadli', ['Angikadli', 'Sengidlile', 'Ngisuthi', 'Kwanele'])),
    (13, m(None, 'Mama: "Sizodla kamuva." When will you eat?', 'Maman : « Sizodla kamuva. » Quand mangerez-vous ?', 'Later', ['Later', 'Right now', 'Yesterday', 'Never'], ['Plus tard', 'Tout de suite', 'Hier', 'Jamais'])),
    (17, act(None, 'Woza manje!', 'come', 'woman', ['sit', 'stand', 'kola'], '"Manje" = now.', "« Manje » = maintenant.")),
])

A = 'zu-k6b4-'
B4 = topic(A, [
    ('Umbhede', 'Bed', 'Lit', None, None),
    ('Lala', 'Sleep', 'Dors', None, None),
    ('Iphupho', 'Dream', 'Rêve', None, None),
    ('Amaphupho amahle', 'Sweet dreams', 'Beaux rêves', None, None),
    ('Ikhanyisi', 'Candle', 'Bougie', None, None),
    ('Isikhathi sokulala', 'Bedtime', "L'heure du coucher", '"Isikhathi sokulala" = the time of sleeping.', "« Isikhathi sokulala » = le moment de dormir."),
], [
    (1, m(None, 'Mama: "Yisikhathi sokulala!" What time is it?', "Maman : « Yisikhathi sokulala ! » Quelle heure est-il ?", 'Bedtime', ['Bedtime', 'Breakfast time', 'School time', 'Market time'],
          ["L'heure du coucher", "L'heure du petit-déjeuner", "L'heure de l'école", "L'heure du marché"])),
    (5, room(None, 'Kusebusuku. Vala umnyango.', 'door', 'open', 'on', 'Night: close the door.', "La nuit : ferme la porte.")),
    (9, m(None, 'Where do you sleep?', 'Où dors-tu ?', 'Embhedeni', ['Embhedeni', 'Ebhodweni', 'Emakethe', 'Esitolo'], ex='"Embhedeni" = in the bed.', exf="« Embhedeni » = dans le lit.")),
    (13, room(None, 'Cisha isibani. Lala kahle.', 'lamp', 'open', 'on', 'Lamp off, sleep well.', "Éteins la lampe, dors bien.")),
    (17, m(None, 'Nomsa says "Lala kahle! Ube namaphupho amahle!" What does she wish?', 'Nomsa dit « Lala kahle ! Ube namaphupho amahle ! » Que souhaite-t-elle ?', 'Good night and sweet dreams',
           ['Good night and sweet dreams', 'Good morning', 'Get well soon', 'Have a good trip'], ['Bonne nuit et beaux rêves', 'Bonjour', 'Guéris vite', 'Bon voyage'],
           talk=talk('woman', 'Lala kahle! Ube namaphupho amahle!', True, 'Nawe!'))),
])

B5 = revision('zu-k6b5-', [B1, B2, B3, B4])

B6 = day('zu-k6b6-', [
    (1, room(None, 'Vuka! Cisha isibani.', 'lamp', 'closed', 'on', 'Wake up: lamp off.', "Réveille-toi : éteins la lampe.")),
    (4, m(None, 'First: brush your teeth. In Zulu:', "D'abord : brosse-toi les dents. En zoulou :", 'Xubha amazinyo', ['Xubha amazinyo', 'Geza izitsha', 'Shanela', 'Lala'])),
    (7, act(None, 'Kha amanzi, ngicela.', 'water', 'woman', ['sit', 'come', 'kola'], 'Morning chore: water.', "Corvée du matin : l'eau.")),
    (10, m(None, 'Mkhulu: "Usudlile?" You had breakfast:', 'Mkhulu : « Usudlile ? » Tu as pris le petit-déjeuner :', 'Sengidlile, Mkhulu', ['Sengidlile, Mkhulu', 'Angikadli', 'Ngilambile', 'Angazi'])),
    (13, act(None, 'Ngisize! Thwala ubhasikidi.', 'basket', 'woman', ['sit', 'water', 'kola'], 'Help Nomsa.', "Aide Nomsa.")),
    (16, room(None, 'Kusebusuku. Vala umnyango.', 'door', 'open', 'on', 'Night: close the door.', "La nuit : ferme la porte.")),
    (19, m(None, 'Bedtime. Mama says "Lala kahle!" You answer:', "L'heure du coucher. Maman dit « Lala kahle ! » Tu réponds :", 'Nawe, Mama!', ['Nawe, Mama!', 'Ngena, Mama!', 'Sengidlile!', 'Malini?'])),
], [B1, B2, B3, B4])

B7 = boss('zu-k6b7-',
          m(None, 'The routine test. Put them in order: morning first.', "L'épreuve de la routine. Dans l'ordre : le matin d'abord.", 'Vuka, xubha amazinyo, dla, lala',
            ['Vuka, xubha amazinyo, dla, lala', 'Lala, dla, vuka, xubha amazinyo', 'Dla, lala, vuka, xubha amazinyo', 'Xubha amazinyo, lala, vuka, dla']),
          m(None, 'Mama: "Uyingane esizayo!" What are you?', 'Maman : « Uyingane esizayo ! » Que es-tu ?', 'A helpful child', ['A helpful child', 'A lazy child', 'A sick child', 'A late child'],
            ['Un enfant serviable', 'Un enfant paresseux', 'Un enfant malade', 'Un enfant en retard']),
          [B1, B2, B3, B4], B6)

S2 = [('zu-k6b-1', 'Vuka! Waking up', 'Vuka ! Le réveil', B1),
      ('zu-k6b-2', 'Imisebenzi yasekhaya: chores', 'Imisebenzi yasekhaya : les corvées', B2),
      ('zu-k6b-3', 'Usudlile? Have you eaten?', 'Usudlile ? As-tu mangé ?', B3),
      ('zu-k6b-4', 'Lala kahle: bedtime', "Lala kahle : l'heure du coucher", B4),
      ('zu-k6b-5', 'Revision: the routine chest', 'Révision : le coffre de la routine', B5),
      ('zu-k6b-6', 'Usuku lonke ekhaya: a whole day at home', 'Usuku lonke ekhaya : une journée à la maison', B6),
      ('zu-k6b-7', 'Isivivinyo sasekhaya: the routine test', "Isivivinyo sasekhaya : l'épreuve de la routine", B7)]

# ══ Section 3: around the house ══════════════════════════════════════════════════════════════════════════════
A = 'zu-k6c1-'
C1 = topic(A, [
    ('Ngaphandle', 'Outside', 'Dehors', None, None),
    ('Igceke', 'Yard', 'Cour', None, None),
    ('Isibaya', 'Cattle enclosure', 'Enclos à bétail', '"Isibaya" = the round cattle kraal at the heart of a Zulu homestead (umuzi).', "« Isibaya » = l'enclos rond du bétail, au cœur du village familial zoulou (umuzi)."),
    ('Iwindi', 'Window', 'Fenêtre', None, None),
    ('Uphahla', 'Roof', 'Toit', None, None),
    ('Izitebhisi', 'Stairs', 'Escalier', None, None),
], [
    (1, m(None, 'Mama: "Bantwana, dlalani ngaphandle!" Where should the children play?', 'Maman : « Bantwana, dlalani ngaphandle ! » Où les enfants doivent-ils jouer ?', 'Outside', ['Outside', 'Inside', 'In bed', 'In the kitchen'],
          ['Dehors', 'Dedans', 'Au lit', 'À la cuisine'])),
    (5, room(None, 'Liyana! Vala umnyango, sihlale ngaphakathi.', 'door', 'open', 'off', 'Rain: close the door and stay inside.', "La pluie : ferme la porte et restons dedans.")),
    (9, m(None, 'In a Zulu homestead, the cattle sleep in a round enclosure in the middle. What is it?', "Dans un umuzi zoulou, le bétail dort dans un enclos rond au centre. Qu'est-ce que c'est ?", 'Isibaya', ['Isibaya', 'Igceke', 'Uphahla', 'Isikole'])),
    (13, room(None, 'Kumnyama ngaphakathi. Khanyisa isibani.', 'lamp', 'open', 'off', 'Dark inside: lamp on.', "Il fait sombre dedans : allume la lampe.")),
    (17, m(None, 'Sipho looks out of the house without opening the door. Through the ...', 'Sipho regarde dehors sans ouvrir la porte. Par la ...', 'Iwindi', ['Iwindi', 'Uphahla', 'Isibaya', 'Umbhede'])),
])

A = 'zu-k6c2-'
C2 = topic(A, [
    ('Ikhabethe', 'Cupboard', 'Placard', None, None),
    ('Icansi', 'Woven grass mat', "Natte d'herbe tressée", '"Icansi" = the grass mat people sit and sleep on; women weave them.', "« Icansi » = la natte d'herbe pour s'asseoir et dormir ; les femmes les tissent."),
    ('Isibuko', 'Mirror', 'Miroir', None, None),
    ('Umcamelo', 'Pillow', 'Oreiller', None, None),
    ('Isitulo', 'Chair', 'Chaise', None, None),
    ('Umbhede', 'Bed', 'Lit', None, None),
], [
    (1, m(None, 'Guests sit on the floor on a woven grass mat. What is it?', "Les invités s'assoient par terre sur une natte d'herbe. Qu'est-ce que c'est ?", 'Icansi', ['Icansi', 'Ikhabethe', 'Isibuko', 'Umbhede'])),
    (5, act(None, 'Hlala esitulweni.', 'sit', 'elder', ['stand', 'come', 'water'], '"Esitulweni" = on the chair.', "« Esitulweni » = sur la chaise.")),
    (9, m(None, 'Nomsa looks at her new shweshwe dress in the ...', 'Nomsa regarde sa nouvelle robe shweshwe dans le ...', 'Isibuko', ['Isibuko', 'Umcamelo', 'Icansi', 'Ikhabethe'])),
    (13, m(None, '"Inyanga" has more than one meaning. Which group is right?', '« Inyanga » a plusieurs sens. Quel groupe est juste ?', 'Moon, month and healer', ['Moon, month and healer', 'Bed, chair and mat', 'Cup, plate and pot', 'Door, window and roof'],
           ['Lune, mois et guérisseur', 'Lit, chaise et natte', 'Tasse, assiette et marmite', 'Porte, fenêtre et toit'])),
    (17, act(None, 'Sukuma embhedeni!', 'stand', 'woman', ['sit', 'come', 'water'], '"Embhedeni" = (out of) the bed.', "« Embhedeni » = (hors du) lit.", seated=True)),
])

A = 'zu-k6c3-'
C3 = topic(A, [
    ('Ikati', 'Cat', 'Chat', None, None),
    ('Inja', 'Dog', 'Chien', None, None),
    ('Inkukhu', 'Chicken', 'Poule', None, None),
    ('Imbuzi', 'Goat', 'Chèvre', None, None),
    ('Inkomo', 'Cow, cattle', 'Vache, bétail', '"Inkomo" = cow; cattle were a family\'s wealth, given as ilobolo at a wedding.', "« Inkomo » = vache ; le bétail était la richesse de la famille, donné comme ilobolo au mariage."),
    ('Inyoni', 'Bird', 'Oiseau', None, None),
], [
    (1, m(None, 'Something says "meow" by the door. What is it?', "Quelque chose fait « miaou » près de la porte. Qu'est-ce que c'est ?", 'Ikati', ['Ikati', 'Inja', 'Inkukhu', 'Imbuzi'])),
    (5, m(None, 'The inkukhu lays eggs in the yard. What is an inkukhu?', "L'inkukhu pond des œufs dans la cour. Qu'est-ce qu'une inkukhu ?", 'A chicken', ['A chicken', 'A goat', 'A dog', 'A cat'],
          ['Une poule', 'Une chèvre', 'Un chien', 'Un chat'])),
    (9, m(None, 'Sipho points at the sky: "Inyoni!" What does he see?', 'Sipho montre le ciel : « Inyoni ! » Que voit-il ?', 'A bird',
          ['A bird', 'A cow', 'A boat', 'A car'], ['Un oiseau', 'Une vache', 'Un bateau', 'Une voiture'])),
    (13, m(None, 'Which animal sleeps in the isibaya and gives milk for amasi?', "Quel animal dort dans l'isibaya et donne le lait de l'amasi ?", 'Inkomo', ['Inkomo', 'Ikati', 'Inkukhu', 'Inyoni'])),
    (17, m(None, "The imbuzi eats Mama's imifino! What is it?", "L'imbuzi mange les imifino de Maman ! Qu'est-ce que c'est ?", 'A goat', ['A goat', 'A cow', 'A dog', 'A bird'],
           ['Une chèvre', 'Une vache', 'Un chien', 'Un oiseau'])),
])

A = 'zu-k6c4-'
C4 = topic(A, [
    ('Ikuphi?', 'Where is it?', 'Où est-elle ?', None, None),
    ('Uphi?', 'Where is he / she?', 'Où est-il / elle ?', '"Uphi?" for a person (u-), "ikuphi?" for an i- thing: the word takes the class.', "« Uphi ? » pour une personne, « ikuphi ? » pour une chose en i- : le mot prend la classe."),
    ('Lapha', 'Here', 'Ici', None, None),
    ('Laphaya', 'Over there', 'Là-bas', None, None),
    ('Eduze ne-', 'Next to', 'À côté de', None, None),
    ('Ngemuva kwe-', 'Behind', 'Derrière', None, None),
], [
    (1, m(None, 'Nomsa: "Ikati likuphi?" "Lingaphansi kwesitulo." Where is the cat?', 'Nomsa : « Ikati likuphi ? » « Lingaphansi kwesitulo. » Où est le chat ?', 'Under the chair',
          ['Under the chair', 'On the table', 'In the basket', 'Behind the door'], ['Sous la chaise', 'Sur la table', 'Dans le panier', 'Derrière la porte'])),
    (5, put(None, 'Beka isinkwa phezu kwetafula.', 'bread', 'shelf', 'woman', [('bread', 'bench'), ('eggs', 'shelf'), ('oil', 'basket')], 'Bread on the table.', "Le pain sur la table.")),
    (9, put(None, 'Beka amaqanda ebhasikidini.', 'eggs', 'basket', 'ugo', [('eggs', 'shelf'), ('oil', 'basket'), ('soap', 'bench')], 'Eggs in the basket.', "Les œufs dans le panier.")),
    (13, m(None, '"Inja ingemuva kwendlu." Where is the dog?', '« Inja ingemuva kwendlu. » Où est le chien ?', 'Behind the house', ['Behind the house', 'In the house', 'On the roof', 'At school'],
           ['Derrière la maison', 'Dans la maison', 'Sur le toit', "À l'école"])),
    (17, put(None, 'Beka irayisi ngaphansi kwebhentshi.', 'rice', 'bench', 'elder', [('rice', 'basket'), ('sugar', 'bench'), ('bread', 'shelf')], 'Rice under the bench.', "Le riz sous le banc.")),
])

C5 = revision('zu-k6c5-', [C1, C2, C3, C4])

C6 = day('zu-k6c6-', [
    (1, m(None, 'Tidying the house. Mama: "Ikati likuphi?" It is under the bed:', 'On range la maison. Maman : « Ikati likuphi ? » Il est sous le lit :', 'Lingaphansi kombhede',
          ['Lingaphansi kombhede', 'Liphezu kwetafula', 'Lisemakethe', 'Cha'])),
    (4, room(None, 'Vula umnyango.', 'door', 'closed', 'off', 'Open the door.', "Ouvre la porte.")),
    (7, put(None, 'Beka insipho phezu kwetafula.', 'soap', 'shelf', 'woman', [('soap', 'basket'), ('bread', 'shelf'), ('eggs', 'bench')], 'Soap on the table.', "Le savon sur la table.")),
    (10, act(None, 'Hlala esitulweni.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit on the chair.', "Assieds-toi sur la chaise.")),
    (13, m(None, 'The goat is in the yard! Where?', 'La chèvre est dans la cour ! Où ?', 'Egcekeni', ['Egcekeni', 'Ekhabetheni', 'Embhedeni', 'Ophahleni'], ex='"Egcekeni" = in the yard.', exf="« Egcekeni » = dans la cour.")),
    (16, put(None, 'Beka amafutha ngaphansi kwebhentshi.', 'oil', 'bench', 'ugo', [('oil', 'shelf'), ('soap', 'bench'), ('sugar', 'basket')], 'Oil under the bench.', "L'huile sous le banc.")),
    (19, room(None, 'Umsebenzi uphelile. Cisha isibani.', 'lamp', 'open', 'on', 'Work done: lamp off.', "Travail fini : éteins la lampe.")),
], [C1, C2, C3, C4])

C7 = boss('zu-k6c7-',
          m(None, 'The house test. "Inkukhu ikuphi?" It is outside:', "L'épreuve de la maison. « Inkukhu ikuphi ? » Elle est dehors :", 'Ingaphandle', ['Ingaphandle', 'Isebhodweni', 'Isesikoleni', 'Isetafuleni']),
          m(None, 'Mama: "Uyalazi ikhaya lethu kahle!" What do you know well?', 'Maman : « Uyalazi ikhaya lethu kahle ! » Que connais-tu bien ?', 'Our home', ['Our home', 'The school', 'The sea', 'The market'],
            ['Notre maison', "L'école", 'La mer', 'Le marché']),
          [C1, C2, C3, C4], C6)

S3 = [('zu-k6c-1', 'Ngaphakathi nangaphandle: inside and outside', 'Ngaphakathi nangaphandle : dedans et dehors', C1),
      ('zu-k6c-2', 'Izinto zasendlini: furniture', 'Izinto zasendlini : les meubles', C2),
      ('zu-k6c-3', 'Izilwane: animals', 'Izilwane : les animaux', C3),
      ('zu-k6c-4', 'Ikuphi? Where things are', 'Ikuphi ? Où sont les choses', C4),
      ('zu-k6c-5', 'Revision: the house chest', 'Révision : le coffre de la maison', C5),
      ('zu-k6c-6', 'Ukuhlela indlu: tidying the house', 'Ukuhlela indlu : ranger la maison', C6),
      ('zu-k6c-7', 'Isivivinyo sendlu: the house test', "Isivivinyo sendlu : l'épreuve de la maison", C7)]

if __name__ == '__main__':
    zk.write(START, END, 6, {1: S1, 2: S2, 3: S3})
