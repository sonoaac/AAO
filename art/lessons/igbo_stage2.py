"""Igbo stage 2 "At the Obi" (12/08): 7 lessons (polite speech, please / thank you, sorry, commands, revision chest,
the kola nut, the elders' council). Raw lessons 8-14 in igbo.ts = stage 2. Written between the markers below.
Re-run:  python art/lessons/igbo_stage2.py
Native review needed for every line (notes/game-design.md lists them)."""
import importlib.util, json, random
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('s1', HERE / 'igbo_stage1_new.py')
s1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(s1)
mc, ty, talk = s1.mc, s1.ty, s1.talk
TS = s1.TS
START, END = '  // >>> stage-2 lessons (art/lessons/igbo_stage2.py)', '  // <<< stage-2 lessons'
AFTER = '  // <<< stage-1 lessons 6-7'


def m(i, q, qf, ans, opts, optsf=None, ansf=None, ex=None, exf=None, **kw):
    """Multiple choice; French options default to the English ones (Igbo options are the same in both)."""
    optsf = optsf or opts
    ansf = ansf or (optsf[opts.index(ans)])
    return mc(i, q, qf, ans, ansf, opts, optsf, ex, exf, **kw)


# ── Lesson 1: Nnọọ n'Obi (host Adaeze) ──────────────────────────────────────────────────────────────
A = 'ig-s2a-'
L1 = [
    m(A+'q1', "Adaeze meets you at the elder's house. What does she say?", "Adaeze t'accueille chez l'ancien. Que dit-elle ?",
      'Welcome to the Obi', ['Welcome to the Obi', 'Sit down', 'Thank you', 'Goodbye'],
      ["Bienvenue à l'Obi", 'Assieds-toi', 'Merci', 'Au revoir'],
      ex="\"Nnọọ\" = welcome, \"n'\" = at / in. The Obi is the house where the head of a family receives guests.",
      exf="« Nnọọ » = bienvenue, « n' » = à / dans. L'Obi est la maison où le chef de famille reçoit ses invités.",
      talk=talk('ada', "Nnọọ n'Obi!", True)),
    m(A+'q2', 'What is the "Obi"?', "Qu'est-ce que l'« Obi » ?", "The elder's meeting house",
      ["The elder's meeting house", 'The market', 'The stream', 'The farm'],
      ["La maison de réunion de l'ancien", 'Le marché', 'Le ruisseau', 'La ferme']),
    ty(A+'q3', 'Type "Welcome" in Igbo', 'Écris « Bienvenue » en igbo', 'Nnọọ'),
    m(A+'q4', 'What is Adaeze asking you to do?', "Que te demande Adaeze ?", 'Sit down',
      ['Sit down', 'Stand up', 'Come here', 'Go home'], ['Assieds-toi', 'Lève-toi', 'Viens ici', 'Rentre à la maison'],
      ex='"Nọdụ ala" = sit down: nọdụ = sit, ala = ground. "Biko" makes it polite.',
      exf='« Nọdụ ala » = assieds-toi : nọdụ = s\'asseoir, ala = sol. « Biko » le rend poli.',
      talk=talk('ada', 'Biko, nọdụ ala.')),
    m(A+'q5', 'Which word means "sit"?', 'Quel mot veut dire « s\'asseoir » ?', 'Nọdụ', ['Nọdụ', 'Bịa', 'Gaa', 'Nye']),
    ty(A+'q6', 'Type "Please, sit down" in Igbo', 'Écris « Assieds-toi, s\'il te plaît » en igbo', 'Biko, nọdụ ala'),
    m(A+'q7', 'Ichie Nnamdi greets you. How do you answer him?', "Ichie Nnamdi te salue. Comment lui réponds-tu ?",
      'Adị m mma, Nna anyị', ['Adị m mma, Nna anyị', 'Ka ọ dị', 'Ndo', 'Nye m'],
      ex='"Adị m mma" = I am fine. "Nna anyị" (our father) is how you respectfully address an elder man.',
      exf='« Adị m mma » = je vais bien. « Nna anyị » (notre père) est la façon respectueuse de s\'adresser à un homme âgé.',
      talk=talk('elder', 'Nnọọ, nwa m. Kedụ?')),
    m(A+'q8', 'What does "Nna anyị" mean?', 'Que veut dire « Nna anyị » ?', 'Our father',
      ['Our father', 'My friend', 'Our mother', 'My child'], ['Notre père', 'Mon ami', 'Notre mère', 'Mon enfant']),
    m(A+'q9', 'How do you respectfully call an elder woman?', 'Comment appelles-tu respectueusement une femme âgée ?',
      'Nne anyị', ['Nne anyị', 'Nna anyị', 'Nwa m', 'Enyi m'],
      ex='"Nne" = mother, "anyị" = our: "our mother".', exf='« Nne » = mère, « anyị » = notre : « notre mère ».'),
    ty(A+'q10', 'Type "our father" in Igbo', 'Écris « notre père » en igbo', 'Nna anyị'),
    m(A+'q11', 'The elder thanks you. What for?', "L'ancien te remercie. Pour quoi ?", 'For coming',
      ['For coming', 'For the food', 'For the water', 'For the kola'],
      ['Pour être venu', 'Pour la nourriture', "Pour l'eau", 'Pour la kola'],
      ex='"Daalụ maka ịbịa" = thank you for coming: maka = for, ịbịa = to come.',
      exf='« Daalụ maka ịbịa » = merci d\'être venu : maka = pour, ịbịa = venir.',
      talk=talk('elder', 'Daalụ maka ịbịa.')),
    m(A+'q12', 'Which word means "come"?', 'Quel mot veut dire « viens » ?', 'Bịa', ['Bịa', 'Gaa', 'Nọdụ', 'Were']),
    m(A+'q13', 'Adaeze waves you over. What does she say?', "Adaeze te fait signe. Que dit-elle ?", 'Come here!',
      ['Come here!', 'Go there!', 'Sit down!', 'Thank you!'], ['Viens ici !', 'Va là-bas !', 'Assieds-toi !', 'Merci !'],
      ex='"Bịa" = come, "ebe a" = here.', exf='« Bịa » = viens, « ebe a » = ici.',
      talk=talk('ada', 'Bịa ebe a!', True)),
    ty(A+'q14', 'Type "Come" in Igbo', 'Écris « Viens » en igbo', 'Bịa'),
    m(A+'q15', 'In "Bịa ebe a", what is "ebe a"?', 'Dans « Bịa ebe a », que veut dire « ebe a » ?', 'here',
      ['here', 'there', 'now', 'please'], ['ici', 'là-bas', 'maintenant', "s'il te plaît"]),
    m(A+'q16', 'Ugo arrives and says "Ndewo!". What do you answer?', 'Ugo arrive et dit « Ndewo ! ». Que réponds-tu ?',
      'Ndewo, Ugo!', ['Ndewo, Ugo!', 'Ka chi foo!', 'Ndo!', 'Nye m!'],
      ex='Answer a greeting with the same greeting and the person\'s name.', exf='On répond à un salut par le même salut et le prénom.',
      talk=talk('ugo', 'Ndewo!', True)),
    ty(A+'q17', 'Type "Thank you" in Igbo', 'Écris « Merci » en igbo', 'Daalụ'),
    m(A+'q18', 'Which is the polite way to ask the elder to sit?', "Quelle est la façon polie de demander à l'ancien de s'asseoir ?",
      'Biko, nọdụ ala, Nna anyị', ['Biko, nọdụ ala, Nna anyị', 'Nọdụ ala!', 'Gaa!', 'Bịa ebe a!'],
      ex='"Biko" (please) and "Nna anyị" (our father) show respect to an elder.',
      exf='« Biko » (s\'il te plaît) et « Nna anyị » (notre père) montrent le respect envers un ancien.'),
    m(A+'q19', 'What does "Biko" mean?', 'Que veut dire « Biko » ?', 'Please',
      ['Please', 'Sorry', 'Welcome', 'Thank you'], ["S'il te plaît", 'Désolé', 'Bienvenue', 'Merci']),
    m(A+'q20', 'Adaeze leaves: "Ka ọ dị! Ka emesịa." What is "Ka emesịa"?', 'Adaeze part : « Ka ọ dị ! Ka emesịa. » Que veut dire « Ka emesịa » ?',
      'See you later', ['See you later', 'Good night', 'Welcome', 'Sit down'], ['À plus tard', 'Bonne nuit', 'Bienvenue', 'Assieds-toi'],
      talk=talk('ada', 'Ka ọ dị! Ka emesịa.', True)),
]

