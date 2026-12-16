"""Igbo stage 1 lessons 6 and 7 (12/07, game layer: notes/game-design.md). Writes TS into src/data/lessons/igbo.ts
after Revision 1, between the markers. Re-run to regenerate:  python art/lessons/igbo_stage1_new.py
Every Igbo line here needs native review (time greetings, Ndo, Nnọọ nwa m, Ị bụ nwa obodo)."""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TS = ROOT / 'src' / 'data' / 'lessons' / 'igbo.ts'
START, END = '  // >>> stage-1 lessons 6-7 (art/lessons/igbo_stage1_new.py)', '  // <<< stage-1 lessons 6-7'

TIMES = (['Good morning', 'Good afternoon', 'Good evening', 'Good night'],
         ['Bonjour (matin)', 'Bon après-midi', 'Bonsoir', 'Bonne nuit'])


def mc(i, q, qf, ans, ansf, opts, optsf, ex=None, exf=None, **kw):
    d = {'id': i, 'type': 'multiple-choice', 'question': q, 'questionFr': qf, 'correctAnswer': ans,
         'options': opts}
    if ansf != ans or optsf != opts:
        d['correctAnswerFr'] = ansf
        d['optionsFr'] = optsf
    if ex:
        d['explain'] = ex; d['explainFr'] = exf
    d.update(kw)
    assert ans in opts and ansf in optsf, i
    return d


def ty(i, q, qf, ans, ex=None, exf=None, accept=None, **kw):
    d = {'id': i, 'type': 'type-answer', 'question': q, 'questionFr': qf, 'correctAnswer': ans}
    if accept:
        d['acceptedAnswers'] = accept
    if ex:
        d['explain'] = ex; d['explainFr'] = exf
    d.update(kw)
    return d


def talk(who, line, wave=False, reply=None):
    t = {'who': who, 'line': line}
    if wave: t['wave'] = True
    if reply: t['reply'] = reply
    return t


