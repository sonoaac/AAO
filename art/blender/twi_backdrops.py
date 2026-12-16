# Twi lesson backdrops (12/14): an eye-level view across an Asante town behind every lesson page. Runs igbo_backdrops.py
# with the Asante town builders (twi_village_src.py: white-over-red houses with zinc roofs, the palace, Maame Esi's
# kiosk, the seven Twi places) and the forest-belt far view: red laterite road, palms, deep green forest ridges,
# cassava + yam mounds, square houses with rusty zinc roofs on the slopes (no round huts).
#
#   blender -b -P art/blender/twi_backdrops.py -- <repo>/public/world/twi/backdrop [percent]
#
# Writes far.webp + stage_1..7.webp (people sprites come from twi_people.py ... backdrop).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
PATCHES = [
    ("src = open(os.path.join(HERE, 'igbo_village.py'), encoding='utf-8').read().split('# ── Build the scene')[0]",
     "import twi_village_src\nsrc = twi_village_src.source().split('# ── Build the scene')[0]"),
    ("forest = tex_mat('Forest', 'leaf', ['#2c5a3c', '#3f7a4c', '#6b9a5a'], scale=0.25, bump=0.4)",
     "forest = tex_mat('Forest', 'leaf', ['#24513a', '#356f46', '#5d8f52'], scale=0.25, bump=0.45)"),
    ("    [G['round_hut'], G['shack'], G['adobe_house']][k % 3](p)",
     "    G['asante_house'](p, 2.8, 2.2, 2.0) if k % 3 else G['shack'](p)"),
]
path = os.path.join(HERE, 'igbo_backdrops.py')
src = open(path, encoding='utf-8').read()
for old, new in PATCHES:
    if old not in src:
        raise SystemExit(f'twi_backdrops: patch not found: {old[:70]!r}')
    src = src.replace(old, new)
exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path})
