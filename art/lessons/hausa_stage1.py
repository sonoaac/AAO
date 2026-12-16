"""Hausa stage 1, Ƙofar gari (the city gate and square): 3 sections x 7 lessons (12/11, notes/hausa-plan.md).
  1 Greetings & introductions   2 Greetings through the day   3 Respect: kai / ke / ku, squatting and kneeling, "Sannu da ..."
Re-run:  python art/lessons/hausa_stage1.py      (sources: art/HAUSA_RESEARCH.md; every line needs native review)
Hausa "you" changes with who you talk to (kai to a man, ke to a woman, ku to a group): lines spoken TO the learner use
forms that fit anyone (Ina lafiya?, An tashi lafiya?, imperatives) or are explained."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('hk', Path(__file__).resolve().parent / 'hausa_kit.py')
hk = importlib.util.module_from_spec(spec); spec.loader.exec_module(hk)
m, ty, talk, when, room, road, ball, act = hk.m, hk.ty, hk.talk, hk.when, hk.room, hk.road, hk.ball, hk.act
topic, day, revision, boss, TIMES = hk.topic, hk.day, hk.revision, hk.boss, hk.TIMES
START, END = '  // >>> stage-1 (art/lessons/hausa_stage1.py)', '  // <<< stage-1'
# old filler lessons the new stage 1 replaces (Basic Greetings, Please & Thank You, Apologies, Welcome, Polite Requests, Review)
OLD = ['ha-vocab-1', 'ha-s2-1', 'ha-s2-2', 'ha-s2-4', 'ha-s2-5', 'ha-s2-7']

# ══ Section 1: greetings & introductions ════════════════════════════════════════════════════════════════════════
A = 'ha-l1-'
L1 = topic(A, [
    ('Sannu', 'Hello', 'Bonjour', '"Sannu" = hello, at any time of day. To someone busy or hurt it also means "well done" or "sorry".',
     "« Sannu » = bonjour, à toute heure. À quelqu'un d'occupé ou blessé, il veut aussi dire « bravo » ou « désolé »."),
    ('Ina lafiya?', 'How are you?', 'Comment ça va ?', '"Ina lafiya?" = how is your health? It fits anyone, man or woman.',
     "« Ina lafiya ? » = comment va ta santé ? Ça convient à tout le monde, homme ou femme."),
    ('Lafiya lau', 'I am fine', 'Ça va bien', '"Lafiya" = health, well-being; "lau" = fully: "in good health".',
     "« Lafiya » = santé ; « lau » = tout à fait : « en bonne santé »."),
    ('Suna', 'Name', 'Nom', None, None),
    ('Yaya sunanka?', 'What is your name?', "Comment tu t'appelles ?", '"Yaya" = how, "sunanka" = your name (to a boy or man; to a girl: "sunanki").',
     "« Yaya » = comment, « sunanka » = ton nom (à un garçon ; à une fille : « sunanki »)."),
    ('Barka da zuwa', 'Welcome', 'Bienvenue', '"Barka da zuwa" = blessings on your coming: welcome.', "« Barka da zuwa » = bénédiction sur ta venue : bienvenue."),
    ('Sai an jima', 'Goodbye', 'Au revoir', '"Sai an jima" = until a while from now: see you later, bye.', "« Sai an jima » = à tout à l'heure, au revoir."),
], [
    (1, m(None, 'Musa waves at you. What is he saying?', 'Musa te fait signe. Que dit-il ?', 'Hello',
          ['Hello', 'Goodbye', 'Thank you', 'Please'], ['Bonjour', 'Au revoir', 'Merci', "S'il te plaît"],
          ex='"Sannu!" = hello! The answer is "Yauwa, sannu!" (yes, hello to you too).',
          exf="« Sannu ! » = bonjour ! On répond « Yauwa, sannu ! » (oui, bonjour à toi aussi).", talk=talk('ugo', 'Sannu!', True, 'Yauwa, sannu!'))),
    (4, m(None, 'Amina asks you something. What does she want to know?', 'Amina te demande quelque chose. Que veut-elle savoir ?',
          'How you are', ['How you are', 'Your name', 'Where you live', 'Your age'],
          ['Comment tu vas', 'Ton nom', 'Où tu habites', 'Ton âge'],
          ex='"Ina lafiya?" = how are you? (how is your health?)', exf="« Ina lafiya ? » = comment ça va ?", talk=talk('woman', 'Ina lafiya?', False, 'Lafiya lau!'))),
    (7, ty(None, 'Answer Amina: tell her you are fine.', "Réponds à Amina : dis-lui que ça va bien.", 'Lafiya lau',
           '"Lafiya lau" = I am fine (in good health).', "« Lafiya lau » = ça va bien.")),
    (10, m(None, 'What does Musa ask you?', "Que te demande Musa ?", 'What is your name?',
           ['What is your name?', 'How are you?', 'Where are you going?', 'How old are you?'],
           ["Comment tu t'appelles ?", 'Comment ça va ?', 'Où vas-tu ?', 'Quel âge as-tu ?'],
           talk=talk('ugo', 'Yaya sunanka?'))),
    (11, ty(None, 'Answer Musa with YOUR name: "Sunana …"', "Réponds à Musa avec TON prénom : « Sunana … »",
            'Sunana …', 'Sunana … = My name is … (suna = name, -na = my)', "Sunana … = Je m'appelle … (suna = nom, -na = mon)",
            acceptPrefix='Sunana', talk=talk('ugo', 'Yaya sunanka?', False, 'Barka da zuwa, {name}!'))),
    (14, m(None, 'What is Amina telling you?', "Que te dit Amina ?", 'Her name', ['Her name', 'Her age', 'Her town', 'Her job'],
           ['Son prénom', 'Son âge', 'Sa ville', 'Son métier'], ex='"Sunana Amina" = my name is Amina.',
           exf="« Sunana Amina » = je m'appelle Amina.", talk=talk('woman', 'Sunana Amina.'))),
    (17, m(None, 'In "Sunana", which part means "my"?', "Dans « Sunana », quelle partie veut dire « mon » ?", '-na at the end',
           ['-na at the end', 'Su- at the start', 'The whole word', 'No part'], ['-na à la fin', 'Su- au début', 'Le mot entier', 'Aucune partie'],
           ex='"Suna" = name, "-na" = my: suna + na = sunana, my name.', exf="« Suna » = nom, « -na » = mon : suna + na = sunana, mon nom.")),
    (20, m(None, 'Amina is leaving. What does she say?', "Amina s'en va. Que dit-elle ?", 'Goodbye',
           ['Goodbye', 'Good morning', 'Welcome', 'Please'], ['Au revoir', 'Bonjour (matin)', 'Bienvenue', "S'il te plaît"],
           talk=talk('woman', 'Sai an jima!', True, 'Sai an jima!'))),
])

A = 'ha-l2-'
L2 = topic(A, [
    ('Ƙofa', 'Door', 'Porte', None, None),
    ('Fitila', 'Lantern', 'Lanterne', None, None),
    ('Ɗaki', 'Room', 'Chambre', None, None),
    ('Buɗe', 'Open', 'Ouvrir', None, None),
    ('Rufe', 'Close', 'Fermer', None, None),
    ('Kunna', 'Light (switch on)', 'Allumer', None, None),
    ('Kashe', 'Put out (switch off)', 'Éteindre', None, None),
    ('Don Allah', 'Please', "S'il te plaît", '"Don Allah" = please ("for God\'s sake"), to anyone.', "« Don Allah » = s'il te plaît (« pour Dieu »), à tout le monde."),
], [
    (2, room(None, 'Don Allah, rufe ƙofa.', 'door', 'open', 'on', '"Rufe ƙofa" = close the door: rufe = close, ƙofa = door.',
             "« Rufe ƙofa » = ferme la porte : rufe = fermer, ƙofa = porte.")),
    (6, room(None, 'Kashe fitila.', 'lamp', 'closed', 'on', '"Kashe fitila" = put out the lantern: kashe = put out, fitila = lantern.',
             "« Kashe fitila » = éteins la lanterne : kashe = éteindre, fitila = lanterne.")),
    (10, room(None, 'Don Allah, buɗe ƙofa.', 'door', 'closed', 'off', '"Buɗe ƙofa" = open the door: buɗe = open.',
              "« Buɗe ƙofa » = ouvre la porte : buɗe = ouvrir.")),
    (14, room(None, 'Kunna fitila.', 'lamp', 'open', 'off', '"Kunna fitila" = light the lantern: kunna = light, switch on.',
              "« Kunna fitila » = allume la lanterne : kunna = allumer.")),
    (17, room(None, 'Rufe ƙofa, don Allah.', 'door', 'open', 'off', '"Don Allah" can come first or last: it is still please.',
              "« Don Allah » peut venir au début ou à la fin : c'est toujours s'il te plaît.")),
    (19, m(None, 'Amina says "Na gode!" after you help her. What does it mean?', "Amina dit « Na gode ! » après ton aide. Que veut dire ce mot ?",
           'Thank you', ['Thank you', 'Sorry', 'Goodbye', 'Come here'], ['Merci', 'Pardon', 'Au revoir', 'Viens ici'],
           ex='"Na gode" = thank you ("I thank"). The answer: "Ba komai" (it is nothing).', exf="« Na gode » = merci (« je remercie »). On répond : « Ba komai » (ce n'est rien).",
           talk=talk('woman', 'Na gode!', False, 'Ba komai!'))),
])

A = 'ha-l3-'
L3 = topic(A, [
    ('Ɗa', 'Son', 'Fils', '"Ɗa" with the hooked ɗ = son.', "« Ɗa » avec le ɗ crochet = fils."),
    ('Da', 'With, and', 'Avec, et', '"Da" with a plain d = with, and.', "« Da » avec un d simple = avec, et."),
    ('Ƙasa', 'Ground, land', 'Sol, pays', '"Ƙasa" with ƙ (a hard k from the throat) = ground, land, country.', "« Ƙasa » avec ƙ (un k dur de la gorge) = sol, terre, pays."),
    ('Ɓera', 'Mouse', 'Souris', '"Ɓera" with the hooked ɓ = mouse.', "« Ɓera » avec le ɓ crochet = souris."),
    ('Na gane', 'I understand', 'Je comprends', '"Na" = I (did), "gane" = understand, see.', "« Na » = je, « gane » = comprendre, voir."),
    ('Ban gane ba', 'I do not understand', 'Je ne comprends pas', '"Ban ... ba" wraps the word: I did not ... (like French "ne ... pas").',
     "« Ban ... ba » encadre le mot : je n'ai pas ... (comme « ne ... pas »)."),
    ('Don Allah, sake faɗa', 'Please say it again', "Répète, s'il te plaît", '"Sake" = again, "faɗa" = say.', "« Sake » = encore, « faɗa » = dire."),
], [
    (1, m(None, 'Hausa has letters with a hook: ɓ and ɗ. How are they said?', 'Le haoussa a des lettres à crochet : ɓ et ɗ. Comment se disent-elles ?',
          'b and d with the throat pulling in', ['b and d with the throat pulling in', 'like p and t', 'like m and n', 'they are silent'],
          ['b et d avec la gorge qui aspire', 'comme p et t', 'comme m et n', 'elles sont muettes'],
          ex='For ɓ and ɗ the voice box drops a little, so the air goes IN: a deeper, "gulped" b and d.',
          exf="Pour ɓ et ɗ, le larynx descend un peu et l'air rentre : un b et un d plus profonds, « avalés ».")),
    (5, m(None, '"ɗa" (son) and "da" (with): what makes them two different words?', "« ɗa » (fils) et « da » (avec) : qu'est-ce qui en fait deux mots ?",
          'The hooked letter', ['The hooked letter', 'The vowel', 'How long you say it', 'Nothing'], ['La lettre à crochet', 'La voyelle', 'La durée', 'Rien'],
          ex='The hook changes the word: ɗa = son, da = with. Never drop the hook.', exf="Le crochet change le mot : ɗa = fils, da = avec. Ne l'oublie jamais.")),
    (8, m(None, 'How is the letter "c" said in Hausa, as in "ci" (eat)?', 'Comment se dit la lettre « c » en haoussa, comme dans « ci » (manger) ?',
          'Like "ch" in "chair"', ['Like "ch" in "chair"', 'Like "k" in "kite"', 'Like "s" in "sun"', 'Like "ts" in "cats"'],
          ['Comme « tch » dans « tchao »', 'Comme « k » dans « kilo »', 'Comme « s » dans « sol »', 'Comme « ts » dans « tsar »'])),
    (11, m(None, 'What does the mark in "a\'a" (no) stand for?', "Que représente la marque dans « a'a » (non) ?", 'A short stop in the throat',
           ['A short stop in the throat', 'A long a', 'A high tone', 'Nothing, it is silent'],
           ['Un petit arrêt dans la gorge', 'Un a long', 'Un ton haut', "Rien, c'est muet"],
           ex='The \' is a glottal stop, the little catch in the middle of "uh-oh".', exf="Le ' est un coup de glotte, le petit arrêt au milieu de « oh-oh ».")),
    (14, m(None, 'How is "ƙ" said, as in "ƙasa"?', 'Comment se dit « ƙ », comme dans « ƙasa » ?', 'A hard k with a pop from the throat',
           ['A hard k with a pop from the throat', 'Like g in "go"', 'Like h in "hat"', 'Like k in "kite", nothing more'],
           ['Un k dur avec un claquement de la gorge', 'Comme g dans « gare »', 'Comme h anglais', 'Comme k dans « kilo », rien de plus'],
           ex='ƙ is k said with the throat closed, then released: a little pop.', exf="ƙ est un k dit gorge fermée, puis relâchée : un petit claquement.")),
    (17, m(None, 'Hausa has high and low tones. How does everyday writing show them?', 'Le haoussa a des tons hauts et bas. Comment l\'écriture courante les montre-t-elle ?',
           'It does not mark them', ['It does not mark them', 'With accents on every vowel', 'With capital letters', 'With numbers'],
           ['Elle ne les marque pas', 'Avec des accents sur chaque voyelle', 'Avec des majuscules', 'Avec des chiffres'],
           ex='Hausa is tonal, but tones and long vowels are learnt by ear: dictionaries mark them, everyday writing does not.',
           exf="Le haoussa est tonal, mais les tons et les voyelles longues s'apprennent à l'oreille : les dictionnaires les marquent, pas l'écriture courante.")),
    (20, m(None, 'How is "ts" said in "tsaya" (stop)?', 'Comment se dit « ts » dans « tsaya » (arrête) ?', 'A hard s with a pop from the throat',
           ['A hard s with a pop from the throat', 'Like ts in "cats"', 'Like z in "zoo"', 'Like sh in "shoe"'],
           ['Un s dur avec un claquement de la gorge', 'Comme ts dans « tsar »', 'Comme z dans « zoo »', 'Comme ch dans « chat »'],
           ex='Hausa "ts" is like ƙ: said with the throat closed, then a pop.', exf="Le « ts » haoussa est comme ƙ : gorge fermée, puis un claquement.")),
])

A = 'ha-l4-'
L4 = topic(A, [
    ('Kasuwa', 'Market', 'Marché', None, None),
    ('Gida', 'Home, house', 'Maison', None, None),
    ('Makaranta', 'School', 'École', None, None),
    ('Dama', 'Right', 'Droite', None, None),
    ('Hagu', 'Left', 'Gauche', None, None),
    ('Gaba', 'Straight on', 'Tout droit', '"Gaba" = front, ahead: straight on.', "« Gaba » = devant : tout droit."),
    ('Kujera', 'Chair', 'Chaise', None, None),
    ('Akwati', 'Box, chest', 'Coffre', None, None),
], [
    (1, m(None, 'Musa is lost. What is he asking?', 'Musa est perdu. Que demande-t-il ?', 'Where is the market?',
          ['Where is the market?', 'Where is the school?', 'What is your name?', 'How are you?'],
          ['Où est le marché ?', "Où est l'école ?", "Comment tu t'appelles ?", 'Comment ça va ?'],
          ex='"Ina ... take?" = where is ...? Kasuwa = market.', exf="« Ina ... take ? » = où est ... ? Kasuwa = marché.",
          talk=talk('ugo', 'Ina kasuwa take?'))),
    (3, road(None, 'Ka wuce gaba!', 'straight', '"Ka wuce gaba" = go on ahead: the market is in front. (ka = you, to a boy)',
             "« Ka wuce gaba » = continue tout droit : le marché est devant. (ka = tu, à un garçon)")),
    (6, road(None, 'Ka yi dama!', 'right', '"Ka yi dama" = go right: the school.', "« Ka yi dama » = va à droite : l'école.")),
    (9, road(None, 'Ka yi hagu!', 'left', '"Ka yi hagu" = go left: home.', "« Ka yi hagu » = va à gauche : la maison.")),
    (12, road(None, 'Ka koma baya!', 'back', '"Ka koma baya" = turn back: koma = return, baya = behind.',
              "« Ka koma baya » = fais demi-tour : koma = revenir, baya = derrière.")),
    (15, ball(None, 'Sa ƙwallo a kan kujera!', 'elu', '"A kan" = on top of: on the chair.', "« A kan » = sur : sur la chaise.")),
    (17, ball(None, 'Sa ƙwallo a ƙarƙashin kujera!', 'okpuru', '"A ƙarƙashin" = under.', "« A ƙarƙashin » = sous.")),
    (19, ball(None, 'Sa ƙwallo cikin akwati!', 'ime', '"Cikin" = inside: into the chest.', "« Cikin » = dans : dans le coffre.")),
    (20, ball(None, 'Sa ƙwallo a gefen kujera!', 'akuku', '"A gefen" = beside.', "« A gefen » = à côté de.")),
])

L5 = revision('ha-l5-', [L1, L2, L3, L4])

L6 = day('ha-l6-', [
    (1, m(None, '7 in the morning. Musa greets you. What does he say?', '7 h du matin. Musa te salue. Que dit-il ?', 'Good morning', *TIMES,
          ex='"Ina kwana?" = good morning ("how did you sleep?"). Answer: "Lafiya lau".',
          exf="« Ina kwana ? » = bonjour (« comment as-tu dormi ? »). Réponse : « Lafiya lau ».", talk=talk('ugo', 'Ina kwana!', True, 'Lafiya lau!'))),
    (3, ty(None, 'Greet Musa back: it is still morning.', "Réponds à Musa : c'est encore le matin.", 'Ina kwana')),
    (5, m(None, '1 pm. Amina is back from the well. What does she say?', '13 h. Amina revient du puits. Que dit-elle ?', 'Good afternoon', *TIMES,
          ex='"Ina wuni?" = good afternoon ("how is the day?").', exf="« Ina wuni ? » = bon après-midi (« comment va la journée ? »).",
          talk=talk('woman', 'Ina wuni!', True, 'Lafiya lau!'))),
    (7, m(None, 'You bump into Musa at the well. What do you say?', 'Tu bouscules Musa au puits. Que dis-tu ?', 'Yi haƙuri',
          ['Yi haƙuri', 'Na gode', 'Barka da zuwa', 'Sai an jima'],
          ex='"Yi haƙuri" = sorry: "have patience". Na gode = thank you, Barka da zuwa = welcome, Sai an jima = goodbye.',
          exf="« Yi haƙuri » = pardon : « aie de la patience ». Na gode = merci, Barka da zuwa = bienvenue, Sai an jima = au revoir.")),
    (9, m(None, 'Amina is thirsty. What does she ask?', 'Amina a soif. Que demande-t-elle ?', 'Please give me water',
          ['Please give me water', 'Where is the water?', 'Thank you for the water', 'I am going home'],
          ["S'il te plaît, donne-moi de l'eau", "Où est l'eau ?", "Merci pour l'eau", 'Je rentre à la maison'],
          ex='"Don Allah, ba ni ruwa": don Allah = please, ba ni = give me, ruwa = water.',
          exf="« Don Allah, ba ni ruwa » : don Allah = s'il te plaît, ba ni = donne-moi, ruwa = eau.",
          talk=talk('woman', 'Don Allah, ba ni ruwa.', False, 'Na gode!'))),
    (11, ty(None, 'Amina shares her mangoes with you. Type thank you.', "Amina partage ses mangues avec toi. Écris merci.",
            'Na gode', '"Na gode" = thank you.', "« Na gode » = merci.")),
    (13, m(None, '6 pm. Malam Garba, the elder, greets you. What does he say?', '18 h. Malam Garba, l\'ancien, te salue. Que dit-il ?',
           'Good evening, my child', ['Good evening, my child', 'Good morning, my friend', 'Good night, my father', 'Welcome to my house'],
           ['Bonsoir, mon enfant', 'Bonjour, mon ami', 'Bonne nuit, mon père', 'Bienvenue chez moi'],
           ex='"Barka da yamma" = good evening, "ɗana" = my son, my child. Elders call young people "ɗana" (a girl: "\'yata").',
           exf="« Barka da yamma » = bonsoir, « ɗana » = mon fils, mon enfant (une fille : « 'yata »).",
           talk=talk('elder', 'Barka da yamma, ɗana.', True, 'Yauwa, barka!'))),
    (15, when(None, 'Greet the elder back: it is evening.', "Réponds à l'ancien : c'est le soir.", 'Barka da yamma',
              'Ina kwana = morning, Ina wuni = afternoon, Barka da yamma = evening, Sai da safe = good night.',
              "Ina kwana = matin, Ina wuni = après-midi, Barka da yamma = soir, Sai da safe = bonne nuit.")),
    (18, m(None, '9 pm. Musa goes home to sleep. What does he say?', '21 h. Musa rentre dormir. Que dit-il ?', 'Good night', *TIMES,
           ex='"Sai da safe" = good night: "until the morning".', exf="« Sai da safe » = bonne nuit : « jusqu'au matin ».",
           talk=talk('ugo', 'Sai da safe!', True, 'Sai da safe!'))),
    (20, m(None, 'Amina says "Sai an jima! Sai gobe." What is "Sai gobe"?', "Amina dit « Sai an jima ! Sai gobe. » Que veut dire « Sai gobe » ?",
           'See you tomorrow', ['See you tomorrow', 'Good morning', 'Come here', 'Sit down'],
           ['À demain', 'Bonjour (matin)', 'Viens ici', 'Assieds-toi'], ex='"Gobe" = tomorrow.', exf="« Gobe » = demain.",
           talk=talk('woman', 'Sai an jima! Sai gobe.', True, 'Sai gobe!'))),
], [L1, L2, L4])

L7 = boss('ha-l7-',
          ty(None, 'The elder tests you. Tell him YOUR name: "Sunana …"', "L'ancien te met à l'épreuve. Dis-lui TON prénom : « Sunana … »",
             'Sunana …', 'Sunana … = My name is …', "Sunana … = Je m'appelle …",
             acceptPrefix='Sunana', talk=talk('elder', 'Barka da zuwa, ɗana! Yaya sunanka?', True, 'Madalla, {name}!')),
          m(None, 'The elder is happy with you. What does "Ka yi ƙoƙari" mean?', "L'ancien est content. Que veut dire « Ka yi ƙoƙari » ?",
            'You did well', ['You did well', 'Go home', 'Sit down', 'Come back tomorrow'],
            ['Tu as bien fait', 'Rentre chez toi', 'Assieds-toi', 'Reviens demain'],
            ex='"Ka yi ƙoƙari" = you made an effort, well done. You are now Ɗan Gari, a child of the town (a girl: \'Yar Gari)!',
            exf="« Ka yi ƙoƙari » = tu as fait des efforts, bravo. Te voilà Ɗan Gari, enfant de la ville (une fille : 'Yar Gari) !",
            talk=talk('elder', 'Ka yi ƙoƙari! Yanzu kai ɗan gari ne.', True)),
          [L1, L2, L3, L4], L6)

S1 = [('ha-lesson-1', 'Sannu! Meet Musa and Amina', 'Sannu ! Rencontre Musa et Amina', L1),
      ('ha-lesson-2', "A ɗakin Amina: in Amina's room", "A ɗakin Amina : dans la chambre d'Amina", L2),
      ('ha-lesson-3', 'Sautuka: sounds and hooked letters', 'Sautuka : sons et lettres à crochet', L3),
      ('ha-lesson-4', 'Ina kasuwa take? Finding the way', 'Ina kasuwa take ? Trouver le chemin', L4),
      ('ha-lesson-5', 'Revision: the greetings chest', 'Révision : le coffre des salutations', L5),
      ('ha-lesson-6', 'Ina kwana! A day in the town', 'Ina kwana ! Une journée en ville', L6),
      ('ha-lesson-7', "Jarrabawar Malam: the elder's test", "Jarrabawar Malam : l'épreuve de l'ancien", L7)]

# ══ Section 2: greetings through the day ════════════════════════════════════════════════════════════════════════
A = 'ha-s1b1-'
B1 = topic(A, [
    ('Safe', 'Morning', 'Matin', None, None),
    ('Ina kwana', 'Good morning', 'Bonjour (matin)', '"Ina kwana?" = how did you sleep? Said until about noon.', "« Ina kwana ? » = comment as-tu dormi ? Jusqu'à midi environ."),
    ('Barka da safe', 'Morning blessings', 'Bonne matinée', '"Barka da safe" = blessings on the morning: another morning greeting.',
     "« Barka da safe » = bénédiction du matin : une autre salutation du matin."),
    ('An tashi lafiya?', 'Did you wake up well?', "Tu t'es bien réveillé ?", '"An tashi lafiya?" = was the waking up in health? It fits anyone.',
     "« An tashi lafiya ? » = le réveil s'est bien passé ? Ça convient à tout le monde."),
    ('Lafiya ƙalau', 'Very well', 'Très bien', '"Ƙalau" = perfectly: an even happier "lafiya lau".', "« Ƙalau » = parfaitement : un « lafiya lau » encore plus content."),
    ('Ee', 'Yes', 'Oui', None, None),
    ("A'a", 'No', 'Non', None, None),
], [
    (1, m(None, 'Dawn in the town. Musa comes out of his house. What does he say?', "L'aube en ville. Musa sort de chez lui. Que dit-il ?",
          'Good morning! Did you wake up well?', ['Good morning! Did you wake up well?', 'Good night! Sleep well.', 'Good afternoon! Are you hungry?', 'Welcome! Sit down.'],
          ["Bonjour ! Tu t'es bien réveillé ?", 'Bonne nuit ! Dors bien.', 'Bon après-midi ! Tu as faim ?', 'Bienvenue ! Assieds-toi.'],
          talk=talk('ugo', 'Ina kwana! An tashi lafiya?', True, 'Lafiya lau!'))),
    (4, room(None, 'Gari ya waye. Kashe fitila.', 'lamp', 'closed', 'on', '"Gari ya waye" = the day has dawned. Kashe fitila = put out the lantern.',
             "« Gari ya waye » = le jour s'est levé. Kashe fitila = éteins la lanterne.")),
    (7, room(None, 'Buɗe ƙofa, don Allah.', 'door', 'closed', 'off', 'Morning air: open the door.', "L'air du matin : ouvre la porte.")),
    (10, m(None, 'What does "Ina kwana?" really ask?', "Que demande vraiment « Ina kwana ? » ?", 'How did you sleep?',
           ['How did you sleep?', 'Where are you going?', 'Did you eat?', 'What time is it?'],
           ['Comment as-tu dormi ?', 'Où vas-tu ?', 'Tu as mangé ?', 'Quelle heure est-il ?'],
           ex='"Kwana" = to spend the night: "how was the night?" That is why it is a morning greeting.',
           exf="« Kwana » = passer la nuit : « comment était la nuit ? » D'où la salutation du matin.")),
    (13, act(None, 'Ina kwana, ɗana. Zauna.', 'sit', 'elder', ['stand', 'come', 'water'],
             'The elder greets you and says "Zauna" = sit down.', "L'ancien te salue et dit « Zauna » = assieds-toi.")),
    (16, ty(None, 'Answer the elder: very well.', "Réponds à l'ancien : très bien.", 'Lafiya ƙalau',
            talk=talk('elder', 'An tashi lafiya?', False, 'Madalla!'))),
])

A = 'ha-s1b2-'
B2 = topic(A, [
    ('Rana', 'Sun, daytime', 'Soleil, journée', '"Rana" = the sun, and the daytime it brings.', "« Rana » = le soleil, et la journée."),
    ('Ina wuni', 'Good afternoon', 'Bon après-midi', '"Ina wuni?" = how is the day going? From midday to evening.', "« Ina wuni ? » = comment va la journée ? De midi au soir."),
    ('Aiki', 'Work', 'Travail', None, None),
    ('Sannu da aiki', 'Well done at work', 'Bon travail', '"Sannu da aiki" greets someone who is working: "well done, keep going".',
     "« Sannu da aiki » salue quelqu'un qui travaille : « bravo, courage »."),
    ('Yaya gajiya?', 'How is the tiredness?', 'Et la fatigue ?', 'Hausa asks after the tiredness of someone who has worked or travelled.',
     "On demande des nouvelles de la fatigue de quelqu'un qui a travaillé ou voyagé."),
    ('Ba gajiya', 'No tiredness', 'Pas de fatigue', 'The polite answer: "no tiredness at all".', "La réponse polie : « pas de fatigue du tout »."),
    ('Barka da dawowa', 'Welcome back', 'Bon retour', '"Dawowa" = coming back.', "« Dawowa » = le retour."),
], [
    (2, m(None, 'Noon. Amina greets you in the yard. What does she say?', 'Midi. Amina te salue dans la cour. Que dit-elle ?', 'Good afternoon', *TIMES,
          talk=talk('woman', 'Ina wuni!', True, 'Lafiya lau!'))),
    (5, m(None, 'Musa is sweeping the yard in the hot sun. What do you say to him?', 'Musa balaie la cour sous le soleil. Que lui dis-tu ?',
          'Sannu da aiki', ['Sannu da aiki', 'Sai da safe', 'Yi haƙuri', 'Barka da dawowa'],
          ex='Sannu da aiki = well done at work. Hausa greets people in what they are doing.',
          exf="Sannu da aiki = bon travail. En haoussa, on salue les gens dans ce qu'ils font.")),
    (8, m(None, 'Musa comes home from school: "Na dawo!" What do you answer?', "Musa rentre de l'école : « Na dawo ! » Que réponds-tu ?",
          'Barka da dawowa', ['Barka da dawowa', 'Sai an jima', 'Yi haƙuri', 'Sai da safe'], talk=talk('ugo', 'Na dawo!', True, 'Na gode!'),
          ex='"Na dawo" = I am back. "Barka da dawowa" = welcome back.', exf="« Na dawo » = je suis rentré. « Barka da dawowa » = bon retour.")),
    (11, act(None, 'Zo nan!', 'come', 'woman', ['sit', 'stand', 'kola'], '"Zo nan" = come here: zo = come, nan = here.',
             "« Zo nan » = viens ici : zo = viens, nan = ici.", seated=True)),
    (14, act(None, 'Don Allah, kawo ruwa.', 'water', 'woman', ['sit', 'come', 'kola'], '"Kawo ruwa" = bring water: kawo = bring, ruwa = water.',
             "« Kawo ruwa » = apporte de l'eau : kawo = apporter, ruwa = eau.")),
    (18, m(None, 'Malam Garba comes back from the farm. What do you ask him?', 'Malam Garba revient de la ferme. Que lui demandes-tu ?',
           'Yaya gajiya?', ['Yaya gajiya?', 'Sai da safe', 'Na dawo', 'Ina kwana?'],
           ex='After work: "Yaya gajiya?" He answers "Ba gajiya" (no tiredness), even when he is tired!',
           exf="Après le travail : « Yaya gajiya ? » Il répond « Ba gajiya », même s'il est fatigué !",
           talk=talk('elder', 'Ba gajiya!', True))),
])

A = 'ha-s1b3-'
B3 = topic(A, [
    ('Yamma', 'Evening', 'Soir', None, None),
    ('Dare', 'Night', 'Nuit', None, None),
    ('Barka da yamma', 'Good evening', 'Bonsoir', None, None),
    ('Sai da safe', 'Good night', 'Bonne nuit', '"Sai da safe" = until the morning: good night.', "« Sai da safe » = jusqu'au matin : bonne nuit."),
    ('A kwana lafiya', 'Sleep well', 'Dors bien', '"A kwana lafiya" = may the night be in health.', "« A kwana lafiya » = que la nuit soit paisible."),
    ('Abokina', 'My friend', 'Mon ami', '"Aboki" = friend, "-na" = my. A girl says "ƙawata" for her girl friend.',
     "« Aboki » = ami, « -na » = mon. Une fille dit « ƙawata » pour son amie."),
], [
    (2, room(None, 'Dare ya yi. Kunna fitila.', 'lamp', 'open', 'off', '"Dare ya yi" = night has come. Kunna fitila = light the lantern.',
             "« Dare ya yi » = la nuit est tombée. Kunna fitila = allume la lanterne.")),
    (5, m(None, '6 pm. The elder greets you on his way home. What does he say?', "18 h. L'ancien te salue en rentrant. Que dit-il ?", 'Good evening', *TIMES,
          talk=talk('elder', 'Barka da yamma!', True, 'Yauwa, barka!'))),
    (9, room(None, 'Rufe ƙofa. Sai da safe!', 'door', 'open', 'on', 'Night: close the door, then "Sai da safe" = good night.',
             "La nuit : ferme la porte, puis « Sai da safe » = bonne nuit.")),
    (12, m(None, 'Musa goes to bed. What does he wish you?', 'Musa va se coucher. Que te souhaite-t-il ?', 'Good night, sleep well',
           ['Good night, sleep well', 'Good morning, my friend', 'Welcome back', 'Well done at work'],
           ['Bonne nuit, dors bien', 'Bonjour, mon ami', 'Bon retour', 'Bon travail'],
           talk=talk('ugo', 'Sai da safe, abokina. A kwana lafiya!', True, 'Sai da safe!'))),
    (16, when(None, '9 pm. Which greeting is the best fit now?', '21 h. Quelle salutation convient le mieux ?', 'Sai da safe',
              'Late at night, when people part to sleep: Sai da safe.', "Tard le soir, quand on se quitte pour dormir : Sai da safe.")),
])

A = 'ha-s1b4-'
B4 = topic(A, [
    ('Yau', 'Today', "Aujourd'hui", None, None),
    ('Gobe', 'Tomorrow', 'Demain', None, None),
    ('Jiya', 'Yesterday', 'Hier', None, None),
    ('Sai gobe', 'See you tomorrow', 'À demain', None, None),
    ('Sai wani lokaci', 'See you another time', 'À une autre fois', '"Wani lokaci" = another time.', "« Wani lokaci » = une autre fois."),
    ('Kullum', 'Every day', 'Chaque jour', None, None),
    ('Mako', 'Week', 'Semaine', None, None),
], [
    (2, m(None, 'Amina leaves the market: "Sai an jima! Sai gobe!" When will you see her?', 'Amina quitte le marché : « Sai an jima ! Sai gobe ! » Quand la reverras-tu ?',
          'Tomorrow', ['Tomorrow', 'Yesterday', 'Today', 'Next week'], ['Demain', 'Hier', "Aujourd'hui", 'La semaine prochaine'],
          talk=talk('woman', 'Sai an jima! Sai gobe!', True, 'Sai gobe!'))),
    (6, m(None, 'Musa says "Na je kasuwa jiya." When did he go to the market?', 'Musa dit « Na je kasuwa jiya. » Quand est-il allé au marché ?',
          'Yesterday', ['Yesterday', 'Today', 'Tomorrow', 'Every day'], ['Hier', "Aujourd'hui", 'Demain', 'Chaque jour'],
          ex='"Na je" = I went, "kasuwa" = (to the) market, "jiya" = yesterday.', exf="« Na je » = je suis allé, « kasuwa » = (au) marché, « jiya » = hier.",
          talk=talk('ugo', 'Na je kasuwa jiya.'))),
    (10, act(None, 'Ɗauki kwandona, don Allah.', 'basket', 'woman', ['sit', 'come', 'water'],
             '"Ɗauki" = pick up, "kwando" = basket, "-na" = my.', "« Ɗauki » = ramasse, « kwando » = panier, « -na » = mon.")),
    (14, m(None, 'Which word means "today"?', "Quel mot veut dire « aujourd'hui » ?", 'Yau', ['Yau', 'Gobe', 'Jiya', 'Mako'])),
    (18, act(None, 'Tashi! Mu tafi.', 'stand', 'ugo', ['sit', 'come', 'kola'],
             '"Tashi" = get up. "Mu tafi" = let us go.', "« Tashi » = lève-toi. « Mu tafi » = allons-y.", seated=True)),
])

B5 = revision('ha-s1b5-', [B1, B2, B3, B4])

B6 = day('ha-s1b6-', [
    (1, m(None, 'Morning. Musa is up early. What does he say?', 'Le matin. Musa est debout tôt. Que dit-il ?', 'Good morning! Did you wake up well?',
          ['Good morning! Did you wake up well?', 'Good night! Sleep well.', 'Welcome back!', 'See you tomorrow!'],
          ["Bonjour ! Tu t'es bien réveillé ?", 'Bonne nuit ! Dors bien.', 'Bon retour !', 'À demain !'],
          talk=talk('ugo', 'Ina kwana! An tashi lafiya?', True, 'Lafiya lau!'))),
    (4, room(None, 'Gari ya waye. Kashe fitila.', 'lamp', 'open', 'on', 'The day has dawned: put out the lantern.', "Le jour s'est levé : éteins la lanterne.")),
    (7, act(None, 'Ɗana, kawo ruwa, don Allah.', 'water', 'elder', ['sit', 'come', 'kola'],
            'The elder is working in the heat and asks for water.', "L'ancien travaille sous la chaleur et demande de l'eau.")),
    (10, m(None, 'Amina comes home: "Na dawo!" What do you say?', 'Amina rentre : « Na dawo ! » Que dis-tu ?',
           'Barka da dawowa', ['Barka da dawowa', 'Ina kwana', 'Sai da safe', 'Yi haƙuri'], talk=talk('woman', 'Na dawo!', True, 'Na gode!'))),
    (13, when(None, '6 pm: the elder walks by.', "18 h : l'ancien passe.", 'Barka da yamma', talk=talk('elder', 'Ɗana!', True))),
    (16, room(None, 'Dare ya yi. Kunna fitila.', 'lamp', 'closed', 'off', 'Night has come: light the lantern.', "La nuit est tombée : allume la lanterne.")),
    (19, m(None, 'Musa goes home. What does he say?', 'Musa rentre. Que dit-il ?', 'Good night, see you tomorrow',
           ['Good night, see you tomorrow', 'Good morning, my friend', 'Welcome back', 'Well done at work'],
           ['Bonne nuit, à demain', 'Bonjour, mon ami', 'Bon retour', 'Bon travail'],
           talk=talk('ugo', 'Sai da safe! Sai gobe.', True, 'Sai gobe!'))),
], [B1, B2, B3, B4])

B7 = boss('ha-s1b7-',
          m(None, 'The elder tests your greetings. It is morning. What do you say to him?', "L'ancien teste tes salutations. C'est le matin. Que lui dis-tu ?",
            'Ina kwana, Malam', ['Ina kwana, Malam', 'Sai da safe', 'Barka da yamma', 'Ina wuni'],
            ex='To an elder in the morning: Ina kwana + Malam (sir).', exf="À un ancien le matin : Ina kwana + Malam (monsieur).",
            talk=talk('elder', 'Ɗana, me ake cewa da safe?', False, 'Madalla!')),
          m(None, 'The elder is proud of you. What does he say?', "L'ancien est fier de toi. Que dit-il ?", 'You know how to greet',
            ['You know how to greet', 'You are lazy', 'You are a stranger', 'You are late'],
            ['Tu sais saluer', 'Tu es paresseux', 'Tu es un étranger', 'Tu es en retard'],
            ex='"Ka iya gaisuwa" = you know how to greet: the best praise in a Hausa town.',
            exf="« Ka iya gaisuwa » = tu sais saluer : le plus beau compliment en ville.",
            talk=talk('elder', 'Ka iya gaisuwa!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('ha-s1b-1', 'Safe: the morning', 'Safe : le matin', B1),
      ('ha-s1b-2', 'Rana: the afternoon', "Rana : l'après-midi", B2),
      ('ha-s1b-3', 'Yamma da dare: evening and night', 'Yamma da dare : le soir et la nuit', B3),
      ('ha-s1b-4', 'Yau, gobe, jiya: today, tomorrow, yesterday', "Yau, gobe, jiya : aujourd'hui, demain, hier", B4),
      ('ha-s1b-5', 'Revision: the day chest', 'Révision : le coffre de la journée', B5),
      ('ha-s1b-6', 'Rana guda: a day of greetings', 'Rana guda : une journée de salutations', B6),
      ('ha-s1b-7', "Jarrabawar gaisuwa: the greetings test", "Jarrabawar gaisuwa : l'épreuve des salutations", B7)]

# ══ Section 3: respect ══════════════════════════════════════════════════════════════════════════════════════════
A = 'ha-s1c1-'
C1 = topic(A, [
    ('Na gode', 'Thank you', 'Merci', None, None),
    ('Yi haƙuri', 'Sorry', 'Pardon', '"Yi haƙuri" = have patience: the everyday sorry.', "« Yi haƙuri » = aie de la patience : le pardon de tous les jours."),
    ('Ba komai', 'No problem', 'Pas de souci', '"Ba komai" = it is nothing.', "« Ba komai » = ce n'est rien."),
    ('Kai', 'You (to a boy or man)', 'Toi (à un garçon)', '"Kai" = you, to a boy or a man. It also means "head".', "« Kai » = toi, à un garçon ou un homme. Veut aussi dire « tête »."),
    ('Ke', 'You (to a girl or woman)', 'Toi (à une fille)', None, None),
    ('Ku', 'You (to a group)', 'Vous', '"Ku" = you, to more than one person; also to greet a family warmly.', "« Ku » = vous, à plusieurs ; aussi pour saluer une famille."),
    ('Shi', 'He', 'Il', None, None),
], [
    (1, m(None, 'Hausa has three words for "you". Which one do you use with Amina?', 'Le haoussa a trois mots pour « tu ». Lequel utilises-tu avec Amina ?',
          'Ke', ['Ke', 'Kai', 'Ku', 'Shi'],
          ex='Amina is a girl: "ke". To Musa: "kai". To both of them: "ku". Shi = he.',
          exf="Amina est une fille : « ke ». À Musa : « kai ». Aux deux : « ku ». Shi = il.")),
    (5, m(None, 'Musa gives you a mango. How do you thank him?', 'Musa te donne une mangue. Comment le remercies-tu ?',
          'Na gode', ['Na gode', 'Yi haƙuri', 'Ba komai', 'Sannu da aiki'], talk=talk('ugo', 'Karɓa!', True, 'Ba komai!'),
          ex='"Karɓa" = take it. You say "Na gode", he says "Ba komai".', exf="« Karɓa » = prends. Tu dis « Na gode », il répond « Ba komai ».")),
    (9, act(None, 'Don Allah, kawo goro.', 'kola', 'woman', ['sit', 'come', 'water'],
            '"Goro" = kola nut, offered to welcome guests and elders. Kawo = bring.', "« Goro » = noix de kola, offerte aux invités et aux anciens. Kawo = apporter.")),
    (13, m(None, "You step on the elder's foot. What do you say?", "Tu marches sur le pied de l'ancien. Que dis-tu ?", 'Yi haƙuri, Malam',
           ['Yi haƙuri, Malam', 'Na gode', 'Ba komai', 'Barka da dawowa'], ex='To an elder: "Yi haƙuri" + "Malam".', exf="À un ancien : « Yi haƙuri » + « Malam ».")),
    (17, act(None, 'Zauna, ɗana.', 'sit', 'elder', ['stand', 'come', 'kola'], 'The elder tells you to sit: "zauna".', "L'ancien te dit de t'asseoir : « zauna ».")),
])

A = 'ha-s1c2-'
C2 = topic(A, [
    ('Durƙusa', 'Kneel, squat down', "S'agenouiller, s'accroupir", None, None),
    ('Malam', 'Sir, teacher', 'Monsieur, maître', '"Malam" = sir, and a teacher or learned man.', "« Malam » = monsieur, et un maître, un savant."),
    ('Malama', 'Madam, teacher', 'Madame, maîtresse', None, None),
    ('Baba', 'Father', 'Père', None, None),
    ('Inna', 'Mother', 'Mère', None, None),
    ('Yaro', 'Boy', 'Garçon', None, None),
    ('Yarinya', 'Girl', 'Fille', None, None),
    ('Kunya', 'Modesty', 'Pudeur, retenue', '"Kunya" = modesty, restraint: a core Hausa value, shown in front of elders.',
     "« Kunya » = pudeur, retenue : une valeur clé, montrée devant les anciens."),
], [
    (1, m(None, 'Traditionally, how does a Hausa boy greet an elder?', "Traditionnellement, comment un garçon haoussa salue-t-il un ancien ?",
          'He squats down low', ['He squats down low', 'He waves from far', 'He hugs him', 'He says nothing'],
          ['Il s\'accroupit bas', 'Il fait signe de loin', 'Il le serre dans ses bras', 'Il ne dit rien'],
          ex='He goes down low (durƙusa), eyes lowered, voice soft, and greets first.',
          exf="Il s'abaisse (durƙusa), les yeux baissés, la voix douce, et salue le premier.")),
    (4, m(None, 'And how does a Hausa girl greet an elder?', 'Et comment une fille haoussa salue-t-elle un ancien ?', 'She kneels',
          ['She kneels', 'She lies flat', 'She claps', 'She sings'], ["Elle s'agenouille", 'Elle se couche', 'Elle applaudit', 'Elle chante'],
          ex='Amina kneels and says "Ina kwana, Malam", without looking straight into his eyes.',
          exf="Amina s'agenouille et dit « Ina kwana, Malam », sans le regarder droit dans les yeux.")),
    (7, act(None, 'Tashi! Malam ya zo.', 'stand', 'woman', ['sit', 'come', 'water'],
            'When an elder arrives, stand up to greet him. "Malam ya zo" = Malam has come.',
            "Quand un ancien arrive, lève-toi pour le saluer. « Malam ya zo » = Malam est arrivé.", seated=True)),
    (10, ty(None, "Greet Amina's mother: good morning, madam.", "Salue la mère d'Amina : bonjour, madame.", 'Ina kwana, Malama',
            talk=talk('woman', 'Ga Innata.', False, 'Madalla!'))),
    (14, m(None, 'Why do Hausa children greet elders this way?', 'Pourquoi les enfants haoussa saluent-ils les anciens ainsi ?', 'To show respect',
           ['To show respect', 'Because they are tired', 'To ask for money', 'It is a game'],
           ['Pour montrer le respect', "Parce qu'ils sont fatigués", "Pour demander de l'argent", "C'est un jeu"],
           ex='Respect (girmamawa) and modesty (kunya) are at the heart of Hausa manners.', exf="Le respect (girmamawa) et la pudeur (kunya) sont au cœur des manières haoussa.")),
    (18, act(None, 'Zo nan, ɗana.', 'come', 'elder', ['sit', 'stand', 'kola'], 'The elder calls you over.', "L'ancien t'appelle.")),
])

A = 'ha-s1c3-'
C3 = topic(A, [
    ('Sannu da aiki', 'Well done at work', 'Bon travail', None, None),
    ('Sannu da zuwa', 'Welcome, as you arrive', "Bienvenue, à l'arrivée", '"Sannu da zuwa" greets someone the moment they arrive.', "« Sannu da zuwa » salue quelqu'un dès son arrivée."),
    ('Sannu da hutawa', 'Greetings as you rest', 'Salut, toi qui te reposes', '"Hutawa" = resting: said to people sitting at ease.', "« Hutawa » = repos : aux gens assis tranquilles."),
    ('Kwana biyu', 'Long time no see', 'Ça fait longtemps', '"Kwana biyu" = "two nights": the friendly way to say it has been a while.',
     "« Kwana biyu » = « deux nuits » : la façon amicale de dire que ça fait longtemps."),
    ('Barka da Sallah', 'Happy festival (Sallah)', 'Bonne fête (Sallah)', '"Sallah" = the big festivals at the end of Ramadan and at Tabaski.',
     "« Sallah » = les grandes fêtes de fin du Ramadan et de Tabaski."),
    ('Ina taya ka murna', 'Congratulations', 'Félicitations', '"Ina taya ka murna" = I share your joy (to a girl: "ki").', "« Ina taya ka murna » = je partage ta joie (à une fille : « ki »)."),
], [
    (1, m(None, 'What do greetings that start with "Sannu da" do?', 'À quoi servent les salutations qui commencent par « Sannu da » ?',
          'Greet someone in what they are doing', ['Greet someone in what they are doing', 'Say goodbye forever', 'Ask for food', 'Count to ten'],
          ["Saluer quelqu'un dans ce qu'il fait", 'Dire adieu', 'Demander à manger', "Compter jusqu'à dix"],
          ex='"Sannu da" + the moment: work, arriving, resting. There is one for almost everything!',
          exf="« Sannu da » + le moment : travail, arrivée, repos. Il y en a pour presque tout !")),
    (4, m(None, 'You arrive at Amina\'s home. She calls "Sannu da zuwa! Shigo!" What does "Shigo" mean?', "Tu arrives chez Amina. Elle dit « Sannu da zuwa ! Shigo ! » Que veut dire « Shigo » ?",
          'Come in', ['Come in', 'Go away', 'Sit down', 'Wait outside'], ['Entre', "Va-t'en", 'Assieds-toi', 'Attends dehors'],
          talk=talk('woman', 'Sannu da zuwa! Shigo!', True, 'Na gode!'),
          ex='Visitors wait at the zaure (the entrance hall) until they are told "Shigo!" = come in.',
          exf="Les visiteurs attendent au zaure (l'entrée) jusqu'à ce qu'on leur dise « Shigo ! » = entre.")),
    (8, m(None, "You have not seen the elder for a month. What do you say?", "Tu n'as pas vu l'ancien depuis un mois. Que dis-tu ?", 'Kwana biyu, Malam',
          ['Kwana biyu, Malam', 'Sannu da aiki', 'Barka da dawowa', 'Sai an jima'], talk=talk('elder', 'Ɗana! Kai ne?', True, 'Kwana biyu!'))),
    (12, act(None, 'Sannu da hutawa! Zauna, don Allah.', 'sit', 'woman', ['stand', 'come', 'water'], 'They are sitting: join them.', "Ils sont assis : rejoins-les.")),
    (15, m(None, 'Musa passed his exams. What do you tell him?', 'Musa a réussi ses examens. Que lui dis-tu ?', 'Ina taya ka murna!',
           ['Ina taya ka murna!', 'Yi haƙuri!', 'Sai da safe!', 'Kwana biyu!'], talk=talk('ugo', 'Na ci jarrabawa!', True, 'Na gode!'),
           ex='"Na ci jarrabawa" = I passed the exam. "Ina taya ka murna" = congratulations.',
           exf="« Na ci jarrabawa » = j'ai réussi l'examen. « Ina taya ka murna » = félicitations.")),
])

A = 'ha-s1c4-'
C4 = topic(A, [
    ('Ina gida?', 'How is home?', 'Et la maison ?', '"Ina gida?" = how is home? It asks after everyone living there.', "« Ina gida ? » = et la maison ? On demande des nouvelles de tous."),
    ('Ina iyali?', 'How is your family?', 'Comment va ta famille ?', None, None),
    ('Suna lafiya', 'They are fine', 'Ils vont bien', None, None),
    ('Ina yara?', 'How are the children?', 'Et les enfants ?', None, None),
    ('Gaida Inna', 'Greet your mother for me', 'Salue ta mère pour moi', None, None),
    ('Ƙane', 'Younger brother', 'Petit frère', None, None),
    ('Ƙanwa', 'Younger sister', 'Petite sœur', None, None),
], [
    (2, m(None, 'The elder asks: "Ɗana, ina gida?" What does he want to know?', "L'ancien demande : « Ɗana, ina gida ? » Que veut-il savoir ?",
          'How your family is', ['How your family is', 'Where your house is', 'What you ate', 'How old you are'],
          ['Comment va ta famille', 'Où est ta maison', 'Ce que tu as mangé', 'Quel âge tu as'],
          talk=talk('elder', 'Ɗana, ina gida?', False, 'Madalla!'))),
    (5, ty(None, 'Answer the elder: all is well at home.', "Réponds à l'ancien : tout va bien à la maison.", 'Lafiya lau',
           '"Lafiya lau" answers every "Ina ...?" question: all is well.', "« Lafiya lau » répond à toutes les questions « Ina ... ? » : tout va bien.")),
    (8, m(None, 'Amina says goodbye: "Gaida Inna!" What does she ask you to do?', 'Amina te quitte : « Gaida Inna ! » Que te demande-t-elle ?',
          'Greet your mother for her', ['Greet your mother for her', 'Call your mother now', 'Cook for your mother', 'Go to the market'],
          ['Saluer ta mère pour elle', 'Appeler ta mère maintenant', 'Cuisiner pour ta mère', 'Aller au marché'],
          talk=talk('woman', 'Sai an jima! Gaida Inna!', True, 'Za ta ji!'),
          ex='The answer is "Za ta ji" = she will hear (I will pass it on).', exf="On répond « Za ta ji » = elle l'entendra (je transmettrai).")),
    (12, m(None, 'Amina is younger than Musa, his little sister. What is she to him?', "Amina est plus jeune que Musa, sa petite sœur. Qu'est-elle pour lui ?",
           'Ƙanwa', ['Ƙanwa', 'Ƙane', 'Baba', 'Inna'],
           ex='Ƙanwa = younger sister, ƙane = younger brother.', exf="Ƙanwa = petite sœur, ƙane = petit frère.")),
    (16, act(None, 'Kawo wa Baba ruwa.', 'water', 'woman', ['sit', 'come', 'kola'], '"Kawo wa Baba" = bring (to) father.', "« Kawo wa Baba » = apporte à père.")),
])

C5 = revision('ha-s1c5-', [C1, C2, C3, C4])

C6 = day('ha-s1c6-', [
    (1, m(None, "You reach Gidan Sarki, the Emir's palace. Malam Garba sits at the gate. What do you say?",
          "Tu arrives au Gidan Sarki, le palais de l'émir. Malam Garba est assis à la porte. Que dis-tu ?",
          'Sannu da hutawa, Malam', ['Sannu da hutawa, Malam', 'Barka da dawowa', 'Na dawo', 'Sai da safe'],
          talk=talk('elder', 'Sannu da zuwa, ɗana!', True, 'Yauwa, Malam!'))),
    (4, act(None, 'Zo nan, ɗana.', 'come', 'elder', ['sit', 'stand', 'water'], 'The elder calls you over.', "L'ancien t'appelle.")),
    (7, act(None, 'Zauna.', 'sit', 'elder', ['stand', 'come', 'kola'], 'Sit when the elder tells you to.', "Assieds-toi quand l'ancien te le dit.")),
    (10, act(None, 'Don Allah, kawo wa Malam goro.', 'kola', 'woman', ['sit', 'come', 'water'], 'Kola (goro) for the elder: welcome and respect.',
             "La kola (goro) pour l'ancien : accueil et respect.", seated=True)),
    (13, act(None, 'Kawo ruwa.', 'water', 'elder', ['sit', 'come', 'kola'], 'Bring the elder water.', "Apporte de l'eau à l'ancien.")),
    (16, ty(None, 'The elder asks after your family. Answer: they are fine.', "L'ancien demande des nouvelles de ta famille. Réponds : ils vont bien.",
            'Suna lafiya', talk=talk('elder', 'Ina iyali?', False, 'Madalla!'))),
    (19, m(None, 'You leave the palace. What do you say to the elder?', "Tu quittes le palais. Que dis-tu à l'ancien ?", 'Sai an jima, Malam',
           ['Sai an jima, Malam', 'Sai an jima', 'Na dawo', 'Barka da dawowa'], ex='To an elder, add "Malam" (sir) or "Malama" (madam).',
           exf="À un ancien, ajoute « Malam » ou « Malama ».")),
], [C1, C2, C3, C4])

C7 = boss('ha-s1c7-',
          m(None, "The elder's respect test. He walks in while you sit. What do you do first?", "L'épreuve du respect. L'ancien entre alors que tu es assis. Que fais-tu d'abord ?",
            'Stand up and greet him', ['Stand up and greet him', 'Stay seated', 'Walk away', 'Wave from far'],
            ['Me lever et le saluer', 'Rester assis', "M'en aller", 'Faire signe de loin'],
            talk=talk('elder', 'Sannu da hutawa!', True, 'Madalla!')),
          m(None, 'The elder smiles. What is "mutumin kirki"?', "L'ancien sourit. Qu'est-ce qu'un « mutumin kirki » ?", 'A person of good character',
            ['A person of good character', 'A market trader', 'A drummer', 'A farmer'],
            ['Une personne de bon caractère', 'Un commerçant', 'Un tambourineur', 'Un fermier'],
            ex='"Mutumin kirki" = a good, well-mannered person: the Hausa ideal. That is you now!',
            exf="« Mutumin kirki » = une personne bonne et bien élevée : l'idéal haoussa. C'est toi maintenant !",
            talk=talk('elder', 'Kai mutumin kirki ne!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('ha-s1c-1', 'Kai, ke, ku: who is "you"?', 'Kai, ke, ku : qui est « tu » ?', C1),
      ('ha-s1c-2', 'Durƙusawa: greeting elders', 'Durƙusawa : saluer les anciens', C2),
      ('ha-s1c-3', 'Sannu da…: a greeting for every moment', 'Sannu da… : une salutation pour chaque moment', C3),
      ('ha-s1c-4', 'Ina gida? Asking after the family', 'Ina gida ? Demander des nouvelles de la famille', C4),
      ('ha-s1c-5', 'Revision: the respect chest', 'Révision : le coffre du respect', C5),
      ('ha-s1c-6', 'Ziyara a Gidan Sarki: a visit to the palace', 'Ziyara a Gidan Sarki : une visite au palais', C6),
      ('ha-s1c-7', "Jarrabawar girmamawa: the elder's respect test", "Jarrabawar girmamawa : l'épreuve du respect", C7)]

if __name__ == '__main__':
    hk.drop_old(OLD)
    hk.write(START, END, 1, {1: S1, 2: S2, 3: S3})
