"""Amharic stage 7, መስቀል (Meskel, 27 September): 3 sections x 7 lessons (12/18, notes/amharic-plan.md).
Mirrors IGBO / MOORE stage 7 lesson for lesson:
  1 The feast (መስቀል + the ደመራ bonfire, the yellow አደይ አበባ, Yonas's ከበሮ + እስክስታ, wishes: "እንኳን አደረሳችሁ" ->
    "እንኳን አብሮ አደረሰን", the feast food; final title የአማርኛ ሊቅ = a master of Amharic)
  2 Ethiopian names (names that are words: ፍቅር love, ብርሃን light, ተስፋዬ my hope, መሠረት foundation, አበበ he
    blossomed; a child carries the father's name as its second name: ዳዊት ተስፋዬ; twins መንታ; ክርስትና christening)
  3 ተረት: folk tales (the call "ተረት ተረት!" -> "የመሠረት!"; the fox (ቀበሮ) and the hyena (ጅብ) farm one field: the
    greedy hyena takes the tops, the fox plants groundnuts; next year he takes the roots, the fox plants barley. The
    clever-one-tricks-the-greedy-one field tale is told in many forms across Africa. Ending "ተረቴን መልሱ፣ አፌን በዳቦ አብሱ")
Words checked with Downloads/Afroslang_tests/amharic_dict/amdict.py (notes/amharic-dictionary-check.md); native review.
Run AFTER amharic_stage6.py:  python art/lessons/amharic_stage7.py"""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


lk, l3, l4, l6 = load('lk', 'amharic_kit.py'), load('l3', 'amharic_stage3.py'), load('l4', 'amharic_stage4.py'), load('l6', 'amharic_stage6.py')
m, ty, talk, act, WHO = lk.m, lk.ty, lk.talk, lk.act, lk.WHO
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
cook, cloth, plates, kput = l3.cook, l4.cloth, l6.plates, l6.kput
START, END = '  // >>> stage-7 (art/lessons/amharic_stage7.py)', '  // <<< stage-7'

# ══ Section 1: the feast ══
A = 'am-k7a1-'
A1 = topic(A, [
    ('መስቀል', 'Meskel (the Cross)', 'Meskel (la Croix)', '"መስቀል" = cross; the Meskel feast (27 September) remembers the finding of the True Cross.', "« መስቀል » = croix ; la fête de Meskel (27 septembre) rappelle la découverte de la Vraie Croix."),
    ('ደመራ', 'Demera (the bonfire)', 'Demera (le grand feu)', '"ደመራ" = the tall pile of poles lit on Meskel eve; people watch which way it falls.', "« ደመራ » = le grand bûcher allumé la veille de Meskel ; on regarde de quel côté il tombe."),
    ('በዓል', 'Holiday, feast', 'Fête', None, None),
    ('አደይ አበባ', 'Meskel daisy', 'Marguerite de Meskel', '"አደይ አበባ" = the yellow flower that covers the hills when the rains end, at Meskel and New Year.', "« አደይ አበባ » = la fleur jaune qui couvre les collines à la fin des pluies, à Meskel et au Nouvel An."),
    ('ችቦ', 'Torch', 'Torche', None, None),
    ('ሰዎች', 'People', 'Les gens', None, None),
], [
    (1, m(None, 'On the eve of the feast a tall pile of poles is set on fire in the square. What is it?', 'La veille de la fête, un grand bûcher est allumé sur la place. Qu\'est-ce que c\'est ?', 'ደመራ',
          ['ደመራ', 'ገበያ', 'ትምህርት ቤት', 'ሆስፒታል'])),
    (4, act(None, 'እንኳን ደህና መጡ! እዚህ ይቀመጡ።', 'sit', 'elder', ['stand', 'come', 'water'], 'Gash Tesfaye welcomes you to the feast: sit here.', "Gash Tesfaye t'accueille à la fête : assieds-toi ici.")),
    (8, m(None, 'The hills turn yellow with flowers at the end of the rains. Which flower?', 'Les collines jaunissent de fleurs à la fin des pluies. Quelle fleur ?', 'አደይ አበባ',
          ['አደይ አበባ', 'ደመራ', 'ችቦ', 'ዳቦ'])),
    (12, m(None, '"በዓል" means …?', '« በዓል » veut dire … ?', 'Holiday, feast', ['Holiday, feast', 'Market', 'Drum', 'Field'], ['Fête', 'Marché', 'Tambour', 'Champ'])),
    (16, act(None, 'ይነሱ! ቄሱ መጡ።', 'stand', 'elder', ['sit', 'come', 'dance'], '"ቄሱ መጡ" = the priest has come: stand up.', "« ቄሱ መጡ » = le prêtre est arrivé : levez-vous.")),
    (19, m(None, 'Each person brings a burning stick to the bonfire. What is it?', 'Chacun apporte un bâton enflammé au bûcher. Qu\'est-ce que c\'est ?', 'ችቦ',
           ['ችቦ', 'ደመራ', 'ዳቦ', 'ከበሮ'])),
])

