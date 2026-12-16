# Swahili lesson backdrops (12/13): an eye-level view along the Lamu-style coast behind every lesson page. Runs
# igbo_backdrops.py with the Swahili town builders (swahili_village_src.py: lime-washed coral houses, makuti roofs,
# carved doors, the seven Swahili places) and a coast far view: pale coral sand, low green coastal scrub, a sea-blue
# haze on the horizon, cassava rows instead of yam mounds, many coconut palms and mango trees.
#
#   blender -b -P art/blender/swahili_backdrops.py -- <repo>/public/world/swahili/backdrop [percent]
#
# Writes far.webp + stage_1..7.webp (people sprites come from swahili_people.py ... backdrop).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
PATCHES = [
    ("src = open(os.path.join(HERE, 'igbo_village.py'), encoding='utf-8').read().split('# ── Build the scene')[0]",
     "import swahili_village_src\nsrc = swahili_village_src.source().split('# ── Build the scene')[0]"),
    ("GROUND = link(bpy.context.object, tex_mat('RedEarth', 'ground', ['#c98a58', '#b9764a', '#a58a55', '#7f8a48'], bump=0.2, rough=1.0))",
     "GROUND = link(bpy.context.object, tex_mat('CoralSand', 'ground', ['#e6d6b0', '#d9c69c', '#c4b48a', '#9a9a62'], bump=0.2, rough=1.0))"),
    ("forest = tex_mat('Forest', 'leaf', ['#2c5a3c', '#3f7a4c', '#6b9a5a'], scale=0.25, bump=0.4)",
     "forest = tex_mat('CoastScrub', 'leaf', ['#3f6a48', '#567f52', '#7a9a62'], scale=0.25, bump=0.35)"),
    ("haze = mat('HazeHill', '#8fb3a0', vary=0.06, scale=0.2)", "haze = mat('HazeSea', '#8fb8c0', vary=0.04, scale=0.2)"),
    ("road = tex_mat('Laterite', 'adobe', ['#b5603a', '#9c4f30'], scale=0.3, bump=0.15)",
     "road = tex_mat('SandRoad', 'adobe', ['#efe2c4', '#e2d2ae'], scale=0.3, bump=0.12)"),
    ("            ball((x, y, 0.05), (0.55, 0.55, 0.42), M['mound'], sub=2)",
     "            ball((x, y, 0.05), (0.55, 0.55, 0.32), M['mound'], sub=2)                       # cassava (muhogo) rows"),
    ("        G['round_tree'](p, random.uniform(1.0, 1.6))", "        G['mango'](p, random.uniform(1.0, 1.4))"),
    ("    [G['round_hut'], G['shack'], G['adobe_house']][k % 3](p)", "    G['swahili_house'](p)"),
]
path = os.path.join(HERE, 'igbo_backdrops.py')
src = open(path, encoding='utf-8').read()
for old, new in PATCHES:
    if old not in src:
        raise SystemExit(f'swahili_backdrops: patch not found: {old[:70]!r}')
    src = src.replace(old, new)
exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path})
