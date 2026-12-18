"""Mooré stage 7, Kibsa (the feast after the harvest): 3 sections x 7 lessons (12/17, notes/moore-plan.md).
Mirrors IGBO / SOMALI stage 7 slot for slot:
  1 The feast (kibsa / tigri, Tibo's bendre + the warba dance, wishes: "Wẽnd na kõ-d vẽer ne laafɩ" -> "Amina", the feast
    food; final title Moor bãngda = a scholar of Mooré)
  2 Mossi names (names that are sentences built on Wẽnde, God: Pegdwende "praise God" from "Mam pẽgda Wẽnnaam",
    Wẽndyam "God's wisdom", Wẽndkũuni "God's gift"; Talato = born on a Tuesday; twins = kinkirsi, a word that also means
    the little bush spirits; zu-lukri, the naming of a new baby)
  3 Soalma: folk tales (solme = tell a tale; "M baaba solemdame tɩ m zĩ n kelgdẽ"; the hare (soaamba) and the hyena
    (katre) farm one field: the greedy hyena takes the tops, the hare plants groundnuts; next year he takes the roots, the
    hare plants millet. The hare-tricks-hyena tale is told in many forms across West Africa.)
Words: SIL Mooré dictionary (kibsa, tigri, warba, yɩɩlle, nug-poaka, "Amina!" as the answer to a good wish, pẽge, yam,
kũuni, kinkirga, zu-lukri, bi-pɛɛlga, pʋde yʋʋre, solemde, solme, katre, soaamba, yã-beedo, yam-soaba, pʋʋgo, ki,
yẽgende, bãngda, moore), notes/moore-dictionary-check.md.
Run AFTER moore_stage6.py:  python art/lessons/moore_stage7.py      Every line needs native review."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


lk, l3, l4, l6 = load('lk', 'moore_kit.py'), load('l3', 'moore_stage3.py'), load('l4', 'moore_stage4.py'), load('l6', 'moore_stage6.py')
m, ty, talk, act, WHO = lk.m, lk.ty, lk.talk, lk.act, lk.WHO
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
cook, cloth, plates, kput = l3.cook, l4.cloth, l6.plates, l6.kput
START, END = '  // >>> stage-7 (art/lessons/moore_stage7.py)', '  // <<< stage-7'

# ══ Section 1: the feast ══
A = 'mo-k7a1-'
A1 = topic(A, [
    ('Kibsa', 'Feast, celebration', 'Fête', '"Kibsa" = a feast: after the millet harvest the whole town celebrates.', "« Kibsa » = une fête : après la récolte du mil, toute la ville fait la fête."),
    ('Tigri', 'Ceremony, festival', 'Cérémonie, fête', None, None),
    ('Rũndã yaa kibs', 'Today is a feast day', "Aujourd'hui c'est la fête", 'The dictionary: "Rũndã yaa kibs tɩ nebã sũud taaba" = today is a feast and the people gather.', "Le dictionnaire : « Rũndã yaa kibs tɩ nebã sũud taaba » = aujourd'hui c'est la fête et les gens se rassemblent."),
    ('Kẽ n par', 'Go and dress up', 'Va te faire beau', None, None),
    ('Yʋʋm-vẽkre', 'New Year', 'Nouvel an', None, None),
    ('Nebã', 'The people', 'Les gens', None, None),
], [
    (1, m(None, 'The millet is in the granary. The whole town celebrates the harvest. What is it?', 'Le mil est dans le grenier. Toute la ville fête la récolte. Qu\'est-ce que c\'est ?', 'Kibsa',
          ['Kibsa', 'Raaga', 'Lekolle', 'Logtor yiri'])),
    (4, act(None, 'Ne y waoongo! Zĩnd ka.', 'sit', 'elder', ['stand', 'come', 'water'], 'Yaaba welcomes you to the feast: sit with us.', "Yaaba t'accueille à la fête : assieds-toi avec nous.")),
    (8, m(None, 'Ma: "Kẽ n par n wa yi tɩ d loog kibsã." What does she want?', 'Ma : « Kẽ n par n wa yi tɩ d loog kibsã. » Que veut-elle ?', 'Put on your best clothes for the feast',
          ['Put on your best clothes for the feast', 'Go to sleep', 'Sweep the yard', 'Go to school'], ['Mets tes plus beaux habits pour la fête', 'Va dormir', 'Balaie la cour', "Va à l'école"],
          ex='The dictionary\'s own example: "par" = dress up, "loog kibsã" = go to the feast.', exf="L'exemple du dictionnaire : « par » = se parer, « loog kibsã » = aller à la fête.")),
    (12, m(None, '"Kibsa" means …?', '« Kibsa » veut dire … ?', 'Feast', ['Feast', 'Market', 'Drum', 'Field'], ['Fête', 'Marché', 'Tambour', 'Champ'])),
    (16, act(None, 'Yik! Naabã watame.', 'stand', 'elder', ['sit', 'come', 'dance'], '"Naabã watame" = the chief is coming: stand up.', "« Naabã watame » = le chef arrive : lève-toi.")),
    (19, m(None, 'Many families in Burkina celebrate this feast on the first day of January. Which one?', 'Beaucoup de familles au Burkina fêtent ce jour le premier janvier. Lequel ?', 'Yʋʋm-vẽkre',
           ['Yʋʋm-vẽkre', 'Kibsa', 'Raaga', 'Tẽne'])),
])

A = 'mo-k7a2-'
A2 = topic(A, [
    ('Bendre', 'Calabash drum', 'Tambour-calebasse', '"Bendre" = a drum of skin stretched over a big calabash: the drummers tell the history of the chiefs.', "« Bendre » = un tambour de peau tendue sur une grande calebasse : les tambourinaires racontent l'histoire des chefs."),
    ('Warba', 'Warba dance', 'Danse warba', '"Warba" = the Mossi dance, with bells and an ornamental belt (yãbga).', "« Warba » = la danse des Mossi, avec des grelots et une ceinture ornée (yãbga)."),
    ('Yɩɩlle', 'Song', 'Chant', None, None),
    ('Nug-poaka', 'Clapping', 'Applaudissement', '"Wẽ nug-poaka" = clap your hands.', "« Wẽ nug-poaka » = applaudir."),
    ('A wẽeda bendre', 'He plays the drum', 'Il joue du tambour', 'The dictionary\'s own example.', "L'exemple du dictionnaire."),
    ('Sao', 'Dance', 'Danser', None, None),
], [
    (1, m(None, 'Tibo beats it with his hands: skin over a big calabash. What is it?', 'Tibo le frappe des mains : une peau sur une grande calebasse. Qu\'est-ce que c\'est ?', 'Bendre',
          ['Bendre', 'Warba', 'Rʋko', 'Gũndgu'])),
    (4, act(None, 'Wa n sao!', 'dance', 'obinna', ['sit', 'left', 'right'], '"Wa n sao" = come and dance.', "« Wa n sao » = viens danser.")),
    (8, m(None, '"Yɩɩlle" means …?', '« Yɩɩlle » veut dire … ?', 'Song', ['Song', 'Drum', 'Flag', 'Robe'], ['Chant', 'Tambour', 'Drapeau', 'Robe'])),
    (12, act(None, 'Gõdg rɩtgo, Tibo wẽeda bendre!', 'right', 'obinna', ['sit', 'left', 'dance'], 'Go right, Tibo is playing the drum!', "Va à droite, Tibo joue du tambour !")),
    (16, act(None, 'Wa tɩ d yɩɩle! Zĩnd ka.', 'sit', 'elder', ['stand', 'come', 'water'], '"Wa tɩ d yɩɩle" = let us sing: sit down for the song.', "« Wa tɩ d yɩɩle » = chantons : assieds-toi pour le chant.")),
    (19, ty(None, 'Say "calabash drum".', 'Dis « tambour-calebasse ».', 'Bendre')),
])

A = 'mo-k7a3-'
A3 = topic(A, [
    ('Wẽnd na kõ-d vẽer ne laafɩ', 'May God bring us to next year in health', "Que Dieu nous mène à l'an prochain en bonne santé", 'The feast wish, from the dictionary: "vẽere" = next year.', "Le vœu de fête, du dictionnaire : « vẽere » = l'an prochain."),
    ('Amina', 'Amen (the answer to a wish)', 'Amen (la réponse à un vœu)', 'The dictionary: "Wẽnd na kõ laafɩ." "Amina!"', "Le dictionnaire : « Wẽnd na kõ laafɩ. » « Amina ! »"),
    ('Wẽnd na kõ-d laafɩ', 'May God give us health', 'Que Dieu nous donne la santé', None, None),
    ('Mam pẽgda Wẽnnaam', 'I praise God', 'Je loue Dieu', 'The dictionary\'s own example: "pẽge" = praise, congratulate.', "L'exemple du dictionnaire : « pẽge » = louer, féliciter."),
    ('Pẽgre', 'Praise', 'Louange', None, None),
    ('Fo maana sõama', 'Well done', 'Bravo', None, None),
], [
    (1, m(None, 'Yaaba greets you on the feast day: "Wẽnd na kõ-d vẽer ne laafɩ!" What do you answer?', 'Yaaba te salue le jour de fête : « Wẽnd na kõ-d vẽer ne laafɩ ! » Que réponds-tu ?', 'Amina',
          ['Amina', 'Barka', 'Yaafa', 'Kẽng ne laafɩ'], talk=talk('elder', 'Wẽnd na kõ-d vẽer ne laafɩ!', True, 'Amina!'))),
    (5, act(None, 'Fo maana sõama! Wa ka.', 'come', 'obinna', ['sit', 'left', 'right'], 'Tibo drummed well: come and congratulate him.', "Tibo a bien joué : viens le féliciter.")),
    (9, m(None, 'On the feast morning Rasmata says "Mam pẽgda Wẽnnaam!" What does she do?', 'Le matin de la fête Rasmata dit « Mam pẽgda Wẽnnaam ! » Que fait-elle ?', 'She praises God',
          ['She praises God', 'She asks for money', 'She says goodbye', 'She is sorry'], ['Elle loue Dieu', "Elle demande de l'argent", 'Elle dit au revoir', 'Elle est désolée'])),
    (13, m(None, 'Yaaba: "Wẽnd na kõ-d laafɩ!" What does he wish you?', 'Yaaba : « Wẽnd na kõ-d laafɩ ! » Que te souhaite-t-il ?', 'Health',
           ['Health', 'Money', 'A drum', 'Food'], ['La santé', "De l'argent", 'Un tambour', 'De la nourriture'])),
    (17, ty(None, 'Answer a good wish.', 'Réponds à un bon vœu.', 'Amina')),
])

A = 'mo-k7a4-'
A4 = topic(A, [
    ('Noag-nemdo', 'Chicken meat', 'Viande de poulet', '"Noaaga" = chicken + "nemdo" = meat: chicken is cooked for every feast.', "« Noaaga » = poulet + « nemdo » = viande : on cuisine du poulet à chaque fête."),
    ('Nemdo', 'Meat', 'Viande', None, None),
    ('Taaba', 'Each other, together', "L'un l'autre, ensemble", None, None),
    ('Tõnd fãa', 'All of us', 'Nous tous', None, None),
    ('Yã-beedo', 'Greed', 'Gourmandise', None, None),
    ('Bũmb fãa', 'Everything', 'Tout', None, None),
], [
    (1, m(None, 'The feast bowl: sagbo with chicken. What is the meat?', 'Le plat de fête : du sagbo avec du poulet. Quelle viande ?', 'Noag-nemdo',
          ['Noag-nemdo', 'Nanguri', 'Bɛnga', 'Zom koom'])),
    (5, kput(None, 'Ning raado bugmã pʋgẽ, tɩ d dʋg nemdã.', 'wood', 'fire', 'woman', [('wood', 'pot'), ('salt', 'fire'), ('plate', 'table')], 'Wood in the fire, to cook the meat.', "Du bois dans le feu, pour cuire la viande.")),
    (9, plates(None, 'Tõnd fãa watame! Wa ne laas a nii.', 8, 'woman', 'Everyone is coming: eight plates ("nii" = eight).', "Tout le monde vient : huit assiettes (« nii » = huit).")),
    (13, cook(None, 'Nemdã bɩɩme. Wa ne.', 'food', 'woman', ['plate', 'wood', 'pepper'], 'Bring the meat.', "Apporte la viande.")),
    (17, cook(None, 'Wa tɩ d rɩ! Tõnd fãa!', 'eat', 'woman', ['sit', 'stand', 'water'], 'The feast: all of us, come and eat!', "Le festin : nous tous, venez manger !")),
])

A5 = revision('mo-k7a5-', [A1, A2, A3, A4])

A6 = day('mo-k7a6-', [
    (1, m(None, 'Kibsa morning. Rasmata greets you. What does she say?', 'Le matin de la Kibsa. Rasmata te salue. Que dit-elle ?', 'Wẽnd na kõ-d vẽer ne laafɩ',
          ['Wẽnd na kõ-d vẽer ne laafɩ', 'Wẽnd na kõ-d yʋ-sõngo', 'Yaas ka', 'Kom n tar-m'], talk=talk('woman', 'Wẽnd na kõ-d vẽer ne laafɩ!', True, 'Amina!'))),
    (4, cloth(None, 'Kõ-m peendã, rũndã yaa kibs!', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], 'The woven cloth for the feast.', "Le pagne tissé pour la fête.")),
    (7, act(None, 'Yik! Naabã watame.', 'stand', 'elder', ['sit', 'come', 'dance'], 'Stand, the chief is coming.', "Lève-toi, le chef arrive.")),
    (10, act(None, 'Wa n sao!', 'dance', 'obinna', ['sit', 'left', 'right'], 'Dance the warba with Tibo.', "Danse le warba avec Tibo.")),
    (13, plates(None, 'Wa ne laas a yoobe.', 6, 'woman', 'Six plates for the feast.', "Six assiettes pour le festin.")),
    (16, m(None, 'Tibo stops drumming. What do you shout?', "Tibo s'arrête de jouer. Que cries-tu ?", 'Fo maana sõama!', ['Fo maana sõama!', 'Yaas n gũ-ma!', 'Kom n tar-m!', 'Pag kʋlengã!'])),
], [A1, A2, A3, A4])

A7 = boss('mo-k7a7-',
          m(None, 'The final test. Yaaba greets you: "Wẽnd na kõ-d vẽer ne laafɩ, m biiga!" The right answer?', "L'épreuve finale. Yaaba te salue : « Wẽnd na kõ-d vẽer ne laafɩ, m biiga ! » La bonne réponse ?", 'Amina',
            ['Amina', 'Wẽnd na kõ-d yʋ-sõngo', 'Yaafa', 'Fo maana sõama'], talk=talk('elder', 'Wẽnd na kõ-d vẽer ne laafɩ, m biiga!', True, 'Amina!')),
          m(None, 'Yaaba stands: "Masã fo yaa moor bãngda!" What are you now?', 'Yaaba se lève : « Masã fo yaa moor bãngda ! » Que es-tu maintenant ?', 'A scholar of Moore',
            ['A scholar of Moore', 'A visitor', 'A trader', 'A drummer'], ['Un savant du mooré', 'Un visiteur', 'Un commerçant', 'Un tambourineur'],
            ex='"Bãngda" = scholar (bãnge = know), "moore" = the Mooré language: the highest title!', exf="« Bãngda » = savant (bãnge = savoir), « moore » = la langue mooré : le plus haut titre !",
            talk=talk('elder', 'Masã fo yaa moor bãngda!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('mo-k7a-1', 'Kibsa: the harvest feast', 'Kibsa : la fête des récoltes', A1),
      ('mo-k7a-2', 'Bendre ne warba: music and dance', 'Bendre et warba : musique et danse', A2),
      ('mo-k7a-3', 'Wẽnd na kõ-d vẽer ne laafɩ: feast wishes', 'Wẽnd na kõ-d vẽer ne laafɩ : les vœux de fête', A3),
      ('mo-k7a-4', 'Noag-nemdo: the feast', 'Noag-nemdo : le festin', A4),
      ('mo-k7a-5', 'Revision: the feast chest', 'Révision : le coffre de la fête', A5),
      ('mo-k7a-6', 'Kibsa day', 'Le jour de la Kibsa', A6),
      ('mo-k7a-7', 'The final test', "L'épreuve finale", A7)]

# ══ Section 2: Mossi names ══
A = 'mo-k7b1-'
B1 = topic(A, [
    ('Yʋʋre', 'Name', 'Nom', '"Yʋʋre" = name. Many Mossi names are whole sentences about God (Wẽnde).', "« Yʋʋre » = nom. Beaucoup de prénoms mossi sont des phrases entières sur Dieu (Wẽnde)."),
    ('Fo yʋʋr la bõe?', 'What is your name?', "Comment tu t'appelles ?", None, None),
    ('Pegdwende', 'Name: praise God', 'Prénom : loue Dieu', 'From "pẽge" = praise + "Wẽnde" = God: "Mam pẽgda Wẽnnaam" = I praise God.', "De « pẽge » = louer + « Wẽnde » = Dieu : « Mam pẽgda Wẽnnaam » = je loue Dieu."),
    ('Wẽndyam', "Name: God's wisdom", 'Prénom : la sagesse de Dieu', '"Yam" = wisdom, cleverness.', "« Yam » = sagesse, intelligence."),
    ('Wẽndkũuni', "Name: God's gift", 'Prénom : le don de Dieu', '"Kũuni" = gift (stage 3).', "« Kũuni » = don (étape 3)."),
    ('Talato', 'Name: born on a Tuesday', 'Prénom : né un mardi', '"Talaato" = Tuesday (stage 5): a child born that day is often called Talato.', "« Talaato » = mardi (étape 5) : un enfant né ce jour-là s'appelle souvent Talato."),
], [
    (1, m(None, 'A baby girl is called Pegdwende. What does her name say?', 'Une petite fille s\'appelle Pegdwende. Que dit son prénom ?', 'Praise God',
          ['Praise God', 'Go home', 'Big market', 'Good night'], ['Loue Dieu', 'Rentre', 'Grand marché', 'Bonne nuit'],
          ex='"Mam pẽgda Wẽnnaam" = I praise God: the parents thank God for the child.', exf="« Mam pẽgda Wẽnnaam » = je loue Dieu : les parents remercient Dieu pour l'enfant.")),
    (4, m(None, 'Wẽndkũuni = Wẽnd + kũuni. What does "kũuni" mean?', 'Wẽndkũuni = Wẽnd + kũuni. Que veut dire « kũuni » ?', 'Gift',
          ['Gift', 'Drum', 'Field', 'Night'], ['Don, cadeau', 'Tambour', 'Champ', 'Nuit'])),
    (8, m(None, 'A new friend asks "Fo yʋʋr la bõe?" What does he want to know?', 'Un nouvel ami demande « Fo yʋʋr la bõe ? » Que veut-il savoir ?', 'Your name',
          ['Your name', 'Your age', 'Your village', 'Your price'], ['Ton nom', 'Ton âge', 'Ton village', 'Ton prix'])),
    (12, m(None, 'A girl was born on a Tuesday. Which name do families often give?', 'Une fille est née un mardi. Quel prénom donne-t-on souvent ?', 'Talato',
           ['Talato', 'Pegdwende', 'Wẽndyam', 'Rasmata'])),
    (16, m(None, 'Wẽndyam, Wẽndkũuni, Pegdwende: all these names carry one word. What does "Wẽnde" mean?', 'Wẽndyam, Wẽndkũuni, Pegdwende : tous portent un mot. Que veut dire « Wẽnde » ?', 'God',
           ['God', 'Name', 'Child', 'Feast'], ['Dieu', 'Nom', 'Enfant', 'Fête'])),
    (19, ty(None, 'Type the word for "name".', 'Écris le mot pour « nom ».', 'Yʋʋre')),
])

A = 'mo-k7b2-'
B2 = topic(A, [
    ('Kinkirga', 'Twin; bush spirit', 'Jumeau ; génie de la brousse', '"Kinkirga" = a twin, and also a little bush spirit: in Mossi belief twins are close to the kinkirsi.', "« Kinkirga » = un jumeau, et aussi un petit génie de la brousse : chez les Mossi, les jumeaux sont proches des kinkirsi."),
    ('Kinkirsi', 'Twins; bush spirits', 'Jumeaux ; génies', None, None),
    ('Kẽema', 'Older sibling', 'Aîné', None, None),
    ('Yao', 'Younger sibling', 'Cadet', None, None),
    ('Bi-pɛɛlga', 'Baby, newborn', 'Bébé, nouveau-né', '"Bi-pɛɛlga" = baby, literally "white child".', "« Bi-pɛɛlga » = bébé, littéralement « enfant blanc »."),
    ('Buudu', 'Family, clan', 'Famille, lignage', None, None),
], [
    (1, m(None, 'Two babies are born together. What is a twin called?', 'Deux bébés naissent ensemble. Comment dit-on jumeau ?', 'Kinkirga',
          ['Kinkirga', 'Kẽema', 'Yao', 'Buudu'])),
    (5, m(None, '"Kinkirga" has a second meaning. Which one?', '« Kinkirga » a un deuxième sens. Lequel ?', 'A little bush spirit',
          ['A little bush spirit', 'A drum', 'A market', 'A cooking pot'], ['Un petit génie de la brousse', 'Un tambour', 'Un marché', 'Une marmite'])),
    (9, m(None, 'Rasmata is 14, Noaga 12. To Rasmata, Noaga is her …?', 'Rasmata a 14 ans, Noaga 12. Pour Rasmata, Noaga est son … ?', 'Yao',
          ['Yao', 'Kẽema', 'Kinkirga', 'Yaaba'], ex='"Yao" = the younger one; "kẽema" = the older one.', exf="« Yao » = le cadet ; « kẽema » = l'aîné.")),
    (13, m(None, 'Noaga talks about Rasmata: she is older. Which word?', 'Noaga parle de Rasmata : elle est plus âgée. Quel mot ?', 'Kẽema', ['Kẽema', 'Yao', 'Bi-pɛɛlga', 'Kinkirsi'])),
    (17, m(None, 'All the people who come from one grandfather of long ago are one …?', "Tous ceux qui descendent d'un même ancêtre forment un … ?", 'Buudu',
           ['Buudu', 'Raaga', 'Pʋʋgo', 'Kibsa'])),
])

A = 'mo-k7b3-'
B3 = topic(A, [
    ('Zu-lukri', 'Naming ceremony', 'Baptême (le nom)', '"Zu-lukri" = the naming of a new baby: the head is shaved and the name is given.', "« Zu-lukri » = le baptême d'un nouveau-né : on rase la tête et on donne le nom."),
    ('Pʋd yʋʋre', 'Give a name', 'Donner un nom', 'The dictionary: "A pʋda a biigã yʋʋr" = he named his child.', "Le dictionnaire : « A pʋda a biigã yʋʋr » = il a nommé son enfant."),
    ('Sãamba', 'Guests', 'Invités', None, None),
    ('Kũuni', 'Gift', 'Cadeau', None, None),
    ('Yʋya', 'Names', 'Noms', None, None),
    ('Lisgu', 'Baptism', 'Baptême', None, None),
], [
    (1, m(None, "The family gathers, the baby's head is shaved and the name is given. What is this called?", "La famille se réunit, on rase la tête du bébé et on donne le nom. Comment ça s'appelle ?", 'Zu-lukri',
          ['Zu-lukri', 'Kibsa', 'Raaga', 'Warba'])),
    (5, m(None, 'The baby is named after Yaaba. Whose name does the baby carry?', 'Le bébé porte le nom de Yaaba. Le nom de qui porte-t-il ?', "Yaaba's",
          ["Yaaba's", "Ma's", "Tibo's", "The teacher's"], ['Celui de Yaaba', 'Celui de Ma', 'Celui de Tibo', "Celui de l'enseignant"])),
    (9, act(None, 'Rɩk gũndgã n wa.', 'basket', 'woman', ['sit', 'water', 'come'], 'Bring the basket of gifts for the new baby.', "Apporte le panier de cadeaux pour le bébé.")),
    (13, m(None, '"Sãamba" are …?', '« Sãamba », ce sont … ?', 'Guests', ['Guests', 'Twins', 'Drums', 'Names'], ['Des invités', 'Des jumeaux', 'Des tambours', 'Des noms'])),
    (17, act(None, 'Kẽ, zĩnd ka.', 'sit', 'elder', ['stand', 'come', 'water'], 'Come in and sit.', "Entre et assieds-toi.")),
])

A = 'mo-k7b4-'
B4 = topic(A, [
    ('M yʋʋr la', 'My name is', "Je m'appelle", None, None),
    ('M ba', 'My father', 'Mon père', None, None),
    ('M ma', 'My mother', 'Ma mère', None, None),
    ('Moaaga', 'A Mossi person', 'Un Mossi', '"Moaaga" = a Mossi, a speaker of Mooré; many Mossi = "Moose".', "« Moaaga » = un Mossi, qui parle mooré ; plusieurs = « Moose »."),
    ('Moore', 'The Moore language', 'La langue mooré', None, None),
    ('Bãngda', 'Scholar, expert', 'Savant', None, None),
], [
    (1, m(None, 'Tibo introduces himself. What does he say first?', "Tibo se présente. Que dit-il d'abord ?", 'M yʋʋr la Tibo',
          ['M yʋʋr la Tibo', 'M ba Tibo', 'Wẽnd na kõ-d laafɩ', 'Fo yʋʋr la bõe?'])),
    (5, m(None, 'Tibo speaks Mooré and his family is Mossi. He is a …?', 'Tibo parle mooré et sa famille est mossi. Il est … ?', 'Moaaga',
          ['Moaaga', 'Bãngda', 'Kinkirga', 'Naaba'])),
    (9, m(None, 'Which word is the language you are learning?', 'Quel mot est la langue que tu apprends ?', 'Moore', ['Moore', 'Moaaga', 'Buudu', 'Yʋʋre'])),
    (13, m(None, 'Which words mean "my mother"?', 'Quels mots veulent dire « ma mère » ?', 'M ma', ['M ma', 'M ba', 'M yao', 'M kẽema'])),
    (17, ty(None, 'Say "my name is".', 'Dis « je m\'appelle ».', 'M yʋʋr la')),
])

B5 = revision('mo-k7b5-', [B1, B2, B3, B4])

B6 = day('mo-k7b6-', [
    (1, m(None, "Rasmata's aunt had two babies at once. What are they?", "La tante de Rasmata a eu deux bébés d'un coup. Que sont-ils ?", 'Kinkirsi',
          ['Kinkirsi', 'Sãamba', 'Yʋya', 'Moose'])),
    (4, act(None, 'Rɩk gũndgã n wa.', 'basket', 'woman', ['sit', 'water', 'come'], 'Bring the basket of gifts.', "Apporte le panier de cadeaux.")),
    (7, act(None, 'Ne y waoongo! Zĩnd ka.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit for the naming.', "Assieds-toi pour le baptême.")),
    (10, m(None, 'Yaaba gives the babies their …?', 'Yaaba donne aux bébés leurs … ?', 'Yʋya', ['Yʋya', 'Ligdi', 'Bendre', 'Kinkirsi'])),
    (13, plates(None, 'Wa ne laas a nu.', 5, 'woman', 'Five plates for the guests.', "Cinq assiettes pour les invités.")),
    (16, m(None, 'A guest asks your name. What do you say?', 'Un invité demande ton nom. Que dis-tu ?', 'M yʋʋr la …', ['M yʋʋr la …', 'Fo yʋʋr la bõe?', 'M ba …', 'Amina'])),
], [B1, B2, B3, B4])

B7 = boss('mo-k7b7-',
          m(None, 'The names test. A baby is called Wẽndkũuni. What does the name say?', "L'épreuve des noms. Un bébé s'appelle Wẽndkũuni. Que dit son prénom ?", "God's gift",
            ["God's gift", 'Praise God', 'Born on a Tuesday', "God's wisdom"], ['Le don de Dieu', 'Loue Dieu', 'Né un mardi', 'La sagesse de Dieu'], talk=talk('elder', 'A yʋʋr la Wẽndkũuni.', False)),
          m(None, 'Yaaba: "Fo mii tõnd yʋya!" What does he say?', 'Yaaba : « Fo mii tõnd yʋya ! » Que dit-il ?', 'You know our names!',
            ['You know our names!', 'You forgot your name!', 'You are a twin!', 'Go home!'], ['Tu connais nos noms !', 'Tu as oublié ton nom !', 'Tu es un jumeau !', 'Rentre !'],
            talk=talk('elder', 'Fo mii tõnd yʋya!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('mo-k7b-1', 'Pegdwende, Wẽndyam: names that speak', 'Pegdwende, Wẽndyam : des noms qui parlent', B1),
      ('mo-k7b-2', 'Kinkirsi: twins and siblings', 'Kinkirsi : jumeaux et frères et sœurs', B2),
      ('mo-k7b-3', 'Zu-lukri: naming a baby', 'Zu-lukri : nommer un bébé', B3),
      ('mo-k7b-4', 'M yʋʋr la: telling your name', "M yʋʋr la : dire son nom", B4),
      ('mo-k7b-5', 'Revision: the names chest', 'Révision : le coffre des noms', B5),
      ('mo-k7b-6', 'A naming day', 'Un baptême', B6),
      ('mo-k7b-7', 'The names test', "L'épreuve des noms", B7)]

# ══ Section 3: soalma, folk tales ══
A = 'mo-k7c1-'
C1 = topic(A, [
    ('Solemde', 'Folk tale, riddle', 'Conte, devinette', '"Solemde" = a folk tale (and a riddle); many tales = "soalma".', "« Solemde » = un conte (et une devinette) ; plusieurs contes = « soalma »."),
    ('Soalma', 'Folk tales', 'Contes', None, None),
    ('Solme', 'Tell a tale', 'Conter', None, None),
    ('Katre', 'Hyena', 'Hyène', '"Katre" = the hyena: greedy and foolish in the tales.', "« Katre » = l'hyène : gourmande et sotte dans les contes."),
    ('Kelge', 'Listen', 'Écouter', None, None),
    ('M baaba solemdame', 'My father tells tales', 'Mon père raconte des contes', None, None),
], [
    (1, m(None, 'At night Yaaba tells a tale. Who is the clever one in Mooré tales?', 'Le soir Yaaba raconte un conte. Qui est le malin des contes mooré ?', 'Soaamba',
          ['Soaamba', 'Katre', 'Naafo', 'Bʋʋga'])),
    (4, act(None, 'Kelg! Zĩnd ka.', 'sit', 'elder', ['stand', 'come', 'water'], 'Listen: sit down.', "Écoute : assieds-toi.")),
    (8, m(None, 'Yaaba says "M na n solme." What will he do?', 'Yaaba dit « M na n solme. » Que va-t-il faire ?', 'Tell a tale',
          ['Tell a tale', 'Go to sleep', 'Play the drum', 'Go to market'], ['Raconter un conte', 'Dormir', 'Jouer du tambour', 'Aller au marché'])),
    (12, m(None, 'Who is greedy and foolish in the tales?', 'Qui est gourmand et sot dans les contes ?', 'Katre', ['Katre', 'Soaamba', 'Yaaba', 'Tibo'])),
    (16, m(None, '"M baaba solemdame tɩ m zĩ n kelgdẽ." What does the child do?', '« M baaba solemdame tɩ m zĩ n kelgdẽ. » Que fait l\'enfant ?', 'Sits and listens',
           ['Sits and listens', 'Runs away', 'Cooks', 'Sleeps'], ["Il s'assoit et écoute", "Il s'enfuit", 'Il cuisine', 'Il dort'],
           ex='The dictionary\'s own example: my father tells tales and I sit and listen.', exf="L'exemple du dictionnaire : mon père raconte des contes et je suis assis et j'écoute.")),
])

A = 'mo-k7c2-'
C2 = topic(A, [
    ('Pʋʋgo', 'Field', 'Champ', None, None),
    ('Ki', 'Millet, grain', 'Mil, céréale', None, None),
    ('Yẽgende', 'Root', 'Racine', None, None),
    ('Ko', 'Farm, cultivate', 'Cultiver', None, None),
    ('Bʋde', 'Sow, plant', 'Semer', None, None),
    ('Mam data zugu', 'I want the top', 'Je veux le dessus', None, None),
], [
    (1, m(None, 'Soaamba and Katre farm one field together. What is a field?', 'Soaamba et Katre cultivent un champ ensemble. Comment dit-on champ ?', 'Pʋʋgo',
          ['Pʋʋgo', 'Raaga', 'Zaka', 'Rʋko'])),
    (5, m(None, 'The hare lets the hyena choose. Greedy Katre shouts "Mam data zugu!" What does he take?', 'Le lièvre laisse choisir l\'hyène. Katre le gourmand crie « Mam data zugu ! » Que prend-il ?', 'The tops of the plants',
          ['The tops of the plants', 'The roots', 'Nothing', 'The whole field'], ['Le dessus des plantes', 'Les racines', 'Rien', 'Tout le champ'],
          talk=talk('elder', 'Mam data zugu!', False))),
    (9, m(None, 'So the hare plants nanguri. Where do groundnuts grow?', 'Alors le lièvre sème des nanguri. Où poussent les arachides ?', 'Under the ground',
          ['Under the ground', 'On the top', 'In the river', 'In the market'], ['Sous la terre', 'En haut', 'Dans la rivière', 'Au marché'],
          ex='The hyena gets only leaves; the hare digs up the groundnuts.', exf="L'hyène n'a que les feuilles ; le lièvre déterre les arachides.")),
    (13, m(None, 'Next year Katre shouts "Mam data yẽgna!" (the roots). The hare plants ki. Where is the millet grain?', "L'année suivante Katre crie « Mam data yẽgna ! » (les racines). Le lièvre sème du ki. Où est le grain de mil ?", 'On the top',
           ['On the top', 'In the roots', 'Under the ground', 'In the pot'], ['En haut', 'Dans les racines', 'Sous la terre', 'Dans la marmite'])),
    (17, m(None, 'The hare puts the seeds into the ground. Which word?', 'Le lièvre met les graines dans la terre. Quel mot ?', 'Bʋde', ['Bʋde', 'Ko', 'Kelge', 'Sao'])),
])

A = 'mo-k7c3-'
C3 = topic(A, [
    ('Yã-beed soaba', 'Greedy person, glutton', 'Glouton', None, None),
    ('Yam', 'Cleverness, wisdom', 'Intelligence, sagesse', None, None),
    ('Yam-soaba', 'Wise person', 'Sage', None, None),
    ('Bũmbu', 'Thing', 'Chose', None, None),
    ('Yẽgna', 'Roots', 'Racines', None, None),
    ('Katem', 'Gluttony', 'Gloutonnerie', None, None),
], [
    (1, m(None, 'Two years, and the hyena gets only leaves, then only roots. What made him lose?', "Deux ans, et l'hyène n'a que des feuilles, puis que des racines. Qu'est-ce qui l'a fait perdre ?", 'Yã-beedo',
          ['Yã-beedo', 'Yam', 'Laafɩ', 'Barka'], ex='"Yã-beedo" = greed: he wanted the best part before he knew what grew.', exf="« Yã-beedo » = la gourmandise : il voulait la meilleure part avant de savoir ce qui pousserait.")),
    (5, m(None, 'Who has yam (cleverness) in this tale?', 'Qui a du yam (de l\'intelligence) dans ce conte ?', 'Soaamba', ['Soaamba', 'Katre', 'Naafo', 'Noaaga'])),
    (9, m(None, 'Yaaba: "Katre yaa yã-beed soaba!" What does he say?', 'Yaaba : « Katre yaa yã-beed soaba ! » Que dit-il ?', 'The hyena is a glutton!',
          ['The hyena is a glutton!', 'The hyena is wise!', 'The hare is greedy!', 'The field is big!'], ["L'hyène est un glouton !", "L'hyène est sage !", 'Le lièvre est gourmand !', 'Le champ est grand !'],
          talk=talk('elder', 'Katre yaa yã-beed soaba!', False))),
    (13, m(None, 'A wise person is a …?', 'Une personne sage est un … ?', 'Yam-soaba', ['Yam-soaba', 'Yã-beed soaba', 'Kinkirga', 'Bi-pɛɛlga'],
           ex='The Mossi tell this tale against greed: think first, like the hare.', exf="Les Mossi racontent ce conte contre la gourmandise : réfléchis d'abord, comme le lièvre.")),
    (17, ty(None, 'Say "cleverness".', 'Dis « intelligence ».', 'Yam')),
])

A = 'mo-k7c4-'
C4 = topic(A, [
    ('Solemdã saame', 'The tale is finished', 'Le conte est fini', '"Saame" = is finished: the dictionary has "goamã saame" = the talk is over.', "« Saame » = est fini : le dictionnaire a « goamã saame » = la discussion est terminée."),
    ('Solm-m solemde', 'Tell me a tale', 'Raconte-moi un conte', None, None),
    ('Wa tɩ d solme', "Let's tell tales", 'Racontons des contes', None, None),
    ('Fo solemdã', 'Your tale', 'Ton conte', None, None),
    ('Kelgdẽ', 'Listening', "En train d'écouter", None, None),
    ('M na n solme', 'I will tell a tale', 'Je vais raconter un conte', None, None),
], [
    (1, m(None, 'Yaaba ends: "Solemdã saame!" What does it mean?', 'Yaaba finit : « Solemdã saame ! » Que veut dire ?', 'The tale is finished',
          ['The tale is finished', 'Tell another one', 'Go to sleep', 'Come and eat'], ['Le conte est fini', 'Raconte-en un autre', 'Va dormir', 'Viens manger'],
          talk=talk('elder', 'Solemdã saame!', True))),
    (5, m(None, 'Rasmata pulls your arm: "Solm-m solemde!" What does she want?', 'Rasmata te tire le bras : « Solm-m solemde ! » Que veut-elle ?', 'A tale from you',
          ['A tale from you', 'Food', 'Money', 'Her bag'], ['Un conte de toi', 'De la nourriture', "De l'argent", 'Son sac'])),
    (9, m(None, 'When are tales told in the yard?', 'Quand raconte-t-on les contes dans la cour ?', 'Yʋngo', ['Yʋngo', 'Yibeoogo', 'Wĩndga', 'Tẽne'],
          ex='Tales are told at night (yʋngo), after the evening meal.', exf="On raconte les contes la nuit (yʋngo), après le repas du soir.")),
    (13, act(None, 'Fo solemdã! Zĩnd ka.', 'sit', 'elder', ['stand', 'come', 'water'], 'Your tale now: sit and tell it.', "Ton conte maintenant : assieds-toi et raconte.")),
    (17, ty(None, "Say \"let's tell tales\".", 'Dis « racontons des contes ».', 'Wa tɩ d solme')),
])

C5 = revision('mo-k7c5-', [C1, C2, C3, C4])

C6 = day('mo-k7c6-', [
    (1, m(None, 'Night in the yard. Yaaba: "Wa tɩ d solme!" What will you do?', 'La nuit dans la cour. Yaaba : « Wa tɩ d solme ! » Que allez-vous faire ?', 'Tell tales',
          ['Tell tales', 'Go to market', 'Cook', 'Sweep'], ['Raconter des contes', 'Aller au marché', 'Cuisiner', 'Balayer'])),
    (4, act(None, 'Kelg! Zĩnd ka.', 'sit', 'elder', ['stand', 'come', 'water'], 'Sit and listen.', "Assieds-toi et écoute.")),
    (7, m(None, 'In the tale, who takes the tops of the plants?', 'Dans le conte, qui prend le dessus des plantes ?', 'Katre', ['Katre', 'Soaamba', 'Yaaba', 'Noaga'])),
    (10, m(None, 'What does the hare plant the first year?', 'Que sème le lièvre la première année ?', 'Nanguri', ['Nanguri', 'Ki', 'Bɛnga', 'Alkam'])),
    (13, cook(None, 'Ko-yũud n tar-m. Wa ne koom.', 'water', 'ugo', ['wood', 'plate', 'sit'], 'Noaga is thirsty after the tale.', "Noaga a soif après le conte.")),
    (16, m(None, 'Yaaba: "Solemdã saame!" You thank him:', 'Yaaba : « Solemdã saame ! » Tu le remercies :', 'Barka, Yaaba', ['Barka, Yaaba', 'Amina', 'Yaas ka', 'Kom n tar-m'])),
], [C1, C2, C3, C4])

C7 = boss('mo-k7c7-',
          m(None, 'The tale test. Who tricked the greedy hyena?', "L'épreuve des contes. Qui a eu l'hyène gourmande ?", 'Soaamba',
            ['Soaamba', 'Katre', 'Naafo', 'Yaaba'], talk=talk('elder', 'Ãnda n yɩɩ yam-soaba?', False)),
          m(None, 'Yaaba: "Fo mii solemdã!" What does he say?', 'Yaaba : « Fo mii solemdã ! » Que dit-il ?', 'You know the tale!',
            ['You know the tale!', 'You are a hyena!', 'You are a drummer!', 'You are a cook!'], ['Tu connais le conte !', 'Tu es une hyène !', 'Tu es un tambourineur !', 'Tu es un cuisinier !'],
            talk=talk('elder', 'Fo mii solemdã!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('mo-k7c-1', 'Solemde: a tale at night', 'Solemde : un conte le soir', C1),
      ('mo-k7c-2', 'Soaamba ne Katre: the hare and the hyena', "Soaamba et Katre : le lièvre et l'hyène", C2),
      ('mo-k7c-3', 'Yã-beedo: the moral', 'Yã-beedo : la morale', C3),
      ('mo-k7c-4', 'Solemdã saame: closing and telling your own', 'Solemdã saame : finir et raconter le tien', C4),
      ('mo-k7c-5', 'Revision: the tales chest', 'Révision : le coffre des contes', C5),
      ('mo-k7c-6', 'Tales in the yard', 'Contes dans la cour', C6),
      ('mo-k7c-7', 'The tale test', "L'épreuve des contes", C7)]

if __name__ == '__main__':
    lk.write(START, END, 7, {1: S1, 2: S2, 3: S3})