A = 'am-k7a2-'
A2 = topic(A, [
    ('ከበሮ', 'Kebero (drum)', 'Kebero (tambour)', '"ከበሮ" = the big two-sided drum played at church feasts and weddings.', "« ከበሮ » = le grand tambour à deux faces des fêtes d'église et des mariages."),
    ('እስክስታ', 'Eskista (shoulder dance)', 'Eskista (danse des épaules)', '"እስክስታ" = the dance where the shoulders, neck and chest shake fast.', "« እስክስታ » = la danse où les épaules, le cou et la poitrine bougent très vite."),
    ('ዘፈን', 'Song', 'Chanson', None, None),
    ('ዘፈነ', 'Sing, he sang', 'Chanter, il a chanté', None, None),
    ('ጨፈረ', 'Dance, he danced', 'Danser, il a dansé', None, None),
    ('ይጨፍሩ', 'Dance (polite)', 'Dansez', None, None),
], [
    (1, m(None, 'Yonas beats it with his hands: a big drum with skin on both sides. What is it?', 'Yonas le frappe des mains : un grand tambour avec une peau des deux côtés. Qu\'est-ce que c\'est ?', 'ከበሮ',
          ['ከበሮ', 'እስክስታ', 'ድስት', 'ቅርጫት'])),
    (4, act(None, 'ይምጡ ይጨፍሩ!', 'dance', 'obinna', ['sit', 'left', 'right'], '"ይጨፍሩ" = dance.', "« ይጨፍሩ » = dansez.")),
    (8, m(None, '"ዘፈን" means …?', '« ዘፈን » veut dire … ?', 'Song', ['Song', 'Drum', 'Flag', 'Robe'], ['Chanson', 'Tambour', 'Drapeau', 'Robe'])),
    (12, act(None, 'ወደ ቀኝ ይሂዱ፣ ዮናስ ከበሮ ይመታል!', 'right', 'obinna', ['sit', 'left', 'dance'], 'Go right, Yonas is playing the drum!', "Va à droite, Yonas joue du tambour !")),
    (16, act(None, 'እንዝፈን! እዚህ ይቀመጡ።', 'sit', 'elder', ['stand', 'come', 'water'], '"እንዝፈን" = let us sing: sit down for the song.', "« እንዝፈን » = chantons : assieds-toi pour la chanson.")),
    (19, ty(None, 'Say "drum".', 'Dis « tambour ».', 'ከበሮ')),
])

A = 'am-k7a3-'
A3 = topic(A, [
    ('እንኳን አደረሳችሁ', 'Happy holiday (to many)', 'Bonne fête (à plusieurs)', 'The feast wish, word for word "good that He brought you (to this day)".', "Le vœu de fête, mot à mot « heureux qu'Il vous ait amenés (à ce jour) »."),
    ('እንኳን አብሮ አደረሰን', 'And to us all together', 'À nous tous ensemble', 'The answer to the feast wish: "good that He brought us together".', "La réponse au vœu de fête : « heureux qu'Il nous ait amenés ensemble »."),
    ('እንኳን አደረሰዎ', 'Happy holiday (polite)', 'Bonne fête (poli)', None, None),
    ('መልካም በዓል', 'Happy holiday', 'Bonne fête', None, None),
    ('እግዚአብሔር ይመስገን', 'Thank God', 'Dieu merci', None, None),
    ('በጣም ጥሩ', 'Very good, well done', 'Très bien, bravo', None, None),
], [
    (1, m(None, 'Gash Tesfaye greets you on the feast day: "እንኳን አደረሳችሁ!" What do you answer?', 'Gash Tesfaye te salue le jour de fête : « እንኳን አደረሳችሁ ! » Que réponds-tu ?', 'እንኳን አብሮ አደረሰን',
          ['እንኳን አብሮ አደረሰን', 'አመሰግናለሁ፣ ቻው', 'ይቅርታ', 'መልካም ጉዞ'], talk=talk('elder', 'እንኳን አደረሳችሁ!', True, 'እንኳን አብሮ አደረሰን!'))),
    (5, act(None, 'በጣም ጥሩ! ወደዚህ ይምጡ።', 'come', 'obinna', ['sit', 'left', 'right'], 'Yonas drummed well: come and congratulate him.', "Yonas a bien joué : viens le féliciter.")),
    (9, m(None, 'On the feast morning Meron says "እግዚአብሔር ይመስገን!" What does she do?', 'Le matin de la fête Meron dit « እግዚአብሔር ይመስገን ! » Que fait-elle ?', 'She thanks God',
          ['She thanks God', 'She asks for money', 'She says goodbye', 'She is sorry'], ['Elle remercie Dieu', "Elle demande de l'argent", 'Elle dit au revoir', 'Elle est désolée'])),
    (13, m(None, 'Gash Tesfaye: "መልካም በዓል!" What does he wish you?', 'Gash Tesfaye : « መልካም በዓል ! » Que te souhaite-t-il ?', 'A happy holiday',
           ['A happy holiday', 'Money', 'A drum', 'Food'], ['Une bonne fête', "De l'argent", 'Un tambour', 'De la nourriture'])),
    (17, ty(None, 'Answer the feast wish.', 'Réponds au vœu de fête.', 'እንኳን አብሮ አደረሰን')),
])

