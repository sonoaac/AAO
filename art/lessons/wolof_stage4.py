"""Wolof stage 4, Bitigu Baay Samba (Baay Samba's shop): 3 sections x 7 lessons (12/15, notes/wolof-plan.md).
Mirrors chichewa_stage4.py slot for slot (= IGBO stage 4): buying + colours + prices in 10 F pieces + on / in / under; I want,
I have (bëgg naa / bëgguma, am naa / amuma, jënd / jaay, am na / jeex na, sama / sa); describing at the cloth stall
(rëy / ndaw, bees / màggat, tàng / sedd, seer / yomb, diis / woyof).
Colours come AFTER the noun with bu: kaas bu xonq (a red glass). Awa helps out in Baay Samba's shop.
Run AFTER wolof_stage3.py:  python art/lessons/wolof_stage4.py   (every line needs native review)"""
import importlib.util
from pathlib import Path


HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('lk', HERE / 'wolof_kit.py')
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
spec3 = importlib.util.spec_from_file_location('l3', HERE / 'wolof_stage3.py')
l3 = importlib.util.module_from_spec(spec3); spec3.loader.exec_module(l3)
m, ty, talk, act, WHO = lk.m, lk.ty, lk.talk, lk.act, lk.WHO
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
cook = l3.cook
START, END = '  // >>> stage-4 (art/lessons/wolof_stage4.py)', '  // <<< stage-4'

