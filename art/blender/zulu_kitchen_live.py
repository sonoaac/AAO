# Mama's live kitchen, Zulu (12/14): igbo_kitchen_live.py on the Zulu kitchen (zulu_scene.py 'kitchen' patches) + the pot
# looks of the Zulu dishes (src/features/live/dishes_zu.ts):
#   water     amadumbe boiling in clear water          phuthu    white crumbly maize porridge (uphuthu)
#   jingi     orange pumpkin + maize porridge (isijingi)  samp    white samp kernels with brown beans (umngqusho)
# Same objects, same places as the Igbo room, so src/features/live/art/kitchen_live.json stays valid for every language.
#
#   blender -b -P art/blender/zulu_kitchen_live.py -- <repo>/public/world/zulu/live 100 [json_to_compare] [layers]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import zulu_scene
_, KITCHEN_SRC = zulu_scene.patched('kitchen')
path = os.path.join(HERE, 'igbo_kitchen_live.py')
src = open(path, encoding='utf-8').read()
PATCHES = [
    ("src = open(os.path.join(HERE, 'igbo_kitchen.py'), encoding='utf-8').read()", "src = KITCHEN_SRC"),
    ("    'onugbu': potfill('#6a4e1e', [('#4d6b2a', 16, 0.032), ('#8a2a2a', 4, 0.035)]),               # bitter leaf in\n}",
     "    'onugbu': potfill('#6a4e1e', [('#4d6b2a', 16, 0.032), ('#8a2a2a', 4, 0.035)]),               # bitter leaf in\n"
     "    'water': potfill('#c9b48a', [('#6a5a4a', 5, 0.03)]),                                          # amadumbe in water\n"
     "    'phuthu': potfill('#f1ead6', [('#fbf7ea', 26, 0.02), ('#e2d8bc', 10, 0.018)], noise='#e6dcc2'), # crumbly uphuthu\n"
     "    'jingi': potfill('#e39a3a', [('#f0b85a', 12, 0.03), ('#c97a26', 6, 0.03)], noise='#d88a30'),   # pumpkin + maize\n"
     "    'samp': potfill('#e6dcc4', [('#f6f0e0', 22, 0.026), ('#6a3a2a', 12, 0.024)], noise='#d6cab0'),  # samp and beans\n}"),
]
for old, new in PATCHES:
    if old not in src:
        raise SystemExit(f'zulu_kitchen_live: patch not found: {old[:70]!r}')
    src = src.replace(old, new)
exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path, 'KITCHEN_SRC': KITCHEN_SRC})
