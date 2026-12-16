# Yoruba lesson backdrops (12/11): an eye-level view across Yorubaland behind every lesson page. Runs igbo_backdrops.py
# with the Yoruba town builders (yoruba_village_src.py: laterite, rust zinc roofs, the seven Yoruba places) and a
# Yoruba far view: granite inselbergs (like Ọlọ́mọ̀ Rock at Abẹ́òkúta and the Ìdànrè hills) over the forest hills,
# rectangular zinc-roof homes along the road, fewer oil palms.
#
#   blender -b -P art/blender/yoruba_backdrops.py -- <repo>/public/world/yoruba/backdrop [percent]
#
# Writes far.webp + stage_1..7.webp (people sprites come from yoruba_people.py ... backdrop).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
PATCHES = [
    ("src = open(os.path.join(HERE, 'igbo_village.py'), encoding='utf-8').read().split('# ── Build the scene')[0]",
     "import yoruba_village_src\nsrc = yoruba_village_src.source().split('# ── Build the scene')[0]"),
    ("for k in range(9):\n    ball((-80 + k * 21",
     "granite = tex_mat('Granite', 'adobe', ['#8d877c', '#a39b8d'], scale=0.08, bump=0.5)\n"
     "for (gx, gy, gr, gh) in [(-46, 150, 16, 19), (-30, 168, 10, 13), (34, 140, 14, 16), (58, 175, 18, 22), (8, 205, 12, 15)]:\n"
     "    ball((gx, gy, -2), (gr, gr * 0.8, gh), granite, sub=3, lumpy=1.4)        # bare granite domes (inselbergs)\n"
     "for k in range(9):\n    ball((-80 + k * 21"),
    ("    if random.random() < 0.6:\n        G['palm'](p,", "    if random.random() < 0.35:\n        G['palm'](p,"),
    ("    [G['round_hut'], G['shack'], G['adobe_house']][k % 3](p)",
     "    [lambda q: G['house'](q, 3.0, 2.2, 1.9, M['plaster'], roof='zinc'), G['shack'],\n"
     "     lambda q: G['house'](q, 2.8, 2.1, 1.9, M['mud'], roof='zinc')][k % 3](p)"),
]
path = os.path.join(HERE, 'igbo_backdrops.py')
src = open(path, encoding='utf-8').read()
for old, new in PATCHES:
    if old not in src:
        raise SystemExit(f'yoruba_backdrops: patch not found: {old[:70]!r}')
    src = src.replace(old, new)
exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path})
