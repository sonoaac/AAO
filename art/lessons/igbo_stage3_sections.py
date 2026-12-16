"""Igbo stage 3 (School and Market), sections 2-3 (12/09). Section 1 "School, Food & Family" = the original 7 lessons.
Section 2 "In the classroom": read and write, listen and speak, asking the teacher, school things (school scene).
Section 3 "Numbers 11-20 and age": 11-15, 16-20, how old are you, counting at the food stall (food scene, count mode).
Re-run:  python art/lessons/igbo_stage3_sections.py        Native review needed for every Igbo line."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('kit', HERE / 'igbo_section_kit.py')
kit = importlib.util.module_from_spec(spec); spec.loader.exec_module(kit)
m, ty, talk, school, sell, cook, count = kit.m, kit.ty, kit.talk, kit.school, kit.sell, kit.cook, kit.count
topic, day, revision, boss = kit.topic, kit.day, kit.revision, kit.boss
START, END = '  // >>> stage-3 sections (art/lessons/igbo_stage3_sections.py)', '  // <<< stage-3 sections'
spec2 = importlib.util.spec_from_file_location('st2', HERE / 'igbo_stage2_sections.py')
st2 = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(st2)
AFTER = st2.END

# ══ Section 2: In the classroom ══════════════════════════════════════════════════════════════════════════
P = 'ig-s3b1-'
C1 = topic(P, [
    ('gụọ', 'read', 'lis', None, None),
    ('dee', 'write', 'écris', None, None),
    ('Gụọ akwụkwọ.', 'Read the book.', 'Lis le livre.', None, None),
    ('Dee aha gị.', 'Write your name.', 'Écris ton nom.', None, None),
    ('A na m agụ akwụkwọ.', 'I am reading (studying).', "Je lis (j'étudie).", '"Agụ akwụkwọ" = read books, study.', '« Agụ akwụkwọ » = lire des livres, étudier.'),
    ('A na m ede ihe.', 'I am writing (something).', "J'écris (quelque chose).", None, None),
    ('pensụl', 'pencil', 'crayon', '"Pensụl" comes from English "pencil".', '« Pensụl » vient de l\'anglais « pencil ».'),
    ('nzu', 'chalk', 'craie', None, None),
], [
    (1, school(None, 'Meghee akwụkwọ gị.', 'book', '"Meghee" = open, "akwụkwọ gị" = your book.', '« Meghee » = ouvre, « akwụkwọ gị » = ton livre.')),
    (5, school(None, 'Were nzu, dee aha gị.', 'write', '"Were nzu" = take the chalk, "dee aha gị" = write your name.', '« Were nzu » = prends la craie, « dee aha gị » = écris ton nom.', seated=False, board='clean')),
    (9, school(None, 'Bilie!', 'stand', '"Bilie" = stand up: the teacher calls you to the board.', '« Bilie » = lève-toi : la maîtresse t\'appelle au tableau.')),
    (13, school(None, 'Hichaa bọọdụ.', 'erase', 'Wipe the board for the next lesson.', 'Efface le tableau pour la leçon suivante.', seated=False)),
    (17, school(None, 'Nọdụ ala, gụọ akwụkwọ.', 'sit', 'Sit down and read.', 'Assieds-toi et lis.', seated=False)),
    (20, m(None, 'Ugo whispers from the next bench. What does he say?', 'Ugo chuchote depuis le banc d\'à côté. Que dit-il ?', 'I am reading too!',
           ['I am reading too!', 'I am sleeping!', 'I am eating!', 'I am dancing!'], ['Je lis aussi !', 'Je dors !', 'Je mange !', 'Je danse !'],
           ex='"A na m agụ akwụkwọ" = I am reading, "kwa" = too.', exf='« A na m agụ akwụkwọ » = je lis, « kwa » = aussi.',
           talk=talk('ugo', 'A na m agụ akwụkwọ kwa!', False, 'Ọ dị mma!'))),
])

P = 'ig-s3b2-'
C2 = topic(P, [
    ('Gee ntị!', 'Listen!', 'Écoute !', '"Gee ntị" = give ear: listen.', '« Gee ntị » = donne l\'oreille : écoute.'),
    ('Kwuo ya.', 'Say it.', 'Dis-le.', None, None),
    ('Kwughachi ya.', 'Say it again.', 'Redis-le.', '"Kwughachi" = say again.', '« Kwughachi » = redire.'),
    ('Mechie ọnụ.', 'Close your mouth (be quiet).', 'Ferme la bouche (tais-toi).', '"Mechie ọnụ" = close the mouth: be quiet.', '« Mechie ọnụ » = ferme la bouche : silence.'),
    ('Nwayọọ!', 'Slowly! Gently!', 'Doucement !', None, None),
    ('Kwuo ya ọzọ.', 'Say it once more.', 'Dis-le encore.', '"Ọzọ" = again, another.', '« Ọzọ » = encore, un autre.'),
    ('Zaa ajụjụ.', 'Answer the question.', 'Réponds à la question.', None, None),
    ('Ọ dị mma, ụmụaka.', 'Good, children.', 'Bien, les enfants.', None, None),
], [
    (1, m(None, 'The class is noisy. What does the teacher say?', 'La classe est bruyante. Que dit la maîtresse ?', 'Listen, children!',
          ['Listen, children!', 'Go home, children!', 'Eat, children!', 'Dance, children!'], ['Écoutez, les enfants !', 'Rentrez, les enfants !', 'Mangez, les enfants !', 'Dansez, les enfants !'],
          ex='"Gee nụ ntị" = listen (all of you), "ụmụaka" = children.', exf='« Gee nụ ntị » = écoutez (vous tous), « ụmụaka » = les enfants.')),
    (5, school(None, 'Tụọ aka na bọọdụ, kwuo ya.', 'point', 'Point at the board and say it.', 'Montre le tableau et dis-le.')),
    (9, school(None, 'Bilie, zaa ajụjụ.', 'stand', 'Stand up to answer: "zaa ajụjụ" = answer the question.', 'Lève-toi pour répondre : « zaa ajụjụ » = réponds à la question.')),
    (13, school(None, 'Nọdụ ala, gee ntị.', 'sit', 'Sit and listen.', 'Assieds-toi et écoute.', seated=False)),
    (17, school(None, 'Were akpa gị, ọ bụ oge ezumike.', 'bag', '"Oge ezumike" = break time (rest time): take your bag.', '« Oge ezumike » = la récré (le temps du repos) : prends ton sac.')),
    (20, m(None, 'Ugo answered well. What does the teacher tell him?', 'Ugo a bien répondu. Que lui dit la maîtresse ?', 'Well done! You answered well.',
           ['Well done! You answered well.', 'Be quiet!', 'Say it again!', 'Go home!'], ['Bravo ! Tu as bien répondu.', 'Tais-toi !', 'Redis-le !', 'Rentre !'],
           ex='"Ị zara nke ọma" = you answered well.', exf='« Ị zara nke ọma » = tu as bien répondu.')),
])

P = 'ig-s3b3-'
C3 = topic(P, [
    ('Enwere m ajụjụ.', 'I have a question.', "J'ai une question.", None, None),
    ('Aghọtaghị m.', "I don't understand.", 'Je ne comprends pas.', '"Aghọtara m" = I understand, "aghọtaghị m" = I don\'t understand.', '« Aghọtara m » = je comprends, « aghọtaghị m » = je ne comprends pas.'),
    ('Aghọtara m.', 'I understand.', 'Je comprends.', None, None),
    ('Gịnị bụ … n\'Igbo?', 'What is … in Igbo?', "Comment dit-on … en igbo ?", None, None),
    ('Biko, kwughachi ya.', 'Please, say it again.', "S'il vous plaît, répétez.", None, None),
    ('Ee, nne.', 'Yes, madam.', 'Oui, madame.', '"Nne" = mother: children call a woman teacher "nne" or "Aunty".', '« Nne » = mère : les enfants appellent une maîtresse « nne » ou « Aunty ».'),
    ('Ama m azịza ya.', 'I know the answer.', 'Je connais la réponse.', '"Azịza" = answer.', '« Azịza » = réponse.'),
    ('azịza', 'answer', 'réponse', None, None),
], [
    (1, school(None, 'Ọ bụrụ na ị nwere ajụjụ, bilie.', 'stand', '"Ọ bụrụ na" = if: if you have a question, stand up.', '« Ọ bụrụ na » = si : si tu as une question, lève-toi.')),
    (4, m(None, 'You stand up. What do you tell the teacher?', 'Tu te lèves. Que dis-tu à la maîtresse ?', 'Enwere m ajụjụ.',
          ['Enwere m ajụjụ.', 'Ka chi foo.', 'Ọ bụ ji.', 'Gaa n\'ihu.'])),
    (8, m(None, 'The teacher spoke too fast. What do you say?', 'La maîtresse a parlé trop vite. Que dis-tu ?', 'Biko, kwughachi ya.',
          ['Biko, kwughachi ya.', 'Ama m azịza ya.', 'Mechie ọnụ.', 'Nnọọ.'])),
    (12, school(None, 'Tụọ aka na azịza ya.', 'point', 'Point at the answer on the board.', 'Montre la réponse au tableau.')),
    (16, school(None, 'Dee azịza ya na bọọdụ.', 'write', 'Write the answer on the board.', 'Écris la réponse au tableau.', seated=False, board='clean')),
    (20, m(None, 'You got it right. The teacher smiles. What does she say?', 'Tu as trouvé. La maîtresse sourit. Que dit-elle ?', 'Good! Now you understand.',
           ['Good! Now you understand.', 'No! Sit down.', 'Say it again.', 'Close the door.'], ['Bien ! Maintenant tu comprends.', 'Non ! Assieds-toi.', 'Redis-le.', 'Ferme la porte.'],
           ex='"Ugbu a ị ghọtara" = now you understand.', exf='« Ugbu a ị ghọtara » = maintenant tu comprends.')),
])

P = 'ig-s3b4-'
C4 = topic(P, [
    ('ụlọ akwụkwọ', 'school', 'école', '"Ụlọ akwụkwọ" = house of books: school.', '« Ụlọ akwụkwọ » = maison des livres : école.'),
    ('onye nkụzi', 'teacher', 'enseignant', '"Nkụzi" = teaching: the person who teaches.', '« Nkụzi » = enseignement : la personne qui enseigne.'),
    ('nwa akwụkwọ', 'pupil, student', 'élève', None, None),
    ('oche', 'chair, bench', 'chaise, banc', None, None),
    ('tebụl', 'table, desk', 'table, bureau', None, None),
    ('akpa', 'bag', 'sac', None, None),
    ('bọọdụ', 'the board', 'le tableau', None, None),
    ('klas', 'class, classroom', 'classe', None, None),
], [
    (1, school(None, 'Were akpa gị.', 'bag', 'Take your bag: school starts.', "Prends ton sac : l'école commence.", seated=False)),
    (5, school(None, 'Nọdụ ala n\'oche gị.', 'sit', '"Oche" = bench, chair: sit on your bench.', '« Oche » = banc, chaise : assieds-toi sur ton banc.', seated=False)),
    (9, school(None, 'Tụọ aka na bọọdụ.', 'point', 'Point at the board.', 'Montre le tableau.')),
    (13, m(None, 'A visitor asks Ugo who the woman in front is. What does he answer?', 'Un visiteur demande à Ugo qui est la femme devant. Que répond-il ?', 'She is our teacher.',
           ['She is our teacher.', 'She is a pupil.', 'She is the king.', 'She is a market woman.'], ['C\'est notre maîtresse.', "C'est une élève.", "C'est le roi.", "C'est une marchande."],
           ex='"Ọ bụ onye nkụzi anyị" = she is our teacher.', exf='« Ọ bụ onye nkụzi anyị » = c\'est notre maîtresse.', talk=talk('ugo', 'Ọ bụ onye nkụzi anyị.', False, 'Ọ dị mma!'))),
    (17, school(None, 'Meghee akwụkwọ gị.', 'book', 'Open your book.', 'Ouvre ton livre.')),
    (20, m(None, 'The visitor asks you: "Ị bụ nwa akwụkwọ?" What does he ask?', 'Le visiteur te demande : « Ị bụ nwa akwụkwọ ? » Que demande-t-il ?', 'Are you a pupil?',
           ['Are you a pupil?', 'Are you the teacher?', 'Are you hungry?', 'Are you a dancer?'], ['Es-tu élève ?', "Es-tu l'enseignant ?", 'As-tu faim ?', 'Es-tu danseur ?'])),
])

P = 'ig-s3b6-'
CD = day(P, [
    (1, school(None, 'Ụtụtụ ọma, ụmụaka! Bilie.', 'stand', 'Morning in class: stand up to greet the teacher.', 'Le matin en classe : lève-toi pour saluer la maîtresse.')),
    (4, school(None, 'Nọdụ ala.', 'sit', 'Sit down.', 'Assieds-toi.', seated=False)),
    (7, school(None, 'Meghee akwụkwọ gị, gụọ.', 'book', 'Open your book and read.', 'Ouvre ton livre et lis.')),
    (10, school(None, 'Were nzu, dee aha gị.', 'write', 'Write your name on the board.', 'Écris ton nom au tableau.', seated=False, board='clean')),
    (13, school(None, 'Hichaa bọọdụ.', 'erase', 'Wipe the board.', 'Efface le tableau.', seated=False)),
    (16, m(None, 'The teacher asks something you do not understand. What do you say?', 'La maîtresse demande quelque chose que tu ne comprends pas. Que dis-tu ?',
           'Aghọtaghị m. Biko, kwughachi ya.', ['Aghọtaghị m. Biko, kwughachi ya.', 'Ama m azịza ya.', 'Ka chi foo.', 'Mechie ọnụ.'])),
    (19, school(None, 'Were akpa gị, laa n\'ụlọ.', 'bag', 'School is over: take your bag and go home ("laa n\'ụlọ").', "L'école est finie : prends ton sac et rentre (« laa n'ụlọ »).")),
], [C1, C2, C3, C4])
CR = revision('ig-s3br-', [C1, C2, C3, C4])
CB = boss('ig-s3bf-',
          m(None, 'Class test day! The teacher hands out the papers. What does she say?', 'Jour de contrôle ! La maîtresse distribue les copies. Que dit-elle ?',
            'Listen, read and write your answers.', ['Listen, read and write your answers.', 'Go out and play.', 'Close your books and sleep.', 'Eat your lunch.'],
            ['Écoutez, lisez et écrivez vos réponses.', 'Sortez jouer.', 'Fermez vos livres et dormez.', 'Mangez votre déjeuner.'],
            ex='"Gee nụ ntị, gụọ nụ, dee nụ azịza unu" = listen, read, write your answers (all of you).', exf='« Gee nụ ntị, gụọ nụ, dee nụ azịza unu » = écoutez, lisez, écrivez vos réponses.'),
          m(None, 'You finished the test. What does the teacher write on your paper?', 'Tu as fini le contrôle. Qu\'écrit la maîtresse sur ta copie ?', 'Very good!',
            ['Very good!', 'Try again!', 'See me!', 'Too slow!'], ['Très bien !', 'Recommence !', 'Viens me voir !', 'Trop lent !'],
            ex='"Ọ dị mma nke ukwuu!" = very good!', exf='« Ọ dị mma nke ukwuu ! » = très bien !'),
          [C1, C2, C3, C4], CD)

# ══ Section 3: Numbers 11-20 and age ═════════════════════════════════════════════════════════════════════
TEEN = ['iri na otu', 'iri na abụọ', 'iri na atọ', 'iri na anọ', 'iri na ise', 'iri na isii', 'iri na asaa', 'iri na asatọ', 'iri na itoolu', 'iri abụọ']
TEN_EN = ['eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen', 'twenty']
TEN_FR = ['onze', 'douze', 'treize', 'quatorze', 'quinze', 'seize', 'dix-sept', 'dix-huit', 'dix-neuf', 'vingt']


def teen(k):
    n = 11 + k
    ig = TEEN[k]
    ex = f'"{ig}" = {n}: ' + ('two tens.' if n == 20 else f'ten and {["one","two","three","four","five","six","seven","eight","nine"][k]}.')
    exf = f'« {ig} » = {n} : ' + ('deux dizaines.' if n == 20 else f'dix et {["un","deux","trois","quatre","cinq","six","sept","huit","neuf"][k]}.')
    return (ig, f'{TEN_EN[k]} ({n})', f'{TEN_FR[k]} ({n})', ex, exf)


P = 'ig-s3c1-'
N1 = topic(P, [teen(k) for k in range(5)] + [
    ('iri', 'ten (10)', 'dix (10)', None, None),
    ('na', 'and', 'et', '"Na" = and: "iri na otu" = ten and one = 11.', '« Na » = et : « iri na otu » = dix et un = 11.'),
    ('ọnụ ọgụgụ', 'number, counting', 'nombre, compter', None, None),
], [
    (1, m(None, 'Ugo counts the pupils in class. After ten comes…', 'Ugo compte les élèves. Après dix vient…', 'iri na otu',
          ['iri na otu', 'iri abụọ', 'otu', 'iri na iri'], ex='Ten and one: "iri na otu" = 11.', exf='Dix et un : « iri na otu » = 11.',
          talk=talk('ugo', 'Asatọ, itoolu, iri…', False, 'Iri na otu!'))),
    (5, count(None, 'Nye m ọka iri.', 10, 'woman', 'corn', 'Count to ten first: "ọka iri" = ten corn cobs.', "Compte d'abord jusqu'à dix : « ọka iri » = dix épis.")),
    (9, m(None, 'How do you build twelve?', 'Comment construit-on douze ?', 'ten and two', ['ten and two', 'two tens', 'two and one', 'ten tens'],
          ['dix et deux', 'deux dizaines', 'deux et un', 'dix dizaines'], ex='"Iri na abụọ" = ten and two.', exf='« Iri na abụọ » = dix et deux.')),
    (13, count(None, 'Nye m ọgede itoolu.', 9, 'elder', 'plantain', '"Itoolu" = nine.', '« Itoolu » = neuf.')),
    (17, m(None, 'What is 10 + 5 in Igbo?', 'Combien font 10 + 5 en igbo ?', 'iri na ise', ['iri na ise', 'iri na anọ', 'ise na ise', 'iri abụọ'])),
    (20, m(None, 'Adaeze has fourteen pupils. What does she say?', 'Adaeze a quatorze élèves. Que dit-elle ?', 'I have fourteen pupils.',
           ['I have fourteen pupils.', 'I have four pupils.', 'I have forty pupils.', 'I have no pupils.'],
           ["J'ai quatorze élèves.", "J'ai quatre élèves.", "J'ai quarante élèves.", "Je n'ai pas d'élèves."],
           ex='"Ụmụ akwụkwọ iri na anọ" = fourteen pupils.', exf='« Ụmụ akwụkwọ iri na anọ » = quatorze élèves.',
           talk=talk('ada', 'Enwere m ụmụ akwụkwọ iri na anọ.', False, 'Ọ dị mma!'))),
])

P = 'ig-s3c2-'
N2 = topic(P, [teen(k) for k in range(5, 10)] + [
    ('abụọ', 'two', 'deux', None, None),
    ('itoolu', 'nine', 'neuf', None, None),
    ('Gụọ ọnụ!', 'Count!', 'Compte !', '"Gụọ" = count (and read!).', '« Gụọ » = compte (et lis !).'),
], [
    (1, m(None, 'Obinna counts dancers: sixteen. Which is sixteen?', 'Obinna compte les danseurs : seize. Lequel est seize ?', 'iri na isii',
          ['iri na isii', 'iri na asaa', 'isii', 'iri isii'], talk=talk('obinna', 'Ndị egwu iri na isii!', True, 'Ọ dị mma!'))),
    (5, count(None, 'Nye m ji asatọ.', 8, 'ugo', 'yam', '"Ji asatọ" = eight yams.', '« Ji asatọ » = huit ignames.')),
    (9, m(None, 'What is "iri abụọ"?', 'Que veut dire « iri abụọ » ?', 'twenty (two tens)', ['twenty (two tens)', 'twelve', 'two', 'ten'],
          ['vingt (deux dizaines)', 'douze', 'deux', 'dix'], ex='"Iri abụọ" = two tens = 20. Careful: "iri na abụọ" = 12.', exf='« Iri abụọ » = deux dizaines = 20. Attention : « iri na abụọ » = 12.')),
    (13, count(None, 'Nye m ose asaa.', 7, 'woman', 'pepper', '"Asaa" = seven.', '« Asaa » = sept.')),
    (17, m(None, '"Iri na abụọ" or "iri abụọ": which one is 20?', '« Iri na abụọ » ou « iri abụọ » : lequel fait 20 ?', 'iri abụọ',
           ['iri abụọ', 'iri na abụọ', 'abụọ na iri', 'iri na iri'])),
    (20, m(None, 'Ugo counts to the end. What is his last number?', "Ugo compte jusqu'au bout. Quel est son dernier nombre ?", 'twenty',
           ['twenty', 'twelve', 'nineteen', 'two'], ['vingt', 'douze', 'dix-neuf', 'deux'], talk=talk('ugo', 'Iri na itoolu… iri abụọ!', True, 'Ọ dị mma!'))),
])

P = 'ig-s3c3-'
N3 = topic(P, [
    ('Afọ ole ka ị dị?', 'How old are you?', 'Quel âge as-tu ?', '"Afọ" = year, "ole" = how many: how many years are you?', '« Afọ » = année, « ole » = combien : combien d\'années as-tu ?'),
    ('Adị m afọ iri.', 'I am ten years old.', "J'ai dix ans.", None, None),
    ('Adị m afọ iri na abụọ.', 'I am twelve years old.', "J'ai douze ans.", None, None),
    ('afọ', 'year (also: belly)', 'année (aussi : ventre)', None, None),
    ('ụbọchị ọmụmụ', 'birthday', 'anniversaire', '"Ụbọchị ọmụmụ" = day of birth.', '« Ụbọchị ọmụmụ » = jour de naissance.'),
    ('Ụbọchị ọmụmụ ọma!', 'Happy birthday!', 'Joyeux anniversaire !', None, None),
    ('okenye', 'elder, older person', 'aîné, plus âgé', None, None),
    ('nwata', 'young one, child', 'jeune, enfant', None, None),
], [
    (1, m(None, 'Adaeze asks the new pupil something. What?', 'Adaeze demande quelque chose au nouvel élève. Quoi ?', 'How old are you?',
          ['How old are you?', 'Where do you live?', 'What is this?', 'Are you hungry?'], ['Quel âge as-tu ?', 'Où habites-tu ?', "Qu'est-ce que c'est ?", 'As-tu faim ?'],
          talk=talk('ada', 'Afọ ole ka ị dị?', False, 'Ọ dị mma!'))),
    (5, m(None, 'You are eleven. Answer Adaeze.', 'Tu as onze ans. Réponds à Adaeze.', 'Adị m afọ iri na otu.',
          ['Adị m afọ iri na otu.', 'Adị m afọ otu.', 'Adị m afọ iri abụọ.', 'Adị m iri.'])),
    (9, count(None, 'Ọ bụ ụbọchị ọmụmụ m! Nye m ọka isii.', 6, 'ugo', 'corn', "It is Ugo's birthday: he buys six corn cobs for his friends.", "C'est l'anniversaire d'Ugo : il achète six épis pour ses amis.")),
    (12, m(None, "It is Ugo's birthday. What do you tell him?", "C'est l'anniversaire d'Ugo. Que lui dis-tu ?", 'Ụbọchị ọmụmụ ọma!',
           ['Ụbọchị ọmụmụ ọma!', 'Ka chi foo!', 'Ndo!', 'Daalụ ọrụ!'])),
    (16, m(None, 'Ichie is eighty. Who is older, you or Ichie?', 'Ichie a quatre-vingts ans. Qui est le plus âgé, toi ou Ichie ?', 'Ichie (the okenye)',
           ['Ichie (the okenye)', 'You (the okenye)', 'Nobody', 'The goat'], ['Ichie (l\'okenye)', 'Toi (l\'okenye)', 'Personne', 'La chèvre'],
           ex='"Okenye" = an older person, "nwata" = a young one.', exf='« Okenye » = une personne âgée, « nwata » = un jeune.')),
    (20, m(None, 'Ichie laughs and says something about age. What?', "Ichie rit et dit quelque chose sur l'âge. Quoi ?", 'A child grows, an elder is wise.',
           ['A child grows, an elder is wise.', 'Children must never grow.', 'Elders know nothing.', 'Age does not matter at all.'],
           ['Un enfant grandit, un ancien est sage.', 'Les enfants ne doivent jamais grandir.', 'Les anciens ne savent rien.', "L'âge ne compte pas du tout."],
           ex='"Nwata na-eto, okenye maara ihe" = a child grows, an elder knows (things).', exf='« Nwata na-eto, okenye maara ihe » = un enfant grandit, un ancien sait.',
           talk=talk('elder', 'Nwata na-eto, okenye maara ihe.', False, 'Ise!'))),
])

P = 'ig-s3c4-'
N4 = topic(P, [
    ('Ego ole ka ọ bụ?', 'How much is it?', 'Combien ça coûte ?', None, None),
    ('Ọ bụ naira iri.', 'It is ten naira.', 'Ça fait dix nairas.', None, None),
    ('Ọ bụ naira iri na ise.', 'It is fifteen naira.', 'Ça fait quinze nairas.', None, None),
    ('Ọ bụ naira iri abụọ.', 'It is twenty naira.', 'Ça fait vingt nairas.', None, None),
    ('Nye m ọka ise.', 'Give me five corn cobs.', 'Donne-moi cinq épis.', None, None),
    ('Ọ zuola.', 'That is enough.', 'Ça suffit.', '"Ọ zuola" = it is enough.', '« Ọ zuola » = ça suffit.'),
    ('Tinye otu ọzọ.', 'Add one more.', 'Ajoute-en un.', '"Tinye" = put, add, "otu ọzọ" = one more.', '« Tinye » = mets, ajoute, « otu ọzọ » = un de plus.'),
    ('ego', 'money', 'argent', None, None),
], [
    (1, sell(None, 'Biko, nye m ọgede.', 'plantain', 'woman', ['corn', 'pepper', 'yam'], 'You help at the stall again: give the plantain.', "Tu aides encore à l'étal : donne la banane plantain.")),
    (4, count(None, 'Nye m ọka ise.', 5, 'ugo', 'corn', '"Ọka ise" = five corn cobs.', '« Ọka ise » = cinq épis.')),
    (8, sell(None, 'Were ego.', 'money', 'ugo', ['corn', 'plantain', 'pepper'], 'Ugo pays: take the money.', "Ugo paie : prends l'argent.")),
    (11, count(None, 'Nye m ji atọ. Tinye otu ọzọ!', 4, 'elder', 'yam', 'Three yams, then one more: four.', 'Trois ignames, puis une de plus : quatre.')),
    (14, m(None, 'Ichie asks the price. Twenty naira. What do you say?', 'Ichie demande le prix. Vingt nairas. Que dis-tu ?', 'Ọ bụ naira iri abụọ.',
           ['Ọ bụ naira iri abụọ.', 'Ọ bụ naira iri na abụọ.', 'Ọ bụ naira abụọ.', 'Ọ zuola.'], talk=talk('elder', 'Ego ole ka ọ bụ?', False, 'Ọ dị mma!'))),
    (17, count(None, 'Nye m ose iri.', 10, 'woman', 'pepper', '"Ose iri" = ten peppers.', '« Ose iri » = dix piments.')),
    (20, sell(None, 'Were ego gị, daalụ!', 'money', 'woman', ['pepper', 'yam', 'corn'], 'Take your money: a good day at the stall!', "Prends ton argent : une bonne journée à l'étal !")),
])

P = 'ig-s3c6-'
ND = day(P, [
    (1, m(None, 'Market day after school. Adaeze needs help counting. What does she say?', "Jour de marché après l'école. Adaeze a besoin d'aide pour compter. Que dit-elle ?",
          'Come and count with me!', ['Come and count with me!', 'Go and sleep!', 'Wipe the board!', 'Close the door!'],
          ['Viens compter avec moi !', 'Va dormir !', 'Efface le tableau !', 'Ferme la porte !'], talk=talk('ada', 'Bịa gụọ ọnụ ya na m!', True, 'Ọ dị mma!'))),
    (4, count(None, 'Nye m ọka asaa.', 7, 'ugo', 'corn', 'Seven corn cobs.', 'Sept épis.')),
    (7, sell(None, 'Were ego.', 'money', 'ugo', ['corn', 'pepper', 'yam'], 'Take the money.', "Prends l'argent.")),
    (10, count(None, 'Nye m ọgede iri.', 10, 'elder', 'plantain', 'Ten plantains for the elders.', 'Dix bananes plantains pour les anciens.')),
    (13, m(None, 'Ugo turns twelve today. How does he say it?', "Ugo a douze ans aujourd'hui. Comment le dit-il ?", 'Adị m afọ iri na abụọ.',
           ['Adị m afọ iri na abụọ.', 'Adị m afọ iri abụọ.', 'Adị m afọ abụọ.', 'Adị m iri.'])),
    (16, count(None, 'Nye m ji ise.', 5, 'woman', 'yam', 'Five yams.', 'Cinq ignames.')),
    (19, sell(None, 'Daalụ! Were ego gị.', 'money', 'woman', ['plantain', 'pepper', 'corn'], 'Adaeze pays you for your help.', "Adaeze te paie pour ton aide.")),
], [N1, N2, N3, N4])
NR = revision('ig-s3cr-', [N1, N2, N3, N4])
NB = boss('ig-s3cf-',
          m(None, 'Number test! The teacher writes 17 on the board. What is it in Igbo?', 'Contrôle de nombres ! La maîtresse écrit 17 au tableau. Comment le dit-on en igbo ?',
            'iri na asaa', ['iri na asaa', 'iri asaa', 'asaa', 'iri na isii']),
          m(None, 'You counted everything right. What does the teacher say?', 'Tu as tout compté juste. Que dit la maîtresse ?', 'You can count! Well done.',
            ['You can count! Well done.', 'You cannot count.', 'Count again tomorrow.', 'Go to the market.'],
            ['Tu sais compter ! Bravo.', 'Tu ne sais pas compter.', 'Recompte demain.', 'Va au marché.'],
            ex='"Ị ma ịgụ ọnụ!" = you know how to count!', exf='« Ị ma ịgụ ọnụ ! » = tu sais compter !'),
          [N1, N2, N3, N4], ND)

SECTIONS = {
    2: [('ig-s3b-1', 'Gụọ na dee: read and write', 'Gụọ na dee : lire et écrire', C1),
        ('ig-s3b-2', 'Gee ntị: listen and speak', 'Gee ntị : écouter et parler', C2),
        ('ig-s3b-3', 'Enwere m ajụjụ: asking the teacher', 'Enwere m ajụjụ : demander à la maîtresse', C3),
        ('ig-s3b-4', 'Ihe dị na klas: school things', 'Ihe dị na klas : les choses de la classe', C4),
        ('ig-s3b-5', 'Revision: the classroom chest', 'Révision : le coffre de la classe', CR),
        ('ig-s3b-6', 'Otu ụbọchị na klas: a school day', 'Otu ụbọchị na klas : une journée de classe', CD),
        ('ig-s3b-7', 'Ule klas: the class test', 'Ule klas : le contrôle', CB)],
    3: [('ig-s3c-1', 'Iri na otu: 11 to 15', 'Iri na otu : 11 à 15', N1),
        ('ig-s3c-2', 'Iri abụọ: 16 to 20', 'Iri abụọ : 16 à 20', N2),
        ('ig-s3c-3', 'Afọ ole ka ị dị? How old are you', 'Afọ ole ka ị dị ? Quel âge as-tu', N3),
        ('ig-s3c-4', 'Counting at the stall', "Compter à l'étal", N4),
        ('ig-s3c-5', 'Revision: the number chest', 'Révision : le coffre des nombres', NR),
        ('ig-s3c-6', 'Ụbọchị ahịa: counting day', 'Ụbọchị ahịa : jour de comptes', ND),
        ('ig-s3c-7', 'Ule ọnụ ọgụgụ: the number test', 'Ule ọnụ ọgụgụ : le contrôle des nombres', NB)],
}
CAST2 = [('ugo', 'A na m agụ akwụkwọ!', 'I am reading!', 'Je lis !', 'Read and write in class', 'Lis et écris en classe'),
         ('ada', 'Gee nụ ntị!', 'Listen, everyone!', 'Écoutez tous !', 'Listen and speak', 'Écoute et parle'),
         ('ugo', 'Enwere m ajụjụ.', 'I have a question.', "J'ai une question.", 'Ask the teacher', 'Demande à la maîtresse'),
         ('obinna', 'Ọ bụ onye nkụzi anyị.', 'She is our teacher.', "C'est notre maîtresse.", 'Name the things in class', 'Nomme les choses de la classe'),
         (None, 'Meghee akpati!', 'Open the chest!', 'Ouvre le coffre !', 'Revise the classroom words', 'Révise les mots de la classe'),
         ('ugo', 'Ụtụtụ ọma, ụmụaka!', 'Good morning, children!', 'Bonjour, les enfants !', 'A whole school day', "Toute une journée d'école"),
         ('ada', 'Ule klas taa!', 'Class test today!', "Contrôle aujourd'hui !", 'Pass the class test', 'Réussis le contrôle')]
CAST3 = [('ugo', 'Iri na otu, iri na abụọ…', 'Eleven, twelve…', 'Onze, douze…', 'Count from 11 to 15', 'Compte de 11 à 15'),
         ('obinna', 'Ndị egwu iri na isii!', 'Sixteen dancers!', 'Seize danseurs !', 'Count from 16 to 20', 'Compte de 16 à 20'),
         ('ada', 'Afọ ole ka ị dị?', 'How old are you?', 'Quel âge as-tu ?', 'Say how old you are', 'Dis ton âge'),
         ('ada', 'Ego ole ka ọ bụ?', 'How much is it?', 'Combien ça coûte ?', 'Count at the food stall', "Compte à l'étal"),
         (None, 'Meghee akpati!', 'Open the chest!', 'Ouvre le coffre !', 'Revise the numbers', 'Révise les nombres'),
         ('ada', 'Bịa gụọ ọnụ ya na m!', 'Come and count with me!', 'Viens compter avec moi !', 'A counting day at the market', 'Une journée de comptes au marché'),
         ('ichie', 'Ị ma ịgụ ọnụ?', 'Can you count?', 'Sais-tu compter ?', 'Pass the number test', 'Réussis le contrôle des nombres')]

if __name__ == '__main__':
    kit.write(START, END, AFTER, 3, SECTIONS)
    kit.casts(3, 2, CAST2)
    kit.casts(3, 3, CAST3)
