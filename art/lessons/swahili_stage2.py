"""Swahili stage 2, Nyumba ya Mzee (Mzee Bakari's house with the carved door): 3 sections x 7 lessons (12/13, notes/swahili-plan.md).
  1 At the elder's house (Hodi / Karibu ndani, Starehe, naomba / asante / si kitu, coffee + dates on the baraza, Hamisi's ngoma)
  2 Questions and answers (nani / nini, wapi + crossroads, ngapi + counting viazi, lini / kwa nini / kwa sababu)
  3 Methali: proverbs (Haba na haba hujaza kibaba, Pole pole ndio mwendo, Haraka haraka haina baraka, Kidole kimoja
    hakivunji chawa, Mgeni njoo mwenyeji apone, Asiyesikia la mkuu huvunjika guu)
Scenes: the elder's house (act, scene 'obi'), the crossroads (road), counting sweet potatoes at the door (count).
Re-run AFTER swahili_stage1.py:  python art/lessons/swahili_stage2.py   (sources: art/SWAHILI_RESEARCH.md; native review)"""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('sk', Path(__file__).resolve().parent / 'swahili_kit.py')
sk = importlib.util.module_from_spec(spec); spec.loader.exec_module(sk)
m, ty, talk, road, act = sk.m, sk.ty, sk.talk, sk.road, sk.act
topic, day, revision, boss = sk.topic, sk.day, sk.revision, sk.boss
START, END = '  // >>> stage-2 (art/lessons/swahili_stage2.py)', '  // <<< stage-2'


def count(i, line, n, npc, ex, exf):
    """`npc` asks for n sweet potatoes (viazi) at the elder's door; the learner hands them over one by one, then gives."""
    lo = max(1, min(n - 1, 7))
    opts = [str(k) for k in range(lo, lo + 4)]
    who = sk.WHO[npc]
    return m(i, f'{who} asks: "{line}" Give the right number.', f'{who} demande : « {line} » Donne le bon nombre.',
             str(n), opts, opts, str(n), ex, exf, act={'scene': 'obi', 'line': line, 'npc': npc, 'count': 'yam'})


# ══ Section 1: at the elder's house ══════════════════════════════════════════════════════════════
A = 'sw-k2a1-'
A1 = topic(A, [
    ('Hodi', 'May I come in?', 'Je peux entrer ?', '"Hodi!" = may I come in? You call it at the door; the answer is "Karibu!"',
     "« Hodi ! » = je peux entrer ? On le dit à la porte ; la réponse est « Karibu ! »"),
    ('Karibu ndani', 'Welcome inside', "Bienvenue, entre", '"Ndani" = inside: come in.', "« Ndani » = dedans : entre."),
    ('Ingia', 'Enter', 'Entre', None, None),
    ('Starehe', 'Make yourself comfortable', 'Mets-toi à l\'aise', '"Starehe" = comfort: the host says it so the guest relaxes.',
     "« Starehe » = confort : l'hôte le dit pour que l'invité se détende."),
    ('Mgeni', 'Guest', 'Invité', None, None),
    ('Kaa kitako', 'Sit down (politely)', 'Assieds-toi (poliment)', '"Kaa kitako" = sit down: a soft, polite way to say it.', "« Kaa kitako » = assieds-toi : une façon douce et polie."),
    ('Mlango wa kuchonga', 'Carved door', 'Porte sculptée', '"Kuchonga" = to carve: the heavy carved doors of the Swahili coast.',
     "« Kuchonga » = sculpter : les lourdes portes sculptées de la côte swahili."),
], [
    (1, m(None, 'You knock at Mzee Bakari\'s carved door. What do you call out?', 'Tu frappes à la porte sculptée de Mzee Bakari. Que cries-tu ?', 'Hodi!',
          ['Hodi!', 'Kwa heri!', 'Mambo!', 'Usiku mwema!'], talk=talk('elder', 'Karibu! Karibu ndani!', True, 'Asante, Mzee!'))),
    (4, act(None, 'Karibu ndani. Kaa kitako.', 'sit', 'elder', ['stand', 'come', 'water'], 'The elder welcomes you in and asks you to sit.',
            "L'ancien t'accueille et te demande de t'asseoir.")),
    (8, m(None, 'Mzee Bakari says "Starehe, mgeni wangu." What does he want?', 'Mzee Bakari dit « Starehe, mgeni wangu. » Que veut-il ?',
          'You to feel at home', ['You to feel at home', 'You to leave', 'You to pay', 'You to cook'],
          ['Que tu te sentes chez toi', 'Que tu partes', 'Que tu paies', 'Que tu cuisines'], talk=talk('elder', 'Starehe, mgeni wangu.', False, 'Asante!'))),
    (12, act(None, 'Njoo hapa, mgeni.', 'come', 'woman', ['sit', 'stand', 'kola'], 'Zawadi calls the guest over: you!', "Zawadi appelle l'invité : toi !")),
    (16, m(None, 'Why is the door of Mzee Bakari\'s house carved?', 'Pourquoi la porte de Mzee Bakari est-elle sculptée ?', 'It shows the family\'s pride',
           ["It shows the family's pride", 'To keep out rain', 'It is a shop sign', 'For the cows'],
           ['Elle montre la fierté de la famille', 'Pour la pluie', "C'est une enseigne", 'Pour les vaches'],
           ex='On the Swahili coast (Lamu, Zanzibar) the carved door with brass studs is the face of the house: it shows the family and their history.',
           exf="Sur la côte swahili (Lamu, Zanzibar), la porte sculptée aux clous de cuivre est le visage de la maison.")),
    (19, ty(None, 'You are at the door. Ask to come in.', 'Tu es à la porte. Demande à entrer.', 'Hodi')),
])