# ── Lesson 2: Biko na Daalụ (host Ugo) ──────────────────────────────────────────────────────────────
B = 'ig-s2b-'
L2 = [
    m(B+'q1', 'Ugo is thirsty. What does he ask for?', 'Ugo a soif. Que demande-t-il ?', 'Water',
      ['Water', 'Yam', 'A chair', 'The ball'], ['De l\'eau', 'De l\'igname', 'Une chaise', 'Le ballon'],
      ex='"Biko, nye m mmiri" = please give me water: nye m = give me, mmiri = water.',
      exf='« Biko, nye m mmiri » = donne-moi de l\'eau s\'il te plaît : nye m = donne-moi, mmiri = eau.',
      talk=talk('ugo', 'Biko, nye m mmiri.')),
    m(B+'q2', 'What does "nye m" mean?', 'Que veut dire « nye m » ?', 'give me',
      ['give me', 'take it', 'come here', 'sit down'], ['donne-moi', 'prends-le', 'viens ici', 'assieds-toi']),
    ty(B+'q3', 'Type "Please give me water" in Igbo', 'Écris « Donne-moi de l\'eau, s\'il te plaît » en igbo', 'Biko, nye m mmiri'),
    m(B+'q4', 'You give Ugo water. What does he say?', "Tu donnes de l'eau à Ugo. Que dit-il ?", 'Thank you very much',
      ['Thank you very much', 'Good morning', 'Sorry', 'Welcome'], ['Merci beaucoup', 'Bonjour', 'Désolé', 'Bienvenue'],
      talk=talk('ugo', 'Daalụ nke ukwuu!', True)),
    m(B+'q5', 'In "Daalụ nke ukwuu", what does "nke ukwuu" add?', 'Dans « Daalụ nke ukwuu », qu\'ajoute « nke ukwuu » ?',
      'very much', ['very much', 'please', 'again', 'today'], ['beaucoup', "s'il te plaît", 'encore', "aujourd'hui"],
      ex='"ukwuu" = a lot, big: "nke ukwuu" = very much.', exf='« ukwuu » = beaucoup, grand : « nke ukwuu » = beaucoup.'),
    ty(B+'q6', 'Type "Thank you very much" in Igbo', 'Écris « Merci beaucoup » en igbo', 'Daalụ nke ukwuu'),
    m(B+'q7', 'Ugo hands you a yam: "Were ya." What does he mean?', 'Ugo te tend une igname : « Were ya. » Que veut-il dire ?',
      'Take it', ['Take it', 'Eat it', 'Give it back', 'Leave it'], ['Prends-la', 'Mange-la', 'Rends-la', 'Laisse-la'],
      ex='"Were" = take, "ya" = it.', exf='« Were » = prends, « ya » = le / la.', talk=talk('ugo', 'Were ya.')),
    m(B+'q8', 'Which word means "take"?', 'Quel mot veut dire « prendre » ?', 'Were', ['Were', 'Nye', 'Bịa', 'Gaa']),
    m(B+'q9', 'You take the yam. What do you say?', "Tu prends l'igname. Que dis-tu ?", 'Daalụ', ['Daalụ', 'Biko', 'Ndo', 'Nnọọ']),
    m(B+'q10', 'You say "Daalụ!" and Ugo answers "Ọ dị mma." What does he mean?', 'Tu dis « Daalụ ! » et Ugo répond « Ọ dị mma. » Que veut-il dire ?',
      "It's fine", ["It's fine", "I'm sorry", 'See you later', 'Come here'], ["C'est bien", 'Je suis désolé', 'À plus tard', 'Viens ici'],
      talk=talk('ugo', 'Ọ dị mma.')),
    ty(B+'q11', 'Type "It\'s fine" in Igbo', 'Écris « C\'est bien » en igbo', 'Ọ dị mma'),
    m(B+'q12', 'What is Ugo asking?', 'Que demande Ugo ?', 'Do you want yam?',
      ['Do you want yam?', 'Where is the yam?', 'Is the yam good?', 'Give me yam'],
      ["Tu veux de l'igname ?", "Où est l'igname ?", "L'igname est bonne ?", "Donne-moi de l'igname"],
      ex='"Ị chọrọ" = you want, "ji" = yam.', exf='« Ị chọrọ » = tu veux, « ji » = igname.', talk=talk('ugo', 'Ị chọrọ ji?')),
    m(B+'q13', 'How do you say "Yes" in Igbo?', 'Comment dit-on « Oui » en igbo ?', 'Ee', ['Ee', 'Mba', 'Biko', 'Daalụ']),
    m(B+'q14', 'How do you say "No" in Igbo?', 'Comment dit-on « Non » en igbo ?', 'Mba', ['Mba', 'Ee', 'Ndo', 'Nnọọ']),
    m(B+'q15', 'In "Ị chọrọ mmiri ọzọ?", what does "ọzọ" mean?', 'Dans « Ị chọrọ mmiri ọzọ ? », que veut dire « ọzọ » ?',
      'more, another', ['more, another', 'cold', 'hot', 'good'], ['encore, un autre', 'froid', 'chaud', 'bon'],
      talk=talk('ugo', 'Ị chọrọ mmiri ọzọ?')),
    ty(B+'q16', 'Type "No, thank you" in Igbo', 'Écris « Non, merci » en igbo', 'Mba, daalụ'),
    m(B+'q17', 'Which answer to Ugo is polite?', 'Quelle réponse à Ugo est polie ?', 'Ee, biko',
      ['Ee, biko', 'Nye m!', 'Gaa!', 'Bilie!'],
      ex='"Ee, biko" = yes, please. A bare command sounds rude.', exf='« Ee, biko » = oui, s\'il te plaît. Un ordre seul paraît impoli.'),
    ty(B+'q18', 'Type "Yes, please" in Igbo', 'Écris « Oui, s\'il te plaît » en igbo', 'Ee, biko'),
    m(B+'q19', 'What does "Achọrọ m ji" mean?', 'Que veut dire « Achọrọ m ji » ?', 'I want yam',
      ['I want yam', 'I have yam', 'Give me yam', 'I ate yam'], ["Je veux de l'igname", "J'ai de l'igname", "Donne-moi de l'igname", "J'ai mangé de l'igname"],
      ex='"Achọrọ m" = I want.', exf='« Achọrọ m » = je veux.'),
    m(B+'q20', 'Ugo says "Daalụ, enyi m!" What is "enyi m"?', 'Ugo dit « Daalụ, enyi m ! » Que veut dire « enyi m » ?', 'my friend',
      ['my friend', 'my father', 'my child', 'my name'], ['mon ami', 'mon père', 'mon enfant', 'mon nom'],
      talk=talk('ugo', 'Daalụ, enyi m!', True)),
]

