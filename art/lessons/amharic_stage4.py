"""Amharic stage 4, Weyzero Almaz's ሱቅ (shop): 3 sections x 7 lessons (12/18, notes/amharic-plan.md).
Mirrors IGBO / MOORE stage 4 lesson for lesson: buying + colours + prices + on / in / under; I want, I have (እፈልጋለሁ,
ገንዘብ አለኝ / የለኝም, ገዛ / ይሸጣል, አለ / የለም / አለቀ, የእኔ / የእርስዎ); describing at the cloth stall (ትልቅ / ትንሽ,
አዲስ / አሮጌ, ትኩስ / ቀዝቃዛ, ውድ / ርካሽ, ከባድ / ቀላል).
Colours come BEFORE the thing, like every Amharic adjective: ቀይ ብርጭቆ = a red glass. Place words come AFTER it:
ጠረጴዛው ላይ = on the table, በቅርጫቱ ውስጥ = in the basket, ከወንበሩ ስር = under the bench.
MONEY: birr (ብር); pay steps use 10-birr notes (unit 10), so the prices are ሃያ / ሰላሳ / አርባ / ሃምሳ ብር.
Meron helps out in Weyzero Almaz's shop. Commands to the learner use the polite form (ይስጡኝ, ያስቀምጡ).
Words checked with Downloads/Afroslang_tests/amharic_dict/amdict.py (notes/amharic-dictionary-check.md); native review.
Run AFTER amharic_stage3.py:  python art/lessons/amharic_stage4.py"""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('lk', HERE / 'amharic_kit.py')
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
spec3 = importlib.util.spec_from_file_location('l3', HERE / 'amharic_stage3.py')
l3 = importlib.util.module_from_spec(spec3); spec3.loader.exec_module(l3)
spec4 = importlib.util.spec_from_file_location('so4', HERE / 'somali_stage4.py')
so4 = importlib.util.module_from_spec(spec4); spec4.loader.exec_module(so4)
m, ty, talk, WHO = lk.m, lk.ty, lk.talk, lk.WHO
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
cook = l3.cook
for _f in (so4.shop, so4.put, so4.cloth):
    _f.__globals__.update(m=m, WHO=WHO)
shop, put, cloth = so4.shop, so4.put, so4.cloth
START, END = '  // >>> stage-4 (art/lessons/amharic_stage4.py)', '  // <<< stage-4'


def pay(i, line, amount, npc, ex, exf):
    """Pay in 10-birr notes."""
    opts = [str(v) for v in (20, 30, 40, 50)]
    assert str(amount) in opts, i
    return m(i, f'{WHO[npc]} brought things for the shop and says: "{line}" Pay in 10-birr notes.',
             f'{WHO[npc]} a livré la boutique et dit : « {line} » Paie en billets de 10 birr.',
             str(amount), opts, opts, str(amount), ex, exf,
             act={'scene': 'shop', 'line': line, 'npc': npc, 'count': 'money', 'unit': 10})


# ══ Section 1: buying, colours and prices ══
A = 'am-k4a1-'
A1 = topic(A, [
    ('ሳሙና', 'Soap', 'Savon', None, None),
    ('ዳቦ', 'Bread', 'Pain', '"ዳቦ" = bread; a big round festive loaf is also called ዳቦ.', "« ዳቦ » = pain ; le grand pain rond des fêtes s'appelle aussi ዳቦ."),
    ('እንቁላል', 'Egg', 'Œuf', None, None),
    ('ዘይት', 'Oil', 'Huile', None, None),
    ('ሩዝ', 'Rice', 'Riz', None, None),
    ('ስኳር', 'Sugar', 'Sucre', 'Sugar goes in the coffee (ቡና) at the ceremony.', "Le sucre va dans le café (ቡና) de la cérémonie."),
    ('ሱቅ', 'Shop', 'Boutique', None, None),
], [
    (1, shop(None, 'ሳሙና ይስጡኝ።', 'soap', 'woman', ['bread', 'eggs', 'oil'], '"ሳሙና" = soap, "ይስጡኝ" = give me.', "« ሳሙና » = savon, « ይስጡኝ » = donnez-moi.")),
    (4, shop(None, 'ዳቦ ይስጡኝ።', 'bread', 'ugo', ['soap', 'rice', 'sugar'], '"ዳቦ" = bread.', "« ዳቦ » = pain.")),
    (7, shop(None, 'እንቁላል እፈልጋለሁ።', 'eggs', 'elder', ['bread', 'oil', 'rice'], '"እንቁላል" = egg, "እፈልጋለሁ" = I want.', "« እንቁላል » = œuf, « እፈልጋለሁ » = je veux.")),
    (10, shop(None, 'ዘይት ይስጡኝ፣ ልጄ።', 'oil', 'elder', ['soap', 'eggs', 'sugar'], '"ዘይት" = oil.', "« ዘይት » = huile.")),
    (13, shop(None, 'ሩዝ አለ? ይስጡኝ።', 'rice', 'woman', ['bread', 'oil', 'sugar'], '"ሩዝ አለ?" = is there rice?', "« ሩዝ አለ ? » = il y a du riz ?")),
    (16, shop(None, 'ትንሽ ስኳር ይስጡኝ።', 'sugar', 'ugo', ['soap', 'eggs', 'rice'], '"ትንሽ" = a little, "ስኳር" = sugar.', "« ትንሽ » = un peu, « ስኳር » = sucre.")),
    (19, m(None, 'Weyzero Almaz says "አመሰግናለሁ፣ ረዳኸኝ!" to Dawit. What did he do?', 'Weyzero Almaz dit « አመሰግናለሁ፣ ረዳኸኝ ! » à Dawit. Qu\'a-t-il fait ?', 'He helped her',
           ['He helped her', 'He cooked', 'He sang', 'He went home'], ["Il l'a aidée", 'Il a cuisiné', 'Il a chanté', 'Il est rentré'],
           ex='"ረዳ" = help; "ረዳኸኝ" = you helped me (to a boy).', exf="« ረዳ » = aider ; « ረዳኸኝ » = tu m'as aidée (à un garçon).")),
])

