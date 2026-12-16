# Mama's live kitchen, Lingala (12/14): igbo_kitchen_live.py on the Kinshasa kitchen (lingala_scene.py 'kitchen' patches) +
# the pot looks of the Lingala dishes (src/features/live/dishes_ln.ts):
#   water   beans boiling in clear water (madesu)                   fryoil   vegetable oil heating (makemba)
#   pondu   dark green pounded cassava leaves, palm-oil sheen       madesu   creamy brown bean stew with tomato
#   makemba plantain slices frying golden                           mwambe   red-orange palm-nut sauce with chicken
# Same objects, same places as the Igbo room, so src/features/live/art/kitchen_live.json stays valid for every language.
#
#   blender -b -P art/blender/lingala_kitchen_live.py -- <repo>/public/world/lingala/live 100 [json_to_compare] [layers]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lingala_scene
_, KITCHEN_SRC = lingala_scene.patched('kitchen')
path = os.path.join(HERE, 'igbo_kitchen_live.py')
src = open(path, encoding='utf-8').read()
PATCHES = [
    ("src = open(os.path.join(HERE, 'igbo_kitchen.py'), encoding='utf-8').read()", "src = KITCHEN_SRC"),
    ("    'onugbu': potfill('#6a4e1e', [('#4d6b2a', 16, 0.032), ('#8a2a2a', 4, 0.035)]),               # bitter leaf in\n}",
     "    'onugbu': potfill('#6a4e1e', [('#4d6b2a', 16, 0.032), ('#8a2a2a', 4, 0.035)]),               # bitter leaf in\n"
     "    'water': potfill('#c9b48a', [('#e9dcc0', 4, 0.03)]),                                          # beans in water\n"
     "    'fryoil': potfill('#d8a43a', [('#f0c860', 6, 0.02)], noise='#cc9630'),                         # frying oil\n"
     "    'pondu': potfill('#2f4a22', [('#3e6a2a', 20, 0.03), ('#b8461c', 5, 0.03)], noise='#26401c'),   # pondu\n"
     "    'madesu': potfill('#7a4a2a', [('#5a2e1c', 22, 0.03), ('#b8462a', 5, 0.03)], noise='#6a3e22'),  # madesu\n"
     "    'makemba': potfill('#d8a43a', [('#e8b040', 16, 0.045), ('#b0601e', 6, 0.04)], noise='#cc9630'),# makemba frying\n"
     "    'mwambe': potfill('#b8401c', [('#e8c8a0', 6, 0.04), ('#8a2a14', 6, 0.03)], noise='#a83a1a'),   # nsoso na mwambe\n}"),
]
for old, new in PATCHES:
    if old not in src:
        raise SystemExit(f'lingala_kitchen_live: patch not found: {old[:70]!r}')
    src = src.replace(old, new)
exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path, 'KITCHEN_SRC': KITCHEN_SRC})
