"""Igbo stage 3, lesson 1 "Ụlọ akwụkwọ: at school" (12/08, user: "if school: point at the chalk board, erase the
chalk board, stand up, sit, take your bag; animate the user's char walking to the bag").
Most steps are ACT scenes: the teacher says a classroom command and the learner's OWN character does it when they
tap the right thing (ActScene.tsx, art/blender/igbo_school.py). Written between the markers below (after stage 2).
Re-run:  python art/lessons/igbo_stage3.py      Native review needed for every Igbo line."""
import importlib.util, json
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('s2', HERE / 'igbo_stage2.py')
s2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(s2)
m, ty, TS, talk = s2.m, s2.ty, s2.TS, s2.talk
import random
START, END = '  // >>> stage-3 lessons (art/lessons/igbo_stage3.py)', '  // <<< stage-3 lessons'
AFTER = s2.END

ACT = {   # must match SCHOOL_ACTIONS in src/features/lessons/ActScene.tsx
    'sit': ('Sit down', 'Assieds-toi'), 'stand': ('Stand up', 'Lève-toi'), 'bag': ('Take your bag', 'Prends ton sac'),
    'point': ('Point at the board', 'Montre le tableau'), 'erase': ('Wipe the board', 'Efface le tableau'),
    'write': ('Write your name on the board', 'Écris ton nom au tableau'), 'book': ('Open your book', 'Ouvre ton livre'),
}
ORDER = list(ACT)


def act(i, line, goal, ex, exf, seated=True, board='writing', book='closed'):
    """The teacher says `line`; the learner taps what it asks and their character does it."""
    others = [k for k in ORDER if k != goal]
    pick = [goal] + [others[(ORDER.index(goal) * 2 + j * 3) % len(others)] for j in range(3)]
    pick = list(dict.fromkeys(pick))
    while len(pick) < 4:
        pick.append(next(k for k in others if k not in pick))
    opts = [ACT[k][0] for k in sorted(pick, key=ORDER.index)]
    optsf = [ACT[k][1] for k in sorted(pick, key=ORDER.index)]
    start = {}
    if not seated: start['seated'] = False
    if board != 'writing': start['board'] = board
    if book != 'closed': start['book'] = book
    a = {'scene': 'school', 'line': line}
    if start: a['start'] = start
    return m(i, f'Do what the teacher says: "{line}"', f"Fais ce que dit l'enseignante : « {line} »", ACT[goal][0], opts, optsf, ACT[goal][1], ex, exf, act=a)


P = 'ig-s3a-'
L1 = [
    act(P+'q1', 'Bilie!', 'stand', 'Class starts with "Bilie!" = get up. Tap yourself to stand.',
        'La classe commence par « Bilie ! » = lève-toi. Touche-toi pour te lever.'),
    act(P+'q2', 'Nọdụ ala.', 'sit', '"Nọdụ ala" = sit down (nọdụ = sit, ala = ground). Tap your bench.',
        '« Nọdụ ala » = assieds-toi (nọdụ = s\'asseoir, ala = sol). Touche ton banc.', seated=False),
    m(P+'q3', 'What is "akpa"?', 'Que veut dire « akpa » ?', 'bag', ['bag', 'book', 'board', 'chalk'], ['sac', 'livre', 'tableau', 'craie']),
    act(P+'q4', 'Were akpa gị.', 'bag', '"Were" = take, "akpa" = bag, "gị" = your.', '« Were » = prends, « akpa » = sac, « gị » = ton.'),
    m(P+'q5', 'What is "bọọdụ"?', 'Que veut dire « bọọdụ » ?', 'the board', ['the board', 'the door', 'the desk', 'the bag'],
      ['le tableau', 'la porte', 'le bureau', 'le sac'], ex='"Bọọdụ" comes from English "board".', exf='« Bọọdụ » vient de l\'anglais « board ».'),
    act(P+'q6', 'Tụọ aka na bọọdụ.', 'point', '"Tụọ aka" = point (show with your hand), "na" = at / on.',
        '« Tụọ aka » = montrer du doigt, « na » = à / sur.'),
    m(P+'q7', 'What does "hichaa" mean?', 'Que veut dire « hichaa » ?', 'wipe', ['wipe', 'write', 'point', 'open'],
      ['essuyer', 'écrire', 'montrer', 'ouvrir']),
    act(P+'q8', 'Hichaa bọọdụ.', 'erase', '"Hichaa" = wipe. Fetch the duster from the table.',
        '« Hichaa » = essuie. Va chercher la brosse sur la table.'),
    ty(P+'q9', 'Type "bag" in Igbo', 'Écris « sac » en igbo', 'akpa'),
    act(P+'q10', 'Meghee akwụkwọ gị.', 'book', '"Meghee" = open (like the door at home), "akwụkwọ" = book.',
        '« Meghee » = ouvre (comme la porte à la maison), « akwụkwọ » = livre.'),
    m(P+'q11', 'What is "akwụkwọ"?', 'Que veut dire « akwụkwọ » ?', 'book', ['book', 'bag', 'chalk', 'teacher'],
      ['livre', 'sac', 'craie', 'enseignant'], ex='Ụlọ akwụkwọ (school) = "house of books".', exf='Ụlọ akwụkwọ (école) = « maison des livres ».'),
    act(P+'q12', 'Dee aha gị na bọọdụ.', 'write', '"Dee" = write, "aha gị" = your name. Take the chalk first.',
        '« Dee » = écris, « aha gị » = ton nom. Prends d\'abord la craie.', board='clean'),
    m(P+'q13', 'What does "dee" mean?', 'Que veut dire « dee » ?', 'write', ['write', 'wipe', 'sit', 'take'],
      ['écrire', 'essuyer', "s'asseoir", 'prendre']),
    act(P+'q14', 'Bilie! Were akpa gị.', 'bag', 'Two commands: get up, then take your bag.', 'Deux ordres : lève-toi, puis prends ton sac.'),
    ty(P+'q15', 'Type "Sit down" in Igbo', 'Écris « Assieds-toi » en igbo', 'Nọdụ ala'),
    m(P+'q16', 'What is "nzu"?', 'Que veut dire « nzu » ?', 'chalk', ['chalk', 'bag', 'book', 'board'], ['craie', 'sac', 'livre', 'tableau'],
      ex='"Nzu" is white chalk. It is also the white clay elders use to bless.', exf='« Nzu » est la craie blanche, aussi l\'argile blanche des bénédictions.'),
    act(P+'q17', 'Were nzu, dee aha gị.', 'write', '"Were nzu" = take the chalk, "dee aha gị" = write your name.',
        '« Were nzu » = prends la craie, « dee aha gị » = écris ton nom.', seated=False, board='clean'),
    m(P+'q18', 'Who is "onye nkụzi"?', 'Qui est « onye nkụzi » ?', 'the teacher', ['the teacher', 'the pupil', 'the elder', 'the trader'],
      ["l'enseignant", "l'élève", "l'ancien", 'le commerçant'], ex='"onye" = person, "nkụzi" = teaching: the person who teaches.',
      exf='« onye » = personne, « nkụzi » = enseignement : la personne qui enseigne.'),
    act(P+'q19', 'Hichaa bọọdụ, biko.', 'erase', '"Biko" makes it polite: wipe the board, please.', '« Biko » rend poli : efface le tableau, s\'il te plaît.', seated=False),
    act(P+'q20', 'Ka ọ dị! Were akpa gị, laa n\'ụlọ.', 'bag', 'School is over: "laa n\'ụlọ" = go home. Take your bag!',
        "L'école est finie : « laa n'ụlọ » = rentre à la maison. Prends ton sac !"),
]


