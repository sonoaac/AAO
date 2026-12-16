"""Igbo stage 4 (Corner Shop), sections 2-3 (12/09). Section 1 "Shopping, Colours & Prices" = the original 7 lessons.
Section 2 "I want, I have": achọrọ m / achọghị m, enwere m / enweghị m, buying and selling, nke m / nke gị (shop scene).
Section 3 "Describing things": big and small, new and old (cloth stall), hot and cold (kitchen), dear and cheap (shop).
Re-run:  python art/lessons/igbo_stage4_sections.py        Native review needed for every Igbo line."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('kit', HERE / 'igbo_section_kit.py')
kit = importlib.util.module_from_spec(spec); spec.loader.exec_module(kit)
m, talk, shop, put, pay, cloth, cook = kit.m, kit.talk, kit.shop, kit.put, kit.pay, kit.cloth, kit.cook
topic, day, revision, boss = kit.topic, kit.day, kit.revision, kit.boss
START, END = '  // >>> stage-4 sections (art/lessons/igbo_stage4_sections.py)', '  // <<< stage-4 sections'
spec2 = importlib.util.spec_from_file_location('st3', HERE / 'igbo_stage3_sections.py')
st3 = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(st3)
AFTER = st3.END

# ══ Section 2: I want, I have ════════════════════════════════════════════════════════════════════════════
P = 'ig-s4b1-'
H1 = topic(P, [
    ('Achọrọ m…', 'I want…', 'Je veux…', '"Achọrọ m" = I want (chọrọ = want).', '« Achọrọ m » = je veux (chọrọ = vouloir).'),
    ('Achọghị m…', "I don't want…", 'Je ne veux pas…', '"-ghị" makes it negative: achọrọ m → achọghị m.', '« -ghị » met à la forme négative : achọrọ m → achọghị m.'),
    ('Ị chọrọ achịcha?', 'Do you want bread?', 'Veux-tu du pain ?', None, None),
    ('Ee, achọrọ m ya.', 'Yes, I want it.', 'Oui, je le veux.', '"Ya" = it.', '« Ya » = le, la (ça).'),
    ('Mba, achọghị m ya.', "No, I don't want it.", 'Non, je ne le veux pas.', None, None),
    ('Achọrọ m mmanụ.', 'I want oil.', "Je veux de l'huile.", None, None),
    ('Gịnị ka ị chọrọ?', 'What do you want?', 'Que veux-tu ?', None, None),
    ('Ọ bụ ya!', "That's it! (the one)", "C'est ça !", None, None),
], [
    (1, shop(None, 'Achọrọ m achịcha.', 'bread', 'ugo', ['soap', 'eggs', 'oil'], '"Achọrọ m achịcha" = I want bread.', '« Achọrọ m achịcha » = je veux du pain.')),
    (5, shop(None, 'Achọrọ m mmanụ.', 'oil', 'woman', ['rice', 'sugar', 'soap'], '"Mmanụ" = oil.', '« Mmanụ » = huile.')),
    (9, shop(None, 'Achọghị m shuga. Achọrọ m osikapa.', 'rice', 'elder', ['sugar', 'bread', 'eggs'],
             'Not the sugar: Ichie wants rice ("osikapa").', 'Pas le sucre : Ichie veut du riz (« osikapa »).')),
    (13, m(None, 'Ugo offers you bread. You are not hungry. What do you say?', "Ugo t'offre du pain. Tu n'as pas faim. Que dis-tu ?", 'Mba, achọghị m ya.',
           ['Mba, achọghị m ya.', 'Ee, achọrọ m ya.', 'Ọ bụ ya!', 'Gịnị ka ị chọrọ?'], talk=talk('ugo', 'Ị chọrọ achịcha?', False, 'Ọ dị mma!'))),
    (17, shop(None, 'Achọrọ m iko uhie.', 'cup_red', 'woman', ['cup_white', 'cup_black', 'cup_yellow'], '"Iko uhie" = the red cup.', '« Iko uhie » = la tasse rouge.')),
    (20, shop(None, 'Ọ bụ ya! Achọrọ m ncha.', 'soap', 'ugo', ['bread', 'oil', 'rice'], 'Ugo finally knows what he wants: soap.', 'Ugo sait enfin ce qu\'il veut : du savon.')),
])

P = 'ig-s4b2-'
H2 = topic(P, [
    ('Enwere m ego.', 'I have money.', "J'ai de l'argent.", '"Enwere m" = I have (nwere = have).', '« Enwere m » = j\'ai (nwere = avoir).'),
    ('Enweghị m ego.', "I don't have money.", "Je n'ai pas d'argent.", '"Enweghị m" = I don\'t have.', '« Enweghị m » = je n\'ai pas.'),
    ('Ị nwere ncha?', 'Do you have soap?', 'As-tu du savon ?', None, None),
    ('Ee, enwere m.', 'Yes, I have (some).', "Oui, j'en ai.", None, None),
    ('Ọ nweghị.', 'There is none.', "Il n'y en a pas.", '"Ọ nweghị" = there is none (it is finished).', '« Ọ nweghị » = il n\'y en a pas (c\'est fini).'),
    ('Ọ gwụla.', 'It is finished (sold out).', "C'est fini (épuisé).", None, None),
    ('Enwere m iko abụọ.', 'I have two cups.', "J'ai deux tasses.", None, None),
    ('Ị nwere ego?', 'Do you have money?', "As-tu de l'argent ?", None, None),
], [
    (1, m(None, 'Adaeze comes into the shop. What does she ask?', 'Adaeze entre dans la boutique. Que demande-t-elle ?', 'Do you have soap?',
          ['Do you have soap?', 'Do you want soap?', 'Where is the soap?', 'Who has soap?'], ['As-tu du savon ?', 'Veux-tu du savon ?', 'Où est le savon ?', 'Qui a du savon ?'],
          talk=talk('ada', 'Ị nwere ncha?', False, 'Ọ dị mma!'))),
    (4, shop(None, 'Ee, ị nwere ya! Nye m ncha.', 'soap', 'woman', ['bread', 'eggs', 'sugar'], 'You have it: give her the soap.', 'Tu en as : donne-lui le savon.')),
    (8, m(None, 'Ugo asks for sugar, but the sugar is finished. What do you say?', 'Ugo demande du sucre, mais il n\'y en a plus. Que dis-tu ?', 'Ọ gwụla.',
          ['Ọ gwụla.', 'Enwere m ego.', 'Achọrọ m ya.', 'Ọ bụ ya!'])),
    (11, shop(None, 'Ọ dị mma. Nye m akwa.', 'eggs', 'ugo', ['sugar', 'oil', 'rice'], 'No sugar? Then the eggs.', 'Pas de sucre ? Alors les œufs.')),
    (14, pay(None, 'Enwere m ji. Ọ bụ naira iri atọ.', 30, 'elder', 'Ichie brought yams: pay three ₦10 notes.', 'Ichie a apporté des ignames : paie trois billets de 10 ₦.')),
    (17, m(None, 'Obinna wants bread but has no money. What does he say?', "Obinna veut du pain mais n'a pas d'argent. Que dit-il ?", "I don't have money!",
           ["I don't have money!", 'I have money!', 'I want money!', 'The money is finished!'], ["Je n'ai pas d'argent !", "J'ai de l'argent !", "Je veux de l'argent !", "L'argent est fini !"],
           talk=talk('obinna', 'Enweghị m ego!', False, 'Ndo!'))),
    (20, shop(None, 'Were achịcha a, nye Obinna.', 'bread', 'ugo', ['soap', 'oil', 'eggs'], 'Ugo pays for Obinna: give him the bread.', 'Ugo paie pour Obinna : donne-lui le pain.')),
])

P = 'ig-s4b3-'
H3 = topic(P, [
    ('zụta', 'buy', 'acheter', None, None),
    ('ree', 'sell', 'vendre', None, None),
    ('Achọrọ m ịzụta ncha.', 'I want to buy soap.', 'Je veux acheter du savon.', '"Ịzụta" = to buy.', '« Ịzụta » = acheter.'),
    ('A na m ere akwa.', 'I sell eggs.', 'Je vends des œufs.', None, None),
    ('Gịnị ka ị na-ere?', 'What do you sell?', 'Que vends-tu ?', None, None),
    ('Ọnụ ahịa ya ole?', 'What is its price?', 'Quel est son prix ?', '"Ọnụ ahịa" = price (mouth of the market).', '« Ọnụ ahịa » = prix (bouche du marché).'),
    ('Zụta ya!', 'Buy it!', 'Achète-le !', None, None),
    ('onye ahịa', 'trader, customer', 'commerçant, client', None, None),
], [
    (1, m(None, 'A new customer asks Emeka something. What?', "Un nouveau client demande quelque chose à Emeka. Quoi ?", 'What do you sell?',
          ['What do you sell?', 'What do you buy?', 'Where do you live?', 'How old are you?'], ['Que vends-tu ?', "Qu'achètes-tu ?", 'Où habites-tu ?', 'Quel âge as-tu ?'],
          talk=talk('ugo', 'Gịnị ka ị na-ere?', False, 'Ọ dị mma!'))),
    (5, shop(None, 'Achọrọ m ịzụta osikapa.', 'rice', 'woman', ['bread', 'sugar', 'soap'], '"Ịzụta osikapa" = to buy rice.', '« Ịzụta osikapa » = acheter du riz.')),
    (9, pay(None, 'Ọnụ ahịa ya bụ naira iri ise.', 50, 'elder', 'The price is fifty: pay five notes.', 'Le prix est cinquante : paie cinq billets.')),
    (13, shop(None, 'Achọrọ m ịzụta mmanụ na shuga… mba, naanị mmanụ.', 'oil', 'ugo', ['sugar', 'eggs', 'rice'],
              '"Naanị" = only: only the oil.', '« Naanị » = seulement : seulement l\'huile.')),
    (17, put(None, 'Tinye osikapa n\'ime nkata.', 'rice', 'basket', 'woman', [('rice', 'shelf'), ('soap', 'basket'), ('bread', 'bench')],
             'Put the rice she bought in her basket.', 'Mets le riz qu\'elle a acheté dans son panier.')),
    (20, pay(None, 'A na m ere ji. Nye m naira iri asaa.', 70, 'elder', 'Ichie sells yams to the shop: seventy naira.', 'Ichie vend des ignames à la boutique : soixante-dix nairas.')),
])

P = 'ig-s4b4-'
H4 = topic(P, [
    ('nke m', 'mine', 'le mien', None, None),
    ('nke gị', 'yours', 'le tien', None, None),
    ('nke ya', 'his, hers', 'le sien', None, None),
    ('nke anyị', 'ours', 'le nôtre', None, None),
    ('Nke a bụ nke m.', 'This is mine.', "C'est à moi.", None, None),
    ('Nke ahụ bụ nke gị?', 'Is that yours?', "C'est à toi ?", None, None),
    ('Ọ bụ nke Ugo.', "It is Ugo's.", "C'est à Ugo.", '"Nke Ugo" = Ugo\'s (the one of Ugo).', '« Nke Ugo » = celui d\'Ugo.'),
    ('Ọ bụghị nke m.', 'It is not mine.', "Ce n'est pas à moi.", None, None),
], [
    (1, m(None, 'Ugo left a bag in the shop. You hold it up. What do you ask?', 'Ugo a laissé un sac dans la boutique. Tu le montres. Que demandes-tu ?', 'Nke ahụ bụ nke gị?',
          ['Nke ahụ bụ nke gị?', 'Nke a bụ nke m.', 'Ọ gwụla.', 'Gịnị ka ị na-ere?'], talk=talk('ugo', 'Ee! Ọ bụ nke m!', True, 'Daalụ!'))),
    (5, put(None, 'Nke a bụ nke m. Tinye ncha n\'ime nkata m.', 'soap', 'basket', 'woman', [('soap', 'shelf'), ('bread', 'basket'), ('eggs', 'bench')],
            'Her soap goes in her basket.', 'Son savon va dans son panier.')),
    (9, shop(None, 'Iko uhie bụ nke m. Nye m ya.', 'cup_red', 'ugo', ['cup_black', 'cup_white', 'cup_yellow'], 'The red cup is his: give it.', 'La tasse rouge est à lui : donne-la.')),
    (13, m(None, 'Obinna picks up the black cup. Whose is it? Ichie says…', 'Obinna prend la tasse noire. À qui est-elle ? Ichie dit…', "It is not yours, it is mine!",
           ["It is not yours, it is mine!", "It is yours, take it!", "It is Ugo's bread!", 'It is finished!'],
           ["Ce n'est pas à toi, c'est à moi !", "C'est à toi, prends-la !", "C'est le pain d'Ugo !", "C'est fini !"],
           talk=talk('elder', 'Ọ bụghị nke gị, ọ bụ nke m!', False, 'Ndo, Nna anyị!'))),
    (16, shop(None, 'Nye m iko oji, ọ bụ nke m.', 'cup_black', 'elder', ['cup_red', 'cup_yellow', 'cup_white'], 'Give Ichie his black cup.', 'Donne à Ichie sa tasse noire.')),
    (20, put(None, 'Nke a bụ nke anyị niile. Tinye achịcha n\'elu tebụl.', 'bread', 'shelf', 'ugo', [('bread', 'bench'), ('rice', 'shelf'), ('oil', 'basket')],
             '"Nke anyị niile" = for all of us: the bread goes on the table to share.', '« Nke anyị niile » = à nous tous : le pain va sur la table pour partager.')),
])

P = 'ig-s4b6-'
HD = day(P, [
    (1, m(None, 'Busy morning at the shop! Emeka leaves you in charge. What does he say?', 'Matinée chargée à la boutique ! Emeka te confie la boutique. Que dit-il ?',
          'Sell well! I am going to the market.', ['Sell well! I am going to the market.', 'Close the shop and sleep.', 'Buy everything!', 'Give everything away!'],
          ['Vends bien ! Je vais au marché.', 'Ferme la boutique et dors.', 'Achète tout !', 'Donne tout !'],
          ex='"Ree nke ọma" = sell well, "a na m aga ahịa" = I am going to the market.', exf='« Ree nke ọma » = vends bien, « a na m aga ahịa » = je vais au marché.')),
    (4, shop(None, 'Achọrọ m ịzụta akwa.', 'eggs', 'woman', ['bread', 'soap', 'oil'], 'Eggs for Adaeze.', 'Des œufs pour Adaeze.')),
    (7, pay(None, 'Ọ bụ naira iri anọ.', 40, 'elder', 'Pay Ichie forty naira for the delivery.', 'Paie quarante nairas à Ichie pour la livraison.')),
    (10, shop(None, 'Achọghị m achịcha. Enwere m ego maka shuga.', 'sugar', 'ugo', ['bread', 'rice', 'eggs'], '"Maka shuga" = for sugar.', '« Maka shuga » = pour du sucre.')),
    (13, put(None, 'Nke a bụ nke m. Tinye mmanụ n\'okpuru oche.', 'oil', 'bench', 'woman', [('oil', 'shelf'), ('sugar', 'bench'), ('rice', 'basket')],
             'Her oil goes under the bench until she comes back.', 'Son huile va sous le banc en attendant son retour.')),
    (16, shop(None, 'Ị nwere iko edo? Achọrọ m ya.', 'cup_yellow', 'obinna', ['cup_red', 'cup_white', 'cup_black'], 'Obinna wants the yellow cup.', 'Obinna veut la tasse jaune.')),
    (19, m(None, 'Emeka comes back. What does he ask you?', 'Emeka revient. Que te demande-t-il ?', 'Did you sell well?',
           ['Did you sell well?', 'Did you sleep well?', 'Are you hungry?', 'Who are you?'], ['As-tu bien vendu ?', 'As-tu bien dormi ?', 'As-tu faim ?', 'Qui es-tu ?'],
           ex='"Ị rere nke ọma?" = did you sell well? ("rere" = sold).', exf='« Ị rere nke ọma ? » = as-tu bien vendu ? (« rere » = vendu).')),
], [H1, H2, H3, H4])
HR = revision('ig-s4br-', [H1, H2, H3, H4])
HB = boss('ig-s4bf-',
          m(None, "Emeka's test: a whole day alone at the shop. He asks you first…", "L'épreuve d'Emeka : une journée seul à la boutique. Il te demande d'abord…",
            'Do you have everything you need?', ['Do you have everything you need?', 'Do you want to go home?', 'Is this yours?', 'What do you sell?'],
            ['As-tu tout ce qu\'il te faut ?', 'Veux-tu rentrer ?', "C'est à toi ?", 'Que vends-tu ?'],
            ex='"Ị nwere ihe niile ị chọrọ?" = do you have everything you want?', exf='« Ị nwere ihe niile ị chọrọ ? » = as-tu tout ce que tu veux ?'),
          m(None, 'The day went well. What does Emeka say?', "La journée s'est bien passée. Que dit Emeka ?", 'You sold well! The shop is yours today.',
            ['You sold well! The shop is yours today.', 'You sold nothing.', 'Give me my money back.', 'The shop is closed forever.'],
            ['Tu as bien vendu ! La boutique est à toi aujourd\'hui.', "Tu n'as rien vendu.", 'Rends-moi mon argent.', 'La boutique est fermée pour toujours.'],
            ex='"Ị rere nke ọma! Ụlọ ahịa bụ nke gị taa." = you sold well! The shop is yours today.', exf='« Ị rere nke ọma ! Ụlọ ahịa bụ nke gị taa. » = tu as bien vendu ! La boutique est à toi aujourd\'hui.'),
          [H1, H2, H3, H4], HD)

# ══ Section 3: Describing things ═════════════════════════════════════════════════════════════════════════
P = 'ig-s4c1-'
D1 = topic(P, [
    ('nnukwu', 'big', 'grand, gros', '"Nnukwu" comes before the thing: nnukwu iko = a big cup.', '« Nnukwu » se met avant la chose : nnukwu iko = une grande tasse.'),
    ('obere', 'small', 'petit', '"Obere" also comes first: obere iko = a small cup.', '« Obere » se met aussi avant : obere iko = une petite tasse.'),
    ('Ọ dị ukwu.', 'It is big.', "C'est grand.", '"Ọ dị" = it is (how it is), "ukwu" = big.', '« Ọ dị » = c\'est (comment), « ukwu » = grand.'),
    ('Ọ dị nta.', 'It is small.', "C'est petit.", None, None),
    ('nnukwu ji', 'a big yam', 'une grosse igname', None, None),
    ('obere nwa', 'a small child', 'un petit enfant', None, None),
    ('Ọ dị ukwu karịa.', 'It is bigger.', "C'est plus grand.", '"Karịa" = more than: bigger.', '« Karịa » = plus que : plus grand.'),
    ('ogologo', 'long, tall', 'long, grand', None, None),
], [
    (1, m(None, 'Ugo holds up two cups. "Nnukwu iko" is…', 'Ugo montre deux tasses. « Nnukwu iko » c\'est…', 'a big cup', ['a big cup', 'a small cup', 'a new cup', 'a red cup'],
          ['une grande tasse', 'une petite tasse', 'une tasse neuve', 'une tasse rouge'], talk=talk('ugo', 'Nnukwu iko ka obere iko?', False, 'Ọ dị mma!'))),
    (5, shop(None, 'Nye m iko uhie. Ọ dị ukwu.', 'cup_red', 'woman', ['cup_white', 'cup_black', 'cup_yellow'], 'The red one, the big one.', 'La rouge, la grande.')),
    (9, m(None, "Obinna is the tallest boy in the village. Ugo says he is…", 'Obinna est le plus grand garçon du village. Ugo dit qu\'il est…', 'ogologo',
          ['ogologo', 'obere', 'nta', 'ọhụrụ'], talk=talk('ugo', 'Obinna dị ogologo!', True, 'Ee!'))),
    (13, shop(None, 'Achọrọ m obere iko. Nke edo dị nta.', 'cup_yellow', 'elder', ['cup_red', 'cup_black', 'cup_white'], 'The small yellow one.', 'La petite jaune.')),
    (17, m(None, 'Ichie compares two yams. "Nke a dị ukwu karịa." He means…', 'Ichie compare deux ignames. « Nke a dị ukwu karịa. » Il veut dire…', 'This one is bigger.',
           ['This one is bigger.', 'This one is smaller.', 'This one is new.', 'This one is mine.'], ['Celle-ci est plus grosse.', 'Celle-ci est plus petite.', 'Celle-ci est neuve.', 'Celle-ci est à moi.'])),
    (20, put(None, 'Tinye nnukwu achịcha n\'ime nkata.', 'bread', 'basket', 'woman', [('bread', 'bench'), ('eggs', 'basket'), ('soap', 'shelf')],
             'The big bread goes in the basket.', 'Le gros pain va dans le panier.')),
])

P = 'ig-s4c2-'
D2 = topic(P, [
    ('ọhụrụ', 'new', 'nouveau, neuf', None, None),
    ('ochie', 'old (things)', 'vieux, usé', '"Ochie" is for old things: uwe ochie = an old shirt.', '« Ochie » pour les choses : uwe ochie = une vieille chemise.'),
    ('uwe ọhụrụ', 'a new shirt', 'une chemise neuve', None, None),
    ('uwe ochie', 'an old shirt', 'une vieille chemise', None, None),
    ('Ọ mara mma.', 'It is beautiful.', "C'est beau.", '"Mara mma" = be beautiful.', '« Mara mma » = être beau.'),
    ('Ọ dịghị mma.', 'It is not good.', "Ce n'est pas bien.", None, None),
    ('Ọ dị mma nke ukwuu.', 'It is very good.', "C'est très bien.", '"Nke ukwuu" = very much.', '« Nke ukwuu » = beaucoup, très.'),
    ('okpu ọhụrụ', 'a new cap', 'un bonnet neuf', None, None),
], [
    (1, m(None, 'At the cloth stall Adaeze points at your shirt. What does she say?', "À l'étal de tissus, Adaeze montre ta chemise. Que dit-elle ?", 'Your shirt is old!',
          ['Your shirt is old!', 'Your shirt is new!', 'Your shirt is big!', 'Your shirt is red!'], ['Ta chemise est vieille !', 'Ta chemise est neuve !', 'Ta chemise est grande !', 'Ta chemise est rouge !'],
          talk=talk('ada', 'Uwe gị dị ochie!', False, 'Ee!'))),
    (5, cloth(None, 'Achọrọ m uwe ọhụrụ.', 'uwe', 'ugo', ['akwa', 'okpu', 'shoes'], '"Uwe ọhụrụ" = a new shirt.', '« Uwe ọhụrụ » = une chemise neuve.')),
    (9, cloth(None, 'Nye m okpu ọhụrụ.', 'okpu', 'elder', ['uwe', 'ichafu', 'bag'], 'Ichie wants a new cap.', 'Ichie veut un bonnet neuf.')),
    (13, m(None, 'Adaeze tries on a head-tie. What do you tell her?', 'Adaeze essaie un foulard. Que lui dis-tu ?', 'Ọ mara mma!',
           ['Ọ mara mma!', 'Ọ dị ochie!', 'Ọ dịghị mma!', 'Ọ gwụla!'])),
    (16, cloth(None, 'Ọ mara mma! Nye m ichafu ahụ.', 'ichafu', 'woman', ['akwa', 'bag', 'shoes'], 'She takes the head-tie.', 'Elle prend le foulard.')),
    (20, cloth(None, 'Were ego. Daalụ!', 'money', 'woman', ['uwe', 'okpu', 'bag'], 'Take her money.', 'Prends son argent.')),
])

P = 'ig-s4c3-'
D3 = topic(P, [
    ('Ọ dị ọkụ.', 'It is hot.', "C'est chaud.", '"Ọkụ" = fire, so "ọ dị ọkụ" = it is hot.', '« Ọkụ » = feu, donc « ọ dị ọkụ » = c\'est chaud.'),
    ('Ọ dị oyi.', 'It is cold.', "C'est froid.", None, None),
    ('oyi', 'cold', 'froid', None, None),
    ('Oyi na-atụ m.', 'I am cold.', "J'ai froid.", '"Oyi na-atụ m" = cold is striking me.', '« Oyi na-atụ m » = le froid me frappe.'),
    ('Ahụ na-ekpo m ọkụ.', 'I am hot.', "J'ai chaud.", None, None),
    ('mmiri oyi', 'cold water', 'eau froide', None, None),
    ('ofe ọkụ', 'hot soup', 'soupe chaude', None, None),
    ('Ọ dị ụtọ.', 'It is tasty (sweet).', "C'est bon (sucré).", None, None),
], [
    (1, m(None, 'Nne tastes the soup and blows on it. What does she say?', 'Nne goûte la soupe et souffle dessus. Que dit-elle ?', 'It is hot!',
          ['It is hot!', 'It is cold!', 'It is small!', 'It is old!'], ["C'est chaud !", "C'est froid !", "C'est petit !", "C'est vieux !"],
          talk=talk('ada', 'Ọ dị ọkụ!', False, 'Ndo!'))),
    (5, cook(None, 'Ọ dị ọkụ! Weta mmiri oyi.', 'water', 'woman', ['salt', 'wood', 'plate'], 'Too hot: bring cold water.', "Trop chaud : apporte de l'eau froide.")),
    (9, cook(None, 'Ọkụ anaghị enwu. Weta nkụ.', 'wood', 'woman', ['water', 'salt', 'food'],
             'The fire is going out ("anaghị enwu" = not burning): bring firewood.', 'Le feu s\'éteint (« anaghị enwu » = ne brûle pas) : apporte du bois.')),
    (13, m(None, 'Ugo comes in from the harmattan wind, shivering. What does he say?', "Ugo rentre de l'harmattan en grelottant. Que dit-il ?", 'Oyi na-atụ m.',
           ['Oyi na-atụ m.', 'Ahụ na-ekpo m ọkụ.', 'Ọ dị ụtọ.', 'Ọ mara mma.'])),
    (17, cook(None, 'Ofe dị ọkụ, ọ dị ụtọ. Weta efere.', 'plate', 'woman', ['wood', 'pepper', 'water'], 'The soup is ready: bring the plates.', 'La soupe est prête : apporte les assiettes.')),
    (20, cook(None, 'Were nri, nọdụ ala, rie ya ka ọ dị ọkụ.', 'eat', 'woman', ['sit', 'water', 'salt'],
              '"Ka ọ dị ọkụ" = while it is hot: eat!', '« Ka ọ dị ọkụ » = tant que c\'est chaud : mange !')),
])

P = 'ig-s4c4-'
D4 = topic(P, [
    ('Ọ dị oke ọnụ.', 'It is too expensive.', "C'est trop cher.", '"Oke" = too much, "ọnụ" = price.', '« Oke » = trop, « ọnụ » = prix.'),
    ('Ọ dị ọnụ ala.', 'It is cheap.', "C'est bon marché.", '"Ọnụ ala" = low price.', '« Ọnụ ala » = prix bas.'),
    ('Belata ya.', 'Reduce it (lower the price).', 'Baisse le prix.', None, None),
    ('Nke a dị mma karịa.', 'This one is better.', 'Celui-ci est meilleur.', None, None),
    ('Ọ dị arọ.', 'It is heavy.', "C'est lourd.", None, None),
    ('Ọ dị mfe.', 'It is light (easy).', "C'est léger (facile).", None, None),
    ('Nke ọ bụla', 'any one, each one', "n'importe lequel", None, None),
    ('Ọ ga-ezu.', 'It will be enough.', 'Ça suffira.', None, None),
], [
    (1, m(None, 'A trader asks a hundred naira for one bread. What does Adaeze say?', 'Un commerçant demande cent nairas pour un pain. Que dit Adaeze ?', 'It is too expensive!',
          ['It is too expensive!', 'It is cheap!', 'It is heavy!', 'It is hot!'], ["C'est trop cher !", "C'est bon marché !", "C'est lourd !", "C'est chaud !"],
          talk=talk('ada', 'Ọ dị oke ọnụ! Belata ya.', False, 'Ọ dị mma…'))),
    (4, pay(None, 'Ọ dị ọnụ ala taa: naira iri abụọ.', 20, 'elder', 'Cheap today: twenty naira.', "Bon marché aujourd'hui : vingt nairas.")),
    (8, put(None, 'Osikapa dị arọ. Tinye ya n\'okpuru oche.', 'rice', 'bench', 'ugo', [('rice', 'shelf'), ('oil', 'bench'), ('soap', 'basket')],
            'The rice is heavy: put it under the bench.', 'Le riz est lourd : mets-le sous le banc.')),
    (12, put(None, 'Achịcha dị mfe. Tinye ya n\'elu tebụl.', 'bread', 'shelf', 'woman', [('bread', 'basket'), ('eggs', 'shelf'), ('sugar', 'bench')],
             'Bread is light: it goes on the table.', 'Le pain est léger : il va sur la table.')),
    (16, shop(None, 'Nke a dị mma karịa. Nye m iko ọcha.', 'cup_white', 'elder', ['cup_red', 'cup_black', 'cup_yellow'], 'The white cup is better.', 'La tasse blanche est meilleure.')),
    (20, pay(None, 'Belata ya? Ọ dị mma: naira iri isii.', 60, 'woman', 'The price came down to sixty: pay six notes.', 'Le prix est descendu à soixante : paie six billets.')),
])

P = 'ig-s4c6-'
DD = day(P, [
    (1, m(None, 'Market morning in the harmattan. Ugo is shivering. What does he say?', "Matin de marché pendant l'harmattan. Ugo grelotte. Que dit-il ?", 'I am cold!',
          ['I am cold!', 'I am hot!', 'It is cheap!', 'It is beautiful!'], ["J'ai froid !", "J'ai chaud !", "C'est bon marché !", "C'est beau !"],
          talk=talk('ugo', 'Oyi na-atụ m!', False, 'Ndo!'))),
    (4, cloth(None, 'Ugo, zụta uwe ọhụrụ. Nye m uwe ahụ.', 'uwe', 'ugo', ['akwa', 'okpu', 'ichafu'], 'Ugo buys a new, warm shirt.', 'Ugo achète une chemise neuve et chaude.')),
    (7, cloth(None, 'Were ego.', 'money', 'ugo', ['uwe', 'bag', 'shoes'], 'Take his money.', 'Prends son argent.')),
    (10, shop(None, 'Achọrọ m nnukwu iko. Nye m iko oji.', 'cup_black', 'woman', ['cup_red', 'cup_white', 'cup_yellow'], 'The big black cup.', 'La grande tasse noire.')),
    (13, pay(None, 'Ọ dị ọnụ ala: naira iri atọ.', 30, 'elder', 'Cheap: thirty.', 'Bon marché : trente.')),
    (16, cook(None, 'Ofe dị ọkụ. Weta efere.', 'plate', 'woman', ['water', 'wood', 'salt'], 'Back home, the soup is hot.', 'De retour, la soupe est chaude.')),
    (19, cook(None, 'Were nri, rie ya. Ọ dị ụtọ!', 'eat', 'woman', ['sit', 'pepper', 'water'], 'Eat while it is hot.', 'Mange tant que c\'est chaud.')),
], [D1, D2, D3, D4])
DR = revision('ig-s4cr-', [D1, D2, D3, D4])
DB = boss('ig-s4cf-',
          m(None, "Emeka's describing test. He holds up a big new red cup. Which describes it?", "L'épreuve d'Emeka. Il montre une grande tasse rouge neuve. Qu'est-ce qui la décrit ?",
            'nnukwu iko uhie ọhụrụ', ['nnukwu iko uhie ọhụrụ', 'obere iko ọcha ochie', 'nnukwu iko oji ochie', 'obere iko edo ọhụrụ']),
          m(None, 'You described everything. What does Emeka say?', 'Tu as tout décrit. Que dit Emeka ?', 'Your Igbo is beautiful!',
            ['Your Igbo is beautiful!', 'Your Igbo is old!', 'Your Igbo is cheap!', 'Your Igbo is cold!'],
            ['Ton igbo est beau !', 'Ton igbo est vieux !', 'Ton igbo est bon marché !', 'Ton igbo est froid !'],
            ex='"Igbo gị mara mma!" = your Igbo is beautiful!', exf='« Igbo gị mara mma ! » = ton igbo est beau !'),
          [D1, D2, D3, D4], DD)

SECTIONS = {
    2: [('ig-s4b-1', 'Achọrọ m: I want', 'Achọrọ m : je veux', H1),
        ('ig-s4b-2', 'Enwere m: I have', "Enwere m : j'ai", H2),
        ('ig-s4b-3', 'Zụta na ree: buy and sell', 'Zụta na ree : acheter et vendre', H3),
        ('ig-s4b-4', 'Nke m, nke gị: mine and yours', 'Nke m, nke gị : le mien, le tien', H4),
        ('ig-s4b-5', 'Revision: the want-and-have chest', 'Révision : le coffre du vouloir et de l\'avoir', HR),
        ('ig-s4b-6', 'A busy day at the shop', 'Une journée chargée à la boutique', HD),
        ('ig-s4b-7', "Emeka's shop day test", "L'épreuve d'Emeka", HB)],
    3: [('ig-s4c-1', 'Nnukwu na obere: big and small', 'Nnukwu na obere : grand et petit', D1),
        ('ig-s4c-2', 'Ọhụrụ na ochie: new and old', 'Ọhụrụ na ochie : neuf et vieux', D2),
        ('ig-s4c-3', 'Ọkụ na oyi: hot and cold', 'Ọkụ na oyi : chaud et froid', D3),
        ('ig-s4c-4', 'Dear or cheap, heavy or light', 'Cher ou bon marché, lourd ou léger', D4),
        ('ig-s4c-5', 'Revision: the describing chest', 'Révision : le coffre des descriptions', DR),
        ('ig-s4c-6', 'Harmattan market day', "Jour de marché pendant l'harmattan", DD),
        ('ig-s4c-7', "Emeka's describing test", "L'épreuve des descriptions d'Emeka", DB)],
}
CAST2 = [('ugo', 'Achọrọ m achịcha!', 'I want bread!', 'Je veux du pain !', 'Say what you want', 'Dis ce que tu veux'),
         ('ada', 'Ị nwere ncha?', 'Do you have soap?', 'As-tu du savon ?', 'Say what you have', 'Dis ce que tu as'),
         ('ugo', 'Gịnị ka ị na-ere?', 'What do you sell?', 'Que vends-tu ?', 'Buy and sell', 'Acheter et vendre'),
         ('ichie', 'Ọ bụ nke m!', 'It is mine!', "C'est à moi !", 'Mine and yours', 'Le mien et le tien'),
         (None, 'Meghee akpati!', 'Open the chest!', 'Ouvre le coffre !', 'Revise want and have', 'Révise vouloir et avoir'),
         ('ada', 'Ree nke ọma!', 'Sell well!', 'Vends bien !', 'A busy day at the shop', 'Une journée chargée'),
         ('ichie', 'Ị nwere ihe niile?', 'Do you have everything?', 'As-tu tout ?', "Pass Emeka's shop day test", "Réussis l'épreuve d'Emeka")]
CAST3 = [('ugo', 'Nnukwu iko ka obere iko?', 'Big cup or small cup?', 'Grande ou petite tasse ?', 'Big and small', 'Grand et petit'),
         ('ada', 'Uwe gị dị ochie!', 'Your shirt is old!', 'Ta chemise est vieille !', 'New and old', 'Neuf et vieux'),
         ('ada', 'Ọ dị ọkụ!', 'It is hot!', "C'est chaud !", 'Hot and cold', 'Chaud et froid'),
         ('ada', 'Ọ dị oke ọnụ!', 'Too expensive!', 'Trop cher !', 'Dear or cheap, heavy or light', 'Cher ou bon marché'),
         (None, 'Meghee akpati!', 'Open the chest!', 'Ouvre le coffre !', 'Revise the describing words', 'Révise les descriptions'),
         ('ugo', 'Oyi na-atụ m!', 'I am cold!', "J'ai froid !", 'A harmattan market day', "Un jour de marché pendant l'harmattan"),
         ('obinna', 'Kọwaa ya!', 'Describe it!', 'Décris-le !', "Pass Emeka's describing test", "Réussis l'épreuve des descriptions")]

if __name__ == '__main__':
    kit.write(START, END, AFTER, 4, SECTIONS)
    kit.casts(4, 2, CAST2)
    kit.casts(4, 3, CAST3)
