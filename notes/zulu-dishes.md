# Zulu dishes cooked with Mama (12/14)

Stage 6 (Ekhishini likaMama) lessons each cook one real dish in `LiveCook` (`src/features/live/dishes_zu.ts`,
`COOK_LESSONS` in `liveWords.ts`):

| Lesson | Dish | What it is |
|---|---|---|
| zu-k6a-1 cooking | Amadumbe abilisiwe | amadumbe (taro) boiled in their skins with salt, peeled warm |
| zu-k6a-3 Zulu food | Uphuthu namasi | maize meal steamed without stirring, broken into crumbs, eaten with amasi (soured milk) |
| zu-k6a-4 meals | Isijingi | pumpkin boiled soft, maize meal stirred in: a sweet orange porridge |
| zu-k6a-6 family dinner | Umngqusho | samp + sugar beans soaked overnight, simmered 2-3 hours, onion + salt at the end |

Art: `blender -b -P art/blender/zulu_food.py -- <repo>/public/world/zulu/food 100` (icons; amadumbe / beans / onion / salt /
pepper reuse Igbo + Yoruba icons) and `blender -b -P art/blender/zulu_kitchen_live.py -- <repo>/public/world/zulu/live 100 <tmp json>`
(pot looks water / phuthu / jingi / samp; the layout matches `src/features/live/art/kitchen_live.json`).
Test: `Downloads/Afroslang_tests/cdp_cook_zu.mjs` (LES=zu-k6a-6 KIND=cook:umngqusho PLAN=json taps by Zulu name, i:<basket name>).

Written from general knowledge of everyday KwaZulu-Natal cooking; not checked against a printed source yet. Every Zulu
command (Faka … ebhodweni, Thela impuphu ungagovuzi, Vala ibhodwe, Linda! Ukudla kuyavuthwa, uphake) and the
recipe details need a native cook's review.
