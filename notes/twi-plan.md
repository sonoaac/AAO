# Twi: built to the Igbo blueprint (plan, 12/14)

Fifth language after Yoruba, Hausa, Swahili and Zulu (notes/languages-rollout.md). FULL Igbo depth, its OWN setting:
an Asante town near Kumasi (red laterite earth, cocoa + plantain farms, ochre houses with zinc roofs, the chief's palace
with adinkra wall reliefs). Asante Twi, Latin letters with ɛ ɔ. Research: art/TWI_RESEARCH.md. Ghana flag at the school.
Every line flagged for native review. The old filler lessons in `src/data/lessons/twi.ts` go once all 7 stages exist.

## 1. The setting, 7 places = 7 stages

| # | Place | Section 1 | Section 2 | Section 3 |
|---|---|---|---|---|
| 1 | Abɔnten (the town square, under the big odum tree) | Maakye / Maaha / Maadwo + Yaa nua / agya / ɛna, Wo ho te sɛn?, Me din de ..., Medaase, Nante yie | Through the day (anɔpa, awia, anwummerɛ, anadwo, Da yie, ɛnnɛ / ɔkyena / nnɛra) | Respect: right hand, greet right to left, Agya / Ɛna / Nana, Mepa wo kyɛw, Kafra |
| 2 | Ahemfie (the chief's palace) | Akwaaba, Tena ase, the okyeame, water first for a guest (Nsuo ni) | Questions (hwan, ɛdeɛn, ɛhe, ɛberɛ bɛn, sɛn, adɛn / ɛfiri sɛ) | Mmebusɛm (proverbs) |
| 3 | Sukuu ne aduane dwa (school + food stall) | school, food stall, counting 1-10 | In the classroom | 11-20 and age (Wadi mfeɛ sɛn?) |
| 4 | Maame Esi's shop (Esi's kiosk) | buying, colours (kɔkɔɔ, fitaa, tuntum, akokɔsrade), prices in cedis, so / mu / ase | I want, I have (mepɛ / mewɔ) | Describing (kɛseɛ / ketewa, foforɔ / dada, kente at the cloth stall) |
| 5 | Kejetia (the big market) | kente + adinkra cloth stall, days Dwoada ... Kwasiada, bargaining (Te so kakra), the body | Health (Me yare, ayaresabea) | Getting around (trotro + mate, okada, lorry station) |
| 6 | Maame's kitchen | cooking, fufu pounding (waduro + woma), Ɛkɔm de me / Sukɔm de me, meals | Daily routine | Around the house (abrannaa? -> courtyard = adihɔ, animals) |
| 7 | Akwasidae | atumpan + fontomfrom, adowa, chiefs under umbrellas, wishes (Afenhyia pa!, Ayekoo!) | Akan day names (Kwame / Ama ...) + naming (abadinto) | Anansesɛm: Yɛnse sɛ -> Yɛsɛ!, Ananse and the pot of wisdom |

## 2. The cast (Akan names, own designs)
| Role | Name | Look |
|---|---|---|
| girl guide (woman role) | Ama | a kente-print dress (yellow / green / red stripes), a head wrap |
| boy guide (ugo role) | Kwabena | a striped smock shirt, shorts |
| elder (elder role) | Nana Owusu | a kente cloth toga over one shoulder, sandals, a carved staff (the okyeame's) |
| drummer (obinna role) | Kofi | white shirt, a pair of atumpan drums on a frame |
| mother | Maame | a wax-print kaba and slit, a head wrap |
| shopkeeper | Maame Esi | |

## 3. Art (Blender, same cameras and JSON)
Town: ochre / white plastered houses with rusty zinc roofs, a few older thatched compound houses, red earth, cocoa
trees, plantain, palm, the big odum / silk-cotton tree. Places: square with the odum tree + benches; palace with an
adinkra relief wall and a big umbrella; school + stall (GHANA flag); Esi's blue-green kiosk; Kejetia with umbrellas +
a kente stall; Maame's kitchen with the waduro mortar + pot on the stones; the Akwasidae ground with chiefs' umbrellas +
atumpan drums.

## 4. Real dishes (cooked with Maame in stage 6)
Ampesi (boiled yam + plantain) tw-k6a-1, nkatenkwan (groundnut soup) tw-k6a-3, kelewele tw-k6a-4, ɛtɔ tw-k6a-6.
Money sign in pay steps: 'GH₵ '.

## 5. Build order
Same as Zulu. Ids `tw-lesson-N`, `tw-s1b-`, `tw-s1c-`, then `tw-kNa-` / `tw-kNb-` / `tw-kNc-`.