# ── Lesson 2: Ahịa nri, at the food stall (12/08, user: "now add the food stall act scene") ─────────────
# You help at a market food stall (ActStage.tsx scene 'food', art/blender/igbo_foodstall.py): a customer asks for
# something and your character hands it over, or takes their money. Labels must match FOOD_ACTIONS.
ACT_FOOD = {
    'corn': ('Give the corn', 'Donne le maïs'), 'pepper': ('Give the pepper', 'Donne le piment'),
    'plantain': ('Give the plantain', 'Donne la banane plantain'), 'pear': ('Give the ube', "Donne l'ube"),
    'yam': ('Give the yam', "Donne l'igname"), 'money': ('Take the money', "Prends l'argent"),
}
WHO = {'woman': 'Adaeze', 'ugo': 'Ugo', 'elder': 'Ichie Nnamdi'}


def sell(i, line, goal, npc, others, ex, exf):
    """A customer (`npc`) says `line` at the stall; the learner taps what they ask for."""
    keys = sorted([goal] + others, key=list(ACT_FOOD).index)
    assert len(set(keys)) == 4, i
    a = {'scene': 'food', 'line': line, 'npc': npc}
    if goal == 'money':
        a['start'] = {'held': ['money']}
    who = WHO[npc]
    return m(i, f'Do what {who} asks: "{line}"', f'Fais ce que demande {who} : « {line} »', ACT_FOOD[goal][0],
             [ACT_FOOD[k][0] for k in keys], [ACT_FOOD[k][1] for k in keys], ACT_FOOD[goal][1], ex, exf, act=a)


