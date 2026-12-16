# Hooyo's live kitchen, Somali (12/16): igbo_kitchen_live.py on the Somali kitchen (somali_scene.py 'kitchen' patches) +
# the pot looks of the Somali dishes (src/features/live/dishes_so.ts):
#   batter     the sour canjeero batter (sorghum + maize flour)    iskukaris  rice cooked with meat and xawaash spices
#   fryoil     oil heating for the sambuusi                        sambuusi   golden sambuusi frying in the oil
#   hilib      goat meat browning with onion
#   (the rest use the Igbo 'oil', 'red' and 'broth' looks)
# Same objects, same places as the Igbo room, so src/features/live/art/kitchen_live.json stays valid for every language.
#
#   blender -b -P art/blender/somali_kitchen_live.py -- <repo>/public/world/somali/live 100 [json_to_compare] [layers]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import somali_scene
_, KITCHEN_SRC = somali_scene.patched('kitchen')
path = os.path.join(HERE, 'igbo_kitchen_live.py')
src = open(path, encoding='utf-8').read()
PATCHES = [
    ("src = open(os.path.join(HERE, 'igbo_kitchen.py'), encoding='utf-8').read()", "src = KITCHEN_SRC"),
    ("    'onugbu': potfill('#6a4e1e', [('#4d6b2a', 16, 0.032), ('#8a2a2a', 4, 0.035)]),               # bitter leaf in\n}",
     "    'onugbu': potfill('#6a4e1e', [('#4d6b2a', 16, 0.032), ('#8a2a2a', 4, 0.035)]),               # bitter leaf in\n"
          "    'batter': potfill('#e6d8b4', [('#d4c294', 24, 0.012), ('#f2ead2', 8, 0.02)], noise='#dccc9e'),   # canjeero batter\n"
     "    'iskukaris': potfill('#b8743a', [('#f0d8a8', 30, 0.012), ('#6a2e1a', 6, 0.035)], noise='#a8642c'), # spiced rice + meat\n"
     "    'fryoil': potfill('#d8a43a', [('#f0c860', 6, 0.02)], noise='#cc9630'),                         # oil heating\n"
     "    'sambuusi': potfill('#d39a34', [('#c0761e', 7, 0.06), ('#e2b25a', 5, 0.05)]),                  # sambuusi frying\n"
     "    'hilib': potfill('#7a3a1e', [('#5a2414', 10, 0.04), ('#e2b25a', 6, 0.03)], noise='#6a3018'),   # goat meat + onion\n}"),
]
for old, new in PATCHES:
    if old not in src:
        raise SystemExit(f'somali_kitchen_live: patch not found: {old[:70]!r}')
    src = src.replace(old, new)
exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path, 'KITCHEN_SRC': KITCHEN_SRC})
