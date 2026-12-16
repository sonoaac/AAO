# Maame's live kitchen, Twi (12/14): igbo_kitchen_live.py on the Asante kitchen (twi_scene.py 'kitchen' patches) + the pot
# looks of the Twi dishes (src/features/live/dishes_tw.ts):
#   water   yam / plantain boiling in clear water (ampesi, eto)    fryoil  vegetable oil heating (kelewele)
#   kele    spiced plantain cubes frying golden                     nkate   groundnut soup, orange-brown and creamy
#   eto     mashed yam turned orange with red palm oil
# Same objects, same places as the Igbo room, so src/features/live/art/kitchen_live.json stays valid for every language.
#
#   blender -b -P art/blender/twi_kitchen_live.py -- <repo>/public/world/twi/live 100 [json_to_compare] [layers]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import twi_scene
_, KITCHEN_SRC = twi_scene.patched('kitchen')
path = os.path.join(HERE, 'igbo_kitchen_live.py')
src = open(path, encoding='utf-8').read()
PATCHES = [
    ("src = open(os.path.join(HERE, 'igbo_kitchen.py'), encoding='utf-8').read()", "src = KITCHEN_SRC"),
    ("    'onugbu': potfill('#6a4e1e', [('#4d6b2a', 16, 0.032), ('#8a2a2a', 4, 0.035)]),               # bitter leaf in\n}",
     "    'onugbu': potfill('#6a4e1e', [('#4d6b2a', 16, 0.032), ('#8a2a2a', 4, 0.035)]),               # bitter leaf in\n"
     "    'water': potfill('#c9b48a', [('#e9dcc0', 4, 0.03)]),                                          # yam in water\n"
     "    'fryoil': potfill('#d8a43a', [('#f0c860', 6, 0.02)], noise='#cc9630'),                         # frying oil\n"
     "    'kele': potfill('#d08a2a', [('#e8a238', 24, 0.035), ('#a8561f', 8, 0.03)], noise='#c07a22'),   # kelewele frying\n"
     "    'nkate': potfill('#b8642c', [('#8a2a2a', 5, 0.035), ('#d88a4a', 6, 0.03)], noise='#a8582a'),   # nkatenkwan\n"
     "    'eto': potfill('#e08a2a', [('#f0d6a0', 10, 0.03), ('#c8501c', 6, 0.03)], noise='#d47a26'),     # eto mash\n}"),
]
for old, new in PATCHES:
    if old not in src:
        raise SystemExit(f'twi_kitchen_live: patch not found: {old[:70]!r}')
    src = src.replace(old, new)
exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path, 'KITCHEN_SRC': KITCHEN_SRC})
