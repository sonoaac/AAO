"""Igbo stage 7 "Iri Ji: the New Yam Festival" (12/09, user: "ok lets complete igbo lessons its the blueprint").
The last stage: the whole village celebrates the new yam in front of Ichie Nnamdi's Obi (ActStage.tsx scene 'obi',
art/blender/igbo_obi.py): bring the new yam and the kola, count the yams, dance to the drums; music and masquerades
(scene 'body' for the dance moves), festival wishes, and a festival day that uses every scene (cloth stall, food
stall, kitchen, Obi). 7 lessons: the festival, music and dance, masquerades, wishes, revision chest, festival day,
the final test (title Ọkà Okwu).   Written between the markers below (after stage 6).
Re-run:  python art/lessons/igbo_stage7.py        Native review needed for every Igbo line."""
import importlib.util, json, random
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('s6', HERE / 'igbo_stage6.py')
s6 = importlib.util.module_from_spec(spec); spec.loader.exec_module(s6)
s5, s4, s3 = s6.s5, s6.s4, s6.s3
spec2 = importlib.util.spec_from_file_location('s2', HERE / 'igbo_stage2.py')
s2 = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(s2)
m, ty, TS, talk, WHO, body = s5.m, s5.ty, s5.TS, s5.talk, s5.WHO, s5.body
obi, cloth, sell, cook, count, kput = s2.act, s5.cloth, s3.sell, s3.cook, s3.count, s6.kput
START, END = '  // >>> stage-7 lessons (art/lessons/igbo_stage7.py)', '  // <<< stage-7 lessons'
AFTER = s6.END


def yams(i, line, n, npc, ex, exf):
    return count(i, line, n, npc, 'yam', ex, exf, scene='obi')