# ── Lesson 3: Ndo! (host Adaeze: she drops her pot) ─────────────────────────────────────────────────
C = 'ig-s2c-'
L3 = [
    m(C+'q1', 'Adaeze drops her pot 🏺. What do you say to her?', 'Adaeze fait tomber son pot 🏺. Que lui dis-tu ?', 'Ndo',
      ['Ndo', 'Daalụ', 'Nnọọ', 'Ka ọ dị'],
      ex='"Ndo" = sorry. You say it when something bad happens to someone, even if it isn\'t your fault.',
      exf='« Ndo » = désolé. On le dit quand il arrive quelque chose à quelqu\'un, même si ce n\'est pas ta faute.'),
    m(C+'q2', 'She answers. What does she mean?', 'Elle répond. Que veut-elle dire ?', "Thank you, it's fine",
      ["Thank you, it's fine", "Sorry, it's broken", 'Welcome, sit down', 'Goodbye, see you later'],
      ["Merci, ça va", "Désolée, il est cassé", 'Bienvenue, assieds-toi', 'Au revoir, à plus tard'],
      talk=talk('ada', 'Daalụ. Ọ dị mma.')),
    ty(C+'q3', 'Type "Sorry" in Igbo', 'Écris « Désolé » en igbo', 'Ndo'),
    m(C+'q4', "You step on Ugo's foot. What do you say?", 'Tu marches sur le pied d\'Ugo. Que dis-tu ?', 'Ndo, biko gbaghara m',
      ['Ndo, biko gbaghara m', 'Daalụ nke ukwuu', 'Nnọọ', 'Ka chi foo'],
      ex='"Gbaghara m" = forgive me.', exf='« Gbaghara m » = pardonne-moi.'),
    m(C+'q5', 'What does "gbaghara m" mean?', 'Que veut dire « gbaghara m » ?', 'forgive me',
      ['forgive me', 'give me', 'help me', 'leave me'], ['pardonne-moi', 'donne-moi', 'aide-moi', 'laisse-moi']),
    ty(C+'q6', 'Type "Please forgive me" in Igbo', 'Écris « Pardonne-moi, s\'il te plaît » en igbo', 'Biko gbaghara m'),
    m(C+'q7', 'Ugo answers you. What does he mean?', 'Ugo te répond. Que veut-il dire ?', 'No problem',
      ['No problem', 'I am angry', 'Go away', 'Thank you'], ['Pas de problème', 'Je suis fâché', 'Va-t\'en', 'Merci'],
      talk=talk('ugo', 'Ọ nweghị nsogbu.')),
    m(C+'q8', 'Which word means "problem"?', 'Quel mot veut dire « problème » ?', 'Nsogbu', ['Nsogbu', 'Ndo', 'Nri', 'Ndụ']),
    ty(C+'q9', 'Type "No problem" in Igbo', 'Écris « Pas de problème » en igbo', 'Ọ nweghị nsogbu'),
    m(C+'q10', 'Your friend is sick. What do you say?', 'Ton ami est malade. Que dis-tu ?', 'Ndo',
      ['Ndo', 'Daalụ', 'Nnọọ', 'Ee'],
      ex='"Ndo" also means "I feel for you": say it to someone who is sick or sad.',
      exf='« Ndo » veut aussi dire « je compatis » : dis-le à quelqu\'un de malade ou triste.'),
    m(C+'q11', 'You trip and Adaeze says "Ndo!". What do you answer?', 'Tu trébuches et Adaeze dit « Ndo ! ». Que réponds-tu ?',
      'Daalụ', ['Daalụ', 'Ndo', 'Mba', 'Bịa'],
      ex='When someone says "Ndo" to you, you thank them: "Daalụ".', exf='Quand on te dit « Ndo », tu remercies : « Daalụ ».',
      talk=talk('ada', 'Ndo!')),
    m(C+'q12', 'Is Adaeze angry?', 'Adaeze est-elle fâchée ?', "No: it's fine, no problem",
      ["No: it's fine, no problem", 'Yes, she is angry', 'She says goodbye', 'She asks for water'],
      ["Non : ça va, pas de problème", 'Oui, elle est fâchée', 'Elle dit au revoir', "Elle demande de l'eau"],
      talk=talk('ada', 'Ọ dị mma, ọ nweghị nsogbu.')),
    m(C+'q13', 'In "Ọ nweghị nsogbu", what does "nweghị" mean?', 'Dans « Ọ nweghị nsogbu », que veut dire « nweghị » ?',
      'has no', ['has no', 'has', 'wants', 'gives'], ["n'a pas", 'a', 'veut', 'donne'],
      ex='"nwe" = have, "-ghị" = not: "ọ nweghị" = there is no.', exf='« nwe » = avoir, « -ghị » = pas : « ọ nweghị » = il n\'y a pas.'),
    m(C+'q14', 'Which sentence means "Sorry, forgive me"?', 'Quelle phrase veut dire « Désolé, pardonne-moi » ?', 'Ndo, gbaghara m',
      ['Ndo, gbaghara m', 'Daalụ, nye m', 'Nnọọ, nọdụ ala', 'Ka ọ dị, ka emesịa']),
    ty(C+'q15', 'Type "Sorry, Adaeze" in Igbo', 'Écris « Désolé, Adaeze » en igbo', 'Ndo, Adaeze'),
    m(C+'q16', 'What does Adaeze ask?', 'Que demande Adaeze ?', 'Help me',
      ['Help me', 'Forgive me', 'Give me water', 'Sit down'], ['Aide-moi', 'Pardonne-moi', "Donne-moi de l'eau", 'Assieds-toi'],
      ex='"Nyere m aka" = help me (literally "give me a hand").', exf='« Nyere m aka » = aide-moi (littéralement « donne-moi la main »).',
      talk=talk('ada', 'Biko, nyere m aka.')),
    m(C+'q17', 'In "nyere m aka", what is "aka"?', 'Dans « nyere m aka », que veut dire « aka » ?', 'hand',
      ['hand', 'foot', 'pot', 'water'], ['main', 'pied', 'pot', 'eau']),
    ty(C+'q18', 'Type "Help me" in Igbo', 'Écris « Aide-moi » en igbo', 'Nyere m aka'),
    m(C+'q19', 'You help Adaeze pick up the pieces. What does she say?', "Tu aides Adaeze à ramasser les morceaux. Que dit-elle ?",
      'Daalụ nke ukwuu!', ['Daalụ nke ukwuu!', 'Ndo!', 'Gbaghara m!', 'Bịa ebe a!']),
    m(C+'q20', 'Adaeze smiles. What does she say?', 'Adaeze sourit. Que dit-elle ?', 'You are a good friend',
      ['You are a good friend', 'You are my child', 'You are welcome', 'You are late'],
      ['Tu es un bon ami', 'Tu es mon enfant', 'Tu es le bienvenu', 'Tu es en retard'],
      ex='"Ezigbo" = good, real; "enyi" = friend.', exf='« Ezigbo » = bon, vrai ; « enyi » = ami.',
      talk=talk('ada', 'Ị bụ ezigbo enyi!', True)),
]

