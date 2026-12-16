# Somali lesson backdrops (12/16): an eye-level view across a Somali coast town behind every lesson page. Runs
# igbo_backdrops.py with the Somali builders (somali_village_src.py: white coral-stone houses, acacias,
# palms, the seven Somali places) and a dry bush far view.
#
#   blender -b -P art/blender/somali_backdrops.py -- <repo>/public/world/somali/backdrop [percent]
#
# Writes far.webp + stage_1..7.webp (people sprites come from somali_people.py ... backdrop).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
PATCHES = [
    ("src = open(os.path.join(HERE, 'igbo_village.py'), encoding='utf-8').read().split('# ── Build the scene')[0]",
     "import somali_village_src\nsrc = somali_village_src.source().split('# ── Build the scene')[0]"),
    ("forest = tex_mat('Forest', 'leaf', ['#2c5a3c', '#3f7a4c', '#6b9a5a'], scale=0.25, bump=0.4)",
     "forest = tex_mat('Forest', 'leaf', ['#8a8450', '#a39c64', '#c2b680'], scale=0.25, bump=0.3)"),
    ("    [G['round_hut'], G['shack'], G['adobe_house']][k % 3](p)",
     "    G['adobe_house'](p) if k % 3 != 1 else G['house'](p, 2.8, 2.2, 2.0, G['M']['plaster'], roof='zinc')"),
    # pale coast sand + a sandy road instead of red earth and laterite
    ("tex_mat('RedEarth', 'ground', ['#c98a58', '#b9764a', '#a58a55', '#7f8a48'], bump=0.2, rough=1.0)",
     "tex_mat('RedEarth', 'ground', ['#e6d2a2', '#d8c08a', '#c2ad7c', '#9a9a62'], bump=0.2, rough=1.0)"),
    ("road = tex_mat('Laterite', 'adobe', ['#b5603a', '#9c4f30'], scale=0.3, bump=0.15)",
     "road = tex_mat('Laterite', 'adobe', ['#efe2c0', '#e2d2aa'], scale=0.3, bump=0.15)"),
    ("FLAT = mat('CatcherFlat2', '#c98a58', vary=0)", "FLAT = mat('CatcherFlat2', '#e6d2a2', vary=0)"),
]
path = os.path.join(HERE, 'igbo_backdrops.py')
src = open(path, encoding='utf-8').read()
for old, new in PATCHES:
    if old not in src:
        raise SystemExit(f'somali_backdrops: patch not found: {old[:70]!r}')
    src = src.replace(old, new)
exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path})
