# Mooré lesson backdrops (12/17): an eye-level view across a Mossi town behind every lesson page. Runs
# igbo_backdrops.py with the Mooré builders (moore_village_src.py: banco houses, round thatch huts, baobabs,
# shea trees, the seven Mooré places) and a dry savanna far view.
#
#   blender -b -P art/blender/moore_backdrops.py -- <repo>/public/world/moore/backdrop [percent]
#
# Writes far.webp + stage_1..7.webp (people sprites come from moore_people.py ... backdrop).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
PATCHES = [
    ("src = open(os.path.join(HERE, 'igbo_village.py'), encoding='utf-8').read().split('# ── Build the scene')[0]",
     "import moore_village_src\nsrc = moore_village_src.source().split('# ── Build the scene')[0]"),
    ("forest = tex_mat('Forest', 'leaf', ['#2c5a3c', '#3f7a4c', '#6b9a5a'], scale=0.25, bump=0.4)",
     "forest = tex_mat('Forest', 'leaf', ['#6a7a44', '#84905a', '#a8a470'], scale=0.25, bump=0.3)"),
    ("    [G['round_hut'], G['shack'], G['adobe_house']][k % 3](p)",
     "    G['round_hut'](p) if k % 3 == 0 else (G['adobe_house'](p) if k % 3 == 1 else G['house'](p, 2.8, 2.2, 2.0, G['M']['adobe'], roof='zinc'))"),
    # red laterite earth + road
    ("tex_mat('RedEarth', 'ground', ['#c98a58', '#b9764a', '#a58a55', '#7f8a48'], bump=0.2, rough=1.0)",
     "tex_mat('RedEarth', 'ground', ['#c9845a', '#b8744c', '#a8805a', '#86804a'], bump=0.2, rough=1.0)"),
    ("road = tex_mat('Laterite', 'adobe', ['#b5603a', '#9c4f30'], scale=0.3, bump=0.15)",
     "road = tex_mat('Laterite', 'adobe', ['#b5603a', '#a4552f'], scale=0.3, bump=0.15)"),
    ("FLAT = mat('CatcherFlat2', '#c98a58', vary=0)", "FLAT = mat('CatcherFlat2', '#c9845a', vary=0)"),
]
path = os.path.join(HERE, 'igbo_backdrops.py')
src = open(path, encoding='utf-8').read()
for old, new in PATCHES:
    if old not in src:
        raise SystemExit(f'moore_backdrops: patch not found: {old[:70]!r}')
    src = src.replace(old, new)
exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path})
