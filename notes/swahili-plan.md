# Swahili: built to the Igbo blueprint (plan, 12/13)

Third language after Yoruba and Hausa (notes/languages-rollout.md). FULL Igbo depth, its OWN setting: an old Swahili
coast town in the style of Lamu / Mombasa Old Town / Zanzibar Stone Town. Standard Swahili (Kiswahili sanifu, the
Zanzibar-based standard taught in Kenya and Tanzania). Latin letters, no tones, stress on the second-last syllable
(say-it guides put it in CAPS). Every Swahili line from research, flagged for native review.
The old structured course (`swahili-structured.ts`) is replaced by the new generator course in `src/data/lessons/swahili.ts`.

## 1. The setting: a Swahili coast town (mji), 7 places = 7 stages

| # | Place | Section 1 | Section 2 | Section 3 |
|---|---|---|---|---|
| 1 | Barazani (the stone baraza benches by the square) | Jambo / Hujambo → Sijambo, Habari? → Nzuri, Jina langu ni ..., Karibu → Asante, Kwa heri | Greetings through the day (Habari za asubuhi / mchana / jioni, Usiku mwema, Lala salama, leo / kesho / jana) | Respect: Shikamoo → Marahaba, Hamjambo → Hatujambo (plural), Mambo? → Poa (friends only), Pole! |
| 2 | Nyumba ya Mzee (the elder's house with the carved Lamu door) | At the elder's: Karibu ndani, tafadhali / asante, samahani vs pole, coffee (kahawa) + kashata | Questions (nani, nini, wapi, lini, ngapi, kwa nini / kwa sababu) | Methali (proverbs) |
| 3 | Shule na kibanda cha chakula (school + food stall) | school, food stall, counting 1-10 | In the classroom | Numbers 11-20 (kumi na moja ...) and age (Una miaka mingapi?) |
| 4 | Duka la Mama Rehema (the corner shop) | buying, colours (-ekundu, -eupe, -eusi ...), prices in shillings, juu ya / ndani ya / chini ya | I want, I have (nataka / nina) | Describing things |
| 5 | Sokoni (the market) | kanga + kikoi stall, days of the week (Jumamosi ... Ijumaa), bargaining (punguza bei), the body | Health (Sijisikii vizuri, hospitali) | Getting around (matatu / daladala, bajaji, boda boda, jahazi the dhow) |
| 6 | Jikoni kwa Mama (Mama's kitchen) | cooking, hungry / thirsty (nina njaa / nina kiu), Swahili food, meals | Daily routine | Around the house (ua = courtyard, baraza) |
| 7 | Sikukuu ya Lamu (the town festival) | dhow race, ngoma + taarab, wishes (Sikukuu njema!) | Swahili names (day names, Zawadi, Baraka, ...) | Hadithi (folk tales: Paukwa! → Pakawa!, Sungura the hare) |

## 2. The cast (Swahili names, own designs)

| Role | Swahili | Look |
|---|---|---|
| girl guide (woman role) | Zawadi | a kanga pair (one wrapped, one over the head and shoulders) in red + yellow with a saying border |
| boy guide (ugo role) | Juma | white kanzu to the ankles, an embroidered kofia cap |
| elder (elder role) | Mzee Bakari | kanzu + dark koti (jacket), kofia, a walking stick |
| drummer (obinna role) | Hamisi | kikoi wrap + shirt, plays a tall ngoma drum |
| mother | Mama (Mama Zawadi) | kitenge dress + kanga headscarf, cooks in the kitchen |
| shopkeeper | Mama Rehema | |

## 3. Art (Blender, same cameras and JSON as Igbo / Yoruba / Hausa)
Town: white-washed coral-stone houses with flat roofs and makuti (palm-thatch) roofs, carved wooden doors, stone baraza
benches along the walls, narrow lanes, coconut palms and mango trees, the sea with a dhow. Scenes: the elder's carved door
(obi scene), classroom, food stall, kitchen, shop, cloth stall (kanga), room, body. Backdrops: the Indian Ocean, white sand,
palms and mangroves.

## 4. Real dishes (cooked with Mama in stage 6)
Wali wa nazi (coconut rice), maharage ya nazi (beans in coconut milk), ugali + sukuma wiki, pilau, chapati, mandazi,
samaki wa kupaka. Four of them, sourced like notes/hausa-dishes.md.

## 5. Build order
Same as Hausa: plan -> research + word list -> engine wiring (pack, words, checker) -> art -> stage 1 (21 lessons) ->
stages 2-7 -> dishes, titles, map, backdrops -> checks + bot sweep.
