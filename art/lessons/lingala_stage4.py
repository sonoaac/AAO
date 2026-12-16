"""Lingala stage 4, Magazini ya Mama Nsimba (Mama Nsimba's shop): 3 sections x 7 lessons (12/14, notes/lingala-plan.md).
Mirrors IGBO stage 4: buying + colours + prices in FC 10 notes + on / in / under; I want, I have (nalingi / nazali na,
kosomba / koteka, ezali / esili, ya ngai / ya yo); describing (monene / moke, ya sika / ya kala at the liputa stall,
moto / malili, ntalo makasi / ntalo moke, kilo / pepele). Colours follow the noun with "ya": kopo ya motane (a red cup).
Run AFTER lingala_stage3.py:  python art/lessons/lingala_stage4.py   (every line needs native review)"""
import importlib.util
from pathlib import Path


HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('lk', HERE / 'lingala_kit.py')
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
spec3 = importlib.util.spec_from_file_location('l3', HERE / 'lingala_stage3.py')
l3 = importlib.util.module_from_spec(spec3); spec3.loader.exec_module(l3)
m, ty, talk, act, WHO = lk.m, lk.ty, lk.talk, lk.act, lk.WHO
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
cook = l3.cook
START, END = '  // >>> stage-4 (art/lessons/lingala_stage4.py)', '  // <<< stage-4'

