# Amharic lesson backdrops (12/18): an eye-level view across an Ethiopian highland town behind every lesson page. Runs
# igbo_backdrops.py with the Amharic builders (amharic_village_src.py: tukuls, chika houses with zinc, eucalyptus,
# warka trees, the seven Amharic places) and a far view of green highland fields under tall flat-topped ambas.
#
#   blender -b -P art/blender/amharic_backdrops.py -- <repo>/public/world/amharic/backdrop [percent]
#
# Writes far.webp + stage_1..7.webp (people sprites come from amharic_people.py ... backdrop).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
PATCHES = [
    ("src = open(os.path.join(HERE, 'igbo_village.py'), encoding='utf-8').read().split('# ── Build the scene')[0]",
     "import amharic_village_src\nsrc = amharic_village_src.source().split('# ── Build the scene')[0]"),
    ("forest = tex_mat('Forest', 'leaf', ['#2c5a3c', '#3f7a4c', '#6b9a5a'], scale=0.25, bump=0.4)",
     "forest = tex_mat('Forest', 'leaf', ['#5a7a3c', '#6e8a4a', '#8a9a5a'], scale=0.25, bump=0.3)"),
    # tall flat-topped ambas in the haze
    ("    ball((-90 + k * 32 + random.uniform(-8, 8), 230 + random.uniform(-15, 15), -6), (38, 24, 22 + random.uniform(-4, 8)), haze, sub=3)",
     "    ball((-90 + k * 32 + random.uniform(-8, 8), 230 + random.uniform(-15, 15), -6), (42, 26, 30 + random.uniform(-4, 8)), haze, sub=3)"),
    ("tex_mat('RedEarth', 'ground', ['#c98a58', '#b9764a', '#a58a55', '#7f8a48'], bump=0.2, rough=1.0)",
     "tex_mat('RedEarth', 'ground', ['#9a9a5e', '#8a8c52', '#a08a5c', '#6e7c44'], bump=0.2, rough=1.0)"),
    ("road = tex_mat('Laterite', 'adobe', ['#b5603a', '#9c4f30'], scale=0.3, bump=0.15)",
     "road = tex_mat('Laterite', 'adobe', ['#a8704a', '#986240'], scale=0.3, bump=0.15)"),
    ("FLAT = mat('CatcherFlat2', '#c98a58', vary=0)", "FLAT = mat('CatcherFlat2', '#9a9a5e', vary=0)"),
    # teff fields: no yam stakes
    ("            G['rod']((x, y, 0.3), (x + 0.1, y, 1.7), 0.03, M['wood'], verts=4)\n            ball((x + 0.1, y, 1.5), (0.22, 0.22, 0.3), M['leaf'], sub=1)\n", ""),
    # eucalyptus instead of palms
    ("        G['palm'](p, random.uniform(1.0, 1.5), (random.uniform(-0.3, 0.3), random.uniform(-0.3, 0.3)))",
     "        G['eucalyptus'](p, random.uniform(1.1, 1.6))"),
    ("    G['palm'](Vector((x, 9 + random.uniform(-1, 2), 0)), 1.35, (random.uniform(-0.25, 0.25), 0.1))",
     "    G['eucalyptus'](Vector((x, 9 + random.uniform(-1, 2), 0)), 1.4)"),
    ("    [G['round_hut'], G['shack'], G['adobe_house']][k % 3](p)",
     "    G['round_hut'](p) if k % 3 != 1 else G['zinc_house'](p, 2.8, 2.0, 2.0)"),
]
path = os.path.join(HERE, 'igbo_backdrops.py')
src = open(path, encoding='utf-8').read()
for old, new in PATCHES:
    if old not in src:
        raise SystemExit(f'amharic_backdrops: patch not found: {old[:70]!r}')
    src = src.replace(old, new)
exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path})
