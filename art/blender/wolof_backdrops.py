# Wolof lesson backdrops (12/16): an eye-level view across a Dakar neighbourhood behind every lesson page. Runs
# igbo_backdrops.py with the Wolof builders (wolof_village_src.py: flat-roofed cement houses, baobabs,
# neem trees, palms, the seven Wolof places) and a dry Sahel far view.
#
#   blender -b -P art/blender/wolof_backdrops.py -- <repo>/public/world/wolof/backdrop [percent]
#
# Writes far.webp + stage_1..7.webp (people sprites come from wolof_people.py ... backdrop).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
PATCHES = [
    ("src = open(os.path.join(HERE, 'igbo_village.py'), encoding='utf-8').read().split('# ── Build the scene')[0]",
     "import wolof_village_src\nsrc = wolof_village_src.source().split('# ── Build the scene')[0]"),
    ("forest = tex_mat('Forest', 'leaf', ['#2c5a3c', '#3f7a4c', '#6b9a5a'], scale=0.25, bump=0.4)",
     "forest = tex_mat('Forest', 'leaf', ['#7a7a48', '#93905a', '#b4ac76'], scale=0.25, bump=0.3)"),
    ("    [G['round_hut'], G['shack'], G['adobe_house']][k % 3](p)",
     "    G['adobe_house'](p) if k % 3 != 1 else G['house'](p, 2.8, 2.2, 2.0, G['M']['plaster'], roof='zinc')"),
]
path = os.path.join(HERE, 'igbo_backdrops.py')
src = open(path, encoding='utf-8').read()
for old, new in PATCHES:
    if old not in src:
        raise SystemExit(f'wolof_backdrops: patch not found: {old[:70]!r}')
    src = src.replace(old, new)
exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path})
