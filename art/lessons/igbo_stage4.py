"""Igbo stage 4 "Ụlọ ahịa: the corner shop" (12/09, user: "ok lets complete igbo lessons its the blueprint").
You mind Emeka's shop (ActStage.tsx scene 'shop', art/blender/igbo_shop.py): customers ask for things, you pick cups
by colour, pay deliveries with ₦10 notes (counting in tens) and put things away (on / in / under).
7 lessons: the shop, colours, prices, where things go, revision chest, saying no, the shop test (title Onye Ahịa).
Written between the markers below (after stage 3).   Re-run:  python art/lessons/igbo_stage4.py
Native review needed for every Igbo line (colours especially: uhie / ọcha / oji / edo)."""
import importlib.util, json, random
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('s3', HERE / 'igbo_stage3.py')
s3 = importlib.util.module_from_spec(spec); spec.loader.exec_module(s3)
m, ty, TS, talk, WHO = s3.m, s3.ty, s3.TS, s3.talk, s3.WHO
START, END = '  // >>> stage-4 lessons (art/lessons/igbo_stage4.py)', '  // <<< stage-4 lessons'
AFTER = s3.END

# labels must match SHOP_ACTIONS in src/features/lessons/ActStage.tsx
ITEM = {'soap': ('the soap', 'le savon'), 'bread': ('the bread', 'le pain'), 'eggs': ('the eggs', 'les œufs'),
        'oil': ('the oil', "l'huile"), 'rice': ('the rice', 'le riz'), 'sugar': ('the sugar', 'le sucre')}
CUP = {'cup_red': ('the red cup', 'la tasse rouge'), 'cup_white': ('the white cup', 'la tasse blanche'),
       'cup_black': ('the black cup', 'la tasse noire'), 'cup_yellow': ('the yellow cup', 'la tasse jaune')}
PLACE = {'shelf': ('on the table', 'sur la table'), 'basket': ('in the basket', 'dans le panier'), 'bench': ('under the bench', 'sous le banc')}
GIVE = {k: (f'Give {en}', 'D' + f'onne {fr}') for k, (en, fr) in {**ITEM, **CUP}.items()}
ORDER = list(GIVE)


def shop(i, line, goal, npc, others, ex, exf):
    """A customer says `line`; the learner hands over what they ask for."""
    keys = sorted([goal] + others, key=ORDER.index)
    assert len(set(keys)) == 4, i
    who = WHO[npc]
    return m(i, f'Do what {who} asks: "{line}"', f'Fais ce que demande {who} : « {line} »', GIVE[goal][0],
             [GIVE[k][0] for k in keys], [GIVE[k][1] for k in keys], GIVE[goal][1], ex, exf,
             act={'scene': 'shop', 'line': line, 'npc': npc})


def put_label(prop, place):
    return f'Put {ITEM[prop][0]} {PLACE[place][0]}', f'Mets {ITEM[prop][1]} {PLACE[place][1]}'


def put(i, line, prop, place, npc, others, ex, exf):
    """`npc` says where a thing goes: the learner taps the thing, then the place."""
    pairs = [(prop, place)] + others
    assert len(set(pairs)) == 4, i
    labels = [put_label(*p) for p in pairs]
    order = sorted(range(4), key=lambda k: (list(ITEM).index(pairs[k][0]), list(PLACE).index(pairs[k][1])))
    who = WHO[npc]
    return m(i, f'Do what {who} says: "{line}"', f'Fais ce que dit {who} : « {line} »', labels[0][0],
             [labels[k][0] for k in order], [labels[k][1] for k in order], labels[0][1], ex, exf,
             act={'scene': 'shop', 'line': line, 'npc': npc, 'put': True})


def pay(i, line, amount, npc, ex, exf):
    """`npc` delivered things to the shop and names the price: pay with ₦10 notes (counting in tens)."""
    lo = max(10, min(amount - 10, 70))
    opts = [str(v) for v in range(lo, lo + 40, 10)]
    assert str(amount) in opts, i
    who = WHO[npc]
    return m(i, f'{who} brought things for the shop and says: "{line}" Pay with ₦10 notes.',
             f'{who} a livré la boutique et dit : « {line} » Paie avec des billets de 10 ₦.',
             str(amount), opts, opts, str(amount), ex, exf,
             act={'scene': 'shop', 'line': line, 'npc': npc, 'count': 'money', 'unit': 10})


