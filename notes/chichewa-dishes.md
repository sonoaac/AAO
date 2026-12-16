# Chichewa dishes: cooking with Amayi (12/15)

Four stage 6 lessons each cook one real Malawian dish in LiveCook (`src/features/live/dishes_ny.ts`, `COOK_LESSONS` in `liveWords.ts`):

| Lesson | Dish | What it is |
|---|---|---|
| ny-k6a-1 cooking | Nsima | white maize flour (ufa) stirred into boiling water until stiff, shaped into ntanda lumps |
| ny-k6a-3 Malawian food | Mpiru wotendera | mustard greens boiled with tomato + onion, then nsinjiro (pounded groundnut flour) stirred in |
| ny-k6a-4 meals | Chambo | Lake Malawi tilapia simmered in onion + tomato fried in oil, with nsima + pumpkin leaves |
| ny-k6a-6 Sunday dinner | Nkhuku | chicken boiled, then simmered with onion + tomato |

Nsima has one flour step (a basket item can only go in once): the tip explains "a little first, then more".
Commands are singular imperatives like the stage 6 kitchen lines (Ika nkhuni pamoto, Thira mchere, Phimba mphika, Takasa!).

Art: `blender -b -P art/blender/chichewa_kitchen_live.py -- <repo>/public/world/chichewa/live 100` (pot looks water, nsima,
nsinjiro; chambo + nkhuku use oil / red / broth) and `blender -b -P art/blender/chichewa_food.py -- <repo>/public/world/chichewa/food 100`
(nsinjiro bowl, a modelled chambo on a plate, the four dish plates; other icons copied from Zulu / Igbo / Swahili).

Test: `Downloads/Afroslang_tests/cdp_cook_ny.mjs` (LES=ny-k6a-1 KIND=cook:nsima PLAN=json taps by Chichewa name, i:<basket name>).
Checked 12/15: all four dishes cooked start to finish, +10 XP, no errors.

Words: ufa, phwetekere, phimba, dikira, -psa are in Scott & Hetherwick 1929; anyezi (from English "onions") is on Wiktionary;
mpiru, nsinjiro, nkhwani from Malawian recipe pages. Sources: Orant Charities Africa "How to make mpiru otendera";
UN Tourism African gastronomy, Malawi ("Chambo stew mama's"); The Foreign Fork, nsima and ndiwo; IFAD Recipes for Change
(nsima with chicken). Native review needed for all commands.