# ── Lesson 1: Iri Ji, the New Yam Festival ────────────────────────────────────────────────────────────────
A = 'ig-s7a-'
L1 = [
    m(A+'q1', 'Ichie Nnamdi stands in front of his Obi. What does he announce?', "Ichie Nnamdi est devant son Obi. Qu'annonce-t-il ?", 'Today is the New Yam Festival!',
      ['Today is the New Yam Festival!', 'Today is market day!', 'Today is a school day!', 'Today it will rain!'],
      ["Aujourd'hui c'est la fête de l'igname !", "Aujourd'hui c'est jour de marché !", "Aujourd'hui c'est jour d'école !", "Aujourd'hui il va pleuvoir !"],
      ex='"Iri Ji" = eating (the new) yam: the harvest festival. "Ọhụrụ" = new.', exf='« Iri Ji » = manger l\'igname (nouvelle) : la fête des récoltes. « Ọhụrụ » = nouveau.',
      talk=talk('elder', 'Taa bụ Iri Ji ọhụrụ!', True)),
    m(A+'q2', 'What is "ji ọhụrụ"?', 'Que veut dire « ji ọhụrụ » ?', 'new yam', ['new yam', 'old yam', 'roast corn', 'kola nut'], ['igname nouvelle', 'vieille igname', 'maïs grillé', 'noix de kola'],
      ex='"Ji" = yam, "ọhụrụ" = new. Nobody eats the new yam before the festival.', exf='« Ji » = igname, « ọhụrụ » = nouveau. Personne ne mange la nouvelle igname avant la fête.'),
    obi(A+'q3', 'Nwa m, weta ji ọhụrụ.', 'giveyam', 'elder', ['kola', 'water', 'dance'],
        'The first new yam goes to the eldest: bring it to Ichie Nnamdi.', 'La première igname nouvelle va au plus âgé : apporte-la à Ichie Nnamdi.'),
    m(A+'q4', 'Who eats the new yam first?', "Qui mange l'igname nouvelle en premier ?", 'The eldest (or the king)',
      ['The eldest (or the king)', 'The youngest child', 'The visitors', 'The dogs'],
      ['Le plus âgé (ou le roi)', 'Le plus jeune enfant', 'Les invités', 'Les chiens'],
      ex='The Igwe (king) or the eldest man eats the first new yam and thanks the land for the harvest.',
      exf="L'Igwe (le roi) ou le plus âgé mange la première igname et remercie la terre pour la récolte."),
    m(A+'q5', 'What is "Igwe"?', 'Que veut dire « Igwe » ?', 'king', ['king', 'farmer', 'drummer', 'child'], ['roi', 'fermier', 'batteur', 'enfant'],
      ex='"Igwe" = the traditional ruler of a town (it also means sky!).', exf='« Igwe » = le souverain traditionnel d\'une ville (ça veut aussi dire ciel !).'),
    obi(A+'q6', 'Weta ọjị, nwa m.', 'kola', 'elder', ['giveyam', 'sit', 'left'],
        'Kola first, then yam: bring the kola bowl.', "D'abord la kola, puis l'igname : apporte le bol de kola."),
    m(A+'q7', 'What does "ọhụrụ" mean?', 'Que veut dire « ọhụrụ » ?', 'new', ['new', 'old', 'big', 'sweet'], ['nouveau', 'vieux', 'grand', 'sucré']),
    yams(A+'q8', 'Weta ji atọ.', 3, 'woman', 'Count the yams for the feast: "ji atọ" = three yams.', 'Compte les ignames pour la fête : « ji atọ » = trois ignames.'),
    ty(A+'q9', 'Type "yam" in Igbo', 'Écris « igname » en igbo', 'ji'),
    m(A+'q10', 'What is "ememe"?', 'Que veut dire « ememe » ?', 'celebration, festival', ['celebration, festival', 'farm', 'market', 'test'],
      ['fête, célébration', 'ferme', 'marché', 'examen'], ex='"Ememe" = a celebration: "ememe Iri Ji" = the New Yam celebration.', exf='« Ememe » = une fête : « ememe Iri Ji » = la fête de l\'igname.'),
    obi(A+'q11', 'Nọdụ ala, ka anyị rie ji.', 'sit', 'elder', ['stand', 'dance', 'come'],
        '"Ka anyị rie ji" = let us eat yam: sit down for the feast.', '« Ka anyị rie ji » = mangeons l\'igname : assieds-toi pour le festin.'),
    m(A+'q12', 'Why do people celebrate Iri Ji?', 'Pourquoi fête-t-on Iri Ji ?', 'To give thanks for the harvest',
      ['To give thanks for the harvest', 'To start the school year', 'To open a new market', 'To welcome the rain'],
      ['Pour remercier de la récolte', "Pour commencer l'année scolaire", 'Pour ouvrir un marché', 'Pour accueillir la pluie'],
      ex='Iri Ji ends the farming year: thanks for the harvest, and the new yam can be eaten.', exf="Iri Ji finit l'année agricole : merci pour la récolte, et on peut manger l'igname nouvelle."),
    obi(A+'q13', 'Were ji a.', 'yam', 'ugo', ['giveyam', 'water', 'sit'],
        'Ugo hands you a yam from his barn: take it from his hands.', 'Ugo te tend une igname de sa grange : prends-la.', held=['yam']),
    m(A+'q14', 'What does "Ka anyị rie ji!" mean?', 'Que veut dire « Ka anyị rie ji ! » ?', "Let's eat yam!", ["Let's eat yam!", "Let's plant yam!", "Let's sell yam!", "Let's cook soup!"],
      ['Mangeons l\'igname !', 'Plantons l\'igname !', 'Vendons l\'igname !', 'Faisons la soupe !'], ex='"Ka anyị" = let us, "rie" = eat.', exf='« Ka anyị » = que nous, « rie » = manger.'),
    ty(A+'q15', 'Type "new" in Igbo', 'Écris « nouveau » en igbo', 'ọhụrụ', accept=['ohuru']),
    yams(A+'q16', 'Anyị chọrọ ji ise.', 5, 'elder', '"Anyị chọrọ" = we need, "ji ise" = five yams.', '« Anyị chọrọ » = il nous faut, « ji ise » = cinq ignames.'),
    m(A+'q17', 'Which is the king of crops in Igboland?', 'Quel est le roi des cultures en pays igbo ?', 'ji', ['ji', 'ọka', 'ose', 'ọgede'],
      ex='Ji (yam) is "the king of crops": a big yam barn shows a rich farmer.', exf='Ji (igname) est « le roi des cultures » : une grande grange à ignames montre un riche fermier.'),
    obi(A+'q18', 'Bịa ebe a, nwa m.', 'come', 'elder', ['left', 'right', 'sit'],
        '"Bịa ebe a" = come here.', '« Bịa ebe a » = viens ici.'),
    m(A+'q19', 'What is "oba ji"?', 'Que veut dire « oba ji » ?', 'yam barn', ['yam barn', 'yam soup', 'yam farm road', 'yam seller'],
      ['grange à ignames', "soupe d'igname", 'chemin de la ferme', "vendeur d'ignames"], ex='"Oba" = barn, store: the yams wait there for the festival.', exf='« Oba » = grange, réserve : les ignames y attendent la fête.'),
    m(A+'q20', 'Ichie Nnamdi eats the first yam. What does he say?', 'Ichie Nnamdi mange la première igname. Que dit-il ?', 'The new yam is sweet! Thank you, land!',
      ['The new yam is sweet! Thank you, land!', 'The new yam is bitter! Take it away!', 'The yam is too small!', 'Bring rice instead!'],
      ['La nouvelle igname est bonne ! Merci, terre !', "L'igname est amère ! Emporte-la !", "L'igname est trop petite !", 'Apporte du riz plutôt !'],
      ex='"Ji ọhụrụ dị ụtọ" = the new yam is sweet, "Daalụ, Ala" = thank you, Ala (the earth).', exf='« Ji ọhụrụ dị ụtọ » = la nouvelle igname est bonne, « Daalụ, Ala » = merci, Ala (la terre).',
      talk=talk('elder', 'Ji ọhụrụ dị ụtọ! Daalụ, Ala!', True)),
]