A = 'am-k4a2-'
A2 = topic(A, [
    ('ቀይ', 'Red', 'Rouge', 'The colour comes BEFORE the thing: "ቀይ ብርጭቆ" = a red glass.', "La couleur vient AVANT la chose : « ቀይ ብርጭቆ » = un verre rouge."),
    ('ነጭ', 'White', 'Blanc', None, None),
    ('ጥቁር', 'Black', 'Noir', None, None),
    ('ቢጫ', 'Yellow', 'Jaune', None, None),
    ('አረንጓዴ', 'Green', 'Vert', None, None),
    ('ብርጭቆ', 'Glass, cup', 'Verre', None, None),
], [
    (1, shop(None, 'ቀይ ብርጭቆ ይስጡኝ።', 'cup_red', 'woman', ['cup_white', 'cup_black', 'cup_yellow'], '"ቀይ ብርጭቆ" = a red glass: the colour comes first.',
             "« ቀይ ብርጭቆ » = un verre rouge : la couleur vient d'abord.")),
    (4, shop(None, 'ነጭ ብርጭቆ እፈልጋለሁ።', 'cup_white', 'elder', ['cup_red', 'cup_black', 'cup_yellow'], '"ነጭ" = white.', "« ነጭ » = blanc.")),
    (7, shop(None, 'ጥቁር ብርጭቆ ይስጡኝ።', 'cup_black', 'ugo', ['cup_red', 'cup_white', 'cup_yellow'], '"ጥቁር" = black.', "« ጥቁር » = noir.")),
    (10, shop(None, 'ቢጫ ብርጭቆ ይስጡኝ።', 'cup_yellow', 'woman', ['cup_red', 'cup_white', 'cup_black'], '"ቢጫ" = yellow.', "« ቢጫ » = jaune.")),
    (13, m(None, "Ethiopia's flag is green, yellow and red, with a blue disc and a star. Which word is yellow?",
           "Le drapeau de l'Éthiopie est vert, jaune et rouge, avec un disque bleu et une étoile. Quel mot veut dire jaune ?", 'ቢጫ',
           ['ቢጫ', 'ቀይ', 'አረንጓዴ', 'ጥቁር'], ex='"ሰንደቅ ዓላማ" = the flag: አረንጓዴ (green), ቢጫ (yellow), ቀይ (red), and a ሰማያዊ (blue) disc.',
           exf="« ሰንደቅ ዓላማ » = le drapeau : አረንጓዴ (vert), ቢጫ (jaune), ቀይ (rouge) et un disque ሰማያዊ (bleu).")),
    (16, shop(None, 'ቀይ ብርጭቆ፣ ነጭ አይደለም።', 'cup_red', 'elder', ['cup_white', 'cup_black', 'cup_yellow'], '"አይደለም" = it is not: the red one, not the white one.',
              "« አይደለም » = ce n'est pas : le rouge, pas le blanc.")),
])

A = 'am-k4a3-'
A3 = topic(A, [
    ('ብር', 'Birr (money)', 'Birr (argent)', '"ብር" = the birr, Ethiopia\'s money; the word also means silver.', "« ብር » = le birr, la monnaie éthiopienne ; le mot veut aussi dire argent (métal)."),
    ('ሰላሳ', 'Thirty', 'Trente', None, None),
    ('አርባ', 'Forty', 'Quarante', None, None),
    ('ሃምሳ', 'Fifty', 'Cinquante', None, None),
    ('ይክፈሉ', 'Pay (polite)', 'Payez', None, None),
    ('መልስ', 'Change, answer', 'La monnaie, réponse', '"መልስ" = answer, and the change you get back.', "« መልስ » = réponse, et la monnaie qu'on vous rend."),
], [
    (2, pay(None, 'ሃያ ብር።', 20, 'elder', '"ሃያ ብር" = twenty birr: two 10-birr notes.', "« ሃያ ብር » = vingt birr : deux billets de 10.")),
    (6, pay(None, 'ሰላሳ ብር ይክፈሉ።', 30, 'woman', '"ሰላሳ" = thirty, "ይክፈሉ" = pay.', "« ሰላሳ » = trente, « ይክፈሉ » = payez.")),
    (10, pay(None, 'ሁሉም አርባ ብር።', 40, 'ugo', '"ሁሉም" = all of it: forty birr.', "« ሁሉም » = le tout : quarante birr.")),
    (14, pay(None, 'ሃምሳ ብር።', 50, 'elder', '"ሃምሳ" = fifty.', "« ሃምሳ » = cinquante.")),
    (17, m(None, 'You paid too much. What do you ask for?', 'Tu as trop payé. Que demandes-tu ?', 'መልሱን ይስጡኝ',
           ['መልሱን ይስጡኝ', 'ሳሙና ይስጡኝ', 'ይክፈሉ', 'ዋጋው ስንት ነው?'], ex='"መልሱን" = the change.', exf="« መልሱን » = la monnaie.")),
])

