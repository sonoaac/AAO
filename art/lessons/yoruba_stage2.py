"""Yoruba stage 2, Ààfin Ọba (the king's palace): 3 sections x 7 lessons (12/11, notes/yoruba-plan.md).
  1 At the palace (welcome, please / thank you, sorry, Kúnlé's drum, the kola nut, the elders' meeting)
  2 Questions and answers (ta ni / kí ni, ibo, ìgbà wo / mélòó, kí ló dé / nítorí pé)
  3 Òwe: proverbs (Òwe lẹṣin ọ̀rọ̀, Àgbájọ ọwọ́, Ìwà lẹ̀wà + Sùúrù ni baba ìwà, clean hands)
Scenes: the palace veranda (act, scene 'obi'), the crossroads (road), yam counting on the veranda (count).
Re-run AFTER yoruba_stage1.py:  python art/lessons/yoruba_stage2.py   (sources: art/YORUBA_RESEARCH.md; native review)"""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('yk', Path(__file__).resolve().parent / 'yoruba_kit.py')
yk = importlib.util.module_from_spec(spec); spec.loader.exec_module(yk)
m, ty, talk, road, act = yk.m, yk.ty, yk.talk, yk.road, yk.act
topic, day, revision, boss = yk.topic, yk.day, yk.revision, yk.boss
START, END = '  // >>> stage-2 (art/lessons/yoruba_stage2.py)', '  // <<< stage-2'


def count(i, line, n, npc, ex, exf):
    """`npc` asks for n yams on the palace veranda; the learner hands them over one by one, then gives."""
    lo = max(1, min(n - 1, 7))
    opts = [str(k) for k in range(lo, lo + 4)]
    who = yk.WHO[npc]
    return m(i, f'{who} asks: "{line}" Give the right number.', f'{who} demande : « {line} » Donne le bon nombre.',
             str(n), opts, opts, str(n), ex, exf, act={'scene': 'obi', 'line': line, 'npc': npc, 'count': 'yam'})


# ══ Section 1: at the palace ════════════════════════════════════════════════════════════════════════════════════
A = 'yo-k2a1-'
A1 = topic(A, [
    ('Ààfin', 'Palace', 'Palais', None, None),
    ('Ọba', 'King', 'Roi', None, None),
    ('Ẹ wọlé', 'Come in', 'Entrez', '"Ẹ wọlé" = come in (polite): wọlé = enter.', "« Ẹ wọlé » = entrez (poli) : wọlé = entrer."),
    ('Ẹ jókòó', 'Sit down (polite)', 'Asseyez-vous', None, None),
    ('Àlejò', 'Guest, visitor', 'Invité, visiteur', None, None),
    ('Ẹ kú àbọ̀', 'Welcome', 'Bienvenue', None, None),
    ('Ẹ ṣé', 'Thank you (polite)', 'Merci (poli)', None, None),
], [
    (1, m(None, 'Bísí meets you at the palace gate. What does she say?', "Bísí t'accueille à la porte du palais. Que dit-elle ?",
          'Welcome to the palace', ['Welcome to the palace', 'Goodbye, my friend', 'Where is the market?', 'Sit down'],
          ['Bienvenue au palais', 'Au revoir, mon ami', 'Où est le marché ?', 'Assieds-toi'],
          ex='"Ẹ kú àbọ̀ sí Ààfin" = welcome to the palace: sí = to. The Ààfin is where the Ọba (king) lives and the chiefs meet.',
          exf="« Ẹ kú àbọ̀ sí Ààfin » = bienvenue au palais : sí = à. L'Ààfin est la maison de l'Ọba (le roi), où se réunissent les chefs.",
          talk=talk('woman', 'Ẹ kú àbọ̀ sí Ààfin!', True, 'Ẹ ṣé!'))),
    (4, act(None, 'Ẹ wọlé. Jókòó.', 'sit', 'woman', ['stand', 'come', 'water'], 'Bísí lets you in and asks you to sit.',
            "Bísí te fait entrer et te demande de t'asseoir.")),
    (8, m(None, 'Who lives in the Ààfin?', "Qui habite l'Ààfin ?", 'The king', ['The king', 'The market women', 'The school teacher', 'Nobody'],
          ["L'Ọba, le roi", 'Les commerçantes', "L'instituteur", 'Personne'])),
    (11, m(None, 'The chief welcomes you, his guest. What do you answer?', 'Le chef accueille son invité. Que réponds-tu ?', 'Ẹ ṣé, sà',
           ['Ẹ ṣé, sà', 'O ṣé', 'Káàbọ̀', 'Ó dàárọ̀'], ex='To the chief: polite "Ẹ ṣé" + "sà" (sir).', exf="Au chef : « Ẹ ṣé » poli + « sà » (monsieur).",
           talk=talk('elder', 'Ẹ kú àbọ̀, àlejò mi!', True, 'Ó dáa!'))),
    (14, act(None, 'Wá síbí, ọmọ mi.', 'come', 'elder', ['sit', 'stand', 'kola'], 'The chief calls you to him.', "Le chef t'appelle.", seated=True)),
    (17, act(None, 'Ẹ jọ̀ọ́, gbé omi wá fún àlejò.', 'water', 'elder', ['sit', 'come', 'kola'],
             'Water for the guest: the first thing a Yoruba host offers.', "De l'eau pour l'invité : la première chose qu'on offre.")),
])

