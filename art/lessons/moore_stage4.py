"""Mooré stage 4, Salif bitga (Salif's shop): 3 sections x 7 lessons (12/17, notes/moore-plan.md).
Mirrors IGBO / SOMALI stage 4 slot for slot: buying + colours + prices + on / in / under; I want, I have (mam data, m tara
ligdi / m ka tar ligd ye, ra / koose, a be / a ka be ye / a saa, m rẽnda / fo rẽnda); describing at the cloth stall
(bedre / bilfu, paalga / kʋdgo, tʋʋlga / maasa, ka zugu / bee zugu, zɩʋsgo / faaga).
MONEY: Mossi count money in 5-franc pieces, so the price words are the counting words for a fifth of the francs. The SIL
dictionary gives both meanings: pisi = 20 / 100 F, pis-tã = 30 / 150 F, pis-naase = 40 / 200 F, pis-nu = 50 / 250 F.
Pay steps therefore use 50-franc coins (unit 50). Colours come after the thing, joined to it like the dictionary's
"fu-pɛɛlga" (white garment): vɛɛr-miuugu = the red cup. Rasmata helps out in Salif's shop.
Run AFTER moore_stage3.py:  python art/lessons/moore_stage4.py   (sources: notes/moore-dictionary-check.md; native review)"""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('lk', HERE / 'moore_kit.py')
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
spec3 = importlib.util.spec_from_file_location('l3', HERE / 'moore_stage3.py')
l3 = importlib.util.module_from_spec(spec3); spec3.loader.exec_module(l3)
spec4 = importlib.util.spec_from_file_location('so4', HERE / 'somali_stage4.py')
so4 = importlib.util.module_from_spec(spec4); spec4.loader.exec_module(so4)
m, ty, talk, WHO = lk.m, lk.ty, lk.talk, lk.WHO
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
cook = l3.cook
for _f in (so4.shop, so4.put, so4.cloth):
    _f.__globals__.update(m=m, WHO=WHO)
shop, put, cloth = so4.shop, so4.put, so4.cloth
START, END = '  // >>> stage-4 (art/lessons/moore_stage4.py)', '  // <<< stage-4'


def pay(i, line, amount, npc, ex, exf):
    """Pay in 50-franc coins (the Mooré price words count 5-franc pieces, see the header)."""
    opts = [str(v) for v in (100, 150, 200, 250)]
    assert str(amount) in opts, i
    return m(i, f'{WHO[npc]} brought things for the shop and says: "{line}" Pay in 50-franc coins.',
             f'{WHO[npc]} a livré la boutique et dit : « {line} » Paie en pièces de 50 francs.',
             str(amount), opts, opts, str(amount), ex, exf,
             act={'scene': 'shop', 'line': line, 'npc': npc, 'count': 'money', 'unit': 50})


# ══ Section 1: buying, colours and prices ══
A = 'mo-k4a1-'
A1 = topic(A, [
    ('Safãnde', 'Soap', 'Savon', None, None),
    ('Buri', 'Bread', 'Pain', 'The dictionary\'s example: "D data buri" = we want bread.', "L'exemple du dictionnaire : « D data buri » = nous voulons du pain."),
    ('Gelle', 'Egg', 'Œuf', None, None),
    ('Kaam', 'Oil, shea butter', 'Huile, beurre de karité', '"Kaam" = oil, butter, fat: shea butter (taam-kaam) is made by the women of Burkina.', "« Kaam » = huile, beurre : le beurre de karité est fait par les femmes du Burkina."),
    ('Mui', 'Rice', 'Riz', None, None),
    ('Sʋkre', 'Sugar', 'Sucre', None, None),
    ('Bitga', 'Shop', 'Boutique', None, None),
], [
    (1, shop(None, 'Kõ-m safãnde.', 'soap', 'woman', ['bread', 'eggs', 'oil'], '"Safãnde" = soap.', "« Safãnde » = savon.")),
    (4, shop(None, 'Kõ-m buri.', 'bread', 'ugo', ['soap', 'rice', 'sugar'], '"Buri" = bread.', "« Buri » = pain.")),
    (7, shop(None, 'Mam data gelle.', 'eggs', 'elder', ['bread', 'oil', 'rice'], '"Gelle" = egg.', "« Gelle » = œuf.")),
    (10, shop(None, 'Kõ-m kaam, m biiga.', 'oil', 'elder', ['soap', 'eggs', 'sugar'], '"Kaam" = oil.', "« Kaam » = huile.")),
    (13, shop(None, 'Fo tara mui? Kõ-m.', 'rice', 'woman', ['bread', 'oil', 'sugar'], '"Fo tara mui?" = do you have rice? "Kõ-m" = give me.',
              "« Fo tara mui ? » = tu as du riz ? « Kõ-m » = donne-moi.")),
    (16, shop(None, 'Kõ-m sʋkr bilfu.', 'sugar', 'ugo', ['soap', 'eggs', 'rice'], '"Sʋkre" = sugar, "bilfu" = a little.', "« Sʋkre » = sucre, « bilfu » = un peu.")),
    (19, m(None, 'Salif says "Barka, fo sõng-m wʋsgo!" What did you do?', 'Salif dit « Barka, fo sõng-m wʋsgo ! » Qu\'as-tu fait ?', 'You helped him',
           ['You helped him', 'You cooked', 'You sang', 'You went home'], ["Tu l'as aidé", 'Tu as cuisiné', 'Tu as chanté', 'Tu es rentré'],
           ex='"Sõng" = help; "fo sõng-m" = you helped me.', exf="« Sõng » = aider ; « fo sõng-m » = tu m'as aidé.")),
])