A = 'am-k4a4-'
A4 = topic(A, [
    ('ያስቀምጡ', 'Put (polite)', 'Posez', None, None),
    ('ላይ', 'On', 'Sur', '"ጠረጴዛው ላይ" = on the table: the place word comes AFTER the thing.', "« ጠረጴዛው ላይ » = sur la table : le mot de lieu vient APRÈS la chose."),
    ('ውስጥ', 'In, inside', 'Dans', '"በቅርጫቱ ውስጥ" = in the basket.', "« በቅርጫቱ ውስጥ » = dans le panier."),
    ('ስር', 'Under', 'Sous', '"ከወንበሩ ስር" = under the bench.', "« ከወንበሩ ስር » = sous le banc."),
    ('ወንበር', 'Chair, bench', 'Chaise, banc', None, None),
    ('ጠረጴዛ', 'Table', 'Table', None, None),
], [
    (2, put(None, 'ሳሙናውን ጠረጴዛው ላይ ያስቀምጡ።', 'soap', 'shelf', 'woman', [('soap', 'basket'), ('bread', 'shelf'), ('soap', 'bench')],
            '"ጠረጴዛው ላይ" = on the table.', "« ጠረጴዛው ላይ » = sur la table.")),
    (6, put(None, 'ዳቦውን በቅርጫቱ ውስጥ ያስቀምጡ።', 'bread', 'basket', 'woman', [('bread', 'shelf'), ('eggs', 'basket'), ('bread', 'bench')],
            '"በቅርጫቱ ውስጥ" = in the basket.', "« በቅርጫቱ ውስጥ » = dans le panier.")),
    (10, put(None, 'ዘይቱን ከወንበሩ ስር ያስቀምጡ።', 'oil', 'bench', 'elder', [('oil', 'shelf'), ('oil', 'basket'), ('rice', 'bench')],
             '"ከወንበሩ ስር" = under the bench.', "« ከወንበሩ ስር » = sous le banc.")),
    (14, put(None, 'እንቁላሉን ጠረጴዛው ላይ ያስቀምጡ፣ ቀስ ብለው!', 'eggs', 'shelf', 'ugo', [('eggs', 'basket'), ('sugar', 'shelf'), ('eggs', 'bench')],
             'The eggs on the table: slowly ("ቀስ ብለው")!', "Les œufs sur la table : doucement (« ቀስ ብለው ») !")),
    (18, put(None, 'ስኳሩን በቅርጫቱ ውስጥ ያስቀምጡ።', 'sugar', 'basket', 'woman', [('sugar', 'shelf'), ('soap', 'basket'), ('sugar', 'bench')],
             'Sugar in the basket.', "Le sucre dans le panier.")),
])

A5 = revision('am-k4a5-', [A1, A2, A3, A4])

A6 = day('am-k4a6-', [
    (1, m(None, 'Meron opens Weyzero Almaz\'s shop: "እንደምን አደሩ! ይርዱኝ።" What does she want?', "Meron ouvre la boutique de Weyzero Almaz : « እንደምን አደሩ ! ይርዱኝ። » Que veut-elle ?", 'Help',
          ['Help', 'Money', 'Water', 'A song'], ["De l'aide", "De l'argent", "De l'eau", 'Une chanson'], talk=talk('woman', 'እንደምን አደሩ! ይርዱኝ።', True))),
    (4, shop(None, 'ዳቦ እና እንቁላል… መጀመሪያ ዳቦ።', 'bread', 'ugo', ['eggs', 'soap', 'oil'], 'Bread first ("መጀመሪያ" = first).', "Le pain d'abord (« መጀመሪያ » = d'abord).")),
    (7, shop(None, 'ቢጫ ብርጭቆ።', 'cup_yellow', 'elder', ['cup_red', 'cup_white', 'cup_black'], 'The yellow glass.', "Le verre jaune.")),
    (10, put(None, 'ሩዙን በቅርጫቱ ውስጥ ያስቀምጡ።', 'rice', 'basket', 'woman', [('rice', 'shelf'), ('soap', 'basket'), ('rice', 'bench')], 'Rice in the basket.', "Le riz dans le panier.")),
    (13, pay(None, 'ሰላሳ ብር።', 30, 'elder', '30 birr for the delivery.', "30 birr pour la livraison.")),
    (16, shop(None, 'ዘይት ይስጡኝ።', 'oil', 'woman', ['soap', 'eggs', 'sugar'], 'Oil for the cooking.', "De l'huile pour la cuisine.")),
    (19, cook(None, 'ምግቡን ያምጡ፣ ይምጡ ይብሉ!', 'food', 'woman', ['plate', 'wood', 'pepper'], 'Lunch at the shop: bring the food and eat.', "Le déjeuner à la boutique : apporte le repas et mange.")),
], [A1, A2, A3, A4])