# ── Lesson 1: Ụlọ ahịa Emeka, things in the shop ─────────────────────────────────────────────────────────
A = 'ig-s4a-'
L1 = [
    m(A+'q1', "You are minding Emeka's shop. A customer comes in. What do you ask?", "Tu gardes la boutique d'Emeka. Un client entre. Que demandes-tu ?",
      'Gịnị ka ị chọrọ?', ['Gịnị ka ị chọrọ?', 'Kedụ aha gị?', 'Ka ọ dị!', 'Nọdụ ala.'],
      ex='"Gịnị ka ị chọrọ?" = what do you want? (gịnị = what, chọrọ = want).', exf='« Gịnị ka ị chọrọ ? » = que veux-tu ? (gịnị = quoi, chọrọ = vouloir).'),
    shop(A+'q2', 'Nye m ncha.', 'soap', 'ugo', ['bread', 'eggs', 'oil'],
         '"Ncha" = soap: the wrapped bars at the left of the counter.', '« Ncha » = savon : les pains emballés à gauche du comptoir.'),
    m(A+'q3', 'What is "ncha"?', 'Que veut dire « ncha » ?', 'soap', ['soap', 'bread', 'rice', 'oil'], ['savon', 'pain', 'riz', 'huile']),
    shop(A+'q4', 'Biko, nye m achịcha.', 'bread', 'woman', ['soap', 'rice', 'sugar'],
         '"Achịcha" = bread: the loaf.', '« Achịcha » = pain : la miche.'),
    m(A+'q5', 'What is "achịcha"?', 'Que veut dire « achịcha » ?', 'bread', ['bread', 'egg', 'soap', 'sugar'], ['pain', 'œuf', 'savon', 'sucre']),
    shop(A+'q6', 'Achọrọ m akwa.', 'eggs', 'elder', ['bread', 'oil', 'rice'],
         '"Akwa" = egg here. Careful: akwa is also cloth and crying, only the tones change.',
         '« Akwa » = œuf ici. Attention : akwa veut aussi dire tissu et pleurs, seuls les tons changent.'),
    m(A+'q7', 'At the shop, what is "akwa"?', 'À la boutique, que veut dire « akwa » ?', 'egg', ['egg', 'bread', 'oil', 'rice'], ['œuf', 'pain', 'huile', 'riz'],
      ex='At the shop "akwa" is egg. The same spelling is cloth and crying: the tones tell them apart.',
      exf='À la boutique « akwa » est l\'œuf. La même orthographe donne tissu et pleurs : les tons les distinguent.'),
    shop(A+'q8', 'Nye m mmanụ.', 'oil', 'ugo', ['eggs', 'sugar', 'soap'],
         '"Mmanụ" = oil: the red palm oil bottle.', '« Mmanụ » = huile : la bouteille d\'huile de palme rouge.'),
    ty(A+'q9', 'Type "soap" in Igbo', 'Écris « savon » en igbo', 'ncha'),
    shop(A+'q10', 'Achọrọ m osikapa.', 'rice', 'woman', ['oil', 'bread', 'eggs'],
         '"Osikapa" = rice: the small white sack.', '« Osikapa » = riz : le petit sac blanc.'),
    m(A+'q11', 'What is "osikapa"?', 'Que veut dire « osikapa » ?', 'rice', ['rice', 'sugar', 'soap', 'egg'], ['riz', 'sucre', 'savon', 'œuf']),
    shop(A+'q12', 'Nye m shuga, nwa m.', 'sugar', 'elder', ['rice', 'soap', 'oil'],
         '"Shuga" comes from English "sugar".', '« Shuga » vient de l\'anglais « sugar » (sucre).'),
    m(A+'q13', 'What does "Gịnị ka ị chọrọ?" mean?', 'Que veut dire « Gịnị ka ị chọrọ ? » ?', 'What do you want?',
      ['What do you want?', 'What is your name?', 'How are you?', 'How much is it?'],
      ['Que veux-tu ?', "Comment t'appelles-tu ?", 'Comment vas-tu ?', 'Combien ça coûte ?'],
      ex='"Gịnị" = what, "chọrọ" = want. "How much is it?" would be "Ọ bụ ole?".', exf='« Gịnị » = quoi, « chọrọ » = vouloir. « Combien ? » serait « Ọ bụ ole ? ».'),
    ty(A+'q14', 'Type "bread" in Igbo', 'Écris « pain » en igbo', 'achịcha', accept=['achicha']),
    shop(A+'q15', 'Ị nwere ncha?', 'soap', 'ugo', ['sugar', 'eggs', 'bread'],
         '"Ị nwere …?" = do you have …? You do: hand him the soap.', '« Ị nwere … ? » = as-tu … ? Oui : donne-lui le savon.'),
    m(A+'q16', 'What is "mmanụ"?', 'Que veut dire « mmanụ » ?', 'oil', ['oil', 'water', 'soap', 'sugar'], ['huile', 'eau', 'savon', 'sucre'],
      ex='"Mmanụ" = oil. Mmanụ aṅụ (bee oil) = honey!', exf='« Mmanụ » = huile. Mmanụ aṅụ (huile d\'abeille) = le miel !'),
    shop(A+'q17', 'Biko, nye m osikapa.', 'rice', 'elder', ['soap', 'eggs', 'sugar'],
         '"Osikapa" = rice.', '« Osikapa » = riz.'),
    m(A+'q18', 'What does "Ị nwere ncha?" mean?', 'Que veut dire « Ị nwere ncha ? » ?', 'Do you have soap?',
      ['Do you have soap?', 'Do you want soap?', 'Give me soap.', 'Where is the soap?'],
      ['As-tu du savon ?', 'Veux-tu du savon ?', 'Donne-moi du savon.', 'Où est le savon ?'],
      ex='"Ị nwere" = you have; said as a question: do you have?', exf='« Ị nwere » = tu as ; en question : as-tu ?'),
    shop(A+'q19', 'Weta akwa.', 'eggs', 'woman', ['oil', 'rice', 'soap'],
         '"Weta" = bring, "akwa" = eggs.', '« Weta » = apporte, « akwa » = œufs.'),
    m(A+'q20', 'Ugo pays and leaves. What does he say?', 'Ugo paie et s\'en va. Que dit-il ?', 'Thank you! Goodbye.',
      ['Thank you! Goodbye.', 'Hello! Welcome.', 'Sorry! Come here.', 'Please! Sit down.'],
      ['Merci ! Au revoir.', 'Bonjour ! Bienvenue.', 'Pardon ! Viens ici.', "S'il te plaît ! Assieds-toi."],
      ex='"Daalụ" = thank you, "Ka ọ dị" = goodbye.', exf='« Daalụ » = merci, « Ka ọ dị » = au revoir.', talk=talk('ugo', 'Daalụ! Ka ọ dị.', True)),
]

