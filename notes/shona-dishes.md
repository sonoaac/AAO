# Shona dishes: cooking with Amai in stage 6 (12/14)

Same engine as Igbo / Lingala (`LiveCook`, `src/features/live/dishes_sn.ts`, `COOK_KIT.shona`, `COOK_LESSONS` in `liveWords.ts`).
Amai = the kitchen cook (`/world/shona/talk/mama`). Every Shona line needs native review.

| Lesson | Dish | What it is |
|---|---|---|
| sn-k6a-1 | Sadza | white maize meal (upfu) stirred into boiling water until stiff; the daily staple |
| sn-k6a-3 | Muriwo une dovi | leafy greens (covo / rape / pumpkin leaves) with onion, tomato and peanut butter |
| sn-k6a-4 | Mupunga une dovi | rice with peanut butter stirred through |
| sn-k6a-6 | Huku | chicken stew with onion and tomato (guests, Sundays, festivals) |

Basket names: upfu, muriwo, dovi, mupunga, hanyanisi, madomasi, mafuta, huku. Kitchen: huni (firewood), moto (fire),
hari (pot), ndiro (plate), munyu (salt), mhiripiri (pepper), tafura (table), Amai.
Sadza has one maize-meal step (a basket item can only go in once): the tip explains "a little first, then more".

Art: `blender -b -P art/blender/shona_kitchen_live.py -- <repo>/public/world/shona/live 100` (pot looks water, sadza, dovi,
dovirice; huku uses broth + red) and `blender -b -P art/blender/shona_food.py -- <repo>/public/world/shona/food 100`
(dovi bowl + the four dish plates; other icons copied from Zulu / Igbo / Hausa / Swahili).

Test: `Downloads/Afroslang_tests/cdp_cook_sn.mjs` (LES=sn-k6a-1 KIND=cook:sadza PLAN=json taps by Shona name, i:<basket name>).
Checked 12/14: all four dishes cooked start to finish, +10 XP, no errors.

Sources: ZimboKitchen recipes (sadza, muriwo une dovi, dovi rice), Zimbabwe food guides; general knowledge of Shona home
cooking. Native review needed for all commands.
