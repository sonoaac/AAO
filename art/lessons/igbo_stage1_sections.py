"""Igbo stage 1 (Village Square / Ama Obodo), the sections after "Greetings & Introductions" (12/09, user: "stage one is
about greeting after all ... say i learn gm but not afternoon"). A stage = a place, split into sections, each with 7
lessons (4 topic lessons, revision chest, a day in the village, a test). Lessons carry {stage: 1, section: n}; the
curriculum builder (src/data/lessons/index.ts) puts them in that section. Written after stage 7, between the markers.

Section 2 "Greetings through the day": morning, afternoon, evening + night, today / tomorrow / yesterday.
Section 3 "Formal and everyday": Kedụ vs Ndewo, greeting elders, greeting a group (nụ / unu), asking after the family.
Village Square has 3 sections (user 12/09: "lets keep it at 3 sections").
Research (12/09): Ụtụtụ ọma / Ehihie ọma / Ka chi foo are taught everywhere; Mgbede ọma is the most disputed (some
say the time-of-day set is modern, older greetings are "Ị bọọla chi?" (did day break well for you), "Daalụ ọrụ"
(well done at work), "Ka chi foo / Ka ọ dị echi" at night), so both are taught. Sources: Harvard ELIAS Igbo unit 3,
ozikoro.com, Omniglot, Guardian NG.
Re-run:  python art/lessons/igbo_stage1_sections.py        Native review needed for every Igbo line."""
import importlib.util, random
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('s7', HERE / 'igbo_stage7.py')
s7 = importlib.util.module_from_spec(spec); spec.loader.exec_module(s7)
s2 = s7.s2
m, ty, talk, obi, TS, renumber, json = s2.m, s2.ty, s2.talk, s2.act, s2.TS, s2.renumber, s2.json
START, END = '  // >>> stage-1 sections (art/lessons/igbo_stage1_sections.py)', '  // <<< stage-1 sections'
AFTER = s7.END

TIMES = (['Good morning', 'Good afternoon', 'Good evening', 'Good night'],
         ['Bonjour (matin)', 'Bon après-midi', 'Bonsoir', 'Bonne nuit'])
DOOR = {'open': ('Close the door', 'Fermer la porte'), 'closed': ('Open the door', 'Ouvrir la porte')}
LAMP = {'on': ('Put out the lantern', 'Éteindre la lanterne'), 'off': ('Light the lantern', 'Allumer la lanterne')}


def room(i, line, thing, door, lamp, ex, exf):
    """Adaeze says `line` in her room; the learner taps the door or the lantern (RoomScene)."""
    d, l = DOOR[door], LAMP[lamp]
    ans = d if thing == 'door' else l
    return m(i, 'Adaeze asks you to do something. Tap it in her room.', 'Adaeze te demande quelque chose. Touche-le dans sa chambre.',
             ans[0], [d[0], l[0]], [d[1], l[1]], ans[1], ex, exf, scene={'start': {'door': door, 'lamp': lamp}, 'line': line})


def when(i, clock, clockf, ans, ex=None, exf=None, **kw):
    """Which time greeting fits?"""
    k = TIMES[0].index(ans)
    return m(i, clock, clockf, ans, *TIMES, TIMES[1][k], ex, exf, **kw)


# ── Section 2, lesson 1: Ụtụtụ, the morning (Ugo) ─────────────────────────────────────────────────────────
A = 'ig-s1b1-'
L1 = [
    m(A+'q1', 'Dawn in Ama Obodo 🐓. Ugo comes out of his house. What does he say?', "L'aube à Ama Obodo 🐓. Ugo sort de chez lui. Que dit-il ?",
      'Good morning! Did you wake up well?', ['Good morning! Did you wake up well?', 'Good night! Sleep well.', 'Good afternoon! Are you hungry?', 'Welcome! Sit down.'],
      ['Bonjour ! Tu as bien dormi ?', 'Bonne nuit ! Dors bien.', 'Bon après-midi ! Tu as faim ?', 'Bienvenue ! Assieds-toi.'],
      ex='"Ụtụtụ ọma" = good morning. "Ị bọọla chi?" = did the day break well for you? (did you wake up well?)',
      exf='« Ụtụtụ ọma » = bonjour (matin). « Ị bọọla chi ? » = le jour s\'est-il bien levé pour toi ? (tu t\'es bien réveillé ?)',
      talk=talk('ugo', 'Ụtụtụ ọma! Ị bọọla chi?', True, 'Ee! Ị bọọla chi?')),
    m(A+'q2', 'What does "Ị bọọla chi?" ask?', 'Que demande « Ị bọọla chi ? » ?', 'Did you wake up well?',
      ['Did you wake up well?', 'Where are you going?', 'Are you hungry?', 'What is your name?'],
      ['Tu t\'es bien réveillé ?', 'Où vas-tu ?', 'Tu as faim ?', 'Comment t\'appelles-tu ?'],
      ex='The old Igbo morning greeting: "chi" = day, dawn, "bọọ" = break (the day breaks). It is older than "Ụtụtụ ọma".',
      exf='La vieille salutation du matin : « chi » = jour, aube, « bọọ » = se lever (le jour se lève). Elle est plus ancienne que « Ụtụtụ ọma ».'),
    m(A+'q3', 'Ugo asks "Ị bọọla chi?". Answer yes, and ask him back.', 'Ugo demande « Ị bọọla chi ? ». Réponds oui et demande-lui aussi.',
      'Ee, ị bọọla chi?', ['Ee, ị bọọla chi?', 'Mba, ka chi foo', 'Ehihie ọma', 'Ka ọ dị echi'],
      ex='"Ee" = yes. In Igbo a greeting goes back to the one who gave it: answer, then ask the same.',
      exf='« Ee » = oui. En igbo une salutation revient à celui qui l\'a donnée : réponds, puis demande pareil.'),
    room(A+'q4', 'Chi abọọla! Meghee ọnụ ụzọ.', 'door', 'closed', 'on',
         '"Chi abọọla" = the day has broken (it is morning). "Meghee ọnụ ụzọ" = open the door.',
         '« Chi abọọla » = le jour s\'est levé (c\'est le matin). « Meghee ọnụ ụzọ » = ouvre la porte.'),
    m(A+'q5', 'In "Ị bọọla chi?", what is "chi"?', 'Dans « Ị bọọla chi ? », que veut dire « chi » ?', 'day, dawn', ['day, dawn', 'water', 'name', 'night'],
      ['jour, aube', 'eau', 'nom', 'nuit'],
      ex='"Chi" here = the day, the dawn. (It is also a person\'s guardian spirit: Chi.)', exf='« Chi » ici = le jour, l\'aube. (C\'est aussi l\'esprit protecteur d\'une personne : Chi.)'),
    room(A+'q6', 'Ọ bụ ụtụtụ. Gbanyụọ ọkụ.', 'lamp', 'open', 'on',
         '"Ọ bụ ụtụtụ" = it is morning: put out the lantern ("gbanyụọ ọkụ").', '« Ọ bụ ụtụtụ » = c\'est le matin : éteins la lanterne (« gbanyụọ ọkụ »).'),
    ty(A+'q7', 'Type "good morning" in Igbo', 'Écris « bonjour (matin) » en igbo', 'Ụtụtụ ọma',
       ex='Ụtụtụ = morning, ọma = good.', exf='Ụtụtụ = matin, ọma = bon.'),
    m(A+'q8', 'What does "Ee" mean?', 'Que veut dire « Ee » ?', 'Yes', ['Yes', 'No', 'Hello', 'Maybe'], ['Oui', 'Non', 'Bonjour', 'Peut-être'],
      ex='"Ee" = yes, "Mba" = no.', exf='« Ee » = oui, « Mba » = non.'),
    m(A+'q9', 'Adaeze passes with her water pot. What does she ask you?', 'Adaeze passe avec sa jarre. Que te demande-t-elle ?',
      'Good morning, my child! Did you sleep well?', ['Good morning, my child! Did you sleep well?', 'Good evening, my child! Go home.', 'Thank you, my child! Sit down.', 'Sorry, my child! Are you sick?'],
      ['Bonjour, mon enfant ! Tu as bien dormi ?', 'Bonsoir, mon enfant ! Rentre.', 'Merci, mon enfant ! Assieds-toi.', 'Pardon, mon enfant ! Tu es malade ?'],
      ex='"Ị rahụrụ ụra nke ọma?" = did you sleep well? ụra = sleep, nke ọma = well.', exf='« Ị rahụrụ ụra nke ọma ? » = tu as bien dormi ? ụra = sommeil, nke ọma = bien.',
      talk=talk('ada', 'Ụtụtụ ọma, nwa m! Ị rahụrụ ụra nke ọma?', True, 'Ọ dị mma!')),
    m(A+'q10', 'What is "ụra"?', 'Que veut dire « ụra » ?', 'sleep', ['sleep', 'food', 'work', 'road'], ['sommeil', 'nourriture', 'travail', 'route'],
      ex='"Ụra" = sleep: "rahụ ụra" = sleep, go to sleep.', exf='« Ụra » = sommeil : « rahụ ụra » = dormir.'),
    m(A+'q11', 'What does "nke ọma" mean?', 'Que veut dire « nke ọma » ?', 'well, in a good way', ['well, in a good way', 'very bad', 'tomorrow', 'quickly'],
      ['bien', 'très mal', 'demain', 'vite'], ex='"Ọma" = good, "nke ọma" = well (the good way).', exf='« Ọma » = bon, « nke ọma » = bien (de la bonne façon).'),
    obi(A+'q12', 'Ụtụtụ ọma! Biko, weta mmiri.', 'water', 'ugo', ['kola', 'sit', 'dance'],
        'Morning: the first job is water. "Weta mmiri" = bring water.', 'Le matin, la première tâche c\'est l\'eau. « Weta mmiri » = apporte de l\'eau.'),
    m(A+'q13', 'You meet Ichie Nnamdi on the path in the morning. Who greets first?', 'Tu croises Ichie Nnamdi le matin. Qui salue en premier ?',
      'You: the younger one greets first', ['You: the younger one greets first', 'Ichie: the elder greets first', 'Nobody greets in the morning', 'Whoever is taller'],
      ['Toi : le plus jeune salue en premier', "Ichie : l'aîné salue en premier", 'Personne ne salue le matin', 'Le plus grand'],
      ex='Igbo custom: the young greet the old first, as a sign of respect.', exf='Coutume igbo : les jeunes saluent les aînés en premier, par respect.'),
    ty(A+'q14', 'Ask Ugo "did you wake up well?" in Igbo', 'Demande à Ugo « tu t\'es bien réveillé ? » en igbo', 'Ị bọọla chi?',
       ex='Ị = you, bọọla = has broken (dawned), chi = day.', exf='Ị = tu, bọọla = s\'est levé, chi = jour.'),
    m(A+'q15', 'Ichie says "Ụtụtụ ọma, nwa m." What do you answer?', 'Ichie dit « Ụtụtụ ọma, nwa m. » Que réponds-tu ?',
      'Ụtụtụ ọma, Nna anyị', ['Ụtụtụ ọma, Nna anyị', 'Ka chi foo, Nna anyị', 'Ehihie ọma, Nna anyị', 'Ka ọ dị echi, Nna anyị'],
      ex='Same time, same greeting, and "Nna anyị" (our father) for an elder.', exf='Même moment, même salutation, et « Nna anyị » (notre père) pour un aîné.',
      talk=talk('elder', 'Ụtụtụ ọma, nwa m.', True, 'Ee, nwa m!')),
    m(A+'q16', 'What is "anwụ"?', 'Que veut dire « anwụ » ?', 'sun', ['sun', 'moon', 'rain', 'star'], ['soleil', 'lune', 'pluie', 'étoile'],
      ex='"Anwụ" = sun: "anwụ na-acha" = the sun is shining.', exf='« Anwụ » = soleil : « anwụ na-acha » = le soleil brille.'),
    obi(A+'q17', 'Nnọọ, nwa m. Nọdụ ala.', 'sit', 'elder', ['stand', 'left', 'dance'],
        'You visit Ichie in the morning: "Nnọọ" = welcome, "nọdụ ala" = sit down.', 'Tu rends visite à Ichie le matin : « Nnọọ » = bienvenue, « nọdụ ala » = assieds-toi.'),
    m(A+'q18', 'What does "Mba" mean?', 'Que veut dire « Mba » ?', 'No', ['No', 'Yes', 'Good', 'Again'], ['Non', 'Oui', 'Bon', 'Encore']),
    when(A+'q19', 'It is 6 am. The rooster crows 🐓. Which greeting fits?', 'Il est 6 h. Le coq chante 🐓. Quelle salutation convient ?', 'Good morning'),
    m(A+'q20', 'Ugo is ready for the day. What does he say?', 'Ugo est prêt pour la journée. Que dit-il ?', "Let's go!",
      ["Let's go!", "Let's sleep!", "Let's eat!", "Let's sit!"], ['Allons-y !', 'Dormons !', 'Mangeons !', 'Asseyons-nous !'],
      ex='"Ka anyị gaa" = let us go: "ka anyị" = let us, "gaa" = go.', exf='« Ka anyị gaa » = allons-y : « ka anyị » = que nous, « gaa » = aller.',
      talk=talk('ugo', 'Ka anyị gaa!', True, 'Ọ dị mma!')),
]