# ── Lesson 4: Obinna's dance: commands (host Obinna) ────────────────────────────────────────────────
D = 'ig-s2d-'
L4 = [
    m(D+'q1', 'Obinna the dancer shouts "Bịa!". What does he want?', 'Obinna le danseur crie « Bịa ! ». Que veut-il ?', 'Come!',
      ['Come!', 'Go!', 'Sit!', 'Look!'], ['Viens !', 'Va !', 'Assieds-toi !', 'Regarde !']),
    m(D+'q2', 'What does "Gaa!" mean?', 'Que veut dire « Gaa ! » ?', 'Go!', ['Go!', 'Come!', 'Stop!', 'Eat!'], ['Va !', 'Viens !', 'Arrête !', 'Mange !']),
    m(D+'q3', 'You are sitting and Obinna says "Bilie!". What do you do?', 'Tu es assis et Obinna dit « Bilie ! ». Que fais-tu ?',
      'Stand up', ['Stand up', 'Sit down', 'Go home', 'Close the door'], ['Je me lève', "Je m'assieds", 'Je rentre', 'Je ferme la porte'],
      ex='"Bilie" = get up, rise.', exf='« Bilie » = lève-toi.'),
    ty(D+'q4', 'Type "Get up!" in Igbo', 'Écris « Lève-toi ! » en igbo', 'Bilie'),
    m(D+'q5', 'What does "Lee!" mean?', 'Que veut dire « Lee ! » ?', 'Look!', ['Look!', 'Listen!', 'Run!', 'Sit!'], ['Regarde !', 'Écoute !', 'Cours !', 'Assieds-toi !']),
    m(D+'q6', 'How do you say "Listen!"?', 'Comment dit-on « Écoute ! » ?', 'Gee ntị', ['Gee ntị', 'Lee anya', 'Bilie', 'Gaa'],
      ex='"Gee ntị" = listen (give ear). "Lee anya" = look (look with the eye).', exf='« Gee ntị » = écoute (donne l\'oreille). « Lee anya » = regarde (avec l\'œil).'),
    m(D+'q7', 'What does "Gbaa egwu!" mean?', 'Que veut dire « Gbaa egwu ! » ?', 'Dance!', ['Dance!', 'Sing!', 'Run!', 'Sleep!'], ['Danse !', 'Chante !', 'Cours !', 'Dors !'],
      ex='"egwu" = dance, music; "gbaa" = do (a dance).', exf='« egwu » = danse, musique ; « gbaa » = fais (une danse).'),
    ty(D+'q8', 'Type "Come here!" in Igbo', 'Écris « Viens ici ! » en igbo', 'Bịa ebe a'),
    m(D+'q9', 'Which word means "dance"?', 'Quel mot veut dire « danse » ?', 'Egwu', ['Egwu', 'Ewu', 'Ji', 'Ite'],
      ex='Egwu = dance; ewu = goat, ji = yam, ite = pot.', exf='Egwu = danse ; ewu = chèvre, ji = igname, ite = pot.'),
    m(D+'q10', 'Obinna points: "Gaa n\'aka nri!". Where do you go?', 'Obinna montre : « Gaa n\'aka nri ! ». Où vas-tu ?', 'Right',
      ['Right', 'Left', 'Straight on', 'Back'], ['À droite', 'À gauche', 'Tout droit', 'En arrière']),
    m(D+'q11', 'What does "Bịa, nọdụ ala!" mean?', 'Que veut dire « Bịa, nọdụ ala ! » ?', 'Come, sit down!',
      ['Come, sit down!', 'Go, get up!', 'Look, listen!', 'Dance, come!'], ['Viens, assieds-toi !', 'Va, lève-toi !', 'Regarde, écoute !', 'Danse, viens !']),
    ty(D+'q12', 'Type "Dance!" in Igbo', 'Écris « Danse ! » en igbo', 'Gbaa egwu'),
    m(D+'q13', 'You dance the right step. Obinna claps 👏: "Ọ dị mma!". Why?', 'Tu fais le bon pas. Obinna applaudit 👏 : « Ọ dị mma ! ». Pourquoi ?',
      'You did it right', ['You did it right', 'He is sorry', 'He is hungry', 'He says goodbye'],
      ["Tu l'as bien fait", 'Il est désolé', 'Il a faim', 'Il dit au revoir'],
      ex='"Ọ dị mma" = it is good.', exf='« Ọ dị mma » = c\'est bien.'),
    m(D+'q14', 'Obinna says "Lee anya!". Which part of the body?', 'Obinna dit « Lee anya ! ». Quelle partie du corps ?', 'eye',
      ['eye', 'ear', 'hand', 'foot'], ['œil', 'oreille', 'main', 'pied']),
    m(D+'q15', 'In "Gee ntị", what is "ntị"?', 'Dans « Gee ntị », que veut dire « ntị » ?', 'ear',
      ['ear', 'eye', 'hand', 'mouth'], ['oreille', 'œil', 'main', 'bouche']),
    ty(D+'q16', 'Type "Look!" in Igbo', 'Écris « Regarde ! » en igbo', 'Lee'),
    m(D+'q17', 'What is Obinna asking: "Biko, bịa gbaa egwu!"?', 'Que demande Obinna : « Biko, bịa gbaa egwu ! » ?',
      'Please come and dance', ['Please come and dance', 'Please go and sleep', 'Please sit and eat', 'Please look and listen'],
      ["Viens danser, s'il te plaît", "Va dormir, s'il te plaît", "Assieds-toi et mange, s'il te plaît", "Regarde et écoute, s'il te plaît"]),
    m(D+'q18', 'Which is the polite way to say "Come!"?', 'Quelle est la façon polie de dire « Viens ! » ?', 'Biko bịa',
      ['Biko bịa', 'Bịa!', 'Gaa!', 'Bilie!'],
      ex='Put "Biko" (please) before a command to make it polite.', exf='Mets « Biko » (s\'il te plaît) devant un ordre pour être poli.'),
    ty(D+'q19', 'Type "Please come" in Igbo', 'Écris « Viens, s\'il te plaît » en igbo', 'Biko bịa'),
    m(D+'q20', 'After the dance Obinna says "Ị ma egwu!". What does he mean?', 'Après la danse Obinna dit « Ị ma egwu ! ». Que veut-il dire ?',
      'You know how to dance!', ['You know how to dance!', 'You are tired!', 'Go home!', 'Sit down!'],
      ['Tu sais danser !', 'Tu es fatigué !', 'Rentre à la maison !', 'Assieds-toi !'],
      ex='"Ị ma" = you know, "egwu" = dance.', exf='« Ị ma » = tu sais, « egwu » = danse.'),
]

