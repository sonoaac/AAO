"""Twi stage 2, Ahemfie (Nana Owusu's palace): 3 sections x 7 lessons (12/14, notes/twi-plan.md).
  1 At the palace (Akwaaba / Tena ase, water first for a guest, the ɔkyeame, bese (kola) for guests, Kofi's atumpan + adowa)
  2 Questions and answers (hwan / ɛdeɛn, ɛhe + crossroads, ahe + counting yams, ɛberɛ bɛn / adɛn / ɛfiri sɛ)
  3 Mmebusɛm: proverbs (Tikoro nkɔ agyina, Obi nkyerɛ abɔfra Nyame, Sankofa, Dua koro gye mframa a ebu,
    Abɔfra bɔ nwa na ɔmmɔ akyekyedeɛ)
Scenes: the palace veranda (act, scene 'obi'), the crossroads (road), counting yams at the palace (count).
Re-run AFTER twi_stage1.py:  python art/lessons/twi_stage2.py   (sources: art/TWI_RESEARCH.md; native review)"""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('tk', Path(__file__).resolve().parent / 'twi_kit.py')
tk = importlib.util.module_from_spec(spec); spec.loader.exec_module(tk)
m, ty, talk, road, act = tk.m, tk.ty, tk.talk, tk.road, tk.act
topic, day, revision, boss = tk.topic, tk.day, tk.revision, tk.boss
START, END = '  // >>> stage-2 (art/lessons/twi_stage2.py)', '  // <<< stage-2'


def count(i, line, n, npc, ex, exf):
    """`npc` asks for n yams on the palace veranda; the learner hands them over one by one, then gives."""
    lo = max(1, min(n - 1, 7))
    opts = [str(k) for k in range(lo, lo + 4)]
    who = tk.WHO[npc]
    return m(i, f'{who} asks: "{line}" Give the right number.', f'{who} demande : « {line} » Donne le bon nombre.',
             str(n), opts, opts, str(n), ex, exf, act={'scene': 'obi', 'line': line, 'npc': npc, 'count': 'yam'})


# ══ Section 1: at the palace ═════════════════════════════════════════════════════════════════════
A = 'tw-k2a1-'
A1 = topic(A, [
    ('Ahemfie', 'Palace', 'Palais', '"Ahemfie" = the chief\'s house, the palace (ɔhene = chief, fie = house).', "« Ahemfie » = la maison du chef, le palais."),
    ('Ɔhene', 'Chief, king', 'Chef, roi', None, None),
    ('Akwaaba', 'Welcome', 'Bienvenue', None, None),
    ('Tena ase', 'Sit down', 'Assieds-toi', '"Tena" = sit, stay; "ase" = down.', "« Tena » = s'asseoir, « ase » = en bas."),
    ('Ɔkyeame', 'Spokesman', 'Porte-parole', '"Ɔkyeame" = the chief\'s spokesman: you speak to the chief through him.', "« Ɔkyeame » = le porte-parole du chef : on parle au chef par lui."),
    ('Ɔhɔhoɔ', 'Visitor, guest', 'Visiteur, invité', None, None),
], [
    (1, m(None, 'You reach the palace. Nana Owusu greets you at the veranda. What does he say?', 'Tu arrives au palais. Nana Owusu te reçoit sous la véranda. Que dit-il ?',
          'Welcome', ['Welcome', 'Goodbye', 'Sorry', 'Go away'], ['Bienvenue', 'Au revoir', 'Pardon', 'Va-t-en'],
          talk=talk('elder', 'Akwaaba, me ba!', True, 'Medaase, Nana!'))),
    (4, act(None, 'Akwaaba. Tena ase.', 'sit', 'elder', ['stand', 'come', 'water'], 'The elder welcomes you and asks you to sit.',
            "L'ancien t'accueille et te demande de t'asseoir.")),
    (8, m(None, 'A guest sits down at an Akan house. What comes first?', 'Un invité s\'assoit dans une maison akan. Que vient-il en premier ?', 'Water to drink',
          ['Water to drink', 'A bill to pay', 'A song', 'A test'], ["De l'eau à boire", 'Une note à payer', 'Une chanson', 'Un examen'],
          ex='The host gives the guest water first, then asks "Amanneɛ bɛn?" = what news (why have you come)?',
          exf="L'hôte offre d'abord de l'eau, puis demande « Amanneɛ bɛn ? » = quelles nouvelles (pourquoi viens-tu) ?")),
    (11, act(None, 'Fa nsuo ma ɔhɔhoɔ no.', 'water', 'woman', ['sit', 'come', 'kola'], '"Fa nsuo ma ɔhɔhoɔ no" = give the guest water.', "« Fa nsuo ma ɔhɔhoɔ no » = donne de l'eau à l'invité.")),
    (14, m(None, 'You want to speak to the chief. Who carries your words to him?', 'Tu veux parler au chef. Qui lui porte tes mots ?', 'The spokesman',
          ['The spokesman', 'The drummer', 'The cook', 'Nobody'], ['Le porte-parole', 'Le tambourineur', 'Le cuisinier', 'Personne'],
          ex='The ɔkyeame holds a carved staff and speaks for the chief, both ways.', exf="L'ɔkyeame tient un bâton sculpté et parle pour le chef, dans les deux sens.")),
    (17, act(None, 'Bra ha, ɔhɔhoɔ.', 'come', 'woman', ['sit', 'stand', 'kola'], 'Ama calls the guest over: you!', "Ama appelle l'invité : toi !")),
])

