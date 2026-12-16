"""Zulu stage 2, Endlunkulu (Mkhulu Ndlovu's great house in the homestead): 3 sections x 7 lessons (12/13, notes/zulu-plan.md).
  1 At the elder's house (Ekhaya! / Ngena, Hlala phansi, ngicela / ngiyabonga / kulungile, tea + amadumbe, Themba's isigubhu + indlamu)
  2 Questions and answers (ubani / yini, kuphi + crossroads, mangaki + counting amadumbe, nini / kungani / ngoba)
  3 Izaga: proverbs (Umuntu ngumuntu ngabantu, Izandla ziyagezana, Kancane kancane, Akukho qili lazikhotha emhlane,
    Indlela ibuzwa kwabaphambili, Isalakutshelwa sibona ngomopho)
Scenes: the elder's house (act, scene 'obi'), the crossroads (road), counting amadumbe at the door (count).
Re-run AFTER zulu_stage1.py:  python art/lessons/zulu_stage2.py   (sources: art/ZULU_RESEARCH.md; native review)"""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('zk', Path(__file__).resolve().parent / 'zulu_kit.py')
zk = importlib.util.module_from_spec(spec); spec.loader.exec_module(zk)
m, ty, talk, road, act = zk.m, zk.ty, zk.talk, zk.road, zk.act
topic, day, revision, boss = zk.topic, zk.day, zk.revision, zk.boss
START, END = '  // >>> stage-2 (art/lessons/zulu_stage2.py)', '  // <<< stage-2'


def count(i, line, n, npc, ex, exf):
    """`npc` asks for n amadumbe (taro) at the elder's door; the learner hands them over one by one, then gives."""
    lo = max(1, min(n - 1, 7))
    opts = [str(k) for k in range(lo, lo + 4)]
    who = zk.WHO[npc]
    return m(i, f'{who} asks: "{line}" Give the right number.', f'{who} demande : « {line} » Donne le bon nombre.',
             str(n), opts, opts, str(n), ex, exf, act={'scene': 'obi', 'line': line, 'npc': npc, 'count': 'yam'})


# ══ Section 1: at the elder's house ══════════════════════════════════════════════════════════════
A = 'zu-k2a1-'
A1 = topic(A, [
    ('Ngena', 'Come in', 'Entre', '"Ngena" = come in, enter.', "« Ngena » = entre."),
    ('Isivakashi', 'Visitor, guest', 'Visiteur, invité', None, None),
    ('Indlu', 'House', 'Maison', None, None),
    ('Indlunkulu', 'The great house', 'La grande maison', '"Indlunkulu" = the great house: the main house of the homestead, at the top of the circle.',
     "« Indlunkulu » = la grande maison : la maison principale du foyer, en haut du cercle."),
    ('Umuzi', 'Homestead', 'Foyer, enclos familial', '"Umuzi" = the homestead: houses in a circle around the cattle kraal.',
     "« Umuzi » = le foyer : des maisons en cercle autour de l'enclos du bétail."),
    ('Siyakwamukela', 'Welcome', 'Bienvenue', '"Siyakwamukela" = we welcome you.', "« Siyakwamukela » = nous t'accueillons."),
    ('Hlala phansi', 'Sit down', 'Assieds-toi', None, None),
], [
    (1, m(None, "You reach Mkhulu Ndlovu's gate. What do you call out?", 'Tu arrives au portail de Mkhulu Ndlovu. Que cries-tu ?', 'Ekhaya!',
          ['Ekhaya!', 'Sala kahle!', 'Lala kahle!', 'Wozani!'], ex='"Ekhaya!" called at the gate = a visitor is here. Inside they answer "Ngena!"',
          exf="« Ekhaya ! » crié au portail = un visiteur est là. On répond « Ngena ! »", talk=talk('elder', 'Ngena! Siyakwamukela!', True, 'Ngiyabonga, Mkhulu!'))),
    (4, act(None, 'Ngena, mntanami. Hlala phansi.', 'sit', 'elder', ['stand', 'come', 'water'], 'The elder welcomes you in and asks you to sit.',
            "L'ancien t'accueille et te demande de t'asseoir.")),
    (8, m(None, 'Mkhulu says "Siyakwamukela, sivakashi." What does it mean?', 'Mkhulu dit « Siyakwamukela, sivakashi. » Que veut dire cette phrase ?',
          'Welcome, visitor', ['Welcome, visitor', 'Go home, child', 'Pay now, guest', 'Sleep well, friend'],
          ['Bienvenue, visiteur', 'Rentre, enfant', 'Paie maintenant, invité', 'Dors bien, ami'], talk=talk('elder', 'Siyakwamukela, sivakashi.', False, 'Ngiyabonga!'))),
    (12, act(None, 'Woza lapha, sivakashi.', 'come', 'woman', ['sit', 'stand', 'kola'], 'Nomsa calls the visitor over: you!', "Nomsa appelle le visiteur : toi !")),
    (16, m(None, 'Why is the great house at the top of the homestead circle?', 'Pourquoi la grande maison est-elle en haut du cercle ?', 'It is the head of the family\'s house',
           ["It is the head of the family's house", 'It is the shop', 'It keeps the rain off', 'It is for the goats'],
           ['C\'est la maison du chef de famille', "C'est la boutique", 'Elle protège de la pluie', "C'est pour les chèvres"],
           ex='In a Zulu umuzi the houses stand in a circle around the cattle kraal; the great house (indlunkulu) faces the gate from the top.',
           exf="Dans un umuzi zoulou, les maisons forment un cercle autour de l'enclos ; la grande maison (indlunkulu) fait face au portail.")),
    (19, ty(None, 'Mkhulu says "Ngena!" What does he want you to do? Type the word that means come in.', "Mkhulu dit « Ngena ! » Écris le mot qui veut dire entre.", 'Ngena')),
])