# ── scene helpers: labels must match SHOP_ACTIONS / CLOTH_ACTIONS (same as chichewa_stage4.py) ───────────────────────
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
    return m(i, f'{WHO[npc]} brought things for the shop and says: "{line}" Pay in 10 F pieces.',
             f'{WHO[npc]} a livré la boutique et dit : « {line} » Paie en pièces de 10 F.',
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
A = 'wo-k4a1-'
A1 = topic(A, [
    ('Saabu', 'Soap', 'Savon', None, None),
    ('Mburu', 'Bread', 'Pain', '"Mburu" = bread: in Dakar, the long baguette eaten every morning.', "« Mburu » = pain : à Dakar, la baguette de chaque matin."),
    ('Nen', 'Egg, eggs', 'Œuf, œufs', '"Nen" = egg; "nen yi" = the eggs.', "« Nen » = œuf ; « nen yi » = les œufs."),
    ('Diw', 'Oil', 'Huile', None, None),
    ('Ceeb', 'Rice', 'Riz', '"Ceeb" = rice: the heart of ceebu jën, the national dish.', "« Ceeb » = riz : le cœur du ceebu jën, le plat national."),
    ('Suukar', 'Sugar', 'Sucre', None, None),
    ('Jaaykat', 'Seller', 'Vendeur', '"Jaaykat" = seller: jaay = sell, -kat = the one who does it.', "« Jaaykat » = vendeur : jaay = vendre, -kat = celui qui le fait."),
], [
    (1, shop(None, 'Su la neexee, may ma saabu.', 'soap', 'woman', ['bread', 'eggs', 'oil'], '"Saabu" = soap.', "« Saabu » = savon.")),
    (4, shop(None, 'May ma mburu.', 'bread', 'ugo', ['soap', 'rice', 'sugar'], '"Mburu" = bread.', "« Mburu » = pain.")),
    (7, shop(None, 'Bëgg naa nen yi.', 'eggs', 'elder', ['bread', 'oil', 'rice'], '"Nen yi" = the eggs.', "« Nen yi » = les œufs.")),
    (10, shop(None, 'May ma diw bi, sama doom.', 'oil', 'elder', ['soap', 'eggs', 'sugar'], '"Diw" = oil.', "« Diw » = huile.")),
    (13, shop(None, 'Am nga ceeb? May ma ko.', 'rice', 'woman', ['bread', 'oil', 'sugar'], '"Am nga ceeb?" = do you have rice? "May ma ko" = give it to me.',
              "« Am nga ceeb ? » = tu as du riz ? « May ma ko » = donne-le-moi.")),
    (16, shop(None, 'May ma suukar tuuti.', 'sugar', 'ugo', ['soap', 'eggs', 'rice'], '"Suukar" = sugar, "tuuti" = a little.', "« Suukar » = sucre, « tuuti » = un peu.")),
    (19, m(None, 'Baay Samba says "Jaaykat bu baax nga!" What are you?', 'Baay Samba dit « Jaaykat bu baax nga ! » Que es-tu ?', 'A good seller',
           ['A good seller', 'A good cook', 'A teacher', 'A drummer'], ['Un bon vendeur', 'Un bon cuisinier', 'Un enseignant', 'Un tambourineur'])),
])

A = 'wo-k4a2-'
A2 = topic(A, [
    ('Xonq', 'Red', 'Rouge', 'The colour comes after the thing with "bu": "kaas bu xonq" = a red glass.', "La couleur vient après la chose avec « bu » : « kaas bu xonq » = un verre rouge."),
    ('Weex', 'White', 'Blanc', None, None),
    ('Ñuul', 'Black', 'Noir', None, None),
    ('Mboq', 'Yellow', 'Jaune', '"Mboq" = maize, and its colour: yellow.', "« Mboq » = maïs, et sa couleur : jaune."),
    ('Wert', 'Green', 'Vert', None, None),
    ('Kaas', 'Glass, cup', 'Verre, tasse', None, None),
], [
    (1, shop(None, 'May ma kaas bu xonq bi.', 'cup_red', 'woman', ['cup_white', 'cup_black', 'cup_yellow'], '"Kaas bu xonq" = the red glass: the colour comes after.',
             "« Kaas bu xonq » = le verre rouge : la couleur vient après.")),
    (4, shop(None, 'Bëgg naa kaas bu weex bi.', 'cup_white', 'elder', ['cup_red', 'cup_black', 'cup_yellow'], '"Weex" = white.', "« Weex » = blanc.")),
    (7, shop(None, 'Kaas bu ñuul bi, su la neexee.', 'cup_black', 'ugo', ['cup_red', 'cup_white', 'cup_yellow'], '"Ñuul" = black.', "« Ñuul » = noir.")),
    (10, shop(None, 'May ma kaas bu mboq bi.', 'cup_yellow', 'woman', ['cup_red', 'cup_white', 'cup_black'], '"Mboq" = yellow.', "« Mboq » = jaune.")),
    (13, m(None, "Senegal's flag has green, yellow and red stripes and a green star. Which word is yellow?",
           "Le drapeau du Sénégal a des bandes verte, jaune et rouge et une étoile verte. Quel mot veut dire jaune ?", 'Mboq',
           ['Mboq', 'Xonq', 'Wert', 'Ñuul'], ex='The green star sits on the yellow stripe in the middle.',
           exf="L'étoile verte est posée sur la bande jaune du milieu.")),
    (16, shop(None, 'Kaas bu xonq bi, du bu weex bi.', 'cup_red', 'elder', ['cup_white', 'cup_black', 'cup_yellow'], '"Du" = not: the red one, not the white one.',
              "« Du » = pas : le rouge, pas le blanc.")),
])

A = 'wo-k4a3-'
A3 = topic(A, [
    ('Dërëm', 'Five francs (counting unit)', 'Cinq francs', '"Dërëm" = 5 francs: market prices are often said in dërëm, so "fukki dërëm" = 10 x 5 = 50 F. Here we pay in plain francs.',
     "« Dërëm » = 5 francs : au marché on dit souvent les prix en dërëm, donc « fukki dërëm » = 10 x 5 = 50 F. Ici on paie en francs."),
    ('Fanweer', 'Thirty', 'Trente', None, None),
    ('Ñeent fukk', 'Forty', 'Quarante', '"Ñeent fukk" = four tens: forty.', "« Ñeent fukk » = quatre dizaines : quarante."),
    ('Juróom fukk', 'Fifty', 'Cinquante', None, None),
    ('Feyal', 'Pay', 'Paie', None, None),
    ('Weccit', 'Change (money back)', 'La monnaie', None, None),
], [
    (2, pay(None, 'Ñaar fukk.', 20, 'elder', '"Ñaar fukk" = twenty: two 10 F pieces.', "« Ñaar fukk » = vingt : deux pièces de 10 F.")),
    (6, pay(None, 'Feyal fanweer.', 30, 'woman', '"Fanweer" = thirty.', "« Fanweer » = trente.")),
    (10, pay(None, 'Lépp, ñeent fukk.', 40, 'ugo', '"Lépp" = everything, all together: forty.', "« Lépp » = tout : quarante.")),
    (14, pay(None, 'Juróom fukk.', 50, 'elder', '"Juróom fukk" = five tens: fifty.', "« Juróom fukk » = cinq dizaines : cinquante.")),
    (17, m(None, 'You paid too much. What do you ask for?', 'Tu as trop payé. Que demandes-tu ?', 'May ma weccit bi',
           ['May ma weccit bi', 'May ma saabu', 'Feyal', 'Ba beneen yoon'], ex='"Weccit" = change (the money back).', exf="« Weccit » = la monnaie.")),
])

A = 'wo-k4a4-'
A4 = topic(A, [
    ('Ci kow', 'On, on top of', 'Sur', None, None),
    ('Ci biir', 'In, inside', 'Dans', None, None),
    ('Ci suuf', 'Under, below', 'Sous', '"Suuf" = the ground: "ci suuf" = down, under.', "« Suuf » = le sol : « ci suuf » = en bas, sous."),
    ('Tegal', 'Put', 'Pose', '"Tegal ... ci kow taabal bi" = put on the table, "ci biir pañe bi" = in the basket, "ci suufu bank bi" = under the bench.',
     "« Tegal ... ci kow taabal bi » = pose sur la table, « ci biir pañe bi » = dans le panier, « ci suufu bank bi » = sous le banc."),
    ('Pañe', 'Basket', 'Panier', None, None),
    ('Bank', 'Bench', 'Banc', None, None),
], [
    (2, put(None, 'Tegal saabu bi ci kow taabal bi.', 'soap', 'shelf', 'woman', [('soap', 'basket'), ('bread', 'shelf'), ('soap', 'bench')],
            '"Ci kow taabal bi" = on the table.', "« Ci kow taabal bi » = sur la table.")),
    (6, put(None, 'Tegal mburu bi ci biir pañe bi.', 'bread', 'basket', 'woman', [('bread', 'shelf'), ('eggs', 'basket'), ('bread', 'bench')],
            '"Ci biir pañe bi" = in the basket.', "« Ci biir pañe bi » = dans le panier.")),
    (10, put(None, 'Tegal diw bi ci suufu bank bi.', 'oil', 'bench', 'elder', [('oil', 'shelf'), ('oil', 'basket'), ('rice', 'bench')],
             '"Ci suufu bank bi" = under the bench.', "« Ci suufu bank bi » = sous le banc.")),
    (14, put(None, 'Tegal nen yi ci kow taabal bi, ndànk!', 'eggs', 'shelf', 'ugo', [('eggs', 'basket'), ('sugar', 'shelf'), ('eggs', 'bench')],
             'Eggs on the table: slowly!', "Les œufs sur la table : doucement !")),
    (18, put(None, 'Tegal suukar bi ci biir pañe bi.', 'sugar', 'basket', 'woman', [('sugar', 'shelf'), ('soap', 'basket'), ('sugar', 'bench')],
             'Sugar in the basket.', "Le sucre dans le panier.")),
])

A5 = revision('wo-k4a5-', [A1, A2, A3, A4])

A6 = day('wo-k4a6-', [
    (1, m(None, 'Awa opens Baay Samba\'s shop: "Salaam aleekum! Kaay dimbali ma." What does she want?', "Awa ouvre la boutique de Baay Samba : « Salaam aleekum ! Kaay dimbali ma. » Que veut-elle ?", 'Help',
          ['Help', 'Money', 'Water', 'A song'], ["De l'aide", "De l'argent", "De l'eau", 'Une chanson'], talk=talk('woman', 'Salaam aleekum! Kaay dimbali ma.', True))),
    (4, shop(None, 'May ma mburu ak nen... mburu bi jëkk.', 'bread', 'ugo', ['eggs', 'soap', 'oil'], 'Bread first ("jëkk" = come first).', "Le pain d'abord (« jëkk » = passer en premier).")),
    (7, shop(None, 'Kaas bu mboq bi.', 'cup_yellow', 'elder', ['cup_red', 'cup_white', 'cup_black'], 'The yellow glass.', "Le verre jaune.")),
    (10, put(None, 'Tegal ceeb bi ci biir pañe bi.', 'rice', 'basket', 'woman', [('rice', 'shelf'), ('soap', 'basket'), ('rice', 'bench')], 'Rice in the basket.', "Le riz dans le panier.")),
    (13, pay(None, 'Fanweer.', 30, 'elder', 'Thirty francs for the delivery.', "Trente francs pour la livraison.")),
    (16, shop(None, 'May ma diw bi.', 'oil', 'woman', ['soap', 'eggs', 'sugar'], 'Oil for the sauce.', "De l'huile pour la sauce.")),
    (19, cook(None, 'Indil ndab yi, nanu lekk!', 'food', 'woman', ['plate', 'wood', 'pepper'], '"Nanu lekk" = let us eat: lunch at the shop.', "« Nanu lekk » = mangeons : le déjeuner à la boutique.")),
], [A1, A2, A3, A4])

A7 = boss('wo-k4a7-',
          m(None, 'The shop test. A woman wants the white glass and some soap. What does she say?', "L'épreuve de la boutique. Une femme veut le verre blanc et du savon. Que dit-elle ?",
            'May ma kaas bu weex bi ak saabu', ['May ma kaas bu weex bi ak saabu', 'May ma kaas bu ñuul bi ak mburu', 'May ma ceeb ak diw', 'May ma nen yi'],
            ex='"Ak" between two things = and: kaas bu weex bi AK saabu.', exf="« Ak » entre deux choses = et : kaas bu weex bi AK saabu.", talk=talk('woman', 'Su la neexee...', False)),
          m(None, 'Baay Samba: "Jaaykat nga!" What are you now?', 'Baay Samba : « Jaaykat nga ! » Que es-tu maintenant ?', 'A seller',
            ['A seller', 'A teacher', 'A cook', 'A guest'], ['Un vendeur', 'Un enseignant', 'Un cuisinier', 'Un invité'],
            ex='"Jaaykat" = a seller: your title for this stage!', exf="« Jaaykat » = un vendeur : ton titre !", talk=talk('elder', 'Def nga ko bu baax! Jaaykat nga!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('wo-k4a-1', "Baay Samba's shop: what is for sale", 'La boutique de Baay Samba : ce qui est à vendre', A1),
      ('wo-k4a-2', 'Xonq, weex, ñuul: colours', 'Xonq, weex, ñuul : les couleurs', A2),
      ('wo-k4a-3', 'Feyal: paying in francs', 'Feyal : payer en francs', A3),
      ('wo-k4a-4', 'Ci kow, ci biir, ci suuf: on, in, under', 'Ci kow, ci biir, ci suuf : sur, dans, sous', A4),
      ('wo-k4a-5', 'Revision: the shop chest', 'Révision : le coffre de la boutique', A5),
      ('wo-k4a-6', 'A day at the shop', 'Une journée à la boutique', A6),
      ('wo-k4a-7', 'The shop test', "L'épreuve de la boutique", A7)]

# ══ Section 2: I want, I have (Igbo: achọrọ / enwere, buy / sell, nke m / nke gị) ══
A = 'wo-k4b1-'
B1 = topic(A, [
    ('Bëgg naa', 'I want', 'Je veux', None, None),
    ('Bëgguma', "I don't want", 'Je ne veux pas', '"Bëgg naa" = I want; "bëgguma" = I do not want (-uma again, as in xamuma).', "« Bëgg naa » = je veux ; « bëgguma » = je ne veux pas (encore -uma, comme dans xamuma)."),
    ('Lan nga bëgg?', 'What do you want?', 'Que veux-tu ?', None, None),
    ('Yeneen', 'Others, some more', "D'autres", None, None),
    ('Tuuti', 'A little', 'Un peu', None, None),
    ('Bari', 'A lot, many', 'Beaucoup', None, None),
], [
    (1, m(None, 'Awa asks a child "Lan nga bëgg?" What does she ask?', 'Awa demande à un enfant « Lan nga bëgg ? » Que demande-t-elle ?', 'What do you want?',
          ['What do you want?', 'Where do you live?', 'How old are you?', 'Who are you?'], ['Que veux-tu ?', 'Où habites-tu ?', 'Quel âge as-tu ?', 'Qui es-tu ?'],
          talk=talk('woman', 'Lan nga bëgg?', False, 'Bëgg naa mburu!'))),
    (5, shop(None, 'Bëgg naa suukar tuuti.', 'sugar', 'ugo', ['soap', 'eggs', 'rice'], '"Tuuti" = a little.', "« Tuuti » = un peu.")),
    (9, m(None, 'You are offered a very hot pepper sauce, but you do not want it. What do you say?', "On te propose une sauce très pimentée, mais tu n'en veux pas. Que dis-tu ?", 'Déedéet, bëgguma, jërëjëf',
          ['Déedéet, bëgguma, jërëjëf', 'Waaw, bëgg naa', 'May ma yeneen', 'Baal ma'], ex='"Bëgguma" = I don\'t want; add "jërëjëf" to be kind.', exf="« Bëgguma » = je ne veux pas ; ajoute « jërëjëf » pour être gentil.")),
    (13, shop(None, 'Bëgg naa nen yu bari!', 'eggs', 'elder', ['bread', 'oil', 'rice'], '"Yu bari" = many (for nen yi).', "« Yu bari » = beaucoup (pour nen yi).")),
    (17, ty(None, 'Say you want rice.', 'Dis que tu veux du riz.', 'Bëgg naa ceeb')),
])

A = 'wo-k4b2-'
B2 = topic(A, [
    ('Am naa xaalis', 'I have money', "J'ai de l'argent", None, None),
    ('Amuma xaalis', "I don't have money", "Je n'ai pas d'argent", None, None),
    ('Jënd', 'To buy', 'Acheter', None, None),
    ('Jaay', 'To sell', 'Vendre', '"Jënd" = buy, "jaay" = sell.', "« Jënd » = acheter, « jaay » = vendre."),
    ('Maa ngi jënd', 'I am buying', "J'achète", None, None),
    ('Dafay jaay', 'She, he sells', 'Elle, il vend', None, None),
], [
    (1, m(None, 'Moodu wants bread but says "Amuma xaalis." What is his problem?', 'Moodu veut du pain mais dit « Amuma xaalis. » Quel est son problème ?', 'He has no money',
          ['He has no money', 'He is not hungry', 'He is lost', 'He is tired'], ["Il n'a pas d'argent", "Il n'a pas faim", 'Il est perdu', 'Il est fatigué'],
          talk=talk('ugo', 'Amuma xaalis...', False))),
    (5, m(None, 'Which word means "to sell"?', 'Quel mot veut dire « vendre » ?', 'Jaay', ['Jaay', 'Jënd', 'Fey', 'Teg'])),
    (9, m(None, '"Baay Samba dafay jaay mburu." What does he do?', '« Baay Samba dafay jaay mburu. » Que fait-il ?', 'He sells bread',
          ['He sells bread', 'He buys bread', 'He eats bread', 'He bakes bread'], ['Il vend du pain', 'Il achète du pain', 'Il mange du pain', 'Il fait du pain'])),
    (13, pay(None, 'Am nga xaalis? Feyal ñaar fukk.', 20, 'woman', '"Am nga xaalis?" = do you have money?', "« Am nga xaalis ? » = tu as de l'argent ?")),
    (17, ty(None, 'Say you have money.', "Dis que tu as de l'argent.", 'Am naa xaalis')),
])

A = 'wo-k4b3-'
B3 = topic(A, [
    ('Am na', 'There is some', 'Il y en a', None, None),
    ('Amul', 'There is none', "Il n'y en a pas", '"Amul" = there is none; you met it in "Amul solo" = it does not matter.', "« Amul » = il n'y en a pas ; tu l'as vu dans « Amul solo » = ce n'est rien."),
    ('Jeex na', 'It is finished', "C'est fini", None, None),
    ('Ëllëg', 'Tomorrow', 'Demain', None, None),
    ('Dellusil', 'Come back', 'Reviens', '"Dellusi" = come back here: dellu = go back, -si = come and.', "« Dellusi » = revenir ici : dellu = retourner, -si = venir."),
    ('Dellusil ëllëg', 'Come back tomorrow', 'Reviens demain', None, None),
], [
    (1, m(None, 'Maam asks "Am na nen?" There are eggs. What do you answer?', 'Maam demande « Am na nen ? » Il y a des œufs. Que réponds-tu ?', 'Waaw, am na',
          ['Waaw, am na', 'Déedéet, amul', 'Jeex na', 'Bëgguma'], talk=talk('elder', 'Am na nen?', False))),
    (5, m(None, 'All the bread is sold. What does Awa say?', 'Tout le pain est vendu. Que dit Awa ?', 'Mburu bi jeex na',
          ['Mburu bi jeex na', 'Mburu am na', 'Bëgg naa mburu', 'Maa ngi jënd mburu'], ex='"Jeex na" = it is finished, sold out.', exf="« Jeex na » = c'est fini, épuisé.")),
    (9, m(None, '"Ceeb amul. Dellusil ëllëg." What should the customer do?', '« Ceeb amul. Dellusil ëllëg. » Que doit faire le client ?', 'Come back tomorrow',
          ['Come back tomorrow', 'Pay now', 'Take the rice', 'Sit down'], ['Revenir demain', 'Payer maintenant', 'Prendre le riz', "S'asseoir"])),
    (13, shop(None, 'Am na saabu? May ma benn.', 'soap', 'woman', ['bread', 'eggs', 'oil'], 'There is soap: give her one ("benn" = one).', "Il y a du savon : donne-lui en un (« benn » = un).")),
    (17, ty(None, 'Say "it is finished".', "Dis « c'est fini ».", 'Jeex na')),
])

A = 'wo-k4b4-'
B4 = topic(A, [
    ('Sama', 'My, mine', 'Mon, ma, à moi', '"Sama saku la" = it is my bag: sama comes before the thing.', "« Sama saku la » = c'est mon sac : sama vient avant la chose."),
    ('Sa', 'Your', 'Ton, ta', None, None),
    ('Kan moo ko moom?', 'Whose is it?', "C'est à qui ?", '"Kan moo ko moom?" = who owns it?', "« Kan moo ko moom ? » = qui le possède ?"),
    ('Moom', 'Own; him, her', 'Posséder ; lui, elle', None, None),
    ('Loolu', 'That', 'Cela', None, None),
    ('Sama saku', 'My bag', 'Mon sac', None, None),
], [
    (1, m(None, 'A bag is left in the shop. Awa asks "Kan moo ko moom?" What does she ask?', 'Un sac est oublié à la boutique. Awa demande « Kan moo ko moom ? » Que demande-t-elle ?', 'Whose is this?',
          ['Whose is this?', 'What is this?', 'How much is this?', 'Where is this?'], ['À qui est-ce ?', "Qu'est-ce que c'est ?", 'Combien ça coûte ?', 'Où est-ce ?'],
          talk=talk('woman', 'Saku bii, kan moo ko moom?', False, 'Sama saku la!'))),
    (5, m(None, 'The bag is yours. What do you say?', 'Le sac est à toi. Que dis-tu ?', 'Sama saku la', ['Sama saku la', 'Sa saku la', 'Jeex na', 'Bëgguma'])),
    (9, shop(None, 'Kaas bii, sama kaas la. May ma ko.', 'cup_red', 'ugo', ['cup_white', 'cup_black', 'cup_yellow'], '"Kaas bii" = this glass (the red one he points at); "sama kaas" = my glass.', "« Kaas bii » = ce verre (le rouge) ; « sama kaas » = mon verre.")),
    (13, m(None, '"Mburu bii, sa mburu la." Whose bread?', '« Mburu bii, sa mburu la. » À qui est le pain ?', 'Yours', ['Yours', 'Mine', "Nobody's", "Maam's"], ['À toi', 'À moi', 'À personne', 'À Maam'])),
    (17, ty(None, 'Say "it is my bag".', "Dis « c'est mon sac ».", 'Sama saku la')),
])

B5 = revision('wo-k4b5-', [B1, B2, B3, B4])

B6 = day('wo-k4b6-', [
    (1, m(None, 'A child comes in: "Bëgg naa mburu, waaye amuma xaalis." What does it mean?', 'Un enfant entre : « Bëgg naa mburu, waaye amuma xaalis. » Que veut-il dire ?',
          'I want bread, but I have no money', ['I want bread, but I have no money', 'I have bread and money', 'I sell bread', 'I do not want bread'],
          ["Je veux du pain, mais je n'ai pas d'argent", "J'ai du pain et de l'argent", 'Je vends du pain', 'Je ne veux pas de pain'],
          ex='"Waaye" = but.', exf="« Waaye » = mais.")),
    (4, shop(None, 'Jëlal mburu bii, maye la.', 'bread', 'woman', ['soap', 'eggs', 'oil'], 'Awa gives it as a gift ("maye la" = it is a gift): hand him the bread.', "Awa l'offre (« maye la » = c'est un cadeau) : donne-lui le pain.")),
    (7, m(None, 'Maam asks for sugar. It is sold out. What do you say?', "Maam demande du sucre. Il n'y en a plus. Que dis-tu ?", 'Suukar bi jeex na, Maam',
          ['Suukar bi jeex na, Maam', 'Suukar am na, Maam', 'Bëgg naa suukar, Maam', 'Sama suukar la, Maam'])),
    (10, pay(None, 'Am nga xaalis? Ñeent fukk.', 40, 'elder', 'Forty francs.', "Quarante francs.")),
    (13, put(None, 'Tegal saabu bi ci suufu bank bi.', 'soap', 'bench', 'woman', [('soap', 'shelf'), ('soap', 'basket'), ('bread', 'bench')], 'Soap under the bench.', "Le savon sous le banc.")),
    (16, m(None, 'Closing time. Awa: "Tey jaay naa lu bari!" How was the day?', 'La fermeture. Awa : « Tey jaay naa lu bari ! » Comment était la journée ?', 'She sold a lot',
           ['She sold a lot', 'She bought a lot', 'She slept a lot', 'She sold nothing'], ['Elle a beaucoup vendu', 'Elle a beaucoup acheté', 'Elle a beaucoup dormi', "Elle n'a rien vendu"])),
], [B1, B2, B3, B4])

B7 = boss('wo-k4b7-',
          m(None, 'The trader test. A customer: "Am na ceeb?" There is none. Best answer?', "L'épreuve du commerçant. Un client : « Am na ceeb ? » Il n'y en a pas. Meilleure réponse ?",
            'Déedéet, amul. Dellusil ëllëg', ['Déedéet, amul. Dellusil ëllëg', 'Waaw, am na', 'Bëgg naa ceeb', 'Sama ceeb la'], talk=talk('elder', 'Am na ceeb?', False)),
          m(None, 'Baay Samba: "Xam nga jaay!" What does he say?', "Baay Samba : « Xam nga jaay ! » Que dit-il ?", 'You know how to sell!',
            ['You know how to sell!', 'You are late!', 'Go home!', 'Buy bread!'], ['Tu sais vendre !', 'Tu es en retard !', 'Rentre !', 'Achète du pain !'],
            ex='"Xam nga" = you know, "jaay" = sell.', exf="« Xam nga » = tu sais, « jaay » = vendre.", talk=talk('elder', 'Xam nga jaay!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('wo-k4b-1', "Bëgg naa, bëgguma: I want, I don't want", 'Bëgg naa, bëgguma : je veux, je ne veux pas', B1),
      ('wo-k4b-2', 'Am naa xaalis: having, buying, selling', "Am naa xaalis : avoir, acheter, vendre", B2),
      ('wo-k4b-3', 'Am na, jeex na: there is, sold out', "Am na, jeex na : il y en a, épuisé", B3),
      ('wo-k4b-4', 'Sama, sa: mine and yours', 'Sama, sa : à moi et à toi', B4),
      ('wo-k4b-5', 'Revision: the wants chest', 'Révision : le coffre des envies', B5),
      ('wo-k4b-6', 'A busy afternoon at the shop', 'Un après-midi chargé à la boutique', B6),
      ('wo-k4b-7', 'The trader test', "L'épreuve du commerçant", B7)]

# ══ Section 3: describing things (Igbo: nnukwu / obere, ọhụrụ / ochie at the cloth stall, ọkụ / oyi, dear / cheap, heavy / light) ══
A = 'wo-k4c1-'
C1 = topic(A, [
    ('Rëy', 'Big', 'Grand', '"Rëy" = big: "malaan bu rëy" = a big wrap cloth.', "« Rëy » = grand : « malaan bu rëy » = un grand pagne."),
    ('Ndaw', 'Small', 'Petit', None, None),
    ('Malaan', 'Wrap cloth', 'Pagne', '"Malaan" = the printed wrap women tie as a skirt, or to carry a baby on the back.', "« Malaan » = le pagne imprimé noué en jupe, ou pour porter un bébé au dos."),
    ('Yére', 'Clothes', 'Vêtements', None, None),
    ('Simis', 'Shirt', 'Chemise', None, None),
    ('Mbaxana', 'Hat, cap', 'Chapeau, bonnet', None, None),
], [
    (1, cloth(None, 'May ma malaan bu rëy bi.', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], '"Malaan bu rëy" = the big wrap cloth.', "« Malaan bu rëy » = le grand pagne.")),
    (5, cloth(None, 'Bëgg naa mbaxana bu ndaw bi.', 'okpu', 'ugo', ['akwa', 'uwe', 'shoes'], '"Mbaxana bu ndaw" = the small cap.', "« Mbaxana bu ndaw » = le petit bonnet.")),
    (9, m(None, 'Which cloth do women wrap and carry babies in?', 'Quel tissu les femmes nouent-elles pour porter les bébés ?', 'Malaan',
          ['Malaan', 'Saabu', 'Mburu', 'Kaas'])),
    (13, cloth(None, 'May ma simis bi.', 'uwe', 'elder', ['akwa', 'okpu', 'bag'], '"Simis" = shirt.', "« Simis » = chemise.")),
    (17, m(None, "Awa's malaan is very big. Which word fits?", 'Le malaan d\'Awa est très grand. Quel mot convient ?', 'Rëy',
           ['Rëy', 'Ndaw', 'Jeex na', 'Amul'])),
])

A = 'wo-k4c2-'
C2 = topic(A, [
    ('Bees', 'New', 'Neuf', None, None),
    ('Màggat', 'Old', 'Vieux', None, None),
    ('Dàll', 'Shoes, sandals', 'Chaussures, sandales', None, None),
    ('Musóor', 'Head-tie', 'Foulard', None, None),
    ('Rafet', 'Beautiful', 'Beau', None, None),
    ('Xoolal', 'Look', 'Regarde', None, None),
], [
    (1, cloth(None, 'Bëgg naa dàll yu bees.', 'shoes', 'woman', ['akwa', 'ichafu', 'bag'], '"Dàll yu bees" = new shoes.', "« Dàll yu bees » = des chaussures neuves.")),
    (5, cloth(None, 'May ma musóor bu rafet bi.', 'ichafu', 'elder', ['okpu', 'uwe', 'shoes'], '"Musóor" = head-tie; "bu rafet" = beautiful.', "« Musóor » = foulard ; « bu rafet » = beau.")),
    (9, m(None, '"Sama dàll yi màggat nañu." What are her shoes like?', '« Sama dàll yi màggat nañu. » Comment sont ses chaussures ?', 'Old', ['Old', 'New', 'Big', 'Red'],
          ['Vieilles', 'Neuves', 'Grandes', 'Rouges'])),
    (13, m(None, 'Awa holds up a malaan: "Xoolal! Rafet na!" What does she say?', "Awa montre un malaan : « Xoolal ! Rafet na ! » Que dit-elle ?", 'Look! It is beautiful!',
           ['Look! It is beautiful!', 'Look! It is old!', 'Buy it now!', 'It is finished!'], ["Regarde ! C'est beau !", "Regarde ! C'est vieux !", 'Achète-le !', "C'est fini !"],
           talk=talk('woman', 'Xoolal! Rafet na!', True))),
    (17, cloth(None, 'Jëlal xaalis bi.', 'money', 'woman', ['akwa', 'uwe', 'shoes'], "Sold: take the money.", "Vendu : prends l'argent.")),
])

A = 'wo-k4c3-'
C3 = topic(A, [
    ('Tàng', 'Hot', 'Chaud', '"Tàng na" = it is hot: "ñam wi tàng na" = the food is hot.', "« Tàng na » = c'est chaud : « ñam wi tàng na » = le repas est chaud."),
    ('Sedd', 'Cold', 'Froid', None, None),
    ('Soos', 'Sauce', 'Sauce', None, None),
    ('Ceebu jën', 'Rice with fish', 'Riz au poisson', '"Ceebu jën" = rice of fish: the national dish of Senegal, red rice cooked in a fish and tomato sauce.', "« Ceebu jën » = le riz au poisson : le plat national du Sénégal, du riz rouge cuit dans une sauce de poisson et de tomate."),
    ('Ndox mu sedd', 'Cold water', 'Eau froide', None, None),
    ('Tàngaay', 'Heat, the hot season', 'La chaleur', None, None),
], [
    (1, m(None, 'Moodu tastes the food too fast: "Tàng na!" What happened?', 'Moodu goûte le repas trop vite : « Tàng na ! » Que se passe-t-il ?', 'It is hot',
          ['It is hot', 'It is cold', 'It is old', 'It is finished'], ["C'est chaud", "C'est froid", "C'est vieux", "C'est fini"], talk=talk('ugo', 'Tàng na!', False))),
    (5, cook(None, 'Soos bi sedd na. Indil ma matt.', 'wood', 'woman', ['salt', 'water', 'plate'], 'The sauce has gone cold ("sedd na"): bring firewood to warm it.', "La sauce est froide (« sedd na ») : apporte du bois pour la chauffer.")),
    (9, m(None, 'A hot day. What do you ask for?', 'Une journée chaude. Que demandes-tu ?', 'Ndox mu sedd', ['Ndox mu sedd', 'Soos', 'Matt', 'Malaan bu rëy'])),
    (13, cook(None, 'Indil ceebu jën bi.', 'food', 'woman', ['plate', 'wood', 'pepper'], 'Bring the ceebu jën.', "Apporte le ceebu jën.")),
    (17, ty(None, 'Say "cold".', "Dis « froid ».", 'Sedd')),
])

A = 'wo-k4c4-'
C4 = topic(A, [
    ('Seer', 'Expensive', 'Cher', None, None),
    ('Yomb', 'Cheap', 'Pas cher', None, None),
    ('Yombal ma', 'Lower the price for me', 'Fais-moi un prix', '"Yombal ma" = make it cheap for me: what you say when you bargain.', "« Yombal ma » = rends-le moins cher pour moi : ce qu'on dit en marchandant."),
    ('Diis', 'Heavy', 'Lourd', None, None),
    ('Woyof', 'Light', 'Léger', None, None),
    ('Njëg', 'Price', 'Prix', None, None),
], [
    (1, m(None, 'The malaan is 5,000 francs. Awa gasps: "Seer na!" What does she mean?', "Le malaan coûte 5 000 francs. Awa s'exclame : « Seer na ! » Que veut-elle dire ?", 'It is expensive',
          ['It is expensive', 'It is cheap', 'It is heavy', 'It is beautiful'], ["C'est cher", "Ce n'est pas cher", "C'est lourd", "C'est beau"],
          talk=talk('woman', 'Seer na!', False))),
    (5, m(None, 'Awa wants a lower price. What does she say?', 'Awa veut un prix plus bas. Que dit-elle ?', 'Yombal ma',
          ['Yombal ma', 'Yomb na', 'May ma weccit bi', 'Rafet na'], ex='"Yombal ma" = make it cheaper for me.', exf="« Yombal ma » = fais-moi un prix.")),
    (9, m(None, 'Moodu lifts the sack of rice: "Diis na!" How is it?', 'Moodu soulève le sac de riz : « Diis na ! » Comment est-il ?', 'Heavy',
          ['Heavy', 'Light', 'Cheap', 'Cold'], ['Lourd', 'Léger', 'Pas cher', 'Froid'])),
    (13, cloth(None, 'Yomb na! May ma malaan bi.', 'akwa', 'elder', ['uwe', 'okpu', 'shoes'], 'A cheap price: he buys the cloth.', "Un bon prix : il achète le pagne.")),
    (17, m(None, 'A feather is ... ?', 'Une plume est ... ?', 'Woyof', ['Woyof', 'Diis', 'Seer', 'Tàng'])),
])

C5 = revision('wo-k4c5-', [C1, C2, C3, C4])

C6 = day('wo-k4c6-', [
    (1, cloth(None, 'May ma malaan bu rëy bi.', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], 'The big wrap cloth.', "Le grand pagne.")),
    (4, m(None, 'Awa: "Seer na. Yombal ma!" What is she doing?', 'Awa : « Seer na. Yombal ma ! » Que fait-elle ?', 'Bargaining',
          ['Bargaining', 'Singing', 'Cooking', 'Sleeping'], ['Elle marchande', 'Elle chante', 'Elle cuisine', 'Elle dort'])),
    (7, cloth(None, 'Bëgg naa dàll yu bees.', 'shoes', 'ugo', ['akwa', 'ichafu', 'bag'], 'New shoes.', "Des chaussures neuves.")),
    (10, cloth(None, 'Jëlal xaalis bi.', 'money', 'woman', ['akwa', 'uwe', 'shoes'], 'Take the money.', "Prends l'argent.")),
    (13, cook(None, 'Indil ndox mu sedd, tey tàng na.', 'water', 'woman', ['wood', 'plate', 'sit'], 'A hot day ("tey tàng na"): bring cold water.', "Une journée chaude (« tey tàng na ») : apporte de l'eau froide.")),
    (16, m(None, 'The sack of rice "diis na". Who helps Moodu carry it?', 'Le sac de riz « diis na ». Qui aide Moodu à le porter ?', 'You',
           ['You', 'Nobody', 'The goat', 'The wind'], ['Toi', 'Personne', 'La chèvre', 'Le vent'])),
], [C1, C2, C3, C4])

C7 = boss('wo-k4c7-',
          m(None, 'The describing test. A big, new, beautiful malaan. Which is right?', "L'épreuve des descriptions. Un grand malaan neuf et beau. Lequel est juste ?",
            'Malaan bu rëy, bu bees, bu rafet', ['Malaan bu rëy, bu bees, bu rafet', 'Malaan bu ndaw, bu màggat', 'Malaan bu tàng', 'Malaan bu jeex'],
            talk=talk('woman', 'Xoolal malaan bii!', True)),
          m(None, 'Baay Samba: "Xam nga wax lépp!" What does he say?', "Baay Samba : « Xam nga wax lépp ! » Que dit-il ?", 'You can describe everything!',
            ['You can describe everything!', 'You are late!', 'Go home!', 'Buy the cloth!'], ['Tu sais tout décrire !', 'Tu es en retard !', 'Rentre !', 'Achète le pagne !'],
            ex='"Xam nga wax" = you know how to say, "lépp" = everything.', exf="« Xam nga wax » = tu sais dire, « lépp » = tout.", talk=talk('elder', 'Xam nga wax lépp!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('wo-k4c-1', 'Rëy, ndaw: big and small', 'Rëy, ndaw : grand et petit', C1),
      ('wo-k4c-2', 'Bees, màggat: new and old at the cloth stall', 'Bees, màggat : neuf et vieux au stand de tissus', C2),
      ('wo-k4c-3', 'Tàng, sedd: hot and cold', 'Tàng, sedd : chaud et froid', C3),
      ('wo-k4c-4', 'Seer, yomb: dear, cheap, heavy, light', 'Seer, yomb : cher, pas cher, lourd, léger', C4),
      ('wo-k4c-5', 'Revision: the describing chest', 'Révision : le coffre des descriptions', C5),
      ('wo-k4c-6', 'Shopping at the cloth stall', 'Les courses au stand de tissus', C6),
      ('wo-k4c-7', 'The describing test', "L'épreuve des descriptions", C7)]

if __name__ == '__main__':
    lk.write(START, END, 4, {1: S1, 2: S2, 3: S3})
