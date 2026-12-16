"""Somali stage 4, Dukaanka Eedo Sahra (Eedo Sahra's shop): 3 sections x 7 lessons (12/16, notes/somali-plan.md).
Mirrors wolof_stage4.py slot for slot (= IGBO stage 4): buying + colours + prices in shillings by tens + on / in / under;
I want, I have (waan rabaa / ma rabo, lacag baan haystaa / ma haysto, iibso / iibi, waa jiraa / waa dhammaaday,
-kayga / -kaaga); describing at the cloth stall (weyn / yar, cusub / duug, kulul / qabow, qaali / jaban, culus / fudud).
Colours come AFTER the noun: koobka cas (the red cup). Hodan helps out in Eedo Sahra's shop.
Run AFTER somali_stage3.py:  python art/lessons/somali_stage4.py   (sources: notes/somali-dictionary-check.md; native review)"""
import importlib.util
from pathlib import Path


HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('lk', HERE / 'somali_kit.py')
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
spec3 = importlib.util.spec_from_file_location('l3', HERE / 'somali_stage3.py')
l3 = importlib.util.module_from_spec(spec3); spec3.loader.exec_module(l3)
m, ty, talk, act, WHO = lk.m, lk.ty, lk.talk, lk.act, lk.WHO
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
cook = l3.cook
START, END = '  // >>> stage-4 (art/lessons/somali_stage4.py)', '  // <<< stage-4'