F = 'ig-s3b-'
L2 = [
    sell(F+'q1', 'Ndewo! Biko, nye m ọka.', 'corn', 'woman', ['pepper', 'yam', 'pear'],
         'You are helping at the stall. "Nye m" = give me, "ọka" = corn. Tap the corn.',
         'Tu aides à l\'étal. « Nye m » = donne-moi, « ọka » = maïs. Touche le maïs.'),
    m(F+'q2', 'What is "ọka"?', 'Que veut dire « ọka » ?', 'corn', ['corn', 'pepper', 'yam', 'money'], ['maïs', 'piment', 'igname', 'argent']),
    sell(F+'q3', 'Biko, nye m ose.', 'pepper', 'ugo', ['corn', 'plantain', 'pear'],
         '"Ose" = pepper: the hot red one.', '« Ose » = piment : le rouge qui pique.'),
    m(F+'q4', 'What is "ose"?', 'Que veut dire « ose » ?', 'pepper', ['pepper', 'corn', 'plantain', 'yam'], ['piment', 'maïs', 'banane plantain', 'igname']),
    sell(F+'q5', 'Were ego.', 'money', 'woman', ['corn', 'pepper', 'yam'],
         '"Were" = take, "ego" = money. Adaeze is paying you: take it from her hand.',
         '« Were » = prends, « ego » = argent. Adaeze te paie : prends-le dans sa main.'),
    m(F+'q6', 'What is "ego"?', 'Que veut dire « ego » ?', 'money', ['money', 'food', 'market', 'corn'], ['argent', 'nourriture', 'marché', 'maïs'],
      ex='"Ego" = money. The cowries you earn in this game are called ego too!', exf='« Ego » = argent. Les cauris que tu gagnes dans ce jeu s\'appellent aussi ego !'),
    ty(F+'q7', 'Type "corn" in Igbo', 'Écris « maïs » en igbo', 'ọka', accept=['oka']),
    sell(F+'q8', 'Biko, nye m ọgede.', 'plantain', 'elder', ['corn', 'yam', 'pepper'],
         '"Ọgede" = plantain (and banana).', '« Ọgede » = banane plantain (et banane).'),
    m(F+'q9', 'What is "ọgede"?', 'Que veut dire « ọgede » ?', 'plantain', ['plantain', 'pepper', 'yam', 'money'],
      ['banane plantain', 'piment', 'igname', 'argent']),
    sell(F+'q10', 'Achọrọ m ube.', 'pear', 'ugo', ['plantain', 'corn', 'yam'],
         '"Achọrọ m" = I want. "Ube" is the purple African pear: Igbo people love it with roasted corn (ube na ọka).',
         '« Achọrọ m » = je veux. « Ube » est la poire africaine violette : on l\'adore avec du maïs grillé (ube na ọka).'),
    m(F+'q11', 'What does "Achọrọ m" mean?', 'Que veut dire « Achọrọ m » ?', 'I want', ['I want', 'give', 'take', 'come'],
      ['Je veux', 'donner', 'prends', 'viens']),
    sell(F+'q12', 'Achọrọ m ji.', 'yam', 'woman', ['pear', 'plantain', 'pepper'],
         '"Achọrọ m ji" = I want yam.', '« Achọrọ m ji » = je veux de l\'igname.'),
    ty(F+'q13', 'Type "Give me" in Igbo', 'Écris « Donne-moi » en igbo', 'Nye m'),
    sell(F+'q14', 'Were ego, nwa m.', 'money', 'elder', ['pear', 'corn', 'plantain'],
         'The elder pays: "were ego" = take the money, "nwa m" = my child.', "L'ancien paie : « were ego » = prends l'argent, « nwa m » = mon enfant."),
    m(F+'q15', 'The customer says "Daalụ!" What do you answer?', 'Le client dit « Daalụ ! ». Que réponds-tu ?', 'Ọ dị mma',
      ['Ọ dị mma', 'Ndo', 'Bilie', 'Gaa'], ex='"Ọ dị mma" = it\'s fine / you\'re welcome.', exf='« Ọ dị mma » = c\'est bien / de rien.'),
    sell(F+'q16', 'Nye m ose, biko.', 'pepper', 'elder', ['yam', 'pear', 'corn'],
         '"Biko" can come at the end too: give me pepper, please.', '« Biko » peut aussi venir à la fin : donne-moi du piment, s\'il te plaît.'),
    m(F+'q17', 'What is "ahịa"?', 'Que veut dire « ahịa » ?', 'market', ['market', 'school', 'yam', 'money'], ['marché', 'école', 'igname', 'argent']),
    ty(F+'q18', 'Type "money" in Igbo', 'Écris « argent » en igbo', 'ego'),
    sell(F+'q19', 'Biko, nye m ube.', 'pear', 'woman', ['corn', 'yam', 'plantain'],
         '"Ube" = African pear.', '« Ube » = poire africaine.'),
    sell(F+'q20', 'Daalụ, nwa m! Were ego.', 'money', 'ugo', ['corn', 'pepper', 'pear'],
         'Last customer: "Daalụ" = thank you, "were ego" = take the money. Good work at the stall!',
         'Dernier client : « Daalụ » = merci, « were ego » = prends l\'argent. Bon travail à l\'étal !'),
]


# ── Lesson 3: Usekwu, in the kitchen (12/08, user: "ok now add the kitchen act scene") ────────────────────────
# Nne's kitchen (ActStage.tsx scene 'kitchen', art/blender/igbo_kitchen.py): the cook asks you to bring things to
# the fire, then hands you the food: take it and sit down to eat. Labels must match KITCHEN_ACTIONS.
ACT_KITCHEN = {
    'wood': ('Bring the firewood', 'Apporte le bois'), 'salt': ('Bring the salt', 'Apporte le sel'),
    'pepper': ('Bring the pepper', 'Apporte le piment'), 'water': ('Bring water', "Apporte de l'eau"),
    'plate': ('Bring the plates', 'Apporte les assiettes'), 'food': ('Bring the food', 'Apporte la nourriture'),
    'eat': ('Take the food and sit', 'Prends la nourriture et assieds-toi'), 'sit': ('Sit down', 'Assieds-toi'),
    'stand': ('Stand up', 'Lève-toi'),
}