A = 'zu-k2a2-'
A2 = topic(A, [
    ('Ngicela amanzi', 'May I have water?', "Puis-je avoir de l'eau ?", '"Ngicela" = I ask for: the polite way to ask.', "« Ngicela » = je demande : la façon polie."),
    ('Ngiyabonga kakhulu', 'Thank you very much', 'Merci beaucoup', None, None),
    ('Kulungile', 'It is fine, no problem', "C'est bon, pas de souci", None, None),
    ('Thatha', 'Take', 'Prends', None, None),
    ('Idumbe', 'Taro (amadumbe)', 'Taro (amadumbe)', '"Idumbe" = a taro root; many = amadumbe, a favourite in KwaZulu-Natal.', "« Idumbe » = une racine de taro ; plusieurs = amadumbe."),
    ('Nika', 'Give', 'Donne', None, None),
], [
    (1, act(None, 'Ngicela amanzi, mntanami.', 'water', 'elder', ['sit', 'come', 'kola'], '"Ngicela amanzi" = may I have water: the elder asks politely.',
            "« Ngicela amanzi » = puis-je avoir de l'eau : l'ancien demande poliment.")),
    (5, m(None, 'You give Nomsa water. She says "Ngiyabonga kakhulu!" What do you answer?', "Tu donnes de l'eau à Nomsa. Elle dit « Ngiyabonga kakhulu ! » Que réponds-tu ?", 'Kulungile',
          ['Kulungile', 'Ekhaya', 'Uxolo', 'Sala kahle'], ex='"Kulungile" = it is fine: a friendly answer to a thank you.', exf="« Kulungile » = c'est bon : une réponse amicale à un merci.",
          talk=talk('woman', 'Ngiyabonga kakhulu!', False, 'Kulungile!'))),
    (9, act(None, 'Ngicela ulethe idumbe.', 'yam', 'woman', ['water', 'sit', 'come'], '"Ulethe idumbe" = bring the taro root.', "« Ulethe idumbe » = apporte le taro.")),
    (13, m(None, 'Which is the most polite way to ask for water?', "Quelle est la façon la plus polie de demander de l'eau ?", 'Ngicela amanzi',
           ['Ngicela amanzi', 'Amanzi!', 'Letha amanzi manje', 'Nika amanzi'])),
    (17, act(None, 'Ngicela uthathe ubhasikidi wami.', 'basket', 'woman', ['sit', 'water', 'kola'], 'Help her: take her basket.', "Aide-la : prends son panier.")),
])

A = 'zu-k2a3-'
A3 = topic(A, [
    ('Itiye', 'Tea', 'Thé', None, None),
    ('Inkomishi', 'Cup', 'Tasse', None, None),
    ('Ushukela', 'Sugar', 'Sucre', None, None),
    ('Ubisi', 'Milk', 'Lait', None, None),
    ('Kuyashisa', 'It is hot', "C'est chaud", None, None),
    ('Kumnandi', 'It is tasty, nice', "C'est bon, délicieux", None, None),
    ('Isitsha', 'Dish, bowl', 'Plat, bol', None, None),
], [
    (1, m(None, 'Afternoon at the great house. Nomsa pours tea. What is she asking?', "L'après-midi à la grande maison. Nomsa sert le thé. Que demande-t-elle ?", 'Milk and sugar?',
          ['Milk and sugar?', 'Where is the door?', 'Who are you?', 'Are you tired?'], ['Du lait et du sucre ?', 'Où est la porte ?', 'Qui es-tu ?', 'Tu es fatigué ?'],
          ex='"Ubisi noshukela?" = milk and sugar? (na- = and: ubisi + na + ushukela = ubisi noshukela)',
          exf="« Ubisi noshukela ? » = du lait et du sucre ? (na- = et)", talk=talk('woman', 'Ubisi noshukela?', False, 'Yebo, ngiyabonga!'))),
    (4, act(None, 'Ngicela ulethe isitsha kuMkhulu.', 'kola', 'elder', ['water', 'sit', 'come'], 'A dish of amadumbe goes with the tea: bring it.', "Un plat d'amadumbe va avec le thé : apporte-le.")),
    (8, m(None, 'Mkhulu sips: "Itiye liyashisa!" What does he say?', 'Mkhulu boit : « Itiye liyashisa ! » Que dit-il ?', 'The tea is hot!',
          ['The tea is hot!', 'The tea is cold!', 'The tea is sweet!', 'The tea is gone!'],
          ['Le thé est chaud !', 'Le thé est froid !', 'Le thé est sucré !', "Il n'y a plus de thé !"], talk=talk('elder', 'Itiye liyashisa!', False))),
    (12, act(None, 'Letha inkomishi yamanzi.', 'water', 'woman', ['kola', 'sit', 'come'], '"Inkomishi yamanzi" = a cup of water.', "« Inkomishi yamanzi » = une tasse d'eau.")),
    (16, m(None, 'Nomsa tastes the amadumbe: "Kumnandi kakhulu!" What does she think?', 'Nomsa goûte les amadumbe : « Kumnandi kakhulu ! » Qu\'en pense-t-elle ?', 'It is very tasty',
           ['It is very tasty', 'It is very hot', 'It is very old', 'It is very big'], ["C'est très bon", "C'est très chaud", "C'est très vieux", "C'est très gros"],
           talk=talk('woman', 'Kumnandi kakhulu!', False))),
    (19, act(None, 'Hlala phansi nathi.', 'sit', 'elder', ['stand', 'come', 'water'], '"Nathi" = with us: sit down with us.', "« Nathi » = avec nous : assieds-toi avec nous.")),
])