# ── Section 2, lesson 2: Ehihie, the afternoon (Adaeze) ───────────────────────────────────────────────────
B = 'ig-s1b2-'
L2 = [
    when(B+'q1', '1 pm, the sun is high ☀️. Adaeze is back from the farm. What does she say?', '13 h, le soleil est haut ☀️. Adaeze revient de la ferme. Que dit-elle ?',
         'Good afternoon', '"Ehihie ọma" = good afternoon: ehihie = afternoon, midday.', '« Ehihie ọma » = bon après-midi : ehihie = après-midi, midi.',
         talk=talk('ada', 'Ehihie ọma!', True, 'Ehihie ọma!')),
    ty(B+'q2', 'Greet Adaeze back: it is the afternoon.', "Réponds à Adaeze : c'est l'après-midi.", 'Ehihie ọma'),
    m(B+'q3', 'Ugo is working on the farm. What do you say to him?', 'Ugo travaille à la ferme. Que lui dis-tu ?', 'Daalụ ọrụ',
      ['Daalụ ọrụ', 'Ka chi foo', 'Ndo', 'Nọdụ ala'],
      ex='"Daalụ ọrụ" = well done at work (thanks for the work): the old way to greet someone busy in the afternoon.',
      exf='« Daalụ ọrụ » = bon travail (merci pour le travail) : la vieille façon de saluer quelqu\'un qui travaille l\'après-midi.'),
    m(B+'q4', 'What is "ọrụ"?', 'Que veut dire « ọrụ » ?', 'work', ['work', 'farm', 'sun', 'water'], ['travail', 'ferme', 'soleil', 'eau'],
      ex='"Ọrụ" = work, a job.', exf='« Ọrụ » = travail.'),
    m(B+'q5', 'Ugo answers your "Daalụ ọrụ". What does he say?', 'Ugo répond à ton « Daalụ ọrụ ». Que dit-il ?', 'Thank you! Thank you too!',
      ['Thank you! Thank you too!', 'Go away!', 'Good night!', 'I am hungry!'], ['Merci ! Merci à toi aussi !', 'Va-t\'en !', 'Bonne nuit !', "J'ai faim !"],
      ex='"Ị meela" = thank you (you have done well), "gị onwe gị" = you yourself (you too).', exf='« Ị meela » = merci (tu as bien fait), « gị onwe gị » = toi-même (toi aussi).',
      talk=talk('ugo', 'Ị meela! Gị onwe gị!', True, 'Ọ dị mma!')),
    obi(B+'q6', 'Biko, nye m mmiri. Anwụ na-acha.', 'water', 'woman', ['kola', 'yam', 'left'],
        '"Anwụ na-acha" = the sun is shining: Adaeze is thirsty, bring her water.', '« Anwụ na-acha » = le soleil brille : Adaeze a soif, apporte-lui de l\'eau.'),
    m(B+'q7', 'What does "Anwụ na-acha" mean?', 'Que veut dire « Anwụ na-acha » ?', 'The sun is shining', ['The sun is shining', 'The rain is falling', 'The moon is out', 'The fire is out'],
      ['Le soleil brille', 'Il pleut', 'La lune est là', 'Le feu est éteint']),
    obi(B+'q8', 'Biko, nyere m aka.', 'basket', 'woman', ['water', 'sit', 'dance'],
        'Her basket of cassava fell on the way back: "nyere m aka" = help me. Pick it up.', 'Son panier de manioc est tombé : « nyere m aka » = aide-moi. Ramasse-le.'),
    m(B+'q9', 'What does "Ị lọtala?" ask?', 'Que demande « Ị lọtala ? » ?', 'Are you back (home)?',
      ['Are you back (home)?', 'Are you sick?', 'Are you a pupil?', 'Is it raining?'], ['Tu es rentré ?', 'Tu es malade ?', 'Tu es élève ?', 'Il pleut ?'],
      ex='"Ị lọtala?" = you have come back? People greet you like this when you come home from the farm, school or market.',
      exf='« Ị lọtala ? » = tu es revenu ? On te salue ainsi quand tu rentres de la ferme, de l\'école ou du marché.'),
    m(B+'q10', 'Adaeze asks "Ị lọtala?". Answer yes.', 'Adaeze demande « Ị lọtala ? ». Réponds oui.', 'Ee, alọtala m', ['Ee, alọtala m', 'Mba, ka chi foo', 'Ụtụtụ ọma', 'Daalụ ọrụ'],
      ex='"Alọtala m" = I am back: "alọta" = come back, "m" = I.', exf='« Alọtala m » = je suis rentré : « alọta » = revenir, « m » = je.',
      talk=talk('ada', 'Nnọọ! Ị lọtala?', True, 'Nnọọ!')),
    m(B+'q11', 'What is "ehihie"?', 'Que veut dire « ehihie » ?', 'afternoon, midday', ['afternoon, midday', 'morning', 'night', 'tomorrow'],
      ['après-midi, midi', 'matin', 'nuit', 'demain']),
    room(B+'q12', 'Ọ na-ekpo ọkụ. Meghee ọnụ ụzọ.', 'door', 'closed', 'off',
         '"Ọ na-ekpo ọkụ" = it is hot: open the door to let the air in.', '« Ọ na-ekpo ọkụ » = il fait chaud : ouvre la porte pour laisser entrer l\'air.'),
    m(B+'q13', 'What does "Ọ na-ekpo ọkụ" mean?', 'Que veut dire « Ọ na-ekpo ọkụ » ?', 'It is hot', ['It is hot', 'It is cold', 'It is late', 'It is far'],
      ['Il fait chaud', 'Il fait froid', 'Il est tard', "C'est loin"]),
    obi(B+'q14', 'Nọdụ ala n\'ndò.', 'sit', 'ugo', ['stand', 'right', 'water'],
        '"Nọdụ ala" = sit down, "n\'ndò" = in the shade: rest out of the afternoon sun.', '« Nọdụ ala » = assieds-toi, « n\'ndò » = à l\'ombre : repose-toi loin du soleil.'),
    ty(B+'q15', 'Say "well done at work" to Ugo in Igbo', 'Dis « bon travail » à Ugo en igbo', 'Daalụ ọrụ'),
    m(B+'q16', 'What is "nri ehihie"?', 'Que veut dire « nri ehihie » ?', 'lunch', ['lunch', 'breakfast', 'dinner', 'a snack at night'],
      ['déjeuner', 'petit-déjeuner', 'dîner', 'un en-cas la nuit'], ex='"Nri" = food, "ehihie" = afternoon: the afternoon meal.', exf='« Nri » = nourriture, « ehihie » = après-midi : le repas de midi.'),
    obi(B+'q17', 'Biko, nye m ji. Anyị ga-esi nri ehihie.', 'giveyam', 'woman', ['yam', 'kola', 'dance'],
        '"Anyị ga-esi nri ehihie" = we will cook lunch. Bring her the yam.', '« Anyị ga-esi nri ehihie » = nous allons cuisiner le déjeuner. Apporte-lui l\'igname.'),
    when(B+'q18', 'It is 3 pm. Which greeting fits?', 'Il est 15 h. Quelle salutation convient ?', 'Good afternoon'),
    m(B+'q19', 'Which says "thank you, you did well"?', 'Lequel dit « merci, tu as bien fait » ?', 'Ị meela', ['Ị meela', 'Ị lọtala', 'Ị bọọla chi', 'Ka ọ dị echi'],
      ex='"Ị meela" = you have done (well): a warm thank-you.', exf='« Ị meela » = tu as bien fait : un merci chaleureux.'),
    m(B+'q20', 'Adaeze rests after lunch. What does she tell you?', 'Adaeze se repose après le déjeuner. Que te dit-elle ?', 'Thank you! Go and rest.',
      ['Thank you! Go and rest.', 'Get up! Go to the farm.', 'Sorry! You are late.', 'Good morning! Wake up.'],
      ['Merci ! Va te reposer.', 'Lève-toi ! Va à la ferme.', 'Pardon ! Tu es en retard.', 'Bonjour ! Réveille-toi.'],
      ex='"Ị meela" = thank you, "gaa zuru ike" = go and rest.', exf='« Ị meela » = merci, « gaa zuru ike » = va te reposer.',
      talk=talk('ada', 'Ị meela! Gaa zuru ike.', True, 'Daalụ!')),
]

