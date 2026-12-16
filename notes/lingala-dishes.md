# Lingala dishes cooked with Mama (12/14)

Stage 6 (Kuku ya Mama, Mama's kitchen) lessons each cook one real dish in `LiveCook` (`src/features/live/dishes_ln.ts`,
`COOK_LESSONS` in `liveWords.ts`, `COOK_KIT.lingala` in `dishes.ts`):

| Lesson | Dish | What it is |
|---|---|---|
| ln-k6a-1 cooking | Pondu | pounded cassava leaves boiled 1-2 h with onion, then red palm oil + smoked fish; with fufu or kwanga |
| ln-k6a-3 Congolese food | Madesu | soaked beans boiled soft, then cooked with oil, onion and tomatoes until creamy; with rice |
| ln-k6a-4 meals | Makemba | ripe plantain slices fried golden in hot oil |
| ln-k6a-6 family dinner | Nsoso na mwambe | chicken browned, then simmered in palm-nut sauce (moambe) with onion, tomato, pepper: the national dish |

Art: `blender -b -P art/blender/lingala_food.py -- <repo>/public/world/lingala/food 100` (icons; plantain / oil / palm oil /
onion / tomato / beans / chicken / smoked fish / salt / pepper reuse Igbo and Swahili icons; new: pondu, mwambe + 4 dishes) and
`blender -b -P art/blender/lingala_kitchen_live.py -- <repo>/public/world/lingala/live 100 <tmp json>` (pot looks water /
fryoil / pondu / madesu / makemba / mwambe; the layout matches `src/features/live/art/kitchen_live.json`, checked: identical).
Test: `Downloads/Afroslang_tests/cdp_cook_ln.mjs` (LES=ln-k6a-6 KIND=cook:mwambe PLAN=json taps by Lingala name:
nkoni, moto, nzungu, sani, mungwa, pilipili, Mama, i:<basket name>). Checked 12/14: nsoso na mwambe and pondu cooked
start to finish, +10 XP, no errors.

Written from general knowledge of everyday Kinshasa cooking; not checked against a printed source yet. Every Lingala
command (Tia ... na kati ya nzungu, Sopa mafuta, Zipa nzungu, Zela! Bilei ezali kobela, Bilei ebeli! Zwa sani, tia bilei,
Palado, pesa ngai bilei, Te!, Tolamba!, Matondi!) and the recipe details need a native cook's review.
