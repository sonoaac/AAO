"""Chichewa stage 4, Sitolo ya Mayi Phiri (Mayi Phiri's shop): 3 sections x 7 lessons (12/15, notes/chichewa-plan.md).
Mirrors shona_stage4.py slot for slot (= IGBO stage 4): buying + colours + prices in K10 notes + on / in / under; I want,
I have (ndikufuna / sindikufuna, ndili ndi / ndilibe, kugula / kugulitsa, zilipo / zatha, ndi changa / ndi chako);
describing at the chitenje stall (chachikulu / chaching'ono, chatsopano / chakale, chotentha / chozizira, zodula /
zotchipa, cholemera / chopepuka). Colours come AFTER the noun and agree with it: kapu yofiira (a red cup).
Run AFTER chichewa_stage3.py:  python art/lessons/chichewa_stage4.py   (every line needs native review)"""
import importlib.util
from pathlib import Path


HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('lk', HERE / 'chichewa_kit.py')
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
spec3 = importlib.util.spec_from_file_location('l3', HERE / 'chichewa_stage3.py')
l3 = importlib.util.module_from_spec(spec3); spec3.loader.exec_module(l3)
m, ty, talk, act, WHO = lk.m, lk.ty, lk.talk, lk.act, lk.WHO
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
cook = l3.cook
START, END = '  // >>> stage-4 (art/lessons/chichewa_stage4.py)', '  // <<< stage-4'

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
    return m(i, f'{WHO[npc]} brought things for the shop and says: "{line}" Pay with K10 notes.',
             f'{WHO[npc]} a livré la boutique et dit : « {line} » Paie avec des billets de 10 K.',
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
A = 'ny-k4a1-'
A1 = topic(A, [
    ('Sopo', 'Soap', 'Savon', None, None),
    ('Buledi', 'Bread', 'Pain', None, None),
    ('Mazira', 'Eggs', 'Œufs', '"Dzira" = one egg, "mazira" = eggs.', "« Dzira » = un œuf, « mazira » = des œufs."),
    ('Mafuta', 'Oil', 'Huile', '"Mafuta" = cooking oil.', "« Mafuta » = huile de cuisine."),
    ('Mpunga', 'Rice', 'Riz', None, None),
    ('Shuga', 'Sugar', 'Sucre', None, None),
    ('Wogulitsa', 'Seller', 'Vendeur', '"Wogulitsa" = seller: from kugulitsa = to sell.', "« Wogulitsa » = vendeur : de kugulitsa = vendre."),
], [
    (1, shop(None, 'Chonde, ndipatseni sopo.', 'soap', 'woman', ['bread', 'eggs', 'oil'], '"Sopo" = soap.', "« Sopo » = savon.")),
    (4, shop(None, 'Ndipatseni buledi.', 'bread', 'ugo', ['soap', 'rice', 'sugar'], '"Buledi" = bread.', "« Buledi » = pain.")),
    (7, shop(None, 'Ndikufuna mazira.', 'eggs', 'elder', ['bread', 'oil', 'rice'], '"Mazira" = eggs.', "« Mazira » = œufs.")),
    (10, shop(None, 'Ndipatseni mafuta, mwana wanga.', 'oil', 'elder', ['soap', 'eggs', 'sugar'], '"Mafuta" = oil.', "« Mafuta » = huile.")),
    (13, shop(None, 'Kodi mpunga ulipo? Ndipatseni.', 'rice', 'woman', ['bread', 'oil', 'sugar'], '"Kodi mpunga ulipo?" = is there rice? "Ndipatseni" = give me.',
              "« Kodi mpunga ulipo ? » = il y a du riz ? « Ndipatseni » = donnez-moi.")),
    (16, shop(None, "Ndipatseni shuga pang'ono.", 'sugar', 'ugo', ['soap', 'eggs', 'rice'], "\"Shuga\" = sugar, \"pang'ono\" = a little.", "« Shuga » = sucre, « pang'ono » = un peu.")),
    (19, m(None, 'Mayi Phiri says "Ndinu wogulitsa wabwino!" What are you?', 'Mayi Phiri dit « Ndinu wogulitsa wabwino ! » Que es-tu ?', 'A good seller',
           ['A good seller', 'A good cook', 'A teacher', 'A drummer'], ['Un bon vendeur', 'Un bon cuisinier', 'Un enseignant', 'Un tambourineur'])),
])

A = 'ny-k4a2-'
A2 = topic(A, [
    ('Yofiira', 'Red', 'Rouge', 'The colour comes after the thing and agrees with it: "kapu yofiira" = a red cup.', "La couleur vient après la chose et s'accorde : « kapu yofiira » = une tasse rouge."),
    ('Yoyera', 'White', 'Blanc', None, None),
    ('Yakuda', 'Black', 'Noir', None, None),
    ('Yachikasu', 'Yellow', 'Jaune', None, None),
    ('Yobiriwira', 'Green', 'Vert', None, None),
    ('Kapu', 'Cup', 'Tasse', None, None),
], [
    (1, shop(None, 'Ndipatseni kapu yofiira.', 'cup_red', 'woman', ['cup_white', 'cup_black', 'cup_yellow'], '"Kapu yofiira" = the red cup: the colour comes after.',
             "« Kapu yofiira » = la tasse rouge : la couleur vient après.")),
    (4, shop(None, 'Ndikufuna kapu yoyera.', 'cup_white', 'elder', ['cup_red', 'cup_black', 'cup_yellow'], '"Yoyera" = white.', "« Yoyera » = blanc.")),
    (7, shop(None, 'Kapu yakuda, chonde.', 'cup_black', 'ugo', ['cup_red', 'cup_white', 'cup_yellow'], '"Yakuda" = black.', "« Yakuda » = noir.")),
    (10, shop(None, 'Ndipatseni kapu yachikasu.', 'cup_yellow', 'woman', ['cup_red', 'cup_white', 'cup_black'], '"Yachikasu" = yellow.', "« Yachikasu » = jaune.")),
    (13, m(None, "Malawi's flag has black, red and green stripes and a red rising sun. Which word is red?",
           'Le drapeau du Malawi a des bandes noire, rouge et verte et un soleil levant rouge. Quel mot veut dire rouge ?', 'Yofiira',
           ['Yofiira', 'Yoyera', 'Yachikasu', 'Yakuda'], ex='The rising sun on the black stripe stands for the dawn of hope and freedom for Africa.',
           exf="Le soleil levant sur la bande noire représente l'aube de l'espoir et de la liberté pour l'Afrique.")),
    (16, shop(None, 'Kapu yofiira, osati yoyera.', 'cup_red', 'elder', ['cup_white', 'cup_black', 'cup_yellow'], '"Osati" = not: the red one, not the white one.',
              "« Osati » = pas : la rouge, pas la blanche.")),
])

A = 'ny-k4a3-'
A3 = topic(A, [
    ('Kwacha', 'Kwacha, the money of Malawi', 'Kwacha, la monnaie du Malawi', '"Kwacha" = the money of Malawi; the word also means dawn. Prices are written K: K30 = kwacha makumi atatu.',
     "« Kwacha » = la monnaie du Malawi ; le mot veut aussi dire l'aube. Les prix s'écrivent K : K30 = kwacha makumi atatu."),
    ('Makumi atatu', 'Thirty', 'Trente', None, None),
    ('Makumi anayi', 'Forty', 'Quarante', None, None),
    ('Makumi asanu', 'Fifty', 'Cinquante', None, None),
    ('Lipirani', 'Pay (polite)', 'Payez', None, None),
    ('Ndipatseni chenji', 'Give me the change', 'Rendez-moi la monnaie', None, None),
], [
    (2, pay(None, 'Kwacha makumi awiri.', 20, 'elder', '"Kwacha makumi awiri" = twenty kwacha: two K10 notes.', "« Kwacha makumi awiri » = vingt kwacha : deux billets de 10.")),
    (6, pay(None, 'Lipirani kwacha makumi atatu.', 30, 'woman', '"Makumi atatu" = thirty.', "« Makumi atatu » = trente.")),
    (10, pay(None, 'Zonse pamodzi kwacha makumi anayi.', 40, 'ugo', '"Zonse pamodzi" = all together: forty kwacha.', "« Zonse pamodzi » = le tout : quarante kwacha.")),
    (14, pay(None, 'Kwacha makumi asanu.', 50, 'elder', '"Makumi asanu" = fifty.', "« Makumi asanu » = cinquante.")),
    (17, m(None, 'You paid too much. What do you ask for?', 'Tu as trop payé. Que demandes-tu ?', 'Ndipatseni chenji',
           ['Ndipatseni chenji', 'Ndipatseni sopo', 'Lipirani', 'Pitani bwino'], ex='"Chenji" = change (the money back).', exf="« Chenji » = la monnaie.")),
])

A = 'ny-k4a4-'
A4 = topic(A, [
    ('Pamwamba pa', 'On, on top of', 'Sur', None, None),
    ('Mkati mwa', 'In, inside', 'Dans', None, None),
    ('Pansi pa', 'Under', 'Sous', None, None),
    ('Ika', 'Put', 'Mets', '"Ika ... pa tebulo" = put on the table, "ika ... mu dengu" = put in the basket, "ika ... pansi pa benchi" = put under the bench.',
     "« Ika ... pa tebulo » = mets sur la table, « ika ... mu dengu » = mets dans le panier, « ika ... pansi pa benchi » = mets sous le banc."),
    ('Dengu', 'Basket', 'Panier', None, None),
    ('Benchi', 'Bench', 'Banc', None, None),
], [
    (2, put(None, 'Ika sopo pa tebulo.', 'soap', 'shelf', 'woman', [('soap', 'basket'), ('bread', 'shelf'), ('soap', 'bench')],
            '"Pa tebulo" = on the table.', "« Pa tebulo » = sur la table.")),
    (6, put(None, 'Ika buledi mu dengu.', 'bread', 'basket', 'woman', [('bread', 'shelf'), ('eggs', 'basket'), ('bread', 'bench')],
            '"Mu dengu" = in the basket.', "« Mu dengu » = dans le panier.")),
    (10, put(None, 'Ika mafuta pansi pa benchi.', 'oil', 'bench', 'elder', [('oil', 'shelf'), ('oil', 'basket'), ('rice', 'bench')],
             '"Pansi pa benchi" = under the bench.', "« Pansi pa benchi » = sous le banc.")),
    (14, put(None, "Ika mazira pa tebulo, pang'onopang'ono!", 'eggs', 'shelf', 'ugo', [('eggs', 'basket'), ('sugar', 'shelf'), ('eggs', 'bench')],
             'Eggs on the table: slowly!', "Les œufs sur la table : doucement !")),
    (18, put(None, 'Ika shuga mu dengu.', 'sugar', 'basket', 'woman', [('sugar', 'shelf'), ('soap', 'basket'), ('sugar', 'bench')],
             'Sugar in the basket.', "Le sucre dans le panier.")),
])

A5 = revision('ny-k4a5-', [A1, A2, A3, A4])

A6 = day('ny-k4a6-', [
    (1, m(None, 'Mayi Phiri opens her shop: "Moni! Bwerani mudzandithandize." What does she want?', "Mayi Phiri ouvre sa boutique : « Moni ! Bwerani mudzandithandize. » Que veut-elle ?", 'Help',
          ['Help', 'Money', 'Water', 'A song'], ["De l'aide", "De l'argent", "De l'eau", 'Une chanson'], talk=talk('woman', 'Moni! Bwerani mudzandithandize.', True))),
    (4, shop(None, 'Ndipatseni buledi ndi mazira... buledi choyamba.', 'bread', 'ugo', ['eggs', 'soap', 'oil'], 'Bread first ("choyamba" = first).', "Le pain d'abord (« choyamba » = d'abord).")),
    (7, shop(None, 'Kapu yachikasu.', 'cup_yellow', 'elder', ['cup_red', 'cup_white', 'cup_black'], 'The yellow cup.', "La tasse jaune.")),
    (10, put(None, 'Ika mpunga mu dengu.', 'rice', 'basket', 'woman', [('rice', 'shelf'), ('soap', 'basket'), ('rice', 'bench')], 'Rice in the basket.', "Le riz dans le panier.")),
    (13, pay(None, 'Kwacha makumi atatu.', 30, 'elder', 'Thirty kwacha for the delivery.', "Trente kwacha pour la livraison.")),
    (16, shop(None, 'Ndipatseni mafuta.', 'oil', 'woman', ['soap', 'eggs', 'sugar'], 'Oil for the relish.', "De l'huile pour la sauce.")),
    (19, cook(None, 'Ndibweretsereni mbale, tidye!', 'food', 'woman', ['plate', 'wood', 'pepper'], '"Tidye" = let us eat: lunch at the shop.', "« Tidye » = mangeons : le déjeuner à la boutique.")),
], [A1, A2, A3, A4])

A7 = boss('ny-k4a7-',
          m(None, 'The shop test. A woman wants the white cup and some soap. What does she say?', "L'épreuve de la boutique. Une femme veut la tasse blanche et du savon. Que dit-elle ?",
            'Ndipatseni kapu yoyera ndi sopo', ['Ndipatseni kapu yoyera ndi sopo', 'Ndipatseni kapu yakuda ndi buledi', 'Ndipatseni mpunga ndi mafuta', 'Ndipatseni mazira'],
            ex='"Ndi" between two things = and: kapu yoyera NDI sopo.', exf="« Ndi » entre deux choses = et : kapu yoyera NDI sopo.", talk=talk('woman', 'Chonde...', False)),
          m(None, 'Mayi Phiri: "Ndinu wogulitsa!" What are you now?', 'Mayi Phiri : « Ndinu wogulitsa ! » Que es-tu maintenant ?', 'A seller',
            ['A seller', 'A teacher', 'A cook', 'A guest'], ['Un vendeur', 'Un enseignant', 'Un cuisinier', 'Un invité'],
            ex='"Wogulitsa" = a seller: your title for this stage!', exf="« Wogulitsa » = un vendeur : ton titre !", talk=talk('woman', 'Mwachita bwino! Ndinu wogulitsa!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('ny-k4a-1', "Mayi Phiri's shop: what is for sale", 'La boutique de Mayi Phiri : ce qui est à vendre', A1),
      ('ny-k4a-2', 'Yofiira, yoyera, yakuda: colours', 'Yofiira, yoyera, yakuda : les couleurs', A2),
      ('ny-k4a-3', 'Kwacha: paying in kwacha', 'Kwacha : payer en kwacha', A3),
      ('ny-k4a-4', 'Pamwamba, mkati, pansi: on, in, under', 'Pamwamba, mkati, pansi : sur, dans, sous', A4),
      ('ny-k4a-5', 'Revision: the shop chest', 'Révision : le coffre de la boutique', A5),
      ('ny-k4a-6', 'A day at the shop', 'Une journée à la boutique', A6),
      ('ny-k4a-7', 'The shop test', "L'épreuve de la boutique", A7)]

# ══ Section 2: I want, I have (Igbo: achọrọ / enwere, buy / sell, nke m / nke gị) ══
A = 'ny-k4b1-'
B1 = topic(A, [
    ('Ndikufuna', 'I want', 'Je veux', None, None),
    ('Sindikufuna', "I don't want", 'Je ne veux pas', '"Ndikufuna" = I want; "sindikufuna" = I do not want (si- at the start again).', "« Ndikufuna » = je veux ; « sindikufuna » = je ne veux pas (encore si- au début)."),
    ('Mukufuna chiyani?', 'What do you want?', 'Que voulez-vous ?', None, None),
    ('Zina', 'Some, others', 'Certains, autres', None, None),
    ("Pang'ono", 'A little', 'Un peu', None, None),
    ('Zambiri', 'A lot, many', 'Beaucoup', None, None),
], [
    (1, m(None, 'Mayi Phiri asks a child "Mukufuna chiyani?" What does she ask?', 'Mayi Phiri demande à un enfant « Mukufuna chiyani ? » Que demande-t-elle ?', 'What do you want?',
          ['What do you want?', 'Where do you live?', 'How old are you?', 'Who are you?'], ['Que veux-tu ?', 'Où habites-tu ?', 'Quel âge as-tu ?', 'Qui es-tu ?'],
          talk=talk('woman', 'Mukufuna chiyani?', False, 'Ndikufuna buledi!'))),
    (5, shop(None, "Ndikufuna shuga pang'ono.", 'sugar', 'ugo', ['soap', 'eggs', 'rice'], "\"Pang'ono\" = a little.", "« Pang'ono » = un peu.")),
    (9, m(None, 'You are offered very hot chilli relish, but you do not want it. What do you say?', "On te propose une sauce très pimentée, mais tu n'en veux pas. Que dis-tu ?", 'Ayi, sindikufuna, zikomo',
          ['Ayi, sindikufuna, zikomo', 'Inde, ndikufuna', 'Ndipatseni zina', 'Pepani'], ex='"Sindikufuna" = I don\'t want; add "zikomo" to be kind.', exf="« Sindikufuna » = je ne veux pas ; ajoute « zikomo » pour être gentil.")),
    (13, shop(None, 'Ndikufuna mazira ambiri!', 'eggs', 'elder', ['bread', 'oil', 'rice'], '"Ambiri" = a lot (it agrees with mazira).', "« Ambiri » = beaucoup (s'accorde avec mazira).")),
    (17, ty(None, 'Say you want rice.', 'Dis que tu veux du riz.', 'Ndikufuna mpunga')),
])

A = 'ny-k4b2-'
B2 = topic(A, [
    ('Ndili ndi ndalama', 'I have money', "J'ai de l'argent", None, None),
    ('Ndilibe ndalama', "I don't have money", "Je n'ai pas d'argent", None, None),
    ('Kugula', 'To buy', 'Acheter', None, None),
    ('Kugulitsa', 'To sell', 'Vendre', '"Kugula" = buy, "kugulitsa" = sell (make someone buy).', "« Kugula » = acheter, « kugulitsa » = vendre (faire acheter)."),
    ('Ndikugula', 'I am buying', "J'achète", None, None),
    ('Amagulitsa', 'He, she sells', 'Il, elle vend', None, None),
], [
    (1, m(None, 'Kondwani wants bread but says "Ndilibe ndalama." What is his problem?', 'Kondwani veut du pain mais dit « Ndilibe ndalama. » Quel est son problème ?', 'He has no money',
          ['He has no money', 'He is not hungry', 'He is lost', 'He is tired'], ["Il n'a pas d'argent", "Il n'a pas faim", 'Il est perdu', 'Il est fatigué'],
          talk=talk('ugo', 'Ndilibe ndalama...', False))),
    (5, m(None, 'Which word means "to sell"?', 'Quel mot veut dire « vendre » ?', 'Kugulitsa', ['Kugulitsa', 'Kugula', 'Kulipira', 'Kuika'])),
    (9, m(None, '"Mayi Phiri amagulitsa buledi." What does she do?', '« Mayi Phiri amagulitsa buledi. » Que fait-elle ?', 'She sells bread',
          ['She sells bread', 'She buys bread', 'She eats bread', 'She bakes bread'], ['Elle vend du pain', 'Elle achète du pain', 'Elle mange du pain', 'Elle fait du pain'])),
    (13, pay(None, 'Muli ndi ndalama? Lipirani kwacha makumi awiri.', 20, 'woman', '"Muli ndi ndalama?" = do you have money?', "« Muli ndi ndalama ? » = avez-vous de l'argent ?")),
    (17, ty(None, 'Say you have money.', "Dis que tu as de l'argent.", 'Ndili ndi ndalama')),
])

A = 'ny-k4b3-'
B3 = topic(A, [
    ('Zilipo', 'There is some', 'Il y en a', None, None),
    ('Palibe', 'There is none', "Il n'y en a pas", '"Palibe" = there is none; you met it in "Palibe vuto" = no problem.', "« Palibe » = il n'y en a pas ; tu l'as vu dans « Palibe vuto » = pas de problème."),
    ('Zatha', 'It is finished', "C'est fini", None, None),
    ('Mawa', 'Tomorrow', 'Demain', None, None),
    ('Bweraninso', 'Come again', 'Revenez', '"-nso" at the end = again: bwerani = come, bweraninso = come again.', "« -nso » à la fin = encore : bwerani = venez, bweraninso = revenez."),
    ('Bweraninso mawa', 'Come back tomorrow', 'Revenez demain', None, None),
], [
    (1, m(None, 'Agogo asks "Kodi mazira alipo?" There are eggs. What do you answer?', 'Agogo demande « Kodi mazira alipo ? » Il y a des œufs. Que réponds-tu ?', 'Inde, alipo',
          ['Inde, alipo', 'Ayi, palibe', 'Zatha', 'Sindikufuna'], ex='"Alipo" = they are here: it agrees with mazira.', exf="« Alipo » = ils sont là : s'accorde avec mazira.",
          talk=talk('elder', 'Kodi mazira alipo?', False))),
    (5, m(None, 'All the bread is sold. What does Mayi Phiri say?', 'Tout le pain est vendu. Que dit Mayi Phiri ?', 'Buledi watha',
          ['Buledi watha', 'Buledi ulipo', 'Ndikufuna buledi', 'Ndikugula buledi'], ex='"Watha" = it is finished, sold out (zatha agrees with buledi: watha).', exf="« Watha » = c'est fini, épuisé.")),
    (9, m(None, '"Mpunga palibe. Bweraninso mawa." What should the customer do?', '« Mpunga palibe. Bweraninso mawa. » Que doit faire le client ?', 'Come back tomorrow',
          ['Come back tomorrow', 'Pay now', 'Take the rice', 'Sit down'], ['Revenir demain', 'Payer maintenant', 'Prendre le riz', "S'asseoir"])),
    (13, shop(None, 'Kodi sopo ilipo? Ndipatseni imodzi.', 'soap', 'woman', ['bread', 'eggs', 'oil'], 'There is soap: give her one ("imodzi" = one).', "Il y a du savon : donne-lui en un (« imodzi » = un).")),
    (17, ty(None, 'Say "it is finished".', "Dis « c'est fini ».", 'Zatha')),
])

A = 'ny-k4b4-'
B4 = topic(A, [
    ('Ndi changa', 'It is mine', "C'est à moi", '"Changa" = mine, for a chi- thing (chikwama, chipewa); it changes with the thing.', "« Changa » = à moi, pour une chose en chi- (chikwama, chipewa) ; il change avec la chose."),
    ('Ndi chako', 'It is yours', "C'est à toi", None, None),
    ('Ndi cha ndani?', 'Whose is it?', "C'est à qui ?", None, None),
    ('Ichi', 'This', 'Ceci', None, None),
    ('Icho', 'That', 'Cela', None, None),
    ('Chikwama changa', 'My bag', 'Mon sac', None, None),
], [
    (1, m(None, 'A bag is left in the shop. Mayi Phiri asks "Ichi ndi cha ndani?" What does she ask?', 'Un sac est oublié à la boutique. Mayi Phiri demande « Ichi ndi cha ndani ? » Que demande-t-elle ?', 'Whose is this?',
          ['Whose is this?', 'What is this?', 'How much is this?', 'Where is this?'], ['À qui est-ce ?', "Qu'est-ce que c'est ?", 'Combien ça coûte ?', 'Où est-ce ?'],
          talk=talk('woman', 'Ichi ndi cha ndani?', False, 'Ndi changa!'))),
    (5, m(None, 'The bag is yours. What do you say?', 'Le sac est à toi. Que dis-tu ?', 'Ndi changa, chikwama changa', ['Ndi changa, chikwama changa', 'Ndi chako', 'Zatha', 'Sindikufuna'])),
    (9, shop(None, 'Kapu iyi ndi yanga. Ndipatseni.', 'cup_red', 'ugo', ['cup_white', 'cup_black', 'cup_yellow'], '"Kapu iyi" = this cup (the red one he points at); "yanga" = mine, for kapu.', "« Kapu iyi » = cette tasse (la rouge) ; « yanga » = à moi, pour kapu.")),
    (13, m(None, '"Buledi uyu ndi wako." Whose bread?', '« Buledi uyu ndi wako. » À qui est le pain ?', 'Yours', ['Yours', 'Mine', "Nobody's", "Agogo's"], ['À toi', 'À moi', 'À personne', 'À Agogo'])),
    (17, ty(None, 'Say "it is mine" (a chi- thing).', "Dis « c'est à moi » (une chose en chi-).", 'Ndi changa')),
])

B5 = revision('ny-k4b5-', [B1, B2, B3, B4])

B6 = day('ny-k4b6-', [
    (1, m(None, 'A child comes in: "Ndikufuna buledi, koma ndilibe ndalama." What does it mean?', 'Un enfant entre : « Ndikufuna buledi, koma ndilibe ndalama. » Que veut-il dire ?',
          'I want bread, but I have no money', ['I want bread, but I have no money', 'I have bread and money', 'I sell bread', 'I do not want bread'],
          ["Je veux du pain, mais je n'ai pas d'argent", "J'ai du pain et de l'argent", 'Je vends du pain', 'Je ne veux pas de pain'],
          ex='"Koma" = but.', exf="« Koma » = mais.")),
    (4, shop(None, 'Tenga buledi uyu, ndi mphatso.', 'bread', 'woman', ['soap', 'eggs', 'oil'], 'Mayi Phiri gives it as a gift ("mphatso"): hand him the bread.', "Mayi Phiri l'offre (« mphatso ») : donne-lui le pain.")),
    (7, m(None, 'Agogo asks for sugar. It is sold out. What do you say?', "Agogo demande du sucre. Il n'y en a plus. Que dis-tu ?", 'Shuga yatha, Agogo',
          ['Shuga yatha, Agogo', 'Shuga ilipo, Agogo', 'Ndikufuna shuga, Agogo', 'Ndi changa, Agogo'])),
    (10, pay(None, 'Muli ndi ndalama? Kwacha makumi anayi.', 40, 'elder', 'Forty kwacha.', "Quarante kwacha.")),
    (13, put(None, 'Ika sopo pansi pa benchi.', 'soap', 'bench', 'woman', [('soap', 'shelf'), ('soap', 'basket'), ('bread', 'bench')], 'Soap under the bench.', "Le savon sous le banc.")),
    (16, m(None, 'Closing time. Mayi Phiri: "Lero ndagulitsa zambiri!" How was the day?', 'La fermeture. Mayi Phiri : « Lero ndagulitsa zambiri ! » Comment était la journée ?', 'She sold a lot',
           ['She sold a lot', 'She bought a lot', 'She slept a lot', 'She sold nothing'], ['Elle a beaucoup vendu', 'Elle a beaucoup acheté', 'Elle a beaucoup dormi', "Elle n'a rien vendu"])),
], [B1, B2, B3, B4])

B7 = boss('ny-k4b7-',
          m(None, 'The trader test. A customer: "Kodi mpunga ulipo?" There is none. Best answer?', "L'épreuve du commerçant. Un client : « Kodi mpunga ulipo ? » Il n'y en a pas. Meilleure réponse ?",
            'Ayi, palibe. Bweraninso mawa', ['Ayi, palibe. Bweraninso mawa', 'Inde, ulipo', 'Ndikufuna mpunga', 'Ndi changa'], talk=talk('elder', 'Kodi mpunga ulipo?', False)),
          m(None, 'Mayi Phiri: "Mukudziwa kugulitsa!" What does she say?', "Mayi Phiri : « Mukudziwa kugulitsa ! » Que dit-elle ?", 'You know how to sell!',
            ['You know how to sell!', 'You are late!', 'Go home!', 'Buy bread!'], ['Tu sais vendre !', 'Tu es en retard !', 'Rentre !', 'Achète du pain !'],
            ex='"Mukudziwa" = you know, "kugulitsa" = to sell.', exf="« Mukudziwa » = vous savez, « kugulitsa » = vendre.", talk=talk('woman', 'Mukudziwa kugulitsa!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('ny-k4b-1', "Ndikufuna, sindikufuna: I want, I don't want", 'Ndikufuna, sindikufuna : je veux, je ne veux pas', B1),
      ('ny-k4b-2', 'Ndili ndi ndalama: having, buying, selling', "Ndili ndi ndalama : avoir, acheter, vendre", B2),
      ('ny-k4b-3', 'Zilipo, zatha: there is, sold out', "Zilipo, zatha : il y en a, épuisé", B3),
      ('ny-k4b-4', 'Ndi changa, ndi chako: mine and yours', 'Ndi changa, ndi chako : à moi et à toi', B4),
      ('ny-k4b-5', 'Revision: the wants chest', 'Révision : le coffre des envies', B5),
      ('ny-k4b-6', 'A busy afternoon at the shop', 'Un après-midi chargé à la boutique', B6),
      ('ny-k4b-7', 'The trader test', "L'épreuve du commerçant", B7)]

# ══ Section 3: describing things (Igbo: nnukwu / obere, ọhụrụ / ochie at the cloth stall, ọkụ / oyi, dear / cheap, heavy / light) ══
A = 'ny-k4c1-'
C1 = topic(A, [
    ('Chachikulu', 'Big (a chi- thing)', 'Grand (chose en chi-)', '"Chachikulu" = big, for a chi- thing: chitenje chachikulu. It changes with the thing.', "« Chachikulu » = grand, pour une chose en chi- : chitenje chachikulu. Il change avec la chose."),
    ("Chaching'ono", 'Small (a chi- thing)', 'Petit (chose en chi-)', None, None),
    ('Nsalu', 'Cloth', 'Tissu', None, None),
    ('Chitenje', 'Wrap cloth', 'Pagne', '"Chitenje" = the bright printed wrap women tie over a skirt or carry a baby in.', "« Chitenje » = le pagne imprimé que les femmes nouent ou utilisent pour porter un bébé."),
    ('Malaya', 'Shirt', 'Chemise', None, None),
    ('Chipewa', 'Hat, cap', 'Chapeau, bonnet', None, None),
], [
    (1, cloth(None, 'Ndipatseni chitenje chachikulu.', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], '"Chitenje chachikulu" = the big wrap cloth.', "« Chitenje chachikulu » = le grand pagne.")),
    (5, cloth(None, "Ndikufuna chipewa chaching'ono.", 'okpu', 'ugo', ['akwa', 'uwe', 'shoes'], "\"Chipewa chaching'ono\" = the small cap.", "« Chipewa chaching'ono » = le petit bonnet.")),
    (9, m(None, 'Which cloth do women wrap and carry babies in?', 'Quel tissu les femmes nouent-elles pour porter les bébés ?', 'Chitenje',
          ['Chitenje', 'Sopo', 'Buledi', 'Kapu'])),
    (13, cloth(None, 'Ndipatseni malaya.', 'uwe', 'elder', ['akwa', 'okpu', 'bag'], '"Malaya" = shirt.', "« Malaya » = chemise.")),
    (17, m(None, "Chikondi's chitenje is very big. Which word fits?", 'Le chitenje de Chikondi est très grand. Quel mot convient ?', 'Chachikulu',
           ['Chachikulu', "Chaching'ono", 'Zatha', 'Palibe'])),
])

A = 'ny-k4c2-'
C2 = topic(A, [
    ('Chatsopano', 'New (a chi- thing)', 'Neuf (chose en chi-)', '"Chatsopano" = new, for a chi- thing; shoes (nsapato) are "zatsopano".', "« Chatsopano » = neuf, pour une chose en chi- ; les chaussures (nsapato) sont « zatsopano »."),
    ('Chakale', 'Old (a chi- thing)', 'Vieux (chose en chi-)', None, None),
    ('Nsapato', 'Shoes', 'Chaussures', None, None),
    ('Duku', 'Head-tie', 'Foulard', None, None),
    ('Chokongola', 'Beautiful (a chi- thing)', 'Beau (chose en chi-)', None, None),
    ('Taonani', 'Look (polite)', 'Regardez', None, None),
], [
    (1, cloth(None, 'Ndikufuna nsapato zatsopano.', 'shoes', 'woman', ['akwa', 'ichafu', 'bag'], '"Nsapato zatsopano" = new shoes.', "« Nsapato zatsopano » = des chaussures neuves.")),
    (5, cloth(None, 'Ndipatseni duku lokongola.', 'ichafu', 'elder', ['okpu', 'uwe', 'shoes'], '"Duku" = head-tie; "lokongola" = beautiful (it agrees with duku).', "« Duku » = foulard ; « lokongola » = beau (s'accorde avec duku).")),
    (9, m(None, '"Nsapato zanga ndi zakale." What are her shoes like?', '« Nsapato zanga ndi zakale. » Comment sont ses chaussures ?', 'Old', ['Old', 'New', 'Big', 'Red'],
          ['Vieilles', 'Neuves', 'Grandes', 'Rouges'])),
    (13, m(None, 'Chikondi holds up a chitenje: "Taonani! Ndi chokongola!" What does she say?', "Chikondi montre un chitenje : « Taonani ! Ndi chokongola ! » Que dit-elle ?", 'Look! It is beautiful!',
           ['Look! It is beautiful!', 'Look! It is old!', 'Buy it now!', 'It is finished!'], ["Regardez ! C'est beau !", "Regardez ! C'est vieux !", 'Achetez-le !', "C'est fini !"],
           talk=talk('woman', 'Taonani! Ndi chokongola!', True))),
    (17, cloth(None, 'Tengani ndalama.', 'money', 'woman', ['akwa', 'uwe', 'shoes'], "Sold: take the money.", "Vendu : prends l'argent.")),
])

A = 'ny-k4c3-'
C3 = topic(A, [
    ('Chotentha', 'Hot (a chi- thing)', 'Chaud (chose en chi-)', '"Kutentha" = to be hot: "chakudya ndi chotentha" = the food is hot.', "« Kutentha » = être chaud : « chakudya ndi chotentha » = le repas est chaud."),
    ('Chozizira', 'Cold (a chi- thing)', 'Froid (chose en chi-)', None, None),
    ('Ndiwo', 'Relish', 'Sauce', '"Ndiwo" = the relish eaten with nsima: greens, beans, fish or meat.', "« Ndiwo » = la sauce mangée avec la nsima : légumes, haricots, poisson ou viande."),
    ('Nsima', 'Nsima', 'Nsima', '"Nsima" = thick white maize porridge: the meal of every day in Malawi.', "« Nsima » = bouillie épaisse de maïs blanc : le repas de tous les jours au Malawi."),
    ('Madzi ozizira', 'Cold water', 'Eau froide', None, None),
    ('Kuzizira', 'To be cold', 'Être froid', None, None),
], [
    (1, m(None, 'Kondwani tastes the food too fast: "Chotentha!" What happened?', 'Kondwani goûte le repas trop vite : « Chotentha ! » Que se passe-t-il ?', 'It is hot',
          ['It is hot', 'It is cold', 'It is old', 'It is finished'], ["C'est chaud", "C'est froid", "C'est vieux", "C'est fini"], talk=talk('ugo', 'Chotentha!', False))),
    (5, cook(None, 'Ndiwo zazizira. Ndibweretsereni nkhuni.', 'wood', 'woman', ['salt', 'water', 'plate'], 'The relish has gone cold ("zazizira"): bring firewood to warm it.', "La sauce est froide (« zazizira ») : apporte du bois pour la chauffer.")),
    (9, m(None, 'A hot day. What do you ask for?', 'Une journée chaude. Que demandes-tu ?', 'Madzi ozizira', ['Madzi ozizira', 'Ndiwo', 'Nkhuni', 'Chitenje chachikulu'])),
    (13, cook(None, 'Ndibweretsereni nsima ndi ndiwo.', 'food', 'woman', ['plate', 'wood', 'pepper'], 'Bring the nsima and relish.', "Apporte la nsima et la sauce.")),
    (17, ty(None, 'Say "cold" (a chi- thing).', "Dis « froid » (une chose en chi-).", 'Chozizira')),
])

A = 'ny-k4c4-'
C4 = topic(A, [
    ('Zodula', 'Expensive', 'Cher', None, None),
    ('Zotchipa', 'Cheap', 'Pas cher', None, None),
    ('Tsitsani mtengo', 'Lower the price', 'Baissez le prix', '"Mtengo" = price (and also tree); "tsitsani" = bring it down.', "« Mtengo » = prix (et aussi arbre) ; « tsitsani » = faites-le descendre."),
    ('Cholemera', 'Heavy (a chi- thing)', 'Lourd (chose en chi-)', None, None),
    ('Chopepuka', 'Light (a chi- thing)', 'Léger (chose en chi-)', None, None),
    ('Mtengo', 'Price', 'Prix', None, None),
], [
    (1, m(None, 'The chitenje is 50 kwacha. Chikondi gasps: "Zodula!" What does she mean?', "Le chitenje coûte 50 kwacha. Chikondi s'exclame : « Zodula ! » Que veut-elle dire ?", 'It is expensive',
          ['It is expensive', 'It is cheap', 'It is heavy', 'It is beautiful'], ["C'est cher", "Ce n'est pas cher", "C'est lourd", "C'est beau"],
          talk=talk('woman', 'Zodula!', False))),
    (5, m(None, 'Chikondi wants a lower price. What does she say?', 'Chikondi veut un prix plus bas. Que dit-elle ?', 'Tsitsani mtengo',
          ['Tsitsani mtengo', 'Zotchipa', 'Ndipatseni chenji', 'Ndi chokongola'], ex='"Tsitsani mtengo" = bring the price down.', exf="« Tsitsani mtengo » = baissez le prix.")),
    (9, m(None, 'Kondwani lifts the sack of rice: "Cholemera!" How is it?', 'Kondwani soulève le sac de riz : « Cholemera ! » Comment est-il ?', 'Heavy',
          ['Heavy', 'Light', 'Cheap', 'Cold'], ['Lourd', 'Léger', 'Pas cher', 'Froid'])),
    (13, cloth(None, 'Zotchipa! Ndipatseni chitenje.', 'akwa', 'elder', ['uwe', 'okpu', 'shoes'], 'A cheap price: he buys the cloth.', "Un bon prix : il achète le pagne.")),
    (17, m(None, 'A feather is ... ?', 'Une plume est ... ?', 'Chopepuka', ['Chopepuka', 'Cholemera', 'Zodula', 'Chotentha'])),
])

C5 = revision('ny-k4c5-', [C1, C2, C3, C4])

C6 = day('ny-k4c6-', [
    (1, cloth(None, 'Ndipatseni chitenje chachikulu.', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], 'The big wrap cloth.', "Le grand pagne.")),
    (4, m(None, 'Chikondi: "Zodula. Tsitsani mtengo!" What is she doing?', 'Chikondi : « Zodula. Tsitsani mtengo ! » Que fait-elle ?', 'Bargaining',
          ['Bargaining', 'Singing', 'Cooking', 'Sleeping'], ['Elle marchande', 'Elle chante', 'Elle cuisine', 'Elle dort'])),
    (7, cloth(None, 'Ndikufuna nsapato zatsopano.', 'shoes', 'ugo', ['akwa', 'ichafu', 'bag'], 'New shoes.', "Des chaussures neuves.")),
    (10, cloth(None, 'Tengani ndalama.', 'money', 'woman', ['akwa', 'uwe', 'shoes'], 'Take the money.', "Prends l'argent.")),
    (13, cook(None, 'Ndibweretsereni madzi ozizira, kwatentha lero.', 'water', 'woman', ['wood', 'plate', 'sit'], 'A hot day ("kwatentha"): bring cold water.', "Une journée chaude (« kwatentha ») : apporte de l'eau froide.")),
    (16, m(None, 'The sack of rice is "cholemera". Who helps Kondwani carry it?', 'Le sac de riz est « cholemera ». Qui aide Kondwani à le porter ?', 'You',
           ['You', 'Nobody', 'The goat', 'The wind'], ['Toi', 'Personne', 'La chèvre', 'Le vent'])),
], [C1, C2, C3, C4])

C7 = boss('ny-k4c7-',
          m(None, 'The describing test. A big, new, beautiful chitenje. Which is right?', "L'épreuve des descriptions. Un grand chitenje neuf et beau. Lequel est juste ?",
            'Chitenje chachikulu, chatsopano, chokongola', ['Chitenje chachikulu, chatsopano, chokongola', "Chitenje chaching'ono, chakale", 'Chitenje chotentha', 'Chitenje chatha'],
            talk=talk('woman', 'Taonani chitenje ichi!', True)),
          m(None, 'Mayi Phiri: "Mukudziwa kufotokoza zinthu!" What does she say?', "Mayi Phiri : « Mukudziwa kufotokoza zinthu ! » Que dit-elle ?", 'You can describe things!',
            ['You can describe things!', 'You are late!', 'Go home!', 'Buy the cloth!'], ['Tu sais décrire les choses !', 'Tu es en retard !', 'Rentre !', 'Achète le pagne !'],
            ex='"Zinthu" = things, "kufotokoza" = to explain, describe.', exf="« Zinthu » = les choses, « kufotokoza » = expliquer, décrire.", talk=talk('woman', 'Mukudziwa kufotokoza zinthu!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('ny-k4c-1', "Chachikulu, chaching'ono: big and small", "Chachikulu, chaching'ono : grand et petit", C1),
      ('ny-k4c-2', 'Chatsopano, chakale: new and old at the chitenje stall', 'Chatsopano, chakale : neuf et vieux au stand de pagnes', C2),
      ('ny-k4c-3', 'Chotentha, chozizira: hot and cold', 'Chotentha, chozizira : chaud et froid', C3),
      ('ny-k4c-4', 'Zodula: dear, cheap, heavy, light', 'Zodula : cher, pas cher, lourd, léger', C4),
      ('ny-k4c-5', 'Revision: the describing chest', 'Révision : le coffre des descriptions', C5),
      ('ny-k4c-6', 'Shopping at the chitenje stall', 'Les courses au stand de pagnes', C6),
      ('ny-k4c-7', 'The describing test', "L'épreuve des descriptions", C7)]

if __name__ == '__main__':
    lk.write(START, END, 4, {1: S1, 2: S2, 3: S3})