# ── Section 2, lesson 3: Mgbede na abalị, evening and night (Ichie Nnamdi) ───────────────────────────────
C = 'ig-s1b3-'
L3 = [
    when(C+'q1', '6 pm 🌇. Ichie Nnamdi sits in front of his Obi. What does he say?', "18 h 🌇. Ichie Nnamdi est assis devant son Obi. Que dit-il ?",
         'Good evening', '"Mgbede ọma" = good evening: mgbede = evening. Many elders simply ask "Kedụ?" (how are you?) in the evening.',
         '« Mgbede ọma » = bonsoir : mgbede = soir. Beaucoup d\'aînés demandent juste « Kedụ ? » (comment vas-tu ?) le soir.',
         talk=talk('elder', 'Mgbede ọma, nwa m.', True, 'Ee, nwa m!')),
    m(C+'q2', 'Answer Ichie with respect: it is evening.', 'Réponds à Ichie avec respect : c\'est le soir.', 'Mgbede ọma, Nna anyị',
      ['Mgbede ọma, Nna anyị', 'Ụtụtụ ọma, Nna anyị', 'Ehihie ọma, nwa m', 'Ka chi foo, nwa m'],
      ex='"Nna anyị" (our father) for an elder; "nwa m" (my child) is what HE calls you.', exf='« Nna anyị » (notre père) pour un aîné ; « nwa m » (mon enfant), c\'est LUI qui te le dit.'),
    room(C+'q3', 'Chi ejiela. Mụnye ọkụ.', 'lamp', 'open', 'off',
         '"Chi ejiela" = it is getting dark (the day has darkened). "Mụnye ọkụ" = light the lantern.', '« Chi ejiela » = il fait nuit (le jour s\'est assombri). « Mụnye ọkụ » = allume la lanterne.'),
    m(C+'q4', 'What is "mgbede"?', 'Que veut dire « mgbede » ?', 'evening', ['evening', 'morning', 'afternoon', 'yesterday'], ['soir', 'matin', 'après-midi', 'hier']),
    m(C+'q5', 'What is "abalị"?', 'Que veut dire « abalị » ?', 'night', ['night', 'day', 'evening', 'week'], ['nuit', 'jour', 'soir', 'semaine'],
      ex='"Abalị" = night: "n\'abalị" = at night.', exf='« Abalị » = nuit : « n\'abalị » = la nuit.'),
    m(C+'q6', 'Ugo goes home at night. What does he say?', 'Ugo rentre chez lui la nuit. Que dit-il ?', 'Good night! See you tomorrow.',
      ['Good night! See you tomorrow.', 'Good morning! Wake up.', 'Welcome! Come in.', 'Sorry! I am sick.'],
      ['Bonne nuit ! À demain.', 'Bonjour ! Réveille-toi.', 'Bienvenue ! Entre.', 'Pardon ! Je suis malade.'],
      ex='"Ka chi foo" = good night (let the day break), "Ka ọ dị echi" = until tomorrow.', exf='« Ka chi foo » = bonne nuit (que le jour se lève), « Ka ọ dị echi » = à demain.',
      talk=talk('ugo', 'Ka chi foo! Ka ọ dị echi.', True, 'Ka ọ dị echi!')),
    m(C+'q7', 'What does "Ka chi foo" wish you?', 'Que te souhaite « Ka chi foo » ?', 'That the day breaks (good night)',
      ['That the day breaks (good night)', 'A good meal', 'A safe journey to the market', 'A happy birthday'],
      ['Que le jour se lève (bonne nuit)', 'Un bon repas', 'Un bon voyage au marché', 'Un joyeux anniversaire'],
      ex='"Ka" = let, "chi" = day, "foo" = break, dawn: "let the day break" (may you see the morning). "Ka chi bọọ" says the same.',
      exf='« Ka » = que, « chi » = jour, « foo » = se lever : « que le jour se lève » (puisses-tu voir le matin). « Ka chi bọọ » dit la même chose.'),
    ty(C+'q8', 'Say "good night" in Igbo', 'Dis « bonne nuit » en igbo', 'Ka chi foo', accept=['Ka chi bọọ']),
    m(C+'q9', 'Ugo says "Ka chi foo". What do you answer?', 'Ugo dit « Ka chi foo ». Que réponds-tu ?', 'Ka chi foo', ['Ka chi foo', 'Ụtụtụ ọma', 'Ehihie ọma', 'Ị bọọla chi?'],
      ex='Same greeting back. Some answer "Ka emesịa" (see you later).', exf='La même salutation en retour. Certains répondent « Ka emesịa » (à plus tard).'),
    room(C+'q10', 'Abalị agbaala. Mechie ọnụ ụzọ.', 'door', 'open', 'on',
         '"Abalị agbaala" = it is night now. "Mechie ọnụ ụzọ" = close the door.', '« Abalị agbaala » = c\'est la nuit maintenant. « Mechie ọnụ ụzọ » = ferme la porte.'),
    m(C+'q11', 'What does "Ka ọ dị echi" mean?', 'Que veut dire « Ka ọ dị echi » ?', 'See you tomorrow', ['See you tomorrow', 'See you yesterday', 'Come in', 'Sit down'],
      ['À demain', 'À hier', 'Entre', 'Assieds-toi'], ex='"Ka ọ dị" = let it be (until), "echi" = tomorrow.', exf='« Ka ọ dị » = que ce soit (jusqu\'à), « echi » = demain.'),
    obi(C+'q12', 'Bịa gbaa egwu ọnwa!', 'dance', 'obinna', ['sit', 'water', 'kola'],
        'Moonlight play: children dance and sing under the moon ("egwu ọnwa" = moonlight dance).', 'Jeux au clair de lune : les enfants dansent et chantent sous la lune (« egwu ọnwa » = danse de la lune).'),
    m(C+'q13', 'What is "ọnwa"?', 'Que veut dire « ọnwa » ?', 'moon', ['moon', 'sun', 'star', 'sky'], ['lune', 'soleil', 'étoile', 'ciel'],
      ex='"Ọnwa" = moon (also: month).', exf='« Ọnwa » = lune (aussi : mois).'),
    m(C+'q14', 'What does "Rahụ ụra nke ọma" mean?', 'Que veut dire « Rahụ ụra nke ọma » ?', 'Sleep well', ['Sleep well', 'Wake up early', 'Eat well', 'Walk well'],
      ['Dors bien', 'Réveille-toi tôt', 'Mange bien', 'Marche bien'], ex='"Rahụ ụra" = sleep, "nke ọma" = well.', exf='« Rahụ ụra » = dors, « nke ọma » = bien.'),
    m(C+'q15', 'Adaeze puts the children to bed. What does she say?', 'Adaeze couche les enfants. Que dit-elle ?', 'Sleep well, my child.',
      ['Sleep well, my child.', 'Wake up, my child.', 'Go to the market, my child.', 'Bring water, my child.'],
      ['Dors bien, mon enfant.', 'Réveille-toi, mon enfant.', 'Va au marché, mon enfant.', 'Apporte de l\'eau, mon enfant.'],
      talk=talk('ada', 'Rahụ ụra nke ọma, nwa m.', True, 'Ka chi foo!')),
    room(C+'q16', 'Oge ụra eruola. Gbanyụọ ọkụ.', 'lamp', 'closed', 'on',
         '"Oge ụra eruola" = bedtime has come: put out the lantern.', '« Oge ụra eruola » = l\'heure de dormir est arrivée : éteins la lanterne.'),
    when(C+'q17', 'It is 10 pm 🌙. You leave Ugo\'s house. Which fits?', 'Il est 22 h 🌙. Tu quittes la maison d\'Ugo. Laquelle convient ?', 'Good night'),
    m(C+'q18', 'What does "Ka emesịa" mean?', 'Que veut dire « Ka emesịa » ?', 'See you later', ['See you later', 'Good morning', 'Thank you', 'Come here'],
      ['À plus tard', 'Bonjour', 'Merci', 'Viens ici']),
    ty(C+'q19', 'Type "see you tomorrow" in Igbo', 'Écris « à demain » en igbo', 'Ka ọ dị echi'),
    m(C+'q20', 'Ichie stands up to go inside. What does he tell you?', "Ichie se lève pour rentrer. Que te dit-il ?", 'Good night, my child. Go well.',
      ['Good night, my child. Go well.', 'Good morning, my child. Sit down.', 'Bring the kola, my child.', 'Go to school, my child.'],
      ['Bonne nuit, mon enfant. Va bien.', 'Bonjour, mon enfant. Assieds-toi.', 'Apporte la kola, mon enfant.', 'Va à l\'école, mon enfant.'],
      ex='"Ka chi foo" = good night, "gaa nke ọma" = go well (safe journey).', exf='« Ka chi foo » = bonne nuit, « gaa nke ọma » = va bien (bon retour).',
      talk=talk('elder', 'Ka chi foo, nwa m. Gaa nke ọma.', True, 'Ka chi foo!')),
]

# ── Section 2, lesson 4: Taa, echi, ụnyaahụ: today, tomorrow, yesterday (Obinna) ─────────────────────────
D = 'ig-s1b4-'
L4 = [
    m(D+'q1', 'Obinna runs up to you. What does he say?', 'Obinna court vers toi. Que dit-il ?', 'Today we dance at the square!',
      ['Today we dance at the square!', 'Yesterday we slept all day!', 'Tomorrow is the test!', 'Now I am going home!'],
      ['Aujourd\'hui on danse sur la place !', 'Hier on a dormi toute la journée !', "Demain c'est l'examen !", 'Maintenant je rentre !'],
      ex='"Taa" = today, "anyị ga-agba egwu" = we will dance, "n\'ama" = at the square.', exf='« Taa » = aujourd\'hui, « anyị ga-agba egwu » = nous allons danser, « n\'ama » = sur la place.',
      talk=talk('obinna', 'Taa, anyị ga-agba egwu n\'ama!', True, 'Ọ dị mma!')),
    m(D+'q2', 'What is "taa"?', 'Que veut dire « taa » ?', 'today', ['today', 'tomorrow', 'yesterday', 'now'], ['aujourd\'hui', 'demain', 'hier', 'maintenant']),
    m(D+'q3', 'What is "echi"?', 'Que veut dire « echi » ?', 'tomorrow', ['tomorrow', 'today', 'yesterday', 'evening'], ['demain', 'aujourd\'hui', 'hier', 'soir']),
    m(D+'q4', 'What is "ụnyaahụ"?', 'Que veut dire « ụnyaahụ » ?', 'yesterday', ['yesterday', 'tomorrow', 'today', 'night'], ['hier', 'demain', 'aujourd\'hui', 'nuit']),
    obi(D+'q5', 'Bịa ugbu a!', 'come', 'obinna', ['sit', 'left', 'water'],
        '"Ugbu a" = now: come here now!', '« Ugbu a » = maintenant : viens ici maintenant !'),
    m(D+'q6', 'What does "ugbu a" mean?', 'Que veut dire « ugbu a » ?', 'now', ['now', 'later', 'never', 'tomorrow'], ['maintenant', 'plus tard', 'jamais', 'demain']),
    ty(D+'q7', 'Type "today" in Igbo', 'Écris « aujourd\'hui » en igbo', 'taa'),
    obi(D+'q8', 'Gbaa egwu ugbu a!', 'dance', 'obinna', ['come', 'sit', 'right'],
        '"Gbaa egwu" = dance, "ugbu a" = now.', '« Gbaa egwu » = danse, « ugbu a » = maintenant.'),
    m(D+'q9', 'Obinna says "Ka ọ dị echi". When will you see him?', 'Obinna dit « Ka ọ dị echi ». Quand vas-tu le revoir ?', 'Tomorrow',
      ['Tomorrow', 'Yesterday', 'Today', 'Never'], ['Demain', 'Hier', "Aujourd'hui", 'Jamais']),
    m(D+'q10', 'What is "ụbọchị"?', 'Que veut dire « ụbọchị » ?', 'day', ['day', 'night', 'hour', 'year'], ['jour', 'nuit', 'heure', 'année'],
      ex='"Ụbọchị" = a day (one whole day). "Ụbọchị ọma" = a good day.', exf='« Ụbọchị » = un jour (une journée). « Ụbọchị ọma » = une bonne journée.'),
    m(D+'q11', 'Ugo talks about the festival. When was it?', 'Ugo parle de la fête. C\'était quand ?', 'Yesterday',
      ['Yesterday', 'Tomorrow', 'Today', 'Now'], ['Hier', 'Demain', "Aujourd'hui", 'Maintenant'],
      ex='"Ụnyaahụ" = yesterday, "anyị gbara egwu" = we danced.', exf='« Ụnyaahụ » = hier, « anyị gbara egwu » = nous avons dansé.',
      talk=talk('ugo', 'Ụnyaahụ, anyị gbara egwu!', True, 'Ee!')),
    m(D+'q12', 'What does "oge" mean?', 'Que veut dire « oge » ?', 'time', ['time', 'tree', 'song', 'friend'], ['temps, heure', 'arbre', 'chanson', 'ami'],
      ex='"Oge" = time: "oge ụra" = bedtime, "oge nri" = mealtime.', exf='« Oge » = temps, moment : « oge ụra » = l\'heure du coucher, « oge nri » = l\'heure du repas.'),
    obi(D+'q13', 'Nọdụ ala. Oge nri eruola.', 'sit', 'woman', ['dance', 'left', 'stand'],
        '"Oge nri eruola" = mealtime has come: sit down.', '« Oge nri eruola » = l\'heure du repas est arrivée : assieds-toi.'),
    ty(D+'q14', 'Type "tomorrow" in Igbo', 'Écris « demain » en igbo', 'echi'),
    m(D+'q15', 'Put them in order: which comes first?', 'Dans l\'ordre : lequel vient en premier ?', 'ụnyaahụ', ['ụnyaahụ', 'taa', 'echi', 'ugbu a'],
      ex='Ụnyaahụ (yesterday) → taa (today) → echi (tomorrow).', exf='Ụnyaahụ (hier) → taa (aujourd\'hui) → echi (demain).'),
    obi(D+'q16', 'Gaa n\'aka nri ugbu a!', 'right', 'obinna', ['left', 'come', 'sit'],
        '"Gaa n\'aka nri" = go right, "ugbu a" = now.', '« Gaa n\'aka nri » = va à droite, « ugbu a » = maintenant.'),
    m(D+'q17', 'What does "Ụbọchị ọma!" wish you?', 'Que te souhaite « Ụbọchị ọma ! » ?', 'A good day', ['A good day', 'A good night', 'A good meal', 'A good trip'],
      ['Une bonne journée', 'Une bonne nuit', 'Un bon repas', 'Un bon voyage']),
    m(D+'q18', 'Obinna asks "Ị ga-abịa echi?". What is he asking?', 'Obinna demande « Ị ga-abịa echi ? ». Que demande-t-il ?', 'Will you come tomorrow?',
      ['Will you come tomorrow?', 'Did you come yesterday?', 'Are you here now?', 'Are you sleeping?'],
      ['Tu viendras demain ?', 'Tu es venu hier ?', 'Tu es là maintenant ?', 'Tu dors ?'],
      ex='"Ị ga-abịa" = you will come, "echi" = tomorrow.', exf='« Ị ga-abịa » = tu viendras, « echi » = demain.'),
    m(D+'q19', 'Answer Obinna: "Yes, I will come."', 'Réponds à Obinna : « Oui, je viendrai. »', 'Ee, aga m abịa', ['Ee, aga m abịa', 'Mba, ka chi foo', 'Ehihie ọma', 'Ị lọtala?'],
      ex='"Aga m abịa" = I will come.', exf='« Aga m abịa » = je viendrai.'),
    m(D+'q20', 'Obinna waves goodbye. What does he say?', 'Obinna te dit au revoir. Que dit-il ?', 'See you tomorrow! Have a good day!',
      ['See you tomorrow! Have a good day!', 'See you yesterday! Good night!', 'Come now! Sit down!', 'Thank you! Sorry!'],
      ['À demain ! Bonne journée !', 'À hier ! Bonne nuit !', 'Viens maintenant ! Assieds-toi !', 'Merci ! Pardon !'],
      talk=talk('obinna', 'Ka ọ dị echi! Ụbọchị ọma!', True, 'Ka ọ dị echi!')),
]

