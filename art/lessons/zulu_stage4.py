"""Zulu stage 4, Isitolo sikaBaba Dube (Baba Dube's spaza shop): 3 sections x 7 lessons (12/13, notes/zulu-plan.md).
You mind Baba Dube's spaza (scene 'shop', art/blender/zulu_scene.py shop): customers ask for things, cups by colour,
deliveries paid with R10 notes (amashumi amabili, amathathu ... = two tens, three tens), things put on / in / under.
  1 Buying, colours and prices      2 I want, I have (ngifuna / angifuni, nginemali / anginamali, thenga / thengisa, ikhona / akukho / kuphelile)
  3 Describing things (esikhulu / esincane + entsha / endala at the cloth stall, kuyashisa / kuyabanda, kuyabiza / kushibhile, kuyasinda / kulula)
Run AFTER zulu_stage3.py:  python art/lessons/zulu_stage4.py   (every line needs native review)
Colours agree with the noun: inkomishi ebomvu (red cup), emhlophe (white), emnyama (black), ephuzi (yellow). Adjectives
come AFTER the noun: isigqoko esikhulu (a big hat)."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('zk', HERE / 'zulu_kit.py')
zk = importlib.util.module_from_spec(spec); spec.loader.exec_module(zk)
spec3 = importlib.util.spec_from_file_location('z3', HERE / 'zulu_stage3.py')
z3 = importlib.util.module_from_spec(spec3); spec3.loader.exec_module(z3)
m, ty, talk, act, WHO = zk.m, zk.ty, zk.talk, zk.act, zk.WHO
topic, day, revision, boss = zk.topic, zk.day, zk.revision, zk.boss
cook = z3.cook
START, END = '  // >>> stage-4 (art/lessons/zulu_stage4.py)', '  // <<< stage-4'

# ── scene helpers: labels must match SHOP_ACTIONS / CLOTH_ACTIONS (same as swahili_stage4.py) ───────────────────────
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
    return m(i, f'{WHO[npc]} brought things for the shop and says: "{line}" Pay with R10 notes.',
             f'{WHO[npc]} a livré la boutique et dit : « {line} » Paie avec des billets de 10 rands.',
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
A = 'zu-k4a1-'
A1 = topic(A, [
    ('Isitolo', 'Shop', 'Boutique', '"Isitolo" = a shop; the little home shop in a township is called a spaza.', "« Isitolo » = une boutique ; la petite boutique de quartier s'appelle un spaza."),
    ('Insipho', 'Soap', 'Savon', None, None),
    ('Isinkwa', 'Bread', 'Pain', None, None),
    ('Amaqanda', 'Eggs', 'Œufs', '"Iqanda" = one egg (with the q click), "amaqanda" = eggs.', "« Iqanda » = un œuf (avec le clic q), « amaqanda » = des œufs."),
    ('Amafutha', 'Oil', 'Huile', None, None),
    ('Irayisi', 'Rice', 'Riz', None, None),
    ('Ushukela', 'Sugar', 'Sucre', None, None),
], [
    (1, shop(None, 'Ngicela insipho.', 'soap', 'woman', ['bread', 'eggs', 'oil'], '"Insipho" = soap.', "« Insipho » = savon.")),
    (4, shop(None, 'Ngifuna isinkwa.', 'bread', 'ugo', ['soap', 'rice', 'sugar'], '"Isinkwa" = bread: for tea in the morning.', "« Isinkwa » = pain : pour le thé du matin.")),
    (7, shop(None, 'Nginike amaqanda, mntanami.', 'eggs', 'elder', ['soap', 'oil', 'rice'], '"Amaqanda" = eggs.', "« Amaqanda » = œufs.")),
    (10, shop(None, 'Amafutha, ngicela.', 'oil', 'woman', ['bread', 'eggs', 'sugar'], '"Amafutha" = oil.', "« Amafutha » = huile.")),
    (13, m(None, 'One egg: which word?', 'Un œuf : quel mot ?', 'Iqanda',
           ['Iqanda', 'Amaqanda', 'Isinkwa', 'Ushukela'], ex='i- for one (iqanda), ama- for many (amaqanda): like ipuleti / amapuleti.', exf="i- pour un (iqanda), ama- pour plusieurs (amaqanda).")),
    (16, shop(None, 'Nginike irayisi, ngicela.', 'rice', 'ugo', ['soap', 'eggs', 'sugar'], '"Irayisi" = rice.', "« Irayisi » = riz.")),
    (19, shop(None, 'Noshukela wetiye.', 'sugar', 'elder', ['bread', 'oil', 'rice'], '"Noshukela" = and sugar, "wetiye" = for the tea.', "« Noshukela » = et du sucre, « wetiye » = pour le thé.")),
])

A = 'zu-k4a2-'
A2 = topic(A, [
    ('Umbala', 'Colour', 'Couleur', None, None),
    ('Ebomvu', 'Red (for an in- thing)', 'Rouge (chose en in-)', '"-bomvu" = red; with inkomishi it is ebomvu.', "« -bomvu » = rouge ; avec inkomishi, ça donne ebomvu."),
    ('Emhlophe', 'White (for an in- thing)', 'Blanc (chose en in-)', None, None),
    ('Emnyama', 'Black (for an in- thing)', 'Noir (chose en in-)', None, None),
    ('Ephuzi', 'Yellow (for an in- thing)', 'Jaune (chose en in-)', None, None),
    ('Inkomishi', 'Cup', 'Tasse', None, None),
], [
    (2, shop(None, 'Nginike inkomishi ebomvu.', 'cup_red', 'woman', ['cup_white', 'cup_black', 'cup_yellow'], '"Inkomishi ebomvu" = the red cup: the colour comes AFTER the thing.',
             "« Inkomishi ebomvu » = la tasse rouge : la couleur vient APRÈS la chose.")),
    (6, shop(None, 'Ngifuna inkomishi emhlophe.', 'cup_white', 'ugo', ['cup_red', 'cup_black', 'cup_yellow'], '"Emhlophe" = white.', "« Emhlophe » = blanc.")),
    (10, shop(None, 'Inkomishi emnyama, ngicela.', 'cup_black', 'elder', ['cup_red', 'cup_white', 'cup_yellow'], '"Emnyama" = black.', "« Emnyama » = noir.")),
    (13, m(None, 'Why "inkomishi ebomvu" but "isigqoko esibomvu"?', 'Pourquoi « inkomishi ebomvu » mais « isigqoko esibomvu » ?', 'The colour agrees with the thing',
           ['The colour agrees with the thing', 'One is a mistake', 'They are different colours', 'It depends on the day'],
           ["La couleur s'accorde avec la chose", "L'un est une erreur", 'Ce sont des couleurs différentes', 'Ça dépend du jour'],
           ex='Zulu adjectives take the class of the noun: in- things (inkomishi) -> ebomvu; isi- things (isigqoko, a hat) -> esibomvu.',
           exf="Les adjectifs zoulous prennent la classe du nom : in- (inkomishi) -> ebomvu ; isi- (isigqoko) -> esibomvu.")),
    (16, shop(None, 'Nginike inkomishi ephuzi.', 'cup_yellow', 'woman', ['cup_red', 'cup_white', 'cup_black'], '"Ephuzi" = yellow.', "« Ephuzi » = jaune.")),
])

A = 'zu-k4a3-'
A3 = topic(A, [
    ('Amashumi amathathu', 'Thirty', 'Trente', '"Amashumi amathathu" = three tens: thirty.', "« Amashumi amathathu » = trois dizaines : trente."),
    ('Amashumi amane', 'Forty', 'Quarante', None, None),
    ('Amashumi amahlanu', 'Fifty', 'Cinquante', None, None),
    ('Amashumi ayisithupha', 'Sixty', 'Soixante', None, None),
    ('Amashumi ayisikhombisa', 'Seventy', 'Soixante-dix', None, None),
    ('Amashumi ayisishiyagalombili', 'Eighty', 'Quatre-vingts', None, None),
], [
    (2, pay(None, 'Amarandi angamashumi amabili, ngicela.', 20, 'ugo', '"Amashumi amabili" = twenty: two R10 notes.', "« Amashumi amabili » = vingt : deux billets de 10.")),
    (5, pay(None, 'Ngamarandi angamashumi amathathu.', 30, 'woman', '"Amashumi amathathu" = thirty.', "« Amashumi amathathu » = trente.")),
    (8, pay(None, 'Amarandi angamashumi amane.', 40, 'elder', '"Amashumi amane" = forty.', "« Amashumi amane » = quarante.")),
    (11, m(None, 'How are the Zulu tens built?', 'Comment sont construites les dizaines en zoulou ?', 'Tens + the number: amashumi amane = four tens',
           ['Tens + the number: amashumi amane = four tens', 'Each has its own short word', 'From Arabic words', 'They are not used'],
           ['Dizaines + le nombre : amashumi amane = quatre dizaines', 'Chacune a son petit mot', 'De mots arabes', 'Elles ne sont pas utilisées'],
           ex='"Ishumi" = ten, "amashumi" = tens: amashumi amabili (20), amathathu (30), amane (40), amahlanu (50).',
           exf="« Ishumi » = dix, « amashumi » = des dizaines : amashumi amabili (20), amathathu (30), amane (40), amahlanu (50).")),
    (14, pay(None, 'Amarandi angamashumi amahlanu, ngicela.', 50, 'ugo', '"Amashumi amahlanu" = fifty.', "« Amashumi amahlanu » = cinquante.")),
    (17, pay(None, 'Ngamashumi ayisithupha.', 60, 'woman', '"Amashumi ayisithupha" = sixty.', "« Amashumi ayisithupha » = soixante.")),
    (20, pay(None, 'Amarandi angamashumi ayisishiyagalombili.', 80, 'elder', '"Amashumi ayisishiyagalombili" = eighty. Big delivery!', "« Amashumi ayisishiyagalombili » = quatre-vingts. Grosse livraison !")),
])

A = 'zu-k4a4-'
A4 = topic(A, [
    ('Phezu kwe-', 'On top of', 'Sur', None, None),
    ('Ngaphakathi', 'Inside', 'Dedans', None, None),
    ('Ngaphansi kwe-', 'Under', 'Sous', None, None),
    ('Ubhasikidi', 'Basket', 'Panier', None, None),
    ('Ibhentshi', 'Bench', 'Banc', None, None),
    ('Beka', 'Put', 'Mets', None, None),
], [
    (2, put(None, 'Beka insipho phezu kwetafula.', 'soap', 'shelf', 'woman', [('soap', 'basket'), ('bread', 'shelf'), ('eggs', 'bench')],
            '"Phezu kwetafula" = on (top of) the table.', "« Phezu kwetafula » = sur la table.")),
    (6, put(None, 'Beka amaqanda ebhasikidini.', 'eggs', 'basket', 'ugo', [('eggs', 'shelf'), ('oil', 'basket'), ('soap', 'bench')],
            '"Ebhasikidini" = in the basket (e- ... -ini = in).', "« Ebhasikidini » = dans le panier.")),
    (10, put(None, 'Beka irayisi ngaphansi kwebhentshi.', 'rice', 'bench', 'elder', [('rice', 'basket'), ('sugar', 'bench'), ('bread', 'shelf')],
             '"Ngaphansi kwebhentshi" = under the bench.', "« Ngaphansi kwebhentshi » = sous le banc.")),
    (14, put(None, 'Beka isinkwa phezu kwetafula.', 'bread', 'shelf', 'woman', [('bread', 'bench'), ('eggs', 'shelf'), ('oil', 'basket')],
             'Bread on the table.', "Le pain sur la table.")),
    (18, put(None, 'Beka amafutha ngaphansi kwebhentshi.', 'oil', 'bench', 'ugo', [('oil', 'shelf'), ('soap', 'bench'), ('sugar', 'basket')],
             'Oil under the bench.', "L'huile sous le banc.")),
])

A5 = revision('zu-k4a5-', [A1, A2, A3, A4])

A6 = day('zu-k4a6-', [
    (1, m(None, 'Morning: Baba Dube leaves you his spaza. He says "Siyakwamukela esitolo!" Where are you?', 'Le matin : Baba Dube te confie son spaza. Il dit « Siyakwamukela esitolo ! » Où es-tu ?', 'At the shop',
          ['At the shop', 'At school', 'At the market', 'At home'], ['À la boutique', "À l'école", 'Au marché', 'À la maison'])),
    (3, shop(None, 'Ngicela isinkwa.', 'bread', 'ugo', ['soap', 'eggs', 'oil'], 'First customer: bread.', "Premier client : du pain.")),
    (6, shop(None, 'Inkomishi ebomvu.', 'cup_red', 'woman', ['cup_white', 'cup_black', 'cup_yellow'], 'The red cup.', "La tasse rouge.")),
    (9, pay(None, 'Amarandi angamashumi amane.', 40, 'elder', 'Pay the delivery.', "Paie la livraison.")),
    (12, put(None, 'Beka amaqanda ebhasikidini.', 'eggs', 'basket', 'woman', [('eggs', 'shelf'), ('oil', 'basket'), ('soap', 'bench')], 'Eggs in the basket.', "Les œufs dans le panier.")),
    (15, shop(None, 'Noshukela wetiye.', 'sugar', 'elder', ['bread', 'oil', 'rice'], 'Sugar for the elder.', "Du sucre pour l'ancien.")),
    (18, pay(None, 'Ngamashumi ayisikhombisa.', 70, 'ugo', 'Seventy rand.', "Soixante-dix rands.")),
], [A1, A2, A3, A4])

A7 = boss('zu-k4a7-',
          shop(None, 'Isivivinyo sesitolo! Nginike inkomishi emnyama.', 'cup_black', 'elder', ['cup_red', 'cup_white', 'cup_yellow'], 'The shop test: the black cup.', "L'épreuve de la boutique : la tasse noire."),
          m(None, 'Baba Dube: "Ungumthengisi!" What are you?', 'Baba Dube : « Ungumthengisi ! » Que es-tu ?', 'A trader',
            ['A trader', 'A teacher', 'A farmer', 'A guest'], ['Un commerçant', 'Un enseignant', 'Un fermier', 'Un invité'],
            ex='"Umthengisi" = one who sells: a trader. Your new title!', exf="« Umthengisi » = celui qui vend : un commerçant. Ton nouveau titre !"),
          [A1, A2, A3, A4], A6)

S1 = [('zu-k4a-1', 'Esitolo: at the spaza shop', 'Esitolo : au spaza', A1),
      ('zu-k4a-2', 'Imibala: colours', 'Imibala : les couleurs', A2),
      ('zu-k4a-3', 'Intengo: prices in tens', 'Intengo : les prix par dizaines', A3),
      ('zu-k4a-4', 'Phezu, phakathi, phansi: on, in, under', 'Phezu, phakathi, phansi : sur, dans, sous', A4),
      ('zu-k4a-5', 'Revision: the shop chest', 'Révision : le coffre de la boutique', A5),
      ('zu-k4a-6', 'Usuku esitolo: a day in the shop', 'Usuku esitolo : une journée à la boutique', A6),
      ('zu-k4a-7', 'Isivivinyo sesitolo: the shop test', "Isivivinyo sesitolo : l'épreuve de la boutique", A7)]

# ══ Section 2: I want, I have ═════════════════════════════════════════════════════════════════════════════════
A = 'zu-k4b1-'
B1 = topic(A, [
    ('Ngifuna', 'I want', 'Je veux', None, None),
    ('Angifuni', "I don't want", 'Je ne veux pas', '"A-ngi-fun-i" = I do not want: a- in front, and -a becomes -i.', "« A-ngi-fun-i » = je ne veux pas : a- devant, et -a devient -i."),
    ('Ufunani?', 'What do you want?', 'Que veux-tu ?', None, None),
    ('Into', 'Thing', 'Chose', None, None),
    ('Le', 'This one', 'Celle-ci', None, None),
    ('Leya', 'That one', 'Celle-là', None, None),
], [
    (1, m(None, 'Baba Dube asks you something. What?', 'Baba Dube te demande quelque chose. Quoi ?', 'What do you want?',
          ['What do you want?', 'Where do you live?', 'Who are you?', 'How old are you?'], ['Que veux-tu ?', 'Où habites-tu ?', 'Qui es-tu ?', 'Quel âge as-tu ?'],
          talk=talk('elder', 'Siyakwamukela! Ufunani?', True, 'Ngifuna isinkwa!'))),
    (5, shop(None, 'Ngifuna le, inkomishi emhlophe.', 'cup_white', 'ugo', ['cup_red', 'cup_black', 'cup_yellow'], '"Le" = this one.', "« Le » = celle-ci.")),
    (9, m(None, 'Sipho: "Angifuni itiye, ngifuna amanzi." What does he want?', 'Sipho : « Angifuni itiye, ngifuna amanzi. » Que veut-il ?', 'Water, not tea',
          ['Water, not tea', 'Tea, not water', 'Both', 'Nothing'], ["De l'eau, pas de thé", "Du thé, pas d'eau", 'Les deux', 'Rien'], talk=talk('ugo', 'Angifuni itiye, ngifuna amanzi.', False))),
    (13, ty(None, 'Tell Baba Dube: I want bread.', 'Dis à Baba Dube : je veux du pain.', 'Ngifuna isinkwa')),
    (17, shop(None, 'Angifuni isinkwa. Ngifuna amaqanda.', 'eggs', 'elder', ['bread', 'soap', 'oil'], 'Not bread: eggs!', "Pas de pain : des œufs !")),
])

A = 'zu-k4b2-'
B2 = topic(A, [
    ('Nginemali', 'I have money', "J'ai de l'argent", '"Ngi-na-imali" = I have money: na = with, have.', "« Ngi-na-imali » = j'ai de l'argent : na = avec, avoir."),
    ('Anginamali', "I don't have money", "Je n'ai pas d'argent", None, None),
    ('Unepeni?', 'Do you have a pen?', 'As-tu un stylo ?', None, None),
    ('Anginalo', "I don't have it", "Je ne l'ai pas", '"Anginalo" = I do not have it (for an i- thing like ipeni).', "« Anginalo » = je ne l'ai pas."),
    ('Yami', 'My, mine (in- thing)', 'Mon, le mien (chose en in-)', '"Inkomishi yami" = my cup; "yakho" = your.', "« Inkomishi yami » = ma tasse ; « yakho » = ta."),
    ('Yakho', 'Your, yours (in- thing)', 'Ton, le tien (chose en in-)', None, None),
], [
    (1, m(None, 'Sipho: "Nginamarandi ayishumi kuphela." How much does he have?', 'Sipho : « Nginamarandi ayishumi kuphela. » Combien a-t-il ?', 'Only R10',
          ['Only R10', 'R100', 'Nothing', 'R20'], ['Seulement 10 rands', '100 rands', 'Rien', '20 rands'],
          ex='"Ngina-" = I have, "kuphela" = only.', exf="« Ngina- » = j'ai, « kuphela » = seulement.", talk=talk('ugo', 'Nginamarandi ayishumi kuphela.', False))),
    (5, m(None, 'Nomsa asks "Unepeni?" You have none. What do you answer?', "Nomsa demande « Unepeni ? » Tu n'en as pas. Que réponds-tu ?", 'Cha, anginalo',
          ['Cha, anginalo', 'Yebo, nginalo', 'Ngiyabonga', 'Siyakwamukela'], talk=talk('woman', 'Unepeni?', False))),
    (9, shop(None, 'Inkomishi yami iphuzi.', 'cup_yellow', 'woman', ['cup_red', 'cup_white', 'cup_black'], '"Inkomishi yami" = my cup: give her the yellow one.', "« Inkomishi yami » = ma tasse : donne-lui la jaune.")),
    (13, m(None, 'Is this cup mine or yours? Sipho says "Le yeyakho." Whose is it?', 'Cette tasse est à qui ? Sipho dit « Le yeyakho. » À qui est-elle ?', 'Yours',
           ['Yours', 'His', "Baba Dube's", "Nobody's"], ['À toi', 'À lui', 'À Baba Dube', 'À personne'])),
    (17, ty(None, 'Say: I have money.', "Dis : j'ai de l'argent.", 'Nginemali')),
])

A = 'zu-k4b3-'
B3 = topic(A, [
    ('Thenga', 'Buy', 'Acheter', None, None),
    ('Thengisa', 'Sell', 'Vendre', '"Thengisa" = make buy: sell. Umthengisi = seller.', "« Thengisa » = faire acheter : vendre. Umthengisi = vendeur."),
    ('Ngithengisa', 'I sell', 'Je vends', None, None),
    ('Ngiyathenga', 'I am buying', "J'achète", None, None),
    ('Ikhasimende', 'Customer', 'Client', None, None),
    ('Ushintshi', 'Change (money)', 'Monnaie', '"Ushintshi" from English "change".', "« Ushintshi » vient de l'anglais « change »."),
], [
    (1, m(None, 'Baba Dube: "Ngithengisa isinkwa namaqanda." What does he do?', 'Baba Dube : « Ngithengisa isinkwa namaqanda. » Que fait-il ?', 'He sells bread and eggs',
          ['He sells bread and eggs', 'He buys bread and eggs', 'He eats bread and eggs', 'He cooks bread'], ['Il vend du pain et des œufs', 'Il achète du pain et des œufs', 'Il mange du pain et des œufs', 'Il cuit du pain'])),
    (5, shop(None, 'Ngiyathenga insipho.', 'soap', 'woman', ['bread', 'oil', 'rice'], 'She is buying soap.', "Elle achète du savon.")),
    (9, m(None, 'A ikhasimende comes in. Who is it?', 'Un ikhasimende entre. Qui est-ce ?', 'A customer', ['A customer', 'A teacher', 'A thief', 'A drummer'], ['Un client', 'Un enseignant', 'Un voleur', 'Un tambourineur'])),
    (13, m(None, 'Sipho pays R50 for R40 of bread. What does he ask?', 'Sipho paie 50 rands pour 40 rands de pain. Que demande-t-il ?', 'Ushintshi wami?',
           ['Ushintshi wami?', 'Ekhaya?', 'Unjani?', 'Sala kahle?'], ex='"Ushintshi wami?" = my change? He should get R10 back.', exf="« Ushintshi wami ? » = ma monnaie ? Il doit recevoir 10 rands.")),
    (17, pay(None, 'Ngamarandi angamashumi amathathu.', 30, 'elder', 'Pay for what you bought.', "Paie ce que tu as acheté.")),
])

A = 'zu-k4b4-'
B4 = topic(A, [
    ('Ikhona', 'It is there, there is', 'Il y en a', None, None),
    ('Akukho', 'There is none', "Il n'y en a pas", None, None),
    ('Kuphelile', "It's finished", "C'est fini", '"Kuphelile" = it is finished, sold out.', "« Kuphelile » = c'est fini, épuisé."),
    ('Okwamanje', 'For now', 'Pour le moment', None, None),
    ('Kusasa', 'Tomorrow', 'Demain', None, None),
    ('Inkinga', 'Problem', 'Problème', '"Akukho nkinga" = no problem.', "« Akukho nkinga » = pas de problème."),
], [
    (1, m(None, '"Isinkwa sikhona?" "Yebo, sikhona." Is there bread?', '« Isinkwa sikhona ? » « Yebo, sikhona. » Y a-t-il du pain ?', 'Yes, there is',
          ['Yes, there is', 'No, there is not', 'It is finished', 'Tomorrow'], ['Oui, il y en a', "Non, il n'y en a pas", "C'est fini", 'Demain'],
          ex='"-khona" = it is there; it takes the thing\'s class: isinkwa sikhona, inkomishi ikhona.', exf="« -khona » = il y en a ; il prend la classe : isinkwa sikhona, inkomishi ikhona.")),
    (5, m(None, 'Baba Dube: "Ushukela uphelile." What happened to the sugar?', 'Baba Dube : « Ushukela uphelile. » Qu\'est-il arrivé au sucre ?', "It's sold out",
          ["It's sold out", "It's new", "It's cheap", "It's in the basket"], ['Il est épuisé', 'Il est neuf', 'Il est bon marché', 'Il est dans le panier'],
          talk=talk('elder', 'Uxolo, ushukela uphelile. Uzofika kusasa.', False))),
    (9, shop(None, 'Amafutha akhona? Ngiwanike.', 'oil', 'ugo', ['bread', 'eggs', 'sugar'], 'Is there oil? Give it.', "Il y a de l'huile ? Donne-la.")),
    (13, m(None, 'What does "Akukho nkinga" mean?', 'Que veut dire « Akukho nkinga » ?', 'No problem', ['No problem', 'Good morning', 'Very expensive', 'Come back'],
           ['Pas de problème', 'Bonjour', 'Très cher', 'Reviens'])),
    (17, m(None, '"Amaqanda awakafiki." Are the eggs here?', '« Amaqanda awakafiki. » Les œufs sont-ils là ?', 'Not yet', ['Not yet', 'Yes, all of them', 'They broke', 'They are sold'],
           ['Pas encore', 'Oui, tous', 'Ils sont cassés', 'Ils sont vendus'], ex='"Awakafiki" = they have not arrived yet.', exf="« Awakafiki » = ils ne sont pas encore arrivés.")),
])

B5 = revision('zu-k4b5-', [B1, B2, B3, B4])

B6 = day('zu-k4b6-', [
    (1, m(None, 'A busy shop day. A customer asks "Isinkwa sikhona?" Yes, there is:', 'Une journée chargée. Un client demande « Isinkwa sikhona ? » Oui, il y en a :', 'Yebo, sikhona',
          ['Yebo, sikhona', 'Akukho', 'Anginamali', 'Angifuni'], talk=talk('ugo', 'Isinkwa sikhona?', False))),
    (4, shop(None, 'Ngifuna isinkwa.', 'bread', 'ugo', ['soap', 'rice', 'sugar'], 'Give the bread.', "Donne le pain.")),
    (7, m(None, 'Nomsa wants sugar, but it is sold out. You say:', 'Nomsa veut du sucre, mais il est épuisé. Tu dis :', 'Uxolo, ushukela uphelile',
          ['Uxolo, ushukela uphelile', 'Nginoshukela omningi', 'Siyakwamukela', 'Ekhaya'])),
    (10, shop(None, 'Kulungile, nginike amafutha.', 'oil', 'woman', ['bread', 'eggs', 'sugar'], 'OK then: she takes oil.', "D'accord : elle prend de l'huile.")),
    (13, pay(None, 'Amarandi angamashumi amahlanu.', 50, 'elder', 'Pay the delivery.', "Paie la livraison.")),
    (16, shop(None, 'Inkomishi yami ibomvu.', 'cup_red', 'elder', ['cup_white', 'cup_black', 'cup_yellow'], 'His cup is the red one.', "Sa tasse est la rouge.")),
    (19, m(None, 'Closing time. Baba Dube: "Ngiyabonga! Akukho nkinga namhlanje." How was the day?', "L'heure de fermer. Baba Dube : « Ngiyabonga ! Akukho nkinga namhlanje. » Comment était la journée ?", 'No problems',
           ['No problems', 'Very bad', 'Too short', 'Rainy'], ['Sans problème', 'Très mauvaise', 'Trop courte', 'Pluvieuse'])),
], [B1, B2, B3, B4])

B7 = boss('zu-k4b7-',
          m(None, 'The buying test. You want rice but have no money. What do you say?', "L'épreuve des achats. Tu veux du riz mais tu n'as pas d'argent. Que dis-tu ?", 'Ngifuna irayisi, kodwa anginamali',
            ['Ngifuna irayisi, kodwa anginamali', 'Nginerayisi eningi', 'Angifuni imali', 'Akukho nkinga'], ex='"Kodwa" = but.', exf="« Kodwa » = mais."),
          m(None, 'Baba Dube laughs: "Uyakwazi ukuthenga!" What can you do?', 'Baba Dube rit : « Uyakwazi ukuthenga ! » Que sais-tu faire ?', 'Buy things', ['Buy things', 'Cook', 'Sing', 'Swim'],
            ['Acheter', 'Cuisiner', 'Chanter', 'Nager']),
          [B1, B2, B3, B4], B6)

S2 = [('zu-k4b-1', "Ngifuna, angifuni: I want, I don't want", 'Ngifuna, angifuni : je veux, je ne veux pas', B1),
      ('zu-k4b-2', "Nginemali, anginamali: I have, I don't have", "Nginemali, anginamali : j'ai, je n'ai pas", B2),
      ('zu-k4b-3', 'Thenga, thengisa: buying and selling', 'Thenga, thengisa : acheter et vendre', B3),
      ('zu-k4b-4', 'Ikhona? Akukho! Is there any?', 'Ikhona ? Akukho ! Il y en a ?', B4),
      ('zu-k4b-5', 'Revision: the buying chest', 'Révision : le coffre des achats', B5),
      ('zu-k4b-6', 'Usuku lwamakhasimende: a busy shop day', 'Usuku lwamakhasimende : une journée chargée', B6),
      ('zu-k4b-7', 'Isivivinyo sokuthenga: the buying test', "Isivivinyo sokuthenga : l'épreuve des achats", B7)]

# ══ Section 3: describing things ═════════════════════════════════════════════════════════════════════════════
A = 'zu-k4c1-'
C1 = topic(A, [
    ('Indwangu', 'Cloth', 'Tissu', '"Indwangu" = cloth; isishweshwe is the famous printed cotton (blue, brown, red) of South Africa.',
     "« Indwangu » = tissu ; l'isishweshwe est le célèbre coton imprimé (bleu, marron, rouge) d'Afrique du Sud."),
    ('Esikhulu', 'Big (isi- thing)', 'Grand (chose en isi-)', None, None),
    ('Esincane', 'Small (isi- thing)', 'Petit (chose en isi-)', None, None),
    ('Isigqoko', 'Hat, cap', 'Chapeau, bonnet', None, None),
    ('Iduku', 'Head-scarf', 'Foulard', None, None),
    ('Izicathulo', 'Shoes', 'Chaussures', None, None),
], [
    (1, cloth(None, 'Nginike indwangu, ngicela.', 'akwa', 'woman', ['okpu', 'shoes', 'ichafu'], '"Indwangu" = cloth.', "« Indwangu » = tissu.")),
    (4, cloth(None, 'Ngifuna isigqoko esincane.', 'okpu', 'ugo', ['akwa', 'shoes', 'bag'], '"Isigqoko esincane" = a small cap.', "« Isigqoko esincane » = un petit bonnet.")),
    (7, m(None, 'Nomsa holds up blue cloth with tiny white patterns. What is it called?', 'Nomsa montre un tissu bleu à petits motifs blancs. Comment s\'appelle-t-il ?', 'Isishweshwe',
          ['Isishweshwe', 'Isinkwa', 'Insipho', 'Irayisi'], ex='Isishweshwe: printed cotton worn for weddings and special days, in indigo blue, brown and red.',
          exf="Isishweshwe : coton imprimé porté aux mariages et jours de fête, en bleu indigo, marron et rouge.")),
    (10, cloth(None, 'Nginike izicathulo.', 'shoes', 'elder', ['akwa', 'okpu', 'ichafu'], '"Izicathulo" = shoes.', "« Izicathulo » = chaussures.")),
    (13, cloth(None, 'Iduku, ngicela.', 'ichafu', 'woman', ['akwa', 'shoes', 'bag'], '"Iduku" = head-scarf.', "« Iduku » = foulard.")),
    (16, m(None, 'Nomsa: "Isigqoko lesi sikhulu kakhulu!" What is wrong?', 'Nomsa : « Isigqoko lesi sikhulu kakhulu ! » Quel est le problème ?', 'It is too big',
           ['It is too big', 'It is too small', 'It is too old', 'It is too dear'], ['Il est trop grand', 'Il est trop petit', 'Il est trop vieux', 'Il est trop cher'])),
    (19, cloth(None, 'Thatha imali.', 'money', 'ugo', ['akwa', 'okpu', 'shoes'], 'Take the money.', "Prends l'argent.")),
])

A = 'zu-k4c2-'
C2 = topic(A, [
    ('Entsha', 'New (in- thing)', 'Neuf (chose en in-)', None, None),
    ('Endala', 'Old (in- thing)', 'Vieux (chose en in-)', '"-dala" = old: indwangu endala; for people too, umuntu omdala.', "« -dala » = vieux : indwangu endala ; pour les gens aussi, umuntu omdala."),
    ('Enhle', 'Nice, beautiful (in- thing)', 'Beau (chose en in-)', None, None),
    ('Imbi', 'Bad, ugly (in- thing)', 'Mauvais, laid', None, None),
    ('Ihembe', 'Shirt', 'Chemise', None, None),
    ('Ubukeka kahle', 'You look nice', 'Tu es beau / belle', None, None),
], [
    (1, m(None, 'Nomsa has indwangu entsha. What kind of cloth?', 'Nomsa a une indwangu entsha. Quelle sorte de tissu ?', 'A new one', ['A new one', 'An old one', 'A small one', 'A red one'],
          ['Un neuf', 'Un vieux', 'Un petit', 'Un rouge'])),
    (5, cloth(None, 'Ngifuna ihembe elisha.', 'uwe', 'ugo', ['akwa', 'okpu', 'bag'], '"Ihembe elisha" = a new shirt (-sha takes eli- with ihembe).', "« Ihembe elisha » = une chemise neuve.")),
    (9, m(None, 'You see your friend in a new dress. What do you say?', 'Tu vois ton amie dans une nouvelle robe. Que dis-tu ?', 'Ubukeka kahle!',
          ['Ubukeka kahle!', 'Uxolo!', 'Ekhaya!', 'Kuphelile!'], talk=talk('woman', 'Ingubo yami entsha!', True, 'Ngiyabonga!'))),
    (13, m(None, 'Old shoes, worn out: izicathulo ...', 'De vieilles chaussures usées : izicathulo ...', 'ezindala', ['ezindala', 'ezintsha', 'ezinhle', 'ezincane'],
           ex='With izi- things (izicathulo) the adjective takes ezi-: ezindala = old, ezintsha = new.', exf="Avec les choses en izi-, l'adjectif prend ezi- : ezindala, ezintsha.")),
    (17, cloth(None, 'Lesi sikhwama sihle. Nginike sona.', 'bag', 'elder', ['akwa', 'uwe', 'shoes'], '"Lesi sikhwama sihle" = this bag is nice.', "« Lesi sikhwama sihle » = ce sac est beau.")),
])

A = 'zu-k4c3-'
C3 = topic(A, [
    ('Kuyabanda', 'It is cold', 'Il fait froid', None, None),
    ('Kuyashisa', 'It is hot', 'Il fait chaud', None, None),
    ('Uphuthu', 'Crumbly maize porridge', 'Bouillie de maïs émiettée', '"Uphuthu" = dry, crumbly maize porridge, eaten with amasi (sour milk) or stew.', "« Uphuthu » = bouillie de maïs sèche et émiettée, avec de l'amasi ou du ragoût."),
    ('Iphalishi', 'Porridge', 'Bouillie', None, None),
    ('Amasi', 'Sour milk', 'Lait caillé', None, None),
    ('Iqhwa', 'Ice, frost', 'Glace, gel', None, None),
], [
    (1, m(None, 'Mama: "Itiye liyashisa kakhulu!" How is the tea?', 'Maman : « Itiye liyashisa kakhulu ! » Comment est le thé ?', 'Very hot', ['Very hot', 'Very cold', 'Very sweet', 'Very old'],
          ['Très chaud', 'Très froid', 'Très sucré', 'Très vieux'])),
    (4, cook(None, 'Uphuthu luvuthiwe. Lulethe.', 'food', 'woman', ['plate', 'wood', 'pepper'], '"Uphuthu luvuthiwe" = the porridge is cooked; "lulethe" = bring it.', "« Uphuthu luvuthiwe » = la bouillie est cuite ; « lulethe » = apporte-la.")),
    (8, m(None, 'Sipho drinks amanzi abandayo. What does he drink?', 'Sipho boit des amanzi abandayo. Que boit-il ?', 'Cold water', ['Cold water', 'Hot tea', 'Sour milk', 'Coffee'],
          ["De l'eau froide", 'Du thé chaud', 'Du lait caillé', 'Du café'])),
    (12, cook(None, 'Kuyabanda. Letha izinkuni zomlilo.', 'wood', 'woman', ['salt', 'water', 'plate'], 'It is cold: bring firewood for the fire.', "Il fait froid : apporte du bois pour le feu.")),
    (16, cook(None, 'Uphuthu luyashisa! Letha amanzi.', 'water', 'ugo', ['wood', 'plate', 'sit'], 'The porridge is hot: bring water.', "La bouillie est chaude : apporte de l'eau.")),
])

A = 'zu-k4c4-'
C4 = topic(A, [
    ('Kuyabiza', 'It is expensive', "C'est cher", None, None),
    ('Kushibhile', 'It is cheap', "C'est bon marché", None, None),
    ('Kuyasinda', 'It is heavy', "C'est lourd", None, None),
    ('Kulula', 'It is light, easy', "C'est léger, facile", '"Kulula" = it is light AND it is easy.', "« Kulula » = c'est léger ET c'est facile."),
    ('Yehlisa', 'Lower, bring down', 'Baisse', '"Yehlisa intengo" = lower the price.', "« Yehlisa intengo » = baisse le prix."),
    ('Intengo', 'Price', 'Prix', None, None),
], [
    (1, m(None, 'The cloth is R200. Nomsa says "Kuyabiza kakhulu!" What does she think?', "Le tissu coûte 200 rands. Nomsa dit « Kuyabiza kakhulu ! » Qu'en pense-t-elle ?", 'Too expensive',
          ['Too expensive', 'Very cheap', 'Very nice', 'Too small'], ['Trop cher', 'Très bon marché', 'Très beau', 'Trop petit'], talk=talk('woman', 'Kuyabiza kakhulu! Yehlisa intengo.', False))),
    (5, m(None, 'Nomsa says "Yehlisa intengo!" What does she want?', 'Nomsa dit « Yehlisa intengo ! » Que veut-elle ?', 'A lower price', ['A lower price', 'A bigger cloth', 'Her change', 'A bag'],
          ['Un prix plus bas', 'Un plus grand tissu', 'Sa monnaie', 'Un sac'])),
    (9, act(None, 'Ubhasikidi uyasinda! Wuthwale.', 'basket', 'woman', ['sit', 'water', 'kola'], '"Uyasinda" = it is heavy; "wuthwale" = carry it.', "« Uyasinda » = il est lourd ; « wuthwale » = porte-le.")),
    (13, m(None, 'Isinkwa yi-R10 kuphela. Is it cheap?', 'Isinkwa yi-R10 kuphela. Est-ce bon marché ?', 'Yes, kushibhile', ['Yes, kushibhile', 'No, kuyabiza', 'No, kuyasinda', 'Yes, kuyabanda'],
           ['Oui, kushibhile', 'Non, kuyabiza', 'Non, kuyasinda', 'Oui, kuyabanda'])),
    (17, cloth(None, 'Kulungile, ngizothenga. Thatha imali.', 'money', 'woman', ['akwa', 'okpu', 'shoes'], '"Ngizothenga" = I will buy: take the money.', "« Ngizothenga » = je vais acheter : prends l'argent.")),
])

C5 = revision('zu-k4c5-', [C1, C2, C3, C4])

C6 = day('zu-k4c6-', [
    (1, cloth(None, 'Nginike indwangu entsha.', 'akwa', 'woman', ['okpu', 'shoes', 'ichafu'], 'New cloth.', "Un tissu neuf.")),
    (4, m(None, 'The cloth is R200. Nomsa:', 'Le tissu coûte 200 rands. Nomsa :', 'Kuyabiza kakhulu! Yehlisa intengo.', ['Kuyabiza kakhulu! Yehlisa intengo.', 'Kushibhile kakhulu!', 'Ekhaya!', 'Lala kahle!'])),
    (7, cloth(None, 'Kulungile. Thatha imali.', 'money', 'woman', ['akwa', 'okpu', 'shoes'], 'Deal: take the money.', "Marché conclu : prends l'argent.")),
    (10, cloth(None, 'Ngifuna isigqoko esikhulu.', 'okpu', 'elder', ['akwa', 'shoes', 'bag'], 'A big cap for the elder.', "Un grand bonnet pour l'ancien.")),
    (13, cook(None, 'Kuyabanda. Letha izinkuni zomlilo.', 'wood', 'woman', ['salt', 'water', 'plate'], 'Evening is cold: firewood.', "Le soir est frais : du bois.")),
    (16, cook(None, 'Uphuthu luvuthiwe. Lulethe.', 'food', 'woman', ['plate', 'wood', 'pepper'], 'Bring the porridge.', "Apporte la bouillie.")),
    (19, m(None, 'Nomsa wears her new dress to dinner. You say:', 'Nomsa porte sa nouvelle robe au dîner. Tu dis :', 'Ubukeka kahle!', ['Ubukeka kahle!', 'Kuyabiza!', 'Kuphelile!', 'Anginamali!'])),
], [C1, C2, C3, C4])

C7 = boss('zu-k4c7-',
          m(None, 'The describing test. The basket is light, not heavy:', "L'épreuve des descriptions. Le panier est léger, pas lourd :", 'Ubhasikidi ulula',
            ['Ubhasikidi ulula', 'Ubhasikidi uyasinda', 'Ubhasikidi uyabiza', 'Ubhasikidi umdala'], ex='"Ulula" = it is light (u- for ubhasikidi).', exf="« Ulula » = il est léger."),
          m(None, 'Baba Dube: "Uyachaza kahle!" What do you do well?', 'Baba Dube : « Uyachaza kahle ! » Que fais-tu bien ?', 'Describe things', ['Describe things', 'Run', 'Sleep', 'Fish'],
            ['Décrire les choses', 'Courir', 'Dormir', 'Pêcher']),
          [C1, C2, C3, C4], C6)

S3 = [('zu-k4c-1', 'Esikhulu, esincane: at the cloth stall', 'Esikhulu, esincane : au stand de tissus', C1),
      ('zu-k4c-2', 'Entsha, endala: new and old', 'Entsha, endala : neuf et vieux', C2),
      ('zu-k4c-3', 'Kuyashisa, kuyabanda: hot and cold', 'Kuyashisa, kuyabanda : chaud et froid', C3),
      ('zu-k4c-4', 'Kuyabiza, kushibhile: dear and cheap', 'Kuyabiza, kushibhile : cher et bon marché', C4),
      ('zu-k4c-5', 'Revision: the describing chest', 'Révision : le coffre des descriptions', C5),
      ('zu-k4c-6', 'Usuku lokuthenga: a day of shopping', 'Usuku lokuthenga : une journée de courses', C6),
      ('zu-k4c-7', 'Isivivinyo sokuchaza: the describing test', "Isivivinyo sokuchaza : l'épreuve des descriptions", C7)]

if __name__ == '__main__':
    zk.write(START, END, 4, {1: S1, 2: S2, 3: S3})
