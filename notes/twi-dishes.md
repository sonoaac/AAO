# Twi dishes cooked with Maame (12/14)

Stage 6 (Gyaade, Maame's kitchen) lessons each cook one real dish in `LiveCook` (`src/features/live/dishes_tw.ts`,
`COOK_LESSONS` in `liveWords.ts`):

| Lesson | Dish | What it is |
|---|---|---|
| tw-k6a-1 cooking | Ampesi | yam + green plantain boiled soft, eaten with kontomire or garden egg stew |
| tw-k6a-3 Akan food | Nkatenkwan | groundnut soup: meat, onion, tomatoes, groundnut paste, simmered until the oil rises; with fufu |
| tw-k6a-4 meals | Kelewele | ripe plantain cubes with ginger, pepper and salt, fried dark golden |
| tw-k6a-6 family dinner | Ɛtɔ | boiled yam mashed with red palm oil + onion, boiled eggs on top: the festival dish |

Art: `blender -b -P art/blender/twi_food.py -- <repo>/public/world/twi/food 100` (icons; yam / plantain / oil / palm oil /
onion / tomato / meat / salt / pepper reuse Igbo, Yoruba and Swahili icons) and
`blender -b -P art/blender/twi_kitchen_live.py -- <repo>/public/world/twi/live 100 <tmp json>` (pot looks water / fryoil /
kele / nkate / eto; the layout matches `src/features/live/art/kitchen_live.json`, checked: identical).
Test: `Downloads/Afroslang_tests/cdp_cook_tw.mjs` (LES=tw-k6a-6 KIND=cook:eto PLAN=json taps by Twi name, i:<basket name>).
Checked 12/14: ɛtɔ and kelewele cooked start to finish, +10 XP, no errors.

Written from general knowledge of everyday Asante cooking; not checked against a printed source yet. Every Twi
command (Fa ... gu kuku no mu, Kata kuku no so, Twɛn! Aduane no rebene, Aduane no abene! Fa prɛte, na gu mu, tia, fra)
and the recipe details need a native cook's review.