# ── Lesson 2: Egwu, music and dance ──────────────────────────────────────────────────────────────────────
E = 'ig-s7b-'
L2 = [
    m(E+'q1', 'Obinna hears the drums. What does he shout?', 'Obinna entend les tambours. Que crie-t-il ?', 'Come and dance!',
      ['Come and dance!', 'Come and eat!', 'Come and sleep!', 'Come and read!'], ['Viens danser !', 'Viens manger !', 'Viens dormir !', 'Viens lire !'],
      ex='"Bịa" = come, "gbaa egwu" = dance (play the dance).', exf='« Bịa » = viens, « gbaa egwu » = danse.', talk=talk('obinna', 'Bịa gbaa egwu!', True)),
    obi(E+'q2', 'Bịa gbaa egwu!', 'dance', 'obinna', ['come', 'sit', 'left'],
        'Dance on the mat!', 'Danse sur la natte !'),
    m(E+'q3', 'What is "igba"?', 'Que veut dire « igba » ?', 'drum', ['drum', 'flute', 'song', 'mat'], ['tambour', 'flûte', 'chanson', 'natte'],
      ex='"Igba" = drum. The drummers lead the dancers.', exf='« Igba » = tambour. Les batteurs mènent les danseurs.'),
    m(E+'q4', 'What is "ọja"?', 'Que veut dire « ọja » ?', 'flute', ['flute', 'drum', 'bell', 'song'], ['flûte', 'tambour', 'cloche', 'chanson'],
      ex='The ọja (wooden flute) "talks": players can call people\'s names with it!', exf="L'ọja (flûte en bois) « parle » : on peut appeler des noms avec !"),
    m(E+'q5', 'What is "ekwe"?', 'Que veut dire « ekwe » ?', 'slit drum (wooden gong)', ['slit drum (wooden gong)', 'flute', 'yam', 'mask'],
      ['tambour à fente (gong en bois)', 'flûte', 'igname', 'masque'], ex='Ekwe = a hollow log drum; its beat once carried messages between villages.', exf='Ekwe = un tronc creux ; son rythme portait des messages entre villages.'),
    obi(E+'q6', "Gaa n'aka nri!", 'right', 'obinna', ['left', 'dance', 'come'],
        '"N\'aka nri" = to the right (the hand you eat with!).', '« N\'aka nri » = à droite (la main avec laquelle on mange !).'),
    body(E+'q7', 'Weli aka gị elu, gbaa egwu!', 'hand', 'obinna', 'Hands up and dance: "aka" = hand.', 'Les mains en l\'air et danse : « aka » = main.'),
    m(E+'q8', 'What does "gbaa egwu" mean?', 'Que veut dire « gbaa egwu » ?', 'dance', ['dance', 'sing', 'drum', 'clap'], ['danse', 'chante', 'joue du tambour', 'tape des mains']),
    ty(E+'q9', 'Type "drum" in Igbo', 'Écris « tambour » en igbo', 'igba'),
    obi(E+'q10', "Gaa n'aka ekpe!", 'left', 'obinna', ['right', 'sit', 'dance'],
        '"N\'aka ekpe" = to the left.', '« N\'aka ekpe » = à gauche.'),
    m(E+'q11', 'What does "Bụọ abụ!" mean?', 'Que veut dire « Bụọ abụ ! » ?', 'Sing a song!', ['Sing a song!', 'Dance a dance!', 'Beat the drum!', 'Clap your hands!'],
      ['Chante une chanson !', 'Danse !', 'Joue du tambour !', 'Tape des mains !'], ex='"Abụ" = song, "bụọ" = sing.', exf='« Abụ » = chanson, « bụọ » = chante.'),
    body(E+'q12', 'Kụọ aka! Metụ aka gị aka.', 'hand', 'woman', '"Kụọ aka" = clap your hands!', '« Kụọ aka » = tape des mains !'),
    m(E+'q13', 'What does "Kụọ aka!" mean?', 'Que veut dire « Kụọ aka ! » ?', 'Clap your hands!', ['Clap your hands!', 'Raise your hand!', 'Wash your hands!', 'Give me your hand!'],
      ['Tape des mains !', 'Lève la main !', 'Lave-toi les mains !', 'Donne-moi la main !'], ex='"Kụọ" = beat, strike, "aka" = hand.', exf='« Kụọ » = frappe, « aka » = main.'),
    obi(E+'q14', 'Ike gwụrụ gị? Nọdụ ala.', 'sit', 'woman', ['stand', 'dance', 'right'],
        'Tired from dancing? Sit down.', 'Fatigué de danser ? Assieds-toi.'),
    m(E+'q15', 'What is "abụ"?', 'Que veut dire « abụ » ?', 'song', ['song', 'drum', 'dance', 'flute'], ['chanson', 'tambour', 'danse', 'flûte']),
    ty(E+'q16', 'Type "dance" in Igbo (the noun)', 'Écris « danse » en igbo (le nom)', 'egwu'),
    obi(E+'q17', 'Bilie! Gbaa egwu ọzọ!', 'dance', 'obinna', ['sit', 'come', 'left'],
        '"Ọzọ" = again: one more dance!', '« Ọzọ » = encore : encore une danse !', seated=True),
    m(E+'q18', 'Which one makes music by blowing?', 'Lequel fait de la musique quand on souffle ?', 'ọja', ['ọja', 'igba', 'ekwe', 'udu'],
      ex='You blow the ọja (flute); you beat the igba, the ekwe and even the udu (a clay pot drum).', exf="On souffle dans l'ọja ; on frappe l'igba, l'ekwe et même l'udu (un pot-tambour)."),
    body(E+'q19', 'Mee ka m: metụ isi gị aka!', 'head', 'obinna', '"Mee ka m" = do like me: hands on your head!', '« Mee ka m » = fais comme moi : les mains sur la tête !'),
    m(E+'q20', 'Obinna is impressed. What does he say?', 'Obinna est impressionné. Que dit-il ?', 'You dance well!',
      ['You dance well!', 'You sing badly!', 'You are late!', 'You are tired!'], ['Tu danses bien !', 'Tu chantes mal !', 'Tu es en retard !', 'Tu es fatigué !'],
      ex='"Ị na-agba egwu" = you dance, "nke ọma" = well.', exf='« Ị na-agba egwu » = tu danses, « nke ọma » = bien.', talk=talk('obinna', 'Ị na-agba egwu nke ọma!', True)),
]

