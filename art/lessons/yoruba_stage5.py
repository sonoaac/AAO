"""Yoruba stage 5, Ọjà (the market): 3 sections x 7 lessons (12/11, notes/yoruba-plan.md).
  1 At the market (cloth stall, days of the week + the old four-day market week, bargaining, the body)
  2 Health (ara mi kò yá, where it hurts on your own character, the clinic, get well)
  3 Getting around (ọkọ̀ / ọkadà / dánfó / kẹ̀kẹ́, near / far on the crossroads, stop / wait, fares, safe journey)
Scenes: cloth stall, body (the learner's avatar), crossroads, shop (paying). Run AFTER yoruba_stage4.py:
  python art/lessons/yoruba_stage5.py
Days: seven-day names (Àìkú ... Àbámẹ́ta) from the Yoruba calendar sources; the four-day week's deity order varies by
source, so only the idea is taught. Every line needs native review."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('yk', HERE / 'yoruba_kit.py')
yk = importlib.util.module_from_spec(spec); spec.loader.exec_module(yk)
spec4 = importlib.util.spec_from_file_location('y4', HERE / 'yoruba_stage4.py')
y4 = importlib.util.module_from_spec(spec4); spec4.loader.exec_module(y4)
m, ty, talk, road, WHO = yk.m, yk.ty, yk.talk, yk.road, yk.WHO
topic, day, revision, boss = yk.topic, yk.day, yk.revision, yk.boss
cloth, pay, shop = y4.cloth, y4.pay, y4.shop
START, END = '  // >>> stage-5 (art/lessons/yoruba_stage5.py)', '  // <<< stage-5'

# labels must match BODY_PARTS in src/features/lessons/BodyScene.tsx (same as igbo_stage5.py)
BP = {'head': ('Head', 'Tête'), 'eye': ('Eyes', 'Yeux'), 'nose': ('Nose', 'Nez'), 'mouth': ('Mouth', 'Bouche'), 'ear': ('Ear', 'Oreille'),
      'hand': ('Hand', 'Main'), 'belly': ('Belly', 'Ventre'), 'leg': ('Leg and foot', 'Jambe et pied')}


def body(i, line, goal, npc, ex, exf):
    others = [k for k in BP if k != goal][:3]
    keys = sorted([goal] + others, key=list(BP).index)
    return m(i, f'Do what {WHO[npc]} says: "{line}"', f'Fais ce que dit {WHO[npc]} : « {line} »', BP[goal][0],
             [BP[k][0] for k in keys], [BP[k][1] for k in keys], BP[goal][1], ex, exf,
             act={'scene': 'body', 'line': line, 'npc': npc})


# ══ Section 1: at the market ══════════════════════════════════════════════════════════════════════════════════
A = 'yo-k5a1-'
A1 = topic(A, [
    ('Ọjà', 'Market', 'Marché', None, None),
    ('Ìró', 'Wrapper (skirt cloth)', 'Pagne', None, None),
    ('Bùbá', 'Loose top, blouse', 'Blouse ample', None, None),
    ('Ṣòkòtò', 'Trousers', 'Pantalon', None, None),
    ('Aró', 'Indigo dye', 'Teinture indigo', '"Aró" = the indigo dye that makes àdìrẹ blue.', "« Aró » = la teinture indigo qui rend l'àdìrẹ bleu."),
    ('Oníṣọ̀ọ́', 'Cloth seller', 'Marchand de tissus', None, None),
    ('Èrò', 'Crowd, people', 'Foule, gens', None, None),
], [
    (1, m(None, 'The Ọjà is full of people. Bísí says "Èrò pọ̀ lónìí!" What does she mean?', "L'Ọjà est plein de monde. Bísí dit « Èrò pọ̀ lónìí ! » Que veut-elle dire ?",
          'There is a big crowd today', ['There is a big crowd today', 'The market is closed', 'It is raining today', 'Everything is cheap'],
          ['Il y a foule aujourd\'hui', 'Le marché est fermé', 'Il pleut aujourd\'hui', 'Tout est bon marché'], talk=talk('woman', 'Èrò pọ̀ lónìí!', True, 'Ó dáa!'),
          ex='"Èrò" = crowd, "pọ̀" = be many.', exf="« Èrò » = foule, « pọ̀ » = être nombreux.")),
    (4, cloth(None, 'Ẹ jọ̀ọ́, fún mi ní aṣọ àdìrẹ yẹn.', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], 'You help the cloth seller. Give the àdìrẹ.', "Tu aides la marchande de tissus. Donne l'àdìrẹ.")),
    (7, cloth(None, 'Mo fẹ́ bùbá tuntun.', 'uwe', 'ugo', ['akwa', 'shoes', 'ichafu'], '"Bùbá" = the loose top men and women wear.', "« Bùbá » = le haut ample porté par tous.")),
    (10, m(None, 'What makes àdìrẹ cloth blue?', "Qu'est-ce qui rend l'àdìrẹ bleu ?", 'Aró', ['Aró', 'Epo', 'Omi', 'Iná'], ex='Aró = indigo dye.', exf="Aró = teinture indigo.")),
    (13, cloth(None, 'Fìlà fún ọkọ mi, jọ̀ọ́.', 'okpu', 'woman', ['shoes', 'uwe', 'akwa'], '"Ọkọ mi" = my husband.', "« Ọkọ mi » = mon mari.")),
    (16, cloth(None, 'Bàtà mélòó ló kù?', 'shoes', 'elder', ['bag', 'okpu', 'ichafu'], '"Ló kù" = are left.', "« Ló kù » = il reste.")),
    (19, cloth(None, 'Gbà owó rẹ, oníṣọ̀ọ́.', 'money', 'ugo', ['akwa', 'uwe', 'bag'], 'Take the money.', "Prends l'argent.")),
])

DAYS = [('Àìkú', 'Sunday', 'Dimanche'), ('Ajé', 'Monday', 'Lundi'), ('Ìṣẹ́gun', 'Tuesday', 'Mardi'), ('Ọjọ́rú', 'Wednesday', 'Mercredi'),
        ('Ọjọ́bọ̀', 'Thursday', 'Jeudi'), ('Ẹtì', 'Friday', 'Vendredi'), ('Àbámẹ́ta', 'Saturday', 'Samedi')]
A = 'yo-k5a2-'
A2 = topic(A, [(yo, en, fr, None, None) for yo, en, fr in DAYS], [
    (1, m(None, 'How many days did the old Yoruba week have?', "Combien de jours avait l'ancienne semaine yoruba ?", 'Four', ['Four', 'Seven', 'Five', 'Ten'],
          ['Quatre', 'Sept', 'Cinq', 'Dix'],
          ex='The old Yoruba week had four days, and many markets came round on a fixed one of them. Today the seven-day week is used too.',
          exf="L'ancienne semaine yoruba avait quatre jours, et beaucoup de marchés revenaient un de ces jours. Aujourd'hui on utilise aussi la semaine de sept jours.")),
    (5, m(None, 'Bísí: "Ọjà ńlá máa ń wà ní ọjọ́ Ajé." When is the big market?', 'Bísí : « Ọjà ńlá máa ń wà ní ọjọ́ Ajé. » Quand est le grand marché ?', 'On Monday',
          ['On Monday', 'On Sunday', 'On Friday', 'Every day'], ['Le lundi', 'Le dimanche', 'Le vendredi', 'Tous les jours'], talk=talk('woman', 'Ọjà ńlá máa ń wà ní ọjọ́ Ajé.'),
          ex='"Ajé" = Monday; ajé also means money and trade, a good day for the market!', exf="« Ajé » = lundi ; ajé veut aussi dire l'argent, un bon jour pour le marché !")),
    (9, m(None, 'What day comes after Ẹtì?', 'Quel jour vient après Ẹtì ?', 'Àbámẹ́ta', ['Àbámẹ́ta', 'Àìkú', 'Ajé', 'Ọjọ́rú'])),
    (13, m(None, 'Túndé: "Òní ni ọjọ́ Àìkú." What day is it?', 'Túndé : « Òní ni ọjọ́ Àìkú. » Quel jour est-ce ?', 'Sunday', ['Sunday', 'Saturday', 'Monday', 'Thursday'],
           ['Dimanche', 'Samedi', 'Lundi', 'Jeudi'], talk=talk('ugo', 'Òní ni ọjọ́ Àìkú.'))),
    (17, ty(None, 'Type "market" in Yoruba.', 'Écris « marché » en yoruba.', 'Ọjà')),
])

A = 'yo-k5a3-'
A3 = topic(A, [
    ('Ẹ dín in kù', 'Bring it down (the price)', 'Baissez (le prix)', '"Dín ... kù" = reduce.', "« Dín ... kù » = réduire."),
    ('Ìgbẹ̀yìn', 'The last (price)', 'Le dernier (prix)', None, None),
    ('Mo máa san', 'I will pay', 'Je vais payer', None, None),
    ('San', 'Pay', 'Payer', None, None),
    ('Ẹ jọ̀ọ́ ná', 'Please (softly)', "S'il vous plaît (doucement)", '"Ná" softens a request.', "« Ná » adoucit une demande."),
    ('Ó ti dé', "That's the price, it's fixed", "C'est le prix, c'est fixé", None, None),
], [
    (1, m(None, 'The seller says ₦100. Bísí thinks it is too much. What does she say?', 'Le vendeur dit 100 ₦. Bísí trouve que c\'est trop. Que dit-elle ?', 'Ó wọ́n jù, ẹ dín in kù',
          ['Ó wọ́n jù, ẹ dín in kù', 'Ó dáa, gbà á', 'Kò sí', 'Mi ò ní ọmọ'], talk=talk('woman', 'Ọgọ́rùn-ún náírà?'),
          ex='Bargaining is normal at the Ọjà: smile and ask "Ẹ dín in kù" (bring it down).', exf="Marchander est normal à l'Ọjà : souris et demande « Ẹ dín in kù » (baissez).")),
    (5, m(None, 'Ask the seller for the last price.', 'Demande au vendeur son dernier prix.', 'Kí ni ìgbẹ̀yìn rẹ̀?', ['Kí ni ìgbẹ̀yìn rẹ̀?', 'Ta ni ìgbẹ̀yìn rẹ̀?', 'Ibo ni ọjà?', 'Ṣé o jí dáadáa?'])),
    (9, m(None, 'Bísí offers: "Mo máa san àádọ́ta." How much will she pay?', 'Bísí propose : « Mo máa san àádọ́ta. » Combien va-t-elle payer ?', '₦50', ['₦50', '₦100', '₦20', '₦5'])),
    (13, pay(None, 'Ó dáa, ẹ mú ọgọ́ta wá.', 60, 'elder', 'You meet in the middle: ₦60.', "Vous coupez la poire en deux : 60 ₦.")),
    (17, m(None, 'The seller says "Ó ti dé, kò ṣeé dín." What does he mean?', 'Le vendeur dit « Ó ti dé, kò ṣeé dín. » Que veut-il dire ?', 'The price is fixed',
           ['The price is fixed', 'It is free', 'It is sold out', 'Come back tomorrow'], ['Le prix est fixé', "C'est gratuit", "C'est épuisé", 'Reviens demain'])),
])

A = 'yo-k5a4-'
A4 = topic(A, [
    ('Orí', 'Head', 'Tête', None, None),
    ('Ojú', 'Eye, face', 'Œil, visage', None, None),
    ('Imú', 'Nose', 'Nez', None, None),
    ('Ẹnu', 'Mouth', 'Bouche', None, None),
    ('Etí', 'Ear', 'Oreille', None, None),
    ('Ikùn', 'Belly', 'Ventre', None, None),
    ('Ẹsẹ̀', 'Leg, foot', 'Jambe, pied', None, None),
], [
    (2, body(None, 'Fọwọ́ kan orí rẹ.', 'head', 'woman', '"Fọwọ́ kan" = touch (with the hand), "orí rẹ" = your head.', "« Fọwọ́ kan » = touche (avec la main), « orí rẹ » = ta tête.")),
    (5, body(None, 'Fọwọ́ kan ojú rẹ.', 'eye', 'ugo', '"Ojú" = eye.', "« Ojú » = œil.")),
    (8, body(None, 'Fọwọ́ kan imú rẹ.', 'nose', 'woman', '"Imú" = nose.', "« Imú » = nez.")),
    (11, body(None, 'Fọwọ́ kan ẹnu rẹ.', 'mouth', 'elder', '"Ẹnu" = mouth.', "« Ẹnu » = bouche.")),
    (14, body(None, 'Fọwọ́ kan etí rẹ.', 'ear', 'ugo', '"Etí" = ear.', "« Etí » = oreille.")),
    (17, body(None, 'Fi ọwọ́ rẹ hàn mí.', 'hand', 'woman', '"Fi ... hàn mí" = show me. Ọwọ́ = hand.', "« Fi ... hàn mí » = montre-moi. Ọwọ́ = main.")),
    (20, body(None, 'Fọwọ́ kan ẹsẹ̀ rẹ.', 'leg', 'elder', '"Ẹsẹ̀" = leg and foot.', "« Ẹsẹ̀ » = jambe et pied.")),
])

A5 = revision('yo-k5a5-', [A1, A2, A3, A4])

A6 = day('yo-k5a6-', [
    (1, m(None, 'Ọjọ́ Ajé: market day! What do you say to the sellers?', 'Ọjọ́ Ajé : jour de marché ! Que dis-tu aux vendeurs ?', 'Ẹ kú ọjà o!',
          ['Ẹ kú ọjà o!', 'Ẹ kú alẹ́ o!', 'Ó dàbọ̀ o!', 'Kò yé mi o!'], ex='"Ẹ kú ọjà" = greetings on your trading.', exf="« Ẹ kú ọjà » = salut pour votre commerce.")),
    (4, cloth(None, 'Ẹ káàárọ̀! Mo fẹ́ ìró àdìrẹ.', 'akwa', 'woman', ['uwe', 'bag', 'okpu'], 'Bísí wants an àdìrẹ wrapper.', "Bísí veut un pagne àdìrẹ.")),
    (7, m(None, 'It costs ₦80. Bísí bargains:', 'Ça coûte 80 ₦. Bísí marchande :', 'Ẹ jọ̀ọ́ ná, ẹ dín in kù', ['Ẹ jọ̀ọ́ ná, ẹ dín in kù', 'Ó dáa, ẹ ṣé', 'Kò sí', 'Mi ò fẹ́ owó'])),
    (10, pay(None, 'Ó dáa, àádọ́ta.', 50, 'woman', 'The seller agrees: ₦50.', "La vendeuse accepte : 50 ₦.")),
    (13, cloth(None, 'Gbà owó.', 'money', 'woman', ['akwa', 'okpu', 'shoes'], 'Take Bísí\'s money.', "Prends l'argent de Bísí.")),
    (16, body(None, 'Èrò pọ̀! Fi ọwọ́ rẹ hàn mí, má sọnù.', 'hand', 'elder', 'Big crowd: hold the chief\'s hand so you don\'t get lost.', "Grande foule : tiens la main du chef pour ne pas te perdre.")),
    (19, m(None, 'What day comes after Ajé?', 'Quel jour vient après Ajé ?', 'Ìṣẹ́gun', ['Ìṣẹ́gun', 'Àìkú', 'Ẹtì', 'Àbámẹ́ta'])),
], [A1, A2, A3, A4])

A7 = boss('yo-k5a7-',
          m(None, 'The market test. A seller asks ₦100 for a cap worth ₦40. You say:', "L'épreuve du marché. Un vendeur demande 100 ₦ pour un bonnet à 40 ₦. Tu dis :",
            'Ó wọ́n jù, ẹ dín in kù', ['Ó wọ́n jù, ẹ dín in kù', 'Ó dáa, gbà á', 'Ẹ kú àbọ̀', 'Àṣẹ'], talk=talk('elder', 'Ọgọ́rùn-ún náírà ni.', False, 'Háà!')),
          m(None, 'The sellers laugh: "Ọmọ ọjà gidi ni ọ́!" What are you?', 'Les vendeurs rient : « Ọmọ ọjà gidi ni ọ́ ! » Que es-tu ?', 'A real child of the market',
            ['A real child of the market', 'A lost child', 'A rich chief', 'A new teacher'], ['Un vrai enfant du marché', 'Un enfant perdu', 'Un chef riche', 'Un nouvel enseignant'],
            ex='"Gidi" = real, true: you know the market now!', exf="« Gidi » = vrai : tu connais le marché maintenant !", talk=talk('woman', 'Ọmọ ọjà gidi ni ọ́!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('yo-k5a-1', 'Ọjà: the cloth stall', "Ọjà : l'étal de tissus", A1),
      ('yo-k5a-2', 'Ọjọ́ ọ̀sẹ̀: days of the week', 'Ọjọ́ ọ̀sẹ̀ : les jours de la semaine', A2),
      ('yo-k5a-3', 'Ẹ dín in kù: bargaining', 'Ẹ dín in kù : marchander', A3),
      ('yo-k5a-4', 'Ara: the body', 'Ara : le corps', A4),
      ('yo-k5a-5', 'Revision: the market chest', 'Révision : le coffre du marché', A5),
      ('yo-k5a-6', 'Ọjọ́ ọjà: a day at the Ọjà', "Ọjọ́ ọjà : une journée à l'Ọjà", A6),
      ('yo-k5a-7', 'Ìdánwò ọjà: the market test', "Ìdánwò ọjà : l'épreuve du marché", A7)]

# ══ Section 2: health ═════════════════════════════════════════════════════════════════════════════════════════
A = 'yo-k5b1-'
B1 = topic(A, [
    ('Ara mi kò yá', "I'm not well", 'Je ne vais pas bien', '"Ara mi kò yá" = my body is not well.', "« Ara mi kò yá » = mon corps ne va pas bien."),
    ('Ara mi ti yá', "I'm well again", 'Je vais mieux', None, None),
    ('Àìsàn', 'Illness', 'Maladie', None, None),
    ('Ibà', 'Fever (malaria)', 'Fièvre (paludisme)', None, None),
    ('Ara', 'Body', 'Corps', None, None),
    ('Sinmi', 'Rest', 'Se reposer', None, None),
], [
    (1, m(None, 'Túndé looks weak. He says "Ara mi kò yá." What is wrong?', "Túndé a l'air faible. Il dit « Ara mi kò yá. » Qu'est-ce qui ne va pas ?", "He isn't well",
          ["He isn't well", 'He is hungry', 'He is late', 'He is happy'], ["Il ne va pas bien", 'Il a faim', 'Il est en retard', 'Il est content'],
          talk=talk('ugo', 'Ara mi kò yá...', False, 'Pẹ̀lẹ́!'))),
    (5, m(None, 'What do you tell him?', 'Que lui dis-tu ?', 'Pẹ̀lẹ́ o! Lọ sinmi.', ['Pẹ̀lẹ́ o! Lọ sinmi.', 'Ẹ kú ọjà!', 'Ó dàbọ̀!', 'Mo fẹ́ jó!'],
          ex='"Lọ sinmi" = go and rest.', exf="« Lọ sinmi » = va te reposer.")),
    (9, body(None, 'Fọwọ́ kan orí rẹ: ṣé ó gbóná?', 'head', 'woman', 'Feel your head: is it hot? A hot head can mean ibà (fever).', "Touche ta tête : est-elle chaude ? Une tête chaude peut vouloir dire ibà (fièvre).")),
    (13, m(None, 'Mosquitoes bring ibà. What is ibà?', 'Les moustiques apportent ibà. Qu\'est-ce que ibà ?', 'Fever, malaria', ['Fever, malaria', 'A cold drink', 'A market day', 'A drum'],
           ['Fièvre, paludisme', 'Une boisson fraîche', 'Un jour de marché', 'Un tambour'])),
    (17, m(None, 'Three days later Túndé smiles: "Ara mi ti yá!" How is he?', 'Trois jours plus tard Túndé sourit : « Ara mi ti yá ! » Comment va-t-il ?', 'Well again',
           ['Well again', 'Still ill', 'Very tired', 'Lost'], ['Guéri', 'Toujours malade', 'Très fatigué', 'Perdu'], talk=talk('ugo', 'Ara mi ti yá!', True, 'Ó dáa!'))),
])

A = 'yo-k5b2-'
B2 = topic(A, [
    ('Ń dùn mí', 'Hurts me', 'Me fait mal', '"... ń dùn mí" = ... is hurting me.', "« ... ń dùn mí » = ... me fait mal."),
    ('Orí fífọ́', 'Headache', 'Mal de tête', None, None),
    ('Inú rírun', 'Stomach ache', 'Mal de ventre', None, None),
    ('Ibo ló ń dùn ọ́?', 'Where does it hurt?', 'Où as-tu mal ?', None, None),
    ('Ehín', 'Tooth', 'Dent', None, None),
    ('Ọ̀fun', 'Throat', 'Gorge', None, None),
], [
    (1, m(None, 'Bísí asks you a question at the clinic. What does she want to know?', 'Bísí te pose une question au dispensaire. Que veut-elle savoir ?', 'Where it hurts',
          ['Where it hurts', 'Your name', 'Your age', 'The price'], ['Où tu as mal', 'Ton nom', 'Ton âge', 'Le prix'], talk=talk('woman', 'Ibo ló ń dùn ọ́?'))),
    (4, body(None, 'Orí ń fọ́ ọ? Fọwọ́ kan orí rẹ.', 'head', 'woman', '"Orí ń fọ́ mi" = I have a headache (my head is breaking).', "« Orí ń fọ́ mi » = j'ai mal à la tête (ma tête se casse).")),
    (7, body(None, 'Ikùn ń dùn ọ́? Fi hàn mí.', 'belly', 'woman', '"Ikùn" = belly.', "« Ikùn » = ventre.")),
    (10, body(None, 'Etí rẹ ń dùn ọ́? Fọwọ́ kan án.', 'ear', 'elder', 'Show the sore ear.', "Montre l'oreille qui fait mal.")),
    (13, m(None, 'Your tooth hurts. What do you say?', 'Ta dent te fait mal. Que dis-tu ?', 'Ehín ń dùn mí', ['Ehín ń dùn mí', 'Ẹsẹ̀ ń dùn mí', 'Ebi ń pa mí', 'Ó rẹ̀ mí'])),
    (16, body(None, 'Ẹsẹ̀ rẹ ń dùn ọ́? Fọwọ́ kan án.', 'leg', 'ugo', 'Túndé fell playing ball: show your sore leg.', "Túndé est tombé en jouant : montre ta jambe.")),
    (19, m(None, 'Your throat is sore. Which word do you need?', 'Tu as mal à la gorge. Quel mot te faut-il ?', 'Ọ̀fun', ['Ọ̀fun', 'Ehín', 'Etí', 'Imú'])),
])

A = 'yo-k5b3-'
B3 = topic(A, [
    ('Ilé ìwòsàn', 'Hospital, clinic', 'Hôpital, dispensaire', '"Ilé ìwòsàn" = house of healing.', "« Ilé ìwòsàn » = maison de guérison."),
    ('Dókítà', 'Doctor', 'Médecin', None, None),
    ('Nọ́ọ̀sì', 'Nurse', 'Infirmière', None, None),
    ('Oògùn', 'Medicine', 'Médicament', None, None),
    ('Mu', 'Drink, take (medicine)', 'Boire, prendre (un médicament)', None, None),
    ('Lẹ́ẹ̀mejì lóòjọ́', 'Twice a day', 'Deux fois par jour', None, None),
], [
    (1, road(None, 'Ilé ìwòsàn wà ní apá ọ̀tún.', 'right', 'Take Túndé to the clinic: it is on the right.', "Emmène Túndé au dispensaire : c'est à droite.")),
    (5, m(None, 'The nurse says "Ẹ jókòó, dókítà ń bọ̀." What happens?', "L'infirmière dit « Ẹ jókòó, dókítà ń bọ̀. » Que se passe-t-il ?", 'Sit, the doctor is coming',
          ['Sit, the doctor is coming', 'Go home now', 'Pay first', 'The doctor is gone'], ['Asseyez-vous, le médecin arrive', 'Rentrez maintenant', "Payez d'abord", 'Le médecin est parti'],
          talk=talk('woman', 'Ẹ jókòó, dókítà ń bọ̀.'))),
    (9, m(None, 'The doctor: "Mu oògùn yìí lẹ́ẹ̀mejì lóòjọ́." How often?', 'Le médecin : « Mu oògùn yìí lẹ́ẹ̀mejì lóòjọ́. » Combien de fois ?', 'Twice a day',
          ['Twice a day', 'Once a week', 'Never', 'Ten times a day'], ['Deux fois par jour', 'Une fois par semaine', 'Jamais', 'Dix fois par jour'],
          talk=talk('elder', 'Mu oògùn yìí lẹ́ẹ̀mejì lóòjọ́.'))),
    (13, pay(None, 'Owó oògùn jẹ́ ogójì náírà.', 40, 'woman', 'Pay ₦40 for the medicine.', "Paie 40 ₦ pour le médicament.")),
    (17, ty(None, 'Type "medicine" in Yoruba.', 'Écris « médicament » en yoruba.', 'Oògùn', accept=['Oogun'])),
])

A = 'yo-k5b4-'
B4 = topic(A, [
    ('Ìlera', 'Health', 'Santé', None, None),
    ('Kí Ọlọ́run wò ọ́ sàn', 'May God heal you', 'Que Dieu te guérisse', None, None),
    ('Àmín', 'Amen', 'Amen', None, None),
    ('Ìlera ni ọrọ̀', 'Health is wealth', 'La santé est une richesse', '"Ọrọ̀" = wealth. A favourite Yoruba saying.', "« Ọrọ̀ » = richesse. Un dicton yoruba aimé."),
    ('Wẹ̀', 'Wash, bathe', 'Laver, se laver', None, None),
    ('Mọ́', 'Clean', 'Propre', None, None),
], [
    (1, m(None, 'Olóyè Àjàyí visits sick Túndé: "Kí Ọlọ́run wò ọ́ sàn." What does Túndé answer?', 'Olóyè Àjàyí rend visite à Túndé malade : « Kí Ọlọ́run wò ọ́ sàn. » Que répond Túndé ?',
          'Àmín', ['Àmín', 'Rárá', 'Kò sí', 'Ó tán'], talk=talk('elder', 'Kí Ọlọ́run wò ọ́ sàn.', False, 'Àmín!'))),
    (5, m(None, 'What does "Ìlera ni ọrọ̀" teach?', 'Que nous apprend « Ìlera ni ọrọ̀ » ?', 'Health is wealth', ['Health is wealth', 'Money is everything', 'Eat a lot', 'Sleep late'],
          ['La santé est une richesse', "L'argent est tout", 'Mange beaucoup', 'Couche-toi tard'])),
    (9, body(None, 'Wẹ ọwọ́ rẹ kí o tó jẹun.', 'hand', 'woman', '"Kí o tó jẹun" = before you eat. Wash your hands!', "« Kí o tó jẹun » = avant de manger. Lave-toi les mains !")),
    (13, m(None, 'Clean hands are "ọwọ́ ___".', 'Des mains propres sont « ọwọ́ ___ ».', 'mímọ́', ['mímọ́', 'pupa', 'ńlá', 'gbóná'])),
    (17, m(None, 'Bísí is well again. What do you say?', 'Bísí est guérie. Que dis-tu ?', 'Ẹ kú ìmúláradá!', ['Ẹ kú ìmúláradá!', 'Ẹ kú ọjà!', 'Pẹ̀lẹ́!', 'Ó dàbọ̀!'],
           ex='"Ẹ kú ìmúláradá" = congratulations on getting well.', exf="« Ẹ kú ìmúláradá » = félicitations pour la guérison.", talk=talk('woman', 'Ara mi ti yá!', True, 'Ẹ ṣé!'))),
])

B5 = revision('yo-k5b5-', [B1, B2, B3, B4])

B6 = day('yo-k5b6-', [
    (1, m(None, 'Morning. Bísí: "Ara mi kò yá, orí ń fọ́ mi." What is wrong?', 'Le matin. Bísí : « Ara mi kò yá, orí ń fọ́ mi. » Qu\'est-ce qui ne va pas ?', 'She has a headache',
          ['She has a headache', 'She is hungry', 'She lost her bag', 'She is late'], ['Elle a mal à la tête', 'Elle a faim', 'Elle a perdu son sac', 'Elle est en retard'],
          talk=talk('woman', 'Ara mi kò yá, orí ń fọ́ mi.', False, 'Pẹ̀lẹ́!'))),
    (4, road(None, 'Ẹ jẹ́ ká lọ sí ilé ìwòsàn. Lọ tààrà.', 'straight', 'Go straight to the clinic.', "Va tout droit au dispensaire.")),
    (7, body(None, 'Fọwọ́ kan orí rẹ, ọmọ mi.', 'head', 'elder', 'The doctor checks: touch your head.', "Le médecin vérifie : touche ta tête.")),
    (10, body(None, 'Ṣí ẹnu rẹ.', 'mouth', 'elder', '"Ṣí ẹnu rẹ" = open your mouth.', "« Ṣí ẹnu rẹ » = ouvre la bouche.")),
    (13, pay(None, 'Oògùn jẹ́ ọgbọ̀n náírà.', 30, 'woman', 'Pay for the medicine.', "Paie le médicament.")),
    (16, m(None, 'The doctor says "Lọ sinmi." What should Bísí do?', 'Le médecin dit « Lọ sinmi. » Que doit faire Bísí ?', 'Rest', ['Rest', 'Dance', 'Go to the market', 'Cook'],
           ['Se reposer', 'Danser', 'Aller au marché', 'Cuisiner'])),
    (19, m(None, 'Evening: Bísí feels better. What does she say?', 'Le soir : Bísí va mieux. Que dit-elle ?', 'Ara mi ti yá!', ['Ara mi ti yá!', 'Ara mi kò yá!', 'Orí ń fọ́ mi!', 'Ebi ń pa mí!'])),
], [B1, B2, B3, B4])

B7 = boss('yo-k5b7-',
          m(None, 'The health test. The nurse asks "Ibo ló ń dùn ọ́?" Your belly hurts.', "L'épreuve. L'infirmière demande « Ibo ló ń dùn ọ́ ? » Tu as mal au ventre.", 'Ikùn ń dùn mí',
            ['Ikùn ń dùn mí', 'Orí ń dùn mí', 'Ẹsẹ̀ ń dùn mí', 'Ebi ń pa mí'], talk=talk('woman', 'Ibo ló ń dùn ọ́?', False, 'Pẹ̀lẹ́!')),
          m(None, 'The doctor smiles: "Ìlera ni ọrọ̀!" Answer him: health is...', 'Le médecin sourit : « Ìlera ni ọrọ̀ ! » La santé est...', 'Wealth',
            ['Wealth', 'A drum', 'A market', 'A song'], ['Une richesse', 'Un tambour', 'Un marché', 'Une chanson'], talk=talk('elder', 'Ìlera ni ọrọ̀!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('yo-k5b-1', 'Ara mi kò yá: feeling ill', 'Ara mi kò yá : être malade', B1),
      ('yo-k5b-2', 'Ibo ló ń dùn ọ́? Where it hurts', 'Ibo ló ń dùn ọ́ ? Où as-tu mal', B2),
      ('yo-k5b-3', 'Ilé ìwòsàn: at the clinic', 'Ilé ìwòsàn : au dispensaire', B3),
      ('yo-k5b-4', 'Ìlera: staying well', 'Ìlera : rester en bonne santé', B4),
      ('yo-k5b-5', 'Revision: the health chest', 'Révision : le coffre de la santé', B5),
      ('yo-k5b-6', 'Ọjọ́ àìsàn: a sick day', 'Ọjọ́ àìsàn : un jour de maladie', B6),
      ('yo-k5b-7', 'Ìdánwò ìlera: the health test', "Ìdánwò ìlera : l'épreuve de la santé", B7)]

# ══ Section 3: getting around ═════════════════════════════════════════════════════════════════════════════════
A = 'yo-k5c1-'
C1 = topic(A, [
    ('Ọkọ̀', 'Vehicle', 'Véhicule', None, None),
    ('Ọkadà', 'Motorbike taxi', 'Moto-taxi', None, None),
    ('Dánfó', 'Yellow minibus', 'Minibus jaune', '"Dánfó" = the yellow minibuses of Lagos.', "« Dánfó » = les minibus jaunes de Lagos."),
    ('Kẹ̀kẹ́', 'Tricycle; bicycle', 'Tricycle ; vélo', None, None),
    ('Mọ́tò', 'Car', 'Voiture', None, None),
    ('Fẹsẹ̀ rìn', 'Walk (on foot)', 'Marcher (à pied)', None, None),
], [
    (1, m(None, 'Túndé is late for the Ọjà. What does he take to beat the traffic?', "Túndé est en retard pour l'Ọjà. Que prend-il pour éviter les embouteillages ?", 'Ọkadà',
          ['Ọkadà', 'Àpò', 'Ìkòkò', 'Fìlà'], ex='Ọkadà = a motorbike taxi, fast in traffic.', exf="Ọkadà = une moto-taxi, rapide dans les bouchons.")),
    (5, m(None, 'The yellow minibus is called...', 'Le minibus jaune s\'appelle...', 'Dánfó', ['Dánfó', 'Kẹ̀kẹ́', 'Mọ́tò', 'Ọkadà'])),
    (9, road(None, 'Ọkọ̀ wà ní apá òsì.', 'left', 'The bus stop is on the left.', "L'arrêt est à gauche.")),
    (13, m(None, 'Bísí: "Màá fẹsẹ̀ rìn." How is she going?', 'Bísí : « Màá fẹsẹ̀ rìn. » Comment y va-t-elle ?', 'On foot', ['On foot', 'By car', 'By bus', 'By motorbike'],
           ['À pied', 'En voiture', 'En bus', 'En moto'], talk=talk('woman', 'Màá fẹsẹ̀ rìn.'))),
    (17, m(None, 'A three-wheeled taxi is a...', 'Un taxi à trois roues est un...', 'Kẹ̀kẹ́', ['Kẹ̀kẹ́', 'Dánfó', 'Ọkadà', 'Mọ́tò'])),
])

A = 'yo-k5c2-'
C2 = topic(A, [
    ('Jìnnà', 'Be far', 'Être loin', None, None),
    ('Súnmọ́', 'Be near', 'Être près', None, None),
    ('Ọ̀nà', 'Road, way', 'Route, chemin', None, None),
    ('Ọ̀tún', 'Right', 'Droite', None, None),
    ('Òsì', 'Left', 'Gauche', None, None),
    ('Tààrà', 'Straight', 'Tout droit', None, None),
], [
    (1, m(None, 'A visitor asks "Ṣé ọjà jìnnà?" The market is close. You say:', 'Un visiteur demande « Ṣé ọjà jìnnà ? » Le marché est proche. Tu dis :', 'Rárá, ó súnmọ́',
          ['Rárá, ó súnmọ́', 'Bẹ́ẹ̀ ni, ó jìnnà gan', 'Kò sí', 'Ó wọ́n jù'], talk=talk('elder', 'Ṣé ọjà jìnnà?', False, 'Ẹ ṣé!'))),
    (4, road(None, 'Ọjà súnmọ́, lọ tààrà.', 'straight', 'Straight on to the market.', "Tout droit vers le marché.")),
    (7, road(None, 'Ilé-ìwé wà ní ọ̀tún.', 'right', 'School: right.', "L'école : à droite.")),
    (10, road(None, 'Ilé wà ní òsì.', 'left', 'Home: left.', "La maison : à gauche.")),
    (13, m(None, 'Ìbàdàn is far from Lagos. Which word?', 'Ìbàdàn est loin de Lagos. Quel mot ?', 'Jìnnà', ['Jìnnà', 'Súnmọ́', 'Tààrà', 'Gbóná'])),
    (16, road(None, 'Rárá, kì í ṣe ọ̀nà yìí. Padà sẹ́yìn.', 'back', '"Kì í ṣe ọ̀nà yìí" = it is not this way.', "« Kì í ṣe ọ̀nà yìí » = ce n'est pas ce chemin.")),
])

A = 'yo-k5c3-'
C3 = topic(A, [
    ('Dúró', 'Stop', 'Arrête', None, None),
    ('Dúró dè mí', 'Wait for me', 'Attends-moi', None, None),
    ('Owó ọkọ̀', 'Fare', 'Prix du trajet', None, None),
    ('Bọ́lẹ̀', 'Get off', 'Descendre', None, None),
    ('Wọlé', 'Get in, enter', 'Monter, entrer', None, None),
    ('Kíákíá', 'Quickly', 'Vite', None, None),
], [
    (1, m(None, 'You want the ọkadà to stop. What do you shout?', "Tu veux que la moto s'arrête. Que cries-tu ?", 'Dúró!', ['Dúró!', 'Lọ!', 'Jó!', 'Wá!'])),
    (5, m(None, 'Túndé runs for the dánfó: "Ẹ dúró dè mí!" What does he want?', 'Túndé court vers le dánfó : « Ẹ dúró dè mí ! » Que veut-il ?', 'Wait for me!',
          ['Wait for me!', 'Go faster!', 'Get off!', 'Turn left!'], ['Attendez-moi !', 'Plus vite !', 'Descendez !', 'Tournez à gauche !'], talk=talk('ugo', 'Ẹ dúró dè mí!'))),
    (9, m(None, 'The driver asks "Owó ọkọ̀ dà?" What does he want?', 'Le chauffeur demande « Owó ọkọ̀ dà ? » Que veut-il ?', 'The fare', ['The fare', 'Your name', 'The time', 'A seat'],
          ['Le prix du trajet', 'Ton nom', "L'heure", 'Une place'])),
    (13, pay(None, 'Owó ọkọ̀ jẹ́ ogún náírà.', 20, 'ugo', 'Pay the ₦20 fare.', "Paie le trajet de 20 ₦.")),
    (17, m(None, 'You are at the market. Tell the driver you get off here.', 'Tu es au marché. Dis au chauffeur que tu descends ici.', 'Mo fẹ́ bọ́lẹ̀ níbí',
           ['Mo fẹ́ bọ́lẹ̀ níbí', 'Mo fẹ́ wọlé', 'Ẹ lọ kíákíá', 'Kò sí'])),
])

A = 'yo-k5c4-'
C4 = topic(A, [
    ('Ìrìn àjò', 'Journey, trip', 'Voyage', None, None),
    ('Àlàáfíà', 'Peace, safety', 'Paix, sécurité', None, None),
    ('Ìrìn àjò àlàáfíà o!', 'Safe journey!', 'Bon voyage !', None, None),
    ('Ẹ kú ìrìn àjò', 'Welcome back from the trip', 'Bon retour de voyage', None, None),
    ('Ìlú', 'Town', 'Ville', None, None),
    ('Padà', 'Come back, return', 'Revenir', None, None),
], [
    (1, m(None, 'Bísí is going to Ìbàdàn by dánfó. What do you say?', 'Bísí part pour Ìbàdàn en dánfó. Que lui dis-tu ?', 'Ìrìn àjò àlàáfíà o!',
          ['Ìrìn àjò àlàáfíà o!', 'Ẹ kú ìrìn àjò!', 'Pẹ̀lẹ́!', 'Kò sí!'], talk=talk('woman', 'Mò ń lọ sí Ìbàdàn!', True, 'Ẹ ṣé!'))),
    (5, m(None, 'She comes back a week later. What do you say now?', 'Elle revient une semaine plus tard. Que dis-tu maintenant ?', 'Ẹ kú ìrìn àjò!',
          ['Ẹ kú ìrìn àjò!', 'Ìrìn àjò àlàáfíà o!', 'Ó dàbọ̀!', 'Ẹ kú alẹ́!'], ex='"Ẹ kú ìrìn àjò" = greetings on the journey: welcome back.', exf="« Ẹ kú ìrìn àjò » = salut pour le voyage : bon retour.")),
    (9, road(None, 'Mo ti padà! Ilé wà ní òsì.', 'left', 'Walk Bísí home: left.', "Raccompagne Bísí : à gauche.")),
    (13, m(None, 'What is "àlàáfíà"?', 'Que veut dire « àlàáfíà » ?', 'Peace, safety', ['Peace, safety', 'A minibus', 'A fare', 'A town'],
           ['Paix, sécurité', 'Un minibus', 'Un trajet', 'Une ville'])),
])

C5 = revision('yo-k5c5-', [C1, C2, C3, C4])

C6 = day('yo-k5c6-', [
    (1, m(None, 'You go with Túndé to the big Ọjà across town. It is far. What do you take?', 'Tu vas avec Túndé au grand Ọjà de l\'autre côté de la ville. C\'est loin. Que prends-tu ?',
          'Dánfó', ['Dánfó', 'Fẹsẹ̀ rìn', 'Àpò', 'Ìkòkò'])),
    (4, road(None, 'Ibùdókọ̀ wà ní ọ̀tún.', 'right', '"Ibùdókọ̀" = bus stop / motor park.', "« Ibùdókọ̀ » = arrêt de bus / gare routière.")),
    (7, m(None, 'The dánfó is leaving! Túndé shouts:', 'Le dánfó part ! Túndé crie :', 'Ẹ dúró dè wá!', ['Ẹ dúró dè wá!', 'Ẹ lọ kíákíá!', 'Ẹ bọ́lẹ̀!', 'Ẹ ṣé!'],
          ex='"Dè wá" = for us.', exf="« Dè wá » = nous attendre.")),
    (10, pay(None, 'Owó ọkọ̀ wa jẹ́ ogójì náírà.', 40, 'ugo', 'Two fares: ₦40.', "Deux trajets : 40 ₦.")),
    (13, m(None, 'At the market gate, tell the driver:', 'À la porte du marché, dis au chauffeur :', 'Mo fẹ́ bọ́lẹ̀ níbí', ['Mo fẹ́ bọ́lẹ̀ níbí', 'Mo fẹ́ wọlé', 'Ẹ kú àbọ̀', 'Ó jìnnà'])),
    (16, cloth(None, 'Ẹ kú ọjà! Mo fẹ́ fìlà.', 'okpu', 'ugo', ['bag', 'uwe', 'shoes'], 'Túndé buys a cap.', "Túndé achète un bonnet.")),
    (19, m(None, 'Back home, Màámi greets you:', 'De retour, Màámi vous accueille :', 'Ẹ kú ìrìn àjò!', ['Ẹ kú ìrìn àjò!', 'Ìrìn àjò àlàáfíà!', 'Ẹ kú ọjà!', 'Ẹ jọ̀ọ́ ná!'])),
], [C1, C2, C3, C4])

C7 = boss('yo-k5c7-',
          m(None, 'The travel test. The okada driver goes too far. You shout:', "L'épreuve du voyage. Le conducteur de moto va trop loin. Tu cries :", 'Dúró! Mo fẹ́ bọ́lẹ̀.',
            ['Dúró! Mo fẹ́ bọ́lẹ̀.', 'Lọ kíákíá!', 'Ẹ kú àbọ̀!', 'Ìrìn àjò àlàáfíà!'], talk=talk('ugo', 'Ìdánwò ni!', False, 'Ó dáa!')),
          m(None, 'Olóyè Àjàyí: "O mọ ìlú yìí dáadáa!" What do you know?', 'Olóyè Àjàyí : « O mọ ìlú yìí dáadáa ! » Que connais-tu ?', 'This town, well',
            ['This town, well', 'Every proverb', 'Every song', 'Every price'], ['Bien cette ville', 'Tous les proverbes', 'Toutes les chansons', 'Tous les prix'],
            talk=talk('elder', 'O mọ ìlú yìí dáadáa!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('yo-k5c-1', 'Ọkọ̀: ways to travel', 'Ọkọ̀ : les moyens de transport', C1),
      ('yo-k5c-2', 'Jìnnà àti súnmọ́: far and near', 'Jìnnà àti súnmọ́ : loin et près', C2),
      ('yo-k5c-3', 'Dúró! On the bus', 'Dúró ! Dans le bus', C3),
      ('yo-k5c-4', 'Ìrìn àjò àlàáfíà: a safe journey', 'Ìrìn àjò àlàáfíà : bon voyage', C4),
      ('yo-k5c-5', 'Revision: the travel chest', 'Révision : le coffre du voyage', C5),
      ('yo-k5c-6', 'Sí ọjà ńlá: to the big market', 'Sí ọjà ńlá : au grand marché', C6),
      ('yo-k5c-7', 'Ìdánwò ìrìn àjò: the travel test', "Ìdánwò ìrìn àjò : l'épreuve du voyage", C7)]

if __name__ == '__main__':
    yk.write(START, END, 5, {1: S1, 2: S2, 3: S3})
