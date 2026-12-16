# Hausa dishes cooked with Inna (12/13)

Stage 6 (Inna's kitchen) lessons each cook one real dish in `LiveCook` (data: `src/features/live/dishes_ha.ts`), the
same engine as Igbo (Nne) and Yoruba (Màámi). Simplified to one pot; the real tip shows after each step.

| Lesson | Dish | Steps in the game |
|---|---|---|
| ha-k6a-1 cooking | Dafaffiyar doya (boiled yam) | fire, yam in water, a little salt, cover, wait, dish up, give |
| ha-k6a-3 Hausa food | Tuwon shinkafa (rice tuwo) | fire, rice, cover, wait, dish up (tip: mash + stir with the muciya, shape in a calabash), give |
| ha-k6a-4 meals | Ƙosai (bean fritters, breakfast) | fire, groundnut oil, bean paste, wait, dish up, give |
| ha-k6a-6 family dinner | Miyan kuka (baobab leaf soup) | fire, meat, onions, cover, wait, daddawa, pepper, kuka, salt, dish up, give |

Kitchen words: itace (firewood), wuta (fire), tukunya (pot), faranti (plate), tebur (table), gishiri, barkono, doya.
Commands are imperatives (Sa … cikin tukunya, Rufe tukunya, Jira!, Ɗauki faranti, Ba ni …), so they fit a boy or a girl.

## Art
- Kitchen: `blender -b -P art/blender/hausa_kitchen_live.py -- <repo>/public/world/hausa/live 100` (the Igbo live
  kitchen on the Hausa kitchen patches + pot looks water / rice / fryoil / kosai / kuka).
- Icons: `blender -b -P art/blender/hausa_food.py -- <repo>/public/world/hausa/food 100` (new: kuka powder, daddawa,
  dish_tuwo, dish_kuka, dish_kosai; the rest are copied from the Igbo / Yoruba icons by name).
- Test: `Downloads/Afroslang_tests/cdp_cook_ha.mjs` (LES=ha-k6a-6 KIND=cook:kuka PLAN=json taps by Hausa name, i:<tray name>).

## Known from general sources (not re-checked this session; native review)
- Miyan kuka: kuka = dried baobab leaves ground to powder; stock of meat (or dried fish), onion, pepper, daddawa; the
  powder is sprinkled in while whisking at the end so it doesn't lump and isn't cooked long. Eaten with tuwo.
- Tuwon shinkafa: soft short-grain rice boiled with extra water until it breaks down, mashed and turned with a wooden
  stick, shaped into balls in a wet calabash or bowl. Tuwon masara / dawa use flour stirred into boiling water instead.
- Ƙosai: black-eyed beans soaked, skins off, ground with pepper + onion, salted, beaten light, fried by the spoonful in
  hot groundnut oil; breakfast with koko or kunu (= akara in the south).
- Dafaffiyar doya: yam boiled with a pinch of salt, eaten with a pepper-oil sauce, egg or miya.
- Native review: "Sa kuka a hankali, juya miya", "zuba miya / abinci" (plain imperatives, no ka / ki), "wake (niƙaƙƙe)" as the paste name,
  "Miya ta nuna", "Abinci ya nuna", "A'a!", "Mu dafa!".