# ── Lesson 2: Agba, colours (the four cups) ─────────────────────────────────────────────────────────────
C = 'ig-s4b-'
COL = {'uhie': ('red', 'rouge'), 'ọcha': ('white', 'blanc'), 'oji': ('black', 'noir'), 'edo': ('yellow', 'jaune')}


def col_q(i, w, others):
    o = [w] + others
    return m(i, f'What colour is "{w}"?', f'Quelle couleur est « {w} » ?', COL[w][0], [COL[k][0] for k in o], [COL[k][1] for k in o], COL[w][1])


L2 = [
    m(C+'q1', 'What is "agba"?', 'Que veut dire « agba » ?', 'colour', ['colour', 'cup', 'money', 'basket'], ['couleur', 'tasse', 'argent', 'panier']),
    shop(C+'q2', 'Nye m iko uhie.', 'cup_red', 'ugo', ['cup_white', 'cup_black', 'cup_yellow'],
         '"Iko" = cup, "uhie" = red. The colour comes AFTER the thing: iko uhie = red cup.',
         '« Iko » = tasse, « uhie » = rouge. La couleur vient APRÈS la chose : iko uhie = tasse rouge.'),
    col_q(C+'q3', 'uhie', ['oji', 'edo', 'ọcha']),
    shop(C+'q4', 'Weta iko ọcha.', 'cup_white', 'woman', ['cup_red', 'cup_black', 'cup_yellow'],
         '"Ọcha" = white.', '« Ọcha » = blanc.'),
    col_q(C+'q5', 'ọcha', ['uhie', 'oji', 'edo']),
    shop(C+'q6', 'Nye m iko oji, nwa m.', 'cup_black', 'elder', ['cup_red', 'cup_white', 'cup_yellow'],
         '"Oji" = black. Watch the dots: ọjị (with dots) is the kola nut!', '« Oji » = noir. Attention aux points : ọjị (avec points) est la noix de kola !'),
    col_q(C+'q7', 'oji', ['ọcha', 'uhie', 'edo']),
    shop(C+'q8', 'Achọrọ m iko edo.', 'cup_yellow', 'ugo', ['cup_red', 'cup_white', 'cup_black'],
         '"Edo" = yellow.', '« Edo » = jaune.'),
    col_q(C+'q9', 'edo', ['uhie', 'ọcha', 'oji']),
    ty(C+'q10', 'Type "white" in Igbo', 'Écris « blanc » en igbo', 'ọcha', accept=['ocha']),
    m(C+'q11', 'In "iko uhie", which word is the colour?', 'Dans « iko uhie », quel mot est la couleur ?', 'uhie', ['uhie', 'iko', 'nye', 'agba'],
      ex='"Iko" = cup, "uhie" = red: the colour comes after the thing.', exf='« Iko » = tasse, « uhie » = rouge : la couleur vient après la chose.'),
    shop(C+'q12', 'Biko, nye m iko oji.', 'cup_black', 'woman', ['cup_white', 'cup_yellow', 'cup_red'],
         '"Oji" = black.', '« Oji » = noir.'),
    m(C+'q13', 'What colour is an egg (akwa)?', "De quelle couleur est un œuf (akwa) ?", 'ọcha', ['ọcha', 'oji', 'uhie', 'edo'],
      ex='Eggs here are white: ọcha.', exf='Les œufs ici sont blancs : ọcha.'),
    shop(C+'q14', 'Weta iko ọcha, biko.', 'cup_white', 'elder', ['cup_black', 'cup_red', 'cup_yellow'],
         '"Ọcha" = white.', '« Ọcha » = blanc.'),
    m(C+'q15', 'What colour is ripe corn (ọka)?', 'De quelle couleur est le maïs mûr (ọka) ?', 'edo', ['edo', 'oji', 'ọcha', 'uhie'],
      ex='Corn is yellow: edo.', exf='Le maïs est jaune : edo.'),
    ty(C+'q16', 'Type "red" in Igbo', 'Écris « rouge » en igbo', 'uhie'),
    shop(C+'q17', 'Iko uhie, biko!', 'cup_red', 'ugo', ['cup_yellow', 'cup_black', 'cup_white'],
         'Just the thing and the colour: red cup, please!', 'Juste la chose et la couleur : la tasse rouge, s\'il te plaît !'),
    m(C+'q18', 'What colour is pepper (ose)?', 'De quelle couleur est le piment (ose) ?', 'uhie', ['uhie', 'ọcha', 'edo', 'oji'],
      ex='Ose (pepper) is red: uhie.', exf='Ose (le piment) est rouge : uhie.'),
    m(C+'q19', 'In Igbo, where does the colour go?', 'En igbo, où va la couleur ?', 'After the thing', ['After the thing', 'Before the thing', 'At the end of the sentence', 'It is not said'],
      ['Après la chose', 'Avant la chose', 'À la fin de la phrase', 'On ne la dit pas'],
      ex='iko uhie (cup red) = red cup; akwa ọcha (egg white) = white egg.', exf='iko uhie (tasse rouge) ; akwa ọcha (œuf blanc).'),
    shop(C+'q20', 'Daalụ! Nye m iko edo.', 'cup_yellow', 'woman', ['cup_red', 'cup_white', 'cup_black'],
         '"Edo" = yellow. You know all four colours now!', '« Edo » = jaune. Tu connais les quatre couleurs !'),
]