A = 'mo-k4a2-'
A2 = topic(A, [
    ('Miuugu', 'Red', 'Rouge', 'The colour comes after the thing, joined to it: "vɛɛr-miuugu" = a red cup (like "fu-pɛɛlga" = a white garment).',
     "La couleur vient après la chose, collée à elle : « vɛɛr-miuugu » = une tasse rouge (comme « fu-pɛɛlga » = un habit blanc)."),
    ('Pɛɛlga', 'White', 'Blanc', None, None),
    ('Sablga', 'Black', 'Noir', None, None),
    ('Kõodre', 'Yellow', 'Jaune', 'The dictionary: "Yaa kõod wa rõodo" = it is yellow like néré flour.', "Le dictionnaire : « Yaa kõod wa rõodo » = c'est jaune comme la farine de néré."),
    ('Kẽega', 'Green, blue', 'Vert, bleu', '"Kẽega" = green or blue: one word for both, like the leaves and the sky.', "« Kẽega » = vert ou bleu : un seul mot pour les deux."),
    ('Vɛɛre', 'Glass, cup', 'Verre, tasse', None, None),
], [
    (1, shop(None, 'Kõ-m vɛɛr-miuugã.', 'cup_red', 'woman', ['cup_white', 'cup_black', 'cup_yellow'], '"Vɛɛr-miuugã" = the red cup: the colour comes after.',
             "« Vɛɛr-miuugã » = la tasse rouge : la couleur vient après.")),
    (4, shop(None, 'Mam data vɛɛr-pɛɛlgã.', 'cup_white', 'elder', ['cup_red', 'cup_black', 'cup_yellow'], '"Pɛɛlga" = white.', "« Pɛɛlga » = blanc.")),
    (7, shop(None, 'Vɛɛr-sablgã, m biiga.', 'cup_black', 'ugo', ['cup_red', 'cup_white', 'cup_yellow'], '"Sablga" = black.', "« Sablga » = noir.")),
    (10, shop(None, 'Kõ-m vɛɛr-kõodrã.', 'cup_yellow', 'woman', ['cup_red', 'cup_white', 'cup_black'], '"Kõodre" = yellow.', "« Kõodre » = jaune.")),
    (13, m(None, "Burkina Faso's flag is red on top, green below, with a yellow star. Which word is yellow?",
           "Le drapeau du Burkina Faso est rouge en haut, vert en bas, avec une étoile jaune. Quel mot veut dire jaune ?", 'Kõodre',
           ['Kõodre', 'Miuugu', 'Kẽega', 'Sablga'], ex='"Bãndiera" = flag: miuugu (red), kẽega (green) and a kõodre (yellow) star.',
           exf="Le drapeau : miuugu (rouge), kẽega (vert) et une étoile kõodre (jaune).")),
    (16, shop(None, 'Vɛɛr-miuugã, pa vɛɛr-pɛɛlgã ye.', 'cup_red', 'elder', ['cup_white', 'cup_black', 'cup_yellow'], '"Pa … ye" = not: the red one, not the white one.',
              "« Pa … ye » = pas : la rouge, pas la blanche.")),
])

A = 'mo-k4a3-'
A3 = topic(A, [
    ('Pisi', '100 francs (twenty pieces of 5)', '100 francs (vingt pièces de 5)', 'In money, Mossi count 5-franc pieces: "pisi" = twenty = 100 francs CFA.', "En argent, les Mossi comptent les pièces de 5 francs : « pisi » = vingt = 100 francs CFA."),
    ('Pis-tã', '150 francs', '150 francs', '"Pis-tã" = thirty pieces of 5 = 150 F.', "« Pis-tã » = trente pièces de 5 = 150 F."),
    ('Pis-naase', '200 francs', '200 francs', None, None),
    ('Pis-nu', '250 francs', '250 francs', None, None),
    ('Yao', 'Pay', 'Payer', None, None),
    ('Ligd-bãoonego', 'Change (coins)', 'La monnaie', None, None),
], [
    (2, pay(None, 'Pisi.', 100, 'elder', '"Pisi" = 100 francs: two 50-franc coins.', "« Pisi » = 100 francs : deux pièces de 50.")),
    (6, pay(None, 'Yao pis-tã.', 150, 'woman', '"Pis-tã" = 150 francs.', "« Pis-tã » = 150 francs.")),
    (10, pay(None, 'Fãa, pis-naase.', 200, 'ugo', '"Fãa" = all together: 200 francs.', "« Fãa » = tout : 200 francs.")),
    (14, pay(None, 'Pis-nu.', 250, 'elder', '"Pis-nu" = 250 francs.', "« Pis-nu » = 250 francs.")),
    (17, m(None, 'You paid too much. What do you ask for?', 'Tu as trop payé. Que demandes-tu ?', 'Kõ-m ligd-bãoonego',
           ['Kõ-m ligd-bãoonego', 'Kõ-m safãnde', 'Yao', 'Wẽnd na kõ-d bilfu'], ex='"Ligd-bãoonego" = small coins, the change.', exf="« Ligd-bãoonego » = la petite monnaie.")),
])

