# Wolof dishes: cooking with Yaay (12/16)

Four stage 6 lessons each cook one real Senegalese dish in LiveCook (`src/features/live/dishes_wo.ts`, `COOK_LESSONS` in `liveWords.ts`):

| Lesson | Dish | What it is |
|---|---|---|
| wo-k6a-1 | Ceebu jën | fish + vegetables cooked in a red tomato sauce, taken out, then broken rice cooked in that broth (UNESCO 2021) |
| wo-k6a-3 | Yàssa ginaar | chicken marinated in lime + many onions, browned, then cooked slowly in the onions; with white rice |
| wo-k6a-4 | Maafe | meat browned with onion, then cooked in tomato + groundnut paste (gerte) until the oil rises; with rice |
| wo-k6a-6 | Ceere | millet flour (dugub) rolled into grains, steamed in a couscoussier; with a sauce or soow (curdled milk) |

Commands are the stage 6 kitchen lines (Tegal matt ci safara si, Sottil xorom ci cin li) + Muural cin li (cover the pot),
Xaar tuuti! (wait a little), Ñor na! Jëlal ndab. (it is cooked, take a plate), Jox ma ndab li, su la neexee. LiveCook words:
Déedéet! (no), Nanu togg! (let's cook), Jërëjëf! (thanks). LiveCook has no water step, so ceere's tip says the millet
steams above the water.

Art: `blender -b -P art/blender/wolof_kitchen_live.py -- <repo>/public/world/wolof/live 100` (pot looks water, rice, yassa,
maafe, ceere; the rest use oil / red / broth) and `blender -b -P art/blender/wolof_food.py -- <repo>/public/world/wolof/food 100`
(gerte bowl, limes, dugub bowl, the four dish plates; other icons copied from Hausa / Igbo / Swahili / Chichewa).

Test: `Downloads/Afroslang_tests/cdp_cook_wo.mjs` (LES=wo-k6a-1 KIND=cook:ceebujen PLAN=json taps by Wolof name:
matt, safara, cin, ndab, xorom, kaani, Yaay, i:<basket name>). Checked 12/16: all four dishes cooked start to finish, +10 XP, no errors.

Words checked in the dictionaries (`notes/wolof-dictionary-check.md` sources): tamaate, gerte (peanuts), laax, limon, xaaral
and Jox ma in Peace Corps ED226616 / micro_IA courses; Kobès 1923: MUR v.t. couvrir (-> muur / muural), DUGUP mil
(-> dugub); cere = millet couscous (Peace Corps); pombiteer, taabal in the courses. Not backed yet: nanu (let us), yëngal
(stir), soow (only as a heading): native review. Recipes: UNESCO "Ceebu jën, a culinary art of Senegal" (2021);
common Senegalese recipe pages for yassa, mafé, thiéré. Native review needed for every command.