# ── Section 2, lesson 6: Otu ụbọchị n'Ama Obodo, a day of greetings (Ugo) ────────────────────────────────
F = 'ig-s1b6-'
L6 = [
    room(F+'q1', 'Chi abọọla! Meghee ọnụ ụzọ.', 'door', 'closed', 'on',
         'The day starts: "chi abọọla" = day has broken. Open the door.', 'La journée commence : « chi abọọla » = le jour s\'est levé. Ouvre la porte.'),
    m(F+'q2', 'Ugo is at your door at dawn. Greet him the old way.', 'Ugo est à ta porte à l\'aube. Salue-le à l\'ancienne.', 'Ị bọọla chi?',
      ['Ị bọọla chi?', 'Ka chi foo', 'Daalụ ọrụ', 'Ka ọ dị echi'], talk=talk('ugo', 'Ụtụtụ ọma!', True, 'Ee, ị bọọla chi?')),
    room(F+'q3', 'Ọ bụ ụtụtụ. Gbanyụọ ọkụ.', 'lamp', 'open', 'on',
         'Morning light: put out the lantern.', 'La lumière du matin : éteins la lanterne.'),
    obi(F+'q4', 'Weta mmiri, nwa m.', 'water', 'elder', ['kola', 'dance', 'left'],
        'Morning water for Ichie: "weta" = bring.', 'L\'eau du matin pour Ichie : « weta » = apporte.'),
    m(F+'q5', 'Ichie drinks and thanks you. What does he say?', 'Ichie boit et te remercie. Que dit-il ?', 'Thank you, my child. You did well.',
      ['Thank you, my child. You did well.', 'Go away, my child.', 'Good night, my child.', 'Sorry, my child.'],
      ['Merci, mon enfant. Tu as bien fait.', 'Va-t\'en, mon enfant.', 'Bonne nuit, mon enfant.', 'Pardon, mon enfant.'],
      talk=talk('elder', 'Daalụ, nwa m. Ị meela.', True, 'Ọ dị mma!')),
    when(F+'q6', 'Noon. You pass the farm where Adaeze works. Which time greeting fits?', 'Midi. Tu passes devant la ferme où travaille Adaeze. Quelle salutation convient ?', 'Good afternoon'),
    m(F+'q7', 'Adaeze is hoeing in the sun. What else do you tell her?', 'Adaeze bine au soleil. Que lui dis-tu aussi ?', 'Daalụ ọrụ',
      ['Daalụ ọrụ', 'Ka chi foo', 'Rahụ ụra', 'Ị bọọla chi?'], ex='Someone working: "Daalụ ọrụ" (well done at work).', exf='Quelqu\'un qui travaille : « Daalụ ọrụ » (bon travail).'),
    obi(F+'q8', 'Biko, nyere m aka.', 'basket', 'woman', ['sit', 'kola', 'right'],
        'Help Adaeze carry her basket home.', 'Aide Adaeze à porter son panier.'),
    m(F+'q9', 'You get home in the afternoon. Your neighbour greets you. What does she ask?', "Tu rentres l'après-midi. Ta voisine te salue. Que demande-t-elle ?",
      'Are you back (home)?', ['Are you back (home)?', 'Did you wake up well?', 'Will you come tomorrow?', 'Are you sleeping?'],
      ['Tu es rentré ?', 'Tu t\'es bien réveillé ?', 'Tu viendras demain ?', 'Tu dors ?'], talk=talk('ada', 'Ị lọtala?', True, 'Nnọọ!')),
    ty(F+'q10', 'Answer her: "Yes, I am back."', 'Réponds-lui : « Oui, je suis rentré. »', 'Ee, alọtala m', accept=['Alọtala m']),
    obi(F+'q11', 'Nọdụ ala, zuru ike.', 'sit', 'ugo', ['dance', 'water', 'left'],
        '"Zuru ike" = rest: sit down and rest after the hot afternoon.', '« Zuru ike » = repose-toi : assieds-toi après l\'après-midi chaud.'),
    when(F+'q12', 'The sun goes down 🌇. Ichie comes out of his Obi. Which time greeting fits?', 'Le soleil se couche 🌇. Ichie sort de son Obi. Quelle salutation convient ?', 'Good evening'),
    room(F+'q13', 'Chi ejiela. Mụnye ọkụ.', 'lamp', 'open', 'off',
         'Dusk: "chi ejiela" = it is getting dark. Light the lantern.', 'Crépuscule : « chi ejiela » = il fait sombre. Allume la lanterne.'),
    obi(F+'q14', 'Bịa gbaa egwu ọnwa!', 'dance', 'obinna', ['sit', 'kola', 'water'],
        'The moon is out: Obinna calls everyone to the moonlight dance.', 'La lune est là : Obinna appelle tout le monde à la danse au clair de lune.'),
    m(F+'q15', 'Which word is "moon"?', 'Quel mot veut dire « lune » ?', 'ọnwa', ['ọnwa', 'anwụ', 'mmiri', 'ọkụ'],
      ex='Ọnwa = moon, anwụ = sun, mmiri = water (and rain), ọkụ = fire, light.', exf='Ọnwa = lune, anwụ = soleil, mmiri = eau (et pluie), ọkụ = feu, lumière.'),
    m(F+'q16', 'Obinna has to go home. What does he say?', 'Obinna doit rentrer. Que dit-il ?', 'See you tomorrow!',
      ['See you tomorrow!', 'See you yesterday!', 'Good morning!', 'Well done at work!'], ['À demain !', 'À hier !', 'Bonjour !', 'Bon travail !'],
      talk=talk('obinna', 'Ka ọ dị echi!', True, 'Ka ọ dị echi!')),
    room(F+'q17', 'Abalị agbaala. Mechie ọnụ ụzọ.', 'door', 'open', 'on',
         'Night: close the door.', 'La nuit : ferme la porte.'),
    m(F+'q18', 'Adaeze says good night to you. What do you answer?', 'Adaeze te dit bonne nuit. Que réponds-tu ?', 'Ka chi foo',
      ['Ka chi foo', 'Ụtụtụ ọma', 'Ehihie ọma', 'Daalụ ọrụ'], talk=talk('ada', 'Ka chi foo, nwa m.', True, 'Rahụ ụra nke ọma!')),
    room(F+'q19', 'Oge ụra eruola. Gbanyụọ ọkụ.', 'lamp', 'closed', 'on',
         'Bedtime: put out the lantern.', "L'heure du coucher : éteins la lanterne."),
    m(F+'q20', 'Put the day in order. Which greeting comes LAST?', 'Mets la journée dans l\'ordre. Quelle salutation vient en DERNIER ?', 'Ka chi foo',
      ['Ka chi foo', 'Ụtụtụ ọma', 'Ehihie ọma', 'Mgbede ọma'],
      ex='Ụtụtụ ọma (morning) → Ehihie ọma (afternoon) → Mgbede ọma (evening) → Ka chi foo (night).',
      exf='Ụtụtụ ọma (matin) → Ehihie ọma (après-midi) → Mgbede ọma (soir) → Ka chi foo (nuit).'),
]

rng = random.Random(1209)
plain = lambda L: [e for e in L if 'talk' not in e and 'act' not in e and 'scene' not in e]
story = lambda L: [e for e in L if 'act' in e or 'scene' in e]
# Lesson 5: revision chest (4 plain + 1 scene from each topic lesson)
R = renumber(sum((rng.sample(plain(L), 4) + rng.sample(story(L), 1) for L in (L1, L2, L3, L4)), []), 'ig-s1br-q')
rng.shuffle(R)
# Lesson 7: Ichie's greetings test: he opens, 17 from the section, he closes
mix = sum((rng.sample(plain(L), 4) for L in (L1, L2, L3, L4)), []) + rng.sample(story(L6), 1)
rng.shuffle(mix)
BOSS = [
    m('ig-s1bf-q1', 'Ichie Nnamdi tests your greetings, from dawn to night. He starts.', 'Ichie Nnamdi teste tes salutations, de l\'aube à la nuit. Il commence.',
      'Did you wake up well, my child?', ['Did you wake up well, my child?', 'Good night, my child.', 'Well done at work, my child.', 'Are you back, my child?'],
      ['Tu t\'es bien réveillé, mon enfant ?', 'Bonne nuit, mon enfant.', 'Bon travail, mon enfant.', 'Tu es rentré, mon enfant ?'],
      talk=talk('elder', 'Ị bọọla chi, nwa m?', True, 'Ọ dị mma!')),
    *renumber(mix, 'ig-s1bf-m'),
    when('ig-s1bf-q19', 'Last one: it is midnight. Which greeting fits?', 'Dernière : il est minuit. Quelle salutation convient ?', 'Good night'),
    m('ig-s1bf-q20', 'You greeted at every hour of the day. What does Ichie say?', 'Tu as salué à chaque heure du jour. Que dit Ichie ?',
      'Well done! You know how to greet.', ['Well done! You know how to greet.', 'Go back to the morning!', 'You forgot the night!', 'Try again tomorrow!'],
      ['Bravo ! Tu sais saluer.', 'Retourne au matin !', 'Tu as oublié la nuit !', 'Réessaie demain !'],
      ex='"Ị meela" = well done, "ị maara ekele" = you know greeting ("ekele" = greeting).', exf='« Ị meela » = bravo, « ị maara ekele » = tu sais saluer (« ekele » = salutation).',
      talk=talk('elder', 'Ị meela! Ị maara ekele.', True, 'Daalụ, Nna anyị!')),
]


# ══ Section 3 "Formal and everyday": Kedụ vs Ndewo, elders, groups (nụ / unu), asking after the family ═══════
# Research (12/09): Kedụ is the everyday greeting with friends and age-mates, Ndewo the respectful one (elders,
# strangers, formal); the young greet first; "nụ" after a greeting = to many people ("Ndewo nụ", "Daalụ nụ").