# ── Lesson 3: Ego ole? prices, counting in tens ────────────────────────────────────────────────────────
P = 'ig-s4c-'
TENS = {20: ('iri abụọ', 'twenty', 'vingt'), 30: ('iri atọ', 'thirty', 'trente'), 40: ('iri anọ', 'forty', 'quarante'),
        50: ('iri ise', 'fifty', 'cinquante'), 90: ('iri itoolu', 'ninety', 'quatre-vingt-dix'), 100: ('narị', 'a hundred', 'cent')}


def tens_q(i, n, others):
    o = [n] + others
    return m(i, f'What is "{TENS[n][0]}"?', f'Que veut dire « {TENS[n][0]} » ?', TENS[n][1], [TENS[k][1] for k in o], [TENS[k][2] for k in o], TENS[n][2],
             ex=f'"{TENS[n][0]}" = {n}.' + (' Iri = ten: iri abụọ = two tens.' if n < 100 else ' Narị = ten tens.'),
             exf=f'« {TENS[n][0]} » = {n}.' + (' Iri = dix : iri abụọ = deux dizaines.' if n < 100 else ' Narị = dix dizaines.'))


L3 = [
    m(P+'q1', 'What does "Ego ole?" mean?', 'Que veut dire « Ego ole ? » ?', 'How much?', ['How much?', 'Where is it?', 'Give me money', 'What is it?'],
      ['Combien ?', 'Où est-ce ?', "Donne-moi de l'argent", "Qu'est-ce que c'est ?"],
      ex='"Ego" = money, "ole" = how many: how much (money)? Also "Ọ bụ ole?" = how much is it?',
      exf='« Ego » = argent, « ole » = combien : combien (d\'argent) ? Aussi « Ọ bụ ole ? » = ça coûte combien ?'),
    pay(P+'q2', 'Ọ bụ naịra iri.', 10, 'ugo', '"Iri" = ten: one ₦10 note.', '« Iri » = dix : un billet de 10 ₦.'),
    tens_q(P+'q3', 20, [30, 50, 100]),
    pay(P+'q4', 'Ọ bụ naịra iri abụọ.', 20, 'woman', '"Iri abụọ" = two tens = 20: two notes.', '« Iri abụọ » = deux dizaines = 20 : deux billets.'),
    tens_q(P+'q5', 30, [20, 40, 90]),
    pay(P+'q6', 'Ọ bụ naịra iri atọ, nwa m.', 30, 'elder', '"Iri atọ" = three tens = 30.', '« Iri atọ » = trois dizaines = 30.'),
    ty(P+'q7', 'Type "twenty" in Igbo', 'Écris « vingt » en igbo', 'iri abụọ', accept=['iri abuo']),
    tens_q(P+'q8', 40, [30, 50, 20]),
    pay(P+'q9', 'Naịra iri anọ, biko.', 40, 'ugo', '"Iri anọ" = four tens = 40.', '« Iri anọ » = quatre dizaines = 40.'),
    tens_q(P+'q10', 50, [40, 100, 30]),
    pay(P+'q11', 'Ọ bụ naịra iri ise.', 50, 'woman', '"Iri ise" = five tens = 50.', '« Iri ise » = cinq dizaines = 50.'),
    tens_q(P+'q12', 100, [50, 90, 20]),
    m(P+'q13', 'How do you say 11?', 'Comment dit-on 11 ?', 'iri na otu', ['iri na otu', 'otu na iri', 'iri otu', 'iri abụọ'],
      ex='"Iri na otu" = ten and one = 11 (na = and).', exf='« Iri na otu » = dix et un = 11 (na = et).'),
    pay(P+'q14', 'Ọ bụ naịra iri isii.', 60, 'elder', '"Iri isii" = six tens = 60.', '« Iri isii » = six dizaines = 60.'),
    m(P+'q15', 'What does "Ọ bụ naịra iri asaa" mean?', 'Que veut dire « Ọ bụ naịra iri asaa » ?', 'It is ₦70',
      ['It is ₦70', 'It is ₦7', 'It is ₦17', 'It is ₦80'], ["C'est 70 ₦", "C'est 7 ₦", "C'est 17 ₦", "C'est 80 ₦"],
      ex='"Iri asaa" = seven tens = 70.', exf='« Iri asaa » = sept dizaines = 70.'),
    ty(P+'q16', 'Type "How much is it?" in Igbo', 'Écris « Ça coûte combien ? » en igbo', 'Ọ bụ ego ole?', accept=['Ego ole?', 'Ọ bụ ole?', 'O bu ego ole', 'Ego ole', 'O bu ole']),
    pay(P+'q17', 'Naịra iri asatọ.', 80, 'ugo', '"Iri asatọ" = eight tens = 80.', '« Iri asatọ » = huit dizaines = 80.'),
    tens_q(P+'q18', 90, [100, 40, 20]),
    pay(P+'q19', 'Ọ bụ naịra narị.', 100, 'woman', '"Narị" = a hundred: all ten notes!', '« Narị » = cent : les dix billets !'),
    m(P+'q20', 'Which is the most money?', "Lequel est le plus d'argent ?", 'naịra iri ise', ['naịra iri ise', 'naịra iri atọ', 'naịra iri abụọ', 'naịra iri'],
      ex='iri ise = 50, iri atọ = 30, iri abụọ = 20, iri = 10.', exf='iri ise = 50, iri atọ = 30, iri abụọ = 20, iri = 10.'),
]