A = 'yo-k2a2-'
A2 = topic(A, [
    ('Ẹ jọ̀ọ́', 'Please (polite)', "S'il vous plaît", None, None),
    ('Ẹ ṣé púpọ̀', 'Thank you very much', 'Merci beaucoup', '"Púpọ̀" = much, a lot.', "« Púpọ̀ » = beaucoup."),
    ('Kò tọ́pẹ́', "You're welcome", 'De rien', '"Kò tọ́pẹ́" = it is not worth thanks: the answer to Ẹ ṣé.', "« Kò tọ́pẹ́ » = ça ne vaut pas un merci : la réponse à Ẹ ṣé."),
    ('Fún mi', 'Give me', 'Donne-moi', None, None),
    ('Gbà', 'Take it', 'Prends', None, None),
    ('Iṣu', 'Yam', 'Igname', None, None),
    ('Omi', 'Water', 'Eau', None, None),
], [
    (2, act(None, 'Ẹ jọ̀ọ́, gbé omi wá.', 'water', 'ugo', ['kola', 'giveyam', 'sit'], '"Gbé omi wá" = bring water.', "« Gbé omi wá » = apporte de l'eau.")),
    (5, act(None, 'Jọ̀ọ́, gbé iṣu wá.', 'giveyam', 'ugo', ['water', 'yam', 'dance'], '"Iṣu" = yam. Gbé ... wá = bring.', "« Iṣu » = igname. Gbé ... wá = apporter.")),
    (8, m(None, 'Túndé thanks you: "Ẹ ṣé púpọ̀!" What do you answer?', 'Túndé te remercie : « Ẹ ṣé púpọ̀ ! » Que réponds-tu ?', 'Kò tọ́pẹ́',
          ['Kò tọ́pẹ́', 'Má bínú', 'Ó dàbọ̀', 'Ẹ jọ̀ọ́'], talk=talk('ugo', 'Ẹ ṣé púpọ̀!', True, 'Ó dáa!'))),
    (11, act(None, 'Gbà iṣu yìí.', 'yam', 'ugo', ['giveyam', 'water', 'basket'], '"Gbà" = take (it is offered to you). "Yìí" = this.',
             "« Gbà » = prends (on te l'offre). « Yìí » = ce, cette.", held=['yam'])),
    (14, m(None, 'Which word makes a request polite?', 'Quel mot rend une demande polie ?', 'Ẹ jọ̀ọ́', ['Ẹ jọ̀ọ́', 'Má bínú', 'Rárá', 'Bẹ́ẹ̀ ni'])),
    (18, ty(None, 'Answer the chief\'s "Ẹ ṣé": you are welcome.', "Réponds au « Ẹ ṣé » du chef : de rien.", 'Kò tọ́pẹ́',
            talk=talk('elder', 'Ẹ ṣé, ọmọ mi.', False, 'Ó dáa!'))),
])

A = 'yo-k2a3-'
A3 = topic(A, [
    ('Ẹ má bínú', 'Sorry (polite)', 'Pardon (poli)', None, None),
    ('Pẹ̀lẹ́', 'Sorry (for your trouble)', 'Désolé (pour toi)', '"Pẹ̀lẹ́" = sorry when something happened to someone: a fall, a long day. It is not "I did wrong".',
     "« Pẹ̀lẹ́ » = désolé pour ce qui t'arrive : une chute, une longue journée. Ce n'est pas « j'ai eu tort »."),
    ('Kò burú', "It's all right", "Ce n'est rien", '"Kò burú" = it is not bad.', "« Kò burú » = ce n'est pas grave."),
    ('Ṣubú', 'Fall', 'Tomber', None, None),
    ('Apẹ̀rẹ̀', 'Basket', 'Panier', None, None),
    ('Ẹsẹ̀', 'Foot, leg', 'Pied, jambe', None, None),
    ('Ọsàn', 'Orange', 'Orange', None, None),
], [
    (1, m(None, 'Bísí trips and her basket falls. What do you say to her?', 'Bísí trébuche et son panier tombe. Que lui dis-tu ?', 'Pẹ̀lẹ́',
          ['Pẹ̀lẹ́', 'Ẹ ṣé', 'Káàbọ̀', 'Ó dàárọ̀'], ex='Pẹ̀lẹ́ = sorry (for what happened to you).', exf="Pẹ̀lẹ́ = désolé (pour ce qui t'arrive).",
          talk=talk('woman', 'Apẹ̀rẹ̀ mi ṣubú!', False, 'Ẹ ṣé!'))),
    (4, act(None, 'Jọ̀ọ́, gbé apẹ̀rẹ̀ mi.', 'basket', 'woman', ['sit', 'water', 'kola'], 'Help her: pick up the basket.', "Aide-la : ramasse le panier.")),
    (8, m(None, 'You step on the chief\'s foot. What do you say?', 'Tu marches sur le pied du chef. Que dis-tu ?', 'Ẹ má bínú, sà',
          ['Ẹ má bínú, sà', 'Pẹ̀lẹ́', 'O ṣé', 'Kò tọ́pẹ́'],
          ex='It was YOUR fault: "Ẹ má bínú" (don\'t be angry). "Pẹ̀lẹ́" is for someone else\'s trouble.',
          exf="C'est TA faute : « Ẹ má bínú » (ne vous fâchez pas). « Pẹ̀lẹ́ » est pour le malheur des autres.")),
    (11, m(None, 'The chief smiles and answers. What does he mean?', 'Le chef sourit et répond. Que veut-il dire ?', "It's all right",
           ["It's all right", 'Go away', 'Thank you', 'Come here'], ["Ce n'est rien", "Va-t'en", 'Merci', 'Viens ici'],
           talk=talk('elder', 'Kò burú, ọmọ mi.', False, 'Ó dáa!'))),
    (15, m(None, 'Túndé comes back tired from the farm. What do you tell him?', 'Túndé rentre fatigué de la ferme. Que lui dis-tu ?', 'Pẹ̀lẹ́ o!',
           ['Pẹ̀lẹ́ o!', 'Ẹ má bínú!', 'Kò tọ́pẹ́!', 'Ó dàbọ̀!'], talk=talk('ugo', 'Mo dé. Ó rẹ̀ mí!', False, 'Ẹ ṣé!'),
           ex='"Ó rẹ̀ mí" = I am tired. Pẹ̀lẹ́ o = sorry, take it easy.', exf="« Ó rẹ̀ mí » = je suis fatigué. Pẹ̀lẹ́ o = courage, repose-toi.")),
])

