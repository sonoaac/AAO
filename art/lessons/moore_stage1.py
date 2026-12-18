"""Mooré stage 1, Tẽn-sʋka (the middle of town): 3 sections x 7 lessons (12/17, notes/moore-plan.md).
Mirrors IGBO stage 1 lesson for lesson: 1 Greetings & introductions  2 Greetings through the day  3 Respect and everyday.
Re-run:  python art/lessons/moore_stage1.py      (sources: art/MOORE_RESEARCH.md; every line needs native review)
"Ne y yibeoogo" = good morning (polite y fits anyone); the answer is "Naaba" from a man, "Ẽyyn" from a woman.
"Laafɩ bee?" -> "Laafɩ bala." = how are you -> fine. "Fo yʋʋr la bõe?" -> "Mam yʋʋr la a …". The definite ending is -ã:
kʋɩlenga -> kʋɩlengã (the door), bugum -> bugmã (the light). Commands are the bare verb: pak, pag, widg, kiis, zĩnd, yik.
Dictionary-backed sentences used as they stand: "Widg bugmã tɩ yaa lika", "Kiis bugmã", "Wa ka", "Maneg n togs",
"Y kabr tɩ m looge", "Wẽnd na kõ-d nindaare", "Wẽnd na kõ-d bilfu", "Wẽnd na gãneg-y bãane", "Y yibeoog yaa laafɩ?"."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('lk', Path(__file__).resolve().parent / 'moore_kit.py')
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
m, ty, talk, when, room, road, ball, act = lk.m, lk.ty, lk.talk, lk.when, lk.room, lk.road, lk.ball, lk.act
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
START, END = '  // >>> stage-1 (art/lessons/moore_stage1.py)', '  // <<< stage-1'
TIMES_EN = ['Good morning', 'Good afternoon', 'Good evening', 'Good night']
TIMES_FR = ['Bonjour (le matin)', "Bon après-midi", 'Bonsoir', 'Bonne nuit']
ANSWER = ('A man answers a greeting with "Naaba", a woman with "Ẽyyn": both mean yes, thank you, I greet you too.',
          "Un homme répond à une salutation par « Naaba », une femme par « Ẽyyn » : oui, merci, je te salue aussi.")

# ══ Section 1: greetings & introductions (Igbo: Ndewo! / Adaeze's room / sounds / the way / revision / a day / test) ══
A = 'mo-l1-'
L1 = topic(A, [
    ('Ne y yibeoogo', 'Good morning', 'Bonjour (le matin)', '"Ne y yibeoogo" = with you and the morning: good morning, to anyone.',
     "« Ne y yibeoogo » = avec vous et le matin : bonjour, à tout le monde."),
    ('Naaba', 'Yes, thank you (a man answers)', "Oui, merci (réponse d'un homme)", ANSWER[0], ANSWER[1]),
    ('Ẽyyn', 'Yes, thank you (a woman answers)', "Oui, merci (réponse d'une femme)", ANSWER[0], ANSWER[1]),
    ('Laafɩ bee?', 'How are you?', 'Ça va ?', '"Laafɩ" = health, peace; "bee" = is there: is there peace? How are you?',
     "« Laafɩ » = santé, paix ; « bee » = il y a : y a-t-il la paix ? Ça va ?"),
    ('Laafɩ bala', 'I am fine', 'Ça va bien', '"Laafɩ bala" = peace only: all is fine.', "« Laafɩ bala » = la paix seulement : tout va bien."),
    ('Yʋʋre', 'Name', 'Nom', None, None),
    ('Fo yʋʋr la bõe?', 'What is your name?', "Comment tu t'appelles ?", '"Fo" = your, "yʋʋr" = name, "bõe" = what: your name is what?',
     "« Fo » = ton, « yʋʋr » = nom, « bõe » = quoi : ton nom est quoi ?"),
    ('Barka', 'Thank you', 'Merci', '"Barka" = thank you; "Y barka" = thank you (to you, politely).', "« Barka » = merci ; « Y barka » = merci (à vous, poliment)."),
], [
    (1, m(None, 'Noaga waves at you across the street. What is he saying?', "Noaga te fait signe de l'autre côté de la rue. Que dit-il ?", 'Good morning',
          ['Good morning', 'Goodbye', 'Thank you', 'Sorry'], ['Bonjour', 'Au revoir', 'Merci', 'Pardon'],
          ex='"Ne y yibeoogo!" = good morning. A boy answers "Naaba!", a girl "Ẽyyn!"', exf="« Ne y yibeoogo ! » = bonjour. Un garçon répond « Naaba ! », une fille « Ẽyyn ! »",
          talk=talk('ugo', 'Ne y yibeoogo!', True, 'Naaba!'))),
    (4, m(None, 'Rasmata asks you something. What does she want to know?', 'Rasmata te demande quelque chose. Que veut-elle savoir ?',
          'How you are', ['How you are', 'Your name', 'Where you live', 'Your age'],
          ['Comment tu vas', 'Ton nom', 'Où tu habites', 'Ton âge'],
          ex='"Laafɩ bee?" = how are you?', exf="« Laafɩ bee ? » = ça va ?", talk=talk('woman', 'Ne y yibeoogo! Laafɩ bee?', False, 'Laafɩ bala!'))),
    (7, ty(None, 'Answer Rasmata: tell her you are fine.', "Réponds à Rasmata : dis-lui que tu vas bien.", 'Laafɩ bala',
           '"Laafɩ bala" = I am fine (only peace).', "« Laafɩ bala » = ça va bien (la paix seulement).")),
    (10, m(None, 'What does Noaga ask you?', 'Que te demande Noaga ?', 'What is your name?',
           ['What is your name?', 'How are you?', 'Where are you going?', 'How old are you?'],
           ["Comment tu t'appelles ?", 'Comment ça va ?', 'Où vas-tu ?', 'Quel âge as-tu ?'],
           talk=talk('ugo', 'Fo yʋʋr la bõe?'))),
    (11, ty(None, 'Answer Noaga with YOUR name: "Mam yʋʋr la a…"', "Réponds à Noaga avec TON prénom : « Mam yʋʋr la a… »",
            'Mam yʋʋr la a …', 'Mam yʋʋr la a… = My name is … (mam = I, my; yʋʋr = name; la = is).',
            "Mam yʋʋr la a… = Je m'appelle … (mam = je, mon ; yʋʋr = nom ; la = est).",
            acceptPrefix='Mam yʋʋr la a', talk=talk('ugo', 'Fo yʋʋr la bõe?', False, 'Ne y waoongo, {name}!'))),
    (14, m(None, 'What is Rasmata telling you?', 'Que te dit Rasmata ?', 'Her name', ['Her name', 'Her age', 'Her town', 'Her job'],
           ['Son prénom', 'Son âge', 'Sa ville', 'Son métier'], ex='"Mam yʋʋr la a Rasmata" = my name is Rasmata.',
           exf="« Mam yʋʋr la a Rasmata » = je m'appelle Rasmata.", talk=talk('woman', 'Mam yʋʋr la a Rasmata.'))),
    (17, m(None, 'In "Mam yʋʋr la a Rasmata", which word means "my"?', 'Dans « Mam yʋʋr la a Rasmata », quel mot veut dire « mon » ?', 'Mam',
           ['Mam', 'yʋʋr', 'la', 'a'],
           ex='"Mam" = I, my; "fo" = you, your: fo yʋʋr = your name. "a" comes before a name: a Rasmata.',
           exf="« Mam » = je, mon ; « fo » = tu, ton : fo yʋʋr = ton nom. « a » vient devant un prénom : a Rasmata.")),
    (20, m(None, 'Rasmata gives you a banana. What do you say?', 'Rasmata te donne une banane. Que dis-tu ?', 'Barka',
           ['Barka', 'Ne y yibeoogo', 'Laafɩ bala', 'Laafɩ bee'], talk=talk('woman', 'Rɩk!', False, 'Barka!'))),
])

A = 'mo-l2-'
L2 = topic(A, [
    ('Kʋɩlenga', 'Door', 'Porte', None, None),
    ('Bugum', 'Fire, light', 'Feu, lumière', None, None),
    ('Roogo', 'Room, house', 'Chambre, case', None, None),
    ('Pak', 'Open', 'Ouvre', '"Pak" = open! Mooré commands are the bare verb.', "« Pak » = ouvre ! Les ordres en mooré sont le verbe tout seul."),
    ('Pag kʋɩlengã', 'Close the door', 'Ferme la porte', '"Pag" = close; "kʋɩlengã" = the door. The ending "-ã" = the.',
     "« Pag » = ferme ; « kʋɩlengã » = la porte. La terminaison « -ã » = le, la."),
    ('Widg', 'Switch on, light', 'Allume', None, None),
    ('Kiis bugmã', 'Put out the light', 'Éteins la lumière', '"Kiis" = put out; "bugmã" = the light, the fire.', "« Kiis » = éteins ; « bugmã » = la lumière, le feu."),
    ('Fɩtla', 'Lamp', 'Lampe', None, None),
], [
    (2, room(None, 'Pag kʋɩlengã.', 'door', 'open', 'on', '"Pag kʋɩlengã" = close the door.', "« Pag kʋɩlengã » = ferme la porte.")),
    (6, room(None, 'Kiis bugmã.', 'lamp', 'closed', 'on', '"Kiis bugmã" = put out the light.', "« Kiis bugmã » = éteins la lumière.")),
    (10, room(None, 'Pak kʋɩlengã.', 'door', 'closed', 'off', '"Pak kʋɩlengã" = open the door.', "« Pak kʋɩlengã » = ouvre la porte.")),
    (14, room(None, 'Widg bugmã.', 'lamp', 'open', 'off', '"Widg bugmã" = switch on the light.', "« Widg bugmã » = allume la lumière.")),
    (17, room(None, 'Widg bugmã tɩ yaa lika.', 'lamp', 'closed', 'off', '"Widg bugmã tɩ yaa lika" = switch on the light, it is dark (lika = dark).',
              "« Widg bugmã tɩ yaa lika » = allume la lumière, il fait sombre (lika = sombre).")),
    (19, m(None, 'Rasmata says "Y barka!" after you help her. What does it mean?', "Rasmata dit « Y barka ! » après ton aide. Qu'est-ce que ça veut dire ?",
           'Thank you', ['Thank you', 'Good morning', 'Close the door', 'Sit down'], ['Merci', 'Bonjour', 'Ferme la porte', 'Assieds-toi'],
           ex='"Y barka" = thank you, said politely ("y" = you, polite).', exf="« Y barka » = merci, dit poliment (« y » = vous, poli).",
           talk=talk('woman', 'Y barka!', False, 'Naaba!'))),
])

A = 'mo-l3-'
L3 = topic(A, [
    ('Yaa sõama', 'It is good', "C'est bien", '"Yaa" = it is, "sõama" = good, well. "õ" is a nasal o, as in French "bon".',
     "« Yaa » = c'est, « sõama » = bien. « õ » est un o nasal, comme dans « bon »."),
    ('Bĩisim', 'Milk', 'Lait', '"ĩ" is a nasal i: the air goes through the nose, as in French "vin".', "« ĩ » est un i nasal : l'air passe par le nez, comme dans « vin »."),
    ('Koom', 'Water', 'Eau', '"oo" is long: KOHM.', "« oo » est long."),
    ('Yik', 'Stand up', 'Lève-toi', None, None),
    ('Mam wʋmame', 'I understand', 'Je comprends', '"Wʋm" = hear, understand; "mam wʋmame" = I have heard: I understand.',
     "« Wʋm » = entendre, comprendre ; « mam wʋmame » = j'ai entendu : je comprends."),
    ('Mam ka wʋmd ye', 'I do not understand', 'Je ne comprends pas', '"Ka … ye" around the verb = not.', "« Ka … ye » autour du verbe = ne … pas."),
    ('Maneg n togs', 'Say it again', 'Répète', '"Maneg" = again, "togs" = say: say it again.', "« Maneg » = encore, « togs » = dis : redis-le."),
    ('Bilf-bilfu', 'Slowly', 'Doucement', None, None),
], [
    (1, m(None, 'How is "ʋ" said, as in "wʋm" (hear)?', 'Comment se dit « ʋ », comme dans « wʋm » (entendre) ?', 'Between u and o',
          ['Between u and o', 'Like the v in van', 'Like "y"', 'It is silent'],
          ['Entre u et o', 'Comme le v de « vélo »', 'Comme « y »', 'Il est muet'],
          ex='ʋ = an open u, between u and o (as in "put"). ɩ = an open i, between i and e (as in "bit"). ɛ = the e of "bed".',
          exf="ʋ = un u ouvert, entre u et o. ɩ = un i ouvert, entre i et é. ɛ = le è de « mère »."),
     ),
    (5, m(None, 'What does the wavy mark mean, as in "bĩisim" or "sõama"?', 'Que veut dire le tilde, comme dans « bĩisim » ou « sõama » ?',
          'The vowel goes through the nose', ['The vowel goes through the nose', 'The word is shouted', 'The letter is silent', 'Nothing'],
          ['La voyelle passe par le nez', 'Le mot est crié', 'La lettre est muette', 'Rien'],
          ex='ã ẽ ĩ õ ũ are nasal vowels, as in French "an, vin, bon". Double vowels are long: koom (water).',
          exf="ã ẽ ĩ õ ũ sont des voyelles nasales, comme « an, vin, bon ». Les voyelles doubles sont longues : koom (eau).")),
    (8, m(None, 'How do you say "not" with a Mooré verb?', 'Comment dit-on « ne ... pas » avec un verbe mooré ?', 'Put ka before the verb and ye at the end',
          ['Put ka before the verb and ye at the end', 'Put ka after the verb', 'Say it louder', 'Change nothing'],
          ['Mettre ka avant le verbe et ye à la fin', 'Mettre ka après le verbe', 'Le dire plus fort', 'Ne rien changer'],
          ex='"Mam wʋmame" = I understand, "Mam ka wʋmd ye" = I do not understand.', exf="« Mam wʋmame » = je comprends, « Mam ka wʋmd ye » = je ne comprends pas.")),
    (11, m(None, 'In "Mam wʋmame", what does "mam" mean?', 'Dans « Mam wʋmame », que veut dire « mam » ?', 'I',
           ['I', 'You', 'We', 'They'], ['Je', 'Tu', 'Nous', 'Ils'],
           ex='"Mam" = I (short form "m"); "fo" = you (short form "f").', exf="« Mam » = je (forme courte « m ») ; « fo » = tu (forme courte « f »).")),
    (14, m(None, 'Which word means "stand up"?', 'Quel mot veut dire « lève-toi » ?', 'Yik', ['Yik', 'Pak', 'Pag', 'Widg'])),
    (17, m(None, 'Rasmata speaks too fast. What do you say?', 'Rasmata parle trop vite. Que dis-tu ?', 'Maneg n togs',
           ['Maneg n togs', 'Mam wʋmame', 'Ne y yibeoogo', 'Barka'],
           ex='"Maneg n togs" = say it again. Add "bilf-bilfu" = slowly.', exf="« Maneg n togs » = répète. Ajoute « bilf-bilfu » = doucement.",
           talk=talk('woman', 'Ne y yibeoogo! Laafɩ bee? Fo yʋʋr la bõe?', False))),
    (20, m(None, 'Noaga explains, and now you understand. What do you say?', 'Noaga explique, et maintenant tu comprends. Que dis-tu ?', 'Mam wʋmame',
           ['Mam wʋmame', 'Mam ka wʋmd ye', 'Maneg n togs', 'Ne y yibeoogo'])),
])

A = 'mo-l4-'
L4 = topic(A, [
    ('Raaga', 'Market', 'Marché', None, None),
    ('Lekolle', 'School', 'École', '"Lekolle" comes from French "l\'école".', "« Lekolle » vient du français « l'école »."),
    ('Rɩtgo', 'Right', 'Droite', '"Gõdg rɩtgo" = turn right.', "« Gõdg rɩtgo » = tourne à droite."),
    ('Goabga', 'Left', 'Gauche', '"Gõdg goabga" = turn left.', "« Gõdg goabga » = tourne à gauche."),
    ('Kẽng susi', 'Go straight', 'Va tout droit', '"Kẽng" = go, "susi" = straight: go straight on.', "« Kẽng » = va, « susi » = tout droit."),
    ('Goeele', 'Chair', 'Chaise', None, None),
    ('Boata', 'Box, chest', 'Boîte, coffre', None, None),
], [
    (1, m(None, 'Noaga is lost. What is he asking?', 'Noaga est perdu. Que demande-t-il ?', 'Where is the market?',
          ['Where is the market?', 'Where is the school?', 'What is your name?', 'How are you?'],
          ['Où est le marché ?', "Où est l'école ?", "Comment tu t'appelles ?", 'Comment ça va ?'],
          ex='"Raagã bɛɛ?" = where is the market? (bɛɛ = where is)', exf="« Raagã bɛɛ ? » = où est le marché ? (bɛɛ = où est)",
          talk=talk('ugo', 'Raagã bɛɛ?'))),
    (3, road(None, 'Kẽng susi!', 'straight', '"Kẽng susi" = go straight: the market is ahead.', "« Kẽng susi » = va tout droit : le marché est devant.")),
    (6, road(None, 'Gõdg rɩtgo!', 'right', '"Gõdg rɩtgo" = turn to the right: the school.', "« Gõdg rɩtgo » = tourne à droite : l'école.")),
    (9, road(None, 'Gõdg goabga!', 'left', '"Gõdg goabga" = turn to the left: home.', "« Gõdg goabga » = tourne à gauche : la maison.")),
    (12, road(None, 'Lebg n kuili!', 'back', '"Lebg n kuili" = go back home (lebg = go back).', "« Lebg n kuili » = retourne à la maison (lebg = retourne).")),
    (15, ball(None, 'Ning ballã goeelã zugu!', 'elu', '"Zugu" = on top: goeelã zugu = on the chair. (ning = put, ballã = the ball)', "« Zugu » = dessus : goeelã zugu = sur la chaise. (ning = mets, ballã = le ballon)")),
    (17, ball(None, 'Ning ballã goeelã tẽngre!', 'okpuru', '"Tẽngre" = under.', "« Tẽngre » = sous.")),
    (19, ball(None, 'Ning ballã boatã pʋgẽ!', 'ime', '"Pʋgẽ" = inside: boatã pʋgẽ = in the box.', "« Pʋgẽ » = dedans : boatã pʋgẽ = dans la boîte.")),
    (20, ball(None, 'Ning ballã goeelã saeegẽ!', 'akuku', '"Saeegẽ" = beside, near.', "« Saeegẽ » = à côté, près.")),
])

L5 = revision('mo-l5-', [L1, L2, L3, L4])

L6 = day('mo-l6-', [
    (1, m(None, '7 in the morning. Noaga greets you. What does he say?', '7 h du matin. Noaga te salue. Que dit-il ?', 'Good morning',
          TIMES_EN, TIMES_FR,
          ex='"Ne y yibeoogo" = good morning (yibeoogo = the morning). You answer "Naaba!" (a boy) or "Ẽyyn!" (a girl).',
          exf="« Ne y yibeoogo » = bonjour (yibeoogo = le matin). Tu réponds « Naaba ! » (un garçon) ou « Ẽyyn ! » (une fille).",
          talk=talk('ugo', 'Ne y yibeoogo!', True, 'Naaba!'))),
    (3, ty(None, 'Greet Noaga in the morning.', "Salue Noaga le matin.", 'Ne y yibeoogo',
           '"Ne y yibeoogo" = good morning.', "« Ne y yibeoogo » = bonjour (le matin).")),
    (5, m(None, '1 pm. Rasmata is back from the market. What does she say?', '13 h. Rasmata revient du marché. Que dit-elle ?', 'Good afternoon', TIMES_EN, TIMES_FR,
          ex='"Ne y wĩndga" = good afternoon, the midday greeting (wĩndga = the sun, the day).', exf="« Ne y wĩndga » = bon après-midi, la salutation de midi (wĩndga = le soleil, le jour).",
          talk=talk('woman', 'Ne y wĩndga!', True, 'Ẽyyn!'))),
    (7, m(None, 'You bump into Noaga at the well. What do you say?', 'Tu bouscules Noaga au puits. Que dis-tu ?', 'Maan-m sugri',
          ['Maan-m sugri', 'Ne y yibeoogo', 'N-ye', 'D kẽnge'],
          ex='"Maan-m sugri" = forgive me, excuse me: for your own mistake.', exf="« Maan-m sugri » = pardonne-moi, excuse-moi : pour ta propre erreur.")),
    (9, m(None, 'Rasmata is thirsty. What does she ask?', 'Rasmata a soif. Que demande-t-elle ?', 'Give me water to drink',
          ['Give me water to drink', 'Where is the water?', 'Thank you for the water', 'I am going home'],
          ["Donne-moi de l'eau à boire", "Où est l'eau ?", "Merci pour l'eau", 'Je rentre à la maison'],
          ex='"Kõ-m koom tɩ m yũ": kõ-m = give me, koom = water, tɩ m yũ = so that I drink.', exf="« Kõ-m koom tɩ m yũ » : kõ-m = donne-moi, koom = eau, tɩ m yũ = pour que je boive.",
          talk=talk('woman', 'Kõ-m koom tɩ m yũ.', False, 'Barka!'))),
    (11, ty(None, 'Rasmata shares her peanuts with you. Type thank you.', "Rasmata partage ses arachides avec toi. Écris merci.",
            'Barka', '"Barka" = thank you; "Y barka" = thank you (politely).', "« Barka » = merci.")),
    (13, m(None, '6 pm. Yaaba Kulga, the grandfather, greets you. What does he say?', '18 h. Yaaba Kulga, le grand-père, te salue. Que dit-il ?',
           'Good evening! How are you?', ['Good evening! How are you?', 'Good night, my friend', 'Thank you, my father', 'Welcome to my house'],
           ['Bonsoir ! Ça va ?', 'Bonne nuit, mon ami', 'Merci, mon père', 'Bienvenue chez moi'],
           ex='"Ne y zaabre! Laafɩ bee?" = good evening, how are you? You answer "Laafɩ bala, Yaaba!"',
           exf="« Ne y zaabre ! Laafɩ bee ? » = bonsoir, ça va ? Tu réponds « Laafɩ bala, Yaaba ! »",
           talk=talk('elder', 'Ne y zaabre! Laafɩ bee?', True, 'Laafɩ bala, Yaaba!'))),
    (15, when(None, '9 pm. You meet Noaga in the dark street. What do you say?', '21 h. Tu croises Noaga dans la rue sombre. Que dis-tu ?', 'Ne y yʋngo',
              'Ne y yibeoogo = morning, Ne y wĩndga = midday, Ne y zaabre = afternoon to evening, Ne y yʋngo = at night (yʋngo = the night).',
              "Ne y yibeoogo = le matin, Ne y wĩndga = à midi, Ne y zaabre = l'après-midi et le soir, Ne y yʋngo = la nuit (yʋngo = la nuit).")),
    (18, m(None, 'Rasmata goes home to sleep: "Wẽnd na gãneg-y bãane!" What does she say?', "Rasmata rentre dormir : « Wẽnd na gãneg-y bãane ! » Que dit-elle ?",
           'Good night (sleep in peace)', ['Good night (sleep in peace)', 'Good morning', 'Come here', 'Sit down'],
           ['Bonne nuit (dors en paix)', 'Bonjour', 'Viens ici', 'Assieds-toi'],
           ex='"Wẽnd na gãneg-y bãane" = may God lay you down in peace: good night, said when going to bed.',
           exf="« Wẽnd na gãneg-y bãane » = que Dieu vous couche en paix : bonne nuit, au coucher.",
           talk=talk('woman', 'Wẽnd na gãneg-y bãane!', True, 'Ẽyyn!'))),
    (20, m(None, 'Rasmata says "Wẽnd na kõ-d bilfu." What does it mean?', "Rasmata dit « Wẽnd na kõ-d bilfu. » Qu'est-ce que ça veut dire ?",
           'See you soon', ['See you soon', 'Good morning', 'Come here', 'Sit down'],
           ['À bientôt', 'Bonjour', 'Viens ici', 'Assieds-toi'], ex='"Wẽnd na kõ-d bilfu" = may God give us a little (time): see you soon.',
           exf="« Wẽnd na kõ-d bilfu » = que Dieu nous donne un peu (de temps) : à bientôt.", talk=talk('woman', 'Wẽnd na kõ-d bilfu!', True, 'N-ye!'))),
], [L1, L2, L4])

L7 = boss('mo-l7-',
          ty(None, 'The grandfather tests you. Tell him YOUR name: "Mam yʋʋr la a…"', "Le grand-père te met à l'épreuve. Dis-lui TON prénom : « Mam yʋʋr la a… »",
             'Mam yʋʋr la a …', 'Mam yʋʋr la a… = My name is …', "Mam yʋʋr la a… = Je m'appelle …",
             acceptPrefix='Mam yʋʋr la a', talk=talk('elder', 'Ne y yibeoogo! Fo yʋʋr la bõe?', True, 'Yaa sõama, {name}!')),
          m(None, 'The grandfather is happy with you. What does "Yaa sõama wʋsgo" mean?', "Le grand-père est content. Que veut dire « Yaa sõama wʋsgo » ?",
            'Very good', ['Very good', 'Go home', 'Sit down', 'Come back tomorrow'],
            ['Très bien', 'Rentre chez toi', 'Assieds-toi', 'Reviens demain'],
            ex='"Yaa sõama" = it is good, "wʋsgo" = a lot. Now you are a child of the town: Tẽng biiga!',
            exf="« Yaa sõama » = c'est bien, « wʋsgo » = beaucoup. Te voilà enfant de la ville : Tẽng biiga !",
            talk=talk('elder', 'Yaa sõama wʋsgo!', True)),
          [L1, L2, L3, L4], L6)

S1 = [('mo-lesson-1', 'Ne y yibeoogo! Meet Noaga and Rasmata', 'Ne y yibeoogo ! Rencontre Noaga et Rasmata', L1),
      ('mo-lesson-2', "In Rasmata's room: open, close, light", "Dans la chambre de Rasmata : ouvrir, fermer, allumer", L2),
      ('mo-lesson-3', 'Yaa sõama, mam wʋmame: the sounds of Mooré', 'Yaa sõama, mam wʋmame : les sons du mooré', L3),
      ('mo-lesson-4', 'Raagã bɛɛ? Finding the way', 'Raagã bɛɛ ? Trouver le chemin', L4),
      ('mo-lesson-5', 'Revision: the greetings chest', 'Révision : le coffre des salutations', L5),
      ('mo-lesson-6', 'Ne y yibeoogo! A day in the town', 'Ne y yibeoogo ! Une journée en ville', L6),
      ('mo-lesson-7', "Yaaba Kulga's test", "L'épreuve de Yaaba Kulga", L7)]

# ══ Section 2: greetings through the day (Igbo: morning / afternoon / evening + night / today-tomorrow-yesterday) ══
A = 'mo-s1b1-'
B1 = topic(A, [
    ('Yibeoogo', 'Morning', 'Le matin', None, None),
    ('Y yibeoog yaa laafɩ?', 'How is your morning?', 'Comment va ton matin ?', '"Y yibeoog yaa laafɩ?" = is your morning peace? The morning "how are you?".',
     "« Y yibeoog yaa laafɩ ? » = ton matin est-il paisible ? Le « ça va ? » du matin."),
    ('Laafɩ', 'Health, peace', 'Santé, paix', None, None),
    ('Yaa sõama wʋsgo', 'Very good', 'Très bien', '"Wʋsgo" = a lot, very.', "« Wʋsgo » = beaucoup, très."),
    ('Ayo', 'No', 'Non', None, None),
    ('N-ye', 'Yes', 'Oui', None, None),
], [
    (1, m(None, 'Dawn in the town. Noaga comes out of his house. What does he ask?', "L'aube en ville. Noaga sort de chez lui. Que demande-t-il ?",
          'How is your morning?', ['How is your morning?', 'Are you hungry?', 'Where are you going?', 'Who are you?'],
          ['Comment va ton matin ?', 'Tu as faim ?', 'Où vas-tu ?', 'Qui es-tu ?'],
          talk=talk('ugo', 'Ne y yibeoogo! Y yibeoog yaa laafɩ?', True, 'Laafɩ bala!'))),
    (4, room(None, 'Yibeoog yaa. Kiis bugmã.', 'lamp', 'closed', 'on', '"Yibeoog yaa" = it is morning. Kiis bugmã = put out the light.',
             "« Yibeoog yaa » = c'est le matin. Kiis bugmã = éteins la lumière.")),
    (7, room(None, 'Pak kʋɩlengã.', 'door', 'closed', 'off', 'Morning air: open the door.', "L'air du matin : ouvre la porte.")),
    (10, m(None, 'You did NOT sleep well. What can you answer?', "Tu n'as PAS bien dormi. Que peux-tu répondre ?", 'Ayo, mam ka gũs sõama ye',
           ['Ayo, mam ka gũs sõama ye', 'N-ye, laafɩ bala', 'Barka', 'Ne y yʋngo'],
           ex='"Ayo" = no; "mam ka gũs … ye" = I did not sleep (ka … ye = not); "sõama" = well.',
           exf="« Ayo » = non ; « mam ka gũs … ye » = je n'ai pas dormi (ka … ye = ne … pas) ; « sõama » = bien.")),
    (13, act(None, 'Ne y yibeoogo! Zĩnd.', 'sit', 'elder', ['stand', 'come', 'water'],
             'The grandfather greets you and says "Zĩnd" = sit down.', "Le grand-père te salue et dit « Zĩnd » = assieds-toi.")),
    (16, ty(None, 'Answer the grandfather: very good.', "Réponds au grand-père : très bien.", 'Yaa sõama wʋsgo',
            talk=talk('elder', 'Rũndã laafɩ bee?', False, 'Yaa sõama!'))),
])

A = 'mo-s1b2-'
B2 = topic(A, [
    ('Wĩndga', 'Sun, midday', 'Soleil, midi', None, None),
    ('Ne y wĩndga', 'Good afternoon', 'Bon après-midi', 'The midday greeting: "wĩndga" = the sun.', "La salutation de midi : « wĩndga » = le soleil."),
    ('Yaa tʋʋlga', 'It is hot', 'Il fait chaud', None, None),
    ('Wa ka', 'Come here', 'Viens ici', '"Wa" = come, "ka" = here.', "« Wa » = viens, « ka » = ici."),
    ('Wa ne koom', 'Bring water', "Apporte de l'eau", '"Wa ne" = come with: bring.', "« Wa ne » = viens avec : apporte."),
    ('Vʋʋse', 'Rest', 'Repose-toi', None, None),
], [
    (1, m(None, 'Midday heat. Rasmata comes in from the sun. What does she say?', 'La chaleur de midi. Rasmata rentre du soleil. Que dit-elle ?',
          'Good afternoon! It is hot!', ['Good afternoon! It is hot!', 'Good morning! It is cold!', 'Good night! It is late!', 'Goodbye! It is raining!'],
          ['Bon après-midi ! Il fait chaud !', 'Bonjour ! Il fait froid !', 'Bonne nuit ! Il est tard !', 'Au revoir ! Il pleut !'],
          talk=talk('woman', 'Ne y wĩndga! Yaa tʋʋlga!', True, 'Ẽyyn!'))),
    (5, m(None, 'Yaaba Kulga sits in the shade. Noaga says "Yaaba, vʋʋse." What does it mean?', "Yaaba Kulga est à l'ombre. Noaga dit « Yaaba, vʋʋse. » Qu'est-ce que ça veut dire ?",
          'Rest, grandfather', ['Rest, grandfather', 'Get up, grandfather', 'Eat, grandfather', 'Go home, grandfather'],
          ['Repose-toi, grand-père', 'Lève-toi, grand-père', 'Mange, grand-père', 'Rentre, grand-père'],
          ex='"Vʋʋse" = rest; "Yaaba" = grandfather (grandparent).', exf="« Vʋʋse » = repose-toi ; « Yaaba » = grand-père (grand-parent).")),
    (11, act(None, 'Wa ka!', 'come', 'woman', ['sit', 'stand', 'basket'], '"Wa ka" = come here.', "« Wa ka » = viens ici.")),
    (14, act(None, 'Wa ne koom.', 'water', 'woman', ['sit', 'come', 'basket'], '"Wa ne koom" = bring water.', "« Wa ne koom » = apporte de l'eau.")),
    (17, m(None, '1 pm. You meet Noaga in the street. Which greeting fits?', '13 h. Tu croises Noaga dans la rue. Quelle salutation convient ?', 'Ne y wĩndga',
           ['Ne y wĩndga', 'Ne y yibeoogo', 'Ne y yʋngo', 'Wẽnd na gãneg-y bãane'])),
])

A = 'mo-s1b3-'
B3 = topic(A, [
    ('Zaabre', 'Evening', 'Le soir', None, None),
    ('Yʋngo', 'Night', 'La nuit', None, None),
    ('Wẽnd na gãneg-y bãane', 'Good night', 'Bonne nuit', '"May God lay you down in peace": said when someone goes to bed.', "« Que Dieu vous couche en paix » : au coucher."),
    ('Yaa lika', 'It is dark', 'Il fait sombre', None, None),
    ('Mam yaame', 'I am tired', 'Je suis fatigué', None, None),
    ('Fo me', 'You too', 'Toi aussi', '"Me" = also: fo me = you too.', "« Me » = aussi : fo me = toi aussi."),
], [
    (2, room(None, 'Yaa lika. Widg bugmã.', 'lamp', 'open', 'off', '"Yaa lika" = it is dark. Widg bugmã = switch on the light.',
             "« Yaa lika » = il fait sombre. Widg bugmã = allume la lumière.")),
    (6, m(None, 'Noaga yawns: "Mam yaame." How is he?', 'Noaga bâille : « Mam yaame. » Comment va-t-il ?', 'He is tired',
          ['He is tired', 'He is hungry', 'He is happy', 'He is lost'], ['Il est fatigué', 'Il a faim', 'Il est content', 'Il est perdu'],
          talk=talk('ugo', 'Mam yaame.', False))),
    (9, room(None, 'Pag kʋɩlengã. Wẽnd na gãneg-y bãane!', 'door', 'open', 'on', 'Night: close the door, then "Wẽnd na gãneg-y bãane" = good night.',
             "La nuit : ferme la porte, puis « Wẽnd na gãneg-y bãane » = bonne nuit.")),
    (12, m(None, 'Rasmata says "Wẽnd na gãneg-y bãane!" What do you answer?', 'Rasmata dit « Wẽnd na gãneg-y bãane ! » Que réponds-tu ?', 'Fo me',
           ['Fo me', 'Ne y yibeoogo', 'Ne y wĩndga', 'Maan-m sugri'], talk=talk('woman', 'Wẽnd na gãneg-y bãane!', True, 'Fo me!'))),
    (16, when(None, '6 pm. You meet Rasmata at the well. What do you say?', '18 h. Tu croises Rasmata au puits. Que dis-tu ?', 'Ne y zaabre',
              'Late afternoon and evening: Ne y zaabre. At night: Ne y yʋngo.', "L'après-midi et le soir : Ne y zaabre. La nuit : Ne y yʋngo.")),
])

A = 'mo-s1b4-'
B4 = topic(A, [
    ('Rũndã', 'Today', "Aujourd'hui", None, None),
    ('Beoogo', 'Tomorrow', 'Demain', None, None),
    ('Zaame', 'Yesterday', 'Hier', None, None),
    ('Wẽnd na kõ-d bilfu', 'See you soon', 'À bientôt', '"May God give us a little (time)": see you soon.', "« Que Dieu nous donne un peu (de temps) » : à bientôt."),
    ('D kẽnge', "Let's go", 'Allons-y', '"D" = we, "kẽnge" = go: let us go.', "« D » = nous, « kẽnge » = aller : allons-y."),
    ('Gũndgu', 'Basket', 'Panier', None, None),
], [
    (1, m(None, 'Noaga says "Mam na n wa beoogo!" When will he come?', 'Noaga dit « Mam na n wa beoogo ! » Quand viendra-t-il ?', 'Tomorrow',
          ['Tomorrow', 'Today', 'Tonight', 'Never'], ['Demain', "Aujourd'hui", 'Ce soir', 'Jamais'],
          ex='"Beoogo" = tomorrow; "mam na n wa" = I will come.', exf="« Beoogo » = demain ; « mam na n wa » = je viendrai.",
          talk=talk('ugo', 'Mam na n wa beoogo!', True, 'N-ye!'))),
    (5, m(None, '"Mam kẽnga raagã zaame." When did it happen?', '« Mam kẽnga raagã zaame. » Quand est-ce arrivé ?', 'Yesterday',
          ['Yesterday', 'Today', 'Tonight', 'Every day'], ['Hier', "Aujourd'hui", 'Ce soir', 'Chaque jour'],
          ex='"Zaame" = yesterday; "mam kẽnga" = I went; "raagã" = the market.',
          exf="« Zaame » = hier ; « mam kẽnga » = je suis allé ; « raagã » = le marché.")),
    (10, act(None, 'Rɩk gũndgu.', 'basket', 'woman', ['sit', 'come', 'water'],
             '"Rɩk" = take, "gũndgu" = basket.', "« Rɩk » = prends, « gũndgu » = panier.")),
    (14, m(None, 'Which word means "today"?', "Quel mot veut dire « aujourd'hui » ?", 'Rũndã', ['Rũndã', 'Beoogo', 'Zaame', 'Yʋngo'])),
    (18, act(None, 'Yik! D kẽnge.', 'stand', 'ugo', ['sit', 'come', 'yam'],
             '"Yik" = stand up, "d kẽnge" = let us go.', "« Yik » = lève-toi, « d kẽnge » = allons-y.")),
])

B5 = revision('mo-s1b5-', [B1, B2, B3, B4])

B6 = day('mo-s1b6-', [
    (1, m(None, 'Morning. Noaga asks "Y yibeoog yaa laafɩ?" What do you answer?', 'Le matin. Noaga demande « Y yibeoog yaa laafɩ ? » Que réponds-tu ?', 'Laafɩ bala',
          ['Laafɩ bala', 'Wẽnd na gãneg-y bãane', 'Ne y zaabre', 'Maan-m sugri'], talk=talk('ugo', 'Ne y yibeoogo! Y yibeoog yaa laafɩ?', True, 'Yaa sõama!'))),
    (4, room(None, 'Yibeoog yaa. Kiis bugmã.', 'lamp', 'open', 'on', 'It is morning: put out the light.', "C'est le matin : éteins la lumière.")),
    (7, act(None, 'Wa ne koom.', 'water', 'elder', ['sit', 'come', 'yam'], 'The grandfather asks for water.', "Le grand-père demande de l'eau.")),
    (10, when(None, '1 pm: Rasmata comes by.', '13 h : Rasmata passe.', 'Ne y wĩndga', talk=talk('woman', 'Ne y wĩndga!', True))),
    (13, when(None, '6 pm: Yaaba Kulga walks past.', '18 h : Yaaba Kulga passe.', 'Ne y zaabre')),
    (16, room(None, 'Yaa lika. Widg bugmã.', 'lamp', 'closed', 'off', 'It is dark: switch on the light.', "Il fait sombre : allume la lumière.")),
    (19, m(None, 'Night. Rasmata says "Wẽnd na gãneg-y bãane!" What do you answer?', 'La nuit. Rasmata dit « Wẽnd na gãneg-y bãane ! » Que réponds-tu ?', 'Fo me',
           ['Fo me', 'Ne y yibeoogo', 'Ne y wĩndga', 'Maan-m sugri'], talk=talk('woman', 'Wẽnd na gãneg-y bãane!', True))),
], [B1, B2, B3, B4])

B7 = boss('mo-s1b7-',
          m(None, 'The greetings test. Yaaba Kulga says "Ne y yibeoogo! Laafɩ bee?" What is the best answer?', "L'épreuve des salutations. Yaaba Kulga dit « Ne y yibeoogo ! Laafɩ bee ? » Quelle est la meilleure réponse ?",
            'Laafɩ bala, Yaaba', ['Laafɩ bala, Yaaba', 'Laafɩ bala, zoa', 'Wẽnd na gãneg-y bãane', 'Ayo'], talk=talk('elder', 'Ne y yibeoogo! Laafɩ bee?', True, 'Yaa sõama!'),
            ex='He is your grandfather, so add "Yaaba". "Zoa" (friend) is for someone your age.',
            exf="C'est ton grand-père, alors ajoute « Yaaba ». « Zoa » (ami) est pour quelqu'un de ton âge."),
          m(None, 'The grandfather nods: "Fo pʋʋsda sõama!" What does he say?', "Le grand-père hoche la tête : « Fo pʋʋsda sõama ! » Que dit-il ?", 'You greet well!',
            ['You greet well!', 'You are late!', 'Go to school!', 'Bring water!'],
            ['Tu salues bien !', 'Tu es en retard !', "Va à l'école !", "Apporte de l'eau !"],
            ex='"Pʋʋse" = greet, "sõama" = well: fo pʋʋsda sõama = you greet well.', exf="« Pʋʋse » = saluer, « sõama » = bien : fo pʋʋsda sõama = tu salues bien.",
            talk=talk('elder', 'Fo pʋʋsda sõama!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('mo-s1b-1', 'Yibeoogo: the morning', 'Yibeoogo : le matin', B1),
      ('mo-s1b-2', 'Wĩndga: midday', 'Wĩndga : midi', B2),
      ('mo-s1b-3', 'Zaabre, yʋngo: evening and night', 'Zaabre, yʋngo : le soir et la nuit', B3),
      ('mo-s1b-4', 'Rũndã, beoogo, zaame: today, tomorrow, yesterday', "Rũndã, beoogo, zaame : aujourd'hui, demain, hier", B4),
      ('mo-s1b-5', 'Revision: the greetings chest', 'Révision : le coffre des salutations', B5),
      ('mo-s1b-6', 'A day of greetings', 'Une journée de salutations', B6),
      ('mo-s1b-7', 'The greetings test', "L'épreuve des salutations", B7)]

# ══ Section 3: respect and everyday (Igbo: Kedụ vs Ndewo / greeting elders / a group / the family / visit / test) ══
A = 'mo-s1c1-'
C1 = topic(A, [
    ('Zoa', 'Friend', 'Ami', None, None),
    ('Biiga', 'Child', 'Enfant', None, None),
    ('Ne y yaamse', 'Hello (to someone who is tired)', 'Bonjour (à quelqu’un de fatigué)', '"Yaamse" = tiredness: said to someone coming back from work, with respect for their effort.',
     "« Yaamse » = fatigue : dit à quelqu'un qui rentre du travail, par respect pour son effort."),
    ('Yaaba', 'Grandparent', 'Grand-parent', '"Yaaba" = grandfather or grandmother, and a respect word for a very old person.',
     "« Yaaba » = grand-père ou grand-mère, et un mot de respect pour une personne très âgée."),
    ('Ne y waoongo', 'Welcome', 'Bienvenue', None, None),
    ('Zĩnd', 'Sit down', 'Assieds-toi', None, None),
], [
    (1, m(None, 'Noaga, your friend, calls out to you. What is he asking?', 'Noaga, ton ami, te lance un mot. Que demande-t-il ?', 'How are you?',
          ['How are you?', 'Where are you?', 'Are you hungry?', 'Who is that?'], ['Comment ça va ?', 'Où es-tu ?', 'Tu as faim ?', "C'est qui ?"],
          talk=talk('ugo', 'Zoa, laafɩ bee?', True, 'Laafɩ bala!'))),
    (4, m(None, 'How do you greet the grandfather politely in the morning?', 'Comment salues-tu poliment le grand-père le matin ?', 'Ne y yibeoogo, Yaaba',
          ['Ne y yibeoogo, Yaaba', 'Laafɩ bee, zoa', 'Wẽnd na kõ-d bilfu', 'Fo me'],
          ex='With an elder, use the full greeting and a title: Yaaba (grandparent), Ba (father), Ma (mother). "Zoa" is for friends.',
          exf="Avec un ancien, utilise la salutation entière et un titre : Yaaba (grand-parent), Ba (père), Ma (mère). « Zoa » est pour les amis.")),
    (8, m(None, 'Rasmata is back from the fields. What does she say to you?', 'Rasmata revient des champs. Que te dit-elle ?', 'Hello (you must be tired)',
          ['Hello (you must be tired)', 'See you tomorrow!', 'Good night!', 'Sit down!'], ['Bonjour (tu dois être fatigué)', 'À demain !', 'Bonne nuit !', 'Assieds-toi !'],
          talk=talk('woman', 'Ne y yaamse!', True, 'Naaba!'))),
    (12, ty(None, 'Yaaba asks "Laafɩ bee?" Answer: I am fine.', 'Yaaba demande « Laafɩ bee ? » Réponds : ça va bien.', 'Laafɩ bala',
            talk=talk('elder', 'Laafɩ bee?', False))),
    (16, act(None, 'Ne y waoongo. Zĩnd.', 'sit', 'elder', ['stand', 'come', 'water'], 'The grandfather welcomes you and says "Zĩnd" = sit down.',
             "Le grand-père t'accueille et dit « Zĩnd » = assieds-toi.")),
])

A = 'mo-s1c2-'
C2 = topic(A, [
    ('Ba', 'Father', 'Père', '"Ba" = father, and a respect word for an older man.', "« Ba » = père, et un mot de respect pour un homme plus âgé."),
    ('Ma', 'Mother', 'Mère', '"Ma" = mother, and a respect word for an older woman.', "« Ma » = mère, et un mot de respect pour une femme plus âgée."),
    ('Yaab-raoogo', 'Grandfather', 'Grand-père', '"Yaaba" + "raoogo" (male) = grandfather.', "« Yaaba » + « raoogo » (mâle) = grand-père."),
    ('Yaab-poaka', 'Grandmother', 'Grand-mère', '"Yaaba" + "poaka" (female) = grandmother.', "« Yaaba » + « poaka » (femelle) = grand-mère."),
    ('Ba-bila', 'Uncle (father\'s younger brother)', 'Oncle (frère cadet du père)', '"Ba-bila" = little father: your father\'s younger brother.', "« Ba-bila » = petit père : le frère cadet de ton père."),
    ('Pʋgdba', 'Aunt (father\'s sister)', 'Tante (sœur du père)', None, None),
    ('Rõbende', 'Crouch, bow down', "S'accroupir, s'incliner", 'To greet an elder you crouch or bow a little: rõbende.', "Pour saluer un ancien, on s'accroupit ou on s'incline un peu : rõbende."),
], [
    (1, m(None, 'An older woman greets you: "Ne y yibeoogo!" What do you answer, if you are a girl?', 'Une femme âgée te salue : « Ne y yibeoogo ! » Que réponds-tu, si tu es une fille ?', 'Ẽyyn, Ma',
          ['Ẽyyn, Ma', 'Naaba, zoa', 'Ẽyyn, Ba', 'Barka'],
          ex='A girl answers "Ẽyyn", and an older woman is called "Ma". A boy would say "Naaba, Ma".', exf="Une fille répond « Ẽyyn », et on appelle une femme âgée « Ma ». Un garçon dirait « Naaba, Ma »."),
     ),
    (4, m(None, "Noaga's father greets you: \"Ne y wĩndga!\" What do you answer, if you are a boy?", 'Le père de Noaga te salue : « Ne y wĩndga ! » Que réponds-tu, si tu es un garçon ?', 'Naaba, Ba',
          ['Naaba, Ba', 'Ẽyyn, Ma', 'Naaba, zoa', 'Wẽnd na gãneg-y bãane'])),
    (8, m(None, 'Yaaba Kulga greets you. What do you answer?', 'Yaaba Kulga te salue. Que réponds-tu ?', 'Laafɩ bala, Yaaba',
          ['Laafɩ bala, Yaaba', 'Laafɩ bala, zoa', 'Fo me', 'Maan-m sugri'], talk=talk('elder', 'Ne y zaabre! Laafɩ bee?', True, 'Yaa sõama!'))),
    (12, m(None, 'You are sitting and Yaab-poaka walks in. What do you do?', 'Tu es assis et Yaab-poaka entre. Que fais-tu ?', 'Get up, bow a little and greet first',
           ['Get up, bow a little and greet first', 'Stay seated, say nothing', 'Leave the room', 'Call her by her first name'],
           ['Te lever, t\'incliner un peu et saluer en premier', 'Rester assis sans rien dire', 'Quitter la pièce', 'Dire son prénom'],
           ex='The younger person greets first, bowing or crouching a little (rõbende): "Ne y yibeoogo, Yaaba".',
           exf="Le plus jeune salue en premier, en s'inclinant ou en s'accroupissant un peu (rõbende) : « Ne y yibeoogo, Yaaba »."),
     ),
    (16, m(None, 'You hand Yaaba a calabash of water. How do you give it?', "Tu tends une calebasse d'eau à Yaaba. Comment la donnes-tu ?", 'With both hands, bowing a little',
           ['With both hands, bowing a little', 'With the left hand', 'You throw it', 'You leave it on the floor'],
           ['Des deux mains, en t\'inclinant un peu', 'De la main gauche', 'Tu la lances', 'Tu la poses par terre'],
           ex='Give to an elder with both hands (or the right hand), bowing a little. Never with the left hand alone.',
           exf="On donne à un ancien des deux mains (ou de la main droite), en s'inclinant un peu. Jamais de la main gauche seule.")),
])

A = 'mo-s1c3-'
C3 = topic(A, [
    ('Neba fãa', 'Everyone', 'Tout le monde', '"Neba" = people, "fãa" = all.', "« Neba » = les gens, « fãa » = tous."),
    ('Ne y zaabre', 'Good evening', 'Bonsoir', '"Y" = you, polite or many: the same greeting works for a whole group.', "« Y » = vous, poli ou pluriel : la même salutation marche pour un groupe."),
    ('Y kabr tɩ m looge', 'Excuse me, I must go', 'Excusez-moi, je dois partir', '"Y kabr" = excuse me; "tɩ m looge" = so that I leave.', "« Y kabr » = excusez-moi ; « tɩ m looge » = que je parte."),
    ('Wẽnd na kõ-d nindaare', 'Goodbye', 'Au revoir', '"May God give us another day": goodbye.', "« Que Dieu nous donne un autre jour » : au revoir."),
    ('Mam waame', 'I have come', 'Je suis venu', None, None),
    ('Kuili', 'Go home', 'Rentrer chez soi', None, None),
], [
    (1, m(None, 'Yaaba greets the whole group: "Ne y zaabre, neba fãa! Laafɩ bee?" What do you all answer?', 'Yaaba salue tout le groupe : « Ne y zaabre, neba fãa ! Laafɩ bee ? » Que répondez-vous ?', 'Laafɩ bala',
          ['Laafɩ bala', 'Wẽnd na gãneg-y bãane', 'Maan-m sugri', 'Fo me'], talk=talk('elder', 'Ne y zaabre, neba fãa! Laafɩ bee?', True, 'Yaa sõama!'))),
    (5, ty(None, 'Greet a room full of people in the morning.', 'Salue une pièce pleine de monde le matin.', 'Ne y yibeoogo, neba fãa')),
    (9, m(None, 'Rasmata says "Y kabr tɩ m looge." What is happening?', 'Rasmata dit « Y kabr tɩ m looge. » Que se passe-t-il ?', 'She is leaving',
          ['She is leaving', 'She is arriving', 'She is eating', 'She is sleeping'], ['Elle part', 'Elle arrive', 'Elle mange', 'Elle dort'],
          talk=talk('woman', 'Y kabr tɩ m looge.', True, 'Wẽnd na kõ-d nindaare!'))),
    (13, m(None, "You are leaving Yaaba's house. What do you say?", "Tu quittes la maison de Yaaba. Que dis-tu ?", 'Wẽnd na kõ-d nindaare',
           ['Wẽnd na kõ-d nindaare', 'Ne y waoongo', 'Ne y yibeoogo', 'Zĩnd'],
           ex='"Wẽnd na kõ-d nindaare" = may God give us another day: goodbye.',
           exf="« Wẽnd na kõ-d nindaare » = que Dieu nous donne un autre jour : au revoir.")),
    (17, m(None, 'Noaga is back from Ouagadougou: "Mam waame!" What do you say?', 'Noaga revient de Ouagadougou : « Mam waame ! » Que dis-tu ?', 'Ne y waoongo',
           ['Ne y waoongo', 'Wẽnd na kõ-d nindaare', 'Wẽnd na gãneg-y bãane', 'Maan-m sugri'], talk=talk('ugo', 'Mam waame!', True, 'Ne y waoongo!'),
           ex='"Ne y waoongo" = welcome. "Mam waame" = I have come.', exf="« Ne y waoongo » = bienvenue. « Mam waame » = je suis venu.")),
])

A = 'mo-s1c4-'
C4 = topic(A, [
    ('Zak rãmba', 'Family (the household)', 'Famille (la maisonnée)', '"Zaka" = the compound, the home; "rãmba" = the people: the household.',
     "« Zaka » = la concession, la maison ; « rãmba » = les gens : la maisonnée."),
    ('Zak rãmbã laafɩ?', 'Is the family well?', 'La famille va bien ?', None, None),
    ('Fo ma', 'Your mother', 'Ta mère', '"Fo" = your, "ma" = mother.', "« Fo » = ta, « ma » = mère."),
    ('Pʋʋs fo ma', 'Greet your mother for me', 'Salue ta mère pour moi', '"Pʋʋs" = greet: greet your mother.', "« Pʋʋs » = salue : salue ta mère."),
    ('Yaafa', 'Sorry', 'Désolé', '"Yaafa" = sorry, pardon: when someone is hurt or sad.', "« Yaafa » = désolé, pardon : quand quelqu'un a mal ou est triste."),
    ('Kamba', 'Children', 'Enfants', '"Biiga" = a child, "kamba" = children.', "« Biiga » = un enfant, « kamba » = des enfants."),
], [
    (1, m(None, 'Yaaba asks you something. What does he want to know?', 'Yaaba te demande quelque chose. Que veut-il savoir ?', 'How your family is',
          ['How your family is', 'Your name', 'Where the market is', 'If you are hungry'],
          ['Comment va ta famille', 'Ton nom', 'Où est le marché', 'Si tu as faim'],
          talk=talk('elder', 'Zak rãmbã laafɩ?', False, 'Laafɩ bala!'))),
    (5, m(None, 'Rasmata says goodbye: "Pʋʋs fo ma!" What does she ask?', 'Rasmata dit au revoir : « Pʋʋs fo ma ! » Que demande-t-elle ?',
          'To greet your mother for her', ['To greet your mother for her', 'To call your mother', 'To bring your mother', 'To thank your mother'],
          ['De saluer ta mère de sa part', "D'appeler ta mère", "D'amener ta mère", 'De remercier ta mère'],
          talk=talk('woman', 'Pʋʋs fo ma!', True, 'N-ye!'))),
    (9, m(None, 'Noaga falls and hurts his knee. What do you say?', 'Noaga tombe et se fait mal au genou. Que dis-tu ?', 'Yaafa',
          ['Yaafa', 'Ne y waoongo', 'Ne y yibeoogo', 'D kẽnge'], ex='"Yaafa" = sorry: when someone is hurt. "Maan-m sugri" = forgive me, for your own mistake.',
          exf="« Yaafa » = désolé : quand quelqu'un a mal. « Maan-m sugri » = pardonne-moi, pour ta propre erreur.")),
    (13, m(None, 'Which words mean "family"?', 'Quels mots veulent dire « famille » ?', 'Zak rãmba', ['Zak rãmba', 'Biiga', 'Gũndgu', 'Raaga'])),
    (17, act(None, 'Wa ne koom.', 'water', 'elder', ['sit', 'stand', 'come'], 'Bring the grandfather water, with both hands.',
             "Apporte de l'eau au grand-père, des deux mains.")),
])

C5 = revision('mo-s1c5-', [C1, C2, C3, C4])

C6 = day('mo-s1c6-', [
    (1, m(None, "You arrive at Yaaba Kulga's house in the morning. What do you say?", "Tu arrives chez Yaaba Kulga le matin. Que dis-tu ?", 'Ne y yibeoogo, Yaaba',
          ['Ne y yibeoogo, Yaaba', 'Ne y yʋngo, Yaaba', 'Wẽnd na kõ-d nindaare, Yaaba', 'Maan-m sugri, Yaaba'], talk=talk('elder', 'Ne y waoongo!', True))),
    (4, act(None, 'Zĩnd.', 'sit', 'elder', ['stand', 'come', 'water'], '"Zĩnd" = sit down.', "« Zĩnd » = assieds-toi.")),
    (7, m(None, 'An older woman comes in: "Ne y yibeoogo!" What do you answer, if you are a boy?', 'Une femme âgée entre : « Ne y yibeoogo ! » Que réponds-tu, si tu es un garçon ?', 'Naaba, Ma',
          ['Naaba, Ma', 'Naaba, Ba', 'Naaba, zoa', 'Maan-m sugri'])),
    (10, act(None, 'Wa ne koom.', 'water', 'elder', ['sit', 'come', 'yam'], 'Bring the grandfather water, with both hands.', "Apporte de l'eau au grand-père, des deux mains.")),
    (13, m(None, 'Yaaba tells you his leg hurts. What do you say?', 'Yaaba te dit que sa jambe lui fait mal. Que dis-tu ?', 'Yaafa, Yaaba',
           ['Yaafa, Yaaba', 'Ne y waoongo, Yaaba', 'D kẽnge, Yaaba', 'Ne y yibeoogo, Yaaba'])),
    (16, act(None, 'Yik.', 'stand', 'elder', ['sit', 'come', 'yam'], '"Yik" = stand up: it is time to go.', "« Yik » = lève-toi : il est l'heure de partir.")),
    (19, m(None, 'You leave. What do you say to Yaaba?', 'Tu pars. Que dis-tu à Yaaba ?', 'Wẽnd na kõ-d nindaare, Yaaba',
           ['Wẽnd na kõ-d nindaare, Yaaba', 'Ne y waoongo, Yaaba', 'Yaafa, Yaaba', 'Ne y yibeoogo, Yaaba'])),
], [C1, C2, C3, C4])

C7 = boss('mo-s1c7-',
          m(None, "The grandfather's respect test. He offers you a calabash of water. What do you do?", "L'épreuve du respect. Le grand-père t'offre une calebasse d'eau. Que fais-tu ?",
            'Take it with both hands and give thanks', ['Take it with both hands and give thanks', 'Grab it with the left hand, saying nothing', 'Say goodbye and leave', 'Say no'],
            ['La prendre des deux mains et remercier', "L'attraper de la main gauche sans rien dire", 'Dire au revoir et partir', 'Dire non'],
            talk=talk('elder', 'Rɩk koomã.', True, 'Barka, Yaaba!')),
          m(None, 'The grandfather smiles: "Fo yaa biig sõngo!" What does it mean?', "Le grand-père sourit : « Fo yaa biig sõngo ! » Qu'est-ce que ça veut dire ?", 'You are a good child',
            ['You are a good child', 'You are late', 'You are a drummer', 'You are hungry'],
            ['Tu es un bon enfant', 'Tu es en retard', 'Tu es tambourineur', 'Tu as faim'],
            ex='"Fo yaa" = you are, "biig sõngo" = a good child. That is you now!',
            exf="« Fo yaa » = tu es, « biig sõngo » = un bon enfant. C'est toi maintenant !",
            talk=talk('elder', 'Fo yaa biig sõngo!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('mo-s1c-1', 'Laafɩ bee? Ne y yaamse! Everyday and warm', 'Laafɩ bee ? Ne y yaamse ! Familier et chaleureux', C1),
      ('mo-s1c-2', 'Ba, Ma, Yaaba: greeting elders', 'Ba, Ma, Yaaba : saluer les anciens', C2),
      ('mo-s1c-3', 'Neba fãa: a group, hello and goodbye', 'Neba fãa : un groupe, bonjour et au revoir', C3),
      ('mo-s1c-4', 'Zak rãmbã laafɩ? Asking after the family', 'Zak rãmbã laafɩ ? Demander des nouvelles de la famille', C4),
      ('mo-s1c-5', 'Revision: the respect chest', 'Révision : le coffre du respect', C5),
      ('mo-s1c-6', 'A visit to Yaaba Kulga', 'Une visite chez Yaaba Kulga', C6),
      ('mo-s1c-7', "Yaaba Kulga's respect test", "L'épreuve du respect de Yaaba Kulga", C7)]

if __name__ == '__main__':
    lk.drop_old(['mo-vocab-1-1', 'mo-vocab-1-2'])
    lk.write(START, END, 1, {1: S1, 2: S2, 3: S3})