# ── Lesson 4: N'elu, n'ime, n'okpuru: where things go ─────────────────────────────────────────────────
W_ = 'ig-s4d-'
L4 = [
    m(W_+'q1', 'What does "Tinye" mean?', 'Que veut dire « Tinye » ?', 'put', ['put', 'take', 'give', 'bring'], ['mets', 'prends', 'donne', 'apporte']),
    put(W_+'q2', "Tinye ncha n'elu tebụl.", 'soap', 'shelf', 'woman', [('soap', 'basket'), ('bread', 'shelf'), ('soap', 'bench')],
        'Tap the soap, then the low table at the back. "N\'elu" = on (top of), "tebụl" = table.',
        'Touche le savon, puis la petite table au fond. « N\'elu » = sur, « tebụl » = table.'),
    m(W_+'q3', 'What does "n\'elu" mean?', 'Que veut dire « n\'elu » ?', 'on, on top of', ['on, on top of', 'in, inside', 'under', 'next to'],
      ['sur, au-dessus', 'dans, dedans', 'sous', 'à côté de'],
      ex="n'elu = on, n'ime = in, n'okpuru = under (na = at + elu top / ime inside / okpuru underneath).",
      exf="n'elu = sur, n'ime = dans, n'okpuru = sous (na = à + elu haut / ime intérieur / okpuru dessous)."),
    put(W_+'q4', "Tinye achịcha n'ime nkata.", 'bread', 'basket', 'ugo', [('bread', 'shelf'), ('rice', 'basket'), ('bread', 'bench')],
        '"N\'ime" = in, inside, "nkata" = basket: the big basket on the right.', '« N\'ime » = dans, « nkata » = panier : le grand panier à droite.'),
    m(W_+'q5', 'What does "n\'ime" mean?', 'Que veut dire « n\'ime » ?', 'in, inside', ['in, inside', 'on, on top of', 'under', 'behind'],
      ['dans, dedans', 'sur, au-dessus', 'sous', 'derrière'],
      ex="n'elu = on, n'ime = in, n'okpuru = under (na = at + elu top / ime inside / okpuru underneath).",
      exf="n'elu = sur, n'ime = dans, n'okpuru = sous (na = à + elu haut / ime intérieur / okpuru dessous)."),
    put(W_+'q6', "Tinye osikapa n'okpuru oche.", 'rice', 'bench', 'elder', [('rice', 'basket'), ('sugar', 'bench'), ('rice', 'shelf')],
        '"N\'okpuru" = under, "oche" = seat / bench: the bench on the left.', '« N\'okpuru » = sous, « oche » = siège / banc : le banc à gauche.'),
    m(W_+'q7', 'What does "n\'okpuru" mean?', 'Que veut dire « n\'okpuru » ?', 'under', ['under', 'on, on top of', 'in, inside', 'in front of'],
      ['sous', 'sur, au-dessus', 'dans, dedans', 'devant'],
      ex="n'elu = on, n'ime = in, n'okpuru = under (na = at + elu top / ime inside / okpuru underneath).",
      exf="n'elu = sur, n'ime = dans, n'okpuru = sous (na = à + elu haut / ime intérieur / okpuru dessous)."),
    put(W_+'q8', "Tinye akwa n'elu tebụl.", 'eggs', 'shelf', 'woman', [('eggs', 'bench'), ('oil', 'shelf'), ('eggs', 'basket')],
        'Eggs on the table: "n\'elu tebụl".', 'Les œufs sur la table : « n\'elu tebụl ».'),
    ty(W_+'q9', 'Type "basket" in Igbo', 'Écris « panier » en igbo', 'nkata'),
    put(W_+'q10', "Tinye mmanụ n'ime nkata, biko.", 'oil', 'basket', 'ugo', [('oil', 'bench'), ('soap', 'basket'), ('oil', 'shelf')],
        'The oil goes IN the basket.', "L'huile va DANS le panier."),
    m(W_+'q11', 'What is "nkata"?', 'Que veut dire « nkata » ?', 'basket', ['basket', 'table', 'cup', 'soap'], ['panier', 'table', 'tasse', 'savon']),
    put(W_+'q12', "Tinye shuga n'okpuru oche.", 'sugar', 'bench', 'elder', [('sugar', 'shelf'), ('sugar', 'basket'), ('bread', 'bench')],
        'Sugar under the bench: "n\'okpuru oche".', 'Le sucre sous le banc : « n\'okpuru oche ».'),
    m(W_+'q13', 'What does "Ọ dị n\'ime nkata" mean?', 'Que veut dire « Ọ dị n\'ime nkata » ?', 'It is in the basket',
      ['It is in the basket', 'It is on the table', 'It is under the bench', 'Put it in the basket'],
      ['Il est dans le panier', 'Il est sur la table', 'Il est sous le banc', 'Mets-le dans le panier'],
      ex='"Ọ dị" = it is (somewhere). "Tinye" would be: put it.', exf='« Ọ dị » = il est (quelque part). « Tinye » serait : mets-le.'),
    put(W_+'q14', "Tinye ncha n'ime nkata.", 'soap', 'basket', 'woman', [('soap', 'shelf'), ('eggs', 'basket'), ('soap', 'bench')],
        'Soap in the basket this time.', 'Le savon dans le panier cette fois.'),
    ty(W_+'q15', 'Type "on top of" in Igbo', 'Écris « sur » en igbo', "n'elu", accept=['nelu', 'n elu', "n’elu"]),
    put(W_+'q16', "Tinye achịcha n'elu tebụl.", 'bread', 'shelf', 'ugo', [('bread', 'basket'), ('rice', 'shelf'), ('bread', 'bench')],
        'Bread on the table.', 'Le pain sur la table.'),
    m(W_+'q17', 'What is "oche"?', 'Que veut dire « oche » ?', 'seat, chair', ['seat, chair', 'table', 'basket', 'door'], ['siège, chaise', 'table', 'panier', 'porte']),
    put(W_+'q18', "Tinye akwa n'okpuru oche, nwa m.", 'eggs', 'bench', 'elder', [('eggs', 'shelf'), ('eggs', 'basket'), ('sugar', 'bench')],
        'Under the bench, where nobody will knock the eggs over.', 'Sous le banc, où personne ne fera tomber les œufs.'),
    m(W_+'q19', 'What is "tebụl"?', 'Que veut dire « tebụl » ?', 'table', ['table', 'seat, chair', 'shelf', 'basket'], ['table', 'siège, chaise', 'étagère', 'panier'],
      ex='"Tebụl" comes from English "table".', exf='« Tebụl » vient de l\'anglais « table ».'),
    put(W_+'q20', "Tinye osikapa n'ime nkata. Daalụ!", 'rice', 'basket', 'woman', [('rice', 'shelf'), ('rice', 'bench'), ('oil', 'basket')],
        'The shop is tidy. Daalụ!', 'La boutique est rangée. Daalụ !'),
]