A = 'yo-k2a4-'
A4 = topic(A, [
    ('Ìlù', 'Drum', 'Tambour', None, None),
    ('Jó', 'Dance', 'Danser', None, None),
    ('Lu ìlù', 'Beat the drum', 'Battre le tambour', None, None),
    ('Apá ọ̀tún', 'Right side', 'Côté droit', None, None),
    ('Apá òsì', 'Left side', 'Côté gauche', None, None),
    ('Dúró', 'Stop, wait', 'Arrête, attends', None, None),
    ('Dìde', 'Stand up', 'Lève-toi', None, None),
], [
    (1, m(None, 'Kúnlé arrives with his talking drum. What does he say?', 'Kúnlé arrive avec son tambour parlant. Que dit-il ?', "Let's dance!",
          ["Let's dance!", "Let's eat!", "Let's sleep!", "Let's go home!"], ['Dansons !', 'Mangeons !', 'Dormons !', 'Rentrons !'],
          ex='"Ẹ jẹ́ ká jó" = let us dance. His drum is the dùndún, the talking drum: it can copy the tones of Yoruba words!',
          exf="« Ẹ jẹ́ ká jó » = dansons. Son tambour est le dùndún, le tambour parlant : il imite les tons du yoruba !",
          talk=talk('obinna', 'Ẹ jẹ́ ká jó!', True, 'Ó dáa!'))),
    (4, act(None, 'Dìde!', 'stand', 'obinna', ['sit', 'left', 'water'], '"Dìde" = stand up.', "« Dìde » = lève-toi.", seated=True)),
    (7, act(None, 'Wá síbí!', 'come', 'obinna', ['sit', 'right', 'kola'], '"Wá síbí" = come here.', "« Wá síbí » = viens ici.")),
    (10, act(None, 'Lọ sí apá ọ̀tún!', 'right', 'obinna', ['left', 'sit', 'water'], '"Apá ọ̀tún" = the right side.', "« Apá ọ̀tún » = le côté droit.")),
    (13, act(None, 'Lọ sí apá òsì!', 'left', 'obinna', ['right', 'sit', 'kola'], '"Apá òsì" = the left side.', "« Apá òsì » = le côté gauche.")),
    (16, act(None, 'Jó!', 'dance', 'obinna', ['sit', 'left', 'right'], '"Jó" = dance!', "« Jó » = danse !")),
    (19, act(None, 'Ẹ ṣé! Jókòó báyìí.', 'sit', 'obinna', ['stand', 'dance', 'water'], '"Báyìí" = now.', "« Báyìí » = maintenant.")),
])

A5 = revision('yo-k2a5-', [A1, A2, A3, A4])

A = 'yo-k2a6-'
A6 = topic(A, [
    ('Obì', 'Kola nut', 'Noix de kola', '"Obì" = kola nut: a host breaks and shares it to welcome guests.', "« Obì » = noix de kola : on la partage pour accueillir."),
    ('Pín', 'Share', 'Partager', None, None),
    ('Àdúrà', 'Prayer', 'Prière', None, None),
    ('Àṣẹ', 'Amen, so be it', 'Amen, ainsi soit-il', '"Àṣẹ" answers a prayer or a blessing: so be it.', "« Àṣẹ » répond à une prière ou une bénédiction : ainsi soit-il."),
    ('Ìbùkún', 'Blessing', 'Bénédiction', None, None),
    ('Àgbà', 'Elder', 'Ancien', None, None),
], [
    (1, act(None, 'Ẹ jọ̀ọ́, gbé obì wá.', 'kola', 'elder', ['water', 'sit', 'come'], 'The chief asks for the kola.', "Le chef demande la kola.")),
    (4, m(None, 'Why does the chief share kola with his guests?', 'Pourquoi le chef partage-t-il la kola avec ses invités ?', 'To welcome them',
          ['To welcome them', 'To sell it', 'To plant it', 'To throw it away'], ['Pour les accueillir', 'Pour la vendre', 'Pour la planter', 'Pour la jeter'])),
    (7, m(None, 'The chief prays over the kola: "Ẹ̀mí yín á gùn." What do you answer?', 'Le chef prie sur la kola : « Ẹ̀mí yín á gùn. » Que réponds-tu ?', 'Àṣẹ!',
          ['Àṣẹ!', 'Rárá!', 'Má bínú!', 'Ó dàbọ̀!'], ex='"Ẹ̀mí yín á gùn" = may your lives be long. You answer "Àṣẹ!" = so be it.',
          exf="« Ẹ̀mí yín á gùn » = que votre vie soit longue. On répond « Àṣẹ ! » = ainsi soit-il.",
          talk=talk('elder', 'Ẹ̀mí yín á gùn.', False, 'Àṣẹ!'))),
    (10, act(None, 'Jókòó, ká pín obì.', 'sit', 'woman', ['stand', 'come', 'water'], '"Ká pín obì" = let us share the kola.', "« Ká pín obì » = partageons la kola.")),
    (13, m(None, 'Who breaks the kola first?', 'Qui casse la kola en premier ?', 'The oldest person there', ['The oldest person there', 'The youngest child', 'The guest', 'Anybody'],
           ['La personne la plus âgée', 'Le plus jeune enfant', "L'invité", "N'importe qui"],
           ex='The elder (àgbà) breaks and blesses the kola: respect goes to age.', exf="L'ancien (àgbà) casse et bénit la kola : le respect va à l'âge.")),
    (17, ty(None, 'The chief blesses you. Answer him: so be it.', 'Le chef te bénit. Réponds-lui : ainsi soit-il.', 'Àṣẹ',
            talk=talk('elder', 'Olúwa á bù kún ọ.', False, 'Àṣẹ!'),
            ex='"Olúwa á bù kún ọ" = God will bless you.', exf="« Olúwa á bù kún ọ » = Dieu te bénira.")),
])

A7 = boss('yo-k2a7-',
          m(None, "The elders' meeting at the palace. The chief turns to you. What do you say first?", "La réunion des anciens au palais. Le chef se tourne vers toi. Que dis-tu d'abord ?",
            'Ẹ kú ìjókòó, sà', ['Ẹ kú ìjókòó, sà', 'Káàbọ̀', 'Kò tọ́pẹ́', 'Gbà'], ex='The elders are seated: "Ẹ kú ìjókòó" + sà.',
            exf="Les anciens sont assis : « Ẹ kú ìjókòó » + sà.", talk=talk('elder', 'Ọmọ mi, wọlé!', True, 'Ó dáa!')),
          m(None, 'The elders are pleased. What is an "ọmọ àtàtà"?', "Les anciens sont contents. Qu'est-ce qu'un « ọmọ àtàtà » ?", 'A fine, well-raised child',
            ['A fine, well-raised child', 'A rude child', 'A king', 'A guest'], ['Un enfant bien élevé', 'Un enfant impoli', 'Un roi', 'Un invité'],
            ex='"Ọmọ àtàtà ni ọ́" = you are a fine child: the title of this stage!', exf="« Ọmọ àtàtà ni ọ́ » = tu es un enfant bien élevé : le titre de cette étape !",
            talk=talk('elder', 'Ọmọ àtàtà ni ọ́!', True)),
          [A1, A2, A3, A6], A4)