A = 'zu-k2a4-'
A4 = topic(A, [
    ('Isigubhu', 'Drum', 'Tambour', None, None),
    ('Indlamu', 'The Zulu stamping dance', 'La danse zouloue frappée', '"Indlamu" = the dance where the leg is kicked high and stamped down hard.',
     "« Indlamu » = la danse où la jambe monte haut puis frappe le sol."),
    ('Gida', 'Dance', 'Danser', None, None),
    ('Shaya', 'Hit, beat', 'Frapper', None, None),
    ('Iculo', 'Song', 'Chanson', None, None),
    ('Cula', 'Sing', 'Chanter', None, None),
    ('Injabulo', 'Joy', 'Joie', None, None),
], [
    (1, m(None, 'Themba brings his drum to the great house. What is it called?', 'Themba apporte son tambour à la grande maison. Comment s\'appelle-t-il ?', 'Isigubhu',
          ['Isigubhu', 'Iculo', 'Itiye', 'Indlu'])),
    (4, act(None, 'Sukuma!', 'stand', 'obinna', ['sit', 'left', 'water'], '"Sukuma" = stand up.', "« Sukuma » = lève-toi.", seated=True)),
    (7, act(None, 'Woza lapha!', 'come', 'obinna', ['sit', 'right', 'kola'], '"Woza lapha" = come here.', "« Woza lapha » = viens ici.")),
    (10, act(None, 'Hamba kwesokudla!', 'right', 'obinna', ['left', 'sit', 'water'], '"Hamba kwesokudla" = go to the right.', "« Hamba kwesokudla » = va à droite.")),
    (13, act(None, 'Hamba kwesobunxele!', 'left', 'obinna', ['right', 'sit', 'kola'], '"Hamba kwesobunxele" = go to the left.', "« Hamba kwesobunxele » = va à gauche.")),
    (16, act(None, 'Gida!', 'dance', 'obinna', ['sit', 'left', 'right'], '"Gida!" = dance! Kick high, stamp hard: indlamu.', "« Gida ! » = danse ! Lève la jambe, frappe fort : indlamu.")),
    (19, act(None, 'Kuhle! Hlala phansi manje.', 'sit', 'obinna', ['stand', 'dance', 'water'], '"Manje" = now.', "« Manje » = maintenant.")),
])

A5 = revision('zu-k2a5-', [A1, A2, A3, A4])

A6 = day('zu-k2a6-', [
    (1, m(None, "A whole afternoon at Mkhulu's. At the gate you call:", "Tout un après-midi chez Mkhulu. Au portail, tu cries :", 'Ekhaya!',
          ['Ekhaya!', 'Lala kahle!', 'Hambani kahle!', 'Cha!'], talk=talk('elder', 'Ngena!', True))),
    (3, ty(None, 'Greet the elder with respect (the plural hello).', "Salue l'ancien avec respect (le bonjour au pluriel).", 'Sanibonani',
           talk=talk('elder', 'Siyakwamukela, mntanami.', True, 'Yebo!'))),
    (5, act(None, 'Hlala phansi.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit when you are told.', "Assieds-toi quand on te le dit.")),
    (8, act(None, 'Ngicela ulethe isitsha kubavakashi.', 'kola', 'woman', ['water', 'sit', 'come'], '"Kubavakashi" = to the visitors.', "« Kubavakashi » = aux visiteurs.")),
    (11, act(None, 'Ngicela amanzi.', 'water', 'elder', ['kola', 'sit', 'come'], 'The elder asks for water.', "L'ancien demande de l'eau.")),
    (14, act(None, 'Sukuma! Gida!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Themba plays: dance!', "Themba joue : danse !")),
    (17, m(None, 'The elder thanks you: "Ngiyabonga, mntanami." What do you answer?', "L'ancien te remercie : « Ngiyabonga, mntanami. » Que réponds-tu ?", 'Kulungile, Mkhulu',
           ['Kulungile, Mkhulu', 'Ekhaya, Mkhulu', 'Wozani, Mkhulu', 'Uxolo, Mkhulu'])),
    (20, m(None, 'You leave. What do you say to Mkhulu, who stays?', 'Tu pars. Que dis-tu à Mkhulu, qui reste ?', 'Sala kahle, Mkhulu',
           ['Sala kahle, Mkhulu', 'Hamba kahle, Mkhulu', 'Ngena, Mkhulu', 'Gida, Mkhulu'],
           talk=talk('elder', 'Hamba kahle, sivakashi sami.', True, 'Sala kahle!'))),
], [A1, A2, A3, A4])

