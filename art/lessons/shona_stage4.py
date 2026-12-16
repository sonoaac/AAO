"""Shona stage 4, Chitoro chaMai Moyo (Mai Moyo's shop): 3 sections x 7 lessons (12/14, notes/shona-plan.md).
Mirrors IGBO stage 4: buying + colours + prices in $10 notes + on / in / under; I want, I have (ndinoda / handidi,
ndine / handina, kutenga / kutengesa, aripo / zvapera, nderangu / nderako); describing (guru / diki, nyowani / dzakura
at the zambia stall, zvinopisa / zvinotonhora, zvinodhura / zvakachipa, zvinorema / zvakareruka).
Colours come AFTER the noun and agree with it: kapu tsvuku (a red cup), kapu nhema (a black cup).
Run AFTER shona_stage3.py:  python art/lessons/shona_stage4.py   (every line needs native review)"""
import importlib.util
from pathlib import Path


HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('lk', HERE / 'shona_kit.py')
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
spec3 = importlib.util.spec_from_file_location('l3', HERE / 'shona_stage3.py')
l3 = importlib.util.module_from_spec(spec3); spec3.loader.exec_module(l3)
m, ty, talk, act, WHO = lk.m, lk.ty, lk.talk, lk.act, lk.WHO
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
cook = l3.cook
START, END = '  // >>> stage-4 (art/lessons/shona_stage4.py)', '  // <<< stage-4'

# ── scene helpers: labels must match SHOP_ACTIONS / CLOTH_ACTIONS (same as lingala_stage4.py) ───────────────────────
ITEM = {'soap': ('the soap', 'le savon'), 'bread': ('the bread', 'le pain'), 'eggs': ('the eggs', 'les œufs'),
        'oil': ('the oil', "l'huile"), 'rice': ('the rice', 'le riz'), 'sugar': ('the sugar', 'le sucre')}
CUP = {'cup_red': ('the red cup', 'la tasse rouge'), 'cup_white': ('the white cup', 'la tasse blanche'),
       'cup_black': ('the black cup', 'la tasse noire'), 'cup_yellow': ('the yellow cup', 'la tasse jaune')}
PLACE = {'shelf': ('on the table', 'sur la table'), 'basket': ('in the basket', 'dans le panier'), 'bench': ('under the bench', 'sous le banc')}
GIVE = {k: (f'Give {en}', f'Donne {fr}') for k, (en, fr) in {**ITEM, **CUP}.items()}
ORDER = list(GIVE)


def shop(i, line, goal, npc, others, ex, exf):
    keys = sorted([goal] + others, key=ORDER.index)
    assert len(set(keys)) == 4, i
    return m(i, f'Do what {WHO[npc]} asks: "{line}"', f'Fais ce que demande {WHO[npc]} : « {line} »', GIVE[goal][0],
             [GIVE[k][0] for k in keys], [GIVE[k][1] for k in keys], GIVE[goal][1], ex, exf,
             act={'scene': 'shop', 'line': line, 'npc': npc})


def put_label(prop, place):
    return f'Put {ITEM[prop][0]} {PLACE[place][0]}', f'Mets {ITEM[prop][1]} {PLACE[place][1]}'


def put(i, line, prop, place, npc, others, ex, exf):
    pairs = [(prop, place)] + others
    assert len(set(pairs)) == 4, i
    labels = [put_label(*p) for p in pairs]
    order = sorted(range(4), key=lambda k: (list(ITEM).index(pairs[k][0]), list(PLACE).index(pairs[k][1])))
    return m(i, f'Do what {WHO[npc]} says: "{line}"', f'Fais ce que dit {WHO[npc]} : « {line} »', labels[0][0],
             [labels[k][0] for k in order], [labels[k][1] for k in order], labels[0][1], ex, exf,
             act={'scene': 'shop', 'line': line, 'npc': npc, 'put': True})


def pay(i, line, amount, npc, ex, exf):
    lo = max(10, min(amount - 10, 70))
    opts = [str(v) for v in range(lo, lo + 40, 10)]
    assert str(amount) in opts, i
    return m(i, f'{WHO[npc]} brought things for the shop and says: "{line}" Pay with $10 notes.',
             f'{WHO[npc]} a livré la boutique et dit : « {line} » Paie avec des billets de 10 $.',
             str(amount), opts, opts, str(amount), ex, exf,
             act={'scene': 'shop', 'line': line, 'npc': npc, 'count': 'money', 'unit': 10})


CL = {'akwa': ('Give the cloth', 'Donne le tissu'), 'uwe': ('Give the shirt', 'Donne la chemise'),
      'okpu': ('Give the cap', 'Donne le bonnet'), 'shoes': ('Give the sandals', 'Donne les sandales'),
      'ichafu': ('Give the head-tie', 'Donne le foulard'), 'bag': ('Give the bag', 'Donne le sac'),
      'money': ('Take the money', "Prends l'argent")}


def cloth(i, line, goal, npc, others, ex, exf):
    keys = sorted([goal] + others, key=list(CL).index)
    assert len(set(keys)) == 4, i
    a = {'scene': 'cloth', 'line': line, 'npc': npc}
    if goal == 'money': a['start'] = {'held': ['money']}
    return m(i, f'Do what {WHO[npc]} asks: "{line}"', f'Fais ce que demande {WHO[npc]} : « {line} »', CL[goal][0],
             [CL[k][0] for k in keys], [CL[k][1] for k in keys], CL[goal][1], ex, exf, act=a)


