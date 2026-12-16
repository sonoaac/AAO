# Zulu lesson backdrops (12/14): an eye-level view across a KwaZulu-Natal homestead behind every lesson page. Runs
# igbo_backdrops.py with the Zulu town builders (zulu_village_src.py: rondavels, the iqhugwane + isibaya, the spaza, the
# seven Zulu places) and a green far view: grassy rolling hills, blue-green haze ridges, a red-brown dirt road, maize
# rows instead of yam mounds, round trees and aloes, round houses scattered on the slopes.
#
#   blender -b -P art/blender/zulu_backdrops.py -- <repo>/public/world/zulu/backdrop [percent]
#
# Writes far.webp + stage_1..7.webp (people sprites come from zulu_people.py ... backdrop).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
PATCHES = [
    ("src = open(os.path.join(HERE, 'igbo_village.py'), encoding='utf-8').read().split('# ── Build the scene')[0]",
     "import zulu_village_src\nsrc = zulu_village_src.source().split('# ── Build the scene')[0]"),
    ("GROUND = link(bpy.context.object, tex_mat('RedEarth', 'ground', ['#c98a58', '#b9764a', '#a58a55', '#7f8a48'], bump=0.2, rough=1.0))",
     "GROUND = link(bpy.context.object, tex_mat('Grassland', 'ground', ['#9aa262', '#86924f', '#a5794e', '#6c7c40'], bump=0.2, rough=1.0))"),
    ("forest = tex_mat('Forest', 'leaf', ['#2c5a3c', '#3f7a4c', '#6b9a5a'], scale=0.25, bump=0.4)",
     "forest = tex_mat('GrassHills', 'leaf', ['#5f7f44', '#76924f', '#94a764'], scale=0.25, bump=0.3)"),
    ("haze = mat('HazeHill', '#8fb3a0', vary=0.06, scale=0.2)", "haze = mat('HazeRidge', '#93ac9c', vary=0.05, scale=0.2)"),
    ("road = tex_mat('Laterite', 'adobe', ['#b5603a', '#9c4f30'], scale=0.3, bump=0.15)",
     "road = tex_mat('DirtRoad', 'adobe', ['#a8714c', '#946243'], scale=0.3, bump=0.15)"),
    ("            ball((x, y, 0.05), (0.55, 0.55, 0.42), M['mound'], sub=2)",
     "            ball((x, y, 0.05), (0.45, 0.45, 0.3), M['mound'], sub=2)                        # maize rows"),
    ("    [G['round_hut'], G['shack'], G['adobe_house']][k % 3](p)", "    G['rondavel'](p)"),
    # inland KwaZulu-Natal has no palms: round trees and aloes instead
    ("    if random.random() < 0.6:\n        G['palm'](p, random.uniform(1.0, 1.5), (random.uniform(-0.3, 0.3), random.uniform(-0.3, 0.3)))",
     "    if random.random() < 0.3:\n        G['aloe'](p, random.uniform(1.2, 1.8))"),
    ("    G['palm'](Vector((x, 9 + random.uniform(-1, 2), 0)), 1.35, (random.uniform(-0.25, 0.25), 0.1))",
     "    G['round_tree'](Vector((x, 9 + random.uniform(-1, 2), 0)), 1.25)\n    G['aloe'](Vector((x * 0.8, 7.5, 0)), 1.1)"),
]
path = os.path.join(HERE, 'igbo_backdrops.py')
src = open(path, encoding='utf-8').read()
for old, new in PATCHES:
    if old not in src:
        raise SystemExit(f'zulu_backdrops: patch not found: {old[:70]!r}')
    src = src.replace(old, new)
exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path})
