# Mama's live kitchen (12/13): igbo_kitchen_live.py on the Swahili kitchen (swahili_scene.py 'kitchen' patches) + the pot
# looks of the Swahili dishes (src/features/live/dishes_sw.ts):
#   water     cassava / yam boiling in clear water     rice      rice cooking in coconut milk (wali wa nazi)
#   fryoil    oil heating for mandazi                  mandazi   golden triangles of dough frying
#   maharage  red beans in creamy coconut sauce (maharage ya nazi)
# Same objects, same places as the Igbo room, so src/features/live/art/kitchen_live.json stays valid for every language.
#
#   blender -b -P art/blender/swahili_kitchen_live.py -- <repo>/public/world/swahili/live 100 [json_to_compare] [layers]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import swahili_scene
_, KITCHEN_SRC = swahili_scene.patched('kitchen')
path = os.path.join(HERE, 'igbo_kitchen_live.py')
src = open(path, encoding='utf-8').read()
PATCHES = [
    ("src = open(os.path.join(HERE, 'igbo_kitchen.py'), encoding='utf-8').read()", "src = KITCHEN_SRC"),
    ("    'onugbu': potfill('#6a4e1e', [('#4d6b2a', 16, 0.032), ('#8a2a2a', 4, 0.035)]),               # bitter leaf in\n}",
     "    'onugbu': potfill('#6a4e1e', [('#4d6b2a', 16, 0.032), ('#8a2a2a', 4, 0.035)]),               # bitter leaf in\n"
     "    'water': potfill('#c9b48a', [('#e9dcc0', 4, 0.03)]),                                          # cassava in water\n"
     "    'rice': potfill('#efe6cf', [('#fbf6ea', 30, 0.012)], noise='#e6dcc0'),                         # rice in coconut milk\n"
     "    'fryoil': potfill('#d8a43a', [('#f0c860', 6, 0.02)], noise='#cc9630'),                         # oil heating\n"
     "    'mandazi': potfill('#d8a43a', [('#c98a3a', 7, 0.055), ('#e0b060', 5, 0.05)], noise='#cc9630'), # mandazi frying\n"
     "    'maharage': potfill('#d9c39a', [('#7a2a22', 22, 0.026), ('#a83a2c', 8, 0.024)], noise='#cdb48a'),  # beans in coconut\n}"),
]
for old, new in PATCHES:
    if old not in src:
        raise SystemExit(f'swahili_kitchen_live: patch not found: {old[:70]!r}')
    src = src.replace(old, new)
exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path, 'KITCHEN_SRC': KITCHEN_SRC})