A = 'am-k7a4-'
A4 = topic(A, [
    ('ዶሮ ወጥ', 'Chicken wat', 'Wat de poulet', 'The feast dish: chicken stew with eggs, cooked for every big holiday.', "Le plat de fête : ragoût de poulet aux œufs, cuisiné à chaque grande fête."),
    ('ሥጋ', 'Meat', 'Viande', None, None),
    ('አብሮ', 'Together', 'Ensemble', None, None),
    ('ሁላችንም', 'All of us', 'Nous tous', None, None),
    ('ሆዳም', 'Greedy, glutton', 'Glouton', None, None),
    ('ሁሉም', 'Everyone, all', 'Tout le monde', None, None),
], [
    (1, m(None, 'The feast tray: injera with chicken stew. What is the dish?', 'Le plateau de fête : de l\'injera avec du ragoût de poulet. Quel plat ?', 'ዶሮ ወጥ',
          ['ዶሮ ወጥ', 'ሽሮ', 'ቆሎ', 'ቡና'])),
    (5, kput(None, 'እንጨቱን እሳቱ ውስጥ ያድርጉ፣ ሥጋውን እናብስል።', 'wood', 'fire', 'woman', [('wood', 'pot'), ('salt', 'fire'), ('plate', 'table')], 'Wood in the fire, to cook the meat.', "Du bois dans le feu, pour cuire la viande.")),
    (9, plates(None, 'ሁላችንም መጣን! ስምንት ሳህን ያምጡ።', 8, 'woman', 'Everyone is coming: eight plates ("ስምንት" = eight).', "Tout le monde vient : huit assiettes (« ስምንት » = huit).")),
    (13, cook(None, 'ምግቡ በሰለ። ያምጡ።', 'food', 'woman', ['plate', 'wood', 'pepper'], 'Bring the food.', "Apporte le repas.")),
    (17, cook(None, 'እንብላ! ሁላችንም አብረን!', 'eat', 'woman', ['sit', 'stand', 'water'], 'The feast: all of us together, come and eat!', "Le festin : nous tous ensemble, venez manger !")),
])

A5 = revision('am-k7a5-', [A1, A2, A3, A4])

A6 = day('am-k7a6-', [
    (1, m(None, 'Meskel morning. Meron greets you. What does she say?', 'Le matin de Meskel. Meron te salue. Que dit-elle ?', 'እንኳን አደረሳችሁ',
          ['እንኳን አደረሳችሁ', 'ደህና እደሩ', 'ወራጅ አለ', 'ርቦኛል'], talk=talk('woman', 'እንኳን አደረሳችሁ!', True, 'እንኳን አብሮ አደረሰን!'))),
    (4, cloth(None, 'ነጠላውን ይስጡኝ፣ ዛሬ በዓል ነው!', 'ichafu', 'woman', ['uwe', 'okpu', 'bag'], 'The white netela for the feast.', "Le netela blanc pour la fête.")),
    (7, act(None, 'ይነሱ! ቄሱ መጡ።', 'stand', 'elder', ['sit', 'come', 'dance'], 'Stand, the priest has come.', "Lève-toi, le prêtre est arrivé.")),
    (10, act(None, 'ይምጡ ይጨፍሩ!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Dance eskista with Yonas.', "Danse l'eskista avec Yonas.")),
    (13, plates(None, 'ስድስት ሳህን ያምጡ።', 6, 'woman', 'Six plates for the feast.', "Six assiettes pour le festin.")),
    (16, m(None, 'Yonas stops drumming. What do you shout?', "Yonas s'arrête de jouer. Que cries-tu ?", 'በጣም ጥሩ!', ['በጣም ጥሩ!', 'ይጠብቁኝ!', 'ርቦኛል!', 'በሩን ይዝጉ!'])),
], [A1, A2, A3, A4])

