"""Yoruba stage 4, Ṣọ́ọ̀bù (the corner shop): 3 sections x 7 lessons (12/11, notes/yoruba-plan.md).
You mind Ìyá Ṣọ́ọ̀bù's shop (scene 'shop', art/blender/yoruba_scene.py shop): customers ask for things, cups by colour,
deliveries paid with ₦10 notes (tens: Yoruba counts in twenties!), things put on / in / under.
  1 Buying, colours and prices      2 I want, I have (mo fẹ́ / mo ní, rà / tà, tèmi / tìrẹ, kò sí)
  3 Describing things (big / small + new / old at the cloth stall, hot / cold in the kitchen, dear / cheap, heavy / light)
Run AFTER yoruba_stage3.py:  python art/lessons/yoruba_stage4.py
Colours: pupa / funfun / dúdú are in every source, yellow (òféèfé) varies. Every line needs native review."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('yk', HERE / 'yoruba_kit.py')
yk = importlib.util.module_from_spec(spec); spec.loader.exec_module(yk)
spec3 = importlib.util.spec_from_file_location('y3', HERE / 'yoruba_stage3.py')
y3 = importlib.util.module_from_spec(spec3); spec3.loader.exec_module(y3)
m, ty, talk, WHO = yk.m, yk.ty, yk.talk, yk.WHO
topic, day, revision, boss = yk.topic, yk.day, yk.revision, yk.boss
cook = y3.cook
START, END = '  // >>> stage-4 (art/lessons/yoruba_stage4.py)', '  // <<< stage-4'

# ── scene helpers: labels must match SHOP_ACTIONS / CLOTH_ACTIONS (same as igbo_stage4.py / igbo_stage5.py) ─────────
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
    return m(i, f'{WHO[npc]} brought things for the shop and says: "{line}" Pay with ₦10 notes.',
             f'{WHO[npc]} a livré la boutique et dit : « {line} » Paie avec des billets de 10 ₦.',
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
A = 'yo-k4a1-'
A1 = topic(A, [
    ('Ṣọ́ọ̀bù', 'Shop', 'Boutique', '"Ṣọ́ọ̀bù" comes from English "shop".', "« Ṣọ́ọ̀bù » vient de l'anglais « shop »."),
    ('Ọṣẹ', 'Soap', 'Savon', None, None),
    ('Búrẹ́dì', 'Bread', 'Pain', None, None),
    ('Ẹyin', 'Egg', 'Œuf', None, None),
    ('Epo', 'Oil', 'Huile', '"Epo pupa" = palm oil (red oil).', "« Epo pupa » = huile de palme (huile rouge)."),
    ('Ìrẹsì', 'Rice', 'Riz', None, None),
    ('Ṣúgà', 'Sugar', 'Sucre', None, None),
], [
    (1, m(None, "You mind Ìyá Ṣọ́ọ̀bù's shop. A customer comes in. What do you ask?", "Tu gardes la boutique d'Ìyá Ṣọ́ọ̀bù. Un client entre. Que demandes-tu ?",
          'Kí lẹ fẹ́?', ['Kí lẹ fẹ́?', 'Ta ni?', 'Ó dàbọ̀!', 'Ẹ jókòó.'],
          ex='"Kí lẹ fẹ́?" = what do you want? (polite: kí ni ẹ fẹ́). To a friend: "Kí lo fẹ́?"', exf="« Kí lẹ fẹ́ ? » = que voulez-vous ? (poli). À un ami : « Kí lo fẹ́ ? »")),
    (3, shop(None, 'Fún mi ní ọṣẹ.', 'soap', 'ugo', ['bread', 'eggs', 'oil'], '"Ọṣẹ" = soap: the bars at the left of the counter.', "« Ọṣẹ » = savon : les pains à gauche du comptoir.")),
    (6, shop(None, 'Ẹ jọ̀ọ́, fún mi ní búrẹ́dì.', 'bread', 'woman', ['soap', 'rice', 'sugar'], '"Búrẹ́dì" = bread.', "« Búrẹ́dì » = pain.")),
    (9, shop(None, 'Mo fẹ́ ẹyin.', 'eggs', 'elder', ['bread', 'oil', 'rice'], '"Ẹyin" = eggs. Careful: ẹ̀yin (low tones) = you all!', "« Ẹyin » = œufs. Attention : ẹ̀yin (tons bas) = vous tous !")),
    (12, shop(None, 'Fún mi ní epo pupa.', 'oil', 'woman', ['eggs', 'sugar', 'soap'], 'Palm oil for the stew.', "De l'huile de palme pour le ragoût.")),
    (15, shop(None, 'Ìrẹsì ni mo fẹ́.', 'rice', 'ugo', ['oil', 'bread', 'sugar'], 'It is rice that I want.', "C'est du riz que je veux.")),
    (18, shop(None, 'Ẹ jọ̀ọ́, ṣúgà díẹ̀.', 'sugar', 'elder', ['soap', 'rice', 'eggs'], '"Díẹ̀" = a little.', "« Díẹ̀ » = un peu.")),
])

A = 'yo-k4a2-'
A2 = topic(A, [
    ('Àwọ̀', 'Colour', 'Couleur', None, None),
    ('Pupa', 'Red', 'Rouge', None, None),
    ('Funfun', 'White', 'Blanc', None, None),
    ('Dúdú', 'Black', 'Noir', None, None),
    ('Òféèfé', 'Yellow', 'Jaune', None, None),
    ('Ife', 'Cup', 'Tasse', None, None),
], [
    (1, shop(None, 'Fún mi ní ife pupa.', 'cup_red', 'woman', ['cup_white', 'cup_black', 'cup_yellow'],
             'The colour comes AFTER the thing: ife pupa = red cup.', "La couleur vient APRÈS la chose : ife pupa = tasse rouge.")),
    (5, shop(None, 'Ife funfun, ẹ jọ̀ọ́.', 'cup_white', 'elder', ['cup_red', 'cup_black', 'cup_yellow'], '"Funfun" = white.', "« Funfun » = blanc.")),
    (9, shop(None, 'Mo fẹ́ ife dúdú.', 'cup_black', 'ugo', ['cup_red', 'cup_white', 'cup_yellow'], '"Dúdú" = black.', "« Dúdú » = noir.")),
    (13, shop(None, 'Ife òféèfé ni mo fẹ́.', 'cup_yellow', 'woman', ['cup_red', 'cup_white', 'cup_black'], '"Òféèfé" = yellow.', "« Òféèfé » = jaune.")),
    (16, m(None, 'Túndé asks "Àwọ̀ wo lo fẹ́?" What does he want to know?', 'Túndé demande « Àwọ̀ wo lo fẹ́ ? » Que veut-il savoir ?', 'Which colour you want',
           ['Which colour you want', 'How much it is', 'Where the shop is', 'Who you are'], ['Quelle couleur tu veux', 'Combien ça coûte', 'Où est la boutique', 'Qui tu es'],
           talk=talk('ugo', 'Àwọ̀ wo lo fẹ́?'))),
    (19, m(None, 'Blood, ripe pepper and palm oil are all...', "Le sang, le piment mûr et l'huile de palme sont tous...", 'pupa', ['pupa', 'funfun', 'dúdú', 'òféèfé'])),
])

TENS = [(20, 'Ogún', 'Twenty', 'Vingt', '"Ogún" = 20, the base of Yoruba counting: it counts in twenties!', "« Ogún » = 20, la base du compte yoruba : il compte par vingtaines !"),
        (30, 'Ọgbọ̀n', 'Thirty', 'Trente', None, None),
        (40, 'Ogójì', 'Forty', 'Quarante', '"Ogójì" = twenty times two (ogún + èjì).', "« Ogójì » = vingt fois deux (ogún + èjì)."),
        (50, 'Àádọ́ta', 'Fifty', 'Cinquante', '"Àádọ́ta" = ten less than sixty.', "« Àádọ́ta » = dix de moins que soixante."),
        (60, 'Ọgọ́ta', 'Sixty', 'Soixante', '"Ọgọ́ta" = twenty times three.', "« Ọgọ́ta » = vingt fois trois."),
        (100, 'Ọgọ́rùn-ún', 'A hundred', 'Cent', '"Ọgọ́rùn-ún" = twenty times five.', "« Ọgọ́rùn-ún » = vingt fois cinq.")]
A = 'yo-k4a3-'
A3 = topic(A, [(yo, en, fr, ex, exf) for _, yo, en, fr, ex, exf in TENS] + [('Náírà', 'Naira (money)', 'Naira (argent)', None, None)], [
    (1, m(None, 'A customer asks "Ẹ̀ló ni?" What does she want to know?', 'Une cliente demande « Ẹ̀ló ni ? » Que veut-elle savoir ?', 'How much it is',
          ['How much it is', 'What colour it is', 'Where it is', 'Who you are'], ['Combien ça coûte', 'De quelle couleur', 'Où ça se trouve', 'Qui tu es'],
          talk=talk('woman', 'Ẹ̀ló ni búrẹ́dì?'), ex='"Ẹ̀ló ni?" = how much is it?', exf="« Ẹ̀ló ni ? » = c'est combien ?")),
    (4, pay(None, 'Ogún náírà ni.', 20, 'ugo', '"Ogún náírà" = ₦20: two ₦10 notes. From twenty up, the number usually comes first.',
            "« Ogún náírà » = 20 ₦ : deux billets de 10 ₦. À partir de vingt, le nombre vient souvent avant.")),
    (7, pay(None, 'Ọgbọ̀n náírà, ẹ jọ̀ọ́.', 30, 'woman', '"Ọgbọ̀n" = 30.', "« Ọgbọ̀n » = 30.")),
    (10, pay(None, 'Ogójì náírà ni.', 40, 'elder', '"Ogójì" = 40 (twenty twice).', "« Ogójì » = 40 (deux vingtaines).")),
    (13, pay(None, 'Àádọ́ta náírà.', 50, 'ugo', '"Àádọ́ta" = 50.', "« Àádọ́ta » = 50.")),
    (16, pay(None, 'Ọgọ́ta náírà ni, ọmọ mi.', 60, 'elder', '"Ọgọ́ta" = 60 (twenty three times).', "« Ọgọ́ta » = 60 (trois vingtaines).")),
    (19, pay(None, 'Ọgọ́rùn-ún náírà ni gbogbo rẹ̀.', 100, 'woman', '"Gbogbo rẹ̀" = all of it: ₦100, ten notes!', "« Gbogbo rẹ̀ » = le tout : 100 ₦, dix billets !")),
])

A = 'yo-k4a4-'
A4 = topic(A, [
    ('Fi ... sí', 'Put ... (at)', 'Mettre ... (à)', '"Fi ... sí" = put ... at / on / in.', "« Fi ... sí » = mettre ... à / sur / dans."),
    ('Lórí', 'On (top of)', 'Sur', None, None),
    ('Nínú', 'In, inside', 'Dans', None, None),
    ('Lábẹ́', 'Under', 'Sous', None, None),
    ('Tábìlì', 'Table', 'Table', None, None),
    ('Apẹ̀rẹ̀', 'Basket', 'Panier', None, None),
    ('Bẹ́ǹṣì', 'Bench', 'Banc', None, None),
], [
    (2, put(None, 'Fi ọṣẹ sí orí tábìlì.', 'soap', 'shelf', 'woman', [('soap', 'basket'), ('bread', 'shelf'), ('rice', 'bench')],
            'Tap the soap, then the table. "Sí orí" = onto.', "Touche le savon, puis la table. « Sí orí » = sur.")),
    (5, put(None, 'Fi búrẹ́dì sínú apẹ̀rẹ̀.', 'bread', 'basket', 'ugo', [('bread', 'shelf'), ('eggs', 'basket'), ('soap', 'bench')],
            '"Sínú" = into (sí + inú).', "« Sínú » = dans (sí + inú).")),
    (8, put(None, 'Fi ìrẹsì sábẹ́ bẹ́ǹṣì.', 'rice', 'bench', 'elder', [('rice', 'shelf'), ('sugar', 'bench'), ('oil', 'basket')],
            '"Sábẹ́" = to under (sí + abẹ́). The heavy rice goes under the bench.', "« Sábẹ́ » = sous (sí + abẹ́). Le riz lourd va sous le banc.")),
    (11, put(None, 'Fi ẹyin sínú apẹ̀rẹ̀, díẹ̀díẹ̀!', 'eggs', 'basket', 'woman', [('eggs', 'shelf'), ('bread', 'basket'), ('sugar', 'shelf')],
             'Eggs in the basket, gently!', "Les œufs dans le panier, doucement !")),
    (14, put(None, 'Fi epo sábẹ́ bẹ́ǹṣì.', 'oil', 'bench', 'ugo', [('oil', 'shelf'), ('rice', 'bench'), ('soap', 'basket')], 'Oil under the bench.', "L'huile sous le banc.")),
    (17, put(None, 'Fi ṣúgà sí orí tábìlì.', 'sugar', 'shelf', 'elder', [('sugar', 'basket'), ('soap', 'shelf'), ('eggs', 'bench')], 'Sugar on the table.', "Le sucre sur la table.")),
])

A5 = revision('yo-k4a5-', [A1, A2, A3, A4])

A6 = day('yo-k4a6-', [
    (1, m(None, 'Morning. Ìyá Ṣọ́ọ̀bù leaves you the shop. A customer asks for milk, but there is none. What do you say?',
          "Le matin. Ìyá Ṣọ́ọ̀bù te laisse la boutique. Un client veut du lait, mais il n'y en a pas. Que dis-tu ?", 'Kò sí, ẹ má bínú',
          ['Kò sí, ẹ má bínú', 'Ó wà níbẹ̀', 'Ẹ ṣé púpọ̀', 'Ẹ kú àbọ̀'], talk=talk('elder', 'Ṣé wàrà wà?', False, 'Kò burú.'),
          ex='"Kò sí" = there is none. "Wàrà" = milk.', exf="« Kò sí » = il n'y en a pas. « Wàrà » = lait.")),
    (4, shop(None, 'Fún mi ní búrẹ́dì àti ẹyin.', 'bread', 'ugo', ['soap', 'oil', 'sugar'], '"Àti" = and. Bread first.', "« Àti » = et. Le pain d'abord.")),
    (7, shop(None, 'Ife òféèfé, ẹ jọ̀ọ́.', 'cup_yellow', 'woman', ['cup_red', 'cup_black', 'cup_white'], 'The yellow cup.', "La tasse jaune.")),
    (10, pay(None, 'Ogójì náírà ni.', 40, 'elder', 'Pay the delivery: ₦40.', "Paie la livraison : 40 ₦.")),
    (13, put(None, 'Fi ìrẹsì sábẹ́ bẹ́ǹṣì.', 'rice', 'bench', 'ugo', [('rice', 'basket'), ('soap', 'bench'), ('bread', 'shelf')], 'Put the delivery away.', "Range la livraison.")),
    (16, m(None, 'A man wants your ₦50 soap for ₦10. What do you say?', 'Un homme veut ton savon à 50 ₦ pour 10 ₦. Que dis-tu ?', 'Rárá, kò tó',
           ['Rárá, kò tó', 'Bẹ́ẹ̀ ni, gbà á', 'Ẹ kú àbọ̀', 'Ó yé mi'], ex='"Kò tó" = it is not enough.', exf="« Kò tó » = ce n'est pas assez.")),
    (19, m(None, 'Ìyá Ṣọ́ọ̀bù comes back: "Ẹ ṣé, o ṣe dáadáa!" What did you do?', "Ìyá Ṣọ́ọ̀bù revient : « Ẹ ṣé, o ṣe dáadáa ! » Qu'as-tu fait ?", 'You did well',
           ['You did well', 'You were late', 'You lost money', 'You broke a cup'], ['Tu as bien travaillé', 'Tu étais en retard', "Tu as perdu de l'argent", 'Tu as cassé une tasse'])),
], [A1, A2, A3, A4])

A7 = boss('yo-k4a7-',
          shop('yo-x', 'Ìdánwò ni! Fún mi ní ife pupa.', 'cup_red', 'elder', ['cup_white', 'cup_black', 'cup_yellow'],
               'The shop test: Olóyè Àjàyí wants the red cup.', "L'épreuve de la boutique : Olóyè Àjàyí veut la tasse rouge."),
          m(None, 'Ìyá Ṣọ́ọ̀bù says "Oníṣòwò ni ọ́!" What are you now?', 'Ìyá Ṣọ́ọ̀bù dit « Oníṣòwò ni ọ́ ! » Que es-tu maintenant ?', 'A trader',
            ['A trader', 'A teacher', 'A drummer', 'A chief'], ['Un commerçant', 'Un enseignant', 'Un tambourineur', 'Un chef'],
            ex='"Oníṣòwò" = someone who trades (òwò = trade): your title for this section!', exf="« Oníṣòwò » = celui qui fait du commerce (òwò) : ton titre !",
            talk=talk('woman', 'Oníṣòwò ni ọ́!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('yo-k4a-1', 'Ṣọ́ọ̀bù: things in the shop', 'Ṣọ́ọ̀bù : les choses de la boutique', A1),
      ('yo-k4a-2', 'Àwọ̀: colours', 'Àwọ̀ : les couleurs', A2),
      ('yo-k4a-3', 'Ẹ̀ló ni? Prices in twenties', 'Ẹ̀ló ni ? Les prix par vingtaines', A3),
      ('yo-k4a-4', 'Lórí, nínú, lábẹ́: on, in, under', 'Lórí, nínú, lábẹ́ : sur, dans, sous', A4),
      ('yo-k4a-5', 'Revision: the shop chest', 'Révision : le coffre de la boutique', A5),
      ('yo-k4a-6', 'Ọjọ́ kan ní ṣọ́ọ̀bù: a day in the shop', 'Ọjọ́ kan ní ṣọ́ọ̀bù : une journée à la boutique', A6),
      ('yo-k4a-7', 'Ìdánwò ṣọ́ọ̀bù: the shop test', "Ìdánwò ṣọ́ọ̀bù : l'épreuve de la boutique", A7)]

# ══ Section 2: I want, I have ═══════════════════════════════════════════════════════════════════════════════
A = 'yo-k4b1-'
B1 = topic(A, [
    ('Mo fẹ́', 'I want', 'Je veux', None, None),
    ('Mi ò fẹ́', "I don't want", 'Je ne veux pas', None, None),
    ('Mo ní', 'I have', "J'ai", None, None),
    ('Mi ò ní', "I don't have", "Je n'ai pas", None, None),
    ('Ó fẹ́', 'He / she wants', 'Il / elle veut', '"Ó" = he, she or it: Yoruba has one word for all three.', "« Ó » = il, elle : le yoruba a un seul mot."),
    ('Ṣé o fẹ́...?', 'Do you want...?', 'Tu veux... ?', None, None),
], [
    (1, shop(None, 'Mo fẹ́ ọṣẹ.', 'soap', 'woman', ['bread', 'rice', 'eggs'], '"Mo fẹ́" = I want.', "« Mo fẹ́ » = je veux.")),
    (5, m(None, 'Túndé offers you bread, but you are full. What do you say?', "Túndé t'offre du pain, mais tu n'as plus faim. Que dis-tu ?", 'Mi ò fẹ́, ẹ ṣé',
          ['Mi ò fẹ́, ẹ ṣé', 'Mo fẹ́ púpọ̀', 'Ebi ń pa mí', 'Kò yé mi'], talk=talk('ugo', 'Ṣé o fẹ́ búrẹ́dì?', False, 'Ó dáa!'),
          ex='"Mi ò fẹ́" = I don\'t want. Say "Ẹ ṣé" to be kind.', exf="« Mi ò fẹ́ » = je ne veux pas. Dis « Ẹ ṣé » pour être gentil.")),
    (9, m(None, 'Bísí says "Mo ní ẹ̀gbọ́n méjì." What does she have?', 'Bísí dit « Mo ní ẹ̀gbọ́n méjì. » Qu\'a-t-elle ?', 'Two older siblings',
          ['Two older siblings', 'Two cups', 'Two shops', 'No siblings'], ['Deux aînés', 'Deux tasses', 'Deux boutiques', 'Pas de frères et sœurs'],
          talk=talk('woman', 'Mo ní ẹ̀gbọ́n méjì.'))),
    (13, shop(None, 'Kò sí ṣúgà nílé. Mo fẹ́ ṣúgà.', 'sugar', 'elder', ['oil', 'soap', 'rice'], '"Nílé" = at home.', "« Nílé » = à la maison.")),
])

A = 'yo-k4b2-'
B2 = topic(A, [
    ('Rà', 'Buy', 'Acheter', None, None),
    ('Tà', 'Sell', 'Vendre', None, None),
    ('Oníbàárà', 'Customer', 'Client', None, None),
    ('Ọjà', 'Market; goods', 'Marché ; marchandises', None, None),
    ('Ìyípadà', 'Change (money back)', 'Monnaie (rendue)', None, None),
    ('Ẹ̀dínwó', 'Discount', 'Réduction', None, None),
], [
    (1, m(None, 'Bísí says "Mo fẹ́ ra búrẹ́dì." What does she want to do?', 'Bísí dit « Mo fẹ́ ra búrẹ́dì. » Que veut-elle faire ?', 'Buy bread',
          ['Buy bread', 'Sell bread', 'Bake bread', 'Eat bread'], ['Acheter du pain', 'Vendre du pain', 'Faire du pain', 'Manger du pain'],
          talk=talk('woman', 'Mo fẹ́ ra búrẹ́dì.'))),
    (4, shop(None, 'Mo fẹ́ ra búrẹ́dì.', 'bread', 'woman', ['eggs', 'soap', 'oil'], 'Sell her the bread.', "Vends-lui le pain.")),
    (8, m(None, 'What does Ìyá Ṣọ́ọ̀bù do all day?', 'Que fait Ìyá Ṣọ́ọ̀bù toute la journée ?', 'Ó ń tà ọjà', ['Ó ń tà ọjà', 'Ó ń jó', 'Ó ń sùn', 'Ó ń kà ìwé'],
          ex='"Ó ń tà ọjà" = she is selling goods. "Ń" = is ...-ing.', exf="« Ó ń tà ọjà » = elle vend des marchandises. « Ń » = être en train de.")),
    (12, pay(None, 'Ìyípadà rẹ nìyí: ọgbọ̀n náírà.', 30, 'ugo', 'Count out the ₦30 change.', "Compte les 30 ₦ de monnaie.")),
    (16, m(None, 'A customer asks "Ṣé ẹ̀dínwó wà?" What is he asking for?', 'Un client demande « Ṣé ẹ̀dínwó wà ? » Que demande-t-il ?', 'A discount',
           ['A discount', 'A cup', 'Change', 'The time'], ['Une réduction', 'Une tasse', 'La monnaie', "L'heure"], talk=talk('elder', 'Ṣé ẹ̀dínwó wà?'))),
])

A = 'yo-k4b3-'
B3 = topic(A, [
    ('Tèmi', 'Mine', 'À moi', None, None),
    ('Tìrẹ', 'Yours (friend)', 'À toi', None, None),
    ('Tiwa', 'Ours', 'À nous', None, None),
    ('Ti ta ni?', 'Whose?', 'À qui ?', None, None),
    ('Tiwọn', 'Theirs', 'À eux', None, None),
    ('Ìyẹn', 'That', 'Ça, cela', None, None),
], [
    (1, m(None, 'Túndé holds up a cap: "Ti ta ni èyí?" What is he asking?', 'Túndé montre un bonnet : « Ti ta ni èyí ? » Que demande-t-il ?', 'Whose is this?',
          ['Whose is this?', 'What is this?', 'How much is this?', 'Where is this?'], ['À qui est-ce ?', "Qu'est-ce que c'est ?", 'Combien ça coûte ?', 'Où est-ce ?'],
          talk=talk('ugo', 'Ti ta ni èyí?'))),
    (5, m(None, 'It is your cap. What do you answer?', "C'est ton bonnet. Que réponds-tu ?", 'Tèmi ni', ['Tèmi ni', 'Tìrẹ ni', 'Tiwọn ni', 'Tiwa ni'])),
    (9, cloth(None, 'Fìlà mi nìyẹn. Fún mi.', 'okpu', 'ugo', ['uwe', 'shoes', 'bag'], '"Fìlà mi nìyẹn" = that is my cap.', "« Fìlà mi nìyẹn » = c'est mon bonnet.")),
    (13, m(None, 'Bísí points at her own bag: "___ ni àpò yìí."', 'Bísí montre son propre sac : « ___ ni àpò yìí. »', 'Tèmi', ['Tèmi', 'Tìrẹ', 'Tiwọn', 'Ti ta']),
     ),
    (17, cloth(None, 'Àpò Bísí nìyẹn. Fún un.', 'bag', 'woman', ['okpu', 'uwe', 'ichafu'], '"Àpò Bísí" = Bísí\'s bag: the owner comes after the thing.', "« Àpò Bísí » = le sac de Bísí : le propriétaire vient après la chose.")),
])

A = 'yo-k4b4-'
B4 = topic(A, [
    ('Ṣé o ní...?', 'Do you have...?', 'As-tu... ?', None, None),
    ('Kò sí', "There isn't any", "Il n'y en a pas", None, None),
    ('Ó wà', 'There is some', 'Il y en a', None, None),
    ('Ó tán', "It's finished, sold out", "C'est fini, épuisé", None, None),
    ('Wàrà', 'Milk', 'Lait', None, None),
    ('Ọ̀la', 'Tomorrow', 'Demain', None, None),
], [
    (1, m(None, 'A customer: "Ṣé ẹ ní ẹyin?" There are eggs. What do you say?', 'Un client : « Ṣé ẹ ní ẹyin ? » Il y a des œufs. Que dis-tu ?', 'Bẹ́ẹ̀ ni, ó wà',
          ['Bẹ́ẹ̀ ni, ó wà', 'Rárá, kò sí', 'Ó tán', 'Kò yé mi'], talk=talk('elder', 'Ṣé ẹ ní ẹyin?', False, 'Ó dáa!'))),
    (4, shop(None, 'Ó dáa, fún mi ní ẹyin.', 'eggs', 'elder', ['bread', 'rice', 'sugar'], 'Give him the eggs.', "Donne-lui les œufs.")),
    (8, m(None, 'All the bread is sold. What do you say?', 'Tout le pain est vendu. Que dis-tu ?', 'Búrẹ́dì ti tán', ['Búrẹ́dì ti tán', 'Búrẹ́dì wà', 'Mo fẹ́ búrẹ́dì', 'Búrẹ́dì pupa'],
          ex='"Ti tán" = has finished.', exf="« Ti tán » = est fini.")),
    (12, m(None, 'The customer asks when bread will come: tell him tomorrow.', 'Le client demande quand le pain arrive : dis-lui demain.', 'Ní ọ̀la',
           ['Ní ọ̀la', 'Ní àná', 'Lónìí', 'Ní alẹ́ àná'], ex='"Ní ọ̀la" = tomorrow.', exf="« Ní ọ̀la » = demain.")),
    (16, shop(None, 'Ṣé ẹ ní ọṣẹ? Fún mi ní ọ̀kan.', 'soap', 'ugo', ['eggs', 'oil', 'bread'], '"Ọ̀kan" = one (of them).', "« Ọ̀kan » = un (d'entre eux).")),
])

B5 = revision('yo-k4b5-', [B1, B2, B3, B4])

B6 = day('yo-k4b6-', [
    (1, shop(None, 'Ẹ káàárọ̀! Mo fẹ́ ra ìrẹsì.', 'rice', 'woman', ['oil', 'sugar', 'eggs'], 'Morning customer.', "Cliente du matin.")),
    (4, m(None, 'Olóyè Àjàyí: "Ṣé ẹ ní wàrà?" The milk is finished.', 'Olóyè Àjàyí : « Ṣé ẹ ní wàrà ? » Le lait est fini.', 'Wàrà ti tán, sà',
          ['Wàrà ti tán, sà', 'Wàrà wà, sà', 'Mo fẹ́ wàrà, sà', 'Tèmi ni, sà'], talk=talk('elder', 'Ṣé ẹ ní wàrà?', False, 'Kò burú.'))),
    (7, pay(None, 'Àádọ́ta náírà ni.', 50, 'ugo', 'Pay ₦50 for the delivery.', "Paie 50 ₦ pour la livraison.")),
    (10, cloth(None, 'Ti ta ni gèlè yìí? Tèmi ni! Fún mi.', 'ichafu', 'woman', ['okpu', 'akwa', 'bag'], '"Gèlè" = head-tie. It is Bísí\'s.', "« Gèlè » = foulard de tête. C'est celui de Bísí.")),
    (13, m(None, 'Túndé: "Mi ò ní owó." What is his problem?', 'Túndé : « Mi ò ní owó. » Quel est son problème ?', 'He has no money',
           ['He has no money', 'He is hungry', 'He is lost', 'He is tired'], ["Il n'a pas d'argent", 'Il a faim', 'Il est perdu', 'Il est fatigué'],
           talk=talk('ugo', 'Háà! Mi ò ní owó.'))),
    (16, shop(None, 'Mo fẹ́ ife funfun.', 'cup_white', 'elder', ['cup_black', 'cup_red', 'cup_yellow'], 'A white cup.', "Une tasse blanche.")),
    (19, m(None, 'Closing time: you sold a lot. What do you say?', 'La fermeture : tu as beaucoup vendu. Que dis-tu ?', 'Mo tà púpọ̀ lónìí!',
           ['Mo tà púpọ̀ lónìí!', 'Mo ra púpọ̀ lónìí!', 'Kò sí lónìí!', 'Ó tán lọ́la!'])),
], [B1, B2, B3, B4])

B7 = boss('yo-k4b7-',
          m(None, 'The want-and-have test. A customer: "Ṣé o ní ṣúgà?" You have some.', "L'épreuve. Un client : « Ṣé o ní ṣúgà ? » Tu en as.", 'Bẹ́ẹ̀ ni, mo ní',
            ['Bẹ́ẹ̀ ni, mo ní', 'Rárá, mi ò ní', 'Ó tán', 'Mi ò fẹ́'], talk=talk('ugo', 'Ṣé o ní ṣúgà?', False, 'Ó dáa!')),
          m(None, 'Ìyá Ṣọ́ọ̀bù: "O mọ ọjà tà!" What do you know?', 'Ìyá Ṣọ́ọ̀bù : « O mọ ọjà tà ! » Que sais-tu ?', 'How to sell',
            ['How to sell', 'How to cook', 'How to dance', 'How to read'], ['Vendre', 'Cuisiner', 'Danser', 'Lire'], talk=talk('woman', 'O mọ ọjà tà!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('yo-k4b-1', 'Mo fẹ́, mo ní: I want, I have', "Mo fẹ́, mo ní : je veux, j'ai", B1),
      ('yo-k4b-2', 'Rà àti tà: buying and selling', 'Rà àti tà : acheter et vendre', B2),
      ('yo-k4b-3', 'Tèmi àti tìrẹ: mine and yours', 'Tèmi àti tìrẹ : à moi et à toi', B3),
      ('yo-k4b-4', 'Kò sí: there is none', "Kò sí : il n'y en a pas", B4),
      ('yo-k4b-5', 'Revision: the want chest', 'Révision : le coffre des envies', B5),
      ('yo-k4b-6', 'Oníbàárà: a day of customers', 'Oníbàárà : une journée de clients', B6),
      ('yo-k4b-7', 'Ìdánwò: the want-and-have test', "Ìdánwò : l'épreuve vouloir-avoir", B7)]

# ══ Section 3: describing things ═════════════════════════════════════════════════════════════════════════════
A = 'yo-k4c1-'
C1 = topic(A, [
    ('Ńlá', 'Big', 'Grand', None, None),
    ('Kékeré', 'Small', 'Petit', None, None),
    ('Aṣọ', 'Cloth, clothes', 'Tissu, vêtements', None, None),
    ('Ẹ̀wù', 'Shirt, top', 'Chemise, haut', None, None),
    ('Fìlà', 'Cap', 'Bonnet', None, None),
    ('Gèlè', 'Head-tie', 'Foulard de tête', None, None),
    ('Bàtà', 'Shoes, sandals', 'Chaussures, sandales', None, None),
], [
    (1, cloth(None, 'Ẹ jọ̀ọ́, fún mi ní aṣọ ńlá yẹn.', 'akwa', 'woman', ['uwe', 'okpu', 'ichafu'], 'At the cloth stall in the Ọjà. "Aṣọ ńlá" = big cloth.',
              "À l'étal de tissus de l'Ọjà. « Aṣọ ńlá » = grand tissu.")),
    (4, cloth(None, 'Fìlà kékeré fún ọmọ mi.', 'okpu', 'elder', ['uwe', 'shoes', 'bag'], 'A small cap for his child.', "Un petit bonnet pour son enfant.")),
    (7, cloth(None, 'Mo fẹ́ ẹ̀wù yẹn.', 'uwe', 'ugo', ['akwa', 'okpu', 'shoes'], '"Ẹ̀wù" = shirt.', "« Ẹ̀wù » = chemise.")),
    (10, cloth(None, 'Gèlè ńlá ni mo fẹ́!', 'ichafu', 'woman', ['akwa', 'uwe', 'bag'], 'A BIG gèlè for the party!', "Un GRAND gèlè pour la fête !")),
    (13, cloth(None, 'Bàtà mi ti kéré jù. Fún mi ní bàtà.', 'shoes', 'ugo', ['okpu', 'bag', 'uwe'], '"Ti kéré jù" = has become too small.', "« Ti kéré jù » = est devenu trop petit.")),
    (16, m(None, 'Which is the opposite of "ńlá"?', 'Quel est le contraire de « ńlá » ?', 'Kékeré', ['Kékeré', 'Pupa', 'Tuntun', 'Gbóná'])),
    (19, cloth(None, 'Gbà owó rẹ.', 'money', 'elder', ['akwa', 'okpu', 'shoes'], 'Take the money.', "Prends l'argent.")),
])

A = 'yo-k4c2-'
C2 = topic(A, [
    ('Tuntun', 'New', 'Neuf', None, None),
    ('Àtijọ́', 'Old (from before)', 'Ancien', None, None),
    ('Dára', 'Be good, nice', 'Être bien, beau', None, None),
    ('Àdìrẹ', 'Indigo tie-dye cloth', 'Tissu indigo teint', '"Àdìrẹ" = the indigo tie-dyed cloth of Abẹ́òkúta and Ìbàdàn.',
     "« Àdìrẹ » = le tissu indigo teint d'Abẹ́òkúta et d'Ìbàdàn."),
    ('Aṣọ òkè', 'Hand-woven strip cloth', 'Tissu tissé en bandes', '"Aṣọ òkè" = the hand-woven strip cloth worn at weddings and festivals.',
     "« Aṣọ òkè » = le tissu tissé en bandes porté aux mariages et aux fêtes."),
    ('Ó lẹ́wà', 'It is beautiful', "C'est beau", None, None),
], [
    (1, m(None, 'Bísí shows her new àdìrẹ: "Aṣọ tuntun ni!" What is it?', 'Bísí montre son nouvel àdìrẹ : « Aṣọ tuntun ni ! » Qu\'est-ce que c\'est ?', 'New cloth',
          ['New cloth', 'Old cloth', 'A new cap', 'A big bag'], ['Un tissu neuf', 'Un vieux tissu', 'Un bonnet neuf', 'Un grand sac'], talk=talk('woman', 'Aṣọ tuntun ni!', True, 'Ó lẹ́wà!'))),
    (5, cloth(None, 'Mo fẹ́ aṣọ tuntun fún ọdún.', 'akwa', 'elder', ['uwe', 'ichafu', 'bag'], '"Fún ọdún" = for the festival.', "« Fún ọdún » = pour la fête.")),
    (9, m(None, 'What do you say about a beautiful aṣọ òkè?', 'Que dis-tu d\'un bel aṣọ òkè ?', 'Ó lẹ́wà!', ['Ó lẹ́wà!', 'Ó tán!', 'Kò sí!', 'Ó rẹ̀ mí!'])),
    (13, cloth(None, 'Ẹ̀wù mi ti di àtijọ́. Fún mi ní tuntun.', 'uwe', 'ugo', ['shoes', 'okpu', 'bag'], '"Ti di àtijọ́" = has become old.', "« Ti di àtijọ́ » = est devenu vieux.")),
    (17, m(None, 'Which cloth is woven by hand on a loom?', 'Quel tissu est tissé à la main ?', 'Aṣọ òkè', ['Aṣọ òkè', 'Àdìrẹ', 'Gèlè', 'Fìlà'])),
])

A = 'yo-k4c3-'
C3 = topic(A, [
    ('Gbóná', 'Hot', 'Chaud', None, None),
    ('Tutù', 'Cold', 'Froid', None, None),
    ('Ọbẹ̀', 'Stew, soup', 'Ragoût, sauce', None, None),
    ('Ẹ̀wẹ̀dú', 'Jute leaf soup', 'Soupe de corète', '"Ẹ̀wẹ̀dú" = the slippery green soup eaten with àmàlà.', "« Ẹ̀wẹ̀dú » = la soupe verte gluante qu'on mange avec l'àmàlà."),
    ('Àmàlà', 'Yam flour swallow', "Pâte de farine d'igname", '"Àmàlà" = a soft brown swallow from yam flour.', "« Àmàlà » = une pâte brune de farine d'igname."),
    ('Ṣọ́ra', 'Be careful', 'Fais attention', None, None),
], [
    (1, cook(None, 'Ṣọ́ra! Ìkòkò gbóná. Gbé omi tutù wá.', 'water', 'woman', ['salt', 'wood', 'plate'], 'The pot is hot: bring cold water.', "La marmite est chaude : apporte de l'eau froide.")),
    (5, m(None, 'Túndé drinks from the clay pot: "Omi yìí tutù!" How is the water?', 'Túndé boit à la jarre : « Omi yìí tutù ! » Comment est l\'eau ?', 'Cold',
          ['Cold', 'Hot', 'Dirty', 'Red'], ['Froide', 'Chaude', 'Sale', 'Rouge'], talk=talk('ugo', 'Omi yìí tutù!', False, 'Ó dáa!'))),
    (9, cook(None, 'Àmàlà àti ẹ̀wẹ̀dú ti jinná. Gbé e wá.', 'food', 'woman', ['plate', 'salt', 'pepper'], 'Àmàlà and ẹ̀wẹ̀dú are ready.', "L'àmàlà et l'ẹ̀wẹ̀dú sont prêts.")),
    (13, m(None, 'The stew just came off the fire. Which word fits?', 'Le ragoût sort du feu. Quel mot convient ?', 'Gbóná', ['Gbóná', 'Tutù', 'Kékeré', 'Tuntun'])),
    (17, cook(None, 'Gba oúnjẹ rẹ, ṣọ́ra, ó gbóná!', 'eat', 'woman', ['sit', 'stand', 'water'], 'Take your food: careful, it is hot!', "Prends ton plat : attention, c'est chaud !")),
])

A = 'yo-k4c4-'
C4 = topic(A, [
    ('Ó wọ́n', "It's expensive", "C'est cher", None, None),
    ('Kò wọ́n', "It's cheap", "Ce n'est pas cher", '"Kò wọ́n" = it is not dear.', "« Kò wọ́n » = ce n'est pas cher."),
    ('Wúwo', 'Heavy', 'Lourd', None, None),
    ('Fúyẹ́', 'Light (not heavy)', 'Léger', None, None),
    ('Jù', 'Too (much)', 'Trop', None, None),
    ('Díẹ̀', 'A little', 'Un peu', None, None),
], [
    (1, m(None, 'Bísí hears the price of the aṣọ òkè: "Háà! Ó wọ́n jù!" What does she think?', 'Bísí entend le prix de l\'aṣọ òkè : « Háà ! Ó wọ́n jù ! » Que pense-t-elle ?',
          "It's too expensive", ["It's too expensive", "It's too cheap", "It's too big", "It's too heavy"], ["C'est trop cher", "Ce n'est pas assez cher", "C'est trop grand", "C'est trop lourd"],
          talk=talk('woman', 'Háà! Ó wọ́n jù!'))),
    (5, put(None, 'Àpò ìrẹsì wúwo. Fi sábẹ́ bẹ́ǹṣì.', 'rice', 'bench', 'ugo', [('rice', 'shelf'), ('bread', 'bench'), ('sugar', 'basket')],
            '"Wúwo" = heavy: the heavy rice goes under the bench.', "« Wúwo » = lourd : le riz lourd va sous le banc.")),
    (9, put(None, 'Búrẹ́dì fúyẹ́. Fi sínú apẹ̀rẹ̀.', 'bread', 'basket', 'woman', [('bread', 'bench'), ('eggs', 'shelf'), ('soap', 'basket')],
            '"Fúyẹ́" = light: the bread goes in the basket.', "« Fúyẹ́ » = léger : le pain va dans le panier.")),
    (13, m(None, 'Soap for ₦10? That is...', 'Du savon pour 10 ₦ ? C\'est...', 'Kò wọ́n', ['Kò wọ́n', 'Ó wọ́n jù', 'Ó wúwo', 'Ó gbóná'])),
    (17, pay(None, 'Ẹ ṣé! Ẹ̀dínwó: ọgbọ̀n náírà nìkan.', 30, 'elder', '"Nìkan" = only: with a discount, only ₦30.', "« Nìkan » = seulement : avec la réduction, 30 ₦ seulement.")),
])

C5 = revision('yo-k4c5-', [C1, C2, C3, C4])

C6 = day('yo-k4c6-', [
    (1, cloth(None, 'Ẹ káàárọ̀! Mo fẹ́ gèlè tuntun.', 'ichafu', 'woman', ['akwa', 'okpu', 'bag'], 'A new gèlè for Bísí.', "Un nouveau gèlè pour Bísí.")),
    (4, m(None, 'She ties it: what do you say?', "Elle l'attache : que dis-tu ?", 'Ó lẹ́wà!', ['Ó lẹ́wà!', 'Ó wúwo!', 'Ó tutù!', 'Kò sí!'], talk=talk('woman', 'Ṣé ó dára?', True, 'Ẹ ṣé!'))),
    (7, cloth(None, 'Bàtà ńlá fún mi.', 'shoes', 'ugo', ['okpu', 'uwe', 'akwa'], 'Big sandals for Túndé.', "De grandes sandales pour Túndé.")),
    (10, put(None, 'Fi epo sábẹ́ bẹ́ǹṣì: ó wúwo.', 'oil', 'bench', 'elder', [('oil', 'basket'), ('rice', 'shelf'), ('eggs', 'bench')], 'The oil is heavy.', "L'huile est lourde.")),
    (13, m(None, 'A small cup of water for ₦100? Olóyè Àjàyí laughs:', "Une petite tasse d'eau pour 100 ₦ ? Olóyè Àjàyí rit :", 'Ó wọ́n jù!',
           ['Ó wọ́n jù!', 'Kò wọ́n!', 'Ó fúyẹ́!', 'Ó tuntun!'], talk=talk('elder', 'Ọgọ́rùn-ún náírà? Háà!', False, 'Ó dáa!'))),
    (16, cook(None, 'Ọbẹ̀ gbóná ti jinná. Gbé àwo wá.', 'plate', 'woman', ['food', 'water', 'salt'], 'Dinner: bring the plates.', "Le dîner : apporte les assiettes.")),
    (19, cook(None, 'Gba oúnjẹ rẹ, kí o jókòó.', 'eat', 'woman', ['sit', 'stand', 'water'], 'Eat while it is hot!', "Mange tant que c'est chaud !")),
], [C1, C2, C3, C4])

C7 = boss('yo-k4c7-',
          m(None, 'The describing test. Big and small are...', "L'épreuve. Grand et petit se disent...", 'Ńlá àti kékeré',
            ['Ńlá àti kékeré', 'Gbóná àti tutù', 'Wúwo àti fúyẹ́', 'Tuntun àti àtijọ́'], talk=talk('woman', 'Ìdánwò ni!', False, 'Ó dáa!')),
          m(None, 'Ìyá Ṣọ́ọ̀bù: "Ojú rẹ là!" What does she mean?', 'Ìyá Ṣọ́ọ̀bù : « Ojú rẹ là ! » Que veut-elle dire ?', 'You notice everything',
            ['You notice everything', 'Your eyes hurt', 'You are sleepy', 'You are lost'], ['Tu remarques tout', 'Tes yeux te font mal', 'Tu as sommeil', 'Tu es perdu'],
            ex='"Ojú rẹ là" = your eyes are open: you are sharp.', exf="« Ojú rẹ là » = tes yeux sont ouverts : tu es vif.", talk=talk('woman', 'Ojú rẹ là!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('yo-k4c-1', 'Ńlá àti kékeré: big and small', 'Ńlá àti kékeré : grand et petit', C1),
      ('yo-k4c-2', 'Tuntun: new cloth', 'Tuntun : du tissu neuf', C2),
      ('yo-k4c-3', 'Gbóná àti tutù: hot and cold', 'Gbóná àti tutù : chaud et froid', C3),
      ('yo-k4c-4', 'Ó wọ́n jù: dear, cheap, heavy, light', 'Ó wọ́n jù : cher, bon marché, lourd, léger', C4),
      ('yo-k4c-5', 'Revision: the describing chest', 'Révision : le coffre des descriptions', C5),
      ('yo-k4c-6', 'Ọjọ́ ọjà: a market day', 'Ọjọ́ ọjà : un jour de marché', C6),
      ('yo-k4c-7', 'Ìdánwò: the describing test', "Ìdánwò : l'épreuve des descriptions", C7)]

if __name__ == '__main__':
    yk.write(START, END, 4, {1: S1, 2: S2, 3: S3})