A = 'sw-k2a2-'
A2 = topic(A, [
    ('Naomba maji', 'May I have water?', "Puis-je avoir de l'eau ?", '"Naomba" = I ask for, may I have: a polite way to ask.', "« Naomba » = je demande, puis-je avoir : une façon polie."),
    ('Asante sana', 'Thank you very much', 'Merci beaucoup', None, None),
    ('Si kitu', "It's nothing", "Ce n'est rien", '"Si kitu" = it is nothing: another answer to "Asante".', "« Si kitu » = ce n'est rien : une autre réponse à « Asante »."),
    ('Chukua', 'Take', 'Prends', None, None),
    ('Kiazi', 'Sweet potato', 'Patate douce', '"Kiazi" = a potato or sweet potato; "kiazi kikuu" = a yam.', "« Kiazi » = une patate (douce) ; « kiazi kikuu » = une igname."),
    ('Shukrani', 'Thanks, gratitude', 'Remerciements', None, None),
], [
    (1, act(None, 'Naomba maji, mwanangu.', 'water', 'elder', ['sit', 'come', 'kola'], '"Naomba maji" = may I have water: the elder asks politely.',
            "« Naomba maji » = puis-je avoir de l'eau : l'ancien demande poliment.")),
    (5, m(None, 'You give Zawadi water. She says "Asante sana!" What do you answer?', "Tu donnes de l'eau à Zawadi. Elle dit « Asante sana ! » Que réponds-tu ?", 'Karibu',
          ['Karibu', 'Hodi', 'Samahani', 'Kwa heri'], ex='"Karibu" (or "Si kitu") answers a thank you.', exf="« Karibu » (ou « Si kitu ») répond à un merci.",
          talk=talk('woman', 'Asante sana!', False, 'Karibu!'))),
    (9, act(None, 'Lete kiazi, tafadhali.', 'yam', 'woman', ['water', 'sit', 'come'], '"Lete kiazi" = bring the sweet potato.', "« Lete kiazi » = apporte la patate douce.")),
    (13, m(None, 'Which is the most polite way to ask for water?', "Quelle est la façon la plus polie de demander de l'eau ?", 'Naomba maji, tafadhali',
           ['Naomba maji, tafadhali', 'Maji!', 'Nipe maji sasa', 'Lete maji haraka'])),
    (17, act(None, 'Chukua kikapu changu, tafadhali.', 'basket', 'woman', ['sit', 'water', 'kola'], 'Help her: take her basket.', "Aide-la : prends son panier.")),
])

A = 'sw-k2a3-'
A3 = topic(A, [
    ('Kahawa', 'Coffee', 'Café', None, None),
    ('Kikombe', 'Cup', 'Tasse', None, None),
    ('Tende', 'Dates', 'Dattes', None, None),
    ('Kashata', 'Coconut sweets', 'Bonbons à la noix de coco', '"Kashata" = sweets of coconut and sugar, served with coffee.', "« Kashata » = douceurs de coco et sucre, servies avec le café."),
    ('Moto', 'Hot, fire', 'Chaud, feu', None, None),
    ('Tamu', 'Sweet, tasty', 'Sucré, bon', None, None),
    ('Baraza', 'Stone bench', 'Banc de pierre', '"Baraza" = the stone bench along the house front where people sit, drink coffee and talk.',
     "« Baraza » = le banc de pierre devant la maison où l'on s'assoit, boit le café et discute."),
], [
    (1, m(None, 'Evening on the baraza. The coffee seller pours tiny cups. What is he selling?', 'Le soir sur le baraza. Le vendeur verse de petites tasses. Que vend-il ?', 'Coffee',
          ['Coffee', 'Water', 'Milk', 'Juice'], ['Du café', "De l'eau", 'Du lait', 'Du jus'],
          ex='On the coast, kahawa is strong black coffee with cardamom, poured from a long-spouted pot into tiny cups.',
          exf="Sur la côte, le kahawa est un café noir fort à la cardamome, versé d'une cafetière à long bec dans de petites tasses.")),
    (4, act(None, 'Lete tende, tafadhali.', 'kola', 'elder', ['water', 'sit', 'come'], 'Dates go with the coffee: bring them.', "Les dattes vont avec le café : apporte-les.")),
    (8, m(None, 'Mzee Bakari sips: "Kahawa ni moto!" What does he say?', 'Mzee Bakari boit : « Kahawa ni moto ! » Que dit-il ?', 'The coffee is hot!',
          ['The coffee is hot!', 'The coffee is cold!', 'The coffee is sweet!', 'The coffee is gone!'],
          ['Le café est chaud !', 'Le café est froid !', 'Le café est sucré !', "Il n'y a plus de café !"], talk=talk('elder', 'Kahawa ni moto!', False))),
    (12, act(None, 'Lete kikombe cha maji.', 'water', 'woman', ['kola', 'sit', 'come'], '"Kikombe cha maji" = a cup of water.', "« Kikombe cha maji » = une tasse d'eau.")),
    (16, m(None, 'Zawadi tastes the kashata: "Tamu sana!" What does she think?', 'Zawadi goûte le kashata : « Tamu sana ! » Qu\'en pense-t-elle ?', 'It is very sweet',
           ['It is very sweet', 'It is very hot', 'It is very old', 'It is very big'], ['C\'est très sucré', "C'est très chaud", "C'est très vieux", "C'est très gros"],
           talk=talk('woman', 'Tamu sana!', False))),
    (19, act(None, 'Kaa barazani nasi.', 'sit', 'elder', ['stand', 'come', 'water'], '"Kaa barazani nasi" = sit on the baraza with us.', "« Kaa barazani nasi » = assieds-toi sur le baraza avec nous.")),
])