# ── Lesson 6: Enweghị m, saying no ─────────────────────────────────────────────────────────────────────
N = 'ig-s4f-'
L6 = [
    m(N+'q1', 'What does "Enweghị m" mean?', 'Que veut dire « Enweghị m » ?', "I don't have", ["I don't have", 'I have', 'I want', "I don't want"],
      ["Je n'ai pas", "J'ai", 'Je veux', 'Je ne veux pas'], ex='"Enwere m" = I have; add -ghị: "enweghị m" = I don\'t have.',
      exf='« Enwere m » = j\'ai ; avec -ghị : « enweghị m » = je n\'ai pas.'),
    m(N+'q2', 'What does "Achọghị m" mean?', 'Que veut dire « Achọghị m » ?', "I don't want", ["I don't want", 'I want', "I don't have", 'Give me'],
      ['Je ne veux pas', 'Je veux', "Je n'ai pas", 'Donne-moi'], ex='"Achọrọ m" = I want; "achọghị m" = I don\'t want.',
      exf='« Achọrọ m » = je veux ; « achọghị m » = je ne veux pas.'),
    shop(N+'q3', 'Achọghị m ncha. Nye m achịcha.', 'bread', 'ugo', ['soap', 'eggs', 'oil'],
         'Listen to the end: NOT the soap ("achọghị m ncha"), the bread.', 'Écoute jusqu\'au bout : PAS le savon (« achọghị m ncha »), le pain.'),
    m(N+'q4', 'Adaeze wants oil, but the shop has none. What do you say?', "Adaeze veut de l'huile, mais il n'y en a plus. Que dis-tu ?",
      'Enweghị m mmanụ.', ['Enweghị m mmanụ.', 'Enwere m mmanụ.', 'Achọrọ m mmanụ.', 'Nye m mmanụ.']),
    shop(N+'q5', 'Achọghị m iko oji. Nye m iko uhie.', 'cup_red', 'woman', ['cup_black', 'cup_white', 'cup_yellow'],
         'Not black (oji): red (uhie).', 'Pas noir (oji) : rouge (uhie).'),
    m(N+'q6', 'What does "Ọ dịghị" mean?', 'Que veut dire « Ọ dịghị » ?', "There isn't any", ["There isn't any", 'It is good', 'It is here', 'There is a lot'],
      ["Il n'y en a pas", "C'est bien", "C'est ici", "Il y en a beaucoup"], ex='"Ọ dị" = it is (there); "ọ dịghị" = it isn\'t / there is none.',
      exf='« Ọ dị » = il y en a ; « ọ dịghị » = il n\'y en a pas.'),
    shop(N+'q7', 'Achọghị m osikapa. Achọrọ m akwa.', 'eggs', 'elder', ['rice', 'bread', 'sugar'],
         'Not rice: eggs.', 'Pas de riz : des œufs.'),
    ty(N+'q8', 'Type "I don\'t want" in Igbo', 'Écris « Je ne veux pas » en igbo', 'Achọghị m', accept=['Achoghi m']),
    m(N+'q9', 'Which one means "I want"?', 'Lequel veut dire « je veux » ?', 'Achọrọ m', ['Achọrọ m', 'Achọghị m', 'Enweghị m', 'Enwere m'],
      ex='-ghị makes it "not": achọrọ m (I want), achọghị m (I don\'t want).', exf='-ghị donne la négation : achọrọ m (je veux), achọghị m (je ne veux pas).'),
    shop(N+'q10', 'Mba, achọghị m shuga. Nye m mmanụ.', 'oil', 'ugo', ['sugar', 'soap', 'rice'],
         '"Mba" = no. Not sugar: oil.', '« Mba » = non. Pas de sucre : de l\'huile.'),
    m(N+'q11', 'What does "Mba" mean?', 'Que veut dire « Mba » ?', 'No', ['No', 'Yes', 'Please', 'Thank you'], ['Non', 'Oui', "S'il te plaît", 'Merci']),
    m(N+'q12', 'How do you say "I don\'t have money"?', 'Comment dit-on « Je n\'ai pas d\'argent » ?', 'Enweghị m ego',
      ['Enweghị m ego', 'Enwere m ego', 'Achọrọ m ego', 'Nye m ego']),
    shop(N+'q13', 'Achọghị m achịcha. Nye m osikapa.', 'rice', 'woman', ['bread', 'eggs', 'oil'],
         'Not bread: rice.', 'Pas de pain : du riz.'),
    ty(N+'q14', 'Type "I don\'t have" in Igbo', 'Écris « Je n\'ai pas » en igbo', 'Enweghị m', accept=['Enweghi m']),
    shop(N+'q15', 'Achọghị m iko ọcha. Weta iko edo.', 'cup_yellow', 'elder', ['cup_white', 'cup_red', 'cup_black'],
         'Not white: yellow.', 'Pas blanc : jaune.'),
    m(N+'q16', 'What does "Ee" mean?', 'Que veut dire « Ee » ?', 'Yes', ['Yes', 'No', 'Sorry', 'Welcome'], ['Oui', 'Non', 'Désolé', 'Bienvenue']),
    m(N+'q17', 'Ugo asks if you have bread. You do. What do you say?', "Ugo demande si tu as du pain. Tu en as. Que dis-tu ?", 'Ee, enwere m achịcha.',
      ['Ee, enwere m achịcha.', 'Mba, enweghị m achịcha.', 'Achọghị m achịcha.', 'Nye m achịcha.'], talk=talk('ugo', 'Ị nwere achịcha?')),
    shop(N+'q18', 'Achọghị m akwa. Nye m ncha.', 'soap', 'ugo', ['eggs', 'sugar', 'bread'],
         'Not eggs: soap.', 'Pas d\'œufs : du savon.'),
    m(N+'q19', 'Which sentence says NO?', 'Quelle phrase dit NON ?', 'Achọghị m ncha.', ['Achọghị m ncha.', 'Achọrọ m ncha.', 'Nye m ncha.', 'Were ncha.']),
    shop(N+'q20', 'Mba, achọghị m mmanụ. Nye m iko uhie.', 'cup_red', 'woman', ['cup_yellow', 'oil', 'cup_white'],
         'Not oil: the red cup. Good listening!', 'Pas d\'huile : la tasse rouge. Bonne écoute !'),
]