L6 = [
    mc('ig-l6-q1', "It's 7 in the morning ☀️. Ugo waves at you. What is he saying?", "Il est 7 h du matin ☀️. Ugo te fait signe. Que dit-il ?",
       'Good morning', 'Bonjour (matin)', *TIMES,
       "\"Ụtụtụ ọma\" = \"Good morning\": ụtụtụ = morning, ọma = good.", "« Ụtụtụ ọma » = « Bonjour » (le matin) : ụtụtụ = matin, ọma = bon.",
       talk=talk('ugo', 'Ụtụtụ ọma!', True, 'Ee! Ụtụtụ ọma!')),
    ty('ig-l6-q2', 'Greet Ugo back in Igbo: it is still morning.', "Réponds à Ugo en igbo : c'est encore le matin.", 'Ụtụtụ ọma',
       "Ụtụtụ = morning, ọma = good.", "Ụtụtụ = matin, ọma = bon."),
    mc('ig-l6-q3', 'Which word means "morning"?', 'Quel mot veut dire « matin » ?', 'Ụtụtụ', 'Ụtụtụ',
       ['Ụtụtụ', 'Ehihie', 'Mgbede', 'Abalị'], ['Ụtụtụ', 'Ehihie', 'Mgbede', 'Abalị'],
       "Ụtụtụ = morning, ehihie = afternoon, mgbede = evening, abalị = night.", "Ụtụtụ = matin, ehihie = après-midi, mgbede = soir, abalị = nuit."),
    mc('ig-l6-q4', "1 pm 🌤️. Adaeze is back from the stream. What does she say?", "13 h 🌤️. Adaeze revient du ruisseau. Que dit-elle ?",
       'Good afternoon', 'Bon après-midi', *TIMES,
       "\"Ehihie ọma\" = \"Good afternoon\": ehihie = afternoon.", "« Ehihie ọma » = « Bon après-midi » : ehihie = après-midi.",
       talk=talk('ada', 'Ehihie ọma!', True, 'Ehihie ọma!')),
    mc('ig-l6-q5', 'In "Ehihie ọma", what is "ehihie"?', 'Dans « Ehihie ọma », que veut dire « ehihie » ?', 'Afternoon', 'Après-midi',
       ['Morning', 'Afternoon', 'Evening', 'Night'], ['Matin', 'Après-midi', 'Soir', 'Nuit']),
    mc('ig-l6-q6', 'Ugo bumps into you at the well 💦. What does he say?', 'Ugo te bouscule au puits 💦. Que dit-il ?', 'Sorry', 'Pardon',
       ['Sorry', 'Thank you', 'Please', 'Welcome'], ['Pardon', 'Merci', "S'il te plaît", 'Bienvenue'],
       "\"Ndo\" = \"Sorry\". Igbo people also say Ndo to someone who is hurt or tired: \"sorry for what happened to you\".",
       "« Ndo » = « Pardon / désolé ». On dit aussi Ndo à quelqu'un qui s'est fait mal ou qui est fatigué.",
       talk=talk('ugo', 'Ndo!', False, 'Ọ dị mma.')),
    mc('ig-l6-q7', "You step on Adaeze's foot. What do you say?", 'Tu marches sur le pied d\'Adaeze. Que dis-tu ?', 'Ndo', 'Ndo',
       ['Ndo', 'Daalụ', 'Biko', 'Nnọọ'], ['Ndo', 'Daalụ', 'Biko', 'Nnọọ'],
       "Ndo = sorry. Daalụ = thank you, biko = please, nnọọ = welcome.", "Ndo = pardon. Daalụ = merci, biko = s'il te plaît, nnọọ = bienvenue."),
    mc('ig-l6-q8', 'Adaeze is thirsty after the walk 💧. What does she ask?', 'Adaeze a soif après la marche 💧. Que demande-t-elle ?',
       'Please give me water', "S'il te plaît, donne-moi de l'eau",
       ['Please give me water', 'Where is the water?', 'Thank you for the water', 'I am going home'],
       ["S'il te plaît, donne-moi de l'eau", "Où est l'eau ?", "Merci pour l'eau", 'Je rentre à la maison'],
       "\"Biko, nye m mmiri\": biko = please, nye = give, m = me, mmiri = water.", "« Biko, nye m mmiri » : biko = s'il te plaît, nye = donne, m = moi, mmiri = eau.",
       talk=talk('ada', 'Biko, nye m mmiri.', False, 'Daalụ!')),
    mc('ig-l6-q9', 'Which word makes a request polite?', 'Quel mot rend une demande polie ?', 'Biko', 'Biko',
       ['Biko', 'Ndo', 'Mba', 'Ee'], ['Biko', 'Ndo', 'Mba', 'Ee'],
       "Biko = please. Ndo = sorry, mba = no, ee = yes.", "Biko = s'il te plaît. Ndo = pardon, mba = non, ee = oui."),
    ty('ig-l6-q10', 'You give Adaeze the water. She thanks you. Thank her back in Igbo too!', "Tu donnes l'eau à Adaeze. Elle te remercie. Remercie-la aussi en igbo !",
       'Daalụ', "Daalụ = thank you.", "Daalụ = merci.", accept=['Dalu']),
    mc('ig-l6-q11', "6 pm 🌇. Ichie Nnamdi, the village elder, greets you. What does he say?", "18 h 🌇. Ichie Nnamdi, l'ancien du village, te salue. Que dit-il ?",
       'Good evening, my child', 'Bonsoir, mon enfant',
       ['Good evening, my child', 'Good morning, my friend', 'Good night, my father', 'Welcome to my house'],
       ['Bonsoir, mon enfant', 'Bonjour, mon ami', 'Bonne nuit, mon père', 'Bienvenue chez moi'],
       "\"Mgbede ọma, nwa m\": mgbede = evening, ọma = good, nwa = child, m = my. Elders often call young people \"nwa m\".",
       "« Mgbede ọma, nwa m » : mgbede = soir, ọma = bon, nwa = enfant, m = mon. Les anciens appellent souvent les jeunes « nwa m ».",
       talk=talk('elder', 'Mgbede ọma, nwa m.', True, 'Ọ dị mma, nwa m.')),
    mc('ig-l6-q12', 'Greet Ichie back: it is evening.', "Réponds à Ichie : c'est le soir.", 'Mgbede ọma', 'Mgbede ọma',
       ['Mgbede ọma', 'Ụtụtụ ọma', 'Ka chi foo', 'Ehihie ọma'], ['Mgbede ọma', 'Ụtụtụ ọma', 'Ka chi foo', 'Ehihie ọma'],
       "Mgbede ọma = good evening.", "Mgbede ọma = bonsoir."),
    mc('ig-l6-q13', 'What does "nwa m" mean?', 'Que veut dire « nwa m » ?', 'My child', 'Mon enfant',
       ['My child', 'My father', 'My friend', 'My house'], ['Mon enfant', 'Mon père', 'Mon ami', 'Ma maison'],
       "Nwa = child, m = my. My father = nna m, my friend = enyi m, my house = ụlọ m.", "Nwa = enfant, m = mon. Mon père = nna m, mon ami = enyi m, ma maison = ụlọ m."),
    mc('ig-l6-q14', 'Ichie asks you something. What?', "Ichie te demande quelque chose. Quoi ?", 'How are you?', 'Comment vas-tu ?',
       ['How are you?', 'Where are you going?', 'What is your name?', 'Are you hungry?'],
       ['Comment vas-tu ?', 'Où vas-tu ?', "Comment t'appelles-tu ?", 'As-tu faim ?'],
       "\"Kedụ ka ị mere?\" = \"How are you?\" (literally: how have you done?).", "« Kedụ ka ị mere ? » = « Comment vas-tu ? » (littéralement : comment as-tu fait ?).",
       talk=talk('elder', 'Kedụ ka ị mere?', False, 'Ọ dị mma!')),
    mc('ig-l6-q15', 'Answer Ichie: "I am fine."', 'Réponds à Ichie : « Je vais bien. »', 'Adị m mma', 'Adị m mma',
       ['Adị m mma', 'Ka ọ dị', 'Ndo', 'Mba'], ['Adị m mma', 'Ka ọ dị', 'Ndo', 'Mba'],
       "Adị m mma = I am fine (adị = am, m = I, mma = good). Ka ọ dị = goodbye.", "Adị m mma = je vais bien. Ka ọ dị = au revoir."),
    mc('ig-l6-q16', "10 pm 🌙. Ugo yawns and goes to bed. What does he say?", '22 h 🌙. Ugo bâille et va se coucher. Que dit-il ?',
       'Good night', 'Bonne nuit', *TIMES,
       "\"Ka chi foo\" = \"Good night\", literally \"until the day breaks\".", "« Ka chi foo » = « Bonne nuit », littéralement « jusqu'à ce que le jour se lève ».",
       talk=talk('ugo', 'Ka chi foo!', True, 'Ka chi foo!')),
    mc('ig-l6-q17', 'Which greeting comes first in the day?', 'Quelle salutation vient en premier dans la journée ?', 'Ụtụtụ ọma', 'Ụtụtụ ọma',
       ['Ụtụtụ ọma', 'Ehihie ọma', 'Mgbede ọma', 'Ka chi foo'], ['Ụtụtụ ọma', 'Ehihie ọma', 'Mgbede ọma', 'Ka chi foo'],
       "The day in order: Ụtụtụ ọma (morning) → Ehihie ọma (afternoon) → Mgbede ọma (evening) → Ka chi foo (night).",
       "La journée dans l'ordre : Ụtụtụ ọma (matin) → Ehihie ọma (après-midi) → Mgbede ọma (soir) → Ka chi foo (nuit)."),
    ty('ig-l6-q18', 'Say good night to Ugo in Igbo.', 'Dis bonne nuit à Ugo en igbo.', 'Ka chi foo',
       "Ka chi foo = good night.", "Ka chi foo = bonne nuit."),
    mc('ig-l6-q19', 'What is "abalị"?', 'Que veut dire « abalị » ?', 'Night', 'Nuit',
       ['Morning', 'Afternoon', 'Evening', 'Night'], ['Matin', 'Après-midi', 'Soir', 'Nuit']),
    mc('ig-l6-q20', "It's 2 pm. Which greeting fits?", "Il est 14 h. Quelle salutation convient ?", 'Ehihie ọma', 'Ehihie ọma',
       ['Ehihie ọma', 'Ụtụtụ ọma', 'Mgbede ọma', 'Ka chi foo'], ['Ehihie ọma', 'Ụtụtụ ọma', 'Mgbede ọma', 'Ka chi foo'],
       "Afternoon = ehihie, so: Ehihie ọma.", "Après-midi = ehihie, donc : Ehihie ọma."),
]