A = 'sw-k2a4-'
A4 = topic(A, [
    ('Ngoma', 'Drum, dance', 'Tambour, danse', '"Ngoma" = the drum, and the dance and music that go with it.', "« Ngoma » = le tambour, et la danse et la musique qui vont avec."),
    ('Cheza', 'Dance, play', 'Danse, joue', None, None),
    ('Piga', 'Beat, hit', 'Frappe', None, None),
    ('Wimbo', 'Song', 'Chanson', None, None),
    ('Imba', 'Sing', 'Chante', None, None),
    ('Furaha', 'Joy', 'Joie', None, None),
], [
    (1, m(None, 'Hamisi brings his tall drum to the baraza. What is it called?', 'Hamisi apporte son grand tambour sur le baraza. Comment s\'appelle-t-il ?', 'Ngoma',
          ['Ngoma', 'Wimbo', 'Kahawa', 'Baraza'])),
    (4, act(None, 'Simama!', 'stand', 'obinna', ['sit', 'left', 'water'], '"Simama" = stand up.', "« Simama » = lève-toi.", seated=True)),
    (7, act(None, 'Njoo hapa!', 'come', 'obinna', ['sit', 'right', 'kola'], '"Njoo hapa" = come here.', "« Njoo hapa » = viens ici.")),
    (10, act(None, 'Nenda kulia!', 'right', 'obinna', ['left', 'sit', 'water'], '"Nenda kulia" = go to the right.', "« Nenda kulia » = va à droite.")),
    (13, act(None, 'Nenda kushoto!', 'left', 'obinna', ['right', 'sit', 'kola'], '"Nenda kushoto" = go to the left.', "« Nenda kushoto » = va à gauche.")),
    (16, act(None, 'Cheza ngoma!', 'dance', 'obinna', ['sit', 'left', 'right'], '"Cheza ngoma" = dance (to the drum)!', "« Cheza ngoma » = danse (au tambour) !")),
    (19, act(None, 'Vizuri! Kaa sasa.', 'sit', 'obinna', ['stand', 'dance', 'water'], '"Sasa" = now.', "« Sasa » = maintenant.")),
])

A5 = revision('sw-k2a5-', [A1, A2, A3, A4])

A6 = day('sw-k2a6-', [
    (1, m(None, 'A whole evening at Mzee Bakari\'s. At the door you say:', 'Toute une soirée chez Mzee Bakari. À la porte, tu dis :', 'Hodi!',
          ['Hodi!', 'Poa!', 'Lala salama!', 'Kwa herini!'], talk=talk('elder', 'Karibu ndani!', True))),
    (3, ty(None, 'Greet the elder with respect.', "Salue l'ancien avec respect.", 'Shikamoo', talk=talk('elder', 'Karibu, mwanangu.', True, 'Marahaba!'))),
    (5, act(None, 'Kaa kitako.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit when you are told.', "Assieds-toi quand on te le dit.")),
    (8, act(None, 'Lete tende kwa wageni.', 'kola', 'woman', ['water', 'sit', 'come'], '"Kwa wageni" = for the guests.', "« Kwa wageni » = pour les invités.")),
    (11, act(None, 'Naomba maji.', 'water', 'elder', ['kola', 'sit', 'come'], 'The elder asks for water.', "L'ancien demande de l'eau.")),
    (14, act(None, 'Simama! Cheza ngoma!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Hamisi plays: dance!', "Hamisi joue : danse !")),
    (17, m(None, 'The elder thanks you: "Asante, mwanangu." What do you answer?', "L'ancien te remercie : « Asante, mwanangu. » Que réponds-tu ?", 'Si kitu, Mzee',
           ['Si kitu, Mzee', 'Hodi, Mzee', 'Mambo, Mzee', 'Pole, Mzee'])),
    (20, m(None, 'You leave. The elder says "Kwa heri, mgeni wangu." Who is "mgeni wangu"?', 'Tu pars. L\'ancien dit « Kwa heri, mgeni wangu. » Qui est « mgeni wangu » ?', 'You, his guest',
           ['You, his guest', 'His wife', 'His dog', 'The drummer'], ['Toi, son invité', 'Sa femme', 'Son chien', 'Le tambourineur'],
           talk=talk('elder', 'Kwa heri, mgeni wangu.', True, 'Kwa heri, Mzee!'))),
], [A1, A2, A3, A4])

