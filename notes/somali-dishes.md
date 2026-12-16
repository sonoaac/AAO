# Somali dishes cooked with Hooyo (12/16)

Stage 6 section 1 lessons cook one real dish each in `LiveCook` (`src/features/live/dishes_so.ts`, `COOK_LESSONS` in `liveWords.ts`):

| Lesson | Dish | What it is |
|---|---|---|
| so-k6a-1 | Canjeero (laxoox) | sour flatbread: sorghum + white maize batter left overnight, poured thin on the round daawo pan, cooked on one side; breakfast with shaah |
| so-k6a-3 | Bariis iskukaris | rice cooked in one pot with meat, onion, tomato, cumin / cardamom / cloves; served with a banana |
| so-k6a-4 | Sambuusi | folded triangles of thin dough around minced meat + onion, fried; eaten at afur in Ramadan |
| so-k6a-6 | Hilib ari | goat meat browned with onion and xawaash, cooked slowly |

## Sources
- Wikipedia, "Somali cuisine": canjeero / laxoox is the main breakfast dish, eaten with honey, ghee, sesame or olive oil and tea, "smaller, thinner and sweeter" than injera; lunch rice spiced with cumin (kamuun), cardamom (heyl), cloves (dhagayare); iskukaris = "a hot pot of rice, vegetables and meat, a national staple"; rice served with a banana; sambuus = the triangular snack eaten at afur, the Somali samosa; goat meat and liver at breakfast with canjeero.
- Wikipedia, "Canjeero": sorghum flour + white cornmeal + warm water + yeast + salt, fermented overnight (old batter "dhanaanis" as a starter), cooked on the round pan "dhaawe / dawa".
- Not in those pages (common home recipes, native check): the sambuusi filling details, browning the goat meat before simmering, and which spices go in xawaash beyond cumin / cardamom / cloves.

## Words in the cooking lines
Checked with `sodict.py` against Larajasse 1897, Kirk, Sampson, ERIC ED036423, the Somali phrasebook and *Ilmada Ilmaha* (see `somali-dictionary-check.md`):
- found: dabool (cover), bisil (cooked, ripe), saxanka, dar / ku dar (add), dheriga, dabka, geli, shub, qaado, sii, xawaash, yaanyo, bur, burka, biyaha, basasha, bariiska, hilibka, saliidda (the last four in old spelling only).
- not found, so not used: daboolo, bislaaday, sambuusiga, digsiga, walaaq. "Sambuusi dheriga geli" keeps the plain noun.
- LiveCook words: Maya! / Aan karinno! / Mahadsanid!, tap names xaabo, cusbo, basbaas, saxan, dheri, dab, miis, baradho (all in `somaliWords.ts`).

Art: `blender -b -P art/blender/somali_kitchen_live.py -- <repo>/public/world/somali/live 100` (pot looks batter / iskukaris / fryoil / sambuusi / hilib) and `blender -b -P art/blender/somali_food.py -- <repo>/public/world/somali/food 100` (xawaash, sambuusi + 4 dish icons; the others copied from Hausa / Wolof / Swahili).
Test: `Downloads/Afroslang_tests/cdp_cook_so.mjs` (LES=so-k6a-3 KIND=cook:iskukaris PLAN=json taps by Somali name, i:<basket name>). All 4 dishes cooked through 12/16, no errors.
Every Somali line needs native review.
