"""Somali stage 1, Fagaaraha (the town square): 3 sections x 7 lessons (12/16, notes/somali-plan.md).
Mirrors IGBO stage 1 lesson for lesson (user: "everything is to be similar to igbo"):
  1 Greetings & introductions   2 Greetings through the day   3 Formal and everyday (elders, groups, the family)
Re-run:  python art/lessons/somali_stage1.py      (sources: art/SOMALI_RESEARCH.md; every line needs native review)
"Assalaamu calaykum" -> "Wacalaykum salaam" = the greeting to anyone; "Is ka warran?" = how are you (lit. give news of
yourself); "Waan fiicnahay" = I am fine. Somali "you" is the same for a boy or a girl. The article is an ending:
albaab -> albaabka (the door), nal -> nalka (the light). Commands are the bare verb: fur, xir, shid, dami, kac."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('lk', Path(__file__).resolve().parent / 'somali_kit.py')
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
m, ty, talk, when, room, road, ball, act = lk.m, lk.ty, lk.talk, lk.when, lk.room, lk.road, lk.ball, lk.act
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
START, END = '  // >>> stage-1 (art/lessons/somali_stage1.py)', '  // <<< stage-1'
TIMES_EN = ['Good morning', 'Good afternoon', 'Good evening', 'Good night']
TIMES_FR = ['Bonjour (le matin)', "Bon après-midi", 'Bonsoir', 'Bonne nuit']

# ══ Section 1: greetings & introductions (Igbo: Ndewo! / Adaeze's room / sounds / the way / revision / a day / test) ══
A = 'so-l1-'
L1 = topic(A, [
    ('Assalaamu calaykum', 'Hello', 'Bonjour', '"Assalaamu calaykum" = peace be with you: hello, to anyone. The answer is "Wacalaykum salaam".',
     "« Assalaamu calaykum » = la paix soit avec vous : bonjour, à tout le monde. On répond « Wacalaykum salaam »."),
    ('Is ka warran?', 'How are you?', 'Comment ça va ?', '"Is ka warran?" = give news of yourself: how are you? Somali "you" is the same for anyone.',
     "« Is ka warran ? » = donne de tes nouvelles : comment ça va ? Le « tu » somali est le même pour tout le monde."),
    ('Waan fiicnahay', 'I am fine', 'Je vais bien', '"Waan" = I (waa + aan), "fiican" = good: I am fine.',
     "« Waan » = je (waa + aan), « fiican » = bien : je vais bien."),
    ('Adiguna?', 'And you?', 'Et toi ?', '"Waan fiicnahay, adiguna?" = I am fine, and you? (adiga = you, -na = and)', "« Waan fiicnahay, adiguna ? » = je vais bien, et toi ?"),
    ('Magac', 'Name', 'Nom', None, None),
    ('Magacaa?', 'What is your name?', "Comment tu t'appelles ?", '"Magacaa?" = your name? (magac = name, -aa = your)',
     "« Magacaa ? » = ton nom ? (magac = nom, -aa = ton)"),
    ('Mahadsanid', 'Thank you', 'Merci', '"Mahadsanid" = thank you. The answer is "Adaa mudan" = you deserve it.',
     "« Mahadsanid » = merci. On répond « Adaa mudan » = c'est toi qui le mérites."),
], [
    (1, m(None, 'Cabdi waves at you across the square. What is he saying?', "Cabdi te fait signe de l'autre côté de la place. Que dit-il ?", 'Hello',
          ['Hello', 'Goodbye', 'Thank you', 'Please'], ['Bonjour', 'Au revoir', 'Merci', "S'il te plaît"],
          ex='"Assalaamu calaykum!" = hello. You answer "Wacalaykum salaam!"', exf="« Assalaamu calaykum ! » = bonjour. Tu réponds « Wacalaykum salaam ! »",
          talk=talk('ugo', 'Assalaamu calaykum!', True, 'Wacalaykum salaam!'))),
    (4, m(None, 'Hodan asks you something. What does she want to know?', 'Hodan te demande quelque chose. Que veut-elle savoir ?',
          'How you are', ['How you are', 'Your name', 'Where you live', 'Your age'],
          ['Comment tu vas', 'Ton nom', 'Où tu habites', 'Ton âge'],
          ex='"Is ka warran?" = how are you?', exf="« Is ka warran ? » = comment ça va ?", talk=talk('woman', 'Assalaamu calaykum! Is ka warran?', False, 'Waan fiicnahay!'))),
    (7, ty(None, 'Answer Hodan: tell her you are fine.', "Réponds à Hodan : dis-lui que tu vas bien.", 'Waan fiicnahay',
           '"Waan fiicnahay" = I am fine. You can add "adiguna?" = and you?', "« Waan fiicnahay » = je vais bien. Tu peux ajouter « adiguna ? » = et toi ?")),
    (10, m(None, 'What does Cabdi ask you?', 'Que te demande Cabdi ?', 'What is your name?',
           ['What is your name?', 'How are you?', 'Where are you going?', 'How old are you?'],
           ["Comment tu t'appelles ?", 'Comment ça va ?', 'Où vas-tu ?', 'Quel âge as-tu ?'],
           talk=talk('ugo', 'Magacaa?'))),
    (11, ty(None, 'Answer Cabdi with YOUR name: "Magacaygu waa…"', "Réponds à Cabdi avec TON prénom : « Magacaygu waa… »",
            'Magacaygu waa …', 'Magacaygu waa… = My name is … (magacayga = my name, waa = is).',
            "Magacaygu waa… = Je m'appelle … (magacayga = mon nom, waa = est).",
            acceptPrefix='Magacaygu waa', talk=talk('ugo', 'Magacaa?', False, 'Soo dhawoow, {name}!'))),
    (14, m(None, 'What is Hodan telling you?', 'Que te dit Hodan ?', 'Her name', ['Her name', 'Her age', 'Her town', 'Her job'],
           ['Son prénom', 'Son âge', 'Sa ville', 'Son métier'], ex='"Magacaygu waa Hodan" = my name is Hodan.',
           exf="« Magacaygu waa Hodan » = je m'appelle Hodan.", talk=talk('woman', 'Magacaygu waa Hodan.'))),
    (17, m(None, 'In "magacayga", which part means "my"?', 'Dans « magacayga », quelle partie veut dire « mon » ?', '-ayga',
           ['-ayga', 'magac', 'ma-', '-aa'],
           ex='"Magac" = name, "-ayga" = my: magacayga = my name. "-aa" = your: magacaa = your name. In Somali "my" is an ENDING, like Igbo (aha m).',
           exf="« Magac » = nom, « -ayga » = mon : magacayga = mon nom. « -aa » = ton : magacaa = ton nom. En somali, « mon » est une TERMINAISON.")),
    (20, m(None, 'Hodan gives you a banana. What do you say?', 'Hodan te donne une banane. Que dis-tu ?', 'Mahadsanid',
           ['Mahadsanid', 'Assalaamu calaykum', 'Waan fiicnahay', 'Is ka warran'], talk=talk('woman', 'Qaado!', False, 'Mahadsanid!'))),
])

A = 'so-l2-'
L2 = topic(A, [
    ('Albaab', 'Door', 'Porte', None, None),
    ('Nal', 'Light, lamp', 'Lumière, lampe', None, None),
    ('Guri', 'House, home', 'Maison', None, None),
    ('Fur', 'Open', 'Ouvre', '"Fur" = open! Somali commands are the bare verb.', "« Fur » = ouvre ! Les ordres somalis sont le verbe tout seul."),
    ('Xir albaabka', 'Close the door', 'Ferme la porte', '"Xir" = close; "albaabka" = the door. The "-ka" ending = the.',
     "« Xir » = ferme ; « albaabka » = la porte. La terminaison « -ka » = le, la."),
    ('Shid', 'Switch on, light', 'Allume', None, None),
    ('Dami nalka', 'Put out the light', 'Éteins la lumière', '"Dami" = put out, switch off; "nalka" = the light.', "« Dami » = éteins ; « nalka » = la lumière."),
    ('Fadlan', 'Please', "S'il te plaît", '"Fadlan" = please. It comes first: fadlan, xir albaabka.', "« Fadlan » = s'il te plaît. Il vient en premier : fadlan, xir albaabka."),
], [
    (2, room(None, 'Fadlan, xir albaabka.', 'door', 'open', 'on', '"Fadlan, xir albaabka" = please, close the door.',
             "« Fadlan, xir albaabka » = ferme la porte, s'il te plaît.")),
    (6, room(None, 'Dami nalka.', 'lamp', 'closed', 'on', '"Dami nalka" = put out the light.', "« Dami nalka » = éteins la lumière.")),
    (10, room(None, 'Fadlan, fur albaabka.', 'door', 'closed', 'off', '"Fur albaabka" = open the door.', "« Fur albaabka » = ouvre la porte.")),
    (14, room(None, 'Shid nalka.', 'lamp', 'open', 'off', '"Shid nalka" = switch on the light.', "« Shid nalka » = allume la lumière.")),
    (17, room(None, 'Xir albaabka.', 'door', 'open', 'off', 'The plain command: "Xir albaabka!" = close the door! "Fadlan" makes it polite.',
              "L'ordre simple : « Xir albaabka ! » = ferme la porte ! « Fadlan » le rend poli.")),
    (19, m(None, 'Hodan says "Mahadsanid!" after you help her. What do you answer?', "Hodan dit « Mahadsanid ! » après ton aide. Que réponds-tu ?",
           'Adaa mudan', ['Adaa mudan', 'Assalaamu calaykum', 'Is ka warran', 'Dami nalka'],
           ex='"Adaa mudan" = you deserve it: the usual answer to thank you.',
           exf="« Adaa mudan » = c'est toi qui le mérites : la réponse habituelle à merci.",
           talk=talk('woman', 'Mahadsanid!', False, 'Adaa mudan!'))),
])

A = 'so-l3-'
L3 = topic(A, [
    ('Waa fiican', 'It is good', "C'est bien", '"Fiican" = good, "waa" = it is. The "ii" is long: fee-CHAN.', "« Fiican » = bon, « waa » = c'est. Le « ii » est long."),
    ('Caano', 'Milk', 'Lait', '"c" is a sound from deep in the throat, like a soft gulp: (throat c)AA-no.', "« c » est un son du fond de la gorge, comme une petite déglutition."),
    ('Biyo', 'Water', 'Eau', None, None),
    ('Kac', 'Stand up', 'Lève-toi', None, None),
    ('Waan fahmay', 'I understand', 'Je comprends', '"Waan" = I, "fahmay" = understood.', "« Waan » = je, « fahmay » = compris."),
    ('Ma fahmin', 'I do not understand', 'Je ne comprends pas', '"Ma" BEFORE the verb makes it "not": ma fahmin.',
     "« Ma » AVANT le verbe rend la phrase négative : ma fahmin."),
    ('Ku celi', 'Say it again', 'Répète', '"Ku celi" = repeat it.', "« Ku celi » = répète-le."),
    ('Tartiib', 'Slowly', 'Doucement', None, None),
], [
    (1, m(None, 'How is "x" said, as in "xir" (close)?', 'Comment se dit « x », comme dans « xir » (ferme) ?', 'A breathy h from the throat',
          ['A breathy h from the throat', 'Like the x in box', 'Like "z"', 'It is silent'],
          ['Un h soufflé de la gorge', 'Comme le x de « taxi »', 'Comme « z »', 'Il est muet'],
          ex='x = a strong breathy h, as when you breathe on glasses: (breathy h)IR. And kh = the ch of loch, dh = a d with the tongue curled back.',
          exf="x = un h fort et soufflé, comme quand on souffle sur des lunettes. Et kh = la jota espagnole, dh = un d avec la langue recourbée.")),
    (5, m(None, 'What do double vowels mean in Somali, as in "caano" or "fiican"?', 'Que veulent dire les voyelles doubles en somali, comme dans « caano » ?',
          'The sound is held longer', ['The sound is held longer', 'The word is shouted', 'The letter is silent', 'Nothing'],
          ['Le son est tenu plus longtemps', 'Le mot est crié', 'La lettre est muette', 'Rien'],
          ex='"caano" (milk): the aa is long. Long and short vowels change words: dab (fire) has a short a.',
          exf="« caano » (lait) : le aa est long. Les voyelles longues et courtes changent les mots : dab (feu) a un a court.")),
    (8, m(None, 'How do you say "not" with a Somali verb?', 'Comment dit-on « ne ... pas » avec un verbe somali ?', 'Put ma before the verb',
          ['Put ma before the verb', 'Put ma after the verb', 'Say it louder', 'Change nothing'],
          ['Mettre ma avant le verbe', 'Mettre ma après le verbe', 'Le dire plus fort', 'Ne rien changer'],
          ex='"Waan fahmay" = I understand, "Ma fahmin" = I do not understand.', exf="« Waan fahmay » = je comprends, « Ma fahmin » = je ne comprends pas.")),
    (11, m(None, 'In "Waan fahmay", what does "waan" mean?', 'Dans « Waan fahmay », que veut dire « waan » ?', 'I',
           ['I', 'You', 'We', 'They'], ['Je', 'Tu', 'Nous', 'Ils'],
           ex='"Waan" = waa + aan (I), before the verb: waan fahmay = I understand. "Waad" = you: waad fahantay = you understand.',
           exf="« Waan » = waa + aan (je), avant le verbe : waan fahmay = je comprends. « Waad » = tu.")),
    (14, m(None, 'Which word means "stand up"?', 'Quel mot veut dire « lève-toi » ?', 'Kac', ['Kac', 'Fur', 'Xir', 'Shid'])),
    (17, m(None, 'Hodan speaks too fast. What do you say?', 'Hodan parle trop vite. Que dis-tu ?', 'Fadlan, ku celi',
           ['Fadlan, ku celi', 'Waan fahmay', 'Assalaamu calaykum', 'Mahadsanid'],
           ex='"Fadlan, ku celi" = please say it again. Add "tartiib" = slowly.', exf="« Fadlan, ku celi » = répète, s'il te plaît. Ajoute « tartiib » = doucement.",
           talk=talk('woman', 'Assalaamu calaykum! Is ka warran? Magacaa?', False))),
    (20, m(None, 'Cabdi explains, and now you understand. What do you say?', 'Cabdi explique, et maintenant tu comprends. Que dis-tu ?', 'Waan fahmay',
           ['Waan fahmay', 'Ma fahmin', 'Ku celi', 'Assalaamu calaykum'])),
])

A = 'so-l4-'
L4 = topic(A, [
    ('Suuq', 'Market', 'Marché', None, None),
    ('Dugsi', 'School', 'École', None, None),
    ('Midig', 'Right', 'Droite', '"Midig u leexo" = turn right.', "« Midig u leexo » = tourne à droite."),
    ('Bidix', 'Left', 'Gauche', '"Bidix u leexo" = turn left.', "« Bidix u leexo » = tourne à gauche."),
    ('Toos u soco', 'Go straight', 'Va tout droit', '"Toos" = straight, "soco" = walk: go straight on.', "« Toos » = droit, « soco » = marche : va tout droit."),
    ('Kursi', 'Chair', 'Chaise', None, None),
    ('Sanduuq', 'Box, chest', 'Coffre', None, None),
], [
    (1, m(None, 'Cabdi is lost. What is he asking?', 'Cabdi est perdu. Que demande-t-il ?', 'Where is the market?',
          ['Where is the market?', 'Where is the school?', 'What is your name?', 'How are you?'],
          ['Où est le marché ?', "Où est l'école ?", "Comment tu t'appelles ?", 'Comment ça va ?'],
          ex='"Suuqu xaggee buu yaal?" = where is the market? (xaggee = where)', exf="« Suuqu xaggee buu yaal ? » = où est le marché ? (xaggee = où)",
          talk=talk('ugo', 'Suuqu xaggee buu yaal?'))),
    (3, road(None, 'Toos u soco!', 'straight', '"Toos u soco" = go straight: the market is ahead.', "« Toos u soco » = va tout droit : le marché est devant.")),
    (6, road(None, 'Midig u leexo!', 'right', '"Midig u leexo" = turn to the right: the school.', "« Midig u leexo » = tourne à droite : l'école.")),
    (9, road(None, 'Bidix u leexo!', 'left', '"Bidix u leexo" = turn to the left: home.', "« Bidix u leexo » = tourne à gauche : la maison.")),
    (12, road(None, 'Dib u noqo!', 'back', '"Dib u noqo" = go back, return.', "« Dib u noqo » = fais demi-tour, reviens.")),
    (15, ball(None, 'Kubbadda saar kursiga dushiisa!', 'elu', '"Dushiisa" = on top of it: kursiga dushiisa = on the chair. (saar = put on, kubbad = ball)', "« Dushiisa » = dessus : kursiga dushiisa = sur la chaise. (saar = pose, kubbad = ballon)")),
    (17, ball(None, 'Kubbadda dhig kursiga hoostiisa!', 'okpuru', '"Hoostiisa" = under it (hoos = below).', "« Hoostiisa » = dessous (hoos = en bas).")),
    (19, ball(None, 'Kubbadda geli sanduuqa!', 'ime', '"Geli" = put in: geli sanduuqa = put it in the box.', "« Geli » = mets dedans : geli sanduuqa = mets-le dans le coffre.")),
    (20, ball(None, 'Kubbadda dhig kursiga agtiisa!', 'akuku', '"Agtiisa" = beside it (agta = the side, near).', "« Agtiisa » = à côté (agta = le côté, près).")),
])

L5 = revision('so-l5-', [L1, L2, L3, L4])

L6 = day('so-l6-', [
    (1, m(None, '7 in the morning. Cabdi greets you. What does he say?', '7 h du matin. Cabdi te salue. Que dit-il ?', 'Good morning',
          TIMES_EN, TIMES_FR,
          ex='"Subax wanaagsan" = good morning (subax = morning, wanaagsan = good). You answer the same: "Subax wanaagsan!"',
          exf="« Subax wanaagsan » = bonjour (subax = matin, wanaagsan = bon). Tu réponds pareil : « Subax wanaagsan ! »",
          talk=talk('ugo', 'Subax wanaagsan!', True, 'Subax wanaagsan!'))),
    (3, ty(None, 'Greet Cabdi in the morning.', "Salue Cabdi le matin.", 'Subax wanaagsan',
           '"Subax wanaagsan" = good morning.', "« Subax wanaagsan » = bonjour (le matin).")),
    (5, m(None, '2 pm. Hodan is back from the market. What does she say?', '14 h. Hodan revient du marché. Que dit-elle ?', 'Good afternoon', TIMES_EN, TIMES_FR,
          ex='"Galab wanaagsan" = good afternoon (galab = the afternoon).', exf="« Galab wanaagsan » = bon après-midi (galab = l'après-midi).",
          talk=talk('woman', 'Galab wanaagsan!', True, 'Galab wanaagsan!'))),
    (7, m(None, 'You bump into Cabdi at the well. What do you say?', 'Tu bouscules Cabdi au puits. Que dis-tu ?', 'Iga raali ahaw',
          ['Iga raali ahaw', 'Assalaamu calaykum', 'Haa', 'Aan tagno'],
          ex='"Iga raali ahaw" = forgive me, excuse me: for your own mistake.', exf="« Iga raali ahaw » = pardonne-moi, excuse-moi : pour ta propre erreur.")),
    (9, m(None, 'Hodan is thirsty. What does she ask?', 'Hodan a soif. Que demande-t-elle ?', 'Please give me water',
          ['Please give me water', 'Where is the water?', 'Thank you for the water', 'I am going home'],
          ["S'il te plaît, donne-moi de l'eau", "Où est l'eau ?", "Merci pour l'eau", 'Je rentre à la maison'],
          ex='"Fadlan, biyo i sii": biyo = water, i sii = give me.', exf="« Fadlan, biyo i sii » : biyo = eau, i sii = donne-moi.",
          talk=talk('woman', 'Fadlan, biyo i sii.', False, 'Mahadsanid!'))),
    (11, ty(None, 'Hodan shares her dates with you. Type thank you.', "Hodan partage ses dattes avec toi. Écris merci.",
            'Mahadsanid', '"Mahadsanid" = thank you; "Aad baad u mahadsantahay" = thank you very much.', "« Mahadsanid » = merci.")),
    (13, m(None, '6 pm. Awoowe Nuur, the grandfather, greets you. What does he say?', '18 h. Awoowe Nuur, le grand-père, te salue. Que dit-il ?',
           'Good evening! Is it peace?', ['Good evening! Is it peace?', 'Good night, my friend', 'Thank you, my father', 'Welcome to my house'],
           ['Bonsoir ! Tout va bien ?', 'Bonne nuit, mon ami', 'Merci, mon père', 'Bienvenue chez moi'],
           ex='"Fiid wanaagsan! Ma nabad baa?" = good evening, is it peace? You answer "Waa nabad, Awoowe!"',
           exf="« Fiid wanaagsan ! Ma nabad baa ? » = bonsoir, tout va bien ? Tu réponds « Waa nabad, Awoowe ! »",
           talk=talk('elder', 'Fiid wanaagsan! Ma nabad baa?', True, 'Waa nabad, Awoowe!'))),
    (15, when(None, 'Cabdi is going to bed. What do you wish him?', 'Cabdi va se coucher. Que lui souhaites-tu ?', 'Habeen wanaagsan',
              'Subax wanaagsan = morning, Galab wanaagsan = afternoon, Fiid wanaagsan = evening, Habeen wanaagsan = good night.',
              "Subax wanaagsan = le matin, Galab wanaagsan = l'après-midi, Fiid wanaagsan = le soir, Habeen wanaagsan = bonne nuit.")),
    (18, m(None, '9 pm. Hodan goes home to sleep. What does she say?', '21 h. Hodan rentre dormir. Que dit-elle ?', 'Good night', TIMES_EN, TIMES_FR,
           ex='"Habeen wanaagsan" = good night. You answer "Adigana sidoo kale!" = you too.', exf="« Habeen wanaagsan » = bonne nuit. Tu réponds « Adigana sidoo kale ! » = toi aussi.",
           talk=talk('woman', 'Habeen wanaagsan!', True, 'Adigana sidoo kale!'))),
    (20, m(None, 'Hodan says "Ilaa berri." What does it mean?', "Hodan dit « Ilaa berri. » Qu'est-ce que ça veut dire ?",
           'See you tomorrow', ['See you tomorrow', 'Good morning', 'Come here', 'Sit down'],
           ['À demain', 'Bonjour', 'Viens ici', 'Assieds-toi'], ex='"Ilaa" = until, "berri" = tomorrow: until tomorrow.',
           exf="« Ilaa » = jusqu'à, « berri » = demain : à demain.", talk=talk('woman', 'Ilaa berri!', True, 'Haa!'))),
], [L1, L2, L4])

L7 = boss('so-l7-',
          ty(None, 'The grandfather tests you. Tell him YOUR name: "Magacaygu waa…"', "Le grand-père te met à l'épreuve. Dis-lui TON prénom : « Magacaygu waa… »",
             'Magacaygu waa …', 'Magacaygu waa… = My name is …', "Magacaygu waa… = Je m'appelle …",
             acceptPrefix='Magacaygu waa', talk=talk('elder', 'Assalaamu calaykum! Magacaa?', True, 'Waa fiican, {name}!')),
          m(None, 'The grandfather is happy with you. What does "Aad u fiican" mean?', "Le grand-père est content. Que veut dire « Aad u fiican » ?",
            'Very good', ['Very good', 'Go home', 'Sit down', 'Come back tomorrow'],
            ['Très bien', 'Rentre chez toi', 'Assieds-toi', 'Reviens demain'],
            ex='"Aad u" = very, "fiican" = good. Now you are a child of the town: Ilmaha Magaalada!',
            exf="« Aad u » = très, « fiican » = bien. Te voilà enfant de la ville : Ilmaha Magaalada !",
            talk=talk('elder', 'Aad u fiican!', True)),
          [L1, L2, L3, L4], L6)

S1 = [('so-lesson-1', 'Assalaamu calaykum! Meet Cabdi and Hodan', 'Assalaamu calaykum ! Rencontre Cabdi et Hodan', L1),
      ('so-lesson-2', "In Hodan's room: open, close, light", "Dans la chambre de Hodan : ouvrir, fermer, allumer", L2),
      ('so-lesson-3', 'Waa fiican, waan fahmay: the sounds of Somali', 'Waa fiican, waan fahmay : les sons du somali', L3),
      ('so-lesson-4', 'Suuqu xaggee buu yaal? Finding the way', 'Suuqu xaggee buu yaal ? Trouver le chemin', L4),
      ('so-lesson-5', 'Revision: the greetings chest', 'Révision : le coffre des salutations', L5),
      ('so-lesson-6', 'Subax wanaagsan! A day in the town', 'Subax wanaagsan ! Une journée en ville', L6),
      ('so-lesson-7', "Awoowe Nuur's test", "L'épreuve d'Awoowe Nuur", L7)]

# ══ Section 2: greetings through the day (Igbo: morning / afternoon / evening + night / today-tomorrow-yesterday) ══
A = 'so-s1b1-'
B1 = topic(A, [
    ('Subax', 'Morning', 'Le matin', None, None),
    ('Ma nabad baa?', 'Is it peace? (are you well?)', 'Tout va bien ?', '"Nabad" = peace: "Ma nabad baa?" = is it peace? The everyday "are you well?".',
     "« Nabad » = paix : « Ma nabad baa ? » = est-ce la paix ? Le « ça va ? » de tous les jours."),
    ('Waa nabad', 'It is peace (all is well)', "C'est la paix (tout va bien)", None, None),
    ('Aad u fiican', 'Very good', 'Très bien', '"Aad u" = very.', "« Aad u » = très."),
    ('Maya', 'No', 'Non', None, None),
    ('Haa', 'Yes', 'Oui', None, None),
], [
    (1, m(None, 'Dawn in the town. Cabdi comes out of his house. What does he ask?', "L'aube en ville. Cabdi sort de chez lui. Que demande-t-il ?",
          'Is it peace?', ['Is it peace?', 'Are you hungry?', 'Where are you going?', 'Who are you?'],
          ['Tout va bien ?', 'Tu as faim ?', 'Où vas-tu ?', 'Qui es-tu ?'],
          talk=talk('ugo', 'Subax wanaagsan! Ma nabad baa?', True, 'Waa nabad!'))),
    (4, room(None, 'Qorraxdu waa soo baxday. Dami nalka.', 'lamp', 'closed', 'on', '"Qorraxdu waa soo baxday" = the sun is up. Dami nalka = put out the light.',
             "« Qorraxdu waa soo baxday » = le soleil est levé. Dami nalka = éteins la lumière.")),
    (7, room(None, 'Fadlan, fur albaabka.', 'door', 'closed', 'off', 'Morning air: open the door.', "L'air du matin : ouvre la porte.")),
    (10, m(None, 'You did NOT sleep well. What can you answer?', "Tu n'as PAS bien dormi. Que peux-tu répondre ?", 'Maya, si fiican uma seexan',
           ['Maya, si fiican uma seexan', 'Haa, waa nabad', 'Mahadsanid', 'Habeen wanaagsan'],
           ex='"Maya" = no; "uma seexan" = I did not sleep (ma + verb = not); "si fiican" = well.',
           exf="« Maya » = non ; « uma seexan » = je n'ai pas dormi (ma + verbe = ne ... pas) ; « si fiican » = bien.")),
    (13, act(None, 'Subax wanaagsan! Fadhiiso.', 'sit', 'elder', ['stand', 'come', 'water'],
             'The grandfather greets you and says "Fadhiiso" = sit down.', "Le grand-père te salue et dit « Fadhiiso » = assieds-toi.")),
    (16, ty(None, 'Answer the grandfather: very good.', "Réponds au grand-père : très bien.", 'Aad u fiican',
            talk=talk('elder', 'Maanta is ka warran?', False, 'Waa fiican!'))),
])

A = 'so-s1b2-'
B2 = topic(A, [
    ('Duhur', 'Midday', 'Midi', None, None),
    ('Galab wanaagsan', 'Good afternoon', 'Bon après-midi', '"Galab" = the afternoon.', "« Galab » = l'après-midi."),
    ('Waa kulayl', 'It is hot', 'Il fait chaud', None, None),
    ('Kaalay halkan', 'Come here', 'Viens ici', '"Kaalay" = come (a command), "halkan" = here.', "« Kaalay » = viens, « halkan » = ici."),
    ('Biyo keen', 'Bring water', "Apporte de l'eau", '"Keen" = bring.', "« Keen » = apporte."),
    ('Naso', 'Rest', 'Repose-toi', None, None),
], [
    (1, m(None, 'Midday heat. Hodan comes in from the sun. What does she say?', 'La chaleur de midi. Hodan rentre du soleil. Que dit-elle ?',
          'Good afternoon! It is hot!', ['Good afternoon! It is hot!', 'Good morning! It is cold!', 'Good night! It is late!', 'Goodbye! It is raining!'],
          ['Bon après-midi ! Il fait chaud !', 'Bonjour ! Il fait froid !', 'Bonne nuit ! Il est tard !', 'Au revoir ! Il pleut !'],
          talk=talk('woman', 'Galab wanaagsan! Waa kulayl!', True, 'Galab wanaagsan!'))),
    (5, m(None, 'Awoowe Nuur sits in the shade. Cabdi says "Awoowe, naso." What does it mean?', "Awoowe Nuur est à l'ombre. Cabdi dit « Awoowe, naso. » Qu'est-ce que ça veut dire ?",
          'Rest, grandfather', ['Rest, grandfather', 'Get up, grandfather', 'Eat, grandfather', 'Go home, grandfather'],
          ['Repose-toi, grand-père', 'Lève-toi, grand-père', 'Mange, grand-père', 'Rentre, grand-père'],
          ex='"Naso" = rest; "Awoowe" = grandfather.', exf="« Naso » = repose-toi ; « Awoowe » = grand-père.")),
    (11, act(None, 'Kaalay halkan!', 'come', 'woman', ['sit', 'stand', 'basket'], '"Kaalay halkan" = come here.', "« Kaalay halkan » = viens ici.")),
    (14, act(None, 'Fadlan, biyo keen.', 'water', 'woman', ['sit', 'come', 'basket'], '"Biyo keen" = bring water.', "« Biyo keen » = apporte de l'eau.")),
    (17, m(None, '2 pm. You meet Cabdi in the street. Which greeting fits?', '14 h. Tu croises Cabdi dans la rue. Quelle salutation convient ?', 'Galab wanaagsan',
           ['Galab wanaagsan', 'Subax wanaagsan', 'Habeen wanaagsan', 'Ilaa berri'])),
])

A = 'so-s1b3-'
B3 = topic(A, [
    ('Fiid', 'Evening', 'Le soir', None, None),
    ('Habeen', 'Night', 'La nuit', None, None),
    ('Habeen wanaagsan', 'Good night', 'Bonne nuit', None, None),
    ('Waa mugdi', 'It is dark', 'Il fait sombre', None, None),
    ('Waan daalanahay', 'I am tired', 'Je suis fatigué', None, None),
    ('Adigana sidoo kale', 'You too', 'Toi aussi', '"Sidoo kale" = also, the same way.', "« Sidoo kale » = aussi, pareil."),
], [
    (2, room(None, 'Waa mugdi. Shid nalka.', 'lamp', 'open', 'off', '"Waa mugdi" = it is dark. Shid nalka = switch on the light.',
             "« Waa mugdi » = il fait sombre. Shid nalka = allume la lumière.")),
    (6, m(None, 'Cabdi yawns: "Waan daalanahay." How is he?', 'Cabdi bâille : « Waan daalanahay. » Comment va-t-il ?', 'He is tired',
          ['He is tired', 'He is hungry', 'He is happy', 'He is lost'], ['Il est fatigué', 'Il a faim', 'Il est content', 'Il est perdu'],
          talk=talk('ugo', 'Waan daalanahay.', False))),
    (9, room(None, 'Xir albaabka. Habeen wanaagsan!', 'door', 'open', 'on', 'Night: close the door, then "Habeen wanaagsan" = good night.',
             "La nuit : ferme la porte, puis « Habeen wanaagsan » = bonne nuit.")),
    (12, m(None, 'Hodan says "Habeen wanaagsan!" What do you answer?', 'Hodan dit « Habeen wanaagsan ! » Que réponds-tu ?', 'Adigana sidoo kale',
           ['Adigana sidoo kale', 'Subax wanaagsan', 'Galab wanaagsan', 'Iga raali ahaw'], talk=talk('woman', 'Habeen wanaagsan!', True, 'Adigana sidoo kale!'))),
    (16, when(None, '6 pm. You meet Hodan at the well. What do you say?', '18 h. Tu croises Hodan au puits. Que dis-tu ?', 'Fiid wanaagsan',
              'Evening: Fiid wanaagsan. Going to bed: Habeen wanaagsan.', "Le soir : Fiid wanaagsan. Au coucher : Habeen wanaagsan.")),
])

A = 'so-s1b4-'
B4 = topic(A, [
    ('Maanta', 'Today', "Aujourd'hui", None, None),
    ('Berri', 'Tomorrow', 'Demain', None, None),
    ('Shalay', 'Yesterday', 'Hier', None, None),
    ('Is arag', 'See you', 'À bientôt', '"Is arag" = see each other: see you.', "« Is arag » = voyons-nous : à bientôt."),
    ('Aan tagno', "Let's go", 'Allons-y', None, None),
    ('Kolay', 'Basket', 'Panier', None, None),
], [
    (1, m(None, 'Cabdi says "Ilaa berri!" When will you meet?', 'Cabdi dit « Ilaa berri ! » Quand vous verrez-vous ?', 'Tomorrow',
          ['Tomorrow', 'Today', 'Tonight', 'Never'], ['Demain', "Aujourd'hui", 'Ce soir', 'Jamais'],
          ex='"Berri" = tomorrow; "ilaa" = until.', exf="« Berri » = demain ; « ilaa » = jusqu'à.",
          talk=talk('ugo', 'Ilaa berri!', True, 'Haa!'))),
    (5, m(None, '"Shalay ayaan suuqa tagay." When did it happen?', '« Shalay ayaan suuqa tagay. » Quand est-ce arrivé ?', 'Yesterday',
          ['Yesterday', 'Today', 'Tonight', 'Every day'], ['Hier', "Aujourd'hui", 'Ce soir', 'Chaque jour'],
          ex='"Shalay" = yesterday; "ayaan … tagay" = I went; "suuqa" = the market.',
          exf="« Shalay » = hier ; « ayaan … tagay » = je suis allé ; « suuqa » = le marché.")),
    (10, act(None, 'Fadlan, kolayga qaado.', 'basket', 'woman', ['sit', 'come', 'water'],
             '"Qaado" = take, "kolayga" = the basket.', "« Qaado » = prends, « kolayga » = le panier.")),
    (14, m(None, 'Which word means "today"?', "Quel mot veut dire « aujourd'hui » ?", 'Maanta', ['Maanta', 'Berri', 'Shalay', 'Habeen'])),
    (18, act(None, 'Kac! Aan tagno.', 'stand', 'ugo', ['sit', 'come', 'yam'],
             '"Kac" = stand up, "aan tagno" = let us go.', "« Kac » = lève-toi, « aan tagno » = allons-y.")),
])

B5 = revision('so-s1b5-', [B1, B2, B3, B4])

B6 = day('so-s1b6-', [
    (1, m(None, 'Morning. Cabdi asks "Ma nabad baa?" What do you answer?', 'Le matin. Cabdi demande « Ma nabad baa ? » Que réponds-tu ?', 'Waa nabad',
          ['Waa nabad', 'Habeen wanaagsan', 'Fiid wanaagsan', 'Iga raali ahaw'], talk=talk('ugo', 'Subax wanaagsan! Ma nabad baa?', True, 'Waa fiican!'))),
    (4, room(None, 'Qorraxdu waa soo baxday. Dami nalka.', 'lamp', 'open', 'on', 'The sun is up: put out the light.', "Le soleil est levé : éteins la lumière.")),
    (7, act(None, 'Fadlan, biyo keen.', 'water', 'elder', ['sit', 'come', 'yam'], 'The grandfather asks for water.', "Le grand-père demande de l'eau.")),
    (10, when(None, '2 pm: Hodan comes by.', '14 h : Hodan passe.', 'Galab wanaagsan', talk=talk('woman', 'Galab wanaagsan!', True))),
    (13, when(None, '7 pm: Awoowe Nuur walks past.', '19 h : Awoowe Nuur passe.', 'Fiid wanaagsan')),
    (16, room(None, 'Waa mugdi. Shid nalka.', 'lamp', 'closed', 'off', 'It is dark: switch on the light.', "Il fait sombre : allume la lumière.")),
    (19, m(None, 'Night. Hodan says "Habeen wanaagsan!" What do you answer?', 'La nuit. Hodan dit « Habeen wanaagsan ! » Que réponds-tu ?', 'Adigana sidoo kale',
           ['Adigana sidoo kale', 'Subax wanaagsan', 'Galab wanaagsan', 'Iga raali ahaw'], talk=talk('woman', 'Habeen wanaagsan!', True))),
], [B1, B2, B3, B4])

B7 = boss('so-s1b7-',
          m(None, 'The greetings test. Awoowe Nuur says "Subax wanaagsan! Ma nabad baa?" What is the best answer?', "L'épreuve des salutations. Awoowe Nuur dit « Subax wanaagsan ! Ma nabad baa ? » Quelle est la meilleure réponse ?",
            'Waa nabad, Awoowe', ['Waa nabad, Awoowe', 'Waa nabad, walaal', 'Habeen wanaagsan', 'Maya'], talk=talk('elder', 'Subax wanaagsan! Ma nabad baa?', True, 'Waa fiican!'),
            ex='He is your grandfather, so add "Awoowe". "Walaal" (brother, sister) is for someone your age.',
            exf="C'est ton grand-père, alors ajoute « Awoowe ». « Walaal » (frère, sœur) est pour quelqu'un de ton âge."),
          m(None, 'The grandfather nods: "Salaanta waad taqaannaa!" What does he say?', "Le grand-père hoche la tête : « Salaanta waad taqaannaa ! » Que dit-il ?", 'You know how to greet!',
            ['You know how to greet!', 'You are late!', 'Go to school!', 'Bring water!'],
            ['Tu sais saluer !', 'Tu es en retard !', "Va à l'école !", "Apporte de l'eau !"],
            ex='"Salaanta" = the greeting, "waad taqaannaa" = you know.', exf="« Salaanta » = la salutation, « waad taqaannaa » = tu sais.",
            talk=talk('elder', 'Salaanta waad taqaannaa!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('so-s1b-1', 'Subax: the morning', 'Subax : le matin', B1),
      ('so-s1b-2', 'Duhur, galab: midday and afternoon', "Duhur, galab : midi et l'après-midi", B2),
      ('so-s1b-3', 'Fiid, habeen: evening and night', 'Fiid, habeen : le soir et la nuit', B3),
      ('so-s1b-4', 'Maanta, berri, shalay: today, tomorrow, yesterday', "Maanta, berri, shalay : aujourd'hui, demain, hier", B4),
      ('so-s1b-5', 'Revision: the greetings chest', 'Révision : le coffre des salutations', B5),
      ('so-s1b-6', 'Maalin salaan: a day of greetings', 'Maalin salaan : une journée de salutations', B6),
      ('so-s1b-7', 'The greetings test', "L'épreuve des salutations", B7)]

# ══ Section 3: formal and everyday (Igbo: Kedụ vs Ndewo / greeting elders / a group / the family / visit / test) ══
A = 'so-s1c1-'
C1 = topic(A, [
    ('Ma nabad baa?', 'Is it peace?', 'Tout va bien ?', None, None),
    ('Waa nabad, alxamdulillaah', 'All is well, praise God', 'Tout va bien, Dieu merci', 'The usual warm answer: peace, thanks be to God.', "La réponse chaleureuse habituelle : la paix, Dieu merci."),
    ('Muddo dheer!', 'Long time no see!', 'Ça fait longtemps !', '"Muddo" = a time, "dheer" = long: said with a smile to someone you have not seen for a while.',
     "« Muddo » = une période, « dheer » = longue : dit en souriant à quelqu'un qu'on n'a pas vu depuis longtemps."),
    ('Walaal', 'Brother, sister, friend', 'Frère, sœur, ami', '"Walaal" = brother or sister; friends your age call each other "walaal" too.',
     "« Walaal » = frère ou sœur ; les amis du même âge s'appellent aussi « walaal »."),
    ('Ilmo', 'Child', 'Enfant', None, None),
    ('Alxamdulillaah', 'Praise God', 'Dieu merci', None, None),
], [
    (1, m(None, 'Cabdi, your friend, calls out to you. What is he asking?', 'Cabdi, ton ami, te lance un mot. Que demande-t-il ?', 'How are you?',
          ['How are you?', 'Where are you?', 'Are you hungry?', 'Who is that?'], ['Comment ça va ?', 'Où es-tu ?', 'Tu as faim ?', "C'est qui ?"],
          talk=talk('ugo', 'Walaal, is ka warran?', True, 'Waan fiicnahay!'))),
    (4, m(None, 'How do you greet an older man politely?', 'Comment salues-tu poliment un homme plus âgé ?', 'Assalaamu calaykum, Adeer',
          ['Assalaamu calaykum, Adeer', 'Is ka warran, walaal', 'Muddo dheer', 'Adigana sidoo kale'],
          ex='With an elder, start with "Assalaamu calaykum" and a title: Adeer (uncle, sir), Eedo (aunt), Awoowe, Ayeeyo. "Walaal" is for friends.',
          exf="Avec un ancien, commence par « Assalaamu calaykum » et un titre : Adeer (oncle, monsieur), Eedo (tante), Awoowe, Ayeeyo. « Walaal » est pour les amis.")),
    (8, m(None, 'You have not seen Hodan for weeks. What does she say?', "Tu n'as pas vu Hodan depuis des semaines. Que dit-elle ?", 'Long time no see!',
          ['Long time no see!', 'See you tomorrow!', 'Good night!', 'Sit down!'], ['Ça fait longtemps !', 'À demain !', 'Bonne nuit !', 'Assieds-toi !'],
          talk=talk('woman', 'Assalaamu calaykum! Muddo dheer!', True, 'Waan fiicnahay!'))),
    (12, ty(None, 'Awoowe asks "Ma nabad baa?" Answer: it is peace.', 'Awoowe demande « Ma nabad baa ? » Réponds : tout va bien.', 'Waa nabad',
            talk=talk('elder', 'Ma nabad baa?', False))),
    (16, act(None, 'Assalaamu calaykum. Fadhiiso.', 'sit', 'elder', ['stand', 'come', 'water'], 'The grandfather greets you and says "Fadhiiso" = sit down.',
             "Le grand-père te salue et dit « Fadhiiso » = assieds-toi.")),
])

A = 'so-s1c2-'
C2 = topic(A, [
    ('Aabo', 'Father', 'Père', None, None),
    ('Hooyo', 'Mother', 'Mère', '"Hooyo" = mother. Somali mothers also call their own children "hooyo" with love.', "« Hooyo » = mère. Les mères somalies appellent aussi leurs enfants « hooyo » avec tendresse."),
    ('Awoowe', 'Grandfather', 'Grand-père', None, None),
    ('Ayeeyo', 'Grandmother', 'Grand-mère', None, None),
    ('Adeer', 'Uncle, sir', 'Oncle, monsieur', '"Adeer" = your father\'s brother, and the respect word for any older man.', "« Adeer » = le frère de ton père, et le mot de respect pour tout homme plus âgé."),
    ('Eedo', 'Aunt, madam', 'Tante, madame', '"Eedo" = your father\'s sister, and the respect word for an older woman.', "« Eedo » = la sœur de ton père, et le mot de respect pour une femme plus âgée."),
    ('Gacanta midig', 'The right hand', 'La main droite', '"Gacan" = hand, "midig" = right: give and take with the right hand.',
     "« Gacan » = main, « midig » = droite : on donne et on reçoit de la main droite."),
], [
    (1, m(None, 'An older woman greets you: "Assalaamu calaykum!" What do you answer?', 'Une femme plus âgée te salue : « Assalaamu calaykum ! » Que réponds-tu ?', 'Wacalaykum salaam, Eedo',
          ['Wacalaykum salaam, Eedo', 'Wacalaykum salaam, walaal', 'Wacalaykum salaam, Adeer', 'Mahadsanid'],
          ex='Add who greeted you: an older woman = "Eedo".', exf="Ajoute qui t'a salué : une femme plus âgée = « Eedo »."),
     ),
    (4, m(None, "Cabdi's father greets you: \"Galab wanaagsan!\" What do you answer?", 'Le père de Cabdi te salue : « Galab wanaagsan ! » Que réponds-tu ?', 'Galab wanaagsan, Adeer',
          ['Galab wanaagsan, Adeer', 'Galab wanaagsan, Eedo', 'Galab wanaagsan, walaal', 'Habeen wanaagsan'])),
    (8, m(None, 'Awoowe Nuur greets you. What do you answer?', 'Awoowe Nuur te salue. Que réponds-tu ?', 'Waa nabad, Awoowe',
          ['Waa nabad, Awoowe', 'Waa nabad, walaal', 'Adigana sidoo kale', 'Iga raali ahaw'], talk=talk('elder', 'Fiid wanaagsan! Ma nabad baa?', True, 'Waa fiican!'))),
    (12, m(None, 'You are sitting and Ayeeyo walks in. What do you do?', 'Tu es assis et Ayeeyo entre. Que fais-tu ?', 'Stand up and greet first',
           ['Stand up and greet first', 'Stay seated, say nothing', 'Leave the room', 'Call her by her first name'],
           ['Te lever et saluer en premier', 'Rester assis sans rien dire', 'Quitter la pièce', 'Dire son prénom'],
           ex='The younger person stands and greets first: "Assalaamu calaykum, Ayeeyo", then asks after the family.',
           exf="Le plus jeune se lève et salue en premier : « Assalaamu calaykum, Ayeeyo », puis demande des nouvelles de la famille."),
     ),
    (16, m(None, 'You hand Awoowe a cup of tea. How do you give it?', 'Tu tends une tasse de thé à Awoowe. Comment la donnes-tu ?', 'With the right hand',
           ['With the right hand', 'With the left hand', 'You throw it', 'You leave it on the floor'],
           ['Avec la main droite', 'Avec la main gauche', 'Tu la lances', 'Tu la poses par terre'],
           ex='Give and take with the right hand (or both hands). The left hand is not used to give.',
           exf="On donne et on reçoit de la main droite (ou des deux mains). La main gauche ne sert pas à donner.")),
])

A = 'so-s1c3-'
C3 = topic(A, [
    ('Dhammaan', 'Everyone, all', 'Tout le monde', None, None),
    ('Is ka warrama?', 'How are you all?', 'Comment allez-vous ?', '"-a" at the end = to many people: warran (one) -> warrama (all of you).', "« -a » à la fin = à plusieurs : warran (un) -> warrama (vous tous)."),
    ('Waan fiicannahay', 'We are fine', 'Nous allons bien', None, None),
    ('Waan tagayaa', 'I am off, I am going', "Je m'en vais", None, None),
    ('Nabadgelyo', 'Goodbye', 'Au revoir', '"Nabadgelyo" = go in peace: said to the one who leaves.', "« Nabadgelyo » = va en paix : à celui qui part."),
    ('Soo dhawoow', 'Welcome', 'Bienvenue', '"Soo dhawoow" = come near: welcome (to one person). To many: "Soo dhawaada".', "« Soo dhawoow » = approche : bienvenue (à une personne). À plusieurs : « Soo dhawaada »."),
], [
    (1, m(None, 'Awoowe asks the group "Is ka warrama?" What do you all answer?', 'Awoowe demande au groupe « Is ka warrama ? » Que répondez-vous tous ?', 'Waan fiicannahay',
          ['Waan fiicannahay', 'Waan fiicnahay', 'Habeen wanaagsan', 'Adigana sidoo kale'], talk=talk('elder', 'Assalaamu calaykum dhammaan! Is ka warrama?', True, 'Waa fiican!'))),
    (5, ty(None, 'Greet a room full of people.', 'Salue une pièce pleine de monde.', 'Assalaamu calaykum dhammaan')),
    (9, m(None, 'Hodan says "Waan tagayaa." What is happening?', 'Hodan dit « Waan tagayaa. » Que se passe-t-il ?', 'She is leaving',
          ['She is leaving', 'She is arriving', 'She is eating', 'She is sleeping'], ['Elle part', 'Elle arrive', 'Elle mange', 'Elle dort'],
          talk=talk('woman', 'Waan tagayaa.', True, 'Nabadgelyo!'))),
    (13, m(None, "You are leaving Awoowe's home. What do you say?", "Tu quittes la maison d'Awoowe. Que dis-tu ?", 'Is arag',
           ['Is arag', 'Nabadgelyo', 'Soo dhawoow', 'Subax wanaagsan'],
           ex='The one who leaves says "Is arag" (see you); the one who stays answers "Nabadgelyo" (go in peace).',
           exf="Celui qui part dit « Is arag » (à bientôt) ; celui qui reste répond « Nabadgelyo » (va en paix).")),
    (17, m(None, 'Cabdi is back from Muqdisho. What do you say?', 'Cabdi revient de Mogadiscio. Que dis-tu ?', 'Soo dhawoow',
           ['Soo dhawoow', 'Nabadgelyo', 'Habeen wanaagsan', 'Iga raali ahaw'], talk=talk('ugo', 'Waan soo noqday!', True, 'Soo dhawoow!'),
           ex='"Soo dhawoow" = welcome. "Waan soo noqday" = I am back.', exf="« Soo dhawoow » = bienvenue. « Waan soo noqday » = je suis rentré.")),
])

A = 'so-s1c4-'
C4 = topic(A, [
    ('Qoys', 'Family', 'Famille', None, None),
    ('Reerku ma nabad baa?', 'Is the family well?', 'La famille va bien ?', '"Reer" = the household, the family at home: is the family at peace?',
     "« Reer » = la maisonnée, la famille : la famille est-elle en paix ?"),
    ('Hooyadaa', 'Your mother', 'Ta mère', '"Hooyo" + "-daa" = your mother.', "« Hooyo » + « -daa » = ta mère."),
    ('Hooyadaa ii salaan', 'Greet your mother for me', 'Salue ta mère pour moi', '"Ii salaan" = greet for me.', "« Ii salaan » = salue pour moi."),
    ('Waan ka xumahay', 'I am sorry', 'Je suis désolé', '"Waan ka xumahay" = I feel bad about it: sorry, when someone is hurt or sad.', "« Waan ka xumahay » = j'en suis désolé : quand quelqu'un a mal ou est triste."),
    ('Carruur', 'Children', 'Enfants', None, None),
], [
    (1, m(None, 'Awoowe asks you something. What does he want to know?', 'Awoowe te demande quelque chose. Que veut-il savoir ?', 'How your family is',
          ['How your family is', 'Your name', 'Where the market is', 'If you are hungry'],
          ['Comment va ta famille', 'Ton nom', 'Où est le marché', 'Si tu as faim'],
          talk=talk('elder', 'Reerku ma nabad baa?', False, 'Waa nabad!'))),
    (5, m(None, 'Hodan says goodbye: "Hooyadaa ii salaan!" What does she ask?', 'Hodan dit au revoir : « Hooyadaa ii salaan ! » Que demande-t-elle ?',
          'To greet your mother for her', ['To greet your mother for her', 'To call your mother', 'To bring your mother', 'To thank your mother'],
          ['De saluer ta mère de sa part', "D'appeler ta mère", "D'amener ta mère", 'De remercier ta mère'],
          talk=talk('woman', 'Hooyadaa ii salaan!', True, 'Haa!'))),
    (9, m(None, 'Cabdi falls and hurts his knee. What do you say?', 'Cabdi tombe et se fait mal au genou. Que dis-tu ?', 'Waan ka xumahay',
          ['Waan ka xumahay', 'Soo dhawoow', 'Assalaamu calaykum', 'Aan tagno'], ex='"Waan ka xumahay" = I am sorry: when someone is hurt. "Iga raali ahaw" = excuse me, for your own mistake.',
          exf="« Waan ka xumahay » = je suis désolé : quand quelqu'un a mal. « Iga raali ahaw » = excuse-moi, pour ta propre erreur.", talk=talk('ugo', 'Ay!', False, 'Waan ka xumahay!'))),
    (13, m(None, 'Which word means "family"?', 'Quel mot veut dire « famille » ?', 'Qoys', ['Qoys', 'Ilmo', 'Kolay', 'Suuq'])),
    (17, act(None, 'Fadlan, biyo keen.', 'water', 'elder', ['sit', 'stand', 'come'], 'Bring the grandfather water, with the right hand.',
             "Apporte de l'eau au grand-père, de la main droite.")),
])

C5 = revision('so-s1c5-', [C1, C2, C3, C4])

C6 = day('so-s1c6-', [
    (1, m(None, "You arrive at Awoowe Nuur's home in the morning. What do you say?", "Tu arrives chez Awoowe Nuur le matin. Que dis-tu ?", 'Subax wanaagsan, Awoowe',
          ['Subax wanaagsan, Awoowe', 'Habeen wanaagsan, Awoowe', 'Nabadgelyo, Awoowe', 'Iga raali ahaw, Awoowe'], talk=talk('elder', 'Soo dhawoow!', True))),
    (4, act(None, 'Fadhiiso.', 'sit', 'elder', ['stand', 'come', 'water'], '"Fadhiiso" = sit down.', "« Fadhiiso » = assieds-toi.")),
    (7, m(None, 'An older woman comes in: "Assalaamu calaykum!" What do you answer?', 'Une femme âgée entre : « Assalaamu calaykum ! » Que réponds-tu ?', 'Wacalaykum salaam, Eedo',
          ['Wacalaykum salaam, Eedo', 'Wacalaykum salaam, Adeer', 'Wacalaykum salaam, walaal', 'Iga raali ahaw'])),
    (10, act(None, 'Fadlan, biyo keen.', 'water', 'elder', ['sit', 'come', 'yam'], 'Bring the grandfather water, with the right hand.', "Apporte de l'eau au grand-père, de la main droite.")),
    (13, m(None, 'Awoowe tells you his leg hurts. What do you say?', 'Awoowe te dit que sa jambe lui fait mal. Que dis-tu ?', 'Waan ka xumahay, Awoowe',
           ['Waan ka xumahay, Awoowe', 'Soo dhawoow, Awoowe', 'Aan tagno, Awoowe', 'Subax wanaagsan, Awoowe'])),
    (16, act(None, 'Kac.', 'stand', 'elder', ['sit', 'come', 'yam'], '"Kac" = stand up: it is time to go.', "« Kac » = lève-toi : il est l'heure de partir.")),
    (19, m(None, 'You leave. What do you say to Awoowe?', 'Tu pars. Que dis-tu à Awoowe ?', 'Is arag, Awoowe',
           ['Is arag, Awoowe', 'Soo dhawoow, Awoowe', 'Waan ka xumahay, Awoowe', 'Subax wanaagsan, Awoowe'])),
], [C1, C2, C3, C4])

C7 = boss('so-s1c7-',
          m(None, "The grandfather's respect test. He offers you a cup of tea. What do you do?", "L'épreuve du respect. Le grand-père t'offre une tasse de thé. Que fais-tu ?",
            'Take it with the right hand and give thanks', ['Take it with the right hand and give thanks', 'Grab it with the left hand, saying nothing', 'Say Nabadgelyo and leave', 'Say Maya'],
            ['La prendre de la main droite et remercier', "L'attraper de la main gauche sans rien dire", 'Dire Nabadgelyo et partir', 'Dire Maya'],
            talk=talk('elder', 'Qaado shaahan.', True, 'Mahadsanid, Awoowe!')),
          m(None, 'The grandfather smiles: "Ilmo wanaagsan baad tahay!" What does it mean?', "Le grand-père sourit : « Ilmo wanaagsan baad tahay ! » Qu'est-ce que ça veut dire ?", 'You are a good child',
            ['You are a good child', 'You are late', 'You are a drummer', 'You are hungry'],
            ['Tu es un bon enfant', 'Tu es en retard', 'Tu es tambourineur', 'Tu as faim'],
            ex='"Ilmo wanaagsan" = a good child, "baad tahay" = you are. That is you now!',
            exf="« Ilmo wanaagsan » = un bon enfant, « baad tahay » = tu es. C'est toi maintenant !",
            talk=talk('elder', 'Ilmo wanaagsan baad tahay!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('so-s1c-1', 'Is ka warran? Ma nabad baa? Everyday and warm', 'Is ka warran ? Ma nabad baa ? Familier et chaleureux', C1),
      ('so-s1c-2', 'Aabo, Hooyo, Awoowe: greeting elders', 'Aabo, Hooyo, Awoowe : saluer les anciens', C2),
      ('so-s1c-3', 'Is ka warrama? A group, hello and goodbye', 'Is ka warrama ? Un groupe, bonjour et au revoir', C3),
      ('so-s1c-4', 'Reerku ma nabad baa? Asking after the family', 'Reerku ma nabad baa ? Demander des nouvelles de la famille', C4),
      ('so-s1c-5', 'Revision: the respect chest', 'Révision : le coffre du respect', C5),
      ('so-s1c-6', 'A visit to Awoowe Nuur', 'Une visite chez Awoowe Nuur', C6),
      ('so-s1c-7', "Awoowe Nuur's respect test", "L'épreuve du respect d'Awoowe Nuur", C7)]

if __name__ == '__main__':
    lk.write(START, END, 1, {1: S1, 2: S2, 3: S3})