L7 = [
    mc('ig-l7-q1', "Ichie Nnamdi welcomes you to his test. What does he say?", "Ichie Nnamdi t'accueille pour son épreuve. Que dit-il ?",
       'Welcome, my child', 'Bienvenue, mon enfant',
       ['Welcome, my child', 'Good night, my child', 'Thank you, my friend', 'Where is the market?'],
       ['Bienvenue, mon enfant', 'Bonne nuit, mon enfant', 'Merci, mon ami', 'Où est le marché ?'],
       "\"Nnọọ, nwa m\": nnọọ = welcome, nwa m = my child.", "« Nnọọ, nwa m » : nnọọ = bienvenue, nwa m = mon enfant.",
       talk=talk('elder', 'Nnọọ, nwa m.', True, 'Ọ dị mma!')),
    ty('ig-l7-q2', 'Greet Ichie back in Igbo (hello).', 'Salue Ichie en igbo (bonjour).', 'Ndewo',
       "Ndewo = hello (respectful): the right way to greet an elder.", "Ndewo = bonjour (respectueux) : la bonne façon de saluer un ancien."),
    mc('ig-l7-q3', 'Ichie leans on his stick and asks…', 'Ichie s\'appuie sur sa canne et demande…', 'What is your name?', "Comment t'appelles-tu ?",
       ['What is your name?', 'How are you?', 'Where do you live?', 'Are you hungry?'],
       ["Comment t'appelles-tu ?", 'Comment vas-tu ?', 'Où habites-tu ?', 'As-tu faim ?'],
       "\"Kedụ aha gị?\" = \"What is your name?\": aha = name, gị = your.", "« Kedụ aha gị ? » = « Comment t'appelles-tu ? » : aha = nom, gị = ton.",
       talk=talk('elder', 'Kedụ aha gị?', False, 'Ee!')),
    ty('ig-l7-q4', 'Tell Ichie YOUR name: "Aha m bụ …"', 'Dis TON prénom à Ichie : « Aha m bụ … »', 'Aha m bụ …',
       "Aha m bụ … = My name is …", "Aha m bụ … = Je m'appelle …", acceptPrefix='Aha m bụ',
       talk=talk('elder', 'Kedụ aha gị?', False, 'Nnọọ, {name}!')),
    mc('ig-l7-q5', "Ichie's farm is on the right. Show Ugo the way.", 'La ferme d\'Ichie est à droite. Montre le chemin à Ugo.',
       'Go right', 'Va à droite', ['Go right', 'Go left', 'Go straight on', 'Turn back'], ['Va à droite', 'Va à gauche', 'Va tout droit', 'Fais demi-tour'],
       "\"Gaa n'aka nri\" = \"Go right\".", "« Gaa n'aka nri » = « Va à droite ».", place={'kind': 'road', 'line': "Gaa n'aka nri!"}),
    mc('ig-l7-q6', "Help tidy Ichie's veranda. Do what Ugo says.", 'Aide à ranger la véranda d\'Ichie. Fais ce que dit Ugo.',
       'Put the ball in the chest', 'Mets le ballon dans le coffre',
       ['Put the ball on the chair', 'Put the ball under the chair', 'Put the ball beside the chair', 'Put the ball in the chest'],
       ['Mets le ballon sur la chaise', 'Mets le ballon sous la chaise', 'Mets le ballon à côté de la chaise', 'Mets le ballon dans le coffre'],
       "\"N'ime akpati\" = in the chest (ime = inside, akpati = box, chest).", "« N'ime akpati » = dans le coffre (ime = dedans, akpati = boîte, coffre).",
       place={'kind': 'ball', 'line': "Tinye bọọlụ n'ime akpati!"}),
    mc('ig-l7-q7', 'Which word starts with the dotted ọ (the "aw" of "law")?', 'Quel mot commence par le ọ pointé (le « o » ouvert de « port ») ?', 'Ọma', 'Ọma',
       ['Ọma', 'Oche', 'Ụlọ', 'Ike'], ['Ọma', 'Oche', 'Ụlọ', 'Ike'],
       "Ọma (good) starts with the open ọ. Oche (chair) has a plain o, ụlọ (house) starts with ụ (as in book), ike (strength) with i.",
       "Ọma (bon) commence par le ọ ouvert. Oche (chaise) a un o simple, ụlọ (maison) commence par ụ (ou court), ike (force) par i."),
    mc('ig-l7-q8', 'Ichie offers you mmiri. What is it?', "Ichie t'offre du mmiri. Qu'est-ce que c'est ?", 'Water', 'De l\'eau',
       ['Water', 'Food', 'A yam', 'A chair'], ["De l'eau", 'De la nourriture', 'Une igname', 'Une chaise']),
    mc('ig-l7-q9', 'You want to ask Ichie for something. Which word do you start with to be polite?', 'Tu veux demander quelque chose à Ichie. Par quel mot commences-tu pour être poli ?',
       'Biko', 'Biko', ['Biko', 'Mba', 'Ndo', 'Ka ọ dị'], ['Biko', 'Mba', 'Ndo', 'Ka ọ dị'],
       "Biko = please.", "Biko = s'il te plaît."),
    mc('ig-l7-q10', 'Igbo is tonal. "Àkwá" (low then high) means…', "L'igbo est tonal. « Àkwá » (grave puis aigu) veut dire…", 'Egg', 'Œuf',
       ['Egg', 'Crying', 'Bridge', 'Cloth'], ['Œuf', 'Pleurs', 'Pont', 'Tissu'],
       "àkwá = egg, ákwá = crying. Same letters, different tones.", "àkwá = œuf, ákwá = pleurs. Mêmes lettres, tons différents."),
    mc('ig-l7-q11', 'Ugo is lost again on the way to Ichie! What is he asking?', "Ugo s'est encore perdu en allant chez Ichie ! Que demande-t-il ?",
       'Where is the market?', 'Où est le marché ?', ['Where is the market?', 'Where is the school?', 'How are you?', 'What is your name?'],
       ['Où est le marché ?', "Où est l'école ?", 'Comment vas-tu ?', "Comment t'appelles-tu ?"],
       "Ebee = where, ahịa = market, dị = is.", "Ebee = où, ahịa = marché, dị = est.",
       talk=talk('ugo', 'Ebee ka ahịa dị?', False, 'Daalụ!')),
    mc('ig-l7-q12', 'The market is straight ahead. Tell Ugo.', 'Le marché est tout droit. Dis-le à Ugo.', "Gaa n'ihu", "Gaa n'ihu",
       ["Gaa n'ihu", "Gaa n'aka ekpe", 'Tụgharịa azụ', "Gaa n'aka nri"], ["Gaa n'ihu", "Gaa n'aka ekpe", 'Tụgharịa azụ', "Gaa n'aka nri"],
       "Gaa n'ihu = go straight on (ihu = front).", "Gaa n'ihu = va tout droit (ihu = devant)."),
    mc('ig-l7-q13', 'Ichie points with his left hand. Which word is "left"?', 'Ichie montre de la main gauche. Quel mot veut dire « gauche » ?', 'Aka ekpe', 'Aka ekpe',
       ['Aka ekpe', 'Aka nri', 'Ihu', 'Azụ'], ['Aka ekpe', 'Aka nri', 'Ihu', 'Azụ'],
       "Aka ekpe = left, aka nri = right.", "Aka ekpe = gauche, aka nri = droite."),
    mc('ig-l7-q14', 'The sun is going down 🌇. What does Ichie say?', 'Le soleil se couche 🌇. Que dit Ichie ?', 'Good evening', 'Bonsoir', *TIMES,
       "Mgbede ọma = good evening.", "Mgbede ọma = bonsoir.", talk=talk('elder', 'Mgbede ọma!', False, 'Ee!')),
    ty('ig-l7-q15', 'Next morning you visit Ichie again. Greet him for the morning.', 'Le lendemain matin tu rends visite à Ichie. Salue-le pour le matin.', 'Ụtụtụ ọma',
       "Ụtụtụ ọma = good morning.", "Ụtụtụ ọma = bonjour (le matin)."),
    mc('ig-l7-q16', 'Ichie gives you a big yam (ji) to take home. What do you say?', "Ichie te donne une grosse igname (ji) à emporter. Que dis-tu ?", 'Daalụ', 'Daalụ',
       ['Daalụ', 'Ndo', 'Mba', 'Biko'], ['Daalụ', 'Ndo', 'Mba', 'Biko'],
       "Daalụ = thank you. Daalụ nke ukwuu = thank you very much.", "Daalụ = merci. Daalụ nke ukwuu = merci beaucoup."),
    mc('ig-l7-q17', 'What is "ji"?', 'Que veut dire « ji » ?', 'Yam', 'Igname', ['Yam', 'Goat', 'Water', 'Pot'], ['Igname', 'Chèvre', 'Eau', 'Pot'],
       "Ji = yam, the king of crops in Igboland. Ewu = goat, mmiri = water, ite = pot.", "Ji = igname, la reine des cultures en pays igbo. Ewu = chèvre, mmiri = eau, ite = pot."),
    mc('ig-l7-q18', 'Tell Ichie "I am learning Igbo".', 'Dis à Ichie « J\'apprends l\'igbo ».', 'A na m amụ Igbo', 'A na m amụ Igbo',
       ['A na m amụ Igbo', 'A na m asụ Igbo', 'Aha m bụ Igbo', 'Ọ dị mma'], ['A na m amụ Igbo', 'A na m asụ Igbo', 'Aha m bụ Igbo', 'Ọ dị mma'],
       "Amụ = learning. A na m asụ Igbo = I speak Igbo.", "Amụ = apprendre. A na m asụ Igbo = je parle igbo."),
    ty('ig-l7-q19', 'You arrived late to the test. Say sorry to Ichie in Igbo.', 'Tu es arrivé en retard. Dis pardon à Ichie en igbo.', 'Ndo',
       "Ndo = sorry.", "Ndo = pardon."),
    mc('ig-l7-q20', 'You passed! What does Ichie call you now?', "Tu as réussi ! Comment Ichie t'appelle-t-il maintenant ?",
       'You are a child of the village', 'Tu es un enfant du village',
       ['You are a child of the village', 'You are a visitor', 'You are lost', 'You are late'],
       ['Tu es un enfant du village', 'Tu es un visiteur', 'Tu es perdu', 'Tu es en retard'],
       "\"Ị bụ nwa obodo\": ị = you, bụ = are, nwa = child, obodo = village, town. Your new title: Nwa Obodo!",
       "« Ị bụ nwa obodo » : ị = tu, bụ = es, nwa = enfant, obodo = village. Ton nouveau titre : Nwa Obodo !",
       talk=talk('elder', 'Ị bụ nwa obodo!', True, 'Ee! Nwa obodo!')),
]