# ── Section 3, lesson 1: Kedụ na Ndewo, everyday and polite (Ugo) ─────────────────────────────────────────
G = 'ig-s1c1-'
S3L1 = [
    m(G+'q1', 'Ugo, your friend, runs up to you. What does he say?', 'Ugo, ton ami, court vers toi. Que dit-il ?', 'Hey! How are you?',
      ['Hey! How are you?', 'Good night!', 'Welcome, my child!', 'Sorry!'], ['Salut ! Ça va ?', 'Bonne nuit !', 'Bienvenue, mon enfant !', 'Pardon !'],
      ex='"Kedụ?" = how are you? The everyday greeting between friends and people of the same age.',
      exf='« Kedụ ? » = ça va ? La salutation de tous les jours entre amis et gens du même âge.',
      talk=talk('ugo', 'Kedụ!', True, 'Ọ dị mma!')),
    m(G+'q2', 'Answer Ugo: "I am fine."', 'Réponds à Ugo : « Je vais bien. »', 'Adị m mma', ['Adị m mma', 'Ka chi foo', 'Daalụ ọrụ', 'Nnọọ'],
      ex='"Adị m mma" = I am fine. Short and friendly: "Ọ dị mma" (it is fine).', exf='« Adị m mma » = je vais bien. Court et amical : « Ọ dị mma » (ça va).'),
    m(G+'q3', 'Who do you greet with "Kedụ"?', 'Qui salues-tu avec « Kedụ » ?', 'A friend your age', ['A friend your age', 'The village elder', 'The king', 'A stranger in a suit'],
      ['Un ami de ton âge', "L'ancien du village", 'Le roi', 'Un inconnu en costume'],
      ex='"Kedụ" is casual. For elders and strangers say "Ndewo" (respectful).', exf='« Kedụ » est familier. Pour les aînés et les inconnus, dis « Ndewo » (respectueux).'),
    m(G+'q4', 'Who do you greet with "Ndewo"?', 'Qui salues-tu avec « Ndewo » ?', 'An elder or a stranger', ['An elder or a stranger', 'Only your little brother', 'Only animals', 'Nobody, it is rude'],
      ['Un aîné ou un inconnu', 'Seulement ton petit frère', 'Seulement les animaux', "Personne, c'est impoli"],
      ex='"Ndewo" = hello, the respectful greeting: safe with anyone, best with elders.', exf='« Ndewo » = bonjour, la salutation respectueuse : bonne avec tout le monde, surtout les aînés.'),
    obi(G+'q5', 'Kedụ! Bịa ebe a.', 'come', 'ugo', ['sit', 'kola', 'left'],
        'Ugo calls you over, friend to friend: "Bịa ebe a" = come here.', 'Ugo t\'appelle, entre amis : « Bịa ebe a » = viens ici.'),
    m(G+'q6', 'What does "Kedụ ka ị mere?" ask?', 'Que demande « Kedụ ka ị mere ? » ?', 'How are you doing?', ['How are you doing?', 'Where do you live?', 'What is your name?', 'Are you hungry?'],
      ['Comment vas-tu ?', 'Où habites-tu ?', "Comment t'appelles-tu ?", 'As-tu faim ?'],
      ex='The long form of "Kedụ": "kedụ ka" = how, "ị mere" = you are doing.', exf='La forme longue de « Kedụ » : « kedụ ka » = comment, « ị mere » = tu vas.'),
    m(G+'q7', 'A man you do not know asks you the way. How do you greet him first?', 'Un homme que tu ne connais pas te demande le chemin. Comment le salues-tu ?',
      'Ndewo', ['Ndewo', 'Kedụ!', 'Ka chi foo', 'Gaa!'], ex='A stranger gets the respectful "Ndewo".', exf='Un inconnu reçoit le respectueux « Ndewo ».'),
    ty(G+'q8', 'Greet your friend the everyday way, in Igbo', 'Salue ton ami de façon familière, en igbo', 'Kedụ', accept=['Kedu']),
    m(G+'q9', 'Ugo is tired after football. What does he answer your "Kedụ"?', 'Ugo est fatigué après le foot. Que répond-il à ton « Kedụ » ?', 'I am tired, but fine.',
      ['I am tired, but fine.', 'I am the king.', 'Good morning, my child.', 'Close the door.'], ['Je suis fatigué, mais ça va.', 'Je suis le roi.', 'Bonjour, mon enfant.', 'Ferme la porte.'],
      ex='"Ike gwụrụ m" = I am tired (strength has finished for me), "mana" = but, "ọ dị mma" = it is fine.',
      exf='« Ike gwụrụ m » = je suis fatigué (la force m\'a quitté), « mana » = mais, « ọ dị mma » = ça va.',
      talk=talk('ugo', 'Ike gwụrụ m, mana ọ dị mma.', False, 'Ọ dị mma!')),
    m(G+'q10', 'What does "mana" mean?', 'Que veut dire « mana » ?', 'but', ['but', 'and', 'because', 'never'], ['mais', 'et', 'parce que', 'jamais']),
    obi(G+'q11', 'Nọdụ ala, zuru ike.', 'sit', 'ugo', ['dance', 'right', 'stand'],
        'Ugo says: sit down and rest ("zuru ike").', 'Ugo dit : assieds-toi et repose-toi (« zuru ike »).'),
    m(G+'q12', 'Adaeze (older than you) comes by. Which greeting is right?', 'Adaeze (plus âgée que toi) passe. Quelle salutation convient ?', 'Ndewo, Adaeze',
      ['Ndewo, Adaeze', 'Kedụ, nwa m', 'Gaa!', 'Ka chi foo'],
      ex='Older than you, so "Ndewo". "Nwa m" (my child) is only what an older person says to you.', exf='Plus âgée que toi, donc « Ndewo ». « Nwa m » (mon enfant), seul un aîné te le dit.'),
    m(G+'q13', 'Adaeze answers you. What does she say?', 'Adaeze te répond. Que dit-elle ?', 'Hello, my child. How are you?',
      ['Hello, my child. How are you?', 'Go away, my child.', 'Good night, everyone.', 'Bring the yam.'], ['Bonjour, mon enfant. Comment vas-tu ?', 'Va-t\'en, mon enfant.', 'Bonne nuit, tout le monde.', "Apporte l'igname."],
      talk=talk('ada', 'Ndewo, nwa m. Kedụ ka ị mere?', True, 'Ọ dị mma!')),
    ty(G+'q14', 'Say "I am fine" in Igbo', 'Dis « je vais bien » en igbo', 'Adị m mma'),
    m(G+'q15', 'Which one is casual (for friends)?', 'Laquelle est familière (entre amis) ?', 'Kedụ!', ['Kedụ!', 'Ndewo, Nna anyị', 'Nnọọ, nwa m', 'Ndewo nụ'],
      ex='"Kedụ!" alone is casual. "Nna anyị" (our father) shows respect.', exf='« Kedụ ! » seul est familier. « Nna anyị » (notre père) montre du respect.'),
    obi(G+'q16', 'Biko, nye m mmiri.', 'water', 'woman', ['yam', 'kola', 'dance'],
        'Adaeze asks politely ("biko" = please): bring her water.', 'Adaeze demande poliment (« biko » = s\'il te plaît) : apporte-lui de l\'eau.'),
    m(G+'q17', 'What does "Ike gwụrụ m" mean?', 'Que veut dire « Ike gwụrụ m » ?', 'I am tired', ['I am tired', 'I am strong', 'I am hungry', 'I am late'],
      ['Je suis fatigué', 'Je suis fort', "J'ai faim", 'Je suis en retard']),
    m(G+'q18', 'Your friend says "Kedụ?". Which answer is natural?', 'Ton ami dit « Kedụ ? ». Quelle réponse est naturelle ?', 'Ọ dị mma. Kedụ?',
      ['Ọ dị mma. Kedụ?', 'Ka chi foo, Nna anyị', 'Nnọọ, nwa m', 'Ehihie ọma, Ichie'],
      ex='Answer, then ask back: "Ọ dị mma. Kedụ?" (fine, and you?).', exf='Réponds, puis demande en retour : « Ọ dị mma. Kedụ ? » (ça va, et toi ?).'),
    m(G+'q19', 'Is "Ndewo" ever wrong with a friend?', 'Est-ce que « Ndewo » est faux avec un ami ?', 'No, it is just more polite',
      ['No, it is just more polite', 'Yes, it is an insult', 'Yes, it means goodbye', 'Yes, it is only for animals'],
      ['Non, c\'est juste plus poli', "Oui, c'est une insulte", 'Oui, ça veut dire au revoir', "Oui, c'est pour les animaux"],
      ex='"Ndewo" works with everyone; "Kedụ" is the relaxed one for friends.', exf='« Ndewo » marche avec tout le monde ; « Kedụ » est la version détendue entre amis.'),
    m(G+'q20', 'Ugo has to go. What does he say?', 'Ugo doit partir. Que dit-il ?', 'See you later!', ['See you later!', 'Good morning!', 'Welcome!', 'Sit down!'],
      ['À plus tard !', 'Bonjour !', 'Bienvenue !', 'Assieds-toi !'], talk=talk('ugo', 'Ka emesịa!', True, 'Ka emesịa!')),
]

