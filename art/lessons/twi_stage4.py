"""Twi stage 4, Maame Esi's kiosk: 3 sections x 7 lessons (12/14, notes/twi-plan.md).
You mind Maame Esi's kiosk (scene 'shop', art/blender/twi_scene.py shop): customers ask for things, cups by colour,
deliveries paid with GH₵10 notes (sidi aduonu, aduasa ... = twenty, thirty cedis), things put on / in / under.
  1 Buying, colours and prices      2 I want, I have (mepɛ / mempɛ, mewɔ sika / menni sika, tɔ / tɔn, ɛwɔ hɔ / enni hɔ / asa)
  3 Describing things (kɛseɛ / ketewa + foforɔ / dada at the kente stall, hyew / nwini, ne bo yɛ den / ne bo yɛ mmerɛ, duru / hare)
Run AFTER twi_stage3.py:  python art/lessons/twi_stage4.py   (every line needs native review)
Colours and other describing words come AFTER the noun and do not change: kuruwa kɔkɔɔ (a red cup), kyɛ kɛseɛ (a big hat)."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('tk', HERE / 'twi_kit.py')
tk = importlib.util.module_from_spec(spec); spec.loader.exec_module(tk)
spec3 = importlib.util.spec_from_file_location('t3', HERE / 'twi_stage3.py')
t3 = importlib.util.module_from_spec(spec3); spec3.loader.exec_module(t3)
m, ty, talk, act, WHO = tk.m, tk.ty, tk.talk, tk.act, tk.WHO
topic, day, revision, boss = tk.topic, tk.day, tk.revision, tk.boss
cook = t3.cook
START, END = '  // >>> stage-4 (art/lessons/twi_stage4.py)', '  // <<< stage-4'

# ── scene helpers: labels must match SHOP_ACTIONS / CLOTH_ACTIONS (same as zulu_stage4.py) ───────────────────────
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
    return m(i, f'{WHO[npc]} brought things for the shop and says: "{line}" Pay with GH₵10 notes.',
             f'{WHO[npc]} a livré la boutique et dit : « {line} » Paie avec des billets de 10 cédis.',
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
A = 'tw-k4a1-'
A1 = topic(A, [
    ('Samina', 'Soap', 'Savon', None, None),
    ('Paanoo', 'Bread', 'Pain', None, None),
    ('Nkesua', 'Eggs', 'Œufs', None, None),
    ('Ngo', 'Oil', 'Huile', '"Ngo" = oil; "ngo kɔkɔɔ" = red palm oil.', "« Ngo » = huile ; « ngo kɔkɔɔ » = huile de palme rouge."),
    ('Ɛmo', 'Rice', 'Riz', None, None),
    ('Asikyire', 'Sugar', 'Sucre', None, None),
    ('Ɔdwadini', 'Trader, seller', 'Commerçant', None, None),
], [
    (1, shop(None, 'Mepa wo kyɛw, ma me samina.', 'soap', 'woman', ['bread', 'eggs', 'oil'], '"Samina" = soap.', "« Samina » = savon.")),
    (4, shop(None, 'Ma me paanoo.', 'bread', 'ugo', ['soap', 'rice', 'sugar'], '"Paanoo" = bread.', "« Paanoo » = pain.")),
    (7, shop(None, 'Mepɛ nkesua.', 'eggs', 'elder', ['bread', 'oil', 'rice'], '"Nkesua" = eggs.', "« Nkesua » = œufs.")),
    (10, shop(None, 'Ma me ngo, me ba.', 'oil', 'elder', ['soap', 'eggs', 'sugar'], '"Ngo" = oil.', "« Ngo » = huile.")),
    (13, shop(None, 'Ɛmo wɔ hɔ? Ma me bi.', 'rice', 'woman', ['bread', 'oil', 'sugar'], '"Ɛmo wɔ hɔ?" = is there rice? "Ma me bi" = give me some.',
              "« Ɛmo wɔ hɔ ? » = il y a du riz ? « Ma me bi » = donne-m'en.")),
    (16, shop(None, 'Ma me asikyire kakra.', 'sugar', 'ugo', ['soap', 'eggs', 'rice'], '"Asikyire" = sugar, "kakra" = a little.', "« Asikyire » = sucre, « kakra » = un peu.")),
    (19, m(None, 'Maame Esi says "Woyɛ ɔdwadini pa!" What are you?', 'Maame Esi dit « Woyɛ ɔdwadini pa ! » Que es-tu ?', 'A good seller',
           ['A good seller', 'A good cook', 'A teacher', 'A drummer'], ['Un bon vendeur', 'Un bon cuisinier', 'Un enseignant', 'Un tambourineur'])),
])

A = 'tw-k4a2-'
A2 = topic(A, [
    ('Kɔkɔɔ', 'Red', 'Rouge', None, None),
    ('Fitaa', 'White', 'Blanc', None, None),
    ('Tuntum', 'Black', 'Noir', None, None),
    ('Akokɔsrade', 'Yellow', 'Jaune', '"Akokɔ srade" = chicken fat: the yellow colour.', "« Akokɔ srade » = graisse de poulet : le jaune."),
    ('Ahabammono', 'Green', 'Vert', '"Ahabammono" = fresh leaf: green.', "« Ahabammono » = feuille fraîche : vert."),
    ('Kuruwa', 'Cup', 'Tasse', None, None),
], [
    (1, shop(None, 'Ma me kuruwa kɔkɔɔ no.', 'cup_red', 'woman', ['cup_white', 'cup_black', 'cup_yellow'], '"Kuruwa kɔkɔɔ" = the red cup: the colour comes after.',
             "« Kuruwa kɔkɔɔ » = la tasse rouge : la couleur vient après.")),
    (4, shop(None, 'Mepɛ kuruwa fitaa no.', 'cup_white', 'elder', ['cup_red', 'cup_black', 'cup_yellow'], '"Fitaa" = white.', "« Fitaa » = blanc.")),
    (7, shop(None, 'Kuruwa tuntum no, mepa wo kyɛw.', 'cup_black', 'ugo', ['cup_red', 'cup_white', 'cup_yellow'], '"Tuntum" = black.', "« Tuntum » = noir.")),
    (10, shop(None, 'Ma me kuruwa akokɔsrade no.', 'cup_yellow', 'woman', ['cup_red', 'cup_white', 'cup_black'], '"Akokɔsrade" = yellow.', "« Akokɔsrade » = jaune.")),
    (13, m(None, 'Ghana\'s flag is red, yellow and green. Which word is green?', 'Le drapeau du Ghana est rouge, jaune et vert. Quel mot veut dire vert ?', 'Ahabammono',
           ['Ahabammono', 'Kɔkɔɔ', 'Akokɔsrade', 'Tuntum'], ex='The black star in the middle: nsoromma tuntum.', exf="L'étoile noire au milieu : nsoromma tuntum.")),
    (16, shop(None, 'Kuruwa kɔkɔɔ no, ɛnyɛ fitaa no.', 'cup_red', 'elder', ['cup_white', 'cup_black', 'cup_yellow'], '"Ɛnyɛ" = not: the red one, not the white one.',
              "« Ɛnyɛ » = pas : la rouge, pas la blanche.")),
])

A = 'tw-k4a3-'
A3 = topic(A, [
    ('Sidi', 'Cedi', 'Cédi', '"Sidi" = the cedi, Ghana\'s money (GH₵); 100 pesewas = 1 cedi.', "« Sidi » = le cédi, la monnaie du Ghana ; 100 pesewas = 1 cédi."),
    ('Aduasa', 'Thirty', 'Trente', None, None),
    ('Aduanan', 'Forty', 'Quarante', None, None),
    ('Aduonum', 'Fifty', 'Cinquante', None, None),
    ('Tua ka', 'Pay', 'Payer', '"Tua ka" = pay the debt: pay.', "« Tua ka » = payer la dette : payer."),
    ('Nsesa', 'Change (money back)', 'La monnaie', None, None),
], [
    (2, pay(None, 'Ɛyɛ sidi aduonu.', 20, 'elder', '"Sidi aduonu" = twenty cedis: two GH₵10 notes.', "« Sidi aduonu » = vingt cédis : deux billets de 10.")),
    (6, pay(None, 'Tua sidi aduasa.', 30, 'woman', '"Aduasa" = thirty.', "« Aduasa » = trente.")),
    (10, pay(None, 'Ne nyinaa yɛ sidi aduanan.', 40, 'ugo', '"Ne nyinaa" = all of it: forty cedis.', "« Ne nyinaa » = le tout : quarante cédis.")),
    (14, pay(None, 'Ɛyɛ sidi aduonum.', 50, 'elder', '"Aduonum" = fifty.', "« Aduonum » = cinquante.")),
    (17, m(None, 'You paid too much. What do you ask for?', 'Tu as trop payé. Que demandes-tu ?', 'Ma me nsesa',
           ['Ma me nsesa', 'Ma me samina', 'Tua ka', 'Da yie'], ex='"Nsesa" = change, the money back.', exf="« Nsesa » = la monnaie.")),
])

A = 'tw-k4a4-'
A4 = topic(A, [
    ('So', 'On', 'Sur', None, None),
    ('Mu', 'In', 'Dans', None, None),
    ('Ase', 'Under', 'Sous', None, None),
    ('To', 'Put', 'Mettre', '"To ... so" = put on, "to ... mu" = put in, "to ... ase" = put under.', "« To ... so » = mettre sur, « to ... mu » = mettre dans, « to ... ase » = mettre sous."),
    ('Ɛpono', 'Table', 'Table', None, None),
    ('Kɛntɛn', 'Basket', 'Panier', None, None),
], [
    (2, put(None, 'To samina no ɛpono no so.', 'soap', 'shelf', 'woman', [('soap', 'basket'), ('bread', 'shelf'), ('soap', 'bench')],
            '"Ɛpono no so" = on the table.', "« Ɛpono no so » = sur la table.")),
    (6, put(None, 'To paanoo no kɛntɛn no mu.', 'bread', 'basket', 'woman', [('bread', 'shelf'), ('eggs', 'basket'), ('bread', 'bench')],
            '"Kɛntɛn no mu" = in the basket.', "« Kɛntɛn no mu » = dans le panier.")),
    (10, put(None, 'To ngo no akonnwa no ase.', 'oil', 'bench', 'elder', [('oil', 'shelf'), ('oil', 'basket'), ('rice', 'bench')],
             '"Akonnwa no ase" = under the bench.', "« Akonnwa no ase » = sous le banc.")),
    (14, put(None, 'To nkesua no ɛpono no so, brɛoo!', 'eggs', 'shelf', 'ugo', [('eggs', 'basket'), ('sugar', 'shelf'), ('eggs', 'bench')],
             'Eggs on the table: slowly!', "Les œufs sur la table : doucement !")),
    (18, put(None, 'To asikyire no kɛntɛn no mu.', 'sugar', 'basket', 'woman', [('sugar', 'shelf'), ('soap', 'basket'), ('sugar', 'bench')],
             'Sugar in the basket.', "Le sucre dans le panier.")),
])

A5 = revision('tw-k4a5-', [A1, A2, A3, A4])

A6 = day('tw-k4a6-', [
    (1, m(None, 'Maame Esi opens her kiosk: "Maakye! Bra, boa me." What does she want?', "Maame Esi ouvre son kiosque : « Maakye ! Bra, boa me. » Que veut-elle ?", 'Help',
          ['Help', 'Money', 'Water', 'A song'], ['De l\'aide', "De l'argent", "De l'eau", 'Une chanson'], talk=talk('woman', 'Maakye! Bra, boa me.', True))),
    (4, shop(None, 'Ma me paanoo ne nkesua... paanoo kan.', 'bread', 'ugo', ['eggs', 'soap', 'oil'], 'Bread first ("kan" = first).', "Le pain d'abord (« kan » = d'abord).")),
    (7, shop(None, 'Kuruwa akokɔsrade no.', 'cup_yellow', 'elder', ['cup_red', 'cup_white', 'cup_black'], 'The yellow cup.', "La tasse jaune.")),
    (10, put(None, 'To ɛmo no kɛntɛn no mu.', 'rice', 'basket', 'woman', [('rice', 'shelf'), ('soap', 'basket'), ('rice', 'bench')], 'Rice in the basket.', "Le riz dans le panier.")),
    (13, pay(None, 'Ɛyɛ sidi aduasa.', 30, 'elder', 'Thirty cedis for the delivery.', "Trente cédis pour la livraison.")),
    (16, shop(None, 'Ma me ngo.', 'oil', 'woman', ['soap', 'eggs', 'sugar'], 'Oil for the soup.', "De l'huile pour la soupe.")),
    (19, cook(None, 'Fa aduane no bra, yɛnni!', 'food', 'woman', ['plate', 'wood', 'pepper'], '"Yɛnni" = let us eat: lunch at the kiosk.', "« Yɛnni » = mangeons : le déjeuner au kiosque.")),
], [A1, A2, A3, A4])

A7 = boss('tw-k4a7-',
          m(None, 'The kiosk test. A woman wants the white cup and some soap. What does she say?', "L'épreuve du kiosque. Une femme veut la tasse blanche et du savon. Que dit-elle ?",
            'Ma me kuruwa fitaa ne samina', ['Ma me kuruwa fitaa ne samina', 'Ma me kuruwa tuntum ne paanoo', 'Ma me ɛmo ne ngo', 'Ma me nkesua'],
            ex='"Ne" = and: the white cup AND soap.', exf="« Ne » = et : la tasse blanche ET du savon.", talk=talk('woman', 'Mepa wo kyɛw...', False)),
          m(None, 'Maame Esi: "Woyɛ odwadini!" What are you now?', 'Maame Esi : « Woyɛ odwadini ! » Que es-tu maintenant ?', 'A trader',
            ['A trader', 'A teacher', 'A cook', 'A guest'], ['Un commerçant', 'Un enseignant', 'Un cuisinier', 'Un invité'],
            ex='"Odwadini" = a trader: your title for this stage!', exf="« Odwadini » = un commerçant : ton titre !", talk=talk('woman', 'Ayekoo! Woyɛ odwadini!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('tw-k4a-1', "Maame Esi's kiosk: what is for sale", 'Le kiosque de Maame Esi : ce qui est à vendre', A1),
      ('tw-k4a-2', 'Kɔkɔɔ, fitaa, tuntum: colours', 'Kɔkɔɔ, fitaa, tuntum : les couleurs', A2),
      ('tw-k4a-3', 'Sidi: paying in cedis', 'Sidi : payer en cédis', A3),
      ('tw-k4a-4', 'So, mu, ase: on, in, under', 'So, mu, ase : sur, dans, sous', A4),
      ('tw-k4a-5', 'Revision: the kiosk chest', 'Révision : le coffre du kiosque', A5),
      ('tw-k4a-6', 'A day at the kiosk', 'Une journée au kiosque', A6),
      ('tw-k4a-7', 'The kiosk test', "L'épreuve du kiosque", A7)]

# ══ Section 2: I want, I have ═════════════════════════════════════════════════════════════════════════════════
A = 'tw-k4b1-'
B1 = topic(A, [
    ('Mepɛ', 'I want', 'Je veux', None, None),
    ('Mempɛ', "I don't want", 'Je ne veux pas', '"Me-m-pɛ": the m makes it NOT.', "« Me-m-pɛ » : le m rend la phrase négative."),
    ('Wopɛ dɛn?', 'What do you want?', 'Que veux-tu ?', None, None),
    ('Bi', 'Some', 'Un peu, quelques', None, None),
    ('Kakra', 'A little', 'Un peu', None, None),
    ('Pii', 'A lot, many', 'Beaucoup', None, None),
], [
    (1, m(None, 'Maame Esi asks a child "Wopɛ dɛn?" What does she ask?', 'Maame Esi demande à un enfant « Wopɛ dɛn ? » Que demande-t-elle ?', 'What do you want?',
          ['What do you want?', 'Where do you live?', 'How old are you?', 'Who are you?'], ['Que veux-tu ?', 'Où habites-tu ?', 'Quel âge as-tu ?', 'Qui es-tu ?'],
          talk=talk('woman', 'Wopɛ dɛn?', False, 'Mepɛ paanoo!'))),
    (5, shop(None, 'Mepɛ asikyire kakra.', 'sugar', 'ugo', ['soap', 'eggs', 'rice'], '"Kakra" = a little.', "« Kakra » = un peu.")),
    (9, m(None, 'You are offered pepper soup, but you do not want it. What do you say?', 'On te propose une soupe pimentée, mais tu n\'en veux pas. Que dis-tu ?', 'Daabi, mempɛ',
          ['Daabi, mempɛ', 'Aane, mepɛ', 'Ma me bi', 'Medaase pii'], ex='"Mempɛ" = I don\'t want; add "medaase" to be kind.', exf="« Mempɛ » = je ne veux pas ; ajoute « medaase » pour être gentil.")),
    (13, shop(None, 'Mepɛ nkesua pii!', 'eggs', 'elder', ['bread', 'oil', 'rice'], '"Pii" = a lot.', "« Pii » = beaucoup.")),
    (17, ty(None, 'Say you want rice.', 'Dis que tu veux du riz.', 'Mepɛ ɛmo')),
])

A = 'tw-k4b2-'
B2 = topic(A, [
    ('Mewɔ sika', 'I have money', "J'ai de l'argent", None, None),
    ('Menni sika', "I don't have money", "Je n'ai pas d'argent", None, None),
    ('Tɔ', 'Buy', 'Acheter', None, None),
    ('Tɔn', 'Sell', 'Vendre', '"Tɔ" = buy, "tɔn" = sell: one letter apart!', "« Tɔ » = acheter, « tɔn » = vendre : une lettre d'écart !"),
    ('Metɔ', 'I buy', "J'achète", None, None),
    ('Ɔtɔn', 'He, she sells', 'Il, elle vend', None, None),
], [
    (1, m(None, 'Kwabena wants bread but says "Menni sika." What is his problem?', 'Kwabena veut du pain mais dit « Menni sika. » Quel est son problème ?', 'He has no money',
          ['He has no money', 'He is not hungry', 'He is lost', 'He is tired'], ["Il n'a pas d'argent", "Il n'a pas faim", 'Il est perdu', 'Il est fatigué'],
          talk=talk('ugo', 'Menni sika...', False))),
    (5, m(None, 'Which word means "sell"?', 'Quel mot veut dire « vendre » ?', 'Tɔn', ['Tɔn', 'Tɔ', 'Tua', 'To'])),
    (9, m(None, '"Maame Esi tɔn paanoo." What does she do?', '« Maame Esi tɔn paanoo. » Que fait-elle ?', 'She sells bread',
          ['She sells bread', 'She buys bread', 'She eats bread', 'She bakes bread'], ['Elle vend du pain', 'Elle achète du pain', 'Elle mange du pain', 'Elle fait du pain'])),
    (13, pay(None, 'Wowɔ sika? Tua sidi aduonu.', 20, 'woman', '"Wowɔ sika?" = do you have money?', "« Wowɔ sika ? » = as-tu de l'argent ?")),
    (17, ty(None, 'Say you have money.', "Dis que tu as de l'argent.", 'Mewɔ sika')),
])

A = 'tw-k4b3-'
B3 = topic(A, [
    ('Ɛwɔ hɔ', 'There is some', 'Il y en a', None, None),
    ('Enni hɔ', 'There is none', "Il n'y en a pas", None, None),
    ('Asa', 'It is finished', "C'est fini", None, None),
    ('Hɔ', 'There', 'Là', None, None),
    ('Ɔkyena', 'Tomorrow', 'Demain', None, None),
    ('Bra ɔkyena', 'Come tomorrow', 'Reviens demain', None, None),
], [
    (1, m(None, 'Nana asks "Nkesua wɔ hɔ?" There are eggs. What do you answer?', 'Nana demande « Nkesua wɔ hɔ ? » Il y a des œufs. Que réponds-tu ?', 'Aane, ɛwɔ hɔ',
          ['Aane, ɛwɔ hɔ', 'Daabi, enni hɔ', 'Asa', 'Mempɛ'], talk=talk('elder', 'Nkesua wɔ hɔ?', False))),
    (5, m(None, 'All the bread is sold. What does Maame Esi say?', 'Tout le pain est vendu. Que dit Maame Esi ?', 'Paanoo no asa',
          ['Paanoo no asa', 'Paanoo no wɔ hɔ', 'Mepɛ paanoo', 'Metɔ paanoo'], ex='"Asa" = it is finished, sold out.', exf="« Asa » = c'est fini, épuisé.")),
    (9, m(None, '"Ɛmo enni hɔ. Bra ɔkyena." What should the customer do?', '« Ɛmo enni hɔ. Bra ɔkyena. » Que doit faire le client ?', 'Come back tomorrow',
          ['Come back tomorrow', 'Pay now', 'Take the rice', 'Sit down'], ['Revenir demain', 'Payer maintenant', 'Prendre le riz', "S'asseoir"])),
    (13, shop(None, 'Samina wɔ hɔ? Ma me baako.', 'soap', 'woman', ['bread', 'eggs', 'oil'], 'There is soap: give her one.', "Il y a du savon : donne-lui en un.")),
    (17, ty(None, 'Say "it is finished".', 'Dis « c\'est fini ».', 'Asa')),
])

A = 'tw-k4b4-'
B4 = topic(A, [
    ('Me deɛ', 'Mine', 'À moi', None, None),
    ('Wo deɛ', 'Yours', 'À toi', None, None),
    ('Hena deɛ?', 'Whose?', 'À qui ?', None, None),
    ('Ɛyɛ me deɛ', 'It is mine', "C'est à moi", None, None),
    ('Saa', 'That', 'Cela', None, None),
    ('Yi', 'This', 'Ceci', None, None),
], [
    (1, m(None, 'A bag is left in the kiosk. Maame Esi asks "Hena deɛ ni?" What does she ask?', 'Un sac est oublié au kiosque. Maame Esi demande « Hena deɛ ni ? » Que demande-t-elle ?', 'Whose is this?',
          ['Whose is this?', 'What is this?', 'How much is this?', 'Where is this?'], ["À qui est-ce ?", "Qu'est-ce que c'est ?", 'Combien ça coûte ?', 'Où est-ce ?'],
          talk=talk('woman', 'Hena deɛ ni?', False, 'Ɛyɛ me deɛ!'))),
    (5, m(None, 'The bag is yours. What do you say?', "Le sac est à toi. Que dis-tu ?", 'Ɛyɛ me deɛ', ['Ɛyɛ me deɛ', 'Ɛyɛ wo deɛ', 'Asa', 'Mempɛ'])),
    (9, shop(None, 'Kuruwa yi yɛ me deɛ. Ma me.', 'cup_red', 'ugo', ['cup_white', 'cup_black', 'cup_yellow'], '"Kuruwa yi" = this cup (the red one in his hand).', "« Kuruwa yi » = cette tasse (la rouge).")),
    (13, m(None, '"Paanoo yi yɛ wo deɛ." Whose bread?', '« Paanoo yi yɛ wo deɛ. » À qui est le pain ?', 'Yours', ['Yours', 'Mine', 'Nobody\'s', 'Nana\'s'], ['À toi', 'À moi', 'À personne', 'À Nana'])),
    (17, ty(None, 'Say "it is mine".', 'Dis « c\'est à moi ».', 'Ɛyɛ me deɛ')),
])

B5 = revision('tw-k4b5-', [B1, B2, B3, B4])

B6 = day('tw-k4b6-', [
    (1, m(None, 'A child comes in: "Mepɛ paanoo, nanso menni sika." What does it mean?', 'Un enfant entre : « Mepɛ paanoo, nanso menni sika. » Que veut-il dire ?',
          'I want bread, but I have no money', ['I want bread, but I have no money', 'I have bread and money', 'I sell bread', 'I do not want bread'],
          ["Je veux du pain, mais je n'ai pas d'argent", "J'ai du pain et de l'argent", 'Je vends du pain', 'Je ne veux pas de pain'],
          ex='"Nanso" = but.', exf="« Nanso » = mais.")),
    (4, shop(None, 'Gye paanoo yi, ɛyɛ akyɛdeɛ.', 'bread', 'woman', ['soap', 'eggs', 'oil'], 'Maame Esi gives it as a gift: hand him the bread.', "Maame Esi l'offre : donne-lui le pain.")),
    (7, m(None, 'Nana asks for sugar. It is sold out. What do you say?', 'Nana demande du sucre. Il n\'y en a plus. Que dis-tu ?', 'Asikyire no asa, Nana',
          ['Asikyire no asa, Nana', 'Asikyire wɔ hɔ, Nana', 'Mepɛ asikyire, Nana', 'Ɛyɛ me deɛ, Nana'])),
    (10, pay(None, 'Wowɔ sika? Ɛyɛ sidi aduanan.', 40, 'elder', 'Forty cedis.', "Quarante cédis.")),
    (13, put(None, 'To samina no akonnwa no ase.', 'soap', 'bench', 'woman', [('soap', 'shelf'), ('soap', 'basket'), ('bread', 'bench')], 'Soap under the bench.', "Le savon sous le banc.")),
    (16, m(None, 'Closing time. Maame Esi: "Ɛnnɛ metɔn pii!" How was the day?', "La fermeture. Maame Esi : « Ɛnnɛ metɔn pii ! » Comment était la journée ?", 'She sold a lot',
           ['She sold a lot', 'She bought a lot', 'She slept a lot', 'She sold nothing'], ['Elle a beaucoup vendu', 'Elle a beaucoup acheté', 'Elle a beaucoup dormi', "Elle n'a rien vendu"])),
], [B1, B2, B3, B4])

B7 = boss('tw-k4b7-',
          m(None, 'The trader test. A customer: "Ɛmo wɔ hɔ?" There is none. Best answer?', "L'épreuve du commerçant. Un client : « Ɛmo wɔ hɔ ? » Il n'y en a pas. Meilleure réponse ?",
            'Daabi, enni hɔ. Bra ɔkyena', ['Daabi, enni hɔ. Bra ɔkyena', 'Aane, ɛwɔ hɔ', 'Mepɛ ɛmo', 'Ɛyɛ me deɛ'], talk=talk('elder', 'Ɛmo wɔ hɔ?', False)),
          m(None, 'Maame Esi: "Wonim dwadie!" What does she say?', "Maame Esi : « Wonim dwadie ! » Que dit-elle ?", 'You know trading!',
            ['You know trading!', 'You are late!', 'Go home!', 'Buy bread!'], ['Tu connais le commerce !', 'Tu es en retard !', 'Rentre !', 'Achète du pain !'],
            ex='"Dwadie" = trading, business.', exf="« Dwadie » = le commerce.", talk=talk('woman', 'Wonim dwadie!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('tw-k4b-1', "Mepɛ, mempɛ: I want, I don't want", 'Mepɛ, mempɛ : je veux, je ne veux pas', B1),
      ('tw-k4b-2', 'Mewɔ sika: having, buying, selling', "Mewɔ sika : avoir, acheter, vendre", B2),
      ('tw-k4b-3', 'Ɛwɔ hɔ, asa: there is, sold out', "Ɛwɔ hɔ, asa : il y en a, épuisé", B3),
      ('tw-k4b-4', 'Me deɛ, wo deɛ: mine and yours', 'Me deɛ, wo deɛ : à moi et à toi', B4),
      ('tw-k4b-5', 'Revision: the wants chest', 'Révision : le coffre des envies', B5),
      ('tw-k4b-6', 'A busy afternoon at the kiosk', 'Un après-midi chargé au kiosque', B6),
      ('tw-k4b-7', 'The trader test', "L'épreuve du commerçant", B7)]

# ══ Section 3: describing things ══════════════════════════════════════════════════════════════════════════════
A = 'tw-k4c1-'
C1 = topic(A, [
    ('Kɛseɛ', 'Big', 'Grand', None, None),
    ('Ketewa', 'Small', 'Petit', None, None),
    ('Ntoma', 'Cloth', 'Tissu', None, None),
    ('Kente', 'Kente cloth', 'Tissu kente', '"Kente" = the woven Asante cloth of narrow strips, from Bonwire.', "« Kente » = le tissu tissé ashanti, en bandes étroites, de Bonwire."),
    ('Atadeɛ', 'Shirt, dress', 'Chemise, robe', None, None),
    ('Kyɛ', 'Hat, cap', 'Chapeau, bonnet', None, None),
], [
    (1, cloth(None, 'Ma me ntoma kɛseɛ no.', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], '"Ntoma kɛseɛ" = the big cloth.', "« Ntoma kɛseɛ » = le grand tissu.")),
    (5, cloth(None, 'Mepɛ kyɛ ketewa no.', 'okpu', 'ugo', ['akwa', 'uwe', 'shoes'], '"Kyɛ ketewa" = the small cap.', "« Kyɛ ketewa » = le petit bonnet.")),
    (9, m(None, 'Which cloth is woven in narrow strips at Bonwire?', 'Quel tissu est tissé en bandes étroites à Bonwire ?', 'Kente',
          ['Kente', 'Samina', 'Paanoo', 'Kuruwa'])),
    (13, cloth(None, 'Ma me atadeɛ no.', 'uwe', 'elder', ['akwa', 'okpu', 'bag'], '"Atadeɛ" = shirt.', "« Atadeɛ » = chemise.")),
    (17, m(None, 'An elephant is ... ?', 'Un éléphant est ... ?', 'Kɛseɛ', ['Kɛseɛ', 'Ketewa', 'Fitaa', 'Asa'])),
])

A = 'tw-k4c2-'
C2 = topic(A, [
    ('Foforɔ', 'New', 'Neuf', None, None),
    ('Dada', 'Old (things)', 'Vieux (objets)', None, None),
    ('Mpaboa', 'Sandals, shoes', 'Sandales, chaussures', None, None),
    ('Duku', 'Head-tie', 'Foulard', None, None),
    ('Ɛyɛ fɛ', 'It is beautiful', "C'est beau", None, None),
    ('Hwɛ', 'Look', 'Regarde', None, None),
], [
    (1, cloth(None, 'Mepɛ mpaboa foforɔ.', 'shoes', 'woman', ['akwa', 'ichafu', 'bag'], '"Mpaboa foforɔ" = new sandals.', "« Mpaboa foforɔ » = des sandales neuves.")),
    (5, cloth(None, 'Ma me duku no, ɛyɛ fɛ!', 'ichafu', 'elder', ['okpu', 'uwe', 'shoes'], '"Duku" = head-tie; "ɛyɛ fɛ" = it is beautiful.', "« Duku » = foulard ; « ɛyɛ fɛ » = c'est beau.")),
    (9, m(None, '"Me mpaboa yɛ dada." What are her sandals like?', '« Me mpaboa yɛ dada. » Comment sont ses sandales ?', 'Old', ['Old', 'New', 'Big', 'Red'],
          ['Vieilles', 'Neuves', 'Grandes', 'Rouges'])),
    (13, m(None, 'Ama holds up a kente: "Hwɛ! Ɛyɛ fɛ!" What does she say?', "Ama montre un kente : « Hwɛ ! Ɛyɛ fɛ ! » Que dit-elle ?", 'Look! It is beautiful!',
           ['Look! It is beautiful!', 'Look! It is old!', 'Buy it now!', 'It is finished!'], ["Regarde ! C'est beau !", "Regarde ! C'est vieux !", 'Achète-le !', "C'est fini !"],
           talk=talk('woman', 'Hwɛ! Ɛyɛ fɛ!', True))),
    (17, cloth(None, 'Gye sika no.', 'money', 'woman', ['akwa', 'uwe', 'shoes'], 'Sold: take the money.', "Vendu : prends l'argent.")),
])

A = 'tw-k4c3-'
C3 = topic(A, [
    ('Ɛyɛ hyew', 'It is hot', "C'est chaud", None, None),
    ('Ɛyɛ nwini', 'It is cold', "C'est froid", None, None),
    ('Nkwan', 'Soup', 'Soupe', '"Nkwan" = soup: the heart of an Akan meal, eaten with fufu.', "« Nkwan » = la soupe : le cœur d'un repas akan, avec le foufou."),
    ('Fufuo', 'Fufu', 'Foufou', '"Fufuo" = pounded cassava and plantain.', "« Fufuo » = manioc et plantain pilés."),
    ('Nsuo nwini', 'Cold water', 'Eau froide', None, None),
    ('Hyew', 'Hot', 'Chaud', None, None),
], [
    (1, m(None, 'Kwabena tastes the soup too fast: "Ɛyɛ hyew!" What happened?', 'Kwabena goûte la soupe trop vite : « Ɛyɛ hyew ! » Que se passe-t-il ?', 'It is hot',
          ['It is hot', 'It is cold', 'It is old', 'It is finished'], ["C'est chaud", "C'est froid", "C'est vieux", "C'est fini"], talk=talk('ugo', 'Ɛyɛ hyew!', False))),
    (5, cook(None, 'Nkwan no ayɛ nwini. Fa nnyina bra.', 'wood', 'woman', ['salt', 'water', 'plate'], 'The soup is cold: bring firewood to warm it.', "La soupe est froide : apporte du bois pour la chauffer.")),
    (9, m(None, 'A hot day. What do you ask for?', 'Une journée chaude. Que demandes-tu ?', 'Nsuo nwini', ['Nsuo nwini', 'Nkwan hyew', 'Nnyina', 'Ntoma kɛseɛ'])),
    (13, cook(None, 'Fa fufuo ne nkwan no bra.', 'food', 'woman', ['plate', 'wood', 'pepper'], 'Bring the fufu and soup.', "Apporte le foufou et la soupe.")),
    (17, ty(None, 'Say "it is cold".', 'Dis « c\'est froid ».', 'Ɛyɛ nwini')),
])

A = 'tw-k4c4-'
C4 = topic(A, [
    ('Ne bo yɛ den', 'It is expensive', "C'est cher", '"Ne bo yɛ den" = its price is hard: expensive.', "« Ne bo yɛ den » = son prix est dur : cher."),
    ('Ne bo yɛ mmerɛ', 'It is cheap', "Ce n'est pas cher", '"Mmerɛ" = soft: a soft price = cheap.', "« Mmerɛ » = doux : un prix doux = pas cher."),
    ('Te so kakra', 'Lower the price a little', 'Baisse un peu le prix', None, None),
    ('Emu yɛ duru', 'It is heavy', "C'est lourd", None, None),
    ('Ɛyɛ hare', 'It is light', "C'est léger", None, None),
    ('Bo', 'Price', 'Prix', None, None),
], [
    (1, m(None, 'The kente is 500 cedis. Ama gasps: "Ne bo yɛ den!" What does she mean?', 'Le kente coûte 500 cédis. Ama s\'exclame : « Ne bo yɛ den ! » Que veut-elle dire ?', 'It is expensive',
          ['It is expensive', 'It is cheap', 'It is heavy', 'It is beautiful'], ["C'est cher", "Ce n'est pas cher", "C'est lourd", "C'est beau"],
          talk=talk('woman', 'Ne bo yɛ den!', False))),
    (5, m(None, 'Ama wants a lower price. What does she say?', 'Ama veut un prix plus bas. Que dit-elle ?', 'Te so kakra',
          ['Te so kakra', 'Ne bo yɛ mmerɛ', 'Ma me nsesa', 'Ɛyɛ fɛ'], ex='"Te so kakra" = cut it down a little: please lower the price.', exf="« Te so kakra » = baisse un peu.")),
    (9, m(None, 'Kwabena lifts the rice sack: "Emu yɛ duru!" How is it?', 'Kwabena soulève le sac de riz : « Emu yɛ duru ! » Comment est-il ?', 'Heavy',
          ['Heavy', 'Light', 'Cheap', 'Cold'], ['Lourd', 'Léger', 'Pas cher', 'Froid'])),
    (13, cloth(None, 'Ne bo yɛ mmerɛ! Ma me ntoma no.', 'akwa', 'elder', ['uwe', 'okpu', 'shoes'], 'A cheap price: he buys the cloth.', "Un bon prix : il achète le tissu.")),
    (17, m(None, 'A feather is ... ?', 'Une plume est ... ?', 'Ɛyɛ hare', ['Ɛyɛ hare', 'Emu yɛ duru', 'Ne bo yɛ den', 'Ɛyɛ hyew'])),
])

C5 = revision('tw-k4c5-', [C1, C2, C3, C4])

C6 = day('tw-k4c6-', [
    (1, cloth(None, 'Ma me ntoma kɛseɛ no.', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], 'The big cloth.', "Le grand tissu.")),
    (4, m(None, 'Ama: "Ne bo yɛ den. Te so kakra!" What is she doing?', 'Ama : « Ne bo yɛ den. Te so kakra ! » Que fait-elle ?', 'Bargaining',
          ['Bargaining', 'Singing', 'Cooking', 'Sleeping'], ['Elle marchande', 'Elle chante', 'Elle cuisine', 'Elle dort'])),
    (7, cloth(None, 'Mepɛ mpaboa foforɔ.', 'shoes', 'ugo', ['akwa', 'ichafu', 'bag'], 'New sandals.', "Des sandales neuves.")),
    (10, cloth(None, 'Gye sika no.', 'money', 'woman', ['akwa', 'uwe', 'shoes'], 'Take the money.', "Prends l'argent.")),
    (13, cook(None, 'Fa nsuo nwini bra, ɛyɛ hyew nnɛ.', 'water', 'woman', ['wood', 'plate', 'sit'], 'A hot day: bring cold water.', "Une journée chaude : apporte de l'eau froide.")),
    (16, m(None, 'The bag of rice "emu yɛ duru". Who helps Kwabena carry it?', 'Le sac de riz « emu yɛ duru ». Qui aide Kwabena à le porter ?', 'You',
           ['You', 'Nobody', 'The goat', 'The wind'], ['Toi', 'Personne', 'La chèvre', 'Le vent'])),
], [C1, C2, C3, C4])

C7 = boss('tw-k4c7-',
          m(None, 'The describing test. A big, new, beautiful kente. Which is right?', "L'épreuve des descriptions. Un grand kente neuf et beau. Lequel est juste ?",
            'Kente kɛseɛ foforɔ, ɛyɛ fɛ', ['Kente kɛseɛ foforɔ, ɛyɛ fɛ', 'Kente ketewa dada', 'Kente hyew', 'Kente asa'], talk=talk('woman', 'Hwɛ kente yi!', True)),
          m(None, 'Maame Esi: "Wonim nneɛma kyerɛ!" What does she say?', "Maame Esi : « Wonim nneɛma kyerɛ ! » Que dit-elle ?", 'You can describe things!',
            ['You can describe things!', 'You are late!', 'Go home!', 'Buy the cloth!'], ['Tu sais décrire les choses !', 'Tu es en retard !', 'Rentre !', 'Achète le tissu !'],
            ex='"Nneɛma" = things.', exf="« Nneɛma » = les choses.", talk=talk('woman', 'Wonim nneɛma kyerɛ!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('tw-k4c-1', 'Kɛseɛ, ketewa: big and small', 'Kɛseɛ, ketewa : grand et petit', C1),
      ('tw-k4c-2', 'Foforɔ, dada: new and old at the kente stall', 'Foforɔ, dada : neuf et vieux au stand de kente', C2),
      ('tw-k4c-3', 'Hyew, nwini: hot and cold', 'Hyew, nwini : chaud et froid', C3),
      ('tw-k4c-4', 'Ne bo yɛ den: dear, cheap, heavy, light', 'Ne bo yɛ den : cher, pas cher, lourd, léger', C4),
      ('tw-k4c-5', 'Revision: the describing chest', 'Révision : le coffre des descriptions', C5),
      ('tw-k4c-6', 'Shopping at the kente stall', 'Les courses au stand de kente', C6),
      ('tw-k4c-7', 'The describing test', "L'épreuve des descriptions", C7)]

if __name__ == '__main__':
    tk.write(START, END, 4, {1: S1, 2: S2, 3: S3})