# ── Lesson 3: Mmanwụ, the masquerades ────────────────────────────────────────────────────────────────────
K = 'ig-s7c-'
L3 = [
    m(K+'q1', 'Ugo points to the road, excited. What does he say?', 'Ugo montre la route, tout excité. Que dit-il ?', 'Look! The masquerade is coming!',
      ['Look! The masquerade is coming!', 'Look! The rain is coming!', 'Look! The bus is coming!', 'Look! The teacher is coming!'],
      ['Regarde ! La mascarade arrive !', 'Regarde ! La pluie arrive !', 'Regarde ! Le bus arrive !', 'Regarde ! Le maître arrive !'],
      ex='"Lee" = look, "mmanwụ" = masquerade, "na-abịa" = is coming.', exf='« Lee » = regarde, « mmanwụ » = mascarade, « na-abịa » = arrive.',
      talk=talk('ugo', 'Lee! Mmanwụ na-abịa!', True)),
    m(K+'q2', 'What is "mmanwụ"?', 'Que veut dire « mmanwụ » ?', 'masquerade', ['masquerade', 'drummer', 'farmer', 'king'], ['mascarade', 'batteur', 'fermier', 'roi'],
      ex='Mmanwụ = masked spirit dancers. In stories they are spirits of the ancestors visiting the living.', exf='Mmanwụ = danseurs masqués. Dans les récits, ce sont les esprits des ancêtres qui visitent les vivants.'),
    obi(K+'q3', 'Mmanwụ na-abịa! Bilie!', 'stand', 'woman', ['sit', 'dance', 'yam'],
        'Stand up to greet the masquerade.', 'Lève-toi pour saluer la mascarade.', seated=True),
    m(K+'q4', 'What does "Lee!" mean?', 'Que veut dire « Lee ! » ?', 'Look!', ['Look!', 'Listen!', 'Run!', 'Stop!'], ['Regarde !', 'Écoute !', 'Cours !', 'Arrête !']),
    m(K+'q5', 'What does "Gbaa ọsọ!" mean?', 'Que veut dire « Gbaa ọsọ ! » ?', 'Run!', ['Run!', 'Dance!', 'Sit!', 'Look!'], ['Cours !', 'Danse !', 'Assieds-toi !', 'Regarde !'],
      ex='"Ọsọ" = running. Children run, laughing, when the masquerade chases them!', exf='« Ọsọ » = la course. Les enfants courent en riant quand la mascarade les poursuit !'),
    obi(K+'q6', "Gbaa ọsọ! Gaa n'aka ekpe!", 'left', 'ugo', ['right', 'sit', 'come'],
        'The masquerade chases the children: run to the left!', 'La mascarade poursuit les enfants : cours à gauche !'),
    m(K+'q7', 'Who are the Atilogwu?', 'Qui sont les Atilogwu ?', 'Acrobatic dancers', ['Acrobatic dancers', 'Yam farmers', 'Market women', 'Teachers'],
      ['Des danseurs acrobates', "Des cultivateurs d'ignames", 'Des marchandes', 'Des maîtres'],
      ex='Atilogwu = fast acrobatic dancers: flips and jumps to the drums.', exf='Atilogwu = danseurs acrobates rapides : saltos et sauts au rythme des tambours.'),
    body(K+'q8', 'Mmanwụ na-ele gị anya! Metụ anya gị aka.', 'eye', 'ugo', '"Na-ele gị anya" = is looking at you (anya = eye). Cover your eyes!',
         '« Na-ele gị anya » = te regarde (anya = œil). Cache tes yeux !'),
    ty(K+'q9', 'Type "masquerade" in Igbo', 'Écris « mascarade » en igbo', 'mmanwụ', accept=['mmanwu']),
    m(K+'q10', 'How do you greet the masquerade respectfully?', 'Comment saluer la mascarade avec respect ?', 'Stand, bow your head, keep a distance',
      ['Stand, bow your head, keep a distance', 'Touch the mask', 'Pull its costume', 'Laugh at it'],
      ['Debout, tête inclinée, à distance', 'Toucher le masque', 'Tirer son costume', "S'en moquer"],
      ex='Never touch a masquerade or its costume: that is a big taboo.', exf="Ne touche jamais une mascarade ni son costume : c'est un grand tabou."),
    obi(K+'q11', 'Bịa ebe a! Nọdụ n\'akụkụ m.', 'come', 'woman', ['left', 'right', 'dance'],
        '"Bịa ebe a" = come here, "n\'akụkụ m" = next to me.', '« Bịa ebe a » = viens ici, « n\'akụkụ m » = à côté de moi.'),
    m(K+'q12', 'What does "na-abịa" mean?', 'Que veut dire « na-abịa » ?', 'is coming', ['is coming', 'is going', 'is eating', 'is dancing'], ['arrive', 'part', 'mange', 'danse']),
    body(K+'q13', 'Gee ntị! Igba na-akụ!', 'ear', 'woman', '"Gee ntị" = listen (give ear): the drum is beating!', '« Gee ntị » = écoute (prête l\'oreille) : le tambour bat !'),
    m(K+'q14', 'What does "Ọ na-atụ m egwu" mean?', 'Que veut dire « Ọ na-atụ m egwu » ?', "I'm scared", ["I'm scared", "I'm dancing", "I'm happy", "I'm hungry"],
      ["J'ai peur", 'Je danse', 'Je suis content', "J'ai faim"],
      ex='"Egwu" here = fear (it also means dance and song!): the sentence tells you which.', exf='« Egwu » ici = la peur (ça veut aussi dire danse et chanson !) : la phrase le dit.'),
    obi(K+'q15', 'Atụla egwu. Nọdụ ala.', 'sit', 'elder', ['stand', 'left', 'dance'],
        '"Atụla egwu" = don\'t be afraid. Sit down by the elder.', '« Atụla egwu » = n\'aie pas peur. Assieds-toi près de l\'ancien.'),
    ty(K+'q16', 'Type "Look!" in Igbo', 'Écris « Regarde ! » en igbo', 'Lee'),
    m(K+'q17', 'Ugo says "Ọ na-atụ m egwu!" How do you calm him?', 'Ugo dit « Ọ na-atụ m egwu ! ». Comment le calmer ?', 'Atụla egwu!',
      ['Atụla egwu!', 'Gbaa ọsọ!', 'Lee!', 'Bilie!'], ex='"Atụla egwu" = don\'t be afraid.', exf='« Atụla egwu » = n\'aie pas peur.'),
    obi(K+'q18', 'Mmanwụ agaala. Bịa gbaa egwu!', 'dance', 'obinna', ['sit', 'come', 'right'],
        '"Agaala" = has gone: the masquerade has left, back to dancing!', '« Agaala » = est parti : la mascarade est partie, on danse !'),
    m(K+'q19', 'What does "agaala" mean?', 'Que veut dire « agaala » ?', 'has gone', ['has gone', 'has come', 'is coming', 'is dancing'], ['est parti', 'est venu', 'arrive', 'danse']),
    m(K+'q20', 'Ichie Nnamdi explains the masquerade. What does he say?', 'Ichie Nnamdi explique la mascarade. Que dit-il ?', 'They are the spirits of our ancestors.',
      ['They are the spirits of our ancestors.', 'They are market traders.', 'They are school teachers.', 'They are yam farmers.'],
      ['Ce sont les esprits de nos ancêtres.', 'Ce sont des marchands.', 'Ce sont des maîtres.', "Ce sont des cultivateurs d'ignames."],
      ex='"Mmụọ" = spirits, "ndị nna nna anyị" = our ancestors (our grandfathers).', exf='« Mmụọ » = esprits, « ndị nna nna anyị » = nos ancêtres.',
      talk=talk('elder', 'Mmanwụ bụ mmụọ ndị nna nna anyị.', True)),
]

