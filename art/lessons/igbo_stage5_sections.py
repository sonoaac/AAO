"""Igbo stage 5 (Nkwọ Market), sections 2-3 (12/09). Section 1 "Clothes, Market Days & the Body" = the original 7 lessons.
Section 2 "Health": not feeling well, where it hurts (body scene), at the clinic, get well soon (Obi scene).
Section 3 "Getting around": transport, near and far, stop / wait / hurry, travelling (road scene).
Re-run:  python art/lessons/igbo_stage5_sections.py        Native review needed for every Igbo line."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('kit', HERE / 'igbo_section_kit.py')
kit = importlib.util.module_from_spec(spec); spec.loader.exec_module(kit)
m, talk, body, obi, road, cloth = kit.m, kit.talk, kit.body, kit.obi, kit.road, kit.cloth
topic, day, revision, boss = kit.topic, kit.day, kit.revision, kit.boss
START, END = '  // >>> stage-5 sections (art/lessons/igbo_stage5_sections.py)', '  // <<< stage-5 sections'
spec2 = importlib.util.spec_from_file_location('st4', HERE / 'igbo_stage4_sections.py')
st4 = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(st4)
AFTER = st4.END

# ══ Section 2: Health ════════════════════════════════════════════════════════════════════════════════════
P = 'ig-s5b1-'
S1 = topic(P, [
    ('Ahụ adịghị m.', "I'm not well.", 'Je ne me sens pas bien.', '"Ahụ" = body: "my body is not (fine)".', '« Ahụ » = corps : « mon corps ne va pas ».'),
    ('Ahụ dị m mma.', "I'm well.", 'Je vais bien.', None, None),
    ('Gịnị na-eme gị?', "What's wrong with you?", "Qu'est-ce que tu as ?", '"Gịnị na-eme gị?" = what is happening to you?', '« Gịnị na-eme gị ? » = qu\'est-ce qui t\'arrive ?'),
    ('ọrịa', 'illness', 'maladie', None, None),
    ('Ọ na-arịa ọrịa.', 'He is sick.', 'Il est malade.', None, None),
    ('ụfụ', 'pain', 'douleur', None, None),
    ('Isi na-afụ m ụfụ.', 'My head hurts.', "J'ai mal à la tête.", '"Na-afụ m ụfụ" = is giving me pain.', '« Na-afụ m ụfụ » = me fait mal.'),
    ('Ndo!', 'Sorry! (sympathy)', 'Désolé ! (compassion)', None, None),
], [
    (1, m(None, 'Ugo sits at the market holding his head. What does he say?', 'Ugo est assis au marché, la tête dans les mains. Que dit-il ?', "I'm not well.",
          ["I'm not well.", "I'm well.", "I'm hungry.", "I'm rich."], ['Je ne me sens pas bien.', 'Je vais bien.', "J'ai faim.", 'Je suis riche.'],
          talk=talk('ugo', 'Ahụ adịghị m.', False, 'Ndo!'))),
    (4, m(None, 'Ask Ugo what is wrong.', "Demande à Ugo ce qu'il a.", 'Gịnị na-eme gị?', ['Gịnị na-eme gị?', 'Ebee ka ị bi?', 'Ị chọrọ achịcha?', 'Afọ ole ka ị dị?'])),
    (8, body(None, 'Isi na-afụ m ụfụ.', 'head', 'ugo', 'Ugo shows where it hurts: tap your head.', 'Ugo montre où il a mal : touche ta tête.')),
    (12, m(None, 'Ugo has a headache. What do you tell him first?', 'Ugo a mal à la tête. Que lui dis-tu d\'abord ?', 'Ndo!', ['Ndo!', 'Daalụ!', 'Ọ mara mma!', 'Ka chi foo!'])),
    (16, obi(None, 'Weta mmiri, ọ ga-enyere ya aka.', 'water', 'woman', ['kola', 'yam', 'dance'], 'Water will help him: bring it.', "L'eau va l'aider : apporte-la.")),
    (20, m(None, 'Later Ugo smiles again. What does he say?', 'Plus tard Ugo sourit de nouveau. Que dit-il ?', "I'm well now!",
           ["I'm well now!", "I'm sick now!", 'My head hurts more!', 'Bring medicine!'], ['Je vais bien maintenant !', 'Je suis malade maintenant !', "J'ai encore plus mal !", 'Apporte des médicaments !'],
           talk=talk('ugo', 'Ahụ dị m mma ugbu a!', True, 'Daalụ Chukwu!'))),
])

P = 'ig-s5b2-'
S2 = topic(P, [
    ('Ebee na-afụ gị ụfụ?', 'Where does it hurt?', 'Où as-tu mal ?', None, None),
    ('Afọ na-afụ m ụfụ.', 'My belly hurts.', "J'ai mal au ventre.", None, None),
    ('Ntị na-afụ m ụfụ.', 'My ear hurts.', "J'ai mal à l'oreille.", None, None),
    ('Ụkwụ na-afụ m ụfụ.', 'My leg hurts.', "J'ai mal à la jambe.", None, None),
    ('Anya na-afụ m ụfụ.', 'My eye hurts.', "J'ai mal à l'œil.", None, None),
    ('Aka na-afụ m ụfụ.', 'My hand hurts.', "J'ai mal à la main.", None, None),
    ('ebe a', 'here', 'ici', None, None),
    ('Ọ na-afụ m ụfụ ebe a.', 'It hurts here.', "J'ai mal ici.", None, None),
], [
    (1, body(None, 'Afọ na-afụ m ụfụ.', 'belly', 'woman', 'Adaeze ate too much at the market: her belly.', 'Adaeze a trop mangé au marché : son ventre.')),
    (4, body(None, 'Ntị na-afụ m ụfụ.', 'ear', 'ugo', 'Ugo\'s ear hurts.', "Ugo a mal à l'oreille.")),
    (8, body(None, 'Ụkwụ na-afụ m ụfụ. Agara m ije.', 'leg', 'elder', 'Ichie walked far: his leg ("agara m ije" = I walked).', 'Ichie a beaucoup marché : sa jambe (« agara m ije » = j\'ai marché).')),
    (11, m(None, 'Obinna fell while dancing. Ask him where it hurts.', "Obinna est tombé en dansant. Demande-lui où il a mal.", 'Ebee na-afụ gị ụfụ?',
           ['Ebee na-afụ gị ụfụ?', 'Gịnị bụ nke a?', 'Ebee ka ị na-aga?', 'Ị nwere ego?'], talk=talk('obinna', 'Aka m! Aka na-afụ m ụfụ!', False, 'Ndo!'))),
    (14, body(None, 'Aka na-afụ m ụfụ.', 'hand', 'obinna', "Obinna's hand.", "La main d'Obinna.")),
    (17, body(None, 'Anya na-afụ m ụfụ. Uzuzu batara ya.', 'eye', 'woman', 'Dust got in her eye ("uzuzu" = dust).', 'De la poussière dans son œil (« uzuzu » = poussière).')),
    (20, body(None, 'Isi m… ọ na-afụ m ụfụ ebe a.', 'head', 'elder', 'Ichie points at his head.', 'Ichie montre sa tête.')),
])

P = 'ig-s5b3-'
S3 = topic(P, [
    ('ụlọ ọgwụ', 'clinic, hospital', 'clinique, hôpital', '"Ụlọ ọgwụ" = house of medicine.', '« Ụlọ ọgwụ » = maison des médicaments.'),
    ('ọgwụ', 'medicine', 'médicament', None, None),
    ('dọkịta', 'doctor', 'médecin', None, None),
    ('Ṅụọ ọgwụ a.', 'Take (drink) this medicine.', 'Prends (bois) ce médicament.', None, None),
    ('ugboro atọ n\'ụbọchị', 'three times a day', 'trois fois par jour', '"Ugboro" = times.', '« Ugboro » = fois.'),
    ('Gaa ụlọ ọgwụ.', 'Go to the clinic.', 'Va à la clinique.', None, None),
    ('Kemgbe ole?', 'Since when? (How long?)', 'Depuis quand ?', None, None),
    ('kemgbe ụnyaahụ', 'since yesterday', 'depuis hier', None, None),
], [
    (1, m(None, "Adaeze's belly still hurts. What does Ichie tell her?", "Adaeze a toujours mal au ventre. Que lui dit Ichie ?", 'Go to the clinic.',
          ['Go to the clinic.', 'Go to the market.', 'Go and dance.', 'Go to school.'], ['Va à la clinique.', 'Va au marché.', 'Va danser.', "Va à l'école."],
          talk=talk('elder', 'Gaa ụlọ ọgwụ, nwa m.', False, 'Ọ dị mma.'))),
    (4, road(None, "Ụlọ ọgwụ dị n'aka nri.", 'right', 'The clinic is on the right.', 'La clinique est à droite.')),
    (8, m(None, 'The doctor asks: "Kemgbe ole?" Adaeze answers…', 'Le médecin demande : « Kemgbe ole ? » Adaeze répond…', 'kemgbe ụnyaahụ',
          ['kemgbe ụnyaahụ', 'ugboro atọ', 'ụlọ ọgwụ', 'ọ dị mma'], ex='"Kemgbe ụnyaahụ" = since yesterday.', exf='« Kemgbe ụnyaahụ » = depuis hier.')),
    (11, body(None, 'Gosi m ebe na-afụ gị ụfụ.', 'belly', 'woman', '"Gosi m" = show me: Adaeze shows her belly.', '« Gosi m » = montre-moi : Adaeze montre son ventre.')),
    (15, m(None, 'The doctor gives medicine. "Ugboro atọ n\'ụbọchị" means…', 'Le médecin donne un médicament. « Ugboro atọ n\'ụbọchị » veut dire…', 'three times a day',
           ['three times a day', 'three days a week', 'once at night', 'three bottles'], ['trois fois par jour', 'trois jours par semaine', 'une fois le soir', 'trois bouteilles'])),
    (18, obi(None, 'Weta mmiri ka ọ ṅụọ ọgwụ.', 'water', 'woman', ['kola', 'yam', 'sit'], 'Water to take the medicine with.', "De l'eau pour prendre le médicament.")),
    (20, m(None, 'Adaeze thanks the doctor. What does she say?', 'Adaeze remercie le médecin. Que dit-elle ?', 'Daalụ, dọkịta.',
           ['Daalụ, dọkịta.', 'Ndo, dọkịta.', 'Gaa ụlọ ọgwụ.', 'Ṅụọ ọgwụ a.'])),
])

P = 'ig-s5b4-'
S4 = topic(P, [
    ('Gbakee ngwa ngwa!', 'Get well soon!', 'Bon rétablissement !', '"Gbakee" = recover, "ngwa ngwa" = quickly.', '« Gbakee » = guéris, « ngwa ngwa » = vite.'),
    ('ngwa ngwa', 'quickly', 'vite', None, None),
    ('Zuo ike.', 'Rest.', 'Repose-toi.', '"Zuo ike" = rest your strength.', '« Zuo ike » = repose ta force.'),
    ('Dina ala.', 'Lie down.', 'Allonge-toi.', None, None),
    ('Ọ ka mma.', 'It is better (improving).', 'Ça va mieux.', None, None),
    ('Chukwu ga-eme ya.', 'God will do it (it will be fine).', 'Dieu le fera (ça ira).', None, None),
    ('Ị ka na-arịa ọrịa?', 'Are you still sick?', 'Es-tu encore malade ?', '"Ka" = still.', '« Ka » = encore.'),
    ('Ahụ adịghị ya.', "She isn't well.", "Elle ne va pas bien.", None, None),
], [
    (1, m(None, 'You visit Adaeze at home. What do you wish her?', 'Tu rends visite à Adaeze chez elle. Que lui souhaites-tu ?', 'Gbakee ngwa ngwa!',
          ['Gbakee ngwa ngwa!', 'Ka chi foo!', 'Ụbọchị ọmụmụ ọma!', 'Ọ dị oke ọnụ!'], talk=talk('ada', 'Daalụ maka ịbịa.', True, 'Gbakee ngwa ngwa!'))),
    (5, obi(None, 'Nọdụ ala, zuo ike.', 'sit', 'woman', ['stand', 'dance', 'come'], 'Sit and rest with her.', 'Assieds-toi et repose-toi avec elle.')),
    (9, obi(None, 'Weta mmiri ka m ṅụọ.', 'water', 'woman', ['kola', 'yam', 'basket'], 'She is thirsty: bring water.', 'Elle a soif : apporte de l\'eau.', seated=True)),
    (13, m(None, 'Ask Adaeze if she is still sick.', 'Demande à Adaeze si elle est encore malade.', 'Ị ka na-arịa ọrịa?',
           ['Ị ka na-arịa ọrịa?', 'Ebee na-afụ gị ụfụ?', 'Gịnị ka ị chọrọ?', 'Afọ ole ka ị dị?'])),
    (16, m(None, 'Adaeze answers: "Ọ ka mma." She means…', 'Adaeze répond : « Ọ ka mma. » Elle veut dire…', "It's getting better.",
           ["It's getting better.", "It's worse.", "It's finished.", "It's expensive."], ['Ça va mieux.', "C'est pire.", "C'est fini.", "C'est cher."])),
    (20, obi(None, 'Bilie, ka anyị gaa ahịa echi!', 'stand', 'woman', ['sit', 'kola', 'water'], 'She feels better: "let us go to the market tomorrow!"', 'Elle va mieux : « allons au marché demain ! »', seated=True)),
])

P = 'ig-s5b6-'
SD = day(P, [
    (1, m(None, 'Nkwọ day. Ichie walked far and sits down tired. What does he say?', 'Jour de Nkwọ. Ichie a beaucoup marché et s\'assied, fatigué. Que dit-il ?',
          'My leg hurts.', ['My leg hurts.', 'My head is fine.', 'I want bread.', 'I am rich.'], ["J'ai mal à la jambe.", 'Ma tête va bien.', 'Je veux du pain.', 'Je suis riche.'],
          talk=talk('elder', 'Ụkwụ na-afụ m ụfụ.', False, 'Ndo, Nna anyị!'))),
    (4, body(None, 'Ụkwụ m. Ọ na-afụ m ụfụ ebe a.', 'leg', 'elder', 'Show Ichie\'s sore leg.', 'Montre la jambe d\'Ichie.')),
    (7, obi(None, 'Weta mmiri.', 'water', 'elder', ['kola', 'yam', 'dance'], 'Water for Ichie.', "De l'eau pour Ichie.")),
    (10, m(None, 'Ichie should see the doctor. What do you say?', 'Ichie devrait voir le médecin. Que dis-tu ?', 'Gaa ụlọ ọgwụ.',
           ['Gaa ụlọ ọgwụ.', 'Gbaa egwu.', 'Zụta achịcha.', 'Gụọ akwụkwọ.'])),
    (13, road(None, "Ụlọ ọgwụ dị n'aka nri. Gaa!", 'right', 'Show Ugo the way to the clinic.', 'Montre à Ugo le chemin de la clinique.')),
    (16, m(None, 'The doctor says to rest. What does he tell Ichie?', 'Le médecin dit de se reposer. Que dit-il à Ichie ?', 'Zuo ike.', ['Zuo ike.', 'Gbaa ọsọ.', 'Bilie!', 'Ree ji.'])),
    (19, obi(None, 'Nọdụ ala, zuo ike.', 'sit', 'elder', ['stand', 'come', 'dance'], 'Sit with Ichie while he rests.', "Assieds-toi avec Ichie pendant qu'il se repose.")),
], [S1, S2, S3, S4])
SR = revision('ig-s5br-', [S1, S2, S3, S4])
SB = boss('ig-s5bf-',
          m(None, 'The clinic test. The doctor asks you to help. What does she ask a patient first?', "L'épreuve de la clinique. La médecin te demande d'aider. Que demande-t-elle d'abord ?",
            'Where does it hurt?', ['Where does it hurt?', 'What do you sell?', 'How much is it?', 'Where are you going?'],
            ['Où as-tu mal ?', 'Que vends-tu ?', 'Combien ça coûte ?', 'Où vas-tu ?'], talk=talk('ada', 'Ebee na-afụ gị ụfụ?', False, 'Ọ dị mma!')),
          m(None, 'You helped every patient. What does the doctor say?', 'Tu as aidé chaque patient. Que dit la médecin ?', 'You would make a good doctor!',
            ['You would make a good doctor!', 'You are sick!', 'Go home and sleep!', 'You broke my leg!'],
            ['Tu ferais un bon médecin !', 'Tu es malade !', 'Rentre dormir !', 'Tu m\'as cassé la jambe !'],
            ex='"Ị ga-abụ ezigbo dọkịta!" = you will be a good doctor!', exf='« Ị ga-abụ ezigbo dọkịta ! » = tu seras un bon médecin !'),
          [S1, S2, S3, S4], SD)

# ══ Section 3: Getting around ════════════════════════════════════════════════════════════════════════════
P = 'ig-s5c1-'
T1 = topic(P, [
    ('ụgbọ ala', 'car, bus', 'voiture, bus', '"Ụgbọ" = vehicle, "ala" = ground: a vehicle on the ground.', '« Ụgbọ » = véhicule, « ala » = sol : un véhicule sur le sol.'),
    ('ụgbọ mmiri', 'boat, ship', 'bateau', '"Ụgbọ mmiri" = vehicle of water.', '« Ụgbọ mmiri » = véhicule de l\'eau.'),
    ('ụgbọ elu', 'aeroplane', 'avion', '"Ụgbọ elu" = vehicle of the sky (up).', '« Ụgbọ elu » = véhicule du ciel (en haut).'),
    ('okada', 'motorbike taxi', 'moto-taxi', 'Nigerians call a motorbike taxi "okada".', 'Au Nigeria, une moto-taxi s\'appelle « okada ».'),
    ('keke', 'tricycle taxi', 'tricycle-taxi', None, None),
    ('ije ụkwụ', 'on foot (walking)', 'à pied', None, None),
    ('A na m eji ụgbọ ala aga.', 'I go by car.', 'Je vais en voiture.', '"Eji … aga" = go using….', '« Eji … aga » = aller en utilisant….'),
    ('Ọ bụ ije ụkwụ.', "It's on foot.", "C'est à pied.", None, None),
], [
    (1, m(None, 'A big noise in the sky over Nkwọ. Ugo points up. What is it?', 'Un grand bruit dans le ciel au-dessus de Nkwọ. Ugo montre en haut. Qu\'est-ce que c\'est ?', 'ụgbọ elu',
          ['ụgbọ elu', 'ụgbọ mmiri', 'keke', 'okada'], talk=talk('ugo', 'Lee ụgbọ elu!', True, 'Ọ dị elu!'))),
    (5, m(None, 'How does Adaeze go to Onitsha market, far away?', "Comment Adaeze va-t-elle au marché d'Onitsha, loin d'ici ?", 'ụgbọ ala',
          ['ụgbọ ala', 'ụgbọ mmiri', 'ụgbọ elu', 'ije ụkwụ'], talk=talk('ada', 'A na m eji ụgbọ ala aga.', False, 'Ọ dị mma!'))),
    (9, road(None, "Okada nọ n'ihu. Gaa n'ihu!", 'straight', 'The okada stand is straight ahead.', 'Les okadas attendent tout droit.')),
    (13, m(None, 'The school is close. How does Ugo go?', "L'école est proche. Comment Ugo y va-t-il ?", 'Ọ bụ ije ụkwụ.',
           ['Ọ bụ ije ụkwụ.', 'A na m eji ụgbọ elu aga.', 'Ụgbọ mmiri.', 'Okada ọhụrụ.'])),
    (16, road(None, "Keke nọ n'aka ekpe.", 'left', 'The keke waits on the left.', 'Le keke attend à gauche.')),
    (20, m(None, 'Obinna wants to cross the Niger river. What does he take?', 'Obinna veut traverser le fleuve Niger. Que prend-il ?', 'ụgbọ mmiri',
           ['ụgbọ mmiri', 'keke', 'okada', 'ụgbọ ala'], ex='A boat ("ụgbọ mmiri") crosses the river.', exf='Un bateau (« ụgbọ mmiri ») traverse le fleuve.')),
])

P = 'ig-s5c2-'
T2 = topic(P, [
    ('Ọ dị nso.', 'It is near.', "C'est près.", None, None),
    ('Ọ dị anya.', 'It is far.', "C'est loin.", '"Anya" = eye, and "ọ dị anya" = it is far (as far as the eye sees).', '« Anya » = œil, et « ọ dị anya » = c\'est loin (aussi loin que l\'œil voit).'),
    ('nso', 'near', 'près', None, None),
    ('Ọ dị anya ebe a?', 'Is it far from here?', "C'est loin d'ici ?", None, None),
    ('Mba, ọ dị nso.', "No, it's near.", "Non, c'est près.", None, None),
    ('Ọ dị anya nke ukwuu.', 'It is very far.', "C'est très loin.", None, None),
    ('n\'akụkụ', 'beside, next to', 'à côté de', None, None),
    ('Ọ nọ n\'akụkụ ahịa.', "It's next to the market.", "C'est à côté du marché.", None, None),
], [
    (1, m(None, 'Ask Adaeze if the clinic is far from here.', 'Demande à Adaeze si la clinique est loin d\'ici.', 'Ọ dị anya ebe a?',
          ['Ọ dị anya ebe a?', 'Ọ dị oke ọnụ?', 'Ị chọrọ ya?', 'Ọ bụ nke gị?'], talk=talk('ada', 'Mba, ọ dị nso.', True, 'Daalụ!'))),
    (5, road(None, "Ọ dị nso. Ọ nọ n'akụkụ ahịa, n'ihu.", 'straight', 'Near, next to the market: straight on.', 'Près, à côté du marché : tout droit.')),
    (9, m(None, 'Lagos is a whole day by bus. Ugo says…', 'Lagos est à une journée de bus. Ugo dit…', "It's very far!",
          ["It's very far!", "It's very near!", "It's next to the market!", "It's on foot!"], ["C'est très loin !", "C'est très près !", "C'est à côté du marché !", "C'est à pied !"],
          talk=talk('ugo', 'Lagos dị anya nke ukwuu!', False, 'Ee!'))),
    (13, road(None, "Ụlọ dị nso, n'aka ekpe.", 'left', 'Home is near, on the left.', 'La maison est près, à gauche.')),
    (17, road(None, "Ụlọ akwụkwọ dị anya. Gaa n'aka nri.", 'right', 'The school is far: to the right.', "L'école est loin : à droite.")),
    (20, m(None, 'Ichie laughs: "Ọ dị nso ma ọ bụrụ na i nwere okada!" What does he mean?', 'Ichie rit : « Ọ dị nso ma ọ bụrụ na i nwere okada ! » Que veut-il dire ?',
           "It's near if you have an okada!", ["It's near if you have an okada!", "It's far if you walk fast!", 'Okadas are slow!', 'Never take an okada!'],
           ["C'est près si tu as une okada !", "C'est loin si tu marches vite !", 'Les okadas sont lentes !', 'Ne prends jamais d\'okada !'],
           ex='"Ma ọ bụrụ na" = if.', exf='« Ma ọ bụrụ na » = si.')),
])

P = 'ig-s5c3-'
T3 = topic(P, [
    ('Kwụsị!', 'Stop!', 'Arrête !', None, None),
    ('Chere m!', 'Wait for me!', 'Attends-moi !', None, None),
    ('Gaa ngwa ngwa!', 'Go quickly!', 'Va vite !', None, None),
    ('Jiri nwayọọ!', 'Go slowly! Take care!', 'Doucement ! Fais attention !', '"Jiri nwayọọ" = go gently, take care.', '« Jiri nwayọọ » = vas-y doucement, fais attention.'),
    ('Kwụsị ebe a.', 'Stop here.', 'Arrête-toi ici.', 'What you tell the okada or keke driver.', "Ce que tu dis au chauffeur d'okada ou de keke."),
    ('Tụgharịa azụ!', 'Turn back!', 'Fais demi-tour !', None, None),
    ('Ọ dị mma, jee!', 'OK, go on!', "D'accord, vas-y !", None, None),
    ('Lee anya!', 'Look out! Be careful!', 'Attention ! Regarde bien !', None, None),
], [
    (1, m(None, 'You ride an okada. You have reached the market. What do you tell the driver?', "Tu es sur une okada. Tu es arrivé au marché. Que dis-tu au conducteur ?", 'Kwụsị ebe a.',
          ['Kwụsị ebe a.', 'Gaa ngwa ngwa!', 'Tụgharịa azụ!', 'Chere m!'])),
    (5, road(None, "Tụgharịa azụ! Ị chefuru akpa gị.", 'back', 'Turn back: you forgot your bag ("chefuru" = forgot).', 'Fais demi-tour : tu as oublié ton sac (« chefuru » = oublié).')),
    (9, m(None, 'The keke driver goes too fast. What does Ichie say?', 'Le chauffeur du keke va trop vite. Que dit Ichie ?', 'Go slowly!',
          ['Go slowly!', 'Go quickly!', 'Turn back!', 'Wait for me!'], ['Doucement !', 'Va vite !', 'Fais demi-tour !', 'Attends-moi !'],
          talk=talk('elder', 'Jiri nwayọọ!', False, 'Ndo, Nna anyị!'))),
    (13, road(None, "Ugo, chere m! Gaa n'ihu nwayọọ.", 'straight', 'Adaeze catches up: straight on, slowly.', 'Adaeze te rattrape : tout droit, doucement.')),
    (17, m(None, 'A car is coming! What do you shout to Ugo?', 'Une voiture arrive ! Que cries-tu à Ugo ?', 'Lee anya!', ['Lee anya!', 'Zuo ike!', 'Ọ dị mma, jee!', 'Kwụsị ebe a.'])),
    (20, road(None, "Ọ dị mma, jee! Gaa n'aka nri.", 'right', 'The road is clear: go right.', 'La route est libre : va à droite.')),
])

P = 'ig-s5c4-'
T4 = topic(P, [
    ('njem', 'journey, trip', 'voyage', None, None),
    ('Njem ọma!', 'Safe journey!', 'Bon voyage !', None, None),
    ('A na m aga Enugu.', 'I am going to Enugu.', 'Je vais à Enugu.', None, None),
    ('Olee ụgbọ na-aga Enugu?', 'Which bus goes to Enugu?', 'Quel bus va à Enugu ?', None, None),
    ('ọdụ ụgbọ ala', 'bus station, motor park', 'gare routière', '"Ọdụ" = stop, station.', '« Ọdụ » = arrêt, station.'),
    ('Abịala m!', 'I have arrived!', 'Je suis arrivé !', None, None),
    ('Ị rutere?', 'Did you arrive (safely)?', 'Tu es bien arrivé ?', None, None),
    ('Lọta nke ọma!', 'Come back safely!', 'Reviens bien !', None, None),
], [
    (1, m(None, 'Obinna is travelling to Enugu. What does he say?', 'Obinna part pour Enugu. Que dit-il ?', 'I am going to Enugu.',
          ['I am going to Enugu.', 'I have arrived in Enugu.', 'I live in Enugu.', 'I sell Enugu.'], ['Je vais à Enugu.', 'Je suis arrivé à Enugu.', "J'habite à Enugu.", 'Je vends Enugu.'],
          talk=talk('obinna', 'A na m aga Enugu!', True, 'Njem ọma!'))),
    (4, m(None, 'What do you wish Obinna?', 'Que souhaites-tu à Obinna ?', 'Njem ọma!', ['Njem ọma!', 'Gbakee ngwa ngwa!', 'Ka chi foo!', 'Ụbọchị ọmụmụ ọma!'])),
    (8, road(None, "Ọdụ ụgbọ ala dị n'ihu.", 'straight', 'The motor park is straight ahead.', 'La gare routière est tout droit.')),
    (12, m(None, 'At the motor park, ask which bus goes to Enugu.', 'À la gare routière, demande quel bus va à Enugu.', 'Olee ụgbọ na-aga Enugu?',
           ['Olee ụgbọ na-aga Enugu?', 'Ebee ka ị bi?', 'Ọ dị oke ọnụ?', 'Gịnị na-eme gị?'])),
    (16, m(None, 'Next day Obinna calls. What does he say?', 'Le lendemain Obinna appelle. Que dit-il ?', 'I have arrived!',
           ['I have arrived!', 'I am lost!', 'I am going!', 'I am sick!'], ['Je suis arrivé !', 'Je suis perdu !', 'Je pars !', 'Je suis malade !'],
           talk=talk('obinna', 'Abịala m!', True, 'Daalụ Chukwu!'))),
    (20, m(None, 'When Obinna leaves Enugu, what do you tell him?', 'Quand Obinna quittera Enugu, que lui diras-tu ?', 'Lọta nke ọma!',
           ['Lọta nke ọma!', 'Abịala m!', 'Kwụsị ebe a.', 'Ọ dị anya.'])),
])

P = 'ig-s5c6-'
TD = day(P, [
    (1, m(None, 'Early Nkwọ morning. Ugo is late. What do you shout?', 'Tôt le matin de Nkwọ. Ugo est en retard. Que cries-tu ?', 'Go quickly!',
          ['Go quickly!', 'Go slowly!', 'Stop here!', 'Turn back!'], ['Va vite !', 'Doucement !', 'Arrête-toi ici !', 'Fais demi-tour !'],
          talk=talk('ugo', 'Chere m!', False, 'Gaa ngwa ngwa!'))),
    (4, road(None, "Ahịa dị n'ihu. Gaa ngwa ngwa!", 'straight', 'Straight to the market, quickly.', 'Tout droit au marché, vite.')),
    (7, cloth(None, 'A na m aga Enugu echi. Nye m akpa.', 'bag', 'ugo', ['uwe', 'okpu', 'akwa'], 'A bag for the trip.', 'Un sac pour le voyage.')),
    (10, cloth(None, 'Were ego. Njem ọma!', 'money', 'ugo', ['bag', 'shoes', 'ichafu'], 'Take his money and wish him a safe journey.', 'Prends son argent et souhaite-lui bon voyage.')),
    (13, road(None, "Ọdụ ụgbọ ala dị n'aka nri.", 'right', 'Walk him to the motor park.', "Accompagne-le à la gare routière.")),
    (16, m(None, 'The bus leaves. What do you call after Ugo?', 'Le bus part. Que cries-tu à Ugo ?', 'Lọta nke ọma!', ['Lọta nke ọma!', 'Kwụsị!', 'Chere m!', 'Ọ dị nso.'])),
    (19, road(None, "Ugbu a, laa n'ụlọ. Gaa n'aka ekpe.", 'left', 'Now go home: left.', 'Maintenant rentre : à gauche.')),
], [T1, T2, T3, T4])
TR = revision('ig-s5cr-', [T1, T2, T3, T4])
TB = boss('ig-s5cf-',
          m(None, 'The travel test. A stranger asks you the way to the motor park. What does he ask?', "L'épreuve du voyage. Un inconnu te demande le chemin de la gare routière. Que demande-t-il ?",
            'Is the motor park far?', ['Is the motor park far?', 'Is the motor park cheap?', 'Is the motor park yours?', 'Is the motor park sick?'],
            ['La gare routière est loin ?', 'La gare routière est bon marché ?', "La gare routière est à toi ?", 'La gare routière est malade ?'],
            ex='"Ọdụ ụgbọ ala dị anya?" = is the motor park far?', exf='« Ọdụ ụgbọ ala dị anya ? » = la gare routière est loin ?'),
          m(None, 'You found every way. What does Ichie say?', 'Tu as trouvé tous les chemins. Que dit Ichie ?', 'You know every road!',
            ['You know every road!', 'You are always lost!', 'Stay at home!', 'Buy a plane!'],
            ['Tu connais toutes les routes !', 'Tu te perds toujours !', 'Reste à la maison !', 'Achète un avion !'],
            ex='"Ị ma ụzọ niile!" = you know every road!', exf='« Ị ma ụzọ niile ! » = tu connais toutes les routes !'),
          [T1, T2, T3, T4], TD)

SECTIONS = {
    2: [('ig-s5b-1', 'Ahụ adịghị m: not feeling well', 'Ahụ adịghị m : pas bien', S1),
        ('ig-s5b-2', 'Ebee na-afụ gị ụfụ? Where it hurts', 'Ebee na-afụ gị ụfụ ? Où as-tu mal', S2),
        ('ig-s5b-3', 'Ụlọ ọgwụ: at the clinic', 'Ụlọ ọgwụ : à la clinique', S3),
        ('ig-s5b-4', 'Gbakee ngwa ngwa: get well soon', 'Gbakee ngwa ngwa : bon rétablissement', S4),
        ('ig-s5b-5', 'Revision: the medicine chest', 'Révision : le coffre à pharmacie', SR),
        ('ig-s5b-6', 'A sore leg on Nkwọ day', 'Une jambe douloureuse le jour de Nkwọ', SD),
        ('ig-s5b-7', 'The clinic test', "L'épreuve de la clinique", SB)],
    3: [('ig-s5c-1', 'Ụgbọ ala, okada, keke: transport', 'Ụgbọ ala, okada, keke : les transports', T1),
        ('ig-s5c-2', 'Nso na anya: near and far', 'Nso na anya : près et loin', T2),
        ('ig-s5c-3', 'Kwụsị! Stop, wait, hurry', 'Kwụsị ! Arrête, attends, vite', T3),
        ('ig-s5c-4', 'Njem ọma: a journey', 'Njem ọma : un voyage', T4),
        ('ig-s5c-5', 'Revision: the travel chest', 'Révision : le coffre du voyage', TR),
        ('ig-s5c-6', 'Off to Enugu', 'En route pour Enugu', TD),
        ('ig-s5c-7', 'The travel test', "L'épreuve du voyage", TB)],
}
CAST2 = [('ugo', 'Ahụ adịghị m.', "I'm not well.", 'Je ne me sens pas bien.', 'Say how you feel', 'Dis comment tu te sens'),
         ('ada', 'Afọ na-afụ m ụfụ.', 'My belly hurts.', "J'ai mal au ventre.", 'Show where it hurts', 'Montre où tu as mal'),
         ('ichie', 'Gaa ụlọ ọgwụ.', 'Go to the clinic.', 'Va à la clinique.', 'At the clinic', 'À la clinique'),
         ('ada', 'Daalụ maka ịbịa.', 'Thanks for coming.', "Merci d'être venu.", 'Get well soon', 'Bon rétablissement'),
         (None, 'Meghee akpati!', 'Open the chest!', 'Ouvre le coffre !', 'Revise the health words', 'Révise les mots de la santé'),
         ('ichie', 'Ụkwụ na-afụ m ụfụ.', 'My leg hurts.', "J'ai mal à la jambe.", 'Help Ichie on Nkwọ day', 'Aide Ichie le jour de Nkwọ'),
         ('ada', 'Ebee na-afụ gị ụfụ?', 'Where does it hurt?', 'Où as-tu mal ?', 'Pass the clinic test', "Réussis l'épreuve de la clinique")]
CAST3 = [('ugo', 'Lee ụgbọ elu!', 'Look, a plane!', 'Regarde, un avion !', 'Cars, okadas and kekes', 'Voitures, okadas et kekes'),
         ('ada', 'Mba, ọ dị nso.', "No, it's near.", "Non, c'est près.", 'Near and far', 'Près et loin'),
         ('ichie', 'Jiri nwayọọ!', 'Go slowly!', 'Doucement !', 'Stop, wait, hurry', 'Arrête, attends, vite'),
         ('obinna', 'A na m aga Enugu!', 'I am going to Enugu!', 'Je vais à Enugu !', 'A journey', 'Un voyage'),
         (None, 'Meghee akpati!', 'Open the chest!', 'Ouvre le coffre !', 'Revise the travel words', 'Révise les mots du voyage'),
         ('ugo', 'Chere m!', 'Wait for me!', 'Attends-moi !', 'Off to Enugu', 'En route pour Enugu'),
         ('ichie', 'Ị ma ụzọ?', 'Do you know the way?', 'Connais-tu le chemin ?', 'Pass the travel test', "Réussis l'épreuve du voyage")]

if __name__ == '__main__':
    kit.write(START, END, AFTER, 5, SECTIONS)
    kit.casts(5, 2, CAST2)
    kit.casts(5, 3, CAST3)
