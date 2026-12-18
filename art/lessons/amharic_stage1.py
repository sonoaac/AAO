"""Amharic stage 1, Adebabay (the town square): 3 sections x 7 lessons (12/17, notes/amharic-plan.md).
Mirrors IGBO stage 1 lesson for lesson: 1 Greetings & introductions  2 Greetings through the day  3 Respect and everyday.
Re-run:  python art/lessons/amharic_stage1.py      (sources: art/AMHARIC_RESEARCH.md; every line needs native review)
Ge'ez script, the app shows the Latin under it (ሰላም = selam). Lines spoken TO the learner use the polite "you" (እርስዎ),
which fits anyone: እንደምን አደሩ? (good morning), ስምዎ ማን ነው? (what is your name?), commands ይዝጉ / ይክፈቱ / ያብሩ / ያጥፉ.
"ሰላም ነው?" -> "ደህና ነኝ" / "እግዚአብሔር ይመስገን" = how are you -> fine / thank God. "ስሜ … ነው" = my name is …
The object ending -ን marks "the" on the thing you act on: በር -> በሩን ይዝጉ (close the door).
Checked sentences: FSI "sime jon new", DLI "indemen aaderk / walk / aameshaKh", "dehinaa ider", "menim aaydelem"."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('lk', Path(__file__).resolve().parent / 'amharic_kit.py')
lk = importlib.util.module_from_spec(spec); spec.loader.exec_module(lk)
m, ty, talk, when, room, road, ball, act = lk.m, lk.ty, lk.talk, lk.when, lk.room, lk.road, lk.ball, lk.act
topic, day, revision, boss = lk.topic, lk.day, lk.revision, lk.boss
START, END = '  // >>> stage-1 (art/lessons/amharic_stage1.py)', '  // <<< stage-1'
TIMES_EN = ['Good morning', 'Good afternoon', 'Good evening', 'Good night']
TIMES_FR = ['Bonjour (le matin)', "Bon après-midi", 'Bonsoir', 'Bonne nuit']
POLITE = ('Ethiopians say "you" three ways: አንተ to a boy, አንቺ to a girl, እርስዎ to show respect. The polite one fits anyone.',
          "On dit « tu » de trois façons : አንተ à un garçon, አንቺ à une fille, እርስዎ par respect. La forme polie convient à tous.")

# ══ Section 1: greetings & introductions (Igbo: Ndewo! / Adaeze's room / sounds / the way / revision / a day / test) ══
A = 'am-l1-'
L1 = topic(A, [
    ('ሰላም', 'Hello', 'Bonjour', '"ሰላም" (selam) = peace: the everyday hello, to anyone.', "« ሰላም » (selam) = paix : le bonjour de tous les jours, pour tout le monde."),
    ('ጤና ይስጥልኝ', 'Hello (polite)', 'Bonjour (poli)', '"ጤና ይስጥልኝ" = may God give you health for me: the polite hello, for elders and strangers.',
     "« ጤና ይስጥልኝ » = que Dieu te donne la santé pour moi : le bonjour poli, pour les anciens et les inconnus."),
    ('ሰላም ነው?', 'How are you?', 'Ça va ?', '"ሰላም" = peace, "ነው" = is: is it peace? The easy "how are you", to anyone.',
     "« ሰላም » = paix, « ነው » = est : est-ce la paix ? Le « ça va ? » facile, pour tout le monde."),
    ('ደህና ነኝ', 'I am fine', 'Je vais bien', '"ደህና" = well, "ነኝ" = I am.', "« ደህና » = bien, « ነኝ » = je suis."),
    ('እግዚአብሔር ይመስገን', 'Thank God (I am fine)', 'Dieu merci (ça va)', 'The usual answer to "how are you?": thank God, all is well.',
     "La réponse habituelle à « ça va ? » : Dieu merci, tout va bien."),
    ('ስም', 'Name', 'Nom', None, None),
    ('ስምዎ ማን ነው?', 'What is your name?', 'Comment vous appelez-vous ?', '"ስምዎ" = your name (polite), "ማን" = who, "ነው" = is: your name is who?',
     "« ስምዎ » = votre nom (poli), « ማን » = qui, « ነው » = est : votre nom est qui ?"),
    ('አመሰግናለሁ', 'Thank you', 'Merci', '"አመሰግናለሁ" = I thank (you). "በጣም አመሰግናለሁ" = thank you very much.', "« አመሰግናለሁ » = je (vous) remercie."),
], [
    (1, m(None, 'Dawit waves at you across the square. What is he saying?', "Dawit te fait signe de l'autre côté de la place. Que dit-il ?", 'Hello',
          ['Hello', 'Goodbye', 'Thank you', 'Sorry'], ['Bonjour', 'Au revoir', 'Merci', 'Pardon'],
          ex='"ሰላም!" = hello (peace). You answer "ሰላም!" too.', exf="« ሰላም ! » = bonjour (paix). Tu réponds « ሰላም ! » aussi.",
          talk=talk('ugo', 'ሰላም!', True, 'ሰላም!'))),
    (4, m(None, 'Meron asks you something. What does she want to know?', 'Meron te demande quelque chose. Que veut-elle savoir ?',
          'How you are', ['How you are', 'Your name', 'Where you live', 'Your age'],
          ['Comment tu vas', 'Ton nom', 'Où tu habites', 'Ton âge'],
          ex='"ሰላም ነው?" = is it peace? How are you?', exf="« ሰላም ነው ? » = est-ce la paix ? Ça va ?", talk=talk('woman', 'ሰላም! ሰላም ነው?', False, 'ደህና ነኝ!'))),
    (7, ty(None, 'Answer Meron: tell her you are fine.', "Réponds à Meron : dis-lui que tu vas bien.", 'ደህና ነኝ',
           '"ደህና ነኝ" = I am fine (ደህና = well, ነኝ = I am). You can type it in Latin: dehna negn.',
           "« ደህና ነኝ » = je vais bien. Tu peux l'écrire en lettres latines : dehna negn.")),
    (10, m(None, 'What does Dawit ask you?', 'Que te demande Dawit ?', 'What is your name?',
           ['What is your name?', 'How are you?', 'Where are you going?', 'How old are you?'],
           ["Comment tu t'appelles ?", 'Comment ça va ?', 'Où vas-tu ?', 'Quel âge as-tu ?'],
           talk=talk('ugo', 'ስምዎ ማን ነው?'))),
    (11, ty(None, 'Answer Dawit with YOUR name: "ስሜ … ነው" (sime … new)', "Réponds à Dawit avec TON prénom : « ስሜ … ነው » (sime … new)",
            'ስሜ … ነው', 'ስሜ … ነው = My name is … (ስሜ = my name, ነው = is). Type it in Latin: sime Mark new.',
            "ስሜ … ነው = Je m'appelle … (ስሜ = mon nom, ነው = est). Écris-le en lettres latines : sime Mark new.",
            acceptPrefix='ስሜ', talk=talk('ugo', 'ስምዎ ማን ነው?', False, 'እንኳን ደህና መጡ፣ {name}!'))),
    (14, m(None, 'What is Meron telling you?', 'Que te dit Meron ?', 'Her name', ['Her name', 'Her age', 'Her town', 'Her job'],
           ['Son prénom', 'Son âge', 'Sa ville', 'Son métier'], ex='"ስሜ ሜሮን ነው" = my name is Meron.',
           exf="« ስሜ ሜሮን ነው » = je m'appelle Meron.", talk=talk('woman', 'ስሜ ሜሮን ነው።'))),
    (17, m(None, 'In "ስሜ ሜሮን ነው", which word means "my name"?', 'Dans « ስሜ ሜሮን ነው », quel mot veut dire « mon nom » ?', 'ስሜ',
           ['ስሜ', 'ሜሮን', 'ነው', 'ስምዎ'],
           ex='"ስም" = name; ስሜ = my name, ስምዎ = your name (polite). "ነው" = is, and it comes LAST: Amharic puts the verb at the end.',
           exf="« ስም » = nom ; ስሜ = mon nom, ስምዎ = votre nom (poli). « ነው » = est, et il vient À LA FIN : en amharique le verbe est en dernier.")),
    (20, m(None, 'Meron gives you some roasted barley (kolo). What do you say?', "Meron te donne de l'orge grillée (kolo). Que dis-tu ?", 'አመሰግናለሁ',
           ['አመሰግናለሁ', 'ሰላም', 'ደህና ነኝ', 'ሰላም ነው?'], talk=talk('woman', 'ይኸው!', False, 'አመሰግናለሁ!'))),
])

A = 'am-l2-'
L2 = topic(A, [
    ('በር', 'Door', 'Porte', None, None),
    ('መብራት', 'Light, lamp', 'Lumière, lampe', None, None),
    ('ክፍል', 'Room', 'Chambre, pièce', None, None),
    ('ይክፈቱ', 'Open (polite)', 'Ouvrez', '"ይክፈቱ" = open! (the polite form: it fits anyone).', "« ይክፈቱ » = ouvrez ! (la forme polie : elle convient à tous)."),
    ('በሩን ይዝጉ', 'Close the door', 'Fermez la porte', '"በሩን" = the door (the ending -ን marks the thing you act on); "ይዝጉ" = close (polite).',
     "« በሩን » = la porte (la terminaison -ን marque la chose sur laquelle on agit) ; « ይዝጉ » = fermez (poli)."),
    ('ያብሩ', 'Switch on (polite)', 'Allumez', None, None),
    ('መብራቱን ያጥፉ', 'Switch off the light', 'Éteignez la lumière', '"መብራቱን" = the light; "ያጥፉ" = put out, switch off (polite).',
     "« መብራቱን » = la lumière ; « ያጥፉ » = éteignez (poli)."),
    ('ጨለማ', 'Darkness, dark', 'Obscurité, sombre', None, None),
], [
    (2, room(None, 'በሩን ይዝጉ።', 'door', 'open', 'on', '"በሩን ይዝጉ" = close the door.', "« በሩን ይዝጉ » = fermez la porte.")),
    (6, room(None, 'መብራቱን ያጥፉ።', 'lamp', 'closed', 'on', '"መብራቱን ያጥፉ" = switch off the light.', "« መብራቱን ያጥፉ » = éteignez la lumière.")),
    (10, room(None, 'በሩን ይክፈቱ።', 'door', 'closed', 'off', '"በሩን ይክፈቱ" = open the door.', "« በሩን ይክፈቱ » = ouvrez la porte.")),
    (14, room(None, 'መብራቱን ያብሩ።', 'lamp', 'open', 'off', '"መብራቱን ያብሩ" = switch on the light.', "« መብራቱን ያብሩ » = allumez la lumière.")),
    (17, room(None, 'ጨለማ ነው። መብራቱን ያብሩ።', 'lamp', 'closed', 'off', '"ጨለማ ነው" = it is dark. Switch on the light.',
              "« ጨለማ ነው » = il fait sombre. Allumez la lumière.")),
    (19, m(None, 'Meron says "በጣም አመሰግናለሁ!" after you help her. What does it mean?', "Meron dit « በጣም አመሰግናለሁ ! » après ton aide. Qu'est-ce que ça veut dire ?",
           'Thank you very much', ['Thank you very much', 'Good morning', 'Close the door', 'Sit down'], ['Merci beaucoup', 'Bonjour', 'Ferme la porte', 'Assieds-toi'],
           ex='"በጣም" = very, "አመሰግናለሁ" = thank you. You answer "ምንም አይደለም" = it is nothing.',
           exf="« በጣም » = très, « አመሰግናለሁ » = merci. Tu réponds « ምንም አይደለም » = ce n'est rien.",
           talk=talk('woman', 'በጣም አመሰግናለሁ!', False, 'ምንም አይደለም!'))),
])

A = 'am-l3-'
L3 = topic(A, [
    ('ጥሩ ነው', 'It is good', "C'est bien", '"ጥሩ" = good, "ነው" = it is. ጥ is a strong t, said with a click in the throat.',
     "« ጥሩ » = bon, « ነው » = c'est. ጥ est un t fort, avec un coup de gorge."),
    ('ውሃ', 'Water', 'Eau', None, None),
    ('ወተት', 'Milk', 'Lait', None, None),
    ('ይነሱ', 'Stand up (polite)', 'Levez-vous', None, None),
    ('ገባኝ', 'I understand', 'Je comprends', '"ገባኝ" = it went into me: I understand.', "« ገባኝ » = c'est entré en moi : je comprends."),
    ('አልገባኝም', 'I do not understand', 'Je ne comprends pas', '"አል-" before and "-ም" after the verb = not.', "« አል- » devant et « -ም » après le verbe = ne … pas."),
    ('እባክዎ ይድገሙ', 'Please say it again', 'Répétez, s’il vous plaît', '"እባክዎ" = please (polite), "ይድገሙ" = repeat.',
     "« እባክዎ » = s'il vous plaît, « ይድገሙ » = répétez."),
    ('ቀስ ብለው', 'Slowly (polite)', 'Doucement', None, None),
], [
    (1, m(None, 'Amharic letters stand for a whole syllable. How do you read "ለ"?', 'Les lettres amhariques sont des syllabes. Comment lit-on « ለ » ?', 'le',
          ['le', 'l', 'a', 'el'],
          ex='Each letter = a consonant + a vowel. ለ le, ሉ lu, ሊ li, ላ la, ሌ le, ል l, ሎ lo: the same l, seven vowels.',
          exf="Chaque lettre = une consonne + une voyelle. ለ le, ሉ lu, ሊ li, ላ la, ሌ le, ል l, ሎ lo : le même l, sept voyelles."),
     ),
    (5, m(None, 'Look at ለ ሉ ሊ ላ. What changes from one letter to the next?', "Regarde ለ ሉ ሊ ላ. Qu'est-ce qui change d'une lettre à l'autre ?",
          'The vowel', ['The vowel', 'The consonant', 'Nothing', 'The size'], ['La voyelle', 'La consonne', 'Rien', 'La taille'],
          ex='A little mark on the letter changes the vowel: a foot for u (ሉ), a ring for i (ሊ), a longer leg for a (ላ). The Latin under each word helps you read.',
          exf="Un petit signe sur la lettre change la voyelle : un pied pour u (ሉ), un rond pour i (ሊ), une jambe plus longue pour a (ላ). Le latin sous chaque mot t'aide à lire.")),
    (8, m(None, 'How do you say "not" with an Amharic verb?', 'Comment dit-on « ne ... pas » avec un verbe amharique ?', 'Put al- before it and -m at the end',
          ['Put al- before it and -m at the end', 'Put it after the verb', 'Say it louder', 'Change nothing'],
          ['Mettre al- devant et -m à la fin', 'Le mettre après le verbe', 'Le dire plus fort', 'Ne rien changer'],
          ex='"ገባኝ" = I understand, "አልገባኝም" = I do not understand.', exf="« ገባኝ » = je comprends, « አልገባኝም » = je ne comprends pas.")),
    (11, m(None, 'Read it: which word says "wuha" (water)?', 'Lis : quel mot dit « wuha » (eau) ?', 'ውሃ',
           ['ውሃ', 'ወተት', 'በር', 'ስም'], ex='ው = wu, ሃ = ha: ውሃ wuha, water.', exf="ው = wu, ሃ = ha : ውሃ wuha, l'eau.")),
    (14, m(None, 'Which word means "stand up"?', 'Quel mot veut dire « lève-toi » ?', 'ይነሱ', ['ይነሱ', 'ይክፈቱ', 'ያብሩ', 'ያጥፉ'])),
    (17, m(None, 'Meron speaks too fast. What do you say?', 'Meron parle trop vite. Que dis-tu ?', 'እባክዎ ይድገሙ',
           ['እባክዎ ይድገሙ', 'ገባኝ', 'ሰላም', 'አመሰግናለሁ'],
           ex='"እባክዎ ይድገሙ" = please say it again. Add "ቀስ ብለው" = slowly.', exf="« እባክዎ ይድገሙ » = répétez, s'il vous plaît. Ajoute « ቀስ ብለው » = doucement.",
           talk=talk('woman', 'ሰላም! ሰላም ነው? ስምዎ ማን ነው?', False))),
    (20, m(None, 'Dawit explains, and now you understand. What do you say?', 'Dawit explique, et maintenant tu comprends. Que dis-tu ?', 'ገባኝ',
           ['ገባኝ', 'አልገባኝም', 'እባክዎ ይድገሙ', 'ሰላም'])),
])

A = 'am-l4-'
L4 = topic(A, [
    ('ገበያ', 'Market', 'Marché', None, None),
    ('ትምህርት ቤት', 'School', 'École', '"ትምህርት" = learning, "ቤት" = house: the house of learning.', "« ትምህርት » = l'apprentissage, « ቤት » = maison : la maison du savoir."),
    ('ቀኝ', 'Right', 'Droite', '"ወደ ቀኝ" = to the right.', "« ወደ ቀኝ » = vers la droite."),
    ('ግራ', 'Left', 'Gauche', '"ወደ ግራ" = to the left.', "« ወደ ግራ » = vers la gauche."),
    ('በቀጥታ ይሂዱ', 'Go straight', 'Allez tout droit', '"በቀጥታ" = straight, "ይሂዱ" = go (polite).', "« በቀጥታ » = tout droit, « ይሂዱ » = allez (poli)."),
    ('ወንበር', 'Chair', 'Chaise', None, None),
    ('ሳጥን', 'Box, chest', 'Boîte, coffre', None, None),
], [
    (1, m(None, 'Dawit is lost. What is he asking?', 'Dawit est perdu. Que demande-t-il ?', 'Where is the market?',
          ['Where is the market?', 'Where is the school?', 'What is your name?', 'How are you?'],
          ['Où est le marché ?', "Où est l'école ?", "Comment tu t'appelles ?", 'Comment ça va ?'],
          ex='"ገበያው የት ነው?" = where is the market? (የት = where)', exf="« ገበያው የት ነው ? » = où est le marché ? (የት = où)",
          talk=talk('ugo', 'ገበያው የት ነው?'))),
    (3, road(None, 'በቀጥታ ይሂዱ!', 'straight', '"በቀጥታ ይሂዱ" = go straight: the market is ahead.', "« በቀጥታ ይሂዱ » = allez tout droit : le marché est devant.")),
    (6, road(None, 'ወደ ቀኝ ይታጠፉ!', 'right', '"ወደ ቀኝ ይታጠፉ" = turn to the right: the school.', "« ወደ ቀኝ ይታጠፉ » = tournez à droite : l'école.")),
    (9, road(None, 'ወደ ግራ ይታጠፉ!', 'left', '"ወደ ግራ ይታጠፉ" = turn to the left: home.', "« ወደ ግራ ይታጠፉ » = tournez à gauche : la maison.")),
    (12, road(None, 'ወደ ቤት ይመለሱ!', 'back', '"ወደ ቤት ይመለሱ" = go back home (ይመለሱ = go back).', "« ወደ ቤት ይመለሱ » = rentrez à la maison (ይመለሱ = retournez).")),
    (15, ball(None, 'ኳሱን ወንበሩ ላይ ያድርጉ!', 'elu', '"ላይ" = on: ወንበሩ ላይ = on the chair. (ኳሱን = the ball, ያድርጉ = put)', "« ላይ » = sur : ወንበሩ ላይ = sur la chaise. (ኳሱን = le ballon, ያድርጉ = mettez)")),
    (17, ball(None, 'ኳሱን ወንበሩ ስር ያድርጉ!', 'okpuru', '"ስር" = under.', "« ስር » = sous.")),
    (19, ball(None, 'ኳሱን ሳጥኑ ውስጥ ያድርጉ!', 'ime', '"ውስጥ" = inside: ሳጥኑ ውስጥ = in the box.', "« ውስጥ » = dedans : ሳጥኑ ውስጥ = dans la boîte.")),
    (20, ball(None, 'ኳሱን ወንበሩ አጠገብ ያድርጉ!', 'akuku', '"አጠገብ" = beside, near.', "« አጠገብ » = à côté, près.")),
])

L5 = revision('am-l5-', [L1, L2, L3, L4])

L6 = day('am-l6-', [
    (1, m(None, '7 in the morning. Dawit greets you. What does he say?', '7 h du matin. Dawit te salue. Que dit-il ?', 'Good morning',
          TIMES_EN, TIMES_FR,
          ex='"እንደምን አደሩ?" = how did you spend the night? The morning greeting. You answer "እግዚአብሔር ይመስገን!"',
          exf="« እንደምን አደሩ ? » = comment avez-vous passé la nuit ? Le bonjour du matin. Tu réponds « እግዚአብሔር ይመስገን ! »",
          talk=talk('ugo', 'እንደምን አደሩ?', True, 'እግዚአብሔር ይመስገን!'))),
    (3, ty(None, 'Greet Dawit in the morning.', "Salue Dawit le matin.", 'እንደምን አደሩ',
           '"እንደምን አደሩ?" = good morning (how was your night?). In Latin: indemin aderu.', "« እንደምን አደሩ ? » = bonjour (le matin). En lettres latines : indemin aderu.")),
    (5, m(None, '1 pm. Meron is back from the market. What does she say?', '13 h. Meron revient du marché. Que dit-elle ?', 'Good afternoon', TIMES_EN, TIMES_FR,
          ex='"እንደምን ዋሉ?" = how did you spend the day? The afternoon greeting.', exf="« እንደምን ዋሉ ? » = comment avez-vous passé la journée ? La salutation de l'après-midi.",
          talk=talk('woman', 'እንደምን ዋሉ?', True, 'እግዚአብሔር ይመስገን!'))),
    (7, m(None, 'You bump into Dawit at the well. What do you say?', 'Tu bouscules Dawit au puits. Que dis-tu ?', 'ይቅርታ',
          ['ይቅርታ', 'እንደምን አደሩ', 'አመሰግናለሁ', 'ሰላም ነው?'],
          ex='"ይቅርታ" = sorry, excuse me.', exf="« ይቅርታ » = pardon, excuse-moi.")),
    (9, m(None, 'Meron is thirsty. What does she ask?', 'Meron a soif. Que demande-t-elle ?', 'Give me water, please',
          ['Give me water, please', 'Where is the water?', 'Thank you for the water', 'I am going home'],
          ["Donnez-moi de l'eau, s'il vous plaît", "Où est l'eau ?", "Merci pour l'eau", 'Je rentre à la maison'],
          ex='"እባክዎ ውሃ ይስጡኝ": እባክዎ = please, ውሃ = water, ይስጡኝ = give me.', exf="« እባክዎ ውሃ ይስጡኝ » : እባክዎ = s'il vous plaît, ውሃ = eau, ይስጡኝ = donnez-moi.",
          talk=talk('woman', 'እባክዎ ውሃ ይስጡኝ።', False, 'አመሰግናለሁ!'))),
    (11, ty(None, 'Meron shares her kolo (roasted barley) with you. Type thank you.', "Meron partage son kolo (orge grillée) avec toi. Écris merci.",
            'አመሰግናለሁ', '"አመሰግናለሁ" = thank you. In Latin: amesegnalehu.', "« አመሰግናለሁ » = merci. En lettres latines : amesegnalehu.")),
    (13, m(None, '6 pm. Gash Tesfaye, the grandfather, greets you. What does he say?', '18 h. Gash Tesfaye, le grand-père, te salue. Que dit-il ?',
           'Good evening! How are you?', ['Good evening! How are you?', 'Good night, my friend', 'Thank you, my father', 'Welcome to my house'],
           ['Bonsoir ! Ça va ?', 'Bonne nuit, mon ami', 'Merci, mon père', 'Bienvenue chez moi'],
           ex='"እንደምን አመሹ? ሰላም ነው?" = good evening, how are you? You answer "ደህና ነኝ፣ ጋሽ!" (ጋሽ = a respect word for an older man)',
           exf="« እንደምን አመሹ ? ሰላም ነው ? » = bonsoir, ça va ? Tu réponds « ደህና ነኝ፣ ጋሽ ! » (ጋሽ = un mot de respect pour un homme âgé)",
           talk=talk('elder', 'እንደምን አመሹ? ሰላም ነው?', True, 'ደህና ነኝ፣ ጋሽ!'))),
    (15, when(None, '10 pm. Dawit goes home to bed. What do you say?', '22 h. Dawit rentre se coucher. Que dis-tu ?', 'ደህና እደሩ',
              'እንደምን አደሩ = morning, እንደምን ዋሉ = afternoon, እንደምን አመሹ = evening, ደህና እደሩ = good night (spend the night well), when someone goes to bed.',
              "እንደምን አደሩ = le matin, እንደምን ዋሉ = l'après-midi, እንደምን አመሹ = le soir, ደህና እደሩ = bonne nuit (passez une bonne nuit), au coucher.")),
    (18, m(None, 'Meron says "ነገ እንገናኝ!" What does she say?', "Meron dit « ነገ እንገናኝ ! » Que dit-elle ?",
           'See you tomorrow', ['See you tomorrow', 'Good morning', 'Come here', 'Sit down'],
           ['À demain', 'Bonjour', 'Viens ici', 'Assieds-toi'],
           ex='"ነገ" = tomorrow, "እንገናኝ" = let us meet: see you tomorrow.', exf="« ነገ » = demain, « እንገናኝ » = rencontrons-nous : à demain.",
           talk=talk('woman', 'ነገ እንገናኝ!', True, 'እሺ!'))),
    (20, m(None, 'Dawit waves and says "ቻው!" What does it mean?', "Dawit fait signe et dit « ቻው ! » Qu'est-ce que ça veut dire ?",
           'Bye', ['Bye', 'Good morning', 'Come here', 'Sit down'], ['Salut (au revoir)', 'Bonjour', 'Viens ici', 'Assieds-toi'],
           ex='"ቻው" = bye, between friends (from Italian ciao). To an elder say "ደህና ይሁኑ" = be well, goodbye.',
           exf="« ቻው » = salut, entre amis (de l'italien ciao). À un ancien, dis « ደህና ይሁኑ » = portez-vous bien, au revoir.",
           talk=talk('ugo', 'ቻው!', True, 'ቻው!'))),
], [L1, L2, L4])

L7 = boss('am-l7-',
          ty(None, 'The grandfather tests you. Tell him YOUR name: "ስሜ … ነው" (sime … new)', "Le grand-père te met à l'épreuve. Dis-lui TON prénom : « ስሜ … ነው » (sime … new)",
             'ስሜ … ነው', 'ስሜ … ነው = My name is …', "ስሜ … ነው = Je m'appelle …",
             acceptPrefix='ስሜ', talk=talk('elder', 'ጤና ይስጥልኝ! ስምዎ ማን ነው?', True, 'በጣም ጥሩ፣ {name}!')),
          m(None, 'The grandfather is happy with you. What does "ጎበዝ!" mean?', "Le grand-père est content. Que veut dire « ጎበዝ ! » ?",
            'Well done, clever one', ['Well done, clever one', 'Go home', 'Sit down', 'Come back tomorrow'],
            ['Bravo, malin', 'Rentre chez toi', 'Assieds-toi', 'Reviens demain'],
            ex='"ጎበዝ" = clever, well done. Now you are a child of the neighbourhood: የሰፈር ልጅ!',
            exf="« ጎበዝ » = malin, bravo. Te voilà enfant du quartier : የሰፈር ልጅ !",
            talk=talk('elder', 'ጎበዝ!', True)),
          [L1, L2, L3, L4], L6)

S1 = [('am-lesson-1', 'ሰላም! Meet Dawit and Meron', 'ሰላም ! Rencontre Dawit et Meron', L1),
      ('am-lesson-2', "In Meron's room: open, close, light", "Dans la chambre de Meron : ouvrir, fermer, allumer", L2),
      ('am-lesson-3', 'ጥሩ ነው, ገባኝ: the fidel, letters of Amharic', 'ጥሩ ነው, ገባኝ : le fidel, les lettres de l’amharique', L3),
      ('am-lesson-4', 'ገበያው የት ነው? Finding the way', 'ገበያው የት ነው ? Trouver le chemin', L4),
      ('am-lesson-5', 'Revision: the greetings chest', 'Révision : le coffre des salutations', L5),
      ('am-lesson-6', 'እንደምን አደሩ? A day in the town', 'እንደምን አደሩ ? Une journée en ville', L6),
      ('am-lesson-7', "Gash Tesfaye's test", "L'épreuve de Gash Tesfaye", L7)]

# ══ Section 2: greetings through the day (Igbo: morning / afternoon / evening + night / today-tomorrow-yesterday) ══
A = 'am-s1b1-'
B1 = topic(A, [
    ('ጠዋት', 'Morning', 'Le matin', None, None),
    ('እንደምን አደሩ?', 'Good morning (how was your night?)', 'Bonjour (comment était la nuit ?)', '"How did you spend the night?": the morning greeting, polite, to anyone.',
     "« Comment avez-vous passé la nuit ? » : le bonjour du matin, poli, pour tous."),
    ('በጣም ጥሩ', 'Very good', 'Très bien', '"በጣም" = very, "ጥሩ" = good.', "« በጣም » = très, « ጥሩ » = bon."),
    ('አዎ', 'Yes', 'Oui', None, None),
    ('አይ', 'No', 'Non', None, None),
    ('ቡና', 'Coffee', 'Café', 'Coffee comes from Ethiopia: "ቡና" (buna) is drunk morning, noon and evening.', "Le café vient d'Éthiopie : « ቡና » (buna) se boit matin, midi et soir."),
], [
    (1, m(None, 'Dawn in the town. Dawit comes out of his house. What does he ask?', "L'aube en ville. Dawit sort de chez lui. Que demande-t-il ?",
          'How you slept', ['How you slept', 'If you are hungry', 'Where you are going', 'Who you are'],
          ['Comment tu as dormi', 'Si tu as faim', 'Où tu vas', 'Qui tu es'],
          talk=talk('ugo', 'እንደምን አደሩ?', True, 'እግዚአብሔር ይመስገን!'))),
    (4, room(None, 'ጠዋት ነው። መብራቱን ያጥፉ።', 'lamp', 'closed', 'on', '"ጠዋት ነው" = it is morning. Switch off the light.',
             "« ጠዋት ነው » = c'est le matin. Éteignez la lumière.")),
    (7, room(None, 'በሩን ይክፈቱ።', 'door', 'closed', 'off', 'Morning air: open the door.', "L'air du matin : ouvrez la porte.")),
    (10, m(None, 'Gash Tesfaye offers you coffee, and you want some. What do you say?', 'Gash Tesfaye te propose du café, et tu en veux. Que dis-tu ?', 'አዎ፣ አመሰግናለሁ',
           ['አዎ፣ አመሰግናለሁ', 'አይ', 'ደህና እደሩ', 'ይቅርታ'],
           ex='"አዎ" = yes, "አመሰግናለሁ" = thank you.', exf="« አዎ » = oui, « አመሰግናለሁ » = merci.",
           talk=talk('elder', 'ቡና?', False, 'አዎ፣ አመሰግናለሁ!'))),
    (13, act(None, 'እንደምን አደሩ? ይቀመጡ።', 'sit', 'elder', ['stand', 'come', 'water'],
             'The grandfather greets you and says "ይቀመጡ" = sit down (polite).', "Le grand-père te salue et dit « ይቀመጡ » = asseyez-vous.")),
    (16, ty(None, 'Answer the grandfather: very good.', "Réponds au grand-père : très bien.", 'በጣም ጥሩ',
            talk=talk('elder', 'ዛሬ ሰላም ነው?', False, 'በጣም ጥሩ!'))),
])

A = 'am-s1b2-'
B2 = topic(A, [
    ('ቀን', 'Day, daytime', 'Jour, journée', None, None),
    ('እንደምን ዋሉ?', 'Good afternoon (how was your day?)', 'Bon après-midi (comment était la journée ?)', '"How did you spend the day?": the afternoon greeting.',
     "« Comment avez-vous passé la journée ? » : la salutation de l'après-midi."),
    ('ሞቃት ነው', 'It is hot', 'Il fait chaud', None, None),
    ('ወደዚህ ይምጡ', 'Come here (polite)', 'Venez ici', '"ወደዚህ" = to here, "ይምጡ" = come (polite).', "« ወደዚህ » = par ici, « ይምጡ » = venez."),
    ('ውሃ ያምጡ', 'Bring water (polite)', "Apportez de l'eau", '"ያምጡ" = bring (polite).', "« ያምጡ » = apportez."),
    ('ያርፉ', 'Rest (polite)', 'Reposez-vous', None, None),
], [
    (1, m(None, 'Midday heat. Meron comes in from the sun. What does she say?', 'La chaleur de midi. Meron rentre du soleil. Que dit-elle ?',
          'Good afternoon! It is hot!', ['Good afternoon! It is hot!', 'Good morning! It is cold!', 'Good night! It is late!', 'Goodbye! It is raining!'],
          ['Bon après-midi ! Il fait chaud !', 'Bonjour ! Il fait froid !', 'Bonne nuit ! Il est tard !', 'Au revoir ! Il pleut !'],
          talk=talk('woman', 'እንደምን ዋሉ? ሞቃት ነው!', True, 'እግዚአብሔር ይመስገን!'))),
    (5, m(None, 'Gash Tesfaye sits in the shade. Dawit says "ጋሽ፣ ያርፉ።" What does it mean?', "Gash Tesfaye est à l'ombre. Dawit dit « ጋሽ፣ ያርፉ። » Qu'est-ce que ça veut dire ?",
          'Rest, sir', ['Rest, sir', 'Get up, sir', 'Eat, sir', 'Go home, sir'],
          ['Reposez-vous, monsieur', 'Levez-vous, monsieur', 'Mangez, monsieur', 'Rentrez, monsieur'],
          ex='"ያርፉ" = rest (polite); "ጋሽ" = a respect word for an older man.', exf="« ያርፉ » = reposez-vous ; « ጋሽ » = un mot de respect pour un homme âgé.")),
    (11, act(None, 'ወደዚህ ይምጡ!', 'come', 'woman', ['sit', 'stand', 'basket'], '"ወደዚህ ይምጡ" = come here.', "« ወደዚህ ይምጡ » = venez ici.")),
    (14, act(None, 'ውሃ ያምጡ።', 'water', 'woman', ['sit', 'come', 'basket'], '"ውሃ ያምጡ" = bring water.', "« ውሃ ያምጡ » = apportez de l'eau.")),
    (17, m(None, '1 pm. You meet Dawit in the street. Which greeting fits?', '13 h. Tu croises Dawit dans la rue. Quelle salutation convient ?', 'እንደምን ዋሉ',
           ['እንደምን ዋሉ', 'እንደምን አደሩ', 'ደህና እደሩ', 'እንደምን አመሹ'])),
])

A = 'am-s1b3-'
B3 = topic(A, [
    ('ማታ', 'Evening', 'Le soir', None, None),
    ('ሌሊት', 'Night', 'La nuit', None, None),
    ('ደህና እደሩ', 'Good night', 'Bonne nuit', '"Spend the night well": said when someone goes to bed.', "« Passez une bonne nuit » : au coucher."),
    ('ጨለማ ነው', 'It is dark', 'Il fait sombre', None, None),
    ('ደክሞኛል', 'I am tired', 'Je suis fatigué', None, None),
    ('እርስዎም', 'You too (polite)', 'Vous aussi', '"እርስዎ" = you (polite), "-ም" = too.', "« እርስዎ » = vous (poli), « -ም » = aussi."),
], [
    (2, room(None, 'ጨለማ ነው። መብራቱን ያብሩ።', 'lamp', 'open', 'off', '"ጨለማ ነው" = it is dark. Switch on the light.',
             "« ጨለማ ነው » = il fait sombre. Allumez la lumière.")),
    (6, m(None, 'Dawit yawns: "ደክሞኛል።" How is he?', 'Dawit bâille : « ደክሞኛል። » Comment va-t-il ?', 'He is tired',
          ['He is tired', 'He is hungry', 'He is happy', 'He is lost'], ['Il est fatigué', 'Il a faim', 'Il est content', 'Il est perdu'],
          talk=talk('ugo', 'ደክሞኛል።', False))),
    (9, room(None, 'በሩን ይዝጉ። ደህና እደሩ!', 'door', 'open', 'on', 'Night: close the door, then "ደህና እደሩ" = good night.',
             "La nuit : fermez la porte, puis « ደህና እደሩ » = bonne nuit.")),
    (12, m(None, 'Meron says "ደህና እደሩ!" What do you answer?', 'Meron dit « ደህና እደሩ ! » Que réponds-tu ?', 'እርስዎም',
           ['እርስዎም', 'እንደምን አደሩ', 'እንደምን ዋሉ', 'ይቅርታ'], talk=talk('woman', 'ደህና እደሩ!', True, 'እርስዎም!'))),
    (16, when(None, '6 pm. You meet Meron at the well. What do you say?', '18 h. Tu croises Meron au puits. Que dis-tu ?', 'እንደምን አመሹ',
              'Evening: እንደምን አመሹ (how did you spend the evening?). At bedtime: ደህና እደሩ.', "Le soir : እንደምን አመሹ. Au coucher : ደህና እደሩ.")),
])

A = 'am-s1b4-'
B4 = topic(A, [
    ('ዛሬ', 'Today', "Aujourd'hui", None, None),
    ('ነገ', 'Tomorrow', 'Demain', None, None),
    ('ትናንት', 'Yesterday', 'Hier', None, None),
    ('ነገ እንገናኝ', 'See you tomorrow', 'À demain', '"ነገ" = tomorrow, "እንገናኝ" = let us meet.', "« ነገ » = demain, « እንገናኝ » = rencontrons-nous."),
    ('እንሂድ', "Let's go", 'Allons-y', None, None),
    ('ቅርጫት', 'Basket', 'Panier', None, None),
], [
    (1, m(None, 'Dawit says "ነገ እመጣለሁ!" When will he come?', 'Dawit dit « ነገ እመጣለሁ ! » Quand viendra-t-il ?', 'Tomorrow',
          ['Tomorrow', 'Today', 'Tonight', 'Never'], ['Demain', "Aujourd'hui", 'Ce soir', 'Jamais'],
          ex='"ነገ" = tomorrow; "እመጣለሁ" = I will come.', exf="« ነገ » = demain ; « እመጣለሁ » = je viendrai.",
          talk=talk('ugo', 'ነገ እመጣለሁ!', True, 'እሺ!'))),
    (5, m(None, '"ትናንት ገበያ ሄድኩ።" When did it happen?', '« ትናንት ገበያ ሄድኩ። » Quand est-ce arrivé ?', 'Yesterday',
          ['Yesterday', 'Today', 'Tonight', 'Every day'], ['Hier', "Aujourd'hui", 'Ce soir', 'Chaque jour'],
          ex='"ትናንት" = yesterday; "ገበያ" = market; "ሄድኩ" = I went.', exf="« ትናንት » = hier ; « ገበያ » = marché ; « ሄድኩ » = je suis allé.")),
    (10, act(None, 'ቅርጫቱን ይውሰዱ።', 'basket', 'woman', ['sit', 'come', 'water'],
             '"ይውሰዱ" = take (polite), "ቅርጫቱን" = the basket.', "« ይውሰዱ » = prenez, « ቅርጫቱን » = le panier.")),
    (14, m(None, 'Which word means "today"?', "Quel mot veut dire « aujourd'hui » ?", 'ዛሬ', ['ዛሬ', 'ነገ', 'ትናንት', 'ሌሊት'])),
    (18, act(None, 'ይነሱ! እንሂድ።', 'stand', 'ugo', ['sit', 'come', 'yam'],
             '"ይነሱ" = stand up, "እንሂድ" = let us go.', "« ይነሱ » = levez-vous, « እንሂድ » = allons-y.")),
])

B5 = revision('am-s1b5-', [B1, B2, B3, B4])

B6 = day('am-s1b6-', [
    (1, m(None, 'Morning. Dawit asks "እንደምን አደሩ?" What do you answer?', 'Le matin. Dawit demande « እንደምን አደሩ ? » Que réponds-tu ?', 'እግዚአብሔር ይመስገን',
          ['እግዚአብሔር ይመስገን', 'ደህና እደሩ', 'እንደምን አመሹ', 'ይቅርታ'], talk=talk('ugo', 'እንደምን አደሩ?', True, 'በጣም ጥሩ!'))),
    (4, room(None, 'ጠዋት ነው። መብራቱን ያጥፉ።', 'lamp', 'open', 'on', 'It is morning: switch off the light.', "C'est le matin : éteignez la lumière.")),
    (7, act(None, 'ውሃ ያምጡ።', 'water', 'elder', ['sit', 'come', 'yam'], 'The grandfather asks for water.', "Le grand-père demande de l'eau.")),
    (10, when(None, '1 pm: Meron comes by.', '13 h : Meron passe.', 'እንደምን ዋሉ', talk=talk('woman', 'እንደምን ዋሉ?', True))),
    (13, when(None, '6 pm: Gash Tesfaye walks past.', '18 h : Gash Tesfaye passe.', 'እንደምን አመሹ')),
    (16, room(None, 'ጨለማ ነው። መብራቱን ያብሩ።', 'lamp', 'closed', 'off', 'It is dark: switch on the light.', "Il fait sombre : allumez la lumière.")),
    (19, m(None, 'Night. Meron says "ደህና እደሩ!" What do you answer?', 'La nuit. Meron dit « ደህና እደሩ ! » Que réponds-tu ?', 'እርስዎም',
           ['እርስዎም', 'እንደምን አደሩ', 'እንደምን ዋሉ', 'ይቅርታ'], talk=talk('woman', 'ደህና እደሩ!', True))),
], [B1, B2, B3, B4])

B7 = boss('am-s1b7-',
          m(None, 'The greetings test. Gash Tesfaye says "እንደምን አደሩ?" What is the best answer?', "L'épreuve des salutations. Gash Tesfaye dit « እንደምን አደሩ ? » Quelle est la meilleure réponse ?",
            'እግዚአብሔር ይመስገን፣ ጋሽ', ['እግዚአብሔር ይመስገን፣ ጋሽ', 'ቻው', 'ደህና እደሩ', 'አይ'], talk=talk('elder', 'እንደምን አደሩ?', True, 'በጣም ጥሩ!'),
            ex='He is an elder, so add "ጋሽ" (sir). "ቻው" (bye) is only for friends.',
            exf="C'est un ancien, alors ajoute « ጋሽ » (monsieur). « ቻው » (salut) est seulement pour les amis."),
          m(None, 'The grandfather nods: "በደንብ ሰላምታ ያቀርባሉ!" What does he say?', "Le grand-père hoche la tête : « በደንብ ሰላምታ ያቀርባሉ ! » Que dit-il ?", 'You greet well!',
            ['You greet well!', 'You are late!', 'Go to school!', 'Bring water!'],
            ['Tu salues bien !', 'Tu es en retard !', "Va à l'école !", "Apporte de l'eau !"],
            ex='"በደንብ" = well, "ሰላምታ" = greeting, "ያቀርባሉ" = you offer (polite): you greet well.',
            exf="« በደንብ » = bien, « ሰላምታ » = salutation, « ያቀርባሉ » = vous présentez : vous saluez bien.",
            talk=talk('elder', 'በደንብ ሰላምታ ያቀርባሉ!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('am-s1b-1', 'ጠዋት: the morning', 'ጠዋት : le matin', B1),
      ('am-s1b-2', 'ቀን: the day', 'ቀን : la journée', B2),
      ('am-s1b-3', 'ማታ, ሌሊት: evening and night', 'ማታ, ሌሊት : le soir et la nuit', B3),
      ('am-s1b-4', 'ዛሬ, ነገ, ትናንት: today, tomorrow, yesterday', "ዛሬ, ነገ, ትናንት : aujourd'hui, demain, hier", B4),
      ('am-s1b-5', 'Revision: the greetings chest', 'Révision : le coffre des salutations', B5),
      ('am-s1b-6', 'A day of greetings', 'Une journée de salutations', B6),
      ('am-s1b-7', 'The greetings test', "L'épreuve des salutations", B7)]

# ══ Section 3: respect and everyday (Igbo: Kedụ vs Ndewo / greeting elders / a group / the family / visit / test) ══
A = 'am-s1c1-'
C1 = topic(A, [
    ('ጓደኛ', 'Friend', 'Ami', None, None),
    ('ልጅ', 'Child', 'Enfant', None, None),
    ('እርስዎ', 'You (polite)', 'Vous (poli)', POLITE[0], POLITE[1]),
    ('አንተ', 'You (to a boy or man)', 'Tu (à un garçon)', POLITE[0], POLITE[1]),
    ('እንኳን ደህና መጡ', 'Welcome', 'Bienvenue', '"እንኳን ደህና መጡ" = good that you came safely: welcome.', "« እንኳን ደህና መጡ » = heureux que vous soyez bien arrivé : bienvenue."),
    ('ይቀመጡ', 'Sit down (polite)', 'Asseyez-vous', None, None),
], [
    (1, m(None, 'Dawit, your friend, calls out to you. What is he asking?', 'Dawit, ton ami, te lance un mot. Que demande-t-il ?', 'How are you?',
          ['How are you?', 'Where are you?', 'Are you hungry?', 'Who is that?'], ['Comment ça va ?', 'Où es-tu ?', 'Tu as faim ?', "C'est qui ?"],
          talk=talk('ugo', 'ጓደኛዬ፣ ሰላም ነው?', True, 'ሰላም ነው!'))),
    (4, m(None, 'How do you greet the grandfather politely?', 'Comment salues-tu poliment le grand-père ?', 'ጤና ይስጥልኝ፣ ጋሽ',
          ['ጤና ይስጥልኝ፣ ጋሽ', 'ሰላም ጓደኛዬ', 'ቻው', 'እርስዎም'],
          ex='With an elder use the polite hello and a title: ጋሽ (an older man), እትዬ (an older woman). "ቻው" and "ጓደኛዬ" (my friend) are for friends.',
          exf="Avec un ancien, utilise le bonjour poli et un titre : ጋሽ (un homme âgé), እትዬ (une femme âgée). « ቻው » et « ጓደኛዬ » (mon ami) sont pour les amis.")),
    (8, m(None, 'Meron calls Dawit "አንተ". Why not "እርስዎ"?', "Meron appelle Dawit « አንተ ». Pourquoi pas « እርስዎ » ?", 'He is a boy her age',
          ['He is a boy her age', 'He is an old man', 'He is a stranger', 'He is a teacher'], ['Il a son âge', "C'est un vieil homme", "C'est un inconnu", "C'est un professeur"],
          ex=POLITE[0], exf=POLITE[1])),
    (12, ty(None, 'Gash Tesfaye asks "ሰላም ነው?" Answer: I am fine.', 'Gash Tesfaye demande « ሰላም ነው ? » Réponds : je vais bien.', 'ደህና ነኝ',
            talk=talk('elder', 'ሰላም ነው?', False))),
    (16, act(None, 'እንኳን ደህና መጡ። ይቀመጡ።', 'sit', 'elder', ['stand', 'come', 'water'], 'The grandfather welcomes you and says "ይቀመጡ" = sit down.',
             "Le grand-père t'accueille et dit « ይቀመጡ » = asseyez-vous.")),
])

A = 'am-s1c2-'
C2 = topic(A, [
    ('አባት', 'Father', 'Père', None, None),
    ('እናት', 'Mother', 'Mère', None, None),
    ('አያት', 'Grandparent', 'Grand-parent', '"አያት" = grandfather or grandmother.', "« አያት » = grand-père ou grand-mère."),
    ('ጋሽ', 'Sir (an older man)', 'Monsieur (un homme âgé)', '"ጋሽ" goes before the name of an older man: ጋሽ ተስፋዬ.', "« ጋሽ » se met devant le nom d'un homme âgé : ጋሽ ተስፋዬ."),
    ('እትዬ', 'Madam (an older woman)', 'Madame (une femme âgée)', '"እትዬ" goes before the name of an older woman.', "« እትዬ » se met devant le nom d'une femme âgée."),
    ('አጎት', 'Uncle', 'Oncle', None, None),
    ('አክስት', 'Aunt', 'Tante', None, None),
], [
    (1, m(None, 'An older woman greets you: "ጤና ይስጥልኝ!" What do you answer?', 'Une femme âgée te salue : « ጤና ይስጥልኝ ! » Que réponds-tu ?', 'ጤና ይስጥልኝ፣ እትዬ',
          ['ጤና ይስጥልኝ፣ እትዬ', 'ሰላም ጓደኛዬ', 'ጤና ይስጥልኝ፣ ጋሽ', 'አመሰግናለሁ'],
          ex='Greet back the same way and call an older woman "እትዬ". An older man is "ጋሽ".', exf="Réponds de la même façon et appelle une femme âgée « እትዬ ». Un homme âgé est « ጋሽ »."),
     ),
    (4, m(None, "Dawit's father greets you: \"እንደምን ዋሉ?\" What do you answer?", 'Le père de Dawit te salue : « እንደምን ዋሉ ? » Que réponds-tu ?', 'እግዚአብሔር ይመስገን፣ ጋሽ',
          ['እግዚአብሔር ይመስገን፣ ጋሽ', 'እግዚአብሔር ይመስገን፣ እትዬ', 'ሰላም ጓደኛዬ', 'ደህና እደሩ'])),
    (8, m(None, 'Gash Tesfaye greets you. What do you answer?', 'Gash Tesfaye te salue. Que réponds-tu ?', 'ደህና ነኝ፣ ጋሽ',
          ['ደህና ነኝ፣ ጋሽ', 'ደህና ነኝ፣ ጓደኛዬ', 'እርስዎም', 'ይቅርታ'], talk=talk('elder', 'እንደምን አመሹ? ሰላም ነው?', True, 'በጣም ጥሩ!'))),
    (12, m(None, 'You are sitting and your grandmother walks in. What do you do?', 'Tu es assis et ta grand-mère entre. Que fais-tu ?', 'Stand up, bow a little and greet first',
           ['Stand up, bow a little and greet first', 'Stay seated, say nothing', 'Leave the room', 'Call her by her first name'],
           ["Te lever, t'incliner un peu et saluer en premier", 'Rester assis sans rien dire', 'Quitter la pièce', 'Dire son prénom'],
           ex='The younger person stands up for an elder, bows a little and greets first: "ጤና ይስጥልኝ".',
           exf="Le plus jeune se lève pour un ancien, s'incline un peu et salue en premier : « ጤና ይስጥልኝ »."),
     ),
    (16, m(None, 'You hand Gash Tesfaye a cup of coffee. How do you give it?', 'Tu tends une tasse de café à Gash Tesfaye. Comment la donnes-tu ?', 'With both hands, bowing a little',
           ['With both hands, bowing a little', 'With the left hand', 'You throw it', 'You leave it on the floor'],
           ["Des deux mains, en t'inclinant un peu", 'De la main gauche', 'Tu la lances', 'Tu la poses par terre'],
           ex='Give to an elder with the right hand, the left hand touching your right arm, or with both hands, bowing a little.',
           exf="On donne à un ancien de la main droite, la main gauche touchant le bras droit, ou des deux mains, en s'inclinant un peu.")),
])

A = 'am-s1c3-'
C3 = topic(A, [
    ('ሁላችሁም', 'All of you', 'Vous tous', '"ሁሉ" = all; "ሁላችሁም" = all of you.', "« ሁሉ » = tout ; « ሁላችሁም » = vous tous."),
    ('ሰላም ናችሁ?', 'How are you all?', 'Comment allez-vous tous ?', '"ናችሁ" = you are (many).', "« ናችሁ » = vous êtes (plusieurs)."),
    ('ልሂድ', 'I must go', 'Je dois partir', '"ልሂድ" = let me go: I must go.', "« ልሂድ » = que je parte : je dois partir."),
    ('ደህና ይሁኑ', 'Goodbye (polite)', 'Au revoir (poli)', '"Be well": the polite goodbye.', "« Portez-vous bien » : l'au revoir poli."),
    ('መጣሁ', 'I have come, I am here', 'Je suis venu, me voici', None, None),
    ('ቤት', 'House, home', 'Maison', None, None),
], [
    (1, m(None, 'Gash Tesfaye greets the whole group: "ሰላም ናችሁ? ሁላችሁም!" What do you all answer?', 'Gash Tesfaye salue tout le groupe : « ሰላም ናችሁ ? ሁላችሁም ! » Que répondez-vous ?', 'ደህና ነን',
          ['ደህና ነን', 'ደህና እደሩ', 'ይቅርታ', 'እርስዎም'], ex='"ደህና ነን" = we are fine (ነን = we are).', exf="« ደህና ነን » = nous allons bien (ነን = nous sommes).",
          talk=talk('elder', 'ሰላም ናችሁ? ሁላችሁም!', True, 'በጣም ጥሩ!'))),
    (5, ty(None, 'Say hello to a whole room of people: "ሰላም ሁላችሁም".', 'Dis bonjour à toute une pièce : « ሰላም ሁላችሁም ».', 'ሰላም ሁላችሁም')),
    (9, m(None, 'Meron says "ይቅርታ፣ ልሂድ።" What is happening?', 'Meron dit « ይቅርታ፣ ልሂድ። » Que se passe-t-il ?', 'She is leaving',
          ['She is leaving', 'She is arriving', 'She is eating', 'She is sleeping'], ['Elle part', 'Elle arrive', 'Elle mange', 'Elle dort'],
          talk=talk('woman', 'ይቅርታ፣ ልሂድ።', True, 'ደህና ይሁኑ!'))),
    (13, m(None, "You are leaving Gash Tesfaye's house. What do you say?", 'Tu quittes la maison de Gash Tesfaye. Que dis-tu ?', 'ደህና ይሁኑ',
           ['ደህና ይሁኑ', 'እንኳን ደህና መጡ', 'እንደምን አደሩ', 'ይቀመጡ'],
           ex='"ደህና ይሁኑ" = be well: goodbye, politely.', exf="« ደህና ይሁኑ » = portez-vous bien : au revoir, poliment.")),
    (17, m(None, 'Dawit is back from Addis Ababa: "መጣሁ!" What do you say?', "Dawit revient d'Addis-Abeba : « መጣሁ ! » Que dis-tu ?", 'እንኳን ደህና መጡ',
           ['እንኳን ደህና መጡ', 'ደህና ይሁኑ', 'ደህና እደሩ', 'ይቅርታ'], talk=talk('ugo', 'መጣሁ!', True, 'እንኳን ደህና መጡ!'),
           ex='"እንኳን ደህና መጡ" = welcome. "መጣሁ" = I have come.', exf="« እንኳን ደህና መጡ » = bienvenue. « መጣሁ » = je suis venu.")),
])

A = 'am-s1c4-'
C4 = topic(A, [
    ('ቤተሰብ', 'Family', 'Famille', '"ቤተሰብ" = house + people: the family.', "« ቤተሰብ » = maison + gens : la famille."),
    ('ቤተሰብ ደህና ነው?', 'Is the family well?', 'La famille va bien ?', None, None),
    ('እናትዎ', 'Your mother (polite)', 'Votre mère', '"እናት" = mother, "-ዎ" = your (polite).', "« እናት » = mère, « -ዎ » = votre (poli)."),
    ('ሰላምታ', 'Greetings, regards', 'Salutations', None, None),
    ('አይዞህ', 'Be strong, take heart (to a boy)', 'Courage (à un garçon)', '"አይዞህ" = take heart: when someone is hurt or sad. To a girl: አይዞሽ.',
     "« አይዞህ » = courage : quand quelqu'un a mal ou est triste. À une fille : አይዞሽ."),
    ('ልጆች', 'Children', 'Enfants', '"ልጅ" = a child, "ልጆች" = children.', "« ልጅ » = un enfant, « ልጆች » = des enfants."),
], [
    (1, m(None, 'Gash Tesfaye asks you something. What does he want to know?', 'Gash Tesfaye te demande quelque chose. Que veut-il savoir ?', 'How your family is',
          ['How your family is', 'Your name', 'Where the market is', 'If you are hungry'],
          ['Comment va ta famille', 'Ton nom', 'Où est le marché', 'Si tu as faim'],
          talk=talk('elder', 'ቤተሰብ ደህና ነው?', False, 'ደህና ነው!'))),
    (5, m(None, 'Meron says goodbye: "ለእናትዎ ሰላምታ!" What does she ask?', 'Meron dit au revoir : « ለእናትዎ ሰላምታ ! » Que demande-t-elle ?',
          'To greet your mother for her', ['To greet your mother for her', 'To call your mother', 'To bring your mother', 'To thank your mother'],
          ['De saluer ta mère de sa part', "D'appeler ta mère", "D'amener ta mère", 'De remercier ta mère'],
          talk=talk('woman', 'ለእናትዎ ሰላምታ!', True, 'እሺ!'))),
    (9, m(None, 'Dawit falls and hurts his knee. What do you say?', 'Dawit tombe et se fait mal au genou. Que dis-tu ?', 'አይዞህ',
          ['አይዞህ', 'እንኳን ደህና መጡ', 'እንደምን አደሩ', 'እንሂድ'], ex='"አይዞህ" = take heart: when someone is hurt. "ይቅርታ" = sorry, for your own mistake.',
          exf="« አይዞህ » = courage : quand quelqu'un a mal. « ይቅርታ » = pardon, pour ta propre erreur.")),
    (13, m(None, 'Which word means "family"?', 'Quel mot veut dire « famille » ?', 'ቤተሰብ', ['ቤተሰብ', 'ልጅ', 'ቅርጫት', 'ገበያ'])),
    (17, act(None, 'ውሃ ያምጡ።', 'water', 'elder', ['sit', 'stand', 'come'], 'Bring the grandfather water, with both hands.',
             "Apporte de l'eau au grand-père, des deux mains.")),
])

C5 = revision('am-s1c5-', [C1, C2, C3, C4])

C6 = day('am-s1c6-', [
    (1, m(None, "You arrive at Gash Tesfaye's house in the morning. What do you say?", "Tu arrives chez Gash Tesfaye le matin. Que dis-tu ?", 'እንደምን አደሩ፣ ጋሽ',
          ['እንደምን አደሩ፣ ጋሽ', 'ደህና እደሩ፣ ጋሽ', 'ደህና ይሁኑ፣ ጋሽ', 'ይቅርታ፣ ጋሽ'], talk=talk('elder', 'እንኳን ደህና መጡ!', True))),
    (4, act(None, 'ይቀመጡ።', 'sit', 'elder', ['stand', 'come', 'water'], '"ይቀመጡ" = sit down.', "« ይቀመጡ » = asseyez-vous.")),
    (7, m(None, 'An older woman comes in: "ጤና ይስጥልኝ!" What do you answer?', 'Une femme âgée entre : « ጤና ይስጥልኝ ! » Que réponds-tu ?', 'ጤና ይስጥልኝ፣ እትዬ',
          ['ጤና ይስጥልኝ፣ እትዬ', 'ጤና ይስጥልኝ፣ ጋሽ', 'ሰላም ጓደኛዬ', 'ይቅርታ'])),
    (10, act(None, 'ውሃ ያምጡ።', 'water', 'elder', ['sit', 'come', 'yam'], 'Bring the grandfather water, with both hands.', "Apporte de l'eau au grand-père, des deux mains.")),
    (13, m(None, 'Gash Tesfaye tells you his leg hurts. What do you say?', 'Gash Tesfaye te dit que sa jambe lui fait mal. Que dis-tu ?', 'ይሻልዎታል',
           ['ይሻልዎታል', 'እንኳን ደህና መጡ', 'እንሂድ', 'እንደምን አደሩ'],
           ex='"ይሻልዎታል" = you will get better (polite): what you say to an elder who is unwell.', exf="« ይሻልዎታል » = vous irez mieux (poli) : ce qu'on dit à un ancien souffrant.")),
    (16, act(None, 'ይነሱ።', 'stand', 'elder', ['sit', 'come', 'yam'], '"ይነሱ" = stand up: it is time to go.', "« ይነሱ » = levez-vous : il est l'heure de partir.")),
    (19, m(None, 'You leave. What do you say to Gash Tesfaye?', 'Tu pars. Que dis-tu à Gash Tesfaye ?', 'ደህና ይሁኑ፣ ጋሽ',
           ['ደህና ይሁኑ፣ ጋሽ', 'እንኳን ደህና መጡ፣ ጋሽ', 'ይሻልዎታል፣ ጋሽ', 'እንደምን አደሩ፣ ጋሽ'])),
], [C1, C2, C3, C4])

C7 = boss('am-s1c7-',
          m(None, "The grandfather's respect test. He offers you a cup of coffee. What do you do?", "L'épreuve du respect. Le grand-père t'offre une tasse de café. Que fais-tu ?",
            'Take it with both hands and give thanks', ['Take it with both hands and give thanks', 'Grab it with the left hand, saying nothing', 'Say goodbye and leave', 'Say no'],
            ['La prendre des deux mains et remercier', "L'attraper de la main gauche sans rien dire", 'Dire au revoir et partir', 'Dire non'],
            talk=talk('elder', 'ቡና ይውሰዱ።', True, 'አመሰግናለሁ፣ ጋሽ!')),
          m(None, 'The grandfather smiles: "ጥሩ ልጅ ነዎት!" What does it mean?', "Le grand-père sourit : « ጥሩ ልጅ ነዎት ! » Qu'est-ce que ça veut dire ?", 'You are a good child',
            ['You are a good child', 'You are late', 'You are a drummer', 'You are hungry'],
            ['Tu es un bon enfant', 'Tu es en retard', 'Tu es tambourineur', 'Tu as faim'],
            ex='"ጥሩ ልጅ" = a good child, "ነዎት" = you are (polite). That is you now!',
            exf="« ጥሩ ልጅ » = un bon enfant, « ነዎት » = vous êtes. C'est toi maintenant !",
            talk=talk('elder', 'ጥሩ ልጅ ነዎት!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('am-s1c-1', 'ሰላም and ጤና ይስጥልኝ: everyday and polite', 'ሰላም et ጤና ይስጥልኝ : familier et poli', C1),
      ('am-s1c-2', 'ጋሽ, እትዬ, አያት: greeting elders', 'ጋሽ, እትዬ, አያት : saluer les anciens', C2),
      ('am-s1c-3', 'ሁላችሁም: a group, hello and goodbye', 'ሁላችሁም : un groupe, bonjour et au revoir', C3),
      ('am-s1c-4', 'ቤተሰብ ደህና ነው? Asking after the family', 'ቤተሰብ ደህና ነው ? Demander des nouvelles de la famille', C4),
      ('am-s1c-5', 'Revision: the respect chest', 'Révision : le coffre du respect', C5),
      ('am-s1c-6', 'A visit to Gash Tesfaye', 'Une visite chez Gash Tesfaye', C6),
      ('am-s1c-7', "Gash Tesfaye's respect test", "L'épreuve du respect de Gash Tesfaye", C7)]

if __name__ == '__main__':
    lk.drop_old(['am-vocab-1-1', 'am-vocab-1-2'])
    lk.write(START, END, 1, {1: S1, 2: S2, 3: S3})