def renumber(ex, prefix):
    out = []
    for k, e in enumerate(ex, 1):
        e = json.loads(json.dumps(e)); e['id'] = f'{prefix}{k}'; out.append(e)
    return out


rng = random.Random(410)
plain = lambda L: [e for e in L if 'talk' not in e and 'act' not in e]
acts = lambda L: [e for e in L if 'act' in e]
# Lesson 5: revision chest: 4 plain + 1 scene step from each of lessons 1-4
R = renumber(sum((rng.sample(plain(L), 4) + rng.sample(acts(L), 1) for L in (L1, L2, L3, L4)), []), 'ig-s4r-q')
rng.shuffle(R)
# Lesson 7: the shop test (boss): Adaeze opens, scene steps + 16 from the stage, the title at the end
mix = sum((rng.sample(plain(L), 3) for L in (L1, L2, L3, L4)), []) + rng.sample(plain(L6), 4)
rng.shuffle(mix)
BOSS = [
    m('ig-s4t-q1', 'Emeka is back and Adaeze tests you. What does she say?', "Emeka est revenu et Adaeze te teste. Que dit-elle ?",
      'Market test day!', ['Market test day!', 'The shop is closed!', 'Go home!', 'Bring the food!'],
      ['Jour d\'examen du marché !', 'La boutique est fermée !', 'Rentre chez toi !', 'Apporte la nourriture !'],
      ex='"Ụbọchị" = day, "ule" = test, "ahịa" = market.', exf='« Ụbọchị » = jour, « ule » = examen, « ahịa » = marché.',
      talk=talk('ada', 'Ụbọchị ule ahịa!', True)),
    shop('ig-s4t-q2', 'Achọghị m ncha. Nye m iko oji.', 'cup_black', 'woman', ['soap', 'cup_white', 'cup_red'],
         'Not soap: the black cup.', 'Pas de savon : la tasse noire.'),
    *renumber(mix, 'ig-s4t-m'),
    pay('ig-s4t-q19', 'Ọ bụ naịra iri ise.', 50, 'ugo', '"Iri ise" = 50: five notes.', '« Iri ise » = 50 : cinq billets.'),
    m('ig-s4t-q20', 'You passed! What does Adaeze tell you?', 'Tu as réussi ! Que te dit Adaeze ?', 'You are a good trader!',
      ['You are a good trader!', 'You are a visitor!', 'You are late!', 'You are tired!'],
      ['Tu es un bon commerçant !', 'Tu es un visiteur !', 'Tu es en retard !', 'Tu es fatigué !'],
      ex='"Onye ahịa" = trader (person of the market). Your new title: Onye Ahịa!', exf='« Onye ahịa » = commerçant (personne du marché). Ton nouveau titre : Onye Ahịa !',
      talk=talk('ada', 'Ị bụ ezigbo onye ahịa!', True)),
]