def cook(i, line, goal, npc, others, ex, exf, seated=False, held=None):
    """Someone (`npc`) in the kitchen says `line`; the learner taps what to do."""
    keys = sorted([goal] + others, key=list(ACT_KITCHEN).index)
    assert len(set(keys)) == 4, i
    a = {'scene': 'kitchen', 'line': line, 'npc': npc}
    st = {}
    if seated: st['seated'] = True
    if held: st['held'] = held
    if st: a['start'] = st
    who = WHO[npc]
    return m(i, f'Do what {who} asks: "{line}"', f'Fais ce que demande {who} : « {line} »', ACT_KITCHEN[goal][0],
             [ACT_KITCHEN[k][0] for k in keys], [ACT_KITCHEN[k][1] for k in keys], ACT_KITCHEN[goal][1], ex, exf, act=a)


K = 'ig-s3c-'
L3 = [
    cook(K+'q1', 'Nnọọ! Biko, weta nkụ.', 'wood', 'woman', ['salt', 'plate', 'sit'],
         'Adaeze is cooking in the usekwu (kitchen). "Weta" = bring, "nkụ" = firewood: the fire needs it.',
         "Adaeze cuisine dans l'usekwu (la cuisine). « Weta » = apporte, « nkụ » = bois : le feu en a besoin."),
    m(K+'q2', 'What is "nkụ"?', 'Que veut dire « nkụ » ?', 'firewood', ['firewood', 'salt', 'food', 'water'], ['bois de chauffe', 'sel', 'nourriture', 'eau']),
    cook(K+'q3', 'Weta nnu.', 'salt', 'woman', ['pepper', 'wood', 'plate'],
         '"Nnu" = salt: the white bowl on the shelf.', '« Nnu » = sel : le bol blanc sur l\'étagère.'),
    m(K+'q4', 'What is "nnu"?', 'Que veut dire « nnu » ?', 'salt', ['salt', 'pepper', 'firewood', 'soup'], ['sel', 'piment', 'bois de chauffe', 'soupe']),
    cook(K+'q5', 'Weta ose, biko.', 'pepper', 'woman', ['salt', 'water', 'wood'],
         'You know "ose" from the market: pepper. Ofe needs it!', 'Tu connais « ose » du marché : piment. L\'ofe en a besoin !'),
    ty(K+'q6', 'Type "salt" in Igbo', 'Écris « sel » en igbo', 'nnu'),
    cook(K+'q7', 'Biko, weta mmiri.', 'water', 'ugo', ['plate', 'pepper', 'salt'],
         'Ugo is thirsty: "mmiri" = water, in the calabash cup by the pot.', 'Ugo a soif : « mmiri » = eau, dans la calebasse près du canari.'),
    m(K+'q8', 'What is "efere"?', 'Que veut dire « efere » ?', 'plate', ['plate', 'pot', 'food', 'soup'], ['assiette', 'pot', 'nourriture', 'soupe']),
    cook(K+'q9', 'Weta efere.', 'plate', 'woman', ['food', 'wood', 'water'],
         '"Efere" = plate: the stack on the little table.', '« Efere » = assiette : la pile sur la petite table.'),
    m(K+'q10', 'What does "Weta" mean?', 'Que veut dire « Weta » ?', 'bring', ['bring', 'take', 'eat', 'come'], ['apporte', 'prends', 'mange', 'viens']),
    cook(K+'q11', 'Ofe dị mma. Weta nri.', 'food', 'woman', ['plate', 'pepper', 'salt'],
         '"Ofe" = soup, "nri" = food. "Ofe dị mma" = the soup is good. Bring the food tray to her.',
         '« Ofe » = soupe, « nri » = nourriture. « Ofe dị mma » = la soupe est bonne. Apporte-lui le plateau.'),
    m(K+'q12', 'What is "nri"?', 'Que veut dire « nri » ?', 'food', ['food', 'water', 'firewood', 'plate'], ['nourriture', 'eau', 'bois de chauffe', 'assiette']),
    cook(K+'q13', 'Nọdụ ala.', 'sit', 'woman', ['stand', 'wood', 'plate'],
         '"Nọdụ ala" = sit down: your stool by the mortar.', '« Nọdụ ala » = assieds-toi : ton tabouret près du mortier.'),
    cook(K+'q14', 'Bilie! Weta nkụ.', 'wood', 'woman', ['stand', 'salt', 'pepper'],
         'Two in one: get up and bring the firewood. Tap the wood: you stand up on the way.',
         'Deux en un : lève-toi et apporte le bois. Touche le bois : tu te lèves en chemin.', seated=True),
    ty(K+'q15', 'Type "Bring" in Igbo', 'Écris « Apporte » en igbo', 'Weta'),
    cook(K+'q16', 'Weta nnu, biko.', 'salt', 'ugo', ['pepper', 'water', 'food'],
         'Ugo wants salt on his food: "nnu".', 'Ugo veut du sel : « nnu ».'),
    m(K+'q17', 'What is "ofe"?', 'Que veut dire « ofe » ?', 'soup', ['soup', 'salt', 'plate', 'firewood'], ['soupe', 'sel', 'assiette', 'bois de chauffe'],
      ex='"Ofe" = soup. Ofe onugbu (bitter-leaf soup) is a famous Igbo soup, eaten with fufu.',
      exf='« Ofe » = soupe. L\'ofe onugbu (soupe aux feuilles amères) est une soupe igbo célèbre, mangée avec du foufou.'),
    cook(K+'q18', 'Were nri, rie!', 'eat', 'woman', ['plate', 'stand', 'water'],
         '"Were" = take, "nri" = food, "rie" = eat. Take the tray from her and sit down to eat. Rie nke ọma!',
         '« Were » = prends, « nri » = nourriture, « rie » = mange. Prends le plateau et assieds-toi pour manger.', held=['food']),
    m(K+'q19', 'What does "rie" mean?', 'Que veut dire « rie » ?', 'eat', ['eat', 'bring', 'take', 'sit'], ['mange', 'apporte', 'prends', 'assieds-toi']),
    cook(K+'q20', 'Weta efere, nwa m.', 'plate', 'elder', ['wood', 'salt', 'water'],
         'Ichie Nnamdi has come to eat too: bring him a plate. "Nwa m" = my child.',
         "Ichie Nnamdi vient manger aussi : apporte-lui une assiette. « Nwa m » = mon enfant."),
]