# ── Section 3, lesson 2: Nna anyị, Nne anyị: greeting elders (Ichie Nnamdi) ───────────────────────────────
H = 'ig-s1c2-'
S3L2 = [
    obi(H+'q1', 'Ichie na-abịa! Bilie.', 'stand', 'woman', ['sit', 'dance', 'left'],
        'An elder arrives: the young stand up to greet him. "Bilie" = stand up.', 'Un aîné arrive : les jeunes se lèvent pour le saluer. « Bilie » = lève-toi.', seated=True),
    m(H+'q2', 'Ichie Nnamdi stands in front of you. Greet him.', 'Ichie Nnamdi est devant toi. Salue-le.', 'Ndewo, Nna anyị',
      ['Ndewo, Nna anyị', 'Kedụ!', 'Ndewo, nwa m', 'Ka emesịa'],
      ex='"Nna anyị" = our father: how the young address an old man.', exf='« Nna anyị » = notre père : ainsi les jeunes s\'adressent à un homme âgé.'),
    m(H+'q3', 'What does "Nna anyị" mean?', 'Que veut dire « Nna anyị » ?', 'our father', ['our father', 'my friend', 'my child', 'our king'], ['notre père', 'mon ami', 'mon enfant', 'notre roi']),
    m(H+'q4', 'And an old woman? Greet Nne Ụzọ.', 'Et une vieille dame ? Salue Nne Ụzọ.', 'Ndewo, Nne anyị', ['Ndewo, Nne anyị', 'Ndewo, Nna anyị', 'Kedụ, nwa m', 'Gaa!'],
      ex='"Nne anyị" = our mother, for an older woman.', exf='« Nne anyị » = notre mère, pour une femme âgée.'),
    m(H+'q5', 'Ichie answers you. What does he say?', 'Ichie te répond. Que dit-il ?', 'Hello, my child. Welcome.',
      ['Hello, my child. Welcome.', 'Hello, our father.', 'Go home now.', 'I am tired.'], ['Bonjour, mon enfant. Bienvenue.', 'Bonjour, notre père.', 'Rentre maintenant.', 'Je suis fatigué.'],
      talk=talk('elder', 'Ndewo, nwa m. Nnọọ.', True, 'Ọ dị mma!')),
    m(H+'q6', 'Who greets first when you meet an elder?', 'Qui salue en premier quand tu croises un aîné ?', 'You, the younger one', ['You, the younger one', 'The elder', 'The one who is walking faster', 'It does not matter'],
      ['Toi, le plus jeune', "L'aîné", 'Celui qui marche le plus vite', 'Peu importe']),
    obi(H+'q7', 'Weta mmiri maka Ichie.', 'water', 'woman', ['kola', 'dance', 'right'],
        'A visitor gets water first: "maka Ichie" = for Ichie.', 'Un visiteur reçoit d\'abord de l\'eau : « maka Ichie » = pour Ichie.'),
    m(H+'q8', 'What does "maka" mean here?', 'Que veut dire « maka » ici ?', 'for', ['for', 'with', 'under', 'without'], ['pour', 'avec', 'sous', 'sans']),
    obi(H+'q9', 'Nwa m, weta ọjị.', 'kola', 'elder', ['water', 'sit', 'dance'],
        'The elder asks for kola: the kola nut is how an Igbo host honours a guest.', "L'aîné demande la kola : la noix de kola, c'est ainsi qu'un hôte igbo honore un invité."),
    m(H+'q10', 'What is "Ichie"?', 'Que veut dire « Ichie » ?', 'a titled elder', ['a titled elder', 'a little child', 'a market woman', 'a dancer'],
      ['un aîné titré', 'un petit enfant', 'une marchande', 'un danseur'],
      ex='"Ichie" = an elder who holds a title. You greet him by his title: "Ndewo, Ichie".', exf='« Ichie » = un aîné qui porte un titre. On le salue par son titre : « Ndewo, Ichie ».'),
    ty(H+'q11', 'Greet Ichie by his title in Igbo ("Hello, Ichie")', 'Salue Ichie par son titre en igbo (« Bonjour, Ichie »)', 'Ndewo, Ichie', accept=['Ndewo Ichie']),
    obi(H+'q12', 'Nọdụ ala, nwa m.', 'sit', 'elder', ['stand', 'left', 'come'],
        'You sit only when the elder tells you to: "nọdụ ala" = sit down.', "Tu t'assieds seulement quand l'aîné te le dit : « nọdụ ala » = assieds-toi."),
    m(H+'q13', 'Ichie gives you something. How do you take it?', "Ichie te donne quelque chose. Comment le prends-tu ?", 'With both hands, or the right hand',
      ['With both hands, or the right hand', 'With the left hand only', 'With your foot', 'You throw it back'],
      ['Des deux mains, ou de la main droite', 'De la main gauche seulement', 'Avec le pied', 'Tu le relances'],
      ex='Give and take with the right hand ("aka nri"), never only the left, to an elder.', exf='Donne et prends de la main droite (« aka nri »), jamais seulement de la gauche, avec un aîné.'),
    m(H+'q14', 'Ichie asks about your mother. What does he ask?', 'Ichie demande des nouvelles de ta mère. Que demande-t-il ?', 'How is your mother?',
      ['How is your mother?', 'Where is the market?', 'Is the soup ready?', 'Are you a pupil?'], ['Comment va ta mère ?', 'Où est le marché ?', 'La soupe est prête ?', 'Tu es élève ?'],
      ex='"Kedụ maka nne gị?" = how about your mother? (how is she?)', exf='« Kedụ maka nne gị ? » = et ta mère ? (comment va-t-elle ?)',
      talk=talk('elder', 'Kedụ maka nne gị?', False, 'Ọ dị mma!')),
    m(H+'q15', 'Answer Ichie: "She is fine, our father."', 'Réponds à Ichie : « Elle va bien, notre père. »', 'Ọ dị mma, Nna anyị',
      ['Ọ dị mma, Nna anyị', 'Kedụ, nwa m', 'Ka chi foo', 'Gaa n\'ihu'],
      ex='"Ọ dị mma" = she / he / it is fine. Add "Nna anyị" to stay polite.', exf='« Ọ dị mma » = elle / il / ça va bien. Ajoute « Nna anyị » pour rester poli.'),
    ty(H+'q16', 'Say "our father" in Igbo', 'Dis « notre père » en igbo', 'Nna anyị'),
    m(H+'q17', 'Which is NOT polite to say to Ichie?', "Lequel n'est PAS poli à dire à Ichie ?", 'Kedụ, nwa m!', ['Kedụ, nwa m!', 'Ndewo, Nna anyị', 'Ndewo, Ichie', 'Daalụ, Nna anyị'],
      ex='Calling an elder "nwa m" (my child) turns it upside down: only he calls you that.', exf='Appeler un aîné « nwa m » (mon enfant), c\'est l\'inverse : c\'est lui qui t\'appelle ainsi.'),
    m(H+'q18', 'Ichie thanks you for the kola. What do you answer?', 'Ichie te remercie pour la kola. Que réponds-tu ?', 'Ọ dị mma, Nna anyị',
      ['Ọ dị mma, Nna anyị', 'Gaa!', 'Kedụ!', 'Ụtụtụ ọma, nwa m'], ex='"Ọ dị mma" here = you are welcome.', exf='« Ọ dị mma » ici = de rien.',
      talk=talk('elder', 'Daalụ, nwa m.', False, 'Ọ dị mma!')),
    obi(H+'q19', 'Bilie, nwa m. Ka anyị gaa.', 'stand', 'elder', ['sit', 'dance', 'kola'],
        'Ichie is leaving: stand up to see him off. "Ka anyị gaa" = let us go.', 'Ichie part : lève-toi pour le raccompagner. « Ka anyị gaa » = allons-y.', seated=True),
    m(H+'q20', 'Ichie leaves. What do you say?', 'Ichie part. Que dis-tu ?', 'Jee nke ọma, Nna anyị', ['Jee nke ọma, Nna anyị', 'Kedụ!', 'Bịa ebe a!', 'Nọdụ ala!'],
      ex='"Jee nke ọma" = go well (safe journey).', exf='« Jee nke ọma » = va bien (bon voyage).'),
]

# ── Section 3, lesson 3: Ndewo nụ: greeting a group (Adaeze) ─────────────────────────────────────────────
J = 'ig-s1c3-'
S3L3 = [
    m(J+'q1', 'Adaeze walks into the square full of people. What does she say?', 'Adaeze arrive sur la place pleine de monde. Que dit-elle ?', 'Hello, everyone!',
      ['Hello, everyone!', 'Hello, my friend!', 'Goodbye, my child!', 'Sit down, Ugo!'], ['Bonjour à tous !', 'Bonjour, mon ami !', 'Au revoir, mon enfant !', 'Assieds-toi, Ugo !'],
      ex='"Nụ" after a greeting = to many people: "Ndewo nụ" = hello (all of you).', exf='« Nụ » après une salutation = pour plusieurs personnes : « Ndewo nụ » = bonjour (à vous tous).',
      talk=talk('ada', 'Ndewo nụ!', True, 'Ndewo!')),
    m(J+'q2', 'What does "nụ" add to "Ndewo nụ"?', 'Que rajoute « nụ » à « Ndewo nụ » ?', 'It greets many people', ['It greets many people', 'It means goodbye', 'It makes it a question', 'It means tomorrow'],
      ['Ça salue plusieurs personnes', 'Ça veut dire au revoir', "Ça en fait une question", 'Ça veut dire demain']),
    m(J+'q3', 'Thank many people at once.', 'Remercie plusieurs personnes à la fois.', 'Daalụ nụ', ['Daalụ nụ', 'Daalụ', 'Kedụ', 'Gaa nụ'],
      ex='"Daalụ nụ" = thank you (all).', exf='« Daalụ nụ » = merci (à tous).'),
    m(J+'q4', 'What is "unu"?', 'Que veut dire « unu » ?', 'you (many people)', ['you (many people)', 'we', 'they', 'I'], ['vous (plusieurs)', 'nous', 'ils', 'je'],
      ex='"Ị / gị" = you (one person), "unu" = you (many). "Anyị" = we.', exf='« Ị / gị » = tu (une personne), « unu » = vous (plusieurs). « Anyị » = nous.'),
    m(J+'q5', 'Ugo greets you and two friends. What does he ask?', 'Ugo te salue avec deux amis. Que demande-t-il ?', 'How are you all doing?',
      ['How are you all doing?', 'Where are you all going?', 'What is your name?', 'Are you sleeping?'], ['Comment allez-vous tous ?', 'Où allez-vous tous ?', "Comment t'appelles-tu ?", 'Tu dors ?'],
      ex='"Kedụ ka unu mere?" = how are you (all) doing?', exf='« Kedụ ka unu mere ? » = comment allez-vous (tous) ?',
      talk=talk('ugo', 'Kedụ ka unu mere?', True, 'Ọ dị mma!')),
    m(J+'q6', 'Answer Ugo for all of you: "We are fine."', 'Réponds à Ugo pour vous tous : « Nous allons bien. »', 'Anyị dị mma', ['Anyị dị mma', 'Adị m mma', 'Unu dị mma?', 'Ka chi foo'],
      ex='"Anyị dị mma" = we are fine ("adị m mma" is only "I am fine").', exf='« Anyị dị mma » = nous allons bien (« adị m mma » c\'est seulement « je vais bien »).'),
    obi(J+'q7', 'Nnọọ nụ! Nọdụ ala.', 'sit', 'woman', ['stand', 'dance', 'right'],
        '"Nnọọ nụ" = welcome, all of you. Sit down.', '« Nnọọ nụ » = bienvenue à vous tous. Assieds-toi.'),
    ty(J+'q8', 'Greet a group of people in Igbo ("hello, everyone")', 'Salue un groupe en igbo (« bonjour à tous »)', 'Ndewo nụ'),
    m(J+'q9', 'What does "Nnọọ nụ" mean?', 'Que veut dire « Nnọọ nụ » ?', 'Welcome, all of you', ['Welcome, all of you', 'Goodbye, all of you', 'Sorry, all of you', 'Sit, my child'],
      ['Bienvenue à vous tous', 'Au revoir à vous tous', 'Pardon à vous tous', "Assieds-toi, mon enfant"]),
    obi(J+'q10', 'Weta ọjị maka ndị ọbịa.', 'kola', 'elder', ['water', 'yam', 'left'],
        '"Ndị ọbịa" = guests (visitors): bring kola for them.', '« Ndị ọbịa » = les invités : apporte la kola pour eux.'),
    m(J+'q11', 'What does "ndị" do in "ndị ọbịa"?', 'Que fait « ndị » dans « ndị ọbịa » ?', 'It makes it plural (people)', ['It makes it plural (people)', 'It means old', 'It means one', 'It means not'],
      ['Ça met au pluriel (les gens)', 'Ça veut dire vieux', 'Ça veut dire un', 'Ça veut dire pas'],
      ex='"Ndị" = people (plural): "ndị ọbịa" = guests, "ndị enyi" = friends.', exf='« Ndị » = les gens (pluriel) : « ndị ọbịa » = invités, « ndị enyi » = amis.'),
    m(J+'q12', 'Three elders sit in the Obi. Greet them all with respect.', "Trois aînés sont assis dans l'Obi. Salue-les tous avec respect.", 'Ndewo nụ, ndị nna anyị',
      ['Ndewo nụ, ndị nna anyị', 'Kedụ!', 'Ndewo, nwa m', 'Ka emesịa nụ'],
      ex='"Ndị nna anyị" = our fathers (all the elders).', exf='« Ndị nna anyị » = nos pères (tous les aînés).'),
    m(J+'q13', 'The elders answer you together. What do they say?', 'Les aînés te répondent ensemble. Que disent-ils ?', 'Hello, our child. Welcome.',
      ['Hello, our child. Welcome.', 'Go away, our child.', 'Good night, everyone.', 'Bring us rice.'], ['Bonjour, notre enfant. Bienvenue.', "Va-t'en, notre enfant.", 'Bonne nuit, tout le monde.', 'Apporte-nous du riz.'],
      talk=talk('elder', 'Ndewo, nwa anyị. Nnọọ.', True, 'Ọ dị mma!')),
    ty(J+'q14', 'Say "thank you, everyone" in Igbo', 'Dis « merci à tous » en igbo', 'Daalụ nụ'),
    m(J+'q15', 'Which word means "we"?', 'Quel mot veut dire « nous » ?', 'anyị', ['anyị', 'unu', 'ha', 'gị'],
      ex='Anyị = we, unu = you (many), ha = they, gị = you (one).', exf='Anyị = nous, unu = vous, ha = ils / elles, gị = toi.'),
    m(J+'q16', 'What is "ha"?', 'Que veut dire « ha » ?', 'they', ['they', 'we', 'you (many)', 'he'], ['ils, elles', 'nous', 'vous', 'il']),
    obi(J+'q17', 'Bịa gbaa egwu, unu niile!', 'dance', 'obinna', ['sit', 'water', 'kola'],
        '"Unu niile" = all of you: everyone dances!', '« Unu niile » = vous tous : tout le monde danse !'),
    m(J+'q18', 'Adaeze leaves the group. What does she say?', 'Adaeze quitte le groupe. Que dit-elle ?', 'See you later, everyone!',
      ['See you later, everyone!', 'Welcome, everyone!', 'Good morning, my child!', 'Sit down, everyone!'], ['À plus tard, tout le monde !', 'Bienvenue à tous !', 'Bonjour, mon enfant !', 'Asseyez-vous tous !'],
      talk=talk('ada', 'Ka emesịa nụ!', True, 'Ka emesịa!')),
    m(J+'q19', 'In some places people say "unu" even to ONE elder. Why?', 'Dans certains endroits on dit « unu » même à UN aîné. Pourquoi ?', 'To show respect',
      ['To show respect', 'Because they cannot count', 'To be rude', 'Because it is night'], ['Pour montrer du respect', 'Parce qu\'ils ne savent pas compter', 'Pour être impoli', "Parce que c'est la nuit"],
      ex='Like "vous" in French: the plural "unu" can honour one important person.', exf='Comme « vous » en français : le pluriel « unu » peut honorer une personne importante.'),
    m(J+'q20', 'You leave the square. Say goodbye to everyone.', 'Tu quittes la place. Dis au revoir à tout le monde.', 'Ka emesịa nụ', ['Ka emesịa nụ', 'Ndewo, nwa m', 'Kedụ', 'Nnọọ nụ']),
]