S1 = [('yo-k2a-1', 'Ẹ kú àbọ̀ sí Ààfin: welcome to the palace', 'Ẹ kú àbọ̀ sí Ààfin : bienvenue au palais', A1),
      ('yo-k2a-2', 'Ẹ jọ̀ọ́ àti Ẹ ṣé: please and thank you', 'Ẹ jọ̀ọ́ àti Ẹ ṣé : s\'il vous plaît et merci', A2),
      ('yo-k2a-3', 'Pẹ̀lẹ́ àti Ẹ má bínú: saying sorry', 'Pẹ̀lẹ́ àti Ẹ má bínú : dire pardon', A3),
      ('yo-k2a-4', "Ìlù Kúnlé: Kúnlé's drum", 'Ìlù Kúnlé : le tambour de Kúnlé', A4),
      ('yo-k2a-5', 'Revision: the palace chest', 'Révision : le coffre du palais', A5),
      ('yo-k2a-6', 'Obì: the kola nut', 'Obì : la noix de kola', A6),
      ('yo-k2a-7', "Àpéjọ àwọn àgbà: the elders' meeting", 'Àpéjọ àwọn àgbà : la réunion des anciens', A7)]

# ══ Section 2: questions and answers ════════════════════════════════════════════════════════════════════════════
A = 'yo-k2b1-'
B1 = topic(A, [
    ('Ta ni?', 'Who is it?', "Qui est-ce ?", None, None),
    ('Kí ni?', 'What is it?', "Qu'est-ce que c'est ?", None, None),
    ('Kí ni èyí?', 'What is this?', "Qu'est-ce que c'est que ça ?", '"Èyí" = this.', "« Èyí » = ceci."),
    ('Èyí ni', 'This is', "C'est", None, None),
    ('Ẹni', 'Person', 'Personne', None, None),
    ('Àbúrò mi', 'My younger sibling', 'Mon cadet', None, None),
    ('Ọ̀rẹ́ mi', 'My friend', 'Mon ami', None, None),
], [
    (1, m(None, 'Someone knocks at the palace door. What does the chief ask?', 'On frappe à la porte du palais. Que demande le chef ?', 'Who is it?',
          ['Who is it?', 'What is this?', 'Where are you?', 'Why?'], ["Qui est-ce ?", "Qu'est-ce que c'est ?", 'Où es-tu ?', 'Pourquoi ?'],
          talk=talk('elder', 'Ta ni?', False, 'Ẹ wọlé!'))),
    (4, ty(None, 'Answer the chief: it is you (write "It is me": Èmi ni).', "Réponds au chef : c'est toi (« C'est moi » : Èmi ni).", 'Èmi ni',
           '"Èmi" = me (strong form), "ni" = it is.', "« Èmi » = moi, « ni » = c'est.")),
    (7, m(None, 'Bísí points at the kola. What is she asking?', 'Bísí montre la kola. Que demande-t-elle ?', 'What is this?',
          ['What is this?', 'Who is it?', 'Where is it?', 'How many?'], ["Qu'est-ce que c'est que ça ?", "Qui est-ce ?", 'Où est-ce ?', 'Combien ?'],
          talk=talk('woman', 'Kí ni èyí?', False, 'Obì ni!'))),
    (10, m(None, 'What is the answer to "Kí ni èyí?" about the kola?', 'Quelle est la réponse à « Kí ni èyí ? » pour la kola ?', 'Obì ni',
           ['Obì ni', 'Bísí ni', 'Ó dàbọ̀', 'Kò tọ́pẹ́'], ex='"Obì ni" = it is kola.', exf="« Obì ni » = c'est de la kola.")),
    (13, m(None, 'Túndé shows you a boy. "Ta ni ẹni yìí?" What does Túndé answer himself?', 'Túndé te montre un garçon. « Ta ni ẹni yìí ? » Que répond Túndé ?',
           'This is my younger brother', ['This is my younger brother', 'This is my father', 'This is the king', 'This is a guest'],
           ['Voici mon petit frère', 'Voici mon père', 'Voici le roi', 'Voici un invité'], talk=talk('ugo', 'Àbúrò mi ni.', False, 'Ẹ n lẹ́!'))),
    (16, act(None, 'Kí ni èyí? Gbé e wá.', 'kola', 'elder', ['water', 'sit', 'come'], '"Gbé e wá" = bring it.', "« Gbé e wá » = apporte-le.")),
])

A = 'yo-k2b2-'
B2 = topic(A, [
    ('Ibo ni?', 'Where is it?', 'Où est-ce ?', None, None),
    ('Ibí', 'Here', 'Ici', None, None),
    ('Ibẹ̀', 'There', 'Là-bas', None, None),
    ('Ó wà níbẹ̀', 'It is over there', "C'est là-bas", None, None),
    ('Ọ̀nà', 'Road, way', 'Route, chemin', None, None),
    ('Ìlú', 'Town', 'Ville', None, None),
    ('Nítòsí', 'Near', 'Près', None, None),
], [
    (2, road(None, 'Ibo ni ọjà wà? Lọ tààrà!', 'straight', 'The market is straight ahead.', "Le marché est tout droit.")),
    (5, m(None, 'Túndé asks "Ibo ni ilé-ìwé wà?" What does he want?', 'Túndé demande « Ibo ni ilé-ìwé wà ? » Que veut-il ?', 'The way to school',
          ['The way to school', 'The way home', 'Some water', 'The time'], ["Le chemin de l'école", 'Le chemin de la maison', "De l'eau", "L'heure"],
          talk=talk('ugo', 'Ibo ni ilé-ìwé wà?'))),
    (8, road(None, 'Ilé-ìwé wà ní apá ọ̀tún.', 'right', 'The school is on the right side.', "L'école est du côté droit.")),
    (11, road(None, 'Ilé wà ní apá òsì.', 'left', 'Home is on the left side.', "La maison est du côté gauche.")),
    (14, m(None, 'Bísí asks where the chief is. The answer is "Ó wà níbẹ̀". Where is he?', 'Bísí demande où est le chef. Réponse : « Ó wà níbẹ̀ ». Où est-il ?',
           'Over there', ['Over there', 'Here', 'At school', 'Nowhere'], ['Là-bas', 'Ici', "À l'école", 'Nulle part'])),
    (17, road(None, 'Rárá! Padà sẹ́yìn.', 'back', '"Padà sẹ́yìn" = go back.', "« Padà sẹ́yìn » = reviens en arrière.")),
])

