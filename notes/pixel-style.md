# 2D pixel style for the Igbo world (12/07/2026)

User: "research sim and recreate it but 2d pixel style". The Sims-style Blender village and scenes, redrawn as pixel art. The art is our own, made from our own renders; nothing is copied from The Sims or any other game.

## Research
- Two ways to turn 3D into pixel art: render small with no anti-aliasing, or render big and then downscale + quantise + outline on the pixel grid and scale back with nearest-neighbour ([Blender Studio: 3D pixel art](https://studio.blender.org/blog/3d-pixel-art-in-blender), [BNPR pixel-art basics](https://bnpr.gitbook.io/bnpr/pixel-art/pixel-art-basics), [Pixelizing 3D objects](https://medium.com/@elliotbentine/pixelizing-3d-objects-b55ec33328f1)).
- Pick colours in a perceptual space: Blender works in linear colour, and naive posterising muddies it.
- Top-down towns: 16×16 tiles, ~16–32 colours with shared terrain palettes, outlines for readability on small sprites ([LPC style guide](https://lpc.opengameart.org/static/LPC-Style-Guide/build/styleguide.html), [Slynyrd: city builder](https://www.slynyrd.com/blog/2024/7/25/pixelblog-51-city-builder), [Slynyrd: top-down interiors](https://www.slynyrd.com/blog/2021/11/30/pixelblog-35-top-down-interiors)).

## What was built: `python art/pixelize.py` (~30 s, no Blender needed)
- Input: every picture in `public/world/igbo/**` + `world/characters/guide_west*`. Output: the same names and sizes in `public/world/igbo-px/**` and `world/characters-px/`, so every tap box, walk path and map position still lines up.
- Grid: village map 6 px cells (2000×1280 → 333×213), scenes 4 px (960×600 → 240×150), lesson backdrops 5 px, people 3 px (300×360 → 100×120).
- One palette per set of pictures shown together (k-means in OKLab): the village map 32, people 40, each scene 48 (the room's six states share one, the ball's five states share one).
- People: in each cell, keep the most different pixel when the cell has high contrast, so eyes and mouths survive. 1 px outline in warm near-black `#2b171f`. Lone specks removed.
- Houses and trees on the map: no outline. Their Blender shadow becomes one flat warm-dark step at 35%, so they sit on the ground without black blobs.
- App: `src/features/world/artStyle.ts` `igboArt(path)`. A **👾 Pixel / 🧊 3D** switch sits under the header on the Igbo world (localStorage `afroslang_art`, Pixel by default, switching reloads). `image-rendering: pixelated` in `globals.css` keeps the pixels sharp.

## Known gaps / next
- The people walking on the village map are still the old SVG vector figures, not pixel sprites.
- Busy fabric patterns (Ugo's shirt, Adaeze's wrapper) turn noisy at 100×120. Hand-touching the sprites, or rendering them with flat colours, would clean that up.
- The room's lamp light shows as rings (banding). A flat-shaded room render or light dithering would help.
- To change the look: edit the cell sizes / palette sizes in `art/pixelize.py`, then re-run it after any new Blender render.