# ── Lesson 4: Ọnụ ọgụgụ, counting 1-10 (12/09, "complete the Igbo lessons") ─────────────────────────────────
# COUNTING act steps (ActStage `act.count`): a customer asks for N things; every tap on that thing hands one more
# over (the counter says the number in Igbo), then "Give N" answers. correctAnswer = the number as digits.
NUM = ['otu', 'abụọ', 'atọ', 'anọ', 'ise', 'isii', 'asaa', 'asatọ', 'itoolu', 'iri']
NUM_EN = ['one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten']
NUM_FR = ['un', 'deux', 'trois', 'quatre', 'cinq', 'six', 'sept', 'huit', 'neuf', 'dix']
WHO['obinna'] = 'Obinna'


def count(i, line, n, npc, prop, ex, exf, scene='food'):
    """`npc` says `line` asking for `n` of `prop`; the learner hands them over one by one, then gives."""
    lo = max(1, min(n - 1, 7))
    opts = [str(k) for k in range(lo, lo + 4)]
    assert str(n) in opts, i
    a = {'scene': scene, 'line': line, 'npc': npc, 'count': prop}
    who = WHO[npc]
    return m(i, f'{who} asks: "{line}" Give the right number.', f'{who} demande : « {line} » Donne le bon nombre.',
             str(n), opts, opts, str(n), ex, exf, act=a)


def num_q(i, k, others):
    """What is <number word>?"""
    opts = [NUM_EN[k]] + [NUM_EN[o] for o in others]
    optsf = [NUM_FR[k]] + [NUM_FR[o] for o in others]
    return m(i, f'What is "{NUM[k]}"?', f'Que veut dire « {NUM[k]} » ?', NUM_EN[k], opts, optsf, NUM_FR[k])