A = 'mo-k4a4-'
A4 = topic(A, [
    ('Ning', 'Put', 'Mets', None, None),
    ('Zugu', 'On (top of)', 'Sur', '"Taablã zugu" = on the table: the place word comes after the thing.', "« Taablã zugu » = sur la table : le mot de lieu vient après la chose."),
    ('Pʋgẽ', 'In, inside', 'Dans', None, None),
    ('Tẽngre', 'Under', 'Sous', None, None),
    ('Goeele', 'Bench, chair', 'Banc, chaise', None, None),
    ('Taable', 'Table', 'Table', None, None),
], [
    (2, put(None, 'Ning safãndã taablã zugu.', 'soap', 'shelf', 'woman', [('soap', 'basket'), ('bread', 'shelf'), ('soap', 'bench')],
            '"Taablã zugu" = on the table.', "« Taablã zugu » = sur la table.")),
    (6, put(None, 'Ning burã gũndgã pʋgẽ.', 'bread', 'basket', 'woman', [('bread', 'shelf'), ('eggs', 'basket'), ('bread', 'bench')],
            '"Gũndgã pʋgẽ" = in the basket.', "« Gũndgã pʋgẽ » = dans le panier.")),
    (10, put(None, 'Ning kaamã goeelã tẽngre.', 'oil', 'bench', 'elder', [('oil', 'shelf'), ('oil', 'basket'), ('rice', 'bench')],
             '"Goeelã tẽngre" = under the bench.', "« Goeelã tẽngre » = sous le banc.")),
    (14, put(None, 'Ning gellã taablã zugu, bilf-bilfu!', 'eggs', 'shelf', 'ugo', [('eggs', 'basket'), ('sugar', 'shelf'), ('eggs', 'bench')],
             'The eggs on the table: slowly!', "Les œufs sur la table : doucement !")),
    (18, put(None, 'Ning sʋkrã gũndgã pʋgẽ.', 'sugar', 'basket', 'woman', [('sugar', 'shelf'), ('soap', 'basket'), ('sugar', 'bench')],
             'Sugar in the basket.', "Le sucre dans le panier.")),
])

A5 = revision('mo-k4a5-', [A1, A2, A3, A4])

A6 = day('mo-k4a6-', [
    (1, m(None, 'Rasmata opens Salif\'s shop: "Ne y yibeoogo! Sõng-m." What does she want?', "Rasmata ouvre la boutique de Salif : « Ne y yibeoogo ! Sõng-m. » Que veut-elle ?", 'Help',
          ['Help', 'Money', 'Water', 'A song'], ["De l'aide", "De l'argent", "De l'eau", 'Une chanson'], talk=talk('woman', 'Ne y yibeoogo! Sõng-m.', True))),
    (4, shop(None, 'Buri ne gelle… burã reng.', 'bread', 'ugo', ['eggs', 'soap', 'oil'], 'Bread first ("reng" = first).', "Le pain d'abord (« reng » = d'abord).")),
    (7, shop(None, 'Vɛɛr-kõodrã.', 'cup_yellow', 'elder', ['cup_red', 'cup_white', 'cup_black'], 'The yellow cup.', "La tasse jaune.")),
    (10, put(None, 'Ning muiã gũndgã pʋgẽ.', 'rice', 'basket', 'woman', [('rice', 'shelf'), ('soap', 'basket'), ('rice', 'bench')], 'Rice in the basket.', "Le riz dans le panier.")),
    (13, pay(None, 'Pis-tã.', 150, 'elder', '150 francs for the delivery.', "150 francs pour la livraison.")),
    (16, shop(None, 'Kõ-m kaam.', 'oil', 'woman', ['soap', 'eggs', 'sugar'], 'Oil for the cooking.', "De l'huile pour la cuisine.")),
    (19, cook(None, 'Wa ne rɩɩbã, wa n rɩ!', 'food', 'woman', ['plate', 'wood', 'pepper'], 'Lunch at the shop: bring the food and eat.', "Le déjeuner à la boutique : apporte le repas et mange.")),
], [A1, A2, A3, A4])

