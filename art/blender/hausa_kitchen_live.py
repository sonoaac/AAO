# Inna's live kitchen (12/13): igbo_kitchen_live.py on the Hausa kitchen (hausa_scene.py 'kitchen' patches) + the pot
# looks of the Hausa dishes (src/features/live/dishes_ha.ts):
#   water   yam boiling in clear water (dafaffiyar doya)    rice    rice boiling soft for tuwon shinkafa
#   fryoil  groundnut oil heating (ƙosai)                    kosai   golden bean fritters frying in the oil
#   kuka    miyan kuka: dark green-brown baobab-leaf soup, daddawa specks, meat
# Same objects, same places as the Igbo room, so src/features/live/art/kitchen_live.json stays valid for every language.
#
#   blender -b -P art/blender/hausa_kitchen_live.py -- <repo>/public/world/hausa/live 100 [json_to_compare] [layers]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hausa_scene
_, KITCHEN_SRC = hausa_scene.patched('kitchen')
path = os.path.join(HERE, 'igbo_kitchen_live.py')
src = open(path, encoding='utf-8').read()
PATCHES = [
    ("src = open(os.path.join(HERE, 'igbo_kitchen.py'), encoding='utf-8').read()", "src = KITCHEN_SRC"),
    ("    'onugbu': potfill('#6a4e1e', [('#4d6b2a', 16, 0.032), ('#8a2a2a', 4, 0.035)]),               # bitter leaf in\n}",
     "    'onugbu': potfill('#6a4e1e', [('#4d6b2a', 16, 0.032), ('#8a2a2a', 4, 0.035)]),               # bitter leaf in\n"
     "    'water': potfill('#c9b48a', [('#e9dcc0', 4, 0.03)]),                                          # yam in water\n"
     "    'rice': potfill('#e6dcc4', [('#f6f0e2', 30, 0.012)], noise='#ddd0b4'),                         # rice going soft\n"
     "    'fryoil': potfill('#d8a43a', [('#f0c860', 6, 0.02)], noise='#cc9630'),                         # groundnut oil\n"
     "    'kosai': potfill('#d39a34', [('#b8661e', 9, 0.05), ('#c97a26', 6, 0.045)]),                    # fritters frying\n"
     "    'kuka': potfill('#3e4a22', [('#2c3a18', 14, 0.03), ('#4a2e1a', 6, 0.02), ('#8a2a2a', 4, 0.035)], noise='#34401c'),  # miyan kuka\n}"),
]
for old, new in PATCHES:
    if old not in src:
        raise SystemExit(f'hausa_kitchen_live: patch not found: {old[:70]!r}')
    src = src.replace(old, new)
exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path, 'KITCHEN_SRC': KITCHEN_SRC})