# ══ Section 1: buying, colours and prices (Igbo: Emeka's shop, colours, prices in ₦10 notes, on / in / under) ══
A = 'sn-k4a1-'
A1 = topic(A, [
    ('Sipo', 'Soap', 'Savon', None, None),
    ('Chingwa', 'Bread', 'Pain', None, None),
    ('Mazai', 'Eggs', 'Œufs', '"Zai" = one egg, "mazai" = eggs.', "« Zai » = un œuf, « mazai » = des œufs."),
    ('Mafuta', 'Oil', 'Huile', '"Mafuta" = cooking oil.', "« Mafuta » = huile de cuisine."),
    ('Mupunga', 'Rice', 'Riz', None, None),
    ('Shuga', 'Sugar', 'Sucre', None, None),
    ('Mutengesi', 'Seller', 'Vendeur', '"Mutengesi" = seller: from kutengesa = to sell.', "« Mutengesi » = vendeur : de kutengesa = vendre."),
], [
    (1, shop(None, 'Ndapota, ndipe sipo.', 'soap', 'woman', ['bread', 'eggs', 'oil'], '"Sipo" = soap.', "« Sipo » = savon.")),
    (4, shop(None, 'Ndipe chingwa.', 'bread', 'ugo', ['soap', 'rice', 'sugar'], '"Chingwa" = bread.', "« Chingwa » = pain.")),
    (7, shop(None, 'Ndinoda mazai.', 'eggs', 'elder', ['bread', 'oil', 'rice'], '"Mazai" = eggs.', "« Mazai » = œufs.")),
    (10, shop(None, 'Ndipe mafuta, mwana wangu.', 'oil', 'elder', ['soap', 'eggs', 'sugar'], '"Mafuta" = oil.', "« Mafuta » = huile.")),
    (13, shop(None, 'Mupunga uripo here? Ndipe.', 'rice', 'woman', ['bread', 'oil', 'sugar'], '"Mupunga uripo here?" = is there rice? "Ndipe" = give me.',
              "« Mupunga uripo here ? » = il y a du riz ? « Ndipe » = donne-moi.")),
    (16, shop(None, 'Ndipe shuga shoma.', 'sugar', 'ugo', ['soap', 'eggs', 'rice'], '"Shuga" = sugar, "shoma" = a little.', "« Shuga » = sucre, « shoma » = un peu.")),
    (19, m(None, 'Mai Moyo says "Uri mutengesi akanaka!" What are you?', 'Mai Moyo dit « Uri mutengesi akanaka ! » Que es-tu ?', 'A good seller',
           ['A good seller', 'A good cook', 'A teacher', 'A drummer'], ['Un bon vendeur', 'Un bon cuisinier', 'Un enseignant', 'Un tambourineur'])),
])

A = 'sn-k4a2-'
A2 = topic(A, [
    ('Tsvuku', 'Red', 'Rouge', 'The colour comes after the thing: "kapu tsvuku" = a red cup.', "La couleur vient après la chose : « kapu tsvuku » = une tasse rouge."),
    ('Chena', 'White', 'Blanc', None, None),
    ('Nhema', 'Black', 'Noir', None, None),
    ('Yero', 'Yellow', 'Jaune', '"Yero" = yellow: a word from English that everyone uses.', "« Yero » = jaune : un mot venu de l'anglais que tout le monde emploie."),
    ('Girini', 'Green', 'Vert', '"Girini" = green: also said "-svibirira".', "« Girini » = vert : on dit aussi « -svibirira »."),
    ('Kapu', 'Cup', 'Tasse', None, None),
], [
    (1, shop(None, 'Ndipe kapu tsvuku.', 'cup_red', 'woman', ['cup_white', 'cup_black', 'cup_yellow'], '"Kapu tsvuku" = the red cup: the colour comes after.',
             "« Kapu tsvuku » = la tasse rouge : la couleur vient après.")),
    (4, shop(None, 'Ndinoda kapu chena.', 'cup_white', 'elder', ['cup_red', 'cup_black', 'cup_yellow'], '"Chena" = white.', "« Chena » = blanc.")),
    (7, shop(None, 'Kapu nhema, ndapota.', 'cup_black', 'ugo', ['cup_red', 'cup_white', 'cup_yellow'], '"Nhema" = black.', "« Nhema » = noir.")),
    (10, shop(None, 'Ndipe kapu yero.', 'cup_yellow', 'woman', ['cup_red', 'cup_white', 'cup_black'], '"Yero" = yellow.', "« Yero » = jaune.")),
    (13, m(None, "Zimbabwe's flag has green, yellow, red and black stripes, a red star and a yellow bird. Which word is red?",
           'Le drapeau du Zimbabwe a des bandes vertes, jaunes, rouges et noires, une étoile rouge et un oiseau jaune. Quel mot veut dire rouge ?', 'Tsvuku',
           ['Tsvuku', 'Chena', 'Yero', 'Nhema'], ex='The bird on the flag is the Zimbabwe bird, carved in stone at Great Zimbabwe near Masvingo.',
           exf="L'oiseau du drapeau est l'oiseau du Zimbabwe, sculpté dans la pierre au Grand Zimbabwe, près de Masvingo.")),
    (16, shop(None, 'Kapu tsvuku, kwete chena.', 'cup_red', 'elder', ['cup_white', 'cup_black', 'cup_yellow'], '"Kwete" = no, not: the red one, not the white one.',
              "« Kwete » = non, pas : la rouge, pas la blanche.")),
])

