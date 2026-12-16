# Yaay's live kitchen, Wolof (12/16): igbo_kitchen_live.py on the Wolof kitchen (wolof_scene.py 'kitchen' patches) +
# the pot looks of the Wolof dishes (src/features/live/dishes_wo.ts):
#   water  water on the boil (ceere)      rice   broken rice going soft in the fish broth (ceebu jën)
#   yassa  golden onion-lemon sauce       maafe  thick orange-brown groundnut stew      ceere  grey-beige millet couscous
#   (the rest use the Igbo 'oil', 'red' and 'broth' looks)
# Same objects, same places as the Igbo room, so src/features/live/art/kitchen_live.json stays valid for every language.
#
#   blender -b -P art/blender/wolof_kitchen_live.py -- <repo>/public/world/wolof/live 100 [json_to_compare] [layers]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import wolof_scene
_, KITCHEN_SRC = wolof_scene.patched('kitchen')
path = os.path.join(HERE, 'igbo_kitchen_live.py')
src = open(path, encoding='utf-8').read()
PATCHES = [
    ("src = open(os.path.join(HERE, 'igbo_kitchen.py'), encoding='utf-8').read()", "src = KITCHEN_SRC"),
    ("    'onugbu': potfill('#6a4e1e', [('#4d6b2a', 16, 0.032), ('#8a2a2a', 4, 0.035)]),               # bitter leaf in\n}",
     "    'onugbu': potfill('#6a4e1e', [('#4d6b2a', 16, 0.032), ('#8a2a2a', 4, 0.035)]),               # bitter leaf in\n"
     "    'water': potfill('#c9c4b4', [('#e9e6dc', 4, 0.03)]),                                          # water on the boil\n"
     "    'rice': potfill('#d8b47a', [('#f0e2c2', 30, 0.012), ('#c8501e', 4, 0.03)], noise='#c9a068'),   # rice in the red fish broth\n"
     "    'yassa': potfill('#d9a03a', [('#f2d68a', 18, 0.03), ('#e8e070', 4, 0.025)], noise='#c88c2c'), # onions + lemon\n"
     "    'maafe': potfill('#a8561e', [('#8a2a2a', 6, 0.035), ('#c8783a', 8, 0.03)], noise='#9a4a1a'),  # groundnut stew\n"
     "    'ceere': potfill('#b8a88a', [('#d0c4a8', 40, 0.01)], noise='#a8987a'),                         # millet couscous\n}"),
]
for old, new in PATCHES:
    if old not in src:
        raise SystemExit(f'wolof_kitchen_live: patch not found: {old[:70]!r}')
    src = src.replace(old, new)
exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path, 'KITCHEN_SRC': KITCHEN_SRC})
