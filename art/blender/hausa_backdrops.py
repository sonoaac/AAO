# Hausa lesson backdrops (12/13): an eye-level view across the Kano plain behind every lesson page. Runs igbo_backdrops.py
# with the Hausa city builders (hausa_village_src.py: red mud, zanko horns, the seven Hausa places) and a Hausa far
# view: flat dry savanna, Dala-like rocky hills on the horizon, millet fields instead of yam mounds, neem and baobab
# trees with only a few palms, flat-roofed mud houses along a sandy road.
#
#   blender -b -P art/blender/hausa_backdrops.py -- <repo>/public/world/hausa/backdrop [percent]
#
# Writes far.webp + stage_1..7.webp (people sprites come from hausa_people.py ... backdrop).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
PATCHES = [
    ("src = open(os.path.join(HERE, 'igbo_village.py'), encoding='utf-8').read().split('# ── Build the scene')[0]",
     "import hausa_village_src\nsrc = hausa_village_src.source().split('# ── Build the scene')[0]"),
    ("GROUND = link(bpy.context.object, tex_mat('RedEarth', 'ground', ['#c98a58', '#b9764a', '#a58a55', '#7f8a48'], bump=0.2, rough=1.0))",
     "GROUND = link(bpy.context.object, tex_mat('SahelSand', 'ground', ['#dcbc86', '#cfa872', '#b89c68', '#988c58'], bump=0.2, rough=1.0))"),
    ("forest = tex_mat('Forest', 'leaf', ['#2c5a3c', '#3f7a4c', '#6b9a5a'], scale=0.25, bump=0.4)",
     "forest = tex_mat('Savanna', 'leaf', ['#8a8a52', '#9c955c', '#b0a268'], scale=0.25, bump=0.3)"),
    ("haze = mat('HazeHill', '#8fb3a0', vary=0.06, scale=0.2)", "haze = mat('HazeHill', '#c9b79a', vary=0.06, scale=0.2)"),
    ("for k in range(9):\n    ball((-80 + k * 21 + random.uniform(-6, 6), 120 + random.uniform(-12, 12), -5), (24, 18, 11 + random.uniform(-3, 5)), forest, sub=3, lumpy=1.2)",
     "rock = tex_mat('DalaRock', 'adobe', ['#7d6e5e', '#958472'], scale=0.08, bump=0.5)\n"
     "for (gx, gy, gr, gh) in [(-38, 160, 14, 14), (-24, 172, 8, 9), (44, 150, 12, 11)]:\n"
     "    ball((gx, gy, -2), (gr, gr * 0.8, gh), rock, sub=3, lumpy=1.6)        # rocky hills like Dala and Goron Dutse\n"
     "for k in range(9):\n    ball((-80 + k * 21 + random.uniform(-6, 6), 125 + random.uniform(-12, 12), -6), (24, 18, 6 + random.uniform(-2, 3)), forest, sub=3, lumpy=1.0)"),
    ("road = tex_mat('Laterite', 'adobe', ['#b5603a', '#9c4f30'], scale=0.3, bump=0.15)",
     "road = tex_mat('SandRoad', 'adobe', ['#e8d2a6', '#dcc292'], scale=0.3, bump=0.12)"),
    ("            ball((x, y, 0.05), (0.55, 0.55, 0.42), M['mound'], sub=2)\n"
     "            G['rod']((x, y, 0.3), (x + 0.1, y, 1.7), 0.03, M['wood'], verts=4)\n"
     "            ball((x + 0.1, y, 1.5), (0.22, 0.22, 0.3), M['leaf'], sub=1)",
     "            G['rod']((x, y, 0.0), (x + 0.1, y, 2.0), 0.035, mat('Millet', '#b8a060', vary=0.15), verts=4)     # millet (gero)\n"
     "            ball((x + 0.1, y, 2.15), (0.08, 0.08, 0.3), mat('MilletHead', '#8a6a3a', vary=0.2), sub=1)"),
    ("    if random.random() < 0.6:\n        G['palm'](p,", "    if random.random() < 0.1:\n        G['palm'](p,"),
    ("        G['round_tree'](p, random.uniform(1.0, 1.6))", "        (G['baobab'] if random.random() < 0.3 else G['neem'])(p, random.uniform(1.0, 1.5))"),
    ("for x in (-14, -9.5, 10.5, 15):                            # near palms framing the view\n    G['palm'](",
     "for x in (-14, 15):                                        # near trees framing the view\n    G['neem']("),
    ("    [G['round_hut'], G['shack'], G['adobe_house']][k % 3](p)", "    G['hausa_house'](p)"),
]
path = os.path.join(HERE, 'igbo_backdrops.py')
src = open(path, encoding='utf-8').read()
for old, new in PATCHES:
    if old not in src:
        raise SystemExit(f'hausa_backdrops: patch not found: {old[:70]!r}')
    src = src.replace(old, new)
exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path})