# ── Lesson 6: Ọjị, the kola nut (host Ichie Nnamdi) ─────────────────────────────────────────────────
E = 'ig-s2e-'
L6 = [
    m(E+'q1', 'The elder holds up a kola nut. What does he say?', "L'ancien lève une noix de kola. Que dit-il ?",
      'Who brings kola brings life', ['Who brings kola brings life', 'Kola is bitter', 'Bring me water', 'The kola is gone'],
      ['Qui apporte la kola apporte la vie', 'La kola est amère', "Apporte-moi de l'eau", 'La kola est finie'],
      ex='"Onye wetara ọjị, wetara ndụ": onye = the one who, wetara = brought, ọjị = kola nut, ndụ = life. A well-known Igbo saying.',
      exf='« Onye wetara ọjị, wetara ndụ » : onye = celui qui, wetara = a apporté, ọjị = kola, ndụ = vie. Un dicton igbo connu.',
      talk=talk('elder', 'Onye wetara ọjị, wetara ndụ.')),
    m(E+'q2', 'What is "ọjị"?', 'Qu\'est-ce que « ọjị » ?', 'kola nut', ['kola nut', 'yam', 'water', 'pot'], ['noix de kola', 'igname', 'eau', 'pot']),
    m(E+'q3', 'What does "ndụ" mean?', 'Que veut dire « ndụ » ?', 'life', ['life', 'food', 'water', 'house'], ['vie', 'nourriture', 'eau', 'maison']),
    ty(E+'q4', 'Type "kola nut" in Igbo', 'Écris « noix de kola » en igbo', 'Ọjị'),
    m(E+'q5', 'The elder breaks the kola and blesses you. What does he say?', "L'ancien casse la kola et te bénit. Que dit-il ?",
      'God bless you', ['God bless you', 'Eat the kola', 'Sit down', 'Thank you'], ['Que Dieu te bénisse', 'Mange la kola', 'Assieds-toi', 'Merci'],
      talk=talk('elder', 'Chukwu gọzie gị.')),
    m(E+'q6', 'What does "Chukwu" mean?', 'Que veut dire « Chukwu » ?', 'God', ['God', 'Elder', 'Kola', 'Life'], ['Dieu', 'Ancien', 'Kola', 'Vie']),
    ty(E+'q7', 'Type "God bless you" in Igbo', 'Écris « Que Dieu te bénisse » en igbo', 'Chukwu gọzie gị'),
    m(E+'q8', 'The elder prays over the kola. What do you answer?', "L'ancien prie sur la kola. Que réponds-tu ?", 'Ise!',
      ['Ise!', 'Ndo!', 'Mba!', 'Bịa!'],
      ex='"Ise!" = so be it (amen): everyone answers it to the prayers over the kola.',
      exf='« Ise ! » = qu\'il en soit ainsi (amen) : tout le monde le répond aux prières sur la kola.'),
    m(E+'q9', 'He gives you a piece: "Were ọjị." What does he say?', 'Il te donne un morceau : « Were ọjị. » Que dit-il ?', 'Take kola',
      ['Take kola', 'Break kola', 'Bring kola', 'Hide kola'], ['Prends la kola', 'Casse la kola', 'Apporte la kola', 'Cache la kola'],
      talk=talk('elder', 'Were ọjị.')),
    m(E+'q10', 'You take it. What do you say?', 'Tu le prends. Que dis-tu ?', 'Daalụ, Nna anyị',
      ['Daalụ, Nna anyị', 'Ndo, nwa m', 'Nnọọ, enyi m', 'Bilie, Ugo']),
    m(E+'q11', 'What does "Rie" mean in "Rie ọjị"?', 'Que veut dire « Rie » dans « Rie ọjị » ?', 'eat',
      ['eat', 'take', 'bring', 'break'], ['mange', 'prends', 'apporte', 'casse'], talk=talk('elder', 'Rie ọjị.')),
    ty(E+'q12', 'Type "Eat" in Igbo', 'Écris « Mange » en igbo', 'Rie'),
    m(E+'q13', 'What does "nri" mean?', 'Que veut dire « nri » ?', 'food', ['food', 'kola', 'life', 'water'], ['nourriture', 'kola', 'vie', 'eau']),
    m(E+'q14', 'What does "onye wetara" mean?', 'Que veut dire « onye wetara » ?', 'the one who brought',
      ['the one who brought', 'the one who ate', 'the one who sat', 'the one who danced'],
      ['celui qui a apporté', 'celui qui a mangé', "celui qui s'est assis", 'celui qui a dansé']),
    ty(E+'q15', 'Type "life" in Igbo', 'Écris « vie » en igbo', 'Ndụ'),
    m(E+'q16', 'What does the elder say: "Ndụ dị mma"?', "Que dit l'ancien : « Ndụ dị mma » ?", 'Life is good',
      ['Life is good', 'Food is good', 'The kola is good', 'You are good'], ['La vie est belle', 'La nourriture est bonne', 'La kola est bonne', 'Tu es bon'],
      talk=talk('elder', 'Ndụ dị mma.')),
    m(E+'q17', 'The elder smiles: "Ezigbo nwa!". What does it mean?', "L'ancien sourit : « Ezigbo nwa ! ». Qu'est-ce que ça veut dire ?",
      'Good child!', ['Good child!', 'Bad child!', 'My child!', 'Big child!'], ['Bon enfant !', 'Méchant enfant !', 'Mon enfant !', 'Grand enfant !'],
      talk=talk('elder', 'Ezigbo nwa!', True)),
    ty(E+'q18', 'Type "good child" in Igbo', 'Écris « bon enfant » en igbo', 'Ezigbo nwa'),
    m(E+'q19', 'Finish the saying: "Onye wetara ọjị, wetara ___"', 'Complète le dicton : « Onye wetara ọjị, wetara ___ »', 'ndụ',
      ['ndụ', 'nri', 'mmiri', 'ji']),
    m(E+'q20', 'It is late. What does the elder say?', "Il est tard. Que dit l'ancien ?", 'Good night, my child',
      ['Good night, my child', 'Good morning', 'Come here', 'Eat the kola'], ['Bonne nuit, mon enfant', 'Bonjour', 'Viens ici', 'Mange la kola'],
      talk=talk('elder', 'Ka chi foo, nwa m.', True)),
]


