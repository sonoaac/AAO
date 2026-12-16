# Amai's live kitchen, Shona (12/14): igbo_kitchen_live.py on the Shona kitchen (shona_scene.py 'kitchen' patches) +
# the pot looks of the Shona dishes (src/features/live/dishes_sn.ts):
#   water     clear water coming to the boil (sadza, rice)     sadza     thick white maize-meal porridge
#   dovi      greens in peanut-butter sauce (muriwo une dovi)  dovirice  rice stirred with peanut butter
#   (huku uses the Igbo 'broth' and 'red' looks)
# Same objects, same places as the Igbo room, so src/features/live/art/kitchen_live.json stays valid for every language.
#
#   blender -b -P art/blender/shona_kitchen_live.py -- <repo>/public/world/shona/live 100 [json_to_compare] [layers]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import shona_scene
_, KITCHEN_SRC = shona_scene.patched('kitchen')
path = os.path.join(HERE, 'igbo_kitchen_live.py')
src = open(path, encoding='utf-8').read()
PATCHES = [
    ("src = open(os.path.join(HERE, 'igbo_kitchen.py'), encoding='utf-8').read()", "src = KITCHEN_SRC"),
    ("    'onugbu': potfill('#6a4e1e', [('#4d6b2a', 16, 0.032), ('#8a2a2a', 4, 0.035)]),               # bitter leaf in\n}",
     "    'onugbu': potfill('#6a4e1e', [('#4d6b2a', 16, 0.032), ('#8a2a2a', 4, 0.035)]),               # bitter leaf in\n"
     "    'water': potfill('#c9c4b4', [('#e9e6dc', 4, 0.03)]),                                          # water on the boil\n"
     "    'sadza': potfill('#f3efe2', [('#fbf9f0', 22, 0.03), ('#e4ddc8', 8, 0.025)], noise='#ebe5d2'), # thick sadza\n"
     "    'dovi': potfill('#5a5a22', [('#3e6a2a', 20, 0.03), ('#a8763c', 8, 0.035)], noise='#6a5a28'),  # muriwo une dovi\n"
     "    'dovirice': potfill('#c8a06a', [('#efe6d0', 26, 0.02), ('#a8763c', 6, 0.03)], noise='#b8905a'), # mupunga une dovi\n}"),
]
for old, new in PATCHES:
    if old not in src:
        raise SystemExit(f'shona_kitchen_live: patch not found: {old[:70]!r}')
    src = src.replace(old, new)
exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path, 'KITCHEN_SRC': KITCHEN_SRC})
