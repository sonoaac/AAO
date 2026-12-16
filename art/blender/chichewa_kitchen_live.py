# Amayi's live kitchen, Chichewa (12/15): igbo_kitchen_live.py on the Chichewa kitchen (chichewa_scene.py 'kitchen' patches) +
# the pot looks of the Chichewa dishes (src/features/live/dishes_ny.ts):
#   water     clear water coming to the boil (nsima)          nsima     thick white maize-meal porridge
#   nsinjiro  mpiru greens in groundnut-flour sauce
#   (chambo + nkhuku use the Igbo 'oil', 'green', 'red' and 'broth' looks)
# Same objects, same places as the Igbo room, so src/features/live/art/kitchen_live.json stays valid for every language.
#
#   blender -b -P art/blender/chichewa_kitchen_live.py -- <repo>/public/world/chichewa/live 100 [json_to_compare] [layers]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import chichewa_scene
_, KITCHEN_SRC = chichewa_scene.patched('kitchen')
path = os.path.join(HERE, 'igbo_kitchen_live.py')
src = open(path, encoding='utf-8').read()
PATCHES = [
    ("src = open(os.path.join(HERE, 'igbo_kitchen.py'), encoding='utf-8').read()", "src = KITCHEN_SRC"),
    ("    'onugbu': potfill('#6a4e1e', [('#4d6b2a', 16, 0.032), ('#8a2a2a', 4, 0.035)]),               # bitter leaf in\n}",
     "    'onugbu': potfill('#6a4e1e', [('#4d6b2a', 16, 0.032), ('#8a2a2a', 4, 0.035)]),               # bitter leaf in\n"
     "    'water': potfill('#c9c4b4', [('#e9e6dc', 4, 0.03)]),                                          # water on the boil\n"
     "    'nsima': potfill('#f3efe2', [('#fbf9f0', 22, 0.03), ('#e4ddc8', 8, 0.025)], noise='#ebe5d2'), # thick nsima\n"
     "    'nsinjiro': potfill('#6a6230', [('#3e6a2a', 20, 0.03), ('#b8925a', 8, 0.035)], noise='#7a6a38'), # mpiru with nsinjiro\n}"),
]
for old, new in PATCHES:
    if old not in src:
        raise SystemExit(f'shona_kitchen_live: patch not found: {old[:70]!r}')
    src = src.replace(old, new)
exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path, 'KITCHEN_SRC': KITCHEN_SRC})