# ── Section 3, lesson 4: Kedụ maka ezinụlọ gị? Asking after the family (Adaeze) ─────────────────────────
K = 'ig-s1c4-'
S3L4 = [
    m(K+'q1', 'Adaeze greets you, then asks something more. What?', 'Adaeze te salue, puis demande autre chose. Quoi ?', 'How is your family?',
      ['How is your family?', 'How old are you?', 'Where is the school?', 'Is it raining?'], ['Comment va ta famille ?', 'Quel âge as-tu ?', "Où est l'école ?", 'Il pleut ?'],
      ex='Igbo greetings go on to the family: "Kedụ maka ezinụlọ gị?" = how about your family?', exf='Les salutations igbo continuent avec la famille : « Kedụ maka ezinụlọ gị ? » = et ta famille ?',
      talk=talk('ada', 'Ndewo! Kedụ maka ezinụlọ gị?', True, 'Ọ dị mma!')),
    m(K+'q2', 'Answer: "They are fine."', 'Réponds : « Ils vont bien. »', 'Ha dị mma', ['Ha dị mma', 'Adị m mma', 'Anyị dị mma', 'Ọ bụ ụtụtụ'],
      ex='"Ha" = they: "ha dị mma" = they are fine.', exf='« Ha » = ils : « ha dị mma » = ils vont bien.'),
    m(K+'q3', 'What is "ezinụlọ"?', 'Que veut dire « ezinụlọ » ?', 'family (household)', ['family (household)', 'village', 'school', 'market'], ['famille (foyer)', 'village', 'école', 'marché']),
    m(K+'q4', 'What does "Kedụ maka nna gị?" ask?', 'Que demande « Kedụ maka nna gị ? » ?', 'How is your father?', ['How is your father?', 'How is your mother?', 'Where is your house?', 'Who is your friend?'],
      ['Comment va ton père ?', 'Comment va ta mère ?', 'Où est ta maison ?', 'Qui est ton ami ?']),
    ty(K+'q5', 'Ask "How is your mother?" in Igbo', 'Demande « Comment va ta mère ? » en igbo', 'Kedụ maka nne gị?', accept=['Kedụ maka nne gi']),
    m(K+'q6', 'Ugo asks about your little brothers and sisters. Which word does he use?', 'Ugo demande des nouvelles de tes petits frères et sœurs. Quel mot utilise-t-il ?', 'ụmụnne',
      ['ụmụnne', 'ụlọ', 'ụra', 'ụtụtụ'], ex='"Nwanne" = brother or sister, "ụmụnne" = brothers and sisters.', exf='« Nwanne » = frère ou sœur, « ụmụnne » = frères et sœurs.'),
    m(K+'q7', 'Your mother is sick. What do you say?', 'Ta mère est malade. Que dis-tu ?', 'My mother is sick.', ['My mother is sick.', 'My mother is fine.', 'My mother is at school.', 'My mother is a dancer.'],
      ['Ma mère est malade.', 'Ma mère va bien.', "Ma mère est à l'école.", 'Ma mère est danseuse.'],
      ex='"Nne m na-arịa ọrịa" = my mother is sick: "ọrịa" = sickness.', exf='« Nne m na-arịa ọrịa » = ma mère est malade : « ọrịa » = maladie.'),
    m(K+'q8', 'Adaeze hears your mother is sick. What does she say?', 'Adaeze apprend que ta mère est malade. Que dit-elle ?', 'Ndo',
      ['Ndo', 'Daalụ ọrụ', 'Kedụ!', 'Ka anyị gaa'], ex='"Ndo" = sorry, sympathy: you say it when someone is sick or hurt.', exf='« Ndo » = désolé, compassion : on le dit quand quelqu\'un est malade ou blessé.'),
    m(K+'q9', 'What does "Ọ ga-adị mma" wish?', 'Que souhaite « Ọ ga-adị mma » ?', 'It will be well (get well)', ['It will be well (get well)', 'It was bad', 'Go to sleep', 'Bring food'],
      ['Ça ira bien (bon rétablissement)', "C'était mauvais", 'Va dormir', 'Apporte à manger'],
      ex='"Ọ ga-adị mma" = it will be fine: a kind wish.', exf='« Ọ ga-adị mma » = ça ira : un souhait gentil.'),
    obi(K+'q10', 'Were ji a nye nne gị.', 'yam', 'woman', ['giveyam', 'water', 'dance'],
        'Adaeze sends a yam for your sick mother: "were" = take it, "nye nne gị" = give your mother.', 'Adaeze envoie une igname pour ta mère malade : « were » = prends, « nye nne gị » = donne à ta mère.', held=['yam']),
    m(K+'q11', 'Say thank you for the yam, warmly.', "Dis merci pour l'igname, chaleureusement.", 'Daalụ, ị meela', ['Daalụ, ị meela', 'Ndo', 'Kedụ', 'Ka chi foo'],
      ex='"Daalụ, ị meela" = thank you, you have done well.', exf='« Daalụ, ị meela » = merci, tu as bien fait.'),
    m(K+'q12', 'What is "nwanne"?', 'Que veut dire « nwanne » ?', 'brother or sister', ['brother or sister', 'father', 'friend', 'neighbour'], ['frère ou sœur', 'père', 'ami', 'voisin'],
      ex='"Nwanne" = child of (my) mother: brother or sister.', exf='« Nwanne » = enfant de (ma) mère : frère ou sœur.'),
    m(K+'q13', 'Ichie asks about your whole household. What does he ask?', 'Ichie demande des nouvelles de toute ta maison. Que demande-t-il ?', 'How are the people at home?',
      ['How are the people at home?', 'Where is your house?', 'Is your house big?', 'Who built your house?'], ['Comment vont les gens à la maison ?', 'Où est ta maison ?', 'Ta maison est grande ?', 'Qui a construit ta maison ?'],
      ex='"Ndị ụlọ" = the people of the house (your household).', exf='« Ndị ụlọ » = les gens de la maison (ta famille).',
      talk=talk('elder', 'Kedụ maka ndị ụlọ gị?', True, 'Ọ dị mma!')),
    m(K+'q14', 'Answer Ichie politely: "They are fine, our father."', 'Réponds poliment à Ichie : « Ils vont bien, notre père. »', 'Ha dị mma, Nna anyị',
      ['Ha dị mma, Nna anyị', 'Ha dị mma, nwa m', 'Kedụ, Ichie!', 'Ka emesịa'], ex='Keep "Nna anyị" for the elder.', exf='Garde « Nna anyị » pour l\'aîné.'),
    ty(K+'q15', 'Type "they are fine" in Igbo', 'Écris « ils vont bien » en igbo', 'Ha dị mma'),
    obi(K+'q16', 'Bịa, nwa m. Nọdụ ala.', 'sit', 'elder', ['stand', 'right', 'dance'],
        'Ichie invites you to sit and talk about the family.', 'Ichie t\'invite à t\'asseoir pour parler de la famille.'),
    m(K+'q17', 'Ichie says "Kelee nne gị." What does he want?', 'Ichie dit « Kelee nne gị. » Que veut-il ?', 'Greet your mother for me',
      ['Greet your mother for me', 'Bring your mother here', 'Your mother is late', 'Call the doctor'],
      ['Salue ta mère de ma part', 'Amène ta mère ici', 'Ta mère est en retard', 'Appelle le docteur'],
      ex='"Kelee" = greet: "kelee nne gị" = greet your mother (for me). Igbo greetings travel home with you!',
      exf='« Kelee » = salue : « kelee nne gị » = salue ta mère (de ma part). Les salutations igbo rentrent avec toi !'),
    m(K+'q18', 'Answer Ichie: "She will hear it" (I will tell her).', 'Réponds à Ichie : « Elle l\'entendra » (je lui dirai).', 'Ọ ga-anụ', ['Ọ ga-anụ', 'Ọ dị njọ', 'Kedụ', 'Nnọọ nụ'],
      ex='"Ọ ga-anụ" = she will hear (it): the usual answer to "kelee …".', exf='« Ọ ga-anụ » = elle l\'entendra : la réponse habituelle à « kelee … ».'),
    m(K+'q19', 'What does "Kelee" mean?', 'Que veut dire « Kelee » ?', 'greet (for me)', ['greet (for me)', 'call', 'leave', 'carry'], ['salue (de ma part)', 'appelle', 'pars', 'porte']),
    m(K+'q20', 'You go home. Your mother asks who greeted her. What do you tell her?', 'Tu rentres. Ta mère demande qui l\'a saluée. Que lui dis-tu ?',
      'Ichie greets you!', ['Ichie greets you!', 'Ichie is sick!', 'Ichie is hungry!', 'Ichie is asleep!'], ['Ichie te salue !', 'Ichie est malade !', 'Ichie a faim !', 'Ichie dort !'],
      ex='"Ichie kelere gị" = Ichie greets you (greeted you).', exf='« Ichie kelere gị » = Ichie te salue (t\'a salué).'),
]