# ── Lesson 4: Ekele, festival wishes ─────────────────────────────────────────────────────────────────────
W = 'ig-s7d-'
L4 = [
    m(W+'q1', 'Ichie Nnamdi greets the whole crowd. What does he say?', 'Ichie Nnamdi salue toute la foule. Que dit-il ?', 'Hello, everyone!',
      ['Hello, everyone!', 'Goodbye, my child!', 'Good night, everyone!', 'Sorry, everyone!'], ['Bonjour à tous !', 'Au revoir, mon enfant !', 'Bonne nuit à tous !', 'Pardon à tous !'],
      ex='"Nụ" makes a greeting plural: "Ndewo nụ" = hello (to you all).', exf='« Nụ » met la salutation au pluriel : « Ndewo nụ » = bonjour (à vous tous).',
      talk=talk('elder', 'Ndewo nụ!', True)),
    m(W+'q2', 'What does "nụ" add in "Ndewo nụ" or "Daalụ nụ"?', 'Que fait « nụ » dans « Ndewo nụ » ou « Daalụ nụ » ?', 'It talks to many people',
      ['It talks to many people', 'It makes it a question', 'It means "no"', 'It means "tomorrow"'],
      ['Il parle à plusieurs personnes', "Il en fait une question", 'Il veut dire « non »', 'Il veut dire « demain »']),
    m(W+'q3', 'What does "Chukwu gọzie gị" mean?', 'Que veut dire « Chukwu gọzie gị » ?', 'God bless you', ['God bless you', 'God is great', 'Goodbye', 'Welcome'],
      ['Que Dieu te bénisse', 'Dieu est grand', 'Au revoir', 'Bienvenue'], ex='"Chukwu" = God, "gọzie" = bless, "gị" = you.', exf='« Chukwu » = Dieu, « gọzie » = bénisse, « gị » = toi.'),
    obi(W+'q4', 'Nwa m, bịa ebe a. Chukwu gọzie gị!', 'come', 'elder', ['sit', 'left', 'dance'],
        'The elder blesses you: come to him.', "L'ancien te bénit : va vers lui."),
    m(W+'q5', 'The elder prays and the crowd answers "Ise!" What does "Ise!" mean here?', "L'ancien prie et la foule répond « Ise ! ». Que veut dire « Ise ! » ici ?",
      'Amen, so be it', ['Amen, so be it', 'Five', 'Goodbye', 'Hello'], ['Amen, ainsi soit-il', 'Cinq', 'Au revoir', 'Bonjour'],
      ex='"Ise" is five, AND "so be it!" after a prayer or a kola blessing. The moment tells you which.', exf='« Ise » = cinq, ET « ainsi soit-il ! » après une prière ou la kola. Le moment le dit.'),
    m(W+'q6', 'What does "Ka ọ dị!" mean?', 'Que veut dire « Ka ọ dị ! » ?', 'Goodbye, see you!', ['Goodbye, see you!', 'Hello!', 'Thank you!', 'Sorry!'],
      ['Au revoir, à bientôt !', 'Bonjour !', 'Merci !', 'Pardon !'], ex='"Ka ọ dị" = let it be (so): goodbye, take care.', exf='« Ka ọ dị » = qu\'il en soit ainsi : au revoir.'),
    yams(W+'q7', 'Nye m ji abụọ, maka ndị ọbịa.', 2, 'elder', '"Maka ndị ọbịa" = for the guests: two yams.', '« Maka ndị ọbịa » = pour les invités : deux ignames.'),
    m(W+'q8', 'How do you thank everyone at once?', 'Comment remercier tout le monde à la fois ?', 'Daalụ nụ!', ['Daalụ nụ!', 'Ndewo!', 'Ka chi foo!', 'Ndo!']),
    ty(W+'q9', 'Type "Hello, everyone!" in Igbo', 'Écris « Bonjour à tous ! » en igbo', 'Ndewo nụ', accept=['Ndewo nu', 'Ndewo nụ!']),
    obi(W+'q10', 'Daalụ nụ! Nọdụ nụ ala.', 'sit', 'elder', ['stand', 'come', 'right'],
        '"Nọdụ nụ ala" = sit down, all of you: you sit too.', '« Nọdụ nụ ala » = asseyez-vous, tous : toi aussi.'),
    m(W+'q11', 'What does "Ji ọhụrụ dị ụtọ!" mean?', 'Que veut dire « Ji ọhụrụ dị ụtọ ! » ?', 'The new yam is sweet!',
      ['The new yam is sweet!', 'The new yam is big!', 'The new yam is cold!', 'The new yam is far!'],
      ['La nouvelle igname est bonne !', 'La nouvelle igname est grosse !', 'La nouvelle igname est froide !', 'La nouvelle igname est loin !']),
    m(W+'q12', 'What does "Ezi ememe!" mean?', 'Que veut dire « Ezi ememe ! » ?', 'Happy festival!', ['Happy festival!', 'Good night!', 'Good luck at school!', 'Safe journey!'],
      ['Bonne fête !', 'Bonne nuit !', "Bonne chance à l'école !", 'Bon voyage !'], ex='"Ezi" = good, "ememe" = celebration.', exf='« Ezi » = bon, « ememe » = fête.'),
    obi(W+'q13', 'Ezi ememe! Bịa gbaa egwu!', 'dance', 'woman', ['sit', 'come', 'left'],
        'Happy festival: dance!', 'Bonne fête : danse !'),
    m(W+'q14', 'What is "Chukwu"?', 'Que veut dire « Chukwu » ?', 'God', ['God', 'king', 'yam', 'ancestor'], ['Dieu', 'roi', 'igname', 'ancêtre'],
      ex='Chukwu = the great God. Many names hold it: Chukwuemeka, Chiamaka, Chinedu…', exf='Chukwu = le grand Dieu. Beaucoup de noms le portent : Chukwuemeka, Chiamaka, Chinedu…'),
    m(W+'q15', 'Your friend leaves the festival. What do you say?', 'Ton ami quitte la fête. Que dis-tu ?', 'Ka ọ dị!', ['Ka ọ dị!', 'Nnọọ!', 'Ndewo nụ!', 'Agụụ na-agụ m!']),
    ty(W+'q16', 'Type "God bless you" in Igbo', 'Écris « Que Dieu te bénisse » en igbo', 'Chukwu gọzie gị', accept=['Chukwu gozie gi']),
    obi(W+'q17', 'Nye m ọjị, ka m gọzie ya.', 'kola', 'elder', ['giveyam', 'water', 'dance'],
        '"Ka m gọzie ya" = so I can bless it: bring the kola.', '« Ka m gọzie ya » = pour que je la bénisse : apporte la kola.'),
    m(W+'q18', 'Who breaks and blesses the kola at the festival?', 'Qui casse et bénit la kola à la fête ?', 'The eldest man', ['The eldest man', 'The youngest child', 'A visitor', 'The drummer'],
      ["L'homme le plus âgé", 'Le plus jeune enfant', 'Un visiteur', 'Le batteur'], ex='Kola is blessed by the eldest man present: you met this at the Obi.', exf="La kola est bénie par l'homme le plus âgé : tu l'as vu à l'Obi."),
    yams(W+'q19', 'Weta ji anọ ugbu a.', 4, 'woman', '"Ji anọ" = four yams, "ugbu a" = now.', '« Ji anọ » = quatre ignames, « ugbu a » = maintenant.'),
    m(W+'q20', 'At the end, the elder blesses everyone. What does he say?', 'À la fin, l\'ancien bénit tout le monde. Que dit-il ?', 'God bless you all! Happy festival!',
      ['God bless you all! Happy festival!', 'Go home now! The market is closed!', 'Sit down! Eat the soup!', 'Run! The masquerade is coming!'],
      ['Que Dieu vous bénisse ! Bonne fête !', 'Rentrez ! Le marché est fermé !', 'Asseyez-vous ! Mangez la soupe !', 'Courez ! La mascarade arrive !'],
      ex='"Gọzie unu" = bless you (all).', exf='« Gọzie unu » = vous bénisse (tous).', talk=talk('elder', 'Chukwu gọzie unu! Ezi ememe!', True)),
]