A = 'sn-k4a3-'
A3 = topic(A, [
    ('Madhora', 'Dollars', 'Dollars', 'Zimbabwe uses US dollars every day: "dhora" = one dollar, "madhora" = dollars.', "Le Zimbabwe utilise le dollar américain : « dhora » = un dollar, « madhora » = des dollars."),
    ('Makumi matatu', 'Thirty', 'Trente', None, None),
    ('Makumi mana', 'Forty', 'Quarante', None, None),
    ('Makumi mashanu', 'Fifty', 'Cinquante', None, None),
    ('Bhadhara', 'Pay', 'Paie', None, None),
    ('Ndipe chenji', 'Give me the change', 'Rends-moi la monnaie', None, None),
], [
    (2, pay(None, 'Madhora makumi maviri.', 20, 'elder', '"Madhora makumi maviri" = twenty dollars: two $10 notes.', "« Madhora makumi maviri » = vingt dollars : deux billets de 10.")),
    (6, pay(None, 'Bhadhara madhora makumi matatu.', 30, 'woman', '"Makumi matatu" = thirty.', "« Makumi matatu » = trente.")),
    (10, pay(None, 'Zvese madhora makumi mana.', 40, 'ugo', '"Zvese" = all of it: forty dollars.', "« Zvese » = le tout : quarante dollars.")),
    (14, pay(None, 'Madhora makumi mashanu.', 50, 'elder', '"Makumi mashanu" = fifty.', "« Makumi mashanu » = cinquante.")),
    (17, m(None, 'You paid too much. What do you ask for?', 'Tu as trop payé. Que demandes-tu ?', 'Ndipe chenji',
           ['Ndipe chenji', 'Ndipe sipo', 'Bhadhara', 'Fambai zvakanaka'], ex='"Chenji" = change (the money back).', exf="« Chenji » = la monnaie.")),
])

A = 'sn-k4a4-'
A4 = topic(A, [
    ('Pamusoro pe', 'On, on top of', 'Sur', None, None),
    ('Mukati me', 'In, inside', 'Dans', None, None),
    ('Pasi pe', 'Under', 'Sous', None, None),
    ('Isa', 'Put', 'Mets', '"Isa ... patafura" = put on the table, "isa ... mutswanda" = put in the basket, "isa ... pasi pechigaro" = put under the bench.',
     "« Isa ... patafura » = mets sur la table, « isa ... mutswanda » = mets dans le panier, « isa ... pasi pechigaro » = mets sous le banc."),
    ('Tafura', 'Table', 'Table', None, None),
    ('Tswanda', 'Basket', 'Panier', None, None),
], [
    (2, put(None, 'Isa sipo patafura.', 'soap', 'shelf', 'woman', [('soap', 'basket'), ('bread', 'shelf'), ('soap', 'bench')],
            '"Patafura" = on the table.', "« Patafura » = sur la table.")),
    (6, put(None, 'Isa chingwa mutswanda.', 'bread', 'basket', 'woman', [('bread', 'shelf'), ('eggs', 'basket'), ('bread', 'bench')],
            '"Mutswanda" = in the basket.', "« Mutswanda » = dans le panier.")),
    (10, put(None, 'Isa mafuta pasi pechigaro.', 'oil', 'bench', 'elder', [('oil', 'shelf'), ('oil', 'basket'), ('rice', 'bench')],
             '"Pasi pechigaro" = under the bench.', "« Pasi pechigaro » = sous le banc.")),
    (14, put(None, 'Isa mazai patafura, zvishoma nezvishoma!', 'eggs', 'shelf', 'ugo', [('eggs', 'basket'), ('sugar', 'shelf'), ('eggs', 'bench')],
             'Eggs on the table: slowly!', "Les œufs sur la table : doucement !")),
    (18, put(None, 'Isa shuga mutswanda.', 'sugar', 'basket', 'woman', [('sugar', 'shelf'), ('soap', 'basket'), ('sugar', 'bench')],
             'Sugar in the basket.', "Le sucre dans le panier.")),
])

A5 = revision('sn-k4a5-', [A1, A2, A3, A4])

A6 = day('sn-k4a6-', [
    (1, m(None, 'Mai Moyo opens her shop: "Mhoro! Huya undibatsire." What does she want?', "Mai Moyo ouvre sa boutique : « Mhoro ! Huya undibatsire. » Que veut-elle ?", 'Help',
          ['Help', 'Money', 'Water', 'A song'], ["De l'aide", "De l'argent", "De l'eau", 'Une chanson'], talk=talk('woman', 'Mhoro! Huya undibatsire.', True))),
    (4, shop(None, 'Ndipe chingwa nemazai... chingwa kutanga.', 'bread', 'ugo', ['eggs', 'soap', 'oil'], 'Bread first ("kutanga" = first).', "Le pain d'abord (« kutanga » = d'abord).")),
    (7, shop(None, 'Kapu yero.', 'cup_yellow', 'elder', ['cup_red', 'cup_white', 'cup_black'], 'The yellow cup.', "La tasse jaune.")),
    (10, put(None, 'Isa mupunga mutswanda.', 'rice', 'basket', 'woman', [('rice', 'shelf'), ('soap', 'basket'), ('rice', 'bench')], 'Rice in the basket.', "Le riz dans le panier.")),
    (13, pay(None, 'Madhora makumi matatu.', 30, 'elder', 'Thirty dollars for the delivery.', "Trente dollars pour la livraison.")),
    (16, shop(None, 'Ndipe mafuta.', 'oil', 'woman', ['soap', 'eggs', 'sugar'], 'Oil for the relish.', "De l'huile pour la sauce.")),
    (19, cook(None, 'Ndiunzire ndiro, tidye!', 'food', 'woman', ['plate', 'wood', 'pepper'], '"Tidye" = let us eat: lunch at the shop.', "« Tidye » = mangeons : le déjeuner à la boutique.")),
], [A1, A2, A3, A4])

