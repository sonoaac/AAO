"""Igbo stage 2 (The Elder's Obi), sections 2-3 (12/09). Section 1 "Polite & Formal Speech" = the original 7 lessons.
Section 2 "Ajụjụ: questions and answers": who / what, where, when / how many, why / what happened.
Section 3 "Ilu: wise words": the proverbs elders use (Ilu bụ mmanụ e ji eri okwu; Egbe bere, ugo bere; Onye ajụjụ
anaghị efu ụzọ; Onye aghala nwanne ya; Nwata kwọọ aka, o soro okenye rie nri; Onye wetara ọjị wetara ndụ).
Re-run:  python art/lessons/igbo_stage2_sections.py        Native review needed for every Igbo line."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('kit', HERE / 'igbo_section_kit.py')
kit = importlib.util.module_from_spec(spec); spec.loader.exec_module(kit)
m, ty, talk, obi, road, count = kit.m, kit.ty, kit.talk, kit.obi, kit.road, kit.count
topic, day, revision, boss = kit.topic, kit.day, kit.revision, kit.boss
START, END = '  // >>> stage-2 sections (art/lessons/igbo_stage2_sections.py)', '  // <<< stage-2 sections'
AFTER = kit.s1x.END


def yams(i, line, n, npc, ex, exf):
    return count(i, line, n, npc, 'yam', ex, exf, scene='obi')


# ══ Section 2: Ajụjụ, questions and answers ═══════════════════════════════════════════════════════════════
P = 'ig-s2b1-'
Q1 = topic(P, [
    ('Onye?', 'Who?', 'Qui ?', None, None),
    ('Gịnị?', 'What?', 'Quoi ?', None, None),
    ('nke a', 'this (one)', 'ceci, celui-ci', None, None),
    ('nke ahụ', 'that (one)', 'cela, celui-là', None, None),
    ('Gịnị bụ nke a?', 'What is this?', "Qu'est-ce que c'est ?", '"Gịnị" = what, "bụ" = is, "nke a" = this.', '« Gịnị » = quoi, « bụ » = est, « nke a » = ceci.'),
    ('Onye bụ nke ahụ?', 'Who is that?', 'Qui est-ce, là-bas ?', '"Onye" = who, "nke ahụ" = that one.', '« Onye » = qui, « nke ahụ » = celui-là.'),
    ('Ọ bụ ji.', 'It is a yam.', "C'est une igname.", '"Ọ bụ" = it is.', '« Ọ bụ » = c\'est.'),
    ('Ọ bụ Ichie.', 'It is Ichie.', "C'est Ichie.", None, None),
], [
    (1, m(None, 'Ugo holds something up in the Obi. What does he ask?', "Ugo montre quelque chose dans l'Obi. Que demande-t-il ?", 'What is this?',
          ['What is this?', 'Who is that?', 'Where is it?', 'When is it?'], ["Qu'est-ce que c'est ?", 'Qui est-ce ?', 'Où est-ce ?', 'Quand ?'],
          talk=talk('ugo', 'Gịnị bụ nke a?', True, 'Ọ bụ ọjị!'))),
    (5, obi(None, 'Weta ọjị ahụ.', 'kola', 'elder', ['water', 'yam', 'sit'],
            '"Ahụ" = that: bring that kola.', '« Ahụ » = ce, cette (là-bas) : apporte cette kola.')),
    (9, m(None, 'A visitor looks at you. What does Ichie ask him?', 'Un visiteur te regarde. Que lui demande Ichie ?', 'Do you know who this is?',
          ['Do you know who this is?', 'What is your name?', 'Are you hungry?', 'Where is the market?'],
          ['Sais-tu qui est-ce ?', "Comment t'appelles-tu ?", 'As-tu faim ?', 'Où est le marché ?'],
          ex='"Ị ma onye nke a bụ?" = do you know who this is? "ma" = know.', exf='« Ị ma onye nke a bụ ? » = sais-tu qui est-ce ? « ma » = savoir.',
          talk=talk('elder', 'Ị ma onye nke a bụ?', False, 'Ọ bụ nwa m!'))),
    (13, obi(None, 'Gịnị ka ị na-eme? Bịa ebe a!', 'come', 'woman', ['sit', 'dance', 'kola'],
             '"Gịnị ka ị na-eme?" = what are you doing? Come here!', '« Gịnị ka ị na-eme ? » = que fais-tu ? Viens ici !')),
    (17, yams(None, 'Weta ji anọ.', 4, 'elder', '"Ji anọ" = four yams.', '« Ji anọ » = quatre ignames.')),
    (20, m(None, 'Ugo opens the basket. What is inside?', 'Ugo ouvre le panier. Que contient-il ?', 'It is a yam!',
           ['It is a yam!', 'It is Ichie!', 'It is water!', 'It is a dog!'], ["C'est une igname !", "C'est Ichie !", "C'est de l'eau !", "C'est un chien !"],
           talk=talk('ugo', 'Ọ bụ ji!', True, 'Ee!'))),
])

P = 'ig-s2b2-'
Q2 = topic(P, [
    ('Ebee?', 'Where?', 'Où ?', None, None),
    ('ebe a', 'here', 'ici', None, None),
    ('ebe ahụ', 'there', 'là-bas', None, None),
    ('Ebee ka ị bi?', 'Where do you live?', 'Où habites-tu ?', '"Ebee ka" = where, "ị bi" = you live.', '« Ebee ka » = où, « ị bi » = tu habites.'),
    ('Ebee ka ị na-aga?', 'Where are you going?', 'Où vas-tu ?', '"Ị na-aga" = you are going.', '« Ị na-aga » = tu vas.'),
    ('A na m aga ahịa.', 'I am going to the market.', 'Je vais au marché.', '"A na m aga" = I am going.', '« A na m aga » = je vais.'),
    ('Ebee ka ọ dị?', 'Where is it?', 'Où est-ce ?', None, None),
    ("Ọ dị n'ụlọ.", 'It is in the house.', "C'est dans la maison.", '"N\'ụlọ" = in the house (na + ụlọ).', '« N\'ụlọ » = dans la maison (na + ụlọ).'),
], [
    (1, m(None, 'Adaeze sees you on the path with a basket. What does she ask?', 'Adaeze te voit sur le chemin avec un panier. Que demande-t-elle ?',
          'Where are you going?', ['Where are you going?', 'Where do you live?', 'What is this?', 'Who are you?'],
          ['Où vas-tu ?', 'Où habites-tu ?', "Qu'est-ce que c'est ?", 'Qui es-tu ?'],
          talk=talk('ada', 'Ebee ka ị na-aga?', True, 'Ọ dị mma!'))),
    (4, road(None, "Ahịa dị n'ihu. Gaa n'ihu!", 'straight', '"N\'ihu" = ahead: the market is straight on.', '« N\'ihu » = devant : le marché est tout droit.')),
    (8, road(None, "Ụlọ dị n'aka ekpe. Gaa n'aka ekpe!", 'left', 'Home is on the left: "aka ekpe" = left hand.', 'La maison est à gauche : « aka ekpe » = main gauche.')),
    (12, obi(None, 'Bịa ebe a!', 'come', 'woman', ['sit', 'left', 'water'], '"Ebe a" = here: come here.', '« Ebe a » = ici : viens ici.', seated=True)),
    (15, road(None, "Ụlọ akwụkwọ dị n'aka nri. Gaa!", 'right', 'The school is on the right: "aka nri" = right hand.', "L'école est à droite : « aka nri » = main droite.")),
    (18, obi(None, 'Nọdụ ala ebe a, nwa m.', 'sit', 'elder', ['stand', 'right', 'dance'], 'Sit here ("ebe a").', 'Assieds-toi ici (« ebe a »).')),
    (20, m(None, 'Ichie asks a new pupil a question. What?', 'Ichie pose une question à un nouvel élève. Laquelle ?', 'Where do you live?',
           ['Where do you live?', 'Where are you going?', 'When will you come?', 'What happened?'],
           ['Où habites-tu ?', 'Où vas-tu ?', 'Quand viendras-tu ?', "Qu'est-ce qui s'est passé ?"],
           talk=talk('elder', 'Ebee ka ị bi, nwa m?', False, 'Ọ dị mma!'))),
])

P = 'ig-s2b3-'
Q3 = topic(P, [
    ('Olee mgbe?', 'When?', 'Quand ?', '"Mgbe" = time, moment: "olee mgbe" = which time, when.', '« Mgbe » = moment : « olee mgbe » = quel moment, quand.'),
    ('Ole?', 'How many? How much?', 'Combien ?', None, None),
    ('Ji ole?', 'How many yams?', "Combien d'ignames ?", None, None),
    ('Olee mgbe ị ga-abịa?', 'When will you come?', 'Quand viendras-tu ?', '"Ị ga-abịa" = you will come.', '« Ị ga-abịa » = tu viendras.'),
    ('Aga m abịa echi.', 'I will come tomorrow.', 'Je viendrai demain.', None, None),
    ('mgbe niile', 'always', 'toujours', '"Mgbe niile" = all the time, always.', '« Mgbe niile » = tout le temps, toujours.'),
    ('mgbe ụfọdụ', 'sometimes', 'parfois', '"Ụfọdụ" = some: "mgbe ụfọdụ" = some times.', '« Ụfọdụ » = certains : « mgbe ụfọdụ » = parfois.'),
    ('Ego ole?', 'How much money?', "Combien d'argent ?", None, None),
], [
    (1, m(None, 'Ichie sees you leaving the Obi. What does he ask?', "Ichie te voit quitter l'Obi. Que demande-t-il ?", 'When will you come again?',
          ['When will you come again?', 'Where do you live?', 'Who is that?', 'Why are you sad?'],
          ['Quand reviendras-tu ?', 'Où habites-tu ?', 'Qui est-ce ?', 'Pourquoi es-tu triste ?'],
          ex='"Ọzọ" = again: "olee mgbe ị ga-abịa ọzọ?" = when will you come again?', exf='« Ọzọ » = encore : « olee mgbe ị ga-abịa ọzọ ? » = quand reviendras-tu ?',
          talk=talk('elder', 'Olee mgbe ị ga-abịa ọzọ?', False, 'Ọ dị mma!'))),
    (5, yams(None, 'Weta ji abụọ.', 2, 'elder', '"Ji abụọ" = two yams.', '« Ji abụọ » = deux ignames.')),
    (9, yams(None, 'Anyị chọrọ ji ise.', 5, 'woman', '"Anyị chọrọ" = we need, "ji ise" = five yams.', '« Anyị chọrọ » = il nous faut, « ji ise » = cinq ignames.')),
    (13, obi(None, 'Weta ọjị ugbu a.', 'kola', 'elder', ['water', 'sit', 'left'], '"Ugbu a" = now: bring the kola now.', '« Ugbu a » = maintenant : apporte la kola maintenant.')),
    (17, yams(None, 'Ji ole ka ị nwere? Nye m ji atọ.', 3, 'ugo', '"Ji ole?" = how many yams? "Nye m ji atọ" = give me three yams.', '« Ji ole ? » = combien d\'ignames ? « Nye m ji atọ » = donne-moi trois ignames.')),
    (20, m(None, 'Ichie answers your "When?". What does he say?', 'Ichie répond à ton « Quand ? ». Que dit-il ?', 'Come tomorrow, my child.',
           ['Come tomorrow, my child.', 'Come yesterday, my child.', 'Never come, my child.', 'Go to the market, my child.'],
           ['Viens demain, mon enfant.', 'Viens hier, mon enfant.', 'Ne viens jamais, mon enfant.', 'Va au marché, mon enfant.'],
           talk=talk('elder', 'Bịa echi, nwa m.', True, 'Ka ọ dị echi!'))),
])

P = 'ig-s2b4-'
Q4 = topic(P, [
    ('Gịnị mere?', 'What happened?', "Qu'est-ce qui s'est passé ?", None, None),
    ('Maka gịnị?', 'Why?', 'Pourquoi ?', '"Maka gịnị" = for what: why?', '« Maka gịnị » = pour quoi : pourquoi ?'),
    ("n'ihi na", 'because', 'parce que', None, None),
    ('Ọ dịghị ihe mere.', 'Nothing happened.', "Il ne s'est rien passé.", '"Ọ dịghị ihe" = there is nothing.', '« Ọ dịghị ihe » = il n\'y a rien.'),
    ('Ama m.', 'I know.', 'Je sais.', None, None),
    ('Amaghị m.', "I don't know.", 'Je ne sais pas.', '"-ghị" makes it negative: ama m (I know) → amaghị m (I don\'t know).', '« -ghị » met à la forme négative : ama m (je sais) → amaghị m (je ne sais pas).'),
    ('Ọ bụ eziokwu.', 'It is true.', "C'est vrai.", '"Eziokwu" = truth (true word).', '« Eziokwu » = vérité (parole vraie).'),
    ('Ike gwụrụ m.', 'I am tired.', 'Je suis fatigué.', None, None),
], [
    (1, m(None, 'You sit alone looking sad. Obinna comes. What does he ask?', 'Tu es assis seul, triste. Obinna arrive. Que demande-t-il ?', 'What happened?',
          ['What happened?', 'Where do you live?', 'How many yams?', 'What is this?'], ["Qu'est-ce qui s'est passé ?", 'Où habites-tu ?', "Combien d'ignames ?", "Qu'est-ce que c'est ?"],
          talk=talk('obinna', 'Gịnị mere?', False, 'Ọ dị mma!'))),
    (5, m(None, 'You tell Obinna why you are sad. What do you say?', 'Tu dis à Obinna pourquoi tu es triste. Que dis-tu ?', 'Because I am tired.',
          ['Because I am tired.', 'Because it is true.', 'Because I know.', 'Because it is here.'],
          ['Parce que je suis fatigué.', "Parce que c'est vrai.", 'Parce que je sais.', "Parce que c'est ici."],
          ex='"N\'ihi na ike gwụrụ m" = because I am tired.', exf='« N\'ihi na ike gwụrụ m » = parce que je suis fatigué.')),
    (8, obi(None, 'Bilie, ka anyị gbaa egwu!', 'stand', 'obinna', ['sit', 'kola', 'water'],
            'Obinna cheers you up: "bilie" = get up, "ka anyị gbaa egwu" = let us dance.', 'Obinna te remonte le moral : « bilie » = lève-toi, « ka anyị gbaa egwu » = dansons.', seated=True)),
    (11, obi(None, 'Biko, nyere m aka.', 'basket', 'woman', ['water', 'dance', 'sit'],
             'Adaeze dropped her basket: help her.', 'Adaeze a fait tomber son panier : aide-la.')),
    (14, m(None, 'Ugo asks you a hard question. You have no idea. What do you say?', 'Ugo te pose une question difficile. Tu n\'en as aucune idée. Que dis-tu ?',
           'Amaghị m.', ['Amaghị m.', 'Ama m.', 'Ọ bụ ji.', 'Ebee?'], talk=talk('ugo', 'Gịnị bụ aha nna nna m?', False, 'Ọ dị mma!'))),
    (17, obi(None, 'Bịa gbaa egwu!', 'dance', 'obinna', ['come', 'sit', 'left'], 'Dance with Obinna!', 'Danse avec Obinna !')),
    (20, m(None, 'Obinna smiles. Why is he happy?', 'Obinna sourit. Pourquoi est-il content ?', 'Because you came!',
           ['Because you came!', 'Because it is raining!', 'Because he is tired!', 'Because the yam is small!'],
           ['Parce que tu es venu !', 'Parce qu\'il pleut !', 'Parce qu\'il est fatigué !', "Parce que l'igname est petite !"],
           ex='"Obi dị m ụtọ" = I am happy (my heart is sweet), "n\'ihi na ị bịara" = because you came.',
           exf='« Obi dị m ụtọ » = je suis content (mon cœur est doux), « n\'ihi na ị bịara » = parce que tu es venu.',
           talk=talk('obinna', "Obi dị m ụtọ n'ihi na ị bịara!", True, 'Daalụ!'))),
])

P = 'ig-s2b6-'
QD = day(P, [
    (1, m(None, 'The elders meet at the Obi and ask the young ones questions. Ichie starts.', "Les anciens se réunissent à l'Obi et posent des questions aux jeunes. Ichie commence.",
          'Who are you, and where do you live?', ['Who are you, and where do you live?', 'Why are you late?', 'How many yams are there?', 'What is this?'],
          ['Qui es-tu, et où habites-tu ?', 'Pourquoi es-tu en retard ?', "Combien d'ignames y a-t-il ?", "Qu'est-ce que c'est ?"],
          talk=talk('elder', 'Onye bụ gị? Ebee ka ị bi?', True, 'Ọ dị mma!'))),
    (4, obi(None, 'Nọdụ ala.', 'sit', 'elder', ['stand', 'dance', 'left'], 'Sit with the elders.', 'Assieds-toi avec les anciens.')),
    (7, yams(None, 'Ji ole dị n\'oba? Weta ji isii.', 6, 'elder', '"Oba" = barn, "ji isii" = six yams.', '« Oba » = grange, « ji isii » = six ignames.')),
    (10, obi(None, 'Weta ọjị, nwa m.', 'kola', 'elder', ['water', 'yam', 'sit'], 'Kola for the elders.', 'La kola pour les anciens.')),
    (13, road(None, "Ugo, gaa n'ahịa. Ọ dị n'ihu.", 'straight', 'Ugo is sent to the market: straight ahead.', 'Ugo est envoyé au marché : tout droit.')),
    (16, m(None, 'Ugo comes back late. Ichie asks…', 'Ugo revient en retard. Ichie demande…', 'Why are you late?',
           ['Why are you late?', 'Where are you going?', 'Who is that?', 'How much is it?'], ['Pourquoi es-tu en retard ?', 'Où vas-tu ?', 'Qui est-ce ?', 'Combien ça coûte ?'],
           ex='"Maka gịnị" = why, "i ji abịa n\'azụ" = you come late (behind).', exf='« Maka gịnị » = pourquoi, « i ji abịa n\'azụ » = tu arrives en retard.',
           talk=talk('elder', "Maka gịnị i ji abịa n'azụ?", False, 'Ọ dị mma!'))),
    (19, obi(None, 'Bilie, gbaa egwu!', 'stand', 'obinna', ['sit', 'kola', 'water'], 'The questions are over: get up and dance.', 'Les questions sont finies : lève-toi et danse.', seated=True)),
], [Q1, Q2, Q3, Q4])
QR = revision('ig-s2br-', [Q1, Q2, Q3, Q4])
QB = boss('ig-s2bf-',
          m(None, "Ichie's question test. He looks at you and asks…", "L'épreuve des questions d'Ichie. Il te regarde et demande…", 'Are you ready? I have questions.',
            ['Are you ready? I have questions.', 'Go home, it is late.', 'Bring me water.', 'Who is your father?'],
            ['Es-tu prêt ? J\'ai des questions.', 'Rentre, il est tard.', "Apporte-moi de l'eau.", 'Qui est ton père ?'],
            ex='"Ị dịla njikere?" = are you ready? "Enwere m ajụjụ" = I have questions.', exf='« Ị dịla njikere ? » = es-tu prêt ? « Enwere m ajụjụ » = j\'ai des questions.',
            talk=talk('elder', 'Ị dịla njikere? Enwere m ajụjụ.', True, 'Ee!')),
          m(None, 'You answered every question. What does Ichie say?', 'Tu as répondu à toutes les questions. Que dit Ichie ?', 'You answered them all! Well done.',
            ['You answered them all! Well done.', 'You know nothing!', 'Come back yesterday.', 'Who are you?'],
            ['Tu as tout répondu ! Bravo.', 'Tu ne sais rien !', 'Reviens hier.', 'Qui es-tu ?'],
            ex='"Ị zaala ha niile" = you have answered them all ("zaa" = answer).', exf='« Ị zaala ha niile » = tu as tout répondu (« zaa » = répondre).',
            talk=talk('elder', 'Ị zaala ha niile! Ị meela.', True, 'Daalụ, Nna anyị!')),
          [Q1, Q2, Q3, Q4], QD)

# ══ Section 3: Ilu, wise words ═══════════════════════════════════════════════════════════════════════════
P = 'ig-s2c1-'
W1 = topic(P, [
    ('ilu', 'proverb', 'proverbe', '"Ilu" = proverb, a wise saying. (It also means bitter!)', '« Ilu » = proverbe, une parole sage. (Ça veut aussi dire amer !)'),
    ('mmanụ', 'oil (palm oil)', 'huile (de palme)', None, None),
    ('okwu', 'words, speech', 'paroles, discours', None, None),
    ('amamihe', 'wisdom', 'sagesse', None, None),
    ('okenye', 'elder, old person', 'aîné, personne âgée', None, None),
    ('Gee ntị!', 'Listen!', 'Écoute !', '"Gee ntị" = give ear: listen.', '« Gee ntị » = donne l\'oreille : écoute.'),
    ('Gịnị ka ọ pụtara?', 'What does it mean?', "Qu'est-ce que ça veut dire ?", '"Ọ pụtara" = it means.', '« Ọ pụtara » = ça veut dire.'),
    ('akụkọ', 'story, news', 'histoire, nouvelles', None, None),
], [
    (1, m(None, 'Ichie talks with the elders and uses a saying. What is he saying?', 'Ichie parle avec les anciens et cite un dicton. Que dit-il ?',
          'Proverbs are the palm oil with which words are eaten.', ['Proverbs are the palm oil with which words are eaten.', 'Palm oil is too expensive today.',
          'Words are better than food.', 'Eat your yam with oil.'],
          ["Les proverbes sont l'huile de palme avec laquelle on mange les paroles.", "L'huile de palme est trop chère aujourd'hui.", 'Les paroles valent mieux que la nourriture.', "Mange ton igname avec de l'huile."],
          ex='"Ilu bụ mmanụ e ji eri okwu": yam tastes better with palm oil, and talk goes down better with proverbs. Chinua Achebe made it famous.',
          exf='« Ilu bụ mmanụ e ji eri okwu » : l\'igname passe mieux avec l\'huile, la parole passe mieux avec des proverbes. Chinua Achebe l\'a rendu célèbre.',
          talk=talk('elder', 'Ilu bụ mmanụ e ji eri okwu.', False, 'Ise!'))),
    (5, obi(None, 'Nọdụ ala, gee ntị.', 'sit', 'elder', ['stand', 'dance', 'left'], 'Sit and listen: the elder is speaking.', "Assieds-toi et écoute : l'aîné parle.")),
    (9, m(None, 'Why do elders use proverbs?', 'Pourquoi les aînés utilisent-ils des proverbes ?', 'To say a lot in a few wise words',
          ['To say a lot in a few wise words', 'Because they forgot the words', 'To hide from children', 'To sing at night'],
          ['Pour dire beaucoup en peu de mots sages', "Parce qu'ils ont oublié les mots", 'Pour se cacher des enfants', 'Pour chanter la nuit'])),
    (13, obi(None, 'Weta ọjị ka anyị kwuo okwu.', 'kola', 'elder', ['water', 'yam', 'sit'],
             '"Ka anyị kwuo okwu" = so we can talk: kola opens every serious talk.', '« Ka anyị kwuo okwu » = pour que nous parlions : la kola ouvre toute discussion sérieuse.')),
    (17, m(None, 'You did not understand the proverb. Ask Ichie politely.', "Tu n'as pas compris le proverbe. Demande poliment à Ichie.", 'Nna anyị, gịnị ka ọ pụtara?',
           ['Nna anyị, gịnị ka ọ pụtara?', 'Kedụ!', 'Ebee ka ị bi?', 'Ka chi foo'])),
    (20, m(None, 'Ichie is glad you asked. What does he say?', "Ichie est content que tu aies demandé. Que dit-il ?", 'Good! A child who asks will be wise.',
           ['Good! A child who asks will be wise.', 'Go away, you ask too much.', 'Proverbs are not for you.', 'Ask me tomorrow.'],
           ['Bien ! Un enfant qui demande deviendra sage.', "Va-t'en, tu demandes trop.", 'Les proverbes ne sont pas pour toi.', 'Demande-moi demain.'],
           ex='"Nwata na-ajụ ajụjụ ga-amụta amamihe" = a child who asks questions will learn wisdom.', exf='« Nwata na-ajụ ajụjụ ga-amụta amamihe » = un enfant qui pose des questions apprendra la sagesse.',
           talk=talk('elder', 'Ọ dị mma! Nwata na-ajụ ajụjụ ga-amụta amamihe.', True, 'Daalụ!'))),
])

P = 'ig-s2c2-'
W2 = topic(P, [
    ('egbe', 'kite (the bird)', 'milan (oiseau)', None, None),
    ('ugo', 'eagle', 'aigle', '"Ugo" = eagle: Ugo\'s name is a bird of honour!', '« Ugo » = aigle : le prénom d\'Ugo est un oiseau d\'honneur !'),
    ('bere', 'perch, land (bird)', 'se percher', None, None),
    ('nku', 'wing', 'aile', '"Nku" = wing. Careful: "nkụ" (with the dot) is firewood.', "« Nku » = aile. Attention : « nkụ » (avec le point) c'est le bois de feu."),
    ('Egbe bere, ugo bere.', 'Let the kite perch, let the eagle perch.', "Que le milan se perche, que l'aigle se perche.",
     'Live and let live: there is room for everyone.', 'Vivre et laisser vivre : il y a de la place pour tous.'),
    ('ibe ya', 'the other one, its fellow', "l'autre, son semblable", None, None),
    ('ebe obibi', 'a place to live, home', 'un endroit où vivre', None, None),
    ('Ọ dị mma ka anyị niile biri.', 'It is good for all of us to live.', 'Il est bon que nous vivions tous.', None, None),
], [
    (1, m(None, 'Two boys fight over a bench in the Obi. Ichie says a proverb. Which?', "Deux garçons se disputent un banc à l'Obi. Ichie cite un proverbe. Lequel ?",
          'Egbe bere, ugo bere', ['Egbe bere, ugo bere', 'Ilu bụ mmanụ', 'Ka chi foo', 'Ọ bụ ji'],
          ex='Let the kite perch and the eagle perch: share, there is room for both.', exf='Que le milan et l\'aigle se perchent : partagez, il y a de la place pour les deux.',
          talk=talk('elder', 'Egbe bere, ugo bere!', False, 'Ise!'))),
    (4, m(None, 'What does "Egbe bere, ugo bere" teach?', 'Qu\'enseigne « Egbe bere, ugo bere » ?', 'Live and let live: share the space',
          ['Live and let live: share the space', 'Eagles are better than kites', 'Birds must not sit', 'Always fight for your seat'],
          ['Vivre et laisser vivre : partager la place', "Les aigles valent mieux que les milans", 'Les oiseaux ne doivent pas se poser', 'Bats-toi toujours pour ta place'])),
    (8, obi(None, 'Nọdụ ala n\'akụkụ ya.', 'sit', 'elder', ['stand', 'dance', 'right'],
            '"N\'akụkụ ya" = beside him: sit next to the other boy, there is room.', '« N\'akụkụ ya » = à côté de lui : assieds-toi près de l\'autre garçon, il y a de la place.')),
    (12, m(None, 'The proverb goes on: "…nke sị ibe ya ebela, nku kwaa ya." What happens to the one who says the other may not perch?',
           '« …nke sị ibe ya ebela, nku kwaa ya. » Qu\'arrive-t-il à celui qui dit que l\'autre ne doit pas se percher ?', 'Its wing breaks',
           ['Its wing breaks', 'It becomes king', 'It flies to the moon', 'It gets more food'],
           ['Son aile se casse', 'Il devient roi', "Il vole jusqu'à la lune", 'Il a plus à manger'],
           ex='"Nku kwaa ya" = may its wing break: the selfish one loses.', exf='« Nku kwaa ya » = que son aile se casse : l\'égoïste perd.')),
    (16, obi(None, 'Kee ji a abụọ, nye ibe gị.', 'giveyam', 'elder', ['yam', 'kola', 'water'],
             '"Nye ibe gị" = give your fellow: share the yam.', '« Nye ibe gị » = donne à ton semblable : partage l\'igname.')),
    (20, m(None, 'The two boys now share the bench. What does Ichie say?', 'Les deux garçons partagent le banc. Que dit Ichie ?', 'Good! There is room for all of us.',
           ['Good! There is room for all of us.', 'Bad! Fight again.', 'Only the eagle may sit.', 'Go home, both of you.'],
           ['Bien ! Il y a de la place pour nous tous.', 'Mal ! Battez-vous encore.', "Seul l'aigle peut s'asseoir.", 'Rentrez tous les deux.'],
           talk=talk('elder', 'Ọ dị mma! Ebe dị maka anyị niile.', True, 'Ise!'))),
])

P = 'ig-s2c3-'
W3 = topic(P, [
    ('Onye ajụjụ anaghị efu ụzọ.', 'One who asks questions never gets lost.', 'Celui qui pose des questions ne se perd jamais.',
     '"Ajụjụ" = question, "efu ụzọ" = lose the way.', '« Ajụjụ » = question, « efu ụzọ » = perdre le chemin.'),
    ('ajụjụ', 'question', 'question', None, None),
    ('efu ụzọ', 'get lost (lose the way)', 'se perdre', None, None),
    ('Onye aghala nwanne ya.', 'Let no one leave his brother behind.', 'Que personne n\'abandonne son frère.',
     '"Onye aghala nwanne ya" = let nobody abandon their brother / sister: look after each other.', '« Onye aghala nwanne ya » = que personne n\'abandonne son frère / sa sœur : prenez soin les uns des autres.'),
    ('nwanne', 'brother or sister', 'frère ou sœur', None, None),
    ('aghala', 'do not leave behind', "n'abandonne pas", None, None),
    ('Jụọ ajụjụ!', 'Ask (a question)!', 'Demande !', None, None),
    ('Ọ furu ụzọ.', 'He got lost.', "Il s'est perdu.", None, None),
], [
    (1, m(None, 'Ugo is lost on his way to the market. He is too shy to ask. What does Adaeze tell him?', "Ugo s'est perdu en allant au marché. Il est trop timide pour demander. Que lui dit Adaeze ?",
          'One who asks never gets lost!', ['One who asks never gets lost!', 'Let the kite perch!', 'Proverbs are palm oil!', 'Go home and sleep!'],
          ['Celui qui demande ne se perd jamais !', 'Que le milan se perche !', "Les proverbes sont l'huile de palme !", 'Rentre dormir !'],
          talk=talk('ada', 'Onye ajụjụ anaghị efu ụzọ!', True, 'Ọ dị mma!'))),
    (5, road(None, "Ahịa dị n'ihu. Gaa n'ihu!", 'straight', 'Ugo asked, and now he knows: the market is straight ahead.', 'Ugo a demandé, maintenant il sait : le marché est tout droit.')),
    (9, m(None, 'Obinna falls behind on the farm road. What do you do?', 'Obinna est à la traîne sur le chemin de la ferme. Que fais-tu ?', 'Wait for him: never leave your brother behind',
          ['Wait for him: never leave your brother behind', 'Run ahead without him', 'Laugh at him', 'Go home alone'],
          ['Tu l\'attends : on n\'abandonne pas son frère', 'Tu cours devant sans lui', 'Tu te moques de lui', 'Tu rentres seul'],
          ex='"Onye aghala nwanne ya": Nigerians sing it in a famous song too.', exf='« Onye aghala nwanne ya » : les Nigérians le chantent aussi dans une chanson célèbre.')),
    (12, obi(None, 'Bịa nyere Obinna aka.', 'come', 'obinna', ['sit', 'dance', 'kola'],
             'Go and help Obinna: "nyere … aka" = help.', 'Va aider Obinna : « nyere … aka » = aider.')),
    (16, road(None, "Tụgharịa azụ! Obinna nọ n'azụ.", 'back', '"Tụgharịa azụ" = turn back: Obinna is behind (n\'azụ).', '« Tụgharịa azụ » = fais demi-tour : Obinna est derrière (n\'azụ).')),
    (20, m(None, 'Obinna thanks you. What does he say?', 'Obinna te remercie. Que dit-il ?', 'Thank you, my brother! You did not leave me.',
           ['Thank you, my brother! You did not leave me.', 'Go away, I am fine.', 'Where is the market?', 'I am the king.'],
           ['Merci, mon frère ! Tu ne m\'as pas abandonné.', 'Va-t\'en, ça va.', 'Où est le marché ?', 'Je suis le roi.'],
           ex='"Nwanne m" = my brother, "ị hapụghị m" = you did not leave me.', exf='« Nwanne m » = mon frère, « ị hapụghị m » = tu ne m\'as pas laissé.',
           talk=talk('obinna', 'Daalụ, nwanne m! Ị hapụghị m.', True, 'Onye aghala nwanne ya!'))),
])

P = 'ig-s2c4-'
W4 = topic(P, [
    ('Nwata kwọọ aka, o soro okenye rie nri.', 'If a child washes his hands, he eats with the elders.', "Si l'enfant se lave les mains, il mange avec les anciens.",
     'Behave well and the elders will treat you as one of them. (Achebe, Things Fall Apart.)', 'Conduis-toi bien et les anciens te traiteront comme l\'un des leurs. (Achebe, Le monde s\'effondre.)'),
    ('nwata', 'child, young one', 'enfant, jeune', None, None),
    ('kwọọ aka', 'wash (your) hands', 'se laver les mains', None, None),
    ('Onye wetara ọjị, wetara ndụ.', 'Who brings kola brings life.', 'Qui apporte la kola apporte la vie.',
     'The first words of the kola blessing: the guest who brings kola brings life.', 'Les premiers mots de la bénédiction de la kola : celui qui apporte la kola apporte la vie.'),
    ('ndụ', 'life', 'vie', None, None),
    ('wetara', 'brought', 'a apporté', None, None),
    ('soro', 'go with, join', 'accompagner, se joindre à', None, None),
    ('Ise!', 'So be it! (Amen)', 'Ainsi soit-il ! (Amen)', '"Ise!" answers a blessing (it is also the number five).', '« Ise ! » répond à une bénédiction (c\'est aussi le chiffre cinq).'),
], [
    (1, obi(None, 'Weta ọjị.', 'kola', 'elder', ['water', 'yam', 'dance'],
            'A guest is coming: the kola must be ready.', 'Un invité arrive : la kola doit être prête.')),
    (4, m(None, 'Ichie lifts the kola and begins the blessing. What does he say first?', 'Ichie lève la kola et commence la bénédiction. Que dit-il d\'abord ?',
          'Who brings kola brings life.', ['Who brings kola brings life.', 'Kola is bitter.', 'Who eats kola must pay.', 'Kola is for children.'],
          ['Qui apporte la kola apporte la vie.', 'La kola est amère.', 'Qui mange la kola doit payer.', 'La kola est pour les enfants.'],
          talk=talk('elder', 'Onye wetara ọjị, wetara ndụ.', False, 'Ise!'))),
    (7, m(None, 'Everyone answers the blessing. What do they say?', 'Tout le monde répond à la bénédiction. Que disent-ils ?', 'Ise!',
          ['Ise!', 'Kedụ!', 'Ka chi foo!', 'Ebee?'])),
    (10, obi(None, 'Gaa kwọọ aka, bịa rie nri.', 'water', 'woman', ['kola', 'dance', 'left'],
             'Wash your hands first: bring the water.', "Lave-toi d'abord les mains : apporte l'eau.")),
    (13, m(None, 'You washed your hands. Ichie calls you to the elders\' food. Which proverb is this?', 'Tu t\'es lavé les mains. Ichie t\'appelle au repas des anciens. Quel proverbe est-ce ?',
           'Nwata kwọọ aka, o soro okenye rie nri', ['Nwata kwọọ aka, o soro okenye rie nri', 'Egbe bere, ugo bere', 'Onye ajụjụ anaghị efu ụzọ', 'Ilu bụ mmanụ'])),
    (16, obi(None, 'Nọdụ ala, soro anyị rie.', 'sit', 'elder', ['stand', 'dance', 'right'],
             '"Soro anyị rie" = eat with us.', '« Soro anyị rie » = mange avec nous.')),
    (20, m(None, 'After the meal Ichie blesses you. What does he wish?', 'Après le repas, Ichie te bénit. Que souhaite-t-il ?', 'Long life and wisdom to you!',
           ['Long life and wisdom to you!', 'Go and fight!', 'Never come back!', 'Be lost on the road!'],
           ['Longue vie et sagesse à toi !', 'Va te battre !', 'Ne reviens jamais !', 'Perds-toi en chemin !'],
           ex='"Ndụ ogologo" = long life, "na amamihe" = and wisdom.', exf='« Ndụ ogologo » = longue vie, « na amamihe » = et la sagesse.',
           talk=talk('elder', 'Ndụ ogologo na amamihe!', True, 'Ise!'))),
])

P = 'ig-s2c6-'
WD = day(P, [
    (1, m(None, 'Evening at the Obi: Ichie tells the young ones about proverbs. What does he say first?', "Le soir à l'Obi : Ichie parle des proverbes aux jeunes. Que dit-il d'abord ?",
          'Listen, my children!', ['Listen, my children!', 'Sleep, my children!', 'Run, my children!', 'Fight, my children!'],
          ['Écoutez, mes enfants !', 'Dormez, mes enfants !', 'Courez, mes enfants !', 'Battez-vous, mes enfants !'],
          talk=talk('elder', 'Gee nụ ntị, ụmụ m!', True, 'Ee!'))),
    (4, obi(None, 'Nọdụ ala, gee ntị.', 'sit', 'elder', ['stand', 'dance', 'left'], 'Sit and listen.', 'Assieds-toi et écoute.')),
    (7, obi(None, 'Weta ọjị.', 'kola', 'elder', ['water', 'yam', 'sit'], 'Kola before the stories.', 'La kola avant les histoires.')),
    (10, m(None, 'Ugo and Obinna both want the last yam. Which proverb fits?', 'Ugo et Obinna veulent tous les deux la dernière igname. Quel proverbe convient ?',
           'Egbe bere, ugo bere', ['Egbe bere, ugo bere', 'Onye ajụjụ anaghị efu ụzọ', 'Onye wetara ọjị, wetara ndụ', 'Ilu bụ mmanụ e ji eri okwu'])),
    (13, obi(None, 'Kee ya abụọ, nye nwanne gị.', 'giveyam', 'elder', ['yam', 'kola', 'water'], 'Share it with your brother.', 'Partage-la avec ton frère.')),
    (16, m(None, 'A visitor asks the way and finds the Obi. Which proverb fits?', "Un visiteur demande son chemin et trouve l'Obi. Quel proverbe convient ?",
           'Onye ajụjụ anaghị efu ụzọ', ['Onye ajụjụ anaghị efu ụzọ', 'Egbe bere, ugo bere', 'Nwata kwọọ aka, o soro okenye rie nri', 'Onye aghala nwanne ya'])),
    (19, obi(None, 'Bilie, ka anyị gbaa egwu!', 'stand', 'obinna', ['sit', 'kola', 'water'], 'The night ends with a dance.', 'La soirée finit par une danse.', seated=True)),
], [W1, W2, W3, W4])
WR = revision('ig-s2cr-', [W1, W2, W3, W4])
WB = boss('ig-s2cf-',
          m(None, "Ichie's proverb test, in front of all the elders. He starts a proverb…", "L'épreuve des proverbes d'Ichie, devant tous les anciens. Il commence un proverbe…",
            'Ugo bere', ['Ugo bere', 'Ise', 'Ka chi foo', 'Ọ bụ ji'],
            ex='"Egbe bere, ugo bere": finish the proverb.', exf='« Egbe bere, ugo bere » : finis le proverbe.', talk=talk('elder', 'Egbe bere…', False, 'Ọ dị mma!')),
          m(None, 'You knew every proverb. What does Ichie say?', 'Tu connaissais tous les proverbes. Que dit Ichie ?', 'You speak like an elder!',
            ['You speak like an elder!', 'You speak like a goat!', 'You know nothing!', 'Come back tomorrow!'],
            ['Tu parles comme un ancien !', 'Tu parles comme une chèvre !', 'Tu ne sais rien !', 'Reviens demain !'],
            ex='"Ị na-ekwu okwu ka okenye" = you speak like an elder.', exf='« Ị na-ekwu okwu ka okenye » = tu parles comme un ancien.',
            talk=talk('elder', 'Ị na-ekwu okwu ka okenye!', True, 'Daalụ, Nna anyị!')),
          [W1, W2, W3, W4], WD)

SECTIONS = {
    2: [('ig-s2b-1', 'Onye? Gịnị? Who and what', 'Onye ? Gịnị ? Qui et quoi', Q1),
        ('ig-s2b-2', 'Ebee? Where', 'Ebee ? Où', Q2),
        ('ig-s2b-3', 'Olee mgbe? Ole? When and how many', 'Olee mgbe ? Ole ? Quand et combien', Q3),
        ('ig-s2b-4', 'Gịnị mere? Why and because', 'Gịnị mere ? Pourquoi et parce que', Q4),
        ('ig-s2b-5', 'Revision: the question chest', 'Révision : le coffre des questions', QR),
        ('ig-s2b-6', "Ajụjụ n'Obi: questions at the Obi", "Ajụjụ n'Obi : questions à l'Obi", QD),
        ('ig-s2b-7', "Ule ajụjụ: Ichie's question test", "Ule ajụjụ : l'épreuve des questions d'Ichie", QB)],
    3: [('ig-s2c-1', 'Ilu bụ mmanụ: what proverbs are', 'Ilu bụ mmanụ : les proverbes', W1),
        ('ig-s2c-2', 'Egbe bere, ugo bere: live and let live', 'Egbe bere, ugo bere : vivre et laisser vivre', W2),
        ('ig-s2c-3', 'Ask, and stay together', 'Demander, et rester ensemble', W3),
        ('ig-s2c-4', 'Kola and clean hands', 'La kola et les mains propres', W4),
        ('ig-s2c-5', 'Revision: the proverb chest', 'Révision : le coffre des proverbes', WR),
        ('ig-s2c-6', 'Ilu na abalị: proverbs at night', 'Ilu na abalị : proverbes le soir', WD),
        ('ig-s2c-7', "Ule ilu: Ichie's proverb test", "Ule ilu : l'épreuve des proverbes d'Ichie", WB)],
}

CAST2 = [('ugo', 'Gịnị bụ nke a?', 'What is this?', "Qu'est-ce que c'est ?", 'Ask who and what with Ugo', 'Demande qui et quoi avec Ugo'),
         ('ada', 'Ebee ka ị na-aga?', 'Where are you going?', 'Où vas-tu ?', 'Ask where, and show the way', 'Demande où, et montre le chemin'),
         ('ichie', 'Olee mgbe ị ga-abịa ọzọ?', 'When will you come again?', 'Quand reviendras-tu ?', 'When and how many, at the yam barn', "Quand et combien, à la grange d'ignames"),
         ('obinna', 'Gịnị mere?', 'What happened?', "Qu'est-ce qui s'est passé ?", 'Why and because, with Obinna', 'Pourquoi et parce que, avec Obinna'),
         (None, 'Meghee akpati!', 'Open the chest!', 'Ouvre le coffre !', 'Revise the questions to open the chest', 'Révise les questions pour ouvrir le coffre'),
         ('ichie', 'Ajụjụ m nwere!', 'I have questions!', "J'ai des questions !", 'Answer the elders at the Obi', "Réponds aux anciens à l'Obi"),
         ('ichie', 'Ị dịla njikere?', 'Are you ready?', 'Es-tu prêt ?', "Pass Ichie's question test", "Réussis l'épreuve des questions d'Ichie")]
CAST3 = [('ichie', 'Ilu bụ mmanụ e ji eri okwu.', 'Proverbs are the palm oil of words.', "Les proverbes sont l'huile des paroles.", 'Learn what proverbs are', 'Découvre les proverbes'),
         ('ichie', 'Egbe bere, ugo bere.', 'Let the kite and the eagle perch.', "Que le milan et l'aigle se perchent.", 'Live and let live', 'Vivre et laisser vivre'),
         ('ada', 'Onye ajụjụ anaghị efu ụzọ.', 'Who asks never gets lost.', 'Qui demande ne se perd jamais.', 'Ask, and never leave your brother', "Demande, et n'abandonne jamais ton frère"),
         ('ichie', 'Onye wetara ọjị, wetara ndụ.', 'Who brings kola brings life.', 'Qui apporte la kola apporte la vie.', 'Kola and clean hands', 'La kola et les mains propres'),
         (None, 'Meghee akpati!', 'Open the chest!', 'Ouvre le coffre !', 'Revise the proverbs to open the chest', 'Révise les proverbes pour ouvrir le coffre'),
         ('ichie', 'Gee nụ ntị, ụmụ m!', 'Listen, my children!', 'Écoutez, mes enfants !', 'Proverbs at night in the Obi', "Proverbes le soir à l'Obi"),
         ('ichie', 'Egbe bere…', 'Let the kite perch…', 'Que le milan se perche…', "Pass Ichie's proverb test", "Réussis l'épreuve des proverbes d'Ichie")]

if __name__ == '__main__':
    kit.write(START, END, AFTER, 2, SECTIONS)
    kit.casts(2, 2, CAST2)
    kit.casts(2, 3, CAST3)