A7 = boss('zu-k2a7-',
          m(None, "The elder's test. You arrive while Mkhulu and two old friends sit by the great house. What do you say?", "L'épreuve de l'ancien. Tu arrives quand Mkhulu et deux vieux amis sont assis devant la grande maison. Que dis-tu ?",
            'Sanibonani, bomkhulu', ['Sanibonani, bomkhulu', 'Sawubona, mfana', 'Lala kahle', 'Hamba kahle'],
            ex='"Bomkhulu" = grandfathers (more than one). Sanibonani to elders, always.', exf="« Bomkhulu » = grands-pères (plusieurs). Sanibonani aux anciens, toujours.",
            talk=talk('elder', 'Yebo, mntanami! Ngena.', True, 'Ngiyabonga!')),
          m(None, 'Mkhulu Ndlovu: "Unenhlonipho!" What are you?', "Mkhulu Ndlovu : « Unenhlonipho ! » Que es-tu ?", 'Respectful',
            ['Respectful', 'Hungry', 'Late', 'Lost'], ['Respectueux', 'Affamé', 'En retard', 'Perdu'],
            ex='"Onenhlonipho" = one who has respect: your title for this stage!', exf="« Onenhlonipho » = celui qui a du respect : ton titre !",
            talk=talk('elder', 'Kuhle! Unenhlonipho!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('zu-k2a-1', 'Ekhaya! Ngena: at the elder\'s gate', "Ekhaya ! Ngena : au portail de l'ancien", A1),
      ('zu-k2a-2', 'Ngicela, ngiyabonga: asking and thanking', 'Ngicela, ngiyabonga : demander et remercier', A2),
      ('zu-k2a-3', 'Itiye endlunkulu: tea at the great house', 'Itiye endlunkulu : le thé à la grande maison', A3),
      ('zu-k2a-4', "Isigubhu sikaThemba: Themba's drum", 'Isigubhu sikaThemba : le tambour de Themba', A4),
      ('zu-k2a-5', "Revision: the elder's chest", "Révision : le coffre de l'ancien", A5),
      ('zu-k2a-6', "Ntambama kwaMkhulu: an afternoon at the elder's", "Ntambama kwaMkhulu : un après-midi chez l'ancien", A6),
      ('zu-k2a-7', "Isivivinyo sikaMkhulu Ndlovu: the elder's test", "Isivivinyo sikaMkhulu Ndlovu : l'épreuve de l'ancien", A7)]

# ══ Section 2: questions and answers ═══════════════════════════════════════════════════════════════
A = 'zu-k2b1-'
B1 = topic(A, [
    ('Ubani?', 'Who?', 'Qui ?', None, None),
    ('Yini?', 'What?', 'Quoi ?', None, None),
    ('Ngubani lo?', 'Who is this?', 'Qui est-ce ?', '"Lo" = this (person).', "« Lo » = celui-ci (une personne)."),
    ('Yini lena?', 'What is this?', "Qu'est-ce que c'est ?", '"Lena" = this (thing, in the i- / in- class).', "« Lena » = ceci (une chose)."),
    ('Lo ngumngane wami', 'This is my friend', "C'est mon ami", None, None),
    ('Yisitulo', 'It is a chair', "C'est une chaise", '"Yi-" = it is: isitulo -> yisitulo.', "« Yi- » = c'est : isitulo -> yisitulo."),
], [
    (1, m(None, 'Sipho points at Themba. What is he asking?', 'Sipho montre Themba du doigt. Que demande-t-il ?', 'Who is this?',
          ['Who is this?', 'What is this?', 'Where is he?', 'How many?'], ['Qui est-ce ?', "Qu'est-ce que c'est ?", 'Où est-il ?', 'Combien ?'],
          talk=talk('ugo', 'Ngubani lo?', False, 'NguThemba!'))),
    (5, m(None, 'Nomsa holds up a cup: "Yini lena?" Answer:', 'Nomsa montre une tasse : « Yini lena ? » Réponds :', 'Yinkomishi',
          ['Yinkomishi', 'Yisitulo', 'Umnyango', 'Isibani'], ex='"Yinkomishi" = it is a cup (yi- + inkomishi).', exf="« Yinkomishi » = c'est une tasse.",
          talk=talk('woman', 'Yini lena?'))),
    (9, m(None, '"Ngu-" or "yi-": which one goes in front of a person\'s name?', '« Ngu- » ou « yi- » : lequel devant le nom d\'une personne ?', 'Ngu-',
          ['Ngu-', 'Yi-', 'Both', 'Neither'], ['Ngu-', 'Yi-', 'Les deux', 'Aucun'],
          ex='"It is" joins the word: nguSipho, nguMkhulu, ngumngane (people, u- words) but yisitulo, yinkomishi (i- words).',
          exf="« C'est » se colle au mot : nguSipho, ngumngane (mots en u-) mais yisitulo, yinkomishi (mots en i-).")),
    (13, act(None, 'Letha leya nkomishi.', 'water', 'elder', ['kola', 'sit', 'come'], '"Leya" = that (over there).', "« Leya » = celle-là.")),
    (17, ty(None, 'Ask: "What is this?"', "Demande : « Qu'est-ce que c'est ? »", 'Yini lena')),
])

A = 'zu-k2b2-'
B2 = topic(A, [
    ('Kuphi?', 'Where?', 'Où ?', None, None),
    ('Ikuphi?', 'Where is it?', 'Où est-elle ?', None, None),
    ('Phambili', 'Ahead, in front', 'Devant', None, None),
    ('Eduze', 'Near', 'Près', None, None),
    ('Kude', 'Far', 'Loin', None, None),
    ('Uyaphi?', 'Where are you going?', 'Où vas-tu ?', '"Uya-phi?" = you are going where?', "« Uya-phi ? » = tu vas où ?"),
], [
    (2, road(None, 'Imakethe iphambili. Qonda!', 'straight', 'The market is ahead: "iphambili" = it is in front.', "Le marché est devant : « iphambili » = il est devant.")),
    (5, m(None, 'Sipho asks "Uyaphi?" What does he want to know?', 'Sipho demande « Uyaphi ? » Que veut-il savoir ?', 'Where you are going',
          ['Where you are going', 'Who you are', 'What you eat', 'When you sleep'], ['Où tu vas', 'Qui tu es', 'Ce que tu manges', 'Quand tu dors'],
          talk=talk('ugo', 'Uyaphi?', False, 'Emakethe!'))),
    (8, road(None, 'Isikole sikwesokudla.', 'right', 'The school is on the right.', "L'école est à droite.")),
    (11, road(None, 'Ekhaya kukwesobunxele.', 'left', 'Home is to the left.', "La maison est à gauche.")),
    (14, m(None, '"Imakethe ikude?" "Cha, iseduze." Is the market far?', '« Imakethe ikude ? » « Cha, iseduze. » Le marché est-il loin ?', 'No, it is near',
           ['No, it is near', 'Yes, very far', 'It is closed', 'It is behind you'], ['Non, il est près', 'Oui, très loin', 'Il est fermé', 'Il est derrière toi'])),
    (17, road(None, 'Cha! Buyela emuva.', 'back', '"Buyela emuva" = go back.', "« Buyela emuva » = reviens en arrière.")),
])

A = 'zu-k2b3-'
B3 = topic(A, [
    ('Mangaki?', 'How many?', 'Combien ?', '"-ngaki" = how many; it takes the class: amadumbe mangaki? (how many taro roots?)', "« -ngaki » = combien ; il prend la classe : amadumbe mangaki ?"),
    ('Linye', 'One (thing)', 'Un (objet)', '"Linye" = one, for an i- thing: idumbe linye.', "« Linye » = un, pour un objet en i- : idumbe linye."),
    ('Amabili', 'Two (things)', 'Deux (objets)', '"Amabili" = two, for ama- things: amadumbe amabili.', "« Amabili » = deux, pour des objets en ama- : amadumbe amabili."),
    ('Amathathu', 'Three (things)', 'Trois (objets)', None, None),
    ('Amane', 'Four (things)', 'Quatre (objets)', None, None),
    ('Amahlanu', 'Five (things)', 'Cinq (objets)', None, None),
    ('Amadumbe', 'Taro roots', 'Racines de taro', None, None),
], [
    (2, count(None, 'Nginike idumbe linye.', 1, 'elder', '"Linye" = one: idumbe linye = one taro root. The number comes AFTER the thing.',
              "« Linye » = un : idumbe linye = un taro. Le nombre vient APRÈS la chose.")),
    (5, count(None, 'Nginike amadumbe amabili.', 2, 'woman', 'Amadumbe amabili = two taro roots.', "Amadumbe amabili = deux taros.")),
    (8, count(None, 'Amadumbe amathathu, ngicela.', 3, 'ugo', 'Amadumbe amathathu = three taro roots.', "Amadumbe amathathu = trois taros.")),
    (11, m(None, 'Why "amabili" and not "kubili" with amadumbe?', 'Pourquoi « amabili » et pas « kubili » avec amadumbe ?', 'The number takes the ama- of amadumbe',
           ['The number takes the ama- of amadumbe', 'It is a mistake', 'It means three', 'It is the past tense'],
           ['Le nombre prend le ama- de amadumbe', "C'est une erreur", 'Ça veut dire trois', "C'est le passé"],
           ex='Counting out loud you say kunye, kubili, kuthathu. With a thing the number agrees: amadumbe amabili, abantu ababili (two people).',
           exf="Pour compter, on dit kunye, kubili, kuthathu. Avec une chose, le nombre s'accorde : amadumbe amabili, abantu ababili.")),
    (14, count(None, 'Ngifuna amadumbe amane.', 4, 'elder', '"Ngifuna" = I want. Amadumbe amane = four taro roots.', "« Ngifuna » = je veux. Amadumbe amane = quatre taros.")),
    (18, count(None, 'Letha amadumbe amahlanu.', 5, 'woman', 'Amadumbe amahlanu = five taro roots.', "Amadumbe amahlanu = cinq taros.")),
])

A = 'zu-k2b4-'
B4 = topic(A, [
    ('Nini?', 'When?', 'Quand ?', None, None),
    ('Kungani?', 'Why?', 'Pourquoi ?', None, None),
    ('Ngoba', 'Because', 'Parce que', None, None),
    ('Kwenzenjani?', 'What happened?', "Qu'est-ce qui s'est passé ?", None, None),
    ('Imvula', 'Rain', 'Pluie', None, None),
    ('Yisikhathi sini?', 'What time is it?', 'Quelle heure est-il ?', '"Isikhathi" = time; "sini?" = which?', "« Isikhathi » = temps, heure ; « sini ? » = lequel ?"),
], [
    (1, m(None, 'Nomsa sees Sipho wet through. What does she ask?', 'Nomsa voit Sipho tout mouillé. Que demande-t-elle ?', 'What happened?',
          ['What happened?', 'Where are you going?', 'What time is it?', 'Who is this?'],
          ["Qu'est-ce qui s'est passé ?", 'Où vas-tu ?', 'Quelle heure est-il ?', 'Qui est-ce ?'], talk=talk('woman', 'Kwenzenjani?', False, 'Imvula!'))),
    (5, m(None, '"Kungani ufike sekwephuzile?" "Ngoba bekunemvula." Why is Sipho late?', '« Kungani ufike sekwephuzile ? » « Ngoba bekunemvula. » Pourquoi Sipho est-il en retard ?', 'Because of the rain',
          ['Because of the rain', 'Because he slept', 'Because of the drum', 'Because he ate'],
          ['À cause de la pluie', "Parce qu'il a dormi", 'À cause du tambour', "Parce qu'il a mangé"],
          talk=talk('ugo', 'Ngoba bekunemvula.', False))),
    (10, m(None, 'Mkhulu asks "Uzobuya nini?" What does he want to know?', 'Mkhulu demande « Uzobuya nini ? » Que veut-il savoir ?', 'When you will come back',
           ['When you will come back', 'Why you came', 'Where you live', 'What you want'], ['Quand tu reviendras', 'Pourquoi tu es venu', 'Où tu habites', 'Ce que tu veux'],
           talk=talk('elder', 'Uzobuya nini?', False, 'Kusasa!'))),
    (14, act(None, 'Imvula iyeza! Letha ubhasikidi.', 'basket', 'woman', ['sit', 'water', 'kola'], '"Imvula iyeza" = the rain is coming: bring the basket in.', "« Imvula iyeza » = la pluie arrive : rentre le panier.")),
    (18, ty(None, 'Ask Sipho: "Why?"', 'Demande à Sipho : « Pourquoi ? »', 'Kungani')),
])

B5 = revision('zu-k2b5-', [B1, B2, B3, B4])

B6 = day('zu-k2b6-', [
    (1, m(None, 'A day of questions. A new boy sits by the great house. Ask Sipho:', 'Une journée de questions. Un nouveau garçon est devant la grande maison. Demande à Sipho :', 'Ngubani lo?',
          ['Ngubani lo?', 'Yini lena?', 'Ikuphi?', 'Yisikhathi sini?'])),
    (4, road(None, 'Isikole sikwesokudla.', 'right', 'School: on the right.', "L'école : à droite.")),
    (7, count(None, 'Nginike amadumbe amabili.', 2, 'woman', 'Two taro roots.', "Deux taros.")),
    (10, road(None, 'Imakethe iphambili. Qonda!', 'straight', 'Market: straight on.', "Le marché : tout droit.")),
    (13, m(None, 'Nomsa asks "Kwenzenjani?" Sipho answers "Liyana." What is happening?', 'Nomsa demande « Kwenzenjani ? » Sipho répond « Liyana. » Que se passe-t-il ?',
           'It is raining', ['It is raining', 'It is night', 'It is hot', 'It is market day'], ['Il pleut', "C'est la nuit", 'Il fait chaud', "C'est jour de marché"],
           ex='"Liyana" = it is raining (the sky is raining).', exf="« Liyana » = il pleut.")),
    (16, count(None, 'Ngifuna amadumbe amathathu.', 3, 'elder', 'Three taro roots for Mkhulu.', "Trois taros pour Mkhulu.")),
    (19, m(None, 'You want to know the time. What do you ask?', "Tu veux savoir l'heure. Que demandes-tu ?", 'Yisikhathi sini?',
           ['Yisikhathi sini?', 'Kungani?', 'Ngubani lo?', 'Uyaphi?'])),
], [B1, B2, B3, B4])

B7 = boss('zu-k2b7-',
          m(None, 'The question test. Mkhulu holds a taro root: "Yini lena?"', "L'épreuve des questions. Mkhulu tient un taro : « Yini lena ? »", 'Yidumbe',
            ['Yidumbe', 'Yinkomishi', 'Yisitulo', 'Yisigubhu'], ex='"Yidumbe" = it is a taro root (yi- + idumbe).', exf="« Yidumbe » = c'est un taro.",
            talk=talk('elder', 'Yini lena?', False, 'Kuhle!')),
          m(None, 'The elder laughs: "Ubuza kahle!" What does he say?', "L'ancien rit : « Ubuza kahle ! » Que dit-il ?", 'You ask good questions!',
            ['You ask good questions!', 'You talk too much!', 'You are late!', 'You are hungry!'],
            ['Tu poses de bonnes questions !', 'Tu parles trop !', 'Tu es en retard !', 'Tu as faim !'], talk=talk('elder', 'Ubuza kahle!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('zu-k2b-1', 'Ubani? Yini? Who and what', 'Ubani ? Yini ? Qui et quoi', B1),
      ('zu-k2b-2', 'Ikuphi? Where is it?', 'Ikuphi ? Où est-ce ?', B2),
      ('zu-k2b-3', 'Mangaki? Counting things', 'Mangaki ? Compter les choses', B3),
      ('zu-k2b-4', 'Nini? Kungani? When and why', 'Nini ? Kungani ? Quand et pourquoi', B4),
      ('zu-k2b-5', 'Revision: the question chest', 'Révision : le coffre des questions', B5),
      ('zu-k2b-6', 'Usuku lwemibuzo: a day of questions', 'Usuku lwemibuzo : une journée de questions', B6),
      ('zu-k2b-7', 'Isivivinyo semibuzo: the question test', "Isivivinyo semibuzo : l'épreuve des questions", B7)]

# ══ Section 3: izaga (proverbs) ══════════════════════════════════════════════════════════════════
A = 'zu-k2c1-'
C1 = topic(A, [
    ('Isaga', 'Proverb', 'Proverbe', '"Isaga" = a proverb (many: izaga): short wise words the elders use to teach.', "« Isaga » = un proverbe (plusieurs : izaga)."),
    ('Ukuhlakanipha', 'Wisdom', 'Sagesse', None, None),
    ('Incazelo', 'Meaning', 'Sens', None, None),
    ('Lalela', 'Listen', 'Écoute', None, None),
    ('Umuntu', 'Person', 'Personne', None, None),
    ('Abantu', 'People', 'Les gens', None, None),
    ('Ubuntu', 'Humanity, kindness to others', "Humanité, bonté envers les autres", '"Ubuntu" = being human through caring for others.', "« Ubuntu » = être humain en prenant soin des autres."),
], [
    (1, m(None, 'Mkhulu: "Lalela lesi saga." What will he tell you?', 'Mkhulu : « Lalela lesi saga. » Que va-t-il te dire ?', 'A proverb',
          ['A proverb', 'A joke', 'A price', 'A name'], ['Un proverbe', 'Une blague', 'Un prix', 'Un nom'], talk=talk('elder', 'Lalela lesi saga, mntanami.', False))),
    (4, m(None, '"Umuntu ngumuntu ngabantu." What does it teach?', '« Umuntu ngumuntu ngabantu. » Qu\'est-ce que ça enseigne ?', 'We are who we are through others',
          ['We are who we are through others', 'Eat quickly', 'Never share', 'Live alone'], ['Nous sommes ce que nous sommes grâce aux autres', 'Mange vite', 'Ne partage jamais', 'Vis seul'],
          ex='"A person is a person through people": this is ubuntu. You grow by caring for others.', exf="« Une personne est une personne grâce aux autres » : c'est l'ubuntu.",
          talk=talk('elder', 'Umuntu ngumuntu ngabantu.', False))),
    (8, m(None, 'Sipho shares his food with a hungry boy. Which word fits?', 'Sipho partage son repas avec un garçon affamé. Quel mot convient ?', 'Ubuntu',
          ['Ubuntu', 'Imvula', 'Kude', 'Itiye'])),
    (12, act(None, 'Lalela, uhlale phansi.', 'sit', 'elder', ['stand', 'come', 'water'], '"Lalela, uhlale phansi" = listen and sit down.', "« Lalela, uhlale phansi » = écoute et assieds-toi.")),
    (16, m(None, 'What is the "incazelo" of a proverb?', 'Qu\'est-ce que l\'« incazelo » d\'un proverbe ?', 'Its meaning', ['Its meaning', 'Its price', 'Its sound', 'Its writer'],
           ['Son sens', 'Son prix', 'Son son', 'Son auteur'])),
])

A = 'zu-k2c2-'
C2 = topic(A, [
    ('Kancane kancane', 'Little by little, slowly', 'Petit à petit, doucement', None, None),
    ('Ngokushesha', 'Quickly', 'Vite', None, None),
    ('Ukubekezela', 'Patience', 'Patience', None, None),
    ('Indlela', 'Way, road', 'Chemin, route', None, None),
    ('Buza', 'Ask', 'Demander', None, None),
    ('Kwabaphambili', 'Those ahead (who went before)', 'Ceux qui sont devant', None, None),
], [
    (1, m(None, '"Kancane kancane kuyahanjwa." What does it say?', '« Kancane kancane kuyahanjwa. » Que dit-il ?', 'Slowly you get there',
          ['Slowly you get there', 'Run to the market', 'Sleep early', 'Speak loudly'], ["Doucement, on arrive", 'Cours au marché', 'Dors tôt', 'Parle fort'],
          ex='"Little by little one walks": steady work gets you there.', exf="« Petit à petit on avance » : le travail régulier mène au but.",
          talk=talk('elder', 'Kancane kancane kuyahanjwa.', False))),
    (5, m(None, '"Indlela ibuzwa kwabaphambili." What does it teach?', '« Indlela ibuzwa kwabaphambili. » Qu\'est-ce que ça enseigne ?', 'Ask the people who went before you',
          ['Ask the people who went before you', 'Never ask the way', 'Walk at night', 'Roads are long'],
          ['Demande à ceux qui sont passés avant toi', 'Ne demande jamais le chemin', 'Marche la nuit', 'Les routes sont longues'],
          ex='"The way is asked from those ahead": learn from elders and people with experience.', exf="« On demande le chemin à ceux qui sont devant » : apprends des anciens.")),
    (9, m(None, 'Nomsa waits for the pot to boil and does not lift the lid. What does she have?', "Nomsa attend que la marmite bouille sans lever le couvercle. Qu'a-t-elle ?", 'Ukubekezela',
          ['Ukubekezela', 'Ngokushesha', 'Imvula', 'Isigubhu'], ex='"Ukubekezela" = patience.', exf="« Ukubekezela » = la patience.")),
    (13, act(None, 'Kancane! Hlala phansi.', 'sit', 'woman', ['stand', 'come', 'water'], '"Kancane" = slowly, gently.', "« Kancane » = doucement.")),
    (17, m(None, 'Sipho is new at school and does not know the rules. Which proverb fits?', "Sipho est nouveau à l'école et ne connaît pas les règles. Quel proverbe convient ?", 'Indlela ibuzwa kwabaphambili',
           ['Indlela ibuzwa kwabaphambili', 'Kancane kancane kuyahanjwa', 'Siyakwamukela', 'Lala kahle'])),
])

A = 'zu-k2c3-'
C3 = topic(A, [
    ('Izandla', 'Hands', 'Mains', None, None),
    ('Ziyagezana', 'Wash each other', "Se lavent l'une l'autre", None, None),
    ('Ndawonye', 'Together', 'Ensemble', None, None),
    ('Siza', 'Help', 'Aider', None, None),
    ('Amandla', 'Strength, power', 'Force', None, None),
    ('Umhlane', 'Back (of the body)', 'Dos', None, None),
], [
    (1, m(None, '"Izandla ziyagezana." What does it mean?', '« Izandla ziyagezana. » Que veut-il dire ?', 'We help each other',
          ['We help each other', 'Wash your hands', 'Hands are small', 'Count your fingers'], ["Nous nous aidons les uns les autres", 'Lave-toi les mains', 'Les mains sont petites', 'Compte tes doigts'],
          ex='"Hands wash each other": one hand cannot wash itself; people need each other.',
          exf="« Les mains se lavent l'une l'autre » : une main ne se lave pas seule ; on a besoin les uns des autres.", talk=talk('elder', 'Izandla ziyagezana.', False))),
    (5, m(None, '"Akukho qili lazikhotha emhlane." What does it mean?', '« Akukho qili lazikhotha emhlane. » Que veut-il dire ?', 'Even clever people need help',
          ['Even clever people need help', 'Never lick a plate', 'Clever people are rude', 'Your back hurts'],
          ["Même les malins ont besoin d'aide", 'Ne lèche jamais une assiette', 'Les malins sont impolis', 'Tu as mal au dos'],
          ex='"No clever one ever licked his own back": however clever you are, some things need another person.',
          exf="« Aucun malin ne s'est léché le dos » : si malin qu'on soit, on a besoin des autres.")),
    (9, act(None, 'Masisizane! Thatha ubhasikidi.', 'basket', 'woman', ['sit', 'water', 'kola'], '"Masisizane" = let us help each other.', "« Masisizane » = aidons-nous.")),
    (13, m(None, 'Sipho and Themba carry the heavy drum together. Which word fits?', 'Sipho et Themba portent ensemble le lourd tambour. Quel mot convient ?', 'Ndawonye',
           ['Ndawonye', 'Ngokushesha', 'Kude', 'Kusasa'])),
    (17, act(None, 'Woza, sikwenze ndawonye.', 'come', 'ugo', ['sit', 'stand', 'kola'], '"Sikwenze ndawonye" = let us do it together.', "« Sikwenze ndawonye » = faisons-le ensemble.")),
])

A = 'zu-k2c4-'
C4 = topic(A, [
    ('Isalakutshelwa', 'One who will not be told', "Celui qui refuse les conseils", None, None),
    ('Sibona ngomopho', 'Sees by the blood (learns the hard way)', 'Voit par le sang (apprend à ses dépens)', None, None),
    ('Iseluleko', 'Advice', 'Conseil', None, None),
    ('Abadala', 'Elders, older people', 'Les anciens', None, None),
    ('Hlonipha abadala', 'Respect the elders', 'Respecte les anciens', None, None),
    ('Ukulalela', 'Listening, obedience', "L'écoute, l'obéissance", None, None),
], [
    (1, m(None, '"Isalakutshelwa sibona ngomopho." What does it warn?', '« Isalakutshelwa sibona ngomopho. » Contre quoi met-il en garde ?', 'Who ignores advice learns the hard way',
          ['Who ignores advice learns the hard way', 'Blood is red', 'Never talk', 'Eyes see far'],
          ["Qui ignore les conseils apprend à ses dépens", 'Le sang est rouge', 'Ne parle jamais', 'Les yeux voient loin'],
          ex='"The one who will not be told sees by the blood": listen to advice, or you learn by getting hurt.',
          exf="« Celui qui refuse d'écouter voit par le sang » : écoute les conseils, ou tu apprendras en te faisant mal.",
          talk=talk('elder', 'Isalakutshelwa sibona ngomopho.', True))),
    (5, m(None, 'Mkhulu warns Sipho: "The river is full, do not cross." Sipho goes anyway and falls in. Which proverb?', "Mkhulu prévient Sipho : « La rivière est pleine, ne traverse pas. » Sipho y va et tombe. Quel proverbe ?",
          'Isalakutshelwa sibona ngomopho', ['Isalakutshelwa sibona ngomopho', 'Izandla ziyagezana', 'Umuntu ngumuntu ngabantu', 'Siyakwamukela'])),
    (9, act(None, 'Isivakashi sifikile. Letha isitsha.', 'kola', 'woman', ['water', 'sit', 'come'], '"Isivakashi sifikile" = a visitor has arrived.', "« Isivakashi sifikile » = un visiteur est arrivé.")),
    (13, m(None, 'Sipho greets the elder with Sanibonani and takes the cup with both hands. What is he showing?', "Sipho salue l'ancien avec Sanibonani et prend la tasse à deux mains. Que montre-t-il ?", 'Inhlonipho',
           ['Inhlonipho', 'Ngokushesha', 'Imvula', 'Itiye'], ex='"Inhlonipho" = respect.', exf="« Inhlonipho » = respect.")),
    (17, act(None, 'Hlala phansi, sivakashi sami.', 'sit', 'elder', ['stand', 'come', 'water'], 'The elder honours the visitor.', "L'ancien honore le visiteur.")),
])

C5 = revision('zu-k2c5-', [C1, C2, C3, C4])

C6 = day('zu-k2c6-', [
    (1, m(None, 'An evening of proverbs at the great house. Mkhulu says "Lalelani!" Who must listen?', 'Soirée de proverbes à la grande maison. Mkhulu dit « Lalelani ! » Qui doit écouter ?', 'Everyone (all of you)',
          ['Everyone (all of you)', 'Only Sipho', 'Nobody', 'The drum'], ['Tout le monde (vous tous)', 'Seulement Sipho', 'Personne', 'Le tambour'],
          ex='"-ni" at the end = to many: lalela -> lalelani.', exf="« -ni » à la fin = à plusieurs : lalela -> lalelani.", talk=talk('elder', 'Lalelani, bantwana bami!', True))),
    (4, act(None, 'Hlala phansi.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit down.', "Assieds-toi.")),
    (8, m(None, 'Sipho wants to learn all of Zulu in one day. Mkhulu says:', 'Sipho veut apprendre tout le zoulou en un jour. Mkhulu dit :', 'Kancane kancane kuyahanjwa',
          ['Kancane kancane kuyahanjwa', 'Isalakutshelwa sibona ngomopho', 'Sala kahle', 'Ulale kahle'])),
    (12, act(None, 'Isivakashi sifikile. Letha isitsha.', 'kola', 'woman', ['water', 'sit', 'come'], 'A visitor: bring the dish.', "Un visiteur : apporte le plat.")),
    (16, m(None, 'Themba cannot lift the drum alone. Mkhulu says:', 'Themba ne peut pas soulever le tambour seul. Mkhulu dit :', 'Izandla ziyagezana',
           ['Izandla ziyagezana', 'Kancane kancane kuyahanjwa', 'Lala kahle', 'Ekhaya'])),
    (19, act(None, 'Masisizane! Thatha ubhasikidi.', 'basket', 'woman', ['sit', 'water', 'kola'], 'Help each other.', "Aidez-vous.")),
], [C1, C2, C3, C4])

C7 = boss('zu-k2c7-',
          m(None, 'The proverb test. Nomsa helps an old woman carry water home. Which proverb?', "L'épreuve des proverbes. Nomsa aide une vieille dame à porter l'eau. Quel proverbe ?", 'Umuntu ngumuntu ngabantu',
            ['Umuntu ngumuntu ngabantu', 'Isalakutshelwa sibona ngomopho', 'Kancane kancane kuyahanjwa', 'Indlela ibuzwa kwabaphambili'],
            talk=talk('elder', 'Sho isaga, mntanami.', False, 'Kuhle!')),
          m(None, 'Mkhulu: "Unokuhlakanipha!" What do you have?', "Mkhulu : « Unokuhlakanipha ! » Qu'as-tu ?", 'Wisdom', ['Wisdom', 'A drum', 'A cold', 'Money'],
            ['De la sagesse', 'Un tambour', 'Un rhume', "De l'argent"], talk=talk('elder', 'Unokuhlakanipha, mntanami!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('zu-k2c-1', 'Izaga: what proverbs are', 'Izaga : ce que sont les proverbes', C1),
      ('zu-k2c-2', 'Kancane kancane: little by little', 'Kancane kancane : petit à petit', C2),
      ('zu-k2c-3', 'Izandla ziyagezana: hands wash each other', "Izandla ziyagezana : les mains se lavent l'une l'autre", C3),
      ('zu-k2c-4', 'Lalela abadala: listen to the elders', 'Lalela abadala : écoute les anciens', C4),
      ('zu-k2c-5', 'Revision: the proverb chest', 'Révision : le coffre des proverbes', C5),
      ('zu-k2c-6', 'Kusihlwa kwezaga: an evening of proverbs', 'Kusihlwa kwezaga : une soirée de proverbes', C6),
      ('zu-k2c-7', 'Isivivinyo sezaga: the proverb test', "Isivivinyo sezaga : l'épreuve des proverbes", C7)]

if __name__ == '__main__':
    zk.write(START, END, 2, {1: S1, 2: S2, 3: S3})