A = 'tw-k2a2-'
A2 = topic(A, [
    ('Ma me', 'Give me', 'Donne-moi', None, None),
    ('Medaase pii', 'Thank you very much', 'Merci beaucoup', None, None),
    ('Ɛnnyɛ hwee', 'It is nothing', "Ce n'est rien", '"Ɛnnyɛ hwee" = it is nothing: the answer to thank you.', "« Ɛnnyɛ hwee » = ce n'est rien : la réponse à merci."),
    ('Bayerɛ', 'Yam', 'Igname', None, None),
    ('Fa bra', 'Bring it', 'Apporte-le', '"Fa ... bra" = take and come: bring.', "« Fa ... bra » = prends et viens : apporte."),
    ('Gye', 'Take, receive', 'Prends, reçois', None, None),
], [
    (1, act(None, 'Mepa wo kyɛw, ma me nsuo, me ba.', 'water', 'elder', ['sit', 'come', 'kola'], '"Ma me nsuo" = give me water: the elder asks politely.',
            "« Ma me nsuo » = donne-moi de l'eau : l'ancien demande poliment.")),
    (5, m(None, 'Nana says "Medaase pii!" What do you answer?', 'Nana dit « Medaase pii ! » Que réponds-tu ?', 'Ɛnnyɛ hwee',
          ['Ɛnnyɛ hwee', 'Akwaaba', 'Tena ase', 'Kafra'], talk=talk('elder', 'Medaase pii!', True, 'Ɛnnyɛ hwee, Nana!'))),
    (9, act(None, 'Mepa wo kyɛw, fa bayerɛ no bra.', 'giveyam', 'woman', ['water', 'sit', 'come'], '"Fa bayerɛ no bra" = bring the yam.', "« Fa bayerɛ no bra » = apporte l'igname.")),
    (13, m(None, 'Kwabena hands you a yam: "Gye!" What does he mean?', 'Kwabena te tend une igname : « Gye ! » Que veut-il dire ?', 'Take it',
          ['Take it', 'Throw it', 'Cook it', 'Sell it'], ['Prends-la', 'Lance-la', 'Cuis-la', 'Vends-la'], talk=talk('ugo', 'Gye!', False, 'Medaase!'))),
    (17, act(None, 'Mepa wo kyɛw, fa me kɛntɛn no.', 'basket', 'woman', ['sit', 'water', 'kola'], 'Help her: take her basket.', "Aide-la : prends son panier.")),
])

A = 'tw-k2a3-'
A3 = topic(A, [
    ('Bese', 'Kola nut', 'Noix de kola', '"Bese" = kola nut, shared with guests and elders.', "« Bese » = noix de kola, partagée avec les invités et les anciens."),
    ('Amanneɛ', 'News, the purpose of a visit', 'Nouvelles, but de la visite', None, None),
    ('Amanneɛ bɛn?', 'What news?', 'Quelles nouvelles ?', '"Amanneɛ bɛn?" = what news? The host asks after the water: why have you come?',
     "« Amanneɛ bɛn ? » = quelles nouvelles ? L'hôte demande après l'eau : pourquoi viens-tu ?"),
    ('Asomdwoeɛ', 'Peace', 'Paix', '"Asomdwoeɛ" = peace: "I come in peace" is the usual answer.', "« Asomdwoeɛ » = paix : « je viens en paix » est la réponse habituelle."),
    ('Nsuo', 'Water', 'Eau', None, None),
    ('Kuruwa', 'Cup', 'Tasse', None, None),
], [
    (2, m(None, 'Nana asks "Amanneɛ bɛn?" after your water. What is the polite answer?', 'Nana demande « Amanneɛ bɛn ? » après ton eau. Quelle est la réponse polie ?',
          'Asomdwoeɛ', ['Asomdwoeɛ', 'Ɛnnyɛ hwee', 'Da yie', 'Gye'],
          ex='"Asomdwoeɛ" = peace: I come in peace. Then you say why you came.', exf="« Asomdwoeɛ » = paix : je viens en paix. Puis tu dis pourquoi tu viens.",
          talk=talk('elder', 'Amanneɛ bɛn?', False, 'Ɛyɛ!'))),
    (5, act(None, 'Fa bese no bra.', 'kola', 'elder', ['water', 'sit', 'come'], '"Fa bese no bra" = bring the kola nut.', "« Fa bese no bra » = apporte la noix de kola.")),
    (10, act(None, 'Fa kuruwa nsuo bra.', 'water', 'woman', ['kola', 'sit', 'come'], '"Kuruwa nsuo" = a cup of water.', "« Kuruwa nsuo » = une tasse d'eau.")),
    (14, m(None, 'Nana breaks the kola nut. What does sharing it mean?', 'Nana casse la noix de kola. Que veut dire la partager ?', 'Friendship and welcome',
           ['Friendship and welcome', 'You must leave', 'The food is late', 'Nothing'], ["L'amitié et l'accueil", 'Tu dois partir', 'Le repas est en retard', 'Rien'])),
    (18, act(None, 'Tena ase ka yɛn ho.', 'sit', 'elder', ['stand', 'come', 'water'], '"Ka yɛn ho" = with us: sit down with us.', "« Ka yɛn ho » = avec nous : assieds-toi avec nous.")),
])