# ── scene helpers: labels must match SHOP_ACTIONS / CLOTH_ACTIONS (same as twi_stage4.py) ───────────────────────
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
    return m(i, f'{WHO[npc]} brought things for the shop and says: "{line}" Pay with FC 10 notes.',
             f'{WHO[npc]} a livré la boutique et dit : « {line} » Paie avec des billets de 10 FC.',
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
A = 'ln-k4a1-'
A1 = topic(A, [
    ('Sabuni', 'Soap', 'Savon', None, None),
    ('Mampa', 'Bread', 'Pain', None, None),
    ('Maki', 'Eggs', 'Œufs', None, None),
    ('Mafuta', 'Oil', 'Huile', '"Mafuta" = oil; "mafuta ya mbila" = red palm oil.', "« Mafuta » = huile ; « mafuta ya mbila » = huile de palme rouge."),
    ('Loso', 'Rice', 'Riz', None, None),
    ('Sukali', 'Sugar', 'Sucre', None, None),
    ('Moteki', 'Seller', 'Vendeur', '"Moteki" = seller: from koteka = to sell.', "« Moteki » = vendeur : de koteka = vendre."),
], [
    (1, shop(None, 'Palado, pesa ngai sabuni.', 'soap', 'woman', ['bread', 'eggs', 'oil'], '"Sabuni" = soap.', "« Sabuni » = savon.")),
    (4, shop(None, 'Pesa ngai mampa.', 'bread', 'ugo', ['soap', 'rice', 'sugar'], '"Mampa" = bread.', "« Mampa » = pain.")),
    (7, shop(None, 'Nalingi maki.', 'eggs', 'elder', ['bread', 'oil', 'rice'], '"Maki" = eggs.', "« Maki » = œufs.")),
    (10, shop(None, 'Pesa ngai mafuta, mwana na ngai.', 'oil', 'elder', ['soap', 'eggs', 'sugar'], '"Mafuta" = oil.', "« Mafuta » = huile.")),
    (13, shop(None, 'Loso ezali? Pesa ngai ndambo.', 'rice', 'woman', ['bread', 'oil', 'sugar'], '"Loso ezali?" = is there rice? "Pesa ngai ndambo" = give me some.',
              "« Loso ezali ? » = il y a du riz ? « Pesa ngai ndambo » = donne-m'en.")),
    (16, shop(None, 'Pesa ngai sukali moke.', 'sugar', 'ugo', ['soap', 'eggs', 'rice'], '"Sukali" = sugar, "moke" = a little.', "« Sukali » = sucre, « moke » = un peu.")),
    (19, m(None, 'Mama Nsimba says "Ozali moteki malamu!" What are you?', 'Mama Nsimba dit « Ozali moteki malamu ! » Que es-tu ?', 'A good seller',
           ['A good seller', 'A good cook', 'A teacher', 'A drummer'], ['Un bon vendeur', 'Un bon cuisinier', 'Un enseignant', 'Un tambourineur'])),
])

A = 'ln-k4a2-'
A2 = topic(A, [
    ('Motane', 'Red', 'Rouge', '"Ya motane" = red: "kopo ya motane" = a red cup.', "« Ya motane » = rouge : « kopo ya motane » = une tasse rouge."),
    ('Pembe', 'White', 'Blanc', None, None),
    ('Moindo', 'Black', 'Noir', None, None),
    ('Mosaka', 'Yellow (palm-nut colour)', 'Jaune (couleur de noix de palme)', '"Ya mosaka" = the colour of palm-nut sauce: yellow-orange. Many people in Kinshasa also say "jaune".',
     "« Ya mosaka » = la couleur de la sauce de noix de palme : jaune-orange. À Kinshasa on dit aussi « jaune »."),
    ('Ya pondu', 'Green', 'Vert', '"Ya pondu" = the colour of cassava leaves: green.', "« Ya pondu » = la couleur des feuilles de manioc : vert."),
    ('Kopo', 'Cup', 'Tasse', None, None),
], [
    (1, shop(None, 'Pesa ngai kopo ya motane.', 'cup_red', 'woman', ['cup_white', 'cup_black', 'cup_yellow'], '"Kopo ya motane" = the red cup: the colour comes after, with "ya".',
             "« Kopo ya motane » = la tasse rouge : la couleur vient après, avec « ya ».")),
    (4, shop(None, 'Nalingi kopo ya pembe.', 'cup_white', 'elder', ['cup_red', 'cup_black', 'cup_yellow'], '"Pembe" = white.', "« Pembe » = blanc.")),
    (7, shop(None, 'Kopo ya moindo, palado.', 'cup_black', 'ugo', ['cup_red', 'cup_white', 'cup_yellow'], '"Moindo" = black.', "« Moindo » = noir.")),
    (10, shop(None, 'Pesa ngai kopo ya mosaka.', 'cup_yellow', 'woman', ['cup_red', 'cup_white', 'cup_black'], '"Mosaka" = yellow.', "« Mosaka » = jaune.")),
    (13, m(None, "DR Congo's flag is sky blue with a red stripe and a yellow star. Which word is red?", 'Le drapeau de la RD Congo est bleu ciel, avec une bande rouge et une étoile jaune. Quel mot veut dire rouge ?', 'Motane',
           ['Motane', 'Pembe', 'Mosaka', 'Moindo'], ex='The yellow star: monzoto ya mosaka.', exf="L'étoile jaune : monzoto ya mosaka.")),
    (16, shop(None, 'Kopo ya motane, ya pembe te.', 'cup_red', 'elder', ['cup_white', 'cup_black', 'cup_yellow'], '"Te" = not: the red one, not the white one.',
              "« Te » = pas : la rouge, pas la blanche.")),
])

A = 'ln-k4a3-'
A3 = topic(A, [
    ('Falanga', 'Franc (money)', 'Franc', '"Falanga" = the franc, DR Congo\'s money (FC).', "« Falanga » = le franc, la monnaie de la RD Congo (FC)."),
    ('Ntuku misato', 'Thirty', 'Trente', None, None),
    ('Ntuku minei', 'Forty', 'Quarante', None, None),
    ('Ntuku mitano', 'Fifty', 'Cinquante', None, None),
    ('Futa', 'Pay', 'Paie', None, None),
    ('Zongisa mbongo', 'Give the change back', 'Rends la monnaie', None, None),
], [
    (2, pay(None, 'Ezali falanga ntuku mibale.', 20, 'elder', '"Falanga ntuku mibale" = twenty francs: two FC 10 notes.', "« Falanga ntuku mibale » = vingt francs : deux billets de 10.")),
    (6, pay(None, 'Futa falanga ntuku misato.', 30, 'woman', '"Ntuku misato" = thirty.', "« Ntuku misato » = trente.")),
    (10, pay(None, 'Nyonso ezali falanga ntuku minei.', 40, 'ugo', '"Nyonso" = all of it: forty francs.', "« Nyonso » = le tout : quarante francs.")),
    (14, pay(None, 'Ezali falanga ntuku mitano.', 50, 'elder', '"Ntuku mitano" = fifty.', "« Ntuku mitano » = cinquante.")),
    (17, m(None, 'You paid too much. What do you ask for?', 'Tu as trop payé. Que demandes-tu ?', 'Zongisa mbongo',
           ['Zongisa mbongo', 'Pesa ngai sabuni', 'Futa', 'Kende malamu'], ex='"Zongisa mbongo" = give the money back: the change.', exf="« Zongisa mbongo » = rends l'argent : la monnaie.")),
])

A = 'ln-k4a4-'
A4 = topic(A, [
    ('Likolo ya', 'On, on top of', 'Sur', None, None),
    ('Kati ya', 'In, inside', 'Dans', None, None),
    ('Na nse ya', 'Under', 'Sous', None, None),
    ('Tia', 'Put', 'Mets', '"Tia ... likolo ya" = put on, "tia ... na kati ya" = put in, "tia ... na nse ya" = put under.',
     "« Tia ... likolo ya » = mettre sur, « tia ... na kati ya » = mettre dans, « tia ... na nse ya » = mettre sous."),
    ('Mesa', 'Table', 'Table', None, None),
    ('Kitunga', 'Basket', 'Panier', None, None),
], [
    (2, put(None, 'Tia sabuni likolo ya mesa.', 'soap', 'shelf', 'woman', [('soap', 'basket'), ('bread', 'shelf'), ('soap', 'bench')],
            '"Likolo ya mesa" = on the table.', "« Likolo ya mesa » = sur la table.")),
    (6, put(None, 'Tia mampa na kati ya kitunga.', 'bread', 'basket', 'woman', [('bread', 'shelf'), ('eggs', 'basket'), ('bread', 'bench')],
            '"Na kati ya kitunga" = in the basket.', "« Na kati ya kitunga » = dans le panier.")),
    (10, put(None, 'Tia mafuta na nse ya kiti.', 'oil', 'bench', 'elder', [('oil', 'shelf'), ('oil', 'basket'), ('rice', 'bench')],
             '"Na nse ya kiti" = under the bench.', "« Na nse ya kiti » = sous le banc.")),
    (14, put(None, 'Tia maki likolo ya mesa, malembe!', 'eggs', 'shelf', 'ugo', [('eggs', 'basket'), ('sugar', 'shelf'), ('eggs', 'bench')],
             'Eggs on the table: slowly!', "Les œufs sur la table : doucement !")),
    (18, put(None, 'Tia sukali na kati ya kitunga.', 'sugar', 'basket', 'woman', [('sugar', 'shelf'), ('soap', 'basket'), ('sugar', 'bench')],
             'Sugar in the basket.', "Le sucre dans le panier.")),
])

A5 = revision('ln-k4a5-', [A1, A2, A3, A4])

A6 = day('ln-k4a6-', [
    (1, m(None, 'Mama Nsimba opens her shop: "Mbote! Yaka, salisa ngai." What does she want?', "Mama Nsimba ouvre sa boutique : « Mbote ! Yaka, salisa ngai. » Que veut-elle ?", 'Help',
          ['Help', 'Money', 'Water', 'A song'], ["De l'aide", "De l'argent", "De l'eau", 'Une chanson'], talk=talk('woman', 'Mbote! Yaka, salisa ngai.', True))),
    (4, shop(None, 'Pesa ngai mampa na maki... mampa liboso.', 'bread', 'ugo', ['eggs', 'soap', 'oil'], 'Bread first ("liboso" = first).', "Le pain d'abord (« liboso » = d'abord).")),
    (7, shop(None, 'Kopo ya mosaka.', 'cup_yellow', 'elder', ['cup_red', 'cup_white', 'cup_black'], 'The yellow cup.', "La tasse jaune.")),
    (10, put(None, 'Tia loso na kati ya kitunga.', 'rice', 'basket', 'woman', [('rice', 'shelf'), ('soap', 'basket'), ('rice', 'bench')], 'Rice in the basket.', "Le riz dans le panier.")),
    (13, pay(None, 'Ezali falanga ntuku misato.', 30, 'elder', 'Thirty francs for the delivery.', "Trente francs pour la livraison.")),
    (16, shop(None, 'Pesa ngai mafuta.', 'oil', 'woman', ['soap', 'eggs', 'sugar'], 'Oil for the sauce.', "De l'huile pour la sauce.")),
    (19, cook(None, 'Memela bilei, tolia!', 'food', 'woman', ['plate', 'wood', 'pepper'], '"Tolia" = let us eat: lunch at the shop.', "« Tolia » = mangeons : le déjeuner à la boutique.")),
], [A1, A2, A3, A4])

A7 = boss('ln-k4a7-',
          m(None, 'The shop test. A woman wants the white cup and some soap. What does she say?', "L'épreuve de la boutique. Une femme veut la tasse blanche et du savon. Que dit-elle ?",
            'Pesa ngai kopo ya pembe na sabuni', ['Pesa ngai kopo ya pembe na sabuni', 'Pesa ngai kopo ya moindo na mampa', 'Pesa ngai loso na mafuta', 'Pesa ngai maki'],
            ex='"Na" = and: the white cup AND soap.', exf="« Na » = et : la tasse blanche ET du savon.", talk=talk('woman', 'Palado...', False)),
          m(None, 'Mama Nsimba: "Ozali moteki!" What are you now?', 'Mama Nsimba : « Ozali moteki ! » Que es-tu maintenant ?', 'A seller',
            ['A seller', 'A teacher', 'A cook', 'A guest'], ['Un vendeur', 'Un enseignant', 'Un cuisinier', 'Un invité'],
            ex='"Moteki" = a seller: your title for this stage!', exf="« Moteki » = un vendeur : ton titre !", talk=talk('woman', 'Osali malamu! Ozali moteki!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('ln-k4a-1', "Mama Nsimba's shop: what is for sale", 'La boutique de Mama Nsimba : ce qui est à vendre', A1),
      ('ln-k4a-2', 'Motane, pembe, moindo: colours', 'Motane, pembe, moindo : les couleurs', A2),
      ('ln-k4a-3', 'Falanga: paying in francs', 'Falanga : payer en francs', A3),
      ('ln-k4a-4', 'Likolo, kati, nse: on, in, under', 'Likolo, kati, nse : sur, dans, sous', A4),
      ('ln-k4a-5', 'Revision: the shop chest', 'Révision : le coffre de la boutique', A5),
      ('ln-k4a-6', 'A day at the shop', 'Une journée à la boutique', A6),
      ('ln-k4a-7', 'The shop test', "L'épreuve de la boutique", A7)]

# ══ Section 2: I want, I have (Igbo: achọrọ / enwere, buy / sell, nke m / nke gị) ══
A = 'ln-k4b1-'
B1 = topic(A, [
    ('Nalingi', 'I want, I like', 'Je veux, j\'aime', None, None),
    ('Nalingi te', "I don't want", 'Je ne veux pas', '"Te" at the end makes it NOT.', "« Te » à la fin rend la phrase négative."),
    ('Olingi nini?', 'What do you want?', 'Que veux-tu ?', None, None),
    ('Ndambo', 'Some, a part', 'Un peu, une partie', None, None),
    ('Moke', 'A little, small', 'Un peu, petit', None, None),
    ('Mingi', 'A lot, many', 'Beaucoup', None, None),
], [
    (1, m(None, 'Mama Nsimba asks a child "Olingi nini?" What does she ask?', 'Mama Nsimba demande à un enfant « Olingi nini ? » Que demande-t-elle ?', 'What do you want?',
          ['What do you want?', 'Where do you live?', 'How old are you?', 'Who are you?'], ['Que veux-tu ?', 'Où habites-tu ?', 'Quel âge as-tu ?', 'Qui es-tu ?'],
          talk=talk('woman', 'Olingi nini?', False, 'Nalingi mampa!'))),
    (5, shop(None, 'Nalingi sukali moke.', 'sugar', 'ugo', ['soap', 'eggs', 'rice'], '"Moke" = a little.', "« Moke » = un peu.")),
    (9, m(None, 'You are offered very hot pepper sauce, but you do not want it. What do you say?', "On te propose une sauce très pimentée, mais tu n'en veux pas. Que dis-tu ?", 'Te, nalingi te',
          ['Te, nalingi te', 'Iyo, nalingi', 'Pesa ngai ndambo', 'Matondi mingi'], ex='"Nalingi te" = I don\'t want; add "matondi" to be kind.', exf="« Nalingi te » = je ne veux pas ; ajoute « matondi » pour être gentil.")),
    (13, shop(None, 'Nalingi maki mingi!', 'eggs', 'elder', ['bread', 'oil', 'rice'], '"Mingi" = a lot.', "« Mingi » = beaucoup.")),
    (17, ty(None, 'Say you want rice.', 'Dis que tu veux du riz.', 'Nalingi loso')),
])

A = 'ln-k4b2-'
B2 = topic(A, [
    ('Nazali na mbongo', 'I have money', "J'ai de l'argent", None, None),
    ('Nazali na mbongo te', "I don't have money", "Je n'ai pas d'argent", None, None),
    ('Kosomba', 'To buy', 'Acheter', None, None),
    ('Koteka', 'To sell', 'Vendre', '"Kosomba" = buy, "koteka" = sell.', "« Kosomba » = acheter, « koteka » = vendre."),
    ('Nazali kosomba', 'I am buying', "J'achète", None, None),
    ('Atekaka', 'He, she sells (always)', 'Il, elle vend (toujours)', None, None),
], [
    (1, m(None, 'Kiese wants bread but says "Nazali na mbongo te." What is his problem?', 'Kiese veut du pain mais dit « Nazali na mbongo te. » Quel est son problème ?', 'He has no money',
          ['He has no money', 'He is not hungry', 'He is lost', 'He is tired'], ["Il n'a pas d'argent", "Il n'a pas faim", 'Il est perdu', 'Il est fatigué'],
          talk=talk('ugo', 'Nazali na mbongo te...', False))),
    (5, m(None, 'Which word means "to sell"?', 'Quel mot veut dire « vendre » ?', 'Koteka', ['Koteka', 'Kosomba', 'Kofuta', 'Kotia'])),
    (9, m(None, '"Mama Nsimba atekaka mampa." What does she do?', '« Mama Nsimba atekaka mampa. » Que fait-elle ?', 'She sells bread',
          ['She sells bread', 'She buys bread', 'She eats bread', 'She bakes bread'], ['Elle vend du pain', 'Elle achète du pain', 'Elle mange du pain', 'Elle fait du pain'])),
    (13, pay(None, 'Ozali na mbongo? Futa falanga ntuku mibale.', 20, 'woman', '"Ozali na mbongo?" = do you have money?', "« Ozali na mbongo ? » = as-tu de l'argent ?")),
    (17, ty(None, 'Say you have money.', "Dis que tu as de l'argent.", 'Nazali na mbongo')),
])

A = 'ln-k4b3-'
B3 = topic(A, [
    ('Ezali', 'There is, it is', 'Il y a, c\'est', None, None),
    ('Ezali te', 'There is none', "Il n'y en a pas", None, None),
    ('Esili', 'It is finished', "C'est fini", None, None),
    ('Lobi', 'Tomorrow', 'Demain', '"Lobi" = tomorrow, and also yesterday: the verb tells which.', "« Lobi » = demain, et aussi hier : le verbe dit lequel."),
    ('Zonga', 'Come back', 'Reviens', None, None),
    ('Zonga lobi', 'Come back tomorrow', 'Reviens demain', None, None),
], [
    (1, m(None, 'Koko asks "Maki ezali?" There are eggs. What do you answer?', 'Koko demande « Maki ezali ? » Il y a des œufs. Que réponds-tu ?', 'Iyo, ezali',
          ['Iyo, ezali', 'Te, ezali te', 'Esili', 'Nalingi te'], talk=talk('elder', 'Maki ezali?', False))),
    (5, m(None, 'All the bread is sold. What does Mama Nsimba say?', 'Tout le pain est vendu. Que dit Mama Nsimba ?', 'Mampa esili',
          ['Mampa esili', 'Mampa ezali', 'Nalingi mampa', 'Nazali kosomba mampa'], ex='"Esili" = it is finished, sold out.', exf="« Esili » = c'est fini, épuisé.")),
    (9, m(None, '"Loso ezali te. Zonga lobi." What should the customer do?', '« Loso ezali te. Zonga lobi. » Que doit faire le client ?', 'Come back tomorrow',
          ['Come back tomorrow', 'Pay now', 'Take the rice', 'Sit down'], ['Revenir demain', 'Payer maintenant', 'Prendre le riz', "S'asseoir"])),
    (13, shop(None, 'Sabuni ezali? Pesa ngai moko.', 'soap', 'woman', ['bread', 'eggs', 'oil'], 'There is soap: give her one.', "Il y a du savon : donne-lui en un.")),
    (17, ty(None, 'Say "it is finished".', "Dis « c'est fini ».", 'Esili')),
])

A = 'ln-k4b4-'
B4 = topic(A, [
    ('Ya ngai', 'Mine', 'À moi', None, None),
    ('Ya yo', 'Yours', 'À toi', None, None),
    ('Ya nani?', 'Whose?', 'À qui ?', None, None),
    ('Ezali ya ngai', 'It is mine', "C'est à moi", None, None),
    ('Wana', 'That, there', 'Cela, là', None, None),
    ('Oyo', 'This', 'Ceci', None, None),
], [
    (1, m(None, 'A bag is left in the shop. Mama Nsimba asks "Oyo ya nani?" What does she ask?', 'Un sac est oublié à la boutique. Mama Nsimba demande « Oyo ya nani ? » Que demande-t-elle ?', 'Whose is this?',
          ['Whose is this?', 'What is this?', 'How much is this?', 'Where is this?'], ['À qui est-ce ?', "Qu'est-ce que c'est ?", 'Combien ça coûte ?', 'Où est-ce ?'],
          talk=talk('woman', 'Oyo ya nani?', False, 'Ezali ya ngai!'))),
    (5, m(None, 'The bag is yours. What do you say?', 'Le sac est à toi. Que dis-tu ?', 'Ezali ya ngai', ['Ezali ya ngai', 'Ezali ya yo', 'Esili', 'Nalingi te'])),
    (9, shop(None, 'Kopo oyo ezali ya ngai. Pesa ngai yango.', 'cup_red', 'ugo', ['cup_white', 'cup_black', 'cup_yellow'], '"Kopo oyo" = this cup (the red one he points at).', "« Kopo oyo » = cette tasse (la rouge).")),
    (13, m(None, '"Mampa oyo ezali ya yo." Whose bread?', '« Mampa oyo ezali ya yo. » À qui est le pain ?', 'Yours', ['Yours', 'Mine', "Nobody's", "Koko's"], ['À toi', 'À moi', 'À personne', 'À Koko'])),
    (17, ty(None, 'Say "it is mine".', "Dis « c'est à moi ».", 'Ezali ya ngai')),
])

B5 = revision('ln-k4b5-', [B1, B2, B3, B4])

B6 = day('ln-k4b6-', [
    (1, m(None, 'A child comes in: "Nalingi mampa, kasi nazali na mbongo te." What does it mean?', 'Un enfant entre : « Nalingi mampa, kasi nazali na mbongo te. » Que veut-il dire ?',
          'I want bread, but I have no money', ['I want bread, but I have no money', 'I have bread and money', 'I sell bread', 'I do not want bread'],
          ["Je veux du pain, mais je n'ai pas d'argent", "J'ai du pain et de l'argent", 'Je vends du pain', 'Je ne veux pas de pain'],
          ex='"Kasi" = but.', exf="« Kasi » = mais.")),
    (4, shop(None, 'Zwa mampa oyo, ezali likabo.', 'bread', 'woman', ['soap', 'eggs', 'oil'], 'Mama Nsimba gives it as a gift: hand him the bread.', "Mama Nsimba l'offre : donne-lui le pain.")),
    (7, m(None, 'Koko asks for sugar. It is sold out. What do you say?', "Koko demande du sucre. Il n'y en a plus. Que dis-tu ?", 'Sukali esili, Koko',
          ['Sukali esili, Koko', 'Sukali ezali, Koko', 'Nalingi sukali, Koko', 'Ezali ya ngai, Koko'])),
    (10, pay(None, 'Ozali na mbongo? Ezali falanga ntuku minei.', 40, 'elder', 'Forty francs.', "Quarante francs.")),
    (13, put(None, 'Tia sabuni na nse ya kiti.', 'soap', 'bench', 'woman', [('soap', 'shelf'), ('soap', 'basket'), ('bread', 'bench')], 'Soap under the bench.', "Le savon sous le banc.")),
    (16, m(None, 'Closing time. Mama Nsimba: "Lelo natekaki mingi!" How was the day?', 'La fermeture. Mama Nsimba : « Lelo natekaki mingi ! » Comment était la journée ?', 'She sold a lot',
           ['She sold a lot', 'She bought a lot', 'She slept a lot', 'She sold nothing'], ['Elle a beaucoup vendu', 'Elle a beaucoup acheté', 'Elle a beaucoup dormi', "Elle n'a rien vendu"])),
], [B1, B2, B3, B4])

B7 = boss('ln-k4b7-',
          m(None, 'The trader test. A customer: "Loso ezali?" There is none. Best answer?', "L'épreuve du commerçant. Un client : « Loso ezali ? » Il n'y en a pas. Meilleure réponse ?",
            'Te, ezali te. Zonga lobi', ['Te, ezali te. Zonga lobi', 'Iyo, ezali', 'Nalingi loso', 'Ezali ya ngai'], talk=talk('elder', 'Loso ezali?', False)),
          m(None, 'Mama Nsimba: "Oyebi mombongo!" What does she say?', "Mama Nsimba : « Oyebi mombongo ! » Que dit-elle ?", 'You know trading!',
            ['You know trading!', 'You are late!', 'Go home!', 'Buy bread!'], ['Tu connais le commerce !', 'Tu es en retard !', 'Rentre !', 'Achète du pain !'],
            ex='"Mombongo" = trade, business.', exf="« Mombongo » = le commerce.", talk=talk('woman', 'Oyebi mombongo!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('ln-k4b-1', "Nalingi, nalingi te: I want, I don't want", 'Nalingi, nalingi te : je veux, je ne veux pas', B1),
      ('ln-k4b-2', 'Nazali na mbongo: having, buying, selling', "Nazali na mbongo : avoir, acheter, vendre", B2),
      ('ln-k4b-3', 'Ezali, esili: there is, sold out', "Ezali, esili : il y en a, épuisé", B3),
      ('ln-k4b-4', 'Ya ngai, ya yo: mine and yours', 'Ya ngai, ya yo : à moi et à toi', B4),
      ('ln-k4b-5', 'Revision: the wants chest', 'Révision : le coffre des envies', B5),
      ('ln-k4b-6', 'A busy afternoon at the shop', 'Un après-midi chargé à la boutique', B6),
      ('ln-k4b-7', 'The trader test', "L'épreuve du commerçant", B7)]

# ══ Section 3: describing things (Igbo: nnukwu / obere, ọhụrụ / ochie at the cloth stall, ọkụ / oyi, dear / cheap, heavy / light) ══
A = 'ln-k4c1-'
C1 = topic(A, [
    ('Monene', 'Big', 'Grand', None, None),
    ('Moke', 'Small', 'Petit', None, None),
    ('Elamba', 'Cloth, garment', 'Tissu, vêtement', None, None),
    ('Liputa', 'Wax-print cloth', 'Pagne wax', '"Liputa" = the bright wax-print pagne women wrap and sew into dresses.', "« Liputa » = le pagne wax coloré que les femmes nouent ou font coudre."),
    ('Simisi', 'Shirt', 'Chemise', None, None),
    ('Ekoti', 'Hat, cap', 'Chapeau, bonnet', None, None),
], [
    (1, cloth(None, 'Pesa ngai liputa monene.', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], '"Liputa monene" = the big cloth.', "« Liputa monene » = le grand pagne.")),
    (5, cloth(None, 'Nalingi ekoti moke.', 'okpu', 'ugo', ['akwa', 'uwe', 'shoes'], '"Ekoti moke" = the small cap.', "« Ekoti moke » = le petit bonnet.")),
    (9, m(None, 'Which cloth is the bright wax print women wrap and sew?', 'Quel tissu est le wax coloré que les femmes nouent et font coudre ?', 'Liputa',
          ['Liputa', 'Sabuni', 'Mampa', 'Kopo'])),
    (13, cloth(None, 'Pesa ngai simisi.', 'uwe', 'elder', ['akwa', 'okpu', 'bag'], '"Simisi" = shirt.', "« Simisi » = chemise.")),
    (17, m(None, 'An elephant is ... ?', 'Un éléphant est ... ?', 'Monene', ['Monene', 'Moke', 'Pembe', 'Esili'])),
])

A = 'ln-k4c2-'
C2 = topic(A, [
    ('Ya sika', 'New', 'Neuf', None, None),
    ('Ya kala', 'Old (things)', 'Vieux (objets)', None, None),
    ('Sapato', 'Shoes, sandals', 'Chaussures, sandales', None, None),
    ('Kitambala', 'Head-tie', 'Foulard', None, None),
    ('Ezali kitoko', 'It is beautiful', "C'est beau", None, None),
    ('Tala', 'Look', 'Regarde', None, None),
], [
    (1, cloth(None, 'Nalingi sapato ya sika.', 'shoes', 'woman', ['akwa', 'ichafu', 'bag'], '"Sapato ya sika" = new shoes.', "« Sapato ya sika » = des chaussures neuves.")),
    (5, cloth(None, 'Pesa ngai kitambala, ezali kitoko!', 'ichafu', 'elder', ['okpu', 'uwe', 'shoes'], '"Kitambala" = head-tie; "ezali kitoko" = it is beautiful.', "« Kitambala » = foulard ; « ezali kitoko » = c'est beau.")),
    (9, m(None, '"Sapato na ngai ezali ya kala." What are her shoes like?', '« Sapato na ngai ezali ya kala. » Comment sont ses chaussures ?', 'Old', ['Old', 'New', 'Big', 'Red'],
          ['Vieilles', 'Neuves', 'Grandes', 'Rouges'])),
    (13, m(None, 'Esengo holds up a liputa: "Tala! Ezali kitoko!" What does she say?', "Esengo montre un pagne : « Tala ! Ezali kitoko ! » Que dit-elle ?", 'Look! It is beautiful!',
           ['Look! It is beautiful!', 'Look! It is old!', 'Buy it now!', 'It is finished!'], ["Regarde ! C'est beau !", "Regarde ! C'est vieux !", 'Achète-le !', "C'est fini !"],
           talk=talk('woman', 'Tala! Ezali kitoko!', True))),
    (17, cloth(None, 'Zwa mbongo.', 'money', 'woman', ['akwa', 'uwe', 'shoes'], "Sold: take the money.", "Vendu : prends l'argent.")),
])

A = 'ln-k4c3-'
C3 = topic(A, [
    ('Ezali moto', 'It is hot', "C'est chaud", '"Moto" = fire: "ezali moto" = it is hot (food, water).', "« Moto » = feu : « ezali moto » = c'est chaud."),
    ('Ezali malili', 'It is cold', "C'est froid", None, None),
    ('Sosi', 'Sauce, stew', 'Sauce', '"Sosi" = the sauce: the heart of a Congolese meal, eaten with fufu.', "« Sosi » = la sauce : le cœur d'un repas congolais, avec le foufou."),
    ('Fufu', 'Fufu', 'Foufou', '"Fufu" = cassava (or maize) flour stirred into a thick dough.', "« Fufu » = farine de manioc (ou de maïs) en pâte épaisse."),
    ('Mai ya malili', 'Cold water', 'Eau froide', None, None),
    ('Malili', 'Cold, cool', 'Froid, frais', None, None),
], [
    (1, m(None, 'Kiese tastes the sauce too fast: "Ezali moto!" What happened?', 'Kiese goûte la sauce trop vite : « Ezali moto ! » Que se passe-t-il ?', 'It is hot',
          ['It is hot', 'It is cold', 'It is old', 'It is finished'], ["C'est chaud", "C'est froid", "C'est vieux", "C'est fini"], talk=talk('ugo', 'Ezali moto!', False))),
    (5, cook(None, 'Sosi ekomi malili. Memela nkoni.', 'wood', 'woman', ['salt', 'water', 'plate'], 'The sauce has gone cold: bring firewood to warm it.', "La sauce est froide : apporte du bois pour la chauffer.")),
    (9, m(None, 'A hot day. What do you ask for?', 'Une journée chaude. Que demandes-tu ?', 'Mai ya malili', ['Mai ya malili', 'Sosi ya moto', 'Nkoni', 'Liputa monene'])),
    (13, cook(None, 'Memela fufu na sosi.', 'food', 'woman', ['plate', 'wood', 'pepper'], 'Bring the fufu and sauce.', "Apporte le foufou et la sauce.")),
    (17, ty(None, 'Say "it is cold".', "Dis « c'est froid ».", 'Ezali malili')),
])

A = 'ln-k4c4-'
C4 = topic(A, [
    ('Ntalo makasi', 'It is expensive', "C'est cher", '"Ntalo makasi" = a strong price: expensive.', "« Ntalo makasi » = un prix fort : cher."),
    ('Ntalo moke', 'It is cheap', "Ce n'est pas cher", '"Ntalo moke" = a small price: cheap.', "« Ntalo moke » = un petit prix : pas cher."),
    ('Kitisa ntalo', 'Lower the price', 'Baisse le prix', None, None),
    ('Ezali kilo', 'It is heavy', "C'est lourd", None, None),
    ('Ezali pepele', 'It is light', "C'est léger", None, None),
    ('Ntalo', 'Price', 'Prix', None, None),
], [
    (1, m(None, 'The liputa is 500 francs. Esengo gasps: "Ntalo makasi!" What does she mean?', "Le pagne coûte 500 francs. Esengo s'exclame : « Ntalo makasi ! » Que veut-elle dire ?", 'It is expensive',
          ['It is expensive', 'It is cheap', 'It is heavy', 'It is beautiful'], ["C'est cher", "Ce n'est pas cher", "C'est lourd", "C'est beau"],
          talk=talk('woman', 'Ntalo makasi!', False))),
    (5, m(None, 'Esengo wants a lower price. What does she say?', 'Esengo veut un prix plus bas. Que dit-elle ?', 'Kitisa ntalo',
          ['Kitisa ntalo', 'Ntalo moke', 'Zongisa mbongo', 'Ezali kitoko'], ex='"Kitisa ntalo" = bring the price down.', exf="« Kitisa ntalo » = baisse le prix.")),
    (9, m(None, 'Kiese lifts the rice sack: "Ezali kilo!" How is it?', 'Kiese soulève le sac de riz : « Ezali kilo ! » Comment est-il ?', 'Heavy',
          ['Heavy', 'Light', 'Cheap', 'Cold'], ['Lourd', 'Léger', 'Pas cher', 'Froid'])),
    (13, cloth(None, 'Ntalo moke! Pesa ngai liputa.', 'akwa', 'elder', ['uwe', 'okpu', 'shoes'], 'A cheap price: he buys the cloth.', "Un bon prix : il achète le pagne.")),
    (17, m(None, 'A feather is ... ?', 'Une plume est ... ?', 'Ezali pepele', ['Ezali pepele', 'Ezali kilo', 'Ntalo makasi', 'Ezali moto'])),
])

C5 = revision('ln-k4c5-', [C1, C2, C3, C4])

C6 = day('ln-k4c6-', [
    (1, cloth(None, 'Pesa ngai liputa monene.', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], 'The big cloth.', "Le grand pagne.")),
    (4, m(None, 'Esengo: "Ntalo makasi. Kitisa ntalo!" What is she doing?', 'Esengo : « Ntalo makasi. Kitisa ntalo ! » Que fait-elle ?', 'Bargaining',
          ['Bargaining', 'Singing', 'Cooking', 'Sleeping'], ['Elle marchande', 'Elle chante', 'Elle cuisine', 'Elle dort'])),
    (7, cloth(None, 'Nalingi sapato ya sika.', 'shoes', 'ugo', ['akwa', 'ichafu', 'bag'], 'New shoes.', "Des chaussures neuves.")),
    (10, cloth(None, 'Zwa mbongo.', 'money', 'woman', ['akwa', 'uwe', 'shoes'], 'Take the money.', "Prends l'argent.")),
    (13, cook(None, 'Memela mai ya malili, molunge makasi lelo.', 'water', 'woman', ['wood', 'plate', 'sit'], 'A hot day: bring cold water.', "Une journée chaude : apporte de l'eau froide.")),
    (16, m(None, 'The bag of rice "ezali kilo". Who helps Kiese carry it?', 'Le sac de riz « ezali kilo ». Qui aide Kiese à le porter ?', 'You',
           ['You', 'Nobody', 'The goat', 'The wind'], ['Toi', 'Personne', 'La chèvre', 'Le vent'])),
], [C1, C2, C3, C4])

C7 = boss('ln-k4c7-',
          m(None, 'The describing test. A big, new, beautiful liputa. Which is right?', "L'épreuve des descriptions. Un grand pagne neuf et beau. Lequel est juste ?",
            'Liputa monene ya sika, ezali kitoko', ['Liputa monene ya sika, ezali kitoko', 'Liputa moke ya kala', 'Liputa ya moto', 'Liputa esili'], talk=talk('woman', 'Tala liputa oyo!', True)),
          m(None, 'Mama Nsimba: "Oyebi kolimbola biloko!" What does she say?', "Mama Nsimba : « Oyebi kolimbola biloko ! » Que dit-elle ?", 'You can describe things!',
            ['You can describe things!', 'You are late!', 'Go home!', 'Buy the cloth!'], ['Tu sais décrire les choses !', 'Tu es en retard !', 'Rentre !', 'Achète le pagne !'],
            ex='"Biloko" = things, "kolimbola" = to explain.', exf="« Biloko » = les choses, « kolimbola » = expliquer.", talk=talk('woman', 'Oyebi kolimbola biloko!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('ln-k4c-1', 'Monene, moke: big and small', 'Monene, moke : grand et petit', C1),
      ('ln-k4c-2', 'Ya sika, ya kala: new and old at the liputa stall', 'Ya sika, ya kala : neuf et vieux au stand de pagnes', C2),
      ('ln-k4c-3', 'Moto, malili: hot and cold', 'Moto, malili : chaud et froid', C3),
      ('ln-k4c-4', 'Ntalo makasi: dear, cheap, heavy, light', 'Ntalo makasi : cher, pas cher, lourd, léger', C4),
      ('ln-k4c-5', 'Revision: the describing chest', 'Révision : le coffre des descriptions', C5),
      ('ln-k4c-6', 'Shopping at the liputa stall', 'Les courses au stand de pagnes', C6),
      ('ln-k4c-7', 'The describing test', "L'épreuve des descriptions", C7)]

if __name__ == '__main__':
    lk.write(START, END, 4, {1: S1, 2: S2, 3: S3})