# ── Act steps (12/08, user: "ok now start the stage 2 act scenes") ───────────────────────────────────
# The learner's OWN character does what the host says in the Obi yard (ActStage.tsx, art/blender/igbo_obi.py).
# Labels must match OBI_ACTIONS in src/features/lessons/ActStage.tsx. Each act step REPLACES the step with the same id.
ACT_OBI = {
    'sit': ('Sit down', 'Assieds-toi'), 'stand': ('Stand up', 'Lève-toi'), 'come': ('Come here', 'Viens ici'),
    'water': ('Bring water', "Apporte de l'eau"), 'kola': ('Bring the kola', 'Apporte la kola'),
    'yam': ('Take the yam', "Prends l'igname"), 'giveyam': ('Bring the yam', "Apporte l'igname"),
    'basket': ('Pick up the basket', 'Ramasse le panier'), 'dance': ('Dance', 'Danse'),
    'left': ('Go left', 'Va à gauche'), 'right': ('Go right', 'Va à droite'),
}
WHO = {'woman': 'Adaeze', 'ugo': 'Ugo', 'elder': 'Ichie Nnamdi', 'obinna': 'Obinna'}


def act(i, line, goal, npc, others, ex, exf, seated=False, at=None, held=None):
    """`npc` says `line`; the learner taps what it asks and their character does it. `others` = 3 wrong actions."""
    keys = [goal] + others
    assert len(set(keys)) == 4, i
    order = list(ACT_OBI)
    keys.sort(key=order.index)
    a = {'scene': 'obi', 'line': line, 'npc': npc}
    st = {}
    if seated: st['seated'] = True
    if at: st['at'] = at
    if held: st['held'] = held
    if st: a['start'] = st
    who = WHO[npc]
    return m(i, f'Do what {who} says: "{line}"', f'Fais ce que dit {who} : « {line} »', ACT_OBI[goal][0],
             [ACT_OBI[k][0] for k in keys], [ACT_OBI[k][1] for k in keys], ACT_OBI[goal][1], ex, exf, act=a)