N = 'ig-s3d-'
L4 = [
    num_q(N+'q1', 0, [1, 2, 9]),
    count(N+'q2', 'Biko, nye m otu ji.', 1, 'woman', 'yam',
          '"Otu" = one. It comes BEFORE the thing: otu ji = one yam. Tap the yam once, then Give.',
          '« Otu » = un. Il vient AVANT la chose : otu ji = une igname. Touche l\'igname une fois, puis Donner.'),
    num_q(N+'q3', 1, [0, 2, 3]),
    count(N+'q4', 'Nye m ọka abụọ.', 2, 'ugo', 'corn',
          '"Abụọ" = two. Other numbers come AFTER the thing: ọka abụọ = two corn.',
          '« Abụọ » = deux. Les autres nombres viennent APRÈS la chose : ọka abụọ = deux maïs.'),
    num_q(N+'q5', 2, [1, 3, 4]),
    count(N+'q6', 'Nye m ọgede atọ, nwa m.', 3, 'elder', 'plantain',
          '"Atọ" = three: three plantains for the elder.', '« Atọ » = trois : trois bananes plantains pour l\'ancien.'),
    ty(N+'q7', 'Type "three" in Igbo', 'Écris « trois » en igbo', 'atọ', accept=['ato']),
    num_q(N+'q8', 3, [2, 4, 0]),
    count(N+'q9', 'Biko, nye m ose anọ.', 4, 'woman', 'pepper',
          '"Anọ" = four. Count the peppers as you hand them over: otu, abụọ, atọ, anọ.',
          '« Anọ » = quatre. Compte les piments en les donnant : otu, abụọ, atọ, anọ.'),
    m(N+'q10', 'What is "ise"?', 'Que veut dire « ise » ?', 'five', ['five', 'four', 'six', 'ten'], ['cinq', 'quatre', 'six', 'dix'],
      ex='"Ise" = five. After a prayer or the kola blessing, "Ise!" also means "so be it" (amen).',
      exf='« Ise » = cinq. Après une prière ou la bénédiction de la kola, « Ise ! » veut aussi dire « ainsi soit-il ».'),
    count(N+'q11', 'Achọrọ m ube ise.', 5, 'ugo', 'pear',
          '"Achọrọ m" = I want, "ise" = five: five ube.', '« Achọrọ m » = je veux, « ise » = cinq : cinq ube.'),
    m(N+'q12', 'Which number comes after "atọ"?', 'Quel nombre vient après « atọ » ?', 'anọ', ['anọ', 'abụọ', 'ise', 'otu'],
      ex='otu (1), abụọ (2), atọ (3), anọ (4), ise (5).', exf='otu (1), abụọ (2), atọ (3), anọ (4), ise (5).'),
    count(N+'q13', 'Weta efere abụọ.', 2, 'woman', 'plate',
          'In the kitchen now: "weta" = bring, "efere abụọ" = two plates.', 'À la cuisine : « weta » = apporte, « efere abụọ » = deux assiettes.', scene='kitchen'),
    ty(N+'q14', 'Type "five" in Igbo', 'Écris « cinq » en igbo', 'ise'),
    num_q(N+'q15', 5, [4, 6, 7]),
    m(N+'q16', 'What is "asatọ"?', 'Que veut dire « asatọ » ?', 'eight', ['eight', 'seven', 'three', 'nine'], ['huit', 'sept', 'trois', 'neuf'],
      ex='asaa (7), asatọ (8): asatọ ends like atọ (3).', exf='asaa (7), asatọ (8) : asatọ finit comme atọ (3).'),
    count(N+'q17', 'Nye m ọka isii.', 6, 'elder', 'corn',
          '"Isii" = six (two i\'s), not "ise" = five.', '« Isii » = six (deux i), pas « ise » = cinq.'),
    m(N+'q18', 'What is "iri"?', 'Que veut dire « iri » ?', 'ten', ['ten', 'nine', 'two', 'six'], ['dix', 'neuf', 'deux', 'six'],
      ex='itoolu (9), iri (10). Iri is also the start of bigger numbers: iri abụọ = twenty.',
      exf='itoolu (9), iri (10). Iri commence aussi les grands nombres : iri abụọ = vingt.'),
    m(N+'q19', 'What does "Ole?" mean?', 'Que veut dire « Ole ? » ?', 'How many?', ['How many?', 'Where?', 'Who?', 'Why?'],
      ['Combien ?', 'Où ?', 'Qui ?', 'Pourquoi ?'], ex='"Ole?" = how many / how much. At the market: "Ọ bụ ole?" = how much is it?',
      exf='« Ole ? » = combien. Au marché : « Ọ bụ ole ? » = ça coûte combien ?'),
    count(N+'q20', 'Biko, nye m ji asaa!', 7, 'ugo', 'yam',
          'Ugo is cooking for everyone: "asaa" = seven yams.', 'Ugo cuisine pour tout le monde : « asaa » = sept ignames.'),
]


