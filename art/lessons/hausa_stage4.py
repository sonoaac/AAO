"""Hausa stage 4, Shago (the corner shop): 3 sections x 7 lessons (12/13, notes/hausa-plan.md).
You mind Mai Shago's shop (scene 'shop', art/blender/hausa_scene.py shop): customers ask for things, cups by colour,
deliveries paid with ₦10 notes (Hausa counts in tens: ashirin, talatin, arba'in ...), things put on / in / under.
  1 Buying, colours and prices      2 I want, I have (ina so / ina da, saya / sayar, nawa / naka / tawa, babu / akwai)
  3 Describing things (babba / ƙarami + sabo / tsoho at the cloth stall, zafi / sanyi in the kitchen, tsada / araha, nauyi)
Run AFTER hausa_stage3.py:  python art/lessons/hausa_stage4.py   (every line needs native review)
Colours: ja / fari / baƙi are in every source; rawaya (yellow) is also said "ruwan ɗorawa". Adjectives usually come
BEFORE the noun with a linker (jan kofi = red cup); the lessons use that form and explain it."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('hk', HERE / 'hausa_kit.py')
hk = importlib.util.module_from_spec(spec); spec.loader.exec_module(hk)
spec3 = importlib.util.spec_from_file_location('h3', HERE / 'hausa_stage3.py')
h3 = importlib.util.module_from_spec(spec3); spec3.loader.exec_module(h3)
m, ty, talk, WHO = hk.m, hk.ty, hk.talk, hk.WHO
topic, day, revision, boss = hk.topic, hk.day, hk.revision, hk.boss
cook = h3.cook
START, END = '  // >>> stage-4 (art/lessons/hausa_stage4.py)', '  // <<< stage-4'

# ── scene helpers: labels must match SHOP_ACTIONS / CLOTH_ACTIONS (same as yoruba_stage4.py) ───────────────────────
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
A = 'ha-k4a1-'
A1 = topic(A, [
    ('Shago', 'Shop', 'Boutique', '"Shago" = a small shop; the shopkeeper is "mai shago" (owner of the shop).',
     "« Shago » = une petite boutique ; le boutiquier est « mai shago » (le propriétaire de la boutique)."),
    ('Sabulu', 'Soap', 'Savon', None, None),
    ('Burodi', 'Bread', 'Pain', None, None),
    ('Ƙwai', 'Egg', 'Œuf', None, None),
    ('Man ja', 'Palm oil', 'Huile de palme', '"Man ja" = red oil: palm oil (mai = oil, ja = red).', "« Man ja » = huile rouge : l'huile de palme (mai = huile, ja = rouge)."),
    ('Shinkafa', 'Rice', 'Riz', None, None),
    ('Sukari', 'Sugar', 'Sucre', None, None),
], [
    (1, m(None, "You mind Mai Shago's shop. A customer comes in. What do you ask?", "Tu gardes la boutique de Mai Shago. Un client entre. Que demandes-tu ?",
          'Me kuke so?', ['Me kuke so?', 'Wane ne?', 'Sai an jima!', 'Ku zauna.'],
          ex='"Me kuke so?" = what do you want? (ku = you, polite). To a boy: "Me kake so?", to a girl: "Me kike so?"',
          exf="« Me kuke so ? » = que voulez-vous ? (ku = vous, poli). À un garçon : « Me kake so ? », à une fille : « Me kike so ? »")),
    (3, shop(None, 'Ba ni sabulu.', 'soap', 'ugo', ['bread', 'eggs', 'oil'], '"Sabulu" = soap: the bars at the left of the counter.', "« Sabulu » = savon : les pains à gauche du comptoir.")),
    (6, shop(None, 'Don Allah, ba ni burodi.', 'bread', 'woman', ['soap', 'rice', 'sugar'], '"Burodi" = bread.', "« Burodi » = pain.")),
    (9, shop(None, 'Ina son ƙwai.', 'eggs', 'elder', ['bread', 'oil', 'rice'], '"Ƙwai" = eggs: say the ƙ with a pop.', "« Ƙwai » = œufs : dis le ƙ avec un claquement.")),
    (12, shop(None, 'Ba ni man ja.', 'oil', 'woman', ['eggs', 'sugar', 'soap'], 'Palm oil for the soup.', "De l'huile de palme pour la sauce.")),
    (15, shop(None, 'Shinkafa nake so.', 'rice', 'ugo', ['oil', 'bread', 'sugar'], 'It is rice that I want.', "C'est du riz que je veux.")),
    (18, shop(None, 'Don Allah, sukari kaɗan.', 'sugar', 'elder', ['soap', 'rice', 'eggs'], '"Kaɗan" = a little.', "« Kaɗan » = un peu.")),
])

A = 'ha-k4a2-'
A2 = topic(A, [
    ('Launi', 'Colour', 'Couleur', None, None),
    ('Ja', 'Red', 'Rouge', None, None),
    ('Fari', 'White', 'Blanc', None, None),
    ('Baƙi', 'Black', 'Noir', None, None),
    ('Rawaya', 'Yellow', 'Jaune', None, None),
    ('Kofi', 'Cup', 'Tasse', None, None),
], [
    (1, shop(None, 'Ba ni jan kofi.', 'cup_red', 'woman', ['cup_white', 'cup_black', 'cup_yellow'],
             'The colour comes BEFORE the thing with -n: ja + n = jan kofi, red cup.', "La couleur vient AVANT la chose avec -n : ja + n = jan kofi, tasse rouge.")),
    (5, shop(None, 'Farin kofi, don Allah.', 'cup_white', 'elder', ['cup_red', 'cup_black', 'cup_yellow'], '"Fari" = white: farin kofi.', "« Fari » = blanc : farin kofi.")),
    (9, shop(None, 'Ina son baƙin kofi.', 'cup_black', 'ugo', ['cup_red', 'cup_white', 'cup_yellow'], '"Baƙi" = black: baƙin kofi.', "« Baƙi » = noir : baƙin kofi.")),
    (13, shop(None, 'Kofi mai launin rawaya nake so.', 'cup_yellow', 'woman', ['cup_red', 'cup_white', 'cup_black'],
              '"Mai launin rawaya" = with a yellow colour.', "« Mai launin rawaya » = de couleur jaune.")),
    (16, m(None, 'Musa asks "Wane launi kake so?" What does he want to know?', 'Musa demande « Wane launi kake so ? » Que veut-il savoir ?', 'Which colour you want',
           ['Which colour you want', 'How much it is', 'Where the shop is', 'Who you are'], ['Quelle couleur tu veux', 'Combien ça coûte', 'Où est la boutique', 'Qui tu es'],
           talk=talk('ugo', 'Wane launi kake so?'))),
    (19, m(None, 'Blood, ripe pepper and palm oil are all...', "Le sang, le piment mûr et l'huile de palme sont tous...", 'ja', ['ja', 'fari', 'baƙi', 'rawaya'])),
])

TENS = [(20, 'Ashirin', 'Twenty', 'Vingt', None, None),
        (30, 'Talatin', 'Thirty', 'Trente', None, None),
        (40, "Arba'in", 'Forty', 'Quarante', None, None),
        (50, 'Hamsin', 'Fifty', 'Cinquante', None, None),
        (60, 'Sittin', 'Sixty', 'Soixante', None, None),
        (100, 'Ɗari', 'A hundred', 'Cent', None, None)]
A = 'ha-k4a3-'
A3 = topic(A, [(ha, en, fr, ex, exf) for _, ha, en, fr, ex, exf in TENS] + [('Naira', 'Naira (money)', 'Naira (argent)', None, None)], [
    (1, m(None, 'A customer asks "Nawa ne?" What does she want to know?', 'Une cliente demande « Nawa ne ? » Que veut-elle savoir ?', 'How much it is',
          ['How much it is', 'What colour it is', 'Where it is', 'Who you are'], ['Combien ça coûte', 'De quelle couleur', 'Où ça se trouve', 'Qui tu es'],
          talk=talk('woman', 'Burodi nawa ne?'), ex='"Nawa ne?" = how much is it?', exf="« Nawa ne ? » = c'est combien ?")),
    (4, pay(None, 'Naira ashirin ne.', 20, 'ugo', '"Naira ashirin" = ₦20: two ₦10 notes. The number comes after "naira".',
            "« Naira ashirin » = 20 ₦ : deux billets de 10 ₦. Le nombre vient après « naira ».")),
    (7, pay(None, 'Naira talatin, don Allah.', 30, 'woman', '"Talatin" = 30.', "« Talatin » = 30.")),
    (10, pay(None, "Naira arba'in ne.", 40, 'elder', "\"Arba'in\" = 40. Twenty to ninety come from Arabic.", "« Arba'in » = 40. De vingt à quatre-vingt-dix, les mots viennent de l'arabe.")),
    (13, pay(None, 'Naira hamsin.', 50, 'ugo', '"Hamsin" = 50.', "« Hamsin » = 50.")),
    (16, pay(None, 'Naira sittin ne, ɗana.', 60, 'elder', '"Sittin" = 60.', "« Sittin » = 60.")),
    (19, pay(None, 'Duka naira ɗari ne.', 100, 'woman', '"Duka" = all of it: ₦100, ten notes!', "« Duka » = le tout : 100 ₦, dix billets !")),
])

A = 'ha-k4a4-'
A4 = topic(A, [
    ('Sa', 'Put', 'Mettre', None, None),
    ('A kan', 'On (top of)', 'Sur', None, None),
    ('Cikin', 'In, inside', 'Dans', None, None),
    ('A ƙarƙashin', 'Under', 'Sous', None, None),
    ('Tebur', 'Table', 'Table', None, None),
    ('Kwando', 'Basket', 'Panier', None, None),
    ('Benci', 'Bench', 'Banc', None, None),
], [
    (2, put(None, 'Sa sabulu a kan tebur.', 'soap', 'shelf', 'woman', [('soap', 'basket'), ('bread', 'shelf'), ('rice', 'bench')],
            'Tap the soap, then the table. "A kan" = on.', "Touche le savon, puis la table. « A kan » = sur.")),
    (5, put(None, 'Sa burodi cikin kwando.', 'bread', 'basket', 'ugo', [('bread', 'shelf'), ('eggs', 'basket'), ('soap', 'bench')],
            '"Cikin" = into, inside.', "« Cikin » = dans.")),
    (8, put(None, 'Sa shinkafa a ƙarƙashin benci.', 'rice', 'bench', 'elder', [('rice', 'shelf'), ('sugar', 'bench'), ('oil', 'basket')],
            '"A ƙarƙashin" = under. The heavy rice goes under the bench.', "« A ƙarƙashin » = sous. Le riz lourd va sous le banc.")),
    (11, put(None, 'Sa ƙwai cikin kwando, a hankali!', 'eggs', 'basket', 'woman', [('eggs', 'shelf'), ('bread', 'basket'), ('sugar', 'shelf')],
             'Eggs in the basket, gently!', "Les œufs dans le panier, doucement !")),
    (14, put(None, 'Sa man ja a ƙarƙashin benci.', 'oil', 'bench', 'ugo', [('oil', 'shelf'), ('rice', 'bench'), ('soap', 'basket')], 'Oil under the bench.', "L'huile sous le banc.")),
    (17, put(None, 'Sa sukari a kan tebur.', 'sugar', 'shelf', 'elder', [('sugar', 'basket'), ('soap', 'shelf'), ('eggs', 'bench')], 'Sugar on the table.', "Le sucre sur la table.")),
])

A5 = revision('ha-k4a5-', [A1, A2, A3, A4])

A6 = day('ha-k4a6-', [
    (1, m(None, 'Morning. Mai Shago leaves you the shop. A customer asks for milk, but there is none. What do you say?',
          "Le matin. Mai Shago te laisse la boutique. Un client veut du lait, mais il n'y en a pas. Que dis-tu ?", 'Babu, yi haƙuri',
          ['Babu, yi haƙuri', 'Yana can', 'Na gode sosai', 'Barka da zuwa'], talk=talk('elder', 'Akwai madara?', False, 'Ba komai.'),
          ex='"Babu" = there is none. "Madara" = milk.', exf="« Babu » = il n'y en a pas. « Madara » = lait.")),
    (4, shop(None, 'Ba ni burodi da ƙwai.', 'bread', 'ugo', ['soap', 'oil', 'sugar'], '"Da" = and. Bread first.', "« Da » = et. Le pain d'abord.")),
    (7, shop(None, 'Kofi mai launin rawaya, don Allah.', 'cup_yellow', 'woman', ['cup_red', 'cup_black', 'cup_white'], 'The yellow cup.', "La tasse jaune.")),
    (10, pay(None, "Naira arba'in ne.", 40, 'elder', 'Pay the delivery: ₦40.', "Paie la livraison : 40 ₦.")),
    (13, put(None, 'Sa shinkafa a ƙarƙashin benci.', 'rice', 'bench', 'ugo', [('rice', 'basket'), ('soap', 'bench'), ('bread', 'shelf')], 'Put the delivery away.', "Range la livraison.")),
    (16, m(None, 'A man wants your ₦50 soap for ₦10. What do you say?', 'Un homme veut ton savon à 50 ₦ pour 10 ₦. Que dis-tu ?', "A'a, bai isa ba",
           ["A'a, bai isa ba", 'Ee, karɓa', 'Barka da zuwa', 'Na gane'], ex='"Bai isa ba" = it is not enough.', exf="« Bai isa ba » = ce n'est pas assez.")),
    (19, m(None, 'Mai Shago comes back: "Na gode, ka yi ƙoƙari!" What did you do?', "Mai Shago revient : « Na gode, ka yi ƙoƙari ! » Qu'as-tu fait ?", 'You did well',
           ['You did well', 'You were late', 'You lost money', 'You broke a cup'], ['Tu as bien travaillé', 'Tu étais en retard', "Tu as perdu de l'argent", 'Tu as cassé une tasse'])),
], [A1, A2, A3, A4])

A7 = boss('ha-k4a7-',
          shop('ha-x', 'Jarrabawa ce! Ba ni jan kofi.', 'cup_red', 'elder', ['cup_white', 'cup_black', 'cup_yellow'],
               'The shop test: Malam Garba wants the red cup.', "L'épreuve de la boutique : Malam Garba veut la tasse rouge."),
          m(None, 'Mai Shago says "Kai mai ciniki ne!" What are you now?', 'Mai Shago dit « Kai mai ciniki ne ! » Que es-tu maintenant ?', 'A trader',
            ['A trader', 'A teacher', 'A drummer', 'A chief'], ['Un commerçant', 'Un enseignant', 'Un tambourineur', 'Un chef'],
            ex='"Mai ciniki" = someone who trades (ciniki = trade, bargaining): your title for this stage!', exf="« Mai ciniki » = celui qui fait du commerce (ciniki) : ton titre !",
            talk=talk('woman', 'Kai mai ciniki ne!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('ha-k4a-1', 'Shago: things in the shop', 'Shago : les choses de la boutique', A1),
      ('ha-k4a-2', 'Launi: colours', 'Launi : les couleurs', A2),
      ('ha-k4a-3', 'Nawa ne? Prices in naira', 'Nawa ne ? Les prix en naira', A3),
      ('ha-k4a-4', 'A kan, cikin, a ƙarƙashin: on, in, under', 'A kan, cikin, a ƙarƙashin : sur, dans, sous', A4),
      ('ha-k4a-5', 'Revision: the shop chest', 'Révision : le coffre de la boutique', A5),
      ('ha-k4a-6', 'Rana a shago: a day in the shop', 'Rana a shago : une journée à la boutique', A6),
      ('ha-k4a-7', 'Jarrabawar shago: the shop test', "Jarrabawar shago : l'épreuve de la boutique", A7)]

# ══ Section 2: I want, I have ═══════════════════════════════════════════════════════════════════════════════
A = 'ha-k4b1-'
B1 = topic(A, [
    ('Ina so', 'I want', 'Je veux', None, None),
    ('Ba na so', "I don't want", 'Je ne veux pas', None, None),
    ('Ina da', 'I have', "J'ai", None, None),
    ('Ba ni da', "I don't have", "Je n'ai pas", None, None),
    ('Tana so', 'She wants', 'Elle veut', '"Tana" = she is; "yana" = he is.', "« Tana » = elle ; « yana » = il."),
    ('Na ƙoshi', 'I am full', "J'ai assez mangé", None, None),
], [
    (1, shop(None, 'Ina son sabulu.', 'soap', 'woman', ['bread', 'rice', 'eggs'], '"Ina son" = I want (son before the thing).', "« Ina son » = je veux (son devant la chose).")),
    (5, m(None, 'Musa offers you bread, but you are full. What do you say?', "Musa t'offre du pain, mais tu n'as plus faim. Que dis-tu ?", "A'a, na gode. Na ƙoshi",
          ["A'a, na gode. Na ƙoshi", 'Ina so sosai', 'Ina jin yunwa', 'Ban gane ba'], talk=talk('ugo', 'Kana son burodi?', False, 'Madalla!'),
          ex='"Na ƙoshi" = I am full. Say "na gode" to be kind.', exf="« Na ƙoshi » = j'ai assez mangé. Dis « na gode » pour être gentil.")),
    (9, m(None, 'Amina says "Ina da ƙanne biyu." What does she have?', 'Amina dit « Ina da ƙanne biyu. » Qu\'a-t-elle ?', 'Two younger siblings',
          ['Two younger siblings', 'Two cups', 'Two shops', 'No siblings'], ['Deux cadets', 'Deux tasses', 'Deux boutiques', 'Pas de frères et sœurs'],
          talk=talk('woman', 'Ina da ƙanne biyu.'))),
    (13, shop(None, 'Babu sukari a gida. Ina son sukari.', 'sugar', 'elder', ['oil', 'soap', 'rice'], '"A gida" = at home.', "« A gida » = à la maison.")),
])

A = 'ha-k4b2-'
B2 = topic(A, [
    ('Saya', 'Buy', 'Acheter', None, None),
    ('Sayar', 'Sell', 'Vendre', None, None),
    ('Mai saye', 'Customer, buyer', 'Client, acheteur', None, None),
    ('Kaya', 'Goods, things', 'Marchandises, affaires', None, None),
    ('Canji', 'Change (money back)', 'Monnaie (rendue)', None, None),
    ('Ragi', 'Discount', 'Réduction', None, None),
], [
    (1, m(None, 'Amina says "Ina so in sayi burodi." What does she want to do?', 'Amina dit « Ina so in sayi burodi. » Que veut-elle faire ?', 'Buy bread',
          ['Buy bread', 'Sell bread', 'Bake bread', 'Eat bread'], ['Acheter du pain', 'Vendre du pain', 'Faire du pain', 'Manger du pain'],
          talk=talk('woman', 'Ina so in sayi burodi.'), ex='"Sayi" = buy, the form of "saya" before a thing.', exf="« Sayi » = acheter, la forme de « saya » devant une chose.")),
    (4, shop(None, 'Ina so in sayi burodi.', 'bread', 'woman', ['eggs', 'soap', 'oil'], 'Sell her the bread.', "Vends-lui le pain.")),
    (8, m(None, 'What does Mai Shago do all day?', 'Que fait Mai Shago toute la journée ?', 'Yana sayar da kaya', ['Yana sayar da kaya', 'Yana rawa', 'Yana barci', 'Yana karatu'],
          ex='"Yana sayar da kaya" = he is selling goods.', exf="« Yana sayar da kaya » = il vend des marchandises.")),
    (12, pay(None, 'Ga canjinka: naira talatin.', 30, 'ugo', 'Count out the ₦30 change.', "Compte les 30 ₦ de monnaie.")),
    (16, m(None, 'A customer asks "Akwai ragi?" What is he asking for?', 'Un client demande « Akwai ragi ? » Que demande-t-il ?', 'A discount',
           ['A discount', 'A cup', 'Change', 'The time'], ['Une réduction', 'Une tasse', 'La monnaie', "L'heure"], talk=talk('elder', 'Akwai ragi?'))),
])

A = 'ha-k4b3-'
B3 = topic(A, [
    ('Nawa', 'Mine (a masculine thing)', 'À moi (chose masculine)', '"Nawa" = mine, for a masculine thing; for a feminine thing: "tawa". (Said differently, nawa also = how many.)',
     "« Nawa » = à moi, pour une chose masculine ; pour une chose féminine : « tawa ». (Dit autrement, nawa = combien.)"),
    ('Tawa', 'Mine (a feminine thing)', 'À moi (chose féminine)', None, None),
    ('Naka', 'Yours (to a boy)', 'À toi (garçon)', None, None),
    ('Namu', 'Ours', 'À nous', None, None),
    ('Na wane ne?', 'Whose is it?', 'À qui est-ce ?', None, None),
    ('Wancan', 'That', 'Ça, celui-là', None, None),
], [
    (1, m(None, 'Musa holds up sandals: "Na wane ne wannan takalmi?" What is he asking?', 'Musa montre des sandales : « Na wane ne wannan takalmi ? » Que demande-t-il ?', 'Whose is this?',
          ['Whose is this?', 'What is this?', 'How much is this?', 'Where is this?'], ['À qui est-ce ?', "Qu'est-ce que c'est ?", 'Combien ça coûte ?', 'Où est-ce ?'],
          talk=talk('ugo', 'Na wane ne wannan takalmi?'))),
    (5, m(None, 'They are your sandals. What do you answer?', "Ce sont tes sandales. Que réponds-tu ?", 'Nawa ne', ['Nawa ne', 'Naka ne', 'Namu ne', 'Na wane ne'],
          ex='"Takalmi" is masculine, so: nawa ne = it is mine.', exf="« Takalmi » est masculin, donc : nawa ne = c'est à moi.")),
    (9, cloth(None, 'Takalmina ne wancan. Ba ni.', 'shoes', 'ugo', ['uwe', 'okpu', 'bag'], '"Takalmina" = my sandals.', "« Takalmina » = mes sandales.")),
    (13, m(None, 'Amina points at her own bag (jaka is feminine): "___ ce wannan jaka."', 'Amina montre son propre sac (jaka est féminin) : « ___ ce wannan jaka. »', 'Tawa',
           ['Tawa', 'Nawa', 'Naka', 'Namu'], ex='A feminine thing takes "tawa" and "ce": tawa ce = it is mine.', exf="Une chose féminine prend « tawa » et « ce » : tawa ce = c'est à moi.")),
    (17, cloth(None, 'Jakar Amina ce. Ba ta.', 'bag', 'woman', ['okpu', 'uwe', 'ichafu'], '"Jakar Amina" = Amina\'s bag: the owner comes after the thing. "Ba ta" = give her.',
               "« Jakar Amina » = le sac d'Amina : le propriétaire vient après la chose. « Ba ta » = donne-lui.")),
])

A = 'ha-k4b4-'
B4 = topic(A, [
    ('Akwai', 'There is', 'Il y a', None, None),
    ('Babu', "There isn't any", "Il n'y en a pas", None, None),
    ('Ya ƙare', "It's finished, sold out", "C'est fini, épuisé", None, None),
    ('Madara', 'Milk', 'Lait', None, None),
    ('Gobe', 'Tomorrow', 'Demain', None, None),
    ('Yau', 'Today', "Aujourd'hui", None, None),
], [
    (1, m(None, 'A customer: "Akwai ƙwai?" There are eggs. What do you say?', 'Un client : « Akwai ƙwai ? » Il y a des œufs. Que dis-tu ?', 'Ee, akwai',
          ['Ee, akwai', "A'a, babu", 'Ya ƙare', 'Ban gane ba'], talk=talk('elder', 'Akwai ƙwai?', False, 'Madalla!'))),
    (4, shop(None, 'Madalla, ba ni ƙwai.', 'eggs', 'elder', ['bread', 'rice', 'sugar'], 'Give him the eggs.', "Donne-lui les œufs.")),
    (8, m(None, 'All the bread is sold. What do you say?', 'Tout le pain est vendu. Que dis-tu ?', 'Burodi ya ƙare', ['Burodi ya ƙare', 'Akwai burodi', 'Ina son burodi', 'Jan burodi'],
          ex='"Ya ƙare" = it has finished.', exf="« Ya ƙare » = c'est fini.")),
    (12, m(None, 'The customer asks when bread will come: tell him tomorrow.', 'Le client demande quand le pain arrive : dis-lui demain.', 'Gobe',
           ['Gobe', 'Jiya', 'Yau', 'Yanzu'], ex='"Gobe" = tomorrow, "jiya" = yesterday.', exf="« Gobe » = demain, « jiya » = hier.")),
    (16, shop(None, 'Akwai sabulu? Ba ni ɗaya.', 'soap', 'ugo', ['eggs', 'oil', 'bread'], '"Ɗaya" = one (of them).', "« Ɗaya » = un (d'entre eux).")),
])

B5 = revision('ha-k4b5-', [B1, B2, B3, B4])

B6 = day('ha-k4b6-', [
    (1, shop(None, 'Ina kwana! Ina so in sayi shinkafa.', 'rice', 'woman', ['oil', 'sugar', 'eggs'], 'Morning customer.', "Cliente du matin.")),
    (4, m(None, 'Malam Garba: "Akwai madara?" The milk is finished.', 'Malam Garba : « Akwai madara ? » Le lait est fini.', 'Madara ta ƙare, Malam',
          ['Madara ta ƙare, Malam', 'Akwai madara, Malam', 'Ina son madara, Malam', 'Nawa ne, Malam'], talk=talk('elder', 'Akwai madara?', False, 'Ba komai.'),
          ex='"Madara" is feminine, so "ta ƙare" (it has finished).', exf="« Madara » est féminin, donc « ta ƙare » (c'est fini).")),
    (7, pay(None, 'Naira hamsin ne.', 50, 'ugo', 'Pay ₦50 for the delivery.', "Paie 50 ₦ pour la livraison.")),
    (10, cloth(None, 'Na wane ne wannan ɗankwali? Nawa ne! Ba ni.', 'ichafu', 'woman', ['okpu', 'akwa', 'bag'], '"Ɗankwali" = head-tie. It is Amina\'s.', "« Ɗankwali » = foulard de tête. C'est celui d'Amina.")),
    (13, m(None, 'Musa: "Ba ni da kuɗi." What is his problem?', 'Musa : « Ba ni da kuɗi. » Quel est son problème ?', 'He has no money',
           ['He has no money', 'He is hungry', 'He is lost', 'He is tired'], ["Il n'a pas d'argent", 'Il a faim', 'Il est perdu', 'Il est fatigué'],
           talk=talk('ugo', 'Kai! Ba ni da kuɗi.'))),
    (16, shop(None, 'Ina son farin kofi.', 'cup_white', 'elder', ['cup_black', 'cup_red', 'cup_yellow'], 'A white cup.', "Une tasse blanche.")),
    (19, m(None, 'Closing time: you sold a lot. What do you say?', 'La fermeture : tu as beaucoup vendu. Que dis-tu ?', 'Na sayar da yawa yau!',
           ['Na sayar da yawa yau!', 'Na sayi da yawa yau!', 'Babu kome yau!', 'Ya ƙare gobe!'], ex='"Da yawa" = a lot.', exf="« Da yawa » = beaucoup.")),
], [B1, B2, B3, B4])

B7 = boss('ha-k4b7-',
          m(None, 'The want-and-have test. A customer: "Akwai sukari?" You have some.', "L'épreuve. Un client : « Akwai sukari ? » Tu en as.", 'Ee, akwai',
            ['Ee, akwai', "A'a, babu", 'Ya ƙare', 'Ba na so'], talk=talk('ugo', 'Akwai sukari?', False, 'Madalla!')),
          m(None, 'Mai Shago: "Ka iya ciniki!" What do you know?', 'Mai Shago : « Ka iya ciniki ! » Que sais-tu ?', 'How to trade',
            ['How to trade', 'How to cook', 'How to dance', 'How to read'], ['Faire du commerce', 'Cuisiner', 'Danser', 'Lire'], talk=talk('woman', 'Ka iya ciniki!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('ha-k4b-1', 'Ina so, ina da: I want, I have', "Ina so, ina da : je veux, j'ai", B1),
      ('ha-k4b-2', 'Saya da sayarwa: buying and selling', 'Saya da sayarwa : acheter et vendre', B2),
      ('ha-k4b-3', 'Nawa da naka: mine and yours', 'Nawa da naka : à moi et à toi', B3),
      ('ha-k4b-4', 'Babu: there is none', "Babu : il n'y en a pas", B4),
      ('ha-k4b-5', 'Revision: the want chest', 'Révision : le coffre des envies', B5),
      ('ha-k4b-6', 'Masu saye: a day of customers', 'Masu saye : une journée de clients', B6),
      ('ha-k4b-7', 'Jarrabawa: the want-and-have test', "Jarrabawa : l'épreuve vouloir-avoir", B7)]

# ══ Section 3: describing things ═════════════════════════════════════════════════════════════════════════════
A = 'ha-k4c1-'
C1 = topic(A, [
    ('Babba', 'Big', 'Grand', '"Babba" = big; before a thing: babban (m.) / babbar (f.).', "« Babba » = grand ; devant une chose : babban (m.) / babbar (f.)."),
    ('Ƙarami', 'Small', 'Petit', None, None),
    ('Zane', 'Wrapper cloth', 'Pagne', None, None),
    ('Riga', 'Shirt, gown', 'Chemise, boubou', None, None),
    ('Hula', 'Cap', 'Bonnet', None, None),
    ('Ɗankwali', 'Head-tie', 'Foulard de tête', None, None),
    ('Takalmi', 'Shoes, sandals', 'Chaussures, sandales', None, None),
], [
    (1, cloth(None, 'Don Allah, ba ni babban zane.', 'akwa', 'woman', ['uwe', 'okpu', 'ichafu'], 'At the cloth stall in the kasuwa. "Babban zane" = big cloth.',
              "À l'étal de tissus du kasuwa. « Babban zane » = grand pagne.")),
    (4, cloth(None, 'Ƙaramar hula don ɗana.', 'okpu', 'elder', ['uwe', 'shoes', 'bag'], 'A small cap for his son: "hula" is feminine, so "ƙaramar".',
              "Un petit bonnet pour son fils : « hula » est féminin, donc « ƙaramar ».")),
    (7, cloth(None, 'Ina son wannan riga.', 'uwe', 'ugo', ['akwa', 'okpu', 'shoes'], '"Riga" = shirt, gown.', "« Riga » = chemise, boubou.")),
    (10, cloth(None, 'Babban ɗankwali nake so!', 'ichafu', 'woman', ['akwa', 'uwe', 'bag'], 'A BIG ɗankwali for the wedding!', "Un GRAND ɗankwali pour le mariage !")),
    (13, cloth(None, 'Takalmina ƙarami ne. Ba ni takalmi.', 'shoes', 'ugo', ['okpu', 'bag', 'uwe'], '"Takalmina ƙarami ne" = my sandals are small.', "« Takalmina ƙarami ne » = mes sandales sont petites.")),
    (16, m(None, 'Which is the opposite of "babba"?', 'Quel est le contraire de « babba » ?', 'Ƙarami', ['Ƙarami', 'Ja', 'Sabo', 'Zafi'])),
    (19, cloth(None, 'Karɓi kuɗi.', 'money', 'elder', ['akwa', 'okpu', 'shoes'], 'Take the money.', "Prends l'argent.")),
])

A = 'ha-k4c2-'
C2 = topic(A, [
    ('Sabo', 'New', 'Neuf', None, None),
    ('Tsoho', 'Old', 'Vieux', None, None),
    ('Kyau', 'Beauty, goodness', 'Beauté', None, None),
    ('Rini', 'Dyeing', 'Teinture', '"Rini" = dyeing: Kano\'s Kofar Mata dye pits have dyed cloth with indigo for centuries.',
     "« Rini » = la teinture : les fosses de Kofar Mata à Kano teignent le tissu à l'indigo depuis des siècles."),
    ('Saƙi', 'Hand-woven cloth', 'Tissu tissé main', None, None),
    ('Ya yi kyau', 'It is beautiful', "C'est beau", None, None),
], [
    (1, m(None, 'Amina shows her new zane: "Sabon zane ne!" What is it?', 'Amina montre son nouveau pagne : « Sabon zane ne ! » Qu\'est-ce que c\'est ?', 'New cloth',
          ['New cloth', 'Old cloth', 'A new cap', 'A big bag'], ['Un tissu neuf', 'Un vieux tissu', 'Un bonnet neuf', 'Un grand sac'], talk=talk('woman', 'Sabon zane ne!', True, 'Ya yi kyau!'))),
    (5, cloth(None, 'Ina son sabon zane don Sallah.', 'akwa', 'elder', ['uwe', 'ichafu', 'bag'], '"Don Sallah" = for the Sallah festival.', "« Don Sallah » = pour la fête de la Sallah.")),
    (9, m(None, 'What do you say about a beautiful saƙi?', "Que dis-tu d'un beau saƙi ?", 'Ya yi kyau!', ['Ya yi kyau!', 'Ya ƙare!', 'Babu!', 'Na gaji!'])),
    (13, cloth(None, 'Rigata ta tsufa. Ba ni sabuwa.', 'uwe', 'ugo', ['shoes', 'okpu', 'bag'], '"Ta tsufa" = it has got old. "Sabuwa" = a new one (feminine).',
               "« Ta tsufa » = elle a vieilli. « Sabuwa » = une neuve (féminin).")),
    (17, m(None, 'In the old dye pits of Kano (Kofar Mata), cloth is dyed with...', 'Dans les anciennes fosses de teinture de Kano (Kofar Mata), le tissu est teint avec...', 'Indigo',
           ['Indigo', 'Palm oil', 'Milk', 'Sugar'], ['Indigo', "L'huile de palme", 'Le lait', 'Le sucre'])),
])

A = 'ha-k4c3-'
C3 = topic(A, [
    ('Zafi', 'Heat, hot', 'Chaleur, chaud', None, None),
    ('Sanyi', 'Cold', 'Froid', None, None),
    ('Miya', 'Soup, stew', 'Sauce, ragoût', None, None),
    ('Miyan kuka', 'Baobab-leaf soup', 'Sauce aux feuilles de baobab', '"Miyan kuka" = the green-brown soup of dried baobab leaves, eaten with tuwo.',
     "« Miyan kuka » = la sauce de feuilles de baobab séchées, mangée avec le tuwo."),
    ('Tuwo', 'Soft swallow (tuwo)', 'Pâte (tuwo)', '"Tuwo shinkafa" = a soft swallow of rice, shaped by hand.', "« Tuwo shinkafa » = une pâte de riz, façonnée à la main."),
    ('Kula', 'Be careful', 'Fais attention', None, None),
], [
    (1, cook(None, 'Kula! Tukunya tana da zafi. Kawo ruwan sanyi.', 'water', 'woman', ['salt', 'wood', 'plate'], 'The pot is hot: bring cold water.', "La marmite est chaude : apporte de l'eau froide.")),
    (5, m(None, 'Musa drinks from the clay pot: "Ruwan nan da sanyi!" How is the water?', "Musa boit à la jarre : « Ruwan nan da sanyi ! » Comment est l'eau ?", 'Cold',
          ['Cold', 'Hot', 'Dirty', 'Red'], ['Froide', 'Chaude', 'Sale', 'Rouge'], talk=talk('ugo', 'Ruwan nan da sanyi!', False, 'Madalla!'))),
    (9, cook(None, 'Tuwo da miyan kuka sun nuna. Kawo su.', 'food', 'woman', ['plate', 'salt', 'pepper'], 'Tuwo and miyan kuka are ready.', "Le tuwo et le miyan kuka sont prêts.")),
    (13, m(None, 'The soup just came off the fire. Which word fits?', 'La sauce sort du feu. Quel mot convient ?', 'Zafi', ['Zafi', 'Sanyi', 'Ƙarami', 'Sabo'])),
    (17, cook(None, 'Ga abinci. Kula, da zafi!', 'eat', 'woman', ['sit', 'stand', 'water'], 'Take your food: careful, it is hot!', "Prends ton plat : attention, c'est chaud !")),
])

A = 'ha-k4c4-'
C4 = topic(A, [
    ('Tsada', 'Expensive, dearness', 'Cher, cherté', None, None),
    ('Araha', 'Cheap, cheapness', 'Bon marché', None, None),
    ('Nauyi', 'Heavy, weight', 'Lourd, poids', None, None),
    ('Sauƙi', 'Light, easy', 'Léger, facile', None, None),
    ('Da yawa', 'A lot, too much', 'Beaucoup, trop', None, None),
    ('Kaɗan', 'A little', 'Un peu', None, None),
], [
    (1, m(None, 'Amina hears the price of the saƙi: "Kai! Ya yi tsada!" What does she think?', "Amina entend le prix du saƙi : « Kai ! Ya yi tsada ! » Que pense-t-elle ?",
          "It's too expensive", ["It's too expensive", "It's too cheap", "It's too big", "It's too heavy"], ["C'est trop cher", "Ce n'est pas assez cher", "C'est trop grand", "C'est trop lourd"],
          talk=talk('woman', 'Kai! Ya yi tsada!'))),
    (5, put(None, 'Shinkafa tana da nauyi. Sa ta a ƙarƙashin benci.', 'rice', 'bench', 'ugo', [('rice', 'shelf'), ('bread', 'bench'), ('sugar', 'basket')],
            '"Tana da nauyi" = it has weight: heavy. The rice goes under the bench.', "« Tana da nauyi » = elle a du poids : lourde. Le riz va sous le banc.")),
    (9, put(None, 'Burodi ba shi da nauyi. Sa shi cikin kwando.', 'bread', 'basket', 'woman', [('bread', 'bench'), ('eggs', 'shelf'), ('soap', 'basket')],
            '"Ba shi da nauyi" = it has no weight: light. The bread goes in the basket.', "« Ba shi da nauyi » = il n'a pas de poids : léger. Le pain va dans le panier.")),
    (13, m(None, 'Soap for ₦10? That is...', "Du savon pour 10 ₦ ? C'est...", 'Da araha', ['Da araha', 'Ya yi tsada', 'Yana da nauyi', 'Yana da zafi'])),
    (17, pay(None, 'Na gode! Ragi: naira talatin kaɗai.', 30, 'elder', '"Kaɗai" = only: with a discount, only ₦30.', "« Kaɗai » = seulement : avec la réduction, 30 ₦ seulement.")),
])

C5 = revision('ha-k4c5-', [C1, C2, C3, C4])

C6 = day('ha-k4c6-', [
    (1, cloth(None, 'Ina kwana! Ina son sabon ɗankwali.', 'ichafu', 'woman', ['akwa', 'okpu', 'bag'], 'A new ɗankwali for Amina.', "Un nouveau ɗankwali pour Amina.")),
    (4, m(None, 'She ties it: what do you say?', "Elle l'attache : que dis-tu ?", 'Ya yi kyau!', ['Ya yi kyau!', 'Yana da nauyi!', 'Da sanyi!', 'Babu!'], talk=talk('woman', 'Ya yi kyau?', True, 'Na gode!'))),
    (7, cloth(None, 'Babban takalmi don ni.', 'shoes', 'ugo', ['okpu', 'uwe', 'akwa'], 'Big sandals for Musa.', "De grandes sandales pour Musa.")),
    (10, put(None, 'Sa man ja a ƙarƙashin benci: yana da nauyi.', 'oil', 'bench', 'elder', [('oil', 'basket'), ('rice', 'shelf'), ('eggs', 'bench')], 'The oil is heavy.', "L'huile est lourde.")),
    (13, m(None, 'A small cup of water for ₦100? Malam Garba laughs:', "Une petite tasse d'eau pour 100 ₦ ? Malam Garba rit :", 'Ya yi tsada!',
           ['Ya yi tsada!', 'Da araha!', 'Sauƙi!', 'Sabo!'], talk=talk('elder', 'Naira ɗari? Kai!', False, 'Madalla!'))),
    (16, cook(None, 'Miya mai zafi ta nuna. Kawo faranti.', 'plate', 'woman', ['food', 'water', 'salt'], 'Dinner: bring the plates.', "Le dîner : apporte les assiettes.")),
    (19, cook(None, 'Ga abinci! Karɓa, ka zauna.', 'eat', 'woman', ['sit', 'stand', 'water'], 'Eat while it is hot!', "Mange tant que c'est chaud !")),
], [C1, C2, C3, C4])

C7 = boss('ha-k4c7-',
          m(None, 'The describing test. Big and small are...', "L'épreuve. Grand et petit se disent...", 'Babba da ƙarami',
            ['Babba da ƙarami', 'Zafi da sanyi', 'Nauyi da sauƙi', 'Sabo da tsoho'], talk=talk('woman', 'Jarrabawa ce!', False, 'Madalla!')),
          m(None, 'Mai Shago: "Ka iya bayani!" What can you do?', 'Mai Shago : « Ka iya bayani ! » Que sais-tu faire ?', 'Describe things well',
            ['Describe things well', 'Sleep a lot', 'Run fast', 'Sing'], ['Bien décrire les choses', 'Dormir beaucoup', 'Courir vite', 'Chanter'],
            ex='"Bayani" = explaining, describing.', exf="« Bayani » = explication, description.", talk=talk('woman', 'Ka iya bayani!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('ha-k4c-1', 'Babba da ƙarami: big and small', 'Babba da ƙarami : grand et petit', C1),
      ('ha-k4c-2', 'Sabo: new cloth', 'Sabo : du tissu neuf', C2),
      ('ha-k4c-3', 'Zafi da sanyi: hot and cold', 'Zafi da sanyi : chaud et froid', C3),
      ('ha-k4c-4', 'Ya yi tsada: dear, cheap, heavy, light', 'Ya yi tsada : cher, bon marché, lourd, léger', C4),
      ('ha-k4c-5', 'Revision: the describing chest', 'Révision : le coffre des descriptions', C5),
      ('ha-k4c-6', 'Ranar kasuwa: a market day', 'Ranar kasuwa : un jour de marché', C6),
      ('ha-k4c-7', 'Jarrabawa: the describing test', "Jarrabawa : l'épreuve des descriptions", C7)]

if __name__ == '__main__':
    hk.write(START, END, 4, {1: S1, 2: S2, 3: S3})
