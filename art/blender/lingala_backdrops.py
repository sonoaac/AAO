# Lingala lesson backdrops (12/14): an eye-level view across a Kinshasa quarter behind every lesson page. Runs
# igbo_backdrops.py with the Kinshasa builders (lingala_village_src.py: pastel cement-block houses with zinc roofs,
# Koko's lopango, Mama Nsimba's magazini, the seven Lingala places) and a green, low-hill far view: pale sand road,
# palms and mango trees, cassava fields, pastel houses with zinc roofs on the slopes (no round huts).
#
#   blender -b -P art/blender/lingala_backdrops.py -- <repo>/public/world/lingala/backdrop [percent]
#
# Writes far.webp + stage_1..7.webp (people sprites come from lingala_people.py ... backdrop).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
PATCHES = [
    ("src = open(os.path.join(HERE, 'igbo_village.py'), encoding='utf-8').read().split('# ── Build the scene')[0]",
     "import lingala_village_src\nsrc = lingala_village_src.source().split('# ── Build the scene')[0]"),
    ("forest = tex_mat('Forest', 'leaf', ['#2c5a3c', '#3f7a4c', '#6b9a5a'], scale=0.25, bump=0.4)",
     "forest = tex_mat('Forest', 'leaf', ['#3a6a40', '#4f8a50', '#7aa860'], scale=0.25, bump=0.35)"),
    ("    [G['round_hut'], G['shack'], G['adobe_house']][k % 3](p)",
     "    G['house'](p, 2.8, 2.2, 2.0, G['M'][G['PASTELS'][k % 5]], roof='zinc') if k % 3 else G['shack'](p)"),
]
path = os.path.join(HERE, 'igbo_backdrops.py')
src = open(path, encoding='utf-8').read()
for old, new in PATCHES:
    if old not in src:
        raise SystemExit(f'lingala_backdrops: patch not found: {old[:70]!r}')
    src = src.replace(old, new)
exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path})