ACTS = [
    # Nnọọ n'Obi (Adaeze)
    act(A+'q4', 'Biko, nọdụ ala.', 'sit', 'woman', ['stand', 'come', 'dance'],
        '"Nọdụ ala" = sit down: nọdụ = sit, ala = ground. "Biko" makes it polite. Tap your stool.',
        '« Nọdụ ala » = assieds-toi : nọdụ = s\'asseoir, ala = sol. « Biko » le rend poli. Touche ton tabouret.'),
    act(A+'q13', 'Bịa ebe a!', 'come', 'woman', ['sit', 'left', 'yam'],
        '"Bịa" = come, "ebe a" = here (this place). Tap Adaeze to go to her.',
        '« Bịa » = viens, « ebe a » = ici (cet endroit). Touche Adaeze pour aller vers elle.', seated=True),
    # Biko na Daalụ (Ugo)
    act(B+'q1', 'Biko, nye m mmiri.', 'water', 'ugo', ['kola', 'giveyam', 'sit'],
        '"Biko" = please, "nye m" = give me, "mmiri" = water. Bring him the cup from the water pot.',
        '« Biko » = s\'il te plaît, « nye m » = donne-moi, « mmiri » = eau. Apporte-lui la tasse près du canari.'),
    act(B+'q2', 'Biko, nye m ji.', 'giveyam', 'ugo', ['water', 'yam', 'dance'],
        '"Nye m" = give me (bring it to me), "ji" = yam. "Were" would be: take it for yourself.',
        '« Nye m » = donne-moi (apporte-le-moi), « ji » = igname. « Were » voudrait dire : prends-le pour toi.'),
    act(B+'q7', 'Were ji.', 'yam', 'ugo', ['giveyam', 'water', 'basket'],
        '"Were" = take (for yourself), "ji" = yam. Ugo is holding it out to you: take it from his hands.',
        '« Were » = prends (pour toi), « ji » = igname. Ugo te le tend : prends-le dans ses mains.', held=['yam']),
    # Ndo! (Adaeze)
    act(C+'q16', 'Biko, nyere m aka.', 'basket', 'woman', ['water', 'dance', 'sit'],
        '"Nyere m aka" = help me (literally: give me a hand). Her basket fell: pick it up for her.',
        '« Nyere m aka » = aide-moi (mot à mot : donne-moi la main). Son panier est tombé : ramasse-le.'),
    # Obinna's dance
    act(D+'q1', 'Bịa!', 'come', 'obinna', ['left', 'sit', 'dance'],
        '"Bịa!" = come! Tap Obinna to go to him.', '« Bịa ! » = viens ! Touche Obinna pour aller vers lui.'),
    act(D+'q3', 'Bilie!', 'stand', 'obinna', ['sit', 'come', 'dance'],
        '"Bilie!" = get up! Tap yourself to stand.', '« Bilie ! » = lève-toi ! Touche-toi pour te lever.', seated=True),
    act(D+'q10', "Gaa n'aka nri!", 'right', 'obinna', ['left', 'come', 'sit'],
        '"Gaa" = go, "aka nri" = right hand: go to the right.', '« Gaa » = va, « aka nri » = main droite : va à droite.'),
    act(D+'q11', 'Bịa, nọdụ ala!', 'sit', 'obinna', ['stand', 'dance', 'right'],
        'Two commands: come, sit down. Your stool is behind the little table.', 'Deux ordres : viens, assieds-toi. Ton tabouret est derrière la petite table.', at='mat'),
    act(D+'q13', "Gaa n'aka ekpe!", 'left', 'obinna', ['right', 'come', 'dance'],
        '"Aka ekpe" = left hand: go to the left. "Aka nri" was right.', '« Aka ekpe » = main gauche : va à gauche. « Aka nri », c\'était la droite.'),
    act(D+'q17', 'Biko, bịa gbaa egwu!', 'dance', 'obinna', ['come', 'sit', 'right'],
        '"Gbaa egwu" = dance. Step onto the mat and dance!', '« Gbaa egwu » = danse. Monte sur la natte et danse !', seated=True),
    # Ọjị (Ichie Nnamdi)
    act(E+'q13', 'Nwa m, weta ọjị.', 'kola', 'elder', ['water', 'giveyam', 'sit'],
        '"Nwa m" = my child, "weta" = bring, "ọjị" = kola nut. Bring him the kola bowl.',
        '« Nwa m » = mon enfant, « weta » = apporte, « ọjị » = noix de kola. Apporte-lui le bol de kola.', seated=True),
]
for L in (L1, L2, L3, L4, L6):
    for k, e in enumerate(L):
        for a in ACTS:
            if a['id'] == e['id']:
                L[k] = a