A7 = boss('am-k4a7-',
          m(None, 'The shop test. A woman wants the white glass and some soap. What does she say?', "L'épreuve de la boutique. Une femme veut le verre blanc et du savon. Que dit-elle ?",
            'ነጭ ብርጭቆ እና ሳሙና ይስጡኝ', ['ነጭ ብርጭቆ እና ሳሙና ይስጡኝ', 'ጥቁር ብርጭቆ እና ዳቦ ይስጡኝ', 'ሩዝ እና ዘይት ይስጡኝ', 'እንቁላል ይስጡኝ'],
            ex='"እና" between two things = and: ነጭ ብርጭቆ እና ሳሙና.', exf="« እና » entre deux choses = et : ነጭ ብርጭቆ እና ሳሙና.", talk=talk('woman', 'እንደምን ዋሉ…', False)),
          m(None, 'Weyzero Almaz: "ጎበዝ ነጋዴ ነዎት!" What does she say?', "Weyzero Almaz : « ጎበዝ ነጋዴ ነዎት ! » Que dit-elle ?", 'You are a good trader!',
            ['You are a good trader!', 'You are late!', 'Go home!', 'Buy bread!'], ['Tu es un bon commerçant !', 'Tu es en retard !', 'Rentre !', 'Achète du pain !'],
            ex='"ነጋዴ" = a trader, "ጎበዝ" = clever, good: your title for this stage!', exf="« ነጋዴ » = un commerçant, « ጎበዝ » = doué : ton titre !",
            talk=talk('woman', 'በጣም ጥሩ! ጎበዝ ነጋዴ ነዎት!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('am-k4a-1', "Weyzero Almaz's shop: what is for sale", 'La boutique de Weyzero Almaz : ce qui est à vendre', A1),
      ('am-k4a-2', 'ቀይ, ነጭ, ጥቁር: colours', 'ቀይ, ነጭ, ጥቁር : les couleurs', A2),
      ('am-k4a-3', 'ብር: paying in birr', 'ብር : payer en birr', A3),
      ('am-k4a-4', 'ላይ, ውስጥ, ስር: on, in, under', 'ላይ, ውስጥ, ስር : sur, dans, sous', A4),
      ('am-k4a-5', 'Revision: the shop chest', 'Révision : le coffre de la boutique', A5),
      ('am-k4a-6', 'A day at the shop', 'Une journée à la boutique', A6),
      ('am-k4a-7', 'The shop test', "L'épreuve de la boutique", A7)]

# ══ Section 2: I want, I have ══
A = 'am-k4b1-'
B1 = topic(A, [
    ('እፈልጋለሁ', 'I want', 'Je veux', None, None),
    ('አልፈልግም', "I don't want", 'Je ne veux pas', '"አል-…-ም" around a verb = not: እፈልጋለሁ (I want), አልፈልግም (I do not want).', "« አል-…-ም » autour d'un verbe = ne … pas : እፈልጋለሁ (je veux), አልፈልግም (je ne veux pas)."),
    ('ምን ይፈልጋሉ?', 'What do you want? (polite)', 'Que voulez-vous ?', '"ምን" = what, "ይፈልጋሉ" = you want (polite).', "« ምን » = quoi, « ይፈልጋሉ » = vous voulez."),
    ('ይጨምሩ', 'Add (more)', 'Ajoutez', None, None),
    ('ትንሽ', 'A little', 'Un peu', None, None),
    ('ብዙ', 'A lot, many', 'Beaucoup', None, None),
], [
    (1, m(None, 'Meron asks a customer "ምን ይፈልጋሉ?" What does she ask?', 'Meron demande à un client « ምን ይፈልጋሉ ? » Que demande-t-elle ?', 'What do you want?',
          ['What do you want?', 'Where do you live?', 'How old are you?', 'Who are you?'], ['Que voulez-vous ?', 'Où habitez-vous ?', 'Quel âge avez-vous ?', 'Qui êtes-vous ?'],
          talk=talk('woman', 'ምን ይፈልጋሉ?', False, 'ዳቦ እፈልጋለሁ!'))),
    (5, shop(None, 'ትንሽ ስኳር እፈልጋለሁ።', 'sugar', 'ugo', ['soap', 'eggs', 'rice'], '"ትንሽ" = a little.', "« ትንሽ » = un peu.")),
    (9, m(None, 'You are offered very hot ቃሪያ, but you do not want it. What do you say?', "On te propose du ቃሪያ très fort, mais tu n'en veux pas. Que dis-tu ?", 'አይ፣ አመሰግናለሁ',
          ['አይ፣ አመሰግናለሁ', 'አዎ፣ እፈልጋለሁ', 'ይጨምሩ', 'ይቅርታ'], ex='"አይ" = no; add "አመሰግናለሁ" to be kind.', exf="« አይ » = non ; ajoute « አመሰግናለሁ » pour être gentil.")),
    (13, shop(None, 'ብዙ እንቁላል እፈልጋለሁ!', 'eggs', 'elder', ['bread', 'oil', 'rice'], '"ብዙ" = a lot.', "« ብዙ » = beaucoup.")),
    (17, ty(None, 'Say you want rice.', 'Dis que tu veux du riz.', 'ሩዝ እፈልጋለሁ')),
])

A = 'am-k4b2-'
B2 = topic(A, [
    ('ገንዘብ አለኝ', 'I have money', "J'ai de l'argent", '"አለኝ" = I have (word for word: there is to me).', "« አለኝ » = j'ai (mot à mot : il y a à moi)."),
    ('ገንዘብ የለኝም', "I don't have money", "Je n'ai pas d'argent", '"የለኝም" = I do not have.', "« የለኝም » = je n'ai pas."),
    ('ገዛ', 'Buy, he bought', 'Acheter, il a acheté', None, None),
    ('ነጋዴ', 'Trader, merchant', 'Commerçant', None, None),
    ('ይሸጣል', 'He sells', 'Il vend', None, None),
    ('ይገዛል', 'He buys', 'Il achète', None, None),
], [
    (1, m(None, 'Dawit wants bread but says "ገንዘብ የለኝም።" What is his problem?', 'Dawit veut du pain mais dit « ገንዘብ የለኝም። » Quel est son problème ?', 'He has no money',
          ['He has no money', 'He is not hungry', 'He is lost', 'He is tired'], ["Il n'a pas d'argent", "Il n'a pas faim", 'Il est perdu', 'Il est fatigué'],
          talk=talk('ugo', 'ገንዘብ የለኝም…', False))),
    (5, m(None, 'Which word means "he sells"?', 'Quel mot veut dire « il vend » ?', 'ይሸጣል', ['ይሸጣል', 'ይገዛል', 'ይክፈሉ', 'ያስቀምጡ'])),
    (9, m(None, '"ወይዘሮ አልማዝ ዳቦ ይሸጣሉ።" What does she do?', '« ወይዘሮ አልማዝ ዳቦ ይሸጣሉ። » Que fait-elle ?', 'She sells bread',
          ['She sells bread', 'She buys bread', 'She eats bread', 'She bakes bread'], ['Elle vend du pain', 'Elle achète du pain', 'Elle mange du pain', 'Elle fait du pain'],
          ex='"ይሸጣሉ" = she sells, the polite form for an older woman ("ይሸጣል" for a man).', exf="« ይሸጣሉ » = elle vend, forme polie pour une femme plus âgée.")),
    (13, pay(None, 'ገንዘብ አለዎት? ሃያ ብር።', 20, 'woman', '"ገንዘብ አለዎት?" = do you have money? Twenty birr.', "« ገንዘብ አለዎት ? » = vous avez de l'argent ? Vingt birr.")),
    (17, ty(None, 'Say you have money.', "Dis que tu as de l'argent.", 'ገንዘብ አለኝ')),
])

A = 'am-k4b3-'
B3 = topic(A, [
    ('አለ', 'There is (some)', 'Il y en a', None, None),
    ('የለም', 'There is none, no', "Il n'y en a pas, non", None, None),
    ('አለቀ', 'It is finished, sold out', "C'est fini, épuisé", None, None),
    ('ነገ ይምጡ', 'Come tomorrow', 'Venez demain', None, None),
    ('ነገ', 'Tomorrow', 'Demain', None, None),
    ('ዛሬ', 'Today', "Aujourd'hui", None, None),
], [
    (1, m(None, 'Gash Tesfaye asks "እንቁላል አለ?" There are eggs. What do you answer?', 'Gash Tesfaye demande « እንቁላል አለ ? » Il y a des œufs. Que réponds-tu ?', 'አዎ፣ አለ',
          ['አዎ፣ አለ', 'አይ፣ የለም', 'አለቀ', 'አይ፣ አመሰግናለሁ'], talk=talk('elder', 'እንቁላል አለ?', False))),
    (5, m(None, 'All the bread is sold. What does Meron say?', 'Tout le pain est vendu. Que dit Meron ?', 'ዳቦ አለቀ',
          ['ዳቦ አለቀ', 'ዳቦ አለ', 'ዳቦ እፈልጋለሁ', 'ዳቦ ይገዛል'])),
    (9, m(None, '"ሩዝ የለም። ነገ ይምጡ።" What should the customer do?', '« ሩዝ የለም። ነገ ይምጡ። » Que doit faire le client ?', 'Come back tomorrow',
          ['Come back tomorrow', 'Pay now', 'Take the rice', 'Sit down'], ['Revenir demain', 'Payer maintenant', 'Prendre le riz', "S'asseoir"])),
    (13, shop(None, 'ሳሙና አለ? አንድ ይስጡኝ።', 'soap', 'woman', ['bread', 'eggs', 'oil'], 'There is soap: give her one ("አንድ" = one).', "Il y a du savon : donne-lui en un (« አንድ » = un).")),
    (17, ty(None, 'Say "it is sold out".', "Dis « c'est épuisé ».", 'አለቀ')),
])

A = 'am-k4b4-'
B4 = topic(A, [
    ('የእኔ', 'Mine', 'À moi', '"የ-" = of: የእኔ = of me, mine; የእርስዎ = yours (polite).', "« የ- » = de : የእኔ = de moi, à moi ; የእርስዎ = à vous."),
    ('የእርስዎ', 'Yours (polite)', 'À vous', None, None),
    ('ይህ የማን ነው?', 'Whose is this?', "C'est à qui ?", '"ይህ" = this, "የማን" = whose, "ነው" = is.', "« ይህ » = ceci, « የማን » = à qui, « ነው » = est."),
    ('ይህ', 'This', 'Ceci', None, None),
    ('ቦርሳዬ', 'My bag', 'Mon sac', '"-ዬ" at the end = my: ቦርሳ (bag), ቦርሳዬ (my bag).', "« -ዬ » à la fin = mon : ቦርሳ (sac), ቦርሳዬ (mon sac)."),
    ('ቦርሳዬ ነው', 'It is my bag', "C'est mon sac", None, None),
], [
    (1, m(None, 'A bag is left in the shop. Meron asks "ይህ የማን ነው?" What does she ask?', 'Un sac est oublié à la boutique. Meron demande « ይህ የማን ነው ? » Que demande-t-elle ?', 'Whose is this?',
          ['Whose is this?', 'What is this?', 'How much is this?', 'Where is this?'], ['À qui est-ce ?', "Qu'est-ce que c'est ?", 'Combien ça coûte ?', 'Où est-ce ?'],
          talk=talk('woman', 'ይህ የማን ነው?', False, 'ቦርሳዬ ነው!'))),
    (5, m(None, 'The bag is yours. What do you say?', 'Le sac est à toi. Que dis-tu ?', 'ቦርሳዬ ነው', ['ቦርሳዬ ነው', 'የእርስዎ ነው', 'አለቀ', 'አይ፣ አመሰግናለሁ'])),
    (9, shop(None, 'ቀይ ብርጭቆ የእኔ ነው። ይስጡኝ።', 'cup_red', 'ugo', ['cup_white', 'cup_black', 'cup_yellow'], '"የእኔ ነው" = it is mine: the red glass.', "« የእኔ ነው » = c'est à moi : le verre rouge.")),
    (13, m(None, '"ዳቦው የእርስዎ ነው።" Whose bread?', '« ዳቦው የእርስዎ ነው። » À qui est le pain ?', 'Yours', ['Yours', 'Mine', "Nobody's", "Gash Tesfaye's"], ['À vous', 'À moi', 'À personne', 'À Gash Tesfaye'])),
    (17, ty(None, 'Say "it is my bag".', "Dis « c'est mon sac ».", 'ቦርሳዬ ነው')),
])

B5 = revision('am-k4b5-', [B1, B2, B3, B4])

B6 = day('am-k4b6-', [
    (1, m(None, 'A child comes in: "ዳቦ እፈልጋለሁ፣ ግን ገንዘብ የለኝም።" What does it mean?', 'Un enfant entre : « ዳቦ እፈልጋለሁ፣ ግን ገንዘብ የለኝም። » Que veut-il dire ?',
          'I want bread, but I have no money', ['I want bread, but I have no money', 'I have bread and money', 'I sell bread', 'I do not want bread'],
          ["Je veux du pain, mais je n'ai pas d'argent", "J'ai du pain et de l'argent", 'Je vends du pain', 'Je ne veux pas de pain'],
          ex='"ግን" = but.', exf="« ግን » = mais.")),
    (4, shop(None, 'ዳቦውን ይስጡት፣ ስጦታ ነው።', 'bread', 'woman', ['soap', 'eggs', 'oil'], 'Meron gives it as a gift ("ስጦታ ነው" = it is a gift): hand him the bread.', "Meron l'offre (« ስጦታ ነው » = c'est un cadeau) : donne-lui le pain.")),
    (7, m(None, 'Gash Tesfaye asks for sugar. It is sold out. What do you say?', "Gash Tesfaye demande du sucre. Il n'y en a plus. Que dis-tu ?", 'ስኳር አለቀ፣ ጋሽ',
          ['ስኳር አለቀ፣ ጋሽ', 'ስኳር አለ፣ ጋሽ', 'ስኳር እፈልጋለሁ፣ ጋሽ', 'የእኔ ስኳር ነው፣ ጋሽ'])),
    (10, pay(None, 'ገንዘብ አለዎት? አርባ ብር።', 40, 'elder', '40 birr.', "40 birr.")),
    (13, put(None, 'ሳሙናውን ከወንበሩ ስር ያስቀምጡ።', 'soap', 'bench', 'woman', [('soap', 'shelf'), ('soap', 'basket'), ('bread', 'bench')], 'Soap under the bench.', "Le savon sous le banc.")),
    (16, m(None, 'Closing time. Meron: "ዛሬ ብዙ ሸጥኩ!" How was the day?', 'La fermeture. Meron : « ዛሬ ብዙ ሸጥኩ ! » Comment était la journée ?', 'She sold a lot',
           ['She sold a lot', 'She bought a lot', 'She slept a lot', 'She sold nothing'], ['Elle a beaucoup vendu', 'Elle a beaucoup acheté', 'Elle a beaucoup dormi', "Elle n'a rien vendu"])),
], [B1, B2, B3, B4])

B7 = boss('am-k4b7-',
          m(None, 'The trader test. A customer: "ሩዝ አለ?" There is none. Best answer?', "L'épreuve du commerçant. Un client : « ሩዝ አለ ? » Il n'y en a pas. Meilleure réponse ?",
            'አይ፣ የለም። ነገ ይምጡ', ['አይ፣ የለም። ነገ ይምጡ', 'አዎ፣ አለ', 'ሩዝ እፈልጋለሁ', 'የእኔ ሩዝ ነው'], talk=talk('elder', 'ሩዝ አለ?', False)),
          m(None, 'Weyzero Almaz: "መሸጥ ያውቃሉ!" What does she say?', "Weyzero Almaz : « መሸጥ ያውቃሉ ! » Que dit-elle ?", 'You know how to sell!',
            ['You know how to sell!', 'You are late!', 'Go home!', 'Buy bread!'], ['Tu sais vendre !', 'Tu es en retard !', 'Rentre !', 'Achète du pain !'],
            ex='"መሸጥ" = to sell, "ያውቃሉ" = you know.', exf="« መሸጥ » = vendre, « ያውቃሉ » = vous savez.", talk=talk('woman', 'መሸጥ ያውቃሉ!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('am-k4b-1', 'እፈልጋለሁ: I want', 'እፈልጋለሁ : je veux', B1),
      ('am-k4b-2', 'ገንዘብ አለኝ: having, buying, selling', "ገንዘብ አለኝ : avoir, acheter, vendre", B2),
      ('am-k4b-3', 'አለ, አለቀ: there is, sold out', "አለ, አለቀ : il y en a, épuisé", B3),
      ('am-k4b-4', 'የእኔ, የእርስዎ: mine and yours', 'የእኔ, የእርስዎ : à moi et à vous', B4),
      ('am-k4b-5', 'Revision: the wants chest', 'Révision : le coffre des envies', B5),
      ('am-k4b-6', 'A busy afternoon at the shop', 'Un après-midi chargé à la boutique', B6),
      ('am-k4b-7', 'The trader test', "L'épreuve du commerçant", B7)]

# ══ Section 3: describing things ══
A = 'am-k4c1-'
C1 = topic(A, [
    ('ትልቅ', 'Big', 'Grand', None, None),
    ('ትንሽ', 'Small, a little', 'Petit, un peu', None, None),
    ('ጨርቅ', 'Cloth', 'Tissu', '"ጨርቅ" = cloth; Ethiopian white cotton is woven on the loom by the ሸማኔ (weaver).', "« ጨርቅ » = tissu ; le coton blanc éthiopien est tissé au métier."),
    ('ልብስ', 'Clothes', 'Vêtements', None, None),
    ('ሸሚዝ', 'Shirt', 'Chemise', None, None),
    ('ኮፍያ', 'Cap, hat', 'Bonnet, chapeau', None, None),
], [
    (1, cloth(None, 'ትልቁን ጨርቅ ይስጡኝ።', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], '"ትልቁን" = the big one: the big cloth.', "« ትልቁን » = le grand : le grand tissu.")),
    (5, cloth(None, 'ትንሽ ኮፍያ እፈልጋለሁ።', 'okpu', 'ugo', ['akwa', 'uwe', 'shoes'], '"ኮፍያ" = cap, "ትንሽ" = small.', "« ኮፍያ » = bonnet, « ትንሽ » = petit.")),
    (9, m(None, 'Which word means clothes?', 'Quel mot veut dire vêtements ?', 'ልብስ', ['ልብስ', 'ሳሙና', 'ዳቦ', 'ብርጭቆ'])),
    (13, cloth(None, 'ሸሚዙን ይስጡኝ።', 'uwe', 'elder', ['akwa', 'okpu', 'bag'], '"ሸሚዝ" = shirt.', "« ሸሚዝ » = chemise.")),
    (17, m(None, "Meron's cloth is very big. Which word fits?", 'Le tissu de Meron est très grand. Quel mot convient ?', 'ትልቅ',
           ['ትልቅ', 'ትንሽ', 'አለቀ', 'የለም'])),
])

A = 'am-k4c2-'
C2 = topic(A, [
    ('አዲስ', 'New', 'Neuf', '"አዲስ" = new: አዲስ አበባ, the capital, is "new flower".', "« አዲስ » = neuf : አዲስ አበባ, la capitale, c'est « nouvelle fleur »."),
    ('አሮጌ', 'Old (things)', 'Vieux (choses)', None, None),
    ('ጫማ', 'Shoes', 'Chaussures', None, None),
    ('ነጠላ', 'Netela (white shawl)', 'Netela (châle blanc)', '"ነጠላ" = the thin white cotton shawl worn over the head and shoulders.', "« ነጠላ » = le fin châle de coton blanc porté sur la tête et les épaules."),
    ('ቆንጆ ነው', 'It is beautiful', "C'est beau", None, None),
    ('ይመልከቱ', 'Look (polite)', 'Regardez', None, None),
], [
    (1, cloth(None, 'አዲስ ጫማ እፈልጋለሁ።', 'shoes', 'woman', ['akwa', 'ichafu', 'bag'], '"ጫማ" = shoes, "አዲስ" = new.', "« ጫማ » = chaussures, « አዲስ » = neuves.")),
    (5, cloth(None, 'ነጠላውን ይስጡኝ።', 'ichafu', 'elder', ['okpu', 'uwe', 'shoes'], '"ነጠላ" = the white shawl.', "« ነጠላ » = le châle blanc.")),
    (9, m(None, '"ጫማዬ አሮጌ ነው።" What are her shoes like?', '« ጫማዬ አሮጌ ነው። » Comment sont ses chaussures ?', 'Old', ['Old', 'New', 'Big', 'Red'],
          ['Vieilles', 'Neuves', 'Grandes', 'Rouges'], ex='"ጫማዬ" = my shoes, "አሮጌ" = old.', exf="« ጫማዬ » = mes chaussures, « አሮጌ » = vieilles.")),
    (13, m(None, 'Meron holds up a netela: "ይመልከቱ! ቆንጆ ነው!" What does she say?', "Meron montre un netela : « ይመልከቱ ! ቆንጆ ነው ! » Que dit-elle ?", 'Look! It is beautiful!',
           ['Look! It is beautiful!', 'Look! It is old!', 'Buy it now!', 'It is finished!'], ["Regardez ! C'est beau !", "Regardez ! C'est vieux !", 'Achetez-le !', "C'est fini !"],
           talk=talk('woman', 'ይመልከቱ! ቆንጆ ነው!', True))),
    (17, cloth(None, 'ገንዘቡን ይውሰዱ።', 'money', 'woman', ['akwa', 'uwe', 'shoes'], "Sold: take the money.", "Vendu : prends l'argent.")),
])

A = 'am-k4c3-'
C3 = topic(A, [
    ('ትኩስ', 'Hot (food), fresh', 'Chaud (plat), frais', '"ትኩስ" = hot from the fire, or fresh: ትኩስ ቡና = hot coffee.', "« ትኩስ » = chaud du feu, ou frais : ትኩስ ቡና = café chaud."),
    ('ቀዝቃዛ', 'Cold, cool', 'Froid, frais', None, None),
    ('ወጥ', 'Wat (stew)', 'Wat (ragoût)', None, None),
    ('ሥጋ', 'Meat', 'Viande', None, None),
    ('ቀዝቃዛ ውሃ', 'Cold water', 'Eau fraîche', None, None),
    ('ሞቃት ነው', 'It is hot (weather)', 'Il fait chaud', None, None),
], [
    (1, m(None, 'Dawit tastes the wat too fast: "ትኩስ ነው!" What happened?', 'Dawit goûte le wat trop vite : « ትኩስ ነው ! » Que se passe-t-il ?', 'It is hot',
          ['It is hot', 'It is cold', 'It is old', 'It is finished'], ["C'est chaud", "C'est froid", "C'est vieux", "C'est fini"], talk=talk('ugo', 'ትኩስ ነው!', False))),
    (5, cook(None, 'ወጡ ቀዘቀዘ። እንጨት ያምጡ።', 'wood', 'woman', ['salt', 'water', 'plate'], 'The wat has gone cold ("ቀዘቀዘ"): bring firewood to warm it.', "Le wat a refroidi (« ቀዘቀዘ ») : apporte du bois pour le réchauffer.")),
    (9, m(None, 'A hot day. What do you ask for?', 'Une journée chaude. Que demandes-tu ?', 'ቀዝቃዛ ውሃ', ['ቀዝቃዛ ውሃ', 'ወጥ', 'እንጨት', 'ጨርቅ'])),
    (13, cook(None, 'ምግቡን ያምጡ፣ ወጡ እና ሥጋው።', 'food', 'woman', ['plate', 'wood', 'pepper'], 'Bring the food: the wat and the meat.', "Apporte le repas : le wat et la viande.")),
    (17, ty(None, 'Say "cold, cool".', "Dis « froid, frais ».", 'ቀዝቃዛ')),
])

A = 'am-k4c4-'
C4 = topic(A, [
    ('ውድ ነው', 'It is expensive', "C'est cher", '"ውድ" = dear: expensive, and also beloved.', "« ውድ » = cher : coûteux, et aussi bien-aimé."),
    ('ርካሽ ነው', 'It is cheap', "C'est bon marché", None, None),
    ('ትንሽ ይቀንሱ', 'Lower it a little', 'Baissez un peu', '"ይቀንሱ" = reduce, lower (polite): what you say when you bargain.', "« ይቀንሱ » = réduisez (poli) : ce qu'on dit en marchandant."),
    ('ከባድ', 'Heavy, hard', 'Lourd, difficile', None, None),
    ('ቀላል', 'Light, easy', 'Léger, facile', None, None),
    ('ዋጋ', 'Price', 'Prix', None, None),
], [
    (1, m(None, 'The netela is 2,000 birr. Meron gasps: "ውድ ነው!" What does she mean?', "Le netela coûte 2 000 birr. Meron s'exclame : « ውድ ነው ! » Que veut-elle dire ?", 'It is expensive',
          ['It is expensive', 'It is cheap', 'It is heavy', 'It is beautiful'], ["C'est cher", "C'est bon marché", "C'est lourd", "C'est beau"],
          talk=talk('woman', 'ውድ ነው!', False))),
    (5, m(None, 'Meron wants a lower price. What does she say?', 'Meron veut un prix plus bas. Que dit-elle ?', 'ትንሽ ይቀንሱ',
          ['ትንሽ ይቀንሱ', 'ርካሽ ነው', 'መልሱን ይስጡኝ', 'ቆንጆ ነው'])),
    (9, m(None, 'Dawit lifts the sack of rice: "ከባድ ነው!" How is it?', 'Dawit soulève le sac de riz : « ከባድ ነው ! » Comment est-il ?', 'Heavy',
          ['Heavy', 'Light', 'Cheap', 'Cold'], ['Lourd', 'Léger', 'Bon marché', 'Froid'])),
    (13, cloth(None, 'ርካሽ ነው! ጨርቁን ይስጡኝ።', 'akwa', 'elder', ['uwe', 'okpu', 'shoes'], 'A cheap price: he buys the cloth.', "Un bon prix : il achète le tissu.")),
    (17, m(None, 'A feather is … ?', 'Une plume est … ?', 'ቀላል', ['ቀላል', 'ከባድ', 'ውድ ነው', 'ትኩስ ነው'])),
])

C5 = revision('am-k4c5-', [C1, C2, C3, C4])

C6 = day('am-k4c6-', [
    (1, cloth(None, 'ትልቁን ጨርቅ ይስጡኝ።', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], 'The big cloth.', "Le grand tissu.")),
    (4, m(None, 'Meron: "ውድ ነው። ትንሽ ይቀንሱ።" What is she doing?', 'Meron : « ውድ ነው። ትንሽ ይቀንሱ። » Que fait-elle ?', 'Bargaining',
          ['Bargaining', 'Singing', 'Cooking', 'Sleeping'], ['Elle marchande', 'Elle chante', 'Elle cuisine', 'Elle dort'])),
    (7, cloth(None, 'አዲስ ጫማ እፈልጋለሁ።', 'shoes', 'ugo', ['akwa', 'ichafu', 'bag'], 'New shoes.', "Des chaussures neuves.")),
    (10, cloth(None, 'ገንዘቡን ይውሰዱ።', 'money', 'woman', ['akwa', 'uwe', 'shoes'], 'Take the money.', "Prends l'argent.")),
    (13, cook(None, 'ዛሬ ሞቃት ነው። ውሃ ያምጡ።', 'water', 'woman', ['wood', 'plate', 'sit'], 'A hot day: bring water.', "Une journée chaude : apporte de l'eau.")),
    (16, m(None, 'The sack of rice is "ከባድ". Who helps Dawit carry it?', 'Le sac de riz est « ከባድ ». Qui aide Dawit à le porter ?', 'You',
           ['You', 'Nobody', 'The goat', 'The wind'], ['Toi', 'Personne', 'La chèvre', 'Le vent'])),
], [C1, C2, C3, C4])

C7 = boss('am-k4c7-',
          m(None, 'The describing test. A big, new, beautiful cloth. Which is right?', "L'épreuve des descriptions. Un grand tissu neuf et beau. Lequel est juste ?",
            'ትልቅ አዲስ ጨርቅ፣ ቆንጆ ነው', ['ትልቅ አዲስ ጨርቅ፣ ቆንጆ ነው', 'ትንሽ አሮጌ ጨርቅ', 'ጨርቁ ትኩስ ነው', 'ጨርቅ አለቀ'],
            talk=talk('woman', 'ጨርቁን ይመልከቱ!', True)),
          m(None, 'Weyzero Almaz: "ሁሉንም መግለጽ ያውቃሉ!" What does she say?', "Weyzero Almaz : « ሁሉንም መግለጽ ያውቃሉ ! » Que dit-elle ?", 'You can describe everything!',
            ['You can describe everything!', 'You are late!', 'Go home!', 'Buy the cloth!'], ['Tu sais tout décrire !', 'Tu es en retard !', 'Rentre !', 'Achète le tissu !'],
            ex='"ሁሉንም" = everything, "መግለጽ" = to describe.', exf="« ሁሉንም » = tout, « መግለጽ » = décrire.", talk=talk('woman', 'ሁሉንም መግለጽ ያውቃሉ!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('am-k4c-1', 'ትልቅ, ትንሽ: big and small', 'ትልቅ, ትንሽ : grand et petit', C1),
      ('am-k4c-2', 'አዲስ, አሮጌ: new and old at the cloth stall', 'አዲስ, አሮጌ : neuf et vieux au stand de tissus', C2),
      ('am-k4c-3', 'ትኩስ, ቀዝቃዛ: hot and cold', 'ትኩስ, ቀዝቃዛ : chaud et froid', C3),
      ('am-k4c-4', 'ውድ ነው: dear, cheap, heavy, light', 'ውድ ነው : cher, bon marché, lourd, léger', C4),
      ('am-k4c-5', 'Revision: the describing chest', 'Révision : le coffre des descriptions', C5),
      ('am-k4c-6', 'Shopping at the cloth stall', 'Les courses au stand de tissus', C6),
      ('am-k4c-7', 'The describing test', "L'épreuve des descriptions", C7)]

if __name__ == '__main__':
    lk.write(START, END, 4, {1: S1, 2: S2, 3: S3})
