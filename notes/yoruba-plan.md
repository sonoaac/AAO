# Yoruba: built to the Igbo blueprint (plan, 12/11)

User 12/11: "focus lessons for other languages, Igbo as the blueprint". Yoruba first, FULL Igbo depth, its OWN setting.
Igbo today: 147 lessons (7 stages x 3 sections x 7), 1,933 unique questions, 834 scene steps, cast, live steps, dishes.
Yoruba today: 49 lessons, 12 real, ~260 unique questions, 0 scenes.

Every Yoruba line will be written from research and flagged for a native speaker's review, exactly like Igbo.
Tone marks are written in full (à á ẹ ọ ṣ ń ...), as Yoruba spelling needs them.

## 1. The setting: a Yoruba town (ìlú), 7 places = 7 stages

| # | Place (stage title) | Section 1 | Section 2 | Section 3 |
|---|---|---|---|---|
| 1 | Gbàgede ìlú (the town square) | Greetings & introductions (Ẹ n lẹ́, Báwo ni?, Orúkọ mi ni ...) | Greetings through the day (Ẹ káàárọ̀ / Ẹ káàsán / Ẹ kúùrọ̀lẹ́ / Ó dàárọ̀) | Respect: ẹ vs o for elders, kneeling (ìkúnlẹ̀) and lying flat (ìdọ̀bálẹ̀) to greet, Ẹ kú + every situation |
| 2 | Ààfin Ọba (the king's palace) | Meeting the chief (Olóyè), kola + respect, family words | Questions and answers (ta ni / kí ni / níbo / ìgbà wo / mélòó / kí ló dé) | Òwe (proverbs) |
| 3 | Ilé-ìwé àti ìsọ̀ oúnjẹ (school and food stall) | Classroom, food stall, counting 1-10 | In the classroom | Numbers 11-20 (Yoruba counts by adding AND subtracting: 15 = ẹ̀ẹ́dógún, "five from twenty") and age |
| 4 | Ṣọ́ọ̀bù (the corner shop) | Buying, colours, prices in naira, on / in / under | I want, I have (mo fẹ́ / mo ní) | Describing things |
| 5 | Ọjà (the market) | Àdìrẹ cloth stall, market days, bargaining, the body | Health (ara mi kò yá) | Getting around (ọkadà, dánfó, kẹ̀kẹ́) |
| 6 | Ilé ìdáná Màámi (Mama's kitchen) | Cooking, hungry / thirsty, Yoruba food, meals | Daily routine | Around the house |
| 7 | Ọdún (the festival) | Festival day, talking drum (dùndún / gángan), Egúngún masquerade, wishes (Ẹ kú ọdún!) | Yoruba names + oríkì (praise names) | Àlọ́ (folk tales): Ìjàpá the tortoise |

## 2. The cast (Yoruba names, own designs, african-character-design skill)

| Role (Igbo equivalent) | Yoruba | Look |
|---|---|---|
| boy guide (Ugo) | Túndé | bùbá + ṣòkòtò, fìlà cap |
| girl guide (Adaeze) | Bísí | ìró + bùbá in àdìrẹ blue, small gèlè |
| elder (Ichie Nnamdi) | Olóyè Àjàyí, the chief | agbádá, abetí ajá cap, staff |
| dancer / drummer (Obinna) | Kúnlé | plays the dùndún (talking drum) |
| mother (Nne) | Màámi | big gèlè, wrapper, cooks in the kitchen |
| shopkeeper (Emeka) | Ìyá Ṣọ́ọ̀bù (Mama Shop) | |

## 3. Art (Blender, full resolution, the same cameras and JSON shapes as Igbo so every engine piece works)

- Town map (the World view + the landing village): a compound (agbo ilé) of rectangular mud-brick houses with zinc roofs
  around a courtyard, the palace with carved veranda posts, a school, the corner shop, the market under umbrellas with
  àdìrẹ cloth, Màámi's house, the festival ground.
- Scenes (one per Igbo scene type): the palace veranda (Obi), the classroom, the food stall, the kitchen (with an odó
  mortar for pounding yam), the corner shop, the cloth stall, the body view (the learner's own avatar, shared).
- Lesson backdrops per stage + the region characters already exist (west).

## 4. Real dishes (cooked with Màámi in stage 6, like Igbo)

Àmàlà àti ẹ̀wẹ̀dú (yam-flour swallow with jute-leaf soup), ẹ̀fọ́ rírò (vegetable stew), ìyán (pounded yam: pound it in
the odó), mọ́ín-mọ́ín (steamed bean pudding). Researched and sourced like notes/igbo-dishes.md.

## 5. Build order

1. This plan, agreed (setting names, cast, dishes, festival).
2. Engine: make every Igbo-only piece take a language (word list + checker, scene art folder, action labels, casts,
   praise, live words, dishes). Igbo must look and play exactly the same afterwards (re-run the Igbo test bots).
3. Yoruba research notes (art/YORUBA_RESEARCH.md) + the Yoruba word list (meaning + say-it guide for every word).
4. Blender: town map, cast, scenes.
5. Stage 1, all 3 sections (21 lessons) -> show you before going on.
6. Stages 2-7 with sections (126 more), live steps, the four dishes.
7. `npm run check:language` 0 errors for Yoruba; bot-play every scene type; phone check.
