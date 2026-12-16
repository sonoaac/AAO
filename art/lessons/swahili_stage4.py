"""Swahili stage 4, Duka la Mama Rehema (the corner shop): 3 sections x 7 lessons (12/13, notes/swahili-plan.md).
You mind Mama Rehema's duka (scene 'shop', art/blender/swahili_scene.py shop): customers ask for things, cups by colour,
deliveries paid with 10-shilling coins (Swahili tens: ishirini, thelathini, arobaini, hamsini ...), things put on / in / under.
  1 Buying, colours and prices      2 I want, I have (nataka / sitaki, nina / sina, nunua / uza, kuna / hakuna / imekwisha)
  3 Describing things (kubwa / ndogo + mpya / kuukuu at the kanga stall, moto / baridi in the kitchen, ghali / rahisi, nzito / nyepesi)
Run AFTER swahili_stage3.py:  python art/lessons/swahili_stage4.py   (every line needs native review)
Colours agree with the noun: kikombe chekundu (red cup), cheupe (white), cheusi (black); njano (yellow) does not change
(kikombe cha njano). Adjectives come AFTER the noun. With n- nouns (kanga, kofia) the adjective is plain: kanga kubwa."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('sk', HERE / 'swahili_kit.py')
sk = importlib.util.module_from_spec(spec); spec.loader.exec_module(sk)
spec3 = importlib.util.spec_from_file_location('s3', HERE / 'swahili_stage3.py')
s3 = importlib.util.module_from_spec(spec3); spec3.loader.exec_module(s3)
m, ty, talk, act, WHO = sk.m, sk.ty, sk.talk, sk.act, sk.WHO
topic, day, revision, boss = sk.topic, sk.day, sk.revision, sk.boss
cook = s3.cook
START, END = '  // >>> stage-4 (art/lessons/swahili_stage4.py)', '  // <<< stage-4'

# ── scene helpers: labels must match SHOP_ACTIONS / CLOTH_ACTIONS (same as hausa_stage4.py) ───────────────────────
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
    return m(i, f'{WHO[npc]} brought things for the shop and says: "{line}" Pay with 10-shilling coins.',
             f'{WHO[npc]} a livré la boutique et dit : « {line} » Paie avec des pièces de 10 shillings.',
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


# ══ Section 1: buying, colours and prices ═════════════════════════════════════════════════════════════════════
A = 'sw-k4a1-'
A1 = topic(A, [
    ('Duka', 'Shop', 'Boutique', '"Duka" = a shop; the shopkeeper is "mwenye duka" (the one with the shop).',
     "« Duka » = une boutique ; le boutiquier est « mwenye duka » (celui qui a la boutique)."),
    ('Sabuni', 'Soap', 'Savon', None, None),
    ('Mkate', 'Bread', 'Pain', None, None),
    ('Mayai', 'Eggs', 'Œufs', '"Yai" = one egg, "mayai" = eggs.', "« Yai » = un œuf, « mayai » = des œufs."),
    ('Mafuta', 'Oil', 'Huile', None, None),
    ('Mchele', 'Rice (uncooked)', 'Riz (cru)', '"Mchele" = rice you buy; cooked rice is "wali". Swahili has two words!',
     "« Mchele » = le riz qu'on achète ; le riz cuit, c'est « wali ». Le swahili a deux mots !"),
    ('Sukari', 'Sugar', 'Sucre', None, None),
], [
    (1, shop(None, 'Tafadhali, nipe sabuni.', 'soap', 'woman', ['bread', 'eggs', 'oil'], '"Sabuni" = soap.', "« Sabuni » = savon.")),
    (4, shop(None, 'Nataka mkate.', 'bread', 'ugo', ['soap', 'rice', 'sugar'], '"Mkate" = bread: for chai in the morning.', "« Mkate » = pain : pour le chai du matin.")),
    (7, shop(None, 'Nipe mayai, mwanangu.', 'eggs', 'elder', ['soap', 'oil', 'rice'], '"Mayai" = eggs.', "« Mayai » = œufs.")),
    (10, shop(None, 'Mafuta, tafadhali.', 'oil', 'woman', ['bread', 'eggs', 'sugar'], '"Mafuta" = oil.', "« Mafuta » = huile.")),
    (13, m(None, 'Mama cooks rice for dinner. Which word for the cooked rice?', 'Maman cuit du riz pour le dîner. Quel mot pour le riz cuit ?', 'Wali',
           ['Wali', 'Mchele', 'Mkate', 'Sukari'], ex='Mchele = rice in the bag; wali = cooked rice on the plate.', exf="Mchele = le riz dans le sac ; wali = le riz cuit dans l'assiette.")),
    (16, shop(None, 'Nipe mchele, tafadhali.', 'rice', 'ugo', ['soap', 'eggs', 'sugar'], '"Mchele" = rice (to cook).', "« Mchele » = riz (à cuire).")),
    (19, shop(None, 'Na sukari kwa chai.', 'sugar', 'elder', ['bread', 'oil', 'rice'], '"Na sukari" = and sugar, "kwa chai" = for the tea.', "« Na sukari » = et du sucre, « kwa chai » = pour le thé.")),
])

A = 'sw-k4a2-'
A2 = topic(A, [
    ('Rangi', 'Colour', 'Couleur', None, None),
    ('Chekundu', 'Red (for a ki- thing)', 'Rouge (chose en ki-)', '"-ekundu" = red; with kikombe it becomes chekundu.', "« -ekundu » = rouge ; avec kikombe, ça donne chekundu."),
    ('Cheupe', 'White (for a ki- thing)', 'Blanc (chose en ki-)', None, None),
    ('Cheusi', 'Black (for a ki- thing)', 'Noir (chose en ki-)', None, None),
    ('Njano', 'Yellow', 'Jaune', '"Njano" = yellow; it never changes: kikombe cha njano = a cup of yellow.', "« Njano » = jaune ; il ne change pas : kikombe cha njano."),
    ('Kikombe', 'Cup', 'Tasse', None, None),
], [
    (2, shop(None, 'Nipe kikombe chekundu.', 'cup_red', 'woman', ['cup_white', 'cup_black', 'cup_yellow'], '"Kikombe chekundu" = the red cup: the colour comes AFTER the thing.',
             "« Kikombe chekundu » = la tasse rouge : la couleur vient APRÈS la chose.")),
    (6, shop(None, 'Nataka kikombe cheupe.', 'cup_white', 'ugo', ['cup_red', 'cup_black', 'cup_yellow'], '"Cheupe" = white.', "« Cheupe » = blanc.")),
    (10, shop(None, 'Kikombe cheusi, tafadhali.', 'cup_black', 'elder', ['cup_red', 'cup_white', 'cup_yellow'], '"Cheusi" = black.', "« Cheusi » = noir.")),
    (13, m(None, 'Why "kikombe chekundu" but "kanga nyekundu"?', 'Pourquoi « kikombe chekundu » mais « kanga nyekundu » ?', 'The colour agrees with the thing',
           ['The colour agrees with the thing', 'One is a mistake', 'They are different colours', 'It depends on the day'],
           ["La couleur s'accorde avec la chose", "L'un est une erreur", 'Ce sont des couleurs différentes', 'Ça dépend du jour'],
           ex='Swahili adjectives take the class of the noun: ki- things (kikombe) -> chekundu; n- things (kanga) -> nyekundu.',
           exf="Les adjectifs swahili prennent la classe du nom : ki- (kikombe) -> chekundu ; n- (kanga) -> nyekundu.")),
    (16, shop(None, 'Nipe kikombe cha njano.', 'cup_yellow', 'woman', ['cup_red', 'cup_white', 'cup_black'], '"Cha njano" = (of) yellow.', "« Cha njano » = jaune.")),
])

A = 'sw-k4a3-'
A3 = topic(A, [
    ('Thelathini', 'Thirty', 'Trente', None, None),
    ('Arobaini', 'Forty', 'Quarante', None, None),
    ('Hamsini', 'Fifty', 'Cinquante', None, None),
    ('Sitini', 'Sixty', 'Soixante', None, None),
    ('Sabini', 'Seventy', 'Soixante-dix', None, None),
    ('Themanini', 'Eighty', 'Quatre-vingts', None, None),
], [
    (2, pay(None, 'Shilingi ishirini, tafadhali.', 20, 'ugo', '"Ishirini" = twenty: two coins of ten.', "« Ishirini » = vingt : deux pièces de dix.")),
    (5, pay(None, 'Ni shilingi thelathini.', 30, 'woman', '"Thelathini" = thirty.', "« Thelathini » = trente.")),
    (8, pay(None, 'Shilingi arobaini.', 40, 'elder', '"Arobaini" = forty.', "« Arobaini » = quarante.")),
    (11, m(None, 'Most Swahili tens (thelathini, arobaini, hamsini) come from which language?', 'La plupart des dizaines (thelathini, arobaini, hamsini) viennent de quelle langue ?', 'Arabic',
           ['Arabic', 'English', 'Portuguese', 'Chinese'], ['Arabe', 'Anglais', 'Portugais', 'Chinois'],
           ex='Centuries of trade across the Indian Ocean gave Swahili many Arabic words: the tens, kitabu (book), dunia (world).',
           exf="Des siècles de commerce dans l'océan Indien ont donné au swahili beaucoup de mots arabes : les dizaines, kitabu, dunia.")),
    (14, pay(None, 'Shilingi hamsini, tafadhali.', 50, 'ugo', '"Hamsini" = fifty.', "« Hamsini » = cinquante.")),
    (17, pay(None, 'Ni sitini.', 60, 'woman', '"Sitini" = sixty.', "« Sitini » = soixante.")),
    (20, pay(None, 'Shilingi themanini.', 80, 'elder', '"Themanini" = eighty. Big delivery!', "« Themanini » = quatre-vingts. Grosse livraison !")),
])

A = 'sw-k4a4-'
A4 = topic(A, [
    ('Juu ya', 'On top of', 'Sur', None, None),
    ('Ndani ya', 'Inside', 'Dans', None, None),
    ('Chini ya', 'Under', 'Sous', None, None),
    ('Kikapu', 'Basket', 'Panier', None, None),
    ('Benchi', 'Bench', 'Banc', None, None),
    ('Weka', 'Put', 'Mets', None, None),
], [
    (2, put(None, 'Weka sabuni juu ya meza.', 'soap', 'shelf', 'woman', [('soap', 'basket'), ('bread', 'shelf'), ('eggs', 'bench')],
            '"Juu ya meza" = on (top of) the table.', "« Juu ya meza » = sur la table.")),
    (6, put(None, 'Weka mayai ndani ya kikapu.', 'eggs', 'basket', 'ugo', [('eggs', 'shelf'), ('oil', 'basket'), ('soap', 'bench')],
            '"Ndani ya kikapu" = inside the basket.', "« Ndani ya kikapu » = dans le panier.")),
    (10, put(None, 'Weka mchele chini ya benchi.', 'rice', 'bench', 'elder', [('rice', 'basket'), ('sugar', 'bench'), ('bread', 'shelf')],
             '"Chini ya benchi" = under the bench.', "« Chini ya benchi » = sous le banc.")),
    (14, put(None, 'Weka mkate juu ya meza.', 'bread', 'shelf', 'woman', [('bread', 'bench'), ('eggs', 'shelf'), ('oil', 'basket')],
             'Bread on the table.', "Le pain sur la table.")),
    (18, put(None, 'Weka mafuta chini ya benchi.', 'oil', 'bench', 'ugo', [('oil', 'shelf'), ('soap', 'bench'), ('sugar', 'basket')],
             'Oil under the bench.', "L'huile sous le banc.")),
])

A5 = revision('sw-k4a5-', [A1, A2, A3, A4])

A6 = day('sw-k4a6-', [
    (1, m(None, 'Morning: Mama Rehema leaves you her duka. She says "Karibu dukani!" Where are you?', 'Le matin : Mama Rehema te confie sa boutique. Elle dit « Karibu dukani ! » Où es-tu ?', 'At the shop',
          ['At the shop', 'At school', 'At the market', 'At home'], ['À la boutique', "À l'école", 'Au marché', 'À la maison'])),
    (3, shop(None, 'Nipe mkate, tafadhali.', 'bread', 'ugo', ['soap', 'eggs', 'oil'], 'First customer: bread.', "Premier client : du pain.")),
    (6, shop(None, 'Kikombe chekundu.', 'cup_red', 'woman', ['cup_white', 'cup_black', 'cup_yellow'], 'The red cup.', "La tasse rouge.")),
    (9, pay(None, 'Shilingi arobaini.', 40, 'elder', 'Pay the delivery.', "Paie la livraison.")),
    (12, put(None, 'Weka mayai ndani ya kikapu.', 'eggs', 'basket', 'woman', [('eggs', 'shelf'), ('oil', 'basket'), ('soap', 'bench')], 'Eggs in the basket.', "Les œufs dans le panier.")),
    (15, shop(None, 'Na sukari kwa chai.', 'sugar', 'elder', ['bread', 'oil', 'rice'], 'Sugar for the elder.', "Du sucre pour l'ancien.")),
    (18, pay(None, 'Ni sabini.', 70, 'ugo', 'Seventy shillings.', "Soixante-dix shillings.")),
], [A1, A2, A3, A4])

A7 = boss('sw-k4a7-',
          shop(None, 'Mtihani wa duka! Nipe kikombe cheusi.', 'cup_black', 'elder', ['cup_red', 'cup_white', 'cup_yellow'], 'The shop test: the black cup.', "L'épreuve de la boutique : la tasse noire."),
          m(None, 'Mama Rehema: "Wewe ni mfanyabiashara!" What are you?', 'Mama Rehema : « Wewe ni mfanyabiashara ! » Que es-tu ?', 'A trader',
            ['A trader', 'A teacher', 'A fisherman', 'A guest'], ['Un commerçant', 'Un enseignant', 'Un pêcheur', 'Un invité'],
            ex='"Mfanyabiashara" = one who does business: a trader. Your new title!', exf="« Mfanyabiashara » = celui qui fait du commerce. Ton nouveau titre !"),
          [A1, A2, A3, A4], A6)

S1 = [('sw-k4a-1', 'Dukani: at the shop', 'Dukani : à la boutique', A1),
      ('sw-k4a-2', 'Rangi: colours', 'Rangi : les couleurs', A2),
      ('sw-k4a-3', 'Bei: prices in tens', 'Bei : les prix par dizaines', A3),
      ('sw-k4a-4', 'Juu, ndani, chini: on, in, under', 'Juu, ndani, chini : sur, dans, sous', A4),
      ('sw-k4a-5', 'Revision: the shop chest', 'Révision : le coffre de la boutique', A5),
      ('sw-k4a-6', 'Siku dukani: a day in the shop', 'Siku dukani : une journée à la boutique', A6),
      ('sw-k4a-7', 'Mtihani wa duka: the shop test', "Mtihani wa duka : l'épreuve de la boutique", A7)]

# ══ Section 2: I want, I have ═════════════════════════════════════════════════════════════════════════════════
A = 'sw-k4b1-'
B1 = topic(A, [
    ('Nataka', 'I want', 'Je veux', '"Na-taka" = I want (ni + taka shortened).', "« Na-taka » = je veux."),
    ('Sitaki', "I don't want", 'Je ne veux pas', '"Si-taki" = I do not want: si- for not, and -a becomes -i.', "« Si-taki » = je ne veux pas : si- pour ne pas, -a devient -i."),
    ('Unataka nini?', 'What do you want?', 'Que veux-tu ?', None, None),
    ('Kitu', 'Thing', 'Chose', None, None),
    ('Hiki', 'This one', 'Celui-ci', None, None),
    ('Kile', 'That one', 'Celui-là', None, None),
], [
    (1, m(None, 'Mama Rehema asks you something. What?', 'Mama Rehema te demande quelque chose. Quoi ?', 'What do you want?',
          ['What do you want?', 'Where do you live?', 'Who are you?', 'How old are you?'], ['Que veux-tu ?', 'Où habites-tu ?', 'Qui es-tu ?', 'Quel âge as-tu ?'],
          talk=talk('woman', 'Karibu! Unataka nini?', True, 'Nataka mkate!'))),
    (5, shop(None, 'Nataka hiki, kikombe cheupe.', 'cup_white', 'ugo', ['cup_red', 'cup_black', 'cup_yellow'], '"Hiki" = this one.', "« Hiki » = celui-ci.")),
    (9, m(None, 'Juma: "Sitaki chai, nataka maji." What does he want?', 'Juma : « Sitaki chai, nataka maji. » Que veut-il ?', 'Water, not tea',
          ['Water, not tea', 'Tea, not water', 'Both', 'Nothing'], ["De l'eau, pas de thé", "Du thé, pas d'eau", 'Les deux', 'Rien'], talk=talk('ugo', 'Sitaki chai, nataka maji.', False))),
    (13, ty(None, 'Tell Mama Rehema: I want bread.', 'Dis à Mama Rehema : je veux du pain.', 'Nataka mkate')),
    (17, shop(None, 'Sitaki mkate. Nataka mayai.', 'eggs', 'elder', ['bread', 'soap', 'oil'], 'Not bread: eggs!', "Pas de pain : des œufs !")),
])

A = 'sw-k4b2-'
B2 = topic(A, [
    ('Nina', 'I have', "J'ai", None, None),
    ('Sina', "I don't have", "Je n'ai pas", None, None),
    ('Una', 'You have', 'Tu as', None, None),
    ('Huna', "You don't have", "Tu n'as pas", None, None),
    ('Changu', 'My, mine (ki- thing)', 'Mon, le mien (chose en ki-)', '"Kikombe changu" = my cup; "chako" = your.', "« Kikombe changu » = ma tasse ; « chako » = ta."),
    ('Chako', 'Your, yours (ki- thing)', 'Ton, le tien (chose en ki-)', None, None),
], [
    (1, m(None, 'Juma: "Nina shilingi kumi tu." How much does he have?', 'Juma : « Nina shilingi kumi tu. » Combien a-t-il ?', 'Only 10 shillings',
          ['Only 10 shillings', '100 shillings', 'Nothing', '20 shillings'], ['Seulement 10 shillings', '100 shillings', 'Rien', '20 shillings'],
          ex='"Nina" = I have, "tu" = only.', exf="« Nina » = j'ai, « tu » = seulement.", talk=talk('ugo', 'Nina shilingi kumi tu.', False))),
    (5, m(None, 'Zawadi asks "Una kalamu?" You have none. What do you answer?', 'Zawadi demande « Una kalamu ? » Tu n\'en as pas. Que réponds-tu ?', 'Hapana, sina',
          ['Hapana, sina', 'Ndiyo, nina', 'Asante', 'Karibu'], talk=talk('woman', 'Una kalamu?', False))),
    (9, shop(None, 'Kikombe changu ni cha njano.', 'cup_yellow', 'woman', ['cup_red', 'cup_white', 'cup_black'], '"Kikombe changu" = my cup: give her the yellow one.', "« Kikombe changu » = ma tasse : donne-lui la jaune.")),
    (13, m(None, 'Is this cup mine or yours? Juma says "Hiki ni chako." Whose is it?', 'Cette tasse est à qui ? Juma dit « Hiki ni chako. » À qui est-elle ?', 'Yours',
           ['Yours', 'His', 'Mama Rehema\'s', 'Nobody\'s'], ['À toi', 'À lui', 'À Mama Rehema', "À personne"])),
    (17, ty(None, 'Say: I have money.', "Dis : j'ai de l'argent.", 'Nina pesa')),
])

A = 'sw-k4b3-'
B3 = topic(A, [
    ('Nunua', 'Buy', 'Acheter', None, None),
    ('Uza', 'Sell', 'Vendre', None, None),
    ('Nauza', 'I sell', 'Je vends', None, None),
    ('Ninanunua', 'I am buying', "J'achète", None, None),
    ('Mteja', 'Customer', 'Client', None, None),
    ('Chenji', 'Change (money)', 'Monnaie', '"Chenji" from English "change"; also "baki" (the rest).', "« Chenji » vient de l'anglais « change »."),
], [
    (1, m(None, 'Mama Rehema: "Nauza mkate na mayai." What does she do?', 'Mama Rehema : « Nauza mkate na mayai. » Que fait-elle ?', 'She sells bread and eggs',
          ['She sells bread and eggs', 'She buys bread and eggs', 'She eats bread and eggs', 'She cooks bread'], ['Elle vend du pain et des œufs', 'Elle achète du pain et des œufs', 'Elle mange du pain et des œufs', 'Elle cuit du pain'])),
    (5, shop(None, 'Ninanunua sabuni.', 'soap', 'woman', ['bread', 'oil', 'rice'], 'She is buying soap.', "Elle achète du savon.")),
    (9, m(None, 'A mteja comes in. Who is it?', 'Un mteja entre. Qui est-ce ?', 'A customer', ['A customer', 'A teacher', 'A thief', 'A drummer'], ['Un client', 'Un enseignant', 'Un voleur', 'Un tambourineur'])),
    (13, m(None, 'Juma pays 50 for 40 shillings of bread. What does he ask?', 'Juma paie 50 pour 40 shillings de pain. Que demande-t-il ?', 'Chenji yangu?',
           ['Chenji yangu?', 'Hodi?', 'Mambo?', 'Kwa heri?'], ex='"Chenji yangu?" = my change? He should get 10 back.', exf="« Chenji yangu ? » = ma monnaie ? Il doit recevoir 10.")),
    (17, pay(None, 'Ni shilingi thelathini.', 30, 'elder', 'Pay for what you bought.', "Paie ce que tu as acheté.")),
])

A = 'sw-k4b4-'
B4 = topic(A, [
    ('Kuna', 'There is', 'Il y a', None, None),
    ('Hakuna', 'There is not', "Il n'y a pas", '"Hakuna matata" = there are no problems: the famous phrase!', "« Hakuna matata » = il n'y a pas de problèmes : la phrase célèbre !"),
    ('Imekwisha', "It's finished", "C'est fini", '"Imekwisha" = it is finished, sold out.', "« Imekwisha » = c'est fini, épuisé."),
    ('Bado', 'Not yet, still', 'Pas encore, encore', None, None),
    ('Kesho', 'Tomorrow', 'Demain', None, None),
    ('Matata', 'Problems, trouble', 'Problèmes', None, None),
], [
    (1, m(None, '"Kuna mkate?" "Ndiyo, kuna." Is there bread?', '« Kuna mkate ? » « Ndiyo, kuna. » Y a-t-il du pain ?', 'Yes, there is',
          ['Yes, there is', 'No, there is not', 'It is finished', 'Tomorrow'], ['Oui, il y en a', "Non, il n'y en a pas", "C'est fini", 'Demain'])),
    (5, m(None, 'Mama Rehema: "Sukari imekwisha." What happened to the sugar?', 'Mama Rehema : « Sukari imekwisha. » Qu\'est-il arrivé au sucre ?', "It's sold out",
          ["It's sold out", "It's new", "It's cheap", "It's in the basket"], ['Il est épuisé', 'Il est neuf', 'Il est bon marché', 'Il est dans le panier'],
          talk=talk('woman', 'Pole, sukari imekwisha. Itakuja kesho.', False))),
    (9, shop(None, 'Kuna mafuta? Nipe.', 'oil', 'ugo', ['bread', 'eggs', 'sugar'], 'Is there oil? Give it.', "Il y a de l'huile ? Donne-la.")),
    (13, m(None, 'What does "Hakuna matata" mean?', 'Que veut dire « Hakuna matata » ?', 'No problems', ['No problems', 'Good morning', 'Very expensive', 'Come back'],
           ['Pas de problèmes', 'Bonjour', 'Très cher', 'Reviens'])),
    (17, m(None, '"Mayai bado hayajafika." Are the eggs here?', '« Mayai bado hayajafika. » Les œufs sont-ils là ?', 'Not yet', ['Not yet', 'Yes, all of them', 'They broke', 'They are sold'],
           ['Pas encore', 'Oui, tous', 'Ils sont cassés', 'Ils sont vendus'])),
])

B5 = revision('sw-k4b5-', [B1, B2, B3, B4])

B6 = day('sw-k4b6-', [
    (1, m(None, 'A busy shop day. A mteja asks "Kuna mkate?" Yes, there is:', 'Une journée chargée. Un client demande « Kuna mkate ? » Oui, il y en a :', 'Ndiyo, kuna',
          ['Ndiyo, kuna', 'Hakuna', 'Sina', 'Sitaki'], talk=talk('ugo', 'Kuna mkate?', False))),
    (4, shop(None, 'Nataka mkate.', 'bread', 'ugo', ['soap', 'rice', 'sugar'], 'Give the bread.', "Donne le pain.")),
    (7, m(None, 'Zawadi wants sugar, but it is sold out. You say:', 'Zawadi veut du sucre, mais il est épuisé. Tu dis :', 'Pole, sukari imekwisha',
          ['Pole, sukari imekwisha', 'Nina sukari nyingi', 'Karibu sana', 'Hodi'])),
    (10, shop(None, 'Basi, nipe mafuta.', 'oil', 'woman', ['bread', 'eggs', 'sugar'], '"Basi" = then, OK: she takes oil.', "« Basi » = alors : elle prend de l'huile.")),
    (13, pay(None, 'Ni shilingi hamsini.', 50, 'elder', 'Pay the delivery.', "Paie la livraison.")),
    (16, shop(None, 'Kikombe changu ni chekundu.', 'cup_red', 'elder', ['cup_white', 'cup_black', 'cup_yellow'], 'His cup is the red one.', "Sa tasse est la rouge.")),
    (19, m(None, 'Closing time. Mama Rehema: "Asante! Hakuna matata leo." How was the day?', "L'heure de fermer. Mama Rehema : « Asante ! Hakuna matata leo. » Comment était la journée ?", 'No problems',
           ['No problems', 'Very bad', 'Too short', 'Rainy'], ['Sans problème', 'Très mauvaise', 'Trop courte', 'Pluvieuse'])),
], [B1, B2, B3, B4])

B7 = boss('sw-k4b7-',
          m(None, 'The buying test. You want rice but have no money. What do you say?', "L'épreuve des achats. Tu veux du riz mais tu n'as pas d'argent. Que dis-tu ?", 'Nataka mchele, lakini sina pesa',
            ['Nataka mchele, lakini sina pesa', 'Nina mchele mwingi', 'Sitaki pesa', 'Hakuna matata'], ex='"Lakini" = but.', exf="« Lakini » = mais."),
          m(None, 'Mama Rehema laughs: "Unajua kununua!" What do you know?', 'Mama Rehema rit : « Unajua kununua ! » Que sais-tu ?', 'How to buy', ['How to buy', 'How to cook', 'How to sing', 'How to swim'],
            ['Acheter', 'Cuisiner', 'Chanter', 'Nager']),
          [B1, B2, B3, B4], B6)

S2 = [('sw-k4b-1', 'Nataka, sitaki: I want, I don\'t want', 'Nataka, sitaki : je veux, je ne veux pas', B1),
      ('sw-k4b-2', 'Nina, sina: I have, I don\'t have', "Nina, sina : j'ai, je n'ai pas", B2),
      ('sw-k4b-3', 'Nunua na uza: buying and selling', 'Nunua na uza : acheter et vendre', B3),
      ('sw-k4b-4', 'Kuna? Hakuna! Is there any?', "Kuna ? Hakuna ! Il y en a ?", B4),
      ('sw-k4b-5', 'Revision: the buying chest', 'Révision : le coffre des achats', B5),
      ('sw-k4b-6', 'Siku ya wateja: a busy shop day', 'Siku ya wateja : une journée chargée', B6),
      ('sw-k4b-7', 'Mtihani wa kununua: the buying test', "Mtihani wa kununua : l'épreuve des achats", B7)]

# ══ Section 3: describing things ═════════════════════════════════════════════════════════════════════════════
A = 'sw-k4c1-'
C1 = topic(A, [
    ('Kanga', 'Kanga cloth', 'Pagne kanga', '"Kanga" = the bright printed cloth of the coast; every kanga has a saying (jina) printed on it.',
     "« Kanga » = le tissu imprimé coloré de la côte ; chaque kanga porte un dicton (jina) imprimé."),
    ('Kubwa', 'Big', 'Grand', None, None),
    ('Ndogo', 'Small', 'Petit', '"-dogo" = small: kanga ndogo, mtoto mdogo.', "« -dogo » = petit : kanga ndogo, mtoto mdogo."),
    ('Kofia', 'Cap, hat', 'Bonnet, chapeau', None, None),
    ('Kilemba', 'Head-tie, turban', 'Foulard de tête, turban', None, None),
    ('Viatu', 'Shoes, sandals', 'Chaussures, sandales', None, None),
], [
    (1, cloth(None, 'Nipe kanga, tafadhali.', 'akwa', 'woman', ['okpu', 'shoes', 'ichafu'], '"Kanga" = the printed cloth.', "« Kanga » = le pagne imprimé.")),
    (4, cloth(None, 'Nataka kofia ndogo.', 'okpu', 'ugo', ['akwa', 'shoes', 'bag'], '"Kofia ndogo" = a small cap.', "« Kofia ndogo » = un petit bonnet.")),
    (7, m(None, 'What is printed on every kanga?', 'Qu\'est-ce qui est imprimé sur chaque kanga ?', 'A saying', ['A saying', 'A price', 'A map', 'A name of a shop'],
          ['Un dicton', 'Un prix', 'Une carte', "Un nom de boutique"], ex='Each kanga has a short saying, its "jina" (name), so the cloth can speak for the person who wears it.',
          exf="Chaque kanga porte un court dicton, son « jina » (nom) : le tissu parle pour celle qui le porte.")),
    (10, cloth(None, 'Nipe viatu.', 'shoes', 'elder', ['akwa', 'okpu', 'ichafu'], '"Viatu" = shoes, sandals.', "« Viatu » = chaussures.")),
    (13, cloth(None, 'Kilemba, tafadhali.', 'ichafu', 'woman', ['akwa', 'shoes', 'bag'], '"Kilemba" = head-tie.', "« Kilemba » = foulard.")),
    (16, m(None, 'Zawadi: "Kanga hii ni kubwa sana!" What is wrong?', 'Zawadi : « Kanga hii ni kubwa sana ! » Quel est le problème ?', 'It is too big',
           ['It is too big', 'It is too small', 'It is too old', 'It is too dear'], ['Il est trop grand', 'Il est trop petit', 'Il est trop vieux', 'Il est trop cher'])),
    (19, cloth(None, 'Chukua pesa.', 'money', 'ugo', ['akwa', 'okpu', 'shoes'], 'Take the money.', "Prends l'argent.")),
])

A = 'sw-k4c2-'
C2 = topic(A, [
    ('Mpya', 'New', 'Neuf, nouveau', None, None),
    ('Kuukuu', 'Old, worn (thing)', 'Vieux, usé (objet)', '"Kuukuu" = old and worn (for things); "mzee" is old for people.', "« Kuukuu » = vieux et usé (objets) ; « mzee » pour les personnes."),
    ('Nzuri', 'Nice, good', 'Beau, bon', None, None),
    ('Mbaya', 'Bad, ugly', 'Mauvais, laid', None, None),
    ('Shati', 'Shirt', 'Chemise', None, None),
    ('Pendeza', 'Look nice', 'Être joli', '"Umependeza!" = you look nice!', "« Umependeza ! » = tu es très beau / belle !"),
], [
    (1, m(None, 'Zawadi has a kanga mpya. What kind of kanga?', 'Zawadi a une kanga mpya. Quelle sorte de kanga ?', 'A new one', ['A new one', 'An old one', 'A small one', 'A red one'],
          ['Un neuf', 'Un vieux', 'Un petit', 'Un rouge'])),
    (5, cloth(None, 'Nataka shati jipya.', 'uwe', 'ugo', ['akwa', 'okpu', 'bag'], '"Shati jipya" = a new shirt (mpya changes to jipya with shati).', "« Shati jipya » = une chemise neuve.")),
    (9, m(None, 'You see your friend in a new kanga. What do you say?', 'Tu vois ton amie dans une nouvelle kanga. Que dis-tu ?', 'Umependeza!',
          ['Umependeza!', 'Pole!', 'Hodi!', 'Imekwisha!'], talk=talk('woman', 'Kanga yangu mpya!', True, 'Asante!'))),
    (13, m(None, 'Old sandals, worn out: viatu ...', 'De vieilles sandales usées : viatu ...', 'vikuukuu', ['vikuukuu', 'vipya', 'vizuri', 'vidogo'],
           ex='With vi- things (viatu) the adjective takes vi-: vikuukuu = old, vipya = new.', exf="Avec les choses en vi- (viatu), l'adjectif prend vi- : vikuukuu, vipya.")),
    (17, cloth(None, 'Mfuko huu ni mzuri. Nipe.', 'bag', 'elder', ['akwa', 'uwe', 'shoes'], '"Mfuko huu ni mzuri" = this bag is nice.', "« Mfuko huu ni mzuri » = ce sac est beau.")),
])

A = 'sw-k4c3-'
C3 = topic(A, [
    ('Baridi', 'Cold', 'Froid', None, None),
    ('Joto', 'Warmth, hot', 'Chaleur, chaud', None, None),
    ('Wali', 'Cooked rice', 'Riz cuit', None, None),
    ('Ugali', 'Maize porridge', 'Bouillie de maïs', '"Ugali" = the stiff maize porridge eaten all over East Africa.', "« Ugali » = la bouillie épaisse de maïs mangée dans toute l'Afrique de l'Est."),
    ('Chai', 'Tea', 'Thé', None, None),
    ('Barafu', 'Ice', 'Glace', None, None),
], [
    (1, m(None, 'Mama: "Chai ni moto sana!" How is the tea?', 'Maman : « Chai ni moto sana ! » Comment est le thé ?', 'Very hot', ['Very hot', 'Very cold', 'Very sweet', 'Very old'],
          ['Très chaud', 'Très froid', 'Très sucré', 'Très vieux'])),
    (4, cook(None, 'Wali umeiva. Ulete.', 'food', 'woman', ['plate', 'wood', 'pepper'], '"Wali umeiva" = the rice is cooked; "ulete" = bring it.', "« Wali umeiva » = le riz est cuit ; « ulete » = apporte-le.")),
    (8, m(None, 'Juma drinks maji baridi. What does he drink?', 'Juma boit du maji baridi. Que boit-il ?', 'Cold water', ['Cold water', 'Hot tea', 'Coconut milk', 'Coffee'],
          ['De l\'eau froide', 'Du thé chaud', 'Du lait de coco', 'Du café'])),
    (12, cook(None, 'Ni baridi. Lete kuni kwa moto.', 'wood', 'woman', ['salt', 'water', 'plate'], 'It is cold: bring firewood for the fire.', "Il fait froid : apporte du bois pour le feu.")),
    (16, cook(None, 'Ugali ni moto! Lete maji.', 'water', 'ugo', ['wood', 'plate', 'sit'], 'The ugali is hot: bring water.', "L'ugali est chaud : apporte de l'eau.")),
])

A = 'sw-k4c4-'
C4 = topic(A, [
    ('Ghali', 'Expensive', 'Cher', None, None),
    ('Rahisi', 'Cheap, easy', 'Bon marché, facile', '"Rahisi" = cheap AND easy.', "« Rahisi » = bon marché ET facile."),
    ('Nzito', 'Heavy', 'Lourd', None, None),
    ('Nyepesi', 'Light (not heavy)', 'Léger', None, None),
    ('Punguza', 'Reduce, lower', 'Baisse', '"Punguza bei" = lower the price.', "« Punguza bei » = baisse le prix."),
    ('Sana', 'Very', 'Très', None, None),
], [
    (1, m(None, 'The kanga is 2000 shillings. Zawadi says "Ghali sana!" What does she think?', 'La kanga coûte 2000 shillings. Zawadi dit « Ghali sana ! » Qu\'en pense-t-elle ?', 'Too expensive',
          ['Too expensive', 'Very cheap', 'Very nice', 'Too small'], ['Trop cher', 'Très bon marché', 'Très beau', 'Trop petit'], talk=talk('woman', 'Ghali sana! Punguza bei.', False))),
    (5, m(None, 'Zawadi says "Punguza bei!" What does she want?', 'Zawadi dit « Punguza bei ! » Que veut-elle ?', 'A lower price', ['A lower price', 'A bigger kanga', 'Her change', 'A bag'],
          ['Un prix plus bas', 'Une plus grande kanga', 'Sa monnaie', 'Un sac'])),
    (9, act(None, 'Kikapu ni kizito! Kibebe.', 'basket', 'woman', ['sit', 'water', 'kola'], '"Kizito" = heavy (ki- thing); "kibebe" = carry it.', "« Kizito » = lourd ; « kibebe » = porte-le.")),
    (13, m(None, 'Mkate ni shilingi kumi tu. Is it cheap?', 'Mkate ni shilingi kumi tu. Est-ce bon marché ?', 'Yes, rahisi', ['Yes, rahisi', 'No, ghali', 'No, nzito', 'Yes, mpya'],
           ['Oui, rahisi', 'Non, ghali', 'Non, nzito', 'Oui, mpya'])),
    (17, cloth(None, 'Sawa, nitanunua. Chukua pesa.', 'money', 'woman', ['akwa', 'okpu', 'shoes'], '"Nitanunua" = I will buy: take the money.', "« Nitanunua » = je vais acheter : prends l'argent.")),
])

C5 = revision('sw-k4c5-', [C1, C2, C3, C4])

C6 = day('sw-k4c6-', [
    (1, cloth(None, 'Nipe kanga mpya.', 'akwa', 'woman', ['okpu', 'shoes', 'ichafu'], 'A new kanga.', "Une kanga neuve.")),
    (4, m(None, 'The kanga is 2000 shillings. Zawadi:', 'La kanga coûte 2000 shillings. Zawadi :', 'Ghali sana! Punguza bei.', ['Ghali sana! Punguza bei.', 'Rahisi sana!', 'Hodi!', 'Lala salama!'])),
    (7, cloth(None, 'Sawa. Chukua pesa.', 'money', 'woman', ['akwa', 'okpu', 'shoes'], 'Deal: take the money.', "Marché conclu : prends l'argent.")),
    (10, cloth(None, 'Nataka kofia kubwa.', 'okpu', 'elder', ['akwa', 'shoes', 'bag'], 'A big cap for the elder.', "Un grand bonnet pour l'ancien.")),
    (13, cook(None, 'Ni baridi. Lete kuni kwa moto.', 'wood', 'woman', ['salt', 'water', 'plate'], 'Evening is cold: firewood.', "Le soir est frais : du bois.")),
    (16, cook(None, 'Wali umeiva. Ulete.', 'food', 'woman', ['plate', 'wood', 'pepper'], 'Bring the rice.', "Apporte le riz.")),
    (19, m(None, 'Zawadi wears her new kanga to dinner. You say:', 'Zawadi porte sa nouvelle kanga au dîner. Tu dis :', 'Umependeza!', ['Umependeza!', 'Ghali sana!', 'Imekwisha!', 'Sina!'])),
], [C1, C2, C3, C4])

C7 = boss('sw-k4c7-',
          m(None, 'The describing test. The basket is light, not heavy:', "L'épreuve des descriptions. Le panier est léger, pas lourd :", 'Kikapu ni chepesi',
            ['Kikapu ni chepesi', 'Kikapu ni kizito', 'Kikapu ni ghali', 'Kikapu ni kuukuu'], ex='"Chepesi" = light (ki- form of -epesi).', exf="« Chepesi » = léger (forme ki- de -epesi)."),
          m(None, 'Mama Rehema: "Unaeleza vizuri!" What do you do well?', 'Mama Rehema : « Unaeleza vizuri ! » Que fais-tu bien ?', 'Describe things', ['Describe things', 'Run', 'Sleep', 'Fish'],
            ['Décrire les choses', 'Courir', 'Dormir', 'Pêcher']),
          [C1, C2, C3, C4], C6)

S3 = [('sw-k4c-1', 'Kubwa, ndogo: at the kanga stall', 'Kubwa, ndogo : au stand des kangas', C1),
      ('sw-k4c-2', 'Mpya, kuukuu: new and old', 'Mpya, kuukuu : neuf et vieux', C2),
      ('sw-k4c-3', 'Moto, baridi: hot and cold', 'Moto, baridi : chaud et froid', C3),
      ('sw-k4c-4', 'Ghali, rahisi: dear and cheap', 'Ghali, rahisi : cher et bon marché', C4),
      ('sw-k4c-5', 'Revision: the describing chest', 'Révision : le coffre des descriptions', C5),
      ('sw-k4c-6', 'Siku sokoni: a day of shopping', 'Siku sokoni : une journée de courses', C6),
      ('sw-k4c-7', 'Mtihani wa maelezo: the describing test', "Mtihani wa maelezo : l'épreuve des descriptions", C7)]

if __name__ == '__main__':
    sk.write(START, END, 4, {1: S1, 2: S2, 3: S3})