A7 = boss('mo-k4a7-',
          m(None, 'The shop test. A woman wants the white cup and some soap. What does she say?', "L'épreuve de la boutique. Une femme veut la tasse blanche et du savon. Que dit-elle ?",
            'Kõ-m vɛɛr-pɛɛlgã ne safãnde', ['Kõ-m vɛɛr-pɛɛlgã ne safãnde', 'Kõ-m vɛɛr-sablgã ne buri', 'Kõ-m mui ne kaam', 'Kõ-m gelle'],
            ex='"Ne" between two things = and, with: vɛɛr-pɛɛlgã NE safãnde.', exf="« Ne » entre deux choses = et, avec : vɛɛr-pɛɛlgã NE safãnde.", talk=talk('woman', 'Ne y yibeoogo…', False)),
          m(None, 'Salif: "Fo yaa lɛɛb sõngo!" What does he say?', "Salif : « Fo yaa lɛɛb sõngo ! » Que dit-il ?", 'You are a good trader!',
            ['You are a good trader!', 'You are late!', 'Go home!', 'Buy bread!'], ['Tu es un bon commerçant !', 'Tu es en retard !', 'Rentre !', 'Achète du pain !'],
            ex='"Lɛɛba" = a trader, "sõngo" = good: your title for this stage!', exf="« Lɛɛba » = un commerçant, « sõngo » = bon : ton titre !", talk=talk('elder', 'Yaa sõama! Fo yaa lɛɛb sõngo!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('mo-k4a-1', "Salif's shop: what is for sale", 'La boutique de Salif : ce qui est à vendre', A1),
      ('mo-k4a-2', 'Miuugu, pɛɛlga, sablga: colours', 'Miuugu, pɛɛlga, sablga : les couleurs', A2),
      ('mo-k4a-3', 'Yao: paying in CFA francs', 'Yao : payer en francs CFA', A3),
      ('mo-k4a-4', 'Zugu, pʋgẽ, tẽngre: on, in, under', 'Zugu, pʋgẽ, tẽngre : sur, dans, sous', A4),
      ('mo-k4a-5', 'Revision: the shop chest', 'Révision : le coffre de la boutique', A5),
      ('mo-k4a-6', 'A day at the shop', 'Une journée à la boutique', A6),
      ('mo-k4a-7', 'The shop test', "L'épreuve de la boutique", A7)]

# ══ Section 2: I want, I have ══
A = 'mo-k4b1-'
B1 = topic(A, [
    ('Mam data', 'I want', 'Je veux', None, None),
    ('Ayo, barka', 'No, thank you', 'Non, merci', None, None),
    ('Fo data bõe?', 'What do you want?', 'Que veux-tu ?', '"Data" = want, "bõe" = what.', "« Data » = veux, « bõe » = quoi."),
    ('Paase', 'Add (more)', 'Ajouter', None, None),
    ('Bilfu', 'A little', 'Un peu', None, None),
    ('Wʋsgo', 'A lot, many', 'Beaucoup', None, None),
], [
    (1, m(None, 'Rasmata asks a child "Fo data bõe?" What does she ask?', 'Rasmata demande à un enfant « Fo data bõe ? » Que demande-t-elle ?', 'What do you want?',
          ['What do you want?', 'Where do you live?', 'How old are you?', 'Who are you?'], ['Que veux-tu ?', 'Où habites-tu ?', 'Quel âge as-tu ?', 'Qui es-tu ?'],
          talk=talk('woman', 'Fo data bõe?', False, 'Mam data buri!'))),
    (5, shop(None, 'Mam data sʋkr bilfu.', 'sugar', 'ugo', ['soap', 'eggs', 'rice'], '"Bilfu" = a little.', "« Bilfu » = un peu.")),
    (9, m(None, 'You are offered very hot kipare, but you do not want it. What do you say?', "On te propose du kipare très fort, mais tu n'en veux pas. Que dis-tu ?", 'Ayo, barka',
          ['Ayo, barka', 'N-ye, mam data', 'Paase', 'Maan-m sugri'], ex='"Ayo" = no; add "barka" to be kind.', exf="« Ayo » = non ; ajoute « barka » pour être gentil.")),
    (13, shop(None, 'Mam data gelle wʋsgo!', 'eggs', 'elder', ['bread', 'oil', 'rice'], '"Wʋsgo" = a lot.', "« Wʋsgo » = beaucoup.")),
    (17, ty(None, 'Say you want rice.', 'Dis que tu veux du riz.', 'Mam data mui')),
])

A = 'mo-k4b2-'
B2 = topic(A, [
    ('M tara ligdi', 'I have money', "J'ai de l'argent", None, None),
    ('M ka tar ligd ye', "I don't have money", "Je n'ai pas d'argent", '"Ka … ye" = not: m tara = I have, m ka tar … ye = I do not have.', "« Ka … ye » = ne … pas : m tara = j'ai, m ka tar … ye = je n'ai pas."),
    ('Ra', 'Buy', 'Acheter', 'The dictionary: "A raa kut-weefo" = he bought a bicycle.', "Le dictionnaire : « A raa kut-weefo » = il a acheté un vélo."),
    ('Lɛɛba', 'Trader, merchant', 'Commerçant', None, None),
    ('Koosda', 'Sells, is selling', 'Vend', None, None),
    ('Raada', 'Buys, is buying', 'Achète', None, None),
], [
    (1, m(None, 'Noaga wants bread but says "M ka tar ligd ye." What is his problem?', 'Noaga veut du pain mais dit « M ka tar ligd ye. » Quel est son problème ?', 'He has no money',
          ['He has no money', 'He is not hungry', 'He is lost', 'He is tired'], ["Il n'a pas d'argent", "Il n'a pas faim", 'Il est perdu', 'Il est fatigué'],
          talk=talk('ugo', 'M ka tar ligd ye…', False))),
    (5, m(None, 'Which word means "to sell"?', 'Quel mot veut dire « vendre » ?', 'Koose', ['Koose', 'Ra', 'Yao', 'Ning'])),
    (9, m(None, '"Salif koosda buri." What does he do?', '« Salif koosda buri. » Que fait-il ?', 'He sells bread',
          ['He sells bread', 'He buys bread', 'He eats bread', 'He bakes bread'], ['Il vend du pain', 'Il achète du pain', 'Il mange du pain', 'Il fait du pain'])),
    (13, pay(None, 'Fo tara ligdi? Pisi.', 100, 'woman', '"Fo tara ligdi?" = do you have money? Pisi = 100 francs.', "« Fo tara ligdi ? » = tu as de l'argent ? Pisi = 100 francs.")),
    (17, ty(None, 'Say you have money.', "Dis que tu as de l'argent.", 'M tara ligdi')),
])

A = 'mo-k4b3-'
B3 = topic(A, [
    ('A be', 'There is (some)', 'Il y en a', None, None),
    ('A ka be ye', 'There is none', "Il n'y en a pas", None, None),
    ('A saa', 'It is finished', "C'est fini", '"Sa" = finish, run out. The dictionary: "Tʋʋmdã saa" = the work is finished.', "« Sa » = finir, s'épuiser. Le dictionnaire : « Tʋʋmdã saa » = le travail est fini."),
    ('Lebg n wa', 'Come back', 'Reviens', None, None),
    ('Lebg n wa beoogo', 'Come back tomorrow', 'Reviens demain', None, None),
    ('Beoogo', 'Tomorrow', 'Demain', None, None),
], [
    (1, m(None, 'Yaaba asks "Gelle be?" There are eggs. What do you answer?', 'Yaaba demande « Gelle be ? » Il y a des œufs. Que réponds-tu ?', 'N-ye, a be',
          ['N-ye, a be', 'Ayo, a ka be ye', 'A saa', 'Ayo, barka'], talk=talk('elder', 'Gelle be?', False))),
    (5, m(None, 'All the bread is sold. What does Rasmata say?', 'Tout le pain est vendu. Que dit Rasmata ?', 'Burã saa',
          ['Burã saa', 'Buri be', 'Mam data buri', 'M raada buri'])),
    (9, m(None, '"Mui ka be ye. Lebg n wa beoogo." What should the customer do?', '« Mui ka be ye. Lebg n wa beoogo. » Que doit faire le client ?', 'Come back tomorrow',
          ['Come back tomorrow', 'Pay now', 'Take the rice', 'Sit down'], ['Revenir demain', 'Payer maintenant', 'Prendre le riz', "S'asseoir"])),
    (13, shop(None, 'Safãnde be? Kõ-m a ye.', 'soap', 'woman', ['bread', 'eggs', 'oil'], 'There is soap: give her one ("a ye" = one).', "Il y a du savon : donne-lui en un (« a ye » = un).")),
    (17, ty(None, 'Say "it is finished".', "Dis « c'est fini ».", 'A saa')),
])

A = 'mo-k4b4-'
B4 = topic(A, [
    ('M rẽnda', 'Mine', 'À moi', '"Rẽnda" = the one of: m rẽnda = mine, fo rẽnda = yours, tõnd dẽnda = ours.', "« Rẽnda » = celui de : m rẽnda = à moi, fo rẽnda = à toi, tõnd dẽnda = à nous."),
    ('Fo rẽnda', 'Yours', 'À toi', None, None),
    ('Woto yaa ãnda rẽnda?', 'Whose is this?', "C'est à qui ?", 'The dictionary\'s own example.', "L'exemple du dictionnaire."),
    ('Woto', 'This, like this', 'Ceci, comme ça', None, None),
    ('M korgo', 'My bag', 'Mon sac', None, None),
    ('Yaa m korgo', 'It is my bag', "C'est mon sac", None, None),
], [
    (1, m(None, 'A bag is left in the shop. Rasmata asks "Woto yaa ãnda rẽnda?" What does she ask?', 'Un sac est oublié à la boutique. Rasmata demande « Woto yaa ãnda rẽnda ? » Que demande-t-elle ?', 'Whose is this?',
          ['Whose is this?', 'What is this?', 'How much is this?', 'Where is this?'], ['À qui est-ce ?', "Qu'est-ce que c'est ?", 'Combien ça coûte ?', 'Où est-ce ?'],
          talk=talk('woman', 'Woto yaa ãnda rẽnda?', False, 'Yaa m korgo!'))),
    (5, m(None, 'The bag is yours. What do you say?', 'Le sac est à toi. Que dis-tu ?', 'Yaa m korgo', ['Yaa m korgo', 'Yaa fo rẽnda', 'A saa', 'Ayo, barka'])),
    (9, shop(None, 'Vɛɛr-miuugã yaa m rẽnda. Kõ-m.', 'cup_red', 'ugo', ['cup_white', 'cup_black', 'cup_yellow'], '"Yaa m rẽnda" = it is mine: the red cup.', "« Yaa m rẽnda » = c'est à moi : la tasse rouge.")),
    (13, m(None, '"Burã yaa fo rẽnda." Whose bread?', '« Burã yaa fo rẽnda. » À qui est le pain ?', 'Yours', ['Yours', 'Mine', "Nobody's", "Yaaba's"], ['À toi', 'À moi', 'À personne', 'À Yaaba'])),
    (17, ty(None, 'Say "it is my bag".', "Dis « c'est mon sac ».", 'Yaa m korgo')),
])

B5 = revision('mo-k4b5-', [B1, B2, B3, B4])

B6 = day('mo-k4b6-', [
    (1, m(None, 'A child comes in: "Mam data buri, la m ka tar ligd ye." What does it mean?', 'Un enfant entre : « Mam data buri, la m ka tar ligd ye. » Que veut-il dire ?',
          'I want bread, but I have no money', ['I want bread, but I have no money', 'I have bread and money', 'I sell bread', 'I do not want bread'],
          ["Je veux du pain, mais je n'ai pas d'argent", "J'ai du pain et de l'argent", 'Je vends du pain', 'Je ne veux pas de pain'],
          ex='"La" between two parts = but.', exf="« La » entre deux parties = mais.")),
    (4, shop(None, 'Rɩk burã, yaa kũuni.', 'bread', 'woman', ['soap', 'eggs', 'oil'], 'Rasmata gives it as a gift ("yaa kũuni" = it is a gift): hand him the bread.', "Rasmata l'offre (« yaa kũuni » = c'est un cadeau) : donne-lui le pain.")),
    (7, m(None, 'Yaaba asks for sugar. It is sold out. What do you say?', "Yaaba demande du sucre. Il n'y en a plus. Que dis-tu ?", 'Sʋkrã saa, Yaaba',
          ['Sʋkrã saa, Yaaba', 'Sʋkre be, Yaaba', 'Mam data sʋkre, Yaaba', 'Yaa m sʋkre, Yaaba'])),
    (10, pay(None, 'Fo tara ligdi? Pis-naase.', 200, 'elder', '200 francs.', "200 francs.")),
    (13, put(None, 'Ning safãndã goeelã tẽngre.', 'soap', 'bench', 'woman', [('soap', 'shelf'), ('soap', 'basket'), ('bread', 'bench')], 'Soap under the bench.', "Le savon sous le banc.")),
    (16, m(None, 'Closing time. Rasmata: "Rũndã m koosa wʋsgo!" How was the day?', 'La fermeture. Rasmata : « Rũndã m koosa wʋsgo ! » Comment était la journée ?', 'She sold a lot',
           ['She sold a lot', 'She bought a lot', 'She slept a lot', 'She sold nothing'], ['Elle a beaucoup vendu', 'Elle a beaucoup acheté', 'Elle a beaucoup dormi', "Elle n'a rien vendu"])),
], [B1, B2, B3, B4])

B7 = boss('mo-k4b7-',
          m(None, 'The trader test. A customer: "Mui be?" There is none. Best answer?', "L'épreuve du commerçant. Un client : « Mui be ? » Il n'y en a pas. Meilleure réponse ?",
            'Ayo, a ka be ye. Lebg n wa beoogo', ['Ayo, a ka be ye. Lebg n wa beoogo', 'N-ye, a be', 'Mam data mui', 'Yaa m mui'], talk=talk('elder', 'Mui be?', False)),
          m(None, 'Salif: "Fo bãngame n koosẽ!" What does he say?', "Salif : « Fo bãngame n koosẽ ! » Que dit-il ?", 'You know how to sell!',
            ['You know how to sell!', 'You are late!', 'Go home!', 'Buy bread!'], ['Tu sais vendre !', 'Tu es en retard !', 'Rentre !', 'Achète du pain !'],
            talk=talk('elder', 'Fo bãngame n koosẽ!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('mo-k4b-1', 'Mam data: I want', 'Mam data : je veux', B1),
      ('mo-k4b-2', 'M tara ligdi: having, buying, selling', "M tara ligdi : avoir, acheter, vendre", B2),
      ('mo-k4b-3', 'A be, a saa: there is, sold out', "A be, a saa : il y en a, épuisé", B3),
      ('mo-k4b-4', 'M rẽnda, fo rẽnda: mine and yours', 'M rẽnda, fo rẽnda : à moi et à toi', B4),
      ('mo-k4b-5', 'Revision: the wants chest', 'Révision : le coffre des envies', B5),
      ('mo-k4b-6', 'A busy afternoon at the shop', 'Un après-midi chargé à la boutique', B6),
      ('mo-k4b-7', 'The trader test', "L'épreuve du commerçant", B7)]

# ══ Section 3: describing things ══
A = 'mo-k4c1-'
C1 = topic(A, [
    ('Bedre', 'Big', 'Grand', None, None),
    ('Bilfu', 'Small, a little', 'Petit, un peu', None, None),
    ('Peende', 'Cloth, woven strip', 'Tissu, bande tissée', '"Peende" = woven cloth: the Faso Dan Fani is woven in strips on the loom.', "« Peende » = tissu tissé : le Faso Dan Fani est tissé en bandes sur le métier."),
    ('Futu', 'Clothes', 'Vêtements', None, None),
    ('Fu-yergo', 'Shirt', 'Chemise', None, None),
    ('Pugla', 'Cap, hat', 'Bonnet, chapeau', None, None),
], [
    (1, cloth(None, 'Kõ-m peendã, a yaa bedre.', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], '"A yaa bedre" = it is big: the big cloth.', "« A yaa bedre » = c'est grand : le grand tissu.")),
    (5, cloth(None, 'Mam data pugl bilfu.', 'okpu', 'ugo', ['akwa', 'uwe', 'shoes'], '"Pugla" = cap, "bilfu" = small.', "« Pugla » = bonnet, « bilfu » = petit.")),
    (9, m(None, 'Which word means clothes?', 'Quel mot veut dire vêtements ?', 'Futu', ['Futu', 'Safãnde', 'Buri', 'Vɛɛre'])),
    (13, cloth(None, 'Kõ-m fu-yergã.', 'uwe', 'elder', ['akwa', 'okpu', 'bag'], '"Fu-yergo" = shirt.', "« Fu-yergo » = chemise.")),
    (17, m(None, "Rasmata's cloth is very big. Which word fits?", 'Le tissu de Rasmata est très grand. Quel mot convient ?', 'Bedre',
           ['Bedre', 'Bilfu', 'A saa', 'A ka be ye'])),
])

A = 'mo-k4c2-'
C2 = topic(A, [
    ('Paalga', 'New', 'Neuf', 'The dictionary: "Pagã fida a meng ne fu-paale" = the woman wears new clothes.', "Le dictionnaire : « Pagã fida a meng ne fu-paale » = la femme porte des habits neufs."),
    ('Kʋdgo', 'Old', 'Vieux', None, None),
    ('Neoda', 'Shoes', 'Chaussures', None, None),
    ('Boabga', 'Headscarf', 'Foulard', None, None),
    ('Yaa neere', 'It is beautiful', "C'est beau", None, None),
    ('Ges', 'Look', 'Regarde', None, None),
], [
    (1, cloth(None, 'Mam data neod-paala.', 'shoes', 'woman', ['akwa', 'ichafu', 'bag'], '"Neoda" = shoes, "paala" = new.', "« Neoda » = chaussures, « paala » = neuves.")),
    (5, cloth(None, 'Kõ-m boabgã.', 'ichafu', 'elder', ['okpu', 'uwe', 'shoes'], '"Boabga" = headscarf.', "« Boabga » = foulard.")),
    (9, m(None, '"M neodã kʋdgame." What are her shoes like?', '« M neodã kʋdgame. » Comment sont ses chaussures ?', 'Old', ['Old', 'New', 'Big', 'Red'],
          ['Vieilles', 'Neuves', 'Grandes', 'Rouges'], ex='"Kʋdge" = get old (things); the dictionary: "Fuugã kʋdgame" = the cloth has got old.', exf="« Kʋdge » = vieillir (les choses) ; le dictionnaire : « Fuugã kʋdgame » = l'habit a vieilli.")),
    (13, m(None, 'Rasmata holds up a cloth: "Ges! Yaa neere!" What does she say?', "Rasmata montre un tissu : « Ges ! Yaa neere ! » Que dit-elle ?", 'Look! It is beautiful!',
           ['Look! It is beautiful!', 'Look! It is old!', 'Buy it now!', 'It is finished!'], ["Regarde ! C'est beau !", "Regarde ! C'est vieux !", 'Achète-le !', "C'est fini !"],
           talk=talk('woman', 'Ges! Yaa neere!', True))),
    (17, cloth(None, 'Rɩk ligdã.', 'money', 'woman', ['akwa', 'uwe', 'shoes'], "Sold: take the money.", "Vendu : prends l'argent.")),
])

A = 'mo-k4c3-'
C3 = topic(A, [
    ('Yaa tʋʋlga', 'It is hot', "C'est chaud", 'The dictionary: "Roogẽ wã yaa tʋʋlg" = it is hot in the room; "Koomã tʋʋla wʋsgo" = the water is very hot.', "Le dictionnaire : « Roogẽ wã yaa tʋʋlg » = il fait chaud dans la case."),
    ('Maasa', 'Cool, cold', 'Frais, froid', 'The dictionary: "Koomã maasa wʋsgo" = the water is very cool.', "Le dictionnaire : « Koomã maasa wʋsgo » = l'eau est très fraîche."),
    ('Zẽedo', 'Sauce, soup', 'Sauce', None, None),
    ('Nemdo', 'Meat', 'Viande', None, None),
    ('Ko-maasga', 'Cold water', 'Eau fraîche', None, None),
    ('Tʋʋlgo', 'Hot weather, hot season', 'La chaleur, saison chaude', None, None),
], [
    (1, m(None, 'Noaga tastes the food too fast: "Yaa tʋʋlga!" What happened?', 'Noaga goûte le repas trop vite : « Yaa tʋʋlga ! » Que se passe-t-il ?', 'It is hot',
          ['It is hot', 'It is cold', 'It is old', 'It is finished'], ["C'est chaud", "C'est froid", "C'est vieux", "C'est fini"], talk=talk('ugo', 'Yaa tʋʋlga!', False))),
    (5, cook(None, 'Zẽedã maasame. Wa ne raado.', 'wood', 'woman', ['salt', 'water', 'plate'], 'The sauce has gone cold ("maasame"): bring firewood to warm it.', "La sauce a refroidi (« maasame ») : apporte du bois pour la réchauffer.")),
    (9, m(None, 'A hot day. What do you ask for?', 'Une journée chaude. Que demandes-tu ?', 'Ko-maasga', ['Ko-maasga', 'Zẽedo', 'Raado', 'Peende'])),
    (13, cook(None, 'Wa ne sagbã ne nemdã.', 'food', 'woman', ['plate', 'wood', 'pepper'], 'Bring the tô (sagbo) and the meat.', "Apporte le tô (sagbo) et la viande.")),
    (17, ty(None, 'Say "cool, cold".', "Dis « frais, froid ».", 'Maasa')),
])

A = 'mo-k4c4-'
C4 = topic(A, [
    ('A ka zug ye', 'It is expensive', "C'est cher", 'Word for word "it is not cheap": the dictionary\'s "Ad fo nemdã ka zug rũndã ye" = your meat is expensive today.',
     "Mot à mot « ce n'est pas bon marché » : le dictionnaire, « Ad fo nemdã ka zug rũndã ye » = ta viande est chère aujourd'hui."),
    ('A bee zugu', 'It is cheap', "C'est bon marché", None, None),
    ('Y tõe n booga ligdã?', 'Can you lower the price?', 'Pouvez-vous baisser le prix ?', 'From the dictionary: "Yãmb tõe n booga weefã ligdi?" = can you lower the price of the bicycle?',
     "Du dictionnaire : « Yãmb tõe n booga weefã ligdi ? » = pouvez-vous baisser le prix du vélo ?"),
    ('Zɩʋsgo', 'Heavy', 'Lourd', None, None),
    ('Faaga', 'Light, thin', 'Léger, mince', 'The dictionary: "Fuugã yaa faaga" = the cloth is light.', "Le dictionnaire : « Fuugã yaa faaga » = l'habit est léger."),
    ('Barse', 'Bargain', 'Marchander', None, None),
], [
    (1, m(None, 'The cloth is 10,000 francs. Rasmata gasps: "A ka zug ye!" What does she mean?', "Le tissu coûte 10 000 francs. Rasmata s'exclame : « A ka zug ye ! » Que veut-elle dire ?", 'It is expensive',
          ['It is expensive', 'It is cheap', 'It is heavy', 'It is beautiful'], ["C'est cher", "C'est bon marché", "C'est lourd", "C'est beau"],
          talk=talk('woman', 'A ka zug ye!', False))),
    (5, m(None, 'Rasmata wants a lower price. What does she say?', 'Rasmata veut un prix plus bas. Que dit-elle ?', 'Y tõe n booga ligdã?',
          ['Y tõe n booga ligdã?', 'A bee zugu', 'Kõ-m ligd-bãoonego', 'Yaa neere'])),
    (9, m(None, 'Noaga lifts the sack of rice: "A yaa zɩʋsgo!" How is it?', 'Noaga soulève le sac de riz : « A yaa zɩʋsgo ! » Comment est-il ?', 'Heavy',
          ['Heavy', 'Light', 'Cheap', 'Cold'], ['Lourd', 'Léger', 'Bon marché', 'Froid'])),
    (13, cloth(None, 'A bee zugu! Kõ-m peendã.', 'akwa', 'elder', ['uwe', 'okpu', 'shoes'], 'A cheap price: he buys the cloth.', "Un bon prix : il achète le tissu.")),
    (17, m(None, 'A feather is … ?', 'Une plume est … ?', 'Faaga', ['Faaga', 'Zɩʋsgo', 'A ka zug ye', 'Yaa tʋʋlga'])),
])

C5 = revision('mo-k4c5-', [C1, C2, C3, C4])

C6 = day('mo-k4c6-', [
    (1, cloth(None, 'Kõ-m peendã, a yaa bedre.', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], 'The big cloth.', "Le grand tissu.")),
    (4, m(None, 'Rasmata: "A ka zug ye. Y tõe n booga ligdã?" What is she doing?', 'Rasmata : « A ka zug ye. Y tõe n booga ligdã ? » Que fait-elle ?', 'Bargaining',
          ['Bargaining', 'Singing', 'Cooking', 'Sleeping'], ['Elle marchande', 'Elle chante', 'Elle cuisine', 'Elle dort'])),
    (7, cloth(None, 'Mam data neod-paala.', 'shoes', 'ugo', ['akwa', 'ichafu', 'bag'], 'New shoes.', "Des chaussures neuves.")),
    (10, cloth(None, 'Rɩk ligdã.', 'money', 'woman', ['akwa', 'uwe', 'shoes'], 'Take the money.', "Prends l'argent.")),
    (13, cook(None, 'Wa ne ko-maasga, rũndã yaa tʋʋlga.', 'water', 'woman', ['wood', 'plate', 'sit'], 'A hot day: bring cool water.', "Une journée chaude : apporte de l'eau fraîche.")),
    (16, m(None, 'The sack of rice "yaa zɩʋsgo". Who helps Noaga carry it?', 'Le sac de riz « yaa zɩʋsgo ». Qui aide Noaga à le porter ?', 'You',
           ['You', 'Nobody', 'The goat', 'The wind'], ['Toi', 'Personne', 'La chèvre', 'Le vent'])),
], [C1, C2, C3, C4])

C7 = boss('mo-k4c7-',
          m(None, 'The describing test. A big, new, beautiful cloth. Which is right?', "L'épreuve des descriptions. Un grand tissu neuf et beau. Lequel est juste ?",
            'Peende bedre, paalga, yaa neere', ['Peende bedre, paalga, yaa neere', 'Peende bilfu, kʋdgo', 'Peende yaa tʋʋlga', 'Peendã saa'],
            talk=talk('woman', 'Ges peendã!', True)),
          m(None, 'Salif: "Fo bãngame n togs bũmb fãa!" What does he say?', "Salif : « Fo bãngame n togs bũmb fãa ! » Que dit-il ?", 'You can describe everything!',
            ['You can describe everything!', 'You are late!', 'Go home!', 'Buy the cloth!'], ['Tu sais tout décrire !', 'Tu es en retard !', 'Rentre !', 'Achète le tissu !'],
            ex='"Bũmb fãa" = everything, "n togs" = to tell (it).', exf="« Bũmb fãa » = toute chose, « n togs » = le dire.", talk=talk('elder', 'Fo bãngame n togs bũmb fãa!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('mo-k4c-1', 'Bedre, bilfu: big and small', 'Bedre, bilfu : grand et petit', C1),
      ('mo-k4c-2', 'Paalga, kʋdgo: new and old at the cloth stall', 'Paalga, kʋdgo : neuf et vieux au stand de tissus', C2),
      ('mo-k4c-3', 'Tʋʋlga, maasa: hot and cool', 'Tʋʋlga, maasa : chaud et frais', C3),
      ('mo-k4c-4', 'A ka zug ye: dear, cheap, heavy, light', 'A ka zug ye : cher, bon marché, lourd, léger', C4),
      ('mo-k4c-5', 'Revision: the describing chest', 'Révision : le coffre des descriptions', C5),
      ('mo-k4c-6', 'Shopping at the cloth stall', 'Les courses au stand de tissus', C6),
      ('mo-k4c-7', 'The describing test', "L'épreuve des descriptions", C7)]

if __name__ == '__main__':
    lk.write(START, END, 4, {1: S1, 2: S2, 3: S3})