A7 = boss('am-k7a7-',
          m(None, 'The final test. Gash Tesfaye greets you: "እንኳን አደረሳችሁ፣ ልጄ!" The right answer?', "L'épreuve finale. Gash Tesfaye te salue : « እንኳን አደረሳችሁ፣ ልጄ ! » La bonne réponse ?", 'እንኳን አብሮ አደረሰን',
            ['እንኳን አብሮ አደረሰን', 'ደህና እደሩ', 'ይቅርታ', 'በጣም ጥሩ'], talk=talk('elder', 'እንኳን አደረሳችሁ፣ ልጄ!', True, 'እንኳን አብሮ አደረሰን!')),
          m(None, 'Gash Tesfaye stands: "አሁን የአማርኛ ሊቅ ነዎት!" What are you now?', 'Gash Tesfaye se lève : « አሁን የአማርኛ ሊቅ ነዎት ! » Que es-tu maintenant ?', 'A master of Amharic',
            ['A master of Amharic', 'A visitor', 'A trader', 'A drummer'], ['Un maître de l\'amharique', 'Un visiteur', 'Un commerçant', 'Un tambourineur'],
            ex='"ሊቅ" = a learned master, "አማርኛ" = the Amharic language: the highest title!', exf="« ሊቅ » = un maître savant, « አማርኛ » = la langue amharique : le plus haut titre !",
            talk=talk('elder', 'አሁን የአማርኛ ሊቅ ነዎት!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('am-k7a-1', 'መስቀል: the Meskel feast', 'መስቀል : la fête de Meskel', A1),
      ('am-k7a-2', 'ከበሮ እና እስክስታ: music and dance', 'ከበሮ et እስክስታ : musique et danse', A2),
      ('am-k7a-3', 'እንኳን አደረሳችሁ: feast wishes', 'እንኳን አደረሳችሁ : les vœux de fête', A3),
      ('am-k7a-4', 'ዶሮ ወጥ: the feast', 'ዶሮ ወጥ : le festin', A4),
      ('am-k7a-5', 'Revision: the feast chest', 'Révision : le coffre de la fête', A5),
      ('am-k7a-6', 'Meskel day', 'Le jour de Meskel', A6),
      ('am-k7a-7', 'The final test', "L'épreuve finale", A7)]

# ══ Section 2: Ethiopian names ══
A = 'am-k7b1-'
B1 = topic(A, [
    ('ስም', 'Name', 'Nom', '"ስም" = name. Many Ethiopian names are plain words: love, light, hope.', "« ስም » = nom. Beaucoup de prénoms éthiopiens sont de simples mots : amour, lumière, espoir."),
    ('ስምዎ ማን ነው?', 'What is your name? (polite)', "Comment vous appelez-vous ?", None, None),
    ('ፍቅር', 'Love (also a name)', 'Amour (aussi un prénom)', None, None),
    ('ብርሃን', 'Light (also a name)', 'Lumière (aussi un prénom)', None, None),
    ('ተስፋዬ', 'My hope (a name)', 'Mon espoir (un prénom)', '"ተስፋ" = hope + "-ዬ" = my: Gash Tesfaye\'s name means "my hope".', "« ተስፋ » = espoir + « -ዬ » = mon : le nom de Gash Tesfaye veut dire « mon espoir »."),
    ('አበበ', 'He blossomed (a name)', 'Il a fleuri (un prénom)', '"አበበ" = he blossomed, from አበባ (flower).', "« አበበ » = il a fleuri, de አበባ (fleur)."),
], [
    (1, m(None, 'A baby girl is called ፍቅር. What does her name say?', 'Une petite fille s\'appelle ፍቅር. Que dit son prénom ?', 'Love',
          ['Love', 'Go home', 'Big market', 'Good night'], ['Amour', 'Rentre', 'Grand marché', 'Bonne nuit'])),
    (4, m(None, 'ተስፋዬ = ተስፋ + -ዬ. What does "ተስፋ" mean?', 'ተስፋዬ = ተስፋ + -ዬ. Que veut dire « ተስፋ » ?', 'Hope',
          ['Hope', 'Drum', 'Field', 'Night'], ['Espoir', 'Tambour', 'Champ', 'Nuit'])),
    (8, m(None, 'A new friend asks "ስምዎ ማን ነው?" What does he want to know?', 'Un nouvel ami demande « ስምዎ ማን ነው ? » Que veut-il savoir ?', 'Your name',
          ['Your name', 'Your age', 'Your village', 'Your price'], ['Ton nom', 'Ton âge', 'Ton village', 'Ton prix'])),
    (12, m(None, 'Which name comes from አበባ, "flower"?', 'Quel prénom vient de አበባ, « fleur » ?', 'አበበ',
           ['አበበ', 'ፍቅር', 'ብርሃን', 'ተስፋዬ'])),
    (16, m(None, 'A boy is called ብርሃን. What does it mean?', 'Un garçon s\'appelle ብርሃን. Que veut dire ce prénom ?', 'Light',
           ['Light', 'Name', 'Child', 'Feast'], ['Lumière', 'Nom', 'Enfant', 'Fête'])),
    (19, ty(None, 'Type the word for "name".', 'Écris le mot pour « nom ».', 'ስም')),
])

A = 'am-k7b2-'
B2 = topic(A, [
    ('መንታ', 'Twin, twins', 'Jumeau, jumeaux', None, None),
    ('ቤተሰብ', 'Family', 'Famille', None, None),
    ('ታላቅ', 'Older (sibling)', 'Aîné', None, None),
    ('ታናሽ', 'Younger (sibling)', 'Cadet', None, None),
    ('ሕፃን', 'Baby, small child', 'Bébé, petit enfant', None, None),
    ('አባቴ', 'My father', 'Mon père', None, None),
], [
    (1, m(None, 'Two babies are born together. What are they?', 'Deux bébés naissent ensemble. Que sont-ils ?', 'መንታ',
          ['መንታ', 'ታላቅ', 'ታናሽ', 'ቤተሰብ'])),
    (5, m(None, 'Dawit\'s full name is "ዳዊት ተስፋዬ". Who is ተስፋዬ?', 'Le nom complet de Dawit est « ዳዊት ተስፋዬ ». Qui est ተስፋዬ ?', 'His father',
          ['His father', 'His brother', 'His village', 'His teacher'], ['Son père', 'Son frère', 'Son village', 'Son enseignant'],
          ex='Ethiopians have no family name: the second name is the father\'s first name.', exf="Les Éthiopiens n'ont pas de nom de famille : le deuxième nom est le prénom du père.")),
    (9, m(None, 'Meron is 14, Dawit 12. To Meron, Dawit is her …?', 'Meron a 14 ans, Dawit 12. Pour Meron, Dawit est son … ?', 'ታናሽ ወንድም',
          ['ታናሽ ወንድም', 'ታላቅ ወንድም', 'መንታ', 'አባት'], ex='"ታናሽ" = the younger; "ታላቅ" = the older.', exf="« ታናሽ » = le cadet ; « ታላቅ » = l'aîné.")),
    (13, m(None, 'Dawit talks about Meron: she is older. Which word?', 'Dawit parle de Meron : elle est plus âgée. Quel mot ?', 'ታላቅ', ['ታላቅ', 'ታናሽ', 'ሕፃን', 'መንታ'])),
    (17, m(None, 'Father, mother, children, grandparents together are one …?', 'Père, mère, enfants, grands-parents ensemble forment une … ?', 'ቤተሰብ',
           ['ቤተሰብ', 'ገበያ', 'እርሻ', 'በዓል'])),
])

A = 'am-k7b3-'
B3 = topic(A, [
    ('ክርስትና', 'Christening', 'Baptême', '"ክርስትና" = the christening: a boy at 40 days, a girl at 80 days, with a church name.', "« ክርስትና » = le baptême : un garçon à 40 jours, une fille à 80 jours, avec un nom d'église."),
    ('ስም አወጡ', 'They gave a name', 'Ils ont donné un nom', '"ስም ማውጣት" = to give a name (word for word: to bring out a name).', "« ስም ማውጣት » = donner un nom (mot à mot : sortir un nom)."),
    ('እንግዳ', 'Guest', 'Invité', None, None),
    ('ስጦታ', 'Gift', 'Cadeau', None, None),
    ('ስሞች', 'Names', 'Noms', None, None),
    ('ቤተ ክርስቲያን', 'Church', 'Église', None, None),
], [
    (1, m(None, 'At 40 days the baby boy goes to church and gets his church name. What is this called?', "À 40 jours, le petit garçon va à l'église et reçoit son nom d'église. Comment ça s'appelle ?", 'ክርስትና',
          ['ክርስትና', 'መስቀል', 'ገበያ', 'እስክስታ'])),
    (5, m(None, 'The baby is named after Gash Tesfaye. Whose name does the baby carry?', 'Le bébé porte le nom de Gash Tesfaye. Le nom de qui porte-t-il ?', "Gash Tesfaye's",
          ["Gash Tesfaye's", "Emama's", "Yonas's", "The teacher's"], ['Celui de Gash Tesfaye', "Celui d'Emama", 'Celui de Yonas', "Celui de l'enseignant"])),
    (9, act(None, 'ቅርጫቱን ይውሰዱ።', 'basket', 'woman', ['sit', 'water', 'come'], 'Bring the basket of gifts for the new baby.', "Apporte le panier de cadeaux pour le bébé.")),
    (13, m(None, '"እንግዳ" is …?', '« እንግዳ », c\'est … ?', 'A guest', ['A guest', 'A twin', 'A drum', 'A name'], ['Un invité', 'Un jumeau', 'Un tambour', 'Un nom'])),
    (17, act(None, 'ይግቡ፣ እዚህ ይቀመጡ።', 'sit', 'elder', ['stand', 'come', 'water'], 'Come in and sit.', "Entre et assieds-toi.")),
])

A = 'am-k7b4-'
B4 = topic(A, [
    ('ስሜ … ነው', 'My name is …', "Je m'appelle …", None, None),
    ('አባቴ', 'My father', 'Mon père', None, None),
    ('እናቴ', 'My mother', 'Ma mère', None, None),
    ('ኢትዮጵያዊ', 'Ethiopian', 'Éthiopien', None, None),
    ('አማርኛ', 'Amharic (the language)', "L'amharique (la langue)", '"አማርኛ" = Amharic, the language you are learning, written in ፊደል.', "« አማርኛ » = l'amharique, la langue que tu apprends, écrite en ፊደል."),
    ('ሊቅ', 'Learned master', 'Maître savant', None, None),
], [
    (1, m(None, 'Yonas introduces himself. What does he say first?', "Yonas se présente. Que dit-il d'abord ?", 'ስሜ ዮናስ ነው',
          ['ስሜ ዮናስ ነው', 'አባቴ ዮናስ ነው', 'መልካም በዓል', 'ስምዎ ማን ነው?'])),
    (5, m(None, 'Yonas was born in Ethiopia. He is …?', 'Yonas est né en Éthiopie. Il est … ?', 'ኢትዮጵያዊ',
          ['ኢትዮጵያዊ', 'ሊቅ', 'መንታ', 'እንግዳ'])),
    (9, m(None, 'Which word is the language you are learning?', 'Quel mot est la langue que tu apprends ?', 'አማርኛ', ['አማርኛ', 'ኢትዮጵያዊ', 'ቤተሰብ', 'ስም'])),
    (13, m(None, 'Which word means "my mother"?', 'Quel mot veut dire « ma mère » ?', 'እናቴ', ['እናቴ', 'አባቴ', 'ታናሽ', 'ታላቅ'])),
    (17, ty(None, 'Say "my mother".', 'Dis « ma mère ».', 'እናቴ')),
])

B5 = revision('am-k7b5-', [B1, B2, B3, B4])

B6 = day('am-k7b6-', [
    (1, m(None, "Meron's aunt had two babies at once. What are they?", "La tante de Meron a eu deux bébés d'un coup. Que sont-ils ?", 'መንታ',
          ['መንታ', 'እንግዳ', 'ስሞች', 'ሊቅ'])),
    (4, act(None, 'ቅርጫቱን ይውሰዱ።', 'basket', 'woman', ['sit', 'water', 'come'], 'Bring the basket of gifts.', "Apporte le panier de cadeaux.")),
    (7, act(None, 'እንኳን ደህና መጡ! እዚህ ይቀመጡ።', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit for the christening feast.', "Assieds-toi pour la fête du baptême.")),
    (10, m(None, 'The priest gives the babies their …?', 'Le prêtre donne aux bébés leurs … ?', 'ስሞች', ['ስሞች', 'ገንዘብ', 'ከበሮ', 'መንታ'])),
    (13, plates(None, 'አምስት ሳህን ያምጡ።', 5, 'woman', 'Five plates for the guests.', "Cinq assiettes pour les invités.")),
    (16, m(None, 'A guest asks your name. What do you say?', 'Un invité demande ton nom. Que dis-tu ?', 'ስሜ … ነው', ['ስሜ … ነው', 'ስምዎ ማን ነው?', 'አባቴ … ነው', 'እንኳን አብሮ አደረሰን'])),
], [B1, B2, B3, B4])

B7 = boss('am-k7b7-',
          m(None, 'The names test. A baby is called ብርሃን. What does the name say?', "L'épreuve des noms. Un bébé s'appelle ብርሃን. Que dit son prénom ?", 'Light',
            ['Light', 'Love', 'My hope', 'He blossomed'], ['Lumière', 'Amour', 'Mon espoir', 'Il a fleuri'], talk=talk('elder', 'ስሙ ብርሃን ነው።', False)),
          m(None, 'Gash Tesfaye: "ስሞቻችንን ያውቃሉ!" What does he say?', 'Gash Tesfaye : « ስሞቻችንን ያውቃሉ ! » Que dit-il ?', 'You know our names!',
            ['You know our names!', 'You forgot your name!', 'You are a twin!', 'Go home!'], ['Vous connaissez nos noms !', 'Vous avez oublié votre nom !', 'Vous êtes un jumeau !', 'Rentrez !'],
            talk=talk('elder', 'ስሞቻችንን ያውቃሉ!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('am-k7b-1', 'ፍቅር, ብርሃን: names that speak', 'ፍቅር, ብርሃን : des noms qui parlent', B1),
      ('am-k7b-2', 'መንታ: twins and the family', 'መንታ : jumeaux et famille', B2),
      ('am-k7b-3', 'ክርስትና: naming a baby', 'ክርስትና : nommer un bébé', B3),
      ('am-k7b-4', 'ስሜ … ነው: telling your name', "ስሜ … ነው : dire son nom", B4),
      ('am-k7b-5', 'Revision: the names chest', 'Révision : le coffre des noms', B5),
      ('am-k7b-6', 'A christening day', 'Un jour de baptême', B6),
      ('am-k7b-7', 'The names test', "L'épreuve des noms", B7)]

# ══ Section 3: ተረት, folk tales ══
A = 'am-k7c1-'
C1 = topic(A, [
    ('ተረት', 'Folk tale; proverb', 'Conte ; proverbe', '"ተረት" = a folk tale, and also a proverb. The teller calls "ተረት ተረት!" and the listeners answer "የመሠረት!".', "« ተረት » = un conte, et aussi un proverbe. Le conteur appelle « ተረት ተረት ! » et on répond « የመሠረት ! »."),
    ('ተረት ተረት', 'Tale, tale! (the call)', 'Conte, conte ! (l\'appel)', None, None),
    ('የመሠረት', 'Of the foundation! (the answer)', 'De la fondation ! (la réponse)', None, None),
    ('ጅብ', 'Hyena', 'Hyène', '"ጅብ" = the hyena: greedy and foolish in the tales.', "« ጅብ » = l'hyène : gourmande et sotte dans les contes."),
    ('ቀበሮ', 'Fox', 'Renard', '"ቀበሮ" = the fox (the Ethiopian wolf is ቀይ ቀበሮ, "red fox"): the clever one of many Amharic tales.', "« ቀበሮ » = le renard : le malin de beaucoup de contes amhariques."),
    ('ይስሙ', 'Listen (polite)', 'Écoutez', None, None),
], [
    (1, m(None, 'Gash Tesfaye starts a tale: "ተረት ተረት!" What do you answer?', 'Gash Tesfaye commence un conte : « ተረት ተረት ! » Que réponds-tu ?', 'የመሠረት!',
          ['የመሠረት!', 'እንኳን አብሮ አደረሰን!', 'ወራጅ አለ!', 'አሜን!'], talk=talk('elder', 'ተረት ተረት!', True, 'የመሠረት!'))),
    (4, act(None, 'ይስሙ! እዚህ ይቀመጡ።', 'sit', 'elder', ['stand', 'come', 'water'], 'Listen: sit down.', "Écoute : assieds-toi.")),
    (8, m(None, 'Who is the clever one in many Amharic tales?', 'Qui est le malin de beaucoup de contes amhariques ?', 'ቀበሮ',
          ['ቀበሮ', 'ጅብ', 'ላም', 'ፍየል'])),
    (12, m(None, 'Who is greedy and foolish in the tales?', 'Qui est gourmand et sot dans les contes ?', 'ጅብ', ['ጅብ', 'ቀበሮ', 'ዮናስ', 'ሜሮን'])),
    (16, m(None, '"ተረት" has a second meaning. Which one?', '« ተረት » a un deuxième sens. Lequel ?', 'A proverb',
           ['A proverb', 'A drum', 'A market', 'A cooking pot'], ['Un proverbe', 'Un tambour', 'Un marché', 'Une marmite'],
           ex='Stage 2\'s ጅብ ከሄደ ውሻ ጮኸ is a ተረት too.', exf="Le ጅብ ከሄደ ውሻ ጮኸ de l'étape 2 est aussi un ተረት.")),
])

A = 'am-k7c2-'
C2 = topic(A, [
    ('እርሻ', 'Field, farm', 'Champ, ferme', None, None),
    ('ገብስ', 'Barley', 'Orge', None, None),
    ('ስሩ', 'Its root, the root', 'Sa racine, la racine', '"ሥር" = root, and also "under": a root is what is under.', "« ሥር » = racine, et aussi « sous » : la racine, c'est ce qui est dessous."),
    ('ቅጠል', 'Leaf', 'Feuille', None, None),
    ('ዘራ', 'Sow, he sowed', 'Semer, il a semé', None, None),
    ('ኦቾሎኒ', 'Groundnuts', 'Arachides', None, None),
], [
    (1, m(None, 'The fox and the hyena farm one field together. What is a field?', 'Le renard et l\'hyène cultivent un champ ensemble. Comment dit-on champ ?', 'እርሻ',
          ['እርሻ', 'ገበያ', 'ግቢ', 'ድስት'])),
    (5, m(None, 'The fox lets the hyena choose. Greedy ጅብ shouts "ላዩን እፈልጋለሁ!" What does he take?', 'Le renard laisse choisir l\'hyène. Le gourmand ጅብ crie « ላዩን እፈልጋለሁ ! » Que prend-il ?', 'The tops of the plants',
          ['The tops of the plants', 'The roots', 'Nothing', 'The whole field'], ['Le dessus des plantes', 'Les racines', 'Rien', 'Tout le champ'],
          talk=talk('elder', 'ላዩን እፈልጋለሁ!', False))),
    (9, m(None, 'So the fox sows ኦቾሎኒ. Where do groundnuts grow?', 'Alors le renard sème des ኦቾሎኒ. Où poussent les arachides ?', 'Under the ground',
          ['Under the ground', 'On the top', 'In the river', 'In the market'], ['Sous la terre', 'En haut', 'Dans la rivière', 'Au marché'],
          ex='The hyena gets only leaves (ቅጠል); the fox digs up the groundnuts.', exf="L'hyène n'a que les feuilles (ቅጠል) ; le renard déterre les arachides.")),
    (13, m(None, 'Next year the hyena shouts "ስሩን እፈልጋለሁ!" (the roots). The fox sows ገብስ. Where is the barley grain?', "L'année suivante l'hyène crie « ስሩን እፈልጋለሁ ! » (les racines). Le renard sème de l'ገብስ. Où est le grain d'orge ?", 'On the top',
           ['On the top', 'In the roots', 'Under the ground', 'In the pot'], ['En haut', 'Dans les racines', 'Sous la terre', 'Dans la marmite'])),
    (17, m(None, 'The fox puts the seeds into the ground. Which word?', 'Le renard met les graines dans la terre. Quel mot ?', 'ዘራ', ['ዘራ', 'ጨፈረ', 'ዘፈነ', 'በላ'])),
])

A = 'am-k7c3-'
C3 = topic(A, [
    ('ሆዳም', 'Greedy, glutton', 'Glouton', None, None),
    ('ብልጥ', 'Clever, smart', 'Malin', None, None),
    ('ጥበብ', 'Wisdom', 'Sagesse', None, None),
    ('ጥበበኛ', 'Wise person', 'Sage', None, None),
    ('ነገር', 'Thing, matter', 'Chose, affaire', None, None),
    ('ቅጠሉን', 'The leaves (object)', 'Les feuilles (objet)', None, None),
], [
    (1, m(None, 'Two years, and the hyena gets only leaves, then only roots. Why did he lose?', "Deux ans, et l'hyène n'a que des feuilles, puis que des racines. Pourquoi a-t-elle perdu ?", 'He was greedy',
          ['He was greedy', 'He was clever', 'He was ill', 'He was late'], ['Elle était gourmande', 'Elle était maligne', 'Elle était malade', 'Elle était en retard'],
          ex='"ሆዳም" = greedy: he wanted the best part before he knew what would grow.', exf="« ሆዳም » = gourmand : il voulait la meilleure part avant de savoir ce qui pousserait.")),
    (5, m(None, 'Who is ብልጥ (clever) in this tale?', 'Qui est ብልጥ (malin) dans ce conte ?', 'ቀበሮ', ['ቀበሮ', 'ጅብ', 'ላም', 'ዶሮ'])),
    (9, m(None, 'Gash Tesfaye: "ጅቡ ሆዳም ነው!" What does he say?', 'Gash Tesfaye : « ጅቡ ሆዳም ነው ! » Que dit-il ?', 'The hyena is a glutton!',
          ['The hyena is a glutton!', 'The hyena is wise!', 'The fox is greedy!', 'The field is big!'], ["L'hyène est un glouton !", "L'hyène est sage !", 'Le renard est gourmand !', 'Le champ est grand !'],
          talk=talk('elder', 'ጅቡ ሆዳም ነው!', False))),
    (13, m(None, 'A wise person is a …?', 'Une personne sage est un … ?', 'ጥበበኛ', ['ጥበበኛ', 'ሆዳም', 'መንታ', 'ሕፃን'],
           ex='The tale is told against greed: think first, like the fox.', exf="On raconte ce conte contre la gourmandise : réfléchis d'abord, comme le renard.")),
    (17, ty(None, 'Say "wisdom".', 'Dis « sagesse ».', 'ጥበብ')),
])

A = 'am-k7c4-'
C4 = topic(A, [
    ('ተረቴን መልሱ', 'Give back my tale', 'Rendez-moi mon conte', 'The traditional end: "ተረቴን መልሱ፣ አፌን በዳቦ አብሱ" = give back my tale, wipe my mouth with bread.', "La fin traditionnelle : « ተረቴን መልሱ፣ አፌን በዳቦ አብሱ » = rendez-moi mon conte, essuyez ma bouche avec du pain."),
    ('አፌን በዳቦ አብሱ', 'Wipe my mouth with bread', 'Essuyez ma bouche avec du pain', None, None),
    ('ተረት ይንገሩኝ', 'Tell me a tale', 'Racontez-moi un conte', None, None),
    ('ታሪክ', 'Story, history', 'Histoire', None, None),
    ('ሌሊት', 'Night', 'Nuit', None, None),
    ('አለቀ', 'It is finished', "C'est fini", None, None),
], [
    (1, m(None, 'Gash Tesfaye ends: "ተረቴን መልሱ፣ አፌን በዳቦ አብሱ!" What does it mean?', 'Gash Tesfaye finit : « ተረቴን መልሱ፣ አፌን በዳቦ አብሱ ! » Que veut dire ?', 'The tale is over: give it back, wipe my mouth with bread',
          ['The tale is over: give it back, wipe my mouth with bread', 'Tell another one', 'Go to sleep', 'Come and eat'], ['Le conte est fini : rendez-le, essuyez ma bouche avec du pain', 'Raconte-en un autre', 'Va dormir', 'Viens manger'],
          talk=talk('elder', 'ተረቴን መልሱ፣ አፌን በዳቦ አብሱ!', True))),
    (5, m(None, 'Meron pulls your arm: "ተረት ይንገሩኝ!" What does she want?', 'Meron te tire le bras : « ተረት ይንገሩኝ ! » Que veut-elle ?', 'A tale from you',
          ['A tale from you', 'Food', 'Money', 'Her bag'], ['Un conte de toi', 'De la nourriture', "De l'argent", 'Son sac'])),
    (9, m(None, 'When are tales told at home?', 'Quand raconte-t-on les contes à la maison ?', 'ሌሊት', ['ሌሊት', 'ጠዋት', 'ምሳ', 'ሰኞ'],
          ex='Tales are told at night (ሌሊት), after the evening meal, around the fire.', exf="On raconte les contes la nuit (ሌሊት), après le repas du soir, autour du feu.")),
    (13, act(None, 'ተራዎ ነው! እዚህ ይቀመጡ።', 'sit', 'elder', ['stand', 'come', 'water'], 'Your turn ("ተራዎ ነው") now: sit and tell it.', "À ton tour (« ተራዎ ነው ») : assieds-toi et raconte.")),
    (17, ty(None, 'Say "tell me a tale".', 'Dis « racontez-moi un conte ».', 'ተረት ይንገሩኝ')),
])

C5 = revision('am-k7c5-', [C1, C2, C3, C4])

C6 = day('am-k7c6-', [
    (1, m(None, 'Night by the fire. Gash Tesfaye: "ተረት ተረት!" You answer:', 'La nuit près du feu. Gash Tesfaye : « ተረት ተረት ! » Tu réponds :', 'የመሠረት!',
          ['የመሠረት!', 'እንኳን አደረሳችሁ!', 'ደህና እደሩ!', 'እንብላ!'])),
    (4, act(None, 'ይስሙ! እዚህ ይቀመጡ።', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit and listen.', "Assieds-toi et écoute.")),
    (7, m(None, 'In the tale, who takes the tops of the plants?', 'Dans le conte, qui prend le dessus des plantes ?', 'ጅብ', ['ጅብ', 'ቀበሮ', 'ጋሽ ተስፋዬ', 'ዳዊት'])),
    (10, m(None, 'What does the fox sow the first year?', 'Que sème le renard la première année ?', 'ኦቾሎኒ', ['ኦቾሎኒ', 'ገብስ', 'ጤፍ', 'ሩዝ'])),
    (13, cook(None, 'ጠምቶኛል። ውሃ ያምጡ።', 'water', 'ugo', ['wood', 'plate', 'sit'], 'Dawit is thirsty after the tale.', "Dawit a soif après le conte.")),
    (16, m(None, 'Gash Tesfaye: "ተረቴን መልሱ!" You thank him:', 'Gash Tesfaye : « ተረቴን መልሱ ! » Tu le remercies :', 'አመሰግናለሁ፣ ጋሽ', ['አመሰግናለሁ፣ ጋሽ', 'የመሠረት', 'ወራጅ አለ', 'ርቦኛል'])),
], [C1, C2, C3, C4])

C7 = boss('am-k7c7-',
          m(None, 'The tale test. Who tricked the greedy hyena?', "L'épreuve des contes. Qui a eu l'hyène gourmande ?", 'ቀበሮ',
            ['ቀበሮ', 'ጅብ', 'ላም', 'ጋሽ ተስፋዬ'], talk=talk('elder', 'ጥበበኛው ማን ነው?', False)),
          m(None, 'Gash Tesfaye: "ተረቱን ያውቃሉ!" What does he say?', 'Gash Tesfaye : « ተረቱን ያውቃሉ ! » Que dit-il ?', 'You know the tale!',
            ['You know the tale!', 'You are a hyena!', 'You are a drummer!', 'You are a cook!'], ['Vous connaissez le conte !', 'Vous êtes une hyène !', 'Vous êtes un tambourineur !', 'Vous êtes un cuisinier !'],
            talk=talk('elder', 'ተረቱን ያውቃሉ!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('am-k7c-1', 'ተረት ተረት! A tale at night', 'ተረት ተረት ! Un conte le soir', C1),
      ('am-k7c-2', 'ቀበሮ እና ጅብ: the fox and the hyena', "ቀበሮ et ጅብ : le renard et l'hyène", C2),
      ('am-k7c-3', 'ሆዳም: the moral', 'ሆዳም : la morale', C3),
      ('am-k7c-4', 'ተረቴን መልሱ: closing and telling your own', 'ተረቴን መልሱ : finir et raconter le tien', C4),
      ('am-k7c-5', 'Revision: the tales chest', 'Révision : le coffre des contes', C5),
      ('am-k7c-6', 'Tales by the fire', 'Contes près du feu', C6),
      ('am-k7c-7', 'The tale test', "L'épreuve des contes", C7)]

if __name__ == '__main__':
    lk.write(START, END, 7, {1: S1, 2: S2, 3: S3})