# ── Lesson 6: Ezinụlọ, the family (12/09) ────────────────────────────────────────────────────────────────
Y = 'ig-s3f-'
L6 = [
    m(Y+'q1', 'Adaeze shows you a photo. What does she say?', 'Adaeze te montre une photo. Que dit-elle ?', 'This is my family',
      ['This is my family', 'This is my house', 'This is my school', 'This is my market'],
      ['Voici ma famille', 'Voici ma maison', 'Voici mon école', 'Voici mon marché'],
      ex='"Nke a" = this (one), "bụ" = is, "ezinụlọ m" = my family.', exf='« Nke a » = ceci, « bụ » = est, « ezinụlọ m » = ma famille.',
      talk=talk('ada', 'Nke a bụ ezinụlọ m.', True)),
    m(Y+'q2', 'What is "nne"?', 'Que veut dire « nne » ?', 'mother', ['mother', 'father', 'child', 'sister'], ['mère', 'père', 'enfant', 'sœur']),
    m(Y+'q3', 'What is "nna"?', 'Que veut dire « nna » ?', 'father', ['father', 'mother', 'brother', 'friend'], ['père', 'mère', 'frère', 'ami']),
    m(Y+'q4', 'Adaeze points at a woman. What does she say?', 'Adaeze montre une femme. Que dit-elle ?', 'This is my mother',
      ['This is my mother', 'This is my father', 'This is my child', 'This is my friend'],
      ['Voici ma mère', 'Voici mon père', 'Voici mon enfant', 'Voici mon amie'],
      ex='"Nne m" = my mother. My father = "nna m", my child = "nwa m", my friend = "enyi m".',
      exf='« Nne m » = ma mère. Mon père = « nna m », mon enfant = « nwa m », mon amie = « enyi m ».', talk=talk('ada', 'Nke a bụ nne m.')),
    ty(Y+'q5', 'Type "mother" in Igbo', 'Écris « mère » en igbo', 'nne'),
    m(Y+'q6', 'What is "nwanne"?', 'Que veut dire « nwanne » ?', 'brother or sister', ['brother or sister', 'grandmother', 'friend', 'father'],
      ['frère ou sœur', 'grand-mère', 'ami', 'père'], ex='"Nwanne" = a sibling, brother or sister. Literally "child of mother".',
      exf='« Nwanne » = un frère ou une sœur. Mot à mot « enfant de la mère ».'),
    m(Y+'q7', 'What is "nwanne nwoke"?', 'Que veut dire « nwanne nwoke » ?', 'brother', ['brother', 'sister', 'father', 'grandfather'],
      ['frère', 'sœur', 'père', 'grand-père'], ex='"Nwoke" = man: a male sibling.', exf='« Nwoke » = homme : un frère.'),
    m(Y+'q8', 'What is "nwanne nwanyị"?', 'Que veut dire « nwanne nwanyị » ?', 'sister', ['sister', 'brother', 'mother', 'grandmother'],
      ['sœur', 'frère', 'mère', 'grand-mère'], ex='"Nwanyị" = woman: a female sibling.', exf='« Nwanyị » = femme : une sœur.'),
    m(Y+'q9', 'Ugo tells you about his family. What does he say?', 'Ugo te parle de sa famille. Que dit-il ?', 'I have two sisters',
      ['I have two sisters', 'I have two brothers', 'I have three sisters', 'I have one sister'],
      ["J'ai deux sœurs", "J'ai deux frères", "J'ai trois sœurs", "J'ai une sœur"],
      ex='"Enwere m" = I have, "nwanne nwanyị" = sister, "abụọ" = two.', exf='« Enwere m » = j\'ai, « nwanne nwanyị » = sœur, « abụọ » = deux.',
      talk=talk('ugo', 'Enwere m nwanne nwanyị abụọ.', True)),
    m(Y+'q10', 'What is "nne nne"?', 'Que veut dire « nne nne » ?', 'grandmother', ['grandmother', 'mother', 'aunt', 'sister'],
      ['grand-mère', 'mère', 'tante', 'sœur'], ex='"Nne nne" = mother\'s mother (or father\'s mother): grandmother.',
      exf='« Nne nne » = la mère de la mère (ou du père) : grand-mère.'),
    count(Y+'q11', 'Anyị dị anọ. Weta efere anọ.', 4, 'woman', 'plate',
          'Dinner time! "Anyị dị anọ" = we are four, so bring four plates.', 'C\'est l\'heure du dîner ! « Anyị dị anọ » = nous sommes quatre : apporte quatre assiettes.',
          scene='kitchen'),
    m(Y+'q12', 'What is "nna nna"?', 'Que veut dire « nna nna » ?', 'grandfather', ['grandfather', 'father', 'brother', 'grandmother'],
      ['grand-père', 'père', 'frère', 'grand-mère'], ex='"Nna nna" = father’s father: grandfather. "Nne nne" = grandmother.',
      exf='« Nna nna » = le père du père : grand-père. « Nne nne » = grand-mère.'),
    ty(Y+'q13', 'Type "father" in Igbo', 'Écris « père » en igbo', 'nna'),
    m(Y+'q14', 'What does "Enwere m" mean?', 'Que veut dire « Enwere m » ?', 'I have', ['I have', 'I want', 'I am', 'Give me'],
      ["J'ai", 'Je veux', 'Je suis', 'Donne-moi'], ex='"Enwere m" = I have. "Achọrọ m" (I want) is the one from the market.',
      exf='« Enwere m » = j\'ai. « Achọrọ m » (je veux), c\'est celui du marché.'),
    m(Y+'q15', 'Ichie Nnamdi talks about Ugo. What does he say?', 'Ichie Nnamdi parle d\'Ugo. Que dit-il ?', 'Ugo is my grandchild',
      ['Ugo is my grandchild', 'Ugo is my father', 'Ugo is my friend', 'Ugo is my brother'],
      ['Ugo est mon petit-enfant', 'Ugo est mon père', 'Ugo est mon ami', 'Ugo est mon frère'],
      ex='"Nwa nwa" = child\'s child: grandchild.', exf='« Nwa nwa » = l\'enfant de l\'enfant : petit-enfant.',
      talk=talk('elder', 'Ugo bụ nwa nwa m.')),
    m(Y+'q16', 'How do you say "my father"?', 'Comment dit-on « mon père » ?', 'Nna m', ['Nna m', 'Nne m', 'Nwa m', 'Nna anyị'],
      ex='"m" after the word = my. "Nna anyị" = our father (for any elder man).', exf='« m » après le mot = mon. « Nna anyị » = notre père (pour tout homme âgé).'),
    count(Y+'q17', 'Ezinụlọ anyị dị ise. Weta efere ise.', 5, 'elder', 'plate',
          'Grandfather is here too: the family is five, so five plates.', 'Grand-père est là aussi : la famille est de cinq, donc cinq assiettes.', scene='kitchen'),
    ty(Y+'q18', 'Type "This is my mother" in Igbo', 'Écris « Voici ma mère » en igbo', 'Nke a bụ nne m'),
    m(Y+'q19', 'What is "ezinụlọ"?', 'Que veut dire « ezinụlọ » ?', 'family', ['family', 'house', 'kitchen', 'village'],
      ['famille', 'maison', 'cuisine', 'village'], ex='"Ezinụlọ" = the family of one house (ezi + ụlọ = the compound and the house).',
      exf='« Ezinụlọ » = la famille d\'une maison (ezi + ụlọ = la cour et la maison).'),
    m(Y+'q20', 'After dinner, the elder smiles at you. What does he say?', 'Après le dîner, l\'ancien te sourit. Que dit-il ?', 'You are our child',
      ['You are our child', 'You are a visitor', 'Go home', 'You are late'],
      ['Tu es notre enfant', 'Tu es un visiteur', 'Rentre chez toi', 'Tu es en retard'],
      ex='"Ị bụ" = you are, "nwa anyị" = our child: you are part of the family now.',
      exf='« Ị bụ » = tu es, « nwa anyị » = notre enfant : tu fais partie de la famille.', talk=talk('elder', 'Ị bụ nwa anyị.', True)),
]


