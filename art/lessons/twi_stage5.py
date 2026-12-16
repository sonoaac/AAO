"""Twi stage 5, Kejetia (the big Kumasi market): 3 sections x 7 lessons (12/14, notes/twi-plan.md).
  1 At the market (kente / ntoma / batakari at the cloth stall, the day names Kwasiada..Memeneda, bargaining, the body)
  2 Health (me ho nyɛ me den, where it hurts on your own character, ayaresabea + dɔkota + aduro, Nyame mma wo ahoɔden)
  3 Getting around (trotro and its mate, kaa, okada, lɔre; near / far, "Bus stop!" / Mesi ha, kɔmfa, Nante yie)
Scenes: cloth stall, body (the learner's avatar), crossroads, shop (paying). Run AFTER twi_stage4.py:
  python art/lessons/twi_stage5.py      (every line needs native review)
Body commands fit anyone: "Fa wo nsa ka wo ti" (touch your head); Twi has no boy / girl forms of "you"."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('tk', HERE / 'twi_kit.py')
tk = importlib.util.module_from_spec(spec); spec.loader.exec_module(tk)
spec4 = importlib.util.spec_from_file_location('t4', HERE / 'twi_stage4.py')
t4 = importlib.util.module_from_spec(spec4); spec4.loader.exec_module(t4)
m, ty, talk, road, act, WHO = tk.m, tk.ty, tk.talk, tk.road, tk.act, tk.WHO
topic, day, revision, boss = tk.topic, tk.day, tk.revision, tk.boss
cloth, pay, shop = t4.cloth, t4.pay, t4.shop
START, END = '  // >>> stage-5 (art/lessons/twi_stage5.py)', '  // <<< stage-5'

# labels must match BODY_PARTS in src/features/lessons/BodyScene.tsx (same as zulu_stage5.py)
BP = {'head': ('Head', 'Tête'), 'eye': ('Eyes', 'Yeux'), 'nose': ('Nose', 'Nez'), 'mouth': ('Mouth', 'Bouche'), 'ear': ('Ear', 'Oreille'),
      'hand': ('Hand', 'Main'), 'belly': ('Belly', 'Ventre'), 'leg': ('Leg and foot', 'Jambe et pied')}


def body(i, line, goal, npc, ex, exf):
    others = [k for k in BP if k != goal][:3]
    keys = sorted([goal] + others, key=list(BP).index)
    return m(i, f'Do what {WHO[npc]} says: "{line}"', f'Fais ce que dit {WHO[npc]} : « {line} »', BP[goal][0],
             [BP[k][0] for k in keys], [BP[k][1] for k in keys], BP[goal][1], ex, exf,
             act={'scene': 'body', 'line': line, 'npc': npc})


# ══ Section 1: at the market ══════════════════════════════════════════════════════════════════════════════════
A = 'tw-k5a1-'
A1 = topic(A, [
    ('Gua', 'Market', 'Marché', '"Gua" = market (also "dwa"). Kejetia in Kumasi is one of the biggest markets in West Africa.',
     "« Gua » = marché (aussi « dwa »). Kejetia à Kumasi est l'un des plus grands marchés d'Afrique de l'Ouest."),
    ('Batakari', 'Smock', 'Blouse tissée', '"Batakari" = the striped hand-woven smock from the north of Ghana.', "« Batakari » = la blouse tissée à rayures du nord du Ghana."),
    ('Adinkra', 'Adinkra cloth', 'Tissu adinkra', '"Adinkra" = cloth stamped with symbols like Gye Nyame and Sankofa.', "« Adinkra » = tissu imprimé de symboles comme Gye Nyame et Sankofa."),
    ('Kotoku', 'Bag', 'Sac', None, None),
    ('Tɔ ma me', 'Buy for me', 'Achète-moi', None, None),
    ('Ɔdɔfo', 'Customer, dear', 'Client, cher', '"Ɔdɔfo" = loved one: sellers call a customer this.', "« Ɔdɔfo » = bien-aimé : les vendeurs appellent ainsi le client."),
], [
    (1, cloth(None, 'Ɔdɔfo, ma me kente no.', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], 'Kente is the king of cloths at Kejetia.', "Le kente est le roi des tissus à Kejetia.")),
    (4, cloth(None, 'Mepɛ batakari no.', 'uwe', 'elder', ['akwa', 'okpu', 'shoes'], '"Batakari" = smock: give him the shirt.', "« Batakari » = blouse : donne-lui la chemise.")),
    (7, cloth(None, 'Ma me kotoku no.', 'bag', 'ugo', ['akwa', 'uwe', 'ichafu'], '"Kotoku" = bag.', "« Kotoku » = sac.")),
    (10, cloth(None, 'Duku fɛfɛ no, mepa wo kyɛw.', 'ichafu', 'woman', ['okpu', 'shoes', 'bag'], '"Fɛfɛ" = pretty: the pretty head-tie.', "« Fɛfɛ » = joli : le joli foulard.")),
    (13, m(None, 'A seller calls you "Ɔdɔfo!" What does it mean?', 'Une vendeuse t\'appelle « Ɔdɔfo ! » Que veut-il dire ?', 'Dear one (customer)',
           ['Dear one (customer)', 'Thief', 'Teacher', 'Stranger'], ['Cher client', 'Voleur', 'Enseignant', 'Étranger'],
           talk=talk('woman', 'Ɔdɔfo, bra!', True, 'Maakye!'))),
    (16, cloth(None, 'Gye sika no, ɔdɔfo.', 'money', 'woman', ['akwa', 'uwe', 'shoes'], 'Take the money.', "Prends l'argent.")),
    (19, cloth(None, 'Mepɛ mpaboa no.', 'shoes', 'ugo', ['akwa', 'okpu', 'bag'], 'The sandals.', "Les sandales.")),
])

A = 'tw-k5a2-'
A2 = topic(A, [
    ('Kwasiada', 'Sunday', 'Dimanche', None, None),
    ('Dwoada', 'Monday', 'Lundi', None, None),
    ('Benada', 'Tuesday', 'Mardi', None, None),
    ('Wukuada', 'Wednesday', 'Mercredi', None, None),
    ('Yawoada', 'Thursday', 'Jeudi', None, None),
    ('Fiada', 'Friday', 'Vendredi', None, None),
    ('Memeneda', 'Saturday', 'Samedi', None, None),
], [
    (1, m(None, 'Akan names come from the day you were born. Kwasi and Akosua are born on ...?', 'Les noms akan viennent du jour de naissance. Kwasi et Akosua sont nés le ... ?', 'Kwasiada',
          ['Kwasiada', 'Dwoada', 'Fiada', 'Memeneda'], ex='Kwasiada = Sunday: boys Kwasi, girls Akosua.', exf="Kwasiada = dimanche : garçons Kwasi, filles Akosua.")),
    (5, m(None, 'Ɛnnɛ yɛ Dwoada. Ɔkyena yɛ ...?', "Ɛnnɛ yɛ Dwoada. Ɔkyena yɛ ... ?", 'Benada', ['Benada', 'Kwasiada', 'Fiada', 'Yawoada'],
          ex='Today Monday, tomorrow Tuesday.', exf="Aujourd'hui lundi, demain mardi.")),
    (9, m(None, 'Kofi is born on Friday. Which day?', 'Kofi est né un vendredi. Quel jour ?', 'Fiada', ['Fiada', 'Wukuada', 'Yawoada', 'Memeneda'])),
    (13, m(None, 'Kwabena is born on Tuesday. Which day?', 'Kwabena est né un mardi. Quel jour ?', 'Benada', ['Benada', 'Dwoada', 'Kwasiada', 'Fiada'])),
    (17, ty(None, 'Type "Saturday" in Twi.', 'Écris « samedi » en twi.', 'Memeneda')),
])

A = 'tw-k5a3-'
A3 = topic(A, [
    ('Ɛyɛ sɛn?', 'How much is it?', 'Combien ça coûte ?', None, None),
    ('Te so', 'Lower the price', 'Baisse le prix', None, None),
    ('Ma me nkyɛ', 'Give me something extra', 'Donne-moi un petit plus', '"Nkyɛ" = the little extra a seller adds for a good customer.', "« Nkyɛ » = le petit supplément pour un bon client."),
    ('Ɛyɛ', 'It is fine, deal', "C'est bon", None, None),
    ('Mentumi', 'I cannot', 'Je ne peux pas', None, None),
    ('Ɛboɔ', 'Price', 'Prix', None, None),
], [
    (1, m(None, 'The kente is 300 cedis. You think it is too much. What do you say?', 'Le kente coûte 300 cédis. Tu trouves ça trop. Que dis-tu ?', 'Te so kakra',
          ['Te so kakra', 'Ma me nsesa', 'Ɛyɛ fɛ', 'Medaase'])),
    (5, m(None, 'The seller: "Mentumi nte so." What does she mean?', 'La vendeuse : « Mentumi nte so. » Que veut-elle dire ?', 'I cannot lower it',
          ['I cannot lower it', 'I will lower it', 'It is free', 'Come tomorrow'], ['Je ne peux pas baisser', 'Je vais baisser', "C'est gratuit", 'Reviens demain'],
          talk=talk('woman', 'Mentumi nte so.', False))),
    (9, pay(None, 'Ɛyɛ, ma me sidi aduasa.', 30, 'woman', 'Deal: thirty cedis.', "Marché conclu : trente cédis.")),
    (13, m(None, 'You buy a lot. You smile and ask for a little extra. What do you say?', 'Tu achètes beaucoup. Tu souris et demandes un petit plus. Que dis-tu ?', 'Ma me nkyɛ',
           ['Ma me nkyɛ', 'Te so', 'Mentumi', 'Asa'])),
    (17, pay(None, 'Ne nyinaa yɛ sidi aduonum.', 50, 'elder', 'Fifty cedis in all.', "Cinquante cédis en tout.")),
])

A = 'tw-k5a4-'
A4 = topic(A, [
    ('Ti', 'Head', 'Tête', None, None),
    ('Aniwa', 'Eyes', 'Yeux', None, None),
    ('Hwene', 'Nose', 'Nez', None, None),
    ('Ano', 'Mouth', 'Bouche', None, None),
    ('Aso', 'Ear', 'Oreille', None, None),
    ('Nsa', 'Hand', 'Main', None, None),
    ('Nan', 'Leg, foot', 'Jambe, pied', None, None),
], [
    (2, body(None, 'Fa wo nsa ka wo ti.', 'head', 'woman', '"Fa wo nsa ka" = touch with your hand; "wo ti" = your head.', "« Fa wo nsa ka » = touche de ta main ; « wo ti » = ta tête.")),
    (5, body(None, 'Fa wo nsa ka w\'aniwa.', 'eye', 'ugo', '"Aniwa" = eyes.', "« Aniwa » = yeux.")),
    (8, body(None, 'Fa wo nsa ka wo hwene.', 'nose', 'woman', '"Hwene" = nose.', "« Hwene » = nez.")),
    (11, body(None, 'Fa wo nsa ka w\'ano.', 'mouth', 'elder', '"Ano" = mouth.', "« Ano » = bouche.")),
    (14, body(None, 'Fa wo nsa ka w\'aso.', 'ear', 'ugo', '"Aso" = ear.', "« Aso » = oreille.")),
    (17, body(None, 'Kyerɛ me wo nsa.', 'hand', 'woman', '"Kyerɛ me" = show me. Nsa = hand.', "« Kyerɛ me » = montre-moi. Nsa = main.")),
    (20, body(None, 'Fa wo nsa ka wo nan.', 'leg', 'elder', '"Nan" = leg and foot.', "« Nan » = jambe et pied.")),
])

A5 = revision('tw-k5a5-', [A1, A2, A3, A4])

A6 = day('tw-k5a6-', [
    (1, m(None, 'Memeneda morning: Ama says "Yɛnkɔ Kejetia!" What does she want?', 'Samedi matin : Ama dit « Yɛnkɔ Kejetia ! » Que veut-elle ?', 'To go to Kejetia',
          ['To go to Kejetia', 'To sleep', 'To cook', 'To go to school'], ['Aller à Kejetia', 'Dormir', 'Cuisiner', "Aller à l'école"],
          ex='"Yɛnkɔ" = let us go.', exf="« Yɛnkɔ » = allons-y.", talk=talk('woman', 'Yɛnkɔ Kejetia!', True))),
    (4, cloth(None, 'Ɔdɔfo, ma me kente no.', 'akwa', 'woman', ['uwe', 'okpu', 'bag'], 'The kente.', "Le kente.")),
    (7, m(None, 'Too dear! What do you say?', 'Trop cher ! Que dis-tu ?', 'Te so kakra', ['Te so kakra', 'Ma me nsesa', 'Mentumi', 'Yɛnkɔ'])),
    (10, pay(None, 'Ɛyɛ, sidi aduanan.', 40, 'woman', 'Forty cedis.', "Quarante cédis.")),
    (13, body(None, 'Nnipa dɔɔso! Kyerɛ me wo nsa.', 'hand', 'elder', "Big crowd: give the elder your hand so you don't get lost.", "Grande foule : donne la main à l'ancien pour ne pas te perdre.")),
    (16, cloth(None, 'Mepɛ mpaboa no.', 'shoes', 'ugo', ['akwa', 'okpu', 'bag'], 'New sandals for Kwabena.', "Des sandales pour Kwabena.")),
], [A1, A2, A3, A4])

A7 = boss('tw-k5a7-',
          m(None, 'The market test. A seller asks 100 cedis for a smock worth 60. Best answer?', "L'épreuve du marché. Une vendeuse demande 100 cédis pour une blouse qui en vaut 60. Meilleure réponse ?",
            'Ne bo yɛ den, te so kakra', ['Ne bo yɛ den, te so kakra', 'Ɛyɛ, ma me', 'Mempɛ batakari', 'Ma me nsesa'], talk=talk('woman', 'Sidi ɔha!', False)),
          m(None, 'The seller laughs: "Woyɛ Kejetia ba!" What are you?', 'La vendeuse rit : « Woyɛ Kejetia ba ! » Que es-tu ?', 'A child of Kejetia market',
            ['A child of Kejetia market', 'A stranger', 'A drummer', 'A teacher'], ['Un enfant de Kejetia', 'Un étranger', 'Un tambourineur', 'Un enseignant'],
            ex='"Kejetia ba" = child of Kejetia: your title for this stage!', exf="« Kejetia ba » = enfant de Kejetia : ton titre !", talk=talk('woman', 'Woyɛ Kejetia ba!', True)),
          [A1, A2, A3, A4], A6)

S1 = [('tw-k5a-1', 'Kejetia: at the cloth stall', 'Kejetia : au stand de tissus', A1),
      ('tw-k5a-2', 'Kwasiada to Memeneda: the days', 'Kwasiada à Memeneda : les jours', A2),
      ('tw-k5a-3', 'Te so kakra: bargaining', 'Te so kakra : marchander', A3),
      ('tw-k5a-4', 'Ti, aniwa, nsa: the body', 'Ti, aniwa, nsa : le corps', A4),
      ('tw-k5a-5', 'Revision: the market chest', 'Révision : le coffre du marché', A5),
      ('tw-k5a-6', 'A Saturday at Kejetia', 'Un samedi à Kejetia', A6),
      ('tw-k5a-7', 'The market test', "L'épreuve du marché", A7)]

# ══ Section 2: health ═════════════════════════════════════════════════════════════════════════════════════════
A = 'tw-k5b1-'
B1 = topic(A, [
    ('Me ho nyɛ me den', 'I am not well', 'Je ne vais pas bien', '"Me ho nyɛ me den" = my body is not strong for me: I am unwell.', "« Me ho nyɛ me den » = mon corps n'est pas fort : je suis malade."),
    ('Yareɛ', 'Sickness', 'Maladie', None, None),
    ('Atiridii', 'Fever, malaria', 'Fièvre, paludisme', None, None),
    ('Mabrɛ', 'I am tired', 'Je suis fatigué', None, None),
    ('Wo ho te sɛn?', 'How are you (your body)?', 'Comment vas-tu ?', None, None),
    ('Me ho yɛ', 'I am well', 'Je vais bien', None, None),
], [
    (1, m(None, 'Kwabena looks pale: "Me ho nyɛ me den." What is wrong?', 'Kwabena est pâle : « Me ho nyɛ me den. » Qu\'est-ce qui ne va pas ?', 'He is not well',
          ['He is not well', 'He is hungry', 'He is happy', 'He is late'], ['Il ne va pas bien', 'Il a faim', 'Il est content', 'Il est en retard'],
          talk=talk('ugo', 'Me ho nyɛ me den...', False))),
    (5, body(None, 'Fa wo nsa ka wo ti: ɛyɛ hyew?', 'head', 'woman', 'Feel your head: is it hot? A hot head can mean atiridii (fever).', "Touche ta tête : est-elle chaude ? Une tête chaude peut vouloir dire atiridii (fièvre).")),
    (9, m(None, 'Ama asks "Wo ho te sɛn?" You feel fine. What do you say?', 'Ama demande « Wo ho te sɛn ? » Tu vas bien. Que dis-tu ?', 'Me ho yɛ',
          ['Me ho yɛ', 'Me ho nyɛ me den', 'Mabrɛ', 'Atiridii'])),
    (13, m(None, '"Atiridii" is common in the rainy season. What is it?', '« Atiridii » est courant à la saison des pluies. Qu\'est-ce que c\'est ?', 'Fever, malaria',
           ['Fever, malaria', 'A food', 'A dance', 'A cloth'], ['Fièvre, paludisme', 'Un plat', 'Une danse', 'Un tissu'])),
    (17, ty(None, 'Say you are tired.', 'Dis que tu es fatigué.', 'Mabrɛ')),
])

A = 'tw-k5b2-'
B2 = topic(A, [
    ('Me ti yɛ me ya', 'My head hurts', "J'ai mal à la tête", '"... yɛ me ya" = ... hurts me.', "« ... yɛ me ya » = ... me fait mal."),
    ('Me yafunu yɛ me ya', 'My belly hurts', "J'ai mal au ventre", None, None),
    ('Yafunu', 'Belly', 'Ventre', None, None),
    ('Ɛhe na ɛyɛ wo ya?', 'Where does it hurt?', 'Où as-tu mal ?', None, None),
    ('Ya', 'Pain, hurt', 'Douleur', None, None),
    ('Mehwe ase', 'I fell down', 'Je suis tombé', None, None),
], [
    (2, body(None, 'Wo ti yɛ wo ya? Fa wo nsa ka.', 'head', 'woman', 'Does your head hurt? Touch it.', "Tu as mal à la tête ? Touche-la.")),
    (5, body(None, 'Wo yafunu yɛ wo ya? Kyerɛ me.', 'belly', 'woman', '"Yafunu" = belly.', "« Yafunu » = ventre.")),
    (8, body(None, 'Wohwe ase! Wo nan yɛ wo ya? Kyerɛ me.', 'leg', 'ugo', 'Kwabena fell: does your leg hurt?', "Kwabena est tombé : ta jambe fait mal ?")),
    (11, body(None, 'W\'aso yɛ wo ya? Fa wo nsa ka.', 'ear', 'elder', 'Earache?', "Mal à l'oreille ?")),
    (14, m(None, 'The nurse asks "Ɛhe na ɛyɛ wo ya?" What does she want?', 'L\'infirmière demande « Ɛhe na ɛyɛ wo ya ? » Que veut-elle ?', 'Where it hurts',
           ['Where it hurts', 'Your name', 'Your money', 'Your age'], ['Où tu as mal', 'Ton nom', 'Ton argent', 'Ton âge'])),
    (17, ty(None, 'Say your head hurts.', 'Dis que tu as mal à la tête.', 'Me ti yɛ me ya')),
])

A = 'tw-k5b3-'
B3 = topic(A, [
    ('Ayaresabea', 'Hospital, clinic', 'Hôpital, clinique', '"Ayaresabea" = the place where sickness is healed.', "« Ayaresabea » = l'endroit où on soigne."),
    ('Dɔkota', 'Doctor', 'Médecin', None, None),
    ('Aduro', 'Medicine', 'Médicament', None, None),
    ('Nom aduro no', 'Take the medicine', 'Prends le médicament', '"Nom" = drink: medicine is "drunk" in Twi.', "« Nom » = boire : on « boit » un médicament en twi."),
    ('Home', 'Rest', 'Repose-toi', None, None),
    ('Nɛɛse', 'Nurse', 'Infirmière', None, None),
], [
    (1, m(None, 'You have a high fever. Where do you go?', 'Tu as une forte fièvre. Où vas-tu ?', 'Ayaresabea', ['Ayaresabea', 'Kejetia', 'Sukuu', 'Ahemfie'])),
    (5, m(None, 'The doctor: "Nom aduro yi mprɛ mmiɛnsa daa." What must you do?', 'Le médecin : « Nom aduro yi mprɛ mmiɛnsa daa. » Que dois-tu faire ?', 'Take this medicine three times a day',
          ['Take this medicine three times a day', 'Eat three times a day', 'Come back in three days', 'Sleep for three days'],
          ['Prendre ce médicament trois fois par jour', 'Manger trois fois par jour', 'Revenir dans trois jours', 'Dormir trois jours'],
          ex='"Mprɛ mmiɛnsa" = three times; "daa" = every day.', exf="« Mprɛ mmiɛnsa » = trois fois ; « daa » = chaque jour.")),
    (9, pay(None, 'Aduro no yɛ sidi aduonu.', 20, 'elder', 'The medicine costs twenty cedis.', "Le médicament coûte vingt cédis.")),
    (13, m(None, 'The doctor says "Home!" What should you do?', 'Le médecin dit « Home ! » Que dois-tu faire ?', 'Rest', ['Rest', 'Run', 'Dance', 'Shop'],
           ['Te reposer', 'Courir', 'Danser', 'Faire des courses'])),
    (17, m(None, 'Who works at the ayaresabea?', "Qui travaille à l'ayaresabea ?", 'Dɔkota ne nɛɛse', ['Dɔkota ne nɛɛse', 'Ɔhene ne ɔkyeame', 'Okyerɛkyerɛfoɔ', 'Ɔdwadini'])),
])

A = 'tw-k5b4-'
B4 = topic(A, [
    ('Nyame mma wo ahoɔden', 'Get well soon', 'Bon rétablissement', '"May God give you strength": said to someone who is sick.', "« Que Dieu te donne la force » : à quelqu'un de malade."),
    ('Ahoɔden', 'Strength', 'Force', None, None),
    ('Ɛyɛ me ya', 'It hurts me', 'Ça me fait mal', None, None),
    ('Apɔmuden', 'Health', 'Santé', None, None),
    ('Me ho atɔ me', 'I feel better', 'Je me sens mieux', None, None),
    ('Bra nhwɛ me', 'Come and see me', 'Viens me voir', None, None),
], [
    (1, m(None, 'Kwabena is sick. What do you wish him?', 'Kwabena est malade. Que lui souhaites-tu ?', 'Nyame mma wo ahoɔden',
          ['Nyame mma wo ahoɔden', 'Awoda pa', 'Ayekoo', 'Da yie'], talk=talk('ugo', 'Me ho nyɛ me den...', False, 'Medaase!'))),
    (5, m(None, 'Three days later Kwabena smiles: "Me ho atɔ me!" How is he?', 'Trois jours plus tard Kwabena sourit : « Me ho atɔ me ! » Comment va-t-il ?', 'Better',
          ['Better', 'Worse', 'Hungry', 'Lost'], ['Mieux', 'Plus mal', 'Il a faim', 'Perdu'])),
    (9, m(None, 'What is "ahoɔden"?', "Qu'est-ce que « ahoɔden » ?", 'Strength', ['Strength', 'Medicine', 'Pain', 'Doctor'], ['Force', 'Médicament', 'Douleur', 'Médecin'])),
    (13, body(None, 'Kyerɛ me wo nsa, mɛboa wo.', 'hand', 'elder', '"Mɛboa wo" = I will help you.', "« Mɛboa wo » = je vais t'aider.")),
    (17, ty(None, 'Wish someone strength (get well).', 'Souhaite un bon rétablissement.', 'Nyame mma wo ahoɔden')),
])

B5 = revision('tw-k5b5-', [B1, B2, B3, B4])

B6 = day('tw-k5b6-', [
    (1, m(None, 'Ama wakes up: "Me ho nyɛ me den, me ti yɛ me ya." What is wrong?', 'Ama se réveille : « Me ho nyɛ me den, me ti yɛ me ya. » Qu\'est-ce qui ne va pas ?', 'She is unwell, her head hurts',
          ['She is unwell, her head hurts', 'She is hungry', 'She is happy', 'She is late'], ['Elle est malade, elle a mal à la tête', 'Elle a faim', 'Elle est contente', 'Elle est en retard'])),
    (4, body(None, 'Fa wo nsa ka wo ti.', 'head', 'woman', 'Maame checks: feel your head.', "Maame vérifie : touche ta tête.")),
    (7, m(None, 'Hot head! Where do you take Ama?', 'Tête chaude ! Où emmènes-tu Ama ?', 'Ayaresabea', ['Ayaresabea', 'Gua', 'Sukuu', 'Gyaade'])),
    (10, body(None, 'Ɛhe na ɛyɛ wo ya? Kyerɛ me.', 'belly', 'elder', 'The doctor asks where it hurts: the belly.', "Le médecin demande où ça fait mal : le ventre.")),
    (13, pay(None, 'Aduro no yɛ sidi aduasa.', 30, 'elder', 'Pay for the medicine.', "Paie le médicament.")),
    (16, m(None, 'You leave. What do you say to Ama?', 'Tu pars. Que dis-tu à Ama ?', 'Nyame mma wo ahoɔden', ['Nyame mma wo ahoɔden', 'Awoda pa', 'Te so', 'Ma me nkyɛ'])),
], [B1, B2, B3, B4])

B7 = boss('tw-k5b7-',
          m(None, 'The health test. Your belly hurts. Tell the doctor.', "L'épreuve de la santé. Tu as mal au ventre. Dis-le au médecin.", 'Me yafunu yɛ me ya',
            ['Me yafunu yɛ me ya', 'Me ti yɛ me ya', 'Me ho yɛ', 'Mabrɛ'], talk=talk('elder', 'Ɛhe na ɛyɛ wo ya?', False)),
          m(None, 'The doctor: "Wohwɛ wo ho yie!" What does he say?', 'Le médecin : « Wohwɛ wo ho yie ! » Que dit-il ?', 'You take good care of yourself!',
            ['You take good care of yourself!', 'You are very sick!', 'Go to the market!', 'Buy a smock!'],
            ['Tu prends bien soin de toi !', 'Tu es très malade !', 'Va au marché !', 'Achète une blouse !'], talk=talk('elder', 'Wohwɛ wo ho yie!', True)),
          [B1, B2, B3, B4], B6)

S2 = [('tw-k5b-1', 'Me ho nyɛ me den: I am not well', 'Me ho nyɛ me den : je ne vais pas bien', B1),
      ('tw-k5b-2', 'Ɛhe na ɛyɛ wo ya? Where it hurts', 'Ɛhe na ɛyɛ wo ya ? Où tu as mal', B2),
      ('tw-k5b-3', 'Ayaresabea: doctor and medicine', 'Ayaresabea : médecin et médicament', B3),
      ('tw-k5b-4', 'Nyame mma wo ahoɔden: get well', 'Nyame mma wo ahoɔden : bon rétablissement', B4),
      ('tw-k5b-5', 'Revision: the health chest', 'Révision : le coffre de la santé', B5),
      ('tw-k5b-6', 'A day at the clinic', 'Une journée à la clinique', B6),
      ('tw-k5b-7', 'The health test', "L'épreuve de la santé", B7)]

# ══ Section 3: getting around ═════════════════════════════════════════════════════════════════════════════════
A = 'tw-k5c1-'
C1 = topic(A, [
    ('Trotro', 'Minibus', 'Minibus', '"Trotro" = Ghana\'s shared minibus; the "mate" shouts where it goes and collects the fare.',
     "« Trotro » = le minibus partagé du Ghana ; le « mate » crie la destination et prend l'argent."),
    ('Kaa', 'Car', 'Voiture', None, None),
    ('Okada', 'Motorbike taxi', 'Moto-taxi', None, None),
    ('Lɔre', 'Truck, vehicle', 'Camion, véhicule', None, None),
    ('Kwan', 'Road, way', 'Route, chemin', None, None),
    ('Akwantuo', 'Journey', 'Voyage', None, None),
], [
    (1, m(None, 'The mate shouts "Kejetia! Kejetia!" from a minibus. What is the minibus called?', 'Le « mate » crie « Kejetia ! Kejetia ! » depuis un minibus. Comment s\'appelle-t-il ?', 'Trotro',
          ['Trotro', 'Okada', 'Kaa', 'Kwan'])),
    (5, road(None, 'Trotro gyinabea no wɔ nifa so.', 'right', '"Trotro gyinabea" = the minibus station, on the right.', "« Trotro gyinabea » = la gare des minibus, à droite.")),
    (9, m(None, 'You are late and the road is full. What is quickest?', 'Tu es en retard et la route est bouchée. Le plus rapide ?', 'Okada', ['Okada', 'Lɔre', 'Trotro', 'Nan'])),
    (13, road(None, 'Kwan no, kɔ tee kɔsi gua no.', 'straight', '"Kɔsi" = until: go straight on to the market.', "« Kɔsi » = jusqu'à : tout droit jusqu'au marché.")),
    (17, m(None, '"Akwantuo" means ...?', '« Akwantuo » veut dire ... ?', 'Journey', ['Journey', 'Car', 'Road', 'Market'], ['Voyage', 'Voiture', 'Route', 'Marché'])),
])

A = 'tw-k5c2-'
C2 = topic(A, [
    ('Ɛbɛn ha', 'It is near here', "C'est près d'ici", None, None),
    ('Ɛwɔ akyirikyiri', 'It is very far', "C'est très loin", '"Akyirikyiri" = far far: very far.', "« Akyirikyiri » = loin loin : très loin."),
    ('Fa nan', 'Go on foot', 'Va à pied', None, None),
    ('Ɛbɛkyɛ', 'It will take long', 'Ça va prendre du temps', None, None),
    ('Ntɛm', 'Quickly', 'Vite', None, None),
    ('Brɛoo', 'Slowly', 'Doucement', None, None),
], [
    (1, m(None, 'The palace is two minutes away. Ama: "Ɛbɛn ha, fa nan." What should you do?', 'Le palais est à deux minutes. Ama : « Ɛbɛn ha, fa nan. » Que dois-tu faire ?', 'Walk, it is near',
          ['Walk, it is near', 'Take a trotro', 'Wait', 'Go home'], ['Marcher, c\'est près', 'Prendre un trotro', 'Attendre', 'Rentrer'])),
    (5, m(None, 'Accra is far from Kumasi. Which fits?', 'Accra est loin de Kumasi. Lequel convient ?', 'Ɛwɔ akyirikyiri', ['Ɛwɔ akyirikyiri', 'Ɛbɛn ha', 'Fa nan', 'Ntɛm'])),
    (9, road(None, 'Ɛbɛn ha. Fa benkum na fa nan.', 'left', 'Near: go left on foot.', "Près : à gauche, à pied.")),
    (13, m(None, 'The okada goes too fast. What do you say?', 'L\'okada va trop vite. Que dis-tu ?', 'Brɛoo! Brɛoo!', ['Brɛoo! Brɛoo!', 'Ntɛm! Ntɛm!', 'Ɛbɛkyɛ', 'Fa nan'])),
    (17, road(None, 'Wo yera? San w\'akyi.', 'back', 'Lost: turn back.', "Perdu : fais demi-tour.")),
])

A = 'tw-k5c3-'
C3 = topic(A, [
    ('Mesi ha', 'I will get off here', 'Je descends ici', '"Mesi ha" = I get down here; on a trotro many people just shout "Bus stop!"', "« Mesi ha » = je descends ici ; dans un trotro on crie souvent « Bus stop ! »"),
    ('Gyina', 'Stop', 'Arrête-toi', None, None),
    ('Twɛn me', 'Wait for me', 'Attends-moi', None, None),
    ('Kɔmfa', 'Fare', 'Le prix du trajet', None, None),
    ('Mate', 'Fare collector', 'Le receveur', None, None),
    ('Gyinabea', 'Station, stop', 'Gare, arrêt', None, None),
], [
    (1, m(None, 'The trotro reaches your stop. What do you shout?', 'Le trotro arrive à ton arrêt. Que cries-tu ?', 'Mate, mesi ha!',
          ['Mate, mesi ha!', 'Mate, twɛn me!', 'Mate, ntɛm!', 'Mate, akwaaba!'])),
    (5, pay(None, 'Wo kɔmfa yɛ sidi du.', 10, 'ugo', '"Kɔmfa" = the fare: ten cedis.', "« Kɔmfa » = le prix du trajet : dix cédis.")),
    (9, m(None, 'You are running to the trotro. What do you shout?', 'Tu cours vers le trotro. Que cries-tu ?', 'Twɛn me!', ['Twɛn me!', 'Mesi ha!', 'Gyina ha!', 'Ɛbɛkyɛ!'],
          talk=talk('ugo', 'Ntɛm! Ɛrekɔ!', False))),
    (13, m(None, 'The okada must stop at the gate. What do you say?', "L'okada doit s'arrêter au portail. Que dis-tu ?", 'Gyina ha', ['Gyina ha', 'Kɔ tee', 'Twɛn me', 'Ntɛm'])),
    (17, pay(None, 'Yɛn baanu kɔmfa yɛ sidi aduonu.', 20, 'ugo', '"Yɛn baanu" = the two of us: twenty cedis.', "« Yɛn baanu » = nous deux : vingt cédis.")),
])

A = 'tw-k5c4-'
C4 = topic(A, [
    ('Nante yie', 'Safe journey', 'Bon voyage', '"Nante yie" = walk well: said to anyone leaving.', "« Nante yie » = marche bien : à quiconque part."),
    ('Akwaaba', 'Welcome back', 'Bon retour', None, None),
    ('Woaba?', 'You have come?', 'Tu es arrivé ?', '"Woaba?" = you have come? A warm welcome home. Answer "Aane, maba".', "« Woaba ? » = tu es là ? Un bon accueil. Réponds « Aane, maba »."),
    ('Maba', 'I have come', 'Je suis arrivé', None, None),
    ('Kurom', 'Town', 'Ville', None, None),
    ('Akurase', 'Village', 'Village', None, None),
], [
    (1, m(None, 'Kwabena leaves for Accra. What do you say?', 'Kwabena part pour Accra. Que dis-tu ?', 'Nante yie', ['Nante yie', 'Akwaaba', 'Maba', 'Gyina'],
          talk=talk('ugo', 'Merekɔ Nkran!', True, 'Medaase!'))),
    (5, m(None, 'Kwabena comes back. Maame says "Woaba?" What does he answer?', 'Kwabena revient. Maame dit « Woaba ? » Que répond-il ?', 'Aane, maba',
          ['Aane, maba', 'Daabi, mesi ha', 'Nante yie', 'Twɛn me'], talk=talk('woman', 'Woaba?', True, 'Aane, maba!'))),
    (9, m(None, 'Kumasi is a big ...?', 'Kumasi est une grande ... ?', 'Kurom', ['Kurom', 'Akurase', 'Kwan', 'Gyinabea'])),
    (13, road(None, 'Akurase kwan no, fa nifa.', 'right', 'The village road: right.', "La route du village : à droite.")),
    (17, ty(None, 'Wish someone a safe journey.', 'Souhaite bon voyage.', 'Nante yie')),
])

C5 = revision('tw-k5c5-', [C1, C2, C3, C4])

C6 = day('tw-k5c6-', [
    (1, m(None, 'You go to Kejetia by trotro. The mate shouts. Which bus?', 'Tu vas à Kejetia en trotro. Le mate crie. Quel bus ?', 'The one shouting "Kejetia!"',
          ['The one shouting "Kejetia!"', 'The one shouting "Nkran!"', 'Any bus', 'No bus'], ['Celui qui crie « Kejetia ! »', 'Celui qui crie « Nkran ! »', "N'importe lequel", 'Aucun'])),
    (4, pay(None, 'Kɔmfa yɛ sidi du.', 10, 'ugo', 'The fare.', "Le prix du trajet.")),
    (7, m(None, 'Your stop! You shout:', 'Ton arrêt ! Tu cries :', 'Mate, mesi ha!', ['Mate, mesi ha!', 'Mate, twɛn me!', 'Nante yie!', 'Akwaaba!'])),
    (10, road(None, 'Gua no, kɔ tee!', 'straight', 'Straight to the market.', "Tout droit vers le marché.")),
    (13, road(None, 'Kɔ fie, fa benkum.', 'left', 'Home: left.', "La maison : à gauche.")),
    (16, m(None, 'Maame at the door: "Woaba?"', 'Maame à la porte : « Woaba ? »', 'Aane, maba', ['Aane, maba', 'Nante yie', 'Mesi ha', 'Ntɛm'])),
], [C1, C2, C3, C4])

C7 = boss('tw-k5c7-',
          m(None, 'The travel test. You want the trotro to wait. What do you shout?', "L'épreuve du voyage. Tu veux que le trotro attende. Que cries-tu ?", 'Twɛn me!',
            ['Twɛn me!', 'Mesi ha!', 'Nante yie!', 'Brɛoo!'], talk=talk('ugo', 'Trotro no rekɔ!', False)),
          m(None, 'Kwabena: "Wonim kwan!" What does he say?', 'Kwabena : « Wonim kwan ! » Que dit-il ?', 'You know the way!',
            ['You know the way!', 'You are lost!', 'Pay the fare!', 'Go home!'], ['Tu connais le chemin !', 'Tu es perdu !', 'Paie le trajet !', 'Rentre !'],
            talk=talk('ugo', 'Wonim kwan!', True)),
          [C1, C2, C3, C4], C6)

S3 = [('tw-k5c-1', 'Trotro, okada: getting around', 'Trotro, okada : se déplacer', C1),
      ('tw-k5c-2', 'Ɛbɛn, akyirikyiri: near and far', 'Ɛbɛn, akyirikyiri : près et loin', C2),
      ('tw-k5c-3', 'Mate, mesi ha! On the trotro', 'Mate, mesi ha ! Dans le trotro', C3),
      ('tw-k5c-4', 'Nante yie, woaba? Leaving and arriving', 'Nante yie, woaba ? Partir et arriver', C4),
      ('tw-k5c-5', 'Revision: the travel chest', 'Révision : le coffre du voyage', C5),
      ('tw-k5c-6', 'A trip to Kejetia', 'Un voyage à Kejetia', C6),
      ('tw-k5c-7', 'The travel test', "L'épreuve du voyage", C7)]

if __name__ == '__main__':
    tk.write(START, END, 5, {1: S1, 2: S2, 3: S3})
