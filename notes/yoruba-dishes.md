# Yoruba dishes cooked with Màámi (12/11)

Stage 6 (Màámi's kitchen) lessons each cook one real dish in `LiveCook` (data: `src/features/live/dishes_yo.ts`), the
same engine as the Igbo dishes with Nne (`notes/igbo-dishes.md`). Simplified to one pot; the real tip shows after each step.

| Lesson | Dish | Steps in the game |
|---|---|---|
| yo-k6a-1 cooking | Ìyán (pounded yam) | fire, yam in water, cover, wait, dish up (tip: pound in the odó), give |
| yo-k6a-3 Yoruba food | Àmàlà àti ẹ̀wẹ̀dú | fire, ẹ̀wẹ̀dú leaves, wait, ìrú, crayfish, salt, dish up, give |
| yo-k6a-4 meals | Mọ́ín-mọ́ín | fire, ground beans, pepper, onions, palm oil, crayfish, ewé leaves, cover, wait, dish up, give |
| yo-k6a-6 family dinner | Ẹ̀fọ́ rírò | fire, meat, palm oil, onions, ìrú, pepper, crayfish, cover, wait, ẹ̀fọ́ greens, dish up, give |

## What the sources say
- Ẹ̀wẹ̀dú: leaves plucked off the stems, washed, chopped or blended on the lowest setting; cooked with a little water,
  optional potash (kán ún) keeps them green and soft; mashed with the ìjábẹ̀ broom whisk; ìrú (the soft ìrú pẹ̀tẹ̀ is best)
  and crayfish; salt at the end; about 10 minutes, uncovered. Served with àmàlà, often with gbẹ̀gìrì and ọbẹ̀ ata (àbùlà).
- Àmàlà: èlùbọ́ (yam flour) stirred into boiling water with a wooden spatula; recipes disagree on adding it all at once or
  little by little; a cup of hot water kept back to adjust.
- Ìyán, mọ́ín-mọ́ín, ẹ̀fọ́ rírò: the usual home methods (not re-checked in a source this session; native review).

Sources: [Ewedu soup (Wikipedia)](https://en.wikipedia.com/wiki/Ewedu_soup), [Obe Ewedu (Ounje Aladun)](https://ounjealadun.com/2015/06/02/obe-ewedu-ewedu-soup/),
[Abula (Wikibooks)](https://en.wikibooks.org/wiki/Cookbook:Abula_(Nigerian_Three_Stews)), [Amala (Wikipedia)](https://en.wikipedia.org/wiki/Amala_(food)),
[Amala recipe (Chef Lola's Kitchen)](https://cheflolaskitchen.com/amala-recipe/), [Amala without lumps (Pulse)](https://www.pulse.ng/lifestyle/food-travel/diy-recipes-4-easy-steps-to-make-amala-without-lumps/57scmb4).

## Art
- Kitchen: `blender -b -P art/blender/yoruba_kitchen_live.py -- <repo>/public/world/yoruba/live 100` (the Igbo live kitchen
  on the Yoruba kitchen; layout JSON identical, so `kitchen_live.json` serves both). New pot looks: water, ewedu, efo, beans, moin, wraps.
- Food icons: `blender -b -P art/blender/yoruba_food.py -- <repo>/public/world/yoruba/food 100` (new: ewedu, efo, iru, elubo,
  ewa, ewe + the 4 dishes; copies the Igbo icons for the same things: yam, palm oil, onions, crayfish, meat, salt, pepper).