# ── Lesson 6: Ụbọchị Iri Ji, festival day (every scene) ───────────────────────────────────────────────────
Y = 'ig-s7f-'
L6 = [
    m(Y+'q1', 'Festival morning. Adaeze wakes you. What does she say?', 'Matin de fête. Adaeze te réveille. Que dit-elle ?', 'Good morning! Today is Iri Ji. Get up!',
      ['Good morning! Today is Iri Ji. Get up!', 'Good night! Go to sleep!', 'Welcome to school!', 'Sorry! It is raining!'],
      ["Bonjour ! Aujourd'hui c'est Iri Ji. Lève-toi !", 'Bonne nuit ! Va dormir !', "Bienvenue à l'école !", 'Pardon ! Il pleut !'],
      talk=talk('ada', 'Ụtụtụ ọma! Taa bụ Iri Ji. Bilie!', True)),
    cloth(Y+'q2', 'Nye m okpu uhie maka ememe.', 'okpu', 'elder', ['uwe', 'ichafu', 'akwa'],
          'The elder wants his red cap for the festival.', "L'ancien veut son bonnet rouge pour la fête."),
    cloth(Y+'q3', 'Achọrọ m ịchafụ edo maka ememe.', 'ichafu', 'woman', ['okpu', 'bag', 'shoes'],
          'Adaeze ties a gold head-tie for the festival.', 'Adaeze noue un foulard doré pour la fête.'),
    m(Y+'q4', 'What does "maka ememe" mean?', 'Que veut dire « maka ememe » ?', 'for the festival', ['for the festival', 'after the festival', 'without the festival', 'at the market'],
      ['pour la fête', 'après la fête', 'sans la fête', 'au marché']),
    sell(Y+'q5', 'Nye m ji, biko.', 'yam', 'ugo', ['corn', 'pear', 'plantain'], 'Yams from the stall for the feast.', 'Des ignames de l\'étal pour le festin.'),
    kput(Y+'q6', "Tinye nkụ n'ọkụ, anyị ga-esi ji.", 'wood', 'fire', 'woman', [('wood', 'table'), ('salt', 'fire'), ('pepper', 'pot')],
         '"Anyị ga-esi ji" = we will cook yam: wood in the fire.', '« Anyị ga-esi ji » = nous allons cuire l\'igname : du bois dans le feu.'),
    kput(Y+'q7', "Tinye nnu n'ofe.", 'salt', 'pot', 'woman', [('salt', 'table'), ('pepper', 'fire'), ('wood', 'pot')],
         'Yam pottage needs salt.', "La bouillie d'igname a besoin de sel."),
    obi(Y+'q8', 'Weta ji ọhụrụ, nwa m.', 'giveyam', 'elder', ['kola', 'sit', 'dance'],
        'At the Obi: the new yam for the elder.', "À l'Obi : la nouvelle igname pour l'ancien."),
    m(Y+'q9', 'What does Ichie Nnamdi do with the first new yam?', "Que fait Ichie Nnamdi de la première igname nouvelle ?", 'He eats it first and gives thanks',
      ['He eats it first and gives thanks', 'He sells it at the market', 'He plants it again', 'He gives it to the dog'],
      ['Il la mange en premier et rend grâce', 'Il la vend au marché', 'Il la replante', 'Il la donne au chien']),
    yams(Y+'q10', 'Weta ji ise maka ndị ọbịa.', 5, 'elder', 'Five yams for the guests.', 'Cinq ignames pour les invités.'),
    m(Y+'q11', 'The masquerade arrives. What does Ugo shout?', 'La mascarade arrive. Que crie Ugo ?', 'Lee! Mmanwụ na-abịa!',
      ['Lee! Mmanwụ na-abịa!', 'Ka chi foo!', 'Agụụ na-agụ m!', 'Nye m okpu!']),
    obi(Y+'q12', 'Atụla egwu. Bịa ebe a.', 'come', 'woman', ['left', 'sit', 'dance'],
        'Don\'t be afraid: come to Adaeze.', "N'aie pas peur : viens vers Adaeze."),
    body(Y+'q13', 'Igba na-akụ! Gee ntị!', 'ear', 'obinna', 'The drums are beating: listen (ear)!', 'Les tambours battent : écoute (oreille) !'),
    obi(Y+'q14', 'Bịa gbaa egwu Atilogwu!', 'dance', 'obinna', ['sit', 'come', 'right'],
        'Dance like the Atilogwu!', 'Danse comme les Atilogwu !'),
    m(Y+'q15', 'What day of the week is the festival if yesterday was Afọ?', 'Quel jour de marché est la fête si hier était Afọ ?', 'Nkwọ', ['Nkwọ', 'Eke', 'Orie', 'Afọ'],
      ex='Eke, Orie, Afọ, Nkwọ: after Afọ comes Nkwọ.', exf='Eke, Orie, Afọ, Nkwọ : après Afọ vient Nkwọ.'),
    cook(Y+'q16', 'Ji esiela! Were ya, rie.', 'eat', 'woman', ['plate', 'stand', 'water'],
         'The yam is cooked: take it and sit to eat.', "L'igname est cuite : prends-la et assieds-toi pour manger.", held=['food']),
    m(Y+'q17', 'You taste the new yam. What do you say?', 'Tu goûtes la nouvelle igname. Que dis-tu ?', 'Ji ọhụrụ dị ụtọ!',
      ['Ji ọhụrụ dị ụtọ!', 'Ọ dị oke ọnụ!', 'Ike gwụrụ m!', 'Achọghị m ji!']),
    ty(Y+'q18', 'Type "Thank you, everyone" in Igbo', 'Écris « Merci à tous » en igbo', 'Daalụ nụ', accept=['Daalu nu']),
    m(Y+'q19', 'The festival ends. What do you say to the elder?', "La fête se termine. Que dis-tu à l'ancien ?", 'Daalụ! Ka ọ dị!',
      ['Daalụ! Ka ọ dị!', 'Nnọọ! Bịa!', 'Ndo! Ọ dị oke ọnụ!', 'Mba! Gbaa ọsọ!']),
    m(Y+'q20', 'Ugo hugs you. What does he say?', "Ugo te serre dans ses bras. Que dit-il ?", 'You are one of us now!',
      ['You are one of us now!', 'You are a visitor!', 'You are late!', 'You are a masquerade!'],
      ['Tu es des nôtres maintenant !', 'Tu es un visiteur !', 'Tu es en retard !', 'Tu es une mascarade !'],
      ex='"Ị bụ" = you are, "otu n\'ime anyị" = one of us.', exf='« Ị bụ » = tu es, « otu n\'ime anyị » = l\'un de nous.',
      talk=talk('ugo', "Ị bụ otu n'ime anyị ugbu a!", True)),
]

