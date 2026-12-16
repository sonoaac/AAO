# Swahili dishes cooked with Mama (12/13)

Stage 6 "Jikoni kwa Mama": four lessons each cook one real coast dish in `LiveCook` (`src/features/live/dishes_sw.ts`,
`COOK_LESSONS` in `liveWords.ts`). Every Swahili line needs native review.

| Lesson | Dish | Pot looks |
|---|---|---|
| sw-k6a-1 Tupike! | Muhogo wa kuchemsha (boiled cassava) | water |
| sw-k6a-3 Chakula cha pwani | Wali wa nazi (coconut rice) | rice |
| sw-k6a-4 Milo | Maandazi (fried dough, breakfast) | fryoil -> mandazi |
| sw-k6a-6 Chakula cha familia | Maharage ya nazi (beans in coconut) | water -> maharage |

Art:
- kitchen + pots: `blender -b -P art/blender/swahili_kitchen_live.py -- <repo>/public/world/swahili/live 100 <repo>/src/features/live/art/kitchen_live.json`
- food icons: `blender -b -P art/blender/swahili_food.py -- <repo>/public/world/swahili/food 100` (muhogo, nazi, tui, unga + 4 dish icons; rice / beans / oil / onion / salt / pepper copied from Igbo + Yoruba)
- cook sprite: `public/world/swahili/talk/mama*.webp` (swahili_people.py mama)

Kitchen words (COOK_KIT.swahili): kiazi kikuu, kuni, chumvi, pilipili, sahani, sufuria, moto, meza, Mama; Hapana! / Tupike! / Asante!

Sources used for the order and tips (general coast home cooking, check with a native cook): coconut milk (tui) squeezed from
grated coconut on the mbuzi; wali wa nazi cooked covered on low heat; maandazi with cardamom + coconut milk, cut in
triangles; maharage ya nazi finished with the coconut milk last on a low fire so it does not split.

Test: `Downloads/Afroslang_tests/cdp_cook_sw.mjs` (KIND=cook:<id>, LES=<lesson>, PLAN=json taps by Swahili name, i:<basket name>).