def lesson(i, num, title, titleFr, ex):
    body = json.dumps({'id': i, 'stageId': 'igbo-stage-4', 'lessonNumber': num, 'type': 'vocabulary', 'title': title,
                       'titleFr': titleFr, 'xpReward': 15, 'exercises': ex}, ensure_ascii=False, indent=2)
    return '\n'.join('  ' + l for l in body.split('\n')) + ','


def main():
    for L in (L1, L2, L3, L4, R, L6, BOSS):
        assert len(L) == 20, len(L)
    block = '\n'.join([START,
        lesson('ig-s4-1', 22, 'Ụlọ ahịa: the corner shop', 'Ụlọ ahịa : la boutique du coin', L1),
        lesson('ig-s4-2', 23, 'Agba: colours', 'Agba : les couleurs', L2),
        lesson('ig-s4-3', 24, 'Ego ole? Prices', 'Ego ole ? Les prix', L3),
        lesson('ig-s4-4', 25, "N'elu, n'ime, n'okpuru: where things go", "N'elu, n'ime, n'okpuru : où vont les choses", L4),
        lesson('ig-s4-5', 26, 'Revision 4: the shop chest', 'Révision 4 : le coffre de la boutique', R),
        lesson('ig-s4-6', 27, 'Enweghị m: saying no', 'Enweghị m : dire non', L6),
        lesson('ig-s4-7', 28, 'Ule ahịa: the shop test', 'Ule ahịa : l\'examen de la boutique', BOSS), END])
    s = open(TS, encoding='utf-8', newline='').read()
    crlf = '\r\n' in s
    s = s.replace('\r\n', '\n')
    if START in s:
        s = s[:s.index(START)] + block + s[s.index(END) + len(END):]
    else:
        i = s.index(AFTER) + len(AFTER)
        s = s[:i] + '\n' + block + s[i:]
    if crlf: s = s.replace('\n', '\r\n')
    open(TS, 'w', encoding='utf-8', newline='').write(s)
    print('ok')


if __name__ == '__main__':
    main()
