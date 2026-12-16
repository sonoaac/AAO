# Zulu: built to the Igbo blueprint (plan, 12/13)

Fourth language after Yoruba, Hausa and Swahili (notes/languages-rollout.md). FULL Igbo depth, its OWN setting: a
KwaZulu-Natal homestead village (umuzi) in green rolling hills. Standard isiZulu, Latin letters, clicks c q x (say-it
guides explain them), stress on the second-last syllable. Research: art/ZULU_RESEARCH.md. Every line flagged for native review.
The old filler lessons in `src/data/lessons/zulu.ts` stay below the new course until all 7 stages exist, then go.

## 1. The setting, 7 places = 7 stages

| # | Place | Section 1 | Section 2 | Section 3 |
|---|---|---|---|---|
| 1 | Esigcawini (the village meeting place) | Sawubona / Sanibonani, Unjani? -> Ngiyaphila, Igama lami ngu-..., Ngiyabonga, Sala / Hamba kahle | Greetings through the day (Ulale kahle?, Lala kahle, namhlanje / kusasa / izolo) | Respect: Baba / Mama / Gogo / Mkhulu, Sanibonani to an elder, both hands, Uxolo |
| 2 | Endlunkulu (Mkhulu's great hut) | At Mkhulu's: Ngena (come in), Hlala phansi, Ngicela / Ngiyabonga, amanzi + utshwala? no: tea (itiye) + ujeqe | Questions (ubani, yini, kuphi, nini, mangaki, ngani / ngoba) | Izaga (proverbs) |
| 3 | Isikole nesitolo sokudla (school + food stall) | school, food stall, counting 1-10 | In the classroom | Numbers 11-20 and age (Uneminyaka emingaki?) |
| 4 | Esitolo sikaBaba Dube (the spaza shop) | buying, colours (-bomvu, -mhlophe, -mnyama, -phuzi), prices in rand, phezu / phakathi / ngaphansi | I want, I have (ngifuna / nginayo) | Describing things |
| 5 | Emakethe (the market) | isishweshwe cloth stall, days of the week (uMsombuluko ... iSonto), bargaining, the body | Health (Ngiyagula, umtholampilo = clinic) | Getting around (itekisi, ibhasi, ihhashi) |
| 6 | Ekhishini likaMama (Mama's kitchen) | cooking, hungry / thirsty (ngilambile / ngomile), Zulu food, meals | Daily routine | Around the house (isibaya, egcekeni) |
| 7 | Umgcagco (the wedding) | indlamu dance + isigubhu, wishes (Halala!, Siyakuhalalisela), the feast | Zulu names (Sipho gift, Themba hope, Nomsa kindness, ...) | Izinganekwane (Kwasukasukela! -> Cosu!, Hlakanyana) |

## 2. The cast (Zulu names, own designs)

| Role | Name | Look |
|---|---|---|
| girl guide (woman role) | Nomsa | a blue isishweshwe dress, a beaded collar (ubuhlalu) |
| boy guide (ugo role) | Sipho | a green shirt, khaki shorts |
| elder (elder role) | Mkhulu Ndlovu | a brown jacket, a flat cap, a white beard, an isagila (knobkerrie) as a walking stick |
| drummer (obinna role) | Themba | dance dress: amabheshu (hide apron), white cow-tail armbands, a fur headband; the isigubhu drum |
| mother | Mama | the red isicholo hat of a married woman, a pleated black isidwaba skirt, a red + black beaded top |
| shopkeeper | Baba Dube | |

## 3. Art (Blender, same cameras and JSON as the others)
Village: round rondavels with grass thatch and mud-brick walls (some painted), the cattle kraal of stacked stones and
branches, aloes, green hills, euphorbia + acacia (umtholo). Scenes: Mkhulu's rondavel (obi scene), classroom, food
stall, kitchen, spaza shop, cloth stall (isishweshwe), room, body. Backdrops: rolling green hills of KwaZulu-Natal.

## 4. Real dishes (cooked with Mama in stage 6)
Uphuthu with amasi, isijingi (pumpkin porridge), amadumbe, umngqusho (samp and beans), ujeqe (steamed bread),
chakalaka. Four of them, sourced like notes/swahili-dishes.md. Money sign in pay steps: 'R'.

## 5. Build order
Same as Swahili: plan -> research + word list -> engine wiring (pack, words, checker) -> art -> stage 1 (21 lessons) ->
stages 2-7 -> dishes, titles, map, backdrops -> checks + bot sweep. Ids `zu-lesson-N`, `zu-s1b-`, `zu-s1c-`, `zu-kNa-`...