A7 = boss('sw-k2a7-',
          m(None, "The elder's test. You arrive while Mzee Bakari and two friends sit on the baraza. What do you say?", "L'épreuve de l'ancien. Tu arrives quand Mzee Bakari et deux amis sont assis sur le baraza. Que dis-tu ?",
            'Shikamoo, wazee', ['Shikamoo, wazee', 'Mambo, wazee', 'Poa', 'Kwa heri'],
            ex='"Wazee" = elders (more than one). Shikamoo to elders, always.', exf="« Wazee » = les anciens (plusieurs). Shikamoo aux anciens, toujours.",
            talk=talk('elder', 'Marahaba! Karibu.', True, 'Asante!')),
          m(None, 'Mzee Bakari: "Wewe ni mwenye adabu!" What are you?', "Mzee Bakari : « Wewe ni mwenye adabu ! » Que es-tu ?", 'Well-mannered',
            ['Well-mannered', 'Hungry', 'Late', 'Lost'], ['Bien élevé', 'Affamé', 'En retard', 'Perdu'],
            ex='"Mwenye adabu" = one with good manners: your title for this stage!', exf="« Mwenye adabu » = qui a de bonnes manières : ton titre !",
            talk=talk('elder', 'Vizuri! Wewe ni mwenye adabu!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('sw-k2a-1', 'Hodi! Karibu ndani: at the elder\'s door', "Hodi ! Karibu ndani : à la porte de l'ancien", A1),
      ('sw-k2a-2', 'Naomba, asante: asking and thanking', 'Naomba, asante : demander et remercier', A2),
      ('sw-k2a-3', 'Kahawa barazani: coffee on the baraza', 'Kahawa barazani : le café sur le baraza', A3),
      ('sw-k2a-4', "Ngoma ya Hamisi: Hamisi's drum", 'Ngoma ya Hamisi : le tambour de Hamisi', A4),
      ('sw-k2a-5', "Revision: the elder's chest", "Révision : le coffre de l'ancien", A5),
      ('sw-k2a-6', 'Jioni kwa Mzee: an evening at the elder\'s', "Jioni kwa Mzee : une soirée chez l'ancien", A6),
      ('sw-k2a-7', "Mtihani wa Mzee Bakari: the elder's test", "Mtihani wa Mzee Bakari : l'épreuve de l'ancien", A7)]

# ══ Section 2: questions and answers ═══════════════════════════════════════════════════════════════
A = 'sw-k2b1-'
B1 = topic(A, [
    ('Nani?', 'Who?', 'Qui ?', None, None),
    ('Nini?', 'What?', 'Quoi ?', None, None),
    ('Huyu ni nani?', 'Who is this?', 'Qui est-ce ?', '"Huyu" = this (person).', "« Huyu » = celui-ci (une personne)."),
    ('Hiki ni nini?', 'What is this?', "Qu'est-ce que c'est ?", '"Hiki" = this (thing).', "« Hiki » = ceci (une chose)."),
    ('Huyu ni rafiki yangu', 'This is my friend', "C'est mon ami", None, None),
    ('Hiki ni kiti', 'This is a chair', "C'est une chaise", None, None),
], [
    (1, m(None, 'Juma points at Hamisi. What is he asking?', 'Juma montre Hamisi du doigt. Que demande-t-il ?', 'Who is this?',
          ['Who is this?', 'What is this?', 'Where is he?', 'How many?'], ['Qui est-ce ?', "Qu'est-ce que c'est ?", 'Où est-il ?', 'Combien ?'],
          talk=talk('ugo', 'Huyu ni nani?', False, 'Ni Hamisi!'))),
    (5, m(None, 'Zawadi holds up a cup: "Hiki ni nini?" Answer:', 'Zawadi montre une tasse : « Hiki ni nini ? » Réponds :', 'Ni kikombe',
          ['Ni kikombe', 'Ni kiti', 'Ni mlango', 'Ni taa'], talk=talk('woman', 'Hiki ni nini?'))),
    (9, m(None, '"Huyu" or "hiki": which one for a person?', '« Huyu » ou « hiki » : lequel pour une personne ?', 'Huyu',
          ['Huyu', 'Hiki', 'Both', 'Neither'], ['Huyu', 'Hiki', 'Les deux', 'Aucun'],
          ex='Swahili nouns come in classes: people (huyu, mtu) and things like kiti / kikombe (hiki). The word for "this" changes with the class.',
          exf="Les noms swahili sont en classes : les personnes (huyu, mtu) et des choses comme kiti / kikombe (hiki). Le mot « ce » change avec la classe.")),
    (13, act(None, 'Lete kile kikombe.', 'water', 'elder', ['kola', 'sit', 'come'], '"Kile" = that (thing).', "« Kile » = cela (une chose).")),
    (17, ty(None, 'Ask: "What is this?"', "Demande : « Qu'est-ce que c'est ? »", 'Hiki ni nini')),
])

A = 'sw-k2b2-'
B2 = topic(A, [
    ('Wapi?', 'Where?', 'Où ?', None, None),
    ('Iko wapi?', 'Where is it?', 'Où est-il ?', '"Iko wapi?" = where is it (a thing in class n-, like shule, nyumba).', "« Iko wapi ? » = où est-ce ?"),
    ('Mbele', 'In front, ahead', 'Devant', None, None),
    ('Karibu na', 'Near', 'Près de', '"Karibu na" = near to (karibu also = welcome).', "« Karibu na » = près de (karibu = aussi bienvenue)."),
    ('Mbali', 'Far', 'Loin', None, None),
    ('Unaenda wapi?', 'Where are you going?', 'Où vas-tu ?', None, None),
], [
    (2, road(None, 'Soko liko mbele. Nenda!', 'straight', 'The market is ahead: "liko mbele" = it is in front.', "Le marché est devant : « liko mbele » = il est devant.")),
    (5, m(None, 'Juma asks "Unaenda wapi?" What does he want to know?', 'Juma demande « Unaenda wapi ? » Que veut-il savoir ?', 'Where you are going',
          ['Where you are going', 'Who you are', 'What you eat', 'When you sleep'], ['Où tu vas', 'Qui tu es', 'Ce que tu manges', 'Quand tu dors'],
          talk=talk('ugo', 'Unaenda wapi?', False, 'Sokoni!'))),
    (8, road(None, 'Shule iko kulia.', 'right', 'The school is on the right.', "L'école est à droite.")),
    (11, road(None, 'Nyumbani ni kushoto.', 'left', 'Home is to the left.', "La maison est à gauche.")),
    (14, m(None, '"Soko ni mbali?" "Hapana, ni karibu." Is the market far?', '« Soko ni mbali ? » « Hapana, ni karibu. » Le marché est-il loin ?', 'No, it is near',
           ['No, it is near', 'Yes, very far', 'It is closed', 'It is behind you'], ['Non, il est près', 'Oui, très loin', "Il est fermé", "Il est derrière toi"])),
    (17, road(None, 'Hapana! Rudi nyuma.', 'back', '"Rudi nyuma" = go back.', "« Rudi nyuma » = reviens en arrière.")),
])

A = 'sw-k2b3-'
B3 = topic(A, [
    ('Ngapi?', 'How many?', 'Combien ?', '"-ngapi" = how many; it takes the class prefix: viazi vingapi? (how many sweet potatoes?)', "« -ngapi » = combien ; il prend le préfixe : viazi vingapi ?"),
    ('Kimoja', 'One (thing)', 'Un (objet)', '"Kimoja" = one, for a ki- thing: kiazi kimoja.', "« Kimoja » = un, pour un objet en ki- : kiazi kimoja."),
    ('Viwili', 'Two (things)', 'Deux (objets)', '"Viwili" = two, for vi- things: viazi viwili.', "« Viwili » = deux, pour des objets en vi- : viazi viwili."),
    ('Vitatu', 'Three (things)', 'Trois (objets)', None, None),
    ('Vinne', 'Four (things)', 'Quatre (objets)', None, None),
    ('Vitano', 'Five (things)', 'Cinq (objets)', None, None),
    ('Viazi', 'Sweet potatoes', 'Patates douces', None, None),
], [
    (2, count(None, 'Nipe kiazi kimoja.', 1, 'elder', '"Kimoja" = one: kiazi kimoja = one sweet potato. The number comes AFTER the thing.',
              "« Kimoja » = un : kiazi kimoja = une patate douce. Le nombre vient APRÈS la chose.")),
    (5, count(None, 'Nipe viazi viwili.', 2, 'woman', 'Viazi viwili = two sweet potatoes (mbili becomes viwili with vi- things).', "Viazi viwili = deux patates douces.")),
    (8, count(None, 'Viazi vitatu, tafadhali.', 3, 'ugo', 'Viazi vitatu = three sweet potatoes.', "Viazi vitatu = trois patates douces.")),
    (11, m(None, 'Why "viwili" and not "mbili" with viazi?', 'Pourquoi « viwili » et pas « mbili » avec viazi ?', 'The number takes the vi- of viazi',
           ['The number takes the vi- of viazi', 'It is a mistake', 'It means three', 'It is the past tense'],
           ['Le nombre prend le vi- de viazi', "C'est une erreur", 'Ça veut dire trois', "C'est le passé"],
           ex='In Swahili the number agrees with the noun: viazi viwili, vitatu, vinne, vitano. With other classes it is ndizi mbili, watoto wawili.',
           exf="En swahili, le nombre s'accorde avec le nom : viazi viwili, vitatu, vinne, vitano. Avec d'autres classes : ndizi mbili, watoto wawili.")),
    (14, count(None, 'Nataka viazi vinne.', 4, 'elder', '"Nataka" = I want. Viazi vinne = four sweet potatoes.', "« Nataka » = je veux. Viazi vinne = quatre patates douces.")),
    (18, count(None, 'Lete viazi vitano.', 5, 'woman', 'Viazi vitano = five sweet potatoes.', "Viazi vitano = cinq patates douces.")),
])

A = 'sw-k2b4-'
B4 = topic(A, [
    ('Lini?', 'When?', 'Quand ?', None, None),
    ('Kwa nini?', 'Why?', 'Pourquoi ?', '"Kwa nini" = for what: why.', "« Kwa nini » = pour quoi : pourquoi."),
    ('Kwa sababu', 'Because', 'Parce que', None, None),
    ('Nini kimetokea?', 'What happened?', "Qu'est-ce qui s'est passé ?", None, None),
    ('Mvua', 'Rain', 'Pluie', None, None),
    ('Saa ngapi?', 'What time?', 'Quelle heure ?', '"Saa" = hour, clock; "saa ngapi?" = what time?', "« Saa » = heure ; « saa ngapi ? » = quelle heure ?"),
], [
    (1, m(None, 'Zawadi sees Juma wet through. What does she ask?', 'Zawadi voit Juma tout mouillé. Que demande-t-elle ?', 'What happened?',
          ['What happened?', 'Where are you going?', 'What time is it?', 'Who is this?'],
          ["Qu'est-ce qui s'est passé ?", 'Où vas-tu ?', 'Quelle heure est-il ?', 'Qui est-ce ?'], talk=talk('woman', 'Nini kimetokea?', False, 'Mvua!'))),
    (5, m(None, '"Kwa nini umechelewa?" "Kwa sababu ya mvua." Why is Juma late?', '« Kwa nini umechelewa ? » « Kwa sababu ya mvua. » Pourquoi Juma est-il en retard ?', 'Because of the rain',
          ['Because of the rain', 'Because he slept', 'Because of the drum', 'Because he ate'],
          ['À cause de la pluie', "Parce qu'il a dormi", 'À cause du tambour', "Parce qu'il a mangé"],
          talk=talk('ugo', 'Kwa sababu ya mvua.', False))),
    (10, m(None, 'Mzee Bakari asks "Utarudi lini?" What does he want to know?', 'Mzee Bakari demande « Utarudi lini ? » Que veut-il savoir ?', 'When you will come back',
           ['When you will come back', 'Why you came', 'Where you live', 'What you want'], ['Quand tu reviendras', 'Pourquoi tu es venu', 'Où tu habites', 'Ce que tu veux'],
           talk=talk('elder', 'Utarudi lini?', False, 'Kesho!'))),
    (14, act(None, 'Mvua inakuja! Lete kikapu.', 'basket', 'woman', ['sit', 'water', 'kola'], '"Mvua inakuja" = the rain is coming: bring the basket in.', "« Mvua inakuja » = la pluie arrive : rentre le panier.")),
    (18, ty(None, 'Ask Juma: "Why?"', 'Demande à Juma : « Pourquoi ? »', 'Kwa nini')),
])

B5 = revision('sw-k2b5-', [B1, B2, B3, B4])

B6 = day('sw-k2b6-', [
    (1, m(None, 'A day of questions. A new boy sits on the baraza. Ask Juma:', 'Une journée de questions. Un nouveau garçon est sur le baraza. Demande à Juma :', 'Huyu ni nani?',
          ['Huyu ni nani?', 'Hiki ni nini?', 'Iko wapi?', 'Saa ngapi?'])),
    (4, road(None, 'Shule iko kulia.', 'right', 'School: on the right.', "L'école : à droite.")),
    (7, count(None, 'Nipe viazi viwili.', 2, 'woman', 'Two sweet potatoes.', "Deux patates douces.")),
    (10, road(None, 'Soko liko mbele. Nenda!', 'straight', 'Market: straight on.', "Le marché : tout droit.")),
    (13, m(None, 'Mvua! Zawadi asks "Nini kimetokea?" Juma answers "Mvua inanyesha." What is happening?', 'Mvua ! Zawadi demande « Nini kimetokea ? » Juma répond « Mvua inanyesha. » Que se passe-t-il ?',
           'It is raining', ['It is raining', 'It is night', 'It is hot', 'It is market day'], ['Il pleut', "C'est la nuit", 'Il fait chaud', "C'est jour de marché"])),
    (16, count(None, 'Nataka viazi vitatu.', 3, 'elder', 'Three sweet potatoes for Mzee Bakari.', "Trois patates douces pour Mzee Bakari.")),
    (19, m(None, 'You want to know the time. What do you ask?', "Tu veux savoir l'heure. Que demandes-tu ?", 'Saa ngapi?',
           ['Saa ngapi?', 'Kwa nini?', 'Huyu ni nani?', 'Unaenda wapi?'])),
], [B1, B2, B3, B4])

B7 = boss('sw-k2b7-',
          m(None, 'The question test. Mzee Bakari holds a sweet potato: "Hiki ni nini?"', "L'épreuve des questions. Mzee Bakari tient une patate douce : « Hiki ni nini ? »", 'Ni kiazi',
            ['Ni kiazi', 'Ni kikombe', 'Ni kiti', 'Ni ngoma'], talk=talk('elder', 'Hiki ni nini?', False, 'Vizuri!')),
          m(None, 'The elder laughs: "Unauliza vizuri!" What does he say?', "L'ancien rit : « Unauliza vizuri ! » Que dit-il ?", 'You ask good questions!',
            ['You ask good questions!', 'You talk too much!', 'You are late!', 'You are hungry!'],
            ['Tu poses de bonnes questions !', 'Tu parles trop !', 'Tu es en retard !', 'Tu as faim !'], talk=talk('elder', 'Unauliza vizuri!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('sw-k2b-1', 'Nani? Nini? Who and what', 'Nani ? Nini ? Qui et quoi', B1),
      ('sw-k2b-2', 'Iko wapi? Where is it?', 'Iko wapi ? Où est-ce ?', B2),
      ('sw-k2b-3', 'Ngapi? Counting things', 'Ngapi ? Compter les choses', B3),
      ('sw-k2b-4', 'Lini? Kwa nini? When and why', 'Lini ? Kwa nini ? Quand et pourquoi', B4),
      ('sw-k2b-5', 'Revision: the question chest', 'Révision : le coffre des questions', B5),
      ('sw-k2b-6', 'Siku ya maswali: a day of questions', 'Siku ya maswali : une journée de questions', B6),
      ('sw-k2b-7', 'Mtihani wa maswali: the question test', "Mtihani wa maswali : l'épreuve des questions", B7)]

# ══ Section 3: methali (proverbs) ══════════════════════════════════════════════════════════════════
A = 'sw-k2c1-'
C1 = topic(A, [
    ('Methali', 'Proverb', 'Proverbe', '"Methali" = a proverb: short wise words the elders use to teach.', "« Methali » = un proverbe : des mots sages que les anciens utilisent pour enseigner."),
    ('Hekima', 'Wisdom', 'Sagesse', None, None),
    ('Maana', 'Meaning', 'Sens', None, None),
    ('Sikiliza', 'Listen', 'Écoute', None, None),
    ('Haba na haba', 'Little by little', 'Petit à petit', None, None),
    ('Hujaza', 'Fills', 'Remplit', None, None),
    ('Kibaba', 'Small measure (cup)', 'Petite mesure', '"Kibaba" = a small measure for grain.', "« Kibaba » = une petite mesure pour le grain."),
], [
    (1, m(None, 'Mzee Bakari: "Sikiliza methali hii." What will he tell you?', 'Mzee Bakari : « Sikiliza methali hii. » Que va-t-il te dire ?', 'A proverb',
          ['A proverb', 'A joke', 'A price', 'A name'], ['Un proverbe', 'Une blague', 'Un prix', 'Un nom'], talk=talk('elder', 'Sikiliza methali hii, mwanangu.', False))),
    (4, m(None, '"Haba na haba hujaza kibaba." What does it teach?', '« Haba na haba hujaza kibaba. » Qu\'est-ce que ça enseigne ?', 'Small steps add up',
          ['Small steps add up', 'Eat quickly', 'Never share', 'Buy big things'], ['Les petits pas s\'additionnent', 'Mange vite', 'Ne partage jamais', 'Achète de grandes choses'],
          ex='"Little by little fills the measure": save, learn and work a bit every day.', exf="« Petit à petit on remplit la mesure » : épargne, apprends et travaille un peu chaque jour.",
          talk=talk('elder', 'Haba na haba hujaza kibaba.', False))),
    (8, m(None, 'You learn five new words every day. Which methali fits?', 'Tu apprends cinq mots chaque jour. Quel methali convient ?', 'Haba na haba hujaza kibaba',
          ['Haba na haba hujaza kibaba', 'Kwa heri', 'Karibu ndani', 'Habari za asubuhi'])),
    (12, act(None, 'Sikiliza na ukae.', 'sit', 'elder', ['stand', 'come', 'water'], '"Sikiliza na ukae" = listen and sit down.', "« Sikiliza na ukae » = écoute et assieds-toi.")),
    (16, m(None, 'What is "maana" of a methali?', 'Qu\'est-ce que la « maana » d\'un methali ?', 'Its meaning', ['Its meaning', 'Its price', 'Its sound', 'Its writer'],
           ['Son sens', 'Son prix', 'Son son', 'Son auteur'])),
])

A = 'sw-k2c2-'
C2 = topic(A, [
    ('Pole pole', 'Slowly', 'Doucement', None, None),
    ('Mwendo', 'Journey, the way', 'Le chemin, la marche', None, None),
    ('Haraka', 'Hurry, fast', 'Vite', None, None),
    ('Baraka', 'Blessing', 'Bénédiction', None, None),
    ('Subira', 'Patience', 'Patience', None, None),
    ('Huvuta', 'Pulls, brings', 'Attire', None, None),
], [
    (1, m(None, '"Pole pole ndio mwendo." What does it say?', '« Pole pole ndio mwendo. » Que dit-il ?', 'Slowly is the way to go',
          ['Slowly is the way to go', 'Run to the market', 'Sleep early', 'Speak loudly'], ['Doucement, c\'est la bonne façon', 'Cours au marché', 'Dors tôt', 'Parle fort'],
          ex='"Slowly slowly is the way": steady work gets you there.', exf="« Doucement, c'est le chemin » : le travail régulier mène au but.",
          talk=talk('elder', 'Pole pole ndio mwendo.', False))),
    (5, m(None, '"Haraka haraka haina baraka." What does it warn?', '« Haraka haraka haina baraka. » Contre quoi met-il en garde ?', 'Rushing brings no blessing',
          ['Rushing brings no blessing', 'Blessings come fast', 'Hurry to eat', 'Never walk'], ['Se presser n\'apporte rien de bon', 'Les bénédictions viennent vite', 'Dépêche-toi de manger', 'Ne marche jamais'],
          ex='"Hurry hurry has no blessing": do things carefully.', exf="« Vite vite n'a pas de bénédiction » : fais les choses avec soin.")),
    (9, m(None, '"Subira huvuta heri." What brings good fortune?', '« Subira huvuta heri. » Qu\'est-ce qui attire la chance ?', 'Patience',
          ['Patience', 'Money', 'Speed', 'Noise'], ['La patience', "L'argent", 'La vitesse', 'Le bruit'],
          ex='"Patience pulls good fortune": wait well and good things come.', exf="« La patience attire le bonheur » : sache attendre."),),
    (13, act(None, 'Pole pole! Kaa chini.', 'sit', 'woman', ['stand', 'come', 'water'], '"Kaa chini" = sit down.', "« Kaa chini » = assieds-toi.")),
    (17, m(None, 'Juma runs and spills the coffee. Which methali does Mzee say?', 'Juma court et renverse le café. Quel methali dit Mzee ?', 'Haraka haraka haina baraka',
           ['Haraka haraka haina baraka', 'Haba na haba hujaza kibaba', 'Karibu ndani', 'Lala salama'])),
])

A = 'sw-k2c3-'
C3 = topic(A, [
    ('Kidole', 'Finger', 'Doigt', None, None),
    ('Umoja', 'Unity', 'Unité', None, None),
    ('Nguvu', 'Strength', 'Force', None, None),
    ('Pamoja', 'Together', 'Ensemble', None, None),
    ('Saidia', 'Help', 'Aide', None, None),
    ('Chawa', 'Louse', 'Pou', None, None),
], [
    (1, m(None, '"Kidole kimoja hakivunji chawa." What does it mean?', '« Kidole kimoja hakivunji chawa. » Que veut-il dire ?', 'We need each other',
          ['We need each other', 'Fingers are small', 'Wash your hands', 'Count to one'], ["Nous avons besoin les uns des autres", 'Les doigts sont petits', 'Lave-toi les mains', "Compte jusqu'à un"],
          ex='"One finger cannot crush a louse": alone you can do little, together you can do a lot.',
          exf="« Un doigt seul n'écrase pas un pou » : seul on fait peu, ensemble on fait beaucoup.", talk=talk('elder', 'Kidole kimoja hakivunji chawa.', False))),
    (5, m(None, '"Umoja ni nguvu." What is strength?', '« Umoja ni nguvu. » Qu\'est-ce que la force ?', 'Unity', ['Unity', 'Money', 'Speed', 'Food'],
          ['L\'unité', "L'argent", 'La vitesse', 'La nourriture'], ex='"Umoja ni nguvu, utengano ni udhaifu" = unity is strength, division is weakness.',
          exf="« Umoja ni nguvu, utengano ni udhaifu » = l'unité est une force, la division une faiblesse.")),
    (9, act(None, 'Tusaidiane! Beba kikapu.', 'basket', 'woman', ['sit', 'water', 'kola'], '"Tusaidiane" = let us help each other.', "« Tusaidiane » = aidons-nous.")),
    (13, m(None, 'Juma and Hamisi carry the heavy drum together. Which word fits?', 'Juma et Hamisi portent ensemble le lourd tambour. Quel mot convient ?', 'Pamoja',
           ['Pamoja', 'Haraka', 'Mbali', 'Kesho'])),
    (17, act(None, 'Njoo, tufanye pamoja.', 'come', 'ugo', ['sit', 'stand', 'kola'], '"Tufanye pamoja" = let us do it together.', "« Tufanye pamoja » = faisons-le ensemble.")),
])

A = 'sw-k2c4-'
C4 = topic(A, [
    ('Mgeni njoo', 'Guest, come', 'Invité, viens', None, None),
    ('Mwenyeji apone', 'So the host may prosper', "Pour que l'hôte prospère", None, None),
    ('Mkuu', 'Elder, chief', 'Aîné, chef', None, None),
    ('Huvunjika', 'Gets broken', 'Se casse', None, None),
    ('Guu', 'Leg', 'Jambe', None, None),
    ('Heshima', 'Respect', 'Respect', None, None),
], [
    (1, m(None, '"Mgeni njoo, mwenyeji apone." What does it say about guests?', '« Mgeni njoo, mwenyeji apone. » Que dit-il des invités ?', 'A guest brings good to the home',
          ['A guest brings good to the home', 'Guests must pay', 'Never open the door', 'Guests eat too much'],
          ["Un invité apporte du bien à la maison", 'Les invités doivent payer', "N'ouvre jamais la porte", 'Les invités mangent trop'],
          ex='"Guest, come, so the host may prosper": welcoming people is a blessing on the coast.', exf="« Invité, viens, pour que l'hôte prospère » : accueillir est une bénédiction.",
          talk=talk('elder', 'Mgeni njoo, mwenyeji apone!', True))),
    (5, m(None, '"Asiyesikia la mkuu huvunjika guu." Who breaks a leg?', '« Asiyesikia la mkuu huvunjika guu. » Qui se casse la jambe ?', 'Whoever does not listen to the elder',
          ['Whoever does not listen to the elder', 'Whoever runs to school', 'Whoever drinks coffee', 'Whoever dances'],
          ["Celui qui n'écoute pas l'ancien", "Celui qui court à l'école", 'Celui qui boit du café', 'Celui qui danse'],
          ex='"Who does not hear the elder breaks a leg": listen to advice.', exf="« Qui n'écoute pas l'aîné se casse la jambe » : écoute les conseils.")),
    (9, act(None, 'Mgeni amefika. Lete tende.', 'kola', 'woman', ['water', 'sit', 'come'], '"Mgeni amefika" = a guest has arrived.', "« Mgeni amefika » = un invité est arrivé.")),
    (13, m(None, 'Juma greets the elder with Shikamoo and stands up. What is he showing?', "Juma salue l'ancien avec Shikamoo et se lève. Que montre-t-il ?", 'Heshima',
           ['Heshima', 'Haraka', 'Mvua', 'Kahawa'], ex='"Heshima" = respect: greeting first and standing up for an elder.', exf="« Heshima » = respect : saluer d'abord et se lever pour un ancien.")),
    (17, act(None, 'Kaa, mgeni wangu.', 'sit', 'elder', ['stand', 'come', 'water'], 'The elder honours the guest.', "L'ancien honore l'invité.")),
])

C5 = revision('sw-k2c5-', [C1, C2, C3, C4])

C6 = day('sw-k2c6-', [
    (1, m(None, 'Evening of methali on the baraza. Mzee Bakari says "Sikilizeni!" Who must listen?', 'Soirée de methali sur le baraza. Mzee Bakari dit « Sikilizeni ! » Qui doit écouter ?', 'Everyone (all of you)',
          ['Everyone (all of you)', 'Only Juma', 'Nobody', 'The drum'], ['Tout le monde (vous tous)', 'Seulement Juma', 'Personne', 'Le tambour'],
          ex='"-ni" at the end = to many: sikiliza -> sikilizeni.', exf="« -ni » à la fin = à plusieurs : sikiliza -> sikilizeni.", talk=talk('elder', 'Sikilizeni, wanangu!', True))),
    (4, act(None, 'Kaa barazani.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit on the baraza.', "Assieds-toi sur le baraza.")),
    (8, m(None, 'Juma wants to learn all of Swahili in one day. Mzee says:', 'Juma veut apprendre tout le swahili en un jour. Mzee dit :', 'Pole pole ndio mwendo',
          ['Pole pole ndio mwendo', 'Mgeni njoo, mwenyeji apone', 'Kwa heri', 'Habari za jioni'])),
    (12, act(None, 'Mgeni amefika. Lete tende.', 'kola', 'woman', ['water', 'sit', 'come'], 'A guest: bring dates.', "Un invité : apporte des dattes.")),
    (16, m(None, 'Hamisi cannot lift the drum alone. Mzee says:', 'Hamisi ne peut pas soulever le tambour seul. Mzee dit :', 'Kidole kimoja hakivunji chawa',
           ['Kidole kimoja hakivunji chawa', 'Haraka haraka haina baraka', 'Lala salama', 'Hodi'])),
    (19, act(None, 'Tusaidiane! Beba kikapu.', 'basket', 'woman', ['sit', 'water', 'kola'], 'Help each other.', "Aidez-vous.")),
], [C1, C2, C3, C4])

C7 = boss('sw-k2c7-',
          m(None, 'The methali test. You save one shilling a day. Which methali?', "L'épreuve des methali. Tu économises un shilling par jour. Quel methali ?", 'Haba na haba hujaza kibaba',
            ['Haba na haba hujaza kibaba', 'Haraka haraka haina baraka', 'Mgeni njoo, mwenyeji apone', 'Pole pole ndio mwendo'],
            talk=talk('elder', 'Sema methali, mwanangu.', False, 'Vizuri!')),
          m(None, 'Mzee Bakari: "Una hekima!" What do you have?', "Mzee Bakari : « Una hekima ! » Qu'as-tu ?", 'Wisdom', ['Wisdom', 'A drum', 'A cold', 'Money'],
            ['De la sagesse', 'Un tambour', 'Un rhume', "De l'argent"], talk=talk('elder', 'Una hekima, mwanangu!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('sw-k2c-1', 'Methali: what proverbs are', 'Methali : ce que sont les proverbes', C1),
      ('sw-k2c-2', 'Pole pole ndio mwendo: slowly is the way', "Pole pole ndio mwendo : doucement, c'est le chemin", C2),
      ('sw-k2c-3', 'Umoja ni nguvu: unity is strength', "Umoja ni nguvu : l'unité fait la force", C3),
      ('sw-k2c-4', 'Mgeni njoo: guests and elders', 'Mgeni njoo : invités et anciens', C4),
      ('sw-k2c-5', 'Revision: the methali chest', 'Révision : le coffre des methali', C5),
      ('sw-k2c-6', 'Jioni ya methali: an evening of proverbs', 'Jioni ya methali : une soirée de proverbes', C6),
      ('sw-k2c-7', 'Mtihani wa methali: the proverb test', "Mtihani wa methali : l'épreuve des proverbes", C7)]

if __name__ == '__main__':
    sk.write(START, END, 2, {1: S1, 2: S2, 3: S3})
