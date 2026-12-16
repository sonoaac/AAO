# Shona lesson backdrops (12/14): an eye-level view across a village near Masvingo behind every lesson page. Runs
# igbo_backdrops.py with the Shona builders (shona_village_src.py: round thatched huts + brick houses with zinc roofs,
# granite kopjes, Sekuru's dare, Mai Moyo's chitoro, the seven Shona places) and a dry, olive-green far view.
#
#   blender -b -P art/blender/shona_backdrops.py -- <repo>/public/world/shona/backdrop [percent]
#
# Writes far.webp + stage_1..7.webp (people sprites come from shona_people.py ... backdrop).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
PATCHES = [
    ("src = open(os.path.join(HERE, 'igbo_village.py'), encoding='utf-8').read().split('# ── Build the scene')[0]",
     "import shona_village_src\nsrc = shona_village_src.source().split('# ── Build the scene')[0]"),
    ("forest = tex_mat('Forest', 'leaf', ['#2c5a3c', '#3f7a4c', '#6b9a5a'], scale=0.25, bump=0.4)",
     "forest = tex_mat('Forest', 'leaf', ['#55663a', '#6f7d48', '#9a9a60'], scale=0.25, bump=0.35)"),
    ("    [G['round_hut'], G['shack'], G['adobe_house']][k % 3](p)",
     "    G['round_hut'](p) if k % 3 else G['house'](p, 2.8, 2.2, 2.0, G['M']['brick'], roof='zinc')"),
]
path = os.path.join(HERE, 'igbo_backdrops.py')
src = open(path, encoding='utf-8').read()
for old, new in PATCHES:
    if old not in src:
        raise SystemExit(f'shona_backdrops: patch not found: {old[:70]!r}')
    src = src.replace(old, new)
exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path})
