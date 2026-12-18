# Every language to the Igbo blueprint (plan, 12/11)

User 12/11, after Yoruba: "ok lets get all language too". Igbo and Yoruba are done (147 lessons each, own town map,
scenes, cast, word list, dishes, titles, backdrops). The other 13 have 6-42 filler lessons each. Same rules as Yoruba:
one language at a time, FULL depth, its OWN setting (not a reskin of Nigeria), every line researched + flagged for a
native speaker's review. Per language: plan -> research notes + word list -> dictionary check (notes/dictionaries.md) -> pack + art (town, cast, scenes, kitchen,
food, backdrops) -> stage 1 (21 lessons) -> stages 2-7 -> dishes + titles -> checks + bot sweep -> commit.

## Order (why)

| # | Language | Setting (first idea) | Engine work first |
|---|---|---|---|
| 1 | Hausa | a walled Kano-style town: mud houses with zanko roof horns, the Emir's palace, Kurmi-style market, Durbar at Sallah | hooked letters ɓ ɗ ƙ ƴ (Latin, easy); tones/length not written in normal spelling |
| 2 | Swahili | a coastal Swahili town: coral-stone houses with carved doors, dhows, the baraza bench | the course is in swahili-structured.ts: move it to the generator format |
| 3 | Zulu | a KwaZulu-Natal homestead (umuzi): beehive huts + rondavels, the cattle kraal, Umkhosi woMhlanga | clicks (c q x): say-it guides |
| 4 | Twi | an Asante town near Kumasi: the chief's palace, kente weavers, Akwasidae / Odwira | ɛ ɔ (Latin) |
| 5 | Lingala | a Kinshasa quarter by the Congo river: rumba bar, pirogues, a market | none |
| 6 | Shona | a Zimbabwean village: granite kopjes, Great Zimbabwe-style stone walls, mbira | none |
| 7 | Chichewa | a lakeshore village on Lake Malawi: nsima, Gule Wamkulu (with care) | none |
| 8 | Wolof | a Dakar neighbourhood: teranga, thiéboudienne, sabar drums, Tabaski | ë é ñ ŋ (Latin) |
| 9 | Somali | a Somali town + nomad aqal: camels, canjeero, poetry | none (Latin) |
| 10 | Mooré | a Mossi town (Ouagadougou): the Mogho Naaba's court, tô | ɛ ɩ ʋ (Latin) |
| 11 | Amharic | an Ethiopian highland town: coffee ceremony, injera, Meskel | Ge'ez script: typing answers, the checker's word split, say-it guides |
| 12 | Arabic | needs a decision: which Arabic (MSA or a North African dialect) | right-to-left layout everywhere, Arabic typing |
| 13 | Berber (Tamazight) | an Amazigh mountain village: couscous, Yennayer | needs a decision: Tifinagh or Latin letters |

The three with engine work go last, so the shared engine is settled first. Arabic's variety and Berber's script are the
user's decisions: ask when we get there.

## Decisions (user 12/13)
- Arabic = **Egyptian Arabic**, set in a Cairo neighbourhood; Arabic script + Latin say-it guide.
- Amharic = **Ge'ez script + Latin under it** (user 12/17): ሰላም with 'selam' below; 'type it' steps accept Latin letters (or tiles), no Amharic keyboard needed.
- Berber = **Latin letters** (Kabyle / Amazigh Latin spelling with ɛ ɣ ḥ ṛ ...).
- User 12/13: "i need you not stopping until all languages are at igbo stage" -> go language to language, commit each stage locally.

## Shared art that is country-specific (12/13, user: "there is a Nigeria flag in the world picture for Swahili")
The Igbo school (`place_school_market` in igbo_village.py, reused by every town map + backdrop) flies the NIGERIAN flag.
Every non-Nigerian language must swap it in its `<lang>_village_src.py` (Swahili / Lamu: Kenya). Planned flags:
Zulu = South Africa, Twi = Ghana, Lingala = DR Congo, Shona = Zimbabwe, Chichewa = Malawi, Wolof = Senegal,
Somali = Somalia, Mooré = Burkina Faso, Amharic = Ethiopia, Arabic (Egyptian) = Egypt, Berber = Morocco.
Hausa / Yoruba = Nigeria (correct as is). Check every reused render for other country marks (money, signs) too.

## Progress
- 12/14: Hausa, Swahili, Zulu, Twi, Lingala and Shona are at full Igbo depth (147 lessons, town map with the right flag,
  backdrops, 4 dishes in stage 6, titles). Next: Chichewa (Malawi flag).

## User notes 12/17 (keep)
- **No "hear" while voices are off:** a scene step said "Do what you hear." but there is no audio (`VOICE_ON = false`). Fixed in `lessonOwnScenes.ts` ("Read what they say, then do it."). Rule: while voices are off, no prompt may say hear / listen / Écoute; the line is always shown as text.
- **"Point at the board" (done 12/17):** like the door / lamp it now changes the room and stays: a wooden pointer stick grows from your left hand to the writing (chalk tip), the words get a chalk circle and lift (`ActScene.tsx` `.as-stick` / `.as-circle`). The 👆 emoji and the yellow ring are gone.
- **Headers (12/17):** on the village map the top bar, bottom menu and side menu are invisible (no background, blur, border or shadow), only their buttons show; the top bar floats over the map so the picture runs to the top edge in one piece; light text halo for reading. Page colour is pink (no black when scrolling past the edge).