A = 'yo-k2b3-'
B3 = topic(A, [
    ('Mélòó?', 'How many?', 'Combien ?', None, None),
    ('Ìgbà wo?', 'When?', 'Quand ?', None, None),
    ('Kan', 'One (thing)', 'Un (objet)', None, None),
    ('Méjì', 'Two (things)', 'Deux (objets)', None, None),
    ('Mẹ́ta', 'Three (things)', 'Trois (objets)', None, None),
    ('Mẹ́rin', 'Four (things)', 'Quatre (objets)', None, None),
    ('Márùn-ún', 'Five (things)', 'Cinq (objets)', None, None),
], [
    (2, count(None, 'Fún mi ní iṣu kan.', 1, 'elder', '"Kan" = one: iṣu kan = one yam. The number comes AFTER the thing.',
              "« Kan » = un : iṣu kan = une igname. Le nombre vient APRÈS la chose.")),
    (5, count(None, 'Fún mi ní iṣu méjì.', 2, 'woman', 'Iṣu méjì = two yams.', "Iṣu méjì = deux ignames.")),
    (8, count(None, 'Iṣu mẹ́ta, jọ̀ọ́.', 3, 'ugo', 'Iṣu mẹ́ta = three yams.', "Iṣu mẹ́ta = trois ignames.")),
    (11, m(None, 'The chief asks "Ìgbà wo ni o máa padà?" What does he want to know?', 'Le chef demande « Ìgbà wo ni o máa padà ? » Que veut-il savoir ?',
           'When you will come back', ['When you will come back', 'Where you live', 'How many yams', 'Who you are'],
           ['Quand tu reviendras', 'Où tu habites', "Combien d'ignames", 'Qui tu es'], talk=talk('elder', 'Ìgbà wo ni o máa padà?', False, 'Ó dáa!'),
           ex='"Ìgbà wo" = when, "o máa padà" = you will come back.', exf="« Ìgbà wo » = quand, « o máa padà » = tu reviendras.")),
    (14, count(None, 'Mo fẹ́ iṣu mẹ́rin.', 4, 'elder', '"Mo fẹ́" = I want. Iṣu mẹ́rin = four yams.', "« Mo fẹ́ » = je veux. Iṣu mẹ́rin = quatre ignames.")),
    (17, ty(None, 'Answer the chief: you will come back tomorrow. Type "tomorrow".', 'Réponds au chef : tu reviendras demain. Écris « demain ».', 'Ọ̀la')),
])

A = 'yo-k2b4-'
B4 = topic(A, [
    ('Kí ló dé?', 'Why? What happened?', "Pourquoi ? Qu'est-ce qui se passe ?", '"Kí ló dé?" = what has come (up)? = why? / what is wrong?',
     "« Kí ló dé ? » = qu'est-ce qui est arrivé ? = pourquoi ? / qu'y a-t-il ?"),
    ('Nítorí pé', 'Because', 'Parce que', None, None),
    ('Ebi ń pa mí', 'I am hungry', "J'ai faim", '"Ebi ń pa mí" = hunger is killing me: I am hungry.', "« Ebi ń pa mí » = la faim me tue : j'ai faim."),
    ('Òùngbẹ ń gbẹ mí', 'I am thirsty', "J'ai soif", None, None),
    ('Ó rẹ̀ mí', 'I am tired', 'Je suis fatigué', None, None),
    ('Mo fẹ́', 'I want', 'Je veux', None, None),
], [
    (2, m(None, 'Bísí looks sad. What do you ask her?', 'Bísí a l\'air triste. Que lui demandes-tu ?', 'Kí ló dé?',
          ['Kí ló dé?', 'Ta ni?', 'Mélòó?', 'Ibo ni?'], talk=talk('woman', 'Ó rẹ̀ mí...', False, 'Ẹ ṣé!'))),
    (5, act(None, 'Òùngbẹ ń gbẹ mí. Gbé omi wá.', 'water', 'woman', ['kola', 'sit', 'come'], 'She is thirsty: bring water.', "Elle a soif : apporte de l'eau.")),
    (8, m(None, 'Túndé: "Mo fẹ́ jẹun nítorí pé ebi ń pa mí." Why does he want to eat?', 'Túndé : « Mo fẹ́ jẹun nítorí pé ebi ń pa mí. » Pourquoi veut-il manger ?',
          'Because he is hungry', ['Because he is hungry', 'Because he is tired', 'Because it is late', 'Because he is cold'],
          ['Parce qu\'il a faim', 'Parce qu\'il est fatigué', "Parce qu'il est tard", "Parce qu'il a froid"],
          talk=talk('ugo', 'Mo fẹ́ jẹun nítorí pé ebi ń pa mí.'), ex='"Jẹun" = eat (food).', exf="« Jẹun » = manger.")),
    (11, act(None, 'Ó rẹ̀ ẹ́? Jókòó.', 'sit', 'elder', ['stand', 'come', 'water'], '"Ó rẹ̀ ẹ́?" = are you tired? Then sit.', "« Ó rẹ̀ ẹ́ ? » = tu es fatigué ? Alors assieds-toi.")),
    (15, act(None, 'Ebi ń pa mí. Gbé iṣu wá.', 'giveyam', 'ugo', ['water', 'kola', 'sit'], 'He is hungry: bring the yam.', "Il a faim : apporte l'igname.")),
])

B5 = revision('yo-k2b5-', [B1, B2, B3, B4])

B6 = day('yo-k2b6-', [
    (1, m(None, 'You knock at the palace. "Ta ni?" What do you answer?', 'Tu frappes au palais. « Ta ni ? » Que réponds-tu ?', 'Èmi ni',
          ['Èmi ni', 'Ibẹ̀ ni', 'Mélòó?', 'Kí ló dé?'], talk=talk('elder', 'Ta ni?', False, 'Ẹ wọlé!'))),
    (4, act(None, 'Wá síbí. Kí ni èyí?', 'come', 'elder', ['sit', 'water', 'kola'], 'Go to the chief.', "Va vers le chef.")),
    (7, count(None, 'Gbé iṣu méjì wá.', 2, 'woman', 'Two yams.', "Deux ignames.")),
    (10, road(None, 'Ibo ni ọjà wà? Lọ tààrà!', 'straight', 'Market: straight on.', "Le marché : tout droit.")),
    (13, act(None, 'Òùngbẹ ń gbẹ mí! Gbé omi wá.', 'water', 'ugo', ['kola', 'sit', 'come'], 'Túndé is thirsty.', "Túndé a soif.")),
    (16, count(None, 'Mo fẹ́ iṣu mẹ́ta.', 3, 'elder', 'Three yams for the chief.', "Trois ignames pour le chef.")),
    (19, m(None, 'Evening. Kúnlé asks "Ìgbà wo ni a máa jó?" What is he asking?', 'Le soir. Kúnlé demande « Ìgbà wo ni a máa jó ? » Que demande-t-il ?',
           'When we will dance', ['When we will dance', 'Where the drum is', 'Who will dance', 'Why we dance'],
           ['Quand on dansera', 'Où est le tambour', 'Qui va danser', 'Pourquoi on danse'], talk=talk('obinna', 'Ìgbà wo ni a máa jó?'))),
], [B1, B2, B3, B4])