A7 = boss('sn-k4a7-',
          m(None, 'The shop test. A woman wants the white cup and some soap. What does she say?', "L'épreuve de la boutique. Une femme veut la tasse blanche et du savon. Que dit-elle ?",
            'Ndipe kapu chena nesipo', ['Ndipe kapu chena nesipo', 'Ndipe kapu nhema nechingwa', 'Ndipe mupunga nemafuta', 'Ndipe mazai'],
            ex='"Ne-" joined to the next word = and: kapu chena NE-sipo.', exf="« Ne- » collé au mot suivant = et : kapu chena NE-sipo.", talk=talk('woman', 'Ndapota...', False)),
          m(None, 'Mai Moyo: "Uri mutengesi!" What are you now?', 'Mai Moyo : « Uri mutengesi ! » Que es-tu maintenant ?', 'A seller',
            ['A seller', 'A teacher', 'A cook', 'A guest'], ['Un vendeur', 'Un enseignant', 'Un cuisinier', 'Un invité'],
            ex='"Mutengesi" = a seller: your title for this stage!', exf="« Mutengesi » = un vendeur : ton titre !", talk=talk('woman', 'Waita zvakanaka! Uri mutengesi!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('sn-k4a-1', "Mai Moyo's shop: what is for sale", 'La boutique de Mai Moyo : ce qui est à vendre', A1),
      ('sn-k4a-2', 'Tsvuku, chena, nhema: colours', 'Tsvuku, chena, nhema : les couleurs', A2),
      ('sn-k4a-3', 'Madhora: paying in dollars', 'Madhora : payer en dollars', A3),
      ('sn-k4a-4', 'Pamusoro, mukati, pasi: on, in, under', 'Pamusoro, mukati, pasi : sur, dans, sous', A4),
      ('sn-k4a-5', 'Revision: the shop chest', 'Révision : le coffre de la boutique', A5),
      ('sn-k4a-6', 'A day at the shop', 'Une journée à la boutique', A6),
      ('sn-k4a-7', 'The shop test', "L'épreuve de la boutique", A7)]

# ══ Section 2: I want, I have (Igbo: achọrọ / enwere, buy / sell, nke m / nke gị) ══
A = 'sn-k4b1-'
B1 = topic(A, [
    ('Ndinoda', 'I want, I like', "Je veux, j'aime", None, None),
    ('Handidi', "I don't want", 'Je ne veux pas', '"Ndinoda" = I want; "handidi" = I do not want (ha- at the start again).', "« Ndinoda » = je veux ; « handidi » = je ne veux pas (encore ha- au début)."),
    ('Unoda chii?', 'What do you want?', 'Que veux-tu ?', None, None),
    ('Zvimwe', 'Some', 'Un peu, certains', None, None),
    ('Shoma', 'A little', 'Un peu', None, None),
    ('Zvakawanda', 'A lot, many', 'Beaucoup', None, None),
], [
    (1, m(None, 'Mai Moyo asks a child "Unoda chii?" What does she ask?', 'Mai Moyo demande à un enfant « Unoda chii ? » Que demande-t-elle ?', 'What do you want?',
          ['What do you want?', 'Where do you live?', 'How old are you?', 'Who are you?'], ['Que veux-tu ?', 'Où habites-tu ?', 'Quel âge as-tu ?', 'Qui es-tu ?'],
          talk=talk('woman', 'Unoda chii?', False, 'Ndinoda chingwa!'))),
    (5, shop(None, 'Ndinoda shuga shoma.', 'sugar', 'ugo', ['soap', 'eggs', 'rice'], '"Shoma" = a little.', "« Shoma » = un peu.")),
    (9, m(None, 'You are offered very hot chilli relish, but you do not want it. What do you say?', "On te propose une sauce très pimentée, mais tu n'en veux pas. Que dis-tu ?", 'Kwete, handidi, tatenda',
          ['Kwete, handidi, tatenda', 'Hongu, ndinoda', 'Ndipe zvimwe', 'Ndine urombo'], ex='"Handidi" = I don\'t want; add "tatenda" to be kind.', exf="« Handidi » = je ne veux pas ; ajoute « tatenda » pour être gentil.")),
    (13, shop(None, 'Ndinoda mazai akawanda!', 'eggs', 'elder', ['bread', 'oil', 'rice'], '"Akawanda" = a lot (it agrees with mazai).', "« Akawanda » = beaucoup (s'accorde avec mazai).")),
    (17, ty(None, 'Say you want rice.', 'Dis que tu veux du riz.', 'Ndinoda mupunga')),
])

A = 'sn-k4b2-'
B2 = topic(A, [
    ('Ndine mari', 'I have money', "J'ai de l'argent", None, None),
    ('Handina mari', "I don't have money", "Je n'ai pas d'argent", None, None),
    ('Kutenga', 'To buy', 'Acheter', None, None),
    ('Kutengesa', 'To sell', 'Vendre', '"Kutenga" = buy, "kutengesa" = sell (make someone buy).', "« Kutenga » = acheter, « kutengesa » = vendre (faire acheter)."),
    ('Ndiri kutenga', 'I am buying', "J'achète", None, None),
    ('Anotengesa', 'He, she sells', 'Il, elle vend', None, None),
], [
    (1, m(None, 'Tinashe wants bread but says "Handina mari." What is his problem?', 'Tinashe veut du pain mais dit « Handina mari. » Quel est son problème ?', 'He has no money',
          ['He has no money', 'He is not hungry', 'He is lost', 'He is tired'], ["Il n'a pas d'argent", "Il n'a pas faim", 'Il est perdu', 'Il est fatigué'],
          talk=talk('ugo', 'Handina mari...', False))),
    (5, m(None, 'Which word means "to sell"?', 'Quel mot veut dire « vendre » ?', 'Kutengesa', ['Kutengesa', 'Kutenga', 'Kubhadhara', 'Kuisa'])),
    (9, m(None, '"Mai Moyo anotengesa chingwa." What does she do?', '« Mai Moyo anotengesa chingwa. » Que fait-elle ?', 'She sells bread',
          ['She sells bread', 'She buys bread', 'She eats bread', 'She bakes bread'], ['Elle vend du pain', 'Elle achète du pain', 'Elle mange du pain', 'Elle fait du pain'])),
    (13, pay(None, 'Une mari here? Bhadhara madhora makumi maviri.', 20, 'woman', '"Une mari here?" = do you have money?', "« Une mari here ? » = as-tu de l'argent ?")),
    (17, ty(None, 'Say you have money.', "Dis que tu as de l'argent.", 'Ndine mari')),
])

A = 'sn-k4b3-'
B3 = topic(A, [
    ('Zviripo', 'There is some', 'Il y en a', None, None),
    ('Hazvipo', 'There is none', "Il n'y en a pas", None, None),
    ('Zvapera', 'It is finished', "C'est fini", None, None),
    ('Mangwana', 'Tomorrow', 'Demain', '"Mangwana" = tomorrow; "mangwanani" = morning.', "« Mangwana » = demain ; « mangwanani » = le matin."),
    ('Dzoka', 'Come back', 'Reviens', None, None),
    ('Dzoka mangwana', 'Come back tomorrow', 'Reviens demain', None, None),
], [
    (1, m(None, 'Sekuru asks "Mazai aripo here?" There are eggs. What do you answer?', 'Sekuru demande « Mazai aripo here ? » Il y a des œufs. Que réponds-tu ?', 'Hongu, aripo',
          ['Hongu, aripo', 'Kwete, hazvipo', 'Zvapera', 'Handidi'], ex='"Aripo" = they are here: it agrees with mazai.', exf="« Aripo » = ils sont là : s'accorde avec mazai.",
          talk=talk('elder', 'Mazai aripo here?', False))),
    (5, m(None, 'All the bread is sold. What does Mai Moyo say?', 'Tout le pain est vendu. Que dit Mai Moyo ?', 'Chingwa chapera',
          ['Chingwa chapera', 'Chingwa chiripo', 'Ndinoda chingwa', 'Ndiri kutenga chingwa'], ex='"Chapera" = it is finished, sold out (zvapera agrees with chingwa).', exf="« Chapera » = c'est fini, épuisé.")),
    (9, m(None, '"Mupunga hauna. Dzoka mangwana." What should the customer do?', '« Mupunga hauna. Dzoka mangwana. » Que doit faire le client ?', 'Come back tomorrow',
          ['Come back tomorrow', 'Pay now', 'Take the rice', 'Sit down'], ['Revenir demain', 'Payer maintenant', 'Prendre le riz', "S'asseoir"])),
    (13, shop(None, 'Sipo iripo here? Ndipe imwe.', 'soap', 'woman', ['bread', 'eggs', 'oil'], 'There is soap: give her one ("imwe" = one).', "Il y a du savon : donne-lui en un (« imwe » = un).")),
    (17, ty(None, 'Say "it is finished".', "Dis « c'est fini ».", 'Zvapera')),
])

A = 'sn-k4b4-'
B4 = topic(A, [
    ('Ndezvangu', 'It is mine', "C'est à moi", None, None),
    ('Ndezvako', 'It is yours', "C'est à toi", None, None),
    ('Ndezvani?', 'Whose is it?', "C'est à qui ?", None, None),
    ('Ichi', 'This', 'Ceci', None, None),
    ('Icho', 'That', 'Cela', None, None),
    ('Bhegi rangu', 'My bag', 'Mon sac', None, None),
], [
    (1, m(None, 'A bag is left in the shop. Mai Moyo asks "Ichi ndezvani?" What does she ask?', 'Un sac est oublié à la boutique. Mai Moyo demande « Ichi ndezvani ? » Que demande-t-elle ?', 'Whose is this?',
          ['Whose is this?', 'What is this?', 'How much is this?', 'Where is this?'], ['À qui est-ce ?', "Qu'est-ce que c'est ?", 'Combien ça coûte ?', 'Où est-ce ?'],
          talk=talk('woman', 'Ichi ndezvani?', False, 'Ndezvangu!'))),
    (5, m(None, 'The bag is yours. What do you say?', 'Le sac est à toi. Que dis-tu ?', 'Ndezvangu, bhegi rangu', ['Ndezvangu, bhegi rangu', 'Ndezvako', 'Zvapera', 'Handidi'])),
    (9, shop(None, 'Kapu iyi ndeyangu. Ndipe.', 'cup_red', 'ugo', ['cup_white', 'cup_black', 'cup_yellow'], '"Kapu iyi" = this cup (the red one he points at).', "« Kapu iyi » = cette tasse (la rouge).")),
    (13, m(None, '"Chingwa ichi ndechako." Whose bread?', '« Chingwa ichi ndechako. » À qui est le pain ?', 'Yours', ['Yours', 'Mine', "Nobody's", "Sekuru's"], ['À toi', 'À moi', 'À personne', 'À Sekuru'])),
    (17, ty(None, 'Say "it is mine".', "Dis « c'est à moi ».", 'Ndezvangu')),
])

B5 = revision('sn-k4b5-', [B1, B2, B3, B4])

B6 = day('sn-k4b6-', [
    (1, m(None, 'A child comes in: "Ndinoda chingwa, asi handina mari." What does it mean?', 'Un enfant entre : « Ndinoda chingwa, asi handina mari. » Que veut-il dire ?',
          'I want bread, but I have no money', ['I want bread, but I have no money', 'I have bread and money', 'I sell bread', 'I do not want bread'],
          ["Je veux du pain, mais je n'ai pas d'argent", "J'ai du pain et de l'argent", 'Je vends du pain', 'Je ne veux pas de pain'],
          ex='"Asi" = but.', exf="« Asi » = mais.")),
    (4, shop(None, 'Tora chingwa ichi, chipo.', 'bread', 'woman', ['soap', 'eggs', 'oil'], 'Mai Moyo gives it as a gift ("chipo"): hand him the bread.', "Mai Moyo l'offre (« chipo ») : donne-lui le pain.")),
    (7, m(None, 'Sekuru asks for sugar. It is sold out. What do you say?', "Sekuru demande du sucre. Il n'y en a plus. Que dis-tu ?", 'Shuga yapera, Sekuru',
          ['Shuga yapera, Sekuru', 'Shuga iripo, Sekuru', 'Ndinoda shuga, Sekuru', 'Ndezvangu, Sekuru'])),
    (10, pay(None, 'Une mari here? Madhora makumi mana.', 40, 'elder', 'Forty dollars.', "Quarante dollars.")),
    (13, put(None, 'Isa sipo pasi pechigaro.', 'soap', 'bench', 'woman', [('soap', 'shelf'), ('soap', 'basket'), ('bread', 'bench')], 'Soap under the bench.', "Le savon sous le banc.")),
    (16, m(None, 'Closing time. Mai Moyo: "Nhasi ndatengesa zvakawanda!" How was the day?', 'La fermeture. Mai Moyo : « Nhasi ndatengesa zvakawanda ! » Comment était la journée ?', 'She sold a lot',
           ['She sold a lot', 'She bought a lot', 'She slept a lot', 'She sold nothing'], ['Elle a beaucoup vendu', 'Elle a beaucoup acheté', 'Elle a beaucoup dormi', "Elle n'a rien vendu"])),
], [B1, B2, B3, B4])

B7 = boss('sn-k4b7-',
          m(None, 'The trader test. A customer: "Mupunga uripo here?" There is none. Best answer?', "L'épreuve du commerçant. Un client : « Mupunga uripo here ? » Il n'y en a pas. Meilleure réponse ?",
            'Kwete, hazvipo. Dzoka mangwana', ['Kwete, hazvipo. Dzoka mangwana', 'Hongu, uripo', 'Ndinoda mupunga', 'Ndezvangu'], talk=talk('elder', 'Mupunga uripo here?', False)),
          m(None, 'Mai Moyo: "Unoziva kutengesa!" What does she say?', "Mai Moyo : « Unoziva kutengesa ! » Que dit-elle ?", 'You know how to sell!',
            ['You know how to sell!', 'You are late!', 'Go home!', 'Buy bread!'], ['Tu sais vendre !', 'Tu es en retard !', 'Rentre !', 'Achète du pain !'],
            ex='"Unoziva" = you know, "kutengesa" = to sell.', exf="« Unoziva » = tu sais, « kutengesa » = vendre.", talk=talk('woman', 'Unoziva kutengesa!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('sn-k4b-1', "Ndinoda, handidi: I want, I don't want", 'Ndinoda, handidi : je veux, je ne veux pas', B1),
      ('sn-k4b-2', 'Ndine mari: having, buying, selling', "Ndine mari : avoir, acheter, vendre", B2),
      ('sn-k4b-3', 'Zviripo, zvapera: there is, sold out', "Zviripo, zvapera : il y en a, épuisé", B3),
      ('sn-k4b-4', 'Ndezvangu, ndezvako: mine and yours', 'Ndezvangu, ndezvako : à moi et à toi', B4),
      ('sn-k4b-5', 'Revision: the wants chest', 'Révision : le coffre des envies', B5),
      ('sn-k4b-6', 'A busy afternoon at the shop', 'Un après-midi chargé à la boutique', B6),
      ('sn-k4b-7', 'The trader test', "L'épreuve du commerçant", B7)]

# ══ Section 3: describing things (Igbo: nnukwu / obere, ọhụrụ / ochie at the cloth stall, ọkụ / oyi, dear / cheap, heavy / light) ══
A = 'sn-k4c1-'
C1 = topic(A, [
    ('Huru', 'Big', 'Grand', '"Huru" = big; it changes with the thing: zambia huru, bhegi guru.', "« Huru » = grand ; il change avec la chose : zambia huru, bhegi guru."),
    ('Diki', 'Small', 'Petit', None, None),
    ('Jira', 'Cloth', 'Tissu', None, None),
    ('Zambia', 'Wrap cloth', 'Pagne', '"Zambia" = the bright printed wrap women tie over a skirt or carry a baby in.', "« Zambia » = le pagne imprimé que les femmes nouent ou utilisent pour porter un bébé."),
    ('Hembe', 'Shirt', 'Chemise', None, None),
    ('Ngowani', 'Hat, cap', 'Chapeau, bonnet', None, None),
], [
    (1, cloth(None, 'Ndipe zambia huru.', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], '"Zambia huru" = the big wrap cloth.', "« Zambia huru » = le grand pagne.")),
    (5, cloth(None, 'Ndinoda ngowani diki.', 'okpu', 'ugo', ['akwa', 'uwe', 'shoes'], '"Ngowani diki" = the small cap.', "« Ngowani diki » = le petit bonnet.")),
    (9, m(None, 'Which cloth do women wrap and carry babies in?', 'Quel tissu les femmes nouent-elles pour porter les bébés ?', 'Zambia',
          ['Zambia', 'Sipo', 'Chingwa', 'Kapu'])),
    (13, cloth(None, 'Ndipe hembe.', 'uwe', 'elder', ['akwa', 'okpu', 'bag'], '"Hembe" = shirt.', "« Hembe » = chemise.")),
    (17, m(None, 'An elephant is ... ?', 'Un éléphant est ... ?', 'Huru', ['Huru', 'Diki', 'Chena', 'Zvapera'])),
])

A = 'sn-k4c2-'
C2 = topic(A, [
    ('Itsva', 'It is new', "C'est neuf", None, None),
    ('Yekare', 'Old (things)', 'Vieux (objets)', None, None),
    ('Shangu', 'Shoes, sandals', 'Chaussures, sandales', None, None),
    ('Dhuku', 'Head-tie', 'Foulard', None, None),
    ('Yakanaka', 'It is beautiful', "C'est beau", None, None),
    ('Tarisa', 'Look', 'Regarde', None, None),
], [
    (1, cloth(None, 'Ndinoda shangu itsva.', 'shoes', 'woman', ['akwa', 'ichafu', 'bag'], '"Shangu itsva" = new shoes.', "« Shangu itsva » = des chaussures neuves.")),
    (5, cloth(None, 'Ndipe dhuku, rakanaka!', 'ichafu', 'elder', ['okpu', 'uwe', 'shoes'], '"Dhuku" = head-tie; "rakanaka" = it is beautiful (agrees with dhuku).', "« Dhuku » = foulard ; « rakanaka » = il est beau.")),
    (9, m(None, '"Shangu dzangu ndedzekare." What are her shoes like?', '« Shangu dzangu ndedzekare. » Comment sont ses chaussures ?', 'Old', ['Old', 'New', 'Big', 'Red'],
          ['Vieilles', 'Neuves', 'Grandes', 'Rouges'])),
    (13, m(None, 'Rufaro holds up a zambia: "Tarisa! Yakanaka!" What does she say?', "Rufaro montre un pagne : « Tarisa ! Yakanaka ! » Que dit-elle ?", 'Look! It is beautiful!',
           ['Look! It is beautiful!', 'Look! It is old!', 'Buy it now!', 'It is finished!'], ["Regarde ! C'est beau !", "Regarde ! C'est vieux !", 'Achète-le !', "C'est fini !"],
           talk=talk('woman', 'Tarisa! Yakanaka!', True))),
    (17, cloth(None, 'Tora mari.', 'money', 'woman', ['akwa', 'uwe', 'shoes'], "Sold: take the money.", "Vendu : prends l'argent.")),
])

A = 'sn-k4c3-'
C3 = topic(A, [
    ('Zvinopisa', 'It is hot', "C'est chaud", '"Kupisa" = to be hot: "zvinopisa" = it is hot (food, water).', "« Kupisa » = être chaud : « zvinopisa » = c'est chaud."),
    ('Zvinotonhora', 'It is cold', "C'est froid", None, None),
    ('Muriwo', 'Greens, relish', 'Légumes, sauce', '"Muriwo" = the green-leaf relish eaten with sadza.', "« Muriwo » = la sauce de feuilles vertes mangée avec le sadza."),
    ('Sadza', 'Sadza', 'Sadza', '"Sadza" = thick white maize porridge: the meal of every day in Zimbabwe.', "« Sadza » = bouillie épaisse de maïs blanc : le repas de tous les jours au Zimbabwe."),
    ('Mvura inotonhora', 'Cold water', 'Eau froide', None, None),
    ('Kutonhora', 'To be cold', 'Être froid', None, None),
], [
    (1, m(None, 'Tinashe tastes the relish too fast: "Zvinopisa!" What happened?', 'Tinashe goûte la sauce trop vite : « Zvinopisa ! » Que se passe-t-il ?', 'It is hot',
          ['It is hot', 'It is cold', 'It is old', 'It is finished'], ["C'est chaud", "C'est froid", "C'est vieux", "C'est fini"], talk=talk('ugo', 'Zvinopisa!', False))),
    (5, cook(None, 'Muriwo watonhora. Ndiunzire huni.', 'wood', 'woman', ['salt', 'water', 'plate'], 'The relish has gone cold: bring firewood to warm it.', "La sauce est froide : apporte du bois pour la chauffer.")),
    (9, m(None, 'A hot day. What do you ask for?', 'Une journée chaude. Que demandes-tu ?', 'Mvura inotonhora', ['Mvura inotonhora', 'Muriwo unopisa', 'Huni', 'Zambia huru'])),
    (13, cook(None, 'Ndiunzire sadza nemuriwo.', 'food', 'woman', ['plate', 'wood', 'pepper'], 'Bring the sadza and relish.', "Apporte le sadza et la sauce.")),
    (17, ty(None, 'Say "it is cold".', "Dis « c'est froid ».", 'Zvinotonhora')),
])

A = 'sn-k4c4-'
C4 = topic(A, [
    ('Zvinodhura', 'It is expensive', "C'est cher", None, None),
    ('Zvakachipa', 'It is cheap', "Ce n'est pas cher", None, None),
    ('Deredza mutengo', 'Lower the price', 'Baisse le prix', None, None),
    ('Zvinorema', 'It is heavy', "C'est lourd", None, None),
    ('Zvakareruka', 'It is light', "C'est léger", None, None),
    ('Mutengo', 'Price', 'Prix', None, None),
], [
    (1, m(None, 'The zambia is 50 dollars. Rufaro gasps: "Zvinodhura!" What does she mean?', "Le pagne coûte 50 dollars. Rufaro s'exclame : « Zvinodhura ! » Que veut-elle dire ?", 'It is expensive',
          ['It is expensive', 'It is cheap', 'It is heavy', 'It is beautiful'], ["C'est cher", "Ce n'est pas cher", "C'est lourd", "C'est beau"],
          talk=talk('woman', 'Zvinodhura!', False))),
    (5, m(None, 'Rufaro wants a lower price. What does she say?', 'Rufaro veut un prix plus bas. Que dit-elle ?', 'Deredza mutengo',
          ['Deredza mutengo', 'Zvakachipa', 'Ndipe chenji', 'Yakanaka'], ex='"Deredza mutengo" = bring the price down.', exf="« Deredza mutengo » = baisse le prix.")),
    (9, m(None, 'Tinashe lifts the rice sack: "Zvinorema!" How is it?', 'Tinashe soulève le sac de riz : « Zvinorema ! » Comment est-il ?', 'Heavy',
          ['Heavy', 'Light', 'Cheap', 'Cold'], ['Lourd', 'Léger', 'Pas cher', 'Froid'])),
    (13, cloth(None, 'Zvakachipa! Ndipe zambia.', 'akwa', 'elder', ['uwe', 'okpu', 'shoes'], 'A cheap price: he buys the cloth.', "Un bon prix : il achète le pagne.")),
    (17, m(None, 'A feather is ... ?', 'Une plume est ... ?', 'Zvakareruka', ['Zvakareruka', 'Zvinorema', 'Zvinodhura', 'Zvinopisa'])),
])

C5 = revision('sn-k4c5-', [C1, C2, C3, C4])

C6 = day('sn-k4c6-', [
    (1, cloth(None, 'Ndipe zambia huru.', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], 'The big wrap cloth.', "Le grand pagne.")),
    (4, m(None, 'Rufaro: "Zvinodhura. Deredza mutengo!" What is she doing?', 'Rufaro : « Zvinodhura. Deredza mutengo ! » Que fait-elle ?', 'Bargaining',
          ['Bargaining', 'Singing', 'Cooking', 'Sleeping'], ['Elle marchande', 'Elle chante', 'Elle cuisine', 'Elle dort'])),
    (7, cloth(None, 'Ndinoda shangu itsva.', 'shoes', 'ugo', ['akwa', 'ichafu', 'bag'], 'New shoes.', "Des chaussures neuves.")),
    (10, cloth(None, 'Tora mari.', 'money', 'woman', ['akwa', 'uwe', 'shoes'], 'Take the money.', "Prends l'argent.")),
    (13, cook(None, 'Ndiunzire mvura inotonhora, kuri kupisa nhasi.', 'water', 'woman', ['wood', 'plate', 'sit'], 'A hot day: bring cold water.', "Une journée chaude : apporte de l'eau froide.")),
    (16, m(None, 'The bag of rice "zvinorema". Who helps Tinashe carry it?', 'Le sac de riz « zvinorema ». Qui aide Tinashe à le porter ?', 'You',
           ['You', 'Nobody', 'The goat', 'The wind'], ['Toi', 'Personne', 'La chèvre', 'Le vent'])),
], [C1, C2, C3, C4])

C7 = boss('sn-k4c7-',
          m(None, 'The describing test. A big, new, beautiful zambia. Which is right?', "L'épreuve des descriptions. Un grand pagne neuf et beau. Lequel est juste ?",
            'Zambia huru itsva, yakanaka', ['Zambia huru itsva, yakanaka', 'Zambia diki yekare', 'Zambia inopisa', 'Zambia yapera'], talk=talk('woman', 'Tarisa zambia iyi!', True)),
          m(None, 'Mai Moyo: "Unoziva kutsanangura zvinhu!" What does she say?', "Mai Moyo : « Unoziva kutsanangura zvinhu ! » Que dit-elle ?", 'You can describe things!',
            ['You can describe things!', 'You are late!', 'Go home!', 'Buy the cloth!'], ['Tu sais décrire les choses !', 'Tu es en retard !', 'Rentre !', 'Achète le pagne !'],
            ex='"Zvinhu" = things, "kutsanangura" = to explain, describe.', exf="« Zvinhu » = les choses, « kutsanangura » = expliquer, décrire.", talk=talk('woman', 'Unoziva kutsanangura zvinhu!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('sn-k4c-1', 'Huru, diki: big and small', 'Huru, diki : grand et petit', C1),
      ('sn-k4c-2', 'Itsva, yekare: new and old at the zambia stall', 'Itsva, yekare : neuf et vieux au stand de pagnes', C2),
      ('sn-k4c-3', 'Zvinopisa, zvinotonhora: hot and cold', 'Zvinopisa, zvinotonhora : chaud et froid', C3),
      ('sn-k4c-4', 'Zvinodhura: dear, cheap, heavy, light', 'Zvinodhura : cher, pas cher, lourd, léger', C4),
      ('sn-k4c-5', 'Revision: the describing chest', 'Révision : le coffre des descriptions', C5),
      ('sn-k4c-6', 'Shopping at the zambia stall', 'Les courses au stand de pagnes', C6),
      ('sn-k4c-7', 'The describing test', "L'épreuve des descriptions", C7)]

if __name__ == '__main__':
    lk.write(START, END, 4, {1: S1, 2: S2, 3: S3})