A = 'tw-k2a4-'
A4 = topic(A, [
    ('Atumpan', 'Talking drums', 'Tambours parlants', '"Atumpan" = the pair of talking drums: they copy the tones of Twi and "speak".',
     "« Atumpan » = la paire de tambours parlants : ils imitent les tons du twi et « parlent »."),
    ('Twene', 'Drum', 'Tambour', None, None),
    ('Sa', 'Dance', 'Danse', None, None),
    ('Adowa', 'Adowa dance', 'Danse adowa', '"Adowa" = the graceful Asante dance, the hands tell the story.', "« Adowa » = la danse gracieuse des Ashanti, les mains racontent."),
    ('Sɔre', 'Stand up', 'Lève-toi', None, None),
    ('Kɔ nifa', 'Go right', 'Va à droite', None, None),
    ('Kɔ benkum', 'Go left', 'Va à gauche', None, None),
], [
    (1, m(None, 'Kofi plays the atumpan. Why are they called talking drums?', "Kofi joue de l'atumpan. Pourquoi les appelle-t-on tambours parlants ?", 'They copy the tones of Twi',
          ['They copy the tones of Twi', 'They are very loud', 'They have mouths', 'Nobody knows'],
          ['Ils imitent les tons du twi', 'Ils sont très forts', 'Ils ont une bouche', 'Personne ne sait'],
          ex='A high drum and a low drum copy the high and low tones of words: drummers can send messages.',
          exf="Un tambour aigu et un grave imitent les tons hauts et bas : les tambourineurs envoient des messages.")),
    (4, act(None, 'Sɔre!', 'stand', 'obinna', ['sit', 'left', 'water'], '"Sɔre" = stand up.', "« Sɔre » = lève-toi.", seated=True)),
    (7, act(None, 'Bra ha!', 'come', 'obinna', ['sit', 'right', 'kola'], '"Bra ha" = come here.', "« Bra ha » = viens ici.")),
    (10, act(None, 'Kɔ nifa!', 'right', 'obinna', ['left', 'sit', 'water'], '"Kɔ nifa" = go to the right.', "« Kɔ nifa » = va à droite.")),
    (13, act(None, 'Kɔ benkum!', 'left', 'obinna', ['right', 'sit', 'kola'], '"Kɔ benkum" = go to the left.', "« Kɔ benkum » = va à gauche.")),
    (16, act(None, 'Sa adowa!', 'dance', 'obinna', ['sit', 'left', 'right'], '"Sa adowa!" = dance the adowa! Soft steps, the hands speak.', "« Sa adowa ! » = danse l'adowa ! Pas doux, les mains parlent.")),
    (19, act(None, 'Ɛyɛ! Seesei tena ase.', 'sit', 'obinna', ['stand', 'dance', 'water'], '"Seesei" = now.', "« Seesei » = maintenant.")),
])

A5 = revision('tw-k2a5-', [A1, A2, A3, A4])

A6 = day('tw-k2a6-', [
    (1, m(None, 'Afternoon at the palace. Nana Owusu greets you. What do you answer?', "L'après-midi au palais. Nana Owusu te salue. Que réponds-tu ?", 'Yaa nana',
          ['Yaa nana', 'Yaa nua', 'Da yie', 'Gye'], talk=talk('elder', 'Maaha, me ba!', True, 'Akwaaba!'))),
    (5, act(None, 'Tena ase.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit when you are told.', "Assieds-toi quand on te le dit.")),
    (8, act(None, 'Fa bese ma ahɔhoɔ no.', 'kola', 'woman', ['water', 'sit', 'come'], '"Ahɔhoɔ" = guests (many).', "« Ahɔhoɔ » = les invités.")),
    (11, act(None, 'Ma me nsuo.', 'water', 'elder', ['kola', 'sit', 'come'], 'The elder asks for water.', "L'ancien demande de l'eau.")),
    (14, act(None, 'Sɔre! Sa!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Kofi plays: dance!', "Kofi joue : danse !")),
    (17, m(None, 'Nana asks "Amanneɛ bɛn?" What do you say?', 'Nana demande « Amanneɛ bɛn ? » Que dis-tu ?', 'Asomdwoeɛ',
           ['Asomdwoeɛ', 'Akwaaba', 'Kafra', 'Sa'])),
], [A1, A2, A3, A4])