B7 = boss('yo-k2b7-',
          m(None, "The chief's question test. He points at the kola: \"Kí ni èyí?\"", "L'épreuve des questions. Le chef montre la kola : « Kí ni èyí ? »",
            'Obì ni', ['Obì ni', 'Ta ni', 'Ibẹ̀ ni', 'Èmi ni'], talk=talk('elder', 'Kí ni èyí?', False, 'Ó dáa!')),
          m(None, 'The chief is proud. What does "O mọ ìbéèrè" mean?', 'Le chef est fier. Que veut dire « O mọ ìbéèrè » ?', 'You know how to ask questions',
            ['You know how to ask questions', 'You ask too much', 'You know the king', 'You must go home'],
            ['Tu sais poser des questions', 'Tu demandes trop', 'Tu connais le roi', 'Tu dois rentrer'],
            ex='"Ìbéèrè" = questions, "o mọ" = you know.', exf="« Ìbéèrè » = les questions, « o mọ » = tu sais.",
            talk=talk('elder', 'O mọ ìbéèrè, ọmọ mi!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('yo-k2b-1', 'Ta ni? Kí ni? Who and what', "Ta ni ? Kí ni ? Qui et quoi", B1),
      ('yo-k2b-2', 'Ibo ni? Where', 'Ibo ni ? Où', B2),
      ('yo-k2b-3', 'Ìgbà wo? Mélòó? When and how many', 'Ìgbà wo ? Mélòó ? Quand et combien', B3),
      ('yo-k2b-4', 'Kí ló dé? Why and because', 'Kí ló dé ? Pourquoi et parce que', B4),
      ('yo-k2b-5', 'Revision: the question chest', 'Révision : le coffre des questions', B5),
      ('yo-k2b-6', 'Ìbéèrè ní Ààfin: questions at the palace', 'Ìbéèrè ní Ààfin : questions au palais', B6),
      ('yo-k2b-7', "Ìdánwò ìbéèrè: the chief's question test", "Ìdánwò ìbéèrè : l'épreuve des questions", B7)]

# ══ Section 3: òwe, proverbs ════════════════════════════════════════════════════════════════════════════════════
A = 'yo-k2c1-'
C1 = topic(A, [
    ('Òwe', 'Proverb', 'Proverbe', None, None),
    ('Ọ̀rọ̀', 'Word, speech', 'Parole', None, None),
    ('Ẹṣin', 'Horse', 'Cheval', None, None),
    ('Ìtumọ̀', 'Meaning', 'Sens', None, None),
    ('Ọgbọ́n', 'Wisdom', 'Sagesse', None, None),
    ('Sọnù', 'Get lost', 'Se perdre', None, None),
], [
    (1, m(None, 'The chief says: "Òwe lẹṣin ọ̀rọ̀." What does it say a proverb is?', 'Le chef dit : « Òwe lẹṣin ọ̀rọ̀. » Que dit-il du proverbe ?',
          'The horse of words', ['The horse of words', 'The food of kings', 'A children\'s game', 'A kind of drum'],
          ['Le cheval des paroles', 'La nourriture des rois', 'Un jeu d\'enfant', 'Une sorte de tambour'],
          ex='"Òwe lẹṣin ọ̀rọ̀" = a proverb is the horse of words (lẹṣin = ni ẹṣin, is the horse): it carries the talk where plain words can\'t go.',
          exf="« Òwe lẹṣin ọ̀rọ̀ » = le proverbe est le cheval des paroles : il porte la parole là où les mots simples ne vont pas.",
          talk=talk('elder', 'Òwe lẹṣin ọ̀rọ̀.', False, 'Ó dáa!'))),
    (5, m(None, 'The proverb goes on: when words get lost, we use proverbs to... ?', 'Le proverbe continue : quand les mots se perdent, on utilise les proverbes pour... ?',
          'find them again', ['find them again', 'forget them', 'sell them', 'hide them'], ['les retrouver', 'les oublier', 'les vendre', 'les cacher'],
          ex='"Bí ọ̀rọ̀ bá sọnù, òwe la fi ń wá a" = if words get lost, it is with proverbs that we look for them.',
          exf="« Bí ọ̀rọ̀ bá sọnù, òwe la fi ń wá a » = si la parole se perd, c'est avec les proverbes qu'on la cherche.")),
    (9, m(None, 'Who uses proverbs the most in a Yoruba town?', 'Qui utilise le plus les proverbes ?', 'The elders', ['The elders', 'Babies', 'Animals', 'Nobody'],
          ['Les anciens', 'Les bébés', 'Les animaux', 'Personne'],
          ex='Proverbs show wisdom (ọgbọ́n). A young person often says "Tótó, ó ṣe bí òwe" before one: "excuse me, it sounds like a proverb", out of respect.',
          exf="Les proverbes montrent la sagesse (ọgbọ́n). Un jeune dit souvent « Tótó, ó ṣe bí òwe » avant : « pardon, cela ressemble à un proverbe », par respect.")),
    (13, act(None, 'Jókòó, ká sọ̀rọ̀.', 'sit', 'elder', ['stand', 'come', 'water'], '"Ká sọ̀rọ̀" = let us talk.', "« Ká sọ̀rọ̀ » = parlons.")),
    (17, m(None, 'What does "ìtumọ̀" mean in "Kí ni ìtumọ̀ òwe yìí?"', 'Que veut dire « ìtumọ̀ » dans « Kí ni ìtumọ̀ òwe yìí ? »', 'meaning',
           ['meaning', 'horse', 'king', 'drum'], ['sens', 'cheval', 'roi', 'tambour'], talk=talk('woman', 'Kí ni ìtumọ̀ òwe yìí?'))),
])

A = 'yo-k2c2-'
C2 = topic(A, [
    ('Ọwọ́', 'Hand', 'Main', None, None),
    ('Àgbájọ', 'Gathered together', 'Rassemblé', None, None),
    ('Àyà', 'Chest', 'Poitrine', None, None),
    ('Ìṣọ̀kan', 'Unity', 'Unité', None, None),
    ('Papọ̀', 'Together', 'Ensemble', None, None),
    ('Agbára', 'Strength', 'Force', None, None),
], [
    (1, m(None, 'Kúnlé says: "Àgbájọ ọwọ́ la fi ń sọ̀yà." What is it about?', 'Kúnlé dit : « Àgbájọ ọwọ́ la fi ń sọ̀yà. » De quoi parle-t-il ?',
          'Unity: together we are strong', ['Unity: together we are strong', 'Washing your hands', 'Beating a drum', 'Counting fingers'],
          ['L\'unité : ensemble on est forts', 'Se laver les mains', 'Battre le tambour', 'Compter ses doigts'],
          ex='"It is with the whole hand gathered together that we beat the chest (with pride)": one finger alone can\'t. Unity is strength.',
          exf="« C'est avec toute la main rassemblée qu'on se frappe la poitrine (de fierté) » : un doigt seul ne peut pas. L'union fait la force.",
          talk=talk('obinna', 'Àgbájọ ọwọ́ la fi ń sọ̀yà!', True, 'Ó dáa!'))),
    (5, m(None, 'In the proverb, what are the fingers like?', 'Dans le proverbe, à quoi ressemblent les doigts ?', 'People working together',
          ['People working together', 'Drums', 'Kings', 'Yams'], ['Des gens qui travaillent ensemble', 'Des tambours', 'Des rois', 'Des ignames'])),
    (9, act(None, 'Ẹ jẹ́ ká jó papọ̀!', 'dance', 'obinna', ['sit', 'left', 'right'], '"Papọ̀" = together: dance together.', "« Papọ̀ » = ensemble : dansez ensemble.")),
    (13, m(None, 'Bísí and Túndé carry the big basket together. Which proverb fits?', 'Bísí et Túndé portent le gros panier ensemble. Quel proverbe convient ?',
           'Àgbájọ ọwọ́ la fi ń sọ̀yà', ['Àgbájọ ọwọ́ la fi ń sọ̀yà', 'Òwe lẹṣin ọ̀rọ̀', 'Ó dàbọ̀', 'Kò tọ́pẹ́'])),
    (17, act(None, 'Gbé apẹ̀rẹ̀, ká gbé e papọ̀.', 'basket', 'woman', ['sit', 'water', 'come'], 'Carry it together.', "Portez-le ensemble.")),
])

A = 'yo-k2c3-'
C3 = topic(A, [
    ('Ìwà', 'Character', 'Caractère', None, None),
    ('Ẹwà', 'Beauty', 'Beauté', None, None),
    ('Sùúrù', 'Patience', 'Patience', None, None),
    ('Baba', 'Father (also: the greatest)', 'Père (aussi : le plus grand)', None, None),
    ('Inú rere', 'Kindness', 'Gentillesse', '"Inú rere" = a good inside: kindness.', "« Inú rere » = un bon intérieur : la gentillesse."),
    ('Ìgbéraga', 'Pride, arrogance', 'Orgueil', None, None),
], [
    (1, m(None, 'Bísí\'s grandmother says "Ìwà lẹ̀wà". What does it mean?', 'La grand-mère de Bísí dit « Ìwà lẹ̀wà ». Que veut dire ce proverbe ?',
          'Character is beauty', ['Character is beauty', 'Beauty is money', 'Talk is cheap', 'The king is strong'],
          ['Le caractère, c\'est la beauté', 'La beauté, c\'est l\'argent', 'Les paroles ne coûtent rien', 'Le roi est fort'],
          ex='"Ìwà lẹ̀wà" = ìwà ni ẹwà: good character is the real beauty.', exf="« Ìwà lẹ̀wà » = ìwà ni ẹwà : le bon caractère est la vraie beauté.",
          talk=talk('woman', 'Ìwà lẹ̀wà!', False, 'Òótọ́ ni!'))),
    (5, m(None, 'The chief says "Sùúrù ni baba ìwà." What is the father of good character?', 'Le chef dit « Sùúrù ni baba ìwà. » Quel est le père du bon caractère ?',
          'Patience', ['Patience', 'Money', 'Strength', 'Speed'], ['La patience', "L'argent", 'La force', 'La vitesse'],
          ex='"Patience is the father of character": "baba" = father, here the greatest, the source.',
          exf="« La patience est le père du caractère » : « baba » = père, ici le plus grand, la source.",
          talk=talk('elder', 'Sùúrù ni baba ìwà.', False, 'Ó dáa!'))),
    (9, act(None, 'Dúró! Ní sùúrù.', 'sit', 'elder', ['come', 'water', 'kola'], '"Ní sùúrù" = be patient: sit and wait.', "« Ní sùúrù » = sois patient : assieds-toi et attends.")),
    (13, m(None, 'Túndé shares his food with a guest. Which word fits him?', 'Túndé partage son repas avec un invité. Quel mot lui convient ?',
           'Inú rere', ['Inú rere', 'Ìgbéraga', 'Ebi', 'Ìlù'])),
    (17, m(None, 'Which is the OPPOSITE of good character?', 'Quel est le CONTRAIRE du bon caractère ?', 'Ìgbéraga', ['Ìgbéraga', 'Sùúrù', 'Inú rere', 'Ìwà'],
           ex='Ìgbéraga = pride, arrogance.', exf="Ìgbéraga = orgueil.")),
])

A = 'yo-k2c4-'
C4 = topic(A, [
    ('Ọmọdé', 'Young child', 'Jeune enfant', None, None),
    ('Wẹ̀', 'Wash', 'Laver', None, None),
    ('Jẹun', 'Eat', 'Manger', None, None),
    ('Àgbàlagbà', 'Grown-up, adult', 'Adulte', None, None),
    ('Mọ́', 'Clean', 'Propre', None, None),
    ('Pẹ̀lú', 'With', 'Avec', None, None),
], [
    (1, m(None, 'The chief: "Bí ọmọdé bá mọ ọwọ́ wẹ̀, á bá àgbà jẹun." What does it teach?', 'Le chef : « Bí ọmọdé bá mọ ọwọ́ wẹ̀, á bá àgbà jẹun. » Que nous apprend ce proverbe ?',
          'A child who behaves well is welcome among elders', ['A child who behaves well is welcome among elders', 'Children must not eat', 'Elders eat too much', 'Wash the plates'],
          ['Un enfant qui se conduit bien est reçu par les anciens', 'Les enfants ne doivent pas manger', 'Les anciens mangent trop', 'Lave les assiettes'],
          ex='"If a child knows how to wash his hands, he eats with the elders": good manners open the elders\' table to the young.',
          exf="« Si l'enfant sait se laver les mains, il mange avec les anciens » : les bonnes manières ouvrent la table des anciens.",
          talk=talk('elder', 'Bí ọmọdé bá mọ ọwọ́ wẹ̀, á bá àgbà jẹun.', False, 'Ó dáa!'))),
    (5, act(None, 'Gbé omi wá, ká wẹ ọwọ́.', 'water', 'woman', ['kola', 'sit', 'come'], '"Ká wẹ ọwọ́" = let us wash our hands.', "« Ká wẹ ọwọ́ » = lavons-nous les mains.")),
    (9, act(None, 'Ọwọ́ rẹ mọ́. Jókòó, ká jẹun.', 'sit', 'elder', ['stand', 'come', 'water'], 'Your hands are clean: sit and eat with the chief.',
            "Tes mains sont propres : assieds-toi et mange avec le chef.")),
    (13, m(None, 'Which other proverb says "talk is cheap"?', 'Quel autre proverbe dit que « les paroles ne coûtent rien » ?', 'Ọ̀rọ̀ púpọ̀ kì í kún agbọ̀n',
           ['Ọ̀rọ̀ púpọ̀ kì í kún agbọ̀n', 'Ìwà lẹ̀wà', 'Òwe lẹṣin ọ̀rọ̀', 'Sùúrù ni baba ìwà'],
           ex='"Many words don\'t fill a basket": doing beats talking.', exf="« Beaucoup de paroles ne remplissent pas un panier » : agir vaut mieux que parler.")),
    (17, act(None, 'Gbà iṣu yìí, ọmọ mi.', 'yam', 'elder', ['giveyam', 'water', 'basket'], 'The chief gives you food: take it.', "Le chef te donne à manger : prends.", held=['yam'])),
])

C5 = revision('yo-k2c5-', [C1, C2, C3, C4])

C6 = day('yo-k2c6-', [
    (1, m(None, 'Night at the palace. The elders tell proverbs. The chief starts: "Òwe lẹṣin ọ̀rọ̀..." What comes next?',
          'La nuit au palais. Les anciens disent des proverbes. Le chef commence : « Òwe lẹṣin ọ̀rọ̀... » Quelle est la suite ?',
          'If words get lost, we find them with proverbs', ['If words get lost, we find them with proverbs', 'Patience is the father of character', 'Character is beauty', 'Many words do not fill a basket'],
          ['Si la parole se perd, on la retrouve avec les proverbes', 'La patience est le père du caractère', "Le caractère, c'est la beauté", 'Beaucoup de paroles ne remplissent pas un panier'],
          talk=talk('elder', 'Òwe lẹṣin ọ̀rọ̀.', False, 'Ó dáa!'))),
    (4, act(None, 'Jókòó, ká gbọ́ òwe.', 'sit', 'woman', ['stand', 'come', 'kola'], '"Ká gbọ́ òwe" = let us hear proverbs.', "« Ká gbọ́ òwe » = écoutons des proverbes.")),
    (7, act(None, 'Gbé obì wá fún àwọn àgbà.', 'kola', 'elder', ['water', 'sit', 'come'], 'Kola for the elders.', "La kola pour les anciens.")),
    (10, m(None, 'Kúnlé drums and says "Àgbájọ ọwọ́..." What is the proverb about?', 'Kúnlé joue et dit « Àgbájọ ọwọ́... » De quoi parle le proverbe ?', 'Unity',
           ['Unity', 'Food', 'Sleep', 'Money'], ["L'unité", 'La nourriture', 'Le sommeil', "L'argent"], talk=talk('obinna', 'Àgbájọ ọwọ́ la fi ń sọ̀yà!', True))),
    (13, act(None, 'Gbé omi wá, ká wẹ ọwọ́.', 'water', 'ugo', ['kola', 'sit', 'come'], 'Clean hands before eating with elders.', "Des mains propres avant de manger avec les anciens.")),
    (16, m(None, 'Bísí is kind to everyone. The chief says "Ìwà lẹ̀wà." Why?', 'Bísí est gentille avec tous. Le chef dit « Ìwà lẹ̀wà. » Pourquoi ?', 'Her good character is her beauty',
           ['Her good character is her beauty', 'Her clothes are new', 'She is tall', 'She is rich'],
           ['Son bon caractère est sa beauté', 'Ses habits sont neufs', 'Elle est grande', 'Elle est riche'])),
    (19, act(None, 'Dìde. Ó dàárọ̀!', 'stand', 'elder', ['sit', 'come', 'water'], 'Stand to say good night to the chief.', "Lève-toi pour dire bonne nuit au chef.", seated=True)),
], [C1, C2, C3, C4])

C7 = boss('yo-k2c7-',
          m(None, "The chief's proverb test: \"Sùúrù ni baba...\"", "L'épreuve des proverbes : « Sùúrù ni baba... »", 'ìwà',
            ['ìwà', 'ẹṣin', 'ọwọ́', 'ìlù'], ex='Sùúrù ni baba ìwà = patience is the father of character.', exf="Sùúrù ni baba ìwà = la patience est le père du caractère.",
            talk=talk('elder', 'Sùúrù ni baba...?', False, 'Ó dáa!')),
          m(None, 'The chief laughs: "Ọlọ́gbọ́n ni ọ́!" What are you?', 'Le chef rit : « Ọlọ́gbọ́n ni ọ́ ! » Que es-tu ?', 'A wise person',
            ['A wise person', 'A drummer', 'A trader', 'A stranger'], ['Une personne sage', 'Un tambourineur', 'Un commerçant', 'Un étranger'],
            ex='"Ọlọ́gbọ́n" = someone with wisdom (ọgbọ́n).', exf="« Ọlọ́gbọ́n » = quelqu'un qui a de la sagesse (ọgbọ́n).",
            talk=talk('elder', 'Ọlọ́gbọ́n ni ọ́!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('yo-k2c-1', 'Òwe lẹṣin ọ̀rọ̀: what proverbs are', 'Òwe lẹṣin ọ̀rọ̀ : ce que sont les proverbes', C1),
      ('yo-k2c-2', 'Àgbájọ ọwọ́: together we are strong', "Àgbájọ ọwọ́ : l'union fait la force", C2),
      ('yo-k2c-3', 'Ìwà lẹ̀wà: character is beauty', "Ìwà lẹ̀wà : le caractère, c'est la beauté", C3),
      ('yo-k2c-4', 'Ọwọ́ mímọ́: clean hands', 'Ọwọ́ mímọ́ : des mains propres', C4),
      ('yo-k2c-5', 'Revision: the proverb chest', 'Révision : le coffre des proverbes', C5),
      ('yo-k2c-6', 'Òwe ní alẹ́: proverbs at night', 'Òwe ní alẹ́ : proverbes la nuit', C6),
      ('yo-k2c-7', "Ìdánwò òwe: the chief's proverb test", "Ìdánwò òwe : l'épreuve des proverbes", C7)]

if __name__ == '__main__':
    yk.write(START, END, 2, {1: S1, 2: S2, 3: S3})