# ── Section 3, lesson 6: Ịga leta Ichie: a visit to Ichie's compound (Ugo) ───────────────────────────────
Q = 'ig-s1c6-'
S3L6 = [
    m(Q+'q1', 'Ugo meets you on the way. Greet him the friendly way.', 'Ugo te croise en chemin. Salue-le de façon amicale.', 'Kedụ!', ['Kedụ!', 'Ndewo, Nna anyị', 'Nnọọ nụ', 'Ka chi foo'],
      talk=talk('ugo', 'Kedụ! Ka anyị gaa leta Ichie.', True, 'Ọ dị mma!')),
    m(Q+'q2', 'What does "Ka anyị gaa leta Ichie" mean?', 'Que veut dire « Ka anyị gaa leta Ichie » ?', "Let's go and visit Ichie", ["Let's go and visit Ichie", "Let's go and eat with Ichie", 'Ichie is coming to us', 'Ichie is sleeping'],
      ['Allons rendre visite à Ichie', 'Allons manger avec Ichie', 'Ichie vient chez nous', 'Ichie dort'], ex='"Leta" = visit.', exf='« Leta » = rendre visite.'),
    m(Q+'q3', 'At the compound gate, the family sits together. Greet them all.', "Au portail, la famille est assise ensemble. Salue-les tous.", 'Ndewo nụ', ['Ndewo nụ', 'Kedụ', 'Ndewo, nwa m', 'Ka emesịa']),
    m(Q+'q4', 'Ichie welcomes you both. What does he say?', "Ichie vous accueille tous les deux. Que dit-il ?", 'Welcome, my children.',
      ['Welcome, my children.', 'Go home, my children.', 'Good night, my friend.', 'Sorry, my children.'], ['Bienvenue, mes enfants.', 'Rentrez, mes enfants.', 'Bonne nuit, mon ami.', 'Pardon, mes enfants.'],
      ex='"Ụmụ m" = my children (plural of "nwa m").', exf='« Ụmụ m » = mes enfants (pluriel de « nwa m »).', talk=talk('elder', 'Nnọọ nụ, ụmụ m.', True, 'Daalụ, Nna anyị!')),
    m(Q+'q5', 'Answer Ichie with respect.', 'Réponds à Ichie avec respect.', 'Ndewo, Nna anyị', ['Ndewo, Nna anyị', 'Kedụ, nwa m', 'Gaa!', 'Ka chi foo']),
    obi(Q+'q6', 'Nọdụ ala, ụmụ m.', 'sit', 'elder', ['stand', 'dance', 'left'],
        '"Ụmụ m" = my children: sit when Ichie says so.', '« Ụmụ m » = mes enfants : assieds-toi quand Ichie le dit.'),
    obi(Q+'q7', 'Weta ọjị, nwa m.', 'kola', 'elder', ['water', 'yam', 'right'],
        'The kola comes first for visitors.', "La kola vient d'abord pour les visiteurs."),
    m(Q+'q8', 'Ichie asks how your family is. Answer: "They are fine, our father."', 'Ichie demande comment va ta famille. Réponds : « Ils vont bien, notre père. »',
      'Ha dị mma, Nna anyị', ['Ha dị mma, Nna anyị', 'Adị m mma, nwa m', 'Kedụ!', 'Ndo nụ'], talk=talk('elder', 'Kedụ maka ezinụlọ gị?', False, 'Ọ dị mma!')),
    obi(Q+'q9', 'Biko, weta mmiri maka Ugo.', 'water', 'woman', ['kola', 'dance', 'left'],
        'Ugo is thirsty: bring water for him.', "Ugo a soif : apporte de l'eau pour lui."),
    m(Q+'q10', 'Ugo thanks Adaeze. Which is the casual way, between young people?', 'Ugo remercie Adaeze. Quelle est la façon familière, entre jeunes ?', 'Daalụ!',
      ['Daalụ!', 'Daalụ nụ, ndị nna anyị', 'Kelee nne gị', 'Ụtụtụ ọma'], ex='Just "Daalụ!" between friends.', exf='Juste « Daalụ ! » entre amis.'),
    m(Q+'q11', 'Ichie coughs. He has a cold. What do you say?', "Ichie tousse. Il a un rhume. Que dis-tu ?", 'Ndo, Nna anyị', ['Ndo, Nna anyị', 'Kedụ!', 'Gaa!', 'Daalụ ọrụ'],
      ex='"Ndo" = sympathy (sorry you are unwell).', exf='« Ndo » = compassion (désolé que tu sois malade).'),
    m(Q+'q12', 'Ichie answers your "Ndo". What does he say?', 'Ichie répond à ton « Ndo ». Que dit-il ?', 'Thank you, it will be fine.', ['Thank you, it will be fine.', 'Go away!', 'Bring the yam!', 'Good morning!'],
      ['Merci, ça ira.', "Va-t'en !", "Apporte l'igname !", 'Bonjour !'], talk=talk('elder', 'Daalụ, ọ ga-adị mma.', False, 'Ọ dị mma!')),
    obi(Q+'q13', 'Bịa gbaa egwu maka Ichie!', 'dance', 'obinna', ['sit', 'kola', 'water'],
        'Obinna arrives and dances for the old man.', 'Obinna arrive et danse pour le vieil homme.'),
    m(Q+'q14', 'Three new visitors arrive. What does Ichie tell them?', 'Trois nouveaux visiteurs arrivent. Que leur dit Ichie ?', 'Nnọọ nụ', ['Nnọọ nụ', 'Nnọọ, nwa m', 'Ka chi foo', 'Kedụ!'],
      ex='Many people: "Nnọọ nụ" (welcome, all of you).', exf='Plusieurs personnes : « Nnọọ nụ » (bienvenue à vous tous).'),
    m(Q+'q15', 'Which word means "you" (many people)?', 'Quel mot veut dire « vous » (plusieurs) ?', 'unu', ['unu', 'gị', 'anyị', 'ha']),
    m(Q+'q16', 'It is time to go. Ichie gives you a message. What is it?', "C'est l'heure de partir. Ichie te donne un message. Lequel ?", 'Greet your mother for me.',
      ['Greet your mother for me.', 'Bring your mother tomorrow.', 'Your mother owes me.', 'Do not come back.'], ['Salue ta mère de ma part.', 'Amène ta mère demain.', 'Ta mère me doit.', 'Ne reviens pas.'],
      talk=talk('elder', 'Kelee nne gị.', False, 'Ọ ga-anụ!')),
    ty(Q+'q17', 'Answer Ichie: "she will hear (it)"', 'Réponds à Ichie : « elle l\'entendra »', 'Ọ ga-anụ'),
    obi(Q+'q18', 'Bilie, ka anyị laa.', 'stand', 'ugo', ['sit', 'dance', 'kola'],
        '"Ka anyị laa" = let us go home. Stand up.', '« Ka anyị laa » = rentrons. Lève-toi.', seated=True),
    m(Q+'q19', 'Say goodbye to Ichie with respect.', 'Dis au revoir à Ichie avec respect.', 'Ka ọ dị, Nna anyị', ['Ka ọ dị, Nna anyị', 'Kedụ!', 'Ka ọ dị, nwa m', 'Nnọọ nụ'],
      ex='"Ka ọ dị" = goodbye (let it be so).', exf='« Ka ọ dị » = au revoir (qu\'il en soit ainsi).'),
    m(Q+'q20', 'On the way home Ugo says goodbye. What does he say?', 'Sur le chemin du retour, Ugo dit au revoir. Que dit-il ?', 'See you tomorrow!',
      ['See you tomorrow!', 'Welcome, everyone!', 'Good morning, our father!', 'Sorry, my child!'], ['À demain !', 'Bienvenue à tous !', 'Bonjour, notre père !', 'Pardon, mon enfant !'],
      talk=talk('ugo', 'Ka ọ dị echi!', True, 'Ka ọ dị echi!')),
]

R3 = renumber(sum((rng.sample(plain(L), 4) + rng.sample(story(L), 1) for L in (S3L1, S3L2, S3L3, S3L4)), []), 'ig-s1cr-q')
rng.shuffle(R3)
mix3 = sum((rng.sample(plain(L), 4) for L in (S3L1, S3L2, S3L3, S3L4)), []) + rng.sample(story(S3L6), 1)
rng.shuffle(mix3)
BOSS3 = [
    m('ig-s1cf-q1', 'Ichie sits with the elders and calls you in for his last test.', "Ichie est assis avec les aînés et t'appelle pour sa dernière épreuve.", 'Come, my child. Greet the elders.',
      ['Come, my child. Greet the elders.', 'Go, my child. Sleep.', 'Sit, my child. Eat.', 'Run, my child. Dance.'],
      ['Viens, mon enfant. Salue les aînés.', 'Va, mon enfant. Dors.', 'Assieds-toi, mon enfant. Mange.', 'Cours, mon enfant. Danse.'],
      talk=talk('elder', 'Bịa, nwa m. Kelee ndị okenye.', True, 'Ọ dị mma!')),
    *renumber(mix3, 'ig-s1cf-m'),
    m('ig-s1cf-q19', 'Last one: greet all the elders at once, with respect.', 'Dernière : salue tous les aînés à la fois, avec respect.', 'Ndewo nụ, ndị nna anyị',
      ['Ndewo nụ, ndị nna anyị', 'Kedụ nụ!', 'Ndewo, nwa m', 'Ka chi foo']),
    m('ig-s1cf-q20', 'You know the friendly AND the polite way. What does Ichie say?', 'Tu connais la façon amicale ET la façon polie. Que dit Ichie ?',
      'Well done! You are a respectful child.', ['Well done! You are a respectful child.', 'Try again next year.', 'You forgot the elders!', 'Go back to the morning!'],
      ['Bravo ! Tu es un enfant respectueux.', "Réessaie l'an prochain.", 'Tu as oublié les aînés !', 'Retourne au matin !'],
      ex='"Ị bụ nwa nwere nsọpụrụ" = you are a child with respect ("nsọpụrụ" = respect).', exf='« Ị bụ nwa nwere nsọpụrụ » = tu es un enfant qui a du respect (« nsọpụrụ » = respect).',
      talk=talk('elder', 'Ị meela! Ị bụ nwa nwere nsọpụrụ.', True, 'Daalụ, Nna anyị!')),
]


def lesson(i, title, titleFr, ex, section):
    body = json.dumps({'id': i, 'stageId': 'igbo-stage-1', 'stage': 1, 'section': section, 'lessonNumber': int(i.rsplit('-', 1)[1]),
                       'type': 'vocabulary', 'title': title, 'titleFr': titleFr, 'xpReward': 15, 'exercises': ex}, ensure_ascii=False, indent=2)
    return '\n'.join('  ' + l + (',' if k == len(body.split('\n')) - 1 else '') for k, l in enumerate(body.split('\n')))


SECTIONS = {
    2: [('ig-s1b-1', 'Ụtụtụ: the morning', 'Ụtụtụ : le matin', L1),
        ('ig-s1b-2', 'Ehihie: the afternoon', "Ehihie : l'après-midi", L2),
        ('ig-s1b-3', 'Mgbede na abalị: evening and night', 'Mgbede na abalị : le soir et la nuit', L3),
        ('ig-s1b-4', 'Taa, echi, ụnyaahụ: today, tomorrow, yesterday', "Taa, echi, ụnyaahụ : aujourd'hui, demain, hier", L4),
        ('ig-s1b-5', 'Revision: the greetings chest', 'Révision : le coffre des salutations', R),
        ('ig-s1b-6', 'Otu ụbọchị: a day of greetings', 'Otu ụbọchị : une journée de salutations', L6),
        ('ig-s1b-7', 'Ule ekele: the greetings test', 'Ule ekele : le test des salutations', BOSS)],
    3: [('ig-s1c-1', 'Kedụ na Ndewo: everyday and polite', 'Kedụ na Ndewo : familier et poli', S3L1),
        ('ig-s1c-2', 'Nna anyị, Nne anyị: greeting elders', 'Nna anyị, Nne anyị : saluer les aînés', S3L2),
        ('ig-s1c-3', 'Ndewo nụ: greeting a group', 'Ndewo nụ : saluer un groupe', S3L3),
        ('ig-s1c-4', 'Kedụ maka ezinụlọ gị? Asking after the family', 'Kedụ maka ezinụlọ gị ? Prendre des nouvelles de la famille', S3L4),
        ('ig-s1c-5', 'Revision: the respect chest', 'Révision : le coffre du respect', R3),
        ('ig-s1c-6', "Ịga leta Ichie: a visit to Ichie's compound", "Ịga leta Ichie : visite chez Ichie", S3L6),
        ('ig-s1c-7', "Ule nsọpụrụ: Ichie's respect test", "Ule nsọpụrụ : l'épreuve du respect d'Ichie", BOSS3)],
}


def main():
    parts = [START]
    for sec, lessons in SECTIONS.items():
        for i, t, tf, L in lessons:
            assert len(L) == 20, (i, len(L))
            assert len({e['id'] for e in L}) == 20, i
            parts.append(lesson(i, t, tf, L, sec))
    parts.append(END)
    block = '\n'.join(parts)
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
    print('ok', sum(len(v) for v in SECTIONS.values()), 'lessons')


if __name__ == '__main__':
    main()