assert sum(1 for L in (L1, L2, L3, L4, L6) for e in L if 'act' in e) == len(ACTS)


def renumber(ex, prefix):
    out = []
    for k, e in enumerate(ex, 1):
        e = json.loads(json.dumps(e)); e['id'] = f'{prefix}{k}'; out.append(e)
    return out


rng = random.Random(208)
plain = lambda L: [e for e in L if 'talk' not in e and 'act' not in e]
# Lesson 5: revision chest (stage-2 lessons 1-4, 5 each, no story steps)
R = renumber(sum((rng.sample(plain(L), 5) for L in (L1, L2, L3, L4)), []), 'ig-s2r-q')
rng.shuffle(R)
# Lesson 7: the elders' council (boss): elder opens, 17 from the whole stage, elder gives the title
mix = sum((rng.sample(plain(L), 4) for L in (L1, L2, L3, L4)), []) + rng.sample(plain(L6), 1)
rng.shuffle(mix)
BOSS = [
    m('ig-s2f-q1', 'The elders are seated in the Obi. Ichie Nnamdi welcomes you. What does he say?',
      "Les anciens sont assis dans l'Obi. Ichie Nnamdi t'accueille. Que dit-il ?", 'Welcome, my child. Sit down.',
      ['Welcome, my child. Sit down.', 'Go home, my child.', 'Thank you, my friend.', 'Sorry, my child.'],
      ['Bienvenue, mon enfant. Assieds-toi.', 'Rentre chez toi, mon enfant.', 'Merci, mon ami.', 'Désolé, mon enfant.'],
      talk=talk('elder', 'Nnọọ, nwa m. Nọdụ ala.', True)),
    m('ig-s2f-q2', 'Greet the elders with respect.', 'Salue les anciens avec respect.', 'Ndewo, Nna anyị',
      ['Ndewo, Nna anyị', 'Ndewo, nwa m', 'Gaa!', 'Nye m ọjị'],
      ex='Young people greet elders with "Nna anyị" / "Nne anyị".', exf='Les jeunes saluent les anciens avec « Nna anyị » / « Nne anyị ».'),
    *renumber(mix, 'ig-s2f-m'),
    m('ig-s2f-q20', 'The council agrees. What does the elder tell you?', "Le conseil est d'accord. Que te dit l'ancien ?",
      'You are a good child!', ['You are a good child!', 'You are a visitor!', 'You are late!', 'You are tired!'],
      ['Tu es un bon enfant !', 'Tu es un visiteur !', 'Tu es en retard !', 'Tu es fatigué !'],
      talk=talk('elder', 'Ị bụ ezigbo nwa!', True)),
]


def lesson(i, num, title, titleFr, ex):
    body = json.dumps({'id': i, 'stageId': 'igbo-stage-2', 'lessonNumber': num, 'type': 'vocabulary', 'title': title,
                       'titleFr': titleFr, 'xpReward': 15, 'exercises': ex}, ensure_ascii=False, indent=2)
    return '\n'.join('  ' + l for l in body.split('\n'))


def main():
    for L in (L1, L2, L3, L4, R, L6, BOSS):
        assert len(L) == 20, len(L)
    block = '\n'.join([START,
        lesson('ig-s2-1', 8, "Nnọọ n'Obi: at the elder's house", "Nnọọ n'Obi : chez l'ancien", L1) + ',',
        lesson('ig-s2-2', 9, 'Biko na Daalụ: please and thank you', "Biko na Daalụ : s'il te plaît et merci", L2) + ',',
        lesson('ig-s2-3', 10, 'Ndo! Saying sorry', 'Ndo ! Dire pardon', L3) + ',',
        lesson('ig-s2-4', 11, "Bịa! Gaa! Obinna's dance", "Bịa ! Gaa ! La danse d'Obinna", L4) + ',',
        lesson('ig-s2-5', 12, 'Revision 2: the Obi chest', "Révision 2 : le coffre de l'Obi", R) + ',',
        lesson('ig-s2-6', 13, 'Ọjị: the kola nut', 'Ọjị : la noix de kola', L6) + ',',
        lesson('ig-s2-7', 14, "Ọgbakọ: the elders' council", 'Ọgbakọ : le conseil des anciens', BOSS) + ',',
        END])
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