renumber = s5.renumber
rng = random.Random(714)
plain = lambda L: [e for e in L if 'talk' not in e and 'act' not in e]
acts = lambda L: [e for e in L if 'act' in e]
R = renumber(sum((rng.sample(plain(L), 4) + rng.sample(acts(L), 1) for L in (L1, L2, L3, L4)), []), 'ig-s7r-q')
rng.shuffle(R)
mix = sum((rng.sample(plain(L), 3) for L in (L1, L2, L3, L4)), []) + rng.sample(plain(L6), 3)
rng.shuffle(mix)
BOSS = [
    m('ig-s7t-q1', 'The Igwe himself tests you before the whole village. What does he say?', "L'Igwe lui-même te teste devant tout le village. Que dit-il ?",
      'Speak Igbo for us today!', ['Speak Igbo for us today!', 'Sell yams for us today!', 'Cook soup for us today!', 'Go home today!'],
      ["Parle igbo pour nous aujourd'hui !", "Vends des ignames pour nous aujourd'hui !", "Fais la soupe pour nous aujourd'hui !", "Rentre aujourd'hui !"],
      ex='"Asụ Igbo" = speak Igbo, "nye anyị" = for us.', exf='« Asụ Igbo » = parle igbo, « nye anyị » = pour nous.',
      talk=talk('elder', 'Sụọ Igbo nye anyị taa!', True)),
    obi('ig-s7t-q2', 'Nwa m, weta ọjị.', 'kola', 'elder', ['giveyam', 'dance', 'sit'], 'Kola first: bring it to the Igwe.', "D'abord la kola : apporte-la à l'Igwe."),
    body('ig-s7t-q3', 'Weli aka gị elu!', 'hand', 'obinna', '"Weli aka gị elu" = hands up!', '« Weli aka gị elu » = les mains en l\'air !'),
    *renumber(mix, 'ig-s7t-m'),
    yams('ig-s7t-q19', 'Weta ji atọ maka Igwe.', 3, 'woman', 'Three yams for the king.', 'Trois ignames pour le roi.'),
    m('ig-s7t-q20', 'The Igwe stands and the village cheers. What does he say?', "L'Igwe se lève et le village applaudit. Que dit-il ?", 'You are a master of Igbo words!',
      ['You are a master of Igbo words!', 'You are a visitor here!', 'You are late for school!', 'You are too tired!'],
      ['Tu es un maître de la parole igbo !', 'Tu es un visiteur ici !', "Tu es en retard pour l'école !", 'Tu es trop fatigué !'],
      ex='"Ọkà okwu" = a master of words, an orator. Your final title: Ọkà Okwu!', exf='« Ọkà okwu » = un maître de la parole. Ton titre final : Ọkà Okwu !',
      talk=talk('elder', 'Ị bụ ọkà okwu Igbo!', True)),
]