def lesson(i, num, title, titleFr, ex):
    body = json.dumps({'id': i, 'stageId': 'igbo-stage-1', 'lessonNumber': num, 'type': 'vocabulary', 'title': title,
                       'titleFr': titleFr, 'xpReward': 15, 'exercises': ex}, ensure_ascii=False, indent=2)
    return '\n'.join('  ' + l for l in body.split('\n'))


def main():
    assert len(L6) == 20 and len(L7) == 20
    block = '\n'.join([START,
        '  // Lesson 6: greetings through the day (morning → night), sorry / please, Ichie Nnamdi the elder',
        lesson('ig-lesson-5', 6, 'Ụtụtụ ọma! A day in Ama Obodo', 'Ụtụtụ ọma ! Une journée à Ama Obodo', L6) + ',',
        '  // Lesson 7: the village head\'s test (boss): everything from stage 1; passing gives the title Nwa Obodo',
        lesson('ig-lesson-6', 7, "Ule Ichie: the village head's test", "Ule Ichie : l'épreuve de l'ancien", L7) + ',',
        END])
    s = open(TS, encoding='utf-8', newline='').read()
    if START in s:
        s = s[:s.index(START)] + block + s[s.index(END) + len(END):]
    else:
        anchor = '\n  // NOTE: The complete file would continue with:'
        i = s.rindex('}', 0, s.index(anchor))                 # end of Revision 1
        s = s[:i + 1] + ',\n' + block + s[i + 1:]
    open(TS, 'w', encoding='utf-8', newline='').write(s)
    print('ok')


if __name__ == '__main__':
    main()