# ── scene helpers: labels must match SHOP_ACTIONS / CLOTH_ACTIONS (same as wolof_stage4.py) ───────────────────────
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
    return m(i, f'{WHO[npc]} brought things for the shop and says: "{line}" Pay in 10-shilling notes.',
             f'{WHO[npc]} a livré la boutique et dit : « {line} » Paie en billets de 10 shillings.',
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
A = 'so-k4a1-'
A1 = topic(A, [
    ('Saabuun', 'Soap', 'Savon', None, None),
    ('Rooti', 'Bread', 'Pain', None, None),
    ('Ukun', 'Egg, eggs', 'Œuf, œufs', '"Ukun" = egg; "ukunta" = the eggs.', "« Ukun » = œuf ; « ukunta » = les œufs."),
    ('Saliid', 'Oil', 'Huile', None, None),
    ('Bariis', 'Rice', 'Riz', '"Bariis" = rice: bariis iskukaris, spiced rice, is cooked for guests and feasts.', "« Bariis » = riz : le bariis iskukaris, riz épicé, se cuisine pour les invités et les fêtes."),
    ('Sonkor', 'Sugar', 'Sucre', '"Sonkor" = sugar: plenty of it goes in the shaah (spiced tea).', "« Sonkor » = sucre : on en met beaucoup dans le shaah (thé épicé)."),
    ('Dukaan', 'Shop', 'Boutique', None, None),
], [
    (1, shop(None, 'Fadlan, saabuun i sii.', 'soap', 'woman', ['bread', 'eggs', 'oil'], '"Saabuun" = soap.', "« Saabuun » = savon.")),
    (4, shop(None, 'Rooti i sii.', 'bread', 'ugo', ['soap', 'rice', 'sugar'], '"Rooti" = bread.', "« Rooti » = pain.")),
    (7, shop(None, 'Ukunta ayaan rabaa.', 'eggs', 'elder', ['bread', 'oil', 'rice'], '"Ukunta" = the eggs.', "« Ukunta » = les œufs.")),
    (10, shop(None, 'Saliidda i sii, ilmahayga.', 'oil', 'elder', ['soap', 'eggs', 'sugar'], '"Saliid" = oil.', "« Saliid » = huile.")),
    (13, shop(None, 'Bariis ma haysaa? I sii.', 'rice', 'woman', ['bread', 'oil', 'sugar'], '"Bariis ma haysaa?" = do you have rice? "I sii" = give me.',
              "« Bariis ma haysaa ? » = tu as du riz ? « I sii » = donne-moi.")),
    (16, shop(None, 'Sonkor yar i sii.', 'sugar', 'ugo', ['soap', 'eggs', 'rice'], '"Sonkor" = sugar, "yar" = a little.', "« Sonkor » = sucre, « yar » = un peu.")),
    (19, m(None, 'Eedo Sahra says "Mahadsanid, waad i caawisay!" What did you do?', 'Eedo Sahra dit « Mahadsanid, waad i caawisay ! » Qu\'as-tu fait ?', 'You helped her',
           ['You helped her', 'You cooked', 'You sang', 'You went home'], ["Tu l'as aidée", 'Tu as cuisiné', 'Tu as chanté', 'Tu es rentré'],
           ex='"Caawi" = help; "waad i caawisay" = you helped me.', exf="« Caawi » = aider ; « waad i caawisay » = tu m'as aidée.")),
])

A = 'so-k4a2-'
A2 = topic(A, [
    ('Cas', 'Red', 'Rouge', 'The colour comes after the thing: "koobka cas" = the red cup.', "La couleur vient après la chose : « koobka cas » = la tasse rouge."),
    ('Cad', 'White', 'Blanc', None, None),
    ('Madow', 'Black', 'Noir', None, None),
    ('Jaalle', 'Yellow', 'Jaune', None, None),
    ('Cagaar', 'Green', 'Vert', None, None),
    ('Koob', 'Cup', 'Tasse', None, None),
    ('Buluug', 'Blue', 'Bleu', None, None),
], [
    (1, shop(None, 'Koobka cas i sii.', 'cup_red', 'woman', ['cup_white', 'cup_black', 'cup_yellow'], '"Koobka cas" = the red cup: the colour comes after.',
             "« Koobka cas » = la tasse rouge : la couleur vient après.")),
    (4, shop(None, 'Koobka cad ayaan rabaa.', 'cup_white', 'elder', ['cup_red', 'cup_black', 'cup_yellow'], '"Cad" = white.', "« Cad » = blanc.")),
    (7, shop(None, 'Koobka madow, fadlan.', 'cup_black', 'ugo', ['cup_red', 'cup_white', 'cup_yellow'], '"Madow" = black.', "« Madow » = noir.")),
    (10, shop(None, 'Koobka jaalle i sii.', 'cup_yellow', 'woman', ['cup_red', 'cup_white', 'cup_black'], '"Jaalle" = yellow.', "« Jaalle » = jaune.")),
    (13, m(None, "Somalia's flag is light blue with a white star in the middle. Which word is white?",
           "Le drapeau de la Somalie est bleu clair avec une étoile blanche au milieu. Quel mot veut dire blanc ?", 'Cad',
           ['Cad', 'Cas', 'Cagaar', 'Madow'], ex='"Calan" = flag; the sky is "buluug" (blue) and the star is "cad" (white).',
           exf="« Calan » = drapeau ; le ciel est « buluug » (bleu) et l'étoile « cad » (blanche).")),
    (16, shop(None, 'Koobka cas, ma aha kan cad.', 'cup_red', 'elder', ['cup_white', 'cup_black', 'cup_yellow'], '"Ma aha" = it is not: the red one, not the white one.',
              "« Ma aha » = ce n'est pas : la rouge, pas la blanche.")),
])

A = 'so-k4a3-'
A3 = topic(A, [
    ('Shilin', 'Shilling', 'Shilling', None, None),
    ('Soddon', 'Thirty', 'Trente', None, None),
    ('Afartan', 'Forty', 'Quarante', '"Afartan" = afar (four) + -tan: forty.', "« Afartan » = afar (quatre) + -tan : quarante."),
    ('Konton', 'Fifty', 'Cinquante', None, None),
    ('Bixi', 'Pay', 'Paie', None, None),
    ('Haraa', 'Change (money back)', 'La monnaie', '"Haraa" = what is left over: the change.', "« Haraa » = ce qui reste : la monnaie."),
], [
    (2, pay(None, 'Labaatan.', 20, 'elder', '"Labaatan" = twenty: two 10-shilling notes.', "« Labaatan » = vingt : deux billets de 10 shillings.")),
    (6, pay(None, 'Soddon bixi.', 30, 'woman', '"Soddon" = thirty.', "« Soddon » = trente.")),
    (10, pay(None, 'Dhammaan, afartan.', 40, 'ugo', '"Dhammaan" = all together: forty.', "« Dhammaan » = tout : quarante.")),
    (14, pay(None, 'Konton shilin.', 50, 'elder', '"Konton" = fifty.', "« Konton » = cinquante.")),
    (17, m(None, 'You paid too much. What do you ask for?', 'Tu as trop payé. Que demandes-tu ?', 'Haraaga i sii',
           ['Haraaga i sii', 'Saabuun i sii', 'Bixi', 'Is arag'], ex='"Haraaga i sii" = give me the change.', exf="« Haraaga i sii » = donne-moi la monnaie.")),
])

A = 'so-k4a4-'
A4 = topic(A, [
    ('Saar', 'Put on (top of)', 'Pose sur', '"Saar" = put on top: "miiska saar" = put it on the table.', "« Saar » = pose dessus : « miiska saar » = pose-le sur la table."),
    ('Geli', 'Put in', 'Mets dedans', '"Geli" = put inside: "kolayga geli" = put it in the basket.', "« Geli » = mets dedans : « kolayga geli » = mets-le dans le panier."),
    ('Hoos', 'Under, below', 'Sous', '"Hoos" = down, under: "kursiga hoostiisa" = under the bench.', "« Hoos » = en bas, sous : « kursiga hoostiisa » = sous le banc."),
    ('Dhig', 'Put down', 'Pose', None, None),
    ('Kursi', 'Bench, chair', 'Banc, chaise', None, None),
    ('Gudaha', 'Inside', 'Dedans', None, None),
], [
    (2, put(None, 'Saabuunta miiska saar.', 'soap', 'shelf', 'woman', [('soap', 'basket'), ('bread', 'shelf'), ('soap', 'bench')],
            '"Miiska saar" = put it on the table.', "« Miiska saar » = pose-le sur la table.")),
    (6, put(None, 'Rootiga kolayga geli.', 'bread', 'basket', 'woman', [('bread', 'shelf'), ('eggs', 'basket'), ('bread', 'bench')],
            '"Kolayga geli" = put it in the basket.', "« Kolayga geli » = mets-le dans le panier.")),
    (10, put(None, 'Saliidda kursiga hoostiisa dhig.', 'oil', 'bench', 'elder', [('oil', 'shelf'), ('oil', 'basket'), ('rice', 'bench')],
             '"Kursiga hoostiisa dhig" = put it under the bench.', "« Kursiga hoostiisa dhig » = pose-le sous le banc.")),
    (14, put(None, 'Ukunta miiska saar, tartiib!', 'eggs', 'shelf', 'ugo', [('eggs', 'basket'), ('sugar', 'shelf'), ('eggs', 'bench')],
             'Eggs on the table: slowly!', "Les œufs sur la table : doucement !")),
    (18, put(None, 'Sonkorta kolayga geli.', 'sugar', 'basket', 'woman', [('sugar', 'shelf'), ('soap', 'basket'), ('sugar', 'bench')],
             'Sugar in the basket.', "Le sucre dans le panier.")),
])

A5 = revision('so-k4a5-', [A1, A2, A3, A4])

A6 = day('so-k4a6-', [
    (1, m(None, 'Hodan opens Eedo Sahra\'s shop: "Assalaamu calaykum! I caawi." What does she want?', "Hodan ouvre la boutique d'Eedo Sahra : « Assalaamu calaykum ! I caawi. » Que veut-elle ?", 'Help',
          ['Help', 'Money', 'Water', 'A song'], ["De l'aide", "De l'argent", "De l'eau", 'Une chanson'], talk=talk('woman', 'Assalaamu calaykum! I caawi.', True))),
    (4, shop(None, 'Rooti iyo ukun... rootiga marka hore.', 'bread', 'ugo', ['eggs', 'soap', 'oil'], 'Bread first ("marka hore" = first).', "Le pain d'abord (« marka hore » = d'abord).")),
    (7, shop(None, 'Koobka jaalle.', 'cup_yellow', 'elder', ['cup_red', 'cup_white', 'cup_black'], 'The yellow cup.', "La tasse jaune.")),
    (10, put(None, 'Bariiska kolayga geli.', 'rice', 'basket', 'woman', [('rice', 'shelf'), ('soap', 'basket'), ('rice', 'bench')], 'Rice in the basket.', "Le riz dans le panier.")),
    (13, pay(None, 'Soddon.', 30, 'elder', 'Thirty shillings for the delivery.', "Trente shillings pour la livraison.")),
    (16, shop(None, 'Saliidda i sii.', 'oil', 'woman', ['soap', 'eggs', 'sugar'], 'Oil for the cooking.', "De l'huile pour la cuisine.")),
    (19, cook(None, 'Cuntada keen, wax cun!', 'food', 'woman', ['plate', 'wood', 'pepper'], 'Lunch at the shop: bring the food and eat.', "Le déjeuner à la boutique : apporte le repas et mange.")),
], [A1, A2, A3, A4])

A7 = boss('so-k4a7-',
          m(None, 'The shop test. A woman wants the white cup and some soap. What does she say?', "L'épreuve de la boutique. Une femme veut la tasse blanche et du savon. Que dit-elle ?",
            'Koobka cad iyo saabuun i sii', ['Koobka cad iyo saabuun i sii', 'Koobka madow iyo rooti i sii', 'Bariis iyo saliid i sii', 'Ukunta i sii'],
            ex='"Iyo" between two things = and: koobka cad IYO saabuun.', exf="« Iyo » entre deux choses = et : koobka cad IYO saabuun.", talk=talk('woman', 'Fadlan...', False)),
          m(None, 'Eedo Sahra: "Ganacsiga waad taqaannaa!" What does she say?', "Eedo Sahra : « Ganacsiga waad taqaannaa ! » Que dit-elle ?", 'You know how to trade!',
            ['You know how to trade!', 'You are late!', 'Go home!', 'Buy bread!'], ['Tu sais faire du commerce !', 'Tu es en retard !', 'Rentre !', 'Achète du pain !'],
            ex='"Ganacsi" = trade, business: your title for this stage!', exf="« Ganacsi » = le commerce : ton titre !", talk=talk('elder', 'Si fiican baad u samaysay! Ganacsiga waad taqaannaa!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('so-k4a-1', "Eedo Sahra's shop: what is for sale", "La boutique d'Eedo Sahra : ce qui est à vendre", A1),
      ('so-k4a-2', 'Cas, cad, madow: colours', 'Cas, cad, madow : les couleurs', A2),
      ('so-k4a-3', 'Bixi: paying in shillings', 'Bixi : payer en shillings', A3),
      ('so-k4a-4', 'Saar, geli, hoos: on, in, under', 'Saar, geli, hoos : sur, dans, sous', A4),
      ('so-k4a-5', 'Revision: the shop chest', 'Révision : le coffre de la boutique', A5),
      ('so-k4a-6', 'A day at the shop', 'Une journée à la boutique', A6),
      ('so-k4a-7', 'The shop test', "L'épreuve de la boutique", A7)]

# ══ Section 2: I want, I have (Igbo: achọrọ / enwere, buy / sell, nke m / nke gị) ══
A = 'so-k4b1-'
B1 = topic(A, [
    ('Waan rabaa', 'I want', 'Je veux', None, None),
    ('Ma rabo', "I don't want", 'Je ne veux pas', '"Waan rabaa" = I want; "ma rabo" = I do not want (ma = not, as in ma aqaan).', "« Waan rabaa » = je veux ; « ma rabo » = je ne veux pas (ma = ne ... pas, comme dans ma aqaan)."),
    ('Maxaad rabtaa?', 'What do you want?', 'Que veux-tu ?', None, None),
    ('Kale', 'Other, more', 'Autre, encore', None, None),
    ('Yar', 'A little', 'Un peu', None, None),
    ('Badan', 'A lot, many', 'Beaucoup', None, None),
], [
    (1, m(None, 'Hodan asks a child "Maxaad rabtaa?" What does she ask?', 'Hodan demande à un enfant « Maxaad rabtaa ? » Que demande-t-elle ?', 'What do you want?',
          ['What do you want?', 'Where do you live?', 'How old are you?', 'Who are you?'], ['Que veux-tu ?', 'Où habites-tu ?', 'Quel âge as-tu ?', 'Qui es-tu ?'],
          talk=talk('woman', 'Maxaad rabtaa?', False, 'Rooti ayaan rabaa!'))),
    (5, shop(None, 'Sonkor yar ayaan rabaa.', 'sugar', 'ugo', ['soap', 'eggs', 'rice'], '"Yar" = a little.', "« Yar » = un peu.")),
    (9, m(None, 'You are offered very hot basbaas, but you do not want it. What do you say?', "On te propose du basbaas très fort, mais tu n'en veux pas. Que dis-tu ?", 'Maya, ma rabo, mahadsanid',
          ['Maya, ma rabo, mahadsanid', 'Haa, waan rabaa', 'Mid kale i sii', 'Iga raali ahaw'], ex='"Ma rabo" = I don\'t want; add "mahadsanid" to be kind.', exf="« Ma rabo » = je ne veux pas ; ajoute « mahadsanid » pour être gentil.")),
    (13, shop(None, 'Ukun badan ayaan rabaa!', 'eggs', 'elder', ['bread', 'oil', 'rice'], '"Badan" = many.', "« Badan » = beaucoup.")),
    (17, ty(None, 'Say you want rice.', 'Dis que tu veux du riz.', 'Bariis ayaan rabaa')),
])

A = 'so-k4b2-'
B2 = topic(A, [
    ('Lacag baan haystaa', 'I have money', "J'ai de l'argent", None, None),
    ('Lacag ma haysto', "I don't have money", "Je n'ai pas d'argent", None, None),
    ('Iibso', 'Buy', 'Achète', None, None),
    ('Baayacmushtar', 'Trader, merchant', 'Commerçant', '"Iibso" = buy, "iibi" = sell, "baayacmushtar" = a trader (from Arabic: seller-buyer).', "« Iibso » = acheter, « iibi » = vendre, « baayacmushtar » = un commerçant (de l'arabe : vendeur-acheteur)."),
    ('Waan iibsanayaa', 'I am buying', "J'achète", None, None),
    ('Way iibisaa', 'She sells', 'Elle vend', None, None),
], [
    (1, m(None, 'Cabdi wants bread but says "Lacag ma haysto." What is his problem?', 'Cabdi veut du pain mais dit « Lacag ma haysto. » Quel est son problème ?', 'He has no money',
          ['He has no money', 'He is not hungry', 'He is lost', 'He is tired'], ["Il n'a pas d'argent", "Il n'a pas faim", 'Il est perdu', 'Il est fatigué'],
          talk=talk('ugo', 'Lacag ma haysto...', False))),
    (5, m(None, 'Which word means "to sell"?', 'Quel mot veut dire « vendre » ?', 'Iibi', ['Iibi', 'Iibso', 'Bixi', 'Saar'])),
    (9, m(None, '"Eedo Sahra rooti way iibisaa." What does she do?', '« Eedo Sahra rooti way iibisaa. » Que fait-elle ?', 'She sells bread',
          ['She sells bread', 'She buys bread', 'She eats bread', 'She bakes bread'], ['Elle vend du pain', 'Elle achète du pain', 'Elle mange du pain', 'Elle fait du pain'])),
    (13, pay(None, 'Lacag ma haysaa? Labaatan bixi.', 20, 'woman', '"Lacag ma haysaa?" = do you have money?', "« Lacag ma haysaa ? » = tu as de l'argent ?")),
    (17, ty(None, 'Say you have money.', "Dis que tu as de l'argent.", 'Lacag baan haystaa')),
])

A = 'so-k4b3-'
B3 = topic(A, [
    ('Waa jiraa', 'There is some', 'Il y en a', None, None),
    ('Ma jiro', 'There is none', "Il n'y en a pas", None, None),
    ('Waa dhammaaday', 'It is finished', "C'est fini", '"Dhammaaday" = it ran out, it is all gone.', "« Dhammaaday » = c'est épuisé, il n'y en a plus."),
    ('Soo noqo', 'Come back', 'Reviens', None, None),
    ('Berri soo noqo', 'Come back tomorrow', 'Reviens demain', None, None),
    ('Weli', 'Still, yet', 'Encore', None, None),
], [
    (1, m(None, 'Awoowe asks "Ukun ma jiraa?" There are eggs. What do you answer?', 'Awoowe demande « Ukun ma jiraa ? » Il y a des œufs. Que réponds-tu ?', 'Haa, waa jiraa',
          ['Haa, waa jiraa', 'Maya, ma jiro', 'Waa dhammaaday', 'Ma rabo'], talk=talk('elder', 'Ukun ma jiraa?', False))),
    (5, m(None, 'All the bread is sold. What does Hodan say?', 'Tout le pain est vendu. Que dit Hodan ?', 'Rootigii waa dhammaaday',
          ['Rootigii waa dhammaaday', 'Rooti waa jiraa', 'Rooti ayaan rabaa', 'Rooti waan iibsanayaa'])),
    (9, m(None, '"Bariis ma jiro. Berri soo noqo." What should the customer do?', '« Bariis ma jiro. Berri soo noqo. » Que doit faire le client ?', 'Come back tomorrow',
          ['Come back tomorrow', 'Pay now', 'Take the rice', 'Sit down'], ['Revenir demain', 'Payer maintenant', 'Prendre le riz', "S'asseoir"])),
    (13, shop(None, 'Saabuun ma jirtaa? Mid i sii.', 'soap', 'woman', ['bread', 'eggs', 'oil'], 'There is soap: give her one ("mid" = one).', "Il y a du savon : donne-lui en un (« mid » = un).")),
    (17, ty(None, 'Say "it is finished".', "Dis « c'est fini ».", 'Waa dhammaaday')),
])

A = 'so-k4b4-'
B4 = topic(A, [
    ('Kayga', 'Mine', 'À moi', 'My, your are endings on the thing: "boorsadayda" = my bag, "boorsadaada" = your bag.', "Mon, ton sont des fins de mot : « boorsadayda » = mon sac, « boorsadaada » = ton sac."),
    ('Kaaga', 'Yours', 'À toi', None, None),
    ('Yaa leh?', 'Whose is it?', "C'est à qui ?", '"Yaa leh?" = who owns (it)?', "« Yaa leh ? » = qui le possède ?"),
    ('Leh', 'Owning, having', 'Qui possède', None, None),
    ('Kan', 'This (one)', 'Celui-ci', None, None),
    ('Boorsadayda', 'My bag', 'Mon sac', None, None),
], [
    (1, m(None, 'A bag is left in the shop. Hodan asks "Boorsadan yaa leh?" What does she ask?', 'Un sac est oublié à la boutique. Hodan demande « Boorsadan yaa leh ? » Que demande-t-elle ?', 'Whose is this?',
          ['Whose is this?', 'What is this?', 'How much is this?', 'Where is this?'], ['À qui est-ce ?', "Qu'est-ce que c'est ?", 'Combien ça coûte ?', 'Où est-ce ?'],
          talk=talk('woman', 'Boorsadan yaa leh?', False, 'Waa boorsadayda!'))),
    (5, m(None, 'The bag is yours. What do you say?', 'Le sac est à toi. Que dis-tu ?', 'Waa boorsadayda', ['Waa boorsadayda', 'Waa boorsadaada', 'Waa dhammaaday', 'Ma rabo'])),
    (9, shop(None, 'Koobkan waa kayga. I sii.', 'cup_red', 'ugo', ['cup_white', 'cup_black', 'cup_yellow'], '"Koobkan" = this cup (the red one he points at); "waa kayga" = it is mine.', "« Koobkan » = cette tasse (la rouge) ; « waa kayga » = c'est à moi.")),
    (13, m(None, '"Rootigan waa kaaga." Whose bread?', '« Rootigan waa kaaga. » À qui est le pain ?', 'Yours', ['Yours', 'Mine', "Nobody's", "Awoowe's"], ['À toi', 'À moi', 'À personne', 'À Awoowe'])),
    (17, ty(None, 'Say "it is my bag".', "Dis « c'est mon sac ».", 'Waa boorsadayda')),
])

B5 = revision('so-k4b5-', [B1, B2, B3, B4])

B6 = day('so-k4b6-', [
    (1, m(None, 'A child comes in: "Rooti ayaan rabaa, laakiin lacag ma haysto." What does it mean?', 'Un enfant entre : « Rooti ayaan rabaa, laakiin lacag ma haysto. » Que veut-il dire ?',
          'I want bread, but I have no money', ['I want bread, but I have no money', 'I have bread and money', 'I sell bread', 'I do not want bread'],
          ["Je veux du pain, mais je n'ai pas d'argent", "J'ai du pain et de l'argent", 'Je vends du pain', 'Je ne veux pas de pain'],
          ex='"Laakiin" = but.', exf="« Laakiin » = mais.")),
    (4, shop(None, 'Rootigan qaado, waa hadiyad.', 'bread', 'woman', ['soap', 'eggs', 'oil'], 'Hodan gives it as a gift ("waa hadiyad" = it is a gift): hand him the bread.', "Hodan l'offre (« waa hadiyad » = c'est un cadeau) : donne-lui le pain.")),
    (7, m(None, 'Awoowe asks for sugar. It is sold out. What do you say?', "Awoowe demande du sucre. Il n'y en a plus. Que dis-tu ?", 'Sonkortii waa dhammaaday, Awoowe',
          ['Sonkortii waa dhammaaday, Awoowe', 'Sonkor waa jirtaa, Awoowe', 'Sonkor ayaan rabaa, Awoowe', 'Waa sonkortayda, Awoowe'])),
    (10, pay(None, 'Lacag ma haysaa? Afartan.', 40, 'elder', 'Forty shillings.', "Quarante shillings.")),
    (13, put(None, 'Saabuunta kursiga hoostiisa dhig.', 'soap', 'bench', 'woman', [('soap', 'shelf'), ('soap', 'basket'), ('bread', 'bench')], 'Soap under the bench.', "Le savon sous le banc.")),
    (16, m(None, 'Closing time. Hodan: "Maanta wax badan baan iibiyay!" How was the day?', 'La fermeture. Hodan : « Maanta wax badan baan iibiyay ! » Comment était la journée ?', 'She sold a lot',
           ['She sold a lot', 'She bought a lot', 'She slept a lot', 'She sold nothing'], ['Elle a beaucoup vendu', 'Elle a beaucoup acheté', 'Elle a beaucoup dormi', "Elle n'a rien vendu"])),
], [B1, B2, B3, B4])

B7 = boss('so-k4b7-',
          m(None, 'The trader test. A customer: "Bariis ma jiraa?" There is none. Best answer?', "L'épreuve du commerçant. Un client : « Bariis ma jiraa ? » Il n'y en a pas. Meilleure réponse ?",
            'Maya, ma jiro. Berri soo noqo', ['Maya, ma jiro. Berri soo noqo', 'Haa, waa jiraa', 'Bariis ayaan rabaa', 'Waa bariiskayga'], talk=talk('elder', 'Bariis ma jiraa?', False)),
          m(None, 'Eedo Sahra: "Baayacmushtar wanaagsan baad tahay!" What does she say?', "Eedo Sahra : « Baayacmushtar wanaagsan baad tahay ! » Que dit-elle ?", 'You are a good trader!',
            ['You are a good trader!', 'You are late!', 'Go home!', 'Buy bread!'], ['Tu es un bon commerçant !', 'Tu es en retard !', 'Rentre !', 'Achète du pain !'],
            talk=talk('elder', 'Baayacmushtar wanaagsan baad tahay!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('so-k4b-1', 'Waan rabaa, ma rabo: I want, I do not want', 'Waan rabaa, ma rabo : je veux, je ne veux pas', B1),
      ('so-k4b-2', 'Lacag baan haystaa: having, buying, selling', "Lacag baan haystaa : avoir, acheter, vendre", B2),
      ('so-k4b-3', 'Waa jiraa, waa dhammaaday: there is, sold out', "Waa jiraa, waa dhammaaday : il y en a, épuisé", B3),
      ('so-k4b-4', 'Kayga, kaaga: mine and yours', 'Kayga, kaaga : à moi et à toi', B4),
      ('so-k4b-5', 'Revision: the wants chest', 'Révision : le coffre des envies', B5),
      ('so-k4b-6', 'A busy afternoon at the shop', 'Un après-midi chargé à la boutique', B6),
      ('so-k4b-7', 'The trader test', "L'épreuve du commerçant", B7)]

# ══ Section 3: describing things (Igbo: nnukwu / obere, ọhụrụ / ochie at the cloth stall, ọkụ / oyi, dear / cheap, heavy / light) ══
A = 'so-k4c1-'
C1 = topic(A, [
    ('Weyn', 'Big', 'Grand', '"Weyn" = big: "maro weyn" = a big cloth. Like colours, it comes after the thing.', "« Weyn » = grand : « maro weyn » = un grand tissu. Comme les couleurs, il vient après la chose."),
    ('Yar', 'Small', 'Petit', None, None),
    ('Maro', 'Cloth, wrap cloth', 'Tissu, pagne', None, None),
    ('Dhar', 'Clothes', 'Vêtements', None, None),
    ('Shaati', 'Shirt', 'Chemise', None, None),
    ('Koofiyad', 'Cap, hat', 'Bonnet, chapeau', '"Koofiyad" = the small embroidered cap many men wear.', "« Koofiyad » = le petit bonnet brodé que portent beaucoup d'hommes."),
], [
    (1, cloth(None, 'Marada weyn i sii.', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], '"Marada weyn" = the big cloth.', "« Marada weyn » = le grand tissu.")),
    (5, cloth(None, 'Koofiyadda yar ayaan rabaa.', 'okpu', 'ugo', ['akwa', 'uwe', 'shoes'], '"Koofiyadda yar" = the small cap.', "« Koofiyadda yar » = le petit bonnet.")),
    (9, m(None, 'Which word means clothes?', 'Quel mot veut dire vêtements ?', 'Dhar', ['Dhar', 'Saabuun', 'Rooti', 'Koob'])),
    (13, cloth(None, 'Shaatiga i sii.', 'uwe', 'elder', ['akwa', 'okpu', 'bag'], '"Shaati" = shirt.', "« Shaati » = chemise.")),
    (17, m(None, "Hodan's cloth is very big. Which word fits?", 'Le tissu de Hodan est très grand. Quel mot convient ?', 'Weyn',
           ['Weyn', 'Yar', 'Waa dhammaaday', 'Ma jiro'])),
])

A = 'so-k4c2-'
C2 = topic(A, [
    ('Cusub', 'New', 'Neuf', None, None),
    ('Duug', 'Old, worn', 'Vieux, usé', None, None),
    ('Kabo', 'Shoes, sandals', 'Chaussures, sandales', None, None),
    ('Masar', 'Headscarf', 'Foulard', None, None),
    ('Qurux badan', 'Very beautiful', 'Très beau', '"Qurux" = beauty, "badan" = a lot: very beautiful.', "« Qurux » = beauté, « badan » = beaucoup : très beau."),
    ('Eeg', 'Look', 'Regarde', None, None),
], [
    (1, cloth(None, 'Kabo cusub ayaan rabaa.', 'shoes', 'woman', ['akwa', 'ichafu', 'bag'], '"Kabo cusub" = new shoes.', "« Kabo cusub » = des chaussures neuves.")),
    (5, cloth(None, 'Masarka i sii.', 'ichafu', 'elder', ['okpu', 'uwe', 'shoes'], '"Masar" = headscarf.', "« Masar » = foulard.")),
    (9, m(None, '"Kabahaygu waa duug." What are her shoes like?', '« Kabahaygu waa duug. » Comment sont ses chaussures ?', 'Old', ['Old', 'New', 'Big', 'Red'],
          ['Vieilles', 'Neuves', 'Grandes', 'Rouges'])),
    (13, m(None, 'Hodan holds up a cloth: "Eeg! Qurux badan!" What does she say?', "Hodan montre un tissu : « Eeg ! Qurux badan ! » Que dit-elle ?", 'Look! It is beautiful!',
           ['Look! It is beautiful!', 'Look! It is old!', 'Buy it now!', 'It is finished!'], ["Regarde ! C'est beau !", "Regarde ! C'est vieux !", 'Achète-le !', "C'est fini !"],
           talk=talk('woman', 'Eeg! Qurux badan!', True))),
    (17, cloth(None, 'Lacagta qaado.', 'money', 'woman', ['akwa', 'uwe', 'shoes'], "Sold: take the money.", "Vendu : prends l'argent.")),
])

A = 'so-k4c3-'
C3 = topic(A, [
    ('Kulul', 'Hot', 'Chaud', '"Waa kulul" = it is hot: "cuntadu waa kulul" = the food is hot.', "« Waa kulul » = c'est chaud : « cuntadu waa kulul » = le repas est chaud."),
    ('Qabow', 'Cold', 'Froid', None, None),
    ('Maraq', 'Soup, sauce', 'Soupe, sauce', None, None),
    ('Hilib', 'Meat', 'Viande', None, None),
    ('Biyo qabow', 'Cold water', 'Eau froide', None, None),
    ('Kuleyl', 'Heat', 'La chaleur', None, None),
], [
    (1, m(None, 'Cabdi tastes the food too fast: "Waa kulul!" What happened?', 'Cabdi goûte le repas trop vite : « Waa kulul ! » Que se passe-t-il ?', 'It is hot',
          ['It is hot', 'It is cold', 'It is old', 'It is finished'], ["C'est chaud", "C'est froid", "C'est vieux", "C'est fini"], talk=talk('ugo', 'Waa kulul!', False))),
    (5, cook(None, 'Maraqu waa qabow. Xaabo i keen.', 'wood', 'woman', ['salt', 'water', 'plate'], 'The soup has gone cold ("waa qabow"): bring firewood to warm it.', "La soupe est froide (« waa qabow ») : apporte du bois pour la chauffer.")),
    (9, m(None, 'A hot day. What do you ask for?', 'Une journée chaude. Que demandes-tu ?', 'Biyo qabow', ['Biyo qabow', 'Maraq', 'Xaabo', 'Maro weyn'])),
    (13, cook(None, 'Bariiska iyo hilibka keen.', 'food', 'woman', ['plate', 'wood', 'pepper'], 'Bring the rice and meat.', "Apporte le riz et la viande.")),
    (17, ty(None, 'Say "cold".', "Dis « froid ».", 'Qabow')),
])

A = 'so-k4c4-'
C4 = topic(A, [
    ('Qaali', 'Expensive', 'Cher', None, None),
    ('Jaban', 'Cheap', 'Pas cher', None, None),
    ('Qiimaha ii dhim', 'Lower the price for me', 'Baisse-moi le prix', '"Qiimaha" = the price, "ii dhim" = reduce for me: what you say when you bargain.', "« Qiimaha » = le prix, « ii dhim » = baisse pour moi : ce qu'on dit en marchandant."),
    ('Culus', 'Heavy', 'Lourd', None, None),
    ('Fudud', 'Light', 'Léger', None, None),
    ('Qiimo', 'Price', 'Prix', None, None),
], [
    (1, m(None, 'The cloth is 50,000 shillings. Hodan gasps: "Waa qaali!" What does she mean?', "Le tissu coûte 50 000 shillings. Hodan s'exclame : « Waa qaali ! » Que veut-elle dire ?", 'It is expensive',
          ['It is expensive', 'It is cheap', 'It is heavy', 'It is beautiful'], ["C'est cher", "Ce n'est pas cher", "C'est lourd", "C'est beau"],
          talk=talk('woman', 'Waa qaali!', False))),
    (5, m(None, 'Hodan wants a lower price. What does she say?', 'Hodan veut un prix plus bas. Que dit-elle ?', 'Qiimaha ii dhim',
          ['Qiimaha ii dhim', 'Waa jaban', 'Haraaga i sii', 'Qurux badan'])),
    (9, m(None, 'Cabdi lifts the sack of rice: "Waa culus!" How is it?', 'Cabdi soulève le sac de riz : « Waa culus ! » Comment est-il ?', 'Heavy',
          ['Heavy', 'Light', 'Cheap', 'Cold'], ['Lourd', 'Léger', 'Pas cher', 'Froid'])),
    (13, cloth(None, 'Waa jaban! Marada i sii.', 'akwa', 'elder', ['uwe', 'okpu', 'shoes'], 'A cheap price: he buys the cloth.', "Un bon prix : il achète le tissu.")),
    (17, m(None, 'A feather is ... ?', 'Une plume est ... ?', 'Fudud', ['Fudud', 'Culus', 'Qaali', 'Kulul'])),
])

C5 = revision('so-k4c5-', [C1, C2, C3, C4])

C6 = day('so-k4c6-', [
    (1, cloth(None, 'Marada weyn i sii.', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], 'The big cloth.', "Le grand tissu.")),
    (4, m(None, 'Hodan: "Waa qaali. Qiimaha ii dhim!" What is she doing?', 'Hodan : « Waa qaali. Qiimaha ii dhim ! » Que fait-elle ?', 'Bargaining',
          ['Bargaining', 'Singing', 'Cooking', 'Sleeping'], ['Elle marchande', 'Elle chante', 'Elle cuisine', 'Elle dort'])),
    (7, cloth(None, 'Kabo cusub ayaan rabaa.', 'shoes', 'ugo', ['akwa', 'ichafu', 'bag'], 'New shoes.', "Des chaussures neuves.")),
    (10, cloth(None, 'Lacagta qaado.', 'money', 'woman', ['akwa', 'uwe', 'shoes'], 'Take the money.', "Prends l'argent.")),
    (13, cook(None, 'Biyo qabow keen, maanta waa kuleyl.', 'water', 'woman', ['wood', 'plate', 'sit'], 'A hot day ("maanta waa kuleyl"): bring cold water.', "Une journée chaude (« maanta waa kuleyl ») : apporte de l'eau froide.")),
    (16, m(None, 'The sack of rice "waa culus". Who helps Cabdi carry it?', 'Le sac de riz « waa culus ». Qui aide Cabdi à le porter ?', 'You',
           ['You', 'Nobody', 'The goat', 'The wind'], ['Toi', 'Personne', 'La chèvre', 'Le vent'])),
], [C1, C2, C3, C4])

C7 = boss('so-k4c7-',
          m(None, 'The describing test. A big, new, beautiful cloth. Which is right?', "L'épreuve des descriptions. Un grand tissu neuf et beau. Lequel est juste ?",
            'Maro weyn, cusub, qurux badan', ['Maro weyn, cusub, qurux badan', 'Maro yar, duug ah', 'Maro kulul', 'Maro dhammaaday'],
            talk=talk('woman', 'Eeg maradan!', True)),
          m(None, 'Eedo Sahra: "Wax walba waad sharxi kartaa!" What does she say?', "Eedo Sahra : « Wax walba waad sharxi kartaa ! » Que dit-elle ?", 'You can describe everything!',
            ['You can describe everything!', 'You are late!', 'Go home!', 'Buy the cloth!'], ['Tu sais tout décrire !', 'Tu es en retard !', 'Rentre !', 'Achète le tissu !'],
            ex='"Wax walba" = everything, "waad sharxi kartaa" = you can describe.', exf="« Wax walba » = tout, « waad sharxi kartaa » = tu sais décrire.", talk=talk('elder', 'Wax walba waad sharxi kartaa!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('so-k4c-1', 'Weyn, yar: big and small', 'Weyn, yar : grand et petit', C1),
      ('so-k4c-2', 'Cusub, duug: new and old at the cloth stall', 'Cusub, duug : neuf et vieux au stand de tissus', C2),
      ('so-k4c-3', 'Kulul, qabow: hot and cold', 'Kulul, qabow : chaud et froid', C3),
      ('so-k4c-4', 'Qaali, jaban: dear, cheap, heavy, light', 'Qaali, jaban : cher, pas cher, lourd, léger', C4),
      ('so-k4c-5', 'Revision: the describing chest', 'Révision : le coffre des descriptions', C5),
      ('so-k4c-6', 'Shopping at the cloth stall', 'Les courses au stand de tissus', C6),
      ('so-k4c-7', 'The describing test', "L'épreuve des descriptions", C7)]

if __name__ == '__main__':
    lk.write(START, END, 4, {1: S1, 2: S2, 3: S3})