def renumber(ex, prefix):
    out = []
    for k, e in enumerate(ex, 1):
        e = json.loads(json.dumps(e)); e['id'] = f'{prefix}{k}'; out.append(e)
    return out


rng = random.Random(309)
plain = lambda L: [e for e in L if 'talk' not in e and 'act' not in e]
# Lesson 5: revision chest (lessons 1-4), one counting step kept so the chest still plays a scene
R = renumber(sum((rng.sample(plain(L), 4) for L in (L1, L2, L3, L4)), []) + [L4[8], L4[12]] + [L1[0], L2[0]], 'ig-s3r-q')
rng.shuffle(R)
# Lesson 7: test day at school (boss): the teacher opens, 17 from the stage, the teacher gives the title
mix = sum((rng.sample(plain(L), 3) for L in (L1, L2, L3, L4)), []) + rng.sample(plain(L6), 4)
mix.append(count('x', 'Nye m ọka atọ.', 3, 'woman', 'corn', '"Atọ" = three.', '« Atọ » = trois.'))
rng.shuffle(mix)
BOSS = [
    m('ig-s3t-q1', 'Test day at school. What does the teacher say?', "Jour d'examen à l'école. Que dit l'enseignante ?", "Today is test day! Sit down.",
      ['Today is test day! Sit down.', 'School is over! Go home.', 'Wipe the board!', 'Bring the food!'],
      ["Aujourd'hui, c'est l'examen ! Assieds-toi.", "L'école est finie ! Rentre.", 'Efface le tableau !', 'Apporte la nourriture !'],
      ex='"Ụbọchị ule" = test day (ụbọchị = day, ule = test). "Nọdụ ala" = sit down.',
      exf='« Ụbọchị ule » = jour d\'examen (ụbọchị = jour, ule = examen). « Nọdụ ala » = assieds-toi.',
      talk=talk('ada', 'Ụbọchị ule! Nọdụ ala.', True)),
    act('ig-s3t-q2', 'Meghee akwụkwọ gị.', 'book', 'First: open your book.', "D'abord : ouvre ton livre."),
    *renumber(mix, 'ig-s3t-m'),
    m('ig-s3t-q20', 'You passed! What does the teacher tell you?', "Tu as réussi ! Que te dit l'enseignante ?", 'You are a good student!',
      ['You are a good student!', 'You are a visitor!', 'You are late!', 'You are tired!'],
      ['Tu es un bon élève !', 'Tu es un visiteur !', 'Tu es en retard !', 'Tu es fatigué !'],
      ex='"Nwa akwụkwọ" = pupil (child of books). Your new title: Nwa Akwụkwọ!', exf='« Nwa akwụkwọ » = élève (enfant des livres). Ton nouveau titre : Nwa Akwụkwọ !',
      talk=talk('ada', 'Ị bụ ezigbo nwa akwụkwọ!', True)),
]


def main():
    for L in (L1, L2, L3, L4, R, L6, BOSS):
        assert len(L) == 20, len(L)
    def lesson(i, num, title, titleFr, ex):
        body = json.dumps({'id': i, 'stageId': 'igbo-stage-3', 'lessonNumber': num, 'type': 'vocabulary', 'title': title,
                           'titleFr': titleFr, 'xpReward': 15, 'exercises': ex}, ensure_ascii=False, indent=2)
        return '\n'.join('  ' + l for l in body.split('\n')) + ','
    block = '\n'.join([START, lesson('ig-s3-1', 15, 'Ụlọ akwụkwọ: at school', "Ụlọ akwụkwọ : à l'école", L1),
                        lesson('ig-s3-2', 16, 'Ahịa nri: at the food stall', "Ahịa nri : à l'étal", L2),
                        lesson('ig-s3-3', 17, 'Usekwu: in the kitchen', 'Usekwu : dans la cuisine', L3),
                        lesson('ig-s3-4', 18, 'Ọnụ ọgụgụ: counting 1 to 10', 'Ọnụ ọgụgụ : compter de 1 à 10', L4),
                        lesson('ig-s3-5', 19, 'Revision 3: the school chest', "Révision 3 : le coffre de l'école", R),
                        lesson('ig-s3-6', 20, 'Ezinụlọ: the family', 'Ezinụlọ : la famille', L6),
                        lesson('ig-s3-7', 21, 'Ụbọchị ule: test day', "Ụbọchị ule : jour d'examen", BOSS), END])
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