A7 = boss('tw-k2a7-',
          m(None, "Nana's test. You arrive while Nana and two old men sit on the veranda. Whom do you greet first?", "L'épreuve de Nana. Tu arrives quand Nana et deux vieillards sont assis sous la véranda. Qui salues-tu d'abord ?",
            'The man on the right, then along to the left', ['The man on the right, then along to the left', 'The youngest', 'Nobody', 'Only Nana, with the left hand'],
            ['L\'homme de droite, puis vers la gauche', 'Le plus jeune', 'Personne', 'Seulement Nana, main gauche'],
            ex='Right to left, with the right hand: Mema mo akye!', exf="De droite à gauche, main droite : Mema mo akye !",
            talk=talk('elder', 'Akwaaba, me ba!', True, 'Medaase!')),
          m(None, 'Nana Owusu: "Woyɛ onipa pa!" What are you?', "Nana Owusu : « Woyɛ onipa pa ! » Que es-tu ?", 'A good person',
            ['A good person', 'A hungry person', 'A late person', 'A lost person'], ['Une personne de bien', 'Une personne affamée', 'Une personne en retard', 'Une personne perdue'],
            ex='"Onipa pa" = a good person: your title for this stage!', exf="« Onipa pa » = une personne de bien : ton titre !",
            talk=talk('elder', 'Ɛyɛ! Woyɛ onipa pa!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('tw-k2a-1', 'Akwaaba! Arriving at the palace', 'Akwaaba ! Arriver au palais', A1),
      ('tw-k2a-2', 'Ma me, gye: asking, giving, thanking', 'Ma me, gye : demander, donner, remercier', A2),
      ('tw-k2a-3', 'Nsuo ne bese: water and kola for the guest', "Nsuo ne bese : l'eau et la kola de l'invité", A3),
      ('tw-k2a-4', "Kofi's atumpan and the adowa", "L'atumpan de Kofi et l'adowa", A4),
      ('tw-k2a-5', "Revision: the palace chest", "Révision : le coffre du palais", A5),
      ('tw-k2a-6', 'An afternoon at the palace', 'Un après-midi au palais', A6),
      ('tw-k2a-7', "Nana Owusu's test", "L'épreuve de Nana Owusu", A7)]

# ══ Section 2: questions and answers ═══════════════════════════════════════════════════════════════
A = 'tw-k2b1-'
B1 = topic(A, [
    ('Hwan?', 'Who?', 'Qui ?', None, None),
    ('Ɛdeɛn?', 'What?', 'Quoi ?', None, None),
    ('Ɛdeɛn ni?', 'What is this?', "Qu'est-ce que c'est ?", '"Ni" = this is, here it is.', "« Ni » = voici, c'est ceci."),
    ('Ɛyɛ hwan?', 'Who is it?', "Qui est-ce ?", None, None),
    ('Saa', 'That, like that', 'Cela, comme ça', None, None),
    ('Ɛte saa', 'It is so, that is right', "C'est ça", None, None),
], [
    (1, m(None, 'Someone knocks. Ama asks "Ɛyɛ hwan?" What does she want to know?', 'On frappe. Ama demande « Ɛyɛ hwan ? » Que veut-elle savoir ?', 'Who it is',
          ['Who it is', 'What time it is', 'Where it is', 'How much it is'], ['Qui c\'est', "Quelle heure il est", 'Où c\'est', 'Combien ça coûte'],
          talk=talk('woman', 'Ɛyɛ hwan?', False, 'Ɛyɛ me!'))),
    (5, m(None, 'Kwabena holds up a strange fruit: "Ɛdeɛn ni?" What does he ask?', 'Kwabena montre un fruit étrange : « Ɛdeɛn ni ? » Que demande-t-il ?', 'What is this?',
          ['What is this?', 'Who is this?', 'Where is it?', 'Why?'], ["Qu'est-ce que c'est ?", 'Qui est-ce ?', 'Où est-ce ?', 'Pourquoi ?'],
          talk=talk('ugo', 'Ɛdeɛn ni?', False))),
    (9, m(None, 'Ama: "Ɔno ne Nana Owusu?" You agree. What do you say?', 'Ama : « Ɔno ne Nana Owusu ? » Tu es d\'accord. Que dis-tu ?', 'Aane, ɛte saa',
          ['Aane, ɛte saa', 'Daabi', 'Kafra', 'Gye'], ex='"Ɛte saa" = it is so, that is right.', exf="« Ɛte saa » = c'est ça.")),
    (13, act(None, 'Fa saa kuruwa no bra.', 'water', 'elder', ['kola', 'sit', 'come'], '"Saa kuruwa no" = that cup.', "« Saa kuruwa no » = cette tasse-là.")),
    (17, m(None, 'Which word asks "who?"', 'Quel mot demande « qui ? »', 'Hwan', ['Hwan', 'Ɛdeɛn', 'Ɛhe', 'Ahe'])),
])

A = 'tw-k2b2-'
B2 = topic(A, [
    ('Ɛhe?', 'Where?', 'Où ?', None, None),
    ('Ɛwɔ he?', 'Where is it?', 'Où est-ce ?', None, None),
    ('Wokɔ he?', 'Where are you going?', 'Où vas-tu ?', None, None),
    ('Mekɔ fie', 'I am going home', 'Je rentre à la maison', None, None),
    ('Ɛbɛn', 'It is near', "C'est près", None, None),
    ('Ɛwɔ akyiri', 'It is far', "C'est loin", None, None),
], [
    (1, m(None, 'Kwabena meets you on the road: "Wokɔ he?" What does he ask?', 'Kwabena te croise sur la route : « Wokɔ he ? » Que demande-t-il ?', 'Where are you going?',
          ['Where are you going?', 'Where is the market?', 'Who are you?', 'How are you?'], ['Où vas-tu ?', 'Où est le marché ?', 'Qui es-tu ?', 'Comment vas-tu ?'],
          talk=talk('ugo', 'Wokɔ he?', False, 'Mekɔ fie!'))),
    (4, road(None, 'Sukuu no wɔ nifa so. Fa nifa!', 'right', '"Sukuu no wɔ nifa so" = the school is on the right.', "« Sukuu no wɔ nifa so » = l'école est à droite.")),
    (7, road(None, 'Dwam no, kɔ tee!', 'straight', 'The market: go straight on.', "Le marché : va tout droit.")),
    (10, road(None, 'Wo fie wɔ benkum so. Fa benkum!', 'left', '"Wo fie" = your home.', "« Wo fie » = ta maison.")),
    (13, m(None, 'Is the market near? Ama: "Daabi, ɛwɔ akyiri." What does she mean?', 'Le marché est-il près ? Ama : « Daabi, ɛwɔ akyiri. » Que veut-elle dire ?', 'No, it is far',
           ['No, it is far', 'Yes, it is near', 'It is closed', 'It is new'], ['Non, c\'est loin', 'Oui, c\'est près', "C'est fermé", "C'est nouveau"])),
    (16, road(None, 'Wo yera! San w akyi!', 'back', '"Wo yera" = you are lost: turn back.', "« Wo yera » = tu es perdu : fais demi-tour.")),
])

A = 'tw-k2b3-'
B3 = topic(A, [
    ('Ahe?', 'How many?', 'Combien ?', None, None),
    ('Baako', 'One', 'Un', None, None),
    ('Mmienu', 'Two', 'Deux', None, None),
    ('Mmiɛnsa', 'Three', 'Trois', None, None),
    ('Ɛnan', 'Four', 'Quatre', None, None),
    ('Enum', 'Five', 'Cinq', None, None),
], [
    (2, count(None, 'Ma me bayerɛ baako.', 1, 'elder', '"Baako" = one: bayerɛ baako = one yam. The number comes AFTER the thing.',
              "« Baako » = un : bayerɛ baako = une igname. Le nombre vient APRÈS la chose.")),
    (5, count(None, 'Fa bayerɛ mmienu bra.', 2, 'woman', 'Bayerɛ mmienu = two yams.', "Bayerɛ mmienu = deux ignames.")),
    (8, count(None, 'Bayerɛ mmiɛnsa, mepa wo kyɛw.', 3, 'ugo', 'Bayerɛ mmiɛnsa = three yams.', "Bayerɛ mmiɛnsa = trois ignames.")),
    (11, m(None, 'Nana asks "Bayerɛ ahe na wowɔ?" What does he want to know?', 'Nana demande « Bayerɛ ahe na wowɔ ? » Que veut-il savoir ?', 'How many yams you have',
           ['How many yams you have', 'Where the yams are', 'Who cooked the yams', 'If the yams are good'],
           ["Combien d'ignames tu as", 'Où sont les ignames', 'Qui a cuit les ignames', 'Si les ignames sont bonnes'])),
    (14, count(None, 'Mepɛ bayerɛ ɛnan.', 4, 'elder', '"Mepɛ" = I want. Bayerɛ ɛnan = four yams.', "« Mepɛ » = je veux. Bayerɛ ɛnan = quatre ignames.")),
    (18, count(None, 'Fa bayerɛ enum bra.', 5, 'woman', 'Bayerɛ enum = five yams.', "Bayerɛ enum = cinq ignames.")),
])

A = 'tw-k2b4-'
B4 = topic(A, [
    ('Ɛberɛ bɛn?', 'When?', 'Quand ?', '"Ɛberɛ bɛn" = what time, when.', "« Ɛberɛ bɛn » = quel moment, quand."),
    ('Adɛn?', 'Why?', 'Pourquoi ?', None, None),
    ('Ɛfiri sɛ', 'Because', 'Parce que', None, None),
    ('Nsuo rebɛtɔ', 'Rain is coming', 'La pluie arrive', None, None),
    ('Ɛkɔm de me', 'I am hungry', "J'ai faim", '"Ɛkɔm de me" = hunger holds me: I am hungry.', "« Ɛkɔm de me » = la faim me tient : j'ai faim."),
    ('Seesei', 'Now', 'Maintenant', None, None),
], [
    (1, m(None, 'Ama: "Wobɛba ɛberɛ bɛn?" What does she ask?', 'Ama : « Wobɛba ɛberɛ bɛn ? » Que demande-t-elle ?', 'When will you come?',
          ['When will you come?', 'Why did you come?', 'Who came?', 'Where are you?'], ['Quand viendras-tu ?', 'Pourquoi es-tu venu ?', 'Qui est venu ?', 'Où es-tu ?'],
          talk=talk('woman', 'Wobɛba ɛberɛ bɛn?', False, 'Ɔkyena!'))),
    (5, m(None, 'Kwabena: "Adɛn na woresu?" What does he ask?', 'Kwabena : « Adɛn na woresu ? » Que demande-t-il ?', 'Why are you crying?',
          ['Why are you crying?', 'When are you crying?', 'Who is crying?', 'Are you eating?'], ['Pourquoi pleures-tu ?', 'Quand pleures-tu ?', 'Qui pleure ?', 'Tu manges ?'])),
    (9, m(None, '"Merekɔ fie, ɛfiri sɛ ɛkɔm de me." Why is he going home?', '« Merekɔ fie, ɛfiri sɛ ɛkɔm de me. » Pourquoi rentre-t-il ?', 'He is hungry',
          ['He is hungry', 'He is tired', 'It is raining', 'He is late'], ['Il a faim', 'Il est fatigué', 'Il pleut', 'Il est en retard'],
          ex='"Ɛfiri sɛ" = because; "ɛkɔm de me" = I am hungry.', exf="« Ɛfiri sɛ » = parce que ; « ɛkɔm de me » = j'ai faim.")),
    (13, act(None, 'Nsuo rebɛtɔ! Fa kɛntɛn no.', 'basket', 'woman', ['sit', 'water', 'kola'], '"Nsuo rebɛtɔ" = the rain is coming: take the basket in.', "« Nsuo rebɛtɔ » = la pluie arrive : rentre le panier.")),
    (17, m(None, 'Which word means "because"?', 'Quel mot veut dire « parce que » ?', 'Ɛfiri sɛ', ['Ɛfiri sɛ', 'Adɛn', 'Seesei', 'Hwan'])),
])

B5 = revision('tw-k2b5-', [B1, B2, B3, B4])

B6 = day('tw-k2b6-', [
    (1, m(None, 'Kwabena: "Wokɔ he?" You are going to the market. What do you say?', 'Kwabena : « Wokɔ he ? » Tu vas au marché. Que dis-tu ?', 'Mekɔ dwam',
          ['Mekɔ dwam', 'Mekɔ fie', 'Mekɔ sukuu', 'Ɛyɛ hwan'], talk=talk('ugo', 'Wokɔ he?', False))),
    (4, road(None, 'Kɔ tee!', 'straight', 'Straight on to the market.', "Tout droit vers le marché.")),
    (7, count(None, 'Ma me bayerɛ mmienu.', 2, 'woman', 'Two yams.', "Deux ignames.")),
    (10, m(None, 'Nana holds up a staff: "Ɛdeɛn ni?" It is the ɔkyeame\'s staff. What is he asking?', "Nana lève un bâton : « Ɛdeɛn ni ? » C'est le bâton de l'ɔkyeame. Que demande-t-il ?",
           'What is this?', ['What is this?', 'Who is this?', 'How many?', 'When?'], ["Qu'est-ce que c'est ?", 'Qui est-ce ?', 'Combien ?', 'Quand ?'])),
    (13, road(None, 'Fa benkum, kɔ fie.', 'left', 'Left to go home.', "À gauche pour rentrer.")),
    (16, count(None, 'Mepɛ bayerɛ mmiɛnsa.', 3, 'elder', 'Three yams for Nana.', "Trois ignames pour Nana.")),
    (19, m(None, '"Adɛn na woba?" The best answer:', '« Adɛn na woba ? » La meilleure réponse :', 'Ɛfiri sɛ mepɛ sɛ mehunu wo',
           ['Ɛfiri sɛ mepɛ sɛ mehunu wo', 'Ahe', 'Hwan', 'Ɛdeɛn ni'], ex='"Adɛn na woba?" = why did you come? "Because I wanted to see you."',
           exf="« Adɛn na woba ? » = pourquoi es-tu venu ? « Parce que je voulais te voir. »")),
], [B1, B2, B3, B4])

B7 = boss('tw-k2b7-',
          m(None, 'The questions test. Nana points at the market road: "Dwam no wɔ he?" Where is it?', "L'épreuve des questions. Nana montre la route du marché : « Dwam no wɔ he ? » Où est-il ?",
            'Straight ahead', ['Straight ahead', 'On the left', 'On the right', 'Behind you'], ['Tout droit', 'À gauche', 'À droite', 'Derrière toi'],
            talk=talk('elder', 'Dwam no wɔ he?', False)),
          m(None, 'Nana nods: "Wobisa nsɛm yie!" What does he say?', "Nana hoche la tête : « Wobisa nsɛm yie ! » Que dit-il ?", 'You ask questions well!',
            ['You ask questions well!', 'You are lost!', 'Go home!', 'Bring the yam!'],
            ['Tu poses bien les questions !', 'Tu es perdu !', 'Rentre !', "Apporte l'igname !"],
            ex='"Bisa" = ask, "nsɛm" = things, questions.', exf="« Bisa » = demander, « nsɛm » = choses, questions.",
            talk=talk('elder', 'Wobisa nsɛm yie!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('tw-k2b-1', 'Hwan? Ɛdeɛn? Who and what', 'Hwan ? Ɛdeɛn ? Qui et quoi', B1),
      ('tw-k2b-2', 'Ɛhe? Where, near and far', 'Ɛhe ? Où, près et loin', B2),
      ('tw-k2b-3', 'Ahe? Counting yams at the palace', "Ahe ? Compter les ignames au palais", B3),
      ('tw-k2b-4', 'Ɛberɛ bɛn? Adɛn? When and why', 'Ɛberɛ bɛn ? Adɛn ? Quand et pourquoi', B4),
      ('tw-k2b-5', 'Revision: the questions chest', 'Révision : le coffre des questions', B5),
      ('tw-k2b-6', 'A day of questions', 'Une journée de questions', B6),
      ('tw-k2b-7', 'The questions test', "L'épreuve des questions", B7)]

# ══ Section 3: mmebusɛm (proverbs) ═══════════════════════════════════════════════════════════════
A = 'tw-k2c1-'
C1 = topic(A, [
    ('Ɛbɛ', 'Proverb', 'Proverbe', '"Ɛbɛ" = a proverb (many: mmɛ); "mmebusɛm" = proverb talk.', "« Ɛbɛ » = un proverbe (plusieurs : mmɛ)."),
    ('Nyansa', 'Wisdom', 'Sagesse', None, None),
    ('Aseɛ', 'Meaning', 'Sens', None, None),
    ('Tie', 'Listen', 'Écoute', None, None),
    ('Tikoro', 'One head', 'Une seule tête', None, None),
    ('Agyina', 'Council, meeting', 'Conseil, réunion', None, None),
], [
    (1, m(None, 'Nana: "Tie saa ɛbɛ yi." What will he tell you?', 'Nana : « Tie saa ɛbɛ yi. » Que va-t-il te dire ?', 'A proverb',
          ['A proverb', 'A joke', 'A price', 'A name'], ['Un proverbe', 'Une blague', 'Un prix', 'Un nom'], talk=talk('elder', 'Tie saa ɛbɛ yi, me ba.', False))),
    (4, m(None, '"Tikoro nkɔ agyina." What does it teach?', '« Tikoro nkɔ agyina. » Qu\'est-ce que ça enseigne ?', 'Decide together, not alone',
          ['Decide together, not alone', 'Eat quickly', 'Never share', 'Live alone'], ['Décider ensemble, pas seul', 'Mange vite', 'Ne partage jamais', 'Vis seul'],
          ex='"One head does not go to council": wise choices are made with others.', exf="« Une seule tête ne va pas au conseil » : on décide avec les autres.",
          talk=talk('elder', 'Tikoro nkɔ agyina.', False))),
    (8, m(None, 'Kwabena asks his friends before buying a goat. Which proverb fits?', 'Kwabena demande à ses amis avant d\'acheter une chèvre. Quel proverbe convient ?',
          'Tikoro nkɔ agyina', ['Tikoro nkɔ agyina', 'Nsuo rebɛtɔ', 'Ɛkɔm de me', 'Da yie'])),
    (12, act(None, 'Tie, na tena ase.', 'sit', 'elder', ['stand', 'come', 'water'], '"Tie, na tena ase" = listen, and sit down.', "« Tie, na tena ase » = écoute, et assieds-toi.")),
    (16, m(None, 'What is the "aseɛ" of a proverb?', "Qu'est-ce que l'« aseɛ » d'un proverbe ?", 'Its meaning', ['Its meaning', 'Its price', 'Its sound', 'Its writer'],
           ['Son sens', 'Son prix', 'Son son', 'Son auteur'])),
])

A = 'tw-k2c2-'
C2 = topic(A, [
    ('Obi', 'Someone', "Quelqu'un", None, None),
    ('Abɔfra', 'Child', 'Enfant', None, None),
    ('Nyame', 'God', 'Dieu', None, None),
    ('Kyerɛ', 'Show, teach', 'Montrer, enseigner', None, None),
    ('Obi nkyerɛ abɔfra Nyame', 'Nobody shows a child God', "Personne ne montre Dieu à un enfant",
     '"Obi nkyerɛ abɔfra Nyame" = nobody shows a child God: some things everyone knows without being taught.',
     "« Obi nkyerɛ abɔfra Nyame » = personne ne montre Dieu à un enfant : certaines choses se savent sans les apprendre."),
    ('Gye Nyame', 'Except God', 'Sauf Dieu', '"Gye Nyame" = except God: the best-known adinkra symbol.', "« Gye Nyame » = sauf Dieu : le symbole adinkra le plus connu."),
], [
    (2, m(None, '"Obi nkyerɛ abɔfra Nyame." What does it mean?', '« Obi nkyerɛ abɔfra Nyame. » Que veut-il dire ?', 'Some things everyone knows',
          ['Some things everyone knows', 'Children must go to school', 'God is far', 'Children are bad'],
          ['Certaines choses, tout le monde les sait', "Les enfants doivent aller à l'école", 'Dieu est loin', 'Les enfants sont méchants'],
          talk=talk('elder', 'Obi nkyerɛ abɔfra Nyame.', False))),
    (6, m(None, 'You see a symbol on cloth and on the palace wall: "Gye Nyame". What is it?', 'Tu vois un symbole sur un tissu et sur le mur du palais : « Gye Nyame ». Qu\'est-ce ?',
          'An adinkra symbol: except God', ['An adinkra symbol: except God', 'A price tag', 'A road sign', 'A shop name'],
          ['Un symbole adinkra : sauf Dieu', 'Une étiquette de prix', 'Un panneau routier', 'Un nom de boutique'])),
    (10, m(None, 'In "abɔfra", what does the word mean?', 'Dans « abɔfra », que veut dire le mot ?', 'Child', ['Child', 'God', 'Someone', 'Show'],
           ['Enfant', 'Dieu', "Quelqu'un", 'Montrer'])),
    (14, act(None, 'Abɔfra, bra ha.', 'come', 'elder', ['sit', 'stand', 'water'], '"Abɔfra" = child: the elder calls you over.', "« Abɔfra » = enfant : l'ancien t'appelle.")),
    (18, ty(None, 'Type the adinkra words for "except God".', 'Écris les mots adinkra pour « sauf Dieu ».', 'Gye Nyame')),
])

A = 'tw-k2c3-'
C3 = topic(A, [
    ('Sankofa', 'Go back and fetch it', 'Retourne le chercher', '"Sankofa" = san (return) + kɔ (go) + fa (take): learn from the past.',
     "« Sankofa » = san (revenir) + kɔ (aller) + fa (prendre) : apprendre du passé."),
    ('Werɛ fi', 'Forget', 'Oublier', None, None),
    ('Akyi', 'Back, behind', 'Derrière', None, None),
    ('Anomaa', 'Bird', 'Oiseau', None, None),
    ('Daakye', 'The future', "L'avenir", None, None),
    ('Tete', 'The old days', "L'ancien temps", None, None),
], [
    (1, m(None, 'The Sankofa symbol is a bird looking back. What does it teach?', "Le symbole Sankofa est un oiseau qui regarde en arrière. Qu'enseigne-t-il ?", 'Learn from the past',
          ['Learn from the past', 'Fly away', 'Never look back', 'Birds are good food'], ['Apprendre du passé', "S'envoler", 'Ne jamais regarder en arrière', 'Les oiseaux sont bons à manger'],
          ex='"Sɛ wo werɛ fi na wosan kɔfa a, yennkyiri" = it is not wrong to go back for what you forgot.',
          exf="« Ce n'est pas mal de retourner chercher ce qu'on a oublié. »")),
    (5, m(None, 'Ama forgot her basket at the market and goes back. Which word fits?', 'Ama a oublié son panier au marché et y retourne. Quel mot convient ?', 'Sankofa',
          ['Sankofa', 'Gye Nyame', 'Tikoro', 'Adowa'])),
    (9, m(None, '"Me werɛ afi." What happened?', '« Me werɛ afi. » Que s\'est-il passé ?', 'I forgot',
          ['I forgot', 'I am hungry', 'I am tired', 'I understand'], ["J'ai oublié", "J'ai faim", 'Je suis fatigué', 'Je comprends'],
          ex='"Werɛ fi" = forget: "me werɛ afi" = I have forgotten.', exf="« Werɛ fi » = oublier : « me werɛ afi » = j'ai oublié.")),
    (13, act(None, 'Wo werɛ fii wo kɛntɛn! Fa!', 'basket', 'woman', ['sit', 'water', 'kola'], 'You forgot your basket: sankofa, go back and take it!', "Tu as oublié ton panier : sankofa, va le chercher !")),
    (17, m(None, 'What is "tete"?', "Qu'est-ce que « tete » ?", 'The old days', ['The old days', 'The future', 'Today', 'Tomorrow'],
           ["L'ancien temps", "L'avenir", "Aujourd'hui", 'Demain'])),
])

A = 'tw-k2c4-'
C4 = topic(A, [
    ('Dua', 'Tree', 'Arbre', None, None),
    ('Koro', 'One, alone', 'Un seul', None, None),
    ('Mframa', 'Wind', 'Vent', None, None),
    ('Dua koro gye mframa a, ebu', 'A lone tree in the wind breaks', "Un arbre seul dans le vent se brise",
     'Together we are strong; alone we break.', "Ensemble on est fort ; seul on se brise."),
    ('Abɔfra bɔ nwa', 'A child may crack a snail', 'Un enfant peut casser un escargot',
     'The full proverb: "Abɔfra bɔ nwa na ɔmmɔ akyekyedeɛ" = a child may crack a snail, but not a tortoise: know what fits your age.',
     "Le proverbe : « un enfant peut casser un escargot, mais pas une tortue » : fais ce qui convient à ton âge."),
    ('Nwa', 'Snail', 'Escargot', None, None),
    ('Akyekyedeɛ', 'Tortoise', 'Tortue', None, None),
], [
    (2, m(None, '"Dua koro gye mframa a, ebu." What does it teach?', '« Dua koro gye mframa a, ebu. » Qu\'enseigne-t-il ?', 'We are strong together',
          ['We are strong together', 'Cut down trees', 'The wind is good', 'Stay inside'], ['Nous sommes forts ensemble', 'Coupe les arbres', 'Le vent est bon', 'Reste dedans'],
          talk=talk('elder', 'Dua koro gye mframa a, ebu.', False))),
    (6, m(None, 'Kwabena tries to lift the elder\'s heavy drum alone. Nana says "Abɔfra bɔ nwa..." What does he mean?', "Kwabena essaie de soulever seul le lourd tambour. Nana dit « Abɔfra bɔ nwa... » Que veut-il dire ?",
          'Do what fits your age', ['Do what fits your age', 'Eat snails', 'Drums are bad', 'Go home'], ['Fais ce qui convient à ton âge', 'Mange des escargots', 'Les tambours sont mauvais', 'Rentre'])),
    (10, m(None, 'Which word means "tortoise"?', 'Quel mot veut dire « tortue » ?', 'Akyekyedeɛ', ['Akyekyedeɛ', 'Nwa', 'Anomaa', 'Dua'])),
    (14, act(None, 'Bra, boa me!', 'come', 'ugo', ['sit', 'stand', 'water'], '"Boa me" = help me: together, like the trees.', "« Boa me » = aide-moi : ensemble, comme les arbres.")),
    (18, m(None, 'What is "mframa"?', "Qu'est-ce que « mframa » ?", 'Wind', ['Wind', 'Tree', 'Water', 'Fire'], ['Vent', 'Arbre', 'Eau', 'Feu'])),
])

C5 = revision('tw-k2c5-', [C1, C2, C3, C4])

C6 = day('tw-k2c6-', [
    (1, m(None, 'Evening at the palace. Nana says "Tie mmɛ yi." What will happen?', 'Le soir au palais. Nana dit « Tie mmɛ yi. » Que va-t-il se passer ?', 'He will tell proverbs',
          ['He will tell proverbs', 'He will sleep', 'He will cook', 'He will leave'], ['Il va dire des proverbes', 'Il va dormir', 'Il va cuisiner', 'Il va partir'],
          talk=talk('elder', 'Tie mmɛ yi, me ba.', False))),
    (4, act(None, 'Tena ase, na tie.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit and listen.', "Assieds-toi et écoute.")),
    (7, m(None, 'Three friends decide where to go together. Which proverb fits?', 'Trois amis décident ensemble où aller. Quel proverbe convient ?', 'Tikoro nkɔ agyina',
          ['Tikoro nkɔ agyina', 'Sankofa', 'Gye Nyame', 'Abɔfra bɔ nwa'])),
    (10, act(None, 'Fa nsuo bra.', 'water', 'elder', ['kola', 'sit', 'come'], 'Talking makes the elder thirsty.', "Parler donne soif à l'ancien.")),
    (13, m(None, 'You forgot a word and ask Ama again. Which word fits?', 'Tu as oublié un mot et tu redemandes à Ama. Quel mot convient ?', 'Sankofa',
           ['Sankofa', 'Tikoro', 'Mframa', 'Nwa'])),
    (16, m(None, 'The whole village helps to build a house. Which proverb fits?', 'Tout le village aide à construire une maison. Quel proverbe convient ?', 'Dua koro gye mframa a, ebu',
           ['Dua koro gye mframa a, ebu', 'Obi nkyerɛ abɔfra Nyame', 'Ɛkɔm de me', 'Nsuo rebɛtɔ'])),
], [C1, C2, C3, C4])

C7 = boss('tw-k2c7-',
          m(None, 'The proverb test. Nana: "Tikoro..." Finish it.', "L'épreuve des proverbes. Nana : « Tikoro... » Termine-le.", 'Tikoro nkɔ agyina',
            ['Tikoro nkɔ agyina', 'Tikoro gye Nyame', 'Tikoro nkyerɛ abɔfra', 'Tikoro bɔ nwa'], talk=talk('elder', 'Tikoro...', False)),
          m(None, 'Nana: "Wowɔ nyansa!" What does he say?', "Nana : « Wowɔ nyansa ! » Que dit-il ?", 'You have wisdom!',
            ['You have wisdom!', 'You are late!', 'You are a snail!', 'You forgot!'], ['Tu as de la sagesse !', 'Tu es en retard !', 'Tu es un escargot !', 'Tu as oublié !'],
            ex='"Wowɔ" = you have, "nyansa" = wisdom.', exf="« Wowɔ » = tu as, « nyansa » = sagesse.", talk=talk('elder', 'Wowɔ nyansa, me ba!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('tw-k2c-1', 'Mmebusɛm: what proverbs are', 'Mmebusɛm : ce que sont les proverbes', C1),
      ('tw-k2c-2', 'Obi nkyerɛ abɔfra Nyame, Gye Nyame', 'Obi nkyerɛ abɔfra Nyame, Gye Nyame', C2),
      ('tw-k2c-3', 'Sankofa: go back and fetch it', 'Sankofa : retourne le chercher', C3),
      ('tw-k2c-4', 'The lone tree and the snail', "L'arbre seul et l'escargot", C4),
      ('tw-k2c-5', 'Revision: the proverb chest', 'Révision : le coffre des proverbes', C5),
      ('tw-k2c-6', 'An evening of proverbs', 'Une soirée de proverbes', C6),
      ('tw-k2c-7', 'The proverb test', "L'épreuve des proverbes", C7)]

if __name__ == '__main__':
    tk.write(START, END, 2, {1: S1, 2: S2, 3: S3})