def lesson(i, num, title, titleFr, ex):
    body_ = json.dumps({'id': i, 'stageId': 'igbo-stage-7', 'lessonNumber': num, 'type': 'vocabulary', 'title': title,
                        'titleFr': titleFr, 'xpReward': 15, 'exercises': ex}, ensure_ascii=False, indent=2)
    return '\n'.join('  ' + l for l in body_.split('\n')) + ','


def main():
    for L in (L1, L2, L3, L4, R, L6, BOSS):
        assert len(L) == 20, len(L)
    block = '\n'.join([START,
        lesson('ig-s7-1', 43, 'Iri Ji: the New Yam Festival', "Iri Ji : la fête de l'igname", L1),
        lesson('ig-s7-2', 44, 'Egwu: music and dance', 'Egwu : musique et danse', L2),
        lesson('ig-s7-3', 45, 'Mmanwụ: the masquerades', 'Mmanwụ : les mascarades', L3),
        lesson('ig-s7-4', 46, 'Ekele: festival wishes', 'Ekele : les vœux de fête', L4),
        lesson('ig-s7-5', 47, 'Revision 7: the festival chest', 'Révision 7 : le coffre de la fête', R),
        lesson('ig-s7-6', 48, 'Ụbọchị Iri Ji: festival day', 'Ụbọchị Iri Ji : le jour de la fête', L6),
        lesson('ig-s7-7', 49, 'Ule ikpeazụ: the final test', 'Ule ikpeazụ : le dernier examen', BOSS), END])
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
